#!/usr/bin/env python3
"""Voxel sets for `in-this-town-my-cloud-never-stops-raining`.

One organic village layout staged in six weather/time variants so the school wall,
bakery doorway, bread table, chimney, woodpile, stone well and square line up between
cuts while sky/fog sell each beat:
  village-day  01-10   premise, weather, school wall, sunny square
  rain-day     11-29   cloud follows, flooded boots, bakery doorway, afternoon at the well
  fire-dusk    30-47   orange sky, chimney spark, woodpile fire, bucket rescue
  storm-night  48-59   the cloud boils and pours the fire out
  after-night  60-70   burnt doorway, yellow umbrella, thanks
  morning-day  71-84   the next morning, shared umbrella, smaller cloud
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


def dress_village(st: Stage, spots: dict) -> dict:
    """Add the school blackboard, bakery bread table/chimney and woodpile to the shared village."""
    # school blackboard on the west house front wall (left of the door)
    st.fill(-21, 1, 0, -20, 3, 0, "black_concrete")
    # bakery bread table just west of the east house doorway
    st.fill(9, 0, 1, 11, 0, 1, "oak_planks")
    # tall brick chimney rising from the bakery roof
    st.fill(12, 5, -2, 12, 8, -2, "bricks")
    # dry firewood stacked beside the bakery doorway
    st.set(17, 0, 1, "oak_log")
    st.set(18, 0, 1, "oak_log")
    st.set(19, 0, 1, "oak_log")
    st.set(17, 1, 1, "oak_log")
    st.set(18, 1, 1, "oak_log")
    out = dict(spots)
    out.update({
        "school_board": [-20.5, 1.8, 0.08],
        "school_front": [-20.5, 0.0, 3.6],
        "bakery_door": [13.0, 1.0, 0.0],
        "bakery_front": [13.0, 0.0, 4.2],
        "bakery_table": [10.0, 1.0, 1.0],
        "bakery_chimney": [12.5, 7.5, -1.5],
        "woodpile": [18.0, 0.6, 1.0],
        "well": [1.5, 0.0, 1.4],
        "well_side": [3.4, 0.0, 3.4],
        "square_center": [1.5, 0.0, 5.2],
        "bread_table_street": [10.0, 0.0, 4.6],
    })
    return out


VARIANTS = [
    # id, sky, fog_near, fog_far, sky_color, fog_color, backdrop_seed
    ("village-day", "day", 26, 100, None, None, 41),
    ("rain-day", "day", 14, 58, "#6f7a86", "#8c96a1", 43),
    ("fire-dusk", "sunset", 18, 78, "#ff8c42", "#c96a3a", 47),
    ("storm-night", "night", 13, 52, "#1e2638", "#273248", 53),
    ("after-night", "night", 16, 62, "#222b40", "#2b3548", 59),
    ("morning-day", "day", 28, 106, "#ffe7b8", "#f2d7b0", 61),
]

SHOT_SETS = {
    **{f"{i:02d}": "village-day" for i in range(1, 11)},
    **{f"{i:02d}": "rain-day" for i in range(11, 30)},
    **{f"{i:02d}": "fire-dusk" for i in range(30, 48)},
    **{f"{i:02d}": "storm-night" for i in range(48, 60)},
    **{f"{i:02d}": "after-night" for i in range(60, 71)},
    **{f"{i:02d}": "morning-day" for i in range(71, 85)},
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    spots = None
    for set_id, sky, fn, ff, sc, fc, seed in VARIANTS:
        st, base_spots = build_organic_village(
            fog_near=fn, fog_far=ff, sky=sky, campfire=False,
        )
        if sc:
            st.sky_color = sc
        if fc:
            st.fog_color = fc
        spots = dress_village(st, base_spots)
        # wide flat apron so far cameras never leave the set bounds
        st.fill(-56, -2, -30, 72, -2, 42, "dirt")
        for (x0, x1, z0, z1) in ((-56, -33, -30, 42), (43, 72, -30, 42), (-32, 42, -30, -15), (-32, 42, 27, 42)):
            st.fill(x0, -1, z0, x1, -1, z1, "grass_block")
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)

    assert spots is not None
    Stage.write_anchors(
        sets_dir,
        "village-day",
        [f"{i:02d}" for i in range(1, 85)],
        {
            "hero": [-19.0, 0.0, 4.6],
            "friend": [10.5, 0.0, 4.8],
            "baker": [13.5, 0.0, 4.8],
            "teacher": [-18.5, 0.0, 3.8],
        },
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"spots: {len(spots)} anchors, {len(SHOT_SETS)} shots across {len(VARIANTS)} sets")


if __name__ == "__main__":
    build_sets(PROJ)
