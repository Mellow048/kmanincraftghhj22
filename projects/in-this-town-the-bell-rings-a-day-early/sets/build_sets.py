#!/usr/bin/env python3
"""Sets for `in-this-town-the-bell-rings-a-day-early`.

Five looks, one town. The square is the anchor and it is built TWICE, once with the old
stone bell tower and once with the new brass one, so the clockwork storm takes the old
bell away in front of the camera instead of behind a cut. Every look is staged with the
street (+Z) kept open for the lens: buildings sit at z <= 3, the cobble road lives at
z = 4..7, and the camera corridor is z >= 8.

Read with the story: `narration.md`. Shot cards: `anim/build_autokey.py`.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _cobble_road(st: Stage, z0: int, z1: int, x0: int, x1: int) -> None:
    """A worn cobble road, brightest in the middle lanes, with dirt_path shoulders."""
    for z in range(z0, z1 + 1):
        for x in range(x0, x1 + 1):
            edge = z in (z0, z1) or x in (x0, x1)
            st.set(x, -1, z, "gravel" if edge and (x + z) % 5 == 0 else "cobblestone")


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    spots: dict[str, list[float]] = {}

    # ---------------------------------------------------------------- square-old
    # The square on an ordinary morning. Stone tower on the north side, the keeper's
    # workshop step beside it, the mayor's hall east, market stalls west.
    st = Stage(sky="day", fog_near=30, fog_far=110)
    st.set_ground(x0=-24, x1=24, z0=-12, z1=18, path_z=(4, 7), path_block="cobblestone")
    _cobble_road(st, 2, 10, -14, 14)

    tower = st.add_clock_tower(x0=-3, z0=-4, h=11)
    spots["bell"] = tower["bell_at"]
    spots["clock"] = tower["clock_at"]
    spots["tower_door"] = [tower["clock_at"][0] - 0.5, 0.0, float(tower["clock_at"][2])]

    # keeper's workshop: small, timber, one open door facing the square
    shop = st.add_house(-10, z0=-3, w=5, d=4, wall="oak_planks", roof="spruce_planks", door=True)
    spots["shop_door"] = shop["front"]

    # mayor's hall: taller, brick, red carpet step
    hall = st.add_house(6, z0=-4, w=7, d=5, wall="bricks", roof="deepslate_bricks", door=True)
    st.fill(8, -1, 1, 10, -1, 2, "white_concrete")  # the mayor's doorstep: his own little stage
    spots["hall_step"] = [9.0, 0.0, 1.6]
    spots["hall_door"] = hall["front"]

    # market lane west: two stalls under a canopy beam, and the bread table
    st.fill(-20, 0, 0, -16, 2, 0, "oak_planks")
    st.fill(-20, 3, 0, -16, 3, 1, "white_concrete")
    st.fill(-15, 0, 0, -13, 2, 0, "oak_planks")
    st.fill(-15, 3, 0, -13, 3, 1, "white_concrete")
    st.set(-19, 0, 1, "barrel")
    st.set(-18, 0, 1, "barrel")
    st.set(-14, 0, 1, "hay_block")
    spots["stall"] = [-17.0, 0.0, 2.2]
    spots["bread_table"] = [-14.0, 0.0, 1.9]

    # the tower's brass clock face is not a block: WallClockSpec draws it on this wall
    spots["tower_face"] = [tower["clock_at"][0], 8.5, tower["clock_at"][2]]

    st.add_trees([-23, -22, 21, 22], z=-10, h=5)
    st.add_lamp(-8, 6, lit=True)
    st.add_lamp(5, 6, lit=True)
    st.add_lamp(13, 6, lit=True)
    st.add_lamp(-20, 6, lit=True)
    # an alley between the keeper's shop and the tower, so the camera can stand north
    # of the front row and still look south down the square
    st.fill(0, -1, -1, 1, -1, 3, "cobblestone")
    st.fill(0, 0, -1, 1, 3, 3, "air")
    spots["alley"] = [0.5, 0.0, 1.2]
    Stage.write_variant(sets_dir, "square-old", st.build_voxel("square-old"), backdrop_seed=71)

    # ---------------------------------------------------------------- square-new
    # Same square, the tower rebuilt in brass: quartz and copper ribs, glass clock face.
    st = Stage(sky="day", fog_near=30, fog_far=110)
    st.set_ground(x0=-24, x1=24, z0=-12, z1=18, path_z=(4, 7), path_block="cobblestone")
    _cobble_road(st, 2, 10, -14, 14)
    st.fill(-3, 0, -4, 1, 13, -1, "quartz_block")
    st.fill(-4, 13, -5, 2, 13, 0, "quartz_block")
    for y in range(0, 13):                     # copper ribs up the corners
        for x in (-4, 2):
            for z in (-5, 0):
                st.set(x, y, z, "gold_block")
    st.fill(-2, 9, -3, 0, 12, -2, "air")          # open belfry: the brass bell hangs in air
    st.fill(-4, 10, -1, 2, 12, -1, "glass")
    st.fill(-4, 10, -1, 2, 10, -1, "gold_block")
    st.fill(-4, 12, -1, 2, 12, -1, "gold_block")
    st.set(-1, 13, -1, "lantern")
    st.set(0, 13, -1, "lantern")
    spots["tower_new"] = [0.0, 8.6, 0.4]
    spots["new_clock_face"] = [0.0, 11.0, 0.6]
    spots["new_clock_base"] = [0.0, 0.0, 2.4]
    spots["bell_new"] = [-1.0, 9.2, -2.5]        # the brass bell in the reborn belfry

    shop = st.add_house(-10, z0=-3, w=5, d=4, wall="oak_planks", roof="spruce_planks", door=True)
    hall = st.add_house(6, z0=-4, w=7, d=5, wall="bricks", roof="deepslate_bricks", door=True)
    st.fill(8, -1, 1, 10, -1, 2, "white_concrete")
    spots["hall_step"] = [9.0, 0.0, 1.6]
    st.add_trees([-23, -22, 21, 22], z=-10, h=5)
    st.add_lamp(-8, 6, lit=True)
    st.add_lamp(5, 6, lit=True)
    st.add_lamp(13, 6, lit=True)
    Stage.write_variant(sets_dir, "square-new", st.build_voxel("square-new"), backdrop_seed=72)

    # ---------------------------------------------------------------- lane-snow
    # The lane where they plant two of everything. Narrow, curved by cottages at
    # staggered z, and the storm is meant to arrive here late (it needs open sky).
    st = Stage(sky="sunset", fog_near=24, fog_far=96, sky_color="#e8b47a", fog_color="#d9a878")
    st.set_ground(x0=-26, x1=26, z0=-12, z1=16, path_z=(3, 7), path_block="dirt_path")
    st.fill(-26, -1, 3, 26, -1, 7, "dirt_path")   # the lane itself, walked flat
    st.fill(-26, -1, 8, 26, -1, 12, "grass_block")

    # the square's tower still stands at the east end of the lane: its bells are the
    # ones the lane's doors answer to
    lane_tower = st.add_clock_tower(x0=8, z0=-4, h=11)
    st.fill(9, 9, -3, 12, 12, -2, "air")
    spots["lane_bell"] = lane_tower["bell_at"]
    spots["lane_bell_down"] = [10.0, 0.4, 1.6]
    spots["lane_tower_face"] = lane_tower["clock_at"]

    a1 = st.add_house(-19, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door=True)
    a2 = st.add_house(-9, z0=-4, w=6, d=5, wall="cobblestone", roof="oak_planks", door=True)
    a3 = st.add_house(1, z0=-3, w=6, d=5, wall="oak_planks", roof="spruce_planks", door=True)
    a4 = st.add_house(11, z0=-3, w=6, d=5, wall="cobblestone", roof="oak_planks", door=True)
    # the nine doors of East Lane: the fourth one belongs to my sister
    spots["doors"] = [[-16, 0, 2], [-6, 0, 2], [4, 0, 2], [14, 0, 2]]
    spots["her_door"] = [-6, 0, 2]
    spots["lane_a"] = [-16.0, 0.0, 8.6]
    spots["lane_b"] = [-1.0, 0.0, 8.6]
    spots["grandpa_row"] = [-1.0, 0.0, 6.2]
    spots["grandpa_door"] = a3["front"]
    spots["neighbour_door"] = a4["front"]
    spots["shed"] = [17.5, 0.0, 4.0]
    st.add_lamp(-13, 6, lit=False, use_lamp=True)
    st.add_lamp(5, 6, lit=False, use_lamp=True)
    st.add_trees([-25, 24], z=-11, h=4)
    Stage.write_variant(sets_dir, "lane-snow", st.build_voxel("lane-snow"), backdrop_seed=73)

    # ---------------------------------------------------------------- square-cold
    # Night, and the embers are dead. Same geometry as square-old so the storm reads as
    # a change in the square, not a change of set.
    st = Stage(sky="night", fog_near=18, fog_far=78, sky_color="#0e1626", fog_color="#152034")
    st.set_ground(x0=-24, x1=24, z0=-12, z1=18, path_z=(4, 7), path_block="cobblestone")
    _cobble_road(st, 2, 10, -14, 14)
    tower = st.add_clock_tower(x0=-3, z0=-4, h=11)
    spots["bell_night"] = tower["bell_at"]
    spots["clock_night"] = tower["clock_at"]
    spots["shop_night"] = [-7.5, 0.0, 1.6]
    spots["stone_night"] = [1.0, 0.0, 4.2]
    shop = st.add_house(-10, z0=-3, w=5, d=4, wall="oak_planks", roof="spruce_planks", door=True)
    hall = st.add_house(6, z0=-4, w=7, d=5, wall="bricks", roof="deepslate_bricks", door=True)
    st.fill(8, -1, 1, 10, -1, 2, "white_concrete")
    spots["hall_step"] = [9.0, 0.0, 1.6]
    st.add_trees([-23, -22, 21, 22], z=-10, h=5)
    st.add_lamp(-8, 6, lit=False, use_lamp=True)
    st.add_lamp(5, 6, lit=False, use_lamp=True)
    st.add_lamp(13, 6, lit=False, use_lamp=True)
    st.fill(0, -1, -1, 1, -1, 3, "cobblestone")
    st.fill(0, 0, -1, 1, 3, 3, "air")
    Stage.write_variant(sets_dir, "square-cold", st.build_voxel("square-cold"), backdrop_seed=74)

    # ---------------------------------------------------------------- square-brass
    # Sunrise. The new bell is up, the festival banners run down the lane, the whole
    # town has come out in its warm clothes.
    st = Stage(sky="sunset", fog_near=28, fog_far=104, sky_color="#ffcf94", fog_color="#f3b887")
    st.set_ground(x0=-24, x1=24, z0=-12, z1=18, path_z=(4, 7), path_block="cobblestone")
    _cobble_road(st, 2, 10, -14, 14)
    st.fill(-7, 0, -4, -3, 13, -1, "quartz_block")
    st.fill(-8, 13, -5, -2, 13, 0, "quartz_block")
    for y in range(0, 13):
        for x in (-8, -2):
            for z in (-5, 0):
                st.set(x, y, z, "gold_block")
    st.fill(-6, 9, -3, -4, 12, -2, "air")          # open belfry: the brass bell hangs in air
    st.fill(-8, 10, -1, -2, 12, -1, "glass")
    st.fill(-8, 10, -1, -2, 10, -1, "gold_block")
    st.fill(-8, 12, -1, -2, 12, -1, "gold_block")
    st.set(-5, 13, -1, "lantern")
    st.set(-4, 13, -1, "lantern")
    spots["bell_brass"] = [-5.0, 11.6, -1.6]
    spots["brass_face"] = [-5.0, 11.0, -0.9]
    spots["stone_bell"] = [2.0, 0.9, 4.0]           # the old bell, where the frost left it
    spots["cart"] = [-2.0, 0.0, 6.4]

    # festival: banner poles with dyed wool flags, both sides of the cobble road
    for i, x in enumerate(range(-12, 13, 4)):
        col = "white_concrete" if i % 2 == 0 else "magma_block"
        st.fill(x, 0, 8, x, 4, 8, "oak_log")
        st.set(x, 4, 8, "lantern")
        st.set(x + 1, 4, 8, col)
    shop = st.add_house(-10, z0=-3, w=5, d=4, wall="oak_planks", roof="spruce_planks", door=True)
    hall = st.add_house(6, z0=-4, w=7, d=5, wall="bricks", roof="deepslate_bricks", door=True)
    st.fill(8, -1, 1, 10, -1, 2, "white_concrete")
    spots["hall_step"] = [9.0, 0.0, 1.6]
    st.add_trees([-23, -22, 21, 22], z=-10, h=5)
    st.fill(-14, 0, 1, -14, 1, 1, "dark_oak_log")   # the fence post the bell is dug free with
    st.fill(-2, 0, 6, -2, 3, 6, "oak_log")           # the mast the stone bell is hung on again
    st.set(-2, 4, 6, "lantern")
    spots["mast"] = [-2.0, 3.2, 6.0]
    spots["ring_at"] = [-1.0, 2.0, 6.0]
    spots["post"] = [-14.0, 0.9, 1.6]
    Stage.write_variant(sets_dir, "square-brass", st.build_voxel("square-brass"), backdrop_seed=75)

    # ---------------------------------------------------------------- meta
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    # Six blocks of no more than 3 shots per location, and never a return to a camera
    # spot we have already left (the gate calls that SCENE_REUSE).
    all_shots = [f"{i:02d}" for i in range(1, 45)]
    PLAN = [
        ("01", "square-old", 0),    # the rule, the old bell, the boy
        ("04", "square-new", 0),    # the mayor's new bell
        ("07", "square-old", 1),    # the keeper's step
        ("10", "lane-snow", 0),     # the storm, nine doors, her door
        ("13", "square-old", 0),    # noon, on time, nobody ready
        ("16", "square-new", 1),    # the mayor's hall
        ("19", "square-old", 1),    # the rope; the plan
        ("22", "lane-snow", 1),     # her door, the promise
        ("25", "square-cold", 0),   # the frost, digging it out
        ("28", "lane-snow", 2),     # dragging it home
        ("31", "square-cold", 1),   # the ring
        ("34", "lane-snow", 3),     # out of her door
        ("37", "square-cold", 2),   # the town counts
        ("40", "square-brass", 0),  # the key, the festival
        ("42", "square-cold", 3),   # Friday, the close
        ("44", "square-new", 2),    # the button
    ]
    bounds = [int(s) for s, _, _ in PLAN] + [45]
    shot_sets = {}
    for i, (sid, setname, _) in enumerate(PLAN):
        for n in range(int(sid), bounds[i + 1]):
            shot_sets[f"{n:02d}"] = setname
    Stage.write_anchors(
        sets_dir,
        "square-old",
        all_shots,
        {"hero": [0.0, 0.0, 8.6], "herald": [-6.0, 0.0, 8.2], "keeper": [0.0, 0.0, 9.4]},
        shot_sets=shot_sets,
    )
    print(f"wrote {len(spots)} spots, {len(all_shots)} shots across 5 sets")


if __name__ == "__main__":
    build_sets(Path(__file__).resolve().parents[1])
