#!/usr/bin/env python3
"""
frames.py — the frames worth looking at, for `sheet.yml` / `npm run shots -f`.

  python3 scripts/mcshort/frames.py <comp-or-slug> [--per-shot 2] [--base short]

Prints a comma-separated frame list: for every shot in the staged plan, the first frame of the shot and one
frame inside its action (`--per-shot 2`), so a contact sheet shows the cut, not just the pose. Reading
`plan.json` (already staged) means the frames follow the real word-aligned clock.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def plan_for(comp: str, base: str) -> Path | None:
    direct = ROOT / "public" / "mc-preview" / comp / base / "plan.json"
    if direct.is_file():
        return direct
    for p in sorted((ROOT / "projects").glob("*/anim/project.json")):
        cfg = json.loads(p.read_text(encoding="utf-8"))
        if comp in (cfg.get("comp"), cfg.get("comp60"), cfg.get("slug")):
            q = ROOT / "public" / "mc-preview" / cfg["slug"] / base / "plan.json"
            return q if q.is_file() else None
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("comp")
    ap.add_argument("--base", default="short")
    ap.add_argument("--per-shot", type=int, default=2)
    ap.add_argument("--shots", default="", help="limit to these ids (comma separated)")
    args = ap.parse_args()

    p = plan_for(args.comp, args.base)
    if not p:
        sys.exit(f"frames: no staged plan for {args.comp} — run scripts/stage_composition.py first")
    plan = json.loads(p.read_text(encoding="utf-8"))
    want = {s for s in args.shots.split(",") if s}
    out: list[int] = []
    for s in plan.get("shots", []):
        if want and s["shotId"] not in want:
            continue
        a, b = int(s["startFrame"]), int(s["endFrame"])
        n = max(1, args.per_shot)
        picks = [a] + [a + round((b - a) * k / n) for k in range(1, n)]
        for f in picks:
            if f not in out:
                out.append(f)
    print(",".join(str(f) for f in out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
