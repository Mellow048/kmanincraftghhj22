#!/usr/bin/env python3
"""
Voxel sets builder for `in-this-town-skeleton-and-chained-dog` (V3 Full Direction Rework).

Key visual upgrades:
  1. cave-mouth-night  (shots 01-03): REAL organic stepped cavern (deepslate/stone/cobble/mossy/andesite/coal_ore),
     jagged stalactite overhang, sparkling vertical waterfall + pool, warm torch pools, opening NORTH (-Z)
     directly onto a GLOWING MULTI-HOUSE VILLAGE visible on Frame 0!
  2. village-party-night / village-tree-night (shots 04-15, 19-35): FULL solid cottage/garden privacy wall
     (x=0..1, z=-3..3, y=0..3) physically separating the quiet secluded oak-grove dog corner (west) from the
     loud bright rainbow party plaza (east) — partygoers literally CANNOT see the skeleton & dog until the
     golem patrols around the front corner (z >= 4.8)!
  3. cave-room / cave-room-home (shots 16-18, 39-40): organic stone/cobble/deepslate/mossy cavern interior
     matching the cave mouth! Cozy lantern-and-cake table + dog wool mat & wooden bowl ending!
  4. village-dawn-sleep (shots 36-38): exact same separated village at golden sunrise; bare oak trunk!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _rock(x: int, y: int, z: int, *, mossy: bool = False) -> str:
    """Deterministic organic Minecraft cave rock blend (no flat uniform box walls!)."""
    h = (x * 73856093 ^ y * 19349663 ^ z * 83492791) & 0xFF
    if y <= 0 and mossy and h % 3 == 0:
        return "mossy_cobblestone"
    if h < 18:
        return "coal_ore"
    if h < 52:
        return "deepslate"
    if h < 86:
        return "cobbled_deepslate"
    if h < 126:
        return "cobblestone"
    if h < 156:
        return "andesite"
    if h < 178 and mossy:
        return "mossy_cobblestone"
    return "stone"


def _add_hero_oak_tree(st: Stage, tx: int = -5, tz: int = 2) -> None:
    """Build a solid, climbable oak tree with a wide flat perch at y=5.0 for skeleton."""
    for y in range(0, 5):
        st.set(tx, y, tz, "oak_log")
    # Solid 5x5 canopy deck at y=4 (top surface = y=5.0 — zero FLOAT!)
    st.fill(tx - 2, 4, tz - 2, tx + 2, 4, tz + 2, "oak_leaves")
    st.fill(tx - 1, 5, tz - 2, tx + 1, 5, tz - 2, "oak_leaves")
    st.set(tx, 6, tz - 2, "oak_leaves")
    st.set(tx + 2, 3, tz, "lantern_hang")


def _build_cave_mouth(sets_dir: Path) -> dict[str, list[float]]:
    """Organic cavern opening NORTH (-Z) onto a glowing multi-house village under a starry sky!"""
    st = Stage(sky="night", fog_near=22, fog_far=96)
    st.set_ground(x0=-24, x1=26, z0=-28, z1=14, path_z=(-6, 4), path_block="coarse_dirt")

    # Stepped earthy cavern floor inside (z = 1..10) leading out onto grass threshold (z <= 0)
    for x in range(-6, 7):
        for z in range(1, 11):
            st.set(x, -1, z, "gravel" if (x + z) % 5 == 0 else _rock(x, -1, z, mossy=z <= 3))
    # Subtle stepped rock ledges on the sides of the cavern interior (just like the reference image!)
    for x in (-6, -5, -4, 4, 5, 6):
        for z in range(1, 9):
            if abs(x) >= 5 or (z >= 4 and abs(x) == 4):
                st.set(x, 0, z, _rock(x, 0, z, mossy=z <= 3))
            if abs(x) == 6 or (abs(x) == 5 and z >= 5):
                st.set(x, 1, z, _rock(x, 1, z, mossy=z <= 4))

    # Curved organic cavern side walls (z = -1..10, y = 0..7)
    for z in range(-1, 11):
        # Taper slightly inward near mouth (z=-1..1) for dramatic framing
        half_w = 4 if z <= 1 else 5 if z <= 3 else 6
        for y in range(0, 7):
            # Left rock wall
            for x in range(-7, -half_w + 1):
                # Slight organic overhang wiggle
                if x == -half_w + 1 and y in (1, 2) and z in (0, 2, 4, 6):
                    continue
                st.set(x, y, z, _rock(x, y, z, mossy=z <= 2 and y <= 2))
            # Right rock wall
            for x in range(half_w, 8):
                if x == half_w and y in (1, 2) and z in (1, 3, 5):
                    continue
                st.set(x, y, z, _rock(x, y, z, mossy=z <= 2 and y <= 2))

    # Irregular arched rock ceiling & jagged stalactite overhang framing the mouth!
    for z in range(-1, 11):
        for x in range(-6, 7):
            dist = abs(x)
            ceil_y = 6 if dist <= 1 else 5 if dist <= 3 else 4
            if z <= 0 and dist <= 2:
                ceil_y = 5  # open high arch at lip so stars & glowing village shine straight in!
            for y in range(ceil_y, 8):
                st.set(x, y, z, _rock(x, y, z, mossy=z <= 1 and y == ceil_y))
    # Back rock wall sealing deep behind camera (z = 10)
    for x in range(-6, 7):
        for y in range(0, 8):
            st.set(x, y, 10, _rock(x, y, 10))
    # Jagged stalactites hanging from mouth lip (y=4..5)
    for sx, sy, sz in ((-3, 4, 0), (-2, 4, -1), (2, 4, -1), (3, 4, 0), (-3, 3, 0), (3, 3, 1)):
        st.set(sx, sy, sz, "cobblestone")

    # Vertical BLUE WATERFALL trickling down the right cavern rock corner into a small pool!
    for wy in range(0, 5):
        st.set(4, wy, 1, "water")
    for px, pz in ((3, 0), (4, 0), (3, 1), (4, 1), (3, 2)):
        st.set(px, -1, pz, "water")
    st.set(2, -1, 1, "mossy_cobblestone")
    st.set(2, -1, 0, "mossy_cobblestone")

    # Warm flickering torches casting orange light pools inside the dark cavern!
    st.set(-3, 2, 3, "torch")
    st.set(3, 2, 4, "torch")
    st.set(-3, 2, 0, "torch")
    st.set(2, 1, 2, "lantern")

    # GLOWING MULTI-HOUSE VILLAGE straight outside the cave mouth (z = -22..-11)!
    st.add_house(-6, z0=-18, w=5, d=4, wall="spruce_planks", roof="oak_planks", door="open")
    st.add_house(1, z0=-20, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    st.add_house(9, z0=-17, w=5, d=4, wall="birch_planks", roof="bricks", door="open")
    # Winding lit village path & glowing festive campfire square!
    for vz in range(-15, -10):
        for vx in range(-2, 7):
            st.set(vx, -1, vz, "cobblestone" if (vx + vz) % 2 == 0 else "dirt_path")
    # Colorful party dance floor specks glowing brightly down in the village!
    for dx, dz, col in ((1, -13, "red_wool"), (2, -13, "yellow_wool"), (3, -13, "light_blue_wool"), (4, -13, "magenta_wool"), (2, -12, "lime_wool"), (3, -12, "red_wool")):
        st.set(dx, -1, dz, col)
    st.set(2, 0, -13, "campfire")
    st.set(-1, 0, -12, "campfire")
    # Bright string lanterns & street lamps making the village unmistakably GLOW at night!
    for lx, lz in ((-4, -13), (-1, -15), (4, -14), (7, -13), (5, -10), (-3, -10)):
        st.add_lamp(lx, lz, lit=True)
    for ox in (-10, -8, 14, 16):
        st.add_trees([ox], z=-14, h=5)

    Stage.write_variant(sets_dir, "cave-mouth-night", st.build_voxel("cave-mouth-night"), backdrop_seed=17)
    return {
        "hero_deep": [0.0, 0.0, 3.2],       # inside dark cavern
        "hero_lip": [0.0, 0.0, -0.4],       # stepping across cave mouth threshold
        "hero_out": [-0.3, 0.0, -3.2],      # standing under open starry night sky!
        "distant_lights": [2.0, 1.5, -13.5],
    }


def _build_village_base(st: Stage, *, party: bool) -> dict[str, list[float]]:
    st.set_ground(x0=-26, x1=30, z0=-16, z1=24, path_z=(4, 7), path_block="dirt_path")
    # East party square cobble (x = 3..13, z = 0..6)
    st.fill(3, -1, 0, 13, -1, 6, "cobblestone")
    # West quiet oak-grove dirt path (x = -12..-2, z = 1..5)
    st.fill(-12, -1, 1, -2, -1, 5, "dirt_path")

    # 1. SECLUDED WEST OAK GROVE (dog chained far out of party's sight!)
    _add_hero_oak_tree(st, tx=-5, tz=2)
    # Dense stealth bushes flanking back-west of trunk
    for bx, by, bz in ((-6, 0, 2), (-6, 1, 2), (-5, 0, 1), (-5, 1, 1)):
        st.set(bx, by, bz, "oak_leaves")

    # 2. FULL SOLID SCREENING WALL (x = 0..1, z = -3..3, y = 0..3)!
    # Physically separates the quiet chained-dog grove from the bright loud party plaza!
    # Zero line of sight from ANY villager/player/golem on the dance floor!
    # Extend privacy hedge/wall to z=5 so golem can't see straight through to the trip lane!
    for wz in range(-3, 6):
        for wy in range(0, 3):
            st.set(0, wy, wz, "cobblestone" if wy == 0 else "oak_leaves")
            st.set(1, wy, wz, "stone_bricks" if wy == 0 else "spruce_planks" if wz <= 1 else "oak_leaves")
    # Timber cap & corner lanterns along the privacy wall
    for wz in (-3, 0, 3, 5):
        st.set(1, 0, wz, "oak_log")
        st.set(1, 1, wz, "oak_log")
        st.set(1, 2, wz, "oak_log")
        st.set(1, 3, wz, "lantern" if party else "cobblestone")

    # Background cottages (z <= -4)
    st.add_house(-14, z0=-9, w=6, d=5, wall="spruce_planks", roof="oak_planks", door="open")
    st.add_house(-3, z0=-9, w=7, d=5, wall="oak_planks", roof="spruce_planks", door=True)
    st.add_house(11, z0=-8, w=7, d=5, wall="birch_planks", roof="bricks", door="open")
    st.add_trees([-22, -18, 5, 20, 24], z=-12, h=5)

    # 3. BRIGHT LOUD EAST PARTY PLAZA (x = 4..11, z = 1..5)
    dance_cols = ("red_wool", "yellow_wool", "light_blue_wool", "magenta_wool", "lime_wool")
    for cx in range(4, 11):
        for cz in range(1, 5):
            st.set(cx, -1, cz, dance_cols[(cx + cz) % len(dance_cols)])
    # Overhead bunting poles + rainbow pennant banner
    for py in range(0, 5):
        st.set(3, py, 0, "oak_log")
        st.set(12, py, 0, "oak_log")
    bunting = [
        "red_wool", "yellow_wool", "light_blue_wool", "magenta_wool",
        "lime_wool", "yellow_wool", "red_wool", "light_blue_wool",
    ]
    for i, col in enumerate(bunting):
        st.set(4 + i, 4, 0, col)
    # Party feast table + REAL Minecraft cake!
    st.set(8, 0, -1, "spruce_planks")
    st.set(9, 0, -1, "spruce_planks")
    st.set(8, 1, -1, "cake")

    if party:
        st.set(7, 0, 2, "campfire")
        st.set(9, 1, -1, "lantern")
        for lx in (5, 7, 9, 11):
            st.set(lx, 3, 0, "lantern_hang")
        st.add_lamp(4, 0, lit=True)
        st.add_lamp(10, 0, lit=True)
        st.add_lamp(13, 4, lit=True)
        for fx, fz, flw in ((4, 5, "poppy"), (11, 5, "dandelion"), (12, 4, "poppy"), (3, 5, "dandelion")):
            st.set(fx, 0, fz, flw)
    else:
        st.set(7, 0, 2, "cobblestone")
        st.add_lamp(4, 0, lit=False)
        st.add_lamp(10, 0, lit=False)
        for fx, fz, flw in ((4, 5, "poppy"), (11, 5, "dandelion"), (12, 4, "poppy"), (3, 5, "dandelion")):
            st.set(fx, 0, fz, flw)

    return {
        "tree_trunk": [-4.5, 0.0, 2.5],
        "tree_hide": [-5.2, 0.0, 0.4],       # tucked deep behind oak trunk in secluded west grove
        "tree_perch": [-4.5, 5.0, 2.5],      # solid top of oak_leaves canopy (y=5.0!)
        "tree_front": [-3.2, 0.0, 4.2],
        "dog_spot": [-2.8, 0.0, 3.0],        # chained behind the solid cottage/hedge wall!
        "leash_anchor": [-4.5, 0.9, 2.5],
        "chest_drop": [-1.4, 0.0, 5.0],
        "golem_peek": [-3.3, 0.0, 1.3],
        "campfire": [7.5, 0.0, 2.5],
        "party_v1": [4.8, 0.0, 3.6],
        "party_v2": [9.2, 0.0, 3.6],
        "party_p1": [5.8, 0.0, 1.5],
        "party_p2": [8.0, 0.0, 1.5],
        "party_golem": [11.4, 0.0, 3.0],
        "golem_patrol_l": [2.2, 0.0, 5.2],
        "golem_patrol_r": [9.6, 0.0, 5.0],
        "hero_enter": [-10.5, 0.0, 4.2],
        "hero_pinned": [-1.8, 0.0, 3.6],
        "hero_leave": [-13.0, 0.0, 4.2],
    }


def _build_cave_room(sets_dir: Path, variant: str, *, home: bool) -> None:
    """Organic rocky stone/cobble/deepslate/mossy cavern interior matching the cave mouth!"""
    st = Stage(sky="cave", fog_near=14, fog_far=48)
    st.add_interior_subfloor(-10, -8, 12, 12)
    for x in range(-6, 7):
        for z in range(-5, 8):
            st.set(x, -1, z, "gravel" if (x + z) % 6 == 0 else _rock(x, -1, z, mossy=True))
    # Back & side organic cavern walls
    for x in range(-6, 7):
        for y in range(0, 5):
            st.set(x, y, -5, _rock(x, y, -5, mossy=y <= 1))
    for z in range(-5, 8):
        for y in range(0, 5):
            st.set(-6, y, z, _rock(-6, y, z, mossy=y <= 1))
            st.set(6, y, z, _rock(6, y, z, mossy=y <= 1))
    # Ceiling rock
    for x in range(-6, 7):
        for z in range(-5, 8):
            st.set(x, 5, z, _rock(x, 5, z))
    # Warm cave torches & lanterns
    st.set(-3, 2, -4, "torch")
    st.set(3, 2, -4, "torch")
    st.set(0, 3, -2, "lantern_hang")
    st.set(-4, 0, -3, "cobblestone")
    st.set(-4, 1, -3, "lantern")
    st.set(4, 0, -3, "mossy_cobblestone")
    st.set(4, 1, -3, "lantern")

    if home:
        # Cozy oak dining table on the LEFT (blocks x=-2..-1, z=0..1) with glowing lantern & cake!
        st.set(-2, 0, 0, "oak_planks")
        st.set(-1, 0, 0, "oak_planks")
        st.set(-2, 1, 0, "lantern")
        st.set(-1, 1, 0, "cake")
        st.set(-1, 3, -1, "lantern_hang")
        # Dog wool feeding mat on the RIGHT (2x2 tiles: world x 0..2, z 1..3)
        st.set(0, -1, 1, "red_wool")
        st.set(1, -1, 1, "red_wool")
        st.set(0, -1, 2, "yellow_wool")
        st.set(1, -1, 2, "yellow_wool")
        # South/front floor lanterns: warm light on the south faces of the table, skeleton and dog
        st.set(-3, 0, 2, "lantern")
        st.set(2, 0, 3, "lantern")

    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=53)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    cm_spots = _build_cave_mouth(sets_dir)

    st_vp = Stage(sky="night", fog_near=22, fog_far=92)
    vp_spots = _build_village_base(st_vp, party=True)
    Stage.write_variant(sets_dir, "village-party-night", st_vp.build_voxel("village-party-night"), backdrop_seed=29)
    Stage.write_variant(sets_dir, "village-tree-night", st_vp.build_voxel("village-tree-night"), backdrop_seed=29)

    _build_cave_room(sets_dir, "cave-room", home=False)
    _build_cave_room(sets_dir, "cave-room-home", home=True)

    st_ds = Stage(sky="day", fog_near=28, fog_far=104, sky_color="#ffd6a0", fog_color="#f5c690")
    ds_spots = _build_village_base(st_ds, party=False)
    Stage.write_variant(sets_dir, "village-dawn-sleep", st_ds.build_voxel("village-dawn-sleep"), backdrop_seed=29)

    all_spots = {
        "cave_mouth": cm_spots,
        "party": vp_spots,
        "cave_room": {
            "hero_at": [-0.85, 0.0, 0.35],
            "chest_at": [0.0, 0.0, -1.0],
            "chest_front": [0.5, 0.0, 0.2],
            "carry_end": [2.2, 0.0, 2.2],
        },
        "cave_home": {
            "dog_eat": [1.25, 0.0, 2.05],
            "bowl_at": [0.55, 0.0, 2.05],
            "hero_table": [0.05, 0.0, 1.50],
        },
        "dawn": ds_spots,
    }
    shot_ids = [f"{i:02d}" for i in range(1, 41)]
    shot_sets = {}
    for i in range(1, 41):
        sid = f"{i:02d}"
        if i <= 3:
            shot_sets[sid] = "cave-mouth-night"
        elif 16 <= i <= 18:
            shot_sets[sid] = "cave-room"
        elif i >= 39:
            shot_sets[sid] = "cave-room-home"
        elif 36 <= i <= 38:
            shot_sets[sid] = "village-dawn-sleep"
        elif i in (5, 10, 19, 21, 23, 28, 34):
            shot_sets[sid] = "village-party-night"
        else:
            shot_sets[sid] = "village-tree-night"

    Stage.write_anchors(
        sets_dir,
        "cave-mouth-night",
        shot_ids,
        {"hero": [0.0, 0.0, -0.4]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(all_spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
