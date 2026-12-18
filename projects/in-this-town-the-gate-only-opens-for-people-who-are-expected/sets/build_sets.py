#!/usr/bin/env python3
"""Voxel sets builder for `in-this-town-the-gate-only-opens-for-people-who-are-expected`.

Three sets of the SAME gate corner (identical coordinates so day / night / sunrise line up):
  gate-day      the town gate and chalkboard in daylight (shots 01-15)
  gate-night    the same gate under the storm (shots 16-27)
  gate-sunrise  the same gate at dawn, chalk washed / rewritten (shots 28-35, 37-39)
  lane-day      the open village lane inside the town (shot 36)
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


def build_gate(st: Stage) -> None:
    """The town wall, gateway, chalkboard and gatehouse (shared by all gate sets)."""
    st.set_ground(x0=-8, x1=40, z0=-14, z1=26, top="grass_block", path_z=None)
    # cobble apron in front of the gate + stone approach + road leading north through the gateway
    st.fill(6, -1, 1, 28, -1, 10, "cobblestone")
    st.fill(11, -1, 0, 17, -1, 8, "stone_bricks")
    st.fill(13, -1, -10, 15, -1, 0, "stone_bricks")

    # the great town wall (two blocks thick, 8 high), front face at z=0, gateway at x=13..15
    st.fill(4, 0, -2, 26, 7, -1, "stone_bricks")
    # weather-worn patches away from the board / gateway
    for (x, y) in ((5, 1), (5, 5), (6, 3), (17, 1), (18, 5), (23, 2), (24, 6), (25, 3), (26, 1)):
        st.set(x, y, -1, "mossy_cobblestone")
    for (x, y) in ((4, 4), (6, 6), (18, 2), (24, 4), (25, 6)):
        st.set(x, y, -1, "cracked_stone")
    # crenellation on top
    for x in range(4, 27, 2):
        st.set(x, 8, -1, "stone_bricks")
        st.set(x, 8, -2, "stone_bricks")

    # gateway opening (4 wide x 4 high through both wall layers)
    st.fill(13, 0, -2, 15, 3, -1, "air")

    # chalkboard mounted on the wall: posts x=7 and x=12, board x=8..11 y=1..2, top bar y=3
    st.fill(8, 1, -1, 11, 2, -1, "dark_oak_planks")
    st.fill(7, 0, -1, 7, 2, -1, "dark_oak_log")
    st.fill(12, 0, -1, 12, 2, -1, "dark_oak_log")
    st.fill(7, 3, -1, 12, 3, -1, "dark_oak_log")

    # wall lanterns flanking the gateway
    st.set(16, 3, -1, "lantern")
    st.set(17, 3, -1, "lantern")

    # gatehouse x=18..25, z=-3..1, walls y=0..2, roof/ceiling above
    st.fill(18, 0, -3, 25, 2, 1, "oak_planks")
    st.fill(18, 0, -3, 25, 0, 1, "cobblestone")
    for (px, pz) in ((18, -3), (25, -3), (18, 1), (25, 1)):
        st.fill(px, 0, pz, px, 4, pz, "dark_oak_log")
    # hollow interior + floor
    st.fill(19, 0, -2, 24, 2, 0, "air")
    st.fill(19, -1, -2, 24, -1, 0, "oak_planks")
    # ceiling, roof, ridge
    st.fill(18, 3, -3, 25, 3, 1, "oak_planks")
    st.fill(18, 4, -3, 25, 4, 1, "spruce_planks")
    st.fill(19, 5, -2, 24, 5, 0, "spruce_planks")
    st.fill(20, 6, -2, 23, 6, 0, "dark_oak_planks")
    # doorway (x=19, 2 high) and window (x=21..22, y=0..2) in the front wall z=1
    st.fill(19, 0, 1, 19, 1, 1, "air")
    # window opens to the floor so a standing watcher's whole torso reads through it (no sill)
    st.fill(21, 0, 1, 22, 2, 1, "air")
    # window frame: posts through y=0..2, lintel at y=3
    st.fill(20, 0, 1, 20, 2, 1, "dark_oak_log")
    st.fill(23, 0, 1, 23, 2, 1, "dark_oak_log")
    st.fill(21, 3, 1, 22, 3, 1, "dark_oak_log")
    # warm interior lantern
    st.set(23, 2, -1, "lantern_hang")

    # street lamps + trees behind the wall
    st.add_lamp(7, 7, lit=True)
    st.add_lamp(27, 7, lit=True)
    st.add_lamp(12, -6, lit=True)
    st.add_trees([2, 20, 30, 36], z=-11, h=9)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    for old in sets_dir.glob("scene-*"):
        old.unlink()

    st_day = Stage(sky="day", fog_near=26, fog_far=96)
    build_gate(st_day)
    Stage.write_variant(sets_dir, "gate-day", st_day.build_voxel("gate-day"), backdrop_seed=17)

    st_night = Stage(sky="night", fog_near=14, fog_far=56,
                     sky_color="#0b1220", fog_color="#0d1522")
    build_gate(st_night)
    Stage.write_variant(sets_dir, "gate-night", st_night.build_voxel("gate-night"), backdrop_seed=17)

    st_sunrise = Stage(sky="sunset", fog_near=28, fog_far=100,
                       sky_color="#f2a56b", fog_color="#f7c79b")
    build_gate(st_sunrise)
    Stage.write_variant(sets_dir, "gate-sunrise", st_sunrise.build_voxel("gate-sunrise"), backdrop_seed=17)

    st_lane, sp_lane = build_organic_village(fog_near=24, fog_far=96, sky="day")
    Stage.write_variant(sets_dir, "lane-day", st_lane.build_voxel("lane-day"), backdrop_seed=19)

    spots = {
        "gate": [14.5, 0.0, 0.55],
        "board": [10.0, 0.0, 0.6],
        "gatehouse": [19.5, 0.0, 2.4],
        "window": [21.6, 0.0, 0.3],
        "bell": [17.0, 0.0, 6.0],
        "lane": [7.0, 0.0, 5.7],
    }
    shot_sets = {
        **{f"{i:02d}": "gate-day" for i in range(1, 16)},
        **{f"{i:02d}": "gate-night" for i in range(16, 28)},
        **{f"{i:02d}": "gate-sunrise" for i in list(range(28, 36)) + [37, 38, 39]},
        "36": "lane-day",
    }
    Stage.write_anchors(sets_dir, "gate-day", [f"{i:02d}" for i in range(1, 40)], spots, shot_sets=shot_sets)
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
