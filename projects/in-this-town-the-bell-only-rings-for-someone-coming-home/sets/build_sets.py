#!/usr/bin/env python3
"""Handcrafted voxel sets for `in-this-town-the-bell-only-rings-for-someone-coming-home`.

Seven sets sharing one town layout so weather/time changes are continuous:
  square-day / square-storm / square-feast / square-dawn -- same square, belfry, bakery exterior,
      houses, well and gate wall under four skies.
  gate-storm -- identical town geometry, framed around the gate/outside lane.
  bakery-day / bakery-storm -- cutaway bakery interior with brick oven, oak table, bread shelf
      and right-hand doorway.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_belfry(st: Stage) -> None:
    """Open timber belfry: x=-4..-1, z=-7..-4, bell cell [-2,6,-4] left empty."""
    # Corner posts (stone plinth + oak shaft) leave the centre open for hero/rope.
    for px in (-4, -1):
        for pz in (-7, -4):
            st.fill(px, 0, pz, px, 1, pz, "stone_bricks")
            st.fill(px, 2, pz, px, 6, pz, "oak_log")
    # Diagonal-look braces at mid height, kept at the edges only.
    st.fill(-3, 2, -7, -2, 2, -7, "oak_planks")
    st.fill(-4, 2, -6, -4, 2, -5, "oak_planks")
    # Open belfry ceiling beams at y=7 (bell hangs from this), roof y=8 with overhang, cap y=9.
    st.fill(-4, 7, -7, -1, 7, -4, "spruce_planks")
    st.fill(-4, 7, -7, -4, 7, -4, "dark_oak_log")
    st.fill(-1, 7, -7, -1, 7, -4, "dark_oak_log")
    st.fill(-5, 8, -8, 0, 8, -3, "spruce_planks")
    st.fill(-4, 9, -7, -1, 9, -4, "deepslate_bricks")
    # A short finial makes the tower unmistakable in wide shots.
    st.set(-3, 10, -6, "spruce_planks")
    st.set(-2, 10, -6, "spruce_planks")
    st.set(-3, 11, -6, "spruce_planks")
    # Corner lantern on the front-right post (kept high so it never collides with cameras).
    st.set(-1, 5, -3, "lantern_hang")


def _add_well(st: Stage) -> None:
    """3x3 stone well at x=-9..-7, z=-1..1 with centre water."""
    st.fill(-9, 0, -1, -7, 0, 1, "stone_bricks")
    st.set(-8, 0, 0, "water")
    # Two short oak posts and a crossbar.
    for px, pz in ((-9, -1), (-7, 1)):
        st.fill(px, 1, pz, px, 2, pz, "oak_log")
    st.fill(-9, 3, -1, -7, 3, -1, "oak_planks")


def _add_gate(st: Stage) -> None:
    """Crenellated town wall z=-5..-4, x=6..16; opening cells x=7..10 y=0..3 empty."""
    # Left pillar (x=6) and inner pillar (x=11) with caps.
    st.fill(6, 0, -5, 6, 6, -4, "stone_bricks")
    st.fill(11, 0, -5, 11, 6, -4, "deepslate_bricks")
    # Lintel + top walk over the four-cell opening.
    st.fill(7, 4, -5, 10, 4, -4, "stone_bricks")
    st.fill(7, 5, -5, 10, 5, -4, "deepslate_bricks")
    for cx in (7, 9):
        st.fill(cx, 6, -5, cx, 6, -4, "stone_bricks")
    # Right wing wall.
    st.fill(12, 0, -5, 16, 5, -4, "stone_bricks")
    for cx in (12, 14, 16):
        st.fill(cx, 6, -5, cx, 6, -4, "deepslate_bricks")
    # Coarse path continuing out through the gate into the storm lane.
    st.fill(6, -1, -11, 11, -1, -6, "gravel")
    st.fill(7, -1, -11, 10, -1, -6, "coarse_dirt")


def _add_town(st: Stage) -> None:
    """Shared exterior town geometry (identical across all time/weather variants)."""
    st.set_ground(x0=-20, x1=22, z0=-12, z1=18, top="grass_block",
                  path_z=(4, 7), path_block="stone_bricks")
    # Small cobbled apron around the well / tower approach.
    st.fill(-10, -1, 1, -5, -1, 3, "mossy_cobblestone")
    st.fill(-4, -1, -3, 0, -1, 3, "cobblestone")

    _add_belfry(st)
    _add_gate(st)
    _add_well(st)

    # Bakery exterior: x=1..6, z=-4..0, door [4,0,0], window [5,1,0].
    bakery = st.add_house(1, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks")
    st.set(1, 1, 0, "glass")
    st.fill(4, 3, 1, 5, 3, 1, "spruce_stairs_s")
    st.set(5, 6, -3, "bricks")
    st.set(5, 7, -3, "bricks")
    # Potted flowers by the bakery and gate.
    st.set(2, 0, 1, "potted_poppy")
    st.set(16, 0, 2, "potted_poppy")

    # Left house: x=-14..-9, z=-7..-3, door [-11,0,-3].
    st.add_house(-14, z0=-7, w=6, d=5, wall="bricks", roof="spruce_planks")
    # Right house: x=17..22, z=-3..1, door [20,0,1].
    st.add_house(17, z0=-3, w=6, d=5, wall="bricks", roof="spruce_planks")
    st.set(17, 1, 2, "potted_poppy")

    # Town lamps; keep the gate corridor x=7..10 and central square lanes clear.
    st.add_lamp(-6, 2, lit=True)
    st.add_lamp(14, 2, lit=True)
    st.add_lamp(12, -2, lit=True)

    # Trees stay at z <= -6, behind buildings and clear of the outside storm lane x=6..11.
    st.add_trees([-19, -10, 3, 18], z=-10, h=5)
    st.add_trees([-15, 14, 20], z=-11, h=6)

    # Spots shared by every exterior variant.
    return {
        "center": [1.0, 0.0, 4.8],
        "left": [-1.8, 0.0, 4.8],
        "right": [3.6, 0.0, 4.8],
        "far_left": [-14.0, 0.0, 4.2],
        "far_right": [12.5, 0.0, 4.6],
        "plaza": [1.0, 0.0, 4.8],
        "hero_tug": [-2.2, 0.0, -2.5],
        "hero_tug_b": [-2.05, 0.0, -2.35],
        "rope_bottom": [-1.5, 1.3, -3.35],
        "bell_body": [-1.5, 6.55, -3.5],
        "bell_cell": [-2.0, 6.0, -4.0],
        "under_bell": [-2.0, 0.0, -2.55],
        "under_bell_b": [-1.55, 0.0, -2.75],
        "door_at": list(bakery["door_at"]),
        "door_front": list(bakery["front"]),
        "bakery_front": [4.5, 0.0, 1.6],
        "bakery_side": [6.7, 0.0, 1.4],
        "window": [5.2, 1.35, 0.75],
        "shutter_hinge": [5.85, 1.0, 0.6],
        "well": [-8.0, 0.0, 0.0],
        "well_front": [-8.0, 0.0, 2.5],
        "left_front": [-10.5, 0.0, -1.4],
        "left_door": [-11.0, 0.0, -3.0],
        "right_front": [20.5, 0.0, 2.6],
        "right_door": [20.0, 0.0, 1.0],
        "lamp_west": [-6.0, 0.0, 2.0],
        "lamp_east": [14.0, 0.0, 2.0],
        "gate_inside": [8.25, 0.0, -3.55],
        "gate_hero": [8.1, 0.0, -3.55],
        "gate_traveler_out": [8.5, 0.0, -5.45],
        "gate_traveler_in": [8.5, 0.0, -4.85],
        "gate_center": [8.5, 0.0, -4.15],
        "gate_front": [8.5, 0.0, -2.8],
        "gate_cam": [10.55, 0.0, -3.0],
        "outside_lane": [8.5, 0.0, -7.0],
        "outside_left": [6.9, 0.0, -6.2],
        "outside_right": [10.1, 0.0, -6.2],
        "feast_center": [0.0, 0.0, 3.3],
        "feast_left": [-1.4, 0.0, 3.4],
        "feast_right": [1.5, 0.0, 3.4],
        "feast_back": [0.2, 0.0, 4.9],
        "feast_side_w": [-4.2, 0.0, 3.9],
        "feast_side_e": [4.2, 0.0, 3.9],
    }


def _build_exterior(sets_dir: Path, set_id: str, vd: dict | None, sky: str,
                    sky_color: str, fog_color: str, fog_near: int, fog_far: int,
                    seed: int, spots_cache: dict | None = None) -> dict:
    st = Stage(sky=sky, sky_color=sky_color, fog_color=fog_color,
               fog_near=fog_near, fog_far=fog_far)
    spots = _add_town(st)
    if spots_cache is not None:
        spots_cache.update(spots)
    vd = st.build_voxel(set_id)
    Stage.write_variant(sets_dir, set_id, vd, backdrop_seed=seed)
    return spots


def _build_bakery(sets_dir: Path, set_id: str, sky: str, sky_color: str, fog_color: str,
                  seed: int) -> dict:
    """Cutaway bakery interior: x=-6..5, z=-5..3; open +Z camera side."""
    st = Stage(sky=sky, sky_color=sky_color, fog_color=fog_color, fog_near=14, fog_far=46)
    st.add_interior_subfloor(-6, -5, 5, 3, subfloor="cobblestone", collar_block="stone", collar=4)
    st.fill(-6, -1, -5, 5, -1, 3, "oak_planks")
    # Warm checker accent in front of the oven.
    st.fill(-3, -1, -2, -2, -1, 0, "dark_oak_planks")

    # Walls: back z=-5, left x=-6, right x=5 with doorway x=5,z=-2..-1,y=0..2.
    st.fill(-6, 0, -5, 5, 4, -5, "spruce_planks")
    st.fill(-6, 0, -5, -6, 4, 2, "spruce_planks")
    st.fill(5, 0, -5, 5, 4, 2, "spruce_planks")
    st.fill(-6, 5, -5, 5, 5, 2, "spruce_planks")
    for px, pz in ((-6, -5), (5, -5), (-6, 2), (5, 2)):
        st.fill(px, 0, pz, px, 5, pz, "oak_log")
    # Right doorway opening (3 high, 2 deep) with a stone threshold.
    st.fill(5, 0, -2, 5, 2, -1, "air")
    st.set(5, -1, -2, "stone_bricks")
    st.set(5, -1, -1, "stone_bricks")
    # Back-wall window with storm sky visible through it.
    st.fill(-2, 1, -5, 0, 2, -5, "glass")
    st.set(-2, 3, -5, "oak_planks")
    st.set(-1, 3, -5, "oak_planks")
    st.set(0, 3, -5, "oak_planks")
    st.set(1, 1, 2, "air")

    # Brick oven: x=-6..-4, z=-3..-1, y=0..2; mouth at x=-4, y=0..1, z=-2 facing east (+X).
    st.fill(-6, 0, -3, -4, 2, -1, "bricks")
    st.fill(-4, 0, -2, -4, 1, -2, "air")
    st.fill(-5, 0, -2, -5, 1, -2, "air")
    st.set(-5, 0, -2, "campfire")
    st.set(-5, 3, -2, "lantern")
    st.set(-4, 3, -2, "bricks")
    st.set(-6, 3, -3, "bricks")

    # Oak bake table x=2..4, z=-3, top y=1 (centre [3.5,1.0,-2.5]).
    st.fill(2, 0, -3, 4, 0, -3, "oak_planks")
    st.set(2, 0, -3, "oak_log")
    st.set(4, 0, -3, "oak_log")
    # Flour sacks and barrels against the back wall, north of the table.
    st.set(0, 0, -4, "barrel")
    st.set(1, 0, -4, "barrel")
    st.set(-1, 0, -4, "white_wool")
    st.set(0, 0, -2, "white_wool")

    # Hanging lanterns under the ceiling.
    st.set(-2, 4, 0, "lantern_hang")
    st.set(2, 4, 0, "lantern_hang")
    st.set(4, 4, 1, "lantern_hang")

    vd = st.build_voxel(set_id)
    Stage.write_variant(sets_dir, set_id, vd, backdrop_seed=seed)
    return {
        "center": [0.2, 0.0, 0.2],
        "oven_mouth": [-3.32, 0.9, -1.5],
        "hero_oven": [-2.2, 0.0, -1.2],
        "oven_front": [-2.0, 0.0, -0.9],
        "table": [3.5, 1.0, -2.5],
        "table_front": [3.5, 0.0, -1.15],
        "hero_table": [3.5, 0.0, -1.15],
        "door_in": [4.35, 0.0, -1.5],
        "door_out": [6.2, 0.0, -1.5],
        "doorway": [5.0, 0.0, -1.5],
        "dad_spot": [1.4, 0.0, -0.5],
        "hero_talk": [-0.9, 0.0, 0.4],
        "dad_talk": [1.5, 0.0, 0.2],
        "window": [-1.0, 1.7, -4.7],
        "left": [-2.2, 0.0, 0.6],
        "right": [2.4, 0.0, 0.6],
    }


def build_all() -> None:
    sets_dir = PROJ / "sets"
    town_spots: dict[str, list[float]] = {}
    square_day = _build_exterior(
        sets_dir, "square-day", None, "day", "#82bfff", "#b8d8ff", 24, 96, 23, town_spots)
    square_storm = _build_exterior(
        sets_dir, "square-storm", None, "night", "#101522", "#1a2135", 18, 66, 41)
    gate_storm = _build_exterior(
        sets_dir, "gate-storm", None, "night", "#0e1320", "#192035", 17, 62, 47)
    square_feast = _build_exterior(
        sets_dir, "square-feast", None, "sunset", "#ff9d5c", "#e2a070", 24, 90, 23)
    square_dawn = _build_exterior(
        sets_dir, "square-dawn", None, "sunset", "#ffc58a", "#f3dcc4", 24, 94, 23)
    # The storm gate set adds two drooping shutters beside the bakery window so the
    # "shutters bang in the dark" beat has a built-in house detail under it.
    # (Animated as a BlockProp in shot 13.)
    bakery_day = _build_bakery(sets_dir, "bakery-day", "day", "#4a3626", "#5c4330", 19)
    bakery_storm = _build_bakery(sets_dir, "bakery-storm", "night", "#19141a", "#241c22", 19)

    spots = {
        "square-day": square_day,
        "square-storm": square_storm,
        "gate-storm": gate_storm,
        "square-feast": square_feast,
        "square-dawn": square_dawn,
        "bakery-day": bakery_day,
        "bakery-storm": bakery_storm,
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")

    shot_sets = {
        "01": "square-day", "02": "square-day", "03": "bakery-day", "04": "square-day",
        "05": "square-day", "06": "square-day", "07": "bakery-day", "08": "bakery-day",
        "09": "square-storm", "10": "bakery-storm",
        "11": "square-storm", "12": "square-storm", "13": "square-storm",
        "14": "gate-storm", "15": "gate-storm", "16": "bakery-storm",
        "17": "gate-storm", "18": "gate-storm", "19": "gate-storm", "20": "square-storm",
        "21": "gate-storm", "22": "gate-storm", "23": "gate-storm", "24": "gate-storm",
        "25": "gate-storm", "26": "square-storm", "27": "square-storm", "28": "square-storm",
        "29": "square-feast", "30": "square-feast", "31": "square-feast", "32": "square-feast",
        "33": "square-dawn", "34": "square-dawn",
    }
    Stage.write_anchors(sets_dir, "square-day", [f"{i:02d}" for i in range(1, 35)],
                        square_day, shot_sets)


if __name__ == "__main__":
    build_all()
