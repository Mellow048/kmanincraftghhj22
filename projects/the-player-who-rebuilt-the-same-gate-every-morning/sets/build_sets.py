#!/usr/bin/env python3
"""Voxel sets for `the-player-who-rebuilt-the-same-gate-every-morning`.

The gate is the whole film. It stands at the mouth of a road that leads nowhere.
Four states: standing, standing at night, knocked down, and the pile of planks.

  gate-day      01-07, 19, 21-22   the gate, rebuilt, Wren working on it
  gate-night    08-11, 15-18       the gate at night, the elder's axe
  gate-down     12-14              the gate in pieces, planks stacked
  road-gone     20                 the road past the gate, ending in nothing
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

GATE_X0, GATE_X1 = -5, 5
GATE_Z = 0
PLANK_PILE = (8, 6)


def gate(st: Stage, *, standing: bool) -> None:
    """The gate itself: two posts and an arc of planks between them."""
    for y in range(0, 7):
        st.set(GATE_X0, y, GATE_Z, "oak_log")
        st.set(GATE_X1, y, GATE_Z, "oak_log")
    # the lintel
    st.fill(GATE_X0, 7, GATE_Z, GATE_X1, 7, GATE_Z, "oak_planks")

    if standing:
        # vertical planks, the thing he rebuilds every morning
        for x in range(GATE_X0 + 1, GATE_X1):
            for y in range(0, 7):
                st.set(x, y, GATE_Z, "oak_planks")
        # the cross brace
        st.fill(GATE_X0 + 1, 4, GATE_Z, GATE_X1 - 1, 4, GATE_Z, "oak_planks")


def planks_piled(st: Stage) -> None:
    """Every plank stacked neatly. That is the part that hurts."""
    px, pz = PLANK_PILE
    st.fill(px, 0, pz, px + 4, 0, pz + 2, "oak_planks")
    st.fill(px + 1, 1, pz + 1, px + 3, 1, pz + 1, "oak_planks")


def build(*, sky: str, standing: bool, piled: bool, road: bool,
          seed: int) -> Stage:
    st = Stage(sky=sky, fog_near=24 if sky != "day" else 32,
               fog_far=86 if sky != "day" else 110)

    st.set_ground(top="grass_block", path_z=(GATE_Z + 1, GATE_Z + 3),
                  path_block="gravel")

    gate(st, standing=standing)
    if piled:
        planks_piled(st)

    # the village side: a few houses behind the gate, so it has something to guard
    st.add_house(-14, z0=-8, w=7, d=5)
    st.add_house(-4, z0=-8, w=7, d=5)
    st.add_house(6, z0=-8, w=7, d=5)

    # the far side: the road, and where it ends
    if road:
        st.fill(-2, -1, GATE_Z + 4, 2, -1, 58, "gravel")
        # the end of it: a wall of stone, the road simply stops
        st.fill(-4, 0, 58, 4, 4, 58, "cobblestone")

    st.add_trees([-20, 18], z=-11, h=5)

    # a lamp on either post so the rebuilt gate reads at night
    st.set(GATE_X0 - 1, 1, GATE_Z + 1, "lantern")
    st.set(GATE_X1 + 1, 1, GATE_Z + 1, "lantern")
    return st


VARIANTS = {
    "gate-day": lambda: build(sky="day", standing=True, piled=False, road=True, seed=801),
    "gate-night": lambda: build(sky="night", standing=True, piled=False, road=True, seed=802),
    "gate-down": lambda: build(sky="night", standing=False, piled=True, road=True, seed=803),
    "road-gone": lambda: build(sky="day", standing=True, piled=False, road=True, seed=804),
}

SHOT_SETS = {
    "01": "gate-day", "02": "gate-day", "03": "gate-day",
    "04": "gate-day", "05": "gate-day", "06": "gate-day", "07": "gate-day",
    "08": "gate-night", "09": "gate-night", "10": "gate-night", "11": "gate-night",
    "12": "gate-down", "13": "gate-down", "14": "gate-down",
    "15": "gate-night", "16": "gate-night", "17": "gate-night", "18": "gate-night",
    "19": "gate-day", "20": "road-gone", "21": "gate-day", "22": "gate-day",
}

SPOTS = {
    "wren": [1.6, 0.0, 4.6],
    "wren_hide": [6.4, 0.0, 2.4],
    "gate_mid": [0.0, 1.4, 0.0],
    "gate_top": [0.0, 5.0, 0.0],
    "elder": [-1.4, 0.0, 2.6],
    "pile": [10.0, 1.2, 6.2],
    "pile_stand": [9.0, 0.0, 4.8],
    "road_end": [0.0, 1.2, 52.0],
    "plank": [3.4, 0.4, 1.6],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for set_id, make in VARIANTS.items():
        st = make()
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=801)

    Stage.write_anchors(
        sets_dir,
        "gate-day",
        list(SHOT_SETS),
        SPOTS,
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(SPOTS, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
