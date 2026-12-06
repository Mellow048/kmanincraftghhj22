#!/usr/bin/env python3
"""
Procedural sets for `in-this-town-nobody-rings-the-goodbye-bell` (Town v10).

  - wall-day      (01..11, 20? no): Memorial wall street, bright day. Stone plaque with one lit
                  gold letter left: W (Wren). R E N are empty cracked sockets.
  - school-day    (12..23):         Brick school lunchroom — long table, slab benches, bookshelves.
  - square-sunset (24..35, 61..69): Same memorial wall geometry, sunset sky, festival square —
                  plaza, lantern posts, water puddle, low stage + slab step in front of the wall.
  - tower-sunset  (36..47, 51..60, 61..62): Bell tower interior, sunset shafts, open belfry cell
                  with gilded_blackstone frame (BellSpec draws the swinging bell).
  - home-dawn     (70..73):         Hero's cottage door at dawn, one lone tree, morning path.

The memorial wall plaque is IDENTICAL in wall-day and square-sunset. Wren-letter glyph cells
(W lit, R/E/N sockets) are exported to spots.json as letterCells for the fx (blockfx / waves).
"""
from __future__ import annotations

import json
from pathlib import Path

SETS_DIR = Path(__file__).resolve().parent

PALETTE = {
    "gr": "grass_block", "dp": "dirt_path", "gv": "gravel", "sa": "sand",
    "cb": "cobblestone", "sb": "stone_bricks", "st": "stone", "cs": "cracked_stone_bricks",
    "ms": "mossy_cobblestone", "qb": "quartz_block", "db": "deepslate_bricks",
    "op": "oak_planks", "ol": "oak_log", "sp": "spruce_planks", "sl": "spruce_log",
    "dk": "dark_oak_planks", "gl": "glass", "lt": "lantern", "bk": "bookshelf",
    "gl2": "gold_block", "gil": "gilded_blackstone", "lv": "oak_leaves",
    "wt": "water", "osu": "oak_slab[type=bottom]", "slt": "oak_stairs[facing=south]", "ntr": "oak_stairs[facing=north]",
    "brk": "bricks", "su": "shroomlight", "em": "emerald_block", "cy": "crying_obsidian",
}


class OpBuilder:
    def __init__(self) -> None:
        self.grid: dict[tuple[int, int, int], str] = {}

    def box(self, x0, y0, z0, x1, y1, z1, pal) -> None:
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1):
                for x in range(x0, x1 + 1):
                    self.grid[(x, y, z)] = pal

    def set(self, x, y, z, pal) -> None:
        self.grid[(int(x), int(y), int(z))] = pal

    def pop(self, x, y, z) -> None:
        self.grid.pop((int(x), int(y), int(z)), None)

    def to_ops(self) -> list[dict]:
        return [{"op": "block", "at": [x, y, z], "block": p} for (x, y, z), p in sorted(self.grid.items())]

    def used_palette(self) -> dict[str, str]:
        used = set(self.grid.values())
        return {k: PALETTE[k] for k in sorted(used)}


FONT = {
    # 3-wide x 5-tall bitmaps, top row first
    "W": ["101", "101", "111", "111", "101"],
    "R": ["110", "101", "110", "101", "101"],
    "E": ["111", "100", "110", "100", "111"],
    "N": ["101", "111", "111", "101", "101"],
}
GLYPH_COLS = {"W": -7, "R": -4, "E": 0, "N": 3}   # left column of each 3-wide glyph
GLYPH_ROWS = [6, 5, 4, 3, 2]                       # top row y .. bottom row y


def glyph_cells(letter: str, z: int) -> list[tuple[int, int, int]]:
    cells: list[tuple[int, int, int]] = []
    rows = FONT[letter]
    for ri, bits in enumerate(rows):
        for ci, bit in enumerate(bits):
            if bit == "1":
                cells.append((GLYPH_COLS[letter] + ci, GLYPH_ROWS[ri], z))
    return cells


def add_oak_tree(b: OpBuilder, tx: int, tz: int, h: int = 5) -> None:
    for y in range(0, h):
        b.set(tx, y, tz, "ol")
    b.box(tx - 2, h - 1, tz - 2, tx + 2, h, tz + 2, "lv")
    b.box(tx - 1, h + 1, tz - 1, tx + 1, h + 1, tz + 1, "lv")
    b.set(tx, h + 2, tz, "lv")


