#!/usr/bin/env python3
"""Voxel sets builder for `my-villager-chaos-simulation-the-library-returns` (edit coordinates & props freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage
from prefabs import *  # noqa: F403

from simkit import (
    SimShot, anvil_bonk_drop, build_simulation, chase_sprint, chest_surprise,
    group_react, look_up_spot, payoff_share, pickup_and_eat, sneak_steal,
    stomp_tree_drop, woods_peek_idea,
)


# Grounded landmarks — LIBRARY story (identical in build_autokey.py!)
BOOKCASE_TOP = [2.0, 3.6, 2.2]        # bookcase canopy point (overdue book sits here)
BOOKCASE_LAND = [2.0, 0.25, 2.8]      # where the stomped book lands
WOODS_PEEK_TREE = [-6, 0, 2]
WOODS_PEEK_SPOT = [-5.0, 0.0, 2.9]
CHEST_POS = [4, 0, -1]
BIG_BOOKCASE_TOP = [-2.0, 3.6, 2.2]   # tall bookcase loot point (golden book = enchanted book cover)
BIG_BOOKCASE_LAND = [-2.0, 0.25, 2.8]


def _plant_story_shelves(st: Stage) -> None:
    """Oak bookcase columns under the simkit canopy points + woods cover tree."""
    # Return-shelf column at (2,1): solid bookshelf stack so the book visibly sits ON a shelf.
    for y in range(0, 4):
        st.set(2, y, 1, "bookshelf")
    # Tall bookcase at (-2,1).
    for y in range(0, 4):
        st.set(-2, y, 1, "bookshelf")
    # Woods peeking oak tree for #004/#005 watcher beats.
    st.add_shade_tree(WOODS_PEEK_TREE[0], WOODS_PEEK_TREE[2], h=5, overhang_dx=0, overhang_dz=0, radius=2)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)

    # 1. Sunlit library square (Acts 1 & 4)
    day_sq, _ = build_organic_village(fog_near=24, fog_far=62, sky="day")
    _plant_story_shelves(day_sq)
    day_sq.set(CHEST_POS[0], 0, CHEST_POS[2], "oak_planks")
    day_sq.set(0, 0, -2, "crafting_table")
    day_sq.set(1, 0, -2, "barrel")
    day_sq.set(-1, 0, -2, "hay_block")
    Stage.write_variant(sets_dir, "square-day", day_sq.build_voxel("square-day"), backdrop_seed=21)

    # 2. Sunset escalation square (Act 2 — steal, bonk, chest)
    sun_sq, _ = build_organic_village(fog_near=22, fog_far=58, sky="sunset")
    _plant_story_shelves(sun_sq)
    sun_sq.set(CHEST_POS[0], 0, CHEST_POS[2], "oak_planks")
    sun_sq.set(0, 0, -2, "furnace")
    sun_sq.set(1, 0, -2, "anvil")
    sun_sq.set(-1, 0, -2, "red_wool")
    Stage.write_variant(sets_dir, "square-sunset", sun_sq.build_voxel("square-sunset"), backdrop_seed=22)

    # 3. Night panic square (Act 3 — TNT chest, last book)
    nt_sq, _ = build_organic_village(fog_near=16, fog_far=46, sky="night")
    _plant_story_shelves(nt_sq)
    nt_sq.set(0, 0, -2, "obsidian")
    nt_sq.set(-4, 0, 5, "oak_log")
    nt_sq.set(-4, 1, 5, "soul_lantern")
    nt_sq.set(4, 0, 5, "oak_log")
    nt_sq.set(4, 1, 5, "soul_lantern")
    Stage.write_variant(sets_dir, "square-night", nt_sq.build_voxel("square-night"), backdrop_seed=23)

    # 4. Distinct 2nd base zone: library alley (chase + bonk lane)
    alley = Stage(sky="day", fog_near=20, fog_far=52)
    alley.set_ground(x0=-32, x1=32, z0=-32, z1=32, path_z=(1, 5), path_block="cobblestone")
    alley.add_house(-9, -6, w=6, d=5, wall="spruce_planks", roof="oak_planks")
    alley.add_house(3, -6, w=6, d=5, wall="oak_planks", roof="cobblestone")
    alley.set(-1, 0, -2, "anvil")
    alley.set(1, 0, -2, "crafting_table")
    alley.set(-3, 0, 6, "oak_log")
    alley.set(-3, 1, 6, "lantern")
    alley.set(3, 0, 6, "oak_log")
    alley.set(3, 1, 6, "lantern")
    alley.add_tree_ring(x0=-12, x1=12, z_back=-11, z_front=13)
    Stage.write_variant(sets_dir, "market-alley", alley.build_voxel("market-alley"), backdrop_seed=37)


if __name__ == "__main__":
    build_sets(PROJ)
