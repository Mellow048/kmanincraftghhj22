#!/usr/bin/env python3
"""Shot choreography for `the-player-who-found-a-castle-inside-a-mountain` (22 cues).

Cass digs a tunnel under the village and breaks into a castle that nobody built.
The castle is the second character: banners still hanging straight, a table set for
a dinner that never happened, an uncut cake, lanterns still burning, and a solid-gold
nameplate for a server owner who has not logged in for eleven years. The caretaker
who never left finally opens the door.

Sets: mine-tunnel (01-07) -> castle-hall (08-12, 21) -> castle-throne (13-16, 19, 22)
      -> surface-night (02, 17-18, 20)
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

# ---- geography ------------------------------------------------------------
HOLE_C = [0.5, 1.5, -7.0]        # wall face opening, one block out of the tunnel wall
HOLE_FOCUS = [0.5, 1.5, -6.9]
PLUG_REST = [0.55, 0.47, -5.8]   # the block lying on the tunnel floor
TALLY_AT = [1.0, 0.0, -0.4]
CAKE_AT = [1.5, 1.0, -1.5]
TABLE_MID = [0.5, 1.35, -1.5]
THRONE_AT = [0.5, 2.0, -12.0]
PLATE_AT = [0.5, 4.55, -11.94]
PLATE_FOCUS = [0.5, 5.2, -11.8]
SUB_FOCUS = [0.5, 4.15, -11.84]
MOUTH_AT = [4.5, 0.0, -13.94]
DOOR_AT = [3.03, 0.0, -4.10]
BOULDER_AT = [0.1, 0.0, 2.0]

FRAME = "#6b4a2f"
FRAME_D = "#4b3220"
STONE = "#6b6b72"
STONE_L = "#8a8a91"
GOLD = "#f2c94c"
GOLD_L = "#ffd966"
GOLD_D = "#b8860b"
INK = "#2a1a00"

# CAMS-BEGIN
CAMS = {
    '01': [
        {'f': 0, 'pos': [2.521, 3.6, 1.596], 'look': [1.737, 1.125, -5.863], 'fov': 46.0},
        {'f': 44, 'pos': [2.512, 3.63, 1.507], 'look': [1.737, 1.125, -5.863], 'fov': 46.0},
        {'f': 88, 'pos': [2.503, 3.66, 1.417], 'look': [1.737, 1.125, -5.863], 'fov': 46.0},
    ],
    '02': [
        {'f': 0, 'pos': [8.564, 1.3, -2.542], 'look': [5.412, 1.2, -12.242], 'fov': 46.0},
        {'f': 44, 'pos': [8.527, 1.33, -2.658], 'look': [5.412, 1.2, -12.242], 'fov': 46.0},
        {'f': 88, 'pos': [8.489, 1.36, -2.775], 'look': [5.412, 1.2, -12.242], 'fov': 46.0},
    ],
    '03': [
        {'f': 0, 'pos': [-1.711, 2.1, -2.051], 'look': [1.525, 1.195, 0.3], 'fov': 46.0},
        {'f': 44, 'pos': [-1.672, 2.13, -2.023], 'look': [1.525, 1.195, 0.3], 'fov': 46.0},
        {'f': 88, 'pos': [-1.633, 2.16, -1.995], 'look': [1.525, 1.195, 0.3], 'fov': 46.0},
    ],
    '04': [
        {'f': 0, 'pos': [2.68, 1.3, 2.814], 'look': [1.76, 1.125, -5.938], 'fov': 46.0},
        {'f': 44, 'pos': [2.669, 1.33, 2.709], 'look': [1.76, 1.125, -5.938], 'fov': 46.0},
        {'f': 88, 'pos': [2.658, 1.36, 2.604], 'look': [1.76, 1.125, -5.938], 'fov': 46.0},
    ],
    '05': [
        {'f': 0, 'pos': [1.662, 2.8, 2.825], 'look': [1.662, 1.125, -5.975], 'fov': 46.0},
        {'f': 44, 'pos': [1.662, 2.83, 2.719], 'look': [1.662, 1.125, -5.975], 'fov': 46.0},
        {'f': 88, 'pos': [1.662, 2.86, 2.614], 'look': [1.662, 1.125, -5.975], 'fov': 46.0},
    ],
    '06': [
        {'f': 0, 'pos': [-0.055, 3.6, 2.708], 'look': [1.775, 1.125, -5.9], 'fov': 46.0},
        {'f': 44, 'pos': [-0.033, 3.63, 2.604], 'look': [1.775, 1.125, -5.9], 'fov': 46.0},
        {'f': 88, 'pos': [-0.011, 3.66, 2.501], 'look': [1.775, 1.125, -5.9], 'fov': 46.0},
    ],
    '07': [
        {'f': 0, 'pos': [-1.756, 3.6, -6.518], 'look': [1.625, 1.125, -6.162], 'fov': 46.0},
        {'f': 44, 'pos': [-1.716, 3.63, -6.514], 'look': [1.625, 1.125, -6.162], 'fov': 46.0},
        {'f': 88, 'pos': [-1.675, 3.66, -6.509], 'look': [1.625, 1.125, -6.162], 'fov': 46.0},
    ],
    '08': [
        {'f': 0, 'pos': [6.176, 4.1, -12.389], 'look': [-3.525, 1.75, -9.238], 'fov': 46.0},
        {'f': 44, 'pos': [6.059, 4.13, -12.352], 'look': [-3.525, 1.75, -9.238], 'fov': 46.0},
        {'f': 88, 'pos': [5.943, 4.16, -12.314], 'look': [-3.525, 1.75, -9.238], 'fov': 46.0},
    ],
    '09': [
        {'f': 0, 'pos': [-4.122, 4.1, -3.421], 'look': [2.73, 1.21, -0.37], 'fov': 46.0},
        {'f': 44, 'pos': [-4.039, 4.13, -3.384], 'look': [2.73, 1.21, -0.37], 'fov': 46.0},
        {'f': 88, 'pos': [-3.957, 4.16, -3.347], 'look': [2.73, 1.21, -0.37], 'fov': 46.0},
    ],
    '10': [
        {'f': 0, 'pos': [-1.812, 4.1, -3.087], 'look': [3.037, 1.212, -0.287], 'fov': 46.0},
        {'f': 44, 'pos': [-1.754, 4.13, -3.054], 'look': [3.037, 1.212, -0.287], 'fov': 46.0},
        {'f': 88, 'pos': [-1.696, 4.16, -3.02], 'look': [3.037, 1.212, -0.287], 'fov': 46.0},
    ],
    '11': [
        {'f': 0, 'pos': [5.058, 1.3, 8.277], 'look': [2.938, 1.3, -1.7], 'fov': 46.0},
        {'f': 44, 'pos': [5.033, 1.33, 8.157], 'look': [2.938, 1.3, -1.7], 'fov': 46.0},
        {'f': 88, 'pos': [5.007, 1.36, 8.038], 'look': [2.938, 1.3, -1.7], 'fov': 46.0},
    ],
    '12': [
        {'f': 0, 'pos': [-3.879, 4.1, -10.289], 'look': [-3.2, 1.637, -3.825], 'fov': 46.0},
        {'f': 44, 'pos': [-3.871, 4.13, -10.212], 'look': [-3.2, 1.637, -3.825], 'fov': 46.0},
        {'f': 88, 'pos': [-3.863, 4.16, -10.134], 'look': [-3.2, 1.637, -3.825], 'fov': 46.0},
    ],
    '13': [
        {'f': 0, 'pos': [3.929, 3.6, 5.144], 'look': [2.862, 1.4, -5.0], 'fov': 46.0},
        {'f': 44, 'pos': [3.916, 3.63, 5.022], 'look': [2.862, 1.4, -5.0], 'fov': 46.0},
        {'f': 88, 'pos': [3.903, 3.66, 4.901], 'look': [2.862, 1.4, -5.0], 'fov': 46.0},
    ],
    '14': [
        {'f': 0, 'pos': [2.77, 1.3, 0.065], 'look': [1.85, 3.1, -8.687], 'fov': 50.0},
        {'f': 44, 'pos': [2.759, 1.33, -0.04], 'look': [1.85, 3.1, -8.687], 'fov': 50.0},
        {'f': 88, 'pos': [2.748, 1.36, -0.145], 'look': [1.85, 3.1, -8.687], 'fov': 50.0},
    ],
    '15': [
        {'f': 0, 'pos': [2.891, 1.3, 0.557], 'look': [1.825, 3.1, -9.587], 'fov': 50.0},
        {'f': 44, 'pos': [2.878, 1.33, 0.436], 'look': [1.825, 3.1, -9.587], 'fov': 50.0},
        {'f': 88, 'pos': [2.866, 1.36, 0.314], 'look': [1.825, 3.1, -9.587], 'fov': 50.0},
    ],
    '16': [
        {'f': 0, 'pos': [2.72, 2.8, -0.942], 'look': [1.8, 2.575, -9.693], 'fov': 50.0},
        {'f': 44, 'pos': [2.709, 2.83, -1.047], 'look': [1.8, 2.575, -9.693], 'fov': 50.0},
        {'f': 88, 'pos': [2.698, 2.86, -1.152], 'look': [1.8, 2.575, -9.693], 'fov': 50.0},
    ],
    '17': [
        {'f': 0, 'pos': [7.44, 3.6, 8.088], 'look': [0.9, 1.0, 2.2], 'fov': 46.0},
        {'f': 44, 'pos': [7.361, 3.63, 8.018], 'look': [0.9, 1.0, 2.2], 'fov': 46.0},
        {'f': 88, 'pos': [7.283, 3.66, 7.947], 'look': [0.9, 1.0, 2.2], 'fov': 46.0},
    ],
    '18': [
        {'f': 0, 'pos': [7.937, 3.6, 5.565], 'look': [1.086, 1.0, 2.514], 'fov': 50.0},
        {'f': 44, 'pos': [7.855, 3.63, 5.528], 'look': [1.086, 1.0, 2.514], 'fov': 50.0},
        {'f': 88, 'pos': [7.773, 3.66, 5.492], 'look': [1.086, 1.0, 2.514], 'fov': 50.0},
    ],
    '19': [
        {'f': 0, 'pos': [4.481, 1.3, 2.933], 'look': [2.36, 2.47, -7.044], 'fov': 50.0},
        {'f': 44, 'pos': [4.455, 1.33, 2.813], 'look': [2.36, 2.47, -7.044], 'fov': 50.0},
        {'f': 88, 'pos': [4.43, 1.36, 2.694], 'look': [2.36, 2.47, -7.044], 'fov': 50.0},
    ],
    '20': [
        {'f': 0, 'pos': [6.639, 1.3, 4.701], 'look': [3.487, 1.038, -5.0], 'fov': 46.0},
        {'f': 44, 'pos': [6.602, 1.33, 4.584], 'look': [3.487, 1.038, -5.0], 'fov': 46.0},
        {'f': 88, 'pos': [6.564, 1.36, 4.468], 'look': [3.487, 1.038, -5.0], 'fov': 46.0},
    ],
    '21': [
        {'f': 0, 'pos': [-0.712, 4.1, -4.75], 'look': [2.58, 1.21, -0.22], 'fov': 46.0},
        {'f': 44, 'pos': [-0.672, 4.13, -4.696], 'look': [2.58, 1.21, -0.22], 'fov': 46.0},
        {'f': 88, 'pos': [-0.633, 4.16, -4.642], 'look': [2.58, 1.21, -0.22], 'fov': 46.0},
    ],
    '22': [
        {'f': 0, 'pos': [-6.241, 1.3, -6.221], 'look': [0.5, 4.064, -11.877], 'fov': 46.0},
        {'f': 44, 'pos': [-6.16, 1.33, -6.288], 'look': [0.5, 4.064, -11.877], 'fov': 46.0},
        {'f': 88, 'pos': [-6.079, 1.36, -6.356], 'look': [0.5, 4.064, -11.877], 'fov': 46.0},
    ],
}
# CAMS-END


def FACE(a, b):
    """yaw that points from `a` to `b` (0 = +Z, -90 = +X)."""
    if isinstance(b, str):
        return 0.0
    return round(math.degrees(math.atan2(-(b[0] - a[0]), b[2] - a[2])), 1)


def actor(at, facing=0.0, tag=None, look=None, **kw):
    d = {"at": list(at) if isinstance(at, (list, tuple)) else at,
         "facing": facing if isinstance(facing, str) else float(facing)}
    if tag:
        d["tag"] = tag
    if look is not None:
        d["look"] = list(look) if isinstance(look, (list, tuple)) else look
    d.update(kw)
    return d


def cam_key(f, pos, look, fov=44):
    return {"f": int(f),
            "pos": [round(float(x), 3) for x in pos],
            "look": [round(float(x), 3) for x in look],
            "fov": float(fov), "ease": "inOut"}


def shot_cam(sid, a, b, c, fov=44):
    """Solved 3-key camera from CAMS, or a radial push-in fallback."""
    cs = CAMS.get(sid)
    if cs:
        return [{"f": int(k["f"]),
                 "pos": [round(float(x), 3) for x in k["pos"]],
                 "look": [round(float(x), 3) for x in k["look"]],
                 "fov": round(float(k.get("fov", fov)), 1),
                 "ease": "inOut"} for k in cs]
    pairs = [a, b, c]
    return [cam_key(fr, pairs[i][0], pairs[i][1], fov)
            for i, fr in enumerate((0, 44, 88))]


# ---- box / prop helpers ---------------------------------------------------
def B(cx, ybot, cz, w, h, d, color=None, tex=None):
    """One blockProp box. `ybot` is the BOTTOM of the box (tester + Remotion both
    anchor boxes at their bottom), `cx`/`cz` are offsets from the prop root."""
    out = {"size": [round(float(w), 3), round(float(h), 3), round(float(d), 3)],
           "off": [round(float(cx), 3), round(float(ybot), 3), round(float(cz), 3)]}
    if tex:
        out["tex"] = tex
    else:
        out["color"] = color or "#cccccc"
    return out


def P(boxes, at=(0.0, 0.0, 0.0), keys=None, shadow=True):
    return {"path": keys or [{"f": 0, "at": [round(float(v), 3) for v in at]}],
            "boxes": boxes, "shadow": shadow}


def glyph_line(text, cx, y, z, scale, color, *, f=0, to=None, gap=None):
    """Single-character sprites so the tester's square text canvas never clips."""
    n = len(text)
    g = gap if gap is not None else round(scale * 1.12, 3)
    out = []
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        x = cx + (i - (n - 1) / 2.0) * g
        m = {"at": [round(x, 3), round(y, 3), round(z, 3)],
             "text": ch, "color": color, "scale": scale, "from": f}
        if to is not None:
            m["to"] = to
        out.append(m)
    return out


