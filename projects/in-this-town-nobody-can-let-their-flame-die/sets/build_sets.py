#!/usr/bin/env python3
"""
Procedural sets for `in-this-town-nobody-can-let-their-flame-die` (In This Town):
All surface zones face open +Z (z >= 4..18 free of tall obstructions) so continuous Zack-D cameras
glide cleanly left/right without ever crossing walls or passing behind actors:
  - Z3 (x=-42..-16): Bell Shed Lockout [-34, 0, 3] & Sprint Alley [-36 -> -16, z=5]
  - Z1 (x=-12..18) : Moonlit Main Street (01==43), Demo Clock Tower [-8, 0, -1], Birthday Cake [10, 1, 2], Old Couple [15]
  - Z2 (x=22..48)  : Grandma Porch [24], Fence Yard [30], Open Classroom [38], Rich Fountain [45]
  - Z4 (x=54..72)  : Grand Midnight Clock Tower [62, 0..11, -1], 4m Deep Crack Pit [61..63, -5..-1, 4..6]
  - Z5 (x=82..106) : Pitch-Black Abyss Chamber (gravel + glowing magma fissures + bench at z=3, black walls & roof)
"""
from __future__ import annotations

import json
from pathlib import Path

SETS_DIR = Path(__file__).resolve().parent

