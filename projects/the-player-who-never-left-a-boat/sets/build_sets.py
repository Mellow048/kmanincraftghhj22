#!/usr/bin/env python3
"""Build 3 unique snowy river ServerLore sets for `the-player-who-never-left-a-boat`:
  - `ice-canal-day`: Bright snowy spruce canal village w/ packed ice & blue water channel + lighthouse!
  - `flood-dock-night`: Stormy flooded quay at night w/ dark water edges & warm rescue lanterns!
  - `lantern-harbor-day`: Celebratory sunlit harbor boardwalk lined with glowing oak lantern posts!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_lighthouse(st: Stage, x0: int = 7, z0: int = -9) -> None:
    for y in range(0, 8):
        col = "red_wool" if y % 2 == 0 else "white_wool"
        for dx in range(0, 3):
            for dz in range(0, 3):
                st.set(x0 + dx, y, z0 + dz, col)
    st.set(x0 + 1, 8, z0 + 1, "shroomlight")
    st.set(x0 + 1, 9, z0 + 1, "spruce_planks")


def _build_ice_canal(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    # Wide blue water canal flanked by ice and spruce boardwalk!
    for x in range(-11, 12):
        for z in (-7, -6, -5, -4):
            st.set(x, -1, z, "ice" if abs(x) > 5 else "water")
        for z in (-3, -2, -1):
            st.set(x, -1, z, "spruce_planks")
    _add_lighthouse(st, 7, -10)
    st.add_banner_tower(-8, -2, h=5, flag="light_blue_wool", emblem="white_wool")
    st.add_banner_tower(7, 4, h=5, flag="red_wool", emblem="white_wool")
    for lx, lz in ((-5, 5), (5, 5)):
        st.set(lx, 0, lz, "spruce_log")
        st.set(lx, 1, lz, "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"canal_edge": [0.0, 0.0, 1.5], "billboard_at": [0.0, 5.2, -3.5]}


def _build_flood_dock(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="night")
    st.add_dressed_plaza(sky="night", plaza_box=(-12, 11, 12, 12))
    # Flooded dark quay surrounding dry cobblestone center dock!
    for x in range(-11, 12):
        for z in (-8, -7, -6, -5, -4):
            st.set(x, -1, z, "water")
    for x in range(-7, 8):
        for z in (-3, 5):
            st.set(x, -1, z, "spruce_planks")
    for lx, lz in ((-6, 4), (6, 4), (-2, -2), (2, -2)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "soul_lantern" if lx < 0 else "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"dock_center": [0.0, 0.0, 2.0]}


def _build_lantern_harbor(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    for x in range(-11, 12):
        for z in (-9, -8, -7, -6, -5):
            st.set(x, -1, z, "water")
    for x in range(-9, 10):
        for z in (-4, -3, -2):
            st.set(x, -1, z, "oak_planks" if (x + z) % 2 == 0 else "birch_planks")
    _add_lighthouse(st, 7, -10)
    st.add_banner_tower(-8, -2, h=5, flag="emerald_block", emblem="gold_block")
    st.add_banner_tower(7, -2, h=5, flag="yellow_wool", emblem="gold_block")
    # Eighteen-style celebratory lantern pier row!
    for lx in (-6, -4, -2, 2, 4, 6):
        st.set(lx, 0, -4, "oak_log")
        st.set(lx, 1, -4, "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"harbor_center": [0.0, 0.0, 2.0], "billboard_at": [0.0, 5.2, -3.5]}


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {
        "ice-canal-day": _build_ice_canal(sets_dir, "ice-canal-day", seed=601),
        "flood-dock-night": _build_flood_dock(sets_dir, "flood-dock-night", seed=602),
        "lantern-harbor-day": _build_lantern_harbor(sets_dir, "lantern-harbor-day", seed=603),
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    (sets_dir / "anchors.json").write_text(json.dumps({"defaultSet": "ice-canal-day"}, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(spots)} Boat sets")


if __name__ == "__main__":
    main()
