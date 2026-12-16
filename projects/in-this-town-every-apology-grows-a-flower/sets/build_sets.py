#!/usr/bin/env python3
"""Voxel sets builder for `in-this-town-every-apology-grows-a-flower`.

Two sets of the SAME village (identical coordinates, so the day and night shots
line up perfectly):
  scene-day   the village in daylight: the apology flower bed by the west house
  scene-night the same village after dark: the ash heap by the wall, no flowers
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402
from prefabs import build_organic_village  # noqa: E402

# one source of truth for the flower bed (the autokey builder reads it back from spots.json)
GARDEN = [[x, 2] for x in range(-22, -16)] + [[-21, 1], [-17, 1]]
FLOWERS = ["poppy", "dandelion", "poppy", "dandelion", "poppy", "dandelion", "poppy", "dandelion"]
# extra apology flowers by the baker's stall and the east house (popped during the "sorry" montage)
STREET = [[-9, 2], [-7, 2], [12, 2], [14, 2]]
# the little white flower that grows by the friend's door in the night set
DAISY = [12, 1]


def add_garden(st: Stage) -> None:
    for (x, z), flower in zip(GARDEN, FLOWERS):
        st.set(x, -1, z, "grass_block")
        st.set(x, 0, z, flower)
    for (x, z), flower in zip(STREET, FLOWERS):
        st.set(x, -1, z, "grass_block")
        st.set(x, 0, z, flower)
    # potted poppies flanking the doorstep
    st.set(-23, 0, 1, "potted_poppy")
    st.set(-15, 0, 1, "potted_poppy")


def apron(st: Stage) -> None:
    """grass land all round the village: wide shots back the camera far out, and the set bounds must
    still contain it (the staged per-shot variants carry no backdrop.json)."""
    st.fill(-64, -2, -32, 96, -2, 44, "dirt")
    for (x0, x1, z0, z1) in ((-64, -33, -32, 44), (43, 96, -32, 44), (-32, 42, -32, -15), (-32, 42, 27, 44)):
        st.fill(x0, -1, z0, x1, -1, z1, "grass_block")


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    # ---- scene-day: the village in the morning, the apology garden in bloom
    st_day, sp_day = build_organic_village(fog_near=26, fog_far=96, sky="day")
    apron(st_day)
    add_garden(st_day)
    Stage.write_variant(sets_dir, "scene-day", st_day.build_voxel("scene-day"), backdrop_seed=19)

    # ---- scene-night: the same village after dark, the ash heap by the west wall
    st_night, sp_night = build_organic_village(fog_near=14, fog_far=52, sky="night")
    apron(st_night)
    # the heap of ash she swept out of sight
    st_night.fill(-22, 0, 1, -21, 0, 1, "light_gray_concrete")
    st_night.set(-21, 1, 1, "light_gray_concrete")
    st_night.set(-22, 1, 1, "black_concrete")
    st_night.set(-20, 0, 2, "light_gray_concrete")
    vox_night = st_night.build_voxel("scene-night")
    # the little white flower by the friend's door: a simple cross block from the manifest
    # (not in SAFE_BLOCKS' cube whitelist, so it is added straight into the validated set)
    vox_night["palette"]["wd"] = "oxeye_daisy"
    vox_night["ops"].append({"op": "block", "at": [DAISY[0], 0, DAISY[1]], "block": "wd"})
    Stage.write_variant(sets_dir, "scene-night", vox_night, backdrop_seed=19)

    spots = {
        # hero's home corner (west cottage); the same point in both sets
        "hero_home": [-19.0, 0.0, 4.5],
        "hero_wall": [-24.5, 0.0, 3.0],
        "friend": [-15.6, 0.0, 4.2],
        "baker": [-8.5, 0.0, 4.8],
        "elder": [2.0, 0.0, 4.8],
        "door": list(sp_day["west_door"]),
        "rose": [-16.9, 0.0, 3.6],
        "garden_cells": [[x, 0, z] for (x, z) in GARDEN],
        "street_cells": [[x, 0, z] for (x, z) in STREET],
        "daisy_cell": [DAISY[0], 0, DAISY[1]],
    }
    Stage.write_anchors(
        sets_dir,
        "scene-day",
        [f"{i:02d}" for i in range(1, 21)],
        {"hero": spots["hero_home"], "friend": spots["friend"]},
        shot_sets={**{f"{i:02d}": "scene-night" for i in range(6, 19)}},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"spots: door at {spots['door']}")


if __name__ == "__main__":
    build_sets(PROJ)
