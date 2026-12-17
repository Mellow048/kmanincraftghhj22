#!/usr/bin/env python3
"""Shot choreography builder for `the-player-who-dug-a-hole-in-spawn` (27 shots, 5 beats)."""
from __future__ import annotations

import copy
import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

CAST = {
    "milo": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "kai": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
    "owner": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
    "friend1": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "friend2": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
    "friend3": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
}

HOLE_CENTER = [0.0, 0.0, 4.0]
HOLE_CELLS = [(x, -1, z) for x in (-1, 0) for z in (3, 4)]

KAI_SIGN = {
    "at": [1.5, 0.0, 2.4],
    "facing": 0,
    "text": "Mole hole.\nKeep out.",
    "w": 1.55,
    "h": 0.82,
    "post": 1.25,
    "planks": "block/oak_planks",
    "lit": [[0, 1.0]],
}
NEW_SIGN = {
    "at": [2.0, 0.0, 2.3],
    "facing": 0,
    "text": "Milo's Place\nWelcome home.",
    "w": 1.5,
    "h": 0.9,
    "post": 1.25,
    "planks": "block/oak_planks",
    "lit": [[0, 1.0]],
}
OLD_SIGN = {
    "at": [0.5, 1.75, -4.94],
    "facing": 0,
    "text": "For everyone",
    "w": 2.4,
    "h": 0.86,
    "post": 0,
    "planks": "block/oak_planks",
    "lit": [[0, 1.0]],
}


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


def stone_plug(hide_at=None):
    path = [{"f": 0, "at": [0.0, -1.0, 4.0], "facing": 0.0}]
    if hide_at is not None:
        path.append({"f": hide_at, "at": [0.0, -1.0, 4.0], "facing": 0.0, "hidden": True})
    return {"path": path, "boxes": [{"size": [2.0, 1.0, 2.0], "off": [0, 0, 0], "tex": "block/smooth_stone"}], "f0": 0, "shadow": True}


def beds():
    return [
        visible_bed([-3.6, 0.0, -4.0], facing=0.0),
        visible_bed([-1.2, 0.0, -4.0], facing=0.0),
        visible_bed([1.2, 0.0, -4.0], facing=0.0),
        visible_bed([3.6, 0.0, -4.0], facing=0.0),
        visible_bed([-3.4, 0.0, -1.4], facing=90.0),
        visible_bed([-3.4, 0.0, 1.0], facing=90.0),
        visible_bed([3.4, 0.0, -1.4], facing=-90.0),
        visible_bed([3.4, 0.0, 1.0], facing=-90.0),
    ]


def chest(open_):
    return {"at": [0.0, 0.0, -3.0], "facing": "south", "open": open_}


def hole_wave(frames, frm="air", to="base"):
    return {"cells": [[x, y, z, frames[i]] for i, (x, y, z) in enumerate(HOLE_CELLS)],
            "from": frm, "to": to, "gap": 2}


def roof_fire(timed=False, word=None):
    pts = [(-1, 5, -6), (0, 5, -6), (-1, 5, -5), (0, 5, -5),
           (-2, 4, -4), (-1, 4, -4), (0, 4, -4), (1, 4, -4), (-2, 4, -5)]
    offs = [0, 2, 3, 4, 5, 6, 7, 8, 9]
    if timed:
        cells = [[x, y, z, f"{word}+{offs[i]}"] for i, (x, y, z) in enumerate(pts)]
        return {"cells": cells, "life": 999, "h": 1.2, "light": 1.6, "smoke": True}
    return {"cells": [[x, y, z] for x, y, z in pts], "f0": 0, "f1": 0, "life": 999, "h": 1.2, "light": 1.6, "smoke": True}


def ring_fire(timed=False):
    pts = []
    for x in range(-2, 3):
        for z in range(4, 9):
            if max(abs(x), abs(z - 6)) != 2:
                continue
            if (x, z) in ((-1, 4), (0, 4)):
                continue
            pts.append((x, -1, z))
    if timed:
        cells = [[x, y, z, i] for i, (x, y, z) in enumerate(pts)]
    else:
        cells = [[x, y, z] for (x, y, z) in pts]
    return {"cells": cells, "f0": 0, "f1": 0, "life": 999, "h": 1.15, "light": 1.5, "smoke": True}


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



def with_holds(keys):
    """Add a hold key one frame before each cut so the camera doesn't blend into the next setup."""
    out = []
    for k in keys:
        if k.get("cut") and out:
            prev = out[-1]
            f = k["f"]
            if isinstance(f, str):
                import re
                m = re.fullmatch(r"(end|mid|@[\w'\-.]+(?:#\d+)?)\s*([+-]\s*\d+)?", f.strip())
                base = m.group(1)
                off = int(m.group(2).replace(" ", "")) if m.group(2) else 0
                fh = f"{base} {off - 1:+d}"
            else:
                fh = max(0, int(f) - 1)
            h = {kk: vv for kk, vv in prev.items() if kk != "cut"}
            h["f"] = fh
            h["ease"] = prev.get("ease", "inOut")
            out.append(h)
        out.append(k)
    return out

