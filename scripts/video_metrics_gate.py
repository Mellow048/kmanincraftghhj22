#!/usr/bin/env python3
"""video_metrics_gate.py — Post-render MP4 visual-baseline gate (LUMA, SAT, MOTION_YAVG).

Measures rendered MP4 outputs with ffmpeg (`signalstats` + `tblend=all_mode=difference`)
using the exact same formula used to benchmark the reference hits in
`docs/REFERENCE_BASELINE_CARD.md` and `topics/simulation/ANALYSIS.md`.

Hard floors are calibrated strictly below the verified reference hits (with safe headroom
for dark story acts) so dark, washed-out, or frozen renders cannot publish silently.

Pure Python stdlib + ffmpeg (runs inside GitHub Actions `deliver` job — NO laptop rendering).
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Calibrated floors: (min_luma, min_sat, min_motion)
# Reference measurements (see docs/REFERENCE_BASELINE_CARD.md & topics/simulation/ANALYSIS.md):
#   - simulation ref:   LUMA 80.6-86.5 | SAT 16.8-20.4 | MOTION 6.08-6.44
#   - in-this-town:     Film #4 MOTION 2.65 | Feudalism 117.5 / 35.3 / 9.90 | Gary 145.4 luma
#   - server-lore refs: LUMA 123.1-126.7 | SAT 34.7-34.8 | MOTION 4.24-5.46
#   - explainer ref:    LUMA 108.4 | SAT 28.1 | MOTION 5.48
TOPIC_FLOORS: dict[str, tuple[float, float, float]] = {
    "simulation": (60.0, 12.0, 4.0),
    "in-this-town": (65.0, 18.0, 2.8),
    "server-lore": (90.0, 22.0, 3.2),
    "explainer": (82.0, 20.0, 3.5),
    "story-time": (65.0, 14.0, 1.8),
}
DEFAULT_FLOOR = (65.0, 16.0, 2.5)

_YAVG_RE = re.compile(r"lavfi\.signalstats\.YAVG=([0-9]+(?:\.[0-9]+)?)")
_SATAVG_RE = re.compile(r"lavfi\.signalstats\.SATAVG=([0-9]+(?:\.[0-9]+)?)")


def _find_ffmpeg_cmd() -> list[str]:
    if shutil.which("ffmpeg"):
        return ["ffmpeg"]
    if shutil.which("npx"):
        return ["npx", "--yes", "remotion", "ffmpeg"]
    raise RuntimeError("Neither `ffmpeg` nor `npx remotion ffmpeg` is available.")


def _parse_metadata_avg(stderr_or_stdout: str, pattern: re.Pattern[str]) -> float:
    vals = [float(m.group(1)) for m in pattern.finditer(stderr_or_stdout)]
    if not vals:
        return 0.0
    return sum(vals) / len(vals)


def measure_mp4(mp4_path: Path, *, sample_fps: float = 2.0, max_seconds: int = 180) -> dict[str, float]:
    """Measure average LUMA, SAT, and frame-diff MOTION_YAVG from an MP4 file."""
    ff = _find_ffmpeg_cmd()
    base = [*ff, "-hide_banner", "-nostats", "-t", str(max_seconds), "-i", str(mp4_path)]

    # Pass 1: luminance & saturation via signalstats
    r_col = subprocess.run(
        [*base, "-vf", f"fps={sample_fps},scale=320:-2,signalstats,metadata=print:file=-", "-f", "null", "-"],
        capture_output=True, text=True, check=False,
    )
    txt_col = (r_col.stdout or "") + "\n" + (r_col.stderr or "")
    luma = _parse_metadata_avg(txt_col, _YAVG_RE)
    sat = _parse_metadata_avg(txt_col, _SATAVG_RE)

    # Pass 2: frame-to-frame motion via tblend difference
    r_mot = subprocess.run(
        [*base, "-vf", f"fps={sample_fps},scale=320:-2,tblend=all_mode=difference,signalstats,metadata=print:file=-", "-f", "null", "-"],
        capture_output=True, text=True, check=False,
    )
    txt_mot = (r_mot.stdout or "") + "\n" + (r_mot.stderr or "")
    motion = _parse_metadata_avg(txt_mot, _YAVG_RE)
    return {
        "luma": round(luma, 2),
        "sat": round(sat, 2),
        "motion": round(motion, 2),
    }


def evaluate_metrics(metrics: dict[str, float], topic: str) -> list[str]:
    """Return list of human-readable floor violation strings (empty = PASS)."""
    min_luma, min_sat, min_motion = TOPIC_FLOORS.get(topic, DEFAULT_FLOOR)
    fails: list[str] = []
    if metrics["luma"] < min_luma:
        fails.append(f"PIXEL_LUMA_LOW ({topic}): LUMA={metrics['luma']:.2f} < {min_luma:.1f} floor (too dark/muddy)")
    if metrics["sat"] < min_sat:
        fails.append(f"PIXEL_SAT_LOW ({topic}): SAT={metrics['sat']:.2f} < {min_sat:.1f} floor (too washed out/desaturated)")
    if metrics["motion"] < min_motion:
        fails.append(f"PIXEL_MOTION_LOW ({topic}): MOTION={metrics['motion']:.2f} < {min_motion:.1f} floor (too static vs reference baseline)")
    return fails


def _resolve_topic(slug: str | None, topic_arg: str | None) -> str:
    if topic_arg:
        return topic_arg
    if slug:
        pj = ROOT / "projects" / slug / "anim" / "project.json"
        if pj.is_file():
            try:
                return str(json.loads(pj.read_text(encoding="utf-8")).get("topic") or "in-this-town")
            except Exception:
                pass
    return "in-this-town"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Gate rendered MP4 against reference LUMA/SAT/MOTION floors.")
    ap.add_argument("mp4", type=Path)
    ap.add_argument("--slug", default=None)
    ap.add_argument("--topic", default=None, choices=sorted(TOPIC_FLOORS))
    ap.add_argument("--sample-fps", type=float, default=2.0)
    ap.add_argument("--max-seconds", type=int, default=180)
    ap.add_argument("--warn-only", action="store_true")
    args = ap.parse_args(argv)

    if not args.mp4.is_file():
        print(f"FAIL: missing MP4 {args.mp4}", file=sys.stderr)
        return 1
    topic = _resolve_topic(args.slug, args.topic)
    metrics = measure_mp4(args.mp4, sample_fps=args.sample_fps, max_seconds=args.max_seconds)
    floors = TOPIC_FLOORS.get(topic, DEFAULT_FLOOR)
    print(
        f"video_metrics_gate [{topic}]: LUMA={metrics['luma']:.2f} (floor {floors[0]:.1f}), "
        f"SAT={metrics['sat']:.2f} (floor {floors[1]:.1f}), "
        f"MOTION={metrics['motion']:.2f} (floor {floors[2]:.1f})"
    )
    fails = evaluate_metrics(metrics, topic)
    for f in fails:
        prefix = "WARN" if args.warn_only else "FAIL"
        print(f"  {prefix}: {f}", file=sys.stderr)
    if fails and not args.warn_only:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
