#!/usr/bin/env python3
"""5-shot 10-second story: The One Block Bridge (server-lore, vanilla faces)."""
from __future__ import annotations
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from safecraft import ShotBuilder

PROJ = Path(__file__).resolve().parents[1]
BRIDGE = [5, 6, 7, 8]


def main() -> None:
    cast = {
        "hero": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
        "brother": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
        "friend1": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
        "friend2": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
        "friend3": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
        "friend4": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
    }
    sb = ShotBuilder("server-lore", cast=cast, default_set="cliff", slug=PROJ.name)
    EDGE = [4.5, -0.3, 3.5]

    # 01 HOOK: brother stranded on sky island, hero at broken bridge edge (wide two-shot)
    sb.add_shot(
        "01",
        set_name="cliff",
        subject="two:hero,brother",
        shot="two_shot",
        elevation=10,
        azimuth=-10,
        figs={
            "hero": {"at": [0.4, 0.0, 3.5], "facing": -45, "tag": "Alex", "look": "brother"},
            "brother": {"at": [10.4, 0.0, 3.5], "facing": 45, "tag": "Sam", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "panicJump", "f": 6, "len": 18}, {"kind": "armsUp", "f": 14, "len": 22}, {"kind": "expr", "f": 4, "expr": "worried"}],
            "brother": [{"kind": "wave", "f": 8, "len": 28}, {"kind": "expr", "f": 6, "expr": "worried"}],
        },
        raw={"chatHud": {"lines": [
            {"f": 4, "text": "Sam was stranded on a sky island."},
            {"f": 18, "sender": "Sam", "senderColor": "#fde047", "text": "Alex!! the bridge broke!"},
        ]}},
    )

    # 02 BROKEN BRIDGE + ONE BLOCK: wide on the gap, then hero shows his last block
    sb.add_shot(
        "02",
        set_name="cliff",
        subject="hero",
        shot="three_quarter",
        elevation=7,
        azimuth=-24,
        sub_shots=[
            {"shot": "wide", "subject": {"at": [5.5, 0.4, 3.0], "h": 2.6}, "start": 0},
            {"shot": "three_quarter", "subject": "hero", "start": "@left", "move": "cut"},
        ],
        figs={
            "hero": {"at": "prev", "facing": -35, "tag": "Alex", "look": "cam"},
            "brother": {"at": "prev", "facing": 45, "tag": "Sam", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 6, "len": 16}, {"kind": "present", "f": "@left", "len": 24}, {"kind": "expr", "f": 8, "expr": "worried"}],
            "brother": [{"kind": "wave", "f": 10, "len": 20}],
        },
        raw={"held": {"hero": [{"f": 0, "item": "dirt"}]}},
    )

    # 03 ONE BLOCK PLACED: hero on the stub places the block, still a gap remains
    sb.add_shot(
        "03",
        set_name="cliff",
        cut=True,
        subject="two:hero,brother",
        shot="wide",
        elevation=12,
        azimuth=-8,
        figs={
            "hero": {"at": [3.5, 0.0, 3.5], "facing": -72, "tag": "Alex", "look": EDGE},
            "brother": {"at": "prev", "facing": 45, "tag": "Sam", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "place", "f": "@placed", "len": 20, "target": EDGE}, {"kind": "headDrop", "f": "@still", "len": 22}, {"kind": "expr", "f": 6, "expr": "worried"}],
            "brother": [{"kind": "reach", "f": 10, "len": 24, "target": [4.5, 1.0, 3.5]}, {"kind": "expr", "f": 8, "expr": "worried"}],
        },
        raw={
            "held": {"hero": [{"f": 0, "item": "dirt"}, {"f": "@placed", "item": None}]},
            "waves": [{"cells": [[4, -1, 3, "@placed+4"]], "f0": "@placed", "f1": "@placed+4", "from": "air", "to": "cliff-one"}],
            "bursts": [{"f": "@placed+4", "at": [4.5, 0.4, 3.5], "colors": ["#8a5a3b", "#b98a5a", "#ffffff"], "n": 10}],
        },
    )

    # 04 THE SERVER: friends throw their blocks; bridge fills block by block
    friends = ("friend1", "friend2", "friend3", "friend4")
    throw_frames = {"friend1": 6, "friend2": 13, "friend3": 20, "friend4": 27}
    sb.add_shot(
        "04",
        set_name="cliff-one",
        cut=True,
        subject={"box": [[-4.0, 0.0, 0.0], [11.5, 2.4, 6.0]]},
        shot="high_angle",
        elevation=22,
        azimuth=-14,
        figs={
            "hero": {"at": "prev", "facing": -60, "tag": "Alex", "look": [6.5, 0.5, 3.5]},
            "brother": {"at": "prev", "facing": 45, "tag": "Sam", "look": "hero"},
            "friend1": {"at": [-1.0, 0.0, 1.6], "facing": -70, "tag": "Mia", "look": "hero"},
            "friend2": {"at": [-1.4, 0.0, 5.2], "facing": -75, "tag": "Leo", "look": "hero"},
            "friend3": {"at": [-2.6, 0.0, 2.8], "facing": -65, "tag": "Zoe", "look": "hero"},
            "friend4": {"at": [-2.8, 0.0, 4.8], "facing": -70, "tag": "Max", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "armsUp", "f": 16, "len": 26}, {"kind": "expr", "f": 12, "expr": "excited"}],
            "brother": [{"kind": "wave", "f": 20, "len": 26}, {"kind": "expr", "f": 18, "expr": "happy"}],
            "friend1": [{"kind": "throw", "f": 6, "len": 16}, {"kind": "expr", "f": 4, "expr": "excited"}],
            "friend2": [{"kind": "throw", "f": 13, "len": 16}, {"kind": "expr", "f": 8, "expr": "excited"}],
            "friend3": [{"kind": "throw", "f": 20, "len": 16}, {"kind": "expr", "f": 12, "expr": "excited"}],
            "friend4": [{"kind": "throw", "f": 27, "len": 16}, {"kind": "expr", "f": 16, "expr": "excited"}],
        },
        raw={
            "held": {
                "friend1": [{"f": 0, "item": "dirt"}, {"f": 8, "item": None}],
                "friend2": [{"f": 0, "item": "dirt"}, {"f": 15, "item": None}],
                "friend3": [{"f": 0, "item": "dirt"}, {"f": 22, "item": None}],
                "friend4": [{"f": 0, "item": "dirt"}, {"f": 29, "item": None}],
            },
            "items": [
                {"item": "dirt", "from": [-1.0, 1.3, 1.8], "land": [5.5, 0.25, 3.5], "f": 8, "dur": 10},
                {"item": "dirt", "from": [-1.4, 1.3, 5.0], "land": [6.5, 0.25, 3.5], "f": 15, "dur": 10},
                {"item": "dirt", "from": [-2.6, 1.3, 3.0], "land": [7.5, 0.25, 3.5], "f": 22, "dur": 10},
                {"item": "dirt", "from": [-2.8, 1.3, 4.6], "land": [8.5, 0.25, 3.5], "f": 29, "dur": 10},
            ],
            "waves": [{"cells": [[5, -1, 3, 18], [6, -1, 3, 25], [7, -1, 3, 32], [8, -1, 3, 39]], "f0": 18, "f1": 39, "from": "air", "to": "cliff-full"}],
            "bursts": [
                {"f": 18, "at": [5.5, 0.4, 3.5], "colors": ["#8a5a3b", "#b98a5a", "#ffffff"], "n": 8},
                {"f": 25, "at": [6.5, 0.4, 3.5], "colors": ["#8a5a3b", "#b98a5a", "#ffffff"], "n": 8},
                {"f": 32, "at": [7.5, 0.4, 3.5], "colors": ["#8a5a3b", "#b98a5a", "#ffffff"], "n": 8},
                {"f": 39, "at": [8.5, 0.4, 3.5], "colors": ["#8a5a3b", "#b98a5a", "#ffffff"], "n": 8},
            ],
            "chatHud": {"lines": [{"f": 6, "sender": "Mia", "senderColor": "#fde047", "text": "throwing blocks!"}]},
        },
    )

    # 05 SUNSET PAYOFF: bridge built, brothers together on it, server friends cheering behind
    sb.add_shot(
        "05",
        set_name="cliff-sunset",
        cut=True,
        subject="two:hero,brother",
        shot="low_angle",
        elevation=8,
        azimuth=-12,
        figs={
            "hero": {"at": [5.5, 0.0, 3.5], "facing": -55, "tag": "Alex", "look": "brother"},
            "brother": {"at": [6.9, 0.0, 3.5], "facing": 50, "tag": "Sam", "look": "hero"},
            "friend1": {"at": [-1.0, 0.0, 1.6], "facing": -45, "tag": "Mia", "look": "hero"},
            "friend2": {"at": [-1.4, 0.0, 5.2], "facing": -45, "tag": "Leo", "look": "hero"},
            "friend3": {"at": [-2.6, 0.0, 2.8], "facing": -45, "tag": "Zoe", "look": "hero"},
            "friend4": {"at": [-2.8, 0.0, 4.8], "facing": -45, "tag": "Max", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "wave", "f": 6, "len": 26}, {"kind": "reach", "f": 22, "len": 20, "target": [6.3, 1.1, 3.5]}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "brother": [{"kind": "thumbsUp", "f": 10, "len": 24}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "friend1": [{"kind": "armsUp", "f": 8, "len": 28}],
            "friend2": [{"kind": "wave", "f": 10, "len": 26}],
            "friend3": [{"kind": "thumbsUp", "f": 10, "len": 24}],
            "friend4": [{"kind": "wave", "f": 10, "len": 26}],
        },
        raw={
            "worldMarks": [{"at": [6.2, 2.25, 3.5], "text": "home", "color": "#4ade80", "scale": 0.9, "from": 8}],
            "endToast": {"f": 14, "text": "Subscribed"},
        },
    )

    sb.write(PROJ)


if __name__ == "__main__":
    main()
