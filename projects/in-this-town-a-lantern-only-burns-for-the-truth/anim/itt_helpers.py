"""Shared geometry, props and FX helpers for the lantern film's choreography."""
from __future__ import annotations

import math

# ---------------------------------------------------------------- geometry / prop builders
STAR = [4.0, 2.30, 3.08]
CELL = 0.072
STAR_POINT_OFF = [0.0, -4 * CELL, 0.0]
POINT_AT_STAR = [STAR[0], STAR[1] - 4 * CELL, STAR[2]]


def loff(at, facing, lx, ly, lz):
    """Actor-local (left=+X, up=+Y, forward=+Z) point in world space."""
    r = math.radians(facing)
    c, s = math.cos(r), math.sin(r)
    return [round(at[0] + lx * c - lz * s, 3), round(at[1] + ly, 3), round(at[2] + lx * s + lz * c, 3)]
LANTERN_STAND = [4.5, 1.0, 2.5]
SHUTTER_HINGE = [1.14, 1.40, 1.06]
WARM = ("#ffd56b", "#ffb347", "#fff1b8")
GRAY = ("#9a9a9a", "#6b6b6b", "#c4c4c4")

# Per-shot lighting overrides (merged into the set's SkyLook).
# Warm front-lit sunset for the home set (sun from front-right so faces/walls are lit).
HOME_L = {"hemi": 1.55, "hemiSky": "#ffe1c4", "hemiGround": "#6f4a3c", "sun": "#ffd3a0", "sunI": 2.65,
          "sunDir": [0.38, 0.66, 0.72], "sky": "#ff9a5e", "fog": "#ffc79e", "fogNear": 16, "fogFar": 76,
          "blockLight": 14}
# Moonlit night with a gentle cool key from front-right + strong practicals.
NIGHT_L = {"hemi": 1.12, "hemiSky": "#a7b8ee", "hemiGround": "#2c3350", "sun": "#cfdcff", "sunI": 0.55,
           "sunDir": [0.45, 0.8, 0.55], "sky": "#121d42", "fog": "#1f2e5c", "fogNear": 14, "fogFar": 62,
           "blockLight": 14}
# Same moonlit look but keyed from the -z side (actors facing -z / away from the +z camera side).
NIGHT_L_N = dict(NIGHT_L, sunDir=[0.4, 0.8, -0.55])
# Warm-lit cave interior (lantern blocks do the heavy lifting).
TUNNEL_L = {"hemi": 0.62, "hemiSky": "#d8c2a0", "hemiGround": "#3d342c", "sunI": 0, "sky": "#0c1018",
            "fog": "#171b29", "fogNear": 9, "fogFar": 32, "blockLight": 15}


def face(a, b):
    return round(-math.degrees(math.atan2(b[0] - a[0], b[2] - a[2])), 1)


def cam2(p0, l0, fov0, p1, l1, fov1):
    return [
        {"f": 0, "pos": list(p0), "look": list(l0), "fov": fov0, "ease": "inOut"},
        {"f": "end", "pos": list(p1), "look": list(l1), "fov": fov1, "ease": "inOut"},
    ]


def dust(f, at, colors=WARM, n=12, speed=1.9):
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


def hp(at, facing, y=0.58, fwd=0.28, right=0.32):
    """Hand-height point beside a figure (actor right vector for yaw)."""
    r = math.radians(facing)
    fx, fz = -math.sin(r), math.cos(r)
    rx, rz = -math.cos(r), -math.sin(r)
    return [round(at[0] + fwd * fx + right * rx, 3), y, round(at[2] + fwd * fz + right * rz, 3)]


def hull_boxes(boxes, center=None, size=1.0):
    """Scale/offset a list of boxes around an optional local centre."""
    out = []
    for b in boxes:
        nb = dict(b)
        nb["size"] = [round(v * size, 4) for v in b["size"]]
        nb["off"] = list(b.get("off", [0, 0, 0]))
        out.append(nb)
    return out


def scale_boxes(boxes, size=1.0):
    """Scale both box sizes and their local offsets about the group origin."""
    out = []
    for b in boxes:
        nb = dict(b)
        nb["size"] = [round(v * size, 4) for v in b["size"]]
        nb["off"] = [round(v * size, 4) for v in b.get("off", [0, 0, 0])]
        out.append(nb)
    return out


