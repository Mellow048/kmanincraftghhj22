#!/usr/bin/env python3
"""
Procedural Minecraft Nether Piglin Bastion sets for `in-this-town-nobody-can-touch-me`:
  - nether-basket: Crimson lava shore + obsidian portal arch + woven oak basket (`01..03`).
  - nether-town: Multi-zone Piglin Bastion town with 8 distinct zones & 3-block cobble pillars (`04..23`).
  - nether-town-after: Identical bastion town after the 3-block pillars collapse (`24..34`).
"""
from __future__ import annotations

import json
from pathlib import Path

SETS_DIR = Path(__file__).resolve().parent

PALETTE = {
    "nr": "netherrack",
    "cn": "crimson_nylium",
    "wn": "warped_nylium",
    "pb": "polished_blackstone_bricks",
    "gb": "gilded_blackstone",
    "bl": "blackstone",
    "nb": "nether_bricks",
    "cp": "crimson_planks",
    "cs": "crimson_stem",
    "wp": "warped_planks",
    "sh": "shroomlight",
    "mg": "magma_block",
    "lv": "lava",
    "sl": "soul_lantern[hanging=false]",
    "lt": "lantern[hanging=false]",
    "au": "gold_block",
    "ob": "obsidian",
    "co": "crying_obsidian",
    "cb": "cobblestone",
    "ch": "barrel[facing=up]",
    "av": "anvil[facing=east]",
    "op": "oak_planks",
    "ot": "oak_trapdoor[facing=north,half=bottom,open=false]",
    "cf": "crimson_fungus",
    "np": "purple_stained_glass",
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


def make_voxel_set(set_id: str, b: OpBuilder, cams: list[dict]) -> dict:
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "nether",
        "mcVersion": "1.21.10",
        "palette": b.used_palette(),
        "ops": b.to_ops(),
        "sky": {"preset": "nether", "fogNear": 16, "fogFar": 72},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": cams,
    }


def build_basket_set() -> dict:
    b = OpBuilder()
    b.box(-30, -1, -24, -10, -1, -4, "nr")
    b.box(-25, -1, -20, -13, -1, -8, "cn")
    b.box(-24, -1, -18, -16, -1, -10, "pb")
    b.box(-30, -2, -24, -26, -2, -4, "mg")
    b.box(-30, -1, -24, -26, -1, -4, "lv")
    b.box(-25, -1, -19, -25, -1, -9, "mg")

    for y in range(0, 5):
        b.set(-22, y, -20, "ob" if y != 2 else "co")
        b.set(-18, y, -20, "ob" if y != 3 else "co")
    b.box(-22, 4, -20, -18, 4, -20, "ob")
    b.box(-21, 0, -20, -19, 3, -20, "np")

    # Woven Oak Basket cradle around [-20, 0, -14] (clear rim so baby never clips blocks)
    b.box(-21, -1, -15, -19, -1, -13, "op")
    b.set(-20, -1, -14, "ot")
    for rx, rz in ((-22, -14), (-18, -14), (-20, -16), (-20, -12)):
        b.set(rx, 0, rz, "op")
    b.set(-22, 0, -15, "cf")
    b.set(-17, 0, -13, "sl")

    for y in range(0, 4):
        b.set(-14, y, -16, "cs")
    b.box(-15, 4, -17, -13, 4, -15, "sh")
    b.set(-14, 0, -11, "cf")
    b.set(-23, 0, -12, "sl")

    return make_voxel_set("nether-basket", b, [
        {"id": "wide", "position": [-17.2, 2.1, -9.8], "lookAt": [-20.0, 0.9, -14.0], "fov": 50},
        {"id": "close", "position": [-18.5, 1.5, -11.5], "lookAt": [-20.0, 0.5, -14.0], "fov": 44},
    ])


