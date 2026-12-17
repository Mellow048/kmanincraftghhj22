#!/usr/bin/env python3
"""Pass-5 36-shot choreography for `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`.

Tight point/actor subjects, explicit sub-shot camera keys, hard cuts between differing
subjects, clean staged-texture box chests/bed/rock, bright readable lighting, and a
causal final act that earns the resolution.
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402

CAST = {
    "kid": {"mob": "creeper", "baby": True, "h": 0.9},
    "mum": {"mob": "creeper", "h": 1.9, "scale": 1.06},
    "elder": {"mob": "creeper", "h": 2.2, "scale": 1.18, "beard": True},
    "adult1": {"mob": "creeper", "h": 1.9},
    "adult2": {"mob": "creeper", "h": 1.9},
    "bigcrp": {"mob": "creeper", "h": 2.1, "scale": 1.12},
    "brother": {"mob": "creeper", "h": 2.0, "scale": 1.07},
    "youngelder": {"mob": "creeper", "h": 1.45, "scale": 1.02},
    "youngbrother": {"mob": "creeper", "h": 1.55, "scale": 1.08},
    "playerkid": {"mob": "player", "skin": "wide/itt_red", "h": 2.3, "scale": 1.3},
    "pastplayer": {"mob": "player", "skin": "wide/itt_red", "h": 1.9, "scale": 1.25},
    "cat": {"mob": "cat", "variant": "entity/cat/red", "h": 0.62},
    "flashcat": {"mob": "cat", "variant": "entity/cat/tabby", "h": 0.62},
}

C, H, M, F, MD = "cave", "house-int", "mouth", "cave-flashback", "mouth-day"
RAIN = {"storm": {"keys": [[0, 0.55], ["end", 0.42]]}}

CAVE_L = {"hemi": 1.38, "hemiSky": "#c2d0ff", "hemiGround": "#3b3646", "sunI": 0.75,
          "sun": "#e6edff", "sky": "#1b233b", "fog": "#263150", "fogNear": 16, "fogFar": 60, "blockLight": 14}
HOUSE_L = {"hemi": 1.5, "hemiSky": "#ffd8b0", "hemiGround": "#4a3528", "sunI": 0.45,
           "sun": "#ffd0a0", "sky": "#2a1b14", "fog": "#2c1d16", "fogNear": 16, "fogFar": 50, "blockLight": 15}
MOUTH_RAIN_L = {"hemi": 1.45, "hemiSky": "#b6c7ff", "hemiGround": "#2e3958", "sunI": 0.9,
                "sun": "#ffe0c0", "sky": "#1a2548", "fog": "#22305e", "fogNear": 18, "fogFar": 64, "blockLight": 14}
FLASH_L = {"hemi": 1.4, "sunI": 0.8, "sky": "#1d2540", "fog": "#27314f", "fogNear": 17, "fogFar": 62, "blockLight": 12}
MOUTH_DAY_L = {"hemi": 2.2, "hemiSky": "#fff2d0", "hemiGround": "#6b5a3c", "sunI": 2.1,
               "sun": "#fff0d0", "sky": "#4a86d8", "fog": "#cfe4ff", "fogNear": 22, "fogFar": 78, "blockLight": 15}


def K(f, at, facing=None, **kw):
    d = {"f": f, "at": [round(float(v), 3) for v in at]}
    if facing is not None:
        d["facing"] = facing
    d.update(kw)
    return d


def SUB(shot, subject, start, end, az, az2=None, el=9, el2=None, fov=56, fov2=None,
        min_d=4.0, hr=None, move=None, **kw):
    d = {"shot": shot, "subject": subject, "start": start, "end": end,
         "azimuth": az, "azimuthTo": az if az2 is None else az2,
         "elevation": el, "elevationTo": el if el2 is None else el2,
         "fov": fov, "fovTo": fov if fov2 is None else fov2,
         "min_d": min_d}
    if hr is not None:
        d["headroom"] = hr
    if move:
        d["move"] = move
    d.update(kw)
    return d


def P(at, h, facing=0.0):
    return {"at": [round(float(v), 3) for v in at], "h": float(h), "facing": float(facing)}


# ---- clean staged-texture BlockProp helpers -----------------------------------------------
def bx(size, off, tex, **kw):
    d = {"size": [round(float(v), 3) for v in size], "off": [round(float(v), 3) for v in off], "tex": tex}
    d.update(kw)
    return d


CH_BODY = bx([0.88, 0.62, 0.88], [0, 0, 0], "block/spruce_planks")
CH_LATCH = bx([0.16, 0.16, 0.08], [0, 0.48, 0.46], "item/iron_ingot")
CH_LID_CLOSED = bx([0.92, 0.20, 0.92], [0, 0.62, 0], "block/oak_planks")
CH_LID_OPEN = bx([0.92, 0.46, 0.10], [0, 0.62, -0.43], "block/oak_planks")

BED_BOXES = [
    bx([0.98, 0.30, 1.9], [0, 0, 0], "block/oak_planks"),
    bx([0.78, 0.16, 0.44], [0, 0.30, 0.66], "block/white_wool"),
    bx([0.92, 0.12, 1.16], [0, 0.30, -0.28], "block/white_wool", color="#b23b3b"),
]
ROCK_BOXES = [bx([0.95, 0.42, 0.85], [0, 0, 0], "block/smooth_stone")]


def at3(at):
    return [round(float(v), 3) for v in at]


def bp_static(at, boxes, facing=0.0, tags=None, shadow=True):
    spec = {"path": [{"f": 0, "at": at3(at), "facing": float(facing)}], "boxes": boxes, "shadow": bool(shadow)}
    if tags:
        spec["tags"] = list(tags)
    return spec


def chest_closed_static(at, facing=0.0, tags=("chest",)):
    return bp_static(at, [CH_BODY, CH_LID_CLOSED, CH_LATCH], facing, tags)


def chest_open_static(at, facing=0.0, tags=("chest",)):
    return bp_static(at, [CH_BODY, CH_LID_OPEN, CH_LATCH], facing, tags)


def chest_toggle(at, facing, f, closed_to_open=True, tags=("chest",)):
    at = at3(at)
    out = [bp_static(at, [CH_BODY, CH_LATCH], facing, tags)]
    for box in (CH_LID_CLOSED, CH_LID_OPEN):
        if box is CH_LID_CLOSED:
            h0, h1 = (False, True) if closed_to_open else (True, False)
        else:
            h0, h1 = (True, False) if closed_to_open else (False, True)
        out.append({"path": [{"f": 0, "at": at, "facing": float(facing), "hidden": h0},
                             {"f": f, "at": at, "facing": float(facing), "hidden": h1}],
                    "boxes": [box], "shadow": False, "tags": list(tags)})
    return out


def chest_closed_path(keys, tags=("chest",)):
    p = []
    for k in keys:
        d = {"f": k["f"], "at": at3(k["at"]), "facing": float(k.get("facing", 0))}
        for opt in ("ease", "hidden"):
            if opt in k:
                d[opt] = k[opt]
        p.append(d)
    return [{"path": p, "boxes": [CH_BODY, CH_LATCH], "shadow": True, "tags": list(tags)},
            {"path": [dict(x) for x in p], "boxes": [CH_LID_CLOSED], "shadow": False, "tags": list(tags)}]


def bed_spec(at=(-9.9, 0, -4.1), facing=0.0):
    return bp_static(at, BED_BOXES, facing, ["bedprop", "bed"])


def rock_spec(at=(1.55, 0, 2.4), facing=0.0):
    return bp_static(at, ROCK_BOXES, facing, ["stone"])


def build(proj_dir: Path) -> None:
    f = Film(proj_dir.name, CAST, default_set=C, sets=[C, H, M, F, MD])

    # ================= ACT I: CAVE TOWN + RESCUE =================
    # 01 HOOK — cave village, one meow changes everything
    p01a = P([0, 0, 2.1], 2.3, 0)
    p01b = P([0.35, 0, 2.35], 1.9, 0)
    f.shot("01", set_name=C, scene=True, subject=P([0.2, 0, 2.1], 2.3, 0), shot="wide", fit=False,
        card="HOOK: underground creeper cave village; kid freezes at one tiny meow",
        figs={
            "kid": {"at": [0.4, 0, 2.4], "facing": 0, "look": "cam"},
            "mum": {"at": [-1.2, 0, 1.9], "facing": 0, "look": "cam"},
            "elder": {"at": [1.5, 0, 1.8], "facing": 0, "look": "cam"},
            "adult1": {"at": [-0.2, 0, 1.2], "facing": 0, "look": "cam"},
            "adult2": {"at": [2.1, 0, 1.3], "facing": 0, "look": "cam"},
        },
        acts={
            "kid": [{"kind": "bounce", "f": 0, "n": 2, "every": 14, "hop": 0.12},
                    {"kind": "doubleTake", "f": "@meow", "len": 24},
                    {"kind": "badge", "f": "@meow", "badge": "!", "len": 30}],
            "mum": [{"kind": "nod", "f": 12, "len": 22}],
            "elder": [{"kind": "nod", "f": 18, "len": 22}],
            "adult1": [{"kind": "nod", "f": 22, "len": 20}],
            "adult2": [{"kind": "bounce", "f": 26, "n": 1, "every": 1, "hop": 0.12}],
        },
        raw={"light": CAVE_L, "tags": ["lead:kid"]},
        cam=dict(fov=62, fov_to=58, elevation=10, elevation_to=7,
                 azimuth=-14, azimuth_to=-4, min_d=5.2, headroom=0.26),
        sub_shots=[
            SUB("wide", p01a, 0, "@one", -14, -4, 10, 7, 62, 58, 5.2, 0.26),
            SUB("three_quarter", p01b, "@one", "end", 10, 2, 8, 6, 52, 46, 4.2, 0.26, move="cut"),
        ])

    # 02 Every day hauling gunpowder
    f.shot("02", set_name=C, scene=True, subject=P([0.2, 0, 2.2], 1.8, 0), shot="three_quarter", fit=False,
        card="Kid hauls heavy gunpowder across the creeper cave square",
        figs={
            "kid": {"at": [-2.6, 0, 2.5], "facing": -90, "look": [3.6, 0.5, 2.2],
                    "keys": [K(0, [-2.6, 0, 2.5], -90, look=[3.6, 0.5, 2.2]),
                             K("end", [1.2, 0, 2.5], -90, look=[3.6, 0.5, 2.2])]},
            "adult2": {"at": [1.9, 0, 1.4], "facing": 76, "look": "kid"},
        },
        acts={"adult2": [{"kind": "nod", "f": 10, "len": 20}]},
        raw={"light": CAVE_L, "tags": ["lead:kid"], "items": [
            {"item": "gunpowder", "size": 1.4, "spin": 0, "f": 0, "from": [-0.9, 0.03, 1.7], "land": [-0.9, 0.03, 1.7]},
            {"item": "gunpowder", "size": 1.2, "spin": 0, "f": 0, "from": [0.1, 0.03, 1.9], "land": [0.1, 0.03, 1.9]},
            {"item": "gunpowder", "size": 1.1, "spin": 0, "f": 0, "from": [0.8, 0.03, 1.5], "land": [0.8, 0.03, 1.5]},
        ]},
        cam=dict(fov=52, fov_to=48, elevation=10, elevation_to=7, azimuth=-24, azimuth_to=-10, min_d=3.6),
        sub_shots=[
            SUB("three_quarter", "kid", 0, "@gunpowder", -24, -10, 10, 7, 60, 54, 4.8),
            SUB("wide", P([0.0, 0, 2.2], 1.8, 0), "@gunpowder", "end", -10, 4, 12, 8, 72, 66, 6.4, move="cut"),
        ])

    # 03 A tiny meow echoes from the dark east tunnel
    f.shot("03", set_name=C, scene=True, subject="kid", shot="medium", fit=False,
        card="Kid freezes looking toward the dark east tunnel at a faint meow",
        figs={"kid": {"at": [9.2, 0, 2.3], "facing": -92.5, "look": [16, 0.8, 2.0]}},
        acts={"kid": [{"kind": "headShake", "f": "@meow", "len": 22},
                      {"kind": "badge", "f": "@meow", "badge": "?", "len": 30},
                      {"kind": "expr", "f": "@meow", "expr": "worried"},
                      {"kind": "twitch", "f": 0, "len": 40}]},
        raw={"light": CAVE_L},
        cam=dict(fov=60, fov_to=54, elevation=10, elevation_to=7, azimuth=-12, azimuth_to=0, min_d=5.0),
        sub_shots=[
            SUB("medium", P([10.0, 0, 2.2], 1.6, 0), 0, "@meow", -12, 0, 10, 7, 60, 54, 5.0),
            SUB("closeup", P([9.3, 0, 2.3], 1.3, 0), "@meow", "end", 14, 4, 8, 5, 46, 42, 2.7, move="cut"),
        ])

    # 04 Soaking orange kitten shivering in the rain on the mouth ledge
    f.shot("04", set_name=M, scene=True, subject="cat", shot="closeup", fit=False,
        card="Rainstorm cave mouth: soaking orange cat sits shivering on wet stone",
        figs={"cat": {"at": [0, 0, 2.4], "facing": 0, "look": "cam"}},
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@shivered", "len": 36}]},
        raw={**RAIN, "light": MOUTH_RAIN_L},
        cam=dict(fov=46, fov_to=42, elevation=9, elevation_to=6, azimuth=-14, azimuth_to=-2, min_d=2.7, headroom=0.30),
        sub_shots=[
            SUB("closeup", "cat", 0, "@shivered", -14, -2, 9, 6, 46, 42, 2.7, 0.30),
            SUB("three_quarter", "cat", "@shivered", "end", 22, 10, 8, 5, 48, 42, 2.6, 0.28, move="cut"),
        ])

    # 05 Creepers fear cats; kid's whole body shakes
    p05a = P([0.25, 0, 2.5], 1.5, 0)
    p05b = P([0.25, 0, 2.52], 1.15, 0)
    f.shot("05", set_name=M, scene=True, subject="two:kid,cat", shot="two_shot", fit=False,
        card="Two-shot: creeper kid trembles facing the small wet cat on the ledge",
        figs={
            "kid": {"at": [0.95, 0, 2.5], "facing": 90, "look": "cat"},
            "cat": {"at": [-0.45, 0, 2.5], "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 56},
                      {"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@shaking", "len": 30}]},
        raw={**RAIN, "light": MOUTH_RAIN_L, "tags": ["lead:cat"]},
        cam=dict(fov=50, fov_to=46, elevation=10, elevation_to=7, azimuth=18, azimuth_to=4, min_d=3.5, headroom=0.26),
        sub_shots=[
            SUB("two_shot", p05a, 0, "@shaking", 18, 4, 10, 7, 58, 52, 4.4, 0.26),
            SUB("closeup", p05b, "@shaking", "end", -16, -4, 8, 5, 58, 50, 3.8, 0.26, move="cut"),
        ])

    # 06 House bedroom: kid grabs big empty chest beside the bed
    chest06 = chest_closed_path([
        {"f": 0, "at": [-9.4, 0, -2.6], "facing": 0},
        {"f": "@grabbed", "at": [-9.4, 0, -2.6], "facing": 0},
        {"f": "@grabbed+8", "at": [-8.9, 0.72, -2.5], "facing": 0, "ease": "inOut"},
        {"f": "end", "at": [-8.9, 0.72, -2.5], "facing": 0},
    ])
    f.shot("06", set_name=H, scene=True, subject="kid", shot="medium", fit=False,
        card="Inside warm bedroom: kid reaches and grabs the big empty chest beside the bed",
        figs={"kid": {"at": [-7.1, 0, -2.3], "facing": 90, "look": [-9.4, 0.5, -2.6],
                      "keys": [K(0, [-7.1, 0, -2.3], 90, look=[-9.4, 0.5, -2.6]),
                               K("@grabbed-4", [-8.2, 0, -2.5], 90, look=[-9.4, 0.5, -2.6]),
                               K("@grabbed", [-8.4, 0, -2.5], 90, look=[-9.4, 0.5, -2.6]),
                               K("end", [-8.4, 0, -2.5], 90, look=[-9.4, 0.5, -2.6])]}},
        acts={"kid": [{"kind": "reach", "f": "@grabbed-8", "target": [-9.3, 0.55, -2.6], "len": 18},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"light": HOUSE_L, "blockProps": [*chest06, bed_spec()]}, compose={"open": True, "see": [{"id": "kid"}]},
        cam=dict(fov=62, fov_to=56, elevation=14, elevation_to=10, azimuth=-6, azimuth_to=2, min_d=5.2, headroom=0.24),
        sub_shots=[
            SUB("medium", P([-8.5, 0, -2.9], 1.8, 0), 0, "@grabbed-6", -6, 2, 14, 10, 62, 56, 5.2, 0.24),
            SUB("three_quarter", P([-8.9, 0, -2.75], 1.6, 0), "@grabbed-6", "end", 8, -2, 12, 8, 54, 48, 4.6, 0.24, move="cut"),
        ])

    # 07 Cave mouth rain: kid slides chest open, cat walks inside
    p07a = P([-0.8, 0, 2.65], 1.5, 0)
    p07b = P([-0.65, 0, 2.6], 1.2, 0)
    f.shot("07", set_name=M, scene=True, subject=p07b, shot="medium", fit=False,
        card="Rainy ledge: kid slides the chest open and the orange cat walks inside",
        figs={
            "kid": {"at": [0.55, 0, 2.8], "facing": 100, "look": [-0.6, 0.55, 2.6]},
            "cat": {"at": [-1.75, 0, 2.7], "facing": -90,
                    "keys": [K(0, [-1.75, 0, 2.7], -90, look=[-0.6, 0.6, 2.6]),
                             K("@walked", [-1.25, 0, 2.65], -90, look=[-0.6, 0.6, 2.6]),
                             K("@inside-4", [-0.88, 0.32, 2.6], -90, look=[-0.6, 0.8, 2.6]),
                             K("@inside", [-0.6, 0.86, 2.6], -90, look=[-0.6, 0.86, 2.6], hidden=True),
                             K("end", [-0.6, 0.86, 2.6], -90, hidden=True)]},
        },
        acts={"kid": [{"kind": "reach", "f": "@open-6", "target": [-0.6, 0.55, 2.6], "len": 18},
                      {"kind": "twitch", "f": 0, "len": 30},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={**RAIN, "light": MOUTH_RAIN_L, "tags": ["airborne:cat@0-end"],
             "blockProps": chest_toggle([-0.6, 0, 2.6], 0, "@open", True)},
        cam=dict(fov=60, fov_to=54, elevation=12, elevation_to=8, azimuth=-10, azimuth_to=0, min_d=5.4, headroom=0.24),
        sub_shots=[
            SUB("medium", p07a, 0, "@walked", -10, 0, 12, 8, 60, 54, 5.4, 0.24),
            SUB("closeup", p07b, "@walked", "end", 12, 2, 10, 6, 48, 42, 3.4, 0.22, move="cut"),
        ])

    # 08 Nudge lid shut and roll chest East toward town
    a08 = [-0.3, 0, 2.6]
    b08 = [3.2, 0, 2.6]
    body08 = {"path": [
        {"f": 0, "at": a08, "facing": 0},
        {"f": "@shut", "at": a08, "facing": 0},
        {"f": "end-12", "at": b08, "facing": 0, "ease": "inOut"},
        {"f": "end", "at": b08, "facing": 0}], "boxes": [CH_BODY, CH_LATCH], "shadow": True, "tags": ["chest"]}
    lid08_closed = {"path": [
        {"f": 0, "at": a08, "facing": 0, "hidden": True},
        {"f": "@shut", "at": a08, "facing": 0, "hidden": False},
        {"f": "end-12", "at": b08, "facing": 0, "hidden": False, "ease": "inOut"},
        {"f": "end", "at": b08, "facing": 0, "hidden": False}], "boxes": [CH_LID_CLOSED], "shadow": False, "tags": ["chest"]}
    lid08_open = {"path": [
        {"f": 0, "at": a08, "facing": 0, "hidden": False},
        {"f": "@shut", "at": a08, "facing": 0, "hidden": True},
        {"f": "end", "at": a08, "facing": 0, "hidden": True}], "boxes": [CH_LID_OPEN], "shadow": False, "tags": ["chest"]}
    p08a = P([-0.7, 0, 2.65], 1.6, 0)
    p08b = P([1.1, 0, 2.65], 1.65, 0)
    f.shot("08", set_name=M, scene=True, subject="kid", shot="medium", fit=False,
        card="Rainy ledge: kid nudges chest lid shut then rolls the chest back east toward town",
        figs={"kid": {"at": [-1.6, 0, 2.7], "facing": -94, "look": [-0.3, 0.6, 2.6],
                      "keys": [K(0, [-1.6, 0, 2.7], -94, look=[-0.3, 0.6, 2.6]),
                               K("@nudged", [-1.6, 0, 2.7], -94, look=[-0.3, 0.6, 2.6]),
                               K("@shut+6", [-1.25, 0, 2.7], -94, look=[-0.3, 0.6, 2.6]),
                               K("end-12", [2.6, 0, 2.7], -94, look=[3.2, 0.6, 2.6]),
                               K("end", [2.6, 0, 2.7], -94, look=[3.2, 0.6, 2.6])]}},
        acts={"kid": [{"kind": "reach", "f": "@nudged-6", "target": [-0.3, 0.6, 2.6], "len": 16},
                      {"kind": "tap", "f": "@nudged", "target": [-0.3, 0.62, 2.6], "len": 12}]},
        raw={**RAIN, "light": MOUTH_RAIN_L, "blockProps": [body08, lid08_closed, lid08_open]},
        cam=dict(fov=56, fov_to=50, elevation=13, elevation_to=9, azimuth=-12, azimuth_to=0, min_d=4.4, headroom=0.24),
        sub_shots=[
            SUB("medium", p08a, 0, "@shut", -12, 0, 13, 9, 56, 50, 4.4, 0.24),
            SUB("wide", p08b, "@shut", "end", 12, 4, 12, 8, 68, 60, 6.8, 0.24, move="cut"),
        ])

    # ================= ACT II: ELDER HISS CONFRONTATION =================
    # 09 Cave square: Elder Hiss turns around to face kid behind closed chest
    f.shot("09", set_name=C, scene=True, subject="group:kid,elder", shot="medium", fit=False,
        card="Cave square: bearded Elder Hiss turns sharply toward kid beside the closed chest",
        figs={
            "kid": {"at": [1.7, 0, 2.45], "facing": -91, "look": "elder"},
            "elder": {"at": [3.9, 0, 2.4], "facing": 155, "look": "kid",
                      "keys": [K(0, [3.9, 0, 2.4], 155, look="kid"),
                               K("@turned-12", [3.9, 0, 2.4], 155, look="kid"),
                               K("@turned", [3.9, 0, 2.4], 89, look="kid"),
                               K("end", [3.9, 0, 2.4], 89, look="kid")]},
        },
        acts={"elder": [{"kind": "doubleTake", "f": "@turned", "len": 24},
                        {"kind": "expr", "f": "@turned", "expr": "angry"}],
              "kid": [{"kind": "twitch", "f": 0, "len": 34},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"light": CAVE_L, "tags": ["lead:kid"], "blockProps": [chest_closed_static([2.75, 0, 2.4])]},
        cam=dict(fov=58, fov_to=54, elevation=9, elevation_to=7, azimuth=-14, azimuth_to=-4, min_d=5.4, headroom=0.26),
        sub_shots=[
            SUB("medium", P([2.8, 0, 2.35], 2.05, 0), 0, "@turned", -14, -4, 9, 7, 58, 54, 5.4, 0.26),
            SUB("three_quarter", P([2.8, 0, 2.35], 2.0, 0), "@turned", "end", 10, 2, 8, 6, 56, 50, 5.4, 0.26, move="cut"),
        ])

    # 10 Elder squints down at the chest: "What is inside that box?"
    f.shot("10", set_name=C, scene=True, subject="group:kid,elder", shot="two_shot", fit=False, speak="elder",
        card="Elder Hiss speaks suspiciously, squinting down at the closed chest",
        figs={
            "kid": {"at": [1.7, 0, 2.45], "facing": -91, "look": "elder"},
            "elder": {"at": [3.9, 0, 2.4], "facing": 89, "look": [2.75, 0.5, 2.4]},
        },
        acts={"elder": [{"kind": "talk", "f": 0, "len": "end"},
                        {"kind": "nod", "f": "@squinting", "len": 18},
                        {"kind": "expr", "f": 0, "expr": "angry"}],
              "kid": [{"kind": "twitch", "f": 0, "len": 30},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"light": CAVE_L, "tags": ["lead:kid"], "blockProps": [chest_closed_static([2.75, 0, 2.4])]},
        cam=dict(fov=56, fov_to=52, elevation=9, elevation_to=7, azimuth=12, azimuth_to=4, min_d=5.4, headroom=0.26),
        sub_shots=[
            SUB("medium", P([2.8, 0, 2.35], 1.95, 0), 0, "@squinting", 12, 4, 9, 7, 58, 54, 5.4, 0.26),
            SUB("two_shot", P([2.8, 0, 2.35], 1.8, 0), "@squinting", "end", -10, 2, 10, 7, 56, 50, 5.0, 0.26, move="cut"),
        ])

    # 11 Kid lies about gunpowder while a soft meow leaks out
    f.shot("11", set_name=C, scene=True, subject="group:kid,elder", shot="two_shot", fit=False, speak="kid",
        card="Kid bluffs about heavy gunpowder while a soft meow leaks from the chest",
        figs={
            "kid": {"at": [1.7, 0, 2.45], "facing": -91, "look": "elder"},
            "elder": {"at": [3.9, 0, 2.4], "facing": 89, "look": "kid"},
        },
        acts={"kid": [{"kind": "talk", "f": 0, "len": "@while"},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "badge", "f": "@soft", "badge": "?", "len": 28},
                      {"kind": "twitch", "f": 0, "len": 36}],
              "elder": [{"kind": "doubleTake", "f": "@soft", "len": 16},
                        {"kind": "expr", "f": "@soft", "expr": "shock"},
                        {"kind": "twitch", "f": "@meow", "len": 16}]},
        raw={"light": CAVE_L, "tags": ["lead:kid"],
             "bursts": [{"f": "@soft", "at": [2.75, 0.95, 2.4], "colors": ["#ffd860", "#ffffff"], "n": 10}],
             "blockProps": [chest_closed_static([2.75, 0, 2.4])]},
        cam=dict(fov=58, fov_to=54, elevation=10, elevation_to=7, azimuth=-10, azimuth_to=0, min_d=5.4, headroom=0.26),
        sub_shots=[
            SUB("medium", P([2.8, 0, 2.35], 2.05, 0), 0, "@soft", -10, 0, 10, 7, 58, 54, 5.4, 0.26),
            SUB("two_shot", P([2.75, 0, 2.35], 2.0, 0), "@soft", "end", 12, 2, 9, 6, 54, 48, 5.2, 0.26, move="cut"),
        ])

    # 12 "Gunpowder does not meow." / "That is just the mountain wind."
    f.shot("12", set_name=C, scene=True, subject="group:kid,elder", shot="two_shot", fit=False, speak=["elder", "kid"],
        card="Elder accuses and kid whispers back beside the chest",
        figs={
            "kid": {"at": [1.7, 0, 2.45], "facing": -91, "look": "elder"},
            "elder": {"at": [3.9, 0, 2.4], "facing": 89, "look": "kid"},
        },
        acts={"elder": [{"kind": "talk", "f": 0, "len": "@That"},
                        {"kind": "expr", "f": 0, "expr": "angry"}],
              "kid": [{"kind": "talk", "f": "@That", "len": "end"},
                      {"kind": "expr", "f": "@That", "expr": "worried"}]},
        raw={"light": CAVE_L, "tags": ["lead:kid"], "blockProps": [chest_closed_static([2.75, 0, 2.4])]},
        cam=dict(fov=52, fov_to=48, elevation=9, elevation_to=7, azimuth=12, azimuth_to=2, min_d=5.6, headroom=0.26),
        sub_shots=[
            SUB("three_quarter", P([2.8, 0, 2.35], 2.0, 0), 0, "@That", 12, 2, 9, 7, 52, 48, 5.6, 0.26),
            SUB("two_shot", P([2.8, 0, 2.35], 2.0, 0), "@That", "end", -12, 2, 9, 6, 54, 48, 5.6, 0.26, move="cut"),
        ])

    # 13 Elder glares then turns and walks away; kid sighs with relief
    f.shot("13", set_name=C, scene=True, subject=P([3.0, 0, 2.2], 2.0, 0), shot="medium", fit=False,
        card="Elder glares hard then turns away; kid sighs in relief beside the chest",
        figs={
            "elder": {"at": [3.9, 0, 2.4], "facing": 89, "look": "kid",
                      "keys": [K(0, [3.9, 0, 2.4], 89, look="kid"),
                               K("@turned-6", [3.9, 0, 2.4], 89, look="kid"),
                               K("@turned", [3.9, 0, 2.4], -127, look=[5.1, 0.8, 1.5]),
                               K("end", [5.1, 0, 1.5], -127, look=[5.1, 0.8, 1.5])]},
            "kid": {"at": [1.7, 0, 2.45], "facing": -91, "look": "elder"},
        },
        acts={"elder": [{"kind": "expr", "f": 0, "expr": "angry"},
                        {"kind": "headShake", "f": 0, "len": 14}],
              "kid": [{"kind": "sigh", "f": "@walked", "len": 24},
                      {"kind": "expr", "f": "@walked", "expr": "happy"}]},
        raw={"light": CAVE_L, "blockProps": [chest_closed_static([2.75, 0, 2.4])]},
        cam=dict(fov=58, fov_to=54, elevation=9, elevation_to=7, azimuth=-12, azimuth_to=-2, min_d=5.3, headroom=0.26),
        sub_shots=[
            SUB("medium", P([2.9, 0, 2.35], 2.05, 0), 0, "@turned", -12, -2, 9, 7, 58, 54, 5.3, 0.26),
            SUB("wide", P([3.9, 0, 1.8], 2.1, 0), "@turned", "end", 10, 2, 10, 7, 56, 50, 6.0, 0.26, move="cut"),
        ])

    # ================= ACT III: HOUSE BEDROOM / KITCHEN / NIGHT TRAP =================
    # 14 House bedroom: kid pushes chest quietly beside the bed
    chest14 = chest_closed_path([
        {"f": 0, "at": [-7.2, 0, -2.4], "facing": 0},
        {"f": "@pushed-8", "at": [-7.2, 0, -2.4], "facing": 0},
        {"f": "end", "at": [-8.75, 0, -3.55], "facing": 0, "ease": "inOut"},
    ])
    f.shot("14", set_name=H, scene=True, subject="kid", shot="medium", fit=False,
        card="Bedroom: kid pushes the chest quietly beside the bed",
        figs={"kid": {"at": [-6.2, 0, -2.0], "facing": 122, "look": [-7.6, 0.5, -3.0],
                      "keys": [K(0, [-6.2, 0, -2.0], 122, look=[-7.2, 0.5, -2.4]),
                               K("@pushed-8", [-7.2, 0, -2.9], 122, look=[-7.6, 0.5, -3.0]),
                               K("end", [-7.6, 0, -3.2], 122, look=[-8.75, 0.5, -3.55])]}},
        acts={"kid": [{"kind": "reach", "f": "@pushed-4", "target": [-8.0, 0.55, -3.0], "len": 18},
                      {"kind": "expr", "f": "@pushed", "expr": "happy"}]},
        raw={"light": HOUSE_L, "blockProps": [*chest14, bed_spec()]},
        cam=dict(fov=58, fov_to=54, elevation=14, elevation_to=10, azimuth=-38, azimuth_to=-28, min_d=5.6, headroom=0.24),
        sub_shots=[
            SUB("medium", P([-7.2, 0, -2.8], 1.9, 0), 0, "@pushed-8", -38, -28, 14, 10, 66, 60, 6.8, 0.24),
            SUB("three_quarter", P([-8.3, 0, -3.15], 1.8, 0), "@pushed-8", "end", -22, -10, 12, 9, 52, 46, 4.6, 0.24, move="cut"),
        ])

    # 15 Lid pops open and cat leaps out beside the pillow
    p15a = P([-8.45, 0, -3.1], 1.8, 0)
    p15b = P([-8.35, 0, -3.15], 1.6, 0)
    f.shot("15", set_name=H, scene=True, subject=p15a, shot="medium", fit=False,
        card="Chest lid pops open and orange cat leaps out right beside the pillow",
        figs={
            "cat": {"at": [-8.7, 0.62, -3.3], "facing": -55, "look": "kid",
                    "keys": [K(0, [-8.7, 0.62, -3.3], -55, look="kid", hidden=True),
                             K("@popped", [-8.7, 0.86, -3.3], -55, look="kid", hidden=False),
                             K("@leaped", [-9.15, 1.0, -3.35], -55, look="kid"),
                             K("end-18", [-9.35, 0, -3.25], 120, look="kid"),
                             K("end", [-9.35, 0, -3.25], 120, look="kid")]},
            "kid": {"at": [-7.6, 0, -2.8], "facing": 114, "look": "cat"},
        },
        acts={"cat": [{"kind": "bounce", "f": "@leaped", "n": 1, "every": 1, "hop": 0.22},
                      {"kind": "sit", "f": "end-14"}],
              "kid": [{"kind": "reach", "f": "@popped-2", "target": [-8.7, 0.62, -3.3], "len": 20},
                      {"kind": "twitch", "f": 0, "len": 28},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "expr", "f": "@leaped", "expr": "happy_tears"}]},
        raw={"light": HOUSE_L, "tags": ["airborne:cat@0-end"],
             "blockProps": [*chest_toggle([-8.7, 0, -3.3], 0, "@popped", True), bed_spec()]},
        cam=dict(fov=56, fov_to=50, elevation=16, elevation_to=12, azimuth=-26, azimuth_to=-14, min_d=4.6, headroom=0.24),
        sub_shots=[
            SUB("medium", p15a, 0, "@leaped", -26, -14, 16, 12, 56, 50, 4.6, 0.24),
            SUB("three_quarter", p15b, "@leaped", "end", -10, 0, 13, 9, 56, 50, 4.8, 0.24, move="cut"),
        ])

    # 16 Kitchen morning: Mum counts raw cod onto dinner plates
    f.shot("16", set_name=H, scene=True, subject=P([7.0, 0.9, -1.35], 1.5, 180), shot="medium", fit=False,
        card="Morning kitchen table: Mum counts raw cod onto two dinner plates",
        figs={
            "mum": {"at": [7.95, 0, 0.5], "facing": 164, "look": [7.05, 1.0, -1.5]},
            "kid": {"at": [6.15, 0, 0.5], "facing": -155.8, "look": [7.05, 1.0, -1.5]},
        },
        acts={"mum": [{"kind": "reach", "f": "@counted", "target": [7.5, 1.1, -1.5], "len": 22},
                      {"kind": "nod", "f": 4, "len": 20},
                      {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "nod", "f": 18, "len": 18},
                      {"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[
            {"id": "plate-l", "block": "heavy_weighted_pressure_plate[power=0]", "at": [6.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "plate-r", "block": "heavy_weighted_pressure_plate[power=0]", "at": [7.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
        ],
        raw={"light": HOUSE_L, "tags": ["lead:kid"], "items": [
            {"item": "cod", "f": 8, "from": [8.15, 1.35, 0.35], "land": [7.5, 1.08, -1.5], "toss": 14},
            {"item": "cod", "f": "@counted", "from": [7.6, 1.35, 0.3], "land": [6.5, 1.08, -1.5], "toss": 14, "size": 0.9, "spin": 0},
        ]},
        cam=dict(fov=58, fov_to=52, elevation=20, elevation_to=15, azimuth=-10, azimuth_to=4, min_d=3.8, headroom=0.26),
        sub_shots=[
            SUB("medium", P([7.05, 0.9, -1.15], 1.75, 180), 0, "@plates", -10, 4, 20, 15, 58, 52, 3.8, 0.26),
            SUB("closeup", P([6.85, 0.98, -1.35], 1.05, 180), "@plates", "end", 6, -2, 24, 18, 72, 66, 5.6, 0.32, move="cut"),
        ])

    # 17 Kitchen: one fish slips off table, another slides away behind them
    p17a = P([7.35, 0, -0.1], 1.8, 180)
    p17b = P([7.5, 0, 0.1], 1.75, 180)
    f.shot("17", set_name=H, scene=True, subject=p17a, shot="wide", fit=False,
        card="Kitchen table: cat hops on table; one cod slips, another slides away behind them",
        figs={
            "cat": {"at": [8.05, 1.0, -1.45], "facing": 90, "look": [7.5, 1.08, -1.5]},
            "mum": {"at": [7.6, 0, 0.6], "facing": 164, "look": [7.0, 1.08, -1.5]},
            "kid": {"at": [6.2, 0, 0.5], "facing": -151, "look": [7.0, 1.08, -1.5]},
        },
        acts={"cat": [{"kind": "sit", "f": 0},
                      {"kind": "bounce", "f": "@slipped", "n": 1, "every": 1, "hop": 0.16}],
              "mum": [{"kind": "doubleTake", "f": "@slipped", "len": 18},
                      {"kind": "twitch", "f": 0, "len": 40},
                      {"kind": "expr", "f": "@slipped", "expr": "worried"},
                      {"kind": "badge", "f": "@slipped", "badge": "!", "len": 24}],
              "kid": [{"kind": "expr", "f": "@slipped", "expr": "shock"},
                      {"kind": "twitch", "f": 0, "len": 30}]},
        props=[
            {"id": "plate-l", "block": "heavy_weighted_pressure_plate[power=0]", "at": [6.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "plate-r", "block": "heavy_weighted_pressure_plate[power=0]", "at": [7.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
        ],
        raw={"light": HOUSE_L, "items": [
            {"item": "cod", "f": 0, "from": [6.5, 1.08, -1.5], "land": [6.5, 1.08, -1.5], "size": 0.92, "spin": 0,
             "moves": [{"f": "@slipped", "to": [6.6, 0.04, -0.4], "kind": "slide", "len": 14}]},
            {"item": "cod", "f": 0, "from": [7.5, 1.08, -1.5], "land": [7.5, 1.08, -1.5], "size": 0.92, "spin": 0,
             "moves": [{"f": "@slid", "to": [8.4, 0.04, 0.7], "kind": "slide", "len": 14}]},
        ]}, compose={"open": True, "see": [{"id": "cat"}, {"id": "mum"}]},
        cam=dict(fov=58, fov_to=52, elevation=18, elevation_to=14, azimuth=-8, azimuth_to=2, min_d=4.4, headroom=0.26),
        sub_shots=[
            SUB("wide", p17a, 0, "@another", -8, 2, 18, 14, 68, 62, 5.6, 0.26),
            SUB("medium", p17b, "@another", "end", 6, -2, 16, 12, 66, 60, 5.2, 0.28, move="cut"),
        ])

    # 18 Night kitchen: Mum sets baited trap chest beside stove
    f.shot("18", set_name=H, scene=True, subject=P([8.35, 0, 0.9], 1.65, 0), shot="medium", fit=False,
        card="Lantern-lit night kitchen: Mum sets baited trap chest beside the stove",
        figs={
            "mum": {"at": [8.3, 0, 1.4], "facing": -85, "look": [9.35, 0.5, 1.5]},
            "kid": {"at": [7.15, 0, 1.1], "facing": -80, "look": [9.5, 0.6, 1.5]},
        },
        acts={"mum": [{"kind": "reach", "f": "@baited", "target": [9.3, 0.55, 1.5], "len": 22}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "twitch", "f": 0, "len": 26}]},
        props=[{"id": "baitcod", "item": "cod", "at": [9.35, 0.66, 1.5], "facing": 0, "scale": 0.85}],
        raw={"light": HOUSE_L, "tags": ["exit:kid@chest-end"], "dark": [{"min": [-13, -2, -6], "max": [13, 6, 6], "opacity": 0.30}],
             "blockProps": [chest_open_static([9.5, 0, 1.5], 0, tags=["chest", "trapchest"])]},
        compose={"open": True, "see": [{"id": "mum"}]},
        cam=dict(fov=58, fov_to=52, elevation=14, elevation_to=10, azimuth=-12, azimuth_to=4, min_d=4.6, headroom=0.24),
        sub_shots=[
            SUB("medium", P([8.35, 0, 0.9], 1.65, 0), 0, "@chest", -12, 4, 14, 10, 58, 52, 4.6, 0.24),
            SUB("medium", "mum", "@chest", "end", -34, -18, 10, 7, 50, 44, 2.8, 0.22, move="cut"),
        ])

    # 19 Crash wakes kid; cat bolts out the doorway
    f.shot("19", set_name=H, scene=True, subject=P([7.8, 0, 1.4], 1.9, 0), shot="wide", fit=False,
        card="Night crash: kid and Mum jump as the cat bolts out through the doorway",
        figs={
            "cat": {"at": [9.5, 0.55, 1.5], "facing": 56,
                    "keys": [K(0, [9.5, 0.55, 1.5], 56, hidden=True),
                             K("@crash", [9.5, 1.0, 1.5], 56, hidden=False),
                             K("@woke", [8.7, 0.3, 2.0], 58),
                             K(40, [6.6, 0, 2.7], 72),
                             K(50, [5.5, 0, 3.3], 61),
                             K("@cat", [3.8, 0, 4.4], 57),
                             K("@bolted", [2.2, 0, 5.2], 63),
                             K("@out", [0.5, 0, 6.0], 65),
                             K("@doorway", [0.0, 0, 7.8], 16),
                             K("end", [-0.3, 0, 9.3], 11)]},
            "kid": {"at": [7.15, 0, 1.1], "facing": -80, "look": [9.5, 0.6, 1.5]},
            "mum": {"at": [8.3, 0, 1.4], "facing": -90, "look": [9.5, 0.6, 1.5]},
        },
        acts={"cat": [{"kind": "bounce", "f": "@crash", "n": 1, "every": 1, "hop": 0.2}],
              "kid": [{"kind": "panicJump", "f": "@crash", "len": 18},
                      {"kind": "expr", "f": 0, "expr": "shock"},
                      {"kind": "twitch", "f": "@crash", "len": 24}],
              "mum": [{"kind": "panicJump", "f": "@crash", "len": 18},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "twitch", "f": "@crash", "len": 24}]},
        raw={"light": HOUSE_L, "tags": ["airborne:cat@0-end"],
             "dark": [{"min": [-13, -2, -6], "max": [13, 6, 6], "opacity": 0.34}],
             "shake": [{"f": "@crash", "amp": 0.16, "len": 20}],
             "blockProps": [*chest_toggle([9.5, 0, 1.5], 0, "@crash", True)]},
        cam=dict(fov=58, fov_to=54, elevation=12, elevation_to=9, azimuth=26, azimuth_to=18, min_d=4.6, headroom=0.26),
        sub_shots=[
            SUB("wide", P([7.8, 0, 1.4], 1.9, 0), 0, "@woke", 26, 18, 12, 9, 58, 54, 4.6, 0.26),
            SUB("low_angle", P([3.2, 0, 3.6], 2.4, 0), "@woke", "end", 168, 152, 14, 9, 66, 60, 7.0, 0.26, move="cut"),
        ])

    # ================= ACT IV: CHASE INTO TOWN, ELDER, MEMORY =================
    # 20 Kid chases cat through cave tunnels into the town square
    f.shot("20", set_name=C, scene=True, subject=P([2.0, 0, 1.8], 2.2, 0), shot="three_quarter", fit=False,
        card="Kid chases orange cat through cave tunnels straight into the town square",
        figs={
            "cat": {"at": [-15.2, 0, 2.5], "facing": -90,
                    "keys": [K(0, [-15.2, 0, 2.5], -90), K("@chased", [-13.5, 0, 2.5], -90),
                             K("@cave", [-10.0, 0, 2.4], -90), K("@tunnels", [-8.4, 0, 2.3], -90),
                             K("@straight", [-7.0, 0, 2.4], -90), K("@into", [-5.8, 0, 2.5], -90),
                             K("@square", [-4.2, 0, 2.5], -90), K("end", [-3.6, 0, 2.5], -90)]},
            "kid": {"at": [-16.8, 0, 2.5], "facing": -90, "look": [-4.5, 0.5, 2.5],
                    "keys": [K(0, [-16.8, 0, 2.5], -90), K("@chased", [-15.1, 0, 2.5], -90),
                             K("@cave", [-11.6, 0, 2.45], -90), K("@tunnels", [-9.6, 0, 2.4], -90),
                             K("@straight", [-8.5, 0, 2.45], -90), K("@into", [-7.2, 0, 2.5], -90),
                             K("@square", [-5.4, 0, 2.5], -90), K("end", [-4.9, 0, 2.5], -90)]},
            "adult1": {"at": [-2.4, 0, 1.0], "facing": 55, "look": [-4.2, 0.5, 2.5]},
            "adult2": {"at": [-0.8, 0, 1.6], "facing": 74, "look": [-4.2, 0.5, 2.5]},
            "bigcrp": {"at": [-1.7, 0, 0.5], "facing": 50, "look": [-4.2, 0.5, 2.5]},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 50},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "adult1": [{"kind": "panicJump", "f": "@square", "len": 14},
                         {"kind": "twitch", "f": 0, "len": 30},
                         {"kind": "expr", "f": 0, "expr": "shock"},
                         {"kind": "badge", "f": "@square", "badge": "!", "len": 24}],
              "adult2": [{"kind": "panicJump", "f": "@square", "len": 14},
                         {"kind": "twitch", "f": 0, "len": 30},
                         {"kind": "expr", "f": 0, "expr": "shock"}],
              "bigcrp": [{"kind": "panicJump", "f": "@square", "len": 14},
                         {"kind": "twitch", "f": 0, "len": 30},
                         {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"light": CAVE_L, "tags": ["lead:kid"]},
        cam=dict(fov=52, fov_to=48, elevation=12, elevation_to=8, azimuth=14, azimuth_to=-6, min_d=3.6),
        sub_shots=[
            SUB("three_quarter", "cat", 0, "@cave", 14, -6, 12, 8, 64, 58, 4.8),
            SUB("wide", "two:kid,cat", "@cave", "end", -20, 2, 14, 10, 64, 58, 5.4, 0.28, move="cut"),
        ])

    # 21 Neighbors spot the cat and scatter in panic
    a21_1 = [-9.5, 0, 0.5]
    a21_2 = [9.5, 0, 0.5]
    a21_b = [10.8, 0, 0.5]
    f.shot("21", set_name=C, scene=True, subject=P([1.0, 0, 1.5], 2.0, 0), shot="wide", fit=False,
        card="Neighbors spot the orange cat and dive in panic toward cliff windows",
        figs={
            "cat": {"at": [0.6, 0, 2.6], "facing": 90, "look": "kid"},
            "kid": {"at": [-0.9, 0, 2.6], "facing": -90, "look": "cat"},
            "adult1": {"at": [4.2, 0, 1.8], "facing": 77, "look": "cat",
                       "keys": [K(0, [4.2, 0, 1.8], 77, look="cat"), K("@dove", [4.2, 0, 1.8], 77, look="cat"),
                                K("end-8", a21_1, 95), K("end", a21_1, 95)]},
            "adult2": {"at": [-4.0, 0, 1.6], "facing": -78, "look": "cat",
                       "keys": [K(0, [-4.0, 0, 1.6], -78, look="cat"), K("@dove", [-4.0, 0, 1.6], -78, look="cat"),
                                K("end-8", a21_2, -95), K("end", a21_2, -95)]},
            "bigcrp": {"at": [2.4, 0, 1.0], "facing": 48, "look": "cat",
                       "keys": [K(0, [2.4, 0, 1.0], 48, look="cat"), K("@dove", [2.4, 0, 1.0], 48, look="cat"),
                                K("end-8", a21_b, -93), K("end", a21_b, -93)]},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 40},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0},
                      {"kind": "twitch", "f": "@cat", "len": 24}],
              "adult1": [{"kind": "panicJump", "f": "@cat", "len": 14},
                         {"kind": "expr", "f": 0, "expr": "shock"},
                         {"kind": "twitch", "f": 0, "len": 40},
                         {"kind": "poof", "f": "end-8", "drop": None}],
              "adult2": [{"kind": "panicJump", "f": "@cat", "len": 14},
                         {"kind": "expr", "f": 0, "expr": "shock"},
                         {"kind": "twitch", "f": 0, "len": 40},
                         {"kind": "poof", "f": "end-8", "drop": None}],
              "bigcrp": [{"kind": "panicJump", "f": "@cat", "len": 14},
                         {"kind": "expr", "f": 0, "expr": "worried"},
                         {"kind": "twitch", "f": 0, "len": 40},
                         {"kind": "poof", "f": "end-8", "drop": None}]},
        raw={"light": CAVE_L},
        cam=dict(fov=58, fov_to=54, elevation=12, elevation_to=9, azimuth=10, azimuth_to=-2, min_d=4.6, headroom=0.26),
        sub_shots=[
            SUB("wide", P([1.0, 0, 1.5], 2.0, 0), 0, "@cat", 10, -2, 12, 9, 58, 54, 4.6, 0.26),
            SUB("low_angle", P([0.0, 0, 0.8], 2.2, 0), "@cat", "end", -8, 6, 10, 7, 62, 56, 5.2, 0.28, move="cut"),
        ])

    # 22 Every creeper ducks low except Elder Hiss creeping forward with a stick
    f.shot("22", set_name=C, scene=True, subject=P([2.2, 0, 2.2], 2.0, 0), shot="wide", fit=False,
        card="Every creeper ducks low except Elder Hiss creeping forward holding a long stick",
        figs={
            "cat": {"at": [0.4, 0, 2.7], "facing": -92, "look": "elder"},
            "kid": {"at": [-0.8, 0, 2.85], "facing": -93, "look": "elder"},
            "elder": {"at": [5.2, 0, 2.5], "facing": 90, "look": "cat",
                      "keys": [K(0, [5.2, 0, 2.5], 90, look="cat"),
                               K("@creeping", [3.8, 0, 2.5], 90, look="cat"),
                               K("end", [3.1, 0, 2.5], 90, look="cat")]},
            "adult1": {"at": [1.6, 0, 0.2], "facing": 26, "look": "cat"},
            "adult2": {"at": [-2.2, 0, 0.6], "facing": -51, "look": "cat"},
            "bigcrp": {"at": [3.8, 0, 0.4], "facing": 56, "look": "cat"},
        },
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": 60, "len": 24}],
              "kid": [{"kind": "twitch", "f": 0, "len": 70},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "badge", "f": "@creeping", "badge": "!", "len": 28}],
              "elder": [{"kind": "reach", "f": "@holding", "target": [0.4, 0.5, 2.7], "len": 20},
                        {"kind": "expr", "f": 0, "expr": "angry"},
                        {"kind": "twitch", "f": 0, "len": 26}],
              "adult1": [{"kind": "panicJump", "f": 0, "len": 14},
                         {"kind": "twitch", "f": 0, "len": 30},
                         {"kind": "expr", "f": 0, "expr": "worried"}],
              "adult2": [{"kind": "panicJump", "f": 0, "len": 14},
                         {"kind": "twitch", "f": 0, "len": 30},
                         {"kind": "expr", "f": 0, "expr": "worried"}],
              "bigcrp": [{"kind": "panicJump", "f": 0, "len": 14},
                         {"kind": "twitch", "f": 0, "len": 30},
                         {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "pokestick", "item": "stick", "heldBy": "elder"}],
        raw={"light": CAVE_L},
        cam=dict(fov=58, fov_to=54, elevation=11, elevation_to=9, azimuth=16, azimuth_to=6, min_d=5.0, headroom=0.28),
        sub_shots=[
            SUB("wide", P([2.2, 0, 2.2], 2.0, 0), 0, "@except", 16, 6, 11, 9, 58, 54, 5.0, 0.28),
            SUB("medium", "elder", "@except", "end", 96, 88, 10, 7, 48, 44, 3.2, 0.28, move="cut"),
        ])

    # 23 Elder pokes stick, cat lets out one loud meow
    f.shot("23", set_name=C, scene=True, subject=P([1.8, 0, 2.6], 2.0, 0), shot="wide", fit=False,
        card="Elder leans in and pokes the stick; cat answers with one loud meow",
        figs={
            "cat": {"at": [0.4, 0, 2.7], "facing": -92, "look": "elder"},
            "kid": {"at": [-0.8, 0, 2.85], "facing": -93, "look": "elder"},
            "elder": {"at": [3.1, 0, 2.5], "facing": 90, "look": "cat",
                      "keys": [K(0, [3.1, 0, 2.5], 90, look="cat"),
                               K("@leaned", [2.5, 0, 2.5], 90, look="cat"),
                               K("@meow", [2.2, 0, 2.5], 90, look="cat"),
                               K("end", [2.2, 0, 2.5], 90, look="cat")]},
            "adult1": {"at": [1.6, 0, 0.2], "facing": 26, "look": "cat"},
            "adult2": {"at": [-2.2, 0, 0.6], "facing": -51, "look": "cat"},
            "bigcrp": {"at": [3.8, 0, 0.4], "facing": 56, "look": "cat"},
        },
        acts={"cat": [{"kind": "sit", "f": 0},
                      {"kind": "bounce", "f": "@meow", "n": 1, "every": 1, "hop": 0.30},
                      {"kind": "badge", "f": "@meow", "badge": "!", "len": 28}],
              "kid": [{"kind": "twitch", "f": 0, "len": 60},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "elder": [{"kind": "peckLunge", "f": "@poked", "len": 16},
                        {"kind": "doubleTake", "f": "@meow", "len": 16},
                        {"kind": "expr", "f": 0, "expr": "angry"},
                        {"kind": "expr", "f": "@meow", "expr": "shock"}],
              "adult1": [{"kind": "twitch", "f": 0, "len": 40},
                         {"kind": "expr", "f": 0, "expr": "shock"}],
              "adult2": [{"kind": "twitch", "f": 0, "len": 40},
                         {"kind": "expr", "f": 0, "expr": "worried"}],
              "bigcrp": [{"kind": "twitch", "f": 0, "len": 40},
                         {"kind": "expr", "f": 0, "expr": "worried"},
                         {"kind": "doubleTake", "f": "@meow", "len": 16}]},
        props=[{"id": "pokestick", "item": "stick", "heldBy": "elder"}],
        raw={"light": CAVE_L, "tags": ["lead:kid"]},
        cam=dict(fov=56, fov_to=52, elevation=11, elevation_to=9, azimuth=14, azimuth_to=4, min_d=4.4, headroom=0.28),
        sub_shots=[
            SUB("medium", P([1.8, 0, 2.6], 2.0, 0), 0, "@poked", 14, 4, 11, 9, 56, 52, 4.4, 0.28),
            SUB("three_quarter", P([1.1, 0, 2.6], 2.0, 0), "@poked", "@meow", -8, 6, 10, 8, 52, 48, 4.0, 0.26, move="cut"),
            SUB("medium", "cat", "@meow", "end", -15, -5, 12, 8, 70, 64, 5.2, 0.46, move="cut"),
        ])

    # 24 Elder drops the stick and bolts home
    f.shot("24", set_name=C, scene=True, subject=P([1.4, 0, 2.5], 2.0, 0), shot="medium", fit=False,
        card="Elder Hiss drops the stick on stone and bolts straight back home",
        figs={
            "cat": {"at": [0.4, 0, 2.7], "facing": -92, "look": "elder"},
            "kid": {"at": [-0.4, 0, 2.6], "facing": -91, "look": "elder"},
            "elder": {"at": [2.2, 0, 2.5], "facing": 90, "look": "cat",
                      "keys": [K(0, [2.2, 0, 2.5], 90, look="cat"),
                               K("@dropped", [2.2, 0, 2.5], 90, look="cat"),
                               K("@bolted", [8.0, 0, 1.2], -101, look=[10.2, 0.8, 0.7]),
                               K("end", [10.2, 0, 0.7], -101, look=[10.2, 0.8, 0.7])]},
        },
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@bolted", "len": 20}],
              "kid": [{"kind": "twitch", "f": 0, "len": 50},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "elder": [{"kind": "panicJump", "f": "@dropped", "len": 14},
                        {"kind": "expr", "f": 0, "expr": "shock"}]},
        raw={"light": CAVE_L, "tags": ["lead:cat"], "items": [
            {"item": "stick", "f": "@dropped-2", "from": [2.2, 1.05, 2.5], "land": [1.8, 0.06, 2.5]},
        ]},
        cam=dict(fov=56, fov_to=52, elevation=10, elevation_to=8, azimuth=14, azimuth_to=4, min_d=4.4),
        sub_shots=[
            SUB("medium", P([1.4, 0, 2.5], 2.0, 0), 0, "@dropped", 14, 4, 10, 8, 56, 52, 4.4),
            SUB("wide", P([5.0, 0, 2.1], 2.0, 0), "@dropped", "@bolted", -6, 6, 12, 9, 58, 52, 5.4, move="cut"),
            SUB("three_quarter", P([8.4, 0, 1.7], 2.0, 0), "@bolted", "end", 8, -4, 12, 9, 58, 52, 5.8, move="cut"),
        ])

    # 25 Kid trembles but steps closer and slides a fish forward
    f.shot("25", set_name=C, scene=True, subject="kid", shot="medium", fit=False,
        card="Kid trembling steps closer and slides a fresh cod forward on the flat rock",
        figs={
            "kid": {"at": [-0.2, 0, 2.6], "facing": -90, "look": "cat",
                    "keys": [K(0, [-0.2, 0, 2.6], -90, look="cat"),
                             K("@stepped", [0.5, 0, 2.6], -90, look="cat"),
                             K("@slid", [0.9, 0, 2.58], -90, look="cat"),
                             K("end", [0.95, 0, 2.55], -90, look="cat")]},
            "cat": {"at": [2.55, 0, 2.4], "facing": 90, "look": "kid"},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 60},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "reach", "f": "@slid-4", "target": [1.3, 0.6, 2.4], "len": 18}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": 0, "len": 24}]},
        raw={"light": CAVE_L, "blockProps": [rock_spec()], "items": [
            {"item": "cod", "size": 1.1, "spin": 0, "f": 0, "from": [1.05, 0.46, 2.4], "land": [1.05, 0.46, 2.4],
             "moves": [{"f": "@slid", "to": [1.8, 0.46, 2.4], "kind": "slide", "len": 14}]},
        ]},
        cam=dict(fov=52, fov_to=46, elevation=10, elevation_to=8, azimuth=-8, azimuth_to=0, min_d=4.6, headroom=0.24),
        sub_shots=[
            SUB("medium", P([0.5, 0, 2.55], 1.8, 0), 0, "@stepped", -8, 0, 10, 8, 52, 46, 4.6, 0.24),
            SUB("three_quarter", P([1.45, 0, 2.5], 1.7, 0), "@stepped", "end", 12, 2, 14, 10, 52, 46, 4.8, 0.24, move="cut"),
        ])

    # 26 Cat sniffs cod, eats it, curls warm beside kid's feet
    f.shot("26", set_name=C, scene=True, subject=P([1.6, 0, 2.6], 1.45, 0), shot="wide", fit=False,
        card="Cat sniffs the cod, eats it up, and curls warm beside kid's feet",
        figs={
            "cat": {"at": [2.55, 0, 2.4], "facing": 90, "look": "kid",
                    "keys": [K(0, [2.55, 0, 2.4], 90, look="kid"),
                             K("@sniffed", [2.25, 0, 2.4], 90, look="kid"),
                             K("@ate", [2.1, 0, 2.4], 90, look=[1.8, 0.5, 2.4]),
                             K("@curled", [1.3, 0, 2.95], 55, look="kid"),
                             K("end", [1.3, 0, 2.95], 55, look="kid")]},
            "kid": {"at": [0.95, 0, 2.55], "facing": -93, "look": "cat"},
        },
        acts={"cat": [{"kind": "sniff", "f": "@sniffed", "target": [1.8, 0.5, 2.4], "len": 14},
                      {"kind": "headDrop", "f": "@ate", "len": 14},
                      {"kind": "twitch", "f": "@ate", "len": 18},
                      {"kind": "sit", "f": "@curled"},
                      {"kind": "badge", "f": "@curled", "badge": "heart", "len": 40}],
              "kid": [{"kind": "expr", "f": "@curled", "expr": "happy_tears"},
                      {"kind": "nod", "f": "@curled", "len": 24}]},
        raw={"light": CAVE_L, "blockProps": [rock_spec()], "items": [
            {"item": "cod", "size": 1.0, "spin": 0, "f": 0, "from": [1.8, 0.46, 2.4], "land": [1.8, 0.46, 2.4],
             "until": "@ate+18"},
        ]},
        cam=dict(fov=54, fov_to=48, elevation=14, elevation_to=10, azimuth=14, azimuth_to=2, min_d=5.4, headroom=0.24),
        sub_shots=[
            SUB("wide", P([1.6, 0, 2.6], 1.45, 0), 0, "@curled", 14, 2, 14, 10, 54, 48, 5.4, 0.24),
            SUB("medium", P([1.15, 0, 2.7], 1.3, 0), "@curled", "end", -8, 4, 12, 8, 48, 42, 3.8, 0.22, move="cut"),
        ])

    # 27 Neighbors peek out while Elder rings alarm bell
    f.shot("27", set_name=C, scene=True, subject=P([3.0, 0, 0.8], 2.3, 0), shot="wide", fit=False,
        card="Neighbors slowly peek from cave homes as Elder rings the alarm bell",
        figs={
            "cat": {"at": [2.4, 0, 0.2], "facing": 90, "look": "elder"},
            "kid": {"at": [2.8, 0, 0.4], "facing": 90, "look": "elder"},
            "elder": {"at": [1.2, 0, 0.5], "facing": 172, "look": [0, 9, -8]},
            "adult1": {"at": [4.6, 0, 0.5], "facing": 155,
                       "keys": [K(0, [4.6, 0, 0.5], 155), K("@homes", [4.1, 0, 0.7], 158),
                                K("end", [4.1, 0, 0.7], 158, look=[0, 9, -8])]},
            "adult2": {"at": [17.0, 0, 0.2], "facing": 118,
                       "keys": [K(0, [17.0, 0, 0.2], 118), K("@homes", [16.0, 0, 0.7], 120),
                                K("end", [16.0, 0, 0.7], 120, look=[0, 9, -8])]},
            "bigcrp": {"at": [5.2, 0, 0.9], "facing": 152,
                       "keys": [K(0, [5.2, 0, 0.9], 152), K("@homes", [4.6, 0, 0.85], 154),
                                K("end", [4.6, 0, 0.85], 154, look=[0, 9, -8])]},
        },
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@peeked", "len": 24}],
              "kid": [{"kind": "twitch", "f": 0, "len": 30},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "elder": [{"kind": "reach", "f": "@bell-4", "target": [0.6, 1.8, -1.5], "len": 30},
                        {"kind": "expr", "f": 0, "expr": "worried"},
                        {"kind": "twitch", "f": "@peeked", "len": 24}],
              "adult1": [{"kind": "expr", "f": 0, "expr": "worried"},
                         {"kind": "twitch", "f": "@peeked", "len": 24}],
              "adult2": [{"kind": "expr", "f": 0, "expr": "worried"},
                         {"kind": "twitch", "f": "@peeked", "len": 24}],
              "bigcrp": [{"kind": "expr", "f": 0, "expr": "worried"},
                         {"kind": "twitch", "f": "@peeked", "len": 24}]},
        raw={"light": CAVE_L, "tags": ["lead:kid"], "bells": [{"at": [0, 9, -8], "rings": [12, 24, 36, 48, 60, 72, 84, 96]}]},
        cam=dict(fov=60, fov_to=54, elevation=12, elevation_to=9, azimuth=14, azimuth_to=4, min_d=6.2, headroom=0.26),
        sub_shots=[
            SUB("wide", P([3.0, 0, 0.8], 2.3, 0), 0, "@homes", 14, 4, 12, 9, 60, 54, 6.2, 0.26),
            SUB("three_quarter", P([2.6, 0, 0.7], 2.2, 0), "@homes", "end", 8, -4, 11, 8, 56, 52, 5.4, 0.24, move="cut"),
        ])

    # 28 Flashback: towering player once brought a cat down here
    f.shot("28", set_name=F, scene=True, subject=P([0.3, 0, 4.8], 2.5, 0), shot="three_quarter", fit=False,
        card="Flashback memory: a towering player once brought a cat down into the cave",
        figs={
            "pastplayer": {"at": [-1.0, 0, 5.1], "facing": -90, "look": [0.9, 1.0, 5.0]},
            "flashcat": {"at": [-0.3, 0, 4.5], "facing": -90, "look": "youngelder"},
            "youngelder": {"at": [0.9, 0, 5.0], "facing": 90, "look": "pastplayer"},
            "youngbrother": {"at": [1.6, 0, 4.5], "facing": 77, "look": "pastplayer"},
        },
        acts={"pastplayer": [{"kind": "reach", "f": "@brought", "target": [0.2, 0.5, 4.5], "len": 20},
                             {"kind": "nod", "f": 12, "len": 22}],
              "flashcat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@brought", "len": 16}],
              "youngelder": [{"kind": "twitch", "f": 0, "len": 40},
                             {"kind": "expr", "f": 0, "expr": "shock"},
                             {"kind": "backWalk", "f": 0, "len": 30}],
              "youngbrother": [{"kind": "twitch", "f": 4, "len": 36},
                               {"kind": "expr", "f": 0, "expr": "shock"},
                               {"kind": "backWalk", "f": 10, "len": 24}]},
        raw={"light": FLASH_L, "tags": ["lead:flashcat"]},
        cam=dict(fov=56, fov_to=52, elevation=2, elevation_to=-3, azimuth=-8, azimuth_to=2, min_d=5.2, headroom=0.26),
        sub_shots=[
            SUB("three_quarter", P([0.3, 0, 4.8], 2.5, 0), 0, "@brought", -8, 2, 2, -3, 56, 52, 5.2, 0.26),
            SUB("three_quarter", P([0.0, 0, 4.8], 2.2, 0), "@brought", "end", 6, -4, 4, 0, 50, 46, 4.6, 0.24, move="cut"),
        ])

    # 29 Elder lost his big brother inside the deep dark tunnel
    f.shot("29", set_name=F, scene=True, subject=P([0.2, 0, 2.0], 2.0, 0), shot="wide", fit=False,
        card="Memory: Elder Hiss lost his big brother inside the deep dark tunnel",
        figs={
            "elder": {"at": [-0.4, 0, 2.5], "facing": 180, "look": [0.2, 1.0, -5.0]},
            "brother": {"at": [0.7, 0, 2.2], "facing": 72, "look": "elder",
                        "keys": [K(0, [0.7, 0, 2.2], 72, look="elder"),
                                 K("@lost", [0.7, 0, 2.2], 72, look="elder"),
                                 K("@big", [0.6, 0, 1.8], 180, look=[0, 1, -6]),
                                 K("@that", [0.3, 0, 0.2], 180, look=[0, 1, -6]),
                                 K("@night", [0.15, 0, -1.2], 180, look=[0, 1, -6]),
                                 K("@inside", [0.05, 0, -2.6], 180, look=[0, 1, -6]),
                                 K("@deep", [0.0, 0, -4.6], 180, look=[0, 1, -6]),
                                 K("@dark", [0.0, 0, -5.8], 180, look=[0, 1, -6]),
                                 K("@tunnel", [0.0, 0, -6.6], 180, look=[0, 1, -6])]},
        },
        acts={"elder": [{"kind": "reach", "f": "@night", "target": [0.7, 1.0, 1.4], "len": 40},
                        {"kind": "expr", "f": "@lost", "expr": "sad"},
                        {"kind": "headDrop", "f": "@deep", "len": 30},
                        {"kind": "twitch", "f": 0, "len": 30},
                        {"kind": "sigh", "f": "@tunnel", "len": 24}],
              "brother": [{"kind": "panicJump", "f": "@big", "len": 12},
                          {"kind": "expr", "f": "@big", "expr": "shock"},
                          {"kind": "expr", "f": "@that", "expr": "sad"},
                          {"kind": "poof", "f": "@tunnel", "drop": None}]},
        raw={"light": FLASH_L},
        cam=dict(fov=56, fov_to=52, elevation=9, elevation_to=6, azimuth=8, azimuth_to=2, min_d=5.4, headroom=0.26),
        sub_shots=[
            SUB("wide", P([0.2, 0, 2.0], 2.0, 0), 0, "@inside", 8, 2, 9, 6, 56, 52, 5.4, 0.26),
            SUB("medium", P([0.0, 0, 1.8], 2.0, 0), "@inside", "end", -4, 2, 8, 5, 50, 46, 4.4, 0.24, move="cut"),
        ])

    # ================= ACT V: GIANT PLAYER, TRUST, EARNED ENDING =================
    # 30 Heavy footsteps echo above the mountain gate
    p30a = P([-0.35, 0, 3.15], 1.1, 180)
    f.shot("30", set_name=M, scene=True, subject="kid", shot="wide", fit=False,
        card="Heavy footsteps shake the rainy cave mouth; kid and cat look up at the gate",
        figs={
            "kid": {"at": [-0.1, 0, 3.3], "facing": 180, "look": [0, 6.2, -2.5]},
            "cat": {"at": [-0.75, 0, 3.05], "facing": 180, "look": [0, 6.2, -2.5]},
            "playerkid": {"at": [0, 6, -2.5], "facing": 0, "look": [-0.1, 0.8, 3.3]},
        },
        acts={"kid": [{"kind": "twitch", "f": "@footsteps", "len": 24},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "doubleTake", "f": "@footsteps", "len": 20},
                      {"kind": "lookUp", "f": "@footsteps", "len": 24}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@footsteps", "len": 20}],
              "playerkid": [{"kind": "stomp", "f": "@entrance", "len": 18},
                            {"kind": "expr", "f": 0, "expr": "neutral"}]},
        raw={**RAIN, "light": MOUTH_RAIN_L, "tags": ["lead:kid", "exit:kid@entrance-end"],
             "shake": [{"f": "@footsteps", "amp": 0.10, "len": 22}]},
        cam=dict(fov=50, fov_to=46, elevation=8, elevation_to=5, azimuth=-10, azimuth_to=2, min_d=3.8, headroom=0.26),
        sub_shots=[
            SUB("wide", p30a, 0, "@entrance", -10, 2, 8, 5, 50, 46, 3.8, 0.26),
            SUB("wide", P([0, 6, -2.5], 2.3, 0), "@entrance", "end", -14, -2, -4, -8, 62, 56, 7.2, 0.26, move="cut"),
        ])

    # 31 Giant player stands above the arch staring down at town
    p31a = "playerkid"
    f.shot("31", set_name=M, scene=True, subject="playerkid", shot="low_angle", fit=False,
        card="Giant player looms above the cave arch staring down at the crowd",
        figs={
            "playerkid": {"at": [0, 6, -2.5], "facing": 0, "look": [0, 0.8, 3.0]},
            "kid": {"at": [0, 0, 3.0], "facing": 180, "look": "playerkid"},
            "cat": {"at": [-0.1, 0, 3.8], "facing": 180, "look": "playerkid"},
            "mum": {"at": [0.2, 0, 4.6], "facing": 182, "look": "playerkid"},
            "adult1": {"at": [0, 0, 5.4], "facing": 180, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "stomp", "f": 8, "len": 16},
                            {"kind": "expr", "f": 0, "expr": "neutral"}],
              "kid": [{"kind": "twitch", "f": 0, "len": 60},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": 0, "len": 26}],
              "mum": [{"kind": "twitch", "f": 0, "len": 24},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "adult1": [{"kind": "twitch", "f": 0, "len": 24},
                         {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={**RAIN, "light": MOUTH_RAIN_L, "tags": ["lead:kid", "exit:playerkid@staring-end"]}, compose={"open": True, "see": []},
        cam=dict(fov=52, fov_to=46, elevation=-8, elevation_to=-12, azimuth=-14, azimuth_to=-4, min_d=4.6, headroom=0.26),
        sub_shots=[
            SUB("wide", P([0, 6, -2.5], 2.3, 0), 0, "@staring", -14, -4, -8, -12, 56, 50, 7.0, 0.26),
            SUB("wide", P([0, 0, 4.2], 2.0, 180), "@staring", "end", 8, -4, 8, 5, 56, 50, 4.6, 0.26, move="cut"),
        ])

    # 32 Cat runs toward giant player while creepers freeze
    f.shot("32", set_name=M, scene=True, subject="cat", shot="medium", fit=False,
        card="Little cat runs straight toward the giant player while creepers freeze",
        figs={
            "cat": {"at": [0.4, 0, 2.8], "facing": 180, "look": [0, 0.5, -2.5],
                    "keys": [K(0, [0.4, 0, 2.8], 180, look=[0, 0.5, -2.5]),
                             K("@ran", [0.1, 0, 1.8], 180, look=[0, 0.5, -2.5]),
                             K("@straight", [0.0, 0, 0.6], 180, look=[0, 0.5, -2.5]),
                             K("@toward", [0.0, 0, -0.6], 180, look=[0, 0.5, -2.5]),
                             K("@him", [0.0, 0, -1.4], 180, look=[0, 0.5, -2.5]),
                             K("@while", [0.0, 0, -1.8], 180, look=[0, 0.5, -2.5]),
                             K("end", [0.0, 0, -2.0], 180, look=[0, 0.5, -2.5])]},
            "kid": {"at": [-0.9, 0, 3.2], "facing": -162, "look": [0, 0.5, 0.5]},
            "mum": {"at": [-1.8, 0, 3.9], "facing": -152, "look": [0, 0.5, 0.5]},
            "adult1": {"at": [0.6, 0, 4.2], "facing": 171, "look": [0, 0.5, 0.5]},
            "bigcrp": {"at": [-0.4, 0, 4.8], "facing": -175, "look": [0, 0.5, 0.5]},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "shock"},
                      {"kind": "twitch", "f": 0, "len": 30}],
              "mum": [{"kind": "headShake", "f": 0, "len": 20},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "adult1": [{"kind": "twitch", "f": 0, "len": 24},
                         {"kind": "expr", "f": 0, "expr": "worried"}],
              "bigcrp": [{"kind": "headDrop", "f": 0, "len": 22},
                         {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={**RAIN, "light": MOUTH_RAIN_L}, compose={"open": True, "see": [{"id": "cat"}]},
        cam=dict(fov=54, fov_to=50, elevation=8, elevation_to=5, azimuth=-8, azimuth_to=2, min_d=4.6, headroom=0.26),
        sub_shots=[
            SUB("medium", P([0, 0, 1.2], 1.8, 180), 0, "@toward", -8, 2, 8, 5, 54, 50, 4.6, 0.26),
            SUB("medium", "cat", "@toward", "end", -14, 4, 12, 8, 60, 54, 4.2, 0.32, move="cut"),
        ])

    # 33 Kid steps out from crowd and lets cat go
    f.shot("33", set_name=M, scene=True, subject="kid", shot="wide", fit=False,
        card="Trembling kid steps out from the crowd and lets the cat go ahead",
        figs={
            "kid": {"at": [0, 0, 4.4], "facing": 180, "look": "cat",
                    "keys": [K(0, [0, 0, 4.4], 180, look="cat"),
                             K("@shaking", [0, 0, 4.4], 180, look="cat"),
                             K("@stepped", [0, 0, 4.2], 180, look="cat"),
                             K("@from", [0, 0, 2.8], 180, look="cat"),
                             K("@crowd", [0, 0, 2.3], 180, look="cat"),
                             K("@let", [0, 0, 2.2], 180, look="cat"),
                             K("end", [0, 0, 2.2], 180, look="cat")]},
            "cat": {"at": [0, 0, 0.2], "facing": -90, "look": [0, 0.4, 3.5],
                    "keys": [K(0, [0, 0, 0.2], -90, look=[0, 0.4, 3.5]),
                             K("@let", [0, 0, 0.2], 180, look=[0, 1.0, -2.5]),
                             K("end", [0, 0, -0.9], 180, look=[0, 1.0, -2.5])]},
            "mum": {"at": [-1.2, 0, 4.8], "facing": -165, "look": [0, 0.5, 0.2]},
            "adult1": {"at": [0.9, 0, 4.9], "facing": 169, "look": [0, 0.5, 0.2]},
            "adult2": {"at": [-2.2, 0, 5.3], "facing": -157, "look": [0, 0.5, 0.2]},
            "bigcrp": {"at": [1.9, 0, 5.4], "facing": 160, "look": [0, 0.5, 0.2]},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 80},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "reach", "f": "@let-4", "target": [0, 0.4, -0.4], "len": 18}],
              "cat": [{"kind": "twitch", "f": 0, "len": 30},
                      {"kind": "headShake", "f": "@stepped", "len": 18}],
              "mum": [{"kind": "twitch", "f": 0, "len": 30},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "adult1": [{"kind": "headShake", "f": 0, "len": 20},
                         {"kind": "expr", "f": 0, "expr": "worried"}],
              "adult2": [{"kind": "twitch", "f": 0, "len": 24},
                         {"kind": "expr", "f": 0, "expr": "worried"}],
              "bigcrp": [{"kind": "headDrop", "f": 0, "len": 22},
                         {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={**RAIN, "light": MOUTH_RAIN_L},
        cam=dict(fov=54, fov_to=50, elevation=8, elevation_to=6, azimuth=-8, azimuth_to=2, min_d=5.0, headroom=0.26),
        sub_shots=[
            SUB("wide", P([0.1, 0, 3.4], 1.8, 180), 0, "@crowd", -8, 2, 8, 6, 54, 50, 5.0, 0.26),
            SUB("medium", "kid", "@crowd", "end", -12, 6, 10, 6, 58, 52, 5.6, 0.32, move="cut"),
        ])

    # 34 Giant player kneels and holds the cat softly
    f.shot("34", set_name=M, scene=True, subject="playerkid", shot="two_shot", fit=False,
        card="Giant player kneels down and gently holds the small cat in his hands",
        figs={
            "playerkid": {"at": [0, 0, 1.0], "facing": 0, "look": [0, 0.2, 1.9]},
            "cat": {"at": [0, 0, 1.9], "facing": 180, "look": [0, 1.0, 1.0],
                    "keys": [K(0, [0, 0, 1.9], 180, look=[0, 1.0, 1.0]),
                             K("@held-8", [0, 0, 1.9], 180, look=[0, 1.0, 1.0]),
                             K("@held", [0, 0.95, 1.38], 180, look=[0, 1.2, 1.0]),
                             K("end", [0, 0.95, 1.38], 180, look=[0, 1.2, 1.0])]},
            "kid": {"at": [-1.0, 0, 2.6], "facing": -148, "look": [0, 1.0, 1.0]},
        },
        acts={"playerkid": [{"kind": "kneel", "f": "@knelt", "len": "end"},
                            {"kind": "reach", "f": "@held-10", "target": [0, 0.8, 1.5], "len": 28},
                            {"kind": "expr", "f": "@held", "expr": "happy"}],
              "cat": [{"kind": "twitch", "f": 0, "len": 30}],
              "kid": [{"kind": "twitch", "f": 0, "len": 50},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "expr", "f": "@held", "expr": "happy_tears"},
                      {"kind": "nod", "f": "@held", "len": 24}]},
        raw={**RAIN, "light": MOUTH_RAIN_L, "tags": ["airborne:cat@0-end"]},
        cam=dict(fov=54, fov_to=50, elevation=7, elevation_to=5, azimuth=12, azimuth_to=4, min_d=5.2, headroom=0.26),
        sub_shots=[
            SUB("two_shot", P([0, 0, 1.9], 1.9, 0), 0, "@knelt", 12, 4, 7, 5, 54, 50, 5.2, 0.26),
            SUB("two_shot", P([0, 0, 1.75], 1.5, 0), "@knelt", "end", 8, -2, 6, 3, 48, 42, 4.2, 0.22, move="cut"),
        ])

    # 35 Warm sunlit ending: wave, led into trees, cats and players never monsters
    p35a = P([1.2, 0, 2.5], 1.7, 0)
    p35b = P([-0.7, 0, 2.5], 1.9, 0)
    p35c = P([2.95, 0, 2.25], 1.9, 0)
    f.shot("35", set_name=MD, scene=True, subject="playerkid", shot="medium", fit=False,
        card="Sunlit ending: giant player waves and leads cat into trees; kid waves back",
        figs={
            "playerkid": {"at": [0.6, 0, 2.6], "facing": 82, "look": "kid",
                          "keys": [K(0, [0.6, 0, 2.6], 82, look="kid"),
                                   K("@wave", [0.6, 0, 2.6], 82, look="kid"),
                                   K("@led", [1.0, 0, 2.55], -90, look=[6.0, 0.8, 2.2]),
                                   K("end", [5.0, 0, 2.2], -90, look=[6.0, 0.8, 2.2])]},
            "cat": {"at": [0, 0, 2.4], "facing": -90, "look": [0.6, 0.5, 2.6],
                    "keys": [K(0, [0, 0, 2.4], -90, look=[0.6, 0.5, 2.6]),
                             K("@led", [0.8, 0, 2.35], -90),
                             K("end", [4.2, 0, 2.0], -90)]},
            "kid": {"at": [-1.3, 0, 2.8], "facing": -100.6, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "wave", "f": "@wave", "side": "l", "len": 22},
                            {"kind": "present", "f": "@wave", "len": 18},
                            {"kind": "expr", "f": "@wave", "expr": "happy"}],
              "cat": [{"kind": "bounce", "f": "@wave", "n": 2, "every": 10, "hop": 0.25}],
              "kid": [{"kind": "wave", "f": "@wave", "side": "l", "len": 22},
                      {"kind": "twitch", "f": 0, "len": 22},
                      {"kind": "expr", "f": "@wave", "expr": "happy"}]},
        raw={"light": MOUTH_DAY_L, "tags": ["lead:kid"], "sunDisc": {"size": 1}}, compose={"open": True, "see": []},
        cam=dict(fov=54, fov_to=48, elevation=10, elevation_to=7, azimuth=-8, azimuth_to=0, min_d=4.8, headroom=0.26),
        sub_shots=[
            SUB("medium", P([-0.2, 0, 2.6], 1.9, 0), 0, "@wave", -8, 0, 10, 7, 76, 70, 7.0, 0.26),
            SUB("wide", p35b, "@wave", "@led", -6, 0, 12, 10, 58, 54, 6.2, 0.28, move="cut"),
            SUB("three_quarter", p35c, "@led", "end", 8, -2, 10, 6, 62, 56, 6.8, 0.26, move="cut"),
        ])

    # 36 Every morning kid leaves fresh fish beside the open mountain gate
    f.shot("36", set_name=MD, scene=True, subject="kid", shot="medium", fit=False,
        card="Every morning kid leaves fresh fish beside the open sunlit mountain gate",
        figs={"kid": {"at": [-1.4, 0, 1.5], "facing": -85.1, "look": [0.35, 0.2, 1.6],
                      "keys": [K(0, [-1.4, 0, 1.5], -85.1, look=[0.35, 0.2, 1.6]),
                               K("@leave-6", [0.15, 0, 1.25], -99, look=[0.35, 0.2, 1.65]),
                               K("@fish", [0.05, 0, 1.25], -99, look=[0.35, 0.2, 1.65]),
                               K("end", [0.05, 0, 1.25], -99, look=[0.35, 0.2, 1.65])]}},
        acts={"kid": [{"kind": "reach", "f": "@leave", "target": [0.35, 0.18, 1.62], "len": 18},
                      {"kind": "expr", "f": 10, "expr": "happy_tears"}]},
        props=[{"id": "morningcod", "item": "cod", "at": [0.35, 0.08, 1.65], "facing": 25, "scale": 0.95}],
        raw={"light": MOUTH_DAY_L, "sunDisc": {"size": 1.0},
             "fadeBlack": [[0, 0.0], ["end-22", 0.0], ["end", 1.0]]},
        cam=dict(fov=54, fov_to=48, elevation=12, elevation_to=9, azimuth=-16, azimuth_to=-4, min_d=4.8, headroom=0.26),
        sub_shots=[
            SUB("medium", P([-0.4, 0, 1.65], 1.5, 0), 0, "@fish", -16, -4, 12, 9, 54, 48, 4.8, 0.26),
            SUB("closeup", P([0.2, 0, 1.65], 0.85, 0), "@fish", "end", 10, -2, 14, 9, 46, 40, 3.4, 0.22, move="cut"),
        ])

    f.write(proj_dir)


def main() -> None:
    build(PROJ)
    # 36 distinct scene hard cuts by design: the topic default maxCuts=3 is for continuous
    # single-camera shorts, so raise the cut budget in the generated autokey spec.
    import json
    ap = PROJ / "anim" / "autokey.json"
    spec = json.loads(ap.read_text(encoding="utf-8"))
    spec["maxCuts"] = 36
    ap.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