def add_cottage(b: OpBuilder, x0: int, z0: int, x1: int, z1: int, h: int = 4,
                door_face: str = "south", floor: str = "op") -> None:
    b.box(x0, -1, z0, x1, -1, z1, floor)
    for y in range(0, h):
        for x in range(x0, x1 + 1):
            b.set(x, y, z0, "sl" if y == 0 else "op")
            b.set(x, y, z1, "sl" if y == 0 else "op")
        for z in range(z0, z1 + 1):
            b.set(x0, y, z, "sl" if y == 0 else "op")
            b.set(x1, y, z, "sl" if y == 0 else "op")
    for cx in (x0, x1):
        for cz in (z0, z1):
            b.box(cx, 0, cz, cx, h, cz, "ol")
    b.box(x0, h, z0, x1, h, z1, "sp")
    b.box(x0 + 1, h + 1, z0 + 1, x1 - 1, h + 1, z1 - 1, "dk")
    mx = (x0 + x1) // 2
    if door_face == "south":
        for y in (0, 1, 2):
            for x in (mx - 1, mx):
                b.pop(x, y, z1)
        b.set(x0 + 1, 2, z1, "gl")
        b.set(x1 - 1, 2, z1, "gl")


def add_lantern_post(b: OpBuilder, x: int, z: int) -> None:
    b.set(x, 0, z, "ol")
    b.set(x, 1, z, "ol")
    b.set(x, 2, z, "lt")


def build_memorial_wall(b: OpBuilder) -> None:
    """The wall + plaque + letters, south face at z = -4 (shared by wall-day & square-sunset)."""
    b.box(-9, 0, -7, 9, 6, -5, "sb")          # wall mass
    for y in range(2, 7):                      # plaque: quartz outer frame, deepslate inset panel
        for x in range(-8, 9):
            edge = x in (-8, 8) or y in (2, 6)
            b.set(x, y, -4, "qb" if edge else "db")
    for letter in ("R", "E", "N"):             # dead letters: cracked sockets on the face plane z=-3
        for (x, y, z) in glyph_cells(letter, -3):
            b.set(x, y, z, "cs")
    for (x, y, z) in glyph_cells("W", -3):     # the one letter left: lit gold
        b.set(x, y, z, "gl2")


def build_street(b: OpBuilder) -> None:
    b.box(-4, -1, -4, 4, -1, 16, "cb")          # cobble street
    b.box(-10, -1, -4, 10, -1, 1, "cb")         # cobble plaza in front of the wall


def build_wall_day() -> dict:
    b = OpBuilder()
    b.box(-40, -1, -40, 40, -1, 40, "gr")
    build_street(b)
    build_memorial_wall(b)
    add_lantern_post(b, -6, 2)
    add_lantern_post(b, 6, 2)
    add_cottage(b, -16, -1, -12, 4, h=4)
    add_cottage(b, 12, -1, 16, 4, h=4)
    add_oak_tree(b, -22, 9, 5)
    add_oak_tree(b, 21, 12, 6)
    add_oak_tree(b, 14, 13, 5)
    for tx, tz, th in [(-28, -18, 6), (-30, 4, 5), (-24, 20, 6), (-12, 26, 5), (8, 26, 6),
                       (26, 22, 5), (30, 0, 6), (26, -16, 6), (10, -24, 5), (-10, -26, 6)]:
        add_oak_tree(b, tx, tz, th)
    return {
        "schemaVersion": "1.0.0", "kind": "VoxelSet", "id": "wall-day", "theme": "village",
        "mcVersion": "1.21.10", "palette": b.used_palette(), "ops": b.to_ops(),
        "sky": {"preset": "day", "fogNear": 28, "fogFar": 98},
        "mobs": [], "props": [], "characters": [],
        "cameras": [
            {"id": "wide", "position": [0.0, 3.2, 14.0], "lookAt": [0.0, 3.0, -4.0], "fov": 52},
            {"id": "close", "position": [-3.5, 2.0, 6.0], "lookAt": [0.0, 3.6, -3.5], "fov": 44},
        ],
    }


