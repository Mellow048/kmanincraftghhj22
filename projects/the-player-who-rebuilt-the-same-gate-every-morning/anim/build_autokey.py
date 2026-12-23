#!/usr/bin/env python3
"""Shot choreography for `the-player-who-rebuilt-the-same-gate-every-morning` (22 cues).

Wren rebuilds a gate every morning. Somebody knocks it down every night. The
somebody is the village elder, and she has been doing it carefully, on purpose,
to turn travellers back from a road that ends in nothing.

Every beat is carried by a physical object: the gate itself, the plank in his
hand, the axe in hers, the neat pile of planks she leaves, and the road that
runs out of gravel into nothing. No floating captions stand in for staging.

Sets: gate-day (01-07, 19, 21-22) -> gate-night (08-11, 15-18)
      -> gate-down (12-14) -> road-gone (20)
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

# ---- geography (the gate is a real row of planks at z=0) --------------------
GATE_MID = [0.0, 1.4, 0.0]
GATE_TOP = [0.0, 5.0, 0.0]
GATE_L = [-3.6, 1.2, 0.0]
GATE_R = [3.6, 1.2, 0.0]

WREN = [1.6, 0.0, 4.6]          # he stands on the road, facing his gate
WREN_HIDE = [6.4, 0.0, 2.4]     # he hides behind the corner of the wall
ELDER = [-1.4, 0.0, 2.6]        # she comes in through the gate
ELDER_GATE = [3.4, 0.0, 1.35]   # she works at the end of the gate nearest his hiding place   # she stands right at the planks to pull them
PILE = [10.0, 0.6, 6.2]         # where she stacks what she takes down
PILE_STAND = [9.0, 0.0, 4.8]
PILE_APPROACH = [9.0, 0.0, 2.6]
PILE_EXIT = [13.0, 0.0, 1.0]
ROAD_END = [0.0, 0.6, 52.0]
ROAD_PAST = [0.0, 1.4, 7.0]
DOORWAY = [-1.4, 0.0, 4.2]      # she walks out of the village toward him

# close-range positions so a 9:16 frame can hold both bodies
WREN_ASK = [0.9, 0.0, 4.2]
ELDER_ASK = [-1.0, 0.0, 4.0]
WREN_BESIDE = [2.2, 0.0, 3.2]

FRAME = "#6b4a2f"
BOARD = "#c8a06a"
PLANK_C = "#b08a55"
STONE = "#8a8a8a"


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


# ---- physical props --------------------------------------------------------
def plank_box(bx, by, bz, yaw=0.0, length=2.4, width=0.42, thick=0.09):
    """One cut plank, long axis along local X, rotated by `yaw` degrees."""
    return {"size": [length, thick, width], "off": [float(bx), float(by), float(bz)],
            "color": PLANK_C}


def plank_stack(bx, by, bz, count=9, yaw=0.0):
    """A neat pile: planks laid flat, each course a little shorter than the last."""
    boxes = []
    for i in range(count):
        inset = 0.06 * i
        boxes.append({"size": [2.30 - inset, 0.11, 0.46 - inset * 0.35],
                      "off": [0.0, round(0.06 * i, 3), 0.0],
                      "color": PLANK_C})
    # the two bearers under the pile so it does not float
    boxes.append({"size": [2.10, 0.10, 0.16], "off": [0.0, -0.08, 0.0],
                  "color": FRAME})
    return {"path": [{"f": 0, "at": [float(bx), float(by), float(bz)], "rot": [0.0, float(yaw), 0.0]}],
            "boxes": boxes, "shadow": True}


def loose_planks(bx, by, bz, count=4, yaw=12.0, spread=0.5):
    """A few planks dropped where the gate stood, not yet stacked."""
    boxes = []
    for i in range(count):
        boxes.append({"size": [2.10 - 0.14 * i, 0.10, 0.44],
                      "off": [round(0.16 * i, 3),
                              round(0.07 * i, 3),
                              round(spread * (i % 2) - 0.4, 3)],
                      "color": PLANK_C})
    return {"path": [{"f": 0, "at": [float(bx), float(by), float(bz)], "rot": [0.0, float(yaw), 0.0]}],
            "boxes": boxes, "shadow": True}


def axe_prop(bx, by, bz, yaw=0.0):
    """The elder's axe, leaning where she leaves it at the foot of the gate."""
    boxes = [
        {"size": [0.08, 0.94, 0.08], "off": [0.0, 0.47, 0.0], "color": FRAME},   # haft
        {"size": [0.30, 0.34, 0.07], "off": [0.0, 0.90, 0.0], "color": STONE},   # head
        {"size": [0.06, 0.30, 0.10], "off": [0.17, 0.90, 0.0], "color": "#6d7278"},  # bit
    ]
    return {"path": [{"f": 0, "at": [float(bx), float(by), float(bz)], "rot": [0.0, float(yaw), 0.0]}],
            "boxes": boxes, "shadow": True}


