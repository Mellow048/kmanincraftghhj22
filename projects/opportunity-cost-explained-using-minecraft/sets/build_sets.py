#!/usr/bin/env python3
"""Voxel sets builder for `opportunity-cost-explained-using-minecraft`.

One bright, self-contained set (`fork-day`): the T-fork where Felint meets his two choices.
  ZONE L (left): deepslate diamond cave arch + black interior + diamond blocks glinting inside
  ZONE R (right): tilled wheat field (dirt + oak slab furrows), FRESH WHEAT sign, sunset gate doors
  ZONE C (center): cobble T-junction, "1 HOUR 'TIL NIGHT" sign, lantern posts, wood-wipe pillars
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage

SHOT_IDS = [f"{i:02d}" for i in range(1, 37)]


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    st = Stage(sky="day", fog_near=28, fog_far=96)
    st.set_ground(x0=-17, x1=17, z0=-11, z1=15, path_z=None, path_block="dirt_path")

    # T-fork paths (dirt): main walkway from camera, two branches north-left/north-right
    st.fill(-1, -1, 0, 1, -1, 10, "dirt_path")
    st.fill(-11, -1, -2, -1, -1, 0, "dirt_path")
    st.fill(1, -1, -2, 11, -1, 0, "dirt_path")

    # ---- ZONE L: diamond cave arch at x -14..-8, z -4 (mouth faces camera/south) ----
    st.fill(-14, 0, -7, -8, 3, -5, "black_concrete")          # dark interior block
    st.fill(-14, 0, -4, -12, 3, -4, "deepslate_bricks")       # left pillar
    st.fill(-10, 0, -4, -8, 3, -4, "deepslate_bricks")        # right pillar
    st.fill(-14, 3, -4, -8, 4, -4, "deepslate_bricks")        # lintel
    st.set(-12, 1, -5, "diamond_block")                       # gems in the dark
    st.set(-11, 2, -5, "shroomlight")                         # warm glow inside
    st.set(-10, 1, -5, "diamond_block")
    st.set(-13, 2, -5, "diamond_block")
    st.fill(-13, -1, -3, -9, -1, 1, "gravel")                 # rocky mouth floor

    # ---- ZONE R: wheat field x 6..15, z -7..1 ----
    st.fill(6, -1, -7, 15, -1, 1, "dirt")
    for fx in (7, 9, 11, 13, 15):                             # tilled furrow ridges
        for fz in range(-6, 1):
            st.set(fx, 0, fz, "oak_slab_bot")
    for fx in (8, 12):                                        # ripe wheat sparkle rows
        for fz in (-5, -2, 0):
            st.set(fx, 0, fz, "gold_block")
    # gate posts at the field mouth (z = 2); doors animated via raw doors in shots 18+
    for gx in (6, 9):
        st.set(gx, 0, 2, "oak_log")
        st.set(gx, 1, 2, "oak_log")

    # ---- ZONE C: fork center ----
    st.add_lamp(-3, 2, lit=True)
    st.add_lamp(3, 2, lit=True)
    st.add_trees([-6, 5, 14], z=-9, h=5)

    # wood-pillar whip wipes at the right/left arcs
    st.add_wipe_pillar(6, 4, h=5, block="oak_log")
    st.add_wipe_pillar(-6, 4, h=5, block="oak_log")

    Stage.write_variant(sets_dir, "fork-day", st.build_voxel("fork-day"), backdrop_seed=77)

    spots = {
        "felint_start": [-1.6, 0.0, 3.4],
        "sterling_start": [1.7, 0.0, 2.9],
        "fork_mid": [0.0, 0.0, 2.6],
        "sign_at": [0.0, 0.0, 1.0],
        "cave_spot": [-10.7, 0.0, -1.2],
        "cave_mouth": [-11.0, 0.0, 0.4],
        "farm_spot": [10.5, 0.0, -0.8],
        "farm_sign": [12.0, 0.0, 0.6],
        "sam_gate": [7.5, 0.0, 3.6],
        "gate_left": [7, 0, 2],
        "gate_right": [8, 0, 2],
    }
    Stage.write_anchors(
        sets_dir,
        "fork-day",
        SHOT_IDS,
        spots,
        shot_sets={sid: "fork-day" for sid in SHOT_IDS},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
