#!/usr/bin/env python3
"""Shot choreography builder for `in-this-town-your-shadow-forgets-you-at-midnight` (edit shots, acts, and FX freely!)."""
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

    # 01 HOOK: 3/4 Face Close-up on Girl + Hero on right (immediate conflict rule!)
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="girl",
        shot="face_closeup",
        card="Purpose=Hook rule on girl's reaction | Size=MCU | Angle=3/4 eye-level | Continuity=establishes girl left, hero front-right",
        figs={
            "girl": {"at": [4.5, 0.0, 0.6], "facing": -12, "look": "cam"},
            "hero": {"at": [1.2, 0.0, 2.2], "facing": -115, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "talk", "f": 2, "len": 44}, {"kind": "expr", "f": 4, "expr": "worried"}],
            "hero": [{"kind": "nod", "f": 24, "n": 2}],
        },
        raw={"doors": [{"at": spots["a_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}]},
    )

    # 02 PROMISE MEMORY: 3/4 OTS off-axis (focus Girl smiling beside Hero, whip out right past oak log x=6, z=1!)
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="girl",
        shot="three_quarter",
        azimuth=32,
        azimuth_to=22,
        wipe_out=True,
        wipe_az_out=92,
        card="Purpose=Warm promise reaction over Hero shoulder | Size=MS 3/4 | Continuity=off-axis Hero foreground left, Girl unblocked right",
        figs={
            "hero": {"at": [1.8, 0.0, 2.4], "facing": -60, "look": "girl"},
            "girl": {"at": spots["a_seat"], "facing": 40, "look": "hero"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 80}, {"kind": "expr", "f": 10, "expr": "happy"}, {"kind": "reach", "f": 20, "target": [1.8, 0.8, 2.4]}],
            "hero": [{"kind": "talk", "f": 12, "len": 32}],
        },
    )

    # 03 SOCIAL PRESSURE (Scene B after seamless wood-pillar wipe cut): Low Angle menacing Rival off-axis from Hero!
    sb.add_shot(
        "03",
        set_name="scene-b",
        cut=True,
        wipe_in=True,
        wipe_az_in=92,
        subject="rival",
        shot="low_angle",
        azimuth=18,
        azimuth_to=6,
        card="Purpose=Rival intimidation in isolated storm gate | Size=Cowboy Low Angle | Continuity=off-axis so Rival never blocked by Hero",
        figs={
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "hero": {"at": spots["b_hero"], "facing": -45, "look": "rival"},
        },
        acts={
            "rival": [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "point", "f": 14, "target": spots["b_hero"], "len": 26}],
            "hero": [{"kind": "expr", "f": 16, "expr": "worried"}],
        },
    )

    # 04 BETRAYAL LIE: Dutch-tilted Reaction Close-up on Hero's guilty face -> whip out left past oak log (-3, 2)!
    sb.add_shot(
        "04",
        set_name="scene-b",
        subject="hero",
        shot="dutch",
        wipe_out=True,
        wipe_az_out=-92,
        card="Purpose=Psychological guilt & lie | Size=MCU | Angle=Dutch tilt -12 deg | Continuity=reverse coverage on Hero",
        figs={
            "hero": {"at": spots["b_hero"], "facing": -45, "look": "cam"},
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
        },
        acts={"hero": [{"kind": "headShake", "f": 10}, {"kind": "expr", "f": 12, "expr": "worried"}]},
        shake=[[24, 0.14], [42, 0.0]],
    )

    # 05 CONSEQUENCE (Scene C isolated Glass Overlook): High Angle onto cracking crystal & Girl turning stone
    bfx, oln = ShotBuilder.floor_crack(-2, -1, 2, 2, f=10, color="#4dd2ff")
    sb.add_shot(
        "05",
        set_name="scene-c",
        cut=True,
        subject="girl",
        shot="high_angle",
        card="Purpose=Vulnerability & cracking consequence | Size=High Angle | Angle=28 deg downward showing floor cracks",
        figs={
            "girl": {"at": spots["c_girl"], "facing": 15, "look": "hero"},
            "hero": {"walk": {"via": [[-2.6, 0.0, 3.2], spots["c_hero"]], "start": 6, "speed": 0.12}, "facing": -145, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 90}, {"kind": "expr", "f": 8, "expr": "sad"}],
            "hero": [{"kind": "expr", "f": 20, "expr": "shock"}],
        },
        raw={"blockfx": bfx, "outlines": oln},
    )

    # 06 EMOTIONAL CONFESSION (Reverse off-axis Dolly Zoom on Hero kneeling facing Girl, in_this_town_sad.m4a)
    sb.add_shot(
        "06",
        set_name="scene-c",
        subject="hero",
        shot="dolly_zoom",
        azimuth=30,
        azimuth_to=14,
        card="Purpose=Heartfelt confession Vertigo push | Size=Dolly Zoom 58->30 | Emotion=raw regret & forgiveness",
        figs={
            "hero": {"at": spots["c_hero"], "facing": -135, "look": "girl"},
            "girl": {"at": spots["c_girl"], "facing": 40, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 0, "len": 80}, {"kind": "reach", "f": 22, "target": spots["c_girl"]}, {"kind": "expr", "f": 10, "expr": "sad"}],
            "girl": [{"kind": "sit", "f": 0, "len": 80}, {"kind": "expr", "f": 42, "expr": "happy"}],
        },
        raw={"items": [{"item": "emerald", "from": [-1.0, 0.8, 1.4], "land": [-0.3, 0.35, 0.8], "f": 24, "dur": 10}]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
