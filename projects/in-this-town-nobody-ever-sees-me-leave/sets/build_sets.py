#!/usr/bin/env python3
"""
build_sets.py — the staged worlds for `in-this-town-nobody-ever-sees-me-leave`.

Rebuilt 2026-12-05 (audit: docs/AUDIT-2026-12-05.md). The rejected film had three sets and a storyboard that
reused one of them for every dawn shot, so the "sunrise crowd", "mayor handing over a torch", "villagers at the
bench" and "gate queue" pictures all collapsed into the same empty gate.

Four pockets, one per stretch of the story, so no two beats share a frame:

  1. town-gate  : the gate at sunset, the queue of leavers with lanterns, the never-sat bench, the bell
  2. night-road : the road out (torch posts, the water, the lean-to), the folding road
  3. town-dawn  : the same gate at sunrise (knapweed... no: the same gate, sun the other way), the crowd
  4. night-yard : the kid's window onto the road, where the lantern is found in the dirt

Every block is from a whitelist that is known to stage (dirt/grass/coarse_dirt surfaces, no half-height surfaces
under a standing figure). Feet stand at y = 0 on grass; the road is a surface swap, so it never changes the top.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

SAFE = {
    "grass_block", "dirt", "coarse_dirt", "stone", "cobblestone", "mossy_cobblestone", "gravel", "sand", "sandstone",
    "oak_planks", "oak_log", "oak_leaves", "oak_slab", "oak_stairs", "spruce_planks", "spruce_log",
    "spruce_leaves", "stone_bricks", "mossy_stone_bricks", "iron_bars", "glass", "lantern",
    "torch", "barrel", "hay_block", "water", "lily_pad", "poppy", "dandelion", "short_grass", "tall_grass", "fern",
    "bell", "campfire", "white_wool", "cobblestone_stairs", "cobweb", "chest", "crafting_table", "furnace",
    "bookshelf", "white_bed", "red_bed", "oak_door", "flower_pot", "wheat", "farmland",
}

PAL = {
    "a": "air",
    "cw": "stone_bricks",
    "g": "grass_block",
    "d": "dirt",
    "cd": "coarse_dirt",
    "c": "cobblestone",
    "m": "mossy_cobblestone",
    "sb": "stone_bricks",
    "op": "oak_planks",
    "ol": "oak_log",
    "lv": "oak_leaves",
    "os": "oak_slab",
    "sp": "spruce_planks",
    "sl": "spruce_log",
    "sp": "spruce_leaves",
    "gl": "glass",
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
    "ww": "white_wool",
    "cs": "cobblestone_stairs",
    "ct": "crafting_table",
    "fu": "furnace",
    "bk": "bookshelf",
}

OPS: list[dict] = []
MISSING: set[str] = set()


def _check(block: str) -> None:
    if block != "air" and block.split("[")[0] not in SAFE:
        MISSING.add(block.split("[")[0])


def fill(a, b, k):
    _check(PAL[k])
    OPS.append({"op": "fill", "from": list(a), "to": list(b), "block": k})


def walls(a, b, k):
    _check(PAL[k])
    OPS.append({"op": "walls", "from": list(a), "to": list(b), "block": k})


def blk(a, k):
    _check(PAL[k])
    OPS.append({"op": "block", "at": list(a), "block": k})


def _ground(radius: int, road_far: int) -> None:
    fill((-radius, -2, -radius), (radius, -2, radius), "d")
    fill((-radius, -1, -radius), (radius, -1, radius), "g")
    # the road: a surface swap on the same top, so standing heights never change
    fill((-2, -1, 1), (2, -1, road_far), "cd")
    fill((-2, -1, -road_far), (2, -1, -1), "cd")


def _gatehouse(night: bool) -> None:
    for x in (-4, 3):
        fill((x, 0, -1), (x + 1, 4, 0), "c")
        fill((x, 0, -1), (x + 1, 0, 0), "m")
        blk((x, 5, -1), "cw")
        blk((x + 1, 5, -1), "cw")
    fill((-4, 5, -1), (4, 5, 0), "sb")
    blk((0, 5, 0), "la")
    walls((-26, 0, -1), (-5, 3, 0), "c")
    walls((4, 0, -1), (26, 3, 0), "c")
    fill((-26, 4, -1), (-5, 4, 0), "cw")
    fill((4, 4, -1), (26, 4, 0), "cw")
    # bell frame over the gate
    blk((-2, 6, 0), "ol")
    blk((1, 6, 0), "ol")
    blk((-1, 6, 0), "os")
    blk((0, 6, 0), "os")
    blk((0, 7, 0), "be")
    # the bench that faces the road (beat 3 names it)
    blk((6, 0, 2), "os")
    blk((7, 0, 2), "os")
    blk((6, 1, 3), "os")
    blk((8, 1, 2), "tn")
    # barrels, hay, flowers at the gate
    blk((-7, 0, 2), "ba")
    blk((-6, 0, 2), "ba")
    fill((-8, 0, 3), (-8, 1, 3), "hy")
    blk((-5, 0, 4), "po")
    blk((5, 0, 4), "da")
    for z in (-4, -8, -12):
        for x, lantern in ((3, "la"), (-3, "la")):
            blk((x, 0, z), "ol")
            blk((x, 1, z), "ol")
            blk((x, 2, z), "ol")
            blk((x, 3, z), lantern)


def _cottages() -> None:
    for x0 in (-13, 7):
        x1 = x0 + 5
        z0, z1 = -14, -7
        fill((x0, -1, z0), (x1, -1, z1), "op")
        walls((x0, 0, z0), (x1, 0, z1), "c")
        walls((x0, 1, z0), (x1, 3, z1), "op")
        fill((x0 - 1, 4, z0 - 1), (x1 + 1, 4, z1 + 1), "sp")
        fill((x0, 0, z1), (x1, 1, z1), "a")
        blk((x0 + 2, 0, z1), "a")
        blk((x0 + 2, 1, z1), "a")
        blk((x0 + 1, 2, z1), "gl")
        blk((x0 + 3, 2, z1), "gl")
        blk((x0 + 2, 3, z1), "la")


def _treeline(z0: int, z1: int, step: int = 4) -> None:
    for x in range(-26, 27, step):
        for z in range(z0, z1 - 1, -4):
            blk((x, 0, z), "ol")
            blk((x, 1, z), "ol")
            blk((x, 2, z), "ol")
            fill((x - 2, 3, z - 2), (x + 2, 5, z + 2), "lv")


def build_town_gate() -> dict:
    """Beat 1-4, 8, 15-18: the gate at sunset, the queue of leavers, the bench, the bell, the baker and smith."""
    OPS.clear()
    _ground(30, 26)
    _gatehouse(night=False)
    _cottages()
    _treeline(-18, -32)
    # the shop row the tour names: a smith's forge and a baker's stall, inside the gate
    fill((-9, -1, -6), (-6, -1, -3), "sb")
    walls((-9, 0, -6), (-6, 0, -6), "sb")
    blk((-8, 0, -4), "fu")
    # the well (beat 3-4 talk about it): a stone ring with a post and a lantern over it
    fill((-8, 0, 1), (-6, 0, 3), "sb")
    fill((-7, 0, 2), (-7, 0, 2), "wa")
    blk((-8, 1, 1), "sb")
    blk((-6, 1, 3), "sb")
    blk((-7, 1, 3), "ol")
    blk((-7, 2, 3), "la")
    blk((-7, 0, -4), "ct")
    blk((-8, 1, -6), "tn")
    blk((-6, 1, -6), "la")
    fill((7, -1, -6), (10, -1, -3), "op")
    walls((7, 0, -6), (10, 0, -6), "sp")
    blk((8, 0, -5), "ba")
    blk((9, 0, -5), "ba")
    blk((8, 1, -6), "la")
    return _wrap("town-gate", "sunset", OPS, 36, 120,
                 cameras={"gate-wide": ((9.0, 6.4, -16.0), [0.0, 1.4, 0.0], 54),
                          "gate-queue": ((-1.2, 2.35, -6.0), [0.2, 1.25, 6.0], 56),
                          "gate-close": ((-2.6, 2.25, 4.6), [0.6, 1.35, 0.2], 44)})


def build_night_road() -> dict:
    """Beat 9-13: the road out, the folding road, the water, the lean-to, the follower's ground."""
    OPS.clear()
    _ground(34, 52)
    for z in range(2, 54, 3):
        for x in (-10, -7, 8, 11):
            blk((x, 0, z), "ol")
            blk((x, 1, z), "ol")
            blk((x, 2, z), "ol")
            fill((x - 2, 3, z - 2), (x + 2, 5, z + 2), "sp")
        if z > 22:
            blk((-4, 0, z), "ol")
            blk((-4, 1, z), "ol")
            blk((5, 0, z), "sl")
            blk((5, 1, z), "sl")
    # the torch posts the kid leaves behind
    for z in (8, 16, 24, 32, 40):
        blk((-3, 0, z), "ol")
        blk((-3, 1, z), "tn")
        blk((3, 0, z), "ol")
        blk((3, 1, z), "tn")
    # the water where the follower is first seen: a low bank, still water, a stone lip
    fill((-15, -2, 28), (-6, -2, 40), "d")
    fill((-15, -1, 28), (-6, -1, 40), "wa")
    fill((-15, -1, 27), (-6, -1, 27), "m")
    fill((-15, -1, 41), (-6, -1, 41), "m")
    blk((-10, -1, 34), "lp")
    blk((-12, -1, 37), "lp")
    # the lean-to where the other player waits, warm light, off the road
    fill((6, -1, 32), (11, -1, 40), "op")
    walls((6, 0, 40), (11, 2, 40), "sp")
    walls((6, 0, 32), (6, 2, 40), "sp")
    walls((11, 0, 32), (11, 2, 40), "sp")
    fill((6, 0, 32), (11, 1, 32), "a")
    fill((6, 3, 31), (11, 3, 41), "sp")
    blk((8, 0, 38), "tn")
    blk((9, 1, 37), "la")
    blk((8, 0, 36), "ba")
    for z in (12, 22, 44):
        blk((4, 0, z), "po")
        blk((-5, 0, z + 1), "da")
    return _wrap("night-road", "night", OPS, 24, 96,
                 cameras={"road-walk": ((0.6, 2.15, 4.0), [0.0, 1.25, 12.0], 54),
                          "road-back": ((-1.4, 2.15, 14.0), [0.2, 1.20, 4.0], 52),
                          "road-pool": ((-4.0, 2.35, 24.0), [-10.5, 0.60, 34.0], 50),
                          "road-far": ((6.5, 8.5, 20.0), [0.0, 1.2, 33.0], 54)})


