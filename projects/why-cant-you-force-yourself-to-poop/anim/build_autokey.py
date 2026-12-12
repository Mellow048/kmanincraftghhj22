#!/usr/bin/env python3
"""Generate projects/why-cant-you-force-yourself-to-poop/anim/autokey.json (Explainer, seamless loop 01==14)."""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "autokey.json"


def build() -> dict:
    cast = {
        "hero": {"mob": "player", "skin": "wide/felint", "h": 1.8},
        "mod": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
    }

    toilet_idle = [{"at": [0.0, 0.0, 4.1], "facing": 0, "lid": [[0, 1]], "flush": []}]
    toilet_flush = [{"at": [0.0, 0.0, 4.1], "facing": 0, "lid": [[0, 1]], "flush": [[10, 0], [22, 1], [36, 0]]}]

    sign_bathroom = [{
        "at": [0.0, 2.2, 2.6],
        "facing": 0,
        "text": "SECURITY\nSYSTEM",
        "w": 2.0,
        "h": 0.9,
        "post": 0.0,
        "planks": "block/oak_planks",
        "lit": [[0, 0.9]],
    }]
    # Zone 2 wall is at z=1 (1.0..2.0), so signs at z=2.16 sit cleanly in front!
    sign_vault = [
        {"at": [14.5, 0.0, 2.16], "facing": 0, "text": "RECTUM\nSTORAGE", "w": 1.9, "h": 0.85, "post": 2.15, "planks": "block/oak_planks", "lit": [[0, 0.95]]},
        {"at": [18.5, 0.0, 2.16], "facing": 0, "text": "BRAIN", "w": 1.55, "h": 0.72, "post": 1.65, "planks": "block/quartz_block", "lit": [[0, 0.95]]},
    ]
    # Zone 3 wall is at z=4 (4.0..5.0), so signs at z=5.20 & y=2.55 sit cleanly above muscle arches!
    sign_gates = [
        {"at": [-18.5, 2.58, 5.20], "facing": 0, "text": "INNER\n(AUTO)", "w": 1.68, "h": 0.82, "post": 0.0, "planks": "block/oak_planks", "lit": [[0, 0.95]]},
        {"at": [-14.5, 2.58, 5.20], "facing": 0, "text": "OUTER\n(YOU)", "w": 1.68, "h": 0.82, "post": 0.0, "planks": "block/quartz_block", "lit": [[0, 0.95]]},
    ]

    vault_chest_open = [{"at": [14, 0, 3], "facing": "south", "open": [[4, 0], [18, 1], [68, 1], [82, 0]]}]
    vault_chest_ping = [{"at": [14, 0, 3], "facing": "south", "open": [[0, 1], [35, 0.4]]}]

    # Dual gate door configs at x=-19 (oak) and x=-15 (iron) — NO `hits` crack glitch!
    doors_both_shut = [
        {"at": [-19, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0]]},
        {"at": [-15, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0]]},
    ]
    doors_inner_opens = [
        {"at": [-19, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0], [22, 1]]},
        {"at": [-15, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0]]},
    ]
    doors_inner_open_outer_shut = [
        {"at": [-19, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 1]]},
        {"at": [-15, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0]]},
    ]
    doors_both_open = [
        {"at": [-19, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 1]]},
        {"at": [-15, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0], [24, 1]]},
    ]

    def muscle_pair(sq_in: list[list[float]], sq_out: list[list[float]]) -> list[dict]:
        return [
            {"at": [-18.5, 0.0, 5.06], "facing": 0, "w": 1.05, "h": 2.05, "squeeze": sq_in},
            {"at": [-14.5, 0.0, 5.06], "facing": 0, "w": 1.05, "h": 2.05, "squeeze": sq_out},
        ]

    shots = {
        # 01 COLD HOOK (== 14 LOOP): Felint sitting & straining on gleaming 3D Toilet! [UNTOUCHED]
        "01": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [0.0, 0.0, 4.2], "h": 2.0, "facing": 0, "min_d": 6.4}, "azimuth": -14, "azimuthTo": 12, "elevation": 10, "elevationTo": 6, "fov": 50, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "hero": {"at": [0.0, 0.0, 4.25], "facing": 0, "look": "cam"},
            },
            "acts": {
                "hero": [
                    {"kind": "sit", "f": 0, "len": 80, "ein": 1},
                    {"kind": "headGrab", "f": 8, "len": 36},
                    {"kind": "expr", "f": 6, "expr": "angry"},
                    {"kind": "badge", "f": "@poop", "len": 40, "badge": "?"},
                ],
            },
            "raw": {"toilets": toilet_idle, "signs": sign_bathroom},
            "compose": {"see": [{"id": "hero"}]},
        },
        # 02 Pushing with everything on toilet — NOTHING comes out! [UNTOUCHED]
        "02": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [0.0, 0.0, 4.2], "h": 2.0, "facing": 0, "min_d": 6.2}, "blend": 0.34, "azimuth": 12, "azimuthTo": -14, "elevation": 8, "elevationTo": 5, "fov": 48, "fovTo": 45, "headroom": 0.22},
            "figs": {
                "hero": {"at": [0.0, 0.0, 4.25], "facing": 0, "look": "cam"},
            },
            "acts": {
                "hero": [
                    {"kind": "sit", "f": 0, "len": 88, "ein": 1},
                    {"kind": "headGrab", "f": "@pushing", "len": 32},
                    {"kind": "shrug", "f": "@nothing", "len": 26},
                    {"kind": "expr", "f": "@nothing", "expr": "shock"},
                    {"kind": "badge", "f": "@nothing", "len": 36, "badge": "!"},
                ],
            },
            "raw": {"toilets": toilet_idle, "signs": sign_bathroom},
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}]},
        },
        # 03 Sterling enters beside toilet & SECURITY SYSTEM sign [UNTOUCHED]
        "03": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [0.5, 0.0, 4.6], "h": 2.1, "facing": 0, "min_d": 7.6}, "blend": 0.34, "azimuth": -10, "azimuthTo": 10, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-0.8, 0.0, 4.6], "facing": 35, "look": "mod"},
                "mod": {"walk": {"via": [[2.6, 0.0, 5.4], [1.6, 0.0, 4.8]], "start": 0, "speed": 0.08}, "facing": -25, "look": "cam"},
            },
            "acts": {
                "mod": [{"kind": "idea", "f": "@redstone", "len": 26}, {"kind": "expr", "f": "@security", "expr": "happy"}],
                "hero": [{"kind": "expr", "f": "@strict", "expr": "worried"}],
            },
            "raw": {"toilets": toilet_idle, "signs": sign_bathroom},
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"id": "mod", "f": [12, "end"]}]},
        },
        # 04 Zone 2 REBUILT: Stretchy Rectum Pouch + readable RECTUM STORAGE sign + 3D Voxel Brain (CUT 1 -> patch start 265)
        "04": {
            "set": "poop-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [15.5, 0.2, 3.8], "h": 2.4, "facing": 0, "min_d": 12.2}, "azimuth": -6, "azimuthTo": 2, "elevation": 10, "elevationTo": 7, "fov": 56, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "hero": {"at": [13.0, 0.0, 4.7], "facing": -125, "look": [14.5, 0.8, 3.5]},
                "mod": {"at": [17.4, 0.0, 4.7], "facing": 115, "look": [14.5, 0.8, 3.5]},
            },
            "acts": {
                "mod": [{"kind": "point", "f": "@storage", "target": [14.5, 0.9, 3.5], "len": 28}, {"kind": "expr", "f": "@rectum", "expr": "happy"}],
                "hero": [{"kind": "expr", "f": "@chest", "expr": "shock"}],
            },
            "raw": {
                "chests": vault_chest_open,
                "signs": sign_vault,
                "pouches": [{"at": [14.5, 0.0, 3.5], "facing": 0, "fill": [[0, 0.15], [40, 0.45]], "target": [18.5, 2.9, 2.8], "ping": [[0, 0.0]]}],
                "brains": [{"at": [18.5, 2.6, 2.8], "facing": 0, "scale": 1.35, "pulse": [[0, 0.15]], "alert": [[0, 0.0]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "mod", "f": [8, "end"]}]},
        },
        # 05 Rectum Pouch swells + golden nerve impulse zaps UP into glowing 3D Pink Brain!
        "05": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [15.6, 0.3, 3.6], "h": 2.6, "facing": 0, "min_d": 12.6}, "blend": 0.20, "azimuth": 2, "azimuthTo": -4, "elevation": 8, "elevationTo": 5, "fov": 56, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "hero": {"at": [13.5, 0.0, 4.7], "facing": -145, "look": [18.5, 2.9, 2.8]},
                "mod": {"at": [17.4, 0.0, 4.7], "facing": -150, "look": [18.5, 2.9, 2.8]},
            },
            "props": [{"id": "d-fill", "item": "dirt", "heldBy": "hero"}],
            "acts": {
                "hero": [{"kind": "place", "f": "@fills", "target": [14.5, 0.9, 3.5]}],
                "mod": [{"kind": "point", "f": "@brain", "target": [18.5, 2.9, 2.8], "len": 30}, {"kind": "expr", "f": "@brain", "expr": "excited"}, {"kind": "badge", "f": "@brain", "len": 40, "badge": "!"}],
            },
            "raw": {
                "chests": vault_chest_ping,
                "signs": sign_vault,
                "pouches": [{"at": [14.5, 0.0, 3.5], "facing": 0, "fill": [[0, 0.40], [34, 1.0]], "target": [18.5, 2.9, 2.8], "ping": [[12, 0.0], [48, 1.0]]}],
                "brains": [{"at": [18.5, 2.6, 2.8], "facing": 0, "scale": 1.38, "pulse": [[0, 0.15], [40, 1.0]], "alert": [[0, 0.0], [42, 1.0]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "mod", "f": [8, "end"]}]},
        },
        # 06 BRAIN YELLS TIME TO GO! -> Dynamic reveal of Muscular Sphincter Gates w/ Brain alert above!
        "06": {
            "set": "poop-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [-16.5, 0.3, 5.5], "h": 2.6, "facing": 0, "min_d": 13.6}, "azimuth": -6, "azimuthTo": 6, "elevation": 10, "elevationTo": 6, "fov": 58, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-18.9, 0.0, 6.1], "facing": -30, "look": "cam"},
                "mod": {"at": [-14.1, 0.0, 6.1], "facing": 135, "look": [-16.5, 1.5, 5.0]},
            },
            "acts": {
                "mod": [{"kind": "wave", "f": "@go", "len": 22}, {"kind": "point", "f": "@two", "target": [-16.5, 1.5, 5.0], "len": 26}],
                "hero": [{"kind": "expr", "f": "@doors", "expr": "shock"}],
            },
            "raw": {
                "doors": doors_both_shut,
                "signs": sign_gates,
                "muscleGates": muscle_pair([[0, 0.15]], [[0, 0.35]]),
                "brains": [{"at": [-16.5, 3.25, 5.18], "facing": 0, "scale": 0.92, "pulse": [[0, 0.9]], "alert": [[0, 1.0]]}],
            },
            "compose": {"see": [{"id": "hero"}, {"id": "mod"}]},
        },
        # 07 Muscular gates called sphincters — camera trucks smoothly as Muscle Rings flex & squeeze!
        "07": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-16.5, 0.1, 5.5], "h": 2.4, "facing": 0, "min_d": 13.4}, "blend": 0.30, "azimuth": 6, "azimuthTo": -6, "elevation": 8, "elevationTo": 5, "fov": 58, "fovTo": 54, "headroom": 0.22},
            "figs": {
                "mod": {"at": [-14.1, 0.0, 6.1], "facing": 25, "look": "cam"},
                "hero": {"at": [-18.9, 0.0, 6.1], "facing": -145, "look": [-18.5, 1.4, 5.0]},
            },
            "acts": {
                "mod": [{"kind": "talk", "f": "@gates", "len": 28}, {"kind": "expr", "f": "@rules", "expr": "worried"}],
                "hero": [{"kind": "point", "f": "@muscular", "target": [-18.5, 1.3, 5.0], "len": 26}],
            },
            "raw": {
                "doors": doors_both_shut,
                "signs": sign_gates,
                "muscleGates": muscle_pair([[0, 0.15], [30, 0.7], [60, 0.2]], [[0, 0.35], [35, 0.85], [70, 0.45]]),
            },
            "compose": {"open": False, "see": [{"id": "mod", "f": [10, "end"]}, {"id": "hero", "f": [10, "end"]}]},
        },
        # 08 PUSH-IN LEFT ON INNER (AUTO) GATE — muscle relaxes wide & Oak door swings open!
        "08": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-18.2, 0.0, 5.5], "h": 2.3, "facing": 0, "min_d": 10.8}, "blend": 0.32, "azimuth": -6, "azimuthTo": 6, "elevation": 7, "elevationTo": 4, "fov": 54, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-19.4, 0.0, 6.0], "facing": -135, "look": [-18.5, 1.2, 5.0]},
                "mod": {"at": [-16.6, 0.0, 6.1], "facing": 135, "look": [-18.5, 1.3, 5.0]},
            },
            "acts": {
                "mod": [{"kind": "point", "f": "@inner", "target": [-18.5, 1.4, 5.0], "len": 24}],
                "hero": [{"kind": "expr", "f": "@unlocks", "expr": "excited"}, {"kind": "badge", "f": "@unlocks", "len": 36, "badge": "!"}],
            },
            "raw": {
                "doors": doors_inner_opens,
                "signs": sign_gates,
                "muscleGates": muscle_pair([[0, 0.45], [24, 0.0]], [[0, 0.6]]),
                "brains": [{"at": [-18.5, 3.55, 5.18], "facing": 0, "scale": 0.72, "pulse": [[0, 0.8]], "alert": [[0, 0.9], [36, 0.2]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 09 FAST PAN RIGHT TO OUTER (YOU) IRON GATE — clamped tight crimson (NO piston/cobble crack glitch!)
        "09": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-14.7, 0.0, 5.5], "h": 2.3, "facing": 0, "min_d": 10.8}, "blend": 0.28, "azimuth": 6, "azimuthTo": -6, "elevation": 7, "elevationTo": 4, "fov": 54, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-16.1, 0.0, 6.0], "facing": -135, "look": [-14.5, 1.2, 5.0]},
                "mod": {"at": [-13.3, 0.0, 6.1], "facing": 135, "look": [-14.5, 1.2, 5.0]},
            },
            "props": [{"id": "lv1", "item": "lever", "heldBy": "hero"}],
            "acts": {
                "mod": [{"kind": "armsCrossed", "f": "@locked", "len": 28}],
                "hero": [{"kind": "knock", "f": "@locked", "target": [-14.5, 1.2, 5.0], "n": 2}, {"kind": "expr", "f": "@control", "expr": "worried"}],
            },
            "raw": {
                "doors": doors_inner_open_outer_shut,
                "signs": sign_gates,
                "muscleGates": muscle_pair([[0, 0.0]], [[0, 0.82]]),
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 10 PULL-BACK WIDE DIAGRAM: Both muscular gates must relax open together!
        "10": {
            "set": "poop-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [-16.5, 0.1, 5.5], "h": 2.4, "facing": 0, "min_d": 13.4}, "azimuth": -4, "azimuthTo": 4, "elevation": 9, "elevationTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-18.6, 0.0, 6.1], "facing": -25, "look": "mod"},
                "mod": {"at": [-14.4, 0.0, 6.1], "facing": 25, "look": "hero"},
            },
            "acts": {
                "mod": [{"kind": "talk", "f": "@both", "len": 26}, {"kind": "wave", "f": "@together", "len": 22}],
                "hero": [{"kind": "nod", "f": "@cleanly", "len": 18}],
            },
            "raw": {
                "doors": doors_inner_open_outer_shut,
                "signs": sign_gates,
                "muscleGates": muscle_pair([[0, 0.0]], [[0, 0.75], [40, 0.35], [75, 0.75]]),
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 11 TENSION PUSH-IN + RUMBLE: Straining clenches OUTER muscle sphincter BRIGHT CRIMSON SHUT!
        "11": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-14.7, 0.0, 5.5], "h": 2.2, "facing": 0, "min_d": 10.6}, "blend": 0.24, "azimuth": 4, "azimuthTo": -4, "elevation": 7, "elevationTo": 3, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "rumble": [[0, 0.015], [32, 0.055], [75, 0.02]],
            "figs": {
                "hero": {"at": [-16.0, 0.0, 6.0], "facing": -130, "look": [-14.5, 1.2, 5.0]},
                "mod": {"at": [-13.3, 0.0, 6.1], "facing": 135, "look": [-14.5, 1.2, 5.0]},
            },
            "acts": {
                "hero": [{"kind": "headGrab", "f": "@strain", "len": 30}, {"kind": "expr", "f": "@squeeze", "expr": "angry"}, {"kind": "badge", "f": "@shut", "len": 30, "badge": "!"}],
                "mod": [{"kind": "press", "f": "@clench", "target": [-14.5, 1.1, 5.0], "len": 24}],
            },
            "raw": {
                "doors": doors_inner_open_outer_shut,
                "signs": sign_gates,
                "muscleGates": muscle_pair([[0, 0.0]], [[0, 0.45], [36, 1.0]]),
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "mod", "f": [8, "end"]}]},
        },
        # 12 COMIC GAG: Runs/charges into bolted door -> knockback fall + speedlines while holding clench!
        "12": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-14.9, 0.0, 5.6], "h": 2.2, "facing": 0, "min_d": 11.4}, "blend": 0.22, "azimuth": -6, "azimuthTo": 4, "elevation": 8, "elevationTo": 5, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "speedlines": {"dir": "radial", "keys": [[0, 0.0], [16, 0.75], [46, 0.0]], "n": 24, "centre": [48, 48]},
            "shake": [{"f": 28, "amp": 0.14, "len": 10}],
            "figs": {
                "hero": {"walk": {"via": [[-16.8, 0.0, 6.2], [-14.8, 0.0, 5.5]], "start": 4, "speed": 0.12, "gait": "run"}, "facing": -145, "look": [-14.5, 1.2, 5.0]},
                "mod": {"at": [-13.1, 0.0, 6.1], "facing": 35, "look": "cam"},
            },
            "acts": {
                "hero": [
                    {"kind": "punch", "f": 24, "target": [-14.5, 1.2, 5.0], "n": 1},
                    {"kind": "fallBack", "f": 29, "facing": 20},
                    {"kind": "expr", "f": "@closed", "expr": "shock"},
                ],
                "mod": [{"kind": "bounce", "f": "@holding", "n": 3, "every": 8, "hop": 0.09},
                            {"kind": "expr", "f": "@holding", "expr": "excited"},
                            {"kind": "expr", "f": "@closed", "expr": "happy"}],
            },
            "raw": {
                "doors": doors_inner_open_outer_shut,
                "signs": sign_gates,
                "muscleGates": muscle_pair([[0, 0.0]], [[0, 1.0]]),
                "bursts": [{"f": 28, "at": [-14.5, 1.1, 5.2], "colors": ["#ff4757", "#ffffff"], "n": 12, "speed": 2.4}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "mod", "f": [8, "end"]}]},
        },
        # 13 RELIEF PULL-BACK: Breath relaxes crimson muscle gate -> BOTH security doors swing wide open!
        "13": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-16.5, 0.1, 5.5], "h": 2.4, "facing": 0, "min_d": 13.4}, "blend": 0.06, "azimuth": 4, "azimuthTo": -4, "elevation": 9, "elevationTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-18.6, 0.0, 6.1], "facing": -12, "look": "cam"},
                "mod": {"at": [-14.4, 0.0, 6.1], "facing": 15, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "sigh", "f": "@relax", "len": 22}, {"kind": "expr", "f": "@open", "expr": "happy"}, {"kind": "badge", "f": "@open", "len": 40, "badge": "heart"}],
                "mod": [{"kind": "thumbsUp", "f": "@open", "len": 28}],
            },
            "raw": {
                "doors": doors_both_open,
                "signs": sign_gates,
                "muscleGates": muscle_pair([[0, 0.0]], [[0, 0.9], [28, 0.0]]),
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 14 LOOP CLOSER (== 01 Toilet): Gleaming Bathroom Toilet flush [UNTOUCHED]
        "14": {
            "set": "poop-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [0.0, 0.0, 4.2], "h": 2.0, "facing": 0, "min_d": 6.4}, "azimuth": -14, "azimuthTo": -14, "elevation": 10, "elevationTo": 10, "fov": 50, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [0.0, 0.0, 4.25], "facing": 0, "look": "cam"},
            },
            "acts": {
                "hero": [
                    {"kind": "sit", "f": 0, "len": 78, "ein": 1},
                    {"kind": "thumbsUp", "f": "@smooth", "len": 26},
                    {"kind": "expr", "f": "@smooth", "expr": "happy"},
                ],
            },
            "raw": {"toilets": toilet_flush, "signs": sign_bathroom},
            "compose": {"see": [{"id": "hero"}]},
        },
    }

    out = {
        "continuous": True,
        "maxCuts": 7,
        "shader": "explainer-clean",
        "cameraStyle": "explainer",
        "captions": {"style": "clean-sans", "y": 0.59, "size": 1.0, "letterCase": "keep", "motion": "on-beat"},
        "cast": cast,
        "shots": shots,
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(shots)} shots)")
    return out


if __name__ == "__main__":
    build()
