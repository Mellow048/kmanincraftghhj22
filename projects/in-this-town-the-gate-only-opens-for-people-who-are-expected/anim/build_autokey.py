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


def run_and_face(via, speed, face_end, turn=4, step=2):
    """Run a polyline, arrive, then pivot to face_end (keys for figs[id]['keys'])."""
    from mcshort.motion import route, route_end
    arr = route_end(via, 0, speed)
    n_end = int(math.ceil(arr)) + int(turn) + 2
    ks = route(via, 0, speed, n_end, step=step)
    h_arr = None
    for k in ks:
        if k["f"] <= arr + 0.01:
            h_arr = k["facing"]
    if h_arr is None:
        h_arr = ks[0]["facing"]
    target = float(face_end)
    while target - h_arr > 180:
        target -= 360
    while target - h_arr < -180:
        target += 360
    for k in ks:
        if k["f"] > arr:
            u = min(1.0, (k["f"] - arr) / max(1, turn))
            k["facing"] = round(h_arr + (target - h_arr) * u, 1)
    return ks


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


# ---------------------------------------------------------------- hand helpers (for held BlockProps)
def _left_vec(facing):
    a = math.radians(facing)
    return math.cos(a), math.sin(a)


def shoulder_at(actor, facing, side="r"):
    lx, lz = _left_vec(facing)
    sg = 1.0 if side == "l" else -1.0
    return [actor[0] + sg * 0.30 * lx, actor[1] + 1.42, actor[2] + sg * 0.30 * lz]


def hand_at(actor, facing, target, side="r", reach_len=0.58):
    sh = shoulder_at(actor, facing, side)
    dx, dy, dz = target[0] - sh[0], target[1] - sh[1], target[2] - sh[2]
    d = math.sqrt(dx * dx + dy * dy + dz * dz) or 1.0
    k = min(1.0, reach_len / d)
    return [round(sh[0] + dx * k, 3), round(sh[1] + dy * k, 3), round(sh[2] + dz * k, 3)]


def rest_hand(actor, facing, side="r"):
    lx, lz = _left_vec(facing)
    sg = 1.0 if side == "l" else -1.0
    return [round(actor[0] + sg * 0.34 * lx, 3), round(actor[1] + 1.02, 3),
            round(actor[2] + sg * 0.34 * lz, 3)]


def chalk_at(actor, facing, target, side="r"):
    p = hand_at(actor, facing, target, side)
    p[1] = round(p[1] - 0.18, 3)
    return p


def chalk_keys(actor, facing, strokes, side="r"):
    out = [bkey(0, rest_hand(actor, facing, side), hidden=False)]
    p = out[0]["at"]
    for tok, tgt in strokes:
        p = chalk_at(actor, facing, tgt, side)
        out.append(bkey(tok, p))
    out.append(bkey("end", p))
    return out


# ---------------------------------------------------------------- the gate panel / chain / latch
RAISED = [14.5, 4.02, 0.14]
CLOSED = [14.5, 0.02, 0.14]
HELD = [14.5, 2.05, 0.14]
LURCH = [14.5, 1.42, 0.22]
PANEL_HINGE = [13.04, 0.95, 0.22]

PANEL_BOXES = [
    bx([3.0, 4.0, 0.18], [0, 0, 0], tex="block/oak_planks", uv=[3, 4]),
    bx([0.22, 4.0, 0.08], [-1.25, 0, 0.12], tex="block/spruce_planks", uv=[1, 4]),
    bx([0.22, 4.0, 0.08], [-0.42, 0, 0.12], tex="block/spruce_planks", uv=[1, 4]),
    bx([0.22, 4.0, 0.08], [0.42, 0, 0.12], tex="block/spruce_planks", uv=[1, 4]),
    bx([0.22, 4.0, 0.08], [1.25, 0, 0.12], tex="block/spruce_planks", uv=[1, 4]),
    bx([3.0, 0.22, 0.08], [0, 0.65, 0.12], color="#4d545e"),
    bx([3.0, 0.22, 0.08], [0, 3.0, 0.12], color="#4d545e"),
]

def crooked_pose(theta, z=0.22):
    """Bottom-centre pivot of PANEL_BOXES so its left-bottom corner sits on PANEL_HINGE at swing `theta`."""
    a = math.radians(theta)
    return [round(PANEL_HINGE[0] + 1.5 * math.cos(a), 4),
            round(PANEL_HINGE[1] + 1.5 * math.sin(a), 4), z]


def panel_static(state):
    if state == "raised":
        return bprop(PANEL_BOXES, [bkey(0, RAISED, rot=[0, 0, 0])], tags=["gate", "panel"])
    if state == "crooked":
        return bprop(PANEL_BOXES, [bkey(0, crooked_pose(14), rot=[0, 0, 14])], tags=["gate", "panel"])
    if state == "held":
        return bprop(PANEL_BOXES, [bkey(0, HELD, rot=[0, 0, 0])], tags=["gate", "panel"])
    if state == "lurched":
        return bprop(PANEL_BOXES, [bkey(0, LURCH, rot=[0, 0, -5])], tags=["gate", "panel"])
    return bprop(PANEL_BOXES, [bkey(0, CLOSED, rot=[0, 0, 0])], tags=["gate", "panel"])


def panel_path(path):
    return bprop(PANEL_BOXES, path, tags=["gate", "panel"])


CHAIN_HANG_BOXES = [
    bx([0.46, 0.32, 0.26], [0, -0.16, 0], color="#5a616c"),
    bx([0.09, 2.04, 0.09], [0, -2.20, 0], color="#5a616c"),
]
for _i in range(6):
    _cy = -0.34 - 0.34 * _i
    CHAIN_HANG_BOXES.append(
        bx([0.24, 0.32, 0.18], [0, round(_cy - 0.16, 3), 0],
           color="#a7b0bd" if _i % 2 == 0 else "#8d96a3"))

CHAIN_GROUND_BOXES = [
    bx([0.08, 2.4, 0.08], [0, 0, 0], color="#5a616c"),
]
for _i in range(6):
    CHAIN_GROUND_BOXES.append(
        bx([0.24, 0.32, 0.14], [0, round(0.15 + 0.38 * _i, 3), 0],
           color="#a7b0bd" if _i % 2 == 0 else "#8d96a3"))

CHAIN_TOP = [15.62, 3.72, 0.36]
CHAIN_GROUND = [16.25, 0.165, 1.1]
CHAIN_GROUND_ROT = [86, 0, -55]


def arbitrary_chain(boxes, keys, tags=None):
    return bprop(boxes, keys, tags=tags or ["chain"])


def chain_static(grounded=False):
    if grounded:
        return bprop(CHAIN_GROUND_BOXES, [bkey(0, CHAIN_GROUND, rot=CHAIN_GROUND_ROT)], tags=["chain"])
    return bprop(CHAIN_HANG_BOXES, [bkey(0, CHAIN_TOP, rot=[0, 0, 0])], tags=["chain"])


LATCH_BOXES = [
    bx([0.36, 0.22, 0.14], [0, 0, 0], color="#6b6f77"),
    bx([0.09, 0.14, 0.06], [0.09, 0.02, 0.11], color="#a7b0bd"),
    bx([0.06, 0.10, 0.06], [-0.08, 0.05, 0.09], color="#101216"),
]
LATCH_CLOSED = [15.5, 1.44, 0.32]
LATCH_TOP = [15.5, 5.44, 0.32]
LATCH_HELD = [15.5, 3.47, 0.32]
LATCH_LURCH = [15.5, 2.84, 0.32]
LATCH_OPEN_ROT = [0, 0, 55]