def build_town_dawn() -> dict:
    """Beat 14-18: the same gate at sunrise, the crowd awake and waiting, the mayor first in line."""
    OPS.clear()
    _ground(30, 26)
    _gatehouse(night=True)
    _cottages()
    _treeline(-18, -32)
    # sunrise dressing: wool banners, extra lanterns on the road home, a crowd line of market clutter
    for x in range(-20, 21, 8):
        fill((x, 2, 1), (x, 3, 1), "ww")
    for z in (-2, -6, -10):
        # lantern posts beside the gate road, not in it: the dawn shots walk x -1.4..1.6 through here
        blk((3, 0, z), "ol")
        blk((3, 1, z), "la")
        blk((-3, 0, z), "ol")
        blk((-3, 1, z), "la")
    # the queue that forms at the gate: hay bales and barrels pulled out as seats/stands.
    # Out of the road (x -2..2) on purpose: shots 47-53 walk the crowd out through the gate at dawn, and furniture
    # across the mouth made mc-stage refuse them (INSIDE_BLOCK) and the framing check bury them.
    for x in (-9, -7, 7, 9):
        blk((x, 0, 6), "hy")
    blk((4, 0, 8), "ba")
    blk((-4, 0, 8), "ba")
    for x in range(-22, 23, 5):
        blk((x, 0, -25), "po")
        blk((x + 2, 0, -26), "da")
    return _wrap("town-dawn", "day", OPS, 36, 124,
                 cameras={"dawn-crowd": ((6.0, 2.30, -9.0), [0.4, 1.20, 1.0], 52),
                          "dawn-gate": ((2.6, 2.30, 7.4), [-0.6, 1.35, 0.0], 48),
                          "dawn-wide": ((0.5, 6.4, -12.5), [0.0, 1.3, 2.0], 56)})


