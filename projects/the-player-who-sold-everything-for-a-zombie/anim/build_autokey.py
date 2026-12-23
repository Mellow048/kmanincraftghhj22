#!/usr/bin/env python3
"""Shot choreography builder for `the-player-who-sold-everything-for-a-zombie` (26 shots, 6 clips)."""
from __future__ import annotations

import copy
import json
import math
import re
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import *  # noqa: F403,F401
from mcshort.motion import route, route_end  # noqa: E402

CAST = {
    "sam": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "kai": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
    "nora": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "zombie": {"mob": "zombie_villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "librarian": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "golem": {"mob": "iron_golem", "h": 2.7},
    "golem2": {"mob": "iron_golem", "h": 2.7},
    "king": {"mob": "villager", "overlays": ["type/plains", "profession/cartographer"], "h": 1.95},
    "witch": {"mob": "witch", "h": 1.95},
}

CLOSED_SIGN = {
    "at": [-8.5, 2.65, 1.05],
    "facing": 0,
    "text": "CLOSED",
    "w": 3.0,
    "h": 0.95,
    "post": 0,
    "planks": "block/oak_planks",
}
OPEN_SIGN = {
    "at": [-8.5, 2.65, 1.12],
    "facing": 0,
    "text": "OPEN",
    "w": 3.4,
    "h": 1.12,
    "post": 0,
    "planks": "block/oak_planks",
    "glow": "#ffd84d",
    "lit": [[0, 1.0]],
    "appear": "@changed",
}

ARM_REACH_Z = {"r_arm": [-1.45, 0.0, 0.2], "r_elbow": -0.25, "l_arm": [-1.45, 0.0, -0.2], "l_elbow": -0.25}
ARM_UP_Z = {"r_arm": [-2.2, 0.0, 0.3], "r_elbow": -0.2, "l_arm": [-2.2, 0.0, -0.3], "l_elbow": -0.2}
ARM_WIDE = {"r_arm": [-0.3, 0.0, 1.45], "r_elbow": 0.0, "l_arm": [-0.3, 0.0, -1.45], "l_elbow": 0.0}
DROOP = {"head": [0.0, 0.45], "r_arm": [-0.2, 0.0, 0.1], "l_arm": [-0.2, 0.0, -0.1]}


def FACE(a, b):
    return round(math.degrees(math.atan2(-(b[0] - a[0]), b[2] - a[2])), 1)


def actor(at, facing=0.0, tag=None, look=None, **kw):
    d = {"at": list(at), "facing": float(facing)}
    if tag:
        d["tag"] = tag
    if look is not None:
        d["look"] = list(look) if isinstance(look, (list, tuple)) else look
    d.update(kw)
    return d


def cam_key(f, pos, look, fov, ease="inOut", cut=False):
    k = {"f": f, "pos": [round(float(x), 3) for x in pos], "look": [round(float(x), 3) for x in look], "fov": float(fov), "ease": ease}
    if cut:
        k["cut"] = True
    return k


def sub(shot, subject, start, end, az, el, fov, cut=False):
    d = {"shot": shot, "subject": subject, "start": start, "end": end,
         "azimuth": az, "elevation": el, "fov": fov}
    if cut:
        d["move"] = "cut"
    else:
        d["blend"] = 0
    return d


def see_fig(fid, a=0, b="end", **kw):
    d = {"id": fid, "f": [a, b]}
    d.update(kw)
    return d


def see_point(name, at, a=0, b="end"):
    return {"name": name, "at": list(at), "f": [a, b]}


def sign(spec, appear=None):
    d = copy.deepcopy(spec)
    if appear is not None:
        d["appear"] = appear
    return d


def burst(f, at, colors, n=16, speed=1.0, size=0.12):
    return {"f": f, "at": list(at), "colors": list(colors), "n": n, "speed": speed, "size": size}


def hud_line(f, text, sender=None, sender_color=None, color=None, type_len=None):
    d = {"f": f, "text": text}
    if sender is not None:
        d["sender"] = sender
    if sender_color is not None:
        d["senderColor"] = sender_color
    if color is not None:
        d["color"] = color
    if type_len is not None:
        d["typeLen"] = type_len
    return d


def held_prop(pid, item, who):
    return {"id": pid, "item": item, "heldBy": who}


CROWN_BOXES = [
    {"size": [0.54, 0.10, 0.54], "off": [0.0, 0.02, 0.0], "color": "#ffd84d"},
    {"size": [0.10, 0.20, 0.10], "off": [-0.22, 0.12, -0.22], "color": "#ffcf3d"},
    {"size": [0.10, 0.20, 0.10], "off": [0.22, 0.12, -0.22], "color": "#ffcf3d"},
    {"size": [0.10, 0.20, 0.10], "off": [-0.22, 0.12, 0.22], "color": "#ffcf3d"},
    {"size": [0.10, 0.20, 0.10], "off": [0.22, 0.12, 0.22], "color": "#ffcf3d"},
    {"size": [0.09, 0.09, 0.05], "off": [0.0, 0.07, 0.29], "color": "#e84b4b"},
]


def crown_bp(head_at, keys=None):
    """A little gold crown that follows a King Villager's head."""
    path = []
    for i, k in enumerate(keys or [(0, head_at)]):
        f, at = k
        d = {"f": f, "at": [float(at[0]), float(at[1]) + 2.02, float(at[2])], "facing": 0.0, "rot": [0, 0, 0]}
        if i:
            d["ease"] = "inOut"
        path.append(d)
    return {"path": path, "boxes": CROWN_BOXES, "shadow": False, "tags": ["crown"]}


GOLDS = ["#ffd84d", "#ffffff", "#fef3c7"]
WHITES = ["#ffffff", "#fef3c7", "#e0f2fe"]
GREYS = ["#94a3b8", "#cbd5e1", "#64748b", "#5b6470"]
DUST = ["#cbd5e1", "#e2e8f0", "#94a3b8"]
TEALS = ["#7dd3fc", "#a7f3d0", "#ffffff", "#ffd84d"]
MULTI = ["#ffd84d", "#7dd3fc", "#fca5a5", "#a7f3d0", "#ffffff"]




POTION_BOXES = [
    {"size": [0.22, 0.30, 0.22], "off": [0.0, 0.0, 0.0], "color": "#9aa4b2"},
    {"size": [0.24, 0.10, 0.24], "off": [0.0, 0.16, 0.0], "color": "#d7dee9"},
    {"size": [0.08, 0.12, 0.08], "off": [0.0, 0.28, 0.0], "color": "#8a6a45"},
]


def potion_bp(keys):
    path = []
    for i, (f, at) in enumerate(keys):
        d = {"f": f, "at": [float(at[0]), float(at[1]), float(at[2])], "facing": 0.0, "rot": [0, 0, 0]}
        if i:
            d["ease"] = "inOut"
        path.append(d)
    return {"path": path, "boxes": POTION_BOXES, "shadow": False, "tags": ["potion"]}


def with_holds(sid, keys):
    """Resolve every camera key to a numeric frame, sort, and add a hold key one frame before
    each cut so the camera doesn't blend into the next setup."""
    from mcshort import core
    try:
        cut = core.F(sid, "end") + 1
    except Exception:
        cut = 10 ** 6
    resolved = []
    for k in keys:
        kk = dict(k)
        kk["f"] = int(core.F(sid, k.get("f", 0)))
        if kk["f"] > cut:
            kk["f"] = cut
        resolved.append(kk)
    resolved.sort(key=lambda k: k["f"])
    out = []
    for k in resolved:
        if k.get("cut") and out:
            prev = out[-1]
            f = k["f"]
            if prev["f"] < f - 1:
                h = {kk: vv for kk, vv in prev.items() if kk != "cut"}
                h["f"] = f - 1
                h["ease"] = prev.get("ease", "inOut")
                out.append(h)
        out.append(k)
    return out


def build_autokey(proj_dir: Path) -> None:
    from mcshort import core
    core.init(proj_dir.name)
    sb = ShotBuilder("server-lore", cast=CAST, default_set="market-day", slug=proj_dir.name)
    _orig_add_shot = sb.add_shot

    def _add_shot(*args, **kwargs):
        # Idle by default: a tiny facing/root nudge must not spin up a walk cycle
        # (gaitSync would otherwise pump the legs while the actor stands still).
        for fspec in (kwargs.get("figs") or {}).values():
            for k in fspec.get("keys") or []:
                if isinstance(k, dict):
                    k.setdefault("gait", "idle")
        raw = kwargs.get("raw")
        if isinstance(raw, dict) and isinstance(raw.get("cam"), list):
            sid = args[0] if args else kwargs.get("sid")
            raw["cam"] = with_holds(sid, raw["cam"])
        return _orig_add_shot(*args, **kwargs)

    sb.add_shot = _add_shot

    # ================================================================ 01 HOOK: Sam sells the last of it, then the cage
    sb.add_shot(
        "01",
        set_name="market-day",
        subject="sam",
        shot="three_quarter",
        card="Diamond stall: Sam pushes his last diamonds across the counter; hard cut to Mr. Wren behind the cage glass.",
        figs={
            "sam": actor([7.5, 0.0, -2.4], -14.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -37.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": 0, "len": 14},
                {"kind": "reach", "f": "@sold", "len": 20, "target": [7.2, 1.15, -0.7]},
                {"kind": "nod", "f": "@sold", "n": 2},
                {"kind": "headDrop", "f": "@everything", "len": 16},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
            ],
        },
        props=[held_prop("diamond", "diamond", "sam")],
        raw={
            "tags": ["_scene", "allow_overlap"],
            "held": {"sam": [{"f": 0, "item": "diamond"}, {"f": "@sold + 4", "item": None}]},
            "items": [
                {"item": "diamond", "f": 0, "from": [x, 1.0, -1.0], "land": [x, 1.0, -1.0], "toss": 1, "spin": 0}
                for x in (6.5, 6.9, 7.3, 7.7, 8.1, 8.5)
            ] + [
                {"item": "diamond_block", "f": 0, "from": [6.7, 1.0, -1.0], "land": [6.7, 1.0, -1.0], "toss": 1, "spin": 0},
                {"item": "diamond_block", "f": 0, "from": [8.3, 1.0, -1.0], "land": [8.3, 1.0, -1.0], "toss": 1, "spin": 0},
                {"item": "diamond", "f": "@sold", "from": [7.6, 1.22, -2.1], "land": [7.45, 1.0, -1.0], "toss": 12, "arc": 0.5, "spin": 3},
            ],
            "bursts": [
                burst("@sold + 2", [7.4, 1.05, -1.0], GOLDS, n=14, speed=0.8),
                burst("@zombie", [1.2, 1.15, 1.5], GREYS, n=10, speed=0.6),
            ],
            "cam": [
                cam_key(0, [-0.79, 1.25, 3.02], [4.35, 0.96, -0.45], 40),
                cam_key(10, [-0.99, 1.33, 3.15], [4.35, 0.96, -0.45], 40),
                cam_key(16, [-1.11, 1.37, 3.24], [4.35, 0.96, -0.45], 40),
                cam_key(30, [-1.4, 1.48, 3.43], [4.35, 0.96, -0.45], 40),
                cam_key(45, [-1.7, 1.59, 3.63], [4.35, 0.96, -0.45], 40),
                cam_key(49, [-1.78, 1.62, 3.69], [4.35, 0.96, -0.45], 40),
                cam_key(50, [-0.79, 1.25, 3.02], [4.35, 0.96, -0.45], 40, cut=True),
                cam_key(56, [-1.78, 1.62, 3.69], [4.35, 0.96, -0.45], 40),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, 49),
            see_fig("zombie", 50, "end"),
        ]},
    )

    # ================================================================ 02 The golden apple goes in, then the cage shuts
    sb.add_shot(
        "02",
        set_name="market-day",
        cut=True,
        subject="two:sam,zombie",
        shot="three_quarter",
        card="Sam sets the golden apple on the pen wall and tips it through; Mr. Wren shuffles to it and the glass door settles shut.",
        figs={
            "sam": actor([3.35, 0.0, 2.05], 100.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -83.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@golden", "len": 20, "target": [2.25, 1.12, 2.0]},
                {"kind": "place", "f": "@apple", "len": 16, "target": [2.25, 1.06, 2.0]},
                {"kind": "expr", "f": "@strong", "expr": "sad"},
                {"kind": "nod", "f": "@cage", "n": 2},
                {"kind": "headDrop", "f": "end", "len": 18},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "reach", "f": "@apple", "len": 18, "target": [1.6, 0.3, 1.5]},
                {"kind": "headDrop", "f": "@cage", "len": 20},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "tags": ["allow_overlap"],
            "held": {"sam": [{"f": 0, "item": "golden-apple"}, {"f": "@apple + 4", "item": None}]},
            "items": [{"item": "golden_apple", "f": "@apple + 2", "from": [2.25, 1.06, 2.0], "land": [1.5, 0.06, 1.9], "toss": 14, "arc": 0.35, "spin": 2}],
            "bursts": [
                burst("@apple + 10", [1.5, 0.18, 1.5], GOLDS, n=8, speed=0.5),
                burst("@cage", [1.0, 1.05, 3.0], DUST, n=10, speed=0.6),
            ],
            "cam": [
                cam_key(0, [4.05, 1.42, -3.11], [2.27, 0.96, 1.77], 46),
                cam_key(26, [3.82, 1.51, -3.67], [2.27, 0.96, 1.77], 46),
                cam_key(42, [3.68, 1.57, -4.01], [2.27, 0.96, 1.77], 46),
                cam_key(47, [3.64, 1.59, -4.12], [2.27, 0.96, 1.77], 46),
                cam_key(55, [3.56, 1.62, -4.29], [2.27, 0.96, 1.77], 46),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 03 Mr. Wren close: the old librarian
    sb.add_shot(
        "03",
        set_name="market-day",
        cut=True,
        subject="zombie",
        shot="closeup",
        card="Through the glass: Mr. Wren lifts his head; his librarian book lies on the pen floor beside him.",
        figs={
            "zombie": actor([1.2, 0.0, 1.5], -48.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -48.0, "gait": "idle"},
                {"f": "@Wren", "at": [1.05, 0.0, 1.62], "facing": -54.0, "gait": "shuffle"},
                {"f": "@librarian", "at": [0.86, 0.0, 1.74], "facing": -60.0, "gait": "shuffle"},
                {"f": "end", "at": [0.86, 0.0, 1.74], "facing": -60.0, "gait": "idle"},
            ]),
        },
        acts={
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": "@Wren", "ein": 10, "joints": DROOP},
                {"kind": "lookUp", "f": "@Wren", "len": 22},
                {"kind": "point", "f": "@librarian", "len": 20, "target": [1.55, 0.12, 1.95]},
            ],
        },
        raw={
            "tags": ["allow_overlap"],
            "items": [{"item": "book", "f": 0, "from": [1.55, 0.06, 1.95], "land": [1.55, 0.06, 1.95], "toss": 1, "spin": 0}],
            "worldMarks": [],
            "bursts": [burst("@librarian", [1.3, 1.25, 1.55], TEALS, n=10, speed=0.5)],
            "cam": [
                cam_key(0, [4.05, 1.4, 3.62], [1.2, 1.05, 1.5], 40),
                cam_key(7, [3.95, 1.38, 3.5], [1.2, 1.06, 1.5], 39),
                cam_key(21, [3.8, 1.36, 3.35], [1.2, 1.08, 1.5], 38),
                cam_key(32, [3.7, 1.34, 3.22], [1.2, 1.1, 1.5], 37),
                cam_key(50, [3.55, 1.32, 3.05], [1.2, 1.12, 1.5], 36),
                cam_key(62, [3.5, 1.31, 3.0], [1.2, 1.13, 1.5], 35),
            ],
        },
        compose={"open": False, "see": [see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 04 Sam keeps him safe
    sb.add_shot(
        "04",
        set_name="market-day",
        cut=True,
        subject="two:sam,zombie",
        shot="low_angle",
        card="Low on Sam: he plants himself in front of the pen, arms crossed, staring us down — while Mr. Wren presses a hand to the glass behind him.",
        figs={
            "sam": actor([0.9, 0.0, 4.35], 4.0, tag="Sam", keys=[
                {"f": 0, "at": [1.15, 0.0, 5.55], "facing": 6.0, "gait": "walk"},
                {"f": "@safe", "at": [0.92, 0.0, 4.45], "facing": 3.0, "gait": "walk"},
                {"f": "end", "at": [0.89, 0.0, 4.25], "facing": 2.0, "gait": "idle"},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -78.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "determined"},
                {"kind": "armsCrossed", "f": 0, "len": "@cage"},
                {"kind": "nod", "f": "@safe", "n": 1},
                {"kind": "expr", "f": "@cage", "expr": "worried"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 10, "joints": DROOP},
                {"kind": "reach", "f": "@safe", "len": 18, "target": [1.55, 1.2, 2.6]},
                {"kind": "headDrop", "f": "@cage", "len": 20},
            ],
        },
        raw={
            "tags": ["allow_overlap"],
            "bursts": [
                burst("@safe", [1.3, 1.1, 2.8], GREYS, n=8, speed=0.35),
                burst("@cage", [1.0, 0.1, 3.5], DUST, n=8, speed=0.4),
            ],
            "cam": [
                cam_key(0, [1.15, 1.02, 8.15], [0.95, 1.2, 4.35], 48),
                cam_key("@safe", [1.12, 1.0, 7.95], [0.94, 1.19, 4.38], 47),
                cam_key("@cage", [1.1, 0.99, 7.75], [0.93, 1.18, 4.4], 46),
                cam_key("end", [1.09, 0.98, 7.7], [0.93, 1.17, 4.4], 45),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 05 The King points at the cage
    sb.add_shot(
        "05",
        set_name="market-day",
        cut=True,
        subject="king",
        shot="three_quarter",
        card="The King Villager strides up and stabs a finger at the cage; two iron golems loom behind him.",
        figs={
            "king": actor([4.4, 0.0, 5.4], 126.0, tag="King Villager"),
            "golem": actor([5.3, 0.0, 7.0], 132.0, tag="Iron Golem"),
            "golem2": actor([3.9, 0.0, 7.6], 140.0, tag="Iron Golem"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "talk", "f": 0, "len": 24},
                {"kind": "point", "f": "@pointed", "len": 26, "target": [2.0, 1.35, 1.9]},
            ],
            "golem": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "nod", "f": "@pointed", "n": 1}],
            "golem2": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "nod", "f": "@pointed + 6", "n": 1}],
        },
        raw={
            "tags": ["_scene"],
            "blockProps": [crown_bp([4.4, 0.0, 5.4])],
            "cam": [
                cam_key(0, [2.6, 1.5, 3.6], [4.4, 1.35, 5.4], 46),
                cam_key(12, [2.62, 1.49, 3.62], [4.4, 1.34, 5.38], 45),
                cam_key(25, [2.55, 1.42, 3.5], [4.4, 1.3, 5.3], 42),
                cam_key(36, [2.5, 1.4, 3.42], [4.4, 1.28, 5.25], 41),
                cam_key(49, [2.45, 1.38, 3.35], [4.4, 1.26, 5.2], 40),
            ],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, "end"),
            see_fig("golem", 0, "end"),
            see_fig("golem2", 0, "end"),
        ]},
    )

    # ================================================================ 06 "Cure him in three days"
    sb.add_shot(
        "06",
        set_name="market-day",
        cut=True,
        subject="king",
        shot="medium",
        card="The King's decree: three fingers up, then a stab at the cage.",
        figs={
            "king": actor([4.6, 0.0, 5.5], 126.0, tag="King Villager"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "talk", "f": 0, "len": "@days + 6"},
                {"kind": "point", "f": "@Cure", "len": 18, "target": [2.0, 1.35, 1.95]},
                {"kind": "nod", "f": "@days", "n": 2},
                {"kind": "point", "f": "@days + 8", "len": 22, "target": [1.9, 1.3, 1.9]},
            ],
        },
        raw={
            "blockProps": [crown_bp([4.6, 0.0, 5.5])],
            "cam": [
                cam_key(0, [3.2, 1.48, 4.5], [4.6, 1.4, 5.5], 38),
                cam_key("@Cure", [3.15, 1.47, 4.45], [4.6, 1.39, 5.5], 37),
                cam_key(22, [3.05, 1.44, 4.32], [4.6, 1.37, 5.45], 35),
                cam_key(36, [3.0, 1.43, 4.26], [4.6, 1.36, 5.42], 34),
                cam_key(48, [2.96, 1.42, 4.2], [4.6, 1.35, 5.4], 33),
            ],
        },
        compose={"open": False, "see": [see_fig("king", 0, "end")]},
    )

    # ================================================================ 07 The golem threat
    sb.add_shot(
        "07",
        set_name="market-day",
        cut=True,
        subject="golem",
        shot="low_angle",
        card="The iron golem fills the frame, arms up, and slams its fists down at the end of the line.",
        figs={
            "golem": actor([3.25, 0.0, 5.0], -33.0, tag="Iron Golem"),
        },
        acts={
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "armsUp", "f": 0, "len": "@smash"},
                {"kind": "golemSmash", "f": "@smash", "n": 2, "every": 22},
            ],
        },
        raw={
            "bursts": [
                burst("@smash", [3.25, 0.12, 5.6], DUST, n=14, speed=0.8),
                burst("@smash + 22", [3.25, 0.12, 5.6], DUST, n=12, speed=0.7),
            ],
            "shake": [{"f": "@smash", "len": 10, "amp": 0.09}],
            "cam": [
                cam_key(0, [4.95, 1.18, 7.7], [3.25, 1.78, 5.0], 54),
                cam_key(20, [4.85, 1.16, 7.55], [3.25, 1.76, 5.0], 52),
                cam_key(36, [4.72, 1.12, 7.35], [3.25, 1.72, 5.0], 50),
                cam_key(48, [4.62, 1.1, 7.2], [3.25, 1.7, 5.0], 48),
                cam_key("end", [4.58, 1.09, 7.15], [3.25, 1.69, 5.0], 47),
            ],
        },
        compose={"open": False, "see": [see_fig("golem", 0, "end")]},
    )

    # ================================================================ 08 Sam promises
    sb.add_shot(
        "08",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="closeup",
        card="Sam says he can do it. His face says he has no idea how.",
        figs={"sam": actor([3.62, 0.0, 3.0], -23.0, tag="Sam")},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "determined"},
            {"kind": "talk", "f": 0, "len": "@promised + 10"},
            {"kind": "nod", "f": "@promised", "n": 2},
            {"kind": "expr", "f": "@know", "expr": "worried"},
            {"kind": "headShake", "f": "@how", "len": 16, "n": 2},
            {"kind": "sigh", "f": "@how + 2", "len": 18},
        ]},
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple"}]},
            "cam": [
                cam_key(0, [4.78, 1.56, 5.6], [3.62, 1.32, 3.0], 40),
                cam_key("@promised", [4.6, 1.52, 5.4], [3.62, 1.3, 3.0], 38),
                cam_key(26, [4.45, 1.48, 5.2], [3.62, 1.28, 3.0], 36),
                cam_key("@how - 6", [4.3, 1.36, 4.95], [3.62, 1.22, 3.0], 34),
                cam_key("@how", [4.22, 1.3, 4.85], [3.62, 1.2, 3.0], 33),
                cam_key("end", [4.2, 1.29, 4.82], [3.62, 1.19, 3.0], 33),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 09 Sam runs to the library and pulls every book
    sb.add_shot(
        "09",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="three_quarter",
        card="Sam sprints up the plaza and into the library, then hauls armfuls of books off the shelves.",
        figs={"sam": actor([-1.6, 0.0, 5.6], keys=route([[-1.6, 0.0, 5.6], [-5.2, 0.0, 3.4], [-7.8, 0.0, 1.6], [-9.0, 0.0, 0.3]], 0, 0.26, 44), tag="Sam")},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "lookUp", "f": "@library", "len": 16},
            {"kind": "hold", "f": "@opened", "side": "l", "item": "book", "len": 9999},
            {"kind": "lookHands", "f": "@every", "len": 20},
            {"kind": "expr", "f": "@book", "expr": "sad"},
            {"kind": "headShake", "f": "@book", "len": 18, "n": 2},
        ]},
        raw={
            "tags": ["_scene"],
            "held": {"sam": [{"f": "@opened", "item": "book"}]},
            "bursts": [
                burst("@ran", [0.4, 0.08, 5.4], DUST, n=6, speed=0.5),
                burst("@opened", [-7.6, 0.1, 1.4], DUST, n=8, speed=0.6),
                burst("@every", [-8.2, 1.5, -4.0], GREYS, n=10, speed=0.5),
            ],
            "cam": [
                cam_key(0, [-5.95, 1.25, -0.39], [-1.6, 0.96, 5.6], 52),
                cam_key(7, [-5.88, 1.34, -0.68], [-3.15, 0.96, 4.65], 52),
                cam_key(22, [-5.74, 1.53, -1.31], [-6.43, 0.96, 2.55], 52),
                cam_key(29, [-5.67, 1.62, -1.6], [-7.9, 0.96, 1.48], 52),
                cam_key(30, [-15.44, 1.25, 0.52], [-8.08, 0.96, 1.29], 52, cut=True),
                cam_key(35, [-15.29, 1.3, 0.51], [-8.89, 0.96, 0.41], 52),
                cam_key(40, [-15.13, 1.34, 0.51], [-9, 0.96, 0.3], 52),
                cam_key(70, [-14.2, 1.62, 0.48], [-9, 0.96, 0.3], 52),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 10 He reads them all; not one says how
    sb.add_shot(
        "10",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="medium",
        card="At the pedestal Sam flips book after book; every page is the wrong page. He drops the last one.",
        figs={
            "sam": actor([-8.4, 0.0, -1.75], -14.0, tag="Sam", keys=[
                {"f": 0, "at": [-8.3, 0.0, -1.35], "facing": -18.0, "gait": "walk"},
                {"f": "@read", "at": [-8.42, 0.0, -1.7], "facing": -14.0, "gait": "idle"},
                {"f": "@book", "at": [-8.46, 0.0, -1.78], "facing": -12.0, "gait": "idle"},
                {"f": "@cure", "at": [-8.5, 0.0, -1.82], "facing": -10.0, "gait": "idle"},
                {"f": "end", "at": [-8.5, 0.0, -1.82], "facing": -10.0, "gait": "idle"},
            ]),
            "librarian": actor([-9.85, 0.0, -2.9], 78.0, tag="Mr. Wren's shelves"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "hold", "f": "@read - 4", "side": "l", "item": "book", "len": 9999},
                {"kind": "tap", "f": "@every", "side": "r", "len": 5, "n": 3, "every": 7, "target": [-8.05, 1.12, -1.95]},
                {"kind": "lookHands", "f": "@but", "len": 26},
                {"kind": "headShake", "f": "@found", "len": 20, "n": 2},
                {"kind": "headDrop", "f": "@cure", "len": 20},
            ],
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 10, "joints": DROOP},
            ],
        },
        props=[held_prop("book", "book", "sam")],
        raw={
            "tags": ["_scene", "allow_overlap"],
            "held": {"sam": [{"f": "@read - 4", "item": "book"}, {"f": "@cure", "item": None}]},
            "items": [
                {"item": "book", "f": "@cure", "from": [-8.3, 1.0, -1.95], "land": [-8.0, 1.0, -2.85], "toss": 12, "arc": 0.35, "spin": 2},
                {"item": "book", "f": "@cure + 2", "from": [-8.5, 1.0, -1.95], "land": [-8.25, 1.0, -2.9], "toss": 14, "arc": 0.4, "spin": 3},
            ],
            "bursts": [burst("@cure", [-8.3, 1.05, -1.95], GREYS, n=8, speed=0.45)],
            "cam": [
                cam_key(0, [-12.42, 1.25, 1.86], [-9.07, 0.96, -2.12], 46),
                cam_key(7, [-12.29, 1.29, 1.92], [-9.13, 0.96, -2.3], 46),
                cam_key(19, [-12.07, 1.37, 2.02], [-9.15, 0.96, -2.33], 46),
                cam_key(43, [-11.62, 1.51, 2.23], [-9.17, 0.96, -2.35], 46),
                cam_key(53, [-11.44, 1.57, 2.32], [-9.18, 0.96, -2.36], 46),
                cam_key(61, [-11.29, 1.62, 2.39], [-9.18, 0.96, -2.36], 46),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("librarian", 0, "end"),
        ]},
    )

    # ================================================================ 11 No page said how
    sb.add_shot(
        "11",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="closeup",
        card="Sam taps one last page, reads it, and closes the book on nothing.",
        figs={"sam": actor([-8.5, 0.0, -1.82], 96.0, tag="Sam")},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "sad"},
            {"kind": "hold", "f": 0, "side": "l", "item": "book", "len": 9999},
            {"kind": "tap", "f": "@page", "side": "r", "len": 5, "n": 2, "every": 8, "target": [-8.85, 1.12, -1.86]},
            {"kind": "lookHands", "f": "@page + 4", "len": 26},
            {"kind": "expr", "f": "@said", "expr": "worried"},
            {"kind": "headShake", "f": "@cure", "len": 22, "n": 2},
            {"kind": "headDrop", "f": "@zombie", "len": 20},
        ]},
        raw={
            "bursts": [burst("@cure", [-8.5, 1.1, -1.82], GREYS, n=6, speed=0.35)],
            "cam": [
                cam_key(0, [-12.9, 1.42, -1.67], [-8.5, 0.96, -1.82], 40),
                cam_key(6, [-12.81, 1.44, -1.55], [-8.5, 0.96, -1.82], 40),
                cam_key(33, [-12.43, 1.54, -1.05], [-8.5, 0.96, -1.82], 40),
                cam_key(55, [-12.11, 1.62, -0.65], [-8.5, 0.96, -1.82], 40),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 12 Sam walks out with no answer
    sb.add_shot(
        "12",
        set_name="market-dusk",
        cut=True,
        subject="sam",
        shot="three_quarter",
        card="Sam comes back out through the library door into grey dusk, empty-handed, and the CLOSED sign is behind him.",
        figs={
            "sam": actor([-9.0, 0.0, 1.35], 8.0, tag="Sam", keys=[
                {"f": 0, "at": [-9.0, 0.0, 1.3], "facing": 6.0, "gait": "walk"},
                {"f": "@walked - 4", "at": [-9.02, 0.0, 2.5], "facing": 4.0, "gait": "walk"},
                {"f": "@walked", "at": [-9.0, 0.0, 3.2], "facing": 2.0, "gait": "walk"},
                {"f": "@answer", "at": [-8.98, 0.0, 3.75], "facing": 0.0, "gait": "idle"},
                {"f": "end", "at": [-8.98, 0.0, 3.8], "facing": 0.0, "gait": "idle"},
            ]),
        },
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "sad"},
            {"kind": "sigh", "f": "@out", "len": 16},
            {"kind": "headDrop", "f": "@walked", "len": 22},
            {"kind": "lookUp", "f": "@answer", "len": 14},
        ]},
        raw={
            "signs": [sign(CLOSED_SIGN)],
            "cam": [
                cam_key(0, [-9.0, 1.5, 6.4], [-9.0, 1.2, 1.4], 42),
                cam_key("@out", [-8.95, 1.48, 6.2], [-9.0, 1.2, 1.9], 42),
                cam_key("@walked", [-8.9, 1.46, 6.0], [-9.0, 1.18, 2.6], 41),
                cam_key("@answer", [-8.85, 1.44, 5.7], [-9.0, 1.16, 3.2], 40),
                cam_key("end", [-8.82, 1.43, 5.6], [-9.0, 1.15, 3.3], 39),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 13 He stops: someone is standing in the trees
    sb.add_shot(
        "13",
        set_name="market-dusk",
        cut=True,
        subject="two:sam,witch",
        shot="wide",
        card="Sam stops dead in the plaza; out past the lamps, a witch is standing between the trees.",
        figs={
            "sam": actor([-8.9, 0.0, 3.9], 18.0, tag="Sam", keys=[
                {"f": 0, "at": [-8.98, 0.0, 3.8], "facing": 2.0, "gait": "walk"},
                {"f": "@stopped", "at": [-8.97, 0.0, 4.05], "facing": 8.0, "gait": "walk"},
                {"f": "@Someone", "at": [-8.95, 0.0, 4.1], "facing": 14.0, "gait": "idle"},
                {"f": "end", "at": [-8.95, 0.0, 4.12], "facing": 15.0, "gait": "idle"},
            ]),
            "witch": actor([-16.4, 0.0, 9.4], 22.0, tag="Witch", keys=[
                {"f": 0, "at": [-16.4, 0.0, 9.4], "facing": 22.0, "gait": "walk"},
                {"f": "@standing", "at": [-16.88, 0.0, 8.98], "facing": 34.0, "gait": "walk"},
                {"f": "end", "at": [-16.94, 0.0, 8.9], "facing": 36.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": 0, "len": 10},
                {"kind": "expr", "f": "@Someone", "expr": "worried"},
                {"kind": "lookUp", "f": "@standing", "len": 18},
                {"kind": "point", "f": "@trees", "len": 20, "target": [-16.8, 1.3, 9.0]},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@trees", "len": 24},
            ],
        },
        raw={
            "tags": ["allow_overlap"],
            "bursts": [burst("@standing", [-16.88, 0.08, 8.98], GREYS, n=8, speed=0.35)],
            "cam": [
                cam_key(0, [-18.19, 1.25, 11.55], [-12.69, 0.96, 6.6], 50),
                cam_key(12, [-18.45, 1.32, 11.22], [-12.76, 0.96, 6.66], 50),
                cam_key(23, [-18.69, 1.38, 10.92], [-12.82, 0.96, 6.62], 50),
                cam_key(56, [-19.4, 1.57, 10], [-12.94, 0.96, 6.52], 50),
                cam_key(65, [-19.6, 1.62, 9.75], [-12.95, 0.96, 6.51], 50),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("witch", 0, "end"),
        ]},
    )

    # ================================================================ 14 The witch steps out of the fog
    sb.add_shot(
        "14",
        set_name="market-night",
        cut=True,
        subject="witch",
        shot="three_quarter",
        card="Fog rolls low across the grass and the witch walks out of it, straight toward Sam.",
        figs={
            "witch": actor([-10.6, 0.0, 6.9], 40.0, tag="Witch", keys=[
                {"f": 0, "at": [-13.6, 0.0, 8.9], "facing": 26.0, "gait": "walk"},
                {"f": "@witch", "at": [-12.6, 0.0, 8.1], "facing": 28.0, "gait": "walk"},
                {"f": "@stepped", "at": [-11.7, 0.0, 7.5], "facing": 32.0, "gait": "walk"},
                {"f": "@fog", "at": [-10.9, 0.0, 7.0], "facing": 36.0, "gait": "walk"},
                {"f": "end", "at": [-10.6, 0.0, 6.9], "facing": 40.0, "gait": "idle"},
            ]),
            "sam": actor([-8.95, 0.0, 4.12], 12.0, tag="Sam"),
        },
        acts={
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": "@stepped", "len": 20},
                {"kind": "wave", "f": "@fog", "len": 18},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headShake", "f": "@out", "len": 14, "n": 1},
            ],
        },
        raw={
            "bursts": [
                burst("@out", [-13.2, 0.1, 8.7], GREYS, n=12, speed=0.4),
                burst("@fog", [-10.9, 0.1, 7.0], GREYS, n=10, speed=0.4),
            ],
            "cam": [
                cam_key(0, [-14.54, 1.25, 9.45], [-11.27, 0.96, 6.51], 48),
                cam_key(12, [-14.76, 1.36, 9.75], [-10.32, 0.96, 5.81], 48),
                cam_key(41, [-15.27, 1.62, 10.46], [-9.77, 0.96, 5.51], 48),
            ],
        },
        compose={"open": False, "see": [
            see_fig("witch", 0, "end"),
            see_fig("sam", 0, "end"),
        ]},
    )

    # ================================================================ 15 She hands over the splash potion of weakness
    sb.add_shot(
        "15",
        set_name="market-night",
        cut=True,
        subject="two:witch,sam",
        shot="two_shot",
        card="The witch presses a splash potion into Sam's hand and names it: weakness.",
        figs={
            "sam": actor([-8.6, 0.0, 5.55], 60.0, tag="Sam"),
            "witch": actor([-10.05, 0.0, 6.35], -118.0, tag="Witch"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@gave", "len": 16, "target": [-9.3, 1.14, 5.95]},
                {"kind": "hold", "f": "@gave + 10", "side": "r", "item": "splash_potion", "len": 9999},
                {"kind": "lookHands", "f": "@weakness", "len": 24},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": "@potion", "len": 22},
                {"kind": "hold", "f": 0, "side": "r", "item": "splash_potion", "len": "@gave + 6"},
                {"kind": "reach", "f": "@gave", "len": 14, "target": [-9.3, 1.14, 5.95]},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "witch")],
        raw={
            "held": {
                "witch": [{"f": 0, "item": "splash-potion"}, {"f": "@gave + 10", "item": None}],
                "sam": [{"f": "@gave + 10", "item": "splash-potion"}],
            },
            "bursts": [burst("@gave + 6", [-9.3, 1.14, 5.95], GREYS, n=10, speed=0.45)],
            "cam": [
                cam_key(0, [-12.38, 1.42, 1.74], [-9.32, 0.96, 5.95], 42),
                cam_key(22, [-12.9, 1.5, 1.64], [-9.32, 0.96, 5.95], 42),
                cam_key(41, [-13.35, 1.57, 1.55], [-9.32, 0.96, 5.95], 42),
                cam_key(53, [-13.63, 1.62, 1.49], [-9.32, 0.96, 5.95], 42),
            ],
        },
        compose={"open": False, "see": [
            see_fig("witch", 0, "end"),
            see_fig("sam", 0, "end"),
        ]},
    )

    # ================================================================ 16 She laughs and walks off into the fog
    sb.add_shot(
        "16",
        set_name="market-night",
        cut=True,
        subject="sam",
        shot="medium",
        card="Sam is left holding it; behind him the witch shakes her head, laughs, and melts back into the fog.",
        figs={
            "sam": actor([-8.5, 0.0, 5.6], 172.0, tag="Sam"),
            "witch": actor([-11.6, 0.0, 7.2], 172.0, tag="Witch", keys=[
                {"f": 0, "at": [-10.05, 0.0, 6.35], "facing": 150.0, "gait": "walk"},
                {"f": "@laughed", "at": [-11.3, 0.0, 7.05], "facing": 168.0, "gait": "walk"},
                {"f": "@away", "at": [-13.4, 0.0, 8.0], "facing": 176.0, "gait": "walk"},
                {"f": "end", "at": [-15.6, 0.0, 8.9], "facing": 180.0, "gait": "walk"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "hold", "f": 0, "side": "r", "item": "splash_potion", "len": 9999},
                {"kind": "lookHands", "f": "@Then", "len": 18},
                {"kind": "expr", "f": "@away", "expr": "sad"},
                {"kind": "headDrop", "f": "@away + 6", "len": 20},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "headShake", "f": "@laughed", "len": 20, "n": 3},
                {"kind": "wave", "f": "@away", "len": 16},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "bursts": [
                burst("@laughed", [-11.3, 1.2, 7.05], GREYS, n=8, speed=0.4),
                burst("@away", [-13.4, 0.12, 8.0], GREYS, n=12, speed=0.5),
            ],
            "cam": [
                cam_key(0, [-7.04, 1.25, 2.9], [-9.28, 0.96, 5.97], 46),
                cam_key(13, [-6.92, 1.25, 3.31], [-9.9, 0.96, 6.32], 46),
                cam_key(28, [-6.79, 1.25, 3.78], [-10.95, 0.96, 6.8], 46),
                cam_key(40, [-6.68, 1.25, 4.15], [-12.05, 0.96, 7.25], 46),
            ],
        },
        compose={"open": False, "see": [
            see_fig("witch", 0, "@laughed + 6"),
            see_fig("sam", 0, "end"),
        ]},
    )

    # ================================================================ 17 Sam holds it tight: it might hurt Mr. Wren
    sb.add_shot(
        "17",
        set_name="market-night",
        cut=True,
        subject="two:sam,zombie",
        shot="three_quarter",
        card="Back at the cage, Sam turns the potion over in his hand; behind the glass Mr. Wren is slumped and grey.",
        figs={
            "sam": actor([3.15, 0.0, 2.6], 84.0, tag="Sam"),
            "zombie": actor([1.4, 0.0, 2.35], -84.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "hold", "f": 0, "side": "r", "item": "splash_potion", "len": 9999},
                {"kind": "lookHands", "f": "@held", "len": 26},
                {"kind": "lookUp", "f": "@might", "len": 18},
                {"kind": "reach", "f": "@hurt", "len": 14, "side": "l", "target": [2.28, 1.3, 2.45]},
                {"kind": "sigh", "f": "@Wren", "len": 18},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 10, "joints": DROOP},
                {"kind": "twitch", "f": "@hurt", "len": 16},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "bursts": [burst("@Wren", [1.6, 1.2, 2.3], GREYS, n=8, speed=0.35)],
            "cam": [
                cam_key(0, [2.89, 1.25, 6.83], [2.27, 0.96, 2.48], 50),
                cam_key(17, [3.14, 1.3, 6.59], [2.27, 0.96, 2.48], 50),
                cam_key(39, [3.47, 1.36, 6.28], [2.27, 0.96, 2.48], 50),
                cam_key(63, [3.82, 1.42, 5.95], [2.27, 0.96, 2.48], 50),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 18 Day one: Mr. Wren groans and swipes the apple away
    sb.add_shot(
        "18",
        set_name="market-night",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        card="Day one in the glass pen: Sam holds the golden apple up. Mr. Wren groans and swats it out of his hand.",
        figs={
            "sam": actor([3.15, 0.0, 1.9], 102.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -84.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@one", "len": 22, "target": [2.15, 1.2, 1.62]},
                {"kind": "expr", "f": "@groaned", "expr": "sad"},
                {"kind": "doubleTake", "f": "@groaned", "len": 12},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "knock", "f": "@groaned", "len": 14, "target": [2.35, 1.18, 1.72], "n": 2},
                {"kind": "pose", "f": "@groaned + 4", "len": 9999, "ein": 6, "joints": DROOP},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple"}, {"f": "@groaned", "item": None}]},
            "items": [{"item": "golden_apple", "f": "@groaned", "from": [2.35, 1.2, 1.7], "land": [0.15, 0.06, 0.95], "toss": 16, "arc": 0.6, "spin": 3}],
            "bursts": [
                burst("@groaned", [2.4, 1.2, 1.72], GOLDS, n=8, speed=0.7),
                burst("@groaned + 14", [0.3, 0.1, 1.0], DUST, n=8, speed=0.5),
            ],
            "cam": [
                cam_key(0, [3.95, 1.42, -3.19], [2.17, 0.96, 1.7], 50),
                cam_key(7, [3.9, 1.44, -3.33], [2.17, 0.96, 1.7], 50),
                cam_key(35, [3.66, 1.54, -3.89], [2.17, 0.96, 1.7], 50),
                cam_key(59, [3.46, 1.62, -4.37], [2.17, 0.96, 1.7], 50),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 19 Day two: Sam sits outside the glass with a lantern
    sb.add_shot(
        "19",
        set_name="market-night",
        cut=True,
        subject="two:sam,zombie",
        shot="high_angle",
        card="Day two: Sam sits on the plaza stones beside the pen with a lantern, talking quietly to the glass.",
        figs={
            "sam": actor([3.05, 0.0, 2.75], 96.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -80.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "hold", "f": 0, "side": "l", "item": "lantern", "len": 9999},
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "talk", "f": "@two", "len": 26},
                {"kind": "lookUp", "f": "@him", "len": 18},
                {"kind": "headDrop", "f": "@lantern", "len": 22},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 10, "joints": DROOP},
                {"kind": "sigh", "f": "@sam", "len": 24},
            ],
        },
        props=[held_prop("lantern", "lantern", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "lantern"}]},
            "bursts": [burst("@lantern", [2.6, 0.75, 2.5], GOLDS, n=8, speed=0.3)],
            "cam": [
                cam_key(0, [2.12, 1.42, 6.53], [2.12, 0.96, 2.12], 54),
                cam_key(7, [2.24, 1.44, 6.44], [2.12, 0.96, 2.12], 54),
                cam_key(52, [2.96, 1.58, 5.93], [2.12, 0.96, 2.12], 54),
                cam_key(65, [3.17, 1.62, 5.78], [2.12, 0.96, 2.12], 54),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 20 Day three: the King comes back with the golems
    sb.add_shot(
        "20",
        set_name="market-dawn",
        cut=True,
        subject="two:king,golem",
        shot="wide",
        card="Day three: the King walks in across the plaza with two iron golems at his shoulders and stops in front of the pen.",
        figs={
            "king": actor([4.6, 0.0, 5.6], 143.0, tag="King Villager"),
            "golem": actor([5.9, 0.0, 7.3], 150.0, tag="Iron Golem"),
            "golem2": actor([3.7, 0.0, 7.9], 136.0, tag="Iron Golem"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "point", "f": "@The", "len": 20, "target": [1.7, 1.4, 1.8]},
                {"kind": "talk", "f": "@three", "len": 20},
            ],
            "golem": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "stomp", "f": "@golem", "len": 18}],
            "golem2": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "armsCrossed", "f": 0, "len": 9999}],
        },
        raw={
            "blockProps": [crown_bp([4.6, 0.0, 5.6])],
            "bursts": [burst("@golem", [5.9, 0.1, 7.0], DUST, n=10, speed=0.6)],
            "cam": [
                cam_key(0, [2.26, 1.25, 4.11], [5.25, 1.2, 6.45], 58),
                cam_key(6, [2.15, 1.27, 4.18], [5.25, 1.2, 6.45], 58),
                cam_key(18, [1.94, 1.3, 4.31], [5.25, 1.2, 6.45], 58),
                cam_key(61, [1.17, 1.42, 4.8], [5.25, 1.2, 6.45], 58),
            ],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, "end"),
            see_fig("golem", 0, "end"),
            see_fig("golem2", 0, "end"),
        ]},
    )

    # ================================================================ 21 "Time is up. Smash the zombie."
    sb.add_shot(
        "21",
        set_name="market-dawn",
        cut=True,
        subject="king",
        shot="low_angle",
        card="Low on the King: he says time is up, then throws the order back at the cage.",
        figs={"king": actor([4.6, 0.0, 5.6], 143.0, tag="King Villager")},
        acts={"king": [
            {"kind": "expr", "f": 0, "expr": "angry"},
            {"kind": "talk", "f": "@Time", "len": "@up"},
            {"kind": "point", "f": "@Smash", "len": 22, "target": [1.7, 1.35, 1.8]},
            {"kind": "nod", "f": "@zombie", "n": 2},
        ]},
        raw={
            "blockProps": [crown_bp([4.6, 0.0, 5.6])],
            "bursts": [burst("@Smash", [4.2, 1.5, 5.1], GREYS, n=6, speed=0.35)],
            "cam": [
                cam_key(0, [1.61, 1.25, 3.26], [4.6, 0.96, 5.6], 42),
                cam_key(1, [1.59, 1.25, 3.27], [4.6, 0.96, 5.6], 42),
                cam_key(41, [0.9, 1.36, 3.71], [4.6, 0.96, 5.6], 42),
                cam_key(63, [0.52, 1.42, 3.95], [4.6, 0.96, 5.6], 42),
            ],
        },
        compose={"open": False, "see": [see_fig("king", 0, "end")]},
    )

    # ================================================================ 22 The golem steps forward: its shadow falls on the cage
    sb.add_shot(
        "22",
        set_name="market-dawn",
        cut=True,
        subject="two:golem,zombie",
        shot="low_angle",
        card="The golem steps past the King and its shadow slides over the pen; Mr. Wren shrinks back behind the glass.",
        figs={
            "golem": actor([2.75, 0.0, 9.4], keys=route([[2.75, 0.0, 9.4], [2.6, 0.0, 7.6], [2.5, 0.0, 6.1]], 0, 0.16, 66), tag="Iron Golem"),
            "zombie": actor([1.2, 0.0, 1.5], -70.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -70.0, "gait": "idle"},
                {"f": "@shadow", "at": [1.05, 0.0, 1.85], "facing": -58.0, "gait": "idle"},
                {"f": "end", "at": [1.02, 0.0, 1.92], "facing": -54.0, "gait": "idle"},
            ]),
        },
        acts={
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "stomp", "f": "@stepped", "len": 20},
                {"kind": "stomp", "f": "@cage", "len": 20},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "crouch", "f": "@fell - 6", "len": 24},
                {"kind": "headDrop", "f": "@cage", "len": 20},
            ],
        },
        raw={
            "bursts": [
                burst("@stepped", [2.65, 0.1, 7.8], DUST, n=10, speed=0.7),
                burst("@cage", [2.5, 0.1, 6.2], DUST, n=12, speed=0.7),
            ],
            "shake": [{"f": "@stepped", "len": 8, "amp": 0.06}],
            "cam": [
                cam_key(0, [2.49, 1.25, -1.93], [1.98, 1.2, 5.45], 62),
                cam_key(16, [2.87, 1.25, -2.15], [1.85, 1.2, 4.24], 62),
                cam_key(52, [3.72, 1.25, -2.62], [1.77, 1.2, 3.98], 62),
                cam_key(76, [4.29, 1.25, -2.94], [1.76, 1.2, 4.01], 62),
            ],
        },
        compose={"open": False, "see": [
            see_fig("golem", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 23 Sam closes his fist around the potion
    sb.add_shot(
        "23",
        set_name="market-dawn",
        cut=True,
        subject="sam",
        shot="closeup",
        card="Close on Sam: he looks at the potion, decides, and closes his hand around it.",
        figs={"sam": actor([3.4, 0.0, 2.3], 96.0, tag="Sam")},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "hold", "f": 0, "side": "r", "item": "splash_potion", "len": 9999},
            {"kind": "lookHands", "f": 0, "len": 20},
            {"kind": "expr", "f": "@closed", "expr": "determined"},
            {"kind": "nod", "f": "@fist", "n": 1},
            {"kind": "lookUp", "f": "@weakness", "len": 16},
        ]},
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "bursts": [burst("@fist", [3.0, 1.12, 2.4], GREYS, n=6, speed=0.3)],
            "cam": [
                cam_key(0, [2.05, 1.46, 4.3], [3.42, 1.22, 2.3], 36),
                cam_key("@closed", [2.0, 1.45, 4.2], [3.4, 1.2, 2.3], 34),
                cam_key("@weakness", [1.96, 1.44, 4.1], [3.38, 1.18, 2.3], 32),
                cam_key("end", [1.95, 1.43, 4.05], [3.38, 1.17, 2.3], 31),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 24 He runs for the cage, trips, and everything flies
    sb.add_shot(
        "24",
        set_name="market-dawn",
        cut=True,
        subject="sam",
        speak=["sam"],
        shot="three_quarter",
        card="Sam runs flat out for the pen, catches his foot, and goes down — potion and apple spinning out of his hands.",
        figs={
            "sam": actor([6.5, 0.0, 4.9], keys=route([[6.5, 0.0, 4.9], [5.2, 0.0, 3.7], [3.75, 0.0, 2.6]], 0, 0.14, 88), tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -76.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "determined"},
                {"kind": "trip", "f": "@tripped - 8", "len": 40},
                {"kind": "headGrab", "f": "@grip", "len": 18},
                {"kind": "expr", "f": "@grip", "expr": "sad"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "twitch", "f": "@flew", "len": 22},
                {"kind": "headShake", "f": "@grip", "len": 18, "n": 2},
            ],
        },
        props=[
            held_prop("splash-potion", "splash_potion", "sam"),
            held_prop("golden-apple", "golden_apple", "sam"),
        ],
        raw={
            "held": {"sam": [
                {"f": 0, "item": "splash-potion"},
                {"f": "@everything", "item": None},
            ]},
            "items": [
                {"item": "splash_potion", "f": "@everything", "from": [3.75, 1.1, 2.6], "land": [2.55, 1.28, 1.95], "toss": 16, "arc": 0.6, "spin": 3},
                {"item": "golden_apple", "f": "@everything", "from": [3.7, 1.0, 2.55], "land": [2.9, 0.14, 2.35], "toss": 18, "arc": 0.9, "spin": 4},
            ],
            "bursts": [
                burst("@flew", [2.6, 1.26, 1.98], GREYS, n=16, speed=0.9),
                burst("@out", [2.95, 0.2, 2.4], GOLDS, n=10, speed=0.6),
                burst("@tripped", [3.9, 0.1, 2.8], DUST, n=12, speed=0.8),
            ],
            "cam": [
                cam_key(0, [4.06, 1.25, 0.31], [6.5, 0.96, 4.9], 54),
                cam_key(7, [4.44, 1.25, 0.24], [5.78, 0.96, 4.23], 54),
                cam_key(15, [4.87, 1.25, 0.15], [4.94, 0.96, 3.5], 54),
                cam_key(22, [5.25, 1.25, 0.08], [4.16, 0.96, 2.91], 54),
                cam_key(29, [5.63, 1.25, 0.01], [3.75, 0.96, 2.6], 54),
                cam_key(30, [1.23, 1.25, 0.63], [3.75, 0.96, 2.6], 54, cut=True),
                cam_key(43, [0.88, 1.29, 0.7], [3.75, 0.96, 2.6], 54),
                cam_key(60, [0.44, 1.34, 0.79], [3.75, 0.96, 2.6], 54),
                cam_key(80, [-0.09, 1.39, 0.9], [3.75, 0.96, 2.6], 54),
                cam_key(89, [-0.33, 1.42, 0.95], [3.75, 0.96, 2.6], 54),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 25 Mr. Wren shook, and nothing happened
    sb.add_shot(
        "25",
        set_name="market-dawn",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        card="From the floor Sam stares at the cage. Mr. Wren shudders once — and that is all. Nothing happened.",
        figs={
            "sam": actor([3.5, 0.0, 2.6], 104.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -84.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookUp", "f": "@Wren", "len": 20},
                {"kind": "headShake", "f": "@nothing", "len": 18, "n": 2},
                {"kind": "headDrop", "f": "@happened", "len": 22},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "twitch", "f": "@shook", "len": 24},
                {"kind": "headShake", "f": "@nothing", "len": 20, "n": 2},
                {"kind": "pose", "f": "@happened", "len": 9999, "ein": 8, "joints": DROOP},
            ],
        },
        raw={
            "bursts": [burst("@shook", [1.2, 1.2, 1.5], GREYS, n=10, speed=0.5)],
            "cam": [
                cam_key(0, [1.92, 1.42, -4.13], [2.35, 0.96, 2.05], 50),
                cam_key(18, [1.69, 1.49, -3.75], [2.35, 0.96, 2.05], 50),
                cam_key(40, [1.42, 1.57, -3.29], [2.35, 0.96, 2.05], 50),
                cam_key(52, [1.27, 1.62, -3.04], [2.35, 0.96, 2.05], 50),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 26 A sound he knew: white sparks, and his friend is back
    sb.add_shot(
        "26",
        set_name="market-cured",
        cut=True,
        subject="two:sam,librarian",
        shot="two_shot",
        card="A sound Sam knows: white sparks burst inside the pen, and Mr. Wren stands up as the old librarian again.",
        figs={
            "sam": actor([3.6, 0.0, 2.8], 100.0, tag="Sam"),
            "zombie": actor([0.7, 0.0, 1.62], -80.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -80.0, "gait": "walk"},
                {"f": "@White - 2", "at": [0.9, 0.0, 1.58], "facing": -80.0, "gait": "walk"},
                {"f": "@White", "at": [0.7, 0.0, 1.62], "facing": -80.0, "gait": "idle", "hidden": True},
            ]),
            "librarian": actor([1.75, 0.0, 1.44], -58.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.75, 0.0, 1.44], "facing": -58.0, "gait": "idle", "hidden": True},
                {"f": "@White", "at": [1.6, 0.0, 1.46], "facing": -62.0, "gait": "idle"},
                {"f": "@sparks", "at": [1.45, 0.0, 1.48], "facing": -66.0, "gait": "walk"},
                {"f": "end", "at": [1.36, 0.0, 1.5], "facing": -70.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": "@heard", "len": 18},
                {"kind": "expr", "f": "@White", "expr": "shock"},
                {"kind": "panicJump", "f": "@sparks", "len": 12},
                {"kind": "expr", "f": "@sparks + 8", "expr": "happy"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "twitch", "f": "@sound", "len": 18},
            ],
            "librarian": [
                {"kind": "expr", "f": "@White", "expr": "happy"},
                {"kind": "wave", "f": "@sparks", "len": 24},
                {"kind": "nod", "f": "@up", "n": 2},
            ],
        },
        raw={
            "tags": ["allow_overlap"],
            "held": {"librarian": [{"f": "@White", "item": "book"}]},
            "items": [{"item": "book", "f": "@White", "from": [1.5, 1.0, 1.48], "land": [1.1, 1.0, 1.5], "toss": 6, "arc": 0.3}],
            "bursts": [
                burst("@White", [1.3, 1.2, 1.5], WHITES + GOLDS, n=26, speed=1.4),
                burst("@White", [1.3, 0.95, 1.5], TEALS, n=22, speed=1.1),
                burst("@sound", [1.2, 1.45, 1.5], GREYS, n=8, speed=0.3),
            ],
            "cam": [
                cam_key(0, [-0.12, 1.25, 7.81], [2.4, 0.96, 2.15], 48),
                cam_key(12, [0.23, 1.31, 8.09], [2.37, 0.96, 2.16], 48),
                cam_key(65, [1.77, 1.56, 9.31], [2.15, 0.96, 2.21], 48),
                cam_key(70, [1.92, 1.58, 9.43], [2.15, 0.96, 2.21], 48),
                cam_key(78, [2.15, 1.62, 9.61], [2.15, 0.96, 2.21], 48),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "@White - 1"),
            see_fig("librarian", "@White", "end"),
        ]},
    )

    # ================================================================ 27 The King stared; the golem looked at its master
    sb.add_shot(
        "27",
        set_name="market-cured",
        cut=True,
        subject="two:king,golem",
        shot="three_quarter",
        card="The King's mouth stops working. The golem turns its head and looks at its master for orders that do not come.",
        figs={
            "king": actor([4.6, 0.0, 6.0], -6.0, tag="King Villager"),
            "golem": actor([2.4, 0.0, 6.9], 10.0, tag="Iron Golem"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "headShake", "f": "@stared", "len": 24, "n": 1},
                {"kind": "lookHands", "f": "@The", "len": 20},
                {"kind": "sigh", "f": "@master", "len": 22},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": "@looked", "len": 9999, "ein": 14, "joints": {"head": [0.08, 0.55]}},
                {"kind": "shrug", "f": "@master", "len": 20},
            ],
        },
        raw={
            "blockProps": [crown_bp([4.6, 0.0, 6.0])],
            "bursts": [burst("@master", [3.6, 1.5, 6.4], GREYS, n=6, speed=0.3)],
            "cam": [
                cam_key(0, [0.23, 1.25, 9.39], [3.5, 1.2, 6.45], 50),
                cam_key(13, [-0.22, 1.25, 9.8], [3.5, 1.2, 6.45], 50),
                cam_key(38, [-1.07, 1.25, 10.57], [3.5, 1.2, 6.45], 50),
                cam_key(65, [-2, 1.25, 11.4], [3.5, 1.2, 6.45], 50),
            ],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, "end"),
            see_fig("golem", 0, "end"),
        ]},
    )

    # ================================================================ 28 The King turned, and his golem followed him away
    sb.add_shot(
        "28",
        set_name="market-cured",
        cut=True,
        subject="two:king,golem",
        shot="wide",
        card="The King turns his back on the pen and walks off; the golem hesitates, then follows him out of the plaza.",
        figs={
            "king": actor([4.6, 0.0, 6.0], keys=route([[4.6, 0.0, 6.0], [6.4, 0.0, 6.4], [9.7, 0.0, 9.4]], core.F("28", "@turned"), 0.11, 70), tag="King Villager"),
            "golem": actor([2.4, 0.0, 6.9], keys=route([[2.4, 0.0, 6.9], [3.3, 0.0, 6.9], [8.3, 0.0, 10.2]], core.F("28", "@turned"), 0.09, 70), tag="Iron Golem"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@turned", "len": 22},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "doubleTake", "f": "@turned + 4", "len": 18},
                {"kind": "headDrop", "f": "@followed", "len": 26},
            ],
        },
        raw={
            "blockProps": [crown_bp([4.6, 0.0, 6.0], keys=[
                (0, [4.6, 0.0, 6.0]),
                ("@turned", [4.6, 0.0, 6.0]),
                ("@the", [6.4, 0.0, 6.4]),
                ("end", [9.7, 0.0, 9.4]),
            ])],
            "bursts": [burst("@followed", [7.0, 0.1, 8.4], DUST, n=10, speed=0.5)],
            "cam": [
                cam_key(0, [10.68, 1.25, 4.66], [3.5, 1.2, 6.45], 54),
                cam_key(18, [10.86, 1.29, 5.4], [3.5, 1.2, 6.45], 54),
                cam_key(44, [11.12, 1.36, 6.46], [5.83, 1.2, 7.39], 54),
                cam_key(71, [11.38, 1.42, 7.57], [7.86, 1.2, 8.99], 54),
            ],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, "end"),
            see_fig("golem", 0, "end"),
        ]},
    )

    # ================================================================ 29 CTA at the reopened library
    sb.add_shot(
        "29",
        set_name="market-cured",
        cut=True,
        subject="group:sam,librarian",
        shot="establishing",
        card="Outside the library the CLOSED sign has flipped to OPEN; Sam and Mr. Wren wave at the camera for the sign-off.",
        figs={
            "sam": actor([-7.15, 0.0, 3.05], -8.0, tag="Sam"),
            "librarian": actor([-8.05, 0.0, 2.3], 6.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": "@Subscribe", "len": 24},
                {"kind": "wave", "f": "@Subscribe + 4", "len": 22},
                {"kind": "thumbsUp", "f": "@friend", "len": 18},
            ],
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@share", "n": 2},
                {"kind": "wave", "f": "@friend", "len": 20},
            ],
        },
        raw={
            "signs": [sign(OPEN_SIGN, appear="@Subscribe")],
            "endToast": {"f": 14, "text": "Subscribed"},
            "bursts": [
                burst("@Subscribe", [-7.3, 1.6, 3.3], GOLDS + MULTI, n=18, speed=1.0),
                burst("@friend", [-7.9, 1.7, 2.8], MULTI, n=14),
            ],
            "cam": [
                cam_key(0, [-7.6, 1.76, 8.6], [-7.6, 1.34, 2.5], 56),
                cam_key("@Subscribe", [-7.55, 1.74, 8.3], [-7.6, 1.33, 2.5], 55),
                cam_key("@friend", [-7.5, 1.72, 8.0], [-7.6, 1.32, 2.5], 54),
                cam_key("end", [-7.48, 1.71, 7.9], [-7.6, 1.31, 2.5], 53),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("librarian", 0, "end"),
        ]},
    )


    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
