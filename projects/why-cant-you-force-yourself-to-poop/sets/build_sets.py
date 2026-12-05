#!/usr/bin/env python3
"""
Procedural sets for `why-cant-you-force-yourself-to-poop` (Explainer):
  - poop-main : Zone 1 Tiled Quartz Bathroom w/ 3D Toilet (x=-4..4, z=2..8),
                Zone 2 Rectum Chest Vault + Redstone Signal Line (x=11..22),
                Zone 3 Two Muscular Gates Corridor (Inner Oak Gate x=-19, Outer Iron Gate x=-15).
  - poop-flash: Lit Redstone Brain Alert blocks + storage filling blocks for `waves`.
"""
from __future__ import annotations

import json
from pathlib import Path

SETS_DIR = Path(__file__).resolve().parent

PALETTE = {
    "gr": "grass_block",
    "dr": "dirt",
    "dp": "dirt_path",
    "wc": "white_concrete",
    "qb": "quartz_block",
    "op": "oak_planks",
    "ol": "oak_log",
    "sb": "stone_bricks",
    "rt": "red_terracotta",
    "pw": "pink_wool",
    "rb": "redstone_block",
    "rl0": "redstone_lamp[lit=false]",
    "rl1": "redstone_lamp[lit=true]",
    "gl": "glass",
    "lt": "lantern",
    "lv": "oak_leaves",
    "po": "poppy",
    "dn": "dandelion",
    "od0": "oak_door[facing=north,half=lower,hinge=left,open=false]",
    "od1": "oak_door[facing=north,half=upper,hinge=left,open=false]",
    "id0": "iron_door[facing=north,half=lower,hinge=left,open=false]",
    "id1": "iron_door[facing=north,half=upper,hinge=left,open=false]",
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


def build_world(set_id: str, lit_signal: bool = False) -> dict:
    b = OpBuilder()
    b.box(-38, -1, -34, 38, -1, 34, "gr")
    b.box(-18, -1, 1, 18, -1, 3, "dp")

    for tx, tz, th in ((-28, -18, 6), (-12, -18, 5), (0, -18, 6), (14, -18, 5), (28, -16, 6), (-26, 20, 5), (26, 20, 5)):
        add_oak_tree(b, tx, tz, th)
    for fx, fz in ((-4, 0), (4, 0), (8, 0), (-8, 0)):
        b.set(fx, 0, fz, "po" if (fx + fz) % 2 == 0 else "dn")

    # ZONE 1 (01..02, 13..14 Loop): Sparkling Checkered Bathroom w/ Quartz Toilet center [0,0,4] (north z=2 back wall, +z SOUTH open for camera)
    for x in range(-4, 5):
        for z in range(2, 9):
            b.set(x, -1, z, "wc" if (x + z) % 2 == 0 else "qb")
    for y in range(0, 4):
        for x in range(-4, 5):
            b.set(x, y, 2, "op" if y == 0 else "qb")
        for z in range(2, 9):
            b.set(-4, y, z, "op" if y == 0 else "qb")
            b.set(4, y, z, "op" if y == 0 else "qb")
    for wx in (-1, 0, 1):
        for wy in (1, 2):
            b.set(wx, wy, 2, "gl")
    b.set(-3, 2, 3, "lt")
    b.set(3, 2, 3, "lt")

    # ZONE 2 (03..06): Anatomical "STORAGE" Chest Vault & Redstone Alert Line (x=11..22, z=1..7)
    b.box(11, -1, 1, 22, -1, 7, "qb")
    for y in range(0, 4):
        for x in range(11, 23):
            b.set(x, y, 1, "rt" if y > 0 else "pw")
    b.set(12, 0, 2, "lt")
    b.set(21, 0, 2, "lt")
    # Redstone signal riser along x=15..18 leading up to Brain Alert Lamp [18, 3, 2]
    b.set(15, 0, 2, "rb")
    b.set(16, 0, 2, "rl1" if lit_signal else "rl0")
    b.set(17, 1, 2, "rl1" if lit_signal else "rl0")
    b.set(18, 2, 2, "rb" if lit_signal else "rt")
    b.set(18, 3, 2, "rl1" if lit_signal else "rl0")
    b.set(19, 3, 2, "qb")
    if lit_signal:
        b.set(14, 1, 3, "dr")  # humorous dirt block popup above storage chest!

    # ZONE 3 (07..12): Two Muscular Gates Side-by-Side (Inner Oak Door x=-19, Outer Iron Door x=-15, open south z=6..14!)
    b.box(-24, -1, 1, -11, -1, 8, "qb")
    for y in range(0, 4):
        for x in range(-23, -11):
            b.set(x, y, 4, "sb" if y == 0 else "rt" if x < -17 else "qb")
    # Clear and mount Gate 1 (Oak Door, INNER AUTO) at [-19, 0..1, 4] and Gate 2 (Iron Door, OUTER YOU) at [-15, 0..1, 4]
    for y in (0, 1):
        b.set(-19, y, 4, "od0" if y == 0 else "od1")
        b.set(-15, y, 4, "id0" if y == 0 else "id1")
    b.set(-19, 3, 4, "rl1" if lit_signal else "rl0")
    b.set(-15, 3, 4, "rl0")
    b.set(-22, 0, 5, "lt")
    b.set(-12, 0, 5, "lt")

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
            {"id": "wide", "position": [0.8, 1.8, 10.5], "lookAt": [0.0, 1.0, 4.2], "fov": 48},
            {"id": "gates", "position": [-17.0, 2.0, 11.2], "lookAt": [-17.0, 1.3, 4.0], "fov": 48},
        ],
    }


def main() -> None:
    bd = {"radius": 170, "hills": 6, "mountains": 26, "trees": 0.45, "carry": 22, "clouds": False, "seed": 31}
    for sid, lit in (("poop-main", False), ("poop-flash", True)):
        data = build_world(sid, lit_signal=lit)
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        bp = SETS_DIR / f"{sid}.backdrop.json"
        bp.write_text(json.dumps(bd, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name} ({len(data['ops'])} ops)")

    anchors = {
        "defaultSet": "poop-main",
        "defaultCamera": "wide",
        "shotSets": {f"{i:02d}": "poop-main" for i in range(1, 15)},
        "spots": {
            "toilet": [0.0, 0.0, 4.5],
            "rectum-vault": [15.5, 0.0, 3.0],
            "two-gates": [-17.0, 0.0, 4.0],
        },
        "cameras": {
            "wide": {"pos": [0.8, 1.8, -1.8], "look": [0.0, 1.0, 4.5], "fov": 46},
        },
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote anchors.json (14 shots)")


if __name__ == "__main__":
    main()
