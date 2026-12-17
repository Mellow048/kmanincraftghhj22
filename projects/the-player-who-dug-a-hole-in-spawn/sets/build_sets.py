#!/usr/bin/env python3
"""Procedural sets for `the-player-who-dug-a-hole-in-spawn` (Server Lore).

Six variants:
  - spawn             (01..04, 27): day plaza, open dug hole in the center.
  - spawn-dusk        (05..06):     sunset plaza, hole sealed with smooth stone.
  - spawn-night       (07..09):     night plaza, sealed stone + dark quiet.
  - spawn-storm       (15..19):     night storm plaza, sealed stone.
  - spawn-storm-open  (20):         night storm plaza, hole broken open again.
  - bunker            (10..14, 21..26): warm cozy lantern room under spawn
                        (8 beds, chest, bread, signs are staged as raw FX per shot).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

HOLE_CELLS = [(x, -1, z) for x in (-1, 0) for z in (3, 4)]


def carve_hole(st: Stage, sealed: bool) -> None:
    """Carve a 2x2, 3-deep shaft in the center of the plaza (floor at y=-4, stand y=-3)."""
    # 1) ring walls around the shaft for the two underground layers
    for y in (-2, -3):
        for z in range(2, 6):
            for x in range(-2, 2):
                if x in (-1, 0) and z in (3, 4):
                    continue
                st.set(x, y, z, "cobblestone")
    # 2) line lower shaft with cobble and carve the 2x2 interior
    for y in (-2, -3):
        for z in (3, 4):
            for x in (-1, 0):
                st.pop(x, y, z)
    # 3) solid floor at y=-4 so actors can stand at y=-3
    st.fill(-1, -4, 3, 0, -4, 4, "stone_bricks")
    # 4) surface cells: open air or smooth stone plug
    for x, y, z in HOLE_CELLS:
        if sealed:
            st.set(x, y, z, "stone")
        else:
            st.pop(x, y, z)


def build_plaza(set_id: str, sky: str, sealed: bool, *, storm_dark: bool = False) -> Stage:
    if storm_dark:
        st = Stage(sky=sky, fog_near=16, fog_far=62, sky_color="#111827", fog_color="#1f2937")
    elif sky == "sunset":
        st = Stage(sky=sky, fog_near=22, fog_far=82, sky_color="#f59e5b", fog_color="#f0a070")
    elif sky == "night":
        st = Stage(sky=sky, fog_near=20, fog_far=74)
    else:
        st = Stage(sky=sky, fog_near=28, fog_far=96)

    st.set_ground(x0=-24, x1=28, z0=-14, z1=26, top="grass_block", path_z=(2, 7), path_block="cobblestone")
    # central stone-brick plaza
    st.fill(-6, -1, 0, 6, -1, 8, "stone_bricks")
    # staggered village houses behind plaza (fronts at z<=3)
    st.add_house(-11, z0=-6, w=6, d=5, wall="oak_planks", roof="bricks", door=True)
    st.add_house(-3, z0=-8, w=6, d=5, wall="spruce_planks", roof="cobblestone", door="open")
    st.add_house(5, z0=-6, w=6, d=5, wall="birch_planks", roof="spruce_planks", door=True)
    st.add_trees([-18, -14, 15, 20, 24], z=-10, h=5)
    # perimeter lamps kept outside the center action lane
    for lx, lz in ((-7, 4), (7, 4), (-6, 0), (6, 0)):
        st.add_lamp(lx, lz, lit=True)
    carve_hole(st, sealed=sealed)
    return st


def build_bunker(set_id: str) -> Stage:
    """Open-front (+Z camera corridor) warm underground room: floor, walls z<=1, ceiling, lanterns."""
    st = Stage(sky="cave", fog_near=10, fog_far=46, sky_color="#120d0b", fog_color="#1b1410")
    st.add_interior_subfloor(-8, -7, 8, 8, subfloor="cobblestone", collar_block="stone", collar=4)
    # warm oak floor y=-1 over x=-8..8, z=-6..8
    st.fill(-8, -1, -6, 8, -1, 8, "oak_planks")
    # soft rug in the middle of the room
    st.fill(-2, -1, 2, 2, -1, 5, "red_carpet")
    # back wall z=-6 (lower stone bricks, upper spruce planks with dark-oak timber)
    st.fill(-8, 0, -6, 8, 1, -6, "stone_bricks")
    st.fill(-8, 2, -6, 8, 4, -6, "spruce_planks")
    for bx in (-8, -4, 0, 4, 8):
        st.fill(bx, 0, -6, bx, 4, -6, "oak_log")
    # side walls at x=-8 and x=8 from z=-6..1 so z>=2 stays open for cameras
    for sx in (-8, 8):
        st.fill(sx, 0, -6, sx, 1, 1, "stone_bricks")
        st.fill(sx, 2, -6, sx, 4, 1, "spruce_planks")
    # partial ceiling y=5 over z=-6..1, with beams
    st.fill(-8, 5, -6, 8, 5, 1, "spruce_planks")
    for bx in (-8, -4, 0, 4, 8):
        st.fill(bx, 5, -6, bx, 5, 1, "dark_oak_planks")
    # hanging lanterns under the ceiling
    for lx, lz in ((-5, -3), (-1, -3), (3, -3), (-5, 0), (-1, 0), (3, 0), (5, 1)):
        st.set(lx, 4, lz, "lantern_hang")
    # floor/wall lanterns along the back and sides
    for lx, ly, lz in ((-7, 1, -5), (-7, 1, -2), (7, 1, -5), (7, 1, -2), (-3, 1, -5), (3, 1, -5), (-6, 3, -5), (6, 3, -5)):
        st.set(lx, ly, lz, "lantern")
    # bookshelves and pantry blocks at back corners
    st.fill(-7, 0, -5, -7, 2, -5, "bookshelf")
    st.fill(7, 0, -5, 7, 2, -5, "bookshelf")
    st.set(6, 0, -5, "hay_block")
    st.set(6, 1, -5, "hay_block")
    st.set(5, 0, -5, "cake")
    # ceiling lantern beam accents
    st.set(-2, 3, -5, "lantern")
    st.set(2, 3, -5, "lantern")
    return st


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)

    variants = [
        ("spawn", build_plaza("spawn", "day", sealed=False), 77),
        ("spawn-dusk", build_plaza("spawn-dusk", "sunset", sealed=True), 78),
        ("spawn-night", build_plaza("spawn-night", "night", sealed=False), 79),
        ("spawn-storm", build_plaza("spawn-storm", "night", sealed=True, storm_dark=True), 80),
        ("spawn-storm-open", build_plaza("spawn-storm-open", "night", sealed=False, storm_dark=True), 81),
        ("bunker", build_bunker("bunker"), 82),
    ]
    for set_id, st, seed in variants:
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)

    spots = {
        "hole_center": [0.0, 0.0, 4.0],
        "hole_bottom": [0.0, -3.0, 4.0],
        "north_rim": [0.0, 0.0, 2.2],
        "south_rim": [0.0, 0.0, 5.8],
        "east_rim": [1.7, 0.0, 4.0],
        "west_rim": [-1.7, 0.0, 4.0],
        "plaza_west": [-3.5, 0.0, 6.5],
        "plaza_east": [3.5, 0.0, 6.5],
        "sign_spot": [2.2, 0.0, 5.4],
        "bunker_center": [0.0, 0.0, 3.0],
        "bunker_back": [0.5, 0.0, -2.0],
        "bunker_beds": [0.0, 0.0, -3.5],
        "bunker_entry": [0.0, 0.0, 7.0],
        "owner_roof": [0.0, 6.0, -5.5],
    }

    shot_sets: dict[str, str] = {}
    for i in range(1, 28):
        sid = f"{i:02d}"
        if i <= 4:
            shot_sets[sid] = "spawn"
        elif i <= 6:
            shot_sets[sid] = "spawn-dusk"
        elif i <= 9:
            shot_sets[sid] = "spawn-night"
        elif i <= 14:
            shot_sets[sid] = "bunker"
        elif i <= 19:
            shot_sets[sid] = "spawn-storm"
        elif i == 20:
            shot_sets[sid] = "spawn-storm-open"
        elif i <= 26:
            shot_sets[sid] = "bunker"
        else:
            shot_sets[sid] = "spawn"

    Stage.write_anchors(
        sets_dir,
        "spawn",
        [f"{i:02d}" for i in range(1, 28)],
        spots,
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anchors.json (27 shots across 6 sets)")


if __name__ == "__main__":
    main()
