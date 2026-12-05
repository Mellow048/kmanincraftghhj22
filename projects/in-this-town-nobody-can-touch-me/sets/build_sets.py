#!/usr/bin/env python3
"""
Procedural Minecraft Nether Piglin Bastion sets for `in-this-town-nobody-can-touch-me`:
  - nether-town: Dense North-South Piglin Bastion Avenue with lined houses, Lava Harbor Dock & woven baby basket,
    Obsidian Dining Hall (5-block table), Crimson Schoolhouse, Barter Market, Sacred Gold Vault, Blackstone Forge,
    and 3-block cobblestone pillars (`01..21`).
  - nether-town-after: Identical bastion town after the 3-block cobblestone pillars shatter into rubble (`22..32`).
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
    "nw": "nether_wart_block",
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


def add_crimson_tree(b: OpBuilder, tx: int, tz: int, h: int = 5) -> None:
    for y in range(0, h):
        b.set(tx, y, tz, "cs")
    b.box(tx - 2, h - 1, tz - 2, tx + 2, h, tz + 2, "nw")
    b.box(tx - 1, h + 1, tz - 1, tx + 1, h + 1, tz + 1, "nw")
    b.set(tx, h + 2, tz, "nw")
    b.set(tx + 1, h - 1, tz, "sh")
    b.set(tx - 1, h - 1, tz, "sh")


def add_bastion_house(b: OpBuilder, x0: int, z0: int, x1: int, z1: int, h: int = 5, door_face: str = "east") -> None:
    """Grounded Nether Bastion house shell with gilded blackstone belt, glowing windows & wart/brick roof."""
    b.box(x0, -1, z0, x1, -1, z1, "pb")
    # Corner pillars & perimeter walls (leave clean doorway on street-facing side)
    for y in range(0, h):
        for x in range(x0, x1 + 1):
            b.set(x, y, z0, "nb" if y < h - 1 else "gb")
            b.set(x, y, z1, "nb" if y < h - 1 else "gb")
        for z in range(z0, z1 + 1):
            b.set(x0, y, z, "pb" if y < h - 1 else "gb")
            b.set(x1, y, z, "pb" if y < h - 1 else "gb")
    for cx in (x0, x1):
        for cz in (z0, z1):
            b.box(cx, 0, cz, cx, h, cz, "bl")
    # Roof
    b.box(x0, h, z0, x1, h, z1, "nw")
    # Carve open street entrance + glowing windows
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    if door_face == "east":
        for y in (0, 1, 2):
            for z in (mz - 1, mz):
                b.grid.pop((x1, y, z), None)
        b.set(x1, 3, mz, "sh")
        b.set(x1 + 1, 0, mz - 2, "lt")
        b.set(x1 + 1, 0, mz + 1, "lt")
        b.set(x1, 2, z0 + 1, "sh")
        b.set(x1, 2, z1 - 1, "sh")
    elif door_face == "west":
        for y in (0, 1, 2):
            for z in (mz - 1, mz):
                b.grid.pop((x0, y, z), None)
        b.set(x0, 3, mz, "sh")
        b.set(x0 - 1, 0, mz - 2, "lt")
        b.set(x0 - 1, 0, mz + 1, "lt")
        b.set(x0, 2, z0 + 1, "sh")
        b.set(x0, 2, z1 - 1, "sh")


def make_voxel_set(set_id: str, b: OpBuilder, cams: list[dict]) -> dict:
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "nether",
        "mcVersion": "1.21.10",
        "palette": b.used_palette(),
        "ops": b.to_ops(),
        "sky": {"preset": "nether", "fogNear": 16, "fogFar": 58},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": cams,
    }


def build_town_set(set_id: str, pillars_intact: bool) -> dict:
    b = OpBuilder()

    # Full endless-ready Nether base ground (-36..36, flat -1 border so backdropLand joins seamlessly)
    b.box(-36, -1, -36, 36, -1, 36, "nr")
    b.box(-28, -1, -28, 28, -1, 28, "cn")
    b.box(-22, -1, -24, 22, -1, 24, "pb")

    # Undulating inner crimson mounds & basalt rocks near town outer rim (inset well inside -34..34)
    for bx, bz in ((-29, -22), (-30, -8), (-28, 8), (-31, 22), (28, -24), (30, -6), (29, 10), (31, 24)):
        b.box(bx - 1, 0, bz - 1, bx + 1, 1, bz + 1, "nr")
        b.set(bx, 2, bz, "cn")

    # Crimson forest trees flanking the town
    for tx, tz, th in ((-26, -12, 5), (-25, 2, 6), (-26, 20, 5), (25, -18, 5), (26, -5, 6), (26, 14, 5), (24, 25, 4)):
        add_crimson_tree(b, tx, tz, th)

    # Central North-South Bastion Boulevard (x = -4..4, z = -22..24) + gold trim + lanterns
    b.box(-4, -1, -22, 4, -1, 24, "pb")
    for z in range(-22, 25):
        b.set(-4, -1, z, "gb")
        b.set(4, -1, z, "gb")
    for z in (-12, -4, 4, 12, 20):
        b.set(-5, 0, z, "bl")
        b.set(-5, 1, z, "lt")
        b.set(5, 0, z, "bl")
        b.set(5, 1, z, "lt")

    # Street-lining Bastion Houses along Hook Boulevard (so opening frames look down a real street!)
    add_bastion_house(b, -12, -1, -6, 6, h=5, door_face="east")
    add_bastion_house(b, 6, 1, 12, 8, h=5, door_face="west")
    add_bastion_house(b, -12, 16, -6, 22, h=4, door_face="east")

    # ZONE B (04 flashback dock): South Bastion Lava Harbor Dock & Woven Basket around [0.3, 0, 26]
    b.box(-12, -2, 26, 12, -2, 34, "mg")
    b.box(-12, -1, 26, 12, -1, 34, "lv")
    b.box(-4, -1, 22, 4, -1, 29, "pb")
    for x in (-4, 4):
        for y in range(0, 5):
            b.set(x, y, 22, "bl")
        b.set(x, 1, 28, "sl")
        b.set(x, 0, 28, "bl")
    # Woven oak baby basket centered cleanly around [0.3, 0, 26.2] (open south/sides, rim behind at z=24)
    b.box(-2, -1, 24, 2, -1, 27, "op")
    for px in (-2, -1, 0, 1, 2):
        b.set(px, 0, 24, "op")
    b.set(-2, 0, 27, "cf")

    # ZONE A/West (06..08): Open-front Family Obsidian Dining Hall & 5-Block Blackstone Table (-17..-13, z=12)
    b.box(-22, -1, 8, -10, -1, 16, "ob")
    b.box(-22, 0, 16, -10, 4, 16, "nb")
    b.box(-22, 0, 8, -22, 4, 16, "ob")
    for z in (9, 15):
        b.set(-21, 3, z, "sh")
    b.set(-16, 3, 15, "sh")
    b.box(-17, 0, 12, -13, 0, 12, "pb")  # 5-block long blackstone table
    b.set(-17, 1, 12, "lt")
    b.set(-13, 1, 12, "lt")
    b.set(-15, 1, 12, "ot")

    # ZONE C/East (09..10): Crimson Schoolhouse (x=9..21, z=11..20, open west toward street)
    b.box(9, -1, 11, 21, -1, 20, "cp")
    b.box(9, 0, 20, 21, 4, 20, "nb")
    b.box(21, 0, 11, 21, 4, 20, "cs")
    b.set(15, 3, 19, "sh")
    b.box(12, 0, 15, 13, 0, 15, "wp")
    b.box(16, 0, 15, 17, 0, 15, "wp")
    b.set(18, 0, 17, "wp")
    b.set(18, 1, 17, "cf")  # crimson mushroom on hero's back-corner desk
    b.set(10, 0, 12, "gb")
    b.set(10, 1, 12, "sl")

    # ZONE D/Mid-East (11..12): Barter Market Stall (x=10..20, z=-7..3)
    b.box(10, -1, -7, 20, -1, 3, "gb")
    b.box(18, 0, -5, 18, 0, -1, "cp")
    for z in (-5, -1):
        for y in range(0, 3):
            b.set(19, y, z, "cs")
    b.box(17, 3, -5, 19, 3, -1, "nw")
    b.set(18, 1, -4, "au")
    b.set(18, 1, -2, "ch")
    b.set(13, 0, -6, "lt")
    b.set(13, 0, 2, "sl")

    # ZONE E/North-East (13..16): Bastion Sacred Gold Vault (x=11..23, z=-22..-11)
    b.box(11, -1, -22, 23, -1, -11, "gb")
    for y in range(0, 5):
        b.set(11, y, -20, "bl")
        b.set(11, y, -12, "bl")
    b.box(11, 4, -20, 11, 4, -12, "gb")
    b.set(12, 1, -20, "sl")
    b.set(12, 1, -12, "sl")
    b.box(17, 0, -18, 19, 0, -16, "au")
    b.set(18, 1, -17, "au")
    b.set(16, 0, -17, "au")
    b.set(20, 1, -18, "sh")
    b.set(20, 1, -15, "ch")

    # ZONE F/North Plaza (17..18, 21..22): 3-Block Cobblestone Pillars
    b.box(-6, -1, -23, 6, -1, -12, "pb")
    pillar_coords = [(-3, -18), (0, -16), (3, -18)]
    if pillars_intact:
        for px, pz in pillar_coords:
            b.box(px, 0, pz, px, 2, pz, "cb")
    else:
        for px, pz in pillar_coords:
            b.set(px + 1, 0, pz + 1, "cb")
    b.set(5, 0, -14, "sh")
    b.set(-5, 0, -14, "sl")

    # ZONE G/North-West (19..20): Blackstone Forge (x=-21..-10, z=-22..-13)
    b.box(-21, -1, -22, -10, -1, -13, "bl")
    b.box(-21, 0, -22, -12, 3, -22, "nb")
    b.set(-15, 0, -18, "av")
    b.set(-17, 0, -18, "mg")
    b.set(-17, 1, -18, "lt")
    b.set(-14, 0, -20, "ch")
    b.set(-13, 2, -21, "sh")

    # ZONE H/Central Bastion Courtyard (23..30): x=-5..5, z=-10..-2 (wide unobstructed stage)
    b.box(-5, -1, -10, 5, -1, -2, "pb")
    for x in (-4, 4):
        b.set(x, -1, -6, "au")

    return make_voxel_set(set_id, b, [
        {"id": "wide", "position": [0.0, 2.2, 16.5], "lookAt": [0.0, 1.1, 6.0], "fov": 48},
        {"id": "close", "position": [2.2, 1.5, 11.2], "lookAt": [0.0, 1.1, 8.2], "fov": 40},
    ])


def main() -> None:
    specs = [
        ("nether-town", build_town_set("nether-town", True)),
        ("nether-town-after", build_town_set("nether-town-after", False)),
    ]
    bd = {"radius": 170, "hills": 6, "mountains": 28, "trees": 0.45, "carry": 22, "clouds": False, "seed": 7}
    for sid, data in specs:
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        bp = SETS_DIR / f"{sid}.backdrop.json"
        bp.write_text(json.dumps(bd, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name} ({len(data['ops'])} ops) + {bp.name}")

    anchors = {
        "defaultSet": "nether-town",
        "defaultCamera": "wide",
        "shotSets": {f"{i:02d}": ("nether-town" if i <= 21 else "nether-town-after") for i in range(1, 33)},
        "spots": {
            "street-hero": [-0.7, 0.0, 9.2],
            "street-mum": [0.7, 0.0, 9.5],
            "street-dad": [-1.8, 0.0, 8.2],
            "dock-basket": [0.0, 0.25, 26.0],
            "dock-dad": [-1.4, 0.0, 24.8],
            "dock-mum": [1.4, 0.0, 24.8],
            "table-hero": [-11.8, 0.0, 12.0],
            "table-dad": [-16.6, 0.0, 10.6],
            "table-mum": [-18.2, 0.0, 12.0],
            "school-hero": [17.4, 0.0, 17.6],
            "market-hero": [14.0, 0.0, -3.0],
            "vault-gold": [16.5, 0.5, -17.0],
            "pillar-1": [-3.0, 3.0, -18.0],
            "pillar-2": [0.0, 3.0, -16.0],
            "pillar-3": [3.0, 3.0, -18.0],
            "forge-hero": [-14.2, 0.0, -17.0],
            "courtyard-hero": [0.0, 0.0, -6.5],
            "courtyard-dad": [-1.3, 0.0, -5.7],
            "courtyard-mum": [1.3, 0.0, -5.8],
            "finale-hero": [0.0, 0.0, 7.5],
        },
        "cameras": {
            "wide": {"pos": [0.0, 2.2, 16.5], "look": [0.0, 1.1, 6.0], "fov": 48},
            "close": {"pos": [2.2, 1.5, 11.2], "look": [0.0, 1.1, 8.2], "fov": 40},
        },
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote anchors.json (32 shots)")


if __name__ == "__main__":
    main()
