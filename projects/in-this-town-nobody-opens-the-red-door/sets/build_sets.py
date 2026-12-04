#!/usr/bin/env python3
"""
build_sets.py — Build the 3 staged worlds + anchors.json for
`in-this-town-nobody-opens-the-red-door`:
  1. village-day   : Sunny Plains street + open oak houses + forbidden crimson house + barrel
  2. porch-inside  : Shaded potion/lantern room behind the crimson door (daylight vs shadow)
  3. village-night : Lantern-lit sunrise/night village payoff with IttKid + cured Dad

Every side character uses the skill's real Java villagers & zombie_villager overlays.
Our main character uses `wide/itt-kid`.
"""
from __future__ import annotations

import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent


def base_village_ops():
    pal = {
        "a": "air",
        "g": "grass_block",
        "d": "dirt",
        "p": "dirt_path",
        "c": "cobblestone",
        "w": "oak_planks",
        "l": "oak_log",
        "s": "spruce_planks",
        "dl": "dark_oak_log",
        "cr": "crimson_planks",
        "rw": "red_wool",
        "lv": "oak_leaves",
        "sg": "short_grass",
        "po": "poppy",
        "da": "dandelion",
        "gl": "glass",
        "tg": "tinted_glass",
        "sb": "oak_slab",
        "ba": "barrel",
        "la": "lantern",
        "tn": "wall_torch[facing=north]",
    }
    ops = []
    fill = lambda a, b, k: ops.append({"op": "fill", "from": list(a), "to": list(b), "block": k})
    blk = lambda a, k: ops.append({"op": "block", "at": list(a), "block": k})
    walls = lambda a, b, k: ops.append({"op": "walls", "from": list(a), "to": list(b), "block": k})

    # Ground + cobblestone center path leading straight to the crimson house
    fill((-28, -2, -26), (28, -2, 28), "d")
    fill((-28, -1, -26), (28, -1, 28), "g")
    fill((-1, -1, -20), (1, -1, 6), "p")
    fill((-2, -1, 3), (2, -1, 7), "c")

    # Left open-door oak village cottage (contrast with the sealed crimson house)
    fill((-11, -1, -4), (-5, -1, 2), "w")
    walls((-11, 0, -4), (-5, 0, 2), "c")
    walls((-11, 1, -4), (-5, 3, 2), "w")
    fill((-12, 4, -5), (-4, 4, 3), "s")
    fill((-5, 0, -1), (-5, 1, -1), "a")  # wide open doorway!
    blk((-5, 1, -3), "gl"); blk((-5, 2, -3), "gl")

    # Right open market stall & oak cottage
    fill((5, -1, -4), (11, -1, 2), "w")
    walls((5, 0, -4), (11, 0, 2), "c")
    walls((5, 1, -4), (11, 3, 2), "w")
    fill((4, 4, -5), (12, 4, 3), "s")
    fill((5, 0, -1), (5, 1, -1), "a")    # wide open doorway!
    blk((5, 1, 1), "gl"); blk((5, 2, 1), "gl")

    # THE FORBIDDEN CRIMSON HOUSE at end of street (x -4..4, z 8..16)
    fill((-4, -1, 8), (4, -1, 16), "cr")
    walls((-4, 0, 8), (4, 0, 16), "c")
    walls((-4, 1, 8), (4, 4, 16), "cr")
    for x in (-4, 4):
        for z in (8, 16):
            fill((x, 0, z), (x, 4, z), "dl")
    fill((-5, 5, 7), (5, 5, 17), "dl")
    fill((-4, 6, 8), (4, 6, 16), "cr")
    # Bright sealed crimson door at (0, 0..1, 8) + dark tinted shutters
    fill((0, 0, 8), (0, 1, 8), "rw")
    blk((0, 2, 8), "rw")
    for x in (-2, 2):
        fill((x, 1, 8), (x, 2, 8), "tg")

    # Low wooden perimeter curb + Barrels cleanly out on porch wings (center corridor wide open!)
    fill((-5, 0, 5), (-3, 0, 5), "sb")
    fill((3, 0, 5), (5, 0, 5), "sb")
    blk((-2, 0, 6), "ba")
    blk((2, 0, 6), "ba")
    blk((-3, 0, 7), "c")
    blk((-3, 1, 7), "la")

    # Trees framing both sides for vertical 9:16 depth
    trees = [(-13, 6), (13, 7), (-10, 15), (10, 15), (-14, -11), (14, -10)]
    for tx, tz in trees:
        fill((tx - 2, 3, tz - 2), (tx + 2, 4, tz + 2), "lv")
        fill((tx - 1, 5, tz - 1), (tx + 1, 6, tz + 1), "lv")
        fill((tx, 0, tz), (tx, 4, tz), "l")

    rng = random.Random(19)
    keep_out = lambda x, z: (-3 <= x <= 3 and -16 <= z <= 17) or (-12 <= x <= 12 and -6 <= z <= 4) or (-5 <= x <= 5 and 4 <= z <= 17)
    for _ in range(220):
        x, z = rng.randint(-22, 22), rng.randint(-18, 22)
        if not keep_out(x, z):
            blk((x, 0, z), rng.choice(["sg", "sg", "sg", "po", "da"]))
    blk((1, 2, 7), "tn")
    return pal, ops


