#!/usr/bin/env python3
"""Handcrafted voxel sets for `in-this-town-the-moon-fell-in-the-well`.

Six distinct sets (42 shots):
  moon-dusk          01-13  the round town square at suppertime; the moon sits in the great well
  moon-square-night  14-23, 33, 36-39  the same square at night: townsfolk, golem, buckets, tower
  moon-well          22, 24-32  the drained stone well shaft: mud, ladder, old lantern on the mossy plinth
  moon-tower         34-35  the clock-tower stair and top platform with the hanging lantern beam
  moon-dusk-lit      40-42  the same square at dusk with every window and street lamp glowing
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _mix(x: int, y: int, z: int) -> int:
    return (x * 73856093 ^ y * 19349663 ^ z * 83492791) & 0xFF


# --------------------------------------------------------------------------- town
def _cottage(st: Stage, x0: int, z0: int, w: int, d: int, *, front: str = "+z",
             wall: str = "oak_planks", roof: str = "spruce_planks", trim: str = "oak_log",
             lit: bool = False, chimney: bool = False) -> None:
    x1, z1 = x0 + w - 1, z0 + d - 1
    for y in range(0, 4):
        blk = "stone_bricks" if y == 0 else wall
        for x in range(x0, x1 + 1):
            st.set(x, y, z0, blk)
            st.set(x, y, z1, blk)
        for z in range(z0, z1 + 1):
            st.set(x0, y, z, blk)
            st.set(x1, y, z, blk)
    for px, pz in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
        for y in range(1, 4):
            st.set(px, y, pz, trim)
    if front in ("+z", "-z"):
        st.fill(x0 - 1, 4, z0, x1 + 1, 4, z1, roof)
        if d >= 4:
            st.fill(x0, 5, z0 + 1, x1, 5, z1 - 1, roof)
    else:
        st.fill(x0, 4, z0 - 1, x1, 4, z1 + 1, roof)
        if w >= 4:
            st.fill(x0 + 1, 5, z0, x1 - 1, 5, z1, roof)
    span = w if front in ("+z", "-z") else d
    d_off = span // 2
    win = (d_off - 2, d_off + 2) if span >= 6 else (1,)
    wb = "lamp_on" if lit else "glass"

    def cell(off: int, y: int):
        return {"+z": (x0 + off, y, z1), "-z": (x0 + off, y, z0),
                "+x": (x1, y, z0 + off), "-x": (x0, y, z0 + off)}[front]

    dx, _, dz = cell(d_off, 0)
    st.set(dx, 0, dz, "oak_door_lower")
    st.set(dx, 1, dz, "oak_door_upper")
    for off in win:
        if off <= 0 or off >= span - 1 or off == d_off:
            continue
        for y in (1, 2):
            wx, wy, wz = cell(off, y)
            st.set(wx, wy, wz, wb)
    if chimney:
        cx, cz = x1 - 1, z0 + 1
        for y in range(4, 8):
            st.set(cx, y, cz, "bricks")
        st.set(cx, 8, cz, "stone_bricks")


def _pine(st: Stage, tx: int, tz: int, h: int = 7) -> None:
    for y in range(0, h - 2):
        st.set(tx, y, tz, "spruce_log")
    for yy, rad in ((h - 3, 3), (h - 2, 2), (h - 1, 2), (h, 1), (h + 1, 1)):
        for dx in range(-rad, rad + 1):
            for dz in range(-rad, rad + 1):
                if abs(dx) + abs(dz) <= rad + 1:
                    st.set(tx + dx, yy, tz + dz, "spruce_leaves")


def _bush(st: Stage, x: int, z: int, r: int = 1) -> None:
    for dx in range(-r, r + 1):
        for dz in range(-r, r + 1):
            if abs(dx) + abs(dz) <= r + 1 and (dx * 3 + dz * 5) % 3 != 0:
                st.set(x + dx, 0, z + dz, "oak_leaves")
                if (dx + dz) % 2 == 0:
                    st.set(x + dx, 1, z + dz, "oak_leaves")


def _bench(st: Stage, x: int, z: int, facing: str = "n", length: int = 3) -> None:
    for i in range(length):
        if facing == "n":
            st.set(x + i, 0, z, "oak_stairs_n")
        elif facing == "s":
            st.set(x + i, 0, z, "oak_stairs_s")
        elif facing == "e":
            st.set(x, 0, z + i, "oak_stairs_e")
        else:
            st.set(x, 0, z + i, "oak_stairs_w")


def _stall(st: Stage, px: int, pz: int, awning: str = "light_blue_wool",
           goods: tuple[str, ...] = ("cake",), lit: bool = False) -> None:
    for y in range(0, 3):
        st.set(px, y, pz, "oak_log")
        st.set(px + 2, y, pz, "oak_log")
    st.fill(px - 1, 3, pz, px + 3, 3, pz, awning)
    st.fill(px - 1, 4, pz, px + 3, 4, pz, awning)
    st.set(px + 1, 0, pz, "barrel")
    for i, g in enumerate(goods):
        st.set(px + 1 + (i // 2), 1 + (i % 2), pz, g)
    st.set(px + 2, 2, pz, "lantern_hang")
    if lit:
        st.set(px - 1, 2, pz, "lantern")


def _great_well(st: Stage) -> None:
    """Big round well x=-2..2, z=0..4, water centre, posts and a little roof."""
    for x in range(-2, 3):
        for z in range(0, 5):
            edge = x in (-2, 2) or z in (0, 4)
            if edge:
                st.set(x, 0, z, "stone_bricks")
                st.set(x, 1, z, "stone_bricks" if (x + z) % 2 else "mossy_cobblestone")
            else:
                st.set(x, 0, z, "water")
    for px, pz in ((-2, 0), (2, 0), (-2, 4), (2, 4)):
        st.fill(px, 1, pz, px, 3, pz, "oak_log")
    # Roof: the same two planked courses as before, but with a real open shaft in the middle
    # (x -1..1, z 1..3) so a lens can look straight down and actually see the water and the
    # moon. The lower course keeps its full footprint; the upper course is only a rim, so
    # nothing sticks out over the square and cuts the clock tower's sightline.
    for x in range(-3, 4):
        for z in range(-1, 6):
            if -1 <= x <= 1 and 1 <= z <= 3:
                continue  # the shaft: nothing overhead above the water
            st.set(x, 4, z, "spruce_planks")
    for x in range(-2, 3):
        for z in range(0, 5):
            if -1 <= x <= 1 and 1 <= z <= 3:
                continue  # keep the shaft open straight through the roof
            st.set(x, 5, z, "dark_oak_planks")
    st.set(0, 3, 5, "lantern_hang")
    st.set(-2, 2, 2, "stone_slab_bot")
    st.set(2, 2, 2, "stone_slab_bot")
    # stone drinking trough + mossy apron around the rim
    st.set(-4, 0, 2, "mossy_cobblestone")
    st.set(-4, 0, 3, "mossy_cobblestone")
    st.set(4, 0, 2, "cobblestone")


def _decorate_clock_tower(st: Stage, x0: int = -12, z0: int = -9, h: int = 14, lit: bool = False) -> None:
    info = st.add_clock_tower(x0, z0, h=h)
    # tall glass windows + buttress courses on the tower faces
    for wy in (3, 4):
        for wx in (x0 + 1, x0 + 3):
            st.set(wx, wy, z0 + 3, "lamp_on" if lit else "glass")
        st.set(x0, wy, z0 + 2, "lamp_on" if lit else "glass")
        st.set(x0 + 4, wy, z0 + 2, "lamp_on" if lit else "glass")
    for y in range(0, 6):
        st.set(x0 - 1, y, z0 + 3, "stone_bricks")
        st.set(x0 + 5, y, z0 + 3, "stone_bricks")
    # gilded band under the belfry + overhanging cap
    st.fill(x0, h - 3, z0, x0 + 4, h - 3, z0 + 3, "gilded_blackstone")
    st.fill(x0 - 1, h, z0 - 1, x0 + 5, h, z0 + 4, "dark_oak_planks")
    st.fill(x0, h + 1, z0, x0 + 4, h + 1, z0 + 3, "deepslate_bricks")
    _ = info


def _terrace(st: Stage, lit: bool = False) -> None:
    st.fill(12, 0, -6, 22, 0, 2, "stone_bricks")
    st.fill(12, 1, -6, 22, 1, 2, "grass_block")
    st.fill(12, 0, 2, 22, 1, 2, "stone_bricks")
    for z in (2, 3, 4):
        st.set(12, 0, z, "stone_slab_bot" if z != 4 else "stone")
    _cottage(st, 14, -4, 6, 5, front="+z", wall="birch_planks", roof="bricks", lit=lit, chimney=True)
    _cottage(st, 18, 5, 5, 4, front="-x", wall="spruce_planks", roof="dark_oak_planks", lit=lit)


def _spots_town() -> dict:
    return {
        "well": [0.0, 0.0, 2.0],
        "well_water": [0.0, 0.0, 2.0],
        "well_front": [0.6, 0.0, 5.8],
        "well_east": [3.6, 0.0, 2.4],
        "well_west": [-3.6, 0.0, 2.4],
        "well_southeast": [1.8, 0.0, 6.0],
        "well_southwest": [-1.8, 0.0, 6.0],
        "plaza": [4.2, 0.0, 6.4],
        "plaza_left": [-4.4, 0.0, 7.2],
        "plaza_far": [6.6, 0.0, 10.4],
        "plaza_west": [-7.2, 0.0, 8.6],
        "plaza_east": [9.4, 0.0, 6.8],
        "plaza_north": [3.8, 0.0, -1.2],
        "tower_front": [-9.6, 0.0, 0.4],
        "tower_lane": [-10.4, 0.0, 3.2],
        "mayor_at": [5.6, 0.0, 9.0],
        "mara_at": [3.2, 0.0, 6.8],
        "golem_at": [7.4, 0.0, 4.6],
        "bucket_spot": [2.2, 0.0, 7.2],
        "net_spot": [4.2, 0.0, 3.4],
        "ladder_spot": [3.6, 0.0, 7.6],
        "lane_west": [-7.6, 0.0, 4.0],
        "stall_corner": [5.2, 0.0, 5.2],
    }


def _add_town(st: Stage, *, lit: bool) -> dict:
    st.set_ground(x0=-30, x1=30, z0=-20, z1=24, top="grass_block", path_z=None)

    # round cobbled plaza centred on the well
    for x in range(-15, 16):
        for z in range(-11, 16):
            if math.hypot(x / 14.0, (z - 2) / 12.0) > 1.0:
                continue
            m = _mix(x, 3, z) % 23
            blk = "cobblestone"
            if m in (0, 1):
                blk = "stone_bricks"
            elif m in (2, 3, 4):
                blk = "mossy_cobblestone"
            elif m == 5:
                blk = "andesite"
            elif m == 6:
                blk = "dirt_path"
            st.set(x, -1, z, blk)
    # inner ring of pale stone around the well
    for ang in range(0, 360, 10):
        rx = round(4.4 * math.cos(math.radians(ang)))
        rz = round(2.0 + 4.4 * math.sin(math.radians(ang)))
        if (rx, rz) not in ((-2, 0), (2, 0), (-2, 4), (2, 4)):
            st.set(rx, -1, rz, "smooth_stone")
    # lane up to the clock tower
    for z in range(-5, 4):
        for x in range(-12, -7):
            st.set(x, -1, z, "stone_bricks" if (x + z) % 3 else "mossy_cobblestone")

    _great_well(st)
    _terrace(st, lit=lit)
    _decorate_clock_tower(st, -12, -9, h=14, lit=lit)

    _cottage(st, -24, -8, 7, 5, front="+z", wall="spruce_planks", roof="dark_oak_planks", lit=lit, chimney=True)
    _cottage(st, -18, 12, 7, 5, front="-z", wall="bricks", roof="spruce_planks", lit=lit, chimney=True)
    _cottage(st, -6, 15, 7, 5, front="-z", wall="birch_planks", roof="bricks", lit=lit)
    _cottage(st, 8, 13, 7, 5, front="-z", wall="oak_planks", roof="spruce_planks", lit=lit, chimney=True)
    _cottage(st, -26, 4, 6, 5, front="+x", wall="bricks", roof="dark_oak_planks", lit=lit)
    _cottage(st, 4, -12, 7, 5, front="+z", wall="spruce_planks", roof="bricks", lit=lit, chimney=True)

    # market stalls on the plaza ring
    _stall(st, -9, 6, awning="light_blue_wool", goods=("cake", "wheat", "poppy"), lit=lit)
    _stall(st, 8, -2, awning="orange_wool", goods=("cake", "wheat", "dandelion"), lit=lit)
    _stall(st, -14, 8, awning="lime_wool", goods=("cake", "poppy"), lit=lit)

    # street lamps + benches + flower planters
    for lx, lz in ((-10, 4), (10, 6), (-2, 12), (10, -4), (-15, 0), (15, 2)):
        st.fill(lx, 0, lz, lx, 1, lz, "oak_log")
        st.set(lx, 2, lz, "lantern")
    _bench(st, -6, 9, "n", 1)
    _bench(st, 4, 10, "n", 1)
    _bench(st, 12, 4, "w", 1)
    for bx, bz in ((-7, 3), (7, 8), (-4, 12), (11, -1)):
        st.set(bx, 0, bz, "mossy_cobblestone")
        st.set(bx, 1, bz, "poppy" if (bx + bz) % 2 == 0 else "dandelion")

    for tx, tz, th in ((-22, -2, 8), (-16, 6, 7), (16, 12, 8), (-10, 18, 8),
                       (18, -10, 7), (0, -16, 8), (24, 2, 8), (-25, 14, 7)):
        _pine(st, tx, tz, th)
    for bx, bz, r in ((-13, 5, 1), (13, 9, 1), (-6, -4, 1), (14, -6, 1), (-17, 17, 2), (17, 16, 1)):
        _bush(st, bx, bz, r)

    for fx, fz, blk in ((-6, 4, "poppy"), (-5, 4, "dandelion"), (5, 6, "short_grass"),
                        (-4, 10, "poppy"), (6, 10, "short_grass"), (-9, -2, "dandelion"),
                        (12, 8, "poppy"), (-2, -3, "short_grass"), (-7, 10, "poppy"),
                        (7, 12, "dandelion"), (13, 0, "poppy"), (-11, 11, "short_grass"),
                        (2, 12, "poppy"), (-13, 2, "short_grass")):
        if st.grid.get((fx, -1, fz)) in ("grass_block", "dirt") and (fx, 0, fz) not in st.grid:
            st.set(fx, 0, fz, blk)

    # hay bales & barrels by the stalls
    for hx, hz in ((-11, 7), (-11, 8), (10, -1), (12, 1)):
        if (hx, 0, hz) not in st.grid:
            st.set(hx, 0, hz, "hay_block")
    return _spots_town()


def _build_town(sets_dir: Path, set_id: str, *, sky: str, sky_color: str, fog_color: str,
                fog_near: int, fog_far: int, seed: int, lit: bool) -> dict:
    st = Stage(sky=sky, sky_color=sky_color, fog_color=fog_color, fog_near=fog_near, fog_far=fog_far)
    spots = _add_town(st, lit=lit)
    Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
    return spots


# --------------------------------------------------------------------------- well shaft
def _build_well_shaft(sets_dir: Path) -> dict:
    """Inside the drained well: a 9x9 stone shaft ringed by a 2-thick mossy wall (rim top y=4)."""
    st = Stage(sky="night", fog_near=8, fog_far=38, sky_color="#0a1120", fog_color="#101828")
    st.set_ground(x0=-10, x1=10, z0=-10, z1=10, top="stone", path_z=None)
    # interior bottom floor (x,z in -4..4)
    for x in range(-4, 5):
        for z in range(-4, 5):
            m = _mix(x, 7, z) % 14
            blk = "mossy_cobblestone" if m < 3 else ("gravel" if m == 3 else ("mud" if m == 4 else ("cracked_stone" if m == 5 else "cobblestone")))
            st.set(x, -1, z, blk)
    # shallow puddle in the north-west corner + two wet cells near the plinth
    for px, pz in ((-3, 1), (-3, 2), (-2, 1), (2, -2)):
        st.set(px, -1, pz, "water")
    # 2-thick shaft wall ring (cells with Chebyshev radius 5..6), y=0..3 -> rim top at y=4
    for x in range(-7, 8):
        for z in range(-7, 8):
            if max(abs(x), abs(z)) not in (5, 6):
                continue
            for y in range(0, 4):
                m = _mix(x, y * 3 + 1, z) % 17
                if m < 4:
                    blk = "mossy_cobblestone"
                elif m < 6:
                    blk = "moss_block"
                elif m < 8:
                    blk = "cracked_stone"
                elif m < 10:
                    blk = "andesite"
                else:
                    blk = "stone_bricks"
                st.set(x, y, z, blk)
    # mossy lip patches on the rim (leave the actor spots at x=-2..2, z=5 clean)
    for x, z in ((-5, 5), (5, 5), (-5, -5), (5, -5), (0, -5), (-4, 6), (4, 6)):
        st.set(x, 3, z, "moss_block")
    # warm lantern niches set into the east/west walls
    for wx, wz in ((5, -3), (-5, -3), (5, 3), (-5, 3)):
        st.set(wx, 2, wz, "lantern")
    # old stone plinth where the lantern rested (cell (0,0,2) -> top y=1)
    st.set(0, 0, 2, "mossy_cobblestone")
    st.set(-1, 0, 2, "stone_bricks")
    # forgotten bits at the bottom
    st.set(3, 0, -3, "barrel")
    st.set(-3, 0, -3, "oak_planks")
    st.set(-3, 1, -3, "oak_slab_bot")
    st.set(2, 0, -4, "cobblestone")
    st.set(-4, 0, 0, "moss_block")
    Stage.write_variant(sets_dir, "moon-well", st.build_voxel("moon-well"), backdrop_seed=71)
    return {
        "hero_rim": [0.5, 4.0, 5.5],
        "mara_rim": [1.9, 4.0, 5.5],
        "mayor_rim": [-1.5, 4.0, 5.5],
        "ladder_x": -1.5,
        "mayor_floor": [-1.5, 0.0, 3.0],
        "mayor_stand": [-0.9, 0.0, 1.9],
        "lantern_rest": [0.5, 1.05, 2.5],
        "lantern_high": [-1.4, 2.55, 2.7],
        "bottom_center": [0.5, 0.0, 1.6],
        "well_center": [0.5, 0.0, 0.0],
    }


# --------------------------------------------------------------------------- clock tower top
def _build_tower_top(sets_dir: Path) -> dict:
    """The top of the clock tower: 4-step stair, 11x9 platform, hanging beam, belfry wall & clock."""
    st = Stage(sky="night", fog_near=16, fog_far=64, sky_color="#0a1120", fog_color="#141d32")
    st.set_ground(x0=-12, x1=12, z0=-12, z1=12, top="stone", path_z=None)
    # tower base bulk: x -5..5, z -7..1, y 0..3 -> top surface y=4
    for x in range(-5, 6):
        for z in range(-7, 2):
            for y in range(0, 4):
                m = _mix(x, y, z) % 19
                blk = "deepslate_bricks" if m < 10 else ("stone_bricks" if m < 16 else "cracked_stone")
                st.set(x, y, z, blk)
    # small stair flight up the south face: z=4 -> y=1, z=3 -> y=2, z=2 -> y=3, platform y=4 at z=1
    st.fill(-2, 0, 4, 2, 0, 4, "stone_bricks")
    st.fill(-2, 0, 3, 2, 1, 3, "deepslate_bricks")
    st.fill(-2, 0, 2, 2, 2, 2, "stone_bricks")
    # stepped stone balustrade on both sides of the stairs
    for z in range(2, 6):
        top = {5: 0, 4: 1, 3: 2, 2: 3}[z]
        for x in (-3, 3):
            for y in range(0, top + 1):
                st.set(x, y, z, "stone_bricks" if (x + y + z) % 3 else "mossy_cobblestone")
    # back belfry wall at z=-8, y=4..12 (front face z=-7)
    for x in range(-5, 6):
        for y in range(4, 13):
            m = _mix(x, y, -8) % 15
            st.set(x, y, -8, "deepslate_bricks" if m < 8 else ("stone_bricks" if m < 13 else "cracked_stone"))
    # side parapets on the back half of the platform
    for z in range(-7, -3):
        for x in (-5, 5):
            st.set(x, 4, z, "stone_bricks")
            st.set(x, 5, z, "stone_bricks" if (z % 2) else "mossy_cobblestone")
    # battlement crown on the wall
    for x in range(-5, 6):
        st.set(x, 13, -8, "stone_bricks" if x % 2 else "cracked_stone")
    st.set(-5, 9, -8, "gilded_blackstone")
    st.set(5, 9, -8, "gilded_blackstone")
    st.set(0, 12, -8, "gilded_blackstone")
    # wooden hanging beam frame: posts at x=-2 and x=2 on z=-2, beam at y=7 across x=-2..2
    for px in (-2, 2):
        for y in range(4, 7):
            st.set(px, y, -2, "spruce_log")
    st.fill(-2, 7, -2, 2, 7, -2, "dark_oak_planks")
    st.set(-2, 7, -1, "oak_slab_bot")
    st.set(2, 7, -1, "oak_slab_bot")
    # wooden crate on cell (0,4,-1) -> top y=5 for the hero to stand on
    st.set(0, 4, -1, "oak_planks")
    st.set(1, 4, -1, "oak_planks")
    # little bell housing behind the beam
    st.set(-4, 4, -6, "barrel")
    st.set(-4, 5, -6, "lantern")
    st.set(4, 4, -6, "mossy_cobblestone")
    Stage.write_variant(sets_dir, "moon-tower", st.build_voxel("moon-tower"), backdrop_seed=73)
    return {
        "stair_base": [0.5, 0.0, 5.6],
        "stair_1": [0.5, 1.0, 4.5],
        "stair_2": [0.5, 2.0, 3.5],
        "stair_3": [0.5, 3.0, 2.5],
        "top": [0.5, 4.0, 1.5],
        "platform": [2.2, 4.0, 0.6],
        "crate_stand": [0.5, 5.0, -0.5],
        "hook": [0.5, 6.05, -1.55],
        "hook_hand": [0.5, 6.55, -1.55],
        "clock": [0.5, 9.2, -6.92],
        "mayor_watch": [-2.4, 4.0, 0.4],
    }


def _build(sets_dir: Path, set_id: str, **kw) -> dict:
    return _build_town(sets_dir, set_id, **kw)


def build_all() -> None:
    sets_dir = PROJ / "sets"
    for pat in ("moon-*.json",):
        for old in sets_dir.glob(pat):
            old.unlink()
    dusk = _build(sets_dir, "moon-dusk", sky="sunset", sky_color="#ffb07a", fog_color="#f0c8a0",
                  fog_near=24, fog_far=92, seed=61, lit=False)
    night = _build(sets_dir, "moon-square-night", sky="night", sky_color="#0e1526", fog_color="#18203a",
                   fog_near=17, fog_far=64, seed=67, lit=True)
    litdusk = _build(sets_dir, "moon-dusk-lit", sky="sunset", sky_color="#ffa869", fog_color="#eebd92",
                     fog_near=24, fog_far=92, seed=61, lit=True)
    well = _build_well_shaft(sets_dir)
    tower = _build_tower_top(sets_dir)
    spots = {
        "moon-dusk": dusk,
        "moon-square-night": night,
        "moon-dusk-lit": litdusk,
        "moon-well": well,
        "moon-tower": tower,
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    shot_sets = {}
    for i in range(1, 43):
        sid = f"{i:02d}"
        if i <= 13:
            shot_sets[sid] = "moon-dusk"
        elif i == 22 or 24 <= i <= 32:
            shot_sets[sid] = "moon-well"
        elif 34 <= i <= 35:
            shot_sets[sid] = "moon-tower"
        elif i >= 40:
            shot_sets[sid] = "moon-dusk-lit"
        else:
            shot_sets[sid] = "moon-square-night"
    Stage.write_anchors(sets_dir, "moon-dusk", [f"{i:02d}" for i in range(1, 43)], dusk,
                        shot_sets=shot_sets)


if __name__ == "__main__":
    build_all()