# ---------------------------------------------------------------- lantern
def lantern_boxes(lit=True):
    steel, steel2, steel3 = "#2b2e35", "#3a3f48", "#555d6b"
    out = [
        bx([0.46, 0.06, 0.46], [0, 0, 0], color=steel),
        bx([0.05, 0.56, 0.05], [-0.22, 0.06, -0.22], color=steel2),
        bx([0.05, 0.56, 0.05], [0.22, 0.06, -0.22], color=steel2),
        bx([0.05, 0.56, 0.05], [-0.22, 0.06, 0.22], color=steel2),
        bx([0.05, 0.56, 0.05], [0.22, 0.06, 0.22], color=steel2),
        bx([0.50, 0.07, 0.50], [0, 0.62, 0], color=steel),
        bx([0.36, 0.07, 0.36], [0, 0.69, 0], color=steel3),
        bx([0.06, 0.10, 0.06], [0, 0.76, 0], color=steel2),
    ]
    if lit:
        out += [
            bx([0.30, 0.42, 0.30], [0, 0.10, 0], color="#ffc447"),
            bx([0.16, 0.28, 0.04], [0, 0.16, 0.17], color="#ff9728"),
            bx([0.08, 0.17, 0.03], [0, 0.21, 0.195], color="#fff2a8"),
        ]
    else:
        out += [
            bx([0.30, 0.42, 0.30], [0, 0.10, 0], color="#141418"),
            bx([0.035, 0.13, 0.03], [0, 0.52, 0.172], color="#777777"),
        ]
    return out


LANTERN_LIT_BOXES = lantern_boxes(True)
LANTERN_DEAD_BOXES = lantern_boxes(False)


def lantern_static(at, lit=True):
    tags = ["lantern", "lit-lantern"] if lit else ["lantern", "dead-lantern"]
    return bprop(LANTERN_LIT_BOXES if lit else LANTERN_DEAD_BOXES, [bkey(0, at)], tags=tags)


def lantern_path(path, lit=True):
    tags = ["lantern", "lit-lantern"] if lit else ["lantern", "dead-lantern"]
    return bprop(LANTERN_LIT_BOXES if lit else LANTERN_DEAD_BOXES, path, tags=tags)


# ---------------------------------------------------------------- paper star
STAR_MASK = [
    [5],
    [4, 5, 6],
    [4, 5, 6],
    [2, 3, 4, 5, 6, 7, 8],
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    [1, 2, 3, 4, 5, 6, 7, 8, 9],
    [2, 3, 4, 5, 6, 7, 8],
    [3, 4, 5, 6, 7],
    [3, 4, 5, 6, 7],
    [4, 5, 6],
    [5],
]
STAR_PALETTE = ["#fff6dc", "#ffe9b0", "#ffd98a", "#f6c56a"]


def _star_boxes(rows, point_origin=False, backing=False):
    out = []
    sz = 0.086 if backing else 0.070
    depth = 0.045 if backing else 0.05
    zoff = -0.035 if backing else 0.0
    for r in rows:
        y_center = ((9 if point_origin else 5) - r) * CELL
        for c in STAR_MASK[r]:
            x = (c - 5) * CELL
            if backing:
                col = "#3b2818"
            else:
                col = STAR_PALETTE[(r + (1 if 4 <= r <= 6 else 0)) % len(STAR_PALETTE)]
            out.append(bx([sz, sz, depth], [round(x, 4), round(y_center - sz / 2, 4), zoff], color=col))
    return out


STAR_FULL_BOXES = _star_boxes(range(11), backing=True) + _star_boxes(range(11), backing=False)
STAR_TORN_BOXES = _star_boxes(range(8), backing=True) + _star_boxes(range(8), backing=False)
STAR_POINT_BOXES = _star_boxes([8, 9, 10], point_origin=True, backing=True) + _star_boxes([8, 9, 10], point_origin=True, backing=False)


def star_full(path=None, at=None):
    return bprop(STAR_FULL_BOXES, path or [bkey(0, at or STAR)], tags=["star"], shadow=False)


def star_torn(path=None, at=None):
    return bprop(STAR_TORN_BOXES, path or [bkey(0, at or STAR)], tags=["torn-star", "star"], shadow=False)


def star_point(path=None, at=None):
    return bprop(STAR_POINT_BOXES, path or [bkey(0, at or POINT_AT_STAR)], tags=["star-point", "star"], shadow=False)


def star_point_big(path=None, at=None, k=1.7):
    return bprop(scale_boxes(STAR_POINT_BOXES, k), path or [bkey(0, at or POINT_AT_STAR)],
                 tags=["star-point", "star"], shadow=False)


# ---------------------------------------------------------------- shutter / matches / smoke
SHUTTER_BOXES = [
    # big painted storybook shutter: dark spruce panels + bold red battens + cream stiles + iron hinges
    bx([0.86, 1.08, 0.07], [0.43, 0.0, 0.0], tex="block/spruce_planks", uv=[2, 3]),
    bx([0.86, 0.10, 0.05], [0.43, 0.10, 0.055], color="#c9462f"),
    bx([0.86, 0.10, 0.05], [0.43, 0.49, 0.055], color="#c9462f"),
    bx([0.86, 0.10, 0.05], [0.43, 0.88, 0.055], color="#c9462f"),
    bx([0.09, 1.02, 0.05], [0.10, 0.03, 0.05], color="#f3ddb0"),
    bx([0.09, 1.02, 0.05], [0.76, 0.03, 0.05], color="#f3ddb0"),
    bx([0.18, 0.10, 0.09], [0.08, 0.10, 0.0], color="#24262b"),
    bx([0.18, 0.10, 0.09], [0.08, 0.88, 0.0], color="#24262b"),
    bx([0.12, 0.12, 0.06], [0.68, 0.48, 0.085], color="#3b3f47"),
]


