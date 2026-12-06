"""mcshort.cam_director: Narration-locked constant-motion camera engine ported from Sketch_Engine (story_compiler.js).

Every shot targets a live subject (`actorId`, `face:<id>`, `two:<a,b>`, or world point `[x,y,z]` / spot) using
portrait-safe fraction-of-height framing (`SIZE_FRAC`), spherical relative coordinates `(azimuth, elevation, size,
fov, headroom, lead)` around the subject's facing, directional SLERP + arc blending (`mixPose`) out of the previous
shot's live pose so there are 0 unintended cuts, and optional `@word` `reveal` snap-zooms landing 0.3-0.6s early.
"""
from __future__ import annotations

import math
from mcshort import core
from mcshort.core import EASE, F, N, cam

DEG = math.pi / 180.0
ASPECT = 9.0 / 16.0
FPS = 30.0
EYE = 0.89

SIZE_FRAC = {
    "wide": 0.40,
    "full": 0.58,
    "medium": 0.88,
    "close": 1.18,
    "ecu": 1.45,
}

MOVES = {
    "track":        {"size0": "full",   "size1": "full",   "az0": 8,   "az1": 28,  "el0": 5,  "el1": 5,  "fov0": 44, "fov1": 44, "blend": 0.45, "ease": "inOut",    "arc": 0.0},
    "orbit":        {"size0": "full",   "size1": "full",   "az0": -34, "az1": 32,  "el0": 6,  "el1": 10, "fov0": 44, "fov1": 44, "blend": 0.48, "ease": "inOut",    "arc": 0.08},
    "push":         {"size0": "full",   "size1": "medium", "az0": 24,  "az1": 10,  "el0": 6,  "el1": 4,  "fov0": 46, "fov1": 40, "blend": 0.45, "ease": "cubicOut", "arc": 0.12},
    "low_hero":     {"size0": "full",   "size1": "full",   "az0": 28,  "az1": 14,  "el0": 3,  "el1": -6, "fov0": 42, "fov1": 38, "blend": 0.48, "ease": "inOut",    "arc": 0.14},
    "snap_zoom":    {"size0": "full",   "size1": "medium", "az0": 18,  "az1": 10,  "el0": 4,  "el1": 2,  "fov0": 44, "fov1": 34, "blend": 0.30, "ease": "expoOut",  "arc": 0.0},
    "crane":        {"size0": "wide",   "size1": "full",   "az0": 22,  "az1": -10, "el0": 24, "el1": 9,  "fov0": 48, "fov1": 44, "blend": 0.55, "ease": "inOut",    "arc": 0.10},
    "whip":         {"size0": "full",   "size1": "full",   "az0": 16,  "az1": 22,  "el0": 5,  "el1": 5,  "fov0": 44, "fov1": 44, "blend": 0.28, "ease": "expoOut",  "arc": 0.0},
    "hold":         {"size0": "full",   "size1": "full",   "az0": 18,  "az1": 24,  "el0": 5,  "el1": 5,  "fov0": 44, "fov1": 44, "blend": 0.40, "ease": "inOut",    "arc": 0.0},
    "pull_back":    {"size0": "medium", "size1": "wide",   "az0": 12,  "az1": -10, "el0": 5,  "el1": 8,  "fov0": 42, "fov1": 52, "blend": 0.45, "ease": "cubicOut", "arc": 0.08},
    "face_closeup": {"size0": "medium", "size1": "close",  "az0": 10,  "az1": -8,  "el0": 1,  "el1": 0,  "fov0": 42, "fov1": 38, "blend": 0.34, "ease": "cubicOut", "arc": 0.03, "headroom": 0.19},
    "cut":          {"size0": "full",   "size1": "full",   "az0": 16,  "az1": 16,  "el0": 5,  "el1": 5,  "fov0": 44, "fov1": 44, "blend": 0.0,  "ease": "linear",   "arc": 0.0},
}

