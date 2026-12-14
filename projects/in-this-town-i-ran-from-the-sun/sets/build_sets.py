#!/usr/bin/env python3
"""Organic multi-lane village & detailed interior sets for `in-this-town-i-ran-from-the-sun`.

Sets built:
  - house-int         : Vampire family cottage interior (Kid's bedroom w/ paper+poppy desk,
                        Mom's room, kitchen table+books, working cauldron+spout sink, openable
                        front door opening onto a real sunlit village courtyard outside)
  - village-day       : Organic L/plaza town square (NW cottage shade porch, N bakery awning,
                        E colorful market stalls + Wandering Trader space, SW/S cottages,
                        central well plaza, E dark forest outskirts) — NO straight-line town!
  - village-night     : Same organic town under starlit indigo night + warm lanterns + dark forest
  - village-dawn      : Same town in crisp golden-orange sunrise glow
  - village-umbrellas : Same town next day with vibrant colorful sun umbrellas & shade canopies
                        spanning every path so Mom & Vampire Kid can safely walk outside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_wool_bed(st: Stage, x: int, z: int, blanket: str = "red_wool", facing_east: bool = True) -> None:
    """Cozy voxel bed with wooden frame + white pillow + colored wool blanket (clear surrounding lane)."""
    dx = 1 if facing_east else 0
    dz = 0 if facing_east else 1
    st.set(x, 0, z, "white_wool")
    st.set(x + dx, 0, z + dz, blanket)


def _add_umbrella(st: Stage, cx: int, cz: int, color: str, pole_h: int = 4) -> None:
    """Build a cheerful wide colorful wool sun umbrella on a slim lightning-rod shaft (cam-safe y=5 canopy)."""
    for y in range(0, pole_h + 1):
        st.set(cx, y, cz, "lightning_rod")
    for dx in range(-2, 3):
        for dz in range(-2, 3):
            if abs(dx) == 2 and abs(dz) == 2:
                continue
            blk = "white_wool" if (abs(dx) + abs(dz)) % 2 == 1 and max(abs(dx), abs(dz)) <= 1 else color
            st.set(cx + dx, pole_h + 1, cz + dz, blk)
    st.set(cx, pole_h + 2, cz, color)


def _build_cottage_box(st: Stage, x0: int, z0: int, w: int, d: int, wall: str, roof: str, door_face: str = "north") -> None:
    """Organic courtyard/south-side village cottage facing into the central square (zero straight-line lock)."""
    x1, z1 = x0 + w - 1, z0 + d - 1
    st.fill(x0, 0, z0, x1, 2, z1, wall)
    st.fill(x0 + 1, 0, z0 + 1, x1 - 1, 2, z1 - 1, "air")
    st.fill(x0 - 1, 3, z0 - 1, x1 + 1, 3, z1 + 1, roof)
    st.fill(x0, 4, z0, x1, 4, z1, roof)
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    if door_face == "north":
        st.fill(cx, 0, z0, cx, 1, z0, "air")
        st.set(cx - 1, 1, z0, "glass")
        st.set(cx + 1, 1, z0, "glass")
    elif door_face == "south":
        st.fill(cx, 0, z1, cx, 1, z1, "air")
        st.set(cx - 1, 1, z1, "glass")
        st.set(cx + 1, 1, z1, "glass")
    elif door_face == "west":
        st.fill(x0, 0, cz, x0, 1, cz, "air")
        st.set(x0, 1, cz - 1, "glass")
    else:
        st.fill(x1, 0, cz, x1, 1, cz, "air")


def _build_house_int(sets_dir: Path) -> dict:
    """Spacious 33x22x8 dark-oak vampire cottage + sunlit exterior courtyard beyond doorway (z >= 11).
    Generous ceiling (y=8) & wide interior depth (z=-12..9) keep all interior/two-shot cameras obstacle-free.
    Subfloor stone (`y=-2`) + outer grass collar (`-22..22, -18..28`) keep procedural backdrop hills outside!
    """
    st = Stage(sky="day", sky_color="#8cc9ff", fog_color="#cfe9ff", fog_near=20, fog_far=72)
    # Continuous ground collar around entire house + courtyard so backdropLand never leaks hills inside
    st.fill(-22, -1, -18, 22, -1, 28, "grass_block")
    st.fill(-17, -2, -13, 17, -2, 10, "cobblestone")
    # Dark-oak cottage floor + warm oak trim & woven room rugs
    st.fill(-16, -1, -12, 16, -1, 9, "dark_oak_planks")
    st.fill(-3, -1, -4, 3, -1, 1, "red_wool")
    st.fill(-2, -1, -3, 2, -1, 0, "white_wool")
    st.fill(-15, -1, -11, -11, -1, -9, "red_wool")
    st.fill(7, -1, -9, 11, -1, -5, "purple_wool")
    # Sunlit exterior courtyard outside front door (z = 10..28)
    st.fill(-6, -1, 10, 6, -1, 22, "cobblestone")
    st.fill(-4, -1, 12, 4, -1, 19, "smooth_stone")
    st.fill(-2, -1, 10, 2, -1, 11, "oak_planks")
    # Neighbor houses & tree pushed far back across courtyard (z=22..28) leaving z=10..21 clear!
    _build_cottage_box(st, 9, z0=22, w=7, d=6, wall="oak_planks", roof="bricks", door_face="north")
    _build_cottage_box(st, -16, z0=22, w=7, d=6, wall="bricks", roof="spruce_planks", door_face="north")
    for ty in range(0, 4):
        st.set(-8, ty, 22, "oak_log")
    st.fill(-10, 4, 20, -6, 5, 24, "oak_leaves")

    # Walls (y=0..7) & roof (y=8) over spacious interior w/ oak timber framing & wainscot
    st.fill(-17, 0, -13, 17, 7, -13, "spruce_planks")
    st.fill(-17, 0, -13, 17, 0, -13, "oak_planks")
    st.fill(-17, 0, -12, -17, 7, 10, "spruce_planks")
    st.fill(-17, 0, -12, -17, 0, 10, "oak_planks")
    st.fill(17, 0, -12, 17, 7, 10, "spruce_planks")
    st.fill(17, 0, -12, 17, 0, 10, "oak_planks")
    st.fill(-17, 0, 10, 17, 7, 10, "spruce_planks")
    st.fill(-17, 0, 10, 17, 0, 10, "oak_planks")
    st.fill(-17, 8, -13, 17, 8, 10, "dark_oak_planks")
    for lx in (-17, -9, 9, 17):
        st.fill(lx, 0, -13, lx, 7, -13, "oak_log")
    for lx in (-17, 17):
        st.fill(lx, 0, -3, lx, 7, -3, "oak_log")
        st.fill(lx, 0, 10, lx, 7, 10, "oak_log")
    # Cozy living-room back-wall bookcase hearth against north wall (z=-12)
    st.fill(-3, 0, -12, 3, 1, -12, "bookshelf")
    st.set(-3, 2, -12, "lantern")
    st.set(3, 2, -12, "lantern")
    st.set(0, 2, -12, "potted_poppy")
    # Floor-to-ceiling clear glass veranda windows flanking openable front doorway (`[0, 0..1, 10]`)
    st.fill(-8, 0, 10, -1, 3, 10, "glass")
    st.fill(1, 0, 10, 8, 3, 10, "glass")
    st.fill(-9, 0, 10, -9, 3, 10, "oak_log")
    st.fill(9, 0, 10, 9, 3, 10, "oak_log")
    st.fill(0, 2, 10, 0, 3, 10, "glass")
    st.set(0, 0, 10, "oak_door_lower")
    st.set(0, 1, 10, "oak_door_upper")

    # Kid's Bedroom (x = -16..-9, z = -12..-9): Bed + Desk + Lantern (free walkway z=-9..8)
    _add_wool_bed(st, -15, -12, blanket="red_wool", facing_east=True)
    st.set(-16, 3, -12, "lantern")
    # Kid's Desk at [-12..-11, 0, -12] (tabletop y = 1.0)
    st.set(-12, 0, -12, "oak_slab_top")
    st.set(-11, 0, -12, "oak_slab_top")
    st.set(-10, 0, -12, "bookshelf")
    st.set(-10, 1, -12, "potted_poppy")

    # Mom's Bedroom (x = 8..13, z = -11..-8): Bed + Bookshelf + Lantern
    _add_wool_bed(st, 8, -8, blanket="purple_wool", facing_east=True)
    st.set(11, 0, -9, "bookshelf")
    st.set(11, 1, -9, "lantern")

    # Kitchen Zone flush against front-right wall (`z = 9`, freeing z = -10..8 completely!)
    st.fill(7, 0, 9, 8, 0, 9, "oak_slab_top")
    st.set(7, 1, 9, "lantern")
    st.set(10, 0, 9, "cobblestone")
    st.set(11, 0, 9, "water_cauldron")
    st.set(11, 1, 9, "faucet_hook")
    st.set(-11, 7, -8, "lantern")
    st.set(0, 7, 0, "lantern")
    st.set(9, 7, 5, "lantern")
    st.set(9, 7, -7, "lantern")

    vd = st.build_voxel("house-int")
    Stage.write_variant(sets_dir, "house-int", vd, backdrop_seed=71)
    return {
        "kid_hall": [-0.9, 0.0, -2.0],
        "mom_hall": [0.8, 0.0, -2.0],
        "kid_desk": [-11.5, 0.0, -10.2],
        "kid_bed": [-13.5, 0.0, -9.8],
        "desk_paper": [-11.7, 1.03, -11.6],
        "desk_poppy1": [-11.1, 1.03, -11.6],
        "desk_poppy2": [-10.5, 1.03, -11.6],
        "mom_room": [10.0, 0.0, -8.5],
        "door_in": [-0.3, 0.0, 8.4],
        "door_peek": [0.0, 0.0, 9.6],
        "window_kid": [-5.0, 0.0, 8.4],
        "courtyard_golem": [1.8, 0.0, 15.0],
        "courtyard_v1": [-2.8, 0.0, 14.8],
        "courtyard_v2": [-0.6, 0.0, 15.6],
        "kitchen_table": [7.2, 0.0, 7.2],
        "kitchen_book": [8.2, 1.03, 9.0],
        "kitchen_sink": [10.8, 0.0, 7.2],
        "kitchen_faucet": [11.0, 1.38, 8.9],
    }


def _build_village(sets_dir: Path, set_id: str, sky: str, sky_c: str, fog_c: str,
                   seed: int, umbrellas: bool = False) -> dict:
    """Sprawling organic L/Plaza Village (NO straight line): NW Home, N Bakery, E Market, Plaza, S Cottages."""
    st = Stage(sky=sky, sky_color=sky_c, fog_color=fog_c, fog_near=20, fog_far=72)
    st.set_ground(x0=-28, x1=28, z0=-24, z1=28, top="grass_block")

    # Winding Plaza & Cross-Streets (`smooth_stone` plaza + `cobblestone` connecting lanes)
    st.fill(-8, -1, -7, 8, -1, 7, "smooth_stone")
    st.fill(-17, -1, -11, -7, -1, -5, "cobblestone")  # NW Home -> Plaza lane
    st.fill(-2, -1, -15, 2, -1, -7, "cobblestone")    # N Bakery -> Plaza lane
    st.fill(8, -1, -5, 19, -1, 3, "cobblestone")      # Plaza -> E Market Square
    st.fill(-14, -1, 7, 3, -1, 15, "cobblestone")     # Plaza -> S Cottages

    # 1. NW Vampire Cottage Exterior (porch overhang raised to y=4, tucked cleanly at x=-19..-13, z=-18..-13)
    st.add_house(-19, z0=-18, w=7, d=6, wall="dark_oak_planks", roof="spruce_planks", door="open")
    st.fill(-19, 4, -12, -12, 4, -9, "dark_oak_slab_top")
    st.fill(-19, -1, -12, -13, -1, -9, "deepslate_bricks")
    st.set(-16, 0, -12, "oak_door_lower")
    st.set(-16, 1, -12, "oak_door_upper")
    st.set(-19, 3, -9, "lantern")
    st.set(-12, 3, -9, "lantern")

    # 2. North Shaded Bakery & Colonnade Awning (`x=-4..4, z=-21..-16`, shaded walk z=-15..-13)
    st.add_house(-4, z0=-21, w=8, d=6, wall="bricks", roof="dark_oak_planks", door="open")
    st.fill(-5, 4, -15, 4, 4, -13, "spruce_planks")
    st.fill(-4, -1, -15, 3, -1, -13, "cobbled_deepslate")
    st.set(-4, 0, -15, "barrel")
    st.set(3, 0, -15, "furnace")
    st.set(-1, 2, -15, "lantern")

    # 3. East Market Stalls flanking wide East Avenue (`z=-11..-8` North & `z=5..8` South -> `z=-6..4` completely clear!)
    for z0, c1, c2 in [(-12, "red_wool", "white_wool"), (5, "orange_wool", "yellow_wool")]:
        for x in (11, 15):
            for y in range(0, 3):
                st.set(x, y, z0, "oak_log")
                st.set(x, y, z0 + 3, "oak_log")
        st.fill(11, 3, z0, 15, 3, z0 + 3, c1)
        st.fill(12, 3, z0 + 1, 14, 3, z0 + 2, c2)
        st.set(12, 0, z0 + 1, "barrel")
        st.set(14, 0, z0 + 2, "hay_block")
    st.set(11, 2, -8, "lantern")
    st.set(11, 2, 4, "lantern")

    # 4. Plaza Well Fountain tucked cleanly into NE corner (`x=6..8, z=-12..-10`) freeing ALL plaza center!
    st.fill(6, 0, -12, 8, 0, -10, "mossy_cobblestone")
    st.set(7, 0, -11, "water")
    st.set(6, 1, -12, "oak_log")
    st.set(8, 1, -12, "oak_log")
    st.set(6, 1, -10, "oak_log")
    st.set(8, 1, -10, "oak_log")
    st.fill(6, 3, -12, 8, 3, -10, "spruce_slab_bot")
    st.set(7, 2, -10, "lantern")

    # 5. Tall Plaza Shade Oak moved cleanly to outer SW edge (`x=-12, z=12`)
    for y in range(0, 4):
        st.set(-12, y, 12, "dark_oak_log")
    st.fill(-14, 4, 10, -10, 5, 14, "oak_leaves")
    st.fill(-13, 6, 11, -11, 6, 13, "oak_leaves")
    st.fill(-13, -1, 11, -11, -1, 14, "mossy_cobblestone")

    # 6. South Cottages pushed clear back to z0=18..19 freeing z=-9..17 wide-open plaza for two-shot orbits!
    _build_cottage_box(st, -18, z0=18, w=7, d=6, wall="oak_planks", roof="spruce_planks", door_face="north")
    _build_cottage_box(st, -2, z0=19, w=7, d=6, wall="cobblestone", roof="bricks", door_face="north")
    for px, pz in [(-7, -6), (7, -6), (-7, 6), (7, 6), (-10, -2)]:
        st.set(px, 0, pz, "poppy")
    st.set(-13, 1, 17, "lantern")
    st.set(1, 1, 18, "lantern")

    # 7. Dark Forest Outskirts pushed North/South of East Avenue (`x=22..25`, `z<=-7` or `z>=6`) so z=-5..4 has 0 tree clips!
    for tx, tz in [(22, -14), (25, -9), (22, 7), (25, 11), (22, -18)]:
        for ty in range(0, 5):
            st.set(tx, ty, tz, "spruce_log")
        st.fill(tx - 2, 4, tz - 2, tx + 2, 6, tz + 2, "spruce_leaves")
        st.fill(tx - 1, 7, tz - 1, tx + 1, 7, tz + 1, "spruce_leaves")

    # Night/dawn street lanterns on outer square edges (never inside walkways!)
    if sky != "day":
        for lx, lz in [(-11, -11), (9, -10), (-9, 10), (8, 9), (17, -4), (17, 4)]:
            st.set(lx, 0, lz, "dark_oak_log")
            st.set(lx, 1, lz, "dark_oak_log")
            st.set(lx, 2, lz, "lantern")

    # Next-day Village Umbrellas: poles placed along plaza borders w/ y=5 overhead canopies (camera clear y=0..4!)
    if umbrellas:
        umb_specs = [
            (-10, -8, "red_wool"), (-4, -6, "yellow_wool"), (0, -7, "light_blue_wool"),
            (5, -6, "lime_wool"), (9, -5, "orange_wool"), (9, 5, "magenta_wool"),
            (8, 7, "cyan_wool"), (-8, 8, "yellow_wool"), (-12, 7, "red_wool"),
            (-14, 3, "light_blue_wool"), (11, -4, "lime_wool"), (-16, -5, "orange_wool"),
        ]
        for ux, uz, ucol in umb_specs:
            _add_umbrella(st, ux, uz, ucol, pole_h=4)

    vd = st.build_voxel(set_id)
    Stage.write_variant(sets_dir, set_id, vd, backdrop_seed=seed)
    return {
        "vamp_door": [-16.0, 0.0, -10.5],
        "vamp_porch": [-15.5, 0.0, -10.0],
        "vamp_sun_hit": [-12.8, 0.0, -5.8],
        "bakery_shade": [0.0, 0.0, -13.5],
        "bakery_edge": [1.5, 0.0, -8.5],
        "market_entry": [7.5, 0.0, -1.5],
        "trader_camp": [11.2, 0.0, -1.8],
        "llama_a": [12.5, 0.0, -0.2],
        "llama_b": [12.2, 0.0, -3.5],
        "plaza_center": [0.0, 0.0, 2.5],
        "plaza_golem": [-2.8, 0.0, 2.5],
        "plaza_kid_sun": [-0.8, 0.0, 2.5],
        "plaza_tree_shade": [-9.5, 0.0, 8.5],
        "sky_center": [0.0, 7.5, 0.0],
        "forest_edge": [19.5, 0.0, -2.0],
        "gate_east": [13.5, 0.0, -1.5],
        "raid_plaza": [1.5, 0.0, 2.0],
        "dawn_spot": [1.5, 0.0, 2.4],
    }


def build_all() -> None:
    sets_dir = PROJ / "sets"
    house_spots = _build_house_int(sets_dir)
    town_spots = _build_village(sets_dir, "village-day", "day", "#84c6ff", "#cce6ff", 72, umbrellas=False)
    _build_village(sets_dir, "village-night", "night", "#0c1226", "#161d38", 73, umbrellas=False)
    _build_village(sets_dir, "village-dawn", "sunset", "#e88b5a", "#f5be8e", 74, umbrellas=False)
    _build_village(sets_dir, "village-umbrellas", "day", "#88cbff", "#d4ecff", 75, umbrellas=True)

    spots = {
        "house-int": house_spots,
        "village-day": town_spots,
        "village-night": town_spots,
        "village-dawn": town_spots,
        "village-umbrellas": town_spots,
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")

    # Initial 42-shot assignment across our 5 rich sets
    shot_sets = {}
    for s in ("01", "02", "03", "04", "05", "06", "07", "08"):
        shot_sets[s] = "house-int"
    shot_sets["09"] = "village-day"
    shot_sets["10"] = "house-int"
    shot_sets["11"] = "house-int"
    shot_sets["12"] = "house-int"
    for s in ("13", "14", "15", "16", "17"):
        shot_sets[s] = "village-day"
    shot_sets["18"] = "house-int"
    shot_sets["19"] = "house-int"
    for s in ("20", "21", "22", "23", "24", "25", "26", "27"):
        shot_sets[s] = "village-night"
    shot_sets["28"] = "house-int"
    shot_sets["29"] = "house-int"
    for s in ("30", "31", "32"):
        shot_sets[s] = "village-night"
    for s in ("33", "34", "35", "36", "37"):
        shot_sets[s] = "village-dawn"
    shot_sets["38"] = "house-int"
    shot_sets["39"] = "house-int"
    for s in ("40", "41", "42"):
        shot_sets[s] = "village-umbrellas"

    Stage.write_anchors(sets_dir, "village-day", [f"{i:02d}" for i in range(1, 43)], town_spots, shot_sets)


if __name__ == "__main__":
    build_all()
