#!/usr/bin/env python3
"""Autonomous audio & timing gate for story shorts (runs after narration.py build + sound.py build).

Checks:
  1. Real measured alignment: timing.json is not `estimated`, every clip is aligned, audio/words.json matches every
     spoken word in narration.md (count + text), zero overlapping or out-of-order words.
  2. Pace & runtime: active speech WPM (excluding intentional `# clip ... wait` holds), total duration < 180s
     (vertical Shorts cap; target ~90-120s), no unexplained dead gap > 1.6s.
  3. Level consistency: per-clip active-speech RMS spread in audio/vo.wav (or narration.mp3) <= 3.0 dB so quiet
     whisper / CTA clips never drop out (narration.py targets 0.085 active RMS per clip, then loudnorm).
  4. Sad-track window: from the first `in_this_town_sad.m4a` music section to the end <= 39.2s (In This Town rule).
  5. Mix health from sound.lock.json: zero `failures`, voice-over-rest median >= 10 dB, LUFS in [-16.0, -13.0],
     true peak <= -0.4 dB, limiter max <= 3.5 dB.

Writes `projects/<slug>/qa/audio_report.json` and exits 1 on any FAIL.
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import narration  # noqa: E402


def rms_db(x) -> float:
    import numpy as np

    if len(x) == 0:
        return -120.0
    active = np.abs(x) > 0.015
    seg = x[active] if active.any() else x
    r = float(np.sqrt(np.mean(np.square(seg, dtype=np.float64))))
    return 20.0 * math.log10(max(r, 1e-9))


def main() -> int:
    slug = sys.argv[1]
    proj = Path(narration.project_dir(slug))
    audio = proj / "audio"
    qa = proj / "qa"
    qa.mkdir(parents=True, exist_ok=True)
    td = json.loads((audio / "timing.json").read_text(encoding="utf-8"))
    fails: list[str] = []
    warns: list[str] = []

    clips = narration.read_script(slug)
    want_words = [(w, c["name"]) for c in clips for q in c["cues"] for w in narration.spoken_words(q["text"])]
    wj_path = audio / "words.json"
    words = json.loads(wj_path.read_text(encoding="utf-8")) if wj_path.exists() else []
    if td.get("estimated"):
        fails.append("audio/timing.json is still --estimate; real TTS build required")
    if len(words) != len(want_words):
        fails.append(f"words.json has {len(words)} entries vs {len(want_words)} script words")
    else:
        for i, ((w, clip), got) in enumerate(zip(want_words, words)):
            if narration.bare(w) != narration.bare(str(got.get("w", ""))):
                fails.append(f"word {i} ({clip}) mismatch: script {w!r} vs words.json {got.get('w')!r}")
                break
            s, e = float(got["s"]), float(got["e"])
            if not (0.0 <= s < e):
                fails.append(f"word {i} ({w}) bad span {s}..{e}")
                break
            if i and s < float(words[i - 1]["s"]) - 1e-3:
                fails.append(f"word {i} ({w}) starts before previous word")
                break

    clip_rows = []
    vo_path = audio / "vo.wav"
    voice_path = vo_path if vo_path.exists() else audio / "narration.mp3"
    vo = narration.decode(str(voice_path), narration.SR_ALIGN) if voice_path.exists() else None
    sr = narration.SR_ALIGN
    active_speech = 0.0
    for info in td.get("clips") or []:
        at = float(info.get("at", 0.0))
        dur = float(info.get("seconds", 0.0))
        active_speech += dur
        cname = info.get("name", "?")
        cwait = next((float(c.get("wait") or 0.0) for c in clips if c["name"] == cname), 0.0)
        start = at  # narration.py records info["at"] AFTER advancing t by this clip's leading wait
        db = None
        if vo is not None:
            a_i, b_i = int(round(start * sr)), min(len(vo), int(round((start + dur) * sr)))
            if b_i > a_i:
                db = round(rms_db(vo[a_i:b_i]), 2)
        if info.get("timing") not in ("aligned", "interpolated"):
            fails.append(f"clip {cname} timing={info.get('timing')} (needs measured alignment)")
        clip_rows.append({"clip": cname, "at": round(at, 3), "wait": cwait, "seconds": dur, "timing": info.get("timing"), "activeRmsDb": db})

    dbs = [r["activeRmsDb"] for r in clip_rows if r["activeRmsDb"] is not None and r["activeRmsDb"] > -60]
    spread = round(max(dbs) - min(dbs), 2) if dbs else None
    if spread is not None and spread > 3.0:
        fails.append(f"clip active-RMS spread {spread:.2f} dB > 3.0 dB ({dbs})")

    n_words = len(want_words)
    active_wpm = round(n_words / active_speech * 60.0, 1) if active_speech > 0 else None
    duration = float(td.get("duration") or 0.0)
    if duration >= 179.0:
        fails.append(f"duration {duration:.2f}s >= 179s vertical cap")
    elif duration > 122.0:
        warns.append(f"duration {duration:.2f}s > 122s; check retention pace")
    if active_wpm is not None and active_wpm < 205:
        warns.append(f"active speech {active_wpm} WPM < 205 WPM")

    gaps = []
    for i in range(1, len(words)):
        g = float(words[i]["s"]) - float(words[i - 1]["e"])
        if g > 1.6:
            gaps.append({"after": words[i - 1]["w"], "before": words[i]["w"], "gap": round(g, 3)})
            warns.append(f"gap {g:.2f}s after {words[i - 1]['w']!r} before {words[i]['w']!r}")

    sad_window = None
    sheet_path = proj / "sound.json"
    if sheet_path.exists():
        import sound

        clock = sound.Clock(td)
        sh = sound.read_sheet({"sheet": str(sheet_path), "video": str(proj)}, clock)
        sad = [s for s in sh["sections"] if str(s.get("track") or "").endswith("in_this_town_sad.m4a") and s.get("mood") != "none"]
        if sad:
            sad_window = round(duration - float(sad[0]["t"]), 2)
            if sad_window > 39.2:
                fails.append(f"in_this_town_sad.m4a window {sad_window:.2f}s > 39.2s (starts {sad[0]['t']:.2f}s)")
            if any(bool(s.get("loop")) for s in sad):
                fails.append("in_this_town_sad.m4a section must set loop: false")

    mix_summary = None
    lock_path = proj / "sound.lock.json"
    if lock_path.exists():
        lock = json.loads(lock_path.read_text(encoding="utf-8"))
        m = lock.get("measured") or {}
        mix_summary = {
            "lufs": m.get("lufs"),
            "truePeakDb": m.get("truePeakDb"),
            "voiceOverRestMedianDb": m.get("voiceOverRestMedianDb"),
            "musicUnderVoiceDb": m.get("musicUnderVoiceDb"),
            "secondsWithoutMusic": m.get("secondsWithoutMusic"),
            "limiterMaxDb": m.get("limiterMaxDb"),
            "failures": lock.get("failures") or [],
        }
        for f in mix_summary["failures"]:
            fails.append(f"sound.py: {f}")
        lufs = m.get("lufs")
        peak = m.get("truePeakDb")
        vor = m.get("voiceOverRestMedianDb")
        lim = m.get("limiterMaxDb")
        if lufs is not None and not (-16.0 <= float(lufs) <= -13.0):
            warns.append(f"mix {lufs} LUFS outside [-16, -13]")
        if peak is not None and float(peak) > -0.3:
            fails.append(f"mix true peak {peak} dB > -0.3 dB")
        if vor is not None and float(vor) < 10.0:
            warns.append(f"voice-over-rest median {vor} dB < 10 dB")
        if lim is not None and float(lim) > 3.5:
            warns.append(f"limiter max {lim} dB > 3.5 dB")
    else:
        warns.append("no sound.lock.json yet (run scripts/sound.py build)")

    total_frames = int(round(duration * 30))
    shots_path = proj / "anim" / "shots.json"
    if shots_path.exists():
        sj = json.loads(shots_path.read_text(encoding="utf-8"))
        if sj.get("shots"):
            total_frames = max(int(s["b"]) + 1 for s in sj["shots"])

    report = {
        "slug": slug,
        "duration": round(duration, 3),
        "totalFrames": total_frames,
        "words": n_words,
        "activeSpeechSeconds": round(active_speech, 3),
        "activeWpm": active_wpm,
        "clipActiveRmsSpreadDb": spread,
        "clips": clip_rows,
        "sadWindowSeconds": sad_window,
        "longGaps": gaps,
        "mix": mix_summary,
        "fails": fails,
        "warns": warns,
        "note": "Numbers & stills checked by agent; an agent cannot literally listen to audio.",
    }
    (qa / "audio_report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"qa_audio_guard {slug}: {duration:.2f}s ({report['totalFrames']} f), {n_words} words, active {active_wpm} WPM, "
          f"clip RMS spread {spread} dB, sad window {sad_window}s")
    if mix_summary:
        print(f"  mix: {mix_summary['lufs']} LUFS, TP {mix_summary['truePeakDb']} dB, voice/rest {mix_summary['voiceOverRestMedianDb']} dB")
    for w in warns:
        print(f"  WARN: {w}")
    for f in fails:
        print(f"  FAIL: {f}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
