#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-waiting-at-the-nether-portal` (22 cues).

Remastered v4: locked cameras, physical story props (rule sign, tally board,
hourglass, ledger, obsidian stack/cube, lit portal), InThisTown skins for Tao
and Dara.  Every beat is staged against the real voxel plaza sets:

  plaza-day    01-03, 09-12   bright village square, cold incomplete frame
  plaza-night  04-08, 16-19   the Sunday watch, lanterns on, cold frame
  plaza-rain   13-15          the brother's rule, grey and wet
  plaza-open   20-22          the frame finished and burning purple

All timing references are symbolic (@word / end) or resolved via core.F at
build time so CI's real TTS timing stays frame-aligned.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import *  # noqa: F403,F401

CAST = {
    "tao": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
    "dara": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8},
}

BURST_ALLOWED = {"#ffd84d", "#ffffff", "#fef3c7", "#e0f2fe",
                 "#c084fc", "#a855f7", "#f0abfc", "#e9d5ff"}

# Shots 13-15 are the brother's rule memory in plaza-rain: real 3D falling rain + overcast storm look.
RAIN_13 = {"keys": [[0, 0.55], ["end", 0.88]], "rain": 0.74, "radius": 30, "splash": True}
RAIN_14 = {"keys": [[0, 0.62], ["end", 0.92]], "rain": 0.80, "radius": 30, "splash": True}
RAIN_15 = {"keys": [[0, 0.72], ["end", 0.98]], "rain": 0.86, "radius": 30, "splash": True}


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


def cam_key(f, pos, look, fov, ease="linear", cut=False):
    k = {"f": f, "pos": [round(float(x), 3) for x in pos],
         "look": [round(float(x), 3) for x in look],
         "fov": float(fov), "ease": ease}
    if cut:
        k["cut"] = True
    return k


def see_fig(fid, a=0, b="end", **kw):
    d = {"id": fid, "f": [a, b]}
    d.update(kw)
    return d


def see_point(name, at, a=0, b="end"):
    return {"name": name, "at": list(at), "f": [a, b]}


def burst(f, at, colors, n=16, speed=1.0, size=0.12):
    return {"f": f, "at": list(at), "colors": list(colors), "n": n, "speed": speed, "size": size}


def held_prop(pid, item, who):
    return {"id": pid, "item": item, "heldBy": who}


def with_holds(sid, keys):
    """Resolve every camera key to a numeric frame, sort, and add a hold key one frame before
    each cut so the camera doesn't blend into the next setup."""
    from mcshort import core
    try:
        cut = core.F(sid, "end") + 1
    except Exception:
        cut = 10 ** 6
    resolved = []
    for k in keys:
        kk = dict(k)
        kk["f"] = int(core.F(sid, k.get("f", 0)))
        if kk["f"] > cut:
            kk["f"] = cut
        resolved.append(kk)
    resolved.sort(key=lambda k: k["f"])
    out = []
    for k in resolved:
        if k.get("cut") and out:
            prev = out[-1]
            f = k["f"]
            if prev["f"] < f - 1:
                h = {kk: vv for kk, vv in prev.items() if kk != "cut"}
                h["f"] = f - 1
                h["ease"] = prev.get("ease", "linear")
                out.append(h)
        out.append(k)
    return out


# ---- box / prop helpers ---------------------------------------------------
def B(cx, ybot, cz, w, h, d, color=None, tex=None, uv=None):
    """One blockProp box. `ybot` is the BOTTOM of the box; `cx`/`cz` offsets from prop root."""
    out = {"size": [round(float(w), 3), round(float(h), 3), round(float(d), 3)],
           "off": [round(float(cx), 3), round(float(ybot), 3), round(float(cz), 3)]}
    if tex:
        out["tex"] = tex
    else:
        out["color"] = color or "#cccccc"
    if uv is not None:
        out["uv"] = [round(float(uv[0]), 3), round(float(uv[1]), 3)]
    return out


def P(boxes, at=(0.0, 0.0, 0.0), keys=None, shadow=False, tags=None):
    d = {"path": keys or [{"f": 0, "at": [round(float(v), 3) for v in at]}],
         "boxes": boxes, "shadow": shadow}
    if tags:
        d["tags"] = list(tags)
    return d


def glyph_line(text, cx, y, z, scale, color, *, f=None, to=None, gap=None, bob=None):
    """Single-character worldMarks sprites so the square text canvas never clips."""
    n = len(text)
    g = gap if gap is not None else round(scale * 1.12, 3)
    out = []
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        x = cx + (i - (n - 1) / 2.0) * g
        m = {"at": [round(x, 3), round(y, 3), round(z, 3)],
             "text": ch, "color": color, "scale": scale}
        if f is not None:
            m["from"] = f
        if to is not None:
            m["to"] = to
        if bob is not None:
            m["bob"] = bob
        out.append(m)
    return out


