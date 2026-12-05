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
    sign_vault = [
        {"at": [14.0, 0.0, 1.8], "facing": 0, "text": "STORAGE\n(RECTUM)", "w": 1.85, "h": 0.9, "post": 1.55, "planks": "block/oak_planks", "lit": [[0, 0.9]]},
        {"at": [18.5, 0.0, 1.8], "facing": 0, "text": "BRAIN\nALERT!", "w": 1.65, "h": 0.85, "post": 1.65, "planks": "block/quartz_block", "lit": [[0, 0.8]]},
    ]
    sign_gates = [
        {"at": [-18.5, 2.3, 4.4], "facing": 0, "text": "INNER\n(AUTO)", "w": 1.65, "h": 0.8, "post": 0.0, "planks": "block/oak_planks", "lit": [[0, 0.9]]},
        {"at": [-14.5, 2.3, 4.4], "facing": 0, "text": "OUTER\n(YOU)", "w": 1.65, "h": 0.8, "post": 0.0, "planks": "block/quartz_block", "lit": [[0, 0.9]]},
    ]

    vault_chest_open = [{"at": [14, 0, 3], "facing": "south", "open": [[4, 0], [18, 1], [68, 1], [82, 0]]}]
    vault_chest_ping = [{"at": [14, 0, 3], "facing": "south", "open": [[0, 1], [35, 0.4]]}]

    # Dual gate door configs at x=-19 (oak) and x=-15 (iron)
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
        {"at": [-15, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0]], "hits": [16, 28, 40]},
    ]
    doors_both_open = [
        {"at": [-19, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 1]]},
        {"at": [-15, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0], [24, 1]]},
    ]

    shots = {
        # 01 COLD HOOK (== 14 LOOP): Ridiculous opener — Felint sitting & straining on gleaming 3D Toilet!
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
        # 02 Pushing with everything on toilet — NOTHING comes out!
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
        # 03 Sterling enters beside sign: "Your body runs a strict redstone security system!"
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
        # 04 Zone 2 Rectum STORAGE chest (CUT 1)
        "04": {
            "set": "poop-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [15.4, 0.0, 4.2], "h": 2.1, "facing": 0, "min_d": 11.0}, "azimuth": -4, "azimuthTo": 2, "elevation": 10, "elevationTo": 8, "fov": 54, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "mod": {"at": [16.5, 0.0, 4.6], "facing": 125, "look": [14.5, 0.8, 3.2]},
                "hero": {"at": [14.2, 0.0, 4.6], "facing": -125, "look": [14.5, 0.8, 3.2]},
            },
            "acts": {
                "mod": [{"kind": "point", "f": "@storage", "target": [14.5, 0.8, 3.2], "len": 26}, {"kind": "expr", "f": "@rectum", "expr": "happy"}],
                "hero": [{"kind": "expr", "f": "@chest", "expr": "shock"}],
            },
            "raw": {"chests": vault_chest_open, "signs": sign_vault},
            "compose": {"open": False, "see": [{"id": "mod", "f": [10, "end"]}, {"id": "hero", "f": [10, "end"]}]},
        },
        # 05 Chest fills up (dirt block pops) & redstone signals flash ALL THE WAY to BRAIN lamp!
        "05": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [16.0, 0.0, 3.6], "h": 2.4, "facing": 0, "min_d": 11.6}, "blend": 0.20, "azimuth": 2, "azimuthTo": 6, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 54, "headroom": 0.22},
            "figs": {
                "mod": {"at": [16.5, 0.0, 4.6], "facing": -136, "look": [18.5, 3.5, 2.5]},
                "hero": {"at": [14.6, 0.0, 4.6], "facing": 175, "look": [14.5, 1.0, 3.2]},
            },
            "props": [{"id": "d-fill", "item": "dirt", "heldBy": "hero"}],
            "acts": {
                "hero": [{"kind": "place", "f": "@fills", "target": [14.5, 1.0, 3.2]}],
                "mod": [{"kind": "point", "f": "@brain", "target": [18.5, 3.2, 2.5], "len": 28}, {"kind": "badge", "f": "@brain", "len": 38, "badge": "!"}],
            },
            "raw": {
                "chests": vault_chest_ping,
                "signs": sign_vault,
                "waves": [{"cells": [
                    [14, 1, 3, "@fills"],
                    [16, 0, 2, "@pings-6"], [17, 1, 2, "@pings"],
                    [18, 2, 2, "@brain-4"], [18, 3, 2, "@brain"],
                ], "from": "air", "to": "poop-flash"}],
            },
            "compose": {"open": False, "see": [{"id": "mod", "f": [10, "end"]}, {"id": "hero", "f": [10, "end"]}, {"name": "lamp", "at": [18.5, 3.5, 3.08], "f": [12, "end"]}]},
        },
        # 06 BRAIN yells TIME TO GO! -> cut to Two Gates! (Zone 3 CUT 2)
        "06": {
            "set": "poop-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [-16.8, 0.0, 5.4], "h": 2.2, "facing": 0, "min_d": 10.6}, "azimuth": -6, "azimuthTo": 6, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-18.2, 0.0, 6.0], "facing": -20, "look": "cam"},
                "mod": {"at": [-15.4, 0.0, 6.0], "facing": 135, "look": [-16.8, 1.5, 4.4]},
            },
            "acts": {
                "mod": [{"kind": "wave", "f": "@go", "len": 22}, {"kind": "point", "f": "@two", "target": [-16.8, 1.5, 4.4], "len": 26}],
                "hero": [{"kind": "expr", "f": "@doors", "expr": "shock"}],
            },
            "raw": {"doors": doors_both_shut, "signs": sign_gates},
            "compose": {"see": [{"id": "hero"}, {"id": "mod"}]},
        },
        # 07 Muscular gates called sphincters — INNER (oak) & OUTER (iron) framed wide
        "07": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-16.8, 0.0, 5.4], "h": 2.2, "facing": 0, "min_d": 11.0}, "blend": 0.34, "azimuth": 4, "azimuthTo": -4, "elevation": 8, "elevationTo": 5, "fov": 56, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "mod": {"at": [-15.8, 0.0, 6.0], "facing": 15, "look": "cam"},
                "hero": {"at": [-18.0, 0.0, 6.0], "facing": -25, "look": [-18.5, 1.2, 4.4]},
            },
            "acts": {
                "mod": [{"kind": "talk", "f": "@gates", "len": 28}, {"kind": "expr", "f": "@rules", "expr": "worried"}],
            },
            "raw": {"doors": doors_both_shut, "signs": sign_gates},
            "compose": {"open": False, "see": [{"id": "mod", "f": [12, "end"]}, {"id": "hero", "f": [12, "end"]}]},
        },
        # 08 INNER door (LEFT oak door) swings OPEN automatically!
        "08": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-17.0, 0.0, 5.4], "h": 2.2, "facing": 0, "min_d": 10.6}, "blend": 0.32, "azimuth": -4, "azimuthTo": 6, "elevation": 8, "elevationTo": 5, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-18.2, 0.0, 6.0], "facing": -20, "look": [-18.5, 1.2, 4.4]},
                "mod": {"at": [-15.8, 0.0, 6.0], "facing": 120, "look": [-18.5, 1.4, 4.4]},
            },
            "acts": {
                "mod": [{"kind": "point", "f": "@inner", "target": [-18.5, 1.4, 4.4], "len": 24}],
                "hero": [{"kind": "expr", "f": "@unlocks", "expr": "excited"}, {"kind": "badge", "f": "@unlocks", "len": 36, "badge": "!"}],
            },
            "raw": {
                "doors": doors_inner_opens,
                "signs": sign_gates,
                "waves": [{"cells": [[-19, 3, 4, "@unlocks-4"]], "from": "air", "to": "poop-flash"}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 09 Meanwhile, OUTER iron door stays LOCKED TIGHT under your control!
        "09": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-15.8, 0.0, 5.4], "h": 2.2, "facing": 0, "min_d": 10.6}, "blend": 0.20, "azimuth": 4, "azimuthTo": -2, "elevation": 8, "elevationTo": 5, "fov": 54, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-16.6, 0.0, 5.8], "facing": -125, "look": [-14.5, 1.2, 4.5]},
                "mod": {"at": [-13.6, 0.0, 5.9], "facing": 35, "look": [-14.5, 1.2, 4.5]},
            },
            "props": [{"id": "lv1", "item": "lever", "heldBy": "hero"}],
            "acts": {
                "mod": [{"kind": "armsCrossed", "f": "@locked", "len": 28}],
                "hero": [{"kind": "knock", "f": "@locked", "target": [-14.5, 1.2, 4.5], "n": 2}],
            },
            "raw": {"doors": doors_inner_open_outer_shut, "signs": sign_gates},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 10 Both Minecraft doors MUST relax open together!
        "10": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-15.8, 0.0, 5.4], "h": 2.2, "facing": 0, "min_d": 11.2}, "blend": 0.16, "azimuth": -2, "azimuthTo": 4, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-16.8, 0.0, 6.0], "facing": -25, "look": "mod"},
                "mod": {"at": [-14.4, 0.0, 6.0], "facing": 25, "look": "hero"},
            },
            "acts": {
                "mod": [{"kind": "talk", "f": "@both", "len": 26}, {"kind": "wave", "f": "@together", "len": 22}],
                "hero": [{"kind": "nod", "f": "@cleanly", "len": 18}],
            },
            "raw": {"doors": doors_inner_open_outer_shut, "signs": sign_gates},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 11 Straining & squeezing hard accidentally clenches outer door shut!
        "11": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-15.6, 0.0, 5.4], "h": 2.2, "facing": 0, "min_d": 10.6}, "blend": 0.20, "azimuth": 4, "azimuthTo": -2, "elevation": 8, "elevationTo": 5, "fov": 54, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-16.6, 0.0, 5.8], "facing": -125, "look": [-14.5, 1.2, 4.5]},
                "mod": {"at": [-13.6, 0.0, 5.9], "facing": 145, "look": [-14.5, 1.2, 4.5]},
            },
            "acts": {
                "hero": [{"kind": "headGrab", "f": "@strain", "len": 26}, {"kind": "expr", "f": "@squeeze", "expr": "angry"}],
                "mod": [{"kind": "press", "f": "@clench", "target": [-14.5, 1.1, 4.5], "len": 24}],
            },
            "raw": {"doors": doors_inner_open_outer_shut, "signs": sign_gates},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 12 COMIC GAG: Trying to charge through a locked door WHILE HOLDING IT CLOSED yourself!
        "12": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-15.8, 0.0, 5.4], "h": 2.2, "facing": 0, "min_d": 10.6}, "blend": 0.20, "azimuth": -2, "azimuthTo": 2, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-16.6, 0.0, 5.8], "facing": -125, "look": [-14.5, 1.2, 4.5]},
                "mod": {"at": [-13.6, 0.0, 5.9], "facing": 145, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "punch", "f": "@charge", "target": [-14.5, 1.2, 4.5], "n": 3}, {"kind": "shrug", "f": "@closed", "len": 20}],
                "mod": [{"kind": "press", "f": "@holding", "target": [-14.5, 1.2, 4.5], "len": 26}, {"kind": "expr", "f": "@closed", "expr": "happy"}],
            },
            "raw": {"doors": doors_inner_open_outer_shut, "signs": sign_gates},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 13 Relax breath -> BOTH Security Doors swing WIDE OPEN! (Happy Relief!)
        "13": {
            "set": "poop-main",
            "cam": {"shot": "wide", "subject": {"at": [-15.8, 0.0, 5.4], "h": 2.2, "facing": 0, "min_d": 11.2}, "blend": 0.16, "azimuth": 2, "azimuthTo": -4, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-16.8, 0.0, 6.0], "facing": -10, "look": "cam"},
                "mod": {"at": [-14.4, 0.0, 6.0], "facing": 15, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "sigh", "f": "@relax", "len": 22}, {"kind": "expr", "f": "@open", "expr": "happy"}, {"kind": "badge", "f": "@open", "len": 40, "badge": "heart"}],
                "mod": [{"kind": "thumbsUp", "f": "@open", "len": 28}],
            },
            "raw": {"doors": doors_both_open, "signs": sign_gates},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 14 LOOP CLOSER (== 01 Toilet): Back on gleaming Bathroom Toilet flush + happy relief ending "...and that is" -> 01!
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
