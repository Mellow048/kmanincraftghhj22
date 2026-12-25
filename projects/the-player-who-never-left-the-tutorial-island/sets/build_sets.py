#!/usr/bin/env python3
"""Voxel sets for `the-player-who-never-left-the-tutorial-island`.

The island never changes. Only the light does.

  island-day     01-12   bright tutorial island: one tree, one workbench, one chest,
                         a log pile, a physical STEP 1 board, an empty dock, a BOAT sign
  island-dusk    13-15   the same island at sunset; the dock is empty, no boat has ever come
  island-night   16, 18  the same island at night with lanterns, plus a distant mainland cabin
                         with one warm lit window across the water
  mainland-night 17, 21  interior room on the mainland: desk, monitor, chair, wall board,
                         window, bookshelves, lamp; the stranger retypes the tutorial line
  sea-night      19,20,22 open water with the whole island small behind Arlo, logs still stacked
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

# ---- island cell coordinates (block cells, world = cell + 0.5 on x/z) ----
ISLAND_X0, ISLAND_X1 = -14, 13          # world x -14..14
ISLAND_Z0, ISLAND_Z1 = -12, 10          # world z -12..11
TREE_CELL = (-4, -4)
BENCH_CELL = (-2, 1)
CHEST_CELL = (2, 2)
PILE_X0, PILE_X1 = 4, 7
PILE_Z0, PILE_Z1 = 1, 3

BOARD_CELLS = (-9, 2, -1, -7, 3, 1)     # x0,y0,z0,x1,y1,z1 tutorial board
TALLY_CELLS = (9, 1, 2, 11, 3, 2)       # tally board on posts
BOAT_SIGN_CELLS = (-5, 1, 9, -3, 2, 9)  # BOAT sign near dock entrance


def _water(st: Stage, x0: int, x1: int, z0: int, z1: int) -> None:
    st.fill(x0, -2, z0, x1, -2, z1, "stone")
    st.fill(x0, -1, z0, x1, -1, z1, "water")


def _island_land(st: Stage) -> None:
    # sand shelf, grass interior at the same walkable top (top of y=-1 block = y 0)
    st.fill(ISLAND_X0, -2, ISLAND_Z0, ISLAND_X1, -2, ISLAND_Z1, "dirt")
    st.fill(ISLAND_X0, -1, ISLAND_Z0, ISLAND_X1, -1, ISLAND_Z1, "sand")
    st.fill(-12, -1, -10, 11, -1, 8, "grass_block")
    # a dirt path from the island middle to the dock
    st.fill(-1, -1, 4, 0, -1, 9, "dirt_path")

    # the one tree (trunk cell (-4,-4), world centre (-3.5, -3.5))
    tx, tz = TREE_CELL
    for y in range(0, 6):
        st.set(tx, y, tz, "oak_log")
    st.fill(tx - 2, 4, tz - 2, tx + 2, 5, tz + 2, "oak_leaves")
    st.fill(tx - 2, 6, tz - 2, tx + 2, 6, tz + 2, "oak_leaves")
    st.fill(tx - 1, 6, tz - 1, tx + 1, 7, tz + 1, "oak_leaves")
    st.set(tx - 3, 5, tz - 1, "oak_leaves")
    st.set(tx + 3, 5, tz, "oak_leaves")

    # the one workbench
    st.set(BENCH_CELL[0], 0, BENCH_CELL[1], "crafting_table")

    # the log pile: four years of step one, stacked beside the chest
    for x in range(PILE_X0, PILE_X1 + 1):
        for z in range(PILE_Z0, PILE_Z1 + 1):
            st.set(x, 0, z, "oak_log")
    for x in range(PILE_X0, PILE_X1):
        for z in range(PILE_Z0, PILE_Z1):
            st.set(x, 1, z, "oak_log")
    for x in range(PILE_X0 + 1, PILE_X0 + 3):
        for z in range(PILE_Z0 + 1, PILE_Z0 + 2):
            st.set(x, 2, z, "oak_log")
    st.set(PILE_X0 + 1, 2, PILE_Z0 + 1, "oak_log")

    # physical tutorial board on two posts: board front face at z=0.0, glyphs at z=0.07
    bx0, by0, bz0, bx1, by1, bz1 = BOARD_CELLS
    st.fill(bx0, 0, bz0, bx0, 1, bz0, "oak_log")
    st.fill(bx1, 0, bz0, bx1, 1, bz0, "oak_log")
    st.fill(bx0, 2, bz0, bx1, 3, bz0, "dark_oak_planks")

    # physical tally board on two posts: front face at z=3.0
    tx0, ty0, tz0, tx1, ty1, tz1 = TALLY_CELLS
    st.fill(tx0, 0, tz0, tx0, 0, tz0, "oak_log")
    st.fill(tx1, 0, tz0, tx1, 0, tz0, "oak_log")
    st.fill(tx0, 1, tz0, tx1, 3, tz0, "spruce_planks")

    # physical BOAT sign near the dock entrance: front face at z=10.0
    sx0, sy0, sz0, sx1, sy1, sz1 = BOAT_SIGN_CELLS
    st.fill((sx0 + sx1) // 2, 0, sz0, (sx0 + sx1) // 2, 0, sz0, "oak_log")
    st.fill(sx0, 1, sz0, sx1, 2, sz0, "dark_oak_planks")

    # small island dressing (flowers / grass, no second tree)
    for (fx, fz, blk) in [
        (-11, 4, "poppy"), (-9, 7, "short_grass"), (-6, 5, "dandelion"),
        (8, -6, "fern"), (10, 0, "poppy"), (7, 7, "short_grass"),
        (-11, -6, "short_grass"), (-8, -8, "dandelion"), (2, -8, "poppy"),
        (9, -9, "short_grass"), (-1, -9, "dandelion"), (12, 4, "fern"),
        (5, -5, "short_grass"), (-6, -1, "poppy"), (3, 6, "short_grass"),
    ]:
        st.set(fx, 0, fz, blk)

    # the empty dock: planks y=-1 (top y=0), posts on both edges, no boat
    st.fill(-2, -1, 11, 1, -1, 17, "oak_planks")
    for pz in (11, 14, 17):
        for px in (-2, 1):
            st.set(px, 0, pz, "oak_log")
            st.set(px, 1, pz, "oak_log")


def _lanterns(st: Stage, *, dock: bool = True, tree: bool = True) -> None:
    # warm lanterns on the island board posts/ground and dock posts for night readability
    st.set(-9, 0, 0, "lantern")
    st.set(-7, 0, 0, "lantern")
    if tree:
        st.set(-5, 0, -3, "lantern")
        st.set(-3, 0, 3, "lantern")
    if dock:
        st.set(-2, 2, 14, "lantern")
        st.set(1, 2, 17, "lantern")


def _mainland_cabin(st: Stage) -> None:
    """Distant mainland shack across the water with one warm lit window facing the island (-Z)."""
    # low land mass at z 29..45
    st.fill(-9, -2, 29, 9, -2, 45, "dirt")
    st.fill(-9, -1, 29, 9, -1, 45, "sand")
    st.fill(-7, -1, 31, 7, -1, 43, "grass_block")
    st.fill(0, -1, 28, 1, -1, 30, "oak_planks")  # tiny jetty toward island

    # cabin shell x -4..4, z 33..39, floor top y=0
    st.fill(-4, -1, 33, 4, -1, 39, "spruce_planks")
    # walls
    st.fill(-4, 0, 33, 4, 3, 39, "spruce_planks")
    st.fill(-3, 0, 34, 3, 2, 38, "air")
    # roof
    st.fill(-5, 4, 32, 5, 4, 40, "dark_oak_planks")
    st.fill(-3, 5, 34, 3, 5, 38, "dark_oak_planks")
    # warm lit window facing -Z (island side): cells x -1..1, y 1..2, z=33
    st.fill(-1, 1, 33, 1, 2, 33, "glass")
    # warm interior lanterns visible through the window
    st.set(0, 2, 35, "lantern")
    st.set(-1, 1, 36, "lantern")
    st.set(1, 1, 36, "lantern")
    # door slab / frame hint
    st.fill(-3, 0, 33, -3, 2, 33, "dark_oak_planks")


def island(sky: str, seed: int, *, lit: bool = False, mainland: bool = False) -> Stage:
    if sky == "day":
        fog_near, fog_far = 34, 135
    elif sky == "sunset":
        fog_near, fog_far = 30, 120
    else:
        fog_near, fog_far = 22, 105
    ext = 46 if mainland else 36
    z1 = 50 if mainland else 36
    st = Stage(sky=sky, fog_near=fog_near, fog_far=fog_far)
    _water(st, -ext, ext, -30, z1)
    _island_land(st)
    if lit:
        _lanterns(st, dock=True, tree=True)
    if mainland:
        _mainland_cabin(st)
    return st


def mainland_room(seed: int) -> Stage:
    """Interior typist room. North wall z=-6 + side walls; south (+Z) open for the camera corridor."""
    st = Stage(sky="night", fog_near=14, fog_far=46)
    # floor top y=0 (floor blocks y=-1)
    st.fill(-7, -2, -6, 6, -2, 8, "stone_bricks")
    st.fill(-7, -1, -6, 6, -1, 8, "oak_planks")
    st.fill(-4, -1, -5, 3, -1, 2, "red_wool")     # rug flush at y=-1
    # walls: back z=-6, left x=-7, right x=6, up to y=4 (world y 0..5)
    st.fill(-7, 0, -6, 6, 4, -6, "oak_planks")
    st.fill(-7, 0, -6, -7, 4, 4, "oak_planks")
    st.fill(6, 0, -6, 6, 4, 4, "oak_planks")
    # dark wainscot + corner posts
    st.fill(-7, 0, -6, 6, 0, -6, "dark_oak_planks")
    st.fill(-7, 0, -6, -7, 0, 4, "dark_oak_planks")
    st.fill(6, 0, -6, 6, 0, 4, "dark_oak_planks")
    # wall tutorial board mounted on back wall: cells x -3..1, y 2..3, z=-6; front face z=-5.0
    st.fill(-3, 2, -6, 1, 3, -6, "dark_oak_planks")
    # window back wall right: x 3..5, y 2..3, z=-6 glass, with a lantern just outside
    st.fill(3, 2, -6, 5, 3, -6, "glass")
    st.set(4, 2, -7, "lantern")
    st.set(4, 1, -7, "lantern")
    # bookshelf on back wall left and a couple of crates / barrels
    st.fill(-6, 1, -6, -5, 3, -6, "bookshelf")
    st.set(-6, 0, -3, "barrel")
    st.set(-6, 1, -3, "barrel")
    st.set(-6, 0, -2, "bookshelf")
    # low plank desk slab (top y=0.5) for the seated typist, monitor + keyboard sit on it
    st.fill(-1, 0, -4, 2, 0, -4, "oak_slab_bot")
    # warm lantern by the wall right of the board
    st.set(2, 0, -5, "lantern")
    # a potted poppy by the left wall
    st.set(-5, 0, 1, "potted_poppy")
    return st


def sea(seed: int) -> Stage:
    """Open night water; the whole island small behind Arlo, tree + stacked logs still on it."""
    st = Stage(sky="night", fog_near=20, fog_far=95)
    _water(st, -36, 36, -34, 26)
    # distant silhouette island: x -8..8, z -27..-14
    st.fill(-8, -2, -27, 8, -2, -14, "dirt")
    st.fill(-8, -1, -27, 8, -1, -14, "sand")
    st.fill(-6, -1, -25, 6, -1, -16, "grass_block")
    # tree cell (-3, -22)
    tx, tz = -3, -22
    for y in range(0, 6):
        st.set(tx, y, tz, "oak_log")
    st.fill(tx - 2, 4, tz - 2, tx + 2, 5, tz + 2, "oak_leaves")
    st.fill(tx - 1, 6, tz - 1, tx + 1, 6, tz + 1, "oak_leaves")
    # workbench
    st.set(-1, 0, -19, "crafting_table")
    # stacked log pile (still stacked)
    for x in range(3, 6):
        for z in range(-19, -17):
            st.set(x, 0, z, "oak_log")
    for x in range(3, 5):
        for z in range(-19, -18):
            st.set(x, 1, z, "oak_log")
    st.set(4, 2, -18, "oak_log")
    # tutorial board silhouette
    st.fill(-7, 0, -22, -7, 1, -22, "oak_log")
    st.fill(-5, 0, -22, -5, 1, -22, "oak_log")
    st.fill(-7, 2, -22, -5, 3, -22, "dark_oak_planks")
    # min dock, empty moorings
    st.fill(-2, -1, -14, 1, -1, -8, "oak_planks")
    for pz in (-13, -11, -8):
        for px in (-2, 1):
            st.set(px, 0, pz, "oak_log")
            st.set(px, 1, pz, "oak_log")
    st.set(1, 2, -8, "lantern")
    st.set(-5, 0, -18, "lantern")
    return st


VARIANTS = {
    "island-day": lambda: island("day", 601),
    "island-dusk": lambda: island("sunset", 602),
    "island-night": lambda: island("night", 603, lit=True, mainland=True),
    "mainland-night": lambda: mainland_room(604),
    "sea-night": lambda: sea(605),
}

SHOT_SETS = {
    "01": "island-day", "02": "island-day", "03": "island-day",
    "04": "island-day", "05": "island-day", "06": "island-day",
    "07": "island-day", "08": "island-day", "09": "island-day",
    "10": "island-day", "11": "island-day", "12": "island-day",
    "13": "island-dusk", "14": "island-dusk", "15": "island-dusk",
    "16": "island-night", "17": "mainland-night", "18": "island-night",
    "19": "sea-night", "20": "sea-night", "21": "mainland-night",
    "22": "sea-night",
}

SPOTS = {
    "island_mid": [0.0, 0.0, 4.6],
    "tree_base": [-3.5, 0.0, -3.5],
    "tree_trunk": [-3.5, 1.25, -3.05],
    "tree_face": [-3.5, 1.45, -3.02],
    "tree_mid": [-3.5, 2.6, -3.5],
    "tree_top": [-3.5, 6.2, -3.5],
    "board_center": [-7.5, 3.0, 0.12],
    "board_step": [-7.5, 3.60, 0.18],
    "board_front": [-7.5, 3.0, 1.2],
    "workbench": [-1.5, 0.85, 1.5],
    "workbench_top": [-1.5, 1.05, 1.5],
    "chest": [2.5, 0.55, 2.5],
    "chest_top": [2.5, 0.98, 2.72],
    "chest_lid": [2.5, 0.95, 2.86],
    "chest_front": [2.5, 0.6, 3.4],
    "pile": [6.0, 1.5, 2.5],
    "pile_side": [4.02, 1.2, 3.2],
    "pile_top": [6.0, 3.02, 2.5],
    "pile_front": [5.6, 1.0, 4.0],
    "tally_board": [10.5, 2.5, 3.12],
    "tally_logs": [10.5, 3.56, 3.12],
    "tally_count": [10.5, 2.98, 3.12],
    "tally_tables": [10.5, 2.18, 3.12],
    "tally_years": [10.5, 1.55, 3.12],
    "boat_sign": [-3.5, 2.1, 10.12],
    "dock_start": [0.0, 0.0, 10.2],
    "dock_mid": [0.0, 0.0, 14.2],
    "dock_end": [0.0, 0.0, 16.8],
    "mooring_l": [-1.5, 1.0, 14.5],
    "mooring_r": [1.5, 1.0, 17.5],
    "cabin_window": [0.5, 2.0, 33.0],
    "cabin": [0.5, 2.2, 33.0],
    "desk_top": [0.45, 0.5, -3.4],
    "monitor": [0.45, 0.95, -3.4],
    "keyboard": [0.31, 0.55, -3.16],
    "typist": [0.3, 0.0, -2.15],
    "wall_board": [-0.5, 3.0, -4.86],
    "room_window": [4.5, 3.0, -4.95],
    "sea_arlo": [0.0, -0.62, 0.0],
    "sea_island": [0.0, 2.0, -20.0],
    "sea_tree": [-2.5, 5.0, -21.5],
    "sea_pile": [4.0, 1.8, -18.0],
    "sea_dock": [0.0, 0.6, -11.0],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    # remove stale generated sets not produced anymore (old spawn placeholders)
    keep = set(VARIANTS)
    for stale in list(sets_dir.glob("*.voxel.json")) + list(sets_dir.glob("*.backdrop.json")):
        sid = stale.name.split(".", 1)[0]
        if sid not in keep:
            stale.unlink()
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
