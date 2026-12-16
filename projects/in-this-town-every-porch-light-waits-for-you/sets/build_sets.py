#!/usr/bin/env python3
"""Voxel sets for `in-this-town-every-porch-light-waits-for-you`.

Two locations share one hero house design:

  lane-sunset   the hero's street at sunset: neighbours' porch lanterns on, hero's wall empty
  lane-lit      same street, deeper sunset: hero's old lantern lit above his door (the night he is late)
  lane-dusk2    same street at sunset: hero's lantern gone (broken), neighbours still lit
  lane-dark     same street, quiet night: neighbours' lanterns glowing, hero's porch dark
  lane-new      same street at sunset, the next evening: the new lantern above hero's door
  creek-sunset  the pond at the end of town where he stops to skip stones
  porch-night   the hero's porch up close at night (standalone house at x+70) before the new lantern
  porch-hung    the same porch a moment later, the new lantern glowing above the door
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

# porch close-up is staged 70 blocks east so it reads as its own zone in the audit
PORCH_DX = 70


def hero_house(st: Stage, x0: int, z0: int, *, lantern: bool) -> dict:
    """White-plaster cottage with log frame, a four-deep oak porch and the wall mount above the door."""
    w, d = 6, 5
    h = st.add_house(x0, z0, w, d, wall="white_concrete", roof="spruce_planks", door=True, lanterns=False)
    dz = z0 + d - 1
    dx = x0 + w // 2
    # oak log frame on the four corners
    for cx in (x0, x0 + w - 1):
        for cz in (z0, dz):
            st.fill(cx, 0, cz, cx, 3, cz, "oak_log")
    # front windows either side of the door, with a warm lantern glowing inside the room
    for wx in (dx - 2, dx + 1):
        st.set(wx, 1, dz, "glass")
        st.set(wx, 0, dz, "spruce_planks")
        st.set(wx, 1, dz - 1, "lantern")
    # mount block above the door (lantern when lit)
    st.set(dx, 2, dz, "lantern" if lantern else "spruce_planks")
    # porch deck, corner posts and porch roof
    st.fill(x0 - 1, -1, dz + 1, x0 + w, -1, dz + 4, "oak_planks")
    for px in (x0 - 1, x0 + w):
        st.fill(px, 0, dz + 4, px, 2, dz + 4, "oak_log")
    st.fill(x0 - 1, 3, dz + 1, x0 + w, 3, dz + 4, "spruce_planks")
    # brick chimney
    st.fill(x0 + w - 2, 4, z0 + 1, x0 + w - 2, 6, z0 + 1, "bricks")
    return {
        "door": [dx + 0.5, 0.0, float(dz + 1.6)],
        "door_x": dx,
        "front_z": dz,
        "lantern": [dx + 0.5, 2.35, float(dz + 1.15)],
        "porch_front": [dx + 0.5, 0.0, float(dz + 4.4)],
    }


def neighbor_house(
    st: Stage,
    x0: int,
    z0: int,
    *,
    wall: str,
    roof: str,
    porch_roof: str = "spruce_planks",
) -> dict:
    """Staggered neighbour cottage with its own porch and a wall lantern beside the door."""
    w, d = 6, 5
    h = st.add_house(x0, z0, w, d, wall=wall, roof=roof, door=True, lanterns=True)
    dz = z0 + d - 1
    dx = x0 + w // 2
    # warm room glow behind the front window
    st.set(dx + 1, 1, dz - 1, "lantern")
    st.set(dx + 1, 0, dz - 1, "oak_planks")
    # porch
    st.fill(x0 - 1, -1, dz + 1, x0 + w, -1, dz + 4, "oak_planks")
    for px in (x0 - 1, x0 + w):
        st.fill(px, 0, dz + 4, px, 2, dz + 4, "oak_log")
    st.fill(x0 - 1, 3, dz + 1, x0 + w, 3, dz + 4, porch_roof)
    # chimney
    st.fill(x0 + w - 2, 4, z0 + 1, x0 + w - 2, 5, z0 + 1, "bricks" if wall != "bricks" else "stone_bricks")
    return {
        "lantern": [dx - 0.5, 2.45, dz + 0.55],
        "door": [dx + 0.5, 0.0, float(dz + 1.5)],
        "porch": [dx + 0.5, 0.0, float(dz + 3.0)],
    }


def street_lamp(st: Stage, x: int, z: int = 4) -> None:
    st.fill(x, 0, z, x, 1, z, "oak_log")
    st.set(x, 2, z, "lantern")


def build_lane(*, hero_lantern: bool, sky: str, seed: int, lamps: bool) -> tuple[Stage, dict]:
    st = Stage(sky=sky, fog_near=24, fog_far=104)
    st.set_ground(x0=-48, x1=48, z0=-18, z1=26, top="grass_block", path_z=None)
    # the lane: a packed-dirt path with a cobble border
    st.fill(-44, -1, 5, 44, -1, 7, "dirt_path")
    for x in range(-40, 41, 7):
        st.set(x, -1, 5, "cobblestone")
        st.set(x + 3, -1, 7, "gravel")
    st.add_trees([-35, -22, -8, 7, 18, 32], z=-11, h=5)

    hero = hero_house(st, -3, -5, lantern=hero_lantern)
    w1 = neighbor_house(st, -16, -6, wall="spruce_planks", roof="bricks")
    w2 = neighbor_house(st, -29, -5, wall="birch_planks", roof="spruce_planks", porch_roof="oak_planks")
    e1 = neighbor_house(st, 10, -6, wall="bricks", roof="dark_oak_planks")
    e2 = neighbor_house(st, 22, -5, wall="oak_planks", roof="spruce_planks", porch_roof="oak_planks")

    # little flower patches on the grass strips (never in the walking lane)
    for fx, fz, fb in (
        (-33, 4, "poppy"), (-30, 4, "dandelion"), (-20, 4, "dandelion"), (-18, 4, "poppy"),
        (-7, 4, "poppy"), (-5, 4, "dandelion"), (4, 4, "dandelion"), (7, 4, "poppy"),
        (17, 4, "poppy"), (19, 4, "dandelion"), (29, 4, "dandelion"), (32, 4, "poppy"),
    ):
        st.set(fx, 0, fz, fb)
    if lamps:
        for lx in (-9, 5, 15, -24, 28):
            street_lamp(st, lx, 4)
    spots = {
        "hero_door": hero["door"],
        "hero_porch": [0.5, 0.0, 2.2],
        "hero_porch_step": [0.5, 0.0, 3.4],
        "hero_lantern": hero["lantern"],
        "hero_lantern_block": [0.5, 2.5, 0.1],
        "w1_lantern": w1["lantern"],
        "w2_lantern": w2["lantern"],
        "e1_lantern": e1["lantern"],
        "e2_lantern": e2["lantern"],
        "w1_door": w1["door"],
        "e1_door": e1["door"],
        "lane_west": [-8.0, 0.0, 6.2],
        "lane_mid": [0.5, 0.0, 6.2],
        "lane_east": [8.0, 0.0, 6.2],
        "lane_edge": [0.5, 0.0, 4.6],
    }
    return st, spots


def build_creek() -> tuple[Stage, dict]:
    st = Stage(sky="sunset", fog_near=22, fog_far=92)
    st.set_ground(x0=58, x1=110, z0=-18, z1=26, top="grass_block", path_z=None)
    # pond
    st.fill(66, -1, -6, 98, -1, 8, "water")
    # ring of sand and gravel around the water
    for x in range(64, 101):
        for z in range(-8, 11):
            if 64 <= x <= 100 and -8 <= z <= 10 and not (66 <= x <= 98 and -6 <= z <= 8):
                st.set(x, -1, z, "sand" if (x + z) % 2 == 0 else "gravel")
    # bank path where the hero stands
    st.fill(68, -1, 12, 96, -1, 14, "dirt_path")
    # reeds and tufts on the bank
    for tx, tz, tb in (
        (67, 11, "short_grass"), (72, 11, "fern"), (76, 11, "short_grass"), (88, 11, "fern"),
        (92, 11, "short_grass"), (97, 11, "short_grass"), (65, 14, "fern"), (99, 15, "short_grass"),
    ):
        st.set(tx, 0, tz, tb)
    # boulders in the water
    for bx, bz, bb in (
        (68, -5, "mossy_cobblestone"), (69, -5, "mossy_cobblestone"), (68, -4, "cobblestone"),
        (95, 6, "mossy_cobblestone"), (96, 6, "cobblestone"), (95, 5, "cobblestone"),
    ):
        st.set(bx, 0, bz, bb)
    st.add_trees([62, 72, 84, 96, 106], z=-12, h=5)
    spots = {
        "creek_bank": [80.5, 0.0, 12.6],
        "creek_water": [76.0, 0.02, 4.0],
        "creek_horizon": [80.0, 2.0, -10.0],
    }
    return st, spots


def build_porch_night(*, lantern: bool, sky: str, seed: int) -> tuple[Stage, dict]:
    x0 = PORCH_DX - 3
    z0 = -5
    st = Stage(sky=sky, fog_near=20, fog_far=90)
    st.set_ground(x0=x0 - 14, x1=x0 + 18, z0=-16, z1=22, top="grass_block", path_z=None)
    hero = hero_house(st, x0, z0, lantern=lantern)
    dx = x0 + 3
    # side garden: flowers, a small hedge and a tree line behind
    for fx, fz, fb in (
        (x0 - 7, 3, "poppy"), (x0 - 6, 4, "dandelion"), (x0 - 8, 5, "short_grass"),
        (x0 + 9, 4, "dandelion"), (x0 + 10, 5, "poppy"), (x0 + 11, 3, "fern"),
        (x0 - 2, 6, "short_grass"), (x0 + 3, 6, "short_grass"),
    ):
        st.set(fx, 0, fz, fb)
    st.fill(x0 - 9, 0, 7, x0 - 6, 0, 7, "oak_leaves")
    st.fill(x0 + 9, 0, 7, x0 + 12, 0, 7, "oak_leaves")
    st.add_trees([x0 - 5, x0 + 12], z=-10, h=5)
    st.set(x0 - 8, 0, 4, "oak_log")
    st.set(x0 - 8, 1, 4, "lantern")
    spots = {
        "porch_door": hero["door"],
        "porch_porch": [dx + 0.5, 0.0, 2.0],
        "porch_step": [dx + 0.5, 0.0, 3.2],
        "porch_side": [dx + 4.0, 0.0, 3.6],
        "porch_crate_l": [dx - 0.5, 1.0, 0.5],
        "porch_crate_r": [dx + 1.5, 1.0, 0.5],
        "porch_ground_l": [dx - 1.2, 0.0, 2.4],
        "porch_ground_r": [dx + 2.2, 0.0, 2.4],
        "porch_lantern": hero["lantern"],
        "porch_hang": [dx + 0.5, 2.2, 0.15],
        "porch_crate_l_block": [dx - 0.5, 0.0, 0.5],
        "porch_crate_r_block": [dx + 1.5, 0.0, 0.5],
        "porch_dx": float(dx),
    }
    return st, spots


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    st_sun, sp_sun = build_lane(hero_lantern=False, sky="sunset", seed=11, lamps=False)
    Stage.write_variant(sets_dir, "lane-sunset", st_sun.build_voxel("lane-sunset"), backdrop_seed=11)

    st_lit, sp_lit = build_lane(hero_lantern=True, sky="sunset", seed=17, lamps=True)
    Stage.write_variant(sets_dir, "lane-lit", st_lit.build_voxel("lane-lit"), backdrop_seed=17)

    st_dusk, sp_dusk = build_lane(hero_lantern=False, sky="sunset", seed=23, lamps=True)
    Stage.write_variant(sets_dir, "lane-dusk2", st_dusk.build_voxel("lane-dusk2"), backdrop_seed=23)

    st_dark, sp_dark = build_lane(hero_lantern=False, sky="night", seed=29, lamps=True)
    Stage.write_variant(sets_dir, "lane-dark", st_dark.build_voxel("lane-dark"), backdrop_seed=29)

    st_new, sp_new = build_lane(hero_lantern=True, sky="sunset", seed=31, lamps=True)
    Stage.write_variant(sets_dir, "lane-new", st_new.build_voxel("lane-new"), backdrop_seed=31)

    st_creek, sp_creek = build_creek()
    Stage.write_variant(sets_dir, "creek-sunset", st_creek.build_voxel("creek-sunset"), backdrop_seed=37)

    st_pn, sp_pn = build_porch_night(lantern=False, sky="night", seed=41)
    Stage.write_variant(sets_dir, "porch-night", st_pn.build_voxel("porch-night"), backdrop_seed=41)

    st_ph, sp_ph = build_porch_night(lantern=True, sky="night", seed=43)
    Stage.write_variant(sets_dir, "porch-hung", st_ph.build_voxel("porch-hung"), backdrop_seed=43)

    shot_sets = {
        **{f"{i:02d}": "lane-sunset" for i in (1, 2, 3)},
        **{f"{i:02d}": "creek-sunset" for i in (4, 5)},
        **{f"{i:02d}": "lane-lit" for i in (6, 7, 8)},
        "09": "lane-dusk2",
        **{f"{i:02d}": "lane-dusk2" for i in (10, 11, 12, 13)},
        **{f"{i:02d}": "lane-dark" for i in (14, 15)},
        **{f"{i:02d}": "porch-night" for i in (16, 17, 18, 19, 20, 21)},
        **{f"{i:02d}": "porch-hung" for i in (22, 23, 24)},
        **{f"{i:02d}": "lane-new" for i in (25, 26, 27, 28, 29)},
    }

    spots = {
        "lane": sp_sun,
        "creek": sp_creek,
        "porch": sp_pn,
        "porch_hung": sp_ph,
        "porch_dx": PORCH_DX,
    }
    Stage.write_anchors(
        sets_dir,
        "lane-sunset",
        [f"{i:02d}" for i in range(1, 30)],
        {"hero": sp_sun["hero_porch"], "mom": sp_sun["lane_west"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"sets: built 8 variants; hero porch lantern block at {sp_sun['hero_lantern_block']}")


if __name__ == "__main__":
    build_sets(PROJ)
