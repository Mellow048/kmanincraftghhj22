#!/usr/bin/env python3
"""Shot choreography for `in-this-town-a-lantern-only-burns-for-the-truth`.

40 shots, one per narration cue:
  home-dusk        01-15  the rule, the porch lantern, the lie, the chase
  mine-road-night  16-19  the dark road, the mine mouth, the last match, the freeze
  square-night     20-31  the public confession, the lantern relights, the order to go
  mine-tunnel      32-36  the run in, the repair of the star, the walk out
  mine-road-night  37-40  the town waits with lanterns, the closing rule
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


def dust(f, at, colors=("#ffd56b", "#ffb347", "#fff1b8"), n=12, speed=1.9):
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


# ---------------------------------------------------------------- geometry / prop builders
STAR = [5.5, 1.58, 3.10]
STAR_POINT_OFF = [0.0, -0.2975, 0.0]
LANTERN_STAND = [4.5, 1.0, 2.5]
SHUTTER_HINGE = [2.25, 1.05, 1.06]
WARM = ("#ffd56b", "#ffb347", "#fff1b8")
GRAY = ("#9a9a9a", "#6b6b6b", "#c4c4c4")


def lantern_boxes(lit=True):
    iron = "#30333a"
    iron2 = "#434750"
    core = "#ffd56b" if lit else "#3d3f45"
    out = [
        bx([0.36, 0.07, 0.36], [0, 0, 0], color=iron),
        bx([0.05, 0.42, 0.05], [-0.15, 0.07, -0.15], color=iron2),
        bx([0.05, 0.42, 0.05], [0.15, 0.07, -0.15], color=iron2),
        bx([0.05, 0.42, 0.05], [-0.15, 0.07, 0.15], color=iron2),
        bx([0.05, 0.42, 0.05], [0.15, 0.07, 0.15], color=iron2),
        bx([0.22, 0.36, 0.22], [0, 0.12, 0], color=core),
        bx([0.40, 0.07, 0.40], [0, 0.49, 0], color=iron),
        bx([0.28, 0.07, 0.28], [0, 0.56, 0], color=iron2),
        bx([0.06, 0.12, 0.06], [0, 0.63, 0], color=iron2),
    ]
    if lit:
        out += [
            bx([0.10, 0.18, 0.04], [0, 0.17, 0.12], color="#ff8a2a"),
            bx([0.05, 0.10, 0.02], [0, 0.19, 0.145], color="#fff0a8"),
        ]
    else:
        out += [
            bx([0.035, 0.12, 0.03], [0, 0.15, 0.115], color="#141414"),
        ]
    return out


LANTERN_LIT_BOXES = lantern_boxes(True)
LANTERN_DEAD_BOXES = lantern_boxes(False)


def lantern_static(at, lit=True):
    if lit:
        return bprop(LANTERN_LIT_BOXES, [bkey(0, at)], tags=["lantern", "lit-lantern"])
    return bprop(LANTERN_DEAD_BOXES, [bkey(0, at)], tags=["lantern", "dead-lantern"])


def lantern_path(path, lit=True):
    if lit:
        return bprop(LANTERN_LIT_BOXES, path, tags=["lantern", "lit-lantern"])
    return bprop(LANTERN_DEAD_BOXES, path, tags=["lantern", "dead-lantern"])


def _star_boxes(rows, point_origin=False):
    widths = [1, 3, 5, 7, 9, 7, 5, 3, 1]
    palette = ["#fff1c2", "#f7dc8a", "#efc35b", "#e4a83f"]
    out = []
    for r in rows:
        n = widths[r]
        y_center = (4 - r) * 0.085
        if point_origin:
            y_center += 0.2975
        for c in range(n):
            x = (-(n - 1) / 2.0 + c) * 0.085
            col = palette[(r + (1 if 4 <= r <= 6 else 0)) % len(palette)]
            out.append(bx([0.081, 0.081, 0.06], [round(x, 4), round(y_center - 0.0405, 4), 0], color=col))
    return out


STAR_FULL_BOXES = _star_boxes(range(9))
STAR_TORN_BOXES = _star_boxes(range(7))
STAR_POINT_BOXES = _star_boxes([7, 8], point_origin=True)


def star_full(path=None, at=None):
    return bprop(STAR_FULL_BOXES, path or [bkey(0, at or STAR)], tags=["star"], shadow=False)


def star_torn(path=None, at=None):
    return bprop(STAR_TORN_BOXES, path or [bkey(0, at or STAR)], tags=["torn-star", "star"], shadow=False)


def star_point(path=None, at=None):
    return bprop(STAR_POINT_BOXES, path or [bkey(0, at or [STAR[0], STAR[1] - 0.2975, STAR[2]])],
                 tags=["star-point", "star"], shadow=False)


SHUTTER_BOXES = [
    bx([0.72, 0.95, 0.07], [0.36, 0, 0], tex="block/spruce_planks", uv=[2, 3]),
    bx([0.62, 0.06, 0.035], [0.36, 0.17, 0.045], color="#3f2f22"),
    bx([0.62, 0.06, 0.035], [0.36, 0.45, 0.045], color="#3f2f22"),
    bx([0.62, 0.06, 0.035], [0.36, 0.73, 0.045], color="#3f2f22"),
    bx([0.085, 0.085, 0.085], [0.03, 0.16, 0], color="#24262b"),
    bx([0.085, 0.085, 0.085], [0.03, 0.78, 0], color="#24262b"),
]


def shutter_prop():
    return bprop(SHUTTER_BOXES, [
        bkey(0, SHUTTER_HINGE, facing=0),
        bkey("@banged-2", SHUTTER_HINGE, facing=0),
        bkey("@banged+5", SHUTTER_HINGE, facing=-58, ease="expoOut"),
        bkey("end", SHUTTER_HINGE, facing=-20),
    ], tags=["shutter"])


MATCH_BOXES = [
    bx([0.028, 0.22, 0.028], [0, 0, 0], color="#d9c08a"),
    bx([0.055, 0.055, 0.055], [0, 0.20, 0], color="#7d2c20"),
]
FLAME_BOXES = [
    bx([0.075, 0.12, 0.075], [0, 0, 0], color="#ff9a2e"),
    bx([0.04, 0.07, 0.04], [0, 0.025, 0.015], color="#fff2a8"),
]


def match_prop(path):
    return bprop(MATCH_BOXES, path, tags=["match"])


def flame_prop(path):
    return bprop(FLAME_BOXES, path, tags=["flame"], shadow=False)


SMOKE_BOXES = [
    bx([0.14, 0.14, 0.14], [-0.08, 0.0, 0], color="#8c8c8c"),
    bx([0.18, 0.18, 0.18], [0.07, 0.06, -0.02], color="#a4a4a4"),
    bx([0.12, 0.12, 0.12], [0.0, 0.18, 0.01], color="#767676"),
    bx([0.10, 0.10, 0.10], [-0.06, 0.28, 0.02], color="#b0b0b0"),
]


def smoke_prop(path):
    return bprop(SMOKE_BOXES, path, tags=["smoke"], shadow=False)


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "itt_hero",
        "mira": "itt_girl",
        "dad": "itt_dad",
        "elder": "villager_librarian",
        "nb1": "villager_butcher",
        "nb2": "villager_cleric",
        "nbm": "server_friend_a",
        "nb3": "server_friend_c",
        "nb4": "villager_farmer",
        "nb5": "villager_desert",
        "nb6": "villager_taiga",
        "nb7": "villager_savanna",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)

    # 01 HOOK — the rule, spoken to the lens beside a burning lantern and paper star
    sb.add_shot(
        "01", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="three_quarter", fov=52,
        figs={
            "hero": {"at": [3.4, 0.0, 3.35], "facing": -9, "look": "cam"},
            "mira": {"at": [4.95, 0.0, 3.45], "facing": 35, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "present", "f": "@lantern-4", "len": 24, "target": [4.5, 1.35, 4.4]},
                {"kind": "expr", "f": 4, "expr": "happy"},
            ],
            "mira": [
                {"kind": "nod", "f": "@lantern+10", "n": 2},
                {"kind": "expr", "f": 4, "expr": "happy"},
            ],
        },
        sub_shots=subs(
            "three_quarter", "medium", "two:hero,mira", az_a=-10, az_b=8, el_a=5, el_b=3,
            a={"size": "full", "sizeTo": "full", "fov": 52, "fovTo": 51},
            b={"size": "full", "sizeTo": "full", "fov": 50, "fovTo": 49},
        ),
        raw={
            "cam": cam2([4.25, 1.82, 8.7], [4.45, 1.38, 2.85], 52,
                        [4.15, 1.78, 8.45], [4.4, 1.38, 2.85], 50),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=True), star_full()],
            "bursts": [dust("@lantern", [4.5, 1.5, 2.62], colors=WARM, n=8, speed=1.2)],
        },
    )

    # 02 — Dad came home from the mine, and I lit our porch lantern
    sb.add_shot(
        "02", set_name="home-dusk", cut=True, subject="two:hero,dad", shot="three_quarter", fov=54,
        figs={
            "hero": {"at": [3.25, 0.0, 2.85], "facing": face([3.25, 0, 2.85], [4.5, 1.3, 2.55]), "look": [4.5, 1.3, 2.55]},
            "dad": {"at": [1.0, 0.0, -1.5], "facing": face([1.0, 0, -1.5], [2.4, 0, 3.15]),
                    "walk": {"via": [[1.0, 0.0, -1.5], [1.0, 0.0, 1.4], [2.4, 0.0, 3.15]], "speed": 0.075}},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@lit-8", "len": 20, "target": [4.5, 1.3, 2.55]},
                {"kind": "expr", "f": "@lit", "expr": "happy"},
                {"kind": "nod", "f": "@lit+8", "n": 2},
            ],
            "dad": [
                {"kind": "wave", "f": "@came+4", "len": 22, "side": "r"},
                {"kind": "expr", "f": "@lit+6", "expr": "happy"},
            ],
        },
        sub_shots=subs("wide", "two_shot", "two:hero,dad", az_a=-12, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([2.85, 1.75, 9.2], [2.85, 1.26, 2.75], 54,
                        [2.9, 1.74, 9.05], [2.9, 1.26, 2.75], 52),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, LANTERN_STAND, hidden=False),
                    bkey("@lit", LANTERN_STAND, hidden=True),
                ], lit=False),
                lantern_path([
                    bkey(0, LANTERN_STAND, hidden=True),
                    bkey("@lit", LANTERN_STAND, hidden=False),
                ], lit=True),
                star_full(),
            ],
            "bursts": [dust("@lit", [4.5, 1.42, 2.62], colors=WARM, n=14, speed=2.0)],
        },
    )

    # 03 — My sister Mira hung a paper star beside it
    sb.add_shot(
        "03", set_name="home-dusk", cut=True, subject="two:mira,hero", shot="two_shot", fov=52,
        figs={
            "mira": {"at": [4.75, 0.0, 3.05], "facing": face([4.75, 0, 3.05], [5.5, 1.58, 3.1]), "look": [5.5, 1.5, 3.15]},
            "hero": {"at": [5.55, 0.0, 3.35], "facing": face([5.55, 0, 3.35], [5.0, 1.3, 3.1]), "look": [4.9, 1.3, 3.2]},
        },
        acts={
            "mira": [
                {"kind": "reach", "f": "@hung-8", "len": 16, "target": [5.5, 1.5, 3.15]},
                {"kind": "present", "f": "@hung+4", "len": 20, "target": [5.5, 1.55, 3.15]},
                {"kind": "expr", "f": "@hung+6", "expr": "happy"},
                {"kind": "nod", "f": "@hung+16", "n": 2},
            ],
            "hero": [
                {"kind": "expr", "f": "@hung+8", "expr": "happy"},
                {"kind": "nod", "f": "@hung+18", "n": 2},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:mira,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.55, 1.72, 8.3], [4.85, 1.38, 2.85], 52,
                        [4.5, 1.7, 8.15], [4.86, 1.4, 2.85], 50),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=True),
                star_full(path=[
                    bkey(0, [4.95, 1.15, 3.22]),
                    bkey("@hung", STAR, ease="cubicOut"),
                    bkey("end", STAR),
                ]),
            ],
            "bursts": [dust("@hung", [5.5, 1.55, 3.12], colors=WARM, n=8, speed=1.2)],
        },
    )

    # 04 — I promised her, "I will guard it all night."
    sb.add_shot(
        "04", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [4.05, 0.0, 3.35], "facing": face([4.05, 0, 3.35], [4.9, 0, 3.45]), "look": "mira"},
            "mira": {"at": [4.9, 0.0, 3.45], "facing": face([4.9, 0, 3.45], [4.05, 0, 3.35]), "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "present", "f": "@guard-6", "len": 20, "target": [4.47, 1.28, 4.3]},
                {"kind": "expr", "f": "@guard", "expr": "happy"},
            ],
            "mira": [
                {"kind": "nod", "f": "@guard+10", "n": 2},
                {"kind": "expr", "f": 4, "expr": "happy"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.45, 1.66, 7.6], [4.47, 1.28, 3.1], 48,
                        [4.45, 1.64, 7.45], [4.47, 1.28, 3.1], 46),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=True), star_full()],
        },
    )

    # 05 — A loose shutter banged, and I jumped
    sb.add_shot(
        "05", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=52,
        figs={
            "hero": {"at": [3.85, 0.0, 3.3], "facing": 30, "look": [2.6, 1.6, 1.1]},
        },
        acts={
            "hero": [
                {"kind": "panicJump", "f": "@banged", "len": 22},
                {"kind": "expr", "f": "@banged", "expr": "shock"},
                {"kind": "headGrab", "f": "@banged+12", "len": 24},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero"),
        raw={
            "cam": cam2([3.45, 1.78, 8.6], [3.3, 1.38, 2.0], 52,
                        [3.42, 1.76, 8.4], [3.25, 1.38, 2.0], 50),
            "tags": ["_scene"],
            "blockProps": [lantern_static(LANTERN_STAND, lit=True), star_full(), shutter_prop()],
            "bursts": [dust("@banged", [2.6, 1.5, 1.15], colors=("#c9b18a", "#8a7250", "#e6d6b8"), n=8, speed=1.4)],
        },
    )

    # 06 — My elbow struck the lantern, and the flame died
    sb.add_shot(
        "06", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=50,
        figs={
            "hero": {"at": [3.45, 0.0, 2.95], "facing": face([3.45, 0, 2.95], [4.5, 1.3, 2.55]), "look": [4.5, 1.3, 2.55]},
        },
        acts={
            "hero": [
                {"kind": "knock", "f": "@struck", "len": 14, "target": [4.5, 1.35, 2.55]},
                {"kind": "expr", "f": "@struck", "expr": "shock"},
                {"kind": "headGrab", "f": "@died", "len": 30},
                {"kind": "expr", "f": "@died+6", "expr": "worried"},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([3.95, 1.6, 7.6], [4.02, 1.32, 2.8], 52,
                        [3.93, 1.58, 7.45], [4.04, 1.32, 2.8], 50),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, LANTERN_STAND, hidden=False),
                    bkey("@died", LANTERN_STAND, hidden=True),
                ], lit=True),
                lantern_path([
                    bkey(0, LANTERN_STAND, hidden=True),
                    bkey("@died", LANTERN_STAND, hidden=False),
                ], lit=False),
                star_full(),
            ],
            "bursts": [
                dust("@struck", [4.5, 1.35, 2.6], colors=("#d8d0c0", "#a0a0a0"), n=6, speed=1.2),
                dust("@died", [4.5, 1.38, 2.6], colors=GRAY, n=12, speed=1.8),
            ],
        },
    )

    # 07 — The paper star tore, and its bottom point fell
    POINT_AT_STAR = [STAR[0], STAR[1] - 0.2975, STAR[2]]
    sb.add_shot(
        "07", set_name="home-dusk", cut=True, subject="mira", shot="three_quarter", fov=48,
        figs={
            "mira": {"at": [4.95, 0.0, 3.35], "facing": -30, "look": [5.5, 1.55, 3.12]},
        },
        acts={
            "mira": [
                {"kind": "reach", "f": "@tore-8", "len": 16, "target": [5.5, 1.5, 3.15]},
                {"kind": "expr", "f": "@tore", "expr": "shock"},
                {"kind": "armsUp", "f": "@fell", "len": 28},
                {"kind": "headGrab", "f": "@fell+10", "len": 24},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "mira"),
        raw={
            "cam": cam2([4.85, 1.56, 6.9], [5.18, 1.12, 3.12], 50,
                        [4.9, 1.52, 6.7], [5.18, 1.06, 3.12], 48),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_full(path=[
                    bkey(0, STAR, hidden=False),
                    bkey("@tore", STAR, hidden=True),
                ]),
                star_torn(path=[
                    bkey(0, STAR, hidden=True),
                    bkey("@tore", STAR, hidden=False),
                    bkey("end", STAR),
                ]),
                star_point(path=[
                    bkey(0, POINT_AT_STAR, hidden=True),
                    bkey("@tore", POINT_AT_STAR, hidden=False),
                    bkey("@fell", POINT_AT_STAR, hidden=False),
                    bkey("@fell+10", [5.47, 1.05, 3.36], ease="expoIn", hidden=False),
                    bkey("end", [5.47, 1.05, 3.36], hidden=False),
                ]),
            ],
            "bursts": [dust("@tore", [5.5, 1.5, 3.12], colors=WARM, n=8, speed=1.4)],
        },
    )

    # 08 — I caught the torn point before it hit the ground
    sb.add_shot(
        "08", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [4.85, 0.0, 3.35], "facing": face([4.85, 0, 3.35], [5.35, 0.95, 3.36]), "look": [5.3, 0.92, 3.36]},
            "mira": {"at": [5.8, 0.0, 3.15], "facing": face([5.8, 0, 3.15], [5.15, 1.0, 3.36]), "look": [5.3, 0.95, 3.36]},
        },
        acts={
            "hero": [
                {"kind": "crouch", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@caught-6", "len": 14, "target": [5.35, 0.95, 3.36]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "sigh", "f": "@caught+6", "len": 24},
                {"kind": "expr", "f": "@caught+10", "expr": "happy"},
            ],
            "mira": [
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "headDrop", "f": "@caught+4", "len": 24},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-6, az_b=8, el_a=4, el_b=3),
        raw={
            "cam": cam2([5.32, 1.46, 7.6], [5.35, 1.02, 3.25], 50,
                        [5.34, 1.42, 7.4], [5.35, 1.02, 3.25], 48),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                star_point(path=[
                    bkey(0, [5.47, 1.05, 3.36], hidden=False),
                    bkey("@caught-12", [5.44, 0.93, 3.36], ease="inOut"),
                    bkey("@caught-2", [5.40, 0.82, 3.36], ease="linear"),
                    bkey("@caught", [5.35, 0.90, 3.36], ease="cubicOut"),
                    bkey("@caught+8", [5.18, 1.02, 3.36], ease="cubicOut"),
                    bkey("end", [5.18, 1.02, 3.36]),
                ]),
            ],
            "bursts": [dust("@caught", [5.32, 0.95, 3.38], colors=WARM, n=6, speed=0.9)],
        },
    )

    # 09 — Mira ran out. "What happened to my star?"
    sb.add_shot(
        "09", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=54,
        figs={
            "mira": {
                "at": [1.35, 0.0, 1.0], "facing": 20, "look": "hero",
                "walk": {"via": [[1.35, 0.0, 1.0], [2.3, 0.0, 2.1], [3.2, 0.0, 2.95], [3.75, 0.0, 3.35]], "speed": 0.075},
            },
            "hero": {"at": [4.65, 0.0, 3.4], "facing": 90, "look": "mira"},
        },
        acts={
            "mira": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "armsUp", "f": "@happened+6", "len": 24},
            ],
            "hero": [
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "headDrop", "f": "@happened+8", "len": 24},
            ],
        },
        sub_shots=subs("wide", "two_shot", "two:hero,mira", az_a=-12, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([3.5, 1.75, 10.0], [3.55, 1.25, 2.9], 58,
                        [3.5, 1.72, 9.8], [3.58, 1.27, 2.9], 56),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                star_point(at=[4.55, 1.06, 3.42]),
            ],
        },
    )

    # 10 — I looked at the dark lantern, and I lied
    sb.add_shot(
        "10", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=48,
        figs={
            "hero": {"at": [3.55, 0.0, 2.95], "facing": face([3.55, 0, 2.95], [4.5, 1.2, 2.55]), "look": [4.5, 1.2, 2.55]},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": "@lied-10", "len": 24},
                {"kind": "expr", "f": 6, "expr": "worried"},
                {"kind": "headDrop", "f": "@lied+4", "len": 24},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([4.0, 1.52, 6.6], [4.06, 1.32, 2.75], 48,
                        [4.0, 1.5, 6.45], [4.06, 1.32, 2.75], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                star_point(at=[3.72, 1.05, 3.0]),
            ],
        },
    )

    # 11 — "The wind tore it," I said. "Just the wind."
    sb.add_shot(
        "11", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [4.4, 0.0, 3.35], "facing": face([4.4, 0, 3.35], [5.05, 0, 3.5]), "look": "mira"},
            "mira": {"at": [5.05, 0.0, 3.5], "facing": face([5.05, 0, 3.5], [4.4, 0, 3.35]), "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 2, "expr": "worried"},
                {"kind": "headShake", "f": "@wind", "len": 20},
            ],
            "mira": [
                {"kind": "expr", "f": "@wind", "expr": "sad"},
                {"kind": "headShake", "f": "@wind+14", "len": 20},
                {"kind": "headDrop", "f": "@wind+26", "len": 24},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.7, 1.62, 7.4], [4.72, 1.28, 3.15], 48,
                        [4.68, 1.6, 7.25], [4.72, 1.3, 3.15], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                star_point(at=[4.62, 1.05, 3.38]),
            ],
        },
    )

    # 12 — Gray smoke curled up from the dead wick
    sb.add_shot(
        "12", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=52,
        figs={
            "hero": {"at": [3.75, 0.0, 2.85], "facing": face([3.75, 0, 2.85], [4.5, 1.2, 2.55]), "look": [4.48, 1.5, 2.6]},
        },
        acts={
            "hero": [
                {"kind": "headDrop", "f": 4, "len": 30},
                {"kind": "expr", "f": 6, "expr": "worried"},
                {"kind": "sigh", "f": "@curled", "len": 24},
                {"kind": "lookHands", "f": "@curled+12", "len": 28},
            ],
        },
        sub_shots=subs("three_quarter", "medium", "hero"),
        raw={
            "cam": cam2([4.35, 1.55, 6.3], [4.38, 1.48, 2.65], 52,
                        [4.33, 1.52, 6.15], [4.42, 1.52, 2.65], 50),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                star_point(at=[3.92, 1.03, 3.05]),
                smoke_prop([
                    bkey(0, [4.5, 1.22, 2.62]),
                    bkey("@curled", [4.62, 1.55, 2.62], ease="cubicOut"),
                    bkey("end", [4.42, 2.15, 2.58], ease="inOut"),
                ]),
            ],
        },
    )

    # 13 — I struck two matches, but each spark died
    sb.add_shot(
        "13", set_name="home-dusk", cut=True, subject="hero", shot="three_quarter", fov=48,
        figs={
            "hero": {"at": [3.95, 0.0, 3.45], "facing": 0, "look": [3.98, 1.16, 3.62]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@struck-6", "len": 14, "target": [3.98, 1.15, 3.6]},
                {"kind": "lookHands", "f": "@struck", "len": 30},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headDrop", "f": "@died-4", "len": 24},
                {"kind": "expr", "f": "@died", "expr": "sad"},
                {"kind": "fists", "f": "@died+8", "len": 20},
                {"kind": "sigh", "f": "@died+12", "len": 24},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([4.05, 1.52, 6.7], [4.02, 1.25, 3.15], 48,
                        [4.03, 1.5, 6.55], [4.02, 1.27, 3.15], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(),
                star_point(at=[4.18, 1.02, 3.55]),
                match_prop([
                    bkey(0, [3.98, 1.03, 3.6], hidden=False),
                    bkey("@struck", [3.98, 1.03, 3.6], hidden=False),
                    bkey("@two", [3.98, 1.03, 3.6], hidden=True),
                ]),
                flame_prop([
                    bkey(0, [3.98, 1.24, 3.6], hidden=True),
                    bkey("@struck", [3.98, 1.24, 3.6], hidden=False),
                    bkey("@two", [3.98, 1.24, 3.6], hidden=True),
                ]),
                match_prop([
                    bkey(0, [3.92, 1.03, 3.6], hidden=True),
                    bkey("@two", [3.92, 1.03, 3.6], hidden=False),
                    bkey("@died+3", [3.92, 1.03, 3.6], hidden=True),
                ]),
                flame_prop([
                    bkey(0, [3.92, 1.24, 3.6], hidden=True),
                    bkey("@two", [3.92, 1.24, 3.6], hidden=False),
                    bkey("@died", [3.92, 1.24, 3.6], hidden=True),
                ]),
            ],
            "bursts": [
                dust("@struck", [3.98, 1.28, 3.6], colors=WARM, n=8, speed=1.2),
                dust("@two", [3.92, 1.28, 3.6], colors=WARM, n=8, speed=1.2),
                dust("@died", [3.92, 1.28, 3.6], colors=GRAY, n=10, speed=1.4),
            ],
        },
    )

    # 14 — Mira hugged the torn star. "Dad needs a lantern."
    sb.add_shot(
        "14", set_name="home-dusk", cut=True, subject="two:mira,hero", shot="two_shot", fov=48,
        figs={
            "mira": {"at": [5.05, 0.0, 3.5], "facing": face([5.05, 0, 3.5], [3.9, 0, 3.1]), "look": "hero"},
            "hero": {"at": [3.9, 0.0, 3.1], "facing": face([3.9, 0, 3.1], [5.05, 0, 3.5]), "look": "mira"},
        },
        acts={
            "mira": [
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "headDrop", "f": 6, "len": 24},
                {"kind": "lookUp", "f": "@needs+10", "len": 24},
                {"kind": "expr", "f": "@needs+4", "expr": "worried"},
            ],
            "hero": [
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "headDrop", "f": "@needs+14", "len": 26},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:mira,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([4.45, 1.5, 8.2], [4.5, 1.12, 3.25], 50,
                        [4.43, 1.48, 8.0], [4.5, 1.12, 3.25], 48),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static(LANTERN_STAND, lit=False),
                star_torn(at=[5.05, 1.02, 3.33]),
                star_point(at=[4.05, 1.02, 3.28]),
            ],
        },
    )

    # 15 — She ran toward the old mine. I chased her with the dead lantern.
    sb.add_shot(
        "15", set_name="home-dusk", cut=True, subject="two:hero,mira", shot="two_shot", fov=58,
        figs={
            "hero": {
                "at": [4.7, 0.0, 3.15], "facing": -60, "look": "mira",
                "keys": [
                    {"f": 0, "at": [4.75, 0.0, 3.52], "facing": -60},
                    {"f": "@chased-6", "at": [4.75, 0.0, 3.52], "facing": -60},
                    {"f": "@chased", "at": [5.25, 0.0, 3.7], "facing": -60},
                    {"f": "@lantern", "at": [6.55, 0.0, 4.0], "facing": -65},
                    {"f": "end", "at": [8.0, 0.0, 4.25], "facing": -70},
                ],
            },
            "mira": {
                "at": [5.75, 0.0, 3.65], "facing": -55, "look": [8.9, 1.2, 4.6],
                "walk": {"via": [[5.75, 0.0, 3.65], [6.5, 0.0, 3.95], [7.6, 0.0, 4.25], [8.65, 0.0, 4.55]], "speed": 0.075},
            },
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
            "mira": [
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
        },
        sub_shots=subs("wide", "two_shot", "two:hero,mira", az_a=-10, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([5.3, 2.0, 13.2], [5.15, 1.18, 3.55], 60,
                        [8.0, 2.0, 13.0], [8.25, 1.18, 4.25], 60),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, LANTERN_STAND),
                    bkey("@chased-10", LANTERN_STAND),
                    bkey("@chased-4", [4.78, 1.15, 3.35], ease="cubicOut"),
                    bkey("@chased", [5.05, 1.1, 3.65]),
                    bkey("@lantern", [6.45, 1.06, 3.95]),
                    bkey("end", [7.85, 1.08, 4.22]),
                ], lit=False),
                star_torn(path=[
                    bkey(0, [5.05, 1.02, 3.33]),
                    bkey("@chased", [5.9, 1.04, 3.82], ease="inOut"),
                    bkey("@lantern", [7.55, 1.02, 4.35], ease="inOut"),
                    bkey("end", [8.55, 1.0, 4.6], ease="inOut"),
                ]),
            ],
        },
    )

    # 16 — I ran down the dark mine road, shouting her name
    sb.add_shot(
        "16", set_name="mine-road-night", cut=True, subject="hero", shot="three_quarter", fov=54,
        figs={
            "hero": {
                "at": [0.8, 0.0, 7.8], "facing": 176, "look": "cam",
                "keys": [
                    {"f": 0, "at": [0.8, 0.0, 7.8], "facing": 176},
                    {"f": "@name", "at": [0.4, 0.0, 2.6], "facing": 176, "ease": "linear"},
                    {"f": "end", "at": [0.4, 0.0, 2.4], "facing": 176},
                ],
            },
        },
        acts={
            "hero": [
                {"kind": "scream", "f": "@shouting", "len": 26},
                {"kind": "talk", "f": "@shouting", "len": 40},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
        },
        sub_shots=subs("wide", "medium", "hero"),
        raw={
            "cam": cam2([0.2, 1.62, -1.2], [0.4, 1.15, 5.0], 54,
                        [0.3, 1.6, -0.9], [0.45, 1.15, 4.6], 52),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, [1.15, 0.95, 7.92]),
                    bkey("@name", [0.75, 0.95, 2.72], ease="linear"),
                    bkey("end", [0.75, 0.95, 2.52]),
                ], lit=False),
            ],
        },
    )

    # 17 — At the mine mouth, I heard Mira crying inside
    sb.add_shot(
        "17", set_name="mine-road-night", cut=True, subject="mira", shot="over_shoulder", fov=56,
        figs={
            "mira": {"at": [0.75, 0.0, -4.75], "facing": 0, "look": [0.82, 0.78, -4.45]},
            "hero": {"at": [1.45, 0.0, -0.4], "facing": face([1.45, 0, -0.4], [0.75, 0, -4.75]), "look": "mira"},
        },
        acts={
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headDrop", "f": 2, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "sniff", "f": "@crying", "len": 22},
                {"kind": "sigh", "f": "@crying+14", "len": 24},
            ],
            "hero": [
                {"kind": "expr", "f": 6, "expr": "worried"},
                {"kind": "headDrop", "f": "@crying", "len": 30},
                {"kind": "lean", "f": "@heard", "len": 24},
            ],
        },
        sub_shots=subs("over_shoulder", "medium", "mira", az_a=-6, az_b=6, el_a=5, el_b=3, subj_b="mira"),
        raw={
            "cam": cam2([0.15, 1.62, 2.4], [0.78, 1.05, -4.8], 56,
                        [0.05, 1.56, 1.9], [0.82, 1.05, -4.8], 52),
            "tags": ["_scene"],
            "blockProps": [
                star_torn(at=[0.82, 0.78, -4.45]),
                lantern_static([1.15, 0.02, 0.1], lit=False),
            ],
        },
    )

    # 18 — I struck my last match, and the tiny spark died
    sb.add_shot(
        "18", set_name="mine-road-night", cut=True, subject="hero", shot="three_quarter", fov=48,
        figs={
            "hero": {"at": [1.2, 0.0, 0.35], "facing": 0, "look": [1.25, 0.78, 0.55]},
        },
        acts={
            "hero": [
                {"kind": "crouch", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@struck-6", "len": 14, "target": [1.25, 0.78, 0.55]},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "lookHands", "f": "@spark", "len": 26},
                {"kind": "headDrop", "f": "@died", "len": 24},
                {"kind": "expr", "f": "@died", "expr": "sad"},
                {"kind": "sigh", "f": "@died+8", "len": 24},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([1.15, 1.35, 5.8], [1.1, 0.92, 0.4], 48,
                        [1.15, 1.3, 5.65], [1.12, 0.94, 0.4], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.78, 0.02, 0.35], lit=False),
                match_prop([
                    bkey(0, [1.25, 0.68, 0.55], hidden=False),
                    bkey("end", [1.25, 0.68, 0.55], hidden=False),
                ]),
                flame_prop([
                    bkey(0, [1.25, 0.89, 0.55], hidden=True),
                    bkey("@struck", [1.25, 0.89, 0.55], hidden=False),
                    bkey("@died", [1.25, 0.89, 0.55], hidden=True),
                ]),
            ],
            "bursts": [
                dust("@struck", [1.25, 0.94, 0.56], colors=WARM, n=8, speed=1.0),
                dust("@died", [1.25, 0.92, 0.56], colors=GRAY, n=10, speed=1.3),
            ],
        },
    )

    # 19 — The dark tunnel scared me, and I froze
    sb.add_shot(
        "19", set_name="mine-road-night", cut=True, subject="hero", shot="three_quarter", fov=54,
        figs={
            "hero": {"at": [1.55, 0.0, 0.45], "facing": 118, "look": [0.2, 1.2, -1.9]},
        },
        acts={
            "hero": [
                {"kind": "panicJump", "f": "@scared", "len": 22},
                {"kind": "expr", "f": "@scared", "expr": "worried"},
                {"kind": "headGrab", "f": "@froze", "len": 9999},
                {"kind": "headShake", "f": "@froze+10", "len": 20},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([-1.1, 1.62, 4.9], [1.05, 1.05, 0.2], 54,
                        [-1.05, 1.6, 4.75], [1.08, 1.05, 0.2], 52),
            "tags": ["_scene"],
            "blockProps": [lantern_static([1.9, 0.02, 0.55], lit=False)],
        },
    )

    # 20 — I ran back to the square, where the neighbors had gathered
    sb.add_shot(
        "20", set_name="square-night", cut=True, subject="group:elder,nb1,nbm", shot="wide", fov=56,
        figs={
            "hero": {
                "at": [2.6, 0.0, 5.9], "facing": 120, "look": "elder",
                "walk": {"via": [[1.55, 0.0, 6.2], [1.45, 0.0, 5.7], [1.25, 0.0, 5.15]], "speed": 0.085},
            },
            "elder": {"at": [-0.25, 0.0, 4.65], "facing": face([-0.25, 0, 4.65], [1.2, 0, 5.2]), "look": "hero"},
            "nb1": {"at": [-1.15, 0.0, 4.15], "facing": face([-1.15, 0, 4.15], [1.2, 0, 5.2]), "look": "hero"},
            "nb2": {"at": [-0.35, 0.0, 3.45], "facing": face([-0.35, 0, 3.45], [1.2, 0, 5.2]), "look": "hero"},
            "nbm": {"at": [2.35, 0.0, 4.55], "facing": face([2.35, 0, 4.55], [1.2, 0, 5.2]), "look": "hero"},
            "nb3": {"at": [2.75, 0.0, 4.0], "facing": face([2.75, 0, 4.0], [1.2, 0, 5.2]), "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headDrop", "f": "@gathered", "len": 24},
            ],
            "elder": [
                {"kind": "nod", "f": "@gathered", "n": 2},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
            "nb1": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@gathered+6", "len": 20}],
            "nb2": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headShake", "f": "@gathered", "len": 22}],
            "nbm": [{"kind": "wave", "f": "@gathered", "len": 20, "side": "r"}, {"kind": "expr", "f": 4, "expr": "worried"}],
            "nb3": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "nod", "f": "@gathered+8", "n": 2}],
        },
        props=[{"item": "fx:lantern", "heldBy": "elder"}],
        sub_shots=subs("wide", "two_shot", "group:elder,nb1,nbm", az_a=-10, az_b=6, el_a=8, el_b=5, subj_b="elder"),
        raw={
            "cam": cam2([1.0, 2.0, 13.0], [1.0, 1.25, 4.5], 56,
                        [1.0, 1.98, 12.8], [1.0, 1.27, 4.5], 54),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, [1.85, 0.95, 6.25]),
                    bkey("@ran", [1.55, 0.95, 5.65]),
                    bkey("@gathered", [1.25, 0.95, 5.25]),
                    bkey("end", [1.25, 0.95, 5.25]),
                ], lit=False),
            ],
        },
    )

    # 21 — The elder raised her lit lantern. "Where is Mira?"
    sb.add_shot(
        "21", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=50,
        figs={
            "elder": {"at": [-0.25, 0.0, 4.65], "facing": face([-0.25, 0, 4.65], [1.2, 0, 5.15]), "look": "hero"},
            "hero": {"at": [1.2, 0.0, 5.15], "facing": face([1.2, 0, 5.15], [-0.25, 0, 4.65]), "look": "elder"},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "present", "f": "@raised-8", "len": 24, "target": [0.15, 1.95, 4.25]},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "nod", "f": "@mira", "n": 1},
            ],
            "hero": [
                {"kind": "shrug", "f": "@raised+12", "len": 20},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "elder"}],
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.5, 1.74, 9.9], [0.45, 1.4, 4.1], 52,
                        [0.5, 1.72, 9.7], [0.47, 1.43, 4.1], 50),
            "tags": ["_scene"],
            "blockProps": [lantern_static([1.72, 0.02, 5.05], lit=False)],
        },
    )

    # 22 — I pointed home. "The wind tore her star."
    sb.add_shot(
        "22", set_name="square-night", cut=True, subject="two:hero,elder", shot="two_shot", fov=50,
        figs={
            "hero": {"at": [1.35, 0.0, 5.05], "facing": face([1.35, 0, 5.05], [-1.8, 0, 5.4]), "look": [-1.8, 1.1, 5.4]},
            "elder": {"at": [-0.25, 0.0, 4.65], "facing": face([-0.25, 0, 4.65], [1.35, 0, 5.05]), "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "point", "f": "@pointed-6", "len": 22, "target": [-1.8, 1.1, 5.4]},
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
            "elder": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headShake", "f": "@wind", "len": 22},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "elder"}],
        sub_shots=subs("two_shot", "medium", "two:hero,elder", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.62, 1.7, 9.5], [0.68, 1.35, 4.35], 52,
                        [0.6, 1.68, 9.3], [0.68, 1.38, 4.35], 50),
            "tags": ["_scene"],
            "blockProps": [lantern_static([1.78, 0.02, 5.15], lit=False)],
        },
    )

    # 23 — My lantern stayed black beside me
    sb.add_shot(
        "23", set_name="square-night", cut=True, subject="hero", shot="three_quarter", fov=44,
        figs={
            "hero": {"at": [1.45, 0.0, 5.05], "facing": face([1.45, 0, 5.05], [1.85, 0, 5.15]), "look": [1.85, 0.55, 5.16]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@black-4", "len": 16, "target": [1.85, 0.55, 5.16]},
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "headDrop", "f": "@stayed", "len": 24},
                {"kind": "sigh", "f": "@black+8", "len": 22},
            ],
        },
        sub_shots=subs("three_quarter", "reaction_closeup", "hero"),
        raw={
            "cam": cam2([1.15, 1.28, 7.45], [1.55, 0.95, 4.85], 44,
                        [1.18, 1.25, 7.3], [1.55, 1.0, 4.85], 42),
            "tags": ["_scene"],
            "blockProps": [lantern_static([1.85, 0.02, 5.15], lit=False)],
        },
    )

    # 24 — The elder said, "That lantern knows what you did."
    sb.add_shot(
        "24", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=56,
        figs={
            "elder": {"at": [-0.3, 0.0, 4.65], "facing": face([-0.3, 0, 4.65], [1.85, 0, 5.15]), "look": [1.85, 0.95, 5.15]},
            "hero": {"at": [1.45, 0.0, 5.05], "facing": face([1.45, 0, 5.05], [-0.3, 0, 4.65]), "look": "elder"},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "point", "f": "@lantern", "len": 22, "target": [1.85, 1.0, 5.15]},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "expr", "f": "@lantern+8", "expr": "angry"},
            ],
            "hero": [
                {"kind": "headDrop", "f": 4, "len": 24},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "sigh", "f": "@did+10", "len": 22},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "elder"}],
        sub_shots=subs("wide", "two_shot", "two:elder,hero", az_a=-8, az_b=6, el_a=6, el_b=4),
        raw={
            "cam": cam2([1.0, 1.85, 10.2], [0.8, 1.3, 4.4], 56,
                        [1.0, 1.83, 10.0], [0.82, 1.32, 4.4], 54),
            "tags": ["_scene"],
            "blockProps": [lantern_static([1.85, 0.02, 5.15], lit=False)],
        },
    )

    # 25 — I told them, "I tore Mira's star. I blamed the wind."
    sb.add_shot(
        "25", set_name="square-night", cut=True, subject="group:hero,elder,nbm", shot="wide", fov=56,
        figs={
            "hero": {"at": [6.0, 0.0, 4.9], "facing": 20, "look": "cam"},
            "elder": {"at": [5.15, 0.0, 4.7], "facing": face([5.15, 0, 4.7], [6.0, 0, 4.9]), "look": "hero"},
            "nb1": {"at": [4.55, 0.0, 4.3], "facing": face([4.55, 0, 4.3], [6.0, 0, 4.9]), "look": "hero"},
            "nb2": {"at": [5.15, 0.0, 3.75], "facing": face([5.15, 0, 3.75], [6.0, 0, 4.9]), "look": "hero"},
            "nbm": {"at": [7.0, 0.0, 4.75], "facing": face([7.0, 0, 4.75], [6.0, 0, 4.9]), "look": "hero"},
            "nb3": {"at": [7.35, 0.0, 4.1], "facing": face([7.35, 0, 4.1], [6.0, 0, 4.9]), "look": "hero"},
            "nb4": {"at": [6.55, 0.0, 3.55], "facing": face([6.55, 0, 3.55], [6.0, 0, 4.9]), "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "palms", "f": "@told-4", "len": 26},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headDrop", "f": "@blamed", "len": 24},
                {"kind": "expr", "f": "@blamed", "expr": "sad"},
                {"kind": "lookUp", "f": "@wind+15", "len": 22},
            ],
            "elder": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headShake", "f": "@blamed", "len": 22}],
            "nb1": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@told", "len": 20}],
            "nb2": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "expr", "f": 4, "expr": "shock"}],
            "nbm": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "headShake", "f": "@blamed+6", "len": 20}],
            "nb3": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@wind", "len": 20}],
            "nb4": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "nod", "f": "@told+6", "n": 1}],
        },
        props=[{"item": "fx:lantern", "heldBy": "elder"}],
        sub_shots=subs("wide", "medium", "group:hero,elder,nbm", az_a=-8, az_b=6, el_a=8, el_b=4, subj_b="hero"),
        raw={
            "cam": cam2([6.05, 2.0, 13.0], [6.0, 1.25, 4.45], 56,
                        [6.03, 1.98, 12.8], [6.0, 1.27, 4.45], 54),
            "tags": ["_scene"],
            "blockProps": [lantern_static([6.45, 0.02, 5.05], lit=False)],
        },
    )

    # 26 — "I lied to her," I said, and my voice cracked.
    sb.add_shot(
        "26", set_name="square-night", cut=True, subject="hero", shot="reaction_closeup", fov=46,
        figs={
            "hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "headDrop", "f": "@lied-4", "len": 22},
                {"kind": "wipeBrow", "f": "@cracked", "len": 22},
                {"kind": "sigh", "f": "@cracked+6", "len": 22},
                {"kind": "sniff", "f": "@cracked+14", "len": 18},
            ],
        },
        sub_shots=subs("reaction_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=3, el_b=2),
        raw={
            "cam": cam2([6.0, 1.55, 8.6], [6.0, 1.38, 4.9], 46,
                        [6.0, 1.52, 8.35], [6.0, 1.38, 4.9], 44),
            "tags": ["_scene"],
            "blockProps": [lantern_static([6.45, 0.02, 5.05], lit=False)],
        },
    )

    # 27 — The whole square went still
    sb.add_shot(
        "27", set_name="square-night", cut=True, subject="group:hero,elder,nb1", shot="wide", fov=58,
        figs={
            "hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": "cam"},
            "elder": {"at": [5.15, 0.0, 4.7], "facing": face([5.15, 0, 4.7], [6.0, 0, 4.9]), "look": "hero"},
            "nb1": {"at": [4.55, 0.0, 4.3], "facing": face([4.55, 0, 4.3], [6.0, 0, 4.9]), "look": "hero"},
            "nb2": {"at": [5.15, 0.0, 3.75], "facing": face([5.15, 0, 3.75], [6.0, 0, 4.9]), "look": "hero"},
            "nbm": {"at": [7.0, 0.0, 4.75], "facing": face([7.0, 0, 4.75], [6.0, 0, 4.9]), "look": "hero"},
            "nb3": {"at": [7.35, 0.0, 4.1], "facing": face([7.35, 0, 4.1], [6.0, 0, 4.9]), "look": "hero"},
            "nb4": {"at": [6.55, 0.0, 3.55], "facing": face([6.55, 0, 3.55], [6.0, 0, 4.9]), "look": "hero"},
            "nb5": {"at": [1.2, 0.0, 3.9], "facing": face([1.2, 0, 3.9], [6.0, 0, 4.9]), "look": "hero"},
            "nb6": {"at": [1.8, 0.0, 3.5], "facing": face([1.8, 0, 3.5], [6.0, 0, 4.9]), "look": "hero"},
            "nb7": {"at": [2.5, 0.0, 4.0], "facing": face([2.5, 0, 4.0], [6.0, 0, 4.9]), "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "sigh", "f": "@still", "len": 26},
                {"kind": "lookUp", "f": "@still+10", "len": 24},
            ],
            "elder": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "expr", "f": 4, "expr": "sad"}],
            "nb1": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@still", "len": 24}],
            "nb2": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headShake", "f": "@still+8", "len": 20}],
            "nbm": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": "@still+4", "len": 22}],
            "nb3": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "sigh", "f": "@still+10", "len": 20}],
            "nb4": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "lookUp", "f": "@still+12", "len": 20}],
            "nb5": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@still+8", "len": 20}],
            "nb6": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headShake", "f": "@still+14", "len": 18}],
            "nb7": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "sigh", "f": "@still+16", "len": 18}],
        },
        props=[{"item": "fx:lantern", "heldBy": "elder"}],
        sub_shots=subs("wide", "medium", "group:hero,elder,nb1", az_a=-8, az_b=6, el_a=10, el_b=5, subj_b="hero"),
        raw={
            "cam": cam2([3.8, 2.5, 15.2], [3.8, 1.28, 4.3], 58,
                        [3.8, 2.45, 14.8], [3.8, 1.3, 4.3], 56),
            "tags": ["_scene", "held_beat"],
            "blockProps": [lantern_static([6.45, 0.02, 5.05], lit=False)],
        },
    )

    # 28 — I opened my fist, and the torn point lay on my palm
    sb.add_shot(
        "28", set_name="square-night", cut=True, subject="hero", shot="reaction_closeup", fov=44,
        figs={
            "hero": {"at": [6.0, 0.0, 4.9], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [
                {"kind": "fists", "f": 0, "len": 30},
                {"kind": "reach", "f": "@opened-4", "len": 14, "target": [6.2, 1.15, 5.18]},
                {"kind": "palms", "f": "@opened", "len": 9999},
                {"kind": "expr", "f": 4, "expr": "sad"},
                {"kind": "sigh", "f": "@palm", "len": 24},
                {"kind": "headDrop", "f": "@palm+10", "len": 22},
            ],
        },
        sub_shots=subs("reaction_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=3, el_b=2),
        raw={
            "cam": cam2([6.12, 1.36, 7.6], [6.12, 1.12, 4.95], 44,
                        [6.1, 1.34, 7.42], [6.12, 1.14, 4.95], 42),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.45, 0.02, 5.05], lit=False),
                star_point(path=[
                    bkey(0, [6.2, 1.15, 5.18], hidden=True),
                    bkey("@opened", [6.2, 1.15, 5.18], hidden=False),
                    bkey("end", [6.2, 1.15, 5.18], hidden=False),
                ]),
            ],
            "bursts": [dust("@opened", [6.2, 1.18, 5.18], colors=WARM, n=5, speed=0.7)],
        },
    )

    # 29 — Warm flame caught in the lantern again
    sb.add_shot(
        "29", set_name="square-night", cut=True, subject="hero", shot="three_quarter", fov=46,
        figs={
            "hero": {"at": [6.0, 0.0, 4.9], "facing": face([6.0, 0, 4.9], [6.45, 0, 5.05]), "look": [6.45, 0.6, 5.05]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@caught-6", "len": 16, "target": [6.45, 0.45, 5.05]},
                {"kind": "expr", "f": "@caught", "expr": "shock"},
                {"kind": "expr", "f": "@caught+12", "expr": "happy"},
                {"kind": "sigh", "f": "@caught+18", "len": 22},
            ],
        },
        sub_shots=subs("three_quarter", "prop_closeup", "hero", az_a=-8, az_b=6, el_a=5, el_b=4),
        raw={
            "cam": cam2([6.2, 1.25, 7.7], [6.22, 0.95, 4.98], 46,
                        [6.18, 1.22, 7.5], [6.22, 0.98, 4.98], 44),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, [6.45, 0.02, 5.05], hidden=False),
                    bkey("@caught", [6.45, 0.02, 5.05], hidden=True),
                ], lit=False),
                lantern_path([
                    bkey(0, [6.45, 0.02, 5.05], hidden=True),
                    bkey("@caught", [6.45, 0.02, 5.05], hidden=False),
                ], lit=True),
                star_point(at=[6.2, 1.12, 5.16]),
            ],
            "bursts": [
                dust("@caught", [6.45, 0.95, 5.06], colors=WARM, n=16, speed=2.2),
                dust("@caught+6", [6.45, 1.25, 5.06], colors=WARM, n=12, speed=1.8),
            ],
        },
    )

    # 30 — Light spilled over the torn paper point
    sb.add_shot(
        "30", set_name="square-night", cut=True, subject="hero", shot="prop_closeup", fov=44,
        figs={
            "hero": {"at": [6.0, 0.0, 4.9], "facing": face([6.0, 0, 4.9], [6.35, 0, 5.05]), "look": [6.28, 1.1, 5.08]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@spilled-4", "len": 16, "target": [6.35, 1.05, 5.05]},
                {"kind": "present", "f": "@point", "len": 20, "target": [6.28, 1.12, 5.12]},
                {"kind": "expr", "f": "@point", "expr": "happy"},
                {"kind": "nod", "f": "@point+12", "n": 2},
            ],
        },
        sub_shots=subs("prop_closeup", "medium", "hero", az_a=-6, az_b=6, el_a=5, el_b=3),
        raw={
            "cam": cam2([6.18, 1.32, 8.8], [6.16, 1.16, 4.98], 48,
                        [6.17, 1.29, 8.6], [6.16, 1.18, 4.98], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.45, 0.02, 5.05], lit=True),
                star_point(at=[6.22, 1.02, 5.1]),
            ],
            "bursts": [
                dust("@spilled", [6.34, 1.05, 5.07], colors=("#ffe08a", "#ffd56b", "#fff4c4"), n=18, speed=1.8),
                dust("@point", [6.24, 1.08, 5.1], colors=("#ffe08a", "#fff4c4"), n=10, speed=1.2),
            ],
        },
    )

    # 31 — The elder nodded toward the mine road. "Go."
    sb.add_shot(
        "31", set_name="square-night", cut=True, subject="two:elder,hero", shot="two_shot", fov=52,
        figs={
            "elder": {"at": [5.15, 0.0, 4.7], "facing": face([5.15, 0, 4.7], [3.4, 0, 5.2]), "look": [3.4, 1.2, 5.2]},
            "hero": {"at": [6.0, 0.0, 4.9], "facing": face([6.0, 0, 4.9], [5.15, 0, 4.7]), "look": "elder"},
        },
        acts={
            "elder": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "nod", "f": "@nodded", "n": 2},
                {"kind": "point", "f": "@go", "len": 22, "target": [3.4, 1.2, 5.2]},
                {"kind": "expr", "f": 4, "expr": "worried"},
            ],
            "hero": [
                {"kind": "nod", "f": "@go+4", "n": 2},
                {"kind": "expr", "f": "@go+8", "expr": "happy"},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "elder"}],
        sub_shots=subs("two_shot", "medium", "two:elder,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([6.0, 1.78, 9.4], [5.55, 1.34, 4.4], 52,
                        [5.95, 1.75, 9.2], [5.5, 1.36, 4.4], 50),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([6.45, 0.02, 5.05], lit=True),
                star_point(at=[6.2, 1.02, 5.15]),
            ],
        },
    )

    # 32 — I ran into the dark tunnel with my lantern burning bright
    sb.add_shot(
        "32", set_name="mine-tunnel", cut=True, subject="hero", shot="three_quarter", fov=54,
        figs={
            "hero": {
                "at": [0.6, 0.0, 2.4], "facing": 180, "look": "cam",
                "keys": [
                    {"f": 0, "at": [0.6, 0.0, 2.4], "facing": 180},
                    {"f": "@dark", "at": [0.6, 0.0, 0.4], "facing": 180, "ease": "linear"},
                    {"f": "end", "at": [0.6, 0.0, -1.6], "facing": 180},
                ],
            },
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": "@burning", "expr": "happy"},
                {"kind": "nod", "f": "@bright-4", "n": 1},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "hero"}],
        sub_shots=subs("three_quarter", "medium", "hero", az_a=-6, az_b=6, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.6, 1.65, -5.7], [0.6, 1.25, 0.6], 54,
                        [0.6, 1.6, -5.3], [0.6, 1.25, 0.9], 52),
            "tags": ["_scene"],
            "bursts": [dust("@burning", [0.6, 1.35, -0.9], colors=WARM, n=8, speed=1.2)],
        },
    )

    # 33 — I found Mira curled against the tunnel wall, holding her torn star
    sb.add_shot(
        "33", set_name="mine-tunnel", cut=True, subject="two:mira,hero", shot="two_shot", fov=54,
        figs={
            "hero": {"at": [1.25, 0.0, -2.45], "facing": -85, "look": "mira"},
            "mira": {"at": [3.25, 0.0, -3.6], "facing": 40, "look": [3.22, 0.78, -3.42]},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": "@found-6", "len": 18, "target": [2.6, 0.95, -3.15]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headDrop", "f": "@found+10", "len": 24},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headDrop", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "sniff", "f": "@found+4", "len": 20},
                {"kind": "sigh", "f": "@found+10", "len": 24},
            ],
        },
        sub_shots=subs("wide", "medium", "two:mira,hero", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.5, 1.75, 1.9], [2.2, 1.0, -3.2], 54,
                        [1.65, 1.65, 1.55], [2.25, 1.0, -3.3], 50),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.8, 0.02, -2.25], lit=True),
                star_torn(at=[3.22, 0.78, -3.42]),
            ],
        },
    )

    # 34 — I knelt beside her and tied the paper point back on
    STAR_T = [3.08, 1.02, -3.62]
    sb.add_shot(
        "34", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [2.55, 0.0, -3.45], "facing": -65, "look": "mira"},
            "mira": {"at": [3.35, 0.0, -3.65], "facing": 76, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "kneel", "f": 0, "len": 9999},
                {"kind": "reach", "f": "@tied-10", "len": 22, "target": [3.05, 0.92, -3.6]},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@tied+6", "expr": "happy"},
                {"kind": "nod", "f": "@tied+10", "n": 2},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "headDrop", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": "@tied+6", "len": 22},
                {"kind": "expr", "f": "@tied+10", "expr": "happy"},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.55, 1.55, 0.3], [2.95, 0.9, -3.45], 48,
                        [1.7, 1.5, 0.05], [2.95, 0.95, -3.45], 46),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.8, 0.02, -2.25], lit=True),
                star_torn(path=[
                    bkey(0, STAR_T, hidden=False),
                    bkey("@tied", STAR_T, hidden=True),
                    bkey("end", STAR_T, hidden=True),
                ]),
                star_full(path=[
                    bkey(0, STAR_T, hidden=True),
                    bkey("@tied", STAR_T, hidden=False),
                    bkey("end", STAR_T, hidden=False),
                ]),
                star_point(path=[
                    bkey(0, [2.78, 0.92, -3.52], hidden=False),
                    bkey("@tied-10", [2.78, 0.92, -3.52], hidden=False),
                    bkey("@tied", [STAR_T[0], STAR_T[1] - 0.2975, STAR_T[2]], hidden=True, ease="cubicOut"),
                    bkey("end", [STAR_T[0], STAR_T[1] - 0.2975, STAR_T[2]], hidden=True),
                ]),
            ],
            "bursts": [dust("@tied", [3.08, 1.08, -3.62], colors=WARM, n=12, speed=1.6)],
        },
    )

    # 35 — "I'm sorry," I said. Mira smiled through tears and hugged me
    sb.add_shot(
        "35", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=52,
        figs={
            "hero": {"at": [2.55, 0.0, -3.45], "facing": -65, "look": "mira"},
            "mira": {"at": [3.35, 0.0, -3.65], "facing": 76, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "kneel", "f": 0, "len": 9999},
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lean", "f": "@hugged", "len": 42},
                {"kind": "expr", "f": "@hugged", "expr": "happy"},
            ],
            "mira": [
                {"kind": "sit", "f": 0, "len": 9999},
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "sniff", "f": "@smiled-6", "len": 18},
                {"kind": "expr", "f": "@smiled", "expr": "happy_tears"},
                {"kind": "lean", "f": "@hugged", "len": 42},
            ],
        },
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([1.65, 1.45, -0.55], [2.95, 0.95, -3.5], 52,
                        [1.75, 1.42, -0.75], [2.95, 0.95, -3.5], 50),
            "tags": ["_scene"],
            "blockProps": [
                lantern_static([1.8, 0.02, -2.25], lit=True),
                star_full(at=STAR_T),
            ],
            "bursts": [dust("@hugged", [2.95, 0.95, -3.5], colors=WARM, n=10, speed=1.2)],
        },
    )

    # 36 — Mira stayed beside me, and we walked out toward the mine mouth
    sb.add_shot(
        "36", set_name="mine-tunnel", cut=True, subject="two:hero,mira", shot="two_shot", fov=52,
        figs={
            "hero": {
                "at": [2.45, 0.0, -3.1], "facing": 20, "look": "cam",
                "walk": {"via": [[2.45, 0.0, -3.1], [1.6, 0.0, -0.8], [0.55, 0.0, 1.9]], "speed": 0.065},
            },
            "mira": {
                "at": [3.2, 0.0, -3.45], "facing": 23, "look": "cam",
                "walk": {"via": [[3.2, 0.0, -3.45], [2.2, 0.0, -1.1], [1.1, 0.0, 1.7]], "speed": 0.065},
            },
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 4, "expr": "happy"},
                {"kind": "nod", "f": "@stayed+6", "n": 2},
            ],
            "mira": [
                {"kind": "expr", "f": 4, "expr": "happy"},
                {"kind": "nod", "f": "@walked", "n": 2},
            ],
        },
        props=[{"item": "fx:lantern", "heldBy": "hero"}],
        sub_shots=subs("wide", "two_shot", "two:hero,mira", az_a=-10, az_b=8, el_a=6, el_b=4),
        raw={
            "cam": cam2([0.6, 1.75, 2.6], [2.6, 1.15, -2.0], 52,
                        [0.5, 1.78, 4.5], [1.05, 1.0, -0.15], 52),
            "tags": ["_scene"],
            "blockProps": [
                star_full(path=[
                    bkey(0, STAR_T),
                    bkey("@walked", [2.1, 1.03, -0.75], ease="inOut"),
                    bkey("end", [1.08, 1.04, 1.95], ease="inOut"),
                ]),
            ],
        },
    )

    # 37 — Dad waited at the mine mouth with the neighbors
    sb.add_shot(
        "37", set_name="mine-road-night", cut=True, subject="two:dad,elder", shot="wide", fov=54,
        figs={
            "dad": {"at": [0.75, 0.0, 2.4], "facing": 25, "look": "elder"},
            "elder": {"at": [2.1, 0.0, 2.75], "facing": -25, "look": "dad"},
            "nb1": {"at": [2.85, 0.0, 2.45], "facing": face([2.85, 0, 2.45], [0.75, 0, 2.4]), "look": "dad"},
            "nb2": {"at": [1.55, 0.0, 1.95], "facing": face([1.55, 0, 1.95], [0.75, 0, 2.4]), "look": "dad"},
            "nbm": {"at": [-0.45, 0.0, 2.9], "facing": face([-0.45, 0, 2.9], [0.75, 0, 2.4]), "look": "dad"},
        },
        acts={
            "dad": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "lookUp", "f": "@waited", "len": 24},
                {"kind": "nod", "f": "@neighbors-4", "n": 2},
            ],
            "elder": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "lookUp", "f": "@waited+6", "len": 22},
                {"kind": "sigh", "f": "@neighbors-6", "len": 22},
            ],
            "nb1": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "lookUp", "f": "@waited+4", "len": 22},
                {"kind": "nod", "f": "@neighbors-8", "n": 2},
            ],
            "nb2": [
                {"kind": "armsCrossed", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "headShake", "f": "@waited+10", "len": 20},
            ],
            "nbm": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "lookUp", "f": "@waited+8", "len": 22},
                {"kind": "nod", "f": "@neighbors-10", "n": 1},
            ],
        },
        props=[
            {"item": "fx:lantern", "heldBy": "elder"},
            {"item": "fx:lantern", "heldBy": "nb1"},
        ],
        sub_shots=subs("medium", "two_shot", "two:dad,elder", az_a=-10, az_b=8, el_a=6, el_b=4, subj_b="dad"),
        raw={
            "cam": cam2([0.55, 1.85, 10.0], [0.85, 1.3, 2.1], 54,
                        [0.6, 1.82, 9.4], [0.85, 1.3, 2.1], 50),
            "tags": ["_scene"],
        },
    )

    # 38 — The whole town raised their lanterns and lit the way home
    sb.add_shot(
        "38", set_name="mine-road-night", cut=True, subject="group:hero,mira,dad,elder", shot="wide", fov=56,
        figs={
            "hero": {"at": [0.2, 0.0, 3.4], "facing": -5, "look": "cam"},
            "mira": {"at": [1.3, 0.0, 3.4], "facing": -3, "look": "cam"},
            "dad": {"at": [0.75, 0.0, 2.2], "facing": 0, "look": "cam"},
            "elder": {"at": [2.2, 0.0, 3.2], "facing": -5, "look": "cam"},
            "nb1": {"at": [2.95, 0.0, 2.7], "facing": 76, "look": "hero"},
            "nb2": {"at": [-0.9, 0.0, 2.6], "facing": -70, "look": "mira"},
            "nbm": {"at": [1.9, 0.0, 2.3], "facing": 57, "look": "hero"},
            "nb3": {"at": [-0.15, 0.0, 1.8], "facing": -12, "look": "hero"},
            "nb4": {"at": [3.55, 0.0, 3.2], "facing": 85, "look": "mira"},
        },
        acts={
            "hero": [
                {"kind": "expr", "f": "@raised", "expr": "happy"},
                {"kind": "present", "f": "@raised-4", "len": 24, "target": [0.23, 1.95, 3.75]},
                {"kind": "nod", "f": "@lit", "n": 2},
            ],
            "mira": [
                {"kind": "expr", "f": "@raised", "expr": "happy"},
                {"kind": "present", "f": "@raised+2", "len": 24, "target": [1.32, 1.95, 3.75]},
                {"kind": "nod", "f": "@lit+2", "n": 2},
            ],
            "dad": [
                {"kind": "expr", "f": "@raised+4", "expr": "happy"},
                {"kind": "present", "f": "@raised", "len": 24, "target": [0.75, 1.95, 2.55]},
                {"kind": "nod", "f": "@lit", "n": 1},
            ],
            "elder": [
                {"kind": "expr", "f": "@raised", "expr": "happy"},
                {"kind": "present", "f": "@raised+4", "len": 24, "target": [2.23, 1.95, 3.55]},
                {"kind": "nod", "f": "@lit", "n": 2},
            ],
            "nb1": [
                {"kind": "expr", "f": "@raised", "expr": "happy"},
                {"kind": "present", "f": "@raised+2", "len": 24, "target": [2.61, 1.95, 2.78]},
                {"kind": "nod", "f": "@lit+4", "n": 2},
            ],
            "nb2": [
                {"kind": "expr", "f": "@raised+4", "expr": "happy"},
                {"kind": "wave", "f": "@lit", "len": 22, "side": "r"},
                {"kind": "nod", "f": "@lit+4", "n": 1},
            ],
            "nbm": [
                {"kind": "expr", "f": "@lit", "expr": "happy"},
                {"kind": "present", "f": "@raised+6", "len": 24, "target": [1.61, 1.95, 2.49]},
                {"kind": "nod", "f": "@lit+2", "n": 1},
            ],
            "nb3": [
                {"kind": "expr", "f": "@raised+2", "expr": "happy"},
                {"kind": "present", "f": "@raised-2", "len": 24, "target": [-0.08, 1.95, 2.14]},
                {"kind": "nod", "f": "@lit+4", "n": 1},
            ],
            "nb4": [
                {"kind": "expr", "f": "@lit", "expr": "happy"},
                {"kind": "armsUp", "f": "@lit+2", "len": 24},
                {"kind": "nod", "f": "@lit+4", "n": 2},
            ],
        },
        props=[
            {"item": "fx:lantern", "heldBy": "hero"},
            {"item": "fx:lantern", "heldBy": "mira"},
            {"item": "fx:lantern", "heldBy": "dad"},
            {"item": "fx:lantern", "heldBy": "elder"},
            {"item": "fx:lantern", "heldBy": "nb1"},
            {"item": "fx:lantern", "heldBy": "nbm"},
            {"item": "fx:lantern", "heldBy": "nb3"},
        ],
        sub_shots=subs("wide", "two_shot", "group:hero,mira,dad,elder", az_a=-10, az_b=8, el_a=8, el_b=5, subj_b="hero"),
        raw={
            "cam": cam2([0.5, 2.0, 12.5], [0.7, 1.25, 2.6], 56,
                        [0.55, 1.98, 12.2], [0.7, 1.27, 2.6], 54),
            "tags": ["_scene"],
            "blockProps": [star_full(at=[1.35, 1.06, 3.62])],
            "bursts": [dust("@lit", [1.1, 1.5, 3.4], colors=WARM, n=22, speed=2.2)],
        },
    )

    # 39 — In this town, a lantern only burns for the truth
    sb.add_shot(
        "39", set_name="mine-road-night", cut=True, subject="two:hero,mira", shot="two_shot", fov=48,
        figs={
            "hero": {"at": [0.8, 0.0, 3.4], "facing": -5, "look": "cam"},
            "mira": {"at": [1.85, 0.0, 3.35], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "present", "f": "@lantern-4", "len": 24, "target": [0.95, 1.7, 3.78]},
                {"kind": "expr", "f": 4, "expr": "happy"},
                {"kind": "nod", "f": "@burns", "n": 2},
            ],
            "mira": [
                {"kind": "expr", "f": 4, "expr": "happy"},
                {"kind": "present", "f": "@burns+10", "len": 20, "target": [2.0, 1.65, 3.65]},
                {"kind": "nod", "f": "@truth-6", "n": 2},
            ],
        },
        props=[
            {"item": "fx:lantern", "heldBy": "hero"},
            {"item": "fx:lantern", "heldBy": "mira"},
        ],
        sub_shots=subs("two_shot", "medium", "two:hero,mira", az_a=-8, az_b=8, el_a=5, el_b=3),
        raw={
            "cam": cam2([0.9, 1.7, 9.8], [1.05, 1.35, 3.0], 48,
                        [0.95, 1.68, 9.2], [1.05, 1.35, 3.0], 44),
            "tags": ["_scene"],
            "blockProps": [star_full(at=[1.9, 1.06, 3.58])],
            "bursts": [dust("@burns", [1.35, 1.45, 3.65], colors=WARM, n=12, speed=1.4)],
        },
    )

    # 40 — My lantern stayed dark until I told the truth
    sb.add_shot(
        "40", set_name="mine-road-night", cut=True, subject="group:hero,mira,dad", shot="wide", fov=50,
        figs={
            "hero": {"at": [0.8, 0.0, 3.4], "facing": -5, "look": "cam"},
            "mira": {"at": [1.8, 0.0, 3.35], "facing": 0, "look": "cam"},
            "dad": {"at": [0.25, 0.0, 2.85], "facing": face([0.25, 0, 2.85], [0.8, 0, 3.4]), "look": "hero"},
            "elder": {"at": [2.85, 0.0, 2.95], "facing": 15, "look": "cam"},
            "nb1": {"at": [3.4, 0.0, 2.5], "facing": 71, "look": "hero"},
            "nb2": {"at": [-0.6, 0.0, 2.6], "facing": -60, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "talk", "f": 0, "len": 9999},
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "reach", "f": "@truth-8", "len": 20, "target": [1.05, 1.15, 3.62]},
                {"kind": "expr", "f": "@truth", "expr": "happy"},
            ],
            "mira": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "expr", "f": "@truth-4", "expr": "happy_tears"},
                {"kind": "nod", "f": "@truth-2", "n": 2},
            ],
            "dad": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "expr", "f": "@truth-4", "expr": "happy"},
                {"kind": "nod", "f": "@truth-2", "n": 2},
            ],
            "elder": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "expr", "f": "@truth-2", "expr": "happy"},
                {"kind": "nod", "f": "@truth-4", "n": 2},
            ],
            "nb1": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "expr", "f": "@truth-2", "expr": "happy"},
                {"kind": "nod", "f": "@truth-6", "n": 2},
            ],
            "nb2": [
                {"kind": "expr", "f": 4, "expr": "worried"},
                {"kind": "expr", "f": "@truth-2", "expr": "happy"},
                {"kind": "nod", "f": "@truth-8", "n": 2},
            ],
        },
        props=[
            {"item": "fx:lantern", "heldBy": "elder"},
            {"item": "fx:lantern", "heldBy": "nb1"},
            {"item": "fx:lantern", "heldBy": "nb2"},
        ],
        sub_shots=subs("wide", "two_shot", "group:hero,mira,dad", az_a=-10, az_b=8, el_a=6, el_b=4, subj_b="hero"),
        raw={
            "cam": cam2([0.9, 1.65, 9.0], [0.95, 1.25, 3.1], 50,
                        [0.92, 1.63, 8.6], [0.95, 1.27, 3.1], 48),
            "tags": ["_scene"],
            "blockProps": [
                lantern_path([
                    bkey(0, [1.05, 0.95, 3.62], hidden=False),
                    bkey("@truth", [1.05, 0.95, 3.62], hidden=True),
                    bkey("end", [1.05, 0.95, 3.62], hidden=True),
                ], lit=False),
                lantern_path([
                    bkey(0, [1.05, 0.95, 3.62], hidden=True),
                    bkey("@truth", [1.05, 0.95, 3.62], hidden=False),
                    bkey("end", [1.05, 0.95, 3.62], hidden=False),
                ], lit=True),
                star_full(at=[1.82, 1.06, 3.55]),
            ],
            "bursts": [
                dust("@truth-4", [1.05, 1.15, 3.62], colors=WARM, n=8, speed=1.0),
                dust("@truth", [1.05, 1.28, 3.62], colors=WARM, n=20, speed=2.2),
            ],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