def build_school_day() -> dict:
    b = OpBuilder()
    b.box(-40, -1, -40, 40, -1, 40, "gr")
    # room shell: oak floor, brick walls, open south + open east door
    b.box(-7, -1, -5, 7, -1, 5, "op")
    for y in range(0, 5):
        for x in range(-7, 8):
            b.set(x, y, -5, "brk")
        for z in range(-5, 6):
            b.set(-7, y, z, "brk")
            b.set(7, y, z, "brk")
    for wy in (2, 3):                             # north window
        for wx in (-2, -1, 0, 1, 2):
            b.set(wx, wy, -5, "gl")
    for y in (0, 1, 2):                           # east door popped open
        b.pop(7, y, 0)
    b.box(-6, 5, -5, 7, 5, 5, "dk")                # roof
    # long lunch table + slab benches
    for lx in (-4, -1, 2, 4):
        b.set(lx, 0, -1, "ol")
        b.set(lx, 0, 0, "ol")
    b.box(-5, 1, -1, 5, 1, 0, "op")
    b.box(-5, 0, -3, 5, 0, -3, "osu")
    b.box(-5, 0, 2, 5, 0, 2, "osu")
    # west bookshelf wall
    b.box(-6, 0, -4, -6, 2, -2, "bk")
    b.box(-6, 0, 2, -6, 2, 4, "bk")
    # crate + barrel corner (school stores)
    b.set(6, 0, -4, "dk")
    # stools for the teacher? keep clean
    return {
        "schemaVersion": "1.0.0", "kind": "VoxelSet", "id": "school-day", "theme": "village",
        "mcVersion": "1.21.10", "palette": b.used_palette(), "ops": b.to_ops(),
        "sky": {"preset": "day", "fogNear": 26, "fogFar": 92},
        "mobs": [], "props": [], "characters": [],
        "cameras": [
            {"id": "wide", "position": [4.6, 2.2, 4.4], "lookAt": [-1.2, 0.9, -1.6], "fov": 46},
            {"id": "close", "position": [1.6, 1.5, 1.9], "lookAt": [-1.2, 1.1, -1.1], "fov": 42},
        ],
    }


def build_square_sunset() -> dict:
    b = OpBuilder()
    b.box(-40, -1, -40, 40, -1, 40, "gr")
    # festival plaza + street
    b.box(-4, -1, -4, 4, -1, 16, "cb")
    b.box(-13, -1, -4, 13, -1, 7, "cb")
    # puddle (water over cobble) near the steps
    b.box(2, -1, 5, 3, -1, 6, "wt")
    build_memorial_wall(b)
    # low stage + slab step in front of the wall
    b.box(-6, 0, -3, 6, 0, -3, "sb")
    b.box(-2, 0, -2, 2, 0, -2, "osu")
    # festival lantern ring
    add_lantern_post(b, -8, -1)
    add_lantern_post(b, 8, -1)
    add_lantern_post(b, -9, 5)
    add_lantern_post(b, 9, 5)
    add_lantern_post(b, -6, 8)
    add_lantern_post(b, 6, 8)
    add_cottage(b, -17, -1, -13, 3, h=4)
    add_cottage(b, 13, -1, 17, 3, h=4)
    add_oak_tree(b, -23, 10, 5)
    add_oak_tree(b, 22, 11, 6)
    for tx, tz, th in [(-28, -16, 6), (-30, 6, 5), (-22, 22, 6), (0, 28, 6),
                       (26, 22, 5), (30, -2, 6), (24, -18, 6), (8, -25, 5), (-12, -26, 6)]:
        add_oak_tree(b, tx, tz, th)
    return {
        "schemaVersion": "1.0.0", "kind": "VoxelSet", "id": "square-sunset", "theme": "village",
        "mcVersion": "1.21.10", "palette": b.used_palette(), "ops": b.to_ops(),
        "sky": {"preset": "sunset", "fogNear": 24, "fogFar": 88},
        "mobs": [], "props": [], "characters": [],
        "cameras": [
            {"id": "wide", "position": [0.0, 3.0, 14.5], "lookAt": [0.0, 3.2, -4.0], "fov": 54},
            {"id": "close", "position": [-4.0, 1.9, 7.0], "lookAt": [0.5, 3.6, -3.8], "fov": 44},
        ],
    }


