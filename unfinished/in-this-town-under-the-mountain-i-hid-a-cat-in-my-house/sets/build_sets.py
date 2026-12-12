#!/usr/bin/env python3
"""Original sets for `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`.

Two zones on the +Z corridor convention (buildings z <= -2, path z = 3..6, camera z >= 8):
  cave   night cave-village interior: north house row, gunpowder stall west, fish barrel +
         trap crate at Mum's house, school tunnel sign, bell tower, coal cart, street square,
         gate arch east end. South side kept low (crates/barrels z=7) so the corridor stays open.
  mouth  sunset exterior ledge: rocky cave mouth arch (the village gate from outside), rain
         puddles, delivery path, the spot where the cat is found and where the fish bowl ends.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _cave_wall(st: Stage) -> None:
    # Back cave wall behind the houses + side walls, so the street reads enclosed.
    st.fill(-20, 0, -12, 22, 8, -11, "stone_bricks")
    st.fill(-20, 0, -11, 22, 0, -11, "deepslate_bricks")
    for x in range(-18, 20, 3):
        st.set(x, 5, -11, "lantern")
    # Cavern ceiling slab + hanging stalactites: the town sits UNDER the mountain, not in a village street.
    st.fill(-20, 9, -11, 22, 9, 2, "deepslate_bricks")
    for sx in range(-18, 22, 4):
        st.set(sx, 8, 0, "deepslate_bricks")
        st.set(sx, 7, 0, "stone_bricks")
    for sx in range(-18, 22, 4):
        st.set(sx, 8, -6, "stone_bricks")
        st.set(sx, 7, -6, "deepslate_bricks")
        st.set(sx, 6, -6, "stone_bricks")
    for sx in range(-16, 22, 6):
        st.set(sx, 8, -3, "deepslate_bricks")
        st.set(sx, 7, -3, "stone_bricks")
    # Side rock walls closing the cavern east/west (clear of every actor lane).
    st.fill(-20, 0, -2, -20, 9, 6, "deepslate_bricks")
    st.fill(23, 0, -2, 23, 9, 6, "deepslate_bricks")
    # Free-standing rock pillars on the north verge between houses.
    for px in (-9, 17):
        st.fill(px, 0, 1, px, 3, 1, "stone_bricks")
        st.set(px, 4, 1, "deepslate_bricks")
    # Stalagmites at the cavern edges.
    st.set(-19, 0, 1, "stone_bricks"); st.set(-19, 1, 1, "deepslate_bricks")
    st.set(21, 0, 2, "stone_bricks"); st.set(21, 1, 2, "deepslate_bricks")


def _build_cave(sets_dir: Path) -> dict:
    st = Stage(sky="night", fog_near=16, fog_far=52)
    st.set_ground(x0=-20, x1=24, z0=-11, z1=13, top="stone_bricks", path_z=(3, 6), path_block="deepslate_bricks")
    _cave_wall(st)
    # North house row (doorways face the street / camera).
    kid_house = st.add_house(-15, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    st.add_house(-7, z0=-4, w=7, d=5, wall="white_concrete", roof="oak_planks", door="open")
    mum_house = st.add_house(1, z0=-4, w=6, d=5, wall="bricks", roof="spruce_planks", door="open")
    st.add_house(10, z0=-6, w=6, d=5, wall="dark_oak_planks", roof="spruce_planks", door="open")
    bell = st.add_clock_tower(-1, z0=-9, h=9)
    # Rock brows jutting over each house front: homes carved INTO the cavern wall.
    for hx0, hw in ((-15, 6), (-7, 7), (1, 6), (10, 6)):
        st.fill(hx0, 5, 0, hx0 + hw - 1, 5, 1, "stone_bricks")
        st.set(hx0 + 1, 4, 1, "deepslate_bricks")
        st.set(hx0 + hw - 2, 4, 1, "deepslate_bricks")
    # Kid's bed nook at his doorway (visible from the street): a one-row slab + pillow, kept north of the acting lane.
    st.fill(-13, 0, 1, -11, 0, 1, "oak_planks")
    st.set(-12, 1, 1, "bricks")
    # Fish barrel + trap crate at Mum's house front. Keep both on the north verge (z <= 1): no y=0 furniture in the lane.
    st.set(2, 0, 1, "barrel")
    st.set(2, 1, 1, "barrel")
    for cx, cz in ((5, 0), (8, 0), (5, 1), (8, 1)):
        st.set(cx, 0, cz, "oak_log")
        st.set(cx, 1, cz, "oak_log")
    st.fill(5, 2, 0, 8, 2, 1, "oak_planks")
    # Crate body: plank floor, back wall and side cheeks (south front stays open so fish/cat read from camera).
    st.fill(5, -1, 0, 8, -1, 1, "oak_planks")
    for bx in (6, 7):
        st.set(bx, 0, 0, "oak_planks"); st.set(bx, 1, 0, "oak_planks")
    st.set(5, 1, 0, "oak_planks"); st.set(8, 1, 0, "oak_planks")
    st.set(6, 2, 1, "spruce_planks"); st.set(7, 2, 1, "spruce_planks")
    # Gunpowder stall west end (kid's delivery depot) + powder barrels on the east north verge.
    st.fill(-18, 0, 1, -15, 0, 1, "oak_planks")
    st.set(-17, 1, 1, "barrel")
    for bx, bz in ((12, 1), (13, 1), (14, 1)):
        st.set(bx, 0, bz, "barrel")
    # Coal cart spot on the north verge (low planks platform + coal lumps), clear of every actor path.
    st.fill(-4, 0, 1, -2, 0, 1, "oak_planks")
    st.set(-4, 1, 1, "obsidian")
    st.set(-3, 1, 1, "obsidian")
    # Gate arch at the east end: stone wall with a dark tunnel gap + lamp posts.
    st.fill(20, 0, -6, 21, 5, -6, "stone_bricks")
    st.set(20, 0, -4, "oak_log"); st.set(20, 1, -4, "oak_log"); st.set(20, 2, -4, "oak_log"); st.set(20, 3, -4, "lantern")
    st.set(21, 0, -2, "oak_log"); st.set(21, 1, -2, "oak_log"); st.set(21, 2, -2, "oak_log"); st.set(21, 3, -2, "lantern")
    st.fill(20, 4, -6, 21, 5, -2, "stone_bricks")
    for lx in (-16, -10, -4, 2, 8, 14, 18):
        st.add_lamp(lx, 1, lit=True)
    # The south camera corridor stays completely clear: no z=7 furniture between lens and actors.
    Stage.write_variant(sets_dir, "cave", st.build_voxel("cave"), backdrop_seed=71)
    return {"bell_at": bell["bell_at"], "kid_door": kid_house["door_at"], "mum_door": mum_house["door_at"]}


def _build_mouth(sets_dir: Path) -> None:
    st = Stage(sky="sunset", fog_near=30, fog_far=130)
    st.set_ground(x0=-14, x1=14, z0=-10, z1=12, top="dirt", path_z=(3, 6), path_block="dirt_path")
    st.add_trees([-11, -7, 9, 12], z=-8, h=5)
    # Mountain face with the dark cave mouth arch (east) and a smaller side crack. The arch is a real two-deep
    # tunnel so the kid can walk north into the dark (shot 98), with a deepslate plug so the back reads as night.
    st.fill(2, 0, -6, 13, 6, -5, "stone_bricks")
    for x in range(5, 11):
        for y in range(0, 4):
            st.pop(x, y, -5)
            st.pop(x, y, -6)
    st.fill(4, 0, -7, 11, 4, -7, "deepslate_bricks")
    st.fill(5, 4, -5, 10, 5, -5, "stone_bricks")
    st.set(5, 0, -4, "oak_log"); st.set(5, 1, -4, "oak_log"); st.set(5, 2, -4, "oak_log"); st.set(5, 3, -4, "lantern")
    st.set(10, 0, -4, "oak_log"); st.set(10, 1, -4, "oak_log"); st.set(10, 2, -4, "oak_log"); st.set(10, 3, -4, "lantern")
    # Irregular rock teeth on the mountain face either side of the arch opening.
    for rx, ry, rb in ((2, 5, "deepslate_bricks"), (3, 3, "stone_bricks"), (4, 6, "stone_bricks"),
                       (11, 6, "deepslate_bricks"), (12, 4, "stone_bricks"), (13, 2, "deepslate_bricks")):
        st.set(rx, ry, -4, rb)
    # No standing water near the actors: the ledge path is wet dirt only.
    st.add_lamp(13, 1, lit=True)
    st.add_lamp(-9, -1, lit=True)
    Stage.write_variant(sets_dir, "mouth", st.build_voxel("mouth"), backdrop_seed=72)


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    meta = _build_cave(sets_dir)
    _build_mouth(sets_dir)
    shot_sets = {
        **{f"{i:02d}": "cave" for i in range(1, 6)},
        **{f"{i:02d}": "mouth" for i in range(6, 13)},
        **{f"{i:02d}": "cave" for i in range(13, 83)},
        **{f"{i:02d}": "mouth" for i in range(83, 99)},
    }
    Stage.write_anchors(
        sets_dir, "cave", [f"{i:02d}" for i in range(1, 99)],
        {"kid": [-8.0, 0.0, 4.5]},
        shot_sets=shot_sets,
    )
    spots = {
        "bell_at": meta["bell_at"],
        "kid_door": meta["kid_door"],
        "mum_door": meta["mum_door"],
        "bed_at": [-12.0, 0.0, 1.5],
        "trap_at": [6.0, 0.0, 0.5],
        "fish_barrel": [3.0, 0.0, 1.0],
        "cart_at": [-3.0, 0.0, 2.5],
        "gate_at": [8.0, 0.0, 3.5],
        "cat_rock_at": [-1.0, 0.0, 3.0],
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print("built cave + mouth + spots.json")


if __name__ == "__main__":
    main()
