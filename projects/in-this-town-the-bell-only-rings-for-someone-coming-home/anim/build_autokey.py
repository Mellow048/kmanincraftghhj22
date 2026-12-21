#!/usr/bin/env python3
"""Handcrafted 34-shot choreography for `in-this-town-the-bell-only-rings-for-someone-coming-home`.

One cue = one shot. Every named object is physically staged; every emotional beat is
performed; the gate rescue (17-28) is a continuous, causal sequence.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402
from prefabs import build_cast  # noqa: E402

SLUG = PROJ.name
CAST = build_cast({
    "hero": "itt_kid",
    "dad": "itt_dad",
    "traveler": "itt_girl",
    "neighbor-a": "villager_farmer",
    "neighbor-b": "villager_librarian",
    "neighbor-c": "villager_butcher",
    "town-kid": "villager_kid",
})

D, B, BS, GS, FE, DA, BKS = (
    "square-day", "bakery-day", "square-storm", "gate-storm",
    "square-feast", "square-dawn", "bakery-storm",
)
ALL_SETS = [D, B, BS, GS, FE, DA, BKS]

# ------------------------------------------------------------------ lighting
DAY_L = {"hemi": 2.0, "hemiSky": "#fff4d6", "hemiGround": "#6b6a55", "sunI": 2.0,
         "sun": "#fff1d0", "sky": "#63a8ff", "fog": "#cfe6ff", "fogNear": 26, "fogFar": 96, "blockLight": 15}
STORM_L = {"hemi": 1.25, "hemiSky": "#b4c4f2", "hemiGround": "#2e3854", "sunI": 0.5,
           "sun": "#d6e0ff", "sky": "#141b30", "fog": "#1f2944", "fogNear": 18, "fogFar": 66, "blockLight": 14}
NIGHT_L = {"hemi": 1.15, "hemiSky": "#9fb0e0", "hemiGround": "#26304a", "sunI": 0.35,
           "sun": "#c8d4ff", "sky": "#0e1526", "fog": "#18203a", "fogNear": 18, "fogFar": 68, "blockLight": 13}
FEAST_L = {"hemi": 1.7, "hemiSky": "#ffe2bc", "hemiGround": "#5a4032", "sunI": 1.35,
           "sun": "#ffb070", "sky": "#e9824f", "fog": "#e8a477", "fogNear": 24, "fogFar": 92, "blockLight": 15}
DAWN_L = {"hemi": 1.85, "hemiSky": "#fff0cc", "hemiGround": "#6b5a44", "sunI": 1.6,
          "sun": "#ffd08a", "sky": "#ffbe7a", "fog": "#f5d9bd", "fogNear": 24, "fogFar": 94, "blockLight": 15}
BAKERY_L = {"hemi": 1.6, "hemiSky": "#ffe0b0", "hemiGround": "#4a3528", "sunI": 0.65,
            "sun": "#ffd0a0", "sky": "#3a2a1c", "fog": "#3a281c", "fogNear": 16, "fogFar": 50, "blockLight": 15}
BAKERY_STORM_L = {"hemi": 1.38, "hemiSky": "#ffcf9a", "hemiGround": "#3b2b22", "sunI": 0.28,
                  "sun": "#ffb878", "sky": "#1a1622", "fog": "#201a20", "fogNear": 14, "fogFar": 44, "blockLight": 15}

RAIN = {"storm": {"keys": [[0, 0.62], ["end", 0.94]], "rain": 0.92, "radius": 34, "splash": True}}
RAIN_SOFT = {"storm": {"keys": [[0, 0.42], ["end", 0.72]], "rain": 0.82, "radius": 34, "splash": True}}
RAIN_AFTER = {"storm": {"keys": [[0, 0.55], ["end", 0.18]], "rain": 0.62, "radius": 34, "splash": True}}


# ------------------------------------------------------------------ geometry / prop helpers
def K(f, at, facing=None, **kw):
    d = {"f": f, "at": [round(float(v), 3) for v in at]}
    if facing is not None:
        d["facing"] = round(float(facing), 1)
    d.update(kw)
    return d


def SUB(shot, subject, start, end, az, az2=None, el=7, el2=None, fov=58, fov2=None,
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


def P(at, h, facing=0.0, **kw):
    d = {"at": [round(float(v), 3) for v in at], "h": float(h), "facing": float(facing)}
    d.update(kw)
    return d


def at3(at):
    return [round(float(v), 3) for v in at]


def face_to(pos, tgt):
    return round(-math.degrees(math.atan2(tgt[0] - pos[0], tgt[2] - pos[2])), 1)


def bx(size, off, tex=None, **kw):
    d = {"size": [round(float(v), 3) for v in size], "off": [round(float(v), 3) for v in off]}
    if tex is not None:
        d["tex"] = tex
    d.update(kw)
    return d


ROPE_AT = [-1.5, 6.25, -3.35]
ROPE_BOXES = [
    bx([0.10, 4.95, 0.10], [0, -4.95, 0], "item/lead"),
    bx([0.17, 0.17, 0.17], [0, -2.15, 0], "item/lead"),
    bx([0.17, 0.17, 0.17], [0, -3.55, 0], "item/lead"),
    bx([0.27, 0.36, 0.27], [0, -4.95, 0], "item/lead"),
]
SHUTTER_AT = [5.85, 1.0, 1.14]
SHUTTER_BOXES = [
    bx([1.0, 1.10, 0.12], [-0.55, 0.0, 0.0], "block/spruce_planks"),
    bx([0.94, 0.10, 0.15], [-0.55, 0.50, 0.0], color="#4a3520"),
]
BASKET_BOXES = [
    bx([0.52, 0.28, 0.52], [0, 0.0, 0], color="#a4733f"),
    bx([0.58, 0.06, 0.58], [0, 0.28, 0], "block/oak_planks"),
    bx([0.10, 0.16, 0.46], [-0.26, 0.34, 0], color="#7a5230"),
    bx([0.10, 0.16, 0.46], [0.26, 0.34, 0], color="#7a5230"),
    bx([0.48, 0.08, 0.10], [0, 0.46, 0], color="#7a5230"),
    bx([0.30, 0.18, 0.20], [-0.10, 0.30, 0.02], color="#d39a4a"),
    bx([0.28, 0.17, 0.19], [0.11, 0.31, -0.03], color="#c98a3c"),
]


def bp_static(at, boxes, facing=0.0, tags=None, shadow=True):
    spec = {"path": [{"f": 0, "at": at3(at), "facing": float(facing)}], "boxes": boxes, "shadow": bool(shadow)}
    if tags:
        spec["tags"] = list(tags)
    return spec


def rope_bp(rot_keys=None):
    if not rot_keys:
        path = [{"f": 0, "at": at3(ROPE_AT), "facing": 0.0, "rot": [0, 0, 0]}]
    else:
        path = []
        for i, rk in enumerate(rot_keys):
            d = {"f": rk[0], "at": at3(ROPE_AT), "facing": 0.0, "rot": [float(v) for v in rk[1]]}
            if i and len(rk) > 2:
                d["ease"] = rk[2]
            path.append(d)
    return {"path": path, "boxes": ROPE_BOXES, "shadow": False, "tags": ["rope"]}


def shutter_bp():
    keys = [
        (0, [0, 0, 0]), ("@wind", [0, -26, 0]), ("@howls", [0, 20, 0]),
        ("@Shutters", [0, -38, 0]), ("@bang", [0, 34, 0]), ("@dark", [0, -18, 0]), ("end", [0, 4, 0]),
    ]
    path = []
    for i, (f, r) in enumerate(keys):
        d = {"f": f, "at": at3(SHUTTER_AT), "facing": 0.0, "rot": [float(v) for v in r]}
        if i:
            d["ease"] = "inOut"
        path.append(d)
    return {"path": path, "boxes": SHUTTER_BOXES, "shadow": True, "tags": ["shutter"]}


def basket_bp(move_to="basket", start=(3.0, 1.08, 2.0), end=(-0.82, 1.08, 2.98)):
    path = [
        {"f": 0, "at": at3(start), "facing": 0.0},
        {"f": f"@{move_to}", "at": at3(end), "facing": 0.0, "ease": "inOut"},
        {"f": "end", "at": at3(end), "facing": 0.0},
    ]
    return {"path": path, "boxes": BASKET_BOXES, "shadow": True, "tags": ["basket", "bread"]}


def bells(rings=()):
    return [{"at": [-2, 6, -4], "attach": "ceiling", "facing": "north", "rings": [int(r) for r in rings]}]


def held(item, who, pid=None):
    return {"id": pid or f"{item}-{who}", "item": item, "heldBy": who}


def build(proj_dir: Path) -> None:
    f = Film(SLUG, CAST, default_set=D, sets=ALL_SETS)

    # ================================================================ ACT I — THE SILENT BELL
    # 01 HOOK — morning square, the kid hauls the belfry rope; bell stays silent
    hero_tug = [-2.2, 0.0, -2.5]
    rope_bottom = [-1.5, 1.3, -3.35]
    bell_pt = [-1.5, 6.55, -3.5]
    f.shot("01", set_name=D, scene=True,
        card="HOOK: sunlit town square; baker's kid tugs the belfry rope beneath the big silent bell",
        subject=P([-1.55, 3.1, -3.2], 6.6, 0, w=5.0), shot="wide", fit=False,
        figs={"hero": {"at": hero_tug, "facing": face_to(hero_tug, rope_bottom), "look": rope_bottom}},
        acts={"hero": [{"kind": "reach", "f": "@bell", "target": rope_bottom, "len": 26},
                       {"kind": "lean", "f": "@bell", "len": 22},
                       {"kind": "expr", "f": 4, "expr": "neutral"}]},
        raw={"light": DAY_L, "bells": bells([]), "blockProps": [rope_bp()], "tags": ["ignore:hero"]},
        cam=dict(fov=64, fov_to=60, elevation=5, elevation_to=3, azimuth=8, azimuth_to=-4,
                 min_d=9.0, headroom=0.22),
        sub_shots=[
            SUB("wide", P([-1.55, 3.1, -3.2], 6.6, 0, w=5.0), 0, "@bell", 8, -2, 5, 3, 64, 60, 9.0, 0.22),
            SUB("three_quarter", P([-1.9, 2.0, -2.9], 3.4, 0, w=2.4), "@bell", "end", -10, -2, 7, 4, 56, 52, 4.2, 0.20, move="cut"),
        ])

    # 02 — the bell hangs high over the whole square
    f.shot("02", set_name=D,
        card="Big bronze bell hangs high in the open timber belfry above the square",
        subject=P([-1.55, 4.4, -3.35], 5.2, 0, w=4.2), shot="low_angle", fit=False,
        figs={"hero": {"at": hero_tug, "facing": face_to(hero_tug, bell_pt), "look": bell_pt}},
        acts={"hero": [{"kind": "point", "f": "@hangs", "target": bell_pt, "len": 34},
                       {"kind": "lookUp", "f": 0, "len": 40},
                       {"kind": "expr", "f": "@hangs", "expr": "worried"}]},
        raw={"light": DAY_L, "bells": bells([]), "blockProps": [rope_bp()], "tags": ["ignore:hero"]},
        cam=dict(fov=58, fov_to=54, elevation=-6, elevation_to=-4, azimuth=-10, azimuth_to=4,
                 min_d=8.4, headroom=0.22),
        sub_shots=[
            SUB("low_angle", P([-1.55, 4.5, -3.35], 5.0, 0, w=4.0), 0, "@hangs", -10, 0, -6, -4, 58, 54, 8.4, 0.22),
            SUB("wide", P([-1.8, 2.6, -3.0], 5.8, 0, w=4.6), "@hangs", "end", 8, 2, 2, 4, 60, 58, 8.8, 0.22, move="cut"),
        ])

    # 03 — Dad runs the bakery right below it; the kid is his only kid
    f.shot("03", set_name=B, scene=True,
        card="Warm bakery interior: Dad lifts a fresh loaf while his kid watches from the counter",
        subject="two:dad,hero", shot="two_shot", fit=False,
        figs={
            "dad": {"at": [1.5, 0.0, 0.2], "facing": 22, "look": "hero"},
            "hero": {"at": [-1.0, 0.0, 0.35], "facing": -18, "look": "dad"},
        },
        acts={"dad": [{"kind": "talk", "f": 0, "len": 42},
                      {"kind": "palms", "f": "@runs", "len": 26},
                      {"kind": "nod", "f": "@only", "len": 18},
                      {"kind": "expr", "f": 0, "expr": "happy"}],
              "hero": [{"kind": "nod", "f": "@kid", "len": 22},
                       {"kind": "twitch", "f": 0, "len": 36},
                       {"kind": "expr", "f": "@only", "expr": "happy"}]},
        raw={"light": BAKERY_L, "tags": ["lead:hero"]},
        cam=dict(fov=64, fov_to=60, elevation=8, elevation_to=5, azimuth=4, azimuth_to=-4, min_d=4.6, headroom=0.20),
        sub_shots=[
            SUB("two_shot", "two:dad,hero", 0, "@only", 4, -4, 8, 5, 64, 60, 4.8, 0.20),
            SUB("medium", "two:dad,hero", "@only", "end", -8, 4, 7, 4, 60, 56, 4.8, 0.20, move="cut"),
        ])

    # 04 — neighbors buy warm bread and hurry home
    dad04 = [4.4, 0.0, 1.9]
    na04 = [3.25, 0.0, 2.65]
    nb04 = [2.0, 0.0, 3.0]
    f.shot("04", set_name=D, scene=True,
        card="Outside the bakery: Dad hands a warm loaf to a neighbor, who hurries home with it",
        subject=P([3.9, 1.0, 2.2], 2.2, 0, w=3.0), shot="three_quarter", fit=False,
        figs={
            "dad": {"at": dad04, "facing": face_to(dad04, na04), "look": "neighbor-a"},
            "neighbor-a": {"at": na04, "facing": face_to(na04, dad04), "look": "dad",
                           "keys": [K(0, na04, face_to(na04, dad04)),
                                    K("@bread", na04, face_to(na04, dad04)),
                                    K("@dark", [1.4, 0.0, 4.0], 62),
                                    K("end", [0.7, 0.0, 4.35], 62)]},
            "neighbor-b": {"at": nb04, "facing": face_to(nb04, dad04), "look": "dad",
                           "keys": [K(0, nb04, face_to(nb04, dad04)),
                                    K("@Then", [1.4, 0.0, 4.2], 70),
                                    K("end", [-0.4, 0.0, 4.45], 76)]},
            "hero": {"at": [5.3, 0.0, 2.3], "facing": face_to([5.3, 0.0, 2.3], na04), "look": "neighbor-a"},
        },
        acts={"dad": [{"kind": "nod", "f": 0, "len": 20}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "neighbor-a": [{"kind": "expr", "f": "@bread", "expr": "happy"}, {"kind": "nod", "f": "@bread", "len": 16}],
              "neighbor-b": [{"kind": "wave", "f": "@buy", "len": 18}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "hero": [{"kind": "wave", "f": "@Then", "len": 16}, {"kind": "expr", "f": 0, "expr": "happy"}]},
        actions=[{"do": "handoff", "from": "dad", "to": "neighbor-a", "item": "bread", "f": "@bread"}],
        raw={"light": DAY_L, "tags": ["lead:hero"]},
        cam=dict(fov=64, fov_to=60, elevation=8, elevation_to=5, azimuth=6, azimuth_to=-4, min_d=5.4, headroom=0.20),
        sub_shots=[
            SUB("three_quarter", P([3.8, 1.05, 2.1], 2.2, 0, w=3.2), 0, "@Then", 6, -4, 8, 5, 64, 60, 5.4, 0.20),
            SUB("wide", P([2.8, 1.15, 2.8], 2.4, 0, w=5.0), "@Then", "end", -8, 2, 8, 5, 62, 58, 6.2, 0.22, move="cut"),
        ])

    # 05 — every morning the kid tugs the rope and pulls hard
    f.shot("05", set_name=D, scene=True,
        card="Morning at the belfry: the kid grips the rope with both hands and hauls down hard",
        subject=P([-1.85, 1.55, -2.95], 2.9, 0, w=2.3), shot="medium", fit=False,
        figs={"hero": {"at": hero_tug, "facing": face_to(hero_tug, rope_bottom), "look": rope_bottom}},
        acts={"hero": [{"kind": "reach", "f": "@tug", "target": rope_bottom, "len": 18},
                       {"kind": "lean", "f": "@pull", "len": 20},
                       {"kind": "headDrop", "f": "@pull", "len": 14}]},
        raw={"light": DAY_L, "bells": bells([]), "tags": ["ignore:hero"],
             "blockProps": [rope_bp([(0, [0, 0, 0]), ("@tug", [6, 0, 0]), ("@pull", [-9, 0, 0]), ("end", [2, 0, 0])])]},
        cam=dict(fov=58, fov_to=54, elevation=7, elevation_to=5, azimuth=0, azimuth_to=-8, min_d=4.2, headroom=0.20),
        sub_shots=[
            SUB("medium", P([-1.85, 1.55, -2.95], 2.9, 0, w=2.3), 0, "@pull", 0, -8, 7, 5, 58, 54, 4.2, 0.20),
            SUB("low_angle", P([-1.75, 1.15, -2.8], 2.2, 0, w=1.8), "@pull", "end", -12, -4, 4, 2, 52, 48, 3.6, 0.18, move="cut"),
        ])

    # 06 — nothing; the old bell just creaks and the rope goes slack
    f.shot("06", set_name=D,
        card="Silent bell: the old bell hangs motionless while the rope swings slack in the kid's hands",
        subject=P([-1.65, 3.0, -3.15], 5.6, 0, w=3.8), shot="wide", fit=False,
        figs={"hero": {"at": [-2.2, 0.0, -2.5], "facing": face_to(hero_tug, rope_bottom), "look": bell_pt}},
        acts={"hero": [{"kind": "lookUp", "f": "@creaks", "len": 28},
                       {"kind": "reach", "f": 0, "target": rope_bottom, "len": 14},
                       {"kind": "headDrop", "f": "@slack", "len": 20},
                       {"kind": "expr", "f": "@Nothing", "expr": "sad"}]},
        raw={"light": DAY_L, "bells": bells([]), "tags": ["ignore:hero"],
             "blockProps": [rope_bp([(0, [-5, 0, 0]), ("@creaks", [4, 0, 0]), ("@slack", [0, 0, 0]), ("end", [1, 0, 0])])]},
        cam=dict(fov=60, fov_to=56, elevation=8, elevation_to=5, azimuth=-8, azimuth_to=4, min_d=8.2, headroom=0.22),
        sub_shots=[
            SUB("wide", P([-1.65, 3.0, -3.15], 5.6, 0, w=3.8), 0, "@slack", -8, 2, 8, 5, 60, 56, 8.2, 0.22),
            SUB("medium", P([-1.8, 1.8, -2.9], 3.2, 0, w=2.4), "@slack", "end", 10, 0, 6, 4, 54, 50, 4.2, 0.20, move="cut"),
        ])

    # 07 — Dad: "It only chimes when someone comes home."
    f.shot("07", set_name=B, scene=True,
        card="Bakery: Dad explains the town rule to his listening kid",
        subject="two:dad,hero", shot="two_shot", fit=False,
        figs={
            "dad": {"at": [1.55, 0.0, 0.25], "facing": 18, "look": "hero"},
            "hero": {"at": [-0.95, 0.0, 0.4], "facing": -16, "look": "dad"},
            "neighbor-a": {"at": [3.3, 0.0, 1.1], "facing": face_to([3.3, 0.0, 1.1], [1.55, 0.0, 0.25]), "look": "dad"},
        },
        acts={"dad": [{"kind": "talk", "f": 0, "len": 72},
                      {"kind": "palms", "f": "@chimes", "len": 26},
                      {"kind": "nod", "f": "@home", "len": 18}],
              "hero": [{"kind": "headShake", "f": "@only", "len": 18},
                       {"kind": "expr", "f": "@chimes", "expr": "worried"}],
              "neighbor-a": [{"kind": "nod", "f": "@home", "len": 18}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        raw={"light": BAKERY_L, "tags": ["lead:hero"]},
        cam=dict(fov=64, fov_to=60, elevation=8, elevation_to=5, azimuth=6, azimuth_to=-4, min_d=4.8, headroom=0.20),
        sub_shots=[
            SUB("two_shot", "two:dad,hero", 0, "@comes", 6, -2, 8, 5, 64, 60, 4.8, 0.20),
            SUB("medium", "two:dad,hero", "@comes", "end", -4, 6, 7, 4, 60, 56, 4.8, 0.20, move="cut"),
        ])

    # 08 — "But nobody new ever comes to this town."
    f.shot("08", set_name=B,
        card="Bakery two-shot: Dad shakes his head at the quiet empty street beyond the door",
        subject="two:dad,hero", shot="medium", fit=False,
        figs={
            "dad": {"at": [1.55, 0.0, 0.25], "facing": 18, "look": "hero"},
            "hero": {"at": [-0.95, 0.0, 0.4], "facing": -16, "look": "dad"},
            "neighbor-a": {"at": [3.3, 0.0, 1.1], "facing": face_to([3.3, 0.0, 1.1], [1.55, 0.0, 0.25]), "look": "dad"},
        },
        acts={"dad": [{"kind": "talk", "f": 0, "len": 70},
                      {"kind": "headShake", "f": "@nobody", "len": 26},
                      {"kind": "sigh", "f": "@town", "len": 22},
                      {"kind": "expr", "f": "@nobody", "expr": "sad"}],
              "hero": [{"kind": "headDrop", "f": "@nobody", "len": 24},
                       {"kind": "expr", "f": "@nobody", "expr": "sad"}],
              "neighbor-a": [{"kind": "sigh", "f": "@new", "len": 22}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        raw={"light": BAKERY_L, "tags": ["lead:hero"]},
        cam=dict(fov=62, fov_to=58, elevation=7, elevation_to=4, azimuth=-8, azimuth_to=2, min_d=4.8, headroom=0.20),
        sub_shots=[
            SUB("medium", "two:dad,hero", 0, "@town", -8, 2, 7, 4, 62, 58, 4.8, 0.20),
            SUB("three_quarter", "two:dad,hero", "@town", "end", 6, -2, 6, 4, 58, 54, 4.8, 0.20, move="cut"),
        ])

    # 09 — every single night the bell stays silent
    f.shot("09", set_name=BS, scene=True,
        card="Night square: the dark belfry bell hangs silent under the night sky",
        subject=P([-1.6, 3.0, -3.15], 5.8, 0, w=4.0), shot="high_angle", fit=False,
        figs={"hero": {"at": [-2.1, 0.0, -2.5], "facing": face_to(hero_tug, bell_pt), "look": bell_pt},
              "dad": {"at": [0.2, 0.0, 0.6], "facing": face_to([0.2, 0.0, 0.6], bell_pt), "look": bell_pt}},
        acts={"hero": [{"kind": "lookUp", "f": 0, "len": 44},
                       {"kind": "headDrop", "f": "@silent", "len": 22},
                       {"kind": "expr", "f": "@night", "expr": "sad"}],
              "dad": [{"kind": "sigh", "f": "@silent", "len": 24}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        raw={"light": NIGHT_L, "bells": bells([]), "tags": ["ignore:hero", "ignore:dad"], "blockProps": [rope_bp()]},
        cam=dict(fov=60, fov_to=56, elevation=8, elevation_to=5, azimuth=-8, azimuth_to=4, min_d=8.4, headroom=0.22),
        sub_shots=[
            SUB("high_angle", P([-1.6, 3.0, -3.15], 5.8, 0, w=4.0), 0, "@silent", -8, 0, 8, 5, 60, 56, 8.4, 0.22),
            SUB("wide", P([-1.8, 2.4, -2.9], 5.2, 0, w=4.4), "@silent", "end", 6, 2, 5, 3, 58, 54, 8.4, 0.22, move="cut"),
        ])

    # 10 — warm loaf from the oven; a quiet wish
    f.shot("10", set_name=BKS, scene=True,
        card="Storm-night bakery: the kid pulls a warm golden loaf from the oven and makes a quiet wish",
        subject="hero", shot="medium", fit=False,
        figs={"hero": {"at": [-2.2, 0.0, -1.2], "facing": face_to([-2.2, 0.0, -1.2], [-3.32, 0.9, -1.5]),
                       "look": [-3.32, 0.95, -1.5]}},
        acts={"hero": [{"kind": "expr", "f": 0, "expr": "worried"},
                       {"kind": "lookUp", "f": "@wish", "len": 24},
                       {"kind": "pose", "f": "@wish", "len": 20},
                       {"kind": "expr", "f": "@wish", "expr": "happy"},
                       {"kind": "nod", "f": "@quietly", "len": 14}]},
        actions=[{"do": "pickup", "who": "hero", "item": "bread", "f": "@loaf",
                  "from": [-3.12, 0.96, -1.5], "len": 14}],
        raw={"light": BAKERY_STORM_L, "tags": ["lead:hero"]},
        cam=dict(fov=58, fov_to=54, elevation=8, elevation_to=5, azimuth=94, azimuth_to=82, min_d=3.8, headroom=0.20),
        sub_shots=[
            SUB("medium", "hero", 0, "@wish", 94, 86, 8, 5, 58, 54, 3.8, 0.20),
            SUB("closeup", "hero", "@wish", "end", 78, 70, 7, 4, 54, 50, 3.4, 0.18, move="cut"),
        ])

    # ================================================================ ACT II — THE STORM
    # 11 — black storm clouds swallow the sunset
    f.shot("11", set_name=BS, scene=True,
        card="Storm front: black clouds roll over the square while the kid stares up from the lane",
        subject=P([1.2, 3.2, -1.6], 5.6, 0, w=8.2), shot="wide", fit=False,
        figs={"hero": {"at": [1.8, 0.0, 3.1], "facing": face_to([1.8, 0.0, 3.1], [-1.4, 6.0, -3.4]),
                       "look": [-1.4, 6.2, -3.4]}},
        acts={"hero": [{"kind": "lookUp", "f": 0, "len": 34},
                       {"kind": "expr", "f": "@black", "expr": "worried"},
                       {"kind": "twitch", "f": "@swallow", "len": 24}]},
        raw={**RAIN, "light": STORM_L, "tags": ["ignore:hero"], "bells": bells([])},
        cam=dict(fov=64, fov_to=68, elevation=2, elevation_to=-3, azimuth=4, azimuth_to=-6, min_d=9.0, headroom=0.20),
        sub_shots=[
            SUB("wide", P([1.2, 3.2, -1.6], 5.6, 0, w=8.0), 0, "@whole", 4, -6, 2, -3, 64, 68, 9.0, 0.20),
            SUB("high_angle", P([1.0, 2.8, -1.2], 5.8, 0, w=8.6), "@whole", "end", -10, 2, 6, 2, 62, 58, 9.5, 0.20, move="cut"),
        ])

    # 12 — rain pours; thunder rattles the bakery windows
    f.shot("12", set_name=BS, scene=True,
        card="Rain hammers the square; the kid flinches as thunder shakes the bakery windows",
        subject=P([3.8, 1.9, -0.6], 3.1, 0, w=5.0), shot="medium", fit=False,
        figs={"hero": {"at": [4.35, 0.0, 1.75], "facing": 12, "look": "cam"}},
        acts={"hero": [{"kind": "panicJump", "f": "@thunder", "len": 16, "hop": 0.22},
                       {"kind": "headGrab", "f": "@thunder", "len": 24},
                       {"kind": "expr", "f": "@thunder", "expr": "shock"},
                       {"kind": "twitch", "f": 0, "len": 30}]},
        raw={**RAIN, "light": STORM_L, "tags": ["lead:hero"]},
        cam=dict(fov=62, fov_to=58, elevation=8, elevation_to=5, azimuth=-10, azimuth_to=2, min_d=6.0, headroom=0.20),
        shake=[{"f": "@thunder", "amp": 0.22, "len": 16}],
        sub_shots=[
            SUB("medium", P([3.8, 1.9, -0.6], 3.2, 0, w=5.0), 0, "@thunder", -10, 2, 8, 5, 62, 58, 6.0, 0.20),
            SUB("wide", P([2.8, 2.2, -0.2], 3.8, 0, w=6.2), "@thunder", "end", 8, -2, 8, 5, 64, 60, 7.0, 0.22, move="cut"),
        ])

    # 13 — wind howls down the street; shutters bang in the dark
    f.shot("13", set_name=BS,
        card="Wind tears down the street; the bakery shutter bangs open and shut on its hinge",
        subject=P([4.9, 1.55, 0.5], 2.9, 0, w=4.2), shot="three_quarter", fit=False,
        figs={"hero": {"at": [4.2, 0.0, 2.1], "facing": 8, "look": "cam"}},
        acts={"hero": [{"kind": "twitch", "f": 0, "len": 44},
                       {"kind": "headShake", "f": "@howls", "len": 24},
                       {"kind": "expr", "f": "@dark", "expr": "worried"},
                       {"kind": "armsCrossed", "f": "@bang", "len": 30}]},
        raw={**RAIN, "light": STORM_L, "tags": ["lead:hero"], "blockProps": [shutter_bp()]},
        cam=dict(fov=60, fov_to=56, elevation=7, elevation_to=4, azimuth=-8, azimuth_to=4, min_d=6.0, headroom=0.20),
        sub_shots=[
            SUB("three_quarter", P([4.9, 1.6, 0.7], 3.0, 0, w=4.4), 0, "@Shutters", -8, 2, 7, 4, 60, 56, 6.0, 0.20),
            SUB("medium", P([5.0, 1.45, 1.0], 2.4, 0, w=2.8), "@Shutters", "end", 8, -2, 6, 3, 56, 52, 4.8, 0.18, move="cut"),
        ])

    # 14 — a girl in rags stumbles to the gate
    f.shot("14", set_name=GS, scene=True,
        card="Storm outside the gate: a soaked girl in ragged clothes stumbles up the lane toward the arch",
        subject="traveler", shot="medium", fit=False,
        figs={"traveler": {"at": [8.55, 0.0, -7.1], "facing": 0.0, "look": "cam",
                           "walk": {"via": [[8.55, 0.0, -7.1], [8.55, 0.0, -6.2], [8.6, 0.0, -5.65]],
                                    "frames": [0, 50]}}},
        acts={"traveler": [{"kind": "trip", "f": "@stumbles", "len": 22},
                           {"kind": "twitch", "f": 0, "len": 40},
                           {"kind": "expr", "f": "@stumbles", "expr": "worried"}]},
        raw={**RAIN, "light": STORM_L, "tags": ["lead:traveler"]},
        cam=dict(fov=58, fov_to=54, elevation=6, elevation_to=4, azimuth=8, azimuth_to=0, min_d=4.4, headroom=0.20),
        sub_shots=[
            SUB("medium", "traveler", 0, "@gate", 8, 0, 6, 4, 58, 54, 4.4, 0.20),
            SUB("three_quarter", "traveler", "@gate", "end", -10, -2, 5, 3, 52, 48, 4.0, 0.18, move="cut"),
        ])

    # 15 — soaked and shivering, no coat and no home
    f.shot("15", set_name=GS,
        card="Under the gate arch: the soaked girl hugs herself, shivering in the rain",
        subject="traveler", shot="medium", fit=False,
        figs={"traveler": {"at": [8.6, 0.0, -5.65], "facing": 4.0, "look": "cam"}},
        acts={"traveler": [{"kind": "twitch", "f": 0, "len": 56},
                           {"kind": "armsCrossed", "f": 4, "len": 52},
                           {"kind": "expr", "f": 0, "expr": "sad"},
                           {"kind": "headShake", "f": "@home", "len": 24},
                           {"kind": "headDrop", "f": "@home", "len": 20}]},
        raw={**RAIN, "light": STORM_L, "tags": ["lead:traveler"]},
        cam=dict(fov=58, fov_to=52, elevation=6, elevation_to=4, azimuth=-6, azimuth_to=6, min_d=4.2, headroom=0.20),
        sub_shots=[
            SUB("medium", "traveler", 0, "@coat", -6, 4, 6, 4, 58, 52, 4.2, 0.20),
            SUB("closeup", "traveler", "@coat", "end", 10, 2, 5, 3, 52, 48, 3.8, 0.18, move="cut"),
        ])

    # 16 — grab the last warm loaf, run out into the storm
    f.shot("16", set_name=BKS, scene=True,
        card="Bakery: the kid snatches the last warm loaf from the table and bolts out through the doorway",
        subject=P([3.9, 1.15, -1.6], 2.1, 0, w=3.2), shot="medium", fit=False,
        figs={"hero": {"at": [3.5, 0.0, -1.15], "facing": 180.0, "look": [3.5, 1.05, -2.5],
                       "keys": [K(0, [3.5, 0.0, -1.15], 180, look=[3.5, 1.05, -2.5]),
                                K("@loaf", [3.5, 0.0, -1.15], 180, look=[3.5, 1.05, -2.5]),
                                K("@run", [3.78, 0.0, -1.25], -70, look=[5.0, 0.8, -1.5]),
                                K("@storm", [4.72, 0.0, -1.5], -90, look=[6.3, 0.9, -1.5]),
                                K("end", [5.25, 0.0, -1.5], -90, look=[6.5, 0.9, -1.5])]}},
        acts={"hero": [{"kind": "expr", "f": 0, "expr": "worried"},
                       {"kind": "headGrab", "f": "@Then", "len": 12},
                       {"kind": "expr", "f": "@run", "expr": "excited"},
                       {"kind": "armsCrossed", "f": "@loaf", "len": 10}]},
        actions=[{"do": "pickup", "who": "hero", "item": "bread", "f": "@loaf",
                  "from": [3.5, 1.06, -2.5], "len": 14}],
        raw={"light": BAKERY_STORM_L, "tags": ["ignore:hero"]},
        cam=dict(fov=58, fov_to=54, elevation=7, elevation_to=5, azimuth=0, azimuth_to=0, min_d=3.2, headroom=0.18),
        sub_shots=[
            SUB("medium", P([3.5, 1.12, -2.15], 1.75, 180, w=2.0), 0, "@Then", 0, -4, 7, 5, 58, 54, 3.2, 0.18),
            SUB("three_quarter", P([4.25, 1.15, -1.35], 2.0, 0, w=3.2), "@Then", "end", 4, 0, 8, 5, 62, 58, 4.2, 0.20, move="cut"),
        ])

    # ================================================================ ACT III — THE GATE
    GATE_HERO = [8.1, 0.0, -3.55]
    GATE_TRAV = [9.3, 0.0, -5.65]
    gate_bread = [held("bread", "hero")]

    # 17 — hold the warm bread out to her
    f.shot("17", set_name=GS, scene=True,
        card="At the gate: the kid holds the warm loaf out through the opening to the soaked girl",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": GATE_HERO, "facing": face_to(GATE_HERO, GATE_TRAV), "look": "traveler"},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, GATE_HERO), "look": "hero"},
        },
        acts={"hero": [{"kind": "reach", "f": "@hold", "target": [GATE_TRAV[0], 1.05, GATE_TRAV[2]], "len": 44},
                       {"kind": "palms", "f": "@bread", "len": 30},
                       {"kind": "expr", "f": "@bread", "expr": "worried"}],
              "traveler": [{"kind": "twitch", "f": 0, "len": 40},
                           {"kind": "expr", "f": "@her", "expr": "worried"},
                           {"kind": "headDrop", "f": "@her", "len": 18}]},
        props=gate_bread,
        raw={**RAIN, "light": STORM_L, "tags": ["lead:hero"]},
        cam=dict(fov=56, fov_to=52, elevation=6, elevation_to=4, azimuth=0, azimuth_to=-6, min_d=4.6, headroom=0.20),
        sub_shots=[
            SUB("medium", "hero", 0, "@bread", 0, -6, 6, 4, 56, 52, 4.6, 0.20),
            SUB("three_quarter", "traveler", "@bread", "end", 8, 2, 5, 3, 54, 50, 4.4, 0.18, move="cut"),
        ])

    # 18 — she stares at the bread, then slowly shakes her head
    f.shot("18", set_name=GS,
        card="Through the gate: the girl stares at the warm loaf, then slowly shakes her head",
        subject="traveler", shot="medium", fit=False,
        figs={
            "hero": {"at": GATE_HERO, "facing": face_to(GATE_HERO, GATE_TRAV), "look": "traveler"},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, GATE_HERO), "look": "hero"},
        },
        acts={"traveler": [{"kind": "lookCam", "f": "@stares", "len": 20},
                           {"kind": "headShake", "f": "@shakes", "len": 30},
                           {"kind": "expr", "f": "@stares", "expr": "sad"},
                           {"kind": "headDrop", "f": "@head", "len": 22},
                           {"kind": "twitch", "f": 0, "len": 40}],
              "hero": [{"kind": "reach", "f": 0, "target": [GATE_TRAV[0], 1.05, GATE_TRAV[2]], "len": 40},
                       {"kind": "expr", "f": "@head", "expr": "sad"}]},
        props=gate_bread,
        raw={**RAIN, "light": STORM_L, "tags": ["lead:traveler"]},
        cam=dict(fov=64, fov_to=58, elevation=6, elevation_to=4, azimuth=22, azimuth_to=12, min_d=4.8, headroom=0.20),
        sub_shots=[
            SUB("medium", "traveler", 0, "@shakes", 22, 14, 6, 4, 64, 58, 4.8, 0.20),
            SUB("closeup", "traveler", "@shakes", "end", 12, 6, 5, 3, 56, 52, 4.2, 0.18, move="cut"),
        ])

    # 19 — "I can't come in," she whispers. "I've got no home."
    f.shot("19", set_name=GS,
        card="Gate two-shot: the shivering girl whispers that she cannot come in and has no home",
        subject="traveler", shot="medium", fit=False,
        figs={
            "hero": {"at": GATE_HERO, "facing": face_to(GATE_HERO, GATE_TRAV), "look": "traveler"},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, GATE_HERO), "look": "hero"},
        },
        acts={"traveler": [{"kind": "talk", "f": 0, "len": 9999},
                           {"kind": "headShake", "f": "@come", "len": 24},
                           {"kind": "headDrop", "f": "@home", "len": 26},
                           {"kind": "expr", "f": "@home", "expr": "sad"},
                           {"kind": "twitch", "f": 0, "len": 44}],
              "hero": [{"kind": "reach", "f": 0, "target": [GATE_TRAV[0], 1.05, GATE_TRAV[2]], "len": 46},
                       {"kind": "expr", "f": "@home", "expr": "sad"}]},
        props=gate_bread,
        raw={**RAIN, "light": STORM_L, "tags": ["lead:traveler"]},
        cam=dict(fov=68, fov_to=62, elevation=6, elevation_to=4, azimuth=26, azimuth_to=18, min_d=5.0, headroom=0.20),
        sub_shots=[
            SUB("medium", "traveler", 0, "@home", 26, 20, 6, 4, 68, 62, 5.0, 0.20),
            SUB("three_quarter", "traveler", "@home", "end", 16, 10, 5, 3, 62, 56, 5.0, 0.18, move="cut"),
        ])

    # 20 — look up at the dark belfry, then back at her
    f.shot("20", set_name=BS, scene=True,
        card="At the storm-dark gate: the kid looks up toward the belfry, then back at the girl",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": GATE_HERO, "facing": 150.0, "look": [-1.5, 6.4, -3.5],
                     "keys": [K(0, GATE_HERO, 148, look=[-1.5, 6.4, -3.5]),
                              K("@up", GATE_HERO, 150, look=[-1.5, 6.4, -3.5]),
                              K("@back", GATE_HERO, face_to(GATE_HERO, GATE_TRAV), look="traveler"),
                              K("end", GATE_HERO, face_to(GATE_HERO, GATE_TRAV), look="traveler")]},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, GATE_HERO), "look": "hero"},
        },
        acts={"hero": [{"kind": "lookUp", "f": "@look", "len": 28},
                       {"kind": "doubleTake", "f": "@back", "len": 20},
                       {"kind": "expr", "f": "@back", "expr": "worried"}],
              "traveler": [{"kind": "twitch", "f": 0, "len": 44},
                           {"kind": "expr", "f": 0, "expr": "sad"}]},
        props=gate_bread,
        raw={**RAIN, "light": STORM_L, "tags": ["lead:hero", "ignore:traveler"]},
        cam=dict(fov=62, fov_to=58, elevation=6, elevation_to=4, azimuth=0, azimuth_to=8, min_d=4.6, headroom=0.20),
        sub_shots=[
            SUB("medium", "hero", 0, "@back", 0, 8, 6, 4, 62, 58, 4.6, 0.20),
            SUB("closeup", "hero", "@back", "end", 12, 4, 5, 3, 56, 52, 4.0, 0.18, move="cut"),
        ])

    # 21 — the realization
    f.shot("21", set_name=GS, scene=True,
        card="Gate close on the kid: eyes widen as the realization lands",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": GATE_HERO, "facing": face_to(GATE_HERO, GATE_TRAV), "look": "traveler"},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, GATE_HERO), "look": "hero"},
        },
        acts={"hero": [{"kind": "expr", "f": 0, "expr": "worried"},
                       {"kind": "doubleTake", "f": "@realized", "len": 18},
                       {"kind": "expr", "f": "@realized", "expr": "shock"},
                       {"kind": "idea", "f": "@realized", "len": 22},
                       {"kind": "lookUp", "f": "@rule", "len": 22},
                       {"kind": "expr", "f": "@said", "expr": "excited"}],
              "traveler": [{"kind": "twitch", "f": 0, "len": 40}, {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=gate_bread,
        raw={**RAIN, "light": STORM_L, "tags": ["lead:hero"]},
        cam=dict(fov=58, fov_to=52, elevation=6, elevation_to=4, azimuth=2, azimuth_to=-6, min_d=4.4, headroom=0.20),
        sub_shots=[
            SUB("medium", "hero", 0, "@realized", 2, -4, 6, 4, 58, 54, 4.4, 0.20),
            SUB("closeup", "hero", "@realized", "end", -8, 4, 5, 3, 52, 48, 3.8, 0.18, move="cut"),
        ])

    # 22 — the loophole
    f.shot("22", set_name=GS,
        card="Gate two-shot: the kid points up at the belfry, then to the girl, explaining the loophole",
        subject=P([8.62, 1.2, -4.35], 2.1, 180, w=2.4), shot="two_shot", fit=False,
        figs={
            "hero": {"at": GATE_HERO, "facing": face_to(GATE_HERO, GATE_TRAV), "look": "traveler"},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, GATE_HERO), "look": "hero"},
        },
        acts={"hero": [{"kind": "talk", "f": 0, "len": 9999},
                       {"kind": "palms", "f": "@said", "len": 24},
                       {"kind": "palms", "f": "@live", "len": 24},
                       {"kind": "expr", "f": "@live", "expr": "excited"}],
              "traveler": [{"kind": "twitch", "f": 0, "len": 44},
                           {"kind": "headShake", "f": "@Nobody", "len": 16},
                           {"kind": "expr", "f": "@live", "expr": "worried"}]},
        props=gate_bread,
        raw={**RAIN, "light": STORM_L, "tags": ["ignore:traveler"]},
        cam=dict(fov=64, fov_to=60, elevation=6, elevation_to=4, azimuth=0, azimuth_to=8, min_d=5.4, headroom=0.20),
        sub_shots=[
            SUB("two_shot", P([8.62, 1.2, -4.35], 2.1, 180, w=2.4), 0, "@live", 0, 6, 6, 4, 64, 60, 5.4, 0.20),
            SUB("medium", P([8.55, 1.2, -4.2], 2.0, 180, w=2.2), "@live", "end", 8, 0, 5, 3, 60, 56, 5.4, 0.20, move="cut"),
        ])

    # 23 — step out through the gate into the rain and reach for her
    f.shot("23", set_name=GS,
        card="The kid steps out through the gate into the pouring rain and reaches for the girl",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": GATE_HERO, "facing": 180.0, "look": GATE_TRAV,
                     "keys": [K(0, GATE_HERO, 180, look=GATE_TRAV),
                              K("@through", [8.1, 0.0, -4.35], 180, look=GATE_TRAV),
                              K("@into", [8.1, 0.0, -5.45], 180, look=GATE_TRAV),
                              K("@reach", [8.1, 0.0, -5.92], face_to([8.1, 0.0, -5.92], GATE_TRAV), look=GATE_TRAV),
                              K("end", [8.1, 0.0, -5.95], face_to([8.1, 0.0, -5.95], GATE_TRAV), look=GATE_TRAV)]},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, [8.1, 0.0, -5.95]), "look": "hero"},
        },
        acts={"hero": [{"kind": "reach", "f": "@reach", "target": [GATE_TRAV[0], 1.05, GATE_TRAV[2]], "len": 34},
                       {"kind": "expr", "f": 0, "expr": "worried"},
                       {"kind": "expr", "f": "@reach", "expr": "happy"}],
              "traveler": [{"kind": "expr", "f": "@reach", "expr": "shock"},
                           {"kind": "twitch", "f": 0, "len": 50}]},
        props=gate_bread,
        raw={**RAIN, "light": STORM_L, "tags": ["lead:hero"]},
        cam=dict(fov=60, fov_to=56, elevation=6, elevation_to=4, azimuth=-8, azimuth_to=6, min_d=4.8, headroom=0.20),
        sub_shots=[
            SUB("medium", "hero", 0, "@into", -8, 0, 6, 4, 60, 56, 4.8, 0.20),
            SUB("three_quarter", "hero", "@into", "end", 10, 2, 5, 3, 56, 52, 4.8, 0.20, move="cut"),
        ])

    # 24 — "Come on. You're coming home with me."
    f.shot("24", set_name=GS,
        card="Outside the gate in the rain: the kid reaches out and invites her home",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": [8.1, 0.0, -5.95], "facing": face_to([8.1, 0.0, -5.95], GATE_TRAV), "look": "traveler"},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, [8.1, 0.0, -5.95]), "look": "hero"},
        },
        acts={"hero": [{"kind": "talk", "f": 0, "len": 9999},
                       {"kind": "palms", "f": "@Come", "len": 26},
                       {"kind": "reach", "f": "@home", "target": [GATE_TRAV[0], 1.05, GATE_TRAV[2]], "len": 30},
                       {"kind": "expr", "f": "@Come", "expr": "happy"}],
              "traveler": [{"kind": "twitch", "f": 0, "len": 40},
                           {"kind": "expr", "f": 0, "expr": "worried"},
                           {"kind": "expr", "f": "@home", "expr": "happy"},
                           {"kind": "nod", "f": "@home", "len": 18}]},
        props=gate_bread,
        raw={**RAIN, "light": STORM_L, "tags": ["lead:hero"]},
        cam=dict(fov=64, fov_to=58, elevation=6, elevation_to=4, azimuth=22, azimuth_to=14, min_d=5.2, headroom=0.20),
        sub_shots=[
            SUB("medium", "hero", 0, "@home", 22, 16, 6, 4, 64, 58, 5.2, 0.20),
            SUB("three_quarter", "hero", "@home", "end", 12, 6, 5, 3, 58, 54, 5.2, 0.20, move="cut"),
        ])

    # 25 — she hesitates, then holds on tight and follows
    f.shot("25", set_name=GS,
        card="At the gate: the girl hesitates, then grips the kid's hand and steps toward home",
        subject=P([8.55, 1.15, -4.4], 2.3, 0, w=2.9), shot="medium", fit=False,
        figs={
            "hero": {"at": [8.1, 0.0, -5.95], "facing": face_to([8.1, 0.0, -5.95], GATE_TRAV), "look": "traveler",
                     "keys": [K(0, [8.1, 0.0, -5.95], face_to([8.1, 0.0, -5.95], GATE_TRAV), look="traveler"),
                              K("@holds", [8.1, 0.0, -5.95], face_to([8.1, 0.0, -5.95], GATE_TRAV), look="traveler"),
                              K("@follows", [8.12, 0.0, -5.74], 8, look=GATE_TRAV),
                              K("end", [8.12, 0.0, -5.52], 0, look=GATE_TRAV)]},
            "traveler": {"at": GATE_TRAV, "facing": face_to(GATE_TRAV, [8.1, 0.0, -5.95]), "look": "hero",
                         "keys": [K(0, GATE_TRAV, face_to(GATE_TRAV, [8.1, 0.0, -5.95]), look="hero"),
                                  K("@hesitates", [9.38, 0.0, -5.74], 46, look="hero"),
                                  K("@holds", [8.98, 0.0, -5.95], 72, look="hero"),
                                  K("@follows", [8.72, 0.0, -5.85], 16, look="hero"),
                                  K("end", [8.66, 0.0, -5.55], 2, look="hero")]},
        },
        acts={"traveler": [{"kind": "headShake", "f": "@hesitates", "len": 18},
                           {"kind": "reach", "f": "@holds", "target": [8.28, 1.05, -5.86], "len": 26},
                           {"kind": "expr", "f": 0, "expr": "worried"},
                           {"kind": "expr", "f": "@holds", "expr": "happy"},
                           {"kind": "nod", "f": "@follows", "len": 16},
                           {"kind": "twitch", "f": 0, "len": 40}],
              "hero": [{"kind": "reach", "f": "@holds", "target": [8.86, 1.05, -5.98], "len": 28},
                       {"kind": "expr", "f": "@holds", "expr": "happy"},
                       {"kind": "nod", "f": "@follows", "len": 16}]},
        raw={**RAIN, "light": STORM_L, "tags": ["ignore:hero"]},
        cam=dict(fov=62, fov_to=58, elevation=5, elevation_to=3, azimuth=0, azimuth_to=4, min_d=5.8, headroom=0.20),
        sub_shots=[
            SUB("medium", P([8.55, 1.15, -4.5], 2.3, 0, w=2.8), 0, "@follows", 0, 4, 5, 3, 62, 58, 5.8, 0.20),
            SUB("wide", P([8.55, 1.15, -4.45], 2.3, 0, w=3.0), "@follows", "end", -6, -2, 5, 3, 60, 56, 6.2, 0.20, move="cut"),
        ])

    # 26 — together through the gate, stopping right under the bell
    f.shot("26", set_name=BS, scene=True,
        card="Together they walk back through the gate and cross the square to stop under the belfry",
        subject=P([8.5, 1.25, -4.25], 2.4, 0, w=2.8), shot="wide", fit=False,
        figs={
            "hero": {"at": [8.2, 0.0, -5.7], "facing": 0.0, "look": "traveler",
                     "keys": [K(0, [8.2, 0.0, -5.7], 0, look="traveler"),
                              K("@through", [8.36, 0.0, -4.2], 0),
                              K("@gate", [8.4, 0.0, -2.9], -20),
                              K("@We#2", [8.4, 0.0, 1.9], -40),
                              K("@right", [0.6, 0.0, 1.3], -86),
                              K("end", [-2.0, 0.0, -2.55], 20, look=[-1.5, 6.3, -3.5])]},
            "traveler": {"at": [8.76, 0.0, -5.78], "facing": 0.0, "look": "hero",
                         "keys": [K(0, [8.76, 0.0, -5.78], 0, look="hero"),
                                  K("@through", [8.72, 0.0, -4.15], 0),
                                  K("@gate", [8.76, 0.0, -2.9], -20),
                                  K("@We#2", [8.9, 0.0, 2.45], -40),
                                  K("@right", [1.05, 0.0, 1.45], -86),
                                  K("end", [-1.55, 0.0, -2.78], 22, look=[-1.5, 6.3, -3.5])]},
        },
        acts={"hero": [{"kind": "nod", "f": 0, "len": 18},
                       {"kind": "lookUp", "f": "@stop", "len": 22},
                       {"kind": "expr", "f": "@stop", "expr": "happy"}],
              "traveler": [{"kind": "nod", "f": 0, "len": 18},
                           {"kind": "lookUp", "f": "@stop", "len": 22},
                           {"kind": "expr", "f": "@stop", "expr": "happy"},
                           {"kind": "twitch", "f": 0, "len": 34}]},
        raw={"light": STORM_L, "bells": bells([]), "blockProps": [rope_bp()]},
        cam=dict(fov=62, fov_to=58, elevation=5, elevation_to=3, azimuth=0, azimuth_to=-8, min_d=5.6, headroom=0.20),
        sub_shots=[
            SUB("wide", P([8.5, 1.25, -4.25], 2.4, 0, w=2.8), 0, "@stop", 0, 6, 5, 3, 62, 58, 5.6, 0.20),
            SUB("wide", P([-1.7, 3.0, -3.0], 5.4, 0, w=4.0), "@stop", "end", -8, -2, 5, 3, 58, 54, 8.2, 0.20, move="cut"),
        ])

    # 27 — the rope pulls tight by itself; high above, the bell begins to sway
    f.shot("27", set_name=BS, scene=True,
        card="Under the belfry: the rope pulls taut by itself and the bell above begins to swing",
        subject=P([-1.65, 3.0, -3.1], 5.4, 0, w=3.8), shot="three_quarter", fit=False,
        figs={
            "hero": {"at": [-2.0, 0.0, -2.55], "facing": -148.0, "look": [-1.5, 4.2, -3.35]},
            "traveler": {"at": [-1.55, 0.0, -2.78], "facing": -175.0, "look": [-1.5, 4.2, -3.35]},
        },
        acts={"hero": [{"kind": "lookUp", "f": "@rope", "len": 32},
                       {"kind": "expr", "f": "@pulls", "expr": "shock"},
                       {"kind": "expr", "f": "@sway", "expr": "excited"}],
              "traveler": [{"kind": "lookUp", "f": "@High", "len": 32},
                           {"kind": "expr", "f": "@sway", "expr": "shock"},
                           {"kind": "twitch", "f": 0, "len": 40}]},
        raw={"light": STORM_L, "bells": bells([8, 18, 28, 38, 48, 58, 68]),
             "tags": ["ignore:hero", "ignore:traveler"],
             "blockProps": [rope_bp([(0, [0, 0, 0]), ("@pulls", [5, 0, 2]), ("@tight", [-4, 0, -3]),
                                     ("@begins", [3, 0, 3]), ("@sway", [-2, 0, -2]), ("end", [0, 0, 0])])]},
        cam=dict(fov=60, fov_to=56, elevation=6, elevation_to=4, azimuth=-10, azimuth_to=0, min_d=9.0, headroom=0.22),
        sub_shots=[
            SUB("three_quarter", P([-1.7, 3.0, -3.1], 5.4, 0, w=3.8), 0, "@begins", -10, 2, 6, 4, 60, 56, 9.0, 0.22),
            SUB("wide", P([-1.55, 3.5, -3.2], 5.2, 0, w=3.6), "@begins", "end", 8, -2, 4, 2, 56, 52, 9.0, 0.20, move="cut"),
        ])

    # 28 — BOOM! the bell chimes out over every rooftop
    f.shot("28", set_name=BS,
        card="BOOM: the great bell swings and chimes out over the storm-lit rooftops",
        subject=P([-1.3, 3.2, -2.9], 5.8, 0, w=6.2), shot="wide", fit=False,
        figs={
            "hero": {"at": [-2.0, 0.0, -2.55], "facing": 16.0, "look": "cam",
                     "keys": [K(0, [-2.0, 0.0, -2.55], 16, look="cam"),
                              K("@chimes", [-2.0, 0.0, -2.55], 16, look="cam"),
                              K("end", [-2.12, 0.0, -1.95], 4, look="cam")]},
            "traveler": {"at": [-1.55, 0.0, -2.78], "facing": -18.0, "look": "cam"},
        },
        acts={"hero": [{"kind": "armsUp", "f": "@BOOM", "len": 30},
                       {"kind": "bounce", "f": "@chimes", "n": 2, "every": 12, "hop": 0.16},
                       {"kind": "expr", "f": "@BOOM", "expr": "excited"}],
              "traveler": [{"kind": "armsUp", "f": "@chimes", "len": 28},
                           {"kind": "expr", "f": "@BOOM", "expr": "shock"},
                           {"kind": "expr", "f": "@rooftop", "expr": "happy"},
                           {"kind": "bounce", "f": "@rooftop", "n": 1, "every": 14, "hop": 0.12}]},
        raw={"light": STORM_L, "bells": bells([0, 8, 16, 24, 32, 40, 48, 56, 64, 72, 80]),
             "blockProps": [rope_bp([(0, [4, 0, 3]), ("@BOOM", [-8, 0, -6]), ("@rooftop", [7, 0, 5]), ("end", [-4, 0, -3])])]},
        cam=dict(fov=62, fov_to=66, elevation=7, elevation_to=4, azimuth=-12, azimuth_to=4, min_d=10.0, headroom=0.22),
        shake=[{"f": "@BOOM", "amp": 0.28, "len": 18}],
        sub_shots=[
            SUB("wide", P([-1.3, 3.2, -2.9], 5.8, 0, w=6.2), 0, "@rooftop", -12, 2, 7, 4, 62, 66, 10.0, 0.22),
            SUB("high_angle", P([-1.1, 3.0, -2.6], 5.6, 0, w=7.0), "@rooftop", "end", 8, -2, 8, 5, 64, 60, 10.5, 0.22, move="cut"),
        ])

    # ================================================================ ACT IV — COMING HOME
    # 29 — Dad runs out with loaves in a basket and hands her one
    dad29_final = [-0.4, 0.0, 3.15]
    trav29 = [0.95, 0.0, 3.4]
    f.shot("29", set_name=FE, scene=True,
        card="Sunset square: Dad runs out carrying a basket of warm loaves and hands one to the girl",
        subject=P([0.3, 1.25, 3.35], 2.2, 0, w=2.6), shot="medium", fit=False,
        figs={
            "dad": {"at": dad29_final, "facing": face_to(dad29_final, trav29), "look": "traveler",
                    "keys": [K(0, [3.35, 0.0, 2.0], -46, look=trav29),
                             K("@basket", dad29_final, face_to(dad29_final, trav29), look="traveler"),
                             K("@hands", dad29_final, face_to(dad29_final, trav29), look="traveler"),
                             K("end", dad29_final, face_to(dad29_final, trav29), look="traveler")]},
            "traveler": {"at": trav29, "facing": face_to(trav29, dad29_final), "look": "dad"},
            "hero": {"at": [1.75, 0.0, 4.15], "facing": face_to([1.75, 0.0, 4.15], trav29), "look": "traveler"},
        },
        acts={"dad": [{"kind": "expr", "f": "@basket", "expr": "happy"},
                      {"kind": "nod", "f": "@hands", "len": 18},
                      {"kind": "expr", "f": "@hands", "expr": "happy"}],
              "traveler": [{"kind": "expr", "f": 0, "expr": "worried"},
                           {"kind": "reach", "f": "@hands", "target": [-0.28, 1.08, 3.18], "len": 24},
                           {"kind": "expr", "f": "@one", "expr": "happy"},
                           {"kind": "nod", "f": "@one", "len": 18},
                           {"kind": "twitch", "f": 0, "len": 36}],
              "hero": [{"kind": "wave", "f": "@hands", "len": 18}, {"kind": "expr", "f": "@hands", "expr": "happy"}]},
        actions=[{"do": "handoff", "from": "dad", "to": "traveler", "item": "bread", "f": "@hands"}],
        raw={"light": FEAST_L, "tags": ["lead:traveler"],
             "blockProps": [basket_bp("basket", start=(3.05, 1.08, 1.95), end=(-0.82, 1.08, 3.0))]},
        cam=dict(fov=64, fov_to=60, elevation=7, elevation_to=5, azimuth=4, azimuth_to=-2, min_d=5.8, headroom=0.20),
        sub_shots=[
            SUB("medium", P([1.45, 1.45, 2.85], 2.5, 0, w=4.0), 0, "@basket", -4, 2, 7, 5, 64, 60, 6.4, 0.20),
            SUB("two_shot", P([0.3, 1.25, 3.35], 2.2, 0, w=2.6), "@basket", "end", 4, -2, 6, 4, 60, 56, 5.6, 0.20, move="cut"),
        ])

    # 30 — the whole town spills out with bread and lanterns
    f.shot("30", set_name=FE, scene=True,
        card="Sunset square fills with neighbors carrying warm bread and glowing lanterns",
        subject=P([0.4, 1.35, 3.6], 2.3, 0, w=5.4), shot="wide", fit=False,
        figs={
            "hero": {"at": [-1.15, 0.0, 3.35], "facing": -8, "look": "cam"},
            "traveler": {"at": [0.15, 0.0, 3.1], "facing": 0, "look": "cam"},
            "dad": {"at": [1.35, 0.0, 3.45], "facing": 10, "look": "cam"},
            "neighbor-a": {"at": [-2.85, 0.0, 3.85], "facing": -24, "look": "cam",
                           "keys": [K(0, [-4.1, 0.0, 4.0], -24, look="cam"),
                                    K("@spills", [-2.85, 0.0, 3.85], -24, look="cam"),
                                    K("end", [-2.5, 0.0, 3.8], -12, look="cam")]},
            "neighbor-b": {"at": [-0.55, 0.0, 4.55], "facing": 6, "look": "cam",
                           "keys": [K(0, [-0.55, 0.0, 5.0], 6, look="cam"),
                                    K("@spills", [-0.55, 0.0, 4.55], 6, look="cam"),
                                    K("end", [-0.4, 0.0, 4.35], 2, look="cam")]},
            "neighbor-c": {"at": [2.65, 0.0, 3.95], "facing": 26, "look": "cam"},
            "town-kid": {"at": [1.0, 0.0, 4.55], "facing": -12, "look": "cam"},
        },
        acts={"hero": [{"kind": "wave", "f": "@spills", "side": "l", "len": 24},
                       {"kind": "expr", "f": 0, "expr": "happy"}],
              "traveler": [{"kind": "hold", "f": 0, "item": "bread", "len": 80},
                           {"kind": "expr", "f": "@Everyone", "expr": "happy"},
                           {"kind": "nod", "f": "@bread", "len": 20}],
              "dad": [{"kind": "wave", "f": "@town", "len": 22}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "neighbor-a": [{"kind": "lift", "f": "@bread", "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "neighbor-b": [{"kind": "lift", "f": "@lanterns", "len": 26},
                             {"kind": "expr", "f": 0, "expr": "happy"},
                             {"kind": "bounce", "f": "@lanterns", "n": 1, "every": 14, "hop": 0.10}],
              "neighbor-c": [{"kind": "wave", "f": "@spills", "side": "r", "len": 22},
                             {"kind": "expr", "f": 0, "expr": "happy"}],
              "town-kid": [{"kind": "bounce", "f": "@spills", "n": 2, "every": 14, "hop": 0.18},
                           {"kind": "expr", "f": 0, "expr": "excited"}]},
        props=[held("bread", "hero"), held("bread", "traveler"), held("bread", "neighbor-a"),
               held("lantern", "neighbor-b"), held("bread", "neighbor-c"), held("lantern", "dad")],
        raw={"light": FEAST_L, "bells": bells([])},
        cam=dict(fov=64, fov_to=60, elevation=9, elevation_to=6, azimuth=-4, azimuth_to=4, min_d=8.6, headroom=0.20),
        sub_shots=[
            SUB("wide", P([0.4, 1.35, 3.6], 2.3, 0, w=5.4), 0, "@bread", -4, 2, 9, 6, 64, 60, 8.6, 0.20),
            SUB("high_angle", P([0.3, 1.45, 3.6], 2.3, 0, w=5.8), "@bread", "end", 6, -2, 12, 8, 62, 58, 8.8, 0.20, move="cut"),
        ])

    # 31 — she bites into the warm loaf and laughs for the first time
    f.shot("31", set_name=FE, scene=True,
        card="Close on the girl: she bites into the warm loaf, eyes brightening into her first laugh",
        subject="traveler", shot="medium", fit=False,
        figs={
            "traveler": {"at": [0.0, 0.0, 3.3], "facing": -8.0, "look": "cam"},
            "hero": {"at": [-1.25, 0.0, 3.55], "facing": 24.0, "look": "traveler"},
            "dad": {"at": [1.35, 0.0, 3.55], "facing": -24.0, "look": "traveler"},
        },
        acts={"traveler": [{"kind": "lift", "f": "@bites", "len": 24},
                           {"kind": "nod", "f": "@bites", "len": 18},
                           {"kind": "hold", "f": 0, "item": "bread", "len": 90},
                           {"kind": "expr", "f": 0, "expr": "worried"},
                           {"kind": "expr", "f": "@laughs", "expr": "excited"},
                           {"kind": "bounce", "f": "@laughs", "n": 2, "every": 12, "hop": 0.10},
                           {"kind": "armsUp", "f": "@first", "len": 20}],
              "hero": [{"kind": "expr", "f": "@laughs", "expr": "happy"}, {"kind": "nod", "f": "@laughs", "len": 18}],
              "dad": [{"kind": "expr", "f": "@laughs", "expr": "happy"}, {"kind": "bounce", "f": "@laughs", "n": 1, "every": 14, "hop": 0.08}]},
        props=[held("bread", "traveler")],
        raw={"light": FEAST_L, "tags": ["lead:traveler"]},
        cam=dict(fov=58, fov_to=52, elevation=6, elevation_to=4, azimuth=-8, azimuth_to=4, min_d=4.2, headroom=0.18),
        sub_shots=[
            SUB("medium", "traveler", 0, "@laughs", -8, 2, 6, 4, 58, 52, 4.2, 0.18),
            SUB("closeup", "traveler", "@laughs", "end", 6, -4, 5, 3, 52, 48, 3.6, 0.16, move="cut"),
        ])

    # 32 — she cradles the warm loaf in both arms and smiles
    f.shot("32", set_name=FE, scene=True,
        card="Close on the girl: she cradles the warm loaf against her chest and smiles softly",
        subject="traveler", shot="medium", fit=False,
        figs={
            "traveler": {"at": [0.0, 0.0, 3.3], "facing": 6.0, "look": "cam"},
            "hero": {"at": [-1.25, 0.0, 3.55], "facing": 24.0, "look": "traveler"},
            "dad": {"at": [1.35, 0.0, 3.55], "facing": -24.0, "look": "traveler"},
        },
        acts={"traveler": [{"kind": "hold", "f": "@cradles", "item": "bread", "len": 60},
                           {"kind": "palms", "f": "@arms", "len": 24},
                           {"kind": "expr", "f": 0, "expr": "happy_tears"},
                           {"kind": "headDrop", "f": "@smiles", "len": 18},
                           {"kind": "nod", "f": "@smiles", "len": 16}],
              "hero": [{"kind": "expr", "f": "@smiles", "expr": "happy"}],
              "dad": [{"kind": "expr", "f": "@smiles", "expr": "happy"}]},
        props=[held("bread", "traveler")],
        raw={"light": FEAST_L, "tags": ["lead:traveler"]},
        cam=dict(fov=56, fov_to=50, elevation=6, elevation_to=4, azimuth=10, azimuth_to=2, min_d=4.0, headroom=0.18),
        sub_shots=[
            SUB("medium", "traveler", 0, "@smiles", 10, 4, 6, 4, 56, 52, 4.0, 0.18),
            SUB("closeup", "traveler", "@smiles", "end", 2, -4, 5, 3, 50, 46, 3.4, 0.16, move="cut"),
        ])

    # 33 — now the gate never leaves anyone out in the cold
    f.shot("33", set_name=DA, scene=True,
        card="Golden dawn at the town gate: the kid, the girl and Dad stand together in the open gateway",
        subject=P([8.5, 1.45, -4.0], 2.7, 0, w=3.4), shot="wide", fit=False,
        figs={
            "hero": {"at": [8.05, 0.0, -3.55], "facing": -6.0, "look": "cam",
                     "keys": [K(0, [8.05, 0.0, -3.55], -6, look="cam"),
                              K("@gate", [8.05, 0.0, -3.55], -6, look="cam"),
                              K("@anyone", [7.62, 0.0, -3.22], -16, look="cam"),
                              K("end", [7.2, 0.0, -2.9], -24, look="cam")]},
            "traveler": {"at": [8.85, 0.0, -3.25], "facing": 10.0, "look": "cam"},
            "dad": {"at": [9.65, 0.0, -3.6], "facing": -14.0, "look": "cam"},
            "neighbor-b": {"at": [7.15, 0.0, -1.9], "facing": -14.0, "look": "cam"},
        },
        acts={"hero": [{"kind": "wave", "f": "@gate", "side": "l", "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "traveler": [{"kind": "expr", "f": 0, "expr": "happy"},
                           {"kind": "nod", "f": "@anyone", "len": 20},
                           {"kind": "wave", "f": "@anyone", "side": "r", "len": 20}],
              "dad": [{"kind": "wave", "f": "@gate", "len": 22}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "neighbor-b": [{"kind": "wave", "f": "@anyone", "len": 20},
                             {"kind": "expr", "f": 0, "expr": "happy"},
                             {"kind": "hold", "f": 0, "item": "bread", "len": 50}]},
        props=[held("bread", "neighbor-b")],
        raw={"light": DAWN_L, "bells": bells([])},
        cam=dict(fov=60, fov_to=56, elevation=6, elevation_to=4, azimuth=-4, azimuth_to=4, min_d=7.4, headroom=0.22),
        sub_shots=[
            SUB("wide", P([8.5, 1.45, -4.0], 2.7, 0, w=3.6), 0, "@anyone", -4, 4, 6, 4, 60, 56, 7.4, 0.22),
            SUB("medium", P([8.5, 1.3, -3.7], 2.4, 0, w=3.0), "@anyone", "end", 6, -2, 5, 3, 56, 52, 6.4, 0.20, move="cut"),
        ])

    # 34 — and the bell chimes every time someone comes home
    f.shot("34", set_name=DA, scene=True,
        card="Golden dawn ending: the great bell swings and chimes over the kid and the girl under the belfry",
        subject=P([-1.55, 3.25, -3.15], 5.6, 0, w=4.6), shot="wide", fit=False,
        figs={
            "hero": {"at": [-2.0, 0.0, -2.55], "facing": 8.0, "look": "cam"},
            "traveler": {"at": [-1.45, 0.0, -2.8], "facing": -10.0, "look": "cam"},
        },
        acts={"hero": [{"kind": "lookUp", "f": "@bell", "len": 22},
                       {"kind": "armsUp", "f": "@chimes", "len": 30},
                       {"kind": "bounce", "f": "@chimes", "n": 2, "every": 14, "hop": 0.14},
                       {"kind": "expr", "f": "@home", "expr": "happy"}],
              "traveler": [{"kind": "lookUp", "f": "@bell", "len": 22},
                           {"kind": "wave", "f": "@comes", "side": "l", "len": 24},
                           {"kind": "expr", "f": "@home", "expr": "happy_tears"},
                           {"kind": "nod", "f": "@home", "len": 20}]},
        raw={"light": DAWN_L, "bells": bells([6, 14, 22, 30, 38, 46, 54, 62, 70, 78, 86]),
             "blockProps": [rope_bp([(0, [3, 0, 2]), ("@chimes", [-5, 0, -4]), ("@comes", [4, 0, 3]), ("end", [0, 0, 0])])],
             "fadeBlack": [[0, 0.0], ["end-24", 0.0], ["end", 1.0]]},
        cam=dict(fov=60, fov_to=56, elevation=5, elevation_to=3, azimuth=-8, azimuth_to=4, min_d=9.2, headroom=0.22),
        sub_shots=[
            SUB("wide", P([-1.55, 3.25, -3.15], 5.6, 0, w=4.6), 0, "@home", -8, 2, 5, 3, 60, 56, 9.2, 0.22),
            SUB("three_quarter", P([-1.6, 2.95, -3.1], 4.6, 0, w=3.6), "@home", "end", 6, -2, 4, 2, 56, 52, 9.2, 0.20, move="cut"),
        ])

    f.write(proj_dir)
    for n in f._nudges:
        print("[nudge]", n)


def main() -> None:
    build(PROJ)
    import json
    ap = PROJ / "anim" / "autokey.json"
    spec = json.loads(ap.read_text(encoding="utf-8"))
    spec["maxCuts"] = 40
    ap.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")
    pj = PROJ / "anim" / "project.json"
    cfg = json.loads(pj.read_text(encoding="utf-8"))
    cfg.setdefault("direction", {})["maxCuts"] = 40
    pj.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
