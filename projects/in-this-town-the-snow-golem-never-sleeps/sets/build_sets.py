#!/usr/bin/env python3
"""Handcrafted voxel sets for `in-this-town-the-snow-golem-never-sleeps`.

One snowy-foothill town, built three times at different light levels:
  square-day    hot summer morning at the foot of the icy mountain
  square-night  the dry well, the golem melting, the freezer watch
  square-dawn   the pumpkin wakes, the town gathers, the ice-house payoff

Layout (deliberately NOT the flat square of the other shorts):
  the lane        a cobbled crescent running west-east across z=2..7
  north terrace   a raised stone shelf (y=0..1) z=-10..-4 with cottages on top
  the well        x=-9..-7, z=-1..1 (deep stone well with an ice-cold roof)
  ice house       x=-11..-9, z=2..4 (ice walls, open south door, freezer outside)
  clock tower     x=-6..-2, z=-9..-5 (the town landmark instead of a belfry)
  frozen pond     x=3..8, z=8..11 (ice sheet with a stone rim)
  cottages        west, east and south edges; spruce pines fill the horizon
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


def _cottage(st: Stage, x0: int, z0: int, w: int, d: int, *, front: str = "+z",
             wall: str = "oak_planks", roof: str = "spruce_planks", trim: str = "oak_log",
             lit: bool = False, door_off: int | None = None, windows: tuple[int, ...] | None = None,
             base_y: int = 0) -> None:
    """Solid-shell gabled cottage with trim, windows and a door on the requested face."""
    x1, z1 = x0 + w - 1, z0 + d - 1
    for y in range(base_y, base_y + 4):
        blk = "stone_bricks" if y == base_y else wall
        for x in range(x0, x1 + 1):
            st.set(x, y, z0, blk)
            st.set(x, y, z1, blk)
        for z in range(z0, z1 + 1):
            st.set(x0, y, z, blk)
            st.set(x1, y, z, blk)
    for px, pz in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
        for y in range(base_y + 1, base_y + 4):
            st.set(px, y, pz, trim)
    # gabled roof
    if front in ("+z", "-z"):
        st.fill(x0 - 1, base_y + 4, z0, x1 + 1, base_y + 4, z1, roof)
        if d >= 4:
            st.fill(x0, base_y + 5, z0 + 1, x1, base_y + 5, z1 - 1, roof)
        if d >= 5:
            st.fill(x0, base_y + 6, z0 + 2, x1, base_y + 6, z1 - 2, roof)
    else:
        st.fill(x0, base_y + 4, z0 - 1, x1, base_y + 4, z1 + 1, roof)
        if w >= 4:
            st.fill(x0 + 1, base_y + 5, z0, x1 - 1, base_y + 5, z1, roof)
        if w >= 5:
            st.fill(x0 + 2, base_y + 6, z0, x1 - 2, base_y + 6, z1, roof)
    for y in range(base_y + 4, base_y + 8):
        st.set(x1 - 1, y, z0 + 1, "bricks")
    span = w if front in ("+z", "-z") else d
    d_off = span // 2 if door_off is None else door_off
    win = windows if windows is not None else ((d_off - 2, d_off + 2) if span >= 6 else (1,))
    wb = "lamp_on" if lit else "glass"

    def cell(off: int, y: int):
        if front == "+z":
            return x0 + off, y, z1
        if front == "-z":
            return x0 + off, y, z0
        if front == "+x":
            return x1, y, z0 + off
        return x0, y, z0 + off

    dx, _, dz = cell(d_off, base_y)
    st.set(dx, base_y, dz, "oak_door_lower")
    st.set(dx, base_y + 1, dz, "oak_door_upper")
    for off in win:
        if off <= 0 or off >= span - 1 or off == d_off:
            continue
        for y in (base_y + 1, base_y + 2):
            wx, wy, wz = cell(off, y)
            st.set(wx, wy, wz, wb)
        lx, ly, lz = cell(off, base_y + 2)
        st.set(lx, ly + 1, lz, trim)


def _pine(st: Stage, tx: int, tz: int, h: int = 8) -> None:
    """Tall spruce pine with a layered skirt - the mountain silhouette."""
    for y in range(0, h - 2):
        st.set(tx, y, tz, "spruce_log")
    for i, (yy, rad) in enumerate(((h - 4, 3), (h - 3, 3), (h - 2, 2), (h - 1, 2), (h, 1), (h + 1, 1))):
        for dx in range(-rad, rad + 1):
            for dz in range(-rad, rad + 1):
                if abs(dx) + abs(dz) > rad + 1:
                    continue
                st.set(tx + dx, yy, tz + dz, "spruce_leaves")
    st.set(tx, h + 2, tz, "spruce_leaves")


def _well(st: Stage) -> None:
    """Deep stone well x=-9..-7 z=-1..1 with a frozen roof and a hanging lantern."""
    st.fill(-9, 0, -1, -7, 0, 1, "stone_bricks")
    st.set(-8, 0, 0, "water")
    for px, pz in ((-9, -1), (-7, -1), (-9, 1), (-7, 1)):
        st.fill(px, 1, pz, px, 2, pz, "oak_log")
    st.fill(-10, 3, -2, -6, 3, 2, "spruce_planks")
    st.fill(-9, 4, -1, -7, 4, 1, "ice")
    st.set(-8, 2, -2, "lantern_hang")
    # worn stone lip + a little snow
    st.set(-9, 1, 0, "stone_slab_bot")
    st.set(-7, 1, 0, "stone_slab_bot")
    st.set(-8, 1, 1, "white_carpet")


def _ice_house(st: Stage) -> None:
    """Ice hut x=-11..-9, z=2..4: ice walls, open south door, lantern over the freezer."""
    for x in range(-11, -8):
        for z in range(2, 5):
            for y in range(0, 3):
                edge = x in (-11, -9) or z == 2
                if edge:
                    st.set(x, y, z, "ice")
    st.fill(-11, 3, 2, -9, 3, 4, "ice")
    st.set(-10, 0, 4, "air")
    st.set(-10, 1, 4, "air")
    st.set(-10, 2, 4, "ice")
    st.set(-11, 2, 4, "lantern_hang")
    st.set(-9, 0, 4, "barrel")
    st.set(-11, 0, 1, "white_carpet")
    st.set(-9, 0, 1, "white_carpet")


def _pond(st: Stage) -> None:
    st.fill(3, -1, 8, 8, -1, 11, "ice")
    for x in range(2, 10):
        st.set(x, -1, 7, "stone_bricks")
        st.set(x, -1, 12, "stone_bricks")
    for z in range(7, 13):
        st.set(2, -1, z, "stone_bricks")
        st.set(9, -1, z, "stone_bricks")
    st.set(5, 0, 10, "lily_pad") if False else None
    st.set(6, 0, 9, "white_carpet")
    st.set(4, 0, 11, "white_carpet")


def _add_town(st: Stage, *, lit_windows: bool) -> dict:
    st.set_ground(x0=-30, x1=30, z0=-20, z1=24, top="grass_block", path_z=None)

    # cobbled crescent plaza + lane
    for x in range(-12, 11):
        for z in range(-2, 13):
            if (x + z) % 17 == 0:
                continue
            m = _mix(x, 3, z) % 19
            blk = "cobblestone"
            if m in (0, 1):
                blk = "stone_bricks"
            elif m in (2, 3):
                blk = "mossy_cobblestone"
            elif m == 4:
                blk = "andesite"
            st.set(x, -1, z, blk)
    for x in range(-30, 31):
        for z in (3, 4):
            if _mix(x, 1, z) % 5:
                st.set(x, -1, z, "dirt_path")

    # north terrace shelf
    st.fill(-16, 0, -10, 4, 0, -4, "stone_bricks")
    st.fill(-16, 1, -10, 4, 1, -4, "grass_block")
    st.fill(-16, 0, -4, 4, 1, -4, "stone_bricks")
    for x in range(-16, 5, 3):
        st.set(x, 2, -4, "stone_bricks")

    _well(st)
    _ice_house(st)
    _pond(st)

    # clock tower landmark on the terrace edge
    st.add_clock_tower(-7, -8, h=12)

    # cottages: terrace row + west/east/south edges
    _cottage(st, -15, -9, 6, 5, front="+z", wall="oak_planks", roof="spruce_planks", lit=lit_windows, base_y=1)
    _cottage(st, 0, -9, 6, 5, front="+z", wall="bricks", roof="dark_oak_planks", lit=lit_windows, base_y=1)
    _cottage(st, -21, 1, 6, 5, front="+x", wall="birch_planks", roof="bricks", lit=lit_windows)
    _cottage(st, -27, -8, 6, 5, front="+z", wall="spruce_planks", roof="dark_oak_planks", lit=lit_windows)
    _cottage(st, 13, -6, 6, 5, front="+z", wall="bricks", roof="spruce_planks", lit=lit_windows)
    _cottage(st, 14, 4, 6, 5, front="-x", wall="oak_planks", roof="spruce_planks", lit=lit_windows)
    _cottage(st, -18, 14, 7, 5, front="-z", wall="spruce_planks", roof="dark_oak_planks", lit=lit_windows)
    _cottage(st, 6, 15, 7, 5, front="-z", wall="birch_planks", roof="bricks", lit=lit_windows)

    # market bits on the lane
    for px, pz in ((-12, 9), (9, 5)):
        st.fill(px, 0, pz, px, 2, pz, "oak_log")
        st.fill(px + 2, 0, pz, px + 2, 2, pz, "oak_log")
        st.fill(px - 1, 3, pz, px + 3, 3, pz, "red_wool" if (px + pz) % 2 else "white_wool")
        st.set(px + 1, 0, pz, "barrel")
        st.set(px + 1, 1, pz, "hay_block")
        st.set(px + 2, 2, pz, "lantern_hang")

    # lampposts
    for lx, lz in ((-12, 3), (6, 3), (-4, 10), (10, 10)):
        st.fill(lx, 0, lz, lx, 1, lz, "oak_log")
        st.set(lx, 2, lz, "lantern")

    # pines + flower/snow patches
    for tx, tz, th in ((-24, -4, 8), (-20, 6, 7), (12, 12, 8), (22, -2, 9),
                       (-26, 14, 8), (18, 16, 7), (0, 20, 8), (-14, 18, 7), (24, 8, 8)):
        _pine(st, tx, tz, th)
    for fx, fz, blk in ((-13, 0, "poppy"), (-13, 5, "dandelion"), (-10, 8, "short_grass"),
                        (7, 1, "poppy"), (11, 1, "short_grass"), (-2, 12, "dandelion"),
                        (11, 8, "poppy"), (-20, -1, "short_grass"), (12, 0, "dandelion"),
                        (-12, 12, "poppy"), (2, 13, "short_grass"), (-24, 8, "dandelion")):
        if st.grid.get((fx, -1, fz)) in ("grass_block", "dirt") and (fx, 0, fz) not in st.grid:
            st.set(fx, 0, fz, blk)
    for sx, sz in ((-6, 6), (-5, 6), (5, 6), (-12, 4), (8, 12)):
        if st.grid.get((sx, -1, sz)) in ("grass_block", "dirt") and (sx, 0, sz) not in st.grid:
            st.set(sx, 0, sz, "white_carpet")

    return _spots()


def _spots() -> dict:
    return {
        "center": [0.0, 0.0, 5.0],
        "left": [-4.0, 0.0, 5.0],
        "right": [4.0, 0.0, 5.0],
        "far_left": [-12.0, 0.0, 5.0],
        "far_right": [12.0, 0.0, 5.0],
        "plaza": [0.0, 0.0, 5.0],
        "well": [-8.0, 0.0, 0.0],
        "well_front": [-8.0, 0.0, 2.6],
        "well_east": [-6.4, 0.0, 1.2],
        "ice_house": [-10.0, 0.0, 5.0],
        "ice_front": [-10.0, 0.0, 6.6],
        "freezer": [-10.0, 0.0, 4.4],
        "lane_mid": [0.0, 0.0, 4.4],
        "cart_lane": [-6.0, 0.0, 6.0],
        "clock_front": [-4.0, 0.0, -1.5],
        "terrace_edge": [-4.0, 0.0, -2.6],
    }


def _build_exterior(sets_dir: Path, set_id: str, *, sky: str, sky_color: str, fog_color: str,
                    fog_near: int, fog_far: int, seed: int, lit_windows: bool) -> dict:
    st = Stage(sky=sky, sky_color=sky_color, fog_color=fog_color, fog_near=fog_near, fog_far=fog_far)
    spots = _add_town(st, lit_windows=lit_windows)
    Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
    return spots


def build_all() -> None:
    sets_dir = PROJ / "sets"
    for pat in ("scene-a.*", "scene-b.*", "scene-c.*"):
        for old in sets_dir.glob(pat):
            old.unlink()
    day = _build_exterior(sets_dir, "square-day", sky="day", sky_color="#8fc7ff", fog_color="#d8e8f5",
                          fog_near=25, fog_far=95, seed=31, lit_windows=False)
    night = _build_exterior(sets_dir, "square-night", sky="night", sky_color="#0f1422", fog_color="#1b2334",
                            fog_near=17, fog_far=64, seed=47, lit_windows=True)
    dawn = _build_exterior(sets_dir, "square-dawn", sky="sunset", sky_color="#ffc58a", fog_color="#f3dcc4",
                           fog_near=23, fog_far=92, seed=31, lit_windows=False)

    spots = {"square-day": day, "square-night": night, "square-dawn": dawn}
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")

    shot_sets: dict[str, str] = {}
    for i in range(1, 25):
        sid = f"{i:02d}"
        shot_sets[sid] = "square-day" if i <= 10 else ("square-night" if i <= 15 else "square-dawn")
    Stage.write_anchors(sets_dir, "square-day", [f"{i:02d}" for i in range(1, 25)], day, shot_sets)


if __name__ == "__main__":
    build_all()