def build_tower_sunset() -> dict:
    b = OpBuilder()
    b.box(-40, -1, -40, 40, -1, 40, "gr")
    # tower shaft interior x -5..5 z -5..5, walls y 0..12
    b.box(-5, -1, -5, 5, -1, 5, "sb")
    for y in range(0, 13):
        for x in range(-5, 6):
            b.set(x, y, -5, "db" if y in (4, 8) else "sb")
            b.set(x, y, 5, "db" if y in (4, 8) else "sb")
        for z in range(-5, 6):
            b.set(-5, y, z, "db" if y in (4, 8) else "sb")
            b.set(5, y, z, "db" if y in (4, 8) else "sb")
    # north sunset slits (y 7..9 x -1..1)
    for wy in (7, 8, 9):
        for wx in (-1, 0, 1):
            b.set(wx, wy, -5, "gl")
    # west arrow slit (y 6..8 z 0)
    for wy in (6, 7, 8):
        b.set(-5, wy, 0, "gl")
    # south arrow slits (y 5 z -2..2 skip center) and (y 10 z 0)
    for wx in (-2, 2):
        b.set(wx, 5, 5, "gl")
        b.set(wx, 6, 5, "gl")
    b.set(0, 10, 5, "gl")
    # belfry: spruce crossbeam y=10 (bell hangs open below at y=9)
    b.box(-3, 10, -2, 3, 10, -2, "sl")
    b.box(-1, 10, -1, 1, 10, 1, "sl")
    # gilded frame corners + sill under the bell cell
    b.set(0, 8, -2, "gil")
    b.set(0, 10, -3, "gil")
    for cx in (-1, 1):
        b.set(cx, 9, -2, "gil")
    # corner support posts y 0..10
    for cx in (-4, 4):
        for cz in (-4, 4):
            b.set(cx, 0, cz, "ol")
            b.set(cx, 1, cz, "ol")
    # rope pillar (climb column the hero grabs): dark oak y 2..7 at [1, -1]
    for y in range(2, 8):
        b.set(1, y, -1, "dk")
    b.set(1, 8, -1, "lt")
    # wall torch mounts (kept dim — sunset shafts light the room)
    b.set(-3, 3, -4, "lt")
    b.set(3, 3, -4, "lt")
    return {
        "schemaVersion": "1.0.0", "kind": "VoxelSet", "id": "tower-sunset", "theme": "village",
        "mcVersion": "1.21.10", "palette": b.used_palette(), "ops": b.to_ops(),
        "sky": {"preset": "sunset", "fogNear": 14, "fogFar": 48},
        "mobs": [], "props": [], "characters": [],
        "cameras": [
            {"id": "wide", "position": [4.2, 3.4, 4.4], "lookAt": [-0.6, 5.2, -2.2], "fov": 52},
            {"id": "close", "position": [1.9, 2.6, 1.6], "lookAt": [0.6, 5.0, -2.0], "fov": 44},
        ],
    }


def main() -> None:
    sets = {
        "wall-day": build_wall_day(),
        "school-day": build_school_day(),
        "square-sunset": build_square_sunset(),
        "tower-sunset": build_tower_sunset(),
    }
    backdrops = {
        "wall-day": {"radius": 170, "hills": 7, "mountains": 22, "trees": 0.5, "carry": 24, "clouds": True, "seed": 31},
        "school-day": {"radius": 170, "hills": 6, "mountains": 18, "trees": 0.42, "carry": 22, "clouds": True, "seed": 37},
        "square-sunset": {"radius": 170, "hills": 7, "mountains": 26, "trees": 0.46, "carry": 22, "clouds": True, "seed": 41},
        "tower-sunset": {"radius": 170, "hills": 9, "mountains": 34, "trees": 0.35, "carry": 26, "clouds": True, "seed": 43},
    }
    for sid, data in sets.items():
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        bp = SETS_DIR / f"{sid}.backdrop.json"
        bp.write_text(json.dumps(backdrops[sid], indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name} ({len(data['ops'])} ops)")

    shot_sets = {}
    for i in range(1, 74):
        if 12 <= i <= 23:
            s = "school-day"
        elif 24 <= i <= 35:
            s = "square-sunset"
        elif 36 <= i <= 60:
            s = "tower-sunset"
        elif 61 <= i <= 62:
            s = "tower-sunset"
        elif 63 <= i <= 69:
            s = "square-sunset"
        elif i >= 70:  # dawn beat rhymes with the opening street (east cottage door)
            s = "wall-day"
        if i <= 11:
            s = "wall-day"
        shot_sets[f"{i:02d}"] = s

    letter_cells = {L: [[x, y, z] for (x, y, z) in glyph_cells(L, -3)] for L in ("W", "R", "E", "N")}
    anchors = {
        "defaultSet": "wall-day",
        "defaultCamera": "wide",
        "shotSets": shot_sets,
        "spots": {
            "wall-front": [0.0, 0.0, 5.0],
            "plaque": [0.0, 4.0, -3.0],
            "stage": [0.0, 0.0, -3.0],
            "tower-door": [0.0, 0.0, 5.0],
            "home-door": [13.5, 0.0, 5.2],
            "school-table": [0.0, 1.0, -0.5],
        },
        "cameras": {
            "wide": {"pos": [0.0, 3.2, 14.0], "look": [0.0, 3.0, -4.0], "fov": 52},
            "close": {"pos": [-3.5, 2.0, 6.0], "look": [0.0, 3.6, -3.5], "fov": 44},
        },
        "letterCells": letter_cells,
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    (SETS_DIR / "spots.json").write_text(json.dumps({"letterCells": letter_cells}, indent=2) + "\n", encoding="utf-8")
    print("wrote anchors.json + spots.json (letter cells:", {k: len(v) for k, v in letter_cells.items()}, ")")


if __name__ == "__main__":
    main()
