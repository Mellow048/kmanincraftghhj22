#!/usr/bin/env python3
"""
Procedural sets for `the-player-who-placed-214-beds` (Server Lore).

  - smp-day   (01..10, 32..34): Bright sunlit SMP — spawn plaza (BED BOY sign + TIMES LOST scoreboard sign),
              winding dirt_path S-trail around the lake with six white/red wool trail beds, lake (x 11..15 z -4..-2),
              Noah's south-door house (x 17..23 z 1..6), two flanking cottages, border forest.
  - smp-night (18..26):            Same geometry, night sky, trail beds GONE (broken), lamps lit — bully beat + owner walk.
  - irl-room  (11..17, 21..22, 35): Dark bedroom, monitor desk (broken keys), west red bed, north moon window, east doorway.
  - smp-after (27..37):            Same geometry + gravel road (same cells as the S-path), lantern posts, midway
              shelter (posts + spruce roof + red/white wool bed) — built by the server via `waves` in shots 28..30.

Road/shelter/lantern cell coordinates are exported to spots.json for the `waves` build animation.
"""
from __future__ import annotations

import json
from pathlib import Path

SETS_DIR = Path(__file__).resolve().parent

PALETTE = {
    "gr": "grass_block", "dr": "dirt", "dp": "dirt_path", "gv": "gravel", "sa": "sand",
    "cb": "cobblestone", "sb": "stone_bricks", "pa": "polished_andesite", "st": "stone",
    "ms": "mossy_cobblestone", "op": "oak_planks", "ol": "oak_log", "sp": "spruce_planks",
    "sl": "spruce_log", "dk": "dark_oak_planks", "gl": "glass", "sn": "sea_lantern",
    "lt": "lantern", "cf": "campfire", "bk": "bookshelf", "br": "barrel",
    "rl": "redstone_lamp", "lv": "oak_leaves", "wt": "water", "qb": "quartz_block",
    "rw": "red_wool", "ww": "white_wool", "su": "shroomlight",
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
        self.grid[(int(x), int(y), int(z))] = pal

    def pop(self, x: int, y: int, z: int) -> None:
        self.grid.pop((int(x), int(y), int(z)), None)

    def to_ops(self) -> list[dict]:
        return [{"op": "block", "at": [x, y, z], "block": p} for (x, y, z), p in sorted(self.grid.items())]

    def used_palette(self) -> dict[str, str]:
        used = set(self.grid.values())
        return {k: PALETTE[k] for k in sorted(used)}


def add_oak_tree(b: OpBuilder, tx: int, tz: int, h: int = 5) -> None:
    for y in range(0, h):
        b.set(tx, y, tz, "ol")
    b.box(tx - 2, h - 1, tz - 2, tx + 2, h, tz + 2, "lv")
    b.box(tx - 1, h + 1, tz - 1, tx + 1, h + 1, tz + 1, "lv")
    b.set(tx, h + 2, tz, "lv")


def add_cottage(b: OpBuilder, x0: int, z0: int, x1: int, z1: int, h: int = 4, door_face: str = "south") -> None:
    b.box(x0, -1, z0, x1, -1, z1, "op")
    for y in range(0, h):
        for x in range(x0, x1 + 1):
            b.set(x, y, z0, "sl" if y == 0 else "op")
            b.set(x, y, z1, "sl" if y == 0 else "op")
        for z in range(z0, z1 + 1):
            b.set(x0, y, z, "sl" if y == 0 else "op")
            b.set(x1, y, z, "sl" if y == 0 else "op")
    for cx in (x0, x1):
        for cz in (z0, z1):
            b.box(cx, 0, cz, cx, h, cz, "ol")
    b.box(x0, h, z0, x1, h, z1, "sp")
    b.box(x0 + 1, h + 1, z0 + 1, x1 - 1, h + 1, z1 - 1, "dk")
    mx = (x0 + x1) // 2
    if door_face == "south":
        for y in (0, 1, 2):
            for x in (mx - 1, mx):
                b.pop(x, y, z1)
        b.set(x0 + 1, 2, z1, "gl")
        b.set(x1 - 1, 2, z1, "gl")
        b.set(mx - 2, 1, z1 + 1, "lt")
        b.set(mx + 1, 1, z1 + 1, "lt")


def path_cells() -> list[tuple[int, int, int]]:
    """The S-curve trail from the spawn plaza to Noah's house (ground layer y=-1)."""
    cells: set[tuple[int, int, int]] = set()
    for x in range(6, 9):      # A: east out of plaza
        for z in range(4, 7):
            cells.add((x, -1, z))
    for x in range(8, 11):     # B: north jog
        for z in range(1, 7):
            cells.add((x, -1, z))
    for x in range(10, 17):    # C: north band above the lake
        for z in range(1, 4):
            cells.add((x, -1, z))
    for x in range(16, 21):    # D: south jog down to the front door
        for z in range(1, 7):
            cells.add((x, -1, z))
    return sorted(cells)


def lantern_post_cells() -> list[tuple[int, int, int]]:
    """Lantern posts flanking the trail (offset off the path cells)."""
    posts = [(7, 3), (9, 7), (9, 0), (12, 0), (15, 0), (18, 7), (20, 7)]
    cells: list[tuple[int, int, int]] = []
    for (x, z) in posts:
        cells.append((x, 0, z))
        cells.append((x, 1, z))
    return cells


def shelter_cells() -> list[tuple[int, int, int]]:
    """Midway halfway shelter on the grass gap south of the north band."""
    cells = [(12, 0, 4), (12, 1, 4), (14, 0, 4), (14, 1, 4)]       # posts
    for x in range(12, 15):                                          # 3x2 spruce roof at y=2
        for z in (4, 5):
            cells.append((x, 2, z))
    cells += [(13, 0, 4), (13, 0, 5)]                                # red wool + white wool bed
    return cells


def lantern_cells() -> list[tuple[int, int, int]]:
    posts = [(7, 3), (9, 7), (9, 0), (12, 0), (15, 0), (18, 7), (20, 7)]
    return [(x, 1, z) for (x, z) in posts]


BED_SPOTS = [(7, 5), (9, 2), (12, 2), (14, 2), (17, 3), (19, 5)]


def build_overworld(set_id: str, sky_preset: str, with_road: bool) -> tuple[dict, list[list[int]]]:
    b = OpBuilder()
    b.box(-40, -1, -40, 40, -1, 40, "gr")

    # spawn plaza (polished andesite) + spawn pad lamp
    b.box(-6, -1, 1, 6, -1, 9, "pa")
    b.set(0, 0, 5, "rl")
    for (lx, lz) in ((-6, 1), (6, 1), (-6, 9), (6, 9)):
        b.set(lx, 0, lz, "ol")
        b.set(lx, 1, lz, "lt")

    # trail (gravel once the server helps; dirt before)
    route = path_cells()
    for (x, y, z) in route:
        b.grid[(x, y, z)] = "gv" if with_road else "dp"

    # lake + sand rim (north of the north band)
    b.box(10, -1, -5, 16, -1, -1, "sa")
    b.box(11, -1, -4, 15, -1, -2, "wt")

    # Noah's house — south door faces the camera corridor (x 17..23, z 1..6)
    add_cottage(b, 17, 1, 23, 6, h=4, door_face="south")
    # door cells already popped (warm interior glow); wall lanterns flank the doorway
    b.set(18, 1, 6, "lt")
    b.set(21, 1, 6, "lt")

    # flanking cottages
    add_cottage(b, -15, -5, -11, -1, h=4, door_face="south")
    add_cottage(b, 25, 3, 29, 7, h=4, door_face="south")

    # the six trail beds (broken for good in night/after sets)
    if not with_road and sky_preset == "day":
        for (bx, bz) in BED_SPOTS:
            b.set(bx, 0, bz, "ww")
            b.set(bx + 1, 0, bz, "rw")

    # lantern road + shelter (the server-built part)
    road_cells: list[list[int]] = []
    if with_road:
        for (x, y, z) in route:
            road_cells.append([x, y, z])
        for (x, y, z) in lantern_post_cells():
            b.set(x, y, z, "ol")
            road_cells.append([x, y, z])
        for (x, y, z) in lantern_cells():
            b.grid.pop((x, y, z), None)
            b.set(x, y, z, "lt")
        # posts already include y=1 cell; mark the lantern cell block as lantern for the wave
        for (x, y, z) in shelter_cells():
            if y == 2:
                b.set(x, y, z, "sp")
            elif y == 0 and z == 4 and x in (12, 14):
                b.set(x, y, z, "ol")
            elif y == 1 and x in (12, 14):
                b.set(x, y, z, "ol")
            elif (x, y, z) == (13, 0, 4):
                b.set(x, y, z, "rw")
            elif (x, y, z) == (13, 0, 5):
                b.set(x, y, z, "ww")
            road_cells.append([x, y, z])

    # border forest (kept >= 18m clear of the action)
    trees = [(-28, -20, 6), (-30, 2, 5), (-26, 18, 6), (-14, 26, 5), (8, 26, 6),
             (26, 20, 5), (32, 2, 6), (28, -18, 6), (12, -24, 5), (-12, -26, 6), (-22, -12, 5)]
    for tx, tz, th in trees:
        add_oak_tree(b, tx, tz, th)

    cams = [
        {"id": "wide", "position": [0.0, 2.6, 13.0], "lookAt": [2.0, 0.8, 3.0], "fov": 50},
        {"id": "close", "position": [-4.5, 1.6, 8.5], "lookAt": [0.5, 1.0, 4.0], "fov": 42},
    ]
    voxel = {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": b.used_palette(),
        "ops": b.to_ops(),
        "sky": {"preset": sky_preset, "fogNear": 26 if sky_preset == "day" else 20,
                "fogFar": 96 if sky_preset == "day" else 66},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": cams,
    }
    return voxel, road_cells


def build_irl_bedroom(set_id: str = "irl-room") -> dict:
    b = OpBuilder()
    b.box(-28, -1, -28, 28, -1, 28, "gr")
    for tx, tz, th in ((-6, -15, 5), (0, -16, 6), (7, -15, 5), (-12, -10, 5), (12, -10, 5)):
        add_oak_tree(b, tx, tz, th)

    # dark wood floor + spruce/slate walls (open front + open east so cameras never clip)
    b.box(-6, -1, -6, 7, -1, 5, "dk")
    for y in range(0, 5):
        for x in range(-6, 8):
            b.set(x, y, -6, "sb" if y > 0 else "sp")
        for z in range(-6, 6):
            b.set(-6, y, z, "sb" if y > 0 else "sp")

    # moon window on the north wall
    for wx in (-1, 0, 1):
        for wy in (2, 3):
            b.set(wx, wy, -6, "gl")

    # monitor desk (DeskComputer draws the glowing PC on top at y=1)
    b.box(-1, 0, -4, 2, 0, -4, "sp")
    b.set(-1, 1, -4, "lt")

    # bookshelf + red bed along the west wall
    b.box(-5, 0, -5, -5, 2, -3, "bk")
    b.box(-5, 0, 0, -3, 0, 2, "rw")
    b.set(-5, 0, 0, "ww")

    return {
        "schemaVersion": "1.0.0",
        "kind": "VoxelSet",
        "id": set_id,
        "theme": "village",
        "mcVersion": "1.21.10",
        "palette": b.used_palette(),
        "ops": b.to_ops(),
        "sky": {"preset": "night", "fogNear": 18, "fogFar": 60},
        "mobs": [],
        "props": [],
        "characters": [],
        "cameras": [
            {"id": "wide", "position": [3.4, 2.1, 2.6], "lookAt": [-0.6, 1.0, -3.2], "fov": 46},
            {"id": "close", "position": [1.9, 1.5, 0.3], "lookAt": [-0.3, 1.1, -3.4], "fov": 40},
        ],
    }


def main() -> None:
    after_vox, road_cells = build_overworld("smp-after", "day", with_road=True)
    day_vox, _ = build_overworld("smp-day", "day", with_road=False)
    night_vox, _ = build_overworld("smp-night", "night", with_road=False)
    room_vox = build_irl_bedroom("irl-room")

    bd_day = {"radius": 170, "hills": 6, "mountains": 26, "trees": 0.46, "carry": 22, "clouds": False, "seed": 11}
    bd_night = {"radius": 170, "hills": 6, "mountains": 26, "trees": 0.46, "carry": 22, "clouds": False, "seed": 23}
    specs = [("smp-day", day_vox, bd_day), ("smp-night", night_vox, bd_night),
             ("irl-room", room_vox, bd_night), ("smp-after", after_vox, bd_day)]
    for sid, data, bd in specs:
        p = SETS_DIR / f"{sid}.voxel.json"
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        bp = SETS_DIR / f"{sid}.backdrop.json"
        bp.write_text(json.dumps(bd, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {p.name} ({len(data['ops'])} ops) + {bp.name}")

    shot_sets = {}
    for i in range(1, 38):
        if 11 <= i <= 17 or i in (21, 22, 35):
            shot_sets[f"{i:02d}"] = "irl-room"
        elif 18 <= i <= 26:
            shot_sets[f"{i:02d}"] = "smp-night"
        elif i >= 27:
            shot_sets[f"{i:02d}"] = "smp-after"
        else:
            shot_sets[f"{i:02d}"] = "smp-day"

    anchors = {
        "defaultSet": "smp-day",
        "defaultCamera": "wide",
        "shotSets": shot_sets,
        "spots": {
            "spawn": [0.0, 0.0, 5.0],
            "bed-boy-sign": [1.2, 0.0, 3.0],
            "times-lost-sign": [-1.6, 0.0, 3.2],
            "trail-start": [3.6, 0.0, 5.2],
            "trail-mid": [12.5, 0.0, 2.0],
            "house-door": [19.5, 0.0, 7.0],
            "irl-desk": [-0.3, 0.0, -2.6],
        },
        "cameras": {
            "wide": {"pos": [0.0, 2.6, 13.0], "look": [2.0, 0.8, 3.0], "fov": 50},
            "close": {"pos": [-4.5, 1.6, 8.5], "look": [0.5, 1.0, 4.0], "fov": 42},
        },
        "roadCells": road_cells,
    }
    (SETS_DIR / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    (SETS_DIR / "spots.json").write_text(json.dumps({"roadCells": road_cells}, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anchors.json + spots.json ({len(road_cells)} road cells)")


if __name__ == "__main__":
    main()