SHOT_PRESETS = {
    "establishing":     {"move": "orbit",        "size": "wide",   "sizeTo": "full",   "azimuth": -32, "azimuthTo": -14, "elevation": 10, "elevationTo": 6,  "fov": 54, "fovTo": 48, "headroom": 0.22},
    "wide":             {"move": "orbit",        "size": "wide",   "sizeTo": "full",   "azimuth": -18, "azimuthTo": 16,  "elevation": 8,  "elevationTo": 5,  "fov": 52, "fovTo": 46, "headroom": 0.22},
    "medium":           {"move": "track",        "size": "full",   "sizeTo": "medium", "azimuth": -14, "azimuthTo": 14,  "elevation": 4,  "elevationTo": 3,  "fov": 44, "fovTo": 40, "headroom": 0.19},
    "closeup":          {"move": "push",         "size": "medium", "sizeTo": "close",  "azimuth": -12, "azimuthTo": 10,  "elevation": 2,  "elevationTo": 0,  "fov": 44, "fovTo": 38, "headroom": 0.19},
    "face_closeup":     {"move": "face_closeup", "size": "medium", "sizeTo": "close",  "azimuth": 10,  "azimuthTo": -10, "elevation": 2,  "elevationTo": 0,  "fov": 42, "fovTo": 38, "headroom": 0.19},
    "reaction_closeup": {"move": "push",         "size": "medium", "sizeTo": "close",  "azimuth": -10, "azimuthTo": 8,   "elevation": 2,  "elevationTo": 0,  "fov": 42, "fovTo": 38, "headroom": 0.19},
    "two_shot":         {"move": "orbit",        "size": "full",   "sizeTo": "full",   "azimuth": -16, "azimuthTo": 16,  "elevation": 5,  "elevationTo": 4,  "fov": 48, "fovTo": 44, "headroom": 0.21},
    "prop_closeup":     {"move": "push",         "size": "full",   "sizeTo": "close",  "azimuth": 14,  "azimuthTo": -6,  "elevation": 14, "elevationTo": 10, "fov": 42, "fovTo": 34, "headroom": 0.24},
    "over_shoulder":    {"move": "orbit",        "size": "full",   "sizeTo": "medium", "azimuth": 128, "azimuthTo": 108, "elevation": 6,  "elevationTo": 4,  "fov": 46, "fovTo": 42, "headroom": 0.18},
    "ots_dialogue":     {"move": "orbit",        "size": "full",   "sizeTo": "medium", "azimuth": 134, "azimuthTo": 114, "elevation": 7,  "elevationTo": 5,  "fov": 46, "fovTo": 40, "headroom": 0.18},
    "hero":             {"move": "low_hero",     "size": "full",   "sizeTo": "medium", "azimuth": 22,  "azimuthTo": 12,  "elevation": 2,  "elevationTo": -6, "fov": 44, "fovTo": 38, "headroom": 0.18},
    "dolly_focus":      {"move": "orbit",        "size": "full",   "sizeTo": "medium", "azimuth": -42, "azimuthTo": 24,  "elevation": 7,  "elevationTo": 3,  "fov": 46, "fovTo": 38, "headroom": 0.18},
    "spot_distant":     {"move": "orbit",        "size": "wide",   "sizeTo": "medium", "azimuth": -18, "azimuthTo": 10,  "elevation": 14, "elevationTo": 6,  "fov": 52, "fovTo": 34, "headroom": 0.20, "blend": 0.70},
    "macro_wide":       {"move": "orbit",        "size": "wide",   "sizeTo": "wide",   "azimuth": -24, "azimuthTo": 20,  "elevation": 16, "elevationTo": 10, "fov": 56, "fovTo": 50, "headroom": 0.20},
    "macro_spectacle":  {"move": "crane",        "size": "wide",   "sizeTo": "full",   "azimuth": -30, "azimuthTo": 18,  "elevation": 22, "elevationTo": 12, "fov": 56, "fovTo": 48, "headroom": 0.18},
    "pull_back":        {"move": "pull_back",    "size": "medium", "sizeTo": "wide",   "azimuth": 12,  "azimuthTo": -12, "elevation": 5,  "elevationTo": 10, "fov": 40, "fovTo": 52, "headroom": 0.20},
}


def _clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def _lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def _vlerp(a, b, t: float):
    return [a[i] + (b[i] - a[i]) * t for i in range(3)]


def _add(a, b):
    return [a[i] + b[i] for i in range(3)]


def _sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def _mul(a, s: float):
    return [a[i] * s for i in range(3)]


def _dot(a, b) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _len(a) -> float:
    return math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])


def _norm(a):
    l = _len(a)
    return [a[0] / l, a[1] / l, a[2] / l] if l > 1e-9 else [0.0, 0.0, 1.0]


def _slerp_vec(a, b, w: float):
    a, b = _norm(a), _norm(b)
    d = _clamp(_dot(a, b), -1.0, 1.0)
    if d > 0.9995:
        return _norm(_vlerp(a, b, w))
    axis = _cross(a, b)
    if _len(axis) < 1e-4:
        axis = _cross(a, [0.0, 1.0, 0.0])
    if _len(axis) < 1e-4:
        axis = [1.0, 0.0, 0.0]
    axis = _norm(axis)
    th = math.acos(d) * w
    c, sn = math.cos(th), math.sin(th)
    return _norm(_add(_add(_mul(a, c), _mul(_cross(axis, a), sn)), _mul(axis, _dot(axis, a) * (1.0 - c))))


def _aim_pose(pos, tgt, fov: float, aspect: float, x_ndc: float, y_ndc: float):
    """Exact port of Sketch_Engine aimPose: place target point T at screen NDC (x_ndc, y_ndc)."""
    dh = _sub(tgt, pos)
    tan_h = math.tan(fov * DEG * 0.5)
    ph = math.atan2(dh[1], math.hypot(dh[0], dh[2]))
    yh = math.atan2(dh[0], dh[2])
    pitch = ph - math.atan(y_ndc * tan_h)
    pitch = _clamp(pitch, -1.42, 1.42)
    yaw = yh + math.atan(x_ndc * tan_h * aspect)
    fvec = [math.sin(yaw) * math.cos(pitch), math.sin(pitch), math.cos(yaw) * math.cos(pitch)]
    return {"pos": list(pos), "look": _add(pos, _mul(fvec, 10.0)), "fov": float(fov),
            "tgt": list(tgt), "xndc": float(x_ndc), "yndc": float(y_ndc)}


