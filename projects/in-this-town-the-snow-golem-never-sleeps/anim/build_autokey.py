#!/usr/bin/env python3
"""Handcrafted 24-shot ShotBuilder choreography for `in-this-town-the-snow-golem-never-sleeps`.

The snow golem is a modular staged box-prop rig (the engine has no snow-golem actor):
body / pumpkin head / twig arms / bucket / cart / freezer are separate `raw.blockProps` so
he can walk, carry, ride, smile, thin out, pour himself into the well, melt and wake up.
One cue = one shot across three light variants of the same town:
  square-day    01-10  hot summer: the working golem, the ice cart, the dry well, the pour
  square-night  11-15  the town drinks, the kid carries him to the freezer and waits
  square-dawn   16-24  the frosted freezer, the coal eyes blink, the town gathers, cold room, sleep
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
SP = S["square-day"]

CAST = build_cast({
    "hero": "itt_kid",
    "dad": "itt_dad",
    "mayor": "villager_librarian",
    "neighbor-a": "villager_farmer",
    "neighbor-b": "villager_butcher",
    "neighbor-c": "villager_cleric",
    "neighbor-d": "villager_nitwit",
    "town-kid": "villager_kid",
})

D, N, DA = "square-day", "square-night", "square-dawn"

WELL = [-8.0, 0.0, 0.0]
FREEZER = [-10.0, 0.0, 4.75]       # just outside the open ice-house door (x=-10,z=4)
ICE = [-10.0, 0.0, 5.6]

DAY_L = {"hemi": 2.0, "hemiSky": "#fff4d6", "hemiGround": "#6b6a55", "sunI": 2.0,
         "sun": "#fff1d0", "sky": "#63a8ff", "fog": "#cfe6ff", "fogNear": 26, "fogFar": 96, "blockLight": 15}
NIGHT_L = {"hemi": 1.2, "hemiSky": "#9fb0e0", "hemiGround": "#26304a", "sunI": 0.4,
           "sun": "#c8d4ff", "sky": "#0e1526", "fog": "#18203a", "fogNear": 18, "fogFar": 68, "blockLight": 14}
DAWN_L = {"hemi": 1.85, "hemiSky": "#fff0cc", "hemiGround": "#6b5a44", "sunI": 1.6,
          "sun": "#ffd08a", "sky": "#ffbe7a", "fog": "#f5d9bd", "fogNear": 24, "fogFar": 94, "blockLight": 15}


# --------------------------------------------------------------------------- tiny direction helpers
def face(a, b):
    return round(-math.degrees(math.atan2(b[0] - a[0], b[2] - a[2])), 1)


def vf(actor, cam, target, max_az=78.0):
    """Actor yaw: mostly toward the camera (front 3/4) while looking at `target`."""
    th_cam = math.degrees(math.atan2(cam[0] - actor[0], cam[2] - actor[2]))
    if target == "cam":
        return round(((-th_cam) + 180) % 360 - 180, 1)
    th_look = math.degrees(math.atan2(target[0] - actor[0], target[2] - actor[2]))
    delta = (th_look - th_cam + 180.0) % 360.0 - 180.0
    az = max(-max_az, min(max_az, -delta))
    facing = -th_cam + az
    return round((facing + 180.0) % 360.0 - 180.0, 1)


def ck(f, pos, look, fov, ease="inOut"):
    return {"f": f, "pos": [round(float(v), 3) for v in pos],
            "look": [round(float(v), 3) for v in look], "fov": float(fov), "ease": ease}


def cam2(p0, l0, fov0, p1, l1, fov1):
    return [ck(0, p0, l0, fov0, "linear"), ck("end", p1, l1, fov1, "linear")]


def see_id(fid, a=0, b=999, min_h=None):
    d = {"id": fid, "f": [a, b]}
    if min_h is not None:
        d["min"] = min_h
    return d


def see_pt(at, name, a=0, b=999):
    return {"at": [round(float(v), 3) for v in at], "name": name, "f": [a, b]}


def fig(at, cam, look, facing=None, **kw):
    d = {"at": [round(float(v), 3) for v in at],
         "facing": vf(at, cam, look) if facing is None else facing,
         "look": look}
    d.update(kw)
    return d


def act(kind, f=0, **kw):
    d = {"kind": kind, "f": f}
    d.update(kw)
    return d


def burst(f, at, colors, n=10, speed=0.9, size=0.09):
    return {"f": f, "at": [round(float(v), 3) for v in at], "colors": list(colors),
            "n": int(n), "speed": float(speed), "size": float(size)}


# --------------------------------------------------------------------------- block props
def bx(size, off, tex=None, **kw):
    d = {"size": [round(float(v), 3) for v in size], "off": [round(float(v), 3) for v in off]}
    if tex is not None:
        d["tex"] = tex
    d.update(kw)
    return d


def pk(f, at, facing=0.0, hidden=None, rot=None, ease=None):
    d = {"f": f, "at": [round(float(v), 3) for v in at], "facing": round(float(facing), 1)}
    if hidden is not None:
        d["hidden"] = bool(hidden)
    if rot is not None:
        d["rot"] = [round(float(v), 2) for v in rot]
    if ease is not None:
        d["ease"] = ease
    return d


def prop(boxes, keys, tags=(), shadow=True):
    return {"path": list(keys), "boxes": boxes, "shadow": bool(shadow), "tags": list(tags)}


PUMPKIN = {"front": "block/carved_pumpkin", "side": "block/pumpkin_side",
           "top": "block/pumpkin_top", "bottom": "block/pumpkin_top"}


def gp(base, yaw, lx, ly, lz, s=1.0):
    """Local golem offset -> world point (facing convention: 0=+Z, -90=+X)."""
    th = math.radians(yaw)
    dx = s * (math.cos(th) * lx - math.sin(th) * lz)
    dz = s * (math.sin(th) * lx + math.cos(th) * lz)
    return [round(base[0] + dx, 3), round(base[1] + s * ly, 3), round(base[2] + dz, 3)]


def body_boxes(s=1.0):
    return [
        bx([0.92 * s, 0.66 * s, 0.92 * s], [0, 0, 0], "block/snow"),
        bx([0.76 * s, 0.55 * s, 0.76 * s], [0, 0.60 * s, 0], "block/snow"),
        bx([0.60 * s, 0.42 * s, 0.60 * s], [0, 1.12 * s, 0], "block/snow"),
        bx([0.68 * s, 0.10 * s, 0.68 * s], [0, 1.49 * s, 0], "block/white_wool", color="#c0392b"),
        bx([0.10 * s, 0.30 * s, 0.08 * s], [0.20 * s, 1.20 * s, 0.30 * s], "block/white_wool", color="#c0392b"),
        bx([0.10 * s, 0.10 * s, 0.05 * s], [0, 0.98 * s, 0.33 * s], color="#1c1c1c"),
        bx([0.09 * s, 0.09 * s, 0.05 * s], [0, 0.82 * s, 0.38 * s], color="#1c1c1c"),
        bx([0.08 * s, 0.08 * s, 0.05 * s], [0, 0.66 * s, 0.42 * s], color="#1c1c1c"),
    ]


def head_boxes(s=1.0, eyes=True):
    b = [
        bx([0.64 * s, 0.58 * s, 0.64 * s], [0, 0, 0], faces=PUMPKIN),
        bx([0.09 * s, 0.09 * s, 0.22 * s], [0, 0.24 * s, 0.34 * s], color="#e07a1f"),
    ]
    if eyes:
        b += [bx([0.11 * s, 0.11 * s, 0.05 * s], [0.14 * s, 0.33 * s, 0.32 * s], color="#161616"),
              bx([0.11 * s, 0.11 * s, 0.05 * s], [-0.14 * s, 0.33 * s, 0.32 * s], color="#161616")]
    return b


def arm_boxes(side=1, s=1.0, thin=False):
    th = 0.035 if thin else 0.07
    w = 0.34 if thin else 0.56
    b = [
        bx([w * s, th * s, th * s], [side * (w * 0.5 + 0.04) * s, 0, 0], color="#6b4a2a"),
        bx([0.18 * s, th * 0.85 * s, th * 0.85 * s], [side * (w + 0.08) * s, 0.07 * s, 0.05 * s], color="#6b4a2a"),
    ]
    return b


def rig_parts(base, yaw, s=1.0, *, body_rows=None, head_rows=None, arm_r_rows=None, arm_l_rows=None,
              thin=False, eyes=True, tags=("golem", "snow"), skip=()):
    """Build the golem rig. Each *_rows = [(f, world_at, hidden?, rot?)] ; defaults = static at base."""
    def nat(lx, ly, lz):
        return gp(base, yaw, lx, ly, lz, s)

    def rows2keys(rows, facing):
        out = []
        for i, r in enumerate(rows):
            fr, at_ = r[0], r[1]
            hid = r[2] if len(r) > 2 else None
            rot = r[3] if len(r) > 3 else None
            out.append(pk(fr, at_, facing=facing, hidden=hid, rot=rot, ease="inOut" if i else None))
        return out

    body_rows = body_rows or [(0, base)]
    head_rows = head_rows or [(0, nat(0, 1.56, 0))]
    arm_r_rows = arm_r_rows or [(0, nat(0.38, 1.24, 0))]
    arm_l_rows = arm_l_rows or [(0, nat(-0.38, 1.24, 0))]
    out = []
    if "body" not in skip:
        out.append(prop(body_boxes(s), rows2keys(body_rows, yaw), tags=tags))
    if "head" not in skip:
        out.append(prop(head_boxes(s, eyes=eyes), rows2keys(head_rows, yaw), tags=tags))
    if "arm_r" not in skip:
        out.append(prop(arm_boxes(1, s, thin=thin), rows2keys(arm_r_rows, yaw), tags=tags))
    if "arm_l" not in skip:
        out.append(prop(arm_boxes(-1, s, thin=thin), rows2keys(arm_l_rows, yaw), tags=tags))
    return out


PUDDLE_BOXES = [bx([0.9, 0.06, 0.9], [0, 0, 0], "block/snow"),
                bx([0.5, 0.05, 0.5], [0.2, 0, 0.3], "block/snow")]
PUDDLE_BIG = [bx([1.5, 0.06, 1.3], [0, 0, 0], "block/snow"),
              bx([0.8, 0.05, 0.7], [0.3, 0, 0.35], "block/snow"),
              bx([0.45, 0.05, 0.45], [-0.35, 0, -0.3], "block/snow")]
PUDDLE_WATER = [bx([0.85, 0.05, 0.85], [0, 0, 0], color="#8fd4ff"),
                bx([0.45, 0.04, 0.45], [0.22, 0, 0.28], color="#bfe6ff")]


def bucket_boxes(water=True):
    b = [bx([0.30, 0.28, 0.30], [0, 0, 0], color="#8f9aa8"),
         bx([0.34, 0.05, 0.34], [0, 0.28, 0], color="#6f7a88"),
         bx([0.05, 0.18, 0.05], [0, 0.33, 0], color="#6f7a88")]
    if water:
        b.append(bx([0.28, 0.04, 0.28], [0, 0.29, 0], color="#5fb8ff"))
    return b


def cart_boxes(scale=1.0, canopy=True):
    s = scale
    b = [
        bx([1.22 * s, 0.10 * s, 0.80 * s], [0, 0.24 * s, 0], "block/oak_planks"),
        bx([1.22 * s, 0.26 * s, 0.08 * s], [0, 0.30 * s, 0.40 * s], "block/oak_planks"),
        bx([1.22 * s, 0.26 * s, 0.08 * s], [0, 0.30 * s, -0.40 * s], "block/oak_planks"),
        bx([0.12 * s, 0.24 * s, 0.12 * s], [0.50 * s, 0.0, 0.30 * s], color="#5b3a22"),
        bx([0.12 * s, 0.24 * s, 0.12 * s], [-0.50 * s, 0.0, 0.30 * s], color="#5b3a22"),
        bx([0.12 * s, 0.24 * s, 0.12 * s], [0.50 * s, 0.0, -0.30 * s], color="#5b3a22"),
        bx([0.12 * s, 0.24 * s, 0.12 * s], [-0.50 * s, 0.0, -0.30 * s], color="#5b3a22"),
        # ice packed in the bed
        bx([0.42 * s, 0.34 * s, 0.50 * s], [-0.34 * s, 0.30 * s, 0], color="#bfe8ff"),
        bx([0.42 * s, 0.34 * s, 0.50 * s], [0.34 * s, 0.30 * s, 0], color="#a9dcff"),
        bx([0.28 * s, 0.22 * s, 0.34 * s], [0.0, 0.30 * s, 0.16 * s], color="#d8f2ff"),
    ]
    if canopy:
        b += [
            bx([0.07 * s, 1.50 * s, 0.07 * s], [0.55 * s, 0.30 * s, 0.36 * s], "block/oak_planks"),
            bx([0.07 * s, 1.50 * s, 0.07 * s], [-0.55 * s, 0.30 * s, 0.36 * s], "block/oak_planks"),
            bx([0.07 * s, 1.50 * s, 0.07 * s], [0.55 * s, 0.30 * s, -0.36 * s], "block/oak_planks"),
            bx([0.07 * s, 1.50 * s, 0.07 * s], [-0.55 * s, 0.30 * s, -0.36 * s], "block/oak_planks"),
            bx([1.36 * s, 0.10 * s, 0.98 * s], [0, 1.78 * s, 0], "block/white_wool", color="#4f9fe0"),
            bx([1.10 * s, 0.10 * s, 0.70 * s], [0, 1.88 * s, 0], "block/white_wool", color="#d6efff"),
            bx([0.40 * s, 0.10 * s, 0.40 * s], [0, 1.96 * s, 0], color="#e9f7ff"),
        ]
    return b


def freezer_boxes():
    return [
        bx([0.98, 0.72, 0.78], [0, 0, 0], color="#cfeaff"),
        bx([0.90, 0.10, 0.70], [0, 0.06, 0], "block/white_wool", color="#bfe4fb"),
        bx([0.84, 0.06, 0.64], [0, 0.72, 0], color="#eefaff"),
        bx([0.10, 0.08, 0.06], [0.36, 0.44, 0.40], color="#6f8ea8"),
        bx([0.10, 0.08, 0.06], [-0.36, 0.44, 0.40], color="#6f8ea8"),
    ]


def freezer_lid():
    return [
        bx([1.02, 0.10, 0.82], [0, 0, 0], color="#e2f5ff"),
        bx([0.16, 0.16, 0.08], [0, 0.10, 0.38], "block/white_wool", color="#d0e6f5"),
    ]


def ice_stack(at, h=1.2, w=1.4, d=0.8):
    """Packed mountain-ice blocks for the ice-kid's yard."""
    s = at
    b = [
        bx([w, 0.55, d], [0, 0, 0], color="#b9e4ff"),
        bx([w * 0.72, 0.55, d * 0.8], [-0.12, 0.55, 0.02], color="#cdeeff"),
        bx([w * 0.4, 0.35, d * 0.6], [0.2, 1.10, 0.0], color="#e6f8ff"),
        bx([0.28, 0.28, 0.2], [-0.4, 0.92, 0.28], color="#eaf9ff"),
    ]
    return prop(b, [pk(0, s, 0)], tags=["ice"])