def build_village_day():
    pal, ops = base_village_ops()
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": "village-day",
        "theme": "village",
        "mcVersion": "any",
        "palette": pal,
        "ops": ops,
        "sky": {"preset": "day", "fogNear": 28, "fogFar": 76},
        "mobs": [
            {"id": "farmer", "mob": "villager", "overlays": ["type/plains", "profession/farmer"], "at": [-2.2, 0, 4.0], "facing": 155, "action": "idle"},
            {"id": "lib", "mob": "villager", "overlays": ["type/plains", "profession/librarian"], "at": [2.2, 0, 1.5], "facing": -145, "action": "idle"},
            {"id": "cleric", "mob": "villager", "overlays": ["type/plains", "profession/cleric"], "at": [-3.0, 0, -2.0], "facing": 115, "action": "idle"},
        ],
        "props": [
            {"id": "apple-prop", "item": "golden_apple", "at": [-1.5, 1.05, 6.5], "heldBy": None, "facing": 0, "scale": 1.0}
        ],
        "characters": [],
        "cameras": [
            {"id": "hook-wide", "position": [2.2, 2.2, -4.5], "lookAt": [0.0, 1.6, 8.0], "fov": 46},
            {"id": "porch-close", "position": [-0.2, 1.5, 2.8], "lookAt": [0.0, 1.4, 8.0], "fov": 36},
        ],
    }


def build_village_night():
    pal, ops = base_village_ops()
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": "village-night",
        "theme": "village",
        "mcVersion": "any",
        "palette": pal,
        "ops": ops,
        "sky": {"preset": "night", "fogNear": 22, "fogFar": 62},
        "mobs": [
            {"id": "farmer", "mob": "villager", "overlays": ["type/plains", "profession/farmer"], "at": [-2.5, 0, 3.8], "facing": 135, "action": "idle"},
            {"id": "lib", "mob": "villager", "overlays": ["type/plains", "profession/librarian"], "at": [2.4, 0, 3.2], "facing": -140, "action": "idle"},
        ],
        "props": [
            {"id": "apple-payoff", "item": "golden_apple", "at": [-1.5, 1.05, 6.5], "heldBy": None, "facing": 0, "scale": 1.1}
        ],
        "characters": [],
        "cameras": [
            {"id": "payoff-wide", "position": [2.5, 2.1, -3.5], "lookAt": [-0.5, 1.3, 6.0], "fov": 44},
        ],
    }


