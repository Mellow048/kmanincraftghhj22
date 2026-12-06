#!/usr/bin/env python3
"""
Generate projects/in-this-town-nobody-can-let-their-flame-die/anim/autokey.json
Linear open-+Z town choreography (`maxCuts: 1`, 1 cut into Z5 Void at 28, clean sweep back to 38..43).
"""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "autokey.json"


def build() -> dict:
    cast = {
        "hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
        "girl": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
        "cole": {"mob": "player", "skin": "wide/server_bully", "h": 1.8},
        "mia": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
        "mum": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
        "dad": {"mob": "player", "skin": "wide/mv_hero", "h": 1.8},
        "eld1": {"mob": "villager", "type": "plains", "prof": "librarian"},
        "eld2": {"mob": "villager", "type": "plains", "prof": "farmer"},
        "npc1": {"mob": "villager", "type": "plains", "prof": "butcher"},
        "npc2": {"mob": "villager", "type": "plains", "prof": "cleric"},
    }

    shed_door_open = [{"at": [-34, 0, 3], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}]
    shed_door_slam = [{"at": [-34, 0, 3], "hinge": "-x", "opens": "+z", "open": [[0, 1], [16, 0]]}]
    shed_door_break = [{"at": [-34, 0, 3], "hinge": "-x", "opens": "+z", "open": [[0, 0]], "hits": [10, 20], "break": 28}]

    pit_cells_z1 = [[-7, -1, 4, "@under"]]
    pit_cells_z4 = [[x, -1, z, "@split"] for x in (61, 62, 63) for z in (4, 5, 6)]
    blackout_z4 = [[px, 1, pz, "@black"] for px in (56, 68) for pz in (2, 6)]

    shots = {
        # 01 FRAME 0 HOOK (== 43 LOOP): Moonlit Main Street [x=-1..1, z=5]
        "01": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,girl", "azimuth": -10, "azimuthTo": 10, "elevation": 9, "elevationTo": 5, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[-0.85, 0.0, 4.2], [-0.85, 0.0, 5.8]], "start": 0, "speed": 0.05}, "facing": 0, "look": "cam"},
                "girl": {"walk": {"via": [[0.85, 0.0, 4.2], [0.85, 0.0, 5.8]], "start": 0, "speed": 0.05}, "facing": 0, "look": "cam"},
                "eld1": {"at": [-2.6, 0.0, 3.6], "facing": 0},
                "eld2": {"at": [3.0, 0.0, 3.6], "facing": 0},
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "color": "#ff88c0", "glow": [[0, 0.95]], "light": True},
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.95]], "light": True},
                    {"actor": "eld1", "color": "#ff9e5a", "glow": [[0, 0.75]]},
                    {"actor": "eld2", "color": "#ff9e5a", "glow": [[0, 0.75]]},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff80c4", "glow": [[0, 0.85]]}],
            },
            "compose": {"see": [{"id": "hero"}, {"id": "girl"}]},
        },
        # 02 Turn 18 Birthday Cake Deck [x=10.5, z=3..4]
        "02": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [10.8, 0.0, 4.0], "facing": 0, "h": 2.0, "min_d": 5.8}, "blend": 0.14, "azimuth": 10, "azimuthTo": -10, "elevation": 10, "elevationTo": 6, "fov": 58, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "hero": {"at": [11.6, 0.0, 4.3], "facing": 15, "look": "cam"},
                "mia": {"at": [9.2, 0.0, 4.5], "facing": -20, "look": "hero"},
                "girl": {"at": [12.7, 0.0, 4.6], "facing": 25, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@eighteen", "expr": "happy"}],
                "mia": [{"kind": "wave", "f": "@bright", "len": 24}],
                "girl": [{"kind": "wave", "f": "@midnight", "len": 24}],
            },
            "raw": {
                "tags": ["exit:hero@0-12", "exit:girl@0-12"],
                "soulFlames": [
                    {"actor": "hero", "color": "#ff9ad0", "glow": [[0, 0.7], [30, 1.0]], "light": True},
                    {"actor": "mia", "color": "#7ce0ff", "glow": [[0, 0.85]]},
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.85]]},
                ],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"name": "cake", "at": [10.5, 2.05, 3.5], "f": [8, "end"]}]},
        },
        # 03 Cozy Old Couple w/ bright Soul Flame Tether [x=15..17, z=2.5]
        "03": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:eld1,eld2", "blend": 0.14, "azimuth": -8, "azimuthTo": 8, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "eld1": {"at": [15.2, 0.0, 2.5], "facing": -65, "look": "eld2"},
                "eld2": {"at": [16.8, 0.0, 2.5], "facing": 65, "look": "eld1"},
            },
            "raw": {
                "tags": ["exit:eld1@0-10", "exit:eld2@0-10"],
                "soulFlames": [
                    {"actor": "eld1", "color": "#ff7ab8", "glow": [[0, 1.0]], "light": True},
                    {"actor": "eld2", "color": "#ff7ab8", "glow": [[0, 1.0]], "light": True},
                ],
                "tethers": [{"fromActor": "eld1", "toActor": "eld2", "color": "#ff78be", "glow": [[0, 1.0]]}],
            },
            "compose": {"open": False, "see": [{"id": "eld1", "f": [8, "end"]}, {"id": "eld2", "f": [8, "end"]}]},
        },
        # 04 Demo Clock Tower Courtyard [x=-10..-7, z=4]: lamp blackout!
        "04": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,npc1", "blend": 0.16, "azimuth": -8, "azimuthTo": 8, "elevation": 14, "elevationTo": 10, "fov": 58, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-9.2, 0.0, 5.2], "facing": 0, "look": "cam"},
                "npc1": {"at": [-6.8, 0.0, 5.2], "facing": 0, "look": "cam"},
            },
            "raw": {
                "tags": ["exit:hero@0-14", "exit:npc1@0-14"],
                "wallClocks": [{"at": [-9.5, 6.2, -0.88], "facing": 0, "size": 2.2, "hour": 11.98, "minute": [[0, 57], [40, 59.5]]}],
                "waves": [{"cells": [[-12, 1, 2, "@dark"], [-6, 1, 2, "@dark"], [-10, 7, -1, "@dark"]], "from": "flame-town", "to": "flame-open"}],
                "soulFlames": [
                    {"actor": "hero", "color": "#ff88c0", "glow": [[0, 0.9]]},
                    {"actor": "npc1", "color": "#ffd25a", "glow": [[0, 0.9]]},
                ],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "npc1", "f": [10, "end"]}]},
        },
        # 05 Someone cared -> bright gold & pink flames blaze in dark!
        "05": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,npc1", "blend": 0.24, "azimuth": 8, "azimuthTo": -8, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-9.2, 0.0, 5.2], "facing": -30, "look": "npc1"},
                "npc1": {"at": [-6.8, 0.0, 5.2], "facing": 25, "look": "cam"},
            },
            "acts": {
                "npc1": [{"kind": "wave", "f": "@blazes", "len": 22}],
                "hero": [{"kind": "expr", "f": "@gold", "expr": "excited"}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "color": "#ff7ac4", "glow": [[0, 1.0]], "light": True},
                    {"actor": "npc1", "color": "#ffcf48", "glow": [[0, 0.6], [24, 1.0]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "npc1", "color": "#ffb670", "glow": [[0, 0.4], [24, 0.95]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "npc1", "f": [8, "end"]}]},
        },
        # 06 Unloved NPC2 at [-6.5, 0, 4.5]: chest spark turns ash gray
        "06": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,npc2", "blend": 0.24, "azimuth": -8, "azimuthTo": 6, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-9.2, 0.0, 5.2], "facing": -75, "look": "npc2"},
                "npc2": {"at": [-6.5, 0.0, 4.5], "facing": 0, "look": "cam"},
            },
            "acts": {
                "npc2": [{"kind": "expr", "f": "@gray", "expr": "shock"}, {"kind": "badge", "f": "@gray", "len": 30, "badge": "!"}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "npc2", "color": "#ff88aa", "glow": [[0, 0.6], [22, 0.0]], "scale": [[0, 0.9], [28, 0.35]]},
                    {"actor": "hero", "color": "#ff88c0", "glow": [[0, 0.85]]},
                ],
                "blockfx": [{"at": [-7, -1, 4], "taps": [24], "glassy": 30}],
                "outlines": [{"from": [-7, -1, 4], "to": [-7, -1, 4], "color": "#ff3a2a", "f": 24, "width": 0.04}],
            },
            "compose": {"open": False, "see": [{"id": "npc2", "f": [8, "end"]}, {"id": "hero", "f": [8, "end"]}]},
        },
        # 07 Pit [-7, -1, 4] opens cleanly (flame-open floor -4.0!) -> NPC2 drops to bottom -4.0!
        "07": {
            "set": "flame-open",
            "cam": {"shot": "wide", "subject": {"at": [-7.6, 0.0, 4.6], "facing": 0, "h": 2.0, "min_d": 6.4}, "blend": 0.16, "azimuth": -8, "azimuthTo": 4, "elevation": 16, "elevationTo": 24, "fov": 56, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "npc2": {"walk": {"via": [[-6.5, 0.0, 3.6], [-6.5, 0.0, 4.4], [-6.5, -4.0, 4.5]], "start": "@under", "speed": 0.18}, "facing": 0},
                "hero": {"at": [-8.4, 0.0, 5.0], "facing": -65, "look": [-6.5, 0.0, 4.5]},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@under", "expr": "worried"}],
            },
            "raw": {
                "tags": ["airborne:npc2@3-45", "exit:hero@0-12"],
                "bursts": [{"f": "@under", "at": [-6.5, 0.0, 4.5], "colors": ["#5a4632", "#477a3e"], "n": 14, "speed": 2.2}],
                "soulFlames": [{"actor": "hero", "color": "#ff88c0", "glow": [[0, 0.85]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}]},
        },
        # 08 ZONE 2: Grandma Porch [24.5, 0, 3.2] -> tiny small spark
        "08": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "hero", "blend": 0.16, "azimuth": -10, "azimuthTo": 8, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"at": [24.5, 0.0, 3.2], "facing": 0, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "sit", "f": 2, "len": 78, "ein": 2}, {"kind": "expr", "f": "@small", "expr": "sad"}],
            },
            "raw": {
                "tags": ["exit:hero@0-14"],
                "soulFlames": [{"actor": "hero", "offset": [0, 0.68, 0.24], "color": "#ff9e5a", "glow": [[0, 0.35]], "scale": [[0, 0.48]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}]},
        },
        # 09 Fence Yard [30.2 & 32.8, 0, 3.5]: Nora crossed arms next door
        "09": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,girl", "blend": 0.14, "azimuth": 8, "azimuthTo": -8, "elevation": 9, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [30.2, 0.0, 3.8], "facing": -70, "look": "girl"},
                "girl": {"at": [32.8, 0.0, 3.8], "facing": 70, "look": "hero"},
            },
            "acts": {
                "girl": [{"kind": "armsCrossed", "f": "@nora", "len": 32}, {"kind": "expr", "f": "@midnight", "expr": "angry"}],
                "hero": [{"kind": "expr", "f": "@picked", "expr": "worried"}],
            },
            "raw": {
                "tags": ["exit:hero@0-10", "exit:girl@0-10"],
                "soulFlames": [
                    {"actor": "hero", "color": "#ff9e5a", "glow": [[0, 0.45]]},
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.85]]},
                ],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 10 Ten years acting like she wished he disappeared (fence at x=31, actors clear at x=30.2 & x=32.4!)
        "10": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,girl", "blend": 0.24, "azimuth": -8, "azimuthTo": 8, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"at": [30.2, 0.0, 4.0], "facing": -65, "look": "girl"},
                "girl": {"walk": {"via": [[33.0, 0.0, 4.0], [32.3, 0.0, 4.0]], "start": 4, "speed": 0.05}, "facing": 85, "look": "hero"},
            },
            "acts": {
                "girl": [{"kind": "shove", "f": "@disappear", "target": [30.6, 0.9, 4.0]}],
                "hero": [{"kind": "headDrop", "f": "@disappear", "len": 20}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "color": "#ff9e5a", "glow": [[0, 0.45]]},
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.85]]},
                ],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 11 Open School Classroom [38.5, 0, 1.5 & 3.4]: Nora kicking behind Milo!
        "11": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,girl", "blend": 0.24, "azimuth": -24, "azimuthTo": -10, "elevation": 10, "elevationTo": 7, "fov": 52, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "hero": {"at": [38.5, 0.0, 1.8], "facing": 180, "look": "girl"},
                "girl": {"at": [38.5, 0.0, 3.6], "facing": 180, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "sit", "f": 0, "len": 76, "ein": 1}, {"kind": "expr", "f": "@kicked", "expr": "shock"}],
                "girl": [{"kind": "sit", "f": 0, "len": 76, "ein": 1}, {"kind": "kick", "f": "@kicked", "target": [38.5, 0.4, 2.0]}, {"kind": "expr", "f": "@tripped", "expr": "happy"}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 12 Rich Cole w/ Diamond Ring outside Fountain [x=44..48, z=4.2] (cleanly south of fountain wall!)
        "12": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,cole", "blend": 0.14, "azimuth": 8, "azimuthTo": -8, "elevation": 9, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [43.6, 0.0, 4.6], "facing": -65, "look": "girl"},
                "girl": {"at": [45.5, 0.0, 4.4], "facing": -65, "look": "cole"},
                "cole": {"at": [47.4, 0.0, 4.4], "facing": 65, "look": "girl"},
            },
            "props": [{"id": "dm1", "item": "diamond", "heldBy": "cole"}],
            "acts": {
                "cole": [{"kind": "pose", "f": "@diamonds", "len": 26}, {"kind": "expr", "f": "@smile", "expr": "happy"}],
                "girl": [{"kind": "expr", "f": "@smile", "expr": "happy"}],
                "hero": [{"kind": "expr", "f": "@rich", "expr": "sad"}],
            },
            "raw": {
                "tags": ["exit:hero@0-10", "exit:cole@0-10", "exit:girl@0-10"],
                "soulFlames": [
                    {"actor": "cole", "color": "#5ce6ff", "glow": [[0, 1.0]], "light": True},
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.95]]},
                    {"actor": "hero", "color": "#ff9e5a", "glow": [[0, 0.4]]},
                ],
            },
            "compose": {"open": False, "see": [{"id": "cole", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}, {"id": "hero", "f": [8, "end"]}]},
        },
        # 13 Birthday argument outside plaza: "rather fall than choose me"
        "13": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,girl", "blend": 0.20, "azimuth": -8, "azimuthTo": 6, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"at": [44.2, 0.0, 4.6], "facing": -70, "look": "girl"},
                "girl": {"at": [46.2, 0.0, 4.6], "facing": 70, "look": "hero"},
            },
            "acts": {
                "girl": [{"kind": "armsCrossed", "f": "@rather", "len": 26}, {"kind": "expr", "f": "@choose", "expr": "angry"}],
                "hero": [{"kind": "headDrop", "f": "@choose", "len": 22}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 14 ZONE 3: 11:20 at Bell Storage Shed [-33.5, 0, 3] — explicit +Z lock facing:0!
        "14": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [-32.8, 0.0, 4.4], "facing": 0, "h": 2.2, "min_d": 5.8}, "blend": 0.16, "azimuth": -8, "azimuthTo": 8, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "girl": {"at": [-31.8, 0.0, 4.8], "facing": 135, "look": [-33.5, 1.0, 3.0]},
                "hero": {"walk": {"via": [[-33.5, 0.0, 5.6], [-33.5, 0.0, 3.6]], "start": 8, "speed": 0.08}, "facing": 180, "look": [-33.5, 1.0, 2.0]},
            },
            "acts": {
                "girl": [{"kind": "point", "f": "@check", "target": [-33.5, 1.0, 3.0], "len": 24}],
            },
            "raw": {
                "tags": ["exit:hero@0-14", "exit:girl@0-14"],
                "doors": shed_door_open,
                "wallClocks": [{"at": [-33.5, 3.2, 3.15], "facing": 0, "size": 1.6, "hour": 11.33, "minute": 20}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}, {"id": "hero", "f": [8, "end"]}]},
        },
        # 15 Slams door shut & bolts Milo inside! (lock +Z cam facing:0; Nora slightly offset so door stays visible!)
        "15": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [-33.0, 0.0, 4.0], "facing": 0, "h": 2.2, "min_d": 5.2}, "blend": 0.16, "azimuth": 8, "azimuthTo": -6, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-33.5, 0.0, 1.6], "facing": 0, "look": "girl"},
                "girl": {"at": [-32.4, 0.0, 4.3], "facing": 135, "look": [-33.5, 1.0, 3.0]},
            },
            "acts": {
                "girl": [{"kind": "press", "f": "@slammed", "target": [-33.5, 1.1, 3.0], "len": 20}, {"kind": "expr", "f": "@bolted", "expr": "angry"}],
                "hero": [{"kind": "expr", "f": "@slammed", "expr": "shock"}],
            },
            "raw": {
                "tags": ["occluded:hero@0-end", "exit:girl@0-10"],
                "doors": shed_door_slam,
                "wallClocks": [{"at": [-33.5, 3.2, 3.15], "facing": 0, "size": 1.6, "hour": 11.33, "minute": 20}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}]},
        },
        # 16 Nora runs East to Cole [-23, 0, 5] -> "Cole promised to keep me safe"
        "16": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [-24.0, 0.0, 5.2], "facing": 0, "h": 2.2, "min_d": 6.8}, "blend": 0.16, "azimuth": -6, "azimuthTo": 8, "elevation": 9, "elevationTo": 6, "fov": 58, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "girl": {"walk": {"via": [[-26.2, 0.0, 5.2], [-24.2, 0.0, 5.2]], "start": 0, "speed": 0.07, "gait": "run"}, "facing": -70, "look": "cole"},
                "cole": {"at": [-22.4, 0.0, 5.2], "facing": 70, "look": "girl"},
            },
            "acts": {
                "cole": [{"kind": "wave", "f": "@safe", "len": 22}],
            },
            "raw": {
                "tags": ["exit:girl@0-34", "exit:cole@0-12"],
                "soulFlames": [
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.9]]},
                    {"actor": "cole", "color": "#5ce6ff", "glow": [[0, 1.0]], "light": True},
                ],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}, {"id": "cole", "f": [8, "end"]}]},
        },
        # 17 Cole bragging inside cheering crowd [-22.4, 0, 5.2]
        "17": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:npc1,cole", "blend": 0.20, "azimuth": 8, "azimuthTo": -6, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "cole": {"at": [-22.4, 0.0, 5.2], "facing": 0, "look": "cam"},
                "npc1": {"at": [-24.2, 0.0, 5.2], "facing": -40, "look": "cole"},
                "npc2": {"at": [-20.6, 0.0, 5.2], "facing": 40, "look": "cole"},
            },
            "acts": {
                "cole": [{"kind": "laugh", "f": "@bragging", "len": 24}],
                "npc1": [{"kind": "wave", "f": "@cheering", "len": 24}],
                "npc2": [{"kind": "wave", "f": "@cheering", "len": 24}],
            },
            "raw": {
                "soulFlames": [{"actor": "cole", "color": "#5ce6ff", "glow": [[0, 1.0]], "light": True}],
            },
            "compose": {"open": False, "see": [{"id": "cole", "f": [8, "end"]}, {"id": "npc1", "f": [8, "end"]}]},
        },
        # 18 Hero punches bolted oak shed door [-34, 0, 3] & breaks out!
        "18": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [-33.5, 0.0, 4.2], "facing": 0, "h": 2.2, "min_d": 5.4}, "blend": 0.16, "azimuth": -10, "azimuthTo": 6, "elevation": 8, "elevationTo": 5, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "shake": [{"f": 28, "amp": 0.14, "len": 8}],
            "figs": {
                "hero": {"walk": {"via": [[-33.5, 0.0, 2.0], [-33.5, 0.0, 4.8]], "start": 28, "speed": 0.10, "gait": "run"}, "facing": 0, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "punch", "f": 4, "target": [-33.5, 1.1, 3.0], "n": 2}, {"kind": "expr", "f": "@punched", "expr": "angry"}],
            },
            "raw": {
                "tags": ["occluded:hero@0-28", "exit:hero@0-12"],
                "doors": shed_door_break,
                "bursts": [{"f": 28, "at": [-33.5, 1.0, 3.2], "colors": ["#b8905a", "#6e4e2a"], "n": 14, "speed": 2.6}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [30, "end"]}]},
        },
        # 19 11:55 Sprint East down lit cobble avenue [-24.2 -> -19.2, z=5.5] (azimuthTo: -16° aims East so 20 never falls BEHIND)!
        "19": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [-21.6, 0.0, 5.5], "facing": 0, "h": 2.2, "min_d": 8.6}, "blend": 0.16, "azimuth": 6, "azimuthTo": -16, "elevation": 8, "elevationTo": 5, "fov": 62, "fovTo": 56, "headroom": 0.22},
            "speedlines": {"dir": "radial", "keys": [[0, 0.35], [40, 0.6], [70, 0.0]], "n": 20, "centre": [50, 46]},
            "figs": {
                "hero": {"walk": {"via": [[-24.2, 0.0, 5.5], [-19.2, 0.0, 5.5]], "start": 0, "speed": 0.08, "gait": "run"}, "facing": -75, "look": [-8.0, 1.2, 5.5]},
            },
            "raw": {
                "tags": ["exit:hero@0-12"],
                "wallClocks": [{"at": [-22.0, 4.2, 2.5], "facing": 0, "size": 2.0, "hour": 11.92, "minute": 55}],
                "soulFlames": [{"actor": "hero", "color": "#ff88c0", "glow": [[0, 0.55]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}]},
        },
        # 20 ZONE 4: Midnight Clock Tower Square [62, 0, 5] — Nora proud beside Cole w/ gold flame
        "20": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,cole", "blend": 0.16, "azimuth": -8, "azimuthTo": 8, "elevation": 10, "elevationTo": 6, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "girl": {"at": [61.5, 0.0, 5.0], "facing": -25, "look": "cam"},
                "cole": {"at": [63.5, 0.0, 5.0], "facing": 25, "look": "cam"},
                "hero": {"at": [58.5, 0.0, 5.5], "facing": -70, "look": "girl"},
                "mia": {"at": [56.8, 0.0, 5.6], "facing": -45, "look": "hero"},
            },
            "acts": {
                "girl": [{"kind": "expr", "f": "@proud", "expr": "happy"}],
                "cole": [{"kind": "pose", "f": "@golden", "len": 24}],
            },
            "raw": {
                "tags": ["exit:girl@0-16", "exit:cole@0-16"],
                "wallClocks": [{"at": [62.5, 7.2, 0.15], "facing": 0, "size": 2.6, "hour": 11.98, "minute": 59}],
                "soulFlames": [
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 1.0]], "light": True},
                    {"actor": "cole", "color": "#5ce6ff", "glow": [[0, 1.0]], "light": True},
                    {"actor": "hero", "color": "#ff88c0", "glow": [[0, 0.5]]},
                ],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}, {"id": "cole", "f": [8, "end"]}]},
        },
        # 21 Cole laughs coldly, drops ring, walks off east!
        "21": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,cole", "blend": 0.22, "azimuth": 6, "azimuthTo": -6, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "girl": {"at": [61.5, 0.0, 5.0], "facing": -75, "look": "cole"},
                "cole": {"walk": {"via": [[63.5, 0.0, 5.0], [67.0, 0.0, 5.4]], "start": "@walked", "speed": 0.10}, "facing": -90, "look": "cam"},
                "hero": {"at": [58.5, 0.0, 5.5], "facing": -80, "look": "girl"},
                "mia": {"at": [56.8, 0.0, 5.6], "facing": -45, "look": "hero"},
            },
            "props": [{"id": "trch1", "item": "lantern", "heldBy": "cole"}],
            "acts": {
                "cole": [{"kind": "laugh", "f": "@laughed", "len": 20}],
                "girl": [{"kind": "expr", "f": "@tossed", "expr": "shock"}],
            },
            "raw": {
                "items": [{"item": "lantern", "f": "@tossed", "from": [63.2, 1.0, 5.0], "land": [63.0, 0.0, 5.5], "arc": 0.45}],
                "wallClocks": [{"at": [62.5, 7.2, 0.15], "facing": 0, "size": 2.6, "hour": 11.99, "minute": 59.5}],
                "soulFlames": [
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.9], [40, 0.3]]},
                    {"actor": "cole", "color": "#5ce6ff", "glow": [[0, 1.0]]},
                ],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}]},
        },
        # 22 DONG #1 — Realizing he never cared, Nora's bright flame goes cinder gray
        "22": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "girl", "blend": 0.22, "azimuth": -6, "azimuthTo": 6, "elevation": 6, "elevationTo": 4, "fov": 46, "fovTo": 42, "headroom": 0.22},
            "figs": {
                "girl": {"at": [61.5, 0.0, 5.0], "facing": 0, "look": "cam"},
                "hero": {"at": [58.5, 0.0, 5.5], "facing": -80, "look": "girl"},
                "mia": {"at": [56.8, 0.0, 5.6], "facing": -45, "look": "hero"},
            },
            "acts": {
                "girl": [{"kind": "expr", "f": "@gray", "expr": "sad"}, {"kind": "badge", "f": "@dong", "len": 28, "badge": "!"}],
            },
            "raw": {
                "bells": [{"at": [62, 9, -1], "facing": "north", "attach": "ceiling", "rings": [4]}],
                "wallClocks": [{"at": [62.5, 7.2, 0.15], "facing": 0, "size": 2.6, "hour": 12.0, "minute": 0}],
                "soulFlames": [{"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.65], [24, 0.0]], "scale": [[0, 0.8], [26, 0.35]]}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}]},
        },
        # 23 DONG #2 — Street lamps go black & grass cracks spread under Nora [61..63, -1, 4..6]
        "23": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "girl", "blend": 0.22, "azimuth": 8, "azimuthTo": -6, "elevation": 14, "elevationTo": 18, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "girl": {"at": [62.0, 0.0, 5.0], "facing": 0, "look": "cam"},
                "hero": {"at": [58.5, 0.0, 5.5], "facing": -80, "look": "girl"},
                "mia": {"at": [56.8, 0.0, 5.6], "facing": -45, "look": "hero"},
            },
            "acts": {
                "girl": [{"kind": "shrug", "f": "@cracking", "len": 22}],
            },
            "raw": {
                "bells": [{"at": [62, 9, -1], "facing": "north", "attach": "ceiling", "rings": [4]}],
                "waves": [{"cells": blackout_z4, "from": "flame-town", "to": "flame-open"}],
                "blockfx": [{"from": [61, -1, 4], "to": [63, -1, 6], "taps": [20], "glassy": 28, "stagger": 3}],
                "outlines": [{"from": [61, -1, 4], "to": [63, -1, 6], "color": "#ff4040", "f": 20, "width": 0.04}],
                "soulFlames": [{"actor": "girl", "glow": [[0, 0.0]]}, {"actor": "hero", "color": "#ff9e5a", "glow": [[0, 0.5]]}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}]},
        },
        # 24 DONG #3 — Shy Mia begs beside Milo [56.8..58.5]
        "24": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:mia,hero", "blend": 0.16, "azimuth": -6, "azimuthTo": 6, "elevation": 8, "elevationTo": 5, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"at": [58.5, 0.0, 5.5], "facing": 70, "look": "mia"},
                "mia": {"at": [56.8, 0.0, 5.6], "facing": -70, "look": "hero"},
                "girl": {"at": [62.0, 0.0, 5.0], "facing": 0, "look": "cam"},
            },
            "acts": {
                "mia": [{"kind": "reach", "f": "@please", "target": [58.2, 1.0, 5.5], "len": 24}, {"kind": "expr", "f": "@please", "expr": "sad"}],
                "hero": [{"kind": "expr", "f": "@cried", "expr": "worried"}],
            },
            "raw": {
                "tags": ["exit:mia@0-12", "exit:hero@0-12"],
                "bells": [{"at": [62, 9, -1], "facing": "north", "attach": "ceiling", "rings": [4]}],
                "soulFlames": [{"actor": "mia", "color": "#7ce0ff", "glow": [[0, 0.35]]}, {"actor": "hero", "color": "#ff9e5a", "glow": [[0, 0.55]]}],
            },
            "compose": {"open": False, "see": [{"id": "mia", "f": [8, "end"]}, {"id": "hero", "f": [8, "end"]}]},
        },
        # 25 DONG #4 — Nora collapses on knees alone while neighbors watch!
        "25": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,npc1", "blend": 0.16, "azimuth": 10, "azimuthTo": -6, "elevation": 14, "elevationTo": 10, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "girl": {"at": [62.0, 0.0, 5.0], "facing": 0, "look": "cam"},
                "npc1": {"at": [64.8, 0.0, 5.4], "facing": 70, "look": "girl"},
                "npc2": {"at": [66.2, 0.0, 5.5], "facing": 65, "look": "girl"},
                "hero": {"at": [58.5, 0.0, 5.5], "facing": -70, "look": "girl"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 4, "len": 72, "ein": 2}, {"kind": "headGrab", "f": "@knees", "len": 32}, {"kind": "expr", "f": "@knees", "expr": "sad"}],
            },
            "raw": {
                "tags": ["exit:girl@0-12", "exit:npc1@0-12"],
                "bells": [{"at": [62, 9, -1], "facing": "north", "attach": "ceiling", "rings": [4]}],
                "blockfx": [{"from": [61, -1, 4], "to": [63, -1, 6], "glassy": 2, "taps": [12, 26], "stagger": 2}],
                "bursts": [{"f": 10, "at": [62.0, 0.0, 5.0], "colors": ["#5a4632", "#477a3e"], "n": 10, "speed": 1.8}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}, {"id": "npc1", "f": [8, "end"]}]},
        },
        # 26 DONG #5 — Hero faces Mia (`eld1->mia->hero->girl` aligned East-West) under +Z camera!
        "26": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [59.5, 0.0, 5.0], "facing": 0, "h": 2.3, "min_d": 6.6}, "blend": 0.16, "azimuth": -6, "azimuthTo": 6, "elevation": 11, "elevationTo": 8, "fov": 58, "fovTo": 52, "headroom": 0.22},
            "speedlines": {"dir": "radial", "keys": [[24, 0.0], [42, 0.7], [70, 0.0]], "n": 22, "centre": [50, 46]},
            "figs": {
                "mia": {"at": [56.8, 0.0, 4.6], "facing": 65, "look": "eld1"},
                "eld1": {"at": [55.0, 0.0, 4.6], "facing": -65, "look": "mia"},
                "hero": {"walk": {"via": [[58.6, 0.0, 5.4], [60.8, 0.0, 5.2]], "start": "@sprinted", "speed": 0.14, "gait": "run"}, "facing": 65, "look": "mia"},
                "girl": {"at": [62.4, 0.0, 4.4], "facing": 0, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "place", "f": "@pushed", "target": [56.8, 1.0, 4.6]}],
                "mia": [{"kind": "wave", "f": "@pushed", "len": 16}],
            },
            "raw": {
                "tags": ["exit:hero@0-12", "exit:girl@0-12"],
                "bells": [{"at": [62, 9, -1], "facing": "north", "attach": "ceiling", "rings": [4]}],
                "soulFlames": [{"actor": "mia", "color": "#7ce0ff", "glow": [[0, 0.3], [22, 0.95]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}]},
        },
        # 27 LAST CHIME — Ground splits open cleanly (flame-open 4m pit!) -> high crane angle looks straight down into chasm!
        "27": {
            "set": "flame-open",
            "cam": {"shot": "wide", "subject": {"at": [61.4, 0.0, 4.6], "facing": 0, "h": 2.2, "min_d": 5.8}, "blend": 0.16, "azimuth": 4, "azimuthTo": -4, "elevation": 32, "elevationTo": 44, "fov": 58, "fovTo": 54, "headroom": 0.22},
            "shake": [{"f": 10, "amp": 0.16, "len": 12}],
            "figs": {
                "girl": {"walk": {"via": [[62.0, 0.0, 3.6], [62.0, 0.0, 4.5], [62.0, -4.0, 4.5]], "start": 2, "speed": 0.22}, "facing": 0},
                "hero": {"walk": {"via": [[60.4, 0.0, 4.6], [61.6, 0.0, 4.5], [61.8, -4.0, 4.5]], "start": 32, "speed": 0.24}, "facing": -70},
            },
            "raw": {
                "tags": ["airborne:girl@2-42", "airborne:hero@30-end", "occluded:hero@30-end", "exit:hero@0-12"],
                "bursts": [{"f": 8, "at": [62.0, 0.0, 4.6], "colors": ["#477a3e", "#5a4632"], "n": 18, "speed": 2.6}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [0, 34]}, {"name": "pit", "at": [62.0, 0.0, 4.6], "f": [6, "end"]}]},
        },
        # 28 ZONE 5 VOID (CUT #1, `maxCuts: 1`): Pitch-black Abyss Room at x=94, z=4.2 (`in_this_town_sad.m4a` starts!)
        "28": {
            "set": "flame-town",
            "cut": True,
            "cam": {"shot": "wide", "subject": "two:hero,girl", "azimuth": -8, "azimuthTo": 8, "elevation": 12, "elevationTo": 7, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "shake": [{"f": 4, "amp": 0.14, "len": 8}],
            "figs": {
                "hero": {"at": [95.0, 0.0, 4.4], "facing": 35, "look": "girl"},
                "girl": {"at": [93.2, 0.0, 4.0], "facing": -35, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "fallBack", "f": 2, "facing": -15}, {"kind": "expr", "f": 12, "expr": "shock"}],
                "girl": [{"kind": "sit", "f": 0, "len": 80, "ein": 1}, {"kind": "expr", "f": 6, "expr": "sad"}],
            },
            "raw": {
                "bursts": [{"f": 2, "at": [95.0, 0.2, 4.4], "colors": ["#6e6e72", "#4e4e54"], "n": 14, "speed": 2.0}],
                "soulFlames": [{"actor": "hero", "glow": [[0, 0.0]]}, {"actor": "girl", "glow": [[0, 0.0]]}],
            },
            "compose": {"see": [{"id": "hero"}, {"id": "girl"}]},
        },
        # 29 One lonely oak bench at z=2 behind [93..95, 0, 4] beside glowing cracked magma veins
        "29": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.26, "azimuth": 8, "azimuthTo": -8, "elevation": 14, "elevationTo": 8, "fov": 50, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "girl": {"at": [93.3, 0.0, 3.8], "facing": 0, "look": "cam"},
                "hero": {"at": [95.1, 0.0, 4.4], "facing": 75, "look": "girl"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 0, "len": 86, "ein": 1}, {"kind": "expr", "f": 4, "expr": "sad"}],
                "hero": [{"kind": "shrug", "f": "@quiet", "len": 22}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}, {"id": "hero", "f": [8, "end"]}]},
        },
        # 30 Nora stares with wet cheeks: "Why jump down for someone who locked you out?"
        "30": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": -6, "azimuthTo": 6, "elevation": 8, "elevationTo": 5, "fov": 48, "fovTo": 44, "headroom": 0.22},
            "figs": {
                "girl": {"at": [93.3, 0.0, 3.8], "facing": -45, "look": "hero"},
                "hero": {"at": [95.0, 0.0, 4.3], "facing": 65, "look": "girl"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 0, "len": 88, "ein": 1}, {"kind": "expr", "f": "@wet", "expr": "sad"}],
                "hero": [{"kind": "expr", "f": "@locked", "expr": "worried"}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}, {"id": "hero", "f": [8, "end"]}]},
        },
        # 31 Hero wipes bruised hands & snaps: "Why did you trap me?"
        "31": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": 6, "azimuthTo": -6, "elevation": 8, "elevationTo": 5, "fov": 48, "fovTo": 44, "headroom": 0.22},
            "figs": {
                "girl": {"at": [93.3, 0.0, 3.8], "facing": -45, "look": "hero"},
                "hero": {"at": [94.8, 0.0, 3.8], "facing": 45, "look": "girl"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 0, "len": 84, "ein": 1}],
                "hero": [{"kind": "brushShoulder", "f": "@wiped", "len": 22}, {"kind": "expr", "f": "@snapped", "expr": "angry"}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 32 Quiet drift -> voice breaks
        "32": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": -6, "azimuthTo": 4, "elevation": 10, "elevationTo": 6, "fov": 48, "fovTo": 44, "headroom": 0.22},
            "figs": {
                "girl": {"at": [93.3, 0.0, 3.8], "facing": 0, "look": "cam"},
                "hero": {"at": [94.8, 0.0, 3.8], "facing": 0, "look": "cam"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 0, "len": 88, "ein": 1}, {"kind": "headDrop", "f": "@broke", "len": 28}],
                "hero": [{"kind": "sit", "f": 0, "len": 88, "ein": 1}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}, {"id": "hero", "f": [8, "end"]}]},
        },
        # 33 Confession: "Nobody liked the real me"
        "33": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": 4, "azimuthTo": -4, "elevation": 7, "elevationTo": 4, "fov": 46, "fovTo": 42, "headroom": 0.22},
            "figs": {
                "girl": {"at": [93.3, 0.0, 3.8], "facing": -30, "look": "hero"},
                "hero": {"at": [94.8, 0.0, 3.8], "facing": 35, "look": "girl"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 0, "len": 90, "ein": 1}, {"kind": "wipeBrow", "f": "@cried", "len": 24}, {"kind": "expr", "f": "@nobody", "expr": "sad"}],
                "hero": [{"kind": "sit", "f": 0, "len": 90, "ein": 1}, {"kind": "expr", "f": "@choose", "expr": "worried"}],
            },
            "compose": {"open": False, "see": [{"id": "girl", "f": [8, "end"]}, {"id": "hero", "f": [8, "end"]}]},
        },
        # 34 "You were always the one I looked for."
        "34": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": -4, "azimuthTo": 4, "elevation": 7, "elevationTo": 4, "fov": 46, "fovTo": 42, "headroom": 0.22},
            "figs": {
                "girl": {"at": [93.3, 0.0, 3.8], "facing": -40, "look": "hero"},
                "hero": {"at": [94.8, 0.0, 3.8], "facing": 40, "look": "girl"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 0, "len": 92, "ein": 1}],
                "hero": [{"kind": "sit", "f": 0, "len": 92, "ein": 1}, {"kind": "talk", "f": "@always", "len": 26}, {"kind": "expr", "f": "@looked", "expr": "happy"}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 35 Slides closer, holds both hands!
        "35": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": 4, "azimuthTo": -4, "elevation": 7, "elevationTo": 4, "fov": 46, "fovTo": 42, "headroom": 0.22},
            "figs": {
                "girl": {"walk": {"via": [[93.3, 0.0, 3.8], [93.45, 0.0, 3.8]], "start": 4, "speed": 0.04}, "facing": -40, "look": "hero"},
                "hero": {"at": [94.55, 0.0, 3.8], "facing": 40, "look": "girl"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 0, "len": 88, "ein": 1}, {"kind": "reach", "f": "@held", "target": [94.05, 0.72, 3.8], "len": 28}],
                "hero": [{"kind": "sit", "f": 0, "len": 88, "ein": 1}, {"kind": "reach", "f": "@held", "target": [93.95, 0.72, 3.8], "len": 28}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "offset": [0, 0.68, 0.24], "color": "#ff88c0", "glow": [[0, 0.0], [45, 0.35]]},
                    {"actor": "girl", "offset": [0, 0.68, 0.24], "color": "#ffd25a", "glow": [[0, 0.0], [45, 0.35]]},
                ],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 36 GOLDEN-PINK HALO EXPLOSION + TWIN SOULLINK TETHER!
        "36": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": -6, "azimuthTo": 6, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "girl": {"at": [93.45, 0.0, 3.8], "facing": -25, "look": "hero"},
                "hero": {"at": [94.55, 0.0, 3.8], "facing": 25, "look": "girl"},
            },
            "acts": {
                "girl": [{"kind": "sit", "f": 0, "len": 84, "ein": 1}, {"kind": "expr", "f": "@exploded", "expr": "excited"}, {"kind": "badge", "f": "@halo", "len": 38, "badge": "heart"}],
                "hero": [{"kind": "sit", "f": 0, "len": 84, "ein": 1}, {"kind": "expr", "f": "@exploded", "expr": "excited"}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "offset": [0, 0.68, 0.24], "color": "#ff6cc4", "glow": [[0, 0.2], [18, 1.0]], "scale": [[0, 0.5], [18, 0.95]], "light": True},
                    {"actor": "girl", "offset": [0, 0.68, 0.24], "color": "#ffdb58", "glow": [[0, 0.2], [18, 1.0]], "scale": [[0, 0.5], [18, 0.95]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "yOffset": 0.68, "color": "#ff70c8", "glow": [[0, 0.1], [18, 1.0]]}],
                "bursts": [{"f": "@exploded", "at": [94.0, 0.85, 3.8], "colors": ["#ff70c8", "#ffe066", "#ffffff"], "n": 20, "speed": 2.5}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 37 Void floor erupts upward in golden light!
        "37": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [94.0, 1.0, 3.8], "facing": 0, "h": 2.6, "min_d": 6.6}, "blend": 0.16, "azimuth": 6, "azimuthTo": 0, "elevation": 10, "elevationTo": 18, "fov": 58, "fovTo": 54, "headroom": 0.28},
            "speedlines": {"dir": "down", "keys": [[0, 0.2], [20, 0.9], [75, 0.7]], "n": 26},
            "figs": {
                "girl": {"walk": {"via": [[93.6, 0.0, 3.8], [93.6, 2.4, 3.8]], "start": 16, "speed": 0.14, "arc": 0.4}, "facing": 0},
                "hero": {"walk": {"via": [[94.4, 0.0, 3.8], [94.4, 2.4, 3.8]], "start": 16, "speed": 0.14, "arc": 0.4}, "facing": 0},
            },
            "raw": {
                "tags": ["airborne:girl@12-end", "airborne:hero@12-end", "exit:girl@12-35", "exit:hero@12-35"],
                "soulFlames": [
                    {"actor": "hero", "color": "#ff6cc4", "glow": [[0, 1.0]], "light": True},
                    {"actor": "girl", "color": "#ffdb58", "glow": [[0, 1.0]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff70c8", "glow": [[0, 1.0]]}],
                "bursts": [{"f": 16, "at": [94.0, 0.5, 3.8], "colors": ["#ffe066", "#ff70c8"], "n": 22, "speed": 3.0}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [0, 30]}, {"id": "girl", "f": [0, 30]}]},
        },
        # 38 ZONE 6 RETURN (Continuous glide West back into Clock Plaza [62, 0, 5]!): final bell note echoes!
        "38": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.16, "azimuth": -8, "azimuthTo": 8, "elevation": 12, "elevationTo": 7, "fov": 56, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[62.8, 1.6, 4.8], [62.8, 0.0, 4.8]], "start": 2, "speed": 0.14}, "facing": 0, "look": "cam"},
                "girl": {"walk": {"via": [[61.2, 1.6, 4.8], [61.2, 0.0, 4.8]], "start": 2, "speed": 0.14}, "facing": 0, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": 24, "expr": "shock"}],
                "girl": [{"kind": "expr", "f": 24, "expr": "shock"}],
            },
            "raw": {
                "tags": ["airborne:hero@0-22", "airborne:girl@0-22", "exit:hero@0-14", "exit:girl@0-14"],
                "bells": [{"at": [62, 9, -1], "facing": "north", "attach": "ceiling", "rings": [2]}],
                "wallClocks": [{"at": [62.5, 7.2, 0.15], "facing": 0, "size": 2.6, "hour": 12.0, "minute": 0}],
                "bursts": [{"f": 4, "at": [62.0, 0.3, 4.8], "colors": ["#6e6e72", "#ffe066"], "n": 18, "speed": 2.4}],
                "soulFlames": [
                    {"actor": "hero", "color": "#ff6cc4", "glow": [[0, 1.0]], "light": True},
                    {"actor": "girl", "color": "#ffdb58", "glow": [[0, 1.0]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff70c8", "glow": [[0, 1.0]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"id": "girl", "f": [12, "end"]}]},
        },
        # 39 Down there felt forever -> 1 second above ground
        "39": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": 8, "azimuthTo": -8, "elevation": 9, "elevationTo": 5, "fov": 50, "fovTo": 45, "headroom": 0.22},
            "figs": {
                "hero": {"at": [62.8, 0.0, 4.8], "facing": 35, "look": "girl"},
                "girl": {"at": [61.2, 0.0, 4.8], "facing": -35, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@one", "expr": "excited"}],
                "girl": [{"kind": "expr", "f": "@one", "expr": "happy"}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "color": "#ff6cc4", "glow": [[0, 1.0]], "light": True},
                    {"actor": "girl", "color": "#ffdb58", "glow": [[0, 1.0]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff70c8", "glow": [[0, 1.0]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 40 Shocked neighbors staring at brighter-than-daylight halo!
        "40": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:girl,hero", "blend": 0.24, "azimuth": -8, "azimuthTo": 8, "elevation": 11, "elevationTo": 7, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [62.8, 0.0, 4.8], "facing": 10, "look": "cam"},
                "girl": {"at": [61.2, 0.0, 4.8], "facing": -10, "look": "cam"},
                "npc1": {"at": [64.8, 0.0, 5.2], "facing": 80, "look": "hero"},
                "mia": {"at": [59.2, 0.0, 5.2], "facing": -80, "look": "girl"},
            },
            "acts": {
                "npc1": [{"kind": "badge", "f": "@stared", "len": 30, "badge": "!"}],
                "mia": [{"kind": "expr", "f": "@climbed", "expr": "shock"}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "color": "#ff6cc4", "glow": [[0, 1.0]], "light": True},
                    {"actor": "girl", "color": "#ffdb58", "glow": [[0, 1.0]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff70c8", "glow": [[0, 1.0]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 41 Mum & Dad rush forward weeping & crush them in long hugs!
        "41": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": {"at": [62.0, 0.0, 4.9], "facing": 0, "h": 2.0, "min_d": 6.4}, "blend": 0.20, "azimuth": 6, "azimuthTo": -6, "elevation": 8, "elevationTo": 5, "fov": 60, "fovTo": 56, "headroom": 0.22},
            "figs": {
                "hero": {"at": [62.8, 0.0, 4.8], "facing": -20, "look": "mum"},
                "girl": {"at": [61.2, 0.0, 4.8], "facing": 20, "look": "dad"},
                "mum": {"walk": {"via": [[64.6, 0.0, 5.2], [63.8, 0.0, 5.0]], "start": 2, "speed": 0.08}, "facing": 75, "look": "hero"},
                "dad": {"walk": {"via": [[59.4, 0.0, 5.2], [60.2, 0.0, 5.0]], "start": 2, "speed": 0.08}, "facing": -75, "look": "girl"},
            },
            "acts": {
                "mum": [{"kind": "reach", "f": "@hugs", "target": [62.9, 1.1, 4.8], "len": 30}, {"kind": "expr", "f": "@weeping", "expr": "happy"}],
                "dad": [{"kind": "reach", "f": "@hugs", "target": [61.1, 1.1, 4.8], "len": 30}, {"kind": "expr", "f": "@weeping", "expr": "happy"}],
                "hero": [{"kind": "badge", "f": "@hugs", "len": 36, "badge": "heart"}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "color": "#ff6cc4", "glow": [[0, 1.0]], "light": True},
                    {"actor": "girl", "color": "#ffdb58", "glow": [[0, 1.0]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff70c8", "glow": [[0, 1.0]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 42 Return glide along open +Z avenue straight back to Z1 Moonlit Street [x=0, z=4..5]!
        "42": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,girl", "blend": 0.24, "azimuth": 8, "azimuthTo": -6, "elevation": 12, "elevationTo": 6, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[-0.85, 0.0, 4.8], [-0.85, 0.0, 5.2]], "start": 0, "speed": 0.04}, "facing": -10, "look": "girl"},
                "girl": {"walk": {"via": [[0.85, 0.0, 4.8], [0.85, 0.0, 5.2]], "start": 0, "speed": 0.04}, "facing": 15, "look": "hero"},
            },
            "acts": {
                "girl": [{"kind": "shove", "f": "@bumped", "target": [-0.5, 1.0, 5.0]}, {"kind": "expr", "f": "@smile", "expr": "happy"}],
                "hero": [{"kind": "expr", "f": "@smile", "expr": "happy"}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "color": "#ff88c0", "glow": [[0, 0.95]], "light": True},
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.95]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff80c4", "glow": [[0, 0.95]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, "end"]}]},
        },
        # 43 CLOSER LOOP (== 01 FRAME 0): Exact match "[43]...and that is why -> [01] In this town..."!
        "43": {
            "set": "flame-town",
            "cam": {"shot": "wide", "subject": "two:hero,girl", "blend": 0.22, "azimuth": -10, "azimuthTo": -10, "elevation": 9, "elevationTo": 9, "fov": 52, "fovTo": 52, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-0.85, 0.0, 4.2], "facing": 0, "look": "cam"},
                "girl": {"at": [0.85, 0.0, 4.2], "facing": 0, "look": "cam"},
            },
            "acts": {
                "girl": [{"kind": "expr", "f": "@grinned", "expr": "happy"}],
                "hero": [{"kind": "expr", "f": "@why", "expr": "happy"}, {"kind": "badge", "f": "@alive", "len": 32, "badge": "heart"}],
            },
            "raw": {
                "soulFlames": [
                    {"actor": "hero", "color": "#ff88c0", "glow": [[0, 0.95]], "light": True},
                    {"actor": "girl", "color": "#ffd25a", "glow": [[0, 0.95]], "light": True},
                ],
                "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff80c4", "glow": [[0, 0.85]]}],
            },
            "compose": {"see": [{"id": "hero"}, {"id": "girl"}]},
        },
    }

    out = {
        "continuous": True,
        "maxCuts": 1,
        "shader": "default",
        "cameraStyle": "in-this-town",
        "captions": {"style": "mc-pixel", "y": 0.715, "size": 1.05, "letterCase": "upper", "motion": "on-beat"},
        "cast": cast,
        "shots": shots,
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(shots)} shots)")
    return out


if __name__ == "__main__":
    build()