def gate_post(bx, bz, height=5.2):
    """A gate pillar, so the gap the gate fills is visible when it is down."""
    return {"path": [{"f": 0, "at": [float(bx), 0.0, float(bz)]}],
            "boxes": [{"size": [0.46, height, 0.46], "off": [0.0, height * 0.5, 0.0],
                       "color": FRAME},
                      {"size": [0.62, 0.16, 0.62], "off": [0.0, height, 0.0],
                       "color": "#5a3d26"}],
            "shadow": True}


def worn_sign(bx, bz, yaw=0.0):
    """The road sign at the far end: a board with the letters worn off it."""
    return {"path": [{"f": 0, "at": [float(bx), 0.0, float(bz)]}],
            "boxes": [{"size": [0.11, 1.35, 0.11], "off": [0.0, 0.67, 0.0], "color": FRAME},
                      {"size": [1.35, 0.58, 0.08], "off": [0.0, 1.30, 0.0],
                       "color": BOARD},
                      # faded, half-scraped lettering
                      {"size": [1.00, 0.06, 0.02], "off": [0.0, 1.44, 0.06],
                       "color": "#8d7452"},
                      {"size": [0.62, 0.06, 0.02], "off": [-0.12, 1.28, 0.06],
                       "color": "#8d7452"}],
            "shadow": True}


