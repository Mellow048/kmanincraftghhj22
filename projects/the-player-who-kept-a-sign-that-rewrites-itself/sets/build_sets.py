#!/usr/bin/env python3
"""Voxel sets for `the-player-who-kept-a-sign-that-rewrites-itself`.

One spawn square, four light/decay states — the geography never changes, only the
time of day and how dead the server looks:

  sign-day    01-03, 10-14   the square is busy, the sign is just scenery
  sign-night  04-09, 15-19   lantern-lit, nobody else online
  empty-night 20             the last night, everything unlit
  empty-day   21-22          two years later: grass in the road, no lamps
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

# the sign is a raw prop, not geometry — it only needs clear ground under it
SIGN_AT = [1.0, 0.0, 2.0]
HERO_AT = [2.2, 0.0, 4.6]
BOARD_AT = [-6.5, 0.0, 4.2]


def square(sky: str, decay: bool, lit: bool) -> tuple[Stage, dict]:
    st = Stage(sky=sky, fog_near=26, fog_far=94)
    st.set_ground(x0=-24, x1=28, z0=-14, z1=26, path_z=(2, 7), path_block="cobblestone")
    st.fill(-5, -1, 0, 5, -1, 7, "stone_bricks")

    st.add_house(-8, z0=-5, w=6, d=5, wall="oak_planks", roof="bricks", door=True)
    st.add_house(0, z0=-9, w=6, d=5, wall="spruce_planks", roof="cobblestone", door="open")
    st.add_house(11, z0=-5, w=6, d=5, wall="birch_planks", roof="spruce_planks", door=True)

    # the noticeboard the whitelist hangs on: a solid stone post wall the camera can read
    st.fill(-7, 0, 3, -6, 1, 4, "stone_bricks")
    st.set(-7, 2, 3, "oak_planks")

    if decay:
        # road pushed up by roots, a missing pane in every house front
        st.fill(-4, -1, 8, -1, -1, 10, "gravel")
        st.fill(3, -1, 9, 6, -1, 11, "gravel")
        st.pop(-5, 1, -1)
        st.pop(2, 1, -4)
        st.pop(13, 1, -1)

    st.add_trees([-18, -11, 16, 22], z=-10, h=5)
    st.add_lamp(-3, 2, lit=lit)
    st.add_lamp(5, 2, lit=lit)
    st.add_lamp(10, 2, lit=lit)

    return st, {
        "hero_at": HERO_AT,
        "sign_at": SIGN_AT,
        "board_at": BOARD_AT,
        "street_at": [6.0, 0.0, 6.4],
        "door_at": [-5.0, 0.0, 1.0],
    }


VARIANTS = {
    "sign-day": ("day", False, True, 311),
    "sign-night": ("night", False, True, 312),
    "empty-night": ("night", True, False, 313),
    "empty-day": ("day", True, False, 314),
}

SHOT_SETS = {
    "01": "sign-day", "02": "sign-day", "03": "sign-day",
    "04": "sign-night", "05": "sign-night", "06": "sign-night",
    "07": "sign-night", "08": "sign-night", "09": "sign-night",
    "10": "sign-day", "11": "sign-day", "12": "sign-day",
    "13": "sign-day", "14": "sign-day",
    "15": "sign-night", "16": "sign-night", "17": "sign-night",
    "18": "sign-night", "19": "sign-night",
    "20": "empty-night",
    "21": "empty-day", "22": "empty-day",
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    spots = {}
    for set_id, (sky, decay, lit, seed) in VARIANTS.items():
        st, spots = square(sky, decay, lit)
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)

    Stage.write_anchors(
        sets_dir,
        "sign-day",
        list(SHOT_SETS),
        {
            "hero": spots["hero_at"],
            "sign": spots["sign_at"],
            "board": spots["board_at"],
            "street": spots["street_at"],
            "door": spots["door_at"],
        },
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
