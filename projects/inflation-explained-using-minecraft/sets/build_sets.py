#!/usr/bin/env python3
"""
build_sets.py — the staged worlds for `inflation-explained-using-minecraft`.

Rebuilt 2026-12-05 (docs/AUDIT-2026-12-05.md). The rejected film said "ten pickaxes on the counter", "watch the
board above the stall, because it moves", "twelve villagers trying to buy one pickaxe" — and rendered none of
them: no pickaxe prop existed anywhere, the board was blank signs, and every shot was a head against paving.
Two leads talking over a floor, which is exactly what topics/explainer/README.md says never to do.

What changed:
  * `props` are real now: ten diamond pickaxes on the counter, emerald stacks in Sterling's hand, a second set for
    the twelve-buyer beat, barrels of stock. Props are compiled from the item/block manifest (compile.ts), so an
    item that cannot be drawn is a hard error instead of an invisible prop.
  * a price board you can read: a dark oak frame with four cells the direction can swap (10 / 20 / 5 / 20), sitting
    at y 3.0–4.0 so it stays above the y 0.59 caption zone.
  * four pockets, so the film never sits in one camera: the stall front (customers' side), the counter (behind it),
    the plaza where the twelve queue up, and the flooded mine.

Explainer channel = `explainer-clean`: bright, crisp, neutral daylight; low clutter; everything named sits inside
the phone frame above the captions.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

SAFE = {
    "grass_block", "dirt", "coarse_dirt", "stone", "cobblestone", "mossy_cobblestone", "sand", "sandstone",
    "smooth_stone", "smooth_stone_slab", "stone_bricks", "stone_brick_slab", "oak_planks", "oak_log", "oak_leaves",
    "oak_slab", "oak_stairs", "spruce_planks", "spruce_log", "spruce_leaves", "dark_oak_planks",
    "dark_oak_log", "glass", "glass_pane", "lantern", "torch", "barrel", "hay_block", "water", "poppy", "dandelion",
    "short_grass", "white_wool", "yellow_wool", "red_wool", "emerald_block", "gold_block", "iron_block",
    "bookshelf", "crafting_table", "bell", "flower_pot", "coal_ore", "iron_ore", "deepslate", "gravel",
    "moss_block", "lily_pad", "ladder", "rail", "oak_trapdoor",
}

PAL = {
    "a": "air",
    "g": "grass_block", "d": "dirt", "cd": "coarse_dirt", "c": "cobblestone", "m": "mossy_cobblestone",
    "ss": "smooth_stone", "ssl": "smooth_stone_slab", "sb": "stone_bricks", "sbs": "stone_brick_slab",
    "op": "oak_planks", "ol": "oak_log", "lv": "oak_leaves", "os": "oak_slab", "ost": "oak_stairs", "sp": "spruce_planks", "sl": "spruce_log",
    "dop": "dark_oak_planks", "dol": "dark_oak_log",
    "gl": "glass", "gp": "glass", "la": "lantern", "tn": "torch", "ba": "barrel", "hy": "hay_block",
    "wa": "water", "po": "poppy", "da": "dandelion", "sg": "short_grass", "ww": "white_wool", "yw": "yellow_wool",
    "rw": "red_wool", "em": "emerald_block", "gb": "gold_block", "ib": "iron_block", "bs": "bookshelf",
    "ct": "crafting_table", "ch": "barrel", "be": "bell", "co": "coal_ore", "io": "iron_ore", "ds": "deepslate",
    "gr": "gravel", "mb": "moss_block", "lp": "lily_pad", "ld": "ladder", "rl": "rail", "tr": "oak_trapdoor",
}

OPS: list[dict] = []
PROPS: list[dict] = []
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


def prop(pid, item, at, facing=0, scale=1.0):
    """a real drawn item: `item` is resolved against the manifest by compile.ts (an unknown one is a hard error)"""
    PROPS.append({"id": pid, "item": item, "at": list(at), "heldBy": None, "facing": facing, "scale": scale})


def _stall(counter_h: float = 1.0) -> None:
    """Felint's tool stall: 6 wide, 3 deep, open front facing -z, awning, price board above."""
    for x in (-3, 2):
        fill((x, 0, -1), (x, 2, 1), "ol")
    # counter at y = 1 (a full block: props sit on top at y = 1.0)
    fill((-3, 0, -1), (2, 0, 1), "op")
    fill((-3, 1, -1), (2, 1, -1), "os")
    # back shelf
    fill((-3, 1, 1), (2, 1, 1), "os")
    fill((-3, 3, 1), (2, 3, 1), "op")
    # striped awning
    fill((-4, 3, -2), (3, 3, 2), "sp")
    fill((-4, 2, -2), (3, 2, -2), "yw")
    fill((-4, 2, -1), (3, 2, -1), "ww")
    # the PRICE BOARD: a dark oak frame at y 3-4 on the front of the awning (above the y 0.59 captions)
    fill((-3, 3, -3), (2, 3, -3), "dop")
    fill((-3, 4, -3), (2, 4, -3), "dop")
    fill((-3, 5, -3), (2, 5, -3), "dop")
    fill((-3, 4, -2), (2, 4, -2), "dop")
    for x in (-3, 2):
        fill((x, 3, -3), (x, 5, -3), "dol")
    # two lanterns on the frame so the board is lit, not a black slab
    blk((-4, 4, -3), "la")
    blk((3, 4, -3), "la")
    # stock behind the counter
    blk((-3, 2, 0), "em")
    blk((-2, 2, 0), "em")
    blk((1, 2, 0), "em")
    blk((2, 4, 0 - 1), "ib")
    # the ten pickaxes: two rows of five on the counter top (y = 1.0 sits on the slab)
    for i, x in enumerate((-2.6, -1.7, -0.8, 0.1, 1.0)):
        prop(f"pick-{i + 1}", "diamond_pickaxe", [x, 1.06, -0.55], facing=-90)
        prop(f"pick-b{i + 1}", "diamond_pickaxe", [x, 1.06, 0.75], facing=-90)
    # the barrel of emeralds Sterling pays out of
    prop("emerald-barrel", "emerald", [3.2, 1.0, -0.4], scale=1.2)


