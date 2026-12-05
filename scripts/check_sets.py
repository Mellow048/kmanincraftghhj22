#!/usr/bin/env python3
"""
check_sets.py — the staging checks that matter, run locally before CI.

`mc-stage` needs the extracted Mojang manifest, which only exists in CI, so every
set error cost a full render dispatch to discover (three rounds: no camera mark,
multipart blocks, a mark inside a leaf). This reproduces the checks that need
nothing but the set file itself:

  * ops and cameras are non-empty (zod .min(1))
  * every op's palette key is defined (UNKNOWN_PALETTE_KEY)
  * every camera mark's eye point is not inside a solid block (CAMERA_INSIDE_BLOCK)
  * every prop has exactly one of item/block and exactly one of at/heldBy
  * no block the voxel renderer cannot draw (multipart / none shapes)

Usage:  python3 scripts/check_sets.py [project ...]
Exit 1 on any error, so it can gate a commit.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# block shapes the voxel renderer refuses (multipart models it has not learned, and "none")
NO_DRAW = {
    # multipart model groups: mc-stage reported "UNSUPPORTED_SHAPE" for these three on 2026-12-05
    "oak_fence", "oak_fence_gate", "cobblestone_wall", "iron_bars", "chest", "white_bed", "red_bed", "oak_door",
    "campfire", "wheat", "flower_pot", "glass_pane",
}
# cube, cross, fluid and model shapes are fine - that includes slabs, stairs, torches, lanterns, rails, lily pads,
# ladders and trapdoors. Only what mc-stage has actually refused belongs above.
# ^ slabs/stairs/cross/fluid are drawable: `supportedShapes` is cube, cross, fluid, model, so this list only
#   holds the multipart/none ones. Kept explicit so a reviewer can see why each is out.

SOLID_SHAPES = ("cube", "model", "multipart")


def expand(ops: list[dict]) -> dict[tuple[int, int, int], str]:
    grid: dict[tuple[int, int, int], str] = {}
    for op in ops:
        kind = op["op"]
        if kind == "block":
            grid[tuple(op["at"])] = op["block"]
            continue
        a, b = op["from"], op["to"]
        lo = [min(p, q) for p, q in zip(a, b)]
        hi = [max(p, q) for p, q in zip(a, b)]
        for x in range(lo[0], hi[0] + 1):
            for y in range(lo[1], hi[1] + 1):
                for z in range(lo[2], hi[2] + 1):
                    edge_x = x in (lo[0], hi[0])
                    edge_y = y in (lo[1], hi[1])
                    edge_z = z in (lo[2], hi[2])
                    if kind == "hollow" and not (edge_x or edge_y or edge_z):
                        continue
                    if kind == "walls" and not (edge_x or edge_z):
                        continue
                    grid[(x, y, z)] = op.get("block") if kind != "replace" else op["with"]
    return grid


def check(path: Path) -> list[str]:
    d = json.loads(path.read_text(encoding="utf-8"))
    errs: list[str] = []
    pal = d.get("palette") or {}
    if not d.get("ops"):
        errs.append("ops is empty (schema requires >= 1)")
    if not d.get("cameras"):
        errs.append("cameras is empty (schema requires >= 1)")
    for i, op in enumerate(d.get("ops") or []):
        key = op.get("block")
        if key is not None and key not in pal:
            errs.append(f"op {i} uses palette key '{key}', which the palette does not define")
        if op["op"] == "replace" and op.get("with") not in pal:
            errs.append(f"op {i} replaces with palette key '{op.get('with')}', which is not defined")
    for key, blk in pal.items():
        base = blk.split("[")[0]
        if base in NO_DRAW:
            errs.append(f"palette '{key}': {base} is a shape the voxel renderer cannot draw")
    grid = expand(d.get("ops") or [])
    for cam in d.get("cameras") or []:
        x, y, z = cam["position"]
        cell = (int(x // 1), int(y // 1), int(z // 1))
        if cell in grid:
            errs.append(f"camera '{cam['id']}' at {list(cam['position'])} is inside block "
                        f"'{grid[cell]}' at {list(cell)}")
        if y < 1.3:                     # below chest height it is inside a body, not above one
            errs.append(f"camera '{cam['id']}' is at y={y}, inside the cast it frames")
    for p in d.get("props") or []:
        if ("item" in p) == ("block" in p):
            errs.append(f"prop '{p.get('id')}' must be exactly one of item/block")
        if (p.get("at") is None) == (p.get("heldBy") is None):
            errs.append(f"prop '{p.get('id')}' must be exactly one of at/heldBy")
    return errs


def main(argv: list[str]) -> int:
    projects = argv[1:] or [p.name for p in (ROOT / "projects").iterdir() if p.is_dir()]
    bad = 0
    for proj in projects:
        for f in sorted((ROOT / "projects" / proj / "sets").glob("*.voxel.json")):
            errs = check(f)
            if errs:
                bad += 1
                print(f"FAIL {f.relative_to(ROOT)}")
                for e in errs:
                    print(f"   - {e}")
            else:
                print(f"ok   {f.relative_to(ROOT)}")
    print(f"\n{bad} set(s) with errors")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