PALETTE = {
    "gr": "grass_block",
    "dr": "dirt",
    "sb": "stone_bricks",
    "cb": "cobblestone",
    "ds": "deepslate_bricks",
    "gv": "gravel",
    "mg": "magma_block",
    "sl": "shroomlight",
    "bc": "black_concrete",
    "wc": "white_concrete",
    "br": "bricks",
    "op": "oak_planks",
    "ol": "oak_log",
    "sp": "spruce_planks",
    "osn": "oak_stairs[facing=north]",
    "gl": "glass",
    "lt": "lantern",
    "lv": "oak_leaves",
    "gb": "gilded_blackstone",
    "ck": "cake[bites=0]",
    "od0": "oak_door[facing=north,half=lower,hinge=left,open=false]",
    "od1": "oak_door[facing=north,half=upper,hinge=left,open=false]",
    "rl0": "redstone_lamp[lit=false]",
    "rl1": "redstone_lamp[lit=true]",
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


def add_house(b: OpBuilder, x0: int, z0: int, w: int, d: int, wall: str = "br", roof: str = "sp", door_x: int | None = None) -> None:
    b.box(x0, -1, z0, x0 + w - 1, -1, z0 + d - 1, "sb")
    for y in range(0, 4):
        for x in range(x0, x0 + w):
            b.set(x, y, z0, wall if y > 0 else "sb")
            b.set(x, y, z0 + d - 1, wall if y > 0 else "sb")
        for z in range(z0, z0 + d):
            b.set(x0, y, z, wall if y > 0 else "sb")
            b.set(x0 + w - 1, y, z, wall if y > 0 else "sb")
    b.box(x0, 4, z0, x0 + w - 1, 4, z0 + d - 1, roof)
    b.box(x0 + 1, 5, z0 + 1, x0 + w - 2, 5, z0 + d - 2, roof)
    dz = z0 + d - 1
    if door_x is not None:
        b.set(door_x, 0, dz, "od0")
        b.set(door_x, 1, dz, "od1")
        b.set(door_x - 1, 2, dz, "lt")
        b.set(door_x + 1, 1, dz, "gl")


def add_oak_tree(b: OpBuilder, tx: int, tz: int, h: int = 5) -> None:
    for y in range(0, h):
        b.set(tx, y, tz, "ol")
    b.box(tx - 2, h - 1, tz - 2, tx + 2, h, tz + 2, "lv")
    b.box(tx - 1, h + 1, tz - 1, tx + 1, h + 1, tz + 1, "lv")


def build_world(set_id: str, pits_open: bool = False) -> dict:
    b = OpBuilder()
    # Clean terrain + wide continuous East-West sidewalk avenue at z=4..7 (zero obstacles south z >= 7!)
    b.box(-46, -1, -12, 112, -1, 24, "gr")
    b.box(-40, -1, 4, 74, -1, 7, "sb")

    # Background trees well behind North walls (z <= -8) so cameras in z=9..18 NEVER hit foliage!
    for tx in (-38, -24, -12, 2, 16, 28, 42, 54, 70):
        add_oak_tree(b, tx, -9, 5)

    # ZONE 3 (x=-42..-16): Bell Storage Shed [-37..-31, z=-2..3] + Rich Alley Plaza [-26..-18]
    add_house(b, -37, -2, 7, 6, wall="sp", roof="ds", door_x=-34)
    b.set(-35, 1, 3, "gl")
    b.set(-33, 1, 3, "gl")
    b.box(-26, -1, -1, -18, -1, 4, "cb")
    for lx in (-38, -28, -18, -12):
        b.set(lx, 0, 3, "ol")
        b.set(lx, 1, 3, "lt")

    # ZONE 1 (x=-12..18): Moonlit Main Street + Houses + Demo Clock Tower + Birthday Deck + Old Couple
    add_house(b, -4, -3, 6, 5, wall="br", roof="sp", door_x=-1)
    add_house(b, 3, -3, 5, 5, wall="op", roof="ds", door_x=5)
    for lx in (-4, 2, 8):
        b.set(lx, 0, 2, "ol")
        b.set(lx, 1, 2, "lt")
    # Demo Clock Tower [-11..-9, z=-3..-1] + Demo Pit [-7, -5..-1, 4]
    b.box(-11, 0, -3, -9, 9, -1, "ds")
    b.set(-10, 7, -1, "rl1" if not pits_open else "rl0")
    b.set(-12, 0, 2, "ol")
    b.set(-12, 1, 2, "lt" if not pits_open else "rl0")
    b.set(-6, 0, 2, "ol")
    b.set(-6, 1, 2, "lt" if not pits_open else "rl0")
    b.box(-7, -5, 4, -7, -5, 4, "bc")
    for yy in (-4, -3, -2):
        b.box(-8, yy, 3, -6, yy, 5, "bc")
        b.pop(-7, yy, 4)
    if pits_open:
        b.pop(-7, -1, 4)

    # 02 Birthday cake deck [9..12, z=1..3] (lanterns set behind at z=2 so cake [10,1,3] is 100% clear from +Z!)
    b.box(9, -1, 1, 12, -1, 4, "op")
    b.set(10, 0, 3, "op")
    b.set(10, 1, 3, "ck")
    b.set(9, 0, 2, "lt")
    b.set(12, 0, 2, "lt")
    # 03 Cozy Old Couple corner [14..18, z=-1..4]
    b.box(14, -1, 0, 18, -1, 4, "cb")
    b.box(14, 0, 0, 18, 3, 0, "br")
    b.set(16, 2, 1, "lt")

    # ZONE 2 (x=21..49): Grandma Porch + Fence + Open Classroom + Rich Fountain
    # 08 Grandma Porch [22..26, z=0..4]
    b.box(22, -1, 0, 26, -1, 4, "op")
    b.box(22, 0, 0, 26, 3, 0, "sp")
    b.set(24, 0, 2, "osn")
    b.set(25, 0, 2, "osn")
    b.set(23, 2, 1, "lt")
    # 09-10 Fence Yard [29..34, z=0..5] (low single-post divider at x=31, z=1..2 so front z=3..5 open!)
    b.box(29, -1, 0, 34, -1, 4, "gr")
    b.box(31, 0, 1, 31, 0, 2, "ol")
    b.set(31, 1, 2, "lt")
    # 11 Open School Classroom [36..41, z=-1..4] (back wall z=-1, desks at z=1 & 3, +Z open!)
    b.box(36, -1, -1, 41, -1, 4, "op")
    b.box(36, 0, -1, 41, 3, -1, "br")
    b.box(37, 1, -1, 40, 2, -1, "bc")
    b.set(38, 0, 1, "osn")
    b.set(38, 0, 3, "osn")
    b.set(37, 2, 0, "lt")
    b.set(40, 2, 0, "lt")
    # 12-13 Rich Fountain Plaza [43..49, z=0..4]
    b.box(43, -1, 0, 49, -1, 4, "sb")
    b.box(45, 0, 0, 47, 0, 1, "wc")
    b.set(46, 1, 0, "sl")
    b.set(44, 0, 1, "lt")
    b.set(48, 0, 1, "lt")

    # ZONE 4 (x=54..72): Grand Midnight Clock Tower Plaza + 4m Pit [61..63, -5..-1, 4..6]
    b.box(54, -1, -2, 72, -1, 7, "sb")
    b.box(60, -1, 3, 64, -1, 6, "gr")
    b.box(60, 0, -3, 64, 11, 0, "ds")
    b.pop(62, 9, 0)
    b.pop(62, 9, -1)
    b.set(62, 10, -1, "gb")
    for px in (56, 68):
        b.set(px, 0, 2, "ol")
        b.set(px, 1, 2, "rl0" if pits_open else "lt")
        b.set(px, 0, 6, "ol")
        b.set(px, 1, 6, "rl0" if pits_open else "lt")
    # Dark 4m pit shaft under [61..63, 4..6] (floor top is y=-4.0 when y=-5 is bc)
    b.box(61, -5, 4, 63, -5, 6, "bc")
    for yy in (-4, -3, -2):
        for zz in (3, 4, 5, 6, 7):
            for xx in (60, 61, 62, 63, 64):
                if xx in (60, 64) or zz in (3, 7):
                    b.set(xx, yy, zz, "bc")
        for zz in (4, 5, 6):
            for xx in (61, 62, 63):
                b.pop(xx, yy, zz)
    if pits_open:
        for zz in (4, 5, 6):
            for xx in (61, 62, 63):
                b.pop(xx, -1, zz)

    # ZONE 5 (x=82..106, y=0): Pitch-Black Void Chamber w/ Gravel + Glowing Magma Cracks + Bench at z=2
    b.box(82, -1, -4, 106, -1, 16, "gv")
    for fx, fz in ((86, 1), (87, 2), (88, 2), (89, 3), (99, 1), (98, 2), (97, 3), (90, 6), (91, 7), (96, 6), (97, 7)):
        b.set(fx, -1, fz, "mg")
    # Enclose back z=-4, west x=82 (z=-4..8), east x=106 (z=-4..8) & ceiling y=10 (z=-4..8 clear; camera corridor z>=9 open!)
    for y in range(0, 11):
        for x in range(82, 107):
            b.set(x, y, -4, "bc")
        for z in range(-4, 9):
            b.set(82, y, z, "bc")
            b.set(106, y, z, "bc")
    b.box(82, 10, -4, 106, 10, 8, "bc")
    # Bench safely at z=2 (bench sits z=2..3 while actors sit cleanly in front z=4.0!)
    b.set(93, 0, 2, "osn")
    b.set(94, 0, 2, "osn")
    b.set(95, 0, 2, "osn")

    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": b.used_palette(),
        "ops": b.to_ops(),
        "sky": {"preset": "night", "fogNear": 26, "fogFar": 92},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": [
            {"id": "wide", "position": [0.0, 2.0, 11.5], "lookAt": [0.0, 1.0, 3.5], "fov": 48},
            {"id": "void", "position": [94.0, 2.2, 11.5], "lookAt": [94.0, 1.0, 4.0], "fov": 48},
        ],
    }


def main() -> None:
    bd = {"radius": 170, "hills": 5, "mountains": 22, "trees": 0.4, "carry": 20, "clouds": False, "seed": 41}
    for sid, open_pits in (("flame-town", False), ("flame-open", True)):
        data = build_world(sid, pits_open=open_pits)
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        bp = SETS_DIR / f"{sid}.backdrop.json"
        bp.write_text(json.dumps(bd, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name} ({len(data['ops'])} ops)")

    anchors = {
        "defaultSet": "flame-town",
        "defaultCamera": "wide",
        "shotSets": {f"{i:02d}": "flame-town" for i in range(1, 44)},
        "spots": {
            "street": [0.0, 0.0, 4.5],
            "demo-tower": [-8.0, 0.0, 4.0],
            "rivalry": [32.0, 0.0, 4.0],
            "shed": [-33.5, 0.0, 5.0],
            "square": [62.0, 0.0, 5.0],
            "void": [94.0, 0.0, 4.2],
        },
        "cameras": {
            "wide": {"pos": [0.0, 2.0, 11.5], "look": [0.0, 1.0, 3.5], "fov": 48},
        },
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote anchors.json (43 shots)")


if __name__ == "__main__":
    main()
