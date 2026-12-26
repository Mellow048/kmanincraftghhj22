#!/usr/bin/env python3
"""Build 4 completely unique ServerLore SMP sets for `the-player-who-planted-a-thousand-signs`:
  - `spawn-meadow-day`: Sunny SMP spawn meadow + river bridge + concentric 16-sign ring (`st.add_sign_ring()`)!
  - `crater-night`: Blue-hour blown-up TNT bridge crater (`cobbled_deepslate` + `obsidian` pit + lanterns)!
  - `pier-day`: Bright waterfront boardwalk pier + spruce dock pillars + quartz cabin!
  - `spawn-dawn-circle`: Celebratory spawn plaza + welcome ring + giant `1000 SIGNS` billboard!
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_cabin(st: Stage, x0: int, z0: int, w: int = 6, d: int = 5, h: int = 4, *,
               wall: str = "quartz_block", trim: str = "spruce_log", roof: str = "light_blue_wool") -> None:
    for x in range(x0, x0 + w):
        for z in range(z0, z0 + d):
            st.set(x, -1, z, "cobblestone")
            edge = x in (x0, x0 + w - 1) or z in (z0, z0 + d - 1)
            corner = x in (x0, x0 + w - 1) and z in (z0, z0 + d - 1)
            if not edge:
                continue
            for y in range(0, h):
                if corner:
                    st.set(x, y, z, trim)
                elif z == z0 + d - 1 and x == x0 + w // 2 and y in (0, 1):
                    st.set(x, y, z, "oak_planks")
                elif y == 1 and (x in (x0 + 1, x0 + w - 2) or z == z0 + d // 2):
                    st.set(x, y, z, "glass")
                else:
                    st.set(x, y, z, wall)
    for step in range(0, (d + 1) // 2 + 1):
        ry = h + step
        for x in range(x0 - 1, x0 + w + 1):
            for z in (z0 + step - 1, z0 + d - step):
                st.set(x, ry, z, roof)
    st.set(x0 + w // 2, 2, z0 + d - 1, "lantern")


def _build_spawn_meadow(sets_dir: Path, variant: str, *, celebrate: bool, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    # Clear sunny river cutting across back edge with arched oak bridge
    for x in range(-12, 13):
        for z in (-7, -6, -5):
            st.set(x, -1, z, "water")
    for x in (-2, -1, 0, 1, 2):
        for z in (-7, -6, -5):
            st.set(x, 0, z, "oak_planks")
    # Concentric ring of 14 colorful wooden signs around Leo!
    st.add_sign_ring(cx=0, cz=1, radius=4.6, count=14)
    # Stone-brick welcome arch behind bridge
    for ay in range(0, 5):
        st.set(-3, ay, -9, "stone_bricks")
        st.set(3, ay, -9, "stone_bricks")
    for ax in range(-3, 4):
        st.set(ax, 5, -9, "quartz_block" if celebrate else "stone_bricks")
    st.add_banner_tower(-8, -3, h=5, flag="light_blue_wool" if celebrate else "yellow_wool", emblem="gold_block")
    st.add_banner_tower(7, -3, h=5, flag="emerald_block" if celebrate else "orange_wool", emblem="gold_block")
    if celebrate:
        for fx, fz in ((-6, 5), (-4, 6), (4, 6), (6, 5)):
            st.set(fx, 0, fz, "poppy" if fx < 0 else "dandelion")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "ring_center": [0.0, 0.0, 1.0],
        "bridge_front": [0.0, 0.0, -4.0],
        "billboard_at": [0.0, 5.2, -9.0],
    }


def _build_crater_night(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="night")
    st.add_dressed_plaza(sky="night", plaza_box=(-12, 11, 12, 12))
    # Blown-up TNT crater ring across center-back
    for x in range(-6, 7):
        for z in range(-6, 1):
            d2 = x * x + (z + 3) * (z + 3)
            if d2 <= 16:
                st.set(x, -1, z, "obsidian" if d2 <= 4 else "cobbled_deepslate")
                if d2 <= 7:
                    st.set(x, 0, z, "air")
            elif d2 <= 24:
                st.set(x, -1, z, "gravel" if (x + z) % 2 == 0 else "dirt")
    # Broken bridge stubs
    for x in (-4, -3, 3, 4):
        for z in (-7, -6):
            st.set(x, 0, z, "oak_planks")
    # Half sign ring left behind along crater edge
    st.add_sign_ring(cx=0, cz=1, radius=5.2, count=8)
    for lx, lz in ((-5, 4), (5, 4), (-2, 1)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "soul_lantern" if lx < 0 else "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "crater_rim": [0.0, 0.0, 1.6],
        "crater_center": [0.0, 0.0, -3.0],
    }


def _build_pier_day(sets_dir: Path, variant: str, *, seed: int) -> dict[str, list[float]]:
    st = Stage(sky="day")
    st.add_dressed_plaza(sky="day", plaza_box=(-12, 11, 12, 12))
    # Bright coastal water harbor in background with spruce boardwalk pier!
    for x in range(-12, 13):
        for z in range(-10, -2):
            st.set(x, -1, z, "water")
    for x in range(-8, 9):
        for z in range(-3, 5):
            st.set(x, -1, z, "spruce_planks" if (x + z) % 2 == 0 else "oak_planks")
    # Newly rebuilt bright quartz cabin sitting right on the pier!
    _add_cabin(st, -3, -8, 7, 5, 5, wall="quartz_block", trim="spruce_log", roof="light_blue_wool")
    st.add_banner_tower(-8, 0, h=5, flag="emerald_block", emblem="gold_block")
    st.add_banner_tower(7, 0, h=5, flag="light_blue_wool", emblem="gold_block")
    for lx, lz in ((-5, 3), (5, 3)):
        st.set(lx, 0, lz, "oak_log")
        st.set(lx, 1, lz, "lantern")
    Stage.write_variant(sets_dir, variant, st.build_voxel(variant), backdrop_seed=seed)
    return {
        "pier_center": [0.0, 0.0, 2.5],
        "cabin_front": [0.0, 0.0, -2.5],
        "billboard_at": [0.0, 5.4, -3.0],
    }


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    spots = {
        "spawn-meadow-day": _build_spawn_meadow(sets_dir, "spawn-meadow-day", celebrate=False, seed=401),
        "crater-night": _build_crater_night(sets_dir, "crater-night", seed=402),
        "pier-day": _build_pier_day(sets_dir, "pier-day", seed=403),
        "spawn-dawn-circle": _build_spawn_meadow(sets_dir, "spawn-dawn-circle", celebrate=True, seed=404),
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    (sets_dir / "anchors.json").write_text(json.dumps({"defaultSet": "spawn-meadow-day"}, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(spots)} ServerLore sets")


if __name__ == "__main__":
    main()
