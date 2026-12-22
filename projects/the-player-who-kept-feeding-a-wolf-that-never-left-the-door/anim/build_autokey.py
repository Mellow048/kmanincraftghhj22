#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-feeding-a-wolf-that-never-left-the-door` (22 cues).

Sol walks two thousand blocks every morning to an empty base with cooked beef.
A wolf waits by the door for a player who logged out three winters ago.

Sets: base-day (01-09, 13-15, 19-20, 22) -> base-night (10, 12, 16)
      -> cabin-in (11) -> base-open (17) -> cabin-in-empty (18) -> road-spawn (21)
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

SOL = [2.6, 0.0, 4.8]
SOL_STEP = [1.8, 0.0, -1.0]
STEP = [0.0, 0.4, -2.0]
DOOR = [0.0, 1.2, -3.0]
WOLF = [-1.6, 0.0, -1.0]
BED = [-5.0, 0.6, -6.0]
CHEST = [5.0, 0.6, -8.0]
HILL = [-16.0, 3.0, -18.0]
LAKE = [20.0, 0.0, -8.0]
ROAD = [0.0, 0.4, 12.0]
ROOM_IN = [0.0, 0.0, 2.0]
SPAWN = [0.0, 2.6, 28.0]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "wolf": "wolf",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: THE WALK (base-day) ----------------
    # 01 every morning, Sol walks two thousand blocks to an empty base with cooked beef
    sb.add_shot(
        "01",
        set_name="base-day",
        subject={"at": [0.0, 2.6, 18.0], "h": 4.8},
        shot="wide",
        elevation=10,
        figs={"hero": walk_path([[2.6, 0.0, 14.0], SOL], speed=0.07,
                                facing=face_yaw([2.6, 0.0, 14.0], SOL), tag="Sol", look=DOOR),
              "wolf": {"at": WOLF, "facing": face_yaw(WOLF, ROAD), "tag": "the wolf", "look": ROAD}},
        acts={"hero": [{"kind": "expr", "f": 40, "expr": "neutral"}]},
        props=[{"id": "sol-beef", "item": "beef", "heldBy": "hero"}],
        raw={"worldMarks": [{"at": [0.0, 4.4, 8.0], "text": "every morning",
                             "color": "#fbbf24", "scale": 0.44, "from": 8}]},
    )

    # 02 nobody has logged in out here for three years
    sb.add_shot(
        "02",
        set_name="base-day",
        subject={"at": DOOR, "h": 2.4},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": face_yaw(SOL, DOOR), "tag": "Sol", "look": DOOR},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, ROAD), "tag": "the wolf", "look": ROAD}},
        acts={"hero": [{"kind": "lookUp", "f": 8, "len": 24}]},
        raw={"worldMarks": [{"at": [0.0, 3.8, -3.0], "text": "3 years", "color": "#94a3b8",
                             "scale": 0.42, "from": 12}]},
    )

    # 03 but one wolf still sits by the door, watching the road
    sb.add_shot(
        "03",
        set_name="base-day",
        subject={"at": WOLF, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": face_yaw(SOL, DOOR), "tag": "Sol", "look": DOOR},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, ROAD), "tag": "the wolf", "look": ROAD}},
        acts={"wolf": [{"kind": "headDrop", "f": 8, "len": 20},
                       {"kind": "expr", "f": 34, "expr": "neutral"}]},
    )

    # 04 the base is a small cabin between a stone hill and a frozen lake
    sb.add_shot(
        "04",
        set_name="base-day",
        subject={"at": [0.0, 2.6, 16.0], "h": 5.2},
        shot="high_angle",
        elevation=16,
        figs={"hero": {"at": "prev", "facing": face_yaw(SOL, DOOR), "tag": "Sol", "look": DOOR},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, ROAD), "tag": "the wolf", "look": ROAD}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 24, "target": HILL}]},
        raw={"worldMarks": [{"at": HILL, "text": "stone hill", "color": "#94a3b8",
                             "scale": 0.42, "from": 10},
                            {"at": [LAKE[0], 1.0, LAKE[2]], "text": "ice lake", "color": "#7dd3fc",
                             "scale": 0.42, "from": 22}]},
    )

    # 05 Sol cooks the beef himself. every morning. same recipe
    sb.add_shot(
        "05",
        set_name="base-day",
        subject={"at": SOL, "h": 1.9},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": face_yaw(SOL, [4.2, 0.0, 4.4]), "tag": "Sol",
                       "look": [4.2, 0.6, 4.4]},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, ROAD), "tag": "the wolf", "look": ROAD}},
        acts={"hero": [{"kind": "lookHands", "f": 8, "len": 24},
                       {"kind": "nod", "f": 36, "len": 16}]},
        props=[{"id": "sol-beef", "item": "beef", "heldBy": "hero"},
               {"id": "cook-fire", "item": "campfire", "at": [4.2, 0.0, 4.4]}],
    )

    # 06 he sets it on the step and steps back
    sb.add_shot(
        "06",
        set_name="base-day",
        subject={"at": STEP, "h": 1.6},
        shot="three_quarter",
        elevation=5,
        figs={"hero": {"at": "prev", "walk": {"via": ["prev", SOL_STEP]},
                       "facing": face_yaw(SOL_STEP, STEP), "tag": "Sol", "look": STEP},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, STEP), "tag": "the wolf", "look": STEP}},
        acts={"hero": [{"kind": "place", "f": 26, "len": 18, "target": STEP},
                       {"kind": "backWalk", "f": 46, "len": 16}]},
        props=[{"id": "sol-beef", "item": "beef", "heldBy": "hero"}],
    )

    # 07 the wolf eats. then it turns and looks at the door again
    sb.add_shot(
        "07",
        set_name="base-day",
        subject={"at": WOLF, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": face_yaw(SOL_STEP, STEP), "tag": "Sol", "look": STEP},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, STEP), "tag": "the wolf", "look": STEP}},
        acts={"wolf": [{"kind": "headDrop", "f": 8, "len": 22},
                       {"kind": "expr", "f": 32, "expr": "happy"}]},
        props=[{"id": "wolf-beef", "item": "beef", "at": [1.0, 0.0, -2.0]}],
    )

    # 08 it never goes inside. it never follows him home
    sb.add_shot(
        "08",
        set_name="base-day",
        subject={"at": [0.0, 1.8, 6.0], "h": 3.0},
        shot="over_shoulder",
        elevation=6,
        figs={"hero": walk_path([SOL_STEP, [2.6, 0.0, 6.0]], speed=0.07,
                                facing=face_yaw(SOL_STEP, [2.6, 0.0, 6.0]), tag="Sol", look=DOOR),
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, DOOR), "tag": "the wolf", "look": DOOR}},
        acts={"wolf": [{"kind": "headShake", "f": 10, "len": 20},
                       {"kind": "headDrop", "f": 36, "len": 18}]},
    )

    # ---------------- BLOCK 2: THE OWNER (cabin-in) ----------------
    # 09 Sol asked around the server, once
    sb.add_shot(
        "09",
        set_name="base-day",
        subject={"at": SOL, "h": 1.8},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Sol", "look": "cam"},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, DOOR), "tag": "the wolf", "look": DOOR}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 26},
                       {"kind": "shrug", "f": 36, "len": 18}]},
    )

    # 10 the cabin belonged to a player called Wren. she logged out three winters ago
    sb.add_shot(
        "10",
        set_name="base-night",
        cut=True,
        subject={"at": [0.0, 2.4, 8.0], "h": 4.0},
        shot="wide",
        elevation=8,
        figs={"hero": {"at": SOL_STEP, "facing": face_yaw(SOL_STEP, DOOR), "tag": "Sol", "look": DOOR},
              "wolf": {"at": WOLF, "facing": face_yaw(WOLF, DOOR), "tag": "the wolf", "look": DOOR}},
        acts={"hero": [{"kind": "lookUp", "f": 10, "len": 26}]},
        raw={"worldMarks": [{"at": [0.0, 4.6, -3.0], "text": "Wren", "color": "#7dd3fc",
                             "scale": 0.44, "from": 10}]},
    )

    # 11 her bed is still made. her chests are still full  [CUT 2 = set change]
    sb.add_shot(
        "11",
        set_name="cabin-in",
        cut=True,
        subject={"at": BED, "h": 1.8},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": ROOM_IN, "facing": face_yaw(ROOM_IN, BED), "tag": "Sol", "look": BED}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 22, "target": BED},
                       {"kind": "point", "f": 34, "len": 20, "target": CHEST}]},
        props=[{"id": "wren-chest-a", "chest": True, "at": [2.0, 0.0, -6.0]},
               {"id": "wren-chest-b", "chest": True, "at": [3.0, 0.0, -6.0]}],
    )

    # 12 the wolf is not waiting for Sol. it is waiting for her  [CUT 3 = set change]
    sb.add_shot(
        "12",
        set_name="base-night",
        cut=True,
        subject={"at": WOLF, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": SOL_STEP, "facing": face_yaw(SOL_STEP, DOOR), "tag": "Sol", "look": DOOR},
              "wolf": {"at": WOLF, "facing": face_yaw(WOLF, DOOR), "tag": "the wolf", "look": DOOR}},
        acts={"wolf": [{"kind": "headDrop", "f": 8, "len": 24},
                       {"kind": "expr", "f": 36, "expr": "worried"}]},
    )

    # ---------------- BLOCK 3: THE ROUTINE (base-day) ----------------
    # 13 so Sol kept walking. every morning, fresh beef  [CUT 4 = set change]
    sb.add_shot(
        "13",
        set_name="base-day",
        cut=True,
        subject={"at": [0.0, 2.4, 16.0], "h": 4.2},
        shot="wide",
        elevation=9,
        figs={"hero": walk_path([[2.6, 0.0, 14.0], SOL], speed=0.07,
                                facing=face_yaw([2.6, 0.0, 14.0], SOL), tag="Sol", look=DOOR),
              "wolf": {"at": WOLF, "facing": face_yaw(WOLF, ROAD), "tag": "the wolf", "look": ROAD}},
        acts={"hero": [{"kind": "expr", "f": 36, "expr": "neutral"}]},
        props=[{"id": "sol-beef", "item": "beef", "heldBy": "hero"}],
        raw={"worldMarks": [{"at": [0.0, 4.3, 8.0], "text": "same walk", "color": "#fbbf24",
                             "scale": 0.42, "from": 10}]},
    )

    # 14 he fed it so the wolf would stay by the door
    sb.add_shot(
        "14",
        set_name="base-day",
        subject={"at": WOLF, "h": 1.6},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": face_yaw(SOL, STEP), "tag": "Sol", "look": STEP},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, STEP), "tag": "the wolf", "look": STEP}},
        acts={"hero": [{"kind": "place", "f": 8, "len": 20, "target": STEP}],
              "wolf": [{"kind": "headDrop", "f": 30, "len": 18},
                       {"kind": "expr", "f": 42, "expr": "happy"}]},
        props=[{"id": "sol-beef", "item": "beef", "heldBy": "hero"}],
    )

    # 15 a wolf by the door is a sign the door is still a home
    sb.add_shot(
        "15",
        set_name="base-day",
        subject={"at": DOOR, "h": 2.2},
        shot="low_angle",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": face_yaw(SOL, DOOR), "tag": "Sol", "look": DOOR},
              "wolf": {"at": "prev", "facing": face_yaw(WOLF, DOOR), "tag": "the wolf", "look": DOOR}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 22, "target": DOOR}],
              "wolf": [{"kind": "nod", "f": 30, "len": 18}]},
    )

    # 16 and if she ever logged back in, she would see that somebody kept it that way
    sb.add_shot(
        "16",
        set_name="base-night",
        cut=True,
        subject={"at": [0.0, 2.0, 8.0], "h": 3.6},
        shot="high_angle",
        elevation=13,
        figs={"hero": {"at": SOL_STEP, "facing": 185, "tag": "Sol", "look": "cam"},
              "wolf": {"at": WOLF, "facing": face_yaw(WOLF, DOOR), "tag": "the wolf", "look": DOOR}},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 24},
                       {"kind": "expr", "f": 36, "expr": "sad"}]},
        raw={"worldMarks": [{"at": [0.0, 4.4, 0.0], "text": "kept it lit", "color": "#fbbf24",
                             "scale": 0.42, "from": 12}]},
    )

    # ---------------- BLOCK 4: THE SPRING (base-open / cabin-in-empty) ----------------
    # 17 one spring morning, the door was open  [CUT 5 = set change]
    sb.add_shot(
        "17",
        set_name="base-open",
        cut=True,
        subject={"at": DOOR, "h": 2.2},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": SOL_STEP, "facing": face_yaw(SOL_STEP, DOOR), "tag": "Sol", "look": DOOR},
              "wolf": {"at": WOLF, "facing": face_yaw(WOLF, DOOR), "tag": "the wolf", "look": DOOR}},
        acts={"hero": [{"kind": "reach", "f": 14, "len": 22, "target": DOOR},
                       {"kind": "expr", "f": 38, "expr": "shock"}],
              "wolf": [{"kind": "expr", "f": 10, "expr": "excited"}]},
    )

    # 18 the bed was empty. the chests had been emptied  [CUT 6 = set change]
    sb.add_shot(
        "18",
        set_name="cabin-in-empty",
        cut=True,
        subject={"at": BED, "h": 1.8},
        shot="over_shoulder",
        elevation=5,
        figs={"hero": {"at": ROOM_IN, "facing": face_yaw(ROOM_IN, BED), "tag": "Sol", "look": BED}},
        acts={"hero": [{"kind": "lookHands", "f": 8, "len": 22},
                       {"kind": "reach", "f": 32, "len": 20, "target": CHEST}]},
        props=[{"id": "wren-chest-a", "chest": True, "at": [2.0, 0.0, -6.0]},
               {"id": "wren-chest-b", "chest": True, "at": [3.0, 0.0, -6.0]}],
    )

    # 19 the wolf had left too  [CUT 7 = set change]
    sb.add_shot(
        "19",
        set_name="base-day",
        cut=True,
        subject={"at": [0.0, 1.6, 2.0], "h": 2.8},
        shot="wide",
        elevation=8,
        figs={"hero": {"at": SOL_STEP, "facing": face_yaw(SOL_STEP, WOLF), "tag": "Sol", "look": WOLF}},
        acts={"hero": [{"kind": "lookHands", "f": 10, "len": 22},
                       {"kind": "expr", "f": 34, "expr": "sad"}]},
    )

    # 20 Sol left the beef on the step, same as always
    sb.add_shot(
        "20",
        set_name="base-day",
        subject={"at": STEP, "h": 1.6},
        shot="three_quarter",
        elevation=5,
        figs={"hero": {"at": "prev", "facing": face_yaw(SOL_STEP, STEP), "tag": "Sol", "look": STEP}},
        acts={"hero": [{"kind": "place", "f": 8, "len": 20, "target": STEP},
                       {"kind": "headDrop", "f": 32, "len": 20}]},
        props=[{"id": "sol-beef", "item": "beef", "heldBy": "hero"}],
    )

    # ---------------- BLOCK 5: THE PRINTS (road-spawn) ----------------
    # 21 the next morning it had been eaten, and there were paw prints heading for spawn  [CUT 8 = set change]
    sb.add_shot(
        "21",
        set_name="road-spawn",
        cut=True,
        subject={"at": [0.0, 1.4, 14.0], "h": 3.0},
        shot="wide",
        elevation=8,
        figs={"hero": {"at": [0.0, 0.0, 8.0], "facing": 0, "tag": "Sol", "look": SPAWN}},
        acts={"hero": [{"kind": "lookUp", "f": 8, "len": 22},
                       {"kind": "point", "f": 34, "len": 22, "target": SPAWN}]},
        raw={"worldMarks": [{"at": [0.0, 3.4, 20.0], "text": "heading for spawn",
                             "color": "#fbbf24", "scale": 0.42, "from": 16}]},
    )

    # 22 subscribe. she never came back. but the wolf found somebody who did
    sb.add_shot(
        "22",
        set_name="base-day",
        cut=True,
        subject={"at": [1.6, 1.6, 8.0], "h": 2.4},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": [2.6, 0.0, 6.0], "facing": 180, "tag": "Sol", "look": "cam"},
              "wolf": {"at": [0.8, 0.0, 5.6], "facing": 180, "tag": "the wolf", "look": "cam"}},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "happy_tears"},
                       {"kind": "wave", "f": 26, "len": 22}],
              "wolf": [{"kind": "expr", "f": 8, "expr": "happy"},
                       {"kind": "nod", "f": 30, "len": 16}]},
        raw={"worldMarks": [{"at": [1.6, 4.0, 4.0], "text": "somebody came back", "color": "#7dd3fc",
                             "scale": 0.44, "from": 6},
                            {"at": [1.6, 5.4, 4.0], "text": "Subscribe", "color": "#7dd3fc",
                             "scale": 0.44, "from": 22}],
             "endToast": {"f": 30, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
