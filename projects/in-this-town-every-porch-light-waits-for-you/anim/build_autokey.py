#!/usr/bin/env python3
"""Shot choreography for `in-this-town-every-porch-light-waits-for-you`.

29 shots, one per narration cue (shots.json ids 01..29):
  lane-sunset   01-03  the town rule, racing the sun home, the fastest kid
  creek-sunset  04-05  skipping stones, the sun dropping fast
  lane-lit      06-08  his porch lantern glows gold, Mom waiting on the porch
  lane-dusk2    09-13  the lantern knocked off and cracked, every porch but his stays dark
  lane-dark     14-15  alone on the cold step, Mom had stopped waiting
  porch-night   16-21  the clatter, the ladder, Mom fixing the lantern before morning
  porch-hung    22-24  "I don't care if you're late", the hug
  lane-new      25-29  the next evening, the light for Mom, the saved seat

Every raw FX frame is computed from the aligned words (core.L), so a re-record keeps the sync.
Camera convention: subject target lists carry an explicit "facing": 0 so the camera stays on
the lane side (+Z, south) and looks north at the cottage fronts. Facing convention is
0=+Z (south/camera), -90=+X (east), +90=-X (west), 180=-Z (north).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import build_cast  # noqa: E402
from mcshort import core  # noqa: E402

SLUG = PROJ.name
S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))

GOLD = ["#ffd36a", "#ffb347", "#fff5c2"]
ORANGE = ["#ffb347", "#ffd98a", "#ffffff"]
ASH = ["#8a8f99", "#5b616c", "#3a3f47"]
SPLASH = ["#d6f1ff", "#ffffff", "#8bd0ff"]

LANE = S["lane"]
CREEK = S["creek"]
PORCH = S["porch"]


# --------------------------------------------------------------------------- box prop builders
def _box(size, *, tex=None, color=None, off=(0, 0, 0)):
    b = {"size": [float(v) for v in size], "off": [float(v) for v in off]}
    if tex:
        b["tex"] = str(tex)
    if color:
        b["color"] = str(color)
    return b


def _prop(at, boxes, *, facing=0.0, rot=None, f0=0, path=None):
    if path is None:
        pt = {"f": int(f0), "at": [round(float(v), 3) for v in at], "facing": float(facing)}
        if rot:
            pt["rot"] = [float(r) for r in rot]
        path = [pt]
    return {"path": path, "boxes": boxes, "f0": int(f0), "shadow": True}


CRATE_BOXES = [
    _box([0.94, 0.88, 0.94], tex="block/oak_planks", off=[0, 0.06, 0]),
    _box([0.98, 0.07, 0.98], tex="block/spruce_planks", off=[0, 0.0, 0]),
    _box([0.98, 0.07, 0.98], tex="block/spruce_planks", off=[0, 0.93, 0]),
    _box([0.08, 0.94, 0.08], tex="block/spruce_planks", off=[-0.43, 0.02, -0.43]),
    _box([0.08, 0.94, 0.08], tex="block/spruce_planks", off=[0.43, 0.02, -0.43]),
    _box([0.08, 0.94, 0.08], tex="block/spruce_planks", off=[-0.43, 0.02, 0.43]),
    _box([0.08, 0.94, 0.08], tex="block/spruce_planks", off=[0.43, 0.02, 0.43]),
]


def crates():
    return [
        _prop([69.5, 0.0, 0.5], CRATE_BOXES),
        _prop([71.5, 0.0, 0.5], CRATE_BOXES),
    ]


def ladder(at, *, facing=0.0, rot=None, path=None, f0=0):
    h = 2.0
    boxes = [
        _box([0.09, h, 0.09], tex="block/oak_planks", off=[-0.26, 0, 0]),
        _box([0.09, h, 0.09], tex="block/oak_planks", off=[0.26, 0, 0]),
    ]
    for i in range(5):
        boxes.append(_box([0.56, 0.08, 0.07], tex="block/oak_planks", off=[0, 0.26 + i * 0.38, 0]))
    return _prop(at, boxes, facing=facing, rot=rot, path=path, f0=f0)


def broken_lantern():
    body = [
        _box([0.34, 0.07, 0.34], color="#24272d", off=[0, 0, 0]),
        _box([0.30, 0.06, 0.30], color="#30343b", off=[0.05, 0.24, 0]),
        _box([0.05, 0.2, 0.05], color="#3b4049", off=[-0.13, 0.07, 0.13]),
        _box([0.05, 0.2, 0.05], color="#3b4049", off=[0.13, 0.07, 0.13]),
        _box([0.05, 0.2, 0.05], color="#3b4049", off=[-0.13, 0.07, -0.13]),
        _box([0.13, 0.16, 0.03], color="#ffd36a", off=[-0.04, 0.07, 0.15]),
        _box([0.10, 0.11, 0.03], color="#8a6a3a", off=[0.09, 0.07, 0.14]),
    ]
    shards = [
        _box([0.14, 0.03, 0.09], color="#ffcf6a", off=[0, 0.0, 0]),
        _box([0.09, 0.03, 0.07], color="#5b616c", off=[0.22, 0.0, 0.12]),
        _box([0.11, 0.025, 0.06], color="#ffd36a", off=[-0.2, 0.0, 0.16]),
        _box([0.07, 0.04, 0.07], color="#2b2e36", off=[0.1, 0.0, -0.16]),
    ]
    return [
        _prop([1.45, 0.02, 3.52], body, rot=[0, 0, 22]),
        _prop([1.95, 0.02, 3.35], shards, rot=[0, 20, 0]),
    ]


BRACKET_BOXES = [
    _box([0.42, 0.08, 0.12], color="#2a2d34", off=[0, 0, 0]),
    _box([0.07, 0.22, 0.07], color="#1c1f24", off=[0, 0.04, 0.06]),
    _box([0.12, 0.05, 0.07], color="#1c1f24", off=[0, 0.22, 0.06]),
]


def empty_bracket(at):
    return _prop([at[0], at[1], at[2]], BRACKET_BOXES)


BENCH_BOXES = [
    _box([0.84, 0.08, 0.52], tex="block/oak_planks", off=[0, 0.36, 0]),
    _box([0.08, 0.36, 0.08], tex="block/oak_planks", off=[-0.35, 0.0, -0.2]),
    _box([0.08, 0.36, 0.08], tex="block/oak_planks", off=[0.35, 0.0, -0.2]),
    _box([0.08, 0.36, 0.08], tex="block/oak_planks", off=[-0.35, 0.0, 0.2]),
    _box([0.08, 0.36, 0.08], tex="block/oak_planks", off=[0.35, 0.0, 0.2]),
    _box([0.70, 0.11, 0.42], color="#b83c3c", off=[0, 0.44, 0.0]),
    _box([0.84, 0.40, 0.07], tex="block/oak_planks", off=[0, 0.44, -0.23]),
    _box([0.68, 0.30, 0.05], color="#b83c3c", off=[0, 0.49, -0.18]),
]


def bench(at):
    return _prop(at, BENCH_BOXES)


def build_autokey(proj_dir: Path) -> None:
    core.init(SLUG)  # word frames for the raw FX keys
    W = lambda sid, word, nth=0: core.L(sid, word, nth)
    N = lambda sid: core.N(sid)
    F2 = lambda a, b: core.face(a, b)  # facing that turns a figure at a toward b

    # camera subject that stays on the lane side (+Z south) looking north at the set
    def south(*pts, pad=0.35):
        return {"targets": list(pts), "facing": 0.0, "pad": pad}

    def burst(f, at, colors=GOLD, n=12, speed=1.8):
        return {"f": int(f), "at": [round(float(v), 3) for v in at], "colors": list(colors),
                "n": int(n), "speed": float(speed)}

    cast = build_cast({
        "hero": "itt_hero",
        "mom": "itt_mom",
        "kid-girl": ("itt_girl", {"h": 1.5, "scale": 0.84}),
        "kid-boy": "kid_blue",
    })
    sb = ShotBuilder("in-this-town", cast=cast, default_set="lane-sunset", slug=SLUG)
    sb.cfg["maxCuts"] = 32

    # ============================================================ lane-sunset 01-03
    # ------------------------------------------------------------------ 01 hook: every porch lantern lights at sunset
    f_lan = W("01", "lantern")
    f_set = W("01", "sunset")
    p_hero1a = [8.6, 0.0, 5.9]
    p_hero1b = [10.2, 0.0, 5.6]
    p_kg1 = [11.5, 0.0, 1.6]
    p_kb1 = [13.0, 0.0, 1.8]
    sb.add_shot(
        "01", set_name="lane-sunset", cut=True,
        subject=south("hero", "kid-girl", "kid-boy", pad=0.35),
        shot="wide", azimuth=24, azimuth_to=16, elevation=10, elevation_to=8, fov=52, fov_to=50,
        figs={
            "hero": {"walk": {"via": [p_hero1a, p_hero1b], "speed": 0.05},
                     "facing": F2(p_hero1a, p_hero1b), "look": "kid-girl"},
            "kid-girl": {"at": p_kg1, "facing": F2(p_kg1, p_hero1b), "look": "hero", "tag": "Lily"},
            "kid-boy": {"at": p_kb1, "facing": F2(p_kb1, p_hero1b), "look": "hero", "tag": "Sam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "happy"},
                     {"kind": "wave", "f": f_lan, "len": 24}],
            "kid-girl": [{"kind": "wave", "f": 10, "len": 26},
                         {"kind": "bounce", "f": 22, "len": 28},
                         {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-boy": [{"kind": "bounce", "f": 6, "len": 26},
                        {"kind": "wave", "f": 24, "len": 24},
                        {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        sub_shots=[
            {"shot": "wide", "move": "push",
             "subject": south("hero", "kid-girl", "kid-boy", pad=0.35),
             "start": 0, "end": f_set, "azimuth": 24, "azimuthTo": 16,
             "elevation": 10, "elevationTo": 8, "fov": 52, "fovTo": 50},
            {"shot": "medium", "move": "cut",
             "subject": south("hero", "kid-girl", "kid-boy", pad=0.38),
             "start": f_set, "end": "end", "azimuth": 8, "azimuthTo": 0,
             "elevation": 8, "elevationTo": 6, "fov": 46, "fovTo": 44},
        ],
        raw={
            "bursts": [
                burst(f_lan, LANE["e1_lantern"], GOLD, 12, 1.8),
                burst(f_set, LANE["e2_lantern"], GOLD, 10, 1.6),
                burst(f_set + 12, [15.0, 2.4, 4.6], GOLD, 10, 1.6),
            ],
            "sunDisc": {"size": 1.0},
        },
    )

    # ------------------------------------------------------------------ 02 racing the sun home
    f_raced = W("02", "raced")
    f_home = W("02", "home")
    p_hero2a = [8.6, 0.0, 6.1]
    p_hero2b = [2.2, 0.0, 4.9]
    sb.add_shot(
        "02", set_name="lane-sunset", cut=True,
        subject=south("hero", pad=0.28),
        shot="three_quarter", azimuth=-22, azimuth_to=-14, elevation=9, elevation_to=7, fov=46, fov_to=44,
        figs={
            "hero": {"walk": {"via": [p_hero2a, p_hero2b], "speed": 0.085},
                     "facing": F2(p_hero2a, p_hero2b), "look": [1.5, 1.6, 2.5]},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "bounce", "f": 4, "len": 20},
                     {"kind": "expr", "f": 0, "expr": "happy"},
                     {"kind": "nod", "f": f_raced, "n": 2},
                     {"kind": "lookUp", "f": max(0, f_home - 10), "len": 22}],
        },
        raw={
            "glints": [{"actor": "hero", "f": f_raced, "mode": "joy"}],
            "sunDisc": {"size": 1.0},
        },
    )

    # ------------------------------------------------------------------ 03 the fastest kid, no night light
    f_fast = W("03", "fastest")
    f_need = W("03", "need")
    p_hero3 = [0.7, 0.0, 4.6]
    p_kg3 = [-1.1, 0.0, 5.0]
    p_kb3 = [2.3, 0.0, 5.0]
    sb.add_shot(
        "03", set_name="lane-sunset", cut=True,
        subject=south("hero", "kid-girl", "kid-boy", pad=0.35),
        shot="medium", azimuth=12, azimuth_to=4, elevation=8, elevation_to=6, fov=46, fov_to=44,
        figs={
            "hero": {"at": p_hero3, "facing": 0, "look": "cam"},
            "kid-girl": {"at": p_kg3, "facing": F2(p_kg3, p_hero3), "look": "hero"},
            "kid-boy": {"at": p_kb3, "facing": F2(p_kb3, p_hero3), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "patChest", "f": f_fast, "len": 24},
                     {"kind": "armsCrossed", "f": max(0, f_need - 4), "len": 9999},
                     {"kind": "headShake", "f": f_need, "len": 16},
                     {"kind": "expr", "f": 0, "expr": "happy"},
                     {"kind": "expr", "f": f_need, "expr": "excited"}],
            "kid-girl": [{"kind": "bounce", "f": 8, "len": 26}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-boy": [{"kind": "wave", "f": 14, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "glints": [{"actor": "hero", "f": f_fast, "mode": "tink"}],
        },
    )

    # ============================================================ creek-sunset 04-05
    # ------------------------------------------------------------------ 04 skipping stones at the creek
    f_skip = W("04", "skip")
    p_hero4 = [80.5, 0.0, 12.6]
    stone_frames = [f_skip, f_skip + 12, f_skip + 24]
    stone_land = [[77.6, 0.05, 6.2], [75.8, 0.05, 4.4], [78.4, 0.05, 5.6]]
    sb.add_shot(
        "04", set_name="creek-sunset", cut=True, subject="hero",
        shot="three_quarter", azimuth=-58, azimuth_to=-46, elevation=10, elevation_to=8, fov=48, fov_to=46,
        figs={
            "hero": {"at": p_hero4, "facing": F2(p_hero4, [77.0, 0.0, 5.0]), "look": [77.0, 0.3, 5.2]},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "present", "f": stone_frames[0] - 4, "len": 12, "target": [77.6, 0.5, 6.4]},
                     {"kind": "present", "f": stone_frames[1] - 4, "len": 12, "target": [75.8, 0.5, 4.6]},
                     {"kind": "present", "f": stone_frames[2] - 4, "len": 12, "target": [78.4, 0.5, 5.8]},
                     {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "items": [
                {"item": "cobblestone", "from": [80.1, 1.15, 11.4], "land": stone_land[i],
                 "f": stone_frames[i], "toss": 10, "until": stone_frames[i] + 16}
                for i in range(3)
            ],
            "bursts": [
                burst(stone_frames[i] + 10, stone_land[i], SPLASH, 10, 1.5) for i in range(3)
            ],
        },
    )

    # ------------------------------------------------------------------ 05 the sun drops fast
    f_sun = W("05", "sun")
    f_drop = W("05", "dropped")
    f_lost = W("05", "lost")
    n5 = N("05")
    sb.add_shot(
        "05", set_name="creek-sunset", cut=True,
        subject=south("hero", pad=0.28),
        shot="wide", azimuth=36, azimuth_to=26, elevation=9, elevation_to=8, fov=50, fov_to=48,
        figs={
            "hero": {"at": p_hero4, "facing": 12, "look": [77.0, 1.6, 4.0]},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": f_sun, "len": 26},
                     {"kind": "present", "f": f_drop, "len": 18, "target": [78.6, 1.8, 3.0]},
                     {"kind": "doubleTake", "f": max(0, f_lost - 6), "len": 16},
                     {"kind": "wriggle", "f": f_lost + 6, "len": 20},
                     {"kind": "expr", "f": 0, "expr": "happy"},
                     {"kind": "expr", "f": f_drop + 4, "expr": "worried"}],
        },
        raw={
            "cycle": [[0, 0.44], [n5 // 2, 0.50], [n5 - 1, 0.60]],
            "sunDisc": {"size": 1.0},
            "bursts": [burst(f_drop + 8, [76.0, 0.4, 4.0], ORANGE, 10, 1.4)],
        },
    )

    # ============================================================ lane-lit 06-08
    # ------------------------------------------------------------------ 06 his lantern was glowing gold
    f_looked = W("06", "looked")
    f_glowing = W("06", "glowing")
    f_gold = W("06", "gold")
    p_hero6 = [1.6, 0.0, 2.3]
    sb.add_shot(
        "06", set_name="lane-lit", cut=True,
        subject=south("hero", pad=0.30),
        shot="three_quarter", azimuth=-16, azimuth_to=-8, elevation=12, elevation_to=10, fov=48, fov_to=46,
        figs={
            "hero": {"at": p_hero6, "facing": -12, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "doubleTake", "f": f_looked, "len": 16},
                     {"kind": "lookUp", "f": max(0, f_looked + 8), "len": 24},
                     {"kind": "expr", "f": 0, "expr": "neutral"},
                     {"kind": "expr", "f": f_glowing, "expr": "shock"},
                     {"kind": "expr", "f": f_gold + 2, "expr": "happy"}],
        },
        raw={
            "bursts": [burst(f_glowing, LANE["hero_lantern"], GOLD, 14, 1.8),
                       burst(f_gold, LANE["hero_lantern"], GOLD, 10, 1.5)],
            "glints": [{"actor": "hero", "f": f_gold, "mode": "realise"}],
        },
    )

    # ------------------------------------------------------------------ 07 ran home expecting Mom to yell
    f_yell = W("07", "yell")
    p_hero7 = [0.2, 0.0, 4.0]
    p_mom7 = [2.05, 0.0, 4.15]
    sb.add_shot(
        "07", set_name="lane-lit", cut=True,
        subject=south("hero", "mom", pad=0.32),
        shot="two_shot", azimuth=14, azimuth_to=8, elevation=8, elevation_to=6, fov=48, fov_to=46,
        figs={
            "hero": {"walk": {"via": [[-1.8, 0.0, 5.2], p_hero7], "speed": 0.05},
                     "facing": F2(p_hero7, p_mom7), "look": "mom"},
            "mom": {"at": p_mom7, "facing": F2(p_mom7, p_hero7), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "wriggle", "f": max(0, f_yell - 4), "len": 20},
                     {"kind": "expr", "f": 0, "expr": "worried"}],
            "mom": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                    {"kind": "headShake", "f": f_yell, "len": 16},
                    {"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={
            "bursts": [burst(2, LANE["hero_lantern"], GOLD, 8, 1.4)],
        },
    )

    # ------------------------------------------------------------------ 08 "I wasn't a baby and I didn't need it"
    f_baby = W("08", "baby")
    f_need8 = W("08", "need")
    sb.add_shot(
        "08", set_name="lane-lit", cut=True,
        subject=south("hero", "mom", pad=0.30),
        shot="two_shot", azimuth=-16, azimuth_to=-8, elevation=7, elevation_to=5, fov=44, fov_to=42,
        figs={
            "hero": {"at": p_hero7, "facing": F2(p_hero7, p_mom7), "look": "mom"},
            "mom": {"at": p_mom7, "facing": F2(p_mom7, p_hero7), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "armsCrossed", "f": max(0, f_baby - 4), "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "angry"},
                     {"kind": "expr", "f": f_need8 + 8, "expr": "worried"}],
            "mom": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": f_baby, "expr": "sad"},
                    {"kind": "headDrop", "f": f_need8 + 2, "len": 16}],
        },
        raw={
            "bursts": [burst(0, LANE["hero_lantern"], GOLD, 6, 1.2)],
        },
    )

    # ============================================================ lane-dusk2 09-13
    # ------------------------------------------------------------------ 09 knocked it right off the wall
    f_knock = W("09", "knocked")
    p_hero9 = [1.15, 0.0, 2.05]
    tgt9 = [0.5, 2.15, 0.25]
    sb.add_shot(
        "09", set_name="lane-dusk2", cut=True,
        subject={"targets": ["hero"], "facing": 90.0, "pad": 0.28},
        shot="medium", azimuth=-26, azimuth_to=-18, elevation=9, elevation_to=7, fov=46, fov_to=44,
        figs={
            "hero": {"at": p_hero9, "facing": F2(p_hero9, [0.5, 0.0, 0.15]), "look": [0.5, 2.1, 0.25]},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "punch", "f": max(0, f_knock - 5), "len": 14, "target": tgt9},
                     {"kind": "expr", "f": 0, "expr": "angry"},
                     {"kind": "expr", "f": f_knock + 8, "expr": "worried"}],
        },
        raw={
            "items": [{"item": "lantern", "from": [0.5, 2.15, 0.4], "land": [2.0, 0.15, 3.9],
                       "f": f_knock, "toss": 16, "until": f_knock + 30}],
            "bursts": [burst(f_knock + 2, [0.5, 2.15, 0.35], GOLD, 14, 2.0),
                       burst(f_knock + 6, [0.5, 2.05, 0.4], ASH, 10, 1.8)],
            "blockProps": [empty_bracket([0.5, 2.3, 0.02])],
        },
    )

    # ------------------------------------------------------------------ 10 it cracked on the cold step
    f_crack = W("10", "cracked")
    p_hero10 = [0.6, 0.0, 2.5]
    p_mom10 = [2.35, 0.0, 2.3]
    sb.add_shot(
        "10", set_name="lane-dusk2", cut=True,
        subject=south("hero", "mom", pad=0.30),
        shot="three_quarter", azimuth=-14, azimuth_to=-6, elevation=13, elevation_to=11, fov=48, fov_to=46,
        figs={
            "hero": {"at": p_hero10, "facing": F2(p_hero10, [1.45, 0.0, 3.55]), "look": [1.45, 0.2, 3.55]},
            "mom": {"at": p_mom10, "facing": F2(p_mom10, [1.0, 0.0, 3.2]), "look": [1.3, 0.3, 3.4]},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": f_crack + 8, "len": 20},
                     {"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "expr", "f": f_crack + 4, "expr": "sad"}],
            "mom": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                    {"kind": "sigh", "f": max(0, f_crack - 2), "len": 22},
                    {"kind": "headDrop", "f": f_crack + 10, "len": 18},
                    {"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={
            "bursts": [burst(f_crack, [1.55, 0.25, 3.55], GOLD, 14, 1.9),
                       burst(f_crack + 3, [1.55, 0.3, 3.55], ASH, 12, 1.9)],
            "blockProps": broken_lantern() + [empty_bracket([0.5, 2.3, 0.02])],
        },
    )

    # ------------------------------------------------------------------ 11 came home early and waited
    f_waited = W("11", "waited")
    p_hero11 = [0.7, 0.0, 2.6]
    sb.add_shot(
        "11", set_name="lane-dusk2", cut=True,
        subject=south("hero", pad=0.30),
        shot="three_quarter", azimuth=16, azimuth_to=6, elevation=8, elevation_to=6, fov=44, fov_to=42,
        figs={
            "hero": {"at": p_hero11, "facing": -35, "look": [7.5, 1.2, 5.6]},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "armsCrossed", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": 8, "len": 26},
                     {"kind": "wriggle", "f": max(0, f_waited - 8), "len": 22},
                     {"kind": "headShake", "f": f_waited, "len": 16},
                     {"kind": "expr", "f": 0, "expr": "neutral"},
                     {"kind": "expr", "f": f_waited, "expr": "worried"}],
        },
        raw={"blockProps": [empty_bracket([0.5, 2.3, 0.02])]},
    )

    # ------------------------------------------------------------------ 12 every porch glowed gold, one by one
    f_every = W("12", "every")
    f_glow12 = W("12", "glowed")
    p_hero12 = [9.4, 0.0, 4.7]
    p_kg12 = [11.5, 0.0, 2.0]
    p_kb12 = [12.9, 0.0, 2.3]
    sb.add_shot(
        "12", set_name="lane-dusk2", cut=True,
        subject=south("hero", "kid-girl", "kid-boy", pad=0.35),
        shot="wide", azimuth=26, azimuth_to=18, elevation=12, elevation_to=10, fov=52, fov_to=50,
        figs={
            "hero": {"at": p_hero12, "facing": -100, "look": [11.5, 1.5, 2.0]},
            "kid-girl": {"at": p_kg12, "facing": -10, "look": "cam"},
            "kid-boy": {"at": p_kb12, "facing": 12, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "armsCrossed", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": f_glow12, "len": 24},
                     {"kind": "expr", "f": 0, "expr": "sad"}],
            "kid-girl": [{"kind": "bounce", "f": 8, "len": 26}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-boy": [{"kind": "wave", "f": 18, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "bursts": [
                burst(f_every + 4, LANE["e1_lantern"], GOLD, 12, 1.8),
                burst(f_glow12, LANE["e2_lantern"], GOLD, 10, 1.6),
                burst(f_glow12 + 10, [15.0, 2.4, 4.6], GOLD, 10, 1.6),
            ],
        },
    )

    # ------------------------------------------------------------------ 13 my porch stayed dark
    f_dark = W("13", "dark")
    p_hero13 = [1.2, 0.0, 2.1]
    sb.add_shot(
        "13", set_name="lane-dusk2", cut=True,
        subject=south("hero", pad=0.25),
        shot="three_quarter", azimuth=-16, azimuth_to=-8, elevation=13, elevation_to=11, fov=46, fov_to=44,
        figs={
            "hero": {"at": p_hero13, "facing": -10, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": 0, "len": 26},
                     {"kind": "headDrop", "f": f_dark, "len": 14},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": f_dark, "expr": "sad"}],
        },
        raw={
            "blockProps": [empty_bracket([0.5, 2.3, 0.02])],
            "glints": [{"actor": "hero", "f": f_dark, "mode": "hurt"}],
        },
    )

    # ============================================================ lane-dark 14-15
    # ------------------------------------------------------------------ 14 sat on the cold step
    f_sat = W("14", "sat")
    f_quiet = W("14", "quiet")
    p_hero14 = [0.7, 0.0, 3.4]
    sb.add_shot(
        "14", set_name="lane-dark", cut=True,
        subject=south("hero", pad=0.28),
        shot="wide", azimuth=-26, azimuth_to=-16, elevation=12, elevation_to=10, fov=50, fov_to=48,
        figs={
            "hero": {"at": p_hero14, "facing": 8, "look": [0.8, 0.4, 4.8]},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": max(0, f_sat + 6), "len": 30},
                     {"kind": "wriggle", "f": f_quiet - 10, "len": 26},
                     {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={},
    )

    # ------------------------------------------------------------------ 15 Mom had stopped waiting
    f_stopped = W("15", "stopped")
    sb.add_shot(
        "15", set_name="lane-dark", cut=True, subject="face:hero",
        shot="face_closeup", azimuth=14, azimuth_to=2, elevation=5, elevation_to=4, fov=42, fov_to=38,
        figs={
            "hero": {"at": p_hero14, "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": f_stopped + 4, "len": 22},
                     {"kind": "expr", "f": 0, "expr": "sad"},
                     {"kind": "wriggle", "f": f_stopped - 6, "len": 18}],
        },
        raw={
            "glints": [{"actor": "hero", "f": f_stopped, "mode": "hurt"}],
        },
    )

    # ============================================================ porch-night 16-21
    # ------------------------------------------------------------------ 16 heard a clatter behind the house
    f_heard = W("16", "heard")
    f_clatter = W("16", "clatter")
    p_hero16 = [70.4, 0.0, 2.7]
    sb.add_shot(
        "16", set_name="porch-night", cut=True,
        subject=south("hero", pad=0.28),
        shot="three_quarter", azimuth=15, azimuth_to=6, elevation=8, elevation_to=6, fov=44, fov_to=42,
        figs={
            "hero": {"at": p_hero16, "facing": 6, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "doubleTake", "f": f_heard, "len": 16},
                     {"kind": "expr", "f": 0, "expr": "sad"},
                     {"kind": "expr", "f": f_heard, "expr": "shock"},
                     {"kind": "expr", "f": f_clatter + 4, "expr": "worried"}],
        },
        raw={},
    )

    # ------------------------------------------------------------------ 17 Mom dragged out a ladder, holding a new lantern
    f_dragged = W("17", "dragged")
    f_ladder = W("17", "ladder")
    f_brand = W("17", "brand-new")
    p_mom17a = [67.5, 0.0, 2.6]
    p_mom17b = [69.1, 0.0, 2.5]
    p_hero17 = [70.5, 0.0, 2.9]
    ladder_path = [
        {"f": 0, "at": [66.9, 0.03, 2.75], "facing": 0.0, "rot": [0.0, 0.0, 14.0]},
        {"f": max(1, N("17") // 2), "at": [67.95, 0.03, 2.65], "facing": 0.0, "rot": [0.0, 0.0, 11.0]},
        {"f": N("17") - 1, "at": [68.5, 0.03, 2.6], "facing": 0.0, "rot": [0.0, 0.0, 8.0]},
    ]
    sb.add_shot(
        "17", set_name="porch-night", cut=True,
        subject=south("hero", "mom", pad=0.32),
        shot="two_shot", azimuth=12, azimuth_to=6, elevation=8, elevation_to=6, fov=50, fov_to=48,
        figs={
            "hero": {"at": p_hero17, "facing": F2(p_hero17, [69.1, 0.0, 2.5]), "look": "mom"},
            "mom": {"walk": {"via": [p_mom17a, p_mom17b], "speed": 0.05},
                    "facing": F2(p_mom17a, p_mom17b), "look": "hero"},
        },
        props=[{"id": "mom-lantern", "item": "fx:lantern", "heldBy": "mom"}],
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "doubleTake", "f": max(0, f_dragged - 2), "len": 14},
                     {"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "expr", "f": f_brand, "expr": "worried"}],
            "mom": [{"kind": "nod", "f": f_ladder, "n": 1},
                    {"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={
            "blockProps": [ladder(p_mom17b, path=ladder_path)],
            "bursts": [burst(f_brand, [68.9, 1.5, 2.5], GOLD, 8, 1.4),
                       burst(f_brand + 14, [68.5, 1.5, 2.5], GOLD, 8, 1.4)],
        },
    )

    # ------------------------------------------------------------------ 18 climbing up to hang it before morning
    f_climb18 = W("18", "climbing")
    f_hang18 = W("18", "hang")
    p_mom18 = [69.5, 1.0, 0.5]
    p_hero18 = [71.6, 0.0, 2.9]
    sb.add_shot(
        "18", set_name="porch-night", cut=True,
        subject=south("mom", "hero", pad=0.35),
        shot="three_quarter", azimuth=-16, azimuth_to=-8, elevation=9, elevation_to=7, fov=46, fov_to=44,
        figs={
            "mom": {"at": p_mom18, "facing": F2(p_mom18, [70.4, 0.0, 0.25]), "look": [70.4, 2.2, 0.1]},
            "hero": {"at": p_hero18, "facing": 75, "look": "mom"},
        },
        props=[{"id": "mom-lantern", "item": "fx:lantern", "heldBy": "mom"}],
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": 0, "len": 60},
                     {"kind": "expr", "f": 0, "expr": "worried"}],
            "mom": [{"kind": "climb", "f": f_climb18, "len": 18},
                    {"kind": "reach", "f": max(0, f_hang18 - 10), "len": 9999, "target": [70.4, 2.1, 0.25]},
                    {"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={
            "blockProps": crates() + [ladder([68.55, 0.03, 0.28], rot=[-8.0, 0.0, 0.0])],
            "bursts": [burst(f_hang18, [70.45, 2.28, 0.35], GOLD, 8, 1.4)],
        },
    )

    # ------------------------------------------------------------------ 19 "The old one broke... I'm fixing it before tomorrow."
    f_broke = W("19", "broke")
    f_fixing = W("19", "fixing")
    f_tomorrow = W("19", "tomorrow")
    p_hero19 = [71.6, 0.0, 2.2]
    sb.add_shot(
        "19", set_name="porch-night", cut=True,
        subject=south("mom", "hero", pad=0.34),
        shot="two_shot", azimuth=10, azimuth_to=4, elevation=6, elevation_to=5, fov=46, fov_to=44,
        figs={
            "mom": {"at": p_mom18, "facing": F2(p_mom18, p_hero19), "look": "hero"},
            "hero": {"at": p_hero19, "facing": 75, "look": "mom"},
        },
        props=[{"id": "mom-lantern", "item": "fx:lantern", "heldBy": "mom"}],
        acts={
            "mom": [{"kind": "talk", "f": 0, "len": 9999},
                    {"kind": "headShake", "f": f_broke, "len": 14},
                    {"kind": "nod", "f": f_fixing, "n": 2},
                    {"kind": "present", "f": f_fixing, "len": 30, "target": [70.1, 1.9, 0.5]},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": f_tomorrow - 8, "expr": "happy_tears"}],
            "hero": [{"kind": "lookUp", "f": 0, "len": 80},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": f_broke + 6, "expr": "sad"},
                     {"kind": "expr", "f": f_fixing + 4, "expr": "happy_tears"},
                     {"kind": "nod", "f": f_tomorrow, "n": 1}],
        },
        sub_shots=[
            {"shot": "two_shot", "move": "orbit",
             "subject": south("mom", "hero", pad=0.34),
             "start": 0, "end": f_fixing, "azimuth": 10, "azimuthTo": 4,
             "elevation": 6, "elevationTo": 5, "fov": 46, "fovTo": 44},
            {"shot": "medium", "move": "cut",
             "subject": south("mom", "hero", pad=0.34),
             "start": f_fixing, "end": "end", "azimuth": -16, "azimuthTo": -8,
             "elevation": 6, "elevationTo": 5, "fov": 44, "fovTo": 42},
        ],
        raw={
            "blockProps": crates() + [ladder([68.55, 0.03, 0.28], rot=[-8.0, 0.0, 0.0])],
            "bursts": [burst(f_fixing, [69.9, 2.0, 0.55], GOLD, 8, 1.4)],
        },
    )

    # ------------------------------------------------------------------ 20 climbed up beside her and took the lantern
    f_climbed20 = W("20", "climbed")
    f_took = W("20", "took")
    sb.add_shot(
        "20", set_name="porch-night", cut=True,
        subject=south("mom", "hero", pad=0.35),
        shot="medium", azimuth=8, azimuth_to=2, elevation=8, elevation_to=7, fov=44, fov_to=42,
        figs={
            "mom": {"at": p_mom18, "facing": F2(p_mom18, [71.5, 1.0, 0.5]), "look": "hero"},
            "hero": {"at": [71.5, 1.0, 0.5], "facing": F2([71.5, 1.0, 0.5], p_mom18), "look": "mom"},
        },
        actions=[{"do": "handoff", "from": "mom", "to": "hero", "item": "fx:lantern", "f": f_took}],
        acts={
            "hero": [{"kind": "climb", "f": max(0, f_climbed20 - 2), "len": 16},
                     {"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": f_took + 4, "expr": "happy"}],
            "mom": [{"kind": "nod", "f": f_took + 4, "n": 1},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": f_took, "expr": "happy_tears"}],
        },
        raw={
            "blockProps": crates() + [ladder([68.55, 0.03, 0.28], rot=[-8.0, 0.0, 0.0])],
            "bursts": [burst(f_took + 4, [70.5, 2.15, 0.7], GOLD, 12, 1.7)],
            "glints": [{"actor": "hero", "f": f_took + 4, "mode": "joy"}],
        },
    )

    # ------------------------------------------------------------------ 21 together we hung the new lantern above our door
    f_hung = W("21", "hung")
    f_door21 = W("21", "door")
    sb.add_shot(
        "21", set_name="porch-night", cut=True,
        subject=south("mom", "hero", pad=0.30),
        shot="two_shot", azimuth=3, azimuth_to=-3, elevation=6, elevation_to=5, fov=42, fov_to=40,
        figs={
            "mom": {"at": p_mom18, "facing": F2(p_mom18, [70.15, 2.08, 0.25]), "look": [70.5, 2.15, 0.2]},
            "hero": {"at": [71.5, 1.0, 0.5], "facing": F2([71.5, 1.0, 0.5], [70.5, 2.08, 0.25]),
                     "look": [70.5, 2.15, 0.2]},
        },
        props=[{"id": "new-lantern", "item": "fx:lantern", "heldBy": "hero"}],
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "reach", "f": max(0, f_hung - 12), "len": 9999, "target": [70.5, 2.08, 0.25]},
                     {"kind": "expr", "f": 0, "expr": "happy"},
                     {"kind": "expr", "f": f_hung + 6, "expr": "happy_tears"}],
            "mom": [{"kind": "reach", "f": max(0, f_hung - 12), "len": 9999, "target": [70.15, 2.08, 0.25]},
                    {"kind": "nod", "f": f_door21, "n": 2},
                    {"kind": "expr", "f": 0, "expr": "happy"},
                    {"kind": "expr", "f": f_hung + 6, "expr": "happy_tears"}],
        },
        raw={
            "blockProps": crates() + [ladder([68.55, 0.03, 0.28], rot=[-8.0, 0.0, 0.0])],
            "bursts": [burst(f_hung, [70.5, 2.35, 0.4], GOLD, 16, 2.0),
                       burst(f_hung + 16, [70.5, 2.35, 0.4], ORANGE, 12, 1.7)],
            "glints": [{"actor": "hero", "f": f_hung + 8, "mode": "joy"},
                       {"actor": "mom", "f": f_hung + 10, "mode": "joy"}],
        },
    )

    # ============================================================ porch-hung 22-24
    # ------------------------------------------------------------------ 22 "I don't care if you're late," she said.
    f_late22 = W("22", "late")
    p_mom22 = [69.75, 0.0, 3.05]
    p_hero22 = [70.95, 0.0, 3.05]
    sb.add_shot(
        "22", set_name="porch-hung", cut=True,
        subject=south("mom", "hero", pad=0.35),
        shot="medium", azimuth=10, azimuth_to=4, elevation=6, elevation_to=5, fov=46, fov_to=44,
        figs={
            "mom": {"at": p_mom22, "facing": F2(p_mom22, p_hero22), "look": "hero"},
            "hero": {"at": p_hero22, "facing": F2(p_hero22, p_mom22), "look": "mom"},
        },
        acts={
            "mom": [{"kind": "talk", "f": 0, "len": 9999},
                    {"kind": "reach", "f": 4, "len": 9999, "target": [70.75, 1.32, 3.05]},
                    {"kind": "nod", "f": f_late22, "n": 1},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": 14, "expr": "happy_tears"}],
            "hero": [{"kind": "headDrop", "f": 4, "len": 20},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": f_late22, "expr": "happy_tears"}],
        },
        raw={
            "blockProps": crates() + [ladder([68.55, 0.03, 0.28], rot=[-8.0, 0.0, 0.0])],
            "bursts": [burst(2, [70.5, 2.35, 0.15], GOLD, 8, 1.4)],
        },
    )

    # ------------------------------------------------------------------ 23 "I just don't want you walking home in the dark."
    f_walking = W("23", "walking")
    f_dark23 = W("23", "dark")
    sb.add_shot(
        "23", set_name="porch-hung", cut=True,
        subject=south("mom", "hero", pad=0.35),
        shot="two_shot", azimuth=-14, azimuth_to=-6, elevation=5, elevation_to=4, fov=43, fov_to=41,
        figs={
            "mom": {"at": p_mom22, "facing": F2(p_mom22, p_hero22), "look": "hero"},
            "hero": {"at": p_hero22, "facing": F2(p_hero22, p_mom22), "look": "mom"},
        },
        acts={
            "mom": [{"kind": "talk", "f": 0, "len": 9999},
                    {"kind": "reach", "f": 0, "len": 9999, "target": [70.75, 1.32, 3.05]},
                    {"kind": "headShake", "f": f_walking, "len": 12},
                    {"kind": "nod", "f": f_dark23, "n": 1},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": 18, "expr": "happy_tears"}],
            "hero": [{"kind": "lookUp", "f": 0, "len": 40},
                     {"kind": "nod", "f": f_dark23, "n": 1},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": 16, "expr": "happy_tears"}],
        },
        raw={
            "blockProps": crates() + [ladder([68.55, 0.03, 0.28], rot=[-8.0, 0.0, 0.0])],
            "bursts": [burst(2, [70.5, 2.35, 0.15], GOLD, 8, 1.4)],
        },
    )

    # ------------------------------------------------------------------ 24 I hugged her so hard
    f_hugged = W("24", "hugged")
    f_red = W("24", "red")
    p_mom24 = [70.18, 0.0, 3.02]
    p_hero24 = [70.68, 0.0, 3.06]
    sb.add_shot(
        "24", set_name="porch-hung", cut=True,
        subject=south("mom", "hero", pad=0.28),
        shot="medium", azimuth=18, azimuth_to=10, elevation=7, elevation_to=6, fov=42, fov_to=40,
        figs={
            "mom": {"at": p_mom24, "facing": F2(p_mom24, p_hero24), "look": "hero"},
            "hero": {"at": p_hero24, "facing": F2(p_hero24, p_mom24), "look": "mom"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": max(10, f_hugged + 10)},
                     {"kind": "lift", "f": max(0, f_hugged - 2), "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "happy_tears"},
                     {"kind": "expr", "f": f_red, "expr": "happy"}],
            "mom": [{"kind": "lift", "f": max(0, f_hugged - 2), "len": 9999},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": f_hugged, "expr": "happy_tears"}],
        },
        raw={
            "blockProps": crates() + [ladder([68.55, 0.03, 0.28], rot=[-8.0, 0.0, 0.0])],
            "bursts": [burst(f_hugged + 6, [70.45, 2.35, 0.15], GOLD, 12, 1.7)],
            "glints": [{"actor": "hero", "f": f_red, "mode": "joy"},
                       {"actor": "mom", "f": f_hugged, "mode": "joy"}],
        },
    )

    # ============================================================ lane-new 25-29
    # ------------------------------------------------------------------ 25 the next evening, Mom was late from the market
    f_mom25 = W("25", "Mom")
    p_hero25 = [1.5, 0.0, 3.9]
    p_mom25a = [5.2, 0.0, 6.1]
    p_mom25b = [3.4, 0.0, 5.8]
    sb.add_shot(
        "25", set_name="lane-new", cut=True,
        subject=south("hero", "mom", pad=0.35),
        shot="three_quarter", azimuth=14, azimuth_to=8, elevation=9, elevation_to=8, fov=48, fov_to=46,
        figs={
            "hero": {"at": p_hero25, "facing": F2(p_hero25, [3.9, 0.0, 5.8]), "look": "mom"},
            "mom": {"walk": {"via": [p_mom25a, p_mom25b], "speed": 0.05},
                    "facing": F2(p_mom25a, p_mom25b), "look": "hero"},
        },
        props=[{"id": "mom-bread", "item": "bread", "heldBy": "mom"}],
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": max(0, f_mom25 - 6), "len": 26},
                     {"kind": "wave", "f": f_mom25 + 8, "len": 24},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": f_mom25, "expr": "happy"}],
            "mom": [{"kind": "wave", "f": 16, "len": 26},
                    {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "bursts": [burst(4, LANE["hero_lantern"], GOLD, 8, 1.4)],
            "sunDisc": {"size": 1.0},
        },
    )

    # ------------------------------------------------------------------ 26 our new lantern lit up for her at sunset
    f_lit26 = W("26", "lit")
    f_sunset26 = W("26", "sunset")
    p_hero26 = [1.4, 0.0, 3.1]
    p_mom26a = [5.6, 0.0, 5.9]
    p_mom26b = [4.2, 0.0, 5.9]
    sb.add_shot(
        "26", set_name="lane-new", cut=True,
        subject=south("hero", pad=0.28),
        shot="three_quarter", azimuth=-16, azimuth_to=-8, elevation=12, elevation_to=10, fov=48, fov_to=46,
        figs={
            "hero": {"at": p_hero26, "facing": -8, "look": "cam"},
            "mom": {"walk": {"via": [p_mom26a, p_mom26b], "speed": 0.045},
                    "facing": F2(p_mom26a, p_mom26b), "look": "hero"},
        },
        props=[{"id": "mom-bread", "item": "bread", "heldBy": "mom"}],
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "doubleTake", "f": max(0, f_lit26 - 4), "len": 16},
                     {"kind": "lookUp", "f": f_lit26, "len": 30},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": f_lit26, "expr": "shock"},
                     {"kind": "expr", "f": f_sunset26, "expr": "happy_tears"}],
            "mom": [{"kind": "wave", "f": 10, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "bursts": [burst(f_lit26, LANE["hero_lantern"], GOLD, 14, 1.9),
                       burst(f_sunset26, LANE["hero_lantern"], ORANGE, 12, 1.7)],
            "glints": [{"actor": "hero", "f": f_lit26 + 8, "mode": "realise"}],
            "sunDisc": {"size": 1.0},
        },
    )

    # ------------------------------------------------------------------ 27 I finally understood
    f_under = W("27", "understood")
    f_means = W("27", "means")
    sb.add_shot(
        "27", set_name="lane-new", cut=True, subject="face:hero",
        shot="face_closeup", azimuth=12, azimuth_to=-2, elevation=5, elevation_to=4, fov=42, fov_to=38,
        figs={
            "hero": {"at": [1.0, 0.0, 3.0], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": f_under, "len": 24},
                     {"kind": "nod", "f": f_means, "n": 1},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": f_under, "expr": "happy_tears"}],
        },
        raw={
            "glints": [{"actor": "hero", "f": f_under + 6, "mode": "joy"}],
        },
    )

    # ------------------------------------------------------------------ 28 it's somebody saving your seat
    f_leash = W("28", "leash")
    f_saving = W("28", "saving")
    f_seat = W("28", "seat")
    p_hero28 = [0.6, 0.0, 3.3]
    p_saved_seat = [1.85, 0.0, 3.2]
    sb.add_shot(
        "28", set_name="lane-new", cut=True,
        subject=south("hero", [1.85, 0.5, 3.2], pad=0.30),
        shot="three_quarter", azimuth=24, azimuth_to=16, elevation=10, elevation_to=8, fov=46, fov_to=44,
        figs={
            "hero": {"at": p_hero28, "facing": F2(p_hero28, p_saved_seat), "look": p_saved_seat},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headShake", "f": f_leash, "len": 16},
                     {"kind": "present", "f": f_saving, "len": max(20, f_seat - f_saving + 14),
                      "target": [1.85, 0.62, 3.2]},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": f_saving - 4, "expr": "happy_tears"}],
        },
        sub_shots=[
            {"shot": "three_quarter", "move": "push",
             "subject": south("hero", [1.85, 0.5, 3.2], pad=0.30),
             "start": 0, "end": f_saving, "azimuth": 24, "azimuthTo": 16,
             "elevation": 10, "elevationTo": 8, "fov": 46, "fovTo": 44},
            {"shot": "medium", "move": "cut",
             "subject": south("hero", [1.85, 0.5, 3.2], pad=0.24),
             "start": f_saving, "end": "end", "azimuth": 8, "azimuthTo": -4,
             "elevation": 7, "elevationTo": 5, "fov": 42, "fovTo": 40},
        ],
        raw={
            "blockProps": [bench(p_saved_seat)],
            "bursts": [burst(f_saving, [0.5, 2.35, 0.15], GOLD, 10, 1.5)],
        },
    )

    # ------------------------------------------------------------------ 29 so now I sit out with it and wait
    f_wait29 = W("29", "wait")
    f_late29 = W("29", "late")
    n29 = N("29")
    p_hero29 = [1.1, 0.0, 3.5]
    p_mom29a = [4.4, 0.0, 5.4]
    p_mom29b = [3.0, 0.0, 5.2]
    sb.add_shot(
        "29", set_name="lane-new", cut=True,
        subject=south("hero", "mom", pad=0.35),
        shot="wide", azimuth=-8, azimuth_to=0, elevation=9, elevation_to=8, fov=48, fov_to=46,
        figs={
            "hero": {"at": p_hero29, "facing": F2(p_hero29, [3.7, 0.0, 5.3]), "look": "mom"},
            "mom": {"walk": {"via": [p_mom29a, p_mom29b], "speed": 0.05},
                    "facing": F2(p_mom29a, p_mom29b), "look": "hero"},
        },
        props=[{"id": "mom-bread", "item": "bread", "heldBy": "mom"}],
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "wave", "f": f_wait29, "len": 28},
                     {"kind": "expr", "f": 0, "expr": "happy_tears"}],
            "mom": [{"kind": "wave", "f": f_wait29 + 10, "len": 26},
                    {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "blockProps": [bench(p_saved_seat)],
            "bursts": [burst(f_late29, [0.5, 2.35, 0.15], GOLD, 12, 1.6)],
            "fadeBlack": [[0, 0.0], [max(0, n29 - 18), 0.0], [n29 - 1, 1.0]],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
