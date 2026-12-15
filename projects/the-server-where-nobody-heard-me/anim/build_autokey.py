#!/usr/bin/env python3
"""Shot choreography builder for `the-server-where-nobody-heard-me` (edit shots, acts, and FX freely!)."""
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
    cast = build_cast({
        "hero": "server_hero",
        "owner": "server_owner",
        "friend": "server_friend_a",
        "griefer": "server_griefer",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # 01 HOOK: Echo joins spawn, crouches hello, never speaks.
    sb.add_shot(
        "01",
        set_name="spawn",
        subject="hero",
        shot="three_quarter",
        elevation=6,
        figs={
            "hero": {"at": [-0.5, 0.0, 4.8], "facing": -20, "tag": "Echo", "look": "friend"},
            "friend": {"at": [1.5, 0.0, 4.8], "facing": 40, "tag": "Sunny", "look": "hero"},
            "griefer": {"at": [3.0, 0.0, 5.2], "facing": 35, "tag": "Kai", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 10, "len": 28, "n": 2}],
            "friend": [{"kind": "wave", "f": 8, "len": 24}],
            "griefer": [{"kind": "expr", "f": 14, "expr": "worried"}],
        },
        raw={
            "chatHud": {"lines": [
                {"f": 4, "text": "Echo joined the game"},
                {"f": 18, "sender": "Sunny", "senderColor": "#fde047", "text": "hi!"},
            ]},
        },
    )

    # 02 MISUNDERSTANDING: Kai mocks the silence; Echo walks away hurt.
    sb.add_shot(
        "02",
        set_name="spawn",
        subject="two:hero,griefer",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": walk_path(["prev", [2.0, 0.0, 5.0]], speed=0.06, facing=-50, tag="Echo", look="griefer"),
            "griefer": {"at": "prev", "facing": 45, "tag": "Kai", "look": "hero"},
            "friend": {"at": "prev", "facing": 25, "tag": "Sunny", "look": "hero"},
        },
        acts={
            "griefer": [{"kind": "point", "f": 14, "target": [2.0, 1.1, 5.0], "len": 26}, {"kind": "expr", "f": 10, "expr": "angry"}],
            "hero": [{"kind": "expr", "f": 16, "expr": "sad"}],
        },
        raw={
            "worldMarks": [{"at": [2.0, 2.5, 5.0], "text": "?", "color": "#ffffff", "scale": 1.2, "from": 8}],
            "chatHud": {"lines": [
                {"f": 6, "sender": "Kai", "senderColor": "#fca5a5", "text": "why so quiet?"},
                {"f": 22, "sender": "Kai", "senderColor": "#fca5a5", "text": "lol no mic"},
            ]},
        },
    )

    # 03 CLUE: Owner finds the sign by the cabin. Echo is deaf, not rude.
    sb.add_shot(
        "03",
        set_name="spawn",
        cut=True,
        subject="owner",
        shot="over_shoulder",
        elevation=6,
        figs={
            "owner": {"at": [11.2, 0.0, 4.6], "facing": -160.6, "tag": "Owner", "look": [12.4, 1.2, 1.2]},
            "hero": {"at": [12.9, 0.0, 4.8], "facing": 45, "tag": "Echo", "look": "owner"},
        },
        acts={
            "owner": [{"kind": "badge", "f": 14, "len": 36, "badge": "!"}, {"kind": "expr", "f": 18, "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "sad"}],
        },
        raw={
            "signs": [{"at": [12.4, 0.0, 1.2], "facing": 0, "text": "I'm deaf", "w": 1.9, "h": 0.9, "post": 1.4, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
            "chatHud": {"lines": [{"f": 10, "sender": "Owner", "senderColor": "#ffd84d", "text": "oh..."}]},
        },
    )

    # 04 HEARTBREAK: No voice. Just a nod and happy tears.
    sb.add_shot(
        "04",
        set_name="spawn",
        subject="face:hero",
        shot="reaction_closeup",
        figs={
            "hero": {"at": "prev", "facing": 15, "tag": "Echo", "look": "owner"},
            "owner": {"at": "prev", "facing": -35, "tag": "Owner", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 10, "expr": "happy_tears"}],
            "owner": [{"kind": "nod", "f": 16, "n": 2}],
        },
    )

    # 05 RALLY: New rules on the spawn signs; everyone crouches hello.
    sb.add_shot(
        "05",
        set_name="spawn",
        cut=True,
        subject={"targets": ["hero", "owner", "friend"], "pad": 2.4},
        shot="high_angle",
        elevation=28,
        figs={
            "hero": {"at": [-0.2, 0.0, 4.8], "facing": -10, "tag": "Echo"},
            "owner": {"at": [1.8, 0.0, 4.8], "facing": 25, "tag": "Owner", "look": "hero"},
            "friend": {"at": [-2.2, 0.0, 4.8], "facing": -25, "tag": "Sunny", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 14, "len": 32, "n": 3}],
            "owner": [{"kind": "crouch", "f": 14, "len": 32, "n": 3}],
            "friend": [{"kind": "crouch", "f": 14, "len": 32, "n": 3}],
        },
        raw={
            "signs": [
                {"at": [0.0, 0.0, 1.8], "facing": 0, "text": "VOICE CHAT\nOPTIONAL", "w": 2.1, "h": 0.9, "post": 1.6, "planks": "block/oak_planks", "lit": [[0, 0.95]]},
                {"at": [2.6, 0.0, 1.8], "facing": 0, "text": "KINDNESS\nREQUIRED", "w": 1.9, "h": 0.9, "post": 1.6, "planks": "block/birch_planks", "lit": [[0, 0.95]]},
            ],
            "chatHud": {"lines": [{"f": 12, "sender": "Owner", "senderColor": "#ffd84d", "text": "welcome home"}]},
        },
    )

    # 06 PAYOFF: The whole server says hello the same way and invites the next player.
    sb.add_shot(
        "06",
        set_name="spawn",
        subject="two:hero,owner",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": 0, "tag": "Echo"},
            "owner": {"at": "prev", "facing": 15, "tag": "Owner", "look": "hero"},
            "friend": {"at": "prev", "facing": -15, "tag": "Sunny", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "wave", "f": 8, "len": 30}, {"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "crouch", "f": 20, "len": 20, "n": 2}],
            "owner": [{"kind": "thumbsUp", "f": 12, "len": 32}],
            "friend": [{"kind": "wave", "f": 10, "len": 30}],
        },
        raw={
            "signs": [{"at": [0.0, 0.0, 1.8], "facing": 0, "text": "WELCOME HOME", "w": 2.2, "h": 0.9, "post": 1.6, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
            "endToast": {"f": 16, "text": "Subscribed"},
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
