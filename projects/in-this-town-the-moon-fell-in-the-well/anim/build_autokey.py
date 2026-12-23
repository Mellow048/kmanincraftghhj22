#!/usr/bin/env python3
"""Shot choreography for `in-this-town-the-moon-fell-in-the-well` (42 shots, ShotBuilder V3).

Story logic: the town's sky has NO moon (raw.sky = stars only on night sets), because the moon
"fell in our well": a glowing white blockProp at the bottom of the great well. Over the film the
town discovers it is really an old lantern, hangs it on the clock tower, and the moon comes back
to the well.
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

DUSK = "moon-dusk"
NIGHT = "moon-square-night"
WELL = "moon-well"
TOWER = "moon-tower"
LIT = "moon-dusk-lit"

NIGHT_SKY = {"stars": 420}
MOON_AT = [0.0, 1.12, 2.0]
LANTERN_REST = [0.5, 1.02, 2.5]
TOWER_LANTERN = [-9.4, 6.05, -4.82]
TOWER_CLOCK = [-9.5, 8.4, -4.9]


def at3(at):
    return [round(float(v), 3) for v in at]


def face(a, b):
    return round(-math.degrees(math.atan2(float(b[0]) - float(a[0]), float(b[2]) - float(a[2]))), 1)


def K(f, at, facing=None, look=None, hidden=None, ease=None, gait=None):
    d = {"f": f, "at": at3(at)}
    if facing is not None:
        d["facing"] = round(float(facing), 1)
    if look is not None:
        d["look"] = look
    if hidden is not None:
        d["hidden"] = bool(hidden)
    if ease is not None:
        d["ease"] = ease
    if gait is not None:
        d["gait"] = gait
    return d


def C(f, pos, look, fov, ease="linear", cut=False):
    d = {"f": f, "pos": at3(pos), "look": at3(look), "fov": float(fov), "ease": ease}
    if cut:
        d["cut"] = True
    return d


def cam2(p0, l0, fov0, p1, l1, fov1):
    return [C(0, p0, l0, fov0), C("end", p1, l1, fov1)]


def A(kind, f=0, **kw):
    d = {"kind": kind, "f": f}
    d.update(kw)
    return d


def bx(size, off, tex=None, **kw):
    d = {"size": at3(size), "off": at3(off)}
    if tex is not None:
        d["tex"] = tex
    if kw:
        d.update(kw)
    return d


def PK(f, at, rot=None, facing=None, hidden=None, ease=None):
    d = {"f": f, "at": at3(at)}
    if rot is not None:
        d["rot"] = at3(rot)
    if facing is not None:
        d["facing"] = float(facing)
    if hidden is not None:
        d["hidden"] = bool(hidden)
    if ease is not None:
        d["ease"] = ease
    return d


def prop(boxes, keys, tags=None, shadow=True):
    path = []
    for i, item in enumerate(keys):
        if isinstance(item, dict):
            d = {"f": item["f"], "at": at3(item["at"]), "facing": float(item.get("facing", 0.0)),
                 "hidden": bool(item.get("hidden", False))}
            if item.get("rot") is not None:
                d["rot"] = at3(item["rot"])
            if item.get("ease") is not None:
                d["ease"] = item["ease"]
            elif i:
                d["ease"] = "inOut"
            path.append(d)
            continue
        fr, pt = item[0], item[1]
        hid = bool(item[2]) if len(item) > 2 else False
        d = {"f": fr, "at": at3(pt), "facing": 0.0, "hidden": hid}
        if i:
            d["ease"] = "inOut"
        path.append(d)
    return {"path": path, "boxes": boxes, "shadow": bool(shadow), "tags": list(tags or [])}


def scaled_boxes(boxes, s):
    out = []
    for b in boxes:
        d = dict(b)
        d["size"] = at3([v * s for v in b["size"]])
        d["off"] = at3([v * s for v in b["off"]])
        out.append(d)
    return out


def rim_fixed(actor, at, color="#ffcf8a", i=1.2, reach=4.2, flicker=0.09, keys=None):
    d = {"actor": actor, "at": at3(at), "color": color, "i": i, "reach": reach, "flicker": flicker}
    if keys is not None:
        d["keys"] = keys
    return d


def moon_rims(at, i=1.45, reach=3.6, keys=None):
    return [rim_fixed("moon", at, color="#eaf4ff", i=i, reach=reach, flicker=0.04, keys=keys)]


def lantern_rims(at, key="lantern", i=0.9, reach=3.6, flicker=0.12, keys=None, spill=None):
    out = [rim_fixed(key, at, color="#ffc46a", i=i, reach=reach, flicker=flicker, keys=keys)]
    if spill:
        out.append(rim_fixed(f"{key}-spill", spill, color="#ffd89a", i=round(i * 0.5, 3),
                             reach=round(reach * 0.9, 2), flicker=round(flicker * 0.6, 3), keys=keys))
    return out


def held(item, who, pid=None):
    return {"id": pid or f"{item}-{who}", "item": item, "heldBy": who}


def clock(at, hour, minute, facing=0, size=2.6):
    return {"at": at3(at), "facing": facing, "size": size, "hour": hour, "minute": minute}


# Round white glowing disc (the "moon"): a circle built from horizontal strips in three
# rounded tiers (base, bright snow cap, crown). ~0.98 across, 0.25 tall.
_WHITE = "block/white_wool"
_SNOW = "block/snow"
MOON_BOXES = (
    # base tier, y 0..0.11
    [bx([0.94, 0.11, 0.20], [0, 0, 0], _WHITE, color="#f2f8ff")]
    + [bx([0.84, 0.11, 0.14], [0, 0, s * 0.17], _WHITE, color="#f2f8ff") for s in (-1, 1)]
    + [bx([0.70, 0.11, 0.12], [0, 0, s * 0.30], _WHITE, color="#f2f8ff") for s in (-1, 1)]
    + [bx([0.40, 0.11, 0.08], [0, 0, s * 0.40], _WHITE, color="#f2f8ff") for s in (-1, 1)]
    + [bx([0.16, 0.11, 0.05], [0, 0, s * 0.465], _WHITE, color="#f2f8ff") for s in (-1, 1)]
    # snow cap tier, y 0.11..0.19
    + [bx([0.72, 0.08, 0.20], [0, 0.11, 0], _SNOW, color="#ffffff")]
    + [bx([0.58, 0.08, 0.14], [0, 0.11, s * 0.16], _SNOW, color="#ffffff") for s in (-1, 1)]
    + [bx([0.34, 0.08, 0.10], [0, 0.11, s * 0.27], _SNOW, color="#ffffff") for s in (-1, 1)]
    + [bx([0.14, 0.08, 0.05], [0, 0.11, s * 0.34], _SNOW, color="#ffffff") for s in (-1, 1)]
    # crown tier, y 0.19..0.25
    + [bx([0.40, 0.06, 0.16], [0, 0.19, 0], _SNOW, color="#ffffff")]
    + [bx([0.30, 0.06, 0.10], [0, 0.19, s * 0.12], _SNOW, color="#ffffff") for s in (-1, 1)]
    + [bx([0.12, 0.06, 0.05], [0, 0.19, s * 0.19], _SNOW, color="#ffffff") for s in (-1, 1)]
)
LANTERN_BOXES = [
    bx([0.38, 0.06, 0.38], [0, 0, 0], color="#241f1a"),
    bx([0.30, 0.04, 0.30], [0, 0.06, 0], color="#3a2f24"),
    bx([0.05, 0.40, 0.05], [-0.16, 0.08, -0.16], color="#3a3028"),
    bx([0.05, 0.40, 0.05], [0.16, 0.08, -0.16], color="#3a3028"),
    bx([0.05, 0.40, 0.05], [-0.16, 0.08, 0.16], color="#3a3028"),
    bx([0.05, 0.40, 0.05], [0.16, 0.08, 0.16], color="#3a3028"),
    bx([0.30, 0.38, 0.30], [0, 0.09, 0], color="#ffb43a"),
    bx([0.34, 0.035, 0.34], [0, 0.20, 0], color="#ffd76a"),
    bx([0.34, 0.035, 0.34], [0, 0.33, 0], color="#ffe38a"),
    bx([0.16, 0.28, 0.03], [0, 0.14, 0.155], color="#fff6cf"),
    bx([0.16, 0.28, 0.03], [0, 0.14, -0.155], color="#fff6cf"),
    bx([0.03, 0.28, 0.16], [0.155, 0.14, 0], color="#ffe9a8"),
    bx([0.03, 0.28, 0.16], [-0.155, 0.14, 0], color="#ffe9a8"),
    bx([0.42, 0.06, 0.42], [0, 0.46, 0], color="#241f1a"),
    bx([0.32, 0.05, 0.32], [0, 0.52, 0], color="#3a2f24"),
    bx([0.05, 0.16, 0.05], [-0.13, 0.57, 0], color="#3a3028"),
    bx([0.05, 0.16, 0.05], [0.13, 0.57, 0], color="#3a3028"),
    bx([0.31, 0.045, 0.045], [0, 0.73, 0], color="#3a3028"),
]
TOWER_LANTERN_BOXES = scaled_boxes(LANTERN_BOXES, 1.25)
TOWER_LANTERN_BOXES_BIG = scaled_boxes(LANTERN_BOXES, 1.8)
BUCKET_BOXES = [
    bx([0.36, 0.34, 0.36], [0, 0, 0], color="#a9bdcf"),
    bx([0.40, 0.055, 0.40], [0, 0.30, 0], color="#eef4fb"),
    bx([0.38, 0.045, 0.38], [0, 0, 0], color="#6f8599"),
    bx([0.05, 0.30, 0.42], [-0.19, 0.02, 0], color="#8098ad"),
    bx([0.05, 0.30, 0.42], [0.19, 0.02, 0], color="#8098ad"),
    bx([0.42, 0.045, 0.045], [0, 0.40, 0.19], color="#8098ad"),
]
NET_BOXES = [
    # hoop ring (0.92 across)
    bx([0.92, 0.05, 0.07], [0, 0, 0.39], color="#8a6236"),
    bx([0.92, 0.05, 0.07], [0, 0, -0.39], color="#8a6236"),
    bx([0.07, 0.05, 0.92], [0.39, 0, 0], color="#8a6236"),
    bx([0.07, 0.05, 0.92], [-0.39, 0, 0], color="#8a6236"),
    # pale crisscross mesh straps, open in the centre so the moon shows through
    bx([0.76, 0.03, 0.05], [0, 0.02, 0.20], color="#eef3f9"),
    bx([0.76, 0.03, 0.05], [0, 0.02, -0.20], color="#eef3f9"),
    bx([0.05, 0.03, 0.76], [0.20, 0.02, 0], color="#eef3f9"),
    bx([0.05, 0.03, 0.76], [-0.20, 0.02, 0], color="#eef3f9"),
    # long handle + knob at one corner
    bx([0.07, 1.30, 0.07], [0.40, 0.03, 0.43], color="#7a5630"),
    bx([0.11, 0.10, 0.11], [0.40, 1.33, 0.43], color="#a67a48"),
]
LADDER_BOXES = [
    bx([0.08, 2.0, 0.08], [-0.22, 0, 0], color="#8a6a3a"),
    bx([0.08, 2.0, 0.08], [0.22, 0, 0], color="#8a6a3a"),
] + [bx([0.44, 0.06, 0.06], [0, y, 0], color="#a07840") for y in (0.25, 0.65, 1.05, 1.45, 1.85)]
SPOON_BOXES = [
    bx([0.88, 0.34, 0.70], [0, 0, 0], color="#b07a40"),
    bx([0.94, 0.08, 0.76], [0, 0.28, 0], color="#d09a58"),
    bx([0.68, 0.05, 0.50], [0, 0.34, 0], color="#6e4a24"),
    bx([0.52, 0.04, 0.34], [0, 0.32, 0], color="#55381b"),
    bx([0.22, 0.22, 0.20], [0, 0.30, -0.36], color="#9a6a36"),
    bx([0.20, 1.72, 0.20], [0, 0.44, -0.40], color="#a9773f"),
    bx([0.26, 0.16, 0.26], [0, 2.14, -0.40], color="#c08a4a"),
]
WATER_BOXES = [
    bx([1.04, 0.09, 1.04], [0, 0, 0], color="#3f86d8"),
    bx([0.84, 0.05, 0.46], [0.06, 0.09, 0.12], color="#7fc4ff"),
    bx([0.36, 0.05, 0.72], [-0.24, 0.09, -0.12], color="#5aa6ea"),
]
CLOUD_BOXES = [
    bx([2.2, 0.55, 1.3], [0, 0, 0], color="#e8e8f0"),
    bx([1.5, 0.45, 1.1], [-0.7, 0.42, 0.1], color="#d8d8e4"),
    bx([1.3, 0.40, 1.0], [0.8, 0.38, -0.1], color="#cfd0de"),
]
MUD_BOXES = [
    bx([1.15, 0.12, 1.15], [0, 0, 0], color="#5a4632"),
    bx([0.72, 0.14, 0.62], [0.14, 0.12, 0.08], color="#6e563a"),
    bx([0.50, 0.12, 0.44], [-0.30, 0.12, -0.22], color="#4a3826"),
    bx([0.40, 0.10, 0.36], [0.36, 0.12, -0.26], color="#7d6442"),
    bx([0.34, 0.09, 0.30], [-0.05, 0.22, -0.05], color="#6e563a"),
]
HOOK_BOXES = [
    bx([0.16, 0.10, 0.16], [0, 0, 0], color="#3a3a3a"),
    bx([0.08, 0.26, 0.08], [0, -0.02, 0.14], color="#3a3a3a"),
    bx([0.26, 0.06, 0.06], [0, 0.22, 0.10], color="#3a3a3a"),
]
ROPE_BOXES = [
    bx([0.54, 0.10, 0.54], [0, 0, 0], color="#d8b26a"),
    bx([0.44, 0.10, 0.44], [0, 0.10, 0], color="#c29a52"),
    bx([0.32, 0.10, 0.32], [0, 0.20, 0], color="#ead08e"),
    bx([0.12, 0.64, 0.12], [0.46, 0.04, 0.10], color="#c29a52"),
    bx([0.34, 0.09, 0.11], [0.26, 0.09, 0.12], color="#d8b26a"),
]
COAT_BOXES = [
    bx([0.36, 0.52, 0.22], [0, 0, 0], color="#3d5a8a"),
    bx([0.12, 0.36, 0.14], [-0.20, 0.10, 0], color="#31497a"),
    bx([0.12, 0.36, 0.14], [0.20, 0.10, 0], color="#31497a"),
]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "itt_kid",
        "mara": "itt_girl",
        "mayor": "villager_librarian",
        "golem": "iron_golem",
        "neighbor-a": "villager_farmer",
        "neighbor-b": "villager_butcher",
        "neighbor-c": "villager_cleric",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=proj_dir.name)

    # =====================================================================
    # ACT 1 — THE MOON IN THE WELL (01-13, dusk square)
    # =====================================================================
    sb.add_shot(
        "01", set_name=DUSK, cut=True, fit=False, subject="hero", shot="wide",
        card="hook: down through the well roof, a glowing moon sits at the bottom - cut to the hero: nobody believes me",
        figs={"hero": {"keys": [
            K(0, [0.7, 0.0, 5.9], -26.0, look="cam", hidden=True),
            K("@Nobody-1", [0.7, 0.0, 5.9], -26.0, look="cam", hidden=True),
            K("@Nobody", [0.7, 0.0, 5.9], -26.0, look="cam", hidden=False),
            K("end", [0.7, 0.0, 5.9], -26.0, look="cam", hidden=False),
        ]}},
        acts={"hero": [A("headShake", "@Nobody", len=18), A("shrug", "@believes", len=18),
                       A("expr", "@Nobody", expr="worried")]},
        raw={"tags": ["_scene", "empty_beat", "held_beat", "ignore:hero@0-56"],
             "blockProps": [prop(MOON_BOXES, [PK(0, MOON_AT), PK("@Nobody", MOON_AT, hidden=True)], ["moon"])],
             "rims": moon_rims([0.0, 1.62, 2.0], i=1.5, reach=3.6, keys=[[0, 1], ["@Nobody", 0]]),
             "bursts": [{"f": 4, "at": [0.0, 1.42, 2.0], "colors": ["#ffffff", "#eaf4ff", "#cfe4ff"], "n": 8, "speed": 0.9, "size": 0.07}],
             "cam": [
                 C(0, [0.4, 7.6, 3.25], [0.0, 1.05, 2.4], 40),
                 C("@Nobody-1", [0.38, 7.35, 3.2], [0.0, 1.04, 2.4], 37),
                 C("@Nobody", [2.8, 1.8, 11.2], [0.62, 1.04, 5.9], 42, cut=True),
                 C("end", [2.72, 1.79, 11.05], [0.62, 1.05, 5.9], 42),
             ]},
        compose={"see": [{"at": [0.0, 1.22, 2.0], "name": "moon", "f": [0, 56]},
                         {"id": "hero", "f": [57, "end"]}]},
    )

    sb.add_shot(
        "02", set_name=DUSK, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="over the rim: a round and white moon floating at the bottom of the well",
        figs={},
        raw={"tags": ["_scene", "empty_beat"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "rims": moon_rims([0.0, 1.55, 2.0], i=1.35, reach=3.4),
             "bursts": [{"f": 6, "at": [0.0, 1.38, 2.0], "colors": ["#ffffff", "#eaf4ff", "#cfe4ff"], "n": 8, "speed": 0.8, "size": 0.06}],
             "cam": cam2([0.0, 2.6, 3.8], [0.0, 1.15, 2.05], 52, [0.0, 2.58, 3.68], [0.0, 1.15, 2.05], 50)},
        compose={"see": [{"at": [0.0, 1.18, 2.05], "name": "moon", "f": [0, "end"]}]},
    )

    hk03 = [
        K(0, [0.9, 0.0, 6.0], -55.0, gait="run"),
        K("@ran", [2.45, 0.0, 7.05], -56.0, gait="run"),
        K("@bucket", [2.45, 0.0, 7.05], -56.0, gait="idle"),
        K(22, [2.45, 0.0, 7.05], -56.0, gait="idle"),
        K(30, [2.45, 0.0, 7.05], 103.0, gait="run"),
        K(50, [-0.75, 0.0, 6.30], 103.0, gait="run"),
        K("@rope", [-0.75, 0.0, 6.30], -8.0, gait="idle"),
        K("end", [-0.75, 0.0, 6.30], -8.0, gait="idle"),
    ]
    sb.add_shot(
        "03", set_name=DUSK, cut=True, fit=False, subject="hero", shot="wide",
        card="hero runs for a bucket, lifts it, then sprints back for the rope by the well",
        figs={"hero": {"keys": hk03}},
        acts={"hero": [A("reach", "@bucket", target=[2.78, 0.35, 7.45], len=12),
                       A("lift", "@rope", len=999),
                       A("expr", "@rope", expr="worried")]},
        raw={"tags": ["_scene"],
             "blockProps": [
                 prop(BUCKET_BOXES, [(0, [2.78, 0.0, 7.46]), (14, [2.78, 0.0, 7.46]), ("@bucket", [2.78, 0.0, 7.46]),
                                     (25, [2.86, 0.68, 7.26]), (30, [2.86, 0.68, 7.26]),
                                     (50, [-1.05, 0.68, 6.18]), (52, [-0.58, 0.68, 6.62]), ("end", [-0.58, 0.68, 6.62])], ["bucket"]),
                 prop(ROPE_BOXES, [(0, [-1.32, 0.0, 6.68]), ("@rope", [-1.32, 0.0, 6.68]),
                                   ("end", [-1.05, 0.72, 6.50])], ["rope"]),
             ],
             "cam": [
                 C(0, [0.85, 2.35, 14.4], [0.95, 0.92, 6.3], 64),
                 C("@ran", [0.9, 2.34, 14.2], [1.5, 0.92, 6.3], 62),
                 C("@bucket", [0.92, 2.32, 14.0], [1.5, 0.92, 6.3], 61),
                 C(30, [0.86, 2.31, 14.0], [1.4, 0.93, 6.3], 61),
                 C("@rope", [0.78, 2.3, 13.8], [1.0, 0.96, 6.25], 60),
                 C("end", [0.77, 2.29, 13.7], [0.95, 0.97, 6.2], 59),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "04", set_name=DUSK, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="my own POV over the rim: I scoop with the bucket, the moon slips sideways through the water",
        figs={},
        raw={"tags": ["_scene"],
             "pov": [{"actor": "hero", "f0": 0, "f1": 9999}],
             "held": {"hero": [{"f": 0, "item": "bucket"}]},
             "blockProps": [
                 prop(MOON_BOXES, [(0, MOON_AT), ("@water", [0.32, 1.0, 2.04]), ("end", [0.55, 0.94, 2.12])], ["moon"]),
             ],
             "rims": moon_rims([0.05, 1.5, 2.0], i=1.45, reach=3.4, keys=[[0, 1.0], ["@water", 0.9], ["end", 0.6]]),
             "bursts": [{"f": "@water", "at": [0.6, 1.2, 2.05], "colors": ["#bfe4ff", "#ffffff", "#7fc4ff"], "n": 14, "speed": 1.4, "size": 0.08}],
             "cam": cam2([0.1, 2.9, 4.5], [0.15, 1.0, 2.1], 54, [0.12, 2.86, 4.35], [0.2, 1.0, 2.1], 52)},
        compose={"see": [{"at": [0.2, 1.15, 2.05], "name": "well-water", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "05", set_name=DUSK, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="high_angle",
        card="over the rim, straight down: my net closes on the moon, it slides right out",
        figs={},
        raw={"tags": ["_scene", "empty_beat"],
             "blockProps": [
                 prop(NET_BOXES, [(0, [0.0, 2.7, 2.0]), ("@net", [0.0, 1.42, 2.0]),
                                  ("@slid", [0.0, 1.40, 2.0]), ("end", [0.03, 1.38, 2.0])], ["net"]),
                 prop(MOON_BOXES, [(0, MOON_AT), ("@net", MOON_AT), ("@slid", [0.70, 1.12, 2.05]), ("end", [0.86, 1.12, 2.07])], ["moon"]),
             ],
             "rims": moon_rims([0.15, 1.5, 2.0], i=1.45, reach=3.4, keys=[[0, 1.0], ["@slid", 1.0], ["end", 0.9]]),
             "cam": cam2([0.4, 5.7, 3.0], [0.3, 1.0, 2.0], 42, [0.42, 5.5, 2.95], [0.36, 1.0, 2.02], 40)},
        compose={"see": [{"at": [0.3, 1.15, 2.05], "name": "well-water", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "06", set_name=DUSK, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="my own POV over the rim: I hold my ladder out over the water, the moon floats down below me",
        figs={},
        raw={"tags": ["_scene"],
             "pov": [{"actor": "hero", "f0": 0, "f1": 9999}],
             "blockProps": [
                 prop(LADDER_BOXES, [(0, [-0.05, 2.62, 4.35]), ("@floated", [-0.05, 1.72, 3.0]),
                                     ("end", [-0.05, 1.12, 2.62])], ["ladder"]),
                 prop(MOON_BOXES, [(0, MOON_AT), ("@floated", [0.0, 0.92, 2.05]), ("end", [0.0, 0.78, 2.1])], ["moon"]),
             ],
             "rims": moon_rims([0.0, 1.45, 2.05], i=1.35, reach=3.4, keys=[[0, 1.0], ["@floated", 0.85], ["end", 0.62]]),
             "bursts": [{"f": "@floated", "at": [0.0, 0.98, 2.1], "colors": ["#bfe4ff", "#ffffff", "#7fc4ff"], "n": 10, "speed": 1.0, "size": 0.07}],
             "cam": cam2([0.0, 3.12, 5.55], [0.0, 0.92, 2.2], 64, [0.0, 3.04, 5.38], [0.0, 0.9, 2.2], 60)},
        compose={"see": [{"at": [0.0, 1.05, 2.2], "name": "well-water", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "07", set_name=DUSK, cut=True, fit=False, subject="mara", shot="two_shot",
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,mara", "start": 0, "end": "@She",
             "azimuth": -12, "azimuthTo": -8, "elevation": 12, "fov": 46, "fovTo": 45},
            {"shot": "medium", "subject": "mara", "start": "@She", "end": "end",
             "azimuth": 18, "azimuthTo": 14, "elevation": 28, "fov": 42, "fovTo": 40},
        ],
        card="two-shot: hero calls Mara over; she leans in, looks down the well and says 'That's just a reflection' (cut to her looking into the well)",
        figs={
            "hero": {"keys": [
                K(0, [0.15, 0.0, 5.58], -8.0, look="mara"),
                K("@She", [0.15, 0.0, 5.58], -8.0, hidden=True),
                K("end", [0.15, 0.0, 5.58], -8.0, hidden=True),
            ]},
            "mara": {"keys": [
                K(0, [1.6, 0.0, 5.42], 75.3, look="hero"),
                K("@called", [1.6, 0.0, 5.42], 75.3, look="hero"),
                K("@Mara", [1.0, 0.0, 5.38], 100.5, gait="walk"),
                K("@She", [0.95, 0.0, 5.36], 161.0, look=[0.0, 1.0, 2.0], gait="idle"),
                K(48, [0.95, 0.0, 5.36], 161.0),
                K(74, [0.95, 0.0, 5.36], 161.0),
                K(82, [0.95, 0.0, 5.36], 27.0, look="cam"),
                K("end", [0.95, 0.0, 5.36], 27.0, look="cam"),
            ]},
        },
        acts={
            "hero": [A("wave", "@I", len=20), A("expr", "@called", expr="worried"),
                     A("headShake", "@just", len=14)],
            "mara": [A("lean", "@She", len=40), A("headDrop", "@looked", len=24),
                     A("talk", "@said", len=38), A("shrug", "@just", len=20),
                     A("expr", "@reflection", expr="happy")],
        },
        raw={"tags": ["_scene", "held_beat", "ignore:hero@43-end"],
             "waterReflections": [
                 {"actor": "hero", "waterY": -0.02, "alpha": 0.5, "tint": "#8ad4ff"},
                 {"actor": "mara", "waterY": -0.02, "alpha": 0.5, "tint": "#8ad4ff"},
             ],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "rims": moon_rims([0.0, 1.6, 2.0], i=1.45, reach=4.0),
             "cam": [
                 C(0, [1.0, 2.2, 12.0], [0.88, 1.15, 5.2], 46),
                 C("@She-1", [0.98, 2.18, 11.8], [0.88, 1.15, 5.2], 45),
                 C("@She", [-1.8, 5.2, 10.6], [1.45, 0.25, 3.2], 42, cut=True),
                 C("end", [-1.78, 5.08, 10.45], [1.44, 0.25, 3.18], 40),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "@She"]}, {"id": "mara", "f": [0, "end"]},
                         {"at": [0.0, 1.22, 2.0], "name": "moon", "f": ["@She", "end"]}]},
    )

    sb.add_shot(
        "08", set_name=DUSK, cut=True, fit=False, subject="hero", shot="closeup",
        card="closeup: hero asks 'Then where did it go?'",
        figs={"hero": {"at": [0.45, 0.0, 6.0], "facing": -30, "look": "cam"}},
        acts={"hero": [A("talk", 0, len=9999), A("shrug", "@go", len=18),
                       A("expr", "@where", expr="worried")]},
        raw={"tags": ["_scene"],
             "cam": cam2([2.6, 1.45, 8.35], [0.45, 0.58, 6.0], 42, [2.55, 1.44, 8.28], [0.45, 0.58, 6.0], 41)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "09", set_name=DUSK, cut=True, fit=False, subject="two:hero,mara", shot="two_shot",
        card="hero tells Mara to watch the water; both stand at the well's edge",
        figs={
            "hero": {"at": [0.45, 0.0, 6.0], "facing": -55, "look": "cam"},
            "mara": {"at": [1.7, 0.0, 6.05], "facing": 50, "look": "hero"},
        },
        acts={
            "hero": [A("palms", "@told", len=22), A("headDrop", "@watch", len=20),
                     A("expr", 0, expr="worried")],
            "mara": [A("armsCrossed", 12, len=28), A("nod", "@watch", n=2)],
        },
        raw={"tags": ["_scene"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "cam": cam2([4.5, 1.85, 10.2], [1.05, 1.0, 5.65], 48, [4.42, 1.84, 10.1], [1.05, 1.0, 5.65], 47)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "10", set_name=DUSK, cut=True, fit=False, subject="mara", shot="medium",
        card="high three-quarter: Mara leans right over the rim and squints down at the moon in the water, hero watching from the corner of the well",
        figs={
            "hero": {"at": [1.3, 0.0, 5.65], "facing": -14.2, "look": "mara"},
            "mara": {"at": [3.35, 0.0, 4.3], "facing": 124.5, "look": [0.0, 1.25, 2.0]},
        },
        acts={
            "mara": [A("lean", "@leaned", len=30), A("reach", "@leaned", target=[2.25, 2.55, 3.85], len=24),
                     A("headDrop", "@squinted", len=18),
                     A("expr", "@squinted", expr="worried")],
            "hero": [A("lookUp", "@rim", len=20), A("expr", 0, expr="worried")],
        },
        raw={"tags": ["_scene"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "rims": moon_rims([0.0, 1.55, 2.0], i=1.35, reach=3.6),
             "cam": cam2([2.4, 4.9, 10.0], [2.5, 0.3, 2.6], 66, [2.38, 4.78, 9.85], [2.48, 0.3, 2.6], 64)},
        compose={"see": [{"id": "mara", "f": [0, "end"]}, {"id": "hero", "f": [0, "end"]},
                         {"at": [0.0, 1.25, 2.0], "name": "moon", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "11", set_name=DUSK, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="wide",
        card="sky: a cloud swallows the moon's light - cut to the well: the reflection goes out",
        figs={},
        raw={"tags": ["_scene", "empty_beat"],
             "waterReflections": [{"actor": "hero", "waterY": -0.02, "alpha": 0.45, "tint": "#8ad4ff"}],
             "blockProps": [
                 prop(CLOUD_BOXES, [PK(0, [-4.0, 8.0, 1.5]), PK("@crossed", [-0.7, 8.0, 1.5]),
                                    PK("@sky", [-0.15, 8.0, 1.5], hidden=True), PK("end", [-0.15, 8.0, 1.5], hidden=True)], ["cloud"]),
                 prop(MOON_BOXES, [PK(0, MOON_AT), PK("@sky", MOON_AT), PK("@went", MOON_AT, hidden=True),
                                   PK("end", MOON_AT, hidden=True)], ["moon"]),
             ],
             "rims": moon_rims([0.0, 1.6, 2.0], i=1.45, reach=3.6,
                               keys=[[0, 1.0], ["@sky", 1.0], ["@went", 0.0], ["end", 0.0]]),
             "cam": [
                 C(0, [0.2, 5.9, 8.2], [-0.9, 7.5, 1.55], 56),
                 C("@sky-1", [0.1, 5.85, 8.0], [-0.9, 7.5, 1.55], 53),
                 C("@sky", [1.7, 5.9, 3.6], [0.3, 1.0, 2.0], 42, cut=True),
                 C("end", [1.7, 5.78, 3.58], [0.32, 1.0, 2.02], 40),
             ]},
        compose={"see": [{"at": [-1.0, 8.3, 1.6], "name": "cloud", "f": [0, "@sky"]},
                         {"at": [0.0, 1.22, 2.0], "name": "moon", "f": ["@sky", "end"]}]},
    )

    sb.add_shot(
        "12", set_name=DUSK, cut=True, fit=False, subject="two:hero,mara", shot="two_shot",
        card="hero grabs the rope and hauls it up to his chest; Mara lunges in and grabs the back of his coat",
        figs={
            "hero": {"at": [0.35, 0.0, 6.0], "facing": 80.0, "look": [-0.45, 0.6, 6.12]},
            "mara": {"at": [1.75, 0.0, 5.95], "facing": 92.0, "look": "hero"},
        },
        acts={
            "hero": [A("reach", "@grabbed", target=[-0.45, 0.35, 6.10], len=8),
                     A("lift", "@rope", len=999), A("expr", "@rope", expr="worried")],
            "mara": [A("reach", "@grabbed#2", target=[0.62, 1.15, 6.02], len=16),
                     A("lean", "@coat", len=22), A("expr", "@coat", expr="worried")],
        },
        raw={"tags": ["_scene"],
             "blockProps": [
                 prop(ROPE_BOXES, [PK(0, [-0.45, 0.0, 6.12]), PK("@grabbed", [-0.45, 0.0, 6.12]),
                                   PK("@rope", [-0.06, 1.05, 6.07]), PK("@grabbed#2", [-0.06, 1.05, 6.07]),
                                   PK("@coat", [0.22, 1.00, 6.16]), PK("end", [0.22, 1.00, 6.16])], ["rope"]),
             ],
             "cam": cam2([-2.9, 1.65, 9.8], [1.05, 0.93, 5.8], 46, [-2.85, 1.65, 9.7], [1.05, 0.93, 5.8], 45)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]},
                         {"at": [-0.05, 1.2, 6.08], "name": "rope", "f": ["@rope", "end"]}]},
    )

    sb.add_shot(
        "13", set_name=DUSK, cut=True, fit=False, subject="hero", shot="low_angle",
        card="low angle: hero looks up at the empty sky, no moon anywhere",
        figs={"hero": {"at": [0.4, 0.0, 6.0], "facing": -20, "look": "cam"}},
        acts={"hero": [A("lookUp", "@looked", len=24), A("shrug", "@empty", len=20),
                       A("expr", "@too", expr="worried")]},
        raw={"tags": ["_scene"],
             "cam": cam2([2.6, 0.7, 8.6], [0.4, 3.6, 4.4], 62, [2.5, 0.72, 8.45], [0.4, 3.6, 4.4], 60)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    # =====================================================================
    # ACT 2 — THE EMPTY WELL / THE TOWN / THE DRAIN (14-23, night square)
    # =====================================================================
    sb.add_shot(
        "14", set_name=NIGHT, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="over the rim at night: the moon in the well is gone",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "blockProps": [prop(MOON_BOXES, [PK(0, MOON_AT), PK("@gone", MOON_AT, hidden=True), PK("end", MOON_AT, hidden=True)], ["moon"])],
             "rims": moon_rims([0.0, 1.55, 2.0], i=1.35, reach=3.4, keys=[[0, 0.85], ["@gone", 0.0], ["end", 0.0]]),
             "cam": cam2([0.0, 2.6, 3.9], [0.0, 1.12, 2.05], 52, [0.0, 2.58, 3.78], [0.0, 1.12, 2.05], 50)},
        compose={"see": [{"at": [0.0, 1.12, 2.05], "name": "well-water", "f": [0, "end"]}]},
    )

    heroes15 = ["hero", "mara", "neighbor-a", "neighbor-b"]
    figs15 = {
        "hero": {"at": [0.8, 0.0, 5.8], "facing": 0, "look": "cam"},
        "mara": {"at": [3.2, 0.0, 6.8], "facing": 0, "look": "cam"},
        "neighbor-a": {"at": [-0.8, 0.0, 5.8], "facing": 0, "look": "cam"},
        "neighbor-b": {"at": [4.7, 0.0, 5.0], "facing": 0, "look": "cam"},
        "mayor": {"keys": [
            K(0, [7.2, 0.0, 9.4], 134.0, gait="walk"),
            K("@The#2", [5.6, 0.0, 7.7], 134.0, gait="walk"),
            K("end", [5.05, 0.0, 7.3], 134.0, gait="idle"),
        ]},
    }
    sb.add_shot(
        "15", set_name=NIGHT, cut=True, fit=False,
        subject="group:hero,mara,neighbor-a,neighbor-b", shot="wide",
        sub_shots=[
            {"shot": "wide", "subject": "group:hero,mara,neighbor-a,neighbor-b", "start": 0, "end": "@The#2",
             "azimuth": -84, "azimuthTo": -80, "elevation": 14, "fov": 64, "fovTo": 62},
            {"shot": "medium", "subject": "mayor", "start": "@The#2", "end": "end",
             "azimuth": -55, "azimuthTo": -50, "elevation": 5, "fov": 46, "fovTo": 44},
        ],
        card="the whole town comes out with glowing lanterns; cut to the mayor hurrying over in her coat, lantern in hand",
        figs=figs15,
        acts={
            "hero": [A("wave", 0, len=26), A("bounce", 8, len=24), A("expr", 0, expr="worried")],
            "mara": [A("lift", 0, len=999), A("bounce", 10, len=22), A("expr", 0, expr="worried")],
            "neighbor-a": [A("lift", 0, len=999), A("shrug", 6, len=24), A("expr", 0, expr="worried")],
            "neighbor-b": [A("lift", 0, len=999), A("nod", 2, n=2), A("expr", 0, expr="worried")],
            "mayor": [A("lift", 0, len=999), A("lean", "@hurried", len=22), A("expr", "@coat", expr="worried")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "ignore:mayor@0-51",
                                       "exit:hero@52-end", "exit:mara@52-end",
                                       "exit:neighbor-a@52-end", "exit:neighbor-b@52-end",
                                       "ignore:hero@52-end", "ignore:mara@52-end",
                                       "ignore:neighbor-a@52-end", "ignore:neighbor-b@52-end"],
             "armor": {"mayor": [{"f": 0, "tier": "leather", "pieces": ["chest"]}]},
             "wallClocks": [clock(TOWER_CLOCK, 8, 40)],
             "blockProps": [
                 prop(LANTERN_BOXES, [(0, [1.18, 1.0, 5.95]), ("end", [1.18, 1.0, 5.95])], ["lantern-hero"]),
                 prop(LANTERN_BOXES, [(0, [3.58, 1.0, 6.95]), ("end", [3.58, 1.0, 6.95])], ["lantern-mara"]),
                 prop(LANTERN_BOXES, [(0, [-0.42, 1.0, 5.95]), ("end", [-0.42, 1.0, 5.95])], ["lantern-na"]),
                 prop(LANTERN_BOXES, [(0, [5.08, 1.0, 5.15]), ("end", [5.08, 1.0, 5.15])], ["lantern-nb"]),
                 prop(LANTERN_BOXES, [(0, [6.82, 1.0, 9.02]), ("@The#2", [5.22, 1.02, 7.33]),
                                      ("end", [4.69, 1.04, 6.94])], ["lantern-mayor"]),
             ],
             "rims": [
                 rim_fixed("l-hero", [1.18, 1.5, 6.15], color="#ffc46a", i=0.9, reach=4.2, flicker=0.12),
                 rim_fixed("l-mara", [3.58, 1.5, 7.15], color="#ffc46a", i=0.9, reach=4.2, flicker=0.12),
                 rim_fixed("l-na", [-0.42, 1.5, 6.15], color="#ffc46a", i=0.9, reach=4.2, flicker=0.12),
                 rim_fixed("l-nb", [5.08, 1.5, 5.35], color="#ffc46a", i=0.9, reach=4.2, flicker=0.12),
                 rim_fixed("l-mayor", [4.95, 1.55, 7.05], color="#ffc46a", i=1.1, reach=4.6, flicker=0.12),
             ],
             "cam": [
                 C(0, [2.6, 3.4, 17.5], [2.3, 1.25, 5.9], 63),
                 C("@The#2-1", [2.55, 3.35, 17.2], [2.3, 1.25, 5.9], 61),
                 C("@The#2", [2.4, 5.6, 11.0], [5.3, 0.95, 7.45], 50, cut=True),
                 C("end", [2.4, 5.57, 10.88], [5.05, 0.95, 7.35], 48),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "@The#2"]}, {"id": "mara", "f": [0, "@The#2"]},
                         {"id": "neighbor-a", "f": [0, "@The#2"]}, {"id": "neighbor-b", "f": [0, "@The#2"]},
                         {"id": "mayor", "f": ["@The#2", "end"]}]},
    )

    sb.add_shot(
        "16", set_name=NIGHT, cut=True, fit=False, subject="two:hero,mayor", shot="two_shot",
        card="two-shot: the mayor asks the hero what he saw down there",
        figs={
            "hero": {"at": [0.6, 0.0, 5.8], "facing": -10, "look": "cam"},
            "mayor": {"at": [-0.8, 0.0, 5.8], "facing": 15, "look": "hero"},
        },
        acts={
            "mayor": [A("talk", 0, len=9999), A("lean", "@asked", len=26),
                      A("expr", "@asked", expr="worried")],
            "hero": [A("nod", "@saw", n=2), A("expr", 0, expr="worried")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "armor": {"mayor": [{"f": 0, "tier": "leather", "pieces": ["chest"]}]},
             "cam": cam2([0.0, 1.6, 12.8], [-0.04, 1.13, 5.8], 42, [0.02, 1.58, 12.5], [-0.04, 1.13, 5.8], 41)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mayor", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "17", set_name=NIGHT, cut=True, fit=False, subject="hero", shot="closeup",
        card="closeup: hero says 'A moon. Right at the bottom.'",
        figs={"hero": {"at": [0.6, 0.0, 5.8], "facing": -30, "look": "cam"}},
        acts={"hero": [A("talk", 0, len=9999), A("point", "@bottom", target=[0.6, 0.75, 6.65], len=14),
                       A("expr", "@bottom", expr="worried")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "cam": cam2([2.2, 1.5, 8.5], [0.55, 0.52, 5.8], 44, [2.15, 1.49, 8.42], [0.55, 0.52, 5.8], 43)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    gk18 = [
        K(0, [7.4, 0.0, 4.6], 74.7, look=[2.2, 1.1, 7.2], gait="walk"),
        K("@arrived", [6.0, 0.0, 5.0], 74.7, look=[2.2, 1.1, 7.2], gait="walk"),
        K("end", [5.2, 0.0, 5.2], 74.7, look=[2.2, 1.1, 7.2], gait="idle"),
    ]
    sb.add_shot(
        "18", set_name=NIGHT, cut=True, fit=False, subject="golem", shot="medium",
        card="the golem arrives carrying a very long spoon",
        figs={
            "hero": {"at": [2.0, 0.0, 6.9], "facing": 55, "look": "golem"},
            "golem": {"keys": gk18},
        },
        acts={
            "golem": [A("nod", "@spoon", n=2), A("reach", "@arrived", target=[4.65, 1.9, 5.65], len=26)],
            "hero": [A("doubleTake", "@golem", len=16), A("expr", "@spoon", expr="shock")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(SPOON_BOXES, [(0, [7.6, 0.08, 5.6]), ("@arrived", [5.6, 0.08, 5.95]),
                                               ("end", [4.65, 0.08, 6.05])], ["spoon"])],
             "cam": cam2([-0.85, 1.84, 10.2], [4.2, 0.80, 5.7], 57, [-0.84, 1.83, 10.1], [4.16, 0.80, 5.7], 56)},
        compose={"see": [{"id": "golem", "f": [0, "end"]}, {"id": "hero", "f": [0, "end"]}]},
    )

    figs19 = {
        "hero": {"at": [0.9, 0.0, 5.8], "facing": -8, "look": "cam"},
        "neighbor-a": {"at": [-0.45, 0.0, 5.7], "facing": -4, "look": "cam"},
        "mara": {"at": [2.25, 0.0, 6.4], "facing": 6, "look": "cam"},
        "neighbor-b": {"at": [3.45, 0.0, 5.7], "facing": 10, "look": "cam"},
    }
    acts19 = {
        "hero": [A("bounce", "@laughed", len=26), A("pump", "@rolled", len=24),
                 A("expr", "@laughed", expr="excited"), A("shrug", "@sleeves", len=18)],
        "neighbor-a": [A("bounce", "@laughed", len=26), A("pump", "@rolled", len=24),
                       A("expr", "@laughed", expr="happy")],
        "mara": [A("bounce", "@laughed", len=26), A("pump", "@rolled", len=24),
                 A("expr", "@laughed", expr="happy")],
        "neighbor-b": [A("bounce", "@laughed", len=26), A("pump", "@rolled", len=24),
                       A("expr", "@laughed", expr="excited")],
    }
    sb.add_shot(
        "19", set_name=NIGHT, cut=True, fit=False, subject="group:hero,mara,neighbor-b", shot="wide",
        card="everyone laughs, then rolls up their sleeves",
        figs=figs19, acts=acts19,
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "cam": cam2([1.5, 2.45, 15.0], [1.78, 1.0, 5.9], 60, [1.55, 2.42, 14.8], [1.74, 1.0, 5.9], 61)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]},
                         {"id": "neighbor-b", "f": [0, "end"]}, {"id": "neighbor-a", "f": [0, "end"]}]},
    )

    figs20 = {
        "hero": {"at": [1.0, 0.0, 5.8], "facing": -12, "look": "cam"},
        "mayor": {"at": [-0.4, 0.0, 5.8], "facing": -18, "look": "cam"},
        "mara": {"at": [2.2, 0.0, 6.2], "facing": 5, "look": "cam"},
        "neighbor-b": {"at": [3.2, 0.0, 5.5], "facing": 10, "look": "cam"},
    }
    sb.add_shot(
        "20", set_name=NIGHT, cut=True, fit=False, subject="two:hero,mara", shot="medium",
        card="the town drains the well with buckets",
        figs=figs20,
        acts={
            "hero": [A("fists", 0, len=999), A("expr", 0, expr="worried")],
            "mayor": [A("fists", 3, len=999), A("expr", 0, expr="worried")],
            "mara": [A("fists", 6, len=999), A("expr", 0, expr="worried")],
            "neighbor-b": [A("fists", 9, len=999), A("expr", 0, expr="worried")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "armor": {"mayor": [{"f": 0, "tier": "leather", "pieces": ["chest"]}]},
             "blockProps": [
                 prop(BUCKET_BOXES, [(0, [0.87, 0.66, 6.15]), ("@drained", [0.87, 0.72, 6.15]),
                                     ("@well", [0.87, 0.64, 6.15]), ("@buckets", [0.87, 0.72, 6.15]),
                                     ("end", [0.87, 0.68, 6.15])], ["bucket"]),
                 prop(BUCKET_BOXES, [(0, [-0.52, 1.02, 6.15]), ("@drained", [-0.52, 1.09, 6.15]),
                                     ("@well", [-0.52, 1.00, 6.15]), ("@buckets", [-0.52, 1.08, 6.15]),
                                     ("end", [-0.52, 1.04, 6.15])], ["bucket"]),
                 prop(BUCKET_BOXES, [(0, [2.08, 0.98, 6.50]), ("@drained", [2.08, 1.04, 6.50]),
                                     ("@well", [2.08, 0.95, 6.50]), ("@buckets", [2.08, 1.03, 6.50]),
                                     ("end", [2.08, 0.99, 6.50])], ["bucket"]),
                 prop(BUCKET_BOXES, [(0, [3.08, 1.04, 5.85]), ("@drained", [3.08, 1.10, 5.85]),
                                     ("@well", [3.08, 1.01, 5.85]), ("@buckets", [3.08, 1.09, 5.85]),
                                     ("end", [3.08, 1.05, 5.85])], ["bucket"]),
             ],
             "cam": cam2([-2.2, 2.6, 12.2], [1.46, 1.1, 5.6], 61, [-2.15, 2.55, 12.0], [1.44, 1.1, 5.6], 60)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "21", set_name=NIGHT, cut=True, fit=False, subject={"at": [0.0, 1.05, 2.0]}, shot="high_angle",
        card="over the rim: bucket after bucket, the water level drops",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "blockProps": [
                 prop(WATER_BOXES, [(0, [0.0, 1.08, 2.0]), ("@water", [0.0, 1.08, 2.0]),
                                    ("@dropped", [0.0, 0.72, 2.0]), (50, [0.0, 0.42, 2.0]),
                                    ("end", [0.0, 0.30, 2.0])], ["water"]),
                 prop(BUCKET_BOXES, [(0, [1.0, 1.10, 3.2]), (9, [1.05, 2.30, 4.05]),
                                     (30, [0.95, 3.30, 4.25]), ("end", [0.92, 3.45, 4.30])], ["bucket"]),
                 prop(BUCKET_BOXES, [(0, [0.25, 1.25, 3.0]), (16, [0.30, 2.30, 4.05]),
                                     (34, [0.20, 3.00, 4.20]), ("end", [0.18, 3.15, 4.25])], ["bucket"]),
             ],
             "bursts": [
                 {"f": 7, "at": [1.0, 1.15, 3.2], "colors": ["#bfe4ff", "#ffffff", "#7fc4ff"], "n": 12, "speed": 1.3, "size": 0.08},
                 {"f": 14, "at": [0.3, 1.25, 3.0], "colors": ["#bfe4ff", "#ffffff", "#7fc4ff"], "n": 12, "speed": 1.3, "size": 0.08},
             ],
             "cam": cam2([1.8, 4.2, 7.0], [0.0, 0.9, 2.1], 54, [1.72, 4.05, 6.85], [0.0, 0.9, 2.1], 52)},
        compose={"see": [{"at": [0.0, 1.0, 2.1], "name": "well-water", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "22", set_name=WELL, cut=True, fit=False, subject="golem", shot="medium",
        card="at the bottom of the drained well, the golem stirs the mud with his spoon",
        figs={"golem": {"at": [2.3, 0.0, 0.1], "facing": 49.8, "look": [1.0, 0.3, 1.15]}},
        acts={"golem": [A("lean", "@stirred", len=28), A("pump", "@spoon", len=26),
                        A("nod", "@mud", n=2)]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [
                 prop(MUD_BOXES, [(0, [1.0, 0.06, 1.15]), ("@stirred", [1.06, 0.08, 1.2]), ("end", [1.0, 0.06, 1.15])], ["mud"]),
                 prop(SPOON_BOXES, [
                     PK(0, [1.05, 0.14, 1.28], rot=[-18, 0, -38]),
                     PK("@stirred", [0.88, 0.10, 1.16], rot=[-12, 0, -34]),
                     PK("@mud", [1.08, 0.14, 1.30], rot=[-20, 0, -42]),
                     PK("@spoon", [0.92, 0.11, 1.18], rot=[-14, 0, -36]),
                     PK("end", [0.98, 0.13, 1.24], rot=[-18, 0, -38]),
                 ], ["spoon"]),
             ],
             "cam": cam2([-3.6, 2.4, -2.0], [1.6, 1.0, 0.6], 58, [-3.55, 2.38, -1.9], [1.6, 1.0, 0.6], 56)},
        compose={"see": [{"id": "golem", "f": [0, "end"]}, {"at": [1.0, 0.25, 1.15], "name": "mud", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "23", set_name=NIGHT, cut=True, fit=False, subject="two:hero,mara", shot="medium",
        card="hero's hands are cold; Mara holds the lantern beside the well",
        figs={
            "hero": {"at": [0.6, 0.0, 5.8], "facing": -15, "look": "cam"},
            "mara": {"at": [2.0, 0.0, 6.3], "facing": 25, "look": "hero"},
        },
        acts={
            "hero": [A("fists", "@hands", len=26), A("expr", "@cold", expr="sad")],
            "mara": [A("reach", "@held", target=[1.82, 1.3, 6.55], len=24),
                     A("lift", "@held", len=999), A("expr", "@lantern", expr="worried")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LANTERN_BOXES, [(0, [1.58, 1.00, 6.25]), ("@hands", [1.58, 1.00, 6.25]),
                                                 ("@held", [1.82, 1.02, 6.55]), ("end", [1.78, 1.00, 6.50])], ["lantern"])],
             "rims": lantern_rims([1.8, 1.4, 6.5], i=0.9, reach=4.0, spill=[1.6, 1.5, 6.4]),
             "cam": cam2([0.4, 1.7, 12.6], [1.35, 1.15, 5.95], 48, [0.35, 1.68, 12.5], [1.35, 1.15, 5.95], 47)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]}]},
    )

    # =====================================================================
    # ACT 3 — THE OLD LANTERN IN THE DRAINED WELL (24-32, well shaft)
    # =====================================================================
    sb.add_shot(
        "24", set_name=WELL, cut=True, fit=False, subject={"at": [0.5, 1.25, 2.5]}, shot="wide",
        card="inside the drained well: something glows on the mossy plinth at the bottom",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "blockProps": [prop(LANTERN_BOXES, [(0, LANTERN_REST)], ["lantern"])],
             "rims": lantern_rims([0.5, 1.45, 2.5], i=1.25, reach=3.8,
                                  keys=[[0, 0.0], ["@glowed", 1.0], ["end", 1.0]], spill=[0.5, 1.35, 2.2]),
             "bursts": [{"f": "@glowed", "at": [0.5, 1.45, 2.5], "colors": ["#ffd88a", "#fff0b0", "#ffb84d"], "n": 10, "speed": 1.0, "size": 0.08}],
             "cam": cam2([-2.2, 2.1, -1.6], [0.4, 1.1, 2.4], 50, [-1.9, 2.0, -1.2], [0.4, 1.1, 2.4], 46)},
        compose={"see": [{"at": [0.5, 1.3, 2.5], "name": "lantern", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "25", set_name=WELL, cut=True, fit=False, subject={"at": [0.5, 1.25, 2.5]}, shot="closeup",
        card="closeup: it isn't round - it's an old lantern with a handle",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "blockProps": [prop(LANTERN_BOXES, [(0, LANTERN_REST)], ["lantern"])],
             "rims": lantern_rims([0.5, 1.4, 2.5], i=1.15, reach=3.4, spill=[0.5, 1.3, 2.2]),
             "cam": cam2([-0.9, 1.6, 0.2], [0.48, 1.25, 2.5], 40, [-0.8, 1.55, 0.45], [0.48, 1.25, 2.5], 36)},
        compose={"see": [{"at": [0.5, 1.35, 2.5], "name": "lantern", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "26", set_name=WELL, cut=True, fit=False, subject="hero", shot="low_angle",
        card="low angle: hero leans on the well rim and realizes it isn't the moon",
        figs={"hero": {"at": [0.5, 4.0, 5.5], "facing": 178, "look": "cam"}},
        acts={"hero": [A("headShake", "@realized", len=18), A("shrug", "@moon", len=20),
                       A("expr", "@realized", expr="shock")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LANTERN_BOXES, [(0, LANTERN_REST)], ["lantern"])],
             "rims": [rim_fixed("hero-warm", [0.5, 2.1, 4.7], color="#ffc46a", i=1.2, reach=5.0, flicker=0.08)]
                     + lantern_rims([0.5, 1.4, 2.5], i=0.9, reach=3.2),
             "cam": cam2([0.3, 1.0, -1.2], [0.5, 4.85, 5.3], 46, [0.35, 1.1, -0.8], [0.5, 4.85, 5.3], 42)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "27", set_name=WELL, cut=True, fit=False, subject={"at": [0.5, 1.25, 2.5]}, shot="three_quarter",
        card="the old lantern, left at the bottom of the well years ago",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "blockProps": [prop(LANTERN_BOXES, [(0, LANTERN_REST)], ["lantern"])],
             "rims": lantern_rims([0.5, 1.4, 2.5], i=1.2, reach=3.8, spill=[0.6, 1.3, 2.2]),
             "cam": cam2([2.9, 1.7, -2.2], [0.2, 1.0, 2.35], 52, [2.6, 1.6, -1.9], [0.2, 1.0, 2.35], 48)},
        compose={"see": [{"at": [0.5, 1.3, 2.5], "name": "lantern", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "28", set_name=WELL, cut=True, fit=False, subject="mayor", shot="medium",
        card="the mayor lowers the ladder down into the empty well",
        figs={"mayor": {"at": [-1.6, 4.0, 5.35], "facing": -160, "look": [0.4, 1.0, 3.0]}},
        acts={"mayor": [A("lean", "@lowered", len=40),
                        A("reach", "@lowered", target=[-1.2, 3.55, 4.75], len=46),
                        A("expr", "@lowered", expr="worried")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LADDER_BOXES, [(0, [-1.2, 2.0, 4.75]), ("@lowered", [-1.2, 1.0, 4.75]),
                                                ("end", [-1.2, 0.15, 4.75])], ["ladder"])],
             "cam": cam2([1.9, 1.4, -1.6], [-0.9, 2.7, 4.8], 52, [1.86, 1.39, -1.56], [-0.9, 2.69, 4.8], 51)},
        compose={"see": [{"id": "mayor", "f": [0, "end"]}]},
    )

    mk29 = [
        K(0, [-1.5, 2.4, 4.45], 180, gait="climb"),
        K("@climbed", [-1.5, 1.7, 4.4], 180, gait="climb"),
        K("@down", [-1.5, 0.7, 4.35], 180, gait="climb"),
        K("@and", [-1.5, 0.0, 4.25], 180, gait="walk"),
        K("@held", [-0.75, 0.0, 3.45], 180, gait="idle"),
        K("end", [-0.75, 0.0, 3.45], 180, gait="idle"),
    ]
    sb.add_shot(
        "29", set_name=WELL, cut=True, fit=False, subject="mayor", shot="three_quarter",
        card="the mayor climbs down the ladder and holds the old lantern up to the sky",
        figs={"mayor": {"keys": mk29}},
        acts={"mayor": [A("climb", 0, len=18), A("armsUp", "@held", len=999),
                        A("expr", "@held", expr="excited")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "airborne:mayor@0-18"],
             "blockProps": [prop(LADDER_BOXES, [(0, [-1.4, 0.0, 4.62]), ("end", [-1.4, 0.0, 4.62])], ["ladder"]),
                            prop(LADDER_BOXES, [(0, [-1.4, 2.0, 4.62]), ("end", [-1.4, 2.0, 4.62])], ["ladder"]),
                            prop(LANTERN_BOXES, [(0, LANTERN_REST), (16, LANTERN_REST),
                                                 (22, [-0.45, 1.70, 3.25]), (31, [-0.75, 2.25, 3.35]),
                                                 ("end", [-0.75, 2.25, 3.35])], ["lantern"])],
             "rims": [
                 rim_fixed("lantern-rest", [0.5, 1.5, 2.5], color="#ffc46a", i=1.0, reach=4.0, flicker=0.12,
                           keys=[[0, 0.8], ["@and", 0.8], ["@up", 0.0]]),
                 rim_fixed("lantern-carry", [-0.45, 2.1, 3.25], color="#ffc46a", i=1.3, reach=4.5, flicker=0.12,
                           keys=[[0, 0.0], ["@and", 0.0], ["@up", 1.0], ["end", 1.0]]),
                 rim_fixed("lantern-high", [-0.75, 2.75, 3.35], color="#ffc46a", i=1.3, reach=4.8, flicker=0.12,
                           keys=[[0, 0.0], ["@up", 0.0], ["@sky", 1.0], ["end", 1.0]]),
             ],
             "cam": [
                 C(0, [2.55, 0.98, -2.68], [-0.68, 1.47, 3.12], 52),
                 C("@climbed", [2.52, 0.97, -2.64], [-0.66, 1.46, 3.11], 51),
                 C("@down", [2.5, 0.96, -2.60], [-0.64, 1.45, 3.1], 50),
                 C("@held", [2.47, 0.95, -2.57], [-0.63, 1.45, 3.1], 49),
                 C("end", [2.45, 0.95, -2.55], [-0.63, 1.45, 3.1], 49),
             ]},
        compose={"see": [{"id": "mayor", "f": [0, "end"]},
                         {"at": [0.5, 1.3, 2.5], "name": "lantern-rest", "f": [0, "@held"]},
                         {"at": [-0.7, 2.1, 3.3], "name": "lantern-up", "f": ["@up", "end"]}]},
    )

    sb.add_shot(
        "30", set_name=WELL, cut=True, fit=False, subject="mayor", shot="medium",
        card="the old lantern glows warm and round in her hands like a little moon",
        figs={"mayor": {"at": [-1.8, 0.0, 2.5], "facing": -140, "look": "cam"}},
        acts={"mayor": [A("lift", "@glowed", len=999), A("nod", "@warm", n=2),
                        A("expr", "@glowed", expr="happy")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LANTERN_BOXES, [(0, [-1.52, 0.98, 2.15]), ("@glowed", [-1.52, 1.02, 2.15]),
                                                 ("end", [-1.52, 1.02, 2.15])], ["lantern"])],
             "rims": lantern_rims([-1.52, 1.4, 2.15], i=1.35, reach=4.2, keys=[[0, 0.85], ["@glowed", 1.0], ["end", 1.0]],
                                  spill=[-1.6, 1.3, 2.3])
                     + [rim_fixed("cool", [0.6, 1.5, 0.0], color="#8fb4ff", i=0.5, reach=5.0, flicker=0.0)],
             "bursts": [{"f": "@glowed", "at": [-1.52, 1.30, 2.15], "colors": ["#ffd88a", "#fff2bc", "#ffb84d"], "n": 12, "speed": 1.1, "size": 0.09}],
             "cam": cam2([1.3, 1.5, -0.8], [-1.25, 0.98, 2.25], 44, [1.25, 1.5, -0.7], [-1.25, 0.90, 2.25], 42)},
        compose={"see": [{"id": "mayor", "f": [0, "end"]}]},
    )

    figs31 = {
        "hero": {"at": [-1.02, 0.0, 2.5], "facing": -165, "look": "cam"},
        "mara": {"at": [1.3, 0.0, 2.8], "facing": 175, "look": "cam"},
        "mayor": {"at": [0.1, 0.0, 1.2], "facing": -176, "look": "cam"},
    }
    sb.add_shot(
        "31", set_name=WELL, cut=True, fit=False, subject="group:hero,mara,mayor", shot="wide",
        card="the whole square goes quiet around the glowing lantern",
        figs=figs31,
        acts={
            "hero": [A("nod", "@whole", n=2), A("expr", 0, expr="shock")],
            "mara": [A("armsCrossed", 4, len=26), A("expr", 0, expr="shock")],
            "mayor": [A("lift", 0, len=999), A("expr", 0, expr="happy")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LANTERN_BOXES, [(0, [0.12, 1.00, 0.78]), ("end", [0.12, 1.00, 0.78])], ["lantern"])],
             "rims": lantern_rims([0.12, 1.35, 0.92], i=1.35, reach=4.6, spill=[0.12, 1.2, 1.35])
                     + [rim_fixed("cool-fill", [0.4, 2.0, -1.0], color="#8fb4ff", i=0.55, reach=8.0, flicker=0.0)],
             "cam": cam2([0.4, 2.45, -3.3], [0.0, 1.12, 1.9], 62, [0.35, 2.4, -3.05], [0.0, 1.12, 1.9], 64)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]},
                         {"id": "mayor", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "32", set_name=WELL, cut=True, fit=False, subject="two:mayor,hero", shot="two_shot",
        card="two-shot: the mayor says the lantern should shine where everyone can see",
        figs={
            "mayor": {"at": [0.15, 0.0, 0.4], "facing": -155, "look": "cam"},
            "hero": {"at": [-0.65, 0.0, 1.0], "facing": -127, "look": "mayor"},
        },
        acts={
            "mayor": [A("talk", 0, len=9999), A("lift", "@shine", len=999),
                      A("nod", "@everyone", n=2), A("expr", "@said", expr="happy")],
            "hero": [A("nod", "@see", n=2), A("expr", "@said", expr="happy")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LANTERN_BOXES, [(0, [0.34, 0.90, 0.05]), ("@shine", [0.34, 1.05, 0.05]),
                                                 ("end", [0.34, 1.05, 0.05])], ["lantern"])],
             "rims": lantern_rims([0.34, 1.4, 0.25], i=1.35, reach=4.6, spill=[0.2, 1.3, 0.5])
                     + [rim_fixed("cool-fill", [0.4, 2.0, -1.0], color="#8fb4ff", i=0.55, reach=8.0, flicker=0.0)],
             "cam": cam2([1.30, 1.70, -2.90], [-0.05, 0.76, 0.50], 47, [1.22, 1.68, -2.80], [-0.05, 0.76, 0.48], 46)},
        compose={"see": [{"id": "mayor", "f": [0, "end"]}, {"id": "hero", "f": [0, "end"]}]},
    )

    # =====================================================================
    # ACT 4 — THE CLOCK TOWER (33-37)
    # =====================================================================
    hk33 = [
        K(0, [0.6, 0.0, -1.6], 95.2, gait="run"),
        K("@carried", [-0.8, 0.0, -1.7], 94.0, gait="run"),
        K("end", [-2.8, 0.0, -1.8], 91.0, gait="walk"),
    ]
    sb.add_shot(
        "33", set_name=NIGHT, cut=True, fit=False, subject="hero", shot="follow_rear",
        card="chase behind the hero: he carries the old lantern across the square toward the clock tower, tower ahead",
        figs={"hero": {"keys": hk33}},
        acts={"hero": [A("lift", 0, len=999), A("expr", 0, expr="happy")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "wallClocks": [clock(TOWER_CLOCK, 8, 40)],
             "blockProps": [prop(LANTERN_BOXES, [(0, [0.95, 0.68, -1.69]), ("@carried", [-0.45, 0.68, -1.79]),
                                                 ("end", [-2.45, 0.68, -1.89])], ["lantern"])],
             "rims": [{"actor": "hero", "color": "#ffc46a", "i": 1.25, "back": 0.8, "up": 1.3,
                       "reach": 4.8, "flicker": 0.1},
                      rim_fixed("lantern-glow", [-1.0, 1.5, -1.6], color="#ffc46a", i=1.1, reach=6.0, flicker=0.15)],
             "cam": [
                 C(0, [6.3, 2.0, -0.3], [-4.0, 1.45, -2.4], 61),
                 C("@carried", [5.6, 2.0, -0.6], [-4.8, 1.5, -2.4], 59),
                 C("end", [4.9, 2.0, -0.9], [-5.8, 1.6, -2.4], 57),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"at": [-9.5, 8.4, -4.9], "name": "clock", "f": [0, "end"]}]},
    )

    hk34 = [
        K(0, [0.5, 0.0, 5.6], 180, gait="climb"),
        K("@climbed", [0.5, 1.4, 4.1], 180, gait="climb"),
        K("@step", [0.5, 2.8, 2.9], 180, gait="climb"),
        K("end", [0.5, 4.0, 1.5], 180, gait="idle"),
    ]
    sb.add_shot(
        "34", set_name=TOWER, cut=True, fit=False, subject="hero", shot="medium",
        card="hero climbs the clock tower stairs step by step carrying the lantern",
        figs={"hero": {"keys": hk34}},
        acts={"hero": [A("climb", 0, len=999), A("lift", 0, len=999), A("expr", 0, expr="happy")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "airborne:hero@0-end"],
             "blockProps": [prop(LANTERN_BOXES, [(0, [0.5, 0.72, 5.3]), ("@climbed", [0.5, 2.12, 3.8]),
                                                 ("@step", [0.5, 3.52, 2.6]), ("end", [0.5, 4.72, 1.2])], ["lantern"])],
             "rims": [{"actor": "hero", "color": "#ffc46a", "i": 1.1, "back": 0.7, "up": 1.0,
                       "reach": 5.0, "flicker": 0.12},
                      rim_fixed("stairs-warm", [0.5, 2.6, 3.6], color="#ffc46a", i=1.1, reach=6.5, flicker=0.12)],
             "cam": [
                 C(0, [-4.8, 5.45, 5.0], [0.55, 1.12, 5.3], 48),
                 C("@climbed", [-4.6, 5.6, 3.2], [0.5, 2.45, 4.0], 48),
                 C("@step", [-4.6, 6.0, 1.8], [0.5, 3.75, 2.4], 48),
                 C("end", [-4.6, 6.4, 1.0], [0.5, 4.85, 1.9], 48),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "35", set_name=TOWER, cut=True, fit=False, subject="hero", shot="over_shoulder",
        card="hero hangs the old lantern on the tower hook",
        figs={"hero": {"at": [0.5, 5.0, -0.5], "facing": 180, "look": [0.5, 6.55, -1.55]}},
        acts={"hero": [A("reach", "@hung", target=[0.5, 6.35, -1.55], len=26),
                       A("nod", "@hung", n=2), A("expr", "@hung", expr="happy")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [
                 prop(HOOK_BOXES, [(0, [0.5, 6.55, -1.55]), ("end", [0.5, 6.55, -1.55])], ["hook"]),
                 prop(LANTERN_BOXES, [(0, [0.5, 5.6, -0.9]), ("@hung", [0.5, 6.05, -1.55]), ("end", [0.5, 6.05, -1.55])], ["lantern"]),
             ],
             "rims": [
                 rim_fixed("lantern", [0.5, 6.5, -1.35], color="#ffc46a", i=1.6, reach=4.5, flicker=0.12,
                           keys=[[0, 0.7], ["@hung", 1.0], ["end", 1.0]]),
                 rim_fixed("carried", [0.5, 5.9, -1.0], color="#ffc46a", i=1.0, reach=3.5, flicker=0.12,
                           keys=[[0, 1.0], ["@hung", 0.0], ["end", 0.0]]),
             ],
             "bursts": [{"f": "@hung", "at": [0.5, 6.55, -1.5], "colors": ["#ffd88a", "#fff0b0", "#ffcf6a"], "n": 14, "speed": 1.1, "size": 0.08}],
             "cam": [C(0, [1.8, 6.1, 4.2], [0.42, 6.0, -1.7], 48),
                     C("end", [1.86, 6.06, 4.05], [0.43, 5.92, -1.7], 46)]},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "36", set_name=NIGHT, cut=True, fit=False, subject={"at": [-9.4, 6.2, -4.6]}, shot="wide",
        card="the lantern's light spills out over every roof in town; hero and mayor look up at the glowing tower",
        figs={
            "hero": {"at": [0.6, 0.0, 5.8], "facing": 0, "look": "cam"},
            "mayor": {"at": [3.0, 0.0, 6.6], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [A("lookUp", "@spilled", len=26), A("expr", 0, expr="happy")],
            "mayor": [A("lookUp", "@spilled", len=24), A("expr", 0, expr="happy")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "wallClocks": [clock(TOWER_CLOCK, 9, 15)],
             "blockProps": [prop(TOWER_LANTERN_BOXES_BIG, [(0, TOWER_LANTERN), ("end", TOWER_LANTERN)], ["lantern"])],
             "rims": [
                 rim_fixed("lantern", [-9.4, 6.55, -4.2], color="#ffc46a", i=4.5, reach=10.0, flicker=0.15),
                 rim_fixed("spill-town", [0.0, 7.0, 4.0], color="#ffd89a", i=2.2, reach=14.0, flicker=0.09),
                 rim_fixed("spill-square", [6.0, 6.0, 2.0], color="#ffd89a", i=1.8, reach=12.0, flicker=0.09),
                 rim_fixed("spill-clock", [-4.0, 7.0, 2.0], color="#ffd89a", i=1.8, reach=12.0, flicker=0.09),
             ],
             "bursts": [{"f": "@spilled", "at": [-9.4, 6.5, -4.4], "colors": ["#ffd88a", "#fff0b0", "#ffcf6a", "#ffb347"], "n": 40, "speed": 2.6, "size": 0.18}],
             "light": {"hemi": 1.45, "hemiSky": "#ffd9a8", "hemiGround": "#3a3147", "sunI": 0.75, "sun": "#ffcf8a", "blockLight": 14},
             "cam": cam2([6.0, 7.0, 19.0], [-6.5, 4.4, -1.5], 84, [5.95, 7.0, 19.1], [-6.4, 4.2, -1.5], 83)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mayor", "f": [0, "end"]},
                         {"at": [-9.4, 6.6, -4.7], "name": "lantern", "f": [0, "end"]},
                         {"at": [-9.5, 8.4, -4.9], "name": "clock", "f": [0, "end"]}]},
    )

    hk37 = [
        K(0, [-4.0, 0.0, 7.0], -106.7, gait="run"),
        K("@ran", [-2.0, 0.0, 6.9], -97.0, gait="run"),
        K("end-8", [0.0, 0.0, 6.8], -93.0, gait="idle"),
        K("end", [0.0, 0.0, 6.8], 180.0, gait="idle"),
    ]
    sb.add_shot(
        "37", set_name=NIGHT, cut=True, fit=False, subject="hero", shot="wide",
        card="hero runs back across the square to the well",
        figs={"hero": {"keys": hk37}},
        acts={"hero": [A("pump", 0, len=30), A("expr", "@ran", expr="worried")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(WATER_BOXES, [(0, [0.0, 1.02, 2.0]), ("end", [0.0, 1.02, 2.0])], ["water"])],
             "cam": [
                 C(0, [2.4, 1.9, 11.4], [-2.0, 1.1, 6.6], 58),
                 C("@ran", [2.6, 1.95, 11.1], [-1.4, 1.2, 6.2], 56),
                 C("end", [2.8, 2.0, 10.8], [0.0, 1.25, 5.6], 58),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    # =====================================================================
    # ACT 5 — HOME: THE MOON IN THE WELL (38-42)
    # =====================================================================
    sb.add_shot(
        "38", set_name=NIGHT, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="over the rim: down in the water, the moon is back",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT, True), ("@back", MOON_AT), ("end", MOON_AT)], ["moon"])],
             "rims": moon_rims([0.0, 1.55, 2.0], i=1.35, reach=3.6, keys=[[0, 0.0], ["@back", 1.0], ["end", 1.0]]),
             "bursts": [{"f": "@back", "at": [0.0, 1.25, 2.0], "colors": ["#fff6c8", "#ffffff", "#ffe68a"], "n": 12, "speed": 1.1, "size": 0.09}],
             "cam": cam2([-0.6, 3.9, 7.3], [0.0, 1.05, 2.05], 44, [-0.45, 3.5, 6.4], [0.0, 1.05, 2.05], 38)},
        compose={"see": [{"at": [0.0, 1.15, 2.05], "name": "well-water", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "39", set_name=NIGHT, cut=True, fit=False, subject="hero", shot="low_angle",
        card="low angle: hero looks up - it wasn't the sky's moon, it was ours",
        figs={"hero": {"at": [0.6, 0.0, 5.8], "facing": -20, "look": "cam"}},
        acts={"hero": [A("lookUp", "@sky's", len=24), A("patChest", "@ours", len=22),
                       A("expr", "@ours", expr="happy")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "rims": moon_rims([0.0, 1.6, 2.0], i=1.35, reach=3.8),
             "cam": cam2([2.6, 1.35, 10.7], [0.2, 1.5, 5.0], 64, [2.45, 1.3, 10.4], [0.2, 1.43, 5.0], 60)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "40", set_name=NIGHT, cut=True, fit=False, subject={"at": [-9.4, 6.2, -4.8]}, shot="wide",
        card="establishing: our lantern glows on the clock tower every night",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "wallClocks": [clock(TOWER_CLOCK, 9, 30)],
             "blockProps": [prop(TOWER_LANTERN_BOXES, [(0, TOWER_LANTERN), ("end", TOWER_LANTERN)], ["lantern"])],
             "rims": [
                 rim_fixed("lantern", [-9.4, 6.55, -4.3], color="#ffc46a", i=3.8, reach=9.0, flicker=0.15),
                 rim_fixed("spill-street", [2.0, 6.0, 3.0], color="#ffd89a", i=1.5, reach=16.0, flicker=0.09),
             ],
             "bursts": [{"f": "@glows", "at": [-9.4, 6.2, -4.7], "colors": ["#ffd88a", "#fff0b0", "#ffcf6a"], "n": 22, "speed": 1.4, "size": 0.12}],
             "cam": [C(0, [-3.8, 3.6, 4.2], [-9.5, 7.2, -4.85], 46),
                     C("end", [-4.05, 3.95, 4.0], [-9.5, 7.25, -4.85], 42)]},
        compose={"see": [{"at": [-9.4, 6.6, -4.7], "name": "lantern", "f": [0, "end"]},
                         {"at": [-9.5, 8.4, -4.9], "name": "clock", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "41", set_name=NIGHT, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="over the rim: every night, the moon sits in our well",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "rims": moon_rims([0.0, 1.55, 2.0], i=1.4, reach=3.8),
             "cam": cam2([1.25, 3.2, 5.7], [0.0, 1.08, 2.1], 50, [1.1, 3.05, 5.45], [0.0, 1.06, 2.1], 46)},
        compose={"see": [{"at": [0.0, 1.16, 2.05], "name": "moon", "f": [0, "end"]}]},
    )

    figs42 = {
        "hero": {"at": [0.6, 0.0, 5.8], "facing": -15, "look": "cam"},
        "mara": {"at": [2.1, 0.0, 6.5], "facing": -5, "look": "cam"},
        "mayor": {"at": [-0.8, 0.0, 5.8], "facing": -25, "look": "cam"},
    }
    sb.add_shot(
        "42", set_name=NIGHT, cut=True, fit=False, subject="group:hero,mara,mayor", shot="wide",
        card="ending: in this town, we keep a moon in the well - friends and mayor smile by the well",
        figs=figs42,
        acts={
            "hero": [A("wave", 0, len=30), A("nod", 14, n=2), A("expr", 0, expr="happy")],
            "mara": [A("wave", 4, len=28), A("bounce", 16, len=24), A("expr", 0, expr="happy")],
            "mayor": [A("wave", 8, len=28), A("nod", 22, n=2), A("expr", 0, expr="happy")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "wallClocks": [clock(TOWER_CLOCK, 9, 45)],
             "blockProps": [
                 prop(MOON_BOXES, [(0, MOON_AT), ("end", MOON_AT)], ["moon"]),
                 prop(TOWER_LANTERN_BOXES_BIG, [(0, TOWER_LANTERN), ("end", TOWER_LANTERN)], ["lantern"]),
             ],
             "rims": [
                 rim_fixed("tower-glow", [-9.4, 6.55, -4.2], color="#ffc46a", i=3.2, reach=14.0, flicker=0.12),
                 rim_fixed("spill-street", [0.0, 6.0, 3.0], color="#ffd89a", i=1.4, reach=18.0, flicker=0.09),
             ] + moon_rims([0.0, 1.55, 2.0], i=1.4, reach=4.0),
             "fadeBlack": [[0, 0], ["end-14", 0], ["end", 0.6]],
             "cam": cam2([5.2, 6.1, 12.5], [-2.4, 0.65, 2.3], 74, [5.1, 6.08, 12.4], [-2.4, 0.63, 2.3], 72)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]},
                         {"id": "mayor", "f": [0, "end"]},
                         {"at": [0.0, 1.2, 2.05], "name": "moon", "f": [0, "end"]},
                         {"at": [-9.4, 6.6, -4.7], "name": "lantern", "f": [0, "end"]}]},
    )

    out = sb.write(proj_dir)
    ak_p = proj_dir / "anim" / "autokey.json"
    data = json.loads(ak_p.read_text(encoding="utf-8"))
    data["maxCuts"] = 42
    ak_p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    build_autokey(PROJ)
