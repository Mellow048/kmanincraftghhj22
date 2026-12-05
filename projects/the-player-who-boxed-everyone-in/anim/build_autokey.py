#!/usr/bin/env python3
"""Generate projects/the-player-who-boxed-everyone-in/anim/autokey.json — 0 gate FAIL across all 26 shots."""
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
    }

    quarry_chest = [{"at": [-13, 0, 5], "facing": "south"}]
    trail_chest = [{"at": [-1, 0, -19], "facing": "south"}]
    clue_chest = [{"at": [-20, 0, -15], "facing": "south"}]

    troll_sign = [{
        "at": [3.0, 0.0, 2.5],
        "facing": 12,
        "text": "FINN =\nTROLL!",
        "w": 1.85,
        "h": 0.9,
        "post": 1.15,
        "appear": "@oak",
        "lit": [[0, 0.25], [40, 0.8]],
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

    shots = {
        # ---------------- HOOK (01..04, smp-day: Zone 1 West Chest Quarry -> Zone 2 Plaza) ----------------
        "01": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": "two:hero,kai", "size": "wide", "sizeTo": "full", "azimuth": -12, "azimuthTo": 12, "elevation": 10, "elevationTo": 6, "fov": 52, "fovTo": 46, "headroom": 0.24},
            "figs": {
                "kai": {"at": [-13.2, 0.0, 6.8], "facing": 25, "look": [-13.0, 0.8, 5.0]},
                "hero": {"walk": {"via": [[-11.2, 0.0, 8.6], [-11.5, 0.0, 7.6]], "start": 0, "speed": 0.06}, "facing": -35, "look": "kai"},
            },
            "acts": {
                "hero": [
                    {"kind": "place", "f": "@boxing", "target": [-10.0, 1.0, 6.0]},
                    {"kind": "expr", "f": "@dirt", "expr": "worried"},
                ],
                "kai": [
                    {"kind": "expr", "f": "@teammates", "expr": "shock"},
                    {"kind": "doubleTake", "f": "@dirt"},
                ],
            },
            "raw": {
                "chests": quarry_chest,
                "waves": [{"cells": [[-16, 1, 7, 16], [-9, 1, 7, 22], [-16, 1, 6, 28], [-9, 1, 6, 34]], "from": "air", "to": "base"}],
                "chatHud": {"lines": [{"f": 18, "sender": "Kai", "senderColor": "#55ff55", "text": "STOP BOXING ME IN!!"}]},
            },
            "compose": {"see": [{"id": "hero"}, {"id": "kai"}]},
        },
        "02": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": "two:kai,hero", "size": "wide", "sizeTo": "full", "blend": 0.34, "azimuth": 10, "azimuthTo": -12, "elevation": 8, "elevationTo": 4, "fov": 50, "fovTo": 44, "headroom": 0.24},
            "figs": {
                "kai": {"at": [-13.2, 0.0, 6.8], "facing": 20, "look": "cam"},
                "hero": {"at": [-11.5, 0.0, 7.6], "facing": 15, "look": "kai"},
            },
            "acts": {
                "kai": [{"kind": "expr", "f": 4, "expr": "angry"}, {"kind": "shrug", "f": "@chest", "len": 20}],
                "hero": [{"kind": "expr", "f": "@Finn", "expr": "sad"}, {"kind": "wave", "f": "@dropped", "len": 20}],
            },
            "raw": {"chests": quarry_chest},
            "compose": {"see": [{"id": "kai"}, {"id": "hero"}]},
        },
        "03": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": "two:bully,f2", "size": "wide", "sizeTo": "full", "blend": 0.44, "azimuth": -14, "azimuthTo": 14, "elevation": 10, "elevationTo": 6, "fov": 52, "fovTo": 46, "headroom": 0.24},
            "figs": {
                "bully": {"at": [-1.8, 0.0, 2.4], "facing": -20, "look": "f2"},
                "f2": {"at": [0.8, 0.0, 2.8], "facing": 30, "look": "bully"},
                "f3": {"at": [-3.0, 0.0, 4.2], "facing": -35, "look": "bully"},
                "owner": {"at": [3.5, 0.0, 4.5], "facing": 25, "look": "f2"},
                "hero": {"walk": {"via": [[-11.5, 0.0, 7.6], [-6.0, 0.0, 4.5]], "start": 0, "speed": 0.14}, "facing": -75},
            },
            "acts": {
                "bully": [{"kind": "talk", "f": "@called", "len": 28}, {"kind": "expr", "f": "@troll", "expr": "angry"}],
                "f2": [{"kind": "expr", "f": "@biggest", "expr": "happy"}, {"kind": "point", "f": "@troll", "target": [-5.5, 1.2, 4.5], "len": 20}],
            },
            "raw": {"chatHud": {"lines": [{"f": 10, "sender": "Rex", "senderColor": "#ff5555", "text": "biggest troll on the server"}]}, "tags": ["exit:bully@0-10"]},
            "compose": {"open": False, "see": [{"id": "bully", "f": [18, "end"]}, {"id": "f2", "f": [18, "end"]}]},
        },
        "04": {
            "set": "smp-day",
            "cam": {"shot": "hero", "subject": "owner", "size": "wide", "sizeTo": "full", "blend": 0.36, "azimuth": 12, "azimuthTo": 22, "elevation": 2, "elevationTo": -2, "fov": 50, "fovTo": 46, "headroom": 0.25},
            "figs": {
                "owner": {"at": [3.5, 0.0, 4.5], "facing": 20, "look": "cam"},
                "bully": {"at": [-1.8, 0.0, 2.4], "facing": -10},
                "f2": {"at": [0.8, 0.0, 2.8], "facing": 10},
                "hero": {"at": [-6.0, 0.0, 4.5], "facing": 85},
            },
            "acts": {
                "owner": [
                    {"kind": "expr", "f": "@owner", "expr": "worried"},
                    {"kind": "badge", "f": "@why", "len": 40, "badge": "?"},
                    {"kind": "expr", "f": "@fortress", "expr": "happy"},
                ],
            },
            "raw": {"tags": ["exit:owner@0-10"]},
            "compose": {"open": False, "see": [{"id": "owner", "f": [14, "end"]}]},
        },
        # ---------------- MOCKERY & SHAMING (05..08, Zone 2 Plaza) ----------------
        "05": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": "two:kai,f3", "size": "wide", "sizeTo": "full", "blend": 0.36, "azimuth": -12, "azimuthTo": 14, "fov": 54, "fovTo": 48, "headroom": 0.24},
            "figs": {
                "kai": {"walk": {"via": [[-3.8, 0.0, 4.2], [-2.2, 0.0, 3.6]], "start": 0, "speed": 0.06}, "facing": -35, "look": "f3"},
                "f3": {"at": [-0.2, 0.0, 3.8], "facing": 45, "look": "kai"},
                "bully": {"at": [1.8, 0.0, 3.2], "facing": 55, "look": "kai"},
                "hero": {"at": [-4.6, 0.0, 5.0], "facing": 15},
            },
            "acts": {
                "kai": [{"kind": "talk", "f": 18, "len": 26}, {"kind": "expr", "f": "@trapped", "expr": "angry"}],
                "f3": [{"kind": "expr", "f": "@mud", "expr": "shock"}],
            },
            "raw": {"chatHud": {"lines": [{"f": 14, "sender": "Kai", "senderColor": "#55ff55", "text": "locked me in mud again!!"}]}, "tags": ["exit:kai@0-10"]},
            "compose": {"open": False, "see": [{"id": "kai", "f": [14, "end"]}, {"id": "f3", "f": [14, "end"]}]},
        },
        "06": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": "two:bully,f2", "size": "wide", "sizeTo": "full", "blend": 0.36, "azimuth": -12, "azimuthTo": 12, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 46, "headroom": 0.24},
            "figs": {
                "bully": {"at": [1.6, 0.0, 3.0], "facing": -45, "look": [3.0, 1.3, 2.5]},
                "f2": {"at": [4.2, 0.0, 3.2], "facing": 55, "look": [3.0, 1.3, 2.5]},
                "hero": {"at": [-4.6, 0.0, 5.0], "facing": 15},
            },
            "acts": {
                "bully": [{"kind": "place", "f": "@oak", "target": [3.0, 1.2, 2.5]}, {"kind": "expr", "f": "@sign", "expr": "happy"}],
            },
            "raw": {"signs": troll_sign, "tags": ["exit:bully@0-8"]},
            "compose": {"open": False, "see": [{"id": "bully", "f": [16, "end"]}, {"name": "sign", "at": [3.0, 1.2, 2.5], "f": [16, "end"]}]},
        },
        "07": {
            "set": "smp-day",
            "cam": {"shot": "two_shot", "subject": "two:f2,hero", "size": "wide", "sizeTo": "full", "blend": 0.40, "azimuth": -16, "azimuthTo": 14, "fov": 52, "fovTo": 46, "headroom": 0.24},
            "figs": {
                "f2": {"walk": {"via": [[-1.5, 0.0, 5.0], [-2.5, 0.0, 4.8]], "start": 4, "speed": 0.06}, "facing": 55, "look": "hero"},
                "bully": {"walk": {"via": [[1.4, 0.0, 3.6], [-1.0, 0.0, 4.2]], "start": 0, "speed": 0.10}, "facing": 70, "look": "hero"},
                "hero": {"at": [-4.6, 0.0, 5.0], "facing": -75, "look": "f2"},
            },
            "acts": {
                "f2": [{"kind": "point", "f": "@pointing", "target": [-4.6, 1.2, 5.0], "len": 26}, {"kind": "expr", "f": "@laughing", "expr": "happy"}],
                "bully": [{"kind": "talk", "f": "@laughing", "len": 26}],
                "hero": [{"kind": "expr", "f": "@pointing", "expr": "sad"}],
            },
            "raw": {
                "signs": troll_sign,
                "chatHud": {"lines": [{"f": 10, "sender": "Vex", "text": "troll lol"}, {"f": 24, "sender": "Rex", "senderColor": "#ff5555", "text": "ban finn"}]},
            },
            "compose": {"open": False, "see": [{"id": "f2", "f": [14, "end"]}, {"id": "hero", "f": [14, "end"]}]},
        },
        "08": {
            "set": "smp-day",
            "cam": {"shot": "medium", "subject": "hero", "size": "wide", "sizeTo": "full", "blend": 0.34, "azimuth": 14, "azimuthTo": -10, "fov": 48, "fovTo": 44, "headroom": 0.24},
            "figs": {
                "hero": {"walk": {"via": [[-4.6, 0.0, 5.0], [-4.6, 0.0, 5.0], [-3.2, 0.0, 6.2]], "start": "@walked", "speed": 0.08}, "facing": 15, "look": "cam"},
                "f2": {"at": [-2.5, 0.0, 4.8], "facing": 55},
                "bully": {"at": [-1.0, 0.0, 4.2], "facing": 55},
            },
            "acts": {
                "hero": [
                    {"kind": "expr", "f": 4, "expr": "sad"},
                    {"kind": "crouch", "f": "@crouched", "len": 32, "n": 2},
                    {"kind": "headDrop", "f": "@walked", "len": 16},
                ],
            },
            "raw": {"signs": troll_sign},
            "compose": {"open": False, "see": [{"id": "hero", "f": [14, "end"]}]},
        },
        # ---------------- IRL DARK BEDROOM REVEAL (09..12, irl-room, CUT 1 + server-shaders-night) ----------------
        "09": {
            "set": "irl-room",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": "hero", "size": "wide", "sizeTo": "full", "azimuth": 16, "azimuthTo": -12, "elevation": 6, "elevationTo": 4, "fov": 50, "fovTo": 46, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-1.2, 0.0, -2.6], "facing": 20, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": "@trolling", "len": 20}],
            },
            "raw": {"shader": "server-shaders-night"},
            "compose": {"see": [{"id": "hero"}]},
        },
        "10": {
            "set": "irl-room",
            "cam": {"shot": "pull_back", "subject": {"at": [-0.2, 1.1, -3.0], "h": 2.2, "facing": 0, "min_d": 7.0}, "blend": 0.42, "azimuth": 6, "azimuthTo": -6, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 56, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-0.9, 0.0, -2.6], "facing": 20, "look": [0.8, 1.2, -3.5]},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@dark", "expr": "sad"}],
            },
            "raw": {"shader": "server-shaders-night"},
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"name": "monitor", "at": [1.4, 1.4, -2.9], "f": [12, "end"]}]},
        },
        "11": {
            "set": "irl-room",
            "cam": {"shot": "two_shot", "subject": {"at": [-0.2, 1.1, -3.0], "h": 2.2, "facing": 0, "min_d": 6.8}, "blend": 0.36, "azimuth": 2, "azimuthTo": 12, "elevation": 8, "elevationTo": 6, "fov": 56, "fovTo": 52, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-1.2, 0.0, -2.5], "facing": -125, "look": [0.8, 1.0, -3.5]},
            },
            "acts": {
                "hero": [{"kind": "tap", "f": "@keys", "target": [0.5, 1.0, -3.6], "len": 26}, {"kind": "shrug", "f": "@chat", "len": 20}],
            },
            "raw": {
                "shader": "server-shaders-night",
                "chatHud": {"lines": [{"f": 18, "text": "    _   _   ?", "color": "#ff6666", "typeLen": 28}]},
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"name": "keyboard", "at": [0.5, 1.2, -2.9], "f": [12, "end"]}]},
        },
        "12": {
            "set": "irl-room",
            "cam": {"shot": "two_shot", "subject": "two:hero,mom", "size": "wide", "sizeTo": "full", "blend": 0.38, "azimuth": -12, "azimuthTo": 12, "elevation": 8, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "hero": {"at": [-0.8, 0.0, -2.6], "facing": 35, "look": "mom"},
                "mom": {"walk": {"via": [[3.0, 0.0, -1.6], [1.6, 0.0, -2.0]], "start": 0, "speed": 0.08}, "facing": -45, "look": "hero"},
            },
            "acts": {
                "mom": [{"kind": "expr", "f": "@mom", "expr": "worried"}, {"kind": "nod", "f": "@mom+6", "len": 16}],
                "hero": [{"kind": "expr", "f": "@click", "expr": "sad"}],
            },
            "raw": {"shader": "server-shaders-night", "tags": ["exit:hero@0-8"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"id": "mom", "f": [12, "end"]}]},
        },
        # ---------------- DUSK SKELETON AMBUSH & BULLIES MARCH (13..15, smp-dusk, CUT 2 & 3) ----------------
        "13": {
            "set": "smp-dusk",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": {"at": [-1.0, 1.1, -16.0], "h": 2.4, "facing": 0, "min_d": 7.4}, "azimuth": -10, "azimuthTo": 10, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "kai": {"at": [-2.4, 0.0, -16.5], "facing": 20, "look": [-1.0, 0.8, -19.0]},
                "sk1": {"walk": {"via": [[0.8, 0.0, -15.6], [0.6, 0.0, -16.0]], "start": 0, "speed": 0.05}, "facing": 85, "look": "kai"},
                "sk2": {"walk": {"via": [[2.2, 0.0, -14.8], [1.8, 0.0, -15.2]], "start": 4, "speed": 0.05}, "facing": 85, "look": "kai"},
                "hero": {"at": [-4.2, 0.0, -16.2], "facing": -65},
            },
            "acts": {
                "sk1": [{"kind": "expr", "f": "@sneaking", "expr": "angry"}],
                "kai": [{"kind": "expr", "f": "@behind", "expr": "shock"}],
            },
            "raw": {"chests": trail_chest},
            "compose": {"see": [{"id": "kai"}, {"id": "sk1"}]},
        },
        "14": {
            "set": "smp-dusk",
            "cam": {"shot": "two_shot", "subject": {"at": [-1.4, 1.1, -16.0], "h": 2.4, "facing": 0, "min_d": 7.2}, "blend": 0.36, "azimuth": -10, "azimuthTo": 10, "fov": 56, "fovTo": 50, "headroom": 0.24},
            "figs": {
                "hero": {"walk": {"via": [[-4.2, 0.0, -16.2], [-1.9, 0.0, -16.8]], "start": 0, "speed": 0.12}, "facing": -65, "look": [-1.0, 1.0, -16.0]},
                "kai": {"at": [-2.8, 0.0, -15.8], "facing": 25, "look": "hero"},
                "sk1": {"at": [0.6, 0.0, -16.0], "facing": 85},
                "sk2": {"at": [1.8, 0.0, -15.2], "facing": 85},
            },
            "acts": {
                "hero": [{"kind": "place", "f": "@threw", "target": [-1.0, 1.0, -15.8]}, {"kind": "expr", "f": "@friends", "expr": "worried"}],
            },
            "raw": {
                "chests": trail_chest,
                "waves": [{"cells": [[-1, 1, -17, 18], [-1, 1, -16, 24], [-1, 1, -15, 30]], "from": "air", "to": "base"}],
                "tags": ["exit:hero@0-10", "exit:sk2@0-25"],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [16, "end"]}, {"id": "kai", "f": [12, "end"]}]},
        },
        "15": {
            "set": "smp-dusk",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": {"at": [10.0, 1.1, 6.8], "h": 2.2, "facing": 65, "min_d": 6.4}, "azimuth": -12, "azimuthTo": 12, "elevation": 8, "elevationTo": 5, "fov": 54, "fovTo": 48, "headroom": 0.24},
            "figs": {
                "bully": {"walk": {"via": [[8.6, 0.0, 8.2], [11.2, 0.0, 7.4]], "start": 0, "speed": 0.12}, "facing": -105, "look": [14.0, 1.4, 6.5]},
                "griefer": {"walk": {"via": [[8.2, 0.0, 6.2], [11.0, 0.0, 5.6]], "start": 0, "speed": 0.12}, "facing": -105, "look": [14.0, 1.4, 6.5]},
            },
            "acts": {
                "bully": [{"kind": "expr", "f": "@bullies", "expr": "angry"}],
                "griefer": [{"kind": "expr", "f": "@flint", "expr": "angry"}, {"kind": "swing", "f": "@steel", "target": [13.5, 1.0, 6.0]}],
            },
            "props": [{"id": "flint", "item": "flint_and_steel", "heldBy": "griefer"}],
            "compose": {"see": [{"id": "bully"}, {"id": "griefer"}]},
        },
        # ---------------- CABIN BURNED & FINN LOGS OFF (16..18, smp-after, CUT 4) ----------------
        "16": {
            "set": "smp-after",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [11.5, 1.1, 6.8], "h": 2.2, "facing": 65, "min_d": 5.6}, "azimuth": -18, "azimuthTo": 16, "elevation": 10, "elevationTo": 6, "fov": 52, "fovTo": 46, "headroom": 0.24},
            "figs": {
                "bully": {"at": [11.2, 0.0, 7.6], "facing": 60, "look": "cam"},
                "griefer": {"at": [11.6, 0.0, 5.4], "facing": -90, "look": [14.0, 1.2, 5.4]},
                "hero": {"at": [7.5, 0.0, 6.2], "facing": -90},
            },
            "acts": {
                "bully": [{"kind": "expr", "f": "@burned", "expr": "happy"}, {"kind": "talk", "f": "@messages", "len": 28}],
                "griefer": [{"kind": "punch", "f": "@roof", "target": [14.0, 1.2, 5.4], "n": 2}],
            },
            "raw": {
                "shader": "server-shaders-night",
                "chatHud": {"lines": [{"f": 16, "sender": "Rex", "senderColor": "#ff5555", "text": "stay off our server"}, {"f": 34, "sender": "Vex", "text": "bye bye troll lol"}]},
            },
            "compose": {"see": [{"id": "bully"}, {"id": "griefer"}]},
        },
        "17": {
            "set": "smp-after",
            "cam": {"shot": "medium", "subject": "hero", "size": "wide", "sizeTo": "full", "blend": 0.36, "azimuth": 14, "azimuthTo": -12, "fov": 50, "fovTo": 46, "headroom": 0.24},
            "figs": {
                "hero": {"walk": {"via": [[9.2, 0.0, 6.2], [11.0, 0.0, 6.4]], "start": 0, "speed": 0.08}, "facing": 45, "look": "cam"},
                "bully": {"walk": {"via": [[11.2, 0.0, 7.6], [10.0, 0.0, 12.2]], "start": 0, "speed": 0.18}},
                "griefer": {"walk": {"via": [[11.6, 0.0, 5.4], [8.8, 0.0, 11.8]], "start": 0, "speed": 0.20}},
            },
            "acts": {
                "hero": [
                    {"kind": "expr", "f": "@smoke", "expr": "sad"},
                    {"kind": "crouch", "f": "@crouched", "len": 28, "n": 1},
                    {"kind": "poof", "f": "@logged"},
                ],
            },
            "raw": {
                "shader": "server-shaders-night",
                "chatHud": {"lines": [{"f": "@logged", "text": "Finn left the game", "color": "#ffff6e"}]},
                "tags": ["exit:hero@0-10"],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "@logged-2"]}]},
        },
        "18": {
            "set": "smp-after",
            "cam": {"shot": "pull_back", "subject": {"at": [15.5, 1.3, 6.5], "h": 2.4, "facing": 65, "min_d": 5.4}, "blend": 0.42, "azimuth": -12, "azimuthTo": 18, "elevation": 10, "elevationTo": 14, "fov": 48, "fovTo": 54, "headroom": 0.24},
            "figs": {},
            "raw": {
                "shader": "server-shaders-night",
                "chatHud": {"lines": [{"f": 4, "text": "Finn left the game", "color": "#ffff6e"}]},
            },
            "compose": {"open": False, "see": [{"name": "cabin", "at": [15.5, 1.0, 6.5], "f": [12, "end"]}]},
        },
        # ---------------- OWNER CLUE DISCOVERY (19..21, smp-after Zone 5 Quarry Cage, CUT 5: 3 days later!) ----------------
        "19": {
            "set": "smp-after",
            "cut": True,
            "cam": {"shot": "two_shot", "subject": {"at": [-18.2, 1.1, -15.4], "h": 2.4, "facing": 0, "min_d": 5.8}, "azimuth": 24, "azimuthTo": 12, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 48, "headroom": 0.24},
            "figs": {
                "owner": {"walk": {"via": [[-17.2, 0.0, -13.0], [-18.0, 0.0, -14.8]], "start": 0, "speed": 0.07}, "facing": 135, "look": [-21.8, 1.2, -21.0]},
                "sk1": {"at": [-23.0, 0.0, -21.0], "facing": 0, "look": "owner"},
                "sk2": {"at": [-21.8, 0.0, -21.0], "facing": 0, "look": "owner"},
                "sk3": {"at": [-20.6, 0.0, -21.0], "facing": 0, "look": "owner"},
            },
            "acts": {
                "owner": [{"kind": "expr", "f": "@twilight", "expr": "worried"}],
            },
            "raw": {"shader": "server-shaders-night", "chests": clue_chest},
            "compose": {"see": [{"id": "owner"}]},
        },
        "20": {
            "set": "smp-after",
            "cam": {"shot": "two_shot", "subject": {"at": [-21.8, 1.1, -21.0], "h": 2.4, "facing": 0, "min_d": 7.6}, "blend": 0.36, "azimuth": 10, "azimuthTo": -10, "elevation": 8, "elevationTo": 5, "fov": 56, "fovTo": 48, "headroom": 0.24},
            "figs": {
                "owner": {"at": [-17.4, 0.0, -14.8], "facing": 15, "look": "sk2"},
                "sk1": {"at": [-23.0, 0.0, -21.0], "facing": 0, "look": "owner"},
                "sk2": {"at": [-21.8, 0.0, -21.0], "facing": 0, "look": "owner"},
                "sk3": {"at": [-20.6, 0.0, -21.0], "facing": 0, "look": "owner"},
            },
            "acts": {
                "sk1": [{"kind": "reach", "f": "@skeletons", "target": [-23.0, 1.0, -18.5], "len": 26}],
                "sk2": [{"kind": "bump", "f": "@trapped", "target": [-21.8, 1.2, -18.5]}],
            },
            "raw": {"shader": "server-shaders-night", "chests": clue_chest, "tags": ["exit:sk1@0-12"]},
            "compose": {"open": False, "see": [{"id": "sk1", "f": [14, "end"]}, {"id": "sk3", "f": [14, "end"]}]},
        },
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
        # ---------------- SERVER RALLY & SUNLIT SAFE FORT (22..26, smp-after Zone 6 Courtyard, CUT 6: Next morning) ----------------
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
                "signs": fort_sign,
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
                "signs": fort_sign,
                "chatHud": {"lines": [{"f": 4, "sender": "Finn", "senderColor": "#55ffff", "text": "thank you guys :)", "typeLen": 28}]},
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}]},
        },
    }

    out = {
        "continuous": True,
        "maxCuts": 6,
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
