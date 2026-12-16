#!/usr/bin/env python3
"""Shot choreography for `in-this-town-every-apology-grows-a-flower`.

20 shots, one per narration cue (shots.json ids 01..20):
  scene-day   01-05  the apology garden in bloom         19-20  the morning after
  scene-night 06-18  the ash, the friend, the silence, the door
Every raw FX frame is computed from the aligned words (core.L), so a re-record keeps the sync.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import build_cast, slide_item_across  # noqa: E402
from mcshort import core  # noqa: E402

SLUG = PROJ.name
S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))


def build_autokey(proj_dir: Path) -> None:
    core.init(SLUG)  # word frames for the raw FX keys
    W = lambda sid, word, nth=0: core.L(sid, word, nth)
    F2 = lambda a, b: core.face(a, b)  # facing that turns a figure at a toward b
    AZ = lambda facing, bearing=20: round(bearing - facing, 1)  # azimuth putting the camera on the open +Z street side

    cast = build_cast({
        "hero": "itt_hero",
        "friend": "itt_girl",
        "baker": "villager_butcher",
        "elder": "villager_librarian",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)

    GARDEN, STREET, DAISY = S["garden_cells"], S["street_cells"], S["daisy_cell"]
    HOME = S["hero_home"]
    ROSE = [-22.2, 0.0, 1.8]

    def pop(cells, f0, f1=None):
        """a wave that pops set blocks IN from air over f0..f1 (one cell after another)"""
        f1 = f0 if f1 is None else f1
        n = len(cells)
        cs = [[c[0], c[1], c[2], round(f0 + (f1 - f0) * i / max(1, n - 1))] for i, c in enumerate(cells)]
        return {"cells": cs, "from": "air", "to": "base"}

    def ash(cells, f0, f1=None):
        """a wave that BREAKS set blocks back to air over f0..f1 (the flower crumbles into motes)"""
        f1 = f0 if f1 is None else f1
        n = len(cells)
        cs = [[c[0], c[1], c[2], round(f0 + (f1 - f0) * i / max(1, n - 1))] for i, c in enumerate(cells)]
        return {"cells": cs, "from": "base", "to": "air", "motes": 8}

    def dust(f, at, colors=("#9a9a9a", "#6b6b6b", "#c4c4c4"), n=10, speed=1.8):
        return {"f": f, "at": at, "colors": list(colors), "n": n, "speed": speed}

    def cam2(n, p0, l0, fov0, p1, l1, fov1):
        """two exact camera keys (start / end) for a shot the auto-director cannot place safely"""
        return [{"f": 0, "pos": p0, "look": l0, "fov": fov0, "ease": "inOut"},
                {"f": n, "pos": p1, "look": l1, "fov": fov1, "ease": "inOut"}]

    # ------------------------------------------------------------------ 01 hook: the rule
    f_flw = W("01", "flower")
    sb.add_shot(
        "01", set_name="scene-day", subject="hero", shot="three_quarter", azimuth=14, elevation=6,
        figs={
            "hero": {"at": HOME, "facing": -70, "look": "cam"},
            "elder": {"at": [-13.5, 0.0, 4.9], "facing": -90, "look": "hero",
                      "walk": {"via": [[-13.5, 0.0, 4.9], [-8.5, 0.0, 5.8]], "speed": 0.055}},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "present", "f": max(0, f_flw - 10), "len": 18, "target": [-18.0, 0.6, 2.0]}],
            "elder": [{"kind": "lookUp", "f": 20, "len": 20}, {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        raw={"waves": [pop([GARDEN[0], GARDEN[3]], max(0, f_flw - 8), f_flw)],
             "bursts": [dust(f_flw, [-20.5, 0.5, 2.0], ("#ff5a3a", "#ffd1c4", "#5a8f3a"), 12, 2.2)]},
    )

    # ------------------------------------------------------------------ 02 the sorry montage begins
    sb.add_shot(
        "02", set_name="scene-day", subject="two:hero,baker", shot="two_shot", azimuth=-6, elevation=5,
        figs={
            "hero": {"walk": {"via": ["prev", [-13.0, 0.0, 4.6]], "speed": 0.08}, "facing": -90, "look": "baker"},
            "baker": {"at": [-8.5, 0.0, 4.2], "facing": 90, "look": "hero"},
            "elder": {"walk": {"via": ["prev", [-4.0, 0.0, 5.8]], "speed": 0.05}, "facing": -90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "wave", "f": 18, "len": 20}],
            "baker": [{"kind": "wave", "f": 6, "len": 24}, {"kind": "expr", "f": 4, "expr": "happy"}],
        },
    )

    # ------------------------------------------------------------------ 03 bumped the baker
    f_bump3, f_sry3, f_pop3 = W("03", "baker"), W("03", "sorry"), W("03", "popped")
    sb.add_shot(
        "03", set_name="scene-day", subject="two:hero,baker", shot="two_shot", azimuth=-10, elevation=6,
        figs={
            "hero": {"walk": {"via": ["prev", [-11.6, 0.0, 4.5]], "speed": 0.05}, "facing": -90, "look": "baker"},
            "baker": {"walk": {"via": ["prev", [-10.2, 0.0, 4.7]], "speed": 0.06}, "facing": 90, "look": "hero"},
            "elder": {"at": "prev", "facing": 90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "tumble", "f": f_bump3, "len": 14},
                     {"kind": "talk", "f": f_sry3, "len": 40},
                     {"kind": "headDrop", "f": f_pop3 + 4, "len": 20}],
            "baker": [{"kind": "expr", "f": f_bump3, "expr": "shock"},
                      {"kind": "headDrop", "f": f_bump3 + 4, "len": 20},
                      {"kind": "nod", "f": f_pop3, "n": 2}],
            "elder": [{"kind": "lookUp", "f": f_bump3, "len": 20}, {"kind": "expr", "f": f_bump3, "expr": "shock"}],
        },
        raw={"waves": [pop([STREET[0]], max(0, f_pop3 - 6), f_pop3)],
             "bursts": [dust(f_pop3, [-8.6, 0.5, 2.0], ("#ff5a3a", "#ffd1c4", "#5a8f3a"), 14, 2.4)],
             "tags": [f"exit:baker@{f_sry3}-end"]},
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,baker", "start": 0, "end": f_sry3, "azimuth": -10, "azimuthTo": -4, "elevation": 6},
            {"shot": "face_closeup", "move": "cut", "subject": "hero", "start": f_sry3, "end": "end", "azimuth": 8, "elevation": 8, "fov": 52},
        ],
    )

    # ------------------------------------------------------------------ 04 the elder's window
    f_win, f_sry4, f_ros = W("04", "window"), W("04", "sorry"), W("04", "roses")
    hero4 = [10.6, 0.0, 4.4]
    sb.add_shot(
        "04", set_name="scene-day", cut=True, subject="two:hero,elder", shot="two_shot", azimuth=-12, elevation=7,
        figs={
            "hero": {"at": hero4, "facing": F2(hero4, [14.0, 1.0, 0.0]), "look": [14.0, 1.0, 0.0]},
            "elder": {"at": [11.6, 0.0, 3.2], "facing": F2([11.6, 0.0, 3.2], hero4), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "throw", "f": max(0, f_win - 6), "target": [14.0, 1.0, 0.0]},
                     {"kind": "talk", "f": f_sry4, "len": 60},
                     {"kind": "headDrop", "f": f_ros + 2, "len": 24}],
            "elder": [{"kind": "armsUp", "f": f_win, "len": 16},
                      {"kind": "expr", "f": f_win, "expr": "shock"},
                      {"kind": "shrug", "f": f_sry4, "len": 24},
                      {"kind": "expr", "f": f_ros, "expr": "happy"}],
        },
        raw={"shatter": [{"f": f_win, "at": [14, 1, 0], "origin": [11.5, 1.2, 4.0], "power": 6.5, "up": 2.5}],
             "waves": [pop([STREET[2], STREET[3]], max(0, f_ros - 8), f_ros)],
             "bursts": [dust(f_ros, [13.0, 0.6, 2.0], ("#ff5a3a", "#ffd1c4", "#5a8f3a"), 16, 2.6)]},
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,elder", "start": 0, "end": f_ros, "azimuth": -12, "azimuthTo": -2, "elevation": 7},
            {"shot": "high_angle", "move": "cut", "subject": {"targets": ["hero", "elder"]}, "start": f_ros, "end": "end", "azimuth": 6, "elevation": 24, "fov": 50},
        ],
    )

    # ------------------------------------------------------------------ 05 everybody loved it
    sb.add_shot(
        "05", set_name="scene-day", cut=True, subject="group:hero,baker,elder", shot="wide", azimuth=4, elevation=9,
        figs={
            "hero": {"at": [-19.0, 0.0, 3.2], "facing": 0, "look": "cam"},
            "baker": {"at": [-22.0, 0.0, 3.9], "facing": F2([-22.0, 0.0, 3.9], [-19.0, 0.0, 3.2]), "look": "hero"},
            "elder": {"at": [-16.2, 0.0, 3.6], "facing": F2([-16.2, 0.0, 3.6], [-19.0, 0.0, 3.2]), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "hipsHands", "f": 0, "len": 60}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 2, "expr": "happy"}],
            "baker": [{"kind": "bounce", "f": 0, "len": 40}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "elder": [{"kind": "wave", "f": 4, "len": 30}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
    )

    # ------------------------------------------------------------------ 06 sunset: every flower to ash
    f_ash = W("06", "ash")
    sb.add_shot(
        "06", set_name="scene-day", cut=True, subject="hero", shot="three_quarter", azimuth=AZ(90, 20), elevation=8, fov=46,
        figs={"hero": {"at": [-15.0, 0.0, 3.0], "facing": 90, "look": [-19.0, 0.4, 2.0]}},
        acts={
            "hero": [{"kind": "expr", "f": max(0, f_ash - 20), "expr": "shock"},
                     {"kind": "headDrop", "f": f_ash + 4, "len": 40},
                     {"kind": "kneel", "f": f_ash + 10, "len": 50}],
        },
        raw={"cycle": [[0, 0.42], [64, 0.80]],
             "waves": [ash(GARDEN, max(0, f_ash - 14), f_ash + 8)],
             "bursts": [dust(f_ash - 4, [-20.0, 0.5, 2.0]), dust(f_ash + 2, [-19.0, 0.5, 1.6]), dust(f_ash + 6, [-18.0, 0.5, 2.0])]},
    )

    # ------------------------------------------------------------------ 07 sweeping the ash, night
    H7 = [-21.5, 0.0, 4.0]
    sb.add_shot(
        "07", set_name="scene-night", cut=True, subject="hero", shot="three_quarter", azimuth=AZ(135, 25), elevation=10,
        figs={"hero": {"at": H7, "facing": 135, "look": [-21.0, 0.4, 1.5]}},
        acts={"hero": [{"kind": "kneel", "f": 0, "len": 9999},
                       {"kind": "shuffle", "f": 6, "len": 50},
                       {"kind": "headDrop", "f": 20, "len": 40}]},
        props=[{"id": "broom", "item": "stick", "heldBy": "hero"}],
        raw={"cam": cam2(64, [-25.0, 1.9, 0.6], [-21.5, 1.0, 4.0], 44, [-24.7, 1.85, 0.9], [-21.5, 1.0, 4.0], 42),
             "bursts": [dust(12, [-21.5, 0.4, 1.4], n=6, speed=1.2), dust(30, [-21.2, 0.4, 1.6], n=6, speed=1.2), dust(48, [-21.8, 0.4, 1.2], n=6, speed=1.2)]},
    )

    # ------------------------------------------------------------------ 08 the friend finds it
    FD8 = [-18.5, 0.0, 3.4]
    M8 = [-20.0, 0.0, 3.7]
    sb.add_shot(
        "08", set_name="scene-night", subject="two:hero,friend", shot="two_shot", elevation=6,
        figs={
            "hero": {"at": "prev", "facing": F2(H7, FD8), "look": "friend"},
            "friend": {"walk": {"via": [[-17.2, 0.0, 3.8], FD8], "speed": 0.055}, "facing": 115, "look": [-21.0, 0.5, 1.4]},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": 14, "len": 18}, {"kind": "expr", "f": 14, "expr": "worried"}],
            "friend": [{"kind": "expr", "f": 24, "expr": "shock"}, {"kind": "headGrab", "f": 26, "len": 24}],
        },
        raw={"cam": cam2(50, [-18.4, 1.9, 11.5], [-20.0, 1.05, 3.7], 50, [-18.2, 1.95, 11.8], [-20.0, 1.0, 3.7], 48)},
    )

    # ------------------------------------------------------------------ 09 the big rose
    f_rose = W("09", "rose")
    sb.add_shot(
        "09", set_name="scene-night", subject="two:hero,friend", shot="two_shot", elevation=6,
        figs={
            "hero": {"at": "prev", "facing": F2(H7, FD8), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(FD8, H7), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": f_rose, "len": 26, "target": ROSE}],
            "friend": [{"kind": "armsCrossed", "f": 6, "len": 9999}],
        },
        props=[{"id": "rose", "block": "poppy", "at": ROSE, "facing": 0, "scale": 2.6}],
        raw={"cam": cam2(73, [-18.4, 1.9, 11.5], [-20.0, 1.0, 3.7], 50, [-18.2, 1.8, 11.9], [-20.0, 1.0, 3.7], 46),
             "props": {"rose": [{"f": 0, "at": ROSE, "hidden": True}, {"f": f_rose, "at": ROSE, "hidden": False}]},
             "bursts": [dust(f_rose, [ROSE[0], 1.2, ROSE[2]], ("#ff3d3d", "#ffb0a0", "#3f7a2f"), 14, 2.0)]},
    )

    # ------------------------------------------------------------------ 10 the long look
    sb.add_shot(
        "10", set_name="scene-night", subject="friend", shot="face_closeup", elevation=4,
        figs={
            "hero": {"at": "prev", "facing": F2(H7, FD8)},
            "friend": {"at": "prev", "facing": F2(FD8, ROSE), "look": ROSE},
        },
        acts={"friend": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 26, "len": 22},
                         {"kind": "expr", "f": 8, "expr": "sad"}]},
        raw={"cam": cam2(55, [-20.9, 1.52, 2.6], [-18.5, 1.5, 3.4], 40, [-20.7, 1.5, 2.7], [-18.5, 1.5, 3.4], 36)},
    )

    # ------------------------------------------------------------------ 11 the line
    sb.add_shot(
        "11", set_name="scene-night", subject="two:hero,friend", shot="two_shot", elevation=6,
        figs={
            "hero": {"at": "prev", "facing": F2(H7, FD8), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(FD8, H7), "look": "hero"},
        },
        acts={
            "friend": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsCrossed", "f": 0, "len": 9999}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}, {"kind": "headDrop", "f": 26, "len": 30}],
        },
        raw={"cam": cam2(66, [-18.5, 1.9, 11.6], [-20.0, 1.0, 3.7], 50, [-18.3, 1.85, 12.0], [-20.0, 1.0, 3.7], 47)},
    )

    # ------------------------------------------------------------------ 12 she walks away
    sb.add_shot(
        "12", set_name="scene-night", subject="two:hero,friend", shot="wide", elevation=8,
        figs={
            "hero": {"at": "prev", "facing": F2(H7, FD8), "look": "friend"},
            "friend": {"walk": {"via": ["prev", [-15.6, 0.0, 4.2], [-14.8, 0.0, 4.8]], "speed": 0.06}, "facing": -40},
        },
        acts={"hero": [{"kind": "headDrop", "f": 6, "len": 30}]},
        raw={"cam": cam2(38, [-17.6, 2.5, 15.5], [-20.0, 1.0, 3.7], 55, [-17.3, 2.55, 15.8], [-20.0, 1.0, 3.7], 52), "tags": ["exit:friend@28-end"]},
    )

    # ------------------------------------------------------------------ 13 sitting in the ash
    sb.add_shot(
        "13", set_name="scene-night", cut=True, subject="hero", shot="high_angle", azimuth=AZ(0, 8), elevation=26, fov=48,
        figs={"hero": {"at": [0.5, 0.0, 3.5], "facing": 0}},
        acts={"hero": [{"kind": "sit", "f": 0, "len": 9999},
                       {"kind": "headDrop", "f": 4, "len": 60},
                       {"kind": "wriggle", "f": 16, "len": 40},
                       {"kind": "expr", "f": 2, "expr": "sad"}]},
        props=[{"id": "poppy-hand", "item": "poppy", "heldBy": "hero"}],
        raw={"tags": ["_scene"],  # a declared scene boundary: the friend has left, she is alone now
             "bursts": [dust(24, [0.5, 0.6, 3.5], ("#ff5a3a", "#b03a2e", "#5a3a2e"), 6, 1.4),
                        dust(44, [0.5, 0.6, 3.5], ("#ff5a3a", "#b03a2e", "#5a3a2e"), 6, 1.4)]},
    )

    # ------------------------------------------------------------------ 14 all of them fake
    sb.add_shot(
        "14", set_name="scene-night", subject="hero", shot="three_quarter", azimuth=AZ(0, 20), elevation=12, fov=38,
        figs={"hero": {"at": "prev", "facing": 0}},
        acts={"hero": [{"kind": "sit", "f": 0, "len": 22, "eout": 12},
                       {"kind": "lookHands", "f": 12, "len": 40},
                       {"kind": "headDrop", "f": 28, "len": 26},
                       {"kind": "expr", "f": 4, "expr": "sad"}]},
        props=[{"id": "poppy-hand", "item": "poppy", "heldBy": "hero"}],
        raw={"bursts": [dust(20, [0.5, 1.1, 3.5], ("#ff5a3a", "#b03a2e", "#5a3a2e"), 5, 1.2)]},
    )

    # ------------------------------------------------------------------ 15 the resolve
    sb.add_shot(
        "15", set_name="scene-night", subject="hero", shot="three_quarter", azimuth=AZ(-42, 15), elevation=7,
        figs={"hero": {"walk": {"via": ["prev", [4.4, 0.0, 4.0]], "speed": 0.055}, "facing": -80, "look": [12.0, 1.0, 1.0]}},
        acts={"hero": [{"kind": "sigh", "f": 10, "len": 24},
                       {"kind": "expr", "f": 26, "expr": "neutral"},
                       {"kind": "nod", "f": 34, "n": 1}]},
    )

    # ------------------------------------------------------------------ 16 the paper bird
    f_bird = W("16", "bird")
    sb.add_shot(
        "16", set_name="scene-night", cut=True, subject="hero", shot="over_shoulder", azimuth=AZ(180, 25), elevation=9,
        figs={"hero": {"at": [13.0, 0.0, 2.3], "facing": 180, "look": [13.0, 0.6, 0.2]}},
        acts={"hero": [{"kind": "kneel", "f": 8, "len": 26},
                       {"kind": "reach", "f": max(0, f_bird - 8), "len": 12, "target": [13.0, 0.3, 1.3]},
                       {"kind": "headDrop", "f": f_bird + 6, "len": 30}]},
        props=[{"id": "paper-hero", "item": "paper", "heldBy": "hero"}],
        raw={"held": {"hero": [{"f": 0, "item": "paper-hero"}, {"f": f_bird, "item": None}]},
             "items": [slide_item_across("paper", [13.0, 1.0, 2.3], [13.0, 0.2, 1.2], f=f_bird, toss=3)]},
    )

    # ------------------------------------------------------------------ 17 the silence
    sb.add_shot(
        "17", set_name="scene-night", subject="hero", shot="three_quarter", azimuth=AZ(0, 20), elevation=8,
        figs={"hero": {"walk": {"via": ["prev", [13.0, 0.0, 4.6]], "speed": 0.04}, "facing": 0, "look": [13.0, 0.8, 0.2]}},
        acts={"hero": [{"kind": "headDrop", "f": 0, "len": 30},
                       {"kind": "sigh", "f": 28, "len": 24}]},
        raw={"no_auto_talk": True,
             "items": [{"item": "paper", "from": [13.0, 0.2, 1.2], "land": [13.0, 0.2, 1.2], "f": 0, "toss": 1}]},
    )

    # ------------------------------------------------------------------ 18 the tiny white flower
    f_grew = W("18", "grew")
    sb.add_shot(
        "18", set_name="scene-night", cut=True, subject="hero", shot="three_quarter", elevation=4, fov=42,
        figs={"hero": {"at": [12.6, 0.0, 2.6], "facing": F2([12.6, 0.0, 2.6], DAISY), "look": DAISY}},
        acts={"hero": [{"kind": "expr", "f": f_grew, "expr": "shock"},
                       {"kind": "kneel", "f": f_grew + 4, "len": 9999},
                       {"kind": "expr", "f": f_grew + 14, "expr": "happy_tears"}]},
        raw={"cam": cam2(60, [4.6, 1.8, 2.6], [12.6, 1.0, 2.6], 46, [4.2, 1.75, 2.8], [12.6, 1.0, 2.6], 42),
             "waves": [pop([DAISY], max(0, f_grew - 6), f_grew)],
             "bursts": [dust(f_grew, [DAISY[0] + 0.5, 0.5, DAISY[2] + 0.5], ("#ffffff", "#e8e8ff", "#c8c8d8"), 12, 1.6)],
             "items": [{"item": "paper", "from": [13.0, 0.2, 1.2], "land": [13.0, 0.2, 1.2], "f": 0, "toss": 1}]},
    )

    # ------------------------------------------------------------------ 19 the morning
    hero19, friend19 = [11.0, 0.0, 4.2], [13.4, 0.0, 3.2]
    sb.add_shot(
        "19", set_name="scene-day", cut=True, subject="two:hero,friend", shot="two_shot", elevation=5,
        figs={
            "hero": {"at": hero19, "facing": F2(hero19, friend19), "look": "friend"},
            "friend": {"at": friend19, "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "wave", "f": 6, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy_tears"}],
            "friend": [{"kind": "kneel", "f": 0, "len": 16},
                       {"kind": "present", "f": 22, "len": 30, "target": [11.5, 1.2, 4.0]},
                       {"kind": "expr", "f": 4, "expr": "happy"}],
        },
        props=[{"id": "tulip", "item": "white_tulip", "heldBy": "friend"}],
        raw={"cam": cam2(64, [18.2, 1.9, 9.4], [12.2, 1.1, 3.7], 50, [18.4, 1.95, 9.7], [12.2, 1.05, 3.7], 47)},
    )

    # ------------------------------------------------------------------ 20 the closing wide
    sb.add_shot(
        "20", set_name="scene-day", cut=True, subject="two:hero,friend", shot="wide", azimuth=AZ(0, 8), elevation=10,
        figs={
            "hero": {"at": [-19.4, 0.0, 3.4], "facing": 0, "look": "cam"},
            "friend": {"at": [-16.8, 0.0, 3.6], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999}],
            "friend": [{"kind": "nod", "f": 30, "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={"waves": [pop(GARDEN, 4, 44)],
             "bursts": [dust(24, [-19.0, 0.6, 2.0], ("#ff5a3a", "#ffd1c4", "#5a8f3a"), 14, 2.2)]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
