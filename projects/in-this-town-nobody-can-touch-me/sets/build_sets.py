#!/usr/bin/env python3
"""
Procedural Minecraft sets for `in-this-town-nobody-can-touch-me`:
  - village-day: bright Piglin town (main street, ruined portal, 6-block dinner table,
                 open-air school, climbable oak tree, cottage roof, forge anvil).
  - village-sunset: warm golden-hour raid plaza with 4 two-block cobblestone cheese pillars.
  - village-sunset-flat: post-battle town with pillars removed & table shrunk to 2 blocks wide.
"""
from __future__ import annotations

import json
from pathlib import Path

SETS_DIR = Path(__file__).resolve().parent

PALETTE = {
    "g": "grass_block",
    "d": "dirt",
    "p": "dirt_path",
    "c": "cobblestone",
    "mc": "mossy_cobblestone",
    "sb": "stone_bricks",
    "w": "oak_planks",
    "l": "oak_log",
    "lv": "oak_leaves",
    "sp": "spruce_planks",
    "ss": "spruce_stairs[facing=south,half=bottom,shape=straight]",
    "tb": "oak_slab[type=top]",
    "gl": "glass",
    "f": "oak_slab",
    "fp": "oak_log",
    "cw": "cobblestone_slab",
    "lt": "lantern[hanging=false]",
    "lh": "lantern[hanging=true]",
    "sg": "short_grass",
    "po": "poppy",
    "da": "dandelion",
    "ob": "obsidian",
    "co": "crying_obsidian",
    "nr": "netherrack",
    "gb": "gold_block",
    "np": "purple_stained_glass",
    "ct": "crafting_table",
    "av": "anvil[facing=east]",
    "fu": "furnace[facing=south,lit=true]",
    "cf": "campfire[facing=south,lit=true]",
}


