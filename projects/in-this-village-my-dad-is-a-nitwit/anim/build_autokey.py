#!/usr/bin/env python3
"""Shot choreography builder for `in-this-village-my-dad-is-a-nitwit` (edit shots, acts, and FX freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town")

    # ============================ CLIP 01-HOOK: VILLAGE SQUARE (scene-a) ============================
    # 01 HOOK: WIDE establishing — village square at night, dad standing alone near the well, villagers around
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="dad",
        shot="wide",
        elevation=14, elevation_to=10, fov=56, fov_to=52,
        card="Purpose=Establish village square & dad isolated | Size=Wide | Angle=High looking down at square",
        figs={
            "dad": {"at": [0.0, 0.0, 3.0], "facing": -90, "look": "cam"},
            "eld1": {"at": [-5.0, 0.0, 4.0], "facing": 90},
            "npc1": {"at": [5.0, 0.0, 4.0], "facing": -90},
            "girl": {"at": [-3.0, 0.0, 5.0], "facing": 0},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "sad"}],
            "girl": [{"kind": "expr", "f": 8, "expr": "happy"}],
        },
    )

    # 02: THREE_QUARTER — dad mocked by kids, dad at left, kids laughing right
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="dad",
        shot="three_quarter",
        azimuth=20, azimuth_to=10,
        card="Purpose=Dad humiliated by village kids | Size=MS 3/4 | Continuity=dad left, kids right laughing",
        figs={
            "dad": {"walk": {"via": [[0.0, 0.0, 3.0], [-8.0, 0.0, 3.0]], "start": 0, "speed": 0.14}, "facing": 30, "look": "cam"},
            "girl": {"walk": {"via": [[-3.0, 0.0, 5.0], [0.0, 0.0, 4.0]], "start": 0, "speed": 0.14}, "facing": -120, "look": "dad"},
            "npc1": {"walk": {"via": [[5.0, 0.0, 4.0], [-4.0, 0.0, 5.0]], "start": 0, "speed": 0.18}, "facing": -120, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 6, "expr": "worried"}, {"kind": "headDrop", "f": 20, "len": 16}],
            "girl": [{"kind": "expr", "f": 4, "expr": "excited"}],
        },
    )

    # 03: WIDE — farmer and blacksmith working hard, dad stands aside unable to help
    # Narration: "Farmers grew the food, and the blacksmith made the tools. But my dad, people said, could not do a single useful thing."
    sb.add_shot(
        "03",
        set_name="scene-a",
        subject="dad",
        shot="wide",
        elevation=10, elevation_to=8, fov=56, fov_to=52,
        card="Purpose=Farmer and blacksmith working, dad stands aside useless | Size=Wide | Contrast useful vs dad",
        figs={
            "dad": {"at": [0.0, 0.0, 4.0], "facing": -90, "look": "cam"},
            "eld2": {"at": [-4.0, 0.0, 2.0], "facing": 90, "look": "cam"},
            "friend": {"at": [4.0, 0.0, 2.0], "facing": -90, "look": "cam"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": 20, "len": 16}],
            "eld2": [{"kind": "mine", "f": 4, "target": [-4.0, 1.0, 1.0], "len": 30}],
            "friend": [{"kind": "mine", "f": 8, "target": [4.0, 1.0, 1.0], "len": 30}],
        },
        props=[{"id": "dad-pick", "item": "iron_pickaxe", "heldBy": "dad"}],
    )

    # 04: FACE_CLOSEUP — dad's face, "could not do a single useful thing"
    sb.add_shot(
        "04",
        set_name="scene-a",
        subject="dad",
        shot="face_closeup",
        azimuth=8, azimuth_to=-8, fov=44, fov_to=38,
        card="Purpose=Dad's inner shame | Size=MCU | Angle=3/4 eye-level",
        figs={
            "dad": {"at": [0.0, 0.0, 3.0], "facing": 0, "look": "cam"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headShake", "f": 24, "len": 18}],
        },
    )

    # 05: OVER_SHOULDER — kids laughing behind dad's back
    sb.add_shot(
        "05",
        set_name="scene-a",
        subject="dad",
        shot="over_shoulder",
        azimuth=-16, azimuth_to=-8, fov=46, fov_to=40,
        card="Purpose=Kids mocking dad behind his back | Size=OTS | Continuity=dad foreground, kids background laughing",
        figs={
            "dad": {"at": [-8.0, 0.0, 3.0], "facing": 150, "look": "cam"},
            "girl": {"at": [-4.0, 0.0, 5.0], "facing": -150, "look": "dad"},
            "npc2": {"at": [-5.0, 0.0, 6.0], "facing": -150, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 6, "expr": "worried"}],
            "girl": [{"kind": "expr", "f": 4, "expr": "excited"}],
            "npc2": [{"kind": "expr", "f": 10, "expr": "excited"}],
        },
    )

    # 06: THREE_QUARTER — dad returns home with arms full of old lanterns, hero enters
    sb.add_shot(
        "06",
        set_name="scene-a",
        subject="dad",
        shot="three_quarter",
        azimuth=10, azimuth_to=4, fov=46, fov_to=40,
        card="Purpose=Dad returns with lanterns — first hint of his secret work | Size=MS 3/4",
        figs={
            "dad": {"at": [4.0, 0.0, 3.0], "facing": -150, "look": "hero"},
            "hero": {"at": [1.0, 0.0, 4.0], "facing": 150, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "carry", "f": 4, "len": 30}, {"kind": "expr", "f": 20, "expr": "neutral"}],
            "hero": [{"kind": "expr", "f": 10, "expr": "shock"}],
        },
    )

    # 07: TWO_SHOT — silent exchange, dad tells nothing, hero says nothing
    sb.add_shot(
        "07",
        set_name="scene-a",
        subject="two:dad,hero",
        shot="two_shot",
        fov=46, fov_to=42,
        min_d=6.5,
        card="Purpose=Silent bond between dad and hero | Size=Two-shot | Emotion=quiet understanding",
        figs={
            "dad": {"at": [0.0, 0.0, 4.0], "facing": -120, "look": "hero"},
            "hero": {"at": [-2.0, 0.0, 3.5], "facing": 120, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "headShake", "f": 6, "len": 16}, {"kind": "expr", "f": 18, "expr": "neutral"}],
            "hero": [{"kind": "nod", "f": 20, "len": 12}, {"kind": "expr", "f": 30, "expr": "worried"}],
        },
    )

    # 08: TRACK — dad walks away into the dark, hero follows (walk via)
    sb.add_shot(
        "08",
        set_name="scene-a",
        subject="dad",
        shot="track",
        azimuth=20, azimuth_to=10, fov=50, fov_to=44,
        card="Purpose=Hero follows dad into the night | Size=Tracking | Continuity=dad leading, hero behind",
        figs={
            "dad": {"walk": {"via": [[-10.0, 0.0, 5.0], [-12.0, 0.0, 6.0]], "start": 0, "speed": 0.10}, "facing": -135, "look": "cam"},
            "hero": {"walk": {"via": [[-6.0, 0.0, 6.0], [-8.0, 0.0, 7.0]], "start": 4, "speed": 0.10}, "facing": -135, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "neutral"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        raw={"tags": ["exit:dad@0-end", "exit:hero@0-end"]},
    )

    # ============================ SCENE B: MINE SHAFT EXTERIOR (scene-b) ============================
    # 09 CUT: WIDE establishing — abandoned mine shaft at village edge, dad leading hero there
    sb.add_shot(
        "09",
        set_name="scene-b",
        cut=True,
        wipe_in=True,
        wipe_az_in=92,
        subject="dad",
        shot="wide",
        elevation=12, elevation_to=8, fov=56, fov_to=52,
        card="Purpose=Establish mine shaft exterior — dad's secret project | Size=Wide | Angle=High",
        figs={
            "dad": {"at": [0.0, 0.0, -5.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "wave", "f": 10, "len": 20}, {"kind": "expr", "f": 24, "expr": "neutral"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "shock"}],
        },
    )

    # 10: THREE_QUARTER — dad at the shaft, working (not wandering, fixing it)
    sb.add_shot(
        "10",
        set_name="scene-b",
        subject="dad",
        shot="three_quarter",
        azimuth=18, azimuth_to=8,
        card="Purpose=Dad hard at work on the shaft | Size=MS 3/4 | Continuity=dad at shaft mouth",
        figs={
            "dad": {"at": [0.5, 0.0, -5.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": -45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "mine", "f": 6, "target": [0.5, 1.0, -7.5], "len": 24}, {"kind": "expr", "f": 28, "expr": "excited"}],
            "hero": [{"kind": "expr", "f": 10, "expr": "shock"}],
        },
        props=[{"id": "dad-pick", "item": "iron_pickaxe", "heldBy": "dad"}],
    )

    # 11: THREE_QUARTER — dad replacing cracked timbers, one by one (show the ACTION, not just his face)
    # Narration: "The old timbers were cracked, so he replaced them, one by one."
    sb.add_shot(
        "11",
        set_name="scene-b",
        subject="dad",
        shot="three_quarter",
        azimuth=14, azimuth_to=6, fov=46, fov_to=40,
        card="Purpose=Dad replacing cracked timbers on the shaft | Size=MS 3/4 | Action=dad placing new timber",
        figs={
            "dad": {"at": [0.5, 0.0, -5.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": 30, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "place", "f": 6, "target": [0.5, 2.0, -7.5], "len": 24}, {"kind": "expr", "f": 28, "expr": "neutral"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        props=[{"id": "dad-pick", "item": "iron_pickaxe", "heldBy": "dad"}],
    )

    # 12: LOW_ANGLE — dad patching the ceiling with fresh planks (show the planks going up)
    # Narration: "He patched the weakest parts of the ceiling with fresh planks."
    sb.add_shot(
        "12",
        set_name="scene-b",
        subject="dad",
        shot="low_angle",
        elevation=-6, elevation_to=-2, fov=50, fov_to=46,
        card="Purpose=Dad patching ceiling with fresh planks | Size=Low Angle looking up at planks being placed",
        figs={
            "dad": {"at": [-6.0, 0.0, -5.0], "facing": -90, "look": "cam"},
        },
        acts={
            "dad": [{"kind": "reach", "f": 6, "target": [-6.0, 3.0, -7.5], "len": 24}, {"kind": "expr", "f": 28, "expr": "neutral"}],
        },
    )

    # 13: WIDE — dad setting new supports and hanging lanterns along the walls
    # Narration: "Then he set new supports and hung his lanterns along the walls."
    sb.add_shot(
        "13",
        set_name="scene-b",
        subject="dad",
        shot="wide",
        elevation=6, elevation_to=4, fov=58, fov_to=52,
        azimuth=0, azimuth_to=10,
        cam_overrides={"cut": True},
        card="Purpose=Dad setting supports and hanging lanterns — building the path | Size=Wide | Action=dad placing lanterns",
        figs={
            "dad": {"at": [0.0, 0.0, 8.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.0, 0.0, 7.0], "facing": -45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "place", "f": 6, "target": [2.0, 2.0, 8.0], "len": 20}, {"kind": "expr", "f": 24, "expr": "happy"}],
            "hero": [{"kind": "expr", "f": 10, "expr": "shock"}],
        },
    )

    # 14: OVER_SHOULDER — hero watching dad work for a full week
    sb.add_shot(
        "14",
        set_name="scene-b",
        subject="dad",
        shot="over_shoulder",
        azimuth=-14, azimuth_to=-6, fov=46, fov_to=40,
        card="Purpose=Hero observing dad's secret work | Size=OTS | Continuity=hero foreground, dad background working",
        figs={
            "dad": {"at": [0.5, 0.0, -5.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": 30, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "mine", "f": 4, "target": [0.5, 1.0, -7.5], "len": 30}],
            "hero": [{"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "nod", "f": 28, "len": 12}],
        },
        props=[{"id": "dad-pick", "item": "iron_pickaxe", "heldBy": "dad"}],
    )

    # 15: FACE_CLOSEUP — hero, "I thought that was the whole story"
    sb.add_shot(
        "15",
        set_name="scene-b",
        subject="hero",
        shot="face_closeup",
        azimuth=-8, azimuth_to=8, fov=44, fov_to=38,
        card="Purpose=Hero's false sense of closure | Size=MCU | Emotion=neutral, thoughtful",
        figs={
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "neutral"}, {"kind": "nod", "f": 24, "len": 14}],
        },
    )

    # 16: WIDE + SHAKE — the mountain begins to shake
    sb.add_shot(
        "16",
        set_name="scene-b",
        subject="dad",
        shot="wide",
        elevation=10, elevation_to=8, fov=56, fov_to=50,
        shake=[[4, 0.28], [20, 0.18], [40, 0.0]],
        card="Purpose=Earthquake begins — mountain shakes | Size=Wide | Camera shake for tremor",
        figs={
            "dad": {"at": [0.5, 0.0, -5.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": -45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "shock"}],
        },
    )

    # 17: MEDIUM — the village well water ripples from the tremor (moved to scene-a to show the well)
    # Narration: "The shaft rumbled, and a ripple rolled through the village wells."
    sb.add_shot(
        "17",
        set_name="scene-a",
        subject="dad",
        shot="medium",
        azimuth=10, azimuth_to=4, fov=46, fov_to=40,
        cam_overrides={"cut": True},
        shake=[[6, 0.18], [28, 0.10]],
        card="Purpose=Village well water ripples from the tremor | Size=Medium | Action=water rippling in well",
        figs={
            "dad": {"at": [2.5, 0.0, 3.0], "facing": -90, "look": "cam"},
            "hero": {"at": [0.0, 0.0, 3.5], "facing": -90, "look": "cam"},
        },
        acts={
            "dad": [{"kind": "lookCam", "f": 4, "len": 18, "target": [0.0, -1.0, -1.0]}, {"kind": "expr", "f": 20, "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
    )

    # 18: HIGH_ANGLE — crack splits the ground at the market square (moved to scene-a)
    # Narration: "A crack split the ceiling right above the market square."
    bfx18, oln18 = ShotBuilder.floor_crack(-1, 3, 3, 5, f=8, color="#8a8a8a")
    sb.add_shot(
        "18",
        set_name="scene-a",
        subject="dad",
        shot="high_angle",
        elevation=28, elevation_to=22, fov=50, fov_to=46,
        cam_overrides={"cut": True},
        card="Purpose=Crack splits the ground at the market square | Size=High Angle | FX=floor crack",
        figs={
            "dad": {"at": [0.0, 0.0, 5.0], "facing": -90, "look": "cam"},
            "girl": {"at": [2.0, 0.0, 4.0], "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "backWalk", "f": 16, "len": 18}],
            "girl": [{"kind": "expr", "f": 8, "expr": "shock"}],
        },
        raw={"blockfx": bfx18, "outlines": oln18},
    )

    # 19: WIDE — rocks crashing down through the market (moved to scene-a)
    # Narration: "Rocks came crashing down through the market."
    sb.add_shot(
        "19",
        set_name="scene-a",
        subject="dad",
        shot="wide",
        elevation=8, elevation_to=6, fov=56, fov_to=50,
        shake=[[4, 0.35], [28, 0.22]],
        card="Purpose=Rocks crash down through the market square | Size=Wide | FX=rock bursts + shake",
        figs={
            "dad": {"at": [0.0, 0.0, 5.0], "facing": -90, "look": "cam"},
            "girl": {"at": [2.0, 0.0, 4.0], "facing": -45, "look": "dad"},
            "npc1": {"at": [-2.0, 0.0, 4.0], "facing": -45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "fallBack", "f": 4, "len": 20}],
            "girl": [{"kind": "fallBack", "f": 8, "len": 20}],
            "npc1": [{"kind": "fallBack", "f": 10, "len": 20}],
        },
        raw={"bursts": [{"f": 6, "at": [0.0, 2.0, 2.0], "colors": ["#7a7a7a", "#5a5a5a"], "n": 14}]},
    )

    # 20: TRACK — villagers run for the mine entrance, calling for children
    sb.add_shot(
        "20",
        set_name="scene-b",
        subject="eld1",
        shot="track",
        azimuth=20, azimuth_to=10, fov=52, fov_to=46,
        cam_overrides={"cut": True},
        card="Purpose=Villagers flee toward the mine entrance | Size=Tracking | Action=villagers running",
        figs={
            "eld1": {"walk": {"via": [[-8.0, 0.0, 2.0], [-2.0, 0.0, -2.0]], "start": 0, "speed": 0.18, "gait": "run"}, "facing": -90, "look": "cam"},
            "npc1": {"walk": {"via": [[-5.0, 0.0, 3.0], [-1.0, 0.0, -1.0]], "start": 2, "speed": 0.18, "gait": "run"}, "facing": -90},
            "eld2": {"walk": {"via": [[-10.0, 0.0, 1.0], [-3.0, 0.0, -3.0]], "start": 4, "speed": 0.16, "gait": "run"}, "facing": -90},
            "dad": {"at": [0.5, 0.0, -5.0], "facing": -90, "look": "cam"},
        },
        acts={
            "eld1": [{"kind": "expr", "f": 4, "expr": "worried"}],
            "npc1": [{"kind": "expr", "f": 6, "expr": "worried"}],
            "dad": [{"kind": "expr", "f": 8, "expr": "shock"}],
        },
    )

    # 21: WIDE — the entrance collapses (bursts + shake)
    sb.add_shot(
        "21",
        set_name="scene-b",
        subject="dad",
        shot="wide",
        elevation=8, elevation_to=6, fov=58, fov_to=52,
        azimuth=0, azimuth_to=15,
        cam_overrides={"cut": True},
        shake=[[4, 0.40], [30, 0.25], [50, 0.0]],
        card="Purpose=Mine entrance collapses — disaster | Size=Wide | FX=collapse bursts + heavy shake",
        figs={
            "dad": {"at": [0.5, 0.0, -5.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": -45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
        raw={"bursts": [{"f": 6, "at": [0.0, 2.0, -8.0], "colors": ["#6a6a6a", "#4a4a4a", "#8a8a8a"], "n": 20}]},
    )

    # 22: THREE_QUARTER — dust fills the tunnel, hero can't find his way (show the TUNNEL, not just his face)
    # Narration: "Dust filled the tunnels, and I could not find my way."
    sb.add_shot(
        "22",
        set_name="scene-c",
        subject="hero",
        shot="three_quarter",
        azimuth=8, azimuth_to=4, fov=46, fov_to=40,
        min_d=6.0,
        cam_overrides={"cut": True},
        card="Purpose=Dust fills the tunnel — hero lost and disoriented | Size=MS 3/4 | Environment=dust-filled tunnel",
        figs={
            "hero": {"at": [0.0, 0.0, 8.0], "facing": -90, "look": "cam"},
            "dad": {"at": [1.0, 0.0, 6.0], "facing": -90, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "headShake", "f": 20, "len": 18}],
            "dad": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        raw={"bursts": [{"f": 0, "at": [-2.5, 1.5, -2.0], "colors": ["#9a9a9a", "#bbbbbb"], "n": 8}]},
    )

    # 23: WIDE — rocks keep falling, sealing the side tunnels (show the TUNNEL SEALING, not just two faces)
    # Narration: "Rocks kept falling, sealing the side tunnels one by one."
    sb.add_shot(
        "23",
        set_name="scene-c",
        subject="dad",
        shot="wide",
        elevation=2, elevation_to=1, fov=56, fov_to=50,
        azimuth=0, azimuth_to=10,
        shake=[[6, 0.22], [35, 0.14]],
        card="Purpose=Side tunnels sealing — rocks falling | Size=Wide | FX=rock bursts showing tunnel sealing",
        figs={
            "dad": {"at": [0.0, 0.0, 4.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-1.0, 0.0, 3.0], "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "lookUp", "f": 20, "len": 16}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
        raw={"bursts": [{"f": 8, "at": [-3.0, 2.0, -6.0], "colors": ["#7a7a7a"], "n": 10}]},
    )

    # 24: TRACK — another tremor, everyone running through dust and dark
    sb.add_shot(
        "24",
        set_name="scene-b",
        subject="dad",
        shot="track",
        azimuth=20, azimuth_to=10, fov=50, fov_to=44,
        shake=[[4, 0.30], [25, 0.18]],
        card="Purpose=Second tremor — villagers flee in chaos | Size=Tracking | Continuity=running through dust",
        figs={
            "dad": {"walk": {"via": [[0.5, 0.0, -5.0], [3.0, 0.0, -2.0]], "start": 0, "speed": 0.14}, "facing": -45, "look": "cam"},
            "hero": {"walk": {"via": [[-2.5, 0.0, -3.0], [0.0, 0.0, -1.0]], "start": 2, "speed": 0.14}, "facing": -45, "look": "dad"},
            "eld2": {"walk": {"via": [[-5.0, 0.0, -1.0], [-2.0, 0.0, 2.0]], "start": 0, "speed": 0.16, "gait": "run"}, "facing": 45},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "worried"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
    )

    # 25: THREE_QUARTER — through the dust, Dad steps out of the shaft (show the EMERGENCE, not just his face)
    # Narration: "And then, through the dust, Dad stepped out of the shaft."
    sb.add_shot(
        "25",
        set_name="scene-b",
        subject="dad",
        shot="three_quarter",
        azimuth=12, azimuth_to=6, fov=46, fov_to=40,
        cam_overrides={"cut": True},
        card="Purpose=Dad steps out of the shaft through the dust — the reveal | Size=MS 3/4 | Action=dad emerging from shaft",
        figs={
            "dad": {"walk": {"via": [[0.5, 0.0, -5.0], [0.5, 0.0, -3.0]], "start": 0, "speed": 0.10}, "facing": 0, "look": "cam"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": 60, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "angry"}, {"kind": "nod", "f": 24, "len": 14}],
            "hero": [{"kind": "expr", "f": 8, "expr": "shock"}],
        },
        raw={"bursts": [{"f": 0, "at": [0.5, 1.5, -4.0], "colors": ["#9a9a9a"], "n": 6}]},
    )

    # 26: WIDE — behind him, the path he had been building (the prepared escape route)
    sb.add_shot(
        "26",
        set_name="scene-b",
        subject="dad",
        shot="wide",
        elevation=8, elevation_to=6, fov=56, fov_to=50,
        card="Purpose=Reveal the path dad built — the way out | Size=Wide | Angle=showing the tunnel route",
        figs={
            "dad": {"at": [0.5, 0.0, -5.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": -45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "wave", "f": 8, "len": 24}, {"kind": "expr", "f": 28, "expr": "happy"}],
            "hero": [{"kind": "expr", "f": 10, "expr": "shock"}],
        },
    )

    # 27: THREE_QUARTER — "This is the way out," he said
    sb.add_shot(
        "27",
        set_name="scene-b",
        subject="dad",
        shot="three_quarter",
        azimuth=16, azimuth_to=8,
        card="Purpose=Dad declares the way out | Size=MS 3/4 | Action=dad speaking, pointing to path",
        figs={
            "dad": {"at": [0.5, 0.0, -5.0], "facing": 56, "look": "hero"},
            "hero": {"at": [-2.5, 0.0, -3.0], "facing": 120, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "talk", "f": 4, "len": 30}, {"kind": "point", "f": 24, "target": [-2.5, 1.0, -3.0], "len": 16}],
            "hero": [{"kind": "expr", "f": 8, "expr": "shock"}],
        },
    )

    # 28: FACE_CLOSEUP — "I have been building it for all of you"
    sb.add_shot(
        "28",
        set_name="scene-b",
        subject="dad",
        shot="face_closeup",
        azimuth=8, azimuth_to=-8, fov=44, fov_to=38,
        card="Purpose=Dad's confession — building it for everyone | Size=MCU | Emotion=determined, caring",
        figs={
            "dad": {"at": [0.5, 0.0, -5.0], "facing": 0, "look": "cam"},
        },
        acts={
            "dad": [{"kind": "talk", "f": 4, "len": 36}, {"kind": "expr", "f": 30, "expr": "happy"}],
        },
    )

    # ============================ SCENE C: MINE TUNNEL (scene-c) ============================
    # 29 CUT: WIDE — no one moves at first, they still don't trust him
    sb.add_shot(
        "29",
        set_name="scene-c",
        cut=True,
        wipe_in=True,
        wipe_az_in=-92,
        subject="dad",
        shot="wide",
        elevation=8, elevation_to=6, fov=56, fov_to=52,
        card="Purpose=Enter the tunnel — villagers hesitant, no one trusts dad | Size=Wide | Angle=into the tunnel",
        figs={
            "dad": {"at": [0.0, 0.0, 8.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-2.0, 0.0, 7.0], "facing": -90, "look": "dad"},
            "eld1": {"at": [2.0, 0.0, 7.0], "facing": -90, "look": "dad"},
            "npc1": {"at": [-1.5, 0.0, 6.0], "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "worried"}],
            "eld1": [{"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "headShake", "f": 24, "len": 16}],
        },
    )

    # 30: TWO_SHOT — boulder crashes down behind them, they run
    sb.add_shot(
        "30",
        set_name="scene-c",
        subject="two:dad,hero",
        shot="two_shot",
        azimuth=-8, azimuth_to=8, fov=50, fov_to=44,
        shake=[[4, 0.32], [25, 0.18]],
        card="Purpose=Boulder crashes — villagers flee into the tunnel | Size=Two-shot | FX=rock burst + shake",
        figs={
            "dad": {"walk": {"via": [[0.0, 0.0, 8.0], [0.0, 0.0, 4.0]], "start": 0, "speed": 0.14}, "facing": -90, "look": "cam"},
            "hero": {"walk": {"via": [[-2.0, 0.0, 7.0], [-2.0, 0.0, 3.0]], "start": 2, "speed": 0.14}, "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "panicJump", "f": 10, "len": 14}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
        raw={"bursts": [{"f": 4, "at": [0.0, 2.0, 9.0], "colors": ["#7a7a7a", "#5a5a5a"], "n": 12}]},
    )

    # 31: TRACK — dad rushes into the tunnel, hero runs straight to him
    sb.add_shot(
        "31",
        set_name="scene-c",
        subject="dad",
        shot="track",
        azimuth=20, azimuth_to=10, fov=52, fov_to=46,
        card="Purpose=Dad leads the way into the tunnel | Size=Tracking | Continuity=dad leading, hero following",
        figs={
            "dad": {"walk": {"via": [[0.0, 0.0, 4.0], [0.0, 0.0, 0.0]], "start": 0, "speed": 0.14}, "facing": -90, "look": "cam"},
            "hero": {"walk": {"via": [[-2.0, 0.0, 3.0], [-1.0, 0.0, -1.0]], "start": 2, "speed": 0.16}, "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "angry"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "worried"}],
        },
    )

    # 32: WIDE — others follow, recognizing the beams and lanterns
    sb.add_shot(
        "32",
        set_name="scene-c",
        subject="dad",
        shot="wide",
        elevation=6, elevation_to=4, fov=56, fov_to=50,
        card="Purpose=Villagers follow, recognizing dad's handiwork | Size=Wide | Angle=down the tunnel showing lanterns",
        figs={
            "dad": {"at": [0.0, 0.0, 0.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-1.0, 0.0, -1.0], "facing": -90, "look": "dad"},
            "eld1": {"walk": {"via": [[2.0, 0.0, 6.0], [1.0, 0.0, 2.0]], "start": 0, "speed": 0.12}, "facing": -90, "look": "dad"},
            "npc1": {"walk": {"via": [[-1.5, 0.0, 5.0], [-2.0, 0.0, 1.0]], "start": 2, "speed": 0.12}, "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "neutral"}],
            "eld1": [{"kind": "lookUp", "f": 8, "len": 16}, {"kind": "expr", "f": 24, "expr": "shock"}],
        },
    )

    # 33: PROP_CLOSEUP — the lanterns he hung on the tunnel walls (show the LANTERNS, not just hero's face)
    # Narration: "They were the ones he had hung on all those quiet nights."
    sb.add_shot(
        "33",
        set_name="scene-c",
        subject="hero",
        shot="prop_closeup",
        azimuth=10, azimuth_to=4, elevation=10, elevation_to=8, fov=42, fov_to=34,
        cam_overrides={"cut": True},
        card="Purpose=The lanterns dad hung on the tunnel walls | Size=Prop Closeup | Action=hero looking at lanterns",
        figs={
            "hero": {"at": [-1.0, 0.0, 0.0], "facing": 30, "look": "cam"},
            "dad": {"at": [0.0, 0.0, -2.0], "facing": -90, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "nod", "f": 24, "len": 14}],
        },
    )

    # 34: THREE_QUARTER — this was the way out he had been preparing (deep tunnel zone)
    sb.add_shot(
        "34",
        set_name="scene-c",
        subject="dad",
        shot="three_quarter",
        azimuth=14, azimuth_to=6,
        card="Purpose=Dad leads the prepared escape route | Size=MS 3/4 | Continuity=dad leading down tunnel",
        figs={
            "dad": {"walk": {"via": [[0.0, 0.0, 0.0], [0.0, 0.0, -6.0]], "start": 0, "speed": 0.10}, "facing": -90, "look": "cam"},
            "hero": {"walk": {"via": [[-1.0, 0.0, -1.0], [-1.0, 0.0, -7.0]], "start": 2, "speed": 0.10}, "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "wave", "f": 20, "len": 16}],
            "hero": [{"kind": "expr", "f": 8, "expr": "excited"}],
        },
    )

    # 35: LOW_ANGLE — a support cracks as they reach the narrow passage
    sb.add_shot(
        "35",
        set_name="scene-c",
        subject="dad",
        shot="low_angle",
        elevation=-6, elevation_to=-2, fov=50, fov_to=46,
        shake=[[8, 0.20], [30, 0.10]],
        card="Purpose=Support beam cracks — danger in the tunnel | Size=Low Angle looking up at beam | FX=shake",
        figs={
            "dad": {"walk": {"via": [[0.0, 0.0, -6.0], [0.0, 0.0, -4.0]], "start": 0, "speed": 0.10}, "facing": -90, "look": "cam"},
            "hero": {"walk": {"via": [[-1.0, 0.0, -7.0], [-1.0, 0.0, -5.0]], "start": 0, "speed": 0.10}, "facing": -45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "lookUp", "f": 4, "len": 18}, {"kind": "expr", "f": 22, "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
    )

    # 36: WIDE — stones begin sealing the tunnel behind them
    sb.add_shot(
        "36",
        set_name="scene-c",
        subject="dad",
        shot="wide",
        elevation=6, elevation_to=4, fov=56, fov_to=50,
        shake=[[6, 0.22], [28, 0.14]],
        card="Purpose=Tunnel sealing behind them — trap closing | Size=Wide | FX=rock bursts behind",
        figs={
            "dad": {"at": [0.0, 0.0, -4.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-1.0, 0.0, -5.0], "facing": -45, "look": "dad"},
            "eld1": {"at": [1.5, 0.0, -6.0], "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "lookCam", "f": 20, "len": 16, "target": [0.0, 1.5, -8.0]}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
        raw={"bursts": [{"f": 6, "at": [0.0, 2.0, -8.0], "colors": ["#7a7a7a", "#5a5a5a"], "n": 12}]},
    )

    # 37 CUT: TWO_SHOT — everyone runs ahead, but Dad turns back
    sb.add_shot(
        "37",
        set_name="scene-c",
        cut=True,
        subject="two:dad,hero",
        shot="two_shot",
        fov=46, fov_to=42,
        min_d=5.5,
        card="Purpose=Dad turns back while everyone flees | Size=Two-shot | Emotion=dad determined, hero shocked",
        figs={
            "dad": {"at": [0.0, 0.0, -4.0], "facing": 90, "look": "hero"},
            "hero": {"walk": {"via": [[-0.5, 0.0, -3.5], [-1.5, 0.0, -4.5]], "start": 0, "speed": 0.12}, "facing": -90, "look": "dad"},
            "eld1": {"walk": {"via": [[1.5, 0.0, -6.0], [2.0, 0.0, -7.0]], "start": 0, "speed": 0.14, "gait": "run"}, "facing": -90},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "angry"}, {"kind": "nod", "f": 20, "len": 14}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}, {"kind": "headShake", "f": 24, "len": 14}],
        },
    )

    # 38: THREE_QUARTER — he goes to the beam beneath the breaking ceiling (show the ACTION, not just his face)
    # Narration: "He went to the beam beneath the breaking ceiling."
    sb.add_shot(
        "38",
        set_name="scene-c",
        subject="dad",
        shot="three_quarter",
        azimuth=10, azimuth_to=4, fov=46, fov_to=40,
        cam_overrides={"cut": True},
        card="Purpose=Dad moves to hold the failing beam | Size=MS 3/4 | Action=dad approaching the beam",
        figs={
            "dad": {"walk": {"via": [[0.0, 0.0, -5.0], [0.0, 0.0, -6.0]], "start": 0, "speed": 0.10}, "facing": -180, "look": "cam"},
            "hero": {"at": [-1.0, 0.0, -7.0], "facing": 45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "reach", "f": 10, "target": [0.0, 3.0, -6.0], "len": 24}, {"kind": "expr", "f": 28, "expr": "angry"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
    )

    # 39: HIGH_ANGLE — the beam slips, ceiling sinks low (deep tunnel)
    sb.add_shot(
        "39",
        set_name="scene-c",
        subject="dad",
        shot="high_angle",
        elevation=30, elevation_to=24, fov=50, fov_to=46,
        shake=[[6, 0.25], [30, 0.15]],
        card="Purpose=Ceiling sinks — dad holding the beam | Size=High Angle | FX=shake for falling timber",
        figs={
            "dad": {"at": [0.0, 0.0, -6.0], "facing": 0, "look": "cam"},
            "hero": {"at": [-1.0, 0.0, -7.0], "facing": 45, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "lift", "f": 4, "len": 30}, {"kind": "expr", "f": 30, "expr": "angry"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
        },
    )

    # 40: TWO_SHOT — hero spots the mine cart full of spare beams, pushes it to dad
    sb.add_shot(
        "40",
        set_name="scene-c",
        subject="two:hero,dad",
        shot="two_shot",
        fov=46, fov_to=42,
        min_d=6.5,
        card="Purpose=Hero brings the spare beams cart to dad | Size=Two-shot | Action=hero pushing cart toward dad",
        figs={
            "dad": {"walk": {"via": [[0.0, 0.0, -6.0], [0.0, 0.0, -4.0]], "start": 0, "speed": 0.10}, "facing": 90, "look": "hero"},
            "hero": {"walk": {"via": [[-1.5, 0.0, -6.0], [-1.0, 0.0, -4.5]], "start": 0, "speed": 0.12}, "facing": 90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "nod", "f": 20, "len": 12}],
            "hero": [{"kind": "carry", "f": 4, "len": 26}, {"kind": "expr", "f": 28, "expr": "excited"}],
        },
    )

    # 41: THREE_QUARTER — blacksmith rushes back and joins dad at the beam
    sb.add_shot(
        "41",
        set_name="scene-c",
        subject="dad",
        shot="three_quarter",
        azimuth=16, azimuth_to=8,
        card="Purpose=Blacksmith returns to help dad hold the beam | Size=MS 3/4 | Action=friend joining dad",
        figs={
            "dad": {"at": [0.0, 0.0, -4.0], "facing": 90, "look": "friend"},
            "friend": {"walk": {"via": [[2.0, 0.0, -6.0], [1.0, 0.0, -4.5]], "start": 0, "speed": 0.14}, "facing": -90, "look": "dad"},
            "hero": {"at": [-0.5, 0.0, -4.5], "facing": 90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "lift", "f": 4, "len": 20}, {"kind": "expr", "f": 22, "expr": "happy"}],
            "friend": [{"kind": "lift", "f": 8, "len": 26}, {"kind": "expr", "f": 30, "expr": "angry"}],
        },
    )

    # 42: TWO_SHOT — together they force the timber up into place
    sb.add_shot(
        "42",
        set_name="scene-c",
        subject="two:dad,friend",
        shot="two_shot",
        azimuth=-10, azimuth_to=14, fov=46, fov_to=40,
        card="Purpose=Dad and blacksmith hold the beam together | Size=Two-shot | Action=both lifting, triumph",
        figs={
            "dad": {"at": [0.0, 0.0, -4.0], "facing": 90, "look": "friend"},
            "friend": {"at": [1.0, 0.0, -4.5], "facing": -90, "look": "dad"},
            "hero": {"at": [-0.5, 0.0, -4.5], "facing": 90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "lift", "f": 4, "len": 30}, {"kind": "expr", "f": 30, "expr": "excited"}],
            "friend": [{"kind": "lift", "f": 4, "len": 30}, {"kind": "expr", "f": 30, "expr": "excited"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "happy"}],
        },
    )

    # 43: WIDE — the stones stop falling
    sb.add_shot(
        "43",
        set_name="scene-c",
        subject="dad",
        shot="wide",
        elevation=0, elevation_to=0, fov=58, fov_to=52,
        azimuth=5, azimuth_to=15,
        card="Purpose=Collapse stops — moment of relief | Size=Wide | Angle=down the tunnel, dust settling",
        figs={
            "dad": {"at": [0.0, 0.0, -4.0], "facing": -90, "look": "cam"},
            "friend": {"at": [1.0, 0.0, -4.5], "facing": -90, "look": "cam"},
            "hero": {"at": [-0.5, 0.0, -4.5], "facing": -90, "look": "dad"},
            "eld1": {"at": [2.0, 0.0, -6.0], "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "wipeBrow", "f": 24, "len": 16}],
            "friend": [{"kind": "expr", "f": 6, "expr": "happy"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "happy"}],
        },
    )

    # 44: WIDE + LIGHT — daylight shines through a small opening at the end (tunnel exit zone)
    sb.add_shot(
        "44",
        set_name="scene-c",
        subject="dad",
        shot="wide",
        elevation=2, elevation_to=1, fov=60, fov_to=54,
        azimuth=0, azimuth_to=10,
        cam_overrides={"cut": True},
        card="Purpose=Daylight at the tunnel exit — hope | Size=Wide | Angle=looking toward the light",
        figs={
            "dad": {"at": [0.0, 0.0, 8.0], "facing": -90, "look": "cam"},
            "hero": {"at": [-0.5, 0.0, 7.5], "facing": -90, "look": "cam"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "lookUp", "f": 20, "len": 16}],
            "hero": [{"kind": "expr", "f": 6, "expr": "excited"}],
        },
        raw={"beams": [{"from": [0.0, 3.0, -10.0], "to": [0.0, 0.5, -4.0], "width": 1.5, "spread": 0.4, "color": "#fff4cc", "opacity": 0.5}]},
    )

    # 45: TRACK — villagers climb out one by one, coughing and blinking (exit zone)
    sb.add_shot(
        "45",
        set_name="scene-c",
        subject="eld1",
        shot="track",
        azimuth=15, azimuth_to=8, fov=52, fov_to=46,
        card="Purpose=Villagers escape through the tunnel exit | Size=Tracking | Action=villagers climbing out",
        figs={
            "eld1": {"walk": {"via": [[1.5, 0.0, 8.0], [0.5, 0.0, 10.0]], "start": 0, "speed": 0.12}, "facing": 0, "look": "cam"},
            "npc1": {"walk": {"via": [[-1.5, 0.0, 7.0], [-1.0, 0.0, 9.0]], "start": 4, "speed": 0.12}, "facing": 0, "look": "cam"},
            "dad": {"walk": {"via": [[0.0, 0.0, 8.0], [0.0, 0.0, 10.0]], "start": 0, "speed": 0.10}, "facing": 0, "look": "cam"},
        },
        acts={
            "eld1": [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "sneeze", "f": 20, "len": 14}],
            "npc1": [{"kind": "expr", "f": 6, "expr": "happy"}],
            "dad": [{"kind": "expr", "f": 8, "expr": "happy"}],
        },
    )

    # 46: WIDE — families found their children, everyone safe (show FAMILIES, not just dad and hero)
    # Narration: "Families found their children, and everyone was safe."
    sb.add_shot(
        "46",
        set_name="scene-c",
        subject="two:dad,hero",
        shot="two_shot",
        fov=46, fov_to=42,
        min_d=6.5,
        cam_overrides={"cut": True},
        card="Purpose=Families reunite with their children — everyone safe | Size=Two-shot | Emotion=relief, reunion",
        figs={
            "dad": {"at": [0.0, 0.0, 10.0], "facing": 56, "look": "cam"},
            "hero": {"at": [-1.5, 0.0, 11.0], "facing": -120, "look": "dad"},
            "girl": {"at": [2.0, 0.0, 11.0], "facing": -120, "look": "dad"},
            "eld1": {"at": [3.0, 0.0, 12.5], "facing": -150, "look": "girl"},
            "npc1": {"at": [-3.0, 0.0, 13.0], "facing": -150, "look": "hero"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "happy_tears"}, {"kind": "reach", "f": 20, "target": [-1.5, 1.0, 11.0], "len": 16}],
            "hero": [{"kind": "expr", "f": 6, "expr": "happy_tears"}],
            "girl": [{"kind": "expr", "f": 8, "expr": "happy"}],
            "eld1": [{"kind": "nod", "f": 10, "len": 14}],
            "npc1": [{"kind": "nod", "f": 14, "len": 14}],
        },
    )

    # 47: FACE_CLOSEUP — dad comes out last, dusty from head to foot
    sb.add_shot(
        "47",
        set_name="scene-c",
        subject="dad",
        shot="face_closeup",
        azimuth=8, azimuth_to=-8, fov=44, fov_to=38,
        card="Purpose=Dad emerges last, covered in dust | Size=MCU | Emotion=tired but relieved",
        figs={
            "dad": {"at": [0.0, 0.0, 10.0], "facing": 0, "look": "cam"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "neutral"}, {"kind": "wipeBrow", "f": 22, "len": 18}],
        },
    )

    # 48: THREE_QUARTER — nobody called him a nitwit that day (exit zone)
    sb.add_shot(
        "48",
        set_name="scene-c",
        subject="dad",
        shot="three_quarter",
        azimuth=14, azimuth_to=6,
        card="Purpose=Dad respected — the mocking is over | Size=MS 3/4 | Emotion=dad dignified, villagers respectful",
        figs={
            "dad": {"at": [0.0, 0.0, 10.0], "facing": -120, "look": "cam"},
            "eld1": {"at": [2.5, 0.0, 11.0], "facing": -150, "look": "dad"},
            "npc1": {"at": [-2.5, 0.0, 11.0], "facing": -150, "look": "dad"},
            "girl": {"at": [1.0, 0.0, 12.0], "facing": -150, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "nod", "f": 22, "len": 14}],
            "eld1": [{"kind": "nod", "f": 10, "len": 14}],
            "npc1": [{"kind": "nod", "f": 14, "len": 14}],
        },
    )

    # 49: TWO_SHOT — hero stands beside dad as he gathers his tools
    sb.add_shot(
        "49",
        set_name="scene-c",
        subject="two:dad,hero",
        shot="two_shot",
        azimuth=10, azimuth_to=-10, fov=46, fov_to=40,
        card="Purpose=Hero stands with dad, gathering tools | Size=Two-shot | Bond between father and child",
        figs={
            "dad": {"at": [0.0, 0.0, 10.0], "facing": -120, "look": "hero"},
            "hero": {"at": [-1.5, 0.0, 11.0], "facing": -124, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "carry", "f": 4, "len": 26}, {"kind": "expr", "f": 28, "expr": "happy"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "reach", "f": 22, "target": [0.0, 0.8, 10.0], "len": 14}],
        },
        props=[{"id": "dad-pick", "item": "iron_pickaxe", "heldBy": "dad"}],
    )

    # 50: THREE_QUARTER — blacksmith brings fresh beams and a new pickaxe
    sb.add_shot(
        "50",
        set_name="scene-c",
        subject="dad",
        shot="three_quarter",
        azimuth=10, azimuth_to=4, fov=46, fov_to=40,
        card="Purpose=Blacksmith gifts dad new tools — respect | Size=MS 3/4 | Action=friend handing dad pickaxe",
        figs={
            "dad": {"at": [0.0, 0.0, 10.0], "facing": -63, "look": "friend"},
            "friend": {"at": [3.0, 0.0, 10.5], "facing": -90, "look": "dad"},
            "hero": {"at": [-1.5, 0.0, 11.0], "facing": 90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "reach", "f": 8, "target": [2.0, 1.0, 11.0], "len": 18}, {"kind": "expr", "f": 24, "expr": "happy_tears"}],
            "friend": [{"kind": "present", "f": 4, "len": 20}, {"kind": "expr", "f": 24, "expr": "happy"}],
        },
        props=[{"id": "new-pick", "item": "diamond_pickaxe", "heldBy": "friend"}],
    )

    # 51: WIDE — the farmer and children carry what they could
    sb.add_shot(
        "51",
        set_name="scene-c",
        subject="dad",
        shot="wide",
        elevation=8, elevation_to=6, fov=56, fov_to=50,
        card="Purpose=The whole village helping rebuild | Size=Wide | Action=villagers carrying beams and planks",
        figs={
            "dad": {"at": [0.0, 0.0, 12.0], "facing": -90, "look": "cam"},
            "eld2": {"walk": {"via": [[-3.0, 0.0, 10.0], [-1.0, 0.0, 11.0]], "start": 0, "speed": 0.10}, "facing": 45, "look": "dad"},
            "girl": {"walk": {"via": [[3.0, 0.0, 10.0], [1.5, 0.0, 11.0]], "start": 2, "speed": 0.10}, "facing": -45, "look": "dad"},
            "hero": {"at": [-1.5, 0.0, 12.0], "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "wave", "f": 20, "len": 16}],
            "eld2": [{"kind": "carry", "f": 4, "len": 26}],
            "girl": [{"kind": "carry", "f": 6, "len": 24}],
        },
    )

    # 52: TWO_SHOT — everyone waits for dad to show them where to start
    sb.add_shot(
        "52",
        set_name="scene-c",
        subject="dad",
        shot="two_shot",
        fov=46, fov_to=42,
        min_d=6.5,
        card="Purpose=Dad now leads the rebuild — he's in charge | Size=MS 3/4 | Villagers looking to dad",
        figs={
            "dad": {"at": [0.0, 0.0, 12.0], "facing": 68, "look": "cam"},
            "eld1": {"at": [5.0, 0.0, 15.5], "facing": -150, "look": "dad"},
            "npc1": {"at": [-5.0, 0.0, 15.5], "facing": -150, "look": "dad"},
            "hero": {"at": [-4.0, 0.0, 14.5], "facing": -150, "look": "dad"},
            "girl": {"walk": {"via": [[1.5, 0.0, 11.0], [1.5, 0.0, 13.5]], "start": 0, "speed": 0.10}, "facing": -150, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "point", "f": 6, "target": [-2.5, 1.0, 13.0], "len": 20}, {"kind": "expr", "f": 24, "expr": "excited"}],
            "eld1": [{"kind": "nod", "f": 10, "len": 14}],
            "npc1": [{"kind": "nod", "f": 14, "len": 14}],
        },
    )

    # 53: FACE_CLOSEUP — even I wanted to help
    sb.add_shot(
        "53",
        set_name="scene-c",
        subject="hero",
        shot="face_closeup",
        azimuth=-8, azimuth_to=8, fov=44, fov_to=38,
        card="Purpose=Hero's turn to help — coming of age | Size=MCU | Emotion=determined, excited",
        figs={
            "hero": {"at": [-1.0, 0.0, 12.5], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "excited"}, {"kind": "nod", "f": 22, "len": 14}],
        },
    )

    # 54: FACE_CLOSEUP — "I used to say my dad did nothing at all"
    sb.add_shot(
        "54",
        set_name="scene-c",
        subject="hero",
        shot="face_closeup",
        azimuth=6, azimuth_to=-6, fov=44, fov_to=38,
        card="Purpose=Hero reflects on past judgment of dad | Size=MCU | Emotion=regret turning to admiration",
        figs={
            "hero": {"at": [-1.0, 0.0, 12.5], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headShake", "f": 22, "len": 16}, {"kind": "expr", "f": 34, "expr": "happy"}],
        },
    )

    # 55: TWO_SHOT — "Now I know: he was building the way home"
    sb.add_shot(
        "55",
        set_name="scene-c",
        subject="two:dad,hero",
        shot="two_shot",
        fov=46, fov_to=42,
        min_d=7.5,
        card="Purpose=Hero's realization — dad built the way home | Size=Two-shot | Emotion=hero admiring dad",
        figs={
            "dad": {"at": [0.0, 0.0, 13.0], "facing": -120, "look": "hero"},
            "hero": {"at": [-1.0, 0.0, 13.5], "facing": 120, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "nod", "f": 22, "len": 14}],
            "hero": [{"kind": "expr", "f": 6, "expr": "happy_tears"}],
        },
    )

    # 56: WIDE FINALE — the whole village goes back into the mine with him
    sb.add_shot(
        "56",
        set_name="scene-c",
        subject="dad",
        shot="wide",
        elevation=10, elevation_to=6, fov=58, fov_to=52,
        card="Purpose=Finale — whole village follows dad into the mine | Size=Wide | Angle=elevated, everyone together",
        figs={
            "dad": {"walk": {"via": [[0.0, 0.0, 13.0], [0.0, 0.0, 14.0]], "start": 0, "speed": 0.10}, "facing": -90, "look": "cam"},
            "hero": {"walk": {"via": [[-1.5, 0.0, 14.0], [-1.0, 0.0, 14.0]], "start": 2, "speed": 0.10}, "facing": -90, "look": "dad"},
            "friend": {"walk": {"via": [[2.0, 0.0, 14.0], [1.5, 0.0, 14.0]], "start": 2, "speed": 0.10}, "facing": -90, "look": "dad"},
            "eld1": {"walk": {"via": [[2.5, 0.0, 13.0], [2.0, 0.0, 14.0]], "start": 4, "speed": 0.10}, "facing": -90, "look": "dad"},
            "girl": {"walk": {"via": [[-2.5, 0.0, 13.0], [-2.0, 0.0, 14.0]], "start": 4, "speed": 0.10}, "facing": -90, "look": "dad"},
        },
        acts={
            "dad": [{"kind": "wave", "f": 8, "len": 24}, {"kind": "expr", "f": 28, "expr": "happy"}],
            "hero": [{"kind": "expr", "f": 10, "expr": "happy"}],
            "friend": [{"kind": "expr", "f": 12, "expr": "happy"}],
            "eld1": [{"kind": "expr", "f": 14, "expr": "happy"}],
            "girl": [{"kind": "expr", "f": 16, "expr": "happy"}],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
