#!/usr/bin/env python3
"""
Reusable Set Builders (`templates/reusable/set_builders.py`).

Every builder returns `(stage, spots)` using verified `Stage` methods so weak models
never build flat 1-line ruler villages, grass-poking indoor floors, or wall-blocked cameras:
  - `build_organic_village(...)`: curving paths, staggered multi-depth cottages, cobblestone well, optional mud pen
  - `build_house_interior(...)`: enclosed cozy bedroom + dining kitchen (`plate_iron` tables, stove) + subfloor protection
  - `build_cavern_village(...)`: vaulted tiered cave with waterfall, lavafall, ore veins, and recessed dwellings
  - `build_storytime_bedroom(...)`: widescreen `16:9` gamer bedroom + desk slab + warm window + subfloor protection
  - `build_smp_spawn_plaza(...)`: colorful cobblestone SMP spawn plaza + personal clue cabin down the trail
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def build_organic_village(
    *,
    fog_near: int = 20,
    fog_far: int = 52,
    sky: str = "day",
    mud_pen: bool = False,
    campfire: bool = True,
) -> tuple[Stage, dict[str, list[float]]]:
    """Curving organic multi-zone neighborhood with staggered Z-depths (zero flat straight-line villages)."""
    st = Stage(sky=sky, fog_near=fog_near, fog_far=fog_far)
    st.set_ground(x0=-56, x1=56, z0=-44, z1=44, path_z=(3, 7), path_block="dirt_path")
    # Winding cobble square & bend dipping forward around central well
    st.fill(-6, -1, 1, 8, -1, 8, "cobblestone")
    st.fill(8, -1, 4, 22, -1, 6, "dirt_path")
    st.fill(-22, -1, 2, -12, -1, 5, "dirt_path")

    # Central cobblestone town well (open foreground side so +Z cameras stay clear!)
    st.fill(0, 0, -2, 2, 0, 0, "cobblestone")
    st.set(1, 0, -1, "water")
    st.set(0, 1, -2, "oak_log")
    st.set(2, 1, -2, "oak_log")
    st.set(0, 2, -2, "oak_log")
    st.set(2, 2, -2, "oak_log")
    st.fill(0, 3, -2, 2, 3, 0, "spruce_planks")
    st.set(1, 2, -1, "lantern_hang")

    # Staggered cottages at mixed Z-depths and wood/brick palettes
    h_west = st.add_house(-22, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    h_north = st.add_house(-10, z0=-8, w=7, d=5, wall="birch_planks", roof="bricks", door=True)
    h_east = st.add_house(10, z0=-4, w=7, d=5, wall="spruce_planks", roof="oak_planks", door="open")
    h_far = st.add_house(24, z0=-7, w=6, d=5, wall="cobblestone", roof="spruce_planks", door=True)

    # Organic trees, flower patches, and warm street lanterns
    st.add_trees([-28, -15, -3, 7, 19, 33], z=-11, h=5)
    st.add_trees([-26, 35], z=-7, h=4)
    st.add_tree_ring(x0=-28, x1=32, z_back=-13, z_front=20)
    st.add_lamp(-7, 2, lit=True)
    st.add_lamp(9, 2, lit=True)
    st.add_lamp(21, 2, lit=True)
    for fx, fz, flw in ((-4, 1, "poppy"), (-3, 0, "dandelion"), (6, 1, "poppy"), (7, 0, "poppy")):
        st.set(fx, 0, fz, flw)

    spots: dict[str, list[float]] = {
        "plaza": [1.0, 0.0, 4.8],
        "well_front": [1.5, 0.0, 2.6],
        "west_front": h_west["front"],
        "west_door": h_west["door_at"],
        "north_front": h_north["front"],
        "east_front": h_east["front"],
        "east_door": h_east["door_at"],
        "far_front": h_far["front"],
    }
    if campfire:
        st.set(-3, 0, 2, "campfire")
        spots["campfire"] = [-3.0, 0.0, 3.8]
    if mud_pen:
        st.fill(-16, -1, -2, -12, -1, 1, "mud")
        st.set(-14, 0, -2, "hay_block")
        st.set(-15, 0, -2, "water_cauldron")
        spots["mud_pool"] = [-14.0, 0.0, 1.5]
    return st, spots


def build_house_interior(
    *,
    cx: int = 34,
    z0: int = -5,
    w: int = 12,
    d: int = 9,
    sky: str = "day",
) -> tuple[Stage, dict[str, list[float]]]:
    """Enclosed wooden house interior (`bed` + `kitchen` dining table & stove) with subfloor protection."""
    x0 = cx - w // 2
    st = Stage(sky=sky, fog_near=18, fog_far=52)
    st.add_interior_subfloor(x0 - 26, z0 - 26, x0 + w + 26, z0 + d + 26)
    spots = st.add_house_interior(cx=cx, z0=z0, w=w, d=d)
    # Ground the wall-side lantern (vanilla lanterns only mount top/bottom).
    st.set(cx, 2, z0 - 1, "oak_log")
    # Extra homey accents safely kept clear of walkable lanes & plates
    st.set(x0 + 1, 0, z0 + 3, "bookshelf")
    st.set(x0 + 1, 1, z0 + 3, "potted_poppy")
    # Clear the nightstand (oak_planks + lantern at x0+3, z0+1) so interactive chests never fail INSIDE_BLOCK.
    spots["chest_at"] = [float(x0 + 4), 0.0, float(z0 + 1)]
    return st, spots


def build_cavern_village(
    *,
    x0: int = -34,
    x1: int = 34,
    z0: int = -30,
    z1: int = 30,
    ceil_y: int = 11,
    with_village: bool = True,
    sky: str = "night",
    fog_near: int = 14,
    fog_far: int = 40,
) -> tuple[Stage, dict[str, list[float]]]:
    """Multi-tier arched underground cavern with waterfall, lavafall, ore veins & recessed dwellings."""
    st = Stage(sky=sky, fog_near=fog_near, fog_far=fog_far)
    spots = st.add_cavern(x0=x0, x1=x1, z0=z0, z1=z1, ceil_y=ceil_y, with_village=with_village)
    return st, spots


def build_storytime_bedroom(
    *,
    cx: int = 0,
    z0: int = -5,
    w: int = 12,
    d: int = 9,
    desk_x: float = -2.0,
    desk_z: float = -0.5,
    sky: str = "day",
) -> tuple[Stage, dict[str, list[float]]]:
    """Cozy 16:9 creator bedroom for StoryTime computer/night-grind scenes (side desk + open +Z camera lane)."""
    x0 = cx - w // 2
    st = Stage(sky=sky, fog_near=18, fog_far=52)
    st.add_interior_subfloor(x0 - 8, z0 - 6, x0 + w + 8, z0 + d + 20)
    spots = st.add_house_interior(cx=cx, z0=z0, w=w, d=d)
    dx, dz = int(round(desk_x)), int(round(desk_z))
    # Place gaming desk slightly angled along left indoor zone so +Z cameras see face, hands & monitor cleanly
    st.fill(dx, 0, dz - 1, dx, 0, dz + 1, "spruce_planks")
    st.set(dx - 1, 0, dz - 2, "bookshelf")
    st.set(dx - 1, 1, dz - 2, "lantern")
    st.add_trees([-14, -10, 10, 14], z=z0 - 4, h=5)
    spots.update({
        "desk_top": [float(dx + 0.5), 1.0, float(dz + 0.5)],
        "actor_at_desk": [float(dx + 2.0), 0.0, float(dz + 0.8)],
        "monitor_look": [float(dx + 0.5), 1.4, float(dz + 0.5)],
        "bedroom_mid": [float(cx + 1.2), 0.0, float(z0 + 5.6)],
    })
    return st, spots


def build_smp_spawn_plaza(
    *,
    sky: str = "day",
    fog_near: int = 20,
    fog_far: int = 52,
) -> tuple[Stage, dict[str, list[float]]]:
    """Bright Film #4-density SMP spawn crossroads: deep ground, stone plaza, houses, lamps, flowers & 360° tree ring."""
    st = Stage(sky=sky, fog_near=fog_near, fog_far=fog_far)
    st.set_ground(x0=-30, x1=30, z0=-24, z1=24, path_z=(2, 7), path_block="cobblestone")
    # Plaza circle paving with mossy accents
    st.fill(-6, -1, 0, 6, -1, 8, "stone_bricks")
    for x in range(-6, 7, 3):
        for z in range(0, 9, 3):
            st.set(x, -1, z, "mossy_cobblestone")
    h1 = st.add_house(-8, z0=-5, w=6, d=5, wall="oak_planks", roof="bricks", door=True)
    h2 = st.add_house(0, z0=-8, w=6, d=5, wall="spruce_planks", roof="cobblestone", door="open")
    cabin = st.add_house(11, z0=-4, w=6, d=5, wall="birch_planks", roof="spruce_planks", door=True)
    lit = sky != "day"
    st.add_lamp(-3, 2, lit=lit)
    st.add_lamp(5, 2, lit=lit)
    st.add_lamp(10, 2, lit=lit)
    for fx, fz, flw in ((-5, 1, "potted_poppy"), (6, 1, "poppy"), (-4, 8, "dandelion"), (7, 8, "poppy")):
        st.set(fx, 0, fz, flw)
    st.add_tree_ring(x0=-20, x1=22, z_back=-13, z_front=18)
    return st, {
        "spawn_center": [0.5, 0.0, 4.8],
        "h1_front": h1["front"],
        "h2_front": h2["front"],
        "cabin_front": cabin["front"],
        "cabin_door": cabin["door_at"],
    }


