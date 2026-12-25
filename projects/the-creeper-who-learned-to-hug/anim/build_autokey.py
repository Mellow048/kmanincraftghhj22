#!/usr/bin/env python3
"""Handcrafted 26-shot ShotBuilder choreography for `the-creeper-who-learned-to-hug`.

One cue = one shot, staged in three dressed variants of one town square:
  square-day    01-11  the creeper, the scarecrow, the tailor kid, the wool suit and its tests
  square-night  12-23  the wolf in the alley, the split suit, the glowing fuse, the hug
  square-dawn   24-26  the mannequin job, the careful hugs, the sign-off

Every shot carries explicit `raw.cam` keys. Body facings are solved against the camera
with `VF()` so leads stay in the frontal half-plane, and the camera is aimed at whatever
the narration is actually naming. The creeper's arms, suit, fuse, measuring tape, the
scarecrow and the tailor mannequin are staged `raw.blockProps` box rigs.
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

CAST = build_cast({
    "hero": "itt_kid",
    "dad": "itt_dad",
    "creeper": "creeper",
    "wolf": "wolf",
    "mayor": "villager_librarian",
    "golem": "iron_golem",
    "neighbor-a": "villager_farmer",
    "neighbor-b": "villager_butcher",
    "neighbor-c": "villager_cleric",
    "town-kid": "villager_kid",
})

D, N, DA = "square-day", "square-night", "square-dawn"

DAY_L = {"hemi": 2.0, "hemiSky": "#fff4d6", "hemiGround": "#6b6a55", "sunI": 2.0,
         "sun": "#fff1d0", "sky": "#63a8ff", "fog": "#cfe6ff", "fogNear": 26, "fogFar": 96, "blockLight": 15}
NIGHT_L = {"hemi": 1.85, "hemiSky": "#b7c6f5", "hemiGround": "#3c3850", "sunI": 0.68,
           "sun": "#ffe2b8", "sky": "#16203c", "fog": "#2a3558", "fogNear": 20, "fogFar": 76, "blockLight": 15}
DAWN_L = {"hemi": 1.85, "hemiSky": "#fff0cc", "hemiGround": "#6b5a44", "sunI": 1.6,
          "sun": "#ffd08a", "sky": "#ffbe7a", "fog": "#f5d9bd", "fogNear": 24, "fogFar": 94, "blockLight": 15}

GREEN = "#55b055"
GREEN_D = "#3d8f3f"
WHITE = "#f2f2f2"
WOOL_WHITE = "#fbfbfb"
RED = "#c84b4b"
YELLOW = "#ffd84d"
BLUE_PATCH = "#7ec8e3"


# --------------------------------------------------------------------------- direction helpers
def at3(at):
    return [round(float(v), 3) for v in at]


def face(a, b):
    return round(-math.degrees(math.atan2(b[0] - a[0], b[2] - a[2])), 1)


def VF(actor, cam, target, max_az=30.0):
    """Body facing keeping `cam` within +-max_az of the front while the head aims at `target`."""
    th_cam = math.degrees(math.atan2(cam[0] - actor[0], cam[2] - actor[2]))
    if isinstance(target, str) and target == "cam":
        return round(((-th_cam) + 180) % 360 - 180, 1)
    th_look = math.degrees(math.atan2(target[0] - actor[0], target[2] - actor[2]))
    delta = (th_look - th_cam + 180.0) % 360.0 - 180.0
    az = max(-max_az, min(max_az, -delta))
    facing = -th_cam + az
    return round((facing + 180.0) % 360.0 - 180.0, 1)


def ck(f, pos, look, fov, ease="inOut"):
    return {"f": f, "pos": at3(pos), "look": at3(look), "fov": float(fov), "ease": ease}


def see_id(fid, a=0, b=999, min_h=None):
    d = {"id": fid, "f": [a, b]}
    if min_h is not None:
        d["min"] = min_h
    return d


def see_pt(at, name, a=0, b=999):
    return {"at": at3(at), "name": name, "f": [a, b]}


def fig(at, cam, look, facing=None, max_az=30.0, **kw):
    d = {"at": at3(at),
         "facing": VF(at, cam, look, max_az) if facing is None else round(float(facing), 1),
         "look": at3(look) if isinstance(look, (list, tuple)) else look}
    d.update(kw)
    return d


def K(f, at, facing, look=None, gait=None, ease=None, hidden=None):
    d = {"f": f, "at": at3(at), "facing": round(float(facing), 1)}
    if look is not None:
        d["look"] = at3(look) if isinstance(look, (list, tuple)) else look
    if gait is not None:
        d["gait"] = gait
    if ease is not None:
        d["ease"] = ease
    if hidden is not None:
        d["hidden"] = bool(hidden)
    return d


def kfig(keys, **kw):
    d = {"at": keys[0]["at"], "facing": keys[0]["facing"], "keys": keys}
    if "look" in keys[0]:
        d["look"] = keys[0]["look"]
    d.update(kw)
    return d


def act(kind, f=0, **kw):
    d = {"kind": kind, "f": f}
    d.update(kw)
    return d


def burst(f, at, colors, n=10, speed=0.9, size=0.09):
    return {"f": f, "at": at3(at), "colors": list(colors),
            "n": int(n), "speed": float(speed), "size": float(size)}


def held(item, who, pid=None):
    return {"id": pid or f"{item}-{who}", "item": item, "heldBy": who}


# --------------------------------------------------------------------------- block props
def bx(size, off, tex=None, **kw):
    d = {"size": at3(size), "off": at3(off)}
    if tex is not None:
        d["tex"] = tex
    d.update(kw)
    return d


def pk(f, at, facing=0.0, hidden=None, rot=None, ease=None):
    d = {"f": f, "at": at3(at), "facing": round(float(facing), 1)}
    if hidden is not None:
        d["hidden"] = bool(hidden)
    if rot is not None:
        d["rot"] = [round(float(v), 2) for v in rot]
    if ease is not None:
        d["ease"] = ease
    return d


def prop(boxes, keys, tags=(), shadow=True):
    return {"path": list(keys), "boxes": boxes, "shadow": bool(shadow), "tags": list(tags)}


def bp_path(keys, cf):
    """keys: (f, at, hidden?) with the creeper facing cf -> BlockProp path (prop facing = -cf)."""
    out = []
    for k in keys:
        f, at_ = k[0], k[1]
        hid = k[2] if len(k) > 2 else None
        out.append(pk(f, at_, -float(cf), hidden=hid))
    return out


def lp(base, facing, lx, ly, lz):
    """Creeper-local point -> world point (forward = (-sin f, cos f))."""
    th = math.radians(float(facing))
    x = base[0] + math.cos(th) * lx - math.sin(th) * lz
    z = base[2] + math.sin(th) * lx + math.cos(th) * lz
    return at3([x, base[1] + ly, z])


def arms_boxes(kind, pose):
    sleeve = GREEN if kind == "green" else WOOL_WHITE
    wide = kind == "coat"
    cuff = kind in ("white", "split", "coat")
    out = []
    for s in (1, -1):
        if pose == "down":
            if wide:
                out += [bx([0.155, 0.50, 0.18], [s * 0.34, 0.60, 0.01], color=sleeve),
                        bx([0.165, 0.06, 0.19], [s * 0.34, 0.58, 0.01], color=RED),
                        bx([0.16, 0.06, 0.185], [s * 0.34, 0.92, 0.01], color=RED),
                        bx([0.13, 0.15, 0.17], [s * 0.34, 0.45, 0.01], color=GREEN_D)]
            else:
                out.append(bx([0.12, 0.46, 0.14], [s * 0.31, 0.62, 0.01], color=sleeve))
                if cuff:
                    out.append(bx([0.13, 0.06, 0.15], [s * 0.31, 0.60, 0.01], color=RED))
                out.append(bx([0.13, 0.15, 0.17], [s * 0.31, 0.45, 0.01], color=GREEN_D))
        elif pose == "measure":
            if s == -1:
                out += [bx([0.42, 0.13, 0.15], [-0.50, 0.90, 0.05], color=sleeve),
                        bx([0.07, 0.15, 0.16], [-0.715, 0.885, 0.05], color=RED if cuff else sleeve),
                        bx([0.14, 0.16, 0.18], [-0.80, 0.87, 0.05], color=GREEN_D)]
            else:
                out.append(bx([0.12, 0.46, 0.14], [s * 0.31, 0.62, 0.01], color=sleeve))
                if cuff:
                    out.append(bx([0.13, 0.06, 0.15], [s * 0.31, 0.60, 0.01], color=RED))
                out.append(bx([0.13, 0.15, 0.17], [s * 0.31, 0.45, 0.01], color=GREEN_D))
        elif pose == "reach":
            if wide:
                out += [bx([0.15, 0.15, 0.44], [s * 0.33, 0.86, 0.24], color=sleeve),
                        bx([0.16, 0.16, 0.07], [s * 0.33, 0.845, 0.43], color=RED),
                        bx([0.14, 0.16, 0.18], [s * 0.32, 0.84, 0.52], color=GREEN_D)]
            else:
                out.append(bx([0.115, 0.12, 0.42], [s * 0.30, 0.86, 0.23], color=sleeve))
                if cuff:
                    out.append(bx([0.13, 0.14, 0.07], [s * 0.30, 0.85, 0.40], color=RED))
                out.append(bx([0.13, 0.15, 0.17], [s * 0.29, 0.845, 0.48], color=GREEN_D))
        elif pose == "out":
            if wide:
                out += [bx([0.52, 0.155, 0.18], [s * 0.53, 0.90, 0.0], color=sleeve),
                        bx([0.07, 0.17, 0.19], [s * 0.70, 0.89, 0.0], color=RED),
                        bx([0.13, 0.16, 0.17], [s * 0.78, 0.89, 0.0], color=GREEN_D)]
            else:
                out.append(bx([0.46, 0.12, 0.14], [s * 0.49, 0.91, 0.0], color=sleeve))
                if cuff:
                    out.append(bx([0.07, 0.14, 0.15], [s * 0.665, 0.90, 0.0], color=RED))
                out.append(bx([0.13, 0.15, 0.17], [s * 0.74, 0.885, 0.0], color=GREEN_D))
        else:  # hug
            if wide:
                out += [bx([0.155, 0.16, 0.46], [s * 0.34, 0.85, 0.23], color=sleeve),
                        bx([0.34, 0.15, 0.16], [s * 0.18, 0.855, 0.46], color=sleeve),
                        bx([0.17, 0.16, 0.07], [s * 0.34, 0.845, 0.42], color=RED),
                        bx([0.13, 0.15, 0.17], [s * 0.02, 0.86, 0.51], color=GREEN_D)]
            else:
                out.append(bx([0.115, 0.13, 0.44], [s * 0.31, 0.87, 0.22], color=sleeve))
                out.append(bx([0.32, 0.12, 0.13], [s * 0.17, 0.88, 0.44], color=sleeve))
                if cuff:
                    out.append(bx([0.13, 0.145, 0.07], [s * 0.31, 0.86, 0.40], color=RED))
                out.append(bx([0.13, 0.15, 0.17], [s * 0.02, 0.865, 0.48], color=GREEN_D))
    return out


def bp_arms(kind, pose, at, cf, keys=None, tags=("arms",)):
    if keys is None:
        keys = [(0, at, None), ("end", at, None)]
    return prop(arms_boxes(kind, pose), bp_path(keys, cf), tags=tags)


def _suit_body(back="full"):
    b = []
    wool = dict(tex="block/white_wool", color=WOOL_WHITE)
    b.append(bx([0.60, 0.82, 0.07], [0, 0.32, 0.155], **wool))
    if back == "full":
        b.append(bx([0.60, 0.82, 0.07], [0, 0.32, -0.155], **wool))
    b += [bx([0.07, 0.82, 0.38], [0.30, 0.32, 0], **wool),
          bx([0.07, 0.82, 0.38], [-0.30, 0.32, 0], **wool)]
    b.append(bx([0.56, 0.09, 0.05], [0, 1.03, 0.19], color=RED))
    if back == "full":
        b.append(bx([0.56, 0.09, 0.05], [0, 1.03, -0.19], color=RED))
    b += [bx([0.05, 0.09, 0.34], [0.30, 1.03, 0], color=RED),
          bx([0.05, 0.09, 0.34], [-0.30, 1.03, 0], color=RED)]
    b.append(bx([0.62, 0.07, 0.065], [0, 0.325, 0.16], color=RED))
    if back == "full":
        b.append(bx([0.62, 0.07, 0.065], [0, 0.325, -0.16], color=RED))
    b += [bx([0.065, 0.07, 0.40], [0.305, 0.325, 0], color=RED),
          bx([0.065, 0.07, 0.40], [-0.305, 0.325, 0], color=RED)]
    for y in (0.52, 0.72, 0.92):
        b.append(bx([0.56, 0.028, 0.02], [0, y, 0.20], color=RED))
        if back == "full":
            b.append(bx([0.56, 0.028, 0.02], [0, y, -0.20], color=RED))
    b.append(bx([0.028, 0.76, 0.02], [0, 0.34, 0.20], color="#e07a7a"))
    if back == "full":
        b.append(bx([0.028, 0.76, 0.02], [0, 0.34, -0.20], color="#e07a7a"))
    for y in (0.60, 0.80, 1.00):
        b.append(bx([0.055, 0.055, 0.03], [0, y, 0.205], color="#9e3434"))
    for sx in (1, -1):
        for sz in (1, -1):
            b.append(bx([0.22, 0.21, 0.20], [sx * 0.13, 0.03, sz * 0.125], **wool))
            b.append(bx([0.23, 0.045, 0.21], [sx * 0.13, 0.02, sz * 0.125], color=RED))
    return b


def suit_on_boxes():
    return _suit_body("full")


def suit_split_boxes():
    """Wool suit torn open: front panels peeled apart showing the green chest, torn back flaps, red trim."""
    b = []
    wool = dict(tex="block/white_wool", color=WOOL_WHITE)
    b.append(bx([0.46, 0.80, 0.30], [0, 0.34, 0.0], color=GREEN))
    b.append(bx([0.14, 0.20, 0.035], [0, 0.42, 0.155], color=GREEN_D))
    for sx in (1, -1):
        b += [bx([0.19, 0.84, 0.065], [sx * 0.225, 0.32, 0.17], **wool),
              bx([0.035, 0.86, 0.075], [sx * 0.125, 0.31, 0.172], color=RED),
              bx([0.19, 0.07, 0.07], [sx * 0.225, 0.325, 0.168], color=RED),
              bx([0.075, 0.82, 0.38], [sx * 0.30, 0.32, 0], **wool),
              bx([0.08, 0.07, 0.40], [sx * 0.305, 0.325, 0], color=RED),
              bx([0.20, 0.09, 0.05], [sx * 0.21, 1.03, 0.185], color=RED),
              bx([0.25, 0.78, 0.06], [sx * 0.17, 0.34, -0.175], **wool),
              bx([0.04, 0.80, 0.03], [sx * 0.045, 0.33, -0.21], color=RED),
              bx([0.24, 0.26, 0.05], [sx * 0.21, 1.10, -0.21], **wool),
              bx([0.05, 0.26, 0.055], [sx * 0.24, 1.10, -0.215], color=RED)]
    for sx in (1, -1):
        for sz in (1, -1):
            b.append(bx([0.22, 0.21, 0.20], [sx * 0.13, 0.03, sz * 0.125], **wool))
            b.append(bx([0.23, 0.045, 0.21], [sx * 0.13, 0.02, sz * 0.125], color=RED))
    return b


def suit_on_bp(cr, cf):
    return prop(suit_on_boxes(), [pk(0, cr, -float(cf))], tags=["suit", "wool"])


def suit_split_bp(cr, cf):
    return prop(suit_split_boxes(), [pk(0, cr, -float(cf))], tags=["suit", "wool"])


def suit_switch_bp(cr, cf, f_split):
    a = prop(suit_on_boxes(), [pk(0, cr, -float(cf)),
                               pk(f_split, cr, -float(cf), hidden=True),
                               pk("end", cr, -float(cf), hidden=True)], tags=["suit", "wool"])
    b = prop(suit_split_boxes(), [pk(0, cr, -float(cf), hidden=True),
                                  pk(f_split, cr, -float(cf), hidden=False),
                                  pk("end", cr, -float(cf))], tags=["suit", "wool"])
    return [a, b]


def big_coat_boxes():
    b = []
    wool = dict(tex="block/white_wool", color="#fbf8f0")
    b += [bx([0.74, 0.94, 0.08], [0, 0.22, 0.20], **wool),
          bx([0.74, 0.94, 0.08], [0, 0.22, -0.20], **wool),
          bx([0.08, 0.94, 0.44], [0.37, 0.22, 0], **wool),
          bx([0.08, 0.94, 0.44], [-0.37, 0.22, 0], **wool)]
    b += [bx([0.76, 0.08, 0.09], [0, 0.22, 0.205], color=RED),
          bx([0.76, 0.08, 0.09], [0, 0.22, -0.205], color=RED),
          bx([0.09, 0.08, 0.46], [0.375, 0.22, 0], color=RED),
          bx([0.09, 0.08, 0.46], [-0.375, 0.22, 0], color=RED)]
    b += [bx([0.66, 0.10, 0.06], [0, 1.08, 0.225], color=RED),
          bx([0.66, 0.10, 0.06], [0, 1.08, -0.225], color=RED),
          bx([0.06, 0.10, 0.44], [0.365, 1.08, 0], color=RED),
          bx([0.06, 0.10, 0.44], [-0.365, 1.08, 0], color=RED)]
    dark = "#4a4a55"
    b += [bx([0.20, 0.20, 0.02], [-0.18, 0.72, 0.245], color=YELLOW),
          bx([0.16, 0.16, 0.02], [0.20, 0.42, 0.245], color=BLUE_PATCH),
          bx([0.24, 0.22, 0.02], [0.15, 0.84, -0.245], color=BLUE_PATCH),
          bx([0.18, 0.16, 0.02], [-0.20, 0.42, -0.245], color=YELLOW),
          bx([0.02, 0.18, 0.18], [0.415, 0.56, 0.02], color=YELLOW),
          bx([0.02, 0.16, 0.16], [-0.415, 0.84, -0.05], color=BLUE_PATCH),
          bx([0.18, 0.18, 0.02], [0.02, 0.62, 0.248], color=dark)]
    for y in (0.58, 0.78, 0.98):
        b.append(bx([0.06, 0.06, 0.03], [0.28, y, 0.25], color="#3a3a3a"))
    for y in (0.52, 0.76):
        b += [bx([0.70, 0.025, 0.02], [0, y, 0.245], color="#b34747"),
              bx([0.70, 0.025, 0.02], [0, y, -0.245], color="#b34747")]
    return b


def big_coat_bp(cr, cf, keys=None):
    if keys is None:
        keys = [(0, cr, None), ("end", cr, None)]
    return prop(big_coat_boxes(), bp_path(keys, cf), tags=["coat", "wool"])


def fuse_boxes(variant, suited=False):
    z = 0.225 if suited else 0.16
    if variant == "glow":
        return [bx([0.10, 0.36, 0.10], [0, 0.64, z], color="#ff7a12"),
                bx([0.065, 0.26, 0.05], [0, 0.69, z + 0.045], color="#fff1a8"),
                bx([0.16, 0.16, 0.16], [0, 0.98, z], color=YELLOW),
                bx([0.09, 0.09, 0.09], [0, 1.015, z + 0.015], color="#ffffff"),
                bx([0.12, 0.05, 0.12], [0, 0.85, z], color="#b3541e")]
    return [bx([0.09, 0.36, 0.09], [0, 0.64, z], color="#262626"),
            bx([0.12, 0.05, 0.12], [0, 0.85, z], color="#6b4a2a"),
            bx([0.15, 0.15, 0.15], [0, 0.98, z], color="#4a4a4a")]


def fuse_bp(variant, keys, suited=False, cf=0.0, tags=("fuse",)):
    return prop(fuse_boxes(variant, suited), bp_path(keys, cf), tags=tags)


def tape_arm_bp(cr, cf):
    boxes = [bx([0.86, 0.055, 0.06], [-0.42, 1.045, 0.09], color=YELLOW),
             bx([0.05, 0.085, 0.075], [-0.83, 1.03, 0.09], color="#2a2a2a"),
             bx([0.05, 0.085, 0.075], [-0.03, 1.03, 0.09], color="#2a2a2a"),
             bx([0.04, 0.07, 0.065], [-0.43, 1.04, 0.095], color=RED)]
    return prop(boxes, bp_path([(0, cr, None), ("end", cr, None)], cf), tags=["tape"])


def tape_leg_bp(cr, cf, f_from):
    boxes = [bx([0.065, 0.36, 0.045], [0.13, 0.02, 0.20], color=YELLOW),
             bx([0.09, 0.055, 0.055], [0.13, 0.36, 0.20], color="#2a2a2a"),
             bx([0.04, 0.07, 0.05], [0.13, 0.19, 0.205], color=RED)]
    return prop(boxes, bp_path([(0, cr, True), (f_from, cr, False), ("end", cr, False)], cf), tags=["tape"])


def suit_counter_bp(at=(-3.05, 1.0, -3.45), facing=0.0):
    wool = dict(tex="block/white_wool", color=WOOL_WHITE)
    boxes = [bx([0.86, 0.10, 0.42], [0, 0.0, 0], **wool),
             bx([0.88, 0.035, 0.44], [0, 0.075, 0], color=RED),
             bx([0.56, 0.62, 0.20], [0, 0.10, 0], **wool),
             bx([0.15, 0.44, 0.16], [0.36, 0.22, 0], **wool),
             bx([0.15, 0.44, 0.16], [-0.36, 0.22, 0], **wool),
             bx([0.16, 0.06, 0.17], [0.36, 0.20, 0], color=RED),
             bx([0.16, 0.06, 0.17], [-0.36, 0.20, 0], color=RED),
             bx([0.60, 0.08, 0.22], [0, 0.72, 0], color=RED),
             bx([0.035, 0.58, 0.03], [0, 0.12, 0.105], color="#e07a7a"),
             bx([0.16, 0.16, 0.03], [-0.16, 0.44, 0.11], color=YELLOW),
             bx([0.06, 0.06, 0.03], [0.14, 0.30, 0.11], color="#9e3434"),
             bx([0.06, 0.06, 0.03], [0.14, 0.46, 0.11], color="#9e3434"),
             bx([0.06, 0.06, 0.03], [0.14, 0.62, 0.11], color="#9e3434")]
    for y in (0.26, 0.42, 0.58):
        boxes.append(bx([0.56, 0.035, 0.03], [0, y, 0.105], color=RED))
    path = [pk(0, at, facing),
            pk("@sewed", [at[0], at[1] + 0.08, at[2]], facing, ease="inOut"),
            pk("@tight", [at[0], at[1] + 0.08, at[2]], facing, ease="inOut"),
            pk("end", at, facing)]
    return prop(boxes, path, tags=["suit", "wool"])


def scrap_prop(idx, start, end, rot_end):
    wool = dict(tex="block/white_wool", color=WOOL_WHITE)
    if idx == 0:
        boxes = [bx([0.20, 0.13, 0.05], [0, 0, 0], **wool),
                 bx([0.20, 0.04, 0.055], [0, 0.10, 0], color=RED)]
    elif idx == 1:
        boxes = [bx([0.15, 0.17, 0.05], [0, 0, 0], color=RED),
                 bx([0.055, 0.17, 0.055], [0.06, 0, 0], **wool)]
    else:
        boxes = [bx([0.14, 0.22, 0.05], [0, 0, 0], **wool)]
    path = [pk(0, start, 20.0, hidden=True),
            pk("@split", start, 20.0, hidden=False),
            pk("end", end, 75.0, rot=rot_end, ease="expoOut")]
    return prop(boxes, path, tags=["scrap"], shadow=True)


SCARECROW_BOXES = [
    bx([0.10, 1.70, 0.10], [0, 0, 0], color="#7a5a36"),
    bx([0.46, 0.22, 0.34], [0, 0.78, 0], color="#d9b45a"),
    bx([0.44, 0.48, 0.30], [0, 0.95, 0], color=RED),
    bx([1.30, 0.10, 0.10], [0, 1.28, 0], color="#8a5a2b"),
    bx([0.20, 0.16, 0.20], [0.72, 1.25, 0], color="#d9b45a"),
    bx([0.20, 0.16, 0.20], [-0.72, 1.25, 0], color="#d9b45a"),
    bx([0.42, 0.42, 0.42], [0, 1.42, 0], tex="block/white_wool", color="#f5f2e8"),
    bx([0.07, 0.09, 0.03], [0.10, 1.63, 0.215], color="#1c1c1c"),
    bx([0.07, 0.09, 0.03], [-0.10, 1.63, 0.215], color="#1c1c1c"),
    bx([0.18, 0.05, 0.03], [0, 1.55, 0.215], color="#1c1c1c"),
    bx([0.62, 0.05, 0.62], [0, 1.82, 0], color=YELLOW),
    bx([0.36, 0.22, 0.36], [0, 1.87, 0], color="#e0b43c"),
    bx([0.38, 0.05, 0.38], [0, 1.89, 0], color=RED),
]


def scarecrow_bp(at=(4.5, 0.0, -7.5), facing=69.0):
    return prop(SCARECROW_BOXES, [pk(0, list(at), facing)], tags=["scarecrow"], shadow=True)


MANNEQUIN_BOXES = [
    bx([0.50, 0.08, 0.50], [0, 0, 0], color="#7a5a36"),
    bx([0.08, 0.62, 0.08], [0, 0.08, 0], color="#6b4a2a"),
    bx([0.50, 0.66, 0.32], [0, 0.72, 0], tex="block/white_wool", color="#f5f2e8"),
    bx([0.62, 0.10, 0.34], [0, 1.36, 0], tex="block/white_wool", color="#f5f2e8"),
    bx([0.52, 0.05, 0.34], [0, 0.74, 0], color=RED),
    bx([0.10, 0.12, 0.10], [0, 1.46, 0], color="#7a5a36"),
    bx([0.18, 0.18, 0.18], [0, 1.58, 0], color="#7a5a36"),
]


def mannequin_bp(at=(-6.55, 0.0, -2.7), facing=0.0):
    return prop(MANNEQUIN_BOXES, [pk(0, list(at), facing)], tags=["mannequin"], shadow=True)


# --------------------------------------------------------------------------- core builders
SB = None


def raws(light, tags, cam, blockProps=None, bursts=None, booms=None, held_=None, extra=None):
    r = {"light": light, "tags": list(tags), "cam": [dict(k) for k in cam]}
    if blockProps:
        r["blockProps"] = list(blockProps)
    if bursts:
        r["bursts"] = list(bursts)
    if booms:
        r["booms"] = list(booms)
    if held_:
        r["held"] = held_
    if extra:
        r.update(extra)
    return r


def add(sid, set_name, card, subject, shot_type, figs=None, acts=None, props=None, raw=None,
        compose=None, shake=None, sub_shots=None):
    SB.add_shot(sid, set_name=set_name, cut=True, subject=subject, shot=shot_type, fit=False,
                card=card, figs=figs or {}, acts=acts or {}, props=props, raw=raw or {},
                compose=compose, shake=shake, sub_shots=sub_shots)


def scaled_target(at, target, scale=0.75):
    return [round(at[0] + (target[0] - at[0]) / scale, 3),
            round(target[1] / scale, 3),
            round(at[2] + (target[2] - at[2]) / scale, 3)]


def arms_rows(kind, pose, rows, tags=("arms",)):
    """rows: [(f, at, facing, hidden)] -> arms BlockProp with per-key facing."""
    return prop(arms_boxes(kind, pose),
                [pk(f, at_, -float(cf), hidden=h) for (f, at_, cf, h) in rows], tags=tags)




def back_targets(cr, cf, y=1.04, z=-0.12, x=0.24):
    th = math.radians(cf)
    fwd = (-math.sin(th), math.cos(th))
    side = (math.cos(th), math.sin(th))
    out = []
    for s in (-1, 1):
        out.append([cr[0] + fwd[0] * z + side[0] * s * x, y, cr[2] + fwd[1] * z + side[1] * s * x])
    return out


def build_autokey(proj_dir=None):
    global SB
    SB = ShotBuilder("in-this-town", cast=CAST, slug=SLUG)
    SB.cfg = {**SB.cfg, "maxCuts": 40}

    # ======================================================================= 01 hook
    cam0 = [0.75, 1.28, 6.35]
    look0 = [0.079, 0.691, 2.28]
    hero1 = [0.30, 0.0, 2.05]
    cr1a, cr1b, cr1c = [-0.44, 0.0, 2.32], [-0.25, 0.0, 2.26], [-0.05, 0.0, 2.20]
    f1a, f1b, f1c = VF(cr1a, cam0, hero1, 24), VF(cr1b, cam0, hero1, 24), VF(cr1c, cam0, hero1, 24)
    add("01", D,
        "town square, bright day: the creeper shuffles toward the tailor kid with its arms out for a hug; it gets close, swells, and BOOMS - the street cracks open behind them",
        "creeper", "wide",
        figs={
            "creeper": kfig([
                K(0, cr1a, f1a, look=[hero1[0], 1.0, hero1[2]]),
                K(34, cr1b, f1b, look=[hero1[0], 1.0, hero1[2]]),
                K(51, cr1c, f1c, look=[hero1[0], 1.0, hero1[2]], gait="walk"),
                K(68, cr1c, f1c, look=[hero1[0], 1.0, hero1[2]]),
                K("end", cr1c, f1c, look=[hero1[0], 1.0, hero1[2]]),
            ]),
            "hero": fig(hero1, cam0, [cr1c[0], 1.05, cr1c[2]], max_az=24),
        },
        acts={
            "creeper": [act("bounce", 68, len=12), act("headDrop", 96, len=12),
                        act("expr", 18, expr="happy", len=50)],
            "hero": [act("expr", 18, expr="worried", len=44), act("lift", 63, len=14),
                     act("expr", 88, expr="shock", len=9), act("headGrab", 88, len=14),
                     act("expr", 97, expr="worried", len=5)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, cam0, look0, 46, "linear"),
                ck(51, [0.73, 1.28, 6.35], look0, 46, "linear"),
                ck(88, [0.80, 1.33, 6.56], look0, 47, "linear"),
                ck("end", [0.82, 1.34, 6.64], look0, 47, "linear"),
            ],
            blockProps=[
                arms_rows("green", "reach", [(0, cr1a, f1a, False), (34, cr1b, f1b, False),
                                             (51, cr1c, f1c, True), ("end", cr1c, f1c, True)]),
                arms_rows("green", "hug", [(0, cr1a, f1a, True), (51, cr1c, f1c, True),
                                           (68, cr1c, f1c, False), (88, cr1c, f1c, True),
                                           ("end", cr1c, f1c, True)]),
            ],
            bursts=[
                burst(88, [-1.15, 0.8, 1.15], ["#ffffff", "#fff1b8", "#b8b8b8"], 20, 1.3, 0.11),
                burst(88, [-1.15, 1.3, 1.15], ["#ff8c1a", "#c84b4b", "#8e8e8a"], 12, 1.0, 0.09),
            ],
            booms=[{"f": 88, "at": [-1.15, 0.8, 1.15], "mob": "creeper", "fuse": 16,
                    "cells": [[x, -1, z] for x in (-3, -2, -1) for z in (-1, 0, 1)],
                    "flash": 1, "smoke": 4, "size": 0.6, "power": 8, "shake": False}],
        ),
        shake=[{"f": 88, "amp": 0.28, "len": 12}],
        sub_shots=[
            {"shot": "wide", "subject": "creeper", "start": 0, "end": 63,
             "azimuth": -14, "elevation": 8, "fov": 58},
            {"shot": "three_quarter", "subject": "two:creeper,hero", "start": 63, "end": "end",
             "azimuth": 16, "elevation": 6, "fov": 56},
        ],
        compose={"see": [see_id("creeper", 0, 85), see_id("hero"),
                         see_pt([-1.15, 0.8, 1.15], "blast", 88, 999)], "open": True},
    )

    # ======================================================================= 02 scarecrow
    cam2 = [-0.4, 1.27, -5.25]
    look2 = [5.5, 0.86, -7.15]
    sc2 = [4.5, 0.0, -7.5]
    cr2a, cr2b, cr2c = [5.8, 0.0, -6.62], [5.25, 0.0, -6.7], [5.0, 0.0, -6.72]
    f2a, f2b, f2c = VF(cr2a, cam2, sc2, 32), VF(cr2b, cam2, sc2, 32), VF(cr2c, cam2, sc2, 32)
    add("02", D,
        "behind the bakery: the creeper holds its arms out to a scarecrow in a red shirt, shuffling in and stopping short, desperate for a hug",
        "creeper", "three_quarter",
        figs={
            "creeper": kfig([
                K(0, cr2a, f2a, look=[4.5, 1.2, -7.5], gait="walk", ease="linear"),
                K(47, cr2b, f2b, look=[4.5, 1.2, -7.5], gait="walk", ease="linear"),
                K(67, cr2c, f2c, look=[4.5, 1.2, -7.5]),
                K("end", cr2c, f2c, look=[4.5, 1.2, -7.5]),
            ]),
        },
        acts={
            "creeper": [act("sniff", 50, target=[4.5, 1.4, -7.5], len=12),
                        act("bounce", 67, len=12), act("expr", 47, expr="sad", len=20)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [-0.4, 1.27, -5.25], look2, 46, "linear"),
                ck(47, [-0.3, 1.27, -5.2], look2, 46, "linear"),
                ck("end", [-0.24, 1.26, -5.18], look2, 46, "linear"),
            ],
            blockProps=[
                arms_rows("green", "reach", [(0, cr2a, f2a, False), (47, cr2b, f2b, False),
                                             (67, cr2c, f2c, False), ("end", cr2c, f2c, False)]),
                scarecrow_bp(sc2, 69.0),
            ],
        ),
        compose={"see": [see_id("creeper"),
                         see_pt([4.5, 1.15, -6.88], "scarecrow")]},
    )

    # ======================================================================= 03 boom fence
    cam3 = [-0.34, 1.30, -6.40]
    look3 = [7.381, 0.415, -7.15]
    cr3a, cr3b, cr3c, cr3d = [5.15, 0.0, -6.75], [4.85, 0.0, -6.85], [4.85, 0.0, -6.85], [5.2, 0.0, -6.6]
    f3a, f3b, f3c, f3d = VF(cr3a, cam3, sc2, 32), VF(cr3b, cam3, sc2, 32), VF(cr3c, cam3, sc2, 32), VF(cr3d, cam3, sc2, 32)
    add("03", D,
        "the creeper gets close to the scarecrow, swells, and BOOMS: the wooden fence beside the bakery bursts apart, another fence gone",
        "creeper", "medium",
        figs={
            "creeper": kfig([
                K(0, cr3a, f3a, look=[4.5, 1.2, -7.5]),
                K(30, cr3b, f3b, look=[4.5, 1.2, -7.5]),
                K(37, cr3c, f3c, look=[4.5, 1.2, -7.5]),
                K(49, cr3d, f3d, look=[4.5, 1.2, -7.5]),
                K("end", cr3d, f3d, look=[4.5, 1.2, -7.5]),
            ]),
        },
        acts={
            "creeper": [act("bounce", 37, len=12), act("expr", 37, expr="shock", len=12),
                        act("headDrop", 49, len=12), act("expr", 49, expr="sad", len=14)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [-0.42, 1.28, -6.35], look3, 38, "linear"),
                ck(30, [-0.36, 1.28, -6.35], look3, 38, "linear"),
                ck(37, cam3, look3, 38, "linear"),
                ck(49, [-0.25, 1.29, -6.36], look3, 38, "linear"),
                ck("end", [-0.2, 1.29, -6.36], look3, 38, "linear"),
            ],
            blockProps=[
                arms_rows("green", "reach", [(0, cr3a, f3a, False), (30, cr3b, f3b, False),
                                             (37, cr3c, f3c, False), (49, cr3d, f3d, True),
                                             ("end", cr3d, f3d, True)]),
                arms_rows("green", "hug", [(0, cr3a, f3a, True), (30, cr3b, f3b, True),
                                           (37, cr3c, f3c, False), (49, cr3d, f3d, True),
                                           ("end", cr3d, f3d, True)]),
                scarecrow_bp(sc2, 69.0),
                prop([
                    bx([0.80, 0.09, 0.12], [0.0, 0.0, 0.0], color="#8a5a2b"),
                    bx([0.62, 0.09, 0.11], [0.30, 0.09, 0.16], color="#7a5a36"),
                    bx([0.52, 0.08, 0.10], [-0.24, 0.16, 0.22], color="#9a6a3b"),
                ], [
                    pk(0, [6.9, 1.3, -7.5], 15.0, hidden=True),
                    pk(37, [6.9, 1.3, -7.5], 15.0, hidden=False, ease="linear"),
                    pk(56, [6.75, 0.06, -7.1], 35.0, hidden=False, ease="cubicOut"),
                    pk(67, [8.4, 0.05, -7.7], 35.0, hidden=True),
                    pk("end", [8.4, 0.05, -7.7], 35.0, hidden=True),
                ], tags=["debris"], shadow=False),
            ],
            bursts=[
                burst(37, [6.9, 1.15, -7.5], ["#8e8e8a", "#ff8c1a", "#c84b4b"], 20, 1.4, 0.12),
                burst(37, [4.9, 1.1, -6.9], ["#fff1b8", "#ffd84d", "#b8b8b8"], 10, 0.9, 0.08),
            ],
            booms=[{"f": 37, "at": [6.9, 1.0, -7.55],
                    "fuse": 14, "cells": [[6, 0, -8], [6, 1, -8], [7, 0, -8], [7, 1, -8]],
                    "flash": 1, "smoke": 3, "size": 0.55, "power": 8, "shake": False}],
        ),
        shake=[{"f": 37, "amp": 0.22, "len": 10}],
        compose={"see": [see_id("creeper"),
                         see_pt([4.5, 1.2, -6.88], "scarecrow"),
                         see_pt([6.9, 2.3, -6.9], "fence_gap")]},
    )

    # ======================================================================= 04 tailor kid
    cam4 = [-4.3, 1.2, 1.15]
    look4 = [-4.402, 0.587, -2.45]
    hero4 = [-4.55, 0.0, -2.45]
    add("04", D,
        "the tailor kid stands in the square holding up a paper pattern - I know how to fix a fit",
        "hero", "medium",
        figs={
            "hero": fig(hero4, cam4, cam4, max_az=20),
        },
        acts={
            "hero": [act("wave", 4, side="l", len=14), act("palms", 37, len=18),
                     act("nod", 48, len=12), act("expr", 58, expr="happy", len=14)],
        },
        props=[held("paper", "hero", "paper-hero")],
        raw=raws(DAY_L, ["lead:hero"], [
                ck(0, cam4, look4, 40, "linear"),
                ck("end", [-4.31, 1.19, 1.02], look4, 39.5, "linear"),
            ],
        ),
        compose={"see": [see_id("hero")]},
    )

    # ======================================================================= 05 measure
    cam5 = [-3.94, 1.26, 1.95]
    look5 = [-3.866, 0.724, -2.45]
    hero5, cr5 = [-4.34, 0.0, -2.5], [-3.56, 0.0, -2.45]
    cf5 = VF(cr5, cam5, hero5, 24)
    arm_tip5 = lp(cr5, cf5, -0.50, 0.95, 0.12)
    add("05", D,
        "the kid stretches a yellow measuring tape from the creeper's shoulder to its wrist and down to its short legs: long arms, short legs",
        "two:hero,creeper", "two_shot",
        figs={
            "hero": fig(hero5, cam5, [cr5[0], 1.1, cr5[2]], max_az=28),
            "creeper": fig(cr5, cam5, [hero5[0], 1.0, hero5[2]], facing=cf5),
        },
        acts={
            "hero": [act("reach", "@measured", target=arm_tip5, len=18),
                     act("point", "@long", target=[cr5[0], 1.58, cr5[2]], len=14),
                     act("point", "@short", target=[cr5[0], 0.34, cr5[2]], len=14),
                     act("nod", 54, len=10)],
            "creeper": [act("nod", "@long", len=10), act("bounce", "@short", len=10)],
        },
        props=[held("lead", "hero", "lead-hero")],
        raw=raws(DAY_L, ["lead:hero"], [
                ck(0, cam5, look5, 46, "linear"),
                ck("end", [-3.94, 1.25, 1.82], look5, 45.5, "linear"),
            ],
            blockProps=[
                bp_arms("green", "measure", cr5, cf5),
                tape_arm_bp(cr5, cf5),
                tape_leg_bp(cr5, cf5, "@short"),
            ],
            bursts=[
                burst("@measured", arm_tip5, ["#ffd84d", "#ffffff"], 8, 0.7, 0.06),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper")]},
    )

    # ======================================================================= 06 fuse heart
    cam6 = [-4.47, 1.34, 1.95]
    look6 = [-4.398, 0.728, -2.35]
    hero6, cr6 = [-4.88, 0.0, -2.35], [-4.08, 0.0, -2.4]
    cf6 = VF(cr6, cam6, hero6, 20)
    tip6 = lp(cr6, cf6, 0.0, 1.06, 0.18)
    add("06", D,
        "close on the creeper's chest: the kid's finger points out the dark fuse cord sticking out where a heart should be - it sparks alight",
        "creeper", "medium",
        figs={
            "hero": fig(hero6, cam6, [cr6[0], 1.05, cr6[2]], max_az=24),
            "creeper": fig(cr6, cam6, [hero6[0], 1.1, hero6[2]], facing=cf6),
        },
        acts={
            "hero": [act("point", "@fuse", target=tip6, len=16),
                     act("expr", 17, expr="worried", len=20),
                     act("headGrab", 33, len=10)],
            "creeper": [act("fists", 12, len=16), act("headDrop", 27, len=14),
                        act("expr", 27, expr="sad", len=19)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, cam6, look6, 46, "linear"),
                ck("end", [-4.47, 1.33, 1.83], look6, 45.5, "linear"),
            ],
            blockProps=[
                bp_arms("green", "down", cr6, cf6),
                fuse_bp("dark", [(0, cr6, False), (12, cr6, True), ("end", cr6, True)], suited=False, cf=cf6),
                fuse_bp("glow", [(0, cr6, True), (12, cr6, False), ("end", cr6, False)], suited=False, cf=cf6),
            ],
            bursts=[
                burst(12, tip6, ["#ff8c1a", "#ffd84d", "#ffffff"], 12, 0.8, 0.07),
                burst(30, tip6, ["#ff8c1a", "#ffd84d"], 8, 0.7, 0.06),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero"),
                         see_pt(tip6, "fuse", 12, 999)]},
    )

    # ======================================================================= 07 wool suit
    cam7 = [-3.25, 1.46, 1.98]
    look7 = [-3.167, 0.755, -2.35]
    hero7, cr7 = [-3.65, 0.0, -2.35], [-2.85, 0.0, -2.3]
    cf7 = VF(cr7, cam7, hero7, 26)
    add("07", D,
        "the kid stitches the thick white quilted wool suit on the creeper, pulling the thread tight as it settles onto him; the creeper watches, delighted",
        "two:hero,creeper", "two_shot",
        figs={
            "hero": fig(hero7, cam7, [cr7[0], 1.05, cr7[2]], max_az=44),
            "creeper": fig(cr7, cam7, [hero7[0], 1.15, hero7[2]], facing=cf7),
        },
        acts={
            "hero": [act("tap", "@sewed", target=[cr7[0] - 0.15, 1.02, cr7[2] + 0.22], len=14),
                     act("palms", 28, len=14), act("expr", 41, expr="happy", len=12),
                     act("nod", "@tight", len=12)],
            "creeper": [act("nod", "@quilted", len=10), act("bounce", "@tight", len=10),
                        act("expr", 28, expr="happy", len=10)],
        },
        props=[held("string", "hero", "string-hero")],
        raw=raws(DAY_L, ["lead:hero"], [
                ck(0, cam7, look7, 46, "linear"),
                ck("end", [-3.25, 1.45, 1.86], look7, 45.5, "linear"),
            ],
            blockProps=[
                suit_on_bp(cr7, cf7),
                bp_arms("green", "down", cr7, cf7),
                fuse_bp("dark", [(0, cr7, False), ("end", cr7, False)], suited=True, cf=cf7),
                prop([
                    bx([0.42, 0.26, 0.34], [0, 0, 0], tex="block/white_wool", color=WOOL_WHITE),
                    bx([0.44, 0.04, 0.36], [0, 0.26, 0], color=RED),
                    bx([0.12, 0.12, 0.12], [-0.08, 0.30, 0.02], color=YELLOW),
                    bx([0.10, 0.10, 0.10], [0.12, 0.30, -0.02], color="#7ec8e3"),
                ], [pk(0, [-3.98, 0.0, -1.65], 12.0)], tags=["sewing-basket", "wool"]),
            ],
            bursts=[
                burst("@sewed", [-2.98, 1.12, -2.09], ["#ffffff", "#c84b4b"], 12, 0.8, 0.06),
                burst("@tight", [-2.98, 1.12, -2.09], ["#ffffff", "#c84b4b", "#ffd84d"], 8, 0.7, 0.06),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper"),
                         see_pt([-2.98, 1.0, -2.09], "suit")]},
    )

    # ======================================================================= 08 held breath
    cam8 = [-1.8, 1.3, 7.0]
    look8 = [-1.719, 0.702, 2.78]
    cr8, hero8 = [-2.21, 0.0, 2.7], [-1.39, 0.0, 2.85]
    cf8 = VF(cr8, cam8, hero8, 24)
    add("08", D,
        "the creeper now wears the white quilted suit with red stitching; it holds its breath and squeezes its fists while the kid holds theirs",
        "two:creeper,hero", "two_shot",
        figs={
            "creeper": fig(cr8, cam8, [hero8[0], 1.1, hero8[2]], facing=cf8),
            "hero": fig(hero8, cam8, [cr8[0], 1.15, cr8[2]], max_az=24),
        },
        acts={
            "hero": [act("fists", 7, len=28), act("expr", 18, expr="worried", len=30)],
            "creeper": [act("fists", 7, len=28), act("expr", 18, expr="worried", len=30),
                        act("bounce", 30, len=10)],
        },
        raw=raws(DAY_L, ["lead:hero"], [
                ck(0, cam8, look8, 46, "linear"),
                ck("end", [-1.8, 1.3, 6.88], look8, 45.5, "linear"),
            ],
            blockProps=[
                suit_on_bp(cr8, cf8),
                bp_arms("white", "down", cr8, cf8),
                fuse_bp("dark", [(0, cr8, False), ("end", cr8, False)], suited=True, cf=cf8),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero")]},
    )

    # ======================================================================= 09 scarecrow test
    cam9 = [7.6, 1.32, -5.15]
    look9 = [4.519, 0.826, -7.25]
    cr9 = [3.9, 0.0, -7.2]
    sc9 = [4.55, 0.0, -7.35]
    cf9 = VF(cr9, cam9, [sc9[0], 1.2, sc9[2]], 30)
    add("09", D,
        "the suited creeper wraps its wool arms around the scarecrow; nothing blows - the fence behind stays in one piece, and the creeper bounces with relief",
        "creeper", "three_quarter",
        figs={
            "creeper": fig(cr9, cam9, [sc9[0], 1.25, sc9[2]], facing=cf9),
        },
        acts={
            "creeper": [act("nod", 7, len=10), act("bounce", 36, len=12),
                        act("expr", 36, expr="happy", len=10)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, cam9, look9, 46, "linear"),
                ck("end", [7.5, 1.32, -5.15], look9, 45.5, "linear"),
            ],
            blockProps=[
                scarecrow_bp(sc9, 54.0),
                suit_on_bp(cr9, cf9),
                bp_arms("white", "hug", cr9, cf9),
                fuse_bp("dark", [(0, cr9, False), ("end", cr9, False)], suited=True, cf=cf9),
            ],
        ),
        compose={"see": [see_id("creeper"),
                         see_pt([4.55, 1.15, -7.35], "scarecrow")]},
    )

    # ======================================================================= 10 golem test
    cam10 = [-1.55, 1.42, 7.35]
    look10 = [-1.264, 0.632, 1.75]
    go10, cr10, hero10 = [-2.25, 0.0, 1.6], [-1.58, 0.0, 1.8], [-0.9, 0.0, 2.72]
    cf10 = VF(cr10, cam10, go10, 24)
    add("10", D,
        "the wool-suited creeper hugs the big iron golem; the golem nods - nothing blew; the kid pumps both arms in relief",
        "two:creeper,golem", "two_shot",
        figs={
            "golem": fig(go10, cam10, [cr10[0], 1.25, cr10[2]], max_az=26),
            "creeper": fig(cr10, cam10, [go10[0], 1.35, go10[2]], facing=cf10),
            "hero": fig(hero10, cam10, [cr10[0], 1.1, cr10[2]], max_az=24),
        },
        acts={
            "golem": [act("nod", 28, len=14)],
            "hero": [act("armsUp", 43, len=16), act("expr", 43, expr="excited", len=17)],
            "creeper": [act("nod", 28, len=10), act("bounce", 43, len=10),
                        act("expr", 43, expr="happy", len=10)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, cam10, look10, 50, "linear"),
                ck("end", [-1.53, 1.41, 7.2], look10, 49.5, "linear"),
            ],
            blockProps=[
                suit_on_bp(cr10, cf10),
                bp_arms("white", "hug", cr10, cf10),
                fuse_bp("dark", [(0, cr10, False), ("end", cr10, False)], suited=True, cf=cf10),
            ],
        ),
        compose={"see": [see_id("golem"), see_id("creeper"), see_id("hero")]},
    )

    # ======================================================================= 11 mayor test
    cam11 = [2.59, 1.32, 6.55]
    look11 = [2.669, 0.767, 2.42]
    may11, cr11 = [2.2, 0.0, 2.4], [2.98, 0.0, 2.45]
    cf11 = VF(cr11, cam11, may11, 22)
    add("11", D,
        "the creeper hugs the mayor in the wool suit; nothing blew, and the mayor smiles with a happy nod",
        "two:creeper,mayor", "two_shot",
        figs={
            "mayor": fig(may11, cam11, cam11, max_az=22),
            "creeper": fig(cr11, cam11, [may11[0], 1.25, may11[2]], facing=cf11),
        },
        acts={
            "mayor": [act("expr", 39, expr="happy", len=70), act("nod", 53, len=14)],
            "creeper": [act("nod", 39, len=10), act("bounce", 53, len=10),
                        act("expr", 53, expr="happy", len=9)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, cam11, look11, 46, "linear"),
                ck("end", [2.6, 1.31, 6.4], look11, 45.5, "linear"),
            ],
            blockProps=[
                suit_on_bp(cr11, cf11),
                bp_arms("white", "hug", cr11, cf11),
                fuse_bp("dark", [(0, cr11, False), ("end", cr11, False)], suited=True, cf=cf11),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("mayor")]},
    )

    # ======================================================================= 12 wolf alley
    cam12 = [[-15.55, 1.3, 1.7], [-15.56, 1.3, 1.05], [-15.57, 1.3, 0.3], [-15.58, 1.3, -0.5]]
    look12 = [-15.476, 0.481, -2.75]
    hero12 = [[-15.84, 0.0, -2.3], [-15.85, 0.0, -2.95], [-15.86, 0.0, -3.65], [-15.86, 0.0, -4.2]]
    wolf12 = [[-15.31, 0.0, -1.5], [-15.33, 0.0, -2.0], [-15.35, 0.0, -2.55], [-15.36, 0.0, -3.05]]
    f12h = [-32.1, -28.7, -24.9, -23.5]
    f12w = [34.3, 34.3, 34.4, 34.9]
    add("12", N,
        "night alley: a grey wolf slips out of the dark and stalks the kid step by step; the kid backs away down the alley, hands up, until the creeper blocks the way",
        "hero", "medium",
        figs={
            "hero": kfig([
                K(0, hero12[0], f12h[0], look=[wolf12[0][0], 0.65, wolf12[0][2]], gait="backWalk"),
                K(34, hero12[1], f12h[1], look=[wolf12[1][0], 0.65, wolf12[1][2]], gait="backWalk"),
                K(68, hero12[2], f12h[2], look=[wolf12[2][0], 0.65, wolf12[2][2]], gait="backWalk"),
                K("end", hero12[3], f12h[3], look=[wolf12[3][0], 0.65, wolf12[3][2]]),
            ]),
            "wolf": kfig([
                K(0, wolf12[0], f12w[0], look=[hero12[0][0], 1.0, hero12[0][2]], gait="walk"),
                K(34, wolf12[1], f12w[1], look=[hero12[1][0], 1.0, hero12[1][2]], gait="walk"),
                K(68, wolf12[2], f12w[2], look=[hero12[2][0], 1.0, hero12[2][2]], gait="walk"),
                K("end", wolf12[3], f12w[3], look=[hero12[3][0], 1.0, hero12[3][2]], gait="walk"),
            ]),
        },
        acts={
            "hero": [act("expr", 22, expr="worried", len=47), act("expr", 69, expr="shock", len=33),
                     act("headGrab", 69, len=16)],
            "wolf": [act("headShake", 64, len=12),
                     act("sniff", 84, target=[hero12[3][0], 1.0, hero12[3][2]], len=14)],
        },
        raw=raws(NIGHT_L, ["lead:hero", "backstep:hero"], [
                ck(0, cam12[0], look12, 50, "linear"),
                ck(34, cam12[1], look12, 50, "linear"),
                ck(68, cam12[2], look12, 50, "linear"),
                ck("end", cam12[3], look12, 50, "linear"),
            ],
        ),
        sub_shots=[
            {"shot": "medium", "subject": "hero", "start": 0, "end": 51,
             "azimuth": -22, "elevation": 8, "fov": 50},
            {"shot": "three_quarter", "subject": "two:hero,wolf", "start": 51, "end": "end",
             "azimuth": 18, "elevation": 7, "fov": 50},
        ],
        compose={"see": [see_id("hero"), see_id("wolf")], "open": True},
    )

    # ======================================================================= 13 creeper runs
    cr13k = [(0, [-15.45, 0.0, 2.55]), (16, [-15.45, 0.0, 1.45]), (30, [-15.45, 0.0, 0.25]),
             (37, [-15.45, 0.0, -0.4]), (50, [-15.45, 0.0, -0.7]), ("end", [-15.45, 0.0, -0.8])]
    cam13k = [(0, [-15.45, 1.38, -1.0]), (16, [-15.45, 1.38, -2.1]), (30, [-15.45, 1.38, -3.3]),
              (37, [-15.45, 1.38, -3.95]), (50, [-15.45, 1.38, -4.25]), ("end", [-15.45, 1.38, -4.35])]
    add("13", N,
        "the suited creeper sprints flat out across the night square, arms out, straight down the alley toward the wolf",
        "creeper", "follow",
        figs={
            "creeper": kfig([
                K(0, cr13k[0][1], 180.0, look=[-15.45, 1.25, -1.0], gait="run", ease="linear"),
                K(16, cr13k[1][1], 180.0, look=[-15.45, 1.25, -2.1], gait="run", ease="linear"),
                K(30, cr13k[2][1], 180.0, look=[-15.45, 1.25, -3.3], gait="run", ease="linear"),
                K(37, cr13k[3][1], 180.0, look=[-15.45, 1.25, -3.95], gait="run", ease="linear"),
                K(50, cr13k[4][1], 180.0, look=[-15.45, 1.25, -4.25], ease="linear"),
                K("end", cr13k[5][1], 180.0, look=[-15.45, 1.25, -4.35], ease="linear"),
            ]),
        },
        acts={
            "creeper": [act("panicJump", 44, len=10), act("headShake", 53, len=10),
                        act("bounce", 58, len=10), act("fists", 62, len=16),
                        act("expr", 44, expr="worried", len=36)],
        },
        raw=raws(NIGHT_L, ["lead:creeper"], [
                ck(0, cam13k[0][1], [-15.45, 0.62, 2.55], 48, "linear"),
                ck(16, cam13k[1][1], [-15.45, 0.62, 1.45], 48, "linear"),
                ck(30, cam13k[2][1], [-15.45, 0.62, 0.25], 48, "linear"),
                ck(37, cam13k[3][1], [-15.45, 0.62, -0.4], 48, "linear"),
                ck(50, cam13k[4][1], [-15.45, 0.62, -0.7], 48, "linear"),
                ck("end", cam13k[5][1], [-15.45, 0.62, -0.8], 48, "linear"),
            ],
            blockProps=[
                prop(suit_on_boxes(), [pk(f, at, -180.0) for (f, at) in cr13k], tags=["suit", "wool"]),
                arms_rows("white", "reach", [(0, cr13k[0][1], 180.0, False), (16, cr13k[1][1], 180.0, False),
                                             (30, cr13k[2][1], 180.0, False), (37, cr13k[3][1], 180.0, False),
                                             (50, cr13k[4][1], 180.0, True), ("end", cr13k[5][1], 180.0, True)]),
                arms_rows("white", "hug", [(0, cr13k[0][1], 180.0, True), (37, cr13k[3][1], 180.0, True),
                                           (50, cr13k[4][1], 180.0, False), ("end", cr13k[5][1], 180.0, False)]),
                fuse_bp("dark", [(0, cr13k[0][1], False), (16, cr13k[1][1], False), (30, cr13k[2][1], False),
                                 (37, cr13k[3][1], False), (50, cr13k[4][1], False), ("end", cr13k[5][1], False)],
                        suited=True, cf=180.0),
            ],
        ),
        compose={"see": [see_id("creeper")], "open": True},
    )

    # ======================================================================= 14 hissing standoff
    cam14 = [-15.5, 1.18, 1.15]
    look14 = [-15.28, 0.72, -3.6]
    hero14, cr14, wolf14 = [-15.04, 0.0, -2.45], [-15.64, 0.0, -4.0], [-16.08, 0.0, -2.95]
    fh14, fcr14, fw14 = 41.3, -21.2, -38.1
    add("14", N,
        "low in the alley: the kid drops into a crouch; the suited creeper hisses with its arms out; behind it the grey wolf stalks in and growls",
        "hero", "medium",
        figs={
            "hero": fig(hero14, cam14, [cr14[0], 1.0, cr14[2]], facing=fh14),
            "creeper": fig(cr14, cam14, [wolf14[0], 1.0, wolf14[2]], facing=fcr14),
            "wolf": fig(wolf14, cam14, [hero14[0], 0.9, hero14[2]], facing=fw14),
        },
        acts={
            "hero": [act("crouch", 0, len=999, ein=10),
                     act("expr", 0, expr="worried", len=64), act("expr", 65, expr="shock", len=19),
                     act("headGrab", 75, len=14)],
            "creeper": [act("headShake", 10, len=12), act("bounce", 28, len=10),
                        act("fists", 40, len=18), act("expr", 40, expr="worried", len=24)],
            "wolf": [act("sniff", 28, target=[hero14[0], 1.0, hero14[2]], len=12),
                     act("headShake", 54, len=10)],
        },
        raw=raws(NIGHT_L, ["lead:hero"], [
                ck(0, cam14, look14, 56, "linear"),
                ck("end", [-15.49, 1.18, 1.05], look14, 56, "linear"),
            ],
            blockProps=[
                suit_on_bp(cr14, fcr14),
                bp_arms("white", "reach", cr14, fcr14),
                fuse_bp("dark", [(0, cr14, False), ("end", cr14, False)], suited=True, cf=fcr14),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper"), see_id("wolf")]},
    )

    # ======================================================================= 15 hold it in
    cam15 = [-15.5, 1.34, 0.15]
    look15 = [-15.427, 0.774, -3.85]
    hero15, cr15 = [-15.18, 0.0, -3.8], [-15.82, 0.0, -3.88]
    cf15 = VF(cr15, cam15, hero15, 24)
    fh15 = VF(hero15, cam15, cr15, 24)
    _th15 = math.radians(cf15)
    _fwd15 = (-math.sin(_th15), math.cos(_th15))
    _side15 = (math.cos(_th15), math.sin(_th15))
    _F15 = [cr15[0] + _fwd15[0] * 0.27, 1.36, cr15[2] + _fwd15[1] * 0.27]
    T15_l = scaled_target(hero15, [_F15[0] + _side15[0] * 0.14, _F15[1], _F15[2] + _side15[1] * 0.14])
    T15_r = scaled_target(hero15, [_F15[0] - _side15[0] * 0.14, _F15[1], _F15[2] - _side15[1] * 0.14])
    add("15", N,
        "the kid takes the creeper's big green face in both hands and talks it down: hold it in, hold it in - the creeper nods, shaking",
        "hero", "two_shot",
        figs={
            "hero": fig(hero15, cam15, [cr15[0], 1.15, cr15[2]], facing=fh15),
            "creeper": fig(cr15, cam15, [hero15[0], 1.0, hero15[2]], facing=cf15),
        },
        acts={
            "hero": [act("reach", 10, side="l", target=T15_l, len=120),
                     act("reach", 10, side="r", target=T15_r, len=120),
                     act("talk", 8, len=66, amt=0.06),
                     act("nod", 45, len=12, n=2, every=20),
                     act("expr", 0, expr="worried", len=81)],
            "creeper": [act("nod", 48, len=10, n=2, every=16),
                        act("expr", 0, expr="worried", len=81)],
        },
        raw=raws(NIGHT_L, ["lead:hero"], [
                ck(0, cam15, look15, 44, "linear"),
                ck("end", [-15.5, 1.34, 0.08], look15, 44, "linear"),
            ],
            blockProps=[
                suit_on_bp(cr15, cf15),
                bp_arms("white", "down", cr15, cf15),
                fuse_bp("dark", [(0, cr15, False), ("end", cr15, False)], suited=True, cf=cf15),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper")]},
    )

    # ======================================================================= 16 hug the wolf
    cam16 = [-15.5, 1.3, 0.7]
    look16 = [-15.438, 0.61, -3.2]
    cr16, hero16 = [-15.86, 0.0, -3.5], [-15.12, 0.0, -4.15]
    w16a = [-15.22, 0.0, -2.95]
    cf16 = VF(cr16, cam16, w16a, 26)
    fw16a = VF(w16a, cam16, cr16, 30)
    fh16 = VF(hero16, cam16, cr16, 24)
    add("16", N,
        "the suited creeper lunges and wraps the wolf in a wool hug; the wolf yelps, wrenches free and bolts past the camera out into the square",
        "creeper", "two_shot",
        figs={
            "creeper": fig(cr16, cam16, [w16a[0], 1.0, w16a[2]], facing=cf16),
            "wolf": kfig([
                K(0, w16a, fw16a, look=[cr16[0], 1.0, cr16[2]]),
                K(7, [-15.24, 0.0, -2.9], fw16a, look=[cr16[0], 1.0, cr16[2]]),
                K(11, [-15.2, 0.0, -2.7], -14.0, gait="run", ease="linear", look=[-14.9, 0.8, -1.0]),
                K(17, [-15.0, 0.0, -1.7], -8.0, gait="run", ease="linear", look=[-14.8, 0.8, 0.5]),
                K(25, [-14.82, 0.0, -0.3], -4.0, gait="run", ease="linear", look=[-14.72, 0.8, 1.4]),
                K(33, [-14.68, 0.0, 1.15], 0.0, gait="run", ease="linear", look=[-14.65, 0.8, 2.3]),
                K("end", [-14.64, 0.0, 1.5], 0.0, gait="run", ease="linear", look=[-14.64, 0.8, 2.6]),
            ]),
            "hero": fig(hero16, cam16, [cr16[0], 1.0, cr16[2]], facing=fh16),
        },
        acts={
            "creeper": [act("nod", 7, len=10), act("bounce", 44, len=10),
                        act("expr", 7, expr="happy", len=14)],
            "wolf": [act("headShake", 9, len=8), act("panicJump", 11, len=10)],
            "hero": [act("nod", 44, len=14), act("expr", 34, expr="happy", len=19)],
        },
        raw=raws(NIGHT_L, ["lead:creeper", "ignore:wolf@16-53"], [
                ck(0, cam16, look16, 46, "linear"),
                ck("end", [-15.49, 1.3, 0.72], look16, 46, "linear"),
            ],
            blockProps=[
                suit_on_bp(cr16, cf16),
                bp_arms("white", "hug", cr16, cf16),
                fuse_bp("dark", [(0, cr16, False), ("end", cr16, False)], suited=True, cf=cf16),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("wolf", 0, 15), see_id("hero")], "open": True},
    )

    # ======================================================================= 17 suit splits
    cam17 = [-15.5, 1.33, 0.3]
    look17 = [-15.419, 0.761, -3.95]
    hero17, cr17 = [-15.18, 0.0, -3.85], [-15.75, 0.0, -3.95]
    cf17 = VF(cr17, cam17, hero17, 24)
    fh17 = VF(hero17, cam17, cr17, 24)
    add("17", N,
        "the suit rips apart down the back - the white wool panels peel open, scraps and stitches flying off the creeper as it stares in shock",
        "creeper", "three_quarter",
        figs={
            "hero": fig(hero17, cam17, [cr17[0], 1.15, cr17[2]], facing=fh17),
            "creeper": fig(cr17, cam17, [hero17[0], 1.0, hero17[2]], facing=cf17),
        },
        acts={
            "creeper": [act("expr", 17, expr="shock", len=16), act("bounce", 17, len=10),
                        act("headDrop", 33, len=12), act("expr", 33, expr="sad", len=8)],
            "hero": [act("headGrab", 2, len=14), act("expr", 17, expr="shock", len=24)],
        },
        raw=raws(NIGHT_L, ["lead:creeper"], [
                ck(0, cam17, look17, 46, "linear"),
                ck("end", [-15.5, 1.33, 0.2], look17, 46, "linear"),
            ],
            blockProps=[
                *suit_switch_bp(cr17, cf17, 17),
                arms_rows("white", "down", [(0, cr17, cf17, False), (17, cr17, cf17, True), ("end", cr17, cf17, True)]),
                arms_rows("split", "out", [(0, cr17, cf17, True), (17, cr17, cf17, False), ("end", cr17, cf17, False)]),
                fuse_bp("dark", [(0, cr17, False), ("end", cr17, False)], suited=True, cf=cf17),
                scrap_prop(0, [cr17[0] + 0.16, 1.12, cr17[2] + 0.16], [-14.95, 1.42, -3.5], [40, 0, 70]),
                scrap_prop(1, [cr17[0] - 0.18, 1.28, cr17[2] + 0.08], [-16.3, 1.62, -4.3], [-30, 20, -55]),
                scrap_prop(2, [cr17[0] + 0.02, 0.86, cr17[2] + 0.2], [-16.45, 1.05, -3.55], [15, 35, 95]),
            ],
            bursts=[
                burst("@split", [cr17[0], 1.08, cr17[2] + 0.2], ["#ffffff", "#c84b4b", "#ffe9c9"], 18, 1.2, 0.09),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper"),
                         see_pt([cr17[0], 1.1, cr17[2] + 0.2], "suit_split", 17, 999)], "open": True},
    )

    # ======================================================================= 18 looked at me
    cam18 = [-15.5, 1.32, 0.35]
    look18 = [-15.419, 0.761, -3.9]
    hero18, cr18 = [-15.18, 0.0, -3.85], [-15.78, 0.0, -3.9]
    cf18 = VF(cr18, cam18, hero18, 22)
    fh18 = VF(hero18, cam18, cr18, 22)
    add("18", N,
        "silence in the alley: the kid looks up at the creeper; the bare green creeper looks back at the kid, then nods",
        "hero", "medium",
        figs={
            "hero": fig(hero18, cam18, [cr18[0], 1.32, cr18[2]], facing=fh18),
            "creeper": fig(cr18, cam18, [hero18[0], 1.18, hero18[2]], facing=cf18),
        },
        acts={
            "hero": [act("expr", 17, expr="worried", len=27), act("headGrab", 44, len=8)],
            "creeper": [act("headDrop", 17, len=27), act("nod", 44, len=8),
                        act("expr", 17, expr="sad", len=27), act("expr", 44, expr="worried", len=8)],
        },
        raw=raws(NIGHT_L, ["lead:hero"], [
                ck(0, cam18, look18, 46, "linear"),
                ck("end", [-15.5, 1.32, 0.28], look18, 46, "linear"),
            ],
            blockProps=[
                suit_split_bp(cr18, cf18),
                bp_arms("split", "down", cr18, cf18),
                fuse_bp("dark", [(0, cr18, False), ("end", cr18, False)], suited=True, cf=cf18),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper")]},
    )

    # ======================================================================= 19 fuse glowing
    cam19 = [-15.48, 1.38, 0.0]
    look19 = [-15.427, 0.787, -3.82]
    cr19, hero19 = [-15.78, 0.0, -3.88], [-15.15, 0.0, -3.8]
    cf19 = VF(cr19, cam19, hero19, 22)
    fh19 = VF(hero19, cam19, cr19, 22)
    tip19 = lp(cr19, cf19, 0.0, 1.06, 0.25)
    add("19", N,
        "close on the creeper's bare chest: the fuse cord sparks, flickers orange, and burns bright - the kid's hands fly to their mouth",
        "creeper", "three_quarter",
        figs={
            "creeper": fig(cr19, cam19, [hero19[0], 1.05, hero19[2]], facing=cf19),
            "hero": fig(hero19, cam19, [cr19[0], 1.2, cr19[2]], facing=fh19),
        },
        acts={
            "creeper": [act("panicJump", 10, len=10), act("headShake", 24, len=10),
                        act("fists", 30, len=13), act("expr", 0, expr="worried", len=43)],
            "hero": [act("expr", 0, expr="worried", len=30), act("headGrab", 30, len=13),
                     act("expr", 30, expr="shock", len=13)],
        },
        raw=raws(NIGHT_L, ["lead:creeper"], [
                ck(0, cam19, look19, 46, "linear"),
                ck("end", [-15.48, 1.38, 0.08], look19, 46, "linear"),
            ],
            blockProps=[
                suit_split_bp(cr19, cf19),
                bp_arms("split", "down", cr19, cf19),
                fuse_bp("dark", [(0, cr19, False), (7, cr19, True), ("end", cr19, True)], suited=True, cf=cf19),
                fuse_bp("glow", [(0, cr19, True), (7, cr19, False), ("end", cr19, False)], suited=True, cf=cf19),
            ],
            bursts=[
                burst(7, tip19, ["#ff8c1a", "#ffd84d", "#ffffff"], 14, 0.9, 0.08),
                burst(30, tip19, ["#ff8c1a", "#ffd84d"], 10, 0.8, 0.07),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero"),
                         see_pt(tip19, "fuse_glow", 7, 999)]},
    )

    # ======================================================================= 20 I hugged him
    cam20 = [-15.48, 1.32, 0.52]
    look20 = [-15.48, 0.78, -3.85]
    cr20 = [-15.82, 0.0, -3.85]
    hero20k = [[-15.26, 0.0, -4.16], [-15.17, 0.0, -3.82]]
    cf20 = VF(cr20, cam20, hero20k[1], 26)
    fh20a = VF(hero20k[0], cam20, cr20, 26)
    fh20b = VF(hero20k[1], cam20, cr20, 26)
    _bt20 = back_targets(cr20, cf20, 1.04, -0.12, 0.24)
    T20_l = scaled_target(hero20k[1], _bt20[0])
    T20_r = scaled_target(hero20k[1], _bt20[1])
    add("20", N,
        "the kid steps in, throws both arms around the creeper's back and hugs him tight; the creeper shakes, drops its head, then hugs back as the fuse sputters out",
        "hero", "two_shot",
        figs={
            "hero": kfig([
                K(0, hero20k[0], fh20a, look=[cr20[0], 1.15, cr20[2]]),
                K(40, hero20k[0], fh20a, look=[cr20[0], 1.15, cr20[2]]),
                K(58, hero20k[1], fh20b, look=[cr20[0], 1.15, cr20[2]]),
                K("end", hero20k[1], fh20b, look=[cr20[0], 1.15, cr20[2]]),
            ]),
            "creeper": fig(cr20, cam20, [hero20k[1][0], 1.05, hero20k[1][2]], facing=cf20),
        },
        acts={
            "hero": [act("expr", 0, expr="worried", len=58),
                     act("reach", 52, side="l", target=T20_l, len=100),
                     act("reach", 52, side="r", target=T20_r, len=100)],
            "creeper": [act("headShake", 0, len=16), act("headDrop", 34, len=16),
                        act("bounce", 58, len=12), act("expr", 58, expr="happy", len=13)],
        },
        raw=raws(NIGHT_L, ["lead:hero", "allow_overlap"], [
                ck(0, cam20, look20, 44, "linear"),
                ck("end", [-15.48, 1.32, 0.58], look20, 44, "linear"),
            ],
            blockProps=[
                suit_split_bp(cr20, cf20),
                arms_rows("split", "down", [(0, cr20, cf20, False), (58, cr20, cf20, True), ("end", cr20, cf20, True)]),
                arms_rows("split", "hug", [(0, cr20, cf20, True), (58, cr20, cf20, False), ("end", cr20, cf20, False)]),
                fuse_bp("glow", [(0, cr20, False), (62, cr20, True), ("end", cr20, True)], suited=True, cf=cf20),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero")]},
    )

    # ======================================================================= 21 nothing
    cam21 = [-15.48, 1.32, 0.38]
    look21 = [-15.407, 0.799, -3.84]
    cr21, hero21 = [-15.82, 0.0, -3.85], [-15.17, 0.0, -3.82]
    cf21 = VF(cr21, cam21, hero21, 26)
    fh21 = VF(hero21, cam21, cr21, 26)
    _bt21 = back_targets(cr21, cf21, 1.04, -0.12, 0.24)
    T21_l = scaled_target(hero21, _bt21[0])
    T21_r = scaled_target(hero21, _bt21[1])
    add("21", N,
        "dead silence - the kid holds on, eyes squeezed shut, waiting for the blast",
        "hero", "medium",
        figs={
            "hero": fig(hero21, cam21, [cr21[0], 1.1, cr21[2]], facing=fh21),
            "creeper": fig(cr21, cam21, [hero21[0], 1.1, hero21[2]], facing=cf21),
        },
        acts={
            "hero": [act("reach", 0, side="l", target=T21_l, len=15),
                     act("reach", 0, side="r", target=T21_r, len=15),
                     act("expr", 0, expr="worried", len=14)],
            "creeper": [act("expr", 0, expr="worried", len=14)],
        },
        raw=raws(NIGHT_L, ["lead:hero", "held_beat", "allow_overlap"], [
                ck(0, cam21, look21, 42, "linear"),
                ck("end", cam21, look21, 42, "linear"),
            ],
            blockProps=[
                suit_split_bp(cr21, cf21),
                bp_arms("split", "hug", cr21, cf21),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero")]},
    )

    # ======================================================================= 22 held on
    cam22 = [-15.48, 1.32, 0.5]
    look22 = [-15.44, 0.78, -3.85]
    cr22, hero22 = [-15.82, 0.0, -3.85], [-15.17, 0.0, -3.82]
    cf22 = VF(cr22, cam22, hero22, 26)
    fh22 = VF(hero22, cam22, cr22, 26)
    _bt22 = back_targets(cr22, cf22, 1.04, -0.12, 0.24)
    T22_l = scaled_target(hero22, _bt22[0])
    T22_r = scaled_target(hero22, _bt22[1])
    add("22", N,
        "the creeper didn't blow - it just held on; the kid opens one eye, grins, and the creeper nods and hugs back",
        "hero", "three_quarter",
        figs={
            "hero": fig(hero22, cam22, [cr22[0], 1.1, cr22[2]], facing=fh22),
            "creeper": fig(cr22, cam22, [hero22[0], 1.1, hero22[2]], facing=cf22),
        },
        acts={
            "hero": [act("reach", 0, side="l", target=T22_l, len=49),
                     act("reach", 0, side="r", target=T22_r, len=49),
                     act("expr", 0, expr="worried", len=29),
                     act("expr", 29, expr="happy", len=19),
                     act("nod", 30, len=12)],
            "creeper": [act("expr", 0, expr="worried", len=34),
                        act("expr", 34, expr="happy", len=14),
                        act("nod", 34, len=12), act("bounce", 34, len=10)],
        },
        raw=raws(NIGHT_L, ["lead:hero", "allow_overlap"], [
                ck(0, cam22, look22, 44, "linear"),
                ck("end", [-15.48, 1.32, 0.44], look22, 43.5, "linear"),
            ],
            blockProps=[
                suit_split_bp(cr22, cf22),
                bp_arms("split", "hug", cr22, cf22),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero")]},
    )

    # ======================================================================= 23 big wool coat
    cam23 = [-1.3, 1.36, 7.3]
    look23 = [-1.301, 0.875, 2.4]
    cr23 = [-1.45, 0.0, 2.6]
    hero23, dad23 = [-1.96, 0.0, 2.6], [-0.93, 0.0, 2.6]
    go23 = [-2.07, 0.0, 1.8]
    cf23 = VF(cr23, cam23, "cam")
    add("23", DA,
        "dawn: the whole square turns out to see the creeper in its brand-new giant quilted wool coat - red trim, patches, buttons - the tailor kid waves, dad throws his arms up, the golem nods behind them",
        "creeper", "wide",
        figs={
            "creeper": fig(cr23, cam23, [cam23[0], 1.4, cam23[2]], facing=cf23),
            "hero": fig(hero23, cam23, [cr23[0], 1.2, cr23[2]], max_az=24),
            "dad": fig(dad23, cam23, [cr23[0], 1.2, cr23[2]], max_az=24),
            "golem": fig(go23, cam23, [cr23[0], 1.2, cr23[2]], max_az=24),
        },
        acts={
            "creeper": [act("bounce", 60, len=20), act("nod", 72, len=9),
                        act("expr", 0, expr="happy", len=81)],
            "hero": [act("wave", 7, side="l", len=16), act("expr", 7, expr="excited", len=40)],
            "dad": [act("armsUp", 7, len=22), act("expr", 7, expr="happy", len=40)],
            "golem": [act("nod", 62, len=16)],
        },
        props=[held("lantern", "dad", "lantern-dad")],
        raw=raws(DAWN_L, ["lead:creeper"], [
                ck(0, cam23, look23, 46, "linear"),
                ck("end", [-1.3, 1.35, 7.27], look23, 46, "linear"),
            ],
            blockProps=[
                big_coat_bp(cr23, cf23),
                bp_arms("coat", "down", cr23, cf23),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero"), see_id("dad"),
                         see_id("golem")], "open": True},
    )

    # ======================================================================= 24 mannequin
    cam24 = [-4.85, 1.36, 2.5]
    look24 = [-4.7, 0.72, -2.5]
    man24, cr24, dad24 = [-5.5, 0.0, -2.85], [-4.9, 0.0, -2.55], [-4.3, 0.0, -2.2]
    cf24 = VF(cr24, cam24, "cam")
    add("24", DA,
        "dawn on the tailor porch: dad poses the big-coated creeper beside the tailor's mannequin like a store dummy; the creeper holds stiff and proud, dad gives a thumbs-up",
        "creeper", "two_shot",
        figs={
            "creeper": fig(cr24, cam24, [cam24[0], 1.4, cam24[2]], facing=cf24),
            "dad": fig(dad24, cam24, [cr24[0], 1.2, cr24[2]], max_az=24),
        },
        acts={
            "creeper": [act("nod", 6, len=10), act("bounce", 49, len=12),
                        act("expr", 22, expr="happy", len=24)],
            "dad": [act("palms", 6, len=16), act("nod", 22, len=14),
                    act("thumbsUp", 49, len=14), act("expr", 49, expr="happy", len=14)],
        },
        raw=raws(DAWN_L, ["lead:creeper"], [
                ck(0, cam24, look24, 46, "linear"),
                ck("end", [-4.85, 1.35, 2.43], look24, 46, "linear"),
            ],
            blockProps=[
                big_coat_bp(cr24, cf24),
                bp_arms("coat", "down", cr24, cf24),
                mannequin_bp(man24, 7.5),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("dad"),
                         see_pt([man24[0], 1.3, man24[2]], "mannequin")], "open": True},
    )

    # ======================================================================= 25 hugs carefully
    cam25 = [0.0, 1.32, 6.0]
    look25 = [0.13, 0.646, 1.3]
    na25, cr25, may25, hero25 = [-0.36, 0.0, 1.25], [0.02, 0.0, 1.35], [0.62, 0.0, 0.95], [-0.64, 0.0, 1.6]
    cf25 = VF(cr25, cam25, na25, 24)
    add("25", DA,
        "dawn: the big-coated creeper bends in and hugs the baker carefully, gently, arms wrapped round; the baker throws both arms up in delight, the mayor and the tailor kid cheer",
        "creeper", "two_shot",
        figs={
            "neighbor-a": fig(na25, cam25, [cr25[0], 1.2, cr25[2]], max_az=24),
            "creeper": fig(cr25, cam25, [na25[0], 1.2, na25[2]], facing=cf25),
            "mayor": fig(may25, cam25, [cr25[0], 1.2, cr25[2]], max_az=24),
            "hero": fig(hero25, cam25, [cr25[0], 1.2, cr25[2]], max_az=24),
        },
        acts={
            "creeper": [act("nod", 12, len=10), act("bounce", 36, len=12),
                        act("expr", 17, expr="happy", len=39)],
            "neighbor-a": [act("armsUp", 12, len=44), act("expr", 12, expr="happy", len=44)],
            "mayor": [act("bounce", 36, len=10), act("expr", 36, expr="happy", len=20)],
            "hero": [act("wave", 36, side="l", len=16), act("expr", 36, expr="happy", len=20)],
        },
        raw=raws(DAWN_L, ["lead:creeper"], [
                ck(0, cam25, look25, 54, "linear"),
                ck("end", [0.0, 1.31, 5.95], look25, 54, "linear"),
            ],
            blockProps=[
                big_coat_bp(cr25, cf25),
                bp_arms("coat", "hug", cr25, cf25),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("neighbor-a"), see_id("mayor"),
                         see_id("hero")], "open": True},
    )

    # ======================================================================= 26 town hugs back
    cam26 = [0.0, 1.38, 7.6]
    look26 = [-0.25, 0.773, 1.55]
    cr26, hero26 = [-0.7, 0.0, 1.65], [-0.15, 0.0, 1.8]
    dad26, may26, go26 = [-1.35, 0.0, 1.65], [-0.25, 0.0, 0.95], [-1.55, 0.0, 0.6]
    nb26 = [0.36, 0.0, 1.85]
    cf26 = VF(cr26, cam26, hero26, 22)
    fh26 = VF(hero26, cam26, cr26, 22)
    T26_l = scaled_target(hero26, lp(cr26, cf26, -0.30, 1.05, 0.10))
    T26_r = scaled_target(hero26, lp(cr26, cf26, 0.10, 1.05, 0.26))
    add("26", DA,
        "dawn in the square: the tailor kid wraps both arms around the big-coated creeper, and the whole town piles in around them - dad, the mayor, the golem and the butcher - hugging him back",
        "hero", "wide",
        figs={
            "creeper": fig(cr26, cam26, [hero26[0], 1.2, hero26[2]], facing=cf26),
            "hero": fig(hero26, cam26, [cr26[0], 1.2, cr26[2]], facing=fh26),
            "dad": fig(dad26, cam26, [cr26[0], 1.2, cr26[2]], max_az=24),
            "mayor": fig(may26, cam26, [cr26[0], 1.2, cr26[2]], max_az=24),
            "golem": fig(go26, cam26, [cr26[0], 1.2, cr26[2]], max_az=24),
            "neighbor-b": fig(nb26, cam26, [cr26[0], 1.2, cr26[2]], max_az=24),
        },
        acts={
            "hero": [act("reach", 4, side="l", target=T26_l, len=60),
                     act("reach", 4, side="r", target=T26_r, len=60),
                     act("expr", 0, expr="happy", len=33),
                     act("expr", 33, expr="happy", len=19),
                     act("nod", 33, len=14)],
            "creeper": [act("bounce", "@hugs", len=20), act("nod", "@back", len=14),
                        act("expr", "@hugs", expr="happy", len=34)],
            "dad": [act("armsUp", 7, len=20), act("expr", 7, expr="happy", len=34)],
            "mayor": [act("wave", 22, len=18), act("expr", 22, expr="happy", len=30)],
            "golem": [act("nod", 17, len=16)],
            "neighbor-b": [act("bounce", 22, len=12), act("expr", 22, expr="happy", len=30)],
        },
        raw=raws(DAWN_L, ["lead:creeper"], [
                ck(0, cam26, look26, 50, "linear"),
                ck("end", [0.0, 1.37, 7.6], look26, 50, "linear"),
            ],
            blockProps=[
                big_coat_bp(cr26, cf26),
                bp_arms("coat", "hug", cr26, cf26),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero"), see_id("dad"),
                         see_id("neighbor-b")], "open": True},
    )

    out_dir = Path(proj_dir) if proj_dir else PROJ
    SB.write(out_dir)
    ap = out_dir / "anim" / "autokey.json"
    spec = json.loads(ap.read_text(encoding="utf-8"))
    spec["maxCuts"] = 40
    ap.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")
    cfg_path = out_dir / "anim" / "project.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    cfg.setdefault("direction", {})["maxCuts"] = 40
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_autokey(PROJ)
