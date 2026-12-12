#!/usr/bin/env python3
"""
One street, four lights. The whole film plays in a single lane so the camera can travel instead of cutting
(the topic allows three hard cuts a film; every other shot change is a glide).

  x -20..-12  kitchen     open front, counter, pantry, a standing lantern on the counter
  x -12..-7   cellar      stone room under a low ceiling: hay, barrels, a hanging lantern
  x -7..-1    kid's room  closed front with an oak door (the three-knock memory)
  x -1..6     bakery      open stall: brick oven, counter, the cake
  x 7..14     plaza       lamp post, supplies
  x 16..20    the mine    a 3x3 shaft under a timber headframe, nailed over with boards, ladder down the east wall
  x 22..37    the knoll   rock east of the mine; "down there" (the tunnel) is hollowed inside it, with the hollow
              beyond the fallen roof where the brother is (x 32..37, z -3..2)

Rooms open toward +Z on the lane (z 4..7); the camera corridor is z >= 4. The mine shaft is the one place the
camera looks down into: it is 4 deep with the brother's twelve lamps set in its north wall.

Five variants of the same geometry: town-day, town-night, town-cave (the tunnel), town-cave-open (the tunnel once
the wall has broken), town-sunrise.
A base set holds the END state of the street: boards on. Shots before the nailing lift them with a wave.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

# vanilla models the safe list does not name (plain single-box models; the stager knows them from the manifest)
EXTRA_BLOCKS = {
    "ladder_n": "ladder[facing=north]",          # on the mine shaft's south wall, climbed from the north side
    "ladder_e": "ladder[facing=east]",           # on the tunnel's west wall, up a chimney that stops under the hill
    "lantern_stand": "lantern[hanging=false]",   # a lantern standing on a counter
}

# the mine: a 3x3 mouth at x 17..19, z 0..2. Floor blocks at y=-5; the ladder runs up the south wall, where the
# kid stands at the rim (there is no room to film anyone on the east side: the knoll starts one metre further east)
PIT = {"x0": 17, "x1": 19, "z0": 0, "z1": 2, "floor": -5}
LADDER = [[18, y, 2] for y in range(-4, 1)]
# four boards nailed over the corners of the mouth, leaving a cross-shaped gap: the camera (it cannot go below
# ground) looks straight down through it and sees the lamps on all three walls
BOARDS = [[17, 0, 2], [19, 0, 2], [17, 0, 0], [19, 0, 0]]
# the brother's twelve lamps, four on each of three walls of the shaft (west, east, and the middle column of the north
# wall), listed in the order they go out: the side walls first, bottom up, then the north wall from the bottom, so the
# three that stay lit are the top of the north wall, the ones seen first from the south rim and from above
LAMPS = ([[16, y, 1] for y in (-4, -3, -2, -1)] + [[20, y, 1] for y in (-4, -3, -2, -1)]
         + [[18, y, -1] for y in (-4, -3, -2, -1)])

# the tunnel inside the knoll: x 23..30, y 0..2, z -4..2, and the hollow beyond the fallen roof
TUNNEL = {"x0": 23, "x1": 30, "z0": -4, "z1": 2}
T_LADDER = [[23, y, 1] for y in (0, 1, 2)]
DEAD_LAMPS = [[x, 2, -4] for x in (24, 26, 27, 29, 30)]     # his lamps, hanging under the roof against the back wall
MY_LANTERN = [24, 2, 0]                                   # a lit one over the ladder foot: the only light down there
RUBBLE = [[31, y, z] for y in (0, 1, 2) for z in (-3, -2, -1, 0)]   # the roof that came down: the whole end of the tunnel
HOLE = [[31, y, z] for y in (0, 1) for z in (-2, -1)]      # what the kid's last swing opens through it: two wide, two high
LAST_LAMP = [35, 1, -4]                                    # his last one, a niche in the far wall of the hollow beyond
HOLLOW = {"x0": 32, "x1": 37, "z0": -3, "z1": 2}           # the room beyond the fallen roof (6 x 6: room to film in)

BACK_Z, FRONT_Z = -4, 3            # back wall cells / front plane of the rooms


def _rock(st: Stage, x: int, y: int, z: int) -> None:
    """knoll stone: a settled mix so the rock never reads as one flat cube"""
    h = (x * 7 + y * 13 + z * 5) % 11
    st.set(x, y, z, "mossy_cobblestone" if h < 2 else "cobblestone" if h < 5 else "stone")


def _ground_and_lane(st: Stage) -> None:
    st.fill(-28, -1, -13, 37, -1, 22, "grass_block")
    st.fill(-24, -1, 4, 24, -1, 7, "stone_bricks")            # the lane
    st.fill(15, -1, -2, 21, -1, -2, "cobblestone")            # a cobble apron round the mine
    st.fill(15, -1, 3, 21, -1, 3, "cobblestone")
    st.fill(15, -1, -1, 15, -1, 2, "cobblestone")
    st.fill(21, -1, -1, 21, -1, 2, "cobblestone")
    st.add_trees([-25, -18, -10, -2, 9, 20], z=-9, h=5)
    for x, z in ((-21, 10), (-16, 12), (-9, 11), (-3, 13), (4, 11), (8, 12), (14, 13), (22, 11), (26, 12), (-24, 14), (11, 15)):
        st.set(x, 0, z, "poppy" if x % 3 else "dandelion")
    for x, z in ((-19, 14), (-12, 10), (-6, 12), (1, 14), (6, 10), (17, 14), (24, 15), (29, 12)):
        st.set(x, 0, z, "short_grass")


def _room_shell(st: Stage, x0: int, x1: int, wall: str, floor: str, awning: str = "dark_oak_planks") -> None:
    """floor, back wall, two side walls (5 high, ending on the front plane) and the awning over the front"""
    st.fill(x0, -1, BACK_Z, x1, -1, FRONT_Z, floor)
    st.fill(x0, 0, BACK_Z, x1, 4, BACK_Z, wall)
    for x in (x0, x1):
        st.fill(x, 0, BACK_Z, x, 4, FRONT_Z, wall)
    st.fill(x0, 4, FRONT_Z, x1, 4, FRONT_Z + 1, awning)


def _kitchen(st: Stage) -> None:
    _room_shell(st, -20, -12, "bricks", "spruce_planks")
    st.fill(-19, 1, BACK_Z, -13, 4, BACK_Z, "white_concrete")             # plaster over a brick footing
    for x in (-19, -13):                                                   # oak posts framing it
        st.fill(x, 1, BACK_Z, x, 4, BACK_Z, "oak_log")
    st.fill(-17, 2, BACK_Z, -16, 3, BACK_Z, "glass")                      # the window
    st.fill(-19, 0, -1, -14, 0, -1, "oak_planks")                          # the work counter, a stride behind the table
    for x in (-19, -18, -17):
        st.set(x, 0, -3, "barrel")                                         # pantry
    st.set(-14, 0, -3, "furnace")                                          # the stove
    st.fill(-15, 0, -3, -13, 0, -3, "bricks")
    st.set(-14, 1, -3, "bricks")
    st.fill(-17, 0, 2, -14, 0, 2, "oak_slab_bot")                         # the table, half height: the family eats facing the lane


def _cellar(st: Stage) -> None:
    _room_shell(st, -12, -7, "stone_bricks", "cobblestone")
    st.fill(-11, 3, -3, -8, 3, FRONT_Z, "deepslate_bricks")               # a low stone ceiling
    for x, z in ((-11, -3), (-11, -2), (-10, -3)):
        st.set(x, 0, z, "barrel")
    st.set(-8, 0, -3, "hay_block")
    st.fill(-10, 0, 0, -10, 0, 1, "hay_block")                             # the straw bed
    st.set(-9, 2, -1, "lantern")                                           # hanging from the ceiling


def _kid_room(st: Stage) -> None:
    _room_shell(st, -7, -1, "bricks", "oak_planks")
    st.fill(-7, 0, FRONT_Z, -1, 3, FRONT_Z, "bricks")                      # a closed front, four high
    st.set(-4, 0, FRONT_Z, "oak_door_lower")                               # the door
    st.set(-4, 1, FRONT_Z, "oak_door_upper")
    st.set(-6, 1, FRONT_Z, "glass")                                        # a small window
    st.set(-6, 2, FRONT_Z, "glass")
    for x in (-6, -3, -2):
        st.set(x, 0, -3, "bookshelf")
    st.set(-2, 0, 0, "barrel")                                             # where he keeps his things
    st.set(-6, 0, -1, "white_concrete")                                    # his bed against the west wall
    st.set(-6, 0, 0, "cyan_terracotta")
    st.set(-6, 0, 1, "cyan_terracotta")


def _bakery(st: Stage) -> None:
    _room_shell(st, -1, 6, "bricks", "birch_planks")
    st.fill(0, 0, FRONT_Z, 5, 0, FRONT_Z, "spruce_planks")                 # the stall's counter, one block high
    for x, y in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1)):                  # the brick oven
        st.set(x, y, -3, "bricks")
    st.set(1, 0, -3, "furnace")
    st.set(4, 0, -3, "barrel")
    st.set(5, 0, -3, "barrel")
    st.fill(0, 3, FRONT_Z, 5, 3, FRONT_Z + 1, "oak_slab_bot")              # a low slab awning over the counter


def _plaza(st: Stage) -> None:
    st.add_lamp(10, 4)
    st.set(7, 0, 3, "barrel")
    st.set(7, 0, 2, "barrel")
    st.set(13, 0, 3, "hay_block")
    st.set(14, 0, 3, "hay_block")
    st.set(13, 1, 3, "hay_block")


def _mine(st: Stage, extra: dict[str, list[list[int]]], boards: bool) -> None:
    """the shaft, its timber headframe, the nailed lid and the ladder"""
    x0, x1, z0, z1, floor = PIT["x0"], PIT["x1"], PIT["z0"], PIT["z1"], PIT["floor"]
    rows = {-1: "cobblestone", -2: "dark_oak_log", -3: "mossy_cobblestone", -4: "oak_log", floor: "mossy_cobblestone"}
    for y, block in rows.items():                     # a solid course of stone, timbering every other row ...
        st.fill(x0 - 1, y, z0 - 1, x1 + 1, y, z1 + 1, block)
        if y > floor:                                 # ... with the shaft cut out of everything above the floor
            st.fill(x0, y, z0, x1, y, z1, "air")
    for lx, ly, lz in LAMPS:                          # his lamps, set into the walls
        st.set(lx, ly, lz, "lamp_on")
    st.fill(x0, -4, z0 - 2, x1, -2, z0 - 2, "dirt")   # the earth behind the niches
    st.fill(x0 - 2, -4, 1, x0 - 2, -2, 1, "cobblestone")
    st.fill(x1 + 2, -4, 1, x1 + 2, -2, 1, "cobblestone")
    for x in (x0 - 1, x1 + 1):                        # four headframe posts on the corners of the lip
        for z in (z0 - 1, z1 + 1):
            st.fill(x, 0, z, x, 3, z, "oak_log")
    for z in (z0 - 1, z1 + 1):                        # the crown: a square of beams with a cross over the middle
        st.fill(x0 - 1, 4, z, x1 + 1, 4, z, "oak_log")
    for x in (x0 - 1, x1 + 1):                        # ... and its two side beams, so the sky is open over the mouth
        st.fill(x, 4, z0 - 1, x, 4, z1 + 1, "oak_log")
    st.set(x0, 3, z1 + 1, "lantern")                  # two lanterns under the south beam
    st.set(x1, 3, z1 + 1, "lantern")
    if boards:
            for bx, by, bz in BOARDS:
                st.set(bx, by, bz, "oak_slab_bot")
    extra["ladder_n"] = [list(c) for c in LADDER]


def _knoll(st: Stage, extra: dict[str, list[list[int]]], hole: bool = False) -> None:
    """rock east of the mine, with the tunnel and the hollow beyond the fallen roof inside it"""
    for x in range(22, HOLLOW["x1"] + 1):
        for z in range(-6, 4):
            for y in range(0, 3 if z == 3 else 5 if z == -6 else 6):
                _rock(st, x, y, z)
    x0, x1, z0, z1 = TUNNEL["x0"], TUNNEL["x1"], TUNNEL["z0"], TUNNEL["z1"]
    st.fill(x0, 0, z0, x1, 2, z1, "air")              # the tunnel
    h = HOLLOW
    st.fill(h["x0"], 0, h["z0"], h["x1"], 2, h["z1"], "air")   # the hollow beyond it, where the brother is
    st.fill(23, 3, 1, 23, 4, 1, "air")                # the chimney the ladder goes up into (closed above: no back door)
    st.fill(23, -1, -4, h["x1"], -1, h["z1"], "cobblestone")   # trodden floor
    for x in range(x0, x1 + 1):                       # a sooty back wall, timbered every third bay
        st.fill(x, 0, -5, x, 2, -5, "deepslate_bricks" if x % 3 == 1 else "stone")
    for x in (25, 28):
        st.fill(x, 0, -5, x, 2, -5, "dark_oak_log")
        st.fill(x, 0, -4, x, 2, -4, "dark_oak_log")
    for lx, ly, lz in DEAD_LAMPS:
        st.set(lx, ly, lz, "lamp_off")
    st.set(*MY_LANTERN, "lantern")
    for rx, ry, rz in RUBBLE:                         # the roof that came down
        _rock(st, rx, ry, rz)
    if hole:                                          # ... broken through in the second cave set
        for hx, hy, hz in HOLE:
            st.set(hx, hy, hz, "air")
    st.set(*LAST_LAMP, "lamp_on")
    extra["ladder_e"] = [list(c) for c in T_LADDER]


def _voxel(st: Stage, name: str, extra: dict[str, list[list[int]]]) -> dict:
    v = st.build_voxel(f"town-{name}")
    for key, cells in extra.items():
        v["palette"][key] = EXTRA_BLOCKS[key]
        v["ops"].extend({"op": "block", "at": list(c), "block": key} for c in cells)
    return v


def build(sky: str, boards: bool, hole: bool = False, **look) -> dict:
    extra: dict[str, list[list[int]]] = {"lantern_stand": [[-19, 1, -1]]}
    st = Stage(sky=sky, **look)
    _ground_and_lane(st)
    _kitchen(st)
    _cellar(st)
    _kid_room(st)
    _bakery(st)
    _plaza(st)
    _mine(st, extra, boards)
    _knoll(st, extra, hole)
    return _voxel(st, sky if sky != "sunset" else "sunrise", extra)


def main() -> None:
    sets_dir = Path(__file__).resolve().parents[1] / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    for old in sets_dir.glob("scene-*.json"):
        old.unlink()

    Stage.write_variant(sets_dir, "town-day", build("day", boards=True), backdrop_seed=41)
    Stage.write_variant(sets_dir, "town-night", build("night", boards=True, fog_near=30, fog_far=110), backdrop_seed=41)
    Stage.write_variant(sets_dir, "town-cave", build("cave", boards=False, fog_near=9, fog_far=44), backdrop_seed=41)
    # the same tunnel with the hole already open: from the break on, the lenses look through it (the camera planner
    # works from the set as built, so the wall must really be open in the set a shot plays on)
    Stage.write_variant(sets_dir, "town-cave-open", build("cave", boards=False, hole=True, fog_near=9, fog_far=44), backdrop_seed=41)
    Stage.write_variant(sets_dir, "town-sunrise", build("sunset", boards=False, fog_near=34, fog_far=130,
                                                        sky_color="#ffb98c", fog_color="#ffddbd"), backdrop_seed=41)

    shot_sets = {}
    for i in range(1, 58):
        if i <= 15 or i == 17 or i >= 55:
            shot_sets[f"{i:02d}"] = "town-day"
        elif i <= 41:
            shot_sets[f"{i:02d}"] = "town-cave" if i >= 34 else "town-night"
        elif i <= 47:
            shot_sets[f"{i:02d}"] = "town-cave-open"
        elif 48 <= i <= 54:
            shot_sets[f"{i:02d}"] = "town-sunrise"
        else:
            shot_sets[f"{i:02d}"] = "town-night"
    Stage.write_anchors(sets_dir, "town-day", [f"{i:02d}" for i in range(1, 58)], {}, shot_sets=shot_sets)

    spots = {
        "boards": BOARDS,
        "lamps": LAMPS,
        "pit": {**PIT, "center": [18.5, -1.5, 1.0], "ladder": LADDER,
                "rim_s": [18.5, 0.0, 3.5], "rim_w": [16.5, 0.0, 1.0], "rim_e": [20.5, 0.0, 1.0], "rim_n": [18.5, 0.0, -1.5],
                "ladder_top": [18.5, 0.0, 2.5]},
        "hollow": HOLLOW, "hole": HOLE,
        "tunnel": {**TUNNEL, "rubble": RUBBLE, "dead_lamps": DEAD_LAMPS, "my_lantern": MY_LANTERN,
                   "last_lamp": LAST_LAMP, "ladder": T_LADDER, "ladder_foot": [23.5, 0.0, 1.5]},
        "kid_door": [-4, 0, FRONT_Z],
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print("built 5 variants of the street + spots.json")


if __name__ == "__main__":
    main()