# ---- physical props -------------------------------------------------------
def tunnel_hole():
    """The one broken block: dark opening with warm lantern light and a sliver of red."""
    boxes = [
        B(0, 1.03, 0.0, 0.94, 0.94, 0.06, "#120b08"),
        B(-0.53, 1.03, 0.0, 0.11, 0.94, 0.10, "#52525a"),
        B(0.53, 1.03, 0.0, 0.11, 0.94, 0.10, "#52525a"),
        B(0, 1.96, 0.0, 1.06, 0.12, 0.10, "#5b5b62"),
        B(0, 0.93, 0.0, 1.06, 0.10, 0.10, "#4a4a50"),
        B(0, 1.12, 0.04, 0.82, 0.78, 0.02, "#7a3b16"),
        B(0, 1.24, 0.06, 0.46, 0.46, 0.02, "#ffb347"),
        B(-0.18, 1.28, 0.07, 0.16, 0.22, 0.02, "#ffe08a"),
        B(0.30, 1.12, 0.07, 0.14, 0.72, 0.02, "#b91c1c"),
        B(0.24, 1.62, 0.075, 0.10, 0.20, 0.015, "#facc15"),
    ]
    return P(boxes, at=HOLE_C)


def tunnel_plug(keys=None, at=None):
    """The wall block that rings hollow, then pops out."""
    boxes = [
        B(0, -0.47, 0.0, 0.94, 0.94, 0.40, "#73737b"),
        B(0, -0.35, 0.21, 0.74, 0.74, 0.03, "#8a8a91"),
        B(0, -0.31, 0.235, 0.56, 0.66, 0.02, "#6f6f77"),
        B(-0.10, -0.30, 0.245, 0.05, 0.52, 0.02, "#3b3b42"),
        B(0.10, -0.16, 0.245, 0.36, 0.045, 0.02, "#3b3b42"),
        B(0.22, -0.27, 0.245, 0.04, 0.30, 0.02, "#3b3b42"),
        B(-0.30, 0.20, 0.10, 0.16, 0.12, 0.30, "#65656d"),
    ]
    if keys:
        return P(boxes, keys=keys)
    return P(boxes, at=at or [0.5, 1.5, -6.78])


