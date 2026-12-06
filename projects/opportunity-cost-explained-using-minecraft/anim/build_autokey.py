#!/usr/bin/env python3
"""Shot choreography builder for `opportunity-cost-explained-using-minecraft`.

Frame 0 = the fork with the "1 HOUR 'TIL NIGHT" sign, Felint (left) & Sterling (right).
One set (fork-day); camera variety via presets, azimuth/fov/elevation drifts, and wood-pillar wipes.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

FELINT = "hero"
STERLING = "colead"


def build_autokey(proj_dir: Path) -> None:
    sb = ShotBuilder("explainer")

    # ============================ CLIP 01 — HOOK (the fork) ============================
    # 01 HOOK: 3/4 close on Felint's shock, '?' badge, fork sign dead center
    sb.add_shot(
        "01",
        set_name="fork-day",
        subject=FELINT,
        shot="three_quarter",
        azimuth=26,
        azimuth_to=16,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 8, "look": "cam"},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -12, "look": FELINT},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "badge", "f": 10, "len": 42, "badge": "?"}],
            STERLING: [{"kind": "armsCrossed", "f": 12, "len": 34}],
        },
        raw={
            "signs": [{"at": [0.0, 0.0, 1.0], "facing": 0, "text": "1 HOUR\n'TIL NIGHT", "w": 2.1, "h": 0.95, "post": 2.2, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
        },
    )
    # 02 Wide map: both boys + both paths readable
    sb.add_shot(
        "02",
        set_name="fork-day",
        subject=f"two:{FELINT},{STERLING}",
        shot="wide",
        azimuth=-14,
        azimuth_to=-6,
        fov=54,
        fov_to=50,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 2, "look": "cam"},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -6, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "talk", "f": 4, "len": 34}],
            STERLING: [{"kind": "expr", "f": 8, "expr": "happy"}],
        },
    )
    # 03 Face close-up: he wants BOTH
    sb.add_shot(
        "03",
        set_name="fork-day",
        subject=FELINT,
        shot="face_closeup",
        azimuth=8,
        azimuth_to=4,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 6, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "lean", "f": 8, "len": 26}, {"kind": "expr", "f": 10, "expr": "worried"}],
        },
    )
    # 04 Low angle: Sterling's smug confidence
    sb.add_shot(
        "04",
        set_name="fork-day",
        subject=STERLING,
        shot="low_angle",
        azimuth=-22,
        azimuth_to=-14,
        figs={
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -25, "look": "cam"},
        },
        acts={
            STERLING: [{"kind": "armsCrossed", "f": 2, "len": 44}, {"kind": "expr", "f": 4, "expr": "happy"}],
        },
    )
    # 05 High angle map: both boys point at their dream paths
    sb.add_shot(
        "05",
        set_name="fork-day",
        subject=f"two:{FELINT},{STERLING}",
        shot="high_angle",
        elevation=34,
        elevation_to=28,
        azimuth=10,
        azimuth_to=6,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 150, "look": [-11.0, 1.2, -4.0]},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -119, "look": [10.5, 0.6, -2.0]},
        },
        acts={
            FELINT: [{"kind": "point", "f": 8, "target": [-11.0, 1.2, -4.0], "len": 24}],
            STERLING: [{"kind": "point", "f": 18, "target": [10.5, 0.6, -2.0], "len": 24}],
        },
    )
    # 06 Left path: Felint points into the diamond cave
    sb.add_shot(
        "06",
        set_name="fork-day",
        subject=FELINT,
        shot="lead_front",
        azimuth=58,
        azimuth_to=44,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.2], "facing": 125, "look": [-12.0, 1.4, -4.0]},
        },
        acts={
            FELINT: [{"kind": "point", "f": 10, "target": [-12.0, 1.4, -4.0], "len": 30}],
        },
    )
    # 07 Right path: over Sterling's shoulder onto the wheat field
    sb.add_shot(
        "07",
        set_name="fork-day",
        subject=STERLING,
        shot="over_shoulder",
        azimuth=-52,
        azimuth_to=-40,
        figs={
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -118, "look": [11.0, 0.6, -2.0]},
        },
        acts={
            STERLING: [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "point", "f": 10, "target": [11.0, 0.6, -2.0], "len": 26}],
        },
    )
    # 08 Face close-up: he can only pick one
    sb.add_shot(
        "08",
        set_name="fork-day",
        subject=FELINT,
        shot="face_closeup",
        azimuth=2,
        azimuth_to=-2,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 2, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 6, "expr": "worried"}, {"kind": "palms", "f": 8, "len": 30}],
        },
    )

    # ============================ CLIP 02 — TWO PATHS ============================
    # 09 Sterling picks the cave (walk off left)
    sb.add_shot(
        "09",
        set_name="fork-day",
        subject=STERLING,
        shot="three_quarter",
        azimuth=-18,
        azimuth_to=-46,
        figs={
            STERLING: {"walk": {"via": [[1.7, 0.0, 2.9], [-1.5, 0.0, 1.2], [-6.0, 0.0, 0.2], [-10.3, 0.0, 0.3]], "start": 0, "speed": 0.18}, "facing": -125, "look": "cam"},
            FELINT: {"at": [-1.2, 0.0, 3.5], "facing": -30, "look": STERLING},
        },
        acts={
            STERLING: [{"kind": "expr", "f": 30, "expr": "happy"}],
            FELINT: [{"kind": "doubleTake", "f": 20}],
        },
    )
    # 10 Mining three diamonds (cave zone, low angle hero shot)
    sb.add_shot(
        "10",
        set_name="fork-day",
        subject=STERLING,
        shot="low_angle",
        elevation=6,
        azimuth=12,
        azimuth_to=20,
        figs={
            STERLING: {"at": [-10.7, 0.0, -1.2], "facing": 170, "look": [-11.0, 1.4, -5.0]},
        },
        acts={
            STERLING: [{"kind": "mine", "f": 6, "len": 66}, {"kind": "expr", "f": 20, "expr": "excited"}],
        },
        raw={
            "items": [
                {"item": "diamond", "from": [-10.0, 2.3, -3.4], "land": [-10.5, 0.35, -1.9], "f": 18, "dur": 14},
                {"item": "diamond", "from": [-11.2, 2.6, -3.4], "land": [-11.3, 0.35, -1.3], "f": 42, "dur": 14},
                {"item": "diamond", "from": [-10.6, 2.0, -3.4], "land": [-9.8, 0.35, -2.2], "f": 64, "dur": 14},
            ],
            "blockfx": [{"from": [-13, 1, -4], "to": [-8, 3, -4], "taps": [12, 34, 56], "glassy": 12, "stagger": 0}],
        },
    )
    # 11 Zero bread (face close-up, disappointed)
    sb.add_shot(
        "11",
        set_name="fork-day",
        subject=STERLING,
        shot="face_closeup",
        azimuth=-8,
        azimuth_to=-2,
        figs={
            STERLING: {"at": [-10.7, 0.0, -0.8], "facing": 165, "look": "cam"},
        },
        acts={
            STERLING: [{"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "headDrop", "f": 10, "len": 40}],
        },
    )
    # 12 Stomach growling all the way home (walk back to fork)
    sb.add_shot(
        "12",
        set_name="fork-day",
        subject=STERLING,
        shot="lead_front",
        azimuth=-10,
        azimuth_to=14,
        figs={
            STERLING: {"walk": {"via": [[-10.7, 0.0, -0.8], [-6.0, 0.0, 0.6], [-1.5, 0.0, 2.2], [0.6, 0.0, 3.1]], "start": 0, "speed": 0.17}, "facing": 30, "look": "cam"},
        },
        acts={
            STERLING: [{"kind": "expr", "f": 6, "expr": "worried"}, {"kind": "shuffle", "f": 26, "len": 30}],
        },
    )
    # 13 Felint picks the farm (walk right)
    sb.add_shot(
        "13",
        set_name="fork-day",
        subject=FELINT,
        shot="three_quarter",
        azimuth=30,
        azimuth_to=54,
        figs={
            FELINT: {"walk": {"via": [[-1.6, 0.0, 3.4], [3.0, 0.0, 2.0], [7.0, 0.0, 0.8], [10.3, 0.0, -0.6]], "start": 0, "speed": 0.18}, "facing": 60, "look": "cam"},
            STERLING: {"at": [0.6, 0.0, 3.1], "facing": -140, "look": FELINT},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 26, "expr": "excited"}],
            STERLING: [{"kind": "expr", "f": 40, "expr": "happy"}],
        },
    )
    # 14 Forty loaves (overhead harvest view)
    sb.add_shot(
        "14",
        set_name="fork-day",
        subject=FELINT,
        shot="high_angle",
        elevation=36,
        elevation_to=30,
        azimuth=18,
        figs={
            FELINT: {"at": [10.5, 0.0, -0.8], "facing": -25, "look": [10.5, 0.2, -3.5]},
        },
        acts={
            FELINT: [{"kind": "mine", "f": 8, "len": 62}, {"kind": "expr", "f": 10, "expr": "excited"}],
        },
        raw={
            "items": [
                {"item": "bread", "from": [10.0, 1.6, -2.0], "land": [10.6, 0.3, -1.6], "f": 22, "dur": 14},
                {"item": "bread", "from": [11.0, 1.9, -3.0], "land": [10.0, 0.3, -2.6], "f": 46, "dur": 14},
                {"item": "wheat", "from": [10.6, 1.7, -2.6], "land": [11.3, 0.3, -2.2], "f": 62, "dur": 14},
            ],
        },
    )
    # 15 Zero diamonds (face close-up, gut punch)
    sb.add_shot(
        "15",
        set_name="fork-day",
        subject=FELINT,
        shot="face_closeup",
        azimuth=6,
        azimuth_to=2,
        figs={
            FELINT: {"at": [10.3, 0.0, -0.4], "facing": 15, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "lookHands", "f": 12, "len": 36}],
        },
    )
    # 16 Sterling's shiny pocket (OTS over Felint as he treks back; sparkle burst on Sterling)
    sb.add_shot(
        "16",
        set_name="fork-day",
        subject=FELINT,
        shot="over_shoulder",
        azimuth=-32,
        azimuth_to=-22,
        figs={
            FELINT: {"walk": {"via": [[10.3, 0.0, -0.4], [6.0, 0.0, 1.2], [1.6, 0.0, 3.0]], "start": 0, "speed": 0.2}, "facing": 95, "look": STERLING},
            STERLING: {"at": [0.3, 0.0, 3.3], "facing": -25, "look": FELINT},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 22, "expr": "worried"}],
            STERLING: [{"kind": "expr", "f": 8, "expr": "happy"}],
        },
        raw={
            "bursts": [{"f": 26, "at": [0.35, 1.05, 3.2], "colors": ["#8be9ff", "#ffffff", "#a8fbff"], "n": 14}],
        },
    )
    # 17 Sterling offers Sam emeralds to farm for him (Sam steps in)
    sb.add_shot(
        "17",
        set_name="fork-day",
        subject=f"two:{STERLING},sam",
        shot="two_shot",
        azimuth=-28,
        azimuth_to=-20,
        fov=52,
        figs={
            STERLING: {"at": [-0.4, 0.0, 3.4], "facing": -126, "look": "sam"},
            "sam": {"at": [1.6, 0.0, 1.9], "facing": 145, "look": STERLING},
        },
        acts={
            STERLING: [{"kind": "reach", "f": 10, "target": [1.5, 1.0, 1.9], "len": 34}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "sam": [{"kind": "expr", "f": 24, "expr": "worried"}, {"kind": "shrug", "f": 28, "len": 22}],
        },
        raw={
            "items": [{"item": "emerald", "from": [-0.2, 1.6, 3.2], "land": [1.2, 0.95, 2.2], "f": 16, "dur": 14}],
            "bursts": [{"f": 26, "at": [1.3, 1.0, 2.3], "colors": ["#2ee66b", "#ffffff"], "n": 10}],
        },
    )
    # 18 But the farm gate shut at sunset (Sam walks back, both doors swing shut)
    sb.add_shot(
        "18",
        set_name="fork-day",
        subject="sam",
        shot="high_angle",
        elevation=30,
        azimuth=12,
        figs={
            "sam": {"walk": {"via": [[1.6, 0.0, 1.9], [4.5, 0.0, 2.2], [6.8, 0.0, 3.3]], "start": 0, "speed": 0.17}, "facing": 75, "look": [7.5, 0.8, 2.0]},
        },
        acts={
            "sam": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        raw={
            "doors": [
                {"at": [7, 0, 2], "hinge": "-x", "opens": "+z", "open": [[0, 1], [34, 0]]},
                {"at": [8, 0, 2], "hinge": "+x", "opens": "+z", "open": [[0, 1], [34, 0]]},
            ],
        },
    )
    # 19 Sam just shrugs in the dark
    sb.add_shot(
        "19",
        set_name="fork-day",
        subject="sam",
        shot="face_closeup",
        azimuth=-4,
        azimuth_to=-10,
        figs={
            "sam": {"at": [7.5, 0.0, 3.7], "facing": 5, "look": "cam"},
        },
        acts={
            "sam": [{"kind": "expr", "f": 6, "expr": "worried"}, {"kind": "shrug", "f": 8, "len": 30}],
        },
    )

    # ============================ CLIP 03 — SAME HOUR ============================
    # 20 Same hour, same start (wide idle both)
    sb.add_shot(
        "20",
        set_name="fork-day",
        subject=f"two:{FELINT},{STERLING}",
        shot="wide",
        azimuth=6,
        azimuth_to=-6,
        fov=50,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 2, "look": "cam"},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -6, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 8, "expr": "neutral"}],
            STERLING: [{"kind": "armsCrossed", "f": 8, "len": 40}],
        },
    )
    # 21 Both boys got something (shared proud glance)
    sb.add_shot(
        "21",
        set_name="fork-day",
        subject=FELINT,
        shot="reaction_closeup",
        azimuth=30,
        azimuth_to=24,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 10, "look": STERLING},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -20, "look": FELINT},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 8, "expr": "happy"}],
            STERLING: [{"kind": "expr", "f": 14, "expr": "excited"}],
        },
    )
    # 22 And both boys lost something (two-shot high, quiet dawning)
    sb.add_shot(
        "22",
        set_name="fork-day",
        subject=f"two:{FELINT},{STERLING}",
        shot="high_angle",
        elevation=26,
        azimuth=-8,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 10, "look": "cam"},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -10, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "headDrop", "f": 12, "len": 40}, {"kind": "expr", "f": 12, "expr": "sad"}],
            STERLING: [{"kind": "headDrop", "f": 18, "len": 40}],
        },
    )
    # 23 The diamonds Felint didn't mine (dutch roll, regret)
    sb.add_shot(
        "23",
        set_name="fork-day",
        subject=FELINT,
        shot="dutch",
        azimuth=-14,
        roll=-10,
        figs={
            FELINT: {"at": [-1.3, 0.0, 3.4], "facing": 8, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "headGrab", "f": 16, "len": 34}],
        },
    )
    # 24 That was his cost (quiet face drop)
    sb.add_shot(
        "24",
        set_name="fork-day",
        subject=FELINT,
        shot="face_closeup",
        azimuth=10,
        azimuth_to=4,
        figs={
            FELINT: {"at": [-1.3, 0.0, 3.4], "facing": 6, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "headDrop", "f": 10, "len": 40}],
        },
    )
    # 25 The bread Sterling didn't grow (mirror dutch)
    sb.add_shot(
        "25",
        set_name="fork-day",
        subject=STERLING,
        shot="dutch",
        azimuth=8,
        roll=10,
        figs={
            STERLING: {"at": [1.6, 0.0, 2.9], "facing": -8, "look": "cam"},
        },
        acts={
            STERLING: [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "headDrop", "f": 12, "len": 40}],
        },
    )
    # 26 That was his cost (Sterling's quiet mirror)
    sb.add_shot(
        "26",
        set_name="fork-day",
        subject=STERLING,
        shot="reaction_closeup",
        azimuth=-6,
        azimuth_to=-12,
        figs={
            STERLING: {"at": [1.6, 0.0, 2.9], "facing": -6, "look": "cam"},
        },
        acts={
            STERLING: [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "sigh", "f": 12, "len": 34}],
        },
    )
    # 27 Felint thought farming only cost him time (he feels clever)
    sb.add_shot(
        "27",
        set_name="fork-day",
        subject=FELINT,
        shot="three_quarter",
        azimuth=40,
        azimuth_to=30,
        figs={
            FELINT: {"at": [-1.2, 0.0, 3.3], "facing": 15, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "idea", "f": 10, "len": 30}, {"kind": "expr", "f": 6, "expr": "excited"}],
        },
    )
    # 28 He was wrong (low angle narrator punch, head shake)
    sb.add_shot(
        "28",
        set_name="fork-day",
        subject=FELINT,
        shot="low_angle",
        azimuth=14,
        azimuth_to=10,
        figs={
            FELINT: {"at": [-1.2, 0.0, 3.3], "facing": 5, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "headShake", "f": 10, "len": 30}, {"kind": "expr", "f": 12, "expr": "worried"}],
        },
    )

    # ============================ CLIP 04 — DEFINITION & LOOP ============================
    # 29 The cost of a choice (dolly zoom vertigo — the definition lands)
    sb.add_shot(
        "29",
        set_name="fork-day",
        subject=FELINT,
        shot="dolly_zoom",
        azimuth=34,
        azimuth_to=16,
        fov=60,
        fov_to=38,
        figs={
            FELINT: {"at": [-1.2, 0.0, 3.3], "facing": 5, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "talk", "f": 6, "len": 60}, {"kind": "expr", "f": 4, "expr": "neutral"}],
        },
    )
    # 30 It's the other choice you didn't pick (dead serious, no tilt)
    sb.add_shot(
        "30",
        set_name="fork-day",
        subject=STERLING,
        shot="face_closeup",
        azimuth=-4,
        azimuth_to=-8,
        figs={
            STERLING: {"at": [0.4, 0.0, 3.2], "facing": -4, "look": "cam"},
        },
        acts={
            STERLING: [{"kind": "talk", "f": 6, "len": 60}, {"kind": "expr", "f": 4, "expr": "neutral"}],
        },
    )
    # 31 That's opportunity cost (wide, gold burst between them)
    sb.add_shot(
        "31",
        set_name="fork-day",
        subject=f"two:{FELINT},{STERLING}",
        shot="wide",
        azimuth=0,
        azimuth_to=-4,
        fov=50,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 0, "look": "cam"},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": 0, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "nod", "f": 8, "n": 2}],
            STERLING: [{"kind": "nod", "f": 14, "n": 2}],
        },
        raw={
            "bursts": [{"f": 10, "at": [0.0, 1.35, 3.1], "colors": ["#ffd84d", "#ffffff", "#ffec9e"], "n": 16}],
        },
    )
    # 32 Homework or games (two choice boards appear)
    sb.add_shot(
        "32",
        set_name="fork-day",
        subject=f"two:{FELINT},{STERLING}",
        shot="three_quarter",
        azimuth=12,
        azimuth_to=8,
        figs={
            FELINT: {"at": [-1.4, 0.0, 3.3], "facing": 145, "look": [-2.6, 1.3, 1.6]},
            STERLING: {"at": [1.6, 0.0, 3.1], "facing": -141, "look": [2.8, 1.3, 1.6]},
        },
        acts={
            FELINT: [{"kind": "point", "f": 12, "target": [-2.6, 1.3, 1.6], "len": 28}],
            STERLING: [{"kind": "point", "f": 22, "target": [2.8, 1.3, 1.6], "len": 28}],
        },
        raw={
            "signs": [
                {"at": [-2.8, 0.0, 1.4], "facing": 0, "text": "HOMEWORK", "w": 1.9, "h": 0.8, "post": 2.0, "planks": "block/oak_planks", "appear": 8, "lit": [[8, 0.0], [12, 0.95]]},
                {"at": [3.0, 0.0, 1.4], "facing": 0, "text": "GAMES", "w": 1.5, "h": 0.8, "post": 2.0, "planks": "block/spruce_planks", "appear": 18, "lit": [[18, 0.0], [22, 0.95]]},
            ],
        },
    )
    # 33 Saving or spending (over Felint's shoulder, save/spend boards)
    sb.add_shot(
        "33",
        set_name="fork-day",
        subject=FELINT,
        shot="over_shoulder",
        azimuth=-18,
        azimuth_to=-10,
        figs={
            FELINT: {"at": [-1.2, 0.0, 3.3], "facing": 145, "look": [-2.5, 1.2, 1.6]},
            STERLING: {"at": [1.5, 0.0, 3.0], "facing": -140, "look": [2.6, 1.2, 1.6]},
        },
        acts={
            FELINT: [{"kind": "point", "f": 12, "target": [-2.5, 1.2, 1.6], "len": 28}],
            STERLING: [{"kind": "point", "f": 20, "target": [2.6, 1.2, 1.6], "len": 28}],
        },
        raw={
            "signs": [
                {"at": [-2.7, 0.0, 1.5], "facing": 0, "text": "SAVE", "w": 1.4, "h": 0.8, "post": 2.0, "planks": "block/oak_planks", "appear": 8, "lit": [[8, 0.95]]},
                {"at": [2.8, 0.0, 1.5], "facing": 0, "text": "SPEND", "w": 1.4, "h": 0.8, "post": 2.0, "planks": "block/spruce_planks", "appear": 16, "lit": [[16, 0.95]]},
            ],
        },
    )
    # 34 Every yes is a no (deadpan close-up)
    sb.add_shot(
        "34",
        set_name="fork-day",
        subject=FELINT,
        shot="face_closeup",
        azimuth=0,
        azimuth_to=-3,
        figs={
            FELINT: {"at": [-1.2, 0.0, 3.3], "facing": 0, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 4, "expr": "neutral"}, {"kind": "armsCrossed", "f": 8, "len": 44}],
        },
    )
    # 35 So which one was right? (audience debate — both stare into camera)
    sb.add_shot(
        "35",
        set_name="fork-day",
        subject=f"two:{FELINT},{STERLING}",
        shot="high_angle",
        elevation=24,
        azimuth=-20,
        azimuth_to=-10,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 5, "look": "cam"},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -5, "look": "cam"},
        },
        acts={
            FELINT: [{"kind": "lookCam", "f": 8, "len": 30}, {"kind": "expr", "f": 10, "expr": "worried"}],
            STERLING: [{"kind": "lookCam", "f": 8, "len": 30}, {"kind": "expr", "f": 12, "expr": "neutral"}],
        },
    )
    # 36 LOOP FRAME: Felint picked bread, Sterling picked diamonds (matches Frame 0 for the loop)
    sb.add_shot(
        "36",
        set_name="fork-day",
        subject=FELINT,
        shot="three_quarter",
        azimuth=26,
        azimuth_to=26,
        figs={
            FELINT: {"at": [-1.6, 0.0, 3.4], "facing": 8, "look": "cam"},
            STERLING: {"at": [1.7, 0.0, 2.9], "facing": -12, "look": FELINT},
        },
        acts={
            FELINT: [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "wave", "f": 14, "len": 30}],
            STERLING: [{"kind": "armsCrossed", "f": 12, "len": 34}],
        },
        raw={
            "signs": [{"at": [0.0, 0.0, 1.0], "facing": 0, "text": "1 HOUR\n'TIL NIGHT", "w": 2.1, "h": 0.95, "post": 2.2, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
