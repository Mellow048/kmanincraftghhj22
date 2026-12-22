#!/usr/bin/env python3
"""Voxel sets for `the-player-who-kept-feeding-a-wolf-that-never-left-the-door`.

Sol walks two thousand blocks every morning to an empty base with cooked beef.
A wolf waits by the door for a player who logged out three winters ago.

  base-day     01-05, 08-10, 13-16, 19-20, 22   the cabin, the stone hill, the frozen lake
  base-night   06-07, 12, 14                 the same base under lantern light
  cabin-in     11, 18                        the bed still made, the chests still full
  road-spawn   21                            paw prints on the road heading for spawn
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

CABIN_X0, CABIN_X1 = -4, 3
CABIN_Z0, CABIN_Z1 = -9, -3
DOOR_X = 0


def cabin(st: Stage, *, door_open: bool = False, lit: bool = False) -> None:
    """A small spruce cabin with its door on the +Z face."""
    w = CABIN_X1 - CABIN_X0 + 1
    d = CABIN_Z1 - CABIN_Z0 + 1
    st.fill(CABIN_X0, -1, CABIN_Z0, CABIN_X1, -1, CABIN_Z1, "stone_bricks")
    for y in range(0, 4):
        st.fill(CABIN_X0, y, CABIN_Z0, CABIN_X1, y, CABIN_Z0, "spruce_log")
        st.fill(CABIN_X0, y, CABIN_Z1, CABIN_X1, y, CABIN_Z1, "spruce_log")
        st.fill(CABIN_X0, y, CABIN_Z0, CABIN_X0, y, CABIN_Z1, "spruce_log")
        st.fill(CABIN_X1, y, CABIN_Z0, CABIN_X1, y, CABIN_Z1, "spruce_log")
    # plank infill between the log corners
    for y in range(1, 4):
        st.fill(CABIN_X0 + 1, y, CABIN_Z1, CABIN_X1 - 1, y, CABIN_Z1, "spruce_planks")
        st.fill(CABIN_X0 + 1, y, CABIN_Z0, CABIN_X1 - 1, y, CABIN_Z0, "spruce_planks")
        st.fill(CABIN_X0, y, CABIN_Z0 + 1, CABIN_X0, y, CABIN_Z1 - 1, "spruce_planks")
        st.fill(CABIN_X1, y, CABIN_Z0 + 1, CABIN_X1, y, CABIN_Z1 - 1, "spruce_planks")
    # roof
    st.fill(CABIN_X0 - 1, 4, CABIN_Z0 - 1, CABIN_X1 + 1, 4, CABIN_Z1 + 1, "spruce_planks")
    st.fill(CABIN_X0, 5, CABIN_Z0, CABIN_X1, 5, CABIN_Z1, "spruce_planks")
    # window either side of the door
    st.set(DOOR_X - 2, 2, CABIN_Z1, "glass")
    st.set(DOOR_X + 2, 2, CABIN_Z1, "glass")
    # the door itself
    if door_open:
        st.pop(DOOR_X, 0, CABIN_Z1)
        st.pop(DOOR_X, 1, CABIN_Z1)
    else:
        st.set(DOOR_X, 0, CABIN_Z1, "oak_door_lower")
        st.set(DOOR_X, 1, CABIN_Z1, "oak_door_upper")
    # the step he sets the beef on
    st.set(DOOR_X, 0, CABIN_Z1 + 1, "oak_slab_top")
    # a lantern by the door
    st.set(DOOR_X + 1, 2, CABIN_Z1 + 1, "lantern" if lit else "spruce_planks")
    st.pop(DOOR_X + 1, 2, CABIN_Z1 + 1) if not lit else None
    if not lit:
        st.set(DOOR_X + 1, 2, CABIN_Z1 + 1, "air")


def base(st: Stage, *, lit: bool, door_open: bool = False) -> Stage:
    st.set_ground(top="grass_block", path_z=(5, 7), path_block="gravel")

    cabin(st, door_open=door_open, lit=lit)

    # the stone hill behind the cabin
    st.fill(-22, -1, -24, -10, 2, -12, "stone")
    st.fill(-21, 3, -23, -11, 3, -13, "stone_bricks")
    st.fill(-19, 4, -21, -13, 4, -15, "cobblestone")

    # the frozen lake on the right
    st.fill(10, -1, -18, 30, -1, 2, "ice")
    st.fill(12, -1, -16, 26, -1, 0, "water")

    # a few spruce trees on the far side
    for tx in (-16, 16):
        for y in range(0, 5):
            st.set(tx, y, -10, "spruce_log")
        st.fill(tx - 2, 4, -12, tx + 2, 5, -8, "spruce_leaves")
        st.fill(tx - 1, 6, -11, tx + 1, 6, -9, "spruce_leaves")

    # the road Sol walks in on
    st.fill(-1, -1, 6, 1, -1, 26, "gravel")

    if lit:
        st.set(-5, 1, 6, "lantern")
        st.set(5, 1, 6, "lantern")
    return st


def cabin_in(st: Stage, *, cleared: bool) -> Stage:
    """Interior: bed, chests, the step by the door."""
    st.add_interior_subfloor(-12, -12, 12, 10, subfloor="spruce_planks", collar_block="stone")
    st.fill(-10, -1, -10, 10, -1, 8, "spruce_planks")
    for y in range(0, 5):
        st.fill(-10, y, -10, 10, y, -10, "spruce_planks")
        st.fill(-10, y, 8, 10, y, 8, "spruce_planks")
        st.fill(-10, y, -10, -10, y, 8, "spruce_planks")
        st.fill(10, y, -10, 10, y, 8, "spruce_planks")
    st.fill(-11, 5, -11, 11, 5, 9, "spruce_planks")
    # a doorway in the front wall
    st.pop(0, 0, 8)
    st.pop(0, 1, 8)

    # the bed: still made
    st.fill(-6, 0, -8, -4, 0, -4, "red_wool")
    st.set(-6, 1, -8, "white_wool")
    st.set(-5, 1, -8, "white_wool")

    # the chests along the wall
    if cleared:
        # gone through: lids off, barrel/chest spots cleared
        st.set(4, 0, -8, "barrel")
        st.set(6, 0, -8, "barrel")
    else:
        st.set(4, 0, -8, "barrel")
        st.set(6, 0, -8, "barrel")

    # a lantern on a fence post inside
    st.set(-2, 0, -8, "oak_log")
    st.set(-2, 1, -8, "lantern")
    return st


def road_spawn(st: Stage) -> Stage:
    """The road away from the base, paw prints heading for spawn."""
    st.set_ground(top="grass_block", path_z=(6, 8), path_block="gravel")
    st.fill(-1, -1, -12, 1, -1, 30, "gravel")
    # the prints: small dark patches down the road
    for z in range(2, 26, 4):
        st.set(0, -1, z, "coarse_dirt")
        st.set(1, -1, z + 1, "coarse_dirt")
    # the spawn waystone at the far end
    st.fill(-2, 0, 28, 2, 3, 28, "stone_bricks")
    st.set(0, 2, 28, "lantern")
    for tx in (-12, 12):
        for y in range(0, 5):
            st.set(tx, y, -8, "spruce_log")
        st.fill(tx - 2, 4, -10, tx + 2, 5, -6, "spruce_leaves")
    return st


VARIANTS = {
    "base-day": lambda: base(Stage(sky="day", fog_near=44, fog_far=140), lit=False),
    "base-open": lambda: base(Stage(sky="day", fog_near=44, fog_far=140), lit=False, door_open=True),
    "base-night": lambda: base(Stage(sky="night", fog_near=28, fog_far=92), lit=True),
    "cabin-in": lambda: cabin_in(Stage(sky="day", fog_near=24, fog_far=80), cleared=False),
    "cabin-in-empty": lambda: cabin_in(Stage(sky="day", fog_near=24, fog_far=80), cleared=True),
    "road-spawn": lambda: road_spawn(Stage(sky="day", fog_near=44, fog_far=140)),
}

SHOT_SETS = {
    "01": "base-day", "02": "base-day", "03": "base-day", "04": "base-day",
    "05": "base-day", "06": "base-day", "07": "base-day", "08": "base-day",
    "09": "base-day", "10": "base-night", "11": "cabin-in", "12": "base-night",
    "13": "base-day", "14": "base-day", "15": "base-day", "16": "base-night",
    "17": "base-open", "18": "cabin-in-empty", "19": "base-day", "20": "base-day",
    "21": "road-spawn", "22": "base-day",
}

SPOTS = {
    "sol": [2.6, 0.0, 4.8],
    "sol_step": [1.8, 0.0, -1.0],
    "step": [0.0, 0.4, -2.0],
    "door": [0.0, 1.2, -3.0],
    "wolf": [-1.6, 0.0, -1.0],
    "beef": [0.0, 0.6, -1.8],
    "bed": [-5.0, 0.6, -6.0],
    "chest": [5.0, 0.6, -8.0],
    "hill": [-16.0, 3.0, -18.0],
    "lake": [20.0, 0.0, -8.0],
    "road": [0.0, 0.4, 12.0],
    "spawn": [0.0, 2.6, 28.0],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for set_id, make in VARIANTS.items():
        st = make()
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=1001)

    Stage.write_anchors(
        sets_dir,
        "base-day",
        list(SHOT_SETS),
        SPOTS,
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(SPOTS, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