def latch_static(panel="closed", open_=False):
    pos = {"closed": LATCH_CLOSED, "raised": LATCH_TOP, "held": LATCH_HELD,
           "lurched": LATCH_LURCH}.get(panel, LATCH_CLOSED)
    rot = LATCH_OPEN_ROT if open_ else ([0, 0, -5] if panel == "lurched" else [0, 0, 0])
    return bprop(LATCH_BOXES, [bkey(0, pos, rot=rot)], tags=["latch"])


def board_props(panel="raised", chain_ground=False, latch_open=False, hang_chain=True, latch=True):
    out = []
    if panel == "crooked":
        out.append(panel_static("crooked"))
    else:
        out.append(panel_static(panel))
    if hang_chain:
        out.append(chain_static(grounded=chain_ground))
    if latch and panel != "crooked":
        out.append(latch_static(panel, latch_open))
    return out


SLOT_BOXES = [
    bx([0.62, 0.42, 0.08], [0, 0, 0], color="#3d434c"),
    bx([0.44, 0.055, 0.06], [0, 0.21, 0.045], color="#101216"),
    bx([0.62, 0.045, 0.06], [0, 0.385, 0.045], color="#565c66"),
]
SLOT_POS = [12.5, 1.34, 0.08]


def slot_prop():
    return bprop(SLOT_BOXES, [bkey(0, SLOT_POS)], tags=["slot"])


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
    t, H, W, gap = 0.065, 0.34, 0.20, 0.125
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
        for fx, fy in ((0.30, 0.68), (0.50, 0.44), (0.70, 0.20)):
            add(0.100, 0.085, xl + fx * W, H * fy - 0.0425)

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
    rows = [
        (0.03, [-0.45, 0.35]),
        (0.16, [-0.88, 0.0, 0.65]),
        (0.29, [-0.55, 0.45]),
        (0.42, [-0.88, -0.10, 0.75]),
        (0.55, [-0.35, 0.55]),
    ]
    for y, xs in rows:
        for x in xs:
            out.append(bx([0.52, 0.05, 0.04], [x, y, 0.0], color=CHALK_CREAM))
    return out


SCRIBBLE_ORIGIN = [10.0, 1.60, 0.08]


def list_scribbles_prop():
    boxes = list_scribble_boxes()
    path = [bkey(0, SCRIBBLE_ORIGIN, hidden=False), bkey("@wiped", SCRIBBLE_ORIGIN, hidden=True)]
    return bprop(boxes, path, tags=["chalk-word", "list"])


# ---------------------------------------------------------------- note / bread / chalk prop boxes
NOTE_BOXES = [
    bx([0.56, 0.40, 0.025], [0, 0, 0], color="#f0e8d2"),
    bx([0.40, 0.025, 0.02], [0, 0.08, 0.018], color="#5b5346"),
    bx([0.46, 0.025, 0.02], [0, 0.19, 0.018], color="#5b5346"),
    bx([0.30, 0.025, 0.02], [0, 0.30, 0.018], color="#5b5346"),
]

BREAD_BOXES = [
    bx([0.50, 0.24, 0.32], [0, 0, 0], color="#c98d45"),
    bx([0.46, 0.10, 0.28], [0, 0.22, 0], color="#e8c184"),
    bx([0.05, 0.03, 0.20], [-0.12, 0.305, 0], color="#f2d9a8"),
    bx([0.05, 0.03, 0.20], [0.0, 0.305, 0], color="#f2d9a8"),
    bx([0.05, 0.03, 0.20], [0.12, 0.305, 0], color="#f2d9a8"),
]

CHALK_STICK_BOXES = [
    bx([0.09, 0.46, 0.09], [0, 0, 0], color="#f4ecd6"),
    bx([0.10, 0.08, 0.10], [0, 0.20, 0], color="#e2d2ae"),
]


# ---------------------------------------------------------------- shared cameras
BOARD_CAM_POS = [10.8, 1.9, 8.8]
BOARD_CAM_LOOK = [10.7, 1.15, 0.4]
BOARD_CAM_FOV = 60
HOOK_CAM_POS = [10.5, 1.95, 10.8]
HOOK_CAM_LOOK = [10.85, 1.10, 0.6]
HOOK_CAM_FOV = 52
HOOK_HERO_AT = [11.45, 0.0, 4.3]
HOOK_HERO_LOOK = [10.5, 1.65, 10.8]
HOOK_HERO_FACING = 8.3


def board_cam():
    return cam2(BOARD_CAM_POS, BOARD_CAM_LOOK, BOARD_CAM_FOV,
                [BOARD_CAM_POS[0] - 0.02, BOARD_CAM_POS[1] - 0.01, BOARD_CAM_POS[2] + 0.10],
                [BOARD_CAM_LOOK[0], BOARD_CAM_LOOK[1] - 0.01, BOARD_CAM_LOOK[2]],
                BOARD_CAM_FOV - 1)


