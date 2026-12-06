#!/usr/bin/env python3
"""
Isolated 3D sets for InThisTownEveryPromiseTurnsYouToGlass:
  - scene-a (+ scene-a-glass wave target): Warm evening Bakery Courtyard & Lantern Porch (01-04 + loop 20)
  - scene-b: Stormy Cobblestone North Gate with arched deepslate gatehouse & mud puddles (05-10)
  - scene-c / scene-c-shoes / scene-c-sleeves: Progressive blue crystal encasement rising around Maya (11-19)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def build_scene_c_stage() -> Stage:
    st_c = Stage(sky="night", fog_near=17, fog_far=68)
    st_c.set_ground(x0=-16, x1=16, z0=-12, z1=16, path_z=(-2, 6), path_block="deepslate_bricks")
    st_c.fill(-3, 0, -2, 3, 3, -2, "bricks")
    st_c.fill(-3, 4, -2, 3, 4, 0, "spruce_planks")
    st_c.set(-1, 2, -1, "lantern")
    st_c.set(1, 2, -1, "lantern")
    # Crystal frost floor inlay + clean backrest behind Maya [0.5, 0.0, 0.4]
    st_c.fill(-2, -1, 0, 2, -1, 3, "light_blue_glass")
    st_c.set(0, -1, 1, "cyan_glass")
    st_c.set(1, -1, 1, "ice")
    st_c.set(0, 0, -1, "oak_stairs_n")
    st_c.add_lamp(-4, 0, lit=True)
    st_c.add_lamp(4, 0, lit=True)
    return st_c


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)

    # --- Scene A: Warm Evening Bakery Courtyard ---
    def make_scene_a() -> Stage:
        st_a = Stage(sky="night", fog_near=24, fog_far=86)
        st_a.set_ground(x0=-18, x1=18, z0=-14, z1=16, path_z=(-2, 6), path_block="stone_bricks")
        st_a.add_trees([-11, -8, 10], z=-8, h=5)
        h1 = st_a.add_house(-7, z0=-4, w=7, d=5, wall="bricks", roof="spruce_planks", door="open")
        st_a.fill(-1, 3, -1, 1, 3, 1, "oak_slab_bot")
        st_a.add_porch(2, z0=-2, w=5, wall="spruce_planks")
        st_a.fill(2, 3, 0, 6, 3, 1, "spruce_planks")
        st_a.add_lamp(-9, 1, lit=True)
        st_a.add_lamp(8, 1, lit=True)
        return st_a

    st_a = make_scene_a()
    Stage.write_variant(sets_dir, "scene-a", st_a.build_voxel("scene-a"), backdrop_seed=101)

    # Opening glass premise flash target (crystals pop along porch edges on Shot 01 "@glass")
    st_ag = make_scene_a()
    for gx, gy, gz, blk in (
        (3, 0, 0, "light_blue_glass"), (5, 0, 0, "light_blue_glass"),
        (3, 1, 0, "cyan_glass"), (5, 1, 0, "cyan_glass"), (4, 2, 0, "ice"),
    ):
        st_ag.set(gx, gy, gz, blk)
    Stage.write_variant(sets_dir, "scene-a-glass", st_ag.build_voxel("scene-a-glass"), backdrop_seed=101)

    # --- Scene B: Stormy Cobblestone North Gate ---
    st_b = Stage(sky="night", fog_near=19, fog_far=72)
    st_b.set_ground(x0=-18, x1=18, z0=-14, z1=16, path_z=(-3, 7), path_block="cobblestone")
    # Distinct arched iron-trimmed dark gatehouse directly behind Marcus at z=-5..-4
    st_b.fill(-6, 0, -5, 6, 4, -4, "deepslate_bricks")
    st_b.fill(-1, 0, -5, 1, 2, -4, "air")
    st_b.fill(-2, 0, -4, -2, 3, -4, "gilded_blackstone")
    st_b.fill(2, 0, -4, 2, 3, -4, "gilded_blackstone")
    st_b.fill(-1, 3, -4, 1, 3, -4, "gilded_blackstone")
    st_b.fill(-6, 4, -5, -4, 6, -4, "deepslate_bricks")
    st_b.fill(4, 4, -5, 6, 6, -4, "deepslate_bricks")
    st_b.add_trees([-10, 10], z=-9, h=5)
    # Wet mud puddle inlay under boots (-2..0, z=1..2)
    st_b.fill(-2, -1, 1, 0, -1, 2, "dirt")
    st_b.add_lamp(-3, -2, lit=True)
    st_b.add_lamp(3, -2, lit=True)
    Stage.write_variant(sets_dir, "scene-b", st_b.build_voxel("scene-b"), backdrop_seed=202)

    # --- Scene C: Progressive Crystal Freeze (base -> shoes -> sleeves) ---
    st_c = build_scene_c_stage()
    Stage.write_variant(sets_dir, "scene-c", st_c.build_voxel("scene-c"), backdrop_seed=303)

    # Variant 1: blue crystal encloses Maya's shoes & lower legs around [0.5, 0.0, 0.4]
    st_cs = build_scene_c_stage()
    for gx, gy, gz, blk in (
        (-1, 0, 0, "cyan_glass"), (1, 0, 0, "cyan_glass"),
        (0, 0, 1, "light_blue_glass"),
    ):
        st_cs.set(gx, gy, gz, blk)
    Stage.write_variant(sets_dir, "scene-c-shoes", st_cs.build_voxel("scene-c-shoes"), backdrop_seed=303)

    # Variant 2: frosted crystal climbs past her wool sleeves & arches in a jagged crystal backdrop at z=-1
    st_cl = build_scene_c_stage()
    for gx, gy, gz, blk in (
        (-1, 0, 0, "cyan_glass"), (1, 0, 0, "cyan_glass"),
        (0, 0, 1, "cyan_glass"),
        (-2, 0, -1, "light_blue_glass"), (2, 0, -1, "light_blue_glass"),
        (-1, 1, -1, "ice"), (0, 1, -1, "cyan_glass"), (1, 1, -1, "ice"),
        (-2, 1, -1, "cyan_glass"), (2, 1, -1, "cyan_glass"),
        (-1, 2, -1, "light_blue_glass"), (0, 2, -1, "ice"), (1, 2, -1, "light_blue_glass"),
    ):
        st_cl.set(gx, gy, gz, blk)
    Stage.write_variant(sets_dir, "scene-c-sleeves", st_cl.build_voxel("scene-c-sleeves"), backdrop_seed=303)

    spots = {
        "a_door": [-4, 0, 0],
        "a_seat": [4.5, 0.0, 0.6],
        "a_hero": [2.2, 0.0, 1.4],
        "a_wipe": [0.5, 1.5, 2.5],
        "b_hero": [-1.2, 0.0, 2.0],
        "b_rival": [0.6, 0.0, 1.0],
        "b_friend": [2.2, 0.0, 0.2],
        "b_npc1": [-0.4, 0.0, -0.6],
        "c_girl": [0.5, 0.0, 0.4],
        "c_hero": [-1.2, 0.0, 1.6],
        "c_wall": [0.0, 1.5, -2.0],
        "c_wipe": [2.5, 1.5, 2.5],
    }

    shot_sets = {
        **{f"{i:02d}": "scene-a" for i in range(1, 5)},
        **{f"{i:02d}": "scene-b" for i in range(5, 11)},
        "11": "scene-c",
        "12": "scene-c-shoes",
        "13": "scene-c-shoes",
        "14": "scene-c-shoes",
        "15": "scene-c-sleeves",
        "16": "scene-c-sleeves",
        "17": "scene-c-sleeves",
        "18": "scene-c-sleeves",
        "19": "scene-c-sleeves",
        "20": "scene-a",
    }
    Stage.write_anchors(
        sets_dir,
        "scene-a",
        [f"{i:02d}" for i in range(1, 21)],
        {"girl": [4.5, 0.0, 0.6], "hero": spots["a_hero"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote progressive glass & gate sets + {len(shot_sets)} shot mappings")


if __name__ == "__main__":
    main()
