#!/usr/bin/env python3
"""
check_anchors.py — the anchor book must cover everything the staging and the sets name.

The 2026-12-05 rebuild staged a film against an anchors.json still describing the rejected 16-shot version: the
camera marks it names (detail:bell, detail:handover, ...) did not exist, so `mcshort/build.py` died with
KeyError "no anchor spot 'detail:gate'" after a full CI round. This runs the same lookups locally, before dispatch.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main(argv: list[str]) -> int:
    projects = argv[1:] or [p.name for p in (ROOT / "projects").iterdir() if p.is_dir()]
    bad = 0
    for slug in projects:
        proj = ROOT / "projects" / slug
        af = proj / "sets" / "anchors.json"
        if not af.is_file():
            continue
        a = json.loads(af.read_text(encoding="utf-8"))
        spots = set(a.get("spots") or {})
        cams = set(a.get("cameras") or {})
        marks = set(a.get("landmarks") or {})
        errs = []

        # 1. every camera mark a set declares has a base view here (core.named_cam resolves by id)
        for f in sorted((proj / "sets").glob("*.voxel.json")):
            for cam in json.loads(f.read_text(encoding="utf-8")).get("cameras") or []:
                if cam["id"] not in cams:
                    errs.append(f"{f.name}: mark '{cam['id']}' is not in anchors cameras")

        # 2. every string a staging spec uses as a subject/spot/place resolves
        for f in sorted((proj / "anim").glob("*.py")):
            src = f.read_text(encoding="utf-8")
            for kind, name in re.findall(r'["\']([a-z]+):([a-z0-9\-]+)["\']', src):
                if kind == "spot" and name not in spots:
                    errs.append(f"{f.name}: spot:{name} is not in anchors spots")
                elif kind in ("detail", "landmark") and name not in marks:
                    errs.append(f"{f.name}: {kind}:{name} is not in anchors landmarks")
                elif kind == "cam" and name not in cams:
                    errs.append(f"{f.name}: cam:{name} is not in anchors cameras")
        if errs:
            bad += 1
            print(f"FAIL {slug}")
            for e in errs:
                print(f"   - {e}")
        else:
            print(f"ok   {slug}  ({len(spots)} spots, {len(cams)} cameras, {len(marks)} landmarks)")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