def build_autokey(proj_dir: Path) -> None:
    sb = ShotBuilder("server-lore", cast=CAST, default_set="spawn", slug=proj_dir.name)
    _orig_add_shot = sb.add_shot
    def _add_shot(*args, **kwargs):
        raw = kwargs.get("raw")
        if isinstance(raw, dict) and isinstance(raw.get("cam"), list):
            raw["cam"] = with_holds(raw["cam"])
        return _orig_add_shot(*args, **kwargs)
    sb.add_shot = _add_shot

    # ---------------------------------------------------------------- 01 HOOK: every day Milo digs a secret hole in spawn
    sb.add_shot(
        "01",
        set_name="spawn",
        subject="milo",
        shot="wide",
        figs={
            "milo": actor([0.0, 0.0, 2.2], 0.0, tag="Milo", look=[0.0, 0.3, 4.0]),
            "kai": actor([1.8, 0.0, 3.3], FACE([1.8, 0.0, 3.3], HOLE_CENTER), tag="Kai", look=[0.0, 0.4, 4.0]),
            "friend1": actor([-1.8, 0.0, 3.5], FACE([-1.8, 0.0, 3.5], HOLE_CENTER), tag="Sunny", look=[0.0, 0.4, 4.0]),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "mine", "f": 0, "len": 9999, "target": [0.0, 0.15, 3.8]},
                {"kind": "headShake", "f": "@dug", "len": 14, "n": 2},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "point", "f": "@hole", "len": 24, "target": [0.0, 0.2, 4.0]},
            ],
            "friend1": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "point", "f": "@hole", "len": 24, "target": [0.0, 0.2, 4.0]},
            ],
        },
        raw={
            "tags": ["montage"],
            "held": {"milo": [{"f": 0, "item": "wooden_shovel"}]},
            "bursts": [burst("@dug", [0.0, 0.35, 3.9], ["#94a3b8", "#cbd5e1", "#64748b"], n=18, speed=1.2, size=0.14)],
            "shake": [{"f": "@dug", "amp": 0.14, "len": 8}],
            "cam": [
                cam_key(0, [0.0, 2.4, 12.2], [0.2, 0.8, 3.9], 56),
                cam_key("@secret", [0.9, 1.7, 8.6], [0.1, 0.85, 3.2], 46, cut=True),
                cam_key("end", [0.82, 1.68, 8.4], [0.1, 0.85, 3.2], 46),
            ],
        },
        sub_shots=[
            sub("wide", "two:milo,kai", 0, "@secret", -4, 10, 54),
            sub("medium", "milo", "@secret", "end", 14, 4, 46, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("milo", 0, "end"),
            see_fig("kai", 0, "@secret - 1"),
            see_fig("friend1", 0, "@secret - 1"),
        ]},
    )

    # ---------------------------------------------------------------- 02 HOOK: Milo climbs down with a lantern and hides
    sb.add_shot(
        "02",
        set_name="spawn",
        cut=True,
        subject="two:milo,kai",
        shot="high_angle",
        figs={
            "milo": actor([0.0, 0.0, 2.2], 0.0, tag="Milo", look=[0.0, 0.4, 4.0], keys=[
                {"f": 0, "at": [0.0, 0.0, 2.2]},
                {"f": "@climbed", "at": [0.0, 0.0, 3.6]},
                {"f": "@lantern", "at": [0.0, -1.2, 3.6]},
                {"f": "@hid - 2", "at": [0.0, -3.0, 3.6]},
                {"f": "@hid + 2", "at": [0.0, -3.0, 3.6], "hidden": True},
            ]),
            "kai": actor([1.8, 0.0, 3.6], FACE([1.8, 0.0, 3.6], HOLE_CENTER), tag="Kai", look=[0.0, 0.2, 4.0]),
            "friend1": actor([-1.8, 0.0, 3.6], FACE([-1.8, 0.0, 3.6], HOLE_CENTER), tag="Sunny", look=[0.0, 0.2, 4.0]),
        },
        acts={
            "milo": [{"kind": "expr", "f": 0, "expr": "happy"}],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "point", "f": "@climbed", "len": 24, "target": [0.0, 0.2, 4.0]},
                {"kind": "headShake", "f": "@hid", "len": 14, "n": 2},
            ],
            "friend1": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "point", "f": "@climbed", "len": 24, "target": [0.0, 0.2, 4.0]},
            ],
        },
        raw={
            "tags": ["airborne:milo@0-end"],
            "held": {"milo": [{"f": 0, "item": "lantern"}]},
            "cam": [
                cam_key(0, [0.3, 5.6, 8.2], [0.0, -0.3, 4.0], 62),
                cam_key("@hid", [2.9, 1.55, 7.6], [1.75, 1.3, 3.5], 44, cut=True),
                cam_key("end", [2.75, 1.55, 7.5], [1.75, 1.3, 3.5], 44),
            ],
        },
        sub_shots=[
            sub("high_angle", "two:milo,kai", 0, "@hid", -8, 40, 62),
            sub("two_shot", "kai", "@hid", "end", 20, 12, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("milo", 0, "@hid"),
            see_fig("kai", 0, "end"),
            see_fig("friend1", 0, "@hid"),
        ]},
    )

    # ---------------------------------------------------------------- 03 MOCK: the whole server starts calling him the Mole
    sb.add_shot(
        "03",
        set_name="spawn",
        cut=True,
        subject="milo",
        shot="two_shot",
        figs={
            "milo": actor([0.0, 0.0, 2.4], 0.0, tag="Milo", look=[0.0, 0.4, 4.0]),
            "kai": actor([1.85, 0.0, 2.4], FACE([1.85, 0.0, 2.4], [0.0, 1.2, 2.5]), tag="Kai", look=[0.0, 1.2, 2.5]),
            "friend1": actor([-1.8, 0.0, 2.4], FACE([-1.8, 0.0, 2.4], [0.0, 1.2, 2.5]), tag="Sunny", look=[0.0, 1.2, 2.5]),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headDrop", "f": "@Mole", "len": 24},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "point", "f": "@Mole", "len": 24, "target": [0.0, 1.2, 2.5]},
            ],
            "friend1": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "point", "f": "@Mole", "len": 24, "target": [0.0, 1.2, 2.5]},
            ],
        },
        raw={
            "chatHud": {"lines": [
                hud_line("@server", "lol he lives in a hole", sender="Kai", sender_color="#fca5a5", type_len=24),
                hud_line("@calling", "THE MOLE", sender="Sunny", sender_color="#fde047", type_len=16),
            ]},
            "cam": [
                cam_key(0, [0.3, 2.2, 11.0], [0.1, 0.95, 2.9], 54),
                cam_key("@calling", [0.55, 1.55, 6.4], [0.0, 1.25, 2.5], 44, cut=True),
                cam_key("end", [0.55, 1.55, 6.3], [0.0, 1.25, 2.5], 44),
            ],
        },
        sub_shots=[
            sub("two_shot", "two:milo,kai", 0, "@calling", 4, 8, 54),
            sub("closeup", "milo", "@calling", "end", -10, 4, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("milo", 0, "end"),
            see_fig("kai", 0, "@calling - 1"),
            see_fig("friend1", 0, "@calling - 1"),
        ]},
    )

    # ---------------------------------------------------------------- 04 MOCK: Kai types, why do you keep digging like a mole?
    sb.add_shot(
        "04",
        set_name="spawn",
        cut=True,
        subject="milo",
        shot="medium",
        figs={
            "kai": actor([1.85, 0.0, 5.6], -15.0, tag="Kai"),
            "milo": actor([0.2, 0.0, 2.3], FACE([0.2, 0.0, 2.3], [1.85, 1.2, 5.6]), tag="Milo", look=[1.85, 1.2, 5.6]),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": "@typed", "len": 50},
                {"kind": "tap", "f": "@typed", "len": 10},
            ],
            "milo": [
                {"kind": "expr", "f": "@digging", "expr": "sad"},
                {"kind": "mine", "f": "@digging", "len": 18, "target": [0.1, 0.2, 3.6]},
                {"kind": "headDrop", "f": "@mole", "len": 18},
            ],
        },
        raw={
            "held": {"milo": [{"f": 0, "item": "wooden_shovel"}]},
            "chatHud": {"lines": [
                hud_line("@typed", "why do you keep digging like a mole?", sender="Kai", sender_color="#fca5a5", type_len=38),
            ]},
            "cam": [
                cam_key(0, [1.45, 1.8, 10.2], [1.4, 1.15, 3.8], 54),
                cam_key("@typed", [1.38, 1.75, 9.8], [1.38, 1.15, 3.7], 52),
                cam_key("@digging", [0.0, 1.55, 6.6], [0.2, 1.25, 2.3], 42, cut=True),
                cam_key("end", [-0.02, 1.55, 6.4], [0.2, 1.25, 2.3], 42),
            ],
        },
        sub_shots=[
            sub("medium", "kai", 0, "@digging", 6, 8, 52),
            sub("reaction_closeup", "milo", "@digging", "end", -8, 4, 42, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "@digging - 1"),
            see_fig("milo", 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 05 MOCK: Kai fills the hole with stone and a sign
    sb.add_shot(
        "05",
        set_name="spawn-dusk",
        cut=True,
        subject="kai",
        shot="wide",
        figs={
            "kai": actor([0.55, 0.0, 2.2], -30.0, tag="Kai"),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "place", "f": "@filled", "len": 18, "target": [0.05, 0.15, 3.8]},
                {"kind": "place", "f": "@sign - 10", "len": 18, "target": [1.5, 1.66, 2.4]},
                {"kind": "point", "f": "@sign", "len": 20, "target": [1.5, 1.66, 2.4]},
            ],
        },
        raw={
            "waves": [hole_wave(["@filled+0", "@filled+2", "@filled+4", "@filled+6"], frm="air", to="base")],
            "signs": [sign(KAI_SIGN, appear="@sign - 8")],
            "bursts": [burst("@filled", [0.0, 0.2, 4.0], ["#94a3b8", "#cbd5e1", "#64748b"], n=14, speed=1.2, size=0.12)],
            "shake": [{"f": "@filled", "amp": 0.18, "len": 10}],
            "cam": [
                cam_key(0, [0.9, 2.0, 9.8], [1.0, 1.15, 4.0], 54),
                cam_key("@filled", [0.45, 2.15, 9.6], [0.95, 1.05, 4.0], 52, cut=True),
                cam_key("end", [0.35, 2.15, 9.4], [0.95, 1.05, 4.0], 52),
            ],
        },
        sub_shots=[
            sub("three_quarter", "kai", 0, "@filled", 8, 10, 54),
            sub("wide", "kai", "@filled", "end", -12, 18, 52, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "end"),
            see_point("hole", [0.2, 0.2, 4.0], 0, "@filled"),
            see_point("sign", [1.5, 1.66, 2.4], "@sign - 8", "end"),
        ]},
    )

    # ---------------------------------------------------------------- 06 MOCK: the wooden sign says Mole hole. Keep out.
    sb.add_shot(
        "06",
        set_name="spawn-dusk",
        cut=True,
        subject="kai",
        shot="prop_closeup",
        figs={
            "kai": actor([0.35, 0.0, 2.3], FACE([0.35, 0.0, 2.3], [1.5, 1.66, 2.4]), tag="Kai", look=[1.5, 1.66, 2.4]),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "present", "f": "@said", "len": 22, "target": [1.5, 1.66, 2.4]},
                {"kind": "nod", "f": "@out", "n": 2},
            ],
        },
        raw={
            "signs": [sign(KAI_SIGN)],
            "cam": [
                cam_key(0, [1.2, 1.8, 8.2], [1.05, 1.45, 2.6], 50),
                cam_key("@Mole", [1.15, 1.05, 7.8], [1.3, 1.75, 2.55], 46, cut=True),
                cam_key("end", [1.1, 1.05, 7.65], [1.3, 1.75, 2.55], 46),
            ],
        },
        sub_shots=[
            sub("prop_closeup", "kai", 0, "@Mole", 6, 4, 50),
            sub("low_angle", "kai", "@Mole", "end", -12, 2, 46, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "end"),
            see_point("sign", [1.5, 1.66, 2.4], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 07 MOCK: Milo reads it, wipes his tears, logs off
    sb.add_shot(
        "07",
        set_name="spawn-night",
        cut=True,
        subject="milo",
        shot="closeup",
        figs={
            "milo": actor([-1.2, 0.0, 4.6], FACE([-1.2, 0.0, 4.6], [1.5, 1.66, 2.4]), tag="Milo", look=[1.5, 1.66, 2.4], keys=[
                {"f": 0, "at": [-1.2, 0.0, 4.6]},
                {"f": "@off", "at": [-1.2, 0.0, 4.6], "hidden": True},
            ]),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "wipeBrow", "f": "@wiped", "len": 20},
                {"kind": "headDrop", "f": "@tears", "len": 25},
            ],
        },
        raw={
            "tags": ["held_beat"],
            "signs": [sign(KAI_SIGN)],
            "blockProps": [stone_plug()],
            "bursts": [burst("@off", [-1.2, 1.0, 4.6], ["#ffffff", "#cbd5e1", "#e2e8f0"], n=16, speed=1.0, size=0.14)],
            "chatHud": {"lines": [
                hud_line("@logged", "Milo left the game", color="#ffff6e"),
            ]},
            "cam": [
                cam_key(0, [2.2, 1.85, 10.2], [-0.1, 1.25, 3.5], 54),
                cam_key("@wiped", [1.5, 1.65, 8.9], [-1.0, 1.35, 4.9], 44, cut=True),
                cam_key("end", [1.42, 1.65, 8.75], [-1.0, 1.35, 4.9], 44),
            ],
        },
        sub_shots=[
            sub("closeup", "milo", 0, "@wiped", 10, 6, 54),
            sub("medium", "milo", "@wiped", "end", -12, 12, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("milo", 0, "@off - 2"),
            see_point("sign", [1.5, 1.66, 2.4], 0, "@wiped"),
        ]},
    )

    # ---------------------------------------------------------------- 08 SECRET: the owner remembers the glowing lantern
    sb.add_shot(
        "08",
        set_name="spawn-night",
        cut=True,
        subject="owner",
        shot="three_quarter",
        figs={
            "owner": actor([-0.35, 0.0, 2.25], 0.0, tag="Owner", look=[0.0, 0.2, 4.0]),
        },
        acts={
            "owner": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookUp", "f": "@remembered", "len": 22},
                {"kind": "point", "f": "@glowing", "len": 26, "target": [0.0, 0.2, 4.0]},
            ],
        },
        raw={
            "signs": [sign(KAI_SIGN)],
            "blockProps": [stone_plug()],
            "held": {"owner": [{"f": 0, "item": "lantern"}]},
            "bursts": [burst("@glowing", [0.2, 0.6, 4.0], ["#ffd84d", "#fef3c7", "#f59e0b"], n=16, speed=0.8, size=0.1)],
            "cam": [
                cam_key(0, [0.9, 1.9, 9.2], [0.0, 1.05, 3.0], 52),
                cam_key("@remembered", [0.78, 1.86, 8.9], [-0.02, 1.05, 3.0], 50),
                cam_key("@glowing", [0.25, 1.6, 6.0], [-0.35, 1.25, 2.4], 44, cut=True),
                cam_key("end", [0.2, 1.58, 5.85], [-0.35, 1.25, 2.4], 44),
            ],
        },
        sub_shots=[
            sub("three_quarter", "owner", 0, "@glowing", 8, 8, 52),
            sub("medium", "owner", "@glowing", "end", -10, 4, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("owner", 0, "end"),
            see_point("hole", [0.0, 0.2, 4.0], 0, "@glowing - 1"),
        ]},
    )

    # ---------------------------------------------------------------- 09 SECRET: the owner moves the stone and climbs down alone
    sb.add_shot(
        "09",
        set_name="spawn-night",
        cut=True,
        subject="owner",
        shot="high_angle",
        figs={
            "owner": actor([0.2, 0.0, 2.2], 0.0, tag="Owner", look=[0.0, 0.2, 4.0], keys=[
                {"f": 0, "at": [0.2, 0.0, 2.2]},
                {"f": "@moved", "at": [0.15, 0.0, 2.8]},
                {"f": "@stone", "at": [0.15, 0.0, 3.65]},
                {"f": "@climbed", "at": [0.15, -0.9, 3.65]},
                {"f": "@down", "at": [0.15, -1.8, 3.65]},
                {"f": "@alone", "at": [0.15, -3.0, 3.65]},
            ]),
        },
        acts={
            "owner": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@moved", "len": 16, "target": [0.0, 0.15, 3.4]},
                {"kind": "lift", "f": "@moved", "len": 18},
                {"kind": "crouch", "f": "@climbed", "len": 22},
            ],
        },
        raw={
            "tags": ["airborne:owner@0-end"],
            "held": {"owner": [{"f": 0, "item": "lantern"}]},
            "signs": [sign(KAI_SIGN)],
            "blockProps": [stone_plug("@moved")],
            "waves": [hole_wave(["@moved+0", "@moved+2", "@moved+4", "@moved+6"], frm="spawn-dusk", to="base")],
            "bursts": [burst("@moved", [0.0, 0.1, 4.0], ["#94a3b8", "#cbd5e1", "#64748b"], n=14, speed=1.0, size=0.12)],
            "shake": [{"f": "@moved", "amp": 0.16, "len": 10}],
            "cam": [
                cam_key(0, [1.6, 5.6, 7.6], [0.5, 0.0, 3.9], 56),
                cam_key("@moved", [1.5, 5.5, 7.5], [0.48, 0.0, 3.9], 56),
                cam_key("@stone", [1.25, 5.0, 7.0], [0.3, -0.5, 3.8], 54, cut=True),
                cam_key("end", [1.2, 4.95, 6.9], [0.3, -0.5, 3.8], 54),
            ],
        },
        sub_shots=[
            sub("high_angle", "owner", 0, "@stone", 6, 42, 56),
            sub("medium", "owner", "@stone", "end", -8, 10, 54, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("owner", 0, "end"),
            see_point("hole", [0.2, 0.1, 4.0], "@moved", "end"),
        ]},
    )

    # ---------------------------------------------------------------- 10 SECRET: under spawn is a warm room full of lanterns
    sb.add_shot(
        "10",
        set_name="bunker",
        cut=True,
        subject="owner",
        shot="establishing",
        figs={
            "owner": actor([1.0, 0.0, 1.5], 6.0, tag="Owner"),
        },
        acts={
            "owner": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "lookUp", "f": "@warm", "len": 22},
                {"kind": "present", "f": "@lanterns", "len": 28},
                {"kind": "nod", "f": "@full", "n": 2},
            ],
        },
        raw={
            "held": {"owner": [{"f": 0, "item": "lantern"}]},
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(0)],
            "cam": [
                cam_key(0, [0.2, 1.85, 7.2], [0.3, 1.2, -1.2], 58),
                cam_key("@lanterns", [0.55, 1.7, 6.5], [0.3, 1.3, -2.6], 54, cut=True),
                cam_key("end", [0.55, 1.65, 6.3], [0.3, 1.3, -2.6], 54),
            ],
        },
        sub_shots=[
            sub("establishing", "owner", 0, "@lanterns", 0, 8, 58),
            sub("wide", "owner", "@lanterns", "end", -12, 14, 54, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("owner", 0, "end"),
            see_point("sign", [0.5, 2.18, -4.94], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 11 SECRET: eight little beds, one for every friend
    sb.add_shot(
        "11",
        set_name="bunker",
        cut=True,
        subject="owner",
        shot="high_angle",
        figs={
            "owner": actor([-1.4, 0.0, 1.6], -90.0, tag="Owner", keys=[
                {"f": 0, "at": [-1.4, 0.0, 1.6]},
                {"f": "@beds", "at": [-0.2, 0.0, 1.6]},
                {"f": "@friend", "at": [1.3, 0.0, 1.6]},
            ]),
        },
        acts={
            "owner": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "present", "f": "@beds", "len": 30},
                {"kind": "nod", "f": "@one", "n": 2},
            ],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(0)],
            "cam": [
                cam_key(0, [0.0, 2.95, 8.5], [0.0, 0.35, -2.0], 76),
                cam_key("@walls", [0.0, 2.55, 7.8], [0.15, 0.5, -1.6], 64, cut=True),
                cam_key("end", [0.0, 2.5, 7.7], [0.15, 0.5, -1.6], 64),
            ],
        },
        sub_shots=[
            sub("high_angle", "owner", 0, "@walls", 0, 22, 76),
            sub("wide", "owner", "@walls", "end", -10, 16, 64, cut=True),
        ],
        compose={"open": False, "see": [see_fig("owner", 0, "end")]},
    )

    # ---------------------------------------------------------------- 12 SECRET: a chest full of bread and a sign For everyone
    sb.add_shot(
        "12",
        set_name="bunker",
        cut=True,
        subject="owner",
        shot="prop_closeup",
        figs={
            "owner": actor([-0.9, 0.0, -2.3], -90.0, tag="Owner", look=[0.4, 0.9, -2.4]),
        },
        acts={
            "owner": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "reach", "f": "@chest", "len": 16, "target": [0.2, 0.85, -2.3]},
                {"kind": "present", "f": "@everyone", "len": 24},
                {"kind": "nod", "f": "@everyone", "n": 2},
            ],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest([[0, 0], ["@chest", 1]])],
            "items": [{"item": "bread", "f": "@bread", "from": [0.45, 0.95, -2.2], "land": [1.35, 0.0, -1.6], "toss": 12}],
            "cam": [
                cam_key(0, [0.35, 1.78, 5.75], [0.35, 0.12, -1.7], 48),
                cam_key("@bread", [0.38, 1.55, 4.5], [0.3, 0.15, -1.9], 48, cut=True),
                cam_key("end", [0.34, 1.5, 4.3], [0.3, 0.15, -1.9], 48),
            ],
        },
        sub_shots=[
            sub("wide", "owner", 0, "@bread", 0, 8, 48),
            sub("prop_closeup", "owner", "@bread", "end", -14, 3, 48, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("owner", 0, "end"),
            see_point("chest", [0.5, 0.7, -2.5], 0, "end"),
            see_point("bread", [1.35, 0.2, -1.6], "@bread", "end"),
            see_point("sign", [0.5, 2.18, -4.94], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 13 SECRET: Milo wasn't digging a hole, he was building a home
    sb.add_shot(
        "13",
        set_name="bunker",
        cut=True,
        subject="owner",
        shot="wide",
        figs={
            "owner": actor([0.0, 0.0, 0.0], -20.0, tag="Owner", keys=[
                {"f": 0, "at": [0.0, 0.0, 0.0]},
                {"f": "@building", "at": [0.25, 0.0, 0.7]},
                {"f": "@home", "at": [0.4, 0.0, 1.0]},
            ]),
        },
        acts={
            "owner": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "present", "f": "@building", "len": 24},
                {"kind": "nod", "f": "@home", "n": 2},
            ],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(0)],
            "cam": [
                cam_key(0, [0.05, 2.05, 7.0], [0.05, 0.05, -2.0], 58),
                cam_key("@building", [1.3, 1.65, 6.2], [0.58, 0.25, -0.2], 48, cut=True),
                cam_key("end", [1.2, 1.6, 6.0], [0.58, 0.25, -0.2], 48),
            ],
        },
        sub_shots=[
            sub("wide", "owner", 0, "@building", 0, 16, 58),
            sub("three_quarter", "owner", "@building", "end", 14, 8, 48, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("owner", 0, "end"),
            see_point("sign", [0.5, 2.18, -4.94], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 14 SECRET: he was just too shy to invite anyone inside
    sb.add_shot(
        "14",
        set_name="bunker",
        cut=True,
        subject="owner",
        shot="medium",
        figs={
            "owner": actor([-0.6, 0.0, -0.6], 0.0, tag="Owner"),
        },
        acts={
            "owner": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "sigh", "f": "@shy", "len": 24},
                {"kind": "headDrop", "f": "@shy + 4", "len": 26},
                {"kind": "lookUp", "f": "@inside", "len": 22},
                {"kind": "present", "f": "@inside", "len": 24},
                {"kind": "nod", "f": "@inside", "n": 2},
            ],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(0)],
            "cam": [
                cam_key(0, [-0.35, 1.7, 4.6], [-0.3, 1.15, -1.4], 47),
                cam_key("@shy", [-0.45, 1.62, 3.9], [-0.55, 1.35, -0.6], 40, cut=True),
                cam_key("end", [-0.45, 1.58, 3.75], [-0.55, 1.35, -0.6], 40),
            ],
        },
        sub_shots=[
            sub("medium", "owner", 0, "@shy", 4, 6, 47),
            sub("closeup", "owner", "@shy", "end", -10, 2, 40, cut=True),
        ],
        compose={"open": False, "see": [see_fig("owner", 0, "end")]},
    )

    # ---------------------------------------------------------------- 15 STORM: lightning hits the roof above spawn
    sb.add_shot(
        "15",
        set_name="spawn-storm",
        cut=True,
        subject="group:kai,friend1,friend2",
        shot="wide",
        figs={
            "kai": actor([-1.45, 0.0, 5.2], 0.0, tag="Kai"),
            "friend1": actor([0.35, 0.0, 5.6], 0.0, tag="Sunny"),
            "friend2": actor([1.6, 0.0, 5.3], 0.0, tag="Alex"),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "panicJump", "f": "@hit", "len": 14},
                {"kind": "scream", "f": "@hit", "len": 18},
                {"kind": "armsUp", "f": "@hit + 6", "len": 20},
            ],
            "friend1": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "scream", "f": "@hit", "len": 16},
                {"kind": "armsUp", "f": "@hit", "len": 22},
            ],
            "friend2": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "panicJump", "f": "@hit", "len": 14},
                {"kind": "armsUp", "f": "@hit", "len": 22},
            ],
        },
        raw={
            "storm": {"keys": [[0, 0.75], ["@hit", 0.85], ["end", 1.0]], "rain": 0.85},
            "bolts": [{"f": "@hit", "to": [-0.5, 5.4, -3.5], "from": [-1.5, 30.0, -2.5], "seed": 3, "flash": 1.0, "glow": 9, "shake": False}],
            "fires": [roof_fire(True, "@hit")],
            "shake": [{"f": "@hit", "amp": 0.25, "len": 12}],
            "cam": [
                cam_key(0, [0.0, 2.2, 12.6], [0.0, 2.1, -1.0], 56),
                cam_key("@hit", [0.3, 1.6, 12.4], [0.05, 1.5, -1.0], 54, cut=True),
                cam_key("end", [0.3, 1.55, 12.2], [0.05, 1.5, -1.0], 54),
            ],
        },
        sub_shots=[
            sub("wide", "group:kai,friend1,friend2", 0, "@hit", 0, 12, 56),
            sub("low_angle", "two:kai,friend1", "@hit", "end", 8, 4, 54, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "end"),
            see_fig("friend1", 0, "end"),
            see_fig("friend2", 0, "end"),
            see_point("roof", [-0.5, 5.45, -3.55], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 16 STORM: fire spreads across the plaza, Kai is trapped
    sb.add_shot(
        "16",
        set_name="spawn-storm",
        cut=True,
        subject="kai",
        shot="two_shot",
        figs={
            "kai": actor([0.5, 0.0, 6.5], 0.0, tag="Kai"),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "panicJump", "f": "@Fire", "len": 14},
                {"kind": "scream", "f": "@Fire", "len": 18},
                {"kind": "armsUp", "f": "@spread", "len": 22},
                {"kind": "crouch", "f": "@trapped", "len": 16},
                {"kind": "headGrab", "f": "@trapped", "len": 16},
            ],
        },
        raw={
            "storm": {"keys": [[0, 1.0]], "rain": 0.85},
            "fires": [roof_fire(False), ring_fire(True)],
            "cam": [
                cam_key(0, [0.5, 1.8, 11.2], [0.5, 1.0, 6.2], 54),
                cam_key("@trapped", [0.5, 3.8, 12.2], [0.5, 0.35, 6.4], 58, cut=True),
                cam_key("end", [0.5, 3.85, 12.3], [0.5, 0.35, 6.4], 58),
            ],
        },
        sub_shots=[
            sub("two_shot", "kai", 0, "@trapped", -6, 8, 54),
            sub("high_angle", "kai", "@trapped", "end", 10, 26, 58, cut=True),
        ],
        compose={"open": False, "see": [see_fig("kai", 0, "end")]},
    )

    # ---------------------------------------------------------------- 17 STORM: Milo logs back in to get his favorite lantern
    sb.add_shot(
        "17",
        set_name="spawn-storm",
        cut=True,
        subject="milo",
        shot="medium",
        figs={
            "milo": actor([3.4, 0.0, 5.6], 55.0, tag="Milo", look=[0.8, 1.2, 6.5]),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@get", "expr": "angry"},
                {"kind": "present", "f": "@lantern", "len": 20},
            ],
        },
        raw={
            "held": {"milo": [{"f": 0, "item": "lantern"}]},
            "storm": {"keys": [[0, 1.0]], "rain": 0.85},
            "fires": [roof_fire(False), ring_fire(False)],
            "chatHud": {"lines": [hud_line("@logged", "Milo joined the game", color="#ffff6e")]},
            "cam": [
                cam_key(0, [3.8, 1.78, 10.0], [3.35, 1.15, 5.8], 48),
                cam_key("@get", [3.75, 1.1, 8.8], [3.35, 1.35, 5.6], 46, cut=True),
                cam_key("end", [3.7, 1.1, 8.65], [3.35, 1.35, 5.6], 46),
            ],
        },
        sub_shots=[
            sub("medium", "milo", 0, "@get", -10, 6, 48),
            sub("low_angle", "milo", "@get", "end", 12, 2, 46, cut=True),
        ],
        compose={"open": False, "see": [see_fig("milo", 0, "end")]},
    )

    # ---------------------------------------------------------------- 18 STORM: Milo sees Kai through the smoke, does not run
    sb.add_shot(
        "18",
        set_name="spawn-storm",
        cut=True,
        subject="milo",
        shot="two_shot",
        figs={
            "milo": actor([-0.6, 0.0, 6.6], FACE([-0.6, 0.0, 6.6], [0.8, 1.2, 6.5]), tag="Milo", look=[0.8, 1.2, 6.5], keys=[
                {"f": 0, "at": [-0.6, 0.0, 6.6]},
                {"f": "@away", "at": [-0.2, 0.0, 6.6]},
            ]),
            "kai": actor([0.8, 0.0, 6.5], 0.0, tag="Kai"),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@Kai", "len": 20, "target": [0.8, 1.2, 6.5]},
                {"kind": "nod", "f": "@away", "n": 2},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "armsUp", "f": 0, "len": 22},
                {"kind": "panicJump", "f": "@smoke", "len": 14},
                {"kind": "scream", "f": "@smoke", "len": 18},
                {"kind": "crouch", "f": "@smoke", "len": 20},
            ],
        },
        raw={
            "storm": {"keys": [[0, 1.0]], "rain": 0.85},
            "fires": [roof_fire(False), ring_fire(False)],
            "cam": [
                cam_key(0, [0.2, 2.05, 11.6], [0.0, 1.05, 6.6], 50),
                cam_key("@smoke", [0.6, 1.55, 9.6], [-0.45, 1.3, 6.7], 44, cut=True),
                cam_key("end", [0.55, 1.55, 9.45], [-0.45, 1.3, 6.7], 44),
            ],
        },
        sub_shots=[
            sub("two_shot", "two:milo,kai", 0, "@smoke", 4, 6, 50),
            sub("closeup", "milo", "@smoke", "end", -8, 4, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("milo", 0, "end"),
            see_fig("kai", 0, "@smoke - 1"),
        ]},
    )

    # ---------------------------------------------------------------- 19 STORM: Milo swings his shovel and breaks the stone open
    sb.add_shot(
        "19",
        set_name="spawn-storm",
        cut=True,
        subject="milo",
        shot="low_angle",
        figs={
            "milo": actor([0.0, 0.0, 2.2], 0.0, tag="Milo", look=[0.0, 0.2, 3.9]),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": 0, "expr": "angry"},
                {"kind": "swing", "f": "@swung", "len": 16, "target": [0.0, 0.2, 3.8]},
                {"kind": "mine", "f": "@broke", "len": 18, "target": [0.0, 0.2, 3.9]},
            ],
        },
        raw={
            "held": {"milo": [{"f": 0, "item": "wooden_shovel"}]},
            "waves": [hole_wave(["@broke+0", "@broke+2", "@broke+4", "@broke+6"], frm="base", to="air")],
            "bursts": [burst("@broke", [0.0, 0.25, 4.0], ["#94a3b8", "#cbd5e1", "#64748b"], n=18, speed=1.3, size=0.14)],
            "shake": [{"f": "@broke", "amp": 0.22, "len": 12}],
            "speedlines": {"dir": "radial", "keys": [[0, 0.0], ["@swung", 0.65], ["@broke", 0.65], ["end", 0.0]]},
            "storm": {"keys": [[0, 1.0]], "rain": 0.85},
            "fires": [roof_fire(False), ring_fire(False)],
            "cam": [
                cam_key(0, [0.6, 1.3, 7.6], [0.3, 0.9, 3.8], 54),
                cam_key("@broke", [0.5, 1.45, 6.8], [0.2, 0.85, 3.8], 48, cut=True),
                cam_key("end", [0.5, 1.42, 6.65], [0.2, 0.85, 3.8], 48),
            ],
        },
        sub_shots=[
            sub("low_angle", "milo", 0, "@broke", 6, 2, 54),
            sub("medium", "milo", "@broke", "end", -8, 8, 48, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("milo", 0, "end"),
            see_point("hole", [0.0, 0.1, 4.0], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 20 STORM: Milo pulls Kai down into the safe, warm room
    sb.add_shot(
        "20",
        set_name="spawn-storm-open",
        cut=True,
        subject="two:milo,kai",
        shot="overhead",
        figs={
            "milo": actor([-0.35, 0.0, 5.7], 180.0, tag="Milo", look=[0.0, 1.2, 4.0], keys=[
                {"f": 0, "at": [-0.35, 0.0, 5.7]},
                {"f": "@pulled", "at": [-0.35, 0.0, 5.25]},
                {"f": "@down", "at": [-0.35, 0.0, 4.6]},
                {"f": "@into", "at": [-0.35, -1.4, 4.0]},
                {"f": "@room", "at": [-0.35, -3.0, 4.0]},
            ]),
            "kai": actor([0.35, 0.0, 5.7], 180.0, tag="Kai", look=[0.0, 1.2, 4.0], keys=[
                {"f": 0, "at": [0.35, 0.0, 5.7]},
                {"f": "@pulled", "at": [0.35, 0.0, 5.25]},
                {"f": "@down", "at": [0.35, 0.0, 4.6]},
                {"f": "@into", "at": [0.35, -1.4, 4.0]},
                {"f": "@room", "at": [0.35, -3.0, 4.0]},
            ]),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@pulled", "len": 18, "target": [0.35, 1.0, 5.0]},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "scream", "f": "@pulled", "len": 14},
                {"kind": "armsUp", "f": "@down", "len": 20},
            ],
        },
        raw={
            "tags": ["airborne:milo@0-end", "airborne:kai@0-end"],
            "storm": {"keys": [[0, 1.0]], "rain": 0.85},
            "fires": [roof_fire(False), ring_fire(False)],
            "cam": [
                cam_key(0, [0.0, 6.0, 1.5], [0.0, -1.3, 4.1], 54),
                cam_key("@down", [0.35, 5.2, 1.5], [0.0, -1.3, 4.1], 52, cut=True),
                cam_key("end", [0.35, 5.15, 1.45], [0.0, -1.3, 4.1], 52),
            ],
        },
        sub_shots=[
            sub("overhead", "two:milo,kai", 0, "@down", -6, 55, 54),
            sub("high_angle", "two:milo,kai", "@down", "end", 10, 30, 52, cut=True),
        ],
        compose={"open": False, "see": []},
    )

    # ---------------------------------------------------------------- 21 HOME: Kai sees the lanterns, beds, bread, sign
    sb.add_shot(
        "21",
        set_name="bunker",
        cut=True,
        subject="two:milo,kai",
        shot="wide",
        figs={
            "kai": actor([-1.35, 0.0, 1.6], -15.0, tag="Kai"),
            "milo": actor([-0.4, 0.0, 1.7], -10.0, tag="Milo"),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "excited"},
                {"kind": "lookUp", "f": "@lanterns", "len": 20},
                {"kind": "present", "f": "@beds", "len": 22},
                {"kind": "lookUp", "f": "@sign", "len": 20},
                {"kind": "nod", "f": "@bread", "n": 2},
            ],
            "milo": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "present", "f": "@lanterns", "len": 20},
                {"kind": "nod", "f": "@bread", "n": 2},
            ],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(1)],
            "items": [{"item": "bread", "f": 0, "from": [1.35, 0.9, -1.6], "land": [1.35, 0.0, -1.6], "toss": 10}],
            "cam": [
                cam_key(0, [-0.2, 1.8, 7.4], [-0.1, 0.2, -1.8], 58),
                cam_key("@bread", [-0.05, 1.75, 7.0], [-0.15, 0.35, -1.6], 58, cut=True),
                cam_key("end", [-0.08, 1.73, 6.85], [-0.15, 0.35, -1.6], 58),
            ],
        },
        sub_shots=[
            sub("wide", "two:milo,kai", 0, "@bread", 0, 6, 58),
            sub("three_quarter", "two:milo,kai", "@bread", "end", 10, 6, 58, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "end"),
            see_fig("milo", 0, "end"),
            see_point("bread", [1.35, 0.2, -1.6], 0, "end"),
            see_point("sign", [0.5, 2.18, -4.94], 0, "end"),
        ]},
    )

    # ---------------------------------------------------------------- 22 HOME: Kai types, I'm sorry, Milo. This is amazing.
    sb.add_shot(
        "22",
        set_name="bunker",
        cut=True,
        subject="kai",
        shot="two_shot",
        figs={
            "kai": actor([-0.8, 0.0, 1.0], -90.0, tag="Kai", look=[0.9, 1.2, 1.0], keys=[
                {"f": 0, "at": [-0.8, 0.0, 1.0]},
                {"f": "@sorry", "at": [-0.4, 0.0, 1.0]},
            ]),
            "milo": actor([0.9, 0.0, 1.0], 90.0, tag="Milo", look=[-0.8, 1.2, 1.0]),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "talk", "f": "@typed", "len": 40},
                {"kind": "tap", "f": "@typed", "len": 14},
                {"kind": "headDrop", "f": "@sorry", "len": 16},
                {"kind": "expr", "f": "@amazing", "expr": "happy"},
            ],
            "milo": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@sorry", "n": 2},
            ],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(1)],
            "chatHud": {"lines": [
                hud_line("@typed", "I'm sorry, Milo. This is amazing.", sender="Kai", sender_color="#fca5a5", type_len=36),
            ]},
            "cam": [
                cam_key(0, [0.05, 1.72, 6.4], [0.05, 0.95, 0.8], 52),
                cam_key("@sorry", [0.15, 1.5, 4.6], [-0.45, 1.3, 0.9], 44, cut=True),
                cam_key("end", [0.12, 1.48, 4.45], [-0.45, 1.3, 0.9], 44),
            ],
        },
        sub_shots=[
            sub("two_shot", "two:kai,milo", 0, "@sorry", -4, 6, 52),
            sub("reaction_closeup", "kai", "@sorry", "end", 8, 3, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "end"),
            see_fig("milo", 0, "@sorry - 1"),
        ]},
    )

    # ---------------------------------------------------------------- 23 HOME: Kai messages the whole server
    sb.add_shot(
        "23",
        set_name="bunker",
        cut=True,
        subject="kai",
        shot="medium",
        figs={
            "kai": actor([-0.8, 0.0, 1.0], -65.0, tag="Kai", look=[0.9, 1.2, 1.0]),
            "milo": actor([0.9, 0.0, 1.0], 80.0, tag="Milo", look=[-0.8, 1.2, 1.0]),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "talk", "f": "@messaged", "len": 50},
                {"kind": "tap", "f": "@messaged", "len": 14},
                {"kind": "nod", "f": "@now", "n": 2},
            ],
            "milo": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@server", "n": 2},
            ],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(1)],
            "chatHud": {"lines": [
                hud_line("@messaged", "everyone come downstairs now!", sender="Kai", sender_color="#fca5a5", type_len=30),
            ]},
            "cam": [
                cam_key(0, [0.05, 1.65, 6.2], [0.05, 1.05, 0.8], 54),
                cam_key("@server", [0.0, 1.55, 4.5], [-0.5, 1.3, 0.9], 44, cut=True),
                cam_key("end", [-0.03, 1.55, 4.35], [-0.5, 1.3, 0.9], 44),
            ],
        },
        sub_shots=[
            sub("medium", "kai", 0, "@server", -6, 6, 54),
            sub("closeup", "kai", "@server", "end", 10, 2, 44, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "end"),
            see_fig("milo", 0, "@server - 1"),
        ]},
    )

    # ---------------------------------------------------------------- 24 HOME: every player climbs down and crouches
    names24 = {
        "milo": ([-1.7, 0.0, -1.3], [-1.7, 0.0, 0.9]),
        "kai": ([-0.85, 0.0, -1.5], [-0.85, 0.0, 0.8]),
        "owner": ([0.0, 0.0, -1.4], [0.0, 0.0, 1.1]),
        "friend1": ([0.85, 0.0, -1.4], [0.85, 0.0, 0.8]),
        "friend2": ([1.7, 0.0, -1.2], [1.7, 0.0, 0.9]),
    }
    tags24 = {"milo": "Milo", "kai": "Kai", "owner": "Owner", "friend1": "Sunny", "friend2": "Alex"}
    figs24 = {}
    acts24 = {}
    for fid, (p0, p1) in names24.items():
        figs24[fid] = actor(p0, 0.0, tag=tags24[fid], keys=[
            {"f": 0, "at": p0},
            {"f": "@crouched", "at": p1},
        ])
        acts24[fid] = [
            {"kind": "expr", "f": 0, "expr": "happy"},
            {"kind": "crouch", "f": "@crouched", "len": 22},
        ]
    sb.add_shot(
        "24",
        set_name="bunker",
        cut=True,
        subject="group:milo,kai,owner,friend1,friend2",
        shot="high_angle",
        figs=figs24,
        acts=acts24,
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(1)],
            "cam": [
                cam_key(0, [0.0, 3.0, 8.4], [0.0, 0.45, -0.6], 60),
                cam_key("@crouched", [0.3, 2.5, 8.5], [0.0, 0.7, 0.3], 60, cut=True),
                cam_key("end", [0.3, 2.45, 8.35], [0.0, 0.7, 0.3], 60),
            ],
        },
        sub_shots=[
            sub("high_angle", "group:milo,kai,owner,friend1,friend2", 0, "@crouched", 0, 20, 60),
            sub("wide", "group:milo,kai,owner,friend1,friend2", "@crouched", "end", 6, 14, 60, cut=True),
        ],
        compose={"open": False, "see": []},
    )

    # ---------------------------------------------------------------- 25 HOME: Milo smiles through happy tears, welcome home
    sb.add_shot(
        "25",
        set_name="bunker",
        cut=True,
        subject="milo",
        shot="face_closeup",
        figs={
            "milo": actor([0.0, 0.0, 0.9], 0.0, tag="Milo"),
            "kai": actor([-0.8, 0.0, 0.6], -15.0, tag="Kai"),
            "owner": actor([0.8, 0.0, 0.6], 15.0, tag="Owner"),
            "friend1": actor([-1.3, 0.0, 0.45], -10.0, tag="Sunny"),
            "friend2": actor([1.3, 0.0, 0.45], 10.0, tag="Alex"),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": "@smiled", "expr": "happy_tears"},
                {"kind": "wipeBrow", "f": "@tears", "len": 18},
                {"kind": "talk", "f": "@typed", "len": 28},
                {"kind": "tap", "f": "@typed", "len": 12},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@home", "n": 2},
            ],
            "owner": [{"kind": "expr", "f": 0, "expr": "happy"}],
            "friend1": [{"kind": "expr", "f": 0, "expr": "happy"}],
            "friend2": [{"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN)],
            "chests": [chest(1)],
            "chatHud": {"lines": [
                hud_line("@typed", "welcome home", sender="Milo", sender_color="#4ade80", type_len=22),
            ]},
            "cam": [
                cam_key(0, [0.1, 1.5, 3.9], [0.0, 1.45, 0.9], 40),
                cam_key("@typed", [0.35, 1.65, 6.2], [0.0, 1.15, 0.8], 56, cut=True),
                cam_key("end", [0.35, 1.62, 6.05], [0.0, 1.15, 0.8], 56),
            ],
        },
        sub_shots=[
            sub("face_closeup", "milo", 0, "@typed", 4, 2, 40),
            sub("two_shot", "two:milo,kai", "@typed", "end", -8, 4, 56, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("milo", 0, "end"),
            see_fig("kai", "@typed", "end"),
            see_fig("owner", "@typed", "end"),
        ]},
    )

    # ---------------------------------------------------------------- 26 HOME: they place the new sign Milo's Place, Welcome home
    sb.add_shot(
        "26",
        set_name="bunker",
        cut=True,
        subject="two:kai,milo",
        shot="three_quarter",
        figs={
            "kai": actor([0.3, 0.0, 1.0], FACE([0.3, 0.0, 1.0], [2.0, 1.4, 2.3]), tag="Kai", look=[2.0, 1.4, 2.3]),
            "milo": actor([0.85, 0.0, 1.05], FACE([0.85, 0.0, 1.05], [2.0, 1.4, 2.3]), tag="Milo", look=[2.0, 1.4, 2.3]),
            "owner": actor([-0.4, 0.0, 1.2], 8.0, tag="Owner"),
            "friend1": actor([-1.0, 0.0, 1.4], 10.0, tag="Sunny"),
        },
        acts={
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "place", "f": "@placed", "len": 18, "target": [2.0, 1.4, 2.3]},
                {"kind": "nod", "f": "@home", "n": 2},
            ],
            "milo": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "place", "f": "@placed", "len": 18, "target": [2.0, 1.4, 2.3]},
                {"kind": "nod", "f": "@home", "n": 2},
            ],
            "owner": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@home", "n": 2},
            ],
            "friend1": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@home", "len": 20},
            ],
        },
        raw={
            "blockProps": beds(),
            "signs": [sign(OLD_SIGN), sign(NEW_SIGN, appear="@placed")],
            "chests": [chest(1)],
            "bursts": [burst("@placed", [2.0, 1.6, 2.3], ["#ffd84d", "#ffffff", "#fef3c7"], n=18, speed=0.9, size=0.12)],
            "shake": [{"f": "@placed", "amp": 0.15, "len": 10}],
            "cam": [
                cam_key(0, [0.55, 2.05, 8.5], [0.92, 1.3, 1.5], 62),
                cam_key("@said", [0.95, 1.75, 7.0], [1.55, 1.45, 2.0], 56, cut=True),
                cam_key("end", [0.95, 1.72, 6.9], [1.55, 1.45, 2.0], 56),
            ],
        },
        sub_shots=[
            sub("three_quarter", "two:kai,milo", 0, "@said", -8, 8, 62),
            sub("prop_closeup", "two:kai,milo", "@said", "end", 12, 3, 56, cut=True),
        ],
        compose={"open": False, "see": [
            see_fig("kai", 0, "end"),
            see_fig("milo", 0, "end"),
            see_point("sign", [2.0, 1.7, 2.3], "@placed", "end"),
        ]},
    )

    # ---------------------------------------------------------------- 27 PAYOFF: subscribe CTA + endToast
    sb.add_shot(
        "27",
        set_name="spawn",
        cut=True,
        subject="group:milo,kai,owner",
        shot="establishing",
        figs={
            "milo": actor([0.0, 0.0, 2.2], 0.0, tag="Milo"),
            "kai": actor([-1.55, 0.0, 5.6], 12.0, tag="Kai"),
            "owner": actor([-0.55, 0.0, 6.4], 0.0, tag="Owner"),
            "friend1": actor([1.55, 0.0, 5.6], -12.0, tag="Sunny"),
            "friend2": actor([0.95, 0.0, 6.4], -15.0, tag="Alex"),
        },
        acts={
            "milo": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "point", "f": "@climb", "len": 18, "target": [0.0, 0.2, 4.0]},
                {"kind": "wave", "f": "@friend", "len": 18},
            ],
            "kai": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@climb", "len": 20},
                {"kind": "thumbsUp", "f": "@friend", "len": 18},
            ],
            "owner": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@climb", "n": 2},
                {"kind": "wave", "f": "@friend", "len": 20},
            ],
            "friend1": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@climb", "len": 20},
                {"kind": "present", "f": "@friend", "len": 20},
            ],
            "friend2": [
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "wave", "f": "@climb", "len": 20},
                {"kind": "thumbsUp", "f": "@friend", "len": 18},
            ],
        },
        raw={
            "endToast": {"f": 16, "text": "Subscribed"},
            "cam": [
                cam_key(0, [0.2, 2.4, 12.8], [0.05, 0.95, 3.6], 56),
                cam_key("@climb", [0.0, 2.2, 12.6], [0.03, 0.95, 3.5], 58, cut=True),
                cam_key("end", [0.0, 2.15, 12.45], [0.03, 0.95, 3.5], 58),
            ],
        },
        sub_shots=[
            sub("establishing", "group:milo,kai,owner", 0, "@climb", -4, 12, 56),
            sub("wide", "group:milo,kai,owner", "@climb", "end", 6, 8, 58, cut=True),
        ],
        compose={"open": False, "see": []},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