def _mix_pose(a, b, w: float, arc: float = 0.0, cells: set | None = None):
    """Target-aware Sketch_Engine blend: horizontal yaw-pitch interpolation (never floor-diving 3D SLERP),
    direct target aim-lock for same-direction transitions (prevents mid-blend HEAD_CUT), and roof-clearing crane
    lift ONLY when flying long distance or when chord is blocked by blocks."""
    w = _clamp(w, 0.0, 1.0)
    chord = _sub(b["pos"], a["pos"])
    l = _len(chord)
    pos = _vlerp(a["pos"], b["pos"], w)
    need_lift = bool(cells and l > 3.5 and (_los_blocked(a["pos"], b["pos"], cells) or _los_blocked([a["pos"][0], a["pos"][1] + 1.2, a["pos"][2]], [b["pos"][0], b["pos"][1] + 1.2, b["pos"][2]], cells)))
    if l > 1e-6:
        if arc and l <= 9.0 and not need_lift:
            side = _norm(_cross(chord, [0.0, 1.0, 0.0]))
            pos = _add(pos, _mul(side, math.sin(math.pi * w) * (arc * 0.55) * l))
        if need_lift:
            # Rise steeply above roofs/arches early on blend (sin^0.36 clears y=5 bastion roofs by f=2)
            pos[1] += min(11.8, 7.2 + max(0.0, l - 4.0) * 0.25) * (math.sin(math.pi * w) ** 0.36)
    fov = _lerp(a["fov"], b["fov"], w)
    da = _norm(_sub(a["look"], a["pos"]))
    db = _norm(_sub(b["look"], b["pos"]))
    if ((not need_lift and l <= 15.0 and _dot(da, db) > 0.10) or need_lift) and "tgt" in a and "tgt" in b:
        w_t = min(1.0, w ** 0.72) if need_lift else w
        tgt = _vlerp(a["tgt"], b["tgt"], w_t)
        x_ndc = _lerp(a.get("xndc", 0.0), b.get("xndc", 0.0), w)
        y_ndc = _lerp(a.get("yndc", 0.62), b.get("yndc", 0.62), w)
        return _aim_pose(pos, tgt, fov, ASPECT, x_ndc, y_ndc)
    ya = math.atan2(da[0], da[2])
    yb = math.atan2(db[0], db[2])
    dy = ((yb - ya + math.pi) % (2.0 * math.pi)) - math.pi
    yaw = ya + dy * w
    pa = math.asin(_clamp(da[1], -0.99, 0.99))
    pb = math.asin(_clamp(db[1], -0.99, 0.99))
    pitch = _clamp(_lerp(pa, pb, w), -1.35, 1.35)
    vdir = [math.sin(yaw) * math.cos(pitch), math.sin(pitch), math.cos(yaw) * math.cos(pitch)]
    res = {"pos": pos, "look": _add(pos, _mul(vdir, 10.0)), "fov": fov}
    if "tgt" in b:
        res["tgt"] = list(b["tgt"])
        res["xndc"] = float(b.get("xndc", 0.0))
        res["yndc"] = float(b.get("yndc", 0.62))
    return res


def _ease_fn(name: str):
    return EASE.get(name, EASE["inOut"])


def _actor_state(fid: str, f: float, keys: dict, heights: dict, set_mobs: dict):
    if fid in keys:
        st_a, st_b, k = core.seg(keys[fid], f)
        at = _vlerp(st_a["at"], st_b["at"], k)
        f0 = float(st_a.get("facing", 0.0))
        f1 = float(st_b.get("facing", f0))
        diff = ((f1 - f0 + 180.0) % 360.0) - 180.0
        facing = f0 + diff * k
        return {"at": at, "facing": facing, "h": float(heights.get(fid, 1.8)), "hidden": bool(st_a.get("hidden") or st_b.get("hidden"))}
    if fid in set_mobs:
        at, fc, h = set_mobs[fid]
        return {"at": list(at), "facing": float(fc), "h": float(h), "hidden": False}
    return None


