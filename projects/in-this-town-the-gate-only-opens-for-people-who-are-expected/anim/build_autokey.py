#!/usr/bin/env python3
"""Shot choreography for `in-this-town-the-gate-only-opens-for-people-who-are-expected`.

39 shots, one per narration cue:
  gate-day      01-15  the rule, the tries, the note, sunset
  gate-night    16-27  the storm, the held gate, the washed name
  gate-sunrise  28-35, 37-39  dawn rewrite, the morning after, closing
  lane-day      36     the lane inside the town
Raw FX frames use `@word` tokens (resolved against aligned narration at build/stage time);
cameras are explicit two-key `raw.cam` moves so framing never drifts.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import build_cast  # noqa: E402

SLUG = PROJ.name
S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))


def face(a, b):
    return round(-math.degrees(math.atan2(b[0] - a[0], b[2] - a[2])), 1)


def cam2(p0, l0, fov0, p1, l1, fov1):
    return [
        {"f": 0, "pos": list(p0), "look": list(l0), "fov": fov0, "ease": "inOut"},
        {"f": "end", "pos": list(p1), "look": list(l1), "fov": fov1, "ease": "inOut"},
    ]


def dust(f, at, colors=("#9a9a9a", "#6b6b6b", "#c4c4c4"), n=10, speed=1.8):
    return {"f": f, "at": list(at), "colors": list(colors), "n": n, "speed": speed}


def subs(sa, sb, subj, az_a=-12, az_b=14, el_a=5, el_b=4, subj_b=None, **over):
    a = {"shot": sa, "subject": subj, "start": 0, "end": "mid",
         "azimuth": az_a, "azimuthTo": az_a + 6, "elevation": el_a, "elevationTo": max(1, el_a - 1)}
    b = {"shot": sb, "move": "cut", "subject": subj_b or subj, "start": "mid", "end": "end",
         "azimuth": az_b, "azimuthTo": az_b + 3, "elevation": el_b, "elevationTo": max(1, el_b - 1)}
    a.update(over.pop("a", {}))
    b.update(over.pop("b", {}))
    a.update(over)
    return [a, b]


def bx(size, off, color=None, tex=None, uv=None, faces=None):
    b = {"size": list(size), "off": list(off)}
    if tex is not None:
        b["tex"] = tex
    elif faces is not None:
        b["faces"] = faces
    else:
        b["color"] = color
    if uv is not None:
        b["uv"] = list(uv)
    return b


def bkey(f, at, ease=None, rot=None, facing=None, hidden=None):
    k = {"f": f, "at": list(at)}
    if ease is not None:
        k["ease"] = ease
    if rot is not None:
        k["rot"] = list(rot)
    if facing is not None:
        k["facing"] = facing
    if hidden is not None:
        k["hidden"] = hidden
    return k


def bprop(boxes, path, tags=None, shadow=None):
    d = {"boxes": boxes, "path": path}
    if shadow is not None:
        d["shadow"] = shadow
    if tags:
        d["tags"] = list(tags)
    return d


# ---------------------------------------------------------------- the gate panel / chain / latch
RAISED = [14.5, 4.02, 0.14]
CLOSED = [14.5, 0.02, 0.14]
LURCH = [14.5, 3.42, 0.30]
CROOKED = [14.5, 2.28, 0.16]
HELD = [14.5, 2.05, 0.14]

PANEL_BOXES = [
    bx([3.0, 4.0, 0.18], [0, 0, 0], tex="block/oak_planks", uv=[3, 4]),
    bx([0.22, 4.0, 0.08], [-1.25, 0, 0.12], tex="block/spruce_planks", uv=[1, 4]),
    bx([0.22, 4.0, 0.08], [-0.42, 0, 0.12], tex="block/spruce_planks", uv=[1, 4]),
    bx([0.22, 4.0, 0.08], [0.42, 0, 0.12], tex="block/spruce_planks", uv=[1, 4]),
    bx([0.22, 4.0, 0.08], [1.25, 0, 0.12], tex="block/spruce_planks", uv=[1, 4]),
    bx([3.0, 0.22, 0.08], [0, 0.65, 0.12], tex="block/iron_block", uv=[3, 1]),
    bx([3.0, 0.22, 0.08], [0, 3.0, 0.12], tex="block/iron_block", uv=[3, 1]),
]


def panel_static(state):
    if state == "raised":
        return bprop(PANEL_BOXES, [bkey(0, RAISED, rot=[0, 0, 0])], tags=["gate", "panel"])
    if state == "crooked":
        return bprop(PANEL_BOXES, [bkey(0, CROOKED, rot=[8, 0, 10])], tags=["gate", "panel"])
    if state == "held":
        return bprop(PANEL_BOXES, [bkey(0, HELD, rot=[0, 0, 0])], tags=["gate", "panel"])
    return bprop(PANEL_BOXES, [bkey(0, CLOSED, rot=[0, 0, 0])], tags=["gate", "panel"])


def panel_path(path):
    return bprop(PANEL_BOXES, path, tags=["gate", "panel"])


CHAIN_BOXES = [
    bx([0.16, 2.6, 0.16], [0, 0, 0], color="#3b3f46"),
    bx([0.24, 0.20, 0.24], [0, 0.15, 0], color="#59606c"),
    bx([0.24, 0.20, 0.24], [0, 0.85, 0], color="#59606c"),
    bx([0.24, 0.20, 0.24], [0, 1.55, 0], color="#59606c"),
    bx([0.24, 0.20, 0.24], [0, 2.25, 0], color="#59606c"),
]
CHAIN_HANG = [15.8, 3.2, 0.28]
CHAIN_GROUND = [15.8, 0.12, 1.3]
CHAIN_GROUND_ROT = [86, 0, 50]


def chain_static(grounded=False):
    if grounded:
        return bprop(CHAIN_BOXES, [bkey(0, CHAIN_GROUND, rot=CHAIN_GROUND_ROT)], tags=["chain"])
    return bprop(CHAIN_BOXES, [bkey(0, CHAIN_HANG, rot=[0, 0, 0])], tags=["chain"])


LATCH_BOXES = [bx([0.22, 0.14, 0.10], [0, 0, 0], color="#3c4047")]
LATCH_CLOSED = [15.5, 1.5, 0.32]
LATCH_TOP = [15.5, 5.5, 0.32]
LATCH_OPEN_ROT = [0, 0, 55]


def latch_static(open_=False):
    if open_:
        return bprop(LATCH_BOXES, [bkey(0, LATCH_TOP, rot=LATCH_OPEN_ROT)], tags=["latch"])
    return bprop(LATCH_BOXES, [bkey(0, LATCH_CLOSED, rot=[0, 0, 0])], tags=["latch"])


# ---------------------------------------------------------------- board texts + chalk-word props
HEADER_TX = {"at": [10.0, 2.56, 0.05], "face": "+z", "text": "EXPECTED", "height": 0.42, "color": "#efe8d0", "mode": "chalk"}
LIST_TX = {"at": [10.0, 1.94, 0.05], "face": "+z", "text": "BAKER  ELDER\nKIDS  DOG", "height": 0.26, "color": "#e6ddc4", "mode": "chalk"}
FINN_TX = {"at": [10.0, 1.34, 0.05], "face": "+z", "text": "FINN", "height": 0.36, "color": "#fff3c8", "mode": "chalk"}


def tx(header=True, names=False, finn=False, names_appear=None, finn_appear=None):
    out = []
    if header:
        out.append(dict(HEADER_TX))
    if names:
        d = dict(LIST_TX)
        if names_appear is not None:
            d["appear"] = names_appear
        out.append(d)
    if finn:
        d = dict(FINN_TX)
        if finn_appear is not None:
            d["appear"] = finn_appear
        out.append(d)
    return out


CHALK_CREAM = "#f4ecd6"


def finn_word_boxes():
    t, H, W, gap = 0.055, 0.32, 0.16, 0.10
    total = 4 * W + 3 * gap
    x0 = -total / 2.0
    out = []

    def add(w, h, cx, y):
        out.append(bx([round(w, 3), round(h, 3), 0.045], [round(cx, 3), round(y, 3), 0.0], color=CHALK_CREAM))

    def F(xl):
        add(t, H, xl + t / 2, 0)
        add(W, t, xl + W / 2, H - t)
        add(W * 0.72, t, xl + W * 0.36, H * 0.52)

    def I(xl):
        add(t, H, xl + W / 2, 0)

    def N(xl):
        add(t, H, xl + t / 2, 0)
        add(t, H, xl + W - t / 2, 0)
        add(0.085, 0.075, xl + 0.30 * W, H * 0.68)
        add(0.085, 0.075, xl + 0.50 * W, H * 0.44)
        add(0.085, 0.075, xl + 0.70 * W, H * 0.20)

    F(x0)
    I(x0 + W + gap)
    N(x0 + 2 * (W + gap))
    N(x0 + 3 * (W + gap))
    return out


FINN_CHALK_ORIGIN = [10.0, 1.16, 0.08]


def finn_chalk_prop(washed=False):
    boxes = finn_word_boxes()
    path = [bkey(0, FINN_CHALK_ORIGIN, hidden=False), bkey("@washed", FINN_CHALK_ORIGIN, hidden=True)]
    return bprop(boxes, path, tags=["chalk-word", "finn"])


def list_scribble_boxes():
    out = []
    rows = [(0.05, [-0.45, 0.35]), (0.17, [-0.55, 0.05, 0.55]), (0.29, [-0.30, 0.40]), (0.41, [-0.50, 0.10, 0.62])]
    for y, xs in rows:
        for x in xs:
            out.append(bx([0.34, 0.045, 0.04], [x, y, 0.0], color=CHALK_CREAM))
    return out


SCRIBBLE_ORIGIN = [10.0, 1.68, 0.08]


def list_scribbles_prop():
    boxes = list_scribble_boxes()
    path = [bkey(0, SCRIBBLE_ORIGIN, hidden=False), bkey("@wiped", SCRIBBLE_ORIGIN, hidden=True)]
    return bprop(boxes, path, tags=["chalk-word", "list"])


# ---------------------------------------------------------------- note / bread / chalk prop boxes
NOTE_BOXES = [
    bx([0.46, 0.30, 0.02], [0, 0, 0], color="#ece4cf"),
    bx([0.30, 0.025, 0.03], [0, 0.07, 0], color="#5b5346"),
    bx([0.34, 0.025, 0.03], [0, 0.15, 0], color="#5b5346"),
    bx([0.22, 0.025, 0.03], [0, 0.23, 0], color="#5b5346"),
]

BREAD_BOXES = [
    bx([0.42, 0.22, 0.26], [0, 0, 0], color="#c98d45"),
    bx([0.34, 0.07, 0.22], [0, 0.20, 0], color="#e8c184"),
    bx([0.05, 0.03, 0.20], [-0.10, 0.26, 0], color="#f2d9a8"),
    bx([0.05, 0.03, 0.20], [0.0, 0.26, 0], color="#f2d9a8"),
    bx([0.05, 0.03, 0.20], [0.10, 0.26, 0], color="#f2d9a8"),
]

CHALK_STICK_BOXES = [
    bx([0.05, 0.30, 0.05], [0, 0, 0], color="#f3ead2"),
    bx([0.056, 0.05, 0.056], [0, 0.20, 0], color="#e2d2ae"),
]


def board_props(panel="raised", chain_ground=False, latch_open=False):
    return [
        panel_static(panel),
        chain_static(grounded=chain_ground),
        latch_static(open_=latch_open),
    ]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "itt_hero",
        "bren": "villager_librarian",
        "baker": "villager_butcher",
        "elder": "villager_cleric",
        "kid-blue": "kid_blue",
        "kid-friend": "kid_friend",
        "kid-last": "kid_friend",
        "dog": "stray_dog",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)

    # 01 HOOK — the rule, said straight to the lens (gate raised behind)
    sb.add_shot(
        "01", set_name="gate-day", subject="hero", shot="three_quarter", fov=48,
        figs={"hero": {"at": [12.6, 0.0, 4.6], "facing": 6, "look": "cam"}},
        acts={"hero": [
            {"kind": "talk", "f": 0, "len": 9999},
            {"kind": "present", "f": "@expected-12", "len": 24, "target": [12.6, 1.35, 5.9]},
        ]},
        sub_shots=subs("three_quarter", "face_closeup", "hero",
                       a={"size": "full", "sizeTo": "full", "fov": 48, "fovTo": 47},
                       b={"size": "full", "sizeTo": "full", "fov": 47, "fovTo": 46}),
        raw={
            "cam": cam2([13.0, 1.95, 10.2], [12.6, 1.7, 1.0], 48,
                        [12.95, 1.9, 10.4], [12.6, 1.7, 1.05], 46),
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 02 — Old Bren chalks the expected names on the board
    sb.add_shot(
        "02", set_name="gate-day", cut=True, subject="bren", shot="three_quarter", fov=58,
        figs={"bren": {"at": [12.3, 0.0, 0.85], "facing": 112, "look": [10.2, 1.55, 0.05]}},
        acts={"bren": [
            {"kind": "reach", "f": "@chalks-8", "len": 20, "target": [10.3, 1.9, 0.12]},
            {"kind": "wave", "f": "@chalks", "len": 14, "side": "r"},
            {"kind": "present", "f": "@chalks+8", "len": 22, "target": [10.0, 2.0, 0.2]},
            {"kind": "expr", "f": 4, "expr": "happy"},
        ]},
        props=[{"item": "fx:chalk", "heldBy": "bren"}],
        sub_shots=subs("three_quarter", "prop_closeup", "bren"),
        raw={
            "cam": cam2([9.1, 1.88, 6.9], [10.95, 1.5, 0.35], 58,
                        [9.2, 1.88, 7.05], [10.95, 1.5, 0.35], 56),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, names_appear="@chalks"),
            "blockProps": board_props("raised"),
        },
    )

    # 03 — the baker's kids skip through the gateway with lanterns and wave
    sb.add_shot(
        "03", set_name="gate-day", cut=True, subject="two:kid-blue,kid-friend", shot="two_shot", fov=50,
        figs={
            "kid-blue": {"at": [13.85, 0.0, 2.8], "look": "cam",
                         "walk": {"via": [[13.85, 0.0, 2.8], [13.85, 0.0, 0.9], [13.85, 0.0, -0.9]], "speed": 0.05}},
            "kid-friend": {"at": [14.95, 0.0, 2.8], "look": "cam",
                           "walk": {"via": [[14.95, 0.0, 2.8], [14.95, 0.0, 0.9], [14.95, 0.0, -0.9]], "speed": 0.05}},
        },
        acts={
            "kid-blue": [
                {"kind": "wave", "f": "@wave-6", "len": 26, "side": "r"},
                {"kind": "expr", "f": 2, "expr": "happy"},
            ],
            "kid-friend": [
                {"kind": "wave", "f": "@wave-2", "len": 26, "side": "l"},
                {"kind": "expr", "f": 2, "expr": "happy"},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "kid-blue"},
               {"item": "fx:lantern", "heldBy": "kid-friend"}],
        sub_shots=subs("two_shot", "medium", "two:kid-blue,kid-friend", az_a=-8, az_b=10, el_a=6, el_b=4),
        raw={
            "cam": cam2([14.4, 1.75, -4.5], [14.4, 1.2, 1.0], 52,
                        [14.4, 1.7, -4.25], [14.4, 1.2, 0.95], 50),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 04 — I live in the gatehouse with Old Bren, watching every name
    sb.add_shot(
        "04", set_name="gate-day", cut=True, subject="two:hero,bren", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [18.8, 0.0, 3.0], "facing": 60, "look": "cam"},
            "bren": {"at": [20.5, 0.0, 2.8], "facing": 83.3, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "point", "f": "@name", "len": 26, "target": [10.8, 1.9, 0.2]}],
            "bren": [{"kind": "nod", "f": "@name", "n": 2},
                     {"kind": "expr", "f": 4, "expr": "happy"}],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,bren", az_a=-6, az_b=8, el_a=5, el_b=4),
        raw={
            "cam": cam2([19.6, 1.85, 8.4], [19.5, 1.35, 2.7], 48,
                        [19.55, 1.85, 8.55], [19.5, 1.35, 2.65], 46),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 05 — My name was never once written on that board
    sb.add_shot(
        "05", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=56,
        figs={"hero": {"at": [11.9, 0.0, 0.9], "facing": 112, "look": [10.0, 1.6, 0.05]}},
        acts={"hero": [
            {"kind": "point", "f": "@never-6", "len": 22, "target": [10.3, 1.75, 0.05]},
            {"kind": "headShake", "f": "@never", "len": 26},
            {"kind": "headDrop", "f": "@written", "len": 30},
            {"kind": "expr", "f": "@written", "expr": "sad"},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([9.4, 1.82, 5.2], [10.85, 1.38, 0.5], 56,
                        [9.45, 1.82, 5.35], [10.85, 1.38, 0.45], 54),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 06 — I carried warm bread to the gate and held it up
    sb.add_shot(
        "06", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {"at": [14.5, 0.0, 3.0], "facing": -2, "look": "cam"}},
        acts={"hero": [
            {"kind": "present", "f": "@held-4", "len": 26, "target": [14.5, 1.28, 4.6]},
            {"kind": "expr", "f": 2, "expr": "happy"},
        ]},
        props=[{"item": "fx:bread", "heldBy": "hero"}],
        sub_shots=subs("three_quarter", "medium", "hero"),
        raw={
            "cam": cam2([14.6, 1.85, 8.2], [14.5, 1.3, 2.8], 46,
                        [14.55, 1.85, 8.4], [14.5, 1.3, 2.75], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 07 — Bren shook his head and pointed at the board
    sb.add_shot(
        "07", set_name="gate-day", cut=True, subject="bren", shot="three_quarter", fov=56,
        figs={"bren": {"at": [12.2, 0.0, 0.95], "facing": 112, "look": [10.0, 1.6, 0.05]}},
        acts={"bren": [
            {"kind": "headShake", "f": "@shook", "len": 26},
            {"kind": "point", "f": "@pointed", "len": 28, "target": [10.2, 1.7, 0.1]},
        ]},
        props=[{"item": "fx:chalk", "heldBy": "bren"}],
        sub_shots=subs("three_quarter", "reaction_closeup", "bren"),
        raw={
            "cam": cam2([9.4, 1.8, 6.8], [11.1, 1.42, 0.4], 58,
                        [9.5, 1.8, 6.95], [11.1, 1.42, 0.38], 56),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 08 — I chalked my own name under EXPECTED, nice and neat
    sb.add_shot(
        "08", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=54,
        figs={"hero": {"at": [11.9, 0.0, 0.9], "facing": 112, "look": [10.0, 1.6, 0.05]}},
        acts={"hero": [
            {"kind": "reach", "f": "@chalked-10", "len": 24, "target": [10.1, 1.35, 0.08]},
            {"kind": "present", "f": "@chalked+14", "len": 22, "target": [10.4, 1.45, 0.18]},
            {"kind": "expr", "f": "@chalked+6", "expr": "happy"},
        ]},
        props=[{"item": "fx:chalk", "heldBy": "hero"}],
        sub_shots=subs("three_quarter", "prop_closeup", "hero"),
        raw={
            "cam": cam2([9.4, 1.74, 5.6], [11.05, 1.45, 0.45], 56,
                        [9.45, 1.74, 5.75], [11.05, 1.45, 0.42], 54),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True, finn_appear="@chalked"),
            "blockProps": board_props("raised"),
            "bursts": [dust("@chalked+2", [10.2, 1.38, 0.22],
                             colors=("#efe8d0", "#d9cfb4", "#fff3c8"), n=10, speed=1.6)],
        },
    )

    # 09 — The gate still did not open
    sb.add_shot(
        "09", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {"at": [13.8, 0.0, 3.1], "facing": 5, "look": [13.95, 1.35, 4.6]}},
        acts={"hero": [
            {"kind": "shrug", "f": "@open-4", "len": 20},
            {"kind": "armsCrossed", "f": "@open+10", "len": 9999},
            {"kind": "headDrop", "f": "@open+22", "len": 26},
            {"kind": "expr", "f": "@open+18", "expr": "sad"},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([14.0, 1.85, 8.5], [13.8, 1.3, 3.0], 46,
                        [13.95, 1.85, 8.7], [13.8, 1.3, 3.05], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised"),
        },
    )

    # 10 — I rang the bell and shouted my name
    sb.add_shot(
        "10", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=50,
        figs={"hero": {"at": [16.2, 0.0, 5.4], "facing": -50, "look": [17.5, 1.5, 6.5]}},
        acts={"hero": [
            {"kind": "reach", "f": "@rang", "len": 26, "target": [17.0, 1.5, 6.0]},
            {"kind": "point", "f": "@name-4", "len": 24, "target": [16.4, 1.5, 6.25]},
            {"kind": "talk", "f": "@name-4", "len": 24},
        ]},
        sub_shots=subs("three_quarter", "medium", "hero"),
        raw={
            "cam": cam2([20.4, 1.8, 6.0], [16.9, 1.45, 5.5], 50,
                        [20.5, 1.8, 6.1], [16.9, 1.45, 5.45], 48),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised"),
            "bells": [{"at": [17.0, 0.0, 6.0], "rings": [6, 16, 26, 38]}],
        },
    )

    # 11 — The bell went quiet, and the chain did not move
    sb.add_shot(
        "11", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {"at": [16.4, 0.0, 5.4], "facing": -35, "look": "cam"}},
        acts={"hero": [
            {"kind": "lookUp", "f": "@quiet-6", "len": 20},
            {"kind": "shrug", "f": "@move-4", "len": 22},
            {"kind": "headDrop", "f": "@move+10", "len": 26},
            {"kind": "expr", "f": "@move+8", "expr": "sad"},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([17.7, 1.82, 10.2], [16.4, 1.35, 5.4], 46,
                        [17.75, 1.82, 10.4], [16.4, 1.35, 5.35], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised"),
            "bells": [{"at": [17.0, 0.0, 6.0], "rings": []}],
        },
    )

    # 12 — I wrote a note: "Finn is expected today."
    NOTE12 = [13.35, 1.06, 3.2]
    sb.add_shot(
        "12", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=44,
        figs={"hero": {"at": [13.6, 0.0, 3.0], "facing": -4, "look": "cam"}},
        acts={"hero": [
            {"kind": "reach", "f": "@wrote-8", "len": 22, "target": [13.35, 1.06, 3.2]},
            {"kind": "present", "f": "@expected-6", "len": 26, "target": [13.35, 1.12, 3.7]},
            {"kind": "talk", "f": "@wrote-2", "len": 34},
            {"kind": "expr", "f": "@wrote", "expr": "happy"},
        ]},
        props=[{"item": "fx:chalk", "heldBy": "hero"}],
        sub_shots=subs("three_quarter", "medium", "hero"),
        raw={
            "cam": cam2([13.9, 1.7, 7.3], [13.55, 1.35, 3.0], 44,
                        [13.88, 1.7, 7.45], [13.55, 1.35, 2.95], 42),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised") + [
                bprop(NOTE_BOXES, [bkey(0, NOTE12, hidden=True), bkey("@wrote", NOTE12, hidden=False)],
                      tags=["note"]),
            ],
        },
    )

    # 13 — I slid it through the slot. Bren read it and shook his head.
    N13_A = [12.65, 1.1, 1.3]
    N13_IN = [11.05, 1.04, 0.14]
    N13_OUT = [11.75, 1.12, 0.72]
    sb.add_shot(
        "13", set_name="gate-day", cut=True, subject="two:hero,bren", shot="two_shot", fov=52,
        figs={
            "hero": {"at": [13.0, 0.0, 1.3], "facing": 124, "look": [11.6, 1.05, 0.35]},
            "bren": {"at": [12.0, 0.0, 0.55], "facing": 20, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@slid-8", "len": 22, "target": [11.6, 1.05, 0.35]},
                {"kind": "present", "f": "@slid+10", "len": 20, "target": [11.75, 1.1, 0.62]},
                {"kind": "headDrop", "f": "@shook", "len": 24},
                {"kind": "expr", "f": "@shook", "expr": "sad"},
            ],
            "bren": [
                {"kind": "reach", "f": "@read-4", "len": 22, "target": [11.75, 1.12, 0.72]},
                {"kind": "headShake", "f": "@shook", "len": 26},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,bren"),
        raw={
            "cam": cam2([10.8, 1.68, 5.4], [12.4, 1.25, 0.8], 52,
                        [10.85, 1.68, 5.55], [12.4, 1.25, 0.78], 50),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised") + [
                bprop(NOTE_BOXES, [
                    bkey(0, N13_A, hidden=False),
                    bkey("@slid", N13_A, hidden=False),
                    bkey("@slid+10", N13_IN, hidden=True),
                    bkey("@read", N13_IN, hidden=True),
                    bkey("@read+2", N13_OUT, hidden=False),
                    bkey("end", N13_OUT, hidden=False),
                ], tags=["note"]),
            ],
        },
    )

    # 14 — "Not on the list," Bren said, sliding it back
    N14_A = [15.23, 1.1, 1.52]
    N14_B = [14.27, 1.08, 2.28]
    sb.add_shot(
        "14", set_name="gate-day", cut=True, subject="two:bren,hero", shot="two_shot", fov=54,
        figs={
            "bren": {"at": [15.5, 0.0, 1.3], "facing": 51.3, "look": "hero"},
            "hero": {"at": [14.0, 0.0, 2.5], "facing": -128.7, "look": "bren"},
        },
        acts={
            "bren": [
                {"kind": "talk", "f": "@list-4", "len": 24},
                {"kind": "headShake", "f": "@list", "len": 22},
                {"kind": "present", "f": "@back-6", "len": 22, "target": [14.7, 1.15, 2.1]},
            ],
            "hero": [
                {"kind": "reach", "f": "@back", "len": 22, "target": [14.6, 1.1, 2.25]},
                {"kind": "headDrop", "f": "@back+8", "len": 26},
                {"kind": "expr", "f": "@back+4", "expr": "sad"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:bren,hero"),
        raw={
            "cam": cam2([15.4, 1.8, 5.6], [14.66, 1.25, 1.85], 64,
                        [15.3, 1.8, 5.75], [14.66, 1.25, 1.85], 62),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised") + [
                bprop(NOTE_BOXES, [
                    bkey(0, N14_A, hidden=False),
                    bkey("@back", N14_A, hidden=False),
                    bkey("@back+10", N14_B, hidden=False),
                    bkey("end", N14_B, hidden=False),
                ], tags=["note"]),
            ],
        },
    )

    # 15 — I sat on the gatehouse step while the sun went down
    sb.add_shot(
        "15", set_name="gate-day", cut=True, subject="hero", shot="wide", fov=46,
        figs={"hero": {"at": [19.4, 0.0, 2.35], "facing": face([19.4, 0, 2.35], [17.4, 0, 7.2]),
                       "look": [16.5, 1.4, 5.0]}},
        acts={"hero": [
            {"kind": "sit", "f": 0, "len": 9999},
            {"kind": "headDrop", "f": "@step", "len": 34},
            {"kind": "expr", "f": "@step", "expr": "sad"},
            {"kind": "sigh", "f": "@down", "len": 24},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        raw={
            "cam": cam2([17.4, 1.45, 7.2], [19.1, 0.95, 2.6], 46,
                        [17.5, 1.45, 7.4], [19.1, 0.95, 2.65], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised"),
            "cycle": [[0, 0.42], [64, 0.80]],
        },
    )

    # 16 — That night, a storm rolled over the town
    sb.add_shot(
        "16", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=48,
        figs={"hero": {"at": [19.0, 0.0, 2.7], "facing": -2, "look": [19.4, 2.35, 4.6]}},
        acts={"hero": [
            {"kind": "armsCrossed", "f": 0, "len": 9999},
            {"kind": "lookUp", "f": 0, "len": 26},
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "expr", "f": "@storm", "expr": "shock"},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        raw={
            "cam": cam2([19.2, 1.8, 8.0], [19.0, 1.35, 2.7], 48,
                        [19.1, 1.85, 8.2], [19.0, 1.35, 2.72], 46),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
            "storm": {"keys": [[0, 0.35], ["end", 0.9]], "rain": 0.7},
        },
    )

    # 17 — From the gatehouse window, I saw the old chain shaking
    sb.add_shot(
        "17", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=54,
        figs={"hero": {"at": [21.8, 0.0, 0.4], "facing": 91, "look": [15.8, 3.0, 0.3]}},
        acts={"hero": [
            {"kind": "lookUp", "f": "@saw", "len": 24},
            {"kind": "headGrab", "f": "@shaking", "len": 26},
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "expr", "f": "@chain", "expr": "shock"},
        ]},
        sub_shots=subs("wide", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([18.8, 2.0, 15.0], [18.8, 1.65, 0.5], 54,
                        [18.8, 2.03, 15.2], [18.8, 1.65, 0.55], 52),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": [
                panel_static("raised"),
                bprop(CHAIN_BOXES, [
                    bkey(0, CHAIN_HANG, rot=[0, 0, 0]),
                    bkey("@chain", CHAIN_HANG, rot=[0, 0, -5]),
                    bkey("@chain+8", CHAIN_HANG, rot=[0, 0, 5]),
                    bkey("@shaking", CHAIN_HANG, rot=[0, 0, -6]),
                    bkey("end", CHAIN_HANG, rot=[0, 0, 3]),
                ], tags=["chain"]),
                latch_static(open_=False),
            ],
            "storm": {"keys": [[0, 0.9], ["end", 0.95]], "rain": 0.75},
        },
    )

    # 18 — The chain snapped, and the heavy gate lurched
    sb.add_shot(
        "18", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=52,
        figs={"hero": {"at": [13.4, 0.0, 4.3], "facing": -100, "look": [14.8, 3.4, 0.4]}},
        acts={"hero": [
            {"kind": "doubleTake", "f": "@snapped", "len": 18},
            {"kind": "expr", "f": "@snapped", "expr": "shock"},
            {"kind": "armsUp", "f": "@lurched", "len": 26},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        raw={
            "cam": cam2([12.9, 1.8, 10.4], [14.65, 2.55, 0.8], 52,
                        [12.95, 1.85, 10.6], [14.65, 2.55, 0.82], 50),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": [
                panel_path([
                    bkey(0, RAISED, rot=[0, 0, 0]),
                    bkey("@lurched", LURCH, rot=[0, 0, -6]),
                ]),
                bprop(CHAIN_BOXES, [
                    bkey(0, CHAIN_HANG, rot=[0, 0, 0]),
                    bkey("@snapped+10", CHAIN_GROUND, rot=CHAIN_GROUND_ROT),
                ], tags=["chain"]),
                latch_static(open_=False),
            ],
            "bursts": [
                dust("@snapped+2", [15.8, 0.45, 0.8], n=12, speed=2.0),
                dust("@lurched", [14.5, 3.4, 0.45], n=12, speed=1.8),
            ],
            "storm": {"keys": [[0, 0.9], ["end", 1.0]], "rain": 0.8},
        },
    )

    # 19 — The oak panel fell halfway, crooked on one hinge
    sb.add_shot(
        "19", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=60,
        figs={"hero": {"at": [12.2, 0.0, 4.4], "facing": -151.3, "look": [14.5, 2.5, 0.2]}},
        acts={"hero": [
            {"kind": "doubleTake", "f": "@fell", "len": 18},
            {"kind": "expr", "f": "@fell", "expr": "shock"},
            {"kind": "headGrab", "f": "@fell+6", "len": 26},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        raw={
            "cam": cam2([20.7, 1.9, 7.4], [13.4, 2.0, 2.2], 70,
                        [20.6, 1.9, 7.55], [13.4, 2.0, 2.22], 68),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": [
                panel_path([
                    bkey(0, LURCH, rot=[0, 0, -6]),
                    bkey("@fell", CROOKED, rot=[8, 0, 10]),
                ]),
                chain_static(grounded=True),
                latch_static(open_=False),
            ],
            "bursts": [dust("@fell", [14.5, 1.6, 0.5], n=12, speed=1.8)],
            "storm": {"keys": [[0, 0.95], ["end", 1.0]], "rain": 0.85},
        },
    )

    # 20 — The baker's two children were trapped outside in the rain
    sb.add_shot(
        "20", set_name="gate-night", cut=True, subject="two:kid-blue,kid-friend", shot="two_shot", fov=58,
        figs={
            "kid-blue": {"at": [13.65, 0.0, 2.8], "facing": face([13.65, 0, 2.8], [14.5, 0, 7.3]), "look": "cam"},
            "kid-friend": {"at": [15.35, 0.0, 2.8], "facing": face([15.35, 0, 2.8], [14.5, 0, 7.3]), "look": "cam"},
        },
        acts={
            "kid-blue": [
                {"kind": "panicJump", "f": "@trapped", "len": 18},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "armsUp", "f": "@trapped+8", "len": 28},
            ],
            "kid-friend": [
                {"kind": "panicJump", "f": "@trapped+2", "len": 18},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headGrab", "f": "@trapped+10", "len": 24},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "kid-blue"},
               {"item": "fx:lantern", "heldBy": "kid-friend"}],
        sub_shots=subs("two_shot", "medium", "two:kid-blue,kid-friend",
                       a={"shot": "two_shot", "subject": "two:kid-blue,kid-friend"},
                       b={"shot": "medium", "subject": "two:kid-blue,kid-friend"}),
        raw={
            "cam": cam2([14.5, 1.6, 7.3], [14.5, 1.05, 2.8], 58,
                        [14.5, 1.65, 7.45], [14.5, 1.05, 2.85], 56),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("crooked", chain_ground=True),
            "storm": {"keys": [[0, 1.0], ["end", 0.95]], "rain": 0.9},
        },
    )

    # 21 — I ran down and braced my shoulder under the gate
    sb.add_shot(
        "21", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=60,
        figs={"hero": {
            "at": [18.2, 0.0, 2.8],
            "walk": {"via": [[18.2, 0.0, 2.8], [16.2, 0.0, 2.4], [14.5, 0.0, 1.6]], "speed": 0.075},
            "look": [14.5, 2.2, 0.6],
        }},
        acts={"hero": [
            {"kind": "armsUp", "f": "@braced", "len": 9999},
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "expr", "f": "@braced", "expr": "angry"},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        raw={
            "cam": cam2([14.8, 2.05, 12.6], [16.2, 1.35, 2.2], 60,
                        [14.85, 2.05, 12.8], [15.8, 1.35, 2.25], 58),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": [
                panel_path([
                    bkey(0, CROOKED, rot=[8, 0, 10]),
                    bkey("@braced", HELD, rot=[0, 0, 0]),
                ]),
                chain_static(grounded=True),
                latch_static(open_=False),
            ],
            "storm": {"keys": [[0, 1.0], ["end", 0.9]], "rain": 0.85},
        },
    )

    # 22 — "Go! Duck under!" I shouted, holding the panel up
    sb.add_shot(
        "22", set_name="gate-night", cut=True, subject="group:hero,kid-blue,kid-friend", shot="wide", fov=58,
        figs={
            "hero": {"at": [14.5, 0.0, 0.55], "facing": 0, "look": "cam"},
            "kid-blue": {"at": [13.4, 0.0, 1.55], "facing": face([13.4, 0, 1.55], [14.5, 0, 7.2]), "look": "cam"},
            "kid-friend": {"at": [15.6, 0.0, 1.55], "facing": face([15.6, 0, 1.55], [14.5, 0, 7.2]), "look": "cam"},
        },
        acts={
            "hero": [
                {"kind": "armsUp", "f": 0, "len": 9999},
                {"kind": "talk", "f": "@go", "len": 28},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
            "kid-blue": [
                {"kind": "crouch", "f": "@under", "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
            "kid-friend": [
                {"kind": "crouch", "f": "@under", "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "kid-blue"},
               {"item": "fx:lantern", "heldBy": "kid-friend"}],
        sub_shots=subs("wide", "reaction_closeup", "group:hero,kid-blue,kid-friend"),
        raw={
            "cam": cam2([14.5, 1.55, 7.2], [14.5, 1.05, 0.9], 58,
                        [14.5, 1.6, 7.4], [14.5, 1.05, 0.95], 56),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("held", chain_ground=True),
            "storm": {"keys": [[0, 0.85], ["end", 0.85]], "rain": 0.85},
        },
    )

    # 23 — The last kid ducked through, and the gate slammed down
    sb.add_shot(
        "23", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=52,
        figs={
            "hero": {"at": [14.5, 0.0, 0.55], "facing": 0, "look": "cam"},
            "kid-last": {"at": [14.5, 0.0, 1.55],
                         "walk": {"via": [[14.5, 0.0, 1.55], [14.5, 0.0, 0.2], [14.5, 0.0, -1.8]], "speed": 0.09}},
        },
        acts={
            "hero": [
                {"kind": "armsUp", "f": 0, "len": 38},
                {"kind": "scream", "f": "@slammed", "len": 18},
                {"kind": "expr", "f": "@slammed", "expr": "shock"},
                {"kind": "headDrop", "f": "@slammed+8", "len": 26},
            ],
            "kid-last": [
                {"kind": "crouch", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "kid-last"}],
        sub_shots=subs("wide", "medium", "hero"),
        raw={
            "cam": cam2([14.5, 1.7, 8.6], [14.5, 1.25, 0.8], 52,
                        [14.5, 1.72, 8.75], [14.5, 1.25, 0.85], 50),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": [
                panel_path([
                    bkey(0, HELD, rot=[0, 0, 0]),
                    bkey("@slammed+4", CLOSED, rot=[0, 0, 0], ease="expoIn"),
                ]),
                chain_static(grounded=True),
                latch_static(open_=False),
            ],
            "bursts": [dust("@slammed+4", [14.5, 0.3, 0.5], n=14, speed=2.0)],
            "storm": {"keys": [[0, 0.95], ["end", 0.9]], "rain": 0.9},
        },
    )

    # 24 — I stood in the rain, holding up empty air
    sb.add_shot(
        "24", set_name="gate-night", cut=True, subject="hero", shot="medium", fov=44,
        figs={"hero": {"at": [14.5, 0.0, 0.75], "facing": 0, "look": "cam"}},
        acts={"hero": [
            {"kind": "armsUp", "f": 0, "len": 42},
            {"kind": "headDrop", "f": "@empty", "len": 36},
            {"kind": "expr", "f": "@empty", "expr": "sad"},
        ]},
        sub_shots=subs("medium", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([14.5, 1.55, 7.8], [14.5, 1.05, 0.75], 44,
                        [14.5, 1.55, 7.95], [14.5, 1.05, 0.78], 42),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("closed", chain_ground=True),
            "storm": {"keys": [[0, 0.9], ["end", 0.85]], "rain": 0.9},
        },
    )

    # 25 — My chalk name washed off the board in the rain
    sb.add_shot(
        "25", set_name="gate-night", cut=True, subject="hero", shot="three_quarter", fov=54,
        figs={"hero": {"at": [11.9, 0.0, 0.95], "facing": 112, "look": [10.0, 1.6, 0.05]}},
        acts={"hero": [
            {"kind": "reach", "f": "@washed-8", "len": 22, "target": [10.05, 1.34, 0.1]},
            {"kind": "headDrop", "f": "@washed", "len": 28},
            {"kind": "expr", "f": "@washed", "expr": "sad"},
            {"kind": "sigh", "f": "@washed+10", "len": 22},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([9.35, 1.72, 5.6], [11.05, 1.4, 0.5], 56,
                        [9.4, 1.72, 5.75], [11.05, 1.4, 0.45], 54),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("closed", chain_ground=True) + [
                finn_chalk_prop(),
            ],
            "bursts": [dust("@washed", [10.0, 1.3, 0.28],
                             colors=("#dfe8ee", "#f4ecd6", "#b9c9d4"), n=12, speed=1.6)],
            "storm": {"keys": [[0, 0.85], ["end", 0.8]], "rain": 0.85},
        },
    )

    # 26 — Bren watched me from the dark gatehouse window
    sb.add_shot(
        "26", set_name="gate-night", cut=True, subject="bren", shot="medium", fov=50,
        figs={
            "bren": {"at": [21.6, 0.0, 0.4], "facing": 0, "look": "cam"},
            "hero": {"at": [20.9, 0.0, 2.9], "facing": face([20.9, 0, 2.9], [21.6, 0, 0.4]), "look": "bren"},
        },
        acts={
            "bren": [
                {"kind": "headDrop", "f": "@watched", "len": 30},
                {"kind": "lookHands", "f": "@watched+12", "len": 26},
                {"kind": "expr", "f": "@watched", "expr": "sad"},
                {"kind": "sigh", "f": "@watched+4", "len": 22},
            ],
            "hero": [
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headDrop", "f": "@watched", "len": 30},
                {"kind": "expr", "f": 0, "expr": "sad"},
            ],
        },
        sub_shots=subs("medium", "reaction_closeup", "bren"),
        raw={
            "cam": cam2([21.4, 1.95, 6.6], [21.55, 1.42, 0.4], 50,
                        [21.4, 1.95, 6.8], [21.55, 1.42, 0.45], 48),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("closed", chain_ground=True),
            "storm": {"keys": [[0, 0.8], ["end", 0.7]], "rain": 0.7},
        },
    )

    # 27 — I sat on the step until morning, cold and tired
    sb.add_shot(
        "27", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=46,
        figs={"hero": {"at": [19.4, 0.0, 2.35], "facing": face([19.4, 0, 2.35], [17.4, 0, 7.2]),
                       "look": [16.5, 1.4, 5.0]}},
        acts={"hero": [
            {"kind": "sit", "f": 0, "len": 9999},
            {"kind": "wriggle", "f": "@cold", "len": 24, "n": 2},
            {"kind": "headDrop", "f": "@tired", "len": 34},
            {"kind": "expr", "f": "@tired", "expr": "sad"},
            {"kind": "sigh", "f": "@tired+8", "len": 24},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        raw={
            "cam": cam2([17.4, 1.45, 7.2], [19.1, 0.95, 2.6], 46,
                        [17.5, 1.45, 7.4], [19.1, 0.95, 2.65], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("closed", chain_ground=True),
            "storm": {"keys": [[0, 0.45], ["end", 0.25]], "rain": 0.35},
        },
    )

    # 28 — At dawn, Bren wiped the board clean and raised his chalk
    sb.add_shot(
        "28", set_name="gate-sunrise", cut=True, subject="bren", shot="three_quarter", fov=56,
        figs={"bren": {"at": [12.2, 0.0, 0.9], "facing": 112, "look": [10.0, 1.6, 0.05]}},
        acts={"bren": [
            {"kind": "reach", "f": "@wiped-8", "len": 22, "target": [10.1, 1.75, 0.12]},
            {"kind": "present", "f": "@wiped+6", "len": 22, "target": [10.0, 1.9, 0.2]},
            {"kind": "nod", "f": "@raised", "len": 24},
            {"kind": "expr", "f": "@wiped", "expr": "neutral"},
            {"kind": "expr", "f": "@raised", "expr": "happy"},
        ]},
        props=[{"item": "fx:chalk", "heldBy": "bren"}],
        sub_shots=subs("three_quarter", "prop_closeup", "bren"),
        raw={
            "cam": cam2([9.1, 1.82, 6.8], [10.9, 1.46, 0.38], 58,
                        [9.2, 1.82, 6.95], [10.9, 1.46, 0.35], 56),
            "tags": ["_scene"],
            "texts": tx(header=True),
            "blockProps": board_props("closed", chain_ground=True) + [
                list_scribbles_prop(),
            ],
            "bursts": [dust("@wiped", [10.0, 1.72, 0.28],
                             colors=("#efe8d0", "#d9cfb4", "#fff3c8"), n=10, speed=1.5)],
        },
    )

    # 29 — He chalked one name under EXPECTED: Finn
    sb.add_shot(
        "29", set_name="gate-sunrise", cut=True, subject="bren", shot="three_quarter", fov=56,
        figs={"bren": {"at": [12.2, 0.0, 0.9], "facing": 112, "look": [10.0, 1.6, 0.05]}},
        acts={"bren": [
            {"kind": "reach", "f": "@chalked-8", "len": 22, "target": [10.05, 1.35, 0.08]},
            {"kind": "present", "f": "@chalked+10", "len": 24, "target": [10.3, 1.45, 0.18]},
            {"kind": "nod", "f": "@finn", "len": 24},
            {"kind": "expr", "f": "@chalked", "expr": "happy"},
        ]},
        props=[{"item": "fx:chalk", "heldBy": "bren"}],
        sub_shots=subs("three_quarter", "prop_closeup", "bren"),
        raw={
            "cam": cam2([9.0, 1.76, 6.4], [10.9, 1.42, 0.42], 58,
                        [9.1, 1.76, 6.55], [10.9, 1.42, 0.4], 56),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True, finn_appear="@chalked"),
            "blockProps": board_props("closed", chain_ground=True),
            "bursts": [dust("@chalked+2", [10.2, 1.38, 0.22],
                             colors=("#efe8d0", "#d9cfb4", "#fff3c8"), n=10, speed=1.6)],
        },
    )

    # 30 — Then Bren lifted the latch, and the gate swung up
    sb.add_shot(
        "30", set_name="gate-sunrise", cut=True, subject="bren", shot="wide", fov=56,
        figs={"bren": {"at": [16.0, 0.0, 1.4], "facing": 120, "look": [15.5, 1.6, 0.4]}},
        acts={"bren": [
            {"kind": "reach", "f": "@lifted-8", "len": 22, "target": [15.5, 1.55, 0.32]},
            {"kind": "lookUp", "f": "@swung", "len": 28},
            {"kind": "nod", "f": "@swung+14", "len": 24},
            {"kind": "expr", "f": "@lifted", "expr": "happy"},
        ]},
        sub_shots=subs("wide", "medium", "bren"),
        raw={
            "cam": cam2([11.8, 1.9, 9.2], [15.2, 2.6, 0.6], 56,
                        [12.0, 1.95, 9.3], [15.2, 2.7, 0.6], 54),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": [
                panel_path([
                    bkey(0, CLOSED, rot=[0, 0, 0]),
                    bkey("@swung+18", RAISED, rot=[0, 0, 0], ease="inOut"),
                ]),
                chain_static(grounded=True),
                bprop(LATCH_BOXES, [
                    bkey(0, LATCH_CLOSED, rot=[0, 0, 0]),
                    bkey("@lifted", LATCH_CLOSED, rot=LATCH_OPEN_ROT),
                    bkey("@swung+18", LATCH_TOP, rot=LATCH_OPEN_ROT, ease="inOut"),
                ], tags=["latch"]),
            ],
        },
    )

    # 31 — The baker's kids came running with warm lanterns
    sb.add_shot(
        "31", set_name="gate-sunrise", cut=True, subject="two:kid-blue,kid-friend", shot="wide", fov=58,
        figs={
            "kid-blue": {"at": [8.4, 0.0, 5.75], "look": "cam",
                         "walk": {"via": [[8.4, 0.0, 5.75], [10.4, 0.0, 6.0]], "speed": 0.09}},
            "kid-friend": {"at": [9.4, 0.0, 5.85], "look": "cam",
                           "walk": {"via": [[9.4, 0.0, 5.85], [11.4, 0.0, 6.15]], "speed": 0.09}},
        },
        acts={
            "kid-blue": [
                {"kind": "bounce", "f": "@running", "len": 36},
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
            "kid-friend": [
                {"kind": "bounce", "f": "@running+4", "len": 36},
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "kid-blue"},
               {"item": "fx:lantern", "heldBy": "kid-friend"}],
        sub_shots=subs("wide", "medium", "two:kid-blue,kid-friend"),
        raw={
            "cam": cam2([9.6, 1.7, 12.4], [9.8, 1.1, 5.9], 58,
                        [9.6, 1.72, 12.55], [9.9, 1.1, 5.95], 56),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
        },
    )

    # 32 — The baker smiled and handed me a warm loaf of bread
    sb.add_shot(
        "32", set_name="gate-sunrise", cut=True, subject="two:baker,hero", shot="wide", fov=54,
        figs={
            "baker": {"at": [12.4, 0.0, 6.35], "facing": face([12.4, 0, 6.35], [13.7, 0, 6.0]), "look": "hero"},
            "hero": {"at": [13.7, 0.0, 6.0], "facing": face([13.7, 0, 6.0], [12.4, 0, 6.35]), "look": "baker"},
            "kid-blue": {"at": [11.45, 0.0, 6.45], "facing": face([11.45, 0, 6.45], [12.4, 0, 6.35]), "look": "baker"},
            "kid-friend": {"at": [11.7, 0.0, 7.05], "facing": face([11.7, 0, 7.05], [13.7, 0, 6.0]), "look": "hero"},
        },
        acts={
            "baker": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "reach", "f": "@handed-8", "len": 24, "target": [12.8, 1.16, 6.28]},
            ],
            "hero": [
                {"kind": "reach", "f": "@handed", "len": 26, "target": [13.35, 1.12, 6.08]},
                {"kind": "expr", "f": "@handed+10", "expr": "happy_tears"},
                {"kind": "nod", "f": "@handed+8", "len": 24},
            ],
            "kid-blue": [{"kind": "expr", "f": "@smiled", "expr": "happy"}],
            "kid-friend": [{"kind": "expr", "f": "@smiled", "expr": "happy"}],
        },
        sub_shots=subs("wide", "reaction_closeup", "two:baker,hero"),
        raw={
            "cam": cam2([12.6, 1.7, 11.4], [12.6, 1.15, 6.1], 54,
                        [12.6, 1.72, 11.6], [12.6, 1.15, 6.15], 52),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True) + [
                bprop(BREAD_BOXES, [
                    bkey(0, [12.75, 1.15, 6.28], hidden=False),
                    bkey("@handed", [12.75, 1.15, 6.28], hidden=False),
                    bkey("@handed+14", [13.35, 1.12, 6.08], hidden=False),
                    bkey("end", [13.35, 1.12, 6.08], hidden=False),
                ], tags=["bread"]),
            ],
        },
    )

    # 33 — The elder nodded, and the old dog wagged its tail
    sb.add_shot(
        "33", set_name="gate-sunrise", cut=True, subject="group:hero,elder,dog", shot="two_shot", fov=54,
        figs={
            "hero": {"at": [13.6, 0.0, 6.0], "facing": face([13.6, 0, 6.0], [14.8, 0, 6.5]), "look": "elder"},
            "elder": {"at": [14.8, 0.0, 6.5], "facing": face([14.8, 0, 6.5], [13.6, 0, 6.0]), "look": "hero"},
            "dog": {"at": [15.6, 0.0, 6.1], "facing": face([15.6, 0, 6.1], [13.6, 0, 6.0]), "look": "hero"},
        },
        acts={
            "elder": [
                {"kind": "nod", "f": "@nodded", "len": 26, "n": 2},
                {"kind": "expr", "f": "@nodded", "expr": "happy"},
            ],
            "dog": [
                {"kind": "bounce", "f": "@wagged", "len": 9999},
                {"kind": "lookUp", "f": 0, "len": 26},
                {"kind": "wriggle", "f": "@wagged+6", "len": 36, "n": 2},
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
            "hero": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "present", "f": "@nodded+6", "len": 22, "target": [13.5, 1.25, 6.35]},
            ],
        },
        props=[{"item": "fx:bread", "heldBy": "hero"}],
        sub_shots=subs("two_shot", "medium", "group:hero,elder,dog"),
        raw={
            "cam": cam2([14.6, 1.65, 11.5], [14.4, 1.1, 6.2], 54,
                        [14.6, 1.68, 11.7], [14.4, 1.1, 6.25], 52),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
        },
    )

    # 34 — Bren tucked the chalk into my fist and nodded
    sb.add_shot(
        "34", set_name="gate-sunrise", cut=True, subject="two:bren,hero", shot="two_shot", fov=50,
        figs={
            "hero": {"at": [18.8, 0.0, 2.7], "facing": face([18.8, 0, 2.7], [19.9, 0, 2.5]), "look": "cam"},
            "bren": {"at": [19.9, 0.0, 2.5], "facing": face([19.9, 0, 2.5], [18.8, 0, 2.7]), "look": "hero"},
        },
        acts={
            "bren": [
                {"kind": "reach", "f": "@tucked-8", "len": 24, "target": [19.0, 1.1, 2.62]},
                {"kind": "nod", "f": "@nodded", "len": 24},
                {"kind": "expr", "f": "@nodded", "expr": "happy"},
            ],
            "hero": [
                {"kind": "nod", "f": "@tucked+10", "len": 24},
                {"kind": "expr", "f": "@tucked+10", "expr": "happy"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:bren,hero"),
        raw={
            "cam": cam2([19.35, 1.75, 7.8], [19.35, 1.2, 2.6], 50,
                        [19.35, 1.78, 8.0], [19.35, 1.2, 2.65], 48),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True) + [
                bprop(CHALK_STICK_BOXES, [
                    bkey(0, [19.7, 1.15, 2.55], hidden=False),
                    bkey("@tucked", [19.7, 1.15, 2.55], hidden=False),
                    bkey("@tucked+4", [18.95, 1.05, 2.62], hidden=True),
                    bkey("end", [18.95, 1.05, 2.62], hidden=True),
                ], tags=["chalk"]),
            ],
            "held": {
                "hero": [
                    {"f": 0, "item": None},
                    {"f": "@tucked+10", "item": "fx:chalk"},
                ],
            },
        },
    )

    # 35 — That morning, I walked through the gate beside the baker's kids
    sb.add_shot(
        "35", set_name="gate-sunrise", cut=True, subject="group:hero,kid-blue,kid-friend", shot="wide", fov=54,
        figs={
            "hero": {"at": [14.0, 0.0, 2.4], "look": "cam",
                     "walk": {"via": [[14.0, 0.0, 2.4], [14.0, 0.0, 0.2], [14.0, 0.0, -1.8]], "speed": 0.04}},
            "kid-blue": {"at": [13.5, 0.0, 2.4], "look": "cam",
                         "walk": {"via": [[13.5, 0.0, 2.4], [13.5, 0.0, 0.2], [13.5, 0.0, -1.8]], "speed": 0.04}},
            "kid-friend": {"at": [15.4, 0.0, 2.4], "look": "cam",
                           "walk": {"via": [[15.4, 0.0, 2.4], [15.35, 0.0, 0.2], [15.3, 0.0, -1.8]], "speed": 0.04}},
        },
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "happy"}],
            "kid-blue": [{"kind": "expr", "f": 0, "expr": "happy"},
                         {"kind": "bounce", "f": 10, "len": 36}],
            "kid-friend": [{"kind": "expr", "f": 0, "expr": "happy"},
                           {"kind": "bounce", "f": 14, "len": 36}],
        },
        props=[{"item": "fx:lantern", "heldBy": "kid-blue"},
               {"item": "fx:lantern", "heldBy": "kid-friend"}],
        sub_shots=subs("wide", "medium", "group:hero,kid-blue,kid-friend"),
        raw={
            "cam": cam2([14.4, 1.9, -5.4], [14.4, 1.2, 1.0], 54,
                        [14.4, 1.92, -5.6], [14.4, 1.2, 0.95], 52),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
        },
    )

    # 36 — Every kid with a lantern waved me through the lane
    sb.add_shot(
        "36", set_name="lane-day", cut=True, subject="group:hero,kid-blue,kid-friend", shot="wide", fov=52,
        figs={
            "hero": {"at": [6.6, 0.0, 5.6], "facing": face([6.6, 0, 5.6], [7.8, 0, 12.0]), "look": "cam"},
            "kid-blue": {"at": [8.2, 0.0, 5.9], "facing": face([8.2, 0, 5.9], [7.8, 0, 12.0]), "look": "hero"},
            "kid-friend": {"at": [9.2, 0.0, 5.7], "facing": face([9.2, 0, 5.7], [7.8, 0, 12.0]), "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "expr", "f": "@waved", "expr": "happy"},
                {"kind": "wave", "f": "@waved-4", "len": 24, "side": "r"},
            ],
            "kid-blue": [
                {"kind": "wave", "f": "@waved-6", "len": 28, "side": "r"},
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
            "kid-friend": [
                {"kind": "wave", "f": "@waved", "len": 28, "side": "l"},
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "kid-blue"},
               {"item": "fx:lantern", "heldBy": "kid-friend"}],
        sub_shots=subs("wide", "medium", "group:hero,kid-blue,kid-friend"),
        raw={
            "cam": cam2([7.8, 1.7, 12.0], [7.8, 1.1, 5.8], 52,
                        [7.8, 1.72, 12.2], [7.8, 1.1, 5.85], 50),
            "tags": ["_scene"],
        },
    )

    # 37 — Old Bren watched from the gatehouse and nodded once
    sb.add_shot(
        "37", set_name="gate-sunrise", cut=True, subject="bren", shot="medium", fov=48,
        figs={"bren": {"at": [21.6, 0.0, 0.4], "facing": 0, "look": "cam"}},
        acts={"bren": [
            {"kind": "lookUp", "f": "@watched-6", "len": 22},
            {"kind": "nod", "f": "@once", "len": 26, "n": 2},
            {"kind": "expr", "f": "@once", "expr": "happy"},
        ]},
        sub_shots=subs("medium", "reaction_closeup", "bren"),
        raw={
            "cam": cam2([21.4, 1.95, 6.6], [21.6, 1.45, 0.35], 48,
                        [21.4, 1.95, 6.8], [21.6, 1.45, 0.4], 46),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
        },
    )

    # 38 — In this town, the gate only opens for expected names
    sb.add_shot(
        "38", set_name="gate-sunrise", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {"at": [12.6, 0.0, 4.6], "facing": face([12.6, 0, 4.6], [13.5, 0, 9.9]), "look": "cam"}},
        acts={"hero": [
            {"kind": "talk", "f": 0, "len": 9999},
            {"kind": "present", "f": "@expected-8", "len": 24, "target": [12.55, 1.4, 5.8]},
            {"kind": "expr", "f": "@names", "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "medium", "hero"),
        raw={
            "cam": cam2([13.5, 1.95, 9.9], [13.2, 1.75, 1.0], 46,
                        [13.45, 1.95, 10.1], [13.2, 1.75, 1.05], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
            "cycle": [[0, 0.75], [64, 0.62]],
        },
    )

    # 39 — But someone just has to expect you first
    sb.add_shot(
        "39", set_name="gate-sunrise", cut=True, subject="hero", shot="three_quarter", fov=50,
        figs={"hero": {"at": [13.2, 0.0, 5.0], "facing": face([13.2, 0, 5.0], [11.6, 0, 10.4]), "look": "cam"}},
        acts={"hero": [
            {"kind": "talk", "f": 0, "len": 9999},
            {"kind": "expr", "f": 0, "expr": "happy"},
            {"kind": "present", "f": "@expect-4", "len": 24, "target": [12.95, 1.4, 6.2]},
            {"kind": "nod", "f": "@expect+10", "len": 24},
            {"kind": "expr", "f": "@expect+8", "expr": "happy_tears"},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([11.6, 2.0, 10.4], [12.85, 1.5, 1.4], 50,
                        [11.7, 2.0, 10.6], [12.85, 1.5, 1.45], 48),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
            "cycle": [[0, 0.62], [64, 0.50]],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
