#!/usr/bin/env python3
"""
build_autokey.py — anim/autokey.json for `in-this-town-nobody-ever-sees-me-leave`.

Channel identity: in-this-town (mc-pixel captions at y 0.715, InThisTownMusic.aac, 0-1 cut max).
Camera brain: cam_director.py shot presets, chained from the previous live pose, one hard cut only.
Every beat sits in its own physical pocket so SCENE_REUSE can never trigger.

Act words in `f: "@word"` are resolved by autokey.py against the word-aligned narration.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

CAST = {
    "kid":   {"mob": "player", "skin": "wide/itt_red", "h": 1.8, "motion": "vanilla"},
    "mayor": {"mob": "villager", "overlays": ["type/plains", "profession/cartographer"], "h": 1.95},
    "lum":   {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "farmer":{"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "smith": {"mob": "villager", "overlays": ["type/plains", "profession/toolsmith"], "h": 1.95},
    "w1":    {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "w2":    {"mob": "villager", "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "w3":    {"mob": "villager", "overlays": ["type/plains", "profession/weaponsmith"], "h": 1.95},
}

SHOTS = {
    # ------------------------------------------------------------------ 01 HOOK (the rule, stated by showing it)
    "01": {
        "set": "town-gate",
        "cam": {"shot": "wide", "subject": "kid", "azimuth": -18, "azimuthTo": 10,
                "elevation": 8, "elevationTo": 6, "fov": 52, "fovTo": 46},
        "figs": {
            "kid":   {"at": [0.6, 0.0, 3.0], "facing": 0, "look": "cam"},
            "mayor": {"at": [6.9, 0.0, 3.3], "facing": 250, "look": "kid"},
            "farmer":{"at": [-6.2, 0.0, 2.6], "facing": 90},
            "w1":    {"at": [-3.4, 0.0, -3.2], "facing": 160},
        },
        "acts": {
            "kid":   [{"kind": "wave", "f": 6, "len": 22}, {"kind": "talk", "f": 20, "len": 40}],
            "mayor": [{"kind": "armsCrossed", "f": 10, "len": 60}],
            "farmer":[{"kind": "handsBehindBack", "f": 4, "len": 70}],
        },
        "compose": {"see": [{"id": "kid"}, {"name": "gate", "at": [0, 3, 0]}], "open": False},
    },

    # ------------------------------------------------------------------ 02 HOOK (torch + the road out)
    "02": {
        "set": "town-gate",
        "cam": {"shot": "medium", "subject": "kid", "blend": 0.3, "azimuth": 14, "azimuthTo": -8,
                "fov": 44, "fovTo": 40},
        "figs": {"kid": {"at": [0.0, 0.0, 6.5], "facing": 0, "look": "cam"}},
        "acts": {"kid": [{"kind": "talk", "f": 4, "len": 36},
                         {"kind": "lift", "f": "@torch", "len": 26, "side": "r"},
                         {"kind": "walk", "f": 40, "len": 30}]},
        "compose": {"see": [{"id": "kid", "min": 0.22}, {"name": "road", "at": [0, 0, 14]}], "open": False},
    },

    # ------------------------------------------------------------------ 03 SETUP (the mayor blocks the gate)
    "03": {
        "set": "town-gate",
        "cam": {"shot": "two_shot", "subject": "two:kid,mayor", "blend": 0.32,
                "azimuth": -16, "azimuthTo": 12, "fov": 46, "fovTo": 42},
        "figs": {
            "kid":   {"at": [0.9, 0.0, 4.2], "facing": 20, "look": "mayor"},
            "mayor": {"at": [3.4, 0.0, 3.1], "facing": 200, "look": "kid"},
        },
        "acts": {
            "mayor": [{"kind": "talk", "f": 2, "len": 40}, {"kind": "point", "f": "@gate", "len": 30, "target": [0.0, 1.2, 0.0]}],
            "kid":   [{"kind": "talk", "f": "@nights", "len": 34}, {"kind": "expr", "f": "@asked", "expr": "worried"}],
        },
        "compose": {"see": [{"id": "kid"}, {"id": "mayor"}], "open": False},
    },

    # ------------------------------------------------------------------ 04 SETUP (the lantern goes out)
    "04": {
        "set": "town-gate",
        "cam": {"shot": "face_closeup", "subject": "face:mayor", "blend": 0.28,
                "azimuth": 10, "azimuthTo": -8, "fov": 42, "fovTo": 38},
        "figs": {
            "mayor": {"at": [3.4, 0.0, 3.1], "facing": 200, "look": "kid"},
            "kid":   {"at": [1.1, 0.0, 4.4], "facing": 20, "look": "mayor"},
        },
        "acts": {
            "mayor": [{"kind": "headDrop", "f": "@out", "len": 24}, {"kind": "pose", "f": "@out", "len": 40, "joints": {"head": [0, 0.35]}}],
            "kid":   [{"kind": "expr", "f": "@out", "expr": "shock"}, {"kind": "doubleTake", "f": "@out+6", "len": 20}],
        },
        "raw": {"tags": ["exit:mayor@10-end"]},
        "compose": {"see": [{"id": "mayor", "min": 0.3}], "open": False},
    },

    # ------------------------------------------------------------------ 05 COMPLICATION (the road is easy at first)
    "05": {
        "set": "night-road",
        "cam": {"shot": "medium", "subject": "kid", "blend": 0.3, "azimuth": -14, "azimuthTo": 10,
                "fov": 44, "fovTo": 40},
        "figs": {"kid": {"at": [0.0, 0.0, 9.0], "facing": 0}},
        "acts": {"kid": [{"kind": "walk", "f": 0, "len": 120, "speed": 0.05},
                         {"kind": "expr", "f": "@music", "expr": "happy"}]},
        "compose": {"see": [{"id": "kid", "min": 0.20}], "open": True},
    },

    # ------------------------------------------------------------------ 06 COMPLICATION (looking back)
    "06": {
        "set": "night-road",
        "cam": {"shot": "over_shoulder", "subject": "kid", "blend": 0.34,
                "azimuth": 128, "azimuthTo": 108, "fov": 46, "fovTo": 42},
        "figs": {"kid": {"at": [0.0, 0.0, 13.0], "facing": 0, "look": [0.0, 1.2, 2.0]}},
        "acts": {"kid": [{"kind": "lookUp", "f": "@behind", "len": 30},
                         {"kind": "expr", "f": "@behind", "expr": "worried"}]},
        "compose": {"see": [{"id": "kid", "min": 0.20}], "open": False},
    },

    # ------------------------------------------------------------------ 07 COMPLICATION (torch is 40 miles away)
    "07": {
        "set": "night-road",
        "cam": {"shot": "prop_closeup", "subject": {"at": [-3.0, 1.0, 8.0], "h": 1.2}, "blend": 0.3,
                "azimuth": 14, "azimuthTo": -6, "fov": 42, "fovTo": 34},
        "figs": {"kid": {"at": [0.0, 0.0, 15.0], "facing": 350, "look": [-3.0, 1.0, 8.0]}},
        "acts": {"kid": [{"kind": "point", "f": "@torch", "len": 30, "target": [-3.0, 1.0, 8.0]},
                         {"kind": "expr", "f": "@minute", "expr": "shock"}]},
        "compose": {"see": [{"id": "kid", "min": 0.12}], "open": False},
    },

    # ------------------------------------------------------------------ 08 ESCALATION (keeping step)
    "08": {
        "set": "night-road",
        "cam": {"shot": "track", "subject": "kid", "blend": 0.28, "azimuth": -6, "azimuthTo": 6,
                "fov": 46, "fovTo": 42},
        "figs": {
            "kid": {"walk": {"via": [[0.0, 0.0, 17.0], [0.0, 0.0, 23.0]], "start": 0, "speed": 0.11}},
        },
        "acts": {"kid": [{"kind": "panicJump", "f": "@faster", "len": 18},
                         {"kind": "expr", "f": "@faster", "expr": "worried"},
                         {"kind": "lookUp", "f": "@ran", "len": 24}]},
        "compose": {"see": [{"id": "kid", "min": 0.22}], "open": False},
    },

    # ------------------------------------------------------------------ 09 ESCALATION (the water shows it)
    "09": {
        "set": "night-road",
        "cam": {"shot": "wide", "subject": "two:kid,lum", "blend": 0.34,
                "azimuth": -30, "azimuthTo": 4, "elevation": 10, "elevationTo": 4, "fov": 54, "fovTo": 48},
        "figs": {
            "kid": {"at": [-5.2, 0.0, 33.0], "facing": 300, "look": "lum"},
            "lum": {"at": [-10.4, 0.0, 34.6], "facing": 120, "look": "kid"},
        },
        "acts": {
            "kid": [{"kind": "expr", "f": "@water", "expr": "shock"}],
            "lum": [{"kind": "pose", "f": 0, "len": 200, "joints": {"head": [0, 0.1]}}],
        },
        "compose": {"see": [{"id": "kid"}, {"id": "lum"}, {"name": "pool", "at": [-10, 0, 34]}], "open": False},
    },

    # ------------------------------------------------------------------ 10 TWIST (finger to the lips)
    "10": {
        "set": "night-road",
        "cam": {"shot": "face_closeup", "subject": "face:lum", "blend": 0.3,
                "azimuth": 12, "azimuthTo": -10, "fov": 42, "fovTo": 36},
        "figs": {
            "lum": {"at": [-10.4, 0.0, 34.6], "facing": 120, "look": "kid"},
            "kid": {"at": [-6.4, 0.0, 33.4], "facing": 300, "look": "lum"},
        },
        "acts": {
            "lum": [{"kind": "talk", "f": 2, "len": 30}, {"kind": "headShake", "f": "@mob", "len": 26},
                    {"kind": "expr", "f": "@mob", "expr": "neutral"}],
            "kid": [{"kind": "expr", "f": "@villager", "expr": "shock"}],
        },
        "raw": {"tags": ["exit:kid@0-end"]},
        "compose": {"see": [{"id": "lum", "min": 0.3}], "open": False},
    },

    # ------------------------------------------------------------------ 11 TWIST (he turns back toward the gate)
    "11": {
        "set": "night-road",
        "cam": {"shot": "two_shot", "subject": "two:kid,lum", "blend": 0.32,
                "azimuth": -14, "azimuthTo": 14, "fov": 46, "fovTo": 42},
        "figs": {
            "lum": {"walk": {"via": [[-9.4, 0.0, 35.4], [-8.2, 0.0, 33.0]], "start": 10, "speed": 0.07}},
            "kid": {"at": [-5.6, 0.0, 33.6], "facing": 285, "look": "lum"},
        },
        "acts": {"lum": [{"kind": "wave", "f": "@lips", "len": 24}],
                 "kid": [{"kind": "expr", "f": "@lips", "expr": "worried"}]},
        "compose": {"see": [{"id": "kid"}, {"id": "lum"}], "open": False},
    },

    # ------------------------------------------------------------------ 12 CHOICE (footprints, side by side)
    "12": {
        "set": "night-road",
        "cam": {"shot": "prop_closeup", "subject": {"at": [0.0, 0.2, 30.0], "h": 0.8}, "blend": 0.3,
                "azimuth": 18, "azimuthTo": -8, "elevation": 16, "elevationTo": 10, "fov": 44, "fovTo": 36},
        "figs": {"kid": {"at": [-1.2, 0.0, 31.6], "facing": 340, "look": [0.0, 0.2, 29.0]}},
        "acts": {"kid": [{"kind": "talk", "f": 2, "len": 40}, {"kind": "nod", "f": "@followed", "len": 22},
                         {"kind": "expr", "f": "@followed", "expr": "happy"}]},
        "raw": {"tags": ["exit:lum@0-end"]},
        "compose": {"see": [{"id": "kid", "min": 0.14}, {"name": "prints", "at": [0.0, 0.1, 29.0]}], "open": False},
    },

    # ------------------------------------------------------------------ 13 PAYOFF (sunrise, whole town awake)
    "13": {
        "set": "town-dawn",
        "cam": {"shot": "establishing", "subject": "kid", "blend": 0.34, "azimuth": -32, "azimuthTo": -12,
                "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 48},
        "figs": {
            "kid":   {"at": [0.4, 0.0, 3.6], "facing": 20, "look": "cam"},
            "mayor": {"at": [6.9, 0.0, 3.3], "facing": 250, "look": "kid"},
            "farmer":{"at": [-3.0, 0.0, 4.2], "facing": 40, "look": "kid"},
            "smith": {"at": [4.2, 0.0, 4.6], "facing": 330, "look": "kid"},
            "lum":   {"at": [-5.6, 0.0, 2.8], "facing": 60, "look": "kid"},
            "w1":    {"at": [2.2, 0.0, 6.4], "facing": 355},
            "w2":    {"at": [-1.8, 0.0, 7.2], "facing": 5},
            "w3":    {"at": [8.4, 0.0, 5.0], "facing": 300},
        },
        "acts": {
            "kid":   [{"kind": "wave", "f": "@sunrise", "len": 28}, {"kind": "expr", "f": "@sunrise", "expr": "happy"}],
            "mayor": [{"kind": "lift", "f": "@torch", "len": 30}],
            "farmer":[{"kind": "thumbsUp", "f": "@waiting", "len": 24}],
            "smith": [{"kind": "armsCrossed", "f": 6, "len": 90}],
            "lum":   [{"kind": "nod", "f": "@awake", "len": 20}],
        },
        "compose": {"see": [{"id": "kid"}, {"id": "mayor"}], "count": {"min": 6, "f": [12, "end"]}, "open": False},
    },

    # ------------------------------------------------------------------ 14 PAYOFF (the new torch)
    "14": {
        "set": "town-dawn",
        "cam": {"shot": "medium", "subject": "mayor", "blend": 0.28, "azimuth": 16, "azimuthTo": -6,
                "fov": 44, "fovTo": 40},
        "figs": {
            "mayor": {"at": [6.9, 0.0, 3.3], "facing": 250, "look": "kid"},
            "kid":   {"at": [4.4, 0.0, 3.9], "facing": 30, "look": "mayor"},
        },
        "acts": {
            "mayor": [{"kind": "talk", "f": 2, "len": 40}, {"kind": "give", "f": "@whenever", "len": 28, "to": "kid"}],
            "kid":   [{"kind": "reach", "f": "@whenever", "len": 26, "target": [5.6, 1.1, 3.6]},
                      {"kind": "expr", "f": "@whenever", "expr": "excited"}],
        },
        "compose": {"see": [{"id": "mayor"}, {"id": "kid"}], "open": False},
    },

    # ------------------------------------------------------------------ 15 PAYOFF (the lesson, on two faces)
    "15": {
        "set": "town-dawn",
        "cam": {"shot": "reaction_closeup", "subject": "face:kid", "blend": 0.3,
                "azimuth": -10, "azimuthTo": 8, "fov": 42, "fovTo": 36},
        "figs": {
            "kid":   {"at": [4.2, 0.0, 4.0], "facing": 25, "look": "mayor"},
            "mayor": {"at": [6.4, 0.0, 3.4], "facing": 250, "look": "kid"},
        },
        "acts": {
            "kid":   [{"kind": "expr", "f": "@alone", "expr": "sad"}, {"kind": "nod", "f": "@because", "len": 26}],
            "mayor": [{"kind": "talk", "f": 4, "len": 50}],
        },
        "compose": {"see": [{"id": "kid", "min": 0.3}], "open": False},
    },

    # ------------------------------------------------------------------ 16 END (loop back to the same gate framing)
    "16": {
        "set": "town-dawn",
        "cam": {"shot": "wide", "subject": "two:kid,mayor", "blend": 0.36,
                "azimuth": 10, "azimuthTo": -14, "elevation": 6, "elevationTo": 8, "fov": 46, "fovTo": 52},
        "figs": {
            "kid":   {"at": [0.8, 0.0, 3.2], "facing": 0, "look": "cam"},
            "mayor": {"at": [5.8, 0.0, 3.4], "facing": 260, "look": "kid"},
            "farmer":{"at": [-3.2, 0.0, 4.4], "facing": 35, "look": "kid"},
            "lum":   {"at": [-5.4, 0.0, 2.6], "facing": 60, "look": "kid"},
        },
        "acts": {
            "kid":   [{"kind": "talk", "f": 0, "len": 46}, {"kind": "wave", "f": "@subscribe", "len": 30}],
            "mayor": [{"kind": "wave", "f": "@together", "len": 26}],
        },
        "compose": {"see": [{"id": "kid"}, {"id": "mayor"}], "open": False},
    },
}

PROJECT = {
    "continuous": True,
    "maxCuts": 1,
    "shader": "default",
    "cameraStyle": "in-this-town",
    "captions": {"style": "mc-pixel", "y": 0.715, "size": 1.05, "letterCase": "upper", "motion": "on-beat"},
    "cast": CAST,
    "shots": SHOTS,
}


def main() -> None:
    (HERE / "autokey.json").write_text(json.dumps(PROJECT, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anim/autokey.json ({len(SHOTS)} shots, cast {len(CAST)})")

    proj = {
        "slug": "in-this-town-nobody-ever-sees-me-leave",
        "topic": "in-this-town",
        "stage": "public/mc-preview/in-this-town-nobody-ever-sees-me-leave",
        "voice": "audio/vo.wav",
        "comp": "InThisTownNobodyEverSeesMeLeave",
        "comp60": "InThisTownNobodyEverSeesMeLeave-60",
        "sections": {"1": ["01", "04"], "2": ["05", "08"], "3": ["09", "12"], "4": ["13", "16"]},
        "skins": {"kid": "wide/itt_red"},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {
            "continuous": True,
            "maxCuts": 1,
            "shader": "default",
            "cameraStyle": "in-this-town",
            "captions": {"style": "mc-pixel", "y": 0.715, "size": 1.05, "letterCase": "upper", "motion": "on-beat"},
        },
    }
    (HERE / "project.json").write_text(json.dumps(proj, indent=2) + "\n", encoding="utf-8")
    print("wrote anim/project.json")


if __name__ == "__main__":
    main()
