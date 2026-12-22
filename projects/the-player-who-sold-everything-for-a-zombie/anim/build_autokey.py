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

CAST = {
    "sam": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "kai": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
    "nora": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "zombie": {"mob": "zombie_villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "librarian": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "golem": {"mob": "iron_golem", "h": 2.7},
    "golem2": {"mob": "iron_golem", "h": 2.7},
    "king": {"mob": "villager", "overlays": ["type/plains", "profession/cartographer"], "h": 1.95},
    "witch": {"mob": "villager", "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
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


AUTO_CUT = {"04", "13", "14", "16", "17", "18", "19", "20", "22", "24", "25", "26"}


def add_mid_cut(sid, keys):
    """Second camera setup mid-shot: a small lateral/height shift and a tighter lens,
    carried through the rest of the move so the new angle actually holds."""
    from mcshort import core
    if sid not in AUTO_CUT or any(k.get("cut") for k in keys) or len(keys) < 2:
        return keys
    n = core.SHOTS[sid][1] - core.SHOTS[sid][0] + 1
    mid = max(8, min(n - 8, int(n * 0.55)))
    if mid <= keys[0]["f"] or mid >= keys[-1]["f"]:
        return keys
    prev = max((k for k in keys if k["f"] < mid), key=lambda k: k["f"])
    nxt = min((k for k in keys if k["f"] >= mid), key=lambda k: k["f"])
    t = (mid - prev["f"]) / max(1, nxt["f"] - prev["f"])
    lerp = lambda a, b: [float(a[i]) + (float(b[i]) - float(a[i])) * t for i in range(3)]
    pos, look = lerp(prev["pos"], nxt["pos"]), lerp(prev["look"], nxt["look"])
    fov = float(prev["fov"]) + (float(nxt["fov"]) - float(prev["fov"])) * t
    dx, dz = look[0] - pos[0], look[2] - pos[2]
    ln = math.hypot(dx, dz) or 1.0
    shift = [-dz / ln * 0.35, 0.18, dx / ln * 0.35]
    hold = {"f": mid - 1, "pos": pos, "look": look, "fov": fov, "ease": "inOut"}
    cut = {"f": mid, "pos": [pos[i] + shift[i] for i in range(3)], "look": look, "fov": max(20.0, fov - 2.5), "ease": "inOut", "cut": True}
    tail = []
    for k in keys:
        if k["f"] <= mid - 1:
            tail.append(k)
        else:
            kk = dict(k)
            kk["pos"] = [float(k["pos"][i]) + shift[i] for i in range(3)]
            kk["fov"] = max(20.0, float(k["fov"]) - 2.5)
            tail.append(kk)
    return sorted(tail + [hold, cut], key=lambda k: k["f"])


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
            raw["cam"] = add_mid_cut(sid, with_holds(sid, raw["cam"]))
        return _orig_add_shot(*args, **kwargs)

    sb.add_shot = _add_shot

    # ================================================================ 01 HOOK: Sam sold every diamond
    sb.add_shot(
        "01",
        set_name="market-day",
        subject="sam",
        shot="three_quarter",
        figs={
            "sam": actor([7.7, 0.0, -3.1], 0.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": 0, "len": 40},
                {"kind": "reach", "f": "@sold", "len": 22, "target": [7.3, 1.15, -0.9]},
                {"kind": "nod", "f": "@sold", "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headShake", "f": 0, "len": 10, "n": 2},
                {"kind": "reach", "f": 0, "len": 10, "target": [2.3, 1.2, 1.5]},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple"}]},
            "items": [
                {"item": "diamond", "f": 0, "from": [x, 1.0, -0.5], "land": [x, 1.0, -0.5], "toss": 1, "spin": 0}
                for x in (6.4, 6.7, 7.0, 7.3, 7.6, 7.9, 8.2, 8.5, 8.8)
            ] + [
                {"item": "diamond_block", "f": 0, "from": [6.55, 1.0, 0.1], "land": [6.55, 1.0, 0.1], "toss": 1, "spin": 0},
                {"item": "diamond_block", "f": 0, "from": [8.65, 1.0, 0.1], "land": [8.65, 1.0, 0.1], "toss": 1, "spin": 0},
            ],
            "bursts": [
                burst("@sold", [7.45, 1.25, -1.3], GOLDS, n=14, speed=0.8),
                burst(0, [1.8, 1.2, 1.5], GREYS, n=10, speed=0.7),
            ],
            "cam": [
                cam_key(0, [5.4, 1.55, 3.2], [1.2, 1.4, 1.5], 40),
                cam_key(6, [9.0, 1.9, 3.2], [7.55, 1.28, -1.3], 44, ease="expoOut"),
                cam_key("@sold", [8.7, 1.82, 2.8], [7.5, 1.3, -1.3], 43),
                cam_key("end", [8.25, 1.72, 2.2], [7.45, 1.3, -1.3], 41),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 6, "end"),
        ]},
    )

    # ================================================================ 02 HOOK: the apple and cage were for a zombie
    sb.add_shot(
        "02",
        set_name="market-day",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        figs={
            "sam": actor([3.6, 0.0, 1.7], 90.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -40.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@apple", "len": 26, "target": [2.4, 1.25, 1.55]},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headShake", "f": "@cage", "len": 26, "n": 2},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 10, "joints": DROOP},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple"}]},
            "cam": [
                cam_key(0, [3.8, 2.2, 8.2], [2.4, 1.2, 1.65], 56),
                cam_key("@cage", [3.7, 2.0, 7.8], [2.4, 1.2, 1.62], 55),
                cam_key("end", [3.6, 1.9, 7.4], [2.4, 1.23, 1.6], 54),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 03 Mr. Wren close
    sb.add_shot(
        "03",
        set_name="market-day",
        cut=True,
        subject="two:zombie,librarian",
        shot="two_shot",
        figs={
            "librarian": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -90.0, "gait": "idle"},
                {"f": "@zombie - 2", "at": [1.55, 0.0, 1.5], "facing": -70.0, "gait": "idle"},
                {"f": "@zombie", "at": [1.55, 0.0, 1.5], "facing": -70.0, "hidden": True, "gait": "idle"},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.55, 0.0, 1.5], "facing": -70.0, "hidden": True, "gait": "idle"},
                {"f": "@zombie", "at": [1.2, 0.0, 1.5], "facing": -90.0, "gait": "idle"},
                {"f": "end", "at": [1.2, 0.0, 1.5], "facing": -90.0, "gait": "idle"},
            ]),
        },
        acts={
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@Wren", "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": "@zombie", "expr": "sad"},
                {"kind": "headShake", "f": "@zombie", "len": 20, "n": 2},
                {"kind": "pose", "f": "@zombie", "len": 9999, "ein": 8, "joints": DROOP},
            ],
        },
        props=[held_prop("book", "book", "librarian")],
        raw={
            "tags": ["empty_beat", "allow_overlap"],
            "held": {"librarian": [{"f": 0, "item": "book"}, {"f": "@zombie", "item": None}]},
            "bursts": [burst("@zombie", [1.2, 1.25, 1.5], GREYS + TEALS, n=16, speed=1.0)],
            "cam": [
                cam_key(0, [5.1, 1.75, 1.5], [1.2, 1.35, 1.5], 44),
                cam_key("@Wren", [5.0, 1.72, 1.52], [1.2, 1.34, 1.5], 43),
                cam_key("@zombie", [4.2, 0.95, 3.4], [1.2, 1.38, 1.5], 46, cut=True),
                cam_key("end", [4.0, 0.92, 3.2], [1.2, 1.36, 1.5], 45),
            ],
        },
        compose={"open": False, "see": [
            see_fig("librarian", 0, "@zombie - 1"),
            see_fig("zombie", "@zombie", "end"),
        ]},
    )

    # ================================================================ 04 Mr. Wren was the old librarian (cage + closed library)
    sb.add_shot(
        "04",
        set_name="market-day",
        cut=True,
        subject="two:sam,zombie",
        shot="wide",
        figs={
            "sam": actor([3.6, 0.0, 1.7], 90.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "talk", "f": 0, "len": 30}],
            "zombie": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "pose", "f": 0, "len": 9999, "ein": 10, "joints": DROOP}],
        },
        raw={
            "signs": [sign(CLOSED_SIGN)],
            "cam": [
                cam_key(0, [3.0, 2.2, 9.0], [2.5, 1.3, 1.7], 66),
                cam_key("@cage", [3.1, 2.1, 8.6], [2.5, 1.28, 1.7], 65),
                cam_key("end", [3.2, 2.0, 8.2], [2.5, 1.26, 1.7], 64),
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
        figs={
            "king": actor([4.7, 0.0, 5.4], 144.0, tag="King Villager"),
            "golem": actor([3.9, 0.0, 7.0], 180.0, tag="Iron Golem"),
            "golem2": actor([5.7, 0.0, 7.0], 180.0, tag="Iron Golem"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "talk", "f": 0, "len": 26},
                {"kind": "point", "f": "@pointed", "len": 24, "target": [2.0, 1.35, 1.8]},
            ],
            "golem": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "nod", "f": "@pointed", "n": 1}],
            "golem2": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "nod", "f": "@pointed", "n": 1}],
        },
        raw={
            "tags": ["_scene"],
            "blockProps": [crown_bp([4.7, 0.0, 5.4])],
            "cam": [
            cam_key(0, [0.2, 1.5, 4.8], [4.7, 1.35, 5.4], 78),
            cam_key("@Villager", [0.25, 1.48, 4.7], [4.7, 1.34, 5.35], 77),
            cam_key("@pointed", [1.5, 1.15, 5.4], [4.7, 1.5, 5.4], 42, cut=True),
                cam_key("end", [1.4, 1.12, 5.2], [4.7, 1.48, 5.35], 41),
        ]},
        compose={"open": False, "see": [see_fig("king", 0, "end")]},
    )

    # ================================================================ 06 "Cure him in three days"
    sb.add_shot(
        "06",
        set_name="market-day",
        cut=True,
        subject="king",
        shot="medium",
        figs={
            "king": actor([3.9, 0.0, 4.6], 138.0, tag="King Villager"),
            "sam": actor([3.6, 0.0, 2.6], -25.0, tag="Sam"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "talk", "f": 0, "len": 44},
                {"kind": "nod", "f": "@days", "n": 2},
                {"kind": "point", "f": "@Cure", "len": 18, "target": [2.0, 1.35, 1.8]},
            ],
            "sam": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "nod", "f": "@days", "n": 2}],
        },
        raw={
            "blockProps": [crown_bp([3.9, 0.0, 4.6])],
            "cam": [
            cam_key(0, [1.0, 1.6, 5.0], [4.0, 1.4, 4.7], 44),
            cam_key("@Cure", [0.95, 1.58, 4.9], [4.0, 1.4, 4.65], 43),
            cam_key("@days", [1.2, 1.45, 7.4], [4.2, 1.3, 4.0], 66, cut=True),
            cam_key("end", [1.1, 1.43, 7.1], [4.2, 1.28, 3.95], 65),
        ]},
        compose={"open": False, "see": [see_fig("king", 0, "end"), see_fig("sam", "@days", "end")]},
    )

    # ================================================================ 07 The golem threat
    sb.add_shot(
        "07",
        set_name="market-day",
        cut=True,
        subject="golem",
        shot="wide",
        figs={
            "golem": actor([3.6, 0.0, 2.8], 90.0, tag="Iron Golem"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "golem": [
                {"kind": "golemSmash", "f": "@smash", "n": 1, "every": 24},
                {"kind": "expr", "f": 0, "expr": "angry"},
            ],
            "zombie": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "crouch", "f": "@smash", "len": 20}],
        },
        raw={"cam": [
            cam_key(0, [2.5, 1.5, 8.5], [2.6, 1.3, 2.2], 55),
            cam_key("@golem", [2.45, 1.48, 8.2], [2.6, 1.29, 2.2], 54),
            cam_key("end", [2.4, 1.46, 7.9], [2.6, 1.28, 2.2], 53),
        ]},
        compose={"open": False, "see": [
            see_fig("golem", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 08 Sam promises
    sb.add_shot(
        "08",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="closeup",
        figs={"sam": actor([3.6, 0.0, 2.0], 10.0, tag="Sam")},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "talk", "f": 0, "len": 40},
            {"kind": "nod", "f": "@promised", "n": 2},
            {"kind": "headShake", "f": "@know", "len": 18, "n": 2},
        ]},
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple"}]},
            "cam": [
                cam_key(0, [3.4, 1.55, 5.8], [3.6, 1.25, 2.0], 42),
                cam_key("@could", [4.9, 0.95, 3.2], [3.6, 1.3, 2.0], 43, cut=True),
                cam_key("end", [4.7, 0.92, 3.0], [3.6, 1.3, 2.0], 42),
            ],
        },
        sub_shots=[
            sub("closeup", "sam", 0, "@could", 0, 5, 42),
            sub("medium", "sam", "@could", "end", 12, 3, 40, cut=True),
        ],
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 09 Sam runs to the library
    sb.add_shot(
        "09",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="follow_rear",
        figs={"sam": actor([2.0, 0.0, 4.4], 120.0, tag="Sam", keys=[
            {"f": 0, "at": [0.8, 0.0, 4.6], "facing": 115.0, "gait": "run"},
            {"f": "@ran", "at": [0.2, 0.0, 4.6], "facing": 110.0, "gait": "run"},
            {"f": "@library", "at": [-4.4, 0.0, 3.6], "facing": 105.0, "gait": "run"},
            {"f": "end", "at": [-6.6, 0.0, 2.6], "facing": 100.0, "gait": "idle"},
        ])},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "panicJump", "f": "@ran", "len": 14},
            {"kind": "headShake", "f": "@book", "len": 14, "n": 1},
        ]},
        props=[held_prop("book", "book", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "book"}]},
            "cam": [
                cam_key(0, [2.2, 1.8, 7.2], [0.0, 1.3, 3.8], 58),
                cam_key("@ran", [1.8, 1.75, 6.8], [-1.5, 1.28, 3.0], 57),
                cam_key("@library", [1.0, 1.65, 6.2], [-5.0, 1.26, 2.6], 56),
                cam_key("end", [0.6, 1.6, 5.8], [-5.4, 1.24, 2.7], 55),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 10 Reading every book
    sb.add_shot(
        "10",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="medium",
        figs={"sam": actor([-8.9, 0.0, 1.5], 180.0, tag="Sam", keys=[
            {"f": 0, "at": [-8.9, 0.0, 0.8], "facing": 180.0, "gait": "walk"},
            {"f": "@read", "at": [-8.8, 0.0, -0.8], "facing": 180.0, "gait": "walk"},
            {"f": "@potions", "at": [-8.8, 0.0, -1.5], "facing": 180.0, "gait": "idle"},
            {"f": "@apples", "at": [-8.8, 0.0, -1.5], "facing": 180.0, "gait": "idle"},
            {"f": "@sparks", "at": [-8.8, 0.0, -1.5], "facing": 180.0, "gait": "idle"},
            {"f": "end", "at": [-8.8, 0.0, -1.5], "facing": 180.0, "gait": "idle"},
        ])},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "lookUp", "f": "@read", "len": 18},
            {"kind": "reach", "f": "@potions", "len": 16, "target": [-6.8, 1.4, -3.0]},
            {"kind": "reach", "f": "@apples", "len": 16, "target": [-9.0, 1.4, -3.0]},
            {"kind": "headShake", "f": "@sparks", "len": 18, "n": 2},
        ]},
        raw={
            "tags": ["_scene"],
            "items": [
                {"item": "book", "f": 0, "from": [-8.9, 1.2, -1.9], "land": [-8.9, 1.2, -1.9], "toss": 1},
                {"item": "splash_potion", "f": 0, "from": [-9.5, 1.2, -1.7], "land": [-9.5, 1.2, -1.7], "toss": 1},
                {"item": "golden_apple", "f": 0, "from": [-8.0, 1.2, -1.5], "land": [-8.0, 1.2, -1.5], "toss": 1},
            ],
            "cam": [
                cam_key(0, [-5.4, 1.65, -0.8], [-8.0, 1.25, 0.3], 52),
                cam_key("@read", [-5.5, 1.6, -0.4], [-8.6, 1.2, -0.8], 50, cut=True),
                cam_key("@potions - 6", [-5.4, 1.58, -0.9], [-9.2, 1.2, -1.8], 48, cut=True),
                cam_key("end", [-5.3, 1.56, -1.0], [-9.2, 1.18, -1.8], 47),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 11 No page says how
    sb.add_shot(
        "11",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="closeup",
        figs={"sam": actor([-8.6, 0.0, -2.0], 180.0, tag="Sam")},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "sad"},
            {"kind": "reach", "f": "@page", "len": 14, "target": [-8.6, 1.1, -3.0]},
            {"kind": "hold", "f": "@page + 6", "side": "r", "item": "book", "len": 9999},
            {"kind": "lookHands", "f": "@page", "len": 36},
            {"kind": "headShake", "f": "@no", "len": 20, "n": 2},
            {"kind": "headDrop", "f": "@page", "len": 26},
        ]},
        raw={
            "items": [{"item": "book", "f": 0, "from": [-8.6, 1.05, -3.0], "land": [-8.6, 1.05, -3.0], "toss": 1}],
            "cam": [
                cam_key(0, [-5.2, 2.0, -0.8], [-8.8, 1.6, -2.4], 52),
                cam_key("@page", [-5.8, 1.9, -1.0], [-9.0, 1.4, -2.8], 54, cut=True),
                cam_key("end", [-5.7, 1.88, -1.1], [-9.0, 1.38, -2.8], 53),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 12 Sam walks out with no answer
    sb.add_shot(
        "12",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="three_quarter",
        figs={"sam": actor([-8.8, 0.0, 1.2], 0.0, tag="Sam", keys=[
            {"f": 0, "at": [-8.8, 0.0, 1.8], "facing": 0.0, "gait": "walk"},
            {"f": "@answer", "at": [-8.6, 0.0, 2.8], "facing": 8.0, "gait": "idle"},
            {"f": "end", "at": [-8.55, 0.0, 3.2], "facing": 10.0, "gait": "idle"},
        ])},
        acts={"sam": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "sigh", "f": "@answer", "len": 20}, {"kind": "headDrop", "f": "@answer", "len": 22}]},
        raw={
            "signs": [sign(CLOSED_SIGN)],
            "cam": [
                cam_key(0, [-5.0, 1.8, 6.5], [-8.7, 1.35, 1.6], 56),
                cam_key("@walked", [-5.1, 1.76, 6.2], [-8.7, 1.33, 1.6], 55),
                cam_key("end", [-5.2, 1.72, 5.9], [-8.7, 1.31, 1.6], 54),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 13 A witch steps out of the fog
    sb.add_shot(
        "13",
        set_name="market-dusk",
        cut=True,
        subject="two:sam,witch",
        shot="wide",
        figs={
            "sam": actor([3.2, 0.0, 3.2], -61.0, tag="Sam"),
            "witch": actor([5.4, 0.0, 4.4], 124.0, tag="Witch"),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "shock"}, {"kind": "headShake", "f": "@witch", "len": 14, "n": 1}],
            "witch": [{"kind": "talk", "f": "@witch", "len": 30}, {"kind": "headShake", "f": "@fog", "len": 24, "n": 2}],
        },
        raw={"cam": [
            cam_key(0, [0.0, 1.3, 10.2], [4.2, 1.15, 3.8], 58),
            cam_key("@fog", [0.1, 1.28, 9.9], [4.2, 1.14, 3.78], 57),
            cam_key("end", [0.2, 1.26, 9.6], [4.2, 1.13, 3.76], 56),
        ]},
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("witch", 0, "end")]},
    )

    # ================================================================ 14 The witch gives the weakness potion
    sb.add_shot(
        "14",
        set_name="market-dusk",
        cut=True,
        subject="two:sam,witch",
        shot="two_shot",
        figs={
            "sam": actor([3.6, 0.0, 3.6], -45.0, tag="Sam"),
            "witch": actor([5.2, 0.0, 4.2], 124.0, tag="Witch"),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "reach", "f": "@gave", "len": 18, "target": [4.9, 1.2, 4.0]}],
            "witch": [{"kind": "talk", "f": 0, "len": 30}, {"kind": "headShake", "f": "@weakness", "len": 20, "n": 2}],
        },
        actions=[{"do": "handoff", "from": "witch", "to": "sam", "item": "splash_potion", "f": "@gave", "len": 16}],
        raw={"cam": [
            cam_key(0, [2.0, 1.7, 10.8], [4.4, 1.15, 3.9], 54),
            cam_key("@splash", [2.05, 1.68, 10.5], [4.4, 1.14, 3.88], 53),
            cam_key("end", [2.1, 1.66, 10.2], [4.4, 1.13, 3.86], 52),
        ]},
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("witch", 0, "end")]},
    )

    # ================================================================ 15 The witch laughs and leaves
    sb.add_shot(
        "15",
        set_name="market-dusk",
        cut=True,
        subject="two:sam,witch",
        shot="medium",
        figs={
            "sam": actor([3.6, 0.0, 3.0], -52.0, tag="Sam"),
            "witch": actor([5.6, 0.0, 4.0], 100.0, tag="Witch", keys=[
                {"f": 0, "at": [5.6, 0.0, 4.0], "facing": -119.0, "gait": "walk"},
                {"f": "@away", "at": [7.8, 0.0, 2.8], "facing": -118.0, "gait": "walk"},
                {"f": "end", "at": [8.6, 0.0, 2.4], "facing": -118.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "lookHands", "f": "@away", "len": 26}],
            "witch": [{"kind": "headShake", "f": 0, "len": 28, "n": 3}, {"kind": "wave", "f": "@laughed", "len": 20}],
        },
        raw={
            "tags": ["exit:witch@20-76"],
            "cam": [
                cam_key(0, [1.4, 1.3, 7.4], [4.4, 1.25, 3.6], 62),
                cam_key("@laughed", [1.45, 1.28, 7.1], [4.45, 1.24, 3.55], 61),
                cam_key("end", [1.5, 1.26, 6.8], [4.5, 1.23, 3.5], 60),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("witch", 0, "@away + 8")]},
    )

    # ================================================================ 16 Sam hesitates with the potion
    sb.add_shot(
        "16",
        set_name="market-dusk",
        cut=True,
        subject="sam",
        shot="closeup",
        figs={
            "sam": actor([3.6, 0.0, 1.8], 5.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookHands", "f": "@tight", "len": 32},
                {"kind": "sigh", "f": "@hurt", "len": 22},
                {"kind": "headShake", "f": "@hurt", "len": 18, "n": 2},
            ],
            "zombie": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP}],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "cam": [
                cam_key(0, [7.2, 2.0, 4.5], [2.8, 1.25, 1.7], 52),
                cam_key("@held", [7.0, 1.98, 4.3], [2.8, 1.24, 1.7], 51),
                cam_key("end", [6.8, 1.96, 4.1], [2.8, 1.23, 1.7], 50),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 17 Day one: Mr. Wren knocks the apple away
    sb.add_shot(
        "17",
        set_name="market-night",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        figs={
            "sam": actor([3.6, 0.0, 1.8], 90.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "reach", "f": "@one", "len": 24, "target": [2.4, 1.2, 1.55]}],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "knock", "f": "@groaned", "len": 16, "target": [2.4, 1.2, 1.55], "n": 2},
                {"kind": "pose", "f": "@groaned", "len": 9999, "ein": 6, "joints": ARM_REACH_Z},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple"}, {"f": "@groaned", "item": None}]},
            "items": [{"item": "golden_apple", "f": "@groaned", "from": [2.5, 1.2, 1.55], "land": [3.0, 0.02, 2.9], "toss": 10, "arc": 0.7, "spin": 2}],
            "bursts": [burst("@groaned", [2.55, 1.2, 1.6], GOLDS, n=8, speed=0.7)],
            "cam": [
                cam_key(0, [4.4, 2.2, 8.6], [2.2, 1.2, 1.7], 56),
                cam_key("@one", [4.35, 2.18, 8.35], [2.2, 1.2, 1.7], 55),
                cam_key("end", [4.3, 2.16, 8.1], [2.2, 1.2, 1.7], 54),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 18 Day two: lantern vigil
    sb.add_shot(
        "18",
        set_name="market-night",
        cut=True,
        subject="two:sam,zombie",
        shot="high_angle",
        figs={
            "sam": actor([3.4, 0.0, 2.6], 90.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "sit", "f": 0, "len": 9999}, {"kind": "headDrop", "f": "@two", "len": 28}],
            "zombie": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "pose", "f": 0, "len": 9999, "ein": 10, "joints": DROOP}, {"kind": "sigh", "f": "@sat", "len": 26}],
        },
        props=[held_prop("lantern", "lantern", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "lantern"}]},
            "cam": [
                cam_key(0, [4.8, 3.5, -5.0], [2.2, 1.0, 2.0], 54),
                cam_key("@two", [4.7, 3.4, -4.8], [2.2, 1.0, 2.0], 53),
                cam_key("end", [4.6, 3.3, -4.6], [2.2, 1.0, 2.0], 52),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 19 Day three: the King returns with the golem
    sb.add_shot(
        "19",
        set_name="market-dawn",
        cut=True,
        subject="two:king,golem",
        shot="wide",
        figs={
            "king": actor([4.4, 0.0, 4.2], 136.0, tag="King Villager"),
            "golem": actor([4.2, 0.0, 6.0], 136.0, tag="Iron Golem"),
            "golem2": actor([5.0, 0.0, 6.8], 136.0, tag="Iron Golem"),
        },
        acts={
            "king": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "point", "f": "@three", "len": 22, "target": [1.8, 1.4, 1.7]}],
            "golem": [{"kind": "stomp", "f": "@golem", "len": 20}, {"kind": "expr", "f": 0, "expr": "angry"}],
            "golem2": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "expr", "f": 0, "expr": "angry"}],
        },
        raw={
            "blockProps": [crown_bp([4.4, 0.0, 4.2])],
            "cam": [
            cam_key(0, [0.0, 1.8, 10.0], [4.2, 1.3, 4.6], 72),
            cam_key("@three", [0.05, 1.78, 9.9], [4.2, 1.29, 4.55], 71),
            cam_key("end", [0.1, 1.76, 9.8], [4.2, 1.28, 4.5], 70),
        ]},
        compose={"open": False, "see": [
            see_fig("king", 0, "end"),
            see_fig("golem", 0, "end"),
            see_fig("golem2", 0, "end"),
        ]},
    )

    # ================================================================ 20 The King gives the order
    sb.add_shot(
        "20",
        set_name="market-dawn",
        cut=True,
        subject="king",
        shot="low_angle",
        figs={
            "king": actor([4.7, 0.0, 5.2], 155.0, tag="King Villager"),
        },
        acts={
            "king": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": "@Smash", "len": 24, "target": [1.8, 1.4, 1.7]}],
        },
        raw={
            "blockProps": [crown_bp([4.7, 0.0, 5.2])],
            "cam": [
            cam_key(0, [0.6, 1.2, 4.8], [4.6, 1.5, 5.15], 44),
            cam_key("@Time", [0.65, 1.18, 4.65], [4.6, 1.49, 5.12], 43),
            cam_key("end", [0.7, 1.16, 4.5], [4.6, 1.48, 5.1], 42),
        ]},
        compose={"open": False, "see": [see_fig("king", 0, "end")]},
    )

    # ================================================================ 21 The golem raises its arm
    sb.add_shot(
        "21",
        set_name="market-dawn",
        cut=True,
        subject="two:golem,zombie",
        shot="wide",
        figs={
            "golem": actor([3.9, 0.0, 2.2], 90.0, tag="Iron Golem"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "golem": [{"kind": "golemSmash", "f": "@huge", "n": 1, "every": 26}, {"kind": "expr", "f": 0, "expr": "angry"}],
            "zombie": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "crouch", "f": "@huge", "len": 22}],
        },
        raw={"cam": [
            cam_key(0, [3.0, 1.6, 8.4], [2.6, 1.25, 2.2], 58),
            cam_key("@iron", [2.95, 1.58, 8.1], [2.6, 1.24, 2.2], 57),
            cam_key("end", [2.9, 1.56, 7.8], [2.6, 1.23, 2.2], 56),
        ]},
        compose={"open": False, "see": [
            see_fig("golem", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 22 Last resort: throw the potion, push the apple
    sb.add_shot(
        "22",
        set_name="market-dawn",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        figs={
            "sam": actor([3.6, 0.0, 2.0], 90.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "throw", "f": "@threw", "len": 18},
                {"kind": "reach", "f": "@apple", "len": 20, "target": [2.2, 1.15, 1.55]},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "reach", "f": "@potion", "len": 18, "target": [2.2, 1.2, 1.55]},
                {"kind": "potion", "f": "@apple", "len": 24, "color": "#9ca3af"},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam"), held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [
                {"f": 0, "item": "splash-potion"},
                {"f": "@threw + 2", "item": None},
                {"f": "@apple", "item": "golden-apple"},
                {"f": "@apple + 10", "item": None},
            ]},
            "items": [
                {"item": "splash_potion", "f": "@threw", "from": [3.1, 1.4, 1.7], "land": [1.45, 1.3, 1.5], "toss": 10, "arc": 0.6},
                {"item": "golden_apple", "f": "@apple", "from": [2.3, 1.2, 1.55], "land": [1.3, 1.12, 1.5], "toss": 8, "arc": 0.5},
            ],
            "bursts": [
                burst("@threw + 7", [1.45, 1.25, 1.5], GREYS, n=14, speed=1.0),
                burst("@apple + 8", [1.3, 1.15, 1.5], GOLDS, n=10, speed=0.8),
            ],
            "cam": [
                cam_key(0, [3.4, 2.0, 7.4], [2.5, 1.2, 1.6], 58),
                cam_key("@potion", [3.35, 1.98, 7.1], [2.5, 1.2, 1.6], 57),
                cam_key("end", [3.3, 1.96, 6.8], [2.5, 1.2, 1.6], 56),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 23 Nothing happens
    sb.add_shot(
        "23",
        set_name="market-dawn",
        cut=True,
        subject="two:sam,zombie",
        shot="medium",
        figs={
            "sam": actor([3.6, 0.0, 2.0], 90.0, tag="Sam"),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headDrop", "f": "@nothing", "len": 26}, {"kind": "panicJump", "f": "@happened", "len": 12}],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "twitch", "f": "@shook", "len": 24},
                {"kind": "headShake", "f": "@nothing", "len": 20, "n": 3},
            ],
        },
        raw={
            "bursts": [burst("@shook", [1.2, 1.2, 1.5], GREYS, n=10, speed=0.6)],
            "cam": [
                cam_key(0, [3.6, 1.5, -4.6], [2.2, 1.2, 1.8], 56),
                cam_key("@shook", [3.55, 1.48, -4.4], [2.2, 1.2, 1.8], 55),
                cam_key("end", [3.5, 1.46, -4.2], [2.2, 1.2, 1.8], 54),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 24 Sparks: the zombie becomes the librarian
    sb.add_shot(
        "24",
        set_name="market-dawn",
        cut=True,
        subject="two:zombie,librarian",
        shot="low_angle",
        figs={
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -90.0},
                {"f": "@sparks - 3", "at": [1.6, 0.0, 1.5], "facing": -90.0},
                {"f": "@sparks", "at": [1.6, 0.0, 1.5], "facing": -90.0, "hidden": True},
            ]),
            "librarian": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -90.0, "hidden": True},
                {"f": "@sparks", "at": [1.2, 0.0, 1.5], "facing": -70.0, "hidden": False},
                {"f": "end", "at": [1.2, 0.0, 1.5], "facing": -45.0, "hidden": False},
            ]),
        },
        acts={
            "zombie": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "twitch", "f": "@waited", "len": 20}],
            "librarian": [{"kind": "expr", "f": "@sparks", "expr": "happy"}, {"kind": "wave", "f": "@sparks + 4", "len": 26}],
        },
        raw={
            "tags": ["empty_beat", "allow_overlap"],
            "held": {"librarian": [{"f": "@sparks", "item": "book"}]},
            "items": [{"item": "book", "f": "@sparks", "from": [1.15, 1.0, 1.55], "land": [1.15, 1.0, 1.55], "toss": 1}],
            "bursts": [
                burst("@sparks", [1.2, 1.2, 1.5], WHITES + GOLDS, n=24, speed=1.4, size=0.12),
                burst("@sparks", [1.2, 1.0, 1.5], TEALS, n=26, speed=1.2),
            ],
            "cam": [
                cam_key(0, [4.6, 1.55, 3.8], [1.2, 1.25, 1.5], 46),
                cam_key("@sparks", [4.2, 1.52, 3.4], [1.2, 1.25, 1.5], 44),
                cam_key("end", [3.7, 1.48, 3.0], [1.2, 1.26, 1.5], 42),
            ],
        },
        compose={"open": False, "see": [
            see_fig("zombie", 0, "@sparks - 1"),
            see_fig("librarian", "@sparks", "end"),
        ]},
    )

    # ================================================================ 25 The King and everyone react
    sb.add_shot(
        "25",
        set_name="market-cured",
        cut=True,
        subject="librarian",
        shot="high_angle",
        figs={
            "librarian": actor([1.2, 0.0, 1.5], -40.0, tag="Mr. Wren"),
        },
        acts={
            "librarian": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "wave", "f": "@librarian", "len": 28}],
        },
        raw={"cam": [
            cam_key(0, [4.8, 1.3, 4.2], [1.2, 1.3, 1.5], 44),
            cam_key("@turned", [4.65, 1.28, 4.0], [1.2, 1.3, 1.5], 43),
            cam_key("end", [4.5, 1.26, 3.8], [1.2, 1.3, 1.5], 42),
        ]},
        compose={"open": False, "see": [see_fig("librarian", 0, "end")]},
    )

    # ================================================================ 26 CTA at the reopened library
    sb.add_shot(
        "26",
        set_name="market-cured",
        cut=True,
        subject="group:sam,librarian,king",
        shot="establishing",
        figs={
            "sam": actor([-7.3, 0.0, 3.0], 0.0, tag="Sam"),
            "librarian": actor([-8.0, 0.0, 2.2], 0.0, tag="Mr. Wren"),
            "king": actor([-6.6, 0.0, 3.0], -10.0, tag="King Villager"),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "wave", "f": "@Subscribe", "len": 24}, {"kind": "thumbsUp", "f": "@friend", "len": 20}],
            "librarian": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "wave", "f": "@Subscribe", "len": 22}, {"kind": "nod", "f": "@friend", "n": 2}],
            "king": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "wave", "f": "@Subscribe", "len": 22}],
        },
        raw={
            "blockProps": [crown_bp([-6.6, 0.0, 3.0])],
            "signs": [sign(OPEN_SIGN, appear="@Subscribe")],
            "endToast": {"f": 14, "text": "Subscribed"},
            "bursts": [
                burst("@Subscribe", [-7.2, 1.6, 3.4], GOLDS + MULTI, n=18, speed=1.0),
                burst("@friend", [-8.2, 1.7, 2.8], MULTI, n=14),
            ],
            "cam": [
                cam_key(0, [-7.5, 1.8, 8.0], [-7.3, 1.3, 2.6], 60),
                cam_key("@Subscribe", [-7.45, 1.76, 7.6], [-7.3, 1.28, 2.6], 59),
                cam_key("end", [-7.4, 1.72, 7.2], [-7.3, 1.26, 2.6], 58),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("librarian", 0, "end"),
            see_fig("king", 0, "end"),
        ]},
    )


    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