def base_ops() -> list[dict]:
    ops: list[dict] = [
        # Ground slab
        {"op": "fill", "from": [-24, -2, -24], "to": [24, -2, 24], "block": "d"},
        {"op": "fill", "from": [-24, -1, -24], "to": [24, -1, 24], "block": "g"},
        # Central village lane (x = -3..3) + cross street
        {"op": "fill", "from": [-2, -1, -18], "to": [2, -1, 18], "block": "p"},
        {"op": "fill", "from": [-1, -1, -14], "to": [1, -1, 14], "block": "c"},
        {"op": "fill", "from": [-1, -1, 1], "to": [1, -1, 4], "block": "mc"},
        {"op": "fill", "from": [-12, -1, -7], "to": [12, -1, -7], "block": "p"},
        # Street slab borders with open walkway gaps (x=-4 z=2..3 -> Forge; x=+4 z=-1..0 -> Tree, z=2..3 -> Cottage)
        {"op": "fill", "from": [-4, 0, -5], "to": [-4, 0, 1], "block": "f"},
        {"op": "fill", "from": [-4, 0, 4], "to": [-4, 0, 8], "block": "f"},
        {"op": "fill", "from": [4, 0, -5], "to": [4, 0, -2], "block": "f"},
        {"op": "block", "at": [4, 0, 1], "block": "f"},
        {"op": "fill", "from": [4, 0, 4], "to": [4, 0, 8], "block": "f"},
        # Lantern posts along street
        *[
            op
            for px in (-4, 4)
            for pz in (-5, 1, 7)
            for op in (
                {"op": "fill", "from": [px, 0, pz], "to": [px, 2, pz], "block": "fp"},
                {"op": "block", "at": [px, 3, pz], "block": "lt"},
            )
        ],
        # South Town Gate (z = 11)
        {"op": "fill", "from": [-4, 0, 11], "to": [-4, 3, 11], "block": "sb"},
        {"op": "fill", "from": [4, 0, 11], "to": [4, 3, 11], "block": "sb"},
        {"op": "fill", "from": [-4, 4, 11], "to": [4, 4, 11], "block": "sp"},
        {"op": "block", "at": [-3, 3, 11], "block": "lh"},
        {"op": "block", "at": [3, 3, 11], "block": "lh"},
        # Ruined Nether Portal Plaza (left courtyard x = -11..-6, z = -12..-8)
        {"op": "fill", "from": [-12, -1, -13], "to": [-6, -1, -8], "block": "c"},
        {"op": "fill", "from": [-11, -1, -12], "to": [-7, -1, -9], "block": "nr"},
        {"op": "block", "at": [-9, -1, -10], "block": "gb"},
        {"op": "block", "at": [-10, 0, -10], "block": "ob"},
        {"op": "block", "at": [-10, 1, -10], "block": "ob"},
        {"op": "block", "at": [-10, 2, -10], "block": "co"},
        {"op": "block", "at": [-10, 3, -10], "block": "co"},
        {"op": "block", "at": [-9, 3, -10], "block": "ob"},
        {"op": "block", "at": [-7, 0, -10], "block": "ob"},
        {"op": "block", "at": [-7, 1, -10], "block": "co"},
        {"op": "block", "at": [-7, 2, -10], "block": "ob"},
        {"op": "fill", "from": [-9, 0, -10], "to": [-8, 2, -10], "block": "np"},
        {"op": "block", "at": [-6, 0, -9], "block": "lt"},
        # Dinner Courtyard (right courtyard x = 5..14, z = -13..-8)
        {"op": "fill", "from": [5, -1, -13], "to": [14, -1, -8], "block": "sp"},
        {"op": "block", "at": [13, 0, -12], "block": "cf"},
        {"op": "block", "at": [6, 0, -12], "block": "lt"},
        # Open-air Village School (left mid plaza x = -11..-6, z = -6..-1)
        {"op": "fill", "from": [-11, -1, -6], "to": [-6, -1, -1], "block": "w"},
        {"op": "fill", "from": [-10, 0, -2], "to": [-7, 0, -2], "block": "ss"},
        {"op": "block", "at": [-8, 0, -6], "block": "ct"},
        # Forge Awning, Anvil & Wall (x = -11..-5, z = 2..8)
        {"op": "fill", "from": [-11, -1, 2], "to": [-6, -1, 8], "block": "c"},
        {"op": "walls", "from": [-11, 0, 3], "to": [-7, 2, 8], "block": "sb"},
        {"op": "fill", "from": [-11, 3, 3], "to": [-7, 3, 8], "block": "sp"},
        {"op": "block", "at": [-6, 0, 4], "block": "av"},
        {"op": "block", "at": [-6, 0, 6], "block": "fu"},
        {"op": "fill", "from": [-6, 0, 2], "to": [-5, 0, 2], "block": "cw"},
        # Climbable Oak Tree (right front plaza x = 7, z = 1; canopy lifted y=5..7 so branch top y=3.0 has 2m headroom)
        {"op": "fill", "from": [7, 0, 1], "to": [7, 5, 1], "block": "l"},
        {"op": "block", "at": [6, 2, 1], "block": "l"},  # foothold branch y=3 top
        {"op": "fill", "from": [5, 5, -1], "to": [9, 7, 3], "block": "lv"},
        # Mum's Flat-Roof Cottage (right mid x = 7..12, z = 4..9; walkable roof at y=3.0)
        {"op": "fill", "from": [7, -1, 4], "to": [12, -1, 9], "block": "c"},
        {"op": "walls", "from": [7, 0, 4], "to": [12, 1, 9], "block": "w"},
        {"op": "fill", "from": [7, 2, 4], "to": [12, 2, 9], "block": "sp"},
        {"op": "block", "at": [9, 1, 4], "block": "gl"},
        {"op": "block", "at": [10, 1, 4], "block": "gl"},
        {"op": "block", "at": [8, 3, 4], "block": "lt"},
        # Background skyline cottages (z = 14..20, left & right framing gate)
        {"op": "walls", "from": [-12, 0, 15], "to": [-6, 3, 20], "block": "w"},
        {"op": "fill", "from": [-12, 4, 15], "to": [-6, 4, 20], "block": "sp"},
        {"op": "walls", "from": [6, 0, 15], "to": [12, 3, 20], "block": "w"},
        {"op": "fill", "from": [6, 4, 15], "to": [12, 4, 20], "block": "sp"},
        {"op": "fill", "from": [-14, 0, 16], "to": [-14, 4, 16], "block": "l"},
        {"op": "fill", "from": [-16, 3, 14], "to": [-12, 5, 18], "block": "lv"},
        # Meadow flora
        {"op": "block", "at": [-3, 0, -4], "block": "po"},
        {"op": "block", "at": [3, 0, -2], "block": "da"},
        {"op": "block", "at": [-3, 0, 8], "block": "sg"},
        {"op": "block", "at": [3, 0, 9], "block": "po"},
    ]
    return ops


