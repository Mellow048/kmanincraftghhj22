#!/usr/bin/env python3
"""Voxel sets for `the-player-who-kept-lighting-a-road-to-a-dead-village`.

One road. Twenty-two torches on it (the film says two hundred, the set shows the
rhythm). At the far end a village that has been empty for two years.

  road-night   01-07, 12-13, 19-21   lit torches every three blocks
  road-dark    10-11                 the same road at dawn, every torch gone
  gate-night   08, 14-18             the far gate, where he waits
  village-night 09                   the village, no lights on
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage
from prefabs import *  # noqa: F403

ROAD_Z0 = -6
ROAD_Z1 = 44
ROAD_HALF = 2
ROAD_X = 0

# torch posts sit in this lane, every 3 blocks
TORCH_STEP = 3


def village(st: Stage, z: int) -> None:
    """A handful of dark houses, doors shut, nobody home."""
    for hx in (-9, -3, 4, 10):
        st.fill(hx, 0, z, hx + 4, 3, z + 4, "cobblestone")
        st.fill(hx + 1, 0, z + 1, hx + 3, 2, z + 3, "air")
        st.fill(hx + 1, 3, z + 1, hx + 3, 3, z + 3, "oak_planks")
        # a dark window: glass with no light behind it
        st.set(hx + 2, 2, z, "glass")
        # a door, shut
        st.set(hx + 2, 1, z, "oak_planks")
    # the village well, dry
    st.fill(-1, 0, z + 8, 1, 1, z + 10, "cobblestone")
    st.fill(-1, 2, z + 8, 1, 2, z + 10, "cobblestone")


def road(*, lit: bool, sky: str, seed: int, village_z: int = 26) -> Stage:
    st = Stage(sky=sky, fog_near=22 if sky != "day" else 30,
               fog_far=80 if sky != "day" else 104)

    # ground: dirt under, grass over, the road itself cobbled
    st.fill(-40, -2, ROAD_Z0 - 20, 40, -2, ROAD_Z1 + 20, "dirt")
    st.fill(-40, -1, ROAD_Z0 - 20, 40, -1, ROAD_Z1 + 20, "grass_block")
    st.fill(-ROAD_HALF, -1, ROAD_Z0, ROAD_HALF, -1, ROAD_Z1, "cobblestone")

    # the posts, every three blocks, out to the far gate
    for z in range(ROAD_Z0 + 2, ROAD_Z1, TORCH_STEP):
        for side in (-ROAD_HALF - 1, ROAD_HALF + 1):
            st.set(side, 0, z, "cobblestone")
            if lit:
                st.set(side, 1, z, "torch")

    # the far gate
    gz = village_z - 6
    st.fill(-4, 0, gz, -4, 3, gz, "stone")
    st.fill(4, 0, gz, 4, 3, gz, "stone")
    st.fill(-4, 3, gz, 4, 3, gz, "stone")

    village(st, village_z)

    # a couple of trees well off the road so it does not feel like a tunnel
    st.add_trees([-12, 13, -18], z=-11, h=5)
    return st


VARIANTS = {
    "road-night": lambda: road(lit=True, sky="night", seed=701),
    "road-dark": lambda: road(lit=False, sky="sunset", seed=702),
    "gate-night": lambda: road(lit=True, sky="night", seed=703),
    "village-night": lambda: road(lit=False, sky="night", seed=704),
}

SHOT_SETS = {
    "01": "road-night", "02": "road-night", "03": "road-night",
    "04": "road-night", "05": "road-night", "06": "road-night", "07": "road-night",
    "08": "gate-night",
    "09": "village-night",
    "10": "road-dark", "11": "road-dark",
    "12": "road-night", "13": "road-night",
    "14": "gate-night", "15": "gate-night", "16": "gate-night", "17": "gate-night", "18": "gate-night",
    "19": "road-night", "20": "road-night", "21": "road-night", "22": "road-night",
}

SPOTS = {
    "ren": [0.0, 0.0, 6.0],
    "ren_mid": [0.0, 0.0, 16.0],
    "ren_far": [0.0, 0.0, 20.0],
    "gate": [0.0, 0.0, 18.0],
    "gate_out": [0.0, 0.0, 22.0],
    "village": [0.0, 0.0, 26.0],
    "torch_left": [-3.0, 1.0, 12.0],
    "torch_right": [3.0, 1.0, 12.0],
    "walker": [1.4, 0.0, 14.0],
    "bag": [1.4, 0.8, 13.4],
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for set_id, make in VARIANTS.items():
        st = make()
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=701)

    Stage.write_anchors(
        sets_dir,
        "road-night",
        list(SHOT_SETS),
        SPOTS,
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(SPOTS, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
