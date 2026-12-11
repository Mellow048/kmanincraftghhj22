#!/usr/bin/env python3
"""Shot choreography builder for `in-this-town-the-mine-takes-people` (edit shots, acts, and FX freely!)."""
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

    # 01 HOOK: 3/4 Face Close-up on Girl + glass floor rule crack tease
    bfx0, oln0 = ShotBuilder.floor_crack(2, 0, 5, 2, f=16, color="#4dd2ff")
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="girl",
        shot="face_closeup",
        card="Purpose=Hook rule on girl's reaction | Size=MCU | Angle=3/4 eye-level | Continuity=establishes girl right, hero front-left",
        figs={
            "girl": {"at": [4.5, 0.0, 0.6], "facing": -12, "look": "cam"},
            "hero": {"at": [1.8, 0.0, 2.2], "facing": -115, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "talk", "f": 2, "len": 44}, {"kind": "expr", "f": 4, "expr": "worried"}],
            "hero": [{"kind": "nod", "f": 24, "n": 2}],
        },
        raw={
            "doors": [{"at": spots["a_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}],
            "blockfx": bfx0,
            "outlines": oln0,
        },
    )

    # 02 PROMISE HANDOFF: Over-the-shoulder / two-shot — Girl physically hands emerald to Hero!
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="two:hero,girl",
        shot="three_quarter",
        azimuth=28,
        azimuth_to=18,
        wipe_out=True,
        wipe_az_out=92,
        card="Purpose=Warm emerald promise handoff | Size=MS 3/4 | Continuity=hero walks up from prev, girl sits on porch",
        figs={
            "hero": {"walk": {"via": ["prev", [3.0, 0.0, 1.4]], "start": 0, "speed": 0.08}, "facing": -65, "look": "girl"},
            "girl": {"at": spots["a_seat"], "facing": 40, "look": "hero"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 80}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": 26, "n": 2}],
        },
        actions=[
            {"do": "handoff", "from": "girl", "to": "hero", "item": "emerald", "f": 24},
        ],
    )

    # 03 SOCIAL PRESSURE (Scene B after wood-pillar wipe cut): Low Angle menacing Rival off-axis from Hero!
    sb.add_shot(
        "03",
        set_name="scene-b",
        cut=True,
        wipe_in=True,
        wipe_az_in=92,
        subject="two:hero,rival",
        shot="low_angle",
        azimuth=18,
        azimuth_to=6,
        card="Purpose=Rival intimidation at dark gate | Size=Cowboy Low Angle | Continuity=frames both Rival and Hero cleanly",
        figs={
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "hero": {"at": spots["b_hero"], "facing": -45, "look": "rival"},
        },
        acts={
            "rival": [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "point", "f": 14, "target": spots["b_hero"], "len": 26}],
            "hero": [{"kind": "expr", "f": 16, "expr": "worried"}],
        },
        props=[{"id": "emerald", "item": "emerald", "heldBy": "hero"}],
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
            "hero": {"at": "prev", "facing": -45, "look": "cam"},
            "rival": {"at": "prev", "facing": 45, "look": "hero"},
        },
        acts={"hero": [{"kind": "headShake", "f": 10}, {"kind": "expr", "f": 12, "expr": "worried"}]},
        shake=[[24, 0.14], [42, 0.0]],
    )

    # 05 CONSEQUENCE (Scene C isolated Glass Overlook): High Angle onto cracking crystal & Girl walking up
    bfx, oln = ShotBuilder.floor_crack(-2, -1, 2, 2, f=10, color="#4dd2ff")
    sb.add_shot(
        "05",
        set_name="scene-c",
        cut=True,
        subject="two:girl,hero",
        shot="high_angle",
        card="Purpose=Vulnerability & cracking consequence | Size=High Angle | Angle=28 deg downward showing floor cracks",
        figs={
            "girl": {"walk": {"via": [[1.6, 0.0, 0.6], spots["c_girl"]], "start": 0, "speed": 0.08}, "facing": 25, "look": "hero"},
            "hero": {"at": spots["c_hero"], "facing": -145, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": 8, "expr": "sad"}],
            "hero": [{"kind": "expr", "f": 20, "expr": "shock"}],
        },
        raw={"blockfx": bfx, "outlines": oln},
    )

    # 06 EMOTIONAL CONFESSION & MERCY: Hero kneels & hands back emerald (happy_tears, in_this_town_sad.m4a loop=false!)
    sb.add_shot(
        "06",
        set_name="scene-c",
        subject="two:hero,girl",
        shot="dolly_zoom",
        fov=54,
        fov_to=36,
        card="Purpose=Heartfelt confession & forgiveness | Size=Dolly Zoom 54->36 framing both | Emotion=regret turning to happy_tears",
        figs={
            "hero": {"at": "prev", "facing": -45, "look": "girl"},
            "girl": {"at": "prev", "facing": 35, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 0, "len": 80}, {"kind": "expr", "f": 10, "expr": "sad"}],
            "girl": [{"kind": "sit", "f": 0, "len": 80}, {"kind": "expr", "f": 42, "expr": "happy_tears"}],
        },
        actions=[
            {"do": "handoff", "from": "hero", "to": "girl", "item": "emerald", "f": 24},
        ],
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