def _subject_state(subj, f: float, keys: dict, heights: dict, set_mobs: dict):
    """Resolve live {pos, top, fwd, h, min_d} at shot frame f."""
    if isinstance(subj, str):
        if subj.startswith("face:"):
            fid = subj[5:]
            st = _actor_state(fid, f, keys, heights, set_mobs)
            if st:
                at, h = st["at"], st["h"]
                fwd = core.fwd(st["facing"], 1.0)
                # Center around upper torso + full head; keep min distance safe against ear clipping (HEAD_CUT)
                face_h = max(0.95, h * 0.56)
                base_y = at[1] + h - face_h
                return {"pos": [at[0], base_y, at[2]], "top": [at[0], at[1] + h, at[2]], "fwd": fwd, "h": face_h, "min_d": max(2.65, h * 1.40)}
        if subj.startswith("two:"):
            ids = [x.strip() for x in subj[4:].split(",") if x.strip()]
            sts = [_actor_state(fid, f, keys, heights, set_mobs) for fid in ids]
            sts = [s for s in sts if s]
            if len(sts) >= 2:
                a, b = sts[0], sts[1]
                mid = _vlerp(a["at"], b["at"], 0.5)
                low_y = min(a["at"][1], b["at"][1])
                high_y = max(a["at"][1] + a["h"], b["at"][1] + b["h"])
                h = max(1.0, high_y - low_y)
                dx, dz = b["at"][0] - a["at"][0], b["at"][2] - a["at"][2]
                span = math.hypot(dx, dz) + 0.85
                if math.hypot(dx, dz) > 0.1:
                    # perpendicular facing along average actor forward
                    af = _norm(_add(core.fwd(a["facing"], 1.0), core.fwd(b["facing"], 1.0)))
                    p1 = _norm([-dz, 0.0, dx])
                    fwd = p1 if _dot(p1, af) >= 0 else [-p1[0], 0.0, -p1[2]]
                else:
                    fwd = core.fwd(a["facing"], 1.0)
                return {"pos": [mid[0], low_y, mid[2]], "top": [mid[0], high_y, mid[2]], "fwd": fwd, "h": h, "span": span, "min_d": 2.4}
            elif sts:
                st = sts[0]
                return {"pos": st["at"], "top": [st["at"][0], st["at"][1] + st["h"], st["at"][2]], "fwd": core.fwd(st["facing"], 1.0), "h": st["h"], "min_d": 1.9}
        st = _actor_state(subj, f, keys, heights, set_mobs)
        if st:
            return {"pos": st["at"], "top": [st["at"][0], st["at"][1] + st["h"], st["at"][2]], "fwd": core.fwd(st["facing"], 1.0), "h": st["h"], "min_d": max(2.15, st["h"] * 1.18)}
        pt = core.spot(subj, None)
        if pt:
            # a resolved landmark point IS the thing (the bell hangs at y 7.5, the gate arch spans y 2.6-4.2): frame
            # it where it is, not 0.75 above the ground under it
            return {"pos": list(pt), "top": [pt[0], pt[1] + 1.0, pt[2]], "fwd": [0.0, 0.0, 1.0], "h": 1.5, "min_d": 1.8}
    elif isinstance(subj, dict) and subj.get("blend"):
        # frame two things at once (a figure and the landmark the beat is about): the centre is the middle of the
        # parts, the distance is capped so the whole spread fits, and `check` lets the caller verify both are seen.
        parts = [_subject_state(p, f, keys, heights, set_mobs) for p in subj["blend"]]
        parts = [p for p in parts if p]
        if not parts:
            return None
        lo = [min(p["pos"][i] for p in parts) for i in range(3)]
        hi = [max(p["top"][i] for p in parts) for i in range(3)]
        ctr = [(lo[i] + hi[i]) * 0.5 for i in range(3)]
        span = math.sqrt(sum((hi[i] - lo[i]) ** 2 for i in range(3)))
        # frame the pair from far enough that the whole spread fits, but never from orbit: a 12 m walk plus a
        # 4 m bell is a wide shot, not a 190 m one (that is what an unbounded span gave - shot 42 of in-this-town)
        fit = min(24.0, max(3.0, span * 1.35))
        return {"pos": [ctr[0], lo[1], ctr[2]], "top": [ctr[0], hi[1], ctr[2]],
                "fwd": parts[0]["fwd"], "h": max(0.6, hi[1] - lo[1]), "min_d": fit, "span": min(span, 14.0),
                "check": [p["pos"] for p in parts]}
    elif isinstance(subj, dict):
        if "at" in subj:
            pt = core.spot(subj["at"], None) if isinstance(subj["at"], str) else list(subj["at"])
            h = float(subj.get("h", 1.5))
            # a point subj may carry its own vertical offset (`mid`: the point is the object's centre, not its
            # feet). Without `mid` the framing centre drops mid/2 below the thing it frames: `detail:gate` at
            # [0, 2.6, -0.5] was framed with the lens aimed 1.85 blocks under the arch.
            mid = subj.get("mid")
            pos = [pt[0], pt[1] + (float(mid) - h * 0.5 if mid is not None else 0.0), pt[2]]
            fc = subj.get("facing", 0.0)
            fwd = core.fwd(float(fc), 1.0) if isinstance(fc, (int, float)) else [0.0, 0.0, 1.0]
            return {"pos": pos, "top": [pos[0], pos[1] + h, pos[2]], "fwd": fwd, "h": h,
                    "min_d": float(subj.get("min_d", 1.6))}
    elif isinstance(subj, (list, tuple)) and len(subj) == 3:
        pt = list(subj)
        return {"pos": pt, "top": [pt[0], pt[1] + 1.5, pt[2]], "fwd": [0.0, 0.0, 1.0], "h": 1.5, "min_d": 1.8}
    # fallback: first cast member
    for fid in keys:
        st = _actor_state(fid, f, keys, heights, set_mobs)
        if st:
            return {"pos": st["at"], "top": [st["at"][0], st["at"][1] + st["h"], st["at"][2]], "fwd": core.fwd(st["facing"], 1.0), "h": st["h"], "min_d": 1.9}
    return {"pos": [0.0, 0.0, 0.0], "top": [0.0, 1.8, 0.0], "fwd": [0.0, 0.0, 1.0], "h": 1.8, "min_d": 1.9}


