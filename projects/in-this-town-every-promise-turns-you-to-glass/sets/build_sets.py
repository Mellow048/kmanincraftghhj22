#!/usr/bin/env python3
"""
Isolated 3D sets for InThisTownEveryPromiseTurnsYouToGlass:
  - scene-a: Warm evening Bakery Courtyard & Lantern Porch (01-04 + loop 20)
  - scene-b: Rainy Cobblestone North Gate (05-10)
  - scene-c: Frosted Bakery Awning Glass Overlook (11-19)
Connected strictly via deliberate foreground wood-pillar whip-wipe cuts (`wipe_out` -> `cut=True, wipe_in=True`).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)

    # --- Scene A: Warm Evening Bakery Courtyard ---
    st_a = Stage(sky="night", fog_near=24, fog_far=86)
    st_a.set_ground(x0=-18, x1=18, z0=-14, z1=16, path_z=(-2, 6), path_block="stone_bricks")
    st_a.add_trees([-11, -8, 10], z=-8, h=5)
    h1 = st_a.add_house(-7, z0=-4, w=7, d=5, wall="bricks", roof="spruce_planks", door="open")
    st_a.fill(-1, 3, -1, 1, 3, 1, "oak_slab_bot")  # Side cafe awning trim
    p1 = st_a.add_porch(2, z0=-2, w=5, wall="spruce_planks")
    st_a.fill(2, 3, 0, 6, 3, 1, "spruce_planks")    # Overhead porch awning roof
    st_a.add_lamp(-9, 1, lit=True)
    st_a.add_lamp(8, 1, lit=True)
    # Foreground left oak beam for Scene A <-> Scene B/C wipe cuts (well clear of seated porch at x=4.5)
    wipe_a = st_a.add_wipe_pillar(0, 2, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-a", st_a.build_voxel("scene-a"), backdrop_seed=101)

    # --- Scene B: Stormy Cobblestone North Gate ---
    st_b = Stage(sky="night", fog_near=19, fog_far=72)
    st_b.set_ground(x0=-18, x1=18, z0=-14, z1=16, path_z=(-3, 7), path_block="cobblestone")
    # Flanking gatehouse wings (with arched central opening x=-1..1) & alley houses behind
    st_b.fill(-6, 0, -5, 6, 4, -4, "deepslate_bricks")
    st_b.fill(-1, 0, -5, 1, 2, -4, "air")
    st_b.fill(-6, 4, -5, -4, 6, -4, "deepslate_bricks")
    st_b.fill(4, 4, -5, 6, 6, -4, "deepslate_bricks")
    st_b.add_trees([-10, 10], z=-9, h=5)
    # Wet mud puddle blocks along gate apron (non-colliding floor inlay)
    st_b.fill(-2, -1, 1, 0, -1, 2, "dirt")
    st_b.add_lamp(-4, -2, lit=True)
    st_b.add_lamp(4, -2, lit=True)
    wipe_b_in = st_b.add_wipe_pillar(3, 2, h=5, block="oak_log")
    wipe_b_out = st_b.add_wipe_pillar(-3, 2, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-b", st_b.build_voxel("scene-b"), backdrop_seed=202)

    # --- Scene C: Frosted Bakery Awning Glass Overlook (with crackable rear brick wall at z=-2) ---
    st_c = Stage(sky="night", fog_near=17, fog_far=68)
    st_c.set_ground(x0=-16, x1=16, z0=-12, z1=16, path_z=(-2, 6), path_block="deepslate_bricks")
    st_c.fill(-3, 0, -2, 3, 3, -2, "bricks")
    st_c.fill(-3, 4, -2, 3, 4, 0, "spruce_planks")
    st_c.set(-1, 2, -1, "lantern")
    st_c.set(1, 2, -1, "lantern")
    # Crystal frost spread floor + clean backrest 1m behind sitting Girl [0.5, 0.0, 0.4]
    st_c.fill(-2, -1, 0, 2, -1, 3, "light_blue_glass")
    st_c.set(0, -1, 1, "cyan_glass")
    st_c.set(1, -1, 1, "ice")
    st_c.set(0, 0, -1, "oak_stairs_n")
    st_c.add_lamp(-4, 0, lit=True)
    st_c.add_lamp(4, 0, lit=True)
    wipe_c = st_c.add_wipe_pillar(2, 2, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-c", st_c.build_voxel("scene-c"), backdrop_seed=303)

    spots = {
        "a_door": h1["door_at"],
        "a_seat": p1["seat"],             # [4.5, 0.0, 0.6]
        "a_hero": [2.0, 0.0, 1.3],
        "a_wipe": wipe_a["at"],
        "b_hero": [-1.2, 0.0, 2.0],
        "b_rival": [1.3, 0.0, 1.3],
        "b_friend": [2.4, 0.0, 0.2],
        "b_npc1": [0.0, 0.0, -0.5],
        "b_wipe_in": wipe_b_in["at"],
        "b_wipe_out": wipe_b_out["at"],
        "c_girl": [0.5, 0.0, 0.4],
        "c_hero": [-1.2, 0.0, 1.6],
        "c_wall": [0.0, 1.5, -2.0],
        "c_wipe": wipe_c["at"],
    }

    shot_sets = {
        **{f"{i:02d}": "scene-a" for i in range(1, 5)},
        **{f"{i:02d}": "scene-b" for i in range(5, 11)},
        **{f"{i:02d}": "scene-c" for i in range(11, 20)},
        "20": "scene-a",
    }
    Stage.write_anchors(
        sets_dir,
        "scene-a",
        [f"{i:02d}" for i in range(1, 21)],
        {"girl": p1["seat"], "hero": spots["a_hero"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote isolated 3D sets scene-a/b/c + {len(shot_sets)} shot mappings")


if __name__ == "__main__":
    main()