def build_market_square() -> dict:
    """beat 1-4 and 8-13: the stall, the counter, the queue, the board."""
    OPS.clear()
    PROPS.clear()
    fill((-30, -2, -30), (30, -2, 30), "d")
    fill((-30, -1, -30), (30, -1, 30), "g")
    fill((-16, -1, -8), (16, -1, 12), "ss")
    fill((-2, -1, -28), (2, -1, -8), "cd")
    fill((-6, -1, 12), (-2, -1, 24), "cd")
    _stall()
    # the twelve-buyer queue pocket in front of the counter, marked on the paving
    fill((-9, -1, -6), (-5, -1, 2), "sbs")
    fill((5, -1, -6), (9, -1, 2), "sbs")
    # the mine entrance in the far corner
    fill((-26, -1, 16), (-18, -1, 24), "gr")
    walls((-27, 0, 15), (-17, 2, 15), "sb")
    fill((-24, 0, 15), (-22, 1, 15), "a")
    blk((-25, 2, 14), "tn")
    blk((-21, 2, 14), "tn")
    blk((-23, 0, 13), "io")
    # cottages and trees so the plaza has depth behind the stall
    for x0, z0 in ((-24, -26), (-13, -28), (14, -24), (24, -12), (-26, -8)):
        fill((x0, -1, z0), (x0 + 6, -1, z0 + 6), "op")
        walls((x0, 0, z0), (x0 + 6, 0, z0 + 6), "c")
        walls((x0, 1, z0), (x0 + 6, 3, z0 + 6), "op")
        fill((x0 - 1, 4, z0 - 1), (x0 + 7, 4, z0 + 7), "sp")
        fill((x0 + 2, 0, z0 + 6), (x0 + 3, 1, z0 + 6), "a")
        blk((x0 + 2, 3, z0 + 6), "la")
    for x, z in ((-18, 6), (18, -6), (10, 18), (-8, 20), (20, 14), (-22, 2)):
        blk((x, 0, z), "ol")
        blk((x, 1, z), "ol")
        blk((x, 2, z), "ol")
        fill((x - 2, 3, z - 2), (x + 2, 5, z + 2), "lv")
    for x in range(-12, 13, 4):
        blk((x, 0, -8), "po")
    return _wrap("market-square", "day", OPS, PROPS, 46, 150,
                 cameras={"stall-front": ((0.0, 2.10, -7.4), [0.0, 1.25, 0.0], 46),
                          "board-cu": ((0.2, 2.15, -4.4), [0.0, 3.60, -2.0], 40),
                          "counter-cu": ((-2.0, 2.00, -3.6), [0.2, 1.05, -0.6], 42),
                          "crowd-wide": ((0.0, 2.2, -12.5), [0.0, 1.25, 0.0], 52),
                          "square-high": ((10.0, 4.6, -14.0), [0.0, 1.2, 2.0], 56)})