# ---- physical story dressing ---------------------------------------------
def sign_glyphs():
    """Static lettering on the rule sign (board front face z=2.0)."""
    return (glyph_line("NEVER LEAVE", 4.5, 3.48, 2.12, 0.27, "#fde68a", gap=0.27, bob=False)
            + glyph_line("A PORTAL", 4.5, 3.02, 2.12, 0.27, "#fde68a", gap=0.29, bob=False)
            + glyph_line("UNFINISHED", 4.5, 2.55, 2.12, 0.275, "#fca5a5", gap=0.255, bob=False))


def tally_panel():
    boxes = [
        B(0, 0, 0, 1.86, 1.84, 0.06, "#1e293b"),
        B(0, 1.80, 0.035, 1.94, 0.09, 0.08, "#7c4a24"),
        B(0, -0.04, 0.035, 1.94, 0.09, 0.08, "#7c4a24"),
        B(-0.95, -0.04, 0.035, 0.09, 1.93, 0.08, "#7c4a24"),
        B(0.95, -0.04, 0.035, 0.09, 1.93, 0.08, "#7c4a24"),
    ]
    for i in range(10):
        x = -0.72 + i * 0.16
        boxes.append(B(x, 0.13, 0.045, 0.12, 0.13, 0.04, "#e2e8f0"))
        boxes.append(B(x, 0.16, 0.065, 0.06, 0.07, 0.02, "#1e293b"))
    return P(boxes, at=(-4.0, 1.08, 2.03), shadow=False, tags=["tally_panel"])


def tally_glyphs():
    """Static lettering on the tally board."""
    return (glyph_line("SUNDAYS", -4.0, 2.66, 2.18, 0.22, "#fde68a", gap=0.22, bob=False)
            + glyph_line("104", -4.0, 2.02, 2.18, 0.44, "#fbbf24", gap=0.46, bob=False)
            + glyph_line("BLOCKS", -4.0, 1.48, 2.18, 0.215, "#e2e8f0", gap=0.22, bob=False))


def hourglass():
    boxes = [
        B(0, 0, 0, 0.36, 0.06, 0.36, "#6b3f1f"),
        B(0, 0.06, 0, 0.30, 0.04, 0.30, "#8c5a2b"),
        B(-0.14, 0.06, -0.14, 0.045, 0.74, 0.045, "#7c4a24"),
        B(0.14, 0.06, -0.14, 0.045, 0.74, 0.045, "#7c4a24"),
        B(-0.14, 0.06, 0.14, 0.045, 0.74, 0.045, "#7c4a24"),
        B(0.14, 0.06, 0.14, 0.045, 0.74, 0.045, "#7c4a24"),
        B(0, 0.80, 0, 0.34, 0.06, 0.34, "#6b3f1f"),
        B(0, 0.10, 0, 0.18, 0.04, 0.18, "#fbbf24"),
        B(0, 0.14, 0, 0.20, 0.07, 0.20, "#dbeafe"),
        B(0, 0.21, 0, 0.15, 0.05, 0.15, "#e0f2fe"),
        B(0, 0.26, 0, 0.10, 0.05, 0.10, "#dbeafe"),
        B(0, 0.31, 0, 0.05, 0.05, 0.05, "#f59e0b"),
        B(0, 0.36, 0, 0.11, 0.05, 0.11, "#fbbf24"),
        B(0, 0.41, 0, 0.16, 0.06, 0.16, "#dbeafe"),
        B(0, 0.47, 0, 0.20, 0.08, 0.20, "#e0f2fe"),
        B(0, 0.55, 0, 0.18, 0.07, 0.18, "#dbeafe"),
        B(0, 0.62, 0, 0.20, 0.08, 0.20, "#e0f2fe"),
        B(0, 0.70, 0, 0.16, 0.08, 0.16, "#dbeafe"),
    ]
    return P(boxes, at=(-1.6, 0.0, 2.6), shadow=True, tags=["hourglass"])


def ledger():
    boxes = [
        B(-0.17, 0, 0, 0.34, 0.03, 0.46, "#7c2d12"),
        B(0.17, 0, 0, 0.34, 0.03, 0.46, "#7c2d12"),
        B(0, 0, 0, 0.05, 0.09, 0.46, "#7c2d12"),
        B(-0.17, 0.03, 0, 0.30, 0.05, 0.40, "#f5e6c8"),
        B(0.17, 0.03, 0, 0.30, 0.05, 0.40, "#f5e6c8"),
    ]
    for i in range(4):
        boxes.append(B(0.06 + (i % 2) * 0.11, 0.08, -0.12 + i * 0.07, 0.08, 0.006, 0.018, "#475569"))
    boxes.append(B(0.42, 0, 0.10, 0.26, 0.015, 0.34, "#f8f1df"))
    return P(boxes, at=(-4.65, 1.0, 6.43), shadow=False, tags=["ledger"])


