#!/usr/bin/env python3
"""Shared helpers for `in-this-town-no-reflection` autokey parts."""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[3]
for p in (str(ROOT / "scripts"), str(ROOT / "templates" / "reusable")):
    if p not in sys.path:
        sys.path.insert(0, p)

from cast_skins import build_cast  # noqa: E402

CAST = build_cast({
    "hero": "itt_hero",
    "girl": "itt_girl",
    "kid1": "kid_blue",
    "kid2": "kid_friend",
    "kid3": "kid_stranger",
    "lamp": "villager_librarian",
    "vil1": "villager_farmer",
    "vil2": "villager_butcher",
    "vil3": "villager_cleric",
    "vil4": "villager_desert",
    "vil5": "villager_taiga",
    "vil6": "villager_savanna",
})

# ---------------------------------------------------------------- reflections
def refl(*ids: str) -> list[dict]:
    """Water reflections for actors standing on the bank (z=-0.45)."""
    out = []
    alphas = [0.70, 0.74, 0.68, 0.72, 0.66, 0.76, 0.71]
    for i, a in enumerate(ids):
        out.append({
            "actor": a,
            "waterY": -0.04,
            "alpha": alphas[i % len(alphas)],
            "tint": "#6caad8",
            "zOffset": 0.72,
        })
    return out

# ---------------------------------------------------------------- scarves
RED = "#c0392b"
RED2 = "#d94a3d"
RED3 = "#b43327"


def worn_scarf(x: float, z: float, y: float = 1.42, path: list[dict] | None = None) -> dict:
    """Scarf worn around the girl's neck (collar + two hanging tails)."""
    boxes = [
        {"size": [0.62, 0.14, 0.62], "off": [0.0, 0.0, 0.0], "color": RED},
        {"size": [0.16, 0.50, 0.08], "off": [0.16, -0.44, 0.32], "color": RED2},
        {"size": [0.12, 0.36, 0.07], "off": [-0.18, -0.30, 0.30], "color": RED3},
    ]
    if path is None:
        path = [{"f": 0, "at": [x, y, z], "facing": 0.0}]
    return {"path": path, "boxes": boxes, "f0": 0, "shadow": False}


def tied_scarf(hidden: bool = False, hide_at=None, show_at=None) -> dict:
    """Scarf tied to the dock post at [3.5, 2.1, 2.5]."""
    at = [3.5, 2.1, 2.5]
    boxes = [
        {"size": [1.06, 0.22, 1.06], "off": [0.0, 0.0, 0.0], "color": RED},
        {"size": [0.26, 0.26, 0.24], "off": [-0.16, 0.02, -0.60], "color": RED2},
        {"size": [0.16, 0.66, 0.09], "off": [-0.30, -0.64, -0.54], "color": RED3},
        {"size": [0.13, 0.52, 0.08], "off": [0.02, -0.50, -0.58], "color": RED2},
    ]
    if show_at is not None:
        path = [
            {"f": 0, "at": at, "hidden": True},
            {"f": show_at, "at": at, "hidden": False},
            {"f": "end", "at": at, "hidden": False},
        ]
    elif hide_at is not None:
        path = [
            {"f": 0, "at": at, "hidden": bool(hidden)},
            {"f": hide_at, "at": at, "hidden": True},
        ]
    else:
        path = [{"f": 0, "at": at, "hidden": bool(hidden)}]
    return {"path": path, "boxes": boxes, "f0": 0, "shadow": False}


def hand_scarf(path: list[dict], long_end: bool = False) -> dict:
    """Scarf bundle in the hero's hand; `long_end` adds the long red end for the throw."""
    boxes = [
        {"size": [0.34, 0.28, 0.30], "off": [0.0, 0.0, 0.0], "color": RED},
        {"size": [0.15, 0.56, 0.08], "off": [0.14, -0.52, 0.10], "color": RED2},
        {"size": [0.12, 0.40, 0.07], "off": [-0.14, -0.36, 0.08], "color": RED3},
    ]
    if long_end:
        boxes.append({"size": [0.16, 0.07, 1.30], "off": [0.0, -0.02, 0.80], "color": RED2})
    return {"path": path, "boxes": boxes, "f0": 0, "shadow": False}


def taut_chain_static(a: list[float], b: list[float], n: int = 12) -> dict:
    """A taut red line of n cubes from hero hand a to girl b (static, relative to a)."""
    boxes = []
    for i in range(n):
        t = (i + 0.5) / n
        px = a[0] + (b[0] - a[0]) * t
        py = a[1] + (b[1] - a[1]) * t
        pz = a[2] + (b[2] - a[2]) * t
        boxes.append({
            "size": [0.20, 0.26, 0.20],
            "off": [px - a[0], py - a[1], pz - a[2]],
            "color": RED2 if i % 2 == 0 else RED,
        })
    return {"path": [{"f": 0, "at": list(a), "facing": 0.0}], "boxes": boxes, "f0": 0, "shadow": False}


def taut_chain_dynamic(a_keys: list[tuple], b_keys: list[tuple], n: int = 12) -> list[dict]:
    """n separate cubes whose keyed paths span hero hand keys -> girl chest keys."""
    frames = [k[0] for k in a_keys]
    out = []
    for i in range(n):
        t = (i + 0.5) / n
        path = []
        for idx, f in enumerate(frames):
            pa = a_keys[idx][1]
            pb = b_keys[idx][1]
            path.append({
                "f": f,
                "at": [round(pa[0] + (pb[0] - pa[0]) * t, 3),
                       round(pa[1] + (pb[1] - pa[1]) * t, 3),
                       round(pa[2] + (pb[2] - pa[2]) * t, 3)],
                "facing": 0.0,
            })
        out.append({
            "path": path,
            "boxes": [{"size": [0.20, 0.26, 0.20], "off": [0.0, 0.0, 0.0],
                       "color": RED2 if i % 2 == 0 else RED}],
            "f0": 0,
            "shadow": False,
        })
    return out


def shared_scarf(hidden: bool = False, hide_at=None, show_at=None) -> dict:
    """Scarf wrapped around both hero and girl on the bank at [1.25, 0.98, -0.42]."""
    at = [1.25, 0.98, -0.42]
    boxes = [
        {"size": [1.62, 0.20, 0.26], "off": [0.0, 0.0, 0.02], "color": RED},
        {"size": [0.30, 0.72, 0.13], "off": [-0.62, -0.66, 0.16], "color": RED2},
        {"size": [0.30, 0.72, 0.13], "off": [0.62, -0.66, 0.16], "color": RED3},
    ]
    if show_at is not None:
        path = [
            {"f": 0, "at": at, "hidden": True},
            {"f": show_at, "at": at, "hidden": False},
            {"f": "end", "at": at, "hidden": False},
        ]
    elif hide_at is not None:
        path = [
            {"f": 0, "at": at, "hidden": bool(hidden)},
            {"f": hide_at, "at": at, "hidden": True},
        ]
    else:
        path = [{"f": 0, "at": at, "hidden": bool(hidden)}]
    return {"path": path, "boxes": boxes, "f0": 0, "shadow": False}


WOOD_COLORS = ["#8b5a2b", "#6b472d", "#a06a3a", "#4f321f"]
WATER_COLORS = ["#6caad8", "#9fd4ff", "#4a86b8", "#d8f0ff"]
WARM_COLORS = ["#ffd860", "#ffb347", "#fff2c0", "#ff9d2e"]
