#!/usr/bin/env python3
"""Voxel sets for `the-player-who-rebuilt-a-dead-servers-house`.

Two layouts of the SAME village:
  * RUIN  — every house holed, windows knocked out, roof gaps, gravel weeds
  * FIXED — the hero's house whole again, neighbours half-repaired
Each layout gets a night and a day/dawn sky, so the film can change light
without changing geography (continuity reads as "same place, later").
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

# her house: the only one the hero ever touches
HOUSE = {"x0": -9, "z0": -5, "w": 7, "d": 8}
NEIGHBOURS = [
    {"x0": -19, "z0": -5, "w": 6, "d": 5},
    {"x0": 5, "z0": -5, "w": 6, "d": 5},
    {"x0": 13, "z0": -5, "w": 6, "d": 5},
]
HERO_AT = [-1.0, 0.0, 4.6]
DOOR_AT = [-5.5, 0.0, 3.4]


def ruin(st: Stage, h: dict, deep: bool) -> None:
    """Knock holes in a finished house. `deep` = the badly-hit target house."""
    x0, z0, w, d = h["x0"], h["z0"], h["w"], h["d"]
    dz = z0 + d - 1
    dx = x0 + w // 2
    # knocked-out window + a hole where the door was
    st.pop(dx + 1, 1, dz)
    st.pop(dx, 0, dz)
    if deep:
        # two-storey bite out of the street wall and the roof ridge
        st.pop(x0 + 1, 1, dz)
        st.pop(x0 + 1, 2, dz)
        st.pop(x0 + w - 2, 1, dz)
        st.pop(x0 + w - 2, 2, dz)
        st.fill(x0 + 2, 4, z0 + 2, x0 + w - 3, 4, z0 + d - 3, "air")
        st.pop(x0 + 3, 5, z0 + 2)
        st.pop(x0 + 3, 5, z0 + d - 3)
    else:
        st.pop(x0 + w - 2, 2, dz)
        st.pop(x0 + 3, 4, z0 + 2)


def village(sky: str, ruined: bool, fixed_target: bool) -> tuple[Stage, dict]:
    st = Stage(sky=sky, fog_near=26, fog_far=92)
    st.set_ground(x0=-24, x1=28, z0=-14, z1=26, path_z=(2, 7), path_block="cobblestone")
    st.fill(-5, -1, 0, 5, -1, 7, "stone_bricks")
    # weeds pushing through the road: gravel patches, only when the server is dead
    if ruined:
        st.fill(-16, -1, 6, -12, -1, 8, "gravel")
        st.fill(9, -1, 5, 12, -1, 7, "gravel")
        st.fill(-3, -1, 9, 1, -1, 11, "gravel")
    st.add_trees([-22, -15, 20, 24], z=-10, h=5)

    for h in NEIGHBOURS:
        st.add_house(h["x0"], z0=h["z0"], w=h["w"], d=h["d"], wall="spruce_planks",
                     roof="cobblestone", door="open")
        if ruined:
            ruin(st, h, deep=False)

    st.add_house(HOUSE["x0"], z0=HOUSE["z0"], w=HOUSE["w"], d=HOUSE["d"],
                 wall="oak_planks", roof="spruce_planks", door="open")
    if not fixed_target:
        ruin(st, HOUSE, deep=True)
    else:
        # rebuilt: fresh lantern by the door, poppies in the window box
        st.set(HOUSE["x0"] + 1, 0, HOUSE["z0"] + 8, "potted_poppy")

    st.add_lamp(-3, 2, lit=not ruined)
    st.add_lamp(5, 2, lit=not ruined)
    st.add_lamp(10, 2, lit=not ruined)
    return st, {
        "hero_at": HERO_AT,
        "door_at": DOOR_AT,
        "porch_at": [-5.5, 0.0, 5.4],
        "street_at": [1.0, 0.0, 6.0],
    }


VARIANTS = {
    "dead-night": ("night", True, False, 201),
    "dead-day": ("day", True, False, 202),
    "storm-night": ("night", True, False, 203),
    "rebuilt-dawn": ("sunset", False, True, 204),
    "alive-day": ("day", False, True, 205),
}

SHOT_SETS = {
    "01": "dead-night", "02": "dead-night", "03": "dead-night",
    "04": "dead-day", "05": "dead-day", "06": "dead-day",
    "07": "dead-day", "08": "dead-day",
    "09": "storm-night", "10": "storm-night", "11": "storm-night", "12": "storm-night",
    "13": "rebuilt-dawn", "14": "rebuilt-dawn", "15": "rebuilt-dawn", "16": "rebuilt-dawn",
    "17": "rebuilt-dawn", "18": "rebuilt-dawn", "19": "rebuilt-dawn",
    "20": "alive-day", "21": "alive-day", "22": "alive-day",
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    spots_map = {}
    for set_id, (sky, ruined, fixed, _seed) in VARIANTS.items():
        st, spots = village(sky, ruined, fixed)
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=201 + len(spots_map))
        spots_map = spots
    Stage.write_anchors(
        sets_dir,
        "dead-night",
        list(SHOT_SETS),
        {
            "hero": spots_map["hero_at"],
            "door": spots_map["door_at"],
            "porch": spots_map["porch_at"],
            "street": spots_map["street_at"],
        },
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots_map, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