def plug_closed():
    return tunnel_plug(at=[0.5, 1.5, -6.78])


def plug_fallen():
    return tunnel_plug(at=PLUG_REST)


def plug_wobble(seed=0):
    dx = 0.02 if seed else -0.015
    keys = [
        {"f": 0, "at": [0.5, 1.5, -6.78]},
        {"f": 20, "at": [round(0.5 + dx, 3), 1.505, -6.762]},
        {"f": 40, "at": [round(0.5 - dx, 3), 1.495, -6.778]},
        {"f": 60, "at": [round(0.5 + dx * 0.7, 3), 1.5, -6.765]},
        {"f": 88, "at": [0.5, 1.497, -6.78]},
    ]
    return tunnel_plug(keys=keys)


def plug_pop():
    keys = [
        {"f": 0, "at": [0.5, 1.5, -6.78]},
        {"f": 8, "at": [0.5, 1.52, -6.76]},
        {"f": 18, "at": [0.55, 1.30, -6.42]},
        {"f": 28, "at": [0.55, 0.78, -6.05]},
        {"f": 38, "at": [0.55, 0.47, -5.8]},
        {"f": 88, "at": [0.55, 0.47, -5.8]},
    ]
    return tunnel_plug(keys=keys)


def rubble(x, z, seed=0):
    cols = [STONE, "#5b5b62", STONE_L]
    boxes = [
        B(0, 0, 0, 0.30, 0.24, 0.28, cols[seed % 3]),
        B(0.28, 0, 0.08, 0.22, 0.17, 0.22, cols[(seed + 1) % 3]),
        B(0.08, 0.24, 0.04, 0.20, 0.16, 0.19, cols[(seed + 2) % 3]),
    ]
    return P(boxes, at=[x, 0.0, z])


def tally_board():
    """A wooden tally board in the tunnel: three years of scratches and the count '3'."""
    boxes = [
        B(-0.38, 0.0, 0.0, 0.10, 1.18, 0.10, FRAME_D),
        B(0.38, 0.0, 0.0, 0.10, 1.18, 0.10, FRAME_D),
        B(0, 0.78, 0.0, 0.95, 0.62, 0.08, "#3a2a1c"),
        B(0, 1.40, 0.0, 0.80, 0.06, 0.11, FRAME),
        B(0, 0.73, 0.0, 0.80, 0.06, 0.11, FRAME),
        B(0, 1.42, 0.0, 0.34, 0.34, 0.06, "#3a2a1c"),
        B(-0.26, 0.88, 0.05, 0.035, 0.42, 0.02, "#e7d8b0"),
        B(-0.14, 0.88, 0.05, 0.035, 0.42, 0.02, "#e7d8b0"),
        B(-0.02, 0.88, 0.05, 0.035, 0.42, 0.02, "#e7d8b0"),
        B(0.20, 0.90, 0.05, 0.14, 0.04, 0.02, "#e7d8b0"),
    ]
    return P(boxes, at=TALLY_AT)


def tally_glyph():
    return glyph_line("3", TALLY_AT[0], 1.58, -0.30, 0.30, "#f5e6c8", f=0)


def ore_pile():
    boxes = [
        B(0, 0, 0, 0.28, 0.28, 0.28, "#7d7d84"),
        B(0.26, 0, 0.05, 0.24, 0.24, 0.24, "#6b6b72"),
        B(0.10, 0.26, 0.04, 0.20, 0.20, 0.20, STONE_L),
        B(0.10, 0.38, 0.04, 0.12, 0.10, 0.12, "#34d399"),
        B(0.26, 0.16, 0.05, 0.10, 0.10, 0.10, "#1f2937"),
        B(-0.20, 0, 0.16, 0.20, 0.16, 0.18, "#6b6b72"),
    ]
    return P(boxes, at=[0.35, 0.0, -1.15])


def ground_lantern(x=2.45, z=0.9):
    boxes = [
        B(0, 0, 0, 0.16, 0.06, 0.16, FRAME_D),
        B(0, 0.06, 0, 0.10, 0.22, 0.10, FRAME),
        B(0, 0.26, 0, 0.20, 0.26, 0.20, "#ffb347"),
        B(0, 0.30, 0.105, 0.12, 0.16, 0.02, "#ffe08a"),
        B(0, 0.52, 0, 0.24, 0.05, 0.24, FRAME_D),
    ]
    return P(boxes, at=[x, 0.0, z])


def banner_trims():
    """Gold trim + crest on the six banners already hanging in the castle sets."""
    out = []
    red = [(-4.5, -9.92), (-1.5, -9.92), (2.5, -9.92), (5.5, -9.92)]
    cyan = [(-3.5, -5.92), (4.5, -5.92)]
    for cx, z in red + cyan:
        y0 = 3.0 if (cx, z) in cyan else 2.0
        boxes = [
            B(-0.47, 0.0, 0.05, 0.07, 4.0, 0.05, GOLD_D),
            B(0.47, 0.0, 0.05, 0.07, 4.0, 0.05, GOLD_D),
            B(0, -0.04, 0.05, 1.06, 0.08, 0.07, GOLD_D),
            B(0, 3.94, 0.05, 1.06, 0.08, 0.07, GOLD_D),
            B(0, 1.78, 0.06, 0.34, 0.34, 0.04, "#e8c766"),
        ]
        out.append(P(boxes, at=[cx, y0, z]))
    return out


def chair_prop(x, z, facing=180.0):
    boxes = [
        B(0, 0.46, 0.0, 0.52, 0.08, 0.52, "#8a5a2b"),
        B(-0.22, 0.0, 0.22, 0.07, 0.46, 0.07, "#6b4420"),
        B(0.22, 0.0, 0.22, 0.07, 0.46, 0.07, "#6b4420"),
        B(-0.22, 0.0, -0.22, 0.07, 0.46, 0.07, "#6b4420"),
        B(0.22, 0.0, -0.22, 0.07, 0.46, 0.07, "#6b4420"),
        B(0, 0.54, -0.24, 0.52, 0.56, 0.07, "#8a5a2b"),
        B(0, 0.92, -0.24, 0.56, 0.09, 0.09, "#6b4420"),
    ]
    return P(boxes, keys=[{"f": 0, "at": [x, 0.0, z], "facing": facing}])


def plate_prop(x, z):
    boxes = [
        B(0, 0.0, 0.0, 0.44, 0.035, 0.44, "#f5f5f4"),
        B(0, 0.03, 0.0, 0.34, 0.02, 0.34, "#e7e5e4"),
        B(0, 0.048, 0.0, 0.16, 0.012, 0.16, GOLD),
    ]
    return P(boxes, at=[x, 1.0, z])


def cake_prop():
    """Physical cake that covers the set's 1m cake cube: board, tiers, frosting, cherries."""
    boxes = [
        B(0, 0.0, 0, 1.18, 0.04, 1.18, "#d9c08c"),
        B(0, 0.04, 0, 1.06, 1.02, 1.06, "#f6e4d3"),
        B(0, 0.70, 0, 1.08, 0.16, 1.08, "#f4a7b9"),
        B(0, 1.04, 0, 1.10, 0.10, 1.10, "#fff7ef"),
        B(-0.35, 0.92, 0.56, 0.12, 0.14, 0.03, "#fff7ef"),
        B(0.02, 0.88, 0.56, 0.12, 0.18, 0.03, "#fff7ef"),
        B(0.36, 0.93, 0.56, 0.11, 0.13, 0.03, "#fff7ef"),
        B(0.56, 0.92, -0.28, 0.03, 0.14, 0.12, "#fff7ef"),
        B(0.56, 0.88, 0.16, 0.03, 0.18, 0.12, "#fff7ef"),
        B(-0.56, 0.92, 0.20, 0.03, 0.14, 0.12, "#fff7ef"),
        B(0, 1.14, 0, 0.74, 0.20, 0.74, "#f6e4d3"),
        B(0, 1.32, 0, 0.76, 0.06, 0.76, "#fff7ef"),
        B(0, 1.38, 0, 0.46, 0.18, 0.46, "#fff7ef"),
        B(-0.12, 1.56, 0.08, 0.10, 0.10, 0.10, "#dc2626"),
        B(0.14, 1.56, -0.06, 0.10, 0.10, 0.10, "#dc2626"),
        B(0.02, 1.56, 0.15, 0.09, 0.09, 0.09, "#dc2626"),
    ]
    return P(boxes, at=CAKE_AT)


