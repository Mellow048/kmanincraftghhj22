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
from prefabs import build_cast, visible_paper_bird, visible_rose_bush  # noqa: E402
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
    # Visible in front of the two-shot, not hidden behind the wall/ash-heap block
    ROSE = [-19.9, 0.0, 5.3]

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
        raw={"cam": cam2(83, [-15.5, 2.2, 10.5], [-19.5, 0.7, 3.4], 52,
                         [-15.3, 2.15, 10.6], [-19.4, 0.72, 3.35], 50),
             "waves": [pop([GARDEN[0], GARDEN[3]], max(0, f_flw - 8), f_flw)],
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
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,baker", "start": 0, "end": 24,
             "azimuth": -6, "azimuthTo": 2, "elevation": 5, "fov": 50, "blend": 0},
            {"shot": "two_shot", "move": "cut", "subject": "two:hero,elder", "start": 24, "end": "end",
             "azimuth": 24, "azimuthTo": 10, "elevation": 10, "fov": 50},
        ],
    )

    # ------------------------------------------------------------------ 03 bumped the baker
    f_bump3, f_sry3, f_pop3 = W("03", "baker"), W("03", "sorry"), W("03", "popped")
    f_rose3 = W("03", "rose")
    f_pop_vis3 = max(0, f_pop3 - 4)
    rose3_at = [STREET[0][0] + 0.5, 0.0, STREET[0][2] + 0.5]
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
        raw={"waves": [pop([STREET[0]], f_pop_vis3, f_pop3)],
             "blockProps": [visible_rose_bush(rose3_at, facing=0, path=[
                 {"f": 0, "at": rose3_at, "hidden": True},
                 {"f": f_pop_vis3, "at": rose3_at, "hidden": False},
             ])],
             "bursts": [dust(f_pop3, [-8.6, 0.5, 2.0], ("#ff5a3a", "#ffd1c4", "#5a8f3a"), 14, 2.4)]},
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,baker", "start": 0, "end": f_pop_vis3,
             "azimuth": -10, "azimuthTo": -4, "elevation": 6},
            {"shot": "wide", "move": "cut",
             "subject": {"targets": ["hero", "baker", [STREET[0][0] + 0.5, 0.5, STREET[0][2] + 0.5]], "pad": 1.3, "facing": 0},
             "start": f_pop_vis3, "end": "end", "azimuth": 8, "azimuthTo": 2,
             "elevation": 14, "elevationTo": 12, "fov": 56, "fovTo": 52, "headroom": 0.24},
        ],
    )

    # ------------------------------------------------------------------ 04 the elder's window
    f_win, f_sry4, f_ros = W("04", "window"), W("04", "sorry"), W("04", "roses")
    f_ros_cut4 = max(0, f_ros - 8)
    hero4 = [10.6, 0.0, 4.4]
    rose4_pts = [[STREET[2][0] + 0.5, 0.0, STREET[2][2] + 0.5],
                 [STREET[3][0] + 0.5, 0.0, STREET[3][2] + 0.5]]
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
             "waves": [pop([STREET[2], STREET[3]], f_ros_cut4, f_ros)],
             "blockProps": [
                 visible_rose_bush(rose4_pts[0], facing=0, path=[
                     {"f": 0, "at": rose4_pts[0], "hidden": True},
                     {"f": f_ros_cut4, "at": rose4_pts[0], "hidden": False},
                 ]),
                 visible_rose_bush(rose4_pts[1], facing=0, path=[
                     {"f": 0, "at": rose4_pts[1], "hidden": True},
                     {"f": f_ros, "at": rose4_pts[1], "hidden": False},
                 ]),
             ],
             "bursts": [dust(f_ros, [13.0, 0.6, 2.0], ("#ff5a3a", "#ffd1c4", "#5a8f3a"), 16, 2.6)]},
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,elder", "start": 0, "end": f_ros_cut4,
             "azimuth": -12, "azimuthTo": -2, "elevation": 7},
            {"shot": "high_angle", "move": "cut",
             "subject": {"targets": ["hero", "elder",
                                     [STREET[2][0] + 0.5, 0.5, STREET[2][2] + 0.5],
                                     [STREET[3][0] + 0.5, 0.5, STREET[3][2] + 0.5]], "pad": 0.0, "facing": 0},
             "start": f_ros_cut4, "end": "end", "azimuth": 14, "azimuthTo": 6,
             "elevation": 10, "elevationTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.24},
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
    f_hid7 = W("07", "hid")
    ASH7 = [[-21, 0, 1], [-22, 0, 1], [-20, 0, 2], [-22, 1, 1], [-21, 1, 1]]
    sb.add_shot(
        "07", set_name="scene-night", cut=True, subject="hero", shot="three_quarter", azimuth=AZ(135, 25), elevation=10,
        figs={"hero": {"at": H7, "facing": 135, "look": [-21.0, 0.4, 1.5]}},
        acts={"hero": [{"kind": "kneel", "f": 0, "len": 9999},
                       {"kind": "shuffle", "f": 6, "len": 50},
                       {"kind": "headDrop", "f": 20, "len": 40}]},
        props=[{"id": "broom", "item": "stick", "heldBy": "hero"}],
        raw={"cam": cam2(64, [-26.8, 2.1, 5.2], [-21.6, 0.85, 3.5], 48,
                         [-26.5, 2.05, 4.9], [-21.6, 0.83, 3.5], 46),
             "waves": [ash(ASH7, f_hid7, f_hid7 + 8)],
             "bursts": [dust(f_hid7, [-21.0, 1.0, 1.6], n=8, speed=1.4),
                        dust(f_hid7 + 12, [-21.5, 0.4, 1.4], n=6, speed=1.2),
                        dust(30, [-21.2, 0.4, 1.6], n=6, speed=1.2),
                        dust(48, [-21.8, 0.4, 1.2], n=6, speed=1.2)]},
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
        props=[{"id": "rose", "block": "poppy", "at": ROSE, "facing": 0, "scale": 2.8}],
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
        raw={"cam": cam2(55, [-19.77, 1.52, 4.67], [-18.5, 1.5, 3.4], 48, [-19.70, 1.5, 4.76], [-18.5, 1.5, 3.4], 45)},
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
    f_gave16 = W("16", "gave")
    hero16, friend16 = [13.0, 0.0, 2.7], [13.5, 0.0, 1.4]
    giver_hand16, recv_hand16 = [13.25, 1.05, 2.3], [13.45, 1.05, 1.75]
    f_bird_path_end16 = max(0, f_gave16 + 18)
    sb.add_shot(
        "16", set_name="scene-night", cut=True, subject="two:hero,friend", shot="two_shot", elevation=6,
        figs={
            "hero": {"at": hero16, "facing": F2(hero16, friend16), "look": "friend"},
            "friend": {"at": friend16, "facing": F2(friend16, hero16), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "reach", "f": max(0, f_gave16 - 8), "len": 16, "target": giver_hand16},
                     {"kind": "headDrop", "f": f_gave16 + 16, "len": 28}],
            "friend": [{"kind": "reach", "f": max(0, f_gave16 - 2), "len": 14, "target": giver_hand16},
                       {"kind": "expr", "f": f_bird_path_end16, "expr": "happy"}],
        },
        raw={"cam": cam2(76, [17.8, 1.85, 3.9], [13.2, 1.02, 2.12], 52,
                         [17.6, 1.83, 4.1], [13.2, 1.0, 2.12], 49),
             "blockProps": [visible_paper_bird(giver_hand16, facing=180, path=[
                 {"f": 0, "at": giver_hand16, "facing": 180},
                 {"f": f_gave16, "at": giver_hand16, "facing": 180},
                 {"f": f_bird_path_end16, "at": recv_hand16, "facing": 0, "ease": "inOut"},
                 {"f": 76, "at": recv_hand16, "facing": 0},
             ])]},
    )

    # ------------------------------------------------------------------ 17 the silence
    sb.add_shot(
        "17", set_name="scene-night", subject="two:hero,friend", shot="two_shot", azimuth=6, elevation=6,
        figs={
            "hero": {"at": "prev", "facing": F2(hero16, friend16), "look": "friend"},
            "friend": {"at": "prev", "facing": F2(friend16, hero16), "look": "hero"},
        },
        acts={"hero": [{"kind": "headDrop", "f": 0, "len": 30},
                       {"kind": "sigh", "f": 28, "len": 24}],
              "friend": [{"kind": "headDrop", "f": 10, "len": 26}]},
        raw={"no_auto_talk": True,
             "blockProps": [visible_paper_bird(recv_hand16, facing=0, scale=1.0)]},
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
             "bursts": [dust(f_grew, [DAISY[0] + 0.5, 0.5, DAISY[2] + 0.5], ("#ffffff", "#e8e8ff", "#c8c8d8"), 12, 1.6)]},
    )

    # ------------------------------------------------------------------ 19 the morning
    f_picked19, f_smiled19 = W("19", "picked"), W("19", "smiled")
    hero19, friend19 = [11.0, 0.0, 4.2], [13.4, 0.0, 3.2]
    item19 = [12.89, 0.05, 3.41]
    sb.add_shot(
        "19", set_name="scene-day", cut=True, subject="two:hero,friend", shot="two_shot", elevation=5,
        figs={
            "hero": {"at": hero19, "facing": F2(hero19, friend19), "look": "friend"},
            "friend": {"at": friend19, "facing": F2(friend19, hero19), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "wave", "f": 6, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy_tears"}],
            "friend": [{"kind": "kneel", "f": 0, "len": 30},
                       {"kind": "present", "f": max(0, f_picked19 + 8), "len": 18, "target": [11.5, 1.25, 4.1]},
                       {"kind": "expr", "f": f_smiled19, "expr": "happy"}],
        },
        actions=[{"do": "pickup", "who": "friend", "item": "white_tulip",
                  "from": item19, "f": f_picked19, "prop_id": "tulip"}],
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
