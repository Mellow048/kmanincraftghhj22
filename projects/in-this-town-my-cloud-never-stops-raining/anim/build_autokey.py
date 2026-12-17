#!/usr/bin/env python3
"""Shot choreography for `in-this-town-my-cloud-never-stops-raining` (84 shots).

Every shot is a declared scene cut with an explicit open-+Z camera so the village
layout reads cleanly across all six weather/time variants. Sync frames come from
the aligned words (core.L), so a re-record keeps the timing.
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
from mcshort import core  # noqa: E402

SLUG = PROJ.name
S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- prop builders
def _box(size, *, off=(0, 0, 0), color=None, tex=None, faces=None, uv=None):
    b = {"size": [round(float(v), 3) for v in size], "off": [round(float(v), 3) for v in off]}
    if color:
        b["color"] = color
    if tex:
        b["tex"] = tex
    if faces:
        b["faces"] = faces
    if uv:
        b["uv"] = uv
    return b


def bp_at(at, boxes, *, tags=None, facing=0.0, f0=0):
    spec = {
        "path": [{"f": int(f0), "at": [round(float(v), 3) for v in at], "facing": float(facing)}],
        "boxes": boxes,
        "f0": int(f0),
        "shadow": True,
    }
    if tags:
        spec["tags"] = list(tags)
    return spec


def bp_path(path, boxes, *, tags=None, f0=0):
    spec = {"path": path, "boxes": boxes, "f0": int(f0), "shadow": True}
    if tags:
        spec["tags"] = list(tags)
    return spec


def cloud(at, *, small=False, dark=True, path=None, f0=0):
    if isinstance(at, list) and at and isinstance(at[0], dict):
        path, at = at, at[0]["at"]
    s = 0.68 if small else 1.0
    c = "#4d5868" if dark else "#8794a3"
    boxes = [
        _box([2.3 * s, 0.42 * s, 1.15 * s], color=c, off=[0, 0.05, 0]),
        _box([1.25 * s, 0.48 * s, 0.95 * s], color="#667384" if dark else "#a5b0bc", off=[-0.55 * s, 0.36 * s, 0.05]),
        _box([1.3 * s, 0.52 * s, 1.0 * s], color="#3d4654" if dark else "#97a3b0", off=[0.52 * s, 0.34 * s, -0.05]),
        _box([0.85 * s, 0.36 * s, 0.8 * s], color="#778596" if dark else "#b7c1cb", off=[0.1 * s, 0.72 * s, 0]),
    ]
    if path:
        return bp_path(path, boxes, tags=["cloud"], f0=f0)
    return bp_at(at, boxes, tags=["cloud"], f0=f0)


def sun_prop(at, *, scale=1.0):
    boxes = [
        _box([1.1 * scale, 0.22, 1.1 * scale], color="#ffe37a", off=[0, 0, 0]),
        _box([1.7 * scale, 0.12, 0.28], color="#ffd34d", off=[0, 0.75, 0]),
        _box([0.28, 0.12, 1.7 * scale], color="#ffd34d", off=[0, 0.75, 0]),
    ]
    return bp_at(at, boxes, tags=["sun", "sunshine"])


def bread_prop(at, *, count=2, tags=("bread", "loaf", "tray")):
    path = None
    if isinstance(at, list) and at and isinstance(at[0], dict):
        path, at = at, at[0]["at"]
    boxes = [_box([1.05, 0.12, 0.72], color="#6d4a2b", off=[0, 0, 0])]
    for i in range(count):
        ox = -0.3 + i * 0.6 if count > 1 else 0
        boxes.append(_box([0.48, 0.26, 0.40], color="#b97835", off=[ox, 0.12, 0.02]))
        boxes.append(_box([0.40, 0.08, 0.34], color="#d59a52", off=[ox, 0.38, 0.02]))
    if path:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def bucket_prop(at, *, full=True, tags=("bucket", "water"), path=None):
    if isinstance(at, list) and at and isinstance(at[0], dict):
        path, at = at, at[0]["at"]
    boxes = [
        _box([0.52, 0.52, 0.52], color="#3c4a58", off=[0, 0, 0]),
        _box([0.46, 0.08, 0.46], color="#7c8b99", off=[0, 0.44, 0]),
    ]
    if full:
        boxes.append(_box([0.42, 0.10, 0.42], color="#4fa8dd", off=[0, 0.50, 0]))
    if path:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def puddle_prop(at, *, w=1.5, d=0.95, color="#4f91bd", tags=("puddle", "water")):
    return bp_at(at, [_box([w, 0.045, d], color=color, off=[0, 0, 0])], tags=list(tags))


def umbrella_prop(at, *, opened=True, path=None, tags=("umbrella", "yellow")):
    if isinstance(at, list) and at and isinstance(at[0], dict):
        path, at = at, at[0]["at"]
    if opened:
        boxes = [
            _box([2.1, 0.14, 2.1], color="#f2c62f", off=[0, 0, 0]),
            _box([1.45, 0.16, 1.45], color="#ffd84f", off=[0, 0.14, 0]),
            _box([0.7, 0.12, 0.7], color="#f2c62f", off=[0, 0.30, 0]),
            _box([0.08, 1.35, 0.08], color="#7a5a33", off=[0.92, -1.30, 0]),
        ]
    else:
        boxes = [
            _box([0.20, 1.15, 0.20], color="#f2c62f", off=[0, 0, 0]),
            _box([0.26, 0.30, 0.26], color="#e0ad1e", off=[0, 0.55, 0]),
            _box([0.08, 0.35, 0.08], color="#7a5a33", off=[0.14, -0.30, 0]),
        ]
    if path:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def planks_prop(at, *, path=None, f0=0):
    boxes = []
    for i in range(4):
        boxes.append(_box([2.35, 0.12, 0.36], color="#a66a36" if i % 2 else "#8c5529", off=[0, 0, -0.56 + i * 0.37]))
    if path:
        return bp_path(path, boxes, tags=["planks", "roof"], f0=f0)
    return bp_at(at, boxes, tags=["planks", "roof"], f0=f0)


def blanket_prop(path, boxes_colors=("#a83f3a", "#d6c19a")):
    boxes = [
        _box([1.75, 0.10, 1.15], color=boxes_colors[0], off=[0, 0, 0]),
        _box([1.75, 0.11, 0.20], color=boxes_colors[1], off=[0, 0.01, 0.22]),
    ]
    return bp_path(path, boxes, tags=["blanket"], f0=0)


def tray_tokens(path, *, tags=("bread", "loaf", "tray")):
    boxes = [
        _box([1.05, 0.12, 0.72], color="#6d4a2b", off=[0, 0, 0]),
        _box([0.48, 0.26, 0.40], color="#b97835", off=[-0.28, 0.12, 0.02]),
        _box([0.48, 0.26, 0.40], color="#c4863f", off=[0.22, 0.12, 0.0]),
        _box([0.44, 0.09, 0.36], color="#db9f58", off=[0.0, 0.38, 0.01]),
    ]
    return bp_path(path, boxes, tags=list(tags), f0=0)


def chalk_prop(at, boxes_spec=None):
    # wet white chalk streaks on the black school board (west wall, +Z face)
    boxes = boxes_spec or [
        _box([0.13, 1.15, 0.05], color="#e8edf0", off=[-0.75, 0.0, 0.0]),
        _box([0.10, 0.85, 0.05], color="#d5dee2", off=[-0.35, 0.15, 0.02]),
        _box([0.12, 0.70, 0.05], color="#f1f4f5", off=[0.15, -0.12, 0.01]),
        _box([0.09, 0.55, 0.05], color="#cfd9de", off=[0.55, 0.05, 0.0]),
        _box([0.08, 0.30, 0.05], color="#c4d0d6", off=[0.72, -0.34, 0.02]),
    ]
    return bp_at(at, boxes, tags=["chalk", "wall"])


def smoke_prop(path, *, f0=0, color="#8b9299"):
    boxes = [
        _box([1.25, 0.9, 0.9], color=color, off=[0, 0, 0]),
        _box([0.85, 0.75, 0.75], color="#aab0b5", off=[0.55, 0.4, 0.1]),
        _box([0.65, 0.55, 0.65], color="#747c84", off=[-0.45, 0.6, -0.1]),
    ]
    return bp_path(path, boxes, tags=["smoke"], f0=f0)


def crack_prop(at):
    boxes = [
        _box([0.09, 2.7, 0.08], color="#1b1b1e", off=[0, 0, 0], uv=[1, 4]),
        _box([0.07, 1.4, 0.08], color="#111114", off=[0.28, 0.9, 0.01]),
        _box([0.08, 1.1, 0.08], color="#2a2627", off=[-0.24, 1.5, 0.01]),
        _box([0.06, 0.7, 0.08], color="#111114", off=[0.48, 2.0, 0.0]),
    ]
    return bp_at(at, boxes, tags=["crack", "chimney"], facing=0.0)


def doorway_frame(at):
    boxes = [
        _box([2.1, 0.30, 0.28], color="#5b3d24", off=[0, 2.45, 0]),
        _box([0.30, 2.45, 0.28], color="#5b3d24", off=[-0.9, 0, 0]),
        _box([0.30, 2.45, 0.28], color="#5b3d24", off=[0.9, 0, 0]),
    ]
    return bp_at(at, boxes, tags=["door", "doorway"])


# ---------------------------------------------------------------- camera helper
STYLES = ["three_quarter", "two_shot", "medium", "wide", "closeup", "low_angle", "high_angle", "over_shoulder"]
DISTS = {"closeup": 4.2, "face_closeup": 3.9, "medium": 5.4, "three_quarter": 6.1, "two_shot": 6.2,
         "low_angle": 6.4, "high_angle": 6.6, "over_shoulder": 5.8, "wide": 8.2, "establishing": 9.0}


def _fig_pt(fv):
    if isinstance(fv.get("at"), list):
        return list(fv["at"])
    w = fv.get("walk")
    if isinstance(w, dict) and isinstance(w.get("via"), list) and w["via"]:
        p = w["via"][0]
        if isinstance(p, list):
            return list(p)
    ks = fv.get("keys")
    if isinstance(ks, list) and ks and isinstance(ks[0].get("at"), list):
        return list(ks[0]["at"])
    return [0.0, 0.0, 4.5]


def build():
    core.init(SLUG)
    W = lambda sid, word, nth=0: core.L(sid, word, nth)
    F2 = lambda a, b: round(-math.degrees(math.atan2(float(b[0]) - float(a[0]), float(b[2]) - float(a[2]))), 1)

    cast = build_cast({
        "hero": "itt_hero",
        "friend": "itt_girl",
        "baker": "villager_butcher",
        "teacher": "villager_librarian",
        "kid1": "itt_kid",
        "kid2": "kid_blue",
        "kid3": "kid_friend",
        "kid4": "kid_stranger",
        "kid5": "kid_bully",
        "otherkid": ("explainer_maya", {"h": 1.35, "scale": 0.75}),
        "neighbor1": "villager_taiga",
        "neighbor2": "villager_snow",
        "dog1": "stray_dog",
        "dog2": "stray_dog",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)

    style_hist: list[str] = []

    def add(sid, set_name, subject, figs, acts, *, raw=None, props=None, style=None,
            view=None, sub_shots=None):
        n = int(core.N(sid)) if hasattr(core, "N") else 90
        idx = int(sid) - 1
        st = style or STYLES[idx % len(STYLES)]
        if len(style_hist) >= 2 and style_hist[-1] == style_hist[-2] == st:
            for _cand in STYLES:
                if _cand not in style_hist[-2:]:
                    st = _cand
                    break
        style_hist.append(st)
        # default framing from the tracked subject
        names = []
        if isinstance(subject, str) and subject.startswith(("two:", "group:")):
            names = [x.strip() for x in subject.split(":", 1)[1].split(",") if x.strip() in figs]
        elif isinstance(subject, str) and subject in figs:
            names = [subject]
        if not names:
            names = list(figs.keys())
        pts = [_fig_pt(figs[x]) for x in names if x in figs] or [[0.0, 0.0, 4.5]]
        dx = [-1.1, 1.4, -0.6, 1.8, 0.4, -1.7, 0.9, 2.0][idx % 8]
        dz0 = max(3.4, DISTS.get(st, 6.2))
        fov = [50, 52, 48, 54, 46, 53, 51, 49][idx % 8]
        hint_look = None
        if view:
            hint_look = list(view.get("look", [0, 0, 0]))
            dx = float(view.get("dx", dx))
            dz0 = float(view.get("dz", dz0))
            fov = float(view.get("fov", fov))
        # Portrait framing: fit ALL staged figures (plus any explicit prop hint point) inside
        # the 9:16 frustum with margin, aiming from the open +Z lane. This keeps heads uncut
        # and every actor on screen even when the cast spreads across the square.
        targets = []
        for _fid, _fv in figs.items():
            _ps = []
            if isinstance(_fv.get("at"), list):
                _ps.append(_fv["at"])
            if isinstance(_fv.get("walk"), dict):
                _ps.extend([p for p in (_fv["walk"].get("via") or []) if isinstance(p, list)])
            if isinstance(_fv.get("keys"), list):
                _ps.extend([k["at"] for k in _fv["keys"] if isinstance(k, dict) and isinstance(k.get("at"), list)])
            for _p in _ps:
                for _ox in (-0.42, 0.42):
                    targets.append([float(_p[0]) + _ox, float(_p[1]) + 0.05, float(_p[2])])
                    targets.append([float(_p[0]) + _ox, float(_p[1]) + 1.78, float(_p[2])])
        if hint_look is not None:
            targets.append([float(hint_look[0]), float(hint_look[1]), float(hint_look[2])])
        if not targets:
            targets = [[0.0, 0.05, 4.5], [0.0, 1.78, 4.5]]
        xs = [p[0] for p in targets]; ys = [p[1] for p in targets]; zs = [p[2] for p in targets]
        look = [round((min(xs) + max(xs)) / 2, 2),
                round((min(ys) + max(ys)) / 2, 2),
                round((min(zs) + max(zs)) / 2, 2)]
        dx = max(-1.4, min(1.4, dx))
        ang = math.atan2(dx, max(3.5, dz0))
        cy = max(1.75, min(3.35, look[1] + 1.0))
        tan_v = math.tan(math.radians(fov) / 2.0)
        aspect = 9.0 / 16.0
        def _fits(cam_pos, look_pt):
            fx = look_pt[0] - cam_pos[0]; fy = look_pt[1] - cam_pos[1]; fz = look_pt[2] - cam_pos[2]
            fl = math.sqrt(fx * fx + fy * fy + fz * fz) or 1.0
            fx, fy, fz = fx / fl, fy / fl, fz / fl
            rx = fz; ry = 0.0; rz = -fx  # cross(fwd, up)
            rl = math.sqrt(rx * rx + rz * rz) or 1.0
            rx, rz = rx / rl, rz / rl
            ux = ry * fz - rz * fy; uy = rz * fx - rx * fz; uz = rx * fy - ry * fx
            for _p in targets:
                vx, vy, vz = _p[0] - cam_pos[0], _p[1] - cam_pos[1], _p[2] - cam_pos[2]
                zc = vx * fx + vy * fy + vz * fz
                if zc <= 0.4:
                    return False
                nx = (vx * rx + vy * ry + vz * rz) / (zc * tan_v * aspect)
                ny = (vx * ux + vy * uy + vz * uz) / (zc * tan_v)
                if abs(nx) > 0.86 or abs(ny) > 0.86:
                    return False
            return True
        dist = max(4.2, dz0)
        while dist < 46.0:
            cam_pos = [look[0] + math.sin(ang) * dist, cy, look[2] + math.cos(ang) * dist]
            if cam_pos[2] >= 8.35 and _fits(cam_pos, look):
                break
            dist += 0.25
        p0 = [round(look[0] + math.sin(ang) * dist, 2), round(cy, 2), round(max(8.35, look[2] + math.cos(ang) * dist), 2)]
        l0 = [round(look[0], 2), round(look[1], 2), round(look[2], 2)]
        p1 = [round(p0[0] + 0.18, 2), round(max(1.75, p0[1] - 0.04), 2), round(p0[2] + 0.35, 2)]
        l1 = [round(l0[0] + 0.03, 2), round(l0[1], 2), round(l0[2], 2)]
        rw = dict(raw or {})
        if "cam" not in rw:
            rw["cam"] = [
                {"f": 0, "pos": p0, "look": l0, "fov": fov, "ease": "inOut"},
                {"f": n, "pos": p1, "look": l1, "fov": max(40, fov - 2), "ease": "inOut"},
            ]
        tags = list(rw.get("tags") or [])
        if "_scene" not in tags:
            tags.append("_scene")
        rw["tags"] = tags
        kwargs = dict(
            set_name=set_name, cut=True, subject=subject, shot=st,
            azimuth=round(math.degrees(ang), 1),
            elevation=round(math.degrees(math.atan2(cy - look[1], max(1.0, dist))), 1),
            fov=fov, figs=figs, acts=acts, props=props or [], raw=rw,
        )
        if sub_shots:
            kwargs["sub_shots"] = sub_shots
        sb.add_shot(sid, **kwargs)

    # ================================================================== 01-10
    # 01 the rule: hero's cloud rains while another kid has sunshine
    h1, k1 = [-18.2, 0.0, 4.5], [-11.8, 0.0, 5.0]
    add("01", "village-day", "group:hero,kid2",
        {"hero": {"at": h1, "facing": F2(h1, [h1[0] + 0.4, 1.5, 10.5])},
         "kid2": {"at": k1, "facing": F2(k1, [k1[0] - 0.2, 1.5, 10.5])}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 22, "len": 30}],
         "kid2": [{"kind": "wave", "f": 10, "len": 26}, {"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "bounce", "f": 0, "len": 40}]},
        raw={"storm": {"keys": [[0, 0.72], [70, 0.86]], "rain": 0.72},
             "bursts": [{"f": 12, "at": [-18.2, 2.4, 4.5], "colors": ["#74b8e6", "#a7d4f0"], "n": 10, "speed": 1.8},
                        {"f": 46, "at": [-17.8, 0.8, 4.6], "colors": ["#ffd95a", "#fff1a8"], "n": 8, "speed": 1.5}],
             "blockProps": [cloud([h1[0], 3.15, h1[2]]), sun_prop([k1[0], 4.8, k1[2] - 1.2]),
                            puddle_prop([h1[0], 0.02, h1[2] + 0.3]), puddle_prop([k1[0], 0.02, k1[2] + 0.5], color="#b9c2a4")]},
        style="wide",
        sub_shots=[
            {"shot": "wide", "subject": "group:hero,kid2", "start": 0, "end": 48,
             "azimuth": 8, "azimuthTo": 2, "elevation": 8, "fov": 54},
            {"shot": "medium", "move": "cut", "subject": "hero", "start": 48, "end": "end",
             "azimuth": -10, "azimuthTo": -4, "elevation": 5, "fov": 48},
        ])

    # 02 cloud soaks hair and shoes
    h2 = [-18.5, 0.0, 4.6]
    add("02", "village-day", "hero",
        {"hero": {"at": h2, "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "wipeBrow", "f": 8, "len": 22}, {"kind": "lookHands", "f": 32, "len": 20}]},
        raw={"storm": {"keys": [[0, 0.55], [40, 0.64]], "rain": 0.58},
             "bursts": [{"f": 8, "at": [-18.5, 2.0, 4.6], "colors": ["#7fc0ec", "#c0e3f8"], "n": 12, "speed": 1.6},
                        {"f": 28, "at": [-18.5, 0.4, 4.6], "colors": ["#5da3d4", "#9dcbea"], "n": 10, "speed": 1.4}],
             "blockProps": [cloud([h2[0], 3.0, h2[2]]), puddle_prop([h2[0], 0.02, h2[2] + 0.45], w=1.3),
                            bp_at([h2[0], 1.62, h2[2]], [_box([0.55, 0.16, 0.5], color="#2f3e59")], tags=["hair", "wet"]),
                            bp_at([h2[0], 0.02, h2[2]], [_box([0.72, 0.24, 0.42], color="#3a2f2a")], tags=["shoes", "boots"])]},
        style="medium", view={"look": [h2[0], 1.25, h2[2]], "dx": 0.7, "y": 2.0, "dz": 4.4, "fov": 44})

    # 03 happy kids get sunshine that dries the stones
    k3a, k3b = [-19.3, 0.0, 4.4], [-16.6, 0.0, 5.0]
    add("03", "village-day", "group:kid1,kid2",
        {"kid1": {"at": k3a, "facing": 0}, "kid2": {"at": k3b, "facing": -12}},
        {"kid1": [{"kind": "bounce", "f": 0, "len": 42}, {"kind": "expr", "f": 2, "expr": "happy"}, {"kind": "wave", "f": 18, "len": 24}],
         "kid2": [{"kind": "armsUp", "f": 8, "len": 28}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"bursts": [{"f": 6, "at": [-18.0, 3.2, 4.7], "colors": ["#ffe37a", "#fff3b8"], "n": 14, "speed": 2.0}],
             "sunDisc": {"size": 1.0},
             "blockProps": [sun_prop([-18.0, 5.0, 2.8], scale=1.2),
                            puddle_prop([-18.3, 0.02, 4.6], color="#d6c391", tags=("stones", "dry"))]},
        style="wide")

    # 04 sad kid gets soft snow
    k4 = [-14.2, 0.0, 4.6]
    add("04", "village-day", "kid3",
        {"kid3": {"at": k4, "facing": 0},
         "hero": {"at": [-17.4, 0.0, 4.9], "facing": 0}},
        {"kid3": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 12, "len": 40}, {"kind": "expr", "f": 4, "expr": "sad"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"snowfall": {"density": 0.45, "keys": [[0, 0.35], [40, 0.5]], "radius": 16},
             "bursts": [{"f": 18, "at": [k4[0], 1.5, k4[2]], "colors": ["#ffffff", "#dfeaf4"], "n": 10, "speed": 1.1}],
             "blockProps": [cloud([-17.4, 3.05, 4.9]), sun_prop([k4[0] + 2.4, 4.6, k4[2] - 1.6], scale=0.05),
                            bp_at([k4[0], 1.28, k4[2]], [_box([0.85, 0.12, 0.5], color="#f3f7fb")], tags=["snow", "shoulders"])]},
        style="two_shot")

    # 05 wet chalk runs down school wall
    h5 = [-19.0, 0.0, 4.0]
    add("05", "village-day", "hero",
        {"hero": {"at": h5, "facing": -90},
         "kid1": {"at": [-17.4, 0.0, 5.2], "facing": 146}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}],
         "kid1": [{"kind": "point", "f": 10, "len": 24, "target": [-20.4, 1.9, 0.4]}, {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"bursts": [{"f": 16, "at": [-20.4, 1.5, 0.7], "colors": ["#eef3f5", "#b9c8cf"], "n": 10, "speed": 1.0}],
             "blockProps": [chalk_prop([-20.4, 1.2, 0.16]), cloud([h5[0], 3.1, h5[2]]),
                            puddle_prop([-20.0, 0.02, 1.2], w=1.5, color="#7c8f9c")]},
        style="medium", view={"look": [-19.8, 1.8, 1.8], "dx": 1.2, "y": 2.2, "dz": 7.4, "fov": 50})

    # 06 wet sleeves drip on baker's fresh bread
    h6, b6 = [9.9, 0.0, 3.5], [12.0, 0.0, 4.2]
    add("06", "village-day", "two:hero,baker",
        {"hero": {"at": h6, "facing": -28},
         "baker": {"at": b6, "facing": 12}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 24, "len": 24}],
         "baker": [{"kind": "armsCrossed", "f": 0, "len": 50}, {"kind": "expr", "f": 10, "expr": "angry"}]},
        raw={"storm": {"keys": [[0, 0.42]], "rain": 0.45},
             "bursts": [{"f": 14, "at": [10.1, 1.5, 2.0], "colors": ["#6ab2df", "#cfe8f7"], "n": 10, "speed": 1.2}],
             "blockProps": [cloud([h6[0], 3.05, h6[2]]), bread_prop([10.4, 1.12, 1.75]),
                            bp_at([10.15, 1.35, 1.7], [_box([0.08, 0.65, 0.08], color="#69b2df"), _box([0.14, 0.12, 0.14], color="#c5e6f8", off=[0, 0.65, 0])], tags=["drip", "water"]),
                            puddle_prop([9.9, 0.02, 3.4], w=1.0)]},
        style="two_shot", view={"look": [10.8, 1.4, 2.6], "dx": 0.6, "y": 2.3, "dz": 7.6, "fov": 50})

    # 07 kids step into doorways when hero comes near
    h7 = [-14.6, 0.0, 4.8]
    add("07", "village-day", "group:hero,kid1,kid2",
        {"hero": {"walk": {"via": [h7, [-12.5, 0.0, 5.0]], "speed": 0.055}, "facing": -20},
         "kid1": {"at": [-18.5, 0.0, 3.0], "facing": -8},
         "kid2": {"at": [-20.4, 0.0, 2.9], "facing": 6}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 10, "expr": "sad"}],
         "kid1": [{"kind": "backWalk", "f": 0, "len": 28}, {"kind": "expr", "f": 4, "expr": "worried"}],
         "kid2": [{"kind": "backWalk", "f": 2, "len": 26}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"storm": {"keys": [[0, 0.36]], "rain": 0.4},
             "blockProps": [cloud([h7[0] - 1.0, 3.15, h7[2]]), doorway_frame([-19.8, 0.0, 1.3]),
                            puddle_prop([-16.5, 0.02, 4.7], w=1.9)]},
        style="wide", view={"look": [-17.6, 1.4, 3.6], "dx": 1.4, "y": 2.8, "dz": 8.6, "fov": 54})

    # 08 stray dogs shake water off and run
    d8a, d8b = [-14.0, 0.0, 4.6], [-11.6, 0.0, 5.2]
    add("08", "village-day", "group:hero,dog1,dog2",
        {"hero": {"at": [-16.4, 0.0, 4.9], "facing": -20},
         "dog1": {"walk": {"via": [[-14.0, 0.0, 4.6], [-10.4, 0.0, 5.4]], "speed": 0.11}, "facing": -75},
         "dog2": {"walk": {"via": [[-11.6, 0.0, 5.2], [-8.6, 0.0, 5.8]], "speed": 0.11}, "facing": -75}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 20, "len": 24}],
         "dog1": [{"kind": "bounce", "f": 0, "len": 22}, {"kind": "twitch", "f": 6, "len": 16}],
         "dog2": [{"kind": "bounce", "f": 4, "len": 22}, {"kind": "twitch", "f": 8, "len": 16}]},
        raw={"storm": {"keys": [[0, 0.38]], "rain": 0.42},
             "bursts": [{"f": 8, "at": [d8a[0], 0.8, d8a[2]], "colors": ["#82c2ea", "#d7effc"], "n": 14, "speed": 2.1},
                        {"f": 18, "at": [d8b[0], 0.8, d8b[2]], "colors": ["#82c2ea", "#d7effc"], "n": 12, "speed": 2.0}],
             "blockProps": [cloud([-16.4, 3.1, 4.9]), puddle_prop([-12.8, 0.02, 4.9], w=2.2)]},
        style="wide", view={"look": [-12.8, 1.2, 4.8], "dx": 1.2, "y": 2.5, "dz": 8.2, "fov": 54})

    # 09 teacher kneels beside hero
    h9, t9 = [-19.3, 0.0, 4.6], [-17.6, 0.0, 4.7]
    fsmile = W("09", "smile")
    add("09", "village-day", "two:hero,teacher",
        {"hero": {"at": h9, "facing": -8},
         "teacher": {"at": t9, "facing": 18}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 12, "len": 30}, {"kind": "expr", "f": 4, "expr": "sad"}],
         "teacher": [{"kind": "kneel", "f": 0, "len": 9999}, {"kind": "talk", "f": 0, "len": 9999},
                     {"kind": "reach", "f": max(0, fsmile - 8), "len": 24, "target": [-19.25, 1.15, 4.6]}]},
        raw={"storm": {"keys": [[0, 0.32]], "rain": 0.36},
             "blockProps": [cloud([h9[0], 3.0, h9[2]]), puddle_prop([h9[0], 0.02, h9[2] + 0.35], w=1.2)]},
        style="two_shot", view={"look": [-18.4, 1.15, 4.6], "dx": 0.5, "y": 2.05, "dz": 4.8, "fov": 46})

    # 10 hero stands in sunny square trying to dry
    h10 = [1.5, 0.0, 4.9]
    add("10", "village-day", "hero",
        {"hero": {"at": h10, "facing": 0},
         "kid1": {"at": [4.6, 0.0, 5.4], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 8, "len": 30}, {"kind": "expr", "f": 4, "expr": "worried"}],
         "kid1": [{"kind": "bounce", "f": 6, "len": 34}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"sunDisc": {"size": 1.0},
             "storm": {"keys": [[0, 0.22], [60, 0.3]], "rain": 0.25},
             "bursts": [{"f": 10, "at": [3.6, 3.6, 3.2], "colors": ["#ffe37a", "#fff2b5"], "n": 12, "speed": 1.7}],
             "blockProps": [cloud([h10[0], 3.0, h10[2]], small=True), sun_prop([3.8, 5.2, 1.6], scale=1.1),
                            puddle_prop([h10[0], 0.02, h10[2] + 0.2], w=1.1)]},
        style="wide", view={"look": [1.8, 1.8, 4.8], "dx": 1.2, "y": 2.7, "dz": 8.6, "fov": 54})

    # ================================================================== 11-27 (rain-day)
    # 11 cloud followed and rained twice as hard
    h11 = [-13.2, 0.0, 4.8]
    add("11", "rain-day", "hero",
        {"hero": {"walk": {"via": [[-15.6, 0.0, 4.8], h11], "speed": 0.06}, "facing": -25}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsUp", "f": 12, "len": 24}]},
        raw={"storm": {"keys": [[0, 0.72], [45, 0.96]], "rain": 0.92},
             "bursts": [{"f": 8, "at": [-14.8, 2.2, 4.8], "colors": ["#6cb4e4", "#c4e5fa"], "n": 14, "speed": 2.2},
                        {"f": 30, "at": [h11[0], 1.0, h11[2]], "colors": ["#5ba4d6", "#a9d4ef"], "n": 16, "speed": 2.4}],
             "blockProps": [cloud([h11[0], 3.0, h11[2]]), puddle_prop([h11[0], 0.02, h11[2] + 0.4], w=1.8)]},
        style="medium", view={"look": [-14.2, 1.4, 4.8], "dx": 1.0, "y": 2.5, "dz": 7.0, "fov": 50})

    # 12 faked a grin and said he felt great
    h12 = [-12.0, 0.0, 4.8]
    fgrin = W("12", "grin")
    add("12", "rain-day", "hero",
        {"hero": {"at": h12, "facing": -6}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": max(0, fgrin - 4), "expr": "excited"},
                  {"kind": "thumbsUp", "f": max(0, fgrin + 6), "len": 24}]},
        raw={"storm": {"keys": [[0, 0.62]], "rain": 0.66},
             "bursts": [{"f": 12, "at": [h12[0], 2.0, h12[2]], "colors": ["#86c4eb", "#d6effc"], "n": 10, "speed": 1.5}],
             "blockProps": [cloud([h12[0], 3.0, h12[2]]), puddle_prop([h12[0], 0.02, h12[2] + 0.3], w=1.2)]},
        style="closeup", view={"look": [h12[0], 1.45, h12[2]], "dx": 0.45, "y": 2.1, "dz": 4.4, "fov": 42})

    # 13 cloud rumbled and poured like a bucket
    f13 = W("13", "poured")
    h13 = [-11.2, 0.0, 4.8]
    add("13", "rain-day", "hero",
        {"hero": {"at": h13, "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": max(0, f13 + 4), "len": 28}, {"kind": "armsCrossed", "f": 0, "len": 40}]},
        raw={"storm": {"keys": [[0, 0.95], [50, 1.0]], "rain": 1.0},
             "bursts": [{"f": max(0, f13 - 4), "at": [h13[0], 3.2, h13[2]], "colors": ["#68b1e2", "#bfe2f8", "#ffffff"], "n": 18, "speed": 2.8}],
             "blockProps": [cloud([h13[0], 3.05, h13[2]]),
                            bucket_prop([h13[0] + 0.95, 2.85, h13[2] - 0.15], full=True, tags=("bucket", "water")),
                            bp_at([h13[0] + 0.95, 2.78, h13[2] - 0.15], [_box([1.3, 0.08, 1.3], color="#6bb5e6", off=[0, 0.1, 0])], tags=["rain", "water"]),
                            puddle_prop([h13[0], 0.02, h13[2] + 0.3], w=2.0)]},
        style="three_quarter", view={"look": [h13[0], 2.0, h13[2]], "dx": 0.8, "y": 2.6, "dz": 6.8, "fov": 50})

    # 14 built a little plank roof over head
    h14 = [-10.6, 0.0, 4.7]
    fbuilt = W("14", "built")
    add("14", "rain-day", "hero",
        {"hero": {"at": h14, "facing": -30}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "reach", "f": 4, "len": 26, "target": [h14[0] + 0.6, 2.45, h14[2] + 0.2]},
                  {"kind": "present", "f": max(0, fbuilt + 2), "len": 24, "target": [h14[0], 2.4, h14[2]]}]},
        raw={"storm": {"keys": [[0, 0.66]], "rain": 0.7},
             "bursts": [{"f": max(0, fbuilt), "at": [h14[0], 2.5, h14[2]], "colors": ["#c79c6b", "#7a4f2a"], "n": 10, "speed": 1.4}],
             "blockProps": [cloud([h14[0], 3.35, h14[2]]),
                            planks_prop([h14[0], 2.45, h14[2]], path=[
                                {"f": 0, "at": [h14[0], 3.9, h14[2]], "hidden": True},
                                {"f": max(0, fbuilt - 6), "at": [h14[0], 2.9, h14[2]], "hidden": False, "ease": "cubicOut"},
                                {"f": max(8, fbuilt + 4), "at": [h14[0], 2.45, h14[2]], "hidden": False}]),
                            puddle_prop([h14[0], 0.02, h14[2] + 0.25], w=1.3)]},
        style="medium", view={"look": [h14[0], 1.8, h14[2]], "dx": -0.8, "y": 2.4, "dz": 5.8, "fov": 48})

    # 15 rain slipped under and flooded boots
    h15 = [-10.2, 0.0, 4.7]
    add("15", "rain-day", "hero",
        {"hero": {"at": h15, "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookHands", "f": 10, "len": 30}, {"kind": "headDrop", "f": 30, "len": 24}]},
        raw={"storm": {"keys": [[0, 0.78]], "rain": 0.8},
             "bursts": [{"f": 8, "at": [h15[0], 0.35, h15[2] + 0.3], "colors": ["#5ea8da", "#cbe7f9"], "n": 14, "speed": 1.9}],
             "blockProps": [cloud([h15[0], 3.25, h15[2]]), planks_prop([h15[0], 2.45, h15[2]]),
                            puddle_prop([h15[0], 0.02, h15[2] + 0.35], w=2.0, d=1.25),
                            bp_at([h15[0], 0.03, h15[2]], [_box([0.76, 0.30, 0.46], color="#33485d")], tags=["boots", "water"])]},
        style="low_angle", view={"look": [h15[0], 0.95, h15[2]], "dx": 0.7, "y": 1.95, "dz": 5.4, "fov": 48})

    # 16 sat under bakery doorway knees pulled in
    h16 = [13.0, 0.0, 2.9]
    add("16", "rain-day", "hero",
        {"hero": {"at": h16, "facing": 0}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "tuck", "f": 0, "len": 9999}, {"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "headDrop", "f": 18, "len": 34}]},
        raw={"storm": {"keys": [[0, 0.55]], "rain": 0.6},
             "bursts": [{"f": 14, "at": [h16[0], 0.5, h16[2] + 0.6], "colors": ["#70b8e6", "#d7effc"], "n": 10, "speed": 1.2}],
             "blockProps": [cloud([h16[0] + 0.2, 3.1, h16[2] + 0.45]), doorway_frame([13.0, 0.0, 1.2]),
                            puddle_prop([h16[0], 0.02, h16[2] + 0.75], w=1.7)]},
        style="medium", view={"look": [13.0, 1.0, 2.8], "dx": 0.6, "y": 2.1, "dz": 5.6, "fov": 47})

    # 17 baker's girl comes out with warm loaves
    f17 = W("17", "loaves")
    fr17 = [12.7, 0.0, 3.6]
    add("17", "rain-day", "two:friend,hero",
        {"friend": {"walk": {"via": [[13.1, 0.0, 1.6], fr17], "speed": 0.085}, "facing": -6},
         "hero": {"at": [15.4, 0.0, 4.4], "facing": 12}},
        {"friend": [{"kind": "present", "f": 4, "len": 34, "target": [fr17[0], 1.25, fr17[2] + 0.1]}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"storm": {"keys": [[0, 0.38]], "rain": 0.42},
             "bursts": [{"f": max(0, f17 - 8), "at": [fr17[0], 1.6, fr17[2]], "colors": ["#ffe6b0", "#dca35e"], "n": 10, "speed": 1.0}],
             "blockProps": [cloud([15.4, 3.05, 4.4]),
                            tray_tokens([{"f": 0, "at": [13.1, 1.2, 1.7]}, {"f": max(8, f17 - 10), "at": [fr17[0], 1.22, fr17[2] + 0.1], "ease": "inOut"}]),
                            doorway_frame([13.0, 0.0, 1.0]), puddle_prop([14.1, 0.02, 4.2], w=1.5)]},
        style="two_shot", view={"look": [13.7, 1.25, 3.4], "dx": 0.4, "y": 2.15, "dz": 5.8, "fov": 48})

    # 18 small yellow umbrella hung from her arm
    fr18 = [12.6, 0.0, 3.6]
    add("18", "rain-day", "friend",
        {"friend": {"at": fr18, "facing": -8}},
        {"friend": [{"kind": "pose", "f": 0, "len": 50}, {"kind": "present", "f": 8, "len": 28, "target": [fr18[0] - 0.65, 1.8, fr18[2] + 0.1]}]},
        raw={"storm": {"keys": [[0, 0.34]], "rain": 0.38},
             "blockProps": [umbrella_prop([fr18[0] - 0.65, 1.65, fr18[2] + 0.05], opened=False),
                            cloud([15.0, 3.05, 4.4]), doorway_frame([13.0, 0.0, 1.0]),
                            bp_at([fr18[0] - 0.1, 1.2, fr18[2] + 0.16], [_box([0.85, 0.10, 0.5], color="#6d4a2b"), _box([0.4, 0.22, 0.34], color="#c4863f", off=[0, 0.1, 0])], tags=["bread", "loaf", "tray"])]},
        style="medium", view={"look": [fr18[0] - 0.2, 1.6, fr18[2]], "dx": 0.7, "y": 2.25, "dz": 5.0, "fov": 45})

    # 19 she saw my cloud dripping on her bread
    f19 = W("19", "dripping")
    fr19, h19 = [12.4, 0.0, 3.7], [14.4, 0.0, 4.2]
    add("19", "rain-day", "group:friend,hero",
        {"friend": {"at": fr19, "facing": -16},
         "hero": {"at": h19, "facing": 12}},
        {"friend": [{"kind": "point", "f": max(0, f19 - 10), "len": 26, "target": [13.1, 1.55, 3.7]}, {"kind": "expr", "f": 6, "expr": "shock"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 14, "len": 26}]},
        raw={"storm": {"keys": [[0, 0.42]], "rain": 0.46},
             "bursts": [{"f": max(0, f19 + 2), "at": [12.75, 1.6, 3.6], "colors": ["#78bfe9", "#d9f0fc"], "n": 10, "speed": 1.2}],
             "blockProps": [cloud([h19[0], 3.0, h19[2]]),
                            bread_prop([12.75, 1.16, 3.86], count=2),
                            bp_at([12.75, 1.48, 3.8], [_box([0.07, 0.42, 0.07], color="#6fb7e2"), _box([0.12, 0.10, 0.12], color="#c8e7f8", off=[0, 0.42, 0])], tags=["drip", "water"])]},
        style="two_shot", view={"look": [13.3, 1.35, 3.8], "dx": 0.5, "y": 2.1, "dz": 5.4, "fov": 46})

    # 20 girl refuses: "Not you... You'll soak everything."
    fr20, h20 = [12.3, 0.0, 3.7], [14.3, 0.0, 4.2]
    add("20", "rain-day", "two:friend,hero",
        {"friend": {"at": fr20, "facing": -24},
         "hero": {"at": h20, "facing": 22}},
        {"friend": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsCrossed", "f": 0, "len": 50},
                    {"kind": "point", "f": 14, "len": 22, "target": [13.8, 1.4, 4.1]}],
         "hero": [{"kind": "headDrop", "f": 12, "len": 34}, {"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"storm": {"keys": [[0, 0.4]], "rain": 0.44},
             "blockProps": [cloud([h20[0], 3.0, h20[2]]), bread_prop([12.8, 1.15, 3.95], count=2),
                            puddle_prop([14.2, 0.02, 4.1], w=1.2)]},
        style="two_shot", view={"look": [13.3, 1.25, 3.9], "dx": -0.3, "y": 2.15, "dz": 5.4, "fov": 46})

    # 21 hugs tray close and goes inside
    fr21 = [13.0, 0.0, 2.75]
    add("21", "rain-day", "friend",
        {"friend": {"walk": {"via": [[11.9, 0.0, 2.95], fr21], "speed": 0.07}, "facing": 0},
         "hero": {"at": [15.4, 0.0, 4.4], "facing": 6}},
        {"friend": [{"kind": "hold", "f": 0, "len": 9999, "item": "bread"}, {"kind": "present", "f": 6, "len": 30, "target": [fr21[0] + 0.35, 1.24, fr21[2] + 0.05]}],
         "hero": [{"kind": "headDrop", "f": 8, "len": 30}, {"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"storm": {"keys": [[0, 0.42]], "rain": 0.46},
             "blockProps": [cloud([15.4, 3.05, 4.4]), doorway_frame([13.0, 0.0, 0.9]),
                            tray_tokens([{"f": 0, "at": [11.95, 1.22, 3.0]}, {"f": 26, "at": [13.0, 1.24, 2.8], "ease": "inOut"}])]},
        style="medium", view={"look": [13.6, 1.25, 3.1], "dx": 0.4, "y": 2.15, "dz": 5.8, "fov": 48})

    # 22 sat alone by the well while rain drummed on stones
    h22 = [3.4, 0.0, 3.9]
    add("22", "rain-day", "hero",
        {"hero": {"at": h22, "facing": -12}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "tuck", "f": 0, "len": 9999}, {"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "headDrop", "f": 14, "len": 36}]},
        raw={"storm": {"keys": [[0, 0.55]], "rain": 0.6},
             "bursts": [{"f": 8, "at": [3.4, 0.25, 4.4], "colors": ["#68b0df", "#c9e5f7"], "n": 12, "speed": 1.4},
                        {"f": 26, "at": [2.2, 0.25, 4.2], "colors": ["#68b0df", "#c9e5f7"], "n": 10, "speed": 1.3}],
             "blockProps": [cloud([h22[0], 3.05, h22[2] + 0.15]),
                            puddle_prop([h22[0], 0.02, h22[2] + 0.6], w=2.2), puddle_prop([2.0, 0.02, 4.3], w=1.2),
                            bucket_prop([2.15, 0.55, 2.65], full=False, tags=("bucket", "well"))]},
        style="three_quarter", view={"look": [3.2, 1.15, 3.7], "dx": -1.1, "y": 2.3, "dz": 7.1, "fov": 50})

    # 23 kid at square edge pointed and laughed
    h23, k23 = [2.6, 0.0, 4.8], [0.3, 0.0, 4.6]
    add("23", "rain-day", "group:kid1,kid2,hero",
        {"kid1": {"at": k23, "facing": -58},
         "kid2": {"at": [-1.6, 0.0, 5.1], "facing": -20},
         "hero": {"at": h23, "facing": 12}},
        {"kid1": [{"kind": "point", "f": 4, "len": 34, "target": [h23[0], 1.35, h23[2]]}, {"kind": "expr", "f": 0, "expr": "excited"},
                  {"kind": "bounce", "f": 0, "len": 44}],
         "kid2": [{"kind": "expr", "f": 2, "expr": "excited"}, {"kind": "bounce", "f": 6, "len": 36}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 14, "len": 30}, {"kind": "expr", "f": 6, "expr": "sad"}]},
        raw={"storm": {"keys": [[0, 0.42]], "rain": 0.46},
             "bursts": [{"f": 10, "at": [1.4, 1.8, 4.8], "colors": ["#f0d65a", "#ffffff"], "n": 8, "speed": 1.2}],
             "blockProps": [cloud([h23[0], 3.05, h23[2]]), puddle_prop([1.4, 0.02, 5.1], w=2.0)]},
        style="wide", view={"look": [0.6, 1.35, 4.8], "dx": 1.3, "y": 2.55, "dz": 7.8, "fov": 52})

    # 24 friends slid their blanket away
    h24 = [2.5, 0.0, 4.8]
    add("24", "rain-day", "group:hero,kid2,kid3",
        {"hero": {"at": h24, "facing": 10},
         "kid2": {"walk": {"via": [[0.4, 0.0, 4.6], [-2.0, 0.0, 5.2]], "speed": 0.055}, "facing": 69},
         "kid3": {"walk": {"via": [[-0.4, 0.0, 5.0], [-2.6, 0.0, 5.5]], "speed": 0.055}, "facing": 78}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "sad"}],
         "kid2": [{"kind": "reach", "f": 0, "len": 36, "target": [-0.4, 0.2, 4.9]}],
         "kid3": [{"kind": "reach", "f": 4, "len": 32, "target": [-0.9, 0.2, 5.1]}]},
        raw={"storm": {"keys": [[0, 0.4]], "rain": 0.44},
             "blockProps": [cloud([h24[0], 3.05, h24[2]]),
                            blanket_prop([{"f": 0, "at": [0.2, 0.06, 4.85]}, {"f": 44, "at": [-2.4, 0.06, 5.3], "ease": "inOut"}]),
                            puddle_prop([2.4, 0.02, 5.1], w=1.7)]},
        style="wide", view={"look": [0.0, 1.1, 4.9], "dx": 1.2, "y": 2.5, "dz": 7.8, "fov": 52})

    # 25 noticed long crack in bakery chimney
    fcrack25 = W("25", "crack")
    h25 = [11.5, 0.0, 4.3]
    add("25", "rain-day", "hero",
        {"hero": {"at": h25, "facing": -58},
         "baker": {"at": [14.8, 0.0, 4.4], "facing": 10}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 4, "len": 42},
                  {"kind": "present", "f": max(0, fcrack25 - 6), "len": 26, "target": [13.2, 5.0, 1.4]}],
         "baker": [{"kind": "shuffle", "f": 2, "len": 34}]},
        raw={"storm": {"keys": [[0, 0.28]], "rain": 0.32},
             "bursts": [{"f": max(0, fcrack25), "at": [12.5, 6.2, -0.8], "colors": ["#302b2b", "#6d6560"], "n": 8, "speed": 1.2}],
             "blockProps": [cloud([h25[0], 3.05, h25[2]]), crack_prop([12.28, 4.8, -0.92]),
                            bread_prop([9.8, 1.12, 1.75]), doorway_frame([13.0, 0.0, 1.0])]},
        style="three_quarter", view={"look": [12.0, 3.9, 1.8], "dx": -0.8, "y": 2.55, "dz": 9.2, "fov": 52})

    # 26 dry firewood stacked beside doorway
    h26 = [15.9, 0.0, 4.5]
    add("26", "rain-day", "hero",
        {"hero": {"at": h26, "facing": -74},
         "friend": {"at": [13.0, 0.0, 3.4], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 6, "len": 30, "target": [17.5, 1.2, 2.2]},
                  {"kind": "expr", "f": 10, "expr": "worried"}],
         "friend": [{"kind": "pose", "f": 0, "len": 40}]},
        raw={"storm": {"keys": [[0, 0.28]], "rain": 0.32},
             "blockProps": [cloud([h26[0], 3.05, h26[2]]),
                            bp_at([17.8, 0.1, 2.2], [
                                _box([2.4, 0.34, 0.72], color="#8c5c33"), _box([2.3, 0.34, 0.72], color="#a16b3b", off=[0, 0.34, 0]),
                                _box([2.2, 0.34, 0.70], color="#7c4f2b", off=[0, 0.68, 0]), _box([1.3, 0.32, 0.66], color="#996235", off=[0.1, 1.02, 0]),
                            ], tags=["firewood", "woodpile", "wood"]),
                            doorway_frame([13.0, 0.0, 1.0]), puddle_prop([14.8, 0.02, 4.3], w=2.0)]},
        style="medium", view={"look": [16.1, 1.35, 3.1], "dx": 0.5, "y": 2.3, "dz": 7.2, "fov": 50})

    # 27 stayed far from everyone
    h27 = [-8.2, 0.0, 5.3]
    add("27", "rain-day", "hero",
        {"hero": {"walk": {"via": [[-9.6, 0.0, 5.2], h27], "speed": 0.045}, "facing": -20},
         "kid1": {"at": [4.6, 0.0, 4.8], "facing": 0},
         "kid2": {"at": [6.0, 0.0, 5.0], "facing": 0},
         "kid3": {"at": [5.4, 0.0, 5.5], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsCrossed", "f": 0, "len": 60}, {"kind": "headDrop", "f": 14, "len": 34}],
         "kid1": [{"kind": "pose", "f": 0, "len": 40}], "kid2": [{"kind": "pose", "f": 0, "len": 40}], "kid3": [{"kind": "pose", "f": 0, "len": 40}]},
        raw={"storm": {"keys": [[0, 0.36]], "rain": 0.4},
             "blockProps": [cloud([h27[0], 3.05, h27[2]]), puddle_prop([h27[0], 0.02, h27[2] + 0.4], w=1.6)]},
        style="wide", view={"look": [-1.0, 1.5, 4.9], "dx": 1.0, "y": 2.8, "dz": 11.2, "fov": 54})

    # ================================================================== 28-29 rain-day at the well
    # 28 spent afternoon hiding behind the old stone well
    h28 = [3.3, 0.0, 3.0]
    add("28", "rain-day", "hero",
        {"hero": {"at": h28, "facing": -18}},
        {"hero": [{"kind": "crouch", "f": 0, "len": 9999}, {"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "lookHands", "f": 12, "len": 30}, {"kind": "expr", "f": 8, "expr": "sad"}]},
        raw={"storm": {"keys": [[0, 0.42]], "rain": 0.46},
             "bursts": [{"f": 12, "at": [2.2, 1.2, 2.4], "colors": ["#6fb4df", "#c9e6f8"], "n": 8, "speed": 1.0}],
             "blockProps": [cloud([h28[0], 2.75, h28[2]]), bucket_prop([2.3, 0.85, 2.2], full=False, tags=("bucket",)),
                            puddle_prop([3.0, 0.02, 3.3], w=1.4)]},
        style="three_quarter", view={"look": [2.7, 1.35, 2.9], "dx": 0.9, "y": 2.35, "dz": 7.2, "fov": 50})

    # 29 well bucket filled and overflowed
    f29 = W("29", "filled")
    add("29", "rain-day", "hero",
        {"hero": {"at": [3.1, 0.0, 2.55], "facing": 34}},
        {"hero": [{"kind": "kneel", "f": 0, "len": 9999}, {"kind": "reach", "f": 4, "len": 34, "target": [2.45, 1.2, 3.35]},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": max(0, f29), "expr": "shock"}]},
        raw={"storm": {"keys": [[0, 0.38]], "rain": 0.42},
             "bursts": [{"f": max(0, f29), "at": [2.45, 1.25, 3.35], "colors": ["#67b2e1", "#d7effc"], "n": 14, "speed": 1.8},
                        {"f": max(6, f29 + 12), "at": [2.45, 0.85, 3.35], "colors": ["#5aa9dc", "#bfe2f7"], "n": 12, "speed": 1.6}],
             "blockProps": [cloud([3.1, 2.9, 2.55]), bucket_prop([2.45, 0.95, 3.35], full=True),
                            bp_at([2.45, 1.42, 3.35], [_box([0.08, 0.6, 0.08], color="#5eb0e2"), _box([0.16, 0.06, 1.1], color="#7bc4ee", off=[0, 0.6, 0])], tags=["water", "overflow"]),
                            puddle_prop([2.6, 0.02, 3.6], w=1.8)]},
        style="medium", view={"look": [2.75, 1.15, 3.1], "dx": 0.6, "y": 2.1, "dz": 5.8, "fov": 46})

    # ================================================================== 30-47 fire-dusk
    # 30 watched sky turn orange from the square
    h30 = [2.4, 0.0, 4.8]
    add("30", "fire-dusk", "group:hero,friend",
        {"hero": {"at": h30, "facing": -14},
         "friend": {"at": [3.5, 0.0, 4.9], "facing": -10}},
        {"hero": [{"kind": "lookUp", "f": 0, "len": 60}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 14, "expr": "worried"}],
         "friend": [{"kind": "pose", "f": 0, "len": 50}, {"kind": "lookUp", "f": 8, "len": 40}]},
        raw={"sunDisc": {"size": 1.4},
             "bursts": [{"f": 8, "at": [3.0, 5.2, 2.4], "colors": ["#ff9a45", "#ffcf72"], "n": 16, "speed": 1.8}],
             "blockProps": [cloud([h30[0], 2.9, h30[2]], small=True, dark=False),
                            sun_prop([4.6, 5.6, 1.6], scale=1.5)]},
        style="wide", view={"look": [3.0, 3.1, 3.4], "dx": 1.0, "y": 2.9, "dz": 10.0, "fov": 54})

    # 31 sharp crack from the bakery chimney
    f31 = W("31", "crack")
    add("31", "fire-dusk", "group:hero,baker",
        {"hero": {"at": [8.4, 0.0, 4.5], "facing": -70},
         "baker": {"at": [12.0, 0.0, 4.4], "facing": -10}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "point", "f": 2, "len": 34, "target": [12.5, 5.0, 1.4]}],
         "baker": [{"kind": "doubleTake", "f": 4, "len": 20}, {"kind": "expr", "f": 6, "expr": "shock"}]},
        raw={"bursts": [{"f": max(0, f31), "at": [12.5, 6.0, -0.7], "colors": ["#2c2626", "#7c6b60", "#ff9c4a"], "n": 14, "speed": 2.0}],
             "blockProps": [cloud([8.4, 2.95, 4.5]), crack_prop([12.28, 4.7, -0.92]),
                            bread_prop([9.8, 1.12, 1.75]), doorway_frame([13.0, 0.0, 1.0])]},
        style="wide", view={"look": [10.4, 3.0, 2.6], "dx": -0.4, "y": 2.7, "dz": 9.8, "fov": 54})

    # 32 sparks jumped from chimney to woodpile
    f32 = W("32", "sparks")
    h32 = [14.6, 0.0, 4.5]
    add("32", "fire-dusk", "group:hero,baker",
        {"hero": {"at": h32, "facing": -58},
         "baker": {"at": [15.7, 0.0, 4.3], "facing": -22}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "point", "f": 4, "len": 32, "target": [17.4, 1.4, 2.2]}],
         "baker": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "panicJump", "f": max(0, f32 + 4), "len": 16}]},
        raw={"bursts": [{"f": max(0, f32), "at": [12.6, 5.9, -0.6], "colors": ["#ffb347", "#ff7a1f", "#ffd97a"], "n": 16, "speed": 2.6},
                        {"f": max(4, f32 + 16), "at": [17.6, 1.0, 2.0], "colors": ["#ffb347", "#ff7a1f"], "n": 14, "speed": 2.0}],
             "blockProps": [cloud([h32[0], 2.95, h32[2]]), crack_prop([12.28, 4.7, -0.92]),
                            bp_path([{"f": 0, "at": [12.8, 6.0, -0.4]}, {"f": max(10, f32 + 18), "at": [17.6, 1.2, 2.0], "ease": "inOut"}],
                                    [_box([0.16, 0.16, 0.16], color="#ffb23d"), _box([0.19, 0.19, 0.19], color="#ff7a1f", off=[0.7, -0.5, 0.3]),
                                     _box([0.15, 0.15, 0.15], color="#ffe08a", off=[1.4, -1.0, 0.5])], tags=["sparks", "fire"]),
                            bp_at([17.8, 0.1, 2.2], [_box([2.4, 0.34, 0.72], color="#8c5c33"), _box([2.3, 0.34, 0.72], color="#a16b3b", off=[0, 0.34, 0]), _box([2.2, 0.34, 0.70], color="#7c4f2b", off=[0, 0.68, 0])], tags=["woodpile", "wood"])]},
        style="three_quarter", view={"look": [15.0, 2.35, 3.1], "dx": -0.5, "y": 2.55, "dz": 8.4, "fov": 52})

    # 33 whole woodpile bursts into flame beside the door
    f33 = W("33", "burst")
    add("33", "fire-dusk", "group:hero,baker",
        {"hero": {"at": [14.4, 0.0, 4.8], "facing": -34},
         "baker": {"at": [13.0, 0.0, 4.2], "facing": -18}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsUp", "f": max(0, f33 - 2), "len": 28}, {"kind": "expr", "f": 4, "expr": "shock"}],
         "baker": [{"kind": "panicJump", "f": max(0, f33), "len": 18}, {"kind": "armsUp", "f": max(4, f33 + 8), "len": 26}, {"kind": "expr", "f": 2, "expr": "shock"}]},
        raw={"fires": [{"cells": [[17, 0, 1], [18, 0, 1], [19, 0, 1], [17, 1, 1], [18, 1, 1], [19, 1, 1]], "f0": max(0, f33 - 6), "life": 90, "h": 1.1, "smoke": True, "light": 1.3}],
             "bursts": [{"f": max(0, f33), "at": [18.0, 1.3, 2.0], "colors": ["#ffb43c", "#ff6a1a", "#ffe08a"], "n": 20, "speed": 2.4}],
             "blockProps": [cloud([14.4, 3.0, 4.8]), doorway_frame([13.0, 0.0, 1.0]), puddle_prop([15.2, 0.02, 4.4], w=1.6)]},
        style="wide", view={"look": [15.6, 1.65, 3.1], "dx": -0.5, "y": 2.65, "dz": 9.0, "fov": 54})

    # 34 smoke rolled across bread table into street
    f34 = W("34", "smoke")
    add("34", "fire-dusk", "hero",
        {"hero": {"at": [4.5, 0.0, 4.65], "facing": -62}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headGrab", "f": 6, "len": 34}, {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"bursts": [{"f": max(0, f34), "at": [10.2, 1.8, 2.8], "colors": ["#7d858c", "#b0b4b7", "#545a60"], "n": 16, "speed": 1.7},
                        {"f": max(8, f34 + 14), "at": [5.8, 1.7, 4.0], "colors": ["#7d858c", "#b0b4b7", "#545a60"], "n": 14, "speed": 1.5}],
             "blockProps": [cloud([4.5, 3.0, 4.65]), bread_prop([10.4, 1.12, 1.75]),
                            smoke_prop([{"f": 0, "at": [10.6, 1.6, 1.4]}, {"f": 26, "at": [10.0, 1.55, 4.3], "ease": "inOut"}, {"f": 56, "at": [5.8, 1.85, 4.85], "ease": "inOut"}]),
                            doorway_frame([13.0, 0.0, 1.0])]},
        style="wide", view={"look": [7.3, 1.65, 3.2], "dx": 0.4, "y": 2.55, "dz": 12.6, "fov": 54})

    # 35 baker shouted and dragged out two buckets
    add("35", "fire-dusk", "two:baker,hero",
        {"baker": {"walk": {"via": [[13.1, 0.0, 2.0], [12.2, 0.0, 4.0]], "speed": 0.08}, "facing": -18},
         "hero": {"at": [9.9, 0.0, 4.7], "facing": 14}},
        {"baker": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsUp", "f": 6, "len": 24},
                   {"kind": "reach", "f": 12, "len": 28, "target": [11.5, 0.6, 4.2]}, {"kind": "expr", "f": 0, "expr": "angry"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"fires": [{"cells": [[17, 0, 1], [18, 0, 1], [19, 0, 1], [18, 1, 1]], "f0": 0, "life": 90, "h": 0.9, "smoke": True, "light": 1.2}],
             "blockProps": [cloud([9.9, 3.0, 4.7]), doorway_frame([13.0, 0.0, 1.0]),
                            bucket_prop([{"f": 0, "at": [12.9, 0.08, 1.5]}, {"f": 24, "at": [11.3, 0.08, 4.15], "ease": "inOut"}]),
                            bucket_prop([{"f": 0, "at": [12.2, 0.08, 1.5]}, {"f": 30, "at": [12.8, 0.08, 4.45], "ease": "inOut"}])]},
        style="two_shot", view={"look": [11.8, 1.25, 3.7], "dx": 0.4, "y": 2.3, "dz": 6.8, "fov": 50})

    # 36 flames covered the whole bakery doorway
    f36 = W("36", "Flames")
    add("36", "fire-dusk", "group:hero,baker",
        {"hero": {"at": [10.2, 0.0, 4.8], "facing": 16},
         "baker": {"at": [12.1, 0.0, 4.0], "facing": -20}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 12, "len": 30}, {"kind": "expr", "f": 4, "expr": "worried"}],
         "baker": [{"kind": "armsUp", "f": 4, "len": 34}, {"kind": "expr", "f": 2, "expr": "shock"}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [12, 1, 1], [13, 1, 1], [14, 1, 1], [13, 2, 1]], "f0": 0, "life": 90, "h": 1.25, "smoke": True, "light": 1.4}],
             "bursts": [{"f": max(0, f36), "at": [13.0, 1.8, 1.6], "colors": ["#ffb13b", "#ff5d17", "#ffe28a"], "n": 18, "speed": 2.2}],
             "blockProps": [cloud([10.2, 3.0, 4.8]), doorway_frame([13.0, 0.0, 1.0]), puddle_prop([11.4, 0.02, 4.4], w=1.5)]},
        style="three_quarter", view={"look": [12.2, 1.65, 2.8], "dx": -0.6, "y": 2.55, "dz": 8.4, "fov": 52})

    # 37 girl ran back for her tray
    add("37", "fire-dusk", "two:hero,friend",
        {"friend": {"walk": {"via": [[10.4, 0.0, 4.0], [12.2, 0.0, 3.6]], "speed": 0.085}, "facing": -42},
         "hero": {"at": [8.8, 0.0, 4.8], "facing": 12}},
        {"friend": [{"kind": "present", "f": 4, "len": 32, "target": [12.62, 1.25, 3.52]}, {"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "panicJump", "f": 10, "len": 14}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsUp", "f": 8, "len": 26}, {"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [13, 1, 1]], "f0": 0, "life": 90, "h": 1.0, "smoke": True, "light": 1.2}],
             "bursts": [{"f": 12, "at": [12.6, 1.2, 1.8], "colors": ["#ffb23c", "#ff6b1f"], "n": 10, "speed": 1.8}],
             "blockProps": [cloud([8.8, 3.0, 4.8]), doorway_frame([13.0, 0.0, 1.0]),
                            tray_tokens([{"f": 0, "at": [10.5, 1.22, 4.0]}, {"f": 38, "at": [12.55, 1.23, 3.52], "ease": "inOut"}])]},
        style="two_shot", view={"look": [10.8, 1.3, 3.7], "dx": 0.6, "y": 2.45, "dz": 7.4, "fov": 52})

    # 38 flames blocked the door before she came out
    f38 = W("38", "blocked")
    add("38", "fire-dusk", "group:friend,baker",
        {"friend": {"at": [13.0, 0.0, 2.5], "facing": 0},
         "baker": {"at": [10.5, 0.0, 4.4], "facing": -12},
         "hero": {"at": [15.4, 0.0, 4.6], "facing": 12}},
        {"friend": [{"kind": "headGrab", "f": 0, "len": 36}, {"kind": "expr", "f": 0, "expr": "shock"}, {"kind": "fallBack", "f": max(0, f38), "len": 14}],
         "baker": [{"kind": "armsUp", "f": 4, "len": 32}, {"kind": "talk", "f": 0, "len": 9999}],
         "hero": [{"kind": "headDrop", "f": 10, "len": 30}, {"kind": "expr", "f": 2, "expr": "worried"}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [12, 1, 1], [13, 1, 1], [14, 1, 1], [13, 2, 1]], "f0": 0, "life": 90, "h": 1.25, "smoke": True, "light": 1.4}],
             "bursts": [{"f": 10, "at": [13.0, 1.5, 1.7], "colors": ["#ffb13b", "#ff5a15"], "n": 14, "speed": 2.0}],
             "blockProps": [cloud([15.4, 3.0, 4.6]), doorway_frame([13.0, 0.0, 1.0])]},
        style="wide", view={"look": [12.8, 1.45, 2.6], "dx": 0.3, "y": 2.45, "dz": 8.4, "fov": 52})

    # 39 pounds on the wood and yells for help
    add("39", "fire-dusk", "group:friend,hero,baker",
        {"friend": {"at": [12.0, 0.0, 2.3], "facing": -55},
         "hero": {"at": [9.8, 0.0, 4.8], "facing": 8},
         "baker": {"at": [14.8, 0.0, 4.4], "facing": -8}},
        {"friend": [{"kind": "knock", "f": 0, "len": 40, "target": [12.75, 1.35, 1.8]}, {"kind": "scream", "f": 14, "len": 30}, {"kind": "expr", "f": 0, "expr": "shock"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsCrossed", "f": 0, "len": 50}],
         "baker": [{"kind": "panicJump", "f": 6, "len": 16}, {"kind": "armsUp", "f": 14, "len": 26}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [12, 1, 1], [13, 1, 1], [14, 1, 1]], "f0": 0, "life": 90, "h": 1.15, "smoke": True, "light": 1.3}],
             "bursts": [{"f": 12, "at": [12.8, 1.35, 1.75], "colors": ["#ffb13b", "#ff6a1a", "#e9c08a"], "n": 12, "speed": 1.8}],
             "blockProps": [cloud([9.8, 3.0, 4.8]), doorway_frame([13.0, 0.0, 1.0])]},
        style="three_quarter", view={"look": [12.5, 1.4, 2.7], "dx": -0.5, "y": 2.3, "dz": 6.8, "fov": 50})

    # 40 baker splashes a bucket and fire jumps
    f40 = W("40", "jumped")
    add("40", "fire-dusk", "two:baker,hero",
        {"baker": {"at": [11.2, 0.0, 4.0], "facing": -52},
         "hero": {"at": [9.4, 0.0, 4.7], "facing": 10}},
        {"baker": [{"kind": "throw", "f": max(0, f40 - 8), "target": [12.7, 1.3, 1.8]}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 2, "expr": "angry"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headGrab", "f": max(0, f40), "len": 26}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [12, 1, 1], [13, 1, 1], [14, 1, 1], [13, 2, 1], [12, 2, 1]], "f0": 0, "life": 90, "h": 1.45, "smoke": True, "light": 1.4}],
             "bursts": [{"f": max(0, f40 - 4), "at": [12.6, 1.4, 1.9], "colors": ["#6fb8e6", "#ffe08a"], "n": 12, "speed": 1.9},
                        {"f": max(4, f40 + 4), "at": [13.0, 2.1, 1.6], "colors": ["#ffb13b", "#ff5a15"], "n": 16, "speed": 2.4}],
             "blockProps": [cloud([9.4, 3.0, 4.7]), doorway_frame([13.0, 0.0, 1.0]),
                            bucket_prop([{"f": 0, "at": [11.4, 0.72, 3.75]}, {"f": max(10, f40 - 4), "at": [11.9, 1.15, 3.3], "ease": "cubicOut"}], full=True),
                            bp_path([{"f": max(0, f40 - 8), "at": [11.9, 1.2, 3.2], "hidden": True},
                                     {"f": max(1, f40 - 6), "at": [11.9, 1.25, 3.2], "hidden": False},
                                     {"f": max(10, f40 + 2), "at": [12.8, 1.35, 1.9], "ease": "cubicOut"}],
                                    [_box([0.22, 0.12, 0.5], color="#6bb6e6"), _box([0.14, 0.1, 0.4], color="#cfeaf9", off=[0.2, 0.1, 0])], tags=["water", "splash"])]},
        style="two_shot", view={"look": [11.4, 1.45, 3.0], "dx": -0.3, "y": 2.35, "dz": 7.2, "fov": 52})

    # 41 ran to the well and turned the handle
    add("41", "fire-dusk", "hero",
        {"hero": {"walk": {"via": [[4.8, 0.0, 3.2], [3.4, 0.0, 3.0]], "speed": 0.105}, "facing": -52}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 18, "len": 30, "target": [2.6, 1.3, 2.35]},
                  {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"bursts": [{"f": 16, "at": [2.6, 1.1, 2.4], "colors": ["#8fd0ee", "#d9f1ff"], "n": 8, "speed": 1.2}],
             "blockProps": [cloud([{"f": 0, "at": [4.8, 3.0, 3.2]}, {"f": 36, "at": [3.4, 2.9, 3.0], "ease": "inOut"}]),
                            bp_at([2.45, 1.05, 2.35], [_box([0.16, 0.16, 0.9], color="#77706a"), _box([0.16, 0.16, 0.9], color="#77706a", off=[0.5, 0, 0]),
                                                      _box([0.7, 0.14, 0.14], color="#5e5a57", off=[0.25, 0.34, 0.25])], tags=["handle", "well"]),
                            bucket_prop([2.35, 0.86, 2.25], full=False), puddle_prop([3.1, 0.02, 3.1], w=1.5)]},
        style="medium", view={"look": [4.4, 1.35, 3.7], "dx": 0.7, "y": 2.35, "dz": 6.6, "fov": 50})

    # 42 cold water rushed into the empty bucket
    f42 = W("42", "rushed")
    add("42", "fire-dusk", "hero",
        {"hero": {"at": [2.9, 0.0, 3.15], "facing": -52}},
        {"hero": [{"kind": "kneel", "f": 0, "len": 9999}, {"kind": "present", "f": 4, "len": 34, "target": [2.25, 1.05, 2.5]},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": max(0, f42), "expr": "excited"}]},
        raw={"bursts": [{"f": max(0, f42), "at": [2.3, 1.25, 2.45], "colors": ["#67b3e2", "#d8effc"], "n": 16, "speed": 1.9}],
             "blockProps": [cloud([2.9, 2.85, 3.15]), bucket_prop([2.25, 0.95, 2.45], full=False),
                            bp_path([{"f": 0, "at": [2.1, 1.9, 2.1], "hidden": True}, {"f": max(1, f42 - 4), "at": [2.2, 1.75, 2.35], "hidden": False},
                                     {"f": max(8, f42 + 8), "at": [2.25, 1.22, 2.45], "ease": "cubicOut"}],
                                    [_box([0.30, 0.9, 0.18], color="#62b0df"), _box([0.18, 0.35, 0.14], color="#a9d8f2", off=[0.16, 0.4, 0])], tags=["water"]),
                            puddle_prop([2.5, 0.02, 2.9], w=1.5)]},
        style="medium", view={"look": [2.45, 1.0, 2.7], "dx": 0.5, "y": 2.0, "dz": 5.2, "fov": 46})

    # 43 carried the full bucket toward the bakery
    add("43", "fire-dusk", "hero",
        {"hero": {"walk": {"via": [[3.9, 0.0, 3.9], [7.2, 0.0, 4.5]], "speed": 0.085}, "facing": -58}},
        {"hero": [{"kind": "hold", "f": 0, "len": 9999, "item": "water_bucket"}, {"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [13, 1, 1]], "f0": 0, "life": 90, "h": 1.0, "smoke": True, "light": 1.2}],
             "bursts": [{"f": 10, "at": [5.4, 1.0, 4.2], "colors": ["#69b4e2", "#d6effc"], "n": 8, "speed": 1.2}],
             "blockProps": [cloud([{"f": 0, "at": [3.9, 2.95, 3.9]}, {"f": 38, "at": [7.2, 3.0, 4.5], "ease": "inOut"}]),
                            bucket_prop([{"f": 0, "at": [4.25, 0.62, 3.82]}, {"f": 38, "at": [7.55, 0.68, 4.42], "ease": "inOut"}], full=True),
                            puddle_prop([5.6, 0.02, 4.2], w=1.4)]},
        style="three_quarter", view={"look": [5.8, 1.25, 4.2], "dx": 0.8, "y": 2.4, "dz": 6.6, "fov": 50})

    # 44 splashed water and the fire hissed into steam
    f44 = W("44", "hissed")
    add("44", "fire-dusk", "hero",
        {"hero": {"at": [10.0, 0.0, 4.35], "facing": -50},
         "baker": {"at": [11.4, 0.0, 4.6], "facing": -25}},
        {"hero": [{"kind": "throw", "f": max(0, f44 - 10), "target": [12.9, 1.2, 1.8]}, {"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "expr", "f": 4, "expr": "worried"}],
         "baker": [{"kind": "armsUp", "f": 8, "len": 30}, {"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [12, 1, 1], [13, 1, 1], [14, 1, 1], [13, 2, 1]], "f0": 0, "life": 70, "h": 1.2, "smoke": True, "light": 1.3}],
             "bursts": [{"f": max(0, f44), "at": [12.8, 1.45, 1.8], "colors": ["#e9eef1", "#b9c3c8", "#8ab8d0"], "n": 16, "speed": 1.8}],
             "blockProps": [cloud([10.0, 3.0, 4.35]), doorway_frame([13.0, 0.0, 1.0]),
                            smoke_prop([{"f": 0, "at": [12.8, 1.6, 1.8], "hidden": True}, {"f": max(1, f44 - 2), "at": [12.8, 1.6, 1.8], "hidden": False},
                                        {"f": 48, "at": [12.6, 2.8, 2.4], "ease": "inOut"}], color="#d7dde0"),
                            bp_path([{"f": max(0, f44 - 8), "at": [10.4, 1.1, 3.7], "hidden": True}, {"f": max(1, f44 - 6), "at": [10.4, 1.25, 3.7], "hidden": False},
                                     {"f": max(8, f44 + 4), "at": [12.7, 1.35, 1.95], "ease": "cubicOut"}],
                                    [_box([0.2, 0.14, 0.5], color="#66b2e1"), _box([0.14, 0.1, 0.36], color="#cfeaf9", off=[0.15, 0.1, 0])], tags=["water", "splash"])]},
        style="three_quarter", view={"look": [11.4, 1.5, 3.0], "dx": -0.5, "y": 2.35, "dz": 7.4, "fov": 52})

    # 45 one bucket is nothing against the flames
    f45 = W("45", "nothing")
    add("45", "fire-dusk", "hero",
        {"hero": {"at": [10.0, 0.0, 4.65], "facing": -22},
         "baker": {"at": [11.6, 0.0, 4.55], "facing": -14}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": max(0, f45), "len": 32}, {"kind": "expr", "f": 4, "expr": "sad"}],
         "baker": [{"kind": "headGrab", "f": 0, "len": 34}, {"kind": "expr", "f": 2, "expr": "worried"}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [12, 1, 1], [13, 1, 1], [14, 1, 1], [13, 2, 1], [12, 2, 1], [14, 2, 1], [17, 0, 1], [18, 0, 1], [18, 1, 1]], "f0": 0, "life": 90, "h": 1.45, "smoke": True, "light": 1.5}],
             "bursts": [{"f": 12, "at": [13.0, 2.0, 1.8], "colors": ["#ffb13b", "#ff5714"], "n": 18, "speed": 2.3}],
             "blockProps": [cloud([10.0, 3.0, 4.65]), doorway_frame([13.0, 0.0, 1.0]), bucket_prop([9.45, 0.10, 4.2], full=False),
                            puddle_prop([9.8, 0.02, 4.7], w=1.3)]},
        style="wide", view={"look": [11.6, 1.65, 2.8], "dx": -0.7, "y": 2.65, "dz": 9.2, "fov": 54})

    # 46 baker caught my shoulder and pulled me back
    add("46", "fire-dusk", "two:hero,baker",
        {"baker": {"at": [10.7, 0.0, 4.4], "facing": 55},
         "hero": {"walk": {"via": [[9.7, 0.0, 4.5], [8.8, 0.0, 4.72]], "speed": 0.055}, "facing": -35}},
        {"baker": [{"kind": "reach", "f": 0, "len": 44, "target": [9.55, 1.25, 4.58]}, {"kind": "talk", "f": 4, "len": 9999}, {"kind": "expr", "f": 2, "expr": "angry"}],
         "hero": [{"kind": "backWalk", "f": 0, "len": 24}, {"kind": "expr", "f": 6, "expr": "shock"}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [13, 1, 1]], "f0": 0, "life": 90, "h": 1.0, "smoke": True, "light": 1.2}],
             "blockProps": [cloud([9.6, 3.0, 4.55]), doorway_frame([13.0, 0.0, 1.0]), bucket_prop([8.2, 0.10, 4.8], full=False)]},
        style="two_shot", view={"look": [9.7, 1.25, 4.5], "dx": 0.4, "y": 2.2, "dz": 5.4, "fov": 48})

    # 47 "It's too hot! ... Get away from the door!"
    add("47", "fire-dusk", "two:baker,hero",
        {"baker": {"at": [10.1, 0.0, 4.3], "facing": 48},
         "hero": {"at": [8.8, 0.0, 4.7], "facing": -32}},
        {"baker": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "scream", "f": 16, "len": 28},
                    {"kind": "point", "f": 22, "len": 24, "target": [9.4, 1.35, 4.62]}, {"kind": "expr", "f": 0, "expr": "angry"}],
         "hero": [{"kind": "headDrop", "f": 8, "len": 34}, {"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [13, 1, 1], [13, 2, 1]], "f0": 0, "life": 90, "h": 1.15, "smoke": True, "light": 1.3}],
             "bursts": [{"f": 16, "at": [13.0, 1.8, 1.7], "colors": ["#ffb13b", "#ff5a15"], "n": 12, "speed": 1.9}],
             "blockProps": [cloud([8.8, 3.0, 4.7]), doorway_frame([13.0, 0.0, 1.0]), smoke_prop([{"f": 0, "at": [12.2, 2.2, 1.8]}, {"f": 44, "at": [11.6, 2.7, 3.0], "ease": "inOut"}])]},
        style="two_shot", view={"look": [9.6, 1.28, 4.5], "dx": 0.4, "y": 2.15, "dz": 5.2, "fov": 46})

    # ================================================================== 48-59 storm-night
    # 48 cloud boiled above me and I felt tight inside
    h48 = [8.6, 0.0, 4.7]
    add("48", "storm-night", "hero",
        {"hero": {"at": h48, "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 18, "len": 30}, {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"storm": {"keys": [[0, 0.55], [55, 0.86]], "rain": 0.72},
             "bursts": [{"f": 8, "at": [h48[0], 3.4, h48[2]], "colors": ["#4d5868", "#8eb6d8", "#28313e"], "n": 14, "speed": 1.8},
                        {"f": 32, "at": [h48[0], 3.6, h48[2]], "colors": ["#d7e8f6", "#7aa3c4"], "n": 12, "speed": 1.6}],
             "blockProps": [cloud([h48[0], 3.15, h48[2]]),
                            bp_at([h48[0], 3.55, h48[2]], [_box([1.3, 0.65, 1.0], color="#3c4757"), _box([0.8, 0.55, 0.8], color="#576577", off=[0.7, 0.2, 0.1])], tags=["cloud", "boil"]),
                            puddle_prop([h48[0], 0.02, h48[2] + 0.45], w=1.6)]},
        style="low_angle", view={"look": [h48[0], 2.1, h48[2]], "dx": 0.6, "y": 2.15, "dz": 5.8, "fov": 50})

    # 49 every kid watched from behind the wall
    add("49", "storm-night", "group:kid1,kid2,kid3",
        {"kid1": {"at": [3.2, 0.0, 5.55], "facing": 0},
         "kid2": {"at": [4.4, 0.0, 5.75], "facing": 0},
         "kid3": {"at": [5.6, 0.0, 5.55], "facing": 0},
         "hero": {"at": [8.5, 0.0, 4.7], "facing": 0}},
        {"kid1": [{"kind": "peek", "f": 0, "len": 50}, {"kind": "expr", "f": 4, "expr": "worried"}],
         "kid2": [{"kind": "peek", "f": 4, "len": 46}, {"kind": "expr", "f": 6, "expr": "worried"}],
         "kid3": [{"kind": "peek", "f": 8, "len": 42}, {"kind": "expr", "f": 8, "expr": "worried"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsUp", "f": 20, "len": 26}]},
        raw={"storm": {"keys": [[0, 0.58]], "rain": 0.62},
             "fires": [{"cells": [[12, 0, 1], [13, 0, 1], [13, 1, 1]], "f0": 0, "life": 90, "h": 0.9, "smoke": True, "light": 1.0}],
             "blockProps": [cloud([8.5, 3.0, 4.7]),
                            bp_at([4.4, 0.0, 4.65], [_box([4.2, 0.72, 0.42], color="#6f777c"), _box([4.0, 0.18, 0.5], color="#8a9296", off=[0, 0.72, 0])], tags=["wall"]),
                            puddle_prop([6.4, 0.02, 5.0], w=2.0)]},
        style="wide", view={"look": [5.2, 1.45, 4.9], "dx": -0.4, "y": 2.65, "dz": 9.4, "fov": 54})

    # 50 I held my rain back because nobody liked it
    h50 = [4.5, 0.0, 4.8]
    add("50", "storm-night", "hero",
        {"hero": {"at": h50, "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "sigh", "f": 18, "len": 28}, {"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"storm": {"keys": [[0, 0.16], [40, 0.1]], "rain": 0.14},
             "bursts": [{"f": 6, "at": [h50[0], 3.0, h50[2]], "colors": ["#9dc1de", "#d8e8f4"], "n": 6, "speed": 0.7}],
             "blockProps": [cloud([h50[0], 3.0, h50[2]]),
                            bp_at([h50[0], 2.55, h50[2]], [_box([2.5, 0.12, 1.3], color="#6d90ad")], tags=["held", "rain"]),
                            puddle_prop([h50[0], 0.02, h50[2] + 0.4], w=1.2)]},
        style="closeup", view={"look": [h50[0], 1.45, h50[2]], "dx": 0.45, "y": 2.1, "dz": 4.5, "fov": 44})

    # 51 nothing else could stop that fire
    add("51", "storm-night", "group:hero,baker",
        {"hero": {"at": [8.3, 0.0, 4.7], "facing": -58},
         "baker": {"at": [9.8, 0.0, 4.4], "facing": -58}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headShake", "f": 12, "len": 24}, {"kind": "expr", "f": 4, "expr": "sad"}],
         "baker": [{"kind": "panicJump", "f": 8, "len": 16}, {"kind": "armsUp", "f": 14, "len": 30}, {"kind": "expr", "f": 2, "expr": "shock"}]},
        raw={"storm": {"keys": [[0, 0.44]], "rain": 0.48},
             "fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [12, 1, 1], [13, 1, 1], [14, 1, 1], [13, 2, 1], [17, 0, 1], [18, 0, 1]], "f0": 0, "life": 90, "h": 1.35, "smoke": True, "light": 1.4}],
             "bursts": [{"f": 20, "at": [13.0, 1.8, 1.7], "colors": ["#ffb13b", "#ff5a15"], "n": 16, "speed": 2.1}],
             "blockProps": [cloud([8.3, 3.0, 4.7]), doorway_frame([13.0, 0.0, 1.0]),
                            smoke_prop([{"f": 0, "at": [12.4, 2.0, 1.6]}, {"f": 50, "at": [11.0, 2.8, 3.4], "ease": "inOut"}])]},
        style="wide", view={"look": [11.2, 1.7, 2.9], "dx": -0.5, "y": 2.65, "dz": 9.0, "fov": 54})

    # 52 stopped holding back and let it pour
    f52 = W("52", "pour")
    add("52", "storm-night", "hero",
        {"hero": {"at": [4.6, 0.0, 4.8], "facing": -14}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsUp", "f": max(0, f52 - 6), "len": 36},
                  {"kind": "expr", "f": max(0, f52), "expr": "angry"}]},
        raw={"storm": {"keys": [[0, 0.25], [max(8, f52), 1.0]], "rain": 0.95},
             "bursts": [{"f": max(0, f52), "at": [4.6, 3.3, 4.8], "colors": ["#5fa9dc", "#bfe2f8", "#ffffff"], "n": 22, "speed": 3.0},
                        {"f": max(8, f52 + 14), "at": [6.4, 1.4, 4.2], "colors": ["#5aa5d8", "#a8d4ef"], "n": 18, "speed": 2.8}],
             "blockProps": [cloud([4.6, 3.25, 4.8]),
                            bp_path([{"f": max(0, f52 - 4), "at": [4.6, 3.0, 4.8], "hidden": True}, {"f": max(1, f52), "at": [4.6, 2.95, 4.8], "hidden": False},
                                     {"f": max(12, f52 + 16), "at": [5.6, 1.5, 4.6], "ease": "inOut"}],
                                    [_box([2.9, 2.9, 0.16], color="#69b2e2"), _box([0.18, 2.9, 1.9], color="#8dc7ea", off=[0.8, 0, 0.4])], tags=["rain", "pour"]),
                            puddle_prop([4.8, 0.02, 5.05], w=2.4)]},
        style="low_angle", view={"look": [4.8, 1.75, 4.8], "dx": 0.5, "y": 2.2, "dz": 6.0, "fov": 50})

    # 53 rain crashed over bakery roof and doorway
    add("53", "storm-night", "group:hero,baker",
        {"hero": {"at": [9.2, 0.0, 4.8], "facing": 14},
         "baker": {"at": [11.0, 0.0, 4.6], "facing": 10}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 8, "len": 34, "target": [12.8, 2.2, 2.2]}],
         "baker": [{"kind": "armsUp", "f": 0, "len": 40}, {"kind": "expr", "f": 2, "expr": "shock"}]},
        raw={"storm": {"keys": [[0, 1.0]], "rain": 1.0},
             "fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [13, 1, 1], [13, 2, 1]], "f0": 0, "life": 60, "h": 1.15, "smoke": True, "light": 1.2}],
             "bursts": [{"f": 6, "at": [12.8, 3.2, 2.2], "colors": ["#5da8da", "#bfe2f7", "#e9f3fa"], "n": 20, "speed": 2.6},
                        {"f": 20, "at": [13.0, 1.4, 1.7], "colors": ["#6cb4e3", "#d9f0fd"], "n": 18, "speed": 2.4}],
             "blockProps": [cloud([12.4, 4.0, 2.8]), doorway_frame([13.0, 0.0, 1.0]),
                            bp_path([{"f": 0, "at": [12.6, 3.6, 2.2], "hidden": True}, {"f": 4, "at": [12.6, 3.5, 2.2], "hidden": False},
                                     {"f": 46, "at": [12.6, 0.7, 2.0], "ease": "linear"}],
                                    [_box([4.0, 3.0, 0.14], color="#75bae6"), _box([0.16, 3.0, 2.0], color="#9ed2f1", off=[1.2, 0, 0.6])], tags=["rain", "sheet"]),
                            puddle_prop([11.4, 0.02, 4.2], w=2.6)]},
        style="wide", view={"look": [11.8, 2.0, 2.8], "dx": -0.5, "y": 2.65, "dz": 8.4, "fov": 54})

    # 54 silver sheets hit the flames and flattened them
    add("54", "storm-night", "hero",
        {"hero": {"at": [10.3, 0.0, 4.8], "facing": -42},
         "baker": {"at": [11.5, 0.0, 4.65], "facing": -24}},
        {"hero": [{"kind": "present", "f": 0, "len": 44, "target": [12.9, 1.4, 1.8]}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "excited"}],
         "baker": [{"kind": "armsUp", "f": 4, "len": 34}, {"kind": "expr", "f": 2, "expr": "shock"}]},
        raw={"storm": {"keys": [[0, 1.0]], "rain": 1.0},
             "fires": [{"cells": [[12, 0, 1], [13, 0, 1], [14, 0, 1], [13, 1, 1]], "f0": 0, "life": 40, "h": 0.55, "smoke": True, "light": 0.9}],
             "bursts": [{"f": 10, "at": [12.9, 1.5, 1.8], "colors": ["#e6eef2", "#b6d6e9", "#ffffff"], "n": 20, "speed": 2.4},
                        {"f": 28, "at": [13.2, 0.8, 1.7], "colors": ["#dfe9ee", "#9cc7df"], "n": 16, "speed": 2.0}],
             "blockProps": [cloud([9.6, 3.2, 4.7]), doorway_frame([13.0, 0.0, 1.0]),
                            bp_path([{"f": 0, "at": [12.9, 3.4, 1.9], "hidden": True}, {"f": 2, "at": [12.9, 3.3, 1.9], "hidden": False},
                                     {"f": 34, "at": [12.9, 0.55, 1.8], "ease": "inOut"}],
                                    [_box([2.7, 2.6, 0.18], color="#b8c9d4"), _box([0.2, 2.6, 2.0], color="#d7e2e9", off=[0.9, 0, 0.5])], tags=["water", "silver", "sheet"]),
                            smoke_prop([{"f": 18, "at": [13.0, 1.2, 1.7], "hidden": True}, {"f": 30, "at": [13.0, 1.25, 1.7], "hidden": False},
                                        {"f": 54, "at": [12.2, 2.4, 2.2], "ease": "inOut"}], color="#cfd8dc")]},
        style="three_quarter", view={"look": [11.8, 1.55, 2.9], "dx": -0.4, "y": 2.35, "dz": 7.2, "fov": 52})

    # 55 steam filled the street while the fire faded
    add("55", "storm-night", "two:hero,baker",
        {"hero": {"at": [9.7, 0.0, 4.45], "facing": 8},
         "baker": {"at": [11.1, 0.0, 4.25], "facing": -12}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 12, "len": 30}, {"kind": "expr", "f": 4, "expr": "happy"}],
         "baker": [{"kind": "headGrab", "f": 0, "len": 34}, {"kind": "expr", "f": 2, "expr": "worried"}]},
        raw={"storm": {"keys": [[0, 0.75]], "rain": 0.8},
             "fires": [{"cells": [[13, 0, 1], [14, 0, 1]], "f0": 0, "life": 25, "h": 0.28, "smoke": True, "light": 0.6}],
             "bursts": [{"f": 8, "at": [11.8, 2.0, 2.8], "colors": ["#e5eaed", "#c2cbd0", "#9fb1ba"], "n": 18, "speed": 1.5}],
             "blockProps": [cloud([9.2, 3.2, 4.6]),
                            smoke_prop([{"f": 0, "at": [12.4, 1.7, 2.0]}, {"f": 30, "at": [10.4, 2.2, 4.4], "ease": "inOut"}, {"f": 58, "at": [8.8, 2.7, 5.8], "ease": "inOut"}], color="#d8dee1"),
                            smoke_prop([{"f": 6, "at": [13.0, 1.3, 2.2]}, {"f": 46, "at": [11.2, 2.4, 4.9], "ease": "inOut"}], color="#bcc6cb", f0=0),
                            doorway_frame([13.0, 0.0, 1.0]), puddle_prop([10.8, 0.02, 4.4], w=2.4)]},
        style="two_shot", view={"look": [11.0, 1.55, 3.5], "dx": -0.6, "y": 2.5, "dz": 8.4, "fov": 52})

    # 56 rain fell hardest on me and washed her face
    f56 = W("56", "washed")
    add("56", "storm-night", "two:hero,friend",
        {"hero": {"at": [9.6, 0.0, 4.5], "facing": -34},
         "friend": {"at": [11.3, 0.0, 3.75], "facing": 14}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 2, "len": 40, "target": [11.2, 1.45, 3.8]}],
         "friend": [{"kind": "kneel", "f": 0, "len": 9999}, {"kind": "headGrab", "f": 4, "len": 36}, {"kind": "expr", "f": 2, "expr": "shock"}]},
        raw={"storm": {"keys": [[0, 1.0]], "rain": 1.0},
             "bursts": [{"f": max(0, f56), "at": [11.3, 1.55, 3.8], "colors": ["#70b9e7", "#d7effc", "#ffffff"], "n": 16, "speed": 1.8},
                        {"f": 10, "at": [9.6, 1.6, 4.5], "colors": ["#66b1e2", "#c5e6f9"], "n": 14, "speed": 1.8}],
             "blockProps": [cloud([9.7, 3.55, 4.3]),
                            bp_at([11.3, 1.35, 3.82], [_box([0.55, 0.08, 0.07], color="#8ccbee"), _box([0.4, 0.08, 0.07], color="#c9e9fa", off=[0, 0.35, 0])], tags=["water", "wash"]),
                            puddle_prop([10.4, 0.02, 4.15], w=2.6)]},
        style="two_shot", view={"look": [10.5, 1.35, 4.15], "dx": -0.3, "y": 2.25, "dz": 6.2, "fov": 48})

    # 57 she coughed, caught my sleeve, and I pulled her clear
    add("57", "storm-night", "two:hero,friend",
        {"hero": {"walk": {"via": [[10.4, 0.0, 4.05], [9.1, 0.0, 4.5]], "speed": 0.065}, "facing": -20},
         "friend": {"walk": {"via": [[11.4, 0.0, 3.55], [10.0, 0.0, 4.22]], "speed": 0.065}, "facing": 54}},
        {"friend": [{"kind": "headGrab", "f": 0, "len": 26}, {"kind": "reach", "f": 8, "len": 34, "target": [10.0, 1.24, 4.26]}, {"kind": "expr", "f": 0, "expr": "worried"}],
         "hero": [{"kind": "reach", "f": 12, "len": 36, "target": [9.2, 1.24, 4.48]}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"storm": {"keys": [[0, 0.9]], "rain": 0.92},
             "fires": [{"cells": [[13, 0, 1], [14, 0, 1]], "f0": 0, "life": 30, "h": 0.32, "smoke": True, "light": 0.6}],
             "bursts": [{"f": 10, "at": [10.3, 1.3, 4.1], "colors": ["#70b7e2", "#d4edfb"], "n": 12, "speed": 1.5}],
             "blockProps": [cloud([10.3, 3.3, 4.1]), doorway_frame([13.0, 0.0, 1.0]),
                            bp_at([10.25, 1.18, 4.2], [_box([0.62, 0.12, 0.15], color="#6ba4cd")], tags=["sleeve", "wet"]),
                            puddle_prop([10.2, 0.02, 4.4], w=2.4)]},
        style="two_shot", view={"look": [10.3, 1.25, 4.1], "dx": 0.2, "y": 2.15, "dz": 5.4, "fov": 46})

    # 58 stumbled into the street and sat on wet grass
    h58, fr58 = [3.5, 0.0, 4.75], [4.7, 0.0, 4.9]
    add("58", "storm-night", "group:hero,friend",
        {"hero": {"at": h58, "facing": 4},
         "friend": {"at": fr58, "facing": -4}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 10, "len": 34}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "happy"}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 14, "len": 30}, {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"storm": {"keys": [[0, 0.42]], "rain": 0.46},
             "bursts": [{"f": 12, "at": [4.1, 0.4, 4.8], "colors": ["#76b7dc", "#c9e6f5"], "n": 10, "speed": 1.1}],
             "blockProps": [cloud([4.1, 3.0, 4.85], small=False, dark=False),
                            puddle_prop([4.1, 0.02, 5.25], w=2.7),
                            bp_at([4.1, 0.02, 4.85], [_box([3.5, 0.05, 1.6], color="#557a45")], tags=["grass", "wet"]),
                            puddle_prop([4.1, 0.02, 4.6], w=1.2)]},
        style="wide", view={"look": [4.1, 1.05, 4.85], "dx": 0.3, "y": 2.35, "dz": 6.8, "fov": 50})

    # 59 for a moment, only water hit the stones
    add("59", "storm-night", "hero",
        {"hero": {"at": h58, "facing": 0}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 20, "len": 30}]},
        raw={"storm": {"keys": [[0, 0.34]], "rain": 0.36},
             "bursts": [{"f": 16, "at": [4.1, 0.22, 5.0], "colors": ["#7ab9de", "#d3ebf7"], "n": 10, "speed": 1.0},
                        {"f": 34, "at": [3.4, 0.22, 5.05], "colors": ["#7ab9de", "#d3ebf7"], "n": 8, "speed": 1.0}],
             "blockProps": [cloud([3.5, 2.95, 4.85], small=True, dark=False),
                            puddle_prop([4.1, 0.02, 5.05], w=2.7, d=1.5, tags=("puddle", "water", "stones")),
                            bp_at([4.1, 0.055, 5.05], [_box([1.7, 0.03, 0.7], color="#8fc3e0")], tags=["ripple", "water"]),
                            bp_at([4.1, 0.02, 4.85], [_box([3.4, 0.05, 1.4], color="#4f7042")], tags=["grass", "wet"])]},
        style="low_angle", view={"look": [4.1, 0.85, 4.9], "dx": 0.4, "y": 1.95, "dz": 5.4, "fov": 46})

    # ================================================================== 60-70 after-night
    # 60 baker stared at the burnt door and empty buckets
    f60 = W("60", "stared")
    add("60", "after-night", "baker",
        {"baker": {"at": [11.4, 0.0, 4.2], "facing": -26},
         "hero": {"at": [8.8, 0.0, 4.8], "facing": 8}},
        {"baker": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "headDrop", "f": max(0, f60 + 4), "len": 34}, {"kind": "expr", "f": 4, "expr": "sad"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "pose", "f": 0, "len": 40}]},
        raw={"bursts": [{"f": 12, "at": [13.0, 1.8, 1.4], "colors": ["#5d5b58", "#9b9892"], "n": 8, "speed": 0.8}],
             "blockProps": [cloud([8.8, 3.0, 4.8], small=True, dark=False), doorway_frame([13.0, 0.0, 1.0]),
                            bp_at([13.0, 0.05, 1.25], [_box([1.9, 2.5, 0.12], color="#2e2927")], tags=["door", "burnt"]),
                            bucket_prop([11.5, 0.08, 3.3], full=False), bucket_prop([12.7, 0.08, 3.45], full=False),
                            smoke_prop([{"f": 0, "at": [12.9, 1.5, 1.5]}, {"f": 50, "at": [12.2, 2.3, 2.6], "ease": "inOut"}], color="#6f7477"),
                            puddle_prop([11.9, 0.02, 4.1], w=2.0)]},
        style="medium", view={"look": [12.0, 1.4, 3.1], "dx": -0.5, "y": 2.35, "dz": 7.4, "fov": 50})

    # 61 he looked at me, soaked and holding his daughter
    h61, fr61, b61 = [8.8, 0.0, 4.5], [9.65, 0.0, 4.22], [11.05, 0.0, 4.0]
    add("61", "after-night", "group:hero,baker,friend",
        {"hero": {"at": h61, "facing": -42},
         "baker": {"at": b61, "facing": 52},
         "friend": {"at": fr61, "facing": 14}},
        {"hero": [{"kind": "present", "f": 6, "len": 40, "target": [fr61[0], 1.22, fr61[2]]}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 20, "len": 26}],
         "baker": [{"kind": "doubleTake", "f": 4, "len": 18}, {"kind": "headDrop", "f": 22, "len": 34}, {"kind": "expr", "f": 4, "expr": "shock"}],
         "friend": [{"kind": "hold", "f": 0, "len": 9999, "item": "bread"}, {"kind": "headDrop", "f": 12, "len": 28}]},
        raw={"bursts": [{"f": 10, "at": [9.2, 1.2, 4.4], "colors": ["#72b6e0", "#d1eaf8"], "n": 8, "speed": 1.0}],
             "blockProps": [cloud([h61[0], 3.0, h61[2]], small=True, dark=False), doorway_frame([13.0, 0.0, 1.0]),
                            bp_at([9.4, 1.0, 4.35], [_box([0.5, 0.7, 0.4], color="#5c8bb0")], tags=["soaked"]),
                            puddle_prop([9.4, 0.02, 4.65], w=2.2)]},
        style="two_shot", view={"look": [9.95, 1.28, 4.25], "dx": 0.3, "y": 2.25, "dz": 5.6, "fov": 48})

    # 62 neighbors stepped out from doorways
    add("62", "after-night", "group:neighbor1,neighbor2",
        {"neighbor1": {"walk": {"via": [[12.4, 0.0, 1.8], [12.0, 0.0, 4.15]], "speed": 0.07}, "facing": -8},
         "neighbor2": {"walk": {"via": [[14.6, 0.0, 2.3], [14.4, 0.0, 4.45]], "speed": 0.07}, "facing": 8},
         "hero": {"at": [9.0, 0.0, 4.6], "facing": 8},
         "baker": {"at": [10.9, 0.0, 4.2], "facing": -6}},
        {"neighbor1": [{"kind": "peek", "f": 0, "len": 30}, {"kind": "expr", "f": 4, "expr": "worried"}],
         "neighbor2": [{"kind": "peek", "f": 2, "len": 30}, {"kind": "expr", "f": 6, "expr": "worried"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}], "baker": [{"kind": "pose", "f": 0, "len": 40}]},
        raw={"blockProps": [cloud([9.0, 2.95, 4.6], small=True, dark=False), doorway_frame([13.0, 0.0, 1.0]),
                            doorway_frame([14.6, 0.0, 1.8]), puddle_prop([11.4, 0.02, 4.2], w=2.2)]},
        style="wide", view={"look": [12.0, 1.4, 3.5], "dx": -0.5, "y": 2.65, "dz": 8.6, "fov": 54})

    # 63 nobody pointed at my cloud anymore
    add("63", "after-night", "hero",
        {"hero": {"at": [9.3, 0.0, 4.6], "facing": 0},
         "baker": {"at": [11.1, 0.0, 4.25], "facing": 4},
         "friend": {"at": [10.15, 0.0, 4.25], "facing": -4},
         "neighbor1": {"at": [12.6, 0.0, 4.4], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 12, "len": 32}],
         "baker": [{"kind": "armsCrossed", "f": 0, "len": 50}, {"kind": "nod", "f": 18, "len": 20}],
         "friend": [{"kind": "nod", "f": 12, "len": 20}, {"kind": "expr", "f": 8, "expr": "happy"}],
         "neighbor1": [{"kind": "handsBehindBack", "f": 0, "len": 50}, {"kind": "nod", "f": 22, "len": 18}]},
        raw={"blockProps": [cloud([9.3, 3.0, 4.6], small=True, dark=False), umbrella_prop([9.3, 2.66, 4.6], opened=False),
                            doorway_frame([13.0, 0.0, 1.0]), puddle_prop([9.5, 0.02, 4.9], w=2.0)]},
        style="wide", view={"look": [10.4, 1.5, 4.4], "dx": -0.4, "y": 2.5, "dz": 8.0, "fov": 52})

    # 64 girl lifted something yellow by the bread table
    f64 = W("64", "lifted")
    add("64", "after-night", "two:friend,hero",
        {"friend": {"at": [10.7, 0.0, 4.0], "facing": -6},
         "hero": {"at": [8.8, 0.0, 4.6], "facing": 10}},
        {"friend": [{"kind": "present", "f": 2, "len": 30, "target": [10.4, 1.25, 3.5]}, {"kind": "present", "f": max(8, f64), "len": 28, "target": [10.45, 1.65, 3.75]},
                    {"kind": "expr", "f": max(0, f64), "expr": "happy"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={"bursts": [{"f": max(0, f64), "at": [10.45, 1.7, 3.7], "colors": ["#ffd84f", "#fff0a8"], "n": 10, "speed": 1.4}],
             "blockProps": [cloud([8.8, 2.95, 4.6], small=True, dark=False), bread_prop([10.4, 1.12, 1.75]),
                            umbrella_prop([{"f": 0, "at": [10.35, 1.0, 2.4], "hidden": True}, {"f": 6, "at": [10.35, 1.05, 2.5], "hidden": False},
                                           {"f": max(12, f64 + 8), "at": [10.45, 1.58, 3.72], "ease": "cubicOut"}], opened=False),
                            puddle_prop([9.8, 0.02, 4.3], w=1.9)]},
        style="two_shot", view={"look": [10.2, 1.38, 3.45], "dx": 0.4, "y": 2.25, "dz": 6.2, "fov": 50})

    # 65 it was her small yellow umbrella, wet with smoke
    add("65", "after-night", "friend",
        {"friend": {"at": [10.7, 0.0, 4.0], "facing": 0}},
        {"friend": [{"kind": "present", "f": 4, "len": 42, "target": [10.45, 1.68, 3.75]}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"blockProps": [umbrella_prop([10.45, 1.65, 3.75], opened=False),
                            smoke_prop([{"f": 0, "at": [10.9, 2.1, 3.45]}, {"f": 38, "at": [11.2, 2.6, 3.2], "ease": "inOut"}], color="#9aa3a8"),
                            bp_at([10.45, 1.62, 3.78], [_box([0.12, 0.55, 0.12], color="#6eb5df"), _box([0.2, 0.1, 0.2], color="#cae8f8", off=[0, 0.55, 0])], tags=["wet", "drip"]),
                            bread_prop([10.4, 1.12, 1.75])]},
        style="closeup", view={"look": [10.5, 1.72, 3.6], "dx": 0.4, "y": 2.15, "dz": 5.0, "fov": 44})

    # 66 she opened it and held it over my head (by the well in the square)
    f66 = W("66", "opened")
    h66, fr66 = [3.4, 0.0, 4.65], [4.5, 0.0, 4.45]
    add("66", "after-night", "two:friend,hero",
        {"friend": {"at": fr66, "facing": 82},
         "hero": {"at": h66, "facing": -4}},
        {"friend": [{"kind": "present", "f": 0, "len": 48, "target": [4.35, 1.55, 4.45]}, {"kind": "reach", "f": max(0, f66 - 8), "len": 30, "target": [4.45, 1.45, 4.47]},
                    {"kind": "expr", "f": 4, "expr": "happy"}],
         "hero": [{"kind": "lookUp", "f": max(0, f66 - 4), "len": 34}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": max(0, f66), "expr": "shock"}]},
        raw={"storm": {"keys": [[0, 0.32]], "rain": 0.36},
             "bursts": [{"f": max(0, f66), "at": [3.5, 2.8, 4.6], "colors": ["#ffd84f", "#fff1a6", "#74b9e2"], "n": 14, "speed": 1.6}],
             "blockProps": [cloud([h66[0], 3.4, h66[2]], small=True),
                            umbrella_prop([{"f": 0, "at": [4.6, 1.45, 4.4]}, {"f": max(4, f66 - 4), "at": [4.6, 1.45, 4.4]},
                                           {"f": max(6, f66), "at": [4.6, 1.45, 4.4], "hidden": True}], opened=False),
                            umbrella_prop([{"f": 0, "at": [3.5, 2.66, 4.65], "hidden": True}, {"f": max(1, f66 - 2), "at": [3.5, 2.66, 4.65], "hidden": False}], opened=True),
                            bread_prop([4.3, 1.05, 4.0], count=1),
                            puddle_prop([3.7, 0.02, 4.9], w=1.7)]},
        style="two_shot", view={"look": [3.95, 1.6, 4.52], "dx": 0.4, "y": 2.35, "dz": 5.8, "fov": 48})

    # 67 rain drummed softly on yellow cloth instead of hair
    add("67", "after-night", "group:hero,friend",
        {"friend": {"at": fr66, "facing": 82},
         "hero": {"at": h66, "facing": -4}},
        {"friend": [{"kind": "hold", "f": 0, "len": 9999, "item": "bread"}, {"kind": "present", "f": 8, "len": 34, "target": [4.45, 1.7, 4.5]}],
         "hero": [{"kind": "lookUp", "f": 0, "len": 52}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 10, "expr": "happy"}]},
        raw={"storm": {"keys": [[0, 0.3]], "rain": 0.34},
             "bursts": [{"f": 8, "at": [3.5, 2.85, 4.6], "colors": ["#7ab9e2", "#ffd84f", "#d9edf9"], "n": 14, "speed": 1.0},
                        {"f": 28, "at": [3.1, 2.85, 4.55], "colors": ["#7ab9e2", "#ffd84f"], "n": 10, "speed": 0.9}],
             "blockProps": [cloud([h66[0], 3.5, h66[2]], small=True),
                            umbrella_prop([3.5, 2.66, 4.65], opened=True),
                            bp_at([3.5, 2.83, 4.85], [_box([1.15, 0.05, 0.08], color="#78b8e0"), _box([0.7, 0.05, 0.08], color="#b7dbf0", off=[0.35, 0, 0.2])], tags=["drip", "rain"]),
                            puddle_prop([3.7, 0.02, 4.9], w=1.5)]},
        style="closeup", view={"look": [3.7, 2.15, 4.6], "dx": 0.3, "y": 2.85, "dz": 5.0, "fov": 45})

    # 68 she pressed a warm loaf into my wet arms
    f68 = W("68", "pressed")
    add("68", "after-night", "two:friend,hero",
        {"friend": {"at": fr66, "facing": 78},
         "hero": {"at": [3.4, 0.0, 4.65], "facing": -22}},
        {"friend": [{"kind": "present", "f": max(0, f68 - 10), "len": 34, "target": [3.45, 1.15, 4.65]}, {"kind": "expr", "f": 4, "expr": "happy"}],
         "hero": [{"kind": "reach", "f": max(0, f68 - 4), "len": 30, "target": [4.35, 1.2, 4.47]}, {"kind": "hold", "f": max(4, f68 + 2), "len": 9999, "item": "bread"},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": max(0, f68), "expr": "happy_tears"}]},
        raw={"storm": {"keys": [[0, 0.24]], "rain": 0.28},
             "bursts": [{"f": max(0, f68), "at": [3.55, 1.45, 4.6], "colors": ["#ffd670", "#ffe9b5"], "n": 12, "speed": 1.2}],
             "blockProps": [cloud([3.4, 3.5, 4.65], small=True), umbrella_prop([3.5, 2.66, 4.65], opened=True),
                            bread_prop([{"f": 0, "at": [4.35, 1.18, 4.43]}, {"f": max(12, f68 + 2), "at": [3.52, 1.12, 4.65], "ease": "inOut"}], count=2),
                            puddle_prop([3.6, 0.02, 4.9], w=1.4)]},
        style="two_shot", view={"look": [3.85, 1.32, 4.56], "dx": 0.35, "y": 2.2, "dz": 5.0, "fov": 46})

    # 69 "Thank you. You put the fire out."
    add("69", "after-night", "two:friend,hero",
        {"friend": {"at": fr66, "facing": 68},
         "hero": {"at": [3.4, 0.0, 4.65], "facing": -30}},
        {"friend": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "nod", "f": 20, "len": 22}, {"kind": "expr", "f": 0, "expr": "happy"}],
         "hero": [{"kind": "hold", "f": 0, "len": 9999, "item": "bread"}, {"kind": "headDrop", "f": 12, "len": 28}, {"kind": "expr", "f": 4, "expr": "happy_tears"}]},
        raw={"bursts": [{"f": 20, "at": [3.7, 1.5, 4.6], "colors": ["#ffd670", "#fff0bb"], "n": 10, "speed": 1.0}],
             "blockProps": [cloud([3.4, 3.5, 4.65], small=True), umbrella_prop([3.5, 2.66, 4.65], opened=True),
                            bread_prop([3.52, 1.12, 4.67], count=2), puddle_prop([3.6, 0.02, 4.9], w=1.3)]},
        style="two_shot", view={"look": [3.85, 1.38, 4.56], "dx": 0.35, "y": 2.18, "dz": 4.9, "fov": 45})

    # 70 cloud rumbled once and began to shrink
    f70 = W("70", "rumbled")
    add("70", "after-night", "two:hero,friend",
        {"hero": {"at": [3.4, 0.0, 4.7], "facing": 0},
         "friend": {"at": [4.3, 0.0, 4.55], "facing": -8}},
        {"hero": [{"kind": "lookUp", "f": max(0, f70 - 4), "len": 34}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 4, "expr": "happy"}],
         "friend": [{"kind": "lookUp", "f": max(0, f70), "len": 30}, {"kind": "present", "f": 8, "len": 30, "target": [4.3, 1.5, 4.55]}]},
        raw={"storm": {"keys": [[0, 0.22], [40, 0.12]], "rain": 0.2},
             "bursts": [{"f": max(0, f70), "at": [3.5, 3.25, 4.7], "colors": ["#9cc3df", "#e2f0fa", "#6f8294"], "n": 12, "speed": 1.2}],
             "blockProps": [cloud([{"f": 0, "at": [3.5, 3.1, 4.7]}, {"f": max(2, f70 + 4), "at": [3.5, 3.35, 4.7], "hidden": True}], small=False, dark=True),
                            cloud([{"f": 0, "at": [3.5, 3.15, 4.7], "hidden": True}, {"f": max(2, f70 + 4), "at": [3.5, 3.15, 4.7], "hidden": False}], small=True, dark=False),
                            umbrella_prop([3.5, 2.66, 4.6], opened=True),
                            puddle_prop([3.6, 0.02, 4.85], w=1.3)]},
        style="two_shot", view={"look": [3.85, 1.9, 4.62], "dx": 0.3, "y": 2.65, "dz": 6.4, "fov": 50})

    # ================================================================== 71-84 morning-day
    # 71 next morning I walked under her yellow umbrella
    add("71", "morning-day", "two:hero,friend",
        {"hero": {"walk": {"via": [[7.4, 0.0, 4.7], [9.2, 0.0, 4.85]], "speed": 0.06}, "facing": -8},
         "friend": {"walk": {"via": [[8.55, 0.0, 4.65], [10.35, 0.0, 4.8]], "speed": 0.06}, "facing": -6}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 9999, "target": [10.1, 1.55, 4.78]}],
         "kid1": [{"kind": "wave", "f": 8, "len": 30}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"storm": {"keys": [[0, 0.2]], "rain": 0.24},
             "bursts": [{"f": 12, "at": [8.2, 2.35, 4.75], "colors": ["#ffd84f", "#fff0a8", "#bfe2f5"], "n": 10, "speed": 1.0}],
             "blockProps": [cloud([{"f": 0, "at": [7.4, 3.3, 4.7]}, {"f": 44, "at": [9.2, 3.25, 4.85], "ease": "inOut"}], small=True, dark=False),
                            umbrella_prop([{"f": 0, "at": [7.5, 2.66, 4.72]}, {"f": 44, "at": [9.3, 2.66, 4.87], "ease": "inOut"}], opened=True),
                            puddle_prop([8.3, 0.02, 5.05], w=2.1)]},
        style="two_shot", view={"look": [8.9, 1.55, 4.8], "dx": 0.4, "y": 2.4, "dz": 6.6, "fov": 50})

    # 72 kids did not run into doorways when they saw me
    add("72", "morning-day", "group:hero,friend,kid1",
        {"hero": {"at": [8.3, 0.0, 4.8], "facing": -8},
         "friend": {"at": [9.5, 0.0, 4.7], "facing": -4},
         "kid1": {"at": [11.8, 0.0, 4.65], "facing": -6},
         "kid2": {"at": [12.9, 0.0, 5.05], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [9.4, 1.55, 4.72]}],
         "kid1": [{"kind": "wave", "f": 6, "len": 34}, {"kind": "expr", "f": 2, "expr": "happy"}],
         "kid2": [{"kind": "nod", "f": 10, "len": 24}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"blockProps": [cloud([8.3, 3.28, 4.8], small=True, dark=False), umbrella_prop([8.4, 2.66, 4.82], opened=True),
                            doorway_frame([13.0, 0.0, 1.0]), puddle_prop([10.4, 0.02, 4.95], w=2.0)]},
        style="wide", view={"look": [10.4, 1.5, 4.85], "dx": 0.5, "y": 2.45, "dz": 8.0, "fov": 52})

    # 73 baker waved from his new doorway with fresh bread
    add("73", "morning-day", "two:baker,hero",
        {"baker": {"at": [13.2, 0.0, 3.7], "facing": -18},
         "hero": {"at": [9.8, 0.0, 4.8], "facing": 8},
         "friend": {"at": [11.0, 0.0, 4.7], "facing": 8}},
        {"baker": [{"kind": "wave", "f": 4, "len": 44}, {"kind": "present", "f": 10, "len": 32, "target": [12.55, 1.2, 3.55]}, {"kind": "expr", "f": 0, "expr": "happy"}],
         "hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [10.9, 1.5, 4.72]}]},
        raw={"bursts": [{"f": 18, "at": [12.5, 1.5, 3.5], "colors": ["#ffe0a0", "#d9a35e"], "n": 10, "speed": 1.0}],
             "blockProps": [cloud([9.8, 3.25, 4.8], small=True, dark=False), umbrella_prop([9.9, 2.66, 4.82], opened=True),
                            doorway_frame([13.0, 0.0, 1.0]), bread_prop([12.55, 1.14, 3.55], count=3),
                            puddle_prop([10.8, 0.02, 5.0], w=1.9)]},
        style="two_shot", view={"look": [11.5, 1.45, 4.1], "dx": 0.4, "y": 2.4, "dz": 7.0, "fov": 50})

    # 74 one kid stepped under the edge of my umbrella
    f74 = W("74", "under")
    add("74", "morning-day", "group:hero,friend,kid1",
        {"hero": {"at": [9.2, 0.0, 4.8], "facing": 0},
         "friend": {"at": [10.3, 0.0, 4.7], "facing": 0},
         "kid1": {"walk": {"via": [[8.5, 0.0, 4.85], [8.68, 0.0, 4.82]], "speed": 0.04}, "facing": -4}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [10.15, 1.55, 4.7]}],
         "kid1": [{"kind": "lookUp", "f": max(4, f74), "len": 28}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"bursts": [{"f": max(0, f74), "at": [8.9, 2.55, 4.8], "colors": ["#ffd84f", "#fff0a8"], "n": 10, "speed": 1.0}],
             "blockProps": [cloud([9.2, 3.35, 4.8], small=True, dark=False), umbrella_prop([9.3, 2.66, 4.8], opened=True),
                            puddle_prop([9.2, 0.02, 5.05], w=1.8)]},
        style="two_shot", view={"look": [9.35, 1.45, 4.78], "dx": 0.4, "y": 2.3, "dz": 5.8, "fov": 50})

    # 75 another kid asked to hold it for a block
    add("75", "morning-day", "group:hero,friend,otherkid",
        {"hero": {"at": [8.8, 0.0, 4.8], "facing": 0},
         "friend": {"at": [10.4, 0.0, 4.6], "facing": 24},
         "otherkid": {"at": [9.8, 0.0, 4.95], "facing": 12}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [10.15, 1.55, 4.68]}],
         "otherkid": [{"kind": "talk", "f": 4, "len": 9999}, {"kind": "reach", "f": 12, "len": 34, "target": [9.9, 1.4, 5.15]},
                  {"kind": "expr", "f": 0, "expr": "excited"}]},
        raw={"blockProps": [cloud([8.8, 3.35, 4.8], small=True, dark=False), umbrella_prop([8.9, 2.66, 4.8], opened=True),
                            puddle_prop([9.6, 0.02, 5.05], w=1.7)]},
        style="two_shot", view={"look": [9.65, 1.42, 4.78], "dx": 0.4, "y": 2.25, "dz": 5.2, "fov": 48})

    # 76 at the square, my cloud hung above me, smaller
    f76 = W("76", "smaller")
    add("76", "morning-day", "two:hero,friend",
        {"hero": {"at": [1.6, 0.0, 4.9], "facing": 0},
         "friend": {"at": [2.7, 0.0, 4.8], "facing": -4}},
        {"hero": [{"kind": "lookUp", "f": 8, "len": 32}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": max(0, f76), "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [2.55, 1.55, 4.82]}]},
        raw={"bursts": [{"f": 8, "at": [2.6, 5.0, 2.6], "colors": ["#ffe37a", "#fff1b0"], "n": 10, "speed": 1.4}],
             "blockProps": [cloud([1.6, 3.18, 4.9], small=True, dark=False), umbrella_prop([1.7, 2.66, 4.9], opened=True),
                            sun_prop([4.0, 5.3, 2.0], scale=1.0), puddle_prop([1.8, 0.02, 5.1], w=1.8)]},
        style="wide", view={"look": [2.1, 1.75, 4.9], "dx": 0.4, "y": 2.65, "dz": 8.0, "fov": 52})

    # 77 it still rains on my hair sometimes
    f77 = W("77", "sometimes")
    add("77", "morning-day", "hero",
        {"hero": {"at": [1.6, 0.0, 4.9], "facing": 0},
         "friend": {"at": [2.9, 0.0, 4.8], "facing": -12}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headDrop", "f": 10, "len": 28}, {"kind": "expr", "f": 6, "expr": "sad"}],
         "friend": [{"kind": "present", "f": 0, "len": 46, "target": [2.9, 1.45, 4.8]}]},
        raw={"storm": {"keys": [[0, 0.2]], "rain": 0.24},
             "bursts": [{"f": 14, "at": [1.6, 1.95, 4.9], "colors": ["#75b8e2", "#d6eefc"], "n": 10, "speed": 0.9}],
             "blockProps": [cloud([1.6, 2.95, 4.9], small=True, dark=False),
                            bp_at([1.6, 1.72, 4.9], [_box([0.5, 0.12, 0.45], color="#33445f")], tags=["hair", "wet"]),
                            bp_at([1.6, 1.95, 4.92], [_box([0.07, 0.36, 0.07], color="#75b8e2"), _box([0.12, 0.09, 0.12], color="#cbe8f8", off=[0, 0.36, 0])], tags=["drip", "water"]),
                            umbrella_prop([2.9, 1.55, 4.8], opened=False), puddle_prop([1.7, 0.02, 5.1], w=1.5)]},
        style="closeup", view={"look": [1.65, 1.45, 4.9], "dx": 0.35, "y": 2.05, "dz": 4.5, "fov": 44})

    # 78 then the baker's girl opens her umbrella wider
    f78 = W("78", "wider")
    add("78", "morning-day", "two:hero,friend",
        {"hero": {"at": [1.6, 0.0, 4.9], "facing": -6},
         "friend": {"at": [2.8, 0.0, 4.8], "facing": 78}},
        {"hero": [{"kind": "lookUp", "f": max(0, f78 - 4), "len": 30}, {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": max(0, f78), "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [2.75, 1.6, 4.8]}, {"kind": "reach", "f": max(0, f78 - 6), "len": 30, "target": [2.72, 1.55, 4.82]}]},
        raw={"bursts": [{"f": max(0, f78), "at": [1.7, 2.75, 4.9], "colors": ["#ffd84f", "#fff2b0", "#f9c63d"], "n": 16, "speed": 1.6}],
             "blockProps": [cloud([1.6, 3.55, 4.9], small=True, dark=False),
                            umbrella_prop([{"f": 0, "at": [2.9, 1.55, 4.8]}, {"f": max(4, f78 - 4), "at": [2.9, 1.55, 4.8]},
                                           {"f": max(6, f78), "at": [2.9, 1.55, 4.8], "hidden": True}], opened=False),
                            umbrella_prop([{"f": 0, "at": [1.7, 2.66, 4.9], "hidden": True}, {"f": max(1, f78 - 2), "at": [1.7, 2.66, 4.9], "hidden": False}], opened=True),
                            bp_at([1.7, 2.68, 4.9], [_box([3.0, 0.15, 2.8], color="#f6cd38"), _box([2.3, 0.16, 2.2], color="#ffe05c", off=[0, 0.15, 0]),
                                                    _box([1.2, 0.13, 1.2], color="#f4c52f", off=[0, 0.32, 0]), _box([0.08, 1.7, 0.08], color="#7a5a33", off=[1.1, -1.66, 0])], tags=["umbrella", "wide", "yellow"]),
                            puddle_prop([1.8, 0.02, 5.15], w=2.0)]},
        style="two_shot", view={"look": [2.2, 1.75, 4.85], "dx": 0.35, "y": 2.45, "dz": 6.2, "fov": 52})

    # 79 stray dogs walk beside my wet shoes now
    add("79", "morning-day", "group:hero,friend,dog1,dog2",
        {"hero": {"walk": {"via": [[0.5, 0.0, 4.9], [1.7, 0.0, 5.0]], "speed": 0.05}, "facing": -12},
         "friend": {"walk": {"via": [[1.65, 0.0, 4.72], [2.85, 0.0, 4.82]], "speed": 0.05}, "facing": -8},
         "dog1": {"walk": {"via": [[-0.4, 0.0, 5.05], [0.7, 0.0, 5.15]], "speed": 0.06}, "facing": -12},
         "dog2": {"walk": {"via": [[2.5, 0.0, 5.3], [3.2, 0.0, 5.2]], "speed": 0.06}, "facing": 12}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 10, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [2.75, 1.55, 4.82]}],
         "dog1": [{"kind": "bounce", "f": 4, "len": 28}, {"kind": "twitch", "f": 14, "len": 16}],
         "dog2": [{"kind": "bounce", "f": 10, "len": 28}, {"kind": "twitch", "f": 18, "len": 16}]},
        raw={"bursts": [{"f": 16, "at": [1.4, 0.4, 5.2], "colors": ["#6eb4dd", "#d1ebfa"], "n": 8, "speed": 1.0}],
             "blockProps": [cloud([{"f": 0, "at": [0.5, 3.35, 4.9]}, {"f": 42, "at": [1.7, 3.33, 5.0], "ease": "inOut"}], small=True, dark=False),
                            umbrella_prop([{"f": 0, "at": [0.6, 2.66, 4.9]}, {"f": 42, "at": [1.8, 2.66, 5.0], "ease": "inOut"}], opened=True),
                            puddle_prop([1.4, 0.02, 5.35], w=2.2),
                            bp_at([1.2, 0.02, 4.92], [_box([0.78, 0.16, 0.46], color="#39434d")], tags=["shoes", "wet"])]},
        style="wide", view={"look": [1.2, 1.05, 4.92], "dx": 0.4, "y": 2.3, "dz": 6.8, "fov": 52})

    # 80 my cloud is still here, and I do not fake smiles
    f80 = W("80", "fake")
    add("80", "morning-day", "two:hero,friend",
        {"hero": {"at": [1.3, 0.0, 4.9], "facing": 0},
         "friend": {"at": [2.4, 0.0, 4.8], "facing": -4}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headShake", "f": max(4, f80 - 2), "len": 22},
                  {"kind": "hipsHands", "f": 0, "len": 50}, {"kind": "expr", "f": 0, "expr": "neutral"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [2.25, 1.55, 4.82]}]},
        raw={"storm": {"keys": [[0, 0.16]], "rain": 0.18},
             "bursts": [{"f": 18, "at": [1.45, 3.0, 4.9], "colors": ["#9dc4df", "#e0f0fa"], "n": 7, "speed": 0.8}],
             "blockProps": [cloud([1.3, 3.2, 4.9], small=True, dark=False), umbrella_prop([1.4, 2.66, 4.9], opened=True),
                            puddle_prop([1.5, 0.02, 5.1], w=1.7)]},
        style="medium", view={"look": [1.65, 1.42, 4.88], "dx": 0.35, "y": 2.15, "dz": 5.2, "fov": 46})

    # 81 the street feels lighter than before
    add("81", "morning-day", "group:hero,friend,kid1,kid2",
        {"hero": {"at": [1.4, 0.0, 4.9], "facing": -8},
         "friend": {"at": [2.5, 0.0, 4.8], "facing": -4},
         "kid1": {"at": [6.2, 0.0, 5.0], "facing": -8},
         "kid2": {"at": [7.6, 0.0, 5.2], "facing": -6},
         "dog1": {"at": [0.4, 0.0, 5.35], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [2.35, 1.55, 4.82]}],
         "kid1": [{"kind": "bounce", "f": 4, "len": 34}, {"kind": "expr", "f": 0, "expr": "happy"}],
         "kid2": [{"kind": "wave", "f": 10, "len": 30}, {"kind": "expr", "f": 4, "expr": "happy"}],
         "dog1": [{"kind": "bounce", "f": 8, "len": 26}]},
        raw={"bursts": [{"f": 10, "at": [4.2, 4.6, 2.4], "colors": ["#ffe37a", "#fff3b8", "#bfe3f5"], "n": 16, "speed": 1.7}],
             "blockProps": [cloud([1.4, 3.35, 4.9], small=True, dark=False), umbrella_prop([1.5, 2.66, 4.9], opened=True),
                            sun_prop([5.2, 5.2, 2.4], scale=1.2), puddle_prop([3.6, 0.02, 5.15], w=2.0, color="#8fc2df")]},
        style="wide", view={"look": [4.0, 1.55, 4.95], "dx": 0.5, "y": 2.75, "dz": 9.2, "fov": 54})

    # 82 in this town, every feeling makes its own weather
    add("82", "morning-day", "group:hero,friend,kid1,kid2,kid3",
        {"hero": {"at": [1.5, 0.0, 4.9], "facing": 0},
         "friend": {"at": [2.55, 0.0, 4.8], "facing": -4},
         "kid1": {"at": [4.6, 0.0, 5.0], "facing": -4},
         "kid2": {"at": [6.2, 0.0, 5.2], "facing": 0},
         "kid3": {"at": [7.6, 0.0, 5.35], "facing": 4}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 8, "len": 36, "target": [4.4, 2.2, 4.8]}, {"kind": "expr", "f": 6, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [2.45, 1.55, 4.82]}],
         "kid1": [{"kind": "bounce", "f": 6, "len": 34}, {"kind": "expr", "f": 0, "expr": "happy"}],
         "kid2": [{"kind": "sigh", "f": 12, "len": 28}, {"kind": "expr", "f": 6, "expr": "sad"}],
         "kid3": [{"kind": "wave", "f": 8, "len": 30}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"snowfall": {"density": 0.32, "keys": [[0, 0.25], [48, 0.4]], "radius": 10},
             "bursts": [{"f": 14, "at": [4.6, 4.8, 2.8], "colors": ["#ffe37a", "#fff2b3"], "n": 12, "speed": 1.5},
                        {"f": 26, "at": [6.2, 2.3, 5.2], "colors": ["#ffffff", "#dce9f4"], "n": 10, "speed": 1.1}],
             "blockProps": [cloud([1.5, 3.35, 4.9], small=True, dark=False), umbrella_prop([1.6, 2.66, 4.9], opened=True),
                            sun_prop([4.6, 5.3, 2.6], scale=1.2),
                            cloud([6.2, 3.15, 5.2], small=True, dark=False),
                            bp_at([6.2, 1.55, 5.2], [_box([0.85, 0.12, 0.5], color="#f3f7fb")], tags=["snow", "shoulders"]),
                            puddle_prop([2.0, 0.02, 5.15], w=2.1, color="#86bcd9")]},
        style="wide", view={"look": [4.4, 1.8, 4.95], "dx": 0.6, "y": 2.85, "dz": 9.4, "fov": 54})

    # 83 mine never stops raining, but now I know why
    f83 = W("83", "know")
    add("83", "morning-day", "hero",
        {"hero": {"at": [1.5, 0.0, 4.9], "facing": 0},
         "friend": {"at": [2.65, 0.0, 4.8], "facing": -4}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 10, "len": 26},
                  {"kind": "nod", "f": max(8, f83), "len": 22}, {"kind": "expr", "f": max(0, f83), "expr": "happy_tears"}],
         "friend": [{"kind": "present", "f": 0, "len": 50, "target": [2.55, 1.55, 4.82]}]},
        raw={"storm": {"keys": [[0, 0.2]], "rain": 0.24},
             "bursts": [{"f": 16, "at": [1.65, 2.95, 4.9], "colors": ["#8ac6e8", "#ffe9a8", "#e6f4fc"], "n": 12, "speed": 1.0}],
             "blockProps": [cloud([1.5, 2.98, 4.9], small=True, dark=False),
                            umbrella_prop([1.6, 2.66, 4.9], opened=True),
                            bp_at([1.6, 2.66, 4.9], [_box([2.7, 0.12, 2.5], color="#f6cd38", off=[0, 0.02, 0])], tags=["umbrella", "wide", "yellow"]),
                            puddle_prop([1.6, 0.02, 5.15], w=1.7)]},
        style="closeup", view={"look": [1.65, 1.45, 4.9], "dx": 0.35, "y": 2.1, "dz": 4.8, "fov": 45})

    # 84 closing: some rain makes puddles, some rain puts out fires
    add("84", "morning-day", "group:hero,friend,baker",
        {"hero": {"at": [1.4, 0.0, 4.9], "facing": -8},
         "friend": {"at": [2.5, 0.0, 4.8], "facing": -4},
         "baker": {"at": [4.9, 0.0, 4.9], "facing": -10}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 10, "len": 32, "target": [2.0, 0.3, 5.4]},
                  {"kind": "present", "f": 36, "len": 30, "target": [4.9, 1.1, 4.0]}, {"kind": "expr", "f": 4, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 9999, "target": [2.45, 1.55, 4.82]}],
         "baker": [{"kind": "wave", "f": 12, "len": 34}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        raw={"storm": {"keys": [[0, 0.18]], "rain": 0.2},
             "bursts": [{"f": 14, "at": [2.0, 0.35, 5.4], "colors": ["#79b9de", "#d8effb"], "n": 10, "speed": 1.0},
                        {"f": 40, "at": [4.9, 1.2, 4.0], "colors": ["#d9e2e6", "#ffb347", "#a8b3b8"], "n": 12, "speed": 1.2}],
             "fires": [{"cells": [[5, 0, 3]], "f0": 0, "f1": 0, "life": 18, "h": 0.18, "smoke": True, "light": 0.35}],
             "blockProps": [cloud([1.4, 3.3, 4.9], small=True, dark=False), umbrella_prop([1.5, 2.66, 4.9], opened=True),
                            bp_at([1.5, 2.66, 4.9], [_box([2.7, 0.12, 2.5], color="#f6cd38", off=[0, 0.02, 0])], tags=["umbrella", "wide", "yellow"]),
                            sun_prop([6.8, 5.3, 2.6], scale=1.1),
                            puddle_prop([1.9, 0.02, 5.5], w=2.4, color="#86bedc"),
                            bucket_prop([4.2, 0.08, 4.2], full=True),
                            bp_at([4.9, 0.08, 4.0], [_box([1.3, 0.28, 0.62], color="#4e4541"), _box([0.9, 0.16, 0.46], color="#2f2a28", off=[0.1, 0.28, 0])], tags=["fire", "ash", "burnt"]),
                            smoke_prop([{"f": 20, "at": [4.9, 0.6, 4.0]}, {"f": 58, "at": [5.2, 2.2, 4.2], "ease": "inOut"}], color="#aab3b8")]},
        style="wide", view={"look": [3.2, 1.55, 4.75], "dx": 0.5, "y": 2.75, "dz": 9.4, "fov": 54})

    sb.write(PROJ)


if __name__ == "__main__":
    build()
