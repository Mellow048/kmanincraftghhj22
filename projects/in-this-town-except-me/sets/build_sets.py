#!/usr/bin/env python3
"""
Remastered zero-clip sets for `in-this-town-except-me` (`in-this-town`):
  - village-day & village-night built strictly around open +Z cobblestone plaza.
  - Mum, Farmer, Cleric, Kids, Golem, Pillagers all have clear walkable y=0.0 spots (ZERO INSIDE_BLOCK).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def build_village_base(sky: str, fog_near: int, fog_far: int, night_raid: bool = False) -> Stage:
    st = Stage(sky=sky, fog_near=fog_near, fog_far=fog_far)
    st.set_ground(x0=-24, x1=24, z0=-18, z1=26, path_z=(-1, 9), path_block="cobblestone")
    # Vertical cobblestone central avenue at x=-2..2
    st.fill(-2, -1, -14, 2, -1, 22, "cobblestone")
    if night_raid:
        st.fill(-1, -1, 2, 1, -1, 10, "cracked_stone")
    # Central plaza inlay flush at y=-1 (no ankle slabs at y=0!)
    st.fill(-3, -1, 2, 3, -1, 8, "stone_bricks")

    # Kid's cottage on left (x=-12..-6, z=0..6 -> door facing east onto x=-5 plaza!)
    st.fill(-12, -1, 0, -6, -1, 6, "oak_planks")
    for y in range(0, 4):
        blk = "cobblestone" if y == 0 else "oak_planks"
        for z in range(0, 7):
            st.set(-12, y, z, blk)
            st.set(-6, y, z, blk)
        for x in range(-12, -5):
            st.set(x, y, 0, blk)
            st.set(x, y, 6, blk)
    st.fill(-13, 4, -1, -5, 4, 7, "spruce_planks")
    st.pop(-6, 0, 3)
    st.pop(-6, 1, 3)
    st.set(-6, 1, 5, "glass")
    st.set(-6, 2, 5, "glass")
    st.set(-5, 2, 2, "lantern")

    # Neighbor cottage on right (x=6..12, z=0..6)
    st.fill(6, -1, 0, 12, -1, 6, "oak_planks")
    for y in range(0, 4):
        blk = "cobblestone" if y == 0 else "oak_planks"
        for z in range(0, 7):
            st.set(6, y, z, blk)
            st.set(12, y, z, blk)
        for x in range(6, 13):
            st.set(x, y, 0, blk)
            st.set(x, y, 6, blk)
    st.fill(5, 4, -1, 13, 4, 7, "spruce_planks")
    st.pop(6, 0, 3)
    st.pop(6, 1, 3)
    st.set(6, 1, 4, "glass")
    st.set(6, 2, 4, "glass")
    st.set(5, 2, 2, "lantern")

    # Background Wheat Field (east z=-8..-4) & Library Stall (west z=-8..-4)
    st.fill(5, -1, -8, 10, -1, -4, "dirt")
    st.set(5, 0, -4, "gold_block")
    st.set(10, 0, -4, "gold_block")
    st.fill(-10, 0, -7, -6, 2, -5, "bookshelf")
    st.set(-8, 3, -5, "lantern")
    st.add_trees([-15, -10, 10, 15], z=-11, h=5)

    # Clear lamps at x=+-5, z=-1 (away from walkable avenue x=-4..4!)
    st.add_lamp(-5, -1, lit=True)
    st.add_lamp(5, -1, lit=True)
    st.add_lamp(-5, 9, lit=True)
    st.add_lamp(5, 9, lit=True)
    if night_raid:
        # Shattered window gaps on raid night
        st.pop(6, 1, 4)
        st.pop(6, 2, 4)
    return st


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)

    st_day = build_village_base("day", 30, 82, night_raid=False)
    v_day = st_day.build_voxel("village-day")
    v_day["mobs"] = [
        {"id": "farmer", "mob": "villager", "overlays": ["type/plains", "profession/farmer"], "at": [4.2, 0.0, -2.5], "facing": 0, "action": "idle"},
        {"id": "cleric", "mob": "villager", "overlays": ["type/plains", "profession/cleric"], "at": [-4.5, 0.0, -2.5], "facing": 0, "action": "idle"},
    ]
    Stage.write_variant(sets_dir, "village-day", v_day, backdrop_seed=81)

    st_night = build_village_base("night", 24, 68, night_raid=True)
    v_night = st_night.build_voxel("village-night")
    Stage.write_variant(sets_dir, "village-night", v_night, backdrop_seed=82)

    spots = {
        "kid_street": [-0.8, 0.0, 3.0],
        "golem_plaza": [1.2, 0.0, 4.6],
        "kid_window": [-4.2, 0.0, 4.6],
        "mum_door": [-4.8, 0.0, 3.0],
        "elder_spot": [-2.2, 0.0, 1.4],
        "farmer_spot": [4.2, 0.0, -2.5],
        "cleric_spot": [-4.5, 0.0, -2.5],
        "k1_spot": [2.4, 0.0, 2.2],
        "k2_spot": [-2.4, 0.0, 1.8],
        "k3_spot": [3.2, 0.0, 3.8],
        "pill1_start": [-1.4, 0.0, 11.5],
        "pill2_start": [2.2, 0.0, 12.0],
    }

    shot_sets = {f"{i:02d}": ("village-day" if i <= 20 else "village-night") for i in range(1, 33)}
    Stage.write_anchors(
        sets_dir,
        "village-day",
        [f"{i:02d}" for i in range(1, 33)],
        {"kid": spots["kid_street"], "golem": spots["golem_plaza"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote zero-clip village-day/village-night sets for in-this-town-except-me ({len(shot_sets)} shots)")


if __name__ == "__main__":
    main()
