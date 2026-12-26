#!/usr/bin/env python3
"""Build 3 unique ServerLore sets for `the-player-who-built-a-wall-around-one-flower`:
  - `poppy-fort-day`: Towering stone-brick castle wall + banner towers guarding ONE single red poppy!
  - `breach-wall-night`: Moonlit breached stone gate + lone glowing poppy + warm lantern!
  - `glass-garden-day`: Sunlit clear-glass & oak conservatory surrounded by a bright poppy/dandelion ring!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _build_poppy_fort(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    st.add_castle_backdrop(x0=-11, z0=-13, w=22, h=8, wall="stone_bricks", roof="red_wool")
    st.add_banner_tower(-8, -2, h=6, flag="red_wool", emblem="yellow_wool")
    st.add_banner_tower(7, -2, h=6, flag="red_wool", emblem="yellow_wool")
    # Center single sacred red poppy on a grass block pedestal!
    st.set(0, -1, -2, "grass_block")
    st.set(0, 0, -2, "poppy")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"fort_center": [0.0, 0.0, 2.2], "poppy_at": [0.0, 0.0, -2.0], "billboard_at": [0.0, 5.2, -3.5]}


def _build_breach_wall(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="night")
    st.add_dressed_plaza(sky="night", plaza_box=(-12, 11, 12, 12))
    # Cracked half-wall background flanking the lonely poppy!
    for x in range(-9, 10):
        if abs(x) <= 2:
            continue
        for y in range(0, 5 if abs(x) > 4 else 3):
            st.set(x, y, -5, "cobblestone" if (x + y) % 2 == 0 else "stone_bricks")
    st.set(0, -1, -2, "grass_block")
    st.set(0, 0, -2, "poppy")
    for lx, lz in ((-4, 4), (4, 4), (-3, -4), (3, -4)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "lantern" if lx > 0 else "soul_lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"breach_center": [0.0, 0.0, 2.2], "poppy_at": [0.0, 0.0, -2.0]}


def _build_glass_garden(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    for x in range(-9, 10):
        for z in range(-7, 7):
            st.set(x, -1, z, "grass_block")
    # Bright sunlit glass & oak conservatory backdrop frame
    for x in range(-7, 8):
        st.set(x, 0, -6, "oak_log")
        for y in range(1, 5):
            st.set(x, y, -6, "oak_log" if x in (-7, 0, 7) else "glass")
        st.set(x, 5, -6, "oak_planks")
    # Twelve blooming poppies & dandelions ringing the original central poppy!
    st.set(0, 0, -2, "poppy")
    for fx, fz in ((-4, 3), (-3, 5), (-1, 5), (1, 5), (3, 5), (4, 3), (-5, -1), (5, -1), (-4, -3), (4, -3), (-2, -4), (2, -4)):
        st.set(fx, 0, fz, "poppy" if (fx + fz) % 2 == 0 else "dandelion")
    st.add_banner_tower(-8, 1, h=5, flag="emerald_block", emblem="gold_block")
    st.add_banner_tower(7, 1, h=5, flag="red_wool", emblem="gold_block")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"garden_center": [0.0, 0.0, 2.2], "billboard_at": [0.0, 5.2, -3.5]}


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {
        "poppy-fort-day": _build_poppy_fort(sets_dir, "poppy-fort-day", seed=801),
        "breach-wall-night": _build_breach_wall(sets_dir, "breach-wall-night", seed=802),
        "glass-garden-day": _build_glass_garden(sets_dir, "glass-garden-day", seed=803),
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    (sets_dir / "anchors.json").write_text(json.dumps({"defaultSet": "poppy-fort-day"}, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(spots)} Flower-Fort sets")


if __name__ == "__main__":
    main()