def make_cart(at, facing=0.0, scale=1.0):
    return prop(cart_boxes(scale), [pk(0, at, facing)], tags=["cart"])


def worldmark(at, text, color="#ffd84d", scale=1.0, frm=0, dur=None):
    d = {"at": [round(float(v), 3) for v in at], "text": text, "color": color,
         "scale": float(scale), "from": frm}
    if dur is not None:
        d["to"] = frm + dur
    return d


def build_autokey(proj_dir: Path) -> None:
    sb = ShotBuilder("in-this-town", cast=CAST, slug=proj_dir.name)
    # 24 shots, one hard cut per narration cue: the topic default (maxCuts=3) budgets continuous
    # camera moves inside a location, not a cut per beat, so raise it before the first shot is added.
    sb.cfg = {**sb.cfg, "maxCuts": 40}

    # =====================================================================
    # ACT I - HOT SUMMER DAY: THE WORKING GOLEM (01-07)
    # =====================================================================
    # 01 HOOK: frame 0 golem hauling the bucket in blazing sun -> drip/drip/melt push-in.
    p0, p1, p2 = [-3.0, 0.0, 4.6], [-1.8, 0.0, 4.48], [-1.1, 0.0, 4.42]
    yaw = -90.0
    s = 0.95
    cam0 = [1.11, 1.82, 10.34]
    kid1 = [0.7, 0.0, 6.35]
    g1_see = [-2.3, 1.05, 4.5]
    sb.add_shot(
        "01", set_name=D, cut=True, subject="hero", shot="wide", fit=False,
        card="HOOK: summer sun, snow golem hauls the water bucket and drips into a growing puddle",
        figs={
            "hero": {"at": kid1, "facing": vf(kid1, cam0, [-2.2, 0.9, 4.4]), "look": [-2.2, 0.9, 4.4]},
        },
        acts={
            "hero": [act("wipeBrow", "@summer", len=22), act("point", "@melts", target=[-2.0, 0.9, 4.5], len=16),
                     act("expr", "@melts", expr="worried")],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero", "montage"],
            "blockProps": [
                *rig_parts(p0, yaw, s,
                           body_rows=[(0, p0), ("@melts", p1), ("end", p2)],
                           head_rows=[(0, gp(p0, yaw, 0, 1.50, 0, s)),
                                      ("@melts", gp(p1, yaw, 0, 1.42, 0, s), None, [16, 0, 8]),
                                      ("end", gp(p2, yaw, 0, 1.46, 0, s), None, [10, 0, 6])],
                           arm_r_rows=[(0, gp(p0, yaw, 0.38, 1.24, 0, s), None, [0, 0, 18]),
                                       (48, gp(p1, yaw, 0.38, 1.24, 0, s), None, [0, 0, -16]),
                                       ("end", gp(p2, yaw, 0.38, 1.24, 0, s), None, [0, 0, 12])],
                           arm_l_rows=[(0, gp(p0, yaw, -0.38, 1.24, 0, s), None, [0, 0, -18]),
                                       (48, gp(p1, yaw, -0.38, 1.24, 0, s), None, [0, 0, 16]),
                                       ("end", gp(p2, yaw, -0.38, 1.24, 0, s), None, [0, 0, -10])]),
                prop(bucket_boxes(), [pk(0, [-2.42, 0.36, 4.55], yaw), pk("@melts", [-1.28, 0.38, 4.48], yaw),
                                      pk("end", [-0.52, 0.36, 4.42], yaw)], tags=["bucket"]),
                prop(PUDDLE_BOXES, [pk(0, [-2.95, 0.0, 4.78], 0)], tags=["golem", "puddle"]),
                prop(PUDDLE_BIG, [pk(0, [-2.6, 0.0, 4.72], 0, hidden=True),
                                  pk("@melts", [-2.6, 0.0, 4.72], 0, hidden=False)], tags=["golem", "puddle"]),
                prop(PUDDLE_WATER, [pk(0, [-1.7, 0.0, 4.86], 0, hidden=True),
                                    pk("@melts", [-1.7, 0.0, 4.86], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@melts", [-1.85, 1.05, 4.7], ["#bfe6ff", "#e8f6ff", "#8fd4ff"], 14, 1.0, 0.09),
                burst("@every", [-1.4, 0.95, 4.6], ["#bfe6ff", "#ffffff"], 10, 0.8, 0.07),
            ],
        },
        # 01 is 3.3 s on one action, so it ships as TWO real setups rather than one locked hold:
        # a wide that establishes the golem working in the blazing sun, then a hard cut to a tighter
        # three-quarter from the other side as the drip lands and the puddle spreads. (A raw `cam`
        # list would swallow sub_shots, so the director frames both.)
        sub_shots=[
            {"shot": "wide", "subject": "hero", "start": 0, "end": "@melts",
             "azimuth": -26, "azimuthTo": -20, "elevation": 9, "fov": 55, "blend": 0, "headroom": 0.26},
            {"shot": "three_quarter", "move": "cut", "subject": "hero", "start": "@melts", "end": "end",
             "azimuth": 30, "azimuthTo": 24, "elevation": 6, "fov": 48, "headroom": 0.22},
        ],
        compose={"see": [see_id("hero"), see_pt(g1_see, "golem")], "open": True},
    )

    # 02: he carries water to the square - drip, drip, drip (side tracking + three puddles).
    cam0 = [-2.2, 1.7, 8.4]
    g2a, g2b, g2c, g2d = [-5.2, 0.0, 4.3], [-2.6, 0.0, 4.3], [-1.7, 0.0, 4.3], [-0.5, 0.0, 4.3]
    g2e = [1.0, 0.0, 4.3]
    yaw = -90.0
    s = 0.95
    sb.add_shot(
        "02", set_name=D, cut=True, subject="hero", shot="three_quarter", fit=False,
        card="the golem trundles east with the bucket; at each DRIP a puddle pops behind him",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": [-3.4, 0.0, 5.5], "facing": -90, "look": [-5.0, 1.0, 4.3]},
                    {"f": "@water", "at": [-2.2, 0.0, 5.55], "facing": -90, "look": [-4.0, 1.0, 4.3]},
                    {"f": "@square", "at": [0.4, 0.0, 5.55], "facing": -90, "look": [-0.4, 1.0, 4.3]},
                    {"f": "end", "at": [1.5, 0.0, 5.55], "facing": -90, "look": [1.0, 1.0, 4.3]},
                ],
            },
        },
        acts={
            "hero": [act("headDrop", "@water", len=18), act("headShake", "@drip", len=16),
                     act("expr", "@drip", expr="worried"), act("headDrop", "end", len=14)],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(g2a, yaw, s,
                           body_rows=[(0, g2a), (30, g2b), (42, g2c), (50, g2d), ("end", g2e)],
                           head_rows=[(0, gp(g2a, yaw, 0, 1.50, 0, s)),
                                      (30, gp(g2b, yaw, 0, 1.50, 0, s), None, [0, 0, 5]),
                                      (42, gp(g2c, yaw, 0, 1.52, 0, s), None, [0, 0, -4]),
                                      (50, gp(g2d, yaw, 0, 1.50, 0, s), None, [0, 0, 5]),
                                      ("end", gp(g2e, yaw, 0, 1.50, 0, s))],
                           arm_r_rows=[(0, gp(g2a, yaw, 0.38, 1.24, 0, s), None, [0, 0, 15]),
                                       (30, gp(g2b, yaw, 0.38, 1.24, 0, s), None, [0, 0, -14]),
                                       (50, gp(g2d, yaw, 0.38, 1.24, 0, s), None, [0, 0, 16]),
                                       ("end", gp(g2e, yaw, 0.38, 1.24, 0, s), None, [0, 0, -8])],
                           arm_l_rows=[(0, gp(g2a, yaw, -0.38, 1.24, 0, s), None, [0, 0, -15]),
                                       (30, gp(g2b, yaw, -0.38, 1.24, 0, s), None, [0, 0, 14]),
                                       (50, gp(g2d, yaw, -0.38, 1.24, 0, s), None, [0, 0, -16]),
                                       ("end", gp(g2e, yaw, -0.38, 1.24, 0, s), None, [0, 0, 8])]),
                prop(bucket_boxes(), [pk(0, [-4.6, 0.36, 4.25], yaw), pk(30, [-2.0, 0.36, 4.25], yaw),
                                      pk(42, [-1.1, 0.34, 4.25], yaw), pk(50, [-0.4, 0.36, 4.25], yaw),
                                      pk("end", [1.6, 0.36, 4.25], yaw)], tags=["bucket"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-2.0, 0.0, 4.78], 0, hidden=True),
                                        pk(42, [-2.0, 0.0, 4.78], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-1.25, 0.0, 4.8], 0, hidden=True),
                                        pk(50, [-1.25, 0.0, 4.8], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-0.55, 0.0, 4.82], 0, hidden=True),
                                        pk(57, [-0.55, 0.0, 4.82], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst(42, [-1.75, 0.75, 4.42], ["#8fd4ff", "#bfe6ff", "#ffffff"], 9, 0.8, 0.07),
                burst(50, [-1.0, 0.75, 4.42], ["#8fd4ff", "#bfe6ff", "#ffffff"], 9, 0.8, 0.07),
                burst(57, [-0.35, 0.75, 4.42], ["#8fd4ff", "#bfe6ff", "#ffffff"], 9, 0.8, 0.07),
            ],
            "cam": [
                ck(0, cam0, [-5.2, 1.0, 4.2], 58, "linear"),
                ck("@water", [-0.7, 1.5, 7.8], [-3.4, 1.0, 4.2], 54, "linear"),
                ck("@square", [1.6, 1.36, 7.5], [-0.6, 1.0, 4.2], 52, "linear"),
                ck("end", [3.2, 1.32, 7.3], [0.9, 1.0, 4.2], 50, "linear"),
            ],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-4.6, 1.0, 4.3], "golem_west", 0, 34),
                         see_pt([-0.4, 1.0, 4.3], "golem_east", 35, 999)], "open": True},
    )

    # 03: nobody thanks him - the farmer rips the bucket away and walks off.
    cam0 = [-0.2, 1.75, 7.8]
    kid3 = [-2.1, 0.0, 5.15]
    farm0, farm1 = [-2.6, 0.0, 4.0], [-1.6, 0.0, 4.05]
    golem3 = [-3.05, 0.0, 4.0]
    yaw3 = -55.0
    s = 0.95
    sb.add_shot(
        "03", set_name=D, cut=True, subject="two:hero,neighbor-a", shot="medium", fit=False,
        card="the farmer grabs the bucket and strides off with it; the kid crosses his arms, hurt",
        props=[{"id": "farmer-bucket", "item": "bucket", "heldBy": "neighbor-a"}],
        figs={
            "hero": {"at": kid3, "facing": vf(kid3, cam0, [-1.2, 1.0, 3.9]), "look": [-1.2, 1.0, 3.9]},
            "neighbor-a": {
                "keys": [
                    {"f": 0, "at": farm0, "facing": vf(farm0, cam0, [-2.2, 0.85, 4.05]), "look": [-2.2, 0.85, 4.05]},
                    {"f": "@They", "at": farm0, "facing": vf(farm0, cam0, [-2.2, 0.85, 4.05]), "look": [-2.2, 0.85, 4.05]},
                    {"f": "@take", "at": farm0, "facing": 30},
                    {"f": "@bucket", "at": [-2.1, 0.0, 4.02], "facing": 10, "gait": "run"},
                    {"f": "end", "at": farm1, "facing": 10, "gait": "run"},
                ],
            },
        },
        acts={
            "hero": [act("armsCrossed", 0, len=40), act("headShake", "@thanks", len=18),
                     act("headDrop", "@just", len=22), act("expr", "@take", expr="sad")],
            "neighbor-a": [act("reach", "@They", target=[-2.2, 0.85, 4.05], len=14),
                           act("lift", "@take", len=14)],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero"],
            "held": {"neighbor-a": [{"f": 0, "item": None}, {"f": 41, "item": "farmer-bucket"}]},
            "blockProps": [
                *rig_parts(golem3, yaw3, s,
                           head_rows=[(0, gp(golem3, yaw3, 0, 1.50, 0, s)),
                                      ("@thanks", gp(golem3, yaw3, 0, 1.44, 0, s), None, [10, 0, -6]),
                                      ("end", gp(golem3, yaw3, 0, 1.46, 0, s), None, [8, 0, -6])],
                           arm_r_rows=[(0, gp(golem3, yaw3, 0.38, 1.24, 0, s), None, [0, 0, 20]),
                                       ("@take", gp(golem3, yaw3, 0.38, 1.22, 0, s), None, [0, 0, -25]),
                                       ("end", gp(golem3, yaw3, 0.38, 1.18, 0, s), None, [0, 0, -48])],
                           arm_l_rows=[(0, gp(golem3, yaw3, -0.38, 1.24, 0, s))]),
                prop(bucket_boxes(), [pk(0, [-2.28, 0.74, 4.08], yaw3), pk("@They", [-2.12, 0.72, 4.05], yaw3),
                                      pk("@take", [-2.05, 0.5, 4.02], yaw3, hidden=True)], tags=["bucket"]),
            ],
            "cam": [
                ck(0, cam0, [-1.9, 1.02, 4.4], 66, "linear"),
                ck("@thanks", [0.0, 1.7, 7.8], [-1.75, 1.0, 4.35], 62),
                ck("@just", [0.1, 1.66, 7.75], [-1.78, 0.99, 4.33], 62),
                ck("end", [0.15, 1.62, 7.7], [-1.8, 0.98, 4.32], 61),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-2.7, 1.05, 4.0], "golem"),
                         see_id("neighbor-a", 0, 46)], "open": True},
    )

    # 04: "I'm the ice kid. My family cuts ice from the mountain." - ice yard by the ice house.
    cam0 = [-7.20, 1.70, 11.50]
    kid4 = [-7.9, 0.0, 6.5]
    dad4 = [-11.4, 0.0, 6.0]
    stack4 = [-10.4, 0.0, 5.3]
    dad4_f = face(dad4, stack4)
    sb.add_shot(
        "04", set_name=D, cut=True, subject="two:hero,dad", shot="three_quarter", fit=False,
        props=[{"id": "kid-pick", "item": "iron_pickaxe", "heldBy": "hero"},
               {"id": "dad-pick", "item": "iron_pickaxe", "heldBy": "dad"}],
        card="ice kid proudly shows the pickaxe; dad chips packed mountain ice beside the ice house",
        figs={
            "hero": {"at": kid4, "facing": vf(kid4, cam0, stack4), "look": stack4},
            "dad": {"at": dad4, "facing": dad4_f, "look": stack4},
        },
        acts={
            "hero": [act("wave", "@ice", side="r", len=16), act("point", "@family", target=[-10.4, 0.9, 5.3], len=18),
                     act("lift", "@mountain", len=18), act("expr", "@kid", expr="happy")],
            "dad": [act("mine", "@cuts", target=[-10.4, 0.9, 5.3], len=14),
                    act("mine", "@ice", target=[-10.4, 0.9, 5.3], len=14),
                    act("mine", "@mountain", target=[-10.4, 1.0, 5.3], len=14),
                    act("expr", 0, expr="happy")],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero"],
            "blockProps": [ice_stack(stack4)],
            "bursts": [
                burst("@cuts", [-10.1, 1.05, 5.45], ["#d8f2ff", "#ffffff", "#a9dcff"], 12, 1.0, 0.08),
                burst("@ice", [-9.95, 1.15, 5.4], ["#d8f2ff", "#ffffff", "#bfe8ff"], 10, 0.9, 0.07),
                burst("@mountain", [-10.0, 1.2, 5.4], ["#d8f2ff", "#ffffff"], 10, 0.9, 0.07),
            ],
            "cam": [
                ck(0, [-7.20, 1.70, 11.50], [-9.65, 1.05, 6.25], 62, "linear"),
                ck("@family", [-7.20, 1.70, 11.50], [-9.65, 1.05, 6.25], 62),
                ck("@mountain", [-7.20, 1.70, 11.50], [-9.65, 1.05, 6.25], 62),
                ck("end", [-7.20, 1.70, 11.50], [-9.65, 1.05, 6.25], 62),
            ],
        },
        compose={"see": [see_id("hero"), see_id("dad"), see_pt([-10.4, 0.9, 5.3], "ice_stack")], "open": True},
    )

    # 05: "So I built him a shaded cart, packed with ice." - hammering the cart, reveal.
    cam0 = [-1.2, 1.72, 7.0]
    kid5 = [-5.7, 0.0, 5.35]
    cart5 = [-7.5, 0.0, 4.3]
    golem5 = [-8.9, 0.0, 5.3]
    yaw5 = face(golem5, cart5)
    sb.add_shot(
        "05", set_name=D, cut=True, subject="hero", shot="medium", fit=False,
        props=[{"id": "ice-hammer", "item": "fx:hammer", "heldBy": "hero"}],
        card="the ice kid hammers the shaded canopy cart packed with ice; the golem inspects his new ride",
        figs={
            "hero": {"at": kid5, "facing": vf(kid5, cam0, cart5), "look": cart5},
            "dad": {"at": [-9.6, 0.0, 6.7], "facing": vf([-9.6, 0.0, 6.7], cam0, cart5), "look": cart5},
        },
        acts={
            "hero": [act("tap", "@built", len=18), act("place", "@cart", target=[-7.5, 1.0, 4.3], len=18),
                     act("nod", "@cart", len=12),
                     act("armsUp", "@ice", len=18), act("expr", "@ice", expr="excited")],
            "dad": [act("nod", "@cart", len=12), act("expr", "@ice", expr="happy")],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero"],
            "blockProps": [
                prop(cart_boxes(1.0), [pk(0, cart5, face(cart5, kid5))], tags=["cart"]),
                *rig_parts(golem5, yaw5, 0.82,
                           body_rows=[(0, golem5), ("@ice", [golem5[0], 0.04, golem5[2]]), ("end", [golem5[0], 0.0, golem5[2]])],
                           head_rows=[(0, gp(golem5, yaw5, 0, 1.50, 0, 0.82)),
                                      ("@cart", gp(golem5, yaw5, 0, 1.50, 0, 0.82), None, [8, 0, 0]),
                                      ("end", gp(golem5, yaw5, 0, 1.50, 0, 0.82), None, [12, 0, 6])]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-9.5, 0.0, 5.85], 0)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@cart", [-7.5, 1.25, 4.45], ["#ffffff", "#bfe8ff", "#ffd84d"], 10, 0.9, 0.07),
                burst("@ice", [-7.5, 1.45, 4.4], ["#d8f2ff", "#ffffff", "#bfe8ff"], 14, 1.1, 0.08),
            ],
            "cam": [
                ck(0, cam0, [-7.6, 0.95, 5.45], 56, "linear"),
                ck("@built", [-1.2, 1.72, 7.0], [-7.6, 0.95, 5.45], 56),
                ck("@cart", [-1.5, 1.64, 6.9], [-7.6, 0.95, 5.3], 55),
                ck("end", [-1.75, 1.56, 6.85], [-7.62, 0.95, 5.15], 55),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-7.5, 1.0, 4.3], "cart")], "open": True},
    )

    # 06: "He rode it all day. He barely melted at all." - cart rolls east, kid trots alongside.
    cam0 = [-6.0, 1.85, 13.0]
    cart_keys = [(0, [-5.6, 0.0, 4.4]), (12, [-4.2, 0.0, 4.4]), (22, [-2.4, 0.0, 4.4]),
                 (44, [-0.4, 0.0, 4.4]), ("end", [3.2, 0.0, 4.4])]
    yaw = -90.0
    s = 0.62
    sb.add_shot(
        "06", set_name=D, cut=True, subject="hero", shot="wide", fit=False,
        card="travel: the shaded ice cart rolls east across the plaza; the golem rides cool inside",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": [-5.4, 0.0, 5.55], "facing": -90, "look": [-5.0, 1.0, 4.4]},
                    {"f": 22, "at": [-2.2, 0.0, 5.55], "facing": -90, "look": [-2.0, 1.0, 4.4]},
                    {"f": 46, "at": [0.0, 0.0, 5.55], "facing": -90, "look": [0.4, 1.0, 4.4]},
                    {"f": "end", "at": [3.4, 0.0, 5.55], "facing": -90, "look": [3.0, 1.0, 4.4]},
                ],
            },
            "neighbor-a": {"at": [-0.8, 0.0, 2.65], "facing": vf([-0.8, 0.0, 2.65], cam0, [-1.0, 1.0, 4.4]),
                           "look": [-1.0, 1.0, 4.4]},
            "town-kid": {"at": [1.4, 0.0, 2.7], "facing": vf([1.4, 0.0, 2.7], cam0, [0.6, 1.0, 4.4]),
                         "look": [0.6, 1.0, 4.4]},
        },
        acts={
            "hero": [act("wave", "@rode", len=16), act("bounce", "@barely", len=16),
                     act("expr", "@barely", expr="happy")],
            "neighbor-a": [act("wave", 0, len=40), act("nod", "@day", len=14), act("expr", 0, expr="happy")],
            "town-kid": [act("bounce", 4, len=40, n=2, every=12, hop=0.12), act("expr", 4, expr="excited")],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero", "montage"],
            "blockProps": [
                prop(cart_boxes(1.0), [pk(f, at, yaw) for f, at in cart_keys], tags=["cart"]),
                *rig_parts([-5.6, 0.18, 4.4], yaw, s,
                           body_rows=[(f, [at[0], 0.18, at[2]]) for f, at in cart_keys],
                           head_rows=[(f, gp([at[0], 0.18, at[2]], yaw, 0, 1.50, 0, s),
                                       None, [0, 0, 5] if f in (22, 44) else None) for f, at in cart_keys],
                           arm_r_rows=[(0, gp([-5.6, 0.18, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, 25]),
                                       (22, gp([-2.4, 0.18, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, -18]),
                                       ("end", gp([3.2, 0.18, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, 22])],
                           arm_l_rows=[(0, gp([-5.6, 0.18, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, -25]),
                                       (22, gp([-2.4, 0.18, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, 18]),
                                       ("end", gp([3.2, 0.18, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, -22])]),
            ],
            "bursts": [
                burst("@barely", [-0.6, 1.15, 4.45], ["#d8f2ff", "#ffffff"], 8, 0.7, 0.06),
            ],
            "cam": [
                ck(0, cam0, [-0.9, 0.9, 3.75], 84, "linear"),
                ck("@rode", [-6.0, 1.85, 13.0], [-0.9, 0.9, 3.75], 84, "linear"),
                ck("@day", [-6.1, 1.8, 12.95], [0.2, 0.9, 3.7], 84, "linear"),
                ck("end", [-6.2, 1.75, 12.9], [1.3, 0.9, 3.65], 83, "linear"),
            ],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-4.6, 1.15, 4.4], "golem_a", 0, 26),
                         see_pt([0.4, 1.15, 4.4], "golem_b", 27, 52),
                         see_pt([2.1, 1.15, 4.4], "golem_c", 53, 999)], "open": True},
    )

    # 07: "He even smiled. Well, his pumpkin did." - close-up pumpkin grin + kid thumbs up.
    cam0 = [-3.85, 1.52, 9.95]
    golem7 = [-6.2, 0.0, 4.85]
    yaw7 = 28.0
    s = 0.95
    kid7 = [-4.65, 0.0, 5.95]
    sb.add_shot(
        "07", set_name=D, cut=True, subject="hero", shot="closeup", fit=False,
        card="close-up: the golem's carved pumpkin head lifts into a grin; the ice kid grins and thumbs up",
        figs={
            "hero": {"at": kid7, "facing": vf(kid7, cam0, [-6.1, 1.4, 4.9]), "look": [-6.1, 1.4, 4.9]},
        },
        acts={
            "hero": [act("thumbsUp", "@smiled", len=16), act("nod", "@Well", len=12),
                     act("expr", "@pumpkin", expr="happy")],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero"],
            "blockProps": [
                prop(cart_boxes(1.0), [pk(0, [-6.6, 0.0, 4.3], -10)], tags=["cart"]),
                *rig_parts(golem7, yaw7, s,
                           head_rows=[(0, gp(golem7, yaw7, 0, 1.5, 0, s), None, [14, 0, -10]),
                                      ("@smiled", gp(golem7, yaw7, 0, 1.54, 0, s), None, [-6, 0, 8]),
                                      ("@Well", gp(golem7, yaw7, 0, 1.5, 0, s), None, [4, 0, -12]),
                                      ("end", gp(golem7, yaw7, 0, 1.52, 0, s), None, [0, 0, 4])],
                           arm_r_rows=[(0, gp(golem7, yaw7, 0.38, 1.24, 0, s), None, [0, 0, 0]),
                                       ("@smiled", gp(golem7, yaw7, 0.38, 1.24, 0, s), None, [0, 0, -26]),
                                       ("end", gp(golem7, yaw7, 0.38, 1.24, 0, s), None, [0, 0, -8])],
                           arm_l_rows=[(0, gp(golem7, yaw7, -0.38, 1.24, 0, s), None, [0, 0, 0]),
                                       ("@smiled", gp(golem7, yaw7, -0.38, 1.24, 0, s), None, [0, 0, 26]),
                                       ("end", gp(golem7, yaw7, -0.38, 1.24, 0, s), None, [0, 0, 8])]),
            ],
            "bursts": [
                burst("@smiled", [-6.05, 1.55, 4.8], ["#ffd84d", "#fff1b8", "#ffffff"], 10, 0.7, 0.06),
                burst("@pumpkin", [-6.05, 1.6, 4.8], ["#ffd84d", "#ffffff"], 8, 0.6, 0.05),
            ],
            "cam": [
                ck(0, [-3.85, 1.52, 9.95], [-4.65, 0.88, 5.95], 50, "linear"),
                ck("@smiled", [-3.75, 1.50, 9.70], [-4.65, 0.86, 5.95], 49),
                ck("@Well", [-3.67, 1.48, 9.50], [-4.65, 0.85, 5.95], 48),
                ck("end", [-3.60, 1.46, 9.30], [-4.65, 0.84, 5.95], 47),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-6.05, 1.42, 4.85], "pumpkin_head")], "open": True},
    )

    # 08: "Then one day, the well ran dry. The whole town was thirsty." - dry well, empty buckets, golem watching.
    # camera sits BEYOND the well (z=-2.1) so the kid sprints TOWARD the lens and the empty rim
    # reads past him -- solved against a08/world.json for vis+safe+cam-clear+ray-clear.
    cam0 = [-7.4, 1.55, -2.1]
    kid8 = [-6.10, 0.0, 6.60]
    na8 = [-7.60, 0.0, 2.50]
    nb8 = [-6.40, 0.0, 4.50]
    g8 = [-7.55, 0.0, 2.15]
    yaw8 = -42.0
    s = 0.95
    sb.add_shot(
        "08", set_name=D, cut=True, subject="two:hero,neighbor-a", shot="wide", fit=False,
        card="the well is dry: villagers tip empty buckets over the bone-dry well while the golem watches",
        figs={
            # "The well ran dry" -> the kid runs the last few metres to the rim and stops dead at the
            # empty well. The three via points are verified legal ground and stay inside the gate's
            # safe frustum for this camera (solved against a08/world.json, not eyeballed).
            "hero": {"walk": {"via": [[-6.10, 0.0, 6.60], [-6.60, 0.0, 4.90], [-7.15, 0.0, 3.15]],
                              "start": 0, "speed": 0.055},
                     "facing": vf([-7.15, 0.0, 3.15], cam0, [-6.90, 1.05, 4.10]),
                     "look": [-6.90, 1.05, 4.10], "gait": "run"},
            # the villager is ALREADY at the rim (no second walk: the well is ringed by blocks, so a
            # second walk lane has nowhere legal to go). He tips the empty bucket over the lip.
            "neighbor-a": {"at": na8, "facing": vf(na8, cam0, [-6.90, 1.05, 4.10]),
                           "look": [-6.90, 1.05, 4.10]},
            "neighbor-b": {"at": nb8, "facing": vf(nb8, cam0, [-6.90, 1.05, 4.10]),
                           "look": [-6.90, 1.05, 4.10]},
        },
        acts={
            # no arm-aiming here: the actor faces the camera at the rim, so `point`/`lift` toward the
            # well behind him would break the backward-reach guard. Reaction beats carry the beat.
            "hero": [act("headDrop", "@day", len=18),
                     act("headShake", "@ran", len=18), act("expr", "@thirsty", expr="worried")],
            "neighbor-a": [act("headShake", "@well", len=14), act("headDrop", "@dry", len=16),
                           act("expr", "@dry", expr="worried")],
            "neighbor-b": [act("wipeBrow", "@whole", len=16), act("headShake", "@thirsty", len=14),
                           act("expr", "@thirsty", expr="worried")],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(g8, yaw8, s,
                           head_rows=[(0, gp(g8, yaw8, 0, 1.50, 0, s), None, [10, 0, 6]),
                                      ("@dry", gp(g8, yaw8, 0, 1.44, 0, s), None, [22, 0, 10]),
                                      ("end", gp(g8, yaw8, 0, 1.46, 0, s), None, [18, 0, 6])],
                           arm_r_rows=[(0, gp(g8, yaw8, 0.38, 1.24, 0, s), None, [0, 0, 10])],
                           arm_l_rows=[(0, gp(g8, yaw8, -0.38, 1.24, 0, s), None, [0, 0, -10])]),
                # the well lid / rim bucket: empty dry bucket sitting on the stone lip
                prop(bucket_boxes(water=False), [pk(0, [-7.15, 0.0, 2.05], 20),
                                                 pk("@ran", [-7.15, 0.0, 2.05], 20),
                                                 pk("@dry", [-7.15, 0.0, 2.05], 20)], tags=["bucket"]),
                prop(PUDDLE_WATER, [pk(0, [-8.4, 0.0, 3.3], 0, hidden=True),
                                    pk("@thirsty", [-8.4, 0.0, 3.3], 0, hidden=True)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@dry", [-7.9, 1.0, 1.3], ["#d8c9a8", "#bfae8a", "#e8dcc0"], 12, 0.7, 0.06),
                burst("@thirsty", [-8.1, 0.7, 1.8], ["#d8c9a8", "#e8dcc0"], 10, 0.6, 0.06),
            ],
            "cam": [
                ck(0, [-7.4, 1.55, -2.1], [-6.90, 1.05, 4.10], 52, "linear"),
                ck("@ran", [-7.4, 1.55, -2.1], [-6.90, 1.05, 4.10], 52),
                ck("@whole", [-7.4, 1.55, -2.1], [-6.90, 1.05, 4.10], 52),
                ck("end", [-7.4, 1.55, -2.1], [-6.90, 1.05, 4.10], 52),
            ],
        },
        compose={"see": [see_id("hero"), see_id("neighbor-a"), see_id("neighbor-b"),
                         see_pt([-7.55, 1.35, 2.15], "golem")], "open": True},
    )

    # 09: "The golem looked at his own snow. Then at the empty well." - close on the golem, kid watching.
    cam0 = [-2.9, 1.42, 6.35]
    g9 = [-7.4, 0.0, 2.35]
    yaw9 = -34.0
    s = 0.95
    kid9 = [-4.35, 0.0, 4.75]
    sb.add_shot(
        "09", set_name=D, cut=True, subject="hero", shot="three_quarter", fit=False,
        card="the golem hangs his pumpkin, looks down at his own dripping snow, then turns to the empty well",
        figs={
            "hero": {"at": kid9, "facing": vf(kid9, cam0, [-7.3, 1.2, 2.4]), "look": [-7.3, 1.2, 2.4]},
        },
        acts={
            "hero": [act("headDrop", "@golem", len=22), act("doubleTake", "@Then", len=18),
                     act("nod", "@well", len=16), act("expr", "@well", expr="sad")],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(g9, yaw9, s,
                           body_rows=[(0, g9), ("@Then", [-7.5, 0.0, 2.3]), ("end", [-7.6, 0.0, 2.25])],
                           head_rows=[(0, gp(g9, yaw9, 0, 1.50, 0, s), None, [30, 0, -8]),
                                      ("@snow", gp(g9, yaw9, 0, 1.46, 0, s), None, [34, 0, 6]),
                                      ("@Then", gp(g9, yaw9, 0, 1.50, 0, s), None, [4, 55, 0]),
                                      ("end", gp(g9, yaw9, 0, 1.48, 0, s), None, [8, 70, 0])],
                           arm_r_rows=[(0, gp(g9, yaw9, 0.38, 1.24, 0, s), None, [0, 0, 30]),
                                       ("@snow", gp(g9, yaw9, 0.38, 1.15, 0.06, s), None, [0, 0, 44]),
                                       ("@Then", gp(g9, yaw9, 0.38, 1.28, 0, s), None, [0, 0, 8]),
                                       ("end", gp(g9, yaw9, 0.38, 1.3, 0, s), None, [0, 0, -58])],
                           arm_l_rows=[(0, gp(g9, yaw9, -0.38, 1.24, 0, s), None, [0, 0, -30])]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-7.2, 0.0, 2.55], 0)], tags=["puddle"]),
                prop(PUDDLE_WATER, [pk(0, [-7.55, 0.0, 2.7], 0, hidden=True),
                                    pk("@snow", [-7.55, 0.0, 2.7], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@snow", [-7.35, 0.9, 2.55], ["#bfe6ff", "#ffffff", "#8fd4ff"], 9, 0.7, 0.06),
            ],
            "cam": [
                ck(0, cam0, [-7.3, 1.25, 2.55], 48, "linear"),
                ck("@snow", [-3.05, 1.4, 6.15], [-7.35, 1.2, 2.5], 46),
                ck("@Then", [-3.25, 1.38, 5.95], [-7.45, 1.2, 2.35], 44),
                ck("end", [-3.4, 1.36, 5.8], [-7.5, 1.18, 2.25], 43),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-7.55, 1.45, 2.3], "golem_head"),
                         see_pt([-8.0, 1.2, 1.2], "well", 0, 999)], "open": True},
    )

    # 10: "He poured himself in. His arms got thin. His head sank." - the sacrifice at the well.
    cam0 = [-3.3, 1.55, 5.35]
    g10 = [-7.35, 0.0, 2.45]
    yaw10 = -36.0
    s = 0.95
    kid10 = [-5.2, 0.0, 4.05]
    sb.add_shot(
        "10", set_name=D, cut=True, subject="hero", shot="medium", fit=False,
        card="the golem leans over the well and pours himself in - arms thin to twigs, pumpkin head sinks out of sight",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": kid10, "facing": vf(kid10, cam0, [-7.4, 1.1, 2.3]), "look": [-7.4, 1.1, 2.3]},
                    {"f": "@poured", "at": [-5.65, 0.0, 3.55], "facing": vf([-5.65, 0.0, 3.55], cam0, [-7.6, 1.0, 2.2]),
                     "look": [-7.6, 1.0, 2.2]},
                    {"f": "end", "at": [-6.0, 0.0, 3.25], "facing": vf([-6.0, 0.0, 3.25], cam0, [-7.9, 0.9, 2.1]),
                     "look": [-7.9, 0.9, 2.1]},
                ],
            },
        },
        acts={
            "hero": [act("doubleTake", "@poured", len=18), act("headGrab", "@himself", len=20),
                     act("expr", "@poured", expr="shock"),
                     act("expr", "@head", expr="worried")],
        },
        raw={
            "light": DAY_L,
            "tags": ["lead:hero"],
            "blockProps": [
                # thick arms vanish when the thin twig arms take their place
                *rig_parts(g10, yaw10, s,
                           body_rows=[(0, g10), ("@himself", [-7.75, 0.12, 1.95], None, [24, 0, 0]),
                                      ("@in", [-7.95, -0.42, 1.62], None, [46, 0, 0]),
                                      ("end", [-7.95, -0.75, 1.5], True, [50, 0, 0])],
                           head_rows=[(0, gp(g10, yaw10, 0, 1.5, 0, s), None, [6, 0, 6]),
                                      ("@himself", gp([-7.75, 0.12, 1.95], yaw10, 0, 1.5, 0, s), None, [16, 0, 10]),
                                      ("@head", [-7.82, 0.82, 1.72], None, [22, 0, 14]),
                                      ("@sank", [-7.9, 0.28, 1.55], None, [34, 0, 20]),
                                      ("end", [-7.9, 0.1, 1.5], True, [38, 0, 22])],
                           skip=("arm_r", "arm_l")),
                # thick arms, then thin twig arms at @arms
                prop(arm_boxes(1, s, thin=False), [pk(0, gp(g10, yaw10, 0.38, 1.24, 0, s), yaw10, rot=[0, 0, 18]),
                                                   pk("@arms", gp(g10, yaw10, 0.38, 1.24, 0, s), yaw10, rot=[0, 0, 18])], tags=["golem", "snow"]),
                prop(arm_boxes(-1, s, thin=False), [pk(0, gp(g10, yaw10, -0.38, 1.24, 0, s), yaw10, rot=[0, 0, -18]),
                                                    pk("@arms", gp(g10, yaw10, -0.38, 1.24, 0, s), yaw10, rot=[0, 0, -18])], tags=["golem", "snow"]),
                prop(arm_boxes(1, s, thin=True), [pk(0, gp(g10, yaw10, 0.38, 1.22, 0, s), yaw10, hidden=True),
                                                  pk("@arms", gp(g10, yaw10, 0.38, 1.1, 0.08, s), yaw10, hidden=False, rot=[0, 0, 42]),
                                                  pk("@head", gp(g10, yaw10, 0.38, 0.55, 0.2, s), yaw10, rot=[0, 0, 62]),
                                                  pk("end", gp(g10, yaw10, 0.38, 0.4, 0.25, s), yaw10, rot=[0, 0, 70])], tags=["golem", "snow"]),
                prop(arm_boxes(-1, s, thin=True), [pk(0, gp(g10, yaw10, -0.38, 1.22, 0, s), yaw10, hidden=True),
                                                   pk("@arms", gp(g10, yaw10, -0.38, 1.1, 0.08, s), yaw10, hidden=False, rot=[0, 0, -42]),
                                                   pk("@head", gp(g10, yaw10, -0.38, 0.55, 0.2, s), yaw10, rot=[0, 0, -62]),
                                                   pk("end", gp(g10, yaw10, -0.38, 0.4, 0.25, s), yaw10, rot=[0, 0, -70])], tags=["golem", "snow"]),
                prop(bucket_boxes(), [pk(0, [-6.75, 0.36, 2.3], yaw10), pk("@poured", [-6.85, 0.34, 2.05], yaw10),
                                      pk("end", [-7.05, 0.3, 1.85], yaw10)], tags=["bucket"]),
                prop(PUDDLE_BIG, [pk(0, [-7.25, 0.0, 2.7], 0, hidden=True),
                                  pk("@in", [-7.55, 0.0, 2.35], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@himself", [-7.75, 1.1, 1.95], ["#ffffff", "#bfe6ff", "#d8f2ff"], 16, 1.1, 0.09),
                burst("@in", [-7.9, 1.2, 1.6], ["#bfe6ff", "#8fd4ff", "#ffffff"], 20, 1.3, 0.1),
                burst("@head", [-7.85, 1.0, 1.7], ["#8fd4ff", "#bfe6ff"], 14, 1.0, 0.08),
            ],
            "cam": [
                ck(0, cam0, [-7.35, 1.15, 2.4], 52, "linear"),
                ck("@poured", [-3.55, 1.5, 5.05], [-7.55, 1.1, 2.2], 50),
                ck("@arms", [-3.75, 1.46, 4.85], [-7.7, 1.05, 2.05], 48),
                ck("@head", [-3.9, 1.42, 4.7], [-7.85, 0.85, 1.9], 46),
                ck("end", [-4.0, 1.4, 4.6], [-7.9, 0.7, 1.8], 45),
            ],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-7.6, 1.35, 2.25], "golem", 0, 30),
                         see_pt([-7.85, 0.65, 1.75], "well", 31, 999)], "open": True},
    )

    # =====================================================================
    # ACT II - NIGHT: THE TOWN DRINKS, THE GOLEM MELTS, THE FREEZER WATCH (11-15)
    # =====================================================================
    # 11: "The town drank. And the golem kept melting." - night at the well; villagers drink, golem slumps to a puddle.
    cam0 = [-1.9, 1.66, 8.0]
    g11 = [-5.9, 0.0, 4.5]
    yaw11 = -30.0
    s = 0.95
    kid11 = [-4.5, 0.0, 5.4]
    na11 = [-7.6, 0.0, 3.2]
    nb11 = [-6.8, 0.0, 3.6]
    sb.add_shot(
        "11", set_name=N, cut=True, subject="two:hero,neighbor-a", shot="medium", fit=False,
        props=[{"id": "na-bucket", "item": "bucket", "heldBy": "neighbor-a"},
               {"id": "nb-bucket", "item": "bucket", "heldBy": "neighbor-b"}],
        card="night: villagers gulp from their buckets at the well while the golem melts down into a puddle beside the kid",
        figs={
            "hero": {"at": kid11, "facing": vf(kid11, cam0, [-5.8, 0.7, 4.6], 50), "look": [-5.8, 0.7, 4.6]},
            "neighbor-a": {"at": na11, "facing": vf(na11, cam0, [-7.9, 1.1, 1.8], 46), "look": [-7.9, 1.1, 1.8]},
            "neighbor-b": {"at": nb11, "facing": vf(nb11, cam0, [-7.9, 1.1, 1.8], 50), "look": [-7.9, 1.1, 1.8]},
        },
        acts={
            "hero": [act("crouch", 0, len=999, ein=12), act("headDrop", "@golem", len=22),
                     act("headShake", "@town", len=16), act("expr", "@golem", expr="sad")],
            "neighbor-a": [act("drink", "@drank", len=22), act("nod", "@town", len=12)],
            "neighbor-b": [act("drink", "@drank", len=24), act("nod", "@golem", len=12)],
        },
        raw={
            "light": NIGHT_L,
            "sky": {"moon": [0.28, 0.52, -0.78], "stars": 420},
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(g11, yaw11, s,
                           body_rows=[(0, g11), (22, [-5.9, -0.12, 4.5]), (36, [-5.9, -0.34, 4.5], None, [16, 0, 0]),
                                      (48, [-5.9, -0.6, 4.5], True, [20, 0, 0])],
                           head_rows=[(0, gp(g11, yaw11, 0, 1.5, 0, s), None, [6, 0, 4]),
                                      (22, gp([-5.9, -0.12, 4.5], yaw11, 0, 1.5, 0, s), None, [14, 0, 10]),
                                      (36, [-5.82, 0.86, 4.52], None, [22, 0, 16]),
                                      (48, [-5.78, 0.5, 4.54], None, [28, 0, 22]),
                                      ("end", [-5.76, 0.34, 4.55], None, [30, 0, 26])],
                           arm_r_rows=[(0, gp(g11, yaw11, 0.38, 1.24, 0, s), None, [0, 0, 12]),
                                       (22, gp(g11, yaw11, 0.38, 1.2, 0, s), None, [0, 0, 30]),
                                       ("end", gp([-5.9, -0.3, 4.5], yaw11, 0.42, 0.7, 0.1, s), None, [0, 0, 82])],
                           arm_l_rows=[(0, gp(g11, yaw11, -0.38, 1.24, 0, s), None, [0, 0, -12]),
                                       (22, gp(g11, yaw11, -0.38, 1.2, 0, s), None, [0, 0, -30]),
                                       ("end", gp([-5.9, -0.3, 4.5], yaw11, -0.42, 0.7, 0.1, s), None, [0, 0, -82])]),
                prop(PUDDLE_BIG, [pk(0, [-5.9, 0.0, 4.5], 0, hidden=True),
                                  pk(36, [-5.9, 0.0, 4.5], 0, hidden=False)], tags=["puddle", "golem"]),
                prop(PUDDLE_WATER, [pk(0, [-5.75, 0.0, 4.62], 0, hidden=True),
                                    pk(46, [-5.75, 0.0, 4.62], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@golem", [-5.9, 0.75, 4.55], ["#bfe6ff", "#8fd4ff", "#ffffff"], 12, 0.8, 0.07),
                burst("@golem", [-5.8, 0.4, 4.6], ["#bfe6ff", "#e8f6ff"], 10, 0.7, 0.06),
            ],
            "cam": [
                ck(0, cam0, [-6.5, 1.05, 3.4], 58, "linear"),
                ck("@drank", [-2.3, 1.6, 7.6], [-6.8, 0.98, 3.1], 55),
                ck("@town", [-2.6, 1.56, 7.3], [-6.4, 0.92, 3.5], 53),
                ck("@golem", [-3.0, 1.5, 6.9], [-6.0, 0.78, 4.1], 50),
                ck("end", [-3.35, 1.44, 6.5], [-5.7, 0.62, 4.45], 47),
            ],
        },
        compose={"see": [see_id("hero"), see_id("neighbor-a"), see_id("neighbor-b"),
                         see_pt([-5.86, 1.3, 4.5], "golem", 0, 30),
                         see_pt([-5.85, 0.55, 4.52], "puddle", 31, 999)], "open": True},
    )

    # 12: "I carried him to the ice house. That's when I knew." - the kid carries the pumpkin head, puddle trailing.
    cam0 = [-4.6, 1.7, 8.3]
    k12a, k12b, k12c, k12d, k12e = [-6.5, 0.0, 6.4], [-7.2, 0.0, 6.5], [-7.9, 0.0, 6.35], [-8.4, 0.0, 6.15], [-8.7, 0.0, 6.05]
    f12 = [94, 100, 105, 108, 110]
    head12 = [[-6.87, 0.98, 6.37], [-7.57, 0.98, 6.47], [-8.27, 0.96, 6.32], [-8.77, 0.95, 6.12], [-9.07, 0.92, 6.02]]
    sb.add_shot(
        "12", set_name=N, cut=True, subject="hero", shot="follow_rear", fit=False,
        card="night: the kid hurries the pumpkin head to the ice house, snowy puddle dripping behind him",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": k12a, "facing": f12[0], "look": [-8.5, 1.0, 5.2]},
                    {"f": 16, "at": k12b, "facing": f12[1], "look": [-8.8, 1.0, 5.0]},
                    {"f": 32, "at": k12c, "facing": f12[2], "look": [-9.5, 0.95, 4.9]},
                    {"f": 48, "at": k12d, "facing": f12[3], "look": [-9.9, 0.9, 4.8]},
                    {"f": "end", "at": k12e, "facing": f12[4], "look": [-10.0, 0.85, 4.75]},
                ],
            },
        },
        acts={
            "hero": [act("expr", "@house", expr="worried"), act("doubleTake", "@knew", len=18),
                     act("expr", "@knew", expr="determined"), act("nod", "end", len=16)],
        },
        raw={
            "light": NIGHT_L,
            "sky": {"moon": [0.28, 0.52, -0.78], "stars": 420},
            "tags": ["lead:hero"],
            "blockProps": [
                prop(head_boxes(s), [pk(0, head12[0], f12[0], rot=[0, 0, 8]),
                                     pk(16, head12[1], f12[1], rot=[0, 0, -6]),
                                     pk(32, head12[2], f12[2], rot=[0, 0, 4]),
                                     pk(48, head12[3], f12[3], rot=[0, 0, -4]),
                                     pk("end", head12[4], f12[4], rot=[0, 0, 8])], tags=["golem", "snow"]),
                prop(freezer_boxes(), [pk(0, FREEZER, 0)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-10.0, 0.80, 4.75], 0)], tags=["freezer"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-5.3, 0.0, 6.45], 0, hidden=True),
                                        pk(10, [-5.3, 0.0, 6.45], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-6.5, 0.0, 6.2], 0, hidden=True),
                                        pk(26, [-6.5, 0.0, 6.2], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst(8, [-5.2, 0.7, 6.4], ["#bfe6ff", "#8fd4ff", "#ffffff"], 8, 0.6, 0.05),
                burst(24, [-6.4, 0.7, 6.15], ["#bfe6ff", "#8fd4ff"], 8, 0.6, 0.05),
                burst(40, [-7.45, 0.6, 5.95], ["#bfe6ff", "#ffffff"], 8, 0.6, 0.05),
            ],
            "cam": [
                ck(0, [-4.6, 1.7, 8.3], [-8.1, 1.02, 5.15], 54, "linear"),
                ck("@ice", [-5.0, 1.68, 8.15], [-8.5, 1.0, 4.98], 52),
                ck("@house", [-5.4, 1.66, 8.0], [-8.8, 0.98, 4.86], 50),
                ck("@knew", [-5.7, 1.62, 7.8], [-9.0, 0.96, 4.78], 49),
                ck("end", [-5.85, 1.6, 7.65], [-9.1, 0.94, 4.74], 48),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-9.9, 1.3, 4.75], "freezer"), see_pt([-9.5, 0.45, 4.75], "freezer_low")], "open": True},
    )

    # 13: "I put the pumpkin in the freezer. I waited all night." - lid closes, kid sits beside the freezer.
    cam0 = [-8.80, 1.60, 10.20]
    kid13 = [-8.0, 0.0, 6.25]
    sb.add_shot(
        "13", set_name=N, cut=True, subject="hero", shot="medium", fit=False,
        card="the pumpkin head slides into the freezer, the lid shuts, and the kid sits beside it waiting all night",
        figs={
            "hero": {"at": kid13, "facing": vf(kid13, cam0, [-9.4, 0.85, 5.3], 44), "look": [-9.4, 0.85, 5.3]},
        },
        acts={
            "hero": [act("crouch", 0, len=999, ein=14),
                     act("doubleTake", "@pumpkin", len=20),
                     act("headDrop", "@freezer", len=16),
                     act("sit", "@waited", len=999, ein=12),
                     act("expr", "@waited", expr="sad"),
                     act("headDrop", "@night", len=20)],
        },
        raw={
            "light": NIGHT_L,
            "sky": {"moon": [0.28, 0.52, -0.78], "stars": 420},
            "tags": ["lead:hero"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, FREEZER, 0)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-10.0, 0.78, 5.06], 0, rot=[-58, 0, 0]),
                                     pk("@in", [-10.0, 0.78, 5.06], 0, rot=[-58, 0, 0]),
                                     pk("@freezer", [-10.0, 0.80, 4.75], 0, rot=[0, 0, 0]),
                                     pk("end", [-10.0, 0.80, 4.75], 0, rot=[0, 0, 0])], tags=["freezer"]),
                prop(head_boxes(s), [pk(0, [-9.42, 0.98, 5.62], 40, rot=[0, 0, 8]),
                                     pk("@pumpkin", [-9.86, 0.88, 5.02], 30, rot=[0, 0, 4]),
                                     pk("@in", [-10.0, 0.56, 4.78], 20, rot=[0, 0, 0]),
                                     pk("@freezer", [-10.0, 0.2, 4.75], 20, hidden=True, rot=[0, 0, 0])], tags=["golem", "snow"]),
            ],
            "bursts": [
                burst("@freezer", [-9.95, 0.95, 4.8], ["#ffffff", "#bfe6ff", "#d8f2ff"], 10, 0.7, 0.06),
                burst("@waited", [-9.85, 0.6, 4.9], ["#bfe6ff", "#ffffff"], 8, 0.5, 0.05),
            ],
            "cam": [
                ck(0, [-8.80, 1.60, 10.20], [-8.80, 0.95, 5.60], 52, "linear"),
                ck("@pumpkin", [-8.72, 1.58, 10.12], [-8.78, 0.94, 5.60], 51),
                ck("@freezer", [-8.64, 1.56, 10.04], [-8.76, 0.93, 5.60], 51),
                ck("@waited", [-8.56, 1.54, 9.96], [-8.74, 0.92, 5.60], 50),
                ck("end", [-8.50, 1.52, 9.90], [-8.72, 0.91, 5.60], 50),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-9.95, 1.25, 4.75], "freezer"), see_pt([-9.9, 0.45, 4.75], "freezer_mid")], "open": True},
    )

    # 14: "Nothing." - 15-frame true kid POV on the closed freezer.
    kid14 = [-8.3, 0.0, 6.1]
    sb.add_shot(
        "14", set_name=N, cut=True, subject={"at": [-10.0, 0.6, 4.75]}, shot="closeup", fit=False,
        card="kid POV: the closed freezer looms in the night - nothing moves, nothing happens",
        figs={
            "hero": {"at": kid14, "facing": face(kid14, FREEZER), "look": FREEZER,
                     "keys": [{"f": 0, "at": kid14, "facing": face(kid14, FREEZER)},
                              {"f": 10, "at": [kid14[0] + 0.14, 0.0, kid14[2] + 0.10],
                               "facing": face(kid14, FREEZER)},
                              {"f": 26, "at": [kid14[0] + 0.34, 0.0, kid14[2] + 0.24],
                               "facing": face(kid14, FREEZER)},
                              {"f": "end", "at": [kid14[0] + 0.46, 0.0, kid14[2] + 0.33],
                               "facing": face(kid14, FREEZER)}]},
        },
        acts={
            "hero": [act("expr", 2, expr="worried"), act("headDrop", "end", len=12)],
        },
        raw={
            "light": NIGHT_L,
            "sky": {"moon": [0.28, 0.52, -0.78], "stars": 420},
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tags": ["ignore:hero", "empty_beat"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, FREEZER, 0)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-10.0, 0.80, 4.75], 0)], tags=["freezer"]),
                # frost glints across the closed lid: the only movement in a dead frame
                prop([bx([0.22, 0.03, 0.22], [0, 0, 0], color="#dff4ff")],
                     [pk(0, [-10.18, 0.82, 4.62], 0), pk(14, [-10.16, 0.83, 4.6], 0),
                      pk("end", [-10.12, 0.84, 4.58], 0)], tags=["frost"]),
            ],
            "bursts": [
                burst(6, [-10.05, 0.9, 4.7], ["#eef8ff", "#ffffff"], 4, 0.35, 0.03),
                burst(16, [-9.88, 0.88, 4.82], ["#eef8ff", "#cfeaff"], 4, 0.3, 0.03),
            ],
            "cam": [
                ck(0, [-8.35, 1.5, 6.2], [-10.0, 0.78, 4.75], 46, "linear"),
                ck("end", [-8.55, 1.46, 5.98], [-10.0, 0.74, 4.75], 43, "linear"),
            ],
        },
        compose={"see": [see_pt([-10.0, 0.55, 4.75], "freezer")], "open": True},
    )

    # 15: "I checked at midnight. Nothing." - kid lifts the lid, peeks inside, shakes his head.
    cam0 = [-6.3, 1.75, 7.9]
    kid15 = [-8.35, 0.0, 6.05]
    sb.add_shot(
        "15", set_name=N, cut=True, subject="hero", shot="three_quarter", fit=False,
        card="midnight check: the kid lifts the freezer lid, peers in, and lets it fall - still nothing inside",
        figs={
            "hero": {"at": kid15, "facing": vf(kid15, cam0, [-9.95, 0.85, 4.85], 42), "look": [-9.95, 0.85, 4.85]},
        },
        acts={
            "hero": [act("crouch", 0, len=999, ein=14),
                     act("lift", "@checked", len=16),
                     act("expr", "@midnight", expr="worried"),
                     act("headDrop", "@Nothing", len=18),
                     act("headShake", "end", len=14),
                     act("expr", "@Nothing", expr="sad")],
        },
        raw={
            "light": NIGHT_L,
            "sky": {"moon": [0.4, 0.62, -0.68], "stars": 420},
            "tags": ["lead:hero"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, FREEZER, 0)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-10.0, 0.80, 4.75], 0, rot=[0, 0, 0]),
                                     pk(10, [-10.0, 0.80, 4.75], 0, rot=[0, 0, 0]),
                                     pk("@midnight", [-10.0, 0.88, 4.86], 0, rot=[-30, 0, 0]),
                                     pk("end", [-10.0, 0.80, 4.75], 0, rot=[0, 0, 0])], tags=["freezer"]),
            ],
            "bursts": [
                burst("@midnight", [-9.92, 0.95, 4.84], ["#eef8ff", "#bfe6ff", "#ffffff"], 10, 0.55, 0.05),
                burst("@Nothing", [-9.9, 0.8, 4.82], ["#eef8ff", "#ffffff"], 6, 0.4, 0.04),
            ],
            "cam": [
                ck(0, cam0, [-9.55, 0.95, 5.1], 52, "linear"),
                ck("@midnight", [-6.55, 1.68, 7.6], [-9.72, 0.9, 4.98], 49),
                ck("@Nothing", [-6.7, 1.56, 7.35], [-9.82, 0.86, 4.9], 46),
                ck("end", [-6.75, 1.52, 7.25], [-9.86, 0.84, 4.86], 45),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-9.95, 1.25, 4.78], "freezer")], "open": True},
    )

    # =====================================================================
    # ACT III - DAWN: THE PUMPKIN WAKES, THE TOWN GATHERS, THE COLD ROOM (16-24)
    # =====================================================================
    # 16: "At dawn, the freezer was frosted all over." - dawn, frosted freezer, kid waking beside it.
    cam0 = [-6.90, 1.55, 10.05]
    kid16 = [-7.95, 0.0, 6.2]
    sb.add_shot(
        "16", set_name=DA, cut=True, subject="hero", shot="wide", fit=False,
        card="dawn: the freezer stands frosted white and sparkles; the kid pushes himself up off the ground beside it",
        figs={
            "hero": {"at": kid16, "facing": vf(kid16, cam0, [-9.7, 0.9, 5.0], 46), "look": [-9.7, 0.9, 5.0]},
        },
        acts={
            "hero": [act("sitUp", 0, len=16), act("expr", "@frosted", expr="shock"),
                     act("doubleTake", "@over", len=18), act("headGrab", "@over", len=16)],
        },
        raw={
            "light": DAWN_L,
            "sky": {"moon": [-0.5, 0.2, -0.85], "stars": 60},
            "tags": ["lead:hero"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, FREEZER, 0)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-10.0, 0.80, 4.75], 0)], tags=["freezer"]),
                # thick frost blanket draped over the freezer top and down its front
                prop([bx([1.16, 0.12, 0.96], [0, 0, 0], "block/snow"),
                      bx([1.10, 0.42, 0.08], [0, 0, 0], "block/snow"),
                      bx([0.34, 0.08, 0.08], [0.30, 0.36, 0], "block/snow"),
                      bx([0.24, 0.10, 0.08], [-0.32, 0.32, 0], "block/snow")],
                     [pk(0, [-10.0, 0.84, 4.75], 0)], tags=["frost"]),
                prop([bx([0.08, 0.10, 0.7], [0, 0, 0], "block/snow"),
                      bx([0.10, 0.06, 0.3], [0, 0.1, 0.22], "block/snow")],
                     [pk(0, [-9.48, 0.08, 4.75], 0)], tags=["frost"]),
                prop([bx([0.5, 0.05, 0.5], [0, 0, 0], "block/snow")],
                     [pk(0, [-9.4, 0.0, 5.6], 0)], tags=["frost"]),
            ],
            "bursts": [
                burst(8, [-9.9, 1.05, 4.78], ["#ffffff", "#e6f7ff", "#cfeaff"], 18, 0.8, 0.07),
                burst("@frosted", [-9.85, 1.25, 4.75], ["#ffffff", "#d8f2ff", "#ffe9b8"], 16, 0.75, 0.06),
                burst("@over", [-9.55, 0.95, 4.95], ["#ffffff", "#e6f7ff"], 12, 0.6, 0.05),
            ],
            "cam": [
                ck(0, [-6.90, 1.55, 10.05], [-7.95, 0.92, 6.20], 52, "linear"),
                ck("@dawn", [-6.78, 1.52, 9.86], [-7.95, 0.90, 6.20], 50),
                ck("@frosted", [-6.68, 1.50, 9.72], [-7.95, 0.88, 6.20], 49),
                ck("end", [-6.60, 1.48, 9.60], [-7.95, 0.87, 6.20], 48),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-10.0, 1.25, 4.75], "freezer_top"),
                         see_pt([-9.6, 0.5, 5.0], "freezer_side")], "open": True},
    )

    # 17: "I opened it. Two little coal eyes blinked." - lid comes up, small pumpkin with two coal eyes blinks.
    cam0 = [-7.90, 1.52, 9.82]
    kid17 = [-8.65, 0.0, 5.85]
    l17 = [-10.0, 0.55, 4.78]
    sb.add_shot(
        "17", set_name=DA, cut=True, subject="hero", shot="closeup", fit=False,
        card="the freezer lid swings open; inside sits a small frosted pumpkin head whose two coal eyes blink awake",
        figs={
            "hero": {"at": kid17, "facing": vf(kid17, cam0, [-9.8, 0.9, 4.9], 40), "look": [-9.8, 0.9, 4.9]},
        },
        acts={
            "hero": [act("crouch", 0, len=999, ein=12),
                     act("lift", "@opened", len=14),
                     act("armsUp", "@eyes", len=18), act("expr", "@eyes", expr="excited")],
        },
        raw={
            "light": DAWN_L,
            "sky": {"moon": [-0.5, 0.2, -0.85], "stars": 60},
            "tags": ["lead:hero"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, FREEZER, 0)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-10.0, 0.80, 4.75], 0, rot=[0, 0, 0]),
                                     pk(8, [-10.0, 0.80, 4.75], 0, rot=[0, 0, 0]),
                                     pk("@opened", [-10.0, 0.9, 5.05], 0, rot=[-72, 0, 0]),
                                     pk("end", [-10.0, 0.94, 5.12], 0, rot=[-82, 0, 0])], tags=["freezer"]),
                prop(head_boxes(0.72, eyes=False), [pk(0, l17, 14, rot=[-10, 0, 0]),
                                                     pk("@it", [l17[0], l17[1] + 0.03, l17[2]], 14, rot=[-4, 0, 0])],
                     tags=["golem", "snow"]),
                prop([bx([0.102, 0.102, 0.05], [0.10, 0.26, 0.235], color="#161616"),
                      bx([0.102, 0.102, 0.05], [-0.10, 0.26, 0.235], color="#161616")],
                     [pk(0, l17, 14, hidden=True), pk("@eyes", [l17[0], l17[1] + 0.03, l17[2]], 14, hidden=False),
                      pk("@eyes+3", [l17[0], l17[1] + 0.03, l17[2]], 14, hidden=True),
                      pk("@blinked", [l17[0], l17[1] + 0.03, l17[2]], 14, hidden=False),
                      pk("end", [l17[0], l17[1] + 0.03, l17[2]], 14, hidden=False)], tags=["eyes"]),
                prop([bx([0.16, 0.035, 0.06], [0, 0.10, 0.30], color="#e07a1f")],
                     [pk(0, l17, 14)], tags=["golem"]),
            ],
            "bursts": [
                burst("@opened", [-9.95, 1.05, 4.9], ["#ffffff", "#bfe6ff", "#d8f2ff"], 14, 0.7, 0.06),
                burst("@eyes", [-9.95, 0.95, 4.85], ["#ffd84d", "#ffe9b8", "#ffffff"], 12, 0.6, 0.05),
            ],
            "cam": [
                ck(0, [-7.90, 1.52, 9.82], [-8.65, 0.88, 5.85], 50, "linear"),
                ck("@it", [-7.84, 1.50, 9.70], [-8.65, 0.86, 5.85], 49),
                ck("@eyes", [-7.78, 1.48, 9.58], [-8.65, 0.85, 5.85], 48),
                ck("end", [-7.72, 1.46, 9.46], [-8.65, 0.84, 5.85], 47),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-9.96, 0.9, 4.84], "pumpkin")], "open": True},
    )

    # 18: "He was back. Small, but back." - small full golem hops out beside the kid.
    cam0 = [-6.80, 1.52, 9.55]
    kid18 = [-8.25, 0.0, 5.85]
    g18 = [-9.6, 0.0, 5.55]
    s18 = 0.78
    yaw18 = -28.0
    sb.add_shot(
        "18", set_name=DA, cut=True, subject="hero", shot="medium", fit=False,
        card="the kid holds out his hands as a small snow golem pops up beside the open freezer - tiny, but alive",
        figs={
            "hero": {"at": kid18, "facing": vf(kid18, cam0, [g18[0], 1.0, g18[2]], 44), "look": [g18[0], 1.0, g18[2]]},
        },
        acts={
            "hero": [act("reach", "@was", len=20),
                     act("armsUp", "@back", len=18), act("bounce", "@Small", len=20, n=2, every=10, hop=0.1),
                     act("expr", "@back", expr="happy_tears")],
        },
        raw={
            "light": DAWN_L,
            "sky": {"moon": [-0.5, 0.2, -0.85], "stars": 60},
            "tags": ["lead:hero"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, FREEZER, 0)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-10.0, 0.94, 5.12], 0, rot=[-82, 0, 0])], tags=["freezer"]),
                *rig_parts(g18, yaw18, s18,
                           body_rows=[(0, g18, True), ("@was", [g18[0], 0.3, g18[2]], False),
                                      ("@back", [g18[0], 0.0, g18[2]]), ("@Small", [g18[0], 0.06, g18[2]]),
                                      ("@back+6", [g18[0], 0.0, g18[2]]), ("end", [g18[0], 0.02, g18[2]])],
                           head_rows=[(0, gp(g18, yaw18, 0, 1.5, 0, s18), True, [14, 0, 6]),
                                      ("@was", gp([g18[0], 0.3, g18[2]], yaw18, 0, 1.5, 0, s18), False, [10, 0, -4]),
                                      ("@back", gp(g18, yaw18, 0, 1.5, 0, s18), None, [-4, 0, 6]),
                                      ("@Small", gp(g18, yaw18, 0, 1.54, 0, s18), None, [4, 0, -6]),
                                      ("end", gp(g18, yaw18, 0, 1.52, 0, s18), None, [0, 0, 4])],
                           arm_r_rows=[(0, gp(g18, yaw18, 0.38, 1.24, 0, s18), True),
                                       ("@was", gp(g18, yaw18, 0.38, 1.24, 0, s18), False, [0, 0, 30]),
                                       ("@back", gp(g18, yaw18, 0.38, 1.24, 0, s18), None, [0, 0, -34]),
                                       ("end", gp(g18, yaw18, 0.38, 1.24, 0, s18), None, [0, 0, -18])],
                           arm_l_rows=[(0, gp(g18, yaw18, -0.38, 1.24, 0, s18), True),
                                       ("@was", gp(g18, yaw18, -0.38, 1.24, 0, s18), False, [0, 0, -30]),
                                       ("@back", gp(g18, yaw18, -0.38, 1.24, 0, s18), None, [0, 0, 34]),
                                       ("end", gp(g18, yaw18, -0.38, 1.24, 0, s18), None, [0, 0, 18])]),
                prop(PUDDLE_BOXES[:1], [pk(0, [g18[0] + 0.45, 0.0, g18[2] + 0.25], 0, hidden=True),
                                        pk("@Small", [g18[0] + 0.45, 0.0, g18[2] + 0.25], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@was", [g18[0], 0.95, g18[2]], ["#ffffff", "#bfe6ff", "#d8f2ff"], 18, 1.0, 0.08),
                burst("@back", [g18[0], 1.15, g18[2]], ["#ffd84d", "#fff1b8", "#ffffff"], 14, 0.8, 0.06),
                burst("@Small", [g18[0], 1.0, g18[2]], ["#ffd84d", "#ffffff"], 10, 0.6, 0.05),
            ],
            "cam": [
                ck(0, [-6.80, 1.52, 9.55], [-8.25, 0.90, 5.85], 52, "linear"),
                ck("@was", [-6.72, 1.50, 9.42], [-8.25, 0.88, 5.85], 50),
                ck("@back", [-6.64, 1.48, 9.30], [-8.25, 0.87, 5.85], 49),
                ck("end", [-6.57, 1.46, 9.20], [-8.25, 0.86, 5.85], 48),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-9.55, 1.15, 5.55], "small_golem")], "open": True},
    )

    # 19: "The whole town came to see him." - crowd of eight around the small golem outside the ice house.
    cam0 = [-10.0, 1.72, 12.85]
    g19 = [-9.85, 0.0, 5.45]
    s19 = 0.78
    yaw19 = -22.0
    sb.add_shot(
        "19", set_name=DA, cut=True, subject="hero", shot="wide", fit=False,
        card="the whole town gathers in a happy arc around the small snow golem outside the ice house",
        figs={
            "hero": {"at": [-8.15, 0.0, 5.75], "facing": vf([-8.15, 0.0, 5.75], cam0, g19, 44), "look": [g19[0], 1.0, g19[2]]},
            "dad": {"at": [-11.0, 0.0, 6.55], "facing": vf([-11.0, 0.0, 6.55], cam0, g19, 44), "look": [g19[0], 1.0, g19[2]]},
            "mayor": {"at": [-9.75, 0.0, 6.95], "facing": vf([-9.75, 0.0, 6.95], cam0, g19, 44), "look": [g19[0], 1.0, g19[2]]},
            "neighbor-a": {"at": [-10.95, 0.0, 5.45], "facing": vf([-10.95, 0.0, 5.45], cam0, g19, 42), "look": [g19[0], 1.0, g19[2]]},
            "neighbor-b": {"at": [-7.05, 0.0, 5.1], "facing": vf([-7.05, 0.0, 5.1], cam0, g19, 44), "look": [g19[0], 1.0, g19[2]]},
            "neighbor-c": {"at": [-6.35, 0.0, 6.45], "facing": vf([-6.35, 0.0, 6.45], cam0, g19, 44), "look": [g19[0], 1.0, g19[2]]},
            "neighbor-d": {"at": [-7.6, 0.0, 6.5], "facing": vf([-7.6, 0.0, 6.5], cam0, g19, 44), "look": [g19[0], 1.0, g19[2]]},
            "town-kid": {"at": [-8.95, 0.0, 6.55], "facing": vf([-8.95, 0.0, 6.55], cam0, g19, 44), "look": [g19[0], 0.95, g19[2]]},
        },
        acts={
            "hero": [act("armsUp", "@whole", len=20), act("expr", "@town", expr="happy_tears")],
            "dad": [act("nod", "@see", len=14), act("expr", 0, expr="happy")],
            "mayor": [act("nod", "@see", len=18), act("expr", 0, expr="happy")],
            "neighbor-a": [act("wave", "@came", len=20), act("expr", 0, expr="happy")],
            "neighbor-b": [act("armsUp", "@see", len=18), act("expr", 0, expr="happy")],
            "neighbor-c": [act("wave", "@came", len=18), act("expr", 0, expr="happy")],
            "neighbor-d": [act("nod", "@see", len=16), act("expr", 0, expr="happy")],
            "town-kid": [act("bounce", 4, len=32, n=2, every=12, hop=0.12), act("expr", 4, expr="excited")],
        },
        raw={
            "light": DAWN_L,
            "tags": ["lead:hero"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, [-11.35, 0.0, 5.25], 10)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-11.35, 0.80, 5.25], 10)], tags=["freezer"]),
                *rig_parts(g19, yaw19, s19,
                           body_rows=[(0, g19), ("@came", [g19[0], 0.05, g19[2]]), ("end", [g19[0], 0.0, g19[2]])],
                           head_rows=[(0, gp(g19, yaw19, 0, 1.5, 0, s19), None, [0, 0, 6]),
                                      ("@came", gp(g19, yaw19, 0, 1.54, 0, s19), None, [0, 0, -8]),
                                      ("end", gp(g19, yaw19, 0, 1.52, 0, s19), None, [0, 0, 5])],
                           arm_r_rows=[(0, gp(g19, yaw19, 0.38, 1.24, 0, s19), None, [0, 0, 10]),
                                       ("@came", gp(g19, yaw19, 0.38, 1.24, 0, s19), None, [0, 0, -40]),
                                       ("end", gp(g19, yaw19, 0.38, 1.24, 0, s19), None, [0, 0, -20])],
                           arm_l_rows=[(0, gp(g19, yaw19, -0.38, 1.24, 0, s19), None, [0, 0, -10]),
                                       ("@came", gp(g19, yaw19, -0.38, 1.24, 0, s19), None, [0, 0, 40]),
                                       ("end", gp(g19, yaw19, -0.38, 1.24, 0, s19), None, [0, 0, 20])]),
            ],
            "bursts": [
                burst("@came", [g19[0], 1.25, g19[2]], ["#ffd84d", "#fff1b8", "#ffffff"], 14, 0.9, 0.06),
                burst("@see", [-7.4, 1.7, 5.9], ["#ffd84d", "#ffffff"], 10, 0.7, 0.05),
            ],
            "cam": [
                ck(0, cam0, [-8.64, 0.95, 5.91], 62, "linear"),
                ck("@town", [-10.0, 1.72, 12.85], [-8.64, 0.95, 5.91], 62),
                ck("@came", [-10.05, 1.68, 12.78], [-8.66, 0.94, 5.9], 61),
                ck("end", [-10.1, 1.64, 12.7], [-8.68, 0.93, 5.89], 60),
            ],
        },
        compose={"see": [see_id("hero"), see_id("mayor"), see_id("dad"),
                         see_pt([g19[0], 1.0, g19[2]], "small_golem")], "open": True},
    )

    # 20: "The mayor said, 'Build that golem a cold room.'" - mayor speaks, points, crowd + kid + golem listen.
    cam0 = [-5.6, 1.55, 8.5]
    mayor20 = [-8.9, 0.0, 6.55]
    kid20 = [-7.75, 0.0, 5.85]
    g20 = [-9.95, 0.0, 5.4]
    s20 = 0.78
    yaw20 = -18.0
    sb.add_shot(
        "20", set_name=DA, cut=True, subject="mayor", shot="two_shot", fit=False,
        card="the mayor declares 'Build that golem a cold room!' with a sweeping arm toward the ice house",
        figs={
            "mayor": {"at": mayor20, "facing": vf(mayor20, cam0, [-9.9, 1.2, 5.3], 40), "look": [-9.9, 1.2, 5.3]},
            "hero": {"at": kid20, "facing": vf(kid20, cam0, [mayor20[0], 1.3, mayor20[2]], 46), "look": [mayor20[0], 1.3, mayor20[2]]},
            "dad": {"at": [-10.7, 0.0, 6.1], "facing": vf([-10.7, 0.0, 6.1], cam0, [mayor20[0], 1.3, mayor20[2]], 42),
                    "look": [mayor20[0], 1.3, mayor20[2]]},
            "neighbor-b": {"at": [-6.5, 0.0, 6.85], "facing": vf([-6.5, 0.0, 6.85], cam0, [mayor20[0], 1.3, mayor20[2]], 44),
                           "look": [mayor20[0], 1.3, mayor20[2]]},
        },
        acts={
            "mayor": [act("talk", 0, len=999), act("armsUp", "@Build", len=26),
                      act("lift", "@room", len=20), act("expr", "@cold", expr="excited"),
                      act("nod", "@room", len=16)],
            "hero": [act("nod", "@cold", len=16), act("expr", "@room", expr="happy")],
            "dad": [act("nod", "@Build", len=16), act("expr", 0, expr="happy")],
            "neighbor-b": [act("armsCrossed", 0, len=999), act("nod", "@room", len=18), act("expr", 0, expr="happy")],
        },
        raw={
            "light": DAWN_L,
            "tags": ["lead:mayor"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, [-11.35, 0.0, 5.25], 10)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-11.35, 0.80, 5.25], 10)], tags=["freezer"]),
                *rig_parts(g20, yaw20, s20,
                           head_rows=[(0, gp(g20, yaw20, 0, 1.5, 0, s20), None, [-8, 0, 4]),
                                      ("@golem", gp(g20, yaw20, 0, 1.54, 0, s20), None, [-2, 0, -4]),
                                      ("end", gp(g20, yaw20, 0, 1.52, 0, s20), None, [0, 0, 4])],
                           arm_r_rows=[(0, gp(g20, yaw20, 0.38, 1.24, 0, s20), None, [0, 0, 12]),
                                       ("@Build", gp(g20, yaw20, 0.38, 1.24, 0, s20), None, [0, 0, -30]),
                                       ("end", gp(g20, yaw20, 0.38, 1.24, 0, s20), None, [0, 0, -14])],
                           arm_l_rows=[(0, gp(g20, yaw20, -0.38, 1.24, 0, s20), None, [0, 0, -12])]),
            ],
            "bursts": [
                burst("@room", [mayor20[0], 1.85, mayor20[2]], ["#ffd84d", "#fff1b8", "#ffffff"], 12, 0.8, 0.06),
            ],
            "cam": [
                ck(0, cam0, [-8.77, 0.95, 6.08], 56, "linear"),
                ck("@mayor", [-3.2, 1.5, 9.4], [-8.77, 0.95, 6.08], 56),
                ck("@Build", [-3.28, 1.46, 9.32], [-8.79, 0.94, 6.06], 55),
                ck("@room", [-3.4, 1.42, 9.2], [-8.81, 0.93, 6.04], 55),
                ck("end", [-3.46, 1.4, 9.14], [-8.82, 0.92, 6.03], 54),
            ],
        },
        compose={"see": [see_id("mayor"), see_id("hero"), see_pt([-10.0, 0.9, 5.0], "golem"),
                         see_pt([-8.7, 1.25, 5.2], "cold_room_spot")], "open": True},
    )

    # 21: "Now he lives by the well in a house of ice." - the ice house + well + small golem at his new home.
    cam0 = [-8.72, 1.60, 9.42]
    g21 = [-10.0, 0.0, 5.05]
    s21 = 0.78
    yaw21 = -24.0
    kid21 = [-7.75, 0.0, 5.85]
    dad21 = [-6.55, 0.0, 4.35]
    sb.add_shot(
        "21", set_name=DA, cut=True, subject="hero", shot="wide", fit=False,
        card="the golem's new home: the ice house beside the old well, the little golem standing proudly in its doorway",
        figs={
            "hero": {"at": kid21, "facing": vf(kid21, cam0, g21, 46), "look": [g21[0], 1.0, g21[2]]},
            "dad": {"at": dad21, "facing": vf(dad21, cam0, [g21[0], 1.0, g21[2]], 44), "look": [g21[0], 1.0, g21[2]]},
        },
        acts={
            "hero": [act("armsUp", "@lives", len=22), act("expr", "@lives", expr="happy"),
                     act("wave", "@well", len=18)],
            "dad": [act("nod", "@house", len=16), act("expr", 0, expr="happy")],
        },
        raw={
            "light": DAWN_L,
            "tags": ["lead:hero"],
            "blockProps": [
                prop(freezer_boxes(), [pk(0, [-11.45, 0.0, 5.15], 10)], tags=["freezer"]),
                prop(freezer_lid(), [pk(0, [-11.45, 0.80, 5.15], 10)], tags=["freezer"]),
                *rig_parts(g21, yaw21, s21,
                           body_rows=[(0, g21), ("@well", [g21[0], 0.04, g21[2]]), ("end", [g21[0], 0.0, g21[2]])],
                           head_rows=[(0, gp(g21, yaw21, 0, 1.5, 0, s21), None, [-4, 0, 6]),
                                      ("@house", gp(g21, yaw21, 0, 1.54, 0, s21), None, [0, 0, -8]),
                                      ("end", gp(g21, yaw21, 0, 1.52, 0, s21), None, [0, 0, 6])],
                           arm_r_rows=[(0, gp(g21, yaw21, 0.38, 1.24, 0, s21), None, [0, 0, 12]),
                                       ("@lives", gp(g21, yaw21, 0.38, 1.24, 0, s21), None, [0, 0, -42]),
                                       ("end", gp(g21, yaw21, 0.38, 1.24, 0, s21), None, [0, 0, -18])],
                           arm_l_rows=[(0, gp(g21, yaw21, -0.38, 1.24, 0, s21), None, [0, 0, -12]),
                                       ("@lives", gp(g21, yaw21, -0.38, 1.24, 0, s21), None, [0, 0, 42]),
                                       ("end", gp(g21, yaw21, -0.38, 1.24, 0, s21), None, [0, 0, 18])]),
                prop([bx([0.06, 0.5, 0.06], [0, 0, 0], "block/oak_planks"),
                      bx([0.3, 0.08, 0.08], [0, 0.45, 0], "block/oak_planks")],
                     [pk(0, [-9.15, 0.0, 4.85], 15)], tags=["signpost"]),
            ],
            "bursts": [
                burst("@lives", [-10.0, 2.2, 4.0], ["#ffffff", "#d8f2ff", "#bfe6ff"], 16, 0.7, 0.06),
                burst("@well", [-7.9, 2.6, 2.2], ["#ffffff", "#d8f2ff"], 10, 0.6, 0.05),
            ],
            "cam": [
                ck(0, [-8.72, 1.60, 9.42], [-7.15, 1.00, 5.10], 54, "linear"),
                ck("@lives", [-8.62, 1.58, 9.34], [-7.15, 1.00, 5.10], 53),
                ck("@well", [-8.54, 1.56, 9.26], [-7.15, 1.00, 5.10], 52),
                ck("end", [-8.48, 1.54, 9.20], [-7.15, 1.00, 5.10], 52),
            ],
        },
        compose={"see": [see_id("hero"), see_id("dad"), see_pt([-10.0, 1.5, 3.8], "ice_house"),
                         see_pt([g21[0], 1.0, g21[2]], "golem")], "open": True},
    )

    # 22: "He still carries water. But now everyone says thank you." - golem carries the bucket, town waves thanks.
    cam0 = [-3.6, 2.1, 11.4]
    g22a, g22b, g22c, g22d = [-3.95, 0.0, 4.65], [-4.65, 0.0, 4.71], [-5.4, 0.0, 4.77], [-5.95, 0.0, 4.81]
    yaw22 = 88.0
    s22 = 0.78
    k22a, k22b, k22c, k22d = [-4.4, 0.0, 5.6], [-5.1, 0.0, 5.66], [-5.85, 0.0, 5.72], [-6.4, 0.0, 5.76]
    sb.add_shot(
        "22", set_name=DA, cut=True, subject="hero", shot="three_quarter", fit=False,
        card="the little golem still carries the dripping bucket; the kid walks beside him as neighbours wave thank-you",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": k22a, "facing": 88, "look": [g22a[0], 0.75, g22a[2]]},
                    {"f": 12, "at": k22b, "facing": 88, "look": [g22b[0], 0.75, g22b[2]]},
                    {"f": 28, "at": k22c, "facing": 88, "look": [g22c[0], 0.75, g22c[2]]},
                    {"f": 42, "at": k22d, "facing": 88, "look": [g22d[0], 0.75, g22d[2]]},
                    {"f": "end", "at": k22d, "facing": 88, "look": [g22d[0], 0.75, g22d[2]]},
                ],
            },
            "neighbor-a": {"at": [-7.05, 0.0, 4.45], "facing": vf([-7.05, 0.0, 4.45], cam0, [-5.4, 0.8, 4.78], 48),
                           "look": [-5.4, 0.8, 4.78]},
            "neighbor-b": {"at": [-7.6, 0.0, 4.05], "facing": vf([-7.6, 0.0, 4.05], cam0, [-5.4, 0.8, 4.78], 46),
                           "look": [-5.4, 0.8, 4.78]},
            "town-kid": {"at": [-6.7, 0.0, 5.2], "facing": vf([-6.7, 0.0, 5.2], cam0, [-5.4, 0.8, 4.78], 46),
                         "look": [-5.4, 0.8, 4.78]},
        },
        acts={
            "hero": [act("wave", "@water", len=18), act("thumbsUp", "@everyone", len=18),
                     act("expr", "@everyone", expr="happy")],
            "neighbor-a": [act("wave", "@everyone", len=20), act("nod", "@thank", len=16), act("expr", 0, expr="happy")],
            "neighbor-b": [act("wave", "@thank", len=20), act("expr", 0, expr="happy")],
            "town-kid": [act("wave", "@thank", len=20), act("bounce", 22, len=30, n=2, every=12, hop=0.12),
                         act("expr", 4, expr="excited")],
        },
        raw={
            "light": DAWN_L,
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(g22a, yaw22, s22,
                           body_rows=[(0, g22a), (12, g22b), (28, g22c), (42, g22d), ("end", g22d)],
                           head_rows=[(0, gp(g22a, yaw22, 0, 1.5, 0, s22), None, [0, 0, -5]),
                                      (12, gp(g22b, yaw22, 0, 1.52, 0, s22), None, [0, 0, 5]),
                                      (28, gp(g22c, yaw22, 0, 1.5, 0, s22), None, [0, 0, -5]),
                                      (42, gp(g22d, yaw22, 0, 1.52, 0, s22), None, [0, 0, 5]),
                                      ("end", gp(g22d, yaw22, 0, 1.5, 0, s22))],
                           arm_r_rows=[(0, gp(g22a, yaw22, 0.38, 1.24, 0, s22), None, [0, 0, 22]),
                                       (12, gp(g22b, yaw22, 0.38, 1.24, 0, s22), None, [0, 0, 8]),
                                       (28, gp(g22c, yaw22, 0.38, 1.24, 0, s22), None, [0, 0, 22]),
                                       ("end", gp(g22d, yaw22, 0.38, 1.24, 0, s22), None, [0, 0, 8])],
                           arm_l_rows=[(0, gp(g22a, yaw22, -0.38, 1.24, 0, s22), None, [0, 0, -14]),
                                       (12, gp(g22b, yaw22, -0.38, 1.24, 0, s22), None, [0, 0, -28]),
                                       (28, gp(g22c, yaw22, -0.38, 1.24, 0, s22), None, [0, 0, -14]),
                                       ("end", gp(g22d, yaw22, -0.38, 1.24, 0, s22), None, [0, 0, -28])]),
                prop(bucket_boxes(), [pk(0, [-3.02, 0.5, 4.65], yaw22), pk(12, [-4.32, 0.52, 4.72], yaw22),
                                      pk(28, [-5.62, 0.5, 4.78], yaw22), pk("end", [-6.17, 0.5, 4.8], yaw22)], tags=["bucket"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-2.55, 0.0, 4.9], 0, hidden=True), pk(6, [-2.55, 0.0, 4.9], 0, hidden=False)],
                     tags=["puddle"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-3.85, 0.0, 4.95], 0, hidden=True), pk(20, [-3.85, 0.0, 4.95], 0, hidden=False)],
                     tags=["puddle"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-5.15, 0.0, 5.0], 0, hidden=True), pk(36, [-5.15, 0.0, 5.0], 0, hidden=False)],
                     tags=["puddle"]),
            ],
            "bursts": [
                burst(6, [-2.85, 0.35, 4.72], ["#8fd4ff", "#bfe6ff", "#ffffff"], 8, 0.6, 0.05),
                burst(20, [-4.15, 0.35, 4.78], ["#8fd4ff", "#bfe6ff"], 8, 0.6, 0.05),
                burst(36, [-5.45, 0.35, 4.85], ["#8fd4ff", "#ffffff"], 8, 0.6, 0.05),
                burst("@thank", [-6.5, 2.0, 5.4], ["#ffd84d", "#fff1b8", "#ffffff"], 12, 0.8, 0.05),
            ],
            "cam": [
                ck(0, cam0, [-5.6, 1.05, 5.1], 60, "linear"),
                ck("@carries", [-3.85, 2.08, 11.28], [-5.7, 1.05, 5.1], 59, "linear"),
                ck("@everyone", [-4.0, 2.06, 11.2], [-5.8, 1.05, 5.1], 58, "linear"),
                ck("end", [-4.1, 2.05, 11.15], [-5.9, 1.05, 5.1], 58, "linear"),
            ],
        },
        compose={"see": [see_id("hero"), see_id("neighbor-a"), see_id("neighbor-b"),
                         see_pt([-3.2, 0.95, 4.65], "golem_a", 0, 30),
                         see_pt([-5.4, 0.95, 4.78], "golem_b", 31, 999)], "open": True},
    )

    # 23: "And every night, he sleeps. Snow golems never slept before." - the golem tucked under a blanket by his ice house.
    cam0 = [-6.4, 1.7, 13.0]
    bed23 = [-10.05, 0.0, 6.05]
    sb.add_shot(
        "23", set_name=N, cut=True, subject="hero", shot="medium", fit=False,
        card="night: the little golem lies asleep under a blue blanket beside his ice house, Zzz rising; the kid sits by him and whispers goodnight",
        figs={
            "hero": {"at": [-8.45, 0.0, 6.7], "facing": vf([-8.45, 0.0, 6.7], cam0, [-10.0, 0.5, 6.15], 46),
                     "look": [-10.0, 0.5, 6.15]},
        },
        acts={
            "hero": [act("sit", 0, len=999, ein=14), act("nod", 16, len=16),
                     act("expr", 22, expr="happy"), act("wave", 44, len=18),
                     act("expr", 60, expr="happy")],
        },
        raw={
            "light": NIGHT_L,
            "sky": {"moon": [-0.35, 0.45, -0.82], "stars": 460},
            "tags": ["lead:hero"],
            "blockProps": [
                prop([bx([1.34, 0.16, 0.94], [0, 0, 0], "block/snow")], [pk(0, bed23, 8)], tags=["bed"]),
                prop([bx([0.48, 0.14, 0.34], [0, 0, 0], "block/white_wool", color="#eaf6ff")],
                     [pk(0, [-10.05, 0.16, 6.52], 8)], tags=["pillow"]),
                prop([bx([1.0, 0.44, 0.7], [0, 0, 0], "block/snow")],
                     [pk(0, [-10.05, 0.16, 6.02], 8)], tags=["golem", "snow"]),
                prop([bx([1.08, 0.2, 0.76], [0, 0, 0], "block/white_wool", color="#4f9fe0"),
                      bx([0.92, 0.06, 0.6], [0, 0.2, 0.02], "block/white_wool", color="#6fb4ea")],
                     [pk(0, [-10.05, 0.44, 6.04], 8)], tags=["blanket"]),
                prop(head_boxes(0.66, eyes=False),
                     [pk(0, [-10.05, 0.2, 6.5], 16, rot=[-14, 0, 0])], tags=["golem", "snow"]),
                prop([bx([0.46, 0.07, 0.07], [0, 0, 0], color="#6b4a2a")],
                     [pk(0, [-9.58, 0.62, 6.04], 8)], tags=["golem"]),
                prop([bx([0.46, 0.07, 0.07], [0, 0, 0], color="#6b4a2a")],
                     [pk(0, [-10.52, 0.62, 6.04], 8)], tags=["golem"]),
            ],
            "worldMarks": [
                worldmark([-9.92, 0.98, 6.46], "z", "#cfe6ff", 0.7, 12, 42),
                worldmark([-9.72, 1.18, 6.52], "z", "#e6f4ff", 0.9, 26, 42),
                worldmark([-9.5, 1.44, 6.58], "Z", "#ffffff", 1.05, 42, 42),
            ],
            "cam": [
                ck(0, cam0, [-9.85, 0.62, 6.1], 64, "linear"),
                ck(24, [-6.28, 1.66, 12.72], [-9.85, 0.6, 6.1], 62),
                ck("end", [-6.28, 1.65, 12.7], [-9.85, 0.58, 6.1], 61),
            ],
        },
        compose={"see": [see_id("hero"), see_pt([-10.05, 0.55, 6.05], "sleeping_golem")], "open": True},
    )

    # 24: "In this town, even a snow golem gets to rest." - dawn pull-back: the whole square at peace, then fade to black.
    sb.add_shot(
        "24", set_name=DA, cut=True, subject="hero", shot="wide", fit=False,
        card="dawn finale: slow pull-back from the sleeping golem to the quiet frosted square, neighbours watching over him, then fade to black",
        figs={
            "hero": {"at": [-8.2, 0.0, 6.85], "facing": vf([-8.2, 0.0, 6.85], [-7.6, 1.9, 9.6], [-10.0, 0.5, 6.1], 48),
                     "look": [-10.0, 0.5, 6.1]},
            "dad": {"at": [-10.45, 0.0, 6.5], "facing": vf([-10.45, 0.0, 6.5], [-8.6, 1.95, 12.2], [-10.0, 0.5, 6.1], 46),
                    "look": [-10.0, 0.5, 6.1]},
            "town-kid": {"at": [-10.2, 0.0, 7.6], "facing": vf([-10.2, 0.0, 7.6], [-8.6, 1.95, 12.2], [-10.0, 0.5, 6.1], 44),
                         "look": [-10.0, 0.5, 6.1]},
        },
        acts={
            "hero": [act("sit", 0, len=999, ein=12), act("nod", 10, len=18), act("expr", 6, expr="happy")],
            "dad": [act("armsCrossed", 0, len=999), act("nod", 18, len=16), act("expr", 0, expr="happy")],
            "town-kid": [act("handsBehindBack", 0, len=999), act("expr", 4, expr="happy"),
                         act("bounce", 26, len=30, n=2, every=13, hop=0.08)],
        },
        raw={
            "light": DAWN_L,
            "sky": {"moon": [-0.6, 0.25, -0.76], "stars": 40},
            "tags": ["lead:hero"],
            "blockProps": [
                prop([bx([1.34, 0.16, 0.94], [0, 0, 0], "block/snow")], [pk(0, bed23, 8)], tags=["bed"]),
                prop([bx([0.48, 0.14, 0.34], [0, 0, 0], "block/white_wool", color="#eaf6ff")],
                     [pk(0, [-10.05, 0.16, 6.52], 8)], tags=["pillow"]),
                prop([bx([1.0, 0.44, 0.7], [0, 0, 0], "block/snow")],
                     [pk(0, [-10.05, 0.16, 6.02], 8)], tags=["golem", "snow"]),
                prop([bx([1.08, 0.2, 0.76], [0, 0, 0], "block/white_wool", color="#4f9fe0"),
                      bx([0.92, 0.06, 0.6], [0, 0.2, 0.02], "block/white_wool", color="#6fb4ea")],
                     [pk(0, [-10.05, 0.44, 6.04], 8)], tags=["blanket"]),
                prop(head_boxes(0.66, eyes=False),
                     [pk(0, [-10.05, 0.2, 6.5], 16, rot=[-14, 0, 0])], tags=["golem", "snow"]),
                prop([bx([0.46, 0.07, 0.07], [0, 0, 0], color="#6b4a2a")],
                     [pk(0, [-9.58, 0.62, 6.04], 8)], tags=["golem"]),
                prop([bx([0.46, 0.07, 0.07], [0, 0, 0], color="#6b4a2a")],
                     [pk(0, [-10.52, 0.62, 6.04], 8)], tags=["golem"]),
            ],
            "worldMarks": [
                worldmark([-9.78, 1.12, 6.5], "z", "#ffffff", 0.8, 0, 26),
            ],
            "bursts": [
                burst(30, [-9.9, 0.95, 6.4], ["#ffffff", "#ffe9b8", "#d8f2ff"], 10, 0.6, 0.05),
            ],
            "fadeBlack": [[0, 0.0], ["end-18", 0.0], ["end", 1.0]],
            "cam": [
                ck(0, [-8.6, 1.95, 12.2], [-9.5, 0.85, 6.2], 66, "linear"),
                ck(30, [-8.4, 2.02, 12.55], [-9.42, 0.88, 6.05], 68),
                ck("end", [-8.25, 2.07, 12.8], [-9.35, 0.90, 5.9], 69),
            ],
        },
        compose={"see": [see_id("hero"), see_id("dad"), see_id("town-kid"),
                         see_pt([-10.05, 0.55, 6.05], "sleeping_golem")], "open": True},
    )

    sb.write(proj_dir)
    # This film is 24 deliberate scene cuts: the topic default (maxCuts=3) budgets continuous
    # camera moves, not a cut per narration beat, so raise the ceiling in both places it is read.
    ap = proj_dir / "anim" / "autokey.json"
    spec = json.loads(ap.read_text(encoding="utf-8"))
    spec["maxCuts"] = 40
    ap.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")
    cfg_path = proj_dir / "anim" / "project.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    cfg.setdefault("direction", {})["maxCuts"] = 40
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_autokey(PROJ)
