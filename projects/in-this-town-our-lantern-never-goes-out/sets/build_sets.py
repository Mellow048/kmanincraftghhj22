#!/usr/bin/env python3
"""
Sets for InThisTownOurLanternNeverGoesOut — three zones with clear line-of-sight separation:

  scene-a  (x  -34..  6)  sunset lamp-street: hero's porch, the town lantern on its stone pillar,
                           Nia's chair, the empty chair beside it, the iron golem standing guard
  scene-b  (x   28.. 70)  night market square: stalls, dead ends, no lantern lit (the dark lives here)
  scene-c  (x   96..138)  dawn gate: the big lantern the whole town lights together

The lantern is a REAL light source in this film: three states exist as set variants that the
narration swaps through (waves / ghosts) so the flame never has to be faked:
  scene-a-lit     : the town lantern burning (orange lamp top)
  scene-a-unlit   : the same lamp swapped to a dead block (shot 07, 08 before the re-light)
  scene-a-relit   : the lantern burning brighter (a second lamp stacked = flare on the payoff)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def lantern_pillar(st: Stage, x: int, z: int, *, lit: bool = True, h: int = 3) -> dict:
    """A stone pillar with a lantern caged on top: the town lantern everyone watches."""
    st.fill(x, 0, z, x, h - 1, z, "stone_bricks")
    st.fill(x - 1, h - 1, z - 1, x + 1, h - 1, z + 1, "stone_slab_bot")
    st.set(x, h, z, "lamp_on" if lit else "lamp_off")
    st.set(x, h + 1, z, "lantern") if lit else None
    return {"lantern_at": [float(x) + 0.5, float(h), float(z) + 0.5]}


def build_scene_a(sets_dir: Path) -> dict:
    """Sunset lamp street — porch, town lantern, Nia's chair, the golem."""
    def base() -> tuple[Stage, dict]:
        st = Stage(sky="sunset", fog_near=26, fog_far=104)
        st.set_ground(x0=-34, x1=6, z0=-14, z1=22, path_z=(3, 7), path_block="cobblestone")
        # Three cottages receding in z so the street is not one flat wall
        h_left = st.add_house(-31, z0=-8, w=7, d=5, wall="oak_planks", roof="spruce_planks", door="open")
        h_hero = st.add_house(-16, z0=-3, w=7, d=5, wall="bricks", roof="spruce_planks", door="open")
        st.add_house(-4, z0=-9, w=8, d=5, wall="birch_planks", roof="bricks", door=True)
        # Nia works the lamp every evening: a porch bench and the stool that is always empty now
        st.fill(-18, 0, 0, -17, 0, 0, "oak_stairs_n")
        st.fill(-14, 0, 1, -14, 0, 1, "oak_stairs_n")
        st.add_lamp(-24, 6, lit=True)
        st.add_lamp(-8, 6, lit=True)
        st.add_trees([-30, -24, 2], z=-12, h=5)
        for fx, fz, flw in ((-21, 5, "poppy"), (-10, 2, "dandelion"), (-2, 5, "poppy")):
            st.set(fx, 0, fz, flw)
        # The iron golem stands watch where the lane opens on the square
        st.set(3, 0, 9, "iron_block")
        spots = {
            "hero_door": [h_hero["door_at"][0] + 0.5, 0.0, float(h_hero["door_at"][2] + 1.5)],
            "hero_start": [-18.5, 0.0, 5.0],
            "nia_chair": [-17.0, 0.0, 1.2],
            "hero_chair": [-14.0, 0.0, 2.2],
            "nia_stand": [-15.4, 0.0, 2.6],
            "porch_rail": [-14.6, 1.1, 1.4],
            "golem_watch": [3.0, 0.0, 7.4],
            "trader": [-21.0, 0.0, 6.2],
            "square_mouth": [-6.0, 0.0, 6.0],
            "plaza_mid": [0.0, 0.0, 6.0],
            "left_door": [float(h_left["door_at"][0]) + 0.5, 0.0, float(h_left["door_at"][2] + 1.4)],
        }
        return st, spots

    st, spots = base()
    lamp = lantern_pillar(st, -19, 2, lit=True)
    spots["lantern_at"] = lamp["lantern_at"]
    Stage.write_variant(sets_dir, "scene-a", st.build_voxel("scene-a"), backdrop_seed=71)
    Stage.write_variant(sets_dir, "scene-a-unlit", st.build_voxel("scene-a-unlit"), backdrop_seed=71)

    st_lit = Stage(sky="sunset", fog_near=26, fog_far=104)
    # rebuild identical geometry, then swap the lamp block to the dead one for the unlit variant
    st_lit, _ = base()
    lantern_pillar(st_lit, -19, 2, lit=True)
    Stage.write_variant(sets_dir, "scene-a-lit", st_lit.build_voxel("scene-a-lit"), backdrop_seed=71)

    st_dark, _ = base()
    lantern_pillar(st_dark, -19, 2, lit=False)
    Stage.write_variant(sets_dir, "scene-a-unlit", st_dark.build_voxel("scene-a-unlit"), backdrop_seed=71)

    st_flare, _ = base()
    lantern_pillar(st_flare, -19, 2, lit=True, h=4)
    st_flare.fill(-20, 4, 1, -18, 4, 3, "stone_slab_bot")
    Stage.write_variant(sets_dir, "scene-a-flare", st_flare.build_voxel("scene-a-flare"), backdrop_seed=71)
    return spots


