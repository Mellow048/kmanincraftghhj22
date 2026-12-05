#!/usr/bin/env python3
"""Generate projects/the-player-who-boxed-everyone-in/anim/autokey.json — narration-locked & 0 FAIL."""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "autokey.json"


def build() -> dict:
    cast = {
        "hero": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
        "owner": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
        "mom": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
        "kai": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
        "f2": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
        "f3": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
        "bully": {"mob": "player", "skin": "wide/server_bully", "h": 1.8},
        "griefer": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
        "sk1": {"mob": "skeleton", "h": 1.99},
        "sk2": {"mob": "skeleton", "h": 1.99},
        "sk3": {"mob": "skeleton", "h": 1.99},
        "zb1": {"mob": "zombie", "h": 1.95},
    }

    quarry_chest = [{"at": [-13, 0, 5], "facing": "south"}]
    quarry_chest_open = [{"at": [-13, 0, 5], "facing": "south", "open": [[4, 0], [16, 1], [62, 1], [76, 0]]}]
    dusk_chest_open = [{"at": [-1, 0, -19], "facing": "south", "open": [[4, 0], [16, 1], [66, 1], [80, 0]]}]
    trail_chest = [{"at": [-1, 0, -19], "facing": "south"}]
    clue_chest_open = [{"at": [-20, 0, -15], "facing": "south", "open": [[4, 0], [18, 1], [72, 1], [86, 0]]}]
    clue_chest = [{"at": [-20, 0, -15], "facing": "south"}]

    # Giant oak troll sign placed cleanly center plaza facing south (+z) camera
    troll_sign_place = [{
        "at": [0.4, 0.0, 2.2],
        "facing": 0,
        "text": "FINN =\nTROLL!",
        "w": 2.35,
        "h": 1.1,
        "post": 1.3,
        "appear": 10,
        "planks": "block/oak_planks",
        "lit": [[10, 0.75], [28, 1.0]],
    }]
    troll_sign_lit = [{
        "at": [0.4, 0.0, 2.2],
        "facing": 0,
        "text": "FINN =\nTROLL!",
        "w": 2.35,
        "h": 1.1,
        "post": 1.3,
        "planks": "block/oak_planks",
        "lit": [[0, 0.95]],
    }]

    fort_sign = [{
        "at": [-0.2, 0.0, 27.6],
        "facing": 180,
        "text": "FINN'S\nSAFE FORT",
        "w": 1.9,
        "h": 0.9,
        "post": 1.85,
        "lit": [[0, 0.45], [35, 1.0]],
    }]
    fort_sign_hi = [{
        "at": [1.55, 0.0, 27.6],
        "facing": 180,
        "text": "FINN'S\nSAFE FORT",
        "w": 1.9,
        "h": 0.9,
        "post": 1.8,
        "lit": [[0, 0.7], [25, 1.0]],
    }]

    # IRL workstation on desk top [-1..2, y=1.0, z=-4]: glowing Minecraft PC monitor, broken missing-key keyboard, clicking mouse
    pc_desk = [{
        "at": [0.45, 1.0, -3.5],
        "facing": 0,
        "brokenKeys": True,
        "screen": "mc",
        "click": [],
    }]
    pc_desk_click = [{
        "at": [0.45, 1.0, -3.5],
        "facing": 0,
        "brokenKeys": True,
        "screen": "mc",
        "click": [[4, 0], [10, 1], [15, 0], ["@mouse-3", 0], ["@mouse", 1], ["@mouse+5", 0], ["@mouse+11", 1], ["@mouse+16", 0]],
    }]

    cabin_fires = [{
        "cells": [[15, 3, 5, 0], [17, 3, 6, 4], [19, 3, 5, 8], [16, 2, 7, 12], [18, 2, 8, 16]],
        "f0": 0,
        "f1": 16,
        "smoke": True,
        "light": 1.2,
    }]

    shots = {
        # ---------------- HOOK (01..04, smp-day: Zone 1 Quarry Chest -> Zone 2 Plaza) ----------------
        "01": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": {"at": [-12.2, 1.1, 6.4], "h": 2.3, "facing": 0, "min_d": 8.4}, "azimuth": -10, "azimuthTo": 12, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "kai": {"at": [-13.1, 0.0, 6.2], "facing": 15, "look": "hero"},
                "hero": {"walk": {"via": [[-11.0, 0.0, 7.2], [-11.8, 0.0, 6.4]], "start": 0, "speed": 0.05}, "facing": 55, "look": "kai"},
            },
            "props": [{"id": "d1", "item": "dirt", "heldBy": "hero"}],
            "acts": {
                "hero": [
                    {"kind": "place", "f": 10, "target": [-15.0, 1.0, 5.5]},
                    {"kind": "place", "f": "@boxing", "target": [-11.0, 1.2, 5.5]},
                    {"kind": "place", "f": "@walls", "target": [-13.0, 1.4, 4.5]},
                    {"kind": "expr", "f": "@dirt", "expr": "worried"},
                ],
                "kai": [
                    {"kind": "expr", "f": "@teammates", "expr": "shock"},
                    {"kind": "doubleTake", "f": "@dirt"},
                ],
            },
            "raw": {
                "chests": quarry_chest,
                "waves": [{"cells": [
                    [-15, 0, 5, 10], [-15, 0, 6, 15], [-15, 0, 7, 20],
                    [-11, 0, 5, 25], [-11, 0, 6, 30], [-11, 0, 7, 35],
                    [-14, 0, 4, 40], [-13, 0, 4, 45], [-12, 0, 4, 50],
                    [-15, 1, 5, 55], [-11, 1, 5, 60], [-14, 1, 4, 65], [-12, 1, 4, 70],
                ], "from": "air", "to": "smp-builds"}],
                "chatHud": {"lines": [{"f": 18, "sender": "Kai", "senderColor": "#55ff55", "text": "STOP BOXING ME IN!!"}]},
            },
            "compose": {"see": [{"id": "hero"}, {"id": "kai"}]},
        },
        "02": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": {"at": [-12.5, 1.1, 6.0], "h": 2.3, "facing": 0, "min_d": 7.2}, "blend": 0.34, "azimuth": 12, "azimuthTo": -10, "elevation": 10, "elevationTo": 6, "fov": 50, "fovTo": 45, "headroom": 0.24},
            "figs": {
                "kai": {"at": [-13.1, 0.0, 6.0], "facing": 135, "look": [-13.0, 0.6, 5.0]},
                "hero": {"at": [-11.6, 0.0, 6.5], "facing": 60, "look": "kai"},
            },
            "props": [{"id": "d2", "item": "dirt", "heldBy": "hero"}],
            "acts": {
                "kai": [{"kind": "tap", "f": 8, "target": [-13.0, 0.8, 5.1], "len": 22}, {"kind": "expr", "f": "@dropped", "expr": "angry"}],
                "hero": [{"kind": "place", "f": "@dropped", "target": [-13.0, 2.0, 5.5]}, {"kind": "place", "f": "@around", "target": [-15.0, 2.0, 5.5]}, {"kind": "expr", "f": "@Finn", "expr": "worried"}],
            },
            "raw": {
                "chests": quarry_chest_open,
                "waves": [{"cells": [
                    [-15, 0, 4, 0], [-15, 0, 5, 0], [-15, 0, 6, 0], [-15, 0, 7, 0],
                    [-11, 0, 4, 0], [-11, 0, 5, 0], [-11, 0, 6, 0], [-11, 0, 7, 0],
                    [-14, 0, 4, 0], [-13, 0, 4, 0], [-12, 0, 4, 0],
                    [-15, 1, 5, 0], [-11, 1, 5, 0], [-14, 1, 4, 0], [-12, 1, 4, 0],
                    [-15, 1, 6, 18], [-15, 1, 7, 24], [-11, 1, 6, 30], [-11, 1, 7, 36],
                    [-15, 2, 4, 42], [-14, 2, 4, 46], [-13, 2, 4, 50], [-12, 2, 4, 54], [-11, 2, 4, 58],
                    [-15, 2, 5, 62], [-11, 2, 5, 66],
                ], "from": "air", "to": "smp-builds"}],
            },
            "compose": {"open": False, "see": [{"id": "kai", "f": [12, "end"]}, {"id": "hero", "f": [12, "end"]}]},
        },
        "03": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": {"at": [-0.2, 1.1, 3.2], "h": 2.3, "facing": 0, "min_d": 8.0}, "blend": 0.42, "azimuth": -14, "azimuthTo": 14, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 48, "headroom": 0.24},
            "figs": {
                "bully": {"at": [-1.8, 0.0, 2.8], "facing": -20, "look": "hero"},
                "griefer": {"at": [0.8, 0.0, 2.6], "facing": 25, "look": "hero"},
                "f2": {"at": [-0.4, 0.0, 3.8], "facing": -10, "look": "cam"},
                "f3": {"at": [2.2, 0.0, 3.4], "facing": 35, "look": "hero"},
                "hero": {"at": [-3.4, 0.0, 4.4], "facing": -55, "look": "bully"},
            },
            "acts": {
                "bully": [{"kind": "talk", "f": "@called", "len": 28}, {"kind": "point", "f": "@troll", "target": [-3.4, 1.3, 4.4], "len": 20}],
                "griefer": [{"kind": "expr", "f": "@biggest", "expr": "angry"}, {"kind": "point", "f": "@troll", "target": [-3.4, 1.3, 4.4], "len": 22}],
                "f2": [{"kind": "expr", "f": "@whole", "expr": "happy"}, {"kind": "talk", "f": "@server", "len": 20}],
            },
            "raw": {
                "chatHud": {"lines": [
                    {"f": 8, "sender": "Rex", "senderColor": "#ff5555", "text": "BIGGEST TROLL ON THE SERVER"},
                    {"f": 26, "sender": "Vex", "text": "ban finn lol"},
                ]},
                "tags": ["exit:bully@0-10", "exit:hero@0-12"],
            },
            "compose": {"open": False, "see": [{"id": "bully", "f": [16, "end"]}, {"id": "griefer", "f": [16, "end"]}]},
        },
        "04": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": {"at": [1.8, 1.3, 1.4], "h": 2.4, "facing": 0, "min_d": 8.4}, "blend": 0.34, "azimuth": 10, "azimuthTo": -10, "elevation": 6, "elevationTo": 2, "fov": 56, "fovTo": 50, "headroom": 0.28},
            "figs": {
                "owner": {"at": [1.8, 0.0, 2.0], "facing": 10, "look": "cam"},
                "kai": {"at": [3.0, 0.0, 1.6], "facing": 150, "look": [3.5, 2.0, -2.0]},
                "f2": {"at": [0.8, 0.0, 1.8], "facing": -15, "look": [2.5, 2.0, -2.0]},
            },
            "props": [
                {"id": "ob1", "item": "oak_planks", "heldBy": "kai"},
                {"id": "au1", "item": "gold_block", "heldBy": "owner"},
            ],
            "acts": {
                "owner": [
                    {"kind": "expr", "f": "@owner", "expr": "worried"},
                    {"kind": "badge", "f": "@why", "len": 34, "badge": "?"},
                    {"kind": "expr", "f": "@fortress", "expr": "happy"},
                ],
                "kai": [{"kind": "place", "f": "@built", "target": [3.5, 2.0, -2.0]}],
            },
            "raw": {
                "waves": [{"cells": [
                    [1, 0, -2, "@built-8"], [2, 0, -2, "@built-6"], [3, 0, -2, "@built-4"], [4, 0, -2, "@built-2"], [5, 0, -2, "@built"],
                    [1, 1, -2, "@built+3"], [2, 1, -2, "@built+6"], [3, 1, -2, "@built+9"], [4, 1, -2, "@built+12"], [5, 1, -2, "@built+15"],
                    [1, 2, -2, "@built+18"], [3, 2, -2, "@built+21"], [5, 2, -2, "@built+24"],
                    [1, 0, -3, "@built-6"], [1, 1, -3, "@built+4"], [1, 2, -3, "@built+12"], [1, 3, -3, "@built+18"],
                    [5, 0, -3, "@built-4"], [5, 1, -3, "@built+6"], [5, 2, -3, "@built+14"], [5, 3, -3, "@built+20"],
                ], "from": "air", "to": "smp-builds"}],
                "tags": ["exit:owner@0-10"],
            },
            "compose": {"open": False, "see": [{"id": "owner", "f": [12, "end"]}, {"id": "f2", "f": [14, "end"]}]},
        },
        # ---------------- DUSK CHEST TRAP & TOWN MOCKERY (05..08, CUT 1 & CUT 2) ----------------
        "05": {
            "set": "smp-dusk",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": {"at": [-0.2, 1.1, -17.6], "h": 2.3, "facing": 0, "min_d": 8.8}, "azimuth": -10, "azimuthTo": 14, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 52, "headroom": 0.24},
            "figs": {
                "kai": {"walk": {"via": [[-2.0, 0.0, -16.8], [-1.5, 0.0, -17.8]], "start": 0, "speed": 0.06}, "facing": 145, "look": [-1.0, 0.7, -19.0]},
                "hero": {"at": [1.6, 0.0, -17.2], "facing": 75, "look": "kai"},
            },
            "props": [{"id": "d3", "item": "dirt", "heldBy": "hero"}],
            "acts": {
                "kai": [{"kind": "tap", "f": "@checked", "target": [-1.0, 0.8, -18.8], "len": 20}, {"kind": "expr", "f": "@trapped", "expr": "shock"}, {"kind": "doubleTake", "f": "@mud"}],
                "hero": [{"kind": "place", "f": "@trapped", "target": [-0.5, 1.2, -18.0]}, {"kind": "place", "f": "@mud", "target": [-1.5, 2.0, -18.0]}],
            },
            "raw": {
                "chests": dusk_chest_open,
                "waves": [{"cells": [
                    [-3, 0, -20, "@trapped-6"], [-3, 1, -20, "@trapped-2"], [0, 0, -20, "@trapped+2"], [0, 1, -20, "@trapped+6"],
                    [-3, 0, -19, "@mud-8"], [-3, 1, -19, "@mud-5"], [0, 0, -19, "@mud-2"], [0, 1, -19, "@mud+1"],
                    [-3, 0, -18, "@mud+4"], [-3, 1, -18, "@mud+7"], [0, 0, -18, "@mud+10"], [0, 1, -18, "@mud+13"],
                    [-2, 2, -19, "@box-4"], [-1, 2, -19, "@box"], [0, 2, -19, "@box+4"],
                ], "from": "air", "to": "smp-builds"}],
                "chatHud": {"lines": [{"f": "@mud", "sender": "Kai", "senderColor": "#55ff55", "text": "locked me in a mud box!!"}]},
            },
            "compose": {"open": False, "see": [{"id": "kai", "f": [12, "end"]}, {"id": "hero", "f": [12, "end"]}]},
        },
        "06": {
            "set": "smp-day",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": {"at": [0.2, 1.2, 2.4], "h": 2.4, "facing": 0, "min_d": 8.6}, "azimuth": -12, "azimuthTo": 12, "elevation": 8, "elevationTo": 5, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "bully": {"walk": {"via": [[-1.6, 0.0, 3.2], [-1.0, 0.0, 2.6]], "start": 0, "speed": 0.08}, "facing": -45, "look": [0.4, 1.4, 2.2]},
                "f2": {"at": [1.8, 0.0, 2.6], "facing": 45, "look": [0.4, 1.4, 2.2]},
            },
            "props": [{"id": "os1", "item": "oak_sign", "heldBy": "bully"}],
            "acts": {
                "bully": [{"kind": "place", "f": 10, "target": [0.4, 1.4, 2.2]}, {"kind": "point", "f": "@oak", "target": [0.4, 1.5, 2.2], "len": 26}, {"kind": "expr", "f": "@sign", "expr": "happy"}],
                "f2": [{"kind": "expr", "f": "@giant", "expr": "happy"}, {"kind": "talk", "f": "@plaza", "len": 24}],
            },
            "raw": {"signs": troll_sign_place, "tags": ["exit:bully@0-10"]},
            "compose": {"open": False, "see": [{"id": "bully", "f": [12, "end"]}, {"name": "sign", "at": [0.4, 1.5, 2.2], "f": [14, "end"]}]},
        },
        "07": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": {"at": [-0.2, 1.2, 3.8], "h": 2.3, "facing": 0, "min_d": 9.0}, "blend": 0.36, "azimuth": 10, "azimuthTo": -10, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-1.5, 0.0, 4.8], "facing": -25, "look": "f2"},
                "f2": {"walk": {"via": [[2.2, 0.0, 4.2], [1.2, 0.0, 3.8]], "start": 0, "speed": 0.08}, "facing": 65, "look": "hero"},
                "kai": {"walk": {"via": [[1.6, 0.0, 5.2], [0.8, 0.0, 5.0]], "start": 6, "speed": 0.08}, "facing": 65, "look": "hero"},
                "bully": {"at": [2.2, 0.0, 3.0], "facing": 55, "look": [0.4, 1.8, 2.2]},
            },
            "acts": {
                "f2": [{"kind": "point", "f": "@pointing", "target": [-1.5, 1.3, 4.8], "len": 26}, {"kind": "expr", "f": "@laughing", "expr": "happy"}],
                "kai": [{"kind": "point", "f": "@laughing", "target": [-1.5, 1.3, 4.8], "len": 24}, {"kind": "expr", "f": "@laughing", "expr": "happy"}],
                "bully": [{"kind": "talk", "f": "@chat", "len": 24}],
                "hero": [{"kind": "expr", "f": "@pointing", "expr": "sad"}],
            },
            "raw": {
                "signs": troll_sign_lit,
                "chatHud": {"lines": [{"f": 8, "sender": "Vex", "text": "troll lol look at Finn"}, {"f": 24, "sender": "Rex", "senderColor": "#ff5555", "text": "ban finn"}]},
                "tags": ["exit:f2@0-12", "exit:hero@0-10"],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"name": "sign", "at": [0.4, 2.25, 2.2], "f": [12, "end"]}]},
        },
        "08": {
            "set": "smp-day",
            "cam": {"shot": "medium", "subject": "hero", "size": "wide", "sizeTo": "full", "blend": 0.34, "azimuth": 34, "azimuthTo": 14, "elevation": 6, "elevationTo": 2, "fov": 50, "fovTo": 46, "headroom": 0.24},
            "figs": {
                "hero": {"walk": {"via": [[-1.8, 0.0, 3.2], [-1.8, 0.0, 3.2], [-3.8, 0.0, 5.8]], "start": "@walked", "speed": 0.09}, "facing": -45, "look": "cam"},
                "bully": {"at": [2.2, 0.0, 3.0], "facing": 55},
            },
            "acts": {
                "hero": [
                    {"kind": "expr", "f": 4, "expr": "sad"},
                    {"kind": "crouch", "f": "@crouched", "len": 34, "n": 2},
                    {"kind": "headDrop", "f": "@walked", "len": 16},
                ],
            },
            "raw": {"signs": troll_sign_lit},
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}]},
        },
        # ---------------- IRL DARK BEDROOM REVEAL w/ 3D PC WORKSTATION (09..12, irl-room, CUT 3) ----------------
        "09": {
            "set": "irl-room",
            "cut": True,
            "cam": {"shot": "medium", "subject": {"at": [-0.3, 1.1, -2.5], "h": 2.0, "facing": 40, "min_d": 4.2}, "azimuth": 16, "azimuthTo": -8, "elevation": 8, "elevationTo": 4, "fov": 48, "fovTo": 44, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-0.4, 0.0, -2.4], "facing": -145, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": "@trolling", "len": 20}],
            },
            "raw": {"shader": "server-shaders-night", "computers": pc_desk},
            "compose": {"see": [{"id": "hero"}]},
        },
        "10": {
            "set": "irl-room",
            "cam": {"shot": "two_shot", "subject": {"at": [0.0, 1.15, -3.0], "h": 2.0, "facing": 36, "min_d": 5.2}, "blend": 0.40, "azimuth": 12, "azimuthTo": 22, "elevation": 16, "elevationTo": 12, "fov": 54, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-0.65, 0.0, -2.5], "facing": -135, "look": [0.45, 1.35, -3.55]},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@dark", "expr": "sad"}],
            },
            "raw": {"shader": "server-shaders-night", "computers": pc_desk},
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"name": "pc", "at": [0.55, 1.35, -3.4], "f": [12, "end"]}]},
        },
        "11": {
            "set": "irl-room",
            "cam": {"shot": "two_shot", "subject": {"at": [-0.05, 1.10, -2.95], "h": 1.9, "facing": 32, "min_d": 4.8}, "blend": 0.36, "azimuth": 16, "azimuthTo": 26, "elevation": 20, "elevationTo": 14, "fov": 54, "fovTo": 48, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-0.65, 0.0, -2.5], "facing": -135, "look": [0.35, 1.05, -3.26]},
            },
            "acts": {
                "hero": [{"kind": "tap", "f": "@keys", "target": [0.32, 1.05, -3.26], "len": 28}, {"kind": "shrug", "f": "@chat", "len": 20}],
            },
            "raw": {
                "shader": "server-shaders-night",
                "computers": pc_desk,
                "chatHud": {"lines": [{"f": 16, "text": "    _   _   ?", "color": "#ff6666", "typeLen": 26}]},
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"name": "keyboard", "at": [0.32, 1.06, -3.22], "f": [12, "end"]}]},
        },
        "12": {
            "set": "irl-room",
            "cam": {"shot": "two_shot", "subject": {"at": [0.35, 1.15, -2.5], "h": 2.1, "facing": 24, "min_d": 5.8}, "blend": 0.38, "azimuth": 14, "azimuthTo": -6, "elevation": 14, "elevationTo": 10, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-0.55, 0.0, -2.45], "facing": -125, "look": [0.8, 1.05, -3.25]},
                "mom": {"walk": {"via": [[2.4, 0.0, -1.6], [1.4, 0.0, -2.1]], "start": 0, "speed": 0.08}, "facing": 65, "look": "hero"},
            },
            "acts": {
                "mom": [{"kind": "expr", "f": "@mom", "expr": "worried"}, {"kind": "nod", "f": "@mom+6", "len": 16}],
                "hero": [{"kind": "tap", "f": "@click", "target": [0.80, 1.05, -3.25], "len": 24}, {"kind": "expr", "f": "@click", "expr": "sad"}],
            },
            "raw": {"shader": "server-shaders-night", "computers": pc_desk_click, "tags": ["exit:mom@0-8", "exit:hero@0-8"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"id": "mom", "f": [14, "end"]}]},
        },
        # ---------------- NIGHT MONSTER AMBUSH & SHIELD SAVE (13..15, smp-dusk, CUT 4 & CUT 5) ----------------
        "13": {
            "set": "smp-dusk",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": {"at": [-0.3, 1.1, -17.2], "h": 2.4, "facing": 0, "min_d": 8.6}, "azimuth": -12, "azimuthTo": 12, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "kai": {"at": [-2.2, 0.0, -17.6], "facing": 135, "look": [-1.0, 0.8, -19.0]},
                "sk1": {"walk": {"via": [[1.6, 0.0, -16.4], [0.9, 0.0, -16.8]], "start": 0, "speed": 0.06}, "facing": 95, "look": "kai"},
                "sk2": {"walk": {"via": [[3.2, 0.0, -17.6], [2.4, 0.0, -17.8]], "start": 4, "speed": 0.06}, "facing": 95, "look": "kai"},
                "zb1": {"walk": {"via": [[3.4, 0.0, -15.8], [2.4, 0.0, -16.0]], "start": 8, "speed": 0.06}, "facing": 95, "look": "kai"},
            },
            "acts": {
                "kai": [{"kind": "tap", "f": 10, "target": [-1.0, 0.8, -18.8], "len": 20}, {"kind": "expr", "f": "@behind", "expr": "shock"}],
                "sk1": [{"kind": "expr", "f": "@sneaking", "expr": "angry"}],
                "zb1": [{"kind": "bump", "f": "@sunset", "target": [-2.0, 1.2, -17.2]}],
            },
            "raw": {"shader": "server-shaders-night", "chests": dusk_chest_open, "tags": ["exit:zb1@0-12"]},
            "compose": {"open": False, "see": [{"id": "kai", "f": [12, "end"]}, {"id": "sk1", "f": [12, "end"]}]},
        },
        "14": {
            "set": "smp-dusk",
            "cam": {"shot": "two_shot", "subject": {"at": [-0.3, 1.1, -17.0], "h": 2.4, "facing": 0, "min_d": 8.8}, "blend": 0.36, "azimuth": 10, "azimuthTo": -12, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "kai": {"at": [-2.2, 0.0, -17.6], "facing": -75, "look": "hero"},
                "hero": {"walk": {"via": [[-3.6, 0.0, -15.4], [-1.3, 0.0, -16.4]], "start": 0, "speed": 0.14}, "facing": -75, "look": [0.0, 1.2, -17.5]},
                "sk1": {"at": [1.3, 0.0, -17.0], "facing": 95},
                "sk2": {"at": [2.4, 0.0, -17.8], "facing": 95},
                "zb1": {"at": [1.6, 0.0, -15.8], "facing": 95},
            },
            "props": [{"id": "d4", "item": "dirt", "heldBy": "hero"}],
            "acts": {
                "hero": [{"kind": "place", "f": "@threw", "target": [0.0, 1.2, -17.5]}, {"kind": "place", "f": "@walls", "target": [0.0, 1.6, -16.5]}, {"kind": "expr", "f": "@friends", "expr": "worried"}],
                "zb1": [{"kind": "bump", "f": "@walls", "target": [0.4, 1.2, -16.5]}],
            },
            "raw": {
                "shader": "server-shaders-night",
                "chests": trail_chest,
                "waves": [{"cells": [
                    [0, 0, -19, 14], [0, 0, -18, 18], [0, 0, -17, 22], [0, 0, -16, 26],
                    [0, 1, -19, 30], [0, 1, -18, 34], [0, 1, -17, 38], [0, 1, -16, 42],
                ], "from": "air", "to": "smp-builds"}],
                "tags": ["exit:hero@0-18"],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [18, "end"]}, {"id": "kai", "f": [12, "end"]}]},
        },
        "15": {
            "set": "smp-dusk",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": {"at": [11.6, 1.2, 6.6], "h": 2.3, "facing": 0, "min_d": 8.4}, "azimuth": -12, "azimuthTo": 6, "elevation": 8, "elevationTo": 5, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "griefer": {"walk": {"via": [[9.6, 0.0, 6.6], [11.0, 0.0, 6.6]], "start": 0, "speed": 0.08}, "facing": -45, "look": [14.0, 1.4, 6.5]},
                "bully": {"walk": {"via": [[11.8, 0.0, 6.6], [12.8, 0.0, 6.6]], "start": 0, "speed": 0.08}, "facing": -45, "look": [14.0, 1.4, 6.5]},
            },
            "acts": {
                "bully": [{"kind": "expr", "f": "@bullies", "expr": "angry"}],
                "griefer": [{"kind": "expr", "f": "@flint", "expr": "angry"}, {"kind": "swing", "f": "@steel", "target": [14.0, 1.2, 5.8]}],
            },
            "props": [
                {"id": "flint1", "item": "flint_and_steel", "heldBy": "griefer"},
                {"id": "flint2", "item": "flint_and_steel", "heldBy": "bully"},
            ],
            "raw": {"shader": "server-shaders-night", "tags": ["exit:griefer@0-14", "exit:bully@0-14"]},
            "compose": {"open": False, "see": [{"id": "bully", "f": [12, "end"]}, {"id": "griefer", "f": [12, "end"]}]},
        },
        # ---------------- CABIN BURNED W/ FIRES & FINN LOGS OFF (16..18, smp-after, CUT 6) ----------------
        "16": {
            "set": "smp-after",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [13.8, 0.0, 6.2], "h": 2.3, "facing": 0, "min_d": 10.6}, "azimuth": -10, "azimuthTo": -2, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 52, "headroom": 0.24},
            "figs": {
                "bully": {"at": [12.2, 0.0, 7.6], "facing": 25, "look": "cam"},
                "griefer": {"at": [13.2, 0.0, 5.6], "facing": -35, "look": [15.5, 2.0, 6.0]},
            },
            "acts": {
                "bully": [{"kind": "expr", "f": "@burned", "expr": "happy"}, {"kind": "talk", "f": "@messages", "len": 28}],
                "griefer": [{"kind": "punch", "f": "@roof", "target": [14.0, 1.2, 5.4], "n": 2}],
            },
            "raw": {
                "shader": "server-shaders-night",
                "fires": cabin_fires,
                "chatHud": {"lines": [{"f": 16, "sender": "Rex", "senderColor": "#ff5555", "text": "stay off our server"}, {"f": 34, "sender": "Vex", "text": "bye bye troll lol"}]},
            },
            "compose": {"see": [{"id": "bully"}, {"id": "griefer"}]},
        },
        "17": {
            "set": "smp-after",
            "cam": {"shot": "medium", "subject": {"at": [13.2, 0.0, 6.2], "h": 2.2, "facing": 0, "min_d": 10.6}, "blend": 0.32, "azimuth": -12, "azimuthTo": -2, "elevation": 8, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "hero": {"walk": {"via": [[10.8, 0.0, 6.4], [11.8, 0.0, 6.4]], "start": 0, "speed": 0.08}, "facing": -75, "look": [16.5, 2.4, 6.0]},
                "bully": {"walk": {"via": [[11.4, 0.0, 7.6], [9.6, 0.0, 12.6]], "start": 0, "speed": 0.20}},
                "griefer": {"walk": {"via": [[12.4, 0.0, 5.6], [8.8, 0.0, 12.0]], "start": 0, "speed": 0.20}},
            },
            "acts": {
                "hero": [
                    {"kind": "expr", "f": "@smoke", "expr": "sad"},
                    {"kind": "crouch", "f": "@crouched", "len": 30, "n": 1},
                    {"kind": "poof", "f": "@logged"},
                ],
            },
            "raw": {
                "shader": "server-shaders-night",
                "fires": cabin_fires,
                "chatHud": {"lines": [{"f": "@logged", "text": "Finn left the game", "color": "#ffff6e"}]},
                "tags": ["exit:hero@0-18"],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [18, "@logged-2"]}]},
        },
        "18": {
            "set": "smp-after",
            "cam": {"shot": "pull_back", "subject": {"at": [17.0, 2.2, 7.0], "h": 2.8, "facing": 25, "min_d": 8.6}, "blend": 0.42, "azimuth": -10, "azimuthTo": 14, "elevation": 12, "elevationTo": 16, "fov": 54, "fovTo": 56, "headroom": 0.24},
            "figs": {},
            "raw": {
                "fires": cabin_fires,
                "cycle": [[0, 0.0], [72, 2.6]],
                "chatHud": {"lines": [{"f": 4, "text": "Finn left the game", "color": "#ffff6e"}]},
            },
            "compose": {"open": False, "see": [{"name": "cabin", "at": [17.5, 4.2, 7.5], "f": [12, "end"]}]},
        },
        # ---------------- OWNER CLUE DISCOVERY (19..21, smp-after Zone 5 Quarry Cage, CUT 7: matches 21 lighting) ----------------
        "19": {
            "set": "smp-after",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": {"at": [-18.4, 1.1, -15.2], "h": 2.4, "facing": 0, "min_d": 7.6}, "azimuth": 16, "azimuthTo": -6, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "owner": {"walk": {"via": [[-16.8, 0.0, -13.6], [-18.0, 0.0, -14.8]], "start": 0, "speed": 0.07}, "facing": 45, "look": [-21.5, 1.2, -20.5]},
                "sk1": {"at": [-23.0, 0.0, -21.0], "facing": 0, "look": "owner"},
                "sk2": {"at": [-21.8, 0.0, -21.0], "facing": 0, "look": "owner"},
                "sk3": {"at": [-20.6, 0.0, -21.0], "facing": 0, "look": "owner"},
            },
            "acts": {
                "owner": [{"kind": "expr", "f": "@twilight", "expr": "worried"}],
            },
            "raw": {"chests": clue_chest_open, "tags": ["exit:owner@0-10"]},
            "compose": {"open": False, "see": [{"id": "owner", "f": [12, "end"]}, {"name": "chest", "at": [-19.5, 0.6, -14.5], "f": [12, "end"]}]},
        },
        "20": {
            "set": "smp-after",
            "cam": {"shot": "two_shot", "subject": {"at": [-21.6, 1.1, -20.5], "h": 2.4, "facing": 0, "min_d": 7.6}, "blend": 0.36, "azimuth": 10, "azimuthTo": -10, "elevation": 8, "elevationTo": 5, "fov": 56, "fovTo": 48, "headroom": 0.24},
            "figs": {
                "owner": {"at": [-18.0, 0.0, -14.8], "facing": 45, "look": "sk2"},
                "sk1": {"at": [-23.0, 0.0, -21.0], "facing": 0, "look": "owner"},
                "sk2": {"at": [-21.8, 0.0, -21.0], "facing": 0, "look": "owner"},
                "sk3": {"at": [-20.6, 0.0, -21.0], "facing": 0, "look": "owner"},
            },
            "acts": {
                "sk1": [{"kind": "reach", "f": "@skeletons", "target": [-23.0, 1.0, -18.5], "len": 26}],
                "sk2": [{"kind": "bump", "f": "@trapped", "target": [-21.8, 1.2, -18.5]}],
            },
            "raw": {"chests": clue_chest, "tags": ["exit:sk1@0-12"]},
            "compose": {"open": False, "see": [{"id": "sk1", "f": [14, "end"]}, {"id": "sk3", "f": [14, "end"]}]},
        },
        # ---------------- SHOTS 21..24 UNCHANGED (f1695..2101 preserved for patch-glue!) ----------------
        "21": {
            "set": "smp-after",
            "cam": {"shot": "medium", "subject": "owner", "size": "wide", "sizeTo": "wide", "blend": 0.34, "azimuth": 16, "azimuthTo": 4, "elevation": 4, "elevationTo": 2, "fov": 54, "fovTo": 50, "headroom": 0.36},
            "figs": {
                "owner": {"at": [-17.4, 0.0, -14.8], "facing": 18, "look": "cam"},
                "sk1": {"at": [-23.0, 0.0, -21.0], "facing": 0},
                "sk2": {"at": [-21.8, 0.0, -21.0], "facing": 0},
                "sk3": {"at": [-20.6, 0.0, -21.0], "facing": 0},
            },
            "acts": {
                "owner": [
                    {"kind": "expr", "f": "@froze", "expr": "shock"},
                    {"kind": "doubleTake", "f": "@froze+2"},
                    {"kind": "badge", "f": "@froze", "len": 56, "badge": "!"},
                    {"kind": "expr", "f": "@shielded", "expr": "happy"},
                ],
            },
            "raw": {"chests": clue_chest},
            "compose": {"open": False, "see": [{"id": "owner", "f": [14, "end"]}]},
        },
        "22": {
            "set": "smp-after",
            "cut": True,
            "cam": {"shot": "hero", "subject": "owner", "size": "wide", "sizeTo": "full", "azimuth": -14, "azimuthTo": 14, "elevation": 2, "elevationTo": -4, "fov": 50, "fovTo": 44, "headroom": 0.24},
            "figs": {
                "owner": {"walk": {"via": [[0.5, 0.0, 21.0], [1.0, 0.0, 23.0]], "start": 0, "speed": 0.09}, "facing": 175, "look": "cam"},
            },
            "acts": {
                "owner": [{"kind": "expr", "f": "@owner", "expr": "excited"}, {"kind": "wave", "f": "@message", "len": 24}],
            },
            "raw": {
                "signs": fort_sign,
                "chatHud": {"lines": [{"f": 14, "sender": "Owner", "senderColor": "#ffd84d", "text": "EVERYONE LOG ON! HE SAVED US!"}]},
            },
            "compose": {"see": [{"id": "owner"}]},
        },
        "23": {
            "set": "smp-after",
            "cam": {"shot": "two_shot", "subject": {"at": [0.2, 1.1, 23.4], "h": 2.4, "facing": 180, "min_d": 7.8}, "blend": 0.42, "azimuth": -12, "azimuthTo": 12, "elevation": 12, "elevationTo": 8, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "owner": {"at": [0.0, 0.0, 23.2], "facing": 175, "look": "cam"},
                "kai": {"walk": {"via": [[-2.0, 0.0, 22.0], [-1.5, 0.0, 23.6]], "start": 0, "speed": 0.08}, "facing": 170},
                "f2": {"walk": {"via": [[2.2, 0.0, 22.0], [1.9, 0.0, 23.6]], "start": 2, "speed": 0.08}, "facing": -170},
                "f3": {"walk": {"via": [[0.8, 0.0, 22.2], [1.0, 0.0, 24.6]], "start": 4, "speed": 0.08}, "facing": 175},
                "bully": {"walk": {"via": [[3.6, 0.0, 22.4], [3.2, 0.0, 24.0]], "start": 6, "speed": 0.08}, "facing": -160},
            },
            "props": [
                {"id": "lnt1", "item": "lantern", "heldBy": "owner"},
                {"id": "oak1", "item": "oak_planks", "heldBy": "kai"},
                {"id": "lnt2", "item": "lantern", "heldBy": "f2"},
                {"id": "trch", "item": "torch", "heldBy": "f3"},
            ],
            "raw": {
                "signs": fort_sign,
                "chatHud": {"lines": [{"f": 10, "text": "Kai joined the game"}, {"f": 22, "text": "Anna joined the game"}, {"f": 34, "text": "Rex joined the game"}]},
                "tags": ["exit:kai@0-10"],
            },
            "compose": {"open": False, "see": [{"id": "kai", "f": [14, "end"]}, {"id": "f2", "f": [14, "end"]}, {"id": "owner", "f": [14, "end"]}]},
        },
        "24": {
            "set": "smp-after",
            "cam": {"shot": "macro_spectacle", "subject": {"at": [1.0, 2.6, 28.0], "h": 4.8, "facing": 180, "min_d": 12.0}, "blend": 0.44, "azimuth": -14, "azimuthTo": 14, "elevation": 14, "elevationTo": 8, "fov": 58, "fovTo": 52, "headroom": 0.24},
            "figs": {
                "owner": {"at": [-0.4, 0.0, 25.0], "facing": 0, "look": [-0.4, 2.0, 28.5]},
                "kai": {"at": [-1.5, 0.0, 24.5], "facing": 0, "look": [-1.5, 2.0, 28.5]},
                "f2": {"at": [1.8, 0.0, 24.5], "facing": 0, "look": [1.8, 2.0, 28.5]},
                "f3": {"at": [0.8, 0.0, 25.5], "facing": 0, "look": [0.8, 2.0, 28.5]},
                "bully": {"at": [3.0, 0.0, 24.5], "facing": 0, "look": [3.0, 2.0, 28.5]},
            },
            "acts": {
                "owner": [{"kind": "place", "f": 10, "target": [-0.4, 2.0, 28.5]}],
                "kai": [{"kind": "place", "f": 18, "target": [-1.5, 1.8, 28.5]}],
                "f2": [{"kind": "place", "f": 24, "target": [1.8, 1.8, 28.5]}],
                "bully": [{"kind": "expr", "f": "@glowing", "expr": "happy"}],
            },
            "raw": {
                "signs": fort_sign,
                "waves": [{"cells": [[-2, 1, 28, 16], [4, 1, 28, 24], [-3, 2, 28, 32], [5, 2, 28, 40]], "from": "air", "to": "base"}],
                "tags": ["exit:kai@0-12"],
            },
            "compose": {"open": False, "see": [{"id": "owner", "f": [16, "end"]}, {"name": "fort", "at": [1.0, 4.2, 28.8], "f": [16, "end"]}]},
        },
        # ---------------- SHOTS 25..26 PATCHED FOR GENUINE CROUCH & UNOCCLUDED SIGN (f2102..2317) ----------------
        "25": {
            "set": "smp-after",
            "cam": {"shot": "two_shot", "subject": {"at": [0.0, 1.2, 23.6], "h": 2.4, "facing": 180, "min_d": 8.6}, "blend": 0.40, "azimuth": -14, "azimuthTo": 14, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 48, "headroom": 0.32},
            "figs": {
                "hero": {"walk": {"via": [[-1.8, 0.0, 21.8], [-0.8, 0.0, 22.8]], "start": 0, "speed": 0.08}, "facing": -115, "look": "owner"},
                "owner": {"at": [0.8, 0.0, 24.4], "facing": 175, "look": "hero"},
                "kai": {"at": [-2.0, 0.0, 25.0], "facing": 165, "look": "hero"},
                "f2": {"at": [2.4, 0.0, 24.8], "facing": -165, "look": "hero"},
                "f3": {"at": [1.5, 0.0, 25.6], "facing": 180, "look": "hero"},
                "bully": {"at": [3.4, 0.0, 24.4], "facing": -155, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "spawn", "f": 0}, {"kind": "expr", "f": "@teammate", "expr": "shock"}],
                "owner": [{"kind": "crouch", "f": "@crouching", "len": 46, "n": 3}, {"kind": "badge", "f": "@hello", "len": 50, "badge": "heart"}],
                "kai": [{"kind": "crouch", "f": "@crouching", "len": 46, "n": 3}],
                "f2": [{"kind": "crouch", "f": "@crouching+4", "len": 42, "n": 3}],
                "bully": [{"kind": "crouch", "f": "@crouching+6", "len": 40, "n": 3}],
            },
            "raw": {
                "signs": fort_sign_hi,
                "chatHud": {"lines": [{"f": 6, "text": "Finn joined the game"}, {"f": 26, "sender": "Owner", "senderColor": "#ffd84d", "text": "Sorry we doubted you. Welcome home!"}]},
                "tags": ["exit:hero@0-18"],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [16, "end"]}, {"id": "owner", "f": [16, "end"]}]},
        },
        "26": {
            "set": "smp-after",
            "cam": {
                "shots": [
                    {"shot": "medium", "subject": "hero", "size": "wide", "sizeTo": "wide", "blend": 0.34, "azimuth": 8, "azimuthTo": -6, "elevation": 4, "elevationTo": 2, "fov": 52, "fovTo": 48, "headroom": 0.35, "end": "@Subscribe"},
                    {"shot": "pull_back", "subject": {"at": [-0.2, 1.3, 23.8], "h": 2.4, "facing": 180, "min_d": 9.4}, "start": "@Subscribe", "blend": 0.36, "azimuth": -6, "azimuthTo": 10, "elevation": 10, "elevationTo": 14, "fov": 56, "fovTo": 60, "headroom": 0.30},
                ]
            },
            "figs": {
                "hero": {"at": [-0.8, 0.0, 22.8], "facing": 175, "look": "cam"},
                "owner": {"at": [0.8, 0.0, 24.4], "facing": 175, "look": "hero"},
                "kai": {"at": [-2.0, 0.0, 25.0], "facing": 165},
                "f2": {"at": [2.4, 0.0, 24.8], "facing": -165},
                "f3": {"at": [1.5, 0.0, 25.6], "facing": 180},
                "bully": {"at": [3.4, 0.0, 24.4], "facing": -155},
            },
            "acts": {
                "hero": [
                    {"kind": "expr", "f": "@smiled", "expr": "happy"},
                    {"kind": "badge", "f": "@smiled", "len": 60, "badge": "heart"},
                    {"kind": "crouch", "f": "@first", "len": 40, "n": 2},
                ],
                "owner": [{"kind": "badge", "f": "@protect", "len": 50, "badge": "heart"}],
                "kai": [{"kind": "wave", "f": "@Subscribe", "len": 28}],
            },
            "raw": {
                "signs": fort_sign_hi,
                "chatHud": {"lines": [{"f": 4, "sender": "Finn", "senderColor": "#55ffff", "text": "thank you guys :)", "typeLen": 28}]},
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}]},
        },
    }

    out = {
        "continuous": True,
        "maxCuts": 8,
        "shader": "server-shaders",
        "cameraStyle": "server-lore",
        "captions": {
            "style": "smp-pixel",
            "y": 0.575,
            "size": 0.88,
            "letterCase": "upper",
            "accentColor": "#ffd84d",
            "motion": "on-beat",
        },
        "cast": cast,
        "shots": shots,
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(shots)} shots)")
    return out


if __name__ == "__main__":
    build()