def build_town_porch_and_doors(
    *,
    sky: str = "night",
    fog_near: int = 16,
    fog_far: int = 48,
) -> tuple[Stage, dict[str, list[float]]]:
    """Hero porch house + neighbor post door + table/porch rail + square lantern with open +Z camera lane.

    Eliminates 100% of empty grass door kicks, invisible porch rails, and brick-wall camera blocks.
    """
    st = Stage(sky=sky, fog_near=fog_near, fog_far=fog_far)
    st.set_ground(x0=-52, x1=56, z0=-42, z1=44, path_z=(3, 7), path_block="cobblestone")
    # Hero timber cottage with open carved doorway (z=-1) & wooden porch deck + display rail table
    hero_h = st.add_house(-8, z0=-5, w=7, d=5, wall="spruce_planks", roof="oak_planks", door="open")
    st.fill(-8, -1, 0, -2, -1, 2, "oak_planks")
    # Porch rail / exterior table block at [-2, 0, 1] -> safe y=1.02 top surface for bundle/bread/lantern props
    st.set(-2, 0, 1, "oak_planks")
    # Neighbor brick post house down the street with animated doorway at [8, 0, 0]
    post_h = st.add_house(5, z0=-4, w=7, d=5, wall="bricks", roof="dark_oak_planks", door="open")
    # Bakery stall / outdoor market counter at [15, 0, -1] for bread/apple props
    st.fill(14, 0, -2, 17, 0, -1, "oak_planks")
    st.set(14, 1, -2, "lantern")
    # Central square warm lantern post
    st.add_lamp(2, 1, lit=True)
    st.add_trees([-22, -14, 21, 26], z=-9, h=5)
    st.add_tree_ring(x0=-24, x1=26, z_back=-13, z_front=19)
    return st, {
        "door_at": hero_h["door_at"],
        "door_front": [-4.5, 0.0, 1.4],
        "porch_step": [-4.5, 0.0, 2.2],
        "porch_rail": [-1.5, 1.02, 1.5],
        "post_door": post_h["door_at"],
        "post_front": [8.5, 0.0, 1.8],
        "table_top": [15.5, 1.0, -0.5],
        "table_front": [15.5, 0.0, 1.6],
        "square_lantern": [2.5, 1.5, 1.5],
        "street_mid": [2.5, 0.0, 4.8],
        "street_east": [11.5, 0.0, 4.8],
        "golem_patrol_l": [-11.5, 0.0, 4.8],
        "golem_patrol_r": [14.5, 0.0, 4.8],
    }
