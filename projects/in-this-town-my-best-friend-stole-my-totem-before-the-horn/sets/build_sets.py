#!/usr/bin/env python3
"""Sets for `in-this-town-my-best-friend-stole-my-totem-before-the-horn`.

Five kebab-case variants, four connected story places (cube-only SAFE_BLOCKS; never static bell/fence/iron_bars):
  - gate-watch:      morning bell post + big town gate (animated by blockProps) + wall walk + keeper chest/drill yard
                     + hollow watchtower (hay visible through door & side hatch; high belfry window; lower steps)
  - gate-watch-dawn: same town geometry in next-morning honey light with flowers & repaired post braces (`34`-`36`)
  - river-market:    outside-wall market bend: breakable tree line, two fruit stalls, cart pocket (blockProps),
                     dry y=0 stone-arch shelter beside a water channel & stone bridge, oak gate-post wipe
  - tower-inside:    cutaway-front stone tower room: hay stack directly under the landing drop, right-hand oak stair,
                     y=3.0 landing, wheel/rope/belfry anchors, solid right wall for vex phase-through, open road door
  - friend-porch:    warm next-morning cottage porch for the green-string hand-back (`32`-`33`)

Ground top is y=0.0 everywhere unless an actor stands on a full cube (hay top y=1.0, landing top y=3.0).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

SETS_DIR = Path(__file__).resolve().parent


def build_gate_watch(dawn: bool = False) -> tuple[Stage, dict]:
    st = Stage(sky="day", fog_near=30 if not dawn else 26, fog_far=108 if not dawn else 96)
    st.set_ground(x0=-22, x1=18, z0=-13, z1=18, path_z=(4, 8), path_block="cobblestone")
    # Spur from bell square to the big gate mouth and on out to the orchard path
    st.fill(-6, -1, -12, -3, -1, 8, "stone_bricks")
    st.fill(-2, -1, 2, 6, -1, 5, "stone_bricks")
    st.fill(6, -1, 3, 12, -1, 6, "cobblestone")

    # Town wall along z=-5..-4 with wall-walk top at y=6.0 (blocks at y=5) and gate arch x=-6..-3, y=0..3
    for x in range(-20, 6):
        for z in (-5, -4):
            for y in range(0, 6):
                blk = "deepslate_bricks" if y == 0 else ("mossy_cobblestone" if (x + y) % 11 == 0 else "stone_bricks")
                st.set(x, y, z, blk)
        if x % 2 == 0:
            st.set(x, 6, -4, "stone_bricks")
    st.fill(-6, 0, -5, -3, 3, -4, "air")
    # Gate arch frame in dark oak + gilded keystone; moving oak/iron gate leaf itself is a per-shot blockProp
    for y in range(0, 5):
        st.set(-7, y, -3, "dark_oak_log")
        st.set(-2, y, -3, "dark_oak_log")
    st.fill(-7, 4, -3, -2, 4, -3, "dark_oak_log")
    st.set(-5, 4, -3, "gilded_blackstone")
    st.set(-4, 4, -3, "gilded_blackstone")
    # Morning test catch block beside the arch (explains the small 0.6 m test dip in 06)
    st.set(-7, 0, -2, "oak_log")
    st.set(-2, 0, -2, "oak_log")
    # Golem plinths flank the gate inside the wall
    st.set(-9, -1, -1, "stone_bricks")
    st.set(0, -1, -1, "stone_bricks")

    # Orchard trees outside the gate (clear of the x=-6..-3 sightline) + inside trees behind low buildings
    for tx, tz, h in [(-11, -11, 5), (1, -11, 5), (-16, -10, 6), (-18, -8, 5)]:
        for y in range(0, h):
            st.set(tx, y, tz, "oak_log")
        st.fill(tx - 2, h - 1, tz - 2, tx + 2, h, tz + 2, "oak_leaves")
        st.fill(tx - 1, h + 1, tz - 1, tx + 1, h + 1, tz + 1, "oak_leaves")
    for fx, fz, fl in [(-8, 2, "poppy"), (-8, 3, "dandelion"), (-1, 2, "dandelion"), (3, 1, "poppy")]:
        st.set(fx, 0, fz, fl)

    # Keeper's totem-chest nook + old illager trophy banner pole + one-life drill hay platform (02 / 03)
    st.fill(-13, -1, -2, -9, -1, 2, "stone_bricks")
    st.set(-12, 0, -1, "barrel")
    st.set(-10, 0, -1, "oak_planks")  # chest sits in front at [-11, 0, 0] via ChestSpec
    st.set(-9, 0, -1, "barrel")
    for y in range(0, 4):
        st.set(-12, y, -2, "spruce_log")
        st.set(-9, y, -2, "spruce_log")
    st.fill(-12, 4, -2, -9, 4, 0, "spruce_planks")
    st.set(-12, 3, 0, "lantern")
    st.set(-9, 3, 0, "lantern")
    # Drill hay bales (top y=1.0) + low timber backstop for the older guard's one-life drill
    st.fill(-17, 0, 3, -15, 0, 4, "hay_block")
    st.set(-17, 0, 2, "oak_log")
    st.set(-15, 0, 2, "oak_log")
    st.set(-17, 1, 2, "lantern")

    # Bell post apron (BellSpec draws its own two stone posts + bar + gold bell at [0, 0, 1]);
    # side oiling wheel post + hemp rope anchor at x=2, z=1 (07 / 34)
    st.fill(-1, -1, 0, 3, -1, 3, "smooth_stone")
    for y in range(0, 3):
        st.set(2, y, 1, "oak_log")
    st.set(3, 0, 1, "barrel")          # summer oil barrel beside wheel
    st.set(3, 1, 1, "lantern")

    # Keeper's lower steps + pull rail beside tower (16: bolt hits rail; keeper recoils onto flat cobbles)
    st.set(6, 0, 2, "stone_bricks")
    st.set(6, 0, 3, "cracked_stone")
    st.set(5, 0, 2, "dark_oak_log")
    st.set(5, 1, 2, "dark_oak_log")
    st.set(5, 2, 2, "iron_block")      # rail cap the arrow strikes (non-graphic)

    # Watchtower exterior x=7..12, z=-3..2: hollow inside, ground door x=9..10 on z=2, side hay hatch x=8,
    # belfry floor y=5 (stand y=6.0) visible through open +Z window x=8..11, y=6..7 (18)
    st.fill(7, -1, -3, 12, -1, 2, "deepslate_bricks")
    for y in range(0, 8):
        for x in range(7, 13):
            for z in range(-3, 3):
                edge = x in (7, 12) or z in (-3, 2)
                if not edge:
                    continue
                corner = x in (7, 12) and z in (-3, 2)
                st.set(x, y, z, "dark_oak_log" if corner else ("cracked_stone" if (x * 3 + y + z) % 13 == 0 else "stone_bricks"))
    # Hollow interior + warm hay stack visible through door/hatch
    st.fill(8, 0, -2, 11, 4, 1, "air")
    st.fill(8, 0, 0, 10, 0, 1, "hay_block")
    st.set(9, 3, -1, "shroomlight")
    st.fill(9, 0, 2, 10, 1, 2, "air")  # doorway ([9,0,2] gets raw.doors; [10,0..1,2] stays open sightline to hay)
    st.set(9, 0, 2, "oak_door_lower")
    st.set(9, 1, 2, "oak_door_upper")
    st.fill(8, 0, 2, 8, 1, 2, "air")   # low side hatch showing hay bales as she runs in (13)
    st.set(8, 2, 2, "oak_trapdoor_open")
    st.set(11, 2, 2, "glass")
    st.set(8, 3, -2, "glass")
    # Belfry floor + open window facing lane (climb direction left->right matches tower-inside right stair)
    st.fill(8, 5, -2, 11, 5, 1, "oak_planks")
    st.fill(8, 6, 2, 11, 7, 2, "air")
    st.set(8, 6, -3, "air")
    st.set(9, 6, -3, "air")
    st.fill(7, 8, -3, 12, 8, 2, "spruce_planks")
    st.fill(8, 9, -2, 11, 9, 1, "deepslate_bricks")
    st.set(7, 7, 2, "lantern")
    st.set(12, 7, 2, "lantern")
    # Ridge lookout platform on wall end (13 horn lookout)
    st.fill(3, 5, -5, 5, 5, -3, "oak_planks")
    st.set(3, 6, -3, "dark_oak_log")
    st.set(5, 6, -3, "dark_oak_log")
    st.set(4, 6, -5, "lantern")

    # Lamps & foreground wipe posts (keep z>=5 lanes clear of actor paths)
    st.add_lamp(-8, 5, lit=not dawn)
    st.add_lamp(4, 5, lit=not dawn)
    st.add_wipe_pillar(4, 7, h=5, block="oak_log")
    st.add_wipe_pillar(-9, 7, h=5, block="oak_log")

    if dawn:
        # Next morning: fresh flowers + pale repair braces on the rammed corner post
        for fx, fz in [(-3, 2), (1, 3), (6, 5), (11, 4)]:
            st.set(fx, 0, fz, "poppy" if (fx + fz) % 2 else "dandelion")
        st.set(7, 1, 3, "birch_planks")
        st.set(12, 1, 3, "birch_planks")
        st.set(8, 0, 3, "hay_block")

    # Cottages far left/right behind the lane (outside camera corridors)
    st.add_house(-20, z0=-3, w=5, d=5, wall="bricks", roof="spruce_planks", door=True, lanterns=not dawn)
    st.add_house(14, z0=-3, w=4, d=5, wall="oak_planks", roof="spruce_planks", door=True, lanterns=not dawn)
    return st, {
        "bell_post": [0.0, 0.0, 1.0],
        "wheel": [2.0, 1.2, 1.4],
        "gate_center": [-4.0, 0.0, -4.0],
        "chest": [-11.0, 0.0, 0.0],
        "drill_hay": [-16.0, 1.0, 3.5],
        "tower_door": [9.0, 0.0, 2.0],
        "tower_hay_inside": [9.0, 1.0, 0.5],
        "belfry_window": [9.5, 6.0, 1.5],
        "keeper_steps": [5.4, 0.0, 3.6],
        "wall_walk": [-4.5, 6.0, -4.6],
        "lookout": [3.5, 6.0, -4.4],
    }


def build_river_market() -> tuple[Stage, dict]:
    st = Stage(sky="day", fog_near=28, fog_far=100)
    st.set_ground(x0=28, x1=60, z0=-11, z1=20, path_z=(4, 8), path_block="dirt_path")
    st.fill(31, -1, 3, 51, -1, 7, "gravel")
    st.fill(33, -1, 4, 50, -1, 6, "dirt_path")

    # Town wall edge & open outer gate at far left + oak wipe post carrying us out from gate-watch
    for z in range(-5, 7):
        for y in range(0, 5):
            if z in (2, 3) and y < 3:
                continue
            st.set(30, y, z, "stone_bricks" if y else "deepslate_bricks")
    st.set(30, 3, 2, "dark_oak_log")
    st.set(30, 3, 3, "dark_oak_log")
    st.add_wipe_pillar(33, 6, h=5, block="oak_log")

    # Raid tree line: leaf cells at x=41..45 burst in 09 ShockSpec
    burst_leaves: list[list[int]] = []
    for tx, h in [(34, 5), (37, 6), (41, 6), (43, 6), (45, 5), (49, 6), (54, 5), (58, 6)]:
        tz = -7
        for y in range(0, h):
            st.set(tx, y, tz, "oak_log")
        st.fill(tx - 2, h - 1, tz - 2, tx + 2, h, tz + 2, "oak_leaves")
        st.fill(tx - 1, h + 1, tz - 1, tx + 1, h + 1, tz + 1, "oak_leaves")
        if tx in (41, 43, 45):
            for x in range(tx - 2, tx + 3):
                for y in range(h - 1, h + 1):
                    for z in range(tz - 1, tz + 2):
                        burst_leaves.append([x, y, z])

    def stall(x0: int, z0: int, stripe: str) -> None:
        st.fill(x0, -1, z0, x0 + 3, -1, z0 + 2, "oak_planks")
        for px in (x0, x0 + 3):
            for pz in (z0, z0 + 2):
                for y in range(0, 3):
                    st.set(px, y, pz, "oak_log")
        for x in range(x0, x0 + 4):
            st.fill(x, 3, z0, x, 3, z0 + 2, stripe if x % 2 else "white_concrete")
        for x in range(x0 + 1, x0 + 3):
            st.set(x, 0, z0 + 2, "oak_log")       # full-cube counter, top y=1.0 for apple items
            st.set(x, 0, z0, "barrel")
        st.set(x0, 2, z0 + 2, "lantern")

    stall(37, -1, "bricks")       # fruit stall by trees
    stall(47, 0, "hay_block")     # second stall whose +Z posts catch arrows in 15 (post faces z=2.0)

    # Baker's cart pocket x=43..45, z=2..4 stays clear of set blocks: cart bed/wheels are blockProps so 10 can tip it
    st.set(41, 0, 1, "barrel")
    st.set(45, 0, 1, "hay_block")
    for ax, az, fl in [(36, 3, "poppy"), (41, 3, "dandelion"), (46, 4, "poppy"), (50, 3, "dandelion")]:
        st.set(ax, 0, az, fl)

    # Low stone arch shelter (dry y=0 pocket under a y=2 roof) beside a water channel & stone bridge (15 / 19)
    # Shelter x=52..57, z=3..6: back z=3, sides x=52 & 57, roof y=2, open +Z mouth at z=6 (clear view from z>=8)
    st.fill(52, -1, 3, 57, -1, 6, "stone_bricks")
    st.fill(52, 0, 3, 57, 1, 3, "stone_bricks")
    st.fill(52, 0, 3, 52, 1, 6, "stone_bricks")
    st.fill(57, 0, 3, 57, 1, 6, "stone_bricks")
    st.fill(52, 2, 3, 57, 2, 6, "stone_bricks")
    st.fill(53, 3, 3, 56, 3, 4, "mossy_cobblestone")
    st.set(52, 1, 6, "lantern")
    st.set(57, 1, 6, "lantern")
    # Water channel z=8..9 with stone bridge deck at x=54..55 (deck top y=1.0 over water; ramps full blocks at ends)
    st.fill(50, -2, 8, 59, -2, 9, "gravel")
    st.fill(50, -1, 8, 59, -1, 9, "water")
    st.fill(54, 0, 7, 55, 0, 10, "stone_bricks")
    # left end kept flush at y=-1 so runners exit the +Z arch mouth (19) without clipping an end block
    st.set(56, 0, 7, "stone_bricks")
    st.add_trees([32, 59], z=-9, h=5)
    return st, {
        "walk_in": [36.0, 0.0, 5.5],
        "trees_breach": [43.0, 0.0, -5.5],
        "stall1": [38.5, 0.0, 1.5],
        "cart": [43.5, 0.0, 3.0],
        "stall2_post_l": [47.5, 1.3, 3.02],
        "stall2_post_r": [50.5, 1.2, 3.02],
        "arch_inside": [54.5, 0.0, 5.2],
        "arch_mouth": [54.5, 0.0, 6.8],
        "burst_leaves": burst_leaves,
    }


def build_tower_inside() -> tuple[Stage, dict]:
    st = Stage(sky="day", fog_near=24, fog_far=80)
    st.set_ground(x0=-4, x1=16, z0=-5, z1=15, path_z=(6, 10), path_block="dirt_path")
    st.fill(0, -1, -3, 11, -1, 4, "stone_bricks")
    # Back wall z=-3, left x=0, solid right wall x=11 (vexes phase through its inner face x=11.0 in 21)
    st.fill(0, 0, -3, 11, 7, -3, "stone_bricks")
    st.fill(0, 0, -3, 0, 7, 4, "stone_bricks")
    st.fill(11, 0, -3, 11, 7, 4, "stone_bricks")
    for x, y in [(3, 2), (8, 1), (5, 4)]:
        st.set(x, y, -3, "cracked_stone")
    # High window on back wall (matches 18 exterior belfry axis) + warm interior lamps
    st.fill(5, 5, -3, 6, 6, -3, "air")
    st.set(2, 2, -3, "lantern")
    st.set(9, 4, -3, "shroomlight")
    st.set(0, 2, 1, "lantern")
    # Front wall returns ONLY at x=0..2 and x=9..11; center x=3..8 is an open cutaway + road door at [3,0,4]
    st.fill(0, 0, 4, 2, 5, 4, "stone_bricks")
    st.fill(9, 0, 4, 11, 5, 4, "stone_bricks")
    st.set(2, 2, 4, "lantern")
    st.set(9, 2, 4, "lantern")
    st.set(3, 0, 4, "oak_door_lower")
    st.set(3, 1, 4, "oak_door_upper")
    # Outside road visible through doorway + bright grass strip beyond
    st.fill(2, -1, 5, 9, -1, 9, "cobblestone")
    st.set(2, 0, 7, "poppy")
    st.set(9, 0, 7, "dandelion")
    # Roof beams over back half only (front half open for high-angle 24 drop cam)
    for bx in (1, 5, 10):
        st.fill(bx, 7, -3, bx, 7, 0, "dark_oak_log")
    st.fill(0, 7, -3, 11, 7, -3, "dark_oak_log")
    st.fill(5, 6, -2, 7, 6, -2, "dark_oak_log")   # bell beam at y=6 (BellSpec ceiling at [6,5,-1])

    # Hay stack directly under the landing edge: x=5..7, z=0..1 at y=0 (top y=1.0, front face z=2.0 so z>=2.6 walkway is clear)
    st.fill(5, 0, 0, 7, 0, 1, "hay_block")
    st.set(4, 0, 1, "hay_block")
    # Landing x=6..9, z=-2..0 at y=2 (top y=3.0) supported by oak posts; open drop over +Z edge (z=0.5+) into hay
    st.fill(6, 2, -2, 9, 2, 0, "oak_planks")
    st.set(5, 2, 0, "oak_planks")  # loft lip under left hemp rope: supports me pos0 at [5.3..5.4, 3.0, 0.15..0.35]
    for px, pz in [(6, -2), (9, -2), (9, 0)]:
        st.set(px, 0, pz, "dark_oak_log")
        st.set(px, 1, pz, "dark_oak_log")
    # Right-hand full-cube steps up from ground: (10,0,2)->top1, (10,1,1)->top2, (10,2,0)->top3 beside landing
    st.set(10, 0, 3, "oak_planks")
    st.set(10, 0, 2, "oak_planks")
    st.fill(10, 0, 1, 10, 1, 1, "oak_planks")
    st.fill(10, 0, 0, 10, 2, 0, "oak_planks")
    # Wheel mount beam above landing (wheel + hemp ropes are blockProps so 22 can turn the wheel)
    st.set(7, 4, -2, "dark_oak_log")
    st.set(8, 4, -2, "dark_oak_log")
    st.fill(7, 5, -2, 8, 5, -1, "dark_oak_log")
    # Ground-floor stores kept to left wall so center shaft & cams stay clear
    st.set(1, 0, -2, "barrel")
    st.set(2, 0, -2, "barrel")
    st.set(1, 0, 0, "hay_block")
    return st, {
        "door": [3.0, 0.0, 4.0],
        "hay_center": [6.0, 1.0, 1.0],
        "hay_side": [4.5, 1.0, 1.0],
        "landing_friend": [6.6, 3.0, 0.1],
        "landing_me": [5.4, 3.0, 0.2],
        "wheel": [6.6, 4.3, -0.9],
        "bell": [6.0, 5.0, -1.0],
        "vex_wall": [11.0, 4.2, 0.2],
    }


def build_friend_porch() -> tuple[Stage, dict]:
    st = Stage(sky="day", fog_near=26, fog_far=96)
    st.set_ground(x0=-12, x1=14, z0=-10, z1=16, path_z=(6, 9), path_block="dirt_path")
    h = st.add_house(-4, z0=-4, w=8, d=5, wall="bricks", roof="spruce_planks", door="open", lanterns=False)
    p = st.add_porch(-3, z0=1, w=6, wall="spruce_planks")
    st.add_trees([-8, 7, 11], z=-7, h=5)
    st.set(-4, 0, 3, "potted_poppy")
    st.set(3, 0, 3, "flower_pot")
    st.set(4, 0, 2, "barrel")
    st.set(-5, 0, 4, "poppy")
    st.set(4, 0, 5, "dandelion")
    st.set(2, 0, 4, "poppy")
    # Window box + morning breakfast loaf barrel beside step
    st.set(-2, 1, 0, "glass")
    st.set(2, 1, 0, "glass")
    return st, {
        "porch_seat": p["seat"],
        "porch_center": p["center"],
        "door": h["front"],
    }


def main() -> None:
    SETS_DIR.mkdir(parents=True, exist_ok=True)
    gw, gw_spots = build_gate_watch(dawn=False)
    Stage.write_variant(SETS_DIR, "gate-watch", gw.build_voxel("gate-watch"), backdrop_seed=41)
    gd, _ = build_gate_watch(dawn=True)
    Stage.write_variant(SETS_DIR, "gate-watch-dawn", gd.build_voxel("gate-watch-dawn"), backdrop_seed=44)
    rm, rm_spots = build_river_market()
    Stage.write_variant(SETS_DIR, "river-market", rm.build_voxel("river-market"), backdrop_seed=52)
    ti, ti_spots = build_tower_inside()
    Stage.write_variant(SETS_DIR, "tower-inside", ti.build_voxel("tower-inside"), backdrop_seed=63)
    fp, fp_spots = build_friend_porch()
    Stage.write_variant(SETS_DIR, "friend-porch", fp.build_voxel("friend-porch"), backdrop_seed=71)

    shot_sets = {}
    for n in range(1, 37):
        sid = f"{n:02d}"
        if n <= 7 or n in (13, 14, 16, 17, 18, 26):
            shot_sets[sid] = "gate-watch"
        elif n in (8, 9, 10, 11, 12, 15, 19):
            shot_sets[sid] = "river-market"
        elif 20 <= n <= 25 or 27 <= n <= 31:
            shot_sets[sid] = "tower-inside"
        elif n in (32, 33):
            shot_sets[sid] = "friend-porch"
        else:
            shot_sets[sid] = "gate-watch-dawn"

    spots = {
        "gate_watch": gw_spots,
        "river_market": rm_spots,
        "tower_inside": ti_spots,
        "friend_porch": fp_spots,
        "shot_sets": shot_sets,
    }
    (SETS_DIR / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    Stage.write_anchors(
        SETS_DIR,
        "gate-watch",
        [f"{n:02d}" for n in range(1, 37)],
        {"bell": gw_spots["bell_post"], "gate": gw_spots["gate_center"], "door": gw_spots["tower_door"]},
        shot_sets=shot_sets,
    )


if __name__ == "__main__":
    main()
