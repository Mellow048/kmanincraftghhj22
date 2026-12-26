#!/usr/bin/env python3
"""Build 3 completely distinct voxel sets for `in-this-town-nobody-can-walk-on-grass`:
  - `skybridge-market-day`: Elevated spruce sky bridges 4 blocks above lush sunny poppy/dandelion meadow!
  - `meadow-valley-night`: Moonlit forbidden green valley framed by lanterns & tall skybridge pillars!
  - `flower-park-day`: Bright sunlit stepped flower garden park with yellow/emerald banners & cleared lawn!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_skybridge(st: Stage, y: int = 4) -> None:
    """Elevated spruce boardwalk spanning across background so the grass lawn underneath stays wide open!"""
    for x in range(-9, 10):
        for z in (-5, -4, -3):
            st.set(x, y, z, "spruce_planks")
        st.set(x, y + 1, -5, "oak_slab_bot")
    for px in (-8, -4, 0, 4, 8):
        for py in range(0, y):
            st.set(px, py, -5, "spruce_log")
            st.set(px, py, -3, "spruce_log")
        st.set(px, y + 1, -3, "lantern")


def _add_meadow_flowers(st: Stage) -> None:
    for fx, fz in ((-6, 3), (-5, 5), (-3, 4), (3, 4), (5, 5), (6, 2), (-2, 6), (2, 6)):
        st.set(fx, 0, fz, "poppy" if (fx + fz) % 2 == 0 else "dandelion")


def _build_skybridge_market(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    # Pure lush grass lawn with vibrant poppy & dandelion dots
    for x in range(-10, 11):
        for z in range(-8, 9):
            st.set(x, -1, z, "grass_block")
    _add_skybridge(st, y=4)
    # Bakery stall perched on left far side
    for x in range(-9, -4):
        for z in range(-9, -5):
            st.set(x, 0, z, "oak_planks")
            st.set(x, 1, z, "oak_planks")
            st.set(x, 2, z, "hay_block")
    st.add_banner_tower(-8, 2, h=5, flag="red_wool", emblem="yellow_wool")
    st.add_banner_tower(7, 2, h=5, flag="red_wool", emblem="yellow_wool")
    _add_meadow_flowers(st)
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "meadow_center": [0.0, 0.0, 2.2],
        "billboard_at": [0.0, 6.2, -5.0],
    }


def _build_meadow_valley(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="night")
    st.add_dressed_plaza(sky="night", plaza_box=(-12, 11, 12, 12))
    for x in range(-10, 11):
        for z in range(-8, 9):
            st.set(x, -1, z, "grass_block")
    _add_skybridge(st, y=4)
    for lx, lz in ((-6, 4), (6, 4), (-3, 6), (3, 6)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "lantern")
    _add_meadow_flowers(st)
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "valley_center": [0.0, 0.0, 2.4],
    }


def _build_flower_park(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    for x in range(-10, 11):
        for z in range(-8, 9):
            st.set(x, -1, z, "grass_block")
    # Decorative curved cobblestone garden edge far back (grass stays wide open!)
    for x in range(-7, 8):
        st.set(x, -1, -6, "cobblestone")
    st.add_banner_tower(-8, -2, h=5, flag="emerald_block", emblem="gold_block")
    st.add_banner_tower(7, -2, h=5, flag="yellow_wool", emblem="emerald_block")
    # Rich poppy/dandelion flower park rings
    for fx, fz in ((-5, 4), (-4, 2), (-2, 5), (0, 6), (2, 5), (4, 2), (5, 4), (-6, -2), (6, -2), (-4, -4), (4, -4)):
        st.set(fx, 0, fz, "poppy" if fx % 2 == 0 else "dandelion")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "park_center": [0.0, 0.0, 2.2],
        "billboard_at": [0.0, 5.2, -5.0],
    }


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {
        "skybridge-market-day": _build_skybridge_market(sets_dir, "skybridge-market-day", seed=501),
        "meadow-valley-night": _build_meadow_valley(sets_dir, "meadow-valley-night", seed=502),
        "flower-park-day": _build_flower_park(sets_dir, "flower-park-day", seed=503),
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    (sets_dir / "anchors.json").write_text(json.dumps({"defaultSet": "skybridge-market-day"}, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(spots)} Grass sets")


if __name__ == "__main__":
    main()
