#!/usr/bin/env python3
"""Voxel sets for `the-player-who-found-a-castle-inside-a-mountain`.

Five states of one place:

  mine-tunnel    01-07   the working tunnel, timber frames, ore in the walls
  castle-hall    08-15   the sealed hall behind the wall: beams, banners, a set table
  castle-throne  16-18, 22  the throne end, deepslate, a gold nameplate
  surface-night  21      the village above, lamps on, nobody aware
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


# --------------------------------------------------------------------------- tunnel
def build_mine_tunnel(sets_dir: Path) -> None:
    st = Stage(sky="cave", fog_near=13, fog_far=46, sky_color="#151822", fog_color="#1b1e2a")
    st.set_ground(x0=-10, x1=10, z0=-12, z1=14, top="stone", path_z=None)
    st.add_interior_subfloor(-5, -9, 5, 14, subfloor="cobblestone", collar_block="stone", collar=4)
    st.fill(-5, -1, -9, 5, -1, 14, "stone")
    st.fill(-1, -1, -9, 1, -1, 13, "smooth_stone")

    # enclosing rock so the tunnel is a tunnel
    st.fill(-5, 0, -9, 5, 6, -8, "deepslate")
    st.fill(-5, 0, -9, -4, 6, 3, "stone")
    st.fill(4, 0, -9, 5, 6, 3, "stone")
    st.fill(-5, 5, -9, 5, 6, 3, "deepslate")

    # the far wall Cass is working on (z=-8), with a crack in it
    st.fill(-2, 0, -8, 2, 4, -8, "stone_bricks")
    st.set(0, 1, -8, "cracked_stone")
    st.set(0, 2, -8, "cracked_stone")
    st.set(-1, 3, -8, "cracked_stone")

    # ore veins in the side walls
    for (wx, wy, wz, blk) in [(-4, 2, -4, "emerald_ore"), (4, 2, -4, "coal_ore"),
                              (-4, 1, -2, "iron_ore"), (4, 1, -1, "coal_ore"),
                              (-4, 3, -6, "coal_ore"), (4, 3, -7, "iron_ore")]:
        st.set(wx, wy, wz, blk)

    # timber frames on the inner faces, middle stays walkable
    for fz in (0, -5):
        st.fill(-3, 0, fz, -3, 4, fz, "dark_oak_log")
        st.fill(3, 0, fz, 3, 4, fz, "dark_oak_log")
        st.fill(-3, 4, fz, 3, 4, fz, "dark_oak_log")

    # practicals behind every camera, plus a couple inside the wall cells
    st.set(-3, 3, -9, "lantern")
    st.set(3, 3, -9, "lantern")
    st.set(0, 4, -9, "lantern")
    st.set(-5, 3, -2, "lantern")
    st.set(5, 3, -3, "lantern")

    Stage.write_variant(sets_dir, "mine-tunnel", st.build_voxel("mine-tunnel"), backdrop_seed=81)


# --------------------------------------------------------------------------- hall
def _hall_shell(st: Stage) -> None:
    """Shared masonry: floor, side walls, ceiling beams. Camera zone z >= 4 stays open."""
    st.fill(-9, -1, -14, 9, -1, 5, "stone_bricks")
    st.fill(-1, -1, -14, 1, -1, 5, "smooth_stone")
    # side walls and back
    st.fill(-9, 0, -14, -8, 8, 5, "deepslate_bricks")
    st.fill(8, 0, -14, 9, 8, 5, "deepslate_bricks")
    st.fill(-9, 0, -14, 9, 8, -14, "stone_bricks")
    st.fill(-9, 7, -14, 9, 8, 5, "deepslate")
    # ceiling beams
    for bz in (-11, -7, -3, 1):
        st.fill(-8, 6, bz, 8, 6, bz, "dark_oak_log")
        st.set(-8, 5, bz, "dark_oak_log")
        st.set(8, 5, bz, "dark_oak_log")
    # pillars down the sides
    for pz in (-12, -6, 0, 4):
        st.fill(-6, 0, pz, -6, 6, pz, "quartz_block")
        st.fill(6, 0, pz, 6, 6, pz, "quartz_block")


def build_castle_hall(sets_dir: Path) -> None:
    st = Stage(sky="cave", fog_near=16, fog_far=58, sky_color="#2a2118", fog_color="#332a1e")
    st.set_ground(x0=-14, x1=14, z0=-16, z1=13, top="stone_bricks", path_z=None)
    _hall_shell(st)

    # the broken doorway Cass came through (left of frame, x=-8 wall)
    st.fill(-9, 0, 2, -8, 3, 4, "air")
    st.set(-9, 4, 2, "cracked_stone")
    st.set(-8, 4, 4, "cracked_stone")

    # set table, four chairs, a meal left standing
    st.fill(-3, 0, -2, 3, 0, -2, "oak_slab_top")
    st.fill(-3, 1, -2, 3, 1, -2, "air")
    st.set(-3, 0, -4, "oak_stairs_s")
    st.set(3, 0, -4, "oak_stairs_s")
    for tx in (-2, 0, 2):
        st.set(tx, 1, -2, "flower_pot")
    st.set(1, 1, -2, "cake")

    # banners hanging from the beams
    for bx in (-5, -2, 2, 5):
        st.fill(bx, 2, -11, bx, 5, -11, "red_wool")
        st.set(bx, 1, -11, "red_carpet")
    for bx in (-4, 4):
        st.fill(bx, 3, -7, bx, 6, -7, "cyan_wool")

    # red carpet running to the throne
    st.fill(-2, 0, -13, 2, 0, 3, "red_carpet")

    # bookshelves against the walls
    for bz in (-10, -8):
        st.set(-8, 1, bz, "air")
        st.set(-7, 1, bz, "bookshelf")
        st.set(7, 1, bz, "bookshelf")

    # warm practicals along the hall
    for lz in (-12, -8, -4, 0, 4):
        st.set(-4, 3, lz, "lantern_hang")
        st.set(4, 3, lz, "lantern_hang")
    st.set(-7, 5, -13, "lamp_on")
    st.set(7, 5, -13, "lamp_on")

    Stage.write_variant(sets_dir, "castle-hall", st.build_voxel("castle-hall"), backdrop_seed=82)


def build_castle_throne(sets_dir: Path) -> None:
    st = Stage(sky="cave", fog_near=14, fog_far=52, sky_color="#2b2016", fog_color="#34291c")
    st.set_ground(x0=-14, x1=14, z0=-16, z1=13, top="stone_bricks", path_z=None)
    _hall_shell(st)

    st.fill(-2, 0, -13, 2, 0, 6, "red_carpet")

    # the throne: deepslate dais, quartz arms, gold behind the head
    st.fill(-2, 0, -13, 2, 1, -11, "deepslate_bricks")
    st.fill(-1, 2, -13, 1, 3, -13, "deepslate_bricks")
    st.set(-2, 2, -12, "quartz_block")
    st.set(2, 2, -12, "quartz_block")
    st.set(-2, 3, -12, "quartz_block")
    st.set(2, 3, -12, "quartz_block")
    st.set(0, 4, -13, "gold_block")
    st.set(0, 5, -13, "gold_block")

    # side braziers so the throne reads at night-cave exposure
    st.set(-4, 1, -12, "campfire")
    st.set(4, 1, -12, "campfire")
    st.set(-4, 2, -12, "air")
    st.set(4, 2, -12, "air")
    st.set(-5, 3, -14, "lantern_hang")
    st.set(5, 3, -14, "lantern_hang")
    st.set(0, 6, -14, "lamp_on")

    # a second set of banners flanking the dais
    for bx in (-6, 6):
        st.fill(bx, 2, -12, bx, 5, -12, "red_wool")

    Stage.write_variant(sets_dir, "castle-throne", st.build_voxel("castle-throne"), backdrop_seed=83)


# --------------------------------------------------------------------------- surface
def build_surface_night(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=26, fog_far=96)
    st.set_ground(x0=-26, x1=30, z0=-16, z1=26, path_z=(2, 7), path_block="cobblestone")
    st.fill(-5, -1, 0, 5, -1, 7, "stone_bricks")
    st.add_house(-11, z0=-6, w=6, d=5, wall="oak_planks", roof="bricks", door=True)
    st.add_house(0, z0=-9, w=6, d=5, wall="spruce_planks", roof="cobblestone", door="open")
    st.add_house(11, z0=-6, w=6, d=5, wall="birch_planks", roof="spruce_planks", door=True)
    # the mountain the tunnel goes under: a solid rock ridge behind the village
    st.fill(-22, 0, -16, 24, 3, -15, "stone")
    st.fill(-20, 4, -16, 22, 6, -15, "stone")
    st.fill(-14, 7, -16, 16, 8, -15, "cobblestone")
    st.set(4, 3, -16, "air")  # the tunnel mouth, barely a hole
    st.set(4, 2, -16, "air")
    st.add_trees([-22, -17, 19, 26], z=-12, h=5)
    st.add_lamp(-3, 2, lit=True)
    st.add_lamp(5, 2, lit=True)
    st.add_lamp(12, 2, lit=True)
    Stage.write_variant(sets_dir, "surface-night", st.build_voxel("surface-night"), backdrop_seed=84)


SHOT_SETS = {
    "01": "mine-tunnel", "02": "mine-tunnel", "03": "mine-tunnel",
    "04": "mine-tunnel", "05": "mine-tunnel", "06": "mine-tunnel",
    "07": "mine-tunnel",
    "08": "castle-hall", "09": "castle-hall", "10": "castle-hall",
    "11": "castle-hall", "12": "castle-hall", "13": "castle-hall",
    "14": "castle-hall", "15": "castle-hall",
    "16": "castle-throne", "17": "castle-throne", "18": "castle-throne",
    "19": "castle-hall", "20": "castle-hall",
    "21": "surface-night",
    "22": "castle-throne",
}

SPOTS = {
    "tunnel_hero": [1.6, 0.0, 2.4],
    "tunnel_wall": [0.0, 1.6, -7.4],
    "hall_door": [-6.4, 0.0, 3.4],
    "hall_mid": [0.0, 0.0, 6.0],
    "hall_table": [0.0, 0.0, 1.2],
    "throne_front": [0.0, 0.0, -8.0],
    "nameplate": [0.0, 4.4, -13.0],
    "village_center": [0.0, 0.0, 4.0],
    "mountain_mouth": [4.0, 1.0, -15.0],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    build_mine_tunnel(sets_dir)
    build_castle_hall(sets_dir)
    build_castle_throne(sets_dir)
    build_surface_night(sets_dir)

    Stage.write_anchors(
        sets_dir,
        "mine-tunnel",
        list(SHOT_SETS),
        SPOTS,
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(SPOTS, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
