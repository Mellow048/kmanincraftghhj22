#!/usr/bin/env python3
"""Voxel sets for `the-player-who-kept-waiting-at-the-nether-portal`.

One plaza, four states — the only thing that changes across the film is the
frame in the middle of it: cold and incomplete, then finished and lit.

  plaza-day     01-03, 09-12  bright village square, cold incomplete frame
  plaza-night   04-08, 16-19  the Sunday watch, lanterns on, cold frame
  plaza-rain    13-15         the brother's rule, grey and wet
  plaza-open    20-22         the frame finished and burning purple

The frame is a real four-block-tall portal footprint at z=0:
  pillars   cells x=-1 and x=2, y=0..3, z=0   (world y 0..4)
  lintel    cell  x=0, y=3, z=0  (bridge)  — cell (1,3,0) is the missing block
  opening   cells x=0,1, y=0..2, z=0  (air when cold, purple wool when lit)
World centre of the frame is x=1.0; the missing final block sits at
cell (1,3,0) = world centre (1.5, 3.5, 0.5).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage
from prefabs import *  # noqa: F403

FRAME_Z = 0
FRAME_X0, FRAME_X1 = -1, 2
FRAME_TOP = 3
MISSING_CELL = (1, 3, 0)


def frame(st: Stage, lit: bool) -> None:
    """Flush 4-tall obsidian frame: pillars x=-1,2, bridge (0,3,0), gap at (1,3,0)."""
    for y in range(0, FRAME_TOP + 1):
        st.set(FRAME_X0, y, FRAME_Z, "obsidian")
        st.set(FRAME_X1, y, FRAME_Z, "obsidian")
    # lintel bridge cell x=0 at y=3; the right lintel cell (1,3,0) is missing unless lit
    st.set(0, FRAME_TOP, FRAME_Z, "obsidian")
    if lit:
        st.set(*MISSING_CELL, "obsidian")
        for y in range(0, FRAME_TOP):
            for x in (0, 1):
                st.set(x, y, FRAME_Z, "purple_wool")


def plaza(sky: str, lit: bool, rain: bool, seed: int) -> Stage:
    st = Stage(sky=sky, fog_near=24 if not rain else 14, fog_far=92 if not rain else 58)
    st.set_ground(x0=-24, x1=28, z0=-14, z1=26, path_z=(4, 9), path_block="cobblestone")
    st.fill(-6, -1, 0, 6, -1, 10, "stone_bricks")

    st.add_house(-13, z0=-7, w=6, d=5, wall="oak_planks", roof="bricks", door=True)
    st.add_house(-2, z0=-10, w=6, d=5, wall="spruce_planks", roof="cobblestone", door=True)
    st.add_house(10, z0=-7, w=6, d=5, wall="birch_planks", roof="spruce_planks", door=True)

    # flush ground pad (top stays at world y=0, walkable): deepslate border, smooth stone inner
    st.fill(-3, -1, -2, 4, -1, 3, "deepslate")
    st.fill(-2, -1, -1, 3, -1, 2, "smooth_stone")

    frame(st, lit)

    # Physical story props around the frame (never floating labels):
    #  - rule sign (3 wide, raised 2 blocks on posts) to the right of the frame
    st.fill(3, 2, 1, 5, 3, 1, "dark_oak_planks")
    st.fill(3, 0, 1, 3, 1, 1, "oak_log")
    st.fill(5, 0, 1, 5, 1, 1, "oak_log")
    #  - tally board (2 wide) to the left of the frame
    st.fill(-5, 1, 1, -4, 2, 1, "spruce_planks")
    st.fill(-5, 0, 1, -5, 0, 1, "oak_log")
    st.fill(-4, 0, 1, -4, 0, 1, "oak_log")
    #  - obsidian stack: every Sunday's block gets stacked here beside the frame
    st.fill(3, 0, 2, 4, 0, 3, "obsidian")
    st.fill(3, 1, 2, 4, 1, 2, "obsidian")
    #  - Dara's log desk near the path, and supply crates by the left lamp
    st.fill(-5, 0, 6, -4, 0, 6, "oak_planks")
    st.fill(-7, 0, 4, -6, 0, 4, "barrel")
    st.fill(-7, 1, 4, -7, 1, 4, "oak_planks")

    st.add_trees([-20, -16, 18, 24], z=-11, h=5)
    st.add_lamp(-5, 4, lit=lit or sky != "day")
    st.add_lamp(7, 4, lit=lit or sky != "day")
    st.add_lamp(-11, 2, lit=sky != "day")
    return st


VARIANTS = {
    "plaza-day": ("day", False, False, 501),
    "plaza-night": ("night", False, False, 502),
    "plaza-rain": ("day", False, True, 503),
    "plaza-open": ("night", True, False, 504),
}

SHOT_SETS = {
    "01": "plaza-day", "02": "plaza-day", "03": "plaza-day",
    "04": "plaza-night", "05": "plaza-night", "06": "plaza-night",
    "07": "plaza-night", "08": "plaza-night",
    "09": "plaza-day", "10": "plaza-day", "11": "plaza-day", "12": "plaza-day",
    "13": "plaza-rain", "14": "plaza-rain", "15": "plaza-rain",
    "16": "plaza-night", "17": "plaza-night", "18": "plaza-night",
    "19": "plaza-night", "20": "plaza-open", "21": "plaza-open", "22": "plaza-open",
}

SPOTS = {
    "frame_center": [1.0, 1.6, 0.5],
    "frame_low": [1.3, 0.6, 0.5],
    "frame_top": [1.5, 3.5, 0.5],
    "frame_gap": [1.5, 3.5, 1.0],
    "rule_sign": [4.5, 3.0, 2.08],
    "rule_text_a": [4.5, 3.42, 2.08],
    "rule_text_b": [4.5, 2.86, 2.08],
    "tally_board": [-4.0, 2.0, 2.08],
    "desk": [-4.0, 1.02, 6.5],
    "desk_top": [-4.65, 1.08, 6.45],
    "stack": [4.0, 2.05, 2.75],
    "crates": [-6.0, 1.0, 4.5],
    "hourglass": [-1.6, 0.5, 2.6],
    "dara": [-4.0, 0.0, 5.15],
    "tao_front": [1.0, 0.0, 4.6],
    "plaza_mid": [1.0, 0.0, 6.2],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for set_id, (sky, lit, rain, seed) in VARIANTS.items():
        st = plaza(sky, lit, rain, seed)
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)

    Stage.write_anchors(
        sets_dir,
        "plaza-day",
        list(SHOT_SETS),
        SPOTS,
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(SPOTS, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
