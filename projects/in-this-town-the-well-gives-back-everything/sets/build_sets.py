#!/usr/bin/env python3
"""Voxel sets builder for `in-this-town-the-well-gives-back-everything`.

Two sets of the SAME organic village (identical coordinates, so day/night line up):
  scene-day    daylight village: the well in the square, baker's west street, east doorstep
  scene-night  the same village after dark: the well, the dark street east

The well is the motif (build_organic_village already stages a cobblestone well with
water at [1,0,-1], posts and a lantern at the square centre). The autokey builder
reads that geometry back from spots.json.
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

DAY_SHOTS = ["01", "02", "03", "04", "05", "06", "07", "08", "09",
             "17", "18", "19", "21", "22", "24", "25",
             "34", "35", "36", "37", "38", "39"]
NIGHT_SHOTS = ["10", "11", "12", "13", "14", "15", "16",
               "20", "23", "26", "27", "28", "29", "30", "31", "32", "33"]


def apron(st: Stage) -> None:
    """grass land all round the village: wide shots back the camera far out, and the set bounds must
    still contain it (the staged per-shot variants carry no backdrop.json)."""
    st.fill(-64, -2, -32, 96, -2, 44, "dirt")
    for (x0, x1, z0, z1) in ((-64, -33, -32, 44), (43, 96, -32, 44), (-32, 42, -32, -15), (-32, 42, 27, 44)):
        st.fill(x0, -1, z0, x1, -1, z1, "grass_block")


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    # ---- scene-day: daylight village, the well square and east doorstep
    st_day, sp_day = build_organic_village(fog_near=26, fog_far=96, sky="day")
    apron(st_day)
    Stage.write_variant(sets_dir, "scene-day", st_day.build_voxel("scene-day"), backdrop_seed=19)

    # ---- scene-night: the same village after dark
    st_night, sp_night = build_organic_village(fog_near=14, fog_far=52, sky="night")
    apron(st_night)
    Stage.write_variant(sets_dir, "scene-night", st_night.build_voxel("scene-night"), backdrop_seed=19)

    spots = {
        # the well (square centre) — south rim top is where returned things lie
        "well_water": [1.5, 0.55, -0.5],
        "well_rim": [1.5, 1.06, 0.5],
        "well_front": [1.5, 0.0, 2.6],
        "well_east": [3.4, 0.0, 0.9],
        "well_west": [-1.6, 0.0, 2.2],
        "well_south_a": [0.6, 0.0, 2.6],
        "well_south_b": [2.4, 0.0, 2.6],
        "plaza": list(sp_day["plaza"]),
        # hero's home corner (west cottage) and the baker's west street spot
        "hero_home": [-19.0, 0.0, 4.5],
        "baker": [-8.5, 0.0, 4.8],
        "west_door": list(sp_day["west_door"]),
        "west_front": list(sp_day["west_front"]),
        # Lina's east doorstep (gift + turn beats play here / at the well south rim)
        "east_doorstep": [12.2, 0.0, 2.4],
        "east_front": list(sp_day["east_front"]),
        "east_door": list(sp_day["east_door"]),
        "east_street": [13.0, 0.0, 4.8],
        "mid_street": [6.0, 0.0, 4.6],
    }
    Stage.write_anchors(
        sets_dir,
        "scene-day",
        [f"{i:02d}" for i in range(1, 40)],
        {"hero": spots["well_east"], "friend": spots["well_west"], "baker": spots["baker"]},
        shot_sets={sid: "scene-night" for sid in NIGHT_SHOTS},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"spots: well rim at {spots['well_rim']}, west door at {spots['west_door']}")


if __name__ == "__main__":
    build_sets(PROJ)
