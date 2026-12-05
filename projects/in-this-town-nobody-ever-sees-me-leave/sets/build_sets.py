#!/usr/bin/env python3
"""
build_sets.py — 3 staged worlds for `in-this-town-nobody-ever-sees-me-leave`:

  1. town-gate  : floodlit dusk village gate, the bench the mayor sits on, the road out
  2. night-road : the self-folding road (torch anchors, water pool, forest wall)
  3. town-dawn  : the same gate at sunrise, lanterns still warm, crowd waiting

Origin (0,0,0) is the gate spot; the road runs south along +z.
Block WHITELIST ONLY (common 1.20-1.21 blocks) + optional `palette.json` extension;
anything unknown is collected and printed so nothing is silently missing.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Blocks we rely on; all exist in vanilla 1.20-1.21.
SAFE = {
    "grass_block", "dirt", "coarse_dirt", "dirt_path", "podzol", "stone", "cobblestone", "mossy_cobblestone",
    "gravel", "sand", "sandstone", "oak_planks", "oak_log", "oak_leaves", "oak_slab", "oak_stairs", "oak_fence",
    "spruce_planks", "spruce_log", "spruce_leaves", "cobblestone_wall", "stone_bricks", "mossy_stone_bricks",
    "iron_bars", "glass", "lantern", "torch", "barrel", "hay_block", "water", "lily_pad", "poppy", "dandelion",
    "short_grass", "tall_grass", "fern", "bell", "campfire", "white_wool", "cobblestone_stairs", "cobweb",
}

# helpers ------------------------------------------------------------------------------------------------------
OPS: list[dict] = []
MISSING: set[str] = set()


def _check(key: str, block: str) -> None:
    if block == "air":
        return
    base = block.split("[")[0]
    if base not in SAFE and base not in EXTRA:
        MISSING.add(base)


def fill(a, b, k, p):
    if k in p:
        _check(k, p[k])
    OPS.append({"op": "fill", "from": list(a), "to": list(b), "block": k})


def walls(a, b, k, p):
    if k in p:
        _check(k, p[k])
    OPS.append({"op": "walls", "from": list(a), "to": list(b), "block": k})


def blk(a, k, p):
    if k in p:
        _check(k, p[k])
    OPS.append({"op": "block", "at": list(a), "block": k})


# palette extension (optional file next to this script) ---------------------------------------------------------
EXTRA: set[str] = set()
_EXTRA_PATH = HERE / "palette.json"
if _EXTRA_PATH.exists():
    EXTRA = {b.split("[")[0] for b in json.loads(_EXTRA_PATH.read_text()).get("blocks", [])}

# Shared palette ------------------------------------------------------------------------------------------------
PAL = {
    "a": "air",  # never looked up in the manifest
    "g": "grass_block",
    "d": "dirt",
    "cd": "coarse_dirt",
    "p": "dirt_path",
    "c": "cobblestone",
    "m": "mossy_cobblestone",
    "cw": "cobblestone_wall",
    "sb": "stone_bricks",
    "op": "oak_planks",
    "ol": "oak_log",
    "lv": "oak_leaves",
    "os": "oak_slab",
    "of": "oak_fence",
    "sp": "spruce_planks",
    "sl": "spruce_log",
    "sv": "spruce_leaves",
    "gl": "glass",
    "ib": "iron_bars",
    "la": "lantern",
    "tn": "torch",
    "ba": "barrel",
    "hy": "hay_block",
    "wa": "water",
    "lp": "lily_pad",
    "po": "poppy",
    "da": "dandelion",
    "sg": "short_grass",
    "be": "bell",
    "cf": "campfire",
    "ww": "white_wool",
    "cs": "cobblestone_stairs",
}


def _ground(radius: int, road_to: int) -> None:
    """grass plains with a dirt road running south from the gate (z = 0 -> road_to)."""
    fill((-radius, -2, -radius), (radius, -2, radius), "d", PAL)
    fill((-radius, -1, -radius), (radius, -1, radius), "g", PAL)
    fill((-2, -1, 1), (2, -1, road_to), "p", PAL)          # the outgoing road
    fill((-2, -1, -road_to), (2, -1, -1), "p", PAL)        # the road back into town


def _gatehouse(night: bool) -> None:
    # two stone pillars + an arch over the road, the town wall either side
    for x in (-4, 3):
        fill((x, 0, -1), (x + 1, 4, 0), "c", PAL)
        fill((x, 0, -1), (x + 1, 0, 0), "m", PAL)
        blk((x, 5, -1), "cw", PAL)
        blk((x + 1, 5, -1), "cw", PAL)
    fill((-4, 5, -1), (4, 5, 0), "sb", PAL)               # lintel
    blk((0, 5, 0), "la", PAL) if not night else blk((0, 5, 0), "la", PAL)
    # wall running east/west, with a gap at the road
    walls((-26, 0, -1), (-5, 3, 0), "c", PAL)
    walls((4, 0, -1), (26, 3, 0), "c", PAL)
    fill((-26, 4, -1), (-5, 4, 0), "cw", PAL)
    fill((4, 4, -1), (26, 4, 0), "cw", PAL)
    # the bell over the gate, on a little frame
    blk((-2, 6, 0), "of", PAL); blk((1, 6, 0), "of", PAL)
    blk((-1, 6, 0), "os", PAL); blk((0, 6, 0), "os", PAL)
    blk((0, 7, 0), "be", PAL)
    # mayor's bench outside the pillar, facing the road
    blk((6, 0, 2), "os", PAL); blk((7, 0, 2), "os", PAL)
    blk((6, 1, 3), "os", PAL)
    blk((8, 0, 2), "la", PAL) if night else blk((8, 1, 2), "tn", PAL)
    # barrels + hay by the gate (a town that trades)
    blk((-7, 0, 2), "ba", PAL); blk((-6, 0, 2), "ba", PAL)
    fill((-8, 0, 3), (-8, 1, 3), "hy", PAL)
    blk((-5, 0, 4), "po", PAL); blk((5, 0, 4), "da", PAL)
    # lamp posts down the inside road
    for z in (-4, -8, -12):
        blk((3, 0, z), "ol", PAL); blk((3, 1, z), "ol", PAL); blk((3, 2, z), "ol", PAL)
        blk((3, 3, z), "la", PAL)
        blk((-3, 0, z + 2), "ol", PAL); blk((-3, 1, z + 2), "ol", PAL); blk((-3, 2, z + 2), "ol", PAL)
        blk((-3, 3, z + 2), "la", PAL)


def _cottages() -> None:
    """two cottages either side of the inside road, doors facing it (no door in the road corridor)."""
    for side, x0 in ((-1, -13), (1, 7)):
        x1 = x0 + 5 if side == 1 else x0 + 5
        z0, z1 = -14, -7
        fill((x0, -1, z0), (x1, -1, z1), "op", PAL)
        walls((x0, 0, z0), (x1, 0, z1), "c", PAL)
        walls((x0, 1, z0), (x1, 3, z1), "op", PAL)
        fill((x0 - 1, 4, z0 - 1), (x1 + 1, 4, z1 + 1), "sp", PAL)
        fill((x0, 0, z1), (x1, 1, z1), "a", PAL)                      # hollow the inside
        blk((x0 + 2, 0, z1), "a", PAL); blk((x0 + 2, 1, z1), "a", PAL)  # doorway on the road side
        blk((x0 + 1, 2, z1), "gl", PAL); blk((x0 + 3, 2, z1), "gl", PAL)
        blk((x0 + 2, 3, z1), "la", PAL)


def build_town_gate() -> dict:
    OPS.clear()
    _ground(30, 26)
    _gatehouse(night=False)
    _cottages()
    # treeline behind the town so the horizon is never empty
    for x in range(-26, 27, 4):
        for z in (-22, -26, -30):
            blk((x, 0, z), "ol", PAL); blk((x, 1, z), "ol", PAL); blk((x, 2, z), "ol", PAL)
            fill((x - 2, 3, z - 2), (x + 2, 5, z + 2), "lv", PAL)
    return _wrap("town-gate", "day", OPS, 34, 110,
                 cameras={"gate-wide": ((10.0, 3.2, -14.0), [0.0, 1.4, 0.0], 54),
                          "gate-mayor": ((2.4, 1.62, 6.2), [6.6, 1.15, 2.2], 46),
                          "gate-road": ((-1.2, 1.95, -6.0), [0.2, 1.25, 6.0], 56),
                          "gate-close": ((-2.6, 1.6, 3.4), [0.6, 1.45, 0.2], 42)})


def build_night_road() -> dict:
    OPS.clear()
    _ground(34, 44)
    # the road keeps going out of town, then bends west so it "goes on forever"
    fill((-2, -1, 27), (2, -1, 44), "p", PAL)
    # forest wall either side of the road, getting denser further out
    for z in range(2, 46, 3):
        for x in (-10, -7, 8, 11):
            blk((x, 0, z), "ol", PAL); blk((x, 1, z), "ol", PAL); blk((x, 2, z), "ol", PAL)
            fill((x - 2, 3, z - 2), (x + 2, 5, z + 2), "sv", PAL)
        if z > 20:   # the deep part of the forest closes in on the road
            blk((-4, 0, z), "ol", PAL); blk((-4, 1, z), "ol", PAL)
            blk((5, 0, z), "sl", PAL); blk((5, 1, z), "sl", PAL)
    # torch anchors the walker leaves behind (props sit on these)
    for z in (8, 16, 24, 32):
        blk((-3, 0, z), "ol", PAL); blk((-3, 1, z), "tn", PAL)
    # the water pool where the follower shows up (still water, low bank)
    fill((-14, -2, 30), (-6, -2, 38), "d", PAL)
    fill((-14, -1, 30), (-6, -1, 38), "wa", PAL)
    fill((-14, -1, 29), (-6, -1, 29), "m", PAL)
    fill((-14, -1, 39), (-6, -1, 39), "m", PAL)
    blk((-9, -1, 34), "lp", PAL); blk((-11, -1, 36), "lp", PAL)
    # a lean-to shelter where the villager waits (warm light, out of the road)
    fill((6, -1, 34), (11, -1, 40), "op", PAL)
    walls((6, 0, 40), (11, 2, 40), "sp", PAL)
    walls((6, 0, 34), (6, 2, 40), "sp", PAL)
    walls((11, 0, 34), (11, 2, 40), "sp", PAL)
    fill((6, 0, 34), (11, 1, 34), "a", PAL)
    fill((6, 3, 33), (11, 3, 41), "sv", PAL)
    blk((8, 0, 38), "cf", PAL)
    blk((9, 1, 36), "la", PAL)
    for z in (12, 22, 40):
        blk((4, 0, z), "po", PAL); blk((-5, 0, z + 1), "da", PAL)
    return _wrap("night-road", "night", OPS, 22, 92,
                 cameras={"road-walk": ((0.6, 1.75, 4.0), [0.0, 1.30, 12.0], 54),
                          "road-back": ((-1.4, 1.70, 14.0), [0.2, 1.25, 4.0], 52),
                          "road-pool": ((-3.0, 1.85, 40.0), [-10.0, 1.05, 33.0], 48),
                          "road-shelter": ((2.0, 1.80, 30.0), [8.5, 1.35, 37.0], 46),
                          "road-far": ((6.0, 3.4, 18.0), [0.0, 1.2, 34.0], 54)})


def build_town_dawn() -> dict:
    OPS.clear()
    _ground(30, 26)
    _gatehouse(night=True)
    _cottages()
    # sunrise dressing: banners of wool on the wall + extra lanterns on the road home
    for x in range(-20, 21, 8):
        fill((x, 2, 1), (x, 3, 1), "ww", PAL)
    for z in (-2, -6, -10):
        blk((1, 0, z), "la", PAL)
    for x in range(-22, 23, 5):
        blk((x, 0, -25), "po", PAL); blk((x + 2, 0, -26), "da", PAL)
    return _wrap("town-dawn", "sunset", OPS, 34, 120,
                 cameras={"dawn-crowd": ((6.0, 1.90, -9.0), [0.4, 1.25, 1.0], 52),
                          "dawn-gate": ((-3.2, 1.65, 5.0), [0.6, 1.35, 0.0], 46),
                          "dawn-mayor": ((3.0, 1.70, 5.4), [6.6, 1.20, 2.2], 44),
                          "dawn-wide": ((12.0, 3.6, -16.0), [0.0, 1.3, 2.0], 56)})


def _wrap(set_id: str, preset: str, ops: list[dict], fog_near: int, fog_far: int, *, cameras: dict) -> dict:
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": {k: v for k, v in PAL.items()},
        "ops": list(ops),
        "sky": {"preset": preset, "fogNear": fog_near, "fogFar": fog_far},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": [{"id": cid, "position": list(pos), "lookAt": list(look), "fov": fov}
                    for cid, (pos, look, fov) in cameras.items()],
    }


def main() -> None:
    sets = {"town-gate": build_town_gate, "night-road": build_night_road, "town-dawn": build_town_dawn}
    for name, fn in sets.items():
        (HERE / f"{name}.voxel.json").write_text(json.dumps(fn(), indent=1) + "\n", encoding="utf-8")
        print(f"wrote sets/{name}.voxel.json")

    anchors = {
        "defaultSet": "town-gate",
        "defaultCamera": "gate-road",
        "spots": {
            "kid-gate": [0.6, 0.0, 3.0],
            "kid-bench": [4.6, 0.0, 3.4],
            "mayor-bench": [6.9, 0.0, 3.3],
            "kid-leaving": [0.0, 0.0, 6.5],
            "road-kid": [0.0, 0.0, 12.0],
            "road-follow": [0.0, 0.0, 22.0],
            "road-pool-kid": [-5.2, 0.0, 33.0],
            "shelter-man": [8.6, 0.0, 37.0],
            "dawn-kid": [0.4, 0.0, 3.6],
            "dawn-mayor": [6.9, 0.0, 3.3],
            "dawn-line-a": [4.2, 0.0, 4.6],
            "dawn-line-b": [-3.0, 0.0, 4.2],
        },
        "cameras": {
            "gate-wide": {"pos": [10.0, 3.2, -14.0], "look": [0.0, 1.4, 0.0], "fov": 54},
            "gate-mayor": {"pos": [2.4, 1.62, 6.2], "look": [6.6, 1.15, 2.2], "fov": 46},
            "gate-road": {"pos": [-1.2, 1.95, -6.0], "look": [0.2, 1.25, 6.0], "fov": 56},
            "gate-close": {"pos": [-2.6, 1.6, 3.4], "look": [0.6, 1.45, 0.2], "fov": 42},
            "road-walk": {"pos": [0.6, 1.75, 4.0], "look": [0.0, 1.30, 12.0], "fov": 54},
            "road-back": {"pos": [-1.4, 1.70, 14.0], "look": [0.2, 1.25, 4.0], "fov": 52},
            "road-pool": {"pos": [-3.0, 1.85, 40.0], "look": [-10.0, 1.05, 33.0], "fov": 48},
            "road-shelter": {"pos": [2.0, 1.80, 30.0], "look": [8.5, 1.35, 37.0], "fov": 46},
            "road-far": {"pos": [6.0, 3.4, 18.0], "look": [0.0, 1.2, 34.0], "fov": 54},
            "dawn-crowd": {"pos": [6.0, 1.90, -9.0], "look": [0.4, 1.25, 1.0], "fov": 52},
            "dawn-gate": {"pos": [-3.2, 1.65, 5.0], "look": [0.6, 1.35, 0.0], "fov": 46},
            "dawn-mayor": {"pos": [3.0, 1.70, 5.4], "look": [6.6, 1.20, 2.2], "fov": 44},
            "dawn-wide": {"pos": [12.0, 3.6, -16.0], "look": [0.0, 1.3, 2.0], "fov": 56},
        },
    }
    (HERE / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote sets/anchors.json")

    if MISSING:
        print("\n!! NOT VERIFIED AGAINST A MANIFEST (add to sets/palette.json if the gate complains):")
        for b in sorted(MISSING):
            print("   -", b)
    else:
        print("all blocks are in the safe whitelist")


if __name__ == "__main__":
    main()