def cord_prop(at=None, h=0.32, color="#3b2a1a"):
    """Hanger cord from the star's top point up to the porch arm."""
    at = list(at or [STAR[0], STAR[1] + 0.395, 3.03])
    return bprop([bx([0.03, h, 0.03], [0, 0, 0], color=color)], [bkey(0, at)], tags=["cord"], shadow=False)


def shutter_prop(scale=1.0):
    boxes = scale_boxes(SHUTTER_BOXES, scale) if scale != 1.0 else SHUTTER_BOXES
    return bprop(boxes, [
        bkey(0, SHUTTER_HINGE, facing=-22),
        bkey("@banged-4", SHUTTER_HINGE, facing=-22),
        bkey("@banged+2", SHUTTER_HINGE, facing=-74, ease="expoOut"),
        bkey("@banged+14", SHUTTER_HINGE, facing=-8, ease="inOut"),
        bkey("@banged+26", SHUTTER_HINGE, facing=-52, ease="inOut"),
        bkey("@banged+38", SHUTTER_HINGE, facing=-14, ease="inOut"),
        bkey("end", SHUTTER_HINGE, facing=-38),
    ], tags=["shutter"])


MATCH_BOXES = [
    bx([0.028, 0.22, 0.028], [0, 0, 0], color="#d9c08a"),
    bx([0.055, 0.055, 0.055], [0, 0.20, 0], color="#7d2c20"),
]
FLAME_BOXES = [
    bx([0.098, 0.156, 0.098], [0, 0, 0], color="#ff9a2e"),
    bx([0.052, 0.091, 0.052], [0, 0.033, 0.02], color="#fff2a8"),
]


def match_prop(path, scale=1.0):
    return bprop(scale_boxes(MATCH_BOXES, scale), path, tags=["match"])


def flame_prop(path, scale=1.0):
    return bprop(scale_boxes(FLAME_BOXES, scale), path, tags=["flame", "lantern-flame"], shadow=False)


SMOKE_BOXES = [
    bx([0.23, 0.20, 0.20], [-0.13, 0.0, 0], color="#a8a8a8"),
    bx([0.30, 0.28, 0.25], [0.11, 0.12, -0.03], color="#c2c2c2"),
    bx([0.20, 0.20, 0.19], [0.0, 0.35, 0.01], color="#949494"),
    bx([0.165, 0.165, 0.15], [-0.10, 0.52, 0.03], color="#d2d2d2"),
]


def smoke_prop(path, scale=1.0):
    boxes = scale_boxes(SMOKE_BOXES, scale) if scale != 1.0 else SMOKE_BOXES
    return bprop(boxes, path, tags=["smoke"], shadow=False)


# ---------------------------------------------------------------- rock fall
ROCK_PALETTE = ["#5d5b58", "#75716a", "#484744", "#8a847b"]


def boulder_boxes(variant=0):
    sets = [
        ([0.55, 0.42, 0.50], [0, 0, 0]), ([0.38, 0.30, 0.42], [0.22, 0.0, 0.10]),
        ([0.32, 0.24, 0.30], [-0.18, 0.38, -0.04]),
    ]
    if variant % 3 == 1:
        sets = [([0.46, 0.56, 0.44], [0, 0, 0]), ([0.32, 0.28, 0.34], [-0.24, 0.0, 0.06]),
                ([0.28, 0.22, 0.26], [0.18, 0.52, 0.02])]
    elif variant % 3 == 2:
        sets = [([0.62, 0.34, 0.48], [0, 0, 0]), ([0.34, 0.30, 0.32], [0.26, 0.0, -0.08])]
    return [bx(s, o, color=ROCK_PALETTE[(i + variant) % len(ROCK_PALETTE)]) for i, (s, o) in enumerate(sets)]


def rock_prop(path, variant=0, tags=None, scale=1.0):
    boxes = boulder_boxes(variant)
    if scale != 1.0:
        boxes = scale_boxes(boxes, scale)
    return bprop(boxes, path, tags=tags or ["rock", "rockfall"], shadow=True)


# ---------------------------------------------------------------- rims
def rim_actor(actor, color="#ffd9a0", i=1.5, back=1.2, up=1.75, reach=4.5, flicker=0.08, keys=None):
    d = {"actor": actor, "color": color, "i": i, "back": back, "up": up, "reach": reach, "flicker": flicker}
    if keys is not None:
        d["keys"] = keys
    return d


def rim_fixed(actor, at, color="#ffcf8a", i=1.2, reach=4.2, flicker=0.09, keys=None):
    d = {"actor": actor, "at": list(at), "color": color, "i": i, "reach": reach, "flicker": flicker}
    if keys is not None:
        d["keys"] = keys
    return d
