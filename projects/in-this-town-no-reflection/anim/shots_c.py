#!/usr/bin/env python3
"""Shots 30-40 for `in-this-town-no-reflection`."""
from __future__ import annotations

from _kit import (
    refl, worn_scarf, shared_scarf, taut_chain_static, taut_chain_dynamic,
    WOOD_COLORS, WARM_COLORS,
)

HERO_REF = {"actor": "hero", "waterY": -0.04, "alpha": 0.78, "tint": "#6caad8", "zOffset": 0.72}
GIRL_REF = {"actor": "girl", "waterY": -0.04, "alpha": 0.74, "tint": "#6caad8", "zOffset": 0.72}


def _town30(extra_acts=None):
    base = {
        "vil1": {"at": [-2.2, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil2": {"at": [3.4, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil3": {"at": [-3.4, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil4": {"at": [4.4, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil5": {"at": [-1.2, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil6": {"at": [5.2, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "kid1": {"at": [-4.2, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
    }
    acts = {
        "vil1": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@gasped"},
                 {"kind": "armsUp", "f": "@gasped", "len": 34},
                 {"kind": "expr", "f": "@gasped", "expr": "worried", "len": "end"}],
        "vil2": [{"kind": "expr", "f": 0, "expr": "shock", "len": "end"},
                 {"kind": "headGrab", "f": "@gasped", "len": 30}],
        "vil3": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@gasped"},
                 {"kind": "armsUp", "f": "@gasped", "len": 30},
                 {"kind": "expr", "f": "@gasped", "expr": "worried", "len": "end"}],
        "vil4": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"},
                 {"kind": "point", "f": "@cracked", "target": [2.9, 1.0, 2.5], "len": 24}],
        "vil5": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@gasped"},
                 {"kind": "headGrab", "f": "@gasped", "len": 28},
                 {"kind": "expr", "f": "@gasped", "expr": "worried", "len": "end"}],
        "vil6": [{"kind": "expr", "f": 0, "expr": "shock", "len": "end"},
                 {"kind": "armsUp", "f": "@gasped", "len": 26}],
        "kid1": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@gasped"},
                 {"kind": "point", "f": "@gasped", "target": [2.9, 1.0, 2.5], "len": 26},
                 {"kind": "expr", "f": "@gasped", "expr": "worried", "len": "end"}],
    }
    return base, acts


def add(sb) -> None:
    # ================================================================ dock-festival-b 30-33
    town30_figs, town30_acts = _town30()

    # 30 The whole town gasped as the planks cracked beneath me (cut)
    sb.add_shot(
        "30",
        set_name="dock-festival-b",
        shot="high_angle",
        subject={"at": [2.2, 0.8, 1.6], "facing": 0, "h": 2.0, "min_d": 5.5},
        azimuth=-18,
        azimuth_to=6,
        elevation=22,
        elevation_to=16,
        fov=52,
        fov_to=46,
        cut=True,
        card="Night: hero braced on the post, girl in the water, planks cracking under him, town gasping",
        figs={
            **{k: dict(v) for k, v in town30_figs.items()},
            "hero": {"at": [2.9, 1.0, 2.5], "facing": 0, "look": "girl"},
            "girl": {"at": [2.0, -0.9, 3.7], "facing": 180, "look": "hero"},
        },
        acts={
            **{k: [dict(a) for a in v] for k, v in town30_acts.items()},
            "hero": [{"kind": "stomp", "f": 0, "len": 40},
                     {"kind": "lean", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "girl": [{"kind": "armsUp", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
        },
        raw={
            "blockProps": [taut_chain_static([2.9, 2.05, 2.55], [1.65, -0.1, 3.35])],
            "blockfx": [{"from": [2, 0, 2], "to": [3, 0, 2], "glassy": 20, "stagger": 2}],
            "outlines": [{"from": [2, 0, 2], "to": [3, 0, 2], "color": "#ff5544", "f": "@cracked", "width": 0.05}],
            "bursts": [{"f": "@cracked", "at": [2.9, 1.05, 2.6], "colors": WOOD_COLORS, "n": 18, "speed": 2.6, "size": 0.11}],
        },
    )

    # 31 My boots slipped, but I held the post and dragged her onto the bank (cut)
    hand_keys = [
        (0, [2.9, 2.05, 2.55]),
        ("@slipped", [2.6, 1.75, 2.8]),
        ("@held", [2.86, 2.02, 2.48]),
        ("@dragged-20", [2.86, 2.02, 2.48]),
        ("@dragged-10", [2.86, 2.02, 2.48]),
        ("@dragged", [2.86, 2.02, 2.48]),
        ("end", [2.86, 2.02, 2.48]),
    ]
    girl_keys = [
        (0, [2.0, -0.2, 3.5]),
        ("@slipped", [2.0, -0.2, 3.5]),
        ("@held", [2.0, -0.2, 3.5]),
        ("@dragged-20", [1.7, 0.0, 3.5]),
        ("@dragged-10", [0.6, 0.3, 3.0]),
        ("@dragged", [0.8, 0.75, -0.45]),
        ("end", [0.8, 0.75, -0.45]),
    ]
    town31_acts = {
        "vil1": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@held"},
                 {"kind": "armsUp", "f": "@held", "len": 34},
                 {"kind": "expr", "f": "@held", "expr": "worried", "len": "end"}],
        "vil2": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@dragged"},
                 {"kind": "headGrab", "f": "@dragged", "len": 30},
                 {"kind": "expr", "f": "@dragged", "expr": "happy", "len": "end"}],
        "vil3": [{"kind": "expr", "f": 0, "expr": "worried", "len": "@dragged"},
                 {"kind": "armsUp", "f": "@dragged", "len": 30},
                 {"kind": "expr", "f": "@dragged", "expr": "happy", "len": "end"}],
        "vil4": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"},
                 {"kind": "point", "f": "@dragged", "target": [0.8, 0.6, -0.45], "len": 24}],
        "vil5": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@held"},
                 {"kind": "headGrab", "f": "@held", "len": 28},
                 {"kind": "expr", "f": "@dragged", "expr": "happy", "len": "end"}],
        "vil6": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@dragged"},
                 {"kind": "armsUp", "f": "@dragged", "len": 26},
                 {"kind": "expr", "f": "@dragged", "expr": "happy", "len": "end"}],
        "kid1": [{"kind": "expr", "f": 0, "expr": "shock", "len": "@dragged"},
                 {"kind": "point", "f": "@dragged", "target": [0.8, 0.6, -0.45], "len": 26},
                 {"kind": "expr", "f": "@dragged", "expr": "happy", "len": "end"}],
    }
    sb.add_shot(
        "31",
        set_name="dock-festival-b",
        shot="wide",
        subject={"at": [1.6, 0.8, 1.4], "facing": 0, "h": 2.0, "min_d": 6.0},
        cut=True,
        card="Two-part: hero slips then grips the post, hauling the girl out of the pond onto the bank",
        sub_shots=[
            {"shot": "wide", "subject": {"at": [1.6, 0.8, 1.4], "facing": 0, "h": 2.0, "min_d": 6.0},
             "start": 0, "end": "@dragged", "azimuth": -16, "azimuthTo": 4,
             "elevation": 14, "elevationTo": 10, "fov": 50, "fovTo": 46},
            {"shot": "medium", "subject": "two:hero,girl", "start": "@dragged", "end": "end",
             "azimuth": -12, "azimuthTo": 6, "elevation": 8, "elevationTo": 5, "fov": 44, "fovTo": 40},
        ],
        figs={
            **{k: dict(v) for k, v in town30_figs.items()},
            "hero": {
                "at": [2.9, 1.0, 2.5],
                "facing": -85,
                "look": "girl",
                "keys": [
                    {"f": 0, "at": [2.9, 1.0, 2.5], "facing": -85},
                    {"f": "@slipped", "at": [2.6, 0.7, 2.75], "facing": 40},
                    {"f": "@held", "at": [2.86, 1.0, 2.48], "facing": -85},
                    {"f": "end", "at": [2.86, 1.0, 2.48], "facing": -85},
                ],
            },
            "girl": {
                "at": [2.0, -0.9, 3.7],
                "facing": 180,
                "look": "hero",
                "keys": [
                    {"f": 0, "at": [2.0, -0.9, 3.7], "facing": 180},
                    {"f": "@held", "at": [2.0, -0.9, 3.7], "facing": 180},
                    {"f": "@dragged-20", "at": [1.7, -0.75, 3.5], "facing": 195},
                    {"f": "@dragged-10", "at": [0.6, -0.45, 3.0], "facing": 168},
                    {"f": "@dragged", "at": [0.8, 0.0, -0.45], "facing": -35},
                    {"f": "end", "at": [0.8, 0.0, -0.45], "facing": -35},
                ],
            },
        },
        acts={
            **{k: [dict(a) for a in v] for k, v in town31_acts.items()},
            "hero": [{"kind": "stomp", "f": 0, "len": 20},
                     {"kind": "lean", "f": "@slipped", "len": 16},
                     {"kind": "reach", "f": "@held", "target": [3.5, 2.0, 2.5], "len": 30},
                     {"kind": "lean", "f": "@held", "len": 40},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "girl": [{"kind": "armsUp", "f": 0, "len": 60},
                     {"kind": "reach", "f": 0, "target": [2.86, 1.2, 2.48], "len": 60},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
        },
        raw={
            "blockProps": taut_chain_dynamic(hand_keys, girl_keys, n=12),
        },
    )

    # 32 The whole town watched us breathe on the cold stones (cut)
    town32_figs = {
        "vil1": {"at": [-3.4, 0.0, -0.95], "facing": 0, "look": "hero"},
        "vil2": {"at": [-2.4, 0.0, -0.95], "facing": 0, "look": "hero"},
        "vil3": {"at": [-1.4, 0.0, -0.95], "facing": 0, "look": "hero"},
        "vil4": {"at": [2.7, 0.0, -0.95], "facing": 0, "look": "hero"},
        "vil5": {"at": [3.5, 0.0, -0.95], "facing": 0, "look": "hero"},
        "vil6": {"at": [0.1, 0.0, -1.2], "facing": 0, "look": "hero"},
        "kid1": {"at": [-4.3, 0.0, -0.95], "facing": 0, "look": "hero"},
    }
    sb.add_shot(
        "32",
        set_name="dock-festival-b",
        shot="two_shot",
        subject="two:hero,girl",
        azimuth=-14,
        azimuth_to=10,
        elevation=8,
        elevation_to=6,
        cut=True,
        card="Hero and girl sit safe on the bank breathing hard while the town watches",
        figs={
            **town32_figs,
            "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [1.7, -0.4, 1.0]},
            "girl": {"at": [0.8, 0.0, -0.45], "facing": 0, "look": [0.8, -0.4, 1.0]},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "sigh", "f": "@breathe", "len": 30},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": 22},
                     {"kind": "expr", "f": "@breathe", "expr": "happy", "len": "end"}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "lean", "f": "@breathe", "len": 30},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": 22},
                     {"kind": "expr", "f": "@breathe", "expr": "happy", "len": "end"}],
            "vil1": [{"kind": "expr", "f": 0, "expr": "worried", "len": 24},
                     {"kind": "expr", "f": "@watched", "expr": "happy", "len": "end"}],
            "vil2": [{"kind": "expr", "f": 0, "expr": "worried", "len": 24},
                     {"kind": "armsCrossed", "f": 10, "len": 40},
                     {"kind": "expr", "f": "@watched", "expr": "happy", "len": "end"}],
            "vil3": [{"kind": "expr", "f": 0, "expr": "worried", "len": 24},
                     {"kind": "nod", "f": "@watched", "len": 22},
                     {"kind": "expr", "f": "@watched", "expr": "happy", "len": "end"}],
            "vil4": [{"kind": "expr", "f": 0, "expr": "worried", "len": 24},
                     {"kind": "nod", "f": "@watched", "len": 22},
                     {"kind": "expr", "f": "@watched", "expr": "happy", "len": "end"}],
            "vil5": [{"kind": "expr", "f": 0, "expr": "worried", "len": 24},
                     {"kind": "armsCrossed", "f": 8, "len": 40},
                     {"kind": "expr", "f": "@watched", "expr": "happy", "len": "end"}],
            "vil6": [{"kind": "expr", "f": 0, "expr": "worried", "len": 24},
                     {"kind": "nod", "f": "@watched", "len": 22},
                     {"kind": "expr", "f": "@watched", "expr": "happy", "len": "end"}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "worried", "len": 24},
                     {"kind": "nod", "f": "@watched", "len": 22},
                     {"kind": "expr", "f": "@watched", "expr": "happy", "len": "end"}],
        },
        raw={"blockProps": [worn_scarf(0.8, -0.45, 0.86)]},
    )

    # 33 She was safe, and the glass pond went completely still (no cut)
    sb.add_shot(
        "33",
        set_name="dock-festival-b",
        shot="high_angle",
        subject={"at": [1.2, 0.4, 1.4], "facing": 0, "h": 1.8, "min_d": 5.2},
        azimuth=-12,
        azimuth_to=8,
        elevation=22,
        elevation_to=16,
        fov=50,
        fov_to=46,
        figs={
            **{k: dict(v) for k, v in town32_figs.items()},
            "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [1.7, -0.4, 1.0]},
            "girl": {"at": [0.8, 0.0, -0.45], "facing": 0, "look": [0.8, -0.4, 1.0]},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "sigh", "f": 8, "len": 28}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 6, "len": 18}],
            "vil1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 6, "len": 20}],
            "vil2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "armsCrossed", "f": 0, "len": 999},
                     {"kind": "nod", "f": 12, "len": 18}],
            "vil3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 8, "len": 20}],
            "vil4": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 4, "len": 20}],
            "vil5": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "armsCrossed", "f": 0, "len": 999}],
            "vil6": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 10, "len": 20}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 6, "len": 18}],
        },
        raw={"blockProps": [worn_scarf(0.8, -0.45, 0.86)]},
    )

    # ================================================================ pond-dawn 34-39
    # 34 Then everyone pointed past us at the dark water (cut)
    town34_figs = {
        "vil1": {"at": [-3.6, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "vil2": {"at": [-2.7, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "vil3": {"at": [-1.8, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "vil4": {"at": [2.7, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "vil5": {"at": [3.6, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "vil6": {"at": [4.5, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "kid1": {"at": [-4.4, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "kid2": {"at": [5.3, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "kid3": {"at": [-5.2, 0.0, -0.95], "facing": 0, "look": [1.2, 0.0, 1.8]},
        "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [1.2, -0.8, 1.3]},
        "girl": {"at": [0.8, 0.0, -0.45], "facing": 0, "look": [0.8, -0.8, 1.3]},
    }
    town34_acts = {}
    for i, fid in enumerate(("vil1", "vil2", "vil3", "vil4", "vil5", "vil6", "kid1", "kid2", "kid3")):
        town34_acts[fid] = [
            {"kind": "point", "f": "@pointed", "target": [1.2, 0.0, 1.8], "len": 36},
            {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
            {"kind": "bounce", "f": 4 + (i % 3) * 6, "n": 3, "every": 18, "hop": 0.12},
        ]
    sb.add_shot(
        "34",
        set_name="pond-dawn",
        shot="wide",
        subject={"at": [0.6, 0.7, 1.2], "facing": 0, "h": 2.0, "min_d": 5.6},
        azimuth=-18,
        azimuth_to=8,
        elevation=12,
        elevation_to=8,
        fov=52,
        fov_to=46,
        cut=True,
        card="Dawn: the town and kids on the bank point past the seated pair at the water",
        figs=town34_figs,
        acts={
            **town34_acts,
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
        },
        raw={"blockProps": [worn_scarf(0.8, -0.45, 0.86)]},
    )

    # 35 There in the glass pond was my reflection right beside hers (cut)
    sb.add_shot(
        "35",
        set_name="pond-dawn",
        shot="high_angle",
        subject={"at": [1.25, 0.1, 0.9], "facing": 0, "h": 1.6, "min_d": 4.6},
        azimuth=-10,
        elevation=32,
        cut=True,
        card="Two-part: dawn pond shows the hero's reflection beside the girl's; hero smiles through tears",
        sub_shots=[
            {"shot": "high_angle", "subject": {"at": [1.25, 0.1, 0.9], "facing": 0, "h": 1.6, "min_d": 4.6},
             "start": 0, "end": "@reflection", "azimuth": -10, "azimuthTo": 4,
             "elevation": 32, "elevationTo": 26, "fov": 50, "fovTo": 46, "headroom": 0.24},
            {"shot": "medium", "subject": {"targets": ["hero", "girl"]}, "start": "@reflection", "end": "end",
             "azimuth": -8, "azimuthTo": 6, "elevation": 20, "elevationTo": 14, "fov": 44, "fovTo": 38, "headroom": 0.2},
        ],
        figs={
            "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [1.7, -0.8, 1.0]},
            "girl": {"at": [0.8, 0.0, -0.45], "facing": 0, "look": [0.8, -0.8, 1.0]},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "neutral", "len": 14},
                     {"kind": "expr", "f": "@reflection", "expr": "happy_tears", "len": 50}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
        },
        raw={
            "blockProps": [worn_scarf(0.8, -0.45, 0.86)],
            "waterReflections": [dict(HERO_REF), dict(GIRL_REF)],
        },
    )

    # 36 The old lamplighter hung a new lantern on the dock post (cut)
    sb.add_shot(
        "36",
        set_name="pond-dawn",
        shot="medium",
        subject={"at": [2.9, 1.9, 2.4], "facing": 0, "h": 2.4, "min_d": 4.2},
        azimuth=-14,
        elevation=10,
        cut=True,
        card="Two-part: lamplighter reaches up and a new lantern pops onto the dock post",
        sub_shots=[
            {"shot": "medium", "subject": {"at": [2.9, 1.9, 2.4], "facing": 0, "h": 2.4, "min_d": 4.2},
             "start": 0, "end": "@hung", "azimuth": -14, "azimuthTo": 4,
             "elevation": 10, "elevationTo": 8, "fov": 44, "fovTo": 40, "headroom": 0.22},
            {"shot": "wide", "subject": {"at": [2.3, 1.5, 2.0], "facing": 0, "h": 2.6, "min_d": 5.2},
             "start": "@hung", "end": "end", "azimuth": -10, "azimuthTo": 8,
             "elevation": 12, "elevationTo": 9, "fov": 48, "fovTo": 44, "headroom": 0.24},
        ],
        figs={
            "lamp": {"at": [2.5, 1.0, 2.35], "facing": -81.5, "look": [3.5, 2.5, 2.5]},
            "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [2.5, 1.4, 2.1]},
            "girl": {"at": [0.8, 0.0, -0.45], "facing": 0, "look": [2.5, 1.4, 2.1]},
        },
        acts={
            "lamp": [{"kind": "reach", "f": "@hung", "target": [3.5, 3.5, 2.5], "len": 20},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": "@hung", "len": 18}],
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
        },
        raw={
            "blockProps": [worn_scarf(0.8, -0.45, 0.86)],
            "waterReflections": [dict(HERO_REF), dict(GIRL_REF)],
            "waves": [{"from": "air", "to": "base", "cells": [[3, 3, 2, "@hung"]]}],
            "bursts": [
                {"f": "@hung", "at": [3.5, 3.5, 2.5], "colors": WARM_COLORS, "n": 20, "speed": 2.6, "size": 0.11},
                {"f": "@hung+6", "at": [3.5, 3.3, 2.5], "colors": WARM_COLORS, "n": 12, "speed": 1.8, "size": 0.09},
            ],
        },
    )

    # 37 The other kids walked over and sat beside me (no cut)
    sb.add_shot(
        "37",
        set_name="pond-dawn",
        shot="wide",
        subject={"at": [1.2, 0.6, 1.0], "facing": 0, "h": 2.0, "min_d": 5.8},
        azimuth=-14,
        azimuth_to=10,
        elevation=12,
        elevation_to=8,
        figs={
            "lamp": {"at": [2.5, 1.0, 2.35], "facing": -81.5, "look": [3.5, 2.5, 2.5]},
            "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [1.7, -0.4, 1.0]},
            "girl": {"at": [0.8, 0.0, -0.45], "facing": 0, "look": [0.8, -0.4, 1.0]},
            "kid1": {"walk": {"via": [[-5.2, 0.0, -0.45], [-0.1, 0.0, -0.45]], "frames": [0, 40]},
                     "facing": -90},
            "kid2": {"walk": {"via": [[7.8, 0.0, -0.45], [2.6, 0.0, -0.45]], "frames": [0, 40]},
                     "facing": 90},
            "kid3": {"walk": {"via": [[8.2, 0.0, -0.45], [3.4, 0.0, -0.45]], "frames": [0, 40]},
                     "facing": 90},
        },
        acts={
            "lamp": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 8, "len": 18},
                     {"kind": "wave", "f": 14, "side": "r", "len": 24}],
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 8, "side": "r", "len": 18},
                     {"kind": "sit", "f": "@sat", "len": 999}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 8, "side": "l", "len": 18},
                     {"kind": "sit", "f": "@sat", "len": 999}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 8, "side": "r", "len": 18},
                     {"kind": "sit", "f": "@sat", "len": 999}],
        },
        raw={
            "blockProps": [worn_scarf(0.8, -0.45, 0.86)],
            "waterReflections": [dict(HERO_REF), dict(GIRL_REF)],
        },
    )

    # 38 The girl wrapped the red scarf around both our shoulders (no cut)
    sb.add_shot(
        "38",
        set_name="pond-dawn",
        shot="two_shot",
        subject="two:hero,girl",
        azimuth=-14,
        azimuth_to=8,
        elevation=8,
        elevation_to=6,
        figs={
            "lamp": {"at": [2.5, 1.0, 2.35], "facing": -81.5, "look": [3.5, 2.5, 2.5]},
            "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [1.25, 0.9, -0.3]},
            "girl": {"at": [0.8, 0.0, -0.45], "facing": -60, "look": [1.25, 0.9, -0.35]},
            "kid1": {"at": [-0.1, 0.0, -0.45], "facing": 0, "look": "hero"},
            "kid2": {"at": [2.6, 0.0, -0.45], "facing": 0, "look": "hero"},
            "kid3": {"at": [3.4, 0.0, -0.45], "facing": 0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": "@wrapped", "len": 18}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "reach", "f": "@wrapped", "target": [1.25, 1.0, -0.3], "len": 18},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
            "lamp": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": "@wrapped", "len": 18}],
            "kid1": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": "@wrapped", "len": 18}],
            "kid2": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": "@wrapped", "len": 16}],
            "kid3": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": "@wrapped", "len": 16}],
        },
        raw={
            "blockProps": [
                worn_scarf(0.8, -0.45, 0.86, path=[
                    {"f": 0, "at": [0.8, 0.86, -0.45], "facing": 0.0, "hidden": False},
                    {"f": "@wrapped", "at": [0.8, 0.86, -0.45], "facing": 0.0, "hidden": True},
                ]),
                shared_scarf(show_at="@wrapped"),
            ],
            "waterReflections": [dict(HERO_REF), dict(GIRL_REF)],
        },
    )

    # 39 I was never invisible in this town again (no cut)
    sb.add_shot(
        "39",
        set_name="pond-dawn",
        shot="wide",
        subject={"at": [1.6, 0.9, 0.7], "facing": 0, "h": 2.2, "min_d": 6.0},
        azimuth=-14,
        azimuth_to=10,
        elevation=14,
        elevation_to=10,
        fov=52,
        fov_to=46,
        figs={
            "lamp": {"at": [2.5, 1.0, 2.35], "facing": -81.5, "look": [1.2, 0.8, -0.45]},
            "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [1.2, -0.3, 1.0]},
            "girl": {"at": [0.8, 0.0, -0.45], "facing": 0, "look": [1.5, -0.3, 1.0]},
            "kid1": {"at": [-0.1, 0.0, -0.45], "facing": 0, "look": "hero"},
            "kid2": {"at": [2.6, 0.0, -0.45], "facing": 0, "look": "hero"},
            "kid3": {"at": [3.4, 0.0, -0.45], "facing": 0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 6, "len": 18}],
            "lamp": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 4, "side": "r", "len": 24}],
            "kid1": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 6, "n": 2, "every": 20, "hop": 0.08}],
            "kid2": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 8, "len": 18}],
            "kid3": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 12, "len": 18}],
        },
        raw={
            "blockProps": [shared_scarf()],
            "waterReflections": [dict(HERO_REF), dict(GIRL_REF)],
        },
    )

    # ================================================================ pond-dawn-end 40
    # 40 In this town, the glass pond finally showed me (cut)
    sb.add_shot(
        "40",
        set_name="pond-dawn-end",
        shot="high_angle",
        subject={"at": [1.2, 0.7, 0.9], "facing": 0, "h": 2.0, "min_d": 6.0},
        azimuth=-12,
        azimuth_to=6,
        elevation=28,
        elevation_to=22,
        fov=52,
        fov_to=46,
        headroom=0.26,
        cut=True,
        card="Closing dawn wide: everyone seated together on the bank, shared scarf, both reflections in the glass pond",
        figs={
            "hero": {"at": [1.7, 0.0, -0.45], "facing": 0, "look": [1.5, -0.5, 1.1]},
            "girl": {"at": [0.8, 0.0, -0.45], "facing": 0, "look": [1.1, -0.5, 1.1]},
            "kid1": {"at": [-0.1, 0.0, -0.45], "facing": 0, "look": "hero"},
            "kid2": {"at": [2.6, 0.0, -0.45], "facing": 0, "look": "hero"},
            "kid3": {"at": [3.4, 0.0, -0.45], "facing": 0, "look": "hero"},
            "lamp": {"at": [2.5, 1.0, 2.35], "facing": -81.5, "look": [3.5, 2.5, 2.5]},
            "vil1": {"at": [-3.4, 0.0, -0.95], "facing": 0, "look": "hero"},
            "vil2": {"at": [-2.4, 0.0, -0.95], "facing": 0, "look": "hero"},
            "vil3": {"at": [4.2, 0.0, -0.95], "facing": 0, "look": "hero"},
            "vil4": {"at": [-4.4, 0.0, -0.95], "facing": 0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 8, "len": 18}],
            "girl": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "lean", "f": 10, "len": 30}],
            "kid1": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "r", "len": 20}],
            "kid2": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 10, "len": 16}],
            "kid3": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 8, "side": "l", "len": 20}],
            "lamp": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 4, "side": "r", "len": 22}],
            "vil1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 6, "len": 18}],
            "vil2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 8, "side": "r", "len": 20}],
            "vil3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 10, "len": 18}],
            "vil4": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "nod", "f": 12, "len": 18}],
        },
        raw={
            "blockProps": [shared_scarf()],
            "waterReflections": [dict(HERO_REF), dict(GIRL_REF)],
        },
    )
