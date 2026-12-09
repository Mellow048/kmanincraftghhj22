#!/usr/bin/env python3
"""Synthesize narration clips with Edge-TTS AND write exact `<clip>.words.json` sidecars for `narration.py`.

`narration.py build <slug> --require-alignment` prefers `audio/raw/<clip>.words.json` (`assembled_spans`): a list of
`[start, end]` in natural seconds relative to `speech_span()`'s first voice sample (`a`), one per `spoken_words()` token,
monotonic non-overlapping, `0 <= s < e <= (b - a) / SR_ALIGN`. Edge-TTS emits `WordBoundary` events on the same stream
it synthesizes, so captions follow the real synthesized phonemes without PocketSphinx guessing on Minecraft words
(`totem`, `evoker`, `vexes`, `pillagers`). If Edge splits/merges a contraction or numeral differently from the script,
a token reconciler merges/splits boundary spans by `narration.bare()`; if reconciliation cannot match 1:1, no sidecar
is written and `narration.py` falls back to strict PocketSphinx alignment (never silent interpolation).

Usage:
  python scripts/edge_align.py <slug> [--voice en-US-GuyNeural] [--rate +0%] [--only 01-hook,02-town]
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import narration  # noqa: E402


def alnum(word: str) -> str:
    """Apostrophe/hyphen-insensitive comparison key: who'd == who + 'd, twenty-five == twenty + five."""
    return re.sub(r"[^a-z0-9]", "", word.lower())


def reconcile(want: list[str], got: list[tuple[float, float, str]]) -> list[tuple[float, float]] | None:
    """Map Edge WordBoundary tokens onto script `spoken_words` tokens 1:1 (merge split contractions / split compounds)."""
    want_keys = [alnum(w) for w in want if alnum(w)]
    got_keys = [alnum(t) for _, _, t in got]
    out: list[tuple[float, float]] = []
    i = j = 0
    while i < len(want_keys):
        if j >= len(got):
            return None
        target = want_keys[i]
        s0, e0, _ = got[j]
        if got_keys[j] == target:
            out.append((s0, e0))
            i += 1
            j += 1
            continue
        # 1) Merge k consecutive Edge tokens onto ONE script word (e.g. "who" + "'d" -> "who'd").
        acc, end = "", e0
        merged_hit = 0
        for k in range(1, min(4, len(got) - j) + 1):
            acc += got_keys[j + k - 1]
            end = got[j + k - 1][1]
            if acc == target:
                merged_hit = k
                break
            if len(acc) >= len(target):
                break
        if merged_hit:
            out.append((s0, end))
            i += 1
            j += merged_hit
            continue
        # 2) Split ONE long Edge token across m consecutive script words by syllable/length weight.
        split_hit = 0
        parts: list[str] = []
        for m in range(2, min(4, len(want_keys) - i) + 1):
            parts = want_keys[i : i + m]
            joined = "".join(parts)
            if joined == got_keys[j]:
                split_hit = m
                break
            if len(joined) >= len(got_keys[j]):
                break
        if split_hit:
            weights = [max(1.0, narration.syllables(x) + 0.25 * len(x)) for x in parts]
            tot = sum(weights)
            cur = s0
            acc_w = 0.0
            for idx, wt in enumerate(weights):
                acc_w += wt
                nxt_t = e0 if idx == split_hit - 1 else s0 + (e0 - s0) * (acc_w / tot)
                out.append((cur, nxt_t))
                cur = nxt_t
            i += split_hit
            j += 1
            continue
        return None
    return out if j == len(got) else None


async def synth_one(text: str, out_mp3: Path, voice: str, rate: str) -> list[tuple[float, float, str]]:
    import edge_tts

    kwargs = {"boundary": "WordBoundary"}
    try:
        comm = edge_tts.Communicate(text, voice=voice, rate=rate, **kwargs)
    except TypeError:
        comm = edge_tts.Communicate(text, voice=voice, rate=rate)
    bounds: list[tuple[float, float, str]] = []
    tmp = out_mp3.with_suffix(".mp3.part")
    with open(tmp, "wb") as fh:
        async for ch in comm.stream():
            typ = ch.get("type")
            if typ == "audio":
                fh.write(ch["data"])
            elif typ in ("WordBoundary", "wordboundary"):
                off = float(ch.get("offset", ch.get("Offset", 0))) / 1e7
                dur = float(ch.get("duration", ch.get("Duration", 0))) / 1e7
                tok = str(ch.get("text", ch.get("Text", "")))
                if alnum(tok):
                    bounds.append((off, off + max(0.03, dur), tok))
    tmp.replace(out_mp3)
    return bounds


def write_sidecar(mp3: Path, words: list[str], bounds: list[tuple[float, float, str]]) -> str:
    pairs = reconcile(words, bounds)
    if pairs is None:
        return f"token mismatch (script {len(words)} vs edge {len(bounds)}); PocketSphinx will align"
    xn = narration.decode(str(mp3), narration.SR_ALIGN)
    a, b = narration.speech_span(xn, narration.SR_ALIGN)
    t0 = a / narration.SR_ALIGN
    raw_dur = (b - a) / narration.SR_ALIGN
    spans: list[list[float]] = []
    prev_e = 0.0
    for i, (s, e) in enumerate(pairs):
        s1 = max(prev_e, s - t0)
        e1 = max(s1 + 0.02, e - t0)
        spans.append([s1, e1])
        prev_e = e1
    # Fit inside [0, raw_dur] if the last boundary overshoots the trimmed tail by a few ms: one uniform tiny
    # squeeze (<= ~2%) keeps every interval strictly ordered with zero overlap-repair distortion.
    if spans and spans[-1][1] > raw_dur - 0.004:
        target_end = max(0.05, raw_dur - 0.004)
        over = spans[-1][1] - target_end
        if over > 0.25:
            return f"tail overshoot {over:.3f}s > {raw_dur:.3f}s; PocketSphinx will align"
        k = target_end / spans[-1][1]
        spans = [[max(0.0, s * k), e * k] for s, e in spans]
    rounded = [[round(s, 4), round(e, 4)] for s, e in spans]
    side = mp3.with_suffix(".words.json")
    side.write_text(json.dumps(rounded), encoding="utf-8")
    if narration.assembled_spans(str(mp3), len(words), raw_dur) is None:
        side.unlink(missing_ok=True)
        return "sidecar failed assembled_spans validation; PocketSphinx will align"
    return f"{len(rounded)} word spans ({raw_dur:.2f}s speech)"


async def run(slug: str, voice: str, rate: str, only: set[str]) -> int:
    if narration.np is None:
        sys.exit("edge_align.py needs numpy (pip install numpy)")
    clips = narration.read_script(slug)
    is_mc = narration.is_mc_project(slug)
    raw_dir = Path(narration.project_dir(slug)) / "audio" / "raw" if is_mc else ROOT / "public" / "audio" / slug / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    ok = 0
    for clip in clips:
        name = clip["name"]
        if only and name not in only:
            continue
        text = " ".join(c["text"] for c in clip["cues"])
        words = [w for c in clip["cues"] for w in narration.spoken_words(c["text"])]
        mp3 = raw_dir / f"{name}.mp3"
        last_err: Exception | None = None
        for attempt in range(3):
            try:
                bounds = await synth_one(text, mp3, voice, rate)
                last_err = None
                break
            except Exception as e:  # transient 403 / socket reset from Edge endpoint
                last_err = e
                await asyncio.sleep(1.5 * (attempt + 1))
        if last_err is not None:
            raise SystemExit(f"Edge-TTS failed for {name}: {last_err}")
        note = write_sidecar(mp3, words, bounds)
        if note.startswith(f"{len(words)} word spans"):
            ok += 1
        print(f"  {name:<16} {note}")
    print(f"edge_align: {ok}/{len([c for c in clips if not only or c['name'] in only])} clips with exact WordBoundary sidecars")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("slug")
    ap.add_argument("--voice", default=os.environ.get("MC_TTS_VOICE", "en-US-GuyNeural"))
    ap.add_argument("--rate", default=os.environ.get("MC_TTS_RATE", "+0%"))
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    only = {x.strip() for x in args.only.split(",") if x.strip()}
    return asyncio.run(run(args.slug, args.voice, args.rate, only))


if __name__ == "__main__":
    raise SystemExit(main())
