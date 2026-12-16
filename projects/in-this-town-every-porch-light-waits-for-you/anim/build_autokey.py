#!/usr/bin/env python3
"""Shot choreography builder for `in-this-town-every-porch-light-waits-for-you` (edit shots, acts, and FX freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    cast = build_cast({
        "hero": "itt_hero",
        "girl": "itt_girl",
        "rival": "itt_rival",
        "eld1": "villager_librarian",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=proj_dir.name)

    # 01 HOOK: Immediate town curse on glass + open doorway action
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="two:hero,girl",
        shot="three_quarter",
        elevation=6,
        figs={
            "hero": {"at": spots["a_hero"], "facing": -75, "look": "girl"},
            "girl": {"at": spots["a_girl"], "facing": 85, "look": "hero"},
            "eld1": {"at": spots["a_eld1"], "facing": 70, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "point", "f": 8, "target": [-17.5, 0.0, 4.6], "len": 24}, {"kind": "expr", "f": 10, "expr": "worried"}],
            "girl": [{"kind": "talk", "f": 4, "len": 30}],
        },
        raw={
            "doors": [{"at": spots["a_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}],
            "worldMarks": [{"at": [-17.0, 2.3, 4.5], "text": "?", "color": "#38bdf8", "scale": 1.15, "from": 8}],
        },
    )

    # 02 PROMISE HANDOFF: Sister hands glowing emerald cleanly across
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="two:hero,girl",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": walk_path(["prev", [-17.4, 0.0, 4.5]], speed=0.05, facing=-85, look="girl"),
            "girl": {"at": "prev", "facing": 85, "look": "hero"},
            "eld1": {"at": "prev", "facing": 75, "look": "hero"},
        },
        acts={
            "girl": [{"kind": "present", "f": 6, "len": 24, "target": [-17.4, 1.1, 4.5]}, {"kind": "expr", "f": 14, "expr": "happy"}],
            "hero": [{"kind": "reach", "f": 12, "len": 22, "target": spots["a_girl"]}, {"kind": "nod", "f": 24, "n": 2}],
        },
        props=[{"id": "emerald-gem", "item": "emerald", "heldBy": "hero"}],
    )

    # 03 DARK GATE THREAT: Rival demands emerald while hero freezes
    sb.add_shot(
        "03",
        set_name="scene-b",
        cut=True,
        subject="two:hero,rival",
        shot="over_shoulder",
        elevation=6,
        figs={
            "hero": {"at": spots["b_hero"], "facing": -85, "look": "rival"},
            "rival": walk_path([[54.6, 0.0, 4.7], spots["b_rival"]], speed=0.06, facing=85, look="hero"),
        },
        acts={
            "rival": [{"kind": "point", "f": 10, "target": spots["b_hero"], "len": 28}, {"kind": "expr", "f": 8, "expr": "angry"}],
            "hero": [{"kind": "headDrop", "f": 12, "len": 24}, {"kind": "expr", "f": 10, "expr": "worried"}],
        },
        props=[{"id": "emerald-gem", "item": "emerald", "heldBy": "hero"}],
    )

    # 04 THE LIE: Headshake & talk while hiding the gem
    sb.add_shot(
        "04",
        set_name="scene-b",
        subject="two:hero,rival",
        shot="hero",
        elevation=6,
        figs={
            "hero": {"at": "prev", "facing": -55, "look": "rival"},
            "rival": {"at": "prev", "facing": 85, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 32}, {"kind": "headShake", "f": 12}, {"kind": "expr", "f": 8, "expr": "worried"}],
            "rival": [{"kind": "armsCrossed", "f": 8, "len": 30}],
        },
        props=[{"id": "emerald-gem", "item": "emerald", "heldBy": "hero"}],
    )

    # 05 GLASS CRACK REVEAL: Overlook cracks beneath them as sister arrives
    bfx, outs = ShotBuilder.floor_crack(90, 3, 93, 5, f=10, color="#38bdf8", tap_step=4)
    sb.add_shot(
        "05",
        set_name="scene-c",
        cut=True,
        subject={"targets": ["hero", "girl"], "pad": 1.6},
        shot="high_angle",
        elevation=20,
        figs={
            "hero": {"at": spots["c_hero"], "facing": -85, "look": "girl"},
            "girl": walk_path([[95.0, 0.0, 4.6], spots["c_girl"]], speed=0.075, facing=85, look="hero"),
        },
        acts={
            "hero": [{"kind": "panicJump", "f": 14, "len": 12}, {"kind": "expr", "f": 12, "expr": "shock"}],
            "girl": [{"kind": "expr", "f": 16, "expr": "sad"}],
        },
        raw={"blockfx": bfx, "outlines": outs},
    )

    # 06 WARM REUNION: Hero kneels & hands back emerald -> happy tears!
    sb.add_shot(
        "06",
        set_name="scene-c",
        subject="two:hero,girl",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": -85, "look": "girl"},
            "girl": {"at": "prev", "facing": 85, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 4, "len": 20}, {"kind": "present", "f": 16, "len": 26, "target": spots["c_girl"]}],
            "girl": [{"kind": "expr", "f": 18, "expr": "happy_tears"}, {"kind": "nod", "f": 22, "n": 2}],
        },
        raw={"items": [slide_item_across("emerald", [91.2, 1.1, 4.5], [92.8, 1.1, 4.5], f=16, toss=6)]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
