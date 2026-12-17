#!/usr/bin/env python3
"""Sky islands + broken bridge variants for The One Block Bridge."""
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from safecraft import Stage

PROJ = Path(__file__).resolve().parents[1]


def build(sky: str = "day", bridge: tuple[int, ...] = (1, 2, 3, 9)) -> Stage:
    st = Stage(sky=sky, fog_near=34, fog_far=120)
    # Hero's home island (left): x -7..0, z -1..7, top surface y=0 (blocks at y=-1)
    st.fill(-7, -1, -1, 0, -1, 7, "grass_block")
    st.fill(-7, -2, -1, 0, -3, 7, "dirt")
    st.fill(-6, -4, 0, -1, -5, 6, "stone")
    st.fill(-5, -6, 1, -2, -6, 5, "cobblestone")
    # Brother's island (right): x 10..17, z -1..7
    st.fill(10, -1, -1, 17, -1, 7, "grass_block")
    st.fill(10, -2, -1, 17, -3, 7, "dirt")
    st.fill(11, -4, 0, 16, -5, 6, "stone")
    st.fill(12, -6, 1, 15, -6, 5, "cobblestone")
    # Tree + flowers on brother's island
    for y in range(0, 4):
        st.set(16, y, 0, "oak_log")
    st.fill(15, 3, -1, 17, 4, 1, "oak_leaves")
    st.fill(16, 5, 0, 16, 5, 0, "oak_leaves")
    for x, z, b in ((13, 1, "poppy"), (14, 2, "dandelion"), (13, 5, "poppy")):
        st.set(x, 0, z, b)
    st.set(15, 0, 5, "lantern")
    # Hero-side decor
    st.set(-5, 0, 5, "crafting_table")
    st.set(-6, 0, 1, "lantern")
    # Bridge along z=3 (block z spans 3..4, actors walk z=3.5), y=-1
    for x in bridge:
        st.set(x, -1, 3, "dirt")
    return st


def main() -> None:
    sets = PROJ / "sets"
    variants = {
        "cliff": ("day", (1, 2, 3, 9), 71),
        "cliff-one": ("day", (1, 2, 3, 4, 9), 72),
        "cliff-full": ("day", tuple(range(1, 10)), 73),
        "cliff-sunset": ("sunset", tuple(range(1, 10)), 74),
    }
    for sid, (sky, bridge, seed) in variants.items():
        st = build(sky=sky, bridge=bridge)
        Stage.write_variant(sets, sid, st.build_voxel(sid), backdrop_seed=seed)
    Stage.write_anchors(
        sets,
        "cliff",
        ["01", "02", "03", "04", "05"],
        {
            "hero": [0.4, 0.0, 3.5],
            "stub": [3.5, 0.0, 3.5],
            "brother": [10.4, 0.0, 3.5],
            "bridge_mid": [6.0, 0.0, 3.5],
        },
        shot_sets={"01": "cliff", "02": "cliff", "03": "cliff", "04": "cliff-one", "05": "cliff-sunset"},
    )
    (sets / "spots.json").write_text(json.dumps({"hero": [0.4, 0.0, 3.5], "brother": [10.4, 0.0, 3.5]}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
