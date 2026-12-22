#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-the-lighthouse-on-for-everyone-who-left` (22 cues).

Halen climbs the lighthouse every night and lights it for everyone who left.
A traveller asks why he keeps it lit. He refuses to let her take a turn.

Sets: hill-day (01-04, 07, 19, 22) -> hill-night (05-06, 08, 10, 12, 14, 20)
      -> lamp-room (09, 11, 15-18) -> valley (13) -> valley-lit (21)
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

HALEN = [1.8, 0.0, 5.2]
HALEN_DOOR = [3.4, 0.0, 3.6]
LAMP = [0.0, 2.4, 0.0]
LAMP_HI = [0.0, 15.0, 0.0]
TOWER_BASE = [0.0, 2.0, 0.0]
STRANGER = [-2.2, 0.0, 6.0]
STRANGER_ROOM = [-3.0, 0.0, 3.0]
HALEN_ROOM = [2.6, 0.0, 3.0]
WINDOW_ROOM = [-8.0, 2.6, 9.4]
HOUSE_WINDOW = [5.0, 1.2, 2.0]
HALF_TOWER = [11.0, 2.4, -6.0]
VALLEY_FLOOR = [0.0, 0.0, 8.0]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "stranger": "server_owner",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: THE RULE (hill-day) ----------------
    # 01 every night he climbs and lights it for everyone who left
    sb.add_shot(
        "01",
        set_name="hill-night",
        subject={"at": [0.0, 2.4, 12.0], "h": 5.4},
        shot="wide",
        elevation=11,
        figs={"hero": {"at": HALEN, "facing": 180, "tag": "Halen", "look": TOWER_BASE}},
        acts={"hero": [{"kind": "point", "f": 10, "len": 24, "target": LAMP_HI},
                       {"kind": "expr", "f": 40, "expr": "neutral"}]},
        raw={"worldMarks": [{"at": [0.0, 17.4, 0.0], "text": "every night",
                             "color": "#fbbf24", "scale": 0.46, "from": 10}]},
    )

    # 02 nobody asked him to. there is nobody left to ask
    sb.add_shot(
        "02",
        set_name="hill-day",
        subject={"at": HALEN, "h": 1.8},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Halen", "look": "cam"}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 24},
                       {"kind": "shrug", "f": 34, "len": 18}]},
        raw={"worldMarks": [{"at": [0.0, 3.4, 3.2], "text": "nobody", "color": "#94a3b8",
                             "scale": 0.4, "from": 12}]},
    )

    # 03 four hundred and six nights
    sb.add_shot(
        "03",
        set_name="hill-day",
        subject={"at": [2.4, 1.6, 6.4], "h": 1.6},
        shot="three_quarter",
        elevation=5,
        figs={"hero": {"at": "prev", "facing": 150, "tag": "Halen", "look": LAMP_HI}},
        acts={"hero": [{"kind": "lookUp", "f": 8, "len": 26},
                       {"kind": "nod", "f": 36, "len": 16}]},
        raw={"worldMarks": [{"at": [0.0, 4.0, 4.4], "text": "406 nights", "color": "#7dd3fc",
                             "scale": 0.44, "from": 10}]},
    )

    # 04 the lighthouse stands on the highest hill on the server
    sb.add_shot(
        "04",
        set_name="hill-day",
        cut=True,
        subject={"at": [0.0, 3.0, 18.0], "h": 6.4},
        shot="low_angle",
        elevation=3,
        figs={},
        raw={"worldMarks": [{"at": [0.0, 19.0, 0.0], "text": "highest point", "color": "#fbbf24",
                             "scale": 0.46, "from": 10}]},
    )

    # ---------------- BLOCK 2: THE VIEW (hill-night) ----------------
    # 05 from the top he can see the whole map
    sb.add_shot(
        "05",
        set_name="hill-night",
        cut=True,
        subject={"at": HALEN, "h": 2.2},
        shot="medium",
        elevation=6,
        figs={"hero": {"at": HALEN, "facing": 180, "tag": "Halen", "look": LAMP_HI}},
        acts={"hero": [{"kind": "lookUp", "f": 8, "len": 30},
                       {"kind": "climb", "f": 34, "len": 22}]},
    )

    # 06 the rule is simple: if one person is still out there, the light stays on
    sb.add_shot(
        "06",
        set_name="hill-night",
        subject={"at": [0.0, 2.6, 8.0], "h": 5.0},
        shot="high_angle",
        elevation=14,
        figs={"hero": {"at": "prev", "walk": {"via": ["prev", HALEN_DOOR]},
                        "facing": 200, "tag": "Halen", "look": LAMP_HI}},
        acts={"hero": [{"kind": "talk", "f": 20, "len": 24},
                       {"kind": "point", "f": 46, "len": 20, "target": LAMP_HI}]},
    )

    # 07 so he climbs. every night. same stairs. same lamp
    sb.add_shot(
        "07",
        set_name="hill-night",
        cut=True,
        subject={"at": [3.6, 1.4, 5.0], "h": 2.0},
        shot="over_shoulder",
        elevation=5,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Halen", "look": TOWER_BASE}},
        acts={"hero": [{"kind": "crouch", "f": 6, "len": 22},
                       {"kind": "lift", "f": 30, "len": 20}]},
        raw={"worldMarks": [{"at": [0.0, 4.2, 3.6], "text": "same stairs", "color": "#94a3b8",
                             "scale": 0.4, "from": 16}]},
    )

    # 08 last winter a traveller came up the hill, following the beam
    sb.add_shot(
        "08",
        set_name="hill-night",
        cut=True,
        subject={"at": [0.0, 2.0, 12.0], "h": 4.6},
        shot="wide",
        elevation=9,
        figs={"hero": {"at": HALEN_DOOR, "facing": 180, "tag": "Halen", "look": TOWER_BASE},
              "stranger": {"at": STRANGER, "facing": 160, "tag": "traveller", "look": TOWER_BASE}},
        acts={"hero": [{"kind": "expr", "f": 8, "expr": "neutral"}],
              "stranger": [{"kind": "wave", "f": 10, "len": 22}]},
        raw={"worldMarks": [{"at": [0.0, 6.4, 4.0], "text": "last winter", "color": "#7dd3fc",
                             "scale": 0.42, "from": 8}]},
    )

    # ---------------- BLOCK 3: THE QUESTION (lamp-room) ----------------
    # 09 she asked him where the harbour was  [CUT 2 = set change]
    sb.add_shot(
        "09",
        set_name="lamp-room",
        cut=True,
        subject={"at": HALEN_ROOM, "h": 1.9},
        shot="two_shot",
        elevation=5,
        figs={"hero": {"at": HALEN_ROOM, "facing": 90, "tag": "Halen", "look": STRANGER_ROOM},
              "stranger": {"at": STRANGER_ROOM, "facing": -90, "tag": "traveller", "look": HALEN_ROOM}},
        acts={"stranger": [{"kind": "talk", "f": 8, "len": 24}],
              "hero": [{"kind": "headShake", "f": 34, "len": 18}]},
    )

    # 10 he said there is no harbour. this light is not for boats
    sb.add_shot(
        "10",
        set_name="hill-night",
        cut=True,
        subject={"at": LAMP_HI, "h": 2.4},
        shot="low_angle",
        elevation=3,
        figs={"hero": {"at": HALEN_DOOR, "facing": 180, "tag": "Halen", "look": LAMP_HI}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 26},
                       {"kind": "point", "f": 38, "len": 18, "target": LAMP_HI}]},
    )

    # 11 she asked him what it was for, then
    sb.add_shot(
        "11",
        set_name="lamp-room",
        cut=True,
        subject={"at": STRANGER_ROOM, "h": 1.6},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 90, "tag": "Halen", "look": STRANGER_ROOM},
              "stranger": {"at": STRANGER_ROOM, "facing": -90, "tag": "traveller", "look": HALEN_ROOM}},
        acts={"stranger": [{"kind": "talk", "f": 6, "len": 24},
                           {"kind": "expr", "f": 34, "expr": "worried"}]},
    )

    # 12 he pointed at the valley. there is nothing down there now
    sb.add_shot(
        "12",
        set_name="hill-night",
        cut=True,
        subject={"at": [0.0, 2.4, 9.0], "h": 4.8},
        shot="high_angle",
        elevation=15,
        figs={"hero": {"at": HALEN_DOOR, "facing": 10, "tag": "Halen", "look": [0.0, 0.0, 20.0]}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 28, "target": [0.0, 0.0, 22.0]}]},
    )

    # ---------------- BLOCK 4: THE VALLEY (valley) ----------------
    # 13 just foundations. a half-built tower. a farm with no farmer  [CUT 4 = set change]
    sb.add_shot(
        "13",
        set_name="valley",
        cut=True,
        subject={"at": [0.0, 2.2, 14.0], "h": 4.0},
        shot="wide",
        elevation=10,
        figs={},
        raw={"worldMarks": [{"at": [11.0, 5.2, -6.0], "text": "unfinished", "color": "#94a3b8",
                             "scale": 0.42, "from": 14},
                            {"at": [-13.0, 2.6, 8.0], "text": "no farmer", "color": "#94a3b8",
                             "scale": 0.42, "from": 30}]},
    )

    # 14 he said he lights it so they know the way back is still open
    sb.add_shot(
        "14",
        set_name="hill-night",
        cut=True,
        subject={"at": HALEN_DOOR, "h": 1.9},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": HALEN_DOOR, "facing": 186, "tag": "Halen", "look": "cam"}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 26},
                       {"kind": "palms", "f": 34, "len": 22}]},
    )

    # ---------------- BLOCK 5: THE REFUSAL (lamp-room) ----------------
    # 15 she stayed that night. and the next. she learned the stairs  [CUT 6 = set change]
    sb.add_shot(
        "15",
        set_name="lamp-room",
        cut=True,
        subject={"at": [0.0, 1.8, 7.0], "h": 3.0},
        shot="two_shot",
        elevation=6,
        figs={"hero": {"at": HALEN_ROOM, "facing": 90, "tag": "Halen", "look": STRANGER_ROOM},
              "stranger": {"at": STRANGER_ROOM, "facing": -90, "tag": "traveller", "look": HALEN_ROOM}},
        acts={"stranger": [{"kind": "lookUp", "f": 8, "len": 24},
                           {"kind": "nod", "f": 34, "len": 18}],
              "hero": [{"kind": "expr", "f": 8, "expr": "neutral"}]},
    )

    # 16 on the ninth morning she asked if she could take a turn at the lamp
    sb.add_shot(
        "16",
        set_name="lamp-room",
        subject={"at": STRANGER_ROOM, "h": 1.7},
        shot="over_shoulder",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": 90, "tag": "Halen", "look": STRANGER_ROOM},
              "stranger": {"at": STRANGER_ROOM, "facing": -90, "tag": "traveller", "look": HALEN_ROOM}},
        acts={"stranger": [{"kind": "talk", "f": 8, "len": 24},
                           {"kind": "reach", "f": 36, "len": 20, "target": [0.0, 2.2, 0.0]}]},
    )

    # 17 he said no. not because he did not trust her
    sb.add_shot(
        "17",
        set_name="lamp-room",
        subject={"at": HALEN_ROOM, "h": 1.8},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": HALEN_ROOM, "facing": 90, "tag": "Halen", "look": STRANGER_ROOM},
              "stranger": {"at": "prev", "facing": -90, "tag": "traveller", "look": HALEN_ROOM}},
        acts={"hero": [{"kind": "headShake", "f": 8, "len": 22},
                       {"kind": "talk", "f": 34, "len": 22}]},
    )

    # 18 because the night he misses is the night somebody decides not to come back
    sb.add_shot(
        "18",
        set_name="lamp-room",
        subject={"at": [0.0, 2.0, 6.0], "h": 3.2},
        shot="dutch",
        elevation=5,
        roll=5,
        figs={"hero": {"at": HALEN_ROOM, "facing": 59, "tag": "Halen", "look": WINDOW_ROOM},
              "stranger": {"at": "prev", "facing": -90, "tag": "traveller", "look": HALEN_ROOM}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 26},
                       {"kind": "headDrop", "f": 36, "len": 20}],
              "stranger": [{"kind": "expr", "f": 30, "expr": "sad"}]},
        raw={"worldMarks": [{"at": [0.0, 4.6, 2.4], "text": "not one night", "color": "#fb7185",
                             "scale": 0.42, "from": 26}]},
    )

    # ---------------- BLOCK 6: THE WINDOW (valley-lit) ----------------
    # 19 she left in the spring. she did not say where  [CUT 8 = set change]
    sb.add_shot(
        "19",
        set_name="hill-day",
        cut=True,
        subject={"at": [0.0, 2.2, 10.0], "h": 4.4},
        shot="wide",
        elevation=9,
        figs={"hero": {"at": HALEN, "facing": 180, "tag": "Halen", "look": TOWER_BASE}},
        acts={"hero": [{"kind": "expr", "f": 8, "expr": "sad"},
                       {"kind": "headDrop", "f": 30, "len": 26}]},
        raw={"worldMarks": [{"at": [0.0, 5.0, 5.0], "text": "spring", "color": "#94a3b8",
                             "scale": 0.42, "from": 12}]},
    )

    # 20 he still climbs. four hundred and six nights became nine hundred
    sb.add_shot(
        "20",
        set_name="hill-night",
        cut=True,
        subject={"at": [0.0, 2.8, 11.0], "h": 5.2},
        shot="low_angle",
        elevation=3,
        figs={"hero": {"at": HALEN_DOOR, "facing": 180, "tag": "Halen", "look": LAMP_HI}},
        acts={"hero": [{"kind": "climb", "f": 10, "len": 34},
                       {"kind": "lookUp", "f": 48, "len": 20}]},
        raw={"worldMarks": [{"at": [0.0, 7.0, 4.0], "text": "900 nights", "color": "#7dd3fc",
                             "scale": 0.44, "from": 22}]},
    )

    # 21 and every night, one small window down in the valley lights up too  [CUT 9 = set change]
    sb.add_shot(
        "21",
        set_name="valley-lit",
        cut=True,
        subject={"at": HOUSE_WINDOW, "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={},
        raw={"worldMarks": [{"at": [5.0, 3.4, 2.0], "text": "still there", "color": "#fbbf24",
                             "scale": 0.42, "from": 18}]},
    )

    # 22 subscribe. he is not lighting it for nobody  [CUT 10 = set change]
    sb.add_shot(
        "22",
        set_name="hill-day",
        cut=True,
        subject={"at": [0.0, 2.0, 8.0], "h": 2.6},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": HALEN, "facing": 180, "tag": "Halen", "look": "cam"}},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "happy_tears"},
                       {"kind": "wave", "f": 26, "len": 22}]},
        raw={"worldMarks": [{"at": [0.0, 4.6, 3.0], "text": "somebody came back", "color": "#7dd3fc",
                             "scale": 0.44, "from": 6},
                            {"at": [0.0, 6.0, 3.0], "text": "Subscribe", "color": "#7dd3fc",
                             "scale": 0.44, "from": 22}],
             "endToast": {"f": 30, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