def bucket_prop(x=4.4, z=0.6):
    boxes = [
        B(0, 0, 0, 0.38, 0.36, 0.38, "#9ca3af"),
        B(0, 0.34, 0, 0.42, 0.05, 0.42, "#6b7280"),
        B(0, 0.39, 0, 0.30, 0.02, 0.30, "#38bdf8"),
        B(0, 0.42, 0, 0.04, 0.16, 0.04, "#4b5563"),
        B(0.20, 0.16, 0.16, 0.05, 0.30, 0.22, "#f8fafc"),
    ]
    return P(boxes, at=[x, 0.0, z])


def table_dressing():
    """Everything on and around the long hall table."""
    return [
        plate_prop(-2.55, -1.5),
        plate_prop(-0.68, -1.28),
        plate_prop(-0.32, -1.72),
        plate_prop(3.5, -1.5),
        chair_prop(-1.7, -0.55),
        chair_prop(1.9, -0.55),
        cake_prop(),
    ]


def nameplate_board():
    """Solid gold nameplate mounted above the throne."""
    boxes = [
        B(-1.35, -0.55, 0.0, 0.10, 0.55, 0.08, "#7c5a1a"),
        B(1.35, -0.55, 0.0, 0.10, 0.55, 0.08, "#7c5a1a"),
        B(0, 0.0, 0.0, 3.86, 1.36, 0.10, "#7c5a1a"),
        B(0, 0.06, 0.05, 3.66, 1.24, 0.08, GOLD),
        B(0, 0.14, 0.09, 3.38, 1.08, 0.05, GOLD_L),
        B(0, 1.24, 0.06, 3.84, 0.07, 0.10, "#ffe9a3"),
        B(0, 0.0, 0.06, 3.84, 0.08, 0.10, "#d4a017"),
        B(-1.88, 0.06, 0.06, 0.08, 1.22, 0.10, "#d4a017"),
        B(1.88, 0.06, 0.06, 0.08, 1.22, 0.10, "#d4a017"),
        B(-1.66, 0.16, 0.13, 0.09, 0.09, 0.04, "#8a6a1f"),
        B(1.66, 0.16, 0.13, 0.09, 0.09, 0.04, "#8a6a1f"),
        B(-1.66, 1.12, 0.13, 0.09, 0.09, 0.04, "#8a6a1f"),
        B(1.66, 1.12, 0.13, 0.09, 0.09, 0.04, "#8a6a1f"),
    ]
    return P(boxes, at=PLATE_AT)


def subplate():
    """Dark slate plaque directly under the gold nameplate."""
    boxes = [
        B(0, 0.0, 0.0, 3.36, 0.74, 0.10, "#1f2937"),
        B(0, 0.72, 0.0, 3.40, 0.06, 0.12, GOLD_D),
        B(0, -0.02, 0.0, 3.40, 0.06, 0.12, GOLD_D),
        B(-1.68, 0.0, 0.0, 0.07, 0.74, 0.12, GOLD_D),
        B(1.68, 0.0, 0.0, 0.07, 0.74, 0.12, GOLD_D),
        B(0, 0.06, 0.055, 3.16, 0.60, 0.06, "#111827"),
    ]
    return P(boxes, at=[0.5, 3.78, -11.94])


def name_glyphs(f=0):
    return glyph_line("WARLOCK_07", 0.5, 5.22, -11.79, 0.30, INK, f=f, gap=0.335)


def seen_glyphs(f=0, to=None):
    out = glyph_line("LAST SEEN", 0.5, 4.30, -11.84, 0.165, "#f8fafc", f=f, to=to, gap=0.175)
    out += glyph_line("11 YEARS AGO", 0.5, 4.03, -11.84, 0.16, "#fcd34d", f=f, to=to, gap=0.165)
    return out


def online_glyphs(f=0):
    return glyph_line("STILL ONLINE", 0.5, 4.16, -11.83, 0.20, "#4ade80", f=f, gap=0.222)


def shine_sweep():
    """Polishing glint strip that sweeps across the gold face."""
    boxes = [B(0, -0.42, 0.0, 0.14, 0.84, 0.03, "#fffbe6")]
    keys = [
        {"f": 0, "at": [-0.85, 5.22, -11.775]},
        {"f": 28, "at": [0.15, 5.22, -11.775]},
        {"f": 56, "at": [1.15, 5.22, -11.775]},
        {"f": 70, "at": [4.6, 5.22, -11.775]},
    ]
    return P(boxes, keys=keys)


def mine_entrance():
    """The mine mouth in the mountain face behind the village."""
    boxes = [
        B(0, 1.15, 0.0, 1.36, 2.10, 0.08, "#0b0f14"),
        B(0, 1.28, 0.045, 1.04, 1.72, 0.03, "#3b2416"),
        B(0, 1.25, 0.065, 0.62, 0.52, 0.02, "#ffb04a"),
        B(0, 2.02, 0.06, 0.80, 0.46, 0.02, "#1f160f"),
        B(-0.28, 2.10, 0.07, 0.12, 0.16, 0.02, "#ffe08a"),
        B(-0.80, 0.0, 0.03, 0.16, 2.45, 0.18, "#5a3d26"),
        B(0.80, 0.0, 0.03, 0.16, 2.45, 0.18, "#5a3d26"),
        B(0, 2.42, 0.03, 1.86, 0.18, 0.20, FRAME_D),
        B(0, 2.66, 0.03, 1.30, 0.30, 0.12, "#2f2115"),
        B(0, 2.74, 0.10, 0.20, 0.14, 0.03, "#e8c766"),
        B(-0.95, 0.0, 0.12, 0.30, 0.22, 0.28, STONE),
        B(0.98, 0.0, 0.10, 0.26, 0.18, 0.24, "#5b5b62"),
        B(-0.72, 0.0, 0.22, 0.20, 0.14, 0.20, STONE_L),
    ]
    return P(boxes, at=MOUTH_AT)


def house_door():
    """A real hinged plank door on the centre house that swings open toward the plaza."""
    boxes = [
        B(0.47, 0.04, 0.0, 0.90, 1.88, 0.10, tex="block/oak_planks"),
        B(0.04, 0.0, 0.0, 0.09, 1.96, 0.13, FRAME_D),
        B(0.90, 0.0, 0.0, 0.09, 1.96, 0.13, FRAME_D),
        B(0.47, 0.0, 0.0, 0.94, 0.10, 0.13, FRAME_D),
        B(0.47, 1.86, 0.0, 0.94, 0.10, 0.13, FRAME_D),
        B(0.47, 0.94, 0.0, 0.86, 0.08, 0.12, FRAME),
        B(0.78, 0.98, 0.08, 0.09, 0.09, 0.08, "#d4af37"),
    ]
    keys = [
        {"f": 0, "at": DOOR_AT, "facing": 0},
        {"f": 20, "at": DOOR_AT, "facing": 0},
        {"f": 32, "at": DOOR_AT, "facing": 35},
        {"f": 46, "at": DOOR_AT, "facing": 78},
        {"f": 88, "at": DOOR_AT, "facing": 78},
    ]
    return P(boxes, keys=keys)


