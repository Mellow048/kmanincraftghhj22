#!/usr/bin/env python3
"""Procedural sets for `in-this-town-skeleton-and-chained-dog`.

Five compact, bright, deep-ground sets:
  - cave-mouth-night  (01-02): warm lit rock corridor opening onto a glowing lantern village.
  - village-night     (03-15, 19-35): compact stone-brick plaza with wool dance floor, bunting,
                      glowing cottages, cake table and campfire; west oak with wide leaf canopy.
  - village-dawn      (36-38): same village at golden sunrise, lamps off.
  - cave-room         (16-18): bright warm plank-walled trophy room with lanterns and chest stage.
  - cave-room-home    (39-40): cozy home variant with cake table, wool mat and bowl nook.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

DIRT = "grass_block"


def _rock(x: int, y: int, z: int) -> str:
    h = (x * 73856093 ^ y * 19349663 ^ z * 83492791) & 0xFF
    if h < 20:
        return "coal_ore"
    if h < 62:
        return "deepslate"
    if h < 100:
        return "cobbled_deepslate"
    if h < 140:
        return "cobblestone"
    if h < 172:
        return "andesite"
    if h < 196:
        return "mossy_cobblestone"
    return "stone"


def _tree(st: Stage, tx: int, tz: int, th: int = 6) -> None:
    for ty in range(0, th):
        st.set(tx, ty, tz, "oak_log")
    st.fill(tx - 2, th - 1, tz - 2, tx + 2, th, tz + 2, "oak_leaves")
    st.fill(tx - 1, th + 1, tz - 1, tx + 1, th + 1, tz + 1, "oak_leaves")


def _add_hero_oak(st: Stage, tx: int = -5, tz: int = 0) -> None:
    """Hero oak: 4-block trunk + solid 5x5 leaf deck (top y=5.0) + hanging lanterns."""
    for y in range(0, 4):
        st.set(tx, y, tz, "oak_log")
    st.fill(tx - 2, 4, tz - 2, tx + 2, 4, tz + 2, "oak_leaves")
    # small crown blocks on top (kept only at back edge so perch center stays open)
    st.set(tx - 2, 5, tz - 2, "oak_leaves")
    st.set(tx + 2, 5, tz - 2, "oak_leaves")
    st.set(tx - 2, 5, tz + 2, "oak_leaves")
    st.set(tx + 2, 5, tz + 2, "oak_leaves")
    # hanging lanterns under the canopy rim
    st.set(tx - 1, 3, tz + 2, "lantern_hang")
    st.set(tx + 1, 3, tz + 2, "lantern_hang")
    st.set(tx - 2, 3, tz, "oak_leaves")
    st.set(tx + 2, 3, tz, "oak_leaves")


def _build_cave_mouth(sets_dir: Path) -> dict[str, list[float]]:
    st = Stage(sky="night", fog_near=10, fog_far=34, sky_color="#182450", fog_color="#22305e")
    st.set_ground(x0=-28, x1=32, z0=-24, z1=16, top=DIRT, path_z=(-7, -1), path_block="dirt_path")

    # Corridor floor x -5..-3, z -9..-4 (gravel/stone) and front apron stepping out onto grass
    for x in range(-5, -2):
        for z in range(-9, -3):
            st.set(x, -1, z, "gravel" if (x + z) % 3 == 0 else "cobblestone")

    # Rocky hill facade left of mouth: x -10..-6, z -9..-4, height 5 with ragged top
    for x in range(-10, -5):
        for z in range(-9, -3):
            top = 5 if (x * 3 + z * 5) % 4 else 4
            for y in range(0, 3 if z == -3 else top):
                st.set(x, y, z, _rock(x, y, z))
    # Right pillar x=-2 between mouth and house, z -9..-4
    for z in range(-9, -3):
        for y in range(0, 5 if z < -4 else 4):
            st.set(-2, y, z, _rock(-2, y, z))
    # Roof over corridor at y=4 + back wall z=-10
    for x in range(-5, -1):
        for z in range(-9, -3):
            st.set(x, 4, z, _rock(x, 4, z))
    for x in range(-10, -1):
        for y in range(0, 6):
            st.set(x, y, -10, _rock(x, y, -10))
    # Interior warm ceiling lights and facade lanterns
    st.set(-4, 3, -8, "shroomlight")
    st.set(-4, 3, -6, "lantern_hang")
    st.set(-6, 2, -3, "lantern")
    st.set(-2, 2, -3, "lantern")

    # Glowing cottage right beside the hill (front z=-4, door x=1, lantern x=0)
    st.add_house(-1, z0=-8, w=5, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    # Second glowing cottage further east
    st.add_house(5, z0=-9, w=5, d=5, wall="spruce_planks", roof="bricks", door="open")
    st.add_house(11, z0=-8, w=4, d=5, wall="birch_planks", roof="oak_planks", door="open")

    # Lantern posts + bunting across the front yard
    for lx, lz in ((4, -2), (9, -2), (-8, -1)):
        st.add_lamp(lx, lz, lit=True)
    for px, pz in ((0, -1), (5, -1)):
        for py in range(0, 4):
            st.set(px, py, pz, "oak_log")
    for i, col in enumerate(("red_wool", "yellow_wool", "light_blue_wool", "magenta_wool", "lime_wool")):
        st.set(1 + i, 3, -1, col)

    # Flowers and a lit path of lanterns leading to the village
    for fx, fz, flw in ((-7, 1, "poppy"), (-6, 2, "dandelion"), (-3, 0, "poppy"), (-2, 2, "dandelion"), (2, 0, "poppy"), (3, 1, "dandelion")):
        st.set(fx, 0, fz, flw)
    st.set(2, 1, -3, "lantern")
    st.set(4, 0, 1, "lantern")

    # Backdrop tree ring hiding the horizon
    for tx, tz, th in [
        *[(-24 + 4 * i, -16, 7) for i in range(13)],
        *[(-24 + 4 * i, -22, 8) for i in range(13)],
        *[(-24 + 4 * i, 12, 6) for i in range(13)],
        *[(-26, tz, 7) for tz in (-12, -6, 0, 6, 11)],
        *[(28, tz, 7) for tz in (-12, -6, 0, 6, 11)],
        (-16, -12, 7), (20, -12, 7), (22, -2, 6), (-17, 5, 7),
    ]:
        _tree(st, tx, tz, th)

    Stage.write_variant(sets_dir, "cave-mouth-night", st.build_voxel("cave-mouth-night"), backdrop_seed=17)
    return {
        "hero_start": [-4.0, 0.0, -4.6],
        "hero_out": [-4.0, 0.0, -1.3],
        "village_lights": [1.0, 1.5, -4.4],
        "door_house": [1.0, 0.0, -3.4],
        "moon_sky": [-4.0, 3.2, 2.2],
    }


def _build_village(st: Stage, *, party: bool) -> dict[str, list[float]]:
    st.set_ground(x0=-38, x1=42, z0=-32, z1=38, top=DIRT, path_z=(-12, -2), path_block="dirt_path")
    # Cobble apron path from cave side (west) into plaza
    st.fill(-12, -1, 0, 0, -1, 6, "dirt_path")
    st.fill(-12, -1, 6, 0, -1, 12, "gravel")
    # Bright stone-brick plaza
    st.fill(1, -1, -6, 13, -1, 8, "stone_bricks")
    st.fill(0, -1, -4, 1, -1, 8, "stone_bricks")

    # West hero oak with wide canopy
    _add_hero_oak(st, tx=-5, tz=0)

    # Three glowing cottages north of the plaza
    st.add_house(-15, z0=-11, w=6, d=5, wall="spruce_planks", roof="oak_planks", door=True)
    st.add_house(-5, z0=-12, w=7, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    st.add_house(6, z0=-11, w=7, d=5, wall="birch_planks", roof="bricks", door="open")

    # Colorful wool dance floor x 4..10, z 0..4
    cols = ("red_wool", "yellow_wool", "light_blue_wool", "magenta_wool", "lime_wool")
    for cx in range(4, 11):
        for cz in range(0, 5):
            st.set(cx, -1, cz, cols[(cx * 2 + cz) % len(cols)])

    # Bunting poles + rainbow pennants at z=-4
    for px in (2, 13):
        for py in range(0, 5):
            st.set(px, py, -4, "oak_log")
    for i, col in enumerate(("red_wool", "yellow_wool", "light_blue_wool", "magenta_wool",
                             "lime_wool", "yellow_wool", "red_wool", "light_blue_wool",
                             "magenta_wool", "lime_wool")):
        st.set(3 + i, 4, -4, col)
        if i in (1, 3, 5, 7):
            st.set(3 + i, 3, -4, "lantern_hang")

    # Cake table x 10..11, z=-2 with cake + lantern
    st.set(10, 0, -2, "spruce_planks")
    st.set(11, 0, -2, "spruce_planks")
    st.set(10, 1, -2, "cake")
    st.set(11, 1, -2, "lantern")

    # Campfire + surrounding seats (party) or cold ash ring (dawn)
    if party:
        st.set(12, 0, 3, "campfire")
        st.set(11, 0, 5, "oak_slab_bot")
        st.set(13, 0, 5, "oak_slab_bot")
    else:
        st.set(12, -1, 3, "andesite")

    # Lantern posts
    for lx, lz in ((0, 6), (14, 5), (14, -4), (2, 7)):
        st.add_lamp(lx, lz, lit=party, use_lamp=not party)

    # Flowers on grass edges
    for fx, fz, flw in (
        (-2, 5, "poppy"), (-2, 6, "dandelion"), (-3, 7, "poppy"), (-2, 8, "dandelion"),
        (1, 8, "poppy"), (14, 1, "dandelion"), (15, 3, "poppy"), (0, -1, "dandelion"),
        (-9, 8, "poppy"), (-8, 10, "dandelion"), (-11, 4, "poppy"),
    ):
        st.set(fx, 0, fz, flw)

    # Dense backdrop tree ring hiding horizon everywhere
    for tx, tz, th in [
        *[(-28 + 4 * i, -16, 7) for i in range(15)],
        *[(-28 + 4 * i, -24, 8) for i in range(15)],
        *[(-28 + 4 * i, 20, 7) for i in range(15)],
        *[(-28 + 4 * i, 28, 8) for i in range(15)],
        *[(-22, tz, 7) for tz in (-8, 0, 8, 14)],
        *[(24, tz, 7) for tz in (-10, -2, 6, 14)],
        *[(30, tz, 7) for tz in (-10, -2, 6, 14)],
        (-18, -12, 7), (18, -12, 7), (-20, 12, 6), (20, 12, 6),
        (-22, 17, 8), (22, 17, 8), (-14, 19, 7), (14, 19, 7),
        (0, 21, 8), (-8, 22, 7), (8, 22, 7),
    ]:
        _tree(st, tx, tz, th)

    return {
        "tree_trunk": [-4.5, 0.0, 0.5],
        "tree_anchor": [-4.6, 0.95, 1.02],
        "tree_perch": [-4.5, 5.0, 0.5],
        "tree_hide": [-5.65, 0.0, 1.5],
        "tree_west": [-8.2, 0.0, -0.6],
        "dog_spot": [-2.8, 0.0, 2.6],
        "chest_drop": [-4.2, 0.0, 4.4],
        "golem_peek": [-3.4, 0.0, 1.1],
        "cake": [10.5, 1.0, -2.0],
        "campfire": [12.0, 0.0, 3.0],
        "party_v1": [5.2, 0.0, 2.6],
        "party_v2": [8.2, 0.0, 2.6],
        "party_p1": [6.0, 0.0, 4.0],
        "party_p2": [8.0, 0.0, 4.0],
        "party_golem": [6.6, 0.0, 0.6],
        "dawn_v1": [5.2, 0.0, 2.4],
        "dawn_v2": [7.7, 0.0, 2.4],
        "dawn_p1": [5.9, 0.0, 3.6],
        "dawn_p2": [7.0, 0.0, 3.6],
        "dawn_golem": [6.45, 0.0, 1.5],
    }


def _build_cave_room(sets_dir: Path, variant: str, *, home: bool) -> None:
    # Bright warm interior: night preset with long fog + strong lanterns (cave preset is too dark)
    st = Stage(sky="night", fog_near=30, fog_far=120)
    st.add_interior_subfloor(-8, -7, 8, 11)
    st.fill(-7, -1, -6, 7, -1, 10, "oak_planks")
    # subtle rug strip down the center
    st.fill(-1, -1, -5, 1, -1, 0, "spruce_planks")

    # Back wall z=-6 and side walls x=-7 / x=7 (y 0..3)
    for x in range(-7, 8):
        for y in range(0, 4):
            if y == 0:
                blk = "stone_bricks"
            elif y == 1:
                blk = "oak_log" if (x + 7) % 4 == 0 else "oak_planks"
            else:
                blk = "oak_planks"
            st.set(x, y, -6, blk)
    for z in range(-6, 11):
        for y in range(0, 4):
            if y == 0:
                blk = "stone_bricks"
            elif y == 1:
                blk = "oak_log" if (z + 6) % 4 == 0 else "oak_planks"
            else:
                blk = "oak_planks"
            st.set(-7, y, z, blk)
            st.set(7, y, z, blk)
    # dark oak corner posts + back pillars
    for px in (-7, 7):
        for pz in (-6,):
            st.fill(px, 0, pz, px, 3, pz, "dark_oak_log")
    for px in (-4, 0, 4):
        st.fill(px, 0, -6, px, 3, -6, "dark_oak_log")

    # Ceiling only over z -7..2 so southern cameras stay below open air
    st.fill(-8, 4, -7, 8, 4, 2, "spruce_planks")
    st.fill(-6, 4, -5, 6, 4, -1, "oak_planks")

    # Warm embedded wall lanterns + hanging ceiling lanterns
    st.set(-7, 2, -3, "lantern")
    st.set(7, 2, -3, "lantern")
    st.set(-2, 2, -6, "lantern")
    st.set(2, 2, -6, "lantern")
    for lx, lz in ((-3, -3), (3, -3), (0, 0)):
        st.set(lx, 3, lz, "lantern_hang")
    # extra bright shroomlight hidden high under ceiling
    st.set(-4, 4, -4, "shroomlight")
    st.set(4, 4, -4, "shroomlight")

    # Little decor: barrels/shelf along the back wall corners
    st.set(-6, 0, -5, "barrel")
    st.set(-5, 0, -5, "barrel")
    st.set(5, 0, -5, "barrel")
    st.set(6, 0, -5, "barrel")
    st.set(-6, 1, -5, "lantern")
    st.set(6, 1, -5, "lantern")

    if home:
        # Cozy oak table on the left (world x -2..0, z -1..0) with lantern + cake
        st.set(-2, 0, -1, "oak_planks")
        st.set(-1, 0, -1, "oak_planks")
        st.set(-2, 1, -1, "lantern")
        st.set(-1, 1, -1, "cake")
        st.set(-3, 0, -1, "oak_planks")
        st.set(-3, 1, -1, "lantern_hang")
        # Dog wool mat (world x 0..2, z 1..3)
        st.set(0, -1, 1, "red_wool")
        st.set(1, -1, 1, "red_wool")
        st.set(0, -1, 2, "red_wool")
        st.set(1, -1, 2, "yellow_wool")
        st.set(0, -1, 3, "yellow_wool")
        st.set(1, -1, 3, "red_wool")
        # front warm lanterns flanking the rug (low blocks so they never block the camera)
        st.set(-2, 0, 2, "lantern")
        st.set(3, 0, 1, "lantern")
        st.set(2, 3, -2, "lantern_hang")

    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=53)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    cm_spots = _build_cave_mouth(sets_dir)

    st_n = Stage(sky="night", fog_near=10, fog_far=32)
    vp_spots = _build_village(st_n, party=True)
    Stage.write_variant(sets_dir, "village-night", st_n.build_voxel("village-night"), backdrop_seed=29)

    st_d = Stage(sky="sunset", fog_near=14, fog_far=44, sky_color="#ffb36b", fog_color="#ffd9a0")
    ds_spots = _build_village(st_d, party=False)
    Stage.write_variant(sets_dir, "village-dawn", st_d.build_voxel("village-dawn"), backdrop_seed=29)

    _build_cave_room(sets_dir, "cave-room", home=False)
    _build_cave_room(sets_dir, "cave-room-home", home=True)

    all_spots = {
        "cave_mouth": cm_spots,
        "party": vp_spots,
        "cave_room": {
            "hero_at": [-1.6, 0.0, -0.6],
            "chest_at": [-0.25, 0.0, 0.55],
            "carry_end": [-0.7, 0.0, 2.1],
        },
        "cave_home": {
            "dog_eat": [0.75, 0.0, 1.85],
            "bowl_at": [0.05, 0.0, 2.0],
            "hero_table": [-0.95, 0.0, 1.3],
        },
        "dawn": ds_spots,
    }
    shot_ids = [f"{i:02d}" for i in range(1, 41)]
    shot_sets = {}
    for i in range(1, 41):
        sid = f"{i:02d}"
        if i <= 2:
            shot_sets[sid] = "cave-mouth-night"
        elif 16 <= i <= 18:
            shot_sets[sid] = "cave-room"
        elif 39 <= i <= 40:
            shot_sets[sid] = "cave-room-home"
        elif 36 <= i <= 38:
            shot_sets[sid] = "village-dawn"
        else:
            shot_sets[sid] = "village-night"

    Stage.write_anchors(
        sets_dir,
        "cave-mouth-night",
        shot_ids,
        {"hero": [-4.0, 0.0, -1.3]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(all_spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote 5 sets, anchors.json ({len(shot_ids)} shots), spots.json")


if __name__ == "__main__":
    build_sets(PROJ)