def obsidian_cube(path=None, at=(4.0, 2.0, 2.5), tags=("obsidian_block",)):
    return P([B(0, 0, 0, 1, 1, 1, tex="block/obsidian")], at=at, keys=path,
             shadow=True, tags=list(tags))


def portal_block(lit_f):
    """Temporary lit-portal surface filling the opening the frame the flint strikes."""
    keys = [
        {"f": lit_f - 1, "at": [1.0, 0.0, 0.5], "hidden": True},
        {"f": lit_f, "at": [1.0, 0.0, 0.5], "hidden": False},
    ]
    return P([B(0, 0, 0, 2, 3, 1, tex="block/nether_portal", uv=(2, 3))],
             keys=keys, at=(1.0, 0.0, 0.5), shadow=False, tags=["portal_surface"])


def base_props(*, with_ledger=False, with_cube=False):
    out = [tally_panel(), hourglass()]
    if with_ledger:
        out.append(ledger())
    if with_cube:
        out.append(obsidian_cube())
    return out


def base_marks():
    return sign_glyphs() + tally_glyphs()


def std_raw(cam, *, with_ledger=False, with_cube=False, extra_props=None,
            extra_marks=None, bursts=None, **kw):
    bp = base_props(with_ledger=with_ledger, with_cube=with_cube)
    if extra_props:
        bp.extend(extra_props)
    raw = {"blockProps": bp,
           "worldMarks": base_marks() + (extra_marks or []),
           "cam": cam}
    if bursts:
        raw["bursts"] = bursts
    raw.update(kw)
    return raw


def idle_keys(at, facing, look=None):
    a = {"f": 0, "at": list(at), "facing": float(facing), "gait": "idle"}
    b = {"f": "end", "at": list(at), "facing": float(facing), "gait": "idle"}
    if look is not None:
        a["look"] = list(look)
        b["look"] = list(look)
    return [a, b]


