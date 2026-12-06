#!/usr/bin/env python3
"""Shot choreography builder for `in-this-town-nobody-rings-the-goodbye-bell` (Town v10).

Frame 0 = hero holding his chest bell (Wren's), the memorial wall street behind him,
one gold letter left on the plaque: W. The plaque letters are voxel gold_block cells
(W lit, R/E/N cracked sockets); the fx flickers/relights them via blockfx + waves.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

HERO = "hero"
WREN = "wren"
PIP = "pip"
KEEPER = "keeper"
NPC1 = "npc1"
NPC2 = "npc2"
NPC3 = "npc3"
NPC4 = "npc4"


def _letter_cells() -> dict[str, list[list[int]]]:
    spots = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))
    return spots["letterCells"]


def build_autokey(proj_dir: Path) -> None:
    letters = _letter_cells()
    wcells = letters["W"]
    ren_cells = letters["R"] + letters["E"] + letters["N"]
    w_from = [min(c[0] for c in wcells), min(c[1] for c in wcells), -3]
    w_to = [max(c[0] for c in wcells), max(c[1] for c in wcells), -3]
    cast = {
        "hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
        "wren": {"mob": "player", "skin": "wide/itt_girl", "h": 1.7},
        "pip": {"mob": "player", "skin": "wide/itt_kid", "h": 1.7},
        "keeper": {"mob": "player", "skin": "wide/felint", "h": 1.8},
        "npc1": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
        "npc2": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
        "npc3": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
        "npc4": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
    }
    sb = ShotBuilder("in-this-town", cast=cast, default_set="wall-day")

    # ============================ CLIP 01 — HOOK (01-11) ============================
    # 01 Frame 0: extreme close on the chest bell (hero macro)
    sb.add_shot(
        "01", set_name="wall-day", subject=HERO, shot="face_closeup",
        azimuth=-6, azimuth_to=2, fov=44,
        figs={HERO: {"at": [0.4, 0.0, 5.4], "facing": 168, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "neutral"}, {"kind": "handsBehindBack", "f": 8, "len": 30}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.75], [30, 1.0]]}]},
    )
    # 02 Pull back — the whole town behind him, every kid's bell silent
    sb.add_shot(
        "02", set_name="wall-day", subject=HERO, shot="three_quarter",
        azimuth=14, azimuth_to=20, fov=54,
        figs={HERO: {"at": [0.4, 0.0, 5.4], "facing": 172, "look": "cam"},
              NPC1: {"at": [-4.2, 0.0, 2.4], "facing": 155, "look": HERO},
              NPC2: {"at": [4.0, 0.0, 2.0], "facing": -150, "look": HERO}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "neutral"}],
              NPC1: [{"kind": "expr", "f": 10, "expr": "neutral"}],
              NPC2: [{"kind": "expr", "f": 10, "expr": "neutral"}]},
        raw={"soulFlames": [
            {"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3]},
            {"actor": NPC1, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.35]]},
            {"actor": NPC2, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.35]]},
        ],
            "tags": ["exit:npc1@end-9-end", "exit:npc2@end-9-end"]},
    )
    # 03 My big sister Wren died last year.
    sb.add_shot(
        "03", set_name="wall-day", subject=HERO, shot="three_quarter",
        azimuth=-22, azimuth_to=-14,
        figs={HERO: {"at": [0.0, 0.0, 4.6], "facing": 180, "look": [0, 4.0, -4.0]}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "headDrop", "f": 14, "len": 44}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.8], [24, 0.6]]}]},
    )
    # 04 Her bell came to me.
    sb.add_shot(
        "04", set_name="wall-day", subject=HERO, shot="reaction_closeup",
        azimuth=8, azimuth_to=14,
        figs={HERO: {"at": [0.0, 0.0, 4.6], "facing": 176, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "handsBehindBack", "f": 10, "len": 40}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ff9ecf", "offset": [0, 0.95, 0.3], "glow": [[0, 0.55], [28, 0.9]]}]},
    )
    # 05 Every kid in town wears a bell for somebody they lost.
    sb.add_shot(
        "05", set_name="wall-day", subject="two:npc1,npc2", shot="wide",
        azimuth=-6, azimuth_to=6, fov=56,
        figs={NPC1: {"at": [-4.6, 0.0, 3.0], "facing": -160, "look": "cam"},
              NPC2: {"at": [4.3, 0.0, 2.6], "facing": -140, "look": "cam"},
              NPC3: {"at": [0.8, 0.0, 1.0], "facing": -20, "look": [0, 4, -4]},
              HERO: {"at": [0.0, 0.0, 5.6], "facing": 182, "look": [0, 4, -4]}},
        acts={NPC1: [{"kind": "expr", "f": 8, "expr": "neutral"}],
              NPC2: [{"kind": "expr", "f": 8, "expr": "neutral"}],
              NPC3: [{"kind": "armsCrossed", "f": 12, "len": 40}],
              HERO: [{"kind": "expr", "f": 6, "expr": "sad"}]},
        raw={"soulFlames": [
            {"actor": NPC1, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.4]]},
            {"actor": NPC2, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.4]]},
            {"actor": NPC3, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.4]]},
            {"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3]},
        ]},
    )
    # 06 Mine was the only one that rang by itself.
    sb.add_shot(
        "06", set_name="wall-day", subject=HERO, shot="face_closeup",
        azimuth=-10, azimuth_to=-4, fov=44,
        figs={HERO: {"at": [0.3, 0.0, 5.2], "facing": 170, "look": "cam"}},
        acts={HERO: [{"kind": "bell", "f": 10, "len": 24}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.8], [10, 1.0], [26, 0.85]]}],
             "bursts": [{"f": 12, "at": [0.3, 1.0, 5.5], "colors": ["#fff3b0", "#ffd86b"], "n": 8}]},
        shake=[[10, 0.08], [16, 0.0]],
    )
    # 07 Because if nobody says your name out loud that day,
    sb.add_shot(
        "07", set_name="wall-day", subject=HERO, shot="three_quarter",
        azimuth=-16, azimuth_to=-10,
        figs={HERO: {"at": [0.0, 0.0, 4.4], "facing": 180, "look": [0, 4.0, -3.5]}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "worried"}]},
    )
    # 08 your name fades off the memorial wall. (top-down over the plaque)
    sb.add_shot(
        "08", set_name="wall-day", subject=HERO, shot="high_angle",
        elevation=52, elevation_to=44, azimuth=-4,
        figs={HERO: {"at": [0.4, 0.0, 4.8], "facing": 180, "look": [0, 3.6, -3.5]}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"blockfx": [{"from": w_from, "to": w_to, "taps": [14], "glassy": 4, "stagger": 1}]},
    )
    # 09 Tonight was Bell Festival.
    sb.add_shot(
        "09", set_name="wall-day", subject=HERO, shot="low_angle",
        azimuth=12, azimuth_to=6, fov=52,
        figs={HERO: {"at": [0.0, 0.0, 4.6], "facing": 182, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "badge", "f": 12, "len": 40, "badge": "!"}]},
    )
    # 10 One letter every night.
    sb.add_shot(
        "10", set_name="wall-day", subject=HERO, shot="reaction_closeup",
        azimuth=-12, azimuth_to=-6,
        figs={HERO: {"at": [0.0, 0.0, 4.6], "facing": 180, "look": [0, 3.8, -3.5]}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": 10, "len": 30}]},
    )
    # 11 And Wren had one letter left. (the W glints alone)
    sb.add_shot(
        "11", set_name="wall-day", subject=HERO, shot="high_angle", wipe_out=True,
        elevation=46, elevation_to=40, azimuth=6,
        figs={HERO: {"at": [0.6, 0.0, 4.2], "facing": 180, "look": [0, 3.6, -3.5]}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"bursts": [{"f": 10, "at": [-6, 4, -3], "colors": ["#ffe98a", "#ffd84d"], "n": 8}]},
    )

    # ============================ CLIP 02 — SCHOOL (12-23) ============================
    # 12 At school I stuffed my bell with wool.
    sb.add_shot(
        "12", set_name="school-day", subject=HERO, shot="three_quarter", cut=True, wipe_in=True,
        azimuth=18, azimuth_to=12,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": 105, "look": [0.4, 0.9, -0.6]}},
        acts={HERO: [{"kind": "sit", "f": 2, "len": 60}, {"kind": "crouch", "f": 14, "len": 16, "n": 1}, {"kind": "expr", "f": 6, "expr": "neutral"}]},
    )
    # 13 It still went, mmph, BONG, right through lunch.
    sb.add_shot(
        "13", set_name="school-day", subject=HERO, shot="reaction_closeup",
        azimuth=-8, azimuth_to=-2,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": 80, "look": "cam"}},
        acts={HERO: [{"kind": "bell", "f": 8, "len": 12}, {"kind": "bell", "f": 30, "len": 18}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"bursts": [{"f": 34, "at": [-1.0, 1.1, -0.6], "colors": ["#fff3b0", "#ffd86b"], "n": 10}]},
        shake=[[8, 0.05], [30, 0.1], [40, 0.0]],
    )
    # 14 Pip laughed so hard he fell off the bench.
    sb.add_shot(
        "14", set_name="school-day", subject=PIP, shot="three_quarter",
        azimuth=22, azimuth_to=14,
        figs={PIP: {"at": [2.6, 0.0, 1.9], "facing": -60, "look": HERO},
              HERO: {"at": [-1.2, 0.0, -0.6], "facing": 95, "look": "cam"}},
        acts={PIP: [{"kind": "sit", "f": 0, "len": 12}, {"kind": "fallBack", "f": 12, "len": 22}, {"kind": "expr", "f": 8, "expr": "excited"}],
              HERO: [{"kind": "expr", "f": 10, "expr": "worried"}]},
        shake=[[12, 0.07], [20, 0.0]],
    )
    # 15 He called me Bell Boy all year.
    sb.add_shot(
        "15", set_name="school-day", subject=PIP, shot="low_angle",
        azimuth=6, azimuth_to=-2,
        figs={PIP: {"at": [2.6, 0.0, 1.9], "facing": 123, "look": HERO},
              HERO: {"at": [-1.2, 0.0, -0.6], "facing": 65, "look": "pip"}},
        acts={PIP: [{"kind": "point", "f": 10, "target": [-1.2, 1.0, -0.6], "len": 34}, {"kind": "expr", "f": 8, "expr": "excited"}],
              HERO: [{"kind": "expr", "f": 10, "expr": "sad"}]},
    )
    # 16 I covered my bell with both hands.
    sb.add_shot(
        "16", set_name="school-day", subject=HERO, shot="face_closeup",
        azimuth=-14, azimuth_to=-8,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": 80, "look": "cam"}},
        acts={HERO: [{"kind": "armsCrossed", "f": 8, "len": 44}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.9], [20, 0.55]]}]},
    )
    # 17 It hummed under my palms anyway.
    sb.add_shot(
        "17", set_name="school-day", subject=HERO, shot="face_closeup",
        azimuth=4, azimuth_to=10, fov=42,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": 84, "look": "cam"}},
        acts={HERO: [{"kind": "armsCrossed", "f": 0, "len": 56}, {"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.6], [12, 0.95], [24, 0.7], [36, 1.0]]}]},
    )
    # 18 Wren had tied a red ribbon on it.
    sb.add_shot(
        "18", set_name="school-day", subject=HERO, shot="reaction_closeup",
        azimuth=10, azimuth_to=4, fov=48,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": -22, "look": "cam"}},
        acts={HERO: [{"kind": "reach", "f": 8, "target": [-1.1, 0.95, -0.35], "len": 30}, {"kind": "expr", "f": 6, "expr": "sad"}]},
        raw={"glints": [{"actor": HERO, "f": 16, "mode": "tink", "at": [0, 1.0, 0.3], "color": "#ff6b6b"}]},
    )
    # 19 She said, ring it loud, little brother.
    sb.add_shot(
        "19", set_name="school-day", subject=HERO, shot="three_quarter",
        azimuth=-20, azimuth_to=-26,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": 75, "look": "cam"},
              WREN: {"at": [-4.4, 0.0, -3.2], "facing": 30, "look": HERO}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "happy"}],
              WREN: [{"kind": "wave", "f": 10, "len": 34}, {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"soulFlames": [{"actor": WREN, "color": "#ff9ecf", "offset": [0, 0.85, 0.28], "glow": [[0, 0.9]]}],
             "tags": ["exit:wren@0-end"]},
    )
    # 20 Last festival I ran away before my turn.
    sb.add_shot(
        "20", set_name="school-day", subject=HERO, shot="dutch",
        azimuth=-26, azimuth_to=-18, roll=-9, roll_to=-12,
        figs={HERO: {"walk": {"via": [[-1.2, 0.0, -0.6], [0.4, 0.0, 0.6], [2.6, 0.0, 2.2], [4.6, 0.0, 4.4]], "start": 0, "speed": 0.3}, "facing": 45, "look": "cam"}},
        acts={HERO: [{"kind": "shuffle", "f": 6, "len": 40}, {"kind": "expr", "f": 10, "expr": "sad"}]},
    )
    # 21 I thought she was angry at me.
    sb.add_shot(
        "21", set_name="school-day", subject=HERO, shot="reaction_closeup",
        azimuth=16, azimuth_to=10,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": 80, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headShake", "f": 12, "len": 26}]},
    )
    # 22 So I stopped saying her name.
    sb.add_shot(
        "22", set_name="school-day", subject=HERO, shot="three_quarter",
        azimuth=-12, azimuth_to=-18,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": 75, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": 12, "len": 44}]},
    )
    # 23 That was the mistake.
    sb.add_shot(
        "23", set_name="school-day", subject=HERO, shot="face_closeup", wipe_out=True,
        azimuth=6, azimuth_to=0,
        figs={HERO: {"at": [-1.2, 0.0, -0.6], "facing": 80, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "worried"}, {"kind": "badge", "f": 14, "len": 40, "badge": "!"}]},
        shake=[[14, 0.08], [22, 0.0]],
    )

    # ============================ CLIP 03 — THE DARE (24-35) ============================
    # 24 That morning the wall said just W.
    sb.add_shot(
        "24", set_name="square-sunset", subject=HERO, shot="high_angle", cut=True, wipe_in=True,
        elevation=48, elevation_to=42, azimuth=-4,
        figs={HERO: {"at": [1.2, 0.0, 1.4], "facing": 180, "look": [-6, 3.8, -3.0]}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"bursts": [{"f": 8, "at": [-6, 4, -3], "colors": ["#ffe98a", "#ffd84d"], "n": 8}]},
    )
    # 25 By sunset even W would go.
    sb.add_shot(
        "25", set_name="square-sunset", subject=HERO, shot="high_angle",
        elevation=44, elevation_to=38, azimuth=2,
        figs={HERO: {"at": [0.8, 0.0, 0.8], "facing": 180, "look": [-6, 3.6, -3.0]}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"blockfx": [{"from": w_from, "to": w_to, "taps": [20], "glassy": 6, "stagger": 1}]},
    )
    # 26 At noon Pip blocked the square steps.
    sb.add_shot(
        "26", set_name="square-sunset", subject=PIP, shot="low_angle",
        azimuth=8, azimuth_to=14,
        figs={PIP: {"at": [0.4, 0.0, -1.6], "facing": 8, "look": "cam"},
              HERO: {"at": [1.4, 0.0, 3.2], "facing": 180, "look": "pip"}},
        acts={PIP: [{"kind": "armsCrossed", "f": 6, "len": 50}, {"kind": "expr", "f": 8, "expr": "excited"}],
              HERO: [{"kind": "expr", "f": 8, "expr": "worried"}]},
    )
    # 27 Ring it now, Bell Boy, he said.
    sb.add_shot(
        "27", set_name="square-sunset", subject=PIP, shot="face_closeup",
        azimuth=-6, azimuth_to=2,
        figs={PIP: {"at": [0.4, 0.0, -1.6], "facing": 10, "look": "cam"},
              HERO: {"at": [1.4, 0.0, 3.2], "facing": 180, "look": "pip"}},
        acts={PIP: [{"kind": "point", "f": 8, "target": [1.4, 1.0, 3.2], "len": 32}, {"kind": "expr", "f": 6, "expr": "excited"}],
              HERO: [{"kind": "expr", "f": 10, "expr": "worried"}]},
    )
    # 28 Everyone went quiet.
    sb.add_shot(
        "28", set_name="square-sunset", subject=HERO, shot="wide",
        azimuth=-14, azimuth_to=-4, fov=58,
        figs={HERO: {"at": [1.4, 0.0, 3.2], "facing": 180, "look": "pip"},
              PIP: {"at": [0.4, 0.0, -1.6], "facing": 8, "look": "cam"},
              NPC1: {"at": [-3.2, 0.0, 2.6], "facing": -25, "look": "cam"},
              NPC2: {"at": [-1.0, 0.0, 3.6], "facing": 10, "look": "cam"},
              NPC3: {"at": [3.9, 0.0, 2.4], "facing": -30, "look": "cam"},
              NPC4: {"at": [-5.4, 0.0, 4.6], "facing": -40, "look": "cam"}},
        acts={NPC1: [{"kind": "armsCrossed", "f": 8, "len": 46}],
              NPC2: [{"kind": "armsCrossed", "f": 10, "len": 44}],
              NPC3: [{"kind": "armsCrossed", "f": 8, "len": 46}],
              NPC4: [{"kind": "armsCrossed", "f": 12, "len": 42}],
              PIP: [{"kind": "armsCrossed", "f": 6, "len": 50}],
              HERO: [{"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"soulFlames": [
            {"actor": NPC1, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.35]]},
            {"actor": NPC2, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.35]]},
            {"actor": NPC3, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.35]]},
            {"actor": NPC4, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.35]]},
        ]},
    )
    # 29 Pip snatched my wool and threw it in a puddle.
    sb.add_shot(
        "29", set_name="square-sunset", subject=PIP, shot="over_shoulder",
        azimuth=24, azimuth_to=16,
        figs={PIP: {"at": [1.9, 0.0, 1.2], "facing": -125, "look": HERO},
              HERO: {"at": [1.2, 0.0, 3.4], "facing": -65, "look": "pip"}},
        acts={PIP: [{"kind": "tap", "f": 8, "target": [1.2, 1.0, 3.4], "len": 10},
                    {"kind": "throw", "f": 22, "len": 16},
                    {"kind": "expr", "f": 6, "expr": "excited"}],
              HERO: [{"kind": "expr", "f": 12, "expr": "shock"}]},
        raw={"bursts": [{"f": 34, "at": [2.5, 0.15, 5.5], "colors": ["#8ecbff", "#ffffff", "#4a90d9"], "n": 14, "speed": 2.6}],
             "items": [{"item": "paper", "from": [1.9, 1.6, 1.6], "land": [2.5, 0.1, 5.3], "f": 22, "dur": 12}]},
    )
    # 30 My bell started ringing itself.
    sb.add_shot(
        "30", set_name="square-sunset", subject=HERO, shot="face_closeup",
        azimuth=-10, azimuth_to=-4,
        figs={HERO: {"at": [1.2, 0.0, 3.4], "facing": -170, "look": "cam"}},
        acts={HERO: [{"kind": "bell", "f": 6, "len": 16}, {"kind": "bell", "f": 26, "len": 16}, {"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.75], [6, 1.0], [16, 0.8], [26, 1.0]]}]},
        shake=[[6, 0.07], [14, 0.0], [26, 0.07], [34, 0.0]],
    )
    # 31 Dong. Dong. Dong.
    sb.add_shot(
        "31", set_name="square-sunset", subject=HERO, shot="wide",
        azimuth=-18, azimuth_to=-24, fov=58,
        figs={HERO: {"at": [1.2, 0.0, 3.4], "facing": -168, "look": [0, 3.8, -3.0]},
              PIP: {"at": [0.8, 0.0, -0.6], "facing": -10, "look": HERO}},
        acts={HERO: [{"kind": "bell", "f": 4, "len": 10}, {"kind": "bell", "f": 18, "len": 10}, {"kind": "bell", "f": 32, "len": 10}, {"kind": "expr", "f": 4, "expr": "shock"}],
              PIP: [{"kind": "expr", "f": 12, "expr": "worried"}]},
        shake=[[4, 0.09], [10, 0.0], [18, 0.09], [24, 0.0], [32, 0.09], [38, 0.0]],
    )
    # 32 The W flickered on the wall.
    sb.add_shot(
        "32", set_name="square-sunset", subject=HERO, shot="high_angle",
        elevation=46, elevation_to=40, azimuth=-2,
        figs={HERO: {"at": [1.6, 0.0, 1.6], "facing": 178, "look": [-6, 3.6, -3.0]}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={"blockfx": [{"from": w_from, "to": w_to, "taps": [8, 20, 32], "glassy": 9, "stagger": 2}]},
    )
    # 33 My stomach dropped through the stones.
    sb.add_shot(
        "33", set_name="square-sunset", subject=HERO, shot="reaction_closeup",
        azimuth=12, azimuth_to=6,
        figs={HERO: {"at": [1.4, 0.0, 2.6], "facing": -176, "look": "cam"}},
        acts={HERO: [{"kind": "fallBack", "f": 10, "len": 18}, {"kind": "expr", "f": 6, "expr": "shock"}]},
        shake=[[10, 0.12], [18, 0.0]],
    )
    # 34 I looked back at the wall, the houses, every silent bell.
    sb.add_shot(
        "34", set_name="square-sunset", subject=HERO, shot="wide",
        azimuth=24, azimuth_to=34, fov=56,
        figs={HERO: {"at": [2.2, 0.0, 4.0], "facing": -155, "look": [-9, 3.4, -3.5]},
              NPC1: {"at": [-3.2, 0.0, 2.6], "facing": -30, "look": [0, 4, -3.5]},
              NPC3: {"at": [4.1, 0.0, 2.4], "facing": -140, "look": [0, 4, -3.5]},
              NPC4: {"at": [-5.4, 0.0, 4.6], "facing": -30, "look": [0, 4, -3.5]}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "worried"}],
              NPC1: [{"kind": "headDrop", "f": 14, "len": 30}],
              NPC3: [{"kind": "headDrop", "f": 18, "len": 28}],
              NPC4: [{"kind": "headDrop", "f": 10, "len": 34}]},
        raw={"soulFlames": [
            {"actor": NPC1, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.3]]},
            {"actor": NPC3, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.3]]},
            {"actor": NPC4, "color": "#9aa3ad", "offset": [0, 0.95, 0.3], "glow": [[0, 0.3]]},
        ]},
    )
    # 35 Then I ran to the bell tower.
    sb.add_shot(
        "35", set_name="square-sunset", subject=HERO, shot="lead_front", wipe_out=True,
        azimuth=-12, azimuth_to=10, fov=54,
        figs={HERO: {"walk": {"via": [[1.6, 0.0, 3.6], [0.2, 0.0, 1.6], [-1.2, 0.0, -1.0], [-1.8, 0.0, -4.2]], "start": 0, "speed": 0.34}, "facing": -170, "look": "cam"}},
        acts={HERO: [{"kind": "panicJump", "f": 6, "len": 20}, {"kind": "expr", "f": 4, "expr": "worried"}]},
    )

    # ============================ CLIP 04 — THE TOWER (36-47) ============================
    # 36 The keeper was humming his wordless tune.
    sb.add_shot(
        "36", set_name="tower-sunset", subject=KEEPER, shot="over_shoulder", cut=True, wipe_in=True,
        azimuth=-28, azimuth_to=-20,
        figs={KEEPER: {"at": [-0.8, 0.0, -2.2], "facing": 165, "look": [0, 8.6, -2.0]},
              HERO: {"at": [0.6, 0.0, 2.6], "facing": 178, "look": "keeper"}},
        acts={KEEPER: [{"kind": "handsBehindBack", "f": 8, "len": 60}, {"kind": "expr", "f": 6, "expr": "neutral"}],
              HERO: [{"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"glints": [{"actor": KEEPER, "f": 14, "mode": "tink", "at": [0, 2.0, 0], "color": "#ffd86b"},
                        {"actor": KEEPER, "f": 26, "mode": "tink", "at": [0, 2.2, 0], "color": "#ffd86b"}]},
    )
    # 37 Four notes. Again and again.
    sb.add_shot(
        "37", set_name="tower-sunset", subject=KEEPER, shot="face_closeup",
        azimuth=10, azimuth_to=16,
        figs={KEEPER: {"at": [-0.8, 0.0, -2.2], "facing": 170, "look": "cam"}},
        acts={KEEPER: [{"kind": "talk", "f": 4, "len": 14}, {"kind": "talk", "f": 22, "len": 14}, {"kind": "expr", "f": 6, "expr": "neutral"}]},
        raw={"glints": [{"actor": KEEPER, "f": 8, "mode": "tink", "at": [0, 2.1, 0], "color": "#ffd86b"}]},
    )
    # 38 I grabbed the rope instead of the wool.
    sb.add_shot(
        "38", set_name="tower-sunset", subject=HERO, shot="three_quarter",
        azimuth=16, azimuth_to=20,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -152, "look": [1.0, 4.4, -1.0]},
              KEEPER: {"at": [-1.6, 0.0, -2.6], "facing": 120, "look": HERO}},
        acts={HERO: [{"kind": "reach", "f": 8, "target": [1.0, 3.6, -1.0], "len": 26}, {"kind": "expr", "f": 6, "expr": "neutral"}],
              KEEPER: [{"kind": "expr", "f": 10, "expr": "neutral"}]},
    )
    # 39 I held Wren's ribbon tight.
    sb.add_shot(
        "39", set_name="tower-sunset", subject=HERO, shot="face_closeup",
        azimuth=-8, azimuth_to=-2, fov=40,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -152, "look": "cam"}},
        acts={HERO: [{"kind": "armsCrossed", "f": 6, "len": 40}, {"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"glints": [{"actor": HERO, "f": 12, "mode": "tink", "at": [0, 1.0, 0.3], "color": "#ff6b6b"}]},
    )
    # 40 I took one deep breath.
    sb.add_shot(
        "40", set_name="tower-sunset", subject=HERO, shot="reaction_closeup",
        azimuth=12, azimuth_to=8,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -150, "look": "cam"}},
        acts={HERO: [{"kind": "sigh", "f": 8, "len": 34}, {"kind": "expr", "f": 6, "expr": "neutral"}]},
    )
    # 41 I pulled.
    sb.add_shot(
        "41", set_name="tower-sunset", subject=HERO, shot="three_quarter",
        azimuth=-14, azimuth_to=-6,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -152, "look": [1.0, 3.2, -1.0]}},
        acts={HERO: [{"kind": "reach", "f": 6, "target": [1.0, 3.0, -1.0], "len": 18},
                     {"kind": "crouch", "f": 24, "len": 20, "n": 1},
                     {"kind": "expr", "f": 6, "expr": "neutral"}]},
        shake=[[24, 0.09], [30, 0.0]],
    )
    # 42 The bell rang once, clear and loud.
    sb.add_shot(
        "42", set_name="tower-sunset", subject=HERO, shot="dolly_zoom", wipe_out=True,
        azimuth=8, azimuth_to=-4, fov=52, fov_to=38,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": 176, "look": [0, 9.0, -2.0]}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "shock"}]},
        raw={"bells": [{"at": [0, 9, -2], "facing": "north", "attach": "ceiling", "rings": [10], "wave": "both", "radius": 9}],
             "bursts": [{"f": 10, "at": [0, 9.0, -2.0], "colors": ["#fff6c0", "#ffd84d", "#ffffff"], "n": 16}],
             "soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.9], [10, 1.0]]}]},
        shake=[[10, 0.14], [18, 0.0]],
    )
    # 43 Below, Pip was staring up at the wall.
    sb.add_shot(
        "43", set_name="square-sunset", subject=PIP, shot="high_angle", wipe_in=True,
        elevation=38, elevation_to=30, azimuth=10,
        figs={PIP: {"at": [2.2, 0.0, -0.4], "facing": 170, "look": [-6, 4.2, -3.0]},
              NPC2: {"at": [-1.0, 0.0, 3.2], "facing": 175, "look": [-6, 4.2, -3.0]}},
        acts={PIP: [{"kind": "doubleTake", "f": 8, "len": 26}, {"kind": "expr", "f": 6, "expr": "shock"}],
              NPC2: [{"kind": "expr", "f": 10, "expr": "worried"}]},
    )
    # 44 The W stopped flickering.
    sb.add_shot(
        "44", set_name="square-sunset", subject=PIP, shot="high_angle", wipe_out=True,
        elevation=44, elevation_to=38, azimuth=-2,
        figs={PIP: {"at": [2.4, 0.0, 0.8], "facing": 176, "look": [-6, 3.8, -3.0]}},
        acts={PIP: [{"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"bursts": [{"f": 10, "at": [-6, 4, -3], "colors": ["#ffe98a", "#fff6c0"], "n": 7},
                        {"f": 28, "at": [-6, 4, -3], "colors": ["#ffe98a", "#fff6c0"], "n": 7}]},
    )
    # 45 But one ring was not enough.
    sb.add_shot(
        "45", set_name="tower-sunset", subject=HERO, shot="three_quarter", wipe_in=True,
        azimuth=-18, azimuth_to=-12,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -156, "look": "keeper"},
              KEEPER: {"at": [-1.6, 0.0, -2.6], "facing": 152, "look": HERO}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "worried"}],
              KEEPER: [{"kind": "expr", "f": 8, "expr": "neutral"}]},
    )
    # 46 The keeper said, bells need a name.
    sb.add_shot(
        "46", set_name="tower-sunset", subject=KEEPER, shot="over_shoulder",
        azimuth=-24, azimuth_to=-16,
        figs={KEEPER: {"at": [-1.6, 0.0, -2.6], "facing": 152, "look": HERO},
              HERO: {"at": [0.2, 0.0, 0.4], "facing": -156, "look": "keeper"}},
        acts={KEEPER: [{"kind": "talk", "f": 6, "len": 44}, {"kind": "expr", "f": 6, "expr": "neutral"}],
              HERO: [{"kind": "expr", "f": 8, "expr": "worried"}]},
    )
    # 47 And a story nobody else knows.
    sb.add_shot(
        "47", set_name="tower-sunset", subject=HERO, shot="reaction_closeup",
        azimuth=14, azimuth_to=8,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -156, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "worried"}, {"kind": "badge", "f": 12, "len": 44, "badge": "?"}]},
    )

    # ============================ CLIP 05 — THE CONFESSION (48-60) ============================
    # 48 I didn't ring it last year.
    sb.add_shot(
        "48", set_name="tower-sunset", subject=HERO, shot="reaction_closeup",
        azimuth=-6, azimuth_to=-12,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -156, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headShake", "f": 10, "len": 30}]},
    )
    # 49 I was scared to say her name.
    sb.add_shot(
        "49", set_name="tower-sunset", subject=HERO, shot="face_closeup",
        azimuth=8, azimuth_to=2,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -152, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": 10, "len": 40}]},
    )
    # 50 I thought saying it would make her gone.
    sb.add_shot(
        "50", set_name="tower-sunset", subject=HERO, shot="reaction_closeup",
        azimuth=-14, azimuth_to=-8,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -154, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "sigh", "f": 10, "len": 36}]},
    )
    # 51 The keeper stopped humming.
    sb.add_shot(
        "51", set_name="tower-sunset", subject=KEEPER, shot="over_shoulder",
        azimuth=-26, azimuth_to=-22,
        figs={KEEPER: {"at": [-1.6, 0.0, -2.6], "facing": 150, "look": "cam"},
              HERO: {"at": [0.2, 0.0, 0.4], "facing": -156, "look": "keeper"}},
        acts={KEEPER: [{"kind": "handsBehindBack", "f": 0, "len": 56}, {"kind": "expr", "f": 6, "expr": "neutral"}]},
        raw={"tags": ["music:none@0-end"]},
    )
    # 52 Then he hummed Wren's lullaby.
    sb.add_shot(
        "52", set_name="tower-sunset", subject=KEEPER, shot="three_quarter",
        azimuth=18, azimuth_to=24,
        figs={KEEPER: {"at": [-1.6, 0.0, -2.6], "facing": 150, "look": HERO},
              HERO: {"at": [0.2, 0.0, 0.4], "facing": -158, "look": "keeper"}},
        acts={KEEPER: [{"kind": "talk", "f": 6, "len": 12}, {"kind": "talk", "f": 20, "len": 12}, {"kind": "talk", "f": 34, "len": 12}, {"kind": "expr", "f": 6, "expr": "sad"}],
              HERO: [{"kind": "expr", "f": 10, "expr": "sad"}]},
        raw={"glints": [{"actor": KEEPER, "f": 8, "mode": "tink", "at": [0, 2.0, 0.2], "color": "#ffb3c8"},
                        {"actor": KEEPER, "f": 22, "mode": "tink", "at": [0, 2.2, 0.2], "color": "#ffb3c8"},
                        {"actor": KEEPER, "f": 36, "mode": "tink", "at": [0, 2.1, 0.2], "color": "#ffb3c8"}]},
    )
    # 53 The one she sang when storms shook the roof.
    sb.add_shot(
        "53", set_name="tower-sunset", subject=HERO, shot="face_closeup",
        azimuth=-4, azimuth_to=-10,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -152, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": 14, "len": 40}]},
    )
    # 54 I cried like a baby in that tower.
    sb.add_shot(
        "54", set_name="tower-sunset", subject=KEEPER, shot="wide",
        azimuth=-30, azimuth_to=-36, fov=52,
        figs={KEEPER: {"at": [-1.7, 0.0, -2.7], "facing": 148, "look": "cam"},
              HERO: {"at": [0.3, 0.0, 0.5], "facing": 200, "look": "keeper"}},
        acts={HERO: [{"kind": "headGrab", "f": 6, "len": 52}, {"kind": "expr", "f": 4, "expr": "sad"}],
              KEEPER: [{"kind": "armsCrossed", "f": 10, "len": 46}, {"kind": "expr", "f": 8, "expr": "sad"}]},
    )
    # 55 Then I remembered the slime.
    sb.add_shot(
        "55", set_name="tower-sunset", subject=HERO, shot="reaction_closeup",
        azimuth=10, azimuth_to=4,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -152, "look": "cam"}},
        acts={HERO: [{"kind": "idea", "f": 12, "len": 28}, {"kind": "expr", "f": 18, "expr": "happy"}]},
    )
    # 56 Wren hid a slime in my lunchbox for a week. (flashback)
    sb.add_shot(
        "56", set_name="tower-sunset", subject=WREN, shot="three_quarter",
        azimuth=-24, azimuth_to=-30,
        figs={WREN: {"at": [1.6, 0.0, -0.8], "facing": 74, "look": HERO},
              HERO: {"at": [-1.4, 0.0, 0.4], "facing": 120, "look": "wren"}},
        acts={WREN: [{"kind": "place", "f": 10, "target": [-1.2, 1.05, 0.0], "len": 18},
                     {"kind": "expr", "f": 6, "expr": "excited"}],
              HERO: [{"kind": "sit", "f": 0, "len": 60}, {"kind": "expr", "f": 12, "expr": "worried"}]},
        raw={"tags": ["exit:wren@0-end"]},
    )
    # 57 Every day it went squelch.
    sb.add_shot(
        "57", set_name="tower-sunset", subject=WREN, shot="reaction_closeup",
        azimuth=16, azimuth_to=10,
        figs={WREN: {"at": [1.6, 0.0, -0.8], "facing": -30, "look": HERO},
              HERO: {"at": [-1.4, 0.0, 0.4], "facing": 118, "look": "wren"}},
        acts={WREN: [{"kind": "expr", "f": 6, "expr": "excited"}, {"kind": "pump", "f": 12, "len": 26}],
              HERO: [{"kind": "expr", "f": 8, "expr": "worried"}]},
    )
    # 58 She laughed until her ribs hurt.
    sb.add_shot(
        "58", set_name="tower-sunset", subject=WREN, shot="three_quarter",
        azimuth=-16, azimuth_to=-8,
        figs={WREN: {"at": [1.6, 0.0, -0.8], "facing": -28, "look": HERO},
              HERO: {"at": [-1.4, 0.0, 0.4], "facing": 122, "look": "wren"}},
        acts={WREN: [{"kind": "armsCrossed", "f": 6, "len": 40}, {"kind": "expr", "f": 6, "expr": "excited"}, {"kind": "bounce", "f": 10, "len": 30}],
              HERO: [{"kind": "expr", "f": 10, "expr": "happy"}]},
    )
    # 59 That was my story.
    sb.add_shot(
        "59", set_name="tower-sunset", subject=HERO, shot="face_closeup",
        azimuth=6, azimuth_to=12,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -154, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "nod", "f": 12, "n": 2}]},
        raw={"glints": [{"actor": HERO, "f": 10, "mode": "tink", "at": [0, 1.6, 0.2], "color": "#ffd86b"}],
             "tags": ["exit:wren@0-end"]},
    )
    # 60 And I said it out loud.
    sb.add_shot(
        "60", set_name="tower-sunset", subject=HERO, shot="three_quarter",
        azimuth=-20, azimuth_to=-14,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -158, "look": "cam"},
              KEEPER: {"at": [-1.6, 0.0, -2.6], "facing": 148, "look": HERO}},
        acts={HERO: [{"kind": "talk", "f": 4, "len": 50}, {"kind": "expr", "f": 4, "expr": "happy"}],
              KEEPER: [{"kind": "expr", "f": 12, "expr": "happy"}]},
    )

    # ============================ CLIP 06 — THE PAYOFF (61-73) ============================
    # 61 I rang the bell again.
    sb.add_shot(
        "61", set_name="tower-sunset", subject=HERO, shot="three_quarter",
        azimuth=-14, azimuth_to=-6,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -152, "look": [1.0, 3.4, -1.0]},
              KEEPER: {"at": [-1.6, 0.0, -2.6], "facing": 150, "look": HERO}},
        acts={HERO: [{"kind": "reach", "f": 8, "target": [1.0, 3.2, -1.0], "len": 16},
                     {"kind": "crouch", "f": 26, "len": 18, "n": 1},
                     {"kind": "expr", "f": 6, "expr": "happy"}],
              KEEPER: [{"kind": "expr", "f": 10, "expr": "happy"}]},
        raw={"bells": [{"at": [0, 9, -2], "facing": "north", "attach": "ceiling", "rings": [26], "wave": "both", "radius": 10}],
             "bursts": [{"f": 26, "at": [0, 9.0, -2.0], "colors": ["#fff6c0", "#ffd84d", "#ffffff"], "n": 18}]},
        shake=[[26, 0.13], [34, 0.0]],
    )
    # 62 I said, Wren.
    sb.add_shot(
        "62", set_name="tower-sunset", subject=HERO, shot="face_closeup", wipe_out=True,
        azimuth=4, azimuth_to=10,
        figs={HERO: {"at": [0.2, 0.0, 0.4], "facing": -152, "look": "cam"}},
        acts={HERO: [{"kind": "talk", "f": 4, "len": 34}, {"kind": "expr", "f": 2, "expr": "happy"}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 1.0]]}],
             "glints": [{"actor": HERO, "f": 12, "mode": "tink", "at": [0, 1.7, 0.2], "color": "#fff6c0"}]},
    )
    # 63 The whole town hummed her lullaby.
    sb.add_shot(
        "63", set_name="square-sunset", subject=HERO, shot="wide", wipe_in=True,
        azimuth=-16, azimuth_to=-6, fov=58,
        figs={HERO: {"at": [1.2, 0.0, 3.2], "facing": -170, "look": "cam"},
              PIP: {"at": [0.8, 0.0, -0.4], "facing": 10, "look": "cam"},
              NPC1: {"at": [-3.2, 0.0, 2.4], "facing": -15, "look": "cam"},
              NPC2: {"at": [-1.0, 0.0, 3.6], "facing": 5, "look": "cam"},
              NPC3: {"at": [4.1, 0.0, 2.2], "facing": -30, "look": "cam"},
              NPC4: {"at": [-5.4, 0.0, 4.6], "facing": -35, "look": "cam"}},
        acts={HERO: [{"kind": "talk", "f": 4, "len": 30}, {"kind": "expr", "f": 4, "expr": "happy"}],
              PIP: [{"kind": "talk", "f": 18, "len": 22}, {"kind": "expr", "f": 14, "expr": "happy"}],
              NPC1: [{"kind": "talk", "f": 10, "len": 24}, {"kind": "expr", "f": 10, "expr": "happy"}],
              NPC2: [{"kind": "talk", "f": 22, "len": 20}, {"kind": "expr", "f": 12, "expr": "happy"}],
              NPC3: [{"kind": "talk", "f": 14, "len": 22}, {"kind": "expr", "f": 10, "expr": "happy"}],
              NPC4: [{"kind": "talk", "f": 26, "len": 18}, {"kind": "expr", "f": 14, "expr": "happy"}]},
    )
    # 64 The letters lit up gold, one by one. (R E N waves back on)
    relight = []
    for i, cell in enumerate(ren_cells):
        relight.append([cell[0], cell[1], cell[2], round(6 + i * 1.5, 2)])
    sb.add_shot(
        "64", set_name="square-sunset", subject=HERO, shot="high_angle",
        elevation=40, elevation_to=34, azimuth=2,
        figs={HERO: {"at": [1.4, 0.0, 1.2], "facing": 179, "look": [-5, 3.8, -3.0]}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"waves": [{"from": "air", "to": "square-sunset", "cells": relight}],
             "bursts": [
                 {"f": 14, "at": [-3.5, 4.0, -3.0], "colors": ["#ffe98a", "#ffd84d"], "n": 8},
                 {"f": 26, "at": [0.5, 4.0, -3.0], "colors": ["#ffe98a", "#ffd84d"], "n": 8},
                 {"f": 38, "at": [4.0, 4.0, -3.0], "colors": ["#ffe98a", "#ffd84d"], "n": 8},
             ]},
    )
    # 65 Wren was back on the wall.
    sb.add_shot(
        "65", set_name="square-sunset", subject=HERO, shot="wide",
        azimuth=-10, azimuth_to=2, fov=52,
        figs={HERO: {"at": [0.6, 0.0, 2.6], "facing": 178, "look": [0, 3.8, -3.0]}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "armsUp", "f": 10, "len": 40}]},
        raw={"bursts": [{"f": 8, "at": [-3.5, 4.0, -3.0], "colors": ["#ffe98a", "#fff6c0", "#ffd84d"], "n": 12},
                        {"f": 8, "at": [0.5, 4.0, -3.0], "colors": ["#ffe98a", "#fff6c0", "#ffd84d"], "n": 12},
                        {"f": 8, "at": [4.0, 4.0, -3.0], "colors": ["#ffe98a", "#fff6c0", "#ffd84d"], "n": 12}]},
        shake=[[8, 0.1], [16, 0.0]],
    )
    # 66 Pip whispered her name too.
    sb.add_shot(
        "66", set_name="square-sunset", subject=PIP, shot="face_closeup",
        azimuth=-12, azimuth_to=-6,
        figs={PIP: {"at": [1.6, 0.0, 0.6], "facing": -160, "look": "cam"}},
        acts={PIP: [{"kind": "talk", "f": 10, "len": 18}, {"kind": "expr", "f": 8, "expr": "sad"}]},
    )
    # 67 Just once, but he said it.
    sb.add_shot(
        "67", set_name="square-sunset", subject=PIP, shot="reaction_closeup",
        azimuth=14, azimuth_to=8,
        figs={PIP: {"at": [1.6, 0.0, 0.6], "facing": -158, "look": "cam"}},
        acts={PIP: [{"kind": "nod", "f": 8, "n": 1}, {"kind": "expr", "f": 10, "expr": "happy"}]},
    )
    # 68 I put my wool earplugs on Pip's head.
    sb.add_shot(
        "68", set_name="square-sunset", subject=PIP, shot="three_quarter",
        azimuth=20, azimuth_to=14,
        figs={PIP: {"at": [1.6, 0.0, 0.6], "facing": -140, "look": "cam"},
              HERO: {"at": [0.6, 0.0, 2.0], "facing": -144, "look": "pip"}},
        acts={HERO: [{"kind": "reach", "f": 8, "target": [1.6, 1.62, 0.6], "len": 20}, {"kind": "expr", "f": 6, "expr": "happy"}],
              PIP: [{"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "footTest", "f": 20, "len": 18}]},
    )
    # 69 He grinned, because now the ringing was happy.
    sb.add_shot(
        "69", set_name="square-sunset", subject=PIP, shot="reaction_closeup", wipe_out=True,
        azimuth=-8, azimuth_to=-2,
        figs={PIP: {"at": [1.6, 0.0, 0.6], "facing": -155, "look": "cam"}},
        acts={PIP: [{"kind": "expr", "f": 4, "expr": "excited"}, {"kind": "bounce", "f": 10, "len": 30}]},
        raw={"soulFlames": [{"actor": PIP, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.5], [12, 0.9]]}]},
    )
    # 70 Every morning I ring my bell at my door.
    sb.add_shot(
        "70", set_name="wall-day", subject=HERO, shot="three_quarter", wipe_in=True,
        azimuth=16, azimuth_to=10,
        figs={HERO: {"at": [13.5, 0.0, 5.3], "facing": 8, "look": "cam"}},
        acts={HERO: [{"kind": "bell", "f": 10, "len": 16}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.85]]}],
             "light": {"sunI": 0.75, "sun": "#ffc98a", "sky": "#ffdba8", "fog": "#ffdfb0", "fogNear": 30, "fogFar": 96, "keys": [[0, 0.15], [14, 1.0]]}},
    )
    # 71 In this town, the kid who loved them most —
    sb.add_shot(
        "71", set_name="wall-day", subject=HERO, shot="three_quarter",
        azimuth=-14, azimuth_to=-8,
        figs={HERO: {"at": [13.5, 0.0, 5.3], "facing": 6, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "neutral"}, {"kind": "lookUp", "f": 14, "len": 24}]},
        raw={"light": {"sunI": 0.75, "sun": "#ffc98a", "sky": "#ffdba8", "fog": "#ffdfb0", "fogNear": 30, "fogFar": 96}},
    )
    # 72 gets to keep them here.
    sb.add_shot(
        "72", set_name="wall-day", subject=HERO, shot="reaction_closeup",
        azimuth=8, azimuth_to=14,
        figs={HERO: {"at": [13.5, 0.0, 5.3], "facing": 4, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "nod", "f": 10, "n": 2}]},
        raw={"light": {"sunI": 0.75, "sun": "#ffc98a", "sky": "#ffdba8", "fog": "#ffdfb0", "fogNear": 30, "fogFar": 96}},
    )
    # 73 Subscribe if you'd ring a bell too.
    sb.add_shot(
        "73", set_name="wall-day", subject=HERO, shot="wide",
        azimuth=-10, azimuth_to=4, fov=54,
        figs={HERO: {"at": [13.5, 0.0, 5.1], "facing": 4, "look": "cam"}},
        acts={HERO: [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "wave", "f": 16, "len": 44}]},
        raw={"soulFlames": [{"actor": HERO, "color": "#ffd86b", "offset": [0, 0.95, 0.3], "glow": [[0, 0.9]]}],
             "light": {"sunI": 0.75, "sun": "#ffc98a", "sky": "#ffdba8", "fog": "#ffdfb0", "fogNear": 30, "fogFar": 96},
             "bursts": [{"f": 18, "at": [13.5, 1.5, 5.2], "colors": ["#ffd86b", "#fff6c0", "#ffffff"], "n": 14}]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
