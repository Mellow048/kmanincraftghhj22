#!/usr/bin/env python3
"""Voxel sets for `the-player-who-never-left-the-tutorial-island`.

One small island, four light states, and then open water at night.
The island never changes — only the light does. That is the whole point: the
tutorial stopped being a tutorial years ago and nobody told the island.

  island-day    01-12   bright, flat, one tree, one bench, an empty barrel
  island-dusk   13-15   the boat he was waiting for never arrives
  island-night  16-18   the voice is another player, and it is still typing
  sea-night     19-22   open water, the island shrinking behind him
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

ISLAND_X0, ISLAND_X1 = -14, 14
ISLAND_Z0, ISLAND_Z1 = -12, 12

TREE_AT = (-6, -7)
BENCH = (-2, 1)
BARREL = (2, 1)
PILE_X = 5
PILE_Z = 1


def island(sky: str, *, lit: bool = False, seed: int = 601,
           water_extent: int = 34, mainland: bool = False) -> Stage:
    st = Stage(sky=sky, fog_near=26 if sky != "night" else 18,
               fog_far=96 if sky != "night" else 70)

    # the sea, then the island sitting in it
    st.fill(-water_extent, -1, -water_extent, water_extent, -1, water_extent, "water")
    st.fill(-water_extent, -3, -water_extent, water_extent, -2, water_extent, "stone")
    st.fill(ISLAND_X0, -1, ISLAND_Z0, ISLAND_X1, -1, ISLAND_Z1, "sand")
    st.fill(ISLAND_X0, 0, ISLAND_Z0, ISLAND_X1, 0, ISLAND_Z1, "air")

    # a low lip so the island reads as land and not a raft
    st.fill(ISLAND_X0, 0, ISLAND_Z0, ISLAND_X1, 0, ISLAND_Z0, "sand")
    st.fill(ISLAND_X0, 0, ISLAND_Z1, ISLAND_X1, 0, ISLAND_Z1, "sand")

    # the one tree
    tx, tz = TREE_AT
    for y in range(0, 6):
        st.set(tx, y, tz, "oak_log")
    st.fill(tx - 2, 5, tz - 2, tx + 2, 6, tz + 2, "oak_leaves")
    st.fill(tx - 1, 7, tz - 1, tx + 1, 7, tz + 1, "oak_leaves")

    # the workbench and the barrel he has never opened
    st.set(BENCH[0], 0, BENCH[1], "crafting_table")
    st.set(BARREL[0], 0, BARREL[1], "barrel")

    # the log pile: four years of step one, stacked and never used
    for dx in range(0, 3):
        for dy in range(0, 3):
            st.set(PILE_X + dx, dy, PILE_Z, "oak_log")
    for dy in range(0, 4):
        st.set(PILE_X + 1, dy, PILE_Z + 1, "oak_log")

    # a signpost the tutorial "put up" in year one
    st.set(7, 0, 1, "oak_log")
    st.set(7, 1, 1, "oak_log")
    st.set(7, 2, 1, "oak_planks")

    if lit:
        st.set(BENCH[0] + 1, 0, BENCH[1], "lantern")
        st.set(TREE_AT[0] + 1, 0, TREE_AT[1], "lantern")

    if mainland:
        # across the water: one lit mainland room, one desk, one person who never stops typing
        mx, mz = -2, 30
        st.fill(mx - 4, -1, mz - 3, mx + 4, -1, mz + 3, "stone")
        st.fill(mx - 4, 0, mz - 3, mx + 4, 0, mz + 3, "stone")
        st.fill(mx - 3, 0, mz - 2, mx + 3, 2, mz + 2, "air")
        st.fill(mx - 3, 3, mz - 2, mx + 3, 3, mz + 2, "smooth_stone")
        st.fill(mx - 3, 0, mz + 3, mx + 3, 3, mz + 3, "smooth_stone")
        st.fill(mx - 3, 0, mz - 3, mx + 3, 3, mz - 3, "smooth_stone")
        st.fill(mx - 4, 0, mz - 3, mx - 4, 3, mz + 3, "smooth_stone")
        st.fill(mx + 4, 0, mz - 3, mx + 4, 3, mz + 3, "smooth_stone")
        # the window he is lit by, facing the island
        st.set(mx - 1, 2, mz - 3, "glass")
        st.set(mx + 1, 2, mz - 3, "glass")
        st.set(mx, 2, mz - 3, "lantern")
        st.set(mx, 0, mz + 1, "crafting_table")
    return st


def sea(sky: str, seed: int = 605) -> Stage:
    """Open water at night, the island a shrinking silhouette behind him."""
    st = Stage(sky=sky, fog_near=14, fog_far=62)
    st.fill(-40, -1, -40, 40, -1, 40, "water")
    st.fill(-40, -3, -40, 40, -2, 40, "stone")

    # the island, now far behind: a flat pad, the tree, the pile
    ix0, iz0 = -6, -20
    st.fill(ix0, -1, iz0, ix0 + 12, -1, iz0 + 8, "sand")
    for y in range(0, 5):
        st.set(ix0 + 3, y, iz0 + 3, "oak_log")
    st.fill(ix0 + 1, 4, iz0 + 1, ix0 + 5, 5, iz0 + 5, "oak_leaves")
    st.fill(ix0 + 7, 0, iz0 + 2, ix0 + 9, 2, iz0 + 3, "oak_log")
    return st


VARIANTS = {
    "island-day": lambda: island("day", seed=601),
    "island-dusk": lambda: island("sunset", seed=602),
    "island-night": lambda: island("night", lit=True, mainland=True, seed=603),
    "sea-night": lambda: sea("night", seed=604),
}

SHOT_SETS = {
    "01": "island-day", "02": "island-day", "03": "island-day",
    "04": "island-day", "05": "island-day", "06": "island-day",
    "07": "island-day", "08": "island-day",
    "09": "island-day", "10": "island-day", "11": "island-day", "12": "island-day",
    "13": "island-dusk", "14": "island-dusk", "15": "island-dusk",
    "16": "island-night", "17": "island-night", "18": "island-night",
    "19": "sea-night", "20": "sea-night", "21": "sea-night", "22": "sea-night",
}

SPOTS = {
    "arlo": [0.0, 0.0, 4.6],
    "arlo_edge": [0.0, 0.0, 9.8],
    "tree": [-6.0, 2.4, -7.0],
    "bench": [-2.0, 1.0, 1.0],
    "barrel": [2.0, 1.0, 1.0],
    "pile": [6.0, 1.4, 1.0],
    "sign_at": [7.0, 2.2, 1.2],
    "island_far": [-1.0, 1.6, -17.0],
    "sea_swimmer": [0.0, 0.0, 6.0],
    "typist": [-2.0, 0.0, 29.0],
    "mainland_window": [-2.0, 2.0, 27.0],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for set_id, make in VARIANTS.items():
        st = make()
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=601)

    Stage.write_anchors(
        sets_dir,
        "island-day",
        list(SHOT_SETS),
        SPOTS,
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(SPOTS, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