def _expand_spec(raw: dict, default_subj, camera_style: str = "in-this-town") -> dict:
    spec = dict(raw)
    if spec.get("shot") and spec["shot"] in SHOT_PRESETS:
        spec = {**SHOT_PRESETS[spec["shot"]], **spec}
    mv = spec.get("move") or ("orbit" if "shot" in spec else "push")
    base = MOVES.get(mv, MOVES["push"])
    s = {**base, **spec, "move": mv if mv in MOVES else "push"}
    if not s.get("subject"):        # "" means "no subject declared": fall back, do not aim at the empty string
        s["subject"] = default_subj
    if camera_style == "explainer":
        # Distinct Explainer channel feel: crisp lateral front/3-4 slides, clean diagram headroom, flat low arc
        if "ease" not in spec:
            s["ease"] = "inOut"
        if "blend" not in spec:
            s["blend"] = min(0.22, float(s.get("blend", 0.22)))
        if "headroom" not in spec:
            s["headroom"] = max(0.19, float(s.get("headroom", 0.19)))
        if "arc" not in spec:
            s["arc"] = float(s.get("arc", 0.04)) * 0.45
    elif camera_style == "server-lore":
        # Distinct Server Lore channel feel: gentle contemplative SMP sweeps, wider spawn orbit & smooth blends
        if "ease" not in spec:
            s["ease"] = "inOut"
        if "blend" not in spec:
            s["blend"] = max(0.34, float(s.get("blend", 0.34)))
        if "headroom" not in spec:
            s["headroom"] = 0.17
    if "azimuth" in spec:
        s["az0"] = float(spec["azimuth"])
        s["az1"] = float(spec.get("azimuthTo", s["az0"]))
    if "elevation" in spec:
        s["el0"] = float(spec["elevation"])
        s["el1"] = float(spec.get("elevationTo", s["el0"]))
    if "fov" in spec:
        s["fov0"] = float(spec["fov"])
        s["fov1"] = float(spec.get("fovTo", s["fov0"]))
    if "size" in spec:
        s["size0"] = spec["size"]
        s["size1"] = spec.get("sizeTo", spec["size"])
    if "headroom" not in s:
        subj_str = str(s["subject"]) if isinstance(s["subject"], str) else ""
        s["headroom"] = 0.12 if (subj_str.startswith("face:") or s["size1"] in ("close", "ecu")) else 0.14
    s["lead"] = float(s.get("lead", 0.0))
    s["blend"] = float(s.get("blend", base["blend"]))
    s["arc"] = float(s.get("arc", base["arc"]))
    s["ease"] = str(s.get("ease", base["ease"]))
    return s


def _blocked_pt(pt, cells: set) -> bool:
    for dx in (-0.36, 0.0, 0.36):
        for dy in (-0.32, 0.0, 0.32):
            for dz in (-0.36, 0.0, 0.36):
                if (math.floor(pt[0] + dx), math.floor(pt[1] + dy), math.floor(pt[2] + dz)) in cells:
                    return True
    return False


def _los_blocked(a, b, cells: set) -> bool:
    if not cells:
        return False
    d = _sub(b, a)
    L = _len(d)
    if L < 0.6:
        return False
    steps = max(3, int(L / 0.35))
    for i in range(1, steps):
        u = i / steps
        if u > 0.92:
            break
        q = _vlerp(a, b, u)
        if (math.floor(q[0]), math.floor(q[1]), math.floor(q[2])) in cells:
            return True
    return False


def _unstick_pos(pos, cells: set):
    """Push camera point ONLY out of nearby solid voxels without chasing the look vector."""
    if not cells:
        return list(pos)
    p = list(pos)
    if not _blocked_pt(p, cells):
        p[1] = max(0.35, p[1])
        return p
    # Try small local offsets first (up, cardinal horizontal, then higher crane lift)
    for dy in (0.0, 0.6, 1.2, 2.0, 3.0, 4.2):
        for dx, dz in ((0.0, 0.0), (0.6, 0.0), (-0.6, 0.0), (0.0, 0.6), (0.0, -0.6)):
            c = [p[0] + dx, max(0.35, p[1] + dy), p[2] + dz]
            if not _blocked_pt(c, cells):
                return c
    p[1] = max(0.35, p[1] + 4.5)
    return p


def _stop_at_edge(prev, pos, cells: set):
    """the farthest point along prev->pos that is still inside the build (binary search, 8 steps)"""
    if not cells:
        return pos
    xs = [c[0] for c in cells]
    zs = [c[2] for c in cells]
    x0, x1, z0, z1 = min(xs) - 1, max(xs) + 1, min(zs) - 1, max(zs) + 1

    # stay a metre inside the edge: the gate counts a camera between the last block and the bounds line as out
    def inside(p):
        return x0 + 1.0 <= p[0] <= x1 - 1.0 and z0 + 1.0 <= p[2] <= z1 - 1.0

    if inside(pos):
        return pos
    if not inside(prev):
        return pos
    lo, hi = 0.0, 1.0
    for _ in range(8):
        mid = (lo + hi) * 0.5
        if inside([prev[i] + (pos[i] - prev[i]) * mid for i in range(3)]):
            lo = mid
        else:
            hi = mid
    return [prev[i] + (pos[i] - prev[i]) * lo for i in range(3)]


