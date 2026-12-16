#!/usr/bin/env python3
"""Voxel sets for `in-this-town-no-reflection`.

One shared glass-pond world in 8 lighting/season variants plus a town square:
  pond-day         01-06   day, reflections, dock + post + lantern
  square-dusk      07-09   village square at sunset (closing festival lights)
  pond-dusk        10-14   sunset pond, hero carries lantern
  dock-dusk        15-18   sunset dock, girl ties red scarf to post
  pond-festival    19-22   night lantern festival, full dock planks
  pond-festival-b  23      night, planks give way under the girl (same look, holes)
  dock-festival    24-29   night, broken dock hole (planks gone under girl), rescue
  dock-festival-b  30-33   night, broken dock hole, bank rescue
  pond-dawn        34-39   sunrise, reflection reveal, new lantern, kids sit
  pond-dawn-end    40      closing dawn wide
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

# dock plank cells broken by the girl's fall (x, z) at y=0
HOLES = [(1, 3), (2, 3), (1, 4), (2, 4)]


def add_pond(st: Stage, *, holes: bool = False, lantern_rows: int = 0) -> None:
    st.set_ground(x0=-34, x1=34, z0=-14, z1=24, path_z=None)

    # glass pond basin: water surface at y=-1 (top face y=0), deep cobble floor
    for x in range(-5, 6):
        for z in range(0, 6):
            st.set(x, -1, z, "water")
            st.pop(x, -2, z)
            st.set(x, -3, z, "cobblestone")

    # stone bank ring around the water (north bank z=-1 where everyone stands)
    for x in range(-6, 7):
        for z in range(-1, 7):
            if -5 <= x <= 5 and 0 <= z <= 5:
                continue
            st.set(x, -1, z, "stone_bricks")

    # raised oak dock at y=0 (top y=1) over the east side of the pond
    for x in range(1, 4):
        for z in range(0, 5):
            if holes and (x, z) in HOLES:
                continue
            st.set(x, 0, z, "oak_planks")

    # dock post (oak log) + lantern at cell (3, 3, 2): center (3.5, y, 2.5)
    st.set(3, 1, 2, "oak_log")
    st.set(3, 2, 2, "oak_log")
    st.set(3, 3, 2, "lantern")

    # village backdrop behind the north bank (z <= -4 so the pond stays open)
    st.add_house(-24, z0=-8, w=8, d=5, wall="oak_planks", roof="spruce_planks", door=True)
    st.add_house(-13, z0=-7, w=7, d=5, wall="bricks", roof="dark_oak_planks", door="open")
    st.add_house(7, z0=-8, w=7, d=5, wall="spruce_planks", roof="oak_planks", door=True)
    st.add_house(16, z0=-7, w=8, d=5, wall="birch_planks", roof="bricks", door="open")
    st.add_trees([-30, -18, -6, 4, 12, 28], z=-12, h=5)

    # flanking lamps (never inside the camera lane over the pond)
    for lx in (-8, 8):
        st.add_lamp(lx, -2, lit=True)
    for i in range(lantern_rows):
        for lx in (-8, 8):
            st.add_lamp(lx, 1 + i * 2, lit=True)
    if lantern_rows >= 3:
        for lx in (-9, 9):
            for lz in (0, 3):
                st.add_lamp(lx, lz, lit=True)

    # a few flowers on the grass beside the bank
    for fx, fz, flw in ((-9, -3, "poppy"), (-8, 3, "dandelion"), (9, 2, "poppy"), (8, 4, "dandelion")):
        st.set(fx, 0, fz, flw)


def add_square(st: Stage) -> None:
    st.set_ground(x0=-34, x1=34, z0=-14, z1=24, path_z=None)
    st.fill(-11, -1, 1, 11, -1, 8, "cobblestone")
    st.fill(-21, -1, 2, -12, -1, 5, "dirt_path")
    st.fill(12, -1, 2, 21, -1, 5, "dirt_path")
    st.add_house(-23, z0=-4, w=8, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    st.add_house(-12, z0=-5, w=8, d=5, wall="bricks", roof="dark_oak_planks", door=True)
    st.add_house(1, z0=-4, w=8, d=5, wall="spruce_planks", roof="oak_planks", door="open")
    st.add_house(13, z0=-5, w=8, d=5, wall="birch_planks", roof="bricks", door=True)
    # small cobble well at the left edge of the square
    st.fill(-8, 0, 0, -6, 0, 1, "cobblestone")
    st.set(-7, 0, 0, "water")
    st.set(-8, 1, 0, "oak_log")
    st.set(-6, 1, 0, "oak_log")
    st.fill(-8, 2, 0, -6, 2, 1, "spruce_planks")
    st.set(-7, 1, 0, "lantern_hang")
    st.add_trees([-30, -18, 0, 18, 30], z=-12, h=5)
    st.add_lamp(-10, 7, lit=True)
    st.add_lamp(10, 7, lit=True)
    for fx, fz, flw in ((-12, 8, "poppy"), (-11, 9, "dandelion"), (11, 8, "poppy"), (12, 9, "dandelion")):
        st.set(fx, 0, fz, flw)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    pond_specs = [
        # id, sky, fog_near, fog_far, sky_color, fog_color, holes, lantern_rows, seed
        ("pond-day", "day", 26, 96, None, None, False, 0, 11),
        ("pond-dusk", "sunset", 22, 86, "#f2a65a", "#c97b4a", False, 1, 12),
        ("dock-dusk", "sunset", 20, 82, "#e89a52", "#b96a40", False, 1, 13),
        ("pond-festival", "night", 18, 76, None, None, False, 3, 14),
        ("pond-festival-b", "night", 18, 76, None, None, True, 3, 19),
        ("dock-festival", "night", 16, 70, None, None, True, 3, 15),
        ("dock-festival-b", "night", 16, 70, None, None, True, 3, 16),
        ("pond-dawn", "sunset", 22, 90, "#ffd3a8", "#f0b486", True, 3, 17),
        ("pond-dawn-end", "sunset", 24, 94, "#ffdcb8", "#f4bd92", True, 3, 18),
    ]
    for sid, sky, fn, ff, sc, fc, holes, lrows, seed in pond_specs:
        st = Stage(sky=sky, fog_near=fn, fog_far=ff, sky_color=sc, fog_color=fc)
        add_pond(st, holes=holes, lantern_rows=lrows)
        Stage.write_variant(sets_dir, sid, st.build_voxel(sid), backdrop_seed=seed)

    st_sq = Stage(sky="sunset", fog_near=24, fog_far=90, sky_color="#f4a35c", fog_color="#cf8248")
    add_square(st_sq)
    Stage.write_variant(sets_dir, "square-dusk", st_sq.build_voxel("square-dusk"), backdrop_seed=21)

    shot_sets = {
        **{f"{i:02d}": "pond-day" for i in range(1, 7)},
        **{f"{i:02d}": "square-dusk" for i in range(7, 10)},
        **{f"{i:02d}": "pond-dusk" for i in range(10, 15)},
        **{f"{i:02d}": "dock-dusk" for i in range(15, 19)},
        **{f"{i:02d}": "pond-festival" for i in range(19, 23)},
        "23": "pond-festival-b",
        **{f"{i:02d}": "dock-festival" for i in range(24, 30)},
        **{f"{i:02d}": "dock-festival-b" for i in range(30, 34)},
        **{f"{i:02d}": "pond-dawn" for i in range(34, 40)},
        "40": "pond-dawn-end",
    }
    spots = {
        "hero_bank": [0.7, 0.0, -0.45],
        "girl_bank": [1.6, 0.0, -0.45],
        "kid1": [-3.8, 0.0, -0.45],
        "kid2": [-2.6, 0.0, -0.45],
        "kid3": [-1.4, 0.0, -0.45],
        "post_center": [3.5, 1.9, 2.5],
        "post_top": [3.5, 3.45, 2.5],
        "scarf_post": [3.5, 1.9, 2.5],
        "dock_hero": [2.85, 1.0, 2.45],
        "dock_girl": [2.5, 1.0, 1.3],
        "girl_water": [1.6, -0.9, 3.1],
        "hole_cells": [[x, 0, z] for (x, z) in HOLES],
    }
    Stage.write_anchors(
        sets_dir,
        "pond-day",
        [f"{i:02d}" for i in range(1, 41)],
        {"hero": spots["hero_bank"], "girl": spots["girl_bank"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"spots saved: post at {spots['post_center']}, hole cells {spots['hole_cells']}")


if __name__ == "__main__":
    build_sets(PROJ)