def build_night_yard() -> dict:
    """Beat 5-6: the kid's window onto the road — where the boots pass and the lantern is left in the dirt."""
    OPS.clear()
    fill((-12, -2, -10), (12, -2, 14), "d")
    fill((-12, -1, -10), (12, -1, 14), "g")
    fill((-2, -1, 4), (2, -1, 22), "cd")          # the road past the yard
    # the cottage wall the window sits in (a real window: glass, a sill, a lantern inside)
    fill((-8, 0, -6), (2, 3, -5), "op")
    fill((-8, 4, -7), (3, 4, -4), "sp")
    fill((-4, 1, -5), (-3, 2, -5), "gl")
    blk((-5, 0, -5), "la")
    blk((-2, 2, -6), "la")
    # the fence along the road, a gate in it, a barrel and the dirt where the lantern lands
    for z in range(-2, 14, 2):
        blk((-3, 0, z), "ol")
    blk((-3, 0, 6), "a")
    blk((-3, 0, 5), "ba")
    for x in (-6, -8, 4):
        blk((x, 0, 2), "po")
    blk((5, 0, 8), "ol")
    blk((5, 1, 8), "ol")
    blk((5, 2, 8), "tn")
    # the far end of the road, dark trees
    for x in range(-10, 11, 4):
        blk((x, 0, 16), "ol")
        blk((x, 1, 16), "ol")
        fill((x - 1, 2, 15), (x + 1, 4, 17), "lv")
    return _wrap("night-yard", "night", OPS, 18, 70,
                 cameras={"yard-window": ((3.4, 2.25, 6.4), [-0.4, 1.45, -1.0], 48),
                          "yard-fence": ((-3.0, 2.25, 4.0), [0.6, 1.25, -2.0], 50)})