def _inside_set(pos, top, cells: set, spec: dict):
    """Keep the lens inside the set: pull it toward what it is looking at until it is over set ground.

    A wide or a blended subject puts the camera 12-30 m out, and in a walled village that is outside the build,
    where the render shows void and the gate reports OUT_OF_SET (8 shots of in-this-town, 2026-12-05). The set's
    own extent comes from the staged world cells (or an explicit `bounds` on the shot: [[x0,z0],[x1,z1]]).
    """
    if not cells:
        return pos
    xs = [c[0] for c in cells]
    zs = [c[2] for c in cells]
    b = spec.get("bounds")
    x0, x1 = (b[0][0], b[1][0]) if b else (min(xs) - 1, max(xs) + 1)
    z0, z1 = (b[0][1], b[1][1]) if b else (min(zs) - 1, max(zs) + 1)
    p = list(pos)
    for _ in range(24):
        if x0 + 1.0 <= p[0] <= x1 - 1.0 and z0 + 1.0 <= p[2] <= z1 - 1.0:
            break
        p = [p[i] + (top[i] - p[i]) * 0.12 for i in range(3)]
    return p


def _clear_solid(pos, top, cells: set):
    """Nudge target-based camera out of solid voxels and toward visible clear air above obstacle."""
    if not cells:
        return pos
    p = list(pos)
    for _ in range(10):
        if not _blocked_pt(p, cells) and not _los_blocked(p, [top[0], top[1] - 0.35, top[2]], cells):
            break
        up_p = [p[0], p[1] + 0.6, p[2]]
        if not _blocked_pt(up_p, cells) and not _los_blocked(up_p, [top[0], top[1] - 0.35, top[2]], cells):
            p = up_p
            break
        p = _vlerp(p, [top[0], max(top[1] + 0.7, p[1] + 0.5), top[2]], 0.14)
    p[1] = max(0.35, p[1])
    return p


def _shot_target(s: dict, f: float, f0: int, f1: int, keys: dict, heights: dict, set_mobs: dict, cells: set,
                 prev_pos=None):
    u = _clamp((f - f0) / max(1e-6, float(f1 - f0)), 0.0, 1.0)
    e = _ease_fn(s["ease"])(u)
    S = _subject_state(s["subject"], f, keys, heights, set_mobs)
    az = _lerp(s["az0"], s["az1"], e)
    el = _lerp(s["el0"], s["el1"], e)
    fov = _lerp(s["fov0"], s["fov1"], e)
    f0_val = SIZE_FRAC.get(s["size0"], 0.58) if isinstance(s["size0"], str) else float(s["size0"])
    f1_val = SIZE_FRAC.get(s["size1"], 0.58) if isinstance(s["size1"], str) else float(s["size1"])
    frac = _lerp(f0_val, f1_val, e)
    tan_h = math.tan(fov * DEG * 0.5)
    d = S["h"] / max(0.15, frac * 2.0 * tan_h)
    if "span" in S:
        d_span = S["span"] / max(0.2, 1.42 * tan_h * ASPECT)
        d = max(d, d_span)
    d = max(d, S.get("min_d", 2.0))
    fa = math.atan2(S["fwd"][0], S["fwd"][2])
    center = [S["pos"][0], S["pos"][1] + S["h"] * 0.5, S["pos"][2]]
    chest = [S["pos"][0], S["pos"][1] + S["h"] * 0.6, S["pos"][2]]

    def cand_pos(az_deg: float, el_deg: float, scale_d: float = 1.0):
        th = fa + az_deg * DEG
        elr = el_deg * DEG
        dist = d * scale_d
        return [
            center[0] + math.cos(elr) * math.sin(th) * dist,
            center[1] + math.sin(elr) * dist,
            center[2] + math.cos(elr) * math.cos(th) * dist,
        ]

    pos = cand_pos(az, el)
    if cells and (_blocked_pt(pos, cells) or _los_blocked(pos, S["top"], cells) or _los_blocked(pos, chest, cells)):
        # A wall between the lens and the chest is normal over-shoulder framing, not a reason to move the camera:
        # fighting it threw the camera 10-12 blocks sideways between two frames in in-this-town (2026-12-05, shots
        # 41/43: the gate saw the lens inside a building and outside the set). Only the lens being IN a block, or the
        # head being hidden, moves it - and then to the NEAREST clear candidate, not the first one in scan order.
        def clash(cp):
            if cp[1] < 0.35 or _blocked_pt(cp, cells):
                return 2.0 * 1e3
            return 1e3 if _los_blocked(cp, S["top"], cells) else 0.0

        # STICKY: a shot keeps the offset it found, frame after frame. Re-running the search per frame picked a
        # different rescue as the subject moved, and the camera hopped 1-3 blocks between neighbouring keys - the
        # gate's WALL / CAM_SOLID "inside a block" reading, because the jump clipped a corner.
        key = id(s)
        order = []
        if key in _CAND:
            order.append(_CAND[key])
        order += [(sc, da, de) for sc in (1.0, 1.2, 0.82)
                  for da in (0.0, 15.0, -15.0, 30.0, -30.0, 50.0, -50.0, 75.0, -75.0, 110.0, -110.0, 150.0, -150.0, 180.0)
                  for de in (0.0, 8.0, 16.0, 26.0)]
        best = None
        for scale_d, da, de in order:
            cp = cand_pos(az + da, min(34.0, el + de), scale_d)
            cost = clash(cp) + abs(da) + 0.6 * de + 40.0 * abs(scale_d - 1.0)
            if best is None or cost < best[0]:
                best = (cost, cp, (scale_d, da, de))
            if cost < 1e3:
                break
        if best and best[0] < 1e3:
            pos = best[1]
            _CAND[key] = best[2]
    # (a blended subject's fit distance is already in min_d; no extra pull-back - that ran to 190 m)
    pos = _clear_solid(pos, S["top"], cells)
    pos = _inside_set(pos, S["top"], cells, s)
    # Moving shots: leaving the set mid-move reads as OUT_OF_SET for the rest of the shot (shot 48 of in-this-town
    # walked 15 blocks into the dark). A camera that must travel stops at the edge of the build and keeps its aim,
    # which is the same framing from the last position that is actually inside the set.
    if prev_pos and cells:
        pos = _stop_at_edge(prev_pos, pos, cells)
    spec_crane = s.get("move") in ("crane", "rise") or float(s.get("el1", el)) > 14.0
    return _aim_pose(pos, S["top"], fov, ASPECT, s["lead"], 1.0 - 2.0 * float(s["headroom"]))


