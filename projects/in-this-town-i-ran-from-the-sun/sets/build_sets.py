#!/usr/bin/env python3
"""Original sets for `in-this-town-i-ran-from-the-sun` (SafeSmall Stage builders).

One sunny piglin-market town built twice (sunset + night variants):
  west   (x -18..-8)  kid home, Pip home next door, bakery stall
  centre (x -6..6)    big shade tree, old well, clock tower, sunny square
  east   (x 8..20)    houses, trees
Buildings z <= -2, path z = 3..6, camera corridor z >= 8 stays clear.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _build_town(sets_dir: Path, set_id: str, sky: str, seed: int) -> dict:
    st = Stage(sky=sky, fog_near=24 if sky == "night" else 28, fog_far=72 if sky == "night" else 96)
    st.set_ground(x0=-20, x1=24, z0=-12, z1=14, top="grass_block", path_z=(3, 6), path_block="stone_bricks")
    # Sun/shade geography at ground level: bright sand square where the sun hits,
    # dark deepslate shade bands along the building fronts, tree and well.
    st.fill(-1, -1, 3, 7, -1, 6, "sand")
    st.fill(-18, -1, 1, -2, -1, 2, "deepslate_bricks")
    st.fill(-7, -1, -1, -3, -1, 2, "deepslate_bricks")
    st.fill(-1, -1, -1, 3, -1, 0, "deepslate_bricks")
    st.add_trees([-17, -12, 12, 16, 20], z=-9, h=5)
    st.add_trees([14, 18], z=-6, h=5)
    # Big shade tree at the lane edge (the kid's coolest shade spot), built by hand.
    st.fill(-5, 0, 0, -5, 3, 0, "oak_log")
    st.fill(-6, 4, -1, -4, 5, 1, "oak_leaves")
    st.set(-5, 6, 0, "oak_leaves")
    # Kid home (west) and Pip home next door.
    h1 = st.add_house(-16, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    h2 = st.add_house(-9, z0=-4, w=6, d=5, wall="white_concrete", roof="oak_planks", door="open")
    ct = st.add_clock_tower(6, z0=-4, h=10)
    st.add_house(13, z0=-4, w=6, d=5, wall="bricks", roof="spruce_planks", door="open")
    # Bakery stall on the lane (counter, posts, roof) where the baker works in the sun.
    st.fill(-13, 0, 1, -10, 0, 1, "oak_planks")
    st.set(-12, 1, 1, "hay_block")
    st.set(-11, 1, 1, "barrel")
    st.set(-13, 0, 0, "oak_log"); st.set(-13, 1, 0, "oak_log"); st.set(-13, 2, 0, "oak_log")
    st.set(-10, 0, 0, "oak_log"); st.set(-10, 1, 0, "oak_log"); st.set(-10, 2, 0, "oak_log")
    st.fill(-14, 3, 0, -9, 3, 1, "spruce_planks")
    # Old well at the square's west edge (stone base, posts, little roof).
    st.fill(0, 0, -1, 2, 0, 1, "stone_bricks")
    st.set(0, 1, -1, "oak_log"); st.set(2, 1, -1, "oak_log")
    st.set(0, 1, 1, "oak_log"); st.set(2, 1, 1, "oak_log")
    st.fill(-1, 2, -2, 3, 2, 2, "spruce_planks")
    for lx in (4, 9, 14):
        st.add_lamp(lx, 2, lit=True)
    Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
    return {"bell_at": ct["bell_at"], "home_door": h1["door_at"], "pip_door": h2["door_at"],
            "doors": [h1["door_at"], h2["door_at"]]}


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    meta_d = _build_town(sets_dir, "town-sun", sky="day", seed=71)
    _build_town(sets_dir, "town-dusk", sky="night", seed=72)
    # 11 is the dusk crossing (the whole point of the line), 54-55 hang the bucket at night.
    shot_sets = {f"{i:02d}": "town-dusk" if i in (11, 54, 55) else "town-sun" for i in range(1, 56)}
    Stage.write_anchors(
        sets_dir, "town-sun", [f"{i:02d}" for i in range(1, 56)],
        {"kid": [-4.0, 0.0, 4.5], "mum": [-12.0, 0.0, 3.4], "pip": [-8.0, 0.0, 4.3],
         "baker": [-11.5, 0.0, 2.4], "vkid1": [-2.0, 0.0, 4.3], "vkid2": [0.5, 0.0, 4.4]},
        shot_sets=shot_sets,
    )
    spots = {
        "bell_at": meta_d["bell_at"],
        "home_door": meta_d["home_door"],
        "pip_door": meta_d["pip_door"],
        "stall_at": [-11.5, 0.0, 2.2],
        "tree_at": [-5.0, 0.0, 0.0],
        "well_at": [1.0, 0.0, 0.0],
        "square_at": [2.0, 0.0, 4.5],
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print("built town-sun + town-dusk + spots.json")


if __name__ == "__main__":
    main()
