#!/usr/bin/env python3
"""Voxel sets builder for `in-this-town-a-lantern-only-burns-for-the-truth`.

Four sets, all with open +Z camera corridors (structures at z <= 3, play space z 0..6,
cameras z >= 5):
  home-dusk        01-15  vivid sunset porch, house (left) + open field/trees/cottage (right)
  mine-road-night  16-19, 37-40  moonlit road, mine cliff + timber arch, road lamps/trees
  square-night     20-31  moonlit town square, glowing house windows, clock tower, lamps, stall
  mine-tunnel      32-36  enclosed warm-lit cave tunnel (closed far end, timber frames, ores)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _tree(st: Stage, x: int, z: int, h: int = 7, leaf: str = "oak_leaves") -> None:
    """Simple storybook tree (manual, so it can sit anywhere off the play space)."""
    for y in range(0, h):
        st.set(x, y, z, "oak_log")
    st.fill(x - 2, h - 1, z - 2, x + 2, h - 1, z + 2, leaf)
    st.fill(x - 2, h, z - 2, x + 2, h, z + 2, leaf)
    st.fill(x - 1, h + 1, z - 1, x + 1, h + 1, z + 1, leaf)
    st.set(x + 2, h + 1, z, leaf)
    st.set(x - 2, h + 1, z, leaf)
    st.set(x, h + 1, z + 2, leaf)
    st.set(x, h + 1, z - 2, leaf)


def build_home_dusk(sets_dir: Path) -> None:
    # Vivid storybook sunset: warm peach sky, open horizon to the right (+x) and above.
    st = Stage(sky="sunset", fog_near=16, fog_far=76, sky_color="#ff9a5e", fog_color="#ffc79e")
    st.set_ground(x0=-14, x1=18, z0=-10, z1=15, top="grass_block", path_z=None)
    # cobble lane from the porch steps out toward the camera side
    st.fill(2, -1, 4, 4, -1, 14, "cobblestone")
    st.fill(1, -1, 5, 1, -1, 14, "mossy_cobblestone")
    st.fill(5, -1, 6, 5, -1, 14, "mossy_cobblestone")
    st.fill(0, -1, 8, 0, -1, 14, "dirt_path")

    # ---- house: grid x=-6..2, z=-4..0, front wall z=0 (world face z=1.0)
    st.fill(-6, -1, -4, 2, -1, 0, "stone_bricks")
    st.fill(-6, 0, -4, 2, 3, 0, "oak_planks")
    # brick base course
    for x in range(-6, 3):
        st.set(x, 0, 0, "bricks")
        st.set(x, 0, -4, "bricks")
    for z in range(-4, 1):
        st.set(-6, 0, z, "bricks")
        st.set(2, 0, z, "bricks")
    # hollow interior (room y0..2)
    st.fill(-5, 0, -3, 1, 2, -1, "air")
    # timber framing
    for px, pz in ((-6, -4), (2, -4), (-6, 0), (2, 0)):
        st.fill(px, 0, pz, px, 3, pz, "dark_oak_log")
    for py in range(0, 3):
        st.set(-3, py, 0, "dark_oak_log")
        st.set(0, py, 0, "dark_oak_log")
    st.fill(-5, 3, 0, 1, 3, 0, "dark_oak_planks")
    # doorway x=-2..-1 (y0..1 open)
    st.fill(-2, 0, 0, -1, 1, 0, "air")
    # warm doorway interior glow
    st.set(-2, 2, -2, "lantern")
    st.set(0, 2, -2, "lantern")
    # right window at grid x=1, y1..2 (glass) with glowing shroomlight right behind it
    st.fill(1, 1, 0, 1, 2, 0, "glass")
    st.set(1, 1, -1, "shroomlight")
    st.set(1, 2, -1, "shroomlight")
    st.set(0, 2, 0, "dark_oak_log")
    # left window at grid x=-5, y1..2
    st.fill(-5, 1, 0, -5, 2, 0, "glass")
    st.set(-5, 1, -1, "shroomlight")
    st.set(-5, 2, -1, "shroomlight")
    st.set(-5, 3, 0, "dark_oak_log")
    # pitched roof (overhanging the porch a little)
    st.fill(-7, 4, -5, 3, 4, 1, "spruce_planks")
    st.fill(-6, 5, -4, 2, 5, 0, "dark_oak_planks")
    st.fill(-5, 6, -3, 1, 6, -1, "spruce_planks")
    st.fill(-4, 7, -2, 0, 7, -1, "dark_oak_planks")
    # brick chimney
    st.fill(-5, 4, -3, -4, 8, -2, "bricks")

    # ---- porch deck x=-4..5, z=1..3 (top y=0), posts + beam
    st.fill(-4, -1, 1, 5, -1, 3, "oak_planks")
    st.fill(1, -1, 4, 3, -1, 4, "stone_bricks")  # step to the lane
    for px in (-4, 5):
        st.fill(px, 0, 2, px, 3, 2, "dark_oak_log")
    st.fill(-4, 4, 2, 5, 4, 2, "dark_oak_planks")
    # hanging porch lanterns (real light blocks)
    st.set(-3, 3, 2, "lantern_hang")
    st.set(0, 3, 2, "lantern_hang")
    # porch dressing: flower pots + barrel against the wall
    st.set(3, 0, 1, "potted_poppy")
    st.set(-4, 0, 1, "barrel")
    st.set(1, 0, 1, "potted_poppy")

    # ---- lantern stand (dark oak block at grid 4,0,2 -> top y=1.0) + star arm
    st.fill(4, 0, 2, 4, 0, 2, "dark_oak_log")
    st.fill(3, 3, 2, 4, 3, 2, "dark_oak_log")  # star arm from the porch post

    # ---- open right side: golden wheat field, storybook cottage, hay, flowers, trees
    for gx in range(7, 14):
        for gz in range(-6, -1):
            st.set(gx, -1, gz, "farmland")
            st.set(gx, 0, gz, "wheat")
    # small cottage at grid x=10..14, z=-4..-1
    st.fill(10, -1, -4, 14, -1, -1, "stone_bricks")
    st.fill(10, 0, -4, 14, 3, -1, "oak_planks")
    for x in range(10, 15):
        st.set(x, 0, -1, "bricks")
        st.set(x, 0, -4, "bricks")
    for px, pz in ((10, -4), (14, -4), (10, -1), (14, -1)):
        st.fill(px, 0, pz, px, 3, pz, "dark_oak_log")
    st.fill(9, 4, -5, 15, 4, 0, "spruce_planks")
    st.fill(10, 5, -4, 14, 5, -1, "dark_oak_planks")
    st.set(12, 0, -1, "oak_door_lower")
    st.set(12, 1, -1, "oak_door_upper")
    st.fill(11, 1, -1, 11, 2, -1, "glass")
    st.fill(13, 1, -1, 13, 2, -1, "glass")
    st.set(11, 1, -2, "shroomlight")
    st.set(13, 1, -2, "shroomlight")
    st.set(11, 2, -1, "lantern")
    # hay bales + barrel beside the porch
    st.set(6, 0, 1, "hay_block")
    st.set(7, 0, 1, "hay_block")
    st.set(6, 1, 1, "hay_block")
    st.set(6, 0, 2, "barrel")
    # flowers & grass tufts (kept off the actor marks x 3..5.4, z 2.6..4.2)
    for fx, fz, blk in ((5, 0, "poppy"), (6, 0, "dandelion"), (8, 0, "poppy"),
                        (9, 0, "short_grass"), (15, 0, "poppy"), (16, 0, "dandelion"),
                        (15, 2, "short_grass"), (16, -2, "poppy"), (5, 4, "dandelion"),
                        (6, 4, "poppy"), (6, 5, "short_grass"), (1, 4, "poppy"),
                        (0, 4, "short_grass"), (7, 2, "dandelion")):
        if st.grid.get((fx, -1, fz)) in (None, "grass_block"):
            st.set(fx, 0, fz, blk)
    # trees: right field + behind house (all z <= -6)
    st.add_trees([6, 11, 16, -10, -13], z=-8, h=8)
    st.add_trees([9], z=-6, h=7)

    Stage.write_variant(sets_dir, "home-dusk", st.build_voxel("home-dusk"), backdrop_seed=23)


def build_mine_road_night(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=14, fog_far=58, sky_color="#121d42", fog_color="#1f2e5c")
    st.set_ground(x0=-14, x1=14, z0=-10, z1=17, top="coarse_dirt", path_z=None)
    # wide cobble mine road from the mouth down to camera foreground
    st.fill(-3, -1, -2, 3, -1, 16, "cobblestone")
    st.fill(-4, -1, -2, -4, -1, 16, "mossy_cobblestone")
    st.fill(4, -1, -2, 4, -1, 16, "mossy_cobblestone")
    st.fill(-1, -1, -2, -1, -1, 9, "smooth_stone")
    st.fill(1, -1, -2, 1, -1, 9, "smooth_stone")

    # ---- mine cliff wall across z=-4..-3 (x=-10..10, y=0..5)
    st.fill(-10, 0, -4, 10, 5, -3, "stone")
    for (mx, my) in ((-9, 1), (-7, 3), (-5, 2), (5, 1), (7, 4), (9, 2), (-8, 5), (8, 5),
                     (-6, 1), (6, 2), (-10, 3), (10, 4)):
        st.set(mx, my, -3, "mossy_cobblestone" if (mx + my) % 2 else "cracked_stone")
    for (ox, oy) in ((-6, 4), (-4, 1), (6, 3), (8, 1), (4, 5), (-8, 2), (7, 2)):
        st.set(ox, oy, -3, "coal_ore" if ox % 2 else "iron_ore")
    st.set(-7, 4, -3, "emerald_ore")
    st.set(9, 3, -3, "andesite")
    st.set(-9, 4, -3, "tuff")
    # rock shelf / upper crags above the mouth
    st.fill(-3, 6, -4, 3, 6, -3, "deepslate")
    st.fill(-9, 6, -4, -5, 7, -3, "tuff")
    st.fill(5, 6, -4, 9, 7, -3, "tuff")
    st.set(-4, 6, -3, "mossy_cobblestone")

    # hollow mine mouth corridor: opening x=-1..1, y=0..2
    st.fill(-1, 0, -4, 1, 2, -3, "air")
    st.fill(-1, 0, -7, 1, 2, -5, "air")
    # interior shell around the corridor (back + sides + roof)
    st.fill(-3, 0, -8, 3, 4, -7, "deepslate")
    st.fill(-3, 0, -7, -2, 4, -4, "stone")
    st.fill(2, 0, -7, 3, 4, -4, "stone")
    st.fill(-3, 3, -7, 3, 4, -4, "deepslate")
    st.fill(-1, -1, -7, 1, -1, -4, "stone_bricks")
    st.set(-2, 2, -5, "lantern")
    st.set(2, 2, -6, "lantern")
    # warm wall lanterns flanking the mouth + one over the lintel
    st.set(-3, 2, -3, "lantern")
    st.set(3, 2, -3, "lantern")
    st.set(0, 4, -3, "lantern")
    st.set(-2, 1, -3, "iron_ore")
    st.set(2, 1, -3, "coal_ore")

    # timber arch framing the mouth at z=-2
    for px in (-2, 2):
        st.fill(px, 0, -2, px, 3, -2, "dark_oak_log")
    st.fill(-2, 3, -2, 2, 3, -2, "dark_oak_log")
    st.set(-2, 3, -2, "spruce_planks")
    st.set(2, 3, -2, "spruce_planks")

    # road lamps along both sides (kept clear of the play strip x -3..3)
    for lx, lz in ((-5, 3), (5, 3), (-4, 8), (4, 10), (-4, 13)):
        st.add_lamp(lx, z=lz)
    # waiting ledge stones near the mouth
    st.fill(-5, -1, 1, -4, -1, 4, "stone_bricks")
    st.fill(4, -1, 1, 5, -1, 4, "stone_bricks")
    st.set(-5, 0, 4, "potted_poppy")
    st.set(5, 0, 4, "potted_poppy")
    st.set(5, 0, 1, "barrel")
    st.set(-5, 0, 1, "barrel")
    # road-side trees + backdrop trees behind the cliff
    for tx, tz, th in ((-8, 1, 7), (8, 0, 7), (-8, 7, 8), (8, 8, 8), (-9, 13, 8), (9, 13, 8)):
        _tree(st, tx, tz, th)
    st.add_trees([-11, -8, 8, 11], z=-7, h=8)

    Stage.write_variant(sets_dir, "mine-road-night", st.build_voxel("mine-road-night"), backdrop_seed=29)


def build_square_night(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=14, fog_far=60, sky_color="#131f46", fog_color="#20305e")
    st.set_ground(x0=-16, x1=16, z0=-12, z1=16, top="grass_block", path_z=None)
    # big cobble plaza with a stone-brick center disk
    st.fill(-10, -1, 0, 10, -1, 13, "cobblestone")
    st.fill(-6, -1, 3, 6, -1, 10, "stone_bricks")
    st.fill(-1, -1, 3, 1, -1, 12, "mossy_cobblestone")
    st.fill(0, -1, 3, 0, -1, 12, "cobblestone")
    st.fill(-7, -1, 5, -7, -1, 9, "mossy_cobblestone")
    st.fill(7, -1, 5, 7, -1, 9, "mossy_cobblestone")

    # houses along the back z<=0 with glowing windows, warm wall lanterns and flower planters
    houses = [
        (-13, dict(w=6, wall="bricks", roof="spruce_planks")),
        (-6, dict(w=6, wall="oak_planks", roof="dark_oak_planks")),
        (1, dict(w=6, wall="bricks", roof="spruce_planks")),
    ]
    for x0, kw in houses:
        w = kw["w"]
        info = st.add_house(x0, z0=-4, d=5, door=True, lanterns=False, **kw)
        dx, _dz = int(info["door_at"][0]), int(info["door_at"][2])
        # glowing interior windows (shroomlight behind glass)
        for wx in (dx - 1, dx + 1):
            st.set(wx, 1, 0, "glass")
            st.set(wx, 2, 0, "glass")
            st.set(wx, 1, -1, "shroomlight")
            st.set(wx, 2, -1, "shroomlight")
        # warm wall lanterns beside the door / under the eaves
        st.set(dx - 2 if dx - 2 > x0 else x0 + 1, 2, 0, "lantern")
        if dx + 2 < x0 + w:
            st.set(dx + 2, 2, 0, "lantern")
        # roof ridge accent
        st.fill(x0 + 2, 6, -3, x0 + w - 3, 6, -2, "dark_oak_planks")
        # flower planters along the house front
        st.set(x0 + 1, 0, 1, "potted_poppy")
        st.set(x0 + w - 2, 0, 1, "potted_poppy")

    # clock tower on the right back corner (above z=-1), golden clock face + lanterns
    st.add_clock_tower(8, z0=-4, h=9)
    st.set(10, 5, -1, "gold_block")
    st.set(10, 6, -1, "gold_block")
    st.set(10, 7, -1, "gold_block")
    st.set(9, 6, -1, "lantern")
    st.set(11, 6, -1, "lantern")
    st.fill(9, 10, -3, 11, 10, -2, "dark_oak_planks")

    # stone well on the left side of the plaza
    st.fill(-9, 0, 1, -7, 0, 3, "cobblestone")
    st.fill(-8, 0, 2, -8, 0, 2, "water")
    st.fill(-8, 1, 1, -8, 1, 1, "oak_log")
    st.fill(-8, 1, 3, -8, 1, 3, "oak_log")
    st.fill(-8, 2, 1, -8, 2, 3, "spruce_planks")
    st.set(-8, 3, 2, "lantern_hang")

    # a few stone benches at the back for gathered neighbors
    st.fill(-5, 0, 2, -4, 0, 2, "oak_slab_top")
    st.fill(4, 0, 2, 5, 0, 2, "oak_slab_top")

    # market stall on the left-back of the plaza (striped wool canopy, barrels + books)
    for px, pz in ((-4, 1), (-1, 1)):
        st.fill(px, 0, pz, px, 2, pz, "oak_log")
    st.fill(-4, 3, 1, -1, 3, 1, "red_wool")
    st.set(-3, 3, 1, "white_wool")
    st.set(-2, 3, 1, "red_wool")
    st.set(-4, 0, 1, "barrel")
    st.set(-3, 0, 1, "barrel")
    st.set(-2, 0, 1, "bookshelf")
    st.set(-1, 0, 1, "barrel")
    st.set(-2, 1, 1, "potted_poppy")
    st.set(-3, 2, 1, "lantern")

    # warm street lanterns framing the plaza (kept out of the central play/camera corridor)
    for lx, lz in ((-7, 5), (8, 5), (-6, 10), (9, 10)):
        st.add_lamp(lx, z=lz)
    # hay + barrels near the right houses (behind the hero marks in shots 25-31)
    st.set(7, 0, 2, "hay_block")
    st.set(7, 1, 2, "hay_block")
    st.set(6, 0, 1, "barrel")
    st.set(8, 0, 3, "barrel")
    # flower clumps on the grass outside the plaza
    for fx, fz, blk in ((-11, 1, "poppy"), (-11, 3, "dandelion"), (11, 2, "poppy"),
                        (11, 4, "short_grass"), (-12, 6, "dandelion"), (12, 6, "poppy"),
                        (-12, 9, "short_grass"), (12, 9, "dandelion")):
        st.set(fx, 0, fz, blk)
    st.add_trees([-14, 13], z=-8, h=8)
    _tree(st, -13, 3, 7)
    _tree(st, 14, 4, 7)

    Stage.write_variant(sets_dir, "square-night", st.build_voxel("square-night"), backdrop_seed=31)


def build_mine_tunnel(sets_dir: Path) -> None:
    st = Stage(sky="cave", fog_near=10, fog_far=34, sky_color="#10141f", fog_color="#181d2c")
    st.set_ground(x0=-9, x1=9, z0=-10, z1=16, top="stone", path_z=None)
    st.add_interior_subfloor(-5, -8, 5, 13, subfloor="cobblestone", collar_block="stone", collar=4)
    # floor: dark stone with a pale smooth-stone cart path and mossy/gravel patches
    st.fill(-5, -1, -8, 5, -1, 13, "stone")
    st.fill(-1, -1, -8, 1, -1, 12, "smooth_stone")
    for (fx, fz) in ((-2, -5), (-2, 0), (-2, 5), (3, -3), (3, 2), (3, 8)):
        st.set(fx, -1, fz, "mossy_cobblestone")
    for (fx, fz) in ((2, 10), (-3, 10), (-2, 3), (3, 12)):
        st.set(fx, -1, fz, "gravel")

    # enclosing rock: back wall z=-8..-7, side walls x=-5..-4 & 4..5, ceiling y5..6 (closed to z=12)
    st.fill(-5, 0, -8, 5, 6, -7, "deepslate")
    st.fill(-5, 0, -8, -4, 6, 12, "stone")
    st.fill(4, 0, -8, 5, 6, 12, "stone")
    st.fill(-5, 5, -8, 5, 6, 12, "deepslate")
    # closed far end (so the reverse-angle shot never looks out into an empty void)
    st.fill(-5, 0, 11, 5, 6, 12, "cobbled_deepslate")
    for (wx, wy, wz, blk) in ((-4, 2, 11, "mossy_cobblestone"), (2, 3, 11, "stone"), (-2, 1, 11, "andesite"),
                              (3, 1, 11, "stone"), (0, 4, 11, "deepslate"), (1, 2, 11, "iron_ore")):
        st.set(wx, wy, wz, blk)

    # irregular rock + ore accents on the visible walls / back wall
    wall_spots = [
        (-4, 1, -6, "cobbled_deepslate"), (-4, 3, -3, "andesite"), (-4, 2, 0, "mossy_cobblestone"),
        (-4, 1, 3, "cobbled_deepslate"), (-4, 4, 5, "andesite"), (-4, 2, 8, "mossy_cobblestone"),
        (4, 1, -6, "cobbled_deepslate"), (4, 3, -2, "andesite"), (4, 2, 1, "cobbled_deepslate"),
        (4, 1, 4, "mossy_cobblestone"), (4, 4, 6, "andesite"), (4, 2, 9, "cobbled_deepslate"),
        (-3, 4, -7, "coal_ore"), (2, 4, -7, "iron_ore"), (-4, 4, -5, "coal_ore"),
        (-4, 2, -4, "emerald_ore"), (4, 2, -4, "coal_ore"), (-4, 1, -2, "iron_ore"),
        (4, 1, -1, "coal_ore"), (-3, 3, -7, "emerald_ore"), (3, 3, -7, "iron_ore"),
        (-4, 3, -7, "mossy_cobblestone"), (4, 3, 10, "mossy_cobblestone"),
    ]
    for (wx, wy, wz, blk) in wall_spots:
        st.set(wx, wy, wz, blk)

    # timber frames every 3m (cameras stay inside the corridor between them)
    for fz in (-4, -1, 2, 5, 8, 11):
        st.fill(-3, 0, fz, -3, 4, fz, "dark_oak_log")
        st.fill(3, 0, fz, 3, 4, fz, "dark_oak_log")
        st.fill(-3, 4, fz, 3, 4, fz, "dark_oak_log")
        st.set(-2, 4, fz, "spruce_planks")
        st.set(2, 4, fz, "spruce_planks")

    # warm practical lanterns: real wall lanterns set into both inner side walls + ceiling lamps
    for (lx, ly, lz) in [(-4, 2, -5), (4, 2, -2), (-4, 3, 1), (4, 3, -7),
                         (-4, 2, 4), (4, 2, 7), (-4, 3, 10), (4, 3, 4), (-4, 2, -7)]:
        st.set(lx, ly, lz, "lantern")
    for (cx, cy, cz) in ((0, 4, -6), (0, 4, 0), (0, 4, 6), (-1, 4, 9)):
        st.set(cx, cy, cz, "lantern")
    # extra glow embedded in outer side-wall cells (lights the tunnel interior)
    for (gx, gy, gz) in ((-5, 3, -2), (-5, 3, 1), (5, 3, -3), (5, 3, 9), (-5, 4, 6), (5, 4, 0)):
        st.set(gx, gy, gz, "lantern")
    # subtle set dressing in the deep background (out of actor sightlines)
    st.set(-2, 0, 9, "barrel")
    st.set(-2, 0, 10, "barrel")
    st.set(3, 0, -6, "barrel")
    st.set(-3, 0, -6, "crafting_table")

    cams = [
        {"id": "wide", "position": [0.0, 2.0, -4.5], "lookAt": [0.0, 1.2, 3.5], "fov": 48},
        {"id": "corridor", "position": [0.0, 1.7, 7.0], "lookAt": [0.0, 1.2, -4.0], "fov": 52},
    ]
    Stage.write_variant(sets_dir, "mine-tunnel", st.build_voxel("mine-tunnel", cameras=cams), backdrop_seed=37)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for old in sets_dir.glob("scene-*"):
        old.unlink()

    build_home_dusk(sets_dir)
    build_mine_road_night(sets_dir)
    build_square_night(sets_dir)
    build_mine_tunnel(sets_dir)

    spots = {
        "porch_hero": [3.45, 0.0, 3.45],
        "porch_mira": [3.9, 0.0, 3.5],
        "porch_lantern": [4.5, 1.0, 2.5],
        "porch_star": [4.0, 2.3, 3.08],
        "house_door": [-1.5, 0.0, 0.4],
        "road_start": [0.0, 0.0, 3.6],
        "mine_mouth": [0.0, 0.0, 0.2],
        "mine_mira": [0.0, 0.0, -5.2],
        "square_hero": [1.2, 0.0, 4.2],
        "square_elder": [-1.5, 0.0, 4.6],
        "square_crowd_l": [-3.8, 0.0, 3.2],
        "square_crowd_r": [4.2, 0.0, 3.4],
        "tunnel_mira": [3.05, 0.0, -3.5],
        "tunnel_hero": [1.6, 0.0, -1.6],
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