def build_scene_b(sets_dir: Path) -> dict:
    """Night market square — stalls, dead ends, and the dark that has no lantern."""
    st = Stage(sky="night", fog_near=18, fog_far=70)
    st.set_ground(x0=28, x1=70, z0=-14, z1=22, path_z=(3, 8), path_block="stone_bricks")
    st.add_house(30, z0=-9, w=7, d=5, wall="spruce_planks", roof="dark_oak_planks", door=True)
    st.add_house(41, z0=-3, w=8, d=5, wall="cobblestone", roof="spruce_planks", door=True)
    st.add_house(54, z0=-9, w=8, d=5, wall="dark_oak_planks", roof="bricks", door=True)
    # Two market stalls with counters and a hanging lantern each
    for sx, sz in ((36, 12), (48, 13)):
        st.fill(sx, 0, sz, sx + 3, 0, sz + 1, "oak_planks")
        st.fill(sx, 1, sz, sx + 3, 2, sz, "spruce_planks")
        st.set(sx, 3, sz, "lantern_hang")
        st.set(sx + 3, 3, sz, "lantern_hang")
        st.set(sx + 1, 1, sz + 1, "barrel")
        st.set(sx + 2, 1, sz + 1, "hay_block")
    # The golem's post: he stands the hut door at the square mouth (45,0,1). Keep the
    # walking lane (z 3..8) CLEAR — a post you cannot walk past is a wall, not a post.
    st.set(44, 0, 2, "cobblestone")
    st.set(46, 0, 2, "cobblestone")
    st.set(44, 1, 2, "lantern_hang")
    st.set(46, 1, 2, "lantern_hang")
    st.add_lamp(33, 4, lit=True)
    st.add_lamp(63, 4, lit=True)
    st.add_trees([31, 66], z=-12, h=5)
    spots = {
        "b_hero": [38.0, 0.0, 6.0],
        "b_golem": [44.6, 0.0, 3.4],
        "b_golem_door": [45.0, 0.0, 1.0],
        "b_bag": [36.5, 0.0, 9.6],
        "b_stall": [37.0, 0.0, 14.5],
        "b_mid": [44.0, 0.0, 6.0],
        "b_far": [60.0, 0.0, 7.0],
        "b_alley": [64.0, 0.0, 12.0],
        "b_bread": [46.6, 0.0, 4.4],
    }
    Stage.write_variant(sets_dir, "scene-b", st.build_voxel("scene-b"), backdrop_seed=72)

    # the same square with the lamp-lit stalls gone dark (the moment the flame dies)
    st_dark = Stage(sky="night", fog_near=14, fog_far=52)
    st_dark.set_ground(x0=28, x1=70, z0=-14, z1=22, path_z=(3, 8), path_block="stone_bricks")
    st_dark.add_house(30, z0=-9, w=7, d=5, wall="spruce_planks", roof="dark_oak_planks", door=True)
    st_dark.add_house(41, z0=-3, w=8, d=5, wall="cobblestone", roof="spruce_planks", door=True)
    st_dark.add_house(54, z0=-9, w=8, d=5, wall="dark_oak_planks", roof="bricks", door=True)
    for sx, sz in ((36, 12), (48, 13)):
        st_dark.fill(sx, 0, sz, sx + 3, 0, sz + 1, "oak_planks")
        st_dark.fill(sx, 1, sz, sx + 3, 2, sz, "spruce_planks")
        st_dark.set(sx + 1, 1, sz + 1, "barrel")
    st_dark.set(44, 0, 2, "cobblestone")
    st_dark.set(46, 0, 2, "cobblestone")
    st_dark.set(44, 1, 2, "lantern_hang")
    st_dark.set(46, 1, 2, "lantern_hang")
    st_dark.add_trees([31, 66], z=-12, h=5)
    Stage.write_variant(sets_dir, "scene-b-dark", st_dark.build_voxel("scene-b-dark"), backdrop_seed=72)
    return spots


