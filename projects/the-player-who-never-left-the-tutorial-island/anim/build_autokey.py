#!/usr/bin/env python3
"""Shot choreography for `the-player-who-never-left-the-tutorial-island` (22 cues).

Arlo is the only player on the tutorial island.  The second character is a
stranger on the mainland, typing the same tutorial line by hand at a desk.

Sets: island-day (01-12) -> island-dusk (13-15) -> island-night (16,18)
      -> mainland-night (17,21) -> sea-night (19,20,22)
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import *  # noqa: F403,F401

CAST = {
    "hero": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "typist": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
}

BURST_ALLOWED = {"#ffd84d", "#ffffff", "#fef3c7", "#e0f2fe",
                 "#c084fc", "#a855f7", "#f0abfc", "#e9d5ff"}

# ---------------------------------------------------------------- world spots
TREE_BASE = [-3.5, 0.0, -3.5]
TREE_FACE = [-3.5, 1.45, -3.02]
TREE_MID = [-3.5, 2.2, -2.9]

BOARD_STEP = [-7.5, 3.6, 0.12]
BOARD_PUNCH = [-7.5, 2.72, 0.12]
BOARD_CENTER = [-7.5, 3.0, 0.12]

WORKBENCH = [-1.5, 1.05, 1.5]
CHEST_AT = [2, 0, 2]
CHEST_FRONT = [2.5, 0.75, 2.98]
CHEST_LID = [2.5, 0.95, 2.86]
PILE_FRONT = [5.9, 1.1, 3.8]
TALLY_BOARD = [10.5, 2.5, 3.12]
TALLY_YEARS = [10.5, 3.56, 3.12]
TALLY_LOGS = [10.5, 2.98, 3.12]
TALLY_TABLES = [10.5, 2.18, 3.12]
TALLY_STEP = [10.5, 1.55, 3.12]

BOAT_SIGN = [-3.5, 2.1, 10.12]
CABIN_WINDOW = [0.5, 2.0, 33.0]

DESK = [0.45, 0.5, -3.4]
MONITOR = [0.37, 0.95, -3.44]
KEYBOARD = [0.31, 0.56, -3.16]
TYPIST = [0.25, 0.0, -2.15]

SEA_ISLAND = [0.0, 2.0, -19.0]
SEA_TREE = [-2.5, 5.2, -18.4]
SEA_LOGS = [4.5, 1.8, -16.7]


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


def see_fig(fid, a=0, b="end", **kw):
    d = {"id": fid, "f": [a, b]}
    d.update(kw)
    return d


def see_point(name, at, a=0, b="end"):
    return {"name": name, "at": list(at), "f": [a, b]}


def burst(f, at, colors, n=16, speed=1.0, size=0.12):
    return {"f": f, "at": list(at), "colors": list(colors), "n": n, "speed": speed, "size": size}


def held_prop(pid, item, who):
    return {"id": pid, "item": item, "heldBy": who}


def with_holds(sid, keys):
    """Resolve camera keys to shot-local frames, sort, and hold one frame before each cut."""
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


def mk_raw(cam, **kw):
    raw = {"cam": cam}
    raw.update(kw)
    return raw


def txt(at, text, height=0.3, color="#fef3c7", mode="chalk",
        lights=None, flashes=None):
    d = {"at": list(at), "face": "+z", "text": text, "height": height,
         "mode": mode, "color": color}
    if lights:
        d["lights"] = lights
    if flashes:
        d["flashes"] = flashes
    return d


def tutorial_texts(step_lights=None, punch_lights=None, step_flashes=None, punch_flashes=None):
    return [
        txt(BOARD_STEP, "STEP 1", height=0.42, color="#fef3c7",
            lights=step_lights, flashes=step_flashes),
        txt(BOARD_PUNCH, "PUNCH THE\nTREE", height=0.30, color="#fde68a",
            lights=punch_lights, flashes=punch_flashes),
    ]


def tally_texts():
    return [
        txt(TALLY_YEARS, "4 YEARS", height=0.28, color="#fde68a",
            lights=[{"word": 0, "f": 0}, {"word": 1, "f": 0}]),
        txt(TALLY_LOGS, "4,012 LOGS", height=0.24, color="#fef3c7",
            lights=[{"word": 0, "f": "@thousand"}, {"word": 1, "f": "@logs"}]),
        txt(TALLY_TABLES, "0 TABLES", height=0.30, color="#fca5a5",
            lights=[{"word": 0, "f": "@Not"}, {"word": 1, "f": "@table"}]),
        txt(TALLY_STEP, "STEP 1", height=0.30, color="#fef3c7",
            lights=[{"word": 0, "f": 0}, {"word": 1, "f": 0}]),
    ]


def boat_sign(lights=None, flashes=None):
    return txt(BOAT_SIGN, "BOAT: 0", height=0.42, color="#fde68a",
               lights=lights, flashes=flashes)


def chat_line(f, text, sender="Tutorial", sender_color="#7dd3fc", type_len=None):
    d = {"f": f, "sender": sender, "senderColor": sender_color, "text": text}
    if type_len is not None:
        d["typeLen"] = type_len
    return d


def idle_keys(at, facing, look=None):
    a = {"f": 0, "at": list(at), "facing": float(facing), "gait": "idle"}
    b = {"f": "end", "at": list(at), "facing": float(facing), "gait": "idle"}
    if look is not None:
        a["look"] = list(look)
        b["look"] = list(look)
    return [a, b]


def build_autokey(proj_dir: Path) -> None:
    from mcshort import core
    core.init(proj_dir.name)
    sb = ShotBuilder("server-lore", cast=CAST, default_set="island-day", slug=proj_dir.name)
    _orig_add_shot = sb.add_shot

    def _add_shot(*args, **kwargs):
        # Idle by default: a tiny facing/root nudge must not spin up a walk cycle.
        for fspec in (kwargs.get("figs") or {}).values():
            keys = fspec.get("keys")
            if isinstance(keys, list) and keys:
                pts = [k.get("at") for k in keys if isinstance(k, dict) and isinstance(k.get("at"), list)]
                facings = [k.get("facing") for k in keys
                           if isinstance(k, dict) and isinstance(k.get("facing"), (int, float))]
                # Static actor: drop duplicate keys and let the auto still() hold do it.
                if pts and all(p == pts[0] for p in pts) and (
                    len(facings) < 2 or max(facings) - min(facings) < 1e-6
                ):
                    fspec.pop("keys", None)
                    continue
            for k in keys or []:
                if isinstance(k, dict):
                    k.setdefault("gait", "idle")
        raw = kwargs.get("raw")
        if isinstance(raw, dict) and isinstance(raw.get("cam"), list):
            sid = args[0] if args else kwargs.get("sid")
            raw["cam"] = with_holds(sid, raw["cam"])
        if isinstance(raw, dict) and isinstance(raw.get("bursts"), list):
            raw["bursts"] = [
                b for b in raw["bursts"]
                if b.get("colors")
                and {str(c).lower() for c in b["colors"]} <= BURST_ALLOWED
            ]
        return _orig_add_shot(*args, **kwargs)

    sb.add_shot = _add_shot

    # ================================================================ 01 four years, one tutorial island
    sb.add_shot(
        "01",
        set_name="island-day",
        subject="hero",
        shot="wide",
        figs={
            "hero": actor([0.0, 0.0, 8.0], 172.5, tag="Arlo", look=BOARD_STEP,
                          walk={"via": [[0.5, 0.0, 8.0], [0.0, 0.0, 4.2]], "speed": 0.10}),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "point", "f": "@one", "len": 26, "target": BOARD_STEP},
                {"kind": "headShake", "f": "@never", "len": 16, "n": 2},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [4.5, 7.5, 19.5], [-2.8, 1.6, 0.5], 58)],
            tags=["lead:hero"],
            texts=tutorial_texts(),
            chatHud={"lines": [chat_line(0, "Punch the tree to collect wood.")]},
        ),
        sub_shots=[
            {"shot": "wide", "subject": "hero", "start": 0, "end": "@years",
             "azimuth": 20, "elevation": 16, "fov": 58},
            {"shot": "three_quarter", "subject": "hero", "start": "@years", "end": "end",
             "azimuth": 30, "elevation": 8, "fov": 52},
        ],
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("board", BOARD_CENTER, 0, "end"),
            see_point("tree", TREE_MID, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 02 it explains how to punch a tree
    sb.add_shot(
        "02",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="medium",
        figs={
            "hero": actor([-3.5, 0.0, -1.9], 180.0, tag="Arlo", look=TREE_FACE),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "punch", "f": "@punch", "len": 22, "target": TREE_FACE},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [-0.8, 2.0, 2.2], [-3.3, 1.2, -2.6], 50)],
            tags=["lead:hero"],
            chatHud={"lines": [chat_line(6, "Punch the tree to collect wood.")]},
        ),
        sub_shots=[
            {"shot": "medium", "subject": "hero", "start": 0, "end": "@how",
             "azimuth": 22, "elevation": 8, "fov": 50},
            {"shot": "three_quarter", "subject": "hero", "start": "@how", "end": "end",
             "azimuth": 34, "elevation": 5, "fov": 46},
        ],
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("tree", TREE_MID, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 03 eleven thousand times
    arlo03 = [-2.7, 0.0, -0.8]
    sb.add_shot(
        "03",
        set_name="island-day",
        cut=True,
        subject={"at": [-6.0, 2.2, -0.6], "h": 2.8},
        shot="high_angle",
        figs={
            "hero": actor(arlo03, FACE(arlo03, TREE_FACE), tag="Arlo", look=TREE_FACE),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "punch", "f": 4, "len": 12, "target": TREE_FACE},
                {"kind": "punch", "f": 16, "len": 12, "target": TREE_FACE},
                {"kind": "punch", "f": 28, "len": 12, "target": TREE_FACE},
                {"kind": "punch", "f": 40, "len": 12, "target": TREE_FACE},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [-5.2, 3.4, 10.0], [-4.8, 1.9, -1.2], 66)],
            tags=["lead:hero"],
            texts=tutorial_texts(
                step_lights=[{"word": 0, "f": 0}, {"word": 1, "f": 2}],
                punch_lights=[{"word": 0, "f": 4}, {"word": 1, "f": 16}, {"word": 2, "f": 28}],
                step_flashes=[{"word": 0, "f": 0}],
                punch_flashes=[{"word": 0, "f": 4}, {"word": 0, "f": 16}, {"word": 0, "f": 28}, {"word": 0, "f": 40}],
            ),
            chatHud={"lines": [
                chat_line(0, "Punch the tree to collect wood."),
                chat_line(18, "Punch the tree to collect wood."),
                chat_line(36, "Punch the tree to collect wood."),
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("board", BOARD_CENTER, 0, "end"),
            see_point("tree", TREE_MID, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 04 everyone else learned and sailed away
    sb.add_shot(
        "04",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="wide",
        figs={
            "hero": actor([0.0, 0.0, 10.4], 0.0, tag="Arlo", look=[0.0, 0.8, 18.0],
                          walk={"via": [[0.0, 0.0, 10.4], [0.0, 0.0, 15.2]], "speed": 0.10}),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "shrug", "f": "@sailed", "len": 20},
            ],
        },
        raw=mk_raw([cam_key(0, [1.8, 5.5, 20.8], [0.0, 0.8, 14.6], 58)]),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("dock_end", [0.0, 0.8, 17.5], 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 05 he said he wanted to get it right first
    sb.add_shot(
        "05",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="three_quarter",
        figs={
            "hero": actor([-7.2, 0.0, 1.7], 180.0, tag="Arlo", look=BOARD_STEP),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "talk", "f": "@said", "len": 30},
                {"kind": "point", "f": "@wanted", "len": 24, "target": BOARD_STEP},
                {"kind": "nod", "f": "@right", "len": 16},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [-4.2, 2.2, 7.0], [-7.2, 2.2, 0.8], 56)],
            tags=["_scene", "lead:hero"],
            texts=tutorial_texts(
                step_lights=[{"word": 0, "f": 0}, {"word": 1, "f": 16}],
            ),
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("board", BOARD_CENTER, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 06 so the voice kept teaching
    arlo06 = [-6.4, 0.0, 2.3]
    sb.add_shot(
        "06",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="low_angle",
        figs={
            "hero": actor(arlo06, FACE(arlo06, BOARD_STEP), tag="Arlo", look=BOARD_STEP),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "lookUp", "f": 4, "len": 30},
                {"kind": "sigh", "f": "@Patient", "len": 24},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [-4.6, 1.2, 7.8], [-7.0, 2.6, 1.0], 58)],
            tags=["lead:hero"],
            texts=tutorial_texts(
                step_lights=[{"word": 0, "f": 4}, {"word": 1, "f": "@Patient"}],
                punch_lights=[{"word": 0, "f": "@Exactly"}, {"word": 1, "f": 60}, {"word": 2, "f": "@same"}],
                step_flashes=[{"word": 1, "f": "@Patient"}],
                punch_flashes=[{"word": 0, "f": "@Exactly"}, {"word": 2, "f": "@same"}],
            ),
            chatHud={"lines": [
                chat_line(4, "Punch the tree to collect wood."),
                chat_line(28, "Punch the tree to collect wood."),
                chat_line(52, "Punch the tree to collect wood."),
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("board", BOARD_CENTER, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 07 punch, collect, craft a workbench
    sb.add_shot(
        "07",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="wide",
        figs={
            "hero": actor([-3.5, 0.0, -2.1], 180.0, tag="Arlo", look=TREE_FACE, keys=[
                {"f": 0, "at": [-3.5, 0.0, -2.1], "facing": 180.0, "gait": "idle"},
                {"f": 5, "at": [-3.5, 0.0, -2.1], "facing": 180.0, "gait": "idle"},
                {"f": 7, "at": [-3.5, 0.0, -2.1], "facing": -50.6, "gait": "idle"},
                {"f": 29, "at": [-0.4, 0.0, 0.45], "facing": -50.6, "gait": "walk"},
                {"f": 31, "at": [-0.4, 0.0, 0.45], "facing": 0.0, "gait": "idle"},
                {"f": 39, "at": [-0.4, 0.0, 1.5], "facing": 0.0, "gait": "walk"},
                {"f": 41, "at": [-0.4, 0.0, 1.5], "facing": 90.0, "gait": "idle"},
                {"f": 46, "at": [-0.65, 0.0, 1.5], "facing": 90.0, "gait": "walk"},
                {"f": "end", "at": [-0.65, 0.0, 1.5], "facing": 90.0, "gait": "idle"},
            ]),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "punch", "f": 0, "len": 6, "target": TREE_FACE},
            ],
        },
        props=[],
        raw=mk_raw(
            [cam_key(0, [6.5, 5.5, 10.5], [-2.0, 1.0, -0.5], 56)],
            tags=["lead:hero"],
            acts={"hero": [
                {"kind": "place", "f": "@a", "len": 16, "target": WORKBENCH},
            ]},
            items=[{"item": "oak_log", "from": [-3.5, 1.7, -3.0], "land": WORKBENCH,
                    "f": "@Collect", "toss": 24}],
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("tree", TREE_MID, 0, "end"),
            see_point("workbench", WORKBENCH, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 08 four years of the same three sentences
    sb.add_shot(
        "08",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="closeup",
        figs={
            "hero": actor([-4.4, 0.0, 2.6], -26.6, tag="Arlo", look=[-2.7, 1.5, 6.0]),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "sigh", "f": 6, "len": 22},
                {"kind": "headDrop", "f": 22, "len": 18},
                {"kind": "expr", "f": 32, "expr": "sad"},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [-2.7, 1.5, 6.0], [-4.4, 1.25, 2.6], 44)],
            tags=["lead:hero"],
            chatHud={"lines": [
                chat_line(0, "Punch the tree to collect wood."),
                chat_line(8, "Punch the tree to collect wood."),
                chat_line(16, "Punch the tree to collect wood."),
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 09 one tree, one workbench, one chest
    sb.add_shot(
        "09",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="high_angle",
        figs={
            "hero": actor([0.4, 0.0, 9.0], -163.6, tag="Arlo", look=[2.5, 0.7, 2.5],
                          walk={"via": [[0.4, 0.0, 9.0], [1.4, 0.0, 5.6]], "speed": 0.10}),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "point", "f": "@chest", "len": 14, "target": CHEST_FRONT},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [2.0, 8.5, 19.0], [1.2, 0.8, 0.5], 56)],
            tags=["_scene", "lead:hero"],
            chests=[{"at": CHEST_AT, "facing": "south"}],
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("tree", TREE_MID, 0, "end"),
            see_point("workbench", WORKBENCH, 0, "end"),
            see_point("chest", CHEST_FRONT, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 10 the chest is empty
    sb.add_shot(
        "10",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="medium",
        figs={
            "hero": actor([3.35, 0.0, 3.15], FACE([3.35, 0.0, 3.15], CHEST_LID),
                          tag="Arlo", look=CHEST_LID),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@empty-6", "len": 12, "target": CHEST_LID},
                {"kind": "headDrop", "f": "@never", "len": 14},
                {"kind": "expr", "f": 49, "expr": "sad"},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [0.6, 1.9, 7.4], [2.85, 0.85, 2.9], 54)],
            tags=["lead:hero"],
            chests=[{"at": CHEST_AT, "facing": "south",
                     "open": [[0, 0], ["@empty-10", 0], ["@empty", 0.72]]}],
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("chest", CHEST_FRONT, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 11 every log goes into a pile
    sb.add_shot(
        "11",
        set_name="island-day",
        cut=True,
        subject="hero",
        shot="three_quarter",
        figs={
            "hero": actor([3.1, 0.0, 5.8], -107.0, tag="Arlo", look=PILE_FRONT, keys=[
                {"f": 0, "at": [3.1, 0.0, 5.8], "facing": -107.0, "gait": "idle"},
                {"f": 22, "at": [5.25, 0.0, 5.15], "facing": -107.0, "gait": "walk"},
                {"f": 28, "at": [5.25, 0.0, 5.15], "facing": -168.0, "gait": "idle"},
                {"f": "end", "at": [5.25, 0.0, 5.15], "facing": -168.0, "gait": "idle"},
            ]),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "place", "f": "@goes", "len": 20, "target": PILE_FRONT},
                {"kind": "nod", "f": "@beside", "len": 16},
            ],
        },
        props=[held_prop("arlo-log", "oak_log", "hero")],
        raw=mk_raw(
            [cam_key(0, [5.6, 2.4, 12.5], [4.3, 1.25, 4.6], 56)],
            tags=["lead:hero"],
            held={"hero": [
                {"f": 0, "item": "arlo-log"},
                {"f": "@goes", "item": None},
            ]},
            items=[{"item": "oak_log", "from": [5.4, 1.1, 5.1], "land": PILE_FRONT,
                    "f": "@goes", "toss": 12}],
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("pile", PILE_FRONT, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 12 four thousand logs, not one crafting table
    sb.add_shot(
        "12",
        set_name="island-day",
        cut=True,
        subject={"at": [10.5, 2.4, 3.2], "h": 2.8},
        shot="detail",
        figs={
            "hero": actor([10.1, 0.0, 4.6], -165.0, tag="Arlo", look=[10.5, 2.3, 3.12]),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "point", "f": "@Not", "len": 20, "target": TALLY_TABLES},
                {"kind": "headDrop", "f": "@made", "len": 10},
                {"kind": "expr", "f": "@made", "expr": "sad"},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [13.0, 2.6, 8.6], [10.15, 2.0, 3.6], 56)],
            tags=["lead:hero"],
            texts=tally_texts(),
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("tally", [10.5, 2.45, 3.12], 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 13 the tutorial never moved past step one
    sb.add_shot(
        "13",
        set_name="island-dusk",
        cut=True,
        subject="hero",
        shot="three_quarter",
        figs={
            "hero": actor([-7.0, 0.0, 2.0], 180.0, tag="Arlo", look=BOARD_STEP),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "lookUp", "f": "@one", "len": 20},
                {"kind": "shrug", "f": "@why", "len": 9},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [-2.8, 2.3, 7.2], [-7.0, 2.3, 1.0], 56)],
            tags=["lead:hero"],
            texts=tutorial_texts(
                step_lights=[{"word": 0, "f": "@step"}, {"word": 1, "f": "@one"}],
                step_flashes=[{"word": 1, "f": "@one"}],
            ),
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("board", BOARD_CENTER, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 14 he walked to the water and the boat was gone
    sb.add_shot(
        "14",
        set_name="island-dusk",
        cut=True,
        subject="hero",
        shot="wide",
        figs={
            "hero": actor([0.0, 0.0, 11.8], 0.0, tag="Arlo", look=[0.0, 0.3, 24.0],
                          walk={"via": [[0.0, 0.0, 11.8], [0.0, 0.0, 16.9]],
                                "speed": 0.12, "start": 6}),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "lookUp", "f": "@water", "len": 18},
                {"kind": "doubleTake", "f": "@was", "len": 16},
                {"kind": "headShake", "f": "@gone", "len": 10, "n": 2},
                {"kind": "expr", "f": "@gone", "expr": "shock"},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [4.0, 5.2, 20.5], [-1.3, 1.5, 12.8], 56)],
            tags=["lead:hero"],
            texts=[boat_sign()],
            items=[{"item": "oak_boat", "from": [-2.9, 0.0, 13.8], "land": [-2.9, 0.0, 13.8],
                    "f": 0, "ghost": True, "until": "@gone"}],
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("sign", BOAT_SIGN, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 15 there has never been a boat
    arlo15 = [-0.7, 0.0, 12.3]
    sb.add_shot(
        "15",
        set_name="island-dusk",
        cut=True,
        subject="hero",
        shot="low_angle",
        figs={
            "hero": actor(arlo15, FACE(arlo15, BOAT_SIGN), tag="Arlo", look=BOAT_SIGN),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headShake", "f": "@no", "len": 12, "n": 2},
                {"kind": "headDrop", "f": "@never", "len": 14},
                {"kind": "headDrop", "f": "@been", "len": 14},
                {"kind": "expr", "f": "@been", "expr": "sad"},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [0.4, 1.6, 15.6], [-2.0, 1.7, 11.0], 56)],
            tags=["lead:hero"],
            texts=[boat_sign(
                lights=[{"word": 0, "f": "@no"}, {"word": 1, "f": "@no"}],
                flashes=[{"word": 0, "f": "@no"}, {"word": 1, "f": "@no"}],
            )],
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("sign", BOAT_SIGN, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 16 it is not a feature, it is a person typing
    sb.add_shot(
        "16",
        set_name="island-night",
        cut=True,
        subject="hero",
        shot="medium",
        figs={
            "hero": actor([0.0, 0.0, 16.5], -52.0, tag="Arlo", look=[4.8, 1.5, 20.2]),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headShake", "f": "@not", "len": 12, "n": 2},
                {"kind": "point", "f": "@person", "len": 18, "target": [6.5, 1.4, 21.5]},
                {"kind": "expr", "f": "@person", "expr": "shock"},
            ],
        },
        raw=mk_raw(
            [
                cam_key(0, [4.8, 2.3, 15.5], [0.1, 1.2, 16.5], 50),
                cam_key("end", [4.3, 2.0, 14.9], [0.1, 1.2, 16.5], 48),
            ],
            tags=["lead:hero"],
            chatHud={"lines": [
                chat_line("@It", "Punch the tree to collect wood.", type_len=26),
            ]},
        ),
        sub_shots=[
            {"shot": "medium", "subject": "hero", "start": 0, "end": "@person",
             "azimuth": 6, "elevation": 8, "fov": 50},
            {"shot": "wide", "subject": "hero", "start": "@person", "end": "end",
             "azimuth": 4, "elevation": 6, "fov": 48},
        ],
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 17 on the mainland, a stranger retypes it
    sb.add_shot(
        "17",
        set_name="mainland-night",
        cut=True,
        subject="typist",
        shot="over_shoulder",
        figs={
            "typist": actor(TYPIST, 180.0, tag="Stranger", look=[0.37, 0.95, -3.45]),
        },
        acts={
            "typist": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "sit", "f": 0, "len": 999},
                {"kind": "tap", "f": "@sits", "len": 14, "target": KEYBOARD},
                {"kind": "tap", "f": "@retyping", "len": 22, "target": KEYBOARD},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [2.05, 1.9, 2.7], [0.35, 1.15, -2.55], 50)],
            tags=["lead:typist"],
            computers=[{
                "at": DESK, "facing": 0, "screen": "chat",
                "chatUser": "Tutorial",
                "chatText": "Punch the tree to collect wood.",
                "promptText": "> typing...",
                "click": [[0, 0], ["@sits", 1], ["@sits+4", 0],
                          ["@retyping", 1], ["@retyping+5", 0],
                          ["@retyping+12", 1], ["@retyping+17", 0],
                          ["@same", 1], ["@same+6", 0]],
            }],
            chatHud={"lines": [
                chat_line(4, "Punch the tree to collect wood.", type_len=56),
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("typist", 0, "end"),
            see_point("monitor", MONITOR, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 18 for four years, to keep him there
    sb.add_shot(
        "18",
        set_name="island-night",
        cut=True,
        subject="hero",
        shot="reaction_closeup",
        figs={
            "hero": actor([0.0, 0.0, 16.0], 0.0, tag="Arlo", look=CABIN_WINDOW),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "headShake", "f": 8, "len": 14, "n": 2},
                {"kind": "headDrop", "f": "@keep", "len": 18},
                {"kind": "expr", "f": 30, "expr": "sad"},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [-0.8, 1.85, 19.0], [0.15, 1.35, 16.1], 42)],
            tags=["lead:hero"],
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 19 Arlo swam out that night
    sb.add_shot(
        "19",
        set_name="sea-night",
        cut=True,
        subject="hero",
        shot="wide",
        figs={
            "hero": actor([0.0, -0.62, 2.8], 0.0, tag="Arlo", look=[0.5, 1.0, 22.0]),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": 4, "len": 20},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [2.2, 2.8, 12.5], [-0.9, 0.6, -8.0], 58)],
            tags=["lead:hero", "airborne:hero@0-end"],
            flows={"hero": [
                {"f": 0, "at": [0.0, -0.62, 2.8], "mode": "swim", "facing": 0.0},
                {"f": "end", "at": [0.0, -0.62, 5.8], "mode": "swim", "facing": 0.0},
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("island", SEA_ISLAND, 0, "end"),
            see_point("water", [1.8, 0.0, 4.0], 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 20 the island is behind him now
    sb.add_shot(
        "20",
        set_name="sea-night",
        cut=True,
        subject="hero",
        shot="high_angle",
        figs={
            "hero": actor([0.0, -0.62, 1.0], 0.0, tag="Arlo", look=[0.6, 2.4, 20.0]),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "armsUp", "f": 10, "len": 20},
                {"kind": "lookUp", "f": 36, "len": 18},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [3.0, 4.0, 12.5], [-0.4, 0.3, -9.0], 56)],
            tags=["lead:hero", "airborne:hero@0-end"],
            flows={"hero": [
                {"f": 0, "at": [0.0, -0.62, 1.0], "mode": "swim", "facing": 0.0},
                {"f": "end", "at": [0.0, -0.62, 2.2], "mode": "swim", "facing": 0.0},
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("island", SEA_ISLAND, 0, "end"),
            see_point("tree", SEA_TREE, 0, "end"),
            see_point("logs", SEA_LOGS, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 21 the voice is still typing
    sb.add_shot(
        "21",
        set_name="mainland-night",
        cut=True,
        subject={"at": [0.37, 1.0, -3.45], "h": 1.4},
        shot="detail",
        figs={},
        acts={},
        raw=mk_raw(
            [cam_key(0, [1.0, 1.35, -0.4], [0.38, 0.98, -3.42], 42)],
            computers=[{
                "at": DESK, "facing": 0, "screen": "chat",
                "chatUser": "Tutorial",
                "chatText": "Punch the tree to collect wood.",
                "promptText": "> typing...",
                "click": [[0, 0], [10, 1], [15, 0], [24, 1], [29, 0],
                          [38, 1], [43, 0], [52, 1], [57, 0],
                          [66, 1], [71, 0], [80, 1], [84, 0]],
            }],
            chatHud={"lines": [
                chat_line(0, "Punch the tree to collect wood.", type_len=52),
            ]},
        ),
        compose={"open": False, "see": [
            see_point("monitor", MONITOR, 0, "end"),
            see_point("keyboard", KEYBOARD, 0, "end"),
        ]},
        fit=False,
    )

    # ================================================================ 22 nothing on the island changed
    sb.add_shot(
        "22",
        set_name="sea-night",
        cut=True,
        subject="hero",
        shot="medium",
        figs={
            "hero": actor([0.0, -0.62, 1.4], 0.0, tag="Arlo", look=[2.0, 1.8, 9.8]),
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": 4, "len": 26},
                {"kind": "wave", "f": "@Subscribe", "len": 20},
            ],
        },
        raw=mk_raw(
            [cam_key(0, [2.0, 2.2, 9.8], [-0.5, 0.5, -10.0], 54)],
            tags=["lead:hero", "airborne:hero@0-end"],
            flows={"hero": [
                {"f": 0, "at": [0.0, -0.62, 1.4], "mode": "swim", "facing": 0.0},
                {"f": "end", "at": [0.0, -0.62, 2.2], "mode": "swim", "facing": 0.0},
            ]},
            endToast={"f": "@Subscribe", "text": "Subscribed"},
        ),
        compose={"open": False, "see": [
            see_fig("hero", 0, "end"),
            see_point("island", SEA_ISLAND, 0, "end"),
            see_point("tree", SEA_TREE, 0, "end"),
            see_point("logs", SEA_LOGS, 0, "end"),
        ]},
        fit=False,
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
