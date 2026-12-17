#!/usr/bin/env python3
"""Voxel sets for `in-this-town-the-bell-rings-when-a-sorry-is-real`.

A single town-square layout (clock tower, fountain, bakery, jukebox corner, storm
drain) is restaged in morning/day/dusk/night variants; plus a friend's cottage,
a street drain and two dark tunnel variants. All +Z camera lanes stay open.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def apron(st: Stage) -> None:
    """Wide flat outer ground so far cameras never leave the set bounds."""
    st.fill(-70, -2, -40, 86, -2, 52, "dirt")
    for (x0, x1, z0, z1) in ((-70, -41, -40, 52), (49, 86, -40, 52), (-40, 48, -40, -25), (-40, 48, 33, 52)):
        st.fill(x0, -1, z0, x1, -1, z1, "grass_block")


def add_square(st: Stage, *, stall: bool = False) -> dict:
    st.set_ground(x0=-40, x1=48, z0=-24, z1=32, top="grass_block", path_z=None)
    # cobbled square + lane toward camera
    st.fill(-10, -1, -3, 10, -1, 10, "cobblestone")
    st.fill(-4, -1, 10, 8, -1, 22, "dirt_path")
    st.fill(-26, -1, 3, -10, -1, 6, "dirt_path")
    st.fill(10, -1, 3, 26, -1, 6, "dirt_path")
    # clock tower on north edge of square (front face z=-7, belfry open at y=9)
    ct = st.add_clock_tower(-4, z0=-10, h=11)
    # friend's cottage (west) and bakery (east)
    west = st.add_house(-18, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door=True)
    bak = st.add_house(9, z0=-4, w=7, d=5, wall="spruce_planks", roof="bricks", door=True)
    st.add_house(21, z0=-6, w=6, d=5, wall="cobblestone", roof="spruce_planks", door=True)
    # fountain: stone ring with water basin at x=2..6, z=2..6
    st.fill(2, 0, 2, 6, 0, 6, "stone_bricks")
    st.fill(3, 0, 3, 5, 0, 5, "water")
    st.pop(4, 0, 4)
    st.set(4, 0, 4, "water")
    # storm drain throat in the south-west cobbles
    st.fill(-9, -1, 5, -7, -1, 7, "black_concrete")
    # trees, lamps, flowers
    st.add_trees([-24, -10, 7, 18, 29], z=-12, h=5)
    st.add_lamp(-7, 8, lit=True)
    st.add_lamp(7, 8, lit=True)
    st.add_lamp(17, 3, lit=True)
    for fx, fz, flw in ((-6, 1, "poppy"), (-5, 2, "dandelion"), (7, 1, "poppy"),
                        (6, 8, "dandelion"), (0, 8, "poppy"), (-9, 9, "dandelion")):
        st.set(fx, 0, fz, flw)
    spots = {
        "square": [-1.5, 0.0, 5.0],
        "tower_front": [-2.0, 0.0, 3.6],
        "tower_base": [-2.0, 0.0, -3.4],
        "bell": [-2.0, 9.2, -6.95],
        "clock": [-1.5, 3.6, -6.85],
        "west_door": west["door_at"],
        "west_front": west["front"],
        "bakery_door": bak["door_at"],
        "bakery_front": bak["front"],
        "fountain": [4.0, 0.0, 4.0],
        "fountain_step": [4.0, 0.0, 7.4],
        "fountain_front": [4.0, 0.0, 8.6],
        "fountain_west": [1.4, 0.0, 6.6],
        "fountain_east": [6.8, 0.0, 6.4],
        "jukebox": [8.3, 0.0, 1.9],
        "jukebox_front": [7.6, 0.0, 3.2],
        "square_drain": [-8.0, 0.0, 6.0],
        "square_drain_front": [-5.4, 0.0, 6.6],
        "stall": [10.5, 0.0, 8.4],
    }
    if stall:
        for (px, pz) in ((8, 4), (13, 4), (8, 8), (13, 8)):
            st.set(px, 0, pz, "oak_log")
            st.set(px, 1, pz, "oak_log")
            st.set(px, 2, pz, "oak_log")
        st.fill(8, 0, 7, 13, 0, 7, "oak_planks")
        st.fill(8, 3, 4, 13, 3, 8, "spruce_planks")
        st.set(9, 1, 7, "barrel")
        st.set(12, 1, 7, "hay_block")
    return spots


def build_cottage(st: Stage) -> dict:
    st.set_ground(x0=-40, x1=48, z0=-24, z1=32, top="grass_block", path_z=None)
    # path south from the door + stone porch step
    st.fill(-3, -1, 1, 3, -1, 22, "dirt_path")
    st.fill(-4, -1, 1, 4, -1, 3, "stone_bricks")
    house = st.add_house(-3, z0=-4, w=7, d=5, wall="birch_planks", roof="bricks", door=True)
    # a low flower bed either side of the porch
    for fx, fz, flw in ((-6, 0, "poppy"), (-5, 1, "dandelion"), (5, 0, "poppy"),
                        (6, 1, "poppy"), (-7, 3, "dandelion"), (7, 3, "poppy")):
        st.set(fx, 0, fz, flw)
    st.add_trees([-14, 12, 21], z=-11, h=5)
    st.add_lamp(-6, 4, lit=True)
    st.add_lamp(6, 4, lit=True)
    return {
        "cottage_door": house["door_at"],
        "cottage_front": [0.5, 0.0, 4.2],
        "porch": [0.5, 0.0, 2.0],
        "step": [0.5, 0.0, 1.4],
        "cottage_window": [1.5, 1.0, 0.1],
        "cottage_side": [5.0, 0.0, 3.2],
    }


def build_drain(st: Stage) -> dict:
    st.set_ground(x0=-40, x1=48, z0=-24, z1=32, top="grass_block", path_z=None)
    # wet cobbled street
    st.fill(-18, -1, -6, 18, -1, 20, "cobblestone")
    st.fill(-18, -2, -6, 18, -2, 20, "stone_bricks")
    # low stone retaining wall with dark storm-drain mouth at x=-1..1, z=-4
    st.fill(-12, 0, -4, 12, 3, -4, "stone_bricks")
    st.fill(-1, 0, -4, 1, 1, -4, "air")
    st.fill(-2, -1, -6, 2, 2, -5, "black_concrete")
    st.fill(-2, 0, -5, 2, 1, -5, "black_concrete")
    # gutter channel and cracked paving
    st.fill(-6, -1, 1, 6, -1, 2, "mossy_cobblestone")
    st.fill(-6, -1, 7, 6, -1, 8, "gravel")
    # crate beside the drain, lamps, back trees
    st.fill(3, 0, 3, 4, 1, 4, "oak_planks")
    st.set(3, 0, 3, "barrel")
    st.add_lamp(-8, 4, lit=True)
    st.add_lamp(8, 4, lit=True)
    st.add_trees([-15, 14, 23], z=-12, h=5)
    return {
        "drain_mouth": [0.0, 0.8, -3.5],
        "drain_front": [0.0, 0.0, 5.0],
        "drain_side": [2.6, 0.0, 5.4],
        "drain_gutter": [0.0, 0.0, 2.8],
        "drain_crate": [3.5, 0.0, 3.8],
        "drain_wall": [0.0, 1.8, -3.6],
    }


def build_tunnel(st: Stage, *, end: bool = False) -> dict:
    st.set_ground(x0=-40, x1=48, z0=-24, z1=32, top="stone", path_z=None)
    # gravel and shallow-water floor along the tunnel (z<=6 keeps the +Z camera lane open)
    st.fill(-10, -1, -10, 10, -1, 6, "gravel")
    st.fill(-9, -1, -8, 9, -1, 5, "mossy_cobblestone" if not end else "cobblestone")
    # side walls and back wall with a dark pipe mouth
    st.fill(-10, 0, -10, -10, 4, 6, "mossy_cobblestone")
    st.fill(10, 0, -10, 10, 4, 6, "mossy_cobblestone")
    st.fill(-10, 0, -10, 10, 4, -10, "stone_bricks")
    st.fill(-2, 0, -10, 2, 2, -10, "black_concrete")
    # ceiling only behind z=5 so cameras at z>=8.2 never clip
    st.fill(-10, 4, -10, 10, 4, 5, "stone_bricks")
    st.set(-4, 0, -6, "water")
    st.set(4, 0, -4, "water")
    st.set(-6, 0, 2, "water")
    if end:
        st.fill(0, -1, 1, 4, -1, 4, "gravel")
    return {
        "tunnel_back": [0.0, 0.0, -5.0],
        "tunnel_mid": [0.0, 0.0, 3.0],
        "tunnel_front": [0.0, 0.0, 5.4],
        "tunnel_gravel": [2.0 if end else 1.4, 0.0, 2.6],
        "tunnel_wall": [0.0, 1.5, 0.5],
        "tunnel_mouth": [0.0, 0.0, -7.8],
    }


VARIANTS = [
    # id, kind, sky, fog_near, fog_far, sky_color, fog_color, backdrop_seed
    ("morning-square", "square", "day", 26, 100, "#ffe6bd", "#f6deb8", 71),
    ("square-day", "square", "day", 24, 96, None, None, 73),
    ("square-dusk", "square", "sunset", 18, 82, "#ff9a52", "#d97848", 79),
    ("square-night", "square", "night", 14, 58, "#151b2c", "#1e263a", 83),
    ("fountain-night", "square", "night", 16, 64, "#1b2236", "#242d42", 89),
    ("bakery-day", "stall", "day", 25, 98, "#fff0cf", "#f5e0bd", 101),
    ("cottage-day", "cottage", "day", 24, 96, None, None, 91),
    ("cottage-night", "cottage", "night", 16, 62, "#1a2134", "#242c3e", 97),
    ("drain-night", "drain", "night", 12, 52, "#121826", "#1a2234", 103),
    ("drain-moon", "drain", "night", 14, 58, "#1a2338", "#26324a", 107),
    ("drain-tunnel", "tunnel", "cave", 8, 30, "#0b0e12", "#12181c", 109),
    ("drain-tunnel-end", "tunnel-end", "cave", 7, 26, "#0d1014", "#151b1d", 113),
]

SHOT_SETS = {
    **{f"{i:02d}": "morning-square" for i in range(1, 5)},
    **{f"{i:02d}": "square-day" for i in range(5, 9)},
    "09": "square-dusk", "10": "square-dusk",
    **{f"{i:02d}": "square-day" for i in range(11, 16)},
    **{f"{i:02d}": "morning-square" for i in range(16, 19)},
    **{f"{i:02d}": "square-day" for i in range(19, 22)},
    **{f"{i:02d}": "morning-square" for i in range(22, 26)},
    "26": "square-dusk", "27": "square-dusk",
    "28": "bakery-day",
    **{f"{i:02d}": "cottage-day" for i in range(29, 33)},
    **{f"{i:02d}": "cottage-night" for i in range(33, 36)},
    **{f"{i:02d}": "square-dusk" for i in range(36, 39)},
    **{f"{i:02d}": "cottage-day" for i in range(39, 42)},
    "42": "square-night",
    **{f"{i:02d}": "drain-night" for i in range(43, 49)},
    **{f"{i:02d}": "drain-moon" for i in range(49, 52)},
    **{f"{i:02d}": "drain-tunnel" for i in range(52, 58)},
    "58": "drain-tunnel-end",
    **{f"{i:02d}": "square-night" for i in range(59, 62)},
    **{f"{i:02d}": "fountain-night" for i in range(62, 65)},
    **{f"{i:02d}": "square-night" for i in range(65, 68)},
    **{f"{i:02d}": "fountain-night" for i in range(68, 71)},
    **{f"{i:02d}": "square-night" for i in range(71, 74)},
    **{f"{i:02d}": "fountain-night" for i in range(74, 77)},
    **{f"{i:02d}": "square-night" for i in range(77, 80)},
    **{f"{i:02d}": "fountain-night" for i in range(80, 83)},
    "83": "square-night",
    **{f"{i:02d}": "square-dusk" for i in range(84, 88)},
}


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    spots = None
    for set_id, kind, sky, fn, ff, sc, fc, seed in VARIANTS:
        st = Stage(sky=sky, fog_near=fn, fog_far=ff)
        if sc:
            st.sky_color = sc
        if fc:
            st.fog_color = fc
        if kind == "square":
            spots = add_square(st)
        elif kind == "stall":
            spots = add_square(st, stall=True)
        elif kind == "cottage":
            spots = build_cottage(st)
        elif kind == "drain":
            spots = build_drain(st)
        elif kind == "tunnel":
            spots = build_tunnel(st, end=False)
        elif kind == "tunnel-end":
            spots = build_tunnel(st, end=True)
        apron(st)
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)

    assert spots is not None
    Stage.write_anchors(
        sets_dir,
        "morning-square",
        [f"{i:02d}" for i in range(1, 88)],
        {
            "hero": [-1.5, 0.0, 5.2],
            "friend": [4.0, 0.0, 7.4],
            "baker": [12.5, 0.0, 2.8],
        },
        shot_sets=SHOT_SETS,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"spots: {len(spots)} anchors, {len(SHOT_SETS)} shots across {len(VARIANTS)} sets")


if __name__ == "__main__":
    build_sets(PROJ)
