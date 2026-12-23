#!/usr/bin/env python3
"""Handcrafted 23-shot choreography for `the-witchs-worst-apprentice`.

  witch-lab   01-07  the leaving, the rule, the fire dying, the wrong herbs
  witch-night 08-17  the smoke climbs the shelves, the creature, the chase, the moonflowers
  witch-dawn  18-23  the broken pot, the witch lands, the garden grows back

The witch is the real vanilla witch mob (cast entry {"mob": "witch"}), so she reads as a
witch on screen without a custom skin. The kid is the eleventh apprentice. The green
smoke is a box-prop that walks from the pot to the garden on its own.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402
from prefabs import build_cast  # noqa: E402

SLUG = PROJ.name
S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))
SP = S["witch-lab"]

CAST = build_cast({
    "hero": "itt_kid",
    "witch": {"mob": "witch", "h": 1.95},
    "cat": "cat_black",
})

LAB, NI, DA = "witch-lab", "witch-night", "witch-dawn"
ALL_SETS = [LAB, NI, DA]

DUSK_L = {"hemi": 1.7, "hemiSky": "#ffe0b8", "hemiGround": "#54402e", "sunI": 1.2,
          "sun": "#ffb070", "sky": "#e9824f", "fog": "#e8a477", "fogNear": 26, "fogFar": 96, "blockLight": 15}
NIGHT_L = {"hemi": 1.15, "hemiSky": "#96a8d8", "hemiGround": "#222c44", "sunI": 0.38,
           "sun": "#c8d4ff", "sky": "#0b1224", "fog": "#15203a", "fogNear": 17, "fogFar": 62, "blockLight": 14}
DAWN_L = {"hemi": 1.85, "hemiSky": "#fff0cc", "hemiGround": "#6b5a44", "sunI": 1.6,
          "sun": "#ffd08a", "sky": "#ffd39c", "fog": "#f6ddc2", "fogNear": 24, "fogFar": 94, "blockLight": 15}


def at3(at):
    return [round(float(v), 3) for v in at]


def VF(actor, cam, target, max_az=85.0):
    th_cam = math.degrees(math.atan2(cam[0] - actor[0], cam[2] - actor[2]))
    if target == "cam":
        return round(((-th_cam) + 180) % 360 - 180, 1)
    th_look = math.degrees(math.atan2(target[0] - actor[0], target[2] - actor[2]))
    delta = (th_look - th_cam + 180.0) % 360.0 - 180.0
    az = max(-max_az, min(max_az, -delta))
    facing = -th_cam + az
    return round((facing + 180.0) % 360.0 - 180.0, 1)


def K(f, at, facing=None, look=None, hidden=None):
    d = {"f": f, "at": at3(at)}
    if facing is not None:
        d["facing"] = round(float(facing), 1)
    if look is not None:
        d["look"] = look
    if hidden is not None:
        d["hidden"] = bool(hidden)
    return d


def CK(f, pos, look, fov, ease="inOut"):
    return {"f": f, "pos": at3(pos), "look": at3(look), "fov": float(fov), "ease": ease}


def azel(subj, h, facing, cam):
    cx, cz = float(subj[0]), float(subj[2])
    cy = float(subj[1]) + float(h) * 0.5
    th = math.degrees(math.atan2(float(cam[0]) - cx, float(cam[2]) - cz))
    az = (th + float(facing) + 180.0) % 360.0 - 180.0
    el = math.degrees(math.atan2(float(cam[1]) - cy, max(0.05, math.hypot(float(cam[0]) - cx, float(cam[2]) - cz))))
    return round(az, 1), round(el, 1)


def CAM(keys, subj, h, facing, min_d=4.0, hr=0.20):
    az0, el0 = azel(subj, h, facing, keys[0]["pos"])
    az1, el1 = azel(subj, h, facing, keys[-1]["pos"])
    meta = dict(fov=keys[0]["fov"], fov_to=keys[-1]["fov"], azimuth=az0, azimuth_to=az1,
                elevation=el0, elevation_to=el1, min_d=min_d, headroom=hr)
    return meta, [dict(k) for k in keys]


def F(at, facing, look=None, keys=None, **kw):
    d = {"at": at3(at), "facing": round(float(facing), 1)}
    if look is not None:
        d["look"] = look
    if keys:
        d["keys"] = keys
    d.update(kw)
    return d


def A(kind, f, **kw):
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


def prop(boxes, keys, tags=None, shadow=True, rots=None):
    """A free-standing box prop.

    `keys` is [(frame, pos, hidden?)]; `rots` optionally maps a frame key to a
    [pitch, yaw, roll] rotation, so a prop can be tipped over on screen.
    """
    rots = rots or {}
    path = []
    for i, item in enumerate(keys):
        fr, pt = item[0], item[1]
        hid = bool(item[2]) if len(item) > 2 else False
        d = {"f": fr, "at": at3(pt), "facing": 0.0, "hidden": hid}
        if fr in rots:
            d["rot"] = [float(v) for v in rots[fr]]
            d["facing"] = float(rots[fr][1])
        if i:
            d["ease"] = "inOut"
        path.append(d)
    return {"path": path, "boxes": boxes, "shadow": bool(shadow), "tags": list(tags or [])}


def held(item, who, pid=None):
    return {"id": pid or f"{item}-{who}", "item": item, "heldBy": who}


def bursts(f, at, colors, n=12, speed=1.0, size=0.12):
    return {"f": f, "at": at3(at), "colors": list(colors), "n": int(n), "speed": float(speed), "size": float(size)}


POT = SP["pot"]
POT_FRONT = SP["pot_front"]

# the green smoke creature: a stack of soft green boxes with two pale eyes
SMOKE_BOXES = [bx([0.70, 0.70, 0.62], [0, 0.35, 0], color="#4ea87a"),
               bx([0.52, 0.44, 0.46], [0, 0.92, 0], color="#5fbf8c"),
               bx([0.40, 0.34, 0.36], [0, 1.34, 0], color="#7ad6a4"),
               bx([0.12, 0.10, 0.08], [-0.11, 1.40, 0.19], color="#f2ffe8"),
               bx([0.12, 0.10, 0.08], [0.11, 1.40, 0.19], color="#f2ffe8")]
POT_BOXES = [bx([0.86, 0.62, 0.86], [0, 0, 0], color="#4a4a52"),
             bx([0.96, 0.10, 0.96], [0, 0.62, 0], color="#3a3a42"),
             bx([0.66, 0.08, 0.66], [0, 0.70, 0], color="#79d4a0")]
SPOON_BOXES = [bx([0.07, 1.70, 0.07], [0, 0, 0], color="#7a5630"),
               bx([0.30, 0.14, 0.26], [0, 1.70, 0], color="#9aa4b0")]
BROOM_BOXES = [bx([0.08, 1.70, 0.08], [0, 0, 0], color="#8a6234"),
               bx([0.46, 0.34, 0.10], [0, 0.06, 0], color="#c9a45c"),
               bx([0.40, 0.10, 0.08], [0, 0.30, 0], color="#b08c46")]
HERB_BOXES = [bx([0.26, 0.20, 0.26], [0, 0, 0], color="#3f8f52"),
              bx([0.10, 0.22, 0.10], [0, 0.18, 0], color="#2f7040")]
# the witch's best chair: seat, back, four legs (knocked flat in shot 14)
CHAIR_BOXES = [bx([0.46, 0.08, 0.46], [0, 0.40, 0], color="#6b4a2a"),
               bx([0.46, 0.50, 0.07], [0, 0.66, -0.20], color="#5c3f24"),
               bx([0.06, 0.40, 0.06], [-0.19, 0.20, -0.19], color="#4f3520"),
               bx([0.06, 0.40, 0.06], [0.19, 0.20, -0.19], color="#4f3520"),
               bx([0.06, 0.40, 0.06], [-0.19, 0.20, 0.19], color="#4f3520"),
               bx([0.06, 0.40, 0.06], [0.19, 0.20, 0.19], color="#4f3520")]
# a fistful of moonflower stems: three pale heads on green stalks (shot 17)
STEM_BOXES = [bx([0.05, 0.34, 0.05], [0, 0, 0], color="#3f8f52"),
              bx([0.05, 0.30, 0.05], [0.09, 0.02, 0.04], color="#2f7040"),
              bx([0.05, 0.26, 0.05], [-0.08, 0.03, -0.05], color="#357a46"),
              bx([0.16, 0.16, 0.16], [0, 0.38, 0], color="#f3f0e2"),
              bx([0.13, 0.13, 0.13], [0.09, 0.34, 0.04], color="#e8e4d4"),
              bx([0.12, 0.12, 0.12], [-0.08, 0.31, -0.05], color="#f3f0e2")]
# the moonflower patch itself: a cluster of pale blooms the creature eats (shot 15)
MOONFLOWER_BOXES = [bx([0.20, 0.20, 0.20], [0, 0.30, 0], color="#f3f0e2"),
                    bx([0.18, 0.18, 0.18], [0.34, 0.26, 0.12], color="#e8e4d4"),
                    bx([0.16, 0.16, 0.16], [-0.30, 0.24, 0.10], color="#f3f0e2"),
                    bx([0.18, 0.18, 0.18], [0.10, 0.26, -0.30], color="#eee9d8"),
                    bx([0.05, 0.26, 0.05], [0, 0, 0], color="#3f8f52"),
                    bx([0.05, 0.22, 0.05], [0.34, 0, 0.12], color="#2f7040"),
                    bx([0.05, 0.22, 0.05], [-0.30, 0, 0.10], color="#357a46"),
                    bx([0.05, 0.22, 0.05], [0.10, 0, -0.30], color="#2f7040")]


def shot(sid, set_name, *, card, subject, shot="medium", figs, acts=None, props=None,
         raw=None, actions=None, cam=None, rcam=None, sub_shots=None, shake=None):
    raw = dict(raw or {})
    if rcam is not None:
        raw["cam"] = rcam
    f.shot(sid, set_name=set_name, scene=True, card=card, subject=subject, shot=shot,
           figs=figs, acts=acts, props=props, raw=raw, actions=actions, cam=cam, fit=None,
           sub_shots=sub_shots, shake=shake)


def build(proj_dir: Path) -> None:
    global f
    f = Film(SLUG, CAST, default_set=LAB, sets=ALL_SETS)

    # ============================================================ PART 1 - THE RULE
    # 01 HOOK - the witch hires one apprentice a year, and has never kept one.
    h = [-11.4, 0.0, 1.2]
    # she stands close enough to share a frame with him (the old marks were 4.7 m apart and
    # no lens could hold both), on free floor at (-9.90, 1.80). Her earlier marks put the
    # cauldron's stacked cap (cell -10,1,2) on the lens->head line, which hid her head.
    w = [-9.8, 0.0, 1.5]
    cams = [CK(0, [-11.8, 1.6, 6.4], [-10.6, 1.1, 1.35], 56),
            CK("@never", [-11.7, 1.58, 6.2], [-10.6, 1.1, 1.3], 54)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], w), min_d=4.6, hr=0.18)
    shot("01", LAB, card="HOOK: one apprentice a year, and she has never kept one",
         subject="two:hero,witch", shot="three_quarter",
         figs={"hero": F(h, VF(h, cams[0]["pos"], w), look=w),
               "witch": F(w, VF(w, cams[0]["pos"], h), look=h)},
         acts={"hero": [A("point", "@one", target=w, len=22), A("expr", "@never", expr="worried")],
               "witch": [A("cast", "@year", target=h, len=24)]},
         raw={"light": DUSK_L, "tags": ["lead:hero"], "worldMarks": [
             {"at": [-10.2, 2.6, 1.4], "text": "XI", "color": "#c084fc", "scale": 1.2, "from": 4}]},
                  sub_shots=[{"shot": "three_quarter", "subject": "two:hero,witch", "start": 0, "end": "@never",
                   "azimuth": -6, "elevation": 4, "fov": 54},
                  {"shot": "medium", "subject": "two:hero,witch", "move": "cut", "start": "@never", "end": "end",
                   "azimuth": 8, "elevation": 3, "fov": 52}],
         cam=cam, rcam=rcam)

    # 02 - my job was to stir the pot and not look away.
    h = [-8.9, 0.0, 3.5]
    w = [-10.55, 0.0, 3.6]
    cams = [CK(0, [-9.5, 1.55, 8.8], [-9.5, 1.12, 2.8], 62),
            CK("end", [-9.6, 1.5, 8.25], [-9.58, 1.12, 2.8], 60)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], POT), min_d=3.6, hr=0.18)
    shot("02", LAB, card="Stir the pot, and do not look away",
         subject="hero", shot="two_shot",
         figs={"hero": F(h, VF(h, cams[0]["pos"], POT), look=POT),
               "witch": F(w, VF(w, cams[0]["pos"], POT), look=POT)},
         acts={"hero": [A("potion", "@stir", target=POT, len=30), A("lift", "@stir", item="wheat", len=20)],
               "witch": [A("point", "@pot", target=POT, len=20)]},
         raw={"light": DUSK_L, "tags": ["lead:hero"],
              "blockProps": [prop(POT_BOXES, [(0, [POT[0], 1.0, POT[2]])], ["pot"]),
                             prop(SPOON_BOXES, [(0, [POT[0] + 0.32, 1.0, POT[2] - 0.1]),
                                                ("end", [POT[0] + 0.30, 1.02, POT[2] + 0.06])], ["spoon"])]},
                  sub_shots=[{"shot": "two_shot", "subject": "hero", "start": 0, "end": "@stir",
                   "azimuth": -5, "elevation": 4, "fov": 52},
                  {"shot": "closeup", "subject": "hero", "move": "cut", "start": "@stir", "end": "end",
                   "azimuth": 12, "elevation": 2, "fov": 42}],
         cam=cam, rcam=rcam)

    # 03 - green smoke, boiling until moonrise.
    h = [-10.6, 0.0, 4.0]
    cams = [CK(0, [-8.6, 1.9, 7.6], [-10.55, 1.15, 3.3], 60),
            CK("end", [-9.0, 1.8, 6.8], [-10.55, 1.2, 3.3], 56)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], POT), min_d=4.0, hr=0.18)
    shot("03", LAB, card="Green smoke, and it has to boil until moonrise",
         subject={"targets": ["hero"], "at": POT, "pad": 1.2}, shot="medium",
         figs={"hero": F(h, VF(h, cams[0]["pos"], POT), look=POT)},
         # "moonrise" is spoken a beat past this shot's window, so the look-up rides
         # on "boil" - the last word the viewer actually hears over this frame
         acts={"hero": [A("lookUp", "@boil", len=20), A("sigh", "@smoke", len=18)]},
         raw={"light": DUSK_L, "tags": ["lead:hero"],
              "blockProps": [prop(POT_BOXES, [(0, [POT[0], 1.0, POT[2]])], ["pot"])],
              "bursts": [bursts("@smoke", [POT[0], 1.9, POT[2]], ["#4ea87a", "#7ad6a4", "#a7e8c0"], 18, 0.7, 0.13)]},
                  sub_shots=[{"shot": "medium", "subject": "hero", "start": 0, "end": "@smoke",
                   "azimuth": -6, "elevation": 5, "fov": 54},
                  {"shot": "closeup", "subject": "hero", "move": "cut", "start": "@smoke", "end": "end",
                   "azimuth": 14, "elevation": 3, "fov": 44}],
         cam=cam, rcam=rcam)

    # 04 - the one rule: never let the fire go out.
    h = [-9.0, 0.0, 3.4]
    # foreground shoulder, but off the lens->hero axis so she does not hide him
    w = [-7.6, 0.0, 4.0]
    cams = [CK(0, [-5.4, 1.55, 7.0], [-9.0, 1.15, 2.6], 56),
            CK("end", [-5.6, 1.5, 6.2], [-9.0, 1.15, 2.6], 52)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], w), min_d=3.8, hr=0.18)
    shot("04", LAB, card="The rule: never let the fire go out",
         subject="two:hero,witch", shot="over_shoulder",
         figs={"hero": F(h, VF(h, cams[0]["pos"], w), look=w),
               "witch": F(w, VF(w, cams[0]["pos"], h), look=h)},
         acts={"witch": [A("point", "@fire", target=[POT[0], 0.2, POT[2]], len=26)],
               "hero": [A("nod", "@never", len=16), A("fist", "@out", len=18)]},
         raw={"light": DUSK_L, "tags": ["lead:hero"],
              "blockProps": [prop(POT_BOXES, [(0, [POT[0], 1.0, POT[2]])], ["pot"])]},
         cam=cam, rcam=rcam)

    # 05 - then she took the good broom and flew off over the roofs.
    h = [-4.6, 0.0, 7.4]
    w = [-1.0, 0.0, 6.0]
    cams = [CK(0, [-5.0, 3.2, 15.5], [-3.0, 1.02, 7.1], 64),
            CK("@broom", [-5.0, 3.2, 15.5], [-2.5, 3.82, 5.6], 64),
            CK("end", [-5.0, 3.2, 15.5], [-2.5, 3.82, 5.6], 64)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], w), min_d=4.4, hr=0.20)
    shot("05", LAB, card="She takes the good broom and flies off over the roofs",
         subject="hero", shot="low_angle",
         figs={"hero": F([-4.6, 0.0, 8.2], VF([-4.6, 0.0, 8.2], cams[0]["pos"], w), look=w),
               # she faces the way she flies: the facing is re-derived off the flight line
               # once the broom lifts, so the gate does not read her as flying backwards
               # she faces the way she flies: every key sits on one departure line so the
               # gate never reads her as flying backwards
               "witch": F([-5.0, 0.0, 6.6], VF([-5.0, 0.0, 6.6], cams[0]["pos"], [-0.5, 4.0, 2.0]),
                          look=[-0.5, 4.0, 2.0],
                          keys=[K(0, w), K("@broom", [w[0] + 0.1, 1.5, w[2] - 0.8]),
                                K("end", [w[0] + 0.3, 5.4, w[2] - 3.6])])},
         acts={"hero": [A("wave", "@broom", side="r", len=22), A("expr", "@roofs", expr="worried")]},
         # she is riding the broom off the ground, so the whole shot is a flight
         raw={"light": DUSK_L, "tags": ["lead:hero", "airborne:witch@0-999"],
              "blockProps": [prop(BROOM_BOXES, [(0, [w[0], 1.4, w[2] + 0.3]),
                                               ("@broom", [w[0] + 0.1, 1.7, w[2] - 0.9]),
                                               ("end", [w[0] + 0.3, 5.6, w[2] - 3.5])], ["broom"])]},
         cam=cam, rcam=rcam)

    # 06 - the fire went out. Of course it went out.
    h = [-8.6, 0.0, 3.4]
    cams = [CK(0, [-7.0, 1.35, 6.2], [-9.8, 1.0, 2.4], 54),
            CK("end", [-7.4, 1.3, 5.6], [-9.8, 1.0, 2.4], 50)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], POT), min_d=3.4, hr=0.18)
    shot("06", LAB, card="The fire went out. Of course it went out",
         subject="hero", shot="closeup",
         figs={"hero": F(h, VF(h, cams[0]["pos"], POT), look=POT)},
         acts={"hero": [A("crouch", "@out", len=22), A("headDrop", "@course", len=20),
                        A("expr", "@out", expr="sad")]},
         raw={"light": DUSK_L, "tags": ["lead:hero"],
              "blockProps": [prop(POT_BOXES, [(0, [POT[0], 1.0, POT[2]])], ["pot"])],
              "bursts": [bursts("@out", [POT[0], 1.1, POT[2]], ["#6b7280", "#9ca3af"], 12, 0.5, 0.10)]},
         cam=cam, rcam=rcam)

    # 07 - I ran to the garden and came back with the wrong herbs.
    h = [3.4, 0.0, 7.2]
    cams = [CK(0, [-0.8, 1.6, 9.2], [4.2, 1.1, 6.8], 56),
            CK("end", [-0.8, 1.6, 9.2], [4.2, 1.1, 6.8], 56)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [9.0, 0.0, 2.0]), min_d=3.8, hr=0.18)
    shot("07", LAB, card="I grabbed the wrong herbs out of the garden",
         subject="hero", shot="follow_rear",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [9.0, 0.0, 2.0]), look=[9.0, 0.0, 2.0],
                 keys=[K(0, h), K("@garden", [4.6, 0.0, 6.8]), K("end", [4.8, 0.0, 6.6])])},
         acts={"hero": [A("mine", "@garden", len=24), A("lift", "@wrong", item="wheat", len=18),
                        A("lookHands", "@wrong", len=20)]},
         raw={"light": DUSK_L, "tags": ["lead:hero"],
              "props": [held("wheat", "hero", "herbs")],
              # the fistful of green he actually comes back with: yanked out of the bed
              # at @garden, then riding in his hand through the lookdown at @wrong
              "blockProps": [prop(HERB_BOXES, [(0, [4.60, 0.10, 6.80], True),
                                               ("@garden", [4.60, 0.16, 6.78], True),
                                               ("@wrong", [4.72, 1.02, 6.66]),
                                               ("end", [4.78, 1.04, 6.62])], ["herbs"])]},
         cam=cam, rcam=rcam)

    # ============================================================ PART 2 - THE SMOKE
    # 08 - the pot started spitting.
    h = [-9.4, 0.0, 4.2]
    cams = [CK(0, [-7.4, 1.6, 7.0], [-10.0, 1.3, 2.2], 58),
            CK("end", [-7.8, 1.5, 6.4], [-10.0, 1.35, 2.2], 54)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], POT), min_d=3.6, hr=0.18)
    shot("08", NI, card="The pot starts spitting green smoke at the shelves",
         subject="hero", shot="medium",
         figs={"hero": F(h, VF(h, cams[0]["pos"], POT), look=POT)},
         acts={"hero": [A("backWalk", "@spitting", len=22), A("armsUp", "@spitting", len=20)],
               "cat": [A("panicJump", "@spitting", len=16)]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "blockProps": [prop(POT_BOXES, [(0, [POT[0], 1.0, POT[2]])], ["pot"]),
                             prop(SMOKE_BOXES, [(0, [POT[0], 1.1, POT[2]], True),
                                                ("@spitting", [POT[0], 1.5, POT[2]]),
                                                ("end", [-10.4, 2.3, 0.4])], ["smoke"])],
              "bursts": [bursts("@spitting", [POT[0], 2.0, POT[2]], ["#4ea87a", "#7ad6a4", "#b9f0cd"], 24, 1.0, 0.14)]},
         shake=[{"f": "@spitting", "amp": 0.14, "len": 10}],
         cam=cam, rcam=rcam)

    # 09 - the books were screaming, the cat had opinions.
    h = [-12.6, 0.0, -1.8]
    cams = [CK(0, [-12.8, 1.5, 3.2], [-13.6, 1.5, -3.6], 56),
            CK("end", [-12.4, 1.45, 2.6], [-13.6, 1.5, -3.6], 52)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [-13.6, 1.6, -3.6]), min_d=3.4, hr=0.18)
    shot("09", NI, card="The shelves come alive and the cat has opinions",
         subject="hero", shot="over_shoulder",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [-13.6, 1.6, -3.6]), look=[-13.6, 1.6, -3.6]),
               "cat": F([-13.0, 0.0, 0.4], VF([-13.0, 0.0, 0.4], cams[0]["pos"], [-13.6, 1.6, -3.6]),
                        look=[-13.6, 1.6, -3.6])},
         acts={"hero": [A("headGrab", "@screaming", len=22), A("fallBack", "@opinions", len=18)],
               "cat": [A("panicJump", "@opinions", len=14)]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              # the shelf does not just sit there: books stand on it until the word
              # "screaming", then they are knocked clean off and land on the floor
              # before "opinions", so the line has a subject you can watch break
              "blockProps": [prop(SMOKE_BOXES, [(0, [-13.4, 1.4, -1.6]), ("end", [-13.6, 2.2, -3.6])], ["smoke"]),
                             prop([bx([0.30, 0.42, 0.34], [0, 0, 0], color="#7a3b2e"),
                                   bx([0.06, 0.34, 0.30], [0.16, 0.02, 0], color="#d9c6a4")],
                                  [(0, [-14.4, 3.0, -3.9]),
                                   ("@screaming", [-14.2, 2.5, -3.2]),
                                   ("@opinions", [-14.0, 0.16, -2.2])], ["books"]),
                             prop([bx([0.26, 0.38, 0.30], [0, 0, 0], color="#33566e"),
                                   bx([0.06, 0.30, 0.26], [-0.14, 0.02, 0], color="#cbbd9a")],
                                  [(0, [-13.2, 3.0, -3.9]),
                                   ("@screaming", [-13.0, 2.6, -3.0]),
                                   ("@opinions", [-12.6, 0.14, -1.9])], ["books"]),
                             prop([bx([0.30, 0.44, 0.32], [0, 0, 0], color="#4a5c2e"),
                                   bx([0.06, 0.36, 0.28], [0.16, 0.02, 0], color="#d9c6a4")],
                                  [(0, [-12.0, 3.0, -3.9]),
                                   ("@screaming", [-11.8, 2.45, -3.3]),
                                   ("@opinions", [-11.4, 0.16, -2.4])], ["books"]),
                             prop([bx([0.24, 0.36, 0.30], [0, 0, 0], color="#6b2f45"),
                                   bx([0.06, 0.28, 0.26], [-0.13, 0.02, 0], color="#e0d3ae")],
                                  [(0, [-10.8, 3.0, -3.9]),
                                   ("@screaming", [-10.7, 2.55, -3.1]),
                                   ("@opinions", [-10.3, 0.14, -2.1])], ["books"])]},
         cam=cam, rcam=rcam)

    # 10 - I tried to stir it calm. It stirred me back.
    h = [-10.2, 0.0, 3.8]
    cams = [CK(0, [-8.0, 1.5, 6.6], [-10.2, 1.1, 3.2], 56),
            CK("end", [-8.4, 1.45, 6.0], [-10.2, 1.15, 3.2], 52)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], POT), min_d=3.4, hr=0.18)
    shot("10", NI, card="I try to stir it calm and it stirs me back",
         subject="hero", shot="medium",
         figs={"hero": F(h, VF(h, cams[0]["pos"], POT), look=POT)},
         acts={"hero": [A("potion", "@calm", target=POT, len=26), A("fallBack", "@back", len=20)]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "blockProps": [prop(POT_BOXES, [(0, [POT[0], 1.0, POT[2]])], ["pot"]),
                             prop(SPOON_BOXES, [(0, [POT[0] + 0.3, 1.0, POT[2]]),
                                                ("@back", [POT[0] - 0.4, 1.6, POT[2] + 1.0])], ["spoon"])]},
         cam=cam, rcam=rcam)

    # 11 - every jar on the wall popped at once.
    h = [-12.0, 0.0, -0.6]
    cams = [CK(0, [-12.4, 1.6, 4.4], [-11.6, 1.4, -3.0], 66),
            CK("end", [-12.2, 1.55, 4.0], [-11.6, 1.45, -3.0], 62)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [-13.4, 2.0, -3.0]), min_d=3.6, hr=0.20)
    shot("11", NI, card="Every jar on the wall pops at once",
         subject="hero", shot="wide",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [-13.4, 2.0, -3.0]), look=[-13.4, 2.0, -3.0]),
               "cat": F([-11.1, 0.0, -1.0], VF([-11.1, 0.0, -1.0], cams[0]["pos"], [-13.4, 2.0, -3.0]),
                        look=[-13.4, 2.0, -3.0])},
         acts={"hero": [A("headGrab", "@popped", len=24), A("crouch", "@popped", len=20)],
               "cat": [A("panicJump", "@popped", len=16)]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "bursts": [bursts("@popped", [-14.0, 2.6, -4.0], ["#a78bfa", "#c4b5fd", "#f0abfc"], 26, 1.2, 0.12),
                         bursts("@popped", [-11.0, 2.6, -4.0], ["#fda4af", "#f0abfc", "#a78bfa"], 20, 1.0, 0.11)]},
         shake=[{"f": "@popped", "amp": 0.18, "len": 12}],
         cam=cam, rcam=rcam)

    # 12 - then the smoke sat up. It grew a face.
    h = [-9.8, 0.0, 4.6]
    cams = [CK(0, [-7.8, 1.55, 7.4], [-9.8, 1.1, 3.7], 58),
            CK("end", [-8.2, 1.5, 6.6], [-9.8, 1.15, 3.7], 54)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [POT[0], 1.8, POT[2]]), min_d=3.6, hr=0.20)
    shot("12", NI, card="The smoke sits up and grows a face",
         subject="hero", shot="medium",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [POT[0], 1.8, POT[2]]), look=[POT[0], 1.8, POT[2]])},
         acts={"hero": [A("backWalk", "@face", len=24), A("expr", "@sat", expr="shock")]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "blockProps": [prop(POT_BOXES, [(0, [POT[0], 1.0, POT[2]])], ["pot"]),
                             prop(SMOKE_BOXES, [(0, [POT[0], 1.4, POT[2]], True),
                                                ("@sat", [POT[0], 1.5, POT[2] + 0.6]),
                                                ("end", [POT[0] + 0.2, 1.35, POT[2] + 1.2])], ["smoke"])]},
                  sub_shots=[{"shot": "medium", "subject": "hero", "start": 0, "end": "@sat",
                   "azimuth": -6, "elevation": 4, "fov": 54},
                  {"shot": "closeup", "subject": "hero", "move": "cut", "start": "@sat", "end": "end",
                   "azimuth": 12, "elevation": 2, "fov": 44}],
         cam=cam, rcam=rcam)

    # 13 - it was made of everything I got wrong.
    h = [-8.4, 0.0, 5.4]
    cams = [CK(0, [-5.8, 1.5, 8.0], [-9.4, 1.6, 3.4], 58),
            CK("end", [-6.2, 1.45, 7.2], [-9.4, 1.65, 3.4], 54)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [POT[0], 1.6, POT[2] + 1.0]), min_d=4.0, hr=0.20)
    shot("13", NI, card="It is made out of everything I got wrong",
         subject="hero", shot="three_quarter",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [POT[0], 1.6, POT[2] + 1.0]), look=[POT[0], 1.6, POT[2] + 1.0])},
         acts={"hero": [A("point", "@wrong", target=[POT[0], 1.6, POT[2] + 1.0], len=22),
                        A("expr", "@wrong", expr="worried")]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "blockProps": [prop(SMOKE_BOXES, [(0, [-10.2, 1.2, 3.4]),
                                               ("end", [-9.8, 1.35, 3.9])], ["smoke"])]},
         cam=cam, rcam=rcam)

    # 14 - it knocked the best chair over and went for the door.
    # Restaged on the cottage's south apron so nothing sits between lens and hero:
    # smoke bursts out of the cauldron (top right from the new lens), slams the
    # chair on the left, then streaks past hero and through the cottage doorway
    # into the dark interior while hero (right third, clear of blockings) reaches
    # for the chair and drops into a crouch-run as it goes for the door.
    h = [-9.2, 0.0, 4.6]
    ch = [-10.95, 0.0, 4.35]
    cams = [CK(0, [-9.35, 2.05, 9.9], [-10.0, 0.86, 1.0], 62),
            CK("end", [-9.4, 2.0, 9.5], [-10.0, 0.86, 1.0], 58)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [ch[0], 0.8, ch[2]]), min_d=4.6, hr=0.20)
    shot("14", NI, card="It knocks the chair over and bolts for the door",
         subject="hero", shot="wide",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [ch[0], 0.8, ch[2]]), look=[ch[0], 0.8, ch[2]])},
         acts={"hero": [A("reach", "@chair", target=[ch[0], 0.7, ch[2]], len=20),
                        A("crouchRun", "@door", len=22)]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "blockProps": [prop(SMOKE_BOXES, [(0, [-10.25, 1.85, 2.2]),
                                               ("@chair", [-10.78, 1.1, 4.2]),
                                               ("@door", [-10.25, 1.25, 0.5]),
                                               ("end", [-11.2, 1.1, -2.0])], ["smoke"]),
                             # the witch's best chair: stands until the smoke hits it,
                             # then lies flat on the floor through the rest of the shot
                             prop(CHAIR_BOXES, [(0, ch),
                                                ("@chair", ch),
                                                ("end", [ch[0] - 0.08, 0.0, ch[2] - 0.05])], ["chair"],
                                  rots={"@chair": [-88.0, 24.0, 0.0],
                                        "end": [-88.0, 24.0, 0.0]})]},
         shake=[{"f": "@chair", "amp": 0.12, "len": 10}],
         cam=cam, rcam=rcam)

    # ============================================================ PART 3 - THE CHASE
    # 15 - I chased it into the garden. It was eating the moonflowers.
    # Moonflowers and the smoke are on the bare landing pad (clear of the white_wool
    # scatter): hero sprints away from lens into the garden, pulls up beside the
    # patch and turns right to catch the smoke hunched over the blooms, tearing
    # them off on the spoken "eating" / "moonflowers".
    h = [1.4, 0.0, 13.9]
    cams = [CK(0, [2.0, 2.45, 17.4], [2.0, 0.74, 12.9], 56),
            CK("end", [1.95, 2.42, 17.0], [2.0, 0.74, 12.9], 54)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [2.4, 0.8, 13.5]), min_d=3.6, hr=0.20)
    shot("15", NI, card="Chasing it into the garden where it eats the moonflowers",
         subject="hero", shot="follow_rear",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [2.4, 0.8, 13.5]), look=[2.4, 0.8, 13.5],
                 keys=[K(0, [1.4, 0.0, 13.9], -173.0),
                       K("@chased", [1.47, 0.0, 13.15], -173.0),
                       K("@garden", [1.55, 0.0, 12.5], -173.0),
                       K("@eating", [1.55, 0.0, 12.5], -46.7),
                       K("end", [1.55, 0.0, 12.5], -46.7)])},
         acts={"hero": [A("crouchRun", 0, len=36),
                        A("point", "@moonflowers", target=[2.45, 0.6, 13.5], len=20)]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "blockProps": [prop(SMOKE_BOXES, [(0, [2.35, 1.0, 13.05]),
                                               ("end", [2.42, 0.95, 13.4])], ["smoke"]),
                             # the patch it is eating: the blooms vanish on the spoken
                             # "eating" and "moonflowers", so the line and the bite match
                             prop([bx([0.20, 0.20, 0.20], [0, 0.30, 0], color="#f3f0e2"),
                                   bx([0.05, 0.30, 0.05], [0, 0, 0], color="#3f8f52")],
                                  [(0, [2.30, 0.0, 13.45], True),
                                   ("@garden", [2.30, 0.0, 13.45]),
                                   ("@eating", [2.30, 0.0, 13.45], True)], ["moonflowers"]),
                             prop([bx([0.18, 0.18, 0.18], [0, 0.28, 0], color="#e8e4d4"),
                                   bx([0.05, 0.28, 0.05], [0, 0, 0], color="#2f7040")],
                                  [(0, [2.50, 0.0, 13.65], True),
                                   ("@eating", [2.50, 0.0, 13.65]),
                                   ("@moonflowers", [2.50, 0.0, 13.65], True)], ["moonflowers"]),
                             # the third bloom is eaten on "moonflowers" and stays eaten,
                             # so the patch never gains a flower while it is being eaten
                             prop([bx([0.16, 0.16, 0.16], [0, 0.26, 0], color="#f3f0e2"),
                                   bx([0.05, 0.26, 0.05], [0, 0, 0], color="#357a46")],
                                  [(0, [2.40, 0.0, 13.85]),
                                   ("@eating", [2.40, 0.0, 13.85]),
                                   ("end", [2.40, 0.0, 13.85], True)], ["moonflowers"]),
                             prop(MOONFLOWER_BOXES, [(0, [2.55, 0.0, 13.35]),
                                                     ("end", [2.58, 0.0, 13.38])], ["moonflowers"])]},
         cam=cam, rcam=rcam)

    # 16 - I got in front of it and put my hands out.
    # Hero plants himself left-of-centre in the lens, the smoke looming to his right;
    # he back-steps into its path on "front" and throws both palms out on "ground".
    # Camera sits outside the gate line so both fit a 56 deg lens without cropping.
    h = [0.48, 0.0, 13.25]
    cams = [CK(0, [0.9, 1.55, 17.5], [1.3, 0.93, 13.0], 58),
            CK("end", [0.87, 1.5, 17.3], [1.3, 0.92, 13.0], 56)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [1.6, 1.05, 12.9]), min_d=3.6, hr=0.18)
    shot("16", NI, card="I stand in front of it with my hands out",
         subject="hero", shot="three_quarter",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [1.6, 1.05, 12.9]), look=[1.6, 1.05, 12.9],
                 keys=[K(0, [0.48, 0.0, 13.25]), K("@front", [0.72, 0.0, 13.52])])},
         acts={"hero": [A("backWalk", "@front", len=20), A("palms", "@ground", len=26)]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "blockProps": [prop(SMOKE_BOXES, [(0, [1.6, 1.05, 12.9]), ("end", [1.72, 1.1, 13.05])], ["smoke"])]},
         cam=cam, rcam=rcam)

    # 17 - it stopped. It just stood there, holding a fistful of stems.
    h = [0.6, 0.0, 13.4]
    cams = [CK(0, [-1.4, 1.3, 16.0], [1.6, 1.3, 12.8], 52),
            CK("end", [-1.2, 1.28, 15.4], [1.6, 1.3, 12.8], 48)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [2.2, 1.3, 12.8]), min_d=3.2, hr=0.18)
    shot("17", NI, card="It stops, holding a fistful of stems",
         subject="hero", shot="closeup",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [2.2, 1.3, 12.8]), look=[2.2, 1.3, 12.8])},
         acts={"hero": [A("lookHands", "@stems", len=22), A("expr", "@stems", expr="worried")]},
         raw={"light": NIGHT_L, "tags": ["lead:hero"],
              "blockProps": [prop(SMOKE_BOXES, [(0, [2.2, 1.25, 12.8]), ("end", [2.25, 1.3, 12.9])], ["smoke"]),
                             # the fistful it is still holding: hanging at grip height on the
                             # creature's near arm, tipping slightly as it just stands there
                             prop(STEM_BOXES, [(0, [2.42, 0.84, 12.74], True),
                                               ("@stems", [2.42, 0.86, 12.72]),
                                               ("end", [2.44, 0.88, 12.71])], ["stems"],
                                  rots={"@stems": [0.0, 18.0, 12.0],
                                        "end": [0.0, 20.0, 15.0]})]},
         cam=cam, rcam=rcam)

    # ============================================================ PART 4 - THE FIX
    # 18 - so I told it the truth and broke the pot.
    h = [-10.4, 0.0, 3.4]
    cams = [CK(0, [-7.6, 1.5, 6.4], [-10.4, 1.1, 2.8], 56),
            CK("@broke", [-8.4, 1.35, 5.2], [-10.4, 1.0, 2.7], 50),
            CK("end", [-8.8, 1.3, 5.0], [-10.4, 0.95, 3.0], 58)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], POT), min_d=3.4, hr=0.18)
    shot("18", DA, card="I tell it the truth and break the pot",
         subject="hero", shot="medium",
         figs={"hero": F(h, VF(h, cams[0]["pos"], POT), look=POT),
               "witch": F([-12.6, 0.0, 4.4], VF([-12.6, 0.0, 4.4], cams[0]["pos"], POT), look=POT)},
         acts={"hero": [A("talk", "@truth", len=26), A("stomp", "@broke", len=20)],
               "witch": [A("palms", "@truth", len=18)]},
         raw={"light": DAWN_L, "tags": ["lead:hero"],
              "blockProps": [prop(POT_BOXES, [(0, [POT[0], 1.0, POT[2]], False),
                                               ("@broke", [POT[0], 1.0, POT[2]], True)], ["pot"]),
                             prop(SMOKE_BOXES, [(0, [POT[0] + 0.6, 1.2, POT[2] + 0.4], True),
                                                ("@broke", [POT[0] + 0.2, 1.3, POT[2]]),
                                                ("end", [POT[0], 1.5, POT[2] - 0.2], True)], ["smoke"])],
              "bursts": [bursts("@broke", [POT[0], 1.3, POT[2]], ["#4ea87a", "#7ad6a4", "#d9fbe6"], 30, 1.6, 0.16)]},
         shake=[{"f": "@broke", "amp": 0.22, "len": 12}],
                  sub_shots=[{"shot": "medium", "subject": "hero", "start": 0, "end": "@broke",
                   "azimuth": -6, "elevation": 4, "fov": 54},
                  {"shot": "wide", "subject": "hero", "move": "cut", "start": "@broke", "end": "end",
                   "azimuth": 18, "elevation": 8, "fov": 62}],
         cam=cam, rcam=rcam)

    # 19 - the smoke fell apart and the spell went out like a candle.
    h = [-9.4, 0.0, 4.6]
    cams = [CK(0, [-7.4, 1.5, 7.6], [-10.2, 1.4, 2.0], 60),
            CK("end", [-7.8, 1.45, 6.8], [-10.2, 1.5, 2.0], 56)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [POT[0], 1.6, POT[2]]), min_d=3.8, hr=0.20)
    shot("19", DA, card="The smoke falls apart and the spell goes out",
         subject="hero", shot="medium",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [POT[0], 1.6, POT[2]]), look=[POT[0], 1.6, POT[2]])},
         acts={"hero": [A("wipeBrow", "@apart", len=22), A("expr", "@out", expr="happy")]},
         raw={"light": DAWN_L, "tags": ["lead:hero"],
              "blockProps": [prop(SMOKE_BOXES, [(0, [POT[0], 1.5, POT[2]]),
                                               ("end", [POT[0], 1.9, POT[2]], True)], ["smoke"])],
              "bursts": [bursts("@out", [POT[0], 1.8, POT[2]], ["#b9f0cd", "#d9fbe6"], 16, 0.8, 0.11)]},
         cam=cam, rcam=rcam)

    # 20 - the witch landed at the gate and laughed.
    h = [-1.6, 0.0, 15.0]
    w = [1.4, 0.0, 16.2]
    cams = [CK(0, [3.0, 2.1, 20.5], [0.6, 1.3, 15.8], 76),
            CK("end", [2.6, 1.9, 19.8], [0.6, 1.3, 15.9], 70)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], w), min_d=4.2, hr=0.20)
    shot("20", DA, card="The witch lands at the gate, looks at the mess, and laughs",
         subject="two:hero,witch", shot="three_quarter",
         figs={"hero": F(h, VF(h, cams[0]["pos"], w), look=w),
               # the descent is a slow glide in from the gate side, so the facing is
               # re-derived off the actual approach line rather than held from the top
               "witch": F(w, VF(w, cams[0]["pos"], h), look=h,
                          keys=[K(0, [w[0] + 0.4, 3.2, w[2] - 1.6]),
                                K("@landed", [w[0] + 0.2, 1.6, w[2] - 0.7]),
                                K("@laughed", w), K("end", w)])},
         acts={"hero": [A("shrug", "@mess", len=20), A("expr", "@laughed", expr="worried")],
               "witch": [A("land", "@landed", len=16), A("pump", "@laughed", len=20)]},
         # she is still on the broom until she lands, so the descent is a flight
         raw={"light": DAWN_L, "tags": ["lead:hero", "airborne:witch@0-999"],
              "blockProps": [prop(BROOM_BOXES, [(0, [w[0] - 0.2, 3.0, w[2] - 3.8]),
                                               ("@landed", [w[0] - 0.3, 1.4, w[2] - 1.4]),
                                               ("end", [w[0] - 0.4, 0.9, w[2] - 0.6])], ["broom"])]},
                  sub_shots=[{"shot": "three_quarter", "subject": "two:hero,witch", "start": 0, "end": "@laughed",
                   "azimuth": -6, "elevation": 5, "fov": 56},
                  {"shot": "medium", "subject": "two:hero,witch", "move": "cut", "start": "@laughed", "end": "end",
                   "azimuth": 16, "elevation": 6, "fov": 48}],
         cam=cam, rcam=rcam)

    # 21 - she kept me. number eleven.
    # Compact two-shot: hero left, witch right, both fully inside the frame for
    # the whole line (no head cut on the witch, no hero feet under the bottom edge).
    h = [-0.72, 0.0, 14.8]
    w = [0.5, 0.0, 15.3]
    cams = [CK(0, [-1.2, 1.4, 19.8], [0.08, 1.0, 15.0], 58),
            CK("end", [-1.05, 1.4, 19.4], [0.08, 1.0, 15.0], 56)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], w), min_d=3.6, hr=0.18)
    shot("21", DA, card="She keeps me. Number eleven.",
         subject="hero", shot="closeup",
         figs={"hero": F(h, VF(h, cams[0]["pos"], w), look=w),
               "witch": F(w, VF(w, cams[0]["pos"], h), look=h)},
         acts={"hero": [A("expr", "@kept", expr="happy_tears"), A("nod", "@kept", len=16)],
               "witch": [A("patChest", "@eleven", len=18)]},
         raw={"light": DAWN_L, "tags": ["lead:hero"], "worldMarks": [
             {"at": [0.6, 2.5, 15.0], "text": "XI", "color": "#c084fc", "scale": 1.0, "from": 6}]},
                  sub_shots=[{"shot": "closeup", "subject": "hero", "start": 0, "end": "@eleven",
                   "azimuth": -5, "elevation": 3, "fov": 46},
                  {"shot": "medium", "subject": "two:hero,witch", "move": "cut", "start": "@eleven", "end": "end",
                   "azimuth": 14, "elevation": 5, "fov": 52}],
         cam=cam, rcam=rcam)

    # 22 - but the garden grew back twice as fast that year.
    h = [6.6, 0.0, 5.4]
    cams = [CK(0, [2.6, 1.9, 10.6], [9.0, 1.0, 1.0], 62),
            CK("end", [3.0, 1.8, 9.8], [9.0, 1.0, 1.0], 58)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [9.4, 1.0, 1.0]), min_d=5.2, hr=0.22)
    shot("22", DA, card="The garden grew back twice as fast",
         subject="hero", shot="wide",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [9.4, 1.0, 1.0]), look=[9.4, 1.0, 1.0]),
               "witch": F([9.6, 0.0, 4.0], VF([9.6, 0.0, 4.0], cams[0]["pos"], [9.4, 1.0, 1.0]),
                          look=[9.4, 1.0, 1.0])},
         acts={"hero": [A("palms", "@garden", len=22), A("expr", "@fast", expr="happy")],
               "witch": [A("cast", "@twice", target=[9.4, 1.0, 1.0], len=24)]},
         raw={"light": DAWN_L, "tags": ["lead:hero"],
              # the bed comes back in two waves: bare, then a thin spring, then full
              # stalks that stand for the rest of the shot, so "grew back twice as
              # fast" is something you watch happen instead of a puff over bare soil
              "blockProps": [
                  prop([bx([0.14, 0.30, 0.14], [0, 0.15, 0], color="#4f9a5e")],
                       [(0, [7.2, 0.0, 3.0], True), ("@garden", [7.2, 0.0, 3.0])], ["bed-a"]),
                  prop([bx([0.13, 0.28, 0.13], [0, 0.14, 0], color="#43895a")],
                       [(0, [8.0, 0.0, 2.4], True), ("@garden", [8.0, 0.0, 2.4])], ["bed-b"]),
                  prop([bx([0.16, 0.52, 0.16], [0, 0.26, 0], color="#5cb86c"),
                        bx([0.14, 0.14, 0.14], [0, 0.58, 0], color="#f3f0e2")],
                       [(0, [7.0, 0.0, 3.4], True), ("@fast", [7.0, 0.0, 3.4])], ["bed-c"]),
                  prop([bx([0.15, 0.60, 0.15], [0, 0.30, 0], color="#4ade80"),
                        bx([0.13, 0.13, 0.13], [0, 0.66, 0], color="#eee9d8")],
                       [(0, [7.9, 0.0, 2.0], True), ("@twice", [7.9, 0.0, 2.0])], ["bed-d"]),
                  prop([bx([0.15, 0.56, 0.15], [0, 0.28, 0], color="#86efac"),
                        bx([0.13, 0.13, 0.13], [0, 0.62, 0], color="#f3f0e2")],
                       [(0, [8.6, 0.0, 2.6], True), ("@twice", [8.6, 0.0, 2.6])], ["bed-e"])],
              "bursts": [bursts("@fast", [8.4, 1.2, 3.0], ["#86efac", "#4ade80", "#fde68a"], 20, 0.9, 0.12)]},
         cam=cam, rcam=rcam)

    # 23 - and the green smoke still lives in the shed.
    # he stands in the shed doorway so the smoke he feeds is actually in frame
    h = [9.5, 0.0, 15.2]
    cams = [CK(0, [9.4, 1.65, 19.3], [9.2, 1.05, 13.8], 68),
            CK("end", [9.4, 1.62, 19.1], [9.2, 1.05, 13.8], 66)]
    cam, rcam = CAM(cams, h, 1.35, VF(h, cams[0]["pos"], [9.2, 1.2, 12.4]), min_d=2.5, hr=0.22)
    shot("23", DA, card="The green smoke still lives in the shed, fed on Sundays",
         subject="hero", shot="establishing",
         figs={"hero": F(h, VF(h, cams[0]["pos"], [9.2, 1.2, 12.4]), look=[9.2, 1.2, 12.4]),
               "witch": F([8.6, 0.0, 15.8], VF([8.6, 0.0, 15.8], cams[0]["pos"], [9.2, 1.2, 12.4]),
                          look=[9.2, 1.2, 12.4])},
         acts={"hero": [A("wave", "@shed", side="r", len=20), A("expr", "@sundays", expr="happy")],
               "witch": [A("nod", "@sundays", len=14)]},
         raw={"light": DAWN_L, "tags": ["lead:hero"],
              "blockProps": [prop(SMOKE_BOXES, [(0, [9.35, 1.0, 13.0]), ("end", [9.5, 1.15, 13.25])], ["smoke"])],
              "fadeBlack": [[0, 0.0], ["end-18", 0.0], ["end", 0.5]]},
                  sub_shots=[{"shot": "establishing", "subject": "hero", "start": 0, "end": "@sundays",
                   "azimuth": -6, "elevation": 6, "fov": 58},
                  {"shot": "medium", "subject": "hero", "move": "cut", "start": "@sundays", "end": "end",
                   "azimuth": 10, "elevation": 7, "fov": 50}],
         cam=cam, rcam=rcam)

    f.write(proj_dir)
    for n in f._nudges:
        print("[nudge]", n)


def main() -> None:
    build(PROJ)
    ap = PROJ / "anim" / "autokey.json"
    spec = json.loads(ap.read_text(encoding="utf-8"))
    spec["maxCuts"] = 40
    ap.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
