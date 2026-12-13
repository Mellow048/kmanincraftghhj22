#!/usr/bin/env python3
"""Distinct multi-zone sets for `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`.

Uses Stage.add_cavern + Stage.add_house_interior so:
  cave           - organic multi-tier underground creeper cavern (waterfall, lavafall, ores,
                   stalactites, cliff houses recessed into stone, bell tower, mossy square).
  house-int      - unmistakable cozy house interior (left bedroom w/ bed & chest spot, right
                   kitchen w/ lit furnace stove, barrel pantry, oak table, iron plates, chairs, window).
  mouth          - rainy night mountain cave arch overlooking misty stone ledge & forest edge.
  cave-flashback - misty pale twilight flashback at the cave entrance (the First Fall memory).
  mouth-day      - bright sunny morning cave entrance overlooking sunlit pines & mossy threshold steps.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _build_cave(sets_dir: Path) -> dict:
    st = Stage(sky="cave", sky_color="#121622", fog_color="#171d2c", fog_near=14, fog_far=52)
    spots = st.add_cavern(x0=-24, x1=24, z0=-14, z1=6, ceil_y=11, with_village=True)

    # Hero background waterfall (left cliff) & lavafall (right cliff) flanking the bell tower inside wide hero sightlines
    st.fill(-8, 1, -7, -7, 10, -7, "water")
    st.fill(-9, -1, -7, -6, -1, -4, "water")
    st.fill(-9, 0, -8, -6, 1, -8, "stone")
    st.fill(7, 1, -7, 8, 10, -7, "lava")
    st.fill(6, -1, -7, 9, -1, -6, "magma_block")
    st.fill(6, 0, -8, 9, 1, -8, "deepslate")
    st.set(6, 2, -6, "lantern")
    st.set(-6, 2, -5, "lantern")

    # Central cave village bell tower + creeper gate tunnel arch on the east trail
    bell = st.add_clock_tower(-2, z0=-10, h=8)
    # Open stone-arched exit tunnel on the east cavern wall (x=15..19, walk clearance at z=2..4)
    st.fill(15, 0, -2, 16, 4, -2, "stone")
    st.fill(15, 0, 5, 16, 4, 5, "stone")
    st.fill(15, 4, -2, 16, 5, 5, "deepslate")
    st.set(14, 2, -1, "lantern")
    st.set(14, 2, 4, "lantern")

    # Warm town lamps along main plaza promenade (kept north z=-2 so camera lane z>=4 stays open)
    for lx in (-15, -9, -3, 3, 9):
        st.add_lamp(lx, -2, lit=True)

    # Gunpowder crate props depot on left stone veranda (outside kid lane)
    st.set(-14, 0, -1, "barrel")
    st.set(-13, 0, -1, "barrel")

    spots.update({
        "deliver_start": [-12.5, 0.0, 2.2],
        "kid_square": [-2.0, 0.0, 2.5],
        "elder_spot": [2.2, 0.0, 2.4],
        "cat_square": [2.0, 0.0, 2.5],
        "bell": bell["bell_at"],
        "bell_stand": [0.5, 0.0, -3.5],
        "tunnel_exit": [12.5, 0.0, 2.5],
        "mouth_inside": [10.0, 0.0, 2.5],
        "elder_house": spots["right_home"],
        "kid_house": spots["left_home"],
        "clock_pos": bell["clock_at"],
    })
    vd = st.build_voxel("cave")
    Stage.write_variant(sets_dir, "cave", vd, backdrop_seed=51)
    return spots


def _build_house_interior(sets_dir: Path) -> dict:
    st = Stage(sky="cave", sky_color="#1d1410", fog_color="#241914", fog_near=14, fog_far=44)
    spots = st.add_house_interior(cx=0, z0=-5, w=12, d=8, h=5)

    # Cohesive cozy creeper bedroom + kitchen: keep center doorway open at z=4 for escape shot
    spots.update({
        "bed_chest": [-3.0, 0.0, -2.1],
        "kid_bed": [-1.8, 0.0, -1.6],
        "kitchen_kid": [0.8, 0.0, -0.2],
        "kitchen_mum": [4.5, 0.0, -1.5],
        "trap_crate": [4.0, 0.0, 0.8],
        "doorway": [0.0, 0.0, 3.8],
    })
    vd = st.build_voxel("house-int")
    Stage.write_variant(sets_dir, "house-int", vd, backdrop_seed=52)
    return spots


def _build_mouth(sets_dir: Path, set_id: str, sky: str, sky_c: str, fog_c: str, seed: int) -> dict:
    st = Stage(sky=sky, sky_color=sky_c, fog_color=fog_c, fog_near=15, fog_far=56)
    st.set_ground(x0=-26, x1=26, z0=-14, z1=16, top="grass_block", path_z=(1, 4), path_block="cobblestone")
    # Mountain ridge + open cave tunnel entrance on left-center (z=-9..-3)
    for z in range(-12, -2):
        for x in range(-22, 22):
            # Arch opening centered at x=-2..2
            if -2 <= x <= 2 and z >= -8:
                continue
            h_max = max(2, 6 - abs(x) // 4 + (-z - 3) // 2)
            for y in range(0, min(9, h_max)):
                blk = "deepslate" if (x + y + z) % 5 == 0 else ("andesite" if (x * 3 + y) % 4 == 0 else "stone")
                st.set(x, y, z, blk)
    # Vaulted arch bridge RIGHT ABOVE the cave gate (where giant player stands!)
    st.fill(-4, 5, -5, 4, 6, -2, "stone")
    st.fill(-3, 5, -4, 3, 5, -2, "andesite")
    st.fill(-2, 4, -5, 2, 4, -3, "deepslate")
    # Dark interior floor inside tunnel mouth
    st.fill(-3, -1, -10, 3, -1, -2, "deepslate")
    st.set(-3, 2, -2, "lantern")
    st.set(3, 2, -2, "lantern")
    # Rain puddle / mossy step outside cave mouth (for cat rescue & morning fish gift)
    st.fill(-5, -1, 1, -4, -1, 2, "water")
    st.set(-6, -1, 1, "mossy_cobblestone")
    st.set(2, -1, 1, "mossy_cobblestone")
    st.set(6, 0, -1, "lantern")
    # Pine & oak forest bordering mountain flanks (enclosed natural cove around mouth so no void gap appears)
    st.add_trees([-18, -12, -8, 8, 12, 16, 20], z=-8, h=5)
    st.add_trees([-15, -9, 9, 15], z=-11, h=6)
    st.fill(-16, 0, -4, -12, 3, -3, "stone")
    st.fill(12, 0, -4, 16, 3, -3, "andesite")

    vd = st.build_voxel(set_id)
    Stage.write_variant(sets_dir, set_id, vd, backdrop_seed=seed)
    return {
        "gate_top": [0.0, 7.0, -3.5],
        "cat_ledge": [-2.6, 0.0, 2.3],
        "kid_ledge": [1.4, 0.0, 2.3],
        "gate_step": [0.0, 0.0, 1.5],
        "pine_escape": [11.0, 0.0, -4.0],
    }


def build_all() -> None:
    sets_dir = PROJ / "sets"
    cave_spots = _build_cave(sets_dir)
    house_spots = _build_house_interior(sets_dir)
    mouth_spots = _build_mouth(sets_dir, "mouth", "night", "#111829", "#172136", 53)
    _build_mouth(sets_dir, "cave-flashback", "night", "#1d2438", "#273049", 54)
    _build_mouth(sets_dir, "mouth-day", "day", "#78b9ff", "#a9d6ff", 55)

    spots = {
        "cave": cave_spots,
        "house-int": house_spots,
        "mouth": mouth_spots,
        "cave-flashback": mouth_spots,
        "mouth-day": mouth_spots,
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")

    shot_sets = {
        "01": "cave", "02": "cave", "03": "cave",
        "04": "mouth", "05": "mouth", "06": "house-int", "07": "mouth", "08": "mouth",
        "09": "cave", "10": "cave", "11": "cave", "12": "cave", "13": "cave",
        "14": "house-int", "15": "house-int", "16": "house-int", "17": "house-int", "18": "house-int", "19": "house-int",
        "20": "cave", "21": "cave", "22": "cave", "23": "cave", "24": "cave",
        "25": "cave", "26": "cave", "27": "cave",
        "28": "cave-flashback", "29": "cave-flashback",
        "30": "mouth", "31": "mouth", "32": "mouth", "33": "mouth", "34": "mouth-day",
        "35": "cave", "36": "mouth-day",
    }
    Stage.write_anchors(sets_dir, "cave", [f"{i:02d}" for i in range(1, 37)], cave_spots, shot_sets)


if __name__ == "__main__":
    build_all()