def _wrap(set_id: str, preset: str, ops: list[dict], fog_near: int, fog_far: int, *, cameras: dict) -> dict:
    if MISSING:
        raise SystemExit(f"{set_id}: blocks not in SAFE: {sorted(MISSING)}")
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        # only the keys an op uses: mc-stage validates every palette entry, so an unused multipart block would
        # still fail the whole set
        "palette": {k: PAL[k] for k in sorted({op.get("block") or op.get("with") for op in ops} | {"a"})
                    if k in PAL},
        "ops": list(ops),
        "sky": {"preset": preset, "fogNear": fog_near, "fogFar": fog_far},
        "mobs": [],
        "props": [],
        "characters": [],
        # the schema requires at least one mark (zod .min(1)): a set with none cannot be staged at all,
        # which is what silently failed the first render of this film. These are establishing views; the
        # film itself shoots the director's solved cameras.
        "cameras": [{"id": cid, "position": list(pos), "lookAt": list(look), "fov": fov}
                    for cid, (pos, look, fov) in cameras.items()],
    }


def main() -> None:
    sets = {
        "town-gate": build_town_gate,
        "night-road": build_night_road,
        "town-dawn": build_town_dawn,
        "night-yard": build_night_yard,
    }
    for name, fn in sets.items():
        d = fn()
        for field in ("ops", "cameras"):
            assert d[field], f"{name}: '{field}' is empty - mc-stage rejects the set (zod min(1))"
        for cam in d["cameras"]:                      # a mark under 2 blocks is inside the cast it watches
            assert cam["position"][1] >= 1.95, f"{name}: mark {cam['id']} is too low ({cam['position'][1]})"
        (HERE / f"{name}.voxel.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
        print(f"wrote sets/{name}.voxel.json  ({len(d['ops'])} ops, {len(d['cameras'])} marks)")


if __name__ == "__main__":
    main()
