#!/usr/bin/env python3
"""Handcrafted voxel sets for `the-creeper-who-learned-to-hug`.

One continuous story-specific town, built three times at different light levels:
  square-day    morning: tailor shop, bakery, behind-bakery lane + scarecrow + fence panels, wool stall
  square-night  the wolf in the west alley, the split suit, the glowing fuse, the hug in the alley
  square-dawn   the mannequin pose on the tailor porch, the careful hugs, the sign-off

Layout (all coordinates in blocks):
  plaza          x=-9..13, z=-2..10 (cobbled)
  town wall      z=-10..-9, x=-24..24, gate opening x=7..10
  bakery         x=1..6, z=-5..-2 (front +z at z=-2)
  behind-bakery  lane z=-8..-6, x=-1..10; scarecrow cell (4,-8); fence panels (1..2,-8) and (6..7,-8)
  tailor shop    x=-7..-2, z=-8..-5 (front +z face at z=-4.0); porch z=-4..-2 with striped awning
  well           x=-9..-7, z=-1..1
  west alley     x=-17..-15, z=-5..2 (dead-end wall z=-6), flanking houses x=-22..-18 and x=-14..-10
  alley lane     z=2..3, x=-17..-10 (to the plaza)
  wool stall     x=11..13, z=6..8 (east plaza)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


# --------------------------------------------------------------------------- helpers
def _mix(x: int, y: int, z: int) -> int:
    return (x * 73856093 ^ y * 19349663 ^ z * 83492791) & 0xFF


def _house(
    st: Stage,
    x0: int,
    z0: int,
    w: int,
    d: int,
    *,
    front: str = "+z",
    wall: str = "oak_planks",
    roof: str = "spruce_planks",
    trim: str = "oak_log",
    lit_windows: bool = False,
    door_off: int | None = None,
    windows: tuple[int, ...] | None = None,
    chimney: bool = True,
    steps: bool = True,
) -> dict:
    """Solid-shell gabled cottage with trim, glowing/glass windows and a door on any front face."""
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
        st.set(px, 0, pz, "stone_bricks")
        for y in range(1, 4):
            st.set(px, y, pz, trim)
    for x in range(x0 + 1, x1):
        if (x + z0) % 4 == 0:
            st.set(x, 0, z0, "mossy_cobblestone")
        if (x + z1) % 5 == 0:
            st.set(x, 0, z1, "mossy_cobblestone")

    if front in ("+z", "-z"):
        st.fill(x0 - 1, 4, z0, x1 + 1, 4, z1, roof)
        if d >= 4:
            st.fill(x0, 5, z0 + 1, x1, 5, z1 - 1, roof)
        if d >= 5:
            st.fill(x0, 6, z0 + 2, x1, 6, z1 - 2, roof)
            st.fill(x0, 6, z0 + 2, x1, 6, z0 + 2, "dark_oak_log")
    else:
        st.fill(x0, 4, z0 - 1, x1, 4, z1 + 1, roof)
        if w >= 4:
            st.fill(x0 + 1, 5, z0, x1 - 1, 5, z1, roof)
        if w >= 5:
            st.fill(x0 + 2, 6, z0, x1 - 2, 6, z1, roof)
            st.fill(x0 + 2, 6, z0, x0 + 2, 6, z1, "dark_oak_log")

    if chimney:
        for y in range(4, 8):
            st.set(x1 - 1, y, z0 + 1, "bricks")

    span = w if front in ("+z", "-z") else d
    d_off = span // 2 if door_off is None else door_off
    win_offs = windows if windows is not None else ((d_off - 2, d_off + 2) if span >= 6 else (1,))
    win_blk = "lamp_on" if lit_windows else "glass"

    def front_cell(off: int, y: int):
        if front == "+z":
            return x0 + off, y, z1
        if front == "-z":
            return x0 + off, y, z0
        if front == "+x":
            return x1, y, z0 + off
        return x0, y, z0 + off

    dx, dz = front_cell(d_off, 0)[0], front_cell(d_off, 0)[2]
    st.set(dx, 0, dz, "oak_door_lower")
    st.set(dx, 1, dz, "oak_door_upper")
    if steps:
        if front == "+z":
            st.set(dx, -1, dz + 1, "stone_bricks")
            st.set(dx, 0, dz + 1, "oak_slab_bot")
        elif front == "-z":
            st.set(dx, -1, dz - 1, "stone_bricks")
            st.set(dx, 0, dz - 1, "oak_slab_bot")
        elif front == "+x":
            st.set(dx + 1, -1, dz, "stone_bricks")
            st.set(dx + 1, 0, dz, "oak_slab_bot")
        else:
            st.set(dx - 1, -1, dz, "stone_bricks")
            st.set(dx - 1, 0, dz, "oak_slab_bot")

    for off in win_offs:
        if off <= 0 or off >= span - 1 or off == d_off:
            continue
        for y in (1, 2):
            wx, wy, wz = front_cell(off, y)
            st.set(wx, wy, wz, win_blk)
        lx, ly, lz = front_cell(off, 2)
        st.set(lx, ly + 1, lz, trim)
    return {"x0": x0, "z0": z0, "x1": x1, "z1": z1, "door": (dx, dz)}


def _tree(st: Stage, tx: int, tz: int, h: int = 6) -> None:
    for y in range(0, h):
        st.set(tx, y, tz, "oak_log")
    for ox, oz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if _mix(tx + ox, 0, tz + oz) % 3 == 0:
            st.set(tx + ox, 0, tz + oz, "oak_leaves")
    for y, rad in ((h - 2, 3), (h - 1, 3), (h, 2), (h + 1, 2), (h + 2, 1)):
        for dx in range(-rad, rad + 1):
            for dz in range(-rad, rad + 1):
                if abs(dx) == rad and abs(dz) == rad:
                    continue
                if rad == 3 and abs(dx) + abs(dz) >= 5:
                    continue
                if rad == 2 and y == h + 1 and abs(dx) + abs(dz) >= 3:
                    continue
                blk = "spruce_leaves" if _mix(tx + dx, y, tz + dz) % 5 == 0 else "oak_leaves"
                st.set(tx + dx, y, tz + dz, blk)
    for dx, dz in ((2, 0), (-2, 0), (0, 2), (0, -2)):
        st.set(tx + dx, h - 3, tz + dz, "oak_leaves")


def _lamppost(st: Stage, x: int, z: int) -> None:
    for y in range(0, 3):
        st.set(x, y, z, "oak_log")
    st.set(x, 2, z, "lantern")
    st.set(x, 3, z, "air")


def _pave(st: Stage, x0: int, x1: int, z0: int, z1: int, *, seed: int = 7, mossy: int = 5) -> None:
    """Deterministic cobble mix for a rectangle of ground cells (inclusive)."""
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            m = _mix(x, seed, z) % 23
            blk = "cobblestone"
            if m in (0, 1):
                blk = "stone_bricks"
            elif m in (2, 3):
                blk = "mossy_cobblestone"
            elif m == 4:
                blk = "andesite"
            elif m == mossy:
                blk = "gravel"
            st.set(x, -1, z, blk)


# --------------------------------------------------------------------------- landmarks
def _add_wall_and_gate(st: Stage) -> None:
    """Crenellated town wall z=-10..-9, x=-24..24; gate opening x=7..10 y=0..3."""
    for x in range(-24, 25):
        for z in (-10, -9):
            for y in range(0, 5):
                blk = "stone_bricks"
                if y == 4:
                    blk = "deepslate_bricks" if (x % 6 != 0) else "stone_bricks"
                elif _mix(x, y, z) % 17 == 0:
                    blk = "mossy_cobblestone"
                elif _mix(x, y, z) % 29 == 0:
                    blk = "cracked_stone"
                st.set(x, y, z, blk)
        if x % 2 == 0 and x not in (6, 7, 8, 9, 10, 11):
            st.set(x, 5, -10, "stone_bricks")
            st.set(x, 5, -9, "stone_bricks")
    for x in range(7, 11):
        for z in (-10, -9):
            for y in range(0, 4):
                st.pop(x, y, z)
    for px, cap in ((6, "deepslate_bricks"), (11, "deepslate_bricks")):
        for z in (-10, -9):
            for y in range(0, 6):
                st.set(px, y, z, "stone_bricks" if y < 5 else cap)
            st.set(px, 6, z, cap)
    for x in range(7, 11):
        for z in (-10, -9):
            st.set(x, 4, z, "stone_bricks")
            st.set(x, 5, z, "deepslate_bricks")
    for cx in (7, 9):
        st.set(cx, 6, -10, "stone_bricks")
        st.set(cx, 6, -9, "stone_bricks")
    st.set(8, 3, -9, "lantern_hang")
    for x, y in ((2, 3), (2, 4), (3, 3), (3, 4)):
        st.set(x, y, -9, "red_wool" if (x + y) % 2 == 0 else "yellow_wool")
    for x, y in ((14, 3), (14, 4), (15, 3), (15, 4)):
        st.set(x, y, -9, "red_wool" if (x + y) % 2 == 0 else "yellow_wool")
    st.set(5, 3, -9, "lantern")
    st.set(12, 3, -9, "lantern")


def _add_well(st: Stage) -> None:
    """3x3 stone well at x=-9..-7, z=-1..1 with water, four posts and a little roof."""
    st.fill(-9, 0, -1, -7, 0, 1, "stone_bricks")
    st.set(-8, 0, 0, "water")
    for px, pz in ((-9, -1), (-7, -1), (-9, 1), (-7, 1)):
        st.fill(px, 1, pz, px, 2, pz, "oak_log")
    st.fill(-10, 3, -2, -6, 3, 2, "spruce_planks")
    st.fill(-9, 4, -1, -7, 4, 1, "dark_oak_planks")
    st.set(-8, 2, -2, "lantern_hang")


def _add_bakery(st: Stage, lit_windows: bool) -> None:
    """Bakery x=1..6, z=-5..-2, front +z at z=-2, awning + potted flowers."""
    _house(
        st, 1, -5, 6, 4, front="+z", wall="oak_planks", roof="spruce_planks",
        trim="dark_oak_log", lit_windows=lit_windows, door_off=3, windows=(1, 4),
        chimney=True,
    )
    for i, x in enumerate(range(1, 7)):
        st.set(x, 3, -1, "red_wool" if i % 2 == 0 else "white_wool")
    st.set(1, 0, -1, "potted_poppy")
    st.set(6, 0, -1, "potted_poppy")
    st.set(5, 3, -1, "lantern_hang")


def _add_tailor_shop(st: Stage, lit_windows: bool) -> None:
    """The tailor shop: x=-7..-2, z=-8..-5 (front +z face at z=-4.0).

    White cloth walls, dark oak trim, red/white striped wool awning over a stone porch,
    display window with wool bolts inside, bolt counter, worktable and a hanging plaque.
    """
    _house(
        st, -7, -8, 6, 4, front="+z", wall="white_wool", roof="spruce_planks",
        trim="dark_oak_log", lit_windows=lit_windows, door_off=3, windows=(1, 4),
        chimney=True,
    )
    win = "lamp_on" if lit_windows else "glass"
    # Widen the left window to a two-wide display bay (x=-6..-5).
    for y in (1, 2):
        st.set(-5, y, -5, win)
    st.set(-5, 3, -5, "dark_oak_log")
    # Wool bolts stacked inside the display window (cells z=-6 behind the glass).
    for i, (wx, wy, wb) in enumerate(((-6, 0, "red_wool"), (-6, 1, "white_wool"), (-6, 2, "white_wool"),
                                      (-5, 0, "light_blue_wool"), (-5, 1, "yellow_wool"), (-5, 2, "red_wool"))):
        st.set(wx, wy, -6, wb)
    # Stone porch pad over the whole front (z=-4..-3) with a checker of smooth stone.
    for x in range(-7, -2):
        for z in (-4, -3):
            st.set(x, -1, z, "smooth_stone" if (x + z) % 2 == 0 else "stone_bricks")
    # Striped red/white wool awning: flat row at y=3 z=-4 + sloped lip at y=2 z=-3.
    for i, x in enumerate(range(-7, -2)):
        st.set(x, 3, -4, "red_wool" if i % 2 == 0 else "white_wool")
        st.set(x, 2, -3, "white_wool" if i % 2 == 0 else "red_wool")
    # Wool-bolt counter under the display window: barrels + bolt stacks on top.
    st.set(-6, 0, -4, "barrel")
    st.set(-5, 0, -4, "barrel")
    st.set(-6, 1, -4, "red_wool")
    st.set(-5, 1, -4, "white_wool")
    # Sewing worktable under the right window (crafting table + barrel).
    st.set(-3, 0, -4, "crafting_table")
    st.set(-2, 0, -4, "barrel")
    # Hanging shop plaque on the right porch corner post.
    st.set(-2, 2, -4, "white_wool")
    st.set(-2, 3, -4, "red_wool")


def _add_wool_stall(st: Stage) -> None:
    """Wool & dye stall at x=11..13, z=6..8 with a striped canopy and coloured bolts."""
    for px in (11, 13):
        for pz in (6, 8):
            st.fill(px, 0, pz, px, 2, pz, "oak_log")
    for i, x in enumerate(range(10, 15)):
        for z in (6, 7, 8):
            st.set(x, 3, z, "light_blue_wool" if i % 2 == 0 else "white_wool")
    st.set(12, 0, 7, "barrel")
    st.set(11, 0, 7, "hay_block")
    st.set(13, 0, 7, "barrel")
    st.set(11, 1, 7, "red_wool")
    st.set(12, 1, 7, "yellow_wool")
    st.set(13, 1, 7, "magenta_wool")
    st.set(12, 2, 7, "lantern_hang")


def _add_alley(st: Stage, lit_windows: bool) -> None:
    """West wolf alley: corridor x=-17..-15 (interior x -17..-14), z=-5..2, dead-end at z=-6."""
    # Dead-end wall z=-6, y=0..4, with mossy/cracked wear and a wall lantern.
    for x in range(-17, -14):
        for y in range(0, 5):
            blk = "stone_bricks"
            if _mix(x, y, -6) % 13 == 0:
                blk = "mossy_cobblestone"
            elif _mix(x, y, -6) % 23 == 0:
                blk = "cracked_stone"
            elif y == 4:
                blk = "deepslate_bricks"
            st.set(x, y, -6, blk)
    st.set(-15, 4, -6, "air")
    st.set(-17, 4, -6, "stone_bricks")
    st.set(-16, 2, -5, "lantern")
    # (The dead-end corner stays clear for the pinned kid + creeper staging.)
    # West flank house: x=-22..-18, z=-7..0, door faces the alley (+x face at x=-17.0).
    _house(st, -22, -7, 5, 8, front="+x", wall="bricks", roof="spruce_planks",
           trim="dark_oak_log", lit_windows=lit_windows, door_off=4, windows=(1, 6), steps=False)
    # East flank house: x=-14..-10, z=-7..0, door faces the alley (-x face at x=-14.0).
    _house(st, -14, -7, 5, 8, front="-x", wall="spruce_planks", roof="dark_oak_planks",
           trim="dark_oak_log", lit_windows=lit_windows, door_off=3, windows=(1, 5), steps=False)


def _add_town(st: Stage, *, lit_windows: bool) -> dict:
    st.set_ground(x0=-30, x1=30, z0=-20, z1=24, top="grass_block", path_z=None)

    # Main cobbled plaza (x=-9..13, z=-2..10).
    _pave(st, -9, 13, -2, 10, seed=5, mossy=4)
    # Gate path through the wall and up to the plaza.
    for x in range(7, 11):
        for z in range(-10, -1):
            st.set(x, -1, z, "coarse_dirt" if (x + z) % 2 == 0 else "gravel")
    # Outside lane beyond the gate.
    for x in range(6, 12):
        for z in range(-20, -10):
            m = _mix(x, 2, z) % 5
            st.set(x, -1, z, "coarse_dirt" if m <= 1 else ("gravel" if m <= 3 else "dirt_path"))
    # Behind-bakery lane (z=-8..-6, x=-1..10) + connector gap between tailor and bakery (x=-1..0).
    for x in range(-1, 11):
        for z in (-8, -7, -6):
            m = _mix(x, 4, z) % 9
            blk = "gravel" if m in (0, 1) else ("cobblestone" if m <= 5 else "andesite")
            st.set(x, -1, z, blk)
    for x in (-1, 0):
        for z in range(-8, -2):
            m = _mix(x, 6, z) % 7
            st.set(x, -1, z, "gravel" if m in (0, 1) else "cobblestone")
    # West alley floor (x=-17..-15, z=-5..2) + alley lane to the plaza (x=-17..-10, z=2..3).
    for x in range(-17, -14):
        for z in range(-5, 3):
            m = _mix(x, 8, z) % 11
            blk = "mossy_cobblestone" if m in (0, 1, 2) else ("cobblestone" if m <= 7 else "stone_bricks")
            st.set(x, -1, z, blk)
    _pave(st, -17, -10, 2, 3, seed=9, mossy=6)

    _add_wall_and_gate(st)
    _add_well(st)
    _add_bakery(st, lit_windows)
    _add_tailor_shop(st, lit_windows)
    _add_wool_stall(st)
    _add_alley(st, lit_windows)

    # Static wooden fence panels in the behind-bakery lane, north row against the wall:
    # blown panel x=1..2 (shot 03 boom cells) + intact panel x=6..7.
    for fx in (1, 2):
        for fy in (0, 1):
            st.set(fx, fy, -8, "oak_planks" if fy == 0 else "spruce_planks")
    for fx in (6, 7):
        for fy in (0, 1):
            st.set(fx, fy, -8, "oak_planks" if fy == 0 else "spruce_planks")
    # Surrounding houses (west side leaves room for the alley + its flanking houses).
    _house(st, 16, -8, 6, 5, front="+z", wall="birch_planks", roof="bricks",
           trim="oak_log", lit_windows=lit_windows, door_off=3, windows=(1, 4))
    _house(st, 17, 4, 6, 5, front="-x", wall="bricks", roof="spruce_planks",
           trim="oak_log", lit_windows=lit_windows, door_off=2, windows=(1, 3))
    _house(st, -20, 13, 6, 5, front="-z", wall="spruce_planks", roof="dark_oak_planks",
           trim="oak_log", lit_windows=lit_windows, door_off=3, windows=(1, 4))
    _house(st, 14, 13, 6, 5, front="-z", wall="birch_planks", roof="bricks",
           trim="dark_oak_log", lit_windows=lit_windows, door_off=3, windows=(1, 4))

    # Lampposts: plaza edges, alley mouth, behind-bakery lane mouth.
    for lx, lz in ((-11, 4), (14, 1), (11, 10), (-6, 10), (-14, 3), (-18, 3)):
        _lamppost(st, lx, lz)

    # Rounded trees around the outer town edges.
    for tx, tz, th in (
        (-27, -13, 6), (-6, -15, 6), (17, -15, 6),
        (-27, 4, 6), (-25, 12, 6), (-10, 20, 6),
        (2, 22, 7), (23, 12, 6), (25, -1, 6), (-25, 20, 6),
    ):
        _tree(st, tx, tz, th)

    # Flower patches + grass tufts on open grass (never overwrite paths or buildings).
    for fx, fz, blk in (
        (-11, 7, "poppy"), (-10, 8, "short_grass"), (-12, 12, "poppy"),
        (14, 7, "short_grass"), (15, 3, "dandelion"), (8, 11, "poppy"),
        (3, 11, "dandelion"), (-1, 12, "short_grass"), (12, 12, "dandelion"),
        (20, 2, "short_grass"), (-20, 2, "poppy"), (-21, 1, "short_grass"),
        (22, -2, "poppy"), (23, -3, "short_grass"), (-2, 16, "poppy"),
        (5, 17, "dandelion"), (-9, 17, "short_grass"), (-17, 11, "poppy"),
        (-12, 5, "fern"), (-15, 4, "short_grass"), (-19, 4, "dandelion"),
    ):
        if st.grid.get((fx, -1, fz)) in ("grass_block", "dirt"):
            if (fx, 0, fz) not in st.grid:
                st.set(fx, 0, fz, blk)

    return _spots()


def _spots() -> dict:
    """Shared staging coordinates for every exterior set."""
    return {
        "center": [2.0, 0.0, 4.8],
        "left": [-2.0, 0.0, 4.8],
        "right": [6.0, 0.0, 4.8],
        "far_left": [-10.5, 0.0, 5.0],
        "far_right": [12.5, 0.0, 5.0],
        "plaza": [2.0, 0.0, 4.8],
        # Tailor shop porch.
        "tailor_front": [-4.5, 0.0, -2.5],
        "tailor_kid": [-4.6, 0.0, -2.5],
        "tailor_creeper": [-3.3, 0.0, -2.35],
        "tailor_measure_kid": [-5.3, 0.0, -2.5],
        "tailor_measure_creeper": [-3.35, 0.0, -2.35],
        "tailor_sew": [-3.0, 0.0, -2.55],
        "tailor_table": [-3.05, 0.0, -3.45],
        "tailor_suit_display": [-5.5, 1.0, -3.5],
        "tailor_mannequin": [-6.55, 0.0, -2.7],
        "tailor_pose": [-5.2, 0.0, -2.55],
        "tailor_cam": [-4.2, 0.0, 1.6],
        # Bakery + behind-bakery lane.
        "door_at": [4, 0, -2],
        "door_front": [4.5, 0.0, -0.4],
        "bakery_front": [4.5, 0.0, 0.4],
        "bakery_side": [6.9, 0.0, 0.4],
        "lane_west_cam": [-0.7, 0.0, -5.85],
        "lane_kid_peek": [1.35, 0.0, -5.7],
        "lane_kid_east": [2.6, 0.0, -6.0],
        "scarecrow": [4.5, 0.0, -7.5],
        "creeper_hug_scarecrow": [4.5, 0.0, -6.8],
        "creeper_near_scarecrow": [2.9, 0.0, -6.4],
        "lane_east_cam": [8.4, 0.0, -6.2],
        # Well / plaza landmarks.
        "well": [-8.0, 0.0, 0.0],
        "well_front": [-8.0, 0.0, 2.6],
        "lamp_west": [-10.0, 0.0, 2.0],
        "lamp_east": [14.0, 0.0, 1.0],
        "stall_e": [12.0, 0.0, 7.5],
        # West alley (night).
        "alley_kid": [-16.05, 0.0, -4.1],
        "alley_kid_start": [-16.05, 0.0, -1.7],
        "alley_creeper": [-15.3, 0.0, -3.55],
        "alley_wolf": [-15.6, 0.0, -1.65],
        "alley_wolf_start": [-15.75, 0.0, 0.9],
        "alley_wolf_pin": [-15.55, 0.0, -2.45],
        "alley_mouth": [-15.5, 0.0, 2.7],
        "alley_cam": [-15.45, 0.0, 3.7],
        "alley_lane_entry": [-10.2, 0.0, 2.9],
        "alley_charge_end": [-15.5, 0.0, -0.55],
        # Gathering clear spots in the plaza.
        "feast_center": [2.0, 0.0, 4.6],
        "feast_left": [0.3, 0.0, 4.7],
        "feast_right": [3.7, 0.0, 4.7],
        "feast_back": [2.0, 0.0, 5.9],
        "feast_side_w": [-3.0, 0.0, 5.2],
        "feast_side_e": [7.0, 0.0, 5.2],
    }


# --------------------------------------------------------------------------- set builders
def _build_exterior(
    sets_dir: Path,
    set_id: str,
    *,
    sky: str,
    sky_color: str,
    fog_color: str,
    fog_near: int,
    fog_far: int,
    seed: int,
    lit_windows: bool,
) -> dict:
    st = Stage(sky=sky, sky_color=sky_color, fog_color=fog_color,
               fog_near=fog_near, fog_far=fog_far)
    spots = _add_town(st, lit_windows=lit_windows)
    vd = st.build_voxel(set_id)
    Stage.write_variant(sets_dir, set_id, vd, backdrop_seed=seed)
    return spots


def build_all() -> None:
    sets_dir = PROJ / "sets"
    day = _build_exterior(
        sets_dir, "square-day", sky="day", sky_color="#82bfff", fog_color="#b8d8ff",
        fog_near=26, fog_far=96, seed=23, lit_windows=False)
    night = _build_exterior(
        sets_dir, "square-night", sky="night", sky_color="#101522", fog_color="#1a2135",
        fog_near=18, fog_far=66, seed=41, lit_windows=True)
    dawn = _build_exterior(
        sets_dir, "square-dawn", sky="sunset", sky_color="#ffc58a", fog_color="#f3dcc4",
        fog_near=24, fog_far=94, seed=23, lit_windows=False)

    spots = {"square-day": day, "square-night": night, "square-dawn": dawn}
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")

    shot_sets: dict[str, str] = {}
    for i in range(1, 27):
        sid = f"{i:02d}"
        if i <= 11:
            shot_sets[sid] = "square-day"
        elif i <= 23:
            shot_sets[sid] = "square-night"
        else:
            shot_sets[sid] = "square-dawn"

    Stage.write_anchors(sets_dir, "square-day", [f"{i:02d}" for i in range(1, 27)],
                        day, shot_sets)


if __name__ == "__main__":
    build_all()
