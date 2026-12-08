#!/usr/bin/env python3
"""
sets/build_sets.py — Organic multi-zone village sets for `in-this-town-my-soul-flame-never-lit`:

  1. `village-day` (01..12):
     - Zone 1 (West Farm & Bakery Porch, x=-30..-12): terraced golden wheat crop rows (`wheat[age=7]`),
       composter, hay bales, oak cottage with porch (`z=-8..-3`), curved cobblestone road (`z=3..5`).
     - Zone 2 (Cleric Lantern Walk & Village Well, x=-11..+5): mossy cobblestone well (`x=-3..-1, z=1..3`)
       with sunken water (`y=-1`), lantern posts along north path, glass-windowed cleric sanctuary (`z=-9..-4`).
     - Zone 3 (Stone Clock Tower & Obsidian Rule Pit, x=+6..+22): tall stone-brick clock tower (`x=11..15, z=-11..-7, h=10`)
       with gold bell accent (`bell_at=[13, 8, -9]`) and wallClock mount (`[13.5, 6.2, -6.92]`), plus sunken
       obsidian pit (`x=12..14, z=1..3`) with dark pit rim (`crying_obsidian` + `obsidian`) and open +Z road (`z=4..10`).
     - Zone 4 (Blacksmith Forge & Potion Bench, x=+23..+40): open-front stone-brick forge (`x=27..35, z=-8..-3`)
       with `blast_furnace`, glowing lava hearth, anvil, `brewing_stand`, barrel, and clear +Z street (`z=2..10`).

  2. `village-storm` (13..16):
     - Night sky (`sky="night", fog_near=16, fog_far=68`) over the Clock Tower Square, Snuffed Lantern Walk,
       and Oak Cottages with swinging south doors (`oak_door_lower/upper`) where Marcus & villagers lock up.

  3. `bridge-midnight` (17..25):
     - Night sky (`sky="night", fog_near=14, fog_far=60`) over the East Obsidian Bridge & Midnight Clock Tower:
       curved stone-brick & polished-andesite bridge (`x=4..22, z=2..5, y=-1`) spanning dark obsidian chasm trenches
       on the north side (`z=-2..1`), with towering clock tower directly behind (`x=11..15, z=-10..-6, h=10`)
       for the midnight 12:00 wallClock strike, and completely open `+Z` South camera corridor (`z=5..15`)!

  4. `sunrise-street` (26..27):
     - Warm golden sunrise (`sky="sunset", fog_near=30, fog_far=108`) along a curved cobblestone village street
       with 3 staggered cottages whose doors swing open (`sunrise_doors`), flower beds, and glowing lantern posts.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _add_curved_road(
    st: Stage,
    points: list[tuple[float, float]],
    width: int = 3,
    block_a: str = "cobblestone",
    block_b: str = "dirt_path",
) -> None:
    half = width // 2
    for i in range(len(points) - 1):
        x0, z0 = points[i]
        x1, z1 = points[i + 1]
        steps = max(4, int(math.hypot(x1 - x0, z1 - z0) * 2.5))
        for s in range(steps + 1):
            t = s / steps
            cx = int(round(x0 + (x1 - x0) * t))
            cz = int(round(z0 + (z1 - z0) * t))
            for dx in range(-half, half + 1):
                for dz in range(-half, half + 1):
                    if dx * dx + dz * dz <= (half + 0.6) ** 2:
                        b = block_a if (cx + dx + cz + dz) % 3 == 0 else block_b
                        st.set(cx + dx, -1, cz + dz, b)


def _add_cottage(
    st: Stage,
    x0: int,
    z0: int,
    w: int = 6,
    d: int = 5,
    wall: str = "oak_planks",
    roof: str = "spruce_planks",
    door_open: bool = False,
) -> dict:
    info = st.add_house(x0, z0, w=w, d=d, wall=wall, roof=roof, door=("open" if door_open else True))
    return info


def build_village_day(sets_dir: Path) -> dict:
    st = Stage(sky="day", fog_near=38, fog_far=128)
    st.set_ground(x0=-34, x1=44, z0=-18, z1=16, top="grass_block", path_z=None)

    # Organic winding main cobblestone & dirt_path street from West Farm -> Well -> Clock Square -> East Forge
    _add_curved_road(
        st,
        [(-32, 4), (-22, 4), (-12, 3), (-2, 5), (8, 4), (18, 5), (28, 4), (40, 4)],
        width=3,
        block_a="cobblestone",
        block_b="dirt_path",
    )

    # North treeline kept strictly at z <= -12 so no canopy ever blocks +Z South cameras
    st.add_trees([-30, -20, -10, 2, 22, 38], z=-13, h=5)

    # --- ZONE 1: WEST WHEAT FARM & BAKERY COTTAGE (x=-30..-12) ---
    _add_cottage(st, -29, -9, w=7, d=5, wall="oak_planks", roof="bricks")
    st.add_porch(-29, -4, w=7)
    st.set(-28, 0, -3, "hay_block")
    st.set(-23, 0, -3, "barrel")
    for fx in range(-20, -13):
        for fz in range(-7, -2):
            if fx == -17:
                st.set(fx, -1, fz, "water")
                st.set(fx, -2, fz, "dirt")
            else:
                st.set(fx, -1, fz, "farmland")
                st.set(fx, 0, fz, "wheat")
    st.set(-13, 0, -3, "barrel")
    st.set(-13, 0, -2, "hay_block")
    st.add_lamp(-21, 1, lit=True)

    # --- ZONE 2: CLERIC LANTERN WALK & VILLAGE WELL (x=-11..+5) ---
    _add_cottage(st, -10, -9, w=7, d=5, wall="white_concrete", roof="spruce_planks")
    st.set(-6, 0, -3, "cauldron")
    st.set(-7, 0, -3, "cracked_stone")
    for lx in (-9, -5, 1, 5):
        st.add_lamp(lx, 0, lit=True)

    # Open-rim stone well at x=-3..-1, z=1..3 (no tall corner pillars on +Z side so kid looking in is 100% unblocked!)
    for wx in range(-3, 0):
        for wz in range(1, 4):
            if wx == -2 and wz == 2:
                st.set(wx, -2, wz, "stone_bricks")
                st.set(wx, -1, wz, "water")
                st.set(wx, 0, wz, "air")
            else:
                st.set(wx, -1, wz, "mossy_cobblestone")
                # Low north stone rim only so +Z camera sees straight into water & face
                if wz == 1:
                    st.set(wx, 0, wz, "cobblestone")

    # --- ZONE 3: STONE CLOCK TOWER & OBSIDIAN RULE PIT (x=+6..+22) ---
    ct = st.add_clock_tower(11, z0=-11, h=10)
    # Obsidian pit at x=12..14, z=0..2 (north of road z=4..6 so walking along z=3.6..5.5 has clear ground!)
    for px in range(11, 16):
        for pz in range(-1, 4):
            in_pit = (12 <= px <= 14) and (0 <= pz <= 2)
            if in_pit:
                st.set(px, -3, pz, "obsidian")
                st.set(px, -2, pz, "obsidian" if (px + pz) % 2 == 0 else "obsidian")
                st.set(px, -1, pz, "obsidian")
            else:
                st.set(px, -1, pz, "smooth_stone" if (px + pz) % 2 == 0 else "stone_bricks")
    st.add_lamp(9, -1, lit=True)
    st.add_lamp(17, -1, lit=True)

    # --- ZONE 4: BLACKSMITH FORGE & BLAST FURNACE BENCH (x=+23..+40) ---
    st.fill(26, -1, -8, 36, -1, -2, "cobblestone")
    # Back wall & side pillars only — completely open south front for clear +Z camera!
    st.fill(26, 0, -8, 36, 3, -8, "stone_bricks")
    for px in (26, 36):
        st.fill(px, 0, -8, px, 3, -3, "spruce_log")
    st.fill(25, 4, -9, 37, 4, -2, "dark_oak_planks")
    st.set(29, 0, -6, "furnace")
    st.set(30, 0, -6, "furnace")
    st.set(31, 0, -6, "magma_block")
    st.set(33, 0, -5, "anvil")
    st.set(34, 0, -5, "barrel")
    st.set(34, 1, -5, "cauldron")
    st.set(28, 0, -3, "cauldron")
    st.add_lamp(25, 0, lit=True)
    st.add_lamp(37, 0, lit=True)

    # Flower dressing along south verge (`z=8..10`, soft non-blocking cross blocks)
    for fx in (-26, -14, 4, 20, 32):
        st.set(fx, 0, 8, "poppy")
        st.set(fx + 2, 0, 9, "dandelion")

    Stage.write_variant(sets_dir, "village-day", st.build_voxel("village-day"), backdrop_seed=23)
    return {
        "bell_at": ct["bell_at"],
        "clock_at": [13.5, 6.2, -5.92],
    }


def build_village_storm(sets_dir: Path) -> dict:
    st = Stage(sky="night", fog_near=16, fog_far=68)
    st.set_ground(x0=-20, x1=30, z0=-18, z1=16, top="grass_block", path_z=None)

    _add_curved_road(
        st,
        [(-18, 4), (-8, 3), (2, 4), (13, 4), (26, 4)],
        width=3,
        block_a="cobblestone",
        block_b="mossy_cobblestone",
    )
    st.add_trees([-16, -4, 22, 27], z=-13, h=6)

    # Clock tower on the east side (`x=11..15, z=-11..-7`)
    ct = st.add_clock_tower(11, z0=-11, h=10)

    # Two oak cottages on the west/center with swinging doors (`door_open=True`) so villagers run inside & shut them!
    c1 = _add_cottage(st, -15, -8, w=6, d=5, wall="oak_planks", roof="spruce_planks", door_open=True)
    c2 = _add_cottage(st, -5, -8, w=7, d=5, wall="spruce_planks", roof="bricks", door_open=True)

    # Lantern walk along z=0 (some unlit stone posts, warm pools near houses)
    st.add_lamp(-10, 0, lit=True)
    st.add_lamp(1, 0, lit=False)
    st.add_lamp(8, 0, lit=True)
    st.add_lamp(18, 0, lit=False)

    Stage.write_variant(sets_dir, "village-storm", st.build_voxel("village-storm"), backdrop_seed=47)
    return {
        "storm_doors": [c1["door_at"], c2["door_at"]],
        "storm_bell_at": ct["bell_at"],
        "storm_clock_at": [13.5, 6.2, -5.92],
    }


def build_bridge_midnight(sets_dir: Path) -> dict:
    st = Stage(sky="night", fog_near=14, fog_far=60)
    st.set_ground(x0=-8, x1=32, z0=-18, z1=16, top="podzol", path_z=None)

    # Approach road leading onto the stone & obsidian bridge at y=0 (x=4..22, z=2..5)
    _add_curved_road(
        st,
        [(-6, 4), (2, 4), (13, 3), (24, 4), (30, 4)],
        width=3,
        block_a="stone_bricks",
        block_b="smooth_stone",
    )

    # Towering Clock Tower directly behind the bridge (`x=11..15, z=-10..-6, h=10`) so clock face is visible behind them!
    st.add_clock_tower(11, z0=-10, h=10)

    # Deep Obsidian Pit Chasm flanking the NORTH side of the bridge (`x=7..19, z=-3..1`) so pit danger is unmistakable
    # while keeping the SOUTH side (`z=2..14`) 100% solid & open for +Z cameras and hero footsteps!
    for x in range(7, 20):
        for z in range(-3, 2):
            if 8 <= x <= 18 and -2 <= z <= 0:
                st.set(x, -3, z, "obsidian")
                st.set(x, -2, z, "obsidian" if (x + z) % 3 == 0 else "air")
                st.set(x, -1, z, "air")
            else:
                st.set(x, -1, z, "obsidian" if (x + z) % 2 == 0 else "cracked_stone")

    # Bridge deck & low north parapet blocks (`x=8..18, z=2..5`)
    for x in range(8, 19):
        for z in range(2, 6):
            st.set(x, -1, z, "stone_bricks" if (x + z) % 2 == 0 else "smooth_stone")
        if x in (8, 13, 18):
            st.set(x, 0, 1, "cracked_stone")
            st.set(x, 1, 1, "lantern")

    # Dark pine trees strictly far north (`z=-13`) and far east/west flanks (`z=11`, outside center camera cone)
    for px, pz, h in [(-4, -12, 6), (4, -12, 7), (22, -12, 7), (28, -12, 6), (-5, 11, 5), (27, 11, 5)]:
        for yy in range(0, h):
            st.set(px, yy, pz, "spruce_log")
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                if abs(dx) + abs(dz) <= 3:
                    st.set(px + dx, h - 1, pz + dz, "spruce_leaves")
                    if abs(dx) <= 1 and abs(dz) <= 1:
                        st.set(px + dx, h, pz + dz, "spruce_leaves")
        st.set(px, h + 1, pz, "spruce_leaves")

    Stage.write_variant(sets_dir, "bridge-midnight", st.build_voxel("bridge-midnight"), backdrop_seed=73)
    return {
        "bridge_clock_at": [13.5, 6.2, -4.92],
    }


def build_sunrise_street(sets_dir: Path) -> list[list[int]]:
    st = Stage(sky="sunset", fog_near=32, fog_far=112)
    st.set_ground(x0=-24, x1=28, z0=-18, z1=16, top="grass_block", path_z=None)

    _add_curved_road(
        st,
        [(-22, 5), (-12, 3), (-2, 3), (8, 3), (18, 4), (26, 4)],
        width=3,
        block_a="cobblestone",
        block_b="dirt_path",
    )
    st.add_trees([-18, -8, 12, 22], z=-13, h=5)

    c1 = _add_cottage(st, -17, -6, w=6, d=5, wall="oak_planks", roof="spruce_planks", door_open=True)
    c2 = _add_cottage(st, -6, -7, w=7, d=5, wall="white_concrete", roof="bricks", door_open=True)
    c3 = _add_cottage(st, 5, -6, w=6, d=5, wall="oak_planks", roof="oak_planks", door_open=True)

    st.add_lamp(-10, 0, lit=True)
    st.add_lamp(2, 0, lit=True)
    st.add_lamp(14, 0, lit=True)

    for fx in range(-18, 22, 4):
        st.set(fx, 0, 8, "poppy")
        st.set(fx + 1, 0, 9, "dandelion")

    Stage.write_variant(sets_dir, "sunrise-street", st.build_voxel("sunrise-street"), backdrop_seed=93)
    return [c1["door_at"], c2["door_at"], c3["door_at"]]


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sets_dir = proj_dir / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    # Remove scaffold starter sets if present
    for old in ("scene-a", "scene-b", "scene-c"):
        for ext in (".voxel.json", ".backdrop.json"):
            (sets_dir / f"{old}{ext}").unlink(missing_ok=True)

    day_meta = build_village_day(sets_dir)
    storm_meta = build_village_storm(sets_dir)
    bridge_meta = build_bridge_midnight(sets_dir)
    sunrise_doors = build_sunrise_street(sets_dir)

    shot_sets = {
        **{f"{i:02d}": "village-day" for i in range(1, 13)},
        **{f"{i:02d}": "village-storm" for i in range(13, 17)},
        **{f"{i:02d}": "bridge-midnight" for i in range(17, 26)},
        "26": "sunrise-street",
        "27": "sunrise-street",
    }
    Stage.write_anchors(
        sets_dir,
        "village-day",
        [f"{i:02d}" for i in range(1, 28)],
        {"hero": [-24.0, 0.0, 4.0], "maya": [10.0, 0.0, 3.8]},
        shot_sets=shot_sets,
    )
    spots = {
        **day_meta,
        **storm_meta,
        **bridge_meta,
        "sunrise_doors": sunrise_doors,
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print("Built 4 sets (village-day, village-storm, bridge-midnight, sunrise-street) + spots.json")


if __name__ == "__main__":
    main()
