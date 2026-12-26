#!/usr/bin/env python3
"""Build 4 completely distinct, monumental voxel sets for `in-this-town-every-lie-shrinks-your-house`:
  - `mayor-plaza-day`: Bright quartz plaza + Nico's tall 3-story spruce bakery + Mayor Vex's pathetic 2x2 oak box!
  - `mayor-plaza-shed`: Same plaza with Vex's mid-sized shed (used during the Act-1 shrink gag & 2-year-ago flashback!).
  - `shrink-street-night`: Dramatic lantern-lit cobblestone rowhouse lane + brick market chest + watch-bell gable!
  - `truth-court-day`: Sunlit circular quartz & gold amphitheater + confession podium + emerald banners + Vex's restored 3-story manor!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_box_house(
    st: Stage, x0: int, z0: int, w: int, d: int, h: int, *,
    wall: str = "oak_planks", trim: str = "oak_log", roof: str = "spruce_planks",
    door_block: str = "dark_oak_planks", glass: str = "glass",
) -> None:
    """Build a solid Minecraft house of exact size (w x d x h) with peaked roof and corner logs."""
    for x in range(x0, x0 + w):
        for z in range(z0, z0 + d):
            st.set(x, -1, z, "cobblestone")
            edge = x in (x0, x0 + w - 1) or z in (z0, z0 + d - 1)
            corner = (x in (x0, x0 + w - 1)) and (z in (z0, z0 + d - 1))
            if not edge:
                continue
            for y in range(0, h):
                if corner:
                    st.set(x, y, z, trim)
                elif z == z0 + d - 1 and x == x0 + w // 2 and y in (0, 1):
                    st.set(x, y, z, door_block)
                elif h >= 3 and y in (1, 4) and (x == x0 + 1 or x == x0 + w - 2 or z == z0 + d // 2):
                    st.set(x, y, z, glass)
                else:
                    st.set(x, y, z, wall)
    roof_layers = max(1, (min(w, d) + 1) // 2)
    for step in range(0, roof_layers + 1):
        ry = h + step
        for x in range(x0 - 1, x0 + w + 1):
            for z in (z0 + step - 1, z0 + d - step):
                if z0 - 1 <= z <= z0 + d:
                    st.set(x, ry, z, roof)
    if w >= 3 and h >= 2:
        st.set(x0 + w // 2, min(h - 1, 2), z0 + d - 1, "lantern")


def _add_tiny_box(st: Stage, x0: int, z0: int, w: int = 3, d: int = 3, h: int = 2) -> None:
    """Mayor Vex's tiny comedic wooden broom-closet box."""
    for x in range(x0, x0 + w):
        for z in range(z0, z0 + d):
            st.set(x, -1, z, "dirt")
            for y in range(0, h):
                if x == x0 + w // 2 and z == z0 + d - 1 and y == 0:
                    continue
                if x in (x0, x0 + w - 1) or z in (z0, z0 + d - 1):
                    st.set(x, y, z, "oak_planks")
            st.set(x, h, z, "spruce_planks")
    st.set(x0 + w // 2, h, z0 + d - 1, "lantern")


def _add_quartz_plaza_floor(st: Stage, x0: int, z0: int, x1: int, z1: int) -> None:
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            chk = ((x // 2) + (z // 2)) % 2 == 0
            st.set(x, -1, z, "quartz_block" if chk else "smooth_stone")


def _build_mayor_plaza(sets_dir: Path, variant: str, *, mode: str, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-11, 10, 12, 12))
    _add_quartz_plaza_floor(st, -9, -2, 9, 8)
    # Left side: Nico's tall sunlit 3-story spruce bakery
    _add_box_house(st, -10, -7, 6, 6, 6, wall="spruce_planks", trim="dark_oak_log", roof="bricks", door_block="oak_planks")
    # Center-right: Mayor Vex's house depending on lie state!
    if mode == "box":
        _add_tiny_box(st, 1, -4, 3, 3, 2)
    elif mode == "shed":
        _add_box_house(st, 0, -5, 4, 4, 3, wall="oak_planks", trim="oak_log", roof="spruce_planks")
    else:
        _add_box_house(st, -1, -7, 7, 6, 7, wall="quartz_block", trim="gold_block", roof="light_blue_wool", door_block="oak_planks")
    # Low stone counter for ledger slam!
    for cx in (-2, -1, 0):
        st.set(cx, 0, 2, "smooth_stone")
        st.set(cx, 1, 2, "oak_planks")
    # Banner poles + gold/flower planters
    st.add_banner_tower(-8, 4, h=5, flag="yellow_wool", emblem="gold_block")
    st.add_banner_tower(7, 4, h=5, flag="emerald_block", emblem="gold_block")
    for px, pz in ((-4, 5), (4, 5), (-7, -1), (6, -1)):
        st.set(px, 0, pz, "stone_bricks")
        st.set(px, 1, pz, "poppy" if px < 0 else "dandelion")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "plaza_center": [0.0, 0.0, 3.6],
        "counter_spot": [-1.0, 0.0, 3.0],
        "vex_box": [2.0, 0.0, -0.5],
        "billboard_at": [2.0, 4.9, -4.5],
    }


def _build_shrink_street(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="night")
    st.add_dressed_plaza(sky="night", plaza_box=(-11, 10, 12, 12))
    # Cobblestone night alley with crooked brick/spruce rowhouses
    for x in range(-10, 11):
        for z in range(0, 7):
            st.set(x, -1, z, "cobblestone" if (x + z) % 2 == 0 else "stone_bricks")
    _add_box_house(st, -10, -7, 6, 5, 5, wall="bricks", trim="dark_oak_log", roof="spruce_planks")
    _add_box_house(st, 5, -7, 6, 5, 5, wall="spruce_planks", trim="oak_log", roof="bricks")
    # Tiny shrinking oak shack in the center
    _add_tiny_box(st, -1, -5, 3, 3, 2)
    # Market brick stall framing animated raw.chests at (-2, 0, -1)
    st.set(-3, 0, -1, "bricks")
    st.set(-1, 0, -1, "bricks")
    # Watch-bell gable on left
    st.set(-5, 0, 1, "oak_log")
    st.set(-5, 1, 1, "oak_log")
    st.set(-5, 2, 1, "oak_log")
    st.set(-5, 3, 1, "gold_block")
    # Warm glowing street lanterns (grounded on oak_log pillars!)
    for lx, lz in ((-6, 4), (-2, 4), (3, 4), (7, 4)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "lane_center": [0.0, 0.0, 2.5],
        "chest_front": [-2.0, 0.0, 0.4],
        "shack_front": [0.0, 0.0, -1.0],
        "bell_spot": [-4.5, 0.0, 2.0],
    }


def _build_truth_court(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    # Sunlit circular quartz & gold amphitheater
    for x in range(-9, 10):
        for z in range(-4, 9):
            dist2 = x * x + (z - 2) * (z - 2)
            if dist2 <= 64:
                st.set(x, -1, z, "quartz_block" if dist2 <= 36 else "gold_block" if dist2 <= 42 else "birch_planks")
            if 52 <= dist2 <= 66 and z < 5:
                st.set(x, 0, z, "quartz_block")
    # Restored grand 3-story quartz & gold manor behind the confession podium!
    _add_box_house(st, -3, -10, 7, 6, 7, wall="quartz_block", trim="gold_block", roof="emerald_block", door_block="oak_planks")
    # Confession podium
    st.set(0, 0, -1, "oak_log")
    st.set(0, 1, -1, "gold_block")
    # Emerald banner towers flanking the manor
    st.add_banner_tower(-7, -3, h=6, flag="emerald_block", emblem="gold_block")
    st.add_banner_tower(6, -3, h=6, flag="emerald_block", emblem="gold_block")
    # Flower rings
    for fx, fz in ((-4, 3), (-3, 5), (3, 5), (4, 3)):
        st.set(fx, 0, fz, "dandelion" if fx < 0 else "poppy")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "podium_front": [0.0, 0.0, 0.6],
        "court_center": [0.0, 0.0, 3.6],
        "manor_front": [0.0, 0.0, -3.2],
        "billboard_at": [0.0, 5.4, -3.2],
    }


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {
        "mayor-plaza-box": _build_mayor_plaza(sets_dir, "mayor-plaza-box", mode="box", seed=101),
        "mayor-plaza-shed": _build_mayor_plaza(sets_dir, "mayor-plaza-shed", mode="shed", seed=102),
        "mayor-plaza-manor": _build_mayor_plaza(sets_dir, "mayor-plaza-manor", mode="manor", seed=103),
        "shrink-street-night": _build_shrink_street(sets_dir, "shrink-street-night", seed=201),
        "truth-court-day": _build_truth_court(sets_dir, "truth-court-day", seed=301),
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    anchors = {"mayor-plaza-box": [0.0, 0.0, 2.0], "truth-court-day": [0.0, 0.0, 2.0]}
    (sets_dir / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(spots)} sets + spots.json + anchors.json")


if __name__ == "__main__":
    main()
