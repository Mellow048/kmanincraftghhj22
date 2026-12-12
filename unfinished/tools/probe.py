#!/usr/bin/env python3
"""Look at a shot in numbers, on a machine that cannot render: the camera pose, a text map of the frame (what the
lens sees and how far away it is, with every figure drawn in), each figure's screen box, and line-of-sight probes.

  nice -n 19 python3 -I probe.py <slug> <SID> [f,f,...] [--pts x,y,z ...] [--rows 24] [--cols 11] [--env ID]

Columns run left to right (x 0..1 of the frame), rows top to bottom. Marks: @ # = within a metre of a wall,
+ - . farther, ':' beyond 30 m, ' ' nothing (sky), g glass, v plant / ladder. Figures are letters.
Run it after localgate.py (it reads that dry build's direction.json).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import localgate as L  # noqa: E402

from mcshort import core  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("sid")
    ap.add_argument("frames", nargs="?", default="0")
    ap.add_argument("--pts", nargs="*", default=[])
    ap.add_argument("--rows", type=int, default=24)
    ap.add_argument("--cols", type=int, default=11)
    a = ap.parse_args()

    import gate  # noqa: E402
    from check.motion import View, cam_at, hash_id, path_at  # noqa: E402

    gate.grid = lambda p: L.VoxelGrid(Path(p).parent.name)
    core.init(a.slug, "dry")
    plan = json.loads((core.OUT / "plan.json").read_text(encoding="utf-8"))["shots"]
    shot = next(s for s in plan if s["shotId"] == a.sid)
    d = json.loads((core.OUT / "direction.json").read_text(encoding="utf-8"))["shots"][a.sid]
    spec = json.loads((core.P / "anim" / "autokey.json").read_text(encoding="utf-8"))
    heights = {k: float(v.get("h", 1.8)) for k, v in spec["cast"].items()}
    g = L.VoxelGrid(shot["environmentId"])
    states = L.cells_of(shot["environmentId"])
    figs = gate.figures(d, g.meta())
    n = shot["endFrame"] - shot["startFrame"]
    print(f"{a.sid}  set {shot['environmentId']}  {n} frames  cut={d.get('cut')}  tags={d.get('tags')}")
    letters = {}
    for i, fid in enumerate(sorted(figs)):
        letters[fid] = {"kid": "K", "bro": "B", "mom": "M"}.get(fid) or "zxvcnpqgrs"[i % 10]
    seed = hash_id(a.sid)

    def march(V, ray, sc, t_max=80.0, step=0.04):
        ts = np.arange(0.05, t_max, step)
        P = V.pos + np.outer(ts, ray)
        hit = sc.blocks_view(P)
        if hit.any():
            i = int(np.argmax(hit))
            return float(ts[i]), P[i]
        return None, None

    for f in [int(x) for x in a.frames.split(",") if x.strip() != ""]:
        f = max(0, min(n - 1, f))
        sc = gate.Scene(g, gate.changes(d, core.STAGE), f)
        pos, look, fov = cam_at(d, f, seed)
        V = View(pos, look, fov)
        print(f"\n f{f}/{n - 1}  cam ({pos[0]:.2f},{pos[1]:.2f},{pos[2]:.2f})  look ({look[0]:.2f},{look[1]:.2f},{look[2]:.2f})  fov {fov:.1f}")
        depth = [[None] * a.cols for _ in range(a.rows)]
        grid = [[" "] * a.cols for _ in range(a.rows)]
        for r in range(a.rows):
            sy = (r + 0.5) / a.rows
            for c in range(a.cols):
                sx = (c + 0.5) / a.cols
                t, P = march(V, V.ray(sx, sy), sc)
                depth[r][c] = t
                if t is None:
                    continue
                code, kid = sc.codes(np.array([P]))
                k = int(code[0])
                grid[r][c] = "@" if t < 0.6 else "#" if t < 1.5 else "+" if t < 3 else "=" if t < 6 else "-" if t < 12 else "." if t < 30 else ":"
                if k == L.SOFT:
                    grid[r][c] = "v"
                elif k == L.CLEAR:
                    grid[r][c] = "g"
                st = states.get(tuple(int(x) for x in np.floor(P)), "")
                if "redstone_lamp" in st:
                    grid[r][c] = "L" if "lit=true" in st else "o"
                elif st == "lantern":
                    grid[r][c] = "L"
        for fid, fg in figs.items():
            keys = fg.get("keys")
            if not keys:
                continue
            st = path_at(keys, f)
            if st is None or st["hidden"]:
                continue
            at, h = st["at"], heights.get(fid, fg["h"])
            for dy in np.linspace(0.04, h - 0.04, 23):
                for dx in (-0.2, -0.1, 0.0, 0.1, 0.2):
                    p = V.project([at[0] + dx, at[1] + dy, at[2]])
                    if p is None:
                        continue
                    sx, sy, z = p
                    if not (0 <= sx < 1 and 0 <= sy < 1):
                        continue
                    r, c = int(sy * a.rows), int(sx * a.cols)
                    if depth[r][c] is None or z < depth[r][c] + 0.05:
                        grid[r][c] = letters[fid]
        print("      " + "".join(("|" if c == int(a.cols * 0.84) else " ") for c in range(a.cols)) + "  (right edge of the Shorts safe zone)")
        for r in range(a.rows):
            edge = "-" if r == int(a.rows * 0.75) else " "
            print(f"  {r:2d} {edge} " + "".join(grid[r]) + f" {edge}")
        for fid in sorted(figs):
            keys = figs[fid].get("keys")
            if not keys:
                continue
            st = path_at(keys, f)
            if st is None:
                continue
            at, h = st["at"], heights.get(fid, figs[fid]["h"])
            pf, ph = V.project(at), V.project([at[0], at[1] + h, at[2]])
            box = "-" if pf is None or ph is None else f"x {pf[0]:.2f}..{ph[0]:.2f}  y {ph[1]:.2f}..{pf[1]:.2f}  depth {pf[2]:.1f}"
            a_mid = [at[0], at[1] + h * 0.62, at[2]]
            v = np.array(a_mid) - np.array(pos)
            t, P = march(V, v / (np.linalg.norm(v) or 1.0), sc, t_max=float(np.linalg.norm(v)) - 0.12)
            seen = "in the open" if t is None else f"hidden behind cell {tuple(int(x) for x in np.floor(P))} at {t:.1f} m"
            print(f"      {fid:6s} {letters[fid]} at ({at[0]:.2f},{at[1]:.2f},{at[2]:.2f}) face {st['facing'] if st['facing'] is not None else 0:6.1f} "
                  f"{'HIDDEN' if st['hidden'] else box:46s} {seen}")
        for ptxt in a.pts:
            q = [float(x) for x in ptxt.split(",")]
            pr = V.project(q)
            v = np.array(q) - np.array(pos)
            t, P = march(V, v / (np.linalg.norm(v) or 1.0), sc, t_max=float(np.linalg.norm(v)) - 0.06)
            where = "off frame" if pr is None else f"screen ({pr[0]:.2f},{pr[1]:.2f}) depth {pr[2]:.1f}"
            print(f"      pt {ptxt:>18s}  {where:38s}  " + ("visible" if t is None else f"BLOCKED by cell {tuple(int(x) for x in np.floor(P))} at {t:.1f} m"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
