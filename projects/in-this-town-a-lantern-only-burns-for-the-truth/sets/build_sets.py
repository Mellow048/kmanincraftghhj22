#!/usr/bin/env python3
"""Voxel sets builder for `in-this-town-a-lantern-only-burns-for-the-truth`.

Four sets, all with open +Z camera corridors (structures at z <= 3, play space z 0..6,
cameras z >= 5):
  home-dusk        01-15  sunset porch, house, paper star + porch lantern
  mine-road-night  16-19, 37-40  night road, hollow mine mouth + waiting area
  square-night     20-31  night town square, houses, clock tower, gathered neighbors
  mine-tunnel      32-36  enclosed cave tunnel with timber frames and wall corner
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def build_home_dusk(sets_dir: Path) -> None:
    st = Stage(sky="sunset", fog_near=22, fog_far=84, sky_color="#f2a56b", fog_color="#f8c9a0")
    st.set_ground(x0=-14, x1=18, z0=-10, z1=15, top="grass_block", path_z=(5, 8), path_block="cobblestone")
    # extra dirt path from porch steps out to the lane
    st.fill(-1, -1, 3, 1, -1, 4, "cobblestone")

    # ---- house: x=-3..4, z=-4..0, front wall at z=0 (doorway x=0..1)
    st.fill(-3, -1, -4, 4, -1, 0, "stone_bricks")
    st.fill(-3, 0, -4, 4, 3, 0, "oak_planks")
    # hollow the room so the dark doorway reads as an interior
    st.fill(-2, 0, -3, 3, 2, -1, "air")
    st.fill(-2, -1, -3, 3, -1, -1, "oak_planks")
    for px, pz in ((-3, -4), (4, -4), (-3, 0), (4, 0)):
        st.fill(px, 0, pz, px, 4, pz, "dark_oak_log")
    # roof
    st.fill(-4, 4, -5, 5, 4, 1, "spruce_planks")
    st.fill(-3, 5, -4, 4, 5, 0, "dark_oak_planks")
    st.fill(-2, 6, -3, 3, 6, -1, "spruce_planks")
    # front wall details: open doorway at x=0..1, glass window at x=2
    st.fill(0, 0, 0, 1, 1, 0, "air")
    st.fill(0, 2, 0, 1, 2, 0, "dark_oak_log")
    st.fill(2, 1, 0, 2, 2, 0, "glass")
    st.fill(2, 0, 0, 2, 0, 0, "dark_oak_log")
    st.fill(2, 3, 0, 2, 3, 0, "dark_oak_log")
    # fixed wall lantern on the house (the animated porch lantern is a blockProp)
    st.set(4, 2, 0, "lantern")
    st.set(-3, 2, 0, "lantern")

    # ---- porch deck x=-4..5, z=1..3, posts + beam
    st.fill(-4, -1, 1, 5, -1, 3, "oak_planks")
    for px in (-4, 5):
        st.fill(px, 0, 2, px, 3, 2, "dark_oak_log")
    st.fill(-4, 4, 2, 5, 4, 2, "spruce_planks")
    # porch step to the path
    st.fill(-1, -1, 4, 1, -1, 4, "stone_bricks")

    # ---- lantern stand: single dark_oak_log block at x=4, z=2 (surface y=1.0)
    st.fill(4, 0, 2, 4, 0, 2, "dark_oak_log")
    # a small hook post behind the star + extra star anchor post at x=5, z=2
    st.fill(5, 0, 2, 5, 1, 2, "oak_log")

    # fixed town lamp and trees behind
    st.add_lamp(10, 4, lit=True)
    st.add_lamp(-8, 4, lit=True)
    st.add_trees([10, 14, -9, -12], z=-8, h=7)

    Stage.write_variant(sets_dir, "home-dusk", st.build_voxel("home-dusk"), backdrop_seed=23)


def build_mine_road_night(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=11, fog_far=48, sky_color="#0e1428", fog_color="#1a2544")
    st.set_ground(x0=-14, x1=14, z0=-10, z1=17, top="coarse_dirt", path_z=None)
    # wide cobble mine road from the mouth down to camera foreground
    st.fill(-3, -1, -2, 3, -1, 16, "cobblestone")
    st.fill(-4, -1, -2, -4, -1, 16, "mossy_cobblestone")
    st.fill(4, -1, -2, 4, -1, 16, "mossy_cobblestone")
    # worn rail strips leading out of the mine
    st.fill(-1, -1, -2, -1, -1, 8, "smooth_stone")
    st.fill(1, -1, -2, 1, -1, 8, "smooth_stone")

    # ---- mine cliff wall across z=-4..-3 (x=-10..10, y=0..5)
    st.fill(-10, 0, -4, 10, 5, -3, "stone")
    for (mx, my) in ((-9, 1), (-7, 3), (-5, 2), (5, 1), (7, 4), (9, 2), (-8, 5), (8, 5)):
        st.set(mx, my, -3, "mossy_cobblestone" if (mx + my) % 2 else "cracked_stone")
    for (ox, oy) in ((-6, 4), (-4, 1), (6, 3), (8, 1), (4, 5)):
        st.set(ox, oy, -3, "coal_ore" if ox % 2 else "iron_ore")
    # rock shelf above the mouth
    st.fill(-3, 6, -4, 3, 6, -3, "deepslate")

    # hollow mine mouth corridor: opening x=-1..1, y=0..2
    st.fill(-1, 0, -4, 1, 2, -3, "air")
    st.fill(-1, 0, -7, 1, 2, -5, "air")
    # interior shell around the corridor (back + sides + roof)
    st.fill(-3, 0, -8, 3, 4, -7, "deepslate")
    st.fill(-3, 0, -7, -2, 4, -4, "stone")
    st.fill(2, 0, -7, 3, 4, -4, "stone")
    st.fill(-3, 3, -7, 3, 4, -4, "deepslate")
    st.fill(-1, -1, -7, 1, -1, -4, "stone_bricks")

    # timber arch framing the mouth at z=-2
    for px in (-2, 2):
        st.fill(px, 0, -2, px, 3, -2, "dark_oak_log")
    st.fill(-2, 3, -2, 2, 3, -2, "dark_oak_log")
    st.set(-2, 2, -2, "lantern")
    st.set(2, 2, -2, "lantern")
    # dark hanging lamp inside over Mira's corner (unlit-looking but readable)
    st.set(0, 2, -5, "lantern_hang")

    # road lamps
    for lx, lz in ((-4, 2), (4, 2), (-5, 9), (5, 9)):
        st.add_lamp(lx, lz, lit=True)
    # waiting ledge stones near the mouth
    st.fill(-5, -1, 1, -4, -1, 4, "stone_bricks")
    st.fill(4, -1, 1, 5, -1, 4, "stone_bricks")
    st.add_trees([-8, -11, 8, 11], z=-7, h=7)

    Stage.write_variant(sets_dir, "mine-road-night", st.build_voxel("mine-road-night"), backdrop_seed=29)


def build_square_night(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=13, fog_far=58, sky_color="#101830", fog_color="#1b2746")
    st.set_ground(x0=-16, x1=16, z0=-12, z1=16, top="grass_block", path_z=None)
    # big cobble plaza with a stone-brick center disk
    st.fill(-10, -1, 0, 10, -1, 13, "cobblestone")
    st.fill(-6, -1, 3, 6, -1, 10, "stone_bricks")
    st.fill(-1, -1, 3, 1, -1, 12, "mossy_cobblestone")
    st.fill(0, -1, 3, 0, -1, 12, "cobblestone")

    # houses along the back z<=0
    st.add_house(-13, z0=-4, w=6, d=5, wall="bricks", roof="spruce_planks", door=True, lanterns=True)
    st.add_house(-6, z0=-4, w=6, d=5, wall="oak_planks", roof="dark_oak_planks", door=True, lanterns=True)
    st.add_house(1, z0=-4, w=6, d=5, wall="bricks", roof="spruce_planks", door=True, lanterns=True)
    # clock tower on the right back corner (above z=-1)
    tower = st.add_clock_tower(8, z0=-4, h=9)

    # stone well on the left side of the plaza (clearly a well, away from center blocking)
    st.fill(-9, 0, 1, -7, 0, 3, "cobblestone")
    st.fill(-8, 0, 2, -8, 0, 2, "water")
    st.fill(-8, 1, 1, -8, 1, 1, "oak_log")
    st.fill(-8, 1, 3, -8, 1, 3, "oak_log")
    st.fill(-8, 2, 1, -8, 2, 3, "spruce_planks")

    # lantern posts around the plaza (kept at z<=2 so camera lane is clear)
    for lx in (-10, -4, 3, 9):
        st.add_lamp(lx, 1, lit=True)
    # a few stone benches at the back for gathered neighbors
    st.fill(-5, 0, 2, -4, 0, 2, "oak_slab_top")
    st.fill(4, 0, 2, 5, 0, 2, "oak_slab_top")
    st.add_trees([-14, 13], z=-8, h=7)

    Stage.write_variant(sets_dir, "square-night", st.build_voxel("square-night"), backdrop_seed=31)
    _ = tower


def build_mine_tunnel(sets_dir: Path) -> None:
    st = Stage(sky="cave", fog_near=12, fog_far=44, sky_color="#141722", fog_color="#1a1d29")
    st.set_ground(x0=-9, x1=9, z0=-10, z1=13, top="stone", path_z=None)
    st.add_interior_subfloor(-5, -8, 5, 13, subfloor="cobblestone", collar_block="stone", collar=4)
    # floor
    st.fill(-5, -1, -8, 5, -1, 13, "stone")
    st.fill(-1, -1, -8, 1, -1, 12, "smooth_stone")
    # enclosing rock: back wall z=-8..-7, side walls x=-5..-4 and x=4..5, ceiling y=5 (z<=2)
    st.fill(-5, 0, -8, 5, 6, -7, "deepslate")
    st.fill(-5, 0, -8, -4, 6, 2, "stone")
    st.fill(4, 0, -8, 5, 6, 2, "stone")
    st.fill(-5, 5, -8, 5, 6, 2, "deepslate")
    # rocky irregularity
    for (wx, wy, wz, blk) in [(-4, 1, -6, "cobbled_deepslate"), (-4, 3, -3, "andesite"), (-4, 2, 0, "cobbled_deepslate"),
                              (4, 1, -6, "cobbled_deepslate"), (4, 3, -2, "andesite"), (4, 2, 1, "cobbled_deepslate"),
                              (-3, 4, -7, "coal_ore"), (2, 4, -7, "iron_ore"), (-4, 4, -5, "coal_ore")]:
        st.set(wx, wy, wz, blk)
    # ore veins visible in the side walls (inner face x=-4 / x=4)
    st.set(-4, 2, -4, "emerald_ore")
    st.set(4, 2, -4, "coal_ore")
    st.set(-4, 1, -2, "iron_ore")
    st.set(4, 1, -1, "coal_ore")

    # timber frames (kept at inner faces so middle stays open)
    for fz in (-1, -5):
        st.fill(-3, 0, fz, -3, 4, fz, "dark_oak_log")
        st.fill(3, 0, fz, 3, 4, fz, "dark_oak_log")
        st.fill(-3, 4, fz, 3, 4, fz, "dark_oak_log")
    # warm practicals on the frames/walls
    st.set(-3, 3, -1, "lantern")
    st.set(3, 3, -1, "lantern")
    st.set(-3, 3, -5, "lantern")
    st.set(3, 3, -5, "lantern")
    st.set(0, 3, -5, "lantern_hang")

    Stage.write_variant(sets_dir, "mine-tunnel", st.build_voxel("mine-tunnel"), backdrop_seed=37)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for old in sets_dir.glob("scene-*"):
        old.unlink()

    build_home_dusk(sets_dir)
    build_mine_road_night(sets_dir)
    build_square_night(sets_dir)
    build_mine_tunnel(sets_dir)

    spots = {
        "porch_hero": [2.9, 0.0, 2.6],
        "porch_mira": [3.75, 0.0, 3.05],
        "porch_lantern": [4.5, 1.02, 3.20],
        "porch_star": [5.5, 1.50, 3.12],
        "house_door": [0.5, 0.0, 0.4],
        "road_start": [0.0, 0.0, 3.6],
        "mine_mouth": [0.0, 0.0, 0.2],
        "mine_mira": [0.0, 0.0, -5.2],
        "square_hero": [1.2, 0.0, 4.2],
        "square_elder": [-1.5, 0.0, 4.6],
        "square_crowd_l": [-3.8, 0.0, 3.2],
        "square_crowd_r": [4.2, 0.0, 3.4],
        "tunnel_mira": [3.22, 0.0, -3.4],
        "tunnel_hero": [2.0, 0.0, -2.7],
        "tunnel_entrance": [0.0, 0.0, 3.4],
    }
    shot_sets = {
        **{f"{i:02d}": "home-dusk" for i in range(1, 16)},
        **{f"{i:02d}": "mine-road-night" for i in range(16, 20)},
        **{f"{i:02d}": "square-night" for i in range(20, 32)},
        **{f"{i:02d}": "mine-tunnel" for i in range(32, 37)},
        **{f"{i:02d}": "mine-road-night" for i in range(37, 41)},
    }
    Stage.write_anchors(sets_dir, "home-dusk", [f"{i:02d}" for i in range(1, 41)], spots, shot_sets=shot_sets)
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
