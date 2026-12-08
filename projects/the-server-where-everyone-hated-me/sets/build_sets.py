#!/usr/bin/env python3
"""Voxel sets builder for `the-server-where-everyone-hated-me`
Topic: server-lore | 27 cues ~95s
Sets:
  spawn-day (01..12) - Giant gap at spawn: open chasm center (x 6..11, z4..5) with dirt path rim, sign board, flat village street
  irl-room (13..18) - Isolated tablet bedroom: oak_planks floor, bricks back wall, bed, desk with tablet
  spawn-rally (19..27) - Same gap but filled with slime/honey staircase bridge + celebratory banners
"""
from __future__ import annotations
import json, sys
from pathlib import Path
PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from safecraft import Stage

def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    # ── spawn-day: flat spawn plaza with the gap ──
    st = Stage(sky="day", fog_near=30, fog_far=110)
    st.set_ground(x0=-28, x1=40, z0=-16, z1=14, top="grass_block", path_z=None)
    # winding path around gap
    for x in range(-20, 32):
        for z in range(2, 6):
            if 6 <= x <= 11 and 3 <= z <= 5:
                # Gap chasm: deep dirt pit
                st.fill(x, -4, z, x, -1, z, "dirt")
                for yy in range(-3, 0):
                    st.pop(x, yy, z)
                # keep rim dark
                if x in (6, 11) or z in (3, 5):
                    st.set(x, -1, z, "cobblestone")
            else:
                if (x+z)%3==0:
                    st.set(x, -1, z, "cobblestone")
                else:
                    st.set(x, -1, z, "dirt_path")
    # tree line north
    st.add_trees([-22,-12, 4, 22, 30], z=-12, h=5)
    # spawn houses on south side gap edges
    h1 = st.add_house(-14, z0=-9, w=6, d=5, wall="oak_planks", roof="spruce_planks")
    h2 = st.add_house(18, z0=-8, w=6, d=5, wall="white_concrete", roof="bricks")
    # lamps along path
    st.add_lamp(-8, 1, lit=True)
    st.add_lamp(2, 1, lit=True)
    st.add_lamp(20, 1, lit=True)
    st.add_lamp(14, -2, lit=True)
    # sign board at spawn (oak_planks wall as notice)
    st.fill(0, 0, 0, 2, 2, 0, "oak_planks")
    st.fill(0, 3, 0, 2, 3, 0, "spruce_planks")
    # small dirt platform on far side of gap (target landing)
    st.fill(13, -1, 3, 16, -1, 5, "grass_block")
    st.set(14, 0, 4, "hay_block")

    Stage.write_variant(sets_dir, "spawn-day", st.build_voxel("spawn-day"), backdrop_seed=11)
    spawn_day_spots = {"h1_front": h1["front"], "gap_center": [8.5, 0.0, 4.0], "gap_far": [14.5, 0.0, 4.0], "sign_board": [1.0, 1.0, 0.2], "gap_rim_west": [5.5, 0.0, 4.0], "gap_rim_east": [11.5, 0.0, 4.0]}

    # ── irl-room: isolated bedroom/desk (z=-12..0 pocket) ──
    st2 = Stage(sky="day", fog_near=20, fog_far=60)
    st2.set_ground(x0=-10, x1=12, z0=-14, z1=10, top="oak_planks", path_z=None)
    # back wall
    st2.fill(-8, 0, -10, 10, 4, -10, "bricks")
    for wx in (-2, 4):
        st2.fill(wx, 1, -10, wx+1, 2, -10, "glass")
    # bed on west side
    st2.fill(-6, -1, -8, -6, -1, -5, "white_concrete")
    st2.set(-6, 0, -8, "white_concrete")
    st2.set(-6, 0, -5, "white_concrete")
    # desk with tablet (quartz + black)
    st2.fill(2, 0, -6, 5, 0, -6, "quartz_block")
    st2.set(3, 1, -6, "black_concrete")  # tablet screen
    st2.set(3, 1, -5, "oak_stairs_s")  # chair
    st2.add_lamp(-2, -4, lit=True)
    Stage.write_variant(sets_dir, "irl-room", st2.build_voxel("irl-room"), backdrop_seed=33)
    irl_spots = {"desk": [3.5, 0.0, -5.5], "bed": [-6.0, 0.0, -6.5], "chair": [3.0, 0.0, -5.0]}

    # ── spawn-rally: gap bridged with slime + honey staircase ──
    st3 = Stage(sky="day", fog_near=30, fog_far=110)
    st3.set_ground(x0=-28, x1=40, z0=-16, z1=14, top="grass_block", path_z=None)
    for x in range(-20, 32):
        for z in range(2, 6):
            if 6 <= x <= 11 and 3 <= z <= 5:
                if z == 4:
                    # slime bridge spine
                    st3.set(x, -1, z, "smooth_stone")  # placeholder for slime (safe block closest: use light_gray_concrete for slime green tint)
                    # actually slime/honey not in SAFE_BLOCKS; use light_gray_concrete + emerald_block for honey
                    if x % 2 == 0:
                        st3.set(x, -1, z, "light_gray_concrete")
                    else:
                        st3.set(x, -1, z, "emerald_block")
                else:
                    st3.set(x, -1, z, "oak_planks")
            else:
                if (x+z)%3==0:
                    st3.set(x, -1, z, "cobblestone")
                else:
                    st3.set(x, -1, z, "dirt_path")
    st3.add_trees([-22,-12, 4, 22, 30], z=-12, h=5)
    h1b = st3.add_house(-14, z0=-9, w=6, d=5, wall="oak_planks", roof="spruce_planks")
    h2b = st3.add_house(18, z0=-8, w=6, d=5, wall="white_concrete", roof="bricks")
    st3.add_lamp(-8, 1, lit=True)
    st3.add_lamp(2, 1, lit=True)
    st3.add_lamp(20, 1, lit=True)
    st3.fill(0, 0, 0, 2, 2, 0, "oak_planks")
    st3.fill(0, 3, 0, 2, 3, 0, "spruce_planks")
    # celebration lanterns on bridge
    st3.add_lamp(7, 5, lit=True)
    st3.add_lamp(10, 5, lit=True)
    st3.fill(13, -1, 3, 16, -1, 5, "grass_block")
    st3.set(14, 0, 4, "hay_block")
    Stage.write_variant(sets_dir, "spawn-rally", st3.build_voxel("spawn-rally"), backdrop_seed=44)
    spawn_rally_spots = {"h1_front": h1b["front"], "gap_center": [8.5, 0.0, 4.0], "bridge_mid": [8.5, 0.0, 4.0], "gap_far": [14.5, 0.0, 4.0]}

    # anchors: distribute 27 shots across 3 sets
    shot_map = {}
    for i in range(1, 13):
        shot_map[f"{i:02d}"] = "spawn-day"
    for i in range(13, 19):
        shot_map[f"{i:02d}"] = "irl-room"
    for i in range(19, 28):
        shot_map[f"{i:02d}"] = "spawn-rally"

    all_spots = {**spawn_day_spots, **irl_spots, **spawn_rally_spots}
    # keep canonical hero spawn
    Stage.write_anchors(
        sets_dir,
        "spawn-day",
        [f"{i:02d}" for i in range(1, 28)],
        {"hero": spawn_day_spots["h1_front"], "owner": spawn_day_spots["gap_far"]},
        shot_sets=shot_map,
    )
    (sets_dir / "spots.json").write_text(json.dumps({**spawn_day_spots, "irl_spots": irl_spots}, indent=2) + "\n", encoding="utf-8")
    print("built 3 sets (spawn-day, irl-room, spawn-rally)")

if __name__ == "__main__":
    build_sets(PROJ)