def build_scene_c(sets_dir: Path) -> dict:
    """Dawn gate — the big lantern the whole town lights together."""
    st = Stage(sky="sunset", fog_near=24, fog_far=96)
    st.set_ground(x0=96, x1=138, z0=-14, z1=22, path_z=(3, 8), path_block="cobblestone")
    st.add_house(98, z0=-9, w=8, d=5, wall="oak_planks", roof="spruce_planks", door=True)
    st.add_house(112, z0=-4, w=9, d=6, wall="bricks", roof="spruce_planks", door="open")
    st.add_house(126, z0=-10, w=8, d=5, wall="birch_planks", roof="dark_oak_planks", door=True)
    gate = lantern_pillar(st, 118, 2, lit=True, h=4)
    st.fill(114, 3, 2, 122, 3, 2, "stone_slab_bot")
    st.add_lamp(106, 6, lit=True)
    st.add_lamp(131, 6, lit=True)
    st.add_trees([100, 134], z=-12, h=5)
    for fx, fz in ((108, 5), (122, 6), (128, 4)):
        st.set(fx, 0, fz, "poppy")
    spots = {
        "c_lantern": gate["lantern_at"],
        "c_lantern_base": [118.5, 0.0, 4.0],
        "c_nia": [117.0, 0.0, 4.4],
        "c_hero": [119.8, 0.0, 4.6],
        "c_crowd1": [114.0, 0.0, 8.0],
        "c_crowd2": [121.0, 0.0, 8.4],
        "c_crowd3": [123.4, 0.0, 7.6],
        "c_street": [118.0, 0.0, 10.0],
        "c_walk_home": [123.0, 0.0, 6.0],
    }
    Stage.write_variant(sets_dir, "scene-c", st.build_voxel("scene-c"), backdrop_seed=73)
    return spots


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {}
    spots.update(build_scene_a(sets_dir))
    spots.update(build_scene_b(sets_dir))
    spots.update(build_scene_c(sets_dir))

    ids = [f"{i:02d}" for i in range(1, 26)]
    shot_sets = {sid: "scene-a" for sid in ids[:8]}
    shot_sets.update({sid: "scene-b" for sid in ids[8:16]})
    shot_sets.update({sid: "scene-c" for sid in ids[16:]})
    # exact per-shot set variants (the lantern's three states live here)
    shot_sets["07"] = "scene-a-lit"
    shot_sets["08"] = "scene-a-unlit"
    shot_sets["09"] = "scene-a-unlit"
    shot_sets["10"] = "scene-b-dark"
    shot_sets["11"] = "scene-b-dark"
    shot_sets["21"] = "scene-a-flare"
    shot_sets["22"] = "scene-c"

    Stage.write_anchors(
        sets_dir,
        "scene-a",
        ids,
        {"hero": spots["hero_start"], "nia": spots["nia_stand"], "golem": spots["golem_watch"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote lantern-film sets + {len(shot_sets)} shot mappings, {len(spots)} spots")


if __name__ == "__main__":
    main()
