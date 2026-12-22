#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-waiting-at-the-nether-portal` (22 cues).

Tao is the only figure for the first third. Dara arrives at cue 04 as a watcher and
never speaks to him — she only counts. The portal frame is the second character:
short and cold, then one block taller, then lit and waiting.

Sets: plaza-day (01-03, 09-12) -> plaza-night (04-08, 16-18)
      -> plaza-rain (13-15) -> plaza-open (19-22)
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

FRAME = [0.0, 1.4, 0.0]          # centre of the unfinished portal frame
FRAME_LOW = [0.0, 0.6, 0.0]      # the gap where the last block goes
LINTEL = [0.0, 3.0, 0.0]         # the top of the frame
SIGN = [3.0, 2.0, 0.4]           # the rule, written on a post

TAO = [-1.6, 0.0, 4.6]
DARA = [-3.0, 0.0, 4.6]
DARA_FAR = [-5.4, 0.0, 6.4]
TAO_BACK = [-0.8, 0.0, 3.8]
PLAZA = [0.0, 0.0, 6.2]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "friend": "server_friend_a",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: SUNDAY (plaza-day) ----------------
    # 01 ninety seconds a week, never builds anything
    sb.add_shot(
        "01",
        set_name="plaza-day",
        subject={"at": [0.0, 1.4, 2.0], "h": 3.4},
        shot="wide",
        elevation=6,
        figs={"hero": walk_path([[-1.8, 0.0, 7.6], TAO], speed=0.1,
                                facing=180, tag="Tao", look=FRAME)},
        acts={"hero": [{"kind": "lookUp", "f": 20, "len": 24}]},
        raw={"chatHud": {"lines": [
            {"f": 2, "sender": "Tao", "senderColor": "#fbbf24", "text": "brb"},
        ]}},
    )
    # 02 straight to the portal, straight back
    sb.add_shot(
        "02",
        set_name="plaza-day",
        cut=True,
        subject={"at": FRAME, "h": 1.6},
        shot="low_angle",
        elevation=2,
        figs={"hero": walk_path([[-1.6, 0.0, 4.6], [1.8, 0.0, 2.8]], speed=0.1,
                                facing=160, tag="Tao", look=FRAME)},
        acts={"hero": [{"kind": "expr", "f": 18, "expr": "neutral"}]},
    )
    # 03 two years of Sundays
    sb.add_shot(
        "03",
        set_name="plaza-day",
        cut=True,
        subject={"at": [-1.0, 1.0, 4.6], "h": 1.9},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": TAO, "facing": 178, "tag": "Tao", "look": FRAME}},
        acts={"hero": [{"kind": "headDrop", "f": 6, "len": 24},
                       {"kind": "sigh", "f": 34, "len": 22}]},
    )

    # ---------------- BLOCK 2: WATCH (plaza-night) ----------------
    # 04 Dara asked him once what he does over there
    sb.add_shot(
        "04",
        set_name="plaza-night",
        cut=True,
        subject={"at": [-2.4, 1.1, 4.4], "h": 2.2},
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": {"at": TAO, "facing": 180, "tag": "Tao", "look": FRAME},
            "friend": {"at": DARA, "facing": 172, "tag": "Dara", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "shrug", "f": 10, "len": 20}],
            "friend": [{"kind": "talk", "f": 4, "len": 22},
                       {"kind": "lean", "f": 28, "len": 22}],
        },
    )
    # 05 he said nothing, and said it too fast
    sb.add_shot(
        "05",
        set_name="plaza-night",
        subject={"at": [1.6, 1.5, 4.6], "h": 1.5},
        shot="over_shoulder",
        elevation=4,
        figs={
            "hero": {"at": "prev", "facing": 180, "tag": "Tao", "look": FRAME},
            "friend": {"at": "prev", "facing": 172, "tag": "Dara", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "worried"},
                     {"kind": "headShake", "f": 14, "len": 20}],
            "friend": [{"kind": "doubleTake", "f": 26, "len": 18}],
        },
    )
    # 06 so she stayed up one Sunday to watch
    sb.add_shot(
        "06",
        set_name="plaza-night",
        cut=True,
        subject={"at": [0.0, 1.6, 2.0], "h": 3.4},
        shot="high_angle",
        elevation=13,
        figs={
            "hero": {"at": TAO, "facing": 180, "tag": "Tao", "look": FRAME},
            "friend": {"at": DARA_FAR, "facing": 160, "tag": "Dara", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "lookUp", "f": 6, "len": 26}],
            "friend": [{"kind": "crouch", "f": 8, "len": 30}],
        },
    )
    # 07 ninety seconds, in and back out
    sb.add_shot(
        "07",
        set_name="plaza-night",
        cut=True,
        subject={"at": FRAME, "h": 2.4},
        shot="dutch",
        elevation=6,
        roll=5,
        figs={
            "hero": walk_path([[TAO[0], 0.0, TAO[2]], [1.8, 0.0, 2.8]], speed=0.11,
                              facing=160, tag="Tao", look=FRAME),
            "friend": {"at": "prev", "facing": 160, "tag": "Dara", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 20, "expr": "sad"}],
            "friend": [{"kind": "duck", "f": 6, "len": 24}],
        },
    )
    # 08 one obsidian block missing from his inventory
    sb.add_shot(
        "08",
        set_name="plaza-night",
        cut=True,
        subject={"at": [-1.2, 1.2, 3.4], "h": 1.8},
        shot="closeup",
        elevation=3,
        figs={
            "hero": {"at": [-1.4, 0.0, 2.6], "facing": 180, "tag": "Tao", "look": FRAME_LOW},
            "friend": {"at": DARA, "facing": 150, "tag": "Dara", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "place", "f": 8, "len": 18, "target": FRAME_LOW}],
            "friend": [{"kind": "expr", "f": 22, "expr": "shock"}],
        },
        props=[{"id": "tao-obsidian", "item": "obsidian", "heldBy": "hero"}],
        raw={"items": [{"item": "obsidian", "from": [-1.4, 1.2, 2.6], "land": [0.0, 0.9, 0.4],
                        "f": 12, "arc": 0.6}],
             "worldMarks": [{"at": [0.5, 1.2, 0.6], "text": "-1 obsidian",
                             "color": "#a78bfa", "scale": 0.42, "from": 20}]},
    )

    # ---------------- BLOCK 3: FRAME (plaza-day) ----------------
    # 09 there is no second portal out here
    sb.add_shot(
        "09",
        set_name="plaza-day",
        cut=True,
        subject={"at": [0.0, 1.6, 3.0], "h": 3.2},
        shot="wide",
        elevation=7,
        figs={"hero": {"at": [2.4, 0.0, 5.0], "facing": 195, "tag": "Tao", "look": FRAME}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 24, "target": FRAME}]},
    )
    # 10 just a half-finished frame, cold, four blocks tall
    sb.add_shot(
        "10",
        set_name="plaza-day",
        subject={"at": FRAME, "h": 2.6},
        shot="low_angle",
        elevation=1,
        figs={"hero": {"at": "prev", "facing": 195, "tag": "Tao", "look": FRAME}},
        acts={"hero": [{"kind": "armsCrossed", "f": 10, "len": 26}]},
        raw={"worldMarks": [{"at": [0.0, 3.6, 0.0], "text": "unfinished",
                             "color": "#94a3b8", "scale": 0.44, "from": 14}]},
    )
    # 11 every Sunday he places one block and walks back
    sb.add_shot(
        "11",
        set_name="plaza-day",
        cut=True,
        subject={"at": [-1.4, 1.2, 2.6], "h": 1.7},
        shot="three_quarter",
        elevation=4,
        figs={"hero": {"at": [-1.4, 0.0, 2.2], "facing": 180, "tag": "Tao", "look": FRAME_LOW}},
        acts={"hero": [{"kind": "place", "f": 6, "len": 20, "target": FRAME_LOW},
                       {"kind": "expr", "f": 30, "expr": "neutral"}]},
        props=[{"id": "tao-obsidian", "item": "obsidian", "heldBy": "hero"}],
        raw={"items": [{"item": "obsidian", "from": [-1.4, 1.2, 2.2], "land": [0.0, 1.0, 0.4],
                        "f": 12, "arc": 0.5}]},
    )
    # 12 one obsidian a week, for two years
    sb.add_shot(
        "12",
        set_name="plaza-day",
        cut=True,
        subject={"at": [0.0, 0.7, 1.8], "h": 1.2},
        shot="detail",
        elevation=2,
        figs={"hero": {"at": "prev", "facing": 186, "tag": "Tao", "look": FRAME_LOW}},
        acts={"hero": [{"kind": "reach", "f": 8, "len": 20, "target": FRAME_LOW}]},
        raw={"worldMarks": [{"at": [1.4, 1.0, 0.6], "text": "104 weeks",
                             "color": "#fbbf24", "scale": 0.44, "from": 10}]},
    )

    # ---------------- BLOCK 4: BROTHER (plaza-rain) ----------------
    # 13 his brother built this server
    sb.add_shot(
        "13",
        set_name="plaza-rain",
        cut=True,
        subject={"at": [3.0, 2.0, 2.4], "h": 2.2},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": [1.8, 0.0, 4.2], "facing": 210, "tag": "Tao", "look": SIGN}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 24},
                       {"kind": "reach", "f": 26, "len": 16, "target": SIGN},
                       {"kind": "talk", "f": 46, "len": 20}]},
    )
    # 14 never leave a portal unfinished
    sb.add_shot(
        "14",
        set_name="plaza-rain",
        subject={"at": SIGN, "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 210, "tag": "Tao", "look": SIGN}},
        acts={"hero": [{"kind": "handsBehindBack", "f": 6, "len": 26}]},
        raw={"worldMarks": [{"at": [3.0, 2.6, 0.5], "text": "NEVER LEAVE IT UNFINISHED",
                             "color": "#f87171", "scale": 0.36, "from": 8}]},
    )
    # 15 his brother died before he finished it
    sb.add_shot(
        "15",
        set_name="plaza-rain",
        cut=True,
        subject={"at": [0.0, 1.5, 3.2], "h": 3.0},
        shot="high_angle",
        elevation=12,
        figs={"hero": {"at": "prev", "facing": 200, "tag": "Tao", "look": FRAME}},
        acts={"hero": [{"kind": "kneel", "f": 10, "len": 30},
                       {"kind": "headDrop", "f": 44, "len": 24}]},
    )

    # ---------------- BLOCK 5: COUNT (plaza-night) ----------------
    # 16 Dara worked it out from the inventory logs
    sb.add_shot(
        "16",
        set_name="plaza-night",
        cut=True,
        subject={"at": [-3.0, 1.3, 5.2], "h": 1.9},
        shot="medium",
        elevation=4,
        figs={
            "friend": {"at": DARA, "facing": 150, "tag": "Dara", "look": "cam"},
            "hero": {"at": TAO_BACK, "facing": 182, "tag": "Tao", "look": FRAME},
        },
        acts={
            "friend": [{"kind": "lookHands", "f": 6, "len": 26},
                       {"kind": "expr", "f": 32, "expr": "worried"}],
            "hero": [{"kind": "lookUp", "f": 8, "len": 24}],
        },
        raw={"chatHud": {"lines": [
            {"f": 6, "sender": "Dara", "senderColor": "#fde047", "text": "/invsee Tao"},
        ]}},
    )
    # 17 two years of Sundays, one hundred and four blocks
    sb.add_shot(
        "17",
        set_name="plaza-night",
        subject={"at": [0.0, 1.0, 4.0], "h": 2.0},
        shot="over_shoulder",
        elevation=5,
        figs={
            "friend": {"at": "prev", "facing": 168, "tag": "Dara", "look": FRAME},
            "hero": {"at": "prev", "facing": 182, "tag": "Tao", "look": FRAME},
        },
        acts={
            "friend": [{"kind": "lookHands", "f": 6, "len": 30}],
            "hero": [{"kind": "lean", "f": 10, "len": 28}],
        },
        raw={"worldMarks": [{"at": [1.6, 2.2, 0.6], "text": "104",
                             "color": "#fbbf24", "scale": 0.5, "from": 12}]},
    )
    # 18 the frame was one block short, and he knew it
    sb.add_shot(
        "18",
        set_name="plaza-night",
        cut=True,
        subject={"at": FRAME_LOW, "h": 1.5},
        shot="detail",
        elevation=2,
        figs={},
        raw={"worldMarks": [{"at": [0.0, 1.4, 0.4], "text": "1 short",
                             "color": "#f87171", "scale": 0.46, "from": 8}]},
    )

    # ---------------- BLOCK 6: OPEN (plaza-open) ----------------
    # 19 last Sunday he placed the final block and lit it
    sb.add_shot(
        "19",
        set_name="plaza-open",
        cut=True,
        subject={"at": [0.0, 1.6, 2.6], "h": 3.2},
        shot="wide",
        elevation=6,
        figs={"hero": {"at": [-1.4, 0.0, 2.4], "facing": 180, "tag": "Tao", "look": FRAME_LOW}},
        acts={"hero": [{"kind": "place", "f": 6, "len": 20, "target": FRAME_LOW},
                       {"kind": "backWalk", "f": 30, "len": 22}]},
        props=[{"id": "tao-obsidian", "item": "obsidian", "heldBy": "hero"}],
        raw={"worldMarks": [{"at": [0.0, 3.8, 0.0], "text": "FINISHED",
                             "color": "#c084fc", "scale": 0.48, "from": 18}]},
    )
    # 20 then he stood on the spawn side and did not log out
    sb.add_shot(
        "20",
        set_name="plaza-open",
        cut=True,
        subject={"at": [-1.6, 1.2, 4.6], "h": 1.8},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": TAO, "facing": 180, "tag": "Tao", "look": FRAME}},
        acts={"hero": [{"kind": "armsCrossed", "f": 8, "len": 30},
                       {"kind": "expr", "f": 40, "expr": "sad"}]},
        raw={"chatHud": {"lines": [
            {"f": 4, "sender": "Tao", "senderColor": "#fbbf24", "text": "im here"},
        ]}},
    )
    # 21 the portal has been open for three weeks
    sb.add_shot(
        "21",
        set_name="plaza-open",
        cut=True,
        subject={"at": FRAME, "h": 2.8},
        shot="low_angle",
        elevation=1,
        figs={"hero": {"at": "prev", "facing": 184, "tag": "Tao", "look": FRAME}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 28}]},
        raw={"worldMarks": [{"at": [1.8, 2.0, 0.4], "text": "3 weeks open",
                             "color": "#c084fc", "scale": 0.42, "from": 10}]},
    )
    # 22 nobody has come through. Subscribe
    sb.add_shot(
        "22",
        set_name="plaza-open",
        cut=True,
        subject={"at": FRAME, "h": 1.2},
        shot="dutch",
        elevation=3,
        roll=-4,
        figs={},
        raw={"worldMarks": [{"at": [0.0, 1.5, 0.4], "text": "still waiting",
                             "color": "#c084fc", "scale": 0.5, "from": 4},
                            {"at": [0.0, 3.4, 0.4], "text": "0 through",
                             "color": "#f87171", "scale": 0.4, "from": 18}],
             "endToast": {"f": 24, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
