#!/usr/bin/env python3
"""Voxel sets for `the-player-who-kept-waiting-at-the-nether-portal`.

One plaza, four states — the only thing that changes across the film is the
frame in the middle of it: cold and short, one block taller, then lit.

  plaza-day     01-03, 09-12  bright village square, cold frame, nobody around
  plaza-night   04-08, 16-18  the Sunday watch, lanterns on
  plaza-rain    13-15         the brother's rule, grey and wet
  plaza-open    19-22         the frame finished and burning purple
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

# obsidian frame footprint: x -1..1 (3 wide), y 0..3, at z = 0
FRAME_Z = 0
FRAME_X0, FRAME_X1 = -1, 1
FRAME_TOP = 3


def frame(st: Stage, height: int, lit: bool) -> None:
    """Build the portal frame: two uprights, a lintel, and (optionally) the inside."""
    for y in range(0, height + 1):
        st.set(FRAME_X0, y, FRAME_Z, "obsidian")
        st.set(FRAME_X1, y, FRAME_Z, "obsidian")
    for x in range(FRAME_X0, FRAME_X1 + 1):
        st.set(x, height, FRAME_Z, "obsidian")

    if lit:
        # the lit portal face: purple wool reads as the nether sheet at this scale
        for y in range(0, height):
            if y % 3 == 1:
                continue  # a couple of gaps so it doesn't read as a solid wall
            for x in range(FRAME_X0 + 1, FRAME_X1):
                st.set(x, y, FRAME_Z, "magenta_wool")
    else:
        for y in range(0, height):
            for x in range(FRAME_X0 + 1, FRAME_X1):
                st.set(x, y, FRAME_Z, "air")


def plaza(sky: str, height: int, lit: bool, rain: bool, seed: int) -> Stage:
    st = Stage(sky=sky, fog_near=24 if not rain else 14, fog_far=92 if not rain else 58)
    st.set_ground(x0=-24, x1=28, z0=-14, z1=26, path_z=(4, 9), path_block="cobblestone")
    st.fill(-6, -1, 0, 6, -1, 10, "stone_bricks")

    st.add_house(-13, z0=-7, w=6, d=5, wall="oak_planks", roof="bricks", door=True)
    st.add_house(-2, z0=-10, w=6, d=5, wall="spruce_planks", roof="cobblestone", door=True)
    st.add_house(10, z0=-7, w=6, d=5, wall="birch_planks", roof="spruce_planks", door=True)

    # the plaza's nether corner: a stone dais the frame stands on
    st.fill(-2, 0, -1, 2, 0, 1, "smooth_stone")
    st.fill(-2, -1, -1, 2, -1, 1, "deepslate")

    frame(st, height, lit)

    # a signpost next to the frame so the rule has a physical object
    st.fill(3, 0, 0, 3, 2, 0, "dark_oak_log")
    st.set(3, 2, 1, "oak_planks")

    st.add_trees([-20, -16, 18, 24], z=-11, h=5)
    st.add_lamp(-5, 4, lit=lit or sky != "day")
    st.add_lamp(7, 4, lit=lit or sky != "day")
    st.add_lamp(-11, 2, lit=sky != "day")
    return st


VARIANTS = {
    "plaza-day": ("day", 2, False, False, 501),
    "plaza-night": ("night", 3, False, False, 502),
    "plaza-rain": ("day", 3, False, True, 503),
    "plaza-open": ("night", 3, True, False, 504),
}

SHOT_SETS = {
    "01": "plaza-day", "02": "plaza-day", "03": "plaza-day",
    "04": "plaza-night", "05": "plaza-night", "06": "plaza-night",
    "07": "plaza-night", "08": "plaza-night",
    "09": "plaza-day", "10": "plaza-day", "11": "plaza-day", "12": "plaza-day",
    "13": "plaza-rain", "14": "plaza-rain", "15": "plaza-rain",
    "16": "plaza-night", "17": "plaza-night", "18": "plaza-night",
    "19": "plaza-open", "20": "plaza-open", "21": "plaza-open", "22": "plaza-open",
}

SPOTS = {
    "frame_center": [0.0, 1.2, 0.0],
    "frame_low": [0.0, 0.5, 0.0],
    "frame_front": [-3.6, 0.0, 4.0],
    "dara_front": [-3.0, 0.0, 4.6],
    "tao_front": [-1.6, 0.0, 4.6],
    "sign_at": [3.0, 2.0, 0.4],
    "plaza_mid": [0.0, 0.0, 6.2],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for set_id, (sky, height, lit, rain, seed) in VARIANTS.items():
        st = plaza(sky, height, lit, rain, seed)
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
