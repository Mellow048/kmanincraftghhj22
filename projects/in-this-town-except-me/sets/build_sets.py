#!/usr/bin/env python3
"""
Multi-world, multi-district stage builder for `in-this-town-except-me`:
  4 distinct isolated sets (`maxCuts = 3`) + distinct 14-18m neighborhoods inside `village-day`
  so zero scenes are ever camped or reused endlessly:

  1. `village-day` (Shots 01-12, open +Z street corridor z=3..7, x=-30..92):
       - Flower Street West  (x = -28..-8)  : sunlit pastel cottages, red poppy borders (`01-04`)
       - Town Square East    (x = -6..5)    : flower fountain terrace & lane (`05`)
       - Courtyard & Stalls  (x = 6..18)    : market spruce stalls, berry pots (`06-07`)
       - Market Bakery       (x = 22..33)   : oak-stone bakery, lit furnace, archway (`08`)
       - Stone Water Well    (x = 36..46)   : roofed cobble well w/ clear blue water basin (`09`)
       - Muddy Pig Farm Pen  (x = 50..68)   : red/oak pig barn, low slab pen, mud + packed_mud pit (`10-11`)
       - Dusk Lantern Avenue (x = 74..90)   : shady oak posts & warm street lanterns (`12`)

  2. `village-night` (Shots 13-17, Outskirts Watch Gate & Grass Trail x=84..124, sky=night):
       - Bell Watch Gate     (x = 92..106)  : stone belfry & cobbled outskirts gate (`13-15`, `17`)
       - Forest Trailhead    (x = 108..122) : dark mossy border leading into the spruce woods (`16`)

  3. `forest-night` (Shots 18-25, Deep Spruce & Dark-Oak Woods + Earthen Pit x=-4..56, sky=night):
       - Winding Roots Trail (x = 2..20)    : dark_oak_log & spruce trunks, mossy floor (`18`)
       - Empty Moonlight Glade (x = 22..33) : quiet moonlit clearing (`19`)
       - Old Pine & 3x3 Pit  (x = 34..52)   : carved coarse_dirt pit (y=-5..-1) topped by oak_trapdoor at y=-1 (`20-25`)

  4. `sunrise-street` (Shots 26-28, Golden Dawn Cottages & Flower Avenue x=-28..22, sky=sunset):
       - Dawn Cottages       (x = -26..-8)  : oak cottages w/ opening Doors (`26`)
       - Sunrise Flower Ave  (x = -6..20)   : glowing eastern avenue back from the forest (`27-28`)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def build_flower_cottage(st: Stage, x0: int, z0: int, w: int, d: int, wall: str, roof: str, door: bool = True) -> dict:
    info = st.add_house(x0, z0=z0, w=w, d=d, wall=wall, roof=roof, door=door, lanterns=True)
    # Flower bed boxes flanking front door (pops with red poppies)
    dz = z0 + d
    for fx in range(x0, x0 + w):
        if fx != info["door_at"][0]:
            st.set(fx, -1, dz, "grass_block")
            if (fx + x0) % 2 == 0:
                st.set(fx, 0, dz, "poppy")
            else:
                st.set(fx, 0, dz, "dandelion")
    return info


def build_village_day() -> Stage:
    st = Stage(sky="day", fog_near=32, fog_far=96)
    st.set_ground(x0=-32, x1=94, z0=-14, z1=22, path_z=(4, 7), path_block="cobblestone")
    # Street paving variety
    st.fill(-26, -1, 4, -8, -1, 7, "stone_bricks")
    st.fill(8, -1, 4, 18, -1, 7, "mossy_cobblestone")
    st.fill(74, -1, 4, 92, -1, 7, "stone_bricks")
    # Distant oak backdrop kept at z <= -8 so foliage never blocks cameras
    st.add_trees([-29, -15, -1, 19, 35, 48, 70, 81, 91], z=-9, h=5)

    # 1. Flower Street Cottages (x = -28..4)
    build_flower_cottage(st, -26, z0=-3, w=6, d=5, wall="oak_planks", roof="bricks")
    build_flower_cottage(st, -17, z0=-3, w=6, d=5, wall="white_concrete", roof="spruce_planks")
    build_flower_cottage(st, -7, z0=-3, w=6, d=5, wall="birch_planks", roof="oak_planks")
    for lx in (-20, -10, 0, 5):
        st.add_lamp(lx, 2, lit=True)

    # 2. Sunny Courtyard & Market Stalls (x = 7..19) — pushed back z=-3..1 so z=2..7 foreground stays 100% open!
    for sx in (8, 14):
        st.fill(sx, -1, -3, sx + 4, -1, 1, "oak_planks")
        st.fill(sx, 0, -3, sx + 4, 0, -3, "spruce_planks")
        st.set(sx, 1, -3, "flower_pot")
        st.set(sx + 2, 0, 0, "barrel")
        st.set(sx + 3, 0, 0, "hay_block")
        for py in range(0, 3):
            st.set(sx, py, 1, "oak_log")
            st.set(sx + 4, py, 1, "oak_log")
        st.fill(sx, 3, -3, sx + 4, 3, 1, "bricks")
        st.fill(sx + 1, 3, -1, sx + 3, 3, 1, "white_concrete")
    st.add_lamp(13, 1, lit=True)

    # 3. Village Market Bakery (x = 22..33)
    st.fill(23, -1, -3, 32, -1, 2, "stone_bricks")
    st.fill(23, 0, -3, 32, 3, -3, "bricks")
    st.fill(23, 0, -3, 23, 3, 2, "bricks")
    # Open right/back doorway for elders to walk inside at [29, 0, -2] (keep z=1..3 completely clear!)
    st.fill(24, 4, -3, 32, 4, 2, "dark_oak_planks")
    st.set(25, 0, -2, "furnace")
    st.set(26, 0, -2, "furnace")
    st.fill(24, 0, 0, 27, 0, 0, "oak_planks")  # low bakery counter back at z=0
    st.set(24, 1, 0, "cake")
    st.set(27, 1, 0, "lantern")
    st.add_lamp(22, 2, lit=True)

    # 4. Stone Water Well (x = 37..45) — open-front low stone rim around crystal blue water at [40..42, 0, 0..1]
    st.fill(38, -1, -2, 44, -1, 3, "cobblestone")
    for wx in range(39, 44):
        for wz in range(-2, 3):
            if wx in (39, 43) or wz in (-2, 2):
                st.set(wx, 0, wz, "stone_bricks" if wz < 2 else "stone_slab_bot")
    for wx in (40, 41, 42):
        for wz in (-1, 0, 1):
            st.set(wx, -1, wz, "cobblestone")
            st.set(wx, 0, wz, "water")
    # Roof posts ONLY on back corners (z=-2) so front +Z view into water well is 100% open!
    for px in (39, 43):
        st.set(px, 1, -2, "oak_log")
        st.set(px, 2, -2, "oak_log")
    st.fill(39, 3, -2, 43, 3, 0, "spruce_planks")
    st.set(41, 2, 0, "lantern")

    # 5. Muddy Pig Farm Pen (x = 50..68) — sunken mud blocks & LOW z=5 slab border (walkway z=6.2 clear!)
    st.fill(51, -1, -4, 65, -1, 0, "cobblestone")
    st.fill(52, 0, -4, 64, 3, -4, "bricks")
    st.fill(52, 4, -4, 64, 4, 0, "oak_planks")
    for hay_x in (53, 54, 62, 63):
        st.set(hay_x, 0, -3, "hay_block")
    st.set(54, 1, -3, "hay_block")
    st.set(58, 2, 0, "lantern")
    # Muddy Pen floor (x=52..65, z=1..5)
    st.fill(52, -1, 1, 65, -1, 5, "mud")
    for mx, mz in ((53, 2), (55, 4), (58, 2), (61, 4), (63, 3), (57, 5)):
        st.set(mx, -1, mz, "packed_mud")
    for cx, cz in ((52, 5), (56, 1), (60, 4), (64, 2)):
        st.set(cx, -1, cz, "coarse_dirt")
    for px in (52, 58, 66):
        st.set(px, 0, 1, "oak_log")
        st.set(px, 0, 5, "oak_log")
    for rx in range(53, 66):
        if rx not in (54, 55, 56, 57, 58, 66):
            st.set(rx, 0, 5, "oak_slab_bot")
    for rz in range(2, 5):
        st.set(52, 0, rz, "oak_slab_bot")
        st.set(66, 0, rz, "oak_slab_bot")
    st.add_lamp(50, 1, lit=True)
    st.add_lamp(66, 1, lit=True)

    # 6. Dusk Lantern Avenue (x = 72..90)
    build_flower_cottage(st, 74, z0=-3, w=6, d=5, wall="spruce_planks", roof="dark_oak_planks")
    for lx in (72, 79, 86, 90):
        st.add_lamp(lx, 2, lit=True)

    return st


def build_village_night() -> Stage:
    st = Stage(sky="night", fog_near=20, fog_far=64)
    st.set_ground(x0=82, x1=128, z0=-14, z1=22, path_z=(4, 7), path_block="cobblestone")
    st.fill(108, -1, 4, 126, -1, 7, "mossy_cobblestone")
    st.add_trees([85, 90, 108, 114, 120], z=-9, h=5)

    # Outskirts Bell Tower (x = 93..98)
    st.add_clock_tower(93, z0=-3, h=11)
    build_flower_cottage(st, 85, z0=-3, w=6, d=5, wall="spruce_planks", roof="dark_oak_planks")

    # Broken Stone Village Arch Towers kept safely back at z = -1..0 so road z=4..7 & cam z>=8 never hit blocks
    for tx in (102, 103):
        for ty in range(0, 5):
            st.set(tx, ty, 0, "cracked_stone")
        st.set(tx, 5, 0, "stone_bricks")
    st.set(102, 2, 1, "lantern")
    for bx in (100, 106, 112, 118):
        st.add_lamp(bx, 1, lit=True)

    # Low stone wall border kept cleanly at z=0
    for wx in range(100, 105):
        st.set(wx, 0, 0, "mossy_cobblestone")
    # Spruce forest edge trees on far east (x >= 116)
    for fx, fz in ((115, -5), (119, -4), (122, -6)):
        for fy in range(0, 6):
            st.set(fx, fy, fz, "spruce_log")
        st.fill(fx - 2, 4, fz - 2, fx + 2, 5, fz + 2, "spruce_leaves")

    return st


def build_forest_night() -> Stage:
    st = Stage(sky="night", fog_near=18, fog_far=58)
    st.set_ground(x0=-6, x1=60, z0=-14, z1=22, top="podzol", path_z=(4, 6), path_block="coarse_dirt")
    for gx in range(-2, 56, 3):
        for gz in (-4, 0, 2, 8, 10):
            if (gx + gz) % 2 == 0:
                st.set(gx, -1, gz, "coarse_dirt")
            else:
                st.set(gx, -1, gz, "grass_block")
        if gx % 6 == 0:
            st.set(gx, 0, -2, "fern")
            st.set(gx + 1, 0, 2, "short_grass")

    # Tall Dark-Oak & Spruce forest trunks kept cleanly at z <= 1 (leaves z <= 2 so cameras at z>=8 never clip foliage!)
    for i, (tx, tz, trunk, leaves, h) in enumerate([
        (2, -3, "dark_oak_log", "spruce_leaves", 7),
        (7, -6, "spruce_log", "spruce_leaves", 8),
        (12, -2, "spruce_log", "spruce_leaves", 7),
        (18, -5, "dark_oak_log", "oak_leaves", 8),
        (23, -3, "spruce_log", "spruce_leaves", 7),
        (29, -6, "dark_oak_log", "spruce_leaves", 8),
        (34, -2, "spruce_log", "spruce_leaves", 8),
        (41, -5, "dark_oak_log", "spruce_leaves", 8),
        (48, -2, "spruce_log", "spruce_leaves", 7),
        (54, -4, "dark_oak_log", "spruce_leaves", 8),
    ]):
        for y in range(0, h):
            st.set(tx, y, tz, trunk)
        st.fill(tx - 2, h - 2, tz - 2, tx + 2, h - 1, min(1, tz + 2), leaves)
        st.fill(tx - 1, h, tz - 1, tx + 1, h + 1, min(1, tz + 1), leaves)
        if i % 2 == 0:
            st.set(tx, 1, tz + 1, "lantern")

    # Real 3x3 Deep Earthen Pit at x = 40..42, z = 4..6!
    # Walls mud / coarse_dirt (y=-4..-1), bottom floor at y=-5 (zombies stand on y=-4.0!), closed oak_trapdoor roof at y=-1
    px0, px1, pz0, pz1 = 40, 42, 4, 6
    st.fill(px0, -5, pz0, px1, -5, pz1, "coarse_dirt")
    for py in range(-4, 0):
        for px in range(px0 - 1, px1 + 2):
            for pz in range(pz0 - 1, pz1 + 2):
                if px in (px0 - 1, px1 + 1) or pz in (pz0 - 1, pz1 + 1):
                    st.set(px, py, pz, "mud" if (px + py + pz) % 2 == 0 else "coarse_dirt")
                else:
                    st.pop(px, py, pz)
    # Flush closed oak trapdoors at y=-1 (Shot 20 animates them via Waves from="air" -> "base"!)
    for tx in range(px0, px1 + 1):
        for tz in range(pz0, pz1 + 1):
            st.set(tx, -1, tz, "oak_trapdoor")
    # Subtle glow inside deep pit so zombies inside read dimly before closure
    st.set(41, -5, 5, "shroomlight")

    return st


def build_sunrise_street() -> Stage:
    st = Stage(sky="sunset", fog_near=36, fog_far=108)
    st.set_ground(x0=-32, x1=28, z0=-14, z1=22, path_z=(4, 7), path_block="stone_bricks")
    st.fill(-26, -1, 4, -8, -1, 7, "stone_bricks")
    st.fill(-6, -1, 4, 22, -1, 7, "cobblestone")
    st.add_trees([-29, -14, 0, 12, 23], z=-9, h=5)

    # Dawn Cottages with exact Doors at [-23, 0, 1] and [-14, 0, 1] and [-4, 0, 1]
    c1 = build_flower_cottage(st, -26, z0=-3, w=6, d=5, wall="oak_planks", roof="bricks")
    c2 = build_flower_cottage(st, -17, z0=-3, w=6, d=5, wall="white_concrete", roof="spruce_planks")
    c3 = build_flower_cottage(st, -7, z0=-3, w=6, d=5, wall="birch_planks", roof="oak_planks")
    for lx in (-20, -10, 2, 10, 18):
        st.add_lamp(lx, 2, lit=True)

    # Extra morning poppy garlands lining the eastern avenue
    for fx in range(4, 22, 2):
        st.set(fx, -1, 2, "grass_block")
        st.set(fx, 0, 2, "poppy")

    _ = (c1, c2, c3)
    return st


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)

    for sid, st, seed in (
        ("village-day", build_village_day(), 81),
        ("village-night", build_village_night(), 82),
        ("forest-night", build_forest_night(), 83),
        ("sunrise-street", build_sunrise_street(), 84),
    ):
        v = st.build_voxel(sid)
        Stage.write_variant(sets_dir, sid, v, backdrop_seed=seed)

    shot_sets = {}
    for i in range(1, 29):
        sid = f"{i:02d}"
        if i <= 12:
            shot_sets[sid] = "village-day"
        elif i <= 17:
            shot_sets[sid] = "village-night"
        elif i <= 25:
            shot_sets[sid] = "forest-night"
        else:
            shot_sets[sid] = "sunrise-street"

    Stage.write_anchors(
        sets_dir,
        "village-day",
        [f"{i:02d}" for i in range(1, 29)],
        {"kid": [-22.5, 0.0, 5.4], "golem": [-18.0, 0.0, 5.2]},
        shot_sets=shot_sets,
    )
    print(f"wrote 4 isolated multi-zone sets for in-this-town-except-me ({len(shot_sets)} shots)")


if __name__ == "__main__":
    main()
