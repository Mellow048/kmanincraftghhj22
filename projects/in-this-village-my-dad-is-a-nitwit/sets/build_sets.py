#!/usr/bin/env python3
"""Voxel sets builder for `in-this-village-my-dad-is-a-nitwit` (edit coordinates & props freely!)."""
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

    # Scene A: Village square at night (market stalls, well, houses, lanterns; oak wipe pillar right for whip transitions)
    st_a = Stage(sky="night", fog_near=24, fog_far=84)
    st_a.set_ground(x0=-16, x1=16, z0=-12, z1=16, path_z=(-2, 6), path_block="stone_bricks")
    st_a.add_trees([-10, 8], z=-9, h=5)
    h1 = st_a.add_house(-16, z0=-4, w=6, d=5, wall="bricks", roof="spruce_planks", door="open")
    h2 = st_a.add_house(10, z0=-5, w=6, d=5, wall="bricks", roof="spruce_planks", door="open")
    st_a.add_lamp(-6, 1, lit=True)
    st_a.add_lamp(0, 1, lit=True)
    st_a.add_lamp(6, 1, lit=True)
    # Market stalls: simple counters + hay bales + cauldron (kept to the far edges, away from the action corridor)
    st_a.fill(-15, 0, -10, -12, 1, -10, "oak_planks")
    st_a.fill(-15, 0, -11, -12, 0, -11, "hay_block")
    st_a.fill(13, 0, -10, 16, 1, -10, "oak_planks")
    st_a.fill(13, 0, -11, 16, 0, -11, "hay_block")
    st_a.set(-15, 0, -12, "cauldron")
    # Village well: stone ring
    for x in range(-2, 3):
        st_a.set(x, 0, -1, "stone_bricks")
        st_a.set(x, 0, 0, "stone_bricks")
    for z in range(-1, 1):
        st_a.set(-2, 0, z, "stone_bricks")
        st_a.set(2, 0, z, "stone_bricks")
    st_a.set(-1, 0, -1, "water")
    st_a.set(0, 0, -1, "water")
    st_a.set(1, 0, -1, "water")
    st_a.set(0, 0, 0, "water")
    wipe_a = st_a.add_wipe_pillar(7, 1, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-a", st_a.build_voxel("scene-a"), backdrop_seed=41)

    # Scene B: Mine shaft exterior at the village edge (rocky hillside, shaft mouth, support timbers, cart track)
    st_b = Stage(sky="night", fog_near=20, fog_far=72)
    st_b.set_ground(x0=-16, x1=16, z0=-12, z1=16, path_z=(-2, 7), path_block="cobblestone")
    # Rocky hillside behind the shaft (keeps camera corridor z>=8 open)
    st_b.fill(-8, 0, -11, -2, 5, -8, "cobblestone")
    st_b.fill(2, 0, -11, 8, 5, -8, "cobblestone")
    # Shaft mouth: dark opening in a stone face with timber headframe
    st_b.fill(-3, 0, -9, 3, 4, -9, "stone_bricks")
    for x in range(-3, 4):
        st_b.pop(x, 1, -9)
        st_b.pop(x, 2, -9)
    st_b.pop(-1, 0, -9)
    st_b.pop(0, 0, -9)
    st_b.pop(1, 0, -9)
    # Headframe posts + crossbeam over the shaft mouth
    st_b.fill(-4, 3, -9, -4, 6, -9, "oak_log")
    st_b.fill(4, 3, -9, 4, 6, -9, "oak_log")
    st_b.fill(-4, 7, -9, 4, 7, -9, "oak_log")
    # Support timbers at the mouth
    st_b.set(-3, 1, -8, "oak_log")
    st_b.set(3, 1, -8, "oak_log")
    st_b.set(0, 1, -8, "lantern")
    st_b.set(-2, 2, -8, "lantern")
    st_b.set(2, 2, -8, "lantern")
    st_b.add_lamp(-5, 2, lit=True)
    st_b.add_lamp(5, 2, lit=True)
    # Cart track leading away from the shaft
    st_b.fill(-1, -1, 8, 1, -1, 15, "oak_planks")
    wipe_b = st_b.add_wipe_pillar(-6, 3, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-b", st_b.build_voxel("scene-b"), backdrop_seed=52)

    # Scene C: Mine tunnel interior (dark, timber supports, lantern line, cart rails on the floor)
    st_c = Stage(sky="night", fog_near=14, fog_far=58)
    st_c.set_ground(x0=-14, x1=14, z0=-10, z1=20, path_z=(-2, 6), path_block="deepslate_bricks")
    # Tunnel walls along +Z, open corridor for the camera
    for z in range(-10, 21):
        for y in range(0, 6):
            st_c.set(-6, y, z, "deepslate_bricks")
            st_c.set(6, y, z, "deepslate_bricks")
    # Tunnel ceiling at y=6 (headroom for camera dolly)
    for z in range(-10, 21):
        for x in range(-5, 6):
            st_c.set(x, 6, z, "deepslate_bricks")
    # Timber support posts every 4 blocks (side posts only, no full-width arch — keeps camera corridor clear)
    for z in range(-8, 18, 4):
        st_c.set(-5, 2, z, "oak_log")
        st_c.set(5, 2, z, "oak_log")
        st_c.set(-5, 5, z, "oak_log")
        st_c.set(5, 5, z, "oak_log")
    # Lantern line along the right wall
    for z in range(-6, 18, 4):
        st_c.set(5, 2, z, "lantern")
    st_c.set(0, 2, -8, "lantern")
    st_c.set(0, 2, 0, "lantern")
    st_c.set(0, 2, 8, "lantern")
    st_c.set(0, 2, 16, "lantern")
    # Cart rails on the floor
    for z in range(-10, 21):
        st_c.set(-1, -1, z, "iron_block")
        st_c.set(1, -1, z, "iron_block")
    wipe_c = st_c.add_wipe_pillar(7, 1, h=6, block="oak_log")
    Stage.write_variant(sets_dir, "scene-c", st_c.build_voxel("scene-c"), backdrop_seed=63)

    spots = {
        "a_well": [0.0, 0.0, -0.5],
        "a_market": [-1.5, 0.0, 3.0],
        "a_dad": [2.0, 0.0, 4.0],
        "a_wit": [-3.5, 0.0, 5.0],
        "b_shaft": [0.0, 0.0, -7.5],
        "b_dad": [0.5, 0.0, -5.0],
        "b_wit": [-2.5, 0.0, -3.0],
        "b_track": [0.0, 0.0, 11.0],
        "c_dad": [0.0, 0.0, 2.0],
        "c_wit": [-2.0, 0.0, 2.0],
        "c_smith": [2.0, 0.0, 2.0],
        "c_deep": [0.0, 0.0, -6.0],
    }
    sids = [str(i).zfill(2) for i in range(1, 57)]
    Stage.write_anchors(
        sets_dir,
        "scene-a",
        sids,
        {"hero": [0.0, 0.0, 5.0], "dad": [2.0, 0.0, 4.0], "girl": [-3.5, 0.0, 5.0]},
        shot_sets={
            **{sid: "scene-a" for sid in sids[:8]},
            **{sid: "scene-b" for sid in sids[8:28]},
            **{sid: "scene-c" for sid in sids[28:]},
        },
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
