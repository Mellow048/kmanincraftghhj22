#!/usr/bin/env python3
"""Procedural sets for `in-this-town-the-snow-golem-never-sleeps`.

One compact, bright, deep-ground town built at three light times:
  - square-day    (01-10): hot bright summer morning, dry well, warm stone plaza
  - square-night  (11-15, 23): warm lantern-lit night with moon and stars, freezer by the ice house
  - square-dawn   (16-22, 24): golden frost sunrise, frosted ice house and well

Layout:
  plaza        x -9..9, z -2..8 (bright stone bricks)
  well         x -6..-4, z -1..1 (dry stone well, oak posts, ice-capped roof, hanging lantern)
  ice house    x -11..-9, z 0..2 (packed-ice walls, open south door, snow floor)
  ice yard     x -15..-12, z 3..6 (mountain-ice yard for the ice kid and dad)
  mountain     x -24..-10, z -17..-5 (big blue-white ice crag NW behind the ice yard)
  cottages     north row x -9..18, z -9..-4 (fronts z=-4/-5, all with lanterns)
  bunting      oak poles x=-8/+8 at z=2 with a rainbow wool strand at y=4 and hanging lanterns
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

DIRT = "grass_block"


def _tree(st: Stage, tx: int, tz: int, th: int = 7, pine: bool = False) -> None:
    if pine:
        for y in range(0, th - 3):
            st.set(tx, y, tz, "spruce_log")
        for yy, rad in ((th - 4, 2), (th - 3, 2), (th - 2, 2), (th - 1, 1), (th, 1), (th + 1, 1)):
            for dx in range(-rad, rad + 1):
                for dz in range(-rad, rad + 1):
                    if abs(dx) + abs(dz) > rad + 1:
                        continue
                    st.set(tx + dx, yy, tz + dz, "spruce_leaves")
        st.set(tx, th + 2, tz, "spruce_leaves")
    else:
        for y in range(0, th - 1):
            st.set(tx, y, tz, "oak_log")
        st.fill(tx - 2, th - 2, tz - 2, tx + 2, th - 1, tz + 2, "oak_leaves")
        st.fill(tx - 1, th, tz - 1, tx + 1, th, tz + 1, "oak_leaves")


def _mountain(st: Stage) -> None:
    """Big blue-white ice crag NW of the town, rising behind the ice yard."""
    peaks = [(-17, -11, 10), (-13, -12, 7), (-21, -10, 8), (-15, -7, 5), (-22, -6, 5)]
    for x in range(-24, -9):
        for z in range(-17, -4):
            best = 0
            for px, pz, ph in peaks:
                d = max(abs(x - px) * 0.95, abs(z - pz), (abs(x - px) + abs(z - pz)) * 0.42)
                best = max(best, int(round(ph - d * 1.08)))
            best += 1 if (x * 7 + z * 13) % 5 == 0 else 0
            if best <= 0:
                continue
            for y in range(0, min(best, 11)):
                if y >= best - 2:
                    blk = "quartz_block" if (x + y + z) % 3 else "white_wool"
                elif (x * 3 + y * 5 + z * 7) % 5 in (0, 1):
                    blk = "ice"
                elif (x + z) % 6 == 0:
                    blk = "light_blue_wool"
                else:
                    blk = "ice" if y >= best - 4 else "stone"
                st.set(x, y, z, blk)
    # small ice boulders at the foot
    for bx, bz, by in ((-16, -5, 2), (-19, -5, 2), (-14, -5, 1), (-20, -7, 2)):
        st.fill(bx, 0, bz, bx + 1, by, bz + 1, "ice")


def _ice_house(st: Stage) -> None:
    """Ice hut x -11..-9, z 0..2: packed-ice walls, open south door at x=-10, roof snow, inner lantern."""
    st.fill(-11, -1, 0, -9, -1, 2, "ice")
    for x in range(-11, -8):
        for z in range(0, 3):
            for y in range(0, 3):
                edge = x in (-11, -9) or z == 0 or z == 2
                if edge:
                    st.set(x, y, z, "ice")
    st.pop(-10, 0, 2)
    st.pop(-10, 1, 2)
    st.fill(-11, 3, 0, -9, 3, 2, "ice")
    st.set(-10, 4, 1, "quartz_block")
    st.set(-10, 2, 1, "lantern_hang")
    st.set(-11, 1, 1, "light_blue_wool")
    st.set(-9, 1, 1, "light_blue_wool")


def _well(st: Stage) -> None:
    """Dry stone well x -6..-4, z -1..1 with posts, ice-capped plank roof and hanging lantern."""
    st.fill(-6, 0, -1, -4, 0, 1, "stone_bricks")
    st.set(-5, 0, 0, "air")
    st.set(-5, -1, 0, "mossy_cobblestone")
    for px, pz in ((-6, -1), (-4, -1), (-6, 1), (-4, 1)):
        st.fill(px, 1, pz, px, 2, pz, "oak_log")
    st.fill(-7, 3, -2, -3, 3, 2, "spruce_planks")
    st.set(-5, 4, 0, "ice")
    st.set(-6, 4, 0, "white_wool")
    st.set(-4, 4, 0, "white_wool")
    st.set(-5, 2, 1, "lantern_hang")
    st.set(-6, 1, 0, "stone_slab_bot")
    st.set(-4, 1, 0, "stone_slab_bot")
    st.set(-5, 1, 1, "stone_slab_bot")


def _add_town(st: Stage, *, lit_windows: bool) -> dict:
    st.set_ground(x0=-26, x1=26, z0=-20, z1=22, top=DIRT, path_z=None)

    # Bright stone-brick plaza x -9..9, z -2..8 with andesite border and smooth accents
    st.fill(-9, -1, -2, 9, -1, 8, "stone_bricks")
    for x in range(-10, 11):
        if st.grid.get((x, -1, 9)) is None:
            st.set(x, -1, 9, "andesite")
    for x in range(-9, 10):
        for z in (-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8):
            if (x + z) % 11 == 0:
                st.set(x, -1, z, "smooth_stone")
    # south approach path from the plaza into the foreground
    st.fill(-2, -1, 9, 1, -1, 21, "dirt_path")
    st.fill(-3, -1, 9, 2, -1, 9, "andesite")

    _well(st)
    _ice_house(st)
    _mountain(st)

    # North cottages (all with lanterns and lit windows at night)
    st.add_house(-9, z0=-8, w=6, d=5, wall="oak_planks", roof="spruce_planks", door=True)
    st.add_house(-2, z0=-8, w=6, d=5, wall="bricks", roof="dark_oak_planks", door=True)
    st.add_house(5, z0=-9, w=7, d=5, wall="birch_planks", roof="bricks", door=True)
    st.add_house(13, z0=-8, w=6, d=5, wall="spruce_planks", roof="oak_planks", door=True)
    if lit_windows:
        for hx0 in (-9, -2, 5, 13):
            # warm glowing window blocks on the cottage fronts
            st.set(hx0 + 1, 1, -4 if hx0 in (-9, -2, 13) else -5, "lamp_on")

    # Rainbow bunting between two oak poles at z=2, with hanging lanterns
    for px in (-8, 8):
        for py in range(0, 4):
            st.set(px, py, 2, "oak_log")
    cols = ("red_wool", "yellow_wool", "light_blue_wool", "magenta_wool",
            "lime_wool", "orange_wool", "red_wool", "yellow_wool",
            "light_blue_wool", "magenta_wool", "lime_wool", "orange_wool",
            "red_wool", "yellow_wool", "light_blue_wool", "magenta_wool", "lime_wool")
    for i, x in enumerate(range(-8, 9)):
        st.set(x, 4, 2, cols[i % len(cols)])
    for lx in (-4, 0, 4):
        st.set(lx, 3, 2, "lantern_hang")

    # Small market stall on the east side (x 6..8, z 1..2), striped wool awning
    for sx, sz in ((6, 1), (8, 1)):
        st.fill(sx, 0, sz, sx, 2, sz, "oak_log")
    for x in range(6, 9):
        st.set(x, 3, 1, "red_wool" if x % 2 == 0 else "white_wool")
    st.set(7, 0, 1, "barrel")
    st.set(7, 1, 1, "hay_block")
    st.set(6, 0, 2, "barrel")
    st.set(8, 0, 2, "hay_block")

    # Lampposts around the plaza edges and ice house
    for lx, lz in ((-12, 5), (-7, 5), (6, 5), (-4, -2), (7, -3), (11, 8), (-13, 8)):
        st.add_lamp(lx, lz, lit=True)

    # Snow drifts and flowers
    for sx, sz in ((-12, 3), (-12, 4), (-11, 4), (-13, 5), (-14, 6), (-12, 7), (-9, 5), (-8, 6),
                   (-15, 4), (-16, 6), (-11, 7)):
        if st.grid.get((sx, -1, sz)) == DIRT and (sx, 0, sz) not in st.grid:
            st.set(sx, 0, sz, "white_carpet")
    for fx, fz, flw in (
        (-14, 8, "poppy"), (-13, 9, "dandelion"), (-12, 10, "poppy"), (-11, 9, "short_grass"),
        (-9, 10, "dandelion"), (-7, 11, "poppy"), (-5, 10, "short_grass"), (4, 10, "poppy"),
        (6, 11, "dandelion"), (8, 10, "poppy"), (10, 9, "short_grass"), (12, 7, "dandelion"),
        (11, 4, "poppy"), (12, 2, "dandelion"), (10, -1, "poppy"), (-3, -3, "dandelion"),
        (2, -3, "poppy"), (-7, -3, "dandelion"), (3, 8, "short_grass"), (5, 9, "dandelion"),
        (-18, 4, "poppy"), (-19, 7, "dandelion"), (-17, 9, "short_grass"), (16, 3, "poppy"),
        (18, 5, "dandelion"), (20, 1, "short_grass"),
    ):
        if st.grid.get((fx, -1, fz)) == DIRT and (fx, 0, fz) not in st.grid:
            st.set(fx, 0, fz, flw)

    # Deep backdrop tree ring hiding the horizon on every side
    for tx, tz, th, pine in [
        *[(-24 + 4 * i, -18, 8, i % 2 == 0) for i in range(13)],
        *[(-24 + 4 * i, -14, 7, i % 2 == 1) for i in range(3, 11)],
        *[(-24 + 4 * i, 19, 7, i % 2 == 0) for i in range(13)],
        *[(-24 + 4 * i, 22, 8, i % 2 == 1) for i in range(13)],
        *[(-24, tz, 7, True) for tz in (-10, -4, 2, 8, 14)],
        *[(24, tz, 7, True) for tz in (-12, -6, 0, 6, 12, 18)],
        *[(-20, tz, 7, False) for tz in (10, 14)],
        *[(21, tz, 8, False) for tz in (-2, 4, 10)],
        (-22, 16, 8, True), (22, 16, 8, True), (-12, 16, 7, False), (8, 16, 7, True),
        (-4, 17, 8, False), (14, 17, 7, False), (-18, 18, 7, True), (4, 19, 8, False),
    ]:
        if st.grid.get((tx, -1, tz)) == DIRT:
            _tree(st, tx, tz, th, pine=pine)

    return _spots()


def _spots() -> dict:
    return {
        "well_center": [-5.0, 0.0, 0.0],
        "well_see": [-5.0, 1.05, 1.62],
        "well_side": [-7.6, 0.0, 1.9],
        "well_east": [-2.6, 0.0, 2.0],
        "ice_house": [-10.0, 0.0, 1.0],
        "ice_door": [-10.0, 0.0, 3.0],
        "ice_front": [-10.0, 1.45, 2.28],
        "ice_roof": [-10.0, 3.55, 1.2],
        "freezer": [-10.0, 0.0, 4.0],
        "freezer_lid": [-10.0, 0.98, 4.3],
        "ice_yard": [-13.6, 0.0, 4.6],
        "ice_stack": [-14.4, 0.0, 3.0],
        "mountain_see": [-17.0, 3.4, -8.0],
        "plaza": [0.0, 0.0, 4.5],
        "cart_start": [-2.4, 0.0, 3.4],
        "cart_end": [1.2, 0.0, 3.8],
        "bunting": [0.0, 3.7, 2.0],
        "stall": [7.0, 1.6, 1.4],
    }


def _build_set(sets_dir: Path, set_id: str, *, sky: str, sky_color: str | None, fog_color: str | None,
               fog_near: int, fog_far: int, seed: int, lit_windows: bool) -> dict:
    st = Stage(sky=sky, fog_near=fog_near, fog_far=fog_far, sky_color=sky_color, fog_color=fog_color)
    spots = _add_town(st, lit_windows=lit_windows)
    Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
    return spots


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    day = _build_set(sets_dir, "square-day", sky="day", sky_color="#7ec8ff", fog_color="#d6ecff",
                     fog_near=22, fog_far=96, seed=31, lit_windows=False)
    night = _build_set(sets_dir, "square-night", sky="night", sky_color=None, fog_color=None,
                       fog_near=10, fog_far=32, seed=47, lit_windows=True)
    dawn = _build_set(sets_dir, "square-dawn", sky="sunset", sky_color="#ffb36b", fog_color="#ffd9a0",
                      fog_near=14, fog_far=44, seed=31, lit_windows=False)
    spots_all = {"square-day": day, "square-night": night, "square-dawn": dawn}
    (sets_dir / "spots.json").write_text(json.dumps(spots_all, indent=2) + "\n", encoding="utf-8")

    shot_ids = [f"{i:02d}" for i in range(1, 25)]
    shot_sets = {}
    for i in range(1, 25):
        sid = f"{i:02d}"
        if i <= 10:
            shot_sets[sid] = "square-day"
        elif i <= 15 or i == 23:
            shot_sets[sid] = "square-night"
        else:
            shot_sets[sid] = "square-dawn"
    Stage.write_anchors(sets_dir, "square-day", shot_ids, {"hero": [-10.0, 0.0, 4.8]}, shot_sets=shot_sets)
    print(f"wrote 3 sets, anchors.json ({len(shot_ids)} shots), spots.json")


if __name__ == "__main__":
    build_sets(PROJ)
