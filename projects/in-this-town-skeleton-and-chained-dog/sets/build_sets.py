#!/usr/bin/env python3
"""
Voxel sets builder for `in-this-town-skeleton-and-chained-dog`.

4 distinct, atmospheric sets with guaranteed open +Z camera lanes (z >= 6):
  1. cave-mouth-night     (shots 01-03) arched cave mouth looking out to distant village glow
  2. village-party-night  (shots 04-15, 19-33) hero oak tree (dog chained to trunk, solid perch y=5) + campfire party plaza
  3. cave-room            (shots 16-18) enclosed skeleton stone room (subfloor protected!) + real wooden chest
  4. village-dawn-sleep   (shots 34-36) exact same village at golden sunrise; empty tree trunk where leash was
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_hero_oak_tree(st: Stage, tx: int = -4, tz: int = 2) -> None:
    """Build a solid, climbable oak tree with a wide flat perch at y=5.0 for skeleton/golem."""
    for y in range(0, 5):
        st.set(tx, y, tz, "oak_log")
    # Solid 5x5 canopy deck at y=4 (top surface = y=5.0 — zero FLOAT!)
    st.fill(tx - 2, 4, tz - 2, tx + 2, 4, tz + 2, "oak_leaves")
    # Tapered crown cap off to the back (z=0 only) so giant golem on [-3.5, 5.0, 2.5] never clips a leaf!
    st.fill(tx - 1, 5, tz - 2, tx + 1, 5, tz - 2, "oak_leaves")
    st.set(tx, 6, tz - 2, "oak_leaves")
    # Soft lantern hanging on east branch for moonlight readability
    st.set(tx + 2, 3, tz, "lantern_hang")


def _build_village_base(st: Stage, *, party: bool) -> dict[str, list[float]]:
    st.set_ground(x0=-26, x1=28, z0=-16, z1=22, path_z=(3, 7), path_block="dirt_path")
    # Winding cobble party square (x = 1..11, z = 0..6)
    st.fill(1, -1, 0, 11, -1, 6, "cobblestone")
    st.fill(-7, -1, 1, 1, -1, 5, "dirt_path")

    # Hero oak tree on west side + dense stealth bushes so the skeleton genuinely hides well!
    _add_hero_oak_tree(st, tx=-4, tz=2)
    # Low stealth shrub hedge flanking the back-west & south side of the trunk (completely hides hero from +X/+Z party!)
    for bx, by, bz in ((-5, 0, 2), (-5, 1, 2), (-4, 0, 1), (-4, 1, 1), (-5, 0, 1), (-5, 1, 1)):
        st.set(bx, by, bz, "oak_leaves")
    # Tall leafy privacy hedge screen separating the chained-dog oak corner from the bright party plaza!
    # Blocks direct sightline from villagers/players/golem at x=2..9, while keeping z>=3.5 open for golem patrol.
    for hz in (0, 1, 2):
        st.set(0, 0, hz, "oak_leaves")
        st.set(0, 1, hz, "oak_leaves")
        st.set(0, 2, hz, "oak_leaves")
    st.set(0, 0, 2, "oak_log")
    st.set(0, 1, 2, "oak_log")
    st.set(0, 2, 2, "oak_log")
    st.set(0, 3, 2, "lantern")

    # Staggered cozy cottages far enough back (z <= -3) so +Z cameras stay 100% open
    st.add_house(-14, z0=-8, w=6, d=5, wall="spruce_planks", roof="oak_planks", door="open")
    st.add_house(-2, z0=-9, w=7, d=5, wall="oak_planks", roof="spruce_planks", door=True)
    st.add_house(9, z0=-8, w=7, d=5, wall="birch_planks", roof="bricks", door="open")

    # Background forest framing (z <= -10)
    st.add_trees([-22, -18, 4, 18, 22], z=-12, h=5)

    # Festive party square colorful inlaid dance floor at y=-1 (zero feet/sleep clipping!)
    dance_cols = ("red_wool", "yellow_wool", "light_blue_wool", "magenta_wool", "lime_wool")
    for cx in range(2, 9):
        for cz in range(1, 5):
            st.set(cx, -1, cz, dance_cols[(cx + cz) % len(dance_cols)])
    # Overhead bunting poles (rear corners of party square) + colorful wool pennant banner
    for py in range(0, 5):
        st.set(1, py, 0, "oak_log")
        st.set(10, py, 0, "oak_log")
    bunting = [
        "red_wool", "yellow_wool", "light_blue_wool", "magenta_wool",
        "lime_wool", "yellow_wool", "red_wool", "light_blue_wool",
    ]
    for i, col in enumerate(bunting):
        st.set(2 + i, 4, 0, col)
    # Party feast table + REAL Minecraft cake!
    st.set(6, 0, -1, "spruce_planks")
    st.set(7, 0, -1, "spruce_planks")
    st.set(6, 1, -1, "cake")

    # Party campfire, hanging string lanterns & warm street lamps
    if party:
        st.set(5, 0, 2, "campfire")
        st.set(7, 1, -1, "lantern")
        for lx in (3, 5, 7, 9):
            st.set(lx, 3, 0, "lantern_hang")
        st.add_lamp(2, 0, lit=True)
        st.add_lamp(8, 0, lit=True)
        st.add_lamp(11, 4, lit=True)
        for fx, fz, flw in ((2, 5, "poppy"), (9, 5, "dandelion"), (10, 4, "poppy"), (1, 5, "dandelion")):
            st.set(fx, 0, fz, flw)
    else:
        # Sunrise after-party: bunting & cake still up, campfire cold, string lanterns gone/dim!
        st.set(5, 0, 2, "cobblestone")
        st.add_lamp(2, 0, lit=False)
        st.add_lamp(8, 0, lit=False)
        for fx, fz, flw in ((2, 5, "poppy"), (9, 5, "dandelion"), (10, 4, "poppy"), (1, 5, "dandelion")):
            st.set(fx, 0, fz, flw)

    return {
        "tree_trunk": [-3.5, 0.0, 2.5],
        "tree_hide": [-4.2, 0.0, 0.4],       # tucked directly behind trunk from party/east
        "tree_perch": [-3.5, 5.0, 2.5],      # solid top of oak_leaves canopy (y=5.0!)
        "tree_front": [-2.2, 0.0, 4.2],
        "dog_spot": [-1.8, 0.0, 3.0],        # chained ~2m from tree trunk
        "leash_anchor": [-3.5, 0.9, 2.5],
        "chest_drop": [-1.1, 0.0, 4.6],
        "golem_peek": [-2.3, 0.0, 1.3],
        "campfire": [5.5, 0.0, 2.5],
        "party_v1": [2.8, 0.0, 3.6],
        "party_v2": [7.2, 0.0, 3.6],
        "party_p1": [3.8, 0.0, 1.5],
        "party_p2": [6.0, 0.0, 1.5],
        "party_golem": [9.4, 0.0, 3.0],
        "golem_patrol_l": [0.8, 0.0, 4.4],
        "golem_patrol_r": [7.6, 0.0, 4.4],
        "hero_enter": [-9.5, 0.0, 4.0],
        "hero_pinned": [-0.8, 0.0, 3.6],
        "hero_leave": [-12.0, 0.0, 4.0],
    }


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    # 1. Cave mouth opening out onto moonlit valley with distant glowing village lights
    st_cm = Stage(sky="night", fog_near=18, fog_far=72)
    st_cm.set_ground(x0=-20, x1=22, z0=-20, z1=18, path_z=(2, 6), path_block="coarse_dirt")
    # Arched stone/deepslate cave mouth behind hero (z = -6..-1)
    st_cm.fill(-6, 0, -6, 6, 6, -1, "stone")
    st_cm.fill(-3, 0, -6, 3, 4, -1, "air")
    st_cm.fill(-2, 4, -6, 2, 4, -1, "air")
    st_cm.set(-3, 1, -1, "mossy_cobblestone")
    st_cm.set(3, 1, -1, "mossy_cobblestone")
    st_cm.set(-2, 3, -1, "torch")
    st_cm.set(2, 3, -1, "torch")
    # Distant village glow silhouette far to the right (+X, -Z) so "from afar" reads literally!
    st_cm.add_house(11, z0=-11, w=5, d=4, wall="oak_planks", roof="spruce_planks", door="open")
    st_cm.set(10, 0, -5, "campfire")
    st_cm.add_lamp(14, -5, lit=True)
    st_cm.add_lamp(8, -6, lit=True)
    st_cm.add_trees([-14, -10, 17], z=-9, h=5)
    Stage.write_variant(sets_dir, "cave-mouth-night", st_cm.build_voxel("cave-mouth-night"), backdrop_seed=17)

    # 2. Night party village with hero oak tree & campfire
    st_vp = Stage(sky="night", fog_near=20, fog_far=86)
    vp_spots = _build_village_base(st_vp, party=True)
    Stage.write_variant(sets_dir, "village-party-night", st_vp.build_voxel("village-party-night"), backdrop_seed=29)
    # Matching oak-tree-grove view of the exact same village (distinct zone key for tree/dog close beats)
    Stage.write_variant(sets_dir, "village-tree-night", st_vp.build_voxel("village-tree-night"), backdrop_seed=29)

    # 3. Enclosed skeleton cave room (subfloor prevents any grass hills inside!)
    st_cr = Stage(sky="cave", fog_near=14, fog_far=48)
    st_cr.add_interior_subfloor(-10, -8, 12, 12)
    st_cr.fill(-6, -1, -5, 6, -1, 7, "cobblestone")
    st_cr.fill(-6, 0, -5, 6, 4, -5, "stone_bricks")
    st_cr.fill(-6, 0, -5, -6, 4, 7, "stone_bricks")
    st_cr.fill(6, 0, -5, 6, 4, 7, "stone_bricks")
    st_cr.fill(-6, 5, -5, 6, 5, 7, "stone")
    # Warm cave torches/lanterns so skeleton & chest read brightly!
    st_cr.set(-3, 2, -4, "torch")
    st_cr.set(3, 2, -4, "torch")
    st_cr.set(0, 3, -2, "lantern_hang")
    st_cr.set(-4, 0, -3, "cobblestone")
    st_cr.set(-4, 1, -3, "lantern")
    st_cr.set(4, 0, -3, "mossy_cobblestone")
    st_cr.set(4, 1, -3, "lantern")
    Stage.write_variant(sets_dir, "cave-room", st_cr.build_voxel("cave-room"), backdrop_seed=53)

    # 4. Warm golden sunrise sleepy village (exact same layout, campfire out, empty trunk!)
    st_ds = Stage(sky="day", fog_near=28, fog_far=104, sky_color="#ffd6a0", fog_color="#f5c690")
    ds_spots = _build_village_base(st_ds, party=False)
    Stage.write_variant(sets_dir, "village-dawn-sleep", st_ds.build_voxel("village-dawn-sleep"), backdrop_seed=29)

    # 5. Exact same stone-brick cave room at the end — now cozy warm with oak dining table + cake + dog bowl!
    st_home = Stage(sky="cave", fog_near=14, fog_far=48)
    st_home.add_interior_subfloor(-10, -8, 12, 12)
    st_home.fill(-6, -1, -5, 6, -1, 7, "cobblestone")
    st_home.fill(-6, 0, -5, 6, 4, -5, "stone_bricks")
    st_home.fill(-6, 0, -5, -6, 4, 7, "stone_bricks")
    st_home.fill(6, 0, -5, 6, 4, 7, "stone_bricks")
    st_home.fill(-6, 5, -5, 6, 5, 7, "stone")
    st_home.set(-3, 2, -4, "torch")
    st_home.set(3, 2, -4, "torch")
    st_home.set(0, 3, -2, "lantern_hang")
    st_home.set(-4, 0, -3, "cobblestone")
    st_home.set(-4, 1, -3, "lantern")
    st_home.set(4, 0, -3, "mossy_cobblestone")
    st_home.set(4, 1, -3, "lantern")
    # Cozy wooden dining table on the LEFT (x=-3..-2, z=0) with glowing lantern & cake/food!
    # Hero sits BETWEEN the back wall (z=-1.0) and table (z=0.0) facing +Z/+X warmly toward camera & dog!
    st_home.set(-3, 0, 0, "oak_planks")
    st_home.set(-2, 0, 0, "oak_planks")
    st_home.set(-3, 1, 0, "lantern")
    st_home.set(-2, 1, 0, "cake")
    st_home.set(-2, 3, -1, "lantern_hang")
    # Dog feeding mat inlaid in red wool on the RIGHT (x=2, z=0) — bowl rendered via solid BlockProp/items!
    st_home.set(2, -1, 0, "red_wool")
    st_home.set(2, -1, 1, "yellow_wool")
    Stage.write_variant(sets_dir, "cave-room-home", st_home.build_voxel("cave-room-home"), backdrop_seed=53)

    all_spots = {
        "cave_mouth": {
            "hero_in": [0.0, 0.0, -0.8],
            "hero_out": [0.0, 0.0, 3.2],
            "distant_lights": [11.0, 1.2, -5.5],
        },
        "party": vp_spots,
        "cave_room": {
            "hero_at": [-0.85, 0.0, 0.35],
            "chest_at": [0.0, 0.0, -1.0],
            "chest_front": [0.5, 0.0, 0.2],
            "carry_end": [2.2, 0.0, 2.2],
        },
        "cave_home": {
            "dog_eat": [2.5, 0.0, 0.8],
            "bowl_at": [2.5, 0.0, 1.55],
            "hero_table": [-2.0, 0.0, -0.85],
        },
        "dawn": ds_spots,
    }
    shot_ids = [f"{i:02d}" for i in range(1, 41)]
    shot_sets = {}
    for i in range(1, 41):
        sid = f"{i:02d}"
        if i <= 3:
            shot_sets[sid] = "cave-mouth-night"
        elif 16 <= i <= 18:
            shot_sets[sid] = "cave-room"
        elif i >= 39:
            shot_sets[sid] = "cave-room-home"
        elif 36 <= i <= 38:
            shot_sets[sid] = "village-dawn-sleep"
        elif i in (5, 10, 19, 21, 23, 28, 34):
            shot_sets[sid] = "village-party-night"
        else:
            shot_sets[sid] = "village-tree-night"

    Stage.write_anchors(
        sets_dir,
        "cave-mouth-night",
        shot_ids,
        {"hero": [0.0, 0.0, 3.2]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(all_spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
