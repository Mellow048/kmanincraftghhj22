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


def build_autokey(proj_dir: Path) -> None:
    from mcshort import core
    core.init(proj_dir.name)
    sb = ShotBuilder("server-lore", cast=CAST, default_set="market-day", slug=proj_dir.name)
    _orig_add_shot = sb.add_shot

    def _add_shot(*args, **kwargs):
        raw = kwargs.get("raw")
        if isinstance(raw, dict) and isinstance(raw.get("cam"), list):
            sid = args[0] if args else kwargs.get("sid")
            raw["cam"] = with_holds(sid, raw["cam"])
        return _orig_add_shot(*args, **kwargs)

    sb.add_shot = _add_shot

    # ---------------------------------------------------------------- 01 HOOK: Sam sold every diamond for one golden apple
    sb.add_shot(
        "01",
        set_name="market-day",
        subject="sam",
        shot="three_quarter",
        figs={
            "sam": actor([7.7, 0.0, -3.1], 0.0, tag="Sam"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "reach", "f": "@golden", "len": 22, "target": [7.62, 1.32, -1.5]},
                {"kind": "nod", "f": "@apple", "n": 2},
            ],
        },
        props=[held_prop("golden-apple-sam", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple-sam"}]},
            "items": [
                {"item": "diamond", "f": 0, "from": [x, 1.0, -0.5], "land": [x, 1.0, -0.5], "toss": 1, "spin": 0}
                for x in (6.7, 7.15, 7.6, 8.05, 8.5)
            ],
            "bursts": [burst("@golden", [7.45, 1.25, -1.3], GOLDS, n=14, speed=0.8)],
            "cam": [
                cam_key(0, [7.78, 1.85, 3.1], [7.62, 1.32, -1.6], 46),
                cam_key("@apple", [7.7, 1.74, 2.45], [7.62, 1.32, -1.6], 45),
                cam_key("end", [7.45, 1.69, 2.35], [7.58, 1.3, -1.6], 43),
            ],
        },
        sub_shots=[
            sub("three_quarter", "sam", 0, "end", -8, 8, 46),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_point("apple", [7.5, 1.28, -2.5], "@golden", "end"),
        ]},
    )

    # ---------------------------------------------------------------- 02 HOOK: and he did it for a zombie
    sb.add_shot(
        "02",
        set_name="market-day",
        cut=True,
        subject="two:zombie,sam",
        shot="two_shot",
        figs={
            "zombie": actor([1.5, 0.0, 1.65], -70.0, tag="Zombie", keys=[
                {"f": 0, "at": [1.5, 0.0, 1.65], "facing": -70.0},
                {"f": "@zombie", "at": [1.2, 0.0, 1.5], "facing": -88.0},
            ]),
            "sam": actor([3.45, 0.0, 1.6], 92.0, tag="Sam"),
        },
        acts={
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@a", "len": 18, "target": [2.35, 1.35, 1.56]},
                {"kind": "nod", "f": "@zombie", "n": 2},
            ],
        },
        props=[held_prop("golden-apple-sam", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple-sam"}]},
            "cam": [
                cam_key(0, [2.4, 2.12, 9.2], [1.8, 1.25, 1.6], 58),
                cam_key("@zombie", [2.3, 1.98, 8.4], [1.8, 1.25, 1.6], 57),
                cam_key("end", [2.28, 1.96, 8.2], [1.8, 1.25, 1.6], 57),
            ],
        },
        sub_shots=[
            sub("two_shot", "two:zombie,sam", 0, "end", 0, 8, 50),
        ],
        compose={"open": False, "see": [
            see_fig("zombie", 0, "end"),
            see_fig("sam", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 03 WHO: Mr. Wren the server librarian
    sb.add_shot(
        "03",
        set_name="market-day",
        cut=True,
        subject="two:zombie,sam",
        shot="wide",
        figs={
            "zombie": actor([-9.6, 0.0, 2.2], 25.0, tag="Mr. Wren"),
            "sam": actor([-6.9, 0.0, 2.6], 98.0, tag="Sam"),
        },
        acts={
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@Wren", "len": 22, "target": [-9.6, 1.3, 2.2]},
                {"kind": "nod", "f": "@librarian", "n": 2},
            ],
        },
        raw={
            "tags": ["exit:sam@27-72"],
            "signs": [sign(CLOSED_SIGN)],
            "cam": [
                cam_key(0, [-8.25, 2.02, 8.8], [-8.3, 2.0, 1.0], 52),
                cam_key("@Wren - 1", [-8.3, 2.0, 8.55], [-8.3, 2.0, 1.0], 51),
                cam_key("@Wren", [-8.75, 1.92, 6.4], [-9.25, 1.45, 2.2], 44, cut=True),
                cam_key("end", [-8.72, 1.9, 6.25], [-9.25, 1.45, 2.2], 44),
            ],
        },
        sub_shots=[
            sub("wide", "two:zombie,sam", 0, "@Wren", -4, 8, 50),
            sub("three_quarter", "zombie", "@Wren", "end", 12, 4, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("zombie", 0, "end"),
            see_fig("sam", 0, "@Wren - 2"),
            see_point("sign", [-8.5, 3.1, 1.05], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 04 MOCK: the whole server laughs at Sam
    sb.add_shot(
        "04",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="wide",
        figs={
            "sam": actor([3.45, 0.0, 2.0], -28.0, tag="Sam", look=[4.6, 1.2, 4.2]),
            "kai": actor([4.6, 0.0, 4.2], 150.0, tag="Kai", look=[3.45, 1.2, 2.0]),
            "nora": actor([5.8, 0.0, 3.8], 128.0, tag="Nora", look=[3.45, 1.2, 2.0]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@Sam", "len": 28},
                {"kind": "headShake", "f": "@base", "len": 16, "n": 2},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "point", "f": "@Sam", "len": 26, "target": [3.45, 1.15, 2.0]},
                {"kind": "headShake", "f": "@laughed", "len": 30, "n": 2},
            ],
            "nora": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "point", "f": "@Sam", "len": 22, "target": [3.45, 1.15, 2.0]},
                {"kind": "headShake", "f": "@laughed", "len": 24, "n": 2},
            ],
        },
        raw={
            "cam": [
                cam_key(0, [5.35, 2.05, 10.8], [4.3, 1.3, 3.15], 54),
                cam_key("@Sam", [5.25, 2.0, 10.4], [4.3, 1.3, 3.15], 53),
                cam_key("@wasting", [4.2, 1.62, 5.5], [3.5, 1.34, 2.08], 40, cut=True),
                cam_key("end", [4.15, 1.6, 5.35], [3.5, 1.34, 2.08], 40),
            ],
        },
        sub_shots=[
            sub("wide", "group:sam,kai,nora", 0, "@wasting", -6, 10, 54),
            sub("reaction_closeup", "sam", "@wasting", "end", 10, 3, 40, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("kai", 0, "@wasting - 2"),
            see_fig("nora", 0, "@wasting - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 05 MOCK: Kai's chat message
    sb.add_shot(
        "05",
        set_name="market-day",
        cut=True,
        subject="two:kai,sam",
        shot="medium",
        figs={
            "kai": actor([4.65, 0.0, 4.05], 100.0, tag="Kai"),
            "sam": actor([3.55, 0.0, 3.75], -80.0, tag="Sam"),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "tap", "f": "@typed", "len": 10},
                {"kind": "talk", "f": "@typed", "len": 40},
                {"kind": "headShake", "f": "@zombie", "len": 18, "n": 2},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "headDrop", "f": "@base", "len": 20},
                {"kind": "expr", "f": "@zombie", "expr": "worried"},
            ],
        },
        raw={
            "tags": ["exit:kai@25-63"],
            "chatHud": {"lines": [hud_line("@typed", "you sold your base for a zombie?!", sender="Kai", sender_color="#fca5a5", type_len=34)]},
            "cam": [
                cam_key(0, [4.12, 1.88, 9.9], [4.1, 1.3, 4.2], 46),
                cam_key("@typed", [4.08, 1.86, 9.65], [4.1, 1.3, 4.2], 45),
                cam_key("@sold", [4.5, 1.62, 6.75], [3.6, 1.34, 3.85], 40, cut=True),
                cam_key("end", [4.46, 1.6, 6.6], [3.6, 1.34, 3.85], 40),
            ],
        },
        sub_shots=[
            sub("medium", "two:kai,sam", 0, "@sold", -6, 6, 46),
            sub("reaction_closeup", "sam", "@sold", "end", 8, 3, 40, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "@sold - 2"),
            see_fig("sam", 0, "end"),
        ]},
    )
    # ---------------------------------------------------------------- 06 TRY 0: Sam holds the apple tight and stays
    sb.add_shot(
        "06",
        set_name="market-day",
        cut=True,
        subject="sam",
        shot="closeup",
        figs={
            "sam": actor([3.5, 0.0, 2.25], 0.0, tag="Sam", look=[1.45, 1.3, 1.62], keys=[
                {"f": 0, "at": [3.5, 0.0, 2.25], "facing": 0.0},
                {"f": "@did", "at": [3.5, 0.0, 2.2], "facing": 70.0},
                {"f": "@walk", "at": [3.6, 0.0, 1.58], "facing": 90.0},
                {"f": "end", "at": [3.6, 0.0, 1.58], "facing": 90.0},
            ]),
            "zombie": actor([1.45, 0.0, 1.62], -80.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.45, 0.0, 1.62], "facing": -56.0},
                {"f": "@held", "at": [1.3, 0.0, 1.56], "facing": -86.0},
                {"f": "@apple", "at": [1.18, 0.0, 1.5], "facing": -88.0},
                {"f": "end", "at": [1.18, 0.0, 1.5], "facing": -88.0},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@golden", "len": 22, "target": [3.38, 1.35, 2.62]},
                {"kind": "headShake", "f": "@not", "len": 14, "n": 2},
                {"kind": "expr", "f": "@walk", "expr": "angry"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
            ],
        },
        props=[held_prop("golden-apple-sam", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple-sam"}]},
            "cam": [
                cam_key(0, [4.55, 1.64, 4.7], [3.5, 1.34, 2.2], 40),
                cam_key("@golden", [4.48, 1.62, 4.55], [3.5, 1.34, 2.2], 39),
                cam_key("@did", [2.7, 1.55, -8.0], [1.72, 1.3, 1.72], 46, cut=True),
                cam_key("end", [2.7, 1.53, -7.6], [1.72, 1.3, 1.72], 46),
            ],
        },
        sub_shots=[
            sub("closeup", "sam", 0, "@did", 8, 3, 40),
            sub("low_angle", "two:zombie,sam", "@did", "end", -6, 4, 50, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", "@did", "end"),
        ]},
    )

    # ---------------------------------------------------------------- 07 HOW-TO: potion + golden apple
    sb.add_shot(
        "07",
        set_name="market-day",
        cut=True,
        subject="two:zombie,sam",
        shot="two_shot",
        figs={
            "zombie": actor([1.2, 0.0, 1.5], -88.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.35, 0.0, 1.56], "facing": -64.0},
                {"f": "@potion", "at": [1.25, 0.0, 1.5], "facing": -88.0},
                {"f": "end", "at": [1.2, 0.0, 1.5], "facing": -88.0},
            ]),
            "sam": actor([3.45, 0.0, 1.6], 92.0, tag="Sam"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@cured", "len": 22, "target": [2.8, 1.35, 1.55]},
                {"kind": "nod", "f": "@apple", "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
            ],
        },
        props=[
            held_prop("potion-display-sam", "splash_potion", "sam"),
            held_prop("golden-apple-sam", "golden_apple", "sam"),
        ],
        raw={
            "held": {"sam": [{"f": 0, "item": "potion-display-sam"}, {"f": "@potion", "item": "golden-apple-sam"}]},
            "cam": [
                cam_key(0, [2.7, 1.66, 10.5], [3.12, 1.33, 1.58], 50),
                cam_key("@cured", [2.7, 1.62, 10.1], [3.12, 1.33, 1.58], 49),
                cam_key("@potion", [2.78, 1.62, -7.5], [3.1, 1.32, 1.58], 52, cut=True),
                cam_key("end", [2.78, 1.6, -7.1], [3.1, 1.32, 1.58], 52),
            ],
        },
        sub_shots=[
            sub("two_shot", "two:zombie,sam", 0, "@potion", 0, 8, 50),
            sub("medium", "two:zombie,sam", "@potion", "end", 4, 5, 45, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("zombie", 0, "end"),
            see_fig("sam", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 08 TRY 1: Sam throws the splash potion
    sb.add_shot(
        "08",
        set_name="market-dusk",
        cut=True,
        subject="sam",
        shot="medium",
        figs={
            "sam": actor([3.3, 0.0, 1.6], 92.0, tag="Sam"),
            "zombie": actor([1.25, 0.0, 1.5], -88.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "reach", "f": "@First", "len": 16, "target": [2.9, 1.4, 1.55]},
                {"kind": "reach", "f": "@threw", "len": 16, "target": [1.6, 1.3, 1.5]},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
        },
        props=[held_prop("splash-potion-sam", "splash_potion", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "splash-potion-sam"}, {"f": "@threw", "item": None}]},
            "throws": [{"f": "@threw", "from": [3.1, 1.5, 1.6], "to": [1.35, 1.35, 1.5], "len": 12, "height": 0.8, "color": "#5b6470", "size": 0.45}],
            "cam": [
                cam_key(0, [-0.4, 1.5, 5.1], [3.2, 1.35, 1.65], 43),
                cam_key("@Sam", [-0.35, 1.44, 4.55], [3.2, 1.35, 1.65], 42),
                cam_key("@threw", [2.72, 2.35, -4.6], [2.35, 1.25, 1.72], 50, cut=True),
                cam_key("end", [2.72, 2.3, -4.25], [2.35, 1.25, 1.72], 49),
            ],
        },
        sub_shots=[
            sub("medium", "sam", 0, "@threw", -6, 5, 44),
            sub("two_shot", "two:sam,zombie", "@threw", "end", 2, 8, 50, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", "@threw", "end"),
        ]},
    )

    # ---------------------------------------------------------------- 09 RESULT: grey splash soaks in, zombie slows
    sb.add_shot(
        "09",
        set_name="market-dusk",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        figs={
            "zombie": actor([1.42, 0.0, 1.65], -84.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.42, 0.0, 1.65], "facing": -84.0},
                {"f": "@Grey", "at": [1.5, 0.0, 1.68], "facing": -88.0},
                {"f": "@slowed", "at": [1.12, 0.0, 1.46], "facing": -95.0},
                {"f": "end", "at": [1.02, 0.0, 1.42], "facing": -98.0},
            ]),
            "sam": actor([3.45, 0.0, 1.6], 92.0, tag="Sam"),
        },
        acts={
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@slowed", "expr": "sad"},
                {"kind": "pose", "f": "@slowed", "len": 9999, "ein": 10, "joints": DROOP},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@Grey", "len": 16, "target": [2.8, 1.3, 1.55]},
                {"kind": "nod", "f": "@soaked", "n": 2},
            ],
        },
        raw={
            "tags": ["exit:sam@62-84"],
            "bursts": [
                burst("@Grey", [1.35, 1.25, 1.6], GREYS, n=20, speed=1.0),
                burst("@soaked", [2.4, 1.02, 2.0], GREYS, n=14, speed=0.8),
            ],
            "cam": [
                cam_key(0, [2.5, 4.6, 10.5], [3.16, 1.0, 1.8], 54),
                cam_key("@Grey", [2.5, 4.3, 9.9], [3.16, 1.1, 1.7], 52),
                cam_key("@slowed", [1.8, 1.38, -2.2], [1.1, 1.25, 1.55], 35, cut=True),
                cam_key("end", [1.78, 1.36, -2.0], [1.1, 1.25, 1.55], 34),
            ],
        },
        sub_shots=[
            sub("two_shot", "two:sam,zombie", 0, "@slowed", 2, 8, 50),
            sub("medium", "zombie", "@slowed", "end", -8, 4, 43, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("zombie", 0, "end"),
            see_fig("sam", 0, "@slowed - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 10 TRY 2: Sam holds the apple through the pen wall
    sb.add_shot(
        "10",
        set_name="market-dusk",
        cut=True,
        subject="two:sam,zombie",
        shot="wide",
        figs={
            "zombie": actor([1.45, 0.0, 1.6], -82.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.45, 0.0, 1.6], "facing": -62.0},
                {"f": "@wall", "at": [1.68, 0.0, 1.55], "facing": -88.0},
                {"f": "end", "at": [1.7, 0.0, 1.55], "facing": -88.0},
            ]),
            "sam": actor([3.45, 0.0, 1.6], 92.0, tag="Sam"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@held", "len": 28, "target": [2.55, 1.35, 1.55]},
                {"kind": "nod", "f": "@apple", "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": "@wall", "len": 9999, "ein": 10, "joints": ARM_REACH_Z},
            ],
        },
        props=[held_prop("golden-apple-sam", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple-sam"}]},
            "cam": [
                cam_key(0, [-2.4, 1.18, 6.8], [2.0, 1.32, 1.6], 52),
                cam_key("@held", [-2.25, 1.14, 6.4], [2.0, 1.32, 1.6], 52),
                cam_key("@wall", [2.45, 1.3, -4.4], [2.5, 1.24, 1.58], 50, cut=True),
                cam_key("end", [2.47, 1.27, -4.15], [2.5, 1.24, 1.58], 50),
            ],
        },
        sub_shots=[
            sub("wide", "two:sam,zombie", 0, "@held", 2, 8, 50),
            sub("medium", "two:sam,zombie", "@held", "end", -4, 5, 45, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 11 RESULT: zombie knocks it away, Kai laughs louder
    sb.add_shot(
        "11",
        set_name="market-dusk",
        cut=True,
        subject="group:zombie,sam,kai,nora",
        shot="wide",
        figs={
            "zombie": actor([1.62, 0.0, 1.56], -88.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.62, 0.0, 1.56], "facing": -88.0},
                {"f": "@knocked", "at": [1.56, 0.0, 1.58], "facing": -82.0},
                {"f": "@away", "at": [1.30, 0.0, 1.56], "facing": -72.0},
                {"f": "end", "at": [1.30, 0.0, 1.56], "facing": -72.0},
            ]),
            "sam": actor([3.5, 0.0, 1.62], 92.0, tag="Sam", keys=[
                {"f": 0, "at": [3.5, 0.0, 1.62], "facing": 92.0},
                {"f": "@away", "at": [3.5, 0.0, 1.62], "facing": 92.0},
                {"f": "@louder", "at": [3.72, 0.0, 1.95], "facing": 76.0},
                {"f": "end", "at": [3.75, 0.0, 1.98], "facing": 74.0},
            ]),
            "kai": actor([3.75, 0.0, 4.75], 104.0, tag="Kai"),
            "nora": actor([4.35, 0.0, 5.35], 114.0, tag="Nora"),
        },
        acts={
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": "@knocked", "len": 14, "ein": 5, "eout": 10, "joints": {"r_arm": [-1.9, 0.0, 0.6], "r_elbow": -0.2, "l_arm": [-0.3, 0.0, -0.2], "l_elbow": -0.2}},
                {"kind": "expr", "f": "@away", "expr": "worried"},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@knocked", "len": 20, "target": [2.6, 1.35, 1.55]},
                {"kind": "headShake", "f": "@away", "len": 14, "n": 2},
                {"kind": "expr", "f": "@away", "expr": "shock"},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "point", "f": "@Wren", "len": 22, "target": [1.45, 1.4, 1.56]},
                {"kind": "headShake", "f": "@laughed", "len": 26, "n": 2},
            ],
            "nora": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "headShake", "f": "@laughed", "len": 22, "n": 2},
            ],
        },
        props=[held_prop("golden-apple-sam", "golden_apple", "sam")],
        raw={
            "tags": ["exit:zombie@23-78", "exit:sam@23-78"],
            "held": {"sam": [{"f": 0, "item": "golden-apple-sam"}, {"f": "@away", "item": None}]},
            "items": [{"item": "golden_apple", "f": "@away", "from": [3.15, 1.36, 1.58], "land": [3.9, 0.0, 4.4], "toss": 14, "arc": 1.0, "spin": 2}],
            "bursts": [burst("@away", [3.15, 1.36, 1.58], GOLDS, n=12, speed=1.2)],
            "cam": [
                cam_key(0, [2.45, 3.85, -5.5], [2.7, 1.1, 3.0], 58),
                cam_key("@knocked", [2.45, 3.82, -5.3], [2.7, 1.1, 3.0], 58),
                cam_key("@away", [0.62, 2.0, 4.6], [4.1, 1.38, 4.9], 44, cut=True),
                cam_key("end", [0.6, 1.98, 4.45], [4.1, 1.38, 4.9], 44),
            ],
        },
        sub_shots=[
            sub("wide", "group:zombie,sam,kai,nora", 0, "@away", -4, 10, 57),
            sub("three_quarter", "two:kai,nora", "@away", "end", 12, 5, 48, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "@away - 2"),
            see_fig("zombie", 0, "@away - 2"),
            see_fig("kai", 0, "end"),
            see_fig("nora", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 12 NIGHT: Sam picks the apple up from the grass
    sb.add_shot(
        "12",
        set_name="market-night",
        cut=True,
        subject="two:sam,zombie",
        shot="wide",
        figs={
            "sam": actor([4.35, 0.0, 5.1], 120.0, tag="Sam", look=[3.9, 0.2, 4.6], keys=[
                {"f": 0, "at": [4.35, 0.0, 5.1], "facing": 120.0},
                {"f": "@picked", "at": [4.18, 0.0, 4.8], "facing": 108.0},
                {"f": "@golden", "at": [4.12, 0.0, 4.76], "facing": 100.0},
                {"f": "end", "at": [4.12, 0.0, 4.76], "facing": 100.0},
            ]),
            "zombie": actor([1.42, 0.0, 1.6], -82.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.42, 0.0, 1.6], "facing": -58.0},
                {"f": "@picked", "at": [1.22, 0.0, 1.5], "facing": -88.0},
                {"f": "end", "at": [1.18, 0.0, 1.5], "facing": -90.0},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "expr", "f": "@golden", "expr": "happy"},
                {"kind": "nod", "f": "@apple", "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": "end", "len": 9999, "ein": 20, "joints": DROOP},
            ],
        },
        actions=[{"do": "pickup", "who": "sam", "item": "golden_apple", "from": [3.82, 0.02, 4.65], "f": "@picked", "len": 10, "fly_len": 6, "height": 0.9}],
        raw={
            "tags": ["exit:zombie@31-80"],
            "cam": [
                cam_key(0, [-0.8, 1.2, 12.5], [2.9, 1.05, 3.6], 56),
                cam_key("@Night", [-0.65, 1.18, 12.1], [2.9, 1.05, 3.6], 55),
                cam_key("@picked", [2.0, 1.25, 7.0], [4.1, 1.02, 4.85], 42, cut=True),
                cam_key("end", [2.0, 1.22, 6.7], [4.1, 1.02, 4.85], 42),
            ],
        },
        sub_shots=[
            sub("wide", "two:sam,zombie", 0, "@picked", -4, 10, 55),
            sub("medium", "sam", "@picked", "end", 8, 6, 46, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "@picked - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 13 TRY 2B: closer this time, zombie pushes him back
    sb.add_shot(
        "13",
        set_name="market-night",
        cut=True,
        subject="sam",
        shot="medium",
        figs={
            "sam": actor([3.62, 0.0, 1.6], 90.0, tag="Sam", keys=[
                {"f": 0, "at": [3.62, 0.0, 1.6], "facing": 90.0},
                {"f": "@closer", "at": [3.26, 0.0, 1.55], "facing": 90.0},
                {"f": "@pushed", "at": [3.26, 0.0, 1.55], "facing": 90.0},
                {"f": "end", "at": [3.55, 0.0, 1.68], "facing": 82.0},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -88.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.2, 0.0, 1.5], "facing": -64.0},
                {"f": "@closer", "at": [1.3, 0.0, 1.52], "facing": -88.0},
                {"f": "@pushed", "at": [1.42, 0.0, 1.56], "facing": -84.0},
                {"f": "end", "at": [1.42, 0.0, 1.56], "facing": -84.0},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@again", "len": 20, "target": [2.5, 1.35, 1.55]},
                {"kind": "expr", "f": "@pushed", "expr": "shock"},
                {"kind": "hurt", "f": "@pushed", "len": 14},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": "@closer", "len": 14, "ein": 6, "eout": 8, "joints": {"r_arm": [-1.4, 0.0, 0.2], "r_elbow": -0.2, "l_arm": [-1.4, 0.0, -0.2], "l_elbow": -0.2}},
                {"kind": "pose", "f": "@pushed", "len": 16, "ein": 4, "eout": 12, "joints": {"r_arm": [-2.0, 0.0, 0.5], "r_elbow": -0.2, "l_arm": [-0.5, 0.0, -0.2], "l_elbow": -0.2}},
            ],
        },
        props=[held_prop("golden-apple-sam", "golden_apple", "sam")],
        raw={
            "held": {"sam": [{"f": 0, "item": "golden-apple-sam"}]},
            "bursts": [burst("@pushed", [2.95, 1.3, 1.58], GREYS + ["#ffffff"], n=10)],
            "cam": [
                cam_key(0, [-2.2, 1.5, 5.8], [2.6, 1.32, 1.62], 46),
                cam_key("@closer", [-2.15, 1.48, 5.6], [2.6, 1.32, 1.62], 46),
                cam_key("@pushed", [2.72, 1.5, -4.4], [2.35, 1.3, 1.6], 50, cut=True),
                cam_key("end", [2.72, 1.48, -4.15], [2.35, 1.3, 1.6], 50),
            ],
        },
        sub_shots=[
            sub("medium", "sam", 0, "@pushed", 8, 4, 44),
            sub("two_shot", "two:sam,zombie", "@pushed", "end", 0, 8, 50, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", "@pushed", "end"),
        ]},
    )

    # ---------------------------------------------------------------- 14 NIGHT: Sam waits by the pen with a lantern
    sb.add_shot(
        "14",
        set_name="market-night",
        cut=True,
        subject="two:sam,zombie",
        shot="wide",
        figs={
            "sam": actor([3.65, 0.0, 2.4], 48.0, tag="Sam", look=[1.2, 1.3, 1.5], keys=[
                {"f": 0, "at": [3.65, 0.0, 2.4], "facing": 48.0},
                {"f": "@sat", "at": [3.5, 0.0, 2.25], "facing": 70.0},
                {"f": "end", "at": [3.5, 0.0, 2.25], "facing": 72.0},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -88.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.35, 0.0, 1.56], "facing": -58.0},
                {"f": "@night", "at": [1.22, 0.0, 1.5], "facing": -90.0},
                {"f": "end", "at": [1.22, 0.0, 1.5], "facing": -90.0},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "sit", "f": "@sat", "len": 9999},
                {"kind": "reach", "f": "@lantern", "len": 26, "target": [3.1, 1.25, 2.1]},
                {"kind": "expr", "f": "@waited", "expr": "happy"},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "pose", "f": "@sat", "len": 9999, "ein": 18, "joints": DROOP},
            ],
        },
        props=[held_prop("lantern-sam", "lantern", "sam")],
        raw={
            "tags": ["exit:zombie@46-78"],
            "held": {"sam": [{"f": 0, "item": "lantern-sam"}]},
            "bursts": [
                burst("@lantern", [3.12, 0.82, 2.1], GOLDS, n=16, speed=0.6),
                burst("@waited", [3.15, 0.9, 2.15], GOLDS, n=10, speed=0.5),
            ],
            "cam": [
                cam_key(0, [3.2, 3.9, 7.6], [2.98, 0.95, 2.1], 60),
                cam_key("@sat", [3.18, 3.8, 7.3], [2.98, 0.95, 2.1], 59),
                cam_key("@lantern", [3.2, 0.95, 5.3], [3.45, 0.9, 2.2], 40, cut=True),
                cam_key("end", [3.2, 0.93, 4.9], [3.45, 0.9, 2.2], 40),
            ],
        },
        sub_shots=[
            sub("wide", "two:sam,zombie", 0, "@lantern", -4, 10, 50),
            sub("medium", "sam", "@lantern", "end", 8, 5, 46, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "@lantern - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 15 DAWN: iron golem stomps over to smash the zombie
    sb.add_shot(
        "15",
        set_name="market-dawn",
        cut=True,
        subject="group:golem,zombie,sam",
        shot="establishing",
        figs={
            "golem": actor([-2.85, 0.0, 5.3], -131.0, tag="Iron Golem", keys=[
                {"f": 0, "at": [-2.85, 0.0, 5.3], "facing": -130.0},
                {"f": "@stomped", "at": [-2.45, 0.0, 5.2], "facing": -129.0},
                {"f": "@over", "at": [-2.0, 0.0, 5.11], "facing": -128.0},
                {"f": "@smash", "at": [-1.68, 0.0, 5.07], "facing": -127.5},
                {"f": "end", "at": [-1.62, 0.0, 5.06], "facing": -127.5},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -88.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.3, 0.0, 1.56], "facing": -52.0},
                {"f": "@zombie", "at": [1.18, 0.0, 1.5], "facing": -90.0},
                {"f": "end", "at": [1.15, 0.0, 1.48], "facing": -92.0},
            ]),
            "sam": actor([3.6, 0.0, 1.7], 70.0, tag="Sam", keys=[
                {"f": 0, "at": [3.6, 0.0, 1.7], "facing": 70.0},
                {"f": "@stomped", "at": [3.5, 0.0, 1.85], "facing": 40.0},
                {"f": "end", "at": [3.5, 0.0, 1.85], "facing": 30.0},
            ]),
        },
        acts={
            "golem": [
                {"kind": "stomp", "f": "@stomped", "len": 10, "side": "r"},
                {"kind": "golemSmash", "f": "@smash", "n": 1, "every": 14},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": "@zombie", "len": 30, "ein": 8, "joints": ARM_UP_Z},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "doubleTake", "f": "@golem", "side": "r", "len": 20},
                {"kind": "point", "f": "@golem", "len": 22, "target": [-2.2, 1.6, 5.1]},
            ],
        },
        raw={
            "tags": ["exit:sam@58-98"],
            "bursts": [
                burst("@stomped", [-2.45, 0.12, 5.2], DUST, n=14, speed=0.9),
                burst("@smash", [-1.55, 1.5, 5.0], DUST + ["#ffffff"], n=16, speed=1.2),
            ],
            "shake": [{"f": "@stomped", "amp": 0.12, "len": 8}, {"f": "@smash", "amp": 0.2, "len": 10}],
            "cam": [
                cam_key(0, [6.8, 4.2, 14.0], [0.4, 1.0, 3.8], 64),
                cam_key("@sunrise", [6.6, 4.1, 13.7], [0.4, 1.02, 3.8], 64),
                cam_key("@smash", [1.2, 0.9, 11.6], [-0.35, 1.45, 3.9], 56, cut=True),
                cam_key("end", [0.95, 0.88, 11.1], [-0.32, 1.45, 3.9], 56),
            ],
        },
        sub_shots=[
            sub("establishing", "group:golem,zombie,sam", 0, "@smash", -6, 12, 56),
            sub("wide", "two:golem,zombie", "@smash", "end", 14, 6, 56, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("golem", 0, "end"),
            see_fig("zombie", 0, "end"),
            see_fig("sam", 0, "@smash - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 16 DAWN: Sam jumps between them, arms wide
    sb.add_shot(
        "16",
        set_name="market-dawn",
        cut=True,
        subject="group:sam,golem,zombie",
        shot="wide",
        figs={
            "sam": actor([3.55, 0.0, 2.0], 85.0, tag="Sam", keys=[
                {"f": 0, "at": [3.55, 0.0, 2.0], "facing": 85.0},
                {"f": "@jumped", "at": [3.78, 0.0, 4.35], "facing": 96.0},
                {"f": "@between", "at": [0.42, 0.0, 4.62], "facing": 72.0, "arc": 1.5},
                {"f": "@spread", "at": [0.42, 0.0, 4.62], "facing": 72.0},
                {"f": "end", "at": [0.42, 0.0, 4.62], "facing": 72.0},
            ]),
            "golem": actor([-1.62, 0.0, 5.06], -142.0, tag="Iron Golem", keys=[
                {"f": 0, "at": [-1.62, 0.0, 5.06], "facing": -142.0},
                {"f": "@jumped", "at": [-1.55, 0.0, 5.04], "facing": -130.0},
                {"f": "end", "at": [-1.55, 0.0, 5.04], "facing": -120.0},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -88.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.25, 0.0, 1.52], "facing": -56.0},
                {"f": "@spread", "at": [1.05, 0.0, 1.42], "facing": -92.0},
                {"f": "end", "at": [1.0, 0.0, 1.4], "facing": -92.0},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": "@between", "len": 9999, "ein": 8, "eout": 10, "joints": ARM_WIDE},
                {"kind": "expr", "f": "@spread", "expr": "angry"},
            ],
            "golem": [
                {"kind": "golemSmash", "f": "@jumped", "n": 1, "every": 14},
                {"kind": "stomp", "f": "@wide", "len": 10},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": "@jumped", "len": 30, "ein": 8, "joints": ARM_UP_Z},
            ],
        },
        raw={
            "tags": ["exit:golem@16-65"],
            "bursts": [
                burst("@jumped", [2.0, 0.15, 4.05], DUST, n=10),
                burst("@between", [0.42, 0.1, 4.62], DUST, n=12),
            ],
            "shake": [{"f": "@between", "amp": 0.14, "len": 8}],
            "cam": [
                cam_key(0, [5.8, 4.4, 13.0], [0.5, 1.0, 3.5], 64),
                cam_key("@jumped", [5.5, 4.25, 12.4], [0.5, 1.02, 3.5], 62),
                cam_key("@between", [-2.2, 1.0, 7.8], [0.14, 1.32, 4.62], 48.5, cut=True),
                cam_key("@spread", [-2.05, 0.98, 7.4], [0.14, 1.34, 4.62], 48.5),
                cam_key("end", [-1.95, 0.96, 7.1], [0.14, 1.35, 4.62], 48.5),
            ],
        },
        sub_shots=[
            sub("wide", "group:sam,golem,zombie", 0, "@between", -6, 10, 55),
            sub("low_angle", "sam", "@between", "end", 10, 2, 48, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("golem", 0, "@between - 2"),
            see_fig("zombie", 0, "@between - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 17 DAWN: the golem's arm hits Sam, Sam holds
    sb.add_shot(
        "17",
        set_name="market-dawn",
        cut=True,
        subject="group:golem,sam,zombie",
        shot="wide",
        figs={
            "golem": actor([-1.35, 0.0, 5.0], -101.0, tag="Iron Golem", keys=[
                {"f": 0, "at": [-1.6, 0.0, 5.05], "facing": -78.0},
                {"f": "@hit", "at": [-1.15, 0.0, 4.92], "facing": -95.0},
                {"f": "end", "at": [-1.12, 0.0, 4.92], "facing": -95.0},
            ]),
            "sam": actor([0.5, 0.0, 4.62], 0.0, tag="Sam", keys=[
                {"f": 0, "at": [0.5, 0.0, 4.62], "facing": -18.0},
                {"f": "@hit", "at": [0.5, 0.0, 4.62], "facing": -18.0},
                {"f": "@hit + 6", "at": [0.72, 0.0, 4.68], "facing": 12.0},
                {"f": "end", "at": [0.72, 0.0, 4.68], "facing": 12.0},
            ]),
            "zombie": actor([1.2, 0.0, 1.5], -88.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.3, 0.0, 1.56], "facing": -58.0},
                {"f": "@arm", "at": [1.22, 0.0, 1.5], "facing": -90.0},
                {"f": "end", "at": [1.2, 0.0, 1.5], "facing": -90.0},
            ]),
        },
        acts={
            "golem": [
                {"kind": "golemSmash", "f": "@hit", "n": 1, "every": 14},
                {"kind": "stomp", "f": "@arm", "len": 10},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@but", "expr": "angry"},
                {"kind": "hurt", "f": "@hit", "len": 16},
                {"kind": "nod", "f": "@not", "n": 2},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": "@arm", "len": 30, "ein": 8, "joints": ARM_UP_Z},
            ],
        },
        raw={
            "tags": ["exit:golem@19-75", "exit:zombie@19-75"],
            "bursts": [burst("@hit", [0.45, 1.2, 4.6], WHITES + ["#ffd84d"], n=16, speed=1.2)],
            "shake": [{"f": "@hit", "amp": 0.22, "len": 10}],
            "speedlines": {"dir": "radial", "keys": [[0, 0.0], ["@hit", 0.5], ["@hit + 10", 0.0]]},
            "cam": [
                cam_key(0, [3.0, 3.4, 12.5], [0.0, 1.35, 4.6], 58),
                cam_key("@golem's", [2.9, 3.3, 12.0], [0.0, 1.35, 4.6], 57),
                cam_key("@hit", [0.62, 1.28, 7.6], [0.62, 1.32, 4.66], 42, cut=True),
                cam_key("end", [0.64, 1.26, 7.25], [0.62, 1.33, 4.67], 41),
            ],
        },
        sub_shots=[
            sub("wide", "group:golem,sam,zombie", 0, "@hit", -4, 8, 54),
            sub("medium", "sam", "@hit", "end", 6, 4, 46, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("golem", 0, "@hit - 2"),
            see_fig("zombie", 0, "@hit - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 18 DAWN: last splash of weakness, then push the apple in
    sb.add_shot(
        "18",
        set_name="market-dawn",
        cut=True,
        subject="sam",
        shot="medium",
        figs={
            "sam": actor([3.45, 0.0, 2.4], 80.0, tag="Sam", keys=[
                {"f": 0, "at": [3.45, 0.0, 2.4], "facing": 80.0},
                {"f": "@threw", "at": [3.4, 0.0, 2.35], "facing": 100.0},
                {"f": "@pushed", "at": [3.45, 0.0, 2.32], "facing": 112.0},
                {"f": "end", "at": [3.4, 0.0, 2.26], "facing": 112.0},
            ]),
            "zombie": actor([1.45, 0.0, 1.62], -80.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.45, 0.0, 1.62], "facing": -48.0},
                {"f": "@threw", "at": [1.25, 0.0, 1.52], "facing": -74.0},
                {"f": "@pushed", "at": [1.3, 0.0, 1.56], "facing": -70.0},
                {"f": "end", "at": [1.32, 0.0, 1.58], "facing": -68.0},
            ]),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "reach", "f": "@last", "len": 18, "target": [2.9, 1.45, 2.3]},
                {"kind": "reach", "f": "@threw", "len": 16, "target": [1.8, 1.3, 1.5]},
                {"kind": "reach", "f": "@pushed", "len": 18, "target": [2.4, 1.3, 1.8]},
            ],
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "pose", "f": "@pushed", "len": 9999, "ein": 8, "joints": ARM_REACH_Z},
            ],
        },
        props=[
            held_prop("splash-potion-sam", "splash_potion", "sam"),
            held_prop("golden-apple-sam", "golden_apple", "sam"),
        ],
        raw={
            "held": {"sam": [
                {"f": 0, "item": "splash-potion-sam"},
                {"f": "@threw", "item": None},
                {"f": "@pushed", "item": "golden-apple-sam"},
                {"f": "@pushed + 6", "item": None},
            ]},
            "throws": [{"f": "@threw", "from": [3.0, 1.5, 2.3], "to": [1.4, 1.3, 1.5], "len": 12, "height": 0.8, "color": "#5b6470", "size": 0.45}],
            "items": [{"item": "golden_apple", "f": "@pushed", "from": [2.9, 1.35, 2.2], "land": [1.35, 0.0, 1.85], "toss": 9, "arc": 0.9, "spin": 2}],
            "bursts": [
                burst("@threw", [3.0, 1.5, 2.25], GREYS, n=8),
                burst("@pushed", [1.0, 1.0, 1.5], GOLDS, n=14),
            ],
            "cam": [
                cam_key(0, [2.45, 1.45, 10.5], [3.16, 1.35, 1.95], 50),
                cam_key("@threw", [2.45, 1.43, 10.1], [3.16, 1.35, 1.95], 49),
                cam_key("@pushed", [2.7, 1.7, -7.5], [3.15, 1.25, 1.95], 56, cut=True),
                cam_key("end", [2.7, 1.68, -7.1], [3.15, 1.25, 1.95], 56),
            ],
        },
        sub_shots=[
            sub("medium", "sam", 0, "@pushed", -14, 5, 50),
            sub("two_shot", "two:sam,zombie", "@pushed", "end", -10, 6, 46, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 19 CURE: Mr. Wren eats the apple, white sparks
    sb.add_shot(
        "19",
        set_name="market-dawn",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        figs={
            "zombie": actor([1.5, 0.0, 1.45], -64.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.5, 0.0, 1.45], "facing": -40.0},
                {"f": "@ate", "at": [1.4, 0.0, 1.42], "facing": -60.0},
                {"f": "@sparks", "at": [1.28, 0.0, 1.36], "facing": -70.0, "arc": 0.25},
                {"f": "end", "at": [1.25, 0.0, 1.35], "facing": -72.0},
            ]),
            "sam": actor([3.45, 0.0, 2.4], 112.0, tag="Sam", keys=[
                {"f": 0, "at": [3.45, 0.0, 2.4], "facing": 92.0},
                {"f": "@ate", "at": [3.5, 0.0, 2.42], "facing": 104.0},
                {"f": "@filled", "at": [3.6, 0.0, 2.5], "facing": 118.0},
            ]),
        },
        acts={
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "expr", "f": "@ate", "expr": "happy"},
                {"kind": "pose", "f": "@sparks", "len": 9999, "ein": 6, "joints": ARM_UP_Z},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@ate", "len": 18, "target": [2.4, 1.3, 1.6]},
                {"kind": "expr", "f": "@sparks", "expr": "happy"},
                {"kind": "nod", "f": "@ate", "n": 2},
            ],
        },
        raw={
            "tags": ["exit:sam@50-80"],
            "items": [{"item": "golden_apple", "from": [1.35, 0.05, 1.85], "land": [1.6, 1.2, 1.45], "f": "@ate", "toss": 8, "arc": 0.6, "until": "@sparks + 2"}],
            "bursts": [
                burst("@sparks", [1.3, 1.25, 1.4], WHITES + ["#ffd84d"], n=26, speed=1.4, size=0.13),
                burst("@filled", [1.0, 1.35, 1.5], WHITES, n=26, speed=1.1),
                burst("@filled + 6", [1.5, 1.6, 1.45], WHITES, n=22, speed=1.0),
            ],
            "cam": [
                cam_key(0, [2.2, 1.38, 11.0], [1.9, 1.25, 1.65], 50),
                cam_key("@ate", [2.2, 1.36, 10.7], [1.9, 1.25, 1.65], 49),
                cam_key("@sparks", [2.0, 1.5, -1.6], [1.35, 1.32, 1.4], 37, cut=True),
                cam_key("end", [1.95, 1.47, -1.35], [1.35, 1.32, 1.4], 37),
            ],
        },
        sub_shots=[
            sub("two_shot", "two:sam,zombie", 0, "@sparks", -12, 6, 50),
            sub("medium", "zombie", "@sparks", "end", -4, 5, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "@sparks - 2"),
            see_fig("zombie", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 20 PAYOFF: the zombie turns back into the librarian
    sb.add_shot(
        "20",
        set_name="market-dawn",
        cut=True,
        subject="two:sam,zombie",
        shot="two_shot",
        figs={
            "zombie": actor([1.3, 0.0, 1.4], -62.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.3, 0.0, 1.4], "facing": -38.0},
                {"f": "@turned - 2", "at": [1.3, 0.0, 1.4], "facing": -62.0},
                {"f": "@turned", "at": [1.3, 0.0, 1.4], "facing": -62.0, "hidden": True},
            ]),
            "librarian": actor([1.3, 0.0, 1.4], -62.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [1.3, 0.0, 1.4], "facing": -38.0, "hidden": True},
                {"f": "@turned", "at": [1.3, 0.0, 1.4], "facing": -62.0, "hidden": False},
                {"f": "end", "at": [1.3, 0.0, 1.4], "facing": -42.0, "hidden": False},
            ]),
            "sam": actor([3.45, 0.0, 2.4], 112.0, tag="Sam", keys=[
                {"f": 0, "at": [3.45, 0.0, 2.4], "facing": 88.0},
                {"f": "@turned", "at": [3.5, 0.0, 2.3], "facing": 112.0},
                {"f": "end", "at": [3.55, 0.0, 2.2], "facing": 112.0},
            ]),
        },
        acts={
            "zombie": [
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
            "librarian": [
                {"kind": "expr", "f": "@turned", "expr": "happy"},
                {"kind": "nod", "f": "@librarian", "n": 2},
                {"kind": "wave", "f": "@librarian", "len": 18},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "expr", "f": "@turned", "expr": "happy"},
                {"kind": "reach", "f": "@old", "len": 22, "target": [2.4, 1.3, 1.6]},
            ],
        },
        raw={
            "tags": ["empty_beat", "allow_overlap"],
            "bursts": [
                burst("@turned", [1.3, 1.2, 1.4], TEALS, n=30, speed=1.5),
                burst("@turned + 5", [1.3, 0.5, 1.4], ["#ffffff", "#7dd3fc"], n=20),
            ],
            "shake": [{"f": "@turned", "amp": 0.14, "len": 8}],
            "cam": [
                cam_key(0, [2.2, 3.8, 7.8], [3.35, 1.05, 1.75], 64),
                cam_key("@turned - 1", [2.25, 3.7, 7.6], [3.35, 1.06, 1.75], 63),
                cam_key("@turned", [4.8, 1.2, 1.1], [1.3, 1.35, 1.4], 38, cut=True),
                cam_key("@old", [4.55, 1.18, 1.15], [1.3, 1.35, 1.4], 38),
                cam_key("end", [4.35, 1.16, 1.18], [1.3, 1.35, 1.4], 38),
            ],
        },
        sub_shots=[
            sub("two_shot", "two:sam,zombie", 0, "@turned", -12, 6, 50),
            sub("medium", "librarian", "@turned", "end", -4, 5, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("zombie", 0, "@turned - 1"),
            see_fig("librarian", "@turned", "end"),
            see_fig("sam", 0, "@turned - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 21 REACTION: Kai stares, Nora points at the smiling librarian
    sb.add_shot(
        "21",
        set_name="market-cured",
        cut=True,
        subject="group:sam,kai,nora,librarian",
        shot="wide",
        figs={
            "librarian": actor([1.25, 0.0, 1.5], -60.0, tag="Mr. Wren", look=[4.4, 1.3, 4.0]),
            "sam": actor([3.45, 0.0, 1.75], 110.0, tag="Sam", keys=[
                {"f": 0, "at": [3.45, 0.0, 1.75], "facing": 84.0},
                {"f": "@Nora", "at": [3.4, 0.0, 1.62], "facing": 110.0},
                {"f": "end", "at": [3.38, 0.0, 1.58], "facing": 112.0},
            ]),
            "kai": actor([4.45, 0.0, 4.5], 126.0, tag="Kai"),
            "nora": actor([3.95, 0.0, 3.5], 124.0, tag="Nora"),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "doubleTake", "f": "@stared", "side": "l", "len": 20},
                {"kind": "expr", "f": "@librarian", "expr": "happy"},
            ],
            "nora": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "point", "f": "@Nora", "len": 26, "target": [1.3, 1.35, 1.5]},
            ],
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@smiling", "len": 22},
                {"kind": "nod", "f": "@librarian", "n": 2},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "reach", "f": "@librarian", "len": 24, "target": [2.2, 1.3, 1.6]},
                {"kind": "nod", "f": "@smiling", "n": 2},
            ],
        },
        raw={
            "tags": ["exit:librarian@31-82", "exit:sam@31-82"],
            "cam": [
                cam_key(0, [2.8, 3.8, 11.5], [2.75, 1.3, 2.9], 58),
                cam_key("@stared", [2.8, 3.75, 11.3], [2.75, 1.3, 2.9], 58),
                cam_key("@Nora", [1.7, 1.55, 7.4], [4.15, 1.35, 4.0], 42, cut=True),
                cam_key("end", [1.75, 1.53, 7.1], [4.15, 1.35, 4.0], 42),
            ],
        },
        sub_shots=[
            sub("wide", "group:sam,kai,nora,librarian", 0, "@Nora", -4, 10, 60),
            sub("three_quarter", "two:kai,nora", "@Nora", "end", 12, 6, 64, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "@Nora - 2"),
            see_fig("kai", 0, "end"),
            see_fig("nora", 0, "end"),
            see_fig("librarian", 0, "@Nora - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 22 CURE PAYOFF: Mr. Wren reopens the library
    sb.add_shot(
        "22",
        set_name="market-cured",
        cut=True,
        subject="librarian",
        shot="over_shoulder",
        figs={
            "librarian": actor([-9.0, 0.0, 2.3], 180.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [-9.0, 0.0, 2.3], "facing": 180.0},
                {"f": "@opened", "at": [-9.0, 0.0, 1.7], "facing": 180.0},
                {"f": "@again", "at": [-9.0, 0.0, 1.16], "facing": 180.0},
                {"f": "@placed", "at": [-9.0, 0.0, 1.16], "facing": 120.0},
                {"f": "@fresh", "at": [-9.4, 0.0, 1.35], "facing": 20.0},
                {"f": "end", "at": [-9.4, 0.0, 1.35], "facing": 20.0},
            ]),
        },
        acts={
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "reach", "f": "@placed", "len": 22, "target": [-8.0, 1.25, -2.5]},
                {"kind": "nod", "f": "@inside", "n": 2},
            ],
        },
        actions=[
            {"do": "open_door", "at": [-10, 0, 0], "hinge": "-x", "opens": "+z", "f": "@opened", "swing": 90, "who": "librarian"},
            {"do": "open_door", "at": [-9, 0, 0], "hinge": "+x", "opens": "+z", "f": "@opened", "swing": 90, "who": "librarian"},
            {"do": "open_door", "at": [-8, 0, 0], "hinge": "+x", "opens": "+z", "f": "@opened", "swing": 90, "who": "librarian"},
        ],
        props=[held_prop("book-librarian", "book", "librarian")],
        raw={
            "signs": [sign(CLOSED_SIGN)],
            "held": {"librarian": [{"f": 0, "item": "book-librarian"}, {"f": "@placed", "item": None}]},
            "items": [{"item": "book", "from": [-9.2, 1.25, 0.95], "land": [-8.0, 1.0, -2.5], "f": "@placed", "toss": 8, "arc": 0.6, "spin": 0}],
            "bursts": [burst("@placed", [-8.0, 1.15, -2.5], GOLDS, n=16, speed=0.8)],
            "cam": [
                cam_key(0, [-4.9, 1.92, 8.4], [-9.15, 1.9, 1.2], 48),
                cam_key("@library", [-5.05, 1.9, 8.15], [-9.15, 1.9, 1.2], 48),
                cam_key("@placed", [-10.6, 1.62, 5.1], [-8.85, 1.32, 1.2], 42, cut=True),
                cam_key("end", [-10.55, 1.6, 4.9], [-8.85, 1.32, 1.2], 41),
            ],
        },
        sub_shots=[
            sub("wide", "librarian", 0, "@placed", -4, 8, 50),
            sub("medium", "librarian", "@placed", "end", 10, 4, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("librarian", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 23 CURE PAYOFF: Mr. Wren slides a new book to Sam
    sb.add_shot(
        "23",
        set_name="market-cured",
        cut=True,
        subject="two:librarian,sam",
        shot="three_quarter",
        figs={
            "librarian": actor([-9.1, 0.0, -0.3], 0.0, tag="Mr. Wren", keys=[
                {"f": 0, "at": [-9.1, 0.0, -0.3], "facing": -18.0},
                {"f": "@slid", "at": [-9.0, 0.0, -0.15], "facing": 0.0},
                {"f": "@new", "at": [-8.95, 0.0, -0.1], "facing": 6.0},
                {"f": "end", "at": [-8.95, 0.0, -0.1], "facing": 6.0},
            ]),
            "sam": actor([-8.6, 0.0, 1.5], 180.0, tag="Sam", keys=[
                {"f": 0, "at": [-8.6, 0.0, 1.5], "facing": 156.0},
                {"f": "@slid", "at": [-8.6, 0.0, 1.32], "facing": 180.0},
                {"f": "@smiled", "at": [-8.62, 0.0, 1.38], "facing": 180.0},
                {"f": "end", "at": [-8.62, 0.0, 1.38], "facing": 180.0},
            ]),
        },
        acts={
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "reach", "f": "@slid", "len": 20, "target": [-8.6, 1.25, 1.0]},
                {"kind": "nod", "f": "@Sam", "n": 2},
            ],
            "sam": [
                {"kind": "expr", "f": "@smiled", "expr": "happy"},
                {"kind": "nod", "f": "@book", "n": 2},
            ],
        },
        actions=[{"do": "handoff", "from": "librarian", "to": "sam", "item": "book", "f": "@slid", "prop_id": "book"}],
        raw={
            "doors": [
                {"at": [-10, 0, 0], "hinge": "-x", "opens": "+z", "open": [[0, 1.0]], "swing": 90},
                {"at": [-9, 0, 0], "hinge": "+x", "opens": "+z", "open": [[0, 1.0]], "swing": 90},
                {"at": [-8, 0, 0], "hinge": "+x", "opens": "+z", "open": [[0, 1.0]], "swing": 90},
            ],
            "bursts": [burst("@slid", [-8.8, 1.3, 0.4], GOLDS, n=14, speed=0.8)],
            "cam": [
                cam_key(0, [-14.8, 1.92, 4.3], [-8.8, 1.36, 0.45], 44),
                cam_key("@slid", [-14.6, 1.88, 4.1], [-8.8, 1.36, 0.45], 43),
                cam_key("@book", [-13.0, 1.82, 3.3], [-8.82, 1.25, 0.6], 46, cut=True),
                cam_key("end", [-12.85, 1.8, 3.15], [-8.82, 1.25, 0.6], 46),
            ],
        },
        sub_shots=[
            sub("three_quarter", "two:librarian,sam", 0, "@book", -8, 6, 44),
            sub("two_shot", "two:librarian,sam", "@book", "end", 6, 4, 46, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("librarian", 0, "end"),
            see_fig("sam", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 24 APOLOGY: Kai says sorry
    sb.add_shot(
        "24",
        set_name="market-cured",
        cut=True,
        subject="two:kai,sam",
        shot="medium",
        figs={
            "kai": actor([4.35, 0.0, 4.2], 45.0, tag="Kai"),
            "sam": actor([3.25, 0.0, 4.0], -45.0, tag="Sam"),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "tap", "f": "@typed", "len": 10},
                {"kind": "talk", "f": "@typed", "len": 40},
                {"kind": "headDrop", "f": "@sorry", "len": 26},
                {"kind": "expr", "f": "@right", "expr": "happy"},
                {"kind": "nod", "f": "@Sam", "n": 2},
            ],
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@sorry", "n": 2},
                {"kind": "reach", "f": "@Sam", "len": 18, "target": [4.2, 1.3, 4.1]},
            ],
        },
        raw={
            "tags": ["exit:sam@22-91"],
            "chatHud": {"lines": [hud_line("@typed", "I'm sorry, Mr. Wren. You were right, Sam.", sender="Kai", sender_color="#fca5a5", type_len=40)]},
            "cam": [
                cam_key(0, [1.05, 1.72, 7.6], [3.9, 1.32, 4.15], 44),
                cam_key("@typed", [1.15, 1.7, 7.3], [3.9, 1.32, 4.15], 43),
                cam_key("@sorry", [2.6, 1.42, 6.8], [4.45, 1.34, 4.2], 38, cut=True),
                cam_key("end", [2.75, 1.4, 6.5], [4.45, 1.34, 4.2], 38),
            ],
        },
        sub_shots=[
            sub("medium", "two:kai,sam", 0, "@sorry", -6, 6, 46),
            sub("reaction_closeup", "kai", "@sorry", "end", 8, 3, 40, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "end"),
            see_fig("sam", 0, "@sorry - 2"),
        ]},
    )

    # ---------------------------------------------------------------- 25 CELEBRATE: everyone cheers, sign changes to Open
    sb.add_shot(
        "25",
        set_name="market-cured",
        cut=True,
        subject="group:sam,kai,nora,librarian",
        shot="wide",
        figs={
            "sam": actor([-7.95, 0.0, 2.65], 0.0, tag="Sam", keys=[
                {"f": 0, "at": [-7.95, 0.0, 2.65], "facing": -22.0},
                {"f": "@cheered", "at": [-7.92, 0.0, 2.58], "facing": 0.0},
                {"f": "end", "at": [-7.92, 0.0, 2.58], "facing": 4.0},
            ]),
            "kai": actor([-7.3, 0.0, 3.0], -12.0, tag="Kai"),
            "nora": actor([-9.85, 0.0, 3.0], 12.0, tag="Nora"),
            "librarian": actor([-9.0, 0.0, 1.25], 0.0, tag="Mr. Wren"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "armsUp", "f": "@cheered", "len": 26},
                {"kind": "wave", "f": "@player", "len": 20},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "armsUp", "f": "@cheered", "len": 24},
                {"kind": "nod", "f": "@sign", "n": 2},
            ],
            "nora": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@cheered", "len": 24},
                {"kind": "armsUp", "f": "@player", "len": 22},
            ],
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@cheered", "len": 24},
                {"kind": "nod", "f": "@sign", "n": 2},
                {"kind": "armsUp", "f": "@open", "len": 20},
            ],
        },
        raw={
            "tags": ["exit:sam@36-80", "exit:kai@36-80", "exit:nora@36-80", "exit:librarian@36-80", "empty_beat"],
            "signs": [sign(CLOSED_SIGN), sign(OPEN_SIGN)],
            "bursts": [
                burst("@cheered", [-8.6, 1.6, 2.6], MULTI, n=18, speed=1.2),
                burst("@changed", [-8.5, 3.1, 1.15], GOLDS, n=24, speed=1.0),
            ],
            "cam": [
                cam_key(0, [-6.3, 2.2, 9.5], [-8.5, 1.6, 1.9], 54),
                cam_key("@Every", [-6.4, 2.15, 9.2], [-8.5, 1.6, 1.9], 54),
                cam_key("@sign", [-7.4, 1.85, 9.6], [-8.5, 4.85, 1.14], 38, cut=True),
                cam_key("@changed", [-7.4, 1.84, 9.5], [-8.5, 4.85, 1.14], 38),
                cam_key("end", [-7.42, 1.83, 9.35], [-8.5, 4.85, 1.14], 38),
            ],
        },
        sub_shots=[
            sub("wide", "group:sam,kai,nora,librarian", 0, "@sign", -4, 8, 54),
            sub("prop_closeup", "group:sam,kai,nora,librarian", "@sign", "end", 2, 4, 40, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "@sign - 2"),
            see_fig("kai", 0, "@sign - 2"),
            see_fig("nora", 0, "@sign - 2"),
            see_fig("librarian", 0, "@sign - 2"),
            see_point("sign", [-8.5, 3.15, 1.05], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 26 CTA: subscribe if you'd sell everything for a friend
    sb.add_shot(
        "26",
        set_name="market-cured",
        cut=True,
        subject="group:sam,kai,nora,librarian",
        shot="establishing",
        figs={
            "librarian": actor([1.75, 0.0, 4.6], 10.0, tag="Mr. Wren"),
            "nora": actor([2.7, 0.0, 4.95], 4.0, tag="Nora"),
            "sam": actor([3.55, 0.0, 4.15], 0.0, tag="Sam"),
            "kai": actor([4.45, 0.0, 4.95], -6.0, tag="Kai"),
        },
        acts={
            "sam": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@Subscribe", "len": 24},
                {"kind": "thumbsUp", "f": "@friend", "len": 20},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@Subscribe", "len": 22},
                {"kind": "thumbsUp", "f": "@sell", "len": 20},
            ],
            "nora": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "wave", "f": "@Subscribe", "len": 24},
                {"kind": "armsUp", "f": "@friend", "len": 20},
            ],
            "librarian": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@Subscribe", "len": 22},
                {"kind": "nod", "f": "@friend", "n": 2},
            ],
        },
        raw={
            "endToast": {"f": 14, "text": "Subscribed"},
            "bursts": [
                burst("@Subscribe", [3.4, 1.6, 4.9], GOLDS + MULTI, n=20, speed=1.1),
                burst("@friend", [2.6, 1.7, 4.8], MULTI, n=16),
            ],
            "cam": [
                cam_key(0, [0.6, 2.9, 12.4], [3.05, 1.25, 4.75], 56),
                cam_key("@Subscribe", [0.75, 2.75, 11.8], [3.05, 1.25, 4.72], 55),
                cam_key("@sell", [1.0, 1.4, 11.4], [3.05, 1.32, 4.78], 54, cut=True),
                cam_key("end", [1.15, 1.34, 10.8], [3.05, 1.34, 4.78], 52),
            ],
        },
        sub_shots=[
            sub("establishing", "group:sam,kai,nora,librarian", 0, "@sell", -4, 12, 55),
            sub("wide", "group:sam,kai,nora,librarian", "@sell", "end", 4, 8, 52, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("sam", 0, "end"),
            see_fig("kai", 0, "end"),
            see_fig("nora", 0, "end"),
            see_fig("librarian", 0, "end"),
        ]},
    )


    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
