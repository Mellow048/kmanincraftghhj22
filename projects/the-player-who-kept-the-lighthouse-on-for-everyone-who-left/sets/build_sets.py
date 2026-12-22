#!/usr/bin/env python3
"""Voxel sets for `the-player-who-kept-the-lighthouse-on-for-everyone-who-left`.

Halen climbs the lighthouse every night and lights it for everyone who left.
The valley below is empty. The light says the way back is still open.

  hill-day     01-04, 07, 19, 22   the lighthouse on its hill, daylight
  hill-night   05-06, 08, 10, 12, 14, 20   the hill at night, beam turning
  lamp-room    09, 11, 15-18       the lamp room: the traveller asks, he refuses
  valley       13                  foundations, a half tower, a farm with no farmer
  valley-lit   21                  one small window down in the valley, lit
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

TOWER_X, TOWER_Z = 0, 0
TOWER_H = 13


def lighthouse(st: Stage, *, lit: bool) -> None:
    """A stone tower with a glass lamp room at the top."""
    half = 2
    for y in range(0, TOWER_H):
        st.fill(TOWER_X - half, y, TOWER_Z - half, TOWER_X + half, y, TOWER_Z + half, "stone_bricks")
    # taper the top course
    st.fill(TOWER_X - half, TOWER_H - 1, TOWER_Z - half, TOWER_X + half, TOWER_H - 1, TOWER_Z + half, "smooth_stone")
    # the lamp room: glass all round so the beam can leave the tower
    for y in range(TOWER_H, TOWER_H + 3):
        st.fill(TOWER_X - half, y, TOWER_Z - half, TOWER_X + half, y, TOWER_Z + half, "glass")
    # the lamp itself, inside the glass
    st.set(TOWER_X, TOWER_H, TOWER_Z, "lantern" if lit else "smooth_stone")
    if lit:
        st.set(TOWER_X, TOWER_H + 1, TOWER_Z, "lantern")
        st.set(TOWER_X, TOWER_H + 2, TOWER_Z, "lantern")
    # roof
    st.fill(TOWER_X - 3, TOWER_H + 3, TOWER_Z - 3, TOWER_X + 3, TOWER_H + 3, TOWER_Z + 3, "stone_bricks")
    st.fill(TOWER_X - 1, TOWER_H + 4, TOWER_Z - 1, TOWER_X + 1, TOWER_H + 4, TOWER_Z + 1, "smooth_stone")

    # the stairs he climbs, hugging the tower on the near side
    for y in range(0, TOWER_H):
        st.set(TOWER_X + half + 1, y, TOWER_Z + half, "stone_bricks")


def hill(st: Stage, *, lit: bool, night: bool) -> Stage:
    st.set_ground(top="grass_block", path_z=(4, 5), path_block="gravel")
    # flat footing so cast can walk right up to the tower
    st.fill(-8, -1, -8, 8, -1, 8, "grass_block")
    lighthouse(st, lit=lit)

    # a couple of village roofs behind, so the map reads as lived-in-but-empty
    st.add_house(-13, z0=-9, w=6, d=5)
    st.add_house(8, z0=-9, w=6, d=5)
    st.add_trees([-18, 17], z=-11, h=5)

    # the road he walks to the tower
    st.fill(-1, -1, 6, 1, -1, 22, "gravel")

    if night:
        st.set(-4, 1, 4, "soul_lantern")
        st.set(4, 1, 4, "soul_lantern")
    return st


def lamp_room(st: Stage, *, lit: bool) -> Stage:
    """Interior: a stone room with the lamp on a plinth and a window wall."""
    st.add_interior_subfloor(-14, -12, 14, 12, subfloor="smooth_stone", collar_block="stone")
    st.fill(-12, -1, -10, 12, -1, 10, "stone_bricks")
    # walls
    for y in range(0, 6):
        st.fill(-12, y, -10, 12, y, -10, "stone_bricks")
        st.fill(-12, y, 10, 12, y, 10, "stone_bricks")
        st.fill(-12, y, -10, -12, y, 10, "stone_bricks")
        st.fill(12, y, -10, 12, y, 10, "stone_bricks")
    # the seaward window: a band of glass, the thing the beam goes through
    for y in range(2, 5):
        st.fill(-11, y, 10, 11, y, 10, "glass")
    st.fill(-12, 6, -10, 12, 6, 10, "smooth_stone")

    # the lamp on its plinth, centre of the room
    st.fill(-1, 0, -1, 1, 1, 1, "smooth_stone")
    st.set(0, 2, 0, "lantern" if lit else "smooth_stone")
    st.set(0, 3, 0, "lantern" if lit else "stone")

    # the stairs landing, so the room has a way in
    for y in range(0, 3):
        st.set(-6, y, -10, "stone_bricks")
    st.pop(-6, 0, -10)
    st.pop(-6, 1, -10)
    return st


def valley(st: Stage, *, window_lit: bool) -> Stage:
    """Down in the valley: foundations, a half-built tower, a farm with no farmer."""
    st.set_ground(top="grass_block", path_z=(4, 5), path_block="gravel")

    # foundations of houses that are not there
    for x0 in (-16, -6, 4):
        st.fill(x0, -1, -6, x0 + 5, -1, -1, "stone_bricks")
        st.fill(x0, 0, -6, x0 + 5, 0, -6, "cobblestone")
    # a half-built tower, abandoned mid-course
    st.fill(10, -1, -8, 13, 2, -5, "stone_bricks")
    st.fill(11, 3, -7, 12, 3, -6, "stone_bricks")
    # a farm with no farmer
    st.fill(-18, -1, 6, -8, -1, 10, "dirt")
    st.fill(-18, -1, 7, -8, -1, 7, "water")
    st.fill(-18, -1, 9, -8, -1, 9, "water")

    # the one house that still has a window
    st.add_house(2, z0=-3, w=6, d=5, lanterns=False)
    st.set(5, 1, 2, "lantern" if window_lit else "glass")

    st.add_trees([-22, 19], z=-11, h=5)
    return st


VARIANTS = {
    "hill-day": lambda: hill(Stage(sky="day", fog_near=48, fog_far=150), lit=False, night=False),
    "hill-night": lambda: hill(Stage(sky="night", fog_near=30, fog_far=96), lit=True, night=True),
    "lamp-room": lambda: lamp_room(Stage(sky="night", fog_near=20, fog_far=70), lit=True),
    "valley": lambda: valley(Stage(sky="day", fog_near=48, fog_far=150), window_lit=False),
    "valley-lit": lambda: valley(Stage(sky="night", fog_near=30, fog_far=96), window_lit=True),
}

SHOT_SETS = {
    "01": "hill-day", "02": "hill-day", "03": "hill-day", "04": "hill-day",
    "05": "hill-night", "06": "hill-night", "07": "hill-day",
    "08": "hill-night", "09": "lamp-room", "10": "hill-night",
    "11": "lamp-room", "12": "hill-night", "13": "valley", "14": "hill-night",
    "15": "lamp-room", "16": "lamp-room", "17": "lamp-room", "18": "lamp-room",
    "19": "hill-day", "20": "hill-night", "21": "valley-lit", "22": "hill-day",
}

SPOTS = {
    "halen": [1.6, 0.0, 4.6],
    "halen_stairs": [3.4, 0.0, 2.6],
    "tower_base": [0.0, 2.0, 0.0],
    "lamp": [0.0, 2.0, 0.0],
    "lamp_top": [0.0, 15.0, 0.0],
    "window": [-8.0, 1.4, 10.0],
    "valley_floor": [0.0, 1.2, 6.0],
    "stranger": [-1.4, 0.0, 6.2],
    "traveller": [-2.0, 0.0, 5.0],
    "house_window": [5.0, 1.4, 2.0],
    "half_tower": [11.0, 2.0, -6.0],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for set_id, make in VARIANTS.items():
        st = make()
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=901)

    Stage.write_anchors(
        sets_dir,
        "hill-day",
        list(SHOT_SETS),
        SPOTS,
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(SPOTS, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