def boulder_prop():
    """The 'solid rock' the villagers point at: a mossy boulder in the plaza."""
    boxes = [
        B(0, 0.0, 0, 1.05, 0.62, 1.05, "#6b7280"),
        B(0.05, 0.58, 0.02, 0.82, 0.52, 0.86, "#7b8494"),
        B(-0.05, 1.06, 0.0, 0.56, 0.38, 0.60, "#8a93a3"),
        B(0.48, 0.0, 0.15, 0.34, 0.40, 0.42, "#5b6472"),
        B(-0.20, 0.60, 0.46, 0.30, 0.16, 0.06, "#3f7d3a"),
        B(0.22, 0.16, 0.53, 0.26, 0.14, 0.05, "#356b32"),
        B(-0.06, 1.06, 0.29, 0.22, 0.10, 0.06, "#4a8a44"),
        B(0.18, 0.42, 0.53, 0.05, 0.36, 0.03, "#3b4250"),
    ]
    return P(boxes, at=BOULDER_AT)


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "friend": "server_friend_a",
        "griefer": "server_griefer",
        "owner": "server_owner",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)
    hero_tag = "Cass"

    # ============ BLOCK 1: THE TUNNEL (mine-tunnel) ============
    # 01 Cass broke into a castle nobody built -- the block is out, warm light spills through
    sb.add_shot(
        "01",
        set_name="mine-tunnel",
        subject={"at": HOLE_FOCUS, "h": 1.7},
        shot="wide",
        figs={"hero": actor([2.15, 0.0, -5.6], 50, tag=hero_tag, look=HOLE_FOCUS)},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "shock"},
                       {"kind": "point", "f": 6, "len": 24, "target": HOLE_FOCUS},
                       {"kind": "headShake", "f": 48, "len": 18}]},
        props=[{"id": "cass-pick", "item": "iron_pickaxe", "heldBy": "hero"}],
        raw={
            "blockProps": [tunnel_hole(), plug_fallen(),
                           rubble(-1.2, -6.55, 0), rubble(2.35, -6.6, 1)],
            "bursts": [{"at": [0.5, 1.5, -6.66], "f": 8, "n": 14,
                        "colors": ["#ffb347", "#ffe08a", "#f97316"],
                        "size": 0.09, "speed": 1.4},
                       {"at": [0.5, 1.5, -6.66], "f": 46, "n": 10,
                        "colors": ["#ffb347", "#ffe08a"], "size": 0.08, "speed": 1.1}],
            "cam": shot_cam("01",
                            ([0.0, 1.55, -3.25], [1.15, 1.38, -6.15]),
                            ([0.08, 1.5, -2.95], [1.15, 1.38, -6.15]),
                            ([0.16, 1.45, -2.65], [1.15, 1.38, -6.15]), 46)},
    )

    # 02 the server has a mountain behind spawn, and the mountain is hollow
    sb.add_shot(
        "02",
        set_name="surface-night",
        cut=True,
        subject={"at": [4.5, 1.8, -13.8], "h": 2.6},
        shot="high_angle",
        figs={"hero": {
            "keys": [{"f": 0, "at": [5.45, 0.0, -12.15], "facing": -8},
                     {"f": 44, "at": [5.72, 0.0, -11.72], "facing": -8},
                     {"f": 88, "at": [5.98, 0.0, -11.3], "facing": -8}],
            "tag": hero_tag,
            "look": [7.6, 1.7, -2.0],
        }},
        acts={"hero": [{"kind": "palms", "f": 8, "len": 24},
                       {"kind": "expr", "f": 4, "expr": "worried"},
                       {"kind": "headShake", "f": 44, "len": 20}]},
        raw={
            "blockProps": [mine_entrance(), rubble(3.0, -13.4, 2)],
            "bursts": [{"at": [4.5, 1.6, -13.8], "f": 10, "n": 8,
                        "colors": ["#ffb04a", "#ffe08a"], "size": 0.07, "speed": 0.9}],
            "cam": shot_cam("02",
                            ([8.7, 2.35, 5.4], [5.0, 1.75, -12.3]),
                            ([8.5, 2.3, 4.9], [5.0, 1.75, -12.3]),
                            ([8.3, 2.25, 4.4], [5.0, 1.75, -12.3]), 46)},
    )

    # 03 three years of mining and the village above still has no idea
    sb.add_shot(
        "03",
        set_name="mine-tunnel",
        cut=True,
        subject={"at": [1.0, 1.15, -0.35], "h": 1.9},
        shot="medium",
        figs={"hero": actor([2.05, 0.0, 0.95], 55, tag=hero_tag, look=[1.0, 1.2, -0.32])},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "sad"},
                       {"kind": "wipeBrow", "f": 8, "len": 22},
                       {"kind": "mine", "f": 40, "len": 26}]},
        props=[{"id": "cass-pick", "item": "iron_pickaxe", "heldBy": "hero"}],
        raw={
            "blockProps": [tally_board(), ore_pile(), ground_lantern(2.55, 1.15),
                           rubble(-1.2, 0.2, 0)],
            "worldMarks": tally_glyph(),
            "cam": shot_cam("03",
                            ([-0.4, 1.6, 2.6], [1.35, 1.15, -0.4]),
                            ([-0.28, 1.56, 2.3], [1.35, 1.15, -0.4]),
                            ([-0.16, 1.52, 2.0], [1.35, 1.15, -0.4]), 46)},
    )

    # 04 every night she cut one more block toward the noise she kept hearing
    sb.add_shot(
        "04",
        set_name="mine-tunnel",
        cut=True,
        subject={"at": HOLE_FOCUS, "h": 1.6},
        shot="three_quarter",
        figs={"hero": actor([2.18, 0.0, -5.7], 55, tag=hero_tag, look=HOLE_FOCUS)},
        acts={"hero": [{"kind": "mine", "f": 8, "len": 28},
                       {"kind": "lean", "f": 48, "len": 22}]},
        props=[{"id": "cass-pick", "item": "iron_pickaxe", "heldBy": "hero"}],
        raw={
            "blockProps": [tunnel_hole(), plug_wobble(seed=0),
                           rubble(-1.2, -6.55, 1), rubble(2.35, -6.6, 2)],
            "items": [{"item": "cobblestone", "from": [0.78, 1.62, -6.42],
                       "land": [1.55, 0.07, -5.55], "f": 16, "toss": True, "size": 0.34}],
            "bursts": [{"at": [0.5, 1.5, -6.5], "f": 10, "n": 10,
                        "colors": ["#9ca3af", "#cbd5e1"], "size": 0.07, "speed": 1.2}],
            "cam": shot_cam("04",
                            ([0.35, 1.6, -3.6], [1.15, 1.4, -6.3]),
                            ([0.44, 1.56, -3.85], [1.15, 1.4, -6.3]),
                            ([0.53, 1.52, -4.1], [1.15, 1.4, -6.3]), 46)},
    )

    # 05 then the far wall of the tunnel started ringing hollow
    sb.add_shot(
        "05",
        set_name="mine-tunnel",
        cut=True,
        subject={"at": HOLE_FOCUS, "h": 1.5},
        shot="medium",
        figs={"hero": actor([2.05, 0.0, -5.75], 55, tag=hero_tag, look=HOLE_FOCUS)},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "worried"},
                       {"kind": "knock", "f": 8, "len": 22, "target": HOLE_FOCUS},
                       {"kind": "knock", "f": 34, "len": 18, "target": HOLE_FOCUS},
                       {"kind": "lean", "f": 56, "len": 20}]},
        raw={
            "blockProps": [tunnel_hole(), plug_wobble(seed=1),
                           rubble(-1.2, -6.55, 2), rubble(2.35, -6.6, 0)],
            "bursts": [{"at": [0.5, 1.98, -6.5], "f": 10, "n": 10,
                        "colors": ["#9ca3af", "#e2e8f0"], "size": 0.06, "speed": 1.0},
                       {"at": [0.5, 1.98, -6.5], "f": 36, "n": 8,
                        "colors": ["#9ca3af", "#e2e8f0"], "size": 0.06, "speed": 0.9}],
            "cam": shot_cam("05",
                            ([0.45, 1.62, -4.25], [1.0, 1.45, -6.55]),
                            ([0.55, 1.58, -4.5], [1.0, 1.45, -6.55]),
                            ([0.65, 1.54, -4.75], [1.0, 1.45, -6.55]), 44)},
    )

    # 06 one block out, and warm air came through the hole
    sb.add_shot(
        "06",
        set_name="mine-tunnel",
        cut=True,
        subject={"at": HOLE_FOCUS, "h": 1.7},
        shot="low_angle",
        figs={"hero": actor([2.2, 0.0, -5.65], 55, tag=hero_tag, look=HOLE_FOCUS)},
        acts={"hero": [{"kind": "punch", "f": 8, "len": 22, "target": HOLE_FOCUS},
                       {"kind": "expr", "f": 16, "expr": "shock"},
                       {"kind": "lean", "f": 46, "len": 22}]},
        props=[{"id": "cass-pick", "item": "iron_pickaxe", "heldBy": "hero"}],
        raw={
            "blockProps": [tunnel_hole(), plug_pop(),
                           rubble(-1.2, -6.55, 0), rubble(2.35, -6.6, 1)],
            "bursts": [{"at": [0.5, 1.5, -6.6], "f": 20, "n": 18,
                        "colors": ["#ffb347", "#ffe08a", "#f97316"],
                        "size": 0.09, "speed": 1.6},
                       {"at": [0.55, 0.16, -5.75], "f": 38, "n": 14,
                        "colors": ["#9ca3af", "#cbd5e1"], "size": 0.07, "speed": 1.2}],
            "cam": shot_cam("06",
                            ([0.25, 1.35, -3.2], [1.1, 1.35, -6.2]),
                            ([0.36, 1.31, -3.45], [1.1, 1.35, -6.2]),
                            ([0.47, 1.27, -3.7], [1.1, 1.35, -6.2]), 46)},
    )

    # 07 not a cave. A room. Lit, and someone had been in it
    sb.add_shot(
        "07",
        set_name="mine-tunnel",
        cut=True,
        subject={"at": HOLE_FOCUS, "h": 1.5},
        shot="closeup",
        figs={"hero": actor([2.0, 0.0, -6.0], 52, tag=hero_tag, look=HOLE_FOCUS)},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "shock"},
                       {"kind": "lean", "f": 6, "len": 26},
                       {"kind": "reach", "f": 36, "len": 20, "target": HOLE_FOCUS}]},
        raw={
            "blockProps": [tunnel_hole(), plug_fallen(),
                           rubble(-1.2, -6.55, 1), rubble(2.35, -6.6, 2)],
            "bursts": [{"at": [0.5, 1.5, -6.62], "f": 4, "n": 14,
                        "colors": ["#ffb347", "#ffe08a"], "size": 0.09, "speed": 1.3}],
            "cam": shot_cam("07",
                            ([0.4, 1.68, -4.6], [0.95, 1.5, -6.65]),
                            ([0.48, 1.65, -4.82], [0.95, 1.5, -6.65]),
                            ([0.56, 1.62, -5.04], [0.95, 1.5, -6.65]), 42)},
    )

    # ============ BLOCK 2: THE HALL (castle-hall) ============
    # 08 Cass climbed through into a hall with banners still hanging straight
    sb.add_shot(
        "08",
        set_name="castle-hall",
        cut=True,
        subject={"at": [-1.5, 4.0, -10.0], "h": 4.4},
        shot="wide",
        figs={"hero": actor([-4.2, 0.0, -9.0], -55, tag=hero_tag, look=[-1.5, 4.0, -10.0])},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "shock"},
                       {"kind": "point", "f": 6, "len": 24, "target": [-1.5, 4.0, -9.95]}]},
        raw={
            "blockProps": banner_trims(),
            "bursts": [{"at": [-1.5, 4.1, -9.9], "f": 14, "n": 8,
                        "colors": ["#ffd966", "#fffbeb"], "size": 0.06, "speed": 0.8}],
            "cam": shot_cam("08",
                            ([0.9, 2.25, -3.1], [-0.6, 2.55, -9.6]),
                            ([0.75, 2.2, -3.35], [-0.6, 2.55, -9.6]),
                            ([0.6, 2.15, -3.6], [-0.6, 2.55, -9.6]), 48)},
    )

    # 09 a long table, four chairs, and no dust on the plates
    sb.add_shot(
        "09",
        set_name="castle-hall",
        cut=True,
        subject={"at": [1.2, 1.25, -1.2], "h": 2.2},
        shot="wide",
        figs={"hero": actor([3.75, 0.0, 0.35], 62, tag=hero_tag, look=TABLE_MID)},
        acts={"hero": [{"kind": "point", "f": 6, "len": 24, "target": [1.5, 1.72, -1.4]},
                       {"kind": "lean", "f": 48, "len": 22}]},
        raw={
            "blockProps": banner_trims() + table_dressing(),
            "bursts": [{"at": [-2.55, 1.1, -1.5], "f": 18, "n": 8,
                        "colors": ["#ffffff", "#e0f2fe"], "size": 0.05, "speed": 0.9},
                       {"at": [-0.68, 1.1, -1.28], "f": 24, "n": 8,
                        "colors": ["#ffffff", "#e0f2fe"], "size": 0.05, "speed": 0.9},
                       {"at": [3.5, 1.1, -1.5], "f": 30, "n": 8,
                        "colors": ["#ffffff", "#e0f2fe"], "size": 0.05, "speed": 0.9},
                       {"at": [1.5, 1.95, -1.5], "f": 38, "n": 10,
                        "colors": ["#f4a7b9", "#ffffff"], "size": 0.05, "speed": 0.9}],
            "cam": shot_cam("09",
                            ([0.9, 1.78, 4.6], [2.2, 1.32, -1.25]),
                            ([0.97, 1.74, 4.35], [2.2, 1.32, -1.25]),
                            ([1.04, 1.7, 4.1], [2.2, 1.32, -1.25]), 46)},
    )

    # 10 a cake on the table, uncut, still standing
    sb.add_shot(
        "10",
        set_name="castle-hall",
        cut=True,
        subject={"at": [1.9, 1.72, -1.35], "h": 1.7},
        shot="medium",
        figs={"hero": actor([3.55, 0.0, 0.1], 62, tag=hero_tag, look=[1.5, 1.75, -1.5])},
        acts={"hero": [{"kind": "reach", "f": 8, "len": 22, "target": [1.5, 1.65, -1.5]},
                       {"kind": "expr", "f": 26, "expr": "worried"},
                       {"kind": "lean", "f": 50, "len": 20}]},
        raw={
            "blockProps": table_dressing(),
            "bursts": [{"at": [1.5, 2.55, -1.5], "f": 14, "n": 10,
                        "colors": ["#ffffff", "#fde68a"], "size": 0.05, "speed": 0.9},
                       {"at": [1.5, 2.05, -1.0], "f": 42, "n": 8,
                        "colors": ["#f4a7b9", "#ffffff"], "size": 0.05, "speed": 0.8}],
            "cam": shot_cam("10",
                            ([1.5, 1.62, 4.0], [2.4, 1.58, -1.35]),
                            ([1.55, 1.58, 3.7], [2.4, 1.58, -1.35]),
                            ([1.6, 1.54, 3.4], [2.4, 1.58, -1.35]), 44)},
    )

    # 11 she called out. Her voice went the whole length of the hall
    echo_a = P([B(0, -0.06, 0, 0.13, 0.13, 0.13, "#e0f2fe")],
               keys=[{"f": 0, "at": [3.1, 1.65, 0.2]},
                     {"f": 18, "at": [2.6, 1.85, -3.4]},
                     {"f": 38, "at": [1.9, 2.0, -7.6]},
                     {"f": 58, "at": [0.9, 2.1, -11.4]}])
    echo_b = P([B(0, -0.05, 0, 0.10, 0.10, 0.10, "#fef3c7")],
               keys=[{"f": 0, "at": [3.35, 1.6, 0.55]},
                     {"f": 22, "at": [2.8, 1.85, -2.9]},
                     {"f": 48, "at": [1.9, 2.05, -7.4]},
                     {"f": 72, "at": [0.9, 2.15, -11.2]}])
    sb.add_shot(
        "11",
        set_name="castle-hall",
        cut=True,
        subject={"at": [1.8, 1.6, -4.6], "h": 2.3},
        shot="medium",
        figs={"hero": actor([3.75, 0.0, 0.9], 55, tag=hero_tag, look=[1.0, 2.0, -9.0])},
        acts={"hero": [{"kind": "talk", "f": 6, "len": 26},
                       {"kind": "palms", "f": 38, "len": 24}]},
        raw={
            "blockProps": table_dressing() + banner_trims() + [echo_a, echo_b],
            "bursts": [{"at": [3.0, 1.7, 0.2], "f": 6, "n": 8,
                        "colors": ["#e0f2fe", "#ffffff"], "size": 0.05, "speed": 0.8}],
            "cam": shot_cam("11",
                            ([2.7, 1.82, 5.1], [1.8, 1.62, -5.4]),
                            ([2.75, 1.78, 4.85], [1.8, 1.62, -5.4]),
                            ([2.8, 1.74, 4.6], [1.8, 1.62, -5.4]), 46)},
    )

    # 12 nobody answered, but the lanterns were all still burning
    sb.add_shot(
        "12",
        set_name="castle-hall",
        cut=True,
        subject={"at": [-3.5, 3.5, -7.5], "h": 1.8},
        shot="three_quarter",
        figs={"hero": actor([-3.1, 0.0, -2.6], -172, tag=hero_tag, look=[-3.5, 3.5, -7.5])},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "worried"},
                       {"kind": "headShake", "f": 12, "len": 20},
                       {"kind": "sigh", "f": 44, "len": 24}]},
        raw={
            "blockProps": banner_trims() + table_dressing(),
            "bursts": [{"at": [-3.5, 3.6, -5.9], "f": 12, "n": 8,
                        "colors": ["#ffd27a", "#ffe8a3"], "size": 0.05, "speed": 0.7},
                       {"at": [-3.5, 3.6, -1.9], "f": 38, "n": 8,
                        "colors": ["#ffd27a", "#ffe8a3"], "size": 0.05, "speed": 0.7}],
            "cam": shot_cam("12",
                            ([-2.0, 1.42, -10.5], [-3.05, 2.35, -5.2]),
                            ([-2.05, 1.39, -10.2], [-3.05, 2.35, -5.2]),
                            ([-2.1, 1.36, -9.9], [-3.05, 2.35, -5.2]), 44)},
    )

    # ============ BLOCK 3: THE THRONE (castle-throne) ============
    # 13 past the table, a red carpet ran to a throne made of deepslate
    sb.add_shot(
        "13",
        set_name="castle-throne",
        cut=True,
        subject={"at": [1.8, 2.1, -9.0], "h": 4.6},
        shot="wide",
        figs={"hero": {
            "keys": [{"f": 0, "at": [4.05, 0.0, -2.4], "facing": 90},
                     {"f": 44, "at": [3.65, 0.0, -2.9], "facing": 90},
                     {"f": 88, "at": [3.25, 0.0, -3.4], "facing": 90}],
            "tag": hero_tag,
            "look": [0.5, 2.2, -10.8],
        }},
        acts={"hero": [{"kind": "point", "f": 10, "len": 24, "target": [0.5, 2.6, -11.8]},
                       {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={
            "blockProps": [nameplate_board(), subplate()],
            "cam": shot_cam("13",
                            ([3.5, 1.52, 3.5], [1.6, 2.1, -8.5]),
                            ([3.42, 1.48, 3.2], [1.6, 2.1, -8.5]),
                            ([3.34, 1.44, 2.9], [1.6, 2.1, -8.5]), 48)},
    )

    # 14 above it, a nameplate in solid gold, polished weekly
    sb.add_shot(
        "14",
        set_name="castle-throne",
        cut=True,
        subject={"at": PLATE_FOCUS, "h": 1.5},
        shot="medium",
        figs={"hero": actor([3.2, 0.0, -5.6], 100, tag=hero_tag, look=PLATE_FOCUS)},
        acts={"hero": [{"kind": "reach", "f": 8, "len": 22, "target": [0.5, 5.0, -11.8]},
                       {"kind": "expr", "f": 24, "expr": "worried"},
                       {"kind": "point", "f": 52, "len": 18, "target": [0.5, 5.1, -11.8]}]},
        raw={
            "blockProps": [nameplate_board(), subplate(), shine_sweep()],
            "worldMarks": name_glyphs(f=0),
            "bursts": [{"at": [1.4, 5.2, -11.72], "f": 20, "n": 12,
                        "colors": ["#fffbeb", "#ffe9a3", "#ffd966"], "size": 0.06, "speed": 1.1},
                       {"at": [-0.4, 5.2, -11.72], "f": 50, "n": 10,
                        "colors": ["#fffbeb", "#ffe9a3"], "size": 0.06, "speed": 1.0}],
            "cam": shot_cam("14",
                            ([1.35, 2.15, -3.0], [0.9, 4.55, -11.5]),
                            ([1.45, 2.1, -3.3], [0.9, 4.55, -11.5]),
                            ([1.55, 2.05, -3.6], [0.9, 4.55, -11.5]), 44)},
    )

    # 15 the name on it was the player who owned the whole server
    sb.add_shot(
        "15",
        set_name="castle-throne",
        cut=True,
        subject={"at": PLATE_FOCUS, "h": 1.4},
        shot="three_quarter",
        figs={"hero": actor([3.15, 0.0, -7.4], 100, tag=hero_tag, look=PLATE_FOCUS)},
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "shock"},
                       {"kind": "point", "f": 8, "len": 24, "target": [0.5, 5.2, -11.8]}]},
        raw={
            "blockProps": [nameplate_board(), subplate()],
            "worldMarks": name_glyphs(f=0),
            "chatHud": {"lines": [
                {"f": 10, "sender": "SERVER", "senderColor": "#fbbf24",
                 "text": "WARLOCK_07 owns this server"},
            ]},
            "bursts": [{"at": [0.5, 5.24, -11.74], "f": 12, "n": 10,
                        "colors": ["#fffbeb", "#ffd966"], "size": 0.06, "speed": 0.9}],
            "cam": shot_cam("15",
                            ([1.1, 2.55, -4.6], [1.0, 4.72, -11.6]),
                            ([1.22, 2.5, -4.9], [1.0, 4.72, -11.6]),
                            ([1.34, 2.45, -5.2], [1.0, 4.72, -11.6]), 42)},
    )

    # 16 the player who had not logged in for eleven years
    sb.add_shot(
        "16",
        set_name="castle-throne",
        cut=True,
        subject={"at": SUB_FOCUS, "h": 1.0},
        shot="closeup",
        figs={"hero": actor([3.1, 0.0, -7.6], 100, tag=hero_tag, look=SUB_FOCUS)},
        acts={"hero": [{"kind": "point", "f": 6, "len": 18, "target": [0.5, 4.15, -11.84]},
                       {"kind": "expr", "f": 24, "expr": "sad"},
                       {"kind": "headDrop", "f": 30, "len": 22}]},
        raw={
            "blockProps": [nameplate_board(), subplate()],
            "worldMarks": name_glyphs(f=0) + seen_glyphs(f=20),
            "bursts": [{"at": [0.5, 4.15, -11.80], "f": 20, "n": 12,
                        "colors": ["#fcd34d", "#f8fafc"], "size": 0.05, "speed": 0.9}],
            "cam": shot_cam("16",
                            ([1.35, 2.62, -5.0], [0.9, 4.32, -11.7]),
                            ([1.45, 2.56, -5.25], [0.9, 4.32, -11.7]),
                            ([1.55, 2.5, -5.5], [0.9, 4.32, -11.7]), 42)},
    )

    # ============ BLOCK 4: THE VILLAGE (surface-night) ============
    # 17 Cass went up the tunnel and told the village
    sb.add_shot(
        "17",
        set_name="surface-night",
        cut=True,
        subject={"at": [0.95, 1.3, 2.1], "h": 2.0},
        shot="medium",
        speak=["hero", "friend", "griefer"],
        figs={
            "hero": actor([1.8, 0.0, 1.2], 61, tag=hero_tag, look=[0.0, 1.45, 2.2]),
            "friend": actor([0.0, 0.0, 2.2], -119, tag="Mara", look=[1.8, 1.45, 1.2]),
            "griefer": actor([0.9, 0.0, 3.2], -155, tag="Tomas", look=[1.8, 1.45, 1.2]),
        },
        acts={
            "hero": [{"kind": "talk", "f": 6, "len": 22},
                     {"kind": "palms", "f": 38, "len": 22}],
            "friend": [{"kind": "nod", "f": 16, "len": 10},
                       {"kind": "armsCrossed", "f": 30, "len": 24}],
            "griefer": [{"kind": "armsCrossed", "f": 10, "len": 28},
                        {"kind": "headShake", "f": 42, "len": 16}],
        },
        raw={
            "blockProps": [mine_entrance()],
            "chatHud": {"lines": [
                {"f": 6, "sender": "Cass", "senderColor": "#4ade80",
                 "text": "theres a castle under the mountain"},
            ]},
            "cam": shot_cam("17",
                            ([4.6, 1.95, 5.0], [0.95, 1.3, 2.1]),
                            ([4.45, 1.91, 4.72], [0.95, 1.3, 2.1]),
                            ([4.3, 1.87, 4.44], [0.95, 1.3, 2.1]), 46)},
    )

    # 18 they laughed. They said the mountain was solid rock
    sb.add_shot(
        "18",
        set_name="surface-night",
        cut=True,
        subject={"at": [0.6, 1.05, 2.35], "h": 2.1},
        shot="low_angle",
        speak=["friend", "griefer"],
        figs={
            "friend": actor([2.1, 0.0, 1.6], 40, tag="Mara", look=[0.4, 1.5, 3.6]),
            "griefer": actor([0.4, 0.0, 3.6], -140, tag="Tomas", look=[2.1, 1.45, 1.6]),
        },
        acts={
            "friend": [{"kind": "expr", "f": 4, "expr": "happy"},
                       {"kind": "knock", "f": 8, "len": 18, "target": [0.1, 0.7, 2.0]},
                       {"kind": "talk", "f": 16, "len": 22},
                       {"kind": "headShake", "f": 48, "len": 18}],
            "griefer": [{"kind": "expr", "f": 6, "expr": "happy"},
                        {"kind": "armsCrossed", "f": 6, "len": 30},
                        {"kind": "talk", "f": 26, "len": 22},
                        {"kind": "headShake", "f": 56, "len": 16}],
        },
        raw={
            "blockProps": [boulder_prop(), mine_entrance()],
            "chatHud": {"lines": [
                {"f": 10, "sender": "Mara", "senderColor": "#f472b6",
                 "text": "the mountains solid rock"},
                {"f": 32, "sender": "Tomas", "senderColor": "#60a5fa",
                 "text": "lol theres nothing down there"},
            ]},
            "bursts": [{"at": [0.22, 0.95, 2.55], "f": 12, "n": 8,
                        "colors": ["#9ca3af", "#6b7280"], "size": 0.06, "speed": 1.0}],
            "cam": shot_cam("18",
                            ([4.2, 1.92, 6.9], [1.15, 1.28, 2.45]),
                            ([4.05, 1.88, 6.55], [1.15, 1.28, 2.45]),
                            ([3.9, 1.84, 6.2], [1.15, 1.28, 2.45]), 46)},
    )

    # 19 so she walked back down and read the nameplate out loud
    sb.add_shot(
        "19",
        set_name="castle-throne",
        cut=True,
        subject={"at": [1.5, 3.2, -9.8], "h": 5.2},
        shot="medium",
        figs={"hero": {
            "keys": [{"f": 0, "at": [3.9, 0.0, -2.5], "facing": 90},
                     {"f": 44, "at": [3.6, 0.0, -3.9], "facing": 90},
                     {"f": 88, "at": [3.3, 0.0, -5.3], "facing": 90}],
            "tag": hero_tag,
            "look": PLATE_FOCUS,
        }},
        acts={"hero": [{"kind": "talk", "f": 6, "len": 26},
                       {"kind": "point", "f": 34, "len": 20, "target": [0.5, 5.15, -11.8]}]},
        raw={
            "blockProps": [nameplate_board(), subplate()],
            "worldMarks": name_glyphs(f=0) + seen_glyphs(f=0),
            "cam": shot_cam("19",
                            ([2.7, 2.0, 0.6], [1.5, 3.1, -10.5]),
                            ([2.64, 1.96, 0.35], [1.5, 3.1, -10.5]),
                            ([2.58, 1.92, 0.1], [1.5, 3.1, -10.5]), 46)},
    )

    # 20 and somewhere above her, a door opened
    sb.add_shot(
        "20",
        set_name="surface-night",
        cut=True,
        subject={"at": [3.45, 1.15, -4.35], "h": 2.0},
        shot="medium",
        speak=["owner"],
        figs={"owner": {
            "keys": [{"f": 0, "at": [3.5, 0.0, -6.0], "facing": 0},
                     {"f": 34, "at": [3.5, 0.0, -4.85], "facing": 0},
                     {"f": 88, "at": [3.5, 0.0, -4.85], "facing": 0}],
            "tag": "Caretaker",
            "look": [3.3, 1.5, -1.0],
        }},
        acts={"owner": [{"kind": "lift", "f": 36, "len": 22},
                        {"kind": "nod", "f": 62, "len": 12}]},
        props=[{"id": "caretaker-lantern", "item": "lantern", "heldBy": "owner"}],
        raw={
            "blockProps": [house_door()],
            "bursts": [{"at": [3.5, 1.35, -4.05], "f": 30, "n": 14,
                        "colors": ["#ffd27a", "#ffe8a3"], "size": 0.06, "speed": 1.1},
                       {"at": [3.5, 1.15, -4.1], "f": 60, "n": 10,
                        "colors": ["#ffd27a", "#ffe8a3"], "size": 0.05, "speed": 0.8}],
            "cam": shot_cam("20",
                            ([1.3, 1.75, 2.2], [3.4, 1.15, -4.7]),
                            ([1.36, 1.72, 1.95], [3.4, 1.15, -4.7]),
                            ([1.42, 1.69, 1.7], [3.4, 1.15, -4.7]), 44)},
    )

    # 21 the castle had been waiting, and it had been kept clean
    sb.add_shot(
        "21",
        set_name="castle-hall",
        cut=True,
        subject={"at": [2.3, 1.35, -0.8], "h": 2.2},
        shot="wide",
        speak=["owner"],
        figs={"owner": actor([3.5, 0.0, 0.6], 180, tag="Caretaker", look=[3.5, 1.12, -1.45])},
        acts={"owner": [{"kind": "expr", "f": 4, "expr": "happy"},
                        {"kind": "reach", "f": 8, "len": 22, "target": [3.5, 1.05, -1.5]},
                        {"kind": "place", "f": 38, "len": 18, "target": [3.5, 1.05, -1.5]},
                        {"kind": "nod", "f": 62, "len": 12}]},
        raw={
            "blockProps": table_dressing() + [bucket_prop(4.4, 0.6)],
            "bursts": [{"at": [3.5, 1.12, -1.5], "f": 16, "n": 10,
                        "colors": ["#ffffff", "#e0f2fe"], "size": 0.05, "speed": 0.9},
                       {"at": [1.5, 2.55, -1.5], "f": 28, "n": 10,
                        "colors": ["#ffffff", "#fde68a"], "size": 0.05, "speed": 0.9},
                       {"at": [-0.68, 1.12, -1.28], "f": 46, "n": 8,
                        "colors": ["#ffffff", "#e0f2fe"], "size": 0.05, "speed": 0.9}],
            "cam": shot_cam("21",
                            ([2.2, 2.0, -4.6], [2.5, 1.3, -0.6]),
                            ([2.28, 1.96, -4.35], [2.5, 1.3, -0.6]),
                            ([2.36, 1.92, -4.1], [2.5, 1.3, -0.6]), 46)},
    )

    # 22 by someone who never left. Subscribe
    sb.add_shot(
        "22",
        set_name="castle-throne",
        cut=True,
        subject={"at": [0.5, 3.4, -11.7], "h": 4.4},
        shot="low_angle",
        speak=["owner"],
        figs={"owner": actor(THRONE_AT, 0, tag="Caretaker", look=[0.5, 2.9, -1.5])},
        acts={"owner": [{"kind": "sit", "f": 0, "len": 89},
                        {"kind": "nod", "f": 22, "len": 16},
                        {"kind": "expr", "f": 30, "expr": "happy"},
                        {"kind": "wave", "f": 46, "len": 22}]},
        raw={
            "blockProps": [nameplate_board(), subplate()],
            "worldMarks": name_glyphs(f=0) + seen_glyphs(f=0, to=25) + online_glyphs(f=26),
            "bursts": [{"at": [0.5, 5.22, -11.74], "f": 8, "n": 10,
                        "colors": ["#fffbeb", "#ffe9a3"], "size": 0.06, "speed": 0.9},
                       {"at": [0.5, 4.16, -11.80], "f": 26, "n": 14,
                        "colors": ["#4ade80", "#bbf7d0"], "size": 0.06, "speed": 1.0}],
            "endToast": {"f": 44, "text": "Subscribed"},
            "cam": shot_cam("22",
                            ([0.5, 2.65, -1.6], [0.5, 3.55, -11.9]),
                            ([0.5, 2.62, -1.85], [0.5, 3.55, -11.9]),
                            ([0.5, 2.59, -2.1], [0.5, 3.55, -11.9]), 46)},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
