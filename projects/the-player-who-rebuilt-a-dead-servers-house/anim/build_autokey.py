#!/usr/bin/env python3
"""Shot choreography for `the-player-who-rebuilt-a-dead-servers-house` (22 cues).

Continuity rule: the cast only changes on a SET change (dead-night -> dead-day ->
storm-night -> rebuilt-dawn -> alive-day), which is free, so the film barely cuts.
The geography is identical in every set; only the damage and the light change.
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

DOOR = [-5.5, 0.0, 3.4]          # doorway of HER house
WINDOW = [-4.0, 1.6, 3.4]        # the window he keeps patching
CHEST = [-5.5, 1.0, 0.0]         # her chest inside the house
CHEST_C = [-5.5, 1.4, 0.0]       # chest centre for reach / look targets
HERO = [-1.0, 0.0, 4.6]
STREET = [1.0, 0.0, 6.0]

# night block: hero alone in the graveyard of a server
NIGHT_D = {"hero": {"at": HERO, "facing": -150, "tag": "Hal", "look": WINDOW}}
# day block: a returning doubter arrives
DAY_D = {
    "hero": {"at": HERO, "facing": -150, "tag": "Hal", "look": WINDOW},
    "kane": {"at": [2.6, 0.0, 5.4], "facing": 100, "tag": "Kane", "look": "hero"},
}
# dawn block: the owner walks up the path, the doubter is gone
DAWN_D = {
    "hero": {"at": HERO, "facing": -150, "tag": "Hal", "look": DOOR},
    "wren": {"at": [-6.6, 0.0, 6.2], "facing": -170, "tag": "Wren", "look": "hero"},
}


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "kane": "server_griefer",
        "wren": "server_friend_a",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------- NIGHT BLOCK 01-03 (hero alone) ----------
    # 01 HOOK: dead village at night, one window lit
    sb.add_shot(
        "01",
        set_name="dead-night",
        subject={"at": [-6.0, 1.0, 3.0], "h": 2.2},
        shot="wide",
        elevation=11,
        figs={"hero": {"at": HERO, "facing": -150, "tag": "Hal", "look": WINDOW}},
        acts={"hero": [{"kind": "place", "f": 10, "len": 14}]},
        props=[{"id": "hal-planks", "item": "oak_planks", "at": [-2.4, 0.4, 4.4]}],
        raw={"worldMarks": [{"at": [-4.0, 2.6, 3.4], "text": "online", "color": "#4ade80",
                             "scale": 0.8, "from": 6}]},
    )

    # 02 ONLY ONE HOUSE GETS TOUCHED
    sb.add_shot(
        "02",
        set_name="dead-night",
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": 112, "tag": "Hal", "look": WINDOW},
        },
        acts={
            "hero": [{"kind": "reach", "f": 8, "len": 18, "target": WINDOW},
                     {"kind": "expr", "f": 6, "expr": "sad"}],
        },
        actions=[{"do": "pickup", "who": "hero", "item": "oak_planks",
                  "from": [-2.4, 0.4, 4.4], "f": 8}],
    )

    # 03 SAME BLOCKS, SAME PLACES, NO SIGN
    sb.add_shot(
        "03",
        set_name="dead-night",
        subject={"at": WINDOW, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 112, "tag": "Hal", "look": WINDOW}},
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 20, "target": WINDOW},
                     {"kind": "headDrop", "f": 22, "len": 20}],
        },
        props=[{"id": "patch-plank", "item": "oak_planks", "at": [-4.0, 1.6, 3.6]}],
    )

    # ---------- DAY BLOCK 04-08 (a doubter arrives) ----------
    # 04 "NOBODY IS COMING BACK, MAN"
    sb.add_shot(
        "04",
        set_name="dead-day",
        cut=True,
        subject="group:hero,kane",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"at": HERO, "facing": -150, "tag": "Hal", "look": WINDOW},
            "kane": {"at": [2.6, 0.0, 5.4], "facing": 100, "tag": "Kane", "look": "hero"},
        },
        acts={
            "kane": [{"kind": "talk", "f": 4, "len": 18}, {"kind": "shrug", "f": 22, "len": 16}],
            "hero": [{"kind": "headShake", "f": 18, "len": 20}],
        },
        raw={"chatHud": {"lines": [
            {"f": 4, "sender": "Kane", "senderColor": "#fde047", "text": "nobody's coming back here, man"},
        ]}},
    )

    # 05 MOBS SMASH WHAT HE FIXED
    sb.add_shot(
        "05",
        set_name="dead-day",
        subject={"at": WINDOW, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={
            "hero": {"at": HERO, "facing": -150, "tag": "Hal", "look": WINDOW},
            "kane": {"at": [2.6, 0.0, 5.4], "facing": 100, "tag": "Kane", "look": "hero"},
        },
        acts={
            "kane": [{"kind": "point", "f": 6, "len": 22, "target": WINDOW}],
            "hero": [{"kind": "crouch", "f": 10, "len": 22}],
        },
        raw={"shatter": [{"at": WINDOW, "f": 10, "len": 14, "kind": "glass"}],
             "shake": [{"f": 10, "amp": 0.03, "len": 12}]},
    )

    # 06 BACK THE NEXT MORNING PATCHING THE SAME PANES
    sb.add_shot(
        "06",
        set_name="dead-day",
        subject="hero",
        shot="over_shoulder",
        elevation=5,
        figs={
            "hero": {"at": HERO, "facing": 112, "tag": "Hal", "look": WINDOW},
            "kane": {"at": [2.6, 0.0, 5.4], "facing": 100, "tag": "Kane", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 20, "target": WINDOW},
                     {"kind": "place", "f": 18, "len": 14}],
        },
        props=[{"id": "pane-a", "item": "glass", "at": [-4.2, 1.6, 3.5]},
               {"id": "pane-b", "item": "glass", "at": [-3.6, 1.6, 3.5]}],
    )

    # 07 HER NAME ON THE CHEST LID
    sb.add_shot(
        "07",
        set_name="dead-day",
        cut=True,
        subject={"at": CHEST_C, "h": 1.0},
        shot="closeup",
        elevation=3,
        figs={
            "hero": {"at": [-4.6, 0.0, 1.1], "facing": -160, "tag": "Hal", "look": CHEST_C},
            "kane": walk_path([[2.6, 0.0, 5.4], [-2.0, 0.0, 2.8]], speed=0.16, facing=120,
                              tag="Kane", look=CHEST_C),
        },
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 18, "target": CHEST_C},
                     {"kind": "expr", "f": 10, "expr": "sad"}],
            "kane": [{"kind": "lean", "f": 16, "len": 16}],
        },
        raw={"chests": [{"id": "her-chest", "at": CHEST, "facing": "east",
                         "open": [[0, 0], [0, 0]]}],
             "worldMarks": [{"at": [-5.5, 2.0, 0.0], "text": "WREN", "color": "#f472b6",
                             "scale": 0.9, "from": 8}]},
    )

    # 08 THE CONFESSION: he is the one who broke it
    sb.add_shot(
        "08",
        set_name="dead-day",
        subject="group:hero,kane",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": -68, "tag": "Hal", "look": "kane"},
            "kane": {"at": "prev", "facing": 120, "tag": "Kane", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 8, "len": 26}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "kane": [{"kind": "expr", "f": 20, "expr": "shock"}],
        },
        raw={"chatHud": {"lines": [
            {"f": 12, "sender": "Hal", "senderColor": "#4ade80", "text": "i broke it. three years ago."},
        ]}},
    )

    # ---------- STORM BLOCK 09-12 ----------
    # 09 THE ROOF COMES OFF
    sb.add_shot(
        "09",
        set_name="storm-night",
        cut=True,
        subject={"at": [-6.0, 2.0, 2.0], "h": 2.4},
        shot="wide",
        elevation=12,
        figs={
            "hero": {"at": HERO, "facing": -150, "tag": "Hal", "look": WINDOW},
            "kane": {"at": [2.6, 0.0, 5.4], "facing": 100, "tag": "Kane", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "lookUp", "f": 6, "len": 20}],
            "kane": [{"kind": "backWalk", "f": 10, "len": 16}],
        },
        raw={"storm": {"keys": [[0, 0.55], [30, 0.95]], "rain": 0.82},
             "shatter": [{"at": [-6.0, 4.4, 1.0], "f": 6, "len": 18, "kind": "wood"}],
             "shake": [{"f": 6, "amp": 0.05, "len": 24}]},
    )

    # 10 BOARD BY BOARD, SAME WOOD
    sb.add_shot(
        "10",
        set_name="storm-night",
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": WINDOW},
            "kane": {"at": "prev", "facing": 100, "tag": "Kane", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "place", "f": 6, "len": 14}, {"kind": "place", "f": 20, "len": 14},
                     {"kind": "place", "f": 34, "len": 14}],
            "kane": [{"kind": "armsCrossed", "f": 8, "len": 24}],
        },
        props=[{"id": "beam-a", "item": "oak_planks", "at": [-3.0, 0.4, 4.2]},
               {"id": "beam-b", "item": "oak_planks", "at": [-2.6, 0.4, 4.4]}],
        raw={"storm": {"keys": [[0, 0.95], ["end", 0.6]], "rain": 0.8}},
    )

    # 11 THE CHEST GOES BACK EXACTLY WHERE IT WAS
    sb.add_shot(
        "11",
        set_name="storm-night",
        subject={"at": CHEST_C, "h": 1.0},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": [-4.4, 0.0, 1.6], "facing": -160, "tag": "Hal", "look": CHEST_C}},
        acts={
            "hero": [{"kind": "place", "f": 8, "len": 16},
                     {"kind": "patChest", "f": 26, "len": 14}],
        },
        raw={"chests": [{"id": "her-chest", "at": CHEST, "facing": "east",
                         "open": [[0, 0], [0, 0]]}]},
        cut=True,
    )

    # 12 HE TELLS NOBODY
    sb.add_shot(
        "12",
        set_name="storm-night",
        cut=True,
        subject={"at": [-4.0, 1.0, 4.0], "h": 2.2},
        shot="wide",
        elevation=10,
        figs={
            "hero": walk_path([[-4.6, 0.0, 1.1], [-6.0, 0.0, 1.1], [-6.0, 0.0, 4.4],
                               [-4.0, 0.0, 5.2]], speed=0.10, facing=-150, tag="Hal", look=DOOR),
            "kane": {"at": [2.6, 0.0, 5.4], "facing": 100, "tag": "Kane", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headShake", "f": 10, "len": 20}],
            "kane": [{"kind": "doubleTake", "f": 14, "len": 18}],
        },
        raw={"storm": {"keys": [[0, 0.6], ["end", 0.35]], "rain": 0.5}},
    )

    # ---------- DAWN BLOCK 13-19 (the owner returns) ----------
    # 13 HER NAME APPEARS IN CHAT
    sb.add_shot(
        "13",
        set_name="rebuilt-dawn",
        cut=True,
        subject={"at": DOOR, "h": 1.8},
        shot="wide",
        elevation=8,
        figs={
            "hero": {"at": HERO, "facing": -150, "tag": "Hal", "look": DOOR},
            "wren": walk_path([[-6.6, 0.0, 6.2], [-6.6, 0.0, 4.8]], speed=0.07, facing=-170,
                              tag="Wren", look=DOOR),
        },
        acts={
            "hero": [{"kind": "expr", "f": 8, "expr": "shock"}],
        },
        raw={"chatHud": {"lines": [
            {"f": 4, "text": "Wren joined the game"},
        ]}},
    )

    # 14 SHE STOPS AT THE DOOR AND DOES NOT MOVE
    sb.add_shot(
        "14",
        set_name="rebuilt-dawn",
        subject={"at": DOOR, "h": 1.8},
        shot="three_quarter",
        elevation=5,
        figs={
            "wren": {"at": [-6.6, 0.0, 4.8], "facing": -179, "tag": "Wren", "look": DOOR},
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": "wren"},
        },
        acts={
            "wren": [{"kind": "lookUp", "f": 8, "len": 20}],
            "hero": [{"kind": "expr", "f": 10, "expr": "sad"}],
        },
    )

    # 15 THE HOUSE IS WHOLE. NOTHING IS MISSING
    sb.add_shot(
        "15",
        set_name="rebuilt-dawn",
        subject={"at": [-6.0, 2.0, 3.0], "h": 2.4},
        shot="wide",
        elevation=10,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": DOOR},
            "wren": {"at": "prev", "facing": -179, "tag": "Wren", "look": DOOR},
        },
        acts={
            "wren": [{"kind": "reach", "f": 8, "len": 20, "target": DOOR}],
            "hero": [{"kind": "headShake", "f": 18, "len": 18}],
        },
    )

    # 16 "WHO FIXED MY HOUSE?"
    sb.add_shot(
        "16",
        set_name="rebuilt-dawn",
        subject="group:wren,hero",
        shot="two_shot",
        elevation=5,
        figs={
            "wren": {"at": "prev", "facing": -179, "tag": "Wren", "look": "hero"},
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": "wren"},
        },
        acts={
            "wren": [{"kind": "talk", "f": 4, "len": 18}, {"kind": "expr", "f": 8, "expr": "worried"}],
            "hero": [{"kind": "duck", "f": 14, "len": 16}],
        },
        raw={"chatHud": {"lines": [
            {"f": 6, "sender": "Wren", "senderColor": "#f472b6", "text": "who fixed my house?"},
        ]}},
    )

    # 17 NOBODY ANSWERS, HE IS ALREADY GONE
    sb.add_shot(
        "17",
        set_name="rebuilt-dawn",
        subject={"at": [-3.0, 1.0, 4.0], "h": 2.0},
        shot="wide",
        elevation=10,
        figs={
            "hero": walk_path([[HERO[0], HERO[1], HERO[2]], [3.0, 0.0, 6.6]], speed=0.12,
                              facing=120, tag="Hal", look=STREET),
            "wren": {"at": [-6.6, 0.0, 4.8], "facing": -179, "tag": "Wren", "look": "hero"},
        },
        acts={
            "wren": [{"kind": "expr", "f": 10, "expr": "sad"}],
        },
    )

    # 18 A SIGN BY THE DOOR: THANK YOU
    sb.add_shot(
        "18",
        set_name="rebuilt-dawn",
        subject={"at": [-6.0, 1.0, 4.0], "h": 1.6},
        shot="closeup",
        elevation=3,
        figs={
            "wren": {"at": [-6.6, 0.0, 4.8], "facing": -150, "tag": "Wren", "look": [-5.2, 1.2, 4.2]},
        },
        acts={
            "wren": [{"kind": "place", "f": 8, "len": 16}],
        },
        raw={"signs": [{"at": [-5.2, 0.0, 4.4], "facing": 0, "text": "THANK YOU,\nWHOEVER YOU ARE",
                        "w": 1.6, "h": 0.85, "post": 1.2, "appear": 10, "lit": [[0, 0.95]]}]},
        cut=True,
    )

    # 19 HE READS IT ONCE AND KEEPS WALKING
    sb.add_shot(
        "19",
        set_name="rebuilt-dawn",
        subject="hero",
        shot="over_shoulder",
        elevation=5,
        figs={
            "hero": {"at": [2.4, 0.0, 6.4], "facing": 145, "tag": "Hal", "look": [-5.2, 1.2, 4.4]},
            "wren": {"at": [-6.6, 0.0, 4.8], "facing": -179, "tag": "Wren", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "nod", "f": 8, "n": 1}, {"kind": "backWalk", "f": 20, "len": 18}],
        },
        raw={"signs": [{"at": [-5.2, 0.0, 4.4], "facing": 0, "text": "THANK YOU,\nWHOEVER YOU ARE",
                        "w": 1.6, "h": 0.85, "post": 1.2, "appear": 0, "lit": [[0, 0.95]]}]},
    )

    # ---------- ALIVE DAY BLOCK 20-22 ----------
    # 20 THE VILLAGE FILLING BACK UP
    sb.add_shot(
        "20",
        set_name="alive-day",
        cut=True,
        subject={"at": [-2.0, 1.0, 4.0], "h": 2.4},
        shot="wide",
        elevation=12,
        figs={
            "hero": {"at": [-4.0, 0.0, 6.4], "facing": -150, "tag": "Hal", "look": DOOR},
            "wren": {"at": [-6.6, 0.0, 4.8], "facing": -179, "tag": "Wren", "look": "hero"},
            "kane": {"at": [3.0, 0.0, 5.6], "facing": 100, "tag": "Kane", "look": "hero"},
        },
        acts={
            "kane": [{"kind": "wave", "f": 6, "len": 22}],
            "wren": [{"kind": "expr", "f": 8, "expr": "happy"}],
            "hero": [{"kind": "place", "f": 14, "len": 16}],
        },
        props=[{"id": "fix-planks", "item": "oak_planks", "at": [-3.4, 0.4, 6.0]}],
    )

    # 21 NOT AN UPDATE. ONE GUY.
    sb.add_shot(
        "21",
        set_name="alive-day",
        subject="group:hero,kane",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": "kane"},
            "kane": {"at": "prev", "facing": 100, "tag": "Kane", "look": "hero"},
            "wren": {"at": "prev", "facing": -170, "tag": "Wren", "look": "hero"},
        },
        acts={
            "kane": [{"kind": "thumbsUp", "f": 8, "len": 22}],
            "hero": [{"kind": "shrug", "f": 16, "len": 18}],
        },
    )

    # 22 HE STILL HAS ONE BROKEN HOUSE LEFT TO DO
    sb.add_shot(
        "22",
        set_name="alive-day",
        subject={"at": [-14.0, 1.0, 3.0], "h": 2.2},
        shot="wide",
        elevation=11,
        figs={
            "hero": walk_path([[-4.0, 0.0, 6.4], [-11.0, 0.0, 6.2]], speed=0.12, facing=170,
                              tag="Hal", look=[-16.0, 1.2, 3.4]),
            "wren": {"at": [-6.6, 0.0, 4.8], "facing": 20, "tag": "Wren", "look": "hero"},
            "kane": {"at": [3.0, 0.0, 5.6], "facing": 110, "tag": "Kane", "look": "hero"},
        },
        acts={
            "wren": [{"kind": "wave", "f": 8, "len": 22}],
            "kane": [{"kind": "nod", "f": 12, "n": 2}],
        },
        raw={"endToast": {"f": 18, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
