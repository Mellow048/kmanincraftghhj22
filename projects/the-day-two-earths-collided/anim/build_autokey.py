#!/usr/bin/env python3
"""38-shot, spoiler-free, earned-buildup, continuously descending voxel city cut.

Upgrades applied in this pass:
  1. REAL MINECRAFT TEXTURES on ALL `blockProps` (`tex: "block/..."` + `"uv"` repeat — zero flat hex plastic!).
  2. CUSTOM VOXEL PROPS for every non-Minecraft narrated object (ZERO `iron_ingot` / `paper` / `clock` stand-ins!):
     - `_custom_car_keys_prop` (Shot 06: fob + brass ring + two notched key blades!)
     - `_custom_bike_gear_prop` (Shots 11-12: toothed iron bicycle sprocket + spokes + hub!)
     - `_custom_paper_star_prop` (Shots 13-14, 36: 3D folded cream/gold origami star!)
     - `_custom_dinner_plate_prop` (Shots 17-19 & inverted on ceiling table in Shots 27-33!)
     - `_custom_pocket_watch_prop` (Shot 20: silver bezel + white dial + 6:14 dark hands + crown loop!)
  3. HIGH-DETAIL TEXTURED TWIN EARTHS (Shots 01 & 38):
     - `step = 1.25`, `radius = 8.4`, recognizable continents (`green_wool`, `lime_concrete`, `grass_block_top`,
       `sand` deserts, `stone` peaks), shallow turquoise shelves (`light_blue_concrete`, `cyan_concrete`),
       deep ocean (`blue_concrete`), polar ice caps (`snow`, `packed_ice`), sparkling golden city lights
       (`ochre_froglight_side`, `glowstone`), wispy detached cloud patches (`white_wool`), and blazing
       `magma`/`shroomlight`/`pearlescent_froglight_side` contact glow on Shot 38!
  4. FIXED `_animated_mirror_city_boxprop` (Shots 27, 29-35):
     - Connected vertical backrest corner posts + middle slat on ALL 3 inverted oak chairs (zero floating rails!).
     - Brick mirrored apartment facade + glowing `ochre_froglight_side` / `yellow_stained_glass` windows + dark oak door.
     - Dark string-light wire + `polished_andesite` posts + glowing `shroomlight` / `ochre_froglight_side` bulbs.
     - Flanking textured Manhattan brownstones & glass skyscrapers with warm lit window strips.
  5. CINEMATIC FRAMING & ENDING:
     - Shot 27 pulled back so FULL Dad & Toby stand clearly at bottom above captions, sunset towers fill mid-ground,
       and the richly textured inverted apartment dominates the upper frame.
     - Shots 34-35 symmetrical warm reach & intimate golden spark; Shots 36-37 warm farewells;
       Shot 38 detailed twin Earths kissing in blinding golden light with clean 6:14 -> 6:15 fadeBlack.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403


SHOT_DURS: dict[str, int] = {
    "01": 62, "02": 56, "03": 40, "04": 54,
    "05": 46, "06": 58, "07": 48, "08": 50, "09": 44, "10": 42,
    "11": 54, "12": 60, "13": 48, "14": 62, "15": 50, "16": 44,
    "17": 46, "18": 44, "19": 58, "20": 44, "21": 40,
    "22": 72, "23": 62, "24": 54,
    "25": 52, "26": 44,
    "27": 62, "28": 38, "29": 58, "30": 68, "31": 54,
    "32": 62, "33": 64, "34": 58, "35": 70,
    "36": 42, "37": 42, "38": 112,
}

SHOT_PRESETS: dict[str, str] = {
    "01": "wide",
    "02": "crane_dive",
    "03": "medium",
    "04": "low_angle",
    "05": "three_quarter",
    "06": "two_shot",
    "07": "face_closeup",
    "08": "over_shoulder",
    "09": "three_quarter",
    "10": "closeup",
    "11": "medium",
    "12": "two_shot",
    "13": "three_quarter",
    "14": "reaction_closeup",
    "15": "medium",
    "16": "low_angle",
    "17": "over_shoulder",
    "18": "medium",
    "19": "two_shot",
    "20": "closeup",
    "21": "face_closeup",
    "22": "high_angle",
    "23": "hero",
    "24": "two_shot",
    "25": "three_quarter",
    "26": "face_closeup",
    "27": "low_angle",
    "28": "reaction_closeup",
    "29": "over_shoulder",
    "30": "face_closeup",
    "31": "two_shot",
    "32": "wide",
    "33": "face_closeup",
    "34": "medium",
    "35": "ecu_eye",
    "36": "reaction_closeup",
    "37": "two_shot",
    "38": "wide",
}


def _tex_box(w: float, h: float, d: float, tex: str, off: tuple[float, float, float], uv: tuple[float, float] | None = None) -> dict:
    out: dict = {"size": [round(w, 3), round(h, 3), round(d, 3)], "tex": tex, "off": [round(off[0], 3), round(off[1], 3), round(off[2], 3)]}
    if uv is not None:
        out["uv"] = [round(max(0.25, uv[0]), 2), round(max(0.25, uv[1]), 2)]
    return out


# ------------------------------------------------------------------ Custom Voxel Props (NO iron_ingot / paper / clock stand-ins!)
def _custom_car_keys_prop(p0, p1, dur: int, *, f_move_start: int = 10, f_move_end: int = 28, attach=None) -> dict:
    """Custom voxel car keys: black key fob + white lock button + hollow brass ring + two notched silver/brass blades."""
    boxes = [
        _tex_box(0.16, 0.22, 0.06, "block/black_concrete", (-0.10, -0.02, 0.0)),
        _tex_box(0.06, 0.05, 0.07, "block/white_concrete", (-0.10, 0.08, 0.01)),
        _tex_box(0.05, 0.04, 0.07, "block/red_concrete", (-0.10, 0.02, 0.01)),
        # Brass key ring loop (4 connected segments)
        _tex_box(0.12, 0.03, 0.03, "block/gold_block", (0.01, 0.14, 0.0)),
        _tex_box(0.12, 0.03, 0.03, "block/gold_block", (0.01, 0.04, 0.0)),
        _tex_box(0.03, 0.13, 0.03, "block/gold_block", (-0.04, 0.04, 0.0)),
        _tex_box(0.03, 0.13, 0.03, "block/gold_block", (0.06, 0.04, 0.0)),
        # Silver notched key blade #1
        _tex_box(0.04, 0.24, 0.02, "block/iron_block", (0.05, -0.18, 0.0)),
        _tex_box(0.03, 0.05, 0.02, "block/iron_block", (0.08, -0.14, 0.0)),
        _tex_box(0.03, 0.04, 0.02, "block/iron_block", (0.08, -0.07, 0.0)),
        # Brass house key blade #2
        _tex_box(0.04, 0.20, 0.02, "block/gold_block", (0.11, -0.15, 0.01)),
        _tex_box(0.03, 0.04, 0.02, "block/gold_block", (0.14, -0.11, 0.01)),
    ]
    return {
        "path": [
            {"f": 0, "at": list(p0), "facing": 18.0},
            {"f": f_move_start, "at": list(p0), "facing": 22.0},
            {"f": f_move_end, "at": list(p1), "facing": -12.0},
            {"f": int(dur - 1), "at": list(p1), "facing": -8.0},
        ],
        "boxes": boxes,
        "f0": 0,
        "shadow": True,
        "tags": ["custom_prop", "keys"],
        **({"attach": attach} if attach else {}),
    }


def _custom_bike_gear_prop(p0, p1, dur: int, *, f_move_start: int = 8, f_move_end: int = 24, attach=None) -> dict:
    """Custom voxel steel bicycle sprocket/gear: toothed outer ring + 4 spokes + dark center hub."""
    boxes = [
        # Center dark axle hub
        _tex_box(0.11, 0.11, 0.08, "block/black_concrete", (0.0, -0.055, 0.0)),
        # Cross spokes
        _tex_box(0.36, 0.05, 0.05, "block/polished_andesite", (0.0, -0.025, 0.0)),
        _tex_box(0.05, 0.36, 0.05, "block/polished_andesite", (0.0, -0.18, 0.0)),
        # Outer sprocket rim segments
        _tex_box(0.32, 0.06, 0.06, "block/iron_block", (0.0, 0.14, 0.0)),
        _tex_box(0.32, 0.06, 0.06, "block/iron_block", (0.0, -0.20, 0.0)),
        _tex_box(0.06, 0.34, 0.06, "block/iron_block", (-0.17, -0.17, 0.0)),
        _tex_box(0.06, 0.34, 0.06, "block/iron_block", (0.17, -0.17, 0.0)),
    ]
    # 8 gear teeth around circumference
    for deg in range(0, 360, 45):
        r = math.radians(deg)
        boxes.append(_tex_box(0.06, 0.06, 0.05, "block/iron_block", (math.cos(r) * 0.22, math.sin(r) * 0.22 - 0.03, 0.0)))
    return {
        "path": [
            {"f": 0, "at": list(p0), "facing": 15.0},
            {"f": f_move_start, "at": list(p0), "facing": 25.0},
            {"f": f_move_end, "at": list(p1), "facing": -10.0},
            {"f": int(dur - 1), "at": list(p1), "facing": -5.0},
        ],
        "boxes": boxes,
        "f0": 0,
        "shadow": True,
        "tags": ["custom_prop", "gear"],
        **({"attach": attach} if attach else {}),
    }


def _custom_paper_star_prop(p0, p1, dur: int, *, f_move_start: int = 8, f_move_end: int = 24, attach=None) -> dict:
    """Custom 3D folded cream/gold origami paper star."""
    boxes = [
        _tex_box(0.18, 0.18, 0.10, "block/white_terracotta", (0.0, -0.09, 0.0)),
        _tex_box(0.12, 0.12, 0.13, "block/ochre_froglight_side", (0.0, -0.06, 0.0)),
        # 4 primary folded points (N/S/E/W)
        _tex_box(0.09, 0.12, 0.07, "block/yellow_concrete", (0.0, 0.08, 0.0)),
        _tex_box(0.09, 0.12, 0.07, "block/yellow_concrete", (0.0, -0.20, 0.0)),
        _tex_box(0.12, 0.09, 0.07, "block/yellow_concrete", (-0.13, -0.045, 0.0)),
        _tex_box(0.12, 0.09, 0.07, "block/yellow_concrete", (0.13, -0.045, 0.0)),
        # 4 corner folded facets
        _tex_box(0.07, 0.07, 0.06, "block/white_concrete", (-0.09, 0.04, 0.01)),
        _tex_box(0.07, 0.07, 0.06, "block/white_concrete", (0.09, 0.04, 0.01)),
        _tex_box(0.07, 0.07, 0.06, "block/white_concrete", (-0.09, -0.11, 0.01)),
        _tex_box(0.07, 0.07, 0.06, "block/white_concrete", (0.09, -0.11, 0.01)),
    ]
    return {
        "path": [
            {"f": 0, "at": list(p0), "facing": 20.0},
            {"f": f_move_start, "at": list(p0), "facing": 30.0},
            {"f": f_move_end, "at": list(p1), "facing": -10.0},
            {"f": int(dur - 1), "at": list(p1), "facing": 0.0},
        ],
        "boxes": boxes,
        "f0": 0,
        "shadow": True,
        "tags": ["custom_prop", "star", "origami"],
        **({"attach": attach} if attach else {}),
    }


def _custom_pocket_watch_prop(p0, dur: int, *, scale: float = 1.0, attach=None) -> dict:
    """Custom voxel silver pocket watch stopped at 6:14 — brushed silver bezel, white dial, dark hands, crown loop."""
    s = scale
    boxes = [
        # Outer silver bezel & back case (`z` centered at 0.0)
        _tex_box(0.36 * s, 0.36 * s, 0.06 * s, "block/iron_block", (0.0, -0.18 * s, 0.0)),
        _tex_box(0.28 * s, 0.42 * s, 0.06 * s, "block/iron_block", (0.0, -0.21 * s, 0.0)),
        _tex_box(0.42 * s, 0.28 * s, 0.06 * s, "block/iron_block", (0.0, -0.14 * s, 0.0)),
        # Crisp white ceramic face protruding cleanly in front (+z) of bezel (zero Z-fighting!)
        _tex_box(0.29 * s, 0.29 * s, 0.03 * s, "block/white_concrete", (0.0, -0.145 * s, 0.035 * s)),
        # 12/3/6/9 ticks protruding cleanly at z=+0.055
        _tex_box(0.03 * s, 0.04 * s, 0.02 * s, "block/black_concrete", (0.0, 0.08 * s, 0.055 * s)),
        _tex_box(0.03 * s, 0.04 * s, 0.02 * s, "block/black_concrete", (0.0, -0.12 * s, 0.055 * s)),
        _tex_box(0.04 * s, 0.03 * s, 0.02 * s, "block/black_concrete", (0.105 * s, -0.015 * s, 0.055 * s)),
        _tex_box(0.04 * s, 0.03 * s, 0.02 * s, "block/black_concrete", (-0.105 * s, -0.015 * s, 0.055 * s)),
        # Hour hand pointing straight down (6) + red minute hand pointing just above 3 (14) at z=+0.068
        _tex_box(0.032 * s, 0.095 * s, 0.02 * s, "block/black_concrete", (0.0, -0.09 * s, 0.068 * s)),
        _tex_box(0.10 * s, 0.026 * s, 0.02 * s, "block/red_concrete", (0.05 * s, -0.002 * s, 0.068 * s)),
        _tex_box(0.035 * s, 0.035 * s, 0.025 * s, "block/gold_block", (0.0, -0.015 * s, 0.072 * s)),
        # Top winding crown & ring
        _tex_box(0.08 * s, 0.06 * s, 0.06 * s, "block/quartz_block_side", (0.0, 0.21 * s, 0.0)),
        _tex_box(0.12 * s, 0.03 * s, 0.04 * s, "block/iron_block", (0.0, 0.27 * s, 0.0)),
    ]
    return {
        "path": [
            {"f": 0, "at": list(p0), "facing": 0.0},
            {"f": int(dur - 1), "at": [p0[0], round(p0[1] + 0.05, 3), p0[2]], "facing": 8.0},
        ],
        "boxes": boxes,
        "f0": 0,
        "shadow": True,
        "tags": ["custom_prop", "watch"],
        **({"attach": attach} if attach else {}),
    }


def _dinner_plate_boxes(cx: float, cy: float, cz: float, *, upside_down: bool = False) -> list[dict]:
    """Reusable ceramic dinner plate + warm food + cutlery (`tex` only, zero plastic colors!)."""
    sgn = -1.0 if upside_down else 1.0
    return [
        _tex_box(0.42, 0.04, 0.42, "block/white_concrete", (cx, cy, cz)),
        _tex_box(0.28, 0.035, 0.28, "block/orange_terracotta", (cx, cy + sgn * 0.035, cz)),
        _tex_box(0.10, 0.04, 0.10, "block/ochre_froglight_side", (cx + 0.05, cy + sgn * 0.06, cz - 0.04)),
        _tex_box(0.04, 0.03, 0.24, "block/iron_block", (cx - 0.27, cy, cz)),
        _tex_box(0.04, 0.03, 0.24, "block/iron_block", (cx + 0.27, cy, cz)),
    ]


def _custom_dinner_plate_prop(x: float, y: float, z: float, dur: int) -> dict:
    return {
        "path": [{"f": 0, "at": [x, y, z], "facing": 0.0}, {"f": int(dur - 1), "at": [x, y, z], "facing": 0.0}],
        "boxes": _dinner_plate_boxes(0.0, 0.0, 0.0, upside_down=False),
        "f0": 0,
        "shadow": True,
        "tags": ["custom_prop", "plate"],
    }


# ------------------------------------------------------------------ High-Detail Textured Voxel Earth Sphere!
def _earth_biome_tex(nx: float, ny: float, nz: float, seed: int) -> str:
    """Deterministic recognizable continents oriented straight toward the camera (+z, lon ~ +pi/2!),
    with deserts, snow mountains, shallow turquoise shelves, polar ice caps & sparkling city lights."""
    lat = math.asin(max(-1.0, min(1.0, ny)))
    lon_raw = math.atan2(nz, nx) - (math.pi * 0.5)  # 0.0 faces dead straight at camera (+z)!
    # Wrap to [-pi, pi]
    lon = (lon_raw + math.pi) % (2.0 * math.pi) - math.pi + (0.18 if seed % 2 == 0 else -0.22)
    alat = abs(lat)
    if alat > 1.12:  # Polar ice caps
        return "block/snow" if alat > 1.24 or math.sin(lon * 5.0 + seed) > 0.0 else "block/packed_ice"
    # Sweeping visible continents RIGHT across the camera-facing hemisphere (`lon` in `[-1.2, +1.2]`)!
    na = math.exp(-((lon + 0.55) ** 2) / 0.28 - ((lat - 0.34) ** 2) / 0.20)
    sa = math.exp(-((lon + 0.26) ** 2) / 0.12 - ((lat + 0.42) ** 2) / 0.24)
    eu = math.exp(-((lon - 0.52) ** 2) / 0.30 - ((lat - 0.36) ** 2) / 0.16)
    af = math.exp(-((lon - 0.48) ** 2) / 0.18 - ((lat + 0.16) ** 2) / 0.26)
    as_l = math.exp(-((lon - 1.25) ** 2) / 0.34 - ((lat - 0.22) ** 2) / 0.24)
    au = math.exp(-((lon + 1.45) ** 2) / 0.20 - ((lat + 0.40) ** 2) / 0.18)
    ripple = 0.09 * math.sin(lon * 6.0 + seed) * math.cos(lat * 5.0) + 0.05 * math.cos(lon * 11.0 - lat * 8.0)
    elev = max(na, sa, eu, af, as_l, au) + ripple
    if elev > 0.78:
        return "block/snow" if alat > 0.58 else "block/stone"
    if elev > 0.44:
        if 0.12 < alat < 0.50 and math.sin(lon * 3.8 + seed) > 0.12:
            return "block/sand" if elev < 0.62 else "block/orange_terracotta"
        return "block/grass_block_top" if elev > 0.58 else ("block/green_wool" if math.cos(lon * 7.0) > -0.15 else "block/lime_concrete")
    if elev > 0.36:
        # Sparkling golden coastal city lights!
        if nz > 0.20 and math.sin(lon * 17.0 + lat * 21.0 + seed) > 0.72:
            return "block/ochre_froglight_side"
        return "block/light_blue_concrete"
    if elev > 0.28:
        return "block/cyan_concrete"
    return "block/blue_concrete"


def _animated_earth_boxprop(p0, p1, dur: int, *, radius: float = 8.4, seed: int = 11, spin: float = 20.0, glow_contact: bool = False) -> dict:
    """High-detail textured Minecraft-voxel Earth sphere with continents, shelves, ice caps, city lights & wispy clouds."""
    boxes = []
    step = 1.25
    r = int(math.ceil(radius / step))
    for gx in range(-r, r + 1):
        for gy in range(-r, r + 1):
            for gz in range(-r, r + 1):
                x, y, z = gx * step, gy * step, gz * step
                d = math.sqrt(x * x + y * y + z * z)
                if d > radius + 0.32 or d < radius - step * 1.05:
                    continue
                inv = 1.0 / max(0.01, d)
                nx, ny, nz = x * inv, y * inv, z * inv
                tex = _earth_biome_tex(nx, ny, nz, seed)
                if glow_contact:
                    # Fiery golden seam band on the touching pole!
                    pole_facing = ny if p0[1] < 8.0 else -ny
                    if pole_facing > 0.72:
                        tex = "block/pearlescent_froglight_side" if pole_facing > 0.90 else ("block/shroomlight" if (gx + gz) % 2 == 0 else "block/glowstone")
                    elif pole_facing > 0.56 and (gx + gz) % 2 == 0:
                        tex = "block/magma"
                boxes.append(_tex_box(step, step, step, tex, (x, y - step * 0.5, z)))
                # Detached wispy cloud bands hovering slightly outside surface
                cm = math.sin(nx * 5.2 + nz * 3.7 + seed * 0.3) * math.cos(ny * 4.8 - nz * 2.4)
                if not glow_contact and cm > 0.62 and (gx + gy + gz) % 2 == 0:
                    cr = radius + 0.75
                    cx, cy, cz = nx * cr, ny * cr, nz * cr
                    ctex = "block/white_wool" if cm > 0.74 else "block/white_stained_glass"
                    boxes.append(_tex_box(step * 0.96, step * 0.45, step * 0.96, ctex, (cx, cy - 0.22, cz)))
    return {
        "path": [
            {"f": 0, "at": list(p0), "facing": 0.0},
            {"f": int(dur - 1), "at": list(p1), "facing": float(spin)},
        ],
        "boxes": boxes,
        "f0": 0,
        "shadow": False,
        "tags": ["earth", "planet"],
    }


def _animated_mirror_city_boxprop(cx: float, y0: float, y1: float, dur: int, *, include_furniture: bool = True) -> dict:
    """ENTIRE upside-down sky apartment + flanking textured Manhattan towers + Earth-2 crust + glowing lights
    + FULLY CONNECTED inverted oak table, ceramic plates, and oak chairs (ZERO floating slats, ZERO plastic colors!)."""
    boxes: list[dict] = [
        # Earth-2 underside crust slab capping the entire top frame cleanly
        _tex_box(46.0, 2.4, 48.0, "block/stone", (0.0, 5.8, -12.0), uv=(23, 2)),
        _tex_box(30.0, 2.0, 28.0, "block/blue_concrete", (-12.0, 8.2, -8.0), uv=(15, 2)),
        _tex_box(26.0, 2.0, 26.0, "block/green_wool", (11.0, 8.2, -8.0), uv=(13, 2)),
        # Inverted Earth-2 avenue/street stretching straight back into the sunset sky (z = -6..-34)!
        _tex_box(5.6, 0.45, 28.0, "block/gray_concrete", (0.0, 0.25, -20.0), uv=(6, 28)),
        _tex_box(1.9, 0.55, 28.0, "block/smooth_stone", (-3.75, 0.15, -20.0), uv=(2, 28)),
        _tex_box(1.9, 0.55, 28.0, "block/smooth_stone", (3.75, 0.15, -20.0), uv=(2, 28)),
        # Flanking upside-down textured skyscrapers framing the inverted avenue INSIDE portrait view!
        _tex_box(4.4, 7.2, 5.0, "block/gray_concrete", (-6.2, -1.6, -12.0), uv=(4, 7)),
        _tex_box(3.8, 0.65, 0.35, "block/ochre_froglight_side", (-6.2, -0.8, -9.4), uv=(4, 1)),
        _tex_box(3.8, 0.65, 0.35, "block/light_blue_stained_glass", (-6.2, 0.8, -9.4), uv=(4, 1)),
        _tex_box(3.8, 0.65, 0.35, "block/yellow_stained_glass", (-6.2, 2.4, -9.4), uv=(4, 1)),
        _tex_box(4.6, 8.6, 5.2, "block/cyan_terracotta", (6.2, -2.6, -13.0), uv=(5, 9)),
        _tex_box(4.0, 0.65, 0.35, "block/yellow_stained_glass", (6.2, -1.6, -10.3), uv=(4, 1)),
        _tex_box(4.0, 0.65, 0.35, "block/ochre_froglight_side", (6.2, 0.2, -10.3), uv=(4, 1)),
        _tex_box(4.0, 0.65, 0.35, "block/light_blue_stained_glass", (6.2, 2.0, -10.3), uv=(4, 1)),
        # Deeper canyon towers (creating real upside-down city skyline depth against the golden sunset!)
        _tex_box(4.2, 9.2, 4.8, "block/bricks", (-5.4, -3.4, -20.5), uv=(4, 9)),
        _tex_box(3.4, 0.6, 0.35, "block/ochre_froglight_side", (-5.4, -2.4, -18.0), uv=(3, 1)),
        _tex_box(3.4, 0.6, 0.35, "block/yellow_stained_glass", (-5.4, -0.5, -18.0), uv=(3, 1)),
        _tex_box(3.4, 0.6, 0.35, "block/ochre_froglight_side", (-5.4, 1.4, -18.0), uv=(3, 1)),
        _tex_box(4.2, 7.6, 4.8, "block/brown_terracotta", (5.4, -2.2, -21.5), uv=(4, 8)),
        _tex_box(3.4, 0.6, 0.35, "block/yellow_stained_glass", (5.4, -1.3, -19.0), uv=(3, 1)),
        _tex_box(3.4, 0.6, 0.35, "block/light_blue_stained_glass", (5.4, 0.5, -19.0), uv=(3, 1)),
        _tex_box(3.4, 0.6, 0.35, "block/ochre_froglight_side", (5.4, 2.3, -19.0), uv=(3, 1)),
        # Distant skyline silhouettes framing the golden sunset corridor
        _tex_box(3.8, 8.2, 4.4, "block/polished_andesite", (-4.8, -3.8, -29.0), uv=(4, 8)),
        _tex_box(3.0, 0.55, 0.35, "block/yellow_stained_glass", (-4.8, -2.6, -26.7), uv=(3, 1)),
        _tex_box(3.0, 0.55, 0.35, "block/ochre_froglight_side", (-4.8, -0.8, -26.7), uv=(3, 1)),
        _tex_box(3.8, 6.8, 4.4, "block/gray_concrete", (4.8, -2.8, -29.0), uv=(4, 7)),
        _tex_box(3.0, 0.55, 0.35, "block/ochre_froglight_side", (4.8, -1.8, -26.7), uv=(3, 1)),
        _tex_box(3.0, 0.55, 0.35, "block/light_blue_stained_glass", (4.8, 0.0, -26.7), uv=(3, 1)),
        # Outer background towers visible in wider shots (29-35)
        _tex_box(6.8, 9.0, 6.8, "block/gray_concrete", (-13.5, 0.2, -8.2), uv=(7, 9)),
        _tex_box(6.8, 10.2, 6.8, "block/cyan_terracotta", (13.5, -0.4, -8.2), uv=(7, 10)),
        # Mirrored terrace slab (`bottom = 0.0` at `deck_y`) + SIDE/BACK parapet rims (NO thick bar across front +z blocking actors!)
        _tex_box(13.2, 0.9, 10.4, "block/smooth_stone", (0.0, 0.0, -0.6), uv=(13, 1)),
        _tex_box(0.45, 0.42, 10.4, "block/gray_concrete", (-6.45, -0.39, -0.6), uv=(10, 1)),
        _tex_box(0.45, 0.42, 10.4, "block/gray_concrete", (6.45, -0.39, -0.6), uv=(10, 1)),
        _tex_box(1.2, 0.85, 1.1, "block/moss_block", (-5.5, -0.82, 3.6), uv=(1, 1)),
        _tex_box(1.2, 0.85, 1.1, "block/moss_block", (5.5, -0.82, 3.6), uv=(1, 1)),
        # Mirrored brick apartment front facade + stone trim cornice + pilasters + upside-down door!
        _tex_box(11.6, 5.4, 6.8, "block/bricks", (0.0, 0.9, -2.0), uv=(12, 5)),
        _tex_box(12.2, 0.45, 7.2, "block/smooth_stone", (0.0, 0.9, -1.9), uv=(12, 1)),
        _tex_box(12.2, 0.45, 7.2, "block/smooth_stone", (0.0, 5.85, -1.9), uv=(12, 1)),
        _tex_box(0.55, 5.4, 7.0, "block/polished_andesite", (-5.7, 0.9, -1.9), uv=(1, 5)),
        _tex_box(0.55, 5.4, 7.0, "block/polished_andesite", (5.7, 0.9, -1.9), uv=(1, 5)),
        _tex_box(1.6, 2.6, 0.35, "block/dark_oak_planks", (0.0, 0.95, 1.45), uv=(2, 3)),
        _tex_box(0.18, 0.18, 0.42, "block/gold_block", (0.55, 2.1, 1.50)),
    ]
    # Inverted street lane dashes, crosswalk, streetlamps & leafy voxel trees along the avenue!
    for sz in (-9.0, -13.0, -17.0, -21.0, -25.0, -29.0):
        boxes.append(_tex_box(0.28, 0.08, 1.8, "block/yellow_concrete", (0.0, 0.17, sz)))
    for cx_w in (-2.0, -1.0, 0.0, 1.0, 2.0):
        boxes.append(_tex_box(0.55, 0.08, 1.6, "block/white_concrete", (cx_w, 0.17, -7.2)))
    for lz in (-11.0, -19.0, -27.0):
        for side in (-3.2, 3.2):
            boxes.append(_tex_box(0.22, 1.8, 0.22, "block/polished_andesite", (side, -1.65, lz)))
            boxes.append(_tex_box(0.42, 0.42, 0.42, "block/ochre_froglight_side", (side, -2.07, lz)))
    for tz in (-14.5, -23.5):
        for side in (-3.9, 3.9):
            boxes.append(_tex_box(0.46, 1.6, 0.46, "block/dark_oak_planks", (side, -1.45, tz)))
            boxes.append(_tex_box(1.5, 1.2, 1.5, "block/moss_block", (side, -2.65, tz), uv=(2, 1)))
    # 6 warm glowing apartment windows with crisp dark-oak cross mullions facing `+z`!
    for wx in (-3.6, 0.0, 3.6):
        for wy in (1.9, 4.1):
            if wx == 0.0 and wy == 1.9:
                continue  # front door occupies lower center
            boxes.append(_tex_box(2.0, 1.5, 0.28, "block/dark_oak_planks", (wx, wy, 1.42), uv=(2, 2)))
            boxes.append(_tex_box(1.64, 1.18, 0.34, "block/ochre_froglight_side" if (int(wx) + int(wy)) % 2 == 0 else "block/yellow_stained_glass", (wx, wy + 0.16, 1.46), uv=(2, 1)))
            boxes.append(_tex_box(0.12, 1.24, 0.38, "block/dark_oak_planks", (wx, wy + 0.14, 1.48)))
            boxes.append(_tex_box(1.70, 0.12, 0.38, "block/dark_oak_planks", (wx, wy + 0.70, 1.48)))
    # Hanging string lights along sides & upper edge (NO center post blocking table/door!)
    boxes.append(_tex_box(11.6, 0.08, 0.08, "block/black_concrete", (0.0, -0.88, 3.85)))
    for px in (-5.0, 5.0):
        boxes.append(_tex_box(0.28, 0.95, 0.28, "block/polished_andesite", (px, -0.95, 3.85)))
        boxes.append(_tex_box(0.55, 0.55, 0.55, "block/shroomlight", (px, -1.48, 3.85)))
    for px in (-2.8, 2.8):
        boxes.append(_tex_box(0.12, 0.36, 0.12, "block/black_concrete", (px, -1.24, 3.85)))
        boxes.append(_tex_box(0.44, 0.44, 0.44, "block/ochre_froglight_side", (px, -1.62, 3.85)))

    if include_furniture:
        # Inverted oak dining table centered at `(0, 0, +0.6)` — top slab `[-0.84, -0.72]`, 4 legs flush to `0.0`!
        boxes.extend([
            _tex_box(1.85, 0.12, 1.00, "block/oak_planks", (0.0, -0.84, 0.6), uv=(2, 1)),
            _tex_box(0.55, 0.04, 0.96, "block/white_wool", (0.0, -0.87, 0.6)),
            _tex_box(0.12, 0.74, 0.12, "block/spruce_planks", (-0.78, -0.74, 0.22)),
            _tex_box(0.12, 0.74, 0.12, "block/spruce_planks", (0.78, -0.74, 0.22)),
            _tex_box(0.12, 0.74, 0.12, "block/spruce_planks", (-0.78, -0.74, 0.98)),
            _tex_box(0.12, 0.74, 0.12, "block/spruce_planks", (0.78, -0.74, 0.98)),
            # Inverted candle & 2 ceramic plates hanging under the table
            _tex_box(0.12, 0.22, 0.12, "block/white_concrete", (0.0, -1.07, 0.6)),
            _tex_box(0.14, 0.12, 0.14, "block/ochre_froglight_side", (0.0, -1.18, 0.6)),
            *_dinner_plate_boxes(-0.56, -0.88, 0.56, upside_down=True),
            *_dinner_plate_boxes(0.56, -0.88, 0.56, upside_down=True),
        ])
        # THREE FULLY CONNECTED inverted oak chairs — seat + 4 legs + 2 vertical backrest posts + mid slat + top rail!
        for ox, oz in ((-1.25, 1.35), (1.25, 1.35), (0.0, -0.75)):
            boxes.extend([
                _tex_box(0.64, 0.09, 0.64, "block/oak_planks", (ox, -0.61, oz)),
                # 4 legs flush from seat top (`-0.52`) to ceiling slab (`0.00`)
                _tex_box(0.09, 0.54, 0.09, "block/spruce_planks", (ox - 0.25, -0.54, oz - 0.25)),
                _tex_box(0.09, 0.54, 0.09, "block/spruce_planks", (ox + 0.25, -0.54, oz - 0.25)),
                _tex_box(0.09, 0.54, 0.09, "block/spruce_planks", (ox - 0.25, -0.54, oz + 0.25)),
                _tex_box(0.09, 0.54, 0.09, "block/spruce_planks", (ox + 0.25, -0.54, oz + 0.25)),
                # 2 FULL vertical backrest corner posts connecting seat (`-0.60`) DOWN to top rail (`-1.24`)!
                _tex_box(0.09, 0.66, 0.09, "block/spruce_planks", (ox - 0.25, -1.24, oz - 0.27)),
                _tex_box(0.09, 0.66, 0.09, "block/spruce_planks", (ox + 0.25, -1.24, oz - 0.27)),
                # Middle slat + top rail firmly joined into both vertical corner posts!
                _tex_box(0.46, 0.08, 0.06, "block/oak_planks", (ox, -0.95, oz - 0.27)),
                _tex_box(0.64, 0.13, 0.09, "block/oak_planks", (ox, -1.24, oz - 0.27)),
            ])
    return {
        "path": [
            {"f": 0, "at": [cx, float(y0), 0.0], "facing": 0.0},
            {"f": int(dur - 1), "at": [cx, float(y1), 0.0], "facing": 0.0},
        ],
        "boxes": boxes,
        "f0": 0,
        "shadow": False,
        "tags": ["mirror_city", "table", "tableprop", "chair", "chairprop", "custom_prop", "plate"],
    }


def _descend_actor(x: float, y0: float, y1: float, z: float, dur: int, *, facing: float = 0.0, look=None) -> dict:
    out: dict = {
        "keys": [
            {"f": 0, "at": [x, round(y0 - 0.02, 3), z]},
            {"f": int(dur - 1), "at": [x, round(y1 - 0.02, 3), z]},
        ],
        "facing": float(facing),
    }
    if look is not None:
        out["look"] = look
    return out


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    cast = build_cast({
        "hero": "itt_hero",
        "dad": "itt_dad",
        "mom-e2": "itt_mom",
        "toby-e2": "itt_hero",
        "kid-7": "itt_kid",
        "driver": "server_owner",
        "devon": "server_friend_a",
        "ray": "server_friend_b",
        "maya": "itt_girl",
        "dog": "wolf",
    })
    cast["toby-e2"]["skin"] = "wide/itt_red_e2"
    cast["mom-e2"]["upsideDown"] = True
    cast["toby-e2"]["upsideDown"] = True
    cast["kid-7"]["baby"] = True
    cast["kid-7"]["scale"] = 0.70
    cast["kid-7"]["h"] = 1.26
    cast["hero"]["tag"] = "Toby"
    cast["dad"]["tag"] = "Dad"
    cast["mom-e2"]["tag"] = "Mom (Earth-2)"
    cast["toby-e2"]["tag"] = "Toby (Earth-2)"
    cast["driver"]["tag"] = "Marcus"
    cast["devon"]["tag"] = "Devon"
    cast["ray"]["tag"] = "Uncle Ray"
    cast["maya"]["tag"] = "Maya"
    cast["dog"]["tag"] = "Milo"

    sb = ShotBuilder("in-this-town", cast=cast, slug=proj_dir.name)

    def _d(sid: str) -> int:
        return SHOT_DURS[sid]

    def _our_roof_patio_boxprop(cx: float, deck_y: float = 3.0, *, dur: int = 60) -> dict:
        """EXACT upright twin of Earth-2's mirrored rooftop dining table + plates + candle + 3 connected oak chairs!
        So Dad & Toby's roof matches Earth-2's inverted roof 1:1 (ZERO mismatched 'roof vs random dining table'!)."""
        boxes: list[dict] = [
            _tex_box(1.85, 0.12, 1.00, "block/oak_planks", (0.0, 0.72, 0.6), uv=(2, 1)),
            _tex_box(0.55, 0.04, 0.96, "block/white_wool", (0.0, 0.84, 0.6)),
            _tex_box(0.12, 0.74, 0.12, "block/spruce_planks", (-0.78, 0.0, 0.22)),
            _tex_box(0.12, 0.74, 0.12, "block/spruce_planks", (0.78, 0.0, 0.22)),
            _tex_box(0.12, 0.74, 0.12, "block/spruce_planks", (-0.78, 0.0, 0.98)),
            _tex_box(0.12, 0.74, 0.12, "block/spruce_planks", (0.78, 0.0, 0.98)),
            _tex_box(0.12, 0.22, 0.12, "block/white_concrete", (0.0, 0.85, 0.6)),
            _tex_box(0.14, 0.12, 0.14, "block/ochre_froglight_side", (0.0, 1.07, 0.6)),
            *_dinner_plate_boxes(-0.56, 0.85, 0.56, upside_down=False),
            *_dinner_plate_boxes(0.56, 0.85, 0.56, upside_down=False),
        ]
        for ox, oz in ((-1.25, 1.35), (1.25, 1.35), (0.0, -0.75)):
            boxes.extend([
                _tex_box(0.64, 0.09, 0.64, "block/oak_planks", (ox, 0.52, oz)),
                _tex_box(0.09, 0.54, 0.09, "block/spruce_planks", (ox - 0.25, 0.0, oz - 0.25)),
                _tex_box(0.09, 0.54, 0.09, "block/spruce_planks", (ox + 0.25, 0.0, oz - 0.25)),
                _tex_box(0.09, 0.54, 0.09, "block/spruce_planks", (ox - 0.25, 0.0, oz + 0.25)),
                _tex_box(0.09, 0.54, 0.09, "block/spruce_planks", (ox + 0.25, 0.0, oz + 0.25)),
                _tex_box(0.09, 0.66, 0.09, "block/spruce_planks", (ox - 0.25, 0.58, oz - 0.27)),
                _tex_box(0.09, 0.66, 0.09, "block/spruce_planks", (ox + 0.25, 0.58, oz - 0.27)),
                _tex_box(0.46, 0.08, 0.06, "block/oak_planks", (ox, 0.87, oz - 0.27)),
                _tex_box(0.64, 0.13, 0.09, "block/oak_planks", (ox, 1.11, oz - 0.27)),
            ])
        return {
            "path": [{"f": 0, "at": [cx, deck_y, 0.0], "facing": 0.0}, {"f": max(1, int(dur - 1)), "at": [cx, deck_y, 0.0], "facing": 0.0}],
            "boxes": boxes,
            "f0": 0,
            "shadow": True,
            "tags": ["custom_prop", "table", "tableprop", "chair", "chairprop", "plate"],
        }

    def _cam(p0, l0, f0, p1, l1, f1, ease="inOut", up=None):
        k0 = {"f": 0, "pos": p0, "look": l0, "fov": f0, "ease": "linear"}
        k1 = {"f": f1[0], "pos": p1, "look": l1, "fov": f1[1], "ease": ease}
        if up is not None:
            k0["up"] = list(up)
            k1["up"] = list(up)
        return [k0, k1]

    def _add(sid: str, **kw):
        kw["shot"] = SHOT_PRESETS[sid]
        sb.add_shot(sid, **kw)

    # --- 01: HOOK — TWO HIGH-DETAIL TEXTURED EARTHS FAR APART (gap >= 8.4m clear dark space!) -> dive down! ---
    _add(
        "01",
        set_name="space-approach",
        subject="hero",
        figs={"hero": {"at": [0.0, 0.0, -45.0], "facing": 0, "hidden": True}},
        acts={},
        raw={
            "dur": _d("01"),
            "tags": ["held_beat"],
            "bursts": [{"f": 18, "at": [0.0, 8.0, -14.0], "colors": ["#fef08a", "#93c5fd", "#ffffff"], "n": 14, "cause": "space_dust"}],
            "blockProps": [
                _animated_earth_boxprop([0.0, 31.0, -14.0], [0.0, 22.8, -14.0], _d("01"), radius=8.2, seed=11, spin=24.0),
                _animated_earth_boxprop([0.0, -15.0, -14.0], [0.0, -6.8, -14.0], _d("01"), radius=8.2, seed=31, spin=-24.0),
            ],
            "cam": [
                {"f": 0, "pos": [0.0, 8.0, 62.0], "look": [0.0, 8.0, -14.0], "fov": 52, "ease": "linear"},
                {"f": 42, "pos": [0.0, 8.0, 50.0], "look": [0.0, 8.0, -14.0], "fov": 50, "ease": "inOut"},
                {"f": _d("01") - 1, "pos": [0.0, -4.0, 14.0], "look": [0.0, -7.0, -14.0], "fov": 48, "ease": "expoIn"},
            ],
        },
    )

    # --- 02: HOOK CONT. — smooth dive into lush CITY PARK; Toby walks straight FORWARD (+z)! ---
    _add(
        "02",
        set_name="city-park",
        cut=True,
        subject="hero",
        figs={"hero": walk_path([[0.0, 0.0, -0.4], [0.0, 0.0, 4.2]], speed=0.075)},
        acts={"hero": [{"kind": "expr", "f": 2, "expr": "neutral"}, {"kind": "lookUp", "f": 38, "len": 16}]},
        raw={
            "dur": _d("02"),
            "cam": [
                {"f": 0, "pos": [1.8, 12.0, 13.5], "look": [0.0, 1.8, 0.6], "fov": 52, "ease": "linear"},
                {"f": _d("02") - 1, "pos": [1.2, 1.8, 9.6], "look": [0.0, 1.4, 3.8], "fov": 46, "ease": "cubicOut"},
            ],
        },
    )

    # --- 03: HOOK CONT. — Toby stops at fountain and looks straight UP ---
    _add(
        "03",
        set_name="city-park",
        subject="hero",
        figs={"hero": walk_path([[0.0, 0.0, 4.2], [0.0, 0.0, 4.6]], speed=0.02)},
        acts={"hero": [{"kind": "lookUp", "f": 4, "len": 32}, {"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={
            "dur": _d("03"),
            "cam": _cam([-1.4, 1.6, 8.6], [0.0, 1.45, 4.5], 42, [-1.0, 1.5, 8.0], [0.0, 1.55, 4.5], (_d("03") - 1, 40), "cubicOut"),
        },
    )

    # --- 04: HOOK REVEAL — camera tilts straight UP past skyscrapers revealing SECOND EARTH! ---
    _add(
        "04",
        set_name="city-park",
        subject="hero",
        figs={"hero": walk_path([[0.0, 0.0, 4.6], [0.0, 0.0, 5.0]], speed=0.015)},
        acts={"hero": [{"kind": "lookUp", "f": 0, "len": 48}, {"kind": "armsUp", "f": 18, "len": 30}, {"kind": "expr", "f": 2, "expr": "shock"}]},
        raw={
            "dur": _d("04"),
            "cam": _cam([0.4, 1.1, 11.2], [0.0, 2.2, 4.4], 48, [0.4, 1.3, 11.4], [0.0, 14.8, -18.0], (_d("04") - 1, 52), "inOut"),
        },
    )

    # --- 05: CITY-AVENUE (Fifth Ave crosswalk, yellow cab halting smoothly!) ---
    _add(
        "05",
        set_name="city-avenue",
        cut=True,
        subject="two:driver,devon",
        figs={
            "driver": walk_path([[79.0, 0.0, 6.8], spots["av_driver"]], speed=0.045),
            "devon": {"at": spots["av_devon"], "facing": 30, "look": "driver"},
        },
        acts={"driver": [{"kind": "lookUp", "f": 10, "len": 32}, {"kind": "expr", "f": 4, "expr": "worried"}], "devon": [{"kind": "lookUp", "f": 8, "len": 32}]},
        raw={
            "dur": _d("05"),
            "whip": [{"f": 0, "dir": "h", "len": 8}],
            "cam": _cam([77.6, 1.8, 13.8], [79.6, 1.8, 7.6], 48, [78.6, 1.9, 12.8], [79.6, 2.4, 7.2], (_d("05") - 1, 46), "inOut"),
        },
    )

    # --- 06: TWO_SHOT — Marcus hands CUSTOM VOXEL CAR KEYS (fob + brass ring + 2 blades!) to Devon! ---
    _add(
        "06",
        set_name="city-avenue",
        subject="two:driver,devon",
        figs={"driver": {"at": "prev", "facing": -30, "look": "devon"}, "devon": {"at": "prev", "facing": 30, "look": "driver"}},
        acts={
            "driver": [{"kind": "reach", "f": 8, "target": [80.4, 1.0, 8.2], "len": 26}, {"kind": "wipeBrow", "f": 34, "len": 20}, {"kind": "expr", "f": 2, "expr": "sad"}],
            "devon": [{"kind": "reach", "f": 12, "target": [79.0, 1.0, 8.2], "len": 26}, {"kind": "expr", "f": 4, "expr": "sad"}],
        },
        raw={
            "dur": _d("06"),
            "blockProps": [_custom_car_keys_prop([79.35, 1.15, 8.55], [80.05, 1.15, 8.55], _d("06"), f_move_start=10, f_move_end=26, attach=[{"who": "driver", "f0": 0, "f1": 12}, {"who": "devon", "f0": 26, "f1": 999}])],
            "cam": _cam([77.8, 1.6, 13.8], [79.7, 1.25, 8.2], 46, [81.6, 1.55, 13.6], [79.7, 1.25, 8.2], (_d("06") - 1, 44), "inOut"),
        },
    )

    # --- 07: FACE_CLOSEUP — "Go find your kids." ---
    _add(
        "07",
        set_name="city-avenue",
        subject="driver",
        figs={"driver": {"at": "prev", "facing": -12, "look": "devon"}, "devon": {"at": "prev", "facing": 30, "look": "driver"}},
        acts={"driver": [{"kind": "talk", "f": 4, "len": 32}, {"kind": "expr", "f": 2, "expr": "sad"}]},
        raw={
            "dur": _d("07"),
            "cam": _cam([78.4, 1.5, 10.8], [79.0, 1.32, 8.2], 38, [78.7, 1.5, 10.2], [79.0, 1.32, 8.2], (_d("07") - 1, 36), "cubicOut"),
        },
    )

    # --- 08: OVER_SHOULDER — Marcus & Devon hug quietly on Fifth Ave ---
    _add(
        "08",
        set_name="city-avenue",
        subject={"at": [79.7, 1.3, 8.2], "span": 3.0},
        figs={
            "driver": walk_path([[79.0, 0.0, 8.2], [79.4, 0.0, 8.4]], speed=0.02),
            "devon": walk_path([[80.4, 0.0, 8.2], [80.0, 0.0, 8.4]], speed=0.02),
        },
        acts={"driver": [{"kind": "reach", "f": 4, "target": [80.0, 1.1, 8.4], "len": 30}, {"kind": "expr", "f": 2, "expr": "happy_tears"}], "devon": [{"kind": "reach", "f": 6, "target": [79.4, 1.1, 8.4], "len": 30}, {"kind": "expr", "f": 2, "expr": "happy_tears"}]},
        raw={
            "dur": _d("08"),
            "tags": ["allow_rear", "hug"],
            "cam": _cam([79.7, 1.75, 12.2], [79.7, 1.3, 8.2], 44, [79.7, 1.7, 11.4], [79.7, 1.3, 8.2], (_d("08") - 1, 42), "linear"),
        },
    )

    # --- 09: THREE_QUARTER — Toby walks quietly forward down suburban modern street ---
    _add(
        "09",
        set_name="modern-home",
        cut=True,
        subject="hero",
        figs={"hero": walk_path([[159.0, 0.0, 3.6], [159.0, 0.0, 6.2]], speed=0.055)},
        acts={"hero": [{"kind": "lift", "f": 8, "len": 28}, {"kind": "expr", "f": 2, "expr": "sad"}]},
        raw={
            "dur": _d("09"),
            "cam": _cam([162.4, 1.8, 9.6], [159.0, 1.25, 4.4], 46, [161.6, 1.75, 9.0], [159.0, 1.25, 5.6], (_d("09") - 1, 44), "inOut"),
        },
    )

    # --- 10: CLOSEUP — Toby pauses & resolves to visit the people who mattered ---
    _add(
        "10",
        set_name="modern-home",
        subject="hero",
        figs={"hero": {"at": [159.0, 0.0, 6.2], "facing": 0}},
        acts={"hero": [{"kind": "nod", "f": 10, "len": 24}, {"kind": "expr", "f": 2, "expr": "happy"}]},
        raw={
            "dur": _d("10"),
            "cam": _cam([158.4, 1.5, 9.0], [159.0, 1.32, 6.2], 38, [158.6, 1.5, 8.4], [159.0, 1.32, 6.2], (_d("10") - 1, 36), "cubicOut"),
        },
    )

    # --- 11: CITY-GARAGE — Uncle Ray tunes CUSTOM VOXEL STEEL BIKE GEAR! ---
    _add(
        "11",
        set_name="city-garage",
        cut=True,
        subject="two:hero,ray",
        figs={
            "hero": walk_path([[238.2, 0.0, 5.0], spots["gr_hero"]], speed=0.045),
            "ray": {"at": spots["gr_ray"], "facing": 24, "look": "hero"},
        },
        acts={"ray": [{"kind": "lift", "f": 4, "len": 36}, {"kind": "wave", "f": 32, "len": 20}, {"kind": "expr", "f": 2, "expr": "happy"}], "hero": [{"kind": "expr", "f": 2, "expr": "happy"}]},
        raw={
            "dur": _d("11"),
            "blockProps": [_custom_bike_gear_prop([239.75, 1.18, 3.55], [239.75, 1.24, 3.55], _d("11"), f_move_start=6, f_move_end=36, attach=[{"who": "ray", "f0": 0, "f1": 999}])],
            "cam": _cam([237.4, 1.7, 8.6], [239.4, 1.25, 3.6], 46, [238.2, 1.65, 7.6], [239.4, 1.25, 3.2], (_d("11") - 1, 44), "inOut"),
        },
    )

    # --- 12: TWO_SHOT — Uncle Ray passes the CUSTOM VOXEL BIKE GEAR to Toby! ---
    _add(
        "12",
        set_name="city-garage",
        subject="two:hero,ray",
        figs={"hero": {"at": "prev", "facing": -32, "look": "ray"}, "ray": {"at": "prev", "facing": 32, "look": "hero"}},
        acts={
            "ray": [{"kind": "reach", "f": 6, "target": [238.8, 1.0, 3.2], "len": 26}, {"kind": "wipeBrow", "f": 34, "len": 22}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "hero": [{"kind": "reach", "f": 10, "target": [240.0, 1.0, 3.2], "len": 26}, {"kind": "expr", "f": 4, "expr": "happy_tears"}],
        },
        raw={
            "dur": _d("12"),
            "blockProps": [_custom_bike_gear_prop([239.72, 1.16, 3.55], [239.08, 1.16, 3.55], _d("12"), f_move_start=8, f_move_end=24, attach=[{"who": "ray", "f0": 0, "f1": 10}, {"who": "hero", "f0": 24, "f1": 999}])],
            "cam": _cam([237.8, 1.6, 7.6], [239.4, 1.2, 3.2], 44, [241.0, 1.55, 7.4], [239.4, 1.2, 3.2], (_d("12") - 1, 42), "inOut"),
        },
    )

    # --- 13: CITY-PARK-DUSK — Maya waiting with CUSTOM 3D ORIGAMI PAPER STAR! ---
    _add(
        "13",
        set_name="city-park-dusk",
        cut=True,
        subject="two:hero,maya",
        figs={
            "hero": walk_path([[319.1, 0.0, 2.2], [319.1, 0.0, 0.45]], speed=0.045),
            "maya": {"at": [320.9, 0.0, 0.45], "facing": 24, "look": "hero"},
        },
        acts={"maya": [{"kind": "sit", "f": 0, "len": _d("13")}, {"kind": "wave", "f": 6, "len": 28}, {"kind": "expr", "f": 2, "expr": "happy"}], "hero": [{"kind": "expr", "f": 2, "expr": "happy"}]},
        raw={
            "dur": _d("13"),
            "blockProps": [_custom_paper_star_prop([320.55, 1.05, 0.85], [320.55, 1.10, 0.85], _d("13"), f_move_start=6, f_move_end=32, attach=[{"who": "maya", "f0": 0, "f1": 999}])],
            "cam": _cam([317.8, 1.75, 6.2], [320.0, 1.15, 0.45], 46, [318.6, 1.65, 5.4], [320.0, 1.15, 0.45], (_d("13") - 1, 44), "inOut"),
        },
    )

    # --- 14: REACTION_CLOSEUP — Maya passes the CUSTOM 3D ORIGAMI STAR! ---
    _add(
        "14",
        set_name="city-park-dusk",
        subject="maya",
        figs={"maya": {"at": "prev", "facing": 24, "look": "hero"}, "hero": {"at": "prev", "facing": -30, "look": "maya"}},
        acts={
            "maya": [{"kind": "sit", "f": 0, "len": _d("14")}, {"kind": "reach", "f": 6, "target": [319.1, 1.0, 0.45], "len": 26}, {"kind": "talk", "f": 24, "len": 28}, {"kind": "wipeBrow", "f": 42, "len": 18}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "hero": [{"kind": "sit", "f": 0, "len": _d("14")}, {"kind": "reach", "f": 10, "target": [320.9, 1.0, 0.45], "len": 26}, {"kind": "expr", "f": 4, "expr": "happy_tears"}],
        },
        raw={
            "dur": _d("14"),
            "blockProps": [_custom_paper_star_prop([320.55, 1.08, 0.85], [319.45, 1.08, 0.85], _d("14"), f_move_start=8, f_move_end=24, attach=[{"who": "maya", "f0": 0, "f1": 10}, {"who": "hero", "f0": 24, "f1": 999}])],
            "cam": _cam([319.1, 1.55, 5.4], [320.0, 1.12, 0.65], 44, [319.6, 1.5, 4.8], [320.0, 1.12, 0.65], (_d("14") - 1, 42), "cubicOut"),
        },
    )

    # --- 15: MODERN-YARD (Milo drops stick at Toby's sneakers!) ---
    _add(
        "15",
        set_name="modern-yard",
        cut=True,
        subject="two:hero,dog",
        figs={
            "hero": {"at": spots["yd_hero"], "facing": -20, "look": "dog"},
            "dad": {"at": spots["yd_dad"], "facing": 24, "look": "dog"},
            "dog": walk_path([[400.0, 0.0, 5.2], spots["yd_dog"]], speed=0.045),
        },
        acts={"dog": [{"kind": "bounce", "f": 6, "len": 40}], "hero": [{"kind": "reach", "f": 12, "target": [400.0, 0.8, 3.8], "len": 28}, {"kind": "expr", "f": 2, "expr": "happy"}], "dad": [{"kind": "wave", "f": 10, "len": 28}, {"kind": "expr", "f": 2, "expr": "happy"}]},
        raw={
            "dur": _d("15"),
            "held": {"hero": [{"item": "stick", "f": 0}, {"item": None, "f": 18}]},
            "items": [{"item": "stick", "f": 18, "from": [400.0, 0.8, 3.8], "land": [399.3, 0.08, 3.0]}],
            "cam": _cam([398.4, 1.65, 8.8], [400.0, 0.9, 3.2], 46, [401.2, 1.6, 8.2], [400.0, 0.9, 3.2], (_d("15") - 1, 44), "inOut"),
        },
    )

    # --- 16: LOW_ANGLE — Milo happily playing one last round of fetch! ---
    _add(
        "16",
        set_name="modern-yard",
        subject="dog",
        figs={"dog": walk_path([[400.0, 0.0, 3.8], [400.0, 0.0, 4.4]], speed=0.03), "hero": {"at": "prev", "facing": -20, "look": "dog"}, "dad": {"at": "prev", "facing": 24, "look": "dog"}},
        acts={"dog": [{"kind": "bounce", "f": 0, "len": 40}], "hero": [{"kind": "armsUp", "f": 6, "len": 30}, {"kind": "expr", "f": 2, "expr": "happy_tears"}]},
        raw={
            "dur": _d("16"),
            "cam": _cam([400.8, 1.1, 7.6], [400.0, 1.1, 3.2], 46, [399.6, 1.2, 7.0], [400.0, 1.4, 2.8], (_d("16") - 1, 44), "cubicOut"),
        },
    )

    # --- 17: MODERN-HOME (sunset pours in as Toby walks into apartment dining room) ---
    _add(
        "17",
        set_name="modern-home",
        cut=True,
        subject="hero",
        figs={"hero": walk_path([[158.9, 0.0, 2.2], spots["hm_hero"]], speed=0.045), "dad": {"at": spots["hm_dad"], "facing": 24, "look": [160.0, 0.9, 0.8]}},
        acts={"hero": [{"kind": "expr", "f": 2, "expr": "sad"}], "dad": [{"kind": "sit", "f": 0, "len": _d("17")}, {"kind": "expr", "f": 2, "expr": "sad"}]},
        raw={
            "dur": _d("17"),
            "tags": ["allow_rear"],
            "blockProps": [
                visible_table([160.0, 0.0, 0.8], facing=0),
                visible_chair([158.9, 0.0, 0.1], facing=0),
                visible_chair([161.1, 0.0, 0.1], facing=0),
                visible_chair([160.0, 0.0, -0.8], facing=0),
                _custom_dinner_plate_prop(160.0, 0.84, 0.55, _d("17")),
            ],
            "texts": [{"at": [160.0, 1.42, -1.05], "face": "+z", "text": "MOM", "height": 0.24, "mode": "chalk", "color": "#fef3c7"}],
            "cam": _cam([158.4, 1.75, 4.8], [160.0, 1.2, 0.4], 46, [158.6, 1.65, 4.0], [160.0, 1.2, 0.2], (_d("17") - 1, 44), "linear"),
        },
    )

    # --- 18: MEDIUM — Dad already set three chairs around oak table ---
    _add(
        "18",
        set_name="modern-home",
        subject="dad",
        figs={"dad": {"at": "prev", "facing": 24, "look": [160.0, 0.9, 0.8]}, "hero": {"at": "prev", "facing": -24, "look": "dad"}},
        acts={"dad": [{"kind": "sit", "f": 0, "len": _d("18")}, {"kind": "lift", "f": 6, "len": 30}, {"kind": "expr", "f": 2, "expr": "sad"}]},
        raw={
            "dur": _d("18"),
            "blockProps": [
                visible_table([160.0, 0.0, 0.8], facing=0),
                visible_chair([158.9, 0.0, 0.1], facing=0),
                visible_chair([161.1, 0.0, 0.1], facing=0),
                visible_chair([160.0, 0.0, -0.8], facing=0),
                _custom_dinner_plate_prop(160.0, 0.84, 0.55, _d("18")),
            ],
            "texts": [{"at": [160.0, 1.42, -1.05], "face": "+z", "text": "MOM", "height": 0.24, "mode": "chalk", "color": "#fef3c7"}],
            "cam": _cam([162.4, 1.6, 5.2], [160.7, 1.15, 0.3], 44, [161.9, 1.55, 4.5], [160.8, 1.15, 0.3], (_d("18") - 1, 42), "cubicOut"),
        },
    )

    # --- 19: TWO_SHOT — Dad sets her CUSTOM VOXEL CERAMIC PLATE beside empty `MOM` chair ---
    _add(
        "19",
        set_name="modern-home",
        subject="two:hero,dad",
        figs={"hero": {"at": "prev", "facing": -24, "look": "dad"}, "dad": {"at": "prev", "facing": 24, "look": [160.0, 0.9, 0.8]}},
        acts={
            "dad": [{"kind": "sit", "f": 0, "len": _d("19")}, {"kind": "reach", "f": 8, "target": [160.0, 0.9, 0.8], "len": 28}, {"kind": "wipeBrow", "f": 36, "len": 18}, {"kind": "expr", "f": 2, "expr": "sad"}],
            "hero": [{"kind": "sit", "f": 0, "len": _d("19")}, {"kind": "headDrop", "f": 18, "len": 28}, {"kind": "expr", "f": 2, "expr": "sad"}],
        },
        raw={
            "dur": _d("19"),
            "blockProps": [
                visible_table([160.0, 0.0, 0.8], facing=0),
                visible_chair([158.9, 0.0, 0.1], facing=0),
                visible_chair([161.1, 0.0, 0.1], facing=0),
                visible_chair([160.0, 0.0, -0.8], facing=0),
                {
                    "path": [{"f": 0, "at": [160.65, 1.05, 0.55], "facing": 0.0}, {"f": 24, "at": [160.0, 0.84, 0.55], "facing": 0.0}, {"f": _d("19") - 1, "at": [160.0, 0.84, 0.55], "facing": 0.0}],
                    "boxes": _dinner_plate_boxes(0.0, 0.0, 0.0, upside_down=False),
                    "f0": 0, "shadow": True, "tags": ["custom_prop", "plate"],
                },
            ],
            "texts": [{"at": [160.0, 1.42, -1.05], "face": "+z", "text": "MOM", "height": 0.24, "mode": "chalk", "color": "#fef3c7"}],
            "cam": _cam([157.8, 1.75, 5.6], [160.0, 1.05, 0.2], 46, [162.0, 1.65, 5.4], [160.0, 1.05, 0.2], (_d("19") - 1, 44), "inOut"),
        },
    )

    # --- 20: CLOSEUP — CUSTOM VOXEL SILVER POCKET WATCH frozen right at 6:14! ---
    _add(
        "20",
        set_name="modern-home",
        subject="dad",
        figs={"dad": {"at": "prev", "facing": 24}, "hero": {"at": "prev", "facing": -24}},
        acts={"dad": [{"kind": "sit", "f": 0, "len": _d("20")}, {"kind": "lift", "f": 2, "len": 34}, {"kind": "expr", "f": 2, "expr": "sad"}]},
        raw={
            "dur": _d("20"),
            "blockProps": [
                visible_table([160.0, 0.0, 0.8], facing=0),
                _custom_pocket_watch_prop([160.45, 1.08, 0.72], _d("20"), scale=1.0, attach=[{"who": "dad", "f0": 0, "f1": 999}]),
            ],
            "cam": _cam([160.15, 1.32, 2.75], [160.55, 1.12, 0.65], 38, [160.35, 1.28, 2.25], [160.55, 1.10, 0.65], (_d("20") - 1, 36), "cubicOut"),
        },
    )

    # --- 21: FACE_CLOSEUP — Toby looking quietly at empty `MOM` chair ---
    _add(
        "21",
        set_name="modern-home",
        subject={"at": [159.4, 1.0, 0.0], "span": 2.4},
        figs={"hero": {"at": "prev", "facing": -12}, "dad": {"at": "prev", "facing": 24, "look": "hero"}},
        acts={"hero": [{"kind": "sit", "f": 0, "len": _d("21")}, {"kind": "headDrop", "f": 8, "len": 28}, {"kind": "expr", "f": 2, "expr": "sad"}]},
        raw={
            "dur": _d("21"),
            "blockProps": [visible_table([160.0, 0.0, 0.8], facing=0), visible_chair([160.0, 0.0, -0.8], facing=0)],
            "texts": [{"at": [160.0, 1.42, -1.05], "face": "+z", "text": "MOM", "height": 0.24, "mode": "chalk", "color": "#fef3c7"}],
            "cam": _cam([159.6, 1.35, 3.6], [159.4, 1.08, 0.0], 40, [159.3, 1.3, 3.0], [159.4, 1.08, 0.0], (_d("21") - 1, 38), "cubicOut"),
        },
    )

    # --- 22: HIGH_ANGLE SEPIA FLASHBACK — rainy city overpass when Toby was 7! ---
    _add(
        "22",
        set_name="rain-overpass",
        cut=True,
        subject="two:kid-7,dad",
        figs={"kid-7": {"at": spots["ov_kid"], "facing": -28, "look": "dad"}, "dad": {"at": spots["ov_dad"], "facing": 28, "look": "kid-7"}},
        acts={
            "kid-7": apply_anim("kneel_cry", f=0, length=_d("22"), expr="cry"),
            "dad": [{"kind": "kneel", "f": 0, "len": _d("22")}, {"kind": "reach", "f": 10, "target": [479.2, 1.6, 0.4], "len": 32}, {"kind": "expr", "f": 2, "expr": "sad"}],
        },
        raw={
            "dur": _d("22"),
            "held": {"dad": [{"item": "blue_orchid", "f": 0}, {"item": None, "f": 24}]},
            "flashback": [[0, 0.0], [8, 0.85], [_d("22") - 8, 0.85], [_d("22") - 1, 0.0]],
            "cam": _cam([479.2, 4.0, 6.8], [480.0, 1.55, 0.4], 48, [479.8, 3.4, 6.0], [480.0, 1.55, 0.4], (_d("22") - 1, 46), "inOut"),
        },
    )

    # --- 23: HERO — 7yo Toby clutching Mom's wet blue flower & CUSTOM SILVER POCKET WATCH ---
    _add(
        "23",
        set_name="rain-overpass",
        subject="kid-7",
        figs={"kid-7": {"at": "prev", "facing": -10}, "dad": {"at": "prev", "facing": 28, "look": "kid-7"}},
        acts={"kid-7": [{"kind": "kneel", "f": 0, "len": _d("23")}, {"kind": "lift", "f": 6, "len": 38}, {"kind": "wipeBrow", "f": 32, "len": 26}, {"kind": "expr", "f": 2, "expr": "sad"}]},
        raw={
            "dur": _d("23"),
            "flashback": [[0, 0.85], [_d("23") - 10, 0.85], [_d("23") - 1, 0.0]],
            "held": {"kid-7": [{"item": "blue_orchid", "f": 0}]},
            "blockProps": [_custom_pocket_watch_prop([479.55, 1.58, 0.72], _d("23"), scale=0.8, attach=[{"who": "kid-7", "f0": 0, "f1": 999}])],
            "cam": _cam([478.8, 2.0, 3.6], [479.2, 1.55, 0.4], 40, [479.0, 1.9, 3.0], [479.2, 1.55, 0.4], (_d("23") - 1, 38), "cubicOut"),
        },
    )

    # --- 24: TWO_SHOT — Dad: "Come up to the roof for our last goodbye." ---
    _add(
        "24",
        set_name="modern-home",
        cut=True,
        subject="two:hero,dad",
        figs={"hero": {"at": spots["hm_hero"], "facing": -28, "look": "dad"}, "dad": walk_path([[161.1, 0.0, 0.1], [161.1, 0.0, 0.6]], speed=0.025)},
        acts={
            "dad": [{"kind": "talk", "f": 4, "len": 34}, {"kind": "reach", "f": 18, "target": [158.9, 1.1, 0.1], "len": 26}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "hero": [{"kind": "nod", "f": 26, "len": 20}, {"kind": "expr", "f": 4, "expr": "sad"}],
        },
        raw={
            "dur": _d("24"),
            "held": {"dad": [{"item": "lantern", "f": 0}]},
            "cam": _cam([158.4, 1.6, 5.2], [160.0, 1.2, 0.1], 46, [161.2, 1.55, 4.9], [160.0, 1.2, 0.1], (_d("24") - 1, 44), "inOut"),
        },
    )

    # --- 25: SKYLINE-ROOF — Dad & Toby sit at OUR matching rooftop patio table + empty `MOM` chair! ---
    _add(
        "25",
        set_name="skyline-roof",
        cut=True,
        subject="two:hero,dad",
        figs={
            "dad": {"at": [558.75, 3.0, 1.35], "facing": -14, "look": "hero"},
            "hero": {"at": [561.25, 3.0, 1.35], "facing": 14, "look": "dad"},
        },
        acts={"dad": [{"kind": "sit", "f": 0, "len": _d("25")}, {"kind": "expr", "f": 2, "expr": "sad"}], "hero": [{"kind": "sit", "f": 0, "len": _d("25")}, {"kind": "expr", "f": 2, "expr": "worried"}]},
        raw={
            "dur": _d("25"),
            "blockProps": [_our_roof_patio_boxprop(560.0, 3.0, dur=_d("25"))],
            "texts": [{"at": [560.0, 4.42, -1.0], "face": "+z", "text": "MOM", "height": 0.24, "mode": "chalk", "color": "#fef3c7"}],
            "cam": _cam([556.8, 4.8, 8.2], [560.0, 3.9, 1.0], 46, [557.8, 4.7, 7.2], [560.0, 3.9, 1.0], (_d("25") - 1, 44), "inOut"),
        },
    )

    # --- 26: FACE_CLOSEUP — clouds peel back; Dad & Toby look UP (sky STILL unspoiled!) ---
    _add(
        "26",
        set_name="skyline-roof",
        subject="dad",
        figs={"dad": {"at": "prev", "facing": -14, "look": [559.0, 14.0, 5.0]}, "hero": {"at": "prev", "facing": 14, "look": [561.0, 14.0, 5.0]}},
        acts={"dad": [{"kind": "sit", "f": 0, "len": _d("26")}, {"kind": "lookUp", "f": 4, "len": 36}, {"kind": "expr", "f": 2, "expr": "shock"}], "hero": [{"kind": "sit", "f": 0, "len": _d("26")}, {"kind": "lookUp", "f": 6, "len": 34}, {"kind": "expr", "f": 6, "expr": "confused"}]},
        raw={
            "dur": _d("26"),
            "shake": [{"f": 10, "amp": 0.14, "len": 28}],
            "blockProps": [_our_roof_patio_boxprop(560.0, 3.0, dur=_d("26"))],
            "cam": _cam([558.0, 4.1, 4.6], [558.8, 3.9, 1.35], 38, [558.4, 4.2, 4.0], [558.8, 4.1, 1.35], (_d("26") - 1, 36), "cubicOut"),
        },
    )

    # --- 27: REVEAL #1 ONLY — EXACT MIRRORED ROOFTOPS! Matching table+chairs+plates on BOTH roofs (Mom & Toby-2 hidden!) ---
    _add(
        "27",
        set_name="skyline-roof",
        subject="two:hero,dad",
        figs={"dad": walk_path([[558.75, 3.0, 2.2], [558.75, 3.0, 2.6]], speed=0.015), "hero": walk_path([[561.25, 3.0, 2.2], [561.25, 3.0, 2.6]], speed=0.015)},
        acts={"dad": [{"kind": "lookUp", "f": 0, "len": 56}, {"kind": "expr", "f": 2, "expr": "shock"}], "hero": [{"kind": "lookUp", "f": 0, "len": 56}, {"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={
            "dur": _d("27"),
            "whip": [{"f": 0, "dir": "v", "len": 8}],
            "blockProps": [
                _our_roof_patio_boxprop(560.0, 3.0, dur=_d("27")),
                _animated_mirror_city_boxprop(560.0, 14.0, 14.0, _d("27"), include_furniture=True),
            ],
            "cam": _cam([560.0, 5.2, 17.8], [560.0, 8.5, 0.4], 54, [560.4, 5.4, 16.4], [560.0, 9.2, 0.2], (_d("27") - 1, 52), "inOut"),
        },
    )

    # --- 28: REACTION_CLOSEUP — Dad grips Toby's arm, speechless ---
    _add(
        "28",
        set_name="skyline-roof",
        subject="dad",
        figs={"dad": {"at": "prev", "facing": -18}, "hero": {"at": "prev", "facing": 18}},
        acts={"dad": [{"kind": "reach", "f": 4, "target": [560.55, 4.0, 2.6], "len": 28}, {"kind": "expr", "f": 2, "expr": "scared"}], "hero": [{"kind": "expr", "f": 2, "expr": "shock"}]},
        raw={
            "dur": _d("28"),
            "blockProps": [_our_roof_patio_boxprop(560.0, 3.0, dur=_d("28"))],
            "cam": _cam([558.2, 4.5, 5.4], [559.0, 4.35, 2.6], 38, [558.6, 4.5, 4.8], [559.0, 4.35, 2.6], (_d("28") - 1, 36), "cubicOut"),
        },
    )

    # --- 29: REVEAL #2 ONLY — CAMERA FLIPPED 180° (`up: [0, -1, 0]`)! Earth-2 POV — `toby-e2` stands RIGHT-SIDE UP! ---
    _add(
        "29",
        set_name="skyline-roof",
        cut=True,
        subject="toby-e2",
        figs={
            "dad": {"at": "prev", "facing": 160},
            "hero": {"at": "prev", "facing": -160},
            "toby-e2": walk_path([[561.15, 13.98, 2.1], [561.15, 13.98, 2.6]], speed=0.02),
        },
        acts={"toby-e2": [{"kind": "wave", "f": 10, "len": 40}, {"kind": "expr", "f": 2, "expr": "shock"}, {"kind": "expr", "f": 18, "expr": "happy"}]},
        raw={
            "dur": _d("29"),
            "tags": ["allow_rear"],
            "blockProps": [
                _our_roof_patio_boxprop(560.0, 3.0, dur=_d("29")),
                _animated_mirror_city_boxprop(560.0, 14.0, 14.0, _d("29"), include_furniture=True),
            ],
            "cam": _cam([562.4, 11.4, 8.2], [561.15, 12.9, 2.6], 42, [561.9, 11.7, 7.2], [561.15, 12.9, 2.6], (_d("29") - 1, 40), "inOut", up=[0, -1, 0]),
        },
    )

    # --- 30: REVEAL #3 — FLIPPED (`up: [0, -1, 0]`)! BOTH `toby-e2` (blue coat) & `mom-e2` stand RIGHT-SIDE UP together! ---
    _add(
        "30",
        set_name="skyline-roof",
        cut=True,
        subject="two:mom-e2,toby-e2",
        figs={
            "dad": {"at": "prev", "facing": -18},
            "hero": {"at": "prev", "facing": 18},
            "toby-e2": {"at": [561.15, 13.98, 2.6], "facing": 18, "look": "mom-e2"},
            "mom-e2": walk_path([[558.85, 13.98, 2.0], [558.85, 13.98, 2.6]], speed=0.022),
        },
        acts={
            "mom-e2": [{"kind": "wipeBrow", "f": 18, "len": 32}, {"kind": "patChest", "f": 42, "len": 22}, {"kind": "expr", "f": 4, "expr": "happy_tears"}],
            "toby-e2": [{"kind": "expr", "f": 2, "expr": "happy_tears"}],
        },
        raw={
            "dur": _d("30"),
            "held": {"mom-e2": [{"item": "blue_orchid", "f": 0}]},
            "blockProps": [
                _our_roof_patio_boxprop(560.0, 3.0, dur=_d("30")),
                _animated_mirror_city_boxprop(560.0, 14.0, 14.0, _d("30"), include_furniture=True),
            ],
            "cam": _cam([560.0, 11.4, 8.8], [560.0, 12.95, 2.6], 44, [559.6, 11.6, 7.6], [560.0, 12.95, 2.6], (_d("30") - 1, 42), "cubicOut", up=[0, -1, 0]),
        },
    )

    # --- 31: REVEAL #4 — FLIPPED (`up: [0, -1, 0]`)! BOTH `toby-e2` & `mom-e2` beside their empty `DAD` roof chair! ---
    _add(
        "31",
        set_name="skyline-descend",
        cut=True,
        subject="two:mom-e2,toby-e2",
        figs={
            "dad": {"at": [638.75, 3.0, 2.6], "facing": -18},
            "hero": {"at": [641.25, 3.0, 2.6], "facing": 18},
            "toby-e2": {"at": [638.8, 13.98, 1.4], "facing": -18, "look": "mom-e2"},
            "mom-e2": {"at": [641.2, 13.98, 1.4], "facing": 18, "look": "toby-e2"},
        },
        acts={"mom-e2": [{"kind": "headDrop", "f": 8, "len": 32}, {"kind": "expr", "f": 2, "expr": "cry"}], "toby-e2": [{"kind": "wipeBrow", "f": 10, "len": 30}, {"kind": "expr", "f": 2, "expr": "sad"}]},
        raw={
            "dur": _d("31"),
            "blockProps": [
                _our_roof_patio_boxprop(640.0, 3.0, dur=_d("31")),
                _animated_mirror_city_boxprop(640.0, 14.0, 14.0, _d("31"), include_furniture=True),
            ],
            "texts": [{"at": [640.0, 12.6, -0.95], "face": "+z", "text": "DAD", "height": 0.28, "mode": "chalk", "color": "#fef08a"}],
            "cam": _cam([640.8, 11.4, 8.6], [640.0, 12.85, 0.2], 46, [640.4, 11.7, 7.6], [640.0, 12.85, 0.2], (_d("31") - 1, 44), "inOut", up=[0, -1, 0]),
        },
    )

    # --- 32: CONTINUOUS DESCENT #1 (`14.0 -> 12.2` EVERY SINGLE FRAME!) ---
    _add(
        "32",
        set_name="skyline-descend",
        cut=True,
        subject="two:hero,dad",
        figs={
            "dad": walk_path([[638.75, 3.0, 2.2], [638.75, 3.0, 2.6]], speed=0.015),
            "hero": walk_path([[641.25, 3.0, 2.2], [641.25, 3.0, 2.6]], speed=0.015),
            "toby-e2": _descend_actor(638.8, 14.0, 12.2, 1.4, _d("32"), facing=0, look="dad"),
            "mom-e2": _descend_actor(641.2, 14.0, 12.2, 1.4, _d("32"), facing=0, look="hero"),
        },
        acts={
            "dad": [{"kind": "lookUp", "f": 0, "len": 56}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "hero": [{"kind": "lookUp", "f": 0, "len": 56}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "mom-e2": [{"kind": "armsUp", "f": 10, "len": 46}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "toby-e2": [{"kind": "armsUp", "f": 14, "len": 42}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
        },
        raw={
            "dur": _d("32"),
            "shake": [{"f": 8, "amp": 0.14, "len": 40}],
            "blockProps": [
                _our_roof_patio_boxprop(640.0, 3.0, dur=_d("32")),
                _animated_mirror_city_boxprop(640.0, 14.0, 12.2, _d("32"), include_furniture=True),
            ],
            "cam": _cam([640.0, 5.4, 16.0], [640.0, 8.1, 0.8], 54, [640.4, 5.6, 14.8], [640.0, 7.6, 0.8], (_d("32") - 1, 52), "inOut"),
        },
    )

    # --- 33: CONTINUOUS DESCENT #2 (`12.2 -> 10.4` + mirrored blue orchid lift!) ---
    _add(
        "33",
        set_name="skyline-descend",
        subject="dad",
        figs={
            "dad": {"at": [638.75, 3.0, 2.6], "facing": -12},
            "hero": {"at": [641.25, 3.0, 2.6], "facing": 20},
            "toby-e2": _descend_actor(638.8, 12.2, 10.4, 1.4, _d("33"), facing=0, look="dad"),
            "mom-e2": _descend_actor(641.2, 12.2, 10.4, 1.4, _d("33"), facing=0, look="hero"),
        },
        acts={
            "dad": [{"kind": "lookUp", "f": 0, "len": 56}, {"kind": "lift", "f": 4, "len": 54}, {"kind": "wipeBrow", "f": 38, "len": 22}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "mom-e2": [{"kind": "lift", "f": 10, "len": 48}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
        },
        raw={
            "dur": _d("33"),
            "held": {"dad": [{"item": "blue_orchid", "f": 0}], "mom-e2": [{"item": "blue_orchid", "f": 0}]},
            "shake": [{"f": 6, "amp": 0.16, "len": 40}],
            "blockProps": [
                _our_roof_patio_boxprop(640.0, 3.0, dur=_d("33")),
                _animated_mirror_city_boxprop(640.0, 12.2, 10.4, _d("33"), include_furniture=True),
            ],
            "cam": _cam([637.8, 4.4, 6.4], [638.75, 4.6, 2.6], 40, [638.3, 4.6, 5.6], [638.75, 5.1, 2.6], (_d("33") - 1, 38), "cubicOut"),
        },
    )

    # --- 34: SYMMETRICAL VERTICAL REACH (`10.4 -> 8.8`, warm glowing string lights between both families!) ---
    _add(
        "34",
        set_name="skyline-descend",
        subject="two:hero,dad",
        figs={
            "dad": {"at": [638.75, 3.0, 2.6], "facing": -12},
            "hero": {"at": [641.25, 3.0, 2.6], "facing": 12},
            "toby-e2": _descend_actor(638.8, 10.4, 8.8, 1.4, _d("34"), facing=0, look="dad"),
            "mom-e2": _descend_actor(641.2, 10.4, 8.8, 1.4, _d("34"), facing=0, look="hero"),
        },
        acts={
            "dad": [{"kind": "armsUp", "f": 0, "len": 54}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "hero": [{"kind": "armsUp", "f": 0, "len": 54}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "mom-e2": [{"kind": "armsUp", "f": 0, "len": 54}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "toby-e2": [{"kind": "armsUp", "f": 0, "len": 54}, {"kind": "expr", "f": 2, "expr": "happy_tears"}],
        },
        raw={
            "dur": _d("34"),
            "shake": [{"f": 4, "amp": 0.20, "len": 44}],
            "blockProps": [_animated_mirror_city_boxprop(640.0, 10.4, 8.8, _d("34"), include_furniture=False)],
            "cam": _cam([640.0, 5.5, 9.6], [640.0, 5.9, 1.4], 48, [640.0, 5.6, 8.4], [640.0, 5.8, 1.4], (_d("34") - 1, 46), "inOut"),
        },
    )

    # --- 35: INTIMATE GOLDEN SPARK (`8.8 -> 8.0` — ALL FOUR: dad+hero bottom, toby-e2+mom-e2 top reaching!) ---
    _add(
        "35",
        set_name="skyline-descend",
        subject="two:hero,dad",
        figs={
            "dad": {"at": [638.75, 3.0, 2.6], "facing": -14},
            "hero": {"at": [641.25, 3.0, 2.6], "facing": 14},
            "toby-e2": _descend_actor(638.8, 8.8, 8.0, 1.4, _d("35"), facing=0, look="dad"),
            "mom-e2": _descend_actor(641.2, 8.8, 8.0, 1.4, _d("35"), facing=0, look="hero"),
        },
        acts={
            "hero": apply_anim("reach_up_plead", f=0, length=64, expr="happy_tears"),
            "toby-e2": apply_anim("reach_up_plead", f=0, length=64, expr="happy_tears"),
            "dad": apply_anim("reach_up_plead", f=0, length=64, expr="happy_tears"),
            "mom-e2": apply_anim("reach_up_plead", f=0, length=64, expr="happy_tears"),
        },
        raw={
            "dur": _d("35"),
            "shake": [{"f": 6, "amp": 0.18, "len": 44}],
            "blockProps": [_animated_mirror_city_boxprop(640.0, 8.8, 8.0, _d("35"), include_furniture=False)],
            "bursts": [
                {"f": 18, "at": [640.0, 5.5, 1.4], "colors": ["#fef08a", "#fde68a", "#ffffff"], "n": 20, "cause": "golden_spark_gap"},
                {"f": 34, "at": [640.0, 5.5, 1.4], "colors": ["#fbbf24", "#fef9c3", "#ffffff"], "n": 16, "cause": "golden_spark_pulse"},
            ],
            "eyelids": [[0, 0.0], [44, 0.0], [66, 0.85]],
            "cam": _cam([640.0, 5.5, 10.6], [640.0, 5.5, 1.4], 48, [640.0, 5.5, 9.2], [640.0, 5.5, 1.4], (_d("35") - 1, 44), "cubicOut"),
        },
    )

    # --- 36: Farewell flash — Maya smiling straight up through happy tears holding CUSTOM ORIGAMI STAR! ---
    _add(
        "36",
        set_name="city-park-dusk",
        cut=True,
        subject="maya",
        figs={"maya": {"at": [320.9, 0.0, 0.45], "facing": 0, "look": [320.9, 14.0, 5.0]}},
        acts={"maya": [{"kind": "sit", "f": 0, "len": _d("36")}, {"kind": "lookUp", "f": 2, "len": 32}, {"kind": "wipeBrow", "f": 14, "len": 22}, {"kind": "expr", "f": 2, "expr": "happy_tears"}]},
        raw={
            "dur": _d("36"),
            "blockProps": [_custom_paper_star_prop([320.55, 1.15, 0.85], [320.55, 1.24, 0.85], _d("36"), f_move_start=4, f_move_end=34, attach=[{"who": "maya", "f0": 0, "f1": 999}])],
            "cam": _cam([320.2, 1.55, 4.1], [320.9, 1.18, 0.45], 40, [320.5, 1.6, 3.6], [320.9, 1.25, 0.45], (_d("36") - 1, 38), "cubicOut"),
        },
    )

    # --- 37: Farewell flash — Marcus & Devon holding tight beneath Fifth Ave dusk lights! ---
    _add(
        "37",
        set_name="city-avenue",
        cut=True,
        subject="two:driver,devon",
        figs={"driver": {"at": spots["av_driver"], "facing": -30}, "devon": {"at": spots["av_devon"], "facing": 30}},
        acts={"driver": [{"kind": "reach", "f": 2, "target": [80.4, 1.1, 8.2], "len": 30}, {"kind": "expr", "f": 2, "expr": "happy_tears"}], "devon": [{"kind": "reach", "f": 4, "target": [79.0, 1.1, 8.2], "len": 30}, {"kind": "expr", "f": 2, "expr": "happy_tears"}]},
        raw={
            "dur": _d("37"),
            "tags": ["hug"],
            "cam": _cam([78.2, 1.6, 12.0], [79.7, 1.25, 8.2], 44, [81.0, 1.55, 11.6], [79.7, 1.25, 8.2], (_d("37") - 1, 42), "inOut"),
        },
    )

    # --- 38: SPACE-GOLD FINALE — High-detail twin Earths kissing with glowing magma/gold seam + 6:14 -> 6:15 + fadeBlack! ---
    _add(
        "38",
        set_name="space-gold",
        cut=True,
        subject="hero",
        figs={"hero": {"at": [0.0, 0.0, -45.0], "facing": 0, "hidden": True}},
        acts={},
        raw={
            "dur": _d("38"),
            "tags": ["held_beat"],
            "shake": [{"f": 40, "amp": 0.42, "len": 46}],
            "bursts": [
                {"f": 40, "at": [0.0, 8.0, -14.0], "colors": ["#ffffff", "#fef08a", "#fbbf24"], "n": 28, "cause": "golden_sky_touch"},
                {"f": 54, "at": [0.0, 8.0, -14.0], "colors": ["#fef9c3", "#f59e0b", "#ea580c"], "n": 24, "cause": "golden_sky_embers"},
            ],
            "blockProps": [
                _animated_earth_boxprop([0.0, 21.6, -14.0], [0.0, 16.0, -14.0], _d("38"), radius=8.0, seed=11, spin=16.0, glow_contact=True),
                _animated_earth_boxprop([0.0, -5.6, -14.0], [0.0, 0.0, -14.0], _d("38"), radius=8.0, seed=31, spin=-16.0, glow_contact=True),
                # Radiant golden collision core flare between kissing poles
                {
                    "path": [{"f": 0, "at": [0.0, 8.0, -14.0], "facing": 0.0}, {"f": 38, "at": [0.0, 8.0, -14.0], "facing": 0.0}, {"f": _d("38") - 1, "at": [0.0, 8.0, -14.0], "facing": 45.0}],
                    "boxes": [
                        _tex_box(5.6, 0.7, 5.6, "block/ochre_froglight_side", (0.0, -0.35, 0.0)),
                        _tex_box(3.8, 1.2, 3.8, "block/pearlescent_froglight_side", (0.0, -0.60, 0.0)),
                        _tex_box(7.8, 0.3, 7.8, "block/shroomlight", (0.0, -0.15, 0.0)),
                    ],
                    "f0": 38, "shadow": False, "tags": ["custom_prop", "flare"],
                },
            ],
            "worldMarks": [
                {"at": [0.0, 8.0, 10.0], "text": "6:14", "color": "#fef3c7", "scale": 1.4, "from": 0, "to": 42},
                {"at": [0.0, 8.0, 10.0], "text": "6:15", "color": "#fde047", "scale": 1.65, "from": 44},
            ],
            "fadeBlack": [[0, 0.0], [60, 0.0], [_d("38") - 1, 1.0]],
            "cam": _cam([0.0, 8.0, 56.0], [0.0, 8.0, -14.0], 54, [0.0, 8.0, 44.0], [0.0, 8.0, -14.0], (_d("38") - 1, 50), "inOut"),
        },
    )

    shots_rows = []
    cursor = 0
    for i in range(1, 39):
        sid = f"{i:02d}"
        dur = _d(sid)
        shots_rows.append({"id": sid, "a": cursor, "b": cursor + dur - 1, "trans": "cut", "cam": SHOT_PRESETS[sid], "cues": []})
        cursor += dur
    (proj_dir / "anim" / "shots.json").write_text(
        json.dumps({"fps": 30, "shots": shots_rows}, indent=2) + "\n", encoding="utf-8"
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
