#!/usr/bin/env python3
"""High-contrast Sunlight vs Deep Shade sets for `in-this-town-i-ran-from-the-sun`.

Features unmistakable sunlit golden sand center plaza vs cool dark shaded bands under:
  - Deep bakery porch awning (overhanging roof casting deep shade strip along bakery front)
  - Massive central Shade Oak canopy (-3..+3 wide dense leaf crown)
  - Roofed Stone Well pavilion (+14..+18)
  - Indoor Vampire House doorway/interior (Stage.add_house_interior for cool shelter threshold)
Zones built:
  town-noon   : glaring day sun (hot bright sand center, dark deepslate-trimmed cool shade strips under eaves/canopy)
  town-dawn   : crisp early pale morning rose/cool mist
  town-sunset : warm amber dusk glow by hanging-bucket oak tree
  house-int   : cool vampire family interior peering out glass window toward glaring town outside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _build_town(sets_dir: Path, set_id: str, sky: str, sky_c: str, fog_c: str, seed: int) -> dict:
    st = Stage(sky=sky, sky_color=sky_c, fog_color=fog_c, fog_near=18, fog_far=64)
    # Bright sun-baked plaza center (`sand` path) vs cool mossy/spruce grass verges
    st.set_ground(x0=-32, x1=32, z0=-14, z1=16, top="grass_block", path_z=(2, 6), path_block="sand")

    # 1. Vampire family cottage (left, z0=-8): dark spruce roof with deep 3-block front shadow porch (z=-3..-1)
    vamp_h = st.add_house(-18, z0=-9, w=7, d=6, wall="dark_oak_planks", roof="deepslate_bricks", door="open")
    st.fill(-19, 3, -3, -11, 3, -1, "spruce_slab_bot")
    st.fill(-18, -1, -3, -12, -1, 0, "deepslate_bricks")  # deep cool floor shadow under awning
    st.set(-18, 1, -2, "lantern")

    # 2. Pip's cheerful sunny house next door (center-left, z0=-9)
    pip_h = st.add_house(-9, z0=-9, w=6, d=6, wall="oak_planks", roof="bricks", door="open")
    st.set(-7, 0, -2, "potted_poppy")

    # 3. Busy Bakery with wide dark shaded wall porch & awning (-1..+6)
    bakery = st.add_house(-1, z0=-9, w=7, d=6, wall="bricks", roof="spruce_planks", door="open")
    st.fill(-2, 3, -3, 6, 3, -1, "dark_oak_planks")       # deep overhead awning blocking sun!
    st.fill(-1, -1, -3, 5, -1, 0, "cobbled_deepslate")    # visibly dark cool shade strip vs bright sand at z=2..6!
    st.set(0, 0, -2, "furnace")
    st.set(5, 0, -2, "barrel")

    # 4. Massive central Shade Oak tree (`z=-4` north canopy overhang cooling `x=8..13, z=-4..0`)
    for y in range(0, 5):
        st.set(10, y, -4, "dark_oak_log")
    st.fill(7, 4, -7, 13, 6, -1, "oak_leaves")
    st.fill(8, 7, -6, 12, 7, -2, "oak_leaves")
    st.fill(8, -1, -4, 12, -1, 0, "mossy_cobblestone")   # cool mossy shadow floor under oak canopy
    st.set(10, 3, -2, "lantern")                          # bucket-hanging / warm tree lantern post

    # 5. Old Roofed Stone Well (`x=16..20, z=-5..-1`) casting constant all-day shade inside roof
    st.fill(16, 0, -5, 16, 3, -1, "stone_bricks")
    st.fill(20, 0, -5, 20, 3, -1, "stone_bricks")
    st.fill(17, 0, -5, 19, 0, -5, "stone_bricks")
    st.fill(17, -1, -4, 19, -1, -2, "water")
    st.fill(16, 4, -5, 20, 4, 0, "spruce_planks")        # roofed well awning shading the whole well zone!
    st.fill(16, -1, -1, 20, -1, 1, "cobbled_deepslate")
    st.set(18, 3, -2, "lantern")

    # Subtle golden plaza marker blocks on sun-baked center (`z=4`) where sunburn sparks happen!
    for sx in (-6, 2, 10):
        st.set(sx, -1, 4, "smooth_stone")

    vd = st.build_voxel(set_id)
    Stage.write_variant(sets_dir, set_id, vd, backdrop_seed=seed)
    return {
        "vamp_porch": [-15.0, 0.0, 0.0],
        "vamp_door": [-15.0, 0.0, -2.0],
        "pip_door": [-6.0, 0.0, 0.2],
        "bakery_shade": [2.0, 0.0, -0.2],
        "bakery_sun": [2.0, 0.0, 1.5],
        "tree_shade": [10.0, 0.0, -0.3],
        "well_shade": [18.0, 0.0, 0.2],
        "sun_center": [2.0, 0.0, 4.2],
        "sun_gold": [3.2, 0.0, 4.2],
        "sun_start": [-6.0, 0.0, 3.8],
        "dusk_tree": [10.0, 0.0, 0.2],
        "pip_tree": [11.6, 0.0, 0.5],
        "bucket_hook": [10.0, 2.2, -1.8],
    }


def _build_house_int(sets_dir: Path) -> dict:
    st = Stage(sky="cave", sky_color="#1d1824", fog_color="#251f30", fog_near=14, fog_far=44)
    spots = st.add_house_interior(cx=0, z0=-5, w=12, d=8, h=5)
    vd = st.build_voxel("house-int")
    Stage.write_variant(sets_dir, "house-int", vd, backdrop_seed=64)
    return spots


def build_all() -> None:
    sets_dir = PROJ / "sets"
    town_spots = _build_town(sets_dir, "town-noon", "day", "#84c6ff", "#cce6ff", 61)
    _build_town(sets_dir, "town-dawn", "sunset", "#9fa8cf", "#c7bee0", 62)
    _build_town(sets_dir, "town-sunset", "sunset", "#ff9e58", "#ffc98e", 63)
    house_spots = _build_house_int(sets_dir)

    spots = {
        "town-noon": town_spots,
        "town-dawn": town_spots,
        "town-sunset": town_spots,
        "house-int": house_spots,
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")

    shot_sets = {
        "01": "house-int", "02": "town-noon", "03": "house-int", "04": "town-noon",
        "05": "house-int", "06": "town-noon", "07": "town-dawn",
        "08": "town-noon", "09": "town-noon", "10": "town-noon", "11": "town-noon",
        "12": "town-noon", "13": "town-noon", "14": "town-noon", "15": "town-noon",
        "16": "town-noon", "17": "town-noon", "18": "town-noon", "19": "town-noon", "20": "town-noon",
        "21": "town-noon", "22": "town-noon", "23": "town-noon",
        "24": "town-noon", "25": "town-noon", "26": "town-noon", "27": "town-noon", "28": "town-noon",
        "29": "town-sunset", "30": "town-sunset", "31": "town-sunset", "32": "town-sunset", "33": "town-sunset",
        "34": "town-noon", "35": "town-sunset", "36": "town-sunset",
    }
    Stage.write_anchors(sets_dir, "town-noon", [f"{i:02d}" for i in range(1, 37)], town_spots, shot_sets)


if __name__ == "__main__":
    build_all()
