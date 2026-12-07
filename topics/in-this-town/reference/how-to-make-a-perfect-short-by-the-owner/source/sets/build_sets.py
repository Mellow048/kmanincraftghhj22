#!/usr/bin/env python3
"""
Organic multi-set world builder for `in-this-town-except-me`.
Never builds a ruler-straight village! Uses winding curved paths, buildings on both sides & staggered
heights, open water mirror well basin (`water` surface at y=-1 over deep cobble pool so `waterReflections`
shimmer clearly), sunken muddy pig hollow, multi-angle night plaza, open/closed forest trap pit, and
warm sunrise village doors.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_curved_road(st: Stage, pts: list[tuple[float, float]], width: int = 3, block_a: str = "dirt_path", block_b: str = "cobblestone") -> None:
    """Paint a winding 3-wide village lane through waypoints without any straight ruler look."""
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


def _add_cottages_plains(st: Stage, x0: int, z0: int, w: int = 6, d: int = 5, h: int = 4, wall: str = "oak_planks", trim: str = "oak_log", roof: str = "spruce_planks", door_side: str = "south", door_open: bool = False) -> dict:
    """Custom Minecraft Plains cottage with corner log pillars, cobble foundation, gable roof & door on given side."""
    # Cobble base + plank walls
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
    # Pitched roof ridge
    for rx in range(x0 - 1, x0 + w + 1):
        for rz in range(z0, z0 + d):
            st.set(rx, h, rz, roof)
    if d >= 5:
        for rx in range(x0, x0 + w):
            for rz in range(z0 + 1, z0 + d - 1):
                st.set(rx, h + 1, rz, roof)
    # Windows & doorway
    mx, mz = x0 + w // 2, z0 + d // 2
    if door_side == "south":
        door_at = [mx, 0, z0 + d - 1]
        front = [mx, 0.0, float(z0 + d + 1)]
        st.pop(mx, 0, z0 + d - 1)
        st.pop(mx, 1, z0 + d - 1)
        if not door_open:
            st.set(mx, 0, z0 + d - 1, "oak_door_lower")
            st.set(mx, 1, z0 + d - 1, "oak_door_upper")
        if w >= 5:
            st.set(x0 + 1, 1, z0 + d - 1, "glass")
            st.set(x0 + w - 2, 1, z0 + d - 1, "glass")
        st.set(mx - 1, 1, z0 + d, "lantern")
    elif door_side == "west":
        door_at = [x0, 0, mz]
        front = [float(x0 - 1), 0.0, float(mz)]
        st.pop(x0, 0, mz)
        st.pop(x0, 1, mz)
        if not door_open:
            st.set(x0, 0, mz, "oak_door_lower")
            st.set(x0, 1, mz, "oak_door_upper")
        st.set(x0 - 1, 1, mz - 1, "lantern")
    else:  # east
        door_at = [x0 + w - 1, 0, mz]
        front = [float(x0 + w), 0.0, float(mz)]
        st.pop(x0 + w - 1, 0, mz)
        st.pop(x0 + w - 1, 1, mz)
        if not door_open:
            st.set(x0 + w - 1, 0, mz, "oak_door_lower")
            st.set(x0 + w - 1, 1, mz, "oak_door_upper")
        st.set(x0 + w, 1, mz - 1, "lantern")
    return {"door_at": door_at, "front": front}


def build_village_day(sets_dir: Path) -> None:
    st = Stage(sky="day", fog_near=28, fog_far=104)
    st.set_ground(x0=-34, x1=64, z0=-20, z1=20, top="grass_block", path_z=None)

    # Terraced rolling Plains hills in back (-Z) & meadow flowers/tall trees
    st.fill(-34, 0, -20, 64, 0, -14, "grass_block")
    st.fill(-28, 1, -20, 18, 1, -17, "grass_block")
    st.fill(10, 0, -13, 30, 0, -10, "farmland[moisture=7]")
    for fx in range(11, 29, 2):
        for fz in (-12, -11):
            st.set(fx, 1, fz, "wheat[age=7]")
    st.add_trees([-30, -24, -15, -3, 12, 26, 36, 48, 56], z=-14, h=5)
    # Foreground meadow dressings only (`short_grass`/poppies/dandelions along z=+8..+11 so camera corridor z>=7 stays 100% unobstructed!)
    for fx, fz in [(-26, 10), (-12, 11), (10, 10), (32, 10), (48, 10)]:
        st.set(fx, 0, fz, "short_grass")
        st.set(fx + 1, 0, fz, "poppy" if fx % 2 == 0 else "dandelion")

    # Winding curved main road (west flower curve -> crossroads square -> east fork to well & pig hollow!)
    _add_curved_road(st, [(-28, 6), (-18, 5), (-8, 2), (2, 1), (10, 4), (20, 4), (28, 3), (38, 5), (46, 3)], width=3)
    # Cross-street branching North-South through Town Square (`x=2..5`) & Bakery bend (`x=14..18`)
    _add_curved_road(st, [(3, -9), (3, -2), (3, 7), (4, 12)], width=3, block_a="cobblestone", block_b="dirt_path")

    # Scatter village poppies & dandelions naturally along the curved lanes (NOT straight rows!)
    for px, pz in [(-24, 3), (-21, 8), (-14, 2), (-9, 5), (0, -2), (8, 1), (14, 7), (29, 6), (34, 2)]:
        st.set(px, 0, pz, "poppy" if (px + pz) % 2 == 0 else "dandelion")
        st.set(px + 1, 0, pz + (1 if px % 2 == 0 else -1), "short_grass")

    # --- 1. West Curved Cottages (`x=-26..-10`) staggered on BOTH sides of winding path ---
    _add_cottages_plains(st, -25, -4, w=6, d=5, h=4, wall="oak_planks", roof="spruce_planks", door_side="south")
    _add_cottages_plains(st, -16, -6, w=7, d=5, h=4, wall="white_concrete", roof="oak_planks", door_side="south")
    # South-side smaller garden shed tucked cleanly on left foreground bend (`z=9..12`, behind hook cam!)
    _add_cottages_plains(st, -24, 9, w=5, d=4, h=3, wall="spruce_planks", roof="cobblestone", door_side="south")
    st.add_lamp(-19, 3, lit=True)
    st.add_lamp(-9, 0, lit=True)

    # --- 2. Central Crossroads Town Square & Stalls (`x=-5..10`) ---
    for x in range(-4, 9):
        for z in range(-2, 5):
            st.set(x, -1, z, "cobblestone" if (x + z) % 3 else "stone_bricks")
    # Church / Clock Tower facing EAST onto square (`x=-4..-1, z=-9..-4`)
    ct = st.add_clock_tower(-4, z0=-10, h=9)
    # Market Bakery diagonal on North-East side of square (`x=8..14, z=-7..-2`)
    bak = _add_cottages_plains(st, 8, -7, w=7, d=5, h=4, wall="oak_planks", roof="bricks", door_side="south")
    st.set(10, 0, -1, "oak_planks")
    st.set(11, 0, -1, "oak_planks")
    st.set(12, 0, -1, "barrel")
    st.set(10, 1, -1, "hay_block")
    st.set(9, 0, 5, "oak_log")
    st.set(9, 1, 5, "lantern")
    # Foreground garden bench & flower cart on South-West corner of square (`z=6..8`)
    st.set(-3, 0, 7, "oak_stairs_n")
    st.set(-2, 0, 7, "oak_stairs_n")
    st.set(-1, 0, 7, "flower_pot")

    # --- 3. Open Water Well Mirror Basin (`x=19..27, z=-2..6`) ---
    # Deep open-topped reflection basin (`y=-3` cobble floor, water plane ONLY at `y=-1` across x=21..24, z=0..3)
    # Completely flush stone-brick deck around all 4 edges (top=0.0) & posts ONLY at far back z=-2 so 360 camera never clips!
    for x in range(20, 26):
        for z in range(-1, 5):
            st.set(x, -3, z, "cobblestone")
            st.set(x, -2, z, "air")
            if 21 <= x <= 24 and 0 <= z <= 3:
                st.set(x, -1, z, "water")
            else:
                st.set(x, -1, z, "stone_bricks")
    # Decorative lanterns strictly behind basin on z=-2 (`y=0..2`) — zero obstruction over water or approach lanes
    for wx in (20, 25):
        st.set(wx, 0, -2, "cobblestone")
        st.set(wx, 1, -2, "oak_log")
        st.set(wx, 2, -2, "lantern")

    # --- 4. Muddy Pig Farm Hollow (`x=36..49, z=-4..8`) tucked off curved bend ---
    for x in range(36, 48):
        for z in range(-2, 7):
            is_border = x in (36, 47) or z in (-2, 6)
            if is_border:
                st.set(x, -1, z, "coarse_dirt")
                if not (x in (36, 37) and z in (2, 3)):  # open gate on west corner (`36, 2..3`)
                    is_corner = (x in (36, 47) and z in (-2, 6)) or (x in (36, 41, 47) and z in (-2, 6))
                    st.set(x, 0, z, "oak_log" if is_corner else "oak_slab_bot")
            elif 38 <= x <= 45 and 0 <= z <= 4:
                # Deep sunken pig mud wallow (`y=-1` mud/packed_mud/water puddle!)
                st.set(x, -2, z, "mud")
                st.set(x, -1, z, "mud" if (x + z) % 3 else "packed_mud")
            else:
                st.set(x, -1, z, "coarse_dirt")
    st.set(37, 0, -1, "hay_block")
    st.set(38, 0, -1, "hay_block")
    st.set(37, 1, -1, "lantern")
    st.set(45, 0, -1, "barrel")
    st.set(46, 0, -1, "hay_block")
    st.set(44, 0, 5, "oak_slab_bot")

    Stage.write_variant(sets_dir, "village-day", st.build_voxel("village-day"), backdrop_seed=19)
    return {"bell_at": ct["bell_at"], "bak_door": bak["door_at"]}


def build_village_night(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=18, fog_far=72)
    st.set_ground(x0=-20, x1=36, z0=-18, z1=18, top="grass_block", path_z=None)

    # Matching Town Square + East Dark Pine Escape Trail (`x=14..32`)
    _add_curved_road(st, [(-14, 4), (-4, 2), (4, 3), (12, 4), (22, 3), (32, 5)], width=3, block_a="cobblestone", block_b="mossy_cobblestone")
    _add_curved_road(st, [(3, -10), (3, 1), (3, 9)], width=3, block_a="dirt_path", block_b="cobblestone")

    ct = st.add_clock_tower(-4, z0=-10, h=9)
    _add_cottages_plains(st, 8, -7, w=7, d=5, h=4, wall="oak_planks", roof="bricks", door_side="south")
    _add_cottages_plains(st, -14, -7, w=6, d=5, h=4, wall="spruce_planks", roof="cobblestone", door_side="south")

    # Warm pools of lantern light across night plaza + dark trees flanking back & far east ridge (`z <= -10`)
    st.add_trees([-16, -8, 18, 24, 29, 34], z=-11, h=6)
    for lx, lz in [(-7, -2), (5, -2), (14, -2), (22, -2)]:
        st.add_lamp(lx, lz, lit=True)

    Stage.write_variant(sets_dir, "village-night", st.build_voxel("village-night"), backdrop_seed=44)


def build_forest_sets(sets_dir: Path) -> None:
    def _forest_base(pit_closed: bool) -> Stage:
        st = Stage(sky="night", fog_near=14, fog_far=56)
        st.set_ground(x0=-4, x1=48, z0=-16, z1=16, top="podzol", path_z=None)
        # Organic mossy forest floor & elevated dark ridge
        for fx in range(-4, 48, 2):
            for fz in range(-14, 14, 3):
                if (fx * 7 + fz * 11) % 5 == 0 and not (31 <= fx <= 38 and 1 <= fz <= 7):
                    st.set(fx, -1, fz, "coarse_dirt" if fx % 4 else "grass_block")
        _add_curved_road(st, [(0, 4), (10, 3), (18, 5), (27, 4), (33, 4), (40, 4)], width=3, block_a="coarse_dirt", block_b="podzol")

        # Tall dark spruce pines staggered along winding forest (keeping trunks cleanly outside z=-5..+8 camera/action corridor!)
        for px, pz, h in [(4, -7, 6), (11, -8, 7), (17, -7, 6), (24, -7, 7), (31, -7, 6), (40, -7, 7), (9, 10, 5), (22, 10, 5), (41, 10, 6)]:
            for yy in range(0, h):
                st.set(px, yy, pz, "spruce_log")
            for dx in range(-2, 3):
                for dz in range(-2, 3):
                    if abs(dx) + abs(dz) <= 3:
                        st.set(px + dx, h - 1, pz + dz, "spruce_leaves")
                        if abs(dx) <= 1 and abs(dz) <= 1:
                            st.set(px + dx, h, pz + dz, "spruce_leaves")
            st.set(px, h + 1, pz, "spruce_leaves")

        st.add_lamp(29, -2, lit=True)  # one dim forest lantern post by the north edge of trail bend

        # 3x3 Dug Zombie Pit (`x=34..36, z=3..5, y=-4..-1`)
        for x in range(33, 38):
            for z in range(2, 7):
                in_pit = (34 <= x <= 36) and (3 <= z <= 5)
                if in_pit:
                    st.set(x, -4, z, "cobblestone")
                    for yy in (-3, -2):
                        st.set(x, yy, z, "air")
                    st.set(x, -1, z, "oak_trapdoor" if pit_closed else "air")
                else:
                    for yy in (-4, -3, -2, -1):
                        st.set(x, yy, z, "coarse_dirt" if yy == -1 else "stone")
        return st

    Stage.write_variant(sets_dir, "forest-open", _forest_base(pit_closed=False).build_voxel("forest-open"), backdrop_seed=71)
    Stage.write_variant(sets_dir, "forest-closed", _forest_base(pit_closed=True).build_voxel("forest-closed"), backdrop_seed=71)


def build_sunrise_street(sets_dir: Path) -> list[list[int]]:
    st = Stage(sky="sunset", fog_near=32, fog_far=108)
    st.set_ground(x0=-24, x1=28, z0=-18, z1=18, top="grass_block", path_z=None)

    # Golden sunrise curved street matching the town's layout (winding around staggered open cottages!)
    _add_curved_road(st, [(-22, 6), (-12, 4), (-2, 2), (8, 3), (18, 4), (26, 4)], width=3, block_a="cobblestone", block_b="dirt_path")
    st.add_trees([-18, -8, 12, 22], z=-12, h=5)
    for fx in range(-18, 22, 4):
        st.set(fx, 0, -1 if fx % 2 == 0 else 7, "poppy")
        st.set(fx + 1, 0, 7 if fx % 2 == 0 else -1, "dandelion")

    # 3 staggered Plains cottages with empty doorway slots (`door_open=True`) for animated swinging Doors!
    c1 = _add_cottages_plains(st, -17, -4, w=6, d=5, h=4, wall="oak_planks", roof="spruce_planks", door_side="south", door_open=True)
    c2 = _add_cottages_plains(st, -7, -6, w=7, d=5, h=4, wall="white_concrete", roof="bricks", door_side="south", door_open=True)
    c3 = _add_cottages_plains(st, 4, -5, w=6, d=5, h=4, wall="oak_planks", roof="oak_planks", door_side="south", door_open=True)
    # Restore closed oak_door blocks cleanly into base set (`Doors.tsx` animates `open` keys cleanly on solid door cells!)
    for d in (c1["door_at"], c2["door_at"], c3["door_at"]):
        st.set(d[0], d[1], d[2], "oak_door_lower")
        st.set(d[0], d[1] + 1, d[2], "oak_door_upper")

    st.add_lamp(-10, 1, lit=True)
    st.add_lamp(2, 1, lit=True)
    st.add_lamp(13, 1, lit=True)

    Stage.write_variant(sets_dir, "sunrise-street", st.build_voxel("sunrise-street"), backdrop_seed=91)
    return [c1["door_at"], c2["door_at"], c3["door_at"]]


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)

    meta = build_village_day(sets_dir)
    build_village_night(sets_dir)
    build_forest_sets(sets_dir)
    doors = build_sunrise_street(sets_dir)

    shot_sets = {
        **{f"{i:02d}": "village-day" for i in range(1, 18)},
        **{f"{i:02d}": "village-night" for i in range(18, 25)},
        "25": "forest-open",
        "26": "forest-open",
        **{f"{i:02d}": "forest-closed" for i in range(27, 33)},
        **{f"{i:02d}": "sunrise-street" for i in range(33, 36)},
    }
    Stage.write_anchors(
        sets_dir,
        "village-day",
        [f"{i:02d}" for i in range(1, 36)],
        {"kid": [-22.0, 0.0, 5.5], "golem": [-16.0, 0.0, 5.2]},
        shot_sets=shot_sets,
    )
    spots = {
        "bell_at": meta["bell_at"],
        "bak_door": meta["bak_door"],
        "sunrise_doors": doors,
        "pit_cells": [[x, -1, z, 18 + ((x + z) % 3) * 3] for x in range(34, 37) for z in range(3, 6)],
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print("built 5 organic multi-zone sets + wrote spots.json")


if __name__ == "__main__":
    main()