def build_porch_inside():
    pal = {
        "a": "air",
        "cr": "crimson_planks",
        "dl": "dark_oak_log",
        "w": "oak_planks",
        "bk": "bookshelf",
        "ba": "barrel",
        "la": "lantern",
        "rw": "red_wool",
        "gl": "gold_block",
    }
    ops = []
    fill = lambda a, b, k: ops.append({"op": "fill", "from": list(a), "to": list(b), "block": k})
    blk = lambda a, k: ops.append({"op": "block", "at": list(a), "block": k})
    walls = lambda a, b, k: ops.append({"op": "walls", "from": list(a), "to": list(b), "block": k})

    # Spacious interior room so push/pull/orbit cameras stay far inside walls (x -7..7, z -8..8, y 0..6)
    fill((-7, -1, -8), (7, -1, 8), "w")
    walls((-7, 0, -8), (7, 5, 8), "cr")
    fill((-7, 6, -8), (7, 6, 8), "dl")
    fill((-5, 0, 6), (-2, 2, 7), "bk")
    fill((2, 0, 6), (5, 1, 7), "ba")
    blk((0, 0, 6), "gl")
    blk((-3, 3, 4), "la")
    blk((3, 3, 4), "la")
    fill((0, 0, -8), (0, 2, -8), "a")
    blk((-1, 1, -8), "rw"); blk((1, 1, -8), "rw")

    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": "porch-inside",
        "theme": "cave",
        "mcVersion": "any",
        "palette": pal,
        "ops": ops,
        "sky": {"preset": "cave", "fogNear": 16, "fogFar": 44},
        "mobs": [
            {"id": "dad-zv", "mob": "zombie_villager", "overlays": ["type/plains", "profession/farmer"], "at": [0.4, 0, 3.0], "facing": 180, "action": "idle"},
        ],
        "props": [],
        "characters": [],
        "cameras": [
            {"id": "inside-reveal", "position": [-0.4, 1.55, -4.5], "lookAt": [0.2, 1.3, 2.5], "fov": 48},
        ],
    }


def main():
    for name, fn in [("village-day", build_village_day), ("village-night", build_village_night), ("porch-inside", build_porch_inside)]:
        (HERE / f"{name}.voxel.json").write_text(json.dumps(fn(), indent=1) + "\n", encoding="utf-8")
        print(f"wrote sets/{name}.voxel.json")

    anchors = {
        "defaultSet": "village-day",
        "defaultCamera": "hook-wide",
        "spots": {
            "kid-street": [0.0, 0.0, 0.0],
            "kid-lib": [0.8, 0.0, 1.2],
            "kid-porch": [0.5, 0.0, 6.2],
            "kid-inside": [-1.2, 0.0, -0.5],
            "kid-night": [-0.4, 0.0, 4.5],
        },
        "cameras": {
            "hook-wide": {"pos": [2.2, 2.3, -5.2], "look": [0.0, 1.55, 7.5], "fov": 46},
            "door-close": {"pos": [-1.4, 1.5, 2.2], "look": [0.2, 1.35, 7.5], "fov": 38},
            "fence-low": {"pos": [2.8, 1.4, -0.8], "look": [-0.2, 1.2, 5.0], "fov": 44},
            "lib-two": {"pos": [-0.8, 1.65, -3.2], "look": [1.5, 1.4, 1.3], "fov": 40},
            "lib-cu": {"pos": [0.2, 1.62, -2.5], "look": [2.0, 1.55, 1.5], "fov": 36},
            "kid-cu": {"pos": [-0.5, 1.52, -2.8], "look": [0.8, 1.38, 1.2], "fov": 36},
            "market-side": {"pos": [-3.2, 2.0, -7.2], "look": [0.0, 1.3, 1.5], "fov": 44},
            "porch-sneak": {"pos": [2.2, 1.5, 1.8], "look": [0.3, 1.25, 6.8], "fov": 42},
            "inside-reveal": {"pos": [-0.2, 1.55, -5.0], "look": [0.0, 1.35, 2.5], "fov": 48},
            "inside-potion": {"pos": [-3.4, 1.65, -2.8], "look": [0.5, 1.3, 4.5], "fov": 46},
            "night-payoff": {"pos": [2.4, 2.0, -2.2], "look": [-0.4, 1.3, 5.2], "fov": 42},
            "payoff-wide": {"pos": [2.5, 2.1, -3.5], "look": [-0.5, 1.3, 6.0], "fov": 44},
        },
    }
    (HERE / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote sets/anchors.json")


if __name__ == "__main__":
    main()
