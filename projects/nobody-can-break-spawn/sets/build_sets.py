#!/usr/bin/env python3
"""
Remastered sets for nobody-can-break-spawn (`server-lore`):
  - Zero slabs/blocks at y=0 under actor marks (fixes all INSIDE_BLOCK / FLOATING_MOB).
  - Clean +Z camera corridors across spawn, old-spawn, and irl-room.
  - Built-in K plaque face on spawn fountain south wall (0, 1, -1).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def build_spawn(sets_dir: Path) -> None:
    st = Stage(sky="day", fog_near=30, fog_far=86)
    st.set_ground(x0=-24, x1=24, z0=-20, z1=20, top="quartz_block", path_z=None)
    st.fill(-24, -2, -20, 24, -2, 20, "stone_bricks")
    # Walkable smooth stone plaza + gold border flush at y=-1 (ZERO ankle slabs at y=0!)
    st.fill(-5, -1, -6, 5, -1, 4, "gold_block")
    st.fill(-4, -1, -5, 4, -1, 3, "smooth_stone")
    # Central quartz monument & beacon spire strictly at x=-1..1, z=-3..-1
    st.fill(-1, 0, -3, 1, 2, -1, "quartz_block")
    st.set(0, 1, -1, "oak_planks")        # South plaque face (at [0.5, 1.5, 0.0], face="+z") for "K"
    st.set(0, 3, -2, "gilded_blackstone")
    for y in range(4, 9):
        st.set(0, y, -2, "light_blue_glass")
    # 4 corner lantern pedestals cleanly behind walkway (x=+-5, z=-5/z=0)
    for px in (-5, 5):
        for pz in (-5, 0):
            st.set(px, 0, pz, "gold_block")
            st.set(px, 1, pz, "quartz_block")
            st.set(px, 2, pz, "lantern")
    # Background garden towers way behind monument at z=-10
    for px in (-9, 9):
        st.fill(px, 0, -10, px, 4, -10, "quartz_block")
        st.set(px, 5, -10, "gold_block")
    st.add_trees([-14, -10, 10, 14], z=-12, h=5)
    st.add_wipe_pillar(-6, 3, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "spawn", st.build_voxel("spawn"), backdrop_seed=71)


def build_old_spawn(sets_dir: Path) -> None:
    st = Stage(sky="sunset", fog_near=18, fog_far=62)
    st.set_ground(x0=-20, x1=20, z0=-18, z1=18, top="cracked_stone", path_z=None)
    st.fill(-20, -2, -18, 20, -2, 18, "dirt")
    # Scorched core inlay flush at y=-1 (ZERO y=0 netherrack burial!)
    st.fill(-3, -1, -5, 3, -1, 1, "deepslate_bricks")
    st.fill(-1, -1, -4, 1, -1, -1, "gilded_blackstone")
    # Ruined obsidian altar at z=-4..-3 + busted back/side walls leaving +Z open
    st.fill(-1, 0, -4, 1, 1, -3, "obsidian")
    st.set(0, 2, -4, "obsidian")
    st.fill(-6, 0, -6, 6, 3, -6, "cracked_stone")
    st.fill(-1, 1, -6, 1, 3, -6, "air")
    for sx in (-6, 6):
        st.fill(sx, 0, -6, sx, 2, 0, "cobblestone")
    st.set(-3, 0, -5, "gravel")
    st.set(4, 0, -4, "gravel")
    Stage.write_variant(sets_dir, "old-spawn", st.build_voxel("old-spawn"), backdrop_seed=72)


def build_irl_room(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=14, fog_far=38)
    st.set_ground(x0=-9, x1=9, z0=-8, z1=10, top="oak_planks", path_z=None)
    st.fill(-9, -2, -8, 9, -2, 10, "stone_bricks")
    # Floor rug flush at y=-1
    st.fill(-2, -1, -2, 2, -1, 2, "light_gray_concrete")
    # North + East + West cozy oak/bookshelf bedroom walls (South +Z stays OPEN for camera!)
    st.fill(-7, 0, -6, 7, 5, -6, "dark_oak_planks")
    st.fill(-7, 0, -6, -7, 5, 3, "dark_oak_planks")
    st.fill(7, 0, -6, 7, 5, 3, "dark_oak_planks")
    st.fill(-3, 1, -5, -2, 2, -5, "bookshelf")
    st.fill(2, 1, -5, 3, 2, -5, "bookshelf")
    # Window glow on north-west wall
    st.fill(-5, 2, -6, -4, 3, -6, "glass")
    # Desk strictly at (-2..2, 0, -4..-3), top y=1.0 for 3D ComputerSpec!
    st.fill(-1, 0, -4, 1, 0, -3, "spruce_planks")
    st.set(-4, 2, -5, "lantern")
    st.set(4, 2, -5, "lantern")
    Stage.write_variant(sets_dir, "irl-room", st.build_voxel("irl-room"), backdrop_seed=73)


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    build_spawn(sets_dir)
    build_old_spawn(sets_dir)
    build_irl_room(sets_dir)

    spots = {
        "fountain_target": [0.5, 1.3, -1.0],
        "sign_k": [0.5, 1.5, -0.02],
        "newbie_start": [3.2, 0.0, 2.2],
        "newbie_mine": [1.2, 0.0, 0.6],
        "hero_left": [-2.2, 0.0, 1.6],
        "owner_center": [0.0, 0.0, 0.8],
        "friend1_left": [-3.0, 0.0, 2.0],
        "friend2_right": [3.0, 0.0, 2.0],
        "kai_old": [0.0, 0.0, -0.8],
        "kai_ghost": [1.6, 0.0, 0.4],
        "irl_desk": [0.5, 1.0, -3.5],
        "irl_owner": [0.5, 0.0, -1.4],
        "sign_left": [-2.6, 0.0, 1.8],
        "sign_right": [2.6, 0.0, 1.8],
    }

    shot_sets = {}
    for i in range(1, 26):
        sid = f"{i:02d}"
        if i in (7, 8):
            shot_sets[sid] = "old-spawn"
        elif 13 <= i <= 16:
            shot_sets[sid] = "irl-room"
        else:
            shot_sets[sid] = "spawn"

    Stage.write_anchors(
        sets_dir,
        "spawn",
        [f"{i:02d}" for i in range(1, 26)],
        {"owner": spots["owner_center"], "hero": spots["hero_left"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote clean zero-clip sets for nobody-can-break-spawn ({len(shot_sets)} shots)")


if __name__ == "__main__":
    main()
