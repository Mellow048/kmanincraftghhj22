#!/usr/bin/env python3
"""Snow-pass sets for `in-this-town-i-laughed-at-my-dads-rabbit-boots` (vanilla 1.21.10 blockstates via OpBuilder).

Sets (kebab-case):
  snow-gate        stone apron + open spruce north gate, west boot-hook post, east guard post, north test drift
                   (iron-boot pit + anvil drop plank), south village road & flanking snow-roofed houses (01,05,06,09..13,15..17)
  school-drift     schoolhouse + direct white snow shortcut vs long curved stone path (07..08)
  hearth-cabin     cutaway warm spruce/stone cabin: table, back-wall helmet shelf, stone hearth, open +Z/+X upper (02..03,33..34)
  snow-pass        outer stone lip + outer gatepost/golem stone + boot hook, wide powder-snow field, sunken hunter pits,
                   Dad hollow, ruined fort with gold-trimmed chest, east rock ridge for 3 skeletons (04,14,18..32)
  snow-gate-dawn   morning gate + fresh snow + half-buried iron gear out in the drift (35..37)

Sunken actors stand in AIR cells at y=-1 (over y=-2 dark stone) ringed by snow/powder_snow + BlockProp drift collars,
so bodies are never swallowed by an opaque cube. Walkable ground top is y=0.0 everywhere; cameras stay z>=8 (+Z open)
or inside cutaway rooms with clear sightlines.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402  (reuse write_variant / write_anchors statics)

SETS_DIR = Path(__file__).resolve().parent

PALETTE = {
    "sn": "snow_block",
    "pw": "powder_snow",
    "s1": "snow[layers=1]",
    "s2": "snow[layers=2]",
    "s3": "snow[layers=3]",
    "dt": "dirt",
    "st": "stone",
    "sb": "stone_bricks",
    "cs": "cracked_stone_bricks",
    "mc": "mossy_cobblestone",
    "cb": "cobblestone",
    "gr": "gravel",
    "pi": "packed_ice",
    "sl": "spruce_log",
    "sp": "spruce_planks",
    "dp": "dark_oak_planks",
    "op": "oak_planks",
    "ol": "oak_log",
    "lv": "spruce_leaves",
    "br": "bricks",
    "ww": "white_wool",
    "rw": "red_wool",
    "cw": "cyan_wool",
    "ir": "iron_block",
    "au": "gold_block",
    "lt": "lantern[hanging=false]",
    "cf": "campfire[facing=south,lit=true]",
    "fn": "furnace[facing=south,lit=true]",
    "ch": "barrel[facing=up]",
    "av": "anvil[facing=south]",
    "bk": "bookshelf",
    "gl": "glass",
    "ce": "chest[facing=south,type=single]",
    "cp": "carved_pumpkin[facing=south]",
    "sn_st": "stone_brick_stairs[facing=south]",
    "st_n": "stone_brick_stairs[facing=north]",
    "ss": "spruce_stairs[facing=south]",
    "slb": "spruce_slab[type=bottom]",
    "stb": "stone_brick_slab[type=bottom]",
    "dl": "spruce_door[half=lower,facing=south,hinge=left,open=false]",
    "du": "spruce_door[half=upper,facing=south,hinge=left,open=false]",
}


class OpBuilder:
    def __init__(self) -> None:
        self.grid: dict[tuple[int, int, int], str] = {}

    def set(self, x: int, y: int, z: int, pal: str) -> None:
        self.grid[(x, y, z)] = pal

    def pop(self, x: int, y: int, z: int) -> None:
        self.grid.pop((x, y, z), None)

    def box(self, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int, pal: str) -> None:
        for y in range(min(y0, y1), max(y0, y1) + 1):
            for z in range(min(z0, z1), max(z0, z1) + 1):
                for x in range(min(x0, x1), max(x0, x1) + 1):
                    self.grid[(x, y, z)] = pal

    def clear(self, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int) -> None:
        for y in range(min(y0, y1), max(y0, y1) + 1):
            for z in range(min(z0, z1), max(z0, z1) + 1):
                for x in range(min(x0, x1), max(x0, x1) + 1):
                    self.grid.pop((x, y, z), None)

    def voxel(self, set_id: str, *, dawn: bool = False, overcast: bool = False) -> dict:
        used = sorted(set(self.grid.values()))
        sky = {"preset": "day", "fogNear": 22, "fogFar": 70}
        if overcast:
            sky.update({"skyColor": "#bfd3e6", "fogColor": "#cdddeb", "fogNear": 16, "fogFar": 56})
        if dawn:
            sky.update({"skyColor": "#f3d8b4", "fogColor": "#f0dcc2", "fogNear": 24, "fogFar": 76})
        return {
            "schemaVersion": "1.0.0",
            "kind": "VoxelSet",
            "id": set_id,
            "theme": "village",
            "mcVersion": "1.21.10",
            "palette": {k: PALETTE[k] for k in used},
            "ops": [{"op": "block", "at": [x, y, z], "block": p} for (x, y, z), p in sorted(self.grid.items())],
            "sky": sky,
            "mobs": [],
            "props": [],
            "characters": [],
            "cameras": [{"id": "wide", "position": [0.0, 2.2, 11.8], "lookAt": [0.0, 1.1, 3.0], "fov": 48}],
        }


def spruce_tree(b: OpBuilder, tx: int, tz: int, h: int = 6) -> None:
    for y in range(0, h):
        b.set(tx, y, tz, "sl")
    for layer, (yy, r) in enumerate(((h - 4, 2), (h - 3, 2), (h - 2, 1), (h - 1, 1), (h, 0))):
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if abs(dx) + abs(dz) <= r + 1 and (dx or dz or layer >= 2):
                    b.set(tx + dx, yy, tz + dz, "lv")
        if r >= 1:
            b.set(tx + r, yy + 1, tz, "s2")
            b.set(tx - r, yy + 1, tz, "s2")
            b.set(tx, yy + 1, tz + r, "s2")
    b.set(tx, h + 1, tz, "s2")


def snow_house(b: OpBuilder, x0: int, z0: int, w: int, d: int, *, wall: str = "sp", lit: bool = True,
               door_open: bool = True) -> None:
    """Front faces +Z at zf = z0 + d - 1 (keep zf <= 2 near cameras). Floor top y=0.0."""
    x1, zf = x0 + w - 1, z0 + d - 1
    h = 4
    b.box(x0 - 1, -2, z0 - 1, x1 + 1, -2, zf + 1, "st")
    b.box(x0, -1, z0, x1, -1, zf, "sp")
    b.box(x0, 0, z0, x1, h - 1, z0, "sb")
    b.box(x0, 0, zf, x1, 1, zf, "cb")
    b.box(x0, 2, zf, x1, h - 1, zf, wall)
    for z in range(z0, zf + 1):
        for y in range(0, h):
            b.set(x0, y, z, "sl" if z in (z0, zf) else ("cb" if y == 0 else wall))
            b.set(x1, y, z, "sl" if z in (z0, zf) else ("cb" if y == 0 else wall))
    for cx in (x0, x1):
        for cz in (z0, zf):
            b.box(cx, 0, cz, cx, h - 1, cz, "sl")
    b.box(x0, h - 1, zf, x1, h - 1, zf, "sl")
    # Stepped gable roof along z, snow-capped ridge
    for step in range(0, (d // 2) + 1):
        ya = h + step
        za, zb = z0 - 1 + step, zf + 1 - step
        if za > zb:
            break
        b.box(x0 - 1, ya, za, x1 + 1, ya, za, "dp")
        b.box(x0 - 1, ya, zb, x1 + 1, ya, zb, "dp")
        b.box(x0 - 1, ya + 1, za, x1 + 1, ya + 1, za, "s2" if za != zb else "sn")
        if zb != za:
            b.box(x0 - 1, ya + 1, zb, x1 + 1, ya + 1, zb, "s2")
    # Door + warm windows + interior hints
    dx = x0 + w // 2
    b.clear(dx, 0, zf, dx, 1, zf)
    if not door_open:
        b.set(dx, 0, zf, "dl")
        b.set(dx, 1, zf, "du")
    for wx in (x0 + 1, x1 - 1):
        if wx != dx:
            b.set(wx, 2, zf, "gl")
    b.set(dx, 2, zf, "lt" if lit else "slb")
    b.set(x0 + 1, 0, z0 + 1, "ch")
    b.set(x1 - 1, 0, z0 + 1, "bk")
    # Chimney w/ furnace glow inside
    b.box(x1 - 1, 0, z0 + 1, x1 - 1, h + 2, z0 + 1, "cb")
    b.set(x1 - 1, 0, z0 + 2, "fn" if lit else "cb")


def build_snow_gate(*, dawn: bool = False) -> tuple[OpBuilder, dict]:
    b = OpBuilder()
    b.box(-26, -2, -18, 26, -2, 18, "dt")
    b.box(-26, -1, -18, 26, -1, 18, "sn")
    # North powder-snow test field past stone edge
    b.box(-22, -1, -16, 22, -1, -3, "pw")
    # Stone road + north apron + plaza
    b.box(-2, -1, -2, 2, -1, 16, "sb")
    b.box(-7, -1, -2, 7, -1, 3, "sb")
    b.box(-9, -1, 4, 9, -1, 11, "cb")
    for z in range(-2, 16, 3):
        b.set(-2, -1, z, "mc")
        b.set(2, -1, z + 1 if z + 1 <= 16 else z, "mc")
    # Curb stones where safe stone meets deep snow + snowbanks off path
    for x in range(-9, 10):
        if -2 <= x <= 2:
            continue
        b.set(x, 0, -2, "cb" if x % 3 else "mc")
    for x in range(-12, 13):
        if abs(x) >= 4:
            b.set(x, 0, 6 if x % 2 else 9, "s2")
    # Test pit (iron boots sink) at [-2,-1,-5] and anvil drop hole at [-7,-1,-4]
    b.pop(-2, -1, -5)
    b.set(-2, -2, -5, "st")
    b.pop(-7, -1, -4)
    b.set(-7, -2, -4, "st")
    # Anvil demo plank juts north from the west wall (z=0) over the powder; top y=1.0
    b.box(-8, 0, -3, -7, 0, 0, "sp")
    b.box(-8, -1, -3, -8, -1, -3, "sl")
    b.box(-7, -1, -3, -7, 0, -3, "sl")

    # Gate towers x=-6..-4 & 4..6, z=-1..1; open span x=-3..3, lintel y=4
    for x0, x1 in ((-6, -4), (4, 6)):
        b.box(x0, 0, -1, x1, 2, 1, "sb")
        b.box(x0, 3, -1, x1, 4, 1, "sp")
        b.box(x0 - 1 if x0 < 0 else x0, 5, -2, x1 if x0 < 0 else x1 + 1, 5, 2, "dp")
        b.box(x0 - 1 if x0 < 0 else x0, 6, -2, x1 if x0 < 0 else x1 + 1, 6, 2, "sn")
        for cx in (x0, x1):
            b.box(cx, 0, -1, cx, 4, -1, "sl")
            b.box(cx, 0, 1, cx, 4, 1, "sl")
        # South-facing step block for upper wall watch spot [5,2,2]
        b.set((x0 + x1) // 2, 1, 2, "sb")
        b.set((x0 + x1) // 2, 2, 1, "stb")
    b.box(-3, 4, -1, 3, 4, 1, "sl")
    b.box(-3, 5, -1, 3, 5, 1, "sn")
    if not dawn:
        b.set(-3, 3, 1, "lt")
        b.set(3, 3, 1, "lt")
        b.box(-3, 4, 1, -3, 4, 1, "ir")
    # Wall stubs with snow caps
    b.box(-20, 0, 0, -7, 2, 1, "cb")
    b.box(7, 0, 0, 20, 2, 1, "cb")
    b.box(-20, 3, 0, -7, 3, 1, "s3")
    b.box(7, 3, 0, 20, 3, 1, "s3")
    for x in (-18, -12, 12, 18):
        b.box(x, 0, 0, x, 3, 1, "sl")

    # West boot-hook post [-3,0,3] + east guard post [3,0,3]
    b.box(-3, 0, 3, -3, 2, 3, "sl")
    b.set(-3, 2, 4, "sp")          # peg arm toward lens; hanging boots prop attaches at [-3.0,1.25,4.05]
    if not dawn:
        b.set(-4, 1, 3, "lt")
    b.box(4, 0, 4, 4, 1, 4, "sl")
    if not dawn:
        b.set(4, 2, 4, "lt")
    # Road lanterns (off at dawn)
    for z in (8, 13):
        for x in (-4, 4):
            b.box(x, 0, z, x, 1, z, "sl")
            if not dawn:
                b.set(x, 2, z, "lt")
            else:
                b.set(x, 2, z, "s2")

    # Flanking houses (fronts at zf<=2 or far south flanks) & spruce silhouettes
    snow_house(b, -16, z0=-3, w=6, d=5, wall="sp", lit=not dawn)
    snow_house(b, 10, z0=-3, w=6, d=5, wall="op", lit=not dawn)
    snow_house(b, -17, z0=5, w=5, d=4, wall="sp", lit=not dawn)
    snow_house(b, 12, z0=5, w=5, d=4, wall="sp", lit=not dawn)
    for tx, tz, th in ((-22, -8, 7), (-14, -12, 6), (15, -13, 7), (22, -7, 6), (-23, 4, 6), (23, 5, 6)):
        spruce_tree(b, tx, tz, th)

    if dawn:
        # Half-buried iron gear mound left out in drift + smooth fresh snow over old test pit
        b.set(-2, -1, -5, "pw")
        b.box(4, -1, -7, 6, 0, -6, "sn")
        b.box(-6, -1, -8, -5, 0, -7, "sn")

    spots = {
        "hook_post": [-3.0, 0.0, 3.6],
        "guard_post": [3.2, 0.0, 3.5],
        "test_pit": [-2.0, 0.0, -4.5],
        "anvil_plank": [-7.2, 1.0, -2.4],
        "anvil_tip": [-7.2, 1.02, -3.15],
        "anvil_hole": [-7.0, -1.0, -4.0],
        "upper_step": [5.0, 2.0, 2.0],
        "south_road": [0.0, 0.0, 9.5],
        "gate_center": [0.0, 0.0, 0.5],
    }
    return b, spots


def build_school_drift() -> tuple[OpBuilder, dict]:
    b = OpBuilder()
    b.box(30, -2, -14, 56, -2, 16, "dt")
    b.box(30, -1, -14, 56, -1, 16, "sn")
    b.box(36, -1, 3, 50, -1, 7, "pw")       # direct snow shortcut (leather boots cross on top)
    # Long curved stone path around south edge
    b.box(35, -1, 9, 51, -1, 10, "sb")
    b.box(35, -1, 2, 36, -1, 10, "sb")
    b.box(50, -1, 2, 51, -1, 10, "sb")
    for x in range(37, 50, 3):
        b.set(x, 0, 8, "cb")
    # Schoolhouse x=41..49, z=-4..1 (front z=1), open door x=44..45, cyan/red wool trim
    snow_house(b, 41, z0=-4, w=9, d=6, wall="sp", lit=True)
    b.clear(44, 0, 1, 45, 2, 1)
    b.box(43, 3, 2, 46, 3, 2, "rw")
    b.set(43, 2, 1, "cw")
    b.set(46, 2, 1, "cw")
    b.box(43, -1, 2, 46, -1, 2, "sb")
    b.box(42, 0, -2, 43, 1, -2, "bk")
    b.box(47, 0, -2, 48, 1, -2, "bk")
    b.box(43, 0, -3, 46, 3, -3, "dp")  # chalkboard dark planks on back wall
    b.box(44, 1, -3, 45, 2, -3, "ww")
    # Yard posts + snowman on right flank
    for px in (34, 53):
        b.box(px, 0, 5, px, 1, 5, "sl")
        b.set(px, 2, 5, "lt")
    b.box(53, 0, 1, 53, 0, 1, "sn")
    b.set(53, 1, 1, "sn")
    b.set(53, 2, 1, "cp")
    b.set(53, 3, 1, "s2")
    for tx, tz, th in ((33, -8, 6), (54, -9, 7), (38, -11, 6), (50, -12, 6)):
        spruce_tree(b, tx, tz, th)
    return b, {
        "shortcut_start": [39.0, 0.0, 5.5],
        "school_door": [44.8, 0.0, 2.2],
        "stone_path": [42.0, 0.0, 9.8],
        "snowman": [53.5, 0.0, 1.5],
    }


def build_hearth_cabin() -> tuple[OpBuilder, dict]:
    b = OpBuilder()
    b.box(-2, -2, -5, 11, -2, 6, "st")
    b.box(0, -1, -3, 9, -1, 4, "sp")
    # Back wall z=-3 with cool window at x=2 & stone hearth nook x=6..8
    b.box(0, 0, -3, 9, 3, -3, "sp")
    b.box(0, 0, -3, 9, 0, -3, "cb")
    for x in (0, 3, 6, 9):
        b.box(x, 0, -3, x, 4, -3, "sl")
    b.set(2, 1, -3, "gl")
    b.set(2, 2, -3, "gl")
    b.set(1, 1, -3, "gl")
    # Left wall x=0 full, right wall x=9 back half only (cutaway), front z=4 corner returns only
    b.box(0, 0, -2, 0, 3, 4, "sp")
    b.box(9, 0, -3, 9, 3, 0, "sp")
    b.box(0, 0, 4, 1, 3, 4, "sp")
    b.box(8, 0, 4, 9, 2, 4, "sp")
    # Open roof beams over back half only
    for bx in (0, 4, 9):
        b.box(bx, 4, -3, bx, 4, 0, "sl")
    b.box(0, 4, -3, 9, 4, -3, "dp")
    # Wall shelf for dented iron helmet at [5,2,-2.5]
    b.box(4, 2, -2, 6, 2, -2, "slb")
    b.set(4, 3, -3, "lt")
    # Block table x=2..3, z=0..1: top y=1.0 (comfortable hand height) + low stools
    b.box(2, 0, 0, 3, 0, 1, "op")
    b.set(2, 0, 2, "slb")
    b.set(4, 0, 1, "slb")
    # Stone hearth x=7..8, z=-2: campfire top below mantle
    b.box(6, 0, -2, 9, 0, -2, "cb")
    b.set(7, 0, -2, "cf")
    b.box(6, 1, -2, 6, 3, -2, "sb")
    b.box(8, 1, -2, 9, 3, -2, "sb")
    b.box(6, 3, -2, 9, 3, -2, "sb")
    b.set(8, 0, -1, "ch")
    # Bench by fire for rescued hunters + rug
    b.box(5, -1, 1, 7, -1, 3, "rw")
    b.box(7, 0, 1, 8, 0, 1, "sp")
    b.set(1, 0, -2, "bk")
    b.set(1, 1, -2, "bk")
    # Snow outside window & open doorway on left front corner
    b.box(-1, -1, -6, 3, -1, -4, "sn")
    return b, {
        "table": [2.8, 1.02, 0.5],
        "shelf": [5.0, 2.52, -2.35],
        "hearth": [7.0, 0.5, -1.5],
        "bench": [7.4, 0.5, 1.4],
        "room_center": [4.5, 0.0, 1.0],
    }


def build_snow_pass() -> tuple[OpBuilder, dict]:
    b = OpBuilder()
    b.box(-24, -2, -26, 24, -2, 6, "dt")
    b.box(-24, -2, -26, 24, -2, 6, "st")
    b.box(-24, -1, -26, 24, -1, 6, "sn")
    # Deep snowfield (looks identical on top to snow_block)
    b.box(-20, -1, -24, 21, -1, -2, "pw")
    # Outer stone lip z=0..4 + gatepost anchor + golem stone + outer boot hook
    b.box(-8, -1, 0, 10, -1, 4, "sb")
    for x in range(-8, 11):
        b.set(x, 0, 0, "cb" if x % 3 else "mc") if x not in (1, 2, 3) else None
    b.box(1, -1, 0, 3, -1, 1, "sb")  # open step-through over curb
    b.box(2, 0, 2, 2, 3, 2, "sl")    # outer gatepost (rope knot ties here at [2.0,1.1,1.7])
    b.set(2, 3, 1, "lt")
    b.box(-1, -1, 1, 1, -1, 3, "cb")  # golem brace stone (golem never leaves this stone)
    b.box(4, 0, 2, 4, 2, 2, "sl")     # outer boot hook post matching gate ritual
    b.set(4, 2, 3, "sp")
    b.set(5, 1, 2, "lt")
    # Sunken hunter pits + Dad hollow (air at y=-1 over dark y=-2 stone)
    for px, pz in ((6, -8), (9, -10), (8, -7)):
        b.pop(px, -1, pz)
        b.set(px, -2, pz, "st")
    # Iron boots sink hole left behind just past the step-through [3,-1,-2]
    b.pop(3, -1, -2)
    # Old fort across field x=3..12, z=-24..-18
    b.box(3, -1, -24, 12, -1, -18, "cs")
    for y in range(0, 4):
        for x in range(3, 13):
            if (x + y) % 5 != 0 or y < 2:
                b.set(x, y, -24, "sb" if y % 2 else "cs")
            if y < 3 and not (7 <= x <= 8 and y < 2):
                b.set(x, y, -18, "sb" if (x + y) % 3 else "mc")
        for z in range(-24, -18):
            if y < 2 or z % 2 == 0:
                b.set(3, y, z, "cs")
                b.set(12, y, z, "sb")
    for cx in (3, 12):
        for cz in (-24, -18):
            b.box(cx, 0, cz, cx, 4, cz, "mc")
            b.set(cx, 5, cz, "s2")
    # Gold-trimmed chest dais visible through arch at [7,0,-20]
    b.box(6, -1, -21, 9, -1, -20, "au")
    b.set(6, 0, -21, "au")
    b.set(9, 0, -21, "au")
    b.set(7, 0, -20, "ce")
    b.set(8, 0, -21, "lt")
    b.box(6, 4, -20, 9, 4, -20, "sn")  # snow-topped broken arch beam
    b.box(6, 3, -19, 9, 3, -19, "sb")
    # East rock ridge x=15..21, z=-8..-17: stepped ledges y=0..2 (skeletons rise behind front boulders to y=2.0)
    b.box(15, -1, -17, 21, 0, -9, "st")
    b.box(16, 1, -16, 21, 1, -10, "cb")
    b.box(16, 2, -16, 21, 2, -10, "sn")
    for rz in (-11, -13, -15):
        b.set(15, 2, rz, "sn")  # front boulders they stand up behind
        b.set(15, 3, rz, "s2")
    # Flanking spruces & snow hummocks away from main sightlines
    for tx, tz, th in ((-16, -10, 7), (-13, -20, 6), (19, -22, 7), (-20, -4, 6)):
        spruce_tree(b, tx, tz, th)
    for hx, hz in ((-5, -9), (-9, -15), (1, -14), (13, -6)):
        b.set(hx, 0, hz, "sn")
        b.set(hx, 1, hz, "s2")
    return b, {
        "stone_lip": [2.0, 0.0, 1.5],
        "gatepost": [2.0, 1.1, 1.7],
        "golem_stone": [0.0, 0.0, 2.0],
        "outer_hook": [4.0, 0.0, 2.6],
        "hunt1_pit": [6.0, -1.0, -8.0],
        "hunt2_pit": [9.0, -1.0, -10.0],
        "dad_hollow": [8.0, -1.0, -7.0],
        "boots_sink": [2.9, -0.05, -1.9],
        "fort_chest": [7.5, 0.6, -19.8],
        "ridge": [17.0, 3.0, -13.0],
        "field_mid": [5.0, 0.0, -5.0],
    }


def main() -> None:
    SETS_DIR.mkdir(parents=True, exist_ok=True)
    sg, sg_spots = build_snow_gate(dawn=False)
    Stage.write_variant(SETS_DIR, "snow-gate", sg.voxel("snow-gate", overcast=True), backdrop_seed=81)
    sd, sd_spots = build_school_drift()
    Stage.write_variant(SETS_DIR, "school-drift", sd.voxel("school-drift"), backdrop_seed=87)
    hc, hc_spots = build_hearth_cabin()
    Stage.write_variant(SETS_DIR, "hearth-cabin", hc.voxel("hearth-cabin"), backdrop_seed=84)
    sp, sp_spots = build_snow_pass()
    Stage.write_variant(SETS_DIR, "snow-pass", sp.voxel("snow-pass", overcast=True), backdrop_seed=90)
    gd, _ = build_snow_gate(dawn=True)
    Stage.write_variant(SETS_DIR, "snow-gate-dawn", gd.voxel("snow-gate-dawn", dawn=True), backdrop_seed=93)

    shot_sets: dict[str, str] = {}
    for n in range(1, 38):
        sid = f"{n:02d}"
        if n in (2, 3, 33, 34):
            shot_sets[sid] = "hearth-cabin"
        elif n in (7, 8):
            shot_sets[sid] = "school-drift"
        elif n == 4 or n == 14 or 18 <= n <= 32:
            shot_sets[sid] = "snow-pass"
        elif n >= 35:
            shot_sets[sid] = "snow-gate-dawn"
        else:
            shot_sets[sid] = "snow-gate"

    spots = {
        "snow_gate": sg_spots,
        "school_drift": sd_spots,
        "hearth_cabin": hc_spots,
        "snow_pass": sp_spots,
        "shot_sets": shot_sets,
    }
    (SETS_DIR / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    Stage.write_anchors(
        SETS_DIR,
        "snow-gate",
        [f"{n:02d}" for n in range(1, 38)],
        {"gate": sg_spots["gate_center"], "hook": sg_spots["hook_post"], "lip": sp_spots["stone_lip"], "fort": sp_spots["fort_chest"]},
        shot_sets=shot_sets,
    )


if __name__ == "__main__":
    main()
