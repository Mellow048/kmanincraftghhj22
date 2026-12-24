#!/usr/bin/env python3
"""Shot choreography builder for `the-player-who-sold-everything-for-a-zombie`.

Remastered v3: locked/static cameras per beat (no slow drift), InThisTown skin for Sam,
facing always aligned to travel, physical prop handoffs, locked crown, physical CLOSED/OPEN board.
"""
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
    "sam": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
    "zombie": {"mob": "zombie_villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "librarian": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "golem": {"mob": "iron_golem", "h": 2.7},
    "golem2": {"mob": "iron_golem", "h": 2.7},
    "king": {"mob": "villager", "overlays": ["type/plains", "profession/cartographer"], "h": 1.95},
    "witch": {"mob": "witch", "h": 1.95},
}

DROOP = {"head": [0.0, 0.45], "r_arm": [-0.2, 0.0, 0.1], "l_arm": [-0.2, 0.0, -0.1]}

GOLDS = ["#ffd84d", "#ffffff", "#fef3c7"]
WHITES = ["#ffffff", "#fef3c7", "#e0f2fe"]
GREYS = ["#94a3b8", "#cbd5e1", "#64748b", "#5b6470"]
DUST = ["#cbd5e1", "#e2e8f0", "#94a3b8"]
TEALS = ["#7dd3fc", "#a7f3d0", "#ffffff", "#ffd84d"]
MULTI = ["#ffd84d", "#7dd3fc", "#fca5a5", "#a7f3d0", "#ffffff"]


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


def cam_key(f, pos, look, fov, ease="linear", cut=False):
    k = {"f": f, "pos": [round(float(x), 3) for x in pos],
         "look": [round(float(x), 3) for x in look],
         "fov": float(fov), "ease": ease}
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


def burst(f, at, colors, n=16, speed=1.0, size=0.12):
    return {"f": f, "at": list(at), "colors": list(colors), "n": n, "speed": speed, "size": size}


def held_prop(pid, item, who, scale=None):
    d = {"id": pid, "item": item, "heldBy": who}
    if scale:
        d["scale"] = scale
    return d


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
                h["ease"] = prev.get("ease", "linear")
                out.append(h)
        out.append(k)
    return out


# ---- box / prop helpers ---------------------------------------------------
def B(cx, ybot, cz, w, h, d, color=None, tex=None):
    """One blockProp box. `ybot` is the BOTTOM of the box; `cx`/`cz` offsets from prop root."""
    out = {"size": [round(float(w), 3), round(float(h), 3), round(float(d), 3)],
           "off": [round(float(cx), 3), round(float(ybot), 3), round(float(cz), 3)]}
    if tex:
        out["tex"] = tex
    else:
        out["color"] = color or "#cccccc"
    return out


def P(boxes, at=(0.0, 0.0, 0.0), keys=None, shadow=False, tags=None):
    d = {"path": keys or [{"f": 0, "at": [round(float(v), 3) for v in at]}],
         "boxes": boxes, "shadow": shadow}
    if tags:
        d["tags"] = list(tags)
    return d


def glyph_line(text, cx, y, z, scale, color, *, f=0, to=None, gap=None):
    """Single-character worldMarks sprites so the square text canvas never clips."""
    n = len(text)
    g = gap if gap is not None else round(scale * 1.12, 3)
    out = []
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        x = cx + (i - (n - 1) / 2.0) * g
        m = {"at": [round(x, 3), round(y, 3), round(z, 3)],
             "text": ch, "color": color, "scale": scale, "from": f}
        if to is not None:
            m["to"] = to
        out.append(m)
    return out


# ---- physical board for the library door ---------------------------------
BOARD_AT = [-8.5, 2.125, 1.03]


def board_prop():
    boxes = [
        B(0, 0.0, 0.0, 2.2, 1.05, 0.06, "#6b4a2f"),
        B(0, 0.10, 0.04, 1.94, 0.85, 0.02, "#241a12"),
        B(0, 0.95, 0.03, 2.30, 0.12, 0.10, "#4b3220"),
        B(0, -0.02, 0.03, 2.30, 0.12, 0.10, "#4b3220"),
        B(-1.10, 0.0, 0.03, 0.12, 1.05, 0.10, "#4b3220"),
        B(1.10, 0.0, 0.03, 0.12, 1.05, 0.10, "#4b3220"),
    ]
    keys = [{"f": 0, "at": list(BOARD_AT), "facing": 0.0, "rot": [0, 0, 0]}]
    return P(boxes, keys=keys, shadow=False, tags=["library_board"])


def closed_board():
    return [board_prop()]


def closed_glyphs():
    return glyph_line("CLOSED", -8.5, 2.67, 1.15, 0.42, "#f5e6c8", f=0, to=9999, gap=0.30)


def open_board():
    return [board_prop()]


def open_glyphs():
    return glyph_line("OPEN", -8.5, 2.67, 1.15, 0.50, "#ffd84d", f=0, to=9999, gap=0.34)


CROWN_BOXES = [
    {"size": [0.54, 0.10, 0.54], "off": [0.0, 0.02, 0.0], "color": "#ffd84d"},
    {"size": [0.10, 0.20, 0.10], "off": [-0.22, 0.12, -0.22], "color": "#ffcf3d"},
    {"size": [0.10, 0.20, 0.10], "off": [0.22, 0.12, -0.22], "color": "#ffcf3d"},
    {"size": [0.10, 0.20, 0.10], "off": [-0.22, 0.12, 0.22], "color": "#ffcf3d"},
    {"size": [0.10, 0.20, 0.10], "off": [0.22, 0.12, 0.22], "color": "#ffcf3d"},
    {"size": [0.09, 0.09, 0.05], "off": [0.0, 0.07, 0.29], "color": "#e84b4b"},
]


def crown_bp(king_keys):
    """A gold crown locked to the King's exact key path (offset y+2.0)."""
    path = []
    for k in king_keys:
        path.append({"f": k["f"],
                     "at": [float(k["at"][0]), float(k["at"][1]) + 2.0, float(k["at"][2])],
                     "facing": float(k.get("facing", 0.0)), "rot": [0, 0, 0]})
    return {"path": path, "boxes": CROWN_BOXES, "shadow": False, "tags": ["crown"]}


