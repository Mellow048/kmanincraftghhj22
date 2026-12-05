#!/usr/bin/env python3
"""
Procedural sets for `the-player-who-boxed-everyone-in` (Server Lore):
  - smp-day  (01..08): Bright sunlit SMP Village with wide-clearance Zone 1 (West Quarry + Chest + U-dirt walls)
    and Zone 2 (Central Spawn Plaza + Lantern perimeter).
  - irl-room (09..12): Wide open-front cozy dark bedroom with glowing monitor desk, broken keyboard gap,
    bed, bookshelf, window looking out to moonlit oak trees, and open east doorway.
  - smp-dusk (13..15): Sunset SMP with Zone 3 (South Trail + Skeleton ambush) and Zone 4 (Intact Lakeside Cabin).
  - smp-after (16..26): Zone 4B (Burned Cabin Crater w/ campfires), Zone 5 (Quarry Clue Cage w/ 3 skeletons),
    and Zone 6 (Wide North Sanctuary Safe Fort & Courtyard).
"""
from __future__ import annotations

import json
from pathlib import Path

SETS_DIR = Path(__file__).resolve().parent

PALETTE = {
    "gr": "grass_block",
    "dr": "dirt",
    "dp": "dirt_path",
    "cb": "cobblestone",
    "sb": "stone_bricks",
    "pa": "polished_andesite",
    "op": "oak_planks",
    "ol": "oak_log",
    "sp": "spruce_planks",
    "sl": "spruce_log",
    "dk": "dark_oak_planks",
    "wc": "white_concrete",
    "bc": "black_concrete",
    "rw": "red_wool",
    "ww": "white_wool",
    "bg": "blue_stained_glass",
    "gl": "glass",
    "sn": "sea_lantern",
    "lt": "lantern",
    "cf": "campfire",
    "bk": "bookshelf",
    "br": "barrel",
    "rl": "redstone_lamp",
    "io": "iron_ore",
    "co": "coal_ore",
    "lv": "oak_leaves",
    "po": "poppy",
    "dn": "dandelion",
    "wt": "water",
    "nr": "netherrack",
    "qb": "quartz_block",
    "au": "gold_block",
    "ct": "cyan_terracotta",
    "mg": "magma_block",
}


class OpBuilder:
    def __init__(self) -> None:
        self.grid: dict[tuple[int, int, int], str] = {}

    def box(self, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int, pal: str) -> None:
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1):
                for x in range(x0, x1 + 1):
                    self.grid[(x, y, z)] = pal

    def set(self, x: int, y: int, z: int, pal: str) -> None:
        self.grid[(x, y, z)] = pal

    def pop(self, x: int, y: int, z: int) -> None:
        self.grid.pop((x, y, z), None)

    def to_ops(self) -> list[dict]:
        return [{"op": "block", "at": [x, y, z], "block": p} for (x, y, z), p in sorted(self.grid.items())]

    def used_palette(self) -> dict[str, str]:
        used = set(self.grid.values())
        return {k: PALETTE[k] for k in sorted(used)}


def add_oak_tree(b: OpBuilder, tx: int, tz: int, h: int = 5) -> None:
    for y in range(0, h):
        b.set(tx, y, tz, "ol")
    b.box(tx - 2, h - 1, tz - 2, tx + 2, h, tz + 2, "lv")
    b.box(tx - 1, h + 1, tz - 1, tx + 1, h + 1, tz + 1, "lv")
    b.set(tx, h + 2, tz, "lv")


