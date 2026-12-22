#!/usr/bin/env python3
"""Handcrafted voxel sets for `in-this-town-everyone-gets-a-protector`.

Six sets sharing one town layout so the story plays as one continuous place:
  square-day     (01-11)  birthday at the Protector Stone, golem/Warden intro, cat, name tag
  porch-day      (12-17)  guarding the porch, chicken, big kids + golem, "walking bomb"
  porch-night    (18-22)  quiet night on the porch, then the thunderstorm
  square-raid    (23-32)  pillagers + two ravagers through the gate, Warden blast, Hiss explodes
  square-blast   (33-38)  smoke clears over the crater, family + neighbours, name tag in the ash
  square-memorial(39-42)  dawn: tag hung on the Protector Stone, kids ask about Hiss

All six use the same `_add_town()` geometry (hero house + porch, Protector Stone, bakery,
right house, lamps, gate wall, outside lane, trees).  Blasted variants carve the creeper
crater and scatter scorch.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

# Creeper crater: 13 cells at y=-1 around centre (2.5, 4.5), floor black_concrete at y=-2.
CRATER = [
    (2, 4), (1, 4), (3, 4), (2, 3), (2, 5),
    (1, 3), (3, 3), (1, 5), (3, 5), (0, 4),
    (4, 4), (2, 2), (2, 6),
]
# Scorch cells outside the crater rim (x, z, block) - never on the name-tag cell (5, 6).
SCORCH = [
    (0, 5, "black_concrete"), (-1, 4, "black_concrete"), (0, 3, "deepslate"),
    (4, 6, "deepslate"), (5, 3, "obsidian"), (6, 4, "black_concrete"),
    (4, 2, "coarse_dirt"),
]


def _add_gate(st: Stage) -> None:
    """Crenellated town wall z=-5..-4, x=6..16; opening cells x=7..10 y=0..3 empty."""
    st.fill(6, 0, -5, 6, 6, -4, "stone_bricks")
    st.fill(11, 0, -5, 11, 6, -4, "deepslate_bricks")
    st.fill(7, 4, -5, 10, 4, -4, "stone_bricks")
    st.fill(7, 5, -5, 10, 5, -4, "deepslate_bricks")
    for cx in (7, 9):
        st.fill(cx, 6, -5, cx, 6, -4, "stone_bricks")
    st.fill(12, 0, -5, 16, 5, -4, "stone_bricks")
    for cx in (12, 14, 16):
        st.fill(cx, 6, -5, cx, 6, -4, "deepslate_bricks")
    # Outside lane running north from the gate opening (ravager / pillager approach).
    st.fill(6, -1, -11, 11, -1, -6, "gravel")
    st.fill(7, -1, -11, 10, -1, -6, "coarse_dirt")


def _add_protector_stone(st: Stage) -> None:
    """Protector Stone monolith x=-5..-4, z=0..1: 2x2, y=0 stone base, y=1..4 deepslate,
    cyan rune cells on the front face (z=1), soul-lantern crown at y=5, stone apron in front."""
    # Apron x=-8..-1, z=2..3 with mossy accents.
    st.fill(-8, -1, 2, -1, -1, 3, "stone_bricks")
    for ax, az in ((-8, 3), (-7, 2), (-6, 3), (-3, 2), (-2, 3), (-1, 2)):
        st.set(ax, -1, az, "mossy_cobblestone")
    # Monolith body.
    st.fill(-5, 0, 0, -4, 0, 1, "stone_bricks")
    st.fill(-5, 1, 0, -4, 4, 1, "deepslate_bricks")
    # Cyan runes on the front face z=1:
    #   y=4:  .  #
    #   y=3:  #  #
    #   y=2:  #  .
    #   y=1:  #  .   <- the name tag hangs on this rune (-4.5, 1.55, 2.08)
    for rx, ry in ((-5, 1), (-5, 2), (-5, 3), (-4, 3), (-4, 4)):
        st.set(rx, ry, 1, "cyan_wool")
    # Soul-lantern crown on top (y=5).
    for lx in (-5, -4):
        for lz in (0, 1):
            st.set(lx, 5, lz, "soul_lantern")


def _add_hero_house(st: Stage) -> None:
    """Hero house x=-14..-9, z=-6..-2 (door [-11,0,-2]) with a flush oak porch deck,
    two oak posts, a beam and a spruce lean-to roof."""
    st.add_house(-14, z0=-6, w=6, d=5, wall="oak_planks", roof="spruce_planks")
    # Flush porch deck x=-14..-9, z=-1..2 at y=-1 (walkable surface stays at y=0).
    st.fill(-14, -1, -1, -9, -1, 2, "oak_planks")
    # Front posts at cells (-14,2) and (-9,2), beam at y=3 z=2, roof overhang at y=4.
    st.fill(-14, 0, 2, -14, 3, 2, "oak_log")
    st.fill(-9, 0, 2, -9, 3, 2, "oak_log")
    st.fill(-14, 3, 2, -9, 3, 2, "oak_log")
    st.fill(-15, 4, -1, -8, 4, 3, "spruce_planks")
    # One hanging lantern on the beam, left of the hero seat.
    st.set(-13, 2, 2, "lantern_hang")


def _add_town(st: Stage) -> dict[str, list[float]]:
    """Shared town geometry (identical across every variant)."""
    st.set_ground(x0=-20, x1=22, z0=-12, z1=18, top="grass_block",
                  path_z=(4, 7), path_block="stone_bricks")

    _add_hero_house(st)
    _add_protector_stone(st)
    _add_gate(st)

    # Bakery exterior: x=1..6, z=-4..0, door [4,0,0], window [5,1,0], front face z=1.
    st.add_house(1, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks")
    st.set(2, 0, 1, "potted_poppy")
    st.fill(4, 3, 1, 5, 3, 1, "spruce_stairs_s")

    # Right house: x=17..22, z=-3..1, door [20,0,1].
    st.add_house(17, z0=-3, w=6, d=5, wall="bricks", roof="spruce_planks")
    st.set(17, 0, 2, "potted_poppy")
    st.set(16, 0, 2, "potted_poppy")

    # Town lamps (kept clear of the gate corridor x=7..10, the rap/street z=4..7 and the crater).
    st.add_lamp(-8, 2, lit=True)
    st.add_lamp(14, 2, lit=True)
    st.add_lamp(12, -2, lit=True)

    # Trees behind the buildings / wall.
    st.add_trees([-19, -10, 3, 18], z=-10, h=5)
    st.add_trees([-15, 14, 20], z=-11, h=6)
    return {}


def _carve_crater(st: Stage) -> None:
    """Pop the y=-1 crater cells, lay a black_concrete floor at y=-2, scatter scorch outside."""
    for cx, cz in CRATER:
        st.pop(cx, -1, cz)
        st.set(cx, -2, cz, "black_concrete")
    for sx, sz, blk in SCORCH:
        st.set(sx, -1, sz, blk)


def build_all() -> None:
    sets_dir = PROJ / "sets"
    variants = [
        # id, crater, sky, sky_color, fog_color, fog_near, fog_far, seed
        ("square-day", False, "day", "#82bfff", "#b8d8ff", 24, 96, 23),
        ("porch-day", False, "day", "#8cc4ff", "#c4deff", 22, 92, 31),
        ("porch-night", False, "night", "#0c1220", "#161f33", 18, 70, 37),
        ("square-raid", False, "night", "#0b0c17", "#1e1424", 16, 64, 43),
        ("square-blast", True, "night", "#0e1119", "#1c202b", 16, 62, 47),
        ("square-memorial", True, "sunset", "#ffb877", "#f2d3b3", 24, 94, 23),
    ]
    for set_id, crater, sky, sky_c, fog_c, near, far, seed in variants:
        st = Stage(sky=sky, sky_color=sky_c, fog_color=fog_c, fog_near=near, fog_far=far)
        _add_town(st)
        if crater:
            _carve_crater(st)
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)

    spots = {
        # Protector Stone + apron
        "stone": [-4.0, 0.0, 2.0],
        "stone_front": [-4.0, 0.0, 3.2],
        "stone_tag_anchor": [-4.5, 1.55, 2.08],
        "stone_top": [-4.0, 5.2, 1.0],
        "apron_center": [-4.0, 0.0, 3.2],
        "apron_left": [-6.6, 0.0, 3.2],
        "apron_right": [-1.6, 0.0, 3.3],
        # Hero house + porch
        "hero_house_door": [-10.5, 0.0, -1.4],
        "porch_hero": [-11.6, 0.0, 2.3],
        "porch_hiss": [-10.45, 0.0, 2.3],
        "porch_mom": [-12.55, 0.0, 2.45],
        "porch_dad": [-12.7, 0.0, 1.35],
        "porch_front": [-11.2, 0.0, 5.6],
        "porch_street_l": [-15.4, 0.0, 5.9],
        "porch_street_r": [-7.2, 0.0, 5.9],
        # Street / square (z=4..7 is stone bricks)
        "center": [1.0, 0.0, 5.6],
        "plaza": [2.5, 0.0, 8.2],
        "street_west": [-2.2, 0.0, 5.6],
        "street_east": [7.6, 0.0, 5.6],
        "street_front": [2.5, 0.0, 9.2],
        # Bakery
        "bakery_door": [4.5, 0.0, 1.4],
        "bakery_front": [4.5, 0.0, 2.2],
        "bakery_wall": [4.5, 1.1, 1.02],
        "bakery_corner": [7.2, 0.0, 2.2],
        # Right house / lamps
        "right_house": [20.5, 0.0, 2.6],
        "lamp_west": [0.5, 0.0, 2.5],
        "lamp_east": [14.5, 0.0, 2.5],
        # Gate + outside lane
        "gate_inside": [8.5, 0.0, -3.2],
        "gate_center": [8.5, 0.0, -4.5],
        "gate_front": [8.5, 0.0, -2.6],
        "outside_lane": [8.5, 0.0, -7.4],
        "outside_left": [6.8, 0.0, -7.0],
        "outside_right": [10.2, 0.0, -7.0],
        # Crater (blasted sets) + name tag spot
        "crater_center": [2.5, 0.0, 4.5],
        "crater_floor": [2.5, -1.0, 4.5],
        "crater_west_rim": [-1.2, 0.0, 4.4],
        "crater_east_rim": [5.2, 0.0, 4.4],
        "crater_south_rim": [2.5, 0.0, 7.4],
        "crater_north_rim": [2.5, 0.0, 2.0],
        "tag_ground": [5.75, 0.03, 6.4],
        "ash_spot": [5.75, 0.0, 6.4],
        # Memorial
        "memorial_hero": [-4.3, 0.0, 3.35],
        "memorial_kid_a": [-1.9, 0.0, 4.5],
        "memorial_kid_b": [-2.5, 0.0, 4.95],
        "memorial_mom": [-6.7, 0.0, 4.4],
        "memorial_dad": [-6.3, 0.0, 5.0],
    }
    spots_by_set = {set_id: dict(spots) for set_id, *_ in variants}
    (sets_dir / "spots.json").write_text(json.dumps(spots_by_set, indent=2) + "\n", encoding="utf-8")

    shot_sets = {
        **{f"{i:02d}": "square-day" for i in range(1, 12)},
        **{f"{i:02d}": "porch-day" for i in range(12, 18)},
        **{f"{i:02d}": "porch-night" for i in range(18, 23)},
        **{f"{i:02d}": "square-raid" for i in range(23, 33)},
        **{f"{i:02d}": "square-blast" for i in range(33, 39)},
        **{f"{i:02d}": "square-memorial" for i in range(39, 43)},
    }
    Stage.write_anchors(sets_dir, "square-day", [f"{i:02d}" for i in range(1, 43)],
                        spots, shot_sets)
    print("built 6 sets: square-day, porch-day, porch-night, square-raid, square-blast, square-memorial")


if __name__ == "__main__":
    build_all()
