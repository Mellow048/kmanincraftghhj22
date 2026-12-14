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
    """Spacious 26x14x6 creeper house interior (bedroom x=-11..-5 | kitchen x=5..11, 16m span = 2 zones)."""
    st = Stage(sky="cave", sky_color="#1d1410", fog_color="#241914", fog_near=14, fog_far=46)
    # Continuous ground collar + stone subfloor (`y=-2`) prevents procedural backdrop leaks inside interior
    st.fill(-18, -1, -10, 18, -1, 12, "stone")
    st.fill(-13, -2, -6, 13, -2, 6, "cobblestone")
    # Dark-oak floor + bedroom red rug (`x=-10..-7`) & kitchen dining mat (`x=5..9`)
    st.fill(-12, -1, -5, 12, -1, 5, "dark_oak_planks")
    st.fill(-10, -1, -4, -7, -1, -1, "red_wool")
    st.fill(-9, -1, -3, -8, -1, -2, "white_wool")
    st.fill(5, -1, -3, 9, -1, 1, "oak_planks")
    # Perimeter walls (y=0..5) + roof (y=6) + open front doorway (`x=-1..1, y=0..2, z=6`) leading to cave tunnel
    st.fill(-13, 0, -6, 13, 5, -6, "spruce_planks")
    st.fill(-13, 0, -5, -13, 5, 6, "spruce_planks")
    st.fill(13, 0, -5, 13, 5, 6, "spruce_planks")
    st.fill(-13, 0, 6, 13, 5, 6, "spruce_planks")
    st.fill(-13, 0, -6, 13, 0, -6, "oak_planks")
    st.fill(-13, 6, -6, 13, 6, 6, "dark_oak_planks")
    for lx in (-13, -5, 5, 13):
        st.fill(lx, 0, -6, lx, 5, -6, "oak_log")
    # Clear cave doorway opening (`x=-1..1, z=6`) + exterior dark cave landing
    st.fill(-1, 0, 6, 1, 2, 6, "air")
    st.set(-2, 1, 6, "glass")
    st.set(2, 1, 6, "glass")
    st.set(-2, 2, 7, "lantern")
    st.set(2, 2, 7, "lantern")
    # Bedroom West Wing (x = -12..-6): Bed (`-11..-10, -4`), Pillow, Lanterns & Shelf
    st.set(-11, 0, -4, "white_wool")
    st.set(-10, 0, -4, "red_wool")
    st.set(-12, 0, -4, "bookshelf")
    st.set(-12, 1, -4, "lantern")
    st.set(-7, 4, -3, "lantern")
    # Kitchen East Wing (x = 5..12): Lit Stove (`furnace` at 11,-4), Pantry Barrels (`10..11, 2`), Oak Table (`6..8, -2`)
    st.fill(6, 0, -2, 8, 0, -2, "oak_slab_top")
    st.set(6, 0, -1, "oak_stairs_n")
    st.set(8, 0, -1, "oak_stairs_n")
    st.set(11, 0, -4, "furnace")
    st.set(10, 0, -4, "crafting_table")
    st.set(11, 1, -4, "lantern")
    st.set(11, 0, 2, "barrel")
    st.set(11, 1, 2, "barrel")
    st.set(10, 2, 2, "lantern")
    st.set(0, 4, 0, "lantern")
    st.set(7, 4, 0, "lantern")

    spots = {
        "bed_chest": [-9.2, 0.0, -2.5],
        "kid_bed": [-8.2, 0.0, -2.0],
        "kitchen_kid": [6.0, 0.0, -0.5],
        "kitchen_mum": [8.4, 0.0, -0.6],
        "trap_crate": [9.4, 0.0, 1.4],
        "doorway": [0.0, 0.0, 4.5],
    }
    vd = st.build_voxel("house-int")
    Stage.write_variant(sets_dir, "house-int", vd, backdrop_seed=52)
    return spots


def _build_mouth(sets_dir: Path, set_id: str, sky: str, sky_c: str, fog_c: str, seed: int) -> dict:
    """Organic terraced cave arch & rocky mountain hillside matching real Minecraft cave architecture."""
    st = Stage(sky=sky, sky_color=sky_c, fog_color=fog_c, fog_near=15, fog_far=58)
    st.set_ground(x0=-26, x1=26, z0=-16, z1=16, top="grass_block", path_z=(1, 4), path_block="cobblestone")
    # Tiered asymmetric rocky mountainside behind & around curved tunnel mouth (no flat rectangular box!)
    for z in range(-14, 0):
        for x in range(-22, 22):
            # Curved arched cave tunnel (`x=-3..3`, higher in center, stepping smoothly inward)
            arch_r = abs(x) - 0.35 * max(0, z + 6)
            if abs(x) <= 3 and z >= -10:
                continue
            dist_c = max(0, abs(x) - 3)
            depth = max(0, -1 - z)
            jitter = ((x * 7 + z * 11) % 3) - 1
            slope = max(1, min(9, int(2 + depth * 0.55 - dist_c * 0.18 + jitter * 0.6)))
            if abs(x) <= 6 and -5 <= z <= -2:
                slope = max(slope, 5 - (abs(x) // 3))
            for y in range(0, slope):
                blk = (
                    "mossy_cobblestone" if (y == slope - 1 and z >= -3 and (x + z) % 2 == 0)
                    else ("deepslate" if (x + y + z) % 5 == 0
                          else ("andesite" if (x * 3 + y) % 4 == 0 else "stone"))
                )
                st.set(x, y, z, blk)
    # Stepped natural rock arch & hanging cave stalactite teeth (`playerkid` stands cleanly on terrace y=6, z=-3!)
    for x in range(-4, 5):
        h0 = 5 if abs(x) <= 2 else 4
        for y in range(h0, 6):
            for z in (-5, -4, -3):
                st.set(x, y, z, "stone" if (x + z) % 2 else "andesite")
        if abs(x) <= 2 and (x % 2 == 0):
            st.set(x, h0 - 1, -2, "cobblestone")
    # Clear mossy ridge platform (`x=-2..2, y=5, z=-4..-2`) so giant player boots rest flat & full-body visible!
    st.fill(-2, 5, -4, 2, 5, -2, "mossy_cobblestone")
    # Cascading narrow waterfall beside left rocky cliff down into mossy spring pool (`matching cave ref pics!`)
    for y in range(0, 7):
        st.set(-7, y, -3, "stone")
        st.set(-7, y, -2, "water")
    st.fill(-8, -1, -2, -6, -1, 1, "water")
    st.fill(-9, -1, -1, -5, -1, 2, "moss_block")
    # Dark interior floor inside tunnel mouth + warm arch lanterns
    st.fill(-3, -1, -12, 3, -1, -1, "deepslate")
    st.set(-4, 2, -1, "lantern")
    st.set(4, 2, -1, "lantern")
    st.set(-4, -1, 1, "mossy_cobblestone")
    st.set(3, -1, 1, "mossy_cobblestone")
    st.set(7, 0, -1, "lantern")
    # Pine & oak forest bordering mountain flanks (enclosed cove)
    st.add_trees([-18, -12, 9, 14, 19], z=-8, h=5)
    st.add_trees([-15, -10, 11, 16], z=-12, h=6)

    vd = st.build_voxel(set_id)
    Stage.write_variant(sets_dir, set_id, vd, backdrop_seed=seed)
    return {
        "gate_top": [0.0, 6.0, -3.2],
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
