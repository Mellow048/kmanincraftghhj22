#!/usr/bin/env python3
"""Shot choreography for `the-player-who-rebuilt-a-dead-servers-house` (22 cues).

Continuity rule: the cast only changes on a SET change (dead-night -> dead-day ->
storm-night -> rebuilt-dawn -> alive-day), which is free, so the film barely cuts.
The geography is identical in every set; only the damage and the light change.

Staging rule (remaster): the two objects the narration keeps naming are built as
PHYSICAL props, not as labels floating in the air:

  * the four panes he patches every morning -> a real glazed window unit on the
    front wall (``window_unit``), present on every shot of the house and visibly
    emptied out by the mob smash;
  * "she left a sign by the door" -> a real board on a real post (``sign_board``).

Every shot also carries hand-authored camera keys aimed at that shot's actual
subject (window, lid, roof, door, face) instead of being solver-framed around
whichever actors happen to be standing there.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

# ---------------------------------------------------------------- geography
# The house body occupies x -9 .. -3, z -1 .. 2 (walls 1 block thick), so the
# front wall face sits at z = 3.0. Everything staged here hangs off that plane.
DOOR = [-6.0, 0.0, 3.0]          # doorway of HER house
DOOR_STAND = [-6.0, 0.0, 4.3]    # where a body stands in the doorway
WINDOW = [-5.5, 1.6, 3.02]       # the window he keeps patching (front wall face)
WINDOW_B = [-5.5, 1.0, 3.02]     # window root = bottom rail
CHEST = [-5.5, 1.0, 0.0]         # her chest inside the house
CHEST_C = [-5.5, 1.35, 0.30]     # chest centre for reach / look targets
PATCH = [-4.3, 0.0, 4.5]         # where he stands to work the window
STREET = [1.0, 0.0, 6.0]
KANE = [-0.6, 0.0, 6.2]          # the returning doubter, out on the street
WREN = [-6.4, 0.0, 4.9]          # she stops here and does not move
WALK_OFF = [3.4, 0.0, 6.8]       # he walks away down the street
KANE_NEAR = [-2.15, 0.0, 5.95]   # Kane steps in so a 9:16 frame can hold him with Hal
HAL_DOOR = [-3.70, 0.0, 5.35]    # Hal waits a few paces from his own door
HAL_TURN = [-3.85, 0.0, 5.50]    # Hal turns to Wren from conversational distance
SIGN_AT = [-7.6, 0.0, 3.45]      # the board she leaves by the door

FRAME = "#6b4a2f"
BOARD = "#c8a06a"
GLASSY = "#9fd8ef"


def FACE(a, b):
    """yaw that points from `a` to `b` (0 = +Z, -90 = +X)."""
    if isinstance(b, str):
        return 0.0
    return round(math.degrees(math.atan2(-(b[0] - a[0]), b[2] - a[2])), 1)


def actor(at, facing=0.0, tag=None, look=None, **kw):
    d = {"at": list(at) if isinstance(at, (list, tuple)) else at,
         "facing": facing if isinstance(facing, str) else float(facing)}
    if tag:
        d["tag"] = tag
    if look is not None:
        d["look"] = list(look) if isinstance(look, (list, tuple)) else look
    d.update(kw)
    return d


def cam_key(f, pos, look, fov, ease="inOut"):
    return {"f": int(f),
            "pos": [round(float(x), 3) for x in pos],
            "look": [round(float(x), 3) for x in look],
            "fov": float(fov), "ease": ease}


def cam(keys):
    return [cam_key(*k) for k in keys]


def window_unit(panes=4, shards=0, at=None):
    """A real glazed window on the front wall: frame, mullions, up to four panes.

    `panes` is how many of the four lights are still glazed (0 = smashed out), and
    `shards` adds the broken remnants that stay in the frame after a smash.
    """
    bx, by, bz = at or WINDOW_B
    boxes = [
        # outer frame
        {"size": [2.10, 0.12, 0.14], "off": [0.0, 1.00, 0.0], "color": FRAME},
        {"size": [2.10, 0.12, 0.14], "off": [0.0, 0.00, 0.0], "color": FRAME},
        {"size": [0.12, 1.12, 0.14], "off": [-0.99, 0.00, 0.0], "color": FRAME},
        {"size": [0.12, 1.12, 0.14], "off": [0.99, 0.00, 0.0], "color": FRAME},
        # mullions: this is what makes it read as FOUR panes and not one sheet
        {"size": [0.08, 0.88, 0.11], "off": [0.0, 0.12, 0.0], "color": FRAME},
        {"size": [1.86, 0.08, 0.11], "off": [0.0, 0.52, 0.0], "color": FRAME},
    ]
    lights = [(-0.49, 0.60), (0.49, 0.60), (-0.49, 0.13), (0.49, 0.13)]
    for i, (ox, oy) in enumerate(lights):
        if i < panes:
            boxes.append({"size": [0.90, 0.38, 0.04], "off": [ox, oy, 0.02], "color": GLASSY})
    for i in range(min(shards, 4)):
        ox, oy = lights[(i + 1) % 4]
        boxes.append({"size": [0.86, 0.05, 0.04], "off": [ox, oy + 0.30, 0.02], "color": GLASSY})
    return {"path": [{"f": 0, "at": [bx, by, bz]}],
            "boxes": boxes, "shadow": True}


def sign_board(at=None):
    """Her thank-you sign: a post in the ground and a painted board on top."""
    bx, by, bz = at or SIGN_AT
    boxes = [
        {"size": [0.13, 1.02, 0.13], "off": [0.0, 0.0, 0.0], "color": FRAME},   # post
        {"size": [1.44, 0.64, 0.09], "off": [0.0, 0.96, 0.0], "color": BOARD},  # board
        {"size": [1.50, 0.06, 0.11], "off": [0.0, 1.58, 0.0], "color": FRAME},  # head rail
        {"size": [1.50, 0.06, 0.11], "off": [0.0, 0.94, 0.0], "color": FRAME},  # foot rail
        # the hand-painted lines on the board
        {"size": [1.06, 0.05, 0.02], "off": [0.0, 1.36, 0.06], "color": "#3b2f24"},
        {"size": [0.94, 0.05, 0.02], "off": [0.0, 1.22, 0.06], "color": "#3b2f24"},
        {"size": [0.74, 0.05, 0.02], "off": [0.0, 1.06, 0.06], "color": "#3b2f24"},
    ]
    return {"path": [{"f": 0, "at": [bx, by, bz]}], "boxes": boxes, "shadow": True}


def sign_text(scale=0.42):
    """Her lettering, sitting on the board that is actually there."""
    return {"at": [SIGN_AT[0], 1.30, SIGN_AT[2] + 0.14],
            "text": "THANK YOU", "color": "#3b2f24", "scale": scale}


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "kane": "server_griefer",
        "wren": "server_friend_a",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------- NIGHT BLOCK 01-03 (he is alone, patching her window) ----------
    # 01 HOOK: the dead street, and the one window with a man working at it
    sb.add_shot(
        "01",
        set_name="dead-night",
        subject={"at": WINDOW, "h": 1.2},
        shot="wide",
        elevation=11,
        figs={"hero": actor(PATCH, FACE(PATCH, WINDOW), tag="Hal", look=WINDOW)},
        acts={"hero": [{"kind": "place", "f": 10, "len": 16},
                       {"kind": "reach", "f": 40, "len": 20, "target": WINDOW}]},
        props=[{"id": "hal-planks", "item": "oak_planks", "at": [-3.6, 0.1, 4.9]}],
        raw={
            "blockProps": [window_unit(panes=4)],
            "cam": cam([
                (0, [-7.124, 2.55, 7.043], [-4.3, 0.91, 4.5], 42),
                (44, [-7.039, 2.53, 6.966], [-4.3, 0.91, 4.5], 42),
                (87, [-6.955, 2.51, 6.89], [-4.3, 0.91, 4.5], 42),
            ]),
        },
    )

    # 02 ONLY ONE HOUSE GETS TOUCHED — he sets a block, everything else stays wrecked
    sb.add_shot(
        "02",
        set_name="dead-night",
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={"hero": actor(PATCH, FACE(PATCH, WINDOW), tag="Hal", look=WINDOW)},
        acts={"hero": [{"kind": "reach", "f": 6, "len": 18, "target": WINDOW},
                       {"kind": "place", "f": 26, "len": 16},
                       {"kind": "expr", "f": 4, "expr": "sad"}]},
        props=[{"id": "hal-planks", "item": "oak_planks", "at": [-4.0, 0.9, 4.2]}],
        raw={
            "blockProps": [window_unit(panes=4)],
            "cam": cam([
                (0, [-1.009, 2.55, 2.6], [-4.3, 0.91, 4.5], 42),
                (40, [-1.108, 2.53, 2.657], [-4.3, 0.91, 4.5], 42),
                (77, [-1.207, 2.51, 2.714], [-4.3, 0.91, 4.5], 42),
            ]),
        },
    )

    # 03 SAME BLOCKS, SAME PLACES — the panes, close enough to count them
    sb.add_shot(
        "03",
        set_name="dead-night",
        subject={"at": WINDOW, "h": 1.1},
        shot="closeup",
        elevation=3,
        figs={"hero": actor(PATCH, FACE(PATCH, WINDOW), tag="Hal", look=WINDOW)},
        acts={"hero": [{"kind": "reach", "f": 4, "len": 22, "target": WINDOW},
                       {"kind": "headDrop", "f": 36, "len": 20}]},
        props=[{"id": "patch-plank", "item": "oak_planks", "at": [-4.6, 1.55, 3.55]}],
        raw={
            "blockProps": [window_unit(panes=4)],
            "cam": cam([
                (0, [-7.124, 2.55, 7.043], [-4.3, 0.91, 4.5], 42),
                (32, [-7.039, 2.53, 6.966], [-4.3, 0.91, 4.5], 42),
                (62, [-6.955, 2.51, 6.89], [-4.3, 0.91, 4.5], 42),
            ]),
        },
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
            "hero": actor(PATCH, FACE(PATCH, KANE), tag="Hal", look="kane"),
            "kane": walk_path([KANE, KANE_NEAR], speed=0.045,
                              facing=FACE(KANE, PATCH), tag="Kane", look="hero"),
        },
        acts={
            "kane": [{"kind": "talk", "f": 4, "len": 18}, {"kind": "shrug", "f": 26, "len": 16}],
            "hero": [{"kind": "headShake", "f": 20, "len": 20}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "chatHud": {"lines": [
                {"f": 4, "sender": "Kane", "senderColor": "#fde047", "text": "nobody's coming back here, man"},
            ]},
            "cam": cam([
                (0, [-9.548, 1.35, 9.067], [-2.967, 0.91, 5.267], 46),
                (40, [-9.351, 1.33, 8.953], [-2.967, 0.91, 5.267], 46),
                (79, [-9.154, 1.31, 8.839], [-2.967, 0.91, 5.267], 46),
            ]),
        },
    )

    # 05 THE MOBS SMASH THE PANES OUT AGAIN — the four lights go empty on screen
    sb.add_shot(
        "05",
        set_name="dead-day",
        subject={"at": WINDOW, "h": 1.1},
        shot="closeup",
        elevation=3,
        figs={
            "hero": actor(PATCH, FACE(PATCH, WINDOW), tag="Hal", look=WINDOW),
            "kane": actor(KANE_NEAR, FACE(KANE, PATCH), tag="Kane", look="hero"),
        },
        acts={
            "kane": [{"kind": "point", "f": 6, "len": 22, "target": WINDOW}],
            "hero": [{"kind": "crouch", "f": 14, "len": 24}, {"kind": "expr", "f": 6, "expr": "shock"}],
        },
        raw={
            "blockProps": [window_unit(panes=1, shards=3)],
            "shatter": [{"at": WINDOW, "f": 10, "len": 16, "kind": "glass"}],
            "shake": [{"f": 10, "amp": 0.03, "len": 12}],
            "bursts": [{"f": 10, "at": [-5.5, 1.6, 3.3], "colors": [GLASSY, "#dbeafe", "#93c5fd"],
                        "n": 18, "speed": 1.2, "size": 0.10}],
            "cam": cam([
                (0, [-6.268, 2.55, 4.236], [-3.225, 0.91, 5.225], 42),
                (36, [-6.177, 2.53, 4.266], [-3.225, 0.91, 5.225], 42),
                (72, [-6.086, 2.51, 4.295], [-3.225, 0.91, 5.225], 42),
            ]),
        },
    )

    # 06 BACK THE NEXT MORNING PATCHING THE SAME PANES
    sb.add_shot(
        "06",
        set_name="dead-day",
        subject="hero",
        shot="over_shoulder",
        elevation=5,
        figs={
            "hero": actor(PATCH, FACE(PATCH, WINDOW), tag="Hal", look=WINDOW),
            "kane": actor(KANE_NEAR, FACE(KANE, PATCH), tag="Kane", look="hero"),
        },
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 18, "target": WINDOW},
                     {"kind": "place", "f": 24, "len": 16},
                     {"kind": "place", "f": 46, "len": 16}],
        },
        props=[{"id": "pane-a", "item": "glass", "at": [-4.4, 1.42, 3.40]},
               {"id": "pane-b", "item": "glass", "at": [-4.0, 1.42, 3.40]}],
        raw={
            "blockProps": [window_unit(panes=3, shards=1)],
            "cam": cam([
                (0, [-5.425, 1.35, 1.414], [-3.225, 0.91, 5.225], 42),
                (38, [-5.359, 1.33, 1.529], [-3.225, 0.91, 5.225], 42),
                (75, [-5.293, 1.31, 1.643], [-3.225, 0.91, 5.225], 42),
            ]),
        },
    )

    # 07 HER NAME ON THE CHEST LID — inside the house, the plaque on the lid
    sb.add_shot(
        "07",
        set_name="dead-day",
        cut=True,
        subject={"at": CHEST_C, "h": 1.0},
        shot="closeup",
        elevation=3,
        figs={
            "hero": actor([-4.40, 0.0, 1.55], FACE([-4.40, 0.0, 1.55], CHEST_C),
                          tag="Hal", look=CHEST_C),
            "kane": walk_path([[KANE[0], KANE[1], KANE[2]], [-3.6, 0.0, 3.2]], speed=0.12,
                              facing=FACE([-3.6, 0.0, 3.2], CHEST_C), tag="Kane", look=CHEST_C),
        },
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 20, "target": CHEST_C},
                     {"kind": "expr", "f": 10, "expr": "sad"}],
            "kane": [{"kind": "lean", "f": 20, "len": 18}],
        },
        raw={
            "chests": [{"id": "her-chest", "at": CHEST, "facing": "east",
                        "open": [[0, 0], [0, 0]]}],
            # her name, carved into a plate on the lid: a real raised plaque, and the
            # lettering sits on that plate rather than hanging in the air
            "blockProps": [{"path": [{"f": 0, "at": [CHEST[0], 1.30, CHEST[2] + 0.34]}],
                            "boxes": [
                                {"size": [0.62, 0.06, 0.30], "off": [0.0, 0.0, 0.0], "color": "#6b4a2f"},
                                {"size": [0.44, 0.03, 0.16], "off": [0.0, 0.06, 0.0], "color": "#3b2f24"},
                            ], "shadow": True}],
            "worldMarks": [{"at": [CHEST[0], 1.48, CHEST[2] + 0.34], "text": "WREN",
                            "color": "#f9d7c4", "scale": 0.30, "from": 6}],
            "cam": cam([
                (0, [-5.026, 2.55, -0.577], [-3.481, 0.91, 2.894], 38),
                (34, [-4.98, 2.53, -0.473], [-3.481, 0.91, 2.894], 38),
                (69, [-4.934, 2.51, -0.369], [-3.481, 0.91, 2.894], 38),
            ]),
        },
    )

    # 08 THE CONFESSION: he is the one who broke it
    sb.add_shot(
        "08",
        set_name="dead-day",
        subject="group:hero,kane",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": actor([-4.40, 0.0, 1.75], FACE([-4.40, 0.0, 1.75], [-3.2, 0.0, 3.4]),
                          tag="Hal", look="kane"),
            "kane": actor([-3.20, 0.0, 3.40], FACE([-3.20, 0.0, 3.40], [-4.4, 0.0, 1.75]),
                          tag="Kane", look="hero"),
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 8, "len": 26}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "kane": [{"kind": "expr", "f": 22, "expr": "shock"}],
        },
        raw={
            "chests": [{"id": "her-chest", "at": CHEST, "facing": "east",
                        "open": [[0, 0], [0, 0]]}],
            "chatHud": {"lines": [
                {"f": 12, "sender": "Hal", "senderColor": "#4ade80", "text": "i broke it. three years ago."},
            ]},
            "cam": cam([
                (0, [-5.16, 2.55, 6.76], [-3.8, 0.91, 2.575], 46),
                (36, [-5.119, 2.53, 6.634], [-3.8, 0.91, 2.575], 46),
                (72, [-5.078, 2.51, 6.509], [-3.8, 0.91, 2.575], 46),
            ]),
        },
    )

    # ---------- STORM BLOCK 09-12 ----------
    # 09 THE ROOF COMES OFF IN ONE NIGHT
    sb.add_shot(
        "09",
        set_name="storm-night",
        cut=True,
        subject={"at": [-6.0, 3.2, 2.0], "h": 1.8},
        shot="wide",
        elevation=12,
        figs={
            "hero": actor(PATCH, FACE(PATCH, WINDOW), tag="Hal", look=WINDOW),
            "kane": actor(KANE_NEAR, FACE(KANE, PATCH), tag="Kane", look="hero"),
        },
        acts={
            "hero": [{"kind": "lookUp", "f": 6, "len": 22}],
            "kane": [{"kind": "backWalk", "f": 12, "len": 16}],
        },
        raw={
            "blockProps": [window_unit(panes=0, shards=2)],
            "storm": {"keys": [[0, 0.55], [30, 0.95]], "rain": 0.82},
            "shatter": [{"at": [-6.0, 4.4, 1.0], "f": 6, "len": 20, "kind": "wood"}],
            "shake": [{"f": 6, "amp": 0.05, "len": 24}],
            "cam": cam([
                (0, [-6.268, 2.55, 4.236], [-3.225, 0.91, 5.225], 42),
                (30, [-6.177, 2.53, 4.266], [-3.225, 0.91, 5.225], 42),
                (59, [-6.086, 2.51, 4.295], [-3.225, 0.91, 5.225], 42),
            ]),
        },
    )

    # 10 BOARD BY BOARD, SAME WOOD, DOWN TO THE LAST STAIR
    sb.add_shot(
        "10",
        set_name="storm-night",
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": actor(PATCH, FACE(PATCH, WINDOW), tag="Hal", look=WINDOW),
            "kane": actor(KANE_NEAR, FACE(KANE, PATCH), tag="Kane", look="hero"),
        },
        acts={
            "hero": [{"kind": "place", "f": 6, "len": 14}, {"kind": "place", "f": 26, "len": 14},
                     {"kind": "place", "f": 46, "len": 14}, {"kind": "place", "f": 66, "len": 14}],
            "kane": [{"kind": "armsCrossed", "f": 10, "len": 26}],
        },
        props=[{"id": "beam-a", "item": "oak_planks", "at": [-3.4, 0.1, 4.9]},
               {"id": "beam-b", "item": "oak_planks", "at": [-3.0, 0.1, 5.1]}],
        raw={
            "blockProps": [window_unit(panes=2, shards=1)],
            "storm": {"keys": [[0, 0.95], ["end", 0.60]], "rain": 0.80},
            "cam": cam([
                (0, [-5.425, 1.35, 1.414], [-3.225, 0.91, 5.225], 42),
                (42, [-5.359, 1.33, 1.529], [-3.225, 0.91, 5.225], 42),
                (85, [-5.293, 1.31, 1.643], [-3.225, 0.91, 5.225], 42),
            ]),
        },
    )

    # 11 THE CHEST GOES BACK EXACTLY WHERE SHE LEFT IT
    sb.add_shot(
        "11",
        set_name="storm-night",
        cut=True,
        subject={"at": CHEST_C, "h": 1.0},
        shot="closeup",
        elevation=3,
        figs={
            "hero": actor([-4.45, 0.0, 1.60], FACE([-4.45, 0.0, 1.60], CHEST_C),
                          tag="Hal", look=CHEST_C),
        },
        acts={
            "hero": [{"kind": "place", "f": 8, "len": 16},
                     {"kind": "patChest", "f": 30, "len": 16}],
        },
        raw={
            "chests": [{"id": "her-chest", "at": CHEST, "facing": "east",
                        "open": [[0, 0], [0, 0]]}],
            "storm": {"keys": [[0, 0.55], ["end", 0.30]], "rain": 0.45},
            "cam": cam([
                (0, [-6.993, 2.55, 4.424], [-4.45, 0.91, 1.6], 42),
                (36, [-6.916, 2.53, 4.339], [-4.45, 0.91, 1.6], 42),
                (73, [-6.84, 2.51, 4.255], [-4.45, 0.91, 1.6], 42),
            ]),
        },
    )

    # 12 HE NEVER ONCE TOLD ANYBODY
    sb.add_shot(
        "12",
        set_name="storm-night",
        subject={"at": [-4.0, 1.0, 4.2], "h": 2.0},
        shot="wide",
        elevation=10,
        figs={
            "hero": walk_path([[-4.45, 0.0, 1.60], [-5.20, 0.0, 1.60], [-5.20, 0.0, 4.40],
                               [-4.00, 0.0, 5.30]], speed=0.10,
                              facing=FACE([-5.20, 0.0, 4.40], WINDOW), tag="Hal", look=WINDOW),
            "kane": actor(KANE_NEAR, FACE(KANE_NEAR, PATCH), tag="Kane", look="hero"),
        },
        acts={
            "hero": [{"kind": "headShake", "f": 12, "len": 20}],
            "kane": [{"kind": "doubleTake", "f": 18, "len": 18}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "storm": {"keys": [[0, 0.45], ["end", 0.22]], "rain": 0.35},
            "cam": cam([
                (0, [-3.35, 2.55, 13.85], [-3.35, 0.91, 4.85], 42),
                (35, [-3.35, 2.53, 13.58], [-3.35, 0.91, 4.85], 42),
                (70, [-3.35, 2.51, 13.31], [-3.35, 0.91, 4.85], 42),
            ]),
        },
    )

    # ---------- DAWN BLOCK 13-19 (the owner returns) ----------
    # 13 A NAME HE HAS NOT SEEN IN THREE YEARS
    sb.add_shot(
        "13",
        set_name="rebuilt-dawn",
        cut=True,
        subject={"at": WINDOW, "h": 1.2},
        shot="wide",
        elevation=8,
        figs={
            "hero": actor(HAL_DOOR, FACE(HAL_DOOR, DOOR), tag="Hal", look=DOOR),
            "wren": walk_path([[-6.40, 0.0, 6.30], [-6.40, 0.0, 4.90]], speed=0.07,
                              facing=FACE([-6.40, 0.0, 4.90], WINDOW), tag="Wren", look=WINDOW),
        },
        acts={
            "hero": [{"kind": "expr", "f": 10, "expr": "shock"},
                     {"kind": "doubleTake", "f": 26, "len": 18}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "chatHud": {"lines": [{"f": 4, "text": "Wren joined the game"}]},
            "cam": cam([
                (0, [-2.007, 2.55, 4.369], [-5.05, 0.91, 5.358], 42),
                (35, [-2.098, 2.53, 4.399], [-5.05, 0.91, 5.358], 42),
                (70, [-2.189, 2.51, 4.429], [-5.05, 0.91, 5.358], 42),
            ]),
        },
    )

    # 14 SHE STOPS AT THE HOUSE AND DOES NOT MOVE
    sb.add_shot(
        "14",
        set_name="rebuilt-dawn",
        subject={"at": WINDOW, "h": 1.2},
        shot="three_quarter",
        elevation=5,
        figs={
            "wren": actor(WREN, FACE(WREN, WINDOW), tag="Wren", look=WINDOW),
            "hero": actor(HAL_DOOR, FACE(HAL_DOOR, WREN), tag="Hal", look="wren"),
        },
        acts={
            "wren": [{"kind": "lookUp", "f": 8, "len": 22}],
            "hero": [{"kind": "expr", "f": 12, "expr": "sad"}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "cam": cam([
                (0, [-7.973, 2.55, 3.823], [-5.05, 0.91, 5.125], 46),
                (27, [-7.886, 2.53, 3.862], [-5.05, 0.91, 5.125], 46),
                (55, [-7.798, 2.51, 3.902], [-5.05, 0.91, 5.125], 46),
            ]),
        },
    )

    # 15 THE HOUSE WAS WHOLE. EVERY BOARD IN PLACE.
    sb.add_shot(
        "15",
        set_name="rebuilt-dawn",
        subject={"at": [-6.0, 2.2, 3.0], "h": 2.2},
        shot="wide",
        elevation=10,
        figs={
            "hero": actor(HAL_DOOR, FACE(HAL_DOOR, WINDOW), tag="Hal", look=WINDOW),
            "wren": actor(WREN, FACE(WREN, WINDOW), tag="Wren", look=WINDOW),
        },
        acts={
            "wren": [{"kind": "reach", "f": 8, "len": 22, "target": WINDOW}],
            "hero": [{"kind": "headShake", "f": 22, "len": 18}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "cam": cam([
                (0, [-1.868, 2.55, 4.791], [-5.05, 0.91, 5.125], 46),
                (31, [-1.963, 2.53, 4.801], [-5.05, 0.91, 5.125], 46),
                (63, [-2.058, 2.51, 4.811], [-5.05, 0.91, 5.125], 46),
            ]),
        },
    )

    # 16 "WHO DID THIS?"
    sb.add_shot(
        "16",
        set_name="rebuilt-dawn",
        subject="group:wren,hero",
        shot="two_shot",
        elevation=5,
        figs={
            "wren": actor(WREN, FACE(WREN, HAL_TURN), tag="Wren", look="hero"),
            "hero": actor(HAL_TURN, FACE(HAL_TURN, WREN), tag="Hal", look="wren"),
        },
        acts={
            "wren": [{"kind": "talk", "f": 4, "len": 20}, {"kind": "expr", "f": 10, "expr": "worried"}],
            "hero": [{"kind": "duck", "f": 18, "len": 16}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "chatHud": {"lines": [
                {"f": 6, "sender": "Wren", "senderColor": "#f472b6", "text": "who fixed my house?"},
            ]},
            "cam": cam([
                (0, [-2.725, 1.35, 10.59], [-5.125, 0.91, 5.2], 46),
                (28, [-2.797, 1.33, 10.428], [-5.125, 0.91, 5.2], 46),
                (57, [-2.869, 1.31, 10.267], [-5.125, 0.91, 5.2], 46),
            ]),
        },
    )

    # 17 NOBODY ANSWERED, BECAUSE HE WAS ALREADY WALKING AWAY
    sb.add_shot(
        "17",
        set_name="rebuilt-dawn",
        subject={"at": [-2.4, 1.0, 5.2], "h": 2.0},
        shot="wide",
        elevation=10,
        figs={
            "hero": walk_path([HAL_DOOR, [0.40, 0.0, 6.10], [3.40, 0.0, 6.80]],
                              speed=0.11, facing=FACE([0.40, 0.0, 6.10], WALK_OFF),
                              tag="Hal", look=WALK_OFF),
            "wren": actor(WREN, FACE(WREN, HAL_DOOR), tag="Wren", look="hero"),
        },
        acts={
            "wren": [{"kind": "expr", "f": 12, "expr": "sad"},
                     {"kind": "headDrop", "f": 40, "len": 24}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "tags": ["ignore:hero"],
            "cam": cam([
                (0, [-3.857, 2.55, 7.724], [-6.4, 0.91, 4.9], 42),
                (42, [-3.934, 2.53, 7.639], [-6.4, 0.91, 4.9], 42),
                (83, [-4.01, 2.51, 7.555], [-6.4, 0.91, 4.9], 42),
            ]),
        },
    )

    # 18 SHE LEFT A SIGN BY THE DOOR — a real board, readable on camera
    sb.add_shot(
        "18",
        set_name="rebuilt-dawn",
        cut=True,
        subject={"at": [SIGN_AT[0], 1.2, SIGN_AT[2]], "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={
            "wren": actor([-6.95, 0.0, 4.35], FACE([-6.95, 0.0, 4.35], SIGN_AT),
                          tag="Wren", look=[SIGN_AT[0], 1.2, SIGN_AT[2]]),
        },
        acts={
            "wren": [{"kind": "place", "f": 10, "len": 18},
                     {"kind": "expr", "f": 44, "expr": "sad"},
                     {"kind": "headDrop", "f": 62, "len": 24}],
        },
        raw={
            "blockProps": [sign_board()],
            "worldMarks": [sign_text(0.34)],
            "cam": cam([
                (0, [-9.493, 2.55, 7.174], [-6.95, 0.91, 4.35], 42),
                (44, [-9.416, 2.53, 7.089], [-6.95, 0.91, 4.35], 42),
                (88, [-9.34, 2.51, 7.005], [-6.95, 0.91, 4.35], 42),
            ]),
        },
    )

    # 19 HE READ IT ONCE AND KEPT WALKING
    sb.add_shot(
        "19",
        set_name="rebuilt-dawn",
        cut=True,
        subject="hero",
        shot="over_shoulder",
        elevation=5,
        figs={
            "hero": walk_path([[-4.55, 0.0, 5.30], [-6.60, 0.0, 4.60]], speed=0.045,
                              tag="Hal", look=[SIGN_AT[0], 1.15, SIGN_AT[2]]),
        },
        acts={
            "hero": [{"kind": "nod", "f": 10, "n": 1},
                     {"kind": "headDrop", "f": 46, "len": 18}],
        },
        raw={
            "blockProps": [sign_board()],
            "worldMarks": [sign_text(0.30)],
            "cam": cam([
                (0, [-8.931, 1.95, 5.538], [-5.801, 0.91, 4.873], 42),
                (40, [-8.837, 1.93, 5.518], [-5.801, 0.91, 4.873], 42),
                (81, [-8.743, 1.91, 5.498], [-5.801, 0.91, 4.873], 42),
            ]),
        },
    )

    # ---------- ALIVE DAY BLOCK 20-22 ----------
    # 20 THE VILLAGE FILLING BACK UP
    sb.add_shot(
        "20",
        set_name="alive-day",
        cut=True,
        subject={"at": [-2.0, 1.2, 4.4], "h": 2.2},
        shot="wide",
        elevation=12,
        figs={
            "hero": actor([-2.60, 0.0, 5.60], FACE([-2.60, 0.0, 5.60], WINDOW), tag="Hal", look=WINDOW),
            "wren": actor(WREN, FACE(WREN, [-2.60, 0.0, 5.60]), tag="Wren", look="hero"),
            "kane": walk_path([[1.60, 0.0, 6.40], KANE_NEAR], speed=0.035,
                              facing=FACE([1.60, 0.0, 6.40], [-2.60, 0.0, 5.60]),
                              tag="Kane", look="hero"),
        },
        acts={
            "kane": [{"kind": "wave", "f": 6, "len": 24}],
            "wren": [{"kind": "expr", "f": 8, "expr": "happy"}],
            "hero": [{"kind": "place", "f": 18, "len": 18}],
        },
        props=[{"id": "fix-planks", "item": "oak_planks", "at": [-3.4, 0.1, 5.2]}],
        raw={
            "blockProps": [window_unit(panes=4)],
            "cam": cam([
                (0, [-0.124, 2.55, 4.79], [-4.5, 0.91, 5.25], 46),
                (32, [-0.255, 2.53, 4.804], [-4.5, 0.91, 5.25], 46),
                (65, [-0.387, 2.51, 4.818], [-4.5, 0.91, 5.25], 46),
            ]),
        },
    )

    # 21 NOT AN UPDATE. ONE GUY.
    sb.add_shot(
        "21",
        set_name="alive-day",
        subject="group:hero,kane",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": actor([-2.60, 0.0, 5.60], FACE([-2.60, 0.0, 5.60], KANE_NEAR),
                          tag="Hal", look="kane"),
            "kane": actor(KANE_NEAR, FACE(KANE_NEAR, [-2.60, 0.0, 5.60]),
                          tag="Kane", look="hero"),
            "wren": actor(WREN, FACE(WREN, [-2.60, 0.0, 5.60]), tag="Wren", look="hero"),
        },
        acts={
            "kane": [{"kind": "thumbsUp", "f": 10, "len": 24}],
            "hero": [{"kind": "shrug", "f": 30, "len": 20}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "cam": cam([
                (0, [-5.418, 2.55, 6.764], [-2.375, 0.91, 5.775], 46),
                (38, [-5.327, 2.53, 6.734], [-2.375, 0.91, 5.775], 46),
                (76, [-5.236, 2.51, 6.705], [-2.375, 0.91, 5.775], 46),
            ]),
        },
    )

    # 22 HE STILL HAD ONE BROKEN HOUSE LEFT TO DO
    sb.add_shot(
        "22",
        set_name="alive-day",
        subject={"at": [-13.0, 1.6, 3.0], "h": 2.2},
        shot="wide",
        elevation=11,
        figs={
            "hero": walk_path([[-2.60, 0.0, 5.60], [-12.00, 0.0, 5.30]],
                              speed=0.105, tag="Hal", look=[-18.0, 1.4, 5.2]),
            "wren": actor(WREN, FACE(WREN, [-14.0, 0.0, 5.20]), tag="Wren",
                          look=[-14.0, 1.2, 5.2]),
            "kane": actor(KANE_NEAR, FACE(KANE_NEAR, [-14.0, 0.0, 5.2]),
                          tag="Kane", look=[-14.0, 1.2, 5.2]),
        },
        acts={
            "wren": [{"kind": "wave", "f": 8, "len": 24}],
            "kane": [{"kind": "nod", "f": 14, "n": 2}],
        },
        raw={
            "blockProps": [window_unit(panes=4)],
            "endToast": {"f": 20, "text": "Subscribed"},
            "cam": cam([
                (0, [-14.105, 1.35, 5.979], [-6.546, 0.91, 5.185], 38),
                (39, [-13.878, 1.33, 5.955], [-6.546, 0.91, 5.185], 38),
                (78, [-13.651, 1.31, 5.931], [-6.546, 0.91, 5.185], 38),
            ]),
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