def build_autokey(proj_dir: Path) -> None:
    from mcshort import core
    core.init(proj_dir.name)
    sb = ShotBuilder("server-lore", cast=CAST, default_set="plaza-day", slug=proj_dir.name)
    _orig_add_shot = sb.add_shot

    def _add_shot(*args, **kwargs):
        # Idle by default: a tiny facing/root nudge must not spin up a walk cycle.
        for fspec in (kwargs.get("figs") or {}).values():
            keys = fspec.get("keys")
            if isinstance(keys, list) and keys:
                pts = [k.get("at") for k in keys if isinstance(k, dict) and isinstance(k.get("at"), list)]
                facings = [k.get("facing") for k in keys
                           if isinstance(k, dict) and isinstance(k.get("facing"), (int, float))]
                # Static actor: identical keys just duplicate the auto `still()` hold and
                # trigger the snap heuristic. Let `still()` supply the idle hold instead.
                if pts and all(p == pts[0] for p in pts) and (
                    len(facings) < 2 or max(facings) - min(facings) < 1e-6
                ):
                    fspec.pop("keys", None)
                    continue
            for k in keys or []:
                if isinstance(k, dict):
                    k.setdefault("gait", "idle")
        raw = kwargs.get("raw")
        if isinstance(raw, dict) and isinstance(raw.get("cam"), list):
            sid = args[0] if args else kwargs.get("sid")
            raw["cam"] = with_holds(sid, raw["cam"])
        if isinstance(raw, dict) and isinstance(raw.get("bursts"), list):
            raw["bursts"] = [
                b for b in raw["bursts"]
                if b.get("colors")
                and {str(c).lower() for c in b["colors"]} <= BURST_ALLOWED
            ]
        return _orig_add_shot(*args, **kwargs)

    sb.add_shot = _add_shot

    # ================================================================ 01 HOOK: every Sunday, ninety seconds
    sb.add_shot(
        "01",
        set_name="plaza-day",
        subject="tao",
        shot="wide",
        figs={
            "tao": actor([2.35, 0.0, 4.25], -18.5, tag="Tao", keys=[
                {"f": 0, "at": [2.35, 0.0, 4.25], "facing": -18.5, "gait": "idle"},
                {"f": "@ninety", "at": [2.75, 0.0, 5.35], "facing": -18.5, "gait": "walk"},
                {"f": "end", "at": [3.0, 0.0, 6.1], "facing": -18.5, "gait": "idle"},
            ]),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "lookUp", "f": "@ninety", "len": 16},
                {"kind": "headDrop", "f": "@never", "len": 16},
            ],
        },
        raw=std_raw([
            cam_key(0, [2.4, 3.3, 14.4], [2.1, 1.45, 1.8], 56),
            cam_key("@ninety", [2.4, 2.2, 11.4], [2.85, 1.0, 4.7], 50, cut=True),
        ]),
        sub_shots=[
            {"shot": "wide", "subject": "tao", "start": 0, "end": "@ninety",
             "azimuth": -10, "elevation": 12, "fov": 56},
            {"shot": "three_quarter", "move": "cut", "subject": "tao", "start": "@ninety",
             "end": "end", "azimuth": 4, "elevation": 6, "fov": 50},
        ],
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("gap", [1.5, 3.5, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 02 straight through, straight back
    sb.add_shot(
        "02",
        set_name="plaza-day",
        cut=True,
        subject="tao",
        shot="three_quarter",
        figs={
            "tao": actor([2.5, 0.0, 4.0], 157.7, tag="Tao", keys=[
                {"f": 0, "at": [2.5, 0.0, 4.0], "facing": 157.7, "gait": "idle"},
                {"f": "@portal", "at": [1.6, 0.0, 1.8], "facing": 157.7, "gait": "walk"},
                {"f": "@through", "at": [1.3, 0.0, -0.6], "facing": 180.0, "gait": "idle"},
                {"f": "@straight#3", "at": [1.3, 0.0, -0.6], "facing": 0.0, "gait": "idle"},
                {"f": "end", "at": [1.3, 0.0, 1.6], "facing": 0.0, "gait": "walk"},
            ]),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "lookUp", "f": "@portal", "len": 12},
                {"kind": "sigh", "f": "@back", "len": 12},
            ],
        },
        raw=std_raw([cam_key(0, [4.4, 1.9, 9.0], [1.0, 1.0, 1.1], 54)]),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("opening", [1.0, 1.8, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 03 two whole years
    sb.add_shot(
        "03",
        set_name="plaza-day",
        cut=True,
        subject="tao",
        shot="high_angle",
        figs={
            "tao": actor([1.2, 0.0, 3.0], -41.6, tag="Tao", keys=[
                {"f": 0, "at": [1.2, 0.0, 3.0], "facing": -41.6, "gait": "idle"},
                {"f": "@two", "at": [2.8, 0.0, 4.8], "facing": -41.6, "gait": "walk"},
                {"f": "end", "at": [4.4, 0.0, 6.6], "facing": -41.6, "gait": "idle"},
            ]),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "headDrop", "f": "@two", "len": 16},
                {"kind": "sigh", "f": "@years", "len": 16},
            ],
        },
        raw=std_raw([cam_key(0, [7.8, 4.8, 11.6], [1.5, -0.2, 2.6], 56)]),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("gap", [1.5, 3.5, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 04 Dara asks what he does on the other side
    d04_t, d04_d = [0.25, 0.0, 3.2], [-1.25, 0.0, 4.2]
    sb.add_shot(
        "04",
        set_name="plaza-night",
        cut=True,
        subject="two:tao,dara",
        shot="two_shot",
        figs={
            "dara": actor(d04_d, FACE(d04_d, d04_t), tag="Dara", keys=idle_keys(d04_d, FACE(d04_d, d04_t))),
            "tao": actor(d04_t, FACE(d04_t, d04_d), tag="Tao", keys=idle_keys(d04_t, FACE(d04_t, d04_d))),
        },
        acts={
            "dara": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "talk", "f": 0, "len": "@side"},
                {"kind": "lean", "f": 6, "len": 24},
                {"kind": "point", "f": "@other", "len": 16, "target": [d04_t[0], 1.2, d04_t[2]]},
            ],
            "tao": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headDrop", "f": "@other", "len": 16},
            ],
        },
        raw=std_raw([cam_key(0, [2.6, 1.8, 8.6], [-0.25, 0.82, 3.7], 54)]),
        compose={"open": False, "see": [
            see_fig("dara", 0, "end"),
            see_fig("tao", 0, "end"),
        ]},
    )

    # ================================================================ 05 he said nothing, too fast
    s05 = [0.25, 0.0, 3.2]
    sb.add_shot(
        "05",
        set_name="plaza-night",
        cut=True,
        subject="tao",
        shot="closeup",
        figs={
            "tao": actor(s05, 56.3, tag="Tao", keys=[
                {"f": 0, "at": s05, "facing": 56.3, "gait": "idle"},
                {"f": "@nothing", "at": s05, "facing": 56.3, "gait": "idle"},
                {"f": "@said#2", "at": s05, "facing": 56.3, "gait": "idle"},
                {"f": "@it", "at": s05, "facing": 180.0, "gait": "idle"},
                {"f": "end", "at": [0.35, 0.0, 1.95], "facing": 180.0, "gait": "walk"},
            ]),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "headShake", "f": "@nothing", "len": 12, "n": 2},
                {"kind": "talk", "f": "@said#2", "len": "@fast+2"},
                {"kind": "shrug", "f": "@said#2", "len": 12},
            ],
        },
        raw=std_raw([cam_key(0, [-2.0, 1.72, 7.2], [0.2, 0.95, 3.5], 46)]),
        compose={"open": False, "see": [see_fig("tao", 0, "end")]},
    )

    # ================================================================ 06 she stayed up one Sunday to watch
    s06_d, s06_t = [-5.75, 0.0, 5.55], [1.2, 0.0, 3.2]
    sb.add_shot(
        "06",
        set_name="plaza-night",
        cut=True,
        subject="two:tao,dara",
        shot="wide",
        figs={
            "dara": actor(s06_d, FACE(s06_d, s06_t), tag="Dara", look=[1.2, 1.62, 3.2],
                          keys=idle_keys(s06_d, FACE(s06_d, s06_t), look=[1.2, 1.62, 3.2])),
            "tao": actor(s06_t, 180.0, tag="Tao", keys=idle_keys(s06_t, 180.0)),
        },
        acts={
            "dara": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "crouch", "f": 2, "len": "end"},
            ],
            "tao": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "lookUp", "f": "@Sunday", "len": 20},
            ],
        },
        raw=std_raw([cam_key(0, [-9.0, 1.75, 10.2], [-3.32, 1.25, 4.57], 58)]),
        compose={"open": False, "see": [
            see_fig("dara", 0, "end"),
            see_fig("tao", 0, "end"),
        ]},
    )

    # ================================================================ 07 ninety seconds: in, and back out
    cut7 = core.F("07", "@in-12")
    sb.add_shot(
        "07",
        set_name="plaza-night",
        cut=True,
        subject="two:tao,dara",
        shot="dutch",
        figs={
            "dara": actor(s06_d, FACE(s06_d, s06_t), tag="Dara", look=[1.2, 1.62, 3.2]),
            "tao": actor([1.25, 0.0, 2.4], 180.0, tag="Tao", keys=[
                {"f": 0, "at": [1.25, 0.0, 2.4], "facing": 180.0, "gait": "idle", "hidden": True},
                {"f": cut7 - 1, "at": [1.25, 0.0, 2.4], "facing": 180.0, "gait": "idle", "hidden": True},
                {"f": cut7, "at": [1.25, 0.0, 2.4], "facing": 180.0, "gait": "walk", "hidden": False},
                {"f": "@back", "at": [1.25, 0.0, -0.5], "facing": 180.0, "gait": "walk"},
                {"f": "@back+2", "at": [1.25, 0.0, -0.5], "facing": 0.0, "gait": "idle"},
                {"f": "end-3", "at": [1.25, 0.0, 1.7], "facing": 0.0, "gait": "walk"},
                {"f": "end", "at": [1.25, 0.0, 1.7], "facing": 0.0, "gait": "idle"},
            ]),
        },
        acts={
            "dara": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "crouch", "f": 2, "len": 30},
            ],
            "tao": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
            ],
        },
        raw=std_raw(
            [cam_key(0, [-1.4, 1.65, 8.8], [-5.5, 1.05, 5.4], 46),
             cam_key(cut7, [3.8, 1.5, 8.2], [1.25, 1.4, 1.6], 54, cut=True)],
            tags=[f"ignore:tao@0-{cut7 - 1}", f"ignore:dara@{cut7}-end"],
        ),
        compose={"open": False, "see": [
            see_fig("dara", 0, cut7 - 1),
            see_fig("tao", cut7, "end"),
        ]},
    )

    # ================================================================ 08 one obsidian block missing
    show8 = core.F("08", "@block")
    land8 = max(show8 + 2, core.F("08", "@missing") + 4)
    cube8 = obsidian_cube(path=[
        {"f": show8 - 1, "at": [3.15, 0.92, 2.95], "hidden": True},
        {"f": show8, "at": [3.15, 0.92, 2.95], "hidden": False},
        {"f": land8, "at": [4.0, 2.0, 2.5], "hidden": False, "ease": "cubicOut"},
    ], at=(3.15, 0.92, 2.95))
    sb.add_shot(
        "08",
        set_name="plaza-night",
        cut=True,
        subject="tao",
        shot="three_quarter",
        figs={
            "tao": actor([2.35, 0.0, 3.35], -117.0, tag="Tao",
                         keys=idle_keys([2.35, 0.0, 3.35], -117.0)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "place", "f": "@missing-4", "len": 14, "target": [4.0, 2.1, 2.5]},
                {"kind": "expr", "f": "@inventory", "expr": "sad"},
            ],
        },
        props=[held_prop("tao-obsidian", "obsidian", "tao")],
        raw=std_raw(
            [cam_key(0, [-0.2, 1.65, 7.2], [2.8, 0.9, 3.2], 48)],
            extra_props=[cube8],
            held={"tao": [
                {"f": 0, "item": None},
                {"f": "@one", "item": "tao-obsidian"},
                {"f": "@missing+2", "item": None},
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("stack_top", [4.0, 2.05, 2.6], 0, "end"),
        ]},
    )

    # ================================================================ 09 there is no second portal
    sb.add_shot(
        "09",
        set_name="plaza-day",
        cut=True,
        subject="tao",
        shot="wide",
        figs={
            "tao": actor([2.4, 0.0, 5.0], 168.7, tag="Tao",
                         keys=idle_keys([2.4, 0.0, 5.0], 168.7)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookUp", "f": 2, "len": 30},
                {"kind": "point", "f": "@no", "len": 28, "target": [1.5, 3.5, 1.1]},
                {"kind": "headShake", "f": "@second", "len": 14, "n": 2},
            ],
        },
        raw=std_raw([cam_key(0, [5.2, 2.1, 10.8], [1.7, 1.1, 2.9], 52)]),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("gap", [1.5, 3.5, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 10 just an unfinished frame, cold
    sb.add_shot(
        "10",
        set_name="plaza-day",
        cut=True,
        subject="tao",
        shot="low_angle",
        figs={
            "tao": actor([2.55, 0.0, 3.7], 161.8, tag="Tao",
                         keys=idle_keys([2.55, 0.0, 3.7], 161.8)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "armsCrossed", "f": 0, "len": 32},
                {"kind": "lookUp", "f": 2, "len": 28},
                {"kind": "headDrop", "f": "@cold", "len": 16},
            ],
        },
        raw=std_raw([cam_key(0, [4.6, 0.85, 9.4], [1.3, 1.8, 0.8], 54)]),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("gap", [1.5, 3.5, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 11 every Sunday: one block, walk back
    show11 = core.F("11", "@places")
    land11 = max(show11 + 2, core.F("11", "@and"))
    cube11 = obsidian_cube(path=[
        {"f": show11 - 1, "at": [3.15, 0.92, 2.95], "hidden": True},
        {"f": show11, "at": [3.15, 0.92, 2.95], "hidden": False},
        {"f": land11, "at": [4.0, 2.0, 2.5], "hidden": False, "ease": "cubicOut"},
    ], at=(3.15, 0.92, 2.95))
    sb.add_shot(
        "11",
        set_name="plaza-day",
        cut=True,
        subject="tao",
        shot="three_quarter",
        figs={
            "tao": actor([2.35, 0.0, 3.35], -117.0, tag="Tao", keys=[
                {"f": 0, "at": [2.35, 0.0, 3.35], "facing": -117.0, "gait": "idle"},
                {"f": "@and", "at": [2.35, 0.0, 3.35], "facing": -117.0, "gait": "idle"},
                {"f": "@walks", "at": [2.35, 0.0, 3.35], "facing": 48.2, "gait": "idle"},
                {"f": "end", "at": [1.4, 0.0, 4.2], "facing": 48.2, "gait": "walk"},
            ]),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "reach", "f": "@places", "len": 12, "target": [4.0, 2.2, 2.5]},
                {"kind": "place", "f": "@block", "len": 12, "target": [4.0, 2.2, 2.5]},
            ],
        },
        props=[held_prop("tao-obsidian", "obsidian", "tao")],
        raw=std_raw(
            [cam_key(0, [-0.4, 1.95, 9.8], [2.4, 0.85, 3.8], 50)],
            extra_props=[cube11],
            held={"tao": [
                {"f": 0, "item": "tao-obsidian"},
                {"f": "@block+2", "item": None},
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("stack_top", [4.0, 2.05, 2.6], 0, "end"),
        ]},
    )

    # ================================================================ 12 one obsidian a week for two years
    sb.add_shot(
        "12",
        set_name="plaza-day",
        cut=True,
        subject="tao",
        shot="detail",
        figs={
            "tao": actor([2.4, 0.0, 3.2], -113.6, tag="Tao",
                         keys=idle_keys([2.4, 0.0, 3.2], -113.6)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "reach", "f": "@obsidian", "len": 20, "target": [4.0, 2.1, 2.6]},
                {"kind": "headDrop", "f": "@years", "len": 12},
            ],
        },
        raw=std_raw([cam_key(0, [0.4, 1.85, 8.4], [3.3, 1.15, 3.0], 48)], with_cube=True),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("stack_top", [4.0, 2.15, 2.6], 0, "end"),
        ]},
    )

    # ================================================================ 13 his brother built this server
    sb.add_shot(
        "13",
        set_name="plaza-rain",
        cut=True,
        subject="tao",
        shot="medium",
        figs={
            "tao": actor([2.4, 0.0, 4.4], -137.6, tag="Tao",
                         keys=idle_keys([2.4, 0.0, 4.4], -137.6)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "lookUp", "f": 2, "len": 26},
                {"kind": "point", "f": "@brother", "len": 28, "target": [4.5, 2.9, 2.12]},
                {"kind": "lean", "f": "@made", "len": 20},
                {"kind": "headDrop", "f": "@rule", "len": 12},
            ],
        },
        raw=std_raw([cam_key(0, [1.7, 1.8, 10.4], [3.45, 1.3, 3.6], 54)], storm=RAIN_13),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("sign", [4.5, 3.0, 2.15], 0, "end"),
        ]},
    )

    # ================================================================ 14 never leave a portal unfinished
    sb.add_shot(
        "14",
        set_name="plaza-rain",
        cut=True,
        subject="tao",
        shot="over_shoulder",
        figs={
            "tao": actor([2.9, 0.0, 5.2], -152.7, tag="Tao",
                         keys=idle_keys([2.9, 0.0, 5.2], -152.7)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "armsCrossed", "f": 0, "len": 34},
                {"kind": "lookUp", "f": 2, "len": 26},
                {"kind": "point", "f": "@unfinished", "len": 24, "target": [4.5, 2.9, 2.12]},
                {"kind": "expr", "f": "@said", "expr": "sad"},
                {"kind": "headDrop", "f": "@said", "len": 14},
                {"kind": "lookUp", "f": "@through", "len": 9},
            ],
        },
        raw=std_raw([cam_key(0, [1.8, 1.75, 11.2], [4.2, 0.95, 2.4], 44)], storm=RAIN_14),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("sign", [4.5, 3.0, 2.15], 0, "end"),
        ]},
    )

    # ================================================================ 15 his brother died before he finished it
    sb.add_shot(
        "15",
        set_name="plaza-rain",
        cut=True,
        subject="tao",
        shot="high_angle",
        figs={
            "tao": actor([0.85, 0.0, 3.0], 180.0, tag="Tao",
                         keys=idle_keys([0.85, 0.0, 3.0], 180.0)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "kneel", "f": 4, "len": 40},
                {"kind": "headDrop", "f": "@died", "len": 20},
            ],
        },
        raw=std_raw([cam_key(0, [4.8, 1.55, 9.0], [1.2, 0.9, 1.5], 52)], with_cube=True, storm=RAIN_15),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("frame_center", [1.0, 1.8, 1.1], 0, "end"),
        ]},
    )

    # ================================================================ 16 Dara worked it out from the logs
    sb.add_shot(
        "16",
        set_name="plaza-night",
        cut=True,
        subject="dara",
        shot="medium",
        figs={
            "dara": actor([-3.8, 0.0, 5.5], 41.8, tag="Dara",
                          keys=idle_keys([-3.8, 0.0, 5.5], 41.8)),
        },
        acts={
            "dara": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "reach", "f": "@worked", "len": 24, "target": [-4.65, 1.15, 6.45]},
                {"kind": "nod", "f": "@out", "len": 12, "n": 2},
                {"kind": "expr", "f": "@inventory", "expr": "worried"},
                {"kind": "headDrop", "f": "@inventory", "len": 15},
            ],
        },
        raw=std_raw([cam_key(0, [-4.5, 1.95, 11.2], [-4.0, 1.18, 4.8], 46)], with_ledger=True),
        compose={"open": False, "see": [
            see_fig("dara", 0, "end"),
            see_point("ledger", [-4.65, 1.15, 6.45], 0, "end"),
        ]},
    )

    # ================================================================ 17 two years of Sundays, 104 blocks
    sb.add_shot(
        "17",
        set_name="plaza-night",
        cut=True,
        subject="dara",
        shot="over_shoulder",
        figs={
            "dara": actor([-2.95, 0.0, 2.6], 113.2, tag="Dara",
                          keys=idle_keys([-2.95, 0.0, 2.6], 113.2)),
        },
        acts={
            "dara": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "point", "f": "@two", "len": 28, "target": [-4.3, 2.45, 2.15]},
                {"kind": "reach", "f": "@hundred", "len": 18, "target": [-3.54, 1.98, 2.18]},
                {"kind": "nod", "f": "@blocks", "len": 10, "n": 2},
            ],
        },
        raw=std_raw([cam_key(0, [-3.6, 1.7, 8.8], [-3.6, 1.35, 2.1], 48)], with_cube=True),
        compose={"open": False, "see": [
            see_fig("dara", 0, "end"),
            see_point("board", [-4.0, 2.05, 2.15], 0, "end"),
        ]},
    )

    # ================================================================ 18 one block short, and he knew it
    sb.add_shot(
        "18",
        set_name="plaza-night",
        cut=True,
        subject="tao",
        shot="detail",
        figs={
            "tao": actor([1.55, 0.0, 3.8], 179.1, tag="Tao",
                         keys=idle_keys([1.55, 0.0, 3.8], 179.1)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": 0, "len": 30},
                {"kind": "armsCrossed", "f": 0, "len": 30},
                {"kind": "headDrop", "f": "@knew", "len": 14},
            ],
        },
        raw=std_raw([cam_key(0, [4.6, 1.8, 9.0], [1.25, 1.22, 1.2], 50)], with_cube=True),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("gap", [1.5, 3.5, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 19 last Sunday: the final block, lit
    show19 = core.F("19", "@final")
    land19 = max(show19 + 2, core.F("19", "@and"))
    lit19 = core.F("19", "@lit")
    cube19 = obsidian_cube(path=[
        {"f": show19 - 1, "at": [1.5, 2.4, 2.2], "hidden": True},
        {"f": show19, "at": [1.5, 2.4, 2.2], "hidden": False},
        {"f": land19, "at": [1.5, 3.0, 0.5], "hidden": False, "ease": "cubicOut"},
    ], at=(1.5, 2.4, 2.2))
    sb.add_shot(
        "19",
        set_name="plaza-night",
        cut=True,
        subject="tao",
        shot="wide",
        figs={
            "tao": actor([1.5, 0.0, 2.7], 180.0, tag="Tao",
                         keys=idle_keys([1.5, 0.0, 2.7], 180.0)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "reach", "f": "@placed", "len": 16, "target": [1.5, 3.0, 1.1]},
                {"kind": "lookUp", "f": "@placed", "len": 42},
                {"kind": "place", "f": "@block-4", "len": 14, "target": [1.5, 3.0, 1.1]},
                {"kind": "reach", "f": "@lit-6", "len": 16, "target": [1.5, 3.0, 1.1]},
                {"kind": "expr", "f": "@lit+2", "expr": "happy"},
            ],
        },
        props=[
            held_prop("tao-obsidian", "obsidian", "tao"),
            held_prop("tao-flint", "flint_and_steel", "tao"),
        ],
        raw=std_raw(
            [cam_key(0, [4.6, 1.65, 8.8], [1.3, 1.25, 1.1], 50)],
            with_cube=True,
            extra_props=[cube19, portal_block(lit19)],
            bursts=[burst(lit19, [1.4, 2.3, 1.2],
                          ["#c084fc", "#a855f7", "#f0abfc", "#e9d5ff"],
                          n=22, speed=0.9, size=0.14)],
            held={"tao": [
                {"f": 0, "item": "tao-obsidian"},
                {"f": "@block", "item": None},
                {"f": "@lit-7", "item": "tao-flint"},
                {"f": "@lit+6", "item": None},
            ]},
        ),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("portal", [1.5, 3.2, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 20 stood on the spawn side, did not log out
    sb.add_shot(
        "20",
        set_name="plaza-open",
        cut=True,
        subject="tao",
        shot="medium",
        figs={
            "tao": actor([1.0, 0.0, 4.6], 180.0, tag="Tao",
                         keys=idle_keys([1.0, 0.0, 4.6], 180.0)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "armsCrossed", "f": 0, "len": 32},
                {"kind": "lookUp", "f": 2, "len": 34},
                {"kind": "headDrop", "f": "@not", "len": 14},
            ],
        },
        raw=std_raw([cam_key(0, [4.0, 1.9, 9.6], [0.8, 1.05, 2.4], 50)], with_cube=True),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("portal", [1.0, 1.8, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 21 the portal has been open three weeks
    sb.add_shot(
        "21",
        set_name="plaza-open",
        cut=True,
        subject="tao",
        shot="low_angle",
        figs={
            "tao": actor([0.25, 0.0, 4.4], 180.0, tag="Tao",
                         keys=idle_keys([0.25, 0.0, 4.4], 180.0)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": 2, "len": 30},
                {"kind": "armsCrossed", "f": 0, "len": 32},
                {"kind": "headDrop", "f": "@weeks", "len": 13},
            ],
        },
        raw=std_raw([cam_key(0, [-2.4, 0.8, 9.0], [1.15, 1.45, 0.8], 52)], with_cube=True),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_point("portal", [0.9, 1.8, 1.15], 0, "end"),
        ]},
    )

    # ================================================================ 22 nobody has come through
    s22_t, s22_d = [0.35, 0.0, 4.4], [1.65, 0.0, 4.4]
    sub22 = core.F("22", "@subscribe")
    sb.add_shot(
        "22",
        set_name="plaza-open",
        cut=True,
        subject="two:tao,dara",
        shot="two_shot",
        figs={
            "tao": actor(s22_t, 180.0, tag="Tao", keys=idle_keys(s22_t, 180.0)),
            "dara": actor(s22_d, 180.0, tag="Dara", keys=idle_keys(s22_d, 180.0)),
        },
        acts={
            "tao": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": 0, "len": 30},
                {"kind": "headDrop", "f": "@through", "len": 16},
            ],
            "dara": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": 0, "len": 30},
                {"kind": "armsCrossed", "f": 0, "len": 34},
                {"kind": "headShake", "f": "@has", "len": 10, "n": 2},
            ],
        },
        raw=std_raw(
            [cam_key(0, [1.25, 2.0, 10.6], [1.0, 1.08, 1.8], 50)],
            with_cube=True,
            bursts=[burst(sub22, [1.0, 2.1, 1.25],
                          ["#c084fc", "#a855f7", "#f0abfc", "#ffffff"],
                          n=14, speed=0.7, size=0.10)],
            endToast={"f": "@subscribe", "text": "Subscribed"},
        ),
        compose={"open": False, "see": [
            see_fig("tao", 0, "end"),
            see_fig("dara", 0, "end"),
            see_point("portal", [1.0, 1.8, 1.15], 0, "end"),
        ]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
