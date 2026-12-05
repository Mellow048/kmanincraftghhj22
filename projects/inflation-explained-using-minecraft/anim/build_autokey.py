#!/usr/bin/env python3
"""
build_autokey.py — anim/autokey.json + anim/project.json for `inflation-explained-using-minecraft`.

Channel identity: explainer (explainer-clean shader, clean-sans captions y 0.59, lateral slide camera,
explainer_bgm_loop.wav @ -12 dB, 6-cut budget).
Craft rules honoured per the playbook: two contrasting leads (Felint = CitizenLead, Sterling = EliteLead),
a physical metaphor moving on EVERY line (price board flips 10 -> 20 -> 5, pickaxe pyramid, emerald
fountain, balance), never two identical angles back to back, seamless-ish Frame-0 loop on the stall.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

CAST = {
    "felint":   {"mob": "player", "skin": "wide/felint", "h": 1.8},
    "sterling": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
    "sam":      {"mob": "player", "skin": "wide/explainer_sam", "h": 1.8},
    "maya":     {"mob": "player", "skin": "wide/explainer_maya", "h": 1.8},
    "builder":  {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
    "v1":       {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "v2":       {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "v3":       {"mob": "villager", "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "v4":       {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
}

# The price board is a 3D sign the renderer draws; the board flips on the emerald/vein words.
SHOTS = {
    # ---------------------------------------------------------------- 01 HOOK (price on screen from frame 0)
    "01": {
        "set": "market-square",
        "cam": {"shot": "two_shot", "subject": "two:felint,sterling", "azimuth": -16, "azimuthTo": 16,
                "elevation": 4, "elevationTo": 3, "fov": 46, "fovTo": 42},
        "figs": {
            "felint":   {"at": [0.0, 0.0, 1.4], "facing": 180, "look": "sterling"},
            "sterling": {"at": [0.0, 0.0, -3.4], "facing": 0, "look": "felint"},
        },
        "acts": {
            "felint":   [{"kind": "talk", "f": 2, "len": 44}, {"kind": "present", "f": "@ten", "len": 28, "target": [0.0, 1.3, 0.0]}],
            "sterling": [{"kind": "talk", "f": "@twenty", "len": 34}, {"kind": "expr", "f": "@twenty", "expr": "shock"}],
        },
        "raw": {"signs": [{"id": "price", "text": "10", "at": [0.0, 2.72, -0.55], "size": 1.5, "f": [0, "@twenty"]},
                          {"id": "price2", "text": "20", "at": [0.0, 2.72, -0.55], "size": 1.5, "f": ["@twenty", "end"]}]},
        "compose": {"see": [{"id": "felint"}, {"id": "sterling"}, {"name": "board", "at": [0.0, 2.7, -0.4]}], "open": True},
    },

    # ---------------------------------------------------------------- 02 SETUP (the stall, ten pickaxes)
    "02": {
        "set": "market-square",
        "cam": {"shot": "wide", "subject": "felint", "blend": 0.32, "azimuth": 14, "azimuthTo": -12,
                "elevation": 8, "elevationTo": 5, "fov": 52, "fovTo": 46},
        "figs": {
            "felint":   {"at": [0.0, 0.0, 1.4], "facing": 180, "look": "cam"},
            "sterling": {"at": [-3.0, 0.0, -2.6], "facing": 20, "look": "felint"},
            "v1":       {"at": [-6.4, 0.0, -1.2], "facing": 35, "look": "felint"},
        },
        "acts": {
            "felint": [{"kind": "handsBehindBack", "f": 4, "len": 40}, {"kind": "talk", "f": "@morning", "len": 34},
                       {"kind": "place", "f": "@pickaxes", "len": 26, "item": "diamond_pickaxe", "target": [-2.0, 1.3, -1.0]}],
            "sterling": [{"kind": "hipsHands", "f": 6, "len": 40}],
        },
        "compose": {"see": [{"id": "felint"}], "count": {"min": 2, "f": [10, "end"]}, "open": False},
    },

    # ---------------------------------------------------------------- 03 SETUP (Sterling needs one)
    "03": {
        "set": "market-square",
        "cam": {"shot": "over_shoulder", "subject": "sterling", "blend": 0.3, "azimuth": 132, "azimuthTo": 112,
                "fov": 46, "fovTo": 42},
        "figs": {
            "sterling": {"at": [-1.2, 0.0, -2.8], "facing": 10, "look": "felint"},
            "felint":   {"at": [0.6, 0.0, 1.2], "facing": 190, "look": "sterling"},
        },
        "acts": {
            "sterling": [{"kind": "talk", "f": 2, "len": 34}, {"kind": "present", "f": "@emeralds", "len": 30, "item": "emerald"}],
            "felint":   [{"kind": "nod", "f": "@mine", "len": 22}],
        },
        "raw": {"tags": ["exit:sterling@0-end"]},
        "compose": {"see": [{"id": "sterling", "min": 0.2}, {"id": "felint", "min": 0.18}], "open": False},
    },

    # ---------------------------------------------------------------- 04 METAPHOR 1 (the board moves: 10)
    "04": {
        "set": "market-square",
        "cam": {"shot": "prop_closeup", "subject": {"at": [0.0, 2.5, 0.0], "h": 0.9}, "blend": 0.3,
                "azimuth": 12, "azimuthTo": -8, "fov": 42, "fovTo": 34},
        "figs": {"felint": {"at": [-1.4, 0.0, 1.4], "facing": 170, "look": "cam"},
                 "sterling": {"at": [1.6, 0.0, -2.4], "facing": 350, "look": "cam"}},
        "acts": {"felint": [{"kind": "talk", "f": 2, "len": 40}, {"kind": "lift", "f": "@emerald", "len": 24}]},
        "raw": {"signs": [{"id": "price", "text": "10", "at": [0.0, 2.72, -0.55], "size": 1.5, "f": [0, "end"]}]},
        "compose": {"see": [{"name": "board", "at": [0.0, 2.7, -0.4], "min": 0.3}], "open": False},
    },

    # ---------------------------------------------------------------- 05 METAPHOR 2 (more emeralds appear)
    "05": {
        "set": "market-square",
        "cam": {"shot": "medium", "subject": "sterling", "blend": 0.28, "azimuth": -12, "azimuthTo": 10,
                "fov": 44, "fovTo": 40},
        "figs": {
            "sterling": {"at": [2.6, 0.0, -2.6], "facing": 340, "look": "cam"},
            "v1":       {"at": [-4.2, 0.0, -2.4], "facing": 30, "look": "felint"},
            "v2":       {"at": [5.4, 0.0, -1.6], "facing": 320, "look": "felint"},
        },
        "acts": {
            "sterling": [{"kind": "expr", "f": "@thirty", "expr": "excited"}, {"kind": "armsUp", "f": "@thirty", "len": 26}],
            "v1":       [{"kind": "lift", "f": "@everyone", "len": 24, "item": "emerald"}],
            "v2":       [{"kind": "lift", "f": "@huge", "len": 22, "item": "emerald"}],
        },
        "compose": {"see": [{"id": "sterling"}], "count": {"min": 3, "f": [12, "end"]}, "open": False},
    },

    # ---------------------------------------------------------------- 06 METAPHOR 3 (ten pickaxes, twelve buyers)
    "06": {
        "set": "market-square",
        "cam": {"shot": "wide", "subject": "felint", "blend": 0.34, "azimuth": -22, "azimuthTo": 6,
                "elevation": 9, "elevationTo": 5, "fov": 52, "fovTo": 46},
        "figs": {
            "felint":   {"at": [0.0, 0.0, 1.4], "facing": 180, "look": "cam"},
            "sterling": {"at": [-1.6, 0.0, -3.2], "facing": 20, "look": "felint"},
            "v1":       {"at": [-4.4, 0.0, -3.8], "facing": 25, "look": "felint"},
            "v2":       {"at": [3.6, 0.0, -4.0], "facing": 340, "look": "felint"},
            "v3":       {"at": [5.8, 0.0, -2.0], "facing": 320, "look": "felint"},
            "sam":      {"at": [-6.6, 0.0, -1.6], "facing": 40, "look": "felint"},
        },
        "acts": {
            "felint": [{"kind": "talk", "f": 2, "len": 40}, {"kind": "shrug", "f": "@same", "len": 26}],
            "v2":     [{"kind": "reach", "f": "@twelve", "len": 24, "target": [0.0, 1.25, -0.6]}],
            "v3":     [{"kind": "reach", "f": "@fifteen", "len": 22, "target": [0.0, 1.25, -0.6]}],
        },
        "compose": {"see": [{"id": "felint"}], "count": {"min": 5, "f": [10, "end"]}, "open": False},
    },

    # ---------------------------------------------------------------- 07 RESULT (the board hits 20)
    "07": {
        "set": "market-square",
        "cam": {"shot": "push", "subject": {"at": [0.0, 2.4, 0.0], "h": 1.1}, "blend": 0.3,
                "azimuth": -6, "azimuthTo": 6, "fov": 42, "fovTo": 36},
        "figs": {"felint": {"at": [-2.2, 0.0, 1.2], "facing": 160, "look": "cam"},
                 "sterling": {"at": [2.2, 0.0, -2.0], "facing": 350, "look": "cam"}},
        "acts": {
            "felint": [{"kind": "talk", "f": 2, "len": 44}, {"kind": "expr", "f": "@cheaper", "expr": "worried"}],
            "sterling": [{"kind": "expr", "f": "@pushed", "expr": "shock"}],
        },
        "raw": {"signs": [{"id": "price", "text": "20", "at": [0.0, 2.72, -0.55], "size": 1.5, "f": [0, "end"]}]},
        "compose": {"see": [{"name": "board", "at": [0.0, 2.7, -0.4]}, {"id": "felint"}], "open": False},
    },

    # ---------------------------------------------------------------- 08 DEFINITION (two faces, plain words)
    "08": {
        "set": "market-square",
        "cam": {"shot": "reaction_closeup", "subject": "face:sterling", "blend": 0.3,
                "azimuth": 10, "azimuthTo": -8, "fov": 42, "fovTo": 36},
        "figs": {
            "sterling": {"at": [1.2, 0.0, -2.4], "facing": 355, "look": "felint"},
            "felint":   {"at": [-0.6, 0.0, 1.2], "facing": 175, "look": "sterling"},
        },
        "acts": {
            "sterling": [{"kind": "nod", "f": "@inflation", "len": 26}, {"kind": "expr", "f": "@cheaper", "expr": "worried"}],
            "felint":   [{"kind": "talk", "f": 2, "len": 46}],
        },
        "raw": {"tags": ["exit:felint@0-end"]},
        "compose": {"see": [{"id": "sterling", "min": 0.3}], "open": False},
    },

    # ---------------------------------------------------------------- 09 CONTRAST (the flooded mine)
    "09": {
        "set": "mine-morning",
        "cam": {"shot": "wide", "subject": "sam", "blend": 0.36,
                "azimuth": -24, "azimuthTo": 12, "elevation": 10, "elevationTo": 4, "fov": 54, "fovTo": 48},
        "figs": {
            "sam":     {"at": [0.0, 0.0, 6.0], "facing": 0, "look": "cam"},
            "builder": {"at": [-4.2, 0.0, 3.4], "facing": 20, "look": "sam"},
        },
        "acts": {
            "sam":     [{"kind": "talk", "f": 2, "len": 36}, {"kind": "expr", "f": "@floods", "expr": "sad"},
                        {"kind": "point", "f": "@floods", "len": 28, "target": [0.0, 0.4, 12.0]}],
            "builder": [{"kind": "armsCrossed", "f": 4, "len": 50}],
        },
        "compose": {"see": [{"id": "sam"}, {"name": "seam", "at": [0.0, 0.8, 14.0]}], "open": False},
    },

    # ---------------------------------------------------------------- 10 CONTRAST (Felint cuts to five)
    "10": {
        "set": "market-square",
        "cam": {"shot": "two_shot", "subject": "two:felint,sterling", "blend": 0.34,
                "azimuth": 16, "azimuthTo": -14, "fov": 46, "fovTo": 42},
        "figs": {
            "felint":   {"at": [0.0, 0.0, 1.4], "facing": 180, "look": "sterling"},
            "sterling": {"at": [-1.4, 0.0, -3.0], "facing": 15, "look": "felint"},
        },
        "acts": {
            "felint":   [{"kind": "talk", "f": 2, "len": 40}, {"kind": "handsBehindBack", "f": "@five", "len": 30}],
            "sterling": [{"kind": "expr", "f": "@five", "expr": "happy"}],
        },
        "raw": {"signs": [{"id": "price", "text": "5", "at": [0.0, 2.72, -0.55], "size": 1.5, "f": [0, "end"]}]},
        "compose": {"see": [{"id": "felint"}, {"id": "sterling"}], "open": False},
    },

    # ---------------------------------------------------------------- 11 PAYOFF (price is a promise, not a fact)
    "11": {
        "set": "market-square",
        "cam": {"shot": "establishing", "subject": "felint", "blend": 0.32,
                "azimuth": -28, "azimuthTo": -10, "elevation": 9, "elevationTo": 5, "fov": 52, "fovTo": 46},
        "figs": {
            "felint":   {"at": [0.0, 0.0, 1.4], "facing": 180, "look": "cam"},
            "sterling": {"at": [2.8, 0.0, -2.4], "facing": 340, "look": "felint"},
            "sam":      {"at": [-3.2, 0.0, -2.6], "facing": 30, "look": "felint"},
            "maya":     {"at": [-5.6, 0.0, -0.8], "facing": 40, "look": "felint"},
        },
        "acts": {
            "felint": [{"kind": "talk", "f": 2, "len": 46}, {"kind": "present", "f": "@trade", "len": 28, "target": [0.0, 1.3, 0.0]}],
        },
        "raw": {"signs": [{"id": "price", "text": "20", "at": [0.0, 2.72, -0.55], "size": 1.5, "f": [0, "@today"]},
                          {"id": "price2", "text": "5", "at": [0.0, 2.72, -0.55], "size": 1.5, "f": ["@today", "end"]}]},
        "compose": {"see": [{"id": "felint"}, {"name": "board", "at": [0.0, 2.7, -0.4]}], "open": False},
    },

    # ---------------------------------------------------------------- 12 LOOP (Frame-0 staging again)
    "12": {
        "set": "market-square",
        "cam": {"shot": "two_shot", "subject": "two:felint,sterling", "blend": 0.36,
                "azimuth": 14, "azimuthTo": -16, "elevation": 3, "elevationTo": 4, "fov": 42, "fovTo": 46},
        "figs": {
            "felint":   {"at": [0.0, 0.0, 1.4], "facing": 180, "look": "sterling"},
            "sterling": {"at": [0.0, 0.0, -3.4], "facing": 0, "look": "felint"},
            "v1":       {"at": [-4.4, 0.0, -3.6], "facing": 25, "look": "felint"},
        },
        "acts": {
            "felint":   [{"kind": "talk", "f": 0, "len": 40}, {"kind": "wave", "f": "@subscribe", "len": 28}],
            "sterling": [{"kind": "lift", "f": "@pickaxe", "len": 26, "item": "diamond_pickaxe"}],
        },
        "raw": {"signs": [{"id": "price", "text": "10", "at": [0.0, 2.72, -0.55], "size": 1.5, "f": [0, "end"]}]},
        "compose": {"see": [{"id": "felint"}, {"id": "sterling"}], "open": False},
    },
}

PROJECT = {
    "continuous": True,
    "maxCuts": 6,
    "shader": "explainer-clean",
    "cameraStyle": "explainer",
    "captions": {"style": "clean-sans", "y": 0.59, "size": 1.0, "letterCase": "keep", "motion": "on-beat"},
    "cast": CAST,
    "shots": SHOTS,
}


def main() -> None:
    (HERE / "autokey.json").write_text(json.dumps(PROJECT, indent=2) + "\n", encoding="utf-8")
    print(f"wrote anim/autokey.json ({len(SHOTS)} shots, cast {len(CAST)})")
    proj = {
        "slug": "inflation-explained-using-minecraft",
        "topic": "explainer",
        "stage": "public/mc-preview/inflation-explained-using-minecraft",
        "voice": "audio/vo.wav",
        "comp": "InflationExplainedUsingMinecraft",
        "comp60": "InflationExplainedUsingMinecraft-60",
        "sections": {"1": ["01", "03"], "2": ["04", "06"], "3": ["07", "09"], "4": ["10", "12"]},
        "skins": {"felint": "wide/felint", "sterling": "wide/sterling"},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {
            "continuous": True,
            "maxCuts": 6,
            "shader": "explainer-clean",
            "cameraStyle": "explainer",
            "captions": {"style": "clean-sans", "y": 0.59, "size": 1.0, "letterCase": "keep", "motion": "on-beat"},
        },
    }
    (HERE / "project.json").write_text(json.dumps(proj, indent=2) + "\n", encoding="utf-8")
    print("wrote anim/project.json")


if __name__ == "__main__":
    main()
