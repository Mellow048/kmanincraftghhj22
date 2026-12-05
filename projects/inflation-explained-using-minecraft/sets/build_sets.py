#!/usr/bin/env python3
"""
build_sets.py — 2 staged worlds for `inflation-explained-using-minecraft`:

  1. market-square : bright daytime plaza, Felint's tool stall + the price board
  2. mine-morning  : the flooded emerald mine (the "opposite morning" for the last beat)

Explainer channel = `explainer-clean` shader, so the sets are deliberately bright, open and
low-clutter: everything the narrator names has to sit inside the 9:16 frame worth of the stall.

Block WHITELIST ONLY (common 1.20-1.21 blocks); anything unknown is printed, never silently dropped.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

SAFE = {
    "grass_block", "dirt", "dirt_path", "stone", "cobblestone", "mossy_cobblestone", "sand", "sandstone",
    "smooth_stone", "smooth_stone_slab", "stone_bricks", "oak_planks", "oak_log", "oak_leaves", "oak_slab",
    "oak_stairs", "oak_fence", "oak_fence_gate", "spruce_planks", "spruce_log", "spruce_leaves", "glass",
    "glass_pane", "lantern", "torch", "barrel", "hay_block", "water", "poppy", "dandelion", "short_grass",
    "white_wool", "yellow_wool", "emerald_block", "gold_block", "iron_block", "bookshelf", "crafting_table",
    "chest", "bell", "flower_pot", "coal_ore", "iron_ore", "deepslate", "cobblestone_stairs", "stone_slab",
    "oak_trapdoor", "ladder", "rail", "lily_pad", "gravel", "cobweb", "moss_block", "azalea_leaves",
}

OPS: list[dict] = []
MISSING: set[str] = set()


def _check(block: str) -> None:
    if block == "air":
        return
    base = block.split("[")[0]
    if base not in SAFE:
        MISSING.add(base)


def fill(a, b, k, p):
    _check(p[k]); OPS.append({"op": "fill", "from": list(a), "to": list(b), "block": k})


def walls(a, b, k, p):
    _check(p[k]); OPS.append({"op": "walls", "from": list(a), "to": list(b), "block": k})


def blk(a, k, p):
    _check(p[k]); OPS.append({"op": "block", "at": list(a), "block": k})


PAL = {
    "a": "air",
    "g": "grass_block",
    "d": "dirt",
    "p": "dirt_path",
    "c": "cobblestone",
    "ss": "smooth_stone",
    "ssl": "smooth_stone_slab",
    "sb": "stone_bricks",
    "op": "oak_planks",
    "ol": "oak_log",
    "lv": "oak_leaves",
    "os": "oak_slab",
    "ost": "oak_stairs",
    "of": "oak_fence",
    "sp": "spruce_planks",
    "sl": "spruce_log",
    "gl": "glass",
    "gp": "glass_pane",
    "la": "lantern",
    "tn": "torch",
    "ba": "barrel",
    "hy": "hay_block",
    "wa": "water",
    "po": "poppy",
    "da": "dandelion",
    "sg": "short_grass",
    "ww": "white_wool",
    "yw": "yellow_wool",
    "em": "emerald_block",
    "gb": "gold_block",
    "ib": "iron_block",
    "bs": "bookshelf",
    "ct": "crafting_table",
    "ch": "chest",
    "be": "bell",
    "co": "coal_ore",
    "io": "iron_ore",
    "ds": "deepslate",
    "gr": "gravel",
    "tr": "oak_trapdoor",
    "ld": "ladder",
    "lp": "lily_pad",
    "mb": "moss_block",
}


def build_market_square() -> dict:
    OPS.clear()
    # bright plaza floor
    fill((-30, -2, -30), (30, -2, 30), "d", PAL)
    fill((-30, -1, -30), (30, -1, 30), "g", PAL)
    fill((-14, -1, -6), (14, -1, 10), "ss", PAL)          # paved market square
    fill((-2, -1, -26), (2, -1, -6), "p", PAL)            # path in from town
    fill((-6, -1, 10), (-2, -1, 22), "p", PAL)            # path out to the mine

    # --- Felint's tool stall, centred at the origin, counter facing -z (camera side) -------------
    #   6 wide x 3 deep, oak, open front, bell + price board above
    for x in (-3, 2):
        fill((x, 0, -1), (x, 2, 1), "ol", PAL)
    fill((-3, 0, 1), (2, 0, 1), "op", PAL)
    walls((-3, 1, 1), (2, 2, 1), "op", PAL)
    fill((-4, 3, -1), (3, 3, 2), "sp", PAL)               # awning roof
    fill((-4, 2, -1), (3, 2, -1), "yw", PAL)              # striped awning front
    fill((-4, 2, 0), (3, 2, 0), "ww", PAL)
    # counter + the ten pickaxes laid on it
    fill((-3, 1, -1), (2, 1, -1), "os", PAL)
    for i, x in enumerate(range(-3, 3)):
        blk((x, 2, -1), "ssl", PAL)
    # back shelf with the stock + money box
    fill((-3, 1, 0), (2, 1, 0), "os", PAL)
    blk((-2, 2, 1), "em", PAL); blk((-1, 2, 1), "em", PAL)
    blk((0, 2, 1), "ib", PAL); blk((1, 2, 1), "gb", PAL)
    blk((2, 0, -2), "ba", PAL)                              # emerald barrel out front
    blk((3, 0, -2), "ch", PAL)
    # the PRICE BOARD above the stall (readable plane at y 2.55..3.0, z -0.55)
    fill((-3, 3, 0), (2, 3, 0), "sp", PAL)
    fill((-3, 4, 0), (2, 4, 0), "sp", PAL)
    blk((-2, 3, -1), "os", PAL); blk((1, 3, -1), "os", PAL)
    blk((0, 3, 0), "be", PAL)
    # lanterns so the stall reads in `explainer-clean` daylight
    blk((-3, 3, -1), "la", PAL); blk((2, 3, -1), "la", PAL)

    # --- the mine entrance in the far corner (why Sterling is buying a pickaxe) ----------------
    fill((-26, -1, 14), (-18, -1, 22), "gr", PAL)
    walls((-27, 0, 13), (-17, 2, 13), "sb", PAL)
    fill((-24, 0, 13), (-22, 1, 13), "a", PAL)
    blk((-25, 2, 12), "tn", PAL); blk((-21, 2, 12), "tn", PAL)
    blk((-23, 0, 11), "io", PAL); blk((-20, 0, 11), "co", PAL)

    # --- village dressing: cottages, trees, crowd pockets --------------------------------------
    for x0, z0 in ((-24, -24), (-13, -26), (14, -22), (24, -10), (-26, -6)):
        fill((x0, -1, z0), (x0 + 6, -1, z0 + 6), "op", PAL)
        walls((x0, 0, z0), (x0 + 6, 0, z0 + 6), "c", PAL)
        walls((x0, 1, z0), (x0 + 6, 3, z0 + 6), "op", PAL)
        fill((x0 - 1, 4, z0 - 1), (x0 + 7, 4, z0 + 7), "sp", PAL)
        fill((x0 + 2, 0, z0 + 6), (x0 + 3, 1, z0 + 6), "a", PAL)
        blk((x0 + 1, 2, z0 + 6), "gp", PAL); blk((x0 + 5, 2, z0 + 6), "gp", PAL)
        blk((x0 + 2, 3, z0 + 6), "la", PAL)
    for x, z in ((-18, 6), (18, -4), (10, 16), (-8, 18), (20, 12), (-22, 2)):
        blk((x, 0, z), "ol", PAL); blk((x, 1, z), "ol", PAL); blk((x, 2, z), "ol", PAL)
        fill((x - 2, 3, z - 2), (x + 2, 5, z + 2), "lv", PAL)
    # the crowd gathers on these paving pockets (never inside the stall footprint)
    fill((-9, -1, -4), (-5, -1, 4), "sb", PAL)
    fill((5, -1, -4), (9, -1, 4), "sb", PAL)
    for x in range(-12, 13, 4):
        blk((x, 0, -7), "po", PAL)
    return _wrap("market-square", "day", OPS, 46, 150,
                 cameras={"stall-front": ((0.0, 1.72, -7.4), [0.0, 1.30, 0.0], 46),
                          "stall-slide-l": ((-4.6, 1.70, -5.6), [0.4, 1.25, 0.0], 44),
                          "stall-slide-r": ((4.8, 1.70, -5.4), [-0.4, 1.25, 0.0], 44),
                          "board-cu": ((0.2, 1.85, -4.4), [0.0, 2.35, 0.0], 38),
                          "counter-cu": ((-2.0, 1.35, -3.2), [0.2, 1.15, -0.6], 40),
                          "crowd-wide": ((0.0, 2.2, -12.5), [0.0, 1.25, 0.0], 52),
                          "mine-wide": ((-16.0, 2.0, 4.0), [-23.0, 1.2, 15.0], 50),
                          "square-high": ((10.0, 4.6, -14.0), [0.0, 1.2, 2.0], 56)})


def build_mine_morning() -> dict:
    OPS.clear()
    # a gravel-and-deepslate shelf with the flooded emerald seam
    fill((-16, -2, -12), (16, -2, 16), "ds", PAL)
    fill((-16, -1, -12), (16, -1, 16), "gr", PAL)
    walls((-16, 0, 16), (16, 4, 16), "ds", PAL)
    walls((-16, 0, -12), (-16, 4, 16), "ds", PAL)
    walls((16, 0, -12), (16, 4, 16), "ds", PAL)
    fill((-12, -1, 9), (12, -1, 9), "wa", PAL)             # flood water
    fill((-12, -1, 8), (12, -1, 8), "gr", PAL)
    fill((-12, -1, 10), (12, -1, 10), "gr", PAL)
    fill((-1, -1, -8), (1, -1, 8), "gr", PAL)              # rail up the middle
    for z in range(-7, 8, 2):
        blk((0, 0, z), "ld", PAL)
    # emerald seam in the back wall, half under the water
    for x in range(-9, 10, 3):
        blk((x, 0, 14), "em", PAL); blk((x, 1, 14), "em", PAL)
        blk((x + 1, 0, 15), "em", PAL)
    for x in (-13, -10, 10, 13):
        blk((x, 0, 6), "co", PAL); blk((x, 1, 5), "io", PAL)
    # mine props: broken cart rails, lanterns, moss on the wet stone
    blk((-6, 0, 4), "ba", PAL); blk((-7, 0, 5), "ba", PAL)
    blk((-8, 2, 12), "la", PAL); blk((8, 2, 12), "la", PAL)
    blk((6, -1, 6), "mb", PAL); blk((-9, -1, 5), "mb", PAL)
    blk((-4, -1, 10), "lp", PAL); blk((5, -1, 10), "lp", PAL)
    fill((-14, 0, -12), (-6, 0, -12), "sb", PAL)
    return _wrap("mine-morning", "day", OPS, 30, 110,
                 cameras={"mine-wide": ((0.0, 2.1, -9.0), [0.0, 1.2, 10.0], 52),
                          "seam-cu": ((0.0, 1.4, 6.0), [0.0, 0.9, 14.0], 44),
                          "water-low": ((4.0, 1.2, 2.0), [-2.0, 0.4, 9.0], 46),
                          "mine-side": ((11.0, 1.9, 2.0), [0.0, 1.15, 9.0], 48)})


def _wrap(set_id: str, preset: str, ops: list[dict], fog_near: int, fog_far: int, *, cameras: dict) -> dict:
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": dict(PAL),
        "ops": list(ops),
        "sky": {"preset": preset, "fogNear": fog_near, "fogFar": fog_far},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": [{"id": cid, "position": list(pos), "lookAt": list(look), "fov": fov}
                    for cid, (pos, look, fov) in cameras.items()],
    }


def main() -> None:
    for name, fn in (("market-square", build_market_square), ("mine-morning", build_mine_morning)):
        (HERE / f"{name}.voxel.json").write_text(json.dumps(fn(), indent=1) + "\n", encoding="utf-8")
        print(f"wrote sets/{name}.voxel.json")

    anchors = {
        "defaultSet": "market-square",
        "defaultCamera": "stall-front",
        "spots": {
            "felint-stall": [0.0, 0.0, 1.4],
            "sterling-front": [0.0, 0.0, -3.4],
            "sterling-side": [3.0, 0.0, -3.2],
            "buyer-a": [-3.4, 0.0, -3.8],
            "buyer-b": [4.2, 0.0, -4.0],
            "buyer-c": [-5.6, 0.0, -2.2],
            "crowd-l": [-7.0, 0.0, 0.0],
            "crowd-r": [7.0, 0.0, 0.0],
            "mine-mouth": [-23.0, 0.0, 11.0],
            "mine-kid": [0.0, 0.0, 6.0],
        },
        "cameras": {
            "stall-front": {"pos": [0.0, 1.72, -7.4], "look": [0.0, 1.30, 0.0], "fov": 46},
            "stall-slide-l": {"pos": [-4.6, 1.70, -5.6], "look": [0.4, 1.25, 0.0], "fov": 44},
            "stall-slide-r": {"pos": [4.8, 1.70, -5.4], "look": [-0.4, 1.25, 0.0], "fov": 44},
            "board-cu": {"pos": [0.2, 1.85, -4.4], "look": [0.0, 2.35, 0.0], "fov": 38},
            "counter-cu": {"pos": [-2.0, 1.35, -3.2], "look": [0.2, 1.15, -0.6], "fov": 40},
            "crowd-wide": {"pos": [0.0, 2.2, -12.5], "look": [0.0, 1.25, 0.0], "fov": 52},
            "mine-wide": {"pos": [-16.0, 2.0, 4.0], "look": [-23.0, 1.2, 15.0], "fov": 50},
            "square-high": {"pos": [10.0, 4.6, -14.0], "look": [0.0, 1.2, 2.0], "fov": 56},
            "seam-cu": {"pos": [0.0, 1.4, 6.0], "look": [0.0, 0.9, 14.0], "fov": 44},
            "water-low": {"pos": [4.0, 1.2, 2.0], "look": [-2.0, 0.4, 9.0], "fov": 46},
        },
    }
    (HERE / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote sets/anchors.json")
    print("all blocks in the safe whitelist" if not MISSING else f"!! unverified: {sorted(MISSING)}")


if __name__ == "__main__":
    main()
