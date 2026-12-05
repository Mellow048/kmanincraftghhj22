#!/usr/bin/env python3
"""
build_sets.py — 3 staged worlds for `the-player-who-never-answered` (Server Lore):

  1. server-spawn : golden-hour SMP spawn plaza, spawn sign wall, the "rude" sign
  2. finn-house   : a half-built two-room house at the edge of the server (night, griefed)
  3. spawn-rally  : the rebuilt spawn at sunrise, shulker boxes, the new front door

Server-lore channel = `server-shaders`: warm golden sun, crisp shadows, painterly sky. Sets are shaped
so the low sun rakes the plaza (the grade loves long shadows), and every story beat has its own pocket.

Block WHITELIST ONLY (common 1.20-1.21 blocks); anything unknown is printed, never silently dropped.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

SAFE = {
    "grass_block", "dirt", "dirt_path", "coarse_dirt", "stone", "cobblestone", "mossy_cobblestone", "gravel",
    "sand", "sandstone", "smooth_stone", "smooth_stone_slab", "stone_bricks", "cracked_stone_bricks",
    "mossy_stone_bricks", "stone_brick_slab", "oak_planks", "oak_log", "oak_leaves", "oak_slab", "oak_stairs",
    "oak_fence", "oak_door", "oak_trapdoor", "spruce_planks", "spruce_log", "spruce_leaves", "spruce_door",
    "birch_planks", "birch_log", "birch_leaves", "glass", "glass_pane", "lantern", "torch", "barrel", "hay_block",
    "water", "poppy", "dandelion", "short_grass", "tall_grass", "white_wool", "red_wool", "yellow_wool",
    "emerald_block", "gold_block", "iron_block", "bookshelf", "crafting_table", "chest", "trapped_chest",
    "beacon", "bell", "ladder", "cobblestone_stairs", "cobblestone_slab", "flower_pot", "lily_pad", "campfire",
    "shulker_box", "white_banner", "red_banner", "note_block", "jukebox", "deepslate_tiles", "deepslate_bricks",
    "polished_andesite", "andesite", "diorite", "granite", "moss_block", "azalea_leaves", "flowering_azalea_leaves",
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


def hollow(a, b, k, p):
    _check(p[k]); OPS.append({"op": "hollow", "from": list(a), "to": list(b), "block": k})


def blk(a, k, p):
    _check(p[k]); OPS.append({"op": "block", "at": list(a), "block": k})


PAL = {
    "a": "air",
    "g": "grass_block",
    "d": "dirt",
    "cd": "coarse_dirt",
    "p": "dirt_path",
    "c": "cobblestone",
    "m": "mossy_cobblestone",
    "gr": "gravel",
    "ss": "smooth_stone",
    "ssl": "smooth_stone_slab",
    "sb": "stone_bricks",
    "csb": "cracked_stone_bricks",
    "msb": "mossy_stone_bricks",
    "sbs": "stone_brick_slab",
    "op": "oak_planks",
    "ol": "oak_log",
    "lv": "oak_leaves",
    "os": "oak_slab",
    "ost": "oak_stairs",
    "of": "oak_fence",
    "od": "oak_door[facing=south,half=lower,hinge=left,open=true]",
    "od2": "oak_door[facing=south,half=upper,hinge=left,open=true]",
    "sp": "spruce_planks",
    "sl": "spruce_log",
    "sv": "spruce_leaves",
    "bp": "birch_planks",
    "bl": "birch_log",
    "bv": "birch_leaves",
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
    "rw": "red_wool",
    "yw": "yellow_wool",
    "em": "emerald_block",
    "gb": "gold_block",
    "ib": "iron_block",
    "bs": "bookshelf",
    "ct": "crafting_table",
    "ch": "chest",
    "tc": "trapped_chest",
    "be": "beacon",
    "bell": "bell",
    "cs": "cobblestone_stairs",
    "ld": "ladder",
    "lp": "lily_pad",
    "cf": "campfire",
    "sh": "shulker_box",
    "wb": "white_banner",
    "rb": "red_banner",
    "nb": "note_block",
    "jb": "jukebox",
    "dt": "deepslate_tiles",
    "pa": "polished_andesite",
    "mb": "moss_block",
    "az": "azalea_leaves",
}


def _plaza_floor() -> None:
    fill((-34, -2, -34), (34, -2, 34), "d", PAL)
    fill((-34, -1, -34), (34, -1, 34), "g", PAL)
    fill((-12, -1, -12), (12, -1, 12), "pa", PAL)          # the spawn plaza
    fill((-2, -1, -34), (2, -1, -13), "p", PAL)            # road in
    fill((-2, -1, 13), (2, -1, 30), "p", PAL)              # road out to the house


def _fountain() -> None:
    """spawn landmark at the plaza centre: a beacon in a stone basin (the camera's anchor)."""
    fill((-3, -1, -3), (3, -1, 3), "sb", PAL)
    walls((-3, 0, -3), (3, 1, 3), "ssl", PAL)
    fill((-2, 0, -2), (2, 0, 2), "wa", PAL)
    fill((-1, 0, -1), (1, 0, 1), "em", PAL)
    blk((0, 1, 0), "be", PAL)
    blk((2, 0, 2), "lp", PAL)
    for x, z in ((-4, -4), (4, -4), (-4, 4), (4, 4)):
        blk((x, 0, z), "la", PAL)


def _spawn_sign_wall() -> None:
    """the sign wall the whole channel is built on: a stone frame with readable sign planes."""
    fill((-7, -1, -9), (7, -1, -9), "sb", PAL)
    walls((-7, 0, -9), (-6, 3, -9), "sb", PAL)
    walls((6, 0, -9), (7, 3, -9), "sb", PAL)
    fill((-7, 4, -9), (7, 4, -9), "csb", PAL)
    fill((-5, 0, -9), (5, 3, -9), "op", PAL)
    blk((0, 4, -9), "bell", PAL)
    blk((-6, 3, -8), "la", PAL); blk((6, 3, -8), "la", PAL)
    # banner posts either side, so the wall never reads as a blank slab
    for x in (-9, 9):
        blk((x, -1, -9), "ol", PAL); blk((x, 0, -9), "ol", PAL); blk((x, 1, -9), "ol", PAL)
        fill((x, 2, -9), (x, 3, -9), "rb", PAL)
    for x in range(-10, 11, 5):
        blk((x, -1, -6), "po", PAL)


def _market_row() -> None:
    """the plaza's buildings: two big halls and a shop row, all facing the fountain."""
    # west hall
    fill((-30, -1, -8), (-14, -1, 8), "sb", PAL)
    walls((-30, 0, -8), (-14, 0, 8), "sb", PAL)
    walls((-30, 1, -8), (-30, 3, 8), "msb", PAL)
    walls((-14, 1, -8), (-14, 3, 8), "msb", PAL)
    walls((-30, 1, -8), (-14, 3, -8), "msb", PAL)
    walls((-30, 1, 8), (-14, 3, 8), "msb", PAL)
    fill((-31, 4, -9), (-13, 4, 9), "sp", PAL)
    fill((-31, 5, -9), (-13, 5, 9), "sp", PAL)
    fill((-23, 0, 8), (-21, 2, 8), "a", PAL)                    # opening toward the plaza
    fill((-23, 0, 8), (-21, 0, 8), "sbs", PAL)
    blk((-22, 3, 7), "la", PAL)
    for z in (-4, 0, 4):
        blk((-14, 2, z), "gp", PAL)
    # east shop row
    for i, z in enumerate(range(-10, 10, 5)):
        x0 = 14
        fill((x0, -1, z), (x0 + 7, -1, z + 4), "op", PAL)
        walls((x0, 0, z), (x0 + 7, 0, z + 4), "c", PAL)
        walls((x0, 1, z), (x0 + 7, 3, z + 4), "bp", PAL)
        fill((x0 - 1, 4, z - 1), (x0 + 8, 4, z + 5), "sv", PAL)
        fill((x0, 1, z), (x0 + 7, 2, z), "a", PAL)
        blk((x0 + 3, 0, z), "a", PAL); blk((x0 + 3, 1, z), "a", PAL)
        blk((x0 + 1, 2, z), "gp", PAL); blk((x0 + 5, 2, z), "gp", PAL)
        blk((x0 + 3, 3, z), "la", PAL)
        blk((x0 + 3, 0, z - 2), "ba", PAL)
        blk((x0 + 4, 0, z - 2), "hy", PAL)
    # spawn-side cottages nearer the road (Finn walks past these on the way in)
    for x0, z0 in ((-10, 14), (4, 16), (-9, 22)):
        fill((x0, -1, z0), (x0 + 5, -1, z0 + 5), "op", PAL)
        walls((x0, 0, z0), (x0 + 5, 0, z0 + 5), "c", PAL)
        walls((x0, 1, z0), (x0 + 5, 2, z0 + 5), "bv", PAL)
        fill((x0 - 1, 3, z0 - 1), (x0 + 6, 3, z0 + 6), "sv", PAL)
        fill((x0 + 2, 0, z0), (x0 + 2, 1, z0), "a", PAL)
        blk((x0 + 1, 2, z0), "gp", PAL); blk((x0 + 3, 2, z0), "gp", PAL)
        blk((x0 + 2, 2, z0), "la", PAL)


def _trees() -> None:
    for x, z in ((-26, 18), (-18, 24), (20, 20), (26, 6), (24, -22), (-24, -24), (-6, 26), (10, 26)):
        blk((x, -1, z), "ol", PAL); blk((x, 0, z), "ol", PAL); blk((x, 1, z), "ol", PAL)
        blk((x, 2, z), "ol", PAL)
        fill((x - 2, 3, z - 2), (x + 2, 5, z + 2), "lv", PAL)
        fill((x - 1, 6, z - 1), (x + 1, 6, z + 1), "lv", PAL)


def build_server_spawn() -> dict:
    OPS.clear()
    _plaza_floor()
    _fountain()
    _spawn_sign_wall()
    _market_row()
    _trees()
    # street furniture on the golden-hour side of the plaza
    for x, z in ((-9, 6), (7, 8), (-8, -4), (9, -3)):
        blk((x, 0, z), "of", PAL); blk((x, 1, z), "of", PAL)
        blk((x, 2, z), "la", PAL)
    blk((6, 0, 4), "cf", PAL); blk((7, 0, 5), "os", PAL)
    blk((-6, 0, 7), "jb", PAL)
    for x in range(-12, 13, 3):
        blk((x, -1, 11), "da", PAL)
        blk((x + 1, -1, -11), "po", PAL)
    return _wrap("server-spawn", "sunset", OPS, 50, 190,
                 cameras={"spawn-wide": ((0.0, 2.6, -22.0), [0.0, 1.6, 0.0], 54),
                          "spawn-sign": ((0.0, 1.60, -16.0), [0.0, 1.95, -9.0], 42),
                          "finn-walk": ((4.2, 1.70, -13.0), [0.2, 1.20, -2.0], 50),
                          "fountain-two": ((-5.0, 1.70, -6.0), [0.5, 1.25, 1.5], 46),
                          "owner-read": ((2.6, 1.62, -6.4), [-0.4, 1.35, 4.0], 44),
                          "plaza-high": ((12.0, 4.4, -18.0), [0.0, 1.3, 2.0], 56)})


def build_finn_house() -> dict:
    OPS.clear()
    # night ground: grass, a path up from spawn, the plot on a slight rise
    fill((-26, -2, -26), (26, -2, 26), "d", PAL)
    fill((-26, -1, -26), (26, -1, 26), "g", PAL)
    fill((-2, -1, -26), (2, -1, -2), "p", PAL)
    fill((-12, -1, 0), (12, -1, 18), "cd", PAL)             # the plot itself
    # the half-built house: two rooms, only the left one finished
    #   left room (Finn's brother's, finished): x -10..-2, z 3..13
    fill((-10, -1, 3), (-2, -1, 13), "op", PAL)
    walls((-10, 0, 3), (-2, 0, 13), "c", PAL)
    walls((-10, 1, 3), (-10, 3, 13), "op", PAL)
    walls((-2, 1, 3), (-2, 3, 13), "op", PAL)
    walls((-10, 1, 3), (-2, 3, 3), "op", PAL)
    walls((-10, 1, 13), (-2, 3, 13), "op", PAL)
    fill((-11, 4, 2), (-1, 4, 14), "sp", PAL)
    fill((-11, 5, 2), (-1, 5, 14), "sp", PAL)
    fill((-7, 0, 3), (-6, 1, 3), "a", PAL)                  # door
    blk((-7, 2, 3), "gp", PAL); blk((-6, 2, 3), "gp", PAL)
    blk((-8, 0, 6), "od", PAL); blk((-8, 1, 6), "od2", PAL)
    #   right room (the empty one): laid out but not finished -> no roof, open walls
    fill((2, -1, 3), (10, -1, 13), "op", PAL)
    walls((2, 0, 3), (10, 0, 13), "c", PAL)
    walls((2, 1, 3), (2, 2, 13), "op", PAL)
    walls((10, 1, 3), (10, 2, 13), "op", PAL)
    walls((2, 1, 13), (10, 2, 13), "op", PAL)
    fill((2, 1, 3), (10, 2, 3), "a", PAL)                   # no front wall yet
    blk((6, 1, 6), "ol", PAL); blk((6, 2, 6), "ol", PAL)     # scaffold posts
    blk((9, 1, 10), "ol", PAL)
    blk((4, 0, 5), "ld", PAL)                                # ladder leaning where he works
    # the griefed side: chests knocked open, a broken bed, one sign face down
    blk((-6, 0, 11), "ch", PAL)
    blk((-5, 0, 11), "ch", PAL)
    blk((-4, 0, 11), "ch", PAL)
    fill((-9, 1, 8), (-8, 1, 9), "a", PAL)                   # hole in the roof corner
    blk((-3, 0, 12), "rw", PAL); blk((-4, 0, 12), "rw", PAL)  # bed
    blk((-3, 1, 12), "ww", PAL)
    fill((-10, 0, 12), (-9, 1, 13), "c", PAL)                # rubble from the break-in
    blk((-11, 0, 4), "tc", PAL)
    # torches: the only light Finn ever made
    for x, y, z in ((-10, 2, 3), (2, 2, 13), (10, 3, 4)):
        blk((x, y, z), "tn", PAL)
    blk((-11, 2, 10), "la", PAL)
    # garden he planted for his brother, still alive
    for x in range(-9, -1, 2):
        blk((x, -1, 15), "po", PAL)
    fill((-9, 0, 16), (-8, 0, 16), "of", PAL); fill((-7, 0, 16), (-6, 0, 16), "of", PAL)
    blk((-6, -1, 17), "mb", PAL)
    # treeline framing the plot so night shots have depth
    for x, z in ((-20, 6), (-18, 14), (18, 8), (20, 16), (-22, 20), (22, 22)):
        blk((x, -1, z), "bl", PAL); blk((x, 0, z), "bl", PAL); blk((x, 1, z), "bl", PAL)
        fill((x - 2, 2, z - 2), (x + 2, 4, z + 2), "bv", PAL)
    return _wrap("finn-house", "night", OPS, 24, 96,
                 cameras={"house-wide": ((0.0, 2.4, -12.0), [0.0, 1.5, 8.0], 52),
                          "house-left": ((-6.0, 1.65, -1.0), [-6.0, 1.25, 8.0], 44),
                          "house-right": ((6.0, 1.65, -1.0), [6.0, 1.20, 8.0], 44),
                          "sign-close": ((-7.0, 1.45, 1.5), [-7.5, 1.05, 4.5], 38),
                          "floor-low": ((-6.0, 0.85, 6.0), [-5.0, 1.10, 11.0], 42),
                          "owner-door": ((0.0, 1.70, -6.0), [0.0, 1.35, 3.0], 46)})


def build_spawn_rally() -> dict:
    OPS.clear()
    _plaza_floor()
    _fountain()
    _spawn_sign_wall()
    _market_row()
    _trees()
    # sunrise dressing: shulker boxes + freshly placed blocks all over the plaza
    for x, z in ((-8, -2), (-6, -2), (-4, -2), (4, -2), (6, -2), (8, -2)):
        blk((x, 0, z), "sh", PAL)
    for x, z in ((-9, 2), (9, 2), (-10, -4), (10, -4)):
        blk((x, 0, z), "ct", PAL)
        blk((x, 0, z + 1), "ch", PAL)
    # the new front door: a lit double-door frame facing the plaza, names either side
    fill((-3, -1, 8), (3, -1, 9), "sb", PAL)
    walls((-3, 0, 9), (-3, 3, 9), "sb", PAL)
    walls((3, 0, 9), (3, 3, 9), "sb", PAL)
    fill((-3, 4, 9), (3, 4, 9), "csb", PAL)
    fill((-2, 0, 9), (-2, 2, 9), "od", PAL)
    fill((-2, 0, 9), (-2, 2, 9), "od2", PAL)
    fill((2, 0, 9), (2, 2, 9), "od", PAL)
    fill((2, 0, 9), (2, 2, 9), "od2", PAL)
    blk((0, 4, 9), "bell", PAL)
    blk((-4, 2, 8), "la", PAL); blk((4, 2, 8), "la", PAL)
    for x in range(-15, 16, 3):
        blk((x, -1, 6), "da", PAL)
    for x, z in ((-11, 6), (11, 6), (-12, -2), (12, -2)):
        blk((x, 0, z), "cf", PAL)
    return _wrap("spawn-rally", "sunset", OPS, 46, 170,
                 cameras={"rally-wide": ((0.0, 3.0, -20.0), [0.0, 1.5, 4.0], 54),
                          "rally-door": ((-1.5, 1.60, 2.0), [0.0, 1.55, 9.0], 42),
                          "rally-names": ((0.0, 1.45, 4.0), [-2.0, 1.15, 9.0], 36),
                          "rally-crowd": ((8.0, 1.85, -8.0), [-2.0, 1.30, 2.0], 50),
                          "rally-finn": ((2.0, 1.65, 3.0), [0.0, 1.35, 0.0], 44),
                          "rally-high": ((-14.0, 4.6, -16.0), [0.0, 1.2, 3.0], 56)})


def build_finn_room() -> dict:
    """the IRL interior cutaway: a small warm room, desk + monitor, bunk beds, one shared chair."""
    OPS.clear()
    # room shell 14 x 5 x 12
    fill((-7, -1, -6), (7, -1, 6), "op", PAL)
    walls((-7, 0, -6), (7, 0, 6), "c", PAL)
    walls((-7, 1, -6), (-7, 4, 6), "sp", PAL)
    walls((7, 1, -6), (7, 4, 6), "sp", PAL)
    walls((-7, 1, 6), (7, 4, 6), "bp", PAL)
    walls((-7, 1, -6), (7, 4, -6), "bp", PAL)
    fill((-8, 5, -7), (8, 5, 7), "sl", PAL)
    # a lit interior: no sun, four lanterns and a warm corner
    for x, z in ((-5, -4), (5, -4), (-5, 4), (5, 4)):
        blk((x, 3, z), "la", PAL)
    blk((0, 4, 0), "la", PAL)
    # desk + monitor against the back wall (shot from the front-side, never behind the chair)
    fill((-4, 0, 3), (-1, 0, 4), "ol", PAL)          # desk
    fill((-4, 1, 4), (-1, 1, 4), "op", PAL)
    fill((-4, 1, 3), (-4, 2, 3), "dt", PAL)          # monitor stack
    blk((-3, 1, 4), "nb", PAL)                        # keyboard block
    blk((-1, 0, 2), "ost", PAL)                       # chair
    blk((-1, 1, 2), "os", PAL)
    # bunk beds on the left wall (two brothers, one room)
    fill((-6, 0, -4), (-5, 0, 0), "sl", PAL)
    fill((-6, 1, -4), (-5, 1, 0), "ww", PAL)
    blk((-6, 1, -4), "rw", PAL)
    fill((-6, 2, -4), (-5, 2, 0), "sl", PAL)
    fill((-6, 3, -4), (-5, 3, 0), "ww", PAL)
    blk((-6, 3, 0), "rw", PAL)
    blk((-6, 0, 1), "ld", PAL); blk((-6, 1, 1), "ld", PAL); blk((-6, 2, 1), "ld", PAL)
    # shared chest + bookshelf + rug
    blk((4, 0, 4), "ch", PAL); blk((5, 0, 4), "ch", PAL)
    fill((4, 0, 3), (5, 2, 3), "bs", PAL)
    fill((-3, -1, -3), (2, -1, -1), "rw", PAL)
    blk((-2, 0, -5), "jb", PAL)
    blk((3, 0, -5), "po", PAL)
    return _wrap("finn-room", "cave", OPS, 14, 46,
                 cameras={"room-two": ((0.0, 1.62, -4.6), [0.0, 1.25, 2.0], 44),
                          "room-desk": ((-2.4, 1.55, -2.0), [-2.6, 1.25, 3.4], 40),
                          "room-beds": ((2.0, 1.60, 1.0), [-5.2, 1.30, -2.0], 42),
                          "room-wide": ((0.0, 3.0, -5.0), [0.0, 1.2, 1.0], 52)})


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
    for name, fn in (("server-spawn", build_server_spawn), ("finn-house", build_finn_house),
                     ("spawn-rally", build_spawn_rally), ("finn-room", build_finn_room)):
        (HERE / f"{name}.voxel.json").write_text(json.dumps(fn(), indent=1) + "\n", encoding="utf-8")
        print(f"wrote sets/{name}.voxel.json")

    anchors = {
        "defaultSet": "server-spawn",
        "defaultCamera": "spawn-wide",
        "spots": {
            "finn-sign": [0.0, 0.0, -4.0],
            "finn-idle": [2.2, 0.0, -2.6],
            "fin-mom": [-2.8, 0.0, -3.2],
            "owner-fountain": [-1.6, 0.0, 2.4],
            "crowd-a": [-4.6, 0.0, 0.6],
            "crowd-b": [4.6, 0.0, 0.8],
            "house-finn": [-6.0, 0.0, 6.5],
            "house-bro": [-8.0, 0.0, 10.0],
            "house-bully": [3.0, 0.0, 3.0],
            "rally-door": [0.0, 0.0, 6.6],
            "rally-finn": [-1.4, 0.0, 4.2],
            "rally-owner": [1.8, 0.0, 2.4],
            "room-finn": [-1.0, 0.0, 1.0],
            "room-bro": [1.2, 0.0, 1.0],
        },
        "cameras": {
            "spawn-wide": {"pos": [0.0, 2.6, -22.0], "look": [0.0, 1.6, 0.0], "fov": 54},
            "spawn-sign": {"pos": [0.0, 1.60, -16.0], "look": [0.0, 1.95, -9.0], "fov": 42},
            "finn-walk": {"pos": [4.2, 1.70, -13.0], "look": [0.2, 1.20, -2.0], "fov": 50},
            "fountain-two": {"pos": [-5.0, 1.70, -6.0], "look": [0.5, 1.25, 1.5], "fov": 46},
            "owner-read": {"pos": [2.6, 1.62, -6.4], "look": [-0.4, 1.35, 4.0], "fov": 44},
            "house-wide": {"pos": [0.0, 2.4, -12.0], "look": [0.0, 1.5, 8.0], "fov": 52},
            "house-left": {"pos": [-6.0, 1.65, -1.0], "look": [-6.0, 1.25, 8.0], "fov": 44},
            "house-right": {"pos": [6.0, 1.65, -1.0], "look": [6.0, 1.20, 8.0], "fov": 44},
            "rally-wide": {"pos": [0.0, 3.0, -20.0], "look": [0.0, 1.5, 4.0], "fov": 54},
            "rally-door": {"pos": [-1.5, 1.60, 2.0], "look": [0.0, 1.55, 9.0], "fov": 42},
            "rally-names": {"pos": [0.0, 1.45, 4.0], "look": [-2.0, 1.15, 9.0], "fov": 36},
            "rally-crowd": {"pos": [8.0, 1.85, -8.0], "look": [-2.0, 1.30, 2.0], "fov": 50},
            "rally-finn": {"pos": [2.0, 1.65, 3.0], "look": [0.0, 1.35, 0.0], "fov": 44},
        },
    }
    (HERE / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print("wrote sets/anchors.json")
    print("all blocks in the safe whitelist" if not MISSING else f"!! unverified: {sorted(MISSING)}")


if __name__ == "__main__":
    main()
