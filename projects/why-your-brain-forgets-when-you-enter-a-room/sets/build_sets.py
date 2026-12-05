#!/usr/bin/env python3
"""
Procedural sets for `why-your-brain-forgets-when-you-enter-a-room` (Explainer):
  - room-main : Zone 1 Oak House Doorway (z=4..10), Zone 2 Diamond Cave (x=-22..-12),
                Zone 3 Split-Room Memory Metaphor (x=11..23 w/ Cave Booth | oak_door | Kitchen Booth).
  - room-flash: Lit lamp + pop-in cave memory folder diamond/emerald blocks for `waves`.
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
    "st": "stone",
    "do": "diamond_ore",
    "db": "diamond_block",
    "sb": "stone_bricks",
    "op": "oak_planks",
    "ol": "oak_log",
    "sp": "spruce_planks",
    "qb": "quartz_block",
    "wc": "white_concrete",
    "bc": "blue_concrete",
    "ct": "crafting_table",
    "fn": "furnace[facing=south,lit=false]",
    "gl": "glass",
    "lt": "lantern",
    "lv": "oak_leaves",
    "po": "poppy",
    "dn": "dandelion",
    "rl0": "redstone_lamp[lit=false]",
    "rl1": "redstone_lamp[lit=true]",
    "od0": "oak_door[facing=north,half=lower,hinge=left,open=false]",
    "od1": "oak_door[facing=north,half=upper,hinge=left,open=false]",
    "ed0": "oak_door[facing=east,half=lower,hinge=left,open=false]",
    "ed1": "oak_door[facing=east,half=upper,hinge=left,open=false]",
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


def build_world(set_id: str, lit_lamp: bool = False) -> dict:
    b = OpBuilder()
    b.box(-38, -1, -34, 38, -1, 34, "gr")
    b.box(-18, -1, 1, 18, -1, 3, "dp")
    b.box(-1, -1, -4, 1, -1, 5, "dp")

    for tx, tz, th in ((-28, -18, 6), (-12, -18, 5), (0, -20, 6), (14, -18, 5), (28, -16, 6), (-26, 20, 5), (26, 20, 5)):
        add_oak_tree(b, tx, tz, th)
    for fx, fz in ((-4, 1), (-3, 2), (3, 1), (4, 2), (8, 0), (-8, 0)):
        b.set(fx, 0, fz, "po" if (fx + fz) % 2 == 0 else "dn")

    # ZONE 1 (01..02, 05..06, 15): Open-view Oak Cottage Interior (back wall z=10, freestanding doorway arch z=4 at x=-1..1)
    b.box(-4, -1, 4, 4, -1, 10, "op")
    # Back wall z=10 + West wall x=-4 (east side x=4 and corners z=4 open so 3/4 cameras NEVER hit walls!)
    for y in range(0, 4):
        for x in range(-4, 5):
            b.set(x, y, 10, "sb" if y == 0 else "op")
        for z in range(4, 11):
            b.set(-4, y, z, "sb" if y == 0 else "op")
    # Center doorway archway x=-1..1, z=4 with tall clearance & hinged oak door [0, 0..1, 4]
    for y in range(0, 4):
        for x in (-1, 1):
            b.set(x, y, 4, "ol")
    b.set(0, 3, 4, "op")
    b.set(0, 0, 4, "od0")
    b.set(0, 1, 4, "od1")
    for wx in (-2, 2):
        for wy in (1, 2):
            b.set(wx, wy, 10, "gl")
    b.box(-4, 0, 10, -4, 4, 10, "ol")
    b.box(-4, 4, 5, 2, 4, 10, "sp")
    b.set(2, 0, 6, "ct")  # Crafting table right inside open front-east side!
    b.set(-2, 0, 9, "fn")
    b.set(-2, 1, 9, "lt")
    b.set(2, 1, 9, "lt")

    # ZONE 2 (03..04): Diamond Cave Alcove (x=-22..-12, z=-2..6 — open south for cameras)
    b.box(-22, -1, -2, -12, -1, 6, "cb")
    b.box(-22, 0, -2, -12, 4, -2, "st")
    b.box(-22, 0, -2, -22, 4, 5, "st")
    b.box(-12, 0, -2, -12, 4, 3, "st")
    b.box(-22, 5, -2, -12, 5, 3, "cb")
    for dx, dy in ((-18, 1), (-17, 2), (-16, 1), (-15, 2), (-14, 1)):
        b.set(dx, dy, -1, "do")
    b.set(-20, 0, 1, "lt")
    b.set(-14, 0, 1, "lt")

    # ZONE 3 (07..14): Two Event-Boundary Booths split by Hinged Door [17, 0, 3]
    # Left Booth (Cave Memory Folder, x=11..16, z=0..6): blue trim + diamond_ore
    b.box(11, -1, 0, 16, -1, 6, "cb")
    b.box(11, 0, 0, 16, 3, 0, "bc")
    b.box(11, 0, 0, 11, 3, 3, "bc")
    b.set(12, 0, 2, "do")
    b.set(13, 0, 1, "lt")
    # Partition wall at x=17, z=0..3 with front-edge east-facing oak door [17, 0, 3] (open front z>=4!)
    for y in range(0, 4):
        for z in range(0, 4):
            b.set(17, y, z, "ol" if z == 2 else "op")
    b.set(17, 0, 3, "ed0")
    b.set(17, 1, 3, "ed1")
    b.set(17, 3, 3, "rl1" if lit_lamp else "rl0")
    # Right Booth (Kitchen/Home Memory Folder, x=18..23, z=0..6): quartz + crafting table
    b.box(18, -1, 0, 23, -1, 6, "qb")
    b.box(18, 0, 0, 23, 3, 0, "op")
    b.box(23, 0, 0, 23, 3, 3, "op")
    b.set(21, 0, 2, "ct")
    b.set(22, 0, 2, "fn")
    b.set(20, 0, 1, "lt")
    if lit_lamp:
        # Thought stack blocks that pop cleanly on shelf behind hero
        b.set(12, 1, 2, "db")
        b.set(13, 0, 2, "ct")

    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": b.used_palette(),
        "ops": b.to_ops(),
        "sky": {"preset": "day", "fogNear": 32, "fogFar": 98},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": [
            {"id": "wide", "position": [2.2, 2.2, -3.5], "lookAt": [0.2, 1.3, 4.5], "fov": 48},
            {"id": "cave", "position": [-16.0, 2.0, 8.5], "lookAt": [-16.5, 1.5, 0.0], "fov": 48},
        ],
    }


def main() -> None:
    bd = {"radius": 170, "hills": 6, "mountains": 26, "trees": 0.45, "carry": 22, "clouds": False, "seed": 23}
    for sid, lit in (("room-main", False), ("room-flash", True)):
        data = build_world(sid, lit_lamp=lit)
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        bp = SETS_DIR / f"{sid}.backdrop.json"
        bp.write_text(json.dumps(bd, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name} ({len(data['ops'])} ops)")

    anchors = {
        "defaultSet": "room-main",
        "defaultCamera": "wide",
        "shotSets": {f"{i:02d}": "room-main" for i in range(1, 16)},
        "spots": {
            "doorway": [0.0, 0.0, 4.0],
            "cave": [-16.5, 0.0, 2.0],
            "booths": [17.0, 0.0, 3.0],
        },
        "cameras": {
            "wide": {"pos": [0.0, 2.2, -4.5], "look": [0.0, 1.3, 4.0], "fov": 48},
        },
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote anchors.json (15 shots)")


if __name__ == "__main__":
    main()
