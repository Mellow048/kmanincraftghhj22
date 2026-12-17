#!/usr/bin/env python3
"""Shots 01-14 for `in-this-town-no-reflection`."""
from __future__ import annotations

from _kit import refl, worn_scarf, tied_scarf, WOOD_COLORS, WATER_COLORS


HERO_BANK = [0.7, 0.0, -0.45]
KID1_BANK = [-3.8, 0.0, -0.45]
KID2_BANK = [-2.6, 0.0, -0.45]
KID3_BANK = [-1.4, 0.0, -0.45]


def _bank4_look_water(*order):
    base = {
        "hero": {"at": list(HERO_BANK), "facing": 0, "look": [0.7, -0.4, 1.2]},
        "kid1": {"at": list(KID1_BANK), "facing": 0, "look": [-3.8, -0.4, 1.2]},
        "kid2": {"at": list(KID2_BANK), "facing": 0, "look": [-2.6, -0.4, 1.2]},
        "kid3": {"at": list(KID3_BANK), "facing": 0, "look": [-1.4, -0.4, 1.2]},
    }
    return {k: base[k] for k in order} if order else base


def add(sb) -> None:
    # ================================================================ pond-day 01-06
    # 01 hook: glass pond reflects everyone except me
    sb.add_shot(
        "01",
        set_name="pond-day",
        shot="high_angle",
        subject={"at": [0.2, 0.8, 1.0], "facing": 0, "h": 1.8, "min_d": 4.8},
        fov=60,
        fov_to=56,
        cut=True,
        card="Hook: glass pond; three kids' reflections shine on the water beside the reflectionless hero",
        figs=_bank4_look_water("hero", "kid3", "kid1", "kid2"),
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": "end"},
                {"kind": "headDrop", "f": "@except", "len": 30},
            ],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 2, "n": 3, "every": 18, "hop": 0.12}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "r", "len": 26}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 8, "n": 2, "every": 20, "hop": 0.10}],
        },
        raw={"waterReflections": refl("kid1", "kid2", "kid3")},
    )

    # 02 kids leaned over and smiled at their reflection (no cut)
    sb.add_shot(
        "02",
        set_name="pond-day",
        shot="three_quarter",
        subject="two:kid2,kid3",
        figs=_bank4_look_water(),
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"},
                     {"kind": "headDrop", "f": "@their", "len": 30}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "crouch", "f": "@leaned", "len": "end"},
                     {"kind": "reach", "f": "@leaned", "target": [-3.8, -0.2, 0.6], "len": 24}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "crouch", "f": "@leaned", "len": "end"},
                     {"kind": "bounce", "f": 4, "n": 3, "every": 16, "hop": 0.10},
                     {"kind": "reach", "f": "@leaned", "target": [-2.6, -0.2, 0.6], "len": 24}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "crouch", "f": "@leaned", "len": "end"},
                     {"kind": "wave", "f": 8, "side": "l", "len": 22},
                     {"kind": "reach", "f": "@leaned", "target": [-1.4, -0.2, 0.6], "len": 24}],
        },
        raw={"waterReflections": refl("kid1", "kid2", "kid3")},
    )

    # 03 I stood beside them and waved at the glass water (no cut)
    sb.add_shot(
        "03",
        set_name="pond-day",
        shot="three_quarter",
        subject="hero",
        azimuth=-24,
        azimuth_to=-8,
        elevation=16,
        elevation_to=11,
        fov=42,
        fov_to=38,
        headroom=0.22,
        min_d=3.4,
        figs=_bank4_look_water(),
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"},
                     {"kind": "wave", "f": "@waved", "side": "r", "len": 24}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 4, "n": 2, "every": 20, "hop": 0.10}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "r", "len": 20}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 10, "n": 2, "every": 20, "hop": 0.10}],
        },
        raw={"waterReflections": refl("kid1", "kid2", "kid3")},
    )

    # 04 Only empty water looked back at me (cut)
    sb.add_shot(
        "04",
        set_name="pond-day",
        shot="high_angle",
        subject={"at": [0.3, 0.2, 0.7], "facing": 0, "h": 1.6, "min_d": 4.0},
        cut=True,
        card="Hero alone at the bank; empty water where his reflection should be",
        figs={"hero": {"at": list(HERO_BANK), "facing": 0, "look": [0.7, -0.5, 1.4]}},
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"},
                     {"kind": "headDrop", "f": "@empty", "len": 30},
                     {"kind": "sigh", "f": "@empty", "len": 30}],
        },
    )

    # 05 lamplighter tapped the post and shook his head (cut)
    sb.add_shot(
        "05",
        set_name="pond-day",
        shot="medium",
        subject="lamp",
        azimuth=-118,
        azimuth_to=-100,
        elevation=10,
        elevation_to=7,
        fov=48,
        fov_to=42,
        min_d=3.8,
        headroom=0.22,
        cut=True,
        card="Old lamplighter on the dock taps the post and shakes his head; hero and kid2 watch from the bank",
        figs={
            "lamp": {"at": [2.5, 1.0, 2.35], "facing": -81.5, "look": [3.5, 2.2, 2.5]},
            "hero": {"at": list(HERO_BANK), "facing": 0, "look": "lamp"},
            "kid2": {"at": list(KID2_BANK), "facing": 0, "look": "lamp"},
        },
        acts={
            "lamp": [{"kind": "tap", "f": "@tapped", "target": [3.5, 2.0, 2.5], "len": 14},
                     {"kind": "headShake", "f": "@shook", "len": 30}],
            "hero": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"},
                     {"kind": "crouch", "f": 0, "len": "end"}],
        },
        raw={"waterReflections": refl("kid2")},
    )

    # 06 He said the pond only reflects kids who belong here (no cut)
    sb.add_shot(
        "06",
        set_name="pond-day",
        shot="wide",
        subject="two:lamp,hero",
        cut=True,
        figs={
            "lamp": {"at": [2.5, 1.0, 2.35], "facing": 98, "look": [0.0, 0.1, 1.5]},
            "hero": {"at": list(HERO_BANK), "facing": 0, "look": "lamp"},
            "kid2": {"at": list(KID2_BANK), "facing": 0, "look": "lamp"},
        },
        acts={
            "lamp": [{"kind": "talk", "f": 0, "len": "end"},
                     {"kind": "point", "f": 2, "target": [0.0, 0.1, 1.5], "len": 34}],
            "hero": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"},
                     {"kind": "headDrop", "f": "@belong", "len": 30}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
        },
        raw={"waterReflections": refl("kid2")},
    )

    # ================================================================ square-dusk 07-09
    # 07 So I tried to belong before the winter festival (cut)
    sb.add_shot(
        "07",
        set_name="square-dusk",
        shot="wide",
        subject={"at": [0.45, 0.15, 4.2], "facing": 0, "h": 1.9, "min_d": 9.4},
        azimuth=-10,
        azimuth_to=6,
        elevation=10,
        elevation_to=8,
        fov=50,
        fov_to=46,
        headroom=0.26,
        cut=True,
        card="Square at dusk: hero walks toward three kids",
        figs={
            "hero": {"walk": {"via": [[-1.2, 0.0, 4.8], [-0.5, 0.0, 4.6]], "frames": [0, 40]},
                     "facing": -90, "look": "kid1"},
            "kid1": {"at": [0.2, 0.0, 3.6], "facing": 90, "look": "hero"},
            "kid2": {"at": [1.1, 0.0, 3.7], "facing": 90, "look": "hero"},
            "kid3": {"at": [2.0, 0.0, 4.0], "facing": 90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "kid1": [{"kind": "talk", "f": 6, "len": 30}, {"kind": "nod", "f": "@belong", "len": 18}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"},
                     {"kind": "nod", "f": 12, "len": 16}],
        },
    )

    # 08 I waved at every kid in the town square (no cut)
    sb.add_shot(
        "08",
        set_name="square-dusk",
        shot="medium",
        subject={"at": [0.75, 0.15, 4.2], "facing": 0, "h": 1.8, "min_d": 8.4},
        azimuth=-8,
        azimuth_to=8,
        elevation=8,
        elevation_to=6,
        fov=44,
        fov_to=40,
        headroom=0.2,
        figs={
            "hero": {"at": [-0.5, 0.0, 4.6], "facing": -90, "look": "kid2"},
            "kid1": {"at": [0.2, 0.0, 3.6], "facing": 90, "look": "hero"},
            "kid2": {"at": [1.1, 0.0, 3.7], "facing": 90, "look": "hero"},
            "kid3": {"at": [2.0, 0.0, 4.0], "facing": 90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "wave", "f": "@waved", "side": "r", "len": 34},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"},
                     {"kind": "nod", "f": 8, "len": 14}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"},
                     {"kind": "headShake", "f": "@waved", "len": 20}],
        },
    )

    # 09 They turned their backs and walked away (cut)
    sb.add_shot(
        "09",
        set_name="square-dusk",
        shot="wide",
        subject={"at": [0.9, 0.15, 4.3], "facing": 0, "h": 2.0, "min_d": 8.0},
        azimuth=-8,
        azimuth_to=8,
        elevation=12,
        elevation_to=8,
        fov=52,
        fov_to=46,
        cut=True,
        card="Kids walk away east across the square; hero left alone",
        figs={
            "hero": {"at": [-0.5, 0.0, 4.6], "facing": -100, "look": [4.0, 1.2, 4.2]},
            "kid1": {"walk": {"via": [[0.2, 0.0, 3.6], [4.2, 0.0, 3.2]], "frames": [0, 40]},
                     "facing": -90},
            "kid2": {"walk": {"via": [[1.1, 0.0, 3.7], [5.2, 0.0, 4.0]], "frames": [0, 40]},
                     "facing": -90},
            "kid3": {"walk": {"via": [[2.0, 0.0, 4.0], [6.0, 0.0, 4.8]], "frames": [0, 40]},
                     "facing": -90},
        },
        raw={"tags": ["exit:kid1", "exit:kid2", "exit:kid3"]},
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"},
                     {"kind": "sigh", "f": "@away", "len": 30},
                     {"kind": "headDrop", "f": "@away", "len": 30}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"}],
        },
    )

    # ================================================================ pond-dusk 10-14
    # 10 That evening I carried a lantern to the pond alone (cut)
    sb.add_shot(
        "10",
        set_name="pond-dusk",
        shot="medium",
        subject="hero",
        cut=True,
        card="Dusk pond: hero carries a lantern along the bank",
        figs={
            "hero": {"walk": {"via": [[-5.5, 0.0, -0.45], [0.7, 0.0, -0.45]], "frames": [0, 44]},
                     "facing": -90, "look": [0.7, 0.2, 0.9]},
        },
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
    )

    # 11 I held the lantern low over the glass and waited (cut)
    sb.add_shot(
        "11",
        set_name="pond-dusk",
        shot="three_quarter",
        subject="hero",
        azimuth=-20,
        azimuth_to=-6,
        elevation=14,
        elevation_to=10,
        fov=44,
        fov_to=40,
        headroom=0.22,
        min_d=3.4,
        cut=True,
        card="Hero crouches at the bank holding the lantern low over the glass water",
        figs={
            "hero": {"at": list(HERO_BANK), "facing": 0, "look": [0.7, -0.6, 0.8]},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 0, "len": 999},
                     {"kind": "sigh", "f": 8, "len": 26},
                     {"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
    )

    # 12 Their reflections danced beside me, but my spot stayed empty (cut)
    sb.add_shot(
        "12",
        set_name="pond-dusk",
        shot="wide",
        subject={"at": [-0.8, 0.4, 0.9], "facing": 0, "h": 1.8, "min_d": 5.2},
        azimuth=-8,
        azimuth_to=8,
        fov=72,
        fov_to=68,
        cut=True,
        card="Kids' reflections dance on the dusk water beside crouching hero holding the lantern",
        figs={
            "kid3": {"at": list(KID3_BANK), "facing": 0, "look": [-1.4, -0.2, 1.0]},
            "kid2": {"at": list(KID2_BANK), "facing": 0, "look": [-2.6, -0.2, 1.0]},
            "hero": {"at": list(HERO_BANK), "facing": 0, "look": [0.7, -0.5, 1.0]},
            "kid1": {"at": list(KID1_BANK), "facing": 0, "look": [-3.8, -0.2, 1.0]},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 2, "n": 4, "every": 12, "hop": 0.18}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "r", "len": 22}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 8, "n": 4, "every": 12, "hop": 0.18}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
        raw={"waterReflections": refl("kid1", "kid2", "kid3")},
    )

    # 13 A girl in a red scarf stopped on the bank (no cut)
    sb.add_shot(
        "13",
        set_name="pond-dusk",
        shot="high_angle",
        subject={"at": [0.6, 0.6, 0.8], "facing": 0, "h": 1.8, "min_d": 5.0},
        figs={
            "hero": {"at": list(HERO_BANK), "facing": 0, "look": [1.6, 0.4, -0.4]},
            "kid1": {"at": list(KID1_BANK), "facing": 0, "look": [-3.8, -0.2, 1.0]},
            "kid2": {"at": list(KID2_BANK), "facing": 0, "look": [-2.6, -0.2, 1.0]},
            "kid3": {"at": list(KID3_BANK), "facing": 0, "look": [-1.4, -0.2, 1.0]},
            "girl": {"walk": {"via": [[5.5, 0.0, -0.45], [1.6, 0.0, -0.45]], "frames": [0, 44]},
                     "facing": 90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 0, "len": 999},
                     {"kind": "expr", "f": 0, "expr": "sad", "len": "end"}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 2, "n": 4, "every": 12, "hop": 0.16}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "wave", "f": 6, "side": "l", "len": 22}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"},
                     {"kind": "bounce", "f": 8, "n": 4, "every": 12, "hop": 0.16}],
            "girl": [{"kind": "expr", "f": 0, "expr": "neutral", "len": "end"}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
        raw={
            "tags": ["exit:kid1@0-end"],
            "waterReflections": refl("kid1", "kid2", "kid3", "girl"),
            "blockProps": [
                worn_scarf(5.5, -0.45, 1.42, path=[
                    {"f": 0, "at": [5.5, 1.42, -0.45], "facing": 0.0, "ease": "linear"},
                    {"f": 44, "at": [1.6, 1.42, -0.45], "facing": 0.0},
                ]),
            ],
        },
    )

    # 14 She asked why I stood there all by myself (no cut)
    sb.add_shot(
        "14",
        set_name="pond-dusk",
        shot="two_shot",
        subject="two:hero,girl",
        azimuth=-14,
        azimuth_to=10,
        elevation=10,
        figs={
            "hero": {"at": list(HERO_BANK), "facing": 0, "look": "girl"},
            "girl": {"at": [1.6, 0.0, -0.45], "facing": 90, "look": "hero"},
            "kid1": {"at": list(KID1_BANK), "facing": 0, "look": [-3.8, -0.2, 1.0]},
            "kid2": {"at": list(KID2_BANK), "facing": 0, "look": [-2.6, -0.2, 1.0]},
            "kid3": {"at": list(KID3_BANK), "facing": 0, "look": [-1.4, -0.2, 1.0]},
        },
        acts={
            "girl": [{"kind": "talk", "f": 0, "len": "end"},
                     {"kind": "expr", "f": 0, "expr": "worried", "len": "end"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": "end"},
                     {"kind": "headDrop", "f": "@myself", "len": 30}],
            "kid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
            "kid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
            "kid3": [{"kind": "expr", "f": 0, "expr": "happy", "len": "end"}],
        },
        props=[{"id": "hero-lantern", "item": "lantern", "heldBy": "hero"}],
        raw={
            "waterReflections": refl("kid1", "kid2", "kid3", "girl"),
            "blockProps": [worn_scarf(1.6, -0.45, 1.42)],
        },
    )
