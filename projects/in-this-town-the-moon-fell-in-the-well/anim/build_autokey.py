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
TOWER_LANTERN = [-9.4, 6.30, -4.82]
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


def prop(boxes, keys, tags=None, shadow=True):
    path = []
    for i, item in enumerate(keys):
        fr, pt = item[0], item[1]
        hid = bool(item[2]) if len(item) > 2 else False
        d = {"f": fr, "at": at3(pt), "facing": 0.0, "hidden": hid}
        if i:
            d["ease"] = "inOut"
        path.append(d)
    return {"path": path, "boxes": boxes, "shadow": bool(shadow), "tags": list(tags or [])}


def held(item, who, pid=None):
    return {"id": pid or f"{item}-{who}", "item": item, "heldBy": who}


def clock(at, hour, minute, facing=0, size=2.6):
    return {"at": at3(at), "facing": facing, "size": size, "hour": hour, "minute": minute}


# Round white glowing disc (the "moon"): an octagon built from a 3x3 union of overlapping
# white boxes, with a smaller raised top layer so it reads as a thick round coin, not a
# square pyramid. Textures: block/white_wool (base) + block/snow (bright top).
_WHITE = "block/white_wool"
_SNOW = "block/snow"
MOON_BOXES = [
    # base layer: cross + diagonal corner fills -> rounded octagon silhouette ~0.96 across
    bx([0.56, 0.12, 0.56], [0, 0, 0], _WHITE, color="#ffffff"),
    bx([0.22, 0.12, 0.40], [0.37, 0, 0], _WHITE, color="#ffffff"),
    bx([0.22, 0.12, 0.40], [-0.37, 0, 0], _WHITE, color="#ffffff"),
    bx([0.40, 0.12, 0.22], [0, 0, 0.37], _WHITE, color="#ffffff"),
    bx([0.40, 0.12, 0.22], [0, 0, -0.37], _WHITE, color="#ffffff"),
    bx([0.26, 0.12, 0.26], [0.29, 0, 0.29], _WHITE, color="#ffffff"),
    bx([0.26, 0.12, 0.26], [-0.29, 0, 0.29], _WHITE, color="#ffffff"),
    bx([0.26, 0.12, 0.26], [0.29, 0, -0.29], _WHITE, color="#ffffff"),
    bx([0.26, 0.12, 0.26], [-0.29, 0, -0.29], _WHITE, color="#ffffff"),
    # raised top: smaller rounded cap, bright snow white, gives thickness + glow highlight
    bx([0.46, 0.07, 0.46], [0, 0.12, 0], _SNOW, color="#ffffff"),
    bx([0.18, 0.07, 0.34], [0.28, 0.12, 0], _SNOW, color="#ffffff"),
    bx([0.18, 0.07, 0.34], [-0.28, 0.12, 0], _SNOW, color="#ffffff"),
    bx([0.34, 0.07, 0.18], [0, 0.12, 0.28], _SNOW, color="#ffffff"),
    bx([0.34, 0.07, 0.18], [0, 0.12, -0.28], _SNOW, color="#ffffff"),
    bx([0.24, 0.06, 0.24], [0, 0.19, 0], _SNOW, color="#ffffff"),
]
LANTERN_BOXES = [
    bx([0.34, 0.06, 0.34], [0, 0, 0], color="#2a2a2a"),
    bx([0.24, 0.32, 0.24], [0, 0.06, 0], color="#ffd88a"),
    bx([0.38, 0.06, 0.38], [0, 0.38, 0], color="#2a2a2a"),
    bx([0.05, 0.36, 0.05], [-0.155, 0.06, -0.155], color="#3a3a3a"),
    bx([0.05, 0.36, 0.05], [0.155, 0.06, -0.155], color="#3a3a3a"),
    bx([0.05, 0.36, 0.05], [-0.155, 0.06, 0.155], color="#3a3a3a"),
    bx([0.05, 0.36, 0.05], [0.155, 0.06, 0.155], color="#3a3a3a"),
    bx([0.05, 0.24, 0.05], [-0.17, 0.44, 0], color="#3a3a3a"),
    bx([0.05, 0.24, 0.05], [0.17, 0.44, 0], color="#3a3a3a"),
    bx([0.39, 0.05, 0.05], [0, 0.68, 0], color="#3a3a3a"),
]
BUCKET_BOXES = [
    bx([0.30, 0.28, 0.30], [0, 0, 0], color="#8f9aa8"),
    bx([0.34, 0.05, 0.34], [0, 0.28, 0], color="#6f7a88"),
    bx([0.34, 0.04, 0.04], [0, 0.36, 0], color="#59626e"),
]
NET_BOXES = [
    bx([0.05, 1.15, 0.05], [0, 0, 0], color="#6b4a2a"),
    bx([0.44, 0.05, 0.05], [0, 1.12, 0], color="#6b4a2a"),
    bx([0.36, 0.30, 0.05], [0, 0.82, 0], color="#d9d9d9"),
    bx([0.05, 0.30, 0.05], [-0.18, 0.82, 0], color="#a8a8a8"),
    bx([0.05, 0.30, 0.05], [0.18, 0.82, 0], color="#a8a8a8"),
]
LADDER_BOXES = [
    bx([0.08, 2.0, 0.08], [-0.22, 0, 0], color="#8a6a3a"),
    bx([0.08, 2.0, 0.08], [0.22, 0, 0], color="#8a6a3a"),
] + [bx([0.44, 0.06, 0.06], [0, y, 0], color="#a07840") for y in (0.25, 0.65, 1.05, 1.45, 1.85)]
SPOON_BOXES = [
    bx([0.62, 0.28, 0.50], [0, 0, 0], color="#c8d3df"),
    bx([0.46, 0.10, 0.36], [0, 0.28, 0], color="#4e5a68"),
    bx([0.10, 1.85, 0.10], [0, 0.30, 0], color="#8a5a2e"),
    bx([0.16, 0.10, 0.16], [0, 2.15, 0], color="#a8743f"),
]
WATER_BOXES = [
    bx([0.92, 0.08, 0.92], [0, 0, 0], color="#4f7fbf"),
    bx([0.76, 0.05, 0.40], [0.05, 0.08, 0.10], color="#7fb0e8"),
]
CLOUD_BOXES = [
    bx([2.2, 0.55, 1.3], [0, 0, 0], color="#e8e8f0"),
    bx([1.5, 0.45, 1.1], [-0.7, 0.42, 0.1], color="#d8d8e4"),
    bx([1.3, 0.40, 1.0], [0.8, 0.38, -0.1], color="#cfd0de"),
]
MUD_BOXES = [
    bx([0.85, 0.10, 0.85], [0, 0, 0], color="#5a4632"),
    bx([0.55, 0.08, 0.50], [0.10, 0.10, 0.05], color="#6e563a"),
]
HOOK_BOXES = [
    bx([0.16, 0.10, 0.16], [0, 0, 0], color="#3a3a3a"),
    bx([0.08, 0.26, 0.08], [0, -0.02, 0.14], color="#3a3a3a"),
    bx([0.26, 0.06, 0.06], [0, 0.22, 0.10], color="#3a3a3a"),
]
ROPE_BOXES = [
    bx([0.34, 0.10, 0.34], [0, 0, 0], color="#b89a62"),
    bx([0.26, 0.10, 0.26], [0, 0.10, 0], color="#a48650"),
    bx([0.08, 0.42, 0.08], [0.40, 0.06, 0.10], color="#b89a62"),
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
        card="hook: dusk town square, hero beside the great well - the moon fell in our well, nobody believes me",
        figs={"hero": {"at": [0.7, 0.0, 5.9], "facing": -20, "look": "cam"}},
        acts={"hero": [A("headShake", "@Nobody", len=18), A("shrug", "@believes", len=18),
                       A("expr", "@Nobody", expr="worried")]},
        raw={"tags": ["_scene"], "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "cam": cam2([4.2, 1.8, 10.2], [0.2, 0.98, 4.1], 50, [4.1, 1.78, 10.0], [0.2, 0.98, 4.1], 49)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "02", set_name=DUSK, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="over the rim: a round and white moon floating at the bottom of the well",
        figs={},
        raw={"tags": ["_scene", "empty_beat"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "cam": cam2([0.0, 2.6, 3.8], [0.0, 1.15, 2.05], 52, [0.0, 2.58, 3.68], [0.0, 1.15, 2.05], 50)},
        compose={"see": [{"at": [0.0, 1.18, 2.05], "name": "moon", "f": [0, "end"]}]},
    )

    hk03 = [
        K(0, [0.7, 0.0, 5.95], -55.2, gait="run"),
        K("@ran", [2.5, 0.0, 7.2], -55.2, gait="run"),
        # he arrives at the bucket still facing the way he ran (toward lens), so the grab
        # reads on his face; then he turns on the spot and sprints back to the well. Only
        # the one sprint-away keyframe has his back to us, instead of two.
        K("@bucket", [2.5, 0.0, 7.2], -55.2, gait="idle"),
        K("@ran#1", [2.5, 0.0, 7.2], 111.0, gait="idle"),
        K("@I#2", [-0.9, 0.0, 5.9], 111.0, gait="run"),
        # he stops at the rope, turns back toward the well/camera, worried
        K("@rope", [-0.9, 0.0, 5.9], -12.0, gait="idle"),
        K("end", [-0.9, 0.0, 5.9], -12.0, gait="idle"),
    ]
    sb.add_shot(
        "03", set_name=DUSK, cut=True, fit=False, subject="hero", shot="wide",
        card="hero runs for a bucket, then runs back for the rope by the well",
        figs={"hero": {"keys": hk03}},
        acts={"hero": [A("reach", "@bucket", target=[2.55, 0.35, 7.55], len=14),
                       A("fists", "@rope", len=20),
                       A("expr", "@rope", expr="worried")]},
        raw={"tags": ["_scene"],
             "blockProps": [
                 prop(BUCKET_BOXES, [(0, [2.65, 0.0, 7.55])], ["bucket"]),
                 prop(ROPE_BOXES, [(0, [-1.15, 0.0, 5.7])], ["rope"]),
             ],
             "cam": [
                 C(0, [0.9, 2.4, 13.8], [0.95, 0.95, 6.2], 62),
                 C("@ran", [1.15, 2.38, 13.7], [1.45, 0.95, 6.4], 60),
                 C("@bucket", [1.15, 2.36, 13.6], [1.55, 0.95, 6.4], 58),
                 C("@I#2", [0.8, 2.35, 13.5], [0.65, 0.95, 6.2], 58),
                 C("end", [0.7, 2.35, 13.4], [0.55, 0.95, 6.1], 58),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "04", set_name=DUSK, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="my own POV over the rim: I lower the bucket, the moon slips through the water",
        figs={},
        raw={"tags": ["_scene"],
             "pov": [{"actor": "hero", "f0": 0, "f1": 9999}],
             "held": {"hero": [{"f": 0, "item": "bucket"}, {"f": "@water", "item": None}]},
             "blockProps": [
                 prop(MOON_BOXES, [(0, MOON_AT), ("@water", [0.55, 1.12, 2.05]), ("end", [0.95, 1.12, 2.2])], ["moon"]),
             ],
             "cam": cam2([0.0, 2.72, 4.2], [0.0, 1.12, 2.05], 52, [0.0, 2.7, 4.0], [0.05, 1.1, 2.05], 50)},
        compose={"see": [{"at": [0.2, 1.15, 2.05], "name": "well-water", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "05", set_name=DUSK, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="high_angle",
        card="over the rim, straight down: my net closes on the moon, it slides right out",
        figs={},
        raw={"tags": ["_scene", "empty_beat"],
             "blockProps": [
                 prop(NET_BOXES, [(0, [0.15, 1.55, 2.0]), ("@net", [0.15, 1.3, 2.0]),
                                  ("@slid", [0.55, 1.15, 2.05]), ("end", [0.9, 1.1, 2.1])], ["net"]),
                 prop(MOON_BOXES, [(0, MOON_AT), ("@slid", [0.75, 1.12, 2.05]), ("end", [1.1, 1.12, 2.15])], ["moon"]),
             ],
             "cam": cam2([0.0, 5.6, 2.0], [0.0, 1.0, 2.05], 58, [0.15, 5.45, 2.05], [0.0, 1.02, 2.05], 53)},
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
             "cam": cam2([0.0, 3.12, 5.55], [0.0, 0.92, 2.2], 64, [0.0, 3.04, 5.38], [0.0, 0.9, 2.2], 60)},
        compose={"see": [{"at": [0.0, 1.05, 2.2], "name": "well-water", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "07", set_name=DUSK, cut=True, fit=False, subject="mara", shot="two_shot",
        sub_shots=[
            {"shot": "two_shot", "subject": "mara", "start": 0, "end": "@said",
             "azimuth": -28, "azimuthTo": -24, "elevation": 6, "fov": 48, "fovTo": 45},
            {"shot": "closeup", "subject": "mara", "start": "@said", "end": "end",
             "azimuth": 18, "azimuthTo": 14, "elevation": 3, "fov": 46, "fovTo": 42},
        ],
        card="two-shot: hero calls Mara over, she looks in the well and says 'That's just a reflection' (cut to closeup)",
        figs={
            "hero": {"at": [0.35, 0.0, 6.0], "facing": -35, "look": "mara"},
            "mara": {"at": [1.85, 0.0, 5.85], "facing": 55, "look": "hero"},
        },
        acts={
            "hero": [A("wave", "@I", len=20), A("expr", "@called", expr="worried"),
                     A("headShake", "@just", len=14)],
            "mara": [A("lean", "@She", len=26), A("headDrop", "@looked", len=22),
                     A("talk", "@said", len=34), A("shrug", "@just", len=20),
                     A("expr", "@reflection", expr="happy")],
        },
        raw={"tags": ["_scene"],
             "waterReflections": [
                 {"actor": "hero", "waterY": -0.02, "alpha": 0.5, "tint": "#8ad4ff"},
                 {"actor": "mara", "waterY": -0.02, "alpha": 0.5, "tint": "#8ad4ff"},
             ],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "cam": [
                 C(0, [-2.8, 1.75, 9.3], [1.1, 0.88, 5.75], 48),
                 C("@said-1", [-2.76, 1.72, 9.25], [1.1, 0.88, 5.75], 47),
                 C("@said", [3.3, 1.6, 8.9], [1.85, 1.42, 5.85], 46, cut=True),
                 C("end", [2.9, 1.55, 8.3], [1.85, 1.42, 5.85], 42),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "@said"]}, {"id": "mara", "f": [0, "end"]}]},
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
        card="Mara leans over the rim of the well and squints down into the water",
        figs={
            "hero": {"at": [0.6, 0.0, 5.8], "facing": -15, "look": "mara"},
            "mara": {"at": [1.85, 0.0, 6.3], "facing": 85, "look": [1.35, 1.95, 4.35]},
        },
        acts={
            "mara": [A("lean", "@leaned", len=30), A("reach", "@leaned", target=[1.35, 1.95, 4.35], len=24),
                     A("expr", "@squinted", expr="worried")],
            "hero": [A("lookUp", "@rim", len=20), A("expr", 0, expr="worried")],
        },
        raw={"tags": ["_scene"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "cam": cam2([3.9, 1.8, 10.8], [1.15, 1.0, 5.95], 50, [3.82, 1.78, 10.7], [1.15, 1.0, 5.95], 49)},
        compose={"see": [{"id": "mara", "f": [0, "end"]}, {"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "11", set_name=DUSK, cut=True, fit=False, subject={"at": [-1.2, 8.0, 1.6]}, shot="wide",
        card="sky: a cloud crosses the sky and the moon's reflection goes out",
        figs={},
        raw={"tags": ["_scene", "empty_beat"],
             "waterReflections": [{"actor": "hero", "waterY": -0.02, "alpha": 0.45, "tint": "#8ad4ff"}],
             "blockProps": [
                 prop(CLOUD_BOXES, [(0, [-4.0, 8.0, 1.5]), ("@crossed", [-0.7, 8.0, 1.5]), ("end", [0.25, 8.0, 1.5])], ["cloud"]),
                 prop(MOON_BOXES, [(0, MOON_AT), ("@went", MOON_AT, True), ("end", MOON_AT, True)], ["moon"]),
             ],
             "cam": cam2([0.2, 5.9, 8.2], [-0.9, 7.5, 1.55], 56, [0.1, 5.85, 8.0], [-0.9, 7.5, 1.55], 53)},
        compose={"see": [{"at": [-1.2, 8.3, 1.6], "name": "cloud", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "12", set_name=DUSK, cut=True, fit=False, subject="two:hero,mara", shot="two_shot",
        card="hero grabs the rope, Mara grabs his coat",
        figs={
            "hero": {"at": [0.35, 0.0, 6.0], "facing": 80, "look": [-0.35, 0.5, 5.35]},
            "mara": {"at": [1.75, 0.0, 5.95], "facing": 85, "look": "hero"},
        },
        acts={
            "hero": [A("reach", "@grabbed", target=[-0.35, 0.55, 5.35], len=18),
                     A("fists", "@rope", len=20), A("expr", "@rope", expr="worried")],
            "mara": [A("reach", "@grabbed#2", target=[0.55, 0.95, 6.0], len=16),
                     A("lean", "@coat", len=22), A("expr", "@coat", expr="worried")],
        },
        raw={"tags": ["_scene"],
             "blockProps": [
                 prop(ROPE_BOXES, [(0, [-0.35, 0.25, 5.35]), ("@grabbed", [-0.35, 0.25, 5.35]),
                                   ("@grabbed#2", [0.25, 0.78, 5.85]), ("@coat", [0.45, 0.92, 5.95]),
                                   ("end", [0.45, 0.92, 5.95])], ["rope"]),
                 prop(COAT_BOXES, [(0, [0.55, 0.55, 6.0]), ("@grabbed", [0.55, 0.55, 6.0]),
                                   ("@grabbed#2", [0.55, 0.55, 6.0]), ("@coat", [0.42, 0.62, 5.9]),
                                   ("end", [0.42, 0.62, 5.9])], ["coat"]),
             ],
             "cam": cam2([-2.9, 1.65, 9.8], [1.05, 0.93, 5.8], 46, [-2.85, 1.65, 9.7], [1.05, 0.93, 5.8], 45)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]}]},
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
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT), ("@gone", MOON_AT, True), ("end", MOON_AT, True)], ["moon"])],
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
            K(0, [6.4, 0.0, 8.6], 127.9, gait="walk"),
            K("@The#2", [4.8, 0.0, 7.35], 127.9, gait="walk"),
            K("end", [4.45, 0.0, 7.15], 127.9, gait="idle"),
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
        card="the whole town comes out with lanterns; cut to the mayor hurrying over in her coat",
        figs=figs15,
        acts={
            "hero": [A("wave", 0, len=26), A("bounce", 8, len=24), A("expr", 0, expr="worried")],
            "mara": [A("wave", 4, len=24), A("bounce", 10, len=22), A("expr", 0, expr="worried")],
            "neighbor-a": [A("shrug", 6, len=24), A("expr", 0, expr="worried")],
            "neighbor-b": [A("nod", 2, n=2), A("wave", 12, len=22), A("expr", 0, expr="worried")],
            "mayor": [A("pump", 0, len=30), A("lean", "@hurried", len=22), A("expr", "@coat", expr="worried")],
        },
        props=[held("lantern", "hero"), held("lantern", "mara"), held("lantern", "neighbor-a"),
               held("lantern", "neighbor-b")],
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "exit:mayor@0-40", "ignore:mayor@0-48",
                                       "exit:hero@52-end", "exit:mara@52-end",
                                       "exit:neighbor-a@52-end", "exit:neighbor-b@52-end"],
             "armor": {"mayor": [{"f": 0, "tier": "leather", "pieces": ["chest"]}]},
             "wallClocks": [clock(TOWER_CLOCK, 8, 40)],
             "cam": [
                 C(0, [2.9, 2.85, 19.2], [2.24, 1.2, 5.8], 59),
                 C("@The#2-1", [2.8, 2.8, 18.8], [2.24, 1.2, 5.8], 57),
                 C("@The#2", [3.5, 1.45, 4.3], [4.55, 0.76, 7.15], 57, cut=True),
                 C("end", [3.55, 1.44, 4.42], [4.45, 0.76, 7.15], 56),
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
            "golem": [A("lift", 0, len=999), A("nod", "@spoon", n=2)],
            "hero": [A("doubleTake", "@golem", len=16), A("expr", "@spoon", expr="shock")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(SPOON_BOXES, [(0, [7.9, 1.10, 4.95]), ("@arrived", [6.5, 1.12, 5.35]),
                                               ("end", [5.7, 1.12, 5.55])], ["spoon"])],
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
                                    ("@dropped", [0.0, 0.58, 2.0]), ("end", [0.0, 0.36, 2.0])], ["water"]),
                 prop(BUCKET_BOXES, [(0, [1.0, 1.35, 3.2]), ("@after", [1.05, 2.35, 4.15]), ("end", [0.95, 2.04, 4.2])], ["bucket"]),
                 prop(BUCKET_BOXES, [(0, [0.25, 1.45, 3.0]), ("@bucket#2", [0.3, 2.45, 4.15]), ("end", [0.2, 2.06, 4.05])], ["bucket"]),
             ],
             "cam": cam2([1.3, 3.55, 6.6], [0.0, 1.0, 2.2], 58, [1.1, 3.35, 6.25], [0.0, 1.0, 2.2], 52)},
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
                 prop(SPOON_BOXES, [(0, [2.05, 0.95, 0.35]), ("@stirred", [1.5, 0.6, 0.85]), ("@mud", [1.1, 0.22, 1.1]),
                                    ("end", [1.35, 0.55, 1.0])], ["spoon"]),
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
             "cam": cam2([0.3, 1.0, -1.2], [0.5, 4.85, 5.3], 46, [0.35, 1.1, -0.8], [0.5, 4.85, 5.3], 42)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "27", set_name=WELL, cut=True, fit=False, subject={"at": [0.5, 1.25, 2.5]}, shot="three_quarter",
        card="the old lantern, left at the bottom of the well years ago",
        figs={},
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "empty_beat"],
             "blockProps": [prop(LANTERN_BOXES, [(0, LANTERN_REST)], ["lantern"])],
             "cam": cam2([2.9, 1.7, -2.2], [0.2, 1.0, 2.35], 52, [2.6, 1.6, -1.9], [0.2, 1.0, 2.35], 48)},
        compose={"see": [{"at": [0.5, 1.3, 2.5], "name": "lantern", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "28", set_name=WELL, cut=True, fit=False, subject="mayor", shot="medium",
        card="the mayor lowers the ladder down into the empty well",
        figs={"mayor": {"at": [-1.5, 4.0, 5.5], "facing": -165, "look": "cam"}},
        acts={"mayor": [A("reach", "@lowered", target=[-0.9, 2.6, 4.7], len=26),
                        A("lean", "@ladder", len=24), A("expr", "@lowered", expr="worried")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LADDER_BOXES, [(0, [-1.5, 2.5, 4.7]), ("@lowered", [-1.5, 0.1, 4.7]), ("end", [-1.5, 0.0, 4.6])], ["ladder"])],
             "cam": cam2([1.3, 1.25, -0.8], [-1.0, 3.3, 5.2], 50, [1.5, 1.35, -0.4], [-1.0, 3.3, 5.2], 46)},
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
             "blockProps": [prop(LADDER_BOXES, [(0, [-1.5, 0.0, 4.6]), ("end", [-1.5, 0.0, 4.6])], ["ladder"]),
                            prop(LADDER_BOXES, [(0, [-1.5, 2.0, 4.6]), ("end", [-1.5, 2.0, 4.6])], ["ladder"]),
                            prop(LANTERN_BOXES, [(0, LANTERN_REST), ("@held", LANTERN_REST),
                                                 ("@it", [-0.25, 1.15, 3.25]), ("@up", [-1.0, 1.50, 3.3]),
                                                 ("end", [-1.0, 1.50, 3.3])], ["lantern"])],
             "cam": [
                 C(0, [2.4, 2.0, -2.6], [-0.8, 2.4, 3.0], 60),
                 C("@climbed", [2.35, 1.96, -2.55], [-0.8, 2.1, 3.0], 56),
                 C("@down", [2.3, 1.92, -2.5], [-0.8, 1.6, 2.8], 52),
                 C("@and", [2.24, 1.86, -2.44], [-0.7, 1.15, 2.9], 50),
                 C("@held", [2.2, 1.82, -2.4], [-0.68, 1.1, 2.9], 50),
                 C("end", [2.16, 1.8, -2.36], [-0.65, 1.12, 2.9], 50),
             ]},
        compose={"see": [{"id": "mayor", "f": [0, "end"]}, {"at": [0.5, 1.3, 2.5], "name": "lantern-rest", "f": [0, "@held"]}]},
    )

    sb.add_shot(
        "30", set_name=WELL, cut=True, fit=False, subject="mayor", shot="medium",
        card="the old lantern glows warm and round in her hands like a little moon",
        figs={"mayor": {"at": [-1.3, 0.0, 2.2], "facing": -140, "look": "cam"}},
        acts={"mayor": [A("lift", "@glowed", len=999), A("nod", "@warm", n=2),
                        A("expr", "@glowed", expr="happy")]},
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LANTERN_BOXES, [(0, [-0.98, 0.92, 1.82]), ("@glowed", [-0.98, 1.02, 1.82]), ("end", [-0.98, 1.02, 1.82])], ["lantern"])],
             "bursts": [{"f": "@glowed", "at": [-0.98, 1.28, 1.82], "colors": ["#ffd88a", "#fff2bc", "#ffb84d"], "n": 12, "speed": 1.1, "size": 0.09}],
             "cam": cam2([1.6, 1.6, -1.2], [-1.2, 0.92, 2.2], 48, [1.5, 1.58, -1.0], [-1.2, 0.92, 2.2], 47)},
        compose={"see": [{"id": "mayor", "f": [0, "end"]}]},
    )

    figs31 = {
        "hero": {"at": [-1.15, 0.0, 2.5], "facing": -165, "look": "cam"},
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
             "cam": cam2([0.4, 2.45, -3.3], [0.0, 1.12, 1.9], 62, [0.35, 2.4, -3.05], [0.0, 1.12, 1.9], 64)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}, {"id": "mara", "f": [0, "end"]},
                         {"id": "mayor", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "32", set_name=WELL, cut=True, fit=False, subject="two:mayor,hero", shot="two_shot",
        card="two-shot: the mayor says the lantern should shine where everyone can see",
        figs={
            "mayor": {"at": [-1.4, 0.0, 1.2], "facing": -135, "look": "cam"},
            "hero": {"at": [-2.4, 0.0, 2.5], "facing": -150, "look": "mayor"},
        },
        acts={
            "mayor": [A("talk", 0, len=9999), A("lift", "@shine", len=30),
                      A("point", "@everyone", target=[-0.55, 1.45, 0.75], len=18)],
            "hero": [A("nod", "@see", n=2), A("expr", "@said", expr="happy")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "blockProps": [prop(LANTERN_BOXES, [(0, [-1.12, 0.90, 0.92]), ("@shine", [-1.08, 1.05, 0.90]), ("end", [-1.08, 1.05, 0.90])], ["lantern"])],
             "cam": cam2([1.98, 1.62, -1.68], [-1.4, 0.86, 1.35], 47, [1.88, 1.6, -1.52], [-1.4, 0.86, 1.35], 46)},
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
        props=[held("lantern", "hero")],
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "wallClocks": [clock(TOWER_CLOCK, 8, 40)],
             "cam": [
                 C(0, [6.8, 1.7, -0.5], [-4.0, 3.6, -2.5], 64),
                 C("end", [6.6, 1.72, -0.6], [-4.2, 3.7, -2.5], 62),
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
        props=[held("lantern", "hero")],
        raw={"sky": NIGHT_SKY, "tags": ["_scene", "airborne:hero@0-end"],
             "cam": [
                 C(0, [-3.8, 6.6, 0.2], [0.5, 1.6, 4.0], 54),
                 C("@climbed", [-3.85, 6.55, 0.25], [0.5, 2.4, 3.4], 52),
                 C("@step", [-3.9, 6.5, 0.3], [0.5, 3.4, 2.6], 50),
                 C("end", [-3.95, 6.45, 0.35], [0.5, 4.2, 2.2], 48),
             ]},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "35", set_name=TOWER, cut=True, fit=False, subject="hero", shot="medium",
        card="hero hangs the old lantern on the tower hook",
        figs={"hero": {"at": [0.5, 5.0, -0.5], "facing": 180, "look": "cam"}},
        acts={"hero": [A("reach", "@hung", target=[0.5, 6.35, -1.55], len=26),
                       A("nod", "@hung", n=2), A("expr", "@hung", expr="happy")]},
        props=[held("lantern", "hero")],
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "held": {"hero": [{"f": 0, "item": "lantern-hero"}, {"f": "@hung", "item": None}]},
             "blockProps": [
                 prop(HOOK_BOXES, [(0, [0.5, 6.55, -1.55]), ("end", [0.5, 6.55, -1.55])], ["hook"]),
                 prop(LANTERN_BOXES, [(0, [0.5, 5.55, -0.75]), ("@hung", [0.5, 6.05, -1.55]), ("end", [0.5, 6.05, -1.55])], ["lantern"]),
             ],
             "cam": cam2([3.8, 6.4, -5.2], [0.5, 5.8, -1.2], 44, [3.5, 6.3, -4.9], [0.5, 5.8, -1.2], 40)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "36", set_name=NIGHT, cut=True, fit=False, subject={"at": [-9.4, 6.2, -4.6]}, shot="wide",
        card="the lantern's light spills out over every roof in town; hero and mayor look up at the glowing tower",
        figs={
            "hero": {"at": [0.6, 0.0, 5.8], "facing": 0, "look": "cam"},
            "mayor": {"at": [3.2, 0.0, 6.8], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [A("lookUp", "@spilled", len=26), A("expr", 0, expr="happy")],
            "mayor": [A("lookUp", "@spilled", len=24), A("expr", 0, expr="happy")],
        },
        raw={"sky": NIGHT_SKY, "tags": ["_scene"],
             "wallClocks": [clock(TOWER_CLOCK, 9, 15)],
             "blockProps": [prop(LANTERN_BOXES, [(0, TOWER_LANTERN), ("end", TOWER_LANTERN)], ["lantern"])],
             "bursts": [{"f": "@spilled", "at": [-9.4, 6.55, -4.75], "colors": ["#ffd88a", "#fff0b0", "#ffcf6a"], "n": 28, "speed": 2.0, "size": 0.15}],
             "light": {"hemi": 1.45, "hemiSky": "#ffd9a8", "hemiGround": "#3a3147", "sunI": 0.75, "sun": "#ffcf8a", "blockLight": 14},
             "cam": cam2([6.0, 7.0, 19.0], [-6.5, 5.2, -1.5], 84, [5.85, 6.95, 18.6], [-6.5, 5.2, -1.5], 83)},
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
             "cam": cam2([2.6, 1.35, 10.7], [0.2, 1.5, 5.0], 64, [2.45, 1.3, 10.4], [0.2, 1.43, 5.0], 60)},
        compose={"see": [{"id": "hero", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "40", set_name=LIT, cut=True, fit=False, subject={"at": [-9.4, 6.2, -4.8]}, shot="wide",
        card="establishing: our lantern glows on the clock tower every night",
        figs={},
        raw={"tags": ["_scene", "empty_beat"],
             "wallClocks": [clock(TOWER_CLOCK, 9, 30)],
             "blockProps": [prop(LANTERN_BOXES, [(0, TOWER_LANTERN), ("end", TOWER_LANTERN)], ["lantern"])],
             "bursts": [{"f": "@glows", "at": [-9.4, 6.1, -4.8], "colors": ["#ffd88a", "#fff0b0", "#ffcf6a"], "n": 16, "speed": 1.4, "size": 0.12}],
             "cam": cam2([-6.35, 4.35, 1.5], [-9.5, 7.45, -4.85], 44, [-6.1, 4.4, 1.95], [-9.5, 7.45, -4.85], 43)},
        compose={"see": [{"at": [-9.4, 6.6, -4.7], "name": "lantern", "f": [0, "end"]},
                         {"at": [-9.5, 8.4, -4.9], "name": "clock", "f": [0, "end"]}]},
    )

    sb.add_shot(
        "41", set_name=LIT, cut=True, fit=False, subject={"at": [0.0, 1.12, 2.0]}, shot="medium",
        card="over the rim: every night, the moon sits in our well",
        figs={},
        raw={"tags": ["_scene", "empty_beat"],
             "blockProps": [prop(MOON_BOXES, [(0, MOON_AT)], ["moon"])],
             "cam": cam2([1.32, 3.25, 5.95], [0.0, 1.05, 2.25], 56, [1.2, 3.08, 5.62], [0.0, 1.05, 2.25], 50)},
        compose={"see": [{"at": [0.0, 1.16, 2.05], "name": "moon", "f": [0, "end"]}]},
    )

    figs42 = {
        "hero": {"at": [0.6, 0.0, 5.8], "facing": -15, "look": "cam"},
        "mara": {"at": [2.1, 0.0, 6.5], "facing": -5, "look": "cam"},
        "mayor": {"at": [-0.8, 0.0, 5.8], "facing": -25, "look": "cam"},
    }
    sb.add_shot(
        "42", set_name=LIT, cut=True, fit=False, subject="group:hero,mara,mayor", shot="wide",
        card="ending: in this town, we keep a moon in the well - friends and mayor smile by the well",
        figs=figs42,
        acts={
            "hero": [A("wave", 0, len=30), A("nod", 14, n=2), A("expr", 0, expr="happy")],
            "mara": [A("wave", 4, len=28), A("bounce", 16, len=24), A("expr", 0, expr="happy")],
            "mayor": [A("lift", 0, len=30), A("nod", 20, n=2), A("expr", 0, expr="happy")],
        },
        raw={"tags": ["_scene"],
             "wallClocks": [clock(TOWER_CLOCK, 9, 45)],
             "blockProps": [
                 prop(MOON_BOXES, [(0, MOON_AT), ("end", MOON_AT)], ["moon"]),
                 prop(LANTERN_BOXES, [(0, TOWER_LANTERN), ("end", TOWER_LANTERN)], ["lantern"]),
             ],
             "fadeBlack": [[0, 0], ["end-14", 0], ["end", 0.8]],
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