def add_cottage(b: OpBuilder, x0: int, z0: int, x1: int, z1: int, h: int = 4, door_face: str = "west", burned: bool = False) -> None:
    b.box(x0, -1, z0, x1, -1, z1, "cb" if burned else "op")
    wall_p = "cb" if burned else "op"
    trim_p = "nr" if burned else "sl"
    for y in range(0, h):
        for x in range(x0, x1 + 1):
            if burned and ((x + y) % 3 == 0) and y >= 1:
                continue
            b.set(x, y, z0, trim_p if y == 0 else wall_p)
            b.set(x, y, z1, trim_p if y == 0 else wall_p)
        for z in range(z0, z1 + 1):
            if burned and ((z + y) % 3 == 0) and y >= 1:
                continue
            b.set(x0, y, z, trim_p if y == 0 else wall_p)
            b.set(x1, y, z, trim_p if y == 0 else wall_p)
    for cx in (x0, x1):
        for cz in (z0, z1):
            top = h - 1 if burned else h
            b.box(cx, 0, cz, cx, top, cz, "cb" if burned else "ol")
    if not burned:
        b.box(x0, h, z0, x1, h, z1, "sp")
        b.box(x0 + 1, h + 1, z0 + 1, x1 - 1, h + 1, z1 - 1, "dk")
    else:
        mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
        b.set(mx, 0, mz, "cf")
        b.set(mx - 1, 0, mz + 1, "cf")
        b.set(mx + 1, 0, mz - 1, "nr")
        b.set(mx, 0, mz - 1, "mg")
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    if door_face == "west":
        for y in (0, 1, 2):
            for z in (mz - 1, mz):
                b.pop(x0, y, z)
        if not burned:
            b.set(x0 - 1, 1, mz - 2, "lt")
            b.set(x0 - 1, 1, mz + 1, "lt")
            b.set(x0, 2, z0 + 1, "gl")
            b.set(x0, 2, z1 - 1, "gl")
    elif door_face == "south":
        for y in (0, 1, 2):
            for x in (mx - 1, mx):
                b.pop(x, y, z1)
        if not burned:
            b.set(mx - 2, 1, z1 + 1, "lt")
            b.set(mx + 1, 1, z1 + 1, "lt")
            b.set(x0 + 1, 2, z1, "gl")
            b.set(x1 - 1, 2, z1, "gl")