def _see_anchors(s_spec: dict) -> list:
    """resolved points from compose.see: [{"name": ..., "at": [x,y,z]}] (none need staging)"""
    out = []
    for it in ((s_spec.get("compose") or {}).get("see") or []):
        at = it.get("at")
        if at and len(at) == 3 and not it.get("id"):
            out.append({"at": list(at), "h": float(it.get("h", 3.0))})
    return out


def _default_subject(s_spec: dict, keys: dict):
    if s_spec.get("subject"):
        return s_spec["subject"]
    # with no declared subject, frame where the SHOT IS ABOUT half way between its people and the landmark it
    # promises to show: a `see` item is a promise the gate holds the shot to, so the lens must include it. (Shot 01
    # of in-this-town aimed at the walkers only and spent 74 frames with the gate off screen.)
    anchors = _see_anchors(s_spec)
    see = (s_spec.get("compose") or {}).get("see") or []
    who = next((it["id"] for it in see if it.get("id") and it["id"] in keys), None)
    if who is None:
        figs = s_spec.get("figs") or {}
        who = next(iter(figs), None) or next(iter(keys), None)
    if who is not None and anchors:
        return {"blend": [who, *anchors]}

    def first(seq):
        return next(iter(seq)) if seq else None

    if who is not None:
        return who
    a = first(anchors)
    if a is not None:
        return a
    if isinstance(a, dict):
        return {"at": a["at"], "h": 1.4}
    return [0.0, 0.0, 0.0]


def is_director_cam(c: dict) -> bool:
    return bool(c.get("shot") or c.get("shots") or c.get("subject") or c.get("reveal"))


# The first frames of a shot are its own framing, never a blend from the shot before it. `eval_part` uses this as
# the blend gate: at f < BLEND_START_F it returns the shot's own target pose unchanged (see the note there).
BLEND_START_F = 3.0


_CAND: dict[int, tuple] = {}   # id(part spec) -> the (scale, dazimuth, delevation) rescue that cleared it


