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
                cam_key(0, [5.05, 1.5, 3.55], [1.2, 1.45, 1.5], 38),
                cam_key(3, [5.3, 1.53, 3.4], [1.25, 1.43, 1.5], 39),
                cam_key(5, [8.5, 1.8, 1.6], [7.9, 1.3, -1.2], 46, cut=True),
                cam_key(13, [9.0, 1.9, 3.2], [7.55, 1.28, -1.3], 44, cut=True),
                cam_key("@sold", [8.7, 1.82, 2.8], [7.5, 1.3, -1.3], 43),
                cam_key("end", [8.25, 1.72, 2.2], [7.45, 1.3, -1.3], 41),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 6, "end"),
        ]},
    )

    # ================================================================ 02 The apple goes in, then the cage shuts
    sb.add_shot(
        "02",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="medium",
        figs={
            "sam": actor([3.0, 0.0, 1.8], 129.0, tag="Sam", keys=[
                {"f": 0, "at": [3.9, 0.0, 3.4], "facing": 140.0, "gait": "walk"},
                {"f": "@apple", "at": [3.3, 0.0, 2.0], "facing": 130.0, "gait": "walk"},
                {"f": "@cage", "at": [3.2, 0.0, 1.8], "facing": 125.0, "gait": "idle"},
                {"f": "@cage + 10", "at": [3.7, 0.0, 2.4], "facing": 140.0, "gait": "walk"},
                {"f": "end", "at": [4.1, 0.0, 3.0], "facing": 150.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "kneel", "f": "@apple - 8", "len": 30},
                {"kind": "place", "f": "@apple", "len": 12, "target": [2.75, 0.12, 1.6]},
                {"kind": "reach", "f": "@cage", "len": 10, "target": [2.55, 1.1, 1.9]},
                {"kind": "nod", "f": "@cage", "n": 2},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [
                {"f": 0, "item": "golden-apple"},
                {"f": "@apple + 2", "item": None},
            ]},
            "items": [{"item": "golden_apple", "f": "@apple", "from": [3.0, 1.05, 1.75], "land": [2.75, 0.06, 1.6], "toss": 1}],
            "bursts": [
                burst("@apple + 6", [2.75, 0.18, 1.6], GOLDS, n=8, speed=0.5),
                burst("@cage", [2.5, 1.05, 2.7], DUST, n=10, speed=0.8),
            ],
            "cam": [
                cam_key(0, [5.6, 1.5, 5.4], [3.4, 1.05, 2.1], 46),
                cam_key("@apple", [4.9, 1.15, 4.3], [2.9, 0.45, 1.6], 42, cut=True),
                cam_key("@cage", [4.3, 1.6, 4.0], [2.6, 0.9, 1.8], 48, cut=True),
                cam_key("end", [4.2, 1.58, 3.85], [2.6, 0.9, 1.8], 47),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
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
                {"f": "@librarian - 2", "at": [1.55, 0.0, 1.5], "facing": -70.0, "gait": "idle"},
                {"f": "@librarian", "at": [1.55, 0.0, 1.5], "facing": -70.0, "hidden": True, "gait": "idle"},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.55, 0.0, 1.5], "facing": -70.0, "hidden": True, "gait": "idle"},
                {"f": "@librarian", "at": [1.2, 0.0, 1.5], "facing": -90.0, "gait": "idle"},
                {"f": "end", "at": [1.2, 0.0, 1.5], "facing": -90.0, "gait": "idle"},
            ]),
        },
        acts={
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@Wren", "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": "@librarian", "expr": "sad"},
                {"kind": "headShake", "f": "@librarian", "len": 20, "n": 2},
                {"kind": "pose", "f": "@librarian", "len": 9999, "ein": 8, "joints": DROOP},
            ],
        },
        props=[held_prop("book", "book", "librarian")],
        raw={
            "tags": ["empty_beat", "allow_overlap"],
            "held": {"librarian": [{"f": 0, "item": "book"}, {"f": "@zombie", "item": None}]},
            "bursts": [burst("@librarian", [1.2, 1.25, 1.5], GREYS + TEALS, n=16, speed=1.0)],
            "cam": [
                cam_key(0, [5.1, 1.75, 1.5], [1.2, 1.35, 1.5], 44),
                cam_key("@Wren", [5.0, 1.72, 1.52], [1.2, 1.34, 1.5], 43),
                cam_key("@zombie", [4.2, 0.95, 3.4], [1.2, 1.38, 1.5], 46, cut=True),
                cam_key("end", [4.0, 0.92, 3.2], [1.2, 1.36, 1.5], 45),
            ],
        },
        compose={"open": False, "see": [
            see_fig("librarian", 0, "@librarian - 1"),
            see_fig("zombie", "@librarian", "end"),
        ]},
    )

    # ================================================================ 04 Mr. Wren presses the glass, Sam steadies the cage
    sb.add_shot(
        "04",
        set_name="market-day",
        cut=True,
        subject="two:sam,zombie",
        shot="low_angle",
        figs={
            "sam": actor([3.5, 0.0, 2.1], 90.0, tag="Sam", keys=[
                {"f": 0, "at": [3.5, 0.0, 2.1], "facing": 90.0, "gait": "idle"},
                {"f": "@safe", "at": [3.15, 0.0, 1.95], "facing": 100.0, "gait": "idle"},
                {"f": "end", "at": [3.1, 0.0, 1.9], "facing": 104.0, "gait": "idle"},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [0.5, 0.0, 1.5], "facing": -90.0, "gait": "walk"},
                {"f": "@safe - 6", "at": [1.68, 0.0, 1.5], "facing": -90.0, "gait": "walk"},
                {"f": "@safe", "at": [1.72, 0.0, 1.5], "facing": -90.0, "gait": "idle"},
                {"f": "end", "at": [1.72, 0.0, 1.5], "facing": -90.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@safe - 8", "len": 12, "target": [2.08, 1.15, 1.9]},
                {"kind": "nod", "f": "@safe", "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "press", "f": "@safe", "len": 16, "n": 2, "target": [2.05, 1.2, 1.5]},
                {"kind": "headDrop", "f": "@safe + 12", "len": 22},
            ],
        },
        raw={
            "bursts": [
                burst("@safe", [2.02, 1.15, 1.5], DUST, n=10, speed=0.7),
                burst("@safe + 3", [2.02, 1.5, 1.9], GREYS, n=8, speed=0.5),
            ],
            "cam": [
                cam_key(0, [4.6, 0.82, 4.2], [1.9, 1.15, 1.6], 52),
                cam_key("@safe - 10", [4.3, 0.8, 3.6], [1.9, 1.12, 1.58], 50, cut=True),
                cam_key("end", [4.2, 0.78, 3.45], [1.92, 1.1, 1.58], 49),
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

    # ================================================================ 09 Sam sprints to the library
    sb.add_shot(
        "09",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="follow_rear",
        figs={"sam": actor([2.6, 0.0, 7.0], 130.0, tag="Sam", keys=[
            {"f": 0, "at": [2.6, 0.0, 7.0], "facing": 130.0, "gait": "run"},
            {"f": "@ran", "at": [-0.6, 0.0, 5.6], "facing": 125.0, "gait": "run"},
            {"f": "@library - 8", "at": [-4.6, 0.0, 3.4], "facing": 118.0, "gait": "run"},
            {"f": "@library", "at": [-7.4, 0.0, 1.9], "facing": 108.0, "gait": "run"},
            {"f": "@opened", "at": [-8.3, 0.0, 1.35], "facing": 100.0, "gait": "run"},
            {"f": "end", "at": [-8.55, 0.0, 1.15], "facing": 96.0, "gait": "idle"},
        ])},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "panicJump", "f": "@ran", "len": 14},
            {"kind": "headShake", "f": "@opened", "len": 14, "n": 1},
        ]},
        props=[held_prop("book", "book", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "book"}]},
            "bursts": [
                burst("@ran", [0.0, 0.08, 5.7], DUST, n=6, speed=0.5),
                burst("@library - 8", [-4.4, 0.08, 3.4], DUST, n=6, speed=0.5),
            ],
            "cam": [
                cam_key(0, [6.8, 1.72, 8.9], [1.6, 1.32, 5.2], 54),
                cam_key("@ran", [4.4, 1.68, 8.4], [-0.9, 1.3, 5.4], 52),
                cam_key("@library - 12", [2.0, 1.62, 7.6], [-4.0, 1.28, 3.6], 50),
                cam_key("@library - 6", [-0.6, 1.58, 6.9], [-6.6, 1.26, 2.6], 48),
                cam_key("@library - 5", [-6.4, 1.15, 4.4], [-8.6, 1.18, 1.4], 46, cut=True),
                cam_key("end", [-6.55, 1.13, 4.15], [-8.75, 1.16, 1.3], 45),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 10 Pull a book, carry it, open it
    sb.add_shot(
        "10",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="medium",
        figs={"sam": actor([-9.0, 0.0, 0.9], 180.0, tag="Sam", keys=[
            {"f": 0, "at": [-9.0, 0.0, 0.9], "facing": 180.0, "gait": "walk"},
            {"f": "@read", "at": [-9.6, 0.0, -1.5], "facing": 180.0, "gait": "walk"},
            {"f": "@book", "at": [-9.9, 0.0, -2.1], "facing": 180.0, "gait": "idle"},
            {"f": "@book + 10", "at": [-9.8, 0.0, -1.1], "facing": 130.0, "gait": "walk"},
            {"f": "@cure - 10", "at": [-8.3, 0.0, -0.85], "facing": 80.0, "gait": "walk"},
            {"f": "@cure", "at": [-7.3, 0.0, -1.6], "facing": 40.0, "gait": "walk"},
            {"f": "end", "at": [-7.1, 0.0, -1.55], "facing": 25.0, "gait": "idle"},
        ])},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "lookUp", "f": "@read", "len": 16},
            {"kind": "reach", "f": "@book", "len": 16, "target": [-10.05, 1.85, -3.95]},
            {"kind": "hold", "f": "@book + 8", "side": "r", "item": "book", "len": 9999},
            {"kind": "kneel", "f": "@cure - 8", "len": 30},
            {"kind": "lookHands", "f": "@cure + 2", "len": 30},
            {"kind": "headShake", "f": "@cure", "len": 18, "n": 2},
            {"kind": "headDrop", "f": "@cure", "len": 22},
        ]},
        raw={
            "tags": ["_scene"],
            "held": {"sam": [{"f": "@book + 8", "item": "book"}]},
            "cam": [
                cam_key(0, [-9.0, 1.72, 2.5], [-9.4, 1.32, -2.6], 52),
                cam_key("@read", [-7.9, 1.6, 0.3], [-9.9, 1.45, -2.9], 48, cut=True),
                cam_key("@book", [-7.5, 1.48, -1.15], [-10.0, 1.72, -3.7], 44, cut=True),
                cam_key("@cure - 10", [-5.6, 1.42, 0.55], [-7.9, 1.1, -1.5], 46, cut=True),
                cam_key("end", [-5.5, 1.4, 0.45], [-7.75, 1.06, -1.5], 45),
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
        figs={"sam": actor([-8.6, 0.0, -2.0], -90.0, tag="Sam")},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "sad"},
            {"kind": "hold", "f": 0, "side": "l", "item": "book", "len": 9999},
            {"kind": "tap", "f": "@page", "side": "r", "len": 6, "n": 2, "every": 9, "target": [-8.15, 1.12, -2.0]},
            {"kind": "lookHands", "f": "@page + 6", "len": 30},
            {"kind": "headShake", "f": "@no", "len": 20, "n": 2},
            {"kind": "headDrop", "f": "@cure", "len": 24},
        ]},
        raw={
            "cam": [
                cam_key(0, [-6.1, 1.62, -2.55], [-8.6, 1.32, -2.0], 44),
                cam_key("@page - 6", [-5.55, 1.34, -1.25], [-8.5, 1.16, -2.05], 38, cut=True),
                cam_key("@cure", [-5.35, 1.55, -2.9], [-8.6, 1.3, -2.0], 34, cut=True),
                cam_key("end", [-5.3, 1.53, -2.95], [-8.6, 1.28, -2.0], 33),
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
        figs={"sam": actor([-8.8, 0.0, 0.4], 0.0, tag="Sam", keys=[
            {"f": 0, "at": [-8.6, 0.0, 0.4], "facing": 0.0, "gait": "walk"},
            {"f": "@walked - 4", "at": [-8.55, 0.0, 2.4], "facing": 6.0, "gait": "walk"},
            {"f": "@walked", "at": [-8.5, 0.0, 3.1], "facing": 10.0, "gait": "walk"},
            {"f": "@answer", "at": [-8.45, 0.0, 3.55], "facing": 12.0, "gait": "idle"},
            {"f": "end", "at": [-8.45, 0.0, 3.6], "facing": 12.0, "gait": "idle"},
        ])},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "sad"},
            {"kind": "headDrop", "f": "@walked", "len": 20},
            {"kind": "sigh", "f": "@answer", "len": 16},
        ]},
        raw={
            "signs": [sign(CLOSED_SIGN)],
            "cam": [
                cam_key(0, [-11.4, 1.42, 3.0], [-8.7, 1.24, 1.9], 44),
                cam_key("@walked", [-11.2, 1.4, 3.1], [-8.6, 1.22, 2.6], 43, cut=True),
                cam_key("@answer - 6", [-6.9, 1.18, 5.6], [-8.6, 1.2, 3.4], 40, cut=True),
                cam_key("end", [-6.85, 1.16, 5.45], [-8.6, 1.18, 3.4], 39),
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
        figs={
            "sam": actor([-9.4, 0.0, 3.0], 106.0, tag="Sam", keys=[
                {"f": 0, "at": [-9.0, 0.0, 2.2], "facing": 14.0, "gait": "walk"},
                {"f": "@stopped", "at": [-9.25, 0.0, 2.75], "facing": 40.0, "gait": "walk"},
                {"f": "@Someone", "at": [-9.4, 0.0, 2.95], "facing": 88.0, "gait": "idle"},
                {"f": "@standing", "at": [-9.4, 0.0, 3.0], "facing": 104.0, "gait": "idle"},
                {"f": "end", "at": [-9.38, 0.0, 3.0], "facing": 108.0, "gait": "idle"},
            ]),
            "witch": actor([-15.2, 0.0, 4.4], 96.0, tag="Witch", keys=[
                {"f": 0, "at": [-15.2, 0.0, 4.4], "facing": 96.0, "gait": "walk"},
                {"f": "@Someone", "at": [-14.8, 0.0, 4.15], "facing": 98.0, "gait": "walk"},
                {"f": "@standing", "at": [-14.45, 0.0, 3.95], "facing": 100.0, "gait": "idle"},
                {"f": "end", "at": [-14.4, 0.0, 3.9], "facing": 102.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": 0, "len": 12},
                {"kind": "expr", "f": "@Someone", "expr": "worried"},
                {"kind": "headShake", "f": "@trees", "len": 16, "n": 1},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headShake", "f": "@standing", "len": 30, "n": 1},
            ],
        },
        raw={
            "tags": ["empty_beat", "allow_overlap"],
            "bursts": [burst("@standing", [-14.45, 1.2, 3.95], GREYS, n=8, speed=0.35)],
            "cam": [
                cam_key(0, [-5.9, 1.62, 6.9], [-12.4, 1.26, 3.6], 46),
                cam_key("@stopped", [-6.0, 1.6, 6.85], [-12.9, 1.25, 3.7], 45),
                cam_key("@trees", [-6.2, 1.58, 6.7], [-13.9, 1.22, 3.85], 43, cut=True),
                cam_key("end", [-6.3, 1.57, 6.6], [-14.2, 1.2, 3.9], 42),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("witch", 0, "end")]},
    )

    # ================================================================ 14 The witch steps out of the fog
    sb.add_shot(
        "14",
        set_name="market-dusk",
        cut=True,
        subject="two:sam,witch",
        shot="medium",
        figs={
            "sam": actor([-9.5, 0.0, 4.0], 122.0, tag="Sam", keys=[
                {"f": 0, "at": [-9.4, 0.0, 3.2], "facing": 106.0, "gait": "idle"},
                {"f": "@witch", "at": [-9.5, 0.0, 3.7], "facing": 118.0, "gait": "idle"},
                {"f": "end", "at": [-9.5, 0.0, 3.95], "facing": 122.0, "gait": "idle"},
            ]),
            "witch": actor([-12.4, 0.0, 3.1], -58.0, tag="Witch", keys=[
                {"f": 0, "at": [-15.2, 0.0, 4.4], "facing": 96.0, "gait": "walk"},
                {"f": "@witch", "at": [-14.2, 0.0, 3.9], "facing": 62.0, "gait": "walk"},
                {"f": "@stepped", "at": [-13.2, 0.0, 3.4], "facing": 20.0, "gait": "walk"},
                {"f": "@fog", "at": [-12.55, 0.0, 3.15], "facing": -40.0, "gait": "walk"},
                {"f": "end", "at": [-12.4, 0.0, 3.1], "facing": -58.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headShake", "f": "@out", "len": 14, "n": 1},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": "@stepped", "len": 24},
            ],
        },
        raw={
            "bursts": [burst("@fog", [-12.5, 0.1, 3.15], GREYS, n=10, speed=0.45)],
            "cam": [
                cam_key(0, [-8.1, 1.58, 5.5], [-14.2, 1.3, 3.9], 44),
                cam_key("@stepped", [-7.9, 1.56, 5.35], [-13.2, 1.28, 3.4], 43),
                cam_key("end", [-7.85, 1.55, 5.3], [-12.6, 1.27, 3.2], 42),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("witch", 0, "end")]},
    )

    # ================================================================ 15 She hands over the weakness potion (over the witch's shoulder)
    sb.add_shot(
        "15",
        set_name="market-dusk",
        cut=True,
        subject="two:witch,sam",
        shot="three_quarter",
        figs={
            "sam": actor([-9.5, 0.0, 4.6], 122.0, tag="Sam", keys=[
                {"f": 0, "at": [-9.5, 0.0, 4.0], "facing": 122.0, "gait": "idle"},
                {"f": "@gave", "at": [-9.6, 0.0, 4.4], "facing": 124.0, "gait": "idle"},
                {"f": "end", "at": [-9.62, 0.0, 4.55], "facing": 125.0, "gait": "idle"},
            ]),
            "witch": actor([-11.85, 0.0, 3.55], -58.0, tag="Witch", keys=[
                {"f": 0, "at": [-12.4, 0.0, 3.1], "facing": -70.0, "gait": "walk"},
                {"f": "@She", "at": [-12.15, 0.0, 3.3], "facing": -64.0, "gait": "walk"},
                {"f": "@gave", "at": [-11.95, 0.0, 3.45], "facing": -60.0, "gait": "walk"},
                {"f": "@weakness", "at": [-11.85, 0.0, 3.55], "facing": -58.0, "gait": "idle"},
                {"f": "end", "at": [-11.83, 0.0, 3.58], "facing": -58.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@gave", "len": 18, "target": [-10.9, 1.16, 3.55]},
                {"kind": "hold", "f": "@gave + 8", "side": "r", "item": "splash_potion", "len": 9999},
                {"kind": "lookHands", "f": "@weakness", "len": 26},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": 0, "len": 26},
                {"kind": "hold", "f": 0, "side": "r", "item": "splash_potion", "len": "@gave"},
                {"kind": "reach", "f": "@gave", "len": 16, "target": [-9.9, 1.18, 4.3]},
                {"kind": "nod", "f": "@weakness", "n": 2},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "witch")],
        raw={
            "held": {
                "witch": [{"f": 0, "item": "splash-potion"}, {"f": "@gave + 8", "item": None}],
                "sam": [{"f": "@gave + 8", "item": "splash-potion"}],
            },
            "bursts": [burst("@gave + 6", [-10.6, 1.2, 3.7], GREYS, n=10, speed=0.5)],
            "cam": [
                cam_key(0, [-13.25, 1.54, 1.67], [-9.9, 1.3, 4.5], 38),
                cam_key("@splash", [-13.2, 1.53, 1.72], [-9.9, 1.29, 4.5], 37),
                cam_key("@weakness", [-13.15, 1.52, 1.8], [-9.9, 1.28, 4.5], 36),
                cam_key("end", [-13.12, 1.51, 1.84], [-9.9, 1.27, 4.5], 35),
            ],
        },
        compose={"open": False, "see": [see_fig("witch", 0, "end"), see_fig("sam", 0, "end")]},
    )

    # ================================================================ 16 She laughs and walks into the fog
    sb.add_shot(
        "16",
        set_name="market-dusk",
        cut=True,
        subject="sam",
        shot="medium",
        figs={
            "sam": actor([-9.6, 0.0, 4.6], 125.0, tag="Sam"),
            "witch": actor([-11.9, 0.0, 3.1], 130.0, tag="Witch", keys=[
                {"f": 0, "at": [-12.3, 0.0, 3.1], "facing": 150.0, "gait": "walk"},
                {"f": "@laughed", "at": [-13.6, 0.0, 3.6], "facing": 158.0, "gait": "walk"},
                {"f": "@away", "at": [-16.2, 0.0, 4.5], "facing": 164.0, "gait": "walk"},
                {"f": "end", "at": [-18.6, 0.0, 5.3], "facing": 168.0, "gait": "walk"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookHands", "f": "@laughed", "len": 30},
                {"kind": "headDrop", "f": "@away", "len": 24},
            ],
            "witch": [
                {"kind": "headShake", "f": 0, "len": 20, "n": 3},
                {"kind": "wave", "f": "@laughed", "len": 16},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "bursts": [burst("@laughed", [-13.6, 0.12, 3.6], GREYS, n=10, speed=0.6)],
            "cam": [
                cam_key(0, [-6.9, 1.52, 6.9], [-12.0, 1.2, 3.2], 46),
                cam_key("@laughed", [-7.2, 1.5, 7.1], [-13.8, 1.16, 3.7], 44),
                cam_key("@away", [-7.5, 1.48, 7.3], [-16.4, 1.12, 4.6], 43),
                cam_key("end", [-7.55, 1.47, 7.35], [-16.8, 1.11, 4.8], 42),
            ],
        },
        compose={"open": False, "see": [
            see_fig("witch", 0, "@laughed + 2"),
            see_fig("sam", "@laughed + 2", "end"),
        ]},
    )

    # ================================================================ 17 Sam holds it tight: it might hurt Mr. Wren
    sb.add_shot(
        "17",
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
                {"kind": "hold", "f": 0, "side": "r", "item": "splash_potion", "len": 9999},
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
                cam_key(0, [5.4, 1.55, 3.7], [3.5, 1.22, 1.95], 42),
                cam_key("@held", [5.15, 1.5, 3.5], [3.45, 1.2, 1.95], 40, cut=True),
                cam_key("@hurt", [4.9, 1.46, 3.3], [3.4, 1.18, 1.95], 38),
                cam_key("end", [4.85, 1.45, 3.25], [3.4, 1.17, 1.95], 37),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 18 Day one: Mr. Wren knocks the apple away
    sb.add_shot(
        "18",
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

    # ================================================================ 19 Day two: lantern vigil
    sb.add_shot(
        "19",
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

    # ================================================================ 20 Day three: the King returns with the golems
    sb.add_shot(
        "20",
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
            ],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, "end"),
            see_fig("golem", 0, "end"),
            see_fig("golem2", 0, "end"),
        ]},
    )

    # ================================================================ 21 The King gives the order
    sb.add_shot(
        "21",
        set_name="market-dawn",
        cut=True,
        subject="king",
        shot="low_angle",
        figs={"king": actor([4.7, 0.0, 5.2], 155.0, tag="King Villager")},
        acts={
            "king": [{"kind": "expr", "f": 0, "expr": "angry"}, {"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": "@Smash", "len": 24, "target": [1.8, 1.4, 1.7]}],
        },
        raw={
            "blockProps": [crown_bp([4.7, 0.0, 5.2])],
            "cam": [
                cam_key(0, [0.6, 1.2, 4.8], [4.6, 1.5, 5.15], 44),
                cam_key("@Time", [0.65, 1.18, 4.65], [4.6, 1.49, 5.12], 43),
                cam_key("end", [0.7, 1.16, 4.5], [4.6, 1.48, 5.1], 42),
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
        figs={
            "golem": actor([2.45, 0.0, 5.0], 180.0, tag="Iron Golem", keys=[
                {"f": 0, "at": [2.6, 0.0, 8.4], "facing": 180.0, "gait": "walk"},
                {"f": "@stepped", "at": [2.52, 0.0, 6.6], "facing": 180.0, "gait": "walk"},
                {"f": "@shadow", "at": [2.46, 0.0, 5.4], "facing": 180.0, "gait": "walk"},
                {"f": "@fell", "at": [2.44, 0.0, 5.0], "facing": 180.0, "gait": "idle"},
                {"f": "end", "at": [2.44, 0.0, 4.95], "facing": 180.0, "gait": "idle"},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -90.0, "gait": "idle"},
                {"f": "@fell", "at": [1.05, 0.0, 1.9], "facing": -62.0, "gait": "idle"},
                {"f": "end", "at": [1.02, 0.0, 1.95], "facing": -58.0, "gait": "idle"},
            ]),
        },
        acts={
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "stomp", "f": "@stepped", "len": 22},
                {"kind": "stomp", "f": "@cage", "len": 22},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "crouch", "f": "@fell - 4", "len": 26},
                {"kind": "headDrop", "f": "@cage", "len": 22},
            ],
        },
        raw={
            "bursts": [
                burst("@stepped", [2.5, 0.1, 6.6], DUST, n=10, speed=0.7),
                burst("@cage", [2.45, 0.1, 5.0], DUST, n=10, speed=0.7),
            ],
            "cam": [
                cam_key(0, [8.5, 1.30, 8.6], [2.1, 1.35, 4.4], 52),
                cam_key("@stepped", [8.35, 1.26, 8.1], [2.1, 1.35, 4.0], 51),
                cam_key("@fell", [8.15, 1.22, 7.7], [2.1, 1.32, 3.7], 50, cut=True),
                cam_key("end", [8.1, 1.21, 7.6], [2.1, 1.31, 3.65], 49),
            ],
        },
        compose={"open": False, "see": [
            see_fig("golem", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 23 Close-up: Sam closes his hand around the potion
    sb.add_shot(
        "23",
        set_name="market-dawn",
        cut=True,
        subject="sam",
        shot="closeup",
        figs={"sam": actor([5.6, 0.0, 2.4], 102.0, tag="Sam")},
        acts={"sam": [
            {"kind": "expr", "f": 0, "expr": "worried"},
            {"kind": "hold", "f": 0, "side": "r", "item": "splash_potion", "len": 9999},
            {"kind": "lookHands", "f": 0, "len": 22},
            {"kind": "expr", "f": "@closed", "expr": "angry"},
            {"kind": "nod", "f": "@fist", "n": 1},
            {"kind": "lookUp", "f": "@weakness", "len": 18},
        ]},
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "bursts": [burst("@fist", [5.35, 1.15, 2.6], GREYS, n=6, speed=0.35)],
            "cam": [
                cam_key(0, [6.9, 1.32, 3.7], [5.7, 1.14, 2.35], 36),
                cam_key("@closed", [6.75, 1.3, 3.55], [5.65, 1.12, 2.35], 34),
                cam_key("@potion", [6.6, 1.28, 3.4], [5.6, 1.1, 2.35], 33),
                cam_key("end", [6.58, 1.27, 3.36], [5.6, 1.09, 2.35], 32),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 24 He runs, trips, and everything flies out of his hands
    sb.add_shot(
        "24",
        set_name="market-dawn",
        cut=True,
        subject="sam",
        shot="follow_rear",
        figs={
            "sam": actor([3.1, 0.0, 2.6], 110.0, tag="Sam", keys=[
                {"f": 0, "at": [6.6, 0.0, 5.2], "facing": 112.0, "gait": "run"},
                {"f": "@ran", "at": [5.9, 0.0, 4.5], "facing": 112.0, "gait": "run"},
                {"f": "@for", "at": [5.0, 0.0, 3.8], "facing": 112.0, "gait": "run"},
                {"f": "@cage", "at": [3.9, 0.0, 3.1], "facing": 116.0, "gait": "run"},
                {"f": "@tripped", "at": [3.3, 0.0, 2.75], "facing": 120.0, "gait": "run"},
                {"f": "@and", "at": [3.05, 0.0, 2.62], "facing": 122.0, "gait": "idle"},
                {"f": "end", "at": [3.0, 0.0, 2.6], "facing": 122.0, "gait": "idle"},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "trip", "f": "@tripped - 6", "len": 44},
                {"kind": "headGrab", "f": "@grip", "len": 20},
                {"kind": "expr", "f": "@grip", "expr": "sad"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "potion", "f": "@flew", "len": 22, "color": "#9ca3af"},
                {"kind": "twitch", "f": "@flew", "len": 24},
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
                {"item": "splash_potion", "f": "@everything", "from": [3.05, 1.1, 2.62], "land": [2.06, 1.28, 1.72], "toss": 14, "arc": 0.55, "spin": 3},
                {"item": "golden_apple", "f": "@everything", "from": [2.98, 1.02, 2.55], "land": [2.35, 0.16, 2.15], "toss": 16, "arc": 0.85, "spin": 4},
            ],
            "bursts": [
                burst("@flew", [2.06, 1.26, 1.72], GREYS, n=16, speed=0.9),
                burst("@out", [2.35, 0.2, 2.15], GOLDS, n=10, speed=0.6),
                burst("@tripped", [3.3, 0.1, 2.9], DUST, n=12, speed=0.8),
            ],
            "cam": [
                cam_key(0, [7.8, 1.72, 8.2], [4.2, 1.25, 4.6], 52),
                cam_key("@ran", [6.9, 1.62, 6.9], [3.7, 1.2, 3.6], 50),
                cam_key("@for", [6.1, 1.5, 5.6], [3.3, 1.15, 3.0], 48),
                cam_key("@tripped", [4.9, 0.78, 4.6], [3.0, 0.85, 2.6], 46, cut=True),
                cam_key("@flew", [4.4, 0.9, 4.3], [2.2, 1.05, 2.0], 42),
                cam_key("end", [4.35, 0.86, 4.15], [2.1, 1.0, 1.95], 41),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 25 He looks up: Mr. Wren shook, and nothing happened
    sb.add_shot(
        "25",
        set_name="market-dawn",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        figs={
            "sam": actor([3.7, 0.0, 3.5], 118.0, tag="Sam", keys=[
                {"f": 0, "at": [3.0, 0.0, 2.9], "facing": 124.0, "gait": "walk"},
                {"f": "@Wren", "at": [3.25, 0.0, 3.15], "facing": 120.0, "gait": "walk"},
                {"f": "@shook", "at": [3.55, 0.0, 3.4], "facing": 116.0, "gait": "walk"},
                {"f": "@nothing", "at": [3.7, 0.0, 3.5], "facing": 112.0, "gait": "idle"},
                {"f": "end", "at": [3.72, 0.0, 3.52], "facing": 110.0, "gait": "idle"},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -90.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookUp", "f": "@Wren", "len": 18},
                {"kind": "headShake", "f": "@nothing", "len": 18, "n": 2},
                {"kind": "lookHands", "f": "@happened", "len": 30},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "twitch", "f": "@shook", "len": 26},
                {"kind": "headShake", "f": "@nothing", "len": 22, "n": 3},
                {"kind": "pose", "f": "@happened", "len": 9999, "ein": 8, "joints": DROOP},
            ],
        },
        raw={
            "bursts": [burst("@shook", [1.2, 1.2, 1.5], GREYS, n=10, speed=0.5)],
            "cam": [
                cam_key(0, [4.9, 1.45, 5.0], [2.3, 1.15, 2.0], 50),
                cam_key("@shook", [4.75, 1.42, 4.8], [2.25, 1.13, 2.0], 48),
                cam_key("@happened", [4.55, 1.38, 4.55], [2.2, 1.1, 2.0], 46, cut=True),
                cam_key("end", [4.52, 1.36, 4.5], [2.2, 1.09, 2.0], 45),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end"), see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 26 A sound he knew: white sparks, and his friend is back
    sb.add_shot(
        "26",
        set_name="market-cured",
        cut=True,
        subject="two:sam,zombie",
        shot="medium",
        figs={
            "sam": actor([4.0, 0.0, 3.72], 108.0, tag="Sam", keys=[
                {"f": 0, "at": [3.72, 0.0, 3.52], "facing": 110.0, "gait": "idle"},
                {"f": "@heard", "at": [3.8, 0.0, 3.6], "facing": 104.0, "gait": "walk"},
                {"f": "@looked", "at": [3.95, 0.0, 3.7], "facing": 100.0, "gait": "walk"},
                {"f": "@White", "at": [4.0, 0.0, 3.72], "facing": 96.0, "gait": "idle"},
                {"f": "end", "at": [4.02, 0.0, 3.74], "facing": 94.0, "gait": "idle"},
            ]),
            "zombie": actor([0.55, 0.0, 1.62], -90.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -90.0, "gait": "walk"},
                {"f": "@heard", "at": [1.05, 0.0, 1.55], "facing": -86.0, "gait": "walk"},
                {"f": "@White - 2", "at": [0.72, 0.0, 1.6], "facing": -82.0, "gait": "walk"},
                {"f": "@White", "at": [0.55, 0.0, 1.62], "facing": -80.0, "gait": "idle", "hidden": True},
            ]),
            "librarian": actor([1.85, 0.0, 1.42], -78.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.85, 0.0, 1.42], "facing": -78.0, "gait": "idle", "hidden": True},
                {"f": "@White", "at": [1.62, 0.0, 1.46], "facing": -74.0, "gait": "walk"},
                {"f": "@sparks", "at": [1.35, 0.0, 1.5], "facing": -68.0, "gait": "walk"},
                {"f": "end", "at": [1.25, 0.0, 1.52], "facing": -62.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookHands", "f": 0, "len": 14},
                {"kind": "lookUp", "f": "@heard", "len": 20},
                {"kind": "lookUp", "f": "@looked", "len": 20},
                {"kind": "expr", "f": "@White", "expr": "shock"},
                {"kind": "panicJump", "f": "@sparks", "len": 14},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "twitch", "f": "@sound", "len": 20},
            ],
            "librarian": [
                {"kind": "expr", "f": "@White", "expr": "happy"},
                {"kind": "wave", "f": "@sparks", "len": 26},
            ],
        },
        raw={
            "tags": ["allow_overlap"],
            "held": {"librarian": [{"f": "@White", "item": "book"}]},
            "items": [{"item": "book", "f": "@White", "from": [1.15, 1.0, 1.55], "land": [1.15, 1.0, 1.55], "toss": 1}],
            "bursts": [
                burst("@White", [1.2, 1.2, 1.5], WHITES + GOLDS, n=26, speed=1.4, size=0.12),
                burst("@White", [1.2, 1.0, 1.5], TEALS, n=24, speed=1.2),
                burst("@sound", [1.2, 1.45, 1.5], GREYS, n=8, speed=0.35),
            ],
            "cam": [
                cam_key(0, [4.6, 1.4, 4.7], [1.5, 1.15, 1.6], 44),
                cam_key("@heard", [4.5, 1.38, 4.5], [1.4, 1.15, 1.6], 42),
                cam_key("@White", [4.1, 1.35, 3.9], [1.3, 1.2, 1.55], 40, cut=True),
                cam_key("end", [3.95, 1.34, 3.75], [1.3, 1.19, 1.55], 39),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "@White - 1"),
            see_fig("librarian", "@White", "end"),
        ]},
    )

    # ================================================================ 27 The King stared. The golem looked at its master.
    sb.add_shot(
        "27",
        set_name="market-cured",
        cut=True,
        subject="two:king,golem",
        shot="two_shot",
        figs={
            "king": actor([4.3, 0.0, 4.6], 150.0, tag="King Villager"),
            "golem": actor([2.85, 0.0, 5.4], 175.0, tag="Iron Golem"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "headShake", "f": "@stared", "len": 26, "n": 1},
                {"kind": "handsBehindBack", "f": "@The", "len": 9999},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": "@looked", "len": 9999, "ein": 14, "joints": {"head": [1.05, 0.1]}},
            ],
        },
        raw={
            "blockProps": [crown_bp([4.3, 0.0, 4.6])],
            "cam": [
                cam_key(0, [-0.2, 1.7, 7.4], [3.6, 1.35, 5.0], 50),
                cam_key("@stared", [-0.1, 1.68, 7.2], [3.6, 1.34, 5.0], 48),
                cam_key("@looked", [0.9, 1.5, 5.6], [3.5, 1.5, 5.0], 42, cut=True),
                cam_key("end", [0.95, 1.49, 5.55], [3.5, 1.49, 5.0], 41),
            ],
        },
        compose={"open": False, "see": [see_fig("king", 0, "end"), see_fig("golem", 0, "end")]},
    )

    # ================================================================ 28 The King turned, and his golem followed him away
    sb.add_shot(
        "28",
        set_name="market-cured",
        cut=True,
        subject="two:king,golem",
        shot="wide",
        figs={
            "king": actor([5.4, 0.0, 6.4], 196.0, tag="King Villager", keys=[
                {"f": 0, "at": [4.3, 0.0, 4.6], "facing": 150.0, "gait": "idle"},
                {"f": "@turned", "at": [4.9, 0.0, 5.3], "facing": 196.0, "gait": "walk"},
                {"f": "@away", "at": [6.6, 0.0, 7.9], "facing": 200.0, "gait": "walk"},
                {"f": "end", "at": [8.4, 0.0, 9.8], "facing": 202.0, "gait": "walk"},
            ]),
            "golem": actor([3.4, 0.0, 6.2], 196.0, tag="Iron Golem", keys=[
                {"f": 0, "at": [2.85, 0.0, 5.4], "facing": 175.0, "gait": "idle"},
                {"f": "@turned", "at": [3.3, 0.0, 6.0], "facing": 196.0, "gait": "walk"},
                {"f": "@away", "at": [5.2, 0.0, 8.2], "facing": 200.0, "gait": "walk"},
                {"f": "end", "at": [7.1, 0.0, 10.3], "facing": 202.0, "gait": "walk"},
            ]),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@turned", "len": 24},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@followed", "len": 30},
            ],
        },
        raw={
            "blockProps": [crown_bp([5.4, 0.0, 6.4], keys=[
                (0, [4.3, 0.0, 4.6]),
                ("@turned", [4.9, 0.0, 5.3]),
                ("@away", [6.6, 0.0, 7.9]),
                ("end", [8.4, 0.0, 9.8]),
            ])],
            "cam": [
                cam_key(0, [0.4, 1.5, 2.6], [4.9, 1.35, 6.2], 54),
                cam_key("@turned", [0.5, 1.48, 2.7], [5.4, 1.33, 6.6], 52),
                cam_key("@followed", [0.6, 1.46, 2.85], [6.4, 1.3, 7.9], 50),
                cam_key("end", [0.62, 1.45, 2.9], [6.6, 1.29, 8.1], 49),
            ],
        },
        compose={"open": False, "see": [see_fig("king", 0, "end"), see_fig("golem", 0, "end")]},
    )

    # ================================================================ 29 CTA at the reopened library
    sb.add_shot(
        "29",
        set_name="market-cured",
        cut=True,
        subject="group:sam,librarian",
        shot="establishing",
        figs={
            "sam": actor([-7.3, 0.0, 3.0], 0.0, tag="Sam"),
            "librarian": actor([-8.0, 0.0, 2.2], 0.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "wave", "f": "@Subscribe", "len": 24}, {"kind": "thumbsUp", "f": "@friend", "len": 20}],
            "librarian": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "wave", "f": "@Subscribe", "len": 22}, {"kind": "nod", "f": "@friend", "n": 2}],
        },
        raw={
            "signs": [sign(OPEN_SIGN, appear="@Subscribe")],
            "endToast": {"f": 14, "text": "Subscribed"},
            "bursts": [
                burst("@Subscribe", [-7.2, 1.6, 3.4], GOLDS + MULTI, n=18, speed=1.0),
                burst("@friend", [-8.2, 1.7, 2.8], MULTI, n=14),
            ],
            "cam": [
                cam_key(0, [-7.5, 1.8, 8.0], [-7.5, 1.3, 2.6], 60),
                cam_key("@Subscribe", [-7.45, 1.76, 7.6], [-7.5, 1.28, 2.6], 59),
                cam_key("end", [-7.4, 1.72, 7.2], [-7.5, 1.26, 2.6], 58),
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
