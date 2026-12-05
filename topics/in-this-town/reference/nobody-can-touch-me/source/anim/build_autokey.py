#!/usr/bin/env python3
"""Generate projects/in-this-town-nobody-can-touch-me/anim/autokey.json using cam_director (Sketch_Engine camera) + expr head bounce."""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "autokey.json"


def gold(pieces: list[str], f: int | str = 0) -> list[dict]:
    return [{"f": f, "tier": "gold", "pieces": pieces}]


def build() -> dict:
    # Shared street townsfolk on clear sidewalk pockets (never blocking Courtyard / Market / Vault sightlines)
    town_world_figs = {
        "v1": {"at": [-3.6, 0.0, 4.5], "facing": 0},
        "v2": {"at": [3.6, 0.0, 12.0], "facing": 180},
        "v3": {"at": [4.2, 0.0, 2.5], "facing": 0},
    }

    cast = {
        "hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
        "baby": {"mob": "player", "skin": "wide/itt_red", "h": 0.9, "baby": True},
        "pdad": {"mob": "piglin_brute", "h": 1.95},
        "pmum": {"mob": "piglin", "h": 1.95},
        "merc": {"mob": "piglin", "h": 1.95},
        "p1": {"mob": "piglin", "h": 1.95},
        "p2": {"mob": "piglin", "h": 1.95},
        "p3": {"mob": "piglin", "h": 1.95},
        "g1": {"mob": "piglin_brute", "h": 1.95},
        "g2": {"mob": "piglin_brute", "h": 1.95},
        "v1": {"mob": "piglin", "h": 1.95},
        "v2": {"mob": "piglin", "h": 1.95},
        "v3": {"mob": "piglin", "h": 1.95},
        "r1": {"mob": "player", "skin": "wide/steve", "h": 1.8},
        "r2": {"mob": "player", "skin": "wide/felint", "h": 1.8},
        "r3": {"mob": "player", "skin": "wide/mv_hero", "h": 1.8},
    }

    shots = {
        # ---------------- CLIP 01: HOOK (Enderman Parents DNA in Bastion Avenue) ----------------
        "01": {
            "set": "nether-town",
            "cam": {"shot": "two_shot", "subject": "two:hero,pmum", "azimuth": -12, "azimuthTo": 14, "elevation": 4, "elevationTo": 2, "fov": 44, "fovTo": 36},
            "figs": {
                "hero": {"at": [-0.6, 0.0, 9.2], "facing": -75, "look": "pmum"},
                "pmum": {"at": [0.7, 0.0, 9.5], "facing": 100, "look": "hero"},
                "pdad": {"at": [-1.5, 0.0, 7.6], "facing": -20, "look": "hero"},
                "p1": {"at": [1.6, 0.0, 7.2], "facing": 160, "look": "hero"},
                "p2": {"at": [-1.8, 0.0, 7.8], "facing": 10},
            },
            "acts": {
                "hero": [
                    {"kind": "wave", "f": "@hug-8", "len": 20},
                    {"kind": "expr", "f": "@hug", "expr": "happy"},
                    {"kind": "expr", "f": "@golden", "expr": "worried"},
                ],
                "pmum": [
                    {"kind": "expr", "f": "@hug-4", "expr": "worried"},
                    {"kind": "swordUp", "f": "@golden", "len": 26},
                    {"kind": "expr", "f": "@sword-2", "expr": "angry"},
                ],
            },
            "compose": {"see": [{"id": "hero"}, {"id": "pmum"}]},
        },
        "02": {
            "set": "nether-town",
            "cam": {"shot": "wide", "subject": "two:pdad,pmum", "azimuth": 12, "azimuthTo": -14, "elevation": 12, "elevationTo": 14, "fov": 56, "fovTo": 52, "blend": 0.32},
            "figs": {
                "hero": {"at": [-0.6, 0.0, 9.2], "facing": 15, "look": "cam"},
                "pmum": {"at": [0.7, 0.0, 9.5], "facing": -15},
                "pdad": {"at": [-1.5, 0.0, 7.6], "facing": -10},
                "p1": {"walk": {"via": [[2.2, 0.0, 7.6], [2.2, 0.0, 8.8]], "start": 4, "speed": 0.08}},
                "p2": {"walk": {"via": [[-2.6, 0.0, 8.2], [-2.4, 0.0, 9.0]], "start": 6, "speed": 0.06}},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": 4, "expr": "neutral"}],
                "p1": [{"kind": "swordUp", "f": "@Piglin", "len": 24}],
                "p2": [{"kind": "swordUp", "f": "@Nether", "len": 24}],
            },
            "compose": {"see": [{"id": "hero"}, {"id": "pmum"}], "count": {"min": 4, "f": [10, "end"]}},
        },
        "03": {
            "set": "nether-town",
            "cam": {
                "shots": [
                    {"shot": "face_closeup", "subject": "face:pmum", "blend": 0.26, "ease": "expoOut", "azimuth": 10, "azimuthTo": -8, "fov": 44, "fovTo": 38, "end": "@and"},
                    {"shot": "face_closeup", "subject": "face:pdad", "start": "@and", "blend": 0.28, "ease": "expoOut", "azimuth": -10, "azimuthTo": 10, "fov": 44, "fovTo": 38},
                ]
            },
            "figs": {
                "pmum": {"at": [0.7, 0.0, 9.5], "facing": 0, "look": "cam"},
                "pdad": {"at": [-1.2, 0.0, 9.0], "facing": 0, "look": "cam"},
                "hero": {"at": [-0.6, 0.0, 7.2], "facing": 0},
                "p1": {"at": [1.8, 0.0, 7.2], "facing": 0},
                "p2": {"at": [-2.8, 0.0, 7.2], "facing": 0},
            },
            "acts": {
                "pmum": [
                    {"kind": "expr", "f": "@mum", "expr": "happy"},
                    {"kind": "nod", "f": "@Piglin", "len": 14},
                ],
                "pdad": [
                    {"kind": "expr", "f": "@dad", "expr": "happy"},
                    {"kind": "nod", "f": "@Piglin#2", "len": 14},
                ],
            },
            "raw": {"tags": ["exit:pmum@0-8", "exit:pmum@24-end"]},
            "compose": {"see": [{"id": "pmum", "f": [10, "@and-4"]}, {"id": "pdad", "f": ["@dad", "end"]}]},
        },
        # ONE motivated hard cut to flashback: woven basket on the Bastion South Lava Harbor Dock (facing North toward street!)
        "04": {
            "set": "nether-town",
            "cut": True,
            "cam": {
                "shots": [
                    {"shot": "face_closeup", "subject": "face:baby", "azimuth": 0, "azimuthTo": 14, "elevation": 14, "elevationTo": 10, "fov": 44, "fovTo": 40, "headroom": 0.19, "end": "@basket"},
                    {"shot": "two_shot", "subject": "two:pdad,pmum", "start": "@basket", "blend": 0.36, "azimuth": -10, "azimuthTo": 12, "elevation": 10, "elevationTo": 6, "fov": 54, "fovTo": 48},
                ]
            },
            "figs": {
                "baby": {"at": [0.3, 0.0, 26.2], "facing": 0, "look": "cam"},
                "pdad": {"at": [-1.2, 0.0, 26.2], "facing": -55, "look": "baby"},
                "pmum": {"at": [1.8, 0.0, 26.2], "facing": 55, "look": "baby"},
            },
            "acts": {
                "baby": [
                    {"kind": "armsUp", "f": "@pulled", "len": 32},
                    {"kind": "expr", "f": "@baby", "expr": "happy"},
                ],
                "pdad": [
                    {"kind": "reach", "f": "@pulled", "len": 22, "target": [0.3, 0.65, 26.2]},
                    {"kind": "expr", "f": "@basket", "expr": "happy"},
                ],
                "pmum": [
                    {"kind": "reach", "f": "@basket", "len": 22, "target": [0.3, 0.65, 26.2]},
                    {"kind": "expr", "f": "@lava", "expr": "excited"},
                ],
            },
            "raw": {"tags": ["exit:baby@0-10", "exit:pdad@38-55", "exit:pmum@38-55", "ignore:v1", "ignore:v2", "ignore:v3"]},
            "compose": {"see": [{"id": "baby", "f": [0, "@basket-6"]}, {"id": "pdad", "f": ["@basket+10", "end"]}, {"id": "pmum", "f": ["@basket+10", "end"]}]},
        },
        # Continuous sweep back north from dock to Bastion Avenue & West Wing Dining Hall approach
        "05": {
            "set": "nether-town",
            "cam": {"shot": "two_shot", "subject": "two:hero,p1", "blend": 0.28, "ease": "expoOut", "azimuth": -10, "azimuthTo": 10, "elevation": 8, "elevationTo": 4, "fov": 50, "fovTo": 46},
            "figs": {
                "baby": {"at": [0.3, 0.0, 26.2], "facing": 0},
                "hero": {"walk": {"via": [[-1.0, 0.0, 10.5], [-1.8, 0.0, 10.6]], "start": "@golden", "speed": 0.10}, "facing": 15, "look": "p1"},
                "p1": {"at": [1.0, 0.0, 10.2], "facing": -15, "look": "hero"},
                "g1": {"at": [2.2, 0.0, 8.2], "facing": -20, "look": "hero"},
                "pdad": {"walk": {"via": [[-1.2, 0.0, 26.2], [-15.8, 0.0, 11.4]], "start": 0, "speed": 0.28}, "facing": 145},
                "pmum": {"walk": {"via": [[1.8, 0.0, 26.2], [-17.2, 0.0, 11.8]], "start": 0, "speed": 0.30}, "facing": 145},
            },
            "acts": {
                "hero": [
                    {"kind": "expr", "f": "@attack", "expr": "shock"},
                    {"kind": "doubleTake", "f": "@attack+2"},
                ],
                "p1": [
                    {"kind": "expr", "f": "@Piglins", "expr": "angry"},
                    {"kind": "swordUp", "f": "@attack", "len": 40},
                ],
                "g1": [
                    {"kind": "expr", "f": "@real", "expr": "angry"},
                    {"kind": "swordUp", "f": "@armor", "len": 30},
                ],
            },
            "raw": {"tags": ["exit:hero@0-10"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [18, "end"]}, {"id": "p1", "f": [18, "end"]}]},
        },
        # ---------------- CLIP 02: HOME LIFE & 5-BLOCK TABLE ----------------
        "06": {
            "set": "nether-town",
            "cam": {"shot": "face_closeup", "subject": "face:pdad", "blend": 0.26, "ease": "expoOut", "azimuth": 12, "azimuthTo": -12, "fov": 44, "fovTo": 38},
            "figs": {
                "hero": {"walk": {"via": [[-12.2, 0.0, 10.6], [-13.8, 0.0, 10.6]], "start": 0, "speed": 0.12}, "facing": 175},
                "pdad": {"walk": {"via": [[-15.8, 0.0, 11.4], [-16.5, 0.0, 10.5]], "start": 0, "speed": 0.08}, "facing": 155, "look": "cam"},
                "pmum": {"walk": {"via": [[-17.2, 0.0, 11.8], [-18.2, 0.0, 11.8]], "start": 0, "speed": 0.08}, "facing": -165, "look": "hero"},
            },
            "acts": {
                "pdad": [
                    {"kind": "expr", "f": "@fight", "expr": "worried"},
                    {"kind": "headShake", "f": "@instincts", "len": 20},
                    {"kind": "expr", "f": "@morning", "expr": "sad"},
                    {"kind": "sigh", "f": "@morning+2", "len": 16},
                ],
            },
            "raw": {"tags": ["exit:pdad@0-12", "ignore:v1"]},
            "compose": {"open": False, "see": [{"id": "pdad", "f": [16, "end"]}]},
        },
        "07": {
            "set": "nether-town",
            "cam": {"shot": "two_shot", "subject": "two:hero,pdad", "blend": 0.28, "ease": "expoOut", "azimuth": -16, "azimuthTo": 14, "fov": 46, "fovTo": 40},
            "figs": {
                "hero": {"walk": {"via": [[-14.4, 0.0, 10.6], [-15.2, 0.0, 10.6]], "start": "@step", "speed": 0.10}, "facing": 155, "look": "pdad"},
                "pdad": {"at": [-16.5, 0.0, 10.5], "facing": -145, "look": "hero"},
                "pmum": {"at": [-18.2, 0.0, 11.8], "facing": -140, "look": "hero"},
            },
            "acts": {
                "pdad": [
                    {"kind": "swordUp", "f": "@jerks", "len": 18},
                    {"kind": "expr", "f": "@jerks", "expr": "angry"},
                    {"kind": "expr", "f": "@down", "expr": "sad"},
                ],
                "hero": [
                    {"kind": "expr", "f": "@jerks+2", "expr": "shock"},
                    {"kind": "doubleTake", "f": "@jerks+3"},
                    {"kind": "expr", "f": "@down", "expr": "worried"},
                ],
            },
            "raw": {"tags": ["exit:hero@0-10"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}, {"id": "pdad"}]},
        },
        "08": {
            "set": "nether-town",
            "cam": {"shot": "wide", "subject": {"at": [-14.2, 0.8, 11.4], "h": 1.8, "facing": 180, "min_d": 5.4}, "blend": 0.28, "ease": "expoOut", "azimuth": -8, "azimuthTo": 8, "elevation": 14, "elevationTo": 10, "fov": 54, "fovTo": 48},
            "figs": {
                "hero": {"walk": {"via": [[-14.6, 0.0, 10.6], [-13.4, 0.0, 10.6]], "start": 0, "speed": 0.08}, "facing": 160, "look": "pdad"},
                "pdad": {"at": [-18.0, 0.0, 10.8], "facing": -155, "look": "hero"},
                "pmum": {"at": [-18.2, 0.0, 11.8], "facing": -150, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@five", "expr": "sad"}, {"kind": "headDrop", "f": "@table", "len": 18}],
                "pmum": [{"kind": "expr", "f": "@table", "expr": "sad"}],
            },
            "compose": {"see": [{"id": "hero", "f": [12, "end"]}, {"name": "table", "at": [-15.0, 1.25, 12.0]}]},
        },
        # ---------------- CLIP 03: SCHOOL & MARKET ----------------
        "09": {
            "set": "nether-town",
            "cam": {"shot": "dolly_focus", "subject": "hero", "blend": 0.26, "ease": "expoOut", "azimuth": -18, "azimuthTo": 16, "elevation": 10, "elevationTo": 4, "fov": 46, "fovTo": 40},
            "figs": {
                "hero": {"at": [17.0, 0.0, 18.2], "facing": 95, "look": "cam"},
                "p1": {"at": [16.8, 0.0, 16.3], "facing": 95},
                "p2": {"at": [19.2, 0.0, 18.6], "facing": 95},
                "p3": {"at": [19.3, 0.0, 16.4], "facing": 95},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@alone", "expr": "sad"}, {"kind": "sigh", "f": "@corner", "len": 20}],
            },
            "raw": {"tags": ["exit:hero@0-12"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [14, "end"]}]},
        },
        "10": {
            "set": "nether-town",
            "cam": {"shot": "two_shot", "subject": "two:hero,p1", "blend": 0.28, "ease": "expoOut", "azimuth": -22, "azimuthTo": -10, "fov": 50, "fovTo": 44},
            "figs": {
                "hero": {"at": [17.0, 0.0, 18.2], "facing": 95, "look": "p1"},
                "p1": {"at": [16.8, 0.0, 16.3], "facing": 95, "look": "hero"},
                "p2": {"at": [19.2, 0.0, 18.6], "facing": 95, "look": "hero"},
                "p3": {"at": [19.3, 0.0, 16.4], "facing": 95, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "wave", "f": "@toss", "len": 16}, {"kind": "expr", "f": "@swords", "expr": "shock"}],
                "p1": [{"kind": "expr", "f": "@class", "expr": "angry"}, {"kind": "swordUp", "f": "@raises", "len": 26}],
                "p2": [{"kind": "expr", "f": "@raises", "expr": "angry"}, {"kind": "swordUp", "f": "@swords", "len": 26}],
            },
            "raw": {"tags": ["exit:hero@0-10"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [10, "end"]}, {"id": "p1", "f": [10, "end"]}]},
        },
        "11": {
            "set": "nether-town",
            "cam": {"shot": "two_shot", "subject": "two:hero,merc", "blend": 0.26, "ease": "expoOut", "azimuth": -10, "azimuthTo": 8, "elevation": 10, "elevationTo": 6, "fov": 48, "fovTo": 40, "headroom": 0.20},
            "figs": {
                "hero": {"walk": {"via": [[14.6, 0.0, -2.5], [14.9, 0.0, -2.2]], "start": 0, "speed": 0.08}, "facing": -75, "look": "merc"},
                "merc": {"at": [16.2, 0.0, -1.8], "facing": 80, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "reach", "f": "@gold", "len": 22, "target": [16.1, 1.0, -1.9]}, {"kind": "expr", "f": "@cannot", "expr": "sad"}],
                "merc": [{"kind": "expr", "f": "@gold", "expr": "worried"}, {"kind": "headShake", "f": "@cannot", "len": 18}],
            },
            "props": [{"id": "ingot", "item": "gold_ingot", "heldBy": "hero"}],
            "raw": {"tags": ["exit:hero@0-12", "exit:merc@0-12"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [14, "end"]}, {"id": "merc", "f": [14, "end"]}]},
        },
        "12": {
            "set": "nether-town",
            "cam": {"shot": "face_closeup", "subject": "face:hero", "blend": 0.26, "ease": "expoOut", "azimuth": -8, "azimuthTo": 10, "fov": 44, "fovTo": 38},
            "figs": {
                "hero": {"at": [14.9, 0.0, -2.2], "facing": 15, "look": "cam"},
                "merc": {"at": [16.2, 0.0, -1.8], "facing": 60, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@wanted", "expr": "sad"}, {"kind": "headDrop", "f": "@flinching", "len": 16}, {"kind": "sigh", "f": "@hug", "len": 20}],
            },
            "raw": {"tags": ["exit:hero@0-10", "exit:merc@0-6"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}]},
        },
        # ---------------- CLIP 04: RAIDERS IN GOLD BOOTS ----------------
        "13": {
            "set": "nether-town",
            "cam": {"shot": "establishing", "subject": "two:r1,r2", "blend": 0.26, "ease": "expoOut", "azimuth": -14, "azimuthTo": 16, "elevation": 10, "elevationTo": 6, "fov": 52, "fovTo": 46},
            "figs": {
                "r1": {"walk": {"via": [[12.6, 0.0, -15.6], [15.0, 0.0, -15.6]], "start": 0, "speed": 0.12}, "facing": 15},
                "r2": {"walk": {"via": [[12.0, 0.0, -14.2], [13.2, 0.0, -14.4]], "start": 0, "speed": 0.10}, "facing": 15},
                "r3": {"walk": {"via": [[12.0, 0.0, -18.2], [13.0, 0.0, -18.2]], "start": 0, "speed": 0.10}, "facing": 10},
                "g1": {"at": [17.2, 0.0, -14.2], "facing": 45, "look": "r1"},
                "g2": {"at": [14.2, 0.0, -19.5], "facing": -10, "look": "r1"},
            },
            "acts": {
                "r1": [{"kind": "expr", "f": "@strolled", "expr": "happy"}],
            },
            "raw": {"tags": ["exit:r1@0-10"], "armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots", "chest"])}},
            "compose": {"open": False, "see": [{"id": "r1", "f": [14, "end"]}, {"id": "r2", "f": [14, "end"]}]},
        },
        "14": {
            "set": "nether-town",
            "cam": {"shot": "two_shot", "subject": "two:r1,g1", "blend": 0.28, "ease": "expoOut", "azimuth": -14, "azimuthTo": 12, "fov": 48, "fovTo": 42},
            "figs": {
                "r1": {"at": [15.0, 0.0, -15.6], "facing": 15},
                "r2": {"at": [13.2, 0.0, -14.4], "facing": 10},
                "r3": {"at": [13.0, 0.0, -18.2], "facing": 10},
                "g1": {"at": [17.2, 0.0, -14.2], "facing": 45, "look": "r1"},
                "g2": {"at": [14.2, 0.0, -19.5], "facing": -10, "look": "r1"},
            },
            "acts": {
                "g1": [{"kind": "expr", "f": "@guard", "expr": "worried"}, {"kind": "lookCam", "f": "@attacked", "len": 16, "target": [15.0, 1.5, -15.6]}],
            },
            "raw": {"armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots", "chest"])}},
            "compose": {"see": [{"id": "r1", "f": [12, "end"]}, {"id": "g1", "f": [12, "end"]}]},
        },
        "15": {
            "set": "nether-town",
            "cam": {"shot": "face_closeup", "subject": "face:r1", "blend": 0.26, "ease": "expoOut", "azimuth": -10, "azimuthTo": 12, "fov": 44, "fovTo": 38},
            "figs": {
                "r1": {"at": [15.0, 0.0, -15.6], "facing": 10, "look": "cam"},
                "r2": {"at": [13.2, 0.0, -14.4], "facing": 10},
                "r3": {"at": [13.0, 0.0, -18.2], "facing": 10},
                "g1": {"at": [17.2, 0.0, -14.2], "facing": 45},
                "g2": {"at": [14.2, 0.0, -19.5], "facing": -10},
            },
            "acts": {
                "r1": [{"kind": "expr", "f": "@grinned", "expr": "excited"}, {"kind": "nod", "f": "@vault", "len": 16}],
            },
            "props": [{"id": "r1-pick", "item": "diamond_pickaxe", "heldBy": "r1"}],
            "raw": {"tags": ["exit:r1@0-8"], "armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots", "chest"])}},
            "compose": {"see": [{"id": "r1"}]},
        },
        "16": {
            "set": "nether-town",
            "cam": {
                "shots": [
                    {"shot": "two_shot", "subject": "two:r1,g1", "blend": 0.26, "ease": "expoOut", "azimuth": -12, "azimuthTo": 14, "fov": 48, "fovTo": 42},
                ],
                "shake": [{"f": "@shattered", "amp": 0.32, "len": 12}],
            },
            "figs": {
                "r1": {"at": [15.0, 0.0, -15.6], "facing": -120},
                "r2": {"at": [13.2, 0.0, -14.4], "facing": 10},
                "r3": {"at": [13.0, 0.0, -18.2], "facing": 10},
                "g1": {"at": [17.2, 0.0, -14.2], "facing": 45, "look": "r1"},
                "g2": {"at": [14.2, 0.0, -19.5], "facing": -10, "look": "r1"},
            },
            "acts": {
                "r1": [{"kind": "punch", "f": "@shattered", "target": [16.5, 0.5, -17.0], "n": 2}],
                "g1": [{"kind": "expr", "f": "@Piglins", "expr": "angry"}, {"kind": "swordUp", "f": "@snapped", "len": 28}],
                "g2": [{"kind": "expr", "f": "@Piglins", "expr": "angry"}, {"kind": "swordUp", "f": "@snapped", "len": 28}],
            },
            "props": [{"id": "r1-pick", "item": "diamond_pickaxe", "heldBy": "r1"}],
            "raw": {
                "tags": ["exit:r1@0-6"],
                "armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots", "chest"])},
                "bursts": [{"f": "@shattered", "at": [16.5, 0.7, -17.0], "colors": ["#f5d042", "#e8a81c"], "n": 12}],
            },
            "compose": {"see": [{"id": "r1"}, {"id": "g1"}]},
        },
        # ---------------- CLIP 05: 3-BLOCK COBBLESTONE PILLARS & IRON PICKAXE ----------------
        "17": {
            "set": "nether-town",
            "cam": {"shot": "wide", "subject": "two:r1,r3", "blend": 0.28, "ease": "expoOut", "azimuth": -16, "azimuthTo": 16, "elevation": 14, "elevationTo": 10, "fov": 54, "fovTo": 48},
            "figs": {
                "r1": {"at": [-3.0, 3.0, -18.0], "facing": 0},
                "r2": {"at": [0.0, 3.0, -16.0], "facing": 0},
                "r3": {"at": [3.0, 3.0, -18.0], "facing": 0},
                "pdad": {"at": [0.0, 0.0, -13.5], "facing": 180, "look": "r2"},
                "g1": {"at": [3.0, 0.0, -14.8], "facing": 180, "look": "r3"},
                "g2": {"at": [-3.0, 0.0, -14.8], "facing": 180, "look": "r1"},
            },
            "acts": {
                "r2": [{"kind": "expr", "f": "@three", "expr": "happy"}],
                "pdad": [{"kind": "expr", "f": "@cobblestone", "expr": "angry"}, {"kind": "swordUp", "f": "@cobblestone", "len": 32}],
            },
            "raw": {"armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots", "chest"])}},
            "compose": {"open": False, "see": [{"id": "r1", "f": [16, "end"]}, {"id": "r2", "f": [16, "end"]}]},
        },
        "18": {
            "set": "nether-town",
            "cam": {"shot": "two_shot", "subject": "two:pdad,r2", "blend": 0.28, "ease": "expoOut", "azimuth": 14, "azimuthTo": -16, "elevation": 6, "elevationTo": 10, "fov": 56, "fovTo": 50, "headroom": 0.22},
            "figs": {
                "r1": {"at": [-3.0, 3.0, -18.0], "facing": 0},
                "r2": {"at": [0.0, 3.0, -16.0], "facing": -20, "look": "pdad"},
                "r3": {"at": [3.0, 3.0, -18.0], "facing": 0},
                "pdad": {"at": [0.6, 0.0, -13.5], "facing": -160, "look": "r2"},
                "g1": {"at": [3.0, 0.0, -14.8], "facing": 165},
                "g2": {"at": [-3.0, 0.0, -14.8], "facing": -165},
            },
            "acts": {
                "pdad": [{"kind": "panicJump", "f": "@Piglin", "len": 40}, {"kind": "swordUp", "f": "@swords", "len": 28}],
                "r2": [{"kind": "expr", "f": "@nothing", "expr": "happy"}, {"kind": "wave", "f": "@nothing", "len": 20}],
            },
            "raw": {"tags": ["exit:pdad@0-8"], "armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots", "chest"])}},
            "compose": {"see": [{"id": "pdad"}, {"id": "r2"}]},
        },
        "19": {
            "set": "nether-town",
            "cam": {"shot": "face_closeup", "subject": "face:hero", "blend": 0.26, "ease": "expoOut", "azimuth": -12, "azimuthTo": 12, "fov": 44, "fovTo": 38},
            "figs": {
                "hero": {"at": [-13.0, 0.0, -16.8], "facing": -85, "look": "cam"},
                "r1": {"at": [-3.0, 3.0, -18.0], "facing": 0},
                "r2": {"at": [0.0, 3.0, -16.0], "facing": 0},
                "r3": {"at": [3.0, 3.0, -18.0], "facing": 0},
                "pdad": {"at": [0.6, 0.0, -13.5], "facing": 180},
                "g1": {"at": [3.0, 0.0, -14.8], "facing": 180},
                "g2": {"at": [-3.0, 0.0, -14.8], "facing": 180},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@hiding", "expr": "excited"}, {"kind": "idea", "f": "@forge", "len": 20}],
            },
            "raw": {"tags": ["exit:hero@0-10"]},
            "compose": {"open": False, "see": [{"id": "hero", "f": [14, "end"]}]},
        },
        "20": {
            "set": "nether-town",
            "cam": {"shot": "wide", "subject": "hero", "blend": 0.28, "ease": "expoOut", "size": "wide", "sizeTo": "full", "azimuth": -160, "azimuthTo": -135, "elevation": 4, "elevationTo": 2, "fov": 58, "fovTo": 52, "headroom": 0.29},
            "figs": {
                "hero": {"walk": {"via": [[-13.0, 0.0, -16.8], [-4.6, 0.0, -17.5]], "start": "@crept", "speed": 0.16}, "facing": 120},
                "r1": {"at": [-3.0, 3.0, -18.0], "facing": 0},
                "r2": {"at": [0.0, 3.0, -16.0], "facing": 0},
                "r3": {"at": [3.0, 3.0, -18.0], "facing": 0},
                "pdad": {"at": [0.6, 0.0, -13.5], "facing": 180},
                "g1": {"at": [3.0, 0.0, -14.8], "facing": 180},
                "g2": {"at": [-3.0, 0.0, -14.8], "facing": 180},
            },
            "acts": {
                "hero": [{"kind": "reach", "f": "@grabbed", "len": 14, "target": [-15.0, 0.8, -18.0]}, {"kind": "expr", "f": "@pickaxe", "expr": "angry"}],
            },
            "props": [{"id": "pickaxe", "item": "iron_pickaxe", "heldBy": "hero"}],
            "raw": {"tags": ["exit:hero@0-8"]},
            "compose": {"see": [{"id": "hero"}]},
        },
        # ---------------- CLIP 06: MINING COLLAPSE & DROPPED GOLD CHESTPLATE ----------------
        "21": {
            "set": "nether-town",
            "cam": {"shot": "wide", "subject": "two:hero,r1", "blend": 0.28, "ease": "expoOut", "azimuth": -18, "azimuthTo": 16, "elevation": 10, "elevationTo": 8, "fov": 58, "fovTo": 52, "headroom": 0.25},
            "shake": [{"f": "@clean", "amp": 0.35, "len": 14}],
            "figs": {
                "hero": {"walk": {"via": [[-4.6, 0.0, -17.5], [-4.4, 0.0, -17.5]], "start": 0, "speed": 0.04}, "facing": -55},
                "r1": {"walk": {"via": [[-3.0, 3.0, -18.0], [-2.5, 3.0, -16.6], [-2.5, 0.0, -15.6]], "start": "@clean", "speed": 0.42}, "facing": 20},
                "r2": {"walk": {"via": [[0.0, 3.0, -16.0], [0.2, 3.0, -14.6], [0.2, 0.0, -14.2]], "start": "@clean", "speed": 0.42}, "facing": 15},
                "r3": {"walk": {"via": [[3.0, 3.0, -18.0], [3.4, 3.0, -16.4], [3.4, 0.0, -15.2]], "start": "@clean", "speed": 0.42}, "facing": 15},
                "pdad": {"at": [-1.2, 0.0, -15.0], "facing": 175},
                "g1": {"at": [3.0, 0.0, -14.8], "facing": 175},
                "g2": {"at": [-4.4, 0.0, -15.6], "facing": 175},
            },
            "acts": {
                "hero": [
                    {"kind": "mine", "f": "@One", "target": [-3.0, 0.5, -18.0]},
                    {"kind": "mine", "f": "@Two", "target": [-3.0, 0.5, -18.0]},
                    {"kind": "mine", "f": "@cracked", "target": [-3.0, 0.5, -18.0]},
                    {"kind": "expr", "f": "@clean", "expr": "excited"},
                ],
            },
            "props": [{"id": "pickaxe", "item": "iron_pickaxe", "heldBy": "hero"}],
            "raw": {
                "tags": ["exit:hero@0-8", "exit:hero@96-112", "exit:r1@0-8", "exit:r1@96-112"],
                "armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots", "chest"])},
                "mines": [{"at": [-3, 0, -18], "run": [6, 98], "break": 99, "face": "-z", "motes": 10, "chip": "#7a7a7a"}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [16, "end"]}, {"id": "r1", "f": [14, "@clean+8"]}]},
        },
        "22": {
            "set": "nether-town-after",
            "cam": {"shot": "wide", "subject": "two:r1,pdad", "blend": 0.28, "ease": "expoOut", "azimuth": 8, "azimuthTo": 28, "elevation": 3, "elevationTo": 3, "fov": 58, "fovTo": 52, "headroom": 0.25},
            "figs": {
                "hero": {"at": [-4.4, 0.0, -17.5], "facing": -25},
                "r1": {"at": [-2.5, 0.0, -15.6], "facing": -15},
                "r2": {"at": [0.2, 0.0, -14.2], "facing": 15},
                "r3": {"at": [3.4, 0.0, -15.2], "facing": 15},
                "pdad": {"walk": {"via": [[-0.8, 0.0, -14.8], [-0.4, 0.0, -13.4]], "start": 10, "speed": 0.14}, "facing": 145},
                "g1": {"at": [3.0, 0.0, -14.8], "facing": 165},
                "g2": {"at": [-4.4, 0.0, -15.6], "facing": 165},
            },
            "acts": {
                "r1": [{"kind": "expr", "f": "@dropped", "expr": "shock"}],
                "pdad": [{"kind": "expr", "f": "@angry", "expr": "angry"}, {"kind": "swordUp", "f": "@Piglins", "len": 32}],
                "g1": [{"kind": "expr", "f": "@angry", "expr": "angry"}, {"kind": "swordUp", "f": "@Piglins", "len": 32}],
            },
            "raw": {"tags": ["exit:r1@0-8"], "armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots", "chest"])}},
            "compose": {"see": [{"id": "r1", "f": [14, "end"]}, {"id": "pdad", "f": [14, "end"]}]},
        },
        "23": {
            "set": "nether-town-after",
            "cam": {"shot": "track", "subject": "r1", "blend": 0.28, "ease": "expoOut", "azimuth": -42, "azimuthTo": -15, "fov": 52, "fovTo": 46, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[-4.4, 0.0, -17.5], [-3.6, 0.0, -14.8], [-0.5, 0.0, -10.5]], "start": 14, "speed": 0.16}, "facing": 0},
                "r1": {"walk": {"via": [[-2.5, 0.0, -15.6], [0.5, 0.0, -10.0], [10.0, 0.0, -9.5]], "start": 4, "speed": 0.26, "gait": "run"}},
                "r2": {"walk": {"via": [[0.2, 0.0, -14.2], [2.0, 0.0, -10.4], [11.5, 0.0, -10.2]], "start": 4, "speed": 0.26, "gait": "run"}},
                "r3": {"walk": {"via": [[3.4, 0.0, -15.2], [3.2, 0.0, -10.8], [12.5, 0.0, -10.8]], "start": 4, "speed": 0.26, "gait": "run"}},
                "pdad": {"walk": {"via": [[-0.4, 0.0, -13.4], [-1.5, 0.0, -10.0]], "start": 10, "speed": 0.10}, "facing": 0},
                "pmum": {"at": [1.8, 0.0, -7.2], "facing": 55},
                "g1": {"at": [3.0, 0.0, -14.8], "facing": -120},
                "g2": {"at": [-3.5, 0.0, -15.0], "facing": -120},
            },
            "acts": {
                "r1": [{"kind": "expr", "f": "@panicked", "expr": "shock"}],
            },
            "raw": {"armor": {"r1": gold(["boots", "chest"]), "r2": gold(["boots", "chest"]), "r3": gold(["boots"])}},
            "compose": {"see": [{"id": "r1"}]},
        },
        "24": {
            "set": "nether-town-after",
            "cam": {"shot": "wide", "subject": "hero", "blend": 0.34, "ease": "expoOut", "size": "wide", "sizeTo": "medium", "azimuth": 16, "azimuthTo": -10, "elevation": 12, "elevationTo": 6, "fov": 54, "fovTo": 42, "headroom": 0.22},
            "figs": {
                "hero": {"walk": {"via": [[-0.5, 0.0, -10.5], [0.3, 0.0, -6.4]], "start": 0, "speed": 0.14}, "facing": 15, "look": "cam"},
                "pdad": {"walk": {"via": [[-1.5, 0.0, -10.0], [-1.5, 0.0, -6.2]], "start": 0, "speed": 0.08}, "facing": -35, "look": "hero"},
                "pmum": {"at": [1.8, 0.0, -7.2], "facing": 45, "look": "hero"},
                "g1": {"at": [3.2, 0.0, -9.2], "facing": 60, "look": "hero"},
                "g2": {"at": [-2.8, 0.0, -8.2], "facing": -45, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@chestplate", "expr": "shock"}, {"kind": "expr", "f": "@floor+6", "expr": "excited"}],
            },
            "raw": {
                "tags": ["exit:hero@0-10", "ignore:g1@0-8"],
                "items": [{"item": "golden_chestplate", "f": 4, "from": [4.0, 1.4, -8.5], "land": [0.3, 0.0, -6.1], "toss": 34, "arc": 0.9, "size": 1.45}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [14, "end"]}]},
        },
        # ---------------- CLIP 07: PAYOFF — GOLD ARMOR & ALL SWORDS DROP ----------------
        "25": {
            "set": "nether-town-after",
            "cam": {"shot": "wide", "subject": "two:hero,pmum", "blend": 0.26, "ease": "expoOut", "azimuth": -16, "azimuthTo": 18, "elevation": 12, "elevationTo": 14, "fov": 56, "fovTo": 52},
            "figs": {
                "hero": {"at": [0.3, 0.0, -6.4], "facing": 15, "look": "pdad"},
                "pdad": {"at": [-1.5, 0.0, -6.2], "facing": -35, "look": "hero"},
                "pmum": {"at": [1.8, 0.0, -7.2], "facing": 45, "look": "hero"},
                "g1": {"at": [2.6, 0.0, -7.8], "facing": 55, "look": "hero"},
                "g2": {"at": [-2.3, 0.0, -7.8], "facing": -45, "look": "hero"},
                "p1": {"at": [2.2, 0.0, -5.6], "facing": 65, "look": "hero"},
                "p2": {"at": [-2.2, 0.0, -5.6], "facing": -65, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@quiet", "expr": "worried"}],
                "g1": [{"kind": "expr", "f": "@stared", "expr": "worried"}],
            },
            "compose": {"open": False, "see": [{"id": "hero", "f": [12, "end"]}], "count": {"min": 4, "f": [14, "end"]}},
        },
        "26": {
            "set": "nether-town-after",
            "cam": {"shot": "two_shot", "subject": "two:g1,pmum", "blend": 0.26, "ease": "expoOut", "azimuth": -38, "azimuthTo": -16, "fov": 46, "fovTo": 40},
            "figs": {
                "hero": {"at": [0.3, 0.0, -6.4], "facing": 15},
                "pdad": {"at": [-1.5, 0.0, -6.2], "facing": -35, "look": "hero"},
                "pmum": {"at": [1.8, 0.0, -7.2], "facing": 45, "look": "hero"},
                "g1": {"at": [2.6, 0.0, -7.8], "facing": 55, "look": "hero"},
                "g2": {"at": [-2.3, 0.0, -7.8], "facing": -45, "look": "hero"},
                "p1": {"at": [3.5, 0.0, -8.5], "facing": 75, "look": "hero"},
                "p2": {"at": [-2.2, 0.0, -5.6], "facing": -65, "look": "hero"},
            },
            "acts": {
                "g1": [{"kind": "expr", "f": "@sword", "expr": "angry"}, {"kind": "swordUp", "f": "@arms", "len": 40}],
                "pmum": [{"kind": "expr", "f": "@shaking", "expr": "worried"}, {"kind": "swordUp", "f": "@instinct", "len": 32}],
            },
            "raw": {"tags": ["exit:g1@0-8"]},
            "compose": {"see": [{"id": "g1", "f": [12, "end"]}, {"id": "pmum", "f": [12, "end"]}]},
        },
        "27": {
            "set": "nether-town-after",
            "cam": {"shot": "two_shot", "subject": "two:hero,pdad", "blend": 0.26, "ease": "expoOut", "azimuth": -10, "azimuthTo": 14, "fov": 46, "fovTo": 38},
            "figs": {
                "hero": {"at": [0.5, 0.0, -6.1], "facing": 18, "look": "cam"},
                "pdad": {"walk": {"via": [[-1.5, 0.0, -6.6], [-0.9, 0.0, -6.7]], "start": 0, "speed": 0.08}, "facing": -35, "look": "hero"},
                "pmum": {"at": [2.2, 0.0, -7.8], "facing": 55, "look": "hero"},
                "g1": {"at": [2.9, 0.0, -8.2], "facing": 55, "look": "hero"},
                "g2": {"at": [-2.6, 0.0, -8.0], "facing": -45, "look": "hero"},
                "p1": {"at": [3.5, 0.0, -8.8], "facing": 75, "look": "hero"},
                "p2": {"at": [-2.2, 0.0, -5.4], "facing": -65, "look": "hero"},
            },
            "acts": {
                "pdad": [
                    {"kind": "kneel", "f": "@knelt", "len": 20},
                    {"kind": "reach", "f": "@slid", "len": 20, "target": [0.5, 1.0, -6.1]},
                    {"kind": "expr", "f": "@onto", "expr": "happy"},
                ],
                "hero": [
                    {"kind": "expr", "f": "@golden", "expr": "excited"},
                    {"kind": "expr", "f": "@slid", "expr": "happy"},
                    {"kind": "nod", "f": "@onto", "len": 14},
                ],
            },
            "raw": {
                "tags": ["exit:hero@0-8"],
                "items": [{"item": "golden_chestplate", "f": 20, "from": [-0.8, 0.9, -6.6], "land": [0.45, 1.15, -6.05], "toss": 40, "arc": 0.45, "size": 1.35}],
                "armor": {"hero": [{"f": 0, "tier": "none"}, {"f": "@slid", "tier": "gold", "pieces": ["chest", "helmet"]}]},
            },
            "compose": {"see": [{"id": "hero", "f": [12, "end"]}, {"id": "pdad", "f": [12, "end"]}]},
        },
        "28": {
            "set": "nether-town-after",
            "cam": {"shot": "dolly_focus", "subject": "hero", "blend": 0.36, "size": "medium", "sizeTo": "wide", "azimuth": -16, "azimuthTo": 20, "fov": 42, "fovTo": 48},
            "figs": {
                "hero": {"at": [0.3, 0.0, -6.4], "facing": 0, "look": "cam"},
                "pdad": {"at": [-0.9, 0.0, -6.3], "facing": -45, "look": "hero"},
                "pmum": {"at": [1.8, 0.0, -7.2], "facing": 55, "look": "hero"},
                "g1": {"at": [3.0, 0.0, -7.4], "facing": 60, "look": "hero"},
                "g2": {"at": [-2.8, 0.0, -8.2], "facing": -45, "look": "hero"},
                "p1": {"at": [3.2, 0.0, -5.8], "facing": 75, "look": "hero"},
                "p2": {"at": [-3.2, 0.0, -5.8], "facing": -75, "look": "hero"},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@clicked", "expr": "excited"}],
                "pdad": [{"kind": "expr", "f": "@dropped", "expr": "happy"}],
                "pmum": [{"kind": "expr", "f": "@dropped", "expr": "happy"}],
                "g1": [{"kind": "expr", "f": "@dropped", "expr": "happy"}, {"kind": "nod", "f": "@down", "len": 14}],
            },
            "raw": {"armor": {"hero": gold(["chest", "helmet"])}},
            "compose": {"see": [{"id": "hero"}]},
        },
        # ---------------- CLIP 08: REAL HUGS & TOWN FINALE ----------------
        "29": {
            "set": "nether-town-after",
            "cam": {"shot": "two_shot", "subject": "two:hero,pdad", "blend": 0.36, "azimuth": 12, "azimuthTo": -16, "fov": 44, "fovTo": 38},
            "figs": {
                "hero": {"at": [0.3, 0.0, -6.4], "facing": 30, "look": "pdad"},
                "pdad": {"walk": {"via": [[-0.9, 0.0, -6.3], [-0.45, 0.0, -6.35]], "start": "@wrapped", "speed": 0.05}, "facing": -45, "look": "hero"},
                "pmum": {"at": [1.8, 0.0, -7.2], "facing": 55, "look": "hero"},
                "g1": {"at": [3.0, 0.0, -7.4], "facing": 60},
                "g2": {"at": [-2.8, 0.0, -8.2], "facing": -45},
            },
            "acts": {
                "pdad": [{"kind": "lift", "f": "@wrapped", "len": 46}, {"kind": "expr", "f": "@real", "expr": "happy"}],
                "hero": [{"kind": "lift", "f": "@arms", "len": 40}, {"kind": "expr", "f": "@real", "expr": "happy"}],
            },
            "raw": {"armor": {"hero": gold(["chest", "helmet"])}},
            "compose": {"see": [{"id": "hero"}, {"id": "pdad"}]},
        },
        "30": {
            "set": "nether-town-after",
            "cam": {"shot": "two_shot", "subject": "two:hero,pmum", "blend": 0.36, "azimuth": -14, "azimuthTo": 16, "fov": 44, "fovTo": 38},
            "figs": {
                "hero": {"at": [0.3, 0.0, -6.4], "facing": -30, "look": "pmum"},
                "pdad": {"at": [-0.6, 0.0, -6.35], "facing": -45, "look": "hero"},
                "pmum": {"walk": {"via": [[1.8, 0.0, -7.2], [1.05, 0.0, -6.4]], "start": "@Mum", "speed": 0.08}, "facing": 45, "look": "hero"},
                "g1": {"at": [3.0, 0.0, -7.4], "facing": 60},
                "g2": {"at": [-2.8, 0.0, -8.2], "facing": -45},
            },
            "acts": {
                "pmum": [{"kind": "lift", "f": "@pulled", "len": 44}, {"kind": "expr", "f": "@hug", "expr": "happy"}],
                "hero": [{"kind": "lift", "f": "@hug", "len": 38}, {"kind": "expr", "f": "@life", "expr": "excited"}],
            },
            "raw": {"armor": {"hero": gold(["chest", "helmet"])}},
            "compose": {"see": [{"id": "hero"}, {"id": "pmum"}]},
        },
        "31": {
            "set": "nether-town-after",
            "cam": {"shot": "two_shot", "subject": "two:pdad,pmum", "blend": 0.26, "ease": "expoOut", "size": "full", "sizeTo": "full", "azimuth": -16, "azimuthTo": 18, "fov": 52, "fovTo": 46},
            "figs": {
                "hero": {"walk": {"via": [[0.3, 0.0, -6.4], [0.0, 0.0, 4.5]], "start": 0, "speed": 0.14}, "facing": 0, "look": "cam"},
                "pdad": {"walk": {"via": [[-0.6, 0.0, -6.35], [-1.3, 0.0, 4.0]], "start": 0, "speed": 0.13}, "facing": 0},
                "pmum": {"walk": {"via": [[1.05, 0.0, -6.4], [1.3, 0.0, 4.0]], "start": 0, "speed": 0.13}, "facing": 0},
            },
            "acts": {
                "hero": [{"kind": "expr", "f": "@gold", "expr": "happy"}, {"kind": "thumbsUp", "f": "@shirt", "len": 26}],
                "pmum": [{"kind": "wave", "f": "@day", "len": 20}],
            },
            "raw": {"tags": ["exit:pdad@0-8"], "armor": {"hero": gold(["chest", "helmet"])}},
            "compose": {"see": [{"id": "hero"}, {"id": "pmum"}, {"id": "pdad"}]},
        },
        "32": {
            "set": "nether-town-after",
            "cam": {"shot": "face_closeup", "subject": "face:hero", "blend": 0.36, "azimuth": 10, "azimuthTo": -12, "fov": 42, "fovTo": 38},
            "figs": {
                "hero": {"at": [0.0, 0.0, 4.5], "facing": 0, "look": "cam"},
                "pdad": {"at": [-1.3, 0.0, 4.0], "facing": 0, "look": "cam"},
                "pmum": {"at": [1.3, 0.0, 4.0], "facing": 0, "look": "cam"},
            },
            "acts": {
                "hero": [{"kind": "wave", "f": "@subscribe", "len": 30}, {"kind": "expr", "f": "@boots", "expr": "excited"}, {"kind": "thumbsUp", "f": "@town", "len": 22}],
                "pdad": [{"kind": "expr", "f": "@town", "expr": "happy"}],
            },
            "raw": {"armor": {"hero": gold(["chest", "helmet"])}},
            "compose": {"see": [{"id": "hero"}]},
        },
    }

    doc = {
        "defaults": {"continuous": True, "maxCuts": 1, "cameraEngine": "sketch"},
        "world": {
            "nether-town": {"figs": town_world_figs},
            "nether-town-after": {"figs": town_world_figs},
        },
        "cast": cast,
        "shots": shots,
    }
    OUT.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(shots)} shots)")
    return doc


if __name__ == "__main__":
    build()