def build_set(set_id: str, sky_preset: str, table_wide: int = 6, pillars: bool = False) -> dict:
    ops = base_ops()
    # Dinner table along z = -10 (6 blocks wide in main act, 2 blocks wide in payoff)
    if table_wide == 6:
        ops.append({"op": "fill", "from": [7, 0, -10], "to": [12, 0, -10], "block": "tb"})
        ops.append({"op": "block", "at": [9, 1, -10], "block": "lt"})
    else:
        ops.append({"op": "fill", "from": [9, 0, -10], "to": [10, 0, -10], "block": "tb"})
        ops.append({"op": "block", "at": [9, 1, -10], "block": "lt"})

    if pillars:
        # Four 2-block cobblestone pillars at [-1,0..1,2], [1,0..1,2], [-3,0..1,4], [3,0..1,4]
        for px, pz in [(-1, 2), (1, 2), (-3, 4), (3, 4)]:
            ops.append({"op": "fill", "from": [px, 0, pz], "to": [px, 1, pz], "block": "c"})

    props = [
        # Preload item textures into every staged set for Items.tsx throws & drops
        {"id": "prop-snowball", "item": "snowball", "at": [18.5, 0.2, 18.5], "heldBy": None, "facing": 0, "scale": 0.8},
        {"id": "prop-ingot", "item": "gold_ingot", "at": [18.0, 0.2, 18.5], "heldBy": None, "facing": 0, "scale": 0.9},
        {"id": "prop-nugget", "item": "gold_nugget", "at": [17.5, 0.2, 18.5], "heldBy": None, "facing": 0, "scale": 0.9},
        {"id": "prop-apple", "item": "golden_apple", "at": [17.0, 0.2, 18.5], "heldBy": None, "facing": 0, "scale": 0.9},
        {"id": "prop-pick", "item": "iron_pickaxe", "at": [-5.5, 1.15, 4.5], "heldBy": None, "facing": 35, "scale": 1.0},
    ]

    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": PALETTE,
        "ops": ops,
        "sky": {"preset": sky_preset, "fogNear": 26, "fogFar": 72},
        "mobs": [],
        "props": props,
        "characters": [],
        "cameras": [
            {"id": "wide", "position": [0.8, 1.85, -8.5], "lookAt": [0.0, 1.15, 0.5], "fov": 52},
            {"id": "close", "position": [1.1, 1.45, -3.5], "lookAt": [0.0, 1.15, 0.0], "fov": 44},
        ],
    }


def main() -> None:
    specs = [
        ("village-day", "day", 6, False),
        ("village-sunset", "sunset", 6, True),
        ("village-sunset-flat", "sunset", 2, False),
    ]
    for sid, sky, tbl, pil in specs:
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(build_set(sid, sky, table_wide=tbl, pillars=pil), indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name}")

    anchors = {
        "defaultSet": "village-day",
        "defaultCamera": "wide",
        "shotSets": {f"{i:02d}": ("village-day" if i <= 18 else ("village-sunset" if i <= 28 else "village-sunset-flat")) for i in range(1, 39)},
        "spots": {
            "kid-street": [0.0, 0.0, 0.0],
            "piglin-1": [-1.2, 0.0, 1.6],
            "piglin-2": [1.3, 0.0, 2.2],
            "dad-table": [9.5, 0.0, -11.4],
            "mum-table": [11.0, 0.0, -11.2],
            "kid-table": [9.5, 0.0, -8.4],
            "portal-dad": [-8.5, 0.0, -8.6],
            "portal-kid": [-7.4, 0.0, -8.2],
            "school-kid": [-8.0, 0.0, -5.2],
            "anvil-kid": [-5.2, 0.0, 4.0],
            "pillar-1": [-0.5, 2.0, 2.5],
            "pillar-2": [1.5, 2.0, 2.5],
            "pillar-3": [-2.5, 2.0, 4.5],
            "pillar-4": [3.5, 2.0, 4.5],
        },
        "cameras": {
            "wide": {"pos": [0.8, 1.85, -8.5], "look": [0.0, 1.15, 0.5], "fov": 52},
            "close": {"pos": [1.1, 1.45, -3.5], "look": [0.0, 1.15, 0.0], "fov": 44},
        },
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote anchors.json")


if __name__ == "__main__":
    main()
