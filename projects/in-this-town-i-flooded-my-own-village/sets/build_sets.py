#!/usr/bin/env python3
"""Build 5 richly-dressed Film-#4-density voxel sets for `in-this-town-i-flooded-my-own-village` (v4 Viral Remake):
  - `hero-house-day` / `hero-house-night`: Leo's intact oak cottage on a dry island ringed on ALL 4 sides by a glowing water moat!
  - `town-intact-day`: Neighbors' village lane (two intact houses, cobble road, flowers, lanterns, golem post).
  - `town-ruins-night` / `town-ruins-day`: Same neighbors' village WITH persistent creeper blast craters ripped out of both houses + rubble!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_cottage(st: Stage, x0: int, z0: int, w: int, d: int, *, wall: str = "oak_planks",
                 roof: str = "spruce_planks", crater: bool = False) -> None:
    """Cozy Minecraft cottage with cobble base, oak logs corners, warm windows, front door, and optional persistent blast crater!"""
    for x in range(x0, x0 + w):
        for z in range(z0, z0 + d):
            st.set(x, -1, z, "cobblestone")
            edge = x in (x0, x0 + w - 1) or z in (z0, z0 + d - 1)
            corner = (x in (x0, x0 + w - 1)) and (z in (z0, z0 + d - 1))
            if not edge:
                continue
            for y in range(0, 3):
                # Carve an unmistakable creeper blast crater into front-center wall if crater=True
                if crater and z == z0 + d - 1 and (x0 + 1 <= x <= x0 + w - 2) and y <= 2:
                    continue
                if corner:
                    st.set(x, y, z, "oak_log")
                elif z == z0 + d - 1 and x == x0 + w // 2 and y in (0, 1):
                    st.set(x, y, z, "dark_oak_planks")
                elif y == 1 and (x in (x0 + 1, x0 + w - 2) or z == z0 + d // 2):
                    st.set(x, y, z, "glass")
                else:
                    st.set(x, y, z, wall)
    # Pitched roof (with jagged missing planks when blown up!)
    for step in range(0, (d + 1) // 2 + 1):
        ry = 3 + step
        for x in range(x0 - 1, x0 + w + 1):
            for z in (z0 + step - 1, z0 + d - step):
                if crater and z >= z0 + d - 2 and x0 + 1 <= x <= x0 + w - 2 and step <= 1:
                    continue
                st.set(x, ry, z, roof)
    # Grounded interior/front lantern & optional rubble scatter when crater=True
    if crater:
        for rx, rz in ((x0 + 1, z0 + d), (x0 + 2, z0 + d + 1), (x0 + w - 2, z0 + d)):
            st.set(rx, 0, rz, "cobblestone")
    else:
        st.set(x0 + w // 2, 2, z0 + d - 1, "lantern")


def _build_hero_house(sets_dir: Path, variant: str, sky: str, seed: int) -> dict[str, list[float]]:
    st = Stage(sky=sky)
    plaza = st.add_dressed_plaza(sky=sky, plaza_box=(-7, 5, 10, 11))
    # Leo's cozy intact cottage on dry island x in [-2..2], z in [-5..-1]
    _add_cottage(st, -2, -5, 5, 5, wall="oak_planks", roof="spruce_planks", crater=False)
    # Glowing 2-block-wide water moat wrapping ALL 4 sides of Leo's cottage!
    #   Front moat strip: x in [-4..4], z in [1..2]
    #   Side moat strips: x in [-4..-3] & [3..4], z in [-6..0]
    #   Back moat strip:  x in [-4..4], z in [-7..-6]
    for wx in range(-4, 5):
        for wz in (1, 2, -7, -6):
            st.set(wx, -1, wz, "water")
            st.set(wx, -2, wz, "cobblestone")
    for wz in range(-6, 1):
        for wx in (-4, -3, 3, 4):
            st.set(wx, -1, wz, "water")
            st.set(wx, -2, wz, "cobblestone")
    # Clear grounded stone corners & lanterns WELL outside camera paths!
    st.set(-6, 0, 5, "oak_log")
    st.set(-6, 1, 5, "lantern")
    st.set(6, 0, 5, "oak_log")
    st.set(6, 1, 5, "lantern")
    st.set(-6, 0, -3, "oak_log")
    st.set(-6, 1, -3, "lantern")
    st.set(6, 0, -3, "oak_log")
    st.set(6, 1, -3, "lantern")
    # Small decorative flowers along the outer grass edge z=3..4
    st.set(-5, 0, 3, "poppy")
    st.set(5, 0, 3, "dandelion")
    # Monumental baseline upgrade: red/gold territory grid framing the moat island + twin banner towers + castle skyline!
    st.add_territory_grid(x0=-7, z0=3, x1=7, z1=7, step=4, border="red_wool", corner="gold_block")
    st.add_banner_tower(-8, -4, h=6, flag="light_blue_wool", emblem="gold_block")
    st.add_banner_tower(6, -4, h=6, flag="light_blue_wool", emblem="gold_block")
    st.add_castle_backdrop(x0=-12, z0=-15, w=24, h=8, wall="stone_bricks", roof="light_blue_wool")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "plaza_center": plaza["plaza_center"],
        "door_front": [0.0, 0.0, 0.2],
        "moat_front": [0.0, 0.0, 1.5],
        "yard_front": [0.0, 0.0, 4.0],
    }


def _build_town(sets_dir: Path, variant: str, sky: str, seed: int, *, ruined: bool = False) -> dict[str, list[float]]:
    st = Stage(sky=sky)
    plaza = st.add_dressed_plaza(sky=sky, plaza_box=(-9, 4, 10, 11))
    # Two neighbor houses flanking the main cobble lane (intact -> visibly blasted craters!)
    _add_cottage(st, -8, -5, 5, 5, wall="birch_planks", roof="oak_planks", crater=ruined)
    _add_cottage(st, 4, -5, 5, 5, wall="oak_planks", roof="cobblestone", crater=ruined)
    # Main wide dry cobble road across the village z in [1..5]
    for rx in range(-8, 9):
        for rz in (2, 3, 4):
            st.set(rx, -1, rz, "cobblestone")
    # Grounded lamp posts pushed far outside camera lanes
    for lx, lz in ((-9, 5), (9, 5), (-2, -6), (2, -6)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "lantern")
    st.set(-1, 0, 0, "hay_block")
    st.set(2, 0, 0, "barrel")
    st.set(-3, 0, 1, "poppy")
    st.set(3, 0, 1, "dandelion")
    # Monumental village skyline + red/gold danger zone grid + twin banner towers!
    st.add_castle_backdrop(x0=-12, z0=-14, w=24, h=8, wall="stone_bricks", roof="red_wool")
    st.add_banner_tower(-10, -2, h=6, flag="red_wool", emblem="gold_block")
    st.add_banner_tower(9, -2, h=6, flag="red_wool", emblem="gold_block")
    st.add_territory_grid(x0=-8, z0=5, x1=8, z1=9, step=4, border="red_wool", corner="gold_block")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "plaza_center": plaza["plaza_center"],
        "house_west_front": [-6.0, 0.0, 0.5],
        "house_east_front": [6.5, 0.0, 0.5],
        "golem_post": [0.0, 0.0, 1.5],
        "lane_center": [0.0, 0.0, 3.5],
    }


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {
        "hero-house-day": _build_hero_house(sets_dir, "hero-house-day", "day", 501),
        "hero-house-night": _build_hero_house(sets_dir, "hero-house-night", "night", 502),
        "town-intact-day": _build_town(sets_dir, "town-intact-day", "day", 503, ruined=False),
        "town-ruins-night": _build_town(sets_dir, "town-ruins-night", "night", 504, ruined=True),
        "town-ruins-day": _build_town(sets_dir, "town-ruins-day", "day", 505, ruined=True),
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    (sets_dir / "anchors.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote 5 moat/ruin sets + spots.json + anchors.json under {sets_dir}")


if __name__ == "__main__":
    main()