def build_market_flooded() -> dict:
    """beat 6-7 (the opposite morning): the same stall with the mine flooded and the price cut to five."""
    OPS.clear()
    PROPS.clear()
    fill((-30, -2, -30), (30, -2, 30), "d")
    fill((-30, -1, -30), (30, -1, 30), "g")
    fill((-16, -1, -8), (16, -1, 12), "ss")
    _stall()
    # the flood: water sheets across the low ground in front of the stall and down the mine road
    fill((-6, -1, 13), (0, -1, 24), "wa")
    fill((-2, -1, 6), (2, -1, 13), "wa")
    fill((-16, -1, 12), (-6, -1, 16), "wa")
    blk((-4, -1, 18), "lp")
    blk((2, -1, 10), "lp")
    # the mine mouth under water, rails broken
    walls((-27, 0, 15), (-17, 2, 15), "sb")
    fill((-24, 0, 15), (-22, 1, 15), "a")
    blk((-25, 0, 13), "rl")
    blk((-24, 0, 13), "rl")
    # fewer pickaxes on the counter: five, not ten (the set must agree with the line)
    for i, x in enumerate((-2.6, -1.7, -0.8, 0.1, 1.0)):
        prop(f"pick-{i + 1}", "diamond_pickaxe", [x, 1.06, -0.55], facing=-90)
    for x0, z0 in ((-24, -26), (14, -24)):
        fill((x0, -1, z0), (x0 + 6, -1, z0 + 6), "op")
        walls((x0, 0, z0), (x0 + 6, 0, z0 + 6), "c")
        walls((x0, 1, z0), (x0 + 6, 3, z0 + 6), "op")
        fill((x0 - 1, 4, z0 - 1), (x0 + 7, 4, z0 + 7), "sp")
    return _wrap("market-flooded", "day", OPS, PROPS, 38, 130,
                 cameras={"stall-front": ((0.0, 2.10, -7.4), [0.0, 1.25, 0.0], 46),
                          "flood-low": ((4.0, 2.10, 4.0), [-1.0, 0.4, 20.0], 50),
                          "counter-cu": ((-2.0, 2.00, -3.6), [0.2, 1.05, -0.6], 42)})


def build_emerald_mine() -> dict:
    """beat 5: the new vein — the whole village holding thirty instead of ten."""
    OPS.clear()
    PROPS.clear()
    fill((-16, -2, -12), (16, -2, 16), "ds")
    fill((-16, -1, -12), (16, -1, 16), "gr")
    walls((-16, 0, 16), (16, 4, 16), "ds")
    walls((-16, 0, -12), (-16, 4, 16), "ds")
    walls((16, 0, -12), (16, 4, 16), "ds")
    # the vein: a wide emerald face, the thing that started it
    for x in range(-11, 12, 2):
        for y in (0, 1, 2):
            blk((x, y, 15), "em")
    # the floor of the seam, and emeralds knocked loose
    for i, (x, z) in enumerate(((-4, 6), (-2, 8), (1, 5), (3, 9), (0, 11), (-6, 10), (5, 7), (2, 3))):
        prop(f"loose-{i + 1}", "emerald", [x, 0.08, z], scale=1.1)
    # the rail and carts to the seam
    fill((-1, -1, -8), (1, -1, 12), "gr")
    for z in range(-7, 13, 2):
        blk((0, 0, z), "rl")
    blk((-6, 2, 10), "la")
    blk((6, 2, 10), "la")
    blk((-6, 0, 3), "ba")
    blk((7, 0, 4), "ba")
    blk((-9, -1, 4), "mb")
    blk((8, -1, 2), "mb")
    return _wrap("emerald-mine", "day", OPS, PROPS, 32, 120,
                 cameras={"vein-cu": ((0.0, 2.05, 6.0), [0.0, 0.90, 15.0], 44),
                          "mine-wide": ((0.0, 2.10, -9.0), [0.0, 1.20, 15.0], 52),
                          "loose-low": ((3.0, 2.05, 2.0), [-2.0, 0.20, 8.0], 48)})


def _wrap(set_id: str, preset: str, ops: list[dict], props: list[dict], fog_near: int, fog_far: int, *,
          cameras: dict) -> dict:
    if MISSING:
        raise SystemExit(f"{set_id}: blocks not in SAFE: {sorted(MISSING)}")
    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        # only the keys an op uses (mc-stage validates every entry, used or not), and "a" = air so a set can
        # carve an opening
        "palette": {k: PAL[k] for k in sorted({op.get("block") or op.get("with") for op in ops} | {"a"})
                    if k in PAL},
        "ops": list(ops),
        "sky": {"preset": preset, "fogNear": fog_near, "fogFar": fog_far},
        "mobs": [],
        "props": list(props),
        "characters": [],
        # zod .min(1): a set with no camera mark cannot be staged at all
        "cameras": [{"id": cid, "position": list(pos), "lookAt": list(look), "fov": fov}
                    for cid, (pos, look, fov) in cameras.items()],
    }


def main() -> None:
    sets = {
        "market-square": build_market_square,
        "market-flooded": build_market_flooded,
        "emerald-mine": build_emerald_mine,
    }
    # the old mine-morning set is superseded by emerald-mine
    stale = HERE / "mine-morning.voxel.json"
    if stale.is_file():
        stale.unlink()
    for name, fn in sets.items():
        d = fn()
        for field in ("ops", "cameras"):
            assert d[field], f"{name}: '{field}' is empty - mc-stage rejects the set (zod min(1))"
        for cam in d["cameras"]:
            assert cam["position"][1] >= 1.95, f"{name}: mark {cam['id']} is too low"
        for pr in d["props"]:
            for req in ("id", "item" if "item" in pr else "block", "at", "heldBy", "facing"):
                assert req in pr, f"{name}: prop {pr.get('id')} is missing '{req}'"
        (HERE / f"{name}.voxel.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
        print(f"wrote sets/{name}.voxel.json  ({len(d['ops'])} ops, {len(d['props'])} props, {len(d['cameras'])} marks)")


if __name__ == "__main__":
    main()
