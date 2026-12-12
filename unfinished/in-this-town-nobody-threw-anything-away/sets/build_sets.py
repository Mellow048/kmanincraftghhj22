#!/usr/bin/env python3
"""Original sets for `in-this-town-nobody-threw-anything-away` (SafeSmall Stage builders).

One junk-hoarding town with a gorge and school east:
  west   (x -18..-8)  kid home, Rue home with porch, market stall
  centre (x -6..10)   lane, clock tower, sock fence along the lane
  east   (x 12..26)   gorge trench with broken bridge stubs, school house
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
    st = Stage(sky=sky, fog_near=28, fog_far=96)
    st.set_ground(x0=-20, x1=28, z0=-12, z1=14, top="grass_block", path_z=(3, 6), path_block="stone_bricks")
    st.add_trees([-17, -12, 10, 24], z=-9, h=5)
    st.add_trees([8, 12], z=-6, h=5)
    # Kid home (west) and Rue home next door with a porch platform facing the lane.
    h1 = st.add_house(-16, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    h2 = st.add_house(-9, z0=-4, w=6, d=5, wall="spruce_planks", roof="oak_planks", door="open")
    st.fill(-11, 0, 1, -7, 0, 2, "oak_planks")  # Rue's porch deck
    # The kid's broken boat, built as a voxel model west of the kid home (hull, raised ends, snapped mast).
    st.fill(-17, 0, 2, -15, 0, 2, "white_concrete")
    st.set(-17, 1, 2, "oak_planks"); st.set(-15, 1, 2, "oak_planks")
    st.set(-16, 1, 2, "oak_log"); st.set(-16, 2, 2, "oak_log")
    st.set(-15, 2, 2, "white_concrete")
    st.set(-11, 1, 1, "oak_log"); st.set(-11, 2, 1, "oak_log")
    st.set(-7, 1, 1, "oak_log"); st.set(-7, 2, 1, "oak_log")
    st.fill(-12, 3, 1, -6, 3, 2, "spruce_planks")
    ct = st.add_clock_tower(6, z0=-4, h=10)
    # Sock fence: posts with pale cloth draped along the lane's north edge.
    for fx in (-4, -1, 2, 5, 8, 11):
        st.set(fx, 0, 2, "oak_log")
        st.set(fx, 1, 2, "quartz_block")
    st.fill(-4, 1, 2, 11, 1, 2, "quartz_block")
    # Market stall centre-west.
    st.fill(-3, 0, 1, 0, 0, 1, "oak_planks")
    st.set(-3, 1, 1, "hay_block")
    st.set(0, 1, 1, "barrel")
    st.fill(-4, 3, 0, 1, 3, 1, "spruce_planks")
    # Gorge trench across the path (stone-bottom pit, broken bridge stubs both sides).
    st.fill(15, -2, 2, 18, -1, 7, "stone_bricks")
    st.fill(15, 0, 2, 18, 0, 7, "air")
    st.fill(13, -1, 4, 14, -1, 5, "oak_planks")   # west bridge stub (flush with ground)
    st.fill(19, -1, 4, 20, -1, 5, "oak_planks")   # east bridge stub (flush with ground)
    st.fill(15, 0, 3, 15, 0, 3, "oak_log")      # broken post west rim (off the crossing path)
    st.fill(18, 0, 6, 18, 0, 6, "oak_log")      # broken post east rim (off the crossing path)
    # School house east of the gorge.
    hs = st.add_house(23, z0=-4, w=7, d=5, wall="bricks", roof="spruce_planks", door="open")
    for lx in (-8, 4, 9, 12, 21):
        st.add_lamp(lx, 2, lit=True)
    Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
    return {"bell_at": ct["bell_at"], "home_door": h1["door_at"], "rue_door": h2["door_at"],
            "school_door": hs["door_at"], "doors": [h1["door_at"], h2["door_at"], hs["door_at"]]}


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    meta_d = _build_town(sets_dir, "town", sky="sunset", seed=91)
    Stage.write_anchors(
        sets_dir, "town", [f"{i:02d}" for i in range(1, 49)],
        {"kid": [-4.0, 0.0, 4.5], "mum": [-13.0, 0.0, 3.4], "rue": [-8.0, 0.0, 3.8],
         "teacher": [21.0, 0.0, 4.0], "vkid1": [-2.0, 0.0, 4.4], "vkid2": [0.5, 0.0, 4.5]},
        shot_sets={f"{i:02d}": "town" for i in range(1, 49)},
    )
    spots = {
        "bell_at": meta_d["bell_at"],
        "home_door": meta_d["home_door"],
        "rue_door": meta_d["rue_door"],
        "school_door": meta_d["school_door"],
        "porch_at": [-9.0, 0.0, 1.8],
        "gorge_west": [14.0, 0.0, 4.5],
        "gorge_east": [19.5, 0.0, 4.5],
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print("built town + spots.json")


if __name__ == "__main__":
    main()