def build_overworld_town(set_id: str, sky_preset: str, burned_cabin: bool = False, build_stage: bool = False) -> dict:
    b = OpBuilder()
    b.box(-40, -1, -40, 40, -1, 40, "gr")

    # Wide Central Paths
    b.box(-2, -1, -24, 2, -1, 32, "dp")
    b.box(-18, -1, 1, 16, -1, 4, "dp")

    # Perimeter Forest Trees ONLY (all >= 26m away from center action paths so zero camera hits!)
    trees = [
        (-30, -24, 6), (-30, -6, 5), (-30, 14, 6), (-28, 28, 5),
        (28, -26, 6), (30, -10, 5), (29, 24, 6), (26, 34, 5),
        (-20, 32, 5), (20, -32, 5), (-22, -32, 6),
    ]
    for tx, tz, th in trees:
        add_oak_tree(b, tx, tz, th)

    # ZONE 1 (01..02): West Quarry & Chest Station (x=-18..-9, z=3..11)
    b.box(-18, -1, 3, -9, -1, 11, "cb")
    b.box(-18, 0, 2, -10, 3, 2, "sb")
    b.box(-18, 0, 2, -18, 3, 9, "cb")
    b.set(-15, 1, 3, "io")
    b.set(-13, 2, 3, "co")
    # Chest at (-13, 0, 5) drawn by Chest.tsx (`chests`); barrel beside it at (-11, 0, 5)
    b.set(-11, 0, 5, "br")
    b.set(-16, 0, 4, "lt")
    if build_stage:
        # Animated open-front U dirt box around Kai [-15..-11, z=4..7] revealed block-by-block via `waves`
        b.box(-15, 0, 4, -15, 1, 7, "dr")
        b.box(-11, 0, 4, -11, 1, 7, "dr")
        b.box(-15, 0, 4, -11, 1, 4, "dr")
        b.box(-15, 2, 4, -11, 2, 6, "dr")

    # ZONE 2 (03..08): Wide Central Spawn Plaza (-7..7, z=-5..8 — perimeter lanterns OUT of actor lane!)
    b.box(-7, -1, -5, 7, -1, 8, "pa")
    b.box(-1, -1, -1, 1, -1, 1, "sb")
    b.set(0, -1, 0, "wt")
    b.set(0, 0, 0, "lt")
    for lx, lz in ((-7, -5), (7, -5), (-7, 8), (7, 8)):
        b.set(lx, 0, lz, "ol")
        b.set(lx, 1, lz, "lt")
    for fx, fz in ((-6, 6), (-5, 7), (5, -4), (6, -3)):
        b.set(fx, 0, fz, "po" if (fx + fz) % 2 == 0 else "dn")
    if build_stage:
        # Shot 04 fortress tease columns & golden trim behind Owner (x=1..5, z=-3..-1)
        for bx in range(1, 6):
            b.set(bx, 0, -2, "sb")
            b.set(bx, 1, -2, "op")
            b.set(bx, 2, -2, "au" if bx in (1, 3, 5) else "qb")
        b.box(1, 0, -3, 1, 3, -3, "ol")
        b.box(5, 0, -3, 5, 3, -3, "ol")
        b.set(1, 3, -2, "lt")
        b.set(5, 3, -2, "lt")

    # Flanking Town Cottages pushed further back behind plaza so cameras at z=2..12 never hit them
    add_cottage(b, -14, -13, -8, -7, h=4, door_face="south")
    add_cottage(b, 8, -13, 14, -7, h=4, door_face="south")

    # ZONE 3 (05 & 13..14 in smp-dusk): Dusk Trail & Chest (x=-7..6, z=-22..-11)
    b.box(-7, -1, -22, 6, -1, -11, "cb")
    b.box(-7, 0, -22, -7, 3, -15, "ol")
    b.set(1, 0, -19, "br")  # beside chest at (-1, 0, -19)
    b.set(-5, 0, -18, "lt")
    if build_stage:
        # Dusk Kai mud trap U-box around chest (-1,0,-19) + Shot 14 defensive N-S shield wall [0, 0..1, -19..-16]
        b.box(-3, 0, -20, -3, 1, -17, "dr")
        b.box(0, 0, -20, 0, 1, -16, "dr")
        b.box(-3, 0, -20, 0, 1, -20, "dr")
        b.box(-3, 2, -20, 0, 2, -18, "dr")

    # ZONE 4 / 4B (15 intact, 16..18 burned): East Lakeside Cottage (x=14..21, z=3..10) + Lake (x=23..32, z=1..14)
    b.box(23, -1, 1, 32, -1, 14, "wt")
    b.box(20, -1, 4, 23, -1, 8, "op")
    add_cottage(b, 14, 3, 21, 10, h=4, door_face="west", burned=burned_cabin)

    # ZONE 5 (19..21 in smp-after): Twilight Quarry Clue Cage (x=-27..-17, z=-24..-13 — clear of plaza cottages!)
    b.box(-27, -1, -24, -17, -1, -13, "sb")
    b.box(-27, 0, -25, -17, 3, -25, "cb")
    b.set(-24, 1, -24, "io")
    b.set(-21, 1, -24, "co")
    b.set(-18, 0, -16, "lt")
    # Spacious open-front dirt+stone cage at z=-23..-18, walls at x=-26 and x=-18
    b.box(-26, 0, -23, -18, 1, -23, "dr")
    b.box(-26, 2, -23, -18, 2, -23, "cb")
    b.box(-26, 0, -23, -26, 1, -18, "dr")
    b.box(-18, 0, -23, -18, 1, -18, "dr")

    # ZONE 6 (22..26 in smp-after): Wide Sunlit Sanctuary Safe Fort & Courtyard (x=-8..10, z=16..35)
    b.box(-8, -1, 16, 10, -1, 35, "pa")
    b.box(-1, -1, 16, 3, -1, 28, "dp")
    # Glowing lantern posts well outside walking zone (x=-6 and x=8)
    for z in (18, 22, 26):
        b.set(-6, 0, z, "ol")
        b.set(-6, 1, z, "rl")
        b.set(-6, 2, z, "lt")
        b.set(8, 0, z, "ol")
        b.set(8, 1, z, "rl")
        b.set(8, 2, z, "lt")
    # Grand Sanctuary Fort pushed to z=29..35 so camera courtyard z=16..28 stays completely clear!
    b.box(-5, -1, 29, 7, -1, 35, "op")
    for y in range(0, 5):
        for x in range(-5, 8):
            b.set(x, y, 35, "sb" if y == 0 else "qb" if y == 3 else "op")
            b.set(x, y, 29, "sb" if y == 0 else "rl" if (y == 3 and x in (-3, 5)) else "op")
        for z in range(29, 36):
            b.set(-5, y, z, "sb" if y == 0 else "op")
            b.set(7, y, z, "sb" if y == 0 else "op")
    for cx in (-5, 7):
        for cz in (29, 35):
            b.box(cx, 0, cz, cx, 6, cz, "ol")
            b.set(cx, 7, cz, "lt")
    b.box(-5, 5, 29, 7, 5, 35, "sp")
    b.box(-3, 6, 30, 5, 6, 34, "au")
    for y in (0, 1, 2, 3):
        for x in (0, 1, 2):
            b.pop(x, y, 29)
    b.set(-1, 1, 28, "lt")
    b.set(3, 1, 28, "lt")
    for fx in (-3, -2, 4, 5):
        b.set(fx, 0, 28, "po" if fx % 2 == 0 else "dn")

    cams = [
        {"id": "wide", "position": [0.0, 2.5, 12.0], "lookAt": [0.0, 1.1, 0.0], "fov": 48},
        {"id": "close", "position": [-11.5, 1.5, 10.5], "lookAt": [-13.0, 1.0, 6.0], "fov": 40},
    ]
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": b.used_palette(),
        "ops": b.to_ops(),
        "sky": {
            "preset": sky_preset,
            "fogNear": 28 if sky_preset == "day" else 22,
            "fogFar": 95 if sky_preset == "day" else 75,
        },
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": cams,
    }


