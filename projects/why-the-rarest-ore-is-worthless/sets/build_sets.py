#!/usr/bin/env python3
"""
Remastered zero-clip sets for `why-the-rarest-ore-is-worthless` (`explainer`):
  - Sets built strictly behind +Z camera corridor so cameras never hit north/south enclosed walls.
  - Zero actors buried in slabs/gold podiums/water/stalls (fixes ALL INSIDE_BLOCK).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def build_mine(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=14, fog_far=44)
    st.set_ground(x0=-12, x1=12, z0=-10, z1=14, top="cobblestone", path_z=None)
    st.fill(-12, -2, -10, 12, -2, 14, "stone")
    st.fill(-12, -1, -10, 12, -1, 14, "deepslate_bricks")
    # Rock face wall strictly north at z=-4 with emerald & diamond veins facing +Z
    st.fill(-9, 0, -4, 9, 5, -4, "stone")
    st.fill(-9, 5, -4, 9, 5, 1, "deepslate_bricks")
    for sx in (-9, 9):
        st.fill(sx, 0, -4, sx, 4, 2, "stone")
    # Emerald vein left-center (-1..0, y=1..2, z=-4) & Diamond vein right (3..4, y=1..2, z=-4)
    st.set(0, 1, -4, "emerald_block")
    st.set(-1, 2, -4, "emerald_block")
    st.set(0, 2, -4, "emerald_block")
    st.set(3, 1, -4, "diamond_block")
    st.set(3, 2, -4, "diamond_block")
    st.set(4, 2, -4, "diamond_block")
    st.set(-4, 2, -4, "diamond_block")
    st.set(-6, 3, -3, "lantern")
    st.set(6, 3, -3, "lantern")
    st.set(-3, 0, -2, "gravel")
    st.set(2, 0, -1, "gravel")
    Stage.write_variant(sets_dir, "mine", st.build_voxel("mine"), backdrop_seed=91)


def build_hall(sets_dir: Path) -> None:
    st = Stage(sky="day", fog_near=28, fog_far=82)
    st.set_ground(x0=-16, x1=16, z0=-12, z1=16, top="quartz_block", path_z=None)
    st.fill(-16, -2, -12, 16, -2, 16, "stone_bricks")
    # Flush gold & emerald floor trim at y=-1 (walkable y=0!)
    st.fill(-4, -1, -4, 4, -1, 4, "smooth_stone")
    st.fill(-1, -1, -3, 1, -1, -1, "gold_block")
    # Flush water pool east (x=5..8, y=-1, z=-1..2)
    st.fill(5, -1, -1, 8, -1, 2, "light_blue_glass")
    st.fill(4, -1, -2, 9, -1, -2, "stone_bricks")

    # North banner & bread counter wall at z=-5 (facing +Z cleanly!)
    st.fill(-12, 0, -6, 12, 5, -6, "quartz_block")
    st.fill(-12, 5, -6, 12, 5, 0, "oak_planks")
    for px in (-10, 10):
        st.set(px, 3, -5, "lantern")
    st.fill(-2, 0, -4, 2, 0, -4, "oak_planks")
    st.set(-1, 1, -4, "gold_block")
    st.set(0, 1, -4, "oak_planks")
    st.set(1, 1, -4, "gold_block")

    # Sterling's Redstone Printer west (-5..-3, z=-3..-1)
    st.fill(-5, 0, -3, -3, 2, -2, "stone_bricks")
    st.set(-4, 1, -1, "gold_block")
    st.set(-3, 1, -1, "emerald_block")

    # Giant Emerald Vault stacks north-east (x=5..9, y=0..3, z=-5..-3)
    st.fill(5, 0, -5, 9, 2, -3, "emerald_block")
    st.set(7, 3, -4, "gold_block")
    st.set(5, 3, -3, "lantern")
    st.set(9, 3, -3, "lantern")

    # Villager trading stalls far west (x=-10..-9) leaving trader spot x=-7.2 clean in air!
    for sz in (-2, 1, 4):
        st.fill(-10, 0, sz, -9, 2, sz, "oak_planks")
        st.set(-8, 2, sz, "lantern")

    v = st.build_voxel("hall")
    v["mobs"] = [
        {"id": "trader1", "mob": "villager", "overlays": ["type/plains", "profession/farmer"], "at": [-6.8, 0.0, 0.2], "facing": -90, "action": "idle"},
        {"id": "trader2", "mob": "villager", "overlays": ["type/plains", "profession/librarian"], "at": [-6.8, 0.0, 3.2], "facing": -90, "action": "idle"},
    ]
    Stage.write_variant(sets_dir, "hall", v, backdrop_seed=92)


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    build_mine(sets_dir)
    build_hall(sets_dir)

    spots = {
        "mine_vein": [0.0, 1.5, -3.6],
        "diamond_vein": [3.5, 1.5, -3.6],
        "felint_mine": [0.0, 0.0, -2.0],
        "felint_hall": [-1.4, 0.0, 1.8],
        "sterling_hall": [1.4, 0.0, 1.6],
        "printer_ctrl": [-3.0, 1.0, -0.5],
        "sterling_printer": [-2.0, 0.0, 0.4],
        "vault_center": [7.0, 1.5, -3.5],
        "bread_counter": [0.0, 1.2, -3.6],
        "trader_spot": [-5.2, 0.0, 1.8],
        "zv_spot": [-4.4, 0.0, 3.0],
        "water_pool": [6.5, 0.0, 0.5],
        "sign_wall": [0.0, 0.0, -2.8],
    }

    shot_sets = {}
    for i in range(1, 26):
        sid = f"{i:02d}"
        if i in (2, 4, 5, 6, 20, 21):
            shot_sets[sid] = "mine"
        else:
            shot_sets[sid] = "hall"

    Stage.write_anchors(
        sets_dir,
        "hall",
        [f"{i:02d}" for i in range(1, 26)],
        {"felint": spots["felint_hall"], "sterling": spots["sterling_hall"]},
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print(f"wrote zero-clip mine/hall sets for why-the-rarest-ore-is-worthless ({len(shot_sets)} shots)")


if __name__ == "__main__":
    main()
