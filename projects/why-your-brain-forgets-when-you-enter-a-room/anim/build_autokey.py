#!/usr/bin/env python3
"""Generate projects/why-your-brain-forgets-when-you-enter-a-room/anim/autokey.json (Explainer, seamless loop 01==15)."""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "autokey.json"


def build() -> dict:
    cast = {
        "hero": {"mob": "player", "skin": "wide/felint", "h": 1.8},
        "mod": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
        "builder": {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
    }

    sign_doorway = [{
        "at": [0.5, 2.7, 3.8],
        "facing": 180,
        "text": "DOORWAY\nEFFECT",
        "w": 2.1,
        "h": 0.95,
        "post": 0.0,
        "planks": "block/oak_planks",
        "lit": [[0, 0.9]],
    }]
    # Booth back walls are at z=0 (0.0..1.0), so signs at z=1.22 sit cleanly in front!
    sign_booths = [
        {"at": [13.8, 0.0, 1.22], "facing": 0, "text": "ROOM 1\nCAVE", "w": 1.75, "h": 0.85, "post": 2.05, "planks": "block/oak_planks", "lit": [[0, 0.95]]},
        {"at": [20.5, 0.0, 1.22], "facing": 0, "text": "ROOM 2\nHOME", "w": 1.75, "h": 0.85, "post": 2.05, "planks": "block/quartz_block", "lit": [[0, 0.95]]},
    ]

    house_chest_open = [{"at": [2, 0, 7], "facing": "west", "open": [[4, 0], [16, 1], [62, 1], [76, 0]]}]
    booth_chest = [{"at": [14, 0, 2], "facing": "south", "open": [[4, 0], [16, 1], [58, 1], [72, 0]]}]
    booth_chest_shut = [{"at": [14, 0, 2], "facing": "south", "open": [[0, 1], [28, 0]]}]
    booth_chest_reopen = [{"at": [14, 0, 2], "facing": "south", "open": [[0, 0], [32, 1]]}]

    house_door_open = [{"at": [0, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 0], [12, 1]]}]
    house_door_stays_open = [{"at": [0, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}]
    booth_door_cross = [{"at": [17, 0, 3], "hinge": "-z", "opens": "+x", "open": [[0, 0], [14, 1], [58, 1], [72, 0]]}]
    booth_door_lock = [{"at": [17, 0, 3], "hinge": "-z", "opens": "+x", "open": [[0, 1], [32, 0]]}]
    booth_door_back = [{"at": [17, 0, 3], "hinge": "-z", "opens": "+x", "open": [[0, 0], [18, 1]]}]

    shots = {
        # 01 COLD HOOK (== 15 END LOOP): Felint on oak cottage threshold w/ DOORWAY EFFECT sign
        "01": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [0.5, 0.0, 3.0], "h": 2.2, "facing": 180, "min_d": 7.0}, "azimuth": -10, "azimuthTo": 10, "elevation": 8, "elevationTo": 5, "fov": 50, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "hero": {"at": [0.5, 0.0, 2.8], "facing": 175, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "badge", "f": "@forgets", "len": 52, "badge": "?"}],
            },
            "raw": {"doors": house_door_stays_open, "signs": sign_doorway},
            "compose": {"see": [{"id": "hero"}]},
        },
        # 02 Walking into doorway and mind going blank
        "02": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [0.5, 0.0, 3.2], "h": 2.2, "facing": 180, "min_d": 7.2}, "blend": 0.32, "azimuth": 10, "azimuthTo": -10, "elevation": 6, "elevationTo": 4, "fov": 50, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[0.5, 0.0, 2.2], [0.5, 0.0, 3.4]], "start": 0, "speed": 0.06}, "facing": 165, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "shrug", "f": "@blank", "len": 28}, {"kind": "expr", "f": "@blank", "expr": "shock"}, {"kind": "badge", "f": "@blank", "len": 46, "badge": "?"}],
            },
            "raw": {"doors": house_door_open, "signs": sign_doorway},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}]},
        },
        # 03 Mining bright blue diamonds -> pickaxe SNAPS in half (dropped item + splinter burst!)
        "03": {
            "set": "room-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [-16.0, 0.0, 1.4], "h": 2.1, "facing": 0, "min_d": 7.2}, "azimuth": -12, "azimuthTo": 12, "elevation": 8, "elevationTo": 4, "fov": 52, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "hero": {"at": [-16.0, 0.0, 1.4], "facing": 145, "look": [-16.0, 1.4, -1.0]},
            },
            "props": [{"id": "pk1", "item": "diamond_pickaxe", "heldBy": "hero"}],
            "held": {"hero": [{"f": 0, "item": "pk1"}, {"f": "@snapped", "item": None}]},
            "acts": {
                "hero": [
                    {"kind": "mine", "f": 8, "target": [-16.0, 1.4, -1.0], "n": 2},
                    {"kind": "headGrab", "f": "@snapped", "len": 24},
                    {"kind": "expr", "f": "@snapped", "expr": "shock"},
                ],
            },
            "raw": {
                "bursts": [{"f": "@snapped", "at": [-16.0, 1.1, 0.6], "colors": ["#4de3e8", "#8c5a32"], "n": 10, "speed": 2.0}],
            },
            "compose": {"see": [{"id": "hero"}]},
        },
        # 04 Remembers crafting table at home & walks straight south out open cave mouth!
        "04": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": "hero", "blend": 0.34, "azimuth": 10, "azimuthTo": -10, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[-16.0, 0.0, 1.6], [-14.2, 0.0, 4.4]], "start": "@walked", "speed": 0.08}, "facing": 25, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "idea", "f": "@remembered", "len": 24}, {"kind": "expr", "f": "@remembered", "expr": "happy"}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [8, "end"]}]},
        },
        # 05 Steps through center oak doorway [0.5, 0, 4.5] & mind resets! (CUT 2 -> Home Doorway)
        "05": {
            "set": "room-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [0.5, 0.0, 4.0], "h": 2.0, "facing": 180, "min_d": 7.8}, "azimuth": -6, "azimuthTo": 6, "elevation": 4, "elevationTo": 2, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[0.5, 0.0, 1.8], [0.5, 0.0, 5.6]], "start": 0, "speed": 0.08}, "facing": 165, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "doubleTake", "f": "@reset"}, {"kind": "expr", "f": "@reset", "expr": "shock"}, {"kind": "badge", "f": "@reset", "len": 36, "badge": "?"}],
            },
            "raw": {"doors": house_door_open, "signs": sign_doorway},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}]},
        },
        # 06 Inside room: stares cluelessly at crafting table & opening chest right beside it! (CUT 3)
        "06": {
            "set": "room-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [1.0, 0.0, 6.6], "h": 2.0, "facing": -90, "min_d": 8.4}, "azimuth": -5, "azimuthTo": 5, "elevation": 6, "elevationTo": 4, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"at": [0.4, 0.0, 6.6], "facing": -90, "look": [2.5, 0.6, 6.5]},
            },
            "acts": {
                "hero": [{"kind": "shrug", "f": "@clueless", "len": 28}, {"kind": "expr", "f": "@stared", "expr": "worried"}],
            },
            "raw": {"chests": house_chest_open, "doors": house_door_stays_open},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"name": "table", "at": [3.08, 0.6, 6.5], "f": [10, "end"]}]},
        },
        # 07 Professor Sterling defends Felint ("Your brain does this automatically") w/ 3D Brain overhead! (CUT 4)
        "07": {
            "set": "room-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [17.3, 0.4, 4.7], "h": 2.4, "facing": 0, "min_d": 11.4}, "azimuth": -4, "azimuthTo": 4, "elevation": 9, "elevationTo": 6, "fov": 54, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "mod": {"at": [18.8, 0.0, 4.9], "facing": 145, "look": [17.5, 3.2, 2.8]},
                "hero": {"at": [15.7, 0.0, 4.9], "facing": -35, "look": "mod"},
            },
            "acts": {
                "mod": [{"kind": "headShake", "f": "@clumsy", "len": 22}, {"kind": "talk", "f": "@brain", "len": 28}, {"kind": "point", "f": "@brain", "target": [17.5, 3.2, 2.8], "len": 24}],
                "hero": [{"kind": "expr", "f": "@clumsy", "expr": "sad"}],
            },
            "raw": {
                "signs": sign_booths,
                "doors": booth_door_lock,
                "brains": [{"at": [17.5, 3.1, 2.8], "facing": 0, "scale": 1.25, "pulse": [[0, 0.2], [55, 0.85]], "alert": [[0, 0.1], [60, 0.65]]}],
            },
            "compose": {"open": False, "see": [{"id": "mod", "f": [10, "end"]}, {"id": "hero", "f": [10, "end"]}]},
        },
        # 08 Psychologists call this the DOORWAY EFFECT -> Brain pulses bright above doorway!
        "08": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [17.3, 0.3, 4.6], "h": 2.4, "facing": 0, "min_d": 9.4}, "blend": 0.30, "azimuth": 6, "azimuthTo": -6, "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "mod": {"at": [19.2, 0.0, 4.9], "facing": 40, "look": [17.5, 1.5, 3.5]},
                "hero": {"at": [15.4, 0.0, 4.9], "facing": -20, "look": "cam"},
            },
            "acts": {
                "mod": [{"kind": "point", "f": "@doorway", "target": [17.5, 1.5, 3.5], "len": 26}, {"kind": "expr", "f": "@effect", "expr": "excited"}],
                "hero": [{"kind": "badge", "f": "@effect", "len": 40, "badge": "!"}],
            },
            "raw": {
                "signs": sign_booths,
                "doors": booth_door_cross,
                "brains": [{"at": [17.5, 3.1, 2.8], "facing": 0, "scale": 1.25, "pulse": [[0, 0.8]], "alert": [[0, 0.95]]}],
            },
            "compose": {"open": False, "see": [{"id": "mod", "f": [10, "end"]}, {"id": "hero", "f": [10, "end"]}]},
        },
        # 09 Brain splits every day into separate room folders (ROOM 1 CAVE vs ROOM 2 HOME cleanly readable!)
        "09": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [17.3, 0.3, 4.6], "h": 2.4, "facing": 0, "min_d": 10.6}, "blend": 0.30, "azimuth": -6, "azimuthTo": 6, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "mod": {"at": [19.2, 0.0, 4.9], "facing": 20, "look": "cam"},
                "hero": {"at": [15.4, 0.0, 4.9], "facing": -20, "look": "cam"},
            },
            "acts": {
                "mod": [{"kind": "wave", "f": "@separate", "len": 22}],
                "hero": [{"kind": "expr", "f": "@folders", "expr": "happy"}],
            },
            "raw": {
                "signs": sign_booths,
                "doors": booth_door_cross,
                "brains": [{"at": [17.5, 3.1, 2.8], "facing": 0, "scale": 1.25, "pulse": [[0, 0.5]], "alert": [[0, 0.3]]}],
            },
            "compose": {"open": False, "see": [{"id": "mod", "f": [10, "end"]}, {"id": "hero", "f": [10, "end"]}]},
        },
        # 10 Tight push into ROOM 1 CAVE booth: diamonds & tools saved cleanly inside chest folder!
        "10": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [14.4, 0.0, 3.2], "h": 2.1, "facing": 0, "min_d": 7.6}, "blend": 0.30, "azimuth": 10, "azimuthTo": -2, "elevation": 9, "elevationTo": 5, "fov": 50, "fovTo": 45, "headroom": 0.22},
            "figs": {
                "hero": {"at": [15.6, 0.0, 4.2], "facing": 140, "look": [14.2, 0.8, 2.2]},
            },
            "props": [{"id": "pk2", "item": "diamond_pickaxe", "heldBy": "hero"}],
            "acts": {
                "hero": [{"kind": "place", "f": "@saved", "target": [14.2, 0.8, 2.2]}, {"kind": "expr", "f": "@diamonds", "expr": "happy"}],
            },
            "raw": {
                "chests": booth_chest,
                "signs": [sign_booths[0]],
                "waves": [{"cells": [[12, 1, 2, 18], [13, 0, 2, 30]], "from": "air", "to": "room-flash"}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"name": "chest", "at": [14.5, 0.6, 2.5], "f": [10, "end"]}]},
        },
        # 11 Walking through doorway signals your BRAIN -> 3D Brain flashes & erupts golden-pink when scene loads!
        "11": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [17.4, 0.4, 4.2], "h": 2.5, "facing": 0, "min_d": 10.4}, "blend": 0.30, "azimuth": 4, "azimuthTo": 8, "elevation": 9, "elevationTo": 6, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[15.2, 0.0, 3.5], [18.8, 0.0, 3.5]], "start": 0, "speed": 0.08}, "facing": -85, "look": "mod"},
                "mod": {"at": [19.6, 0.0, 4.9], "facing": 35, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@loaded", "expr": "shock"}],
                "mod": [{"kind": "idea", "f": "@signals", "len": 24}, {"kind": "badge", "f": "@signals", "len": 36, "badge": "!"}],
            },
            "raw": {
                "signs": sign_booths,
                "doors": booth_door_cross,
                "brains": [{"at": [17.5, 3.1, 2.8], "facing": 0, "scale": 1.32, "pulse": [[0, 0.2], [28, 1.0]], "alert": [[0, 0.1], [28, 1.0]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 12 Packs old cave folder into storage chest BEHIND closed wooden door!
        "12": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [17.6, 0.2, 4.6], "h": 2.3, "facing": 0, "min_d": 11.4}, "blend": 0.28, "azimuth": 4, "azimuthTo": -4, "elevation": 9, "elevationTo": 5, "fov": 54, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "mod": {"at": [18.3, 0.0, 4.9], "facing": 125, "look": [17.2, 1.1, 3.5]},
                "hero": {"at": [19.4, 0.0, 4.9], "facing": 25, "look": "cam"},
            },
            "acts": {
                "mod": [{"kind": "place", "f": "@closed", "target": [17.2, 1.1, 3.5]}],
                "hero": [{"kind": "expr", "f": "@behind", "expr": "worried"}],
            },
            "raw": {
                "chests": booth_chest_shut,
                "doors": booth_door_lock,
                "signs": sign_booths,
                "brains": [{"at": [17.5, 3.1, 2.8], "facing": 0, "scale": 1.25, "pulse": [[0, 0.3]], "alert": [[0, 0.2]]}],
            },
            "compose": {"open": False, "see": [{"id": "mod", "f": [10, "end"]}, {"id": "hero", "f": [10, "end"]}]},
        },
        # 13 Reaching back for thought takes effort!
        "13": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [18.0, 0.0, 4.4], "h": 2.2, "facing": 0, "min_d": 9.0}, "blend": 0.28, "azimuth": 4, "azimuthTo": 8, "elevation": 8, "elevationTo": 5, "fov": 50, "fovTo": 45, "headroom": 0.22},
            "figs": {
                "hero": {"at": [18.5, 0.0, 4.9], "facing": 125, "look": [17.2, 1.2, 3.5]},
                "mod": {"at": [19.9, 0.0, 4.9], "facing": 35, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "reach", "f": "@grabbing", "target": [17.2, 1.2, 3.5], "len": 26}, {"kind": "shrug", "f": "@effort", "len": 20}, {"kind": "badge", "f": "@effort", "len": 36, "badge": "?"}],
            },
            "raw": {
                "doors": booth_door_lock,
                "signs": sign_booths,
                "brains": [{"at": [17.5, 3.1, 2.8], "facing": 0, "scale": 1.25, "pulse": [[0, 0.4]], "alert": [[0, 0.2]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 14 Walk straight back out the doorway where the memory started -> AHA!
        "14": {
            "set": "room-main",
            "cam": {"shot": "wide", "subject": {"at": [17.2, 0.2, 4.2], "h": 2.3, "facing": 0, "min_d": 9.8}, "blend": 0.28, "azimuth": 6, "azimuthTo": -6, "elevation": 9, "elevationTo": 6, "fov": 52, "fovTo": 48, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[18.6, 0.0, 3.5], [15.4, 0.0, 3.5]], "start": 0, "speed": 0.08}, "facing": 85, "look": [14.2, 0.8, 2.2]},
                "mod": {"at": [19.4, 0.0, 4.9], "facing": 45, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "idea", "f": "@memory", "len": 24}, {"kind": "expr", "f": "@started", "expr": "excited"}, {"kind": "badge", "f": "@started", "len": 36, "badge": "!"}],
            },
            "raw": {
                "chests": booth_chest_reopen,
                "doors": booth_door_back,
                "signs": sign_booths,
                "brains": [{"at": [17.5, 3.1, 2.8], "facing": 0, "scale": 1.3, "pulse": [[0, 0.9]], "alert": [[0, 0.95]]}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "mod", "f": [10, "end"]}]},
        },
        # 15 CLOSER LOOP (== 01): Back at Oak Doorway w/ DOORWAY EFFECT sign ending "...blame the doorway and" -> 01!
        "15": {
            "set": "room-main",
            "cut": True,
            "cam": {"shot": "wide", "subject": {"at": [0.5, 0.0, 3.0], "h": 2.2, "facing": 180, "min_d": 7.0}, "azimuth": -10, "azimuthTo": -10, "elevation": 8, "elevationTo": 8, "fov": 50, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "hero": {"at": [0.5, 0.0, 2.8], "facing": 175, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "wave", "f": "@doorway", "len": 22}, {"kind": "expr", "f": "@blame", "expr": "happy"}],
            },
            "raw": {"doors": house_door_stays_open, "signs": sign_doorway},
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
