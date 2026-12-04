#!/usr/bin/env python3
"""
build_sets.py — Build the 3 staged worlds + anchors.json for
`in-this-town-nobody-opens-the-red-door`:
  1. village-day   : Sunny 10m-wide village plaza + open oak cottages + crimson_door + iron-barred windows + barrel
  2. porch-inside  : Shaded potion/lantern room behind the crimson door (sunlit exit vs brewing table)
  3. village-night : Lantern-lit village payoff with IttKid, cured Dad, two golden apples, Farmer & Librarian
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
        "cd0": "crimson_door[facing=north,half=lower,hinge=left,open=false]",
        "cd1": "crimson_door[facing=north,half=upper,hinge=left,open=false]",
        "it": "iron_trapdoor[facing=north,half=bottom,open=true]",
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

    # Ground + cobblestone street leading straight to the crimson house (10m clear street x=-4..4)
    fill((-28, -2, -26), (28, -2, 28), "d")
    fill((-28, -1, -26), (28, -1, 28), "g")
    fill((-1, -1, -20), (1, -1, 6), "p")
    fill((-2, -1, 3), (2, -1, 7), "c")

    # Left open-door oak village cottage (x = -11..-5, z = -3..4) -> street clearing x=-4..4 stays open!
    fill((-11, -1, -3), (-5, -1, 4), "w")
    walls((-11, 0, -3), (-5, 0, 4), "c")
    walls((-11, 1, -3), (-5, 3, 4), "w")
    fill((-12, 4, -4), (-4, 4, 5), "s")
    fill((-8, 0, -3), (-7, 1, -3), "a")  # 2-block-wide south-facing open doorway clearly visible in establishing vista!
    fill((-5, 0, 0), (-5, 1, 0), "a")    # street-facing open doorway!
    blk((-5, 1, -2), "gl"); blk((-5, 2, -2), "gl")
    blk((-7, 2, -2), "la")

    # Right open oak cottage (x = 5..11, z = -3..4)
    fill((5, -1, -3), (11, -1, 4), "w")
    walls((5, 0, -3), (11, 0, 4), "c")
    walls((5, 1, -3), (11, 3, 4), "w")
    fill((4, 4, -4), (12, 4, 5), "s")
    fill((7, 0, -3), (7, 1, -3), "a")    # south-facing open doorway
    fill((5, 0, 0), (5, 1, 0), "a")      # street-facing open doorway
    blk((5, 1, -2), "gl"); blk((5, 2, -2), "gl")
    blk((7, 2, -1), "la")

    # THE FORBIDDEN CRIMSON HOUSE at end of street (x -4..4, z 8..16)
    fill((-4, -1, 8), (4, -1, 16), "cr")
    walls((-4, 0, 8), (4, 0, 16), "c")
    walls((-4, 1, 8), (4, 4, 16), "cr")
    for x in (-4, 4):
        for z in (8, 16):
            fill((x, 0, z), (x, 4, z), "dl")
    fill((-5, 5, 7), (5, 5, 17), "dl")
    fill((-4, 6, 8), (4, 6, 16), "cr")
    # Real 3D Crimson Door at (0, 0..1, 8) + dark log doorframe
    fill((-1, 0, 8), (-1, 2, 8), "dl")
    fill((1, 0, 8), (1, 2, 8), "dl")
    blk((0, 0, 8), "cd0")
    blk((0, 1, 8), "cd1")
    blk((0, 2, 8), "cr")
    # Iron bars (open vertical iron trapdoors) over tinted glass windows on both sides
    for x in (-2, -3, 2, 3):
        fill((x, 1, 8), (x, 2, 8), "tg")
        fill((x, 1, 7), (x, 2, 7), "it")

    # Low wooden fence border at z=3 (open center path at x=-1..1)
    fill((-4, 0, 3), (-2, 0, 3), "sb")
    fill((2, 0, 3), (4, 0, 3), "sb")
    blk((-2, 0, 3), "dl"); blk((2, 0, 3), "dl")
    # Barrels on porch wings (golden apples rest directly on (-2, 0, 6) -> top surface center [-1.5, 1.2, 6.5])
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
    keep_out = lambda x, z: (-4 <= x <= 4 and -16 <= z <= 17) or (-12 <= x <= 12 and -4 <= z <= 6) or (-5 <= x <= 5 and 3 <= z <= 17)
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
        "mcVersion": "1.21.10",
        "palette": pal,
        "ops": ops,
        "sky": {"preset": "day", "fogNear": 28, "fogFar": 76},
        "mobs": [
            {"id": "cleric", "mob": "villager", "overlays": ["type/plains", "profession/cleric"], "at": [-6.5, 0, -5.0], "facing": 120, "action": "idle"},
        ],
        "props": [
            {"id": "apple-prop", "item": "golden_apple", "at": [-1.5, 1.20, 6.5], "heldBy": None, "facing": 0, "scale": 1.25}
        ],
        "characters": [],
        "cameras": [
            {"id": "hook-wide", "position": [0.8, 1.85, -11.5], "lookAt": [-1.2, 1.35, -1.0], "fov": 54},
            {"id": "porch-close", "position": [-2.2, 1.65, 0.5], "lookAt": [0.4, 1.25, 6.6], "fov": 52},
        ],
    }


def build_village_night():
    pal, ops = base_village_ops()
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": "village-night",
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": pal,
        "ops": ops,
        "sky": {"preset": "night", "fogNear": 24, "fogFar": 64},
        "mobs": [],
        "props": [
            {"id": "apple-payoff-1", "item": "golden_apple", "at": [-1.68, 1.20, 6.5], "heldBy": None, "facing": 0, "scale": 1.15},
            {"id": "apple-payoff-2", "item": "golden_apple", "at": [-1.28, 1.20, 6.4], "heldBy": None, "facing": 0, "scale": 1.15},
        ],
        "characters": [],
        "cameras": [
            {"id": "payoff-wide", "position": [-3.0, 1.75, 0.2], "lookAt": [-0.3, 1.15, 5.6], "fov": 52},
        ],
    }


def build_porch_inside():
    pal = {
        "cr": "crimson_planks",
        "dl": "dark_oak_log",
        "w": "oak_planks",
        "bk": "bookshelf",
        "ba": "barrel",
        "ca": "water_cauldron[level=3]",
        "la": "lantern",
        "cd0": "crimson_door[facing=south,half=lower,hinge=left,open=false]",
        "cd1": "crimson_door[facing=south,half=upper,hinge=left,open=false]",
        "gl": "gold_block",
    }
    ops = []
    fill = lambda a, b, k: ops.append({"op": "fill", "from": list(a), "to": list(b), "block": k})
    blk = lambda a, k: ops.append({"op": "block", "at": list(a), "block": k})
    walls = lambda a, b, k: ops.append({"op": "walls", "from": list(a), "to": list(b), "block": k})

    # Spacious shaded interior room (x -7..7, z -8..8, y 0..6) keeping good lighting
    fill((-7, -1, -8), (7, -1, 8), "w")
    walls((-7, 0, -8), (7, 5, 8), "cr")
    fill((-7, 6, -8), (7, 6, 8), "dl")

    # Crimson exit door at (0, 0..1, -8) stored closed in base set so Doors.tsx can swing/slam it 0..1 cleanly
    fill((-1, 0, -8), (1, 2, -8), "dl")
    blk((0, 0, -8), "cd0")
    blk((0, 1, -8), "cd1")
    blk((0, 2, -8), "cr")
    blk((0, -1, -6), "gl"); blk((0, -1, -5), "gl")

    # Alchemy & golden-apple workstation clearly visible along z=5..7
    fill((-5, 0, 7), (5, 2, 7), "bk")
    blk((0, 0, 5), "ba")
    blk((1, 0, 5), "ba")
    blk((2, 0, 5), "ca")
    blk((3, 0, 5), "ba")
    blk((4, 0, 5), "gl")
    blk((0, 3, 5), "la")
    blk((3, 3, 5), "la")
    blk((-3, 3, 3), "la")
    blk((3, 3, 2), "la")

    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": "porch-inside",
        "theme": "cave",
        "mcVersion": "1.21.10",
        "palette": pal,
        "ops": ops,
        "sky": {"preset": "cave", "fogNear": 16, "fogFar": 44},
        "mobs": [],
        "props": [
            {"id": "brewing-stand", "item": "brewing_stand", "at": [0.5, 1.38, 5.4], "heldBy": None, "facing": 0, "scale": 1.55},
            {"id": "splash-potion", "item": "splash_potion", "at": [1.4, 1.28, 5.4], "heldBy": None, "facing": 0, "scale": 1.1},
            {"id": "cure-apple-1", "item": "golden_apple", "at": [2.85, 1.28, 5.35], "heldBy": None, "facing": 0, "scale": 1.2},
            {"id": "cure-apple-2", "item": "enchanted_golden_apple", "at": [3.55, 1.28, 5.35], "heldBy": None, "facing": 0, "scale": 1.2},
            {"id": "cure-apple-3", "item": "golden_apple", "at": [4.35, 1.28, 5.35], "heldBy": None, "facing": 0, "scale": 1.15},
        ],
        "characters": [],
        "cameras": [
            {"id": "inside-reveal", "position": [-3.0, 1.65, -3.5], "lookAt": [-0.3, 1.15, 2.0], "fov": 52},
            {"id": "inside-potion", "position": [-2.2, 1.85, -1.2], "lookAt": [0.8, 1.35, 5.2], "fov": 54},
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
            "kid-street": [-0.6, 0.0, -1.5],
            "kid-lib": [0.0, 0.0, 0.6],
            "lib-spot": [1.8, 0.0, 1.4],
            "farmer-barrel": [-1.45, 0.0, 5.2],
            "kid-porch": [1.4, 0.0, 6.2],
            "kid-inside": [-1.6, 0.0, 0.4],
            "dad-zv": [0.7, 0.0, 2.4],
            "kid-night": [-0.5, 0.0, 4.4],
            "dad-night": [0.9, 0.0, 4.6],
        },
        "cameras": {
            "hook-wide": {"pos": [2.2, 1.75, -11.4], "look": [-3.6, 1.25, -2.8], "fov": 56},
            "door-close": {"pos": [-2.2, 1.65, 0.5], "look": [0.6, 1.25, 6.8], "fov": 52},
            "fence-low": {"pos": [0.0, 1.65, -6.2], "look": [0.2, 1.15, 1.8], "fov": 56},
            "barrel-two": {"pos": [-0.2, 1.65, -0.8], "look": [-1.1, 1.12, 5.6], "fov": 52},
            "bars-cu": {"pos": [0.5, 1.65, -2.0], "look": [1.1, 1.15, 6.2], "fov": 52},
            "lib-two": {"pos": [-1.2, 1.65, -3.8], "look": [0.9, 1.35, 1.0], "fov": 50},
            "lib-cu": {"pos": [0.0, 1.6, -2.5], "look": [1.5, 1.38, 1.4], "fov": 44},
            "lib-whisper": {"pos": [-1.0, 1.6, -3.8], "look": [0.85, 1.35, 1.0], "fov": 52},
            "rumor-a": {"pos": [1.8, 1.75, -6.5], "look": [-0.2, 1.25, 0.8], "fov": 52},
            "rumor-b": {"pos": [-2.8, 1.85, -8.2], "look": [0.3, 1.25, 2.0], "fov": 56},
            "walk-sneak": {"pos": [2.8, 2.1, -5.2], "look": [0.2, 1.25, 2.8], "fov": 50},
            "porch-sneak": {"pos": [-1.4, 1.58, 1.4], "look": [0.8, 1.15, 6.5], "fov": 52},
            "porch-tap": {"pos": [-1.8, 1.55, 1.8], "look": [0.9, 1.25, 6.8], "fov": 48},
            "porch-shake": {"pos": [-0.8, 1.55, 2.0], "look": [1.2, 1.25, 6.2], "fov": 46},
            "porch-open": {"pos": [-2.5, 1.65, 1.8], "look": [0.8, 1.25, 6.8], "fov": 52},
            "inside-reveal": {"pos": [-3.0, 1.65, -3.5], "look": [-0.3, 1.15, 2.0], "fov": 52},
            "dad-stare": {"pos": [-0.5, 1.55, -1.2], "look": [0.65, 1.35, 2.4], "fov": 46},
            "dad-smoke": {"pos": [-0.2, 1.5, -0.8], "look": [0.6, 1.25, 2.4], "fov": 44},
            "door-slam": {"pos": [1.8, 1.65, -0.5], "look": [-0.2, 1.25, -6.4], "fov": 52},
            "inside-potion": {"pos": [-2.2, 1.85, -1.2], "look": [0.8, 1.35, 5.2], "fov": 54},
            "night-payoff": {"pos": [0.3, 1.68, -2.0], "look": [0.2, 1.25, 4.6], "fov": 56},
            "night-hug": {"pos": [-1.2, 1.65, -1.6], "look": [0.2, 1.25, 4.5], "fov": 50},
            "payoff-wide": {"pos": [-0.3, 1.62, 0.8], "look": [-0.5, 1.15, 5.8], "fov": 52},
        },
    }
    (HERE / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote sets/anchors.json")


if __name__ == "__main__":
    main()
