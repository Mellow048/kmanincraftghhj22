#!/usr/bin/env python3
"""
check_anchors.py — the anchor book must cover everything the staging and the sets name, and every `@word` anchor
must be a word that is actually spoken inside that shot.

Two faults this catches, both of which cost a CI round in the 2026-12-05 rebuild:

  * a stale anchor book: the staging named detail:bell, detail:handover and eight camera marks the book did not
    have, so `mcshort/build.py` died with KeyError "no anchor spot 'detail:gate'".
  * a word-anchored act on a word that is not in its line: 36 of 36 checked anchors were silent no-ops (the act
    fired nowhere, or fired at frame 0), and `mcshort/build.py` refuses the shot with KeyError "02: no 'lantern'".

Usage:  python3 scripts/check_anchors.py [project ...]
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def norm(w: str) -> str:
    return w.lower().strip(".,!?;:'\u2019\u201c\u201d()[]")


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
        errs: list[str] = []

        # 1. every camera mark a set declares has a base view here (core.named_cam resolves by id)
        for f in sorted((proj / "sets").glob("*.voxel.json")):
            for cam in json.loads(f.read_text(encoding="utf-8")).get("cameras") or []:
                if cam["id"] not in cams:
                    errs.append(f"{f.name}: mark '{cam['id']}' is not in anchors cameras")

        # 2. every string a staging spec uses as a subject/spot/place resolves
        for f in sorted((proj / "anim").glob("*.py")):
            src = f.read_text(encoding="utf-8")
            for kind, name in re.findall(r"""["']([a-z]+):([a-z0-9\-]+)["']""", src):
                if kind == "spot" and name not in spots:
                    errs.append(f"{f.name}: spot:{name} is not in anchors spots")
                elif kind in ("detail", "landmark") and name not in marks:
                    errs.append(f"{f.name}: {kind}:{name} is not in anchors landmarks")
                elif kind == "cam" and name not in cams:
                    errs.append(f"{f.name}: cam:{name} is not in anchors cameras")

        # 3. every @word anchor is spoken inside the shot it is keyed on
        spec_file = proj / "anim" / "autokey.json"
        wf = proj / "audio" / "words.json"
        sj = proj / "anim" / "shots.json"
        if spec_file.is_file() and wf.is_file() and sj.is_file():
            spec = json.loads(spec_file.read_text(encoding="utf-8"))["shots"]
            words = json.loads(wf.read_text(encoding="utf-8"))
            fps = json.loads(sj.read_text(encoding="utf-8")).get("fps", 30)
            shots = {s["id"]: (s["a"], s["b"]) for s in json.loads(sj.read_text(encoding="utf-8"))["shots"]}
            for sid, s in spec.items():
                if sid not in shots:
                    continue
                a0, b0 = shots[sid]
                said = {norm(w["w"]) for w in words if a0 <= round(w["s"] * fps) <= b0}
                for who, lst in (s.get("acts") or {}).items():
                    for act in lst:
                        tgt = act.get("target")
                        if tgt is not None and not (isinstance(tgt, list) and len(tgt) == 3):
                            errs.append(f"{sid}: {who} {act.get('kind')} target is {tgt!r}, not a point "
                                        f"(the gate unpacks it as [x, y, z] and raises)")
                        for k in ("f", "f2"):
                            v = act.get(k)
                            if isinstance(v, str) and v.startswith("@"):
                                if norm(v[1:]) not in said:
                                    errs.append(f"{sid}: {who} {act['kind']} anchored on @{v[1:]}, which is not "
                                                f"spoken in that shot ({' '.join(sorted(said))[:60]})")
                for who, fs in (s.get("figs") or {}).items():
                    st = (fs or {}).get("walk", {}).get("start")
                    if isinstance(st, str) and st.startswith("@") and norm(st[1:]) not in said:
                        errs.append(f"{sid}: {who} walk start anchored on @{st[1:]}, not spoken in that shot")
        # 4. no figure standing inside a block (mc-stage: INSIDE_BLOCK, "mob smith is inside block os")
        spec_file = proj / "anim" / "autokey.json"
        if spec_file.is_file():
            sys.path.insert(0, str(ROOT / "scripts"))
            from check_sets import expand  # noqa: PLC0415
            spec = json.loads(spec_file.read_text(encoding="utf-8"))
            grids = {}
            for f in sorted((proj / "sets").glob("*.voxel.json")):
                d = json.loads(f.read_text(encoding="utf-8"))
                grids[d["id"]] = expand(d.get("ops") or [])
            height = {k: float((v or {}).get("h") or 1.8) for k, v in (spec.get("cast") or {}).items()}
            for sid, s in spec["shots"].items():
                grid = grids.get(s.get("set")) or {}
                for fid, fs in (s.get("figs") or {}).items():
                    fs = fs or {}
                    # a walk route crosses ground a static spot never touches: sample every leg, not just `at`
                    pts = [fs["at"]] if fs.get("at") else []
                    walk = fs.get("walk")
                    if walk:
                        vias = [[float(c) for c in v] for v in walk.get("via") or []]
                        for a, b in zip(vias, vias[1:]):
                            steps = max(2, int(math.dist((a[0], a[2]), (b[0], b[2])) / 0.25))
                            pts += [[a[i] + (b[i] - a[i]) * k / steps for i in range(3)] for k in range(steps + 1)]
                        pts = pts or vias
                    h = height.get(fid, 1.8)
                    for at in pts:
                        for dx in (-0.3, 0.0, 0.3):
                            for dz in (-0.3, 0.0, 0.3):
                                x = int(math.floor(at[0] + dx))
                                z = int(math.floor(at[2] + dz))
                                for y in range(int(math.floor(at[1])), int(math.floor(at[1] + h))):
                                    if (x, y, z) in grid:
                                        errs.append(f"{sid}: {fid} passes through block '{grid[(x, y, z)]}' at "
                                                    f"{[x, y, z]} (at {[round(v, 1) for v in at]})")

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
