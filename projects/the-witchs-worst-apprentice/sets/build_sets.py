#!/usr/bin/env python3
"""Handcrafted voxel sets for `the-witchs-worst-apprentice`.

One witch homestead built three times at different light:

  witch-lab   01-07  the cutaway cottage, the pot in the yard, the herb rows
  witch-night 08-17  the smoke climbs the shelves, the garden, the moonflowers
  witch-dawn  18-23  the broken pot, the witch landing at the gate, the new garden

Layout (all open toward +Z so nothing hides behind the camera):
  the cottage     x=-16..-8, z=-6..0   cutaway: back wall + sides, open front
  the big pot     x=-10, z=2           campfire y=0, cauldron y=1 (the hero prop)
  the herb rows   x=4..12,  z=-2..4    farmland beds either side of a water channel
  the clearing    x=-6..6,  z=9..16    moonflower patch, the witch lands here
  the shed        x=8..13,  z=10..14   where the green smoke ends up living
  the gate        x=-2..2,  z=17       two soul-lantern posts, the broom landing
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _mix(x: int, y: int, z: int) -> int:
    return (x * 73856093 ^ y * 19349663 ^ z * 83492791) & 0xFF


def _cottage(st: Stage) -> None:
    """Cutaway witch cottage: solid back and sides, open front, shelves and jars inside."""
    x0, x1, z0, z1 = -16, -8, -6, 0
    # dark plank floor laid on the ground layer
    st.fill(x0, -1, z0, x1, -1, z1, "dark_oak_planks")
    # walls: back + both sides (front left open so the camera can see in)
    for y in range(0, 5):
        for x in range(x0, x1 + 1):
            st.set(x, y, z0, "spruce_log" if y == 0 else "spruce_planks")
        for z in range(z0, z1 + 1):
            st.set(x0, y, z, "spruce_log" if y == 0 else "spruce_planks")
            st.set(x1, y, z, "spruce_log" if y == 0 else "spruce_planks")
    # front corner posts so the cutaway still reads as a building
    for px in (x0, x1):
        for y in range(0, 5):
            st.set(px, y, z1, "dark_oak_log")
    # windows in both side walls
    for z in (-4, -2):
        st.set(x0, 2, z, "glass")
        st.set(x1, 2, z, "glass")
    # roof, two steps so it has a ridge
    st.fill(x0 - 1, 5, z0 - 1, x1 + 1, 5, z1 + 1, "spruce_planks")
    st.fill(x0, 6, z0, x1, 6, z1 - 1, "dark_oak_planks")
    st.fill(x0 + 1, 7, z0 + 1, x1 - 1, 7, z1 - 3, "dark_oak_planks")
    # shelves of books and jars along the back wall
    for sx in range(x0 + 1, x1):
        st.set(sx, 1, z0 + 1, "bookshelf")
        st.set(sx, 2, z0 + 1, "bookshelf")
        if _mix(sx, 3, 7) % 3 == 0:
            st.set(sx, 3, z0 + 1, "flower_pot")
    # work table and stores
    st.set(-11, 0, -3, "crafting_table")
    st.set(-10, 0, -3, "barrel")
    st.set(-9, 0, -3, "anvil")
    st.set(-13, 0, -4, "cauldron")
    st.set(-14, 0, -2, "barrel")
    # hanging lanterns and a purple curtain over the back shelves
    st.set(-12, 3, -5, "lantern_hang")
    st.set(-9, 3, -5, "lantern_hang")
    st.fill(-15, 4, z0 + 1, -13, 4, z0 + 1, "purple_wool")
    st.fill(-11, 4, z0 + 1, -10, 4, z0 + 1, "magenta_wool")


def _big_pot(st: Stage, *, lit: bool = True, cauldron: bool = True) -> None:
    """The hero cauldron just outside the cottage door.

    lit=True  the live campfire under the pot (shots 01-05)
    lit=False the dead fire: a charred oak log and cold cobbles, no flame or glow (shots 06+)
    cauldron=False the pot itself is gone (broken in shot 18; shots 18-23)
    """
    if lit:
        st.set(-10, 0, 2, "campfire")
        st.set(-11, 0, 2, "magma_block")
        st.set(-9, 0, 2, "magma_block")
    else:
        st.set(-10, 0, 2, "oak_log")
        st.set(-11, 0, 2, "cobblestone")
        st.set(-9, 0, 2, "cobblestone")
    if cauldron:
        st.set(-10, 1, 2, "cauldron")
    # firewood stacked beside it, kept on the ground so the two-shot through the
    # cottage doorway (shot 01) is not shot through a floating log at chest height
    st.set(-12, 0, 3, "oak_log")
    st.set(-13, 0, 3, "oak_log")
    st.set(-13, 0, 2, "oak_log")


def _herb_rows(st: Stage) -> None:
    """Herb garden: farm beds split by a water channel, wheat and flowers."""
    for x in range(4, 13):
        for z in range(-2, 5):
            st.set(x, -1, z, "farmland")
            if x == 8:
                st.set(x, -1, z, "water")
                st.pop(x, 0, z)
                continue
            m = _mix(x, 0, z) % 7
            if m in (0, 1, 2, 3):
                st.set(x, 0, z, "wheat")
            elif m == 4:
                st.set(x, 0, z, "poppy")
            elif m == 5:
                st.set(x, 0, z, "short_grass")
            else:
                st.set(x, 0, z, "dandelion")
    # a low fence marking the bed edge
    for x in range(4, 13):
        st.set(x, 0, -3, "spruce_trapdoor")
    for z in range(-3, 6):
        st.set(3, 0, z, "spruce_trapdoor")


def _clearing(st: Stage) -> None:
    """Moonflower clearing: the patch the smoke creature eats, and where the witch lands."""
    for x in range(-7, 8):
        for z in range(9, 17):
            # keep a bare landing pad clear: the witch touches down here and nobody may stand in a flower
            if -4 <= x <= 4 and 13 <= z <= 17:
                continue
            m = _mix(x, 1, z) % 11
            if m in (0, 1):
                st.set(x, 0, z, "white_wool")
            elif m == 2:
                st.set(x, 0, z, "poppy")
            elif m == 3:
                st.set(x, 0, z, "fern")
            elif m == 4:
                st.set(x, 0, z, "short_grass")
            elif m == 5:
                st.set(x, 0, z, "flower_pot")
    # a ring of pale stones around the patch
    for i in range(-8, 9, 2):
        st.set(i, 0, 8, "stone_slab_bot")
        st.set(i, 0, 17, "stone_slab_bot")


def _shed(st: Stage) -> None:
    """Small dark store at the back of the garden where the green smoke ends up living."""
    x0, x1, z0, z1 = 8, 13, 10, 14
    st.fill(x0, -1, z0, x1, -1, z1, "cobbled_deepslate")
    for y in range(0, 4):
        for x in range(x0, x1 + 1):
            st.set(x, y, z0, "dark_oak_planks")
            st.set(x, y, z1, "dark_oak_planks")
        for z in range(z0, z1 + 1):
            st.set(x0, y, z, "dark_oak_planks")
            st.set(x1, y, z, "dark_oak_planks")
    st.fill(x0, 4, z0, x1, 4, z1, "deepslate_bricks")
    st.fill(x0 + 1, 0, z1, x0 + 2, 2, z1, "air")
    st.set(x1 - 1, 2, z0 + 1, "glass")
    st.set(x0 + 1, 0, z0 + 2, "barrel")
    st.set(x0 + 2, 0, z0 + 2, "barrel")
    st.set(x0 + 3, 1, z0 + 1, "lantern")


def _gate(st: Stage) -> None:
    """Two soul-lantern posts at the end of the path: the witch comes home through here."""
    for px in (-3, 3):
        st.fill(px, 0, 17, px, 2, 17, "dark_oak_log")
        st.set(px, 3, 17, "soul_lantern")
    st.fill(-3, 3, 17, 3, 3, 17, "spruce_trapdoor")


def _path(st: Stage) -> None:
    """Cobbled run from the cottage door out to the gate, splitting to the garden."""
    for z in range(1, 18):
        for x in (-1, 0, 1):
            m = _mix(x, 5, z) % 17
            blk = "cobblestone"
            if m in (0, 1, 2):
                blk = "stone_bricks"
            elif m in (3, 4):
                blk = "mossy_cobblestone"
            st.set(x, -1, z, blk)
    for x in range(1, 4):
        st.set(x, -1, 6, "cobblestone")
    # lantern posts down the path
    for lx, lz in ((-5, 5), (5, 5), (-5, 14), (5, 14)):
        st.fill(lx, 0, lz, lx, 1, lz, "oak_log")
        st.set(lx, 2, lz, "lantern")


def _add_homestead(st: Stage, *, lit_fire: bool = True, cauldron: bool = True) -> dict[str, list[float]]:
    st.set_ground(x0=-40, x1=40, z0=-12, z1=22, path_z=None)
    _cottage(st)
    _big_pot(st, lit=lit_fire, cauldron=cauldron)
    _herb_rows(st)
    _clearing(st)
    _shed(st)
    _gate(st)
    _path(st)
    # pines behind everything, against the far treeline
    for tx in (-34, -28, -22, 16, 22, 28, 34):
        st.add_trees([tx], z=-9, h=6)
    # a scatter of wildflowers on the open grass
    for fx, fz, blk in ((-19, 4, "poppy"), (-20, 7, "short_grass"), (14, 8, "dandelion"),
                        (-4, 19, "short_grass"), (6, 19, "poppy"), (-16, 13, "fern"),
                        (16, 2, "dandelion"), (-22, 16, "short_grass")):
        if st.grid.get((fx, -1, fz)) == "grass_block" and (fx, 0, fz) not in st.grid:
            st.set(fx, 0, fz, blk)
    return {
        # cottage interior
        "lab_in": [-11.0, 0.0, -1.6],
        "lab_back": [-10.0, 0.0, -4.2],
        "shelf": [-13.5, 0.0, -3.0],
        "table_at": [-12.4, 0.0, -2.2],
        "door_in": [-10.0, 0.0, -0.2],
        "door_out": [-10.0, 0.0, 1.4],
        # the pot
        "pot": [-10.0, 0.0, 2.0],
        "pot_front": [-8.7, 0.0, 3.4],
        "pot_left": [-11.6, 0.0, 3.6],
        "pot_side": [-7.4, 0.0, 2.2],
        # the garden
        "herbs": [8.4, 0.0, 5.6],
        "herb_row": [6.0, 0.0, 2.4],
        "herb_far": [11.4, 0.0, 1.0],
        "garden_edge": [4.6, 0.0, 6.6],
        # the clearing
        "moon_patch": [0.0, 0.0, 12.6],
        "moon_left": [-3.4, 0.0, 12.0],
        "moon_right": [3.6, 0.0, 12.4],
        "landing": [0.0, 0.0, 15.4],
        # the shed
        "shed_door": [9.0, 0.0, 15.4],
        "shed_side": [6.6, 0.0, 13.0],
        # the gate + path
        "gate": [0.0, 0.0, 17.4],
        "path_mid": [0.0, 0.0, 9.0],
        "path_near": [0.0, 0.0, 5.0],
        "yard": [-4.0, 0.0, 6.0],
        "yard_left": [-14.0, 0.0, 6.0],
    }


def _build(sets_dir: Path, set_id: str, *, sky: str, sky_color: str, fog_color: str,
           fog_near: int, fog_far: int, seed: int, lit_fire: bool = True, cauldron: bool = True) -> dict:
    st = Stage(sky=sky, sky_color=sky_color, fog_color=fog_color, fog_near=fog_near, fog_far=fog_far)
    spots = _add_homestead(st, lit_fire=lit_fire, cauldron=cauldron)
    Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
    return spots


def build_all() -> None:
    sets_dir = PROJ / "sets"
    for pat in ("scene-a.*", "scene-b.*", "scene-c.*"):
        for old in sets_dir.glob(pat):
            old.unlink()
    lab = _build(sets_dir, "witch-lab", sky="sunset", sky_color="#ffb98a", fog_color="#f0c8a0",
                 fog_near=26, fog_far=96, seed=71)
    # 06-07: the fire is out, the pot still stands cold
    lab_dead = _build(sets_dir, "witch-lab-dead", sky="sunset", sky_color="#ffb98a", fog_color="#f0c8a0",
                      fog_near=26, fog_far=96, seed=71, lit_fire=False)
    # 08-17: the night smoke, dead fire under an intact pot
    night = _build(sets_dir, "witch-night", sky="night", sky_color="#0b1224", fog_color="#15203a",
                   fog_near=18, fog_far=68, seed=77, lit_fire=False)
    # 18-23: dawn, dead fire, and the pot has been broken away (no cauldron block left)
    dawn = _build(sets_dir, "witch-dawn", sky="sunset", sky_color="#ffd39c", fog_color="#f6ddc2",
                  fog_near=24, fog_far=94, seed=71, lit_fire=False, cauldron=False)
    spots = {"witch-lab": lab, "witch-lab-dead": lab_dead, "witch-night": night, "witch-dawn": dawn}
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    shot_sets = {}
    for i in range(1, 24):
        sid = f"{i:02d}"
        if i <= 5:
            name = "witch-lab"
        elif i <= 7:
            name = "witch-lab-dead"
        elif i <= 17:
            name = "witch-night"
        else:
            name = "witch-dawn"
        shot_sets[sid] = name
    Stage.write_anchors(sets_dir, "witch-lab", [f"{i:02d}" for i in range(1, 24)], lab, shot_sets)


if __name__ == "__main__":
    build_all()
