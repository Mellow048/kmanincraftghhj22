#!/usr/bin/env python3
"""Shots 15-29 for `in-this-town-no-reflection`."""
from __future__ import annotations

from _kit import (
    refl, worn_scarf, tied_scarf, hand_scarf, taut_chain_static,
    WOOD_COLORS, WATER_COLORS,
)

HERO_BANK = [0.9, 0.0, -0.45]


def add(sb) -> None:
    # ================================================================ dock-dusk 15-18
    # 15 I pointed at the empty water and looked down (cut)
    sb.add_shot(
        "15",
        set_name="dock-dusk",
        shot="two_shot",
        subject="two:hero,girl",
        cut=True,
        card="Dusk dock: hero points at the empty water, girl beside him",
        figs={
            "hero": {"at": [1.6, 1.0, 1.5], "facing": 90, "look": [0.2, 0.1, 1.6]},
            "girl": {"at": [1.6, 1.0, 2.4], "facing": 90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "point", "f": "@pointed", "target": [-0.5, -0.05, 1.5], "len": 24},
                     {"kind": "headDrop", "f": "@down", "len": 30},
                     {"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
            "girl": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
        raw={"blockProps": [worn_scarf(1.6, 2.4, 2.42)]},
    )

    # 16 She sat down beside me on the cold dock (no cut)
    sb.add_shot(
        "16",
        set_name="dock-dusk",
        shot="three_quarter",
        subject="two:hero,girl",
        figs={
            "hero": {"at": [1.6, 1.0, 1.5], "facing": 90, "look": [0.2, -0.2, 1.6]},
            "girl": {"at": [1.6, 1.0, 2.4], "facing": 90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": "@sat", "len": 999},
                     {"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
            "girl": [{"kind": "sit", "f": "@sat", "len": 999},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"},
                     {"kind": "nod", "f": 8, "len": 16}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
        raw={"blockProps": [worn_scarf(1.6, 2.4, 2.42)]},
    )

    # 17 She untied her red scarf and tied it to the dock post (cut)
    sb.add_shot(
        "17",
        set_name="dock-dusk",
        shot="two_shot",
        subject={"targets": ["hero", "girl"], "facing": 0, "min_d": 5.2},
        cut=True,
        card="Two-part: girl rises, carries her red scarf to the dock post and ties it there",
        sub_shots=[
            {"shot": "two_shot", "subject": {"targets": ["hero", "girl"], "facing": 0, "min_d": 5.2},
             "start": 0, "end": "@tied",
             "azimuth": -35, "azimuthTo": -28, "elevation": 8, "elevationTo": 6,
             "fov": 46, "fovTo": 42, "headroom": 0.24},
            {"shot": "medium", "subject": "girl", "start": "@tied", "end": "end",
             "azimuth": -92, "azimuthTo": -104, "elevation": 10, "elevationTo": 7,
             "fov": 56, "fovTo": 50, "min_d": 6.0, "headroom": 0.22},
        ],
        figs={
            "hero": {"at": [1.6, 1.0, 1.5], "facing": -60, "look": [2.62, 1.8, 2.38]},
            "girl": {
                "at": [1.6, 1.0, 2.4],
                "facing": -90,
                "look": [3.5, 2.3, 2.5],
                "keys": [
                    {"f": 0, "at": [1.6, 1.0, 2.4], "facing": -90},
                    {"f": "@untied", "at": [2.2, 1.0, 2.4], "facing": -85},
                    {"f": "@tied", "at": [2.62, 1.0, 2.38], "facing": -75},
                ],
            },
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
            "girl": [{"kind": "reach", "f": "@untied", "target": [2.62, 2.25, 2.4], "len": 14},
                     {"kind": "reach", "f": "@tied", "target": [3.5, 2.3, 2.5], "len": 16},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
        raw={
            "tags": ["exit:hero"],
            "blockProps": [
                worn_scarf(1.6, 2.4, 2.42, path=[
                    {"f": 0, "at": [1.6, 2.42, 2.4], "facing": 0.0, "ease": "linear"},
                    {"f": "@untied", "at": [2.2, 2.42, 2.4], "facing": 0.0, "ease": "linear"},
                    {"f": "@tied-8", "at": [2.58, 2.42, 2.38], "facing": 0.0, "ease": "linear"},
                    {"f": "@tied", "at": [2.62, 2.42, 2.38], "facing": 0.0, "hidden": True},
                ]),
                tied_scarf(show_at="@tied"),
            ],
        },
    )

    # 18 "Now the pond knows somebody is waiting for you." (no cut)
    sb.add_shot(
        "18",
        set_name="dock-dusk",
        shot="two_shot",
        subject="two:hero,girl",
        azimuth=-12,
        azimuth_to=10,
        elevation=6,
        elevation_to=5,
        fov=46,
        fov_to=42,
        min_d=5.0,
        figs={
            "hero": {"at": [1.6, 1.0, 1.5], "facing": -60, "look": "girl"},
            "girl": {"at": [2.62, 1.0, 2.38], "facing": 70, "look": "hero"},
        },
        acts={
            "girl": [{"kind": "talk", "f": 0, "len": "end"},
                     {"kind": "nod", "f": "@waiting", "len": 18},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "neutral", "len": "end"},
                     {"kind": "nod", "f": 8, "len": 16}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
        raw={"blockProps": [tied_scarf()]},
    )

    # ================================================================ pond-festival 19-23
    town19 = {
        "hero": {"at": [0.9, 0.0, -0.45], "facing": 0, "look": [0.9, -0.4, 1.4]},
        "girl": {"at": [1.1, 0.0, -0.45], "facing": 0, "look": [1.1, -0.3, 1.4]},
        "kid1": {"at": [-3.0, 0.0, -0.45], "facing": 0, "look": [-3.0, -0.2, 1.2]},
        "kid2": {"at": [-2.0, 0.0, -0.45], "facing": 0, "look": [-2.0, -0.2, 1.2]},
        "kid3": {"at": [-1.0, 0.0, -0.45], "facing": 0, "look": [-1.0, -0.2, 1.2]},
        "vil1": {"at": [-4.6, 0.0, -0.45], "facing": 0, "look": [0.0, 0.4, 2.0]},
        "vil2": {"at": [3.7, 0.0, -0.45], "facing": 0, "look": [1.0, 0.4, 2.0]},
        "vil3": {"at": [4.7, 0.0, -0.45], "facing": 0, "look": [1.0, 0.4, 2.0]},
        "vil4": {"at": [-5.6, 0.0, -0.45], "facing": 0, "look": [0.0, 0.4, 2.0]},
        "vil5": {"at": [5.6, 0.0, -0.45], "facing": 0, "look": [1.0, 0.4, 2.0]},
        "vil6": {"at": [-3.6, 0.0, -0.45], "facing": 0, "look": [0.0, 0.4, 2.0]},
    }
    lantern_props = [{"id": f"lantern-{k}", "item": "lantern", "heldBy": k}
                     for k in ("vil1", "vil2", "vil3", "vil4", "vil5", "vil6", "girl")]

    # 19 Winter festival lanterns glowed all around the glass pond (cut)
    sb.add_shot(
        "19",
        set_name="pond-festival",
        shot="establishing",
        subject={"at": [0.2, 1.0, 0.8], "facing": 0, "h": 2.2, "min_d": 6.0},
        azimuth=-22,
        azimuth_to=-6,
        elevation=16,
        elevation_to=10,
        fov=54,
        fov_to=48,
        cut=True,
        card="Night lantern festival: whole town on the bank with glowing lanterns around the glass pond",
        figs=dict(town19),
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"},
                     {"kind": "lookCam", "f": 14, "len": 30}],
            "girl": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 4, "n": 3, "every": 18, "hop": 0.14}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 2, "n": 3, "every": 16, "hop": 0.16}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "r", "len": 24}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 8, "n": 3, "every": 16, "hop": 0.16}],
            "vil1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 4, "side": "r", "len": 24},
                     {"kind": "bounce", "f": 6, "n": 3, "every": 20, "hop": 0.10}],
            "vil2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 2, "n": 3, "every": 20, "hop": 0.10}],
            "vil3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 8, "side": "l", "len": 24}],
            "vil4": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 4, "n": 3, "every": 20, "hop": 0.10}],
            "vil5": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "r", "len": 24}],
            "vil6": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 10, "n": 3, "every": 20, "hop": 0.10}],
        },
        props=lantern_props,
        raw={"waterReflections": refl("girl", "kid1", "kid2", "kid3")},
    )

    # 20 The whole town gathered to float paper lanterns (no cut)
    sb.add_shot(
        "20",
        set_name="pond-festival",
        shot="wide",
        subject={"at": [0.2, 1.1, 0.9], "facing": 0, "h": 2.2, "min_d": 6.5},
        figs=dict(town19),
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"},
                     {"kind": "headDrop", "f": "@float", "len": 28}],
            "girl": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 2, "n": 4, "every": 14, "hop": 0.18}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 4, "side": "r", "len": 24},
                     {"kind": "bounce", "f": 6, "n": 4, "every": 14, "hop": 0.18}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 2, "n": 4, "every": 14, "hop": 0.18}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 8, "side": "l", "len": 24}],
            "vil1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "present", "f": 4, "target": [-4.6, 1.9, -0.2], "len": 28},
                     {"kind": "wave", "f": 10, "side": "r", "len": 24}],
            "vil2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "present", "f": 2, "target": [3.7, 1.9, -0.2], "len": 28}],
            "vil3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "present", "f": 6, "target": [4.7, 1.9, -0.2], "len": 28},
                     {"kind": "bounce", "f": 8, "n": 3, "every": 18, "hop": 0.10}],
            "vil4": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "present", "f": 4, "target": [-5.6, 1.9, -0.2], "len": 28}],
            "vil5": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "present", "f": 8, "target": [5.6, 1.9, -0.2], "len": 28}],
            "vil6": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "present", "f": 6, "target": [-3.6, 1.9, -0.2], "len": 28},
                     {"kind": "wave", "f": 10, "side": "l", "len": 24}],
        },
        props=lantern_props,
        raw={"waterReflections": refl("girl", "kid1", "kid2", "kid3")},
    )

    # 21 The girl stepped onto the old dock holding a paper lantern (cut)
    sb.add_shot(
        "21",
        set_name="pond-festival",
        shot="three_quarter",
        subject="girl",
        azimuth=-20,
        elevation=6,
        cut=True,
        card="Two-part: girl with lantern steps from bank onto the old dock",
        sub_shots=[
            {"shot": "three_quarter", "subject": "girl", "start": 0, "end": "@lantern",
             "azimuth": -20, "azimuthTo": -6, "elevation": 6, "elevationTo": 4, "fov": 46, "fovTo": 42},
            {"shot": "medium", "subject": "girl", "start": "@lantern", "end": "end",
             "azimuth": 12, "azimuthTo": -4, "elevation": 5, "elevationTo": 3, "fov": 44, "fovTo": 38},
        ],
        figs={
            "hero": {"at": [0.9, 0.0, -0.45], "facing": 0, "look": "girl"},
            "vil1": {"at": [-2.2, 0.0, -0.45], "facing": 0, "look": "girl"},
            "vil2": {"at": [3.4, 0.0, -0.45], "facing": 0, "look": "girl"},
            "kid1": {"at": [-1.2, 0.0, -0.45], "facing": 0, "look": "girl"},
            "girl": {"walk": {"via": [[1.1, 0.0, -0.45], [1.5, 0.5, 0.2], [1.8, 1.0, 1.2], [2.4, 1.0, 2.9]],
                              "frames": [0, 34]},
                     "facing": -27, "look": [2.2, 1.2, 3.6]},
        },
        acts={
            "girl": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "l", "len": 20},
                     {"kind": "reach", "f": "@lantern", "target": [1.9, 1.8, 3.3], "len": 22}],
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
            "vil1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 4, "n": 3, "every": 16, "hop": 0.12}],
            "vil2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "r", "len": 22}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 2, "n": 3, "every": 16, "hop": 0.14}],
        },
        props=[{"id": "girl-lantern", "item": "lantern", "heldBy": "girl"}],
        raw={
            "waterReflections": refl("kid1", "vil1", "vil2"),
            "blockProps": [tied_scarf()],
        },
    )

    # 22 The floorboards creaked and cracked under her boots (no cut)
    sb.add_shot(
        "22",
        set_name="pond-festival",
        shot="high_angle",
        subject="girl",
        azimuth=-16,
        azimuth_to=8,
        elevation=24,
        elevation_to=18,
        min_d=3.6,
        figs={
            "hero": {"at": [0.9, 0.0, -0.45], "facing": 0, "look": "girl"},
            "vil1": {"at": [-2.2, 0.0, -0.45], "facing": 0, "look": "girl"},
            "vil2": {"at": [3.4, 0.0, -0.45], "facing": 0, "look": "girl"},
            "kid1": {"at": [-1.2, 0.0, -0.45], "facing": 0, "look": "girl"},
            "girl": {"at": [2.4, 1.0, 2.9], "facing": 0, "look": [2.2, 0.8, 3.8]},
        },
        acts={
            "girl": [{"kind": "doubleTake", "f": "@creaked", "len": 14},
                     {"kind": "footTest", "f": "@creaked", "len": 20},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "@cracked"},
                     {"kind": "expr", "f": "@cracked", "expr": "shock", "len": "end"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"},
                     {"kind": "expr", "f": "@cracked", "expr": "shock", "len": "end"}],
            "vil1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "@cracked"},
                     {"kind": "expr", "f": "@cracked", "expr": "shock", "len": "end"}],
            "vil2": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
        },
        props=[{"id": "girl-lantern", "item": "lantern", "heldBy": "girl"}],
        raw={
            "waterReflections": refl("kid1", "vil1", "vil2"),
            "blockProps": [tied_scarf()],
            "blockfx": [{"from": [1, 0, 3], "to": [2, 0, 4], "glassy": 34, "stagger": 2}],
            "outlines": [{"from": [1, 0, 3], "to": [2, 0, 4], "color": "#ffb347", "f": "@cracked", "width": 0.05}],
            "bursts": [{"f": "@cracked", "at": [2.2, 1.05, 3.6], "colors": WOOD_COLORS, "n": 18, "speed": 2.4, "size": 0.11}],
        },
    )

    # 23 The boards snapped and she fell into the glass pond (no cut)
    sb.add_shot(
        "23",
        set_name="pond-festival-b",
        shot="three_quarter",
        subject="girl",
        azimuth=-20,
        elevation=18,
        card="Two-part: boards give way and the girl drops through into the pond",
        sub_shots=[
            {"shot": "three_quarter", "subject": "girl", "start": 0, "end": "@snapped",
             "azimuth": -20, "azimuthTo": -6, "elevation": 18, "elevationTo": 13, "fov": 46, "fovTo": 42},
            {"shot": "wide", "subject": {"targets": ["girl", "hero"]}, "start": "@snapped", "end": "end",
             "azimuth": -16, "azimuthTo": 6, "elevation": 14, "elevationTo": 9, "fov": 50, "fovTo": 46},
        ],
        figs={
            "hero": {"at": [0.9, 0.0, -0.45], "facing": 0, "look": "girl"},
            "vil1": {"at": [-2.2, 0.0, -0.45], "facing": 0, "look": "girl"},
            "vil2": {"at": [3.4, 0.0, -0.45], "facing": 0, "look": "girl"},
            "kid1": {"at": [-1.2, 0.0, -0.45], "facing": 0, "look": "girl"},
            "girl": {
                "at": [2.4, 1.0, 2.9],
                "facing": 0,
                "look": [2.2, 0.8, 3.8],
                "keys": [
                    {"f": 0, "at": [2.4, 1.0, 2.9], "facing": 0},
                    {"f": "@snapped", "at": [2.4, 1.0, 3.05], "facing": 0},
                    {"f": "@snapped+4", "at": [2.4, 0.45, 3.35], "facing": 0},
                    {"f": "@fell", "at": [2.1, -0.9, 3.7], "facing": 0},
                    {"f": "end", "at": [2.1, -0.9, 3.7], "facing": 0},
                ],
            },
        },
        acts={
            "girl": [{"kind": "armsUp", "f": "@snapped", "len": "end"},
                     {"kind": "scream", "f": "@fell", "len": 26},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "@snapped"},
                     {"kind": "expr", "f": "@snapped", "expr": "shock", "len": "end"}],
            "hero": [{"kind": "armsUp", "f": "@fell", "len": 30},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "@fell"},
                     {"kind": "expr", "f": "@fell", "expr": "shock", "len": "end"}],
            "vil1": [{"kind": "armsUp", "f": "@fell", "len": 28},
                     {"kind": "expr", "f": 0, "expr": "happy", "len": "@fell"},
                     {"kind": "expr", "f": "@fell", "expr": "shock", "len": "end"}],
            "vil2": [{"kind": "expr", "f": 0, "expr": "worried", "len": "@fell"},
                     {"kind": "expr", "f": "@fell", "expr": "shock", "len": "end"}],
            "kid1": [{"kind": "armsUp", "f": "@fell", "len": 26},
                     {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
        },
        props=[{"id": "girl-lantern", "item": "lantern", "heldBy": "girl"}],
        raw={
            "waterReflections": refl("kid1", "vil1", "vil2"),
            "blockProps": [tied_scarf()],
            "tags": ["airborne:girl"],
            "bursts": [
                {"f": "@snapped", "at": [2.35, 1.0, 3.25], "colors": WOOD_COLORS, "n": 20, "speed": 2.6, "size": 0.12},
                {"f": "@fell", "at": [2.1, 0.05, 3.7], "colors": WATER_COLORS, "n": 26, "speed": 2.8, "size": 0.12},
            ],
        },
    )

    # ================================================================ dock-festival 24-29
    town24 = {
        "hero": {"at": [0.9, 0.0, -0.45], "facing": 0, "look": "girl"},
        "girl": {"at": [2.0, -0.9, 3.7], "facing": -90, "look": "hero"},
        "vil1": {"at": [-2.2, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil2": {"at": [3.4, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil3": {"at": [-3.4, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil4": {"at": [4.4, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil5": {"at": [-1.2, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "vil6": {"at": [5.2, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
        "kid1": {"at": [-4.2, 0.0, -0.45], "facing": 0, "look": [2.5, 0.5, 2.8]},
    }

    # 24 Nobody moved while the dark water swallowed her (cut)
    sb.add_shot(
        "24",
        set_name="dock-festival",
        shot="high_angle",
        subject={"at": [2.0, 0.35, 4.4], "facing": 0, "h": 1.6, "min_d": 9.0},
        azimuth=-12,
        azimuth_to=8,
        elevation=24,
        elevation_to=18,
        fov=52,
        fov_to=46,
        cut=True,
        card="Night: girl in the water under the broken dock; frozen town and hero on the bank",
        figs=dict(town24),
        acts={
            "girl": [{"kind": "armsUp", "f": 0, "len": 999},
                     {"kind": "scream", "f": 4, "len": 28},
                     {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "hero": [{"kind": "fists", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil1": [{"kind": "fists", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil2": [{"kind": "fists", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil3": [{"kind": "fists", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil4": [{"kind": "fists", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil5": [{"kind": "fists", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil6": [{"kind": "fists", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "kid1": [{"kind": "fists", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
        },
        raw={"blockProps": [tied_scarf()], "tags": ["airborne:girl"]},
    )

    # 25 I ran to the post and grabbed the red scarf tied there (no cut)
    sb.add_shot(
        "25",
        set_name="dock-festival",
        shot="medium",
        subject="hero",
        cut=True,
        azimuth=-105,
        azimuth_to=-100,
        elevation=8,
        elevation_to=7,
        fov=46,
        fov_to=42,
        min_d=3.8,
        headroom=0.22,
        figs={
            **{k: dict(v) for k, v in town24.items() if k not in ("hero", "girl")},
            "girl": {"at": [2.0, -0.9, 3.7], "facing": 180, "look": "hero"},
            "hero": {
                "at": [0.9, 0.0, -0.45],
                "facing": -38,
                "look": [2.0, 0.5, 3.7],
                "gait": "run",
                "keys": [
                    {"f": 0, "at": [0.9, 0.0, -0.45], "facing": -38},
                    {"f": "@grabbed-16", "at": [1.6, 1.0, 0.45], "facing": -30},
                    {"f": "@grabbed-8", "at": [2.2, 1.0, 1.6], "facing": -28},
                    {"f": "@grabbed-3", "at": [2.45, 1.0, 2.45], "facing": -78},
                    {"f": "@grabbed", "at": [2.45, 1.0, 2.45], "facing": -80},
                    {"f": "end", "at": [2.45, 1.0, 2.45], "facing": -80},
                ],
            },
        },
        acts={
            "hero": [{"kind": "reach", "f": "@grabbed", "target": [3.5, 2.0, 2.5], "len": 18},
                     {"kind": "expr", "f": 0, "expr": "shock", "len": "@grabbed"},
                     {"kind": "expr", "f": "@grabbed", "expr": "worried", "len": "end"}],
            "girl": [{"kind": "armsUp", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil1": [{"kind": "armsUp", "f": 6, "len": 30}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil2": [{"kind": "point", "f": 8, "target": [2.5, 0.5, 2.8], "len": 26}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil3": [{"kind": "headGrab", "f": 8, "len": 26}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil4": [{"kind": "armsUp", "f": 8, "len": 28}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil5": [{"kind": "point", "f": 10, "target": [2.5, 0.5, 2.8], "len": 24}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "vil6": [{"kind": "armsUp", "f": 10, "len": 28}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
            "kid1": [{"kind": "headGrab", "f": 8, "len": 24}, {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
        },
        raw={
            "tags": ["airborne:girl"],
            "blockProps": [
                tied_scarf(hide_at="@grabbed"),
                hand_scarf([
                    {"f": 0, "at": [3.5, 2.1, 2.5], "facing": 0.0, "hidden": True},
                    {"f": "@grabbed-8", "at": [3.5, 2.1, 2.5], "facing": 0.0, "hidden": True},
                    {"f": "@grabbed", "at": [2.45, 2.05, 2.45], "facing": 0.0, "hidden": False},
                    {"f": "end", "at": [2.45, 2.05, 2.45], "facing": 0.0, "hidden": False},
                ]),
            ],
        },
    )

    # 26 I crawled across the cracking boards to reach her (cut)
    sb.add_shot(
        "26",
        set_name="dock-festival",
        shot="three_quarter",
        subject={"targets": ["hero", "girl"], "facing": 0},
        azimuth=-16,
        azimuth_to=6,
        elevation=16,
        elevation_to=11,
        fov=46,
        fov_to=42,
        headroom=0.14,
        cut=True,
        card="Hero crouches at the cracking dock edge reaching down to the girl in the water",
        figs={
            "hero": {
                "at": [2.45, 1.0, 2.45],
                "facing": 25,
                "look": "girl",
                "keys": [
                    {"f": 0, "at": [2.45, 1.0, 2.45], "facing": 25},
                    {"f": "end", "at": [2.45, 1.0, 2.78], "facing": 25},
                ],
            },
            "girl": {"at": [2.0, -0.9, 3.7], "facing": -90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 0, "len": 999},
                     {"kind": "reach", "f": "@reach", "target": [2.0, 0.0, 3.65], "len": 24},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "girl": [{"kind": "armsUp", "f": 0, "len": 999},
                     {"kind": "reach", "f": 0, "target": [2.5, 1.0, 2.8], "len": 999},
                     {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
        },
        raw={
            "tags": ["airborne:girl"],
            "blockProps": [
                hand_scarf([
                    {"f": 0, "at": [2.45, 1.8, 2.45], "facing": 0.0},
                    {"f": "end", "at": [2.45, 1.55, 2.72], "facing": 0.0},
                ]),
            ],
            "blockfx": [{"from": [2, 0, 1], "to": [3, 0, 2], "glassy": 16, "stagger": 2}],
            "outlines": [{"from": [2, 0, 1], "to": [3, 0, 2], "color": "#ffb347", "f": "@cracking", "width": 0.05}],
            "bursts": [{"f": "@cracking", "at": [2.7, 1.02, 2.65], "colors": WOOD_COLORS, "n": 16, "speed": 2.2, "size": 0.10}],
        },
    )

    # 27 The scarf slid loose, so I braced my boots on the post (no cut)
    sb.add_shot(
        "27",
        set_name="dock-festival",
        shot="two_shot",
        subject={"targets": ["hero", "girl"], "facing": 0},
        azimuth=-18,
        azimuth_to=4,
        elevation=8,
        elevation_to=5,
        fov=46,
        fov_to=42,
        headroom=0.14,
        figs={
            "hero": {
                "at": [2.45, 1.0, 2.78],
                "facing": 25,
                "look": "girl",
                "keys": [
                    {"f": 0, "at": [2.45, 1.0, 2.78], "facing": 25},
                    {"f": "@braced", "at": [2.45, 1.0, 2.45], "facing": -85},
                    {"f": "end", "at": [2.45, 1.0, 2.45], "facing": -85},
                ],
            },
            "girl": {"at": [2.0, -0.9, 3.7], "facing": -90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "stomp", "f": "@braced", "len": 24},
                     {"kind": "lean", "f": "@braced", "len": 30},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "girl": [{"kind": "armsUp", "f": 0, "len": 60},
                     {"kind": "reach", "f": "@braced", "target": [2.45, 1.1, 2.7], "len": 30},
                     {"kind": "expr", "f": 0, "expr": "shock", "len": "end"}],
        },
        raw={
            "tags": ["airborne:girl"],
            "blockProps": [
                hand_scarf([
                    {"f": 0, "at": [2.45, 1.55, 2.72], "facing": 0.0},
                    {"f": "@slid-8", "at": [2.45, 1.55, 2.72], "facing": 0.0},
                    {"f": "@slid", "at": [2.45, 1.15, 2.45], "facing": 0.0},
                    {"f": "end", "at": [2.45, 1.15, 2.45], "facing": 0.0},
                ]),
            ],
        },
    )

    # 28 I threw the long red end out to her across the water (cut)
    sb.add_shot(
        "28",
        set_name="dock-festival",
        shot="two_shot",
        subject={"targets": ["hero", "girl"], "facing": 0},
        azimuth=-14,
        elevation=10,
        cut=True,
        card="Two-part: hero throws the long red end of the scarf; girl catches it in the water",
        sub_shots=[
            {"shot": "two_shot", "subject": {"targets": ["hero", "girl"], "facing": 0}, "start": 0, "end": "@threw",
             "azimuth": -14, "azimuthTo": 6, "elevation": 10, "elevationTo": 7, "fov": 46, "fovTo": 42, "headroom": 0.28},
            {"shot": "three_quarter", "subject": {"targets": ["girl"], "facing": 0}, "start": "@threw", "end": "end",
             "azimuth": -14, "azimuthTo": 6, "elevation": 12, "elevationTo": 8, "fov": 44, "fovTo": 38,
             "min_d": 4.6, "headroom": 0.14},
        ],
        figs={
            "hero": {"at": [2.45, 1.0, 2.45], "facing": 20, "look": [2.0, -0.2, 3.7]},
            "girl": {"at": [2.0, -0.9, 3.7], "facing": -90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "windup", "f": "@threw-14", "len": 10},
                     {"kind": "reach", "f": "@threw-6", "target": [2.0, 0.0, 3.2], "len": 20},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "girl": [{"kind": "armsUp", "f": 0, "len": 60},
                     {"kind": "reach", "f": "@threw+12", "target": [2.0, 0.2, 3.1], "len": 20},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
        },
        raw={
            "tags": ["airborne:girl", "exit:hero"],
            "blockProps": [
                hand_scarf([
                    {"f": 0, "at": [2.45, 2.05, 2.45], "facing": 0.0},
                    {"f": "@threw-8", "at": [2.45, 2.05, 2.45], "facing": 0.0},
                    {"f": "@threw+12", "at": [2.0, 0.25, 3.1], "facing": 0.0},
                    {"f": "end", "at": [2.0, 0.25, 3.1], "facing": 0.0},
                ], long_end=True),
            ],
        },
    )

    # 29 She caught it, and I pulled with all my strength (no cut)
    sb.add_shot(
        "29",
        set_name="dock-festival",
        shot="two_shot",
        subject={"targets": ["hero", "girl"], "facing": 0},
        azimuth=-14,
        azimuth_to=6,
        elevation=8,
        elevation_to=5,
        fov=46,
        fov_to=42,
        headroom=0.14,
        figs={
            "hero": {"at": [2.45, 1.0, 2.45], "facing": 20, "look": "girl"},
            "girl": {
                "at": [2.0, -0.9, 3.7],
                "facing": 180,
                "look": "hero",
                "keys": [
                    {"f": 0, "at": [2.0, -0.9, 3.7], "facing": 180},
                    {"f": "@caught+6", "at": [1.85, -0.88, 3.62], "facing": 180},
                    {"f": "@caught+18", "at": [1.35, -0.72, 3.55], "facing": 85},
                    {"f": "@caught+30", "at": [0.62, -0.55, 3.25], "facing": 108},
                    {"f": "@caught+42", "at": [0.55, -0.45, 2.25], "facing": 180},
                    {"f": "end", "at": [0.55, -0.45, 2.25], "facing": -85},
                ],
            },
        },
        acts={
            "hero": [{"kind": "reach", "f": 0, "target": [1.7, 0.0, 3.4], "len": 60},
                     {"kind": "lean", "f": "@pulled", "len": 20},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "girl": [{"kind": "armsUp", "f": 0, "len": 24},
                     {"kind": "reach", "f": "@caught", "target": [1.8, 1.0, 3.2], "len": 24},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
        },
        raw={
            "tags": ["airborne:girl"],
            "blockProps": [
                taut_chain_static([2.45, 2.05, 2.45], [0.55, -0.15, 2.3]),
            ],
        },
    )