def build_autokey(proj_dir: Path) -> None:
    from mcshort import core
    core.init(proj_dir.name)
    sb = ShotBuilder("server-lore", cast=CAST, default_set="market-day", slug=proj_dir.name)
    _orig_add_shot = sb.add_shot

    # Round 3 (owner): strip random particle bursts. Only deliberate story-beat sparks stay:
    # 01 sale sparkle, 02/18 apple landing, 03 cure flash, 24 potion splash + apple landing,
    # 26 cure sparks + celebration, 29 subscribe gold. Everything else (GREY/DUST/TEAL/MULTI) is noise.
    BURST_KEEP = {
        "01": {12}, "02": {36}, "03": {30}, "18": {51},
        "24": {63, 65}, "26": {65, 68, 88, 114}, "29": {53},
    }
    BURST_ALLOWED = {"#ffd84d", "#ffffff", "#fef3c7", "#e0f2fe",
                     "#c084fc", "#a855f7", "#f0abfc", "#e9d5ff"}

    def _add_shot(*args, **kwargs):
        # Idle by default: a tiny facing/root nudge must not spin up a walk cycle.
        for fspec in (kwargs.get("figs") or {}).values():
            for k in fspec.get("keys") or []:
                if isinstance(k, dict):
                    k.setdefault("gait", "idle")
        raw = kwargs.get("raw")
        if isinstance(raw, dict) and isinstance(raw.get("cam"), list):
            sid = args[0] if args else kwargs.get("sid")
            raw["cam"] = with_holds(sid, raw["cam"])
        if isinstance(raw, dict) and isinstance(raw.get("bursts"), list):
            sid = str(args[0] if args else kwargs.get("sid"))
            keep_f = BURST_KEEP.get(sid, set())
            raw["bursts"] = [
                b for b in raw["bursts"]
                if int(b.get("f", -1)) in keep_f
                and b.get("colors")
                and {str(c).lower() for c in b["colors"]} <= BURST_ALLOWED
            ]
        return _orig_add_shot(*args, **kwargs)

    sb.add_shot = _add_shot

    # ================================================================ 01 HOOK: Sam sells the last of it, then the cage
    sb.add_shot(
        "01",
        set_name="market-day",
        subject="sam",
        shot="three_quarter",
        card="Diamond stall: Sam sells his very last diamond; hard cut to the zombie locked behind the cage glass.",
        figs={
            "sam": actor([7.6, 0.0, -1.95], -14.0, tag="Sam"),
            "zombie": actor([1.25, 0.0, 1.55], -34.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": 0, "len": 20},
                {"kind": "reach", "f": 10, "len": 20, "target": [7.2, 1.15, -0.7]},
                {"kind": "nod", "f": 10, "n": 2},
                {"kind": "shrug", "f": 15, "len": 14},
                {"kind": "expr", "f": 35, "expr": "sad"},
                {"kind": "headDrop", "f": 35, "len": 16},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
                {"kind": "headDrop", "f": 50, "len": 12},
            ],
        },
        props=[held_prop("diamond", "diamond", "sam")],
        raw={
            "tags": ["_scene", "allow_overlap"],
            "held": {"sam": [{"f": 0, "item": "diamond"}, {"f": 14, "item": None}]},
            "items": [
                {"item": "diamond", "f": 0, "from": [x, 1.04, -0.45], "land": [x, 1.04, -0.45], "toss": 1, "spin": 0}
                for x in (6.6, 7.0, 7.4, 7.8, 8.2, 8.6, 9.0, 9.4)
            ] + [
                {"item": "diamond_block", "f": 0, "from": [6.45, 1.04, -0.6], "land": [6.45, 1.04, -0.6], "toss": 1, "spin": 0},
                {"item": "diamond_block", "f": 0, "from": [9.55, 1.04, -0.6], "land": [9.55, 1.04, -0.6], "toss": 1, "spin": 0},
                {"item": "diamond", "f": 10, "from": [7.6, 1.22, -2.1], "land": [7.45, 1.04, -0.85], "toss": 12, "arc": 0.5, "spin": 3},
            ],
            "bursts": [
                burst(12, [7.4, 1.08, -0.85], GOLDS, n=14, speed=0.8),
                burst(50, [1.25, 1.15, 1.55], GREYS, n=10, speed=0.6),
            ],
            "cam": [
                cam_key(0, [8.1, 1.55, 2.9], [7.6, 1.28, -1.9], 40),
                cam_key(50, [3.7, 1.65, 5.2], [1.25, 1.05, 1.56], 42, cut=True),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, 49),
            see_fig("zombie", 50, "end"),
        ]},
    )

    # ================================================================ 02 The golden apple goes in
    sb.add_shot(
        "02",
        set_name="market-day",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        card="Sam bought one golden apple and a strong cage; he tips the apple through the glass to Mr. Wren.",
        figs={
            "sam": actor([2.7, 0.0, 4.55], 148.0, tag="Sam"),
            "zombie": actor([1.55, 0.0, 2.6], 45.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": 17, "len": 20, "target": [2.25, 1.14, 3.85]},
                {"kind": "expr", "f": 42, "expr": "sad"},
                {"kind": "nod", "f": 47, "n": 2},
                {"kind": "headDrop", "f": 50, "len": 10},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "reach", "f": 28, "len": 18, "target": [1.55, 0.3, 2.75]},
                {"kind": "headDrop", "f": 47, "len": 16},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "tags": ["allow_overlap"],
            "held": {"sam": [{"f": 0, "item": "golden-apple"}, {"f": 30, "item": None}]},
            "items": [{"item": "golden_apple", "f": 28, "from": [2.1, 1.15, 3.5], "land": [1.55, 0.06, 2.75],
                       "toss": 14, "arc": 0.35, "spin": 2}],
            "bursts": [
                burst(36, [1.55, 0.18, 2.75], GOLDS, n=10, speed=0.6),
                burst(47, [1.1, 1.05, 3.1], DUST, n=10, speed=0.6),
            ],
            "cam": [cam_key(0, [-2.4, 1.85, 6.6], [2.13, 0.94, 3.59], 56)],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 03 Mr. Wren: the old librarian -> the zombie
    sb.add_shot(
        "03",
        set_name="market-day",
        cut=True,
        subject="group:librarian,zombie",
        shot="closeup",
        card="First the old human librarian Mr. Wren smiles with his book outside the OPEN library; white sparks flip him to the zombie clutching that same book behind the cage glass.",
        figs={
            "librarian": actor([-8.5, 0.0, 2.35], 0.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [-8.5, 0.0, 2.35], "facing": 0.0, "gait": "idle", "hidden": False},
                {"f": 31, "at": [-8.5, 0.0, 2.35], "facing": 0.0, "gait": "idle", "hidden": False},
                {"f": 32, "at": [-8.5, 0.0, 2.35], "facing": -25.0, "gait": "idle", "hidden": True},
            ]),
            "zombie": actor([1.3, 0.0, 1.95], -46.8, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.3, 0.0, 1.95], "facing": -70.0, "gait": "idle", "hidden": True},
                {"f": 31, "at": [1.3, 0.0, 1.95], "facing": -70.0, "gait": "idle", "hidden": True},
                {"f": 32, "at": [1.3, 0.0, 1.95], "facing": -46.8, "gait": "idle", "hidden": False},
            ]),
        },
        acts={
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "hold", "f": 0, "len": 9999, "side": "r", "item": "book"},
                {"kind": "wave", "f": 5, "len": 18, "side": "l"},
                {"kind": "nod", "f": 20, "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
                {"kind": "hold", "f": 0, "len": 9999, "side": "r", "item": "book"},
                {"kind": "lookUp", "f": 48, "len": 16},
                {"kind": "nod", "f": 56, "n": 2},
            ],
        },
        props=[held_prop("book-librarian", "book", "librarian"), held_prop("book", "book", "zombie")],
        raw={
            "blockProps": open_board(),
            "worldMarks": open_glyphs(),
            "held": {
                "librarian": [{"f": 0, "item": "book-librarian"}],
                "zombie": [{"f": 0, "item": "book"}],
            },
            "bursts": [
                burst(30, [-8.5, 1.25, 2.15], WHITES + GOLDS, n=16, speed=0.8),
                burst(50, [1.3, 1.25, 1.95], TEALS, n=10, speed=0.6),
            ],
            "cam": [
                cam_key(0, [-8.5, 1.72, 6.2], [-8.5, 1.72, 1.9], 44),
                cam_key(32, [3.75, 1.55, 4.25], [1.37, 0.98, 2.02], 42, cut=True),
            ],
        },
        compose={"open": False, "see": [
            see_fig("librarian", 0, 31),
            see_fig("zombie", 32, "end"),
        ]},
    )

    # ================================================================ 04 Sam keeps him safe inside that cage
    sb.add_shot(
        "04",
        set_name="market-day",
        cut=True,
        subject="two:sam,zombie",
        shot="wide",
        card="Sam walks out to stand guard in front of the cage, arms crossed, keeping Mr. Wren safe inside.",
        figs={
            "sam": actor([2.65, 0.0, 4.35], 12.0, tag="Sam", keys=[
                {"f": 0, "at": [2.65, 0.0, 4.35], "facing": 12.0, "gait": "walk"},
                {"f": 17, "at": [2.70, 0.0, 5.20], "facing": 12.0, "gait": "walk"},
                {"f": 20, "at": [2.72, 0.0, 5.24], "facing": 12.0, "gait": "idle"},
            ]),
            "zombie": actor([1.25, 0.0, 2.1], -4.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "determined"},
                {"kind": "armsCrossed", "f": 16, "len": 30},
                {"kind": "nod", "f": 17, "n": 2},
                {"kind": "expr", "f": 37, "expr": "worried"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
                {"kind": "reach", "f": 17, "len": 18, "target": [1.45, 1.2, 2.9]},
                {"kind": "headDrop", "f": 37, "len": 10},
            ],
        },
        raw={
            "bursts": [
                burst(17, [1.3, 1.1, 2.8], GREYS, n=8, speed=0.5),
                burst(37, [1.0, 0.1, 3.5], DUST, n=10, speed=0.5),
            ],
            "cam": [cam_key(0, [1.8, 1.05, 9.4], [2.2, 0.81, 3.91], 46)],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 05 The King points at the cage
    king05_keys = [
        {"f": 0, "at": [5.9, 0.0, 7.0], "facing": 136.0, "gait": "walk"},
        {"f": 14, "at": [5.1, 0.0, 6.25], "facing": 136.0, "gait": "walk"},
        {"f": 17, "at": [5.0, 0.0, 6.15], "facing": 136.0, "gait": "walk"},
        {"f": 20, "at": [5.0, 0.0, 6.15], "facing": 136.0, "gait": "idle"},
    ]
    sb.add_shot(
        "05",
        set_name="market-day",
        cut=True,
        subject="group:king,golem",
        shot="two_shot",
        card="The King arrives with his iron golem and points at the cage; the golem looms behind him.",
        figs={
            "king": actor([5.9, 0.0, 7.0], 136.0, tag="King", keys=king05_keys),
            "golem": actor([6.55, 0.0, 6.55], 136.0, tag="Golem"),
            "zombie": actor([1.4, 0.0, 2.05], 33.4, tag="Mr. Wren"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "talk", "f": 0, "len": 22},
                {"kind": "point", "f": 25, "len": 22, "target": [2.0, 1.35, 2.0]},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "nod", "f": 25, "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
            ],
        },
        raw={
            "tags": ["_scene"],
            "blockProps": [crown_bp(king05_keys)],
            "bursts": [
                burst(36, [1.4, 0.1, 3.1], DUST, n=10, speed=0.5),
                burst(36, [1.4, 1.2, 2.05], GREYS, n=8, speed=0.4),
            ],
            "cam": [
                cam_key(0, [2.8, 1.7, 4.4], [5.55, 1.2, 6.25], 60),
                cam_key(34, [-1.2, 1.72, 6.0], [1.4, 1.12, 2.05], 46, cut=True),
            ],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, 33),
            see_fig("golem", 0, 33),
            see_fig("zombie", 34, "end"),
        ]},
    )

    # ================================================================ 06 "Cure him in three days"
    king06_keys = [
        {"f": 0, "at": [5.35, 0.0, 6.55], "facing": 140.0, "gait": "idle"},
    ]
    sb.add_shot(
        "06",
        set_name="market-day",
        cut=True,
        subject="king",
        shot="closeup",
        card="Close on the King: Cure him in three days, the King said.",
        figs={
            "king": actor([5.35, 0.0, 6.55], 140.0, tag="King", keys=king06_keys),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "talk", "f": 0, "len": 30},
                {"kind": "nod", "f": 22, "n": 2},
                {"kind": "point", "f": 30, "len": 18, "target": [1.9, 1.35, 1.95]},
            ],
        },
        raw={
            "blockProps": [crown_bp(king06_keys)],
            "bursts": [burst(22, [4.4, 1.9, 5.2], GREYS, n=6, speed=0.4)],
            "cam": [cam_key(0, [3.45, 1.55, 4.45], [5.4, 1.3, 6.6], 52)],
        },
        compose={"open": False, "see": [see_fig("king", 0, "end")]},
    )

    # ================================================================ 07 The golem threat
    sb.add_shot(
        "07",
        set_name="market-day",
        cut=True,
        subject="golem",
        shot="wide",
        card="The iron golem raises both arms and smashes the ground twice: Or my iron golem will smash that zombie.",
        figs={
            "golem": actor([3.25, 0.0, 5.0], -32.2, tag="Golem"),
        },
        acts={
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "armsUp", "f": 0, "len": 35},
                {"kind": "golemSmash", "f": 35, "n": 2, "every": 22},
            ],
        },
        raw={
            "shake": [{"f": 35, "len": 10, "amp": 0.09}, {"f": 57, "len": 8, "amp": 0.07}],
            "bursts": [
                burst(35, [3.55, 0.12, 5.65], DUST, n=16, speed=0.8),
                burst(57, [3.55, 0.12, 5.65], DUST, n=14, speed=0.7),
                burst(35, [3.4, 1.1, 5.4], GREYS, n=10, speed=0.5),
            ],
            "cam": [cam_key(0, [4.95, 1.18, 7.7], [3.19, 1.28, 5.24], 54)],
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
        card="Sam holds his golden apple and promises he can do it, but he did not know how.",
        figs={
            "sam": actor([3.62, 0.0, 3.0], -23.1, tag="Sam"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "determined"},
                {"kind": "hold", "f": 0, "len": 9999, "side": "r", "item": "golden_apple"},
                {"kind": "lift", "f": 0, "len": 9999},
                {"kind": "nod", "f": 7, "n": 2},
                {"kind": "expr", "f": 39, "expr": "worried"},
                {"kind": "headShake", "f": 54, "len": 14, "n": 2},
                {"kind": "sigh", "f": 62, "len": 12},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple"}]},
            "bursts": [],
            "cam": [cam_key(0, [4.75, 1.55, 5.65], [3.72, 0.93, 3.02], 40)],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 09 Sam runs to the library and opens every book
    sam09_keys = [
        {"f": 0, "at": [-7.0, 0.0, 3.6], "facing": 146.0, "gait": "run"},
        {"f": 8, "at": [-7.8, 0.0, 2.4], "facing": 151.0, "gait": "run"},
        {"f": 16, "at": [-8.4, 0.0, 1.3], "facing": 162.0, "gait": "run"},
        {"f": 22, "at": [-8.55, 0.0, 0.85], "facing": 170.0, "gait": "run"},
        {"f": 27, "at": [-8.62, 0.0, 0.45], "facing": 160.0, "gait": "run"},
        {"f": 28, "at": [-8.65, 0.0, 0.45], "facing": 156.0, "gait": "run"},
        {"f": 34, "at": [-9.15, 0.0, -0.65], "facing": 154.0, "gait": "run"},
        {"f": 40, "at": [-9.85, 0.0, -2.1], "facing": 154.0, "gait": "run"},
        {"f": 43, "at": [-10.0, 0.0, -2.38], "facing": 180.0, "gait": "idle"},
    ]
    sb.add_shot(
        "09",
        set_name="market-dusk",
        cut=True,
        subject="sam",
        shot="wide",
        card="Sam sprints to the library, bursts inside, and pulls every book off the shelves.",
        figs={
            "sam": actor([-7.0, 0.0, 3.6], 146.0, tag="Sam", keys=sam09_keys),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookUp", "f": 22, "len": 16},
                {"kind": "reach", "f": 40, "len": 16, "target": [-10.0, 1.5, -2.95]},
                {"kind": "hold", "f": 42, "len": 9999, "side": "r", "item": "book"},
                {"kind": "expr", "f": 62, "expr": "sad"},
                {"kind": "headShake", "f": 62, "len": 6, "n": 2},
            ],
        },
        props=[held_prop("book", "book", "sam")],
        raw={
            "held": {"sam": [{"f": 42, "item": "book"}]},
            "items": [
                {"item": "book", "f": 40, "from": [-9.2, 1.45, -2.9], "land": [-9.2, 0.06, -1.7], "toss": 14, "arc": 0.5, "spin": 3},
                {"item": "book", "f": 41, "from": [-8.5, 1.5, -2.9], "land": [-8.8, 0.06, -1.2], "toss": 14, "arc": 0.55, "spin": 3},
                {"item": "book", "f": 49, "from": [-8.0, 1.05, -2.75], "land": [-8.0, 1.03, -2.55], "toss": 10, "arc": 0.3, "spin": 2},
                {"item": "book", "f": 50, "from": [-8.4, 1.05, -2.7], "land": [-8.35, 1.03, -2.42], "toss": 10, "arc": 0.3, "spin": 2},
                {"item": "book", "f": 62, "from": [-10.0, 1.5, -2.9], "land": [-10.4, 0.06, -1.5], "toss": 14, "arc": 0.55, "spin": 3},
            ],
            "bursts": [
                burst(40, [-9.2, 1.35, -2.85], GREYS, n=12, speed=0.7),
                burst(49, [-8.1, 1.05, -2.5], DUST, n=10, speed=0.6),
                burst(62, [-10.0, 1.35, -2.85], GREYS, n=12, speed=0.7),
                burst(62, [-10.3, 0.08, -1.6], DUST, n=10, speed=0.5),
            ],
            "cam": [
                cam_key(0, [-10.4, 1.7, -1.6], [-8.0, 1.05, 1.9], 54),
                cam_key(28, [-5.15, 2.0, -1.5], [-9.25, 1.05, -0.7], 82, cut=True),
                cam_key(41, [-5.2, 1.72, -1.9], [-8.95, 0.87, -2.05], 52, cut=True),
            ],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 10 He read every book, but found no cure
    sb.add_shot(
        "10",
        set_name="market-dusk",
        cut=True,
        subject="sam",
        shot="three_quarter",
        card="Sam reads every book he can grab, but he found no cure and drops the last one on the pile.",
        figs={
            "sam": actor([-6.5, 0.0, -2.2], -53.5, tag="Sam"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "hold", "f": 0, "len": 52, "side": "r", "item": "book"},
                {"kind": "tap", "f": 12, "len": 5, "n": 3, "every": 5, "side": "r", "target": [-6.15, 1.12, -1.92]},
                {"kind": "lookHands", "f": 33, "len": 22},
                {"kind": "headShake", "f": 43, "len": 16, "n": 2},
                {"kind": "headDrop", "f": 53, "len": 8},
                {"kind": "expr", "f": 53, "expr": "sad"},
            ],
        },
        props=[held_prop("book", "book", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "book"}, {"f": 53, "item": None}]},
            "items": [
                {"item": "book", "f": 53, "from": [-6.4, 1.1, -2.1], "land": [-7.7, 1.05, -2.5], "toss": 10, "arc": 0.4, "spin": 2},
                {"item": "book", "f": 0, "from": [-7.9, 1.03, -2.45], "land": [-7.9, 1.03, -2.45], "toss": 1, "spin": 0},
                {"item": "book", "f": 0, "from": [-8.35, 1.03, -2.55], "land": [-8.35, 1.03, -2.55], "toss": 1, "spin": 0},
                {"item": "book", "f": 0, "from": [-7.65, 1.03, -2.7], "land": [-7.65, 1.03, -2.7], "toss": 1, "spin": 0},
                {"item": "book", "f": 0, "from": [-7.4, 0.06, -1.9], "land": [-7.4, 0.06, -1.9], "toss": 1, "spin": 0},
                {"item": "book", "f": 0, "from": [-8.1, 0.06, -2.2], "land": [-8.1, 0.06, -2.2], "toss": 1, "spin": 0},
            ],
            "bursts": [
                burst(12, [-6.3, 1.1, -2.0], GREYS, n=8, speed=0.4),
                burst(43, [-6.4, 1.2, -2.0], GREYS, n=10, speed=0.5),
                burst(53, [-7.6, 1.15, -2.45], GREYS, n=12, speed=0.6),
                burst(53, [-7.7, 0.2, -2.2], DUST, n=8, speed=0.4),
            ],
            "cam": [cam_key(0, [-4.45, 1.8, -0.55], [-6.75, 0.95, -2.15], 54)],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 11 No page said how to cure a zombie
    sb.add_shot(
        "11",
        set_name="market-dusk",
        cut=True,
        subject="sam",
        shot="closeup",
        card="Sam turns page after page; no page said how to cure a zombie.",
        figs={
            "sam": actor([-7.0, 0.0, -1.9], 65.2, tag="Sam"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "hold", "f": 0, "len": 55, "side": "r", "item": "book"},
                {"kind": "tap", "f": 12, "len": 5, "n": 2, "every": 8, "side": "r", "target": [-7.45, 1.12, -1.6]},
                {"kind": "lookHands", "f": 16, "len": 22},
                {"kind": "expr", "f": 18, "expr": "worried"},
                {"kind": "headShake", "f": 33, "len": 18, "n": 2},
                {"kind": "headDrop", "f": 43, "len": 12},
            ],
        },
        props=[held_prop("book", "book", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "book"}]},
            "bursts": [
                burst(33, [-7.2, 1.1, -1.8], GREYS, n=10, speed=0.5),
                burst(43, [-7.0, 0.2, -1.9], DUST, n=8, speed=0.35),
            ],
            "cam": [cam_key(0, [-9.7, 1.55, -0.65], [-7.1, 0.94, -1.82], 48)],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 12 Sam walked out with no answer
    sb.add_shot(
        "12",
        set_name="market-dusk",
        cut=True,
        subject="sam",
        shot="wide",
        card="The library board reads CLOSED; Sam walks out with no answer.",
        figs={
            "sam": actor([-8.5, 0.0, 0.55], 0.0, tag="Sam", keys=[
                {"f": 0, "at": [-8.5, 0.0, 0.55], "facing": 0.0, "gait": "walk"},
                {"f": 28, "at": [-8.5, 0.0, 2.55], "facing": 0.0, "gait": "walk"},
                {"f": 30, "at": [-8.5, 0.0, 2.62], "facing": 0.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "sigh", "f": 12, "len": 16},
                {"kind": "headDrop", "f": 28, "len": 12},
            ],
        },
        raw={
            "blockProps": closed_board(),
            "worldMarks": closed_glyphs(),
            "bursts": [burst(12, [-8.5, 1.3, 1.0], GREYS, n=8, speed=0.4)],
            "cam": [cam_key(0, [-8.5, 1.68, 6.8], [-8.5, 1.48, 1.41], 46)],
        },
        compose={"open": False, "see": [see_fig("sam", 0, "end")]},
    )

    # ================================================================ 13 Someone was standing in the trees
    sb.add_shot(
        "13",
        set_name="market-dusk",
        cut=True,
        subject="group:sam,witch",
        shot="two_shot",
        card="Sam stops dead on the path, then turns: someone is standing in the trees at the edge of the fog.",
        figs={
            "sam": actor([-9.4, 0.0, 4.5], 12.8, tag="Sam", keys=[
                {"f": 0, "at": [-9.4, 0.0, 4.5], "facing": 12.8, "gait": "walk"},
                {"f": 16, "at": [-9.65, 0.0, 5.6], "facing": 12.8, "gait": "walk"},
                {"f": 18, "at": [-9.65, 0.0, 5.6], "facing": 12.8, "gait": "idle"},
                {"f": 24, "at": [-9.65, 0.0, 5.6], "facing": 65.0, "gait": "idle"},
            ]),
            "witch": actor([-13.9, 0.0, 7.6], -48.9, tag="Witch"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": 0, "len": 10},
                {"kind": "expr", "f": 23, "expr": "worried"},
                {"kind": "lookUp", "f": 24, "len": 10},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": 37, "n": 2},
                {"kind": "shrug", "f": 56, "len": 12},
            ],
        },
        raw={
            "tags": ["exit:witch@0-33"],
            "bursts": [
                burst(16, [-9.6, 0.08, 5.5], DUST, n=8, speed=0.4),
                burst(37, [-13.8, 0.15, 7.5], GREYS, n=14, speed=0.4),
                burst(44, [-13.5, 0.15, 7.3], GREYS, n=10, speed=0.35),
            ],
            "cam": [
                cam_key(0, [-6.2, 1.68, 9.8], [-9.54, 0.82, 5.07], 42),
                cam_key(34, [-10.0, 1.75, 11.0], [-14.12, 1.06, 7.41], 44, cut=True),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, 33),
            see_fig("witch", 34, "end"),
        ]},
    )

    # ================================================================ 14 A witch stepped out of the fog
    sb.add_shot(
        "14",
        set_name="market-night",
        cut=True,
        subject="witch",
        shot="wide",
        card="Fog curls across the grass as the witch steps straight out of it toward Sam.",
        figs={
            "witch": actor([-13.6, 0.0, 8.5], -116.6, tag="Witch", keys=[
                {"f": 0, "at": [-13.6, 0.0, 8.5], "facing": -116.6, "gait": "walk"},
                {"f": 40, "at": [-10.95, 0.0, 7.17], "facing": -116.6, "gait": "walk"},
                {"f": 42, "at": [-10.95, 0.0, 7.17], "facing": -116.6, "gait": "idle"},
            ]),
        },
        acts={
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": 12, "n": 2},
                {"kind": "nod", "f": 30, "n": 1},
            ],
        },
        raw={
            "bursts": [
                burst(0, [-13.6, 0.15, 8.5], GREYS, n=14, speed=0.35),
                burst(12, [-12.81, 0.15, 8.11], GREYS, n=12, speed=0.35),
                burst(28, [-11.74, 0.15, 7.57], GREYS, n=12, speed=0.35),
                burst(38, [-11.08, 0.15, 7.24], GREYS, n=12, speed=0.35),
            ],
            "cam": [cam_key(0, [-8.0, 1.68, 5.4], [-11.8, 1.0, 7.4], 42)],
        },
        compose={"open": False, "see": [see_fig("witch", 0, "end")]},
    )

    # ================================================================ 15 She gave him a splash potion of weakness
    sb.add_shot(
        "15",
        set_name="market-night",
        cut=True,
        subject="two:witch,sam",
        shot="two_shot",
        card="The witch presses a splash potion of weakness into Sam's hand.",
        figs={
            "sam": actor([-9.0, 0.0, 6.1], 58.0, tag="Sam"),
            "witch": actor([-10.6, 0.0, 7.1], -122.0, tag="Witch"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": 16, "len": 14, "target": [-9.76, 1.24, 6.56]},
                {"kind": "hold", "f": 28, "len": 9999, "side": "r", "item": "splash_potion"},
                {"kind": "lookHands", "f": 36, "len": 18},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "hold", "f": 0, "len": 9999, "side": "r", "item": "splash_potion"},
                {"kind": "patChest", "f": 0, "len": 16, "side": "r"},
                {"kind": "reach", "f": 16, "len": 18, "target": [-9.76, 1.24, 6.56]},
            ],
        },
        props=[
            held_prop("splash-potion-witch", "splash_potion", "witch"),
            held_prop("splash-potion", "splash_potion", "sam"),
        ],
        raw={
            "held": {
                "witch": [{"f": 0, "item": "splash-potion-witch"}, {"f": 28, "item": None}],
                "sam": [{"f": 0, "item": None}, {"f": 28, "item": "splash-potion"}],
            },
            "bursts": [],
            "cam": [cam_key(0, [-7.7, 1.5, 10.8], [-9.85, 1.02, 6.5], 60)],
        },
        compose={"open": False, "see": [
            see_fig("witch", 0, "end"),
            see_fig("sam", 0, "end"),
        ]},
    )

    # ================================================================ 16 Then she laughed and walked away
    sb.add_shot(
        "16",
        set_name="market-night",
        cut=True,
        subject="group:sam,witch",
        shot="three_quarter",
        card="The witch laughs and strolls off into the fog while Sam stares at the potion in his hand.",
        figs={
            "sam": actor([-9.0, 0.0, 6.1], -27.8, tag="Sam"),
            "witch": actor([-10.6, 0.0, 7.1], -60.0, tag="Witch", keys=[
                {"f": 0, "at": [-10.6, 0.0, 7.1], "facing": -60.0, "gait": "idle"},
                {"f": 4, "at": [-10.6, 0.0, 7.1], "facing": 80.0, "gait": "walk"},
                {"f": 34, "at": [-12.0, 0.0, 7.35], "facing": 80.0, "gait": "walk"},
                {"f": 38, "at": [-12.0, 0.0, 7.35], "facing": 80.0, "gait": "idle"},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookHands", "f": 2, "len": 18},
                {"kind": "expr", "f": 28, "expr": "sad"},
                {"kind": "headDrop", "f": 28, "len": 12},
            ],
            "witch": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": 13, "len": 12},
                {"kind": "headShake", "f": 13, "len": 14, "n": 2},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "bursts": [
                burst(4, [-10.9, 0.15, 7.2], GREYS, n=10, speed=0.35),
                burst(18, [-11.5, 0.15, 7.25], GREYS, n=10, speed=0.35),
                burst(34, [-12.1, 0.15, 7.35], GREYS, n=10, speed=0.35),
            ],
            "cam": [cam_key(0, [-6.0, 1.75, 11.8], [-10.37, 0.88, 6.7], 46)],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("witch", 0, "end"),
        ]},
    )

    # ================================================================ 17 Sam held it tight. It might hurt Mr. Wren.
    sb.add_shot(
        "17",
        set_name="market-night",
        cut=True,
        subject="group:sam",
        shot="two_shot",
        card="Sam holds the potion tight, then looks from it up to Mr. Wren in the cage; it might hurt him.",
        figs={
            "sam": actor([1.1, 0.0, 5.0], 180.0, tag="Sam"),
            "zombie": actor([1.1, 0.0, 2.45], 0.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "hold", "f": 0, "len": 9999, "side": "r", "item": "splash_potion"},
                {"kind": "patChest", "f": 7, "len": 18, "side": "r", "n": 1},
                {"kind": "headDrop", "f": 7, "len": 18},
                {"kind": "lookUp", "f": 31, "len": 16},
                {"kind": "expr", "f": 39, "expr": "sad"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
                {"kind": "headDrop", "f": 34, "len": 16},
                {"kind": "sigh", "f": 55, "len": 9},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "bursts": [
                burst(7, [1.1, 0.5, 4.5], DUST, n=6, speed=0.35),
                burst(55, [1.1, 1.3, 2.8], GREYS, n=8, speed=0.35),
            ],
            "cam": [
                cam_key(0, [6.3, 1.75, 5.2], [1.15, 0.92, 3.75], 60),
                cam_key(7, [3.4, 1.5, 4.0], [1.55, 1.25, 4.65], 40, cut=True),
                cam_key(28, [5.8, 1.62, 6.5], [1.25, 0.97, 4.0], 60, cut=True),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, 6),
            see_fig("zombie", 28, "end"),
            see_point("hand", [1.38, 1.32, 4.60], 7, 27),
        ]},
    )

    # ================================================================ 18 Day one. Mr. Wren groaned in the cage.
    sb.add_shot(
        "18",
        set_name="market-dawn",
        cut=True,
        subject="two:sam,zombie",
        shot="three_quarter",
        card="Day one: Sam offers a golden apple through the hatch; Mr. Wren groans and knocks it away, then slumps.",
        figs={
            "sam": actor([2.25, 0.0, 4.35], 135.0, tag="Sam"),
            "zombie": actor([1.55, 0.0, 2.5], 0.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "hold", "f": 0, "len": 35, "side": "r", "item": "golden_apple"},
                {"kind": "reach", "f": 7, "len": 24, "target": [1.55, 1.42, 3.7]},
                {"kind": "doubleTake", "f": 35, "len": 12},
                {"kind": "expr", "f": 35, "expr": "sad"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "knock", "f": 34, "len": 12, "n": 2, "target": [1.55, 1.4, 3.7]},
                {"kind": "sigh", "f": 35, "len": 12},
                {"kind": "pose", "f": 42, "len": 9999, "ein": 8, "joints": DROOP},
            ],
        },
        props=[held_prop("golden-apple", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple"}, {"f": 35, "item": None}]},
            "items": [{"item": "golden_apple", "f": 35, "from": [1.55, 1.42, 3.65], "land": [0.75, 0.06, 4.75],
                       "toss": 16, "arc": 0.7, "spin": 4}],
            "bursts": [
                burst(34, [1.55, 1.4, 3.7], DUST, n=10, speed=0.5),
                burst(35, [1.55, 1.2, 2.8], GREYS, n=8, speed=0.35),
                burst(51, [0.75, 0.14, 4.75], GOLDS, n=10, speed=0.6),
                burst(51, [0.75, 0.06, 4.75], DUST, n=8, speed=0.4),
            ],
            "cam": [cam_key(0, [0.1, 1.0, 6.6], [1.95, 1.0, 3.5], 64)],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 19 Day two. Sam sat beside him with a lantern.
    sb.add_shot(
        "19",
        set_name="market-dawn",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        card="Day two: Sam sits outside the cage with a lantern, then turns his head to look at Mr. Wren inside.",
        figs={
            "sam": actor([3.55, 0.0, 2.9], 0.0, tag="Sam"),
            "zombie": actor([1.55, 0.0, 2.45], -77.3, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "pose", "f": 0, "len": 9999, "joints": {"r_arm": [-0.65, 0.25, 0.15], "r_elbow": -0.85}},
                {"kind": "pose", "f": 26, "len": 30, "ein": 8, "eout": 8, "joints": {"head": [0.95, 0.12]}},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
                {"kind": "sigh", "f": 18, "len": 24},
            ],
        },
        props=[held_prop("lantern", "lantern", "sam", scale=1.7)],
        raw={
            "held": {"sam": [{"f": 0, "item": "lantern"}]},
            "bursts": [
                burst(18, [1.55, 1.2, 2.5], GREYS, n=8, speed=0.35),
                burst(40, [2.9, 1.1, 2.75], GOLDS, n=12, speed=0.5),
            ],
            "cam": [cam_key(0, [2.95, 1.45, 8.1], [2.78, 1.0, 2.65], 58)],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 20 Day three. The King came back with the golem.
    king20_keys = [
        {"f": 0, "at": [6.8, 0.0, 6.2], "facing": 122.7, "gait": "walk"},
        {"f": 20, "at": [5.4, 0.0, 5.3], "facing": 122.7, "gait": "walk"},
        {"f": 22, "at": [5.4, 0.0, 5.3], "facing": 122.7, "gait": "idle"},
    ]
    golem20_keys = [
        {"f": 0, "at": [7.5, 0.0, 6.8], "facing": 123.6, "gait": "walk"},
        {"f": 20, "at": [6.0, 0.0, 5.95], "facing": 123.6, "gait": "walk"},
        {"f": 22, "at": [6.0, 0.0, 5.95], "facing": 123.6, "gait": "idle"},
    ]
    sb.add_shot(
        "20",
        set_name="market-dawn",
        cut=True,
        subject="group:king,golem",
        shot="wide",
        card="Day three: the King marches back with the iron golem; the golem stomps, and inside the cage Mr. Wren cowers.",
        figs={
            "king": actor([6.8, 0.0, 6.2], 122.7, tag="King", keys=king20_keys),
            "golem": actor([7.5, 0.0, 6.8], 123.6, tag="Golem", keys=golem20_keys),
            "zombie": actor([1.35, 0.0, 2.2], -20.0, tag="Mr. Wren"),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "talk", "f": 4, "len": 16},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "stomp", "f": 26, "len": 16},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "crouch", "f": 38, "len": 24},
                {"kind": "headDrop", "f": 48, "len": 14},
            ],
        },
        raw={
            "blockProps": [crown_bp(king20_keys)],
            "shake": [{"f": 26, "len": 8, "amp": 0.07}],
            "bursts": [
                burst(26, [6.0, 0.1, 5.95], DUST, n=16, speed=0.7),
                burst(38, [1.35, 0.1, 2.9], DUST, n=10, speed=0.4),
                burst(44, [1.35, 0.1, 2.8], DUST, n=10, speed=0.4),
                burst(38, [1.35, 1.1, 2.2], GREYS, n=8, speed=0.35),
            ],
            "cam": [
                cam_key(0, [3.2, 1.45, 9.8], [6.8, 1.3, 5.6], 62),
                cam_key(20, [5.3, 0.68, 3.3], [5.75, 1.4, 5.9], 62, cut=True),
                cam_key(36, [-1.3, 1.35, 5.6], [1.35, 1.0, 2.2], 44, cut=True),
            ],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, 19),
            see_fig("golem", 0, 35),
            see_fig("zombie", 36, "end"),
        ]},
    )

    # ================================================================ 21 Time is up, said the King. Smash the zombie.
    king21_keys = [
        {"f": 0, "at": [4.6, 0.0, 5.7], "facing": 139.0, "gait": "idle"},
    ]
    sb.add_shot(
        "21",
        set_name="market-dawn",
        cut=True,
        subject="king",
        shot="closeup",
        card="Close on the King: Time is up. Smash the zombie.",
        figs={
            "king": actor([4.6, 0.0, 5.7], 139.0, tag="King", keys=king21_keys),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "talk", "f": 0, "len": 30},
                {"kind": "point", "f": 41, "len": 22, "target": [1.5, 1.35, 2.0]},
                {"kind": "nod", "f": 51, "n": 2},
            ],
        },
        raw={
            "blockProps": [crown_bp(king21_keys)],
            "bursts": [burst(41, [4.4, 1.9, 5.3], GREYS, n=8, speed=0.4)],
            "cam": [cam_key(0, [1.8, 1.6, 4.6], [4.48, 1.65, 5.43], 42)],
        },
        compose={"open": False, "see": [see_fig("king", 0, "end")]},
    )

    # ================================================================ 22 The golem stepped forward, shadow on the cage
    sb.add_shot(
        "22",
        set_name="market-dawn",
        cut=True,
        subject="golem",
        shot="wide",
        card="The golem stomps forward step by heavy step; inside the cage, Mr. Wren curls up under its shadow.",
        figs={
            "golem": actor([5.6, 0.0, 2.9], 107.7, tag="Golem", keys=[
                {"f": 0, "at": [5.6, 0.0, 2.9], "facing": 107.7, "gait": "idle"},
                {"f": 4, "at": [5.6, 0.0, 2.9], "facing": 107.7, "gait": "idle"},
                {"f": 6, "at": [5.58, 0.0, 2.895], "facing": 107.7, "gait": "walk"},
                {"f": 30, "at": [4.35, 0.0, 2.5], "facing": 107.7, "gait": "walk"},
                {"f": 32, "at": [4.35, 0.0, 2.5], "facing": 107.7, "gait": "idle"},
            ]),
            "zombie": actor([1.3, 0.0, 2.0], -17.4, tag="Mr. Wren"),
        },
        acts={
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "stomp", "f": 16, "len": 20},
                {"kind": "stomp", "f": 34, "len": 20},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "crouch", "f": 46, "len": 24},
                {"kind": "headDrop", "f": 62, "len": 14},
            ],
        },
        raw={
            "tags": ["_scene"],
            "shake": [{"f": 16, "len": 8, "amp": 0.06}, {"f": 34, "len": 6, "amp": 0.05}],
            "bursts": [
                burst(16, [5.1, 0.1, 2.72], DUST, n=12, speed=0.7),
                burst(34, [4.5, 0.1, 2.55], DUST, n=16, speed=0.8),
                burst(43, [1.3, 0.1, 2.9], DUST, n=14, speed=0.5),
                burst(43, [1.3, 1.1, 2.0], GREYS, n=10, speed=0.4),
                burst(52, [1.3, 0.08, 2.2], DUST, n=12, speed=0.4),
                burst(67, [1.3, 1.0, 2.0], GREYS, n=8, speed=0.35),
            ],
            "cam": [
                cam_key(0, [3.4, 1.4, 6.8], [4.95, 1.25, 2.64], 58),
                cam_key(40, [2.8, 1.65, 6.8], [1.9, 1.15, 2.4], 44, cut=True),
            ],
        },
        compose={"open": False, "see": [
            see_fig("golem", 0, 39),
            see_fig("zombie", 40, "end"),
        ]},
    )

    # ================================================================ 23 Sam closed his fist around the weakness potion
    sam23_keys = [
        {"f": 0, "at": [3.72, 0.0, 4.5], "facing": -22.0, "gait": "walk"},
        {"f": 16, "at": [4.1, 0.0, 5.3], "facing": -22.0, "gait": "walk"},
        {"f": 20, "at": [4.22, 0.0, 5.55], "facing": -22.0, "gait": "idle"},
        {"f": 58, "at": [4.22, 0.0, 5.55], "facing": -22.0, "gait": "idle"},
    ]
    sb.add_shot(
        "23",
        set_name="market-dawn",
        cut=True,
        subject="group:sam,zombie,golem",
        shot="three_quarter",
        card="One locked camera: the golem points at caged Mr. Wren; Sam steps in holding the weakness potion, looks at it, closes his fist, then looks up at the golem.",
        figs={
            "sam": actor([4.25, 0.0, 5.6], 155.2, tag="Sam", keys=sam23_keys),
            "golem": actor([4.35, 0.0, 2.5], 101.5, tag="Golem"),
            "zombie": actor([1.45, 0.0, 2.25], -70.3, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "hold", "f": 0, "len": 9999, "side": "r", "item": "splash_potion"},
                {"kind": "patChest", "f": 2, "len": 14, "side": "r", "n": 1},
                {"kind": "expr", "f": 18, "expr": "determined"},
                {"kind": "nod", "f": 26, "n": 1},
                {"kind": "lookUp", "f": 34, "len": 18},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "point", "f": 8, "len": 40, "target": [1.45, 1.25, 2.25]},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion"}]},
            "bursts": [],
            "cam": [cam_key(0, [5.4, 1.7, 8.8], [3.35, 1.2, 2.6], 58)],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("golem", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 24 He ran for the cage, tripped, everything flew out
    sam24_keys = [
        {"f": 0, "at": [3.55, 0.0, 3.0], "facing": -122.0, "gait": "idle"},
        {"f": 3, "at": [3.55, 0.0, 3.0], "facing": 0.0, "gait": "idle"},
        {"f": 5, "at": [3.55, 0.0, 3.55], "facing": 0.0, "gait": "run"},
        {"f": 9, "at": [3.52, 0.0, 4.35], "facing": 0.0, "gait": "run"},
        {"f": 11, "at": [3.38, 0.0, 4.62], "facing": 60.0, "gait": "run"},
        {"f": 14, "at": [3.24, 0.0, 4.74], "facing": 86.0, "gait": "run"},
        {"f": 20, "at": [3.10, 0.0, 4.79], "facing": 90.0, "gait": "run"},
        {"f": 24, "at": [3.02, 0.0, 4.79], "facing": 90.0, "gait": "run"},
        {"f": 28, "at": [2.98, 0.0, 4.79], "facing": 90.0, "gait": "run"},
        {"f": 36, "at": [2.98, 0.18, 4.79], "facing": 90.0, "gait": "idle"},
        {"f": 89, "at": [2.98, 0.18, 4.79], "facing": 90.0, "gait": "idle"},
    ]
    POTION = ["#c084fc", "#a855f7", "#f0abfc", "#e9d5ff", "#ffffff"]
    sb.add_shot(
        "24",
        set_name="market-dawn",
        cut=True,
        subject="group:sam,zombie,golem",
        shot="wide",
        card="Sam sprints for the cage, trips at the hatch, and the potion and golden apple fly out of his grip — the potion splashes right on Mr. Wren while the golem watches.",
        figs={
            "sam": actor([3.55, 0.0, 3.0], -122.0, tag="Sam", keys=sam24_keys),
            "zombie": actor([1.55, 0.0, 2.5], -3.0, tag="Mr. Wren"),
            "golem": actor([4.35, 0.0, 2.5], 52.0, tag="Golem"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "determined"},
                {"kind": "trip", "f": 28, "len": 9999},
                {"kind": "expr", "f": 43, "expr": "shock"},
                {"kind": "expr", "f": 72, "expr": "sad"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
                {"kind": "lookUp", "f": 44, "len": 10},
                {"kind": "expr", "f": 63, "expr": "shock"},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "point", "f": 6, "len": 30, "target": [2.0, 0.6, 4.78]},
                {"kind": "expr", "f": 63, "expr": "shock"},
            ],
        },
        props=[held_prop("splash-potion", "splash_potion", "sam")],
        raw={
            "tags": ["airborne:sam@28-77"],
            "held": {"sam": [{"f": 0, "item": "splash-potion"}, {"f": 43, "item": None}]},
            "items": [
                {"item": "splash_potion", "f": 43, "from": [1.5, 0.55, 4.55], "land": [1.55, 1.2, 3.0],
                 "toss": 15, "arc": 0.35, "spin": 4,
                 "pickup": {"f": 58, "by": "zombie", "len": 5, "height": 1.25}},
                {"item": "golden_apple", "f": 43, "from": [1.55, 0.6, 4.55], "land": [1.55, 1.25, 3.05],
                 "toss": 17, "arc": 0.9, "spin": 5,
                 "pickup": {"f": 60, "by": "zombie", "len": 5, "height": 1.35}},
            ],
            "shake": [{"f": 28, "len": 6, "amp": 0.05}],
            "bursts": [
                burst(63, [1.55, 1.18, 2.76], POTION, n=18, speed=0.85),
                burst(65, [1.55, 1.32, 2.78], GOLDS, n=12, speed=0.6),
            ],
            "cam": [
                cam_key(0, [3.15, 2.0, 12.6], [2.15, 1.0, 3.0], 62),
                cam_key(43, [0.95, 1.35, 6.4], [1.55, 1.0, 2.65], 40, cut=True),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, 42),
            see_fig("golem", 0, 42),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ================================================================ 25 Mr. Wren shook, and nothing happened
    sb.add_shot(
        "25",
        set_name="market-dawn",
        cut=True,
        subject="zombie",
        shot="closeup",
        card="Mr. Wren shakes behind the glass, waiting for the potion to work — and nothing happens.",
        figs={
            "zombie": actor([1.7, 0.0, 2.15], -30.2, tag="Mr. Wren"),
        },
        acts={
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
                {"kind": "twitch", "f": 18, "len": 24},
                {"kind": "headShake", "f": 31, "len": 18, "n": 2},
                {"kind": "sigh", "f": 40, "len": 12},
                {"kind": "expr", "f": 40, "expr": "sad"},
            ],
        },
        raw={
            "bursts": [burst(18, [1.7, 1.2, 2.15], GREYS, n=8, speed=0.3)],
            "cam": [cam_key(0, [3.3, 1.65, 4.9], [1.7, 0.98, 2.15], 44)],
        },
        compose={"open": False, "see": [see_fig("zombie", 0, "end")]},
    )

    # ================================================================ 26 White sparks: Mr. Wren is cured — Sam jumps up cheering
    sb.add_shot(
        "26",
        set_name="market-cured",
        cut=True,
        subject="group:sam,zombie,librarian",
        shot="wide",
        card="Sam sits slumped by the hatch. Then he hears it, looks up — white sparks! The zombie is gone, the old librarian is back with his book, and Sam springs up cheering and pumping his fists.",
        figs={
            "sam": actor([2.12, 0.0, 4.6], 0.0, tag="Sam"),
            "zombie": actor([1.6, 0.0, 2.45], -58.8, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.6, 0.0, 2.45], "facing": -58.8, "gait": "idle", "hidden": False},
                {"f": 64, "at": [1.6, 0.0, 2.45], "facing": -85.0, "gait": "idle", "hidden": False},
                {"f": 65, "at": [1.6, 0.0, 2.45], "facing": -85.0, "gait": "idle", "hidden": True},
            ]),
            "librarian": actor([1.6, 0.0, 2.45], -58.8, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.6, 0.0, 2.45], "facing": -58.8, "gait": "idle", "hidden": True},
                {"f": 64, "at": [1.6, 0.0, 2.45], "facing": -58.8, "gait": "idle", "hidden": True},
                {"f": 65, "at": [1.6, 0.0, 2.45], "facing": -58.8, "gait": "idle", "hidden": False},
                {"f": 69, "at": [1.6, 0.0, 2.45], "facing": 10.0, "gait": "idle", "hidden": False},
                {"f": 143, "at": [1.6, 0.0, 2.45], "facing": 10.0, "gait": "idle", "hidden": False},
            ]),
            "golem": actor([3.9, 0.0, 1.6], 70.7, tag="Golem"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "sit", "f": 0, "len": 52, "eout": 8},
                {"kind": "pose", "f": 0, "len": 44, "ein": 6, "eout": 8, "joints": {"head": [0.0, 0.45]}},
                {"kind": "lookUp", "f": 44, "len": 12},
                {"kind": "expr", "f": 65, "expr": "shock"},
                {"kind": "expr", "f": 74, "expr": "happy"},
                {"kind": "panicJump", "f": 88, "len": 14, "hop": 0.4},
                {"kind": "pump", "f": 102, "len": 36, "every": 11, "n": 3},
                {"kind": "panicJump", "f": 114, "len": 16, "hop": 0.42},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 9999, "ein": 8, "joints": DROOP},
                {"kind": "lookUp", "f": 44, "len": 14},
                {"kind": "twitch", "f": 52, "len": 10},
            ],
            "librarian": [
                {"kind": "expr", "f": 65, "expr": "happy"},
                {"kind": "hold", "f": 65, "len": 9999, "side": "r", "item": "book"},
                {"kind": "wave", "f": 78, "len": 14, "side": "l"},
                {"kind": "nod", "f": 98, "n": 2},
                {"kind": "wave", "f": 122, "len": 16, "side": "l"},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "pose", "f": 14, "len": 9999, "ein": 22, "joints": {
                    "r_arm": [-2.3, 0.12, -0.08], "r_elbow": -0.35,
                    "l_arm": [-0.2, 0.0, 0.1], "l_elbow": -0.15,
                    "head": [0.05, 0.12]}},
            ],
        },
        props=[held_prop("book", "book", "librarian")],
        sub_shots=[
            {"shot": "two_shot", "subject": "two:sam,librarian", "start": 0, "end": 64,
             "azimuth": -10, "elevation": 8, "fov": 55, "blend": 0},
            {"shot": "wide", "move": "cut", "subject": "group:sam,librarian,golem", "start": 64, "end": "end",
             "azimuth": 4, "elevation": 10, "fov": 60},
        ],
        raw={
            "tags": ["allow_overlap"],
            "held": {"librarian": [{"f": 65, "item": "book"}]},
            "bursts": [
                burst(65, [1.6, 1.2, 2.45], WHITES + GOLDS, n=20, speed=0.95),
                burst(68, [1.6, 1.3, 2.45], GOLDS, n=14, speed=0.8),
                burst(88, [2.12, 2.25, 4.6], GOLDS, n=10, speed=0.6),
                burst(114, [2.12, 2.35, 4.6], GOLDS, n=10, speed=0.6),
            ],
            "cam": [
                cam_key(0, [1.5, 1.72, 8.9], [2.42, 1.15, 2.95], 58),
                cam_key(60, [1.65, 1.5, 7.6], [2.42, 1.05, 2.95], 56, ease="inOut"),
                cam_key(64, [0.5, 2.0, 10.8], [2.1, 1.05, 2.9], 60, cut=True),
                cam_key(143, [0.7, 1.78, 9.3], [2.2, 1.08, 3.15], 54, ease="inOut"),
            ],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, 64),
            see_fig("librarian", 65, "end"),
            see_fig("golem", 0, "end"),
        ]},
    )

    # ================================================================ 27 The King stared. The golem looked at its master.
    king27_keys = [
        {"f": 0, "at": [5.5, 0.0, 4.3], "facing": 149.4, "gait": "idle"},
        {"f": 48, "at": [5.5, 0.0, 4.3], "facing": 149.4, "gait": "idle"},
        {"f": 56, "at": [5.5, 0.0, 4.3], "facing": -51.5, "gait": "idle"},
        {"f": 65, "at": [5.5, 0.0, 4.3], "facing": -51.5, "gait": "idle"},
    ]
    golem27_keys = [
        {"f": 0, "at": [3.9, 0.0, 1.6], "facing": 70.7, "gait": "idle"},
        {"f": 48, "at": [3.9, 0.0, 1.6], "facing": 70.7, "gait": "idle"},
        {"f": 54, "at": [3.9, 0.0, 1.6], "facing": 10.0, "gait": "idle"},
        {"f": 60, "at": [3.9, 0.0, 1.6], "facing": -48.4, "gait": "idle"},
        {"f": 65, "at": [3.9, 0.0, 1.6], "facing": -48.4, "gait": "idle"},
    ]
    RAISED27 = {"r_arm": [-2.3, 0.12, -0.08], "r_elbow": -0.35,
                "l_arm": [-0.2, 0.0, 0.1], "l_elbow": -0.15,
                "head": [0.05, 0.12]}
    sb.add_shot(
        "27",
        set_name="market-cured",
        cut=True,
        subject="group:king,golem",
        shot="two_shot",
        card="The King stares, shaking his head. The golem lowers its arm, looks down, then turns its head to its master; both turn away.",
        figs={
            "king": actor([5.5, 0.0, 4.3], 149.4, tag="King", keys=king27_keys),
            "golem": actor([3.9, 0.0, 1.6], 70.7, tag="Golem", keys=golem27_keys),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "headShake", "f": 12, "len": 18, "n": 2},
                {"kind": "expr", "f": 30, "expr": "sad"},
                {"kind": "sigh", "f": 34, "len": 18},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 0, "len": 4, "ein": 2, "eout": 10, "joints": RAISED27},
                {"kind": "headDrop", "f": 14, "len": 12},
                {"kind": "pose", "f": 34, "len": 16, "ein": 8, "eout": 8, "joints": {"head": [-1.2, -0.05]}},
            ],
        },
        raw={
            "blockProps": [crown_bp(king27_keys)],
            "bursts": [
                burst(4, [3.9, 1.7, 1.9], GREYS, n=8, speed=0.35),
                burst(34, [5.2, 1.7, 4.2], GREYS, n=10, speed=0.4),
                burst(56, [4.8, 0.1, 4.2], DUST, n=10, speed=0.4),
            ],
            "cam": [cam_key(0, [-1.5, 1.75, 6.5], [4.7, 1.3, 2.8], 60)],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, "end"),
            see_fig("golem", 0, "end"),
        ]},
    )

    # ================================================================ 28 The King turned, and his golem followed him away
    king28_keys = [
        {"f": 0, "at": [5.5, 0.0, 4.3], "facing": -51.5, "gait": "idle"},
        {"f": 6, "at": [5.5, 0.0, 4.3], "facing": -51.5, "gait": "walk"},
        {"f": 70, "at": [7.53, 0.0, 5.92], "facing": -51.5, "gait": "walk"},
        {"f": 71, "at": [7.53, 0.0, 5.92], "facing": -51.5, "gait": "idle"},
    ]
    golem28_keys = [
        {"f": 0, "at": [3.9, 0.0, 1.6], "facing": -50.3, "gait": "idle"},
        {"f": 16, "at": [3.9, 0.0, 1.6], "facing": -50.3, "gait": "idle"},
        {"f": 18, "at": [3.9, 0.0, 1.6], "facing": -50.3, "gait": "walk"},
        {"f": 71, "at": [7.0, 0.0, 4.17], "facing": -50.3, "gait": "walk"},
    ]
    sb.add_shot(
        "28",
        set_name="market-cured",
        cut=True,
        subject="group:king,golem",
        shot="wide",
        card="The King turns his back and marches away; the golem glances back at the cage, then follows him out of the plaza.",
        figs={
            "king": actor([5.5, 0.0, 4.3], -51.5, tag="King", keys=king28_keys),
            "golem": actor([3.9, 0.0, 1.6], -50.3, tag="Golem", keys=golem28_keys),
        },
        acts={
            "king": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": 24, "len": 30},
                {"kind": "sigh", "f": 40, "len": 20},
            ],
            "golem": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": 4, "len": 14, "ein": 8, "eout": 8, "joints": {"head": [1.15, 0.05]}},
            ],
        },
        raw={
            "blockProps": [crown_bp(king28_keys)],
            "bursts": [
                burst(24, [5.95, 0.08, 4.66], DUST, n=10, speed=0.45),
                burst(40, [4.72, 0.08, 2.25], DUST, n=12, speed=0.5),
                burst(56, [5.54, 0.08, 2.93], DUST, n=10, speed=0.45),
            ],
            "cam": [
                cam_key(0, [6.6, 1.7, 9.6], [4.6, 1.25, 3.4], 54),
                cam_key(70, [6.6, 1.7, 9.6], [7.6, 1.25, 5.4], 54, ease="linear"),
            ],
        },
        compose={"open": False, "see": [
            see_fig("king", 0, "end"),
            see_fig("golem", 0, "end"),
        ]},
    )

    # ================================================================ 29 PAYOFF: OPEN library, Sam & Mr. Wren wave
    sb.add_shot(
        "29",
        set_name="market-cured",
        cut=True,
        subject="group:sam,librarian",
        shot="wide",
        card="Payoff: the library board reads a gold OPEN; cured Mr. Wren stands beside Sam and both wave — Subscribe if you'd share everything for a friend.",
        figs={
            "sam": actor([-7.4, 0.0, 3.3], 9.3, tag="Sam"),
            "librarian": actor([-9.5, 0.0, 2.9], -11.5, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": 2, "len": 24},
                {"kind": "wave", "f": 6, "len": 22},
                {"kind": "thumbsUp", "f": 53, "len": 18},
            ],
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": 21, "n": 2},
                {"kind": "wave", "f": 53, "len": 20},
            ],
        },
        raw={
            "blockProps": open_board(),
            "worldMarks": open_glyphs(),
            "bursts": [
                burst(53, [-8.5, 2.7, 1.4], GOLDS, n=12, speed=0.7),
            ],
            "cam": [cam_key(0, [-8.4, 1.85, 9.3], [-8.25, 1.55, 2.45], 56)],
        },
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("librarian", 0, "end"),
        ]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
