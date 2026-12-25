#!/usr/bin/env python3
"""Procedural sets for `the-player-who-sold-everything-for-a-zombie` (Server Lore).

Five lighting variants of one plaza:
  - market-day    (01..07): morning diamond stall, grass pen, Mr. Wren's library (CLOSED).
  - market-dusk   (08..11): sunset, same plaza.
  - market-night  (12..14): night, same plaza.
  - market-dawn   (15..20): warm sunrise, iron golem arrives.
  - market-cured  (21..26): bright day, library open (OPEN sign is staged as raw FX).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def build_market(set_id: str, sky: str, *, sky_color: str | None = None, fog_color: str | None = None) -> Stage:
    if sky == "night":
        st = Stage(sky=sky, fog_near=10, fog_far=32, sky_color=sky_color, fog_color=fog_color)
    elif sky == "sunset":
        st = Stage(sky=sky, fog_near=14, fog_far=40, sky_color=sky_color or "#f59e5b", fog_color=fog_color or "#f0a070")
    else:
        st = Stage(sky=sky, fog_near=18, fog_far=46, sky_color=sky_color, fog_color=fog_color)

    # Deep ground so the horizon never shows a cut edge, even from the high crane cameras.
    st.set_ground(x0=-48, x1=52, z0=-40, z1=44, top="grass_block", path_z=None)
    # stone-brick plaza in front of the pen and library path
    st.fill(-6, -1, 3, 11, -1, 12, "stone_bricks")
    st.fill(-10, -1, 1, -6, -1, 3, "stone_bricks")
    st.fill(5, -1, 1, 10, -1, 3, "stone_bricks")

    # ---------------- zombie pen: 5x5 ring at y=0, 1 high, mossy accents, 2-high corner posts
    for x in range(-2, 3):
        for z in range(-1, 4):
            edge = x in (-2, 2) or z in (-1, 3)
            corner = x in (-2, 2) and z in (-1, 3)
            if not edge:
                continue
            block = "mossy_cobblestone" if (x + z) % 3 == 0 else "stone_bricks"
            st.set(x, 0, z, block)
            # Tall clear cage: glass panels three blocks above the pen wall (no opaque corner
            # columns at eye level, so every camera angle can see through the cage).
            st.fill(x, 1, z, x, 3, z, "glass")
            # One glass block removed from the front face (x=1, y=1, z=3) = a feeding hatch so Sam
            # can actually pass the golden apple / splash potion in to Mr. Wren.
            if x == 1 and z == 3:
                st.set(x, 1, z, "air")
            if corner:
                st.set(x, 4, z, "lantern")
    # cage top frame (a square ring, open in the middle so overhead cameras can see in)
    for x in range(-2, 3):
        for z in (-1, 3):
            st.set(x, 4, z, "smooth_stone")
    for z in range(0, 3):
        for x in (-2, 2):
            st.set(x, 4, z, "smooth_stone")
    st.fill(-1, -1, 0, 1, -1, 2, "stone_bricks")

    # ---------------- Mr. Wren's library: x -12..-4, z -5..0, tall roof, doorway x -10..-8
    st.fill(-12, -1, -5, -4, -1, 0, "stone_bricks")
    st.fill(-11, -1, -4, -5, -1, -1, "oak_planks")
    # back wall z=-5 and side walls x=-12 / x=-4
    st.fill(-12, 0, -5, -4, 5, -5, "oak_planks")
    st.fill(-12, 0, -5, -12, 5, 0, "oak_planks")
    st.fill(-4, 0, -5, -4, 5, 0, "oak_planks")
    for px in (-12, -4):
        for pz in (-5, 0):
            st.fill(px, 0, pz, px, 5, pz, "oak_log")
    st.fill(-12, 0, -2, -12, 3, -2, "oak_log")
    st.fill(-4, 0, -2, -4, 3, -2, "oak_log")
    # front wall z=0: planks x -11..-5, doorway cells x=-10,-9,-8 y=0,1
    st.fill(-11, 0, 0, -5, 5, 0, "oak_planks")
    for dx in (-10, -9, -8):
        st.fill(dx, 0, 0, dx, 1, 0, "air")
    # A library, not a cottage: floor-to-eave bookshelves flank the door, windows above them.
    for wx in (-11, -7, -6, -5):
        st.fill(wx, 1, 0, wx, 2, 0, "bookshelf")
        st.fill(wx, 3, 0, wx, 4, 0, "glass")
    st.set(-11, 3, 1, "lantern")
    st.set(-5, 3, 1, "lantern")
    # gable trim + tall roof
    st.fill(-12, 6, -5, -4, 6, 0, "oak_planks")
    st.fill(-12, 7, -5, -4, 7, 0, "oak_slab_bot")
    # bookshelves along the back interior wall z=-4
    st.fill(-11, 0, -4, -5, 2, -4, "bookshelf")
    # pedestal barrels at (-9,0,-3), (-8,0,-3) top y=1.0
    st.set(-9, 0, -3, "barrel")
    st.set(-8, 0, -3, "barrel")
    # hanging lanterns under the roof
    for lx, lz in ((-9, -2), (-6, -2), (-9, -1), (-6, -1)):
        st.set(lx, 4, lz, "lantern_hang")
    # outdoor library lamps and flower pots
    st.set(-12, 0, 1, "oak_log")
    st.set(-12, 1, 1, "lantern")
    st.set(-4, 0, 1, "oak_log")
    st.set(-4, 1, 1, "lantern")
    st.set(-11, 0, 1, "potted_poppy")
    st.set(-5, 0, 1, "potted_poppy")

    # ---------------- diamond stall: x 6..9, z -2..1, posts y0..2, striped awning y=3
    for px, pz in ((6, -2), (9, -2), (6, 0), (9, 0)):
        st.fill(px, 0, pz, px, 2, pz, "oak_log")
    for x in range(6, 10):
        for z in range(-2, 2):
            st.set(x, 3, z, "red_wool" if (x + z) % 2 == 0 else "white_wool")
    for x in range(6, 10):
        st.set(x, 0, -1, "barrel")
    st.set(11, 0, -1, "diamond_block")
    st.set(11, 1, -1, "diamond_block")

    # ---------------- backdrop tree ring: fills the horizon in every direction, well outside the play area
    def tree(tx: int, tz: int, th: int) -> None:
        for ty in range(0, th):
            st.set(tx, ty, tz, "oak_log")
        st.fill(tx - 2, th - 1, tz - 2, tx + 2, th, tz + 2, "oak_leaves")
        st.fill(tx - 1, th + 1, tz - 1, tx + 1, th + 1, tz + 1, "oak_leaves")

    for tx, tz, th in [
        *[(-24 + 4 * i, -13, 7) for i in range(13)],
        *[(-24 + 4 * i, 21, 6) for i in range(13)],
        *[(-24 + 4 * i, -21, 8) for i in range(13)],
        *[(-24 + 4 * i, 29, 7) for i in range(13)],
        *[(-24 + 4 * i, 17, 5) for i in range(12)],
        *[(-36, tz, 7) for tz in (-17, -9, -1, 7, 15, 23)],
        *[(40, tz, 7) for tz in (-17, -9, -1, 7, 15, 23)],
        *[(-24, tz, 6) for tz in (-9, -5, 1, 5, 9, 13)],
        *[(30, tz, 6) for tz in (-9, -5, 1, 5, 9, 13)],
        # near grove behind the witch's clearing (backdrop for shots 13-16)
        (-16, 12, 7), (-19, 10, 8), (-14, 14, 6), (-20, 15, 7), (-11, 15, 7),
    ]:
        tree(tx, tz, th)
    st.add_lamp(-14, 2, lit=sky != "day")
    st.add_lamp(12, 2, lit=sky != "day")
    st.add_lamp(-15, 7, lit=sky != "day")
    st.add_lamp(13, 7, lit=sky != "day")
    return st


SHOT_SETS = {
    **{f"{i:02d}": "market-day" for i in range(1, 9)},
    **{f"{i:02d}": "market-dusk" for i in range(9, 14)},
    **{f"{i:02d}": "market-night" for i in range(14, 18)},
    **{f"{i:02d}": "market-dawn" for i in range(18, 26)},
    **{f"{i:02d}": "market-cured" for i in range(26, 30)},
}

SPOTS = {
    "pen_center": [0.5, 0.0, 1.5],
    "pen_front": [0.5, 0.0, 4.2],
    "pen_east": [3.45, 0.0, 1.6],
    "zombie_spot": [1.2, 0.0, 1.5],
    "stall_counter": [7.7, 0.0, -0.6],
    "stall_sam": [7.7, 0.0, -3.1],
    "plaza_center": [3.6, 0.0, 4.6],
    "plaza_east": [5.3, 0.0, 4.1],
    "plaza_south": [0.5, 0.0, 5.6],
    "golem_start": [-3.1, 0.0, 5.2],
    "golem_stop": [-1.6, 0.0, 5.1],
    "library_door": [-9.0, 0.0, 1.4],
    "library_front": [-8.5, 0.0, 2.4],
    "library_pedestal": [-8.0, 1.0, -2.5],
    "library_inside": [-9.4, 0.0, -1.35],
    "apple_grass": [3.9, 0.0, 4.4],
}


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    variants = [
        ("market-day", build_market("market-day", "day"), 101),
        ("market-dusk", build_market("market-dusk", "sunset"), 102),
        ("market-night", build_market("market-night", "night"), 103),
        ("market-dawn", build_market("market-dawn", "sunset", sky_color="#ffb36b", fog_color="#ffd9a0"), 104),
        ("market-cured", build_market("market-cured", "day", sky_color="#cfe9ff", fog_color="#e8f4ff"), 105),
    ]
    for set_id, st, seed in variants:
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)

    shot_ids = [f"{i:02d}" for i in range(1, 30)]
    Stage.write_anchors(sets_dir, "market-day", shot_ids, SPOTS, shot_sets=SHOT_SETS)
    (sets_dir / "spots.json").write_text(json.dumps(SPOTS, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anchors.json ({len(shot_ids)} shots across 5 sets)")


if __name__ == "__main__":
    main()
