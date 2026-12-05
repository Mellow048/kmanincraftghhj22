#!/usr/bin/env python3
"""
build_autokey.py — anim/autokey.json + anim/project.json for `the-player-who-never-answered`.

Channel identity: server-lore (server-shaders, smp-pixel captions y 0.575 size 0.88, inOut glides,
chatHud, crouch + badge acts, up_happy.m4a <-> up_sad.m4a, 3-cut budget).

Spine: hook -> wrong label -> IRL secret -> cruel break -> owner `!` -> rally -> homecoming -> story CTA.
Every beat sits in its own pocket (spawn sign wall / plaza / half-built house / rebuilt door), so
SCENE_REUSE cannot fire; each character that is on screen stays on (`exit:` tags when a body changes place).
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

CAST = {
    "finn":   {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "bro":    {"mob": "player", "skin": "wide/server_hero", "h": 1.45, "baby": False},
    "owner":  {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
    "mom":    {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
    "bully":  {"mob": "player", "skin": "wide/server_bully", "h": 1.8},
    "grief":  {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
    "fa":     {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "fb":     {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
    "fc":     {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
    "v1":     {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
}

SHOTS = {
    # ------------------------------------------------------------ 01 HOOK (sign, Finn, the plaza)
    "01": {
        "set": "server-spawn",
        "cam": {"shot": "wide", "subject": "finn", "azimuth": -18, "azimuthTo": 8,
                "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 46},
        "figs": {
            "finn":  {"at": [0.0, 0.0, -4.0], "facing": 180, "look": "cam"},
            "mom":   {"at": [-4.6, 0.0, 0.6], "facing": 20, "look": "finn"},
            "owner": {"at": [3.4, 0.0, -1.2], "facing": 340, "look": "finn"},
        },
        "acts": {
            "finn":  [{"kind": "talk", "f": 2, "len": 40}, {"kind": "handsBehindBack", "f": "@never", "len": 30}],
            "mom":   [{"kind": "wave", "f": "@day", "len": 22}],
            "owner": [{"kind": "armsCrossed", "f": 6, "len": 60}],
        },
        "raw": {"chatHud": {"lines": [{"f": 8, "sender": "Maya", "senderColor": "#55ffff", "text": "hey finn!"},
                                      {"f": 26, "text": "Finn joined the game"},
                                      {"f": 40, "sender": "Kai", "senderColor": "#ff5555", "text": "of course"}]}},
        "compose": {"see": [{"id": "finn"}, {"name": "sign", "at": [0.0, 1.9, -9.0]}], "open": True},
    },

    # ------------------------------------------------------------ 02 HOOK (the silence in chat)
    "02": {
        "set": "server-spawn",
        "cam": {"shot": "medium", "subject": "finn", "blend": 0.3, "azimuth": 14, "azimuthTo": -8,
                "fov": 44, "fovTo": 40},
        "figs": {"finn": {"at": [2.0, 0.0, -3.0], "facing": 175, "look": "cam"},
                 "mom":  {"at": [-4.4, 0.0, 0.4], "facing": 20, "look": "finn"}},
        "acts": {
            "finn": [{"kind": "talk", "f": 2, "len": 34}, {"kind": "expr", "f": "@rude", "expr": "sad"}],
            "mom":  [{"kind": "lookCam", "f": 10, "len": 40}],
        },
        "raw": {"chatHud": {"lines": [{"f": 6, "sender": "Maya", "senderColor": "#55ffff", "text": "you there?"},
                                      {"f": 20, "sender": "Kai", "senderColor": "#ff5555", "text": "still nothing"},
                                      {"f": 34, "text": "( Finn stores his blocks )"}]}},
        "compose": {"see": [{"id": "finn"}, {"id": "mom", "min": 0.15}], "open": False},
    },

    # ------------------------------------------------------------ 03 LABEL (the sign at spawn)
    "03": {
        "set": "server-spawn",
        "cam": {"shot": "over_shoulder", "subject": "finn", "blend": 0.32, "azimuth": 130, "azimuthTo": 112,
                "fov": 46, "fovTo": 42},
        "figs": {
            "finn":  {"at": [0.0, 0.0, -5.0], "facing": 0, "look": [0.0, 1.9, -9.0]},
            "bully": {"at": [2.2, 0.0, -6.4], "facing": 10, "look": "finn"},
        },
        "acts": {
            "finn":  [{"kind": "talk", "f": 2, "len": 30}, {"kind": "doubleTake", "f": "@sign", "len": 22}],
            "bully": [{"kind": "talk", "f": "@sign", "len": 30}, {"kind": "armsCrossed", "f": 20, "len": 40}],
        },
        "raw": {"chatHud": {"lines": [{"f": 10, "sender": "Kai", "senderColor": "#ff5555", "text": "the rude one lol"},
                                      {"f": 30, "sender": "Maya", "senderColor": "#55ffff", "text": "...that isn't fair"}]}},
        "compose": {"see": [{"id": "finn", "min": 0.18}, {"name": "sign", "at": [0.0, 1.9, -9.0], "min": 0.16}], "open": False},
    },

    # ------------------------------------------------------------ 04 SECRET (IRL: two people, one account)
    "04": {
        "set": "finn-room",
        "cam": {"shot": "two_shot", "subject": "two:finn,bro", "blend": 0.36,
                "azimuth": -14, "azimuthTo": 12, "elevation": 3, "elevationTo": 2, "fov": 44, "fovTo": 40},
        "figs": {
            "finn": {"at": [-0.9, 0.0, 0.6], "facing": 20, "look": "bro"},
            "bro":  {"at": [0.9, 0.0, 0.6], "facing": 200, "look": "finn"},
        },
        "acts": {
            "finn": [{"kind": "talk", "f": 2, "len": 40}, {"kind": "sigh", "f": "@isn", "len": 26},
                     {"kind": "expr", "f": "@isn", "expr": "sad"}],
            "bro":  [{"kind": "nod", "f": "@brother", "len": 24}, {"kind": "lookUp", "f": "@night", "len": 30}],
        },
        "raw": {"atmo": {"under": 0.0, "density": 0.010, "glow": 0.9}},
        "compose": {"see": [{"id": "finn"}, {"id": "bro"}], "open": False},
    },

    # ------------------------------------------------------------ 05 CRUEL (the griefed house)
    "05": {
        "set": "finn-house",
        "cam": {"shot": "dolly_focus", "subject": "finn", "blend": 0.34,
                "azimuth": -42, "azimuthTo": 20, "elevation": 7, "elevationTo": 3, "fov": 46, "fovTo": 38},
        "figs": {
            "finn":  {"at": [-6.0, 0.0, 6.5], "facing": 0, "look": [-6.0, 1.0, 11.0]},
            "grief": {"at": [3.0, 0.0, 3.0], "facing": 200, "look": "finn"},
        },
        "acts": {
            "finn":  [{"kind": "expr", "f": "@broke", "expr": "shock"}, {"kind": "fallBack", "f": "@took", "len": 20}],
            "grief": [{"kind": "talk", "f": "@took", "len": 26}],
        },
        "raw": {"atmo": {"under": 0.1, "density": 0.014, "cave": False}},
        "compose": {"see": [{"id": "finn"}, {"name": "chests", "at": [-6.0, 0.5, 11.0]}], "open": False},
    },

    # ------------------------------------------------------------ 06 HEARTBREAK (one word, then gone)
    "06": {
        "set": "finn-house",
        "cam": {"shot": "face_closeup", "subject": "face:finn", "blend": 0.3,
                "azimuth": 12, "azimuthTo": -10, "fov": 42, "fovTo": 36},
        "figs": {"finn": {"at": [-5.4, 0.0, 7.0], "facing": 10, "look": "cam"}},
        "acts": {
            "finn": [{"kind": "talk", "f": 2, "len": 30}, {"kind": "headDrop", "f": "@sorry", "len": 30},
                     {"kind": "expr", "f": "@sorry", "expr": "sad"}],
        },
        "raw": {"chatHud": {"lines": [{"f": 12, "sender": "Finn", "senderColor": "#aaaaaa", "text": "sorry"},
                                      {"f": 40, "text": "Finn left the game"}]}},
        "compose": {"see": [{"id": "finn", "min": 0.32}], "open": False},
    },

    # ------------------------------------------------------------ 07 OWNER (the `!` beat, 1-2s of silence)
    "07": {
        "set": "server-spawn",
        "cam": {"shot": "reaction_closeup", "subject": "face:owner", "blend": 0.38,
                "azimuth": 10, "azimuthTo": -8, "fov": 42, "fovTo": 36},
        "figs": {
            "owner": {"at": [-1.4, 0.0, 2.4], "facing": 150, "look": "cam"},
            "mom":   {"at": [1.6, 0.0, 1.2], "facing": 210, "look": "owner"},
        },
        "acts": {
            "owner": [{"kind": "talk", "f": 2, "len": 26}, {"kind": "badge", "f": "@clicked", "len": 44, "badge": "!"},
                      {"kind": "expr", "f": "@clicked", "expr": "shock"}, {"kind": "headGrab", "f": "@clicked", "len": 22}],
            "mom":   [{"kind": "talk", "f": "@messaged", "len": 30}],
        },
        "raw": {"chatHud": {"lines": [{"f": 8, "text": "Owner -> Finn: hey, you around?"},
                                      {"f": 30, "sender": "Finn", "senderColor": "#aaaaaa", "text": "( typing )"}]}},
        "compose": {"see": [{"id": "owner", "min": 0.3}], "open": False},
    },

    # ------------------------------------------------------------ 08 LABEL BREAKS (two logins, one account)
    "08": {
        "set": "server-spawn",
        "cam": {"shot": "two_shot", "subject": "two:owner,mom", "blend": 0.32,
                "azimuth": -16, "azimuthTo": 14, "fov": 46, "fovTo": 42},
        "figs": {
            "owner": {"at": [-1.2, 0.0, 2.0], "facing": 160, "look": "mom"},
            "mom":   {"at": [1.8, 0.0, 1.0], "facing": 200, "look": "owner"},
        },
        "acts": {
            "owner": [{"kind": "talk", "f": 2, "len": 40}, {"kind": "point", "f": "@login", "len": 28, "target": [0.0, 1.6, -9.0]}],
            "mom":   [{"kind": "crouch", "f": "@two", "len": 28, "n": 2}, {"kind": "expr", "f": "@login", "expr": "worried"}],
        },
        "raw": {"chatHud": {"lines": [{"f": 6, "text": "login 21:04  finn"},
                                      {"f": 18, "text": "login 16:12  finn"},
                                      {"f": 34, "sender": "Owner", "senderColor": "#ffaa00", "text": "two people"}]}},
        "compose": {"see": [{"id": "owner"}, {"id": "mom"}], "open": False},
    },

    # ------------------------------------------------------------ 09 CRUEL FLASHBACK (the break-in)
    "09": {
        "set": "finn-house",
        "cam": {"shot": "prop_closeup", "subject": {"at": [-6.0, 0.6, 11.0], "h": 0.9}, "blend": 0.34,
                "azimuth": 16, "azimuthTo": -8, "elevation": 14, "elevationTo": 8, "fov": 42, "fovTo": 34},
        "figs": {
            "grief": {"at": [3.0, 0.0, 3.2], "facing": 210, "look": [-6.0, 0.6, 11.0]},
            "finn":  {"at": [-7.6, 0.0, 10.0], "facing": 20, "look": "grief"},
        },
        "acts": {
            "grief": [{"kind": "place", "f": 6, "len": 24, "target": [0.0, 0.2, 6.0]},
                      {"kind": "talk", "f": "@broke", "len": 26}],
            "finn":  [{"kind": "expr", "f": "@floor", "expr": "sad"}],
        },
        "raw": {"atmo": {"under": 0.1, "density": 0.014}},
        "compose": {"see": [{"name": "chests", "at": [-6.0, 0.5, 11.0], "min": 0.24}, {"id": "finn", "min": 0.12}], "open": False},
    },

    # ------------------------------------------------------------ 10 RALLY (whole server, shulker boxes)
    "10": {
        "set": "spawn-rally",
        "cam": {"shot": "establishing", "subject": "owner", "blend": 0.38,
                "azimuth": -30, "azimuthTo": -12, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 48},
        "figs": {
            "owner": {"at": [1.8, 0.0, 2.4], "facing": 20, "look": "cam"},
            "fa":    {"at": [-3.0, 0.0, -1.0], "facing": 30, "look": "owner"},
            "fb":    {"at": [4.6, 0.0, -1.4], "facing": 340, "look": "owner"},
            "fc":    {"at": [-5.0, 0.0, 2.0], "facing": 60, "look": "owner"},
            "mom":   {"at": [3.0, 0.0, 4.6], "facing": 200, "look": "owner"},
            "v1":    {"at": [-2.0, 0.0, 5.2], "facing": 180, "look": "owner"},
        },
        "acts": {
            "owner": [{"kind": "talk", "f": 2, "len": 40}, {"kind": "armsUp", "f": "@whole", "len": 30}],
            "fa":    [{"kind": "carry", "f": 8, "len": 40, "item": "shulker_box"}],
            "fb":    [{"kind": "place", "f": "@rebuilt", "len": 26}],
        },
        "raw": {"chatHud": {"lines": [{"f": 4, "text": "Maya joined the game"},
                                      {"f": 12, "text": "Kai joined the game"},
                                      {"f": 22, "text": "7 players are online"},
                                      {"f": 38, "sender": "Kai", "senderColor": "#ff5555", "text": "my bad. i'll help"}]}},
        "compose": {"see": [{"id": "owner"}], "count": {"min": 5, "f": [12, "end"]}, "open": False},
    },

    # ------------------------------------------------------------ 11 RALLY (names on the door)
    "11": {
        "set": "spawn-rally",
        "cam": {"shot": "prop_closeup", "subject": {"at": [0.0, 1.4, 9.0], "h": 1.2}, "blend": 0.32,
                "azimuth": 12, "azimuthTo": -6, "elevation": 10, "elevationTo": 6, "fov": 40, "fovTo": 34},
        "figs": {
            "mom":  {"at": [-2.6, 0.0, 6.4], "facing": 190, "look": [0.0, 1.4, 9.0]},
            "fa":   {"at": [2.4, 0.0, 6.6], "facing": 170, "look": [0.0, 1.4, 9.0]},
        },
        "acts": {
            "mom": [{"kind": "place", "f": 6, "len": 26, "target": [-2.0, 1.5, 9.0]}],
            "fa":  [{"kind": "wave", "f": "@brand", "len": 22}],
        },
        "raw": {"signs": [{"id": "name-l", "text": "FINN", "at": [-2.0, 1.45, 8.7], "f": [12, "end"]},
                          {"id": "name-r", "text": "BRO", "at": [2.0, 1.45, 8.7], "f": [12, "end"]}]},
        "compose": {"see": [{"name": "door", "at": [0.0, 1.4, 9.0], "min": 0.26}], "open": False},
    },

    # ------------------------------------------------------------ 12 PAYOFF (Finn logs back in)
    "12": {
        "set": "spawn-rally",
        "cam": {"shot": "two_shot", "subject": "two:finn,owner", "blend": 0.34,
                "azimuth": -14, "azimuthTo": 14, "fov": 46, "fovTo": 42},
        "figs": {
            "finn":  {"at": [-1.4, 0.0, 4.2], "facing": 20, "look": "owner"},
            "owner": {"at": [1.6, 0.0, 2.6], "facing": 200, "look": "finn"},
            "mom":   {"at": [-4.6, 0.0, 3.4], "facing": 40, "look": "finn"},
        },
        "acts": {
            "finn":  [{"kind": "expr", "f": "@home", "expr": "shock"}, {"kind": "expr", "f": "@welcome", "expr": "happy"},
                      {"kind": "talk", "f": "@first", "len": 30}],
            "owner": [{"kind": "nod", "f": "@welcome", "len": 24}, {"kind": "wave", "f": "@home", "len": 22}],
        },
        "raw": {"chatHud": {"lines": [{"f": 4, "text": "Finn joined the game"},
                                      {"f": 14, "sender": "Kai", "senderColor": "#ff5555", "text": "welcome home finn"},
                                      {"f": 26, "sender": "Finn", "senderColor": "#aaaaaa", "text": "this is the first time anyone asked my name"}]}},
        "compose": {"see": [{"id": "finn"}, {"id": "owner"}], "open": False},
    },

    # ------------------------------------------------------------ 13 CTA (loop the spawn sign)
    "13": {
        "set": "spawn-rally",
        "cam": {"shot": "wide", "subject": "finn", "blend": 0.36,
                "azimuth": 10, "azimuthTo": -16, "elevation": 6, "elevationTo": 9, "fov": 46, "fovTo": 52},
        "figs": {
            "finn":  {"at": [0.0, 0.0, -4.4], "facing": 175, "look": "cam"},
            "owner": {"at": [2.4, 0.0, -2.0], "facing": 200, "look": "finn"},
            "mom":   {"at": [-4.0, 0.0, -1.6], "facing": 20, "look": "finn"},
        },
        "acts": {
            "finn":  [{"kind": "talk", "f": 0, "len": 44}, {"kind": "wave", "f": "@subscribe", "len": 30}],
            "owner": [{"kind": "wave", "f": "@subscribe", "len": 26}],
        },
        "raw": {"signs": [{"id": "spawn-renamed", "text": "FINN + BRO", "at": [0.0, 1.95, -8.7], "f": [26, "end"]}],
                "chatHud": {"lines": [{"f": 30, "sender": "Kai", "senderColor": "#ff5555", "text": "asked his name, btw"}]}},
        "compose": {"see": [{"id": "finn"}, {"name": "sign", "at": [0.0, 1.9, -9.0]}], "open": False},
    },
}

PROJECT = {
    "continuous": True,
    "maxCuts": 3,
    "shader": "server-shaders",
    "cameraStyle": "server-lore",
    "captions": {"style": "smp-pixel", "y": 0.575, "size": 0.88, "letterCase": "upper",
                 "accentColor": "#ffd84d", "motion": "on-beat"},
    "cast": CAST,
    "shots": SHOTS,
}


def main() -> None:
    (HERE / "autokey.json").write_text(json.dumps(PROJECT, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anim/autokey.json ({len(SHOTS)} shots, cast {len(CAST)})")
    proj = {
        "slug": "the-player-who-never-answered",
        "topic": "server-lore",
        "stage": "public/mc-preview/the-player-who-never-answered",
        "voice": "audio/vo.wav",
        "comp": "ThePlayerWhoNeverAnswered",
        "comp60": "ThePlayerWhoNeverAnswered-60",
        "sections": {"1": ["01", "04"], "2": ["05", "08"], "3": ["09", "11"], "4": ["12", "13"]},
        "skins": {"finn": "wide/server_hero", "owner": "wide/server_owner"},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {
            "continuous": True,
            "maxCuts": 3,
            "shader": "server-shaders",
            "cameraStyle": "server-lore",
            "captions": {"style": "smp-pixel", "y": 0.575, "size": 0.88, "letterCase": "upper",
                         "accentColor": "#ffd84d", "motion": "on-beat"},
        },
    }
    (HERE / "project.json").write_text(json.dumps(proj, indent=2) + "\n", encoding="utf-8")
    print("wrote anim/project.json")


if __name__ == "__main__":
    main()
