#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-lighting-a-road-to-a-dead-village` (22 cues).

Ren lights the same road every night. The reveal is that somebody has been
walking behind him, pulling the torches back up, for two years.

Sets: road-night (01-07, 12-13, 19-21) -> gate-night (08, 14-18)
      -> village-night (09) -> road-dark (10-11)
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

REN = [0.0, 0.0, 6.0]
REN_MID = [0.0, 0.0, 14.0]
REN_FAR = [0.0, 0.0, 20.0]
GATE = [0.0, 0.0, 18.0]
WALKER = [1.4, 0.0, 16.0]
TORCH_L = [-3.0, 1.0, 14.0]
TORCH_R = [3.0, 1.0, 14.0]
VILLAGE = [0.0, 1.2, 26.0]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "other": "server_griefer",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: THE ROAD (road-night) ----------------
    # 01 every night, two hundred torches on a road to nobody
    sb.add_shot(
        "01",
        set_name="road-night",
        subject={"at": [0.0, 1.4, 10.0], "h": 3.4},
        shot="wide",
        elevation=8,
        figs={"hero": walk_path([REN, REN_MID], speed=0.09,
                                facing=0, tag="Ren", look=[0.0, 1.0, 26.0])},
        acts={"hero": [{"kind": "place", "f": 16, "len": 18, "target": TORCH_R}]},
        props=[{"id": "ren-torch", "item": "torch", "heldBy": "hero"}],
        raw={"worldMarks": [{"at": [0.0, 2.6, 22.0], "text": "200 torches",
                             "color": "#fbbf24", "scale": 0.42, "from": 12}]},
    )

    # 02 two years ago the village went quiet
    sb.add_shot(
        "02",
        set_name="road-night",
        subject={"at": [0.0, 1.6, 24.0], "h": 3.0},
        shot="low_angle",
        elevation=2,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Ren", "look": [0.0, 1.4, 24.0]}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 26}]},
    )

    # 03 his sister's cart was the last thing down that road
    sb.add_shot(
        "03",
        set_name="road-night",
        subject={"at": [0.0, 1.2, 14.0], "h": 2.0},
        shot="three_quarter",
        elevation=5,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Ren", "look": [0.0, 1.0, 10.0]}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 24},
                       {"kind": "expr", "f": 34, "expr": "sad"}]},
    )

    # 04 it never arrived, so he lights the road for her
    sb.add_shot(
        "04",
        set_name="road-night",
        subject={"at": TORCH_L, "h": 1.6},
        shot="closeup",
        elevation=3,
        figs={"hero": walk_path([REN_MID, [0.0, 0.0, 12.0], [-2.0, 0.0, 14.0]], speed=0.1,
                                facing=90, tag="Ren", look=TORCH_L)},
        acts={"hero": [{"kind": "place", "f": 26, "len": 20, "target": TORCH_L}]},
        props=[{"id": "ren-torch", "item": "torch", "heldBy": "hero"}],
        raw={"worldMarks": [{"at": [-3.0, 2.0, 14.0], "text": "for her",
                             "color": "#7dd3fc", "scale": 0.4, "from": 30}]},
    )

    # 05 two hundred torches, one every three blocks
    sb.add_shot(
        "05",
        set_name="road-night",
        subject={"at": [0.0, 2.4, 20.0], "h": 3.2},
        shot="over_shoulder",
        elevation=7,
        figs={"hero": {"at": "prev", "facing": 90, "tag": "Ren", "look": [-3.0, 1.0, 16.0]}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 24, "target": [-3.0, 1.0, 16.0]}]},
    )

    # 06 he walks the whole road and lights every one
    sb.add_shot(
        "06",
        set_name="road-night",
        subject={"at": [0.0, 1.3, 12.0], "h": 2.6},
        shot="medium",
        elevation=4,
        figs={"hero": walk_path([[-2.0, 0.0, 14.0], REN_MID, REN_FAR], speed=0.09,
                                facing=0, tag="Ren", look=[0.0, 1.0, 24.0])},
        acts={"hero": [{"kind": "place", "f": 30, "len": 18, "target": [3.0, 1.0, 22.0]}]},
        props=[{"id": "ren-torch", "item": "torch", "heldBy": "hero"}],
    )

    # 07 then he walks back and counts them
    sb.add_shot(
        "07",
        set_name="road-night",
        subject={"at": [0.0, 1.4, 16.0], "h": 2.8},
        shot="high_angle",
        elevation=12,
        figs={"hero": walk_path([REN_FAR, REN_MID], speed=0.09,
                                facing=180, tag="Ren", look=[0.0, 1.0, 4.0])},
        acts={"hero": [{"kind": "lookHands", "f": 20, "len": 20}]},
        raw={"worldMarks": [{"at": [0.0, 2.2, 12.0], "text": "198... 199...",
                             "color": "#fbbf24", "scale": 0.4, "from": 24}]},
    )

    # ---------------- BLOCK 2: THE GATE (gate-night) ----------------
    # 08 some nights he stands at the far gate and waits  [CUT 1 = set change]
    sb.add_shot(
        "08",
        set_name="gate-night",
        cut=True,
        subject={"at": GATE, "h": 1.9},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": GATE, "facing": 0, "tag": "Ren", "look": VILLAGE}},
        acts={"hero": [{"kind": "lookUp", "f": 8, "len": 24},
                       {"kind": "expr", "f": 36, "expr": "worried"}]},
    )

    # 09 not once has he seen a light on  [CUT 2 = set change]
    sb.add_shot(
        "09",
        set_name="village-night",
        cut=True,
        subject={"at": [0.0, 1.6, 28.0], "h": 2.2},
        shot="wide",
        elevation=9,
        figs={},
        raw={"worldMarks": [{"at": [0.0, 3.0, 30.0], "text": "no lights",
                             "color": "#94a3b8", "scale": 0.44, "from": 10}]},
    )

    # ---------------- BLOCK 3: MORNING (road-dark) ----------------
    # 10 in the morning the road is dark again  [CUT 3 = set change]
    sb.add_shot(
        "10",
        set_name="road-dark",
        cut=True,
        subject={"at": [0.0, 1.6, 12.0], "h": 3.4},
        shot="wide",
        elevation=8,
        figs={"hero": walk_path([REN_MID, REN], speed=0.09,
                                facing=180, tag="Ren", look=[0.0, 1.0, 2.0])},
        acts={"hero": [{"kind": "expr", "f": 14, "expr": "shock"}]},
        props=[{"id": "dead-torch-l", "item": "torch", "at": [-1.6, 0.0, 13.0]},
               {"id": "dead-torch-r", "item": "torch", "at": [1.6, 0.0, 15.0]}],
        raw={"worldMarks": [{"at": [-3.0, 1.6, 14.0], "text": "every torch, out",
                             "color": "#fb7185", "scale": 0.42, "from": 16}]},
    )

    # 11 he assumed it was the wind, or the rain
    sb.add_shot(
        "11",
        set_name="road-dark",
        subject={"at": [-3.0, 1.2, 14.0], "h": 1.4},
        shot="detail",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": -60, "tag": "Ren", "look": [-3.0, 1.0, 14.0]}},
        acts={"hero": [{"kind": "headShake", "f": 8, "len": 24}]},
        raw={"worldMarks": [{"at": [-3.0, 2.0, 14.0], "text": "wind?",
                             "color": "#94a3b8", "scale": 0.38, "from": 18}]},
    )

    # ---------------- BLOCK 4: TRY AGAIN (road-night) ----------------
    # 12 he bought more torches and tried again  [CUT 4 = set change]
    sb.add_shot(
        "12",
        set_name="road-night",
        cut=True,
        subject={"at": [0.0, 1.3, 12.0], "h": 2.4},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": REN_MID, "facing": 90, "tag": "Ren", "look": TORCH_L}},
        acts={"hero": [{"kind": "place", "f": 10, "len": 20, "target": TORCH_L},
                       {"kind": "place", "f": 34, "len": 20, "target": [-3.0, 1.0, 20.0]}]},
        props=[{"id": "ren-torch", "item": "torch", "heldBy": "hero"}],
    )

    # 13 it has happened every night for two years
    sb.add_shot(
        "13",
        set_name="road-night",
        subject={"at": [0.0, 2.2, 18.0], "h": 3.0},
        shot="high_angle",
        elevation=13,
        figs={"hero": {"at": "prev", "facing": -20, "tag": "Ren", "look": TORCH_R}},
        acts={"hero": [{"kind": "armsCrossed", "f": 8, "len": 28}]},
    )

    # 14 so one night he did not go home  [CUT 5 = set change]
    sb.add_shot(
        "14",
        set_name="gate-night",
        cut=True,
        subject={"at": GATE, "h": 1.8},
        shot="low_angle",
        elevation=2,
        figs={"hero": {"at": GATE, "facing": 0, "tag": "Ren", "look": VILLAGE}},
        acts={"hero": [{"kind": "crouch", "f": 10, "len": 30}]},
    )

    # ---------------- BLOCK 5: SEEN (gate-night) ----------------
    # 15 at midnight somebody walked past him and pulled a torch up
    sb.add_shot(
        "15",
        set_name="gate-night",
        subject={"at": [0.0, 1.6, 18.0], "h": 2.2},
        shot="over_shoulder",
        elevation=6,
        figs={"hero": {"at": "prev", "facing": -145, "tag": "Ren", "look": WALKER},
              "other": walk_path([[3.0, 0.0, 22.0], WALKER, [2.0, 0.0, 10.0]], speed=0.11,
                                 facing=180, tag="??", look=[-3.0, 1.0, 14.0])},
        acts={"other": [{"kind": "reach", "f": 22, "len": 18, "target": [-3.0, 1.0, 14.0]}]},
    )

    # 16 they did not see him. they were carrying a bag
    sb.add_shot(
        "16",
        set_name="gate-night",
        subject={"at": [-2.4, 1.2, 14.0], "h": 1.5},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": -145, "tag": "Ren", "look": WALKER},
              "other": {"at": "prev", "facing": 180, "tag": "??", "look": [-3.0, 1.0, 14.0]}},
        acts={"other": [{"kind": "lift", "f": 10, "len": 20}]},
        props=[{"id": "torch-bundle", "item": "bundle", "heldBy": "other"}],
    )

    # 17 the bag was full of his torches. all two hundred
    sb.add_shot(
        "17",
        set_name="gate-night",
        subject={"at": [0.0, 1.4, 15.0], "h": 2.0},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": -145, "tag": "Ren", "look": WALKER},
              "other": {"at": "prev", "facing": 14, "tag": "??", "look": [0.0, 1.0, 18.0]}},
        acts={"other": [{"kind": "reach", "f": 12, "len": 22, "target": [0.0, 1.0, 18.0]}],
              "hero": [{"kind": "expr", "f": 8, "expr": "shock"}]},
        props=[{"id": "torch-bundle", "item": "bundle", "heldBy": "other"}],
        raw={"worldMarks": [{"at": [1.4, 2.4, 16.0], "text": "200",
                             "color": "#fbbf24", "scale": 0.46, "from": 18}]},
    )

    # 18 they had been walking the road behind him for two years
    sb.add_shot(
        "18",
        set_name="gate-night",
        subject={"at": [1.4, 1.6, 16.0], "h": 1.9},
        shot="low_angle",
        elevation=1,
        figs={"hero": {"at": "prev", "facing": -145, "tag": "Ren", "look": WALKER},
              "other": {"at": "prev", "facing": -14, "tag": "??", "look": "cam"}},
        acts={"other": [{"kind": "backWalk", "f": 14, "len": 26}],
              "hero": [{"kind": "expr", "f": 8, "expr": "angry"}]},
    )

    # ---------------- BLOCK 6: AGAIN (road-night) ----------------
    # 19 the next evening, Ren lit the road again  [CUT 6 = set change]
    sb.add_shot(
        "19",
        set_name="road-night",
        cut=True,
        subject={"at": [0.0, 1.6, 10.0], "h": 3.4},
        shot="wide",
        elevation=8,
        figs={"hero": walk_path([REN, REN_MID], speed=0.09,
                                facing=0, tag="Ren", look=[0.0, 1.0, 26.0])},
        acts={"hero": [{"kind": "place", "f": 18, "len": 18, "target": TORCH_R}]},
        props=[{"id": "ren-torch", "item": "torch", "heldBy": "hero"}],
    )

    # 20 two hundred torches, one every three blocks
    sb.add_shot(
        "20",
        set_name="road-night",
        subject={"at": [0.0, 2.4, 18.0], "h": 3.0},
        shot="high_angle",
        elevation=12,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Ren", "look": [0.0, 1.0, 26.0]}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 24, "target": [0.0, 1.0, 26.0]}]},
    )

    # 21 he never told anyone. he just kept walking
    sb.add_shot(
        "21",
        set_name="road-night",
        subject={"at": [0.0, 1.4, 16.0], "h": 2.4},
        shot="medium",
        elevation=4,
        figs={"hero": walk_path([REN_MID, [0.0, 0.0, 22.0]], speed=0.09,
                                facing=0, tag="Ren", look=[0.0, 1.0, 28.0])},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "sad"},
                       {"kind": "headDrop", "f": 20, "len": 22}]},
    )

    # 22 somebody out there is still counting
    sb.add_shot(
        "22",
        set_name="road-night",
        subject={"at": [0.0, 1.4, 14.0], "h": 1.3},
        shot="dutch",
        elevation=3,
        roll=5,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Ren", "look": [0.0, 1.0, 28.0]}},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "neutral"}]},
        raw={"worldMarks": [{"at": [0.0, 2.0, 18.0], "text": "still counting",
                             "color": "#fbbf24", "scale": 0.46, "from": 4},
                            {"at": [0.0, 3.2, 18.0], "text": "Subscribe",
                             "color": "#7dd3fc", "scale": 0.44, "from": 18}],
             "endToast": {"f": 26, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