def build_cam_keys(sid: str, s_spec: dict, keys: dict, heights: dict, prev_pose, set_mobs: dict, cells: set, continuous: bool, camera_style: str = "in-this-town"):
    """Build dense continuous CamKey list for one shot in Sketch_Engine style, returning (cam_keys, end_pose, whips)."""
    _CAND.clear()
    c = dict(s_spec.get("cam") or {})
    if s_spec.get("reveal") and "reveal" not in c:
        c["reveal"] = s_spec["reveal"]
    if s_spec.get("cut"):
        c["cut"] = True
    n = N(sid)
    end_f = n + 12  # match autokey.T dissolve tail so cross-dissolves stay alive
    def_subj = _default_subject(s_spec, keys)

    raw_parts = list(c.get("shots") or [])
    if not raw_parts:
        raw_parts = [c]

    parts = [_expand_spec(p, def_subj, camera_style=camera_style) for p in raw_parts]
    # Assign f0, f1 across parts inside 0..n-1
    cur = 0
    for i, p in enumerate(parts):
        if "start" in p or "at" in p:
            f0 = F(sid, p.get("start", p.get("at", cur)))
        else:
            f0 = cur
        if i == len(parts) - 1 and "end" not in p:
            f1 = n - 1
        elif "end" in p:
            f1 = F(sid, p["end"], n - 1)
        elif "dur" in p:
            f1 = f0 + max(3, int(round(float(p["dur"]) * FPS)))
        else:
            rem = max(1, len(parts) - i)
            f1 = f0 + max(6, (n - 1 - f0) // rem)
        p["f0"] = max(0, min(n - 2, f0))
        p["f1"] = max(p["f0"] + 1, min(n - 1, f1))
        cur = p["f1"]

    # Reveal scheduling: frame payoff 0.35-0.45s before hero word using snap_zoom!
    rev = c.get("reveal")
    if isinstance(rev, dict) and rev.get("word"):
        wref = rev["word"] if str(rev["word"]).startswith("@") else f"@{rev['word']}"
        tw = F(sid, wref)
        lead_f = int(round(_clamp(float(rev.get("lead", 0.42)), 0.30, 0.60) * FPS))
        te = _clamp(tw - lead_f, 4, n - 4)
        snap_f = int(round(_clamp(float(rev.get("dur", 0.36)), 0.28, 0.85) * FPS))
        ts = int(max(2, te - snap_f))
        rsubj = rev.get("subject", parts[-1]["subject"])
        trimmed = []
        for p in parts:
            if p["f0"] >= ts - 1:
                continue
            q = dict(p)
            q["f1"] = min(q["f1"], ts)
            if q["f1"] - q["f0"] >= 2:
                trimmed.append(q)
        if trimmed:
            parts = trimmed
        else:
            parts[0]["f1"] = max(parts[0]["f0"] + 1, ts)
        r_raw = {"shot": rev.get("shot", "face_closeup"), "move": rev.get("move", "snap_zoom"),
                 "subject": rsubj, "blend": snap_f / FPS}
        for kf in ("size", "sizeTo", "fov", "fovTo", "azimuth", "azimuthTo", "elevation", "elevationTo", "headroom"):
            if kf in rev:
                r_raw[kf] = rev[kf]
        snap_p = _expand_spec(r_raw, rsubj)
        snap_p["f0"], snap_p["f1"] = ts, int(te)
        parts.append(snap_p)
        if n - 1 - int(te) >= 6:
            hold_p = _expand_spec({
                "move": "push", "subject": rsubj, "size": snap_p["size1"], "sizeTo": snap_p["size1"],
                "azimuth": snap_p["az1"], "azimuthTo": snap_p["az1"] + (4 if snap_p["az1"] >= snap_p["az0"] else -4),
                "elevation": snap_p["el1"], "elevationTo": snap_p["el1"],
                "fov": snap_p["fov1"], "fovTo": max(28.0, snap_p["fov1"] - 3.0),
                "headroom": snap_p["headroom"], "blend": 0.25, "ease": "linear",
            }, rsubj)
            hold_p["f0"], hold_p["f1"] = int(te), n - 1
            parts.append(hold_p)

    # Sort/chain parts cleanly without gaps
    parts.sort(key=lambda x: x["f0"])
    for i in range(1, len(parts)):
        parts[i]["f0"] = parts[i - 1]["f1"]
        parts[i]["f1"] = max(parts[i]["f0"] + 1, parts[i]["f1"])
    parts[-1]["f1"] = max(parts[-1]["f0"] + 1, n - 1)

    whips = []
    _last_pos = {"v": None}       # last camera position this shot produced (see eval_part)

    for p in parts:
        if p["move"] == "whip" or p.get("blur"):
            whips.append({"f": p["f0"], "len": max(4, min(12, p["f1"] - p["f0"])), "dir": p.get("dir", "h"), "amt": 1.0})

    def eval_part(idx: int, f: float):
        p = parts[idx]
        # the frame before is what a moving camera may not stray from far (see _shot_target): the previous sample of
        # THIS shot, not the previous shot's pose
        tgt = _shot_target(p, f, p["f0"], p["f1"], keys, heights, set_mobs, cells, prev_pos=_last_pos["v"])
        _last_pos["v"] = tgt["pos"]
        if idx == 0:
            # A shot aims at its OWN subject from frame 0. Blending the opening frames from the previous shot's pose
            # left 13 of 54 shots in in-this-town (2026-12-05) pointing away from the figure they name - the gate
            # reads that as BEHIND / OPEN / "the lead figure is behind the lens", and it is also just wrong: the new
            # shot exists to show something the old one could not. A cut is a cut; the moves inside the shot still
            # blend (see below).
            return tgt
        blend_f = max(3.0, float(p["blend"]) * FPS)
        if p["move"] == "cut" or blend_f <= 0 or (f - p["f0"]) >= blend_f:
            return tgt
        w = _ease_fn(p["ease"])(_clamp((f - p["f0"]) / blend_f, 0.0, 1.0))
        return _mix_pose(eval_part(idx - 1, float(f)), tgt, w, p["arc"], cells)

    def eval_cam(f: float):
        idx = 0
        for i, p in enumerate(parts):
            if f >= p["f0"]:
                idx = i
        return eval_part(idx, f)

    # Sample densely every 2 frames + part boundaries for exact SLERP/arc motion in Remotion linear interpolation
    sample_fs = sorted({0, n - 1, end_f, *range(0, n, 2), *[p["f0"] for p in parts], *[p["f1"] for p in parts]})
    cam_keys = []
    for f in sample_fs:
        pose = eval_cam(float(min(f, n - 1)))
        new_pos = _unstick_pos(pose["pos"], cells)
        delta = _sub(new_pos, pose["pos"])
        pose["pos"] = new_pos
        pose["look"] = _add(pose["look"], delta)
        cam_keys.append(cam(f, pose["pos"], pose["look"], round(pose["fov"], 2), "linear"))
    end_pose = eval_cam(float(n - 1))
    return cam_keys, end_pose, whips