def hook_cam():
    return cam2(HOOK_CAM_POS, HOOK_CAM_LOOK, HOOK_CAM_FOV,
                [HOOK_CAM_POS[0] - 0.03, HOOK_CAM_POS[1] - 0.02, HOOK_CAM_POS[2] + 0.12],
                list(HOOK_CAM_LOOK), HOOK_CAM_FOV - 2)


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "itt_hero",
        "bren": {"mob": "player", "skin": "wide/felint", "h": 1.85, "beard": True},
        "baker": "villager_butcher",
        "elder": "villager_cleric",
        "kid-blue": "kid_blue",
        "kid-friend": "kid_friend",
        "kid-last": "kid_friend",
        "dog": "stray_dog",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)

    BREN_BOARD = [12.3, 0.0, 0.85]
    HERO_BOARD = [11.65, 0.0, 0.55]

    # 01 HOOK — the rule, said straight to the lens (gate raised behind)
    sb.add_shot(
        "01", set_name="gate-day", subject="hero", shot="three_quarter", fov=HOOK_CAM_FOV,
        figs={"hero": {"at": HOOK_HERO_AT, "facing": HOOK_HERO_FACING, "look": HOOK_HERO_LOOK}},
        acts={"hero": [
            {"kind": "talk", "f": 0, "len": 9999},
            {"kind": "nod", "f": "@only", "len": 18, "n": 2},
            {"kind": "wave", "f": "@people-4", "len": 24, "side": "r"},
            {"kind": "expr", "f": "@expected", "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "medium", "hero"),
        fit=False,
        raw={
            "cam": hook_cam(),
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 02 — Every morning, Old Bren chalks the expected names on the board
    sb.add_shot(
        "02", set_name="gate-day", cut=True, subject="bren", shot="three_quarter", fov=BOARD_CAM_FOV,
        figs={"bren": {"at": BREN_BOARD, "facing": 68, "look": [10.1, 1.55, 0.1]}},
        acts={"bren": [
            {"kind": "reach", "f": "@morning", "len": 12, "target": [10.0, 2.55, 0.10]},
            {"kind": "reach", "f": "@chalks", "len": 12, "target": [9.85, 1.97, 0.08]},
            {"kind": "reach", "f": "@names", "len": 16, "target": [10.2, 1.93, 0.08]},
            {"kind": "expr", "f": 4, "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "medium", "bren"),
        fit=False,
        raw={
            "cam": board_cam(),
            "tags": ["_scene", "montage"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised") + [
                bprop(CHALK_STICK_BOXES, chalk_keys(
                    BREN_BOARD, 68,
                    [("@morning", [10.0, 2.55, 0.10]),
                     ("@chalks", [9.85, 1.97, 0.08]),
                     ("@names", [10.2, 1.93, 0.08])],
                    "r"), tags=["chalk"]),
            ],
        },
    )

    # 03 — the baker's kids skip through the gateway with lanterns and wave
    sb.add_shot(
        "03", set_name="gate-day", cut=True, subject="two:kid-blue,kid-friend", shot="two_shot", fov=52,
        figs={
            "kid-blue": {"at": [13.85, 0.0, 2.8], "look": [14.4, 1.4, -4.5],
                         "walk": {"via": [[13.85, 0.0, 2.8], [13.85, 0.0, 0.9], [13.85, 0.0, -0.9]], "speed": 0.05}},
            "kid-friend": {"at": [14.95, 0.0, 2.8], "look": [14.4, 1.4, -4.5],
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
        fit=False,
        raw={
            "cam": cam2([14.4, 1.75, -5.2], [14.4, 1.2, 1.0], 52,
                        [14.4, 1.7, -4.95], [14.4, 1.2, 0.95], 51),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 04 — I live in the gatehouse with Old Bren, watching every name
    sb.add_shot(
        "04", set_name="gate-day", cut=True, subject="two:hero,bren", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [18.8, 0.0, 3.0], "facing": 60, "look": [19.6, 1.65, 8.4]},
            "bren": {"at": [20.5, 0.0, 2.8], "facing": 83.3, "look": [18.8, 1.5, 3.0]},
        },
        acts={
            "hero": [{"kind": "point", "f": "@name", "len": 26, "target": [10.8, 1.9, 0.2]}],
            "bren": [{"kind": "nod", "f": "@name", "n": 2, "len": 18},
                     {"kind": "expr", "f": 4, "expr": "happy"}],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,bren", az_a=-6, az_b=8, el_a=5, el_b=4),
        fit=False,
        raw={
            "cam": cam2([19.6, 1.85, 8.8], [19.5, 1.35, 2.7], 48,
                        [19.55, 1.85, 8.95], [19.5, 1.35, 2.65], 47),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 05 — My name was never once written on that board
    sb.add_shot(
        "05", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=BOARD_CAM_FOV,
        figs={"hero": {"at": HERO_BOARD, "facing": 55, "look": [10.1, 1.55, 0.1]}},
        acts={"hero": [
            {"kind": "point", "f": "@never-6", "len": 22, "target": [10.3, 1.75, 0.05]},
            {"kind": "headShake", "f": "@never", "len": 26},
            {"kind": "headDrop", "f": "@written", "len": 30},
            {"kind": "expr", "f": "@written", "expr": "sad"},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        fit=False,
        raw={
            "cam": board_cam(),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("raised"),
        },
    )

    # 06 — I carried warm bread to the gate and held it up
    BREAD6_LOW = [14.22, 1.10, 3.48]
    BREAD6_UP = [14.22, 1.95, 3.48]
    sb.add_shot(
        "06", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={"hero": {"at": [14.5, 0.0, 3.0], "facing": -2, "look": [14.6, 1.65, 8.2]}},
        acts={"hero": [
            {"kind": "reach", "f": "@held-8", "len": 9999, "target": BREAD6_UP},
            {"kind": "nod", "f": "@held+6", "len": 18, "n": 2, "every": 10},
            {"kind": "expr", "f": "@held+2", "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([14.6, 1.85, 8.2], [14.5, 1.3, 2.8], 46,
                        [14.55, 1.85, 8.4], [14.5, 1.3, 2.75], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("closed", hang_chain=False) + [
                bprop(BREAD_BOXES, [
                    bkey(0, BREAD6_LOW, hidden=False),
                    bkey("@held-8", BREAD6_UP, hidden=False),
                ], tags=["bread"]),
            ],
        },
    )

    # 07 — Bren shook his head and pointed at the board
    sb.add_shot(
        "07", set_name="gate-day", cut=True, subject="bren", shot="three_quarter", fov=BOARD_CAM_FOV,
        figs={"bren": {"at": BREN_BOARD, "facing": 68, "look": [10.1, 1.55, 0.1]}},
        acts={"bren": [
            {"kind": "headShake", "f": "@shook", "len": 26},
            {"kind": "point", "f": "@pointed", "len": 28, "target": [10.2, 1.55, 0.1]},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "bren"),
        fit=False,
        raw={
            "cam": board_cam(),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True),
            "blockProps": board_props("closed", hang_chain=False) + [
                bprop(CHALK_STICK_BOXES, [bkey(0, rest_hand(BREN_BOARD, 68, "l"))], tags=["chalk"]),
            ],
        },
    )

    # 08 — I chalked my own name under EXPECTED, nice and neat
    sb.add_shot(
        "08", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=BOARD_CAM_FOV,
        figs={"hero": {"at": HERO_BOARD, "facing": 55, "look": [10.0, 1.55, 0.08]}},
        acts={"hero": [
            {"kind": "reach", "f": "@chalked-8", "len": 12, "target": [9.9, 1.22, 0.10]},
            {"kind": "reach", "f": "@name-8", "len": 18, "target": [10.3, 1.62, 0.10]},
            {"kind": "nod", "f": "@name", "len": 16, "n": 2},
            {"kind": "expr", "f": "@name", "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "prop_closeup", "hero"),
        fit=False,
        raw={
            "cam": board_cam(),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True, finn_appear="@chalked"),
            "blockProps": board_props("closed", hang_chain=False) + [
                bprop(CHALK_STICK_BOXES, chalk_keys(
                    HERO_BOARD, 55,
                    [("@chalked", [9.9, 1.22, 0.10]),
                     ("@name", [10.3, 1.62, 0.10])],
                    "r"), tags=["chalk"]),
            ],
            "bursts": [dust("@chalked+2", [10.45, 1.38, 0.22],
                             colors=("#efe8d0", "#d9cfb4", "#fff3c8"), n=10, speed=1.6)],
        },
    )

    # 09 — The gate still did not open
    sb.add_shot(
        "09", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=48,
        figs={"hero": {"at": [13.8, 0.0, 3.1], "facing": 5, "look": [14.0, 1.65, 8.5]}},
        acts={"hero": [
            {"kind": "shrug", "f": "@open-12", "len": 14},
            {"kind": "armsCrossed", "f": "@open-2", "len": 9999},
            {"kind": "headDrop", "f": "@open", "len": 18},
            {"kind": "expr", "f": "@open", "expr": "sad"},
        ]},
        sub_shots=subs("three_quarter", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([14.0, 1.9, 9.4], [14.2, 1.7, 2.6], 48,
                        [14.05, 1.9, 9.55], [14.2, 1.7, 2.62], 47),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("closed", hang_chain=False),
        },
    )

    # 10 — Then I rang the bell and shouted my name
    sb.add_shot(
        "10", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=52,
        figs={"hero": {"at": [16.25, 0.0, 3.2], "facing": -45, "look": [17.5, 0.95, 3.5]}},
        acts={"hero": [
            {"kind": "reach", "f": "@rang", "len": 24, "target": [17.25, 0.9, 3.45]},
            {"kind": "talk", "f": "@shouted-4", "len": 30},
        ]},
        sub_shots=subs("three_quarter", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([17.4, 1.75, 9.6], [17.05, 1.15, 3.7], 52,
                        [17.38, 1.74, 9.75], [17.05, 1.15, 3.72], 51),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("closed"),
            "bells": [{"at": [17, 0, 3], "rings": [12, 22, 32, 44], "from": "west"}],
        },
    )

    # 11 — The bell went quiet, and the chain did not move
    sb.add_shot(
        "11", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=52,
        figs={"hero": {"at": [16.25, 0.0, 3.2], "facing": -10, "look": [17.0, 1.6, 9.9]}},
        acts={"hero": [
            {"kind": "lookUp", "f": "@quiet-4", "len": 18},
            {"kind": "shrug", "f": "@quiet+6", "len": 18},
            {"kind": "headDrop", "f": "@move-14", "len": 26},
            {"kind": "expr", "f": "@move-12", "expr": "sad"},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        fit=False,
        raw={
            "cam": cam2([17.0, 1.75, 9.9], [16.75, 1.2, 3.6], 52,
                        [17.0, 1.74, 10.05], [16.75, 1.2, 3.62], 51),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("closed"),
            "bells": [{"at": [17, 0, 3], "rings": []}],
        },
    )

    # 12 — I wrote a note: "Finn is expected today."
    NOTE12 = [13.35, 1.28, 3.2]
    sb.add_shot(
        "12", set_name="gate-day", cut=True, subject="hero", shot="three_quarter", fov=44,
        figs={"hero": {"at": [13.6, 0.0, 3.0], "facing": -4, "look": [13.9, 1.7, 7.3]}},
        acts={"hero": [
            {"kind": "reach", "f": "@wrote-6", "len": 16, "target": [13.33, 1.32, 3.24]},
            {"kind": "reach", "f": "@expected-4", "len": 14, "target": [13.37, 1.44, 3.24]},
            {"kind": "talk", "f": "@wrote-2", "len": 40},
            {"kind": "expr", "f": "@wrote+8", "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([13.9, 1.7, 7.3], [13.6, 1.35, 3.0], 44,
                        [13.88, 1.7, 7.45], [13.6, 1.35, 2.98], 43),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("closed", hang_chain=False) + [
                bprop(NOTE_BOXES, [
                    bkey(0, NOTE12, hidden=True),
                    bkey("@wrote", NOTE12, hidden=False),
                ], tags=["note"]),
                bprop(CHALK_STICK_BOXES, chalk_keys(
                    [13.6, 0.0, 3.0], -4, [("@wrote", [13.36, 1.42, 3.2])], "r"), tags=["chalk"]),
            ],
        },
    )

    # 13 — I slid it through the slot. Bren read it and shook his head.
    N13_A = [13.05, 1.30, 1.35]
    N13_SLOT = [12.45, 1.36, 0.14]
    N13_BREN = [11.62, 1.22, 0.96]
    sb.add_shot(
        "13", set_name="gate-day", cut=True, subject="two:hero,bren", shot="two_shot", fov=56,
        figs={
            "hero": {"at": [13.35, 0.0, 1.25], "facing": 75, "look": [12.1, 1.6, 1.0]},
            "bren": {"at": [11.3, 0.0, 1.15], "facing": -50, "look": [13.0, 1.55, 1.2]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@slid-4", "len": 20, "target": [12.52, 1.55, 0.16]},
                {"kind": "headDrop", "f": "@shook", "len": 24},
                {"kind": "expr", "f": "@shook", "expr": "sad"},
            ],
            "bren": [
                {"kind": "reach", "f": "@read-4", "len": 26, "target": [11.62, 1.42, 0.97]},
                {"kind": "headShake", "f": "@shook-2", "len": 30},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,bren"),
        fit=False,
        raw={
            "cam": cam2([12.35, 1.65, 6.5], [12.38, 1.18, 0.9], 56,
                        [12.34, 1.65, 6.65], [12.38, 1.18, 0.92], 55),
            "tags": ["_scene"],
            "blockProps": board_props("closed", hang_chain=False) + [
                slot_prop(),
                bprop(NOTE_BOXES, [
                    bkey(0, N13_A, hidden=False),
                    bkey("@slid", N13_A, hidden=False),
                    bkey("@slid+6", N13_SLOT, hidden=False),
                    bkey("@slid+8", N13_SLOT, hidden=True),
                    bkey("@read+2", N13_BREN, hidden=False),
                ], tags=["note"]),
            ],
        },
    )

    # 14 — "Not on the list," Bren said, sliding it back.
    N14_A = [15.23, 1.12, 1.52]
    N14_B = [14.27, 1.10, 2.28]
    sb.add_shot(
        "14", set_name="gate-day", cut=True, subject="two:bren,hero", shot="two_shot", fov=60,
        figs={
            "bren": {"at": [15.5, 0.0, 1.3], "facing": 51.3, "look": [14.0, 1.5, 2.5]},
            "hero": {"at": [14.0, 0.0, 2.5], "facing": -55, "look": [14.8, 1.45, 2.35]},
        },
        acts={
            "bren": [
                {"kind": "talk", "f": "@list-4", "len": 30},
                {"kind": "headShake", "f": "@list", "len": 24},
                {"kind": "reach", "f": "@sliding-6", "len": 28, "target": [14.8, 1.35, 2.0]},
            ],
            "hero": [
                {"kind": "reach", "f": "@sliding", "len": 22, "target": [14.6, 1.25, 2.25]},
                {"kind": "headDrop", "f": "@sliding+8", "len": 25},
                {"kind": "expr", "f": "@sliding+4", "expr": "sad"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:bren,hero"),
        fit=False,
        raw={
            "cam": cam2([15.45, 1.8, 6.2], [14.66, 1.3, 1.9], 60,
                        [15.4, 1.8, 6.35], [14.66, 1.3, 1.92], 59),
            "tags": ["_scene"],
            "blockProps": board_props("closed", hang_chain=False) + [
                bprop(NOTE_BOXES, [
                    bkey(0, N14_A, hidden=False),
                    bkey("@list", N14_A, hidden=False),
                    bkey("@sliding", N14_B, hidden=False),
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
        fit=False,
        raw={
            "cam": cam2([17.4, 1.45, 7.2], [19.1, 0.95, 2.6], 46,
                        [17.5, 1.45, 7.4], [19.1, 0.95, 2.65], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("closed", hang_chain=False),
            "cycle": [[0, 0.42], [64, 0.80]],
        },
    )

    # 16 — That night, a storm rolled over the town
    sb.add_shot(
        "16", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=48,
        figs={"hero": {"at": [19.0, 0.0, 2.7], "facing": -2, "look": [19.4, 2.35, 4.6]}},
        acts={"hero": [
            {"kind": "lookUp", "f": 0, "len": 26},
            {"kind": "panicJump", "f": "@storm-6", "len": 24},
            {"kind": "headGrab", "f": "@storm+2", "len": 24},
            {"kind": "doubleTake", "f": "@over-4", "len": 18},
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "expr", "f": "@storm+6", "expr": "shock"},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([19.2, 1.8, 8.0], [19.0, 1.35, 2.7], 48,
                        [19.1, 1.85, 8.2], [19.0, 1.35, 2.72], 46),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised"),
            "storm": {"keys": [[0, 0.35], ["end", 0.95]], "rain": 0.75},
        },
    )

    # 17 — From the gatehouse window, I saw the old chain shaking
    CHAIN17_KEYS = [
        bkey(0, CHAIN_TOP, rot=[0, 0, -6]),
        bkey("@window", CHAIN_TOP, rot=[0, 0, 6]),
        bkey("@saw", CHAIN_TOP, rot=[0, 0, -6]),
        bkey("@chain", CHAIN_TOP, rot=[0, 0, 7]),
        bkey("@shaking", CHAIN_TOP, rot=[0, 0, -7]),
        bkey("end", CHAIN_TOP, rot=[0, 0, 4]),
    ]
    sb.add_shot(
        "17", set_name="gate-night", cut=True, subject={"at": [15.62, 2.55, 0.36]},
        shot="closeup", fov=52, figs={}, acts={},
        fit=False,
        raw={
            "cam": cam2([17.9, 2.05, 4.6], [15.62, 2.45, 0.36], 52,
                        [17.88, 2.05, 4.72], [15.62, 2.44, 0.36], 50),
            "tags": ["block_ecu", "_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": [
                panel_static("raised"),
                bprop(CHAIN_HANG_BOXES, CHAIN17_KEYS, tags=["chain"]),
                latch_static("raised"),
            ],
            "storm": {"keys": [[0, 0.9], ["end", 0.95]], "rain": 0.75},
        },
    )

    # 18 — The chain snapped, and the heavy gate lurched
    sb.add_shot(
        "18", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=58,
        figs={"hero": {"at": [13.4, 0.0, 4.3], "facing": -100, "look": [14.8, 3.3, 0.4]}},
        acts={"hero": [
            {"kind": "doubleTake", "f": "@snapped", "len": 18},
            {"kind": "expr", "f": "@snapped+2", "expr": "shock"},
            {"kind": "armsUp", "f": "@lurched", "len": 26},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([14.3, 1.9, 10.4], [14.5, 3.15, 0.8], 58,
                        [14.32, 1.9, 10.55], [14.5, 3.15, 0.82], 56),
            "tags": ["_scene"],
            "blockProps": [
                panel_path([
                    bkey(0, RAISED, rot=[0, 0, 0]),
                    bkey("@lurched", LURCH, rot=[0, 0, -5], ease="cubicOut"),
                ]),
                bprop(CHAIN_HANG_BOXES, [
                    bkey(0, CHAIN_TOP, rot=[0, 0, 0]),
                    bkey("@snapped", CHAIN_TOP, rot=[0, 0, 7]),
                    bkey("@snapped+2", CHAIN_TOP, rot=[0, 0, 7], hidden=True),
                ], tags=["chain"]),
                bprop(CHAIN_GROUND_BOXES, [
                    bkey(0, CHAIN_GROUND, rot=CHAIN_GROUND_ROT, hidden=True),
                    bkey("@snapped+2", CHAIN_GROUND, rot=CHAIN_GROUND_ROT, hidden=False),
                ], tags=["chain"]),
                bprop(LATCH_BOXES, [
                    bkey(0, LATCH_TOP, rot=[0, 0, 0]),
                    bkey("@lurched", LATCH_LURCH, rot=[0, 0, -5], ease="cubicOut"),
                ], tags=["latch"]),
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
        "19", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=66,
        figs={"hero": {"at": [12.6, 0.0, 2.8], "facing": -105, "look": [14.6, 2.2, 0.4]}},
        acts={"hero": [
            {"kind": "doubleTake", "f": "@fell", "len": 18},
            {"kind": "expr", "f": "@fell", "expr": "shock"},
            {"kind": "headGrab", "f": "@fell+6", "len": 26},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([14.2, 2.1, 7.8], [13.65, 1.8, 1.4], 66,
                        [14.22, 2.1, 7.95], [13.65, 1.8, 1.42], 65),
            "tags": ["_scene"],
            "blockProps": [
                panel_path([
                    bkey(0, crooked_pose(26), rot=[0, 0, 26]),
                    bkey("@fell", crooked_pose(14), rot=[0, 0, 14], ease="cubicOut"),
                    bkey("@fell+8", crooked_pose(15), rot=[0, 0, 15]),
                    bkey("end", crooked_pose(14), rot=[0, 0, 14]),
                ]),
                chain_static(grounded=True),
            ],
            "bursts": [dust("@fell", [14.5, 1.6, 0.5], n=12, speed=1.8)],
            "storm": {"keys": [[0, 0.95], ["end", 1.0]], "rain": 0.85},
        },
    )

    # 20 — The baker's two children were trapped outside in the rain
    sb.add_shot(
        "20", set_name="gate-night", cut=True, subject="two:kid-blue,kid-friend", shot="two_shot", fov=58,
        figs={
            "kid-blue": {"at": [13.65, 0.0, 2.8], "facing": -10.7, "look": [14.5, 1.65, 7.3]},
            "kid-friend": {"at": [15.35, 0.0, 2.8], "facing": 10.7, "look": [14.5, 1.65, 7.3]},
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
        sub_shots=subs("two_shot", "medium", "two:kid-blue,kid-friend"),
        fit=False,
        raw={
            "cam": cam2([14.5, 1.6, 7.3], [14.5, 1.05, 2.8], 58,
                        [14.5, 1.65, 7.45], [14.5, 1.05, 2.85], 56),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("crooked", chain_ground=True),
            "storm": {"keys": [[0, 1.0], ["end", 0.95]], "rain": 0.9},
        },
    )

    # 21 — I ran down and braced my shoulder under the gate
    HERO21 = [[16.05, 0.0, 3.0], [14.95, 0.0, 1.75], [14.8, 0.0, 0.85]]
    sb.add_shot(
        "21", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=64,
        figs={"hero": {
            "keys": run_and_face(HERO21, 0.10, 90, turn=4),
            "look": [12.6, 1.7, 2.6],
        }},
        acts={"hero": [
            {"kind": "armsUp", "f": "@braced-6", "len": 9999},
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "expr", "f": "@braced+4", "expr": "angry"},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([14.6, 2.2, 7.4], [14.85, 2.1, 1.8], 72,
                        [14.6, 2.2, 7.0], [14.6, 2.15, 1.02], 64),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": [
                panel_path([
                    bkey(0, crooked_pose(14), rot=[0, 0, 14]),
                    bkey("@braced+14", HELD, rot=[0, 0, 0], ease="inOut"),
                    bkey("end", HELD, rot=[0, 0, 0]),
                ]),
                chain_static(grounded=True),
            ],
            "bursts": [dust("@braced+14", [14.5, 2.1, 0.45], n=10, speed=1.6)],
            "storm": {"keys": [[0, 1.0], ["end", 0.9]], "rain": 0.85},
        },
    )

    # 22 — "Go! Duck under!" I shouted, holding the panel up
    sb.add_shot(
        "22", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=56,
        figs={
            "hero": {"at": [14.15, 0.0, 0.5], "facing": 0, "look": [14.55, 1.6, 7.8]},
            "kid-blue": {"at": [13.45, 0.0, 1.9], "facing": 180, "look": [13.45, 1.0, -0.5],
                         "walk": {"via": [[13.45, 0.0, 1.9], [13.45, 0.0, 0.35], [13.45, 0.0, -1.9]],
                                  "speed": 0.082, "start": "@go+2"}},
            "kid-friend": {"at": [15.5, 0.0, 2.0], "facing": 9.3, "look": [14.55, 1.6, 7.8]},
        },
        acts={
            "hero": [
                {"kind": "armsUp", "f": 0, "len": 9999},
                {"kind": "talk", "f": "@go-2", "len": 28},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
            "kid-blue": [
                {"kind": "crouch", "f": "@go-4", "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
            "kid-friend": [
                {"kind": "crouch", "f": "@go-2", "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
        },
        sub_shots=subs("wide", "reaction_closeup", "hero"),
        fit=False,
        raw={
            "cam": cam2([14.55, 1.7, 7.8], [14.55, 1.35, 1.2], 56,
                        [14.55, 1.7, 7.95], [14.55, 1.35, 1.22], 55),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("held", chain_ground=True),
            "storm": {"keys": [[0, 0.85], ["end", 0.85]], "rain": 0.85},
        },
    )

    # 23 — The last kid ducked through, and the gate slammed down
    sb.add_shot(
        "23", set_name="gate-night", cut=True, subject="hero", shot="wide", fov=52,
        figs={
            "hero": {"at": [14.1, 0.0, 0.5], "facing": 0, "look": [14.5, 1.6, 8.7]},
            "kid-last": {"at": [15.55, 0.0, 2.1], "facing": 180, "look": [15.55, 1.0, 0.0],
                         "walk": {"via": [[15.55, 0.0, 2.1], [15.55, 0.0, 0.45], [15.55, 0.0, -2.1]],
                                  "speed": 0.11}},
        },
        acts={
            "hero": [
                {"kind": "armsUp", "f": 0, "len": "@slammed-2"},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@slammed+4", "expr": "shock"},
                {"kind": "headDrop", "f": "@slammed+12", "len": 26},
            ],
            "kid-last": [
                {"kind": "crouch", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
        },
        sub_shots=subs("wide", "medium", "hero"),
        fit=False,
        raw={
            "cam": cam2([14.5, 1.72, 8.7], [14.5, 1.35, 1.2], 52,
                        [14.5, 1.72, 8.85], [14.5, 1.35, 1.22], 51),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": [
                panel_path([
                    bkey(0, HELD, rot=[0, 0, 0]),
                    bkey("@slammed+4", CLOSED, rot=[0, 0, 0], ease="expoIn"),
                ]),
                chain_static(grounded=True),
                bprop(LATCH_BOXES, [
                    bkey(0, LATCH_HELD, rot=[0, 0, 0]),
                    bkey("@slammed+4", LATCH_CLOSED, rot=[0, 0, 0], ease="expoIn"),
                ], tags=["latch"]),
            ],
            "bursts": [dust("@slammed+4", [14.5, 0.3, 0.5], n=14, speed=2.0)],
            "storm": {"keys": [[0, 0.95], ["end", 0.9]], "rain": 0.9},
        },
    )

    # 24 — I stood in the rain, holding up empty air
    sb.add_shot(
        "24", set_name="gate-night", cut=True, subject="hero", shot="medium", fov=44,
        figs={"hero": {"at": [14.55, 0.0, 0.9], "facing": 0, "look": [14.55, 1.6, 6.4]}},
        acts={"hero": [
            {"kind": "armsUp", "f": 0, "len": "@empty"},
            {"kind": "lookUp", "f": "@rain", "len": 24},
            {"kind": "lookHands", "f": "@empty", "len": 30},
            {"kind": "headDrop", "f": "@empty+6", "len": 26},
            {"kind": "sigh", "f": "@empty+2", "len": 22},
            {"kind": "expr", "f": "@empty+4", "expr": "sad"},
        ]},
        sub_shots=subs("medium", "reaction_closeup", "hero"),
        fit=False,
        raw={
            "cam": cam2([14.55, 1.55, 6.4], [14.55, 1.25, 0.9], 44,
                        [14.55, 1.55, 6.55], [14.55, 1.25, 0.92], 43),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("closed", chain_ground=True),
            "storm": {"keys": [[0, 0.9], ["end", 0.85]], "rain": 0.9},
        },
    )

    # 25 — My chalk name washed off the board in the rain
    sb.add_shot(
        "25", set_name="gate-night", cut=True, subject="hero", shot="three_quarter", fov=BOARD_CAM_FOV,
        figs={"hero": {"at": HERO_BOARD, "facing": 55, "look": [10.1, 1.5, 0.1]}},
        acts={"hero": [
            {"kind": "reach", "f": "@washed-8", "len": 22, "target": [10.15, 1.38, 0.1]},
            {"kind": "headDrop", "f": "@washed", "len": 28},
            {"kind": "expr", "f": "@washed", "expr": "sad"},
            {"kind": "sigh", "f": "@rain-2", "len": 22},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        fit=False,
        raw={
            "cam": board_cam(),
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
        "26", set_name="gate-night", cut=True, subject="bren", shot="medium", fov=48,
        figs={
            "bren": {"at": [21.6, 0.0, 0.55], "facing": 22, "look": [21.3, 1.5, 6.4]},
            "hero": {"at": [20.8, 0.0, 3.0], "facing": -15, "look": [21.2, 1.55, 6.4]},
        },
        acts={
            "bren": [
                {"kind": "headDrop", "f": "@watched", "len": 30},
                {"kind": "lookHands", "f": "@gatehouse", "len": 26},
                {"kind": "sigh", "f": "@window-4", "len": 22},
                {"kind": "expr", "f": 0, "expr": "sad"},
            ],
            "hero": [
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headDrop", "f": "@watched", "len": 30},
                {"kind": "expr", "f": 0, "expr": "sad"},
            ],
        },
        sub_shots=subs("medium", "reaction_closeup", "bren"),
        fit=False,
        raw={
            "cam": cam2([21.1, 1.65, 6.6], [21.4, 1.15, 1.2], 50,
                        [21.1, 1.65, 6.75], [21.4, 1.15, 1.22], 49),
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
            {"kind": "headDrop", "f": "@tired", "len": 34},
            {"kind": "expr", "f": "@tired", "expr": "sad"},
            {"kind": "sigh", "f": "@tired+8", "len": 24},
        ]},
        sub_shots=subs("wide", "medium", "hero"),
        fit=False,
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
        "28", set_name="gate-sunrise", cut=True, subject="bren", shot="three_quarter", fov=BOARD_CAM_FOV,
        figs={"bren": {"at": BREN_BOARD, "facing": 68, "look": [10.0, 1.6, 0.05]}},
        acts={"bren": [
            {"kind": "reach", "f": "@wiped-6", "len": 12, "target": [10.0, 1.85, 0.12]},
            {"kind": "reach", "f": "@clean", "len": 12, "target": [10.85, 1.75, 0.12]},
            {"kind": "wave", "f": "@raised", "len": 24, "side": "r"},
            {"kind": "nod", "f": "@raised+4", "len": 18, "n": 2},
            {"kind": "expr", "f": 0, "expr": "neutral"},
            {"kind": "expr", "f": "@raised+8", "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "prop_closeup", "bren"),
        fit=False,
        raw={
            "cam": board_cam(),
            "tags": ["_scene"],
            "texts": tx(header=True),
            "blockProps": board_props("closed", chain_ground=True) + [
                list_scribbles_prop(),
                bprop(CHALK_STICK_BOXES, chalk_keys(
                    BREN_BOARD, 68,
                    [("@wiped", [10.0, 1.85, 0.12]),
                     ("@clean", [10.85, 1.75, 0.12]),
                     ("@raised", [11.85, 2.25, 0.5])],
                    "r"), tags=["chalk"]),
            ],
            "bursts": [dust("@wiped", [10.1, 1.72, 0.28],
                             colors=("#efe8d0", "#d9cfb4", "#fff3c8"), n=10, speed=1.5)],
        },
    )

    # 29 — He chalked one name under EXPECTED: Finn
    sb.add_shot(
        "29", set_name="gate-sunrise", cut=True, subject="bren", shot="three_quarter", fov=BOARD_CAM_FOV,
        figs={"bren": {"at": BREN_BOARD, "facing": 68, "look": [10.0, 1.6, 0.05]}},
        acts={"bren": [
            {"kind": "reach", "f": "@chalked-8", "len": 24, "target": [10.05, 1.35, 0.08]},
            {"kind": "nod", "f": "@finn", "len": 18, "n": 2},
            {"kind": "expr", "f": "@finn", "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "prop_closeup", "bren"),
        fit=False,
        raw={
            "cam": board_cam(),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True, finn_appear="@chalked"),
            "blockProps": board_props("closed", chain_ground=True) + [
                bprop(CHALK_STICK_BOXES, chalk_keys(
                    BREN_BOARD, 68, [("@chalked", [10.05, 1.35, 0.08])], "r"), tags=["chalk"]),
            ],
            "bursts": [dust("@chalked+2", [10.2, 1.38, 0.22],
                             colors=("#efe8d0", "#d9cfb4", "#fff3c8"), n=10, speed=1.6)],
        },
    )

    # 30 — Then Bren lifted the latch, and the gate swung up
    sb.add_shot(
        "30", set_name="gate-sunrise", cut=True, subject="bren", shot="wide", fov=60,
        figs={"bren": {"at": [15.95, 0.0, 1.25], "facing": 130, "look": [15.5, 1.6, 0.4]}},
        acts={"bren": [
            {"kind": "reach", "f": "@lifted", "len": 24, "target": [15.5, 1.55, 0.32]},
            {"kind": "lookUp", "f": "@swung", "len": 26},
            {"kind": "nod", "f": "@swung+4", "len": 16, "n": 2},
            {"kind": "expr", "f": "@lifted", "expr": "happy"},
        ]},
        sub_shots=subs("wide", "medium", "bren"),
        fit=False,
        raw={
            "cam": cam2([11.5, 2.3, 10.8], [15.0, 4.1, 0.6], 60,
                        [11.55, 2.32, 10.95], [15.0, 4.1, 0.62], 59),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": [
                panel_path([
                    bkey(0, CLOSED, rot=[0, 0, 0]),
                    bkey("@swung+2", CLOSED, rot=[0, 0, 0]),
                    bkey("end", RAISED, rot=[0, 0, 0], ease="inOut"),
                ]),
                chain_static(grounded=True),
                bprop(LATCH_BOXES, [
                    bkey(0, LATCH_CLOSED, rot=[0, 0, 0]),
                    bkey("@lifted", LATCH_CLOSED, rot=LATCH_OPEN_ROT),
                    bkey("@swung+2", LATCH_CLOSED, rot=LATCH_OPEN_ROT),
                    bkey("end", LATCH_TOP, rot=LATCH_OPEN_ROT, ease="inOut"),
                ], tags=["latch"]),
            ],
        },
    )

    # 31 — The baker's kids came running with warm lanterns
    sb.add_shot(
        "31", set_name="gate-sunrise", cut=True, subject="two:kid-blue,kid-friend", shot="two_shot", fov=58,
        figs={
            "kid-blue": {"at": [8.4, 0.0, 5.75], "look": [9.6, 1.35, 12.4],
                         "walk": {"via": [[8.4, 0.0, 5.75], [10.4, 0.0, 6.0]], "speed": 0.09}},
            "kid-friend": {"at": [9.4, 0.0, 5.85], "look": [9.6, 1.35, 12.4],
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
        sub_shots=subs("two_shot", "medium", "two:kid-blue,kid-friend"),
        fit=False,
        raw={
            "cam": cam2([9.75, 1.7, 13.0], [9.95, 1.1, 5.9], 58,
                        [9.75, 1.72, 13.15], [10.0, 1.1, 5.95], 57),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
        },
    )

    # 32 — The baker smiled and handed me a warm loaf of bread
    BREAD32_A = [12.75, 1.15, 6.28]
    BREAD32_B = [13.35, 1.12, 6.08]
    sb.add_shot(
        "32", set_name="gate-sunrise", cut=True, subject="two:baker,hero", shot="wide", fov=54,
        figs={
            "baker": {"at": [12.4, 0.0, 6.35], "facing": -105.1, "look": [13.7, 1.4, 6.0]},
            "hero": {"at": [13.7, 0.0, 6.0], "facing": 74.9, "look": [12.4, 1.4, 6.35]},
            "kid-blue": {"at": [11.45, 0.0, 6.45], "facing": face([11.45, 0, 6.45], [12.4, 0, 6.35]),
                         "look": [12.4, 1.45, 6.35]},
            "kid-friend": {"at": [11.7, 0.0, 7.05], "facing": face([11.7, 0, 7.05], [13.7, 0, 6.0]),
                           "look": [13.7, 1.45, 6.0]},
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
        fit=False,
        raw={
            "cam": cam2([12.5, 1.7, 12.2], [12.55, 1.15, 6.1], 56,
                        [12.5, 1.72, 12.35], [12.55, 1.15, 6.15], 54),
            "tags": ["_scene"],
            "blockProps": board_props("raised", chain_ground=True, latch_open=True) + [
                bprop(BREAD_BOXES, [
                    bkey(0, BREAD32_A, hidden=False),
                    bkey("@handed", BREAD32_A, hidden=False),
                    bkey("@handed+14", BREAD32_B, hidden=False),
                ], tags=["bread"]),
            ],
        },
    )

    # 33 — The elder nodded, and the old dog wagged its tail
    sb.add_shot(
        "33", set_name="gate-sunrise", cut=True, subject="group:hero,elder,dog", shot="two_shot", fov=54,
        figs={
            "hero": {"at": [13.5, 0.0, 6.0], "facing": -83, "look": [14.0, 1.2, 6.15]},
            "elder": {"at": [14.75, 0.0, 6.15], "facing": 35, "look": [14.65, 1.5, 11.4]},
            "dog": {"at": [15.45, 0.0, 6.45], "facing": 9.2, "look": [14.65, 1.5, 11.4]},
        },
        acts={
            "elder": [
                {"kind": "nod", "f": "@nodded", "len": 18, "n": 3, "every": 10},
                {"kind": "expr", "f": "@nodded", "expr": "happy"},
            ],
            "dog": [
                {"kind": "bounce", "f": "@wagged", "len": 9999},
                {"kind": "lookUp", "f": 0, "len": 26},
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
            "hero": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "reach", "f": 0, "len": 9999, "target": [13.85, 1.15, 6.2]},
            ],
        },
        sub_shots=subs("two_shot", "medium", "group:hero,elder,dog"),
        fit=False,
        raw={
            "cam": cam2([14.4, 1.7, 12.8], [14.3, 1.12, 6.1], 52,
                        [14.4, 1.72, 12.92], [14.3, 1.12, 6.12], 51),
            "tags": ["_scene"],
            "blockProps": board_props("raised", chain_ground=True, latch_open=True) + [
                bprop(BREAD_BOXES, [bkey(0, [13.85, 1.15, 6.2], hidden=False)], tags=["bread"]),
            ],
        },
    )

    # 34 — Bren tucked the chalk into my fist and nodded
    CHALK34_BREN = [19.4, 1.22, 2.55]
    CHALK34_HERO = [19.0, 1.22, 2.6]
    sb.add_shot(
        "34", set_name="gate-sunrise", cut=True, subject="two:bren,hero", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [18.75, 0.0, 2.62], "facing": -64, "look": [19.35, 1.4, 2.55]},
            "bren": {"at": [19.65, 0.0, 2.48], "facing": 64, "look": [19.05, 1.4, 2.6]},
        },
        acts={
            "bren": [
                {"kind": "reach", "f": "@tucked-8", "len": 26, "target": [19.35, 1.22, 2.55]},
                {"kind": "nod", "f": "@nodded", "len": 20},
                {"kind": "expr", "f": "@nodded", "expr": "happy"},
            ],
            "hero": [
                {"kind": "reach", "f": 0, "len": 28, "target": [19.05, 1.22, 2.6]},
                {"kind": "nod", "f": "@tucked+8", "len": 20},
                {"kind": "expr", "f": "@tucked+6", "expr": "happy"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:bren,hero"),
        fit=False,
        raw={
            "cam": cam2([19.2, 1.62, 6.3], [19.2, 1.2, 2.55], 48,
                        [19.2, 1.62, 6.45], [19.2, 1.2, 2.57], 47),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True) + [
                bprop(CHALK_STICK_BOXES, [
                    bkey(0, CHALK34_BREN, hidden=False),
                    bkey("@tucked", CHALK34_HERO, hidden=False),
                    bkey("end", CHALK34_HERO, hidden=False),
                ], tags=["chalk"]),
            ],
        },
    )

    # 35 — That morning, I walked through the gate beside the baker's kids
    sb.add_shot(
        "35", set_name="gate-sunrise", cut=True, subject="group:hero,kid-blue,kid-friend", shot="wide", fov=54,
        figs={
            "hero": {"at": [14.0, 0.0, 2.4], "look": [14.4, 1.5, -5.4],
                     "walk": {"via": [[14.0, 0.0, 2.4], [14.0, 0.0, 0.2], [14.0, 0.0, -1.8]], "speed": 0.04}},
            "kid-blue": {"at": [13.5, 0.0, 2.4], "look": [14.4, 1.5, -5.4],
                         "walk": {"via": [[13.5, 0.0, 2.4], [13.5, 0.0, 0.2], [13.5, 0.0, -1.8]], "speed": 0.04}},
            "kid-friend": {"at": [15.4, 0.0, 2.4], "look": [14.4, 1.5, -5.4],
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
        fit=False,
        raw={
            "cam": cam2([14.4, 1.9, -6.1], [14.4, 1.2, 1.0], 54,
                        [14.4, 1.92, -6.3], [14.4, 1.2, 0.95], 53),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
        },
    )

    # 36 — Every kid with a lantern waved me through the lane
    sb.add_shot(
        "36", set_name="lane-day", cut=True, subject="group:hero,kid-blue,kid-friend", shot="wide", fov=52,
        figs={
            "hero": {"at": [6.6, 0.0, 5.6], "facing": face([6.6, 0, 5.6], [7.8, 0, 12.0]),
                     "look": [7.8, 1.7, 12.0]},
            "kid-blue": {"at": [8.2, 0.0, 5.9], "facing": face([8.2, 0, 5.9], [7.8, 0, 12.0]),
                         "look": [7.8, 1.7, 12.0]},
            "kid-friend": {"at": [9.2, 0.0, 5.7], "facing": face([9.2, 0, 5.7], [7.8, 0, 12.0]),
                           "look": [7.8, 1.7, 12.0]},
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
        fit=False,
        raw={
            "cam": cam2([7.8, 1.7, 12.8], [7.8, 1.1, 5.8], 52,
                        [7.8, 1.72, 12.95], [7.8, 1.1, 5.85], 51),
            "tags": ["_scene"],
        },
    )

    # 37 — Old Bren watched from the gatehouse and nodded once
    sb.add_shot(
        "37", set_name="gate-sunrise", cut=True, subject="bren", shot="medium", fov=45,
        figs={"bren": {"at": [21.6, 0.0, 0.55], "facing": 0, "look": [21.55, 1.55, 5.2]}},
        acts={"bren": [
            {"kind": "lookUp", "f": "@watched", "len": 34},
            {"kind": "nod", "f": "@watched", "len": 18, "n": 3, "every": 12},
            {"kind": "expr", "f": "@once", "expr": "happy"},
        ]},
        sub_shots=subs("medium", "reaction_closeup", "bren"),
        fit=False,
        raw={
            "cam": cam2([21.55, 1.55, 5.2], [21.55, 1.3, 1.3], 45,
                        [21.55, 1.55, 5.3], [21.55, 1.3, 1.3], 44),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
        },
    )

    # 38 — In this town, the gate only opens for expected names
    sb.add_shot(
        "38", set_name="gate-sunrise", cut=True, subject="hero", shot="three_quarter", fov=HOOK_CAM_FOV,
        figs={"hero": {"at": HOOK_HERO_AT, "facing": HOOK_HERO_FACING, "look": HOOK_HERO_LOOK}},
        acts={"hero": [
            {"kind": "talk", "f": 0, "len": 9999},
            {"kind": "nod", "f": "@opens", "len": 18, "n": 2},
            {"kind": "expr", "f": "@expected", "expr": "happy"},
        ]},
        sub_shots=subs("three_quarter", "medium", "hero"),
        fit=False,
        raw={
            "cam": hook_cam(),
            "tags": ["_scene"],
            "texts": tx(header=True, names=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
            "cycle": [[0, 0.75], [64, 0.62]],
        },
    )

    # 39 — But someone just has to expect you first
    sb.add_shot(
        "39", set_name="gate-sunrise", cut=True, subject="hero", shot="three_quarter", fov=HOOK_CAM_FOV,
        figs={"hero": {"at": HOOK_HERO_AT, "facing": HOOK_HERO_FACING, "look": HOOK_HERO_LOOK}},
        acts={"hero": [
            {"kind": "talk", "f": 0, "len": 9999},
            {"kind": "nod", "f": "@expect", "len": 18, "n": 2},
            {"kind": "expr", "f": "@expect+6", "expr": "happy_tears"},
        ]},
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        fit=False,
        raw={
            "cam": hook_cam(),
            "tags": ["_scene"],
            "texts": tx(header=True, finn=True),
            "blockProps": board_props("raised", chain_ground=True, latch_open=True),
            "cycle": [[0, 0.62], [64, 0.50]],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