def build_town_set(set_id: str, pillars_intact: bool) -> dict:
    b = OpBuilder()

    b.box(-30, -1, -28, 30, -1, 26, "nr")
    b.box(-24, -1, -22, 26, -1, 22, "cn")
    b.box(-22, -1, -20, 24, -1, 20, "pb")

    b.box(-26, -2, -22, -17, -2, 8, "mg")
    b.box(-26, -1, -22, -17, -1, 8, "lv")
    b.box(-28, -1, -8, -14, -1, -6, "pb")
    for x in (-25, -21, -17):
        b.set(x, 0, -9, "bl")
        b.set(x, 1, -9, "sl")

    # ZONE 1 (05..08): Family Obsidian Dining Hall
    b.box(-21, -1, 11, -11, -1, 20, "ob")
    b.box(-21, 0, 21, -11, 4, 21, "nb")
    for x in (-20, -16, -12):
        b.set(x, 3, 20, "sh")
        b.set(x, 0, 12, "sl")
    b.box(-18, 0, 14, -14, 0, 14, "cp")
    b.set(-18, 1, 14, "lt")
    b.set(-14, 1, 14, "lt")

    # ZONE 2 (09..10): Crimson Schoolhouse
    b.box(2, -1, 12, 14, -1, 23, "cp")
    b.box(2, 0, 24, 14, 4, 24, "nb")
    for y in range(0, 4):
        b.set(3, y, 13, "cs")
        b.set(13, y, 13, "cs")
    b.set(8, 3, 23, "sh")
    b.box(5, 0, 16, 6, 0, 16, "wp")
    b.box(9, 0, 16, 10, 0, 16, "wp")
    b.set(4, 0, 20, "cp")
    b.set(8, 0, 12, "gb")
    b.set(11, 0, 13, "sl")

    # ZONE 3 (11..13): Barter Market Alley
    b.box(19, -1, -1, 27, -1, 7, "gb")
    b.box(25, 0, 1, 25, 0, 5, "cp")
    for z in (1, 5):
        for y in range(0, 3):
            b.set(26, y, z, "cs")
    b.box(24, 3, 1, 26, 3, 5, "cp")
    b.set(25, 1, 2, "au")
    b.set(25, 1, 4, "ch")
    b.set(20, 0, 0, "sl")
    b.set(20, 0, 6, "lt")

    # ZONE 4 (14..17): Bastion Treasure Gate & Sacred Gold Vault
    b.box(13, -1, -21, 23, -1, -11, "gb")
    for y in range(0, 5):
        b.set(22, y, -15, "bl")
        b.set(22, y, -10, "bl")
    b.box(22, 4, -15, 22, 4, -10, "gb")
    b.set(21, 1, -15, "sl")
    b.set(21, 1, -10, "sl")
    b.box(15, 0, -17, 17, 0, -15, "au")
    b.set(16, 1, -16, "au")
    b.set(15, 1, -17, "lt")
    b.set(17, 1, -15, "ch")

    # ZONE 5 (18..20, 23..24): 3-Block Cobblestone Pillar Plaza
    b.box(-5, -1, -20, 6, -1, -10, "pb")
    pillar_coords = [(3, -15), (0, -13), (-3, -15)]
    if pillars_intact:
        for px, pz in pillar_coords:
            b.box(px, 0, pz, px, 2, pz, "cb")
    else:
        for px, pz in pillar_coords:
            b.set(px + 1, 0, pz + 1, "cb")
    b.set(5, 0, -11, "sh")
    b.set(-4, 0, -11, "sl")

    # ZONE 6 (21..22): Blackstone Forge
    b.box(-15, -1, -21, -8, -1, -15, "bl")
    b.set(-12, 0, -18, "av")
    b.set(-14, 0, -18, "mg")
    b.set(-14, 1, -18, "sl")
    b.box(-15, 0, -21, -10, 3, -21, "nb")
    b.set(-11, 2, -20, "sh")

    # ZONE 8 (27..34): Ceremonial Bastion Overlook Terrace
    b.box(-13, -1, -5, -2, -1, 4, "gb")
    b.box(-11, -1, -4, -3, -1, 3, "pb")
    for z in (-5, 3):
        b.set(-13, 0, z, "bl")
        b.set(-13, 1, z, "sh")
    b.set(-3, 0, -5, "lt")
    b.set(-3, 0, 3, "lt")

    return make_voxel_set(set_id, b, [
        {"id": "wide", "position": [-12.0, 2.5, -12.0], "lookAt": [-6.0, 1.0, -2.0], "fov": 52},
        {"id": "close", "position": [-4.5, 1.5, -4.5], "lookAt": [-7.0, 1.1, -1.0], "fov": 44},
    ])


def main() -> None:
    specs = [
        ("nether-basket", build_basket_set()),
        ("nether-town", build_town_set("nether-town", True)),
        ("nether-town-after", build_town_set("nether-town-after", False)),
    ]
    for sid, data in specs:
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name} ({len(data['ops'])} ops)")

    anchors = {
        "defaultSet": "nether-town",
        "defaultCamera": "wide",
        "shotSets": {f"{i:02d}": ("nether-basket" if i <= 4 else ("nether-town" if i <= 23 else "nether-town-after")) for i in range(1, 35)},
        "spots": {
            "basket-hero": [-20.0, 0.25, -14.0],
            "basket-mum": [-18.3, 0.0, -14.4],
            "basket-dad": [-21.5, 0.0, -12.8],
            "table-hero": [-13.5, 0.0, 14.5],
            "table-dad": [-18.5, 0.0, 13.5],
            "table-mum": [-20.0, 0.0, 14.5],
            "school-hero": [4.0, 0.0, 19.2],
            "market-hero": [21.2, 0.0, 3.0],
            "vault-raiders": [17.4, 0.0, -15.4],
            "pillar-1": [3.0, 3.0, -15.0],
            "pillar-2": [0.0, 3.0, -13.0],
            "pillar-3": [-3.0, 3.0, -15.0],
            "forge-hero": [-11.5, 0.0, -16.8],
            "overlook-hero": [-7.0, 0.0, -1.0],
            "overlook-dad": [-7.6, 0.0, -0.3],
            "overlook-mum": [-6.5, 0.0, -0.5],
        },
        "cameras": {
            "wide": {"pos": [-12.0, 2.5, -12.0], "look": [-6.0, 1.0, -2.0], "fov": 52},
            "close": {"pos": [-4.5, 1.5, -4.5], "look": [-7.0, 1.1, -1.0], "fov": 44},
        },
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote anchors.json")


if __name__ == "__main__":
    main()