def gate_fill(bx, by, bz, rows=6, cols=7, yaw=0.0):
    """The gate leaf rebuilt plank by plank, used for the `gate-down` comparison."""
    boxes = []
    for r in range(rows):
        for c in range(cols):
            boxes.append({"size": [0.62, 0.62, 0.13],
                          "off": [round(-1.85 + 0.62 * c, 3), round(0.34 + 0.62 * r, 3), 0.0],
                          "color": PLANK_C if (r + c) % 2 else "#c09a62"})
    return {"path": [{"f": 0, "at": [float(bx), float(by), float(bz)], "rot": [0.0, float(yaw), 0.0]}],
            "boxes": boxes, "shadow": True}


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "elder": "server_owner",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ================= 01-03 : THE ROUTINE (gate-day) =================
    # 01 HOOK -- the gate stands whole, and one man is putting the last plank in it
    sb.add_shot(
        "01",
        set_name="gate-day",
        subject={"at": [0.0, 2.2, 1.2], "h": 3.8},
        shot="wide",
        elevation=9,
        figs={"hero": actor([1.05, 0.0, 1.9], FACE([1.05, 0.0, 1.9], [1.9, 1.2, 0.1]),
                            tag="Wren", look=[1.9, 1.2, 0.1])},
        acts={"hero": [{"kind": "place", "f": 10, "len": 26, "target": [1.9, 1.2, 0.1]},
                       {"kind": "place", "f": 44, "len": 22, "target": [1.9, 1.2, 0.1]}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
        raw={"blockProps": [gate_post(-3.9, 0.0), gate_post(3.9, 0.0),
                            loose_planks(-1.4, 0.10, 1.5, count=3, yaw=-6.0)],
             "cam": cam([
                (0, [4.341, 1.35, 3.8], [1.05, 0.91, 1.9], 46),
                (44, [4.242, 1.33, 3.743], [1.05, 0.91, 1.9], 46),
                (88, [4.143, 1.31, 3.686], [1.05, 0.91, 1.9], 46),
            ])},
    )

    # 02 THREE YEARS, SEVEN THOUSAND MORNINGS -- his hands on the same cut board
    sb.add_shot(
        "02",
        set_name="gate-day",
        subject={"at": [1.6, 1.2, 0.4], "h": 1.1},
        shot="closeup",
        elevation=3,
        figs={"hero": actor([1.05, 0.0, 1.9], FACE([1.05, 0.0, 1.9], [1.9, 1.2, 0.1]),
                            tag="Wren", look=[1.9, 1.2, 0.1])},
        acts={"hero": [{"kind": "place", "f": 8, "len": 30, "target": [1.9, 1.2, 0.1]},
                       {"kind": "patChest", "f": 40, "len": 22}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
        raw={"blockProps": [loose_planks(2.4, 0.10, 1.0, count=4, yaw=8.0)],
             "cam": cam([
                (0, [4.767, 2.55, 2.69], [1.05, 0.91, 1.9], 42),
                (44, [4.655, 2.53, 2.666], [1.05, 0.91, 1.9], 42),
                (88, [4.544, 2.51, 2.643], [1.05, 0.91, 1.9], 42),
            ])},
    )

    # 03 SO THIS MORNING HE DID NOT REBUILD IT -- he sets the plank down and stops
    sb.add_shot(
        "03",
        set_name="gate-day",
        subject={"at": [1.2, 1.4, 1.9], "h": 2.0},
        shot="three_quarter",
        elevation=5,
        figs={"hero": actor([1.05, 0.0, 1.9], FACE([1.05, 0.0, 1.9], [1.9, 1.6, 0.1]),
                            tag="Wren", look=[1.9, 1.6, 0.1])},
        acts={"hero": [{"kind": "place", "f": 6, "len": 24, "target": [2.0, 0.2, 1.4]},
                       {"kind": "lookUp", "f": 34, "len": 22}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
        raw={"blockProps": [gate_post(-3.9, 0.0), gate_post(3.9, 0.0),
                            loose_planks(2.0, 0.10, 1.4, count=5, yaw=-4.0)],
             "cam": cam([
                (0, [-4.022, 1.35, 1.367], [1.05, 0.91, 1.9], 42),
                (44, [-3.87, 1.33, 1.383], [1.05, 0.91, 1.9], 42),
                (88, [-3.718, 1.31, 1.399], [1.05, 0.91, 1.9], 42),
            ])},
    )

    # 04 THE GATE IS THE ONLY WAY IN -- the gate filling the whole gap in the wall
    sb.add_shot(
        "04",
        set_name="gate-day",
        subject={"at": GATE_MID, "h": 3.0},
        shot="high_angle",
        elevation=12,
        figs={"hero": actor([1.05, 0.0, 1.9], FACE([1.05, 0.0, 1.9], GATE_MID),
                            tag="Wren", look=GATE_MID)},
        acts={"hero": [{"kind": "point", "f": 8, "len": 24, "target": GATE_MID}]},
        raw={"blockProps": [gate_post(-3.9, 0.0), gate_post(3.9, 0.0),
                            gate_fill(0.0, 0.0, 0.0, rows=7, cols=12)],
             "cam": cam([
                (0, [-3.8, 1.35, 3.476], [1.05, 0.91, 1.9], 42),
                (44, [-3.655, 1.33, 3.429], [1.05, 0.91, 1.9], 42),
                (88, [-3.509, 1.31, 3.381], [1.05, 0.91, 1.9], 42),
            ])},
    )

    # 05 EVERY PLANK HERE HE CUT HIMSELF -- the stack of them, cut square
    sb.add_shot(
        "05",
        set_name="gate-day",
        subject={"at": [2.2, 0.5, 1.6], "h": 0.9},
        shot="detail",
        elevation=2,
        figs={"hero": actor([1.05, 0.0, 1.9], FACE([1.05, 0.0, 1.9], [2.2, 0.4, 1.6]),
                            tag="Wren", look=[2.2, 0.4, 1.6])},
        acts={"hero": [{"kind": "lookHands", "f": 8, "len": 24}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
        raw={"blockProps": [plank_stack(2.2, 0.14, 1.6, count=7, yaw=-8.0),
                            loose_planks(0.9, 0.10, 2.3, count=2, yaw=22.0)],
             "cam": cam([
                (0, [2.596, 1.35, 5.371], [1.05, 0.91, 1.9], 46),
                (44, [2.549, 1.33, 5.267], [1.05, 0.91, 1.9], 46),
                (88, [2.503, 1.31, 5.163], [1.05, 0.91, 1.9], 46),
            ])},
    )

    # 06 THE VILLAGE ASKED HIM TO STOP -- he turns from the gate to the people
    sb.add_shot(
        "06",
        set_name="gate-day",
        subject={"at": [1.6, 1.5, 3.0], "h": 2.0},
        shot="medium",
        elevation=4,
        figs={"hero": actor([1.05, 0.0, 1.9], FACE([1.05, 0.0, 1.9], DOORWAY),
                            tag="Wren", look="cam")},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 26},
                       {"kind": "expr", "f": 36, "expr": "worried"}]},
        raw={"blockProps": [gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [-1.184, 1.35, 4.974], [1.05, 0.91, 1.9], 46),
                (44, [-1.117, 1.33, 4.882], [1.05, 0.91, 1.9], 46),
                (88, [-1.05, 1.31, 4.79], [1.05, 0.91, 1.9], 46),
            ])},
    )

    # 07 "A GATE THAT GETS REBUILT IS STILL A GATE" -- his hand flat on the boards
    sb.add_shot(
        "07",
        set_name="gate-day",
        subject={"at": [0.4, 1.6, 0.6], "h": 1.9},
        shot="low_angle",
        elevation=2,
        figs={"hero": actor([1.05, 0.0, 1.9], FACE([1.05, 0.0, 1.9], [0.4, 1.5, 0.1]),
                            tag="Wren", look=[0.4, 1.5, 0.1])},
        acts={"hero": [{"kind": "talk", "f": 6, "len": 26},
                       {"kind": "reach", "f": 30, "len": 20, "target": [0.4, 1.4, 0.15]},
                       {"kind": "nod", "f": 50, "len": 14}]},
        raw={"blockProps": [gate_fill(0.0, 0.0, 0.0, rows=4, cols=8),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [4.767, 2.55, 1.11], [1.05, 0.91, 1.9], 42),
                (44, [4.655, 2.53, 1.134], [1.05, 0.91, 1.9], 42),
                (88, [4.544, 2.51, 1.157], [1.05, 0.91, 1.9], 42),
            ])},
    )

    # ================= 08-11 : THE NIGHT (gate-night) =================
    # 08 TWO IN THE MORNING -- he is crouched behind the wall, the gate lit alone
    sb.add_shot(
        "08",
        set_name="gate-night",
        cut=True,
        subject={"at": GATE_MID, "h": 2.6},
        shot="wide",
        elevation=7,
        figs={"hero": actor(WREN_HIDE, FACE(WREN_HIDE, GATE_MID),
                            tag="Wren", look=GATE_MID)},
        acts={"hero": [{"kind": "crouch", "f": 6, "len": 40}]},
        raw={"storm": {"keys": [[0, 0.35], ["end", 0.30]], "rain": 0.2},
             "blockProps": [gate_fill(0.0, 0.0, 0.0, rows=7, cols=12),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [3.857, 2.55, 5.224], [6.4, 0.91, 2.4], 42),
                (44, [3.934, 2.53, 5.139], [6.4, 0.91, 2.4], 42),
                (88, [4.01, 2.51, 5.055], [6.4, 0.91, 2.4], 42),
            ])},
    )

    # 09 NOT A GRIEFER. NOT A MOB -- Wren's face over the wall, watching a shape come
    sb.add_shot(
        "09",
        set_name="gate-night",
        subject={"at": [3.6, 1.2, 2.4], "h": 1.2},
        shot="over_shoulder",
        elevation=4,
        figs={"hero": actor(WREN_HIDE, FACE(WREN_HIDE, ELDER),
                            tag="Wren", look=ELDER)},
        acts={"hero": [{"kind": "crouch", "f": 6, "len": 30},
                       {"kind": "expr", "f": 42, "expr": "worried"}]},
        raw={"storm": {"keys": [[0, 0.35], ["end", 0.28]], "rain": 0.25},
             "blockProps": [gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [8.3, 2.55, 5.691], [6.4, 0.91, 2.4], 42),
                (44, [8.243, 2.53, 5.592], [6.4, 0.91, 2.4], 42),
                (88, [8.186, 2.51, 5.493], [6.4, 0.91, 2.4], 42),
            ])},
    )

    # 10 IT WAS THE VILLAGE ELDER, WITH AN AXE -- she is at the gate, axe up
    sb.add_shot(
        "10",
        set_name="gate-night",
        subject={"at": ELDER_GATE, "h": 2.1},
        shot="medium",
        elevation=5,
        figs={"hero": actor(WREN_HIDE, FACE(WREN_HIDE, ELDER_GATE),
                            tag="Wren", look=ELDER_GATE),
              "elder": actor(ELDER_GATE, FACE(ELDER_GATE, GATE_MID),
                             tag="the elder", look=GATE_MID)},
        acts={"elder": [{"kind": "swing", "f": 14, "len": 24},
                        {"kind": "swing", "f": 46, "len": 22}],
              "hero": [{"kind": "expr", "f": 8, "expr": "shock"}]},
        props=[{"id": "elder-axe", "item": "iron_axe", "heldBy": "elder"}],
        raw={"storm": {"keys": [[0, 0.35], ["end", 0.28]], "rain": 0.25},
             "blockProps": [gate_fill(0.0, 0.0, 0.0, rows=7, cols=12),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [1.121, 2.55, 1.478], [4.9, 0.91, 1.875], 42),
                (44, [1.234, 2.53, 1.49], [4.9, 0.91, 1.875], 42),
                (88, [1.348, 2.51, 1.502], [4.9, 0.91, 1.875], 42),
            ])},
    )

    # 11 WREN DID NOT MOVE. HE DID NOT BREATHE -- tight on his face, gate behind
    sb.add_shot(
        "11",
        set_name="gate-night",
        subject={"at": WREN_HIDE, "h": 1.55},
        shot="closeup",
        elevation=3,
        figs={"hero": actor(WREN_HIDE, FACE(WREN_HIDE, ELDER_GATE),
                            tag="Wren", look=ELDER_GATE),
              "elder": actor(ELDER_GATE, FACE(ELDER_GATE, GATE_MID),
                             tag="the elder", look=GATE_MID)},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "worried"},
                       {"kind": "crouch", "f": 18, "len": 26}],
              "elder": [{"kind": "drag", "f": 20, "len": 24}]},
        props=[{"id": "elder-plank", "item": "oak_planks", "heldBy": "elder"}],
        raw={"storm": {"keys": [[0, 0.30], ["end", 0.24]], "rain": 0.3},
             "blockProps": [gate_fill(0.0, 0.0, 0.0, rows=5, cols=9),
                            gate_post(-3.9, 0.0)],
             "cam": cam([
                (0, [-0.2, 1.35, 1.875], [4.9, 0.91, 1.875], 38),
                (44, [-0.047, 1.33, 1.875], [4.9, 0.91, 1.875], 38),
                (88, [0.106, 1.31, 1.875], [4.9, 0.91, 1.875], 38),
            ])},
    )

    # ================= 12-14 : THE PLANK PILE (gate-down) =================
    # 12 SHE TOOK THE GATE DOWN PLANK BY PLANK -- and did it carefully
    sb.add_shot(
        "12",
        set_name="gate-down",
        cut=True,
        subject={"at": [0.4, 1.2, 0.4], "h": 2.4},
        shot="medium",
        elevation=5,
        figs={"elder": actor([0.4, 0.0, 1.4], FACE([0.4, 0.0, 1.4], [1.9, 0.6, 0.6]),
                             tag="the elder", look=[1.9, 0.6, 0.6])},
        acts={"elder": [{"kind": "drag", "f": 6, "len": 24},
                        {"kind": "place", "f": 34, "len": 20, "target": [1.9, 0.2, 0.6]}]},
        props=[{"id": "elder-plank", "item": "oak_planks", "heldBy": "elder"}],
        raw={"storm": {"keys": [[0, 0.24], ["end", 0.18]], "rain": 0.2},
             "blockProps": [gate_post(-3.9, 0.0), gate_post(3.9, 0.0),
                            loose_planks(-1.3, 0.10, 0.7, count=5, yaw=-8.0),
                            loose_planks(1.9, 0.10, 0.6, count=3, yaw=10.0)],
             "cam": cam([
                (0, [2.943, 2.55, 4.224], [0.4, 0.91, 1.4], 42),
                (44, [2.866, 2.53, 4.139], [0.4, 0.91, 1.4], 42),
                (88, [2.79, 2.51, 4.055], [0.4, 0.91, 1.4], 42),
            ])},
    )

    # 13 THEN SHE SET EVERY PLANK IN A NEAT PILE -- the pile squared, her hands on it
    sb.add_shot(
        "13",
        set_name="gate-down",
        subject={"at": [PILE[0], 0.7, PILE[2]], "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={"elder": walk_path(["prev", PILE_APPROACH, PILE_STAND], speed=0.075,
                                 facing=FACE(PILE_APPROACH, PILE),
                                 tag="the elder", look=PILE)},
        acts={"elder": [{"kind": "place", "f": 26, "len": 20, "target": PILE}]},
        props=[{"id": "elder-plank", "item": "oak_planks", "heldBy": "elder"}],
        raw={"storm": {"keys": [[0, 0.18], ["end", 0.14]], "rain": 0.15},
             "blockProps": [plank_stack(PILE[0], 0.16, PILE[2], count=11, yaw=-4.0),
                            axe_prop(PILE[0] - 1.5, 0.0, PILE[2] + 0.6, yaw=12.0)],
             "cam": cam([
                (0, [9.342, 2.55, 3.062], [3.668, 0.91, 1.856], 38),
                (44, [9.171, 2.53, 3.026], [3.668, 0.91, 1.856], 38),
                (88, [9.001, 2.51, 2.99], [3.668, 0.91, 1.856], 38),
            ])},
    )

    # 14 AND LEFT. SEVEN THOUSAND TIMES -- she walks off, the pile is what remains
    sb.add_shot(
        "14",
        set_name="gate-down",
        subject={"at": [PILE[0] - 2.5, 1.0, PILE[2] - 1.0], "h": 2.6},
        shot="high_angle",
        elevation=13,
        figs={"elder": walk_path(["prev", PILE_EXIT], speed=0.085,
                                 facing=FACE(PILE_APPROACH, PILE_EXIT),
                                 tag="the elder", look=PILE_EXIT)},
        acts={"elder": [{"kind": "expr", "f": 6, "expr": "neutral"}]},
        raw={"storm": {"keys": [[0, 0.14], ["end", 0.10]], "rain": 0.1},
             "blockProps": [plank_stack(PILE[0], 0.16, PILE[2], count=11, yaw=-4.0),
                            axe_prop(PILE[0] - 1.5, 0.0, PILE[2] + 0.6, yaw=12.0),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [14.235, 2.55, -1.451], [11.237, 0.91, 2.675], 38),
                (44, [14.145, 2.53, -1.328], [11.237, 0.91, 2.675], 38),
                (88, [14.055, 2.51, -1.204], [11.237, 0.91, 2.675], 38),
            ])},
    )

    # ================= 15-18 : WHY (gate-night) =================
    # 15 THE NEXT MORNING WREN ASKED HER WHY -- but at night, and the gate is whole
    sb.add_shot(
        "15",
        set_name="gate-night",
        cut=True,
        subject={"at": [0.0, 1.5, 4.1], "h": 2.0},
        shot="two_shot",
        elevation=5,
        figs={"hero": actor(WREN_ASK, FACE(WREN_ASK, ELDER_ASK),
                            tag="Wren", look=ELDER_ASK),
              "elder": actor(ELDER_ASK, FACE(ELDER_ASK, WREN_ASK),
                             tag="the elder", look=WREN_ASK)},
        acts={"hero": [{"kind": "talk", "f": 8, "len": 26}],
              "elder": [{"kind": "armsCrossed", "f": 8, "len": 30}]},
        raw={"storm": {"keys": [[0, 0.30], ["end", 0.26]], "rain": 0.2},
             "blockProps": [gate_fill(0.0, 0.0, 0.0, rows=7, cols=12),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [-2.874, 2.55, 6.643], [-0.05, 0.91, 4.1], 46),
                (44, [-2.789, 2.53, 6.566], [-0.05, 0.91, 4.1], 46),
                (88, [-2.705, 2.51, 6.49], [-0.05, 0.91, 4.1], 46),
            ])},
    )

    # 16 "THE ROAD PAST THE GATE LEADS NOWHERE" -- she says it plainly, into his face
    sb.add_shot(
        "16",
        set_name="gate-night",
        subject={"at": ELDER_ASK, "h": 1.75},
        shot="medium",
        elevation=4,
        figs={"hero": actor(WREN_ASK, FACE(WREN_ASK, ELDER_ASK),
                            tag="Wren", look=ELDER_ASK),
              "elder": actor(ELDER_ASK, FACE(ELDER_ASK, WREN_ASK),
                             tag="the elder", look=WREN_ASK)},
        acts={"elder": [{"kind": "talk", "f": 6, "len": 28},
                        {"kind": "expr", "f": 38, "expr": "sad"}]},
        raw={"storm": {"keys": [[0, 0.26], ["end", 0.22]], "rain": 0.2},
             "blockProps": [gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [2.774, 2.55, 1.557], [-0.05, 0.91, 4.1], 46),
                (44, [2.689, 2.53, 1.634], [-0.05, 0.91, 4.1], 46),
                (88, [2.605, 2.51, 1.71], [-0.05, 0.91, 4.1], 46),
            ])},
    )

    # 17 "BUT IF THE GATE STAYED UP, TRAVELLERS WOULD KEEP WALKING IT" -- she points
    sb.add_shot(
        "17",
        set_name="gate-night",
        subject={"at": [-0.4, 1.4, 2.4], "h": 2.0},
        shot="over_shoulder",
        elevation=5,
        figs={"hero": actor(WREN_ASK, FACE(WREN_ASK, ELDER_ASK),
                            tag="Wren", look=ELDER_ASK),
              "elder": actor(ELDER_ASK, FACE(ELDER_ASK, ROAD_PAST),
                             tag="the elder", look=ROAD_PAST)},
        acts={"elder": [{"kind": "point", "f": 8, "len": 26, "target": ROAD_PAST}]},
        raw={"storm": {"keys": [[0, 0.22], ["end", 0.18]], "rain": 0.15},
             "blockProps": [gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [-2.973, 2.25, 5.402], [-0.05, 0.91, 4.1], 42),
                (44, [-2.886, 2.23, 5.363], [-0.05, 0.91, 4.1], 42),
                (88, [-2.798, 2.21, 5.323], [-0.05, 0.91, 4.1], 42),
            ])},
    )

    # 18 SO SHE TOOK IT DOWN EVERY NIGHT -- she mimes the pull, and drops her head
    sb.add_shot(
        "18",
        set_name="gate-night",
        subject={"at": [0.0, 1.4, 3.6], "h": 2.0},
        shot="medium",
        elevation=5,
        figs={"hero": actor(WREN_ASK, FACE(WREN_ASK, ELDER_ASK),
                            tag="Wren", look=ELDER_ASK),
              "elder": actor(ELDER_ASK, FACE(ELDER_ASK, GATE_MID),
                             tag="the elder", look=GATE_MID)},
        acts={"elder": [{"kind": "drag", "f": 8, "len": 24},
                        {"kind": "headDrop", "f": 36, "len": 26}],
              "hero": [{"kind": "expr", "f": 30, "expr": "sad"}]},
        props=[{"id": "elder-plank", "item": "oak_planks", "heldBy": "elder"}],
        raw={"storm": {"keys": [[0, 0.18], ["end", 0.14]], "rain": 0.15},
             "blockProps": [gate_fill(0.0, 0.0, 0.0, rows=7, cols=10),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "cam": cam([
                (0, [-2.639, 2.25, 2.219], [-0.05, 0.91, 4.1], 42),
                (44, [-2.561, 2.23, 2.276], [-0.05, 0.91, 4.1], 42),
                (88, [-2.484, 2.21, 2.332], [-0.05, 0.91, 4.1], 42),
            ])},
    )

    # ================= 19-22 : THE LAST MORNING (gate-day) =================
    # 19 WREN REBUILT THE GATE THAT MORNING -- hammer, planks, the whole leaf going in
    sb.add_shot(
        "19",
        set_name="gate-day",
        cut=True,
        subject={"at": [0.0, 2.0, 1.0], "h": 3.4},
        shot="wide",
        elevation=8,
        figs={"hero": actor([1.05, 0.0, 1.9], FACE([1.05, 0.0, 1.9], [1.9, 1.2, 0.1]),
                            tag="Wren", look=[1.9, 1.2, 0.1])},
        acts={"hero": [{"kind": "place", "f": 10, "len": 26, "target": [1.9, 1.2, 0.1]},
                       {"kind": "place", "f": 42, "len": 24, "target": [1.9, 1.9, 0.1]}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
        raw={"blockProps": [gate_fill(0.0, 0.0, 0.0, rows=7, cols=12),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0),
                            plank_stack(2.4, 0.14, 1.7, count=4, yaw=-6.0)],
             "cam": cam([
                (0, [6.122, 1.35, 2.433], [1.05, 0.91, 1.9], 42),
                (44, [5.97, 1.33, 2.417], [1.05, 0.91, 1.9], 42),
                (88, [5.818, 1.31, 2.401], [1.05, 0.91, 1.9], 42),
            ])},
    )

    # 20 THE ROAD BEHIND IT IS STILL THERE. NOBODY WALKS IT NOW.
    sb.add_shot(
        "20",
        set_name="road-gone",
        cut=True,
        subject={"at": [0.0, 1.2, 26.0], "h": 3.4},
        shot="low_angle",
        elevation=2,
        figs={},
        raw={"blockProps": [worn_sign(0.0, 46.0),
                            loose_planks(-1.2, 0.10, 40.0, count=2, yaw=30.0)],
             "tags": ["empty_beat"],
             "cam": cam([
                (0, [0.75, 1.7, 6.5], [0.0, 1.55, 44.0], 44),
                (44, [0.65, 1.7, 6.2], [0.0, 1.55, 44.0], 44),
                (89, [0.55, 1.7, 5.9], [0.0, 1.55, 44.0], 44),
            ])},
    )

    # 21 EXCEPT ONE MORNING A YEAR, WHEN HE PULLS THE GATE DOWN HIMSELF
    sb.add_shot(
        "21",
        set_name="gate-day",
        cut=True,
        subject={"at": [0.0, 1.4, 1.2], "h": 2.6},
        shot="medium",
        elevation=5,
        figs={"hero": actor([0.8, 0.0, 1.5], FACE([0.8, 0.0, 1.5], GATE_MID),
                            tag="Wren", look=GATE_MID)},
        acts={"hero": [{"kind": "drag", "f": 8, "len": 24},
                       {"kind": "place", "f": 36, "len": 22, "target": [-1.6, 0.2, 1.4]}]},
        props=[{"id": "wren-plank", "item": "oak_planks", "heldBy": "hero"}],
        raw={"blockProps": [gate_fill(0.0, 0.0, 0.0, rows=5, cols=9),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0),
                            plank_stack(-2.0, 0.14, 1.6, count=5, yaw=-8.0)],
             "cam": cam([
                (0, [-2.024, 2.55, 4.043], [0.8, 0.91, 1.5], 42),
                (44, [-1.939, 2.53, 3.966], [0.8, 0.91, 1.5], 42),
                (88, [-1.855, 2.51, 3.89], [0.8, 0.91, 1.5], 42),
            ])},
    )

    # 22 SOME GATES ARE MEANT TO BE CLOSED -- he stands in the gap, gate gone
    sb.add_shot(
        "22",
        set_name="gate-day",
        subject={"at": [0.0, 1.5, 2.2], "h": 2.2},
        shot="dutch",
        elevation=3,
        roll=5,
        figs={"hero": actor([0.8, 0.0, 1.5], FACE([0.8, 0.0, 1.5], [-9.0, 1.2, 18.0]),
                            tag="Wren", look=[-9.0, 1.2, 18.0])},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "sad"},
                       {"kind": "nod", "f": 30, "len": 18}]},
        raw={"blockProps": [plank_stack(-1.9, 0.14, 0.9, count=11, yaw=-4.0),
                            loose_planks(2.0, 0.10, 1.0, count=3, yaw=14.0),
                            gate_post(-3.9, 0.0), gate_post(3.9, 0.0)],
             "endToast": {"f": 30, "text": "Subscribed"},
             "cam": cam([
                (0, [3.343, 2.55, 4.324], [0.8, 0.91, 1.5], 42),
                (44, [3.266, 2.53, 4.239], [0.8, 0.91, 1.5], 42),
                (88, [3.19, 2.51, 4.155], [0.8, 0.91, 1.5], 42),
            ])},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
