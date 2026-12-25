#!/usr/bin/env python3
"""Shot choreography for `in-this-town-the-snow-golem-never-sleeps` (full 24-shot remaster).

Manual locked/tracking cameras (`fit=False` + raw.cam), front 3/4 staging, word-anchored
acts, explicit compose targets, and a modular box-prop snow-golem rig.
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
FREEZER = [-10.0, 0.0, 4.0]
LID_CLOSED = [-10.0, 0.80, 3.98]
LID_OPEN = [-10.0, 1.22, 3.62]
LID_OPEN_ROT = [-102, 0, 0]
BED = [-10.0, 0.0, 5.8]

NIGHT_SKY = {"moon": [-0.35, 0.45, -0.82], "stars": 460}
DAWN_SKY = {"moon": [-0.6, 0.25, -0.76], "stars": 40}
WATER = ["#8fd4ff", "#bfe6ff", "#ffffff"]
ICE = ["#d8f2ff", "#ffffff", "#a9dcff"]
GOLD = ["#ffd84d", "#fff1b8", "#ffffff"]
SPARKLE = ["#ffffff", "#ffd84d", "#d8f2ff"]
FROST = ["#ffffff", "#e6f7ff", "#cfeaff"]
DUST = ["#cbd5e1", "#e2e8f0", "#94a3b8"]
CONFETTI = ["#ff5577", "#ffd84d", "#55ddff", "#77ff66"]
ORANGE = ["#ffd84d", "#ffb347", "#fff1b8"]
WARM = ["#ffe9b8", "#ffffff", "#ffd84d"]
WOOD = ["#c9a574", "#a97b4f", "#fff1b8"]


# --------------------------------------------------------------------------- direction helpers
def face(a, b):
    return round(-math.degrees(math.atan2(b[0] - a[0], b[2] - a[2])), 1)


def vf(actor, cam, target, max_az=78.0):
    th_cam = math.degrees(math.atan2(cam[0] - actor[0], cam[2] - actor[2]))
    if target == "cam":
        return round(((-th_cam) + 180) % 360 - 180, 1)
    th_look = math.degrees(math.atan2(target[0] - actor[0], target[2] - actor[2]))
    delta = (th_look - th_cam + 180.0) % 360.0 - 180.0
    az = max(-max_az, min(max_az, -delta))
    facing = -th_cam + az
    return round((facing + 180.0) % 360.0 - 180.0, 1)


def vfc(actor, cam, target, max_az=28.0):
    """Body facing: start from straight-at-camera yaw and rotate toward `target` by at most max_az.
    forward = (-sin facing, cos facing), so the straight-at-camera yaw is -atan2(dx_cam, dz_cam)."""
    f_cam = -math.degrees(math.atan2(cam[0] - actor[0], cam[2] - actor[2]))
    if isinstance(target, str) and target == "cam":
        return round((f_cam + 180.0) % 360.0 - 180.0, 1)
    f_look = -math.degrees(math.atan2(target[0] - actor[0], target[2] - actor[2]))
    delta = (f_look - f_cam + 180.0) % 360.0 - 180.0
    facing = f_cam + max(-max_az, min(max_az, delta))
    return round((facing + 180.0) % 360.0 - 180.0, 1)


def ck(f, pos, look, fov, ease="inOut", cut=False):
    d = {"f": f, "pos": [round(float(v), 3) for v in pos],
         "look": [round(float(v), 3) for v in look], "fov": float(fov), "ease": ease}
    if cut:
        d["cut"] = True
    return d


def lerp(a, b, t):
    if isinstance(a, (list, tuple)):
        return [round(float(x) + (float(y) - float(x)) * t, 3) for x, y in zip(a, b)]
    return round(float(a) + (float(b) - float(a)) * t, 3)


def cam_at(f, t, c0, l0, fv0, c1, l1, fv1, ease="linear"):
    return ck(f, lerp(c0, c1, t), lerp(l0, l1, t), lerp(fv0, fv1, t), ease)


def cam2(p0, l0, fov0, p1, l1, fov1):
    return [ck(0, p0, l0, fov0, "linear"), ck("end", p1, l1, fov1, "linear")]


def see_id(fid, a=0, b=999, min_h=None):
    d = {"id": fid, "f": [a, b]}
    if min_h is not None:
        d["min"] = min_h
    return d


def see_pt(at, name, a=0, b=999):
    return {"at": [round(float(v), 3) for v in at], "name": name, "f": [a, b]}


def key(f, at, facing, gait="idle", ease="linear", **kw):
    d = {"f": f, "at": [round(float(v), 3) for v in at],
         "facing": round(float(facing), 1), "gait": gait, "ease": ease}
    d.update(kw)
    return d


def fig(at, cam, look, facing=None, **kw):
    d = {"at": [round(float(v), 3) for v in at],
         "facing": vf(at, cam, look) if facing is None else facing, "look": look}
    d.update(kw)
    return d


def act(kind, f=0, **kw):
    d = {"kind": kind, "f": f}
    d.update(kw)
    return d


def burst(f, at, colors, n=10, speed=0.9, size=0.09):
    return {"f": f, "at": [round(float(v), 3) for v in at], "colors": list(colors),
            "n": int(n), "speed": float(speed), "size": float(size)}


def sub(shot, subject, start, end, az, el, fov, cut=False):
    d = {"shot": shot, "subject": subject, "start": start, "end": end,
         "azimuth": az, "elevation": el, "fov": fov}
    if cut:
        d["move"] = "cut"
    return d


def held_prop(pid, item, who):
    return {"id": pid, "item": item, "heldBy": who}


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
    return [
        bx([w * s, th * s, th * s], [side * (w * 0.5 + 0.04) * s, 0, 0], color="#6b4a2a"),
        bx([0.18 * s, th * 0.85 * s, th * 0.85 * s], [side * (w + 0.08) * s, 0.07 * s, 0.05 * s], color="#6b4a2a"),
    ]


def rig_parts(base, yaw, s=1.0, *, body_rows=None, head_rows=None, arm_r_rows=None, arm_l_rows=None,
              thin=False, eyes=True, tags=("golem", "snow"), skip=()):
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
PUDDLE_BLUE = [bx([1.04, 0.03, 1.04], [0, 0, 0], "block/snow"),
               bx([0.9, 0.045, 0.9], [0, 0.015, 0], color="#5fb8ff"),
               bx([0.5, 0.04, 0.5], [0.2, 0.025, 0.3], color="#9bd9ff")]
PUDDLE_BIG_BLUE = [bx([1.72, 0.03, 1.5], [0, 0, 0], "block/snow"),
                   bx([1.48, 0.045, 1.28], [0, 0.015, 0], color="#5fb8ff"),
                   bx([0.8, 0.04, 0.7], [0.3, 0.025, 0.35], color="#9bd9ff"),
                   bx([0.45, 0.04, 0.45], [-0.35, 0.025, -0.3], color="#bfe6ff")]


def snowmelt_prop(at):
    b = [
        bx([1.2, 0.03, 1.0], [0, 0, 0], "block/snow"),
        bx([1.04, 0.045, 0.86], [0, 0.015, 0.02], color="#5fb8ff"),
        bx([0.62, 0.18, 0.52], [-0.12, 0.04, -0.02], "block/snow"),
        bx([0.44, 0.15, 0.38], [0.14, 0.04, 0.12], "block/snow"),
        bx([0.3, 0.12, 0.28], [-0.2, 0.22, -0.05], "block/snow"),
        bx([0.5, 0.035, 0.4], [0.14, 0.02, 0.18], color="#9bd9ff"),
    ]
    return prop(b, [pk(0, at, 0)], tags=["snowmelt", "puddle", "golem"])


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
        bx([0.98, 0.68, 0.78], [0, 0, 0], color="#cfeaff"),
        bx([0.98, 0.12, 0.08], [0, 0.68, 0.35], color="#dff4ff"),
        bx([0.98, 0.12, 0.08], [0, 0.68, -0.35], color="#dff4ff"),
        bx([0.08, 0.12, 0.62], [0.45, 0.68, 0], color="#dff4ff"),
        bx([0.08, 0.12, 0.62], [-0.45, 0.68, 0], color="#dff4ff"),
        bx([0.84, 0.05, 0.62], [0, 0.64, 0], color="#1f3b52"),
        bx([0.10, 0.08, 0.06], [0.36, 0.44, 0.40], color="#6f8ea8"),
        bx([0.10, 0.08, 0.06], [-0.36, 0.44, 0.40], color="#6f8ea8"),
    ]


def freezer_lid():
    return [
        bx([1.02, 0.10, 0.82], [0, 0, 0], color="#e2f5ff"),
        bx([0.16, 0.16, 0.08], [0, 0.10, 0.38], "block/white_wool", color="#d0e6f5"),
    ]


def freezer_props(lid_keys=None, tags=("freezer",)):
    body = prop(freezer_boxes(), [pk(0, FREEZER, 0)], tags=tags)
    keys = lid_keys if lid_keys is not None else [pk(0, LID_CLOSED, 0)]
    lid = prop(freezer_lid(), keys, tags=tags)
    return [body, lid]


def ice_stack(at):
    b = [
        bx([1.4, 0.55, 0.8], [0, 0, 0], color="#b9e4ff"),
        bx([1.008, 0.55, 0.64], [-0.12, 0.55, 0.02], color="#cdeeff"),
        bx([0.56, 0.35, 0.48], [0.2, 1.10, 0.0], color="#e6f8ff"),
        bx([0.28, 0.28, 0.2], [-0.4, 0.92, 0.28], color="#eaf9ff"),
    ]
    return prop(b, [pk(0, at, 0)], tags=["ice"])


def make_cart(at, facing=0.0, scale=1.0):
    return prop(cart_boxes(scale), [pk(0, at, facing)], tags=["cart"])


def worldmark(at, text, color="#ffd84d", scale=1.0, frm=0, dur=None):
    d = {"at": [round(float(v), 3) for v in at], "text": text, "color": color,
         "scale": float(scale), "from": frm}
    if dur is not None:
        d["to"] = frm + dur
    return d


def bed_props():
    return [
        prop([bx([1.34, 0.16, 0.94], [0, 0, 0], "block/snow")], [pk(0, BED, 8)], tags=["bed"]),
        prop([bx([0.48, 0.14, 0.34], [0, 0, 0], "block/white_wool", color="#eaf6ff")],
             [pk(0, [-10.0, 0.16, 6.27], 8)], tags=["pillow"]),
        prop([bx([1.0, 0.44, 0.7], [0, 0, 0], "block/snow")],
             [pk(0, [-10.0, 0.16, 5.77], 8)], tags=["golem", "snow"]),
        prop([bx([1.08, 0.2, 0.76], [0, 0, 0], "block/white_wool", color="#4f9fe0"),
              bx([0.92, 0.06, 0.6], [0, 0.2, 0.02], "block/white_wool", color="#6fb4ea")],
             [pk(0, [-10.0, 0.44, 5.79], 8)], tags=["blanket"]),
        prop(head_boxes(0.66, eyes=False),
             [pk(0, [-10.0, 0.2, 6.25], 16, rot=[-14, 0, 0])], tags=["golem", "snow"]),
        prop([bx([0.46, 0.07, 0.07], [0, 0, 0], color="#6b4a2a")],
             [pk(0, [-9.53, 0.62, 5.79], 8)], tags=["golem"]),
        prop([bx([0.46, 0.07, 0.07], [0, 0, 0], color="#6b4a2a")],
             [pk(0, [-10.47, 0.62, 5.79], 8)], tags=["golem"]),
    ]


def build_autokey(proj_dir: Path) -> None:
    sb = ShotBuilder("in-this-town", cast=CAST, slug=proj_dir.name)
    sb.cfg = {**sb.cfg, "maxCuts": 40}

    # 01 HOOK - golem hauls water, drips and puddles in blazing sun.
    yaw, s = 45.0, 0.88
    p0, p30, p61, p98 = [-3.3, 0, 3.7], [-2.05, 0, 4.95], [-0.85, 0, 6.15], [-0.8, 0, 6.22]
    sb.add_shot(
        "01", fit=False, cut=True, set_name=D, subject={"at": [-2.5, 1.0, 4.3]}, shot="wide",
        sub_shots=[
            sub("wide", {"at": [-2.5, 1.0, 4.3]}, 0, "@but", -16, 6, 48),
            sub("medium", {"at": [-0.85, 1.0, 6.15]}, "@but", "end", -8, 2, 46, cut=True),
        ],
        card="HOOK: blazing summer sun, the snow golem hauls a bucket across the square and drips into a growing puddle",
        raw={
            "tags": ["block_ecu", "montage"],
            "blockProps": [
                *rig_parts(p0, yaw, s,
                           body_rows=[(0, p0), (30, p30), ("@but-1", p61), ("end", p98)],
                           head_rows=[(0, gp(p0, yaw, 0, 1.56, 0, s), None, [4, 0, -4]),
                                      (30, gp(p30, yaw, 0, 1.56, 0, s), None, [0, 0, 4]),
                                      ("@but-1", gp(p61, yaw, 0, 1.56, 0, s), None, [10, 0, -6]),
                                      ("@melts", gp(p98, yaw, 0, 1.52, 0, s), None, [16, 0, 8]),
                                      ("@every", gp(p98, yaw, 0, 1.50, 0, s), None, [20, 0, -6]),
                                      ("@day", gp(p98, yaw, 0, 1.48, 0, s), None, [24, 0, 4]),
                                      ("end", gp(p98, yaw, 0, 1.46, 0, s), None, [26, 0, 6])],
                           arm_r_rows=[(0, gp(p0, yaw, 0.38, 1.24, 0, s), None, [0, 0, 18]),
                                       (30, gp(p30, yaw, 0.38, 1.24, 0, s), None, [0, 0, -10]),
                                       ("@but-1", gp(p61, yaw, 0.38, 1.24, 0, s), None, [0, 0, -34]),
                                       ("@melts", gp(p98, yaw, 0.38, 1.20, 0.06, s), None, [0, 0, 18]),
                                       ("@every", gp(p98, yaw, 0.38, 1.16, 0.1, s), None, [0, 0, 42]),
                                       ("@day", gp(p98, yaw, 0.38, 1.10, 0.12, s), None, [0, 0, 58]),
                                       ("end", gp(p98, yaw, 0.38, 1.08, 0.13, s), None, [0, 0, 64])],
                           arm_l_rows=[(0, gp(p0, yaw, -0.38, 1.24, 0, s), None, [0, 0, -18]),
                                       (30, gp(p30, yaw, -0.38, 1.24, 0, s), None, [0, 0, 10]),
                                       ("@but-1", gp(p61, yaw, -0.38, 1.24, 0, s), None, [0, 0, 34]),
                                       ("@melts", gp(p98, yaw, -0.38, 1.20, 0.06, s), None, [0, 0, -18]),
                                       ("@every", gp(p98, yaw, -0.38, 1.16, 0.1, s), None, [0, 0, -42]),
                                       ("@day", gp(p98, yaw, -0.38, 1.10, 0.12, s), None, [0, 0, -58]),
                                       ("end", gp(p98, yaw, -0.38, 1.08, 0.13, s), None, [0, 0, -64])]),
                prop(bucket_boxes(), [pk(0, gp(p0, yaw, 1.02, 0.66, -0.28, s), yaw),
                                      pk(30, gp(p30, yaw, 1.02, 0.66, -0.28, s), yaw),
                                      pk("@but-1", gp(p61, yaw, 1.02, 0.66, -0.28, s), yaw),
                                      pk("end", gp(p98, yaw, 1.02, 0.66, -0.28, s), yaw)], tags=["bucket"]),
                prop(PUDDLE_BLUE, [pk(0, [-0.55, 0, 6.35], 0, hidden=True),
                                   pk("@melts", [-0.55, 0, 6.35], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BLUE, [pk(0, [-0.42, 0, 6.28], 0, hidden=True),
                                   pk("@every", [-0.42, 0, 6.28], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BIG_BLUE, [pk(0, [-0.38, 0, 6.2], 0, hidden=True),
                                       pk("@day", [-0.38, 0, 6.2], 0, hidden=False)], tags=["puddle", "golem"]),
            ],
            "bursts": [
                burst("@melts", [-0.9, 1.0, 6.0], WATER, 12, 1.0, 0.08),
                burst("@every", [-0.75, 0.9, 6.05], WATER, 10, 0.8, 0.07),
                burst("@day", [-0.55, 0.85, 6.1], WATER, 14, 0.9, 0.08),
            ],
            "cam": [
                ck(0, [2.62, 1.9, 12.15], [-2.52, 0.92, 4.2], 47.5, "linear"),
                ck("@but-1", [2.48, 1.85, 11.95], [-2.05, 0.95, 4.95], 46.5, "linear"),
                ck("@but", [1.85, 1.55, 11.85], [-0.85, 0.82, 6.1], 45, "linear", cut=True),
                ck("end", [1.85, 1.5, 11.75], [-0.85, 0.82, 6.12], 44, "linear"),
            ],
        },
        compose={"see": [see_pt([-2.8, 1.05, 4.3], "golem_f0", 0, 30),
                         see_pt([-1.8, 1.05, 5.25], "golem_mid", 31, 61),
                         see_pt([-0.85, 1.05, 6.15], "golem_close", 62, 999),
                         see_pt([-0.38, 0.16, 6.2], "puddle", 72, 999),
                         see_pt([0.0, 0.72, 6.68], "bucket_end", 62, 999)], "open": True},
    )

    # 02 - carries water to the square, drip drip drip.
    yaw, s = 72.0, 0.88
    g20, g230, g242, g250, g2e = [-4.6, 0, 3.9], [-2.2, 0, 4.67], [-1.32, 0, 4.95], [-0.55, 0, 5.2], [0.15, 0, 5.42]
    c20, c2e = [0.6, 1.72, 9.8], [5.0, 1.45, 9.2]
    l20, l2e = [-4.2, 0.9, 3.95], [0.35, 0.9, 5.42]
    sb.add_shot(
        "02", fit=False, cut=True, set_name=D, subject={"at": [-4.6, 1.05, 3.9]}, shot="three_quarter",
        card="the snow golem trundles east with the water bucket; each DRIP leaves a fresh puddle behind him",
        raw={
            "tags": ["block_ecu"],
            "blockProps": [
                *rig_parts(g20, yaw, s,
                           body_rows=[(0, g20), (30, g230), (42, g242), (50, g250), ("end", g2e)],
                           head_rows=[(0, gp(g20, yaw, 0, 1.56, 0, s), None, [0, 0, -4]),
                                      (30, gp(g230, yaw, 0, 1.56, 0, s), None, [0, 0, 4]),
                                      (42, gp(g242, yaw, 0, 1.55, 0, s), None, [6, 0, -4]),
                                      (50, gp(g250, yaw, 0, 1.54, 0, s), None, [10, 0, 4]),
                                      ("end", gp(g2e, yaw, 0, 1.52, 0, s), None, [14, 0, -4])],
                           arm_r_rows=[(0, gp(g20, yaw, 0.38, 1.24, 0, s), None, [0, 0, 15]),
                                       (30, gp(g230, yaw, 0.38, 1.24, 0, s), None, [0, 0, -14]),
                                       (50, gp(g250, yaw, 0.38, 1.24, 0, s), None, [0, 0, 16]),
                                       ("end", gp(g2e, yaw, 0.38, 1.24, 0, s), None, [0, 0, -8])],
                           arm_l_rows=[(0, gp(g20, yaw, -0.38, 1.24, 0, s), None, [0, 0, -15]),
                                       (30, gp(g230, yaw, -0.38, 1.24, 0, s), None, [0, 0, 14]),
                                       (50, gp(g250, yaw, -0.38, 1.24, 0, s), None, [0, 0, -16]),
                                       ("end", gp(g2e, yaw, -0.38, 1.24, 0, s), None, [0, 0, 8])]),
                prop(bucket_boxes(), [pk(0, gp(g20, yaw, 0.62, 0.66, 0.15, s), yaw),
                                      pk(30, gp(g230, yaw, 0.62, 0.66, 0.15, s), yaw),
                                      pk(42, gp(g242, yaw, 0.62, 0.66, 0.15, s), yaw),
                                      pk(50, gp(g250, yaw, 0.62, 0.66, 0.15, s), yaw),
                                      pk("end", gp(g2e, yaw, 0.62, 0.66, 0.15, s), yaw)], tags=["bucket"]),
                prop(PUDDLE_BLUE, [pk(0, [-2.2, 0, 4.67], 0, hidden=True),
                                   pk(42, [-2.2, 0, 4.67], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BLUE, [pk(0, [-1.4, 0, 5.05], 0, hidden=True),
                                   pk(50, [-1.4, 0, 5.05], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BLUE, [pk(0, [-0.6, 0, 5.25], 0, hidden=True),
                                   pk(57, [-0.6, 0, 5.25], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst(42, [-1.95, 0.7, 4.8], WATER, 9, 0.8, 0.07),
                burst(50, [-1.15, 0.7, 5.18], WATER, 9, 0.8, 0.07),
                burst(57, [-0.35, 0.7, 5.38], WATER, 9, 0.8, 0.07),
            ],
            "cam": [
                cam_at(0, 0, c20, l20, 50, c2e, l2e, 50),
                cam_at(30, 30 / 64, c20, l20, 50, c2e, l2e, 50),
                cam_at(42, 42 / 64, c20, l20, 50, c2e, l2e, 50),
                cam_at(50, 50 / 64, c20, l20, 50, c2e, l2e, 50),
                cam_at("end", 1, c20, l20, 50, c2e, l2e, 50),
            ],
        },
        compose={"see": [see_pt([-3.4, 1.05, 4.35], "golem_f0", 0, 30),
                         see_pt([-1.76, 1.05, 4.85], "golem_f1", 31, 42),
                         see_pt([-0.93, 1.05, 5.1], "golem_f2", 43, 50),
                         see_pt([-0.2, 1.05, 5.34], "golem_f3", 51, 999)], "open": True},
    )

    # 03 - nobody thanks him; the farmer takes the bucket.
    cam0, look0 = [-3.4, 1.8, 12.2], [-3.75, 1.0, 4.55]
    farm0, farm48, farm51, farm_end = [-3.35, 0, 4.55], [-3.15, 0, 4.95], [-3.02, 0, 5.28], [-2.9, 0, 5.45]
    bkt_g = [-3.7, 0, 4.7]
    f_farm = vf(farm0, cam0, [bkt_g[0], 0.55, bkt_g[2]])
    yaw, s = 20.0, 0.88
    g3 = [-4.55, 0, 4.45]
    sb.add_shot(
        "03", fit=False, cut=True, set_name=D, subject="neighbor-a", shot="medium",
        card="the farmer snatches the bucket from the golem's feet and walks off; the golem droops, unthanked",
        props=[held_prop("farmer-bucket", "bucket", "neighbor-a")],
        figs={
            "neighbor-a": {"keys": [
                key(0, farm0, f_farm, "idle"),
                key("@they", farm0, f_farm, "idle"),
                key("@take", farm0, f_farm, "idle"),
                key(48, farm48, -26, "walk"),
                key("@bucket", farm51, -26, "walk"),
                key("end", farm_end, -26, "walk"),
            ]},
        },
        acts={
            "neighbor-a": [act("reach", "@they", len=14, target=[bkt_g[0], 0.55, bkt_g[2]]),
                           act("lift", "@take", len=14)],
        },
        raw={
            "tags": ["lead:hero"],
            "held": {"neighbor-a": [{"f": 0, "item": None}, {"f": 41, "item": "farmer-bucket"}]},
            "blockProps": [
                *rig_parts(g3, yaw, s,
                           head_rows=[(0, gp(g3, yaw, 0, 1.56, 0, s), None, [4, 0, 0]),
                                      ("@thanks", gp(g3, yaw, 0, 1.50, 0, s), None, [14, 0, -6]),
                                      ("@take", gp(g3, yaw, 0, 1.44, 0, s), None, [22, 0, 6]),
                                      ("end", gp(g3, yaw, 0, 1.40, 0, s), None, [26, 0, -4])],
                           arm_r_rows=[(0, gp(g3, yaw, 0.38, 1.24, 0, s), None, [0, 0, 15]),
                                       ("@thanks", gp(g3, yaw, 0.38, 1.24, 0, s), None, [0, 0, 32]),
                                       ("@take", gp(g3, yaw, 0.38, 1.22, 0, s), None, [0, 0, 48]),
                                       ("end", gp(g3, yaw, 0.38, 1.18, 0, s), None, [0, 0, 55])],
                           arm_l_rows=[(0, gp(g3, yaw, -0.38, 1.24, 0, s), None, [0, 0, -15]),
                                       ("@thanks", gp(g3, yaw, -0.38, 1.24, 0, s), None, [0, 0, -32]),
                                       ("@take", gp(g3, yaw, -0.38, 1.22, 0, s), None, [0, 0, -48]),
                                       ("end", gp(g3, yaw, -0.38, 1.18, 0, s), None, [0, 0, -55])]),
                prop(bucket_boxes(), [pk(0, bkt_g, 0), pk(41, bkt_g, 0, hidden=True)], tags=["bucket"]),
            ],
            "cam": [ck(0, cam0, look0, 58, "linear"), ck("end", cam0, look0, 58, "linear")],
        },
        compose={"see": [see_id("neighbor-a"), see_pt([bkt_g[0], 0.25, bkt_g[2]], "bucket"),
                         see_pt([g3[0], 1.05, g3[2]], "golem")], "open": True},
    )

    # 04 - ice kid, family cuts ice from the mountain.
    cam0, look0 = [-10.0, 1.95, 11.2], [-14.0, 1.30, 3.2]
    hero4, dad4, stack4, mtn4 = [-12.7, 0, 4.65], [-14.35, 0, 5.35], [-14.4, 0, 3.0], [-16.0, 4.5, -5.05]
    sb.add_shot(
        "04", fit=False, cut=True, set_name=D, subject="two:hero,dad", shot="three_quarter",
        props=[held_prop("hero-pick", "iron_pickaxe", "hero"),
               held_prop("dad-pick", "iron_pickaxe", "dad")],
        card="the ice kid proudly shows his pickaxe while dad chips mountain ice; the ice house and tall peaks sit behind them",
        figs={
            "hero": {"at": hero4, "facing": vf(hero4, cam0, stack4), "look": stack4},
            "dad": {"at": dad4, "facing": vf(dad4, cam0, stack4), "look": stack4},
        },
        acts={
            "hero": [act("wave", "@ice", side="r", len=16), act("nod", "@family", n=2, len=14),
                     act("thumbsUp", "@kid", len=16), act("expr", "@kid", expr="happy"),
                     act("mine", "@mountain", len=14, target=stack4)],
            "dad": [act("mine", "@cuts", len=14, target=stack4),
                    act("mine", 51, len=14, target=stack4),
                    act("mine", "@mountain", len=14, target=stack4),
                    act("expr", "@kid", expr="happy")],
        },
        raw={
            "tags": ["lead:hero"],
            "held": {"hero": [{"f": 0, "item": "hero-pick"}], "dad": [{"f": 0, "item": "dad-pick"}]},
            "blockProps": [ice_stack(stack4)],
            "bursts": [
                burst("@cuts", [stack4[0], 1.15, stack4[2] + 0.25], ICE, 12, 1.0, 0.08),
                burst(51, [stack4[0], 1.15, stack4[2] + 0.25], ICE, 10, 0.9, 0.07),
                burst("@mountain", [stack4[0], 1.2, stack4[2] + 0.25], ICE, 10, 0.9, 0.07),
            ],
            "cam": [ck(0, cam0, look0, 56, "linear"), ck("end", cam0, look0, 56, "linear")],
        },
        compose={"see": [see_id("hero"), see_id("dad"),
                         see_pt([stack4[0], 0.9, stack4[2]], "ice_stack"),
                         see_pt(mtn4, "mountain")], "open": True},
    )

    # 05 - built him a shaded cart packed with ice.
    cam0, look0 = [-0.55, 1.82, 14.0], [-1.15, 1.0, 4.4]
    hero5, cart5, golem5 = [-2.35, 0, 5.05], [-1.55, 0, 4.15], [-0.25, 0, 4.7]
    yaw5, s5 = 4.0, 0.76
    sb.add_shot(
        "05", fit=False, cut=True, set_name=D, subject="hero", shot="medium",
        props=[held_prop("build-pick", "iron_pickaxe", "hero")],
        card="the ice kid taps the new shaded cart packed with ice while the snow golem inspects his cool new ride",
        figs={"hero": {"at": hero5, "facing": vf(hero5, cam0, cart5), "look": cart5}},
        acts={
            "hero": [act("tap", "@built", len=18), act("reach", "@cart", len=16, target=[cart5[0], 0.8, cart5[2]]),
                     act("nod", "@cart", n=2, len=14),
                     act("armsUp", "@ice", len=18), act("expr", "@ice", expr="excited")],
        },
        raw={
            "tags": ["lead:hero"],
            "held": {"hero": [{"f": 0, "item": "build-pick"}]},
            "blockProps": [
                make_cart(cart5, 0),
                *rig_parts(golem5, yaw5, s5,
                           body_rows=[(0, golem5), ("@cart", [golem5[0], 0.03, golem5[2]]),
                                      ("@ice", [golem5[0], 0.0, golem5[2]]), ("end", golem5)],
                           head_rows=[(0, gp(golem5, yaw5, 0, 1.56, 0, s5), None, [0, 0, 4]),
                                      ("@cart", gp(golem5, yaw5, 0, 1.56, 0, s5), None, [8, 0, -4]),
                                      ("@ice", gp(golem5, yaw5, 0, 1.56, 0, s5), None, [4, 0, 6]),
                                      ("end", gp(golem5, yaw5, 0, 1.56, 0, s5), None, [0, 0, 2])],
                           arm_r_rows=[(0, gp(golem5, yaw5, 0.38, 1.24, 0, s5), None, [0, 0, 18]),
                                       ("@cart", gp(golem5, yaw5, 0.38, 1.24, 0, s5), None, [0, 0, -20]),
                                       ("@ice", gp(golem5, yaw5, 0.38, 1.24, 0, s5), None, [0, 0, -48]),
                                       ("end", gp(golem5, yaw5, 0.38, 1.24, 0, s5), None, [0, 0, -36])],
                           arm_l_rows=[(0, gp(golem5, yaw5, -0.38, 1.24, 0, s5), None, [0, 0, -18]),
                                       ("@cart", gp(golem5, yaw5, -0.38, 1.24, 0, s5), None, [0, 0, 20]),
                                       ("@ice", gp(golem5, yaw5, -0.38, 1.24, 0, s5), None, [0, 0, 48]),
                                       ("end", gp(golem5, yaw5, -0.38, 1.24, 0, s5), None, [0, 0, 36])]),
            ],
            "bursts": [
                burst("@built", [cart5[0], 1.1, cart5[2] + 0.2], WOOD, 10, 0.9, 0.07),
                burst("@cart", [cart5[0], 1.3, cart5[2] + 0.2], SPARKLE, 10, 0.9, 0.07),
                burst("@ice", [cart5[0], 1.45, cart5[2] + 0.15], ICE, 14, 1.1, 0.08),
            ],
            "cam": [ck(0, cam0, look0, 56, "linear"), ck("end", cam0, look0, 56, "linear")],
        },
        compose={"see": [see_id("hero"), see_pt([cart5[0], 1.0, cart5[2]], "cart"),
                         see_pt([golem5[0], 1.05, golem5[2] + 0.1], "golem")], "open": True},
    )

    # 06 - he rode it all day, barely melted.
    yaw, s = -55.0, 0.68
    cp = [(0, -3.6), (22, -2.2), (33, -1.1), ("@barely", -0.4), (51, 1.0), ("end", 2.7)]
    xs = dict(cp)
    sb.add_shot(
        "06", fit=False, cut=True, set_name=D, subject={"at": [-2.3, 1.15, 4.4]}, shot="wide",
        sub_shots=[
            sub("wide", {"at": [-2.3, 1.15, 4.4]}, 0, "@barely", -22, 6, 46),
            sub("medium", {"at": [-0.4, 1.2, 4.4]}, "@barely", "end", -16, 2, 43, cut=True),
        ],
        card="MONTAGE: the shaded ice cart rolls east across the plaza all day while the golem rides cool inside",
        raw={
            "tags": ["block_ecu", "montage"],
            "blockProps": [
                prop(cart_boxes(1.0), [pk(f, [x, 0, 4.4], 0) for f, x in cp], tags=["cart"]),
                *rig_parts([cp[0][1], 0.28, 4.4], yaw, s,
                           body_rows=[(f, [x, 0.28, 4.4]) for f, x in cp],
                           head_rows=[(f, gp([x, 0.28, 4.4], yaw, 0, 1.56, 0, s), None,
                                       [0, 0, 5 if f == 22 else (-5 if f == 33 else (3 if f == 51 else 0))])
                                      for f, x in cp],
                           arm_r_rows=[(0, gp([xs[0], 0.28, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, 16]),
                                       (22, gp([xs[22], 0.28, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, -18]),
                                       (33, gp([xs[33], 0.28, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, 10]),
                                       ("@barely", gp([xs["@barely"], 0.28, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, -30]),
                                       (51, gp([xs[51], 0.28, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, 18]),
                                       ("end", gp([xs["end"], 0.28, 4.4], yaw, 0.38, 1.24, 0, s), None, [0, 0, -10])],
                           arm_l_rows=[(0, gp([xs[0], 0.28, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, -16]),
                                       (22, gp([xs[22], 0.28, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, 18]),
                                       (33, gp([xs[33], 0.28, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, -10]),
                                       ("@barely", gp([xs["@barely"], 0.28, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, 30]),
                                       (51, gp([xs[51], 0.28, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, -18]),
                                       ("end", gp([xs["end"], 0.28, 4.4], yaw, -0.38, 1.24, 0, s), None, [0, 0, 10])]),
            ],
            "bursts": [
                burst("@barely", [-0.4, 1.25, 4.55], SPARKLE, 14, 0.9, 0.07),
                burst(51, [1.0, 1.25, 4.55], ICE + ["#ffd84d"], 12, 0.8, 0.06),
            ],
            "cam": [
                ck(0, [0.8, 1.62, 10.4], [-3.6, 1.22, 4.4], 46, "linear"),
                ck(22, [2.2, 1.61, 10.25], [-2.2, 1.22, 4.4], 45.7, "linear"),
                ck(33, [3.3, 1.60, 10.1], [-1.1, 1.22, 4.4], 45, "linear"),
                ck("@barely-1", [3.93, 1.60, 10.05], [-0.5, 1.22, 4.4], 44.9, "linear"),
                ck("@barely", [4.2, 1.60, 9.6], [-0.4, 1.32, 4.4], 43, "linear", cut=True),
                ck(51, [5.6, 1.58, 9.4], [1.0, 1.32, 4.4], 43, "linear"),
                ck("end", [7.3, 1.55, 9.1], [2.7, 1.32, 4.4], 43, "linear"),
            ],
        },
        compose={"see": [see_pt([-2.9, 1.15, 4.65], "golem_a", 0, 22),
                         see_pt([-1.65, 1.15, 4.65], "golem_b", 23, 33),
                         see_pt([-0.25, 1.15, 4.65], "golem_c", 34, 51),
                         see_pt([1.85, 1.15, 4.65], "golem_d", 52, 999)], "open": True},
    )

    # 07 - he even smiled. Well, his pumpkin did.
    cam0, look0 = [-1.9, 1.68, 13.4], [-1.45, 1.1, 4.8]
    kid7, gl7 = [-2.25, 0.0, 5.45], [-0.95, 0.0, 4.65]
    yaw7, s7 = -18.0, 0.84
    h7 = gp(gl7, yaw7, 0, 1.56, 0, s7)
    sb.add_shot(
        "07", fit=False, cut=True, set_name=D, subject="hero", shot="medium",
        card="the golem's carved pumpkin grin beams while the ice kid gives a proud thumbs-up",
        figs={
            "hero": {"at": kid7, "facing": vf(kid7, cam0, [gl7[0], 1.15, gl7[2]]),
                     "look": [gl7[0], 1.15, gl7[2]]},
        },
        acts={
            "hero": [act("thumbsUp", "@smiled", len=16), act("expr", "@smiled", expr="happy"),
                     act("nod", "@well", n=2, len=14), act("expr", "@pumpkin", expr="excited")],
        },
        raw={
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(gl7, yaw7, s7,
                           head_rows=[(0, h7, None, [0, 0, -4]),
                                      ("@smiled", h7, None, [6, 0, 12]),
                                      ("@well", h7, None, [2, 0, -6]),
                                      ("@pumpkin", h7, None, [4, 0, 10]),
                                      ("end", h7, None, [2, 0, 4])],
                           arm_r_rows=[(0, gp(gl7, yaw7, 0.38, 1.24, 0, s7), None, [0, 0, 22]),
                                       ("@smiled", gp(gl7, yaw7, 0.38, 1.24, 0, s7), None, [0, 0, -44]),
                                       ("@well", gp(gl7, yaw7, 0.38, 1.24, 0, s7), None, [0, 0, -38]),
                                       ("@pumpkin", gp(gl7, yaw7, 0.38, 1.24, 0, s7), None, [0, 0, -20]),
                                       ("end", gp(gl7, yaw7, 0.38, 1.24, 0, s7), None, [0, 0, -24])],
                           arm_l_rows=[(0, gp(gl7, yaw7, -0.38, 1.24, 0, s7), None, [0, 0, -22]),
                                       ("@smiled", gp(gl7, yaw7, -0.38, 1.24, 0, s7), None, [0, 0, 44]),
                                       ("@well", gp(gl7, yaw7, -0.38, 1.24, 0, s7), None, [0, 0, 38]),
                                       ("@pumpkin", gp(gl7, yaw7, -0.38, 1.24, 0, s7), None, [0, 0, 20]),
                                       ("end", gp(gl7, yaw7, -0.38, 1.24, 0, s7), None, [0, 0, 24])]),
            ],
            "bursts": [
                burst("@smiled", [gl7[0], 1.95, gl7[2] + 0.1], GOLD, 12, 0.8, 0.06),
                burst("@pumpkin", [gl7[0], 1.95, gl7[2] + 0.1], SPARKLE, 12, 0.8, 0.06),
            ],
            "cam": [ck(0, cam0, look0, 48, "linear"),
                    ck("end", [-1.98, 1.62, 12.9], [-1.5, 1.1, 4.8], 47, "linear")],
        },
        compose={"see": [see_id("hero"),
                         see_pt([gl7[0], 1.85, gl7[2]], "pumpkin_head"),
                         see_pt([gl7[0], 1.05, gl7[2]], "golem")], "open": True},
    )

    # 08 - then one day the well ran dry; the whole town was thirsty.
    cam8, look8 = [-3.2, 2.02, 9.8], [-4.92, 1.12, 1.4]
    hero8a, hero8b, hero8c, hero8d = [-3.95, 0, 3.0], [-3.9, 0, 3.2], [-3.55, 0, 3.95], [-3.5, 0, 4.02]
    na8, nb8 = [-6.15, 0, 2.55], [-5.3, 0, 2.7]
    bkt8 = [-5.2, 0, 2.75]
    sb.add_shot(
        "08", fit=False, cut=True, set_name=D, subject="hero", shot="wide",
        card="the town gathers at the dry well - the ice kid shakes his head, neighbours wipe their brows, an empty bucket sits on the stones",
        figs={
            "hero": {"keys": [
                key(0, hero8a, -10, "idle"),
                key("@ran-6", hero8b, -20, "walk"),
                key("@dry", hero8c, -24, "idle"),
                key("end", hero8d, -24, "idle"),
            ]},
            "neighbor-a": {"at": na8, "facing": vf(na8, cam8, [-5.0, 1.1, 2.0]),
                           "look": [-5.0, 1.1, 2.0]},
            "neighbor-b": {"at": nb8, "facing": vf(nb8, cam8, [-5.0, 1.1, 2.0]),
                           "look": [-5.0, 1.1, 2.0]},
        },
        acts={
            "hero": [act("headShake", "@ran", len=14), act("headDrop", "@dry", len=16),
                     act("expr", "@thirsty", expr="worried")],
            "neighbor-a": [act("headShake", "@well", len=14), act("headDrop", "@dry", len=14),
                           act("expr", "@thirsty", expr="worried"), act("wipeBrow", "@whole", len=16)],
            "neighbor-b": [act("wipeBrow", "@whole", len=16), act("headShake", "@thirsty", len=14),
                           act("expr", "@dry", expr="worried")],
        },
        raw={
            "tags": ["lead:hero"],
            "blockProps": [
                prop(bucket_boxes(water=False), [pk(0, bkt8, 0)], tags=["bucket"]),
            ],
            "bursts": [
                burst("@ran", [-3.82, 0.15, 3.3], DUST, 8, 0.6, 0.06),
                burst("@dry", [-3.55, 0.15, 3.95], DUST, 8, 0.6, 0.06),
            ],
            "cam": [ck(0, cam8, look8, 58, "linear"),
                    ck("end", [-3.22, 2.01, 9.86], look8, 57.6, "linear")],
        },
        compose={"see": [see_id("hero"), see_id("neighbor-a"), see_id("neighbor-b"),
                         see_pt([-5.0, 0.65, 2.02], "well_face"),
                         see_pt([-5.0, 3.15, 3.02], "well_roof"),
                         see_pt([bkt8[0], 0.25, bkt8[2]], "empty_bucket")], "open": True},
    )

    # 09 - the golem looked at his own snow, then at the empty well.
    cam9, look9 = [1.8, 1.55, 9.3], [-3.25, 0.85, 2.9]
    g9a, g9b = [-1.55, 0, 4.1], [-1.42, 0, 4.12]
    pile9 = [-2.05, 0, 4.72]
    yaw9, s9 = 18.0, 0.86
    sb.add_shot(
        "09", fit=False, cut=True, set_name=D, subject={"at": g9a}, shot="three_quarter",
        card="the golem hangs his pumpkin, looks down at his own dripping snow, then turns his head toward the empty well",
        raw={
            "tags": ["block_ecu"],
            "blockProps": [
                *rig_parts(g9a, yaw9, s9,
                           body_rows=[(0, g9a), ("@then", g9b), ("end", g9b)],
                           head_rows=[(0, gp(g9a, yaw9, 0, 1.56, 0, s9), None, [8, 0, -4]),
                                      ("@looked", gp(g9a, yaw9, 0, 1.56, 0, s9), None, [24, 6, 4]),
                                      ("@snow", gp(g9a, yaw9, 0, 1.54, 0, s9), None, [34, 20, -6]),
                                      ("@then", gp(g9b, yaw9, 0, 1.56, 0, s9), None, [18, 56, 0]),
                                      ("@well", gp(g9b, yaw9, 0, 1.56, 0, s9), None, [14, 72, 0]),
                                      ("end", gp(g9b, yaw9, 0, 1.56, 0, s9), None, [14, 68, 0])],
                           arm_r_rows=[(0, gp(g9a, yaw9, 0.38, 1.24, 0, s9), None, [0, 0, 18]),
                                       ("@looked", gp(g9a, yaw9, 0.38, 1.24, 0, s9), None, [0, 0, 24]),
                                       ("@snow", gp(g9a, yaw9, 0.38, 1.18, 0.06, s9), None, [0, 0, 16]),
                                       ("@then", gp(g9b, yaw9, 0.38, 1.24, 0, s9), None, [0, 0, -24]),
                                       ("@well", gp(g9b, yaw9, 0.38, 1.26, 0, s9), None, [0, 0, -62]),
                                       ("end", gp(g9b, yaw9, 0.38, 1.26, 0, s9), None, [0, 0, -56])],
                           arm_l_rows=[(0, gp(g9a, yaw9, -0.38, 1.24, 0, s9), None, [0, 0, -18]),
                                       ("@looked", gp(g9a, yaw9, -0.38, 1.24, 0, s9), None, [0, 0, -24]),
                                       ("@snow", gp(g9a, yaw9, -0.38, 1.18, 0.06, s9), None, [0, 0, -16]),
                                       ("@then", gp(g9b, yaw9, -0.38, 1.24, 0, s9), None, [0, 0, 24]),
                                       ("@well", gp(g9b, yaw9, -0.38, 1.26, 0, s9), None, [0, 0, 62]),
                                       ("end", gp(g9b, yaw9, -0.38, 1.26, 0, s9), None, [0, 0, 56])]),
                snowmelt_prop(pile9),
            ],
            "bursts": [
                burst("@snow", [pile9[0], 0.28, pile9[2] + 0.08], WATER, 10, 0.7, 0.06),
            ],
            "cam": [ck(0, cam9, look9, 54, "linear"),
                    ck("end", [1.72, 1.54, 9.15], [-3.27, 0.85, 2.9], 53.5, "linear")],
        },
        compose={"see": [see_pt([g9a[0], 1.05, g9a[2]], "golem_0", 0, 46),
                         see_pt([g9b[0], 1.05, g9b[2]], "golem_1", 47, 999),
                         see_pt([pile9[0], 0.24, pile9[2]], "snowmelt", 16, 999),
                         see_pt([-4.6, 0.65, 2.02], "well_face"),
                         see_pt([-4.6, 3.15, 3.02], "well_roof")], "open": True},
    )

    # 10 - he poured himself in; his arms got thin, his head sank.
    cam10a, look10a = [-0.3, 1.55, 5.6], [-4.1, 0.85, 2.55]
    cam10b, look10b = [-0.8, 1.42, 5.2], [-4.0, 0.38, 2.15]
    g10 = [-4.45, 0, 2.65]
    yaw10, s10 = -45.0, 0.86
    kid10 = [-3.38, 0, 2.4]
    g10b, g10c = [-4.5, 0.12, 2.25], [-4.5, -0.35, 2.05]
    bkt10_0, bkt10_1, bkt10_2 = [-3.1, 0, 3.15], [-4.0, 0, 2.85], [-4.35, 0, 2.6]
    sb.add_shot(
        "10", fit=False, cut=True, set_name=D, subject="hero", shot="medium",
        card="the golem leans over the well and pours himself in - his arms thin to twigs and his pumpkin head sinks out of sight",
        figs={
            "hero": {"at": kid10, "facing": vf(kid10, cam10a, [-4.1, 0.85, 2.55]),
                     "look": [-4.1, 0.85, 2.55]},
        },
        acts={
            "hero": [act("doubleTake", "@poured", len=18), act("headGrab", "@himself", len=20),
                     act("expr", "@poured", expr="shock"),
                     act("expr", "@head", expr="worried"),
                     act("reach", "@arms", len=14, target=[-4.4, 0.5, 2.2]),
                     act("kneel", "@sank", len=999)],
        },
        raw={
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(g10, yaw10, s10,
                           body_rows=[(0, g10), ("@himself", g10b, None, [24, 0, 0]),
                                      ("@in", g10c, None, [46, 0, 0]),
                                      ("end", [-4.5, -0.75, 2.05], True, [50, 0, 0])],
                           head_rows=[(0, gp(g10, yaw10, 0, 1.56, 0, s10), None, [6, 0, 4]),
                                      ("@himself", gp(g10b, yaw10, 0, 1.56, 0, s10), None, [18, 0, 5]),
                                      ("@head", [-4.5, 0.95, 2.0], None, [26, 0, 8]),
                                      ("@sank", [-4.5, 0.32, 2.0], None, [40, 0, 12]),
                                      ("end", [-4.5, 0.1, 2.0], True, [44, 0, 14])],
                           arm_r_rows=[(0, gp(g10, yaw10, 0.38, 1.24, 0, s10), None, [0, 0, 18]),
                                       ("@himself", gp(g10b, yaw10, 0.38, 1.24, 0, s10), None, [0, 0, 28]),
                                       ("@in", gp(g10c, yaw10, 0.38, 1.24, 0, s10), None, [0, 0, 34]),
                                       ("@arms", gp(g10c, yaw10, 0.38, 1.24, 0, s10), True, [0, 0, 34])],
                           arm_l_rows=[(0, gp(g10, yaw10, -0.38, 1.24, 0, s10), None, [0, 0, -18]),
                                       ("@himself", gp(g10b, yaw10, -0.38, 1.24, 0, s10), None, [0, 0, -28]),
                                       ("@in", gp(g10c, yaw10, -0.38, 1.24, 0, s10), None, [0, 0, -34]),
                                       ("@arms", gp(g10c, yaw10, -0.38, 1.24, 0, s10), True, [0, 0, -34])]),
                # thick arms have vanished; thin twig arms take over at @arms and droop toward the water.
                prop(arm_boxes(1, s10, thin=True),
                     [pk(0, gp([-4.5, -0.5, 2.0], yaw10, 0.36, 1.24, 0, s10), yaw10, hidden=True, rot=[0, 0, 20]),
                      pk("@arms", gp([-4.5, -0.5, 2.0], yaw10, 0.36, 1.24, 0, s10), yaw10, hidden=False, rot=[0, 0, 42]),
                      pk("@head", gp([-4.5, -0.5, 2.0], yaw10, 0.36, 1.05, 0, s10), yaw10, rot=[0, 0, 62]),
                      pk("end", gp([-4.5, -0.65, 2.0], yaw10, 0.36, 0.85, 0, s10), yaw10, rot=[0, 0, 72])],
                     tags=["golem", "snow"]),
                prop(arm_boxes(-1, s10, thin=True),
                     [pk(0, gp([-4.5, -0.5, 2.0], yaw10, -0.36, 1.24, 0, s10), yaw10, hidden=True, rot=[0, 0, -20]),
                      pk("@arms", gp([-4.5, -0.5, 2.0], yaw10, -0.36, 1.24, 0, s10), yaw10, hidden=False, rot=[0, 0, -42]),
                      pk("@head", gp([-4.5, -0.5, 2.0], yaw10, -0.36, 1.05, 0, s10), yaw10, rot=[0, 0, -62]),
                      pk("end", gp([-4.5, -0.65, 2.0], yaw10, -0.36, 0.85, 0, s10), yaw10, rot=[0, 0, -72])],
                     tags=["golem", "snow"]),
                prop(bucket_boxes(water=False),
                     [pk(0, bkt10_0, 0), pk("@in", bkt10_1, 0), pk("@head", bkt10_2, 0)], tags=["bucket"]),
                prop(PUDDLE_BIG, [pk(0, [-4.55, 0, 2.25], 0, hidden=True),
                                  pk("@in", [-4.55, 0, 2.25], 0, hidden=False)], tags=["puddle", "golem"]),
                prop(PUDDLE_WATER, [pk(0, [-4.4, 0, 2.3], 0, hidden=True),
                                    pk("@head", [-4.4, 0, 2.3], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@himself", [-4.5, 1.2, 2.25], ICE, 16, 1.1, 0.09),
                burst("@in", [-4.55, 0.9, 2.25], WATER, 20, 1.3, 0.1),
                burst("@head", [-4.5, 0.9, 2.0], WATER, 14, 1.0, 0.08),
                burst("@sank", [-4.5, 0.5, 2.0], WATER + ICE, 12, 0.9, 0.07),
            ],
            "cam": [
                ck(0, cam10a, look10a, 56, "linear"),
                cam_at("@poured", 7 / 75, cam10a, look10a, 56, cam10b, look10b, 54),
                cam_at("@in", 21 / 75, cam10a, look10a, 56, cam10b, look10b, 54),
                cam_at("@arms", 37 / 75, cam10a, look10a, 56, cam10b, look10b, 54),
                cam_at("@head", 63 / 75, cam10a, look10a, 56, cam10b, look10b, 54),
                ck("end", cam10b, look10b, 54, "linear"),
            ],
        },
        compose={"see": [see_id("hero"),
                         see_pt([g10[0], 1.05, g10[2]], "golem_0", 0, 24),
                         see_pt([-4.5, 0.55, 2.0], "golem_1", 25, 56),
                         see_pt([-5.0, 0.65, 2.02], "well", 57, 999)], "open": True},
    )

    # 11 - NIGHT: the town drank, and the golem kept melting.
    cam11, look11 = [-2.0, 1.8, 11.2], [-3.95, 1.02, 2.5]
    hero11, na11, nb11 = [-2.7, 0, 4.5], [-5.95, 0, 2.75], [-5.2, 0, 3.1]
    g11 = [-3.65, 0, 3.15]
    yaw11, s11 = -12.0, 0.86
    sb.add_shot(
        "11", fit=False, cut=True, set_name=N, subject="hero", shot="medium",
        props=[held_prop("na-bucket", "bucket", "neighbor-a"),
               held_prop("nb-bucket", "bucket", "neighbor-b")],
        card="night at the well: neighbours gulp from their buckets while the golem slumps lower and lower into a puddle beside the worried ice kid",
        figs={
            "hero": {"at": hero11, "facing": vf(hero11, cam11, [g11[0], 0.9, g11[2]]),
                     "look": [g11[0], 0.9, g11[2]]},
            "neighbor-a": {"at": na11, "facing": vf(na11, cam11, [-4.6, 1.0, 2.2]),
                           "look": [-4.6, 1.0, 2.2]},
            "neighbor-b": {"at": nb11, "facing": vf(nb11, cam11, [-4.6, 1.0, 2.2]),
                           "look": [-4.6, 1.0, 2.2]},
        },
        acts={
            "hero": [act("crouch", 0, len=30, ein=12), act("kneel", "@golem", len=999),
                     act("headDrop", "@golem", len=18), act("expr", "@golem", expr="sad"),
                     act("reach", "@kept", len=16, target=[-3.65, 0.5, 3.15])],
            "neighbor-a": [act("drink", "@drank", len=22), act("expr", "@drank", expr="happy")],
            "neighbor-b": [act("drink", "@drank", len=24), act("expr", "@drank", expr="happy")],
        },
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "held": {"neighbor-a": [{"f": 0, "item": "na-bucket"}],
                     "neighbor-b": [{"f": 0, "item": "nb-bucket"}]},
            "blockProps": [
                *rig_parts(g11, yaw11, s11,
                           body_rows=[(0, g11), ("@golem", [g11[0], -0.10, g11[2]]),
                                      ("@kept", [g11[0], -0.32, g11[2]]),
                                      ("@melting", [g11[0], -0.62, g11[2]], True),
                                      ("end", [g11[0], -0.62, g11[2]], True)],
                           head_rows=[(0, gp(g11, yaw11, 0, 1.56, 0, s11), None, [6, 0, 4]),
                                      ("@golem", gp([g11[0], -0.10, g11[2]], yaw11, 0, 1.56, 0, s11), None, [14, 0, 8]),
                                      ("@kept", [-3.65, 0.86, 3.15], None, [20, 0, 12]),
                                      ("@melting", [-3.65, 0.54, 3.15], None, [24, 0, 16]),
                                      ("end", [-3.65, 0.28, 3.15], None, [26, 0, 18])],
                           arm_r_rows=[(0, gp(g11, yaw11, 0.38, 1.24, 0, s11), None, [0, 0, 18]),
                                       ("@golem", gp([g11[0], -0.10, g11[2]], yaw11, 0.38, 1.24, 0, s11), None, [0, 0, 26]),
                                       ("@kept", gp([g11[0], -0.32, g11[2]], yaw11, 0.38, 1.18, 0, s11), None, [0, 0, 42]),
                                       ("@melting", gp([g11[0], -0.62, g11[2]], yaw11, 0.38, 1.0, 0, s11), True, [0, 0, 58]),
                                       ("end", gp([g11[0], -0.62, g11[2]], yaw11, 0.38, 1.0, 0, s11), True, [0, 0, 58])],
                           arm_l_rows=[(0, gp(g11, yaw11, -0.38, 1.24, 0, s11), None, [0, 0, -18]),
                                       ("@golem", gp([g11[0], -0.10, g11[2]], yaw11, -0.38, 1.24, 0, s11), None, [0, 0, -26]),
                                       ("@kept", gp([g11[0], -0.32, g11[2]], yaw11, -0.38, 1.18, 0, s11), None, [0, 0, -42]),
                                       ("@melting", gp([g11[0], -0.62, g11[2]], yaw11, -0.38, 1.0, 0, s11), True, [0, 0, -58]),
                                       ("end", gp([g11[0], -0.62, g11[2]], yaw11, -0.38, 1.0, 0, s11), True, [0, 0, -58])]),
                prop(PUDDLE_BIG, [pk(0, [-3.65, 0, 3.15], 0, hidden=True),
                                  pk("@kept", [-3.65, 0, 3.15], 0, hidden=False)], tags=["puddle", "golem"]),
                prop(PUDDLE_WATER, [pk(0, [-3.45, 0, 3.25], 0, hidden=True),
                                    pk("@melting", [-3.45, 0, 3.25], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst("@drank", [-4.4, 1.15, 2.4], WATER, 10, 0.8, 0.06),
                burst("@melting", [-3.55, 0.35, 3.2], WATER + ICE, 12, 0.9, 0.07),
            ],
            "cam": [ck(0, cam11, look11, 56, "linear"),
                    ck("end", [-2.05, 1.78, 11.08], look11, 55.5, "linear")],
        },
        compose={"see": [see_id("hero"), see_id("neighbor-a"), see_id("neighbor-b"),
                         see_pt([g11[0], 1.05, g11[2]], "golem_0", 0, 32),
                         see_pt([-3.65, 0.55, 3.15], "golem_1", 33, 999),
                         see_pt([-4.6, 0.65, 2.02], "well_face"),
                         see_pt([-4.6, 3.15, 3.02], "well_roof")], "open": True},
    )

    # 12 - I carried him to the ice house. That's when I knew.
    cam12a, look12a = [-5.4, 1.6, 10.2], [-8.5, 1.0, 4.0]
    cam12b, look12b = [-6.0, 1.58, 9.9], [-8.0, 1.0, 5.05]
    hero12_keys = [(0, [-7.85, 0, 3.35], -14, "walk"),
                   (16, [-7.6, 0, 3.85], -16, "walk"),
                   ("@ice", [-7.8, 0, 4.25], -18, "walk"),
                   ("@house", [-7.9, 0, 4.6], -19, "walk"),
                   ("@that's", [-7.95, 0, 4.95], -19, "idle"),
                   ("@knew", [-7.97, 0, 5.1], -18, "idle"),
                   ("end", [-7.97, 0, 5.12], -18, "idle")]
    sb.add_shot(
        "12", fit=False, cut=True, set_name=N, subject="hero", shot="wide",
        sub_shots=[
            sub("wide", {"at": [-7.9, 1.0, 3.8]}, 0, "@that's", -16, 7, 56),
            sub("medium", {"at": [-7.96, 1.05, 5.0]}, "@that's", "end", -13, 4, 50, cut=True),
        ],
        card="night: the ice kid carries the golem's pumpkin head to the ice house, a trail of drips behind him; he stops by the freezer and knows what to do",
        figs={
            "hero": {"keys": [key(f, at, facing, gait) for f, at, facing, gait in hero12_keys]},
        },
        acts={
            "hero": [act("expr", "@house", expr="worried"), act("doubleTake", "@that's", len=16),
                     act("nod", "@knew", n=2, len=14), act("expr", "@knew", expr="excited")],
        },
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                prop(head_boxes(0.66),
                     [pk(f, [at[0] + 0.36, 0.84, at[2] + 0.14], 8) for f, at, _, _ in hero12_keys],
                     tags=["pumpkin", "golem"]),
                *freezer_props(),
                prop(PUDDLE_BOXES[:1], [pk(0, [-7.95, 0, 3.15], 0, hidden=True),
                                        pk(8, [-7.95, 0, 3.15], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-7.95, 0, 3.75], 0, hidden=True),
                                        pk(20, [-7.95, 0, 3.75], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-7.95, 0, 4.35], 0, hidden=True),
                                        pk(34, [-7.95, 0, 4.35], 0, hidden=False)], tags=["puddle"]),
                prop(PUDDLE_BOXES[:1], [pk(0, [-7.98, 0, 4.75], 0, hidden=True),
                                        pk(50, [-7.98, 0, 4.75], 0, hidden=False)], tags=["puddle"]),
            ],
            "bursts": [
                burst(8, [-7.95, 0.5, 3.2], WATER, 7, 0.6, 0.05),
                burst(20, [-7.95, 0.5, 3.8], WATER, 7, 0.6, 0.05),
                burst(34, [-7.95, 0.5, 4.4], WATER, 7, 0.6, 0.05),
                burst(50, [-7.98, 0.5, 4.8], WATER, 8, 0.6, 0.05),
            ],
            "cam": [
                ck(0, cam12a, look12a, 56, "linear"),
                ck("@that's-1", [-5.55, 1.58, 10.03], [-8.5, 1.0, 4.05], 55, "linear"),
                ck("@that's", cam12b, look12b, 50, "linear", cut=True),
                ck("@knew", [-6.08, 1.56, 9.82], look12b, 49.5, "linear"),
                ck("end", [-6.12, 1.55, 9.78], [-8.0, 0.98, 5.08], 49, "linear"),
            ],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-7.5, 1.05, 3.5], "pumpkin_1", 0, 23),
                         see_pt([-7.55, 1.05, 4.5], "pumpkin_2", 24, 46),
                         see_pt([-7.63, 1.05, 5.24], "pumpkin_3", 47, 999),
                         see_pt([-10.0, 0.45, 4.4], "freezer", 0, 46)], "open": True},
    )

    # 13 - I put the pumpkin in the freezer. I waited all night.
    cam13a, look13a = [-7.15, 1.66, 9.6], [-8.9, 1.0, 4.6]
    cam13b, look13b = [-7.3, 1.62, 9.35], [-8.9, 0.98, 4.58]
    hero13 = [-8.4, 0, 4.95]
    pk13_0, pk13_1, pk13_2, pk13_3 = [-9.25, 0.98, 4.6], [-9.42, 0.94, 4.48], [-9.82, 0.86, 4.2], [-10.0, 0.6, 4.02]
    sb.add_shot(
        "13", fit=False, cut=True, set_name=N, subject="hero", shot="medium",
        card="the ice kid lowers the pumpkin into the open freezer, closes the lid and sits waiting through the long night",
        figs={
            "hero": {"at": hero13, "facing": vf(hero13, cam13a, [-9.1, 1.05, 4.55], max_az=34),
                     "look": [-9.1, 1.05, 4.55]},
        },
        acts={
            "hero": [act("crouch", 0, len=30, ein=10), act("doubleTake", "@pumpkin", len=16),
                     act("expr", "@freezer", expr="worried"),
                     act("sit", "@waited", len=999, ein=12),
                     act("expr", "@night", expr="sad")],
        },
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                prop(head_boxes(0.86),
                     [pk(0, pk13_0, 0), pk("@put", pk13_1, 0), pk("@pumpkin", pk13_2, 0),
                      pk("@in", pk13_3, 0), pk("@freezer", [-10.0, 0.56, 4.0], 0, hidden=True),
                      pk("end", [-10.0, 0.56, 4.0], 0, hidden=True)],
                     tags=["pumpkin", "golem"]),
                *freezer_props(lid_keys=[
                    pk(0, LID_OPEN, 0, rot=LID_OPEN_ROT),
                    pk("@in", LID_OPEN, 0, rot=LID_OPEN_ROT),
                    pk("@freezer", LID_CLOSED, 0, rot=[0, 0, 0]),
                    pk("end", LID_CLOSED, 0, rot=[0, 0, 0]),
                ]),
            ],
            "bursts": [
                burst("@freezer", [-10.0, 0.82, 4.12], FROST, 12, 0.8, 0.06),
                burst("@waited", [-9.75, 0.55, 4.45], FROST, 8, 0.5, 0.05),
            ],
            "cam": [
                ck(0, cam13a, look13a, 54, "linear"),
                cam_at("@put", 6 / 73, cam13a, look13a, 54, cam13b, look13b, 52),
                cam_at("@pumpkin", 17 / 73, cam13a, look13a, 54, cam13b, look13b, 52),
                cam_at("@in", 25 / 73, cam13a, look13a, 54, cam13b, look13b, 52),
                cam_at("@freezer", 36 / 73, cam13a, look13a, 54, cam13b, look13b, 52),
                cam_at("@waited", 55 / 73, cam13a, look13a, 54, cam13b, look13b, 52),
                cam_at("@night", 66 / 73, cam13a, look13a, 54, cam13b, look13b, 52),
                ck("end", cam13b, look13b, 52, "linear"),
            ],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-10.0, 0.55, 4.42], "freezer"),
                         see_pt([-9.7, 0.8, 4.3], "pumpkin", 0, 35)], "open": True},
    )

    # 14 - Nothing. (silent held beat on the closed freezer)
    sb.add_shot(
        "14", fit=False, cut=True, set_name=N, subject={"at": [-10.0, 0.5, 4.42]}, shot="closeup",
        card="a silent beat of night - the closed freezer sits still under the stars, nothing moves",
        raw={
            "sky": NIGHT_SKY,
            "tags": ["block_ecu", "empty_beat"],
            "blockProps": [
                *freezer_props(),
                prop([bx([0.10, 0.10, 0.02], [0, 0, 0], "block/white_wool", color="#f4fdff"),
                      bx([0.18, 0.03, 0.02], [0, 0.04, 0], color="#ffffff")],
                     [pk(0, [-9.86, 0.84, 4.05], 0, hidden=True),
                      pk(2, [-9.86, 0.84, 4.05], 0, hidden=False)], tags=["frost"], shadow=False),
            ],
            "bursts": [
                burst(2, [-9.86, 0.86, 4.05], SPARKLE, 6, 0.4, 0.04),
            ],
            "cam": [ck(0, [-8.6, 1.42, 7.2], [-10.0, 0.85, 4.0], 40, "linear"),
                    ck("end", [-8.75, 1.4, 6.95], [-10.0, 0.85, 4.0], 38, "linear")],
        },
        compose={"see": [see_pt([-10.0, 0.5, 4.42], "freezer")], "open": True},
    )

    # 15 - I checked at midnight. Nothing.
    cam15a, look15a = [-6.65, 1.67, 9.75], [-9.15, 1.02, 4.6]
    cam15b, look15b = [-6.85, 1.62, 9.45], [-9.2, 0.98, 4.58]
    hero15 = [-8.5, 0, 4.95]
    sb.add_shot(
        "15", fit=False, cut=True, set_name=N, subject="hero", shot="medium",
        card="at midnight the ice kid lifts the freezer lid - the open box is still empty, and he shakes his head in the dark",
        figs={
            "hero": {"at": hero15, "facing": vf(hero15, cam15a, [-9.15, 1.02, 4.6], max_az=34),
                     "look": [-9.15, 1.02, 4.6]},
        },
        acts={
            "hero": [act("crouch", 0, len=16, ein=8), act("lift", "@checked", len=14),
                     act("expr", "@midnight", expr="worried"),
                     act("headShake", "@nothing", len=14), act("expr", "@nothing", expr="sad")],
        },
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *freezer_props(lid_keys=[
                    pk(0, LID_CLOSED, 0, rot=[0, 0, 0]),
                    pk("@midnight", LID_OPEN, 0, rot=LID_OPEN_ROT),
                    pk("@nothing", LID_CLOSED, 0, rot=[0, 0, 0]),
                    pk("end", LID_CLOSED, 0, rot=[0, 0, 0]),
                ]),
            ],
            "bursts": [
                burst("@midnight", [-10.0, 0.85, 4.1], FROST, 10, 0.7, 0.06),
                burst("@nothing", [-9.9, 0.55, 4.2], FROST, 6, 0.5, 0.04),
            ],
            "cam": [ck(0, cam15a, look15a, 52, "linear"),
                    ck("end", cam15b, look15b, 51, "linear")],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-10.0, 0.5, 4.42], "freezer")], "open": True},
    )

    # 16 - DAWN: the freezer was frosted all over.
    cam16a, look16a = [-6.7, 1.56, 9.45], [-9.25, 0.82, 4.45]
    cam16b, look16b = [-6.8, 1.54, 9.2], [-9.25, 0.8, 4.45]
    hero16 = [-8.45, 0, 5.3]
    lk16 = [-8.67, 1.18, 7.79]
    frost_boxes = [
        bx([1.04, 0.08, 0.84], [0, 0.90, -0.01], "block/snow"),
        bx([0.26, 0.12, 0.22], [-0.28, 0.98, -0.05], "block/snow"),
        bx([0.22, 0.10, 0.20], [0.26, 0.96, 0.10], "block/snow"),
        bx([0.05, 0.22, 0.05], [-0.32, 0.58, 0.40], "block/snow"),
        bx([0.05, 0.18, 0.05], [-0.10, 0.62, 0.40], "block/snow"),
        bx([0.05, 0.24, 0.05], [0.12, 0.56, 0.40], "block/snow"),
        bx([0.05, 0.16, 0.05], [0.34, 0.64, 0.40], "block/snow"),
        bx([1.40, 0.10, 1.00], [-0.10, 0, 0.10], "block/snow"),
        bx([0.70, 0.12, 0.60], [0.55, 0, 0.35], "block/snow"),
        bx([0.60, 0.10, 0.50], [-0.55, 0, 0.30], "block/snow"),
    ]
    sb.add_shot(
        "16", fit=False, cut=True, set_name=DA, subject="hero", shot="three_quarter",
        card="dawn breaks over the yard - the freezer is buried under a thick cap of frost, and the ice kid sits up in shock",
        figs={
            "hero": {"at": hero16, "facing": vfc(hero16, cam16a, lk16, max_az=26),
                     "look": lk16},
        },
        acts={
            "hero": [act("crouch", 0, len=16, ein=6), act("doubleTake", "@dawn", len=14),
                     act("expr", "@frosted", expr="shock"),
                     act("palms", "@over", len=12)],
        },
        raw={
            "sky": DAWN_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *freezer_props(),
                prop(frost_boxes, [pk(0, [-10.0, 0, 4.0], 0)], tags=["frost"]),
            ],
            "bursts": [
                burst("@frosted", [-10.0, 0.92, 4.2], FROST, 12, 0.7, 0.06),
                burst("@over", [-10.0, 1.0, 4.1], ICE, 10, 0.7, 0.05),
            ],
            "cam": [ck(0, cam16a, look16a, 52, "linear"),
                    ck("end", cam16b, look16b, 51, "linear")],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-10.0, 0.7, 4.42], "freezer")], "open": True},
    )

    # 17 - I opened it. Two little coal eyes blinked.
    cam17a, look17a = [-7.3, 1.56, 9.4], [-8.95, 0.82, 4.5]
    hero17 = [-8.45, 0, 4.95]
    pk17 = [-10.0, 0.65, 4.02]
    pk17b = [-10.0, 0.70, 4.02]
    lk17 = [-8.76, 1.2, 7.13]
    sb.add_shot(
        "17", fit=False, cut=True, set_name=DA, subject="hero", shot="medium",
        card="the ice kid throws the lid open - inside the freezer sits a small pumpkin head, and two little coal eyes blink awake",
        figs={
            "hero": {"at": hero17, "facing": vfc(hero17, cam17a, lk17, max_az=26),
                     "look": lk17},
        },
        acts={
            "hero": [act("crouch", 0, len=18, ein=8), act("lift", "@opened", len=14),
                     act("palms", "@eyes", len=18), act("expr", "@eyes", expr="excited"),
                     act("bounce", "@blinked", len=16, n=1, hop=0.08),
                     act("nod", "@blinked", n=2, len=14), act("expr", "@blinked", expr="happy")],
        },
        raw={
            "sky": DAWN_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *freezer_props(lid_keys=[
                    pk(0, LID_CLOSED, 0, rot=[0, 0, 0]),
                    pk("@opened", LID_OPEN, 0, rot=LID_OPEN_ROT),
                    pk("end", LID_OPEN, 0, rot=LID_OPEN_ROT),
                ]),
                prop(head_boxes(0.72, eyes=False),
                     [pk(0, pk17, 0, hidden=True), pk("@opened", pk17, 0, hidden=False),
                      pk("@two", pk17b, 0), pk("end", pk17b, 0)],
                     tags=["pumpkin", "golem"]),
                prop([bx([0.10, 0.10, 0.05], [0.10, 0.26, 0.25], color="#141414"),
                      bx([0.10, 0.10, 0.05], [-0.10, 0.26, 0.25], color="#141414")],
                     [pk(0, pk17b, 0, hidden=True), pk("@eyes", pk17b, 0, hidden=False),
                      pk(45, pk17b, 0, hidden=True), pk("@blinked", pk17b, 0, hidden=False),
                      pk("end", pk17b, 0)],
                     tags=["coal", "eyes"], shadow=False),
            ],
            "bursts": [
                burst("@opened", [-10.0, 1.05, 4.15], FROST, 10, 0.8, 0.06),
                burst("@eyes", [-10.0, 0.88, 4.28], ORANGE, 14, 0.8, 0.06),
            ],
            "cam": [ck(0, cam17a, look17a, 49, "linear"),
                    ck("end", [-7.42, 1.54, 9.2], look17a, 48.5, "linear")],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-10.0, 0.5, 4.42], "freezer"),
                         see_pt([-10.0, 0.9, 4.25], "pumpkin_face", 7, 999)], "open": True},
    )

    # 18 - He was back. Small, but back.
    cam18a, look18a = [-7.0, 1.5, 10.3], [-8.7, 0.92, 5.25]
    hero18 = [-8.25, 0, 5.15]
    g18 = [-9.35, 0, 5.35]
    yaw18, s18 = -8.0, 0.82
    lk18 = [-8.71, 1.18, 7.51]
    g18_hi, g18_lo, g18_mid = [-9.35, 0.38, 5.35], [-9.35, 0.02, 5.35], [-9.35, 0.16, 5.35]
    h18 = lambda b: gp(b, yaw18, 0, 1.56, 0, s18)
    a18r = lambda b: gp(b, yaw18, 0.38, 1.24, 0, s18)
    a18l = lambda b: gp(b, yaw18, -0.38, 1.24, 0, s18)
    sb.add_shot(
        "18", fit=False, cut=True, set_name=DA, subject="hero", shot="medium",
        card="the ice kid reaches out as a tiny snow golem bounces up out of the freezer - small, wobbly, and alive",
        figs={
            "hero": {"at": hero18, "facing": vfc(hero18, cam18a, lk18, max_az=26),
                     "look": lk18},
        },
        acts={
            "hero": [act("reach", "@was", len=12, target=[-9.35, 0.80, 5.35]),
                     act("wave", "@back", side="r", len=20),
                     act("bounce", "@Small", len=16, n=1, hop=0.1),
                     act("expr", "@back", expr="happy_tears"),
                     act("expr", "@Small", expr="excited")],
        },
        raw={
            "sky": DAWN_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *freezer_props(lid_keys=[
                    pk(0, LID_OPEN, 0, rot=LID_OPEN_ROT),
                    pk("end", LID_OPEN, 0, rot=LID_OPEN_ROT),
                ]),
                *rig_parts(g18_hi, yaw18, s18,
                           body_rows=[(0, g18_hi, True), ("@was", g18_hi, False), ("@back", g18_lo),
                                      ("@Small", g18_mid), (36, g18), ("end", g18)],
                           head_rows=[(0, h18(g18_hi), True), ("@was", h18(g18_hi), False, [0, 0, -6]),
                                      ("@back", h18(g18_lo), None, [6, 0, 8]),
                                      ("@Small", h18(g18_mid), None, [-4, 0, -8]),
                                      (36, h18(g18), None, [2, 0, 4]), ("end", h18(g18), None, [0, 0, 0])],
                           arm_r_rows=[(0, a18r(g18_hi), True), ("@was", a18r(g18_hi), False, [0, 0, 10]),
                                       ("@back", a18r(g18_lo), None, [0, 0, -28]),
                                       ("@Small", a18r(g18_mid), None, [0, 0, 20]),
                                       (36, a18r(g18), None, [0, 0, 6]), ("end", a18r(g18), None, [0, 0, 8])],
                           arm_l_rows=[(0, a18l(g18_hi), True), ("@was", a18l(g18_hi), False, [0, 0, -10]),
                                       ("@back", a18l(g18_lo), None, [0, 0, 28]),
                                       ("@Small", a18l(g18_mid), None, [0, 0, -20]),
                                       (36, a18l(g18), None, [0, 0, -6]), ("end", a18l(g18), None, [0, 0, -8])]),
            ],
            "bursts": [
                burst("@was", [-9.35, 0.9, 5.35], FROST, 12, 0.8, 0.06),
                burst("@back", [-9.35, 0.7, 5.35], SPARKLE, 12, 0.8, 0.06),
                burst("@Small", [-9.35, 0.95, 5.35], GOLD, 12, 0.8, 0.06),
            ],
            "cam": [ck(0, cam18a, look18a, 50, "linear"),
                    ck("end", [-7.02, 1.49, 10.2], look18a, 49.7, "linear")],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-9.35, 0.95, 5.35], "golem", 7, 999),
                         see_pt([-10.0, 0.55, 4.42], "freezer")], "open": True},
    )

    # 19 - The whole town came to see him.
    cam19, look19 = [-4.6, 2.25, 11.8], [-8.35, 1.05, 4.3]
    hero19, tk19, dad19 = [-7.35, 0, 5.55], [-9.0, 0, 3.65], [-9.55, 0, 5.5]
    mayor19, na19, nb19 = [-9.85, 0, 3.45], [-10.0, 0, 5.45], [-7.6, 0, 4.45]
    g19 = [-8.55, 0, 4.45]
    yaw19, s19 = -8.0, 0.68
    h19, a19r, a19l = gp(g19, yaw19, 0, 1.56, 0, s19), gp(g19, yaw19, 0.38, 1.24, 0, s19), gp(g19, yaw19, -0.38, 1.24, 0, s19)
    sb.add_shot(
        "19", fit=False, cut=True, set_name=DA, subject="hero", shot="wide",
        card="the whole town crowds into the yard around the tiny snow golem - waving, bouncing and cheering as the kid throws his arms up",
        figs={
            "hero": {"at": hero19, "facing": vf(hero19, cam19, [-8.55, 1.15, 4.45], max_az=34),
                     "look": [-8.55, 1.15, 4.45]},
            "town-kid": {"at": tk19, "facing": vf(tk19, cam19, [-8.55, 1.0, 4.45], max_az=34),
                         "look": [-8.55, 1.0, 4.45]},
            "dad": {"at": dad19, "facing": vf(dad19, cam19, [-8.55, 1.2, 4.45], max_az=34),
                    "look": [-8.55, 1.2, 4.45]},
            "mayor": {"at": mayor19, "facing": vf(mayor19, cam19, [-8.55, 1.2, 4.45], max_az=34),
                      "look": [-8.55, 1.2, 4.45]},
            "neighbor-a": {"at": na19, "facing": vf(na19, cam19, [-8.55, 1.1, 4.45], max_az=34),
                           "look": [-8.55, 1.1, 4.45]},
            "neighbor-b": {"at": nb19, "facing": vf(nb19, cam19, [-8.55, 1.1, 4.45], max_az=34),
                           "look": [-8.55, 1.1, 4.45]},
        },
        acts={
            "hero": [act("armsUp", "@whole", len=18), act("wave", "@came", len=20),
                     act("expr", "@whole", expr="happy")],
            "town-kid": [act("bounce", 0, len=40, n=2, every=12, hop=0.08),
                         act("expr", "@whole", expr="excited")],
            "dad": [act("nod", "@whole", n=2, len=14), act("expr", "@came", expr="happy")],
            "mayor": [act("nod", "@see", n=2, len=14), act("expr", "@whole", expr="happy")],
            "neighbor-a": [act("wave", "@came", len=20), act("expr", "@see", expr="happy")],
            "neighbor-b": [act("armsUp", "@see", len=14), act("expr", "@came", expr="happy")],
        },
        raw={
            "sky": DAWN_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(g19, yaw19, s19,
                           body_rows=[(0, g19), ("@came", [g19[0], 0.04, g19[2]]),
                                      ("@see", [g19[0], 0.02, g19[2]]), ("end", g19)],
                           head_rows=[(0, h19, None, [0, 0, -4]),
                                      ("@came", h19, None, [2, 0, 10]),
                                      ("@see", h19, None, [2, 0, -10]),
                                      ("end", h19, None, [0, 0, 4])],
                           arm_r_rows=[(0, a19r, None, [0, 0, 18]),
                                       ("@came", a19r, None, [0, 0, -40]),
                                       ("@see", a19r, None, [0, 0, -20]),
                                       ("end", a19r, None, [0, 0, -34])],
                           arm_l_rows=[(0, a19l, None, [0, 0, -18]),
                                       ("@came", a19l, None, [0, 0, 40]),
                                       ("@see", a19l, None, [0, 0, 20]),
                                       ("end", a19l, None, [0, 0, 34])]),
            ],
            "bursts": [
                burst("@came", [-8.0, 1.6, 5.0], CONFETTI, 16, 1.0, 0.07),
                burst("@see", [-8.4, 1.45, 4.5], CONFETTI, 14, 1.0, 0.07),
            ],
            "cam": [ck(0, cam19, look19, 60, "linear"),
                    ck("end", [-4.62, 2.24, 11.74], look19, 59.8, "linear")],
        },
        compose={"see": [see_id("hero"), see_id("town-kid"), see_id("mayor"),
                         see_id("neighbor-a"), see_id("neighbor-b"),
                         see_pt([g19[0], 0.85, g19[2]], "golem")], "open": True},
    )

    # 20 - The mayor said, "Build that golem a cold room."
    cam20a, look20a = [-5.3, 1.68, 11.6], [-8.8, 1.08, 4.9]
    cam20b = [-5.35, 1.66, 11.25]
    mayor20, dad20, hero20 = [-8.55, 0, 5.05], [-10.15, 0, 5.5], [-7.5, 0, 5.6]
    g20 = [-9.85, 0, 4.85]
    yaw20, s20 = -10.0, 0.68
    h20, a20r, a20l = gp(g20, yaw20, 0, 1.56, 0, s20), gp(g20, yaw20, 0.38, 1.24, 0, s20), gp(g20, yaw20, -0.38, 1.24, 0, s20)
    sb.add_shot(
        "20", fit=False, cut=True, set_name=DA, subject="mayor", shot="medium",
        card='the mayor points to the ice house and declares "Build that golem a cold room" - the kid and dad nod while the little golem cheers',
        figs={
            "mayor": {"at": mayor20, "facing": vf(mayor20, cam20a, [mayor20[0] - 0.1, 1.2, 5.4]),
                      "look": cam20a},
            "dad": {"at": dad20, "facing": vf(dad20, cam20a, [mayor20[0], 1.3, mayor20[2]], max_az=38),
                    "look": [mayor20[0], 1.3, mayor20[2]]},
            "hero": {"at": hero20, "facing": vf(hero20, cam20a, [-9.0, 1.2, 4.9], max_az=38),
                     "look": [-9.0, 1.2, 4.9]},
        },
        acts={
            "mayor": [act("talk", 0, len=999), act("armsUp", "@build", len=18),
                      act("lift", "@cold", len=16), act("nod", "@room", n=2, len=14),
                      act("expr", "@cold", expr="excited")],
            "hero": [act("nod", "@cold", n=2, len=14), act("expr", "@room", expr="happy")],
            "dad": [act("nod", "@build", n=2, len=14), act("expr", "@room", expr="happy")],
        },
        raw={
            "sky": DAWN_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *freezer_props(),
                *rig_parts(g20, yaw20, s20,
                           body_rows=[(0, g20), ("@build", [g20[0], 0.05, g20[2]]),
                                      ("@cold", [g20[0], 0.02, g20[2]]),
                                      ("@room", [g20[0], 0.04, g20[2]]), ("end", g20)],
                           head_rows=[(0, h20, None, [4, 0, -4]),
                                      ("@build", h20, None, [0, 0, 8]),
                                      ("@cold", h20, None, [0, 0, -6]),
                                      ("@room", h20, None, [0, 0, 6]),
                                      ("end", h20, None, [2, 0, 0])],
                           arm_r_rows=[(0, a20r, None, [0, 0, 18]),
                                       ("@build", a20r, None, [0, 0, -40]),
                                       ("@cold", a20r, None, [0, 0, -20]),
                                       ("@room", a20r, None, [0, 0, -44]),
                                       ("end", a20r, None, [0, 0, -24])],
                           arm_l_rows=[(0, a20l, None, [0, 0, -18]),
                                       ("@build", a20l, None, [0, 0, 40]),
                                       ("@cold", a20l, None, [0, 0, 20]),
                                       ("@room", a20l, None, [0, 0, 44]),
                                       ("end", a20l, None, [0, 0, 24])]),
            ],
            "bursts": [
                burst("@room", [-10.0, 1.6, 3.2], ICE, 14, 0.9, 0.07),
                burst("@build", [-8.5, 1.5, 5.05], SPARKLE, 12, 0.8, 0.06),
            ],
            "cam": [ck(0, cam20a, look20a, 56, "linear"),
                    ck("end", cam20b, look20a, 55.5, "linear")],
        },
        compose={"see": [see_id("mayor"), see_id("hero"),
                         see_pt([g20[0], 0.85, g20[2]], "golem"),
                         see_pt([-10.6, 1.45, 3.01], "ice_face")], "open": True},
    )

    # 21 - Now he lives by the well in a house of ice.
    cam21a, look21a = [-2.0, 1.75, 11.4], [-6.4, 0.95, 3.6]
    cam21b, look21b = [-2.12, 1.77, 11.18], [-6.42, 0.96, 3.6]
    hero21, dad21, g21 = [-5.38, 0, 6.45], [-4.72, 0, 6.4], [-6.35, 0, 6.45]
    yaw21, s21 = 22.0, 0.82
    h21, a21r, a21l = gp(g21, yaw21, 0, 1.56, 0, s21), gp(g21, yaw21, 0.38, 1.24, 0, s21), gp(g21, yaw21, -0.38, 1.24, 0, s21)
    bkt21 = [-6.55, 0, 6.9]
    lk21h = [-5.25, 1.2, 8.75]
    lk21d = [-4.7, 1.22, 8.85]
    sb.add_shot(
        "21", fit=False, cut=True, set_name=DA, subject="hero", shot="wide",
        card="wide dawn view of the square - the golem now lives between the well and the ice house, bucket at his feet, kid and dad beaming",
        figs={
            "hero": {"at": hero21, "facing": vfc(hero21, cam21a, lk21h, max_az=24),
                     "look": lk21h},
            "dad": {"at": dad21, "facing": vfc(dad21, cam21a, lk21d, max_az=24),
                    "look": lk21d},
        },
        acts={
            "hero": [act("wave", "@lives", side="r", len=8), act("expr", "@lives", expr="happy"),
                     act("bounce", "@well", len=12, n=1, hop=0.07),
                     act("thumbsUp", "@house", side="r", len=14), act("expr", "@house", expr="happy")],
            "dad": [act("wave", "@lives", side="l", len=8), act("expr", "@lives", expr="happy"),
                    act("nod", "@well", n=2, len=12),
                    act("thumbsUp", "@house", side="r", len=14), act("expr", "@house", expr="happy")],
        },
        raw={
            "sky": DAWN_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(g21, yaw21, s21,
                           body_rows=[(0, g21), ("@lives", [g21[0], 0.05, g21[2]]),
                                      ("@well", [g21[0], 0.02, g21[2]]), ("end", g21)],
                           head_rows=[(0, h21, None, [0, 0, -4]),
                                      ("@lives", h21, None, [4, 0, 8]),
                                      ("@well", h21, None, [0, 0, -6]),
                                      ("end", h21, None, [2, 0, 0])],
                           arm_r_rows=[(0, a21r, None, [0, 0, 18]),
                                       ("@lives", a21r, None, [0, 0, -40]),
                                       ("@well", a21r, None, [0, 0, -18]),
                                       ("end", a21r, None, [0, 0, -10])],
                           arm_l_rows=[(0, a21l, None, [0, 0, -18]),
                                       ("@lives", a21l, None, [0, 0, 40]),
                                       ("@well", a21l, None, [0, 0, 18]),
                                       ("end", a21l, None, [0, 0, 10])]),
                prop(bucket_boxes(), [pk(0, bkt21, 0)], tags=["bucket"]),
            ],
            "bursts": [
                burst("@lives", [-5.7, 1.5, 6.1], SPARKLE, 12, 0.8, 0.06),
                burst("@well", [-4.6, 1.5, 2.4], WATER + GOLD, 14, 0.9, 0.07),
            ],
            "cam": [ck(0, cam21a, look21a, 60, "linear"),
                    ck("end", cam21b, look21b, 59.4, "linear")],
        },
        compose={"see": [see_id("hero"), see_id("dad"),
                         see_pt([g21[0], 0.9, g21[2]], "golem"),
                         see_pt([-4.5, 0.65, 2.02], "well_face"),
                         see_pt([-4.5, 3.15, 3.02], "well_roof"),
                         see_pt([-10.0, 1.45, 3.01], "ice_face")], "open": True},
    )

    # 22 - He still carries water. But now everyone says thank you.
    cam22a, look22a = [-4.2, 1.58, 11.0], [-4.18, 1.02, 5.5]
    cam22b, look22b = [-4.2, 1.57, 10.9], [-4.18, 1.02, 5.5]
    hero22_keys = [(0, [-4.05, 0, 5.5], -14, "walk"),
                   (12, [-4.1, 0, 5.65], -14, "walk"),
                   ("@but", [-4.14, 0, 5.82], -14, "walk"),
                   ("@everyone", [-4.15, 0, 5.97], -18, "idle"),
                   ("end", [-4.15, 0, 5.97], -18, "idle")]
    na22, nb22, tk22 = [-5.22, 0, 4.55], [-3.5, 0, 4.4], [-3.55, 0, 5.7]
    lk22a = [-4.72, 1.35, 5.2]
    lk22b = [-4.5, 1.32, 5.9]
    lk22k = [-4.3, 1.1, 6.5]
    yaw22, s22 = 66.0, 0.68
    cp22 = [(0, [-4.35, 0, 5.05]), (12, [-4.52, 0, 5.12]),
            (28, [-4.72, 0, 5.19]), (42, [-4.86, 0, 5.24]), ("end", [-4.88, 0, 5.26])]
    sb.add_shot(
        "22", fit=False, cut=True, set_name=DA, subject="hero", shot="wide",
        card="the golem still carries his water bucket across the square, but now the kid and every neighbour wave and say thank you",
        figs={
            "hero": {"keys": [key(f, at, facing, gait) for f, at, facing, gait in hero22_keys]},
            "neighbor-a": {"at": na22, "facing": vfc(na22, cam22a, lk22a, max_az=22),
                           "look": lk22a},
            "neighbor-b": {"at": nb22, "facing": vfc(nb22, cam22a, lk22b, max_az=22),
                           "look": lk22b},
            "town-kid": {"at": tk22, "facing": vfc(tk22, cam22a, lk22k, max_az=24),
                         "look": lk22k},
        },
        acts={
            "hero": [act("wave", "@everyone", side="r", len=16), act("thumbsUp", "@thank", side="r", len=14),
                     act("expr", "@thank", expr="happy")],
            "neighbor-a": [act("wave", "@everyone", side="r", len=22), act("nod", "@thank", n=2, len=14),
                           act("expr", "@thank", expr="happy")],
            "neighbor-b": [act("wave", "@everyone", side="l", len=22), act("nod", "@thank", n=2, len=14),
                           act("expr", "@thank", expr="happy")],
            "town-kid": [act("wave", "@everyone", side="r", len=20),
                         act("bounce", 22, len=30, n=2, every=13, hop=0.08),
                         act("expr", "@everyone", expr="excited")],
        },
        raw={
            "sky": DAWN_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *rig_parts(cp22[0][1], yaw22, s22,
                           body_rows=[(f, b) for f, b in cp22],
                           head_rows=[(f, gp(b, yaw22, 0, 1.56, 0, s22), None, r)
                                      for (f, b), r in zip(cp22, [[4, 0, -4], [0, 0, 6], [0, 0, -6],
                                                                  [0, 0, 4], [0, 0, 0]])],
                           arm_r_rows=[(f, gp(b, yaw22, 0.38, 1.24, 0, s22), None, [0, 0, r])
                                       for (f, b), r in zip(cp22, [18, -10, 16, -8, 10])],
                           arm_l_rows=[(f, gp(b, yaw22, -0.38, 1.24, 0, s22), None, [0, 0, -r])
                                       for (f, b), r in zip(cp22, [18, -10, 16, -8, 10])]),
                prop(bucket_boxes(),
                     [pk(f, gp(b, yaw22, 0.62, 0.36, 0.15, s22), yaw22) for f, b in cp22],
                     tags=["bucket"]),
            ],
            "bursts": [
                burst("@everyone", [-4.75, 1.5, 5.3], SPARKLE, 12, 0.8, 0.06),
                burst("@thank", [-4.9, 1.4, 5.35], GOLD, 14, 0.9, 0.07),
            ],
            "cam": [ck(0, cam22a, look22a, 52, "linear"),
                    ck("end", cam22b, look22b, 51.6, "linear")],
        },
        compose={"see": [see_id("hero"), see_id("neighbor-a"), see_id("neighbor-b"),
                         see_id("town-kid"),
                         see_pt([-4.68, 0.82, 5.03], "golem_0", 0, 11),
                         see_pt([-4.6, 0.85, 5.15], "golem_1", 12, 30),
                         see_pt([-4.88, 0.85, 5.26], "golem_2", 31, 999)], "open": True},
    )

    # 23 - And every night he sleeps. Snow golems never slept before.
    cam23a, look23a = [-7.0, 1.62, 11.15], [-9.35, 0.66, 5.95]
    cam23b, look23b = [-7.15, 1.6, 10.9], [-9.35, 0.64, 5.95]
    hero23 = [-8.5, 0, 6.55]
    sb.add_shot(
        "23", fit=False, cut=True, set_name=N, subject="hero", shot="medium",
        card="cozy night by the ice house: the golem sleeps in a little snow bed while the kid sits beside him, waving goodnight as Zzz marks drift up",
        figs={
            "hero": {"at": hero23, "facing": vf(hero23, cam23a, [-10.0, 0.75, 6.1], max_az=26),
                     "look": [-10.0, 0.75, 6.1]},
        },
        acts={
            "hero": [act("sit", 0, len=999, ein=14), act("nod", 16, len=16),
                     act("expr", 22, expr="happy"), act("wave", 44, len=18),
                     act("expr", 60, expr="happy")],
        },
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "blockProps": [
                *bed_props(),
                *freezer_props(),
            ],
            "worldMarks": [
                worldmark([-9.92, 0.98, 6.21], "z", "#dff4ff", 1.0, 12, 42),
                worldmark([-9.72, 1.18, 6.27], "z", "#dff4ff", 1.2, 26, 42),
                worldmark([-9.5, 1.44, 6.33], "z", "#dff4ff", 1.4, 42, 42),
            ],
            "bursts": [
                burst(33, [-10.0, 0.65, 6.05], WARM, 8, 0.4, 0.05),
            ],
            "cam": [ck(0, cam23a, look23a, 54, "linear"),
                    ck("end", cam23b, look23b, 53, "linear")],
        },
        compose={"see": [see_id("hero"),
                         see_pt([-10.0, 0.45, 5.9], "sleeping_golem")], "open": True},
    )

    # 24 - In this town, even a snow golem gets to rest.
    cam24a, look24a = [-7.9, 1.2, 11.6], [-9.68, 0.95, 6.0]
    cam24b, look24b = [-7.88, 1.19, 11.52], [-9.68, 0.95, 6.0]
    hero24, dad24 = [-8.95, 0, 6.6], [-10.35, 0, 6.6]
    lk24 = [-9.35, 1.22, 7.65]
    sb.add_shot(
        "24", fit=False, cut=True, set_name=DA, subject="hero", shot="wide",
        card="dawn finale: the kid and dad watch over the sleeping snow golem in the quiet square, a warm glow and drifting Zzz, then a slow fade to black",
        figs={
            "hero": {"at": hero24, "facing": vfc(hero24, cam24a, lk24, max_az=24),
                     "look": lk24},
            "dad": {"at": dad24, "facing": vfc(dad24, cam24a, lk24, max_az=18),
                    "look": lk24},
        },
        acts={
            "hero": [act("sit", 0, len=999, ein=12), act("expr", 6, expr="happy"),
                     act("nod", 10, len=16)],
            "dad": [act("armsCrossed", 0, len=999), act("expr", 0, expr="happy"),
                    act("nod", 18, len=16)],
        },
        raw={
            "sky": DAWN_SKY,
            "tags": ["lead:hero"],
            "blockProps": [*bed_props()],
            "worldMarks": [
                worldmark([-9.98, 1.02, 6.21], "z", "#dff4ff", 1.2, 14, 50),
            ],
            "bursts": [
                burst(30, [-10.0, 0.72, 6.0], WARM, 10, 0.6, 0.05),
            ],
            "fadeBlack": [[0, 0.0], ["end-18", 0.0], ["end", 1.0]],
            "cam": [ck(0, cam24a, look24a, 50, "linear"),
                    ck("end", cam24b, look24b, 49.8, "linear")],
        },
        compose={"see": [see_id("hero"), see_id("dad"),
                         see_pt([-10.0, 0.45, 5.9], "sleeping_golem")], "open": True},
    )

    sb.write(proj_dir)
    # Keep the staging direction aligned with the continuous-shot cut budget.
    pj = proj_dir / "anim" / "project.json"
    cfg = json.loads(pj.read_text(encoding="utf-8"))
    cfg.setdefault("direction", {})["maxCuts"] = 40
    pj.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_autokey(PROJ)
