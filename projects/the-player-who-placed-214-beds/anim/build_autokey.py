#!/usr/bin/env python3
"""Shot choreography builder for `the-player-who-placed-214-beds`.

Frame 0 = Noah placing a bed on the spawn plaza, TIMES LOST scoreboard at his back.
Beds are white/red wool block pairs placed in smp-day; the lantern road + halfway shelter are
built live via `waves` (from "air" into "smp-after") across shots 28–30.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

NOAH = "hero"
OWNER = "owner"


def _split_road_cells() -> tuple[list[list], list[list], list[list]]:
    spots = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))
    cells = [list(c) for c in spots["roadCells"]]
    shelter_keys = {(12, 0, 4), (12, 1, 4), (14, 0, 4), (14, 1, 4),
                    (12, 2, 4), (13, 2, 4), (14, 2, 4), (12, 2, 5), (13, 2, 5), (14, 2, 5),
                    (13, 0, 4), (13, 0, 5)}
    shelter = sorted([c for c in cells if tuple(c) in shelter_keys], key=lambda c: (c[1], c[2], c[0]))
    road = sorted([c for c in cells if tuple(c) not in shelter_keys], key=lambda c: (c[1], c[0], c[2]))
    wave1 = [[x, y, z, round(8 + i * 1.05, 2)] for i, (x, y, z) in enumerate(road[:56])]
    wave2 = [[x, y, z, round(6 + i * 1.3, 2)] for i, (x, y, z) in enumerate(road[56:])]
    wave3 = [[x, y, z, round(8 + i * 1.5, 2)] for i, (x, y, z) in enumerate(shelter)]
    return wave1, wave2, wave3


def build_autokey(proj_dir: Path) -> None:
    wave1, wave2, wave3 = _split_road_cells()
    cast = {
        "hero": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
        "owner": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
        "mom": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
        "friend": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
        "f2": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
        "f3": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
        "griefer": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
        "sk1": {"mob": "skeleton", "h": 1.99},
    }
    sb = ShotBuilder("server-lore", cast=cast, default_set="smp-day")

    # ============================ CLIP 01 — HOOK ============================
    # 01 HOOK: Noah placing a bed on the plaza edge (frame 0 promise)
    sb.add_shot(
        "01",
        set_name="smp-day",
        subject=NOAH,
        shot="three_quarter",
        azimuth=-8,
        azimuth_to=10,
        fov=52,
        figs={
            NOAH: {"at": [3.6, 0.0, 5.2], "facing": -78, "look": [7.0, 0.4, 5.2]},
        },
        acts={
            NOAH: [{"kind": "place", "f": 10, "target": [7.0, 0.4, 5.2]}, {"kind": "expr", "f": 14, "expr": "neutral"}],
        },
        raw={
            "items": [{"item": "bed", "from": [3.4, 1.8, 5.0], "land": [6.6, 0.4, 5.2], "f": 8, "dur": 12}],
        },
    )
    # 02 The whole server calls him Bed Boy (plaza jeer)
    sb.add_shot(
        "02",
        set_name="smp-day",
        subject=NOAH,
        shot="low_angle",
        azimuth=8,
        azimuth_to=2,
        figs={
            NOAH: {"at": [4.2, 0.0, 5.1], "facing": -95, "look": "griefer"},
            "griefer": {"at": [2.3, 0.0, 5.1], "facing": -95, "look": NOAH},
            "friend": {"at": [-2.2, 0.0, 6.4], "facing": -30, "look": NOAH},
        },
        acts={
            "griefer": [{"kind": "point", "f": 8, "target": [4.2, 1.0, 5.1], "len": 30}, {"kind": "expr", "f": 10, "expr": "excited"}],
            "friend": [{"kind": "armsCrossed", "f": 12, "len": 30}, {"kind": "expr", "f": 10, "expr": "excited"}],
            NOAH: [{"kind": "crouch", "f": 14, "len": 22, "n": 2}],
        },
        raw={
            "chatHud": {"lines": [
                {"f": 8, "sender": "Griff", "senderColor": "#ff5555", "text": "lol bed boy"},
                {"f": 26, "sender": "Kai", "senderColor": "#55ff55", "text": "214 beds, lmao"},
            ]},
        },
    )
    # 03 But when they found out why (quiet wide — the trail + the owner in shadow)
    sb.add_shot(
        "03",
        set_name="smp-day",
        subject=NOAH,
        shot="wide",
        azimuth=-10,
        azimuth_to=8,
        fov=54,
        figs={
            NOAH: {"at": [7.2, 0.0, 5.0], "facing": -80, "look": [10.0, 0.6, 3.0]},
            OWNER: {"at": [-3.6, 0.0, 7.4], "facing": 10, "look": NOAH},
        },
        acts={
            NOAH: [{"kind": "place", "f": 12, "target": [8.0, 0.35, 4.6]}],
            OWNER: [{"kind": "handsBehindBack", "f": 14, "len": 44}],
        },
    )

    # ============================ CLIP 02 — EVIDENCE ============================
    # 04 Bed = wake up spot (Noah demos, sitting on the first trail bed)
    sb.add_shot(
        "04",
        set_name="smp-day",
        subject=NOAH,
        shot="three_quarter",
        azimuth=30,
        azimuth_to=22,
        figs={
            NOAH: {"at": [7.5, 0.0, 5.2], "facing": 0, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "sit", "f": 6, "len": 54}, {"kind": "expr", "f": 20, "expr": "happy"}],
        },
    )
    # 05 Touch a bed and that's where you wake up (tap + fall back)
    sb.add_shot(
        "05",
        set_name="smp-day",
        subject=NOAH,
        shot="lead_front",
        azimuth=-8,
        azimuth_to=4,
        figs={
            NOAH: {"at": [7.5, 0.0, 5.4], "facing": 0, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "tap", "f": 6, "target": [7.5, 0.45, 5.15], "len": 14},
                   {"kind": "fallBack", "f": 22, "len": 26},
                   {"kind": "expr", "f": 40, "expr": "happy"}],
        },
    )
    # 06 A bed every hundred blocks home (trail pan, placing as he goes)
    sb.add_shot(
        "06",
        set_name="smp-day",
        subject=NOAH,
        shot="wide",
        azimuth=-30,
        azimuth_to=-58,
        fov=55,
        figs={
            NOAH: {"walk": {"via": [[3.6, 0.0, 5.2], [7.3, 0.0, 4.6], [9.3, 0.0, 2.6], [11.5, 0.0, 2.0], [13.6, 0.0, 2.0], [16.8, 0.0, 2.6], [19.2, 0.0, 4.8]], "start": 0, "speed": 0.25}, "facing": -60, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "place", "f": 16, "target": [8.0, 0.35, 4.2]},
                   {"kind": "place", "f": 38, "target": [12.8, 0.35, 2.0]},
                   {"kind": "place", "f": 62, "target": [19.0, 0.35, 4.6]}],
        },
    )
    # 07 The server put a sign at spawn (griefer plants it)
    sb.add_shot(
        "07",
        set_name="smp-day",
        subject="griefer",
        shot="over_shoulder",
        azimuth=-24,
        azimuth_to=-16,
        figs={
            "griefer": {"at": [1.0, 0.0, 3.6], "facing": 175, "look": [1.2, 1.3, 3.0]},
            "friend": {"at": [-2.4, 0.0, 6.2], "facing": -20, "look": "griefer"},
            "f2": {"at": [3.0, 0.0, 6.6], "facing": -35, "look": "griefer"},
        },
        acts={
            "griefer": [{"kind": "place", "f": 10, "target": [1.2, 1.5, 3.0]}, {"kind": "expr", "f": 16, "expr": "excited"}],
            "friend": [{"kind": "armsCrossed", "f": 12, "len": 30}],
            "f2": [{"kind": "expr", "f": 14, "expr": "excited"}],
        },
        raw={
            "signs": [{"at": [1.2, 0.0, 3.0], "facing": 0, "text": "BED BOY", "w": 2.3, "h": 0.95, "post": 1.4, "planks": "block/dark_oak_planks", "appear": 14, "lit": [[14, 0.0], [20, 1.0]]}],
        },
    )
    # 08 It said BED BOY (friends double over laughing at the sign)
    sb.add_shot(
        "08",
        set_name="smp-day",
        subject="griefer",
        shot="high_angle",
        elevation=28,
        azimuth=10,
        figs={
            "griefer": {"at": [1.6, 0.0, 4.4], "facing": -25, "look": NOAH},
            NOAH: {"at": [4.2, 0.0, 5.1], "facing": -20, "look": "griefer"},
        },
        acts={
            "griefer": [{"kind": "point", "f": 12, "target": [4.2, 1.0, 5.1], "len": 28}, {"kind": "expr", "f": 10, "expr": "excited"}],
            NOAH: [{"kind": "expr", "f": 10, "expr": "sad"}, {"kind": "headDrop", "f": 18, "len": 40}],
        },
    )
    # 09 And a scoreboard counted every time he got lost (TIMES LOST: 31)
    sb.add_shot(
        "09",
        set_name="smp-day",
        subject="griefer",
        shot="dutch",
        azimuth=-6,
        roll=-8,
        figs={
            "griefer": {"at": [1.0, 0.0, 3.8], "facing": 95, "look": [-1.6, 1.25, 3.2]},
            NOAH: {"at": [3.9, 0.0, 5.0], "facing": -25, "look": "griefer"},
        },
        acts={
            "griefer": [{"kind": "point", "f": 10, "target": [-1.6, 1.3, 3.2], "len": 28}, {"kind": "expr", "f": 6, "expr": "excited"}],
            NOAH: [{"kind": "expr", "f": 14, "expr": "worried"}],
        },
        raw={
            "signs": [{"at": [-1.6, 0.0, 3.2], "facing": 0, "text": "TIMES LOST: 31", "w": 2.0, "h": 0.8, "post": 1.3, "planks": "block/oak_planks", "appear": 6, "lit": [[6, 0.0], [12, 0.95]]}],
        },
    )
    # 10 Times lost: thirty one (Noah reads it — face close-up)
    sb.add_shot(
        "10",
        set_name="smp-day",
        subject=NOAH,
        shot="face_closeup",
        azimuth=12,
        azimuth_to=18,
        figs={
            NOAH: {"at": [3.9, 0.0, 5.1], "facing": -35, "look": [-1.6, 1.15, 3.2]},
        },
        acts={
            NOAH: [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "headDrop", "f": 10, "len": 44}],
        },
        raw={
            "signs": [{"at": [-1.6, 0.0, 3.2], "facing": 0, "text": "TIMES LOST: 31", "w": 2.0, "h": 0.8, "post": 1.3, "planks": "block/oak_planks", "lit": [[0, 0.9]]}],
        },
    )

    # ============================ CLIP 03 — IRL ============================
    # 11 But Noah wasn't trolling anyone (mom checks on him — cut to irl-room)
    sb.add_shot(
        "11",
        set_name="irl-room",
        cut=True,
        subject="mom",
        shot="over_shoulder",
        azimuth=-40,
        azimuth_to=-32,
        figs={
            "mom": {"at": [5.4, 0.0, 0.8], "facing": -105, "look": NOAH},
            NOAH: {"at": [-0.4, 0.0, -2.6], "facing": 180, "look": [-0.2, 1.1, -3.5]},
        },
        acts={
            "mom": [{"kind": "expr", "f": 14, "expr": "worried"}],
            NOAH: [{"kind": "tap", "f": 10, "target": [0.45, 1.05, -3.5], "len": 10},
                   {"kind": "tap", "f": 24, "target": [0.45, 1.05, -3.5], "len": 10}],
        },
        raw={
            "props": [{"at": [0.45, 1.0, -3.5], "facing": 0, "brokenKeys": True, "screen": "mc", "click": [[4, 0], [10, 1], [16, 0], [26, 1], [33, 0]]}],
        },
    )
    # 12 Noah got lost everywhere (face close-up, deflated)
    sb.add_shot(
        "12",
        set_name="irl-room",
        subject=NOAH,
        shot="face_closeup",
        azimuth=-12,
        azimuth_to=-6,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.6], "facing": 180, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "expr", "f": 8, "expr": "sad"}, {"kind": "headGrab", "f": 12, "len": 34}],
        },
    )
    # 13 At school. At shops. Even his own street (pacing, small steps)
    sb.add_shot(
        "13",
        set_name="irl-room",
        subject=NOAH,
        shot="three_quarter",
        azimuth=16,
        azimuth_to=10,
        figs={
            NOAH: {"at": [0.6, 0.0, -2.2], "facing": 160, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "footTest", "f": 8, "len": 20}, {"kind": "shuffle", "f": 24, "len": 28}, {"kind": "expr", "f": 10, "expr": "worried"}],
        },
    )
    # 14 Maps made no sense to him (holds a map, it might as well be noise)
    sb.add_shot(
        "14",
        set_name="irl-room",
        subject=NOAH,
        shot="face_closeup",
        azimuth=4,
        azimuth_to=-2,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.4], "facing": 170, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "headShake", "f": 14, "len": 26}],
        },
        props=[{"id": "map1", "item": "map", "heldBy": NOAH}],
    )
    # 15 In Minecraft all the trees looked the same (staring out the moonlit window)
    sb.add_shot(
        "15",
        set_name="irl-room",
        subject=NOAH,
        shot="three_quarter",
        azimuth=-14,
        azimuth_to=-8,
        figs={
            NOAH: {"at": [0.2, 0.0, -3.6], "facing": 180, "look": [0.0, 2.1, -6.0]},
        },
        acts={
            NOAH: [{"kind": "sigh", "f": 16, "len": 44}, {"kind": "expr", "f": 14, "expr": "sad"}],
        },
    )
    # 16 So he left beds like bread crumbs (the idea lands)
    sb.add_shot(
        "16",
        set_name="irl-room",
        subject=NOAH,
        shot="reaction_closeup",
        azimuth=10,
        azimuth_to=4,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.5], "facing": 170, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "idea", "f": 10, "len": 26}, {"kind": "expr", "f": 22, "expr": "happy"}],
        },
    )
    # 17 Every bed meant home is this way (quiet nod of conviction)
    sb.add_shot(
        "17",
        set_name="irl-room",
        subject=NOAH,
        shot="three_quarter",
        azimuth=22,
        azimuth_to=16,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.5], "facing": 175, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "nod", "f": 8, "n": 2}, {"kind": "expr", "f": 6, "expr": "neutral"}],
        },
    )

    # ============================ CLIP 04 — GRIEF ============================
    # 18 One night the bully broke every bed (cut to smp-night — the trail is bare)
    sb.add_shot(
        "18",
        set_name="smp-night",
        cut=True,
        subject="griefer",
        shot="dutch",
        azimuth=-10,
        roll=-8,
        figs={
            "griefer": {"at": [7.6, 0.0, 5.1], "facing": 99, "look": [7.4, 0.3, 5.0]},
        },
        acts={
            "griefer": [{"kind": "punch", "f": 10, "target": [7.0, 0.45, 5.0], "len": 18},
                        {"kind": "punch", "f": 26, "target": [7.0, 0.45, 5.0], "len": 18},
                        {"kind": "armsCrossed", "f": 14, "len": 38},
                        {"kind": "expr", "f": 12, "expr": "excited"}],
        },
        raw={
            "blockfx": [{"from": [7, 0, 5], "to": [8, 0, 5], "taps": [10, 26], "glassy": 9, "stagger": 2}],
            "bursts": [{"f": 12, "at": [7.5, 0.7, 5.0], "colors": ["#c23b2e", "#f2efe6", "#8a6a3f"], "n": 15}],
        },
    )
    # 19 A skeleton knocked Noah off the bank (the lake grabs him)
    sb.add_shot(
        "19",
        set_name="smp-night",
        subject="sk1",
        shot="high_angle",
        elevation=30,
        elevation_to=22,
        figs={
            "sk1": {"at": [13.2, 0.0, 1.3], "facing": 52, "look": NOAH},
            NOAH: {"at": [12.1, 0.0, 2.0], "facing": -129, "look": "sk1"},
        },
        acts={
            "sk1": [{"kind": "punch", "f": 12, "target": [12.1, 1.0, 2.0], "len": 20}],
            NOAH: [{"kind": "hit", "f": 18, "len": 16}, {"kind": "fallBack", "f": 20, "len": 24}],
        },
        raw={
            "bursts": [{"f": 32, "at": [13.6, 0.25, -1.6], "colors": ["#7fd4ff", "#ffffff", "#3f9fe0"], "n": 18, "speed": 3}],
        },
        shake=[[18, 0.16], [32, 0.0]],
    )
    # 20 And he woke up at spawn, miles from home (respawn pad)
    sb.add_shot(
        "20",
        set_name="smp-night",
        subject=NOAH,
        shot="three_quarter",
        azimuth=10,
        azimuth_to=4,
        figs={
            NOAH: {"at": [0.0, 0.0, 5.1], "facing": 0, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "spawn", "f": 3}, {"kind": "sitUp", "f": 12, "len": 22}, {"kind": "expr", "f": 16, "expr": "worried"}],
        },
        raw={
            "bursts": [{"f": 4, "at": [0.0, 0.7, 5.1], "colors": ["#ffffff", "#a8fbff"], "n": 12}],
        },
    )
    # 21 i dont know where my house is anymore (cut — he types it, chat shows)
    sb.add_shot(
        "21",
        set_name="irl-room",
        cut=True,
        subject=NOAH,
        shot="face_closeup",
        azimuth=-8,
        azimuth_to=-3,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.6], "facing": 180, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "tap", "f": 8, "target": [0.45, 1.05, -3.5], "len": 10},
                   {"kind": "tap", "f": 14, "target": [0.45, 1.05, -3.5], "len": 10},
                   {"kind": "expr", "f": 6, "expr": "sad"}],
        },
        raw={
            "chatHud": {"lines": [
                {"f": 26, "sender": "Noah", "senderColor": "#55ff55", "text": "i dont know where my house is anymore"},
            ]},
        },
    )
    # 22 Then he logged off and didn't come back (slump, screen glow on a long silence)
    sb.add_shot(
        "22",
        set_name="irl-room",
        subject=NOAH,
        shot="reaction_closeup",
        azimuth=12,
        azimuth_to=18,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.6], "facing": 180, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "sigh", "f": 12, "len": 48}, {"kind": "headDrop", "f": 20, "len": 40}, {"kind": "expr", "f": 14, "expr": "sad"}],
        },
    )

    # ============================ CLIP 05 — OWNER ============================
    # 23 So the owner walked the bed line himself (cut — from plaza to the bare trail)
    sb.add_shot(
        "23",
        set_name="smp-night",
        cut=True,
        subject=OWNER,
        shot="over_shoulder",
        azimuth=-28,
        azimuth_to=-36,
        figs={
            OWNER: {"walk": {"via": [[15.4, 0.0, 1.8], [12.0, 0.0, 2.0], [9.0, 0.0, 3.4], [6.4, 0.0, 4.8]], "start": 0, "speed": 0.17}, "facing": -105, "look": [5.0, 0.4, 5.2]},
        },
        acts={
            OWNER: [{"kind": "handsBehindBack", "f": 10, "len": 70}],
        },
    )
    # 24 Every bed faced the same way (crouches at a broken bed spot)
    sb.add_shot(
        "24",
        set_name="smp-night",
        subject=OWNER,
        shot="high_angle",
        elevation=32,
        elevation_to=26,
        azimuth=8,
        figs={
            OWNER: {"at": [12.0, 0.0, 2.3], "facing": -60, "look": [12.0, 0.2, 1.9]},
        },
        acts={
            OWNER: [{"kind": "crouch", "f": 14, "len": 48, "n": 1}, {"kind": "expr", "f": 10, "expr": "neutral"}],
        },
    )
    # 25 Every bed pointed home (the slow dawning — camera drifts west along the line)
    sb.add_shot(
        "25",
        set_name="smp-night",
        subject=OWNER,
        shot="three_quarter",
        azimuth=-18,
        azimuth_to=-26,
        fov=48,
        fov_to=44,
        figs={
            OWNER: {"at": [12.2, 0.0, 2.4], "facing": -40, "look": [7.5, 0.2, 4.6]},
        },
        acts={
            OWNER: [{"kind": "expr", "f": 12, "expr": "worried"}, {"kind": "idea", "f": 36, "len": 28}],
        },
    )
    # 26 The owner froze (badge ! — total stillness, one beat of nothing)
    sb.add_shot(
        "26",
        set_name="smp-night",
        subject=OWNER,
        shot="face_closeup",
        azimuth=6,
        azimuth_to=2,
        figs={
            OWNER: {"at": [12.2, 0.0, 2.4], "facing": 0, "look": "cam"},
        },
        acts={
            OWNER: [{"kind": "expr", "f": 10, "expr": "shock"}, {"kind": "badge", "f": 14, "len": 56, "badge": "!"}],
        },
        shake=[[12, 0.1], [26, 0.0]],
    )

    # ============================ CLIP 06 — RALLY ============================
    # 27 So he messaged the whole server (cut — dawn, owner at the plaza with the plan)
    sb.add_shot(
        "27",
        set_name="smp-after",
        cut=True,
        subject=OWNER,
        shot="three_quarter",
        azimuth=14,
        azimuth_to=8,
        figs={
            OWNER: {"at": [-1.8, 0.0, 6.4], "facing": -15, "look": "cam"},
        },
        acts={
            OWNER: [{"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "thumbsUp", "f": 24, "len": 44}],
        },
        raw={
            "chatHud": {"lines": [
                {"f": 12, "sender": "Owner", "senderColor": "#ffd84d", "text": "everyone: we light the way home. tonight."},
            ]},
        },
    )
    # 28 Everyone logged in with lanterns and gravel (BUILD WAVE 1 — gravel road rises)
    sb.add_shot(
        "28",
        set_name="smp-after",
        subject=f"two:{OWNER},friend",
        shot="macro_spectacle",
        azimuth=-18,
        azimuth_to=-6,
        fov=58,
        fov_to=54,
        figs={
            OWNER: {"at": [-3.6, 0.0, 7.6], "facing": -110, "look": [6.5, 0.5, 4.0]},
            "friend": {"at": [3.4, 0.0, 4.4], "facing": -50, "look": [4.0, 0.3, 5.0]},
            "f2": {"at": [6.8, 0.0, 4.6], "facing": -40, "look": [7.0, 0.3, 5.0]},
            "f3": {"at": [9.6, 0.0, 2.2], "facing": -55, "look": [10.0, 0.3, 2.0]},
        },
        acts={
            OWNER: [{"kind": "handsBehindBack", "f": 10, "len": 60}, {"kind": "point", "f": 30, "target": [6.5, 0.5, 4.0], "len": 30}],
            "friend": [{"kind": "place", "f": 20, "target": [6.6, 0.3, 5.2]}, {"kind": "place", "f": 44, "target": [7.6, 0.3, 4.0]}],
            "f2": [{"kind": "place", "f": 26, "target": [9.0, 0.3, 3.0]}, {"kind": "place", "f": 52, "target": [10.4, 0.3, 2.2]}],
            "f3": [{"kind": "place", "f": 16, "target": [12.2, 0.3, 2.0]}],
        },
        raw={
            "waves": [{"from": "air", "to": "smp-after", "cells": wave1}],
            "bursts": [{"f": 40, "at": [8.0, 0.4, 3.4], "colors": ["#ffd84d", "#ffffff"], "n": 10}],
        },
    )
    # 29 They built a winding road of lights (BUILD WAVE 2 — lanterns ignite)
    sb.add_shot(
        "29",
        set_name="smp-after",
        subject="friend",
        shot="wide",
        azimuth=-28,
        azimuth_to=-44,
        fov=56,
        figs={
            "friend": {"at": [16.6, 0.0, 2.6], "facing": -80, "look": "cam"},
            OWNER: {"at": [-1.0, 0.0, 6.4], "facing": -20, "look": "friend"},
        },
        acts={
            "friend": [{"kind": "expr", "f": 12, "expr": "excited"}],
            OWNER: [{"kind": "handsBehindBack", "f": 10, "len": 50}],
        },
        raw={
            "waves": [{"from": "air", "to": "smp-after", "cells": wave2}],
            "bursts": [
                {"f": 12, "at": [7.0, 1.5, 3.0], "colors": ["#ffd84d", "#fff6c0"], "n": 8},
                {"f": 28, "at": [12.0, 1.5, 0.0], "colors": ["#ffd84d", "#fff6c0"], "n": 8},
                {"f": 44, "at": [18.0, 1.5, 7.0], "colors": ["#ffd84d", "#fff6c0"], "n": 8},
            ],
        },
    )
    # 30 One bed shelter halfway, with a chest inside (BUILD WAVE 3 — the shelter)
    sb.add_shot(
        "30",
        set_name="smp-after",
        subject=f"two:f2,f3",
        shot="high_angle",
        elevation=38,
        elevation_to=30,
        azimuth=-14,
        figs={
            "f2": {"at": [14.6, 0.0, 5.0], "facing": 112, "look": [13.2, 0.5, 4.4]},
            "f3": {"at": [11.2, 0.0, 4.8], "facing": -108, "look": [12.8, 0.5, 4.4]},
        },
        acts={
            "f2": [{"kind": "place", "f": 10, "target": [13.6, 0.5, 4.6]}, {"kind": "place", "f": 30, "target": [13.6, 2.1, 4.6]}],
            "f3": [{"kind": "place", "f": 18, "target": [12.4, 0.5, 4.4]}],
        },
        raw={
            "waves": [{"from": "air", "to": "smp-after", "cells": wave3}],
            "chests": [{"at": [13, 0, 4], "facing": "south", "open": [[16, 0], [28, 1]]}],
        },
    )
    # 31 The chest said sleep here if lost (friend pens the sign)
    sb.add_shot(
        "31",
        set_name="smp-after",
        subject="friend",
        shot="three_quarter",
        azimuth=22,
        azimuth_to=14,
        figs={
            "friend": {"at": [13.3, 0.0, 5.7], "facing": 168, "look": [13.0, 0.9, 4.3]},
        },
        acts={
            "friend": [{"kind": "kneel", "f": 6, "len": 46}, {"kind": "place", "f": 10, "target": [13.0, 0.95, 4.3]}, {"kind": "expr", "f": 14, "expr": "happy"}],
        },
        raw={
            "signs": [{"at": [13.7, 0.0, 4.2], "facing": 0, "text": "SLEEP HERE\nIF LOST", "w": 1.7, "h": 0.85, "post": 1.5, "planks": "block/oak_planks", "appear": 14, "lit": [[14, 0.0], [20, 0.95]]}],
        },
    )

    # ============================ CLIP 07 — PAYOFF ============================
    # 32 When Noah logged on, he followed the lights (first stretch)
    sb.add_shot(
        "32",
        set_name="smp-after",
        subject=NOAH,
        shot="lead_front",
        azimuth=-10,
        azimuth_to=14,
        fov=52,
        fov_to=48,
        figs={
            NOAH: {"walk": {"via": [[0.4, 0.0, 5.2], [4.0, 0.0, 4.6], [7.0, 0.0, 3.8], [9.2, 0.0, 2.4], [11.6, 0.0, 2.0]], "start": 0, "speed": 0.22}, "facing": -75, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "palms", "f": 10, "len": 22}, {"kind": "expr", "f": 4, "expr": "worried"}],
        },
        raw={
            "bursts": [
                {"f": 14, "at": [7.0, 1.6, 3.0], "colors": ["#ffd84d", "#fff6c0"], "n": 9},
                {"f": 34, "at": [9.0, 1.6, 0.0], "colors": ["#ffd84d", "#fff6c0"], "n": 9},
                {"f": 54, "at": [12.0, 1.6, 0.0], "colors": ["#ffd84d", "#fff6c0"], "n": 9},
            ],
        },
    )
    # 33 Around the lake, over the far jog (second stretch, smiling now)
    sb.add_shot(
        "33",
        set_name="smp-after",
        subject=NOAH,
        shot="three_quarter",
        azimuth=28,
        azimuth_to=42,
        figs={
            NOAH: {"walk": {"via": [[11.8, 0.0, 2.1], [13.8, 0.0, 2.1], [16.6, 0.0, 2.8], [18.8, 0.0, 4.4], [19.6, 0.0, 6.3]], "start": 0, "speed": 0.2}, "facing": -80, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "nod", "f": 26, "n": 2}, {"kind": "expr", "f": 34, "expr": "happy"}],
        },
        raw={
            "bursts": [
                {"f": 30, "at": [15.0, 1.6, 0.0], "colors": ["#ffd84d", "#fff6c0"], "n": 9},
                {"f": 56, "at": [18.0, 1.6, 7.0], "colors": ["#ffd84d", "#fff6c0"], "n": 9},
            ],
        },
    )
    # 34 Straight to his front door (vertigo push, hand on the door)
    sb.add_shot(
        "34",
        set_name="smp-after",
        subject=NOAH,
        shot="dolly_zoom",
        azimuth=16,
        azimuth_to=8,
        fov=52,
        fov_to=36,
        figs={
            NOAH: {"at": [19.5, 0.0, 7.0], "facing": 180, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "reach", "f": 14, "target": [19.5, 1.1, 6.05], "len": 42}, {"kind": "expr", "f": 6, "expr": "happy"}],
        },
    )
    # 35 i found it. thank u. (cut — he types it, wrecked happy)
    sb.add_shot(
        "35",
        set_name="irl-room",
        cut=True,
        subject=NOAH,
        shot="face_closeup",
        azimuth=-10,
        azimuth_to=-4,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.6], "facing": 180, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "tap", "f": 10, "target": [0.45, 1.05, -3.5], "len": 10},
                   {"kind": "tap", "f": 17, "target": [0.45, 1.05, -3.5], "len": 10},
                   {"kind": "expr", "f": 8, "expr": "happy"}],
        },
        raw={
            "chatHud": {"lines": [
                {"f": 22, "sender": "Noah", "senderColor": "#55ff55", "text": "i found it. thank u."},
            ]},
        },
    )
    # 36 And the scoreboard went back to zero (owner in chat; SMP crouch respects)
    sb.add_shot(
        "36",
        set_name="irl-room",
        subject=NOAH,
        shot="reaction_closeup",
        azimuth=16,
        azimuth_to=12,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.6], "facing": 175, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "crouch", "f": 20, "len": 26, "n": 2}],
        },
        raw={
            "chatHud": {"lines": [
                {"f": 14, "sender": "Owner", "senderColor": "#ffd84d", "text": "scoreboard: TIMES LOST 0. welcome home."},
            ]},
        },
    )
    # 37 Subscribe if you'd leave a light on too (direct ask, wave, warm gold burst)
    sb.add_shot(
        "37",
        set_name="irl-room",
        subject=NOAH,
        shot="three_quarter",
        azimuth=8,
        azimuth_to=14,
        figs={
            NOAH: {"at": [-0.4, 0.0, -2.5], "facing": 0, "look": "cam"},
        },
        acts={
            NOAH: [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "wave", "f": 18, "len": 44}],
        },
        raw={
            "bursts": [{"f": 20, "at": [-0.4, 1.45, -2.3], "colors": ["#ffd84d", "#ffffff"], "n": 12}],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
