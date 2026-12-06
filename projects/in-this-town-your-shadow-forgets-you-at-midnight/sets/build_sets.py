#!/usr/bin/env python3
"""Voxel sets builder for `in-this-town-your-shadow-forgets-you-at-midnight` (edit coordinates & props freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    # Scene A: Warm evening town cafe (isolated 3D courtyard; oak wipe pillar at x=6, z=1 along right-edge whip arc)
    st_a = Stage(sky="night", fog_near=24, fog_far=84)
    st_a.set_ground(x0=-16, x1=16, z0=-12, z1=16, path_z=(-2, 6), path_block="stone_bricks")
    st_a.add_trees([-10, -7, 8], z=-8, h=5)
    h1 = st_a.add_house(-6, z0=-4, w=7, d=5, wall="bricks", roof="spruce_planks", door="open")
    p1 = st_a.add_porch(2, z0=-2, w=5, wall="spruce_planks")
    st_a.add_lamp(-8, 1, lit=True)
    st_a.add_lamp(8, 1, lit=True)
    wipe_a = st_a.add_wipe_pillar(6, 1, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-a", st_a.build_voxel("scene-a"), backdrop_seed=41)

    # Scene B: Stormy Town Gate Confrontation (isolated scene; oak pillars off to sides on whip arcs)
    st_b = Stage(sky="night", fog_near=20, fog_far=72)
    st_b.set_ground(x0=-16, x1=16, z0=-12, z1=16, path_z=(-2, 7), path_block="cobblestone")
    st_b.fill(-6, 0, -5, 6, 4, -4, "deepslate_bricks")
    st_b.fill(-1, 0, -5, 1, 2, -4, "air")
    st_b.add_lamp(-4, -2, lit=True)
    st_b.add_lamp(4, -2, lit=True)
    st_b.add_wipe_pillar(3, 2, h=5, block="oak_log")
    st_b.add_wipe_pillar(-3, 2, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-b", st_b.build_voxel("scene-b"), backdrop_seed=52)

    # Scene C: Cracked Glass Overlook (isolated sunset/rain shrine for emotional climax)
    st_c = Stage(sky="night", fog_near=18, fog_far=68)
    st_c.set_ground(x0=-14, x1=14, z0=-10, z1=14, path_z=(-2, 6), path_block="deepslate_bricks")
    st_c.fill(-3, -1, 0, 3, -1, 4, "light_blue_glass")
    st_c.fill(-2, 0, -1, 2, 0, -1, "oak_stairs_n")  # Backrest 1m behind sitting spots!
    st_c.add_lamp(-4, 1, lit=True)
    st_c.add_lamp(4, 1, lit=True)
    Stage.write_variant(sets_dir, "scene-c", st_c.build_voxel("scene-c"), backdrop_seed=63)

    spots = {
        "a_door": h1["door_at"],
        "a_seat": p1["seat"],
        "a_wipe": wipe_a["at"],
        "b_hero": [-1.2, 0.0, 2.2],
        "b_rival": [1.4, 0.0, 1.4],
        "c_girl": [0.4, 0.0, 0.2],
        "c_hero": [-1.4, 0.0, 1.8],
    }
    Stage.write_anchors(
        sets_dir,
        "scene-a",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": h1["front"], "girl": p1["seat"]},
        shot_sets={"01": "scene-a", "02": "scene-a", "03": "scene-b", "04": "scene-b", "05": "scene-c", "06": "scene-c"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
