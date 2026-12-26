#!/usr/bin/env python3
"""Build 4 monumental, 75k-competitor-scale voxel sets for `in-this-town-the-king-taxed-every-door`:
  - `castle-plaza-day`: Twin-tower stone castle + hay-bale golden throne + red territory grid + banner towers!
  - `hero-lane-day`: Leo's cottage lane w/ red tax grid border + giant banner tower + warm daylight!
  - `hero-lane-night`: Same lane under crisp night moonlight + glowing lanterns for the 8-zombie iron-door siege!
  - `castle-siege-night`: Twin-tower castle at night with broken oak gate planks + lanterns!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_cottage(st: Stage, x0: int, z0: int, w: int = 5, d: int = 5, *,
                 wall: str = "oak_planks", roof: str = "spruce_planks",
                 door_block: str | None = "dark_oak_planks") -> None:
    for x in range(x0, x0 + w):
        for z in range(z0, z0 + d):
            st.set(x, -1, z, "cobblestone")
            edge = x in (x0, x0 + w - 1) or z in (z0, z0 + d - 1)
            corner = (x in (x0, x0 + w - 1)) and (z in (z0, z0 + d - 1))
            if not edge:
                continue
            for y in range(0, 3):
                if corner:
                    st.set(x, y, z, "oak_log")
                elif z == z0 + d - 1 and x == x0 + w // 2 and y in (0, 1):
                    if door_block:
                        st.set(x, y, z, door_block)
                elif y == 1 and (x in (x0 + 1, x0 + w - 2) or z == z0 + d // 2):
                    st.set(x, y, z, "glass")
                else:
                    st.set(x, y, z, wall)
    for step in range(0, (d + 1) // 2 + 1):
        ry = 3 + step
        for x in range(x0 - 1, x0 + w + 1):
            for z in (z0 + step - 1, z0 + d - step):
                st.set(x, ry, z, roof)
    st.set(x0 + w // 2, 2, z0 + d - 1, "lantern")


def _build_castle_plaza(sets_dir: Path, variant: str, sky: str, seed: int) -> dict[str, list[float]]:
    st = Stage(sky=sky)
    st.add_dressed_plaza(sky=sky, plaza_box=(-10, 8, 12, 12))
    castle = st.add_castle_backdrop(x0=-11, z0=-13, w=22, h=8, wall="stone_bricks", roof="red_wool")
    throne = st.add_hay_pyramid(cx=0, cz=-4, base=5, throne=True)
    st.add_territory_grid(x0=-9, z0=-1, x1=9, z1=7, step=4, border="red_wool", corner="gold_block")
    st.add_banner_tower(-7, -1, h=6, flag="red_wool", emblem="gold_block")
    st.add_banner_tower(6, -1, h=6, flag="red_wool", emblem="gold_block")
    st.set(-4, 0, 5, "oak_log")
    st.set(-4, 1, 5, "lantern")
    st.set(4, 0, 5, "oak_log")
    st.set(4, 1, 5, "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "throne_top": throne["throne_top"],
        "plaza_center": [0.0, 0.0, 2.5],
        "castle_gate": castle["castle_gate"],
        "billboard_at": [0.0, 5.2, -10.0],
    }


def _build_hero_lane(sets_dir: Path, variant: str, sky: str, seed: int, *, iron_door: bool = False) -> dict[str, list[float]]:
    st = Stage(sky=sky)
    st.add_dressed_plaza(sky=sky, plaza_box=(-10, 6, 10, 10))
    _add_cottage(st, -2, -6, 5, 5, wall="oak_planks", roof="spruce_planks", door_block="iron_block" if iron_door else "dark_oak_planks")
    _add_cottage(st, 6, -6, 5, 5, wall="birch_planks", roof="oak_planks", door_block="dark_oak_planks")
    st.add_territory_grid(x0=-6, z0=0, x1=10, z1=6, step=4, border="red_wool", corner="gold_block")
    st.add_banner_tower(-6, -1, h=5, flag="red_wool", emblem="gold_block")
    for rx in range(-8, 10):
        st.set(rx, -1, 3, "cobblestone")
        st.set(rx, -1, 4, "cobblestone")
    for lx, lz in ((-5, 5), (5, 5), (9, 5)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "door_front": [0.0, 0.0, 0.6],
        "lane_center": [0.0, 0.0, 3.5],
        "neighbor_front": [8.0, 0.0, 0.6],
    }


def _build_castle_siege(sets_dir: Path, variant: str, sky: str, seed: int) -> dict[str, list[float]]:
    st = Stage(sky=sky)
    st.add_dressed_plaza(sky=sky, plaza_box=(-10, 8, 12, 12))
    castle = st.add_castle_backdrop(x0=-11, z0=-11, w=22, h=8, wall="stone_bricks", roof="red_wool")
    # Scattered broken oak gate planks in front of open arch
    for px, pz in ((-1, -8), (1, -7), (0, -6), (-2, -7)):
        st.set(px, 0, pz, "oak_planks")
    st.add_territory_grid(x0=-8, z0=-4, x1=8, z1=6, step=4, border="red_wool", corner="gold_block")
    st.add_banner_tower(-7, -2, h=6, flag="red_wool", emblem="gold_block")
    st.add_banner_tower(6, -2, h=6, flag="red_wool", emblem="gold_block")
    for lx, lz in ((-4, 4), (4, 4)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "castle_gate": castle["castle_gate"],
        "siege_center": [0.0, 0.0, 1.0],
    }


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {
        "castle-plaza-day": _build_castle_plaza(sets_dir, "castle-plaza-day", "day", 601),
        "hero-lane-day": _build_hero_lane(sets_dir, "hero-lane-day", "day", 602, iron_door=False),
        "hero-lane-night": _build_hero_lane(sets_dir, "hero-lane-night", "night", 603, iron_door=True),
        "castle-siege-night": _build_castle_siege(sets_dir, "castle-siege-night", "night", 604),
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    (sets_dir / "anchors.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote 4 monumental sets + spots.json + anchors.json under {sets_dir}")


if __name__ == "__main__":
    main()
