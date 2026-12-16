#!/usr/bin/env python3
"""Voxel sets builder for `in-this-town-my-heart-flame-goes-out`.

Three variants of the SAME winter village (identical coordinates, so the day,
dusk and festival-night shots line up perfectly):
  square-day    the square in cold daylight: the well and the glowing heart flames
  lane-dusk     the west lane at sunset: Bo's dark lantern, hay bales, cold wind
  square-night  the festival night: every lamp lit and every kid's flame on show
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


def apron(st: Stage) -> None:
    """Grass land round the village so the wide cameras can pull back safely."""
    st.fill(-64, -2, -32, 96, -2, 44, "dirt")
    for (x0, x1, z0, z1) in ((-64, -33, -32, 44), (43, 96, -32, 44), (-32, 42, -32, -15), (-32, 42, 27, 44)):
        st.fill(x0, -1, z0, x1, -1, z1, "grass_block")


def winter_dress(st: Stage) -> None:
    """Thin snow carpets along the lane edge and a few white wool snow drifts at the corners.

    Everything sits at z=1 (in front of the houses, outside the z=3..7 acting lane),
    so no actor or camera path is blocked.
    """
    for x in (-26, -21, -16, -11, -2, 3, 8, 13, 18, 23, 28, 33):
        st.set(x, 0, 1, "white_carpet")
    for x, h in ((-24, 1), (-15, 1), (17, 1), (31, 1)):
        for y in range(h):
            st.set(x, y, 1, "white_wool")
    # A little ice around the well rim on the +Z side, kept off the walking lane.
    for x in (-2, -1, 3, 4):
        st.set(x, 0, 1, "ice")


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    shot_sets = {
        **{f"{i:02d}": "square-day" for i in (1, 2, 3, 4, 5, 27, 28)},
        **{f"{i:02d}": "lane-dusk" for i in (6, 7, 8, 9)},
        **{f"{i:02d}": "square-night" for i in range(10, 27)},
    }

    # ---- square-day: cold clear morning
    st_day, sp_day = build_organic_village(fog_near=26, fog_far=96, sky="day")
    apron(st_day)
    winter_dress(st_day)
    Stage.write_variant(sets_dir, "square-day", st_day.build_voxel("square-day"), backdrop_seed=23)

    # ---- lane-dusk: west lane at sunset, hay bales and a cold lamp
    st_dusk, sp_dusk = build_organic_village(fog_near=22, fog_far=88, sky="sunset")
    apron(st_dusk)
    winter_dress(st_dusk)
    st_dusk.fill(-14, 0, 1, -13, 0, 1, "hay_block")
    st_dusk.set(-13, 1, 1, "hay_block")
    st_dusk.set(-16, 0, 1, "barrel")
    Stage.write_variant(sets_dir, "lane-dusk", st_dusk.build_voxel("lane-dusk"), backdrop_seed=31)

    # ---- square-night: winter festival, extra lamps along the square edge
    st_night, sp_night = build_organic_village(fog_near=18, fog_far=78, sky="night")
    apron(st_night)
    winter_dress(st_night)
    for lx in (-15, -11, 13, 17, 25):
        st_night.add_lamp(lx, 1, lit=True)
    # Warm festival banners of gold/emerald blocks on the east house front
    st_night.set(12, 1, 0, "gold_block")
    st_night.set(14, 1, 0, "gold_block")
    st_night.set(13, 1, 0, "emerald_block")
    Stage.write_variant(sets_dir, "square-night", st_night.build_voxel("square-night"), backdrop_seed=37)

    spots = {
        "well": [1.5, 0.0, 2.4],
        "well_step": [1.5, 0.0, 1.4],
        "square": [1.0, 0.0, 4.8],
        "west_lane": [-18.5, 0.0, 4.6],
        "bo_lane": [-12.8, 0.0, 4.8],
        "east_lane": [13.5, 0.0, 4.8],
        "day_spots": sp_day,
        "dusk_spots": sp_dusk,
        "night_spots": sp_night,
    }
    Stage.write_anchors(
        sets_dir,
        "square-day",
        [f"{i:02d}" for i in range(1, 29)],
        {"hero": spots["square"], "ana": spots["well"], "bo": spots["bo_lane"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"spots: well={spots['well']} lane={spots['bo_lane']}")


if __name__ == "__main__":
    build_sets(PROJ)
