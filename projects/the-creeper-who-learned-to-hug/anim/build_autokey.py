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
NIGHT_L = {"hemi": 1.2, "hemiSky": "#9fb0e0", "hemiGround": "#26304a", "sunI": 0.4,
           "sun": "#c8d4ff", "sky": "#0e1526", "fog": "#18203a", "fogNear": 18, "fogFar": 68, "blockLight": 14}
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


def VF(actor, cam, target, max_az=85.0):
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


def fig(at, cam, look, facing=None, **kw):
    d = {"at": at3(at),
         "facing": VF(at, cam, look) if facing is None else round(float(facing), 1),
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
                out.append(bx([0.11, 0.46, 0.13], [s * 0.305, 0.62, 0.01], color=sleeve))
                if cuff:
                    out.append(bx([0.12, 0.06, 0.14], [s * 0.305, 0.60, 0.01], color=RED))
                out.append(bx([0.13, 0.15, 0.17], [s * 0.305, 0.45, 0.01], color=GREEN_D))
        elif pose == "out":
            if wide:
                out += [bx([0.52, 0.155, 0.18], [s * 0.53, 0.90, 0.0], color=sleeve),
                        bx([0.07, 0.17, 0.19], [s * 0.70, 0.89, 0.0], color=RED),
                        bx([0.13, 0.16, 0.17], [s * 0.78, 0.89, 0.0], color=GREEN_D)]
            else:
                out.append(bx([0.46, 0.11, 0.13], [s * 0.49, 0.92, 0.0], color=sleeve))
                if cuff:
                    out.append(bx([0.07, 0.14, 0.15], [s * 0.665, 0.905, 0.0], color=RED))
                out.append(bx([0.13, 0.15, 0.17], [s * 0.74, 0.89, 0.0], color=GREEN_D))
        else:  # hug
            if wide:
                out += [bx([0.155, 0.16, 0.46], [s * 0.34, 0.85, 0.23], color=sleeve),
                        bx([0.34, 0.15, 0.16], [s * 0.18, 0.86, 0.46], color=sleeve),
                        bx([0.17, 0.16, 0.07], [s * 0.34, 0.85, 0.42], color=RED),
                        bx([0.13, 0.15, 0.17], [s * 0.02, 0.86, 0.49], color=GREEN_D)]
            else:
                out.append(bx([0.11, 0.12, 0.44], [s * 0.325, 0.88, 0.22], color=sleeve))
                out.append(bx([0.32, 0.11, 0.12], [s * 0.17, 0.89, 0.44], color=sleeve))
                if cuff:
                    out.append(bx([0.13, 0.14, 0.07], [s * 0.325, 0.86, 0.40], color=RED))
                out.append(bx([0.13, 0.15, 0.17], [s * 0.02, 0.87, 0.47], color=GREEN_D))
    if kind == "split" and pose in ("down", "out"):
        out.append(bx([0.12, 0.16, 0.07], [0.335, 0.95, 0.065], color=GREEN))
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
    # red collar
    b.append(bx([0.56, 0.09, 0.05], [0, 1.03, 0.19], color=RED))
    if back == "full":
        b.append(bx([0.56, 0.09, 0.05], [0, 1.03, -0.19], color=RED))
    b += [bx([0.05, 0.09, 0.34], [0.30, 1.03, 0], color=RED),
          bx([0.05, 0.09, 0.34], [-0.30, 1.03, 0], color=RED)]
    # red hem band
    b.append(bx([0.62, 0.07, 0.065], [0, 0.325, 0.16], color=RED))
    if back == "full":
        b.append(bx([0.62, 0.07, 0.065], [0, 0.325, -0.16], color=RED))
    b += [bx([0.065, 0.07, 0.40], [0.305, 0.325, 0], color=RED),
          bx([0.065, 0.07, 0.40], [-0.305, 0.325, 0], color=RED)]
    # quilt stitch lines + seams
    for y in (0.52, 0.72, 0.92):
        b.append(bx([0.56, 0.028, 0.02], [0, y, 0.20], color=RED))
        if back == "full":
            b.append(bx([0.56, 0.028, 0.02], [0, y, -0.20], color=RED))
    b.append(bx([0.028, 0.76, 0.02], [0, 0.34, 0.20], color="#e07a7a"))
    if back == "full":
        b.append(bx([0.028, 0.76, 0.02], [0, 0.34, -0.20], color="#e07a7a"))
    for y in (0.60, 0.80, 1.00):
        b.append(bx([0.055, 0.055, 0.03], [0, y, 0.205], color="#9e3434"))
    # leg cuffs
    for sx in (1, -1):
        for sz in (1, -1):
            b.append(bx([0.22, 0.21, 0.20], [sx * 0.13, 0.03, sz * 0.125], **wool))
            b.append(bx([0.23, 0.045, 0.21], [sx * 0.13, 0.02, sz * 0.125], color=RED))
    return b


def suit_on_boxes():
    return _suit_body("full")


def suit_split_boxes():
    b = _suit_body("none")
    wool = dict(tex="block/white_wool", color=WOOL_WHITE)
    b += [bx([0.26, 0.82, 0.06], [0.165, 0.32, -0.17], **wool),
          bx([0.26, 0.82, 0.06], [-0.165, 0.32, -0.17], **wool),
          bx([0.045, 0.78, 0.03], [0.045, 0.34, -0.205], color=RED),
          bx([0.045, 0.78, 0.03], [-0.045, 0.34, -0.205], color=RED),
          bx([0.11, 0.28, 0.045], [0.12, 0.05, -0.20], **wool),
          bx([0.09, 0.22, 0.045], [-0.05, 0.10, -0.205], color=RED),
          bx([0.08, 0.30, 0.045], [-0.18, 0.03, -0.195], **wool),
          bx([0.055, 0.30, 0.11], [0.35, 0.52, 0.02], **wool)]
    return b


def suit_on_bp(cr, cf):
    return prop(suit_on_boxes(), [pk(0, cr, -float(cf))], tags=["suit", "wool"])


def suit_split_bp(cr, cf):
    return prop(suit_split_boxes(), [pk(0, cr, -float(cf))], tags=["suit", "wool"])


def suit_switch_bp(cr, cf, f_split):
    wool = dict(tex="block/white_wool", color=WOOL_WHITE)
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
    # red hem
    b += [bx([0.76, 0.08, 0.09], [0, 0.22, 0.205], color=RED),
          bx([0.76, 0.08, 0.09], [0, 0.22, -0.205], color=RED),
          bx([0.09, 0.08, 0.46], [0.375, 0.22, 0], color=RED),
          bx([0.09, 0.08, 0.46], [-0.375, 0.22, 0], color=RED)]
    # collar
    b += [bx([0.66, 0.10, 0.06], [0, 1.08, 0.225], color=RED),
          bx([0.66, 0.10, 0.06], [0, 1.08, -0.225], color=RED),
          bx([0.06, 0.10, 0.44], [0.365, 1.08, 0], color=RED),
          bx([0.06, 0.10, 0.44], [-0.365, 1.08, 0], color=RED)]
    # patches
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
    z = 0.225 if suited else 0.13
    cord, tip = ("#ff8c1a", YELLOW) if variant == "glow" else ("#2a2a2a", "#4a4a4a")
    return [bx([0.06, 0.30, 0.06], [0, 0.78, z], color=cord),
            bx([0.10, 0.10, 0.10], [0, 1.06, z], color=tip)]


def fuse_bp(variant, keys, suited=False, cf=0.0, tags=("fuse",)):
    # keys: (f, at, hidden?)
    return prop(fuse_boxes(variant, suited), bp_path(keys, cf), tags=tags)


def tape_arm_bp(cr, cf):
    boxes = [bx([1.60, 0.035, 0.05], [0, 1.02, 0.08], color=YELLOW),
             bx([0.04, 0.05, 0.06], [0.72, 1.015, 0.08], color="#2a2a2a"),
             bx([0.04, 0.05, 0.06], [-0.72, 1.015, 0.08], color="#2a2a2a")]
    return prop(boxes, bp_path([(0, cr, None), ("end", cr, None)], cf), tags=["tape"])


def tape_leg_bp(cr, cf, f_from):
    boxes = [bx([0.05, 0.36, 0.03], [0.13, 0.01, 0.18], color=YELLOW),
             bx([0.07, 0.04, 0.035], [0.13, 0.19, 0.18], color="#2a2a2a")]
    return prop(boxes, bp_path([(0, cr, True), (f_from, cr, False), ("end", cr, False)], cf), tags=["tape"])


def suit_counter_bp():
    boxes = [bx([0.46, 0.10, 0.34], [0, 0, 0], tex="block/white_wool", color=WOOL_WHITE),
             bx([0.40, 0.08, 0.30], [0, 0.10, 0], tex="block/white_wool", color="#f4f4f4"),
             bx([0.48, 0.03, 0.36], [0, 0.075, 0], color=RED),
             bx([0.06, 0.03, 0.06], [0, 0.18, 0.02], color="#9e3434")]
    path = [pk(0, [-3.05, 1.0, -3.45], 0.0),
            pk("@sewed", [-3.05, 1.07, -3.45], 0.0, ease="inOut"),
            pk("@tight", [-3.05, 1.0, -3.45], 0.0, ease="inOut"),
            pk("end", [-3.05, 1.0, -3.45], 0.0)]
    return prop(boxes, path, tags=["suit", "wool"])


def scrap_prop(idx, start, end, rot_end):
    wool = dict(tex="block/white_wool", color=WOOL_WHITE)
    if idx == 0:
        boxes = [bx([0.18, 0.12, 0.05], [0, 0, 0], **wool),
                 bx([0.18, 0.035, 0.055], [0, 0.09, 0], color=RED)]
    elif idx == 1:
        boxes = [bx([0.14, 0.16, 0.05], [0, 0, 0], color=RED),
                 bx([0.05, 0.16, 0.055], [0.06, 0, 0], **wool)]
    else:
        boxes = [bx([0.13, 0.20, 0.05], [0, 0, 0], **wool)]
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


def scarecrow_bp():
    return prop(SCARECROW_BOXES, [pk(0, [4.5, 0.0, -7.5], 69.0)], tags=["scarecrow"], shadow=True)


MANNEQUIN_BOXES = [
    bx([0.50, 0.08, 0.50], [0, 0, 0], color="#7a5a36"),
    bx([0.08, 0.62, 0.08], [0, 0.08, 0], color="#6b4a2a"),
    bx([0.50, 0.66, 0.32], [0, 0.72, 0], tex="block/white_wool", color="#f5f2e8"),
    bx([0.62, 0.10, 0.34], [0, 1.36, 0], tex="block/white_wool", color="#f5f2e8"),
    bx([0.52, 0.05, 0.34], [0, 0.74, 0], color=RED),
    bx([0.10, 0.12, 0.10], [0, 1.46, 0], color="#7a5a36"),
    bx([0.18, 0.18, 0.18], [0, 1.58, 0], color="#7a5a36"),
]


def mannequin_bp():
    return prop(MANNEQUIN_BOXES, [pk(0, [-6.55, 0.0, -2.7], 0.0)], tags=["mannequin"], shadow=True)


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


def arms_rows(kind, pose, rows, tags=("arms",)):
    """rows: [(f, at, facing, hidden)] -> arms BlockProp with per-key facing."""
    return prop(arms_boxes(kind, pose),
                [pk(f, at_, -float(cf), hidden=h) for (f, at_, cf, h) in rows], tags=tags)


def build_autokey(proj_dir=None):
    global SB
    SB = ShotBuilder("in-this-town", cast=CAST, slug=SLUG)
    SB.cfg = {**SB.cfg, "maxCuts": 40}

    # ======================================================================= 01 hook
    cam0 = [0.8, 1.55, 5.6]
    hero1 = [0.3, 0.0, 1.45]
    cr1a, cr1b, cr1c = [-1.05, 0.0, 0.75], [-0.45, 0.0, 1.05], [-0.12, 0.0, 1.28]
    f1a = VF(cr1a, cam0, hero1)
    f1b = VF(cr1b, cam0, hero1)
    f1c = VF(cr1c, cam0, hero1)
    add("01", D,
        "town square, bright day: the creeper shuffles toward the tailor kid with its arms out for a hug; it gets close, starts to swell, and BOOMS - the street cracks open behind them",
        "creeper", "wide",
        figs={
            "creeper": kfig([
                K(0, cr1a, f1a, look=[hero1[0], 0.95, hero1[2]]),
                K(51, cr1b, f1b, look=[hero1[0], 0.95, hero1[2]]),
                K(68, cr1c, f1c, look=[hero1[0], 0.95, hero1[2]]),
                K("end", cr1c, f1c, look=[hero1[0], 0.95, hero1[2]]),
            ]),
            "hero": fig(hero1, cam0, [-0.8, 1.05, 0.95],
                        facing=VF(hero1, cam0, [-0.8, 0, 0.95])),
        },
        acts={
            "creeper": [act("lift", 51, len=14), act("bounce", 68, len=12),
                        act("twitch", 0, len=24)],
            "hero": [act("lift", 63, len=14), act("bounce", 68, len=10),
                     act("crouch", 88, len=16), act("headGrab", 88, len=16),
                     act("expr", 88, expr="shock"), act("expr", 94, expr="worried")],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [0.8, 1.55, 5.6], [-0.05, 0.90, 1.05], 60, "linear"),
                ck(51, [0.60, 1.42, 5.0], [-0.08, 0.80, 1.0], 56),
                ck(63, [0.65, 1.40, 4.7], [-0.05, 0.78, 1.0], 55),
                ck(88, [1.05, 1.90, 6.3], [-0.05, 0.72, 0.85], 60),
                ck("end", [1.08, 1.92, 6.42], [-0.05, 0.72, 0.85], 58),
            ],
            blockProps=[
                arms_rows("green", "out", [(0, cr1a, f1a, False), (51, cr1b, f1b, True),
                                           ("end", cr1c, f1c, True)]),
                arms_rows("green", "hug", [(0, cr1a, f1a, True), (51, cr1b, f1b, False),
                                           (68, cr1c, f1c, False), (88, cr1c, f1c, True),
                                           ("end", cr1c, f1c, True)]),
            ],
            bursts=[
                burst(88, [-1.0, 0.8, 1.0], ["#ffffff", "#fff1b8", "#b8b8b8"], 20, 1.3, 0.11),
                burst(88, [-1.0, 1.3, 1.0], ["#ff8c1a", "#c84b4b", "#8e8e8a"], 12, 1.0, 0.09),
            ],
            booms=[{"f": 88, "at": [-1.0, 0.8, 1.0], "mob": "creeper", "fuse": 16,
                    "cells": [[x, -1, z] for x in (-3, -2, -1) for z in (-1, 0, 1)],
                    "shake": False}],
        ),
        shake=[{"f": 88, "amp": 0.28, "len": 12}],
        sub_shots=[
            {"shot": "wide", "subject": "creeper", "start": 0, "end": 51,
             "azimuth": -16, "elevation": 8, "fov": 58},
            {"shot": "three_quarter", "subject": "two:creeper,hero", "start": 51, "end": "end",
             "azimuth": 18, "elevation": 6, "fov": 54},
        ],
        compose={"see": [see_id("creeper", 0, 85),
                         see_pt([-1.0, 0.8, 1.0], "blast", 88, 999),
                         see_id("hero")], "open": True},
    )

    # ======================================================================= 02 scarecrow
    cam2 = [8.2, 1.48, -5.35]
    cr2a, cr2b, cr2c = [2.75, 0.0, -6.45], [3.15, 0.0, -6.6], [3.35, 0.0, -6.65]
    sc2 = [4.5, 0.0, -7.5]
    f2a, f2b, f2c = VF(cr2a, cam2, sc2), VF(cr2b, cam2, sc2), VF(cr2c, cam2, sc2)
    add("02", D,
        "behind the bakery: the creeper holds its arms out to a scarecrow in a red shirt, shuffling in and stopping short, desperate for a hug",
        "creeper", "three_quarter",
        figs={
            "creeper": kfig([
                K(0, cr2a, f2a, look=[4.5, 1.2, -7.5]),
                K(47, cr2b, f2b, look=[4.5, 1.2, -7.5]),
                K(67, cr2c, f2c, look=[4.5, 1.2, -7.5]),
                K("end", cr2c, f2c, look=[4.5, 1.2, -7.5]),
            ]),
        },
        acts={
            "creeper": [act("lift", 47, len=26), act("bounce", 67, len=12),
                        act("twitch", 0, len=22)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [8.2, 1.48, -5.35], [4.33, 0.98, -7.0], 58, "linear"),
                ck("end", [7.9, 1.45, -5.42], [4.35, 0.98, -7.0], 59),
            ],
            blockProps=[
                arms_rows("green", "out", [(0, cr2a, f2a, False), (47, cr2b, f2b, False),
                                           (67, cr2c, f2c, False), ("end", cr2c, f2c, False)]),
                scarecrow_bp(),
            ],
        ),
        compose={"see": [see_id("creeper"),
                         see_pt([4.5, 1.15, -7.5], "scarecrow")]},
    )

    # ======================================================================= 03 boom fence
    cam3 = [9.7, 1.6, -5.2]
    cr3a, cr3b, cr3c = [2.6, 0.0, -6.6], [3.8, 0.0, -6.9], [4.0, 0.0, -6.95]
    f3a, f3b, f3c = VF(cr3a, cam3, sc2), VF(cr3b, cam3, sc2), VF(cr3c, cam3, sc2)
    add("03", D,
        "the creeper gets close to the scarecrow, swells, and BOOMS: the wooden fence beside the bakery bursts apart, another fence gone",
        "creeper", "medium",
        figs={
            "creeper": kfig([
                K(0, cr3a, f3a, look=[4.5, 1.2, -7.5]),
                K(30, cr3b, f3b, look=[4.5, 1.2, -7.5]),
                K(37, cr3c, f3c, look=[4.5, 1.2, -7.5]),
                K("end", cr3c, f3c, look=[4.5, 1.2, -7.5]),
            ]),
        },
        acts={
            "creeper": [act("lift", 30, len=14), act("bounce", 37, len=12),
                        act("twitch", 0, len=16), act("headDrop", 49, len=12)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [9.7, 1.6, -5.2], [5.0, 0.95, -7.2], 54, "linear"),
                ck(30, [9.62, 1.59, -5.22], [5.0, 0.95, -7.2], 52.5),
                ck(37, [9.56, 1.58, -5.24], [5.02, 0.95, -7.21], 51.5),
                ck(49, [9.50, 1.57, -5.26], [5.06, 0.95, -7.22], 50.5),
                ck(61, [9.44, 1.56, -5.28], [5.12, 0.95, -7.23], 49.5),
                ck(67, [9.40, 1.55, -5.29], [5.14, 0.95, -7.24], 49.0),
                ck("end", [9.36, 1.54, -5.30], [5.16, 0.95, -7.25], 48.5),
            ],
            blockProps=[
                arms_rows("green", "out", [(0, cr3a, f3a, False), (30, cr3b, f3b, False),
                                           (37, cr3c, f3c, False), ("end", cr3c, f3c, False)]),
                scarecrow_bp(),
                prop([
                    bx([0.80, 0.09, 0.12], [0.0, 0.0, 0.0], color="#8a5a2b"),
                    bx([0.62, 0.09, 0.11], [0.30, 0.09, 0.16], color="#7a5a36"),
                    bx([0.52, 0.08, 0.10], [-0.24, 0.16, 0.22], color="#9a6a3b"),
                ], [
                    pk(0, [6.7, 1.3, -7.0], 15.0, hidden=True),
                    pk(60, [6.7, 1.3, -7.0], 15.0, hidden=False, ease="linear"),
                    pk(70, [6.6, 0.06, -6.95], 35.0, hidden=False, ease="cubicOut"),
                ], tags=["debris"], shadow=False),
            ],
            bursts=[
                burst(37, [7.0, 1.2, -7.4], ["#8e8e8a", "#ff8c1a", "#c84b4b"], 20, 1.4, 0.12),
                burst(37, [4.0, 1.0, -7.0], ["#fff1b8", "#ffd84d", "#b8b8b8"], 10, 0.9, 0.08),
            ],
            booms=[{"f": 37, "at": [7.0, 1.0, -7.3],
                    "cells": [[6, 0, -8], [6, 1, -8], [7, 0, -8], [7, 1, -8]],
                    "shake": False}],
        ),
        shake=[{"f": 37, "amp": 0.22, "len": 10}],
        compose={"see": [see_id("creeper"),
                         see_pt([4.5, 1.15, -7.5], "scarecrow"),
                         see_pt([6.9, 1.0, -6.8], "fence_gap")]},
    )

    # ======================================================================= 04 tailor kid
    cam4 = [-3.7, 1.35, 1.8]
    hero4 = [-4.6, 0.0, -2.5]
    add("04", D,
        "the tailor kid stands in the square holding up a paper pattern - I know how to fix a fit",
        "hero", "medium",
        figs={
            "hero": fig(hero4, cam4, cam4, facing=VF(hero4, cam4, "cam")),
        },
        acts={
            "hero": [act("wave", 8, side="l", len=16), act("palms", 12, len=18),
                     act("nod", 53, len=12), act("expr", 63, expr="happy")],
        },
        props=[held("paper", "hero", "paper-hero")],
        raw=raws(DAY_L, ["lead:hero"], [
                ck(0, [-3.7, 1.35, 1.8], [-4.5, 0.95, -2.8], 54, "linear"),
                ck("end", [-3.72, 1.35, 1.68], [-4.5, 0.95, -2.8], 52),
            ],
        ),
        compose={"see": [see_id("hero")]},
    )

    # ======================================================================= 05 measure
    cam5 = [-4.15, 1.45, 2.25]
    hero5, cr5 = [-5.05, 0.0, -2.5], [-3.6, 0.0, -2.35]
    cf5 = VF(cr5, cam5, hero5)
    add("05", D,
        "the kid stretches a yellow measuring tape from the creeper's shoulder to its wrist and down to its short legs: long arms, short legs",
        "two:hero,creeper", "two_shot",
        figs={
            "hero": fig(hero5, cam5, [cr5[0], 1.1, cr5[2]]),
            "creeper": fig(cr5, cam5, [hero5[0], 1.0, hero5[2]]),
        },
        acts={
            "hero": [act("reach", "@measured", target=[-3.6, 1.0, -2.35], len=18),
                     act("point", "@Long", target=[-3.6, 1.42, -2.35], len=14),
                     act("headShake", "@Short", len=14), act("nod", 53, len=10)],
            "creeper": [act("lift", "@Long", len=16), act("bounce", "@Short", len=12),
                        act("twitch", 0, len=20)],
        },
        props=[held("lead", "hero", "lead-hero")],
        raw=raws(DAY_L, ["lead:hero"], [
                ck(0, [-4.15, 1.45, 2.25], [-4.2, 1.02, -2.45], 58, "linear"),
                ck("end", [-4.15, 1.43, 2.12], [-4.12, 1.02, -2.45], 58),
            ],
            blockProps=[
                bp_arms("green", "out", cr5, cf5),
                tape_arm_bp(cr5, cf5),
                tape_leg_bp(cr5, cf5, 48),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper")]},
    )

    # ======================================================================= 06 fuse heart
    cam6 = [-3.6, 1.52, 2.2]
    cr6 = [-4.0, 0.0, -2.5]
    cf6 = VF(cr6, cam6, "cam")
    add("06", D,
        "close on the creeper's chest: the kid's finger points out the dark fuse cord sticking out where a heart should be",
        "creeper", "medium",
        figs={
            "creeper": fig(cr6, cam6, cam6, facing=cf6),
        },
        acts={
            "creeper": [act("twitch", 0, len=24), act("headDrop", 27, len=14)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [-3.6, 1.52, 2.2], [-3.7, 0.98, -2.5], 46, "linear"),
                ck("end", [-3.58, 1.50, 2.08], [-3.7, 0.98, -2.5], 45),
            ],
            blockProps=[
                bp_arms("green", "down", cr6, cf6),
                fuse_bp("dark", [(0, cr6, False), (12, cr6, True), ("end", cr6, True)], suited=False, cf=cf6),
                fuse_bp("glow", [(0, cr6, True), (12, cr6, False), ("end", cr6, False)], suited=False, cf=cf6),
            ],
            bursts=[
                burst(12, [-4.0, 0.98, -2.36], ["#ff8c1a", "#ffd84d", "#ffffff"], 12, 0.8, 0.07),
            ],
        ),
        compose={"see": [see_id("creeper"),
                         see_pt([-4.0, 0.95, -2.36], "fuse")]},
    )

    # ======================================================================= 07 wool suit
    cam7 = [-3.45, 1.5, 2.15]
    hero7, cr7 = [-2.65, 0.0, -2.65], [-4.2, 0.0, -2.5]
    cf7 = VF(cr7, cam7, hero7)
    suit7 = [-3.05, 0.0, -3.45]
    add("07", D,
        "the kid stitches a thick white quilted wool suit together on a little wool counter, pulling the thread tight; the creeper watches",
        "two:hero,creeper", "two_shot",
        figs={
            "hero": fig(hero7, cam7, [suit7[0], 1.05, suit7[2]],
                        facing=VF(hero7, cam7, suit7, max_az=80)),
            "creeper": fig(cr7, cam7, [hero7[0], 1.0, hero7[2]]),
        },
        acts={
            "hero": [act("tap", "@sewed", target=[-3.05, 1.05, -3.45], len=16),
                     act("palms", 28, len=16), act("expr", 41, expr="happy"),
                     act("nod", 51, len=12)],
            "creeper": [act("lift", 12, len=16), act("twitch", 0, len=16)],
        },
        props=[held("string", "hero", "string-hero")],
        raw=raws(DAY_L, ["lead:hero"], [
                ck(0, [-3.45, 1.50, 2.15], [-3.32, 1.02, -2.75], 58.5, "linear"),
                ck("end", [-3.45, 1.48, 2.05], [-3.30, 1.02, -2.78], 58.5),
            ],
            blockProps=[
                bp_arms("green", "down", cr7, cf7),
                suit_counter_bp(),
            ],
            bursts=[
                burst("@sewed", [-3.05, 1.2, -3.4], ["#ffffff", "#c84b4b"], 10, 0.8, 0.06),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper"),
                         see_pt([-3.05, 1.15, -3.45], "suit")]},
    )

    # ======================================================================= 08 held breath
    cam8 = [-4.8, 1.35, 3.0]
    cr8, hero8 = [-2.4, 0.0, 0.6], [-1.5, 0.0, 0.9]
    cf8 = VF(cr8, cam8, hero8)
    add("08", D,
        "the creeper now wears the white quilted suit with red stitching; it holds its breath and squeezes its fists while the kid holds theirs",
        "two:creeper,hero", "two_shot",
        figs={
            "creeper": fig(cr8, cam8, [hero8[0], 1.0, hero8[2]]),
            "hero": fig(hero8, cam8, [cr8[0], 1.05, cr8[2]]),
        },
        acts={
            "hero": [act("fists", 7, len=30), act("expr", 18, expr="worried")],
            "creeper": [act("lift", 7, len=16), act("twitch", 0, len=20)],
        },
        raw=raws(DAY_L, ["lead:hero"], [
                ck(0, [-4.8, 1.35, 3.0], [-2.05, 0.90, 0.72], 58, "linear"),
                ck("end", [-4.8, 1.35, 3.05], [-2.05, 0.88, 0.72], 58),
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
    cam9 = [9.8, 1.65, -5.6]
    cr9, hero9 = [4.5, 0.0, -6.8], [5.05, 0.0, -6.15]
    add("09", D,
        "the suited creeper wraps its wool arms around the scarecrow; nothing blows - the fence behind stays in one piece, and the kid nods, relieved",
        "hero", "three_quarter",
        figs={
            "creeper": fig(cr9, cam9, [4.5, 1.2, -7.5], facing=180.0),
            "hero": fig(hero9, cam9, [cr9[0], 1.05, cr9[2]]),
        },
        acts={
            "creeper": [act("lift", 7, len=12), act("bounce", 36, len=10),
                        act("twitch", 0, len=20)],
            "hero": [act("nod", 45, len=14), act("expr", 36, expr="happy")],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [9.8, 1.65, -5.6], [3.8, 1.02, -7.15], 58, "linear"),
                ck("end", [9.55, 1.62, -5.62], [3.82, 0.99, -7.15], 57),
            ],
            blockProps=[
                scarecrow_bp(),
                suit_on_bp(cr9, 180.0),
                bp_arms("white", "hug", cr9, 180.0),
                fuse_bp("dark", [(0, cr9, False), ("end", cr9, False)], suited=True, cf=180.0),
            ],
            booms=[{"f": -999, "at": [7.0, 1.0, -7.3],
                    "cells": [[6, 0, -8], [6, 1, -8], [7, 0, -8], [7, 1, -8]],
                    "flash": 0, "smoke": 1, "shake": False}],
        ),
        compose={"see": [see_id("creeper"), see_id("hero"),
                         see_pt([4.5, 1.2, -7.5], "scarecrow")]},
    )

    # ======================================================================= 10 golem test
    cam10 = [0.6, 1.5, 5.9]
    go10, cr10, hero10 = [-2.4, 0.0, 1.2], [-1.2, 0.0, 1.55], [-0.55, 0.0, 1.95]
    cf10 = VF(cr10, cam10, go10)
    add("10", D,
        "the wool-suited creeper hugs the big iron golem; the golem nods - nothing blew; the kid pumps both arms in relief",
        "two:creeper,golem", "two_shot",
        figs={
            "golem": fig(go10, cam10, [cr10[0], 1.25, cr10[2]]),
            "creeper": fig(cr10, cam10, [go10[0], 1.35, go10[2]]),
            "hero": fig(hero10, cam10, [cr10[0], 1.05, cr10[2]]),
        },
        acts={
            "golem": [act("nod", 52, len=14)],
            "hero": [act("armsUp", 43, len=16), act("expr", 43, expr="excited")],
            "creeper": [act("lift", 7, len=18), act("bounce", 43, len=10),
                        act("twitch", 0, len=16)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [0.6, 1.50, 5.9], [-1.4, 1.08, 1.2], 60, "linear"),
                ck("end", [0.63, 1.49, 5.76], [-1.42, 1.07, 1.2], 59.5),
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
    cam11 = [0.6, 1.55, 6.0]
    may11, cr11 = [3.0, 0.0, 1.2], [1.85, 0.0, 1.65]
    cf11 = VF(cr11, cam11, may11)
    add("11", D,
        "the creeper hugs the mayor in the wool suit; nothing blew, and the mayor smiles with a happy nod",
        "two:creeper,mayor", "two_shot",
        figs={
            "mayor": fig(may11, cam11, [cr11[0], 1.1, cr11[2]]),
            "creeper": fig(cr11, cam11, [may11[0], 1.0, may11[2]]),
        },
        acts={
            "mayor": [act("nod", 53, len=14), act("expr", 53, expr="happy")],
            "creeper": [act("lift", 7, len=20), act("bounce", 53, len=10),
                        act("twitch", 0, len=16)],
        },
        raw=raws(DAY_L, ["lead:creeper"], [
                ck(0, [0.6, 1.55, 6.0], [2.2, 1.05, 1.4], 60, "linear"),
                ck("end", [0.8, 1.55, 6.2], [2.25, 1.05, 1.4], 60),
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
    # dead-end SW corner looking NE: the wolf's face is on camera as it stalks the kid backward
    # along the east house wall until the wall pins them
    add("12", N,
        "night alley: a grey wolf slips in and stalks forward; the kid backs away step by step until the wall pins them",
        "hero", "medium",
        figs={
            "hero": kfig([
                K(0, [-15.0, 0.0, 0.15], 76.8, look=[-15.85, 1.0, 0.35]),
                K(30, [-14.829, 0.0, -0.749], 71.0, look=[-15.637, 1.0, -0.47]),
                K(63, [-14.643, 0.0, -1.735], 64.4, look=[-15.404, 1.0, -1.37]),
                K(90, [-14.489, 0.0, -2.543], 59.0, look=[-15.213, 1.0, -2.108]),
                K("end", [-14.45, 0.0, -2.75], 57.5, look=[-15.164, 1.0, -2.296]),
            ]),
            "wolf": kfig([
                K(0, [-15.85, 0.0, 0.35], -165.5, look=[-15.0, 1.0, 0.15], gait="walk"),
                K(30, [-15.637, 0.0, -0.47], -165.5, look=[-14.829, 1.0, -0.749], gait="walk"),
                K(63, [-15.404, 0.0, -1.37], -165.5, look=[-14.643, 1.0, -1.735], gait="walk"),
                K(90, [-15.213, 0.0, -2.108], -165.5, look=[-14.489, 1.0, -2.543], gait="walk"),
                K("end", [-15.164, 0.0, -2.296], -165.5, look=[-14.45, 1.0, -2.75], gait="walk"),
            ]),
        },
        acts={
            "hero": [act("expr", 22, expr="worried"), act("headGrab", 64, len=24),
                     act("expr", 64, expr="shock")],
            "wolf": [act("headShake", 58, len=12),
                     act("sniff", 84, target=[-14.45, 1.0, -2.75], len=16)],
        },
        raw=raws(NIGHT_L, ["lead:hero", "backstep:hero"], [
                ck(0, [-16.35, 1.65, -3.7], [-15.789, 0.55, -0.753], 66, "linear"),
                ck(30, [-16.35, 1.6, -4.0], [-15.531, 0.55, -1.114], 68, "linear"),
                ck(63, [-16.35, 1.55, -4.3], [-15.16, 0.55, -1.546], 71, "linear"),
                ck(94, [-16.35, 1.5, -4.47], [-14.657, 0.55, -1.994], 72, "linear"),
                ck("end", [-16.35, 1.5, -4.5], [-14.611, 0.55, -2.055], 72, "linear"),
            ],
        ),
        sub_shots=[
            {"shot": "medium", "subject": "hero", "start": 0, "end": 49,
             "azimuth": -24, "elevation": 9, "fov": 66},
            {"shot": "three_quarter", "subject": "two:hero,wolf", "start": 49, "end": "end",
             "azimuth": -32, "elevation": 7, "fov": 71},
        ],
        compose={"see": [see_id("hero"), see_id("wolf")], "open": True},
    )

    # ======================================================================= 13 creeper runs
    cam13 = [-6.8, 1.65, 3.25]
    cr13 = [
        (0, [-10.2, 0.0, 2.9], 90.0),
        (16, [-13.0, 0.0, 2.75], 90.0),
        (30, [-15.25, 0.0, 1.25], 130.0),
        (37, [-15.45, 0.0, 0.55], 166.0),
        (58, [-15.5, 0.0, -0.15], 180.0),
        ("end", [-15.5, 0.0, -0.95], 180.0),
    ]
    add("13", N,
        "the creeper sprints across the night square toward the alley, arms out, heading straight for the wolf",
        "creeper", "follow_rear",
        figs={
            "creeper": kfig([K(f, p, fc, gait="run") for (f, p, fc) in cr13]),
        },
        acts={
            "creeper": [act("twitch", 58, len=12)],
        },
        raw=raws(NIGHT_L, ["lead:creeper"], [
                ck(0, [-6.8, 1.65, 3.25], [-10.4, 0.82, 2.85], 56, "linear"),
                ck(16, [-9.6, 1.55, 2.95], [-13.4, 0.78, 2.55], 56),
                ck(30, [-11.4, 1.53, 2.75], [-15.25, 0.84, 1.25], 54),
                ck(37, [-12.1, 1.51, 2.65], [-15.45, 0.86, 0.55], 54),
                ck(58, [-12.8, 1.50, 2.50], [-15.5, 0.84, -0.15], 53),
                ck("end", [-13.0, 1.50, 2.45], [-15.5, 0.80, -0.95], 52),
            ],
            blockProps=[
                arms_rows("green", "out", [(f, p, fc, False) for (f, p, fc) in cr13]),
            ],
        ),
        compose={"see": [see_id("creeper")], "open": True},
    )

    # ======================================================================= 14 hissing standoff
    cam14 = [-15.42, 1.0, 1.0]
    hero14, cr14, wolf14 = [-15.9, 0.0, -4.45], [-14.88, 0.0, -3.9], [-15.55, 0.0, -2.95]
    cf14 = VF(cr14, cam14, hero14)
    add("14", N,
        "low in the alley: the creeper stands over the crouched kid, hissing, while the wolf stalks behind it and growls",
        "hero", "medium",
        figs={
            "hero": fig(hero14, cam14, [cr14[0], 1.05, cr14[2]], facing=0.0),
            "creeper": fig(cr14, cam14, [hero14[0], 1.0, hero14[2]]),
            "wolf": fig(wolf14, cam14, [hero14[0], 0.9, hero14[2]], facing=180.0),
        },
        acts={
            "hero": [act("crouch", 0, len=999, ein=10), act("expr", 0, expr="worried"),
                     act("headGrab", 75, len=14)],
            "creeper": [act("lift", 28, len=18), act("twitch", 0, len=20)],
            "wolf": [act("sniff", 54, target=[hero14[0], 1.0, hero14[2]], len=14),
                     act("headShake", 54, len=12)],
        },
        raw=raws(NIGHT_L, ["lead:hero"], [
                ck(0, [-15.42, 1.0, 1.0], [-15.4, 0.90, -3.9], 52, "linear"),
                ck("end", [-15.4, 1.02, 1.1], [-15.38, 0.90, -3.9], 50),
            ],
            blockProps=[
                bp_arms("green", "out", cr14, cf14),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper"), see_id("wolf")]},
    )

    # ======================================================================= 15 hold it in
    cam15 = [-15.45, 1.3, 0.9]
    hero15, cr15 = [-15.46, 0.0, -4.34], [-14.98, 0.0, -4.15]
    # both hands stay on the creeper's cheeks for the whole line: side-by-side at face height.
    # The creeper face front centre sits 0.25 in from its head centre; cheeks are +-0.13 across it.
    _u15 = [cr15[0] - hero15[0], cr15[2] - hero15[2]]
    _l15 = math.hypot(*_u15)
    _u15 = [_u15[0] / _l15, _u15[1] / _l15]
    _perp15 = [_u15[1], -_u15[0]]
    _F15 = [cr15[0] - _u15[0] * 0.25, 1.34, cr15[2] - _u15[1] * 0.25]
    def _reach15(sign):
        # hero is scaled 0.75 about its feet: target T lands the fingertip at at + 0.75*(T - at)
        px, pz = _F15[0] + sign * _perp15[0] * 0.13, _F15[2] + sign * _perp15[1] * 0.13
        return [round(hero15[0] + (px - hero15[0]) / 0.75, 3),
                round(_F15[1] / 0.75, 3),
                round(hero15[2] + (pz - hero15[2]) / 0.75, 3)]
    T15_l, T15_r = _reach15(1), _reach15(-1)
    add("15", N,
        "the kid reaches up and cups the creeper's face in both hands, talking it down: hold it in, hold it in",
        "hero", "two_shot",
        figs={
            "hero": fig(hero15, cam15, [cr15[0], 1.15, cr15[2]],
                        facing=face(hero15, cr15)),
            "creeper": fig(cr15, cam15, [hero15[0], 1.0, hero15[2]],
                           facing=face(cr15, hero15)),
        },
        acts={
            "hero": [act("reach", 10, side="l", target=T15_l, len=120),
                     act("reach", 10, side="r", target=T15_r, len=120),
                     act("talk", 8, len=66, amt=0.06),
                     act("nod", 45, len=12, n=2, every=20),
                     act("expr", 0, expr="worried")],
            "creeper": [act("twitch", 0, len=20),
                        act("nod", 48, len=10, n=2, every=16)],
        },
        raw=raws(NIGHT_L, ["lead:hero"], [
                ck(0, [-15.45, 1.30, 0.9], [-15.45, 1.02, -3.9], 50, "linear"),
                ck("end", [-15.45, 1.30, 0.82], [-15.45, 1.02, -3.95], 49.5),
            ],
            blockProps=[
                bp_arms("green", "out", cr15, face(cr15, hero15)),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper")]},
    )

    # ======================================================================= 16 hug the wolf
    cam16 = [-14.35, 1.3, 1.9]
    cr16, hero16 = [-15.15, 0.0, -3.0], [-16.15, 0.0, -4.5]
    w16a = [-15.3, 0.0, -2.1]
    cf16 = VF(cr16, cam16, w16a)
    add("16", N,
        "the suited creeper lunges and hugs the wolf; the wolf yelps, wrenches free and bolts out of the alley into the square",
        "creeper", "two_shot",
        figs={
            "creeper": fig(cr16, cam16, [w16a[0], 1.0, w16a[2]]),
            "wolf": kfig([
                K(0, w16a, 180.0, look=[cr16[0], 1.0, cr16[2]]),
                K(7, [-15.45, 0.0, -2.55], 180.0, gait="run", ease="linear",
                  look=[cr16[0], 1.0, cr16[2]]),
                K(10, [-15.72, 0.0, -2.95], 143.0, gait="run", ease="linear",
                  look=[-15.0, 0.8, -3.5]),
                K(12, [-15.75, 0.0, -2.97], 24.0, gait="run", ease="linear",
                  look=[-16.1, 0.8, -1.9]),
                K(16, [-16.15, 0.0, -1.9], 22.0, gait="run", ease="linear",
                  look=[-16.6, 0.8, -0.8]),
                K(20, [-16.45, 0.0, -0.7], 12.0, gait="run", ease="linear",
                  look=[-16.7, 0.8, 0.4]),
                K(24, [-16.58, 0.0, 0.5], 8.0, gait="run", ease="linear",
                  look=[-16.7, 0.8, 1.4]),
                K(28, [-16.62, 0.0, 1.5], 6.0, gait="run", ease="linear",
                  look=[-16.5, 0.8, 2.3]),
                K("end", [-16.62, 0.0, 1.58], 6.0, gait="run", ease="linear",
                  look=[-16.5, 0.8, 2.3]),
            ]),
            "hero": fig(hero16, cam16, [cr16[0], 1.0, cr16[2]]),
        },
        acts={
            "creeper": [act("lift", 7, len=20), act("bounce", 44, len=10),
                        act("twitch", 0, len=16)],
            "wolf": [act("headShake", 11, len=8)],
            "hero": [act("nod", 44, len=14), act("expr", 34, expr="happy")],
        },
        raw=raws(NIGHT_L, ["lead:creeper", "ignore:wolf@16-53"], [
                ck(0, [-14.35, 1.30, 1.9], [-15.3, 0.95, -2.8], 58, "linear"),
                ck("end", [-14.3, 1.32, 1.95], [-15.28, 0.97, -2.82], 57),
            ],
            blockProps=[
                suit_on_bp(cr16, cf16),
                bp_arms("white", "hug", cr16, cf16),
                fuse_bp("dark", [(0, cr16, False), ("end", cr16, False)], suited=True, cf=cf16),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper"),
                         see_id("wolf", 0, 15)], "open": True},
    )

    # ======================================================================= 17 suit splits
    cam17 = [-14.3, 1.5, 1.6]
    cr17, hero17 = [-15.0, 0.0, -2.75], [-16.0, 0.0, -4.55]
    cf17 = face(cr17, hero17)
    add("17", N,
        "the creeper turns from the fleeing wolf and the wool suit splits straight down the back - seams pop, red and white scraps fly",
        "two:creeper,hero", "over_shoulder",
        figs={
            "creeper": fig(cr17, cam17, [hero17[0], 1.05, hero17[2]],
                           facing=cf17),
            "hero": fig(hero17, cam17, [cr17[0], 1.05, cr17[2]],
                        facing=face(hero17, cr17)),
        },
        acts={
            "creeper": [act("twitch", 17, len=14), act("headDrop", 33, len=8)],
            "hero": [act("headGrab", 2, len=14), act("expr", 17, expr="shock")],
        },
        raw=raws(NIGHT_L, ["lead:creeper"], [
                ck(0, [-14.3, 1.50, 1.6], [-15.95, 1.0, -4.0], 56, "linear"),
                ck("end", [-14.32, 1.50, 1.55], [-15.96, 1.0, -4.02], 55.5),
            ],
            blockProps=[
                *suit_switch_bp(cr17, cf17, 17),
                arms_rows("white", "out", [(0, cr17, cf17, True), (17, cr17, cf17, False),
                                           ("end", cr17, cf17, False)]),
                arms_rows("split", "out", [(0, cr17, cf17, True), (17, cr17, cf17, False),
                                           ("end", cr17, cf17, False)]),
                fuse_bp("dark", [(0, cr17, False), ("end", cr17, False)], suited=True, cf=cf17),
                scrap_prop(0, [-14.9, 0.95, -2.6], [-14.2, 0.2, -1.4], [40, 0, 70]),
                scrap_prop(1, [-14.85, 1.0, -2.55], [-14.5, 0.2, -1.0], [-30, 20, -55]),
                scrap_prop(2, [-14.9, 0.9, -2.65], [-13.9, 0.2, -2.0], [15, 35, 95]),
            ],
            bursts=[
                burst(17, [-14.85, 1.0, -2.5], ["#ffffff", "#c84b4b", "#55b055"], 18, 1.3, 0.11),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero")], "open": True},
    )

    # ======================================================================= 18 looked at me
    cam18 = [-15.65, 1.3, 0.7]
    hero18, cr18 = [-15.95, 0.0, -4.2], [-14.85, 0.0, -3.95]
    cf18 = VF(cr18, cam18, hero18)
    add("18", N,
        "in the split suit, the creeper looks at the kid with wide eyes; the kid looks back, worried, one hand to their head",
        "two:hero,creeper", "two_shot",
        figs={
            "hero": fig(hero18, cam18, [cr18[0], 1.0, cr18[2]]),
            "creeper": fig(cr18, cam18, [hero18[0], 1.0, hero18[2]]),
        },
        acts={
            "hero": [act("nod", 7, len=14), act("expr", 17, expr="worried"),
                     act("headGrab", 44, len=10)],
            "creeper": [act("headDrop", 17, len=14), act("lift", 44, len=10),
                        act("twitch", 0, len=20)],
        },
        raw=raws(NIGHT_L, ["lead:hero"], [
                ck(0, [-15.65, 1.30, 0.7], [-15.3, 1.0, -4.0], 52, "linear"),
                ck("end", [-15.64, 1.30, 0.68], [-15.3, 1.0, -4.0], 51.5),
            ],
            blockProps=[
                suit_split_bp(cr18, cf18),
                bp_arms("split", "out", cr18, cf18),
                fuse_bp("dark", [(0, cr18, False), ("end", cr18, False)], suited=True, cf=cf18),
            ],
        ),
        compose={"see": [see_id("hero"), see_id("creeper")]},
    )

    # ======================================================================= 19 fuse glowing
    cam19 = [-15.44, 1.35, 1.08]
    cr19, hero19 = [-15.0, 0.0, -3.85], [-15.95, 0.0, -4.35]
    cf19 = VF(cr19, cam19, hero19, max_az=30)
    glow19 = lp(cr19, cf19, 0.0, 0.98, 0.225)
    add("19", N,
        "the suit hangs open on the creeper's chest: the fuse pokes out already glowing hot orange, sparking - the kid stares in shock",
        "creeper", "medium",
        figs={
            "creeper": fig(cr19, cam19, [hero19[0], 1.05, hero19[2]]),
            "hero": fig(hero19, cam19, [cr19[0], 1.0, cr19[2]]),
        },
        acts={
            "creeper": [act("twitch", 0, len=18), act("lift", 30, len=16)],
            "hero": [act("headGrab", 30, len=14), act("expr", 30, expr="shock")],
        },
        raw=raws(NIGHT_L, ["lead:creeper"], [
                ck(0, [-15.44, 1.35, 1.08], [-15.41, 1.05, -3.85], 46, "linear"),
                ck("end", [-15.42, 1.35, 1.2], [-15.42, 1.05, -3.85], 46),
            ],
            blockProps=[
                suit_split_bp(cr19, cf19),
                bp_arms("split", "out", cr19, cf19),
                fuse_bp("dark", [(0, cr19, False), (18, cr19, True), ("end", cr19, True)],
                        suited=True, cf=cf19),
                fuse_bp("glow", [(0, cr19, True), (18, cr19, False), ("end", cr19, False)],
                        suited=True, cf=cf19),
            ],
            bursts=[
                burst(30, glow19, ["#ff8c1a", "#ffd84d", "#ffffff"], 14, 0.9, 0.08),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero"),
                         see_pt(glow19, "fuse_glow", 18, 999)]},
    )

    # ======================================================================= 20 I hugged him
    cam20 = [-15.4, 1.3, 0.6]
    cr20, hero20 = [-15.0, 0.0, -3.9], [-15.85, 0.0, -3.55]
    cf20 = VF(cr20, cam20, hero20)
    h20k = [
        (0, [-15.85, 0.0, -3.55]),
        (22, [-15.8, 0.0, -3.75]),
        (58, [-15.62, 0.0, -3.95]),
        ("end", [-15.62, 0.0, -3.95]),
    ]
    add("20", N,
        "the kid steps in and wraps both arms around the glowing, split-suited creeper; the creeper freezes, then slowly folds its arms back around them",
        "two:creeper,hero", "two_shot",
        figs={
            "creeper": fig(cr20, cam20, [hero20[0], 1.0, hero20[2]]),
            "hero": kfig([K(f, p, VF(p, cam20, cr20), look=[cr20[0], 1.0, cr20[2]], ease="linear")
                          for (f, p) in h20k]),
        },
        acts={
            "hero": [act("armsUp", 58, len=30), act("headDrop", 41, len=20)],
            "creeper": [act("lift", 58, len=26), act("twitch", 0, len=20)],
        },
        raw=raws(NIGHT_L, ["lead:hero", "allow_overlap"], [
                ck(0, [-15.4, 1.30, 0.6], [-15.4, 0.94, -3.9], 50, "linear"),
                ck("end", [-15.4, 1.30, 0.54], [-15.4, 0.94, -3.9], 49.5),
            ],
            blockProps=[
                suit_split_bp(cr20, cf20),
                bp_arms("split", "hug", cr20, cf20),
                fuse_bp("glow", [(0, cr20, False), (58, cr20, True), ("end", cr20, True)],
                        suited=True, cf=cf20),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero")]},
    )

    # ======================================================================= 21 nothing
    cam21 = [-14.7, 1.35, 1.2]
    cr21, hero21 = [-15.0, 0.0, -3.9], [-15.62, 0.0, -3.95]
    cf21 = 90.1
    add("21", N,
        "held beat: they stay locked in the hug - nothing. Nobody moves. No boom.",
        "two:creeper,hero", "medium",
        figs={
            "creeper": fig(cr21, cam21, [hero21[0], 1.05, hero21[2]],
                           facing=cf21),
            "hero": fig(hero21, cam21, [cr21[0], 1.05, cr21[2]],
                        facing=-85.4),
        },
        acts={
            "creeper": [act("twitch", 0, len=10)],
            "hero": [act("armsUp", 0, len=15), act("headDrop", 0, len=8)],
        },
        raw=raws(NIGHT_L, ["lead:hero", "held_beat", "allow_overlap"], [
                ck(0, [-14.7, 1.35, 1.2], [-15.35, 1.05, -3.9], 48, "linear"),
                ck("end", [-14.7, 1.35, 1.2], [-15.35, 1.05, -3.9], 48, "linear"),
            ],
            blockProps=[
                suit_split_bp(cr21, cf21),
                bp_arms("split", "hug", cr21, cf21),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero")]},
    )

    # ======================================================================= 22 held on
    cam22 = [-16.1, 1.35, 1.1]
    cr22, hero22 = [-15.0, 0.0, -3.9], [-15.62, 0.0, -3.95]
    cf22 = VF(cr22, cam22, hero22)
    add("22", N,
        "the kid relaxes in the hug, smiling and nodding - the creeper didn't blow, it just held on",
        "two:creeper,hero", "two_shot",
        figs={
            "creeper": fig(cr22, cam22, [hero22[0], 1.05, hero22[2]]),
            "hero": fig(hero22, cam22, [cr22[0], 1.05, cr22[2]]),
        },
        acts={
            "creeper": [act("lift", 34, len=14)],
            "hero": [act("armsUp", 0, len=49), act("nod", 29, len=12),
                     act("expr", 29, expr="happy")],
        },
        raw=raws(NIGHT_L, ["lead:hero", "allow_overlap"], [
                ck(0, [-16.1, 1.35, 1.1], [-15.45, 1.05, -3.9], 46, "linear"),
                ck("end", [-16.08, 1.35, 1.06], [-15.45, 1.05, -3.9], 45.5),
            ],
            blockProps=[
                suit_split_bp(cr22, cf22),
                bp_arms("split", "hug", cr22, cf22),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("hero")]},
    )

    # ======================================================================= 23 big wool coat
    cam23 = [-0.1, 2.15, 9.2]
    cr23 = [-1.7, 0.0, 0.2]
    cf23 = VF(cr23, cam23, "cam")
    dad23, hero23 = [-0.7, 0.0, -0.4], [-2.6, 0.0, 1.2]
    may23, go23, na23 = [0.1, 0.0, 0.8], [0.8, 0.0, 0.0], [-2.9, 0.0, -0.3]
    add("23", N,
        "the whole square turns out under the stars: the creeper stands proud in a big patched white wool coat with red trim, the kid, dad and neighbours cheering around it",
        "creeper", "establishing",
        figs={
            "creeper": fig(cr23, cam23, cam23, facing=cf23),
            "hero": fig(hero23, cam23, [cr23[0], 1.15, cr23[2]]),
            "dad": fig(dad23, cam23, [cr23[0], 1.15, cr23[2]]),
            "mayor": fig(may23, cam23, [cr23[0], 1.15, cr23[2]]),
            "golem": fig(go23, cam23, [cr23[0], 1.15, cr23[2]]),
            "neighbor-a": fig(na23, cam23, [cr23[0], 1.15, cr23[2]]),
        },
        acts={
            "creeper": [act("bounce", 72, len=24)],
            "hero": [act("wave", 7, side="l", len=18), act("expr", 7, expr="happy")],
            "dad": [act("armsUp", 7, len=22)],
            "mayor": [act("wave", 43, len=18), act("expr", 43, expr="happy")],
            "golem": [act("nod", 62, len=16)],
            "neighbor-a": [act("bounce", 67, len=12)],
        },
        props=[held("lantern", "dad", "lantern-dad")],
        raw=raws(NIGHT_L, ["lead:creeper"], [
                ck(0, [-0.1, 2.15, 9.2], [-1.1, 1.35, -0.8], 72, "linear"),
                ck("end", [-0.05, 2.1, 8.9], [-1.1, 1.35, -0.8], 70),
            ],
            blockProps=[
                big_coat_bp(cr23, cf23),
                bp_arms("coat", "down", cr23, cf23),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("dad"), see_id("hero")], "open": True},
    )

    # ======================================================================= 24 mannequin
    cam24 = [-3.2, 1.52, 3.5]
    cr24 = [-5.5, 0.0, -2.55]
    cf24 = VF(cr24, cam24, "cam")
    dad24, hero24 = [-4.65, 0.0, -1.95], [-4.15, 0.0, -1.95]
    man24 = [-6.55, 0.0, -2.7]
    add("24", DA,
        "dawn on the tailor's porch: dad gestures proudly at the creeper standing beside the tailor's mannequin in the big coat; the kid gives a thumbs up - best mannequin in town",
        "two:dad,creeper", "medium",
        figs={
            "creeper": fig(cr24, cam24, cam24, facing=cf24),
            "dad": fig(dad24, cam24, [cr24[0], 1.15, cr24[2]]),
            "hero": fig(hero24, cam24, [cr24[0], 1.15, cr24[2]]),
        },
        acts={
            "creeper": [act("twitch", 49, len=12)],
            "dad": [act("nod", 22, len=16), act("palms", 49, len=18)],
            "hero": [act("thumbsUp", 43, len=14), act("expr", 67, expr="happy")],
        },
        raw=raws(DAWN_L, ["lead:creeper"], [
                ck(0, [-3.2, 1.52, 3.5], [-5.15, 1.0, -2.65], 55, "linear"),
                ck("end", [-3.25, 1.50, 3.38], [-5.15, 1.0, -2.65], 55.5),
            ],
            blockProps=[
                big_coat_bp(cr24, cf24),
                bp_arms("coat", "down", cr24, cf24),
                mannequin_bp(),
            ],
        ),
        compose={"see": [see_id("creeper"), see_id("dad"), see_id("hero"),
                         see_pt([-6.55, 1.1, -2.7], "mannequin")]},
    )

    # ======================================================================= 25 hugs carefully
    cam25 = [1.9, 1.9, 5.85]
    cr25, na25 = [-1.95, 0.0, 1.0], [-2.42, 0.0, 1.35]
    cf25 = VF(cr25, cam25, na25)
    may25, hero25 = [-0.55, 0.0, 0.95], [-0.35, 0.0, 1.82]
    add("25", DA,
        "morning in the square: the creeper in its big coat bends carefully into a gentle hug with a neighbour; the mayor and the kid beam and wave",
        "two:creeper,neighbor-a", "two_shot",
        figs={
            "creeper": fig(cr25, cam25, [na25[0], 1.2, na25[2]]),
            "neighbor-a": fig(na25, cam25, [cr25[0], 1.2, cr25[2]]),
            "mayor": fig(may25, cam25, [cr25[0], 1.2, cr25[2]]),
            "hero": fig(hero25, cam25, [cr25[0], 1.2, cr25[2]]),
        },
        acts={
            "creeper": [act("lift", 12, len=22), act("twitch", 0, len=20)],
            "neighbor-a": [act("armsUp", 12, len=45), act("expr", 12, expr="happy")],
            "mayor": [act("bounce", 36, len=10), act("expr", 36, expr="happy")],
            "hero": [act("wave", 36, side="l", len=16), act("expr", 36, expr="happy")],
        },
        raw=raws(DAWN_L, ["lead:creeper"], [
                ck(0, [1.9, 1.9, 5.85], [-1.2, 1.25, 0.75], 62, "linear"),
                ck("end", [1.84, 1.88, 5.76], [-1.19, 1.18, 0.75], 61),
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
    cam26 = [0.15, 1.9, 8.6]
    cr26 = [-1.35, 0.0, 0.95]
    cf26 = VF(cr26, cam26, "cam")
    hero26, dad26 = [-0.65, 0.0, 1.0], [-1.98, 0.0, 0.5]
    may26, go26 = [-1.2, 0.0, 0.0], [-2.95, 0.0, -0.55]
    na26, nb26 = [-2.72, 0.0, 1.45], [0.28, 0.0, 0.9]
    add("26", DA,
        "dawn, wide: the creeper in the big wool coat hugs the tailor kid while the whole town - dad, mayor, golem, neighbours - crowds in to hug it back",
        "two:creeper,hero", "establishing",
        figs={
            "creeper": fig(cr26, cam26, cam26, facing=cf26),
            "hero": fig(hero26, cam26, [cr26[0], 1.15, cr26[2]]),
            "dad": fig(dad26, cam26, [cr26[0], 1.15, cr26[2]]),
            "mayor": fig(may26, cam26, [cr26[0], 1.15, cr26[2]]),
            "golem": fig(go26, cam26, [cr26[0], 1.3, cr26[2]]),
            "neighbor-a": fig(na26, cam26, [cr26[0], 1.15, cr26[2]]),
            "neighbor-b": fig(nb26, cam26, [cr26[0], 1.15, cr26[2]]),
        },
        acts={
            "creeper": [act("bounce", 22, len=24), act("twitch", 0, len=16)],
            "hero": [act("wave", 17, side="l", len=20), act("expr", 33, expr="happy")],
            "dad": [act("armsUp", 7, len=20)],
            "mayor": [act("wave", 22, len=18), act("expr", 22, expr="happy")],
            "golem": [act("nod", 17, len=16)],
            "neighbor-a": [act("bounce", 22, len=12)],
            "neighbor-b": [act("bounce", 22, len=12)],
        },
        raw=raws(DAWN_L, ["lead:creeper"], [
                ck(0, [0.15, 1.90, 8.6], [-1.05, 1.25, 0.45], 60, "linear"),
                ck("end", [0.12, 1.90, 8.5], [-1.05, 1.18, 0.45], 59.5),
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
