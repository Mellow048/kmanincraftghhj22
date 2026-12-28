#!/usr/bin/env python3
"""
narration.py — the voice is the clock.

A story film (see src/engine/story.tsx) is cut to its narration. This tool reads
the script, measures the recorded voice, and writes the two files the film needs:

    public/audio/<film>/narration.mp3     one tight voice track
    src/videos/<film>/timing.json         when every word and every shot starts

    python3 scripts/narration.py clips <film>        list the clips to record
    python3 scripts/narration.py build <film> --require-alignment   align every recorded word, or stop
    python3 scripts/narration.py build <film> --estimate   no audio yet: guess from words per minute

The script lives in src/videos/<film>/narration.md, inside a ```narration block:

    # clip 01-hook                 <- one recording (one text-to-speech call)
    [1.me]   In this town,         <- one SHOT: the words spoken while it is on screen
    [1.eggs] every kid got a monster egg on their tenth birthday.

Record each clip to public/audio/<film>/raw/<clip>.mp3 (or .wav), then build.

Needs Python 3.9+, numpy, and ffmpeg (system ffmpeg, or `pip install imageio-ffmpeg`).
Word-accurate timing needs `pip install pocketsphinx`; without it the tool spreads
the words across each clip by syllable count and says so.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None  # Script listing and estimated drafts have no audio dependency.

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR_ALIGN = 16000
SR_OUT = 44100


def project_dir(slug: str) -> str:
    p = os.path.join(ROOT, "projects", slug)
    return p if os.path.isdir(p) else os.path.join(ROOT, "src", "videos", slug)


def is_mc_project(slug: str) -> bool:
    return os.path.isdir(os.path.join(ROOT, "projects", slug))


# ----------------------------------------------------------------------------- script
def read_script(slug: str, allow_silent: bool = False):
    path = os.path.join(project_dir(slug), "narration.md")
    if not os.path.exists(path):
        sys.exit(f"No script at {os.path.relpath(path, ROOT)}")
    raw = open(path, encoding="utf8").read()
    fence = re.search(r"```narration\s*\n(.*?)```", raw, re.S)
    if not fence:
        sys.exit("narration.md has no ```narration block.")
    clips, current, seen = [], None, set()
    for line in fence.group(1).splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.match(r"#\s*clip\s+(\S+)", line)
        if m:
            current = {"name": m.group(1), "cues": []}
            w = re.search(r"\bwait\s+([0-9.]+)", line)
            if w:
                current["wait"] = float(w.group(1))
            clips.append(current)
            continue
        if line.startswith("#") or line.startswith(">"):
            continue
        m = re.match(r"\[([^\]]+)\]\s*(.+)$", line)
        if not m:
            sys.exit(f"Cannot read this script line (expected `[cue.id] words`): {line}")
        if current is None:
            sys.exit("The first line of the narration block must be `# clip <name>`.")
        cue_id, text = m.group(1).strip(), m.group(2).strip()
        if cue_id in seen:
            sys.exit(f"Cue id used twice: {cue_id}")
        seen.add(cue_id)
        current["cues"].append({"id": cue_id, "text": text})
    clips = [c for c in clips if c["cues"]]
    if not clips:
        if allow_silent:
            return []  # silent film (zero narration cues): callers opt in explicitly
        sys.exit("The narration block has no lines.")
    return clips


def spoken_words(text: str):
    """The words as they are said: split on spaces, punctuation stays attached for the pause model."""
    return [w for w in re.sub(r"[—–]+", " ", text).split() if re.search(r"[A-Za-z0-9]", w)]


def bare(word: str) -> str:
    return re.sub(r"[^a-z0-9']", "", word.lower()).strip("'")


def syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 1
    w = re.sub(r"(?:es|ed|e)$", "", w) or w
    return max(1, len(re.findall(r"[aeiouy]+", w)))


def weight(word: str) -> float:
    """Relative time a word takes, including the pause its punctuation asks for."""
    pause = 0.0
    if re.search(r"[.!?][\"”']?$", word):
        pause = 1.6
    elif re.search(r"[,;:][\"”']?$", word):
        pause = 0.7
    return syllables(word) + 0.35 + pause


# ----------------------------------------------------------------------------- audio
def ffmpeg_exe() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ffmpeg not found. Install ffmpeg, or:  pip install imageio-ffmpeg")


def decode(path: str, rate: int, tempo: float = 1.0, start=None, end=None):
    """Mono float samples. Optionally keep only [start, end] seconds, then change the tempo (pitch is kept)."""
    filters = []
    if start is not None and end is not None:
        filters += [f"atrim=start={start:.4f}:end={end:.4f}", "asetpts=PTS-STARTPTS"]
    if abs(tempo - 1.0) > 1e-3:
        filters.append(f"atempo={tempo:.4f}")
    args = [ffmpeg_exe(), "-v", "error", "-i", path, "-ac", "1", "-ar", str(rate)]
    if filters:
        args += ["-af", ",".join(filters)]
    args += ["-f", "f32le", "-"]
    out = subprocess.run(args, check=True, capture_output=True).stdout
    return np.frombuffer(out, dtype=np.float32).copy()


def speech_span(x, rate: int):
    """First and last sample that carry voice."""
    hop = rate // 100
    n = len(x) // hop
    if n == 0:
        return 0, len(x)
    rms = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    floor = max(rms.max() * 10 ** (-38 / 20), 10 ** (-52 / 20))
    loud = np.where(rms > floor)[0]
    if len(loud) == 0:
        return 0, len(x)
    a = max(0, (loud[0] - 3) * hop)
    b = min(len(x), (loud[-1] + 6) * hop)
    return int(a), int(b)


def keep_intervals(x, rate: int, a: int, b: int, max_pause: float):
    """Return [(s_sec, e_sec), ...] inside [a, b] with internal dead silences capped to max_pause natural sec."""
    if max_pause <= 0 or b <= a:
        return [(a / rate, b / rate)], 0
    hop = rate // 100
    xa = x[a:b]
    n = len(xa) // hop
    if n == 0:
        return [(a / rate, b / rate)], 0
    rms = np.sqrt(np.mean(xa[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    floor = max(rms.max() * 10 ** (-38 / 20), 10 ** (-52 / 20))
    quiet = rms <= floor
    base_sec = a / rate
    half_keep = max(0.08, max_pause * 0.5)
    keeps = []
    cur = 0.0
    trimmed = 0
    i = 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]:
                j += 1
            q0, q1 = i * 0.01, j * 0.01
            if q1 - q0 > max_pause:
                cut_start = q0 + half_keep
                cut_end = q1 - half_keep
                if cut_end > cut_start + 0.02:
                    if cut_start > cur:
                        keeps.append((base_sec + cur, base_sec + cut_start))
                    cur = cut_end
                    trimmed += 1
            i = j
        else:
            i += 1
    end_sec = (b - a) / rate
    if end_sec > cur:
        keeps.append((base_sec + cur, base_sec + end_sec))
    return (keeps or [(a / rate, b / rate)]), trimmed


def concat_intervals(x, rate: int, intervals):
    """Splice selected [s, e] second spans from waveform x with a 4 ms clickless taper."""
    fade = max(1, int(0.004 * rate))
    parts = []
    for s, e in intervals:
        piece = x[int(round(s * rate)) : int(round(e * rate))].copy()
        if len(piece) > 2 * fade:
            piece[:fade] *= np.linspace(0.0, 1.0, fade, dtype=np.float32)
            piece[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)
        if len(piece):
            parts.append(piece)
    return np.concatenate(parts) if parts else np.zeros(0, dtype=np.float32)


def atempo_pcm(x, rate: int, tempo: float):
    """Apply ffmpeg pitch-preserving atempo to an in-memory mono float32 array."""
    if abs(tempo - 1.0) <= 1e-3:
        return x.astype(np.float32, copy=True)
    out = subprocess.run(
        [ffmpeg_exe(), "-v", "error", "-f", "f32le", "-ar", str(rate), "-ac", "1", "-i", "-",
         "-af", f"atempo={tempo:.4f}", "-f", "f32le", "-"],
        input=x.astype(np.float32).tobytes(), check=True, capture_output=True,
    ).stdout
    return np.frombuffer(out, dtype=np.float32).copy()


def find_raw(slug: str, clip: str):
    bases = [os.path.join(ROOT, "projects", slug, "audio", "raw"), os.path.join(ROOT, "public", "audio", slug, "raw")]
    for base in bases:
        for ext in (".mp3", ".wav", ".m4a", ".ogg", ".flac"):
            p = os.path.join(base, clip + ext)
            if os.path.exists(p):
                return p
    return None


# ----------------------------------------------------------------------------- alignment
# Words the aligner's dictionary lacks, in its own phones. Without them a whole clip is timed by guesswork and the
# captions drift off the voice. Add a word here when `build` says it does not know it.
SAY = {
    "fortyone": "F AO R T IY W AH N",
    "pickaxe": "P IH K AE K S",
    "urr": "ER",
    "eep": "IY P",
    "creeper": "K R IY P ER",
    "purred": "P ER D",
    "purr": "P ER",
    "creepers": "K R IY P ER Z",
    "enderman": "EH N D ER M AE N",
    "endermen": "EH N D ER M EH N",
    "bonked": "B AA NG K T",
    "chestplate": "CH EH S T P L EY T",
    "hideout": "HH AY D AW T",
    "dodgeballs": "D AA JH B AO L Z",
    "massager": "M AH S AA ZH ER",
    "rebooting": "R IY B UW T IH NG",
    "piglin": "P IH G L IH N",
    "piglins": "P IH G L IH N Z",
    "evokers": "IH V OW K ER Z",
    "evoker": "IH V OW K ER",
    "vindicators": "V IH N D IH K EY T ER Z",
    "tnt": "T IY EH N T IY",
    "ravager": "R AE V IH JH ER",
    "ravagers": "R AE V IH JH ER Z",
    "vex": "V EH K S",
    "clocktower": "K L AA K T AW ER",
    "griefer": "G R IY F ER",
    "griefers": "G R IY F ER Z",
    "shrinkflation": "SH R IH NG K F L EY SH AH N",
    "redeyed": "R EH D AY D",
    "mlg": "EH M EH L JH IY",
    "cobble": "K AA B AH L",
    "respawn": "R IY S P AW N",
    "sixthousand": "S IH K S TH AW Z AH N D",
    "brandnew": "B R AE N D N UW",
    "fakenoob": "F EY K N UW B",
    "fiftyemerald": "F IH F T IY EH M ER AH L D",
    "fiveemerald": "F AY V EH M ER AH L D",
    "fortyblock": "F AO R T IY B L AA K",
    "greeneyed": "G R IY N AY D",
    "halfempty": "HH AE F EH M P T IY",
    "midair": "M IH D EH R",
    "ninetynine": "N AY N T IY N AY N",
    "sevenslice": "S EH V AH N S L AY S",
    "seventytwo": "S EH V AH N T IY T UW",
    "twentyfive": "T W EH N T IY F AY V",
    "twentyseven": "T W EH N T IY S EH V AH N",
    "arthur's": "AA R TH ER Z",
    "dad's": "D AE D Z",
    "felint's": "F EH L IH N T S",
    "founder's": "F AW N D ER Z",
    "griefer's": "G R IY F ER Z",
    "sam's": "S AE M Z",
    "vex's": "V EH K S AH Z",
    "sterling's": "S T ER L IH NG Z",
    "don't": "D OW N T",
    "that's": "DH AE T S",
    "wasn't": "W AA Z AH N T",
    "mine's": "M AY N Z",
    "bobbed": "B AA B D",
    "felint": "F EH L IH N T",
    "chalkboard": "CH AO K B AO R D",
    "compasses": "K AH M P AH S AH Z",
    "tryhard": "T R AY HH AA R D",
    "bro": "B R OW",
    "lol": "L AO L",
    "noob": "N UW B",
    "messaged": "M EH S AH JH D",
    "irl": "IY AA R EH L",
    "smp": "EH S EH M P IY",
    "pillagers": "P IH L IH JH ER Z",
    "pillager": "P IH L IH JH ER",
    "spyglass": "S P AY G L AE S",
    "golem": "G OW L AH M",
    "hummed": "HH AH M D",
    "uncrossed": "AH N K R AO S T",
    "sixtysix": "S IH K S T IY S IH K S",
    "hus": "HH AH S",
    "glowstone": "G L OW S T OW N",
    "lunchbox": "L AH N CH B AA K S",
    "respawn": "R IY S P AO N",
    "respawned": "R IY S P AO N D",
    "respawning": "R IY S P AO N IH NG",
    "pixelated": "P IH K S AH L EY T AH D",
    "unharmed": "AH N HH AA R M D",
    "welled": "W EH L D",
    "snuck": "S N AH K",
    "rebuilt": "R IY B IH L T",
    "cozy": "K OW Z IY",
    "downstairs": "D AW N S T EH R Z",
    "grinned": "G R IH N D",
    "exhaling": "EH K S HH EY L IH NG",
    "booted": "B UW T AH D",
    "laptop": "L AE P T AA P",
    "smiling": "S M AY L IH NG",
    "minecraft": "M AY N K R AE F T",
    "despawn": "D IH S P AO N",
    "despawns": "D IH S P AO N Z",
    "despawned": "D IH S P AO N D",
    "despawning": "D IH S P AO N IH NG",
    "nametag": "N EY M T AE G",
    "zombified": "Z AA M B AH F AY D",
    "highfive": "HH AY F AY V",
    "sixblock": "S IH K S B L AA K",
}

def assembled_spans(raw, count, length):
    """A split-takes chant supplies word times relative to its first sound. Keep
    the supplied clock, in natural seconds, if it fits the clip and transcript."""
    path = os.path.splitext(raw)[0] + ".words.json"
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf8") as f:
        given = json.load(f)
    if isinstance(given, list) and len(given) == count:
        try:
            spans = [(float(s), float(e)) for s, e in given]
            if all(0 <= s < e <= length and (i == 0 or s >= spans[i-1][1])
                   for i, (s, e) in enumerate(spans)):
                return spans
        except (TypeError, ValueError):
            pass
    print(f"    {os.path.basename(path)} does not fit the words or the clip; trying forced alignment")
    return None


def align(pcm16k, words, *, strict=False, interpolated=None):
    """[(start, end)] in seconds for each word, or None if the aligner cannot do it."""
    try:
        from pocketsphinx import Decoder
    except ImportError:
        return None
    # Wide beams: this is not recognition. The words are known; only their times are wanted.
    def _run_pass(beam, wbeam, pbeam):
        dec = Decoder(samprate=SR_ALIGN, beam=beam, wbeam=wbeam, pbeam=pbeam)
        toks = []
        for w in words:
            t = bare(w)
            if dec.lookup_word(t) is None:
                base = re.sub(r"(?:'s|s)$", "", t)
                phones = dec.lookup_word(base) if base != t else None
                if phones is None and t in SAY:
                    dec.add_word(t, SAY[t], True)
                    toks.append(t)
                    continue
                if phones is None:
                    print(f"    aligner does not know the word '{t}'; this clip falls back to an estimate")
                    return None
                dec.add_word(t, phones + (" S" if phones.split()[-1] in ("P", "T", "K", "F", "TH") else " Z"), True)
            toks.append(t)
        pad = 0.35
        air = (np.arange(int(pad * SR_ALIGN)) % 7 - 3).astype(np.float32) * 1e-5
        pcm = np.concatenate([air, np.clip(pcm16k, -1, 1), air])
        try:
            dec.set_align_text(" ".join(toks))
            dec.start_utt()
            dec.process_raw((pcm * 32767).astype(np.int16).tobytes(), full_utt=True)
            dec.end_utt()
            segs = [(seg.word, seg.start_frame / 100.0 - pad, (seg.end_frame + 1) / 100.0 - pad) for seg in dec.seg()]
        except Exception as error:
            print(f"    aligner failed ({error}); trying fallback beam")
            return None
        length = len(pcm16k) / SR_ALIGN
        found = [(re.sub(r"\(\d+\)$", "", w), max(0.0, a), min(length, b)) for (w, a, b) in segs if not w.startswith("<")]
        return match_spans(toks, found, length, strict=strict, interpolated=interpolated)

    res = _run_pass(1e-120, 1e-90, 1e-120)
    if res is None:
        res = _run_pass(1e-80, 1e-60, 1e-80)
    return res


def match_spans(tokens, found, length, *, strict=False, interpolated=None):
    """Reconcile forced-alignment segments with the transcript. Never label a filled hole measured."""
    if any(not (0 <= a < b <= length) or (i and a < found[i-1][2] - 1e-6)
           for i, (_, a, b) in enumerate(found)):
        print("    aligner returned invalid word spans")
        return None
    if [w for w, _, _ in found] == tokens:
        return [(a, b) for _, a, b in found]

    # A word or two went missing. Keep every word that was found and share the holes between the rest.
    import difflib

    spans = [None] * len(tokens)
    for block in difflib.SequenceMatcher(a=tokens, b=[w for w, _, _ in found], autojunk=False).get_matching_blocks():
        for k in range(block.size):
            spans[block.a + k] = (found[block.b + k][1], found[block.b + k][2])
    missing = sum(1 for x in spans if x is None)
    if strict or missing in (0, len(tokens)) or missing > max(2, len(tokens) // 10):
        print(f"    aligner/transcript mismatch ({missing} of {len(tokens)} words missing)")
        return None
    guessed = [t for t, span in zip(tokens, spans) if span is None]
    i = 0
    while i < len(spans):
        if spans[i] is not None:
            i += 1
            continue
        j = i
        while j < len(spans) and spans[j] is None:
            j += 1
        left = spans[i - 1][1] if i > 0 else 0.0
        right = spans[j][0] if j < len(spans) else length
        if right <= left:
            return None  # no time to interpolate a word here
        step = (right - left) / (j - i)
        for k in range(i, j):
            spans[k] = (left + step * (k - i), left + step * (k - i + 1))
        i = j
    if interpolated is not None:
        interpolated.extend(guessed)
    print(f"    interpolated between neighbours: {', '.join(guessed)}")
    return spans


def spread(words, start: float, end: float):
    """No aligner: share the clip between the words by syllables and punctuation."""
    weights = [weight(w) for w in words]
    total = sum(weights)
    spans, t = [], start
    for w, wt in zip(words, weights):
        d = (end - start) * wt / total
        said = d * (syllables(w) + 0.35) / wt
        spans.append((t, t + said))
        t += d
    return spans


# ----------------------------------------------------------------------------- build
def build(slug: str, wpm: float, tempo_arg: str, gap: float, estimate: bool, fps: int, tail: float, lead: float, require_alignment: bool = False, max_pause: float = 0.28):
    if estimate and require_alignment:
        sys.exit("--estimate is a draft; --require-alignment needs recordings.")
    if not estimate and np is None:
        sys.exit("Building recorded audio requires numpy: pip install numpy")
    clips = read_script(slug, allow_silent=True)
    if not clips:
        # Silent film (e.g. the simulation topic): nothing to align or retime.
        # Write empty timing/words so sound build + the mcq gate find their inputs;
        # anim/shots.json keeps its authored durations untouched.
        adir = os.path.join(project_dir(slug), "audio")
        os.makedirs(adir, exist_ok=True)
        cues, total = [], 0.0
        try:
            sd = json.load(open(os.path.join(project_dir(slug), "anim", "shots.json"), encoding="utf8"))
            sfps = max(1.0, float(sd.get("fps") or fps or 30.0))
            rows = sd.get("shots") or []
            if isinstance(rows, dict):
                rows = [{"id": k, **v} for k, v in rows.items()]
            for r in rows:
                cues.append({"id": str(r.get("id")), "start": float(r.get("a", 0)) / sfps,
                             "end": (float(r.get("b", 0)) + 1.0) / sfps, "text": ""})
            if rows:
                total = (float(rows[-1].get("b", 0)) + 1.0) / sfps
        except Exception:
            pass
        with open(os.path.join(adir, "timing.json"), "w", encoding="utf8") as f:
            json.dump({"silent": True, "duration": total, "cues": cues, "words": []}, f, indent=1)
        with open(os.path.join(adir, "words.json"), "w", encoding="utf8") as f:
            json.dump([], f)
        print(f"{slug}: silent film — wrote empty timing/words, shots.json untouched ({total:.1f}s)")
        return
    all_cues = [cue for clip in clips for cue in clip["cues"]]
    n_words = sum(len(spoken_words(c["text"])) for c in all_cues)

    words_out, cue_first_word, clip_info = [], [], []
    measured = False
    clip_starts_word = set()
    total_trimmed = 0

    if estimate:
        t = 0.0
        per_weight = None
        total_weight = sum(weight(w) for c in all_cues for w in spoken_words(c["text"]))
        per_weight = (n_words / wpm * 60.0) / total_weight
        for clip in clips:
            clip_starts_word.add(len(words_out))
            for cue in clip["cues"]:
                cue_first_word.append(len(words_out))
                for w in spoken_words(cue["text"]):
                    d = weight(w) * per_weight
                    said = (syllables(w) + 0.35) * per_weight
                    words_out.append({"w": w, "s": t, "e": t + said})
                    t += d
        tempo = 1.0
        audio_rel = None
    else:
        raws = []
        for clip in clips:
            p = find_raw(slug, clip["name"])
            if not p:
                sys.exit(f"Missing recording for clip {clip['name']}: public/audio/{slug}/raw/{clip['name']}.mp3")
            raws.append(p)
        # Pass 1: natural pace (excluding dead TTS gaps > max_pause * 1.4), to choose one tempo for the whole film.
        natural = 0.0
        pass1_cap = max_pause * 1.4 if max_pause > 0 else 0.0
        for p in raws:
            x = decode(p, SR_ALIGN)
            a, b = speech_span(x, SR_ALIGN)
            has_pre = os.path.exists(os.path.splitext(p)[0] + ".words.json")
            if pass1_cap > 0 and not has_pre:
                ivs, _ = keep_intervals(x, SR_ALIGN, a, b, pass1_cap)
                natural += sum(e - s for s, e in ivs)
            else:
                natural += (b - a) / SR_ALIGN
        natural_wpm = n_words / natural * 60.0
        tempo = 1.0 if tempo_arg == "1" else (float(tempo_arg) if tempo_arg != "auto" else min(1.6, max(1.0, wpm / natural_wpm)))
        print(f"  voice as recorded: {natural_wpm:.0f} words/min over {natural:.1f}s  ->  tempo x{tempo:.3f}")

        # Pass 2: cap internal dead pauses so TTS sentence breaks never stall 0.8s+, align on compacted audio,
        # then apply pitch-preserving tempo change.
        track, t = [], 0.0
        total_trimmed = 0
        for clip, p in zip(clips, raws):
            # `# clip 10-sub wait 1.0` holds silence intentionally before the clip: breathing room.
            if clip.get("wait"):
                track.append(np.zeros(int(clip["wait"] * SR_OUT), dtype=np.float32))
                t += clip["wait"]
            xn = decode(p, SR_ALIGN)
            a, b = speech_span(xn, SR_ALIGN)
            raw_dur = (b - a) / SR_ALIGN
            clip_words = [w for cue in clip["cues"] for w in spoken_words(cue["text"])]
            interpolated = []
            spans = assembled_spans(p, len(clip_words), raw_dur)
            n_trim = 0
            if spans is None and max_pause > 0:
                nat_cap = max(0.25, max_pause * tempo)
                intervals, n_trim = keep_intervals(xn, SR_ALIGN, a, b, nat_cap)
                total_trimmed += n_trim
                if n_trim > 0:
                    xn_use = concat_intervals(xn, SR_ALIGN, intervals)
                    x44 = decode(p, SR_OUT)
                    xo = atempo_pcm(concat_intervals(x44, SR_OUT, intervals), SR_OUT, tempo)
                else:
                    xn_use = xn[a:b]
                    xo = decode(p, SR_OUT, tempo, start=a / SR_ALIGN, end=b / SR_ALIGN)
            else:
                xn_use = xn[a:b]
                xo = decode(p, SR_OUT, tempo, start=a / SR_ALIGN, end=b / SR_ALIGN)
            natural_dur = len(xn_use) / SR_ALIGN
            if spans is None:
                spans = align(xn_use, clip_words, strict=require_alignment, interpolated=interpolated)
            dur = len(xo) / SR_OUT
            how = "interpolated" if interpolated else "aligned"
            if spans is not None:
                k = dur / natural_dur  # what the tempo filter really did, measured
                spans = [(s0 * k, e0 * k) for s0, e0 in spans]
                if any(round(t + end, 3) <= round(t + start, 3) for start, end in spans):
                    spans = None  # a word vanished on the output clock
            if spans is None:
                if require_alignment:
                    sys.exit(f"{clip['name']}: words could not all be aligned. Install pocketsphinx, check the transcript and pronunciations, then retry. No outputs were replaced.")
                spans = spread(clip_words, 0.0, dur)
                how = "estimated"
            else:
                measured = True
            clip_starts_word.add(len(words_out))
            i = 0
            for cue in clip["cues"]:
                cue_first_word.append(len(words_out))
                for w in spoken_words(cue["text"]):
                    s, e = spans[i]
                    words_out.append({"w": w, "s": t + s, "e": t + e})
                    i += 1
            info = {"name": clip["name"], "at": round(t, 3), "seconds": round(dur, 3), "timing": how}
            if how == "interpolated":
                info["interpolatedWords"] = interpolated
            clip_info.append(info)
            trim_note = f"  (-{n_trim} pauses)" if n_trim else ""
            print(f"  {clip['name']:<14} {dur:6.2f}s  {len(clip_words):3d} words  {how}{trim_note}")
            # Normalize per-clip active-speech RMS so separate TTS calls never pop louder/quieter mid-story.
            active_m = np.abs(xo) > 0.015
            if np.any(active_m):
                rms = float(np.sqrt(np.mean(np.square(xo[active_m]))))
                if rms > 1e-4:
                    gain = min(2.2, max(0.45, 0.085 / rms))
                    xo = np.clip(xo * gain, -0.88, 0.88)
            fade = int(0.004 * SR_OUT)
            xo[:fade] *= np.linspace(0, 1, fade)
            xo[-fade:] *= np.linspace(1, 0, fade)
            track.append(xo)
            track.append(np.zeros(int(gap * SR_OUT), dtype=np.float32))
            t += dur + gap
        audio = np.concatenate(track[:-1])
        peak = float(np.max(np.abs(audio))) or 1.0
        audio = audio / peak * 0.89
        if is_mc_project(slug):
            out_dir = os.path.join(ROOT, "projects", slug, "audio")
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "narration.mp3")
            wav_path = os.path.join(out_dir, "vo.wav")
            subprocess.run(
                [ffmpeg_exe(), "-v", "error", "-y", "-f", "f32le", "-ar", str(SR_OUT), "-ac", "1", "-i", "-",
                 "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", str(SR_OUT), "-b:a", "160k", out_path],
                input=audio.astype(np.float32).tobytes(), check=True,
            )
            subprocess.run(
                [ffmpeg_exe(), "-v", "error", "-y", "-i", out_path, "-ar", str(SR_OUT), "-ac", "1", wav_path],
                check=True,
            )
            audio_rel = f"projects/{slug}/audio/narration.mp3"
        else:
            out_dir = os.path.join(ROOT, "public", "audio", slug)
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "narration.mp3")
            subprocess.run(
                [ffmpeg_exe(), "-v", "error", "-y", "-f", "f32le", "-ar", str(SR_OUT), "-ac", "1", "-i", "-",
                 "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", str(SR_OUT), "-b:a", "160k", out_path],
                input=audio.astype(np.float32).tobytes(), check=True,
            )
            audio_rel = f"audio/{slug}/narration.mp3"

    # Cuts land a hair before the first word of each line, on a frame boundary.
    q = lambda x: round(x * fps) / fps
    starts = []
    for k, wi in enumerate(cue_first_word):
        if k == 0:
            starts.append(0.0)
            continue
        prev_end = words_out[wi - 1]["e"]
        s = words_out[wi]["s"]
        cut = max(s - lead, prev_end + (s - prev_end) * 0.5) if s > prev_end else s
        starts.append(max(q(cut), starts[-1] + 2 / fps))
    end = q(words_out[-1]["e"] + tail)
    cues = []
    for k, cue in enumerate(all_cues):
        cues.append({"id": cue["id"], "start": round(starts[k], 4), "end": round(starts[k + 1] if k + 1 < len(starts) else end, 4), "text": cue["text"]})

    timing = {
        "film": slug,
        "fps": fps,
        "duration": round(end, 4),
        "estimated": not measured,
        "wordTiming": "estimated" if not measured else ("aligned" if all(c["timing"] == "aligned" for c in clip_info) else "partial"),
        "tempo": round(tempo, 4),
        "wordsPerMinute": round(n_words / words_out[-1]["e"] * 60.0, 1),
        "audio": audio_rel,
        "clips": clip_info,
        "cues": cues,
        "words": [{"w": w["w"], "s": round(w["s"], 3), "e": round(w["e"], 3)} for w in words_out],
    }
    if is_mc_project(slug):
        adir = os.path.join(ROOT, "projects", slug, "audio")
        os.makedirs(adir, exist_ok=True)
        out = os.path.join(adir, "timing.json")
        with open(os.path.join(adir, "words.json"), "w", encoding="utf8") as f:
            json.dump(timing["words"], f, indent=1, ensure_ascii=False)
            f.write("\n")
        # Also write frame-aligned anim/shots.json for mcshort (preserving autokey camera presets when available)
        anim_dir = os.path.join(ROOT, "projects", slug, "anim")
        os.makedirs(anim_dir, exist_ok=True)
        cam_by_shot: dict[str, str] = {}
        ak_path = os.path.join(anim_dir, "autokey.json")
        if os.path.isfile(ak_path):
            try:
                ak_shots = (json.load(open(ak_path, encoding="utf8")).get("shots") or {})
                for sid_k, sp_k in ak_shots.items():
                    if not isinstance(sp_k, dict):
                        continue
                    c_obj = sp_k.get("cam")
                    if isinstance(c_obj, dict):
                        preset = c_obj.get("shot")
                        if not preset and isinstance(c_obj.get("shots"), list) and c_obj["shots"] and isinstance(c_obj["shots"][0], dict):
                            preset = c_obj["shots"][0].get("shot")
                        if preset:
                            cam_by_shot[str(sid_k)] = str(preset)
            except Exception:
                pass
        shots_out = []
        for idx, c in enumerate(cues):
            sid_s = f"{idx + 1:02d}"
            a_f = 0 if idx == 0 else int(round(c["start"] * fps))
            b_f = int(round(c["end"] * fps)) - 1
            if shots_out and a_f <= shots_out[-1]["b"]:
                a_f = shots_out[-1]["b"] + 1
            b_f = max(a_f + 1, b_f)
            shots_out.append({"id": sid_s, "a": a_f, "b": b_f, "trans": "cut", "cam": cam_by_shot.get(sid_s, "wide"), "cues": []})
        with open(os.path.join(anim_dir, "shots.json"), "w", encoding="utf8") as f:
            json.dump({"fps": fps, "shots": shots_out}, f, indent=1)
            f.write("\n")
    else:
        out = os.path.join(ROOT, "src", "videos", slug, "timing.json")
    with open(out, "w", encoding="utf8") as f:
        json.dump(timing, f, indent=1, ensure_ascii=False)
        f.write("\n")

    durs = sorted(c["end"] - c["start"] for c in cues)
    int_gaps = [
        (words_out[k]["s"] - words_out[k - 1]["e"], words_out[k - 1]["w"], words_out[k]["w"], round(words_out[k]["s"], 2))
        for k in range(1, len(words_out))
        if k not in clip_starts_word
    ]
    max_int = max((g[0] for g in int_gaps), default=0.0)
    print(f"\n  {len(cues)} shots, {n_words} words, {end:.1f}s, {timing['wordsPerMinute']:.0f} words/min"
          f" (word times: {timing['wordTiming']})")
    print(f"  shot length: shortest {durs[0]:.2f}s, median {durs[len(durs)//2]:.2f}s, longest {durs[-1]:.2f}s")
    print(f"  pauses: max internal {max_int:.2f}s" + (f" (trimmed {total_trimmed} TTS dead gaps > {max_pause:.2f}s)" if max_pause > 0 else ""))
    over = [g for g in int_gaps if max_pause > 0 and g[0] > max(0.55, max_pause + 0.15)]
    for g, w0, w1, at_s in over:
        print(f"  ! long internal pause {g:.2f}s at {at_s:.2f}s ({w0} -> {w1})")
    long = [c for c in cues if c["end"] - c["start"] > 3.0]
    for c in long:
        print(f"  ! {c['id']} runs {c['end']-c['start']:.1f}s (> 3.0s retention ceiling) — split into two cues OR use sub_shots=[...] in build_autokey.py!")
    if cues:
        h_dur = cues[0]["end"] - cues[0]["start"]
        h_words = len(spoken_words(cues[0]["text"]))
        if h_dur > 3.5 or h_words > 15:
            print(f"  ! HOOK {cues[0]['id']} is {h_dur:.1f}s ({h_words} words) — tighten hook so main idea hits in <= 3.5s!")
    print(f"  wrote {os.path.relpath(out, ROOT)}" + (f" and public/{audio_rel}" if audio_rel else ""))


def list_clips(slug: str):
    clips = read_script(slug)
    total = 0
    for clip in clips:
        text = " ".join(cue["text"] for cue in clip["cues"])
        total += len(text)
        have = "recorded" if find_raw(slug, clip["name"]) else "NOT recorded"
        print(f"\n--- {clip['name']}  ({len(text)} characters, {len(spoken_words(text))} words, {have})")
        print(f"    save as public/audio/{slug}/raw/{clip['name']}.mp3")
        print(text)
    print(f"\n{len(clips)} clips, {total} characters.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Narration timing for story films.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("clips"); c.add_argument("film")
    b = sub.add_parser("build"); b.add_argument("film")
    b.add_argument("--wpm", type=float, default=255.0, help="target pace; the voice is sped up to reach it (default 255)")
    b.add_argument("--tempo", default="auto", help="'auto' (reach --wpm, at most x1.6), or a number such as 1.3")
    b.add_argument("--gap", type=float, default=0.10, help="seconds of air between two clips (default 0.10 for snappy Shorts pacing)")
    b.add_argument("--max-pause", type=float, default=0.28, help="cap internal dead-air pauses at this many output seconds (0 = off; default 0.28 gives crisp <=0.3s breathing breaks)")
    b.add_argument("--estimate", action="store_true", help="no recordings yet: time the words from --wpm alone")
    b.add_argument("--require-alignment", action="store_true", help="stop before replacing any output if any recorded word needs an estimate")
    b.add_argument("--fps", type=int, default=30)
    b.add_argument("--tail", type=float, default=0.5, help="seconds held after the last word")
    b.add_argument("--lead", type=float, default=0.06, help="how far before a line's first word its shot cuts in")
    args = ap.parse_args()
    if args.cmd == "clips":
        list_clips(args.film)
    else:
        build(args.film, args.wpm, args.tempo, args.gap, args.estimate, args.fps, args.tail, args.lead, args.require_alignment, args.max_pause)
