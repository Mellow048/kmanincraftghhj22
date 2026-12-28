#!/usr/bin/env python3
"""Sets for Villager Chaos: The Runaway Pumpkin (simulation, 16:9).

Two base zones:
  - square-* (organic_village): market square with the story stall, chest corner,
    pumpkin patch and the woods-peek oak tree. Skies: day / sunset / night / dawn.
  - market-alley-* (custom Stage): chase alley with houses + the bonk anvil.
    Skies: sunset / night (matches the Act 2/3 chase timing; no day alley so the
    solar clock never jumps backward).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from prefabs import *  # noqa: F403,F401
from safecraft import Stage

# Grounded story landmarks (must match anim/build_autokey.py coordinates).
CHEST_POS = [3, 0, -1]
STALL_Z = -2
PEEK_TREE = [-6, 0, 2]


def _plant_story(st: Stage) -> None:
    """Stall with counter + canopy, chest corner marker, pumpkin patch, woods tree."""
    # Woods-peek oak (watcher hides at [-5.0, 0, 2.9]).
    st.add_shade_tree(PEEK_TREE[0], PEEK_TREE[2], h=5, overhang_dx=0, overhang_dz=0, radius=2)
    # Second oak for depth / act scenery.
    st.add_shade_tree(-2, 1, h=4, overhang_dx=0, overhang_dz=0, radius=2)
    # Market stall: posts + counter (y1) + plank canopy (y3) at z=-2.
    for _x in (-1, 1):
        st.set(_x, 1, STALL_Z, "oak_log")
        st.set(_x, 2, STALL_Z, "oak_log")
    for _x in (-1, 0, 1):
        st.set(_x, 1, STALL_Z, "oak_planks")
    for _x in (-2, -1, 0, 1, 2):
        st.set(_x, 3, STALL_Z, "oak_planks")
    # Stall lanterns on posts flanking the counter.
    for _x in (-3, 3):
        st.set(_x, 1, STALL_Z, "oak_log")
        st.set(_x, 2, STALL_Z, "lantern")
    # Chest corner marker (simkit spawns the animated chest at CHEST_POS).
    st.set(CHEST_POS[0], 0, CHEST_POS[2], "oak_planks")
    # Pumpkin patch west of the square (visible beside the actor lane).
    for _px, _pz in ((-4, 0), (-3, 1), (-4, 2), (-3, 0)):
        st.set(_px, 0, _pz, "farmland")
        st.set(_px, 1, _pz, "short_grass")


def _build_square(sky: str, fog_far: int, name: str, seed: int, night: bool = False) -> None:
    sq, _ = build_organic_village(fog_near=24, fog_far=fog_far, sky=sky)
    _plant_story(sq)
    if night:
        sq.set(0, 0, -3, "obsidian")
        for _x in (-4, 4):
            sq.set(_x, 0, 5, "oak_log")
            sq.set(_x, 1, 5, "soul_lantern")
    elif sky == "sunset":
        sq.set(0, 0, -3, "furnace")
        sq.set(2, 0, -3, "barrel")
        sq.set(-2, 0, -3, "hay_block")
    else:
        sq.set(0, 0, -3, "crafting_table")
        sq.set(2, 0, -3, "barrel")
        sq.set(-2, 0, -3, "hay_block")
    Stage.write_variant(SETS_DIR, name, sq.build_voxel(name), backdrop_seed=seed)


def _build_alley(sky: str, fog_far: int, name: str, seed: int, night: bool = False) -> None:
    alley = Stage(sky=sky, fog_near=20, fog_far=fog_far)
    alley.set_ground(x0=-32, x1=32, z0=-32, z1=32, path_z=(1, 5), path_block="cobblestone")
    alley.add_house(-9, -6, w=6, d=5, wall="spruce_planks", roof="oak_planks")
    alley.add_house(3, -6, w=6, d=5, wall="oak_planks", roof="cobblestone")
    alley.set(-1, 0, -2, "anvil")
    alley.set(1, 0, -2, "crafting_table")
    for _x in (-3, 3):
        alley.set(_x, 0, 6, "oak_log")
        alley.set(_x, 1, 6, "soul_lantern" if night else "lantern")
    alley.add_tree_ring(x0=-12, x1=12, z_back=-11, z_front=13)
    Stage.write_variant(SETS_DIR, name, alley.build_voxel(name), backdrop_seed=seed)


PROJ = Path(__file__).resolve().parents[1]
SETS_DIR = PROJ / "sets"


def build_sets(proj_dir: Path) -> None:
    SETS_DIR.mkdir(parents=True, exist_ok=True)
    _build_square("day", 62, "square-day", 21)
    _build_square("sunset", 58, "square-sunset", 22)
    _build_square("night", 46, "square-night", 23, night=True)
    _build_square("sunset", 62, "square-dawn", 24)  # sunrise look via sunset preset
    _build_alley("sunset", 52, "market-alley-sunset", 37)
    _build_alley("night", 46, "market-alley-night", 38, night=True)


if __name__ == "__main__":
    build_sets(PROJ)