def build_irl_bedroom(set_id: str = "irl-room") -> dict:
    """Open-front & open-east-side cozy dark IRL bedroom so south/east cameras NEVER clip walls."""
    b = OpBuilder()
    b.box(-28, -1, -28, 28, -1, 28, "gr")
    # Night oak trees behind the north window (z = -14..-18)
    for tx, tz, th in ((-6, -15, 5), (0, -16, 6), (7, -15, 5), (-12, -10, 5), (12, -10, 5)):
        add_oak_tree(b, tx, tz, th)

    # Dark wood floor (x=-6..7, z=-6..5) & moody slate/spruce walls
    b.box(-6, -1, -6, 7, -1, 5, "dk")
    for y in range(0, 5):
        for x in range(-6, 8):
            b.set(x, y, -6, "sb" if y > 0 else "sp")
        for z in range(-6, 6):
            b.set(-6, y, z, "sb" if y > 0 else "sp")

    # Window on north back wall (-1..1, y=2..3) showing moonlit trees outside
    for wx in (-1, 0, 1):
        for wy in (2, 3):
            b.set(wx, wy, -6, "gl")

    # Clean PC Desk at x=-1..2, z=-4 (`DeskComputer` renders on top at y=1.0!)
    b.box(-1, 0, -4, 2, 0, -4, "sp")
    b.set(-1, 1, -4, "lt")  # warm bedside desk lamp

    # Bookshelf & Red Bed along west wall
    b.box(-5, 0, -5, -5, 2, -3, "bk")
    b.box(-5, 0, 0, -3, 0, 2, "rw")
    b.set(-5, 0, 0, "ww")

    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": b.used_palette(),
        "ops": b.to_ops(),
        "sky": {"preset": "night", "fogNear": 20, "fogFar": 70},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": [
            {"id": "wide", "position": [3.2, 2.0, 2.8], "lookAt": [-0.5, 1.0, -3.2], "fov": 46},
            {"id": "close", "position": [1.8, 1.5, 0.2], "lookAt": [-0.2, 1.1, -3.4], "fov": 40},
        ],
    }


def main() -> None:
    specs = [
        ("smp-day", build_overworld_town("smp-day", "day", burned_cabin=False)),
        ("smp-builds", build_overworld_town("smp-builds", "day", burned_cabin=False, build_stage=True)),
        ("irl-room", build_irl_bedroom("irl-room")),
        ("smp-dusk", build_overworld_town("smp-dusk", "sunset", burned_cabin=False)),
        ("smp-after", build_overworld_town("smp-after", "day", burned_cabin=True)),
    ]
    bd = {"radius": 170, "hills": 6, "mountains": 26, "trees": 0.46, "carry": 22, "clouds": False, "seed": 11}
    for sid, data in specs:
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        bp = SETS_DIR / f"{sid}.backdrop.json"
        bp.write_text(json.dumps(bd, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name} ({len(data['ops'])} ops) + {bp.name}")

    shot_sets = {}
    for i in range(1, 27):
        if i <= 4 or (6 <= i <= 8):
            shot_sets[f"{i:02d}"] = "smp-day"
        elif i == 5:
            shot_sets[f"{i:02d}"] = "smp-dusk"
        elif i <= 12:
            shot_sets[f"{i:02d}"] = "irl-room"
        elif i <= 15:
            shot_sets[f"{i:02d}"] = "smp-dusk"
        else:
            shot_sets[f"{i:02d}"] = "smp-after"

    anchors = {
        "defaultSet": "smp-day",
        "defaultCamera": "wide",
        "shotSets": shot_sets,
        "spots": {
            "quarry-chest": [-13.0, 0.0, 5.0],
            "plaza-center": [0.0, 0.0, 2.0],
            "irl-desk": [-0.3, 0.0, -2.5],
            "trail-chest": [-1.0, 0.0, -19.0],
            "cabin-door": [12.0, 0.0, 6.5],
            "clue-cage": [-22.0, 0.0, -20.5],
            "fort-court": [1.0, 0.0, 22.0],
        },
        "cameras": {
            "wide": {"pos": [0.0, 2.5, 12.0], "look": [0.0, 1.1, 0.0], "fov": 48},
            "close": {"pos": [-11.5, 1.5, 10.5], "look": [-13.0, 1.0, 6.0], "fov": 40},
        },
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote anchors.json (26 shots across 4 sets)")


if __name__ == "__main__":
    main()
