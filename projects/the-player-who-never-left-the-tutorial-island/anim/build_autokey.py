#!/usr/bin/env python3
"""Shot choreography for `the-player-who-never-left-the-tutorial-island` (22 cues).

Arlo is the only figure on screen. The second character is a voice in the chat
log that never changes its three sentences, because it is somebody typing by
hand on the mainland.

Cuts are spent only where the camera must genuinely jump: the tree insert, the
barrel insert, the log-pile survey, and the three set changes.

Sets: island-day (01-12) -> island-dusk (13-15) -> island-night (16-18)
      -> sea-night (19-22)
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

TREE = [-6.0, 1.6, -7.0]        # the one tree, step one
TREE_BASE = [-6.0, 0.8, -7.0]
BARREL = [2.0, 1.0, 1.0]
PILE = [6.0, 1.2, 1.0]
SIGN = [7.0, 2.2, 1.2]
EDGE = [0.0, 0.8, 9.6]          # where the boat should have been

ARLO_START = [0.0, 0.0, 9.4]
ARLO = [0.0, 0.0, 4.6]
ARLO_TREE = [-2.4, 0.0, -3.2]
ARLO_BARREL = [1.0, 0.0, 3.6]
ARLO_PILE = [3.6, 0.0, 4.0]
ARLO_SIGN = [5.6, 0.0, 3.2]
ARLO_EDGE = [0.0, 0.0, 9.4]
TYPIST = [-2.0, 0.0, 29.0]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "typist": "server_owner",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: STEP ONE (island-day) ----------------
    # 01 four years on a tutorial island, still on step one
    sb.add_shot(
        "01",
        set_name="island-day",
        subject={"at": [0.0, 1.6, 2.0], "h": 3.6},
        shot="wide",
        elevation=8,
        figs={"hero": walk_path([ARLO_START, ARLO], speed=0.09,
                                facing=180, tag="Arlo", look=TREE)},
        acts={"hero": [{"kind": "lookUp", "f": 14, "len": 26}]},
        raw={"chatHud": {"lines": [
          {"f": 2, "sender": "Tutorial", "senderColor": "#7dd3fc", "text": "Punch the tree to collect wood."},
        ]}},
    )

    # 02 the voice is still explaining the controls
    sb.add_shot(
        "02",
        set_name="island-day",
        subject={"at": TREE_BASE, "h": 2.0},
        shot="medium",
        elevation=4,
        figs={"hero": walk_path([ARLO, [-0.6, 0.0, 0.4], [-3.6, 0.0, -1.6], ARLO_TREE],
                                speed=0.11, facing=225, tag="Arlo", look=TREE)},
        acts={"hero": [{"kind": "mine", "f": 40, "len": 22}]},
        props=[{"id": "arlo-axe", "item": "wooden_axe", "heldBy": "hero"}],
    )

    # 03 it has explained it eleven thousand times  [CUT 1]
    sb.add_shot(
        "03",
        set_name="island-day",
        cut=True,
        subject={"at": TREE, "h": 1.1},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": ARLO_TREE, "facing": 225, "tag": "Arlo", "look": TREE}},
        acts={"hero": [{"kind": "tap", "f": 4, "len": 10},
                       {"kind": "tap", "f": 18, "len": 10},
                       {"kind": "tap", "f": 32, "len": 10},
                       {"kind": "expr", "f": 48, "expr": "neutral"}]},
        props=[{"id": "arlo-axe", "item": "wooden_axe", "heldBy": "hero"}],
        raw={"worldMarks": [{"at": [-6.0, 3.0, -7.0], "text": "11,000x",
                             "color": "#7dd3fc", "scale": 0.44, "from": 16}]},
    )

    # 04 everyone else spawned here and sailed away
    sb.add_shot(
        "04",
        set_name="island-day",
        subject={"at": [0.0, 1.4, 6.0], "h": 3.2},
        shot="high_angle",
        elevation=14,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Arlo", "look": TREE}},
        acts={"hero": [{"kind": "shrug", "f": 8, "len": 24}]},
        raw={"worldMarks": [{"at": [0.0, 2.2, 10.4], "text": "harbour: 0 boats",
                             "color": "#f87171", "scale": 0.42, "from": 12}]},
    )

    # 05 he said he wanted to get it right first
    sb.add_shot(
        "05",
        set_name="island-day",
        subject={"at": [-2.4, 1.3, -1.4], "h": 1.9},
        shot="three_quarter",
        elevation=5,
        figs={"hero": {"at": "prev", "facing": 200, "tag": "Arlo", "look": TREE}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 26},
                       {"kind": "nod", "f": 38, "len": 18}]},
    )

    # 06 so the voice kept teaching, the same words
    sb.add_shot(
        "06",
        set_name="island-day",
        subject={"at": [-2.4, 2.4, 2.0], "h": 3.0},
        shot="low_angle",
        elevation=2,
        figs={"hero": {"at": "prev", "facing": 190, "tag": "Arlo", "look": TREE}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 24}]},
        raw={"chatHud": {"lines": [
          {"f": 4, "sender": "Tutorial", "senderColor": "#7dd3fc", "text": "Punch the tree to collect wood."},
          {"f": 22, "sender": "Tutorial", "senderColor": "#7dd3fc", "text": "Punch the tree to collect wood."},
        ]}},
    )

    # 07 punch the tree, collect the wood
    sb.add_shot(
        "07",
        set_name="island-day",
        subject={"at": [-4.4, 1.3, -4.4], "h": 1.8},
        shot="over_shoulder",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": 225, "tag": "Arlo", "look": TREE}},
        acts={"hero": [{"kind": "mine", "f": 4, "len": 26},
                       {"kind": "mine", "f": 34, "len": 24}]},
        props=[{"id": "arlo-axe", "item": "wooden_axe", "heldBy": "hero"}],
        raw={"items": [{"item": "oak_log", "from": TREE, "land": [-3.6, 0.0, -2.6],
                        "f": 20, "arc": 0.8}]},
    )

    # 08 four years of the same three sentences
    sb.add_shot(
        "08",
        set_name="island-day",
        subject={"at": [-2.4, 1.0, -2.6], "h": 1.4},
        shot="detail",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 225, "tag": "Arlo", "look": TREE}},
        acts={"hero": [{"kind": "mine", "f": 6, "len": 22},
                       {"kind": "sigh", "f": 32, "len": 22}]},
        props=[{"id": "arlo-axe", "item": "wooden_axe", "heldBy": "hero"}],
    )

    # ---------------- BLOCK 2: THE ISLAND (island-day) ----------------
    # 09 one tree, one workbench, one chest
    sb.add_shot(
        "09",
        set_name="island-day",
        subject={"at": [2.0, 1.6, 5.0], "h": 3.4},
        shot="wide",
        elevation=7,
        figs={"hero": walk_path([ARLO_TREE, ARLO_PILE], speed=0.09,
                                facing=-46, tag="Arlo", look=BARREL)},
        acts={"hero": [{"kind": "point", "f": 26, "len": 22, "target": BARREL}]},
    )

    # 10 the chest is empty, he has never used it  [CUT 2]
    sb.add_shot(
        "10",
        set_name="island-day",
        cut=True,
        subject={"at": BARREL, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": ARLO_BARREL, "facing": 195, "tag": "Arlo", "look": BARREL}},
        acts={"hero": [{"kind": "reach", "f": 8, "len": 20, "target": BARREL},
                       {"kind": "expr", "f": 30, "expr": "worried"}]},
        raw={"worldMarks": [{"at": [2.0, 1.9, 1.0], "text": "empty",
                             "color": "#94a3b8", "scale": 0.4, "from": 22}]},
    )

    # 11 every log he punches goes into a pile
    sb.add_shot(
        "11",
        set_name="island-day",
        subject={"at": PILE, "h": 2.2},
        shot="medium",
        elevation=4,
        figs={"hero": walk_path([ARLO_BARREL, ARLO_PILE], speed=0.09,
                                facing=180, tag="Arlo", look=PILE)},
        acts={"hero": [{"kind": "place", "f": 24, "len": 20, "target": PILE},
                       {"kind": "place", "f": 48, "len": 18, "target": PILE}]},
        props=[{"id": "arlo-log", "item": "oak_log", "heldBy": "hero"}],
    )

    # 12 four thousand logs, not one crafting table  [CUT 3]
    sb.add_shot(
        "12",
        set_name="island-day",
        cut=True,
        subject={"at": [6.0, 1.4, 4.0], "h": 3.0},
        shot="high_angle",
        elevation=13,
        figs={"hero": {"at": ARLO_PILE, "facing": 185, "tag": "Arlo", "look": PILE}},
        acts={"hero": [{"kind": "headDrop", "f": 10, "len": 26}]},
        raw={"worldMarks": [{"at": [6.0, 3.2, 1.0], "text": "4,012 logs / 0 tables",
                             "color": "#fbbf24", "scale": 0.4, "from": 10}]},
    )

    # ---------------- BLOCK 3: BOAT (island-dusk) ----------------
    # 13 the tutorial never moved past step one  [CUT 4 = set change]
    sb.add_shot(
        "13",
        set_name="island-dusk",
        cut=True,
        subject={"at": SIGN, "h": 1.6},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": ARLO_SIGN, "facing": 195, "tag": "Arlo", "look": SIGN}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 24},
                       {"kind": "expr", "f": 34, "expr": "worried"}]},
    )

    # 14 then he walked to the water and the boat was gone
    sb.add_shot(
        "14",
        set_name="island-dusk",
        subject={"at": EDGE, "h": 2.2},
        shot="low_angle",
        elevation=1,
        figs={"hero": walk_path([ARLO_SIGN, ARLO_EDGE], speed=0.09,
                                facing=0, tag="Arlo", look=[0.0, 0.4, 15.0])},
        acts={"hero": [{"kind": "expr", "f": 30, "expr": "shock"}]},
        raw={"items": [{"item": "oak_boat", "from": [0.0, 0.0, 11.0], "land": [0.0, 0.0, 11.0],
                        "f": 0, "until": 62}],
             "worldMarks": [{"at": [0.0, 1.6, 11.4], "text": "gone",
                             "color": "#fb7185", "scale": 0.46, "from": 62}]},
    )

    # 15 there is no boat. there has never been a boat
    sb.add_shot(
        "15",
        set_name="island-dusk",
        subject={"at": [0.0, 0.5, 12.0], "h": 1.1},
        shot="detail",
        elevation=2,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Arlo", "look": [0.0, 0.4, 15.0]}},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"worldMarks": [{"at": [0.0, 1.2, 13.0], "text": "no boat",
                             "color": "#fb7185", "scale": 0.5, "from": 6}]},
    )

    # ---------------- BLOCK 4: THE VOICE (island-night) ----------------
    # 16 the tutorial voice is not a server feature  [CUT 5 = set change]
    sb.add_shot(
        "16",
        set_name="island-night",
        cut=True,
        subject={"at": ARLO_EDGE, "h": 1.9},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": ARLO_EDGE, "facing": 0, "tag": "Arlo", "look": [0.0, 0.6, 15.0]}},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "worried"},
                       {"kind": "headShake", "f": 18, "len": 24}]},
        raw={"chatHud": {"lines": [
          {"f": 4, "sender": "Tutorial", "senderColor": "#7dd3fc", "text": "Punch the tree to collect wood."},
        ]}},
    )

    # 17 it is another player, typing it by hand
    sb.add_shot(
        "17",
        set_name="island-night",
        subject={"at": [0.0, 2.2, 5.0], "h": 2.6},
        shot="over_shoulder",
        elevation=6,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Arlo", "look": TYPIST},
              "typist": {"at": TYPIST, "facing": 180, "tag": "mainland", "look": [0.0, 1.0, 9.4]}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 26},
                       {"kind": "expr", "f": 34, "expr": "shock"}],
              "typist": [{"kind": "tap", "f": 8, "len": 12},
                         {"kind": "tap", "f": 26, "len": 12},
                         {"kind": "tap", "f": 44, "len": 12}]},
        raw={"chatHud": {"lines": [
          {"f": 4, "sender": "Tutorial", "senderColor": "#7dd3fc", "text": "Punch the tree..."},
          {"f": 18, "sender": "Tutorial", "senderColor": "#7dd3fc", "text": "Punch the tree to collect wood."},
        ]},
             "worldMarks": [{"at": [0.0, 3.6, 8.0], "text": "typing...",
                             "color": "#7dd3fc", "scale": 0.4, "from": 30}]},
    )

    # 18 for four years, to keep him there
    sb.add_shot(
        "18",
        set_name="island-night",
        subject={"at": [0.0, 1.6, 9.4], "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 8, "tag": "Arlo", "look": "cam"},
              "typist": {"at": "prev", "facing": 180, "tag": "mainland", "look": [0.0, 1.0, 9.4]}},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "angry"},
                       {"kind": "headDrop", "f": 14, "len": 26},
                       {"kind": "expr", "f": 44, "expr": "sad"}]},
    )

    # ---------------- BLOCK 5: SWIM (sea-night) ----------------
    # 19 Arlo swam out that night  [CUT 6 = set change]
    sb.add_shot(
        "19",
        set_name="sea-night",
        cut=True,
        subject={"at": [0.0, 1.2, 4.0], "h": 3.0},
        shot="wide",
        elevation=7,
        figs={"hero": walk_path([[-1.0, 0.0, -12.0], [0.4, 0.0, 10.0]], speed=0.09,
                                facing=0, tag="Arlo", look=[0.0, 1.0, 24.0])},
        acts={"hero": [{"kind": "expr", "f": 30, "expr": "sad"}]},
    )

    # 20 the island is behind him now
    sb.add_shot(
        "20",
        set_name="sea-night",
        subject={"at": [-1.0, 1.4, -14.0], "h": 2.6},
        shot="high_angle",
        elevation=12,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Arlo", "look": [0.0, 1.0, 24.0]}},
        acts={"hero": [{"kind": "armsUp", "f": 10, "len": 24}]},
        raw={"worldMarks": [{"at": [-1.0, 2.6, -17.0], "text": "the logs are still stacked",
                             "color": "#fbbf24", "scale": 0.4, "from": 8}]},
    )

    # 21 the voice is still typing, with nobody to answer
    sb.add_shot(
        "21",
        set_name="sea-night",
        subject={"at": [-1.0, 1.8, -16.0], "h": 2.0},
        shot="low_angle",
        elevation=2,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Arlo", "look": [0.0, 1.0, 24.0]}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 24}]},
        raw={"chatHud": {"lines": [
          {"f": 4, "sender": "Tutorial", "senderColor": "#7dd3fc", "text": "Punch the tree to collect wood."},
        ]},
             "worldMarks": [{"at": [-1.0, 3.4, -18.0], "text": "still typing",
                             "color": "#7dd3fc", "scale": 0.42, "from": 16}]},
    )

    # 22 nothing on the island changed
    sb.add_shot(
        "22",
        set_name="sea-night",
        subject={"at": [-1.0, 1.2, -16.0], "h": 1.2},
        shot="dutch",
        elevation=3,
        roll=5,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Arlo", "look": [0.0, 1.0, 24.0]}},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"worldMarks": [{"at": [-1.0, 1.6, -18.0], "text": "4 years / 1 step",
                             "color": "#f87171", "scale": 0.5, "from": 4},
                            {"at": [-1.0, 3.0, -18.0], "text": "Subscribe",
                             "color": "#7dd3fc", "scale": 0.44, "from": 18}],
             "endToast": {"f": 26, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
