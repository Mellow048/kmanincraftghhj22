#!/usr/bin/env python3
"""Build 3 unique desert/bazaar voxel sets for `in-this-town-every-trade-costs-a-chicken`:
  - `chicken-bazaar-day`: Bright sandstone bazaar + red/yellow awning forge + anvil!
  - `coop-yard-night`: Moonlit timber coop yard + glowing lanterns + open wooden pen!
  - `hay-feast-day`: Festive sunlit courtyard + golden hay pyramid (`st.add_hay_pyramid()`) + emerald/yellow banners!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_awning(st: Stage, x0: int, z0: int, w: int = 5, *, c1: str = "red_wool", c2: str = "yellow_wool") -> None:
    for dx in range(0, w):
        col = c1 if dx % 2 == 0 else c2
        for dz in range(0, 3):
            st.set(x0 + dx, 3, z0 + dz, col)
    st.set(x0, 0, z0, "oak_log"); st.set(x0, 1, z0, "oak_log"); st.set(x0, 2, z0, "oak_log")
    st.set(x0 + w - 1, 0, z0, "oak_log"); st.set(x0 + w - 1, 1, z0, "oak_log"); st.set(x0 + w - 1, 2, z0, "oak_log")


def _build_chicken_bazaar(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    # Warm sandstone desert bazaar floor
    for x in range(-10, 11):
        for z in range(-7, 8):
            st.set(x, -1, z, "sand" if (x + z) % 3 == 0 else "smooth_stone")
    _add_awning(st, -7, -6, 5, c1="red_wool", c2="yellow_wool")
    _add_awning(st, 3, -6, 5, c1="orange_wool", c2="white_wool")
    # Blacksmith anvil forge stall back-right
    st.set(5, 0, -4, "anvil")
    st.set(4, 0, -5, "furnace")
    st.add_banner_tower(-8, 1, h=5, flag="yellow_wool", emblem="red_wool")
    st.add_banner_tower(7, 1, h=5, flag="orange_wool", emblem="yellow_wool")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"bazaar_center": [0.0, 0.0, 2.2], "billboard_at": [0.0, 5.2, -2.5]}


def _build_coop_yard(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="night")
    st.add_dressed_plaza(sky="night", plaza_box=(-12, 11, 12, 12))
    for x in range(-9, 10):
        for z in range(-6, 7):
            st.set(x, -1, z, "coarse_dirt" if (x + z) % 2 == 0 else "dirt_path")
    # Timber coop shed in background
    for x in range(-3, 4):
        for y in range(0, 3):
            st.set(x, y, -5, "oak_planks")
        st.set(x, 3, -5, "hay_block")
    for lx, lz in ((-5, 3), (5, 3), (-5, -3), (5, -3)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"yard_center": [0.0, 0.0, 2.0]}


def _build_hay_feast(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    for x in range(-10, 11):
        for z in range(-7, 8):
            st.set(x, -1, z, "sand" if (x + z) % 2 == 0 else "birch_planks")
    # Signature monumental golden hay pyramid in background!
    st.add_hay_pyramid(cx=0, cz=-5, base=5, throne=True)
    st.add_banner_tower(-8, -1, h=5, flag="emerald_block", emblem="gold_block")
    st.add_banner_tower(7, -1, h=5, flag="yellow_wool", emblem="gold_block")
    for fx, fz in ((-4, 4), (4, 4), (-2, 5), (2, 5)):
        st.set(fx, 0, fz, "dandelion" if fx < 0 else "poppy")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {"feast_center": [0.0, 0.0, 2.4], "billboard_at": [0.0, 5.4, -2.2]}


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {
        "chicken-bazaar-day": _build_chicken_bazaar(sets_dir, "chicken-bazaar-day", seed=701),
        "coop-yard-night": _build_coop_yard(sets_dir, "coop-yard-night", seed=702),
        "hay-feast-day": _build_hay_feast(sets_dir, "hay-feast-day", seed=703),
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    (sets_dir / "anchors.json").write_text(json.dumps({"defaultSet": "chicken-bazaar-day"}, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(spots)} Chicken sets")


if __name__ == "__main__":
    main()
