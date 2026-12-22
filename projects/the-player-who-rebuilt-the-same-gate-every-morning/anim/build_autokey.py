#!/usr/bin/env python3
"""Shot choreography for `the-player-who-rebuilt-the-same-gate-every-morning` (22 cues).

Wren rebuilds a gate every morning. Somebody knocks it down every night. The
somebody is the village elder, and she has been doing it carefully, on purpose,
to turn travellers back from a road that ends in nothing.

Sets: gate-day (01-07, 19, 21-22) -> gate-night (08-11, 15-18)
      -> gate-down (12-14) -> road-gone (20)
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

WREN = [1.6, 0.0, 4.6]
WREN_HIDE = [6.4, 0.0, 2.4]
GATE_MID = [0.0, 1.4, 0.0]
GATE_TOP = [0.0, 5.0, 0.0]
ELDER = [-1.4, 0.0, 2.6]
PILE = [10.0, 1.2, 6.2]
PILE_STAND = [9.0, 0.0, 4.8]
PLANK = [3.4, 0.4, 1.6]
ROAD_END = [0.0, 1.2, 52.0]
ROAD_PAST = [0.0, 1.4, 7.0]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "elder": "server_owner",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: THE ROUTINE (gate-day) ----------------
    # 01 a gate rebuilt every morning, knocked down every night
    sb.add_shot(
        "01",
        set_name="gate-day",
        subject={"at": [0.0, 1.6, 8.0], "h": 3.6},
        shot="wide",
        elevation=8,
        figs={"hero": {"at": WREN, "facing": 180, "tag": "Wren", "look": GATE_MID}},
        acts={"hero": [{"kind": "place", "f": 12, "len": 22, "target": GATE_MID},
                       {"kind": "place", "f": 40, "len": 20, "target": GATE_MID}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
        raw={"worldMarks": [{"at": [0.0, 7.6, 0.0], "text": "every morning",
                             "color": "#fbbf24", "scale": 0.44, "from": 10}]},
    )

    # 02 three years, seven thousand mornings
    sb.add_shot(
        "02",
        set_name="gate-day",
        subject={"at": GATE_MID, "h": 1.6},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Wren", "look": GATE_MID}},
        acts={"hero": [{"kind": "place", "f": 8, "len": 20, "target": GATE_MID},
                       {"kind": "expr", "f": 32, "expr": "neutral"}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
        raw={"worldMarks": [{"at": [0.0, 3.0, 0.6], "text": "7,000x",
                             "color": "#7dd3fc", "scale": 0.42, "from": 16}]},
    )

    # 03 so this morning he did not rebuild it
    sb.add_shot(
        "03",
        set_name="gate-day",
        subject={"at": [3.0, 1.4, 5.2], "h": 1.9},
        shot="three_quarter",
        elevation=5,
        figs={"hero": {"at": WREN, "facing": 168, "tag": "Wren", "look": GATE_TOP}},
        acts={"hero": [{"kind": "lookUp", "f": 8, "len": 24},
                       {"kind": "headShake", "f": 34, "len": 18}]},
    )

    # 04 the gate is the only way into the village
    sb.add_shot(
        "04",
        set_name="gate-day",
        subject={"at": [0.0, 1.8, 10.0], "h": 3.4},
        shot="high_angle",
        elevation=13,
        figs={"hero": {"at": "prev", "facing": 168, "tag": "Wren", "look": GATE_MID}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 22, "target": GATE_MID}]},
    )

    # 05 every plank is hand-cut, he could build it blind
    sb.add_shot(
        "05",
        set_name="gate-day",
        subject={"at": PLANK, "h": 1.2},
        shot="detail",
        elevation=2,
        figs={"hero": {"at": "prev", "facing": 168, "tag": "Wren", "look": PLANK}},
        acts={"hero": [{"kind": "lookHands", "f": 8, "len": 22}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
    )

    # 06 the village asked him to stop
    sb.add_shot(
        "06",
        set_name="gate-day",
        subject={"at": [0.0, 1.3, 6.0], "h": 2.2},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": 190, "tag": "Wren", "look": "cam"}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 24},
                       {"kind": "expr", "f": 34, "expr": "worried"}]},
    )

    # 07 he said a gate that gets rebuilt is still a gate
    sb.add_shot(
        "07",
        set_name="gate-day",
        subject={"at": [-2.0, 1.2, 3.0], "h": 1.8},
        shot="low_angle",
        elevation=2,
        figs={"hero": {"at": "prev", "facing": 150, "tag": "Wren", "look": GATE_TOP}},
        acts={"hero": [{"kind": "talk", "f": 6, "len": 26},
                       {"kind": "nod", "f": 38, "len": 16}]},
    )

    # ---------------- BLOCK 2: THE NIGHT (gate-night) ----------------
    # 08 at two in the morning, footsteps on the road  [CUT 1 = set change]
    sb.add_shot(
        "08",
        set_name="gate-night",
        cut=True,
        subject={"at": [0.0, 1.4, 7.0], "h": 3.2},
        shot="wide",
        elevation=7,
        figs={"hero": {"at": WREN_HIDE, "facing": 200, "tag": "Wren", "look": GATE_MID}},
        acts={"hero": [{"kind": "crouch", "f": 8, "len": 34}]},
        raw={"worldMarks": [{"at": [0.0, 4.4, 4.0], "text": "2:00 AM",
                             "color": "#94a3b8", "scale": 0.42, "from": 8}]},
    )

    # 09 it was not a griefer. it was not a mob
    sb.add_shot(
        "09",
        set_name="gate-night",
        subject={"at": [-4.0, 1.4, 3.4], "h": 1.6},
        shot="over_shoulder",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": 200, "tag": "Wren", "look": ELDER}},
        acts={"hero": [{"kind": "crouch", "f": 8, "len": 30},
                       {"kind": "expr", "f": 40, "expr": "worried"}]},
    )

    # 10 it was the village elder, with an axe
    sb.add_shot(
        "10",
        set_name="gate-night",
        subject={"at": ELDER, "h": 1.9},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": "prev", "facing": 200, "tag": "Wren", "look": ELDER},
              "elder": {"at": ELDER, "facing": 180, "tag": "the elder", "look": GATE_MID}},
        acts={"elder": [{"kind": "swing", "f": 18, "len": 20},
                        {"kind": "swing", "f": 44, "len": 20}],
              "hero": [{"kind": "expr", "f": 10, "expr": "shock"}]},
        props=[{"id": "elder-axe", "item": "iron_axe", "heldBy": "elder"}],
    )

    # 11 Wren did not move. he did not breathe
    sb.add_shot(
        "11",
        set_name="gate-night",
        subject={"at": [5.0, 1.2, 2.0], "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": WREN_HIDE, "facing": -30, "tag": "Wren", "look": "cam"},
              "elder": {"at": "prev", "facing": 180, "tag": "the elder", "look": GATE_MID}},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "worried"},
                       {"kind": "reach", "f": 20, "len": 16, "target": [4.0, 1.0, 6.0]}]},
    )

    # ---------------- BLOCK 3: THE PLANK PILE (gate-down) ----------------
    # 12 she took the gate down plank by plank  [CUT 2 = set change]
    sb.add_shot(
        "12",
        set_name="gate-down",
        cut=True,
        subject={"at": GATE_MID, "h": 2.2},
        shot="medium",
        elevation=5,
        figs={"elder": {"at": ELDER, "facing": -72, "tag": "the elder", "look": PILE}},
        acts={"elder": [{"kind": "drag", "f": 8, "len": 22},
                        {"kind": "place", "f": 34, "len": 18, "target": PILE}]},
        props=[{"id": "elder-plank", "item": "oak_planks", "heldBy": "elder"}],
    )

    # 13 then she set every plank in a neat pile
    sb.add_shot(
        "13",
        set_name="gate-down",
        subject={"at": PILE, "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={"elder": {"at": "prev", "walk": {"via": ["prev", PILE_STAND]},
                        "facing": -60, "tag": "the elder", "look": PILE}},
        acts={"elder": [{"kind": "place", "f": 30, "len": 18, "target": PILE}]},
        props=[{"id": "elder-plank", "item": "oak_planks", "heldBy": "elder"}],
        raw={"worldMarks": [{"at": [10.0, 2.8, 6.2], "text": "neat",
                             "color": "#fbbf24", "scale": 0.4, "from": 22}]},
    )

    # 14 and left. seven thousand times
    sb.add_shot(
        "14",
        set_name="gate-down",
        subject={"at": [0.0, 1.6, 6.0], "h": 3.2},
        shot="high_angle",
        elevation=13,
        figs={"elder": walk_path([[9.0, 0.0, 4.8], [9.0, 0.0, 2.6], [13.0, 0.0, 1.0]], speed=0.09,
                                 facing=-100, tag="the elder", look=[16.0, 1.0, 1.0])},
        acts={"elder": [{"kind": "expr", "f": 6, "expr": "neutral"}]},
        raw={"worldMarks": [{"at": [10.0, 2.4, 6.2], "text": "7,000 nights",
                             "color": "#fb7185", "scale": 0.4, "from": 10}]},
    )

    # ---------------- BLOCK 4: WHY (gate-night) ----------------
    # 15 the next morning Wren asked her why  [CUT 3 = set change]
    sb.add_shot(
        "15",
        set_name="gate-night",
        cut=True,
        subject={"at": [0.0, 1.6, 4.0], "h": 2.4},
        shot="two_shot",
        elevation=5,
        figs={"hero": {"at": [2.6, 0.0, 5.0], "facing": 200, "tag": "Wren", "look": ELDER},
              "elder": {"at": ELDER, "facing": -20, "tag": "the elder", "look": [2.6, 1.4, 5.0]}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 24}],
              "elder": [{"kind": "armsCrossed", "f": 8, "len": 28}]},
    )

    # 16 she said the road past the gate leads nowhere
    sb.add_shot(
        "16",
        set_name="gate-night",
        subject={"at": ELDER, "h": 1.8},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": 200, "tag": "Wren", "look": ELDER},
              "elder": {"at": "prev", "facing": -20, "tag": "the elder", "look": [2.6, 1.4, 5.0]}},
        acts={"elder": [{"kind": "talk", "f": 6, "len": 26},
                        {"kind": "expr", "f": 36, "expr": "sad"}]},
    )

    # 17 but if the gate stayed up, travellers would keep walking it
    sb.add_shot(
        "17",
        set_name="gate-night",
        subject={"at": GATE_MID, "h": 1.5},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 190, "tag": "Wren", "look": ELDER},
              "elder": {"at": "prev", "facing": -18, "tag": "the elder", "look": ROAD_PAST}},
        acts={"elder": [{"kind": "point", "f": 8, "len": 24, "target": ROAD_PAST}]},
    )

    # 18 so she took it down every night, so they would turn back
    sb.add_shot(
        "18",
        set_name="gate-night",
        subject={"at": [-2.6, 1.4, 3.4], "h": 1.9},
        shot="over_shoulder",
        elevation=6,
        figs={"hero": {"at": "prev", "facing": 190, "tag": "Wren", "look": ELDER},
              "elder": {"at": "prev", "facing": -20, "tag": "the elder", "look": GATE_MID}},
        acts={"elder": [{"kind": "drag", "f": 8, "len": 20},
                        {"kind": "headDrop", "f": 34, "len": 26}],
              "hero": [{"kind": "expr", "f": 30, "expr": "sad"}]},
        props=[{"id": "elder-plank", "item": "oak_planks", "heldBy": "elder"}],
    )

    # ---------------- BLOCK 5: THE LAST MORNING (gate-day) ----------------
    # 19 he rebuilt it that morning, and never since  [CUT 4 = set change]
    sb.add_shot(
        "19",
        set_name="gate-day",
        cut=True,
        subject={"at": [0.0, 1.6, 8.0], "h": 3.4},
        shot="wide",
        elevation=8,
        figs={"hero": {"at": WREN, "facing": 180, "tag": "Wren", "look": GATE_MID}},
        acts={"hero": [{"kind": "place", "f": 12, "len": 22, "target": GATE_MID},
                       {"kind": "place", "f": 40, "len": 20, "target": GATE_MID}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
    )

    # 20 the road behind it is still there. nobody walks it now  [CUT 5 = set change]
    sb.add_shot(
        "20",
        set_name="road-gone",
        cut=True,
        subject={"at": [0.0, 1.6, 40.0], "h": 3.6},
        shot="low_angle",
        elevation=2,
        figs={},
        raw={"worldMarks": [{"at": [0.0, 2.6, 52.0], "text": "the road ends here",
                             "color": "#fb7185", "scale": 0.44, "from": 8}]},
    )

    # 21 except one morning a year, he takes it down himself  [CUT 6 = set change]
    sb.add_shot(
        "21",
        set_name="gate-day",
        cut=True,
        subject={"at": GATE_MID, "h": 2.0},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": [0.0, 0.0, 3.0], "facing": 180, "tag": "Wren", "look": GATE_MID}},
        acts={"hero": [{"kind": "drag", "f": 10, "len": 22},
                       {"kind": "place", "f": 36, "len": 18, "target": [3.4, 0.4, 1.6]}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
    )

    # 22 some gates are meant to be closed
    sb.add_shot(
        "22",
        set_name="gate-day",
        subject={"at": [0.0, 1.5, 6.0], "h": 1.3},
        shot="dutch",
        elevation=3,
        roll=5,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Wren", "look": GATE_MID}},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"worldMarks": [{"at": [0.0, 3.0, 2.0], "text": "some gates stay closed",
                             "color": "#7dd3fc", "scale": 0.44, "from": 6},
                            {"at": [0.0, 4.4, 2.0], "text": "Subscribe",
                             "color": "#7dd3fc", "scale": 0.44, "from": 20}],
             "endToast": {"f": 28, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
