#!/usr/bin/env python3
"""
4 organic sets for `in-this-town-our-own-golem-steals-every-night`:
  1. village-day      — Morning thefts along a curved Plains lane (kid cottage, baker rack, bare lantern posts, well, blacksmith).
  2. village-sunset   — Angry townsfolk gathering by the blacksmith forge at sunset with torches & swords.
  3. canyon-night     — Dark mossy pine canyon & the towering lantern-lit defense wall + broken canyon bridge at x=22.
  4. canyon-sunrise   — Warm golden sunrise at the canyon barricade after the golem is repaired.

Every set keeps the South (+Z >= 5) camera corridor clear so no wall or tree blocks closeups or wide tracking shots.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_curved_road(st: Stage, pts: list[tuple[float, float]], width: int = 3,
                     block_a: str = "dirt_path", block_b: str = "cobblestone") -> None:
    for i in range(len(pts) - 1):
        x0, z0 = pts[i]
        x1, z1 = pts[i + 1]
        steps = max(4, int(math.hypot(x1 - x0, z1 - z0) * 2))
        for s in range(steps + 1):
            u = s / steps
            cx = round(x0 + (x1 - x0) * u)
            cz = round(z0 + (z1 - z0) * u)
            r = width // 2
            for dx in range(-r, r + 1):
                for dz in range(-r, r + 1):
                    blk = block_b if (cx + cz + dx) % 7 == 0 else block_a
                    st.set(cx + dx, -1, cz + dz, blk)


def _add_cottage(st: Stage, x0: int, z0: int, w: int = 6, d: int = 5, h: int = 4,
                 wall: str = "oak_planks", trim: str = "oak_log", roof: str = "spruce_planks",
                 lantern_on_porch: bool = False) -> None:
    for x in range(x0, x0 + w):
        for z in range(z0, z0 + d):
            st.set(x, -1, z, "cobblestone")
            st.set(x, h - 1, z, roof)
    for y in range(0, h - 1):
        for x in range(x0, x0 + w):
            for z in range(z0, z0 + d):
                edge_x = x in (x0, x0 + w - 1)
                edge_z = z in (z0, z0 + d - 1)
                if not (edge_x or edge_z):
                    continue
                is_pillar = edge_x and edge_z
                blk = trim if is_pillar else ("cobblestone" if y == 0 else wall)
                st.set(x, y, z, blk)
    for rx in range(x0 - 1, x0 + w + 1):
        for rz in range(z0, z0 + d):
            st.set(rx, h, rz, roof)
    if d >= 5:
        for rx in range(x0, x0 + w):
            for rz in range(z0 + 1, z0 + d - 1):
                st.set(rx, h + 1, rz, roof)
    mx = x0 + w // 2
    st.pop(mx, 0, z0 + d - 1)
    st.pop(mx, 1, z0 + d - 1)
    st.set(mx, 0, z0 + d - 1, "oak_door_lower")
    st.set(mx, 1, z0 + d - 1, "oak_door_upper")
    if w >= 5:
        st.set(x0 + 1, 1, z0 + d - 1, "glass")
        st.set(x0 + w - 2, 1, z0 + d - 1, "glass")
    if lantern_on_porch:
        st.set(mx - 1, 1, z0 + d, "lantern")


def _build_village_stage(sky: str, fog_near: int, fog_far: int) -> Stage:
    st = Stage(sky=sky, fog_near=fog_near, fog_far=fog_far)
    st.set_ground(x0=-34, x1=48, z0=-20, z1=20, top="grass_block", path_z=None)

    # Terraced hills & crops in back (-Z)
    st.fill(-34, 0, -20, 48, 0, -14, "grass_block")
    st.fill(-28, 1, -20, 20, 1, -17, "grass_block")
    st.fill(-2, 0, -13, 12, 0, -10, "farmland")
    for fx in range(-1, 12, 2):
        for fz in (-12, -11):
            st.set(fx, 1, fz, "wheat")
    st.add_trees([-30, -24, -15, -2, 14, 28, 38], z=-14, h=5)

    # Winding village lane + cross-street
    _add_curved_road(st, [(-28, 5), (-18, 4), (-8, 2), (2, 1), (12, 3), (22, 3), (32, 2), (42, 3)], width=3)
    _add_curved_road(st, [(14, -8), (14, 0), (14, 9)], width=3, block_a="cobblestone", block_b="dirt_path")

    # 1. Kid's cottage (west, porch at [-21, 0, 0], chest slot at [-20, 0, 0])
    _add_cottage(st, -24, -6, w=6, d=5, h=4, wall="oak_planks", trim="oak_log", roof="spruce_planks")
    st.fill(-24, -1, 0, -19, -1, 0, "cobblestone")
    st.set(-22, 0, 0, "oak_slab_bot")

    # 2. Baker's cottage & empty outdoor iron rack (center-west, x=-10..-4)
    _add_cottage(st, -11, -7, w=6, d=5, h=4, wall="birch_planks", trim="oak_log", roof="oak_planks")
    st.set(-4, 0, -2, "furnace")
    st.set(-4, 0, -1, "oak_planks")
    st.set(-3, 0, -1, "oak_planks")
    st.set(-3, 0, -2, "barrel")

    # 3. Bare street lantern posts (lanterns stolen! oak_log pillars with empty top!)
    for lx, lz in [(-15, 1), (-1, 0), (7, 0), (16, 1)]:
        st.set(lx, 0, lz, "cobblestone")
        st.set(lx, 1, lz, "oak_log")
        st.set(lx, 2, lz, "oak_log")

    # 4. Town Hall & Water Well Plaza (x=1..11)
    _add_cottage(st, 1, -8, w=7, d=5, h=5, wall="stone_bricks", trim="dark_oak_log", roof="spruce_planks")
    st.fill(9, -1, -4, 12, -1, -1, "cobblestone")
    st.fill(10, -2, -3, 11, -2, -2, "cobblestone")
    st.fill(10, -1, -3, 11, -1, -2, "water")
    st.set(9, 0, -4, "oak_log")
    st.set(12, 0, -4, "oak_log")
    st.fill(9, 2, -4, 12, 2, -1, "spruce_planks")

    # 5. Blacksmith Forge (x=19..26, z=-7..-2) with anvil, furnace, iron blocks
    _add_cottage(st, 19, -7, w=7, d=5, h=4, wall="cobblestone", trim="oak_log", roof="dark_oak_planks")
    st.set(27, 0, -3, "furnace")
    st.set(28, 0, -3, "anvil")
    st.set(27, 0, -2, "iron_block")
    st.set(29, 0, -2, "cauldron")
    st.set(26, 0, -1, "barrel")  # spare ingot crate right beside forge!

    # 6. East Gate Cottages & dark forest border (x=31..46)
    _add_cottage(st, 31, -7, w=6, d=5, h=4, wall="oak_planks", trim="spruce_log", roof="spruce_planks")
    st.add_trees([40, 44], z=-9, h=6)

    # Low foreground flowers along z=10..11 (far outside z=2..9 camera path)
    for fx in (-24, -14, -4, 8, 22, 34):
        st.set(fx, 0, 10, "short_grass")
        st.set(fx + 1, 0, 10, "poppy" if fx % 4 == 0 else "dandelion")
    return st


def _build_canyon_stage(sky: str, fog_near: int, fog_far: int, *, is_sunrise: bool = False) -> Stage:
    st = Stage(
        sky=sky,
        fog_near=fog_near,
        fog_far=fog_far,
        sky_color="#F2B880" if is_sunrise else None,
        fog_color="#E8C39E" if is_sunrise else None,
    )
    st.set_ground(x0=-24, x1=42, z0=-18, z1=18, top="mossy_cobblestone", path_z=None)

    # Mossy grass & coarse dirt floor
    st.fill(-24, -1, -18, 42, -1, 18, "grass_block")
    _add_curved_road(st, [(-20, 4), (-10, 3), (0, 2), (10, 3), (18, 2), (24, 1)], width=3,
                     block_a="coarse_dirt", block_b="mossy_cobblestone")

    # Towering North canyon cliffside (z=-18..-5, stepping up y=0..6)
    st.fill(-24, 0, -18, 42, 2, -6, "stone")
    st.fill(-24, 3, -18, 42, 5, -9, "deepslate_bricks")
    st.fill(-24, 6, -18, 42, 6, -12, "grass_block")
    # Dark pine / oak trees along the canyon rim & trailside (z=-7..-6 so +Z stays 100% open!)
    for tx in (-16, -8, 0, 8, 15, 29, 36):
        for y in range(0, 6):
            st.set(tx, y, -6, "dark_oak_log")
        st.fill(tx - 2, 4, -8, tx + 2, 5, -5, "spruce_leaves")
        st.fill(tx - 1, 6, -7, tx + 1, 6, -6, "spruce_leaves")

    # Iconic Mossy Oak foreground-north tree at [8, 0, -3] where kid freezes behind it!
    for y in range(0, 5):
        st.set(8, y, -3, "oak_log")
    st.fill(6, 4, -5, 10, 5, -2, "oak_leaves")
    st.set(7, 0, -2, "mossy_cobblestone")
    st.set(9, 0, -2, "fern")

    # THE TOWERING DEFENSE BARRICADE & BROKEN CANYON BRIDGE at x=22..24, z=-5..+2!
    # Built from stolen planks, cobblestone, iron blocks, and topped with ALL THE TOWN'S LANTERNS!
    for z in range(-5, 3):
        st.set(22, 0, z, "cobblestone")
        st.set(22, 1, z, "oak_planks" if z % 2 == 0 else "cracked_stone")
        st.set(22, 2, z, "iron_block" if z in (-3, -1, 1) else "stone_bricks")
        st.set(22, 3, z, "oak_planks")
        if z in (-4, -2, 0, 2):
            st.set(22, 4, z, "lantern")
    # Lower forward bridge brace at x=23..25, z=-1..2 (shows iron holding bridge together!)
    for x in range(23, 27):
        st.set(x, -1, 0, "iron_block" if x in (24, 25) else "oak_planks")
        st.set(x, -1, 1, "oak_planks" if x in (24, 25) else "cobblestone")
    st.set(23, 0, -2, "iron_block")
    st.set(23, 1, -2, "lantern")
    st.set(23, 0, 2, "iron_block")
    st.set(23, 1, 2, "lantern")
    # Ravine chasm markers east of bridge (x=27..38, z=-4..-1 -> dark stone drop)
    st.fill(27, -2, -4, 38, -2, -1, "deepslate_bricks")
    st.fill(27, -1, -4, 38, -1, -1, "air")

    # Flowers & ferns at safe z=10..12
    for fx in (-14, -4, 6, 16, 26):
        st.set(fx, 0, 11, "short_grass")
        if is_sunrise:
            st.set(fx + 1, 0, 11, "poppy")
    return st


def main() -> None:
    sets_dir = Path(__file__).resolve().parent
    shot_ids = [f"{i:02d}" for i in range(1, 32)]
    shot_sets = {}
    for i in range(1, 11):
        shot_sets[f"{i:02d}"] = "village-day"
    for i in range(11, 15):
        shot_sets[f"{i:02d}"] = "village-sunset"
    for i in range(15, 30):
        shot_sets[f"{i:02d}"] = "canyon-night"
    for i in (30, 31):
        shot_sets[f"{i:02d}"] = "canyon-sunrise"

    Stage.write_variant(sets_dir, "village-day",
                        _build_village_stage("day", 28, 104).build_voxel("village-day"), backdrop_seed=17)
    Stage.write_variant(sets_dir, "village-sunset",
                        _build_village_stage("sunset", 22, 86).build_voxel("village-sunset"), backdrop_seed=19)
    Stage.write_variant(sets_dir, "canyon-night",
                        _build_canyon_stage("night", 14, 62).build_voxel("canyon-night"), backdrop_seed=23)
    Stage.write_variant(sets_dir, "canyon-sunrise",
                        _build_canyon_stage("sunset", 24, 96, is_sunrise=True).build_voxel("canyon-sunrise"), backdrop_seed=29)

    spots = {
        "kid_porch": [-21.0, 0.0, 1.2],
        "kid_chest": [-20.0, 0.0, 0.0],
        "baker_rack": [-4.5, 0.0, 0.5],
        "lane_mid": [2.0, 0.0, 1.5],
        "forge_plaza": [23.0, 0.0, 1.5],
        "canyon_trail": [-4.0, 0.0, 2.5],
        "oak_hide": [8.2, 0.0, -1.0],
        "barricade": [20.8, 0.0, 1.2],
    }
    Stage.write_anchors(sets_dir, "village-day", shot_ids, spots, shot_sets=shot_sets)


if __name__ == "__main__":
    main()
