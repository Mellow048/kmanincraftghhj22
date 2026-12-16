#!/usr/bin/env python3
"""Shot choreography for `in-this-town-my-heart-flame-goes-out`.

28 shots, one per narration cue (shots.json ids 01..28):
  square-day    01-05  the gift at the frozen well       27-28  the morning after
  lane-dusk     06-09  Bo's dark lantern, the shrinking flame
  square-night  10-26  the winter festival, the dark, the relight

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
from prefabs import build_cast  # noqa: E402
from mcshort import core  # noqa: E402

SLUG = PROJ.name
S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))

GOLD = ["#ffd36a", "#ffb347", "#fff5c2"]
ORANGE = ["#ffb347", "#ffd98a", "#ffffff"]
ASH = ["#6e7380", "#4a4e58", "#2c2e33"]
WARM = "#ffd36a"
WARM_BRIGHT = "#ffd76a"
DEAD = "#3a3d45"


def build_autokey(proj_dir: Path) -> None:
    core.init(SLUG)  # word frames for the raw FX keys
    W = lambda sid, word, nth=0: core.L(sid, word, nth)
    F2 = lambda a, b: core.face(a, b)  # facing that turns a figure at a toward b

    def flame(actor, glow, scale=None, color=WARM, dead=None, light=False):
        sf = {"actor": actor, "color": color, "glow": [[int(f), float(v)] for f, v in glow]}
        if scale is not None:
            sf["scale"] = [[int(f), float(v)] for f, v in scale]
        if dead:
            sf["deadColor"] = dead
        if light:
            sf["light"] = True
        return sf

    def burst(f, at, colors=GOLD, n=12, speed=1.8):
        return {"f": int(f), "at": at, "colors": list(colors), "n": int(n), "speed": float(speed)}

    cast = build_cast({
        "hero": "itt_hero",
        "ana": ("itt_girl", {"h": 1.5, "scale": 0.84}),
        "bo": "villager_librarian",
        "kid-blue": "kid_blue",
        "kid-friend": "kid_friend",
        "kid-bully": "kid_bully",
        "mom": "itt_mom",
        "elder": "villager_farmer",
    })
    sb = ShotBuilder("in-this-town", cast=cast, default_set="square-day", slug=SLUG)
    # 28-beat fast-cut short: every narration cue lands on a new camera setup, so the continuous
    # one-take cut budget is declared up front (the editing rhythm is the film's language here).
    sb.cfg["maxCuts"] = 30

    # ============================================================ square-day 01-05
    # ------------------------------------------------------------------ 01 hook: the glowing heart flame
    f_gave = W("01", "gave")
    f_glow = W("01", "glowing")
    p_hero1 = [-0.2, 0.0, 4.9]
    p_ana1 = [0.7, 0.0, 4.4]
    p_kb1 = [-1.0, 0.0, 4.5]
    p_kf1 = [1.95, 0.0, 4.15]
    sb.add_shot(
        "01", set_name="square-day",
        subject={"targets": ["hero", "ana", "kid-blue", "kid-friend"], "pad": 0.4},
        shot="three_quarter", azimuth=14, azimuth_to=4, elevation=8, elevation_to=6, fov=48, fov_to=46,
        figs={
            "hero": {"at": p_hero1, "facing": 0, "look": "cam"},
            "ana": {"at": p_ana1, "facing": F2(p_ana1, p_hero1), "look": "hero"},
            "kid-blue": {"at": p_kb1, "facing": F2(p_kb1, p_hero1), "look": "hero"},
            "kid-friend": {"at": p_kf1, "facing": F2(p_kf1, p_hero1), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": f_gave},
                     {"kind": "present", "f": max(0, f_gave - 8), "len": 22, "target": [0.0, 1.15, 5.35]},
                     {"kind": "expr", "f": 0, "expr": "happy"},
                     {"kind": "expr", "f": f_gave + 2, "expr": "worried"}],
            "ana": [{"kind": "bounce", "f": 6, "len": 30}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-blue": [{"kind": "wave", "f": 10, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-friend": [{"kind": "bounce", "f": 14, "len": 28}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 1.0], [f_gave - 4, 1.0], [f_gave + 12, 0.62]],
                      [[0, 1.2], [f_gave - 4, 1.2], [f_gave + 12, 0.92]], color=WARM, light=True),
                flame("ana", [[0, 0.9]], [[0, 1.0]], color=WARM),
                flame("kid-blue", [[0, 0.9]], [[0, 1.0]], color=WARM),
                flame("kid-friend", [[0, 0.9]], [[0, 1.0]], color=WARM),
            ],
            "bursts": [burst(f_glow, [-0.2, 1.35, 5.15], GOLD, 10, 1.6)],
        },
        sub_shots=[
            {"shot": "three_quarter", "move": "orbit",
             "subject": {"targets": ["hero", "ana", "kid-blue", "kid-friend"], "pad": 0.4},
             "start": 0, "end": f_gave, "azimuth": 14, "azimuthTo": 4,
             "elevation": 8, "elevationTo": 6, "fov": 48, "fovTo": 46},
            {"shot": "closeup", "move": "cut", "subject": "hero", "start": f_gave, "end": "end",
             "azimuth": -12, "azimuthTo": -16, "elevation": 4, "elevationTo": 3, "fov": 40, "fovTo": 38},
        ],
    )

    # ------------------------------------------------------------------ 02 proud of the gold flame
    f_proud = W("02", "proud")
    f_gold = W("02", "gold")
    f_shone = W("02", "shone")
    sb.add_shot(
        "02", set_name="square-day", cut=True, subject="face:hero",
        shot="face_closeup", azimuth=10, azimuth_to=-6, elevation=5, elevation_to=4, fov=42, fov_to=38,
        figs={"hero": {"at": p_hero1, "facing": 0, "look": "cam"}},
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "patChest", "f": max(0, f_proud - 4), "len": 22},
                     {"kind": "nod", "f": f_proud, "n": 1},
                     {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "soulFlames": [flame("hero", [[0, 1.0]], [[0, 1.2]], color=WARM, light=True)],
            "bursts": [burst(f_shone, [-0.2, 1.25, 5.15], GOLD, 12, 1.6)],
            "glints": [{"actor": "hero", "f": f_gold, "mode": "joy"}],
        },
    )

    # ------------------------------------------------------------------ 03 Ana shivers by the frozen well
    p_hero3 = [0.4, 0.0, 4.8]
    p_ana3 = [2.2, 0.0, 3.4]
    sb.add_shot(
        "03", set_name="square-day", cut=True, subject="two:hero,ana",
        shot="two_shot", azimuth=-8, azimuth_to=-14, elevation=8, elevation_to=6, fov=46, fov_to=44,
        figs={
            "hero": {"at": p_hero3, "facing": F2(p_hero3, p_ana3), "look": "ana"},
            "ana": {"at": p_ana3, "facing": F2(p_ana3, p_hero3), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "doubleTake", "f": 22, "len": 18},
                     {"kind": "expr", "f": 28, "expr": "worried"}],
            "ana": [{"kind": "wriggle", "f": 0, "len": 38},
                    {"kind": "armsCrossed", "f": 0, "len": 9999},
                    {"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.95], [62, 1.08]], [[0, 1.08], [62, 1.18]], color=WARM, light=True),
                flame("ana", [[0, 0.42], [62, 0.55]], [[0, 0.6], [62, 0.72]], color=WARM),
            ],
        },
    )

    # ------------------------------------------------------------------ 04 one spark pulled out and given
    f_gave4 = W("04", "gave")
    p_hero4 = [1.0, 0.0, 4.6]
    p_ana4 = [2.7, 0.0, 4.2]
    sb.add_shot(
        "04", set_name="square-day", cut=True, subject="two:hero,ana",
        shot="two_shot", azimuth=12, azimuth_to=8, elevation=6, elevation_to=5, fov=46, fov_to=44,
        figs={
            "hero": {"at": p_hero4, "facing": F2(p_hero4, p_ana4), "look": "ana"},
            "ana": {"at": p_ana4, "facing": F2(p_ana4, p_hero4), "look": "hero"},
        },
        actions=[{"do": "handoff", "from": "hero", "to": "ana", "item": "glowstone_dust", "f": f_gave4}],
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": f_gave4},
                     {"kind": "reach", "f": 9, "len": 12, "target": [1.8, 1.2, 4.4]},
                     {"kind": "expr", "f": f_gave4, "expr": "happy"}],
            "ana": [{"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": f_gave4 + 8, "expr": "happy"}],
        },
        raw={
            "bursts": [burst(f_gave4, [1.9, 1.2, 4.5], ORANGE, 14, 1.8)],
            "soulFlames": [
                flame("hero", [[0, 1.05], [9, 1.05], [45, 0.92]], [[0, 1.15], [45, 1.0]], color=WARM, light=True),
                flame("ana", [[0, 0.5], [f_gave4, 0.5], [f_gave4 + 10, 0.72]],
                      [[0, 0.65], [f_gave4 + 10, 0.85]], color=WARM),
            ],
        },
    )

    # ------------------------------------------------------------------ 05 her hands glow warm
    f_glowed = W("05", "glowed")
    f_stopped = W("05", "stopped")
    sb.add_shot(
        "05", set_name="square-day", cut=True, subject="ana",
        shot="face_closeup", azimuth=18, azimuth_to=8, elevation=5, elevation_to=3, fov=42, fov_to=38,
        frame=["ana"],
        figs={
            "ana": {"at": p_ana4, "facing": 6, "look": "cam"},
            "hero": {"at": "prev", "facing": F2(p_hero4, p_ana4), "look": "ana"},
        },
        acts={
            "ana": [{"kind": "present", "f": f_glowed, "len": 28, "target": [2.55, 1.2, 4.5]},
                    {"kind": "wriggle", "f": 0, "len": 38},
                    {"kind": "sigh", "f": f_stopped + 4, "len": 22},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": f_stopped + 6, "expr": "happy_tears"}],
        },
        props=[{"id": "spark-ana", "item": "glowstone_dust", "heldBy": "ana"}],
        raw={
            "bursts": [burst(f_glowed, [2.55, 1.2, 4.45], ORANGE, 10, 1.5)],
            "glints": [{"actor": "ana", "f": f_glowed, "mode": "joy"}],
            "soulFlames": [flame("ana", [[0, 0.95], [69, 1.05]], [[0, 1.05]], color=WARM, light=True)],
            "tags": ["_scene"],
        },
    )

    # ============================================================ lane-dusk 06-09
    # ------------------------------------------------------------------ 06 Bo coughs by his dark lantern
    f_cough = W("06", "coughed")
    p_bo6 = [-12.9, 0.0, 4.7]
    sb.add_shot(
        "06", set_name="lane-dusk", cut=True, subject="two:hero,bo",
        shot="two_shot", azimuth=12, azimuth_to=8, elevation=8, elevation_to=6, fov=48, fov_to=46,
        figs={
            "hero": {"walk": {"via": [[-15.0, 0.0, 4.9], [-14.2, 0.0, 4.8]], "speed": 0.03},
                     "facing": F2([-15.0, 0.0, 4.9], p_bo6), "look": "bo"},
            "bo": {"at": p_bo6, "facing": F2(p_bo6, [-14.2, 0.0, 4.8]), "look": "hero"},
        },
        props=[{"id": "bo-lantern", "item": "lantern", "at": [-12.45, 0.0, 4.95], "facing": 0}],
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 10, "expr": "worried"},
                     {"kind": "doubleTake", "f": 37, "len": 18},
                     {"kind": "expr", "f": 54, "expr": "happy"}],
            "bo": [{"kind": "headDrop", "f": 0, "len": 24},
                   {"kind": "sneeze", "f": f_cough, "len": 20},
                   {"kind": "expr", "f": 6, "expr": "worried"}],
        },
        raw={
            "soulFlames": [flame("hero", [[0, 0.9], [75, 1.05]], [[0, 1.05], [75, 1.15]], color=WARM, light=True)],
        },
    )

    # ------------------------------------------------------------------ 07 a spark for Bo
    f_gave7 = W("07", "gave")
    f_xfer7 = f_gave7 + 6
    p_hero7 = [-14.2, 0.0, 4.8]
    sb.add_shot(
        "07", set_name="lane-dusk", cut=True, subject="two:hero,bo",
        shot="two_shot", azimuth=15, azimuth_to=10, elevation=6, elevation_to=5, fov=46, fov_to=44,
        figs={
            "hero": {"at": "prev", "facing": F2(p_hero7, p_bo6), "look": "bo"},
            "bo": {"at": "prev", "facing": F2(p_bo6, p_hero7), "look": "hero"},
        },
        actions=[{"do": "handoff", "from": "hero", "to": "bo", "item": "glowstone_dust", "f": f_xfer7}],
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "happy"},
                     {"kind": "expr", "f": 57, "expr": "worried"},
                     {"kind": "lookHands", "f": 60, "len": 11}],
            "bo": [{"kind": "expr", "f": 20, "expr": "happy_tears"},
                   {"kind": "nod", "f": 22, "n": 2},
                   {"kind": "wave", "f": 12, "len": 22}],
        },
        raw={
            "bursts": [burst(f_xfer7, [-13.55, 1.15, 4.75], GOLD, 12, 1.6)],
            "soulFlames": [
                flame("hero", [[0, 0.9], [55, 0.86], [70, 0.52]], [[0, 1.05], [55, 0.98], [70, 0.70]],
                      color=WARM, light=True),
            ],
        },
    )

    # ------------------------------------------------------------------ 08 smaller every night
    p_kb8 = [-15.0, 0.0, 4.7]
    p_hero8 = [-13.6, 0.0, 4.8]
    p_ana8 = [-12.2, 0.0, 4.6]
    p_kf8 = [-10.9, 0.0, 4.5]
    sb.add_shot(
        "08", set_name="lane-dusk", cut=True, subject="group:hero,ana,kid-blue,kid-friend",
        shot="wide", azimuth=10, azimuth_to=4, elevation=10, elevation_to=8, fov=52, fov_to=50,
        figs={
            "hero": {"at": p_hero8, "facing": 0, "look": [-13.6, 0.7, 5.5]},
            "ana": {"at": p_ana8, "facing": 25, "look": "hero"},
            "kid-blue": {"at": p_kb8, "facing": -25, "look": "hero"},
            "kid-friend": {"at": p_kf8, "facing": 30, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "lookHands", "f": 4, "len": 30},
                     {"kind": "headDrop", "f": 14, "len": 40},
                     {"kind": "expr", "f": 0, "expr": "sad"}],
            "ana": [{"kind": "bounce", "f": 6, "len": 28}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-blue": [{"kind": "bounce", "f": 10, "len": 28}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-friend": [{"kind": "wave", "f": 14, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.52], [69, 0.34]], [[0, 0.72], [69, 0.5]], color=WARM),
                flame("ana", [[0, 1.0]], [[0, 1.05]], color=WARM, light=True),
                flame("kid-blue", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-friend", [[0, 1.0]], [[0, 1.05]], color=WARM),
            ],
            "tags": ["_scene"],
        },
    )

    # ------------------------------------------------------------------ 09 they'll save a spark for me
    sb.add_shot(
        "09", set_name="lane-dusk", cut=True, subject="hero",
        shot="three_quarter", azimuth=-6, azimuth_to=-12, elevation=6, elevation_to=4, fov=44, fov_to=42,
        frame=["hero", "ana", "kid-blue", "kid-friend"],
        figs={
            "hero": {"at": p_hero8, "facing": -8, "look": [-13.3, 1.4, 6.0]},
            "ana": {"at": p_ana8, "facing": 25, "look": "hero"},
            "kid-blue": {"at": p_kb8, "facing": -25, "look": "hero"},
            "kid-friend": {"at": p_kf8, "facing": 30, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "handsBehindBack", "f": 0, "len": 50},
                     {"kind": "lookUp", "f": 8, "len": 30},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": 18, "expr": "happy"}],
            "ana": [{"kind": "bounce", "f": 0, "len": 40}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-blue": [{"kind": "wave", "f": 6, "len": 26}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-friend": [{"kind": "bounce", "f": 20, "len": 36}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.52], [60, 0.34]], [[0, 0.72], [60, 0.5]], color=WARM),
                flame("ana", [[0, 1.0]], [[0, 1.05]], color=WARM, light=True),
                flame("kid-blue", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-friend", [[0, 1.0]], [[0, 1.05]], color=WARM),
            ],
        },
    )

    # ============================================================ square-night 10-26
    # ------------------------------------------------------------------ 10 the winter festival lights the square
    f_lit = W("10", "lit")
    p_mom10 = [-1.7, 0.0, 4.4]
    p_kb10 = [-0.85, 0.0, 4.7]
    p_hero10 = [0.0, 0.0, 4.8]
    p_ana10 = [0.9, 0.0, 4.3]
    p_kbu10 = [1.75, 0.0, 4.8]
    p_kf10 = [2.6, 0.0, 4.4]
    sb.add_shot(
        "10", set_name="square-night", cut=True,
        subject="group:hero,ana,kid-blue,kid-friend,kid-bully,mom",
        shot="wide", azimuth=-8, azimuth_to=0, elevation=10, elevation_to=8, fov=52, fov_to=50,
        figs={
            "hero": {"at": p_hero10, "facing": -25, "look": [1.0, 1.4, 5.6]},
            "mom": {"at": p_mom10, "facing": -20, "look": "hero"},
            "kid-blue": {"at": p_kb10, "facing": -15, "look": "hero"},
            "ana": {"at": p_ana10, "facing": 15, "look": "hero"},
            "kid-friend": {"at": p_kf10, "facing": 20, "look": "hero"},
            "kid-bully": {"at": p_kbu10, "facing": 15, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": 6, "len": 26},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "sigh", "f": 40, "len": 24}],
            "ana": [{"kind": "bounce", "f": 0, "len": 40},
                    {"kind": "expr", "f": 0, "expr": "excited"},
                    {"kind": "wave", "f": 16, "len": 24}],
            "kid-blue": [{"kind": "bounce", "f": 6, "len": 36}, {"kind": "expr", "f": 4, "expr": "excited"}],
            "kid-friend": [{"kind": "bounce", "f": 10, "len": 34},
                           {"kind": "expr", "f": 4, "expr": "excited"},
                           {"kind": "wave", "f": 24, "len": 24}],
            "kid-bully": [{"kind": "bounce", "f": 4, "len": 36}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "mom": [{"kind": "wave", "f": 12, "len": 28}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.34]], [[0, 0.5]], color=WARM),
                flame("ana", [[0, 0.65], [f_lit, 1.0]], [[0, 0.85], [f_lit, 1.15]], color=WARM, light=True),
                flame("kid-blue", [[0, 0.65], [f_lit, 1.0]], [[0, 0.85], [f_lit, 1.15]], color=WARM),
                flame("kid-friend", [[0, 0.65], [f_lit, 1.0]], [[0, 0.85], [f_lit, 1.15]], color=WARM),
                flame("kid-bully", [[0, 0.65], [f_lit, 1.0]], [[0, 0.85], [f_lit, 1.15]], color=WARM),
            ],
            "bursts": [burst(20, [0.9, 2.2, 4.55], GOLD, 18, 2.0)],
        },
    )

    # ------------------------------------------------------------------ 11 I walked up to Ana
    p_hero11 = [2.0, 0.0, 4.5]
    p_ana11 = [3.4, 0.0, 4.4]
    sb.add_shot(
        "11", set_name="square-night", cut=True, subject="two:hero,ana",
        shot="two_shot", azimuth=12, azimuth_to=6, elevation=6, elevation_to=5, fov=46, fov_to=44,
        figs={
            "hero": {"walk": {"via": ["prev", p_hero11], "speed": 0.05},
                     "facing": F2(p_hero11, p_ana11), "look": "ana"},
            "ana": {"at": p_ana11, "facing": F2(p_ana11, p_hero11), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "wriggle", "f": 18, "len": 34},
                     {"kind": "expr", "f": 0, "expr": "worried"}],
            "ana": [{"kind": "expr", "f": 0, "expr": "happy"},
                    {"kind": "expr", "f": 30, "expr": "worried"},
                    {"kind": "bounce", "f": 0, "len": 26}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.28]], [[0, 0.42]], color=WARM),
                flame("ana", [[0, 1.0], [59, 1.05]], [[0, 1.05]], color=WARM, light=True),
            ],
            "tags": ["_scene"],
        },
    )

    # ------------------------------------------------------------------ 12 one tiny spark to keep me warm
    sb.add_shot(
        "12", set_name="square-night", cut=True, subject="two:hero,ana",
        shot="two_shot", azimuth=20, azimuth_to=14, elevation=6, elevation_to=5, fov=46, fov_to=44,
        figs={
            "hero": {"at": "prev", "facing": F2(p_hero11, p_ana11), "look": "ana"},
            "ana": {"at": "prev", "facing": F2(p_ana11, p_hero11), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "twitch", "f": 10, "len": 20},
                     {"kind": "present", "f": 26, "len": 24, "target": [3.0, 1.15, 4.45]}],
            "ana": [{"kind": "expr", "f": 0, "expr": "happy"},
                    {"kind": "expr", "f": 12, "expr": "worried"},
                    {"kind": "sigh", "f": 40, "len": 22},
                    {"kind": "armsCrossed", "f": 48, "len": 9999}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.28]], [[0, 0.42]], color=WARM),
                flame("ana", [[0, 1.0], [69, 1.05]], [[0, 1.05]], color=WARM, light=True),
            ],
        },
    )

    # ------------------------------------------------------------------ 13 she stepped back with the others
    f_stepped = W("13", "stepped")
    p_kb13 = [5.2, 0.0, 3.8]
    p_kf13 = [5.9, 0.0, 4.5]
    sb.add_shot(
        "13", set_name="square-night", cut=True,
        subject="group:hero,ana,kid-blue,kid-friend",
        shot="three_quarter", azimuth=-6, azimuth_to=-12, elevation=7, elevation_to=5, fov=48, fov_to=46,
        figs={
            "hero": {"at": "prev", "facing": F2(p_hero11, [4.4, 1.2, 4.15]), "look": [4.4, 1.2, 4.15]},
            "ana": {"walk": {"via": ["prev", [4.5, 0.0, 4.1]], "start": f_stepped, "speed": 0.04},
                    "facing": F2(p_ana11, p_hero11)},
            "kid-blue": {"at": p_kb13, "facing": F2(p_kb13, p_hero11), "look": "hero"},
            "kid-friend": {"at": p_kf13, "facing": 90, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "lookHands", "f": 4, "len": 20},
                     {"kind": "expr", "f": 6, "expr": "sad"},
                     {"kind": "headDrop", "f": 12, "len": 30}],
            "ana": [{"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "headShake", "f": 17, "len": 20}],
            "kid-blue": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                         {"kind": "expr", "f": 10, "expr": "worried"}],
            "kid-friend": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                           {"kind": "expr", "f": 10, "expr": "worried"}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.25], [f_stepped, 0.2], [75, 0.04]],
                      [[0, 0.42], [75, 0.2]], color=WARM, dead=DEAD),
                flame("ana", [[0, 1.0], [75, 1.05]], [[0, 1.05]], color=WARM, light=True),
                flame("kid-blue", [[0, 1.0], [75, 1.05]], [[0, 1.05]], color=WARM),
                flame("kid-friend", [[0, 1.0], [75, 1.05]], [[0, 1.05]], color=WARM),
            ],
        },
    )

    # ------------------------------------------------------------------ 14 "Sorry," she whispered
    p_hero14 = [2.0, 0.0, 4.5]
    p_ana14 = [4.3, 0.0, 4.2]
    sb.add_shot(
        "14", set_name="square-night", cut=True, subject="ana",
        shot="reaction_closeup", azimuth=-20, azimuth_to=-12, elevation=4, elevation_to=3, fov=42, fov_to=38,
        frame=["ana"],
        figs={
            "hero": {"at": p_hero14, "facing": F2(p_hero14, p_ana14), "look": "ana"},
            "ana": {"at": p_ana14, "facing": F2(p_ana14, p_hero14), "look": "hero"},
        },
        acts={
            "ana": [{"kind": "talk", "f": 0, "len": 80},
                    {"kind": "expr", "f": 4, "expr": "sad"},
                    {"kind": "headDrop", "f": 44, "len": 26},
                    {"kind": "armsCrossed", "f": 8, "len": 9999}],
            "hero": [{"kind": "expr", "f": 0, "expr": "sad"},
                     {"kind": "armsCrossed", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": 30, "len": 30}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.04]], [[0, 0.2]], color=WARM, dead=DEAD),
                flame("ana", [[0, 1.0], [79, 1.05]], [[0, 1.05]], color=WARM, light=True),
            ],
            "tags": ["_scene"],
        },
    )

    # ------------------------------------------------------------------ 15 the whole town turned away
    sb.add_shot(
        "15", set_name="square-night", cut=True,
        subject="group:hero,ana,kid-blue,kid-friend,kid-bully,mom",
        shot="wide", azimuth=0, azimuth_to=6, elevation=11, elevation_to=8, fov=54, fov_to=52,
        figs={
            "hero": {"at": p_hero14, "facing": 0, "look": [1.6, 1.3, 5.6]},
            "ana": {"walk": {"via": [[3.95, 0.0, 4.35], [4.75, 0.0, 4.4]], "start": 44, "speed": 0.04},
                    "facing": -85.0},
            "kid-blue": {"walk": {"via": [[4.75, 0.0, 4.05], [5.25, 0.0, 4.1]], "start": 4, "speed": 0.04},
                         "facing": -81.9},
            "kid-friend": {"walk": {"via": [[3.05, 0.0, 4.0], [3.55, 0.0, 4.05]], "start": 6, "speed": 0.04},
                           "facing": -104.0},
            "kid-bully": {"walk": {"via": [[5.5, 0.0, 4.65], [6.05, 0.0, 4.7]], "start": 10, "speed": 0.035},
                          "facing": -85.2},
            "mom": {"walk": {"via": [[6.25, 0.0, 4.35], [6.8, 0.0, 4.4]], "start": 50, "speed": 0.04},
                    "facing": -72.6},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": 6, "len": 40},
                     {"kind": "armsCrossed", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "sad"}],
            "ana": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headDrop", "f": 20, "len": 20}],
            "kid-blue": [{"kind": "expr", "f": 0, "expr": "worried"}],
            "kid-friend": [{"kind": "expr", "f": 0, "expr": "worried"}],
            "kid-bully": [{"kind": "expr", "f": 0, "expr": "worried"}],
            "mom": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headDrop", "f": 56, "len": 18}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.03]], [[0, 0.2]], color=WARM, dead=DEAD),
                flame("ana", [[0, 1.0]], [[0, 1.05]], color=WARM, light=True),
                flame("kid-blue", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-friend", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-bully", [[0, 1.0]], [[0, 1.05]], color=WARM),
            ],
        },
    )

    # ------------------------------------------------------------------ 16 the flame flickers and goes dark
    f_flick = W("16", "flickered")
    f_dark = W("16", "dark")
    p_hero16 = [6.4, 0.0, 4.8]
    sb.add_shot(
        "16", set_name="square-night", cut=True, subject="hero",
        shot="face_closeup", azimuth=14, azimuth_to=4, elevation=6, elevation_to=4, fov=42, fov_to=38,
        figs={"hero": {"at": p_hero16, "facing": 0, "look": "cam"}},
        acts={
            "hero": [{"kind": "lookHands", "f": 0, "len": 34},
                     {"kind": "wriggle", "f": f_flick, "len": 20},
                     {"kind": "expr", "f": f_flick, "expr": "shock"},
                     {"kind": "headDrop", "f": f_dark + 2, "len": 14},
                     {"kind": "expr", "f": f_dark + 4, "expr": "sad"}],
        },
        raw={
            "soulFlames": [
                flame("hero",
                      [[0, 0.3], [f_flick, 0.3], [f_flick + 4, 0.78], [f_flick + 8, 0.12],
                       [f_dark, 0.04], [f_dark + 15, 0.0]],
                      [[0, 0.44], [f_flick, 0.44], [f_flick + 4, 0.62], [f_flick + 8, 0.3],
                       [f_dark, 0.24], [f_dark + 15, 0.2]],
                      color=WARM, dead=DEAD, light=True),
            ],
            "bursts": [
                burst(f_flick + 4, [6.4, 1.25, 5.05], ORANGE, 10, 1.8),
                burst(f_dark, [6.4, 1.25, 5.05], ASH, 12, 1.8),
            ],
            "tags": ["_scene"],
        },
    )

    # ------------------------------------------------------------------ 17 alone on the cold well step
    p_wellstep = [1.5, 0.0, 2.2]
    sb.add_shot(
        "17", set_name="square-night", cut=True,
        subject={"targets": ["hero", [0.4, 0.9, -1.0]], "pad": 0.6},
        shot="high_angle", azimuth=8, azimuth_to=2, elevation=22, elevation_to=20, fov=48, fov_to=46,
        figs={"hero": {"at": p_wellstep, "facing": 0, "look": [1.5, 0.6, 3.2]}},
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "headDrop", "f": 4, "len": 40},
                     {"kind": "wriggle", "f": 16, "len": 36},
                     {"kind": "expr", "f": 2, "expr": "sad"}],
        },
        raw={
            "soulFlames": [flame("hero", [[0, 0.0]], [[0, 0.2]], color=WARM, dead=DEAD)],
        },
    )

    # ------------------------------------------------------------------ 18 nobody came; hands freezing
    sb.add_shot(
        "18", set_name="square-night", cut=True, subject="hero",
        shot="three_quarter", azimuth=20, azimuth_to=12, elevation=8, elevation_to=6, fov=44, fov_to=42,
        figs={"hero": {"at": "prev", "facing": 0, "look": [1.5, 0.5, 3.1]}},
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "lookHands", "f": 4, "len": 30},
                     {"kind": "wriggle", "f": 16, "len": 36},
                     {"kind": "headDrop", "f": 34, "len": 26},
                     {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={
            "soulFlames": [flame("hero", [[0, 0.0]], [[0, 0.2]], color=WARM, dead=DEAD)],
        },
    )

    # ------------------------------------------------------------------ 19 a tiny orange spark lands in my palm
    f_land = W("19", "landed")
    sb.add_shot(
        "19", set_name="square-night", cut=True, subject="hero",
        shot="three_quarter", azimuth=-12, azimuth_to=-18, elevation=6, elevation_to=4, fov=44, fov_to=42,
        figs={"hero": {"at": "prev", "facing": 0, "look": [1.6, 0.95, 2.65]}},
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "lookHands", "f": 24, "len": 30},
                     {"kind": "doubleTake", "f": f_land - 2, "len": 14},
                     {"kind": "expr", "f": f_land + 2, "expr": "shock"},
                     {"kind": "expr", "f": f_land + 18, "expr": "happy_tears"}],
        },
        raw={
            "items": [{"item": "glowstone_dust", "from": [2.6, 2.4, 3.2], "land": [1.2, 0.95, 2.45],
                       "f": f_land - 19, "toss": 16, "until": f_land + 1}],
            "held": {"hero": [{"f": 0, "item": None}, {"f": f_land - 4, "item": "glowstone_dust"}]},
            "bursts": [burst(f_land, [1.2, 1.0, 2.45], GOLD, 16, 1.8)],
            "glints": [{"actor": "hero", "f": f_land, "mode": "joy"}],
            "soulFlames": [flame("hero", [[0, 0.0]], [[0, 0.2]], color=WARM, dead=DEAD)],
            "tags": ["_scene"],
        },
    )

    # ------------------------------------------------------------------ 20 Ana standing in the dark
    f_ana20 = W("20", "ana")
    p_ana20 = [3.2, 0.0, 2.0]
    sb.add_shot(
        "20", set_name="square-night", cut=True, subject="two:hero,ana",
        shot="two_shot", azimuth=-8, azimuth_to=2, elevation=8, elevation_to=6, fov=48, fov_to=46,
        figs={
            "hero": {"at": "prev", "facing": F2(p_wellstep, p_ana20), "look": "ana"},
            "ana": {"at": p_ana20, "facing": F2(p_ana20, p_wellstep), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": 0, "len": 28},
                     {"kind": "doubleTake", "f": 4, "len": 14},
                     {"kind": "expr", "f": 4, "expr": "shock"},
                     {"kind": "expr", "f": f_ana20, "expr": "happy_tears"}],
            "ana": [{"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "present", "f": 8, "len": 28, "target": [2.45, 1.05, 2.85]}],
        },
        props=[{"id": "spark-ana", "item": "glowstone_dust", "heldBy": "ana"}],
        raw={
            "held": {"hero": [{"f": 0, "item": "glowstone_dust"}]},
            "soulFlames": [
                flame("hero", [[0, 0.0]], [[0, 0.2]], color=WARM, dead=DEAD),
                flame("ana", [[0, 0.85], [69, 0.95]], [[0, 0.95], [69, 1.05]], color=WARM, light=True),
            ],
        },
    )

    # ------------------------------------------------------------------ 21 "I kept every spark you gave me"
    f_kept = W("21", "kept")
    sb.add_shot(
        "21", set_name="square-night", cut=True, subject="ana",
        shot="reaction_closeup", azimuth=-20, azimuth_to=-12, elevation=5, elevation_to=3, fov=42, fov_to=38,
        frame=["ana"],
        figs={
            "hero": {"at": "prev", "facing": F2(p_wellstep, p_ana20), "look": "ana"},
            "ana": {"at": "prev", "facing": F2(p_ana20, p_wellstep), "look": "hero"},
        },
        acts={
            "ana": [{"kind": "talk", "f": 0, "len": 9999},
                    {"kind": "present", "f": f_kept, "len": 34, "target": [2.45, 1.15, 2.5]},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": f_kept + 1, "expr": "happy_tears"}],
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "expr", "f": 12, "expr": "happy_tears"}],
        },
        props=[{"id": "jar-ana", "item": "glass_bottle", "heldBy": "ana"}],
        raw={
            "held": {"hero": [{"f": 0, "item": "glowstone_dust"}]},
            "bursts": [burst(10, [2.75, 1.15, 2.35], GOLD, 10, 1.6)],
            "soulFlames": [
                flame("hero", [[0, 0.0]], [[0, 0.2]], color=WARM, dead=DEAD),
                flame("ana", [[0, 0.9], [61, 1.0]], [[0, 1.0], [61, 1.05]], color=WARM, light=True),
            ],
        },
    )

    # ------------------------------------------------------------------ 22 "I was scared, but I couldn't let yours die."
    f_let = W("22", "let")
    sb.add_shot(
        "22", set_name="square-night", cut=True, subject="two:ana,hero",
        shot="two_shot", azimuth=4, azimuth_to=10, elevation=7, elevation_to=5, fov=46, fov_to=44,
        figs={
            "ana": {"at": "prev", "facing": F2(p_ana20, p_wellstep), "look": "hero"},
            "hero": {"at": "prev", "facing": F2(p_wellstep, p_ana20), "look": "ana"},
        },
        acts={
            "ana": [{"kind": "talk", "f": 0, "len": 9999},
                    {"kind": "expr", "f": 0, "expr": "worried"},
                    {"kind": "expr", "f": f_let, "expr": "happy_tears"},
                    {"kind": "nod", "f": 24, "n": 2}],
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "lookHands", "f": 12, "len": 22},
                     {"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "expr", "f": 24, "expr": "happy_tears"}],
        },
        props=[{"id": "jar-ana", "item": "glass_bottle", "heldBy": "ana"}],
        raw={
            "held": {"hero": [{"f": 0, "item": "glowstone_dust"}]},
            "soulFlames": [
                flame("hero", [[0, 0.0]], [[0, 0.2]], color=WARM, dead=DEAD),
                flame("ana", [[0, 0.9], [76, 1.0]], [[0, 1.0], [76, 1.05]], color=WARM, light=True),
            ],
            "tags": ["_scene"],
        },
    )

    # ------------------------------------------------------------------ 23 Bo limps out of the shadows
    p_hero23 = [5.3, 0.0, 2.2]
    p_bo23a = [8.0, 0.0, 4.4]
    p_bo23b = [6.3, 0.0, 3.2]
    sb.add_shot(
        "23", set_name="square-night", cut=True, subject="two:hero,bo",
        shot="wide", azimuth=-10, azimuth_to=-2, elevation=10, elevation_to=8, fov=52, fov_to=50,
        figs={
            "hero": {"at": p_hero23, "facing": F2(p_hero23, p_bo23b), "look": "bo"},
            "bo": {"walk": {"via": [p_bo23a, p_bo23b], "speed": 0.035, "start": 0},
                   "facing": F2(p_bo23a, p_hero23), "look": "hero"},
        },
        props=[{"id": "bo-lantern", "item": "fx:lantern", "heldBy": "bo"}],
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 9999},
                     {"kind": "lookUp", "f": 6, "len": 26},
                     {"kind": "doubleTake", "f": 22, "len": 14},
                     {"kind": "expr", "f": 10, "expr": "shock"},
                     {"kind": "expr", "f": 48, "expr": "happy_tears"}],
            "bo": [{"kind": "headDrop", "f": 4, "len": 24}, {"kind": "expr", "f": 6, "expr": "worried"}],
        },
        raw={
            "soulFlames": [flame("hero", [[0, 0.0]], [[0, 0.2]], color=WARM, dead=DEAD)],
            "tags": ["_scene"],
        },
    )

    # ------------------------------------------------------------------ 24 "Now take mine."
    p_hero24 = [3.4, 0.0, 4.0]
    p_bo24 = [5.2, 0.0, 4.0]
    sb.add_shot(
        "24", set_name="square-night", cut=True, subject="two:hero,bo",
        shot="two_shot", azimuth=15, azimuth_to=10, elevation=6, elevation_to=5, fov=46, fov_to=44,
        figs={
            "hero": {"at": p_hero24, "facing": -60, "look": "bo"},
            "bo": {"at": p_bo24, "facing": 70, "look": "hero"},
        },
        acts={
            "bo": [{"kind": "talk", "f": 0, "len": 9999},
                   {"kind": "expr", "f": 10, "expr": "happy_tears"},
                   {"kind": "present", "f": 57, "len": 26, "target": [4.15, 1.15, 4.05]},
                   {"kind": "nod", "f": 6, "n": 1}],
            "hero": [{"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "expr", "f": 20, "expr": "happy_tears"},
                     {"kind": "present", "f": 63, "len": 20, "target": [4.05, 1.05, 4.15]}],
        },
        props=[{"id": "spark-bo", "item": "glowstone_dust", "heldBy": "bo"}],
        raw={
            "held": {"hero": [{"f": 0, "item": "glowstone_dust"}]},
            "bursts": [burst(63, [4.3, 1.15, 4.05], GOLD, 10, 1.6)],
            "soulFlames": [flame("hero", [[0, 0.0]], [[0, 0.2]], color=WARM, dead=DEAD)],
        },
    )

    # ------------------------------------------------------------------ 25 they press their sparks to my chest
    f_pressed = W("25", "pressed")
    p_ana25 = [2.72, 0.0, 4.14]
    p_bo25 = [4.06, 0.0, 4.08]
    p_kb25 = [1.95, 0.0, 4.9]
    p_kf25 = [4.95, 0.0, 4.62]
    sb.add_shot(
        "25", set_name="square-night", cut=True, subject="group:hero,ana,bo",
        shot="two_shot", azimuth=6, azimuth_to=0, elevation=6, elevation_to=5, fov=48, fov_to=46,
        figs={
            "hero": {"at": "prev", "facing": 0, "look": [3.4, 1.2, 4.9]},
            "ana": {"at": p_ana25, "facing": F2(p_ana25, p_hero24), "look": "hero"},
            "bo": {"at": p_bo25, "facing": F2(p_bo25, p_hero24), "look": "hero"},
            "kid-blue": {"at": p_kb25, "facing": F2(p_kb25, p_hero24), "look": "hero"},
            "kid-friend": {"at": p_kf25, "facing": F2(p_kf25, p_hero24), "look": "hero"},
        },
        acts={
            "ana": [{"kind": "press", "f": f_pressed, "len": 24, "target": [3.3, 1.12, 4.1]},
                    {"kind": "expr", "f": 6, "expr": "happy_tears"}],
            "bo": [{"kind": "press", "f": 57, "len": 24, "target": [3.44, 1.12, 4.06]},
                   {"kind": "expr", "f": 8, "expr": "happy_tears"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "expr", "f": 16, "expr": "happy_tears"},
                     {"kind": "lookUp", "f": 12, "len": 24},
                     {"kind": "wriggle", "f": 8, "len": 24}],
            "kid-blue": [{"kind": "bounce", "f": 12, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-friend": [{"kind": "bounce", "f": 16, "len": 24}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        props=[
            {"id": "spark-ana", "item": "glowstone_dust", "heldBy": "ana"},
            {"id": "spark-bo", "item": "glowstone_dust", "heldBy": "bo"},
        ],
        raw={
            "held": {"hero": [{"f": 0, "item": "glowstone_dust"}]},
            "bursts": [burst(11, [3.4, 1.15, 4.2], GOLD, 12, 1.8),
                       burst(60, [3.4, 1.15, 4.2], GOLD, 12, 1.8)],
            "soulFlames": [
                flame("hero", [[0, 0.0], [8, 0.05], [40, 0.2], [81, 0.38]],
                      [[0, 0.2], [8, 0.24], [40, 0.38], [81, 0.52]], color=WARM, dead=DEAD, light=True),
                flame("ana", [[0, 1.0]], [[0, 1.05]], color=WARM, light=True),
                flame("kid-blue", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-friend", [[0, 1.0]], [[0, 1.05]], color=WARM),
            ],
        },
    )

    # ------------------------------------------------------------------ 26 my heart flame roars back
    f_roar = W("26", "roared")
    sb.add_shot(
        "26", set_name="square-night", cut=True,
        subject="group:hero,ana,bo,kid-blue,kid-friend",
        shot="wide", azimuth=10, azimuth_to=4, elevation=8, elevation_to=6, fov=52, fov_to=50,
        figs={
            "hero": {"at": "prev", "facing": 0, "look": [3.4, 1.4, 5.2]},
            "ana": {"at": "prev", "facing": F2(p_ana25, p_hero24), "look": "hero"},
            "bo": {"at": "prev", "facing": F2(p_bo25, p_hero24), "look": "hero"},
            "kid-blue": {"at": "prev", "facing": F2(p_kb25, p_hero24), "look": "hero"},
            "kid-friend": {"at": "prev", "facing": F2(p_kf25, p_hero24), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "expr", "f": 8, "expr": "happy"},
                     {"kind": "expr", "f": 26, "expr": "happy_tears"},
                     {"kind": "armsUp", "f": 20, "len": 44},
                     {"kind": "bounce", "f": 34, "len": 28}],
            "ana": [{"kind": "bounce", "f": 14, "len": 24},
                    {"kind": "wave", "f": 24, "len": 24},
                    {"kind": "expr", "f": 10, "expr": "happy_tears"},
                    {"kind": "armsUp", "f": 56, "len": 20}],
            "bo": [{"kind": "bounce", "f": 18, "len": 24},
                   {"kind": "wave", "f": 28, "len": 24},
                   {"kind": "expr", "f": 8, "expr": "happy_tears"}],
            "kid-blue": [{"kind": "bounce", "f": 12, "len": 24},
                         {"kind": "wave", "f": 30, "len": 24},
                         {"kind": "expr", "f": 4, "expr": "excited"}],
            "kid-friend": [{"kind": "bounce", "f": 16, "len": 24},
                           {"kind": "wave", "f": 34, "len": 24},
                           {"kind": "expr", "f": 4, "expr": "excited"}],
        },
        raw={
            "soulFlames": [
                flame("hero", [[0, 0.4], [f_roar, 0.4], [f_roar + 10, 1.0], [79, 1.0]],
                      [[0, 0.55], [f_roar, 0.55], [f_roar + 10, 1.55], [79, 1.55]],
                      color=WARM_BRIGHT, light=True),
                flame("ana", [[0, 1.0]], [[0, 1.05]], color=WARM, light=True),
                flame("kid-blue", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-friend", [[0, 1.0]], [[0, 1.05]], color=WARM),
            ],
            "bursts": [burst(f_roar + 4, [3.4, 1.3, 4.25], GOLD, 20, 2.4),
                       burst(f_roar + 20, [3.4, 1.3, 4.25], GOLD, 16, 2.2)],
            "tags": ["_scene"],
        },
    )

    # ============================================================ square-day 27-28
    # ------------------------------------------------------------------ 27 every kid holds out a jar of sparks
    p_hero27 = [1.2, 0.0, 4.75]
    p_ana27 = [1.9, 0.0, 4.45]
    p_kb27 = [0.0, 0.0, 4.5]
    p_kf27 = [2.55, 0.0, 4.55]
    p_kbu27 = [0.6, 0.0, 4.15]
    jar_props = [
        {"id": "jar-hero", "item": "glass_bottle", "heldBy": "hero"},
        {"id": "jar-ana", "item": "glass_bottle", "heldBy": "ana"},
        {"id": "jar-kid-blue", "item": "glass_bottle", "heldBy": "kid-blue"},
        {"id": "jar-kid-friend", "item": "glass_bottle", "heldBy": "kid-friend"},
        {"id": "jar-kid-bully", "item": "glass_bottle", "heldBy": "kid-bully"},
    ]
    sb.add_shot(
        "27", set_name="square-day", cut=True,
        subject={"targets": ["hero", "ana", "kid-blue", "kid-friend", "kid-bully"], "pad": 0.25},
        shot="three_quarter", azimuth=-6, azimuth_to=4, elevation=7, elevation_to=5, fov=46, fov_to=42,
        figs={
            "hero": {"at": p_hero27, "facing": 0, "look": [1.2, 1.3, 5.8]},
            "ana": {"at": p_ana27, "facing": F2(p_ana27, p_hero27), "look": "hero"},
            "kid-blue": {"at": p_kb27, "facing": F2(p_kb27, p_hero27), "look": "hero"},
            "kid-friend": {"at": p_kf27, "facing": F2(p_kf27, p_hero27), "look": "hero"},
            "kid-bully": {"at": p_kbu27, "facing": -45, "look": "hero"},
        },
        props=jar_props,
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "expr", "f": 0, "expr": "happy"},
                     {"kind": "expr", "f": 6, "expr": "happy_tears"},
                     {"kind": "present", "f": 28, "len": 32, "target": [1.2, 1.15, 5.25]},
                     {"kind": "nod", "f": 66, "n": 2}],
            "ana": [{"kind": "present", "f": 28, "len": 32, "target": [1.8, 1.15, 4.95]},
                    {"kind": "bounce", "f": 46, "len": 24},
                    {"kind": "expr", "f": 4, "expr": "happy"}],
            "kid-blue": [{"kind": "present", "f": 28, "len": 32, "target": [0.15, 1.1, 5.0]},
                         {"kind": "bounce", "f": 36, "len": 24},
                         {"kind": "expr", "f": 8, "expr": "excited"}],
            "kid-friend": [{"kind": "present", "f": 28, "len": 32, "target": [2.45, 1.1, 5.05]},
                           {"kind": "bounce", "f": 44, "len": 24},
                           {"kind": "expr", "f": 4, "expr": "happy"}],
            "kid-bully": [{"kind": "present", "f": 28, "len": 32, "target": [0.75, 1.1, 4.65]},
                          {"kind": "bounce", "f": 40, "len": 24},
                          {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        raw={
            "bursts": [burst(42, [1.2, 1.3, 5.2], GOLD, 16, 1.8)],
            "soulFlames": [
                flame("hero", [[0, 1.0], [86, 1.0]], [[0, 1.12]], color=WARM, light=True),
                flame("ana", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-blue", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-friend", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-bully", [[0, 1.0]], [[0, 1.05]], color=WARM),
            ],
        },
    )

    # ------------------------------------------------------------------ 28 nobody has to burn alone anymore
    sb.add_shot(
        "28", set_name="square-day", cut=True,
        subject={"targets": ["hero", "ana", "kid-blue", "kid-friend", "kid-bully"], "pad": 0.25},
        shot="medium", azimuth=8, azimuth_to=-2, elevation=7, elevation_to=5, fov=46, fov_to=42,
        figs={
            "hero": {"at": "prev", "facing": 0, "look": [1.2, 1.3, 5.8]},
            "ana": {"at": "prev", "facing": F2(p_ana27, p_hero27), "look": "hero"},
            "kid-blue": {"at": "prev", "facing": F2(p_kb27, p_hero27), "look": "hero"},
            "kid-friend": {"at": "prev", "facing": F2(p_kf27, p_hero27), "look": "hero"},
            "kid-bully": {"at": "prev", "facing": -45, "look": "hero"},
        },
        props=jar_props,
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "wave", "f": 4, "len": 30},
                     {"kind": "armsUp", "f": 24, "len": 30},
                     {"kind": "expr", "f": 2, "expr": "happy_tears"}],
            "ana": [{"kind": "wave", "f": 8, "len": 26},
                    {"kind": "nod", "f": 40, "n": 2},
                    {"kind": "expr", "f": 4, "expr": "happy"}],
            "kid-blue": [{"kind": "bounce", "f": 6, "len": 28},
                         {"kind": "wave", "f": 20, "len": 24},
                         {"kind": "expr", "f": 4, "expr": "excited"}],
            "kid-friend": [{"kind": "wave", "f": 10, "len": 26},
                           {"kind": "bounce", "f": 30, "len": 24},
                           {"kind": "expr", "f": 4, "expr": "happy"}],
            "kid-bully": [{"kind": "nod", "f": 18, "n": 2},
                          {"kind": "wave", "f": 34, "len": 20},
                          {"kind": "expr", "f": 8, "expr": "happy_tears"}],
        },
        raw={
            "bursts": [burst(40, [1.2, 1.5, 5.5], GOLD, 16, 1.6)],
            "soulFlames": [
                flame("hero", [[0, 1.0]], [[0, 1.12]], color=WARM, light=True),
                flame("ana", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-blue", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-friend", [[0, 1.0]], [[0, 1.05]], color=WARM),
                flame("kid-bully", [[0, 1.0]], [[0, 1.05]], color=WARM),
            ],
            "fadeBlack": [[0, 0.0], [68, 0.0], [83, 1.0]],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
