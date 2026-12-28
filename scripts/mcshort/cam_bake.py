#!/usr/bin/env python3
"""cam_bake.py — Pure-Python sightline-checked `raw.cam` baker for BeatKit / SimKit builds.

Eliminates:
  - Tester's "No camera keys; approximate framing" banner (1:1 Remotion <-> Tester parity!)
  - `CAM_INSIDE_BLOCK`, `CAM_NEAR_EMISSIVE_BLOCK`, `CAM_INSIDE_ACTOR`, `CAM_OCCLUDED_BY_ACTOR`
  - Repetitive slow linear horizontal panning across every shot!

Reads `anim/autokey.json`, `anim/shots.json`, and `sets/*.voxel.json` and emits crisp,
varied, verified `raw.cam` keyframes (locked cuts, expoOut punch-ins, vertical tilts,
pull-backs, whip cuts) ONLY for shots that do not already have explicit `raw.cam`.
"""
from __future__ import annotations

import copy as _copy
import json
import math
from pathlib import Path
from typing import Any


EMISSIVE_BLOCKS = frozenset({
    "lantern", "soul_lantern", "glowstone", "sea_lantern",
    "jack_o_lantern", "shroomlight", "redstone_lamp", "end_rod",
})
NON_SOLID = frozenset({
    "air", "cave_air", "void_air", "water", "lava", "short_grass", "tall_grass",
    "fern", "poppy", "dandelion", "cornflower", "azure_bluet", "torch", "soul_torch",
    "wall_torch", "oak_sapling", "spruce_sapling", "snow", "vine", "lily_pad",
    "red_tulip", "orange_tulip", "white_tulip", "pink_tulip", "oxeye_daisy",
    "dead_bush", "sweet_berry_bush", "sugar_cane", "wheat", "carrots", "potatoes",
    "ladder", "rail", "powered_rail", "oak_sign", "oak_wall_sign", "carpet",
})
SHOT_DIST = {
    "wide": 2.9, "establishing": 3.2, "macro_wide": 3.4, "macro_spectacle": 3.1,
    "medium": 1.95, "two_shot": 2.25, "three_quarter": 1.95,
    "hero": 1.9, "low_angle": 1.85, "high_angle": 2.15, "overhead": 2.8,
    "birds_eye": 3.3, "crane_dive": 3.0, "sky_jump": 2.15, "quote_punch": 1.6,
    "punch_in": 1.55, "gag_snap": 1.45, "tilt_up": 2.1, "tilt_drop": 2.3,
    "closeup": 1.35, "face_closeup": 1.25, "reaction_closeup": 1.3,
    "prop_closeup": 1.25, "ecu_eye": 0.9, "pull_back": 2.5, "whip_pan": 2.0,
}
DEF_EL = {
    "wide": 10.0, "establishing": 14.0, "high_angle": 28.0, "overhead": 54.0,
    "birds_eye": 66.0, "crane_dive": 44.0, "low_angle": -4.0, "hero": -2.0,
    "sky_jump": -10.0, "prop_closeup": 12.0, "face_closeup": 2.0,
    "reaction_closeup": 2.0, "tilt_up": -6.0, "tilt_drop": 24.0,
}
DEF_FOV = {
    "wide": 52.0, "establishing": 54.0, "face_closeup": 40.0,
    "prop_closeup": 40.0, "ecu_eye": 36.0, "gag_snap": 38.0, "punch_in": 40.0,
}
FACE_NORMAL = {
    "+z": (0.0, 0.0, 1.0),
    "-z": (0.0, 0.0, -1.0),
    "+x": (1.0, 0.0, 0.0),
    "-x": (-1.0, 0.0, 0.0),
}
_TOP_DOWN_SHOTS = frozenset({"overhead", "birds_eye", "high_angle", "crane_dive"})


def _detect_gaze_target(
    sp: dict,
    figs: dict,
    winfo: dict[str, list[list[float]]],
    cast: dict,
    cast_h: dict[str, float],
    u: float,
    dur: int,
    subj_ids: set[str],
) -> tuple[str | None, list[float] | None, tuple[float, float, float] | None]:
    """Detect what the shot's actor(s) are looking at: ('sky'|'prop'|'low_prop', target_pt, face_normal|None)."""
    raw = sp.get("raw") or {}
    cam = sp.get("cam") or {}
    tags = [str(t).lower() for t in (raw.get("tags") or []) if isinstance(t, str)]
    f_now = u * max(1, dur - 1)
    # 1. Explicit cam.gazeTarget override
    gt = cam.get("gazeTarget")
    if _is_v3(gt):
        gp = [float(gt[0]), float(gt[1]), float(gt[2])]
        anchor_y = max((_eval_u(winfo[a], u, dur)[1] + cast_h.get(a, 1.8) for a in subj_ids if a in winfo), default=1.8)
        kind = "sky" if gp[1] > anchor_y + 0.9 else ("low_prop" if gp[1] < anchor_y - 0.9 else "prop")
        return kind, gp, None
    # 2. Sky reveal / lookUp act
    acts_map = sp.get("acts") or {}
    has_sky_tag = any(t == "sky_reveal" or t.startswith("sky_reveal:") for t in tags)
    for aid in (subj_ids or set(winfo.keys())):
        if aid not in winfo:
            continue
        ap = _eval_u(winfo[aid], u, dur)
        ah = cast_h.get(aid, 1.8)
        for act in (acts_map.get(aid) or []):
            if not isinstance(act, dict):
                continue
            af = float(act.get("f") or 0) if isinstance(act.get("f"), (int, float)) else 0.0
            alen = float(act.get("len") or 30) if isinstance(act.get("len"), (int, float)) else 30.0
            if act.get("kind") == "lookUp" and af - 2.0 <= f_now <= af + alen + 4.0:
                if _is_v3(act.get("target")):
                    return "sky", [float(v) for v in act["target"][:3]], None
                yaw = math.radians(-_yaw_deg(figs.get(aid) or {}, winfo[aid]))
                return "sky", [ap[0] + math.sin(yaw) * 4.5, ap[1] + ah + 4.8, ap[2] + math.cos(yaw) * 4.5], None
    if has_sky_tag and winfo:
        aid = next(iter(subj_ids & set(winfo.keys()) or winfo.keys()))
        ap = _eval_u(winfo[aid], u, dur)
        ah = cast_h.get(aid, 1.8)
        yaw = math.radians(-_yaw_deg(figs.get(aid) or {}, winfo[aid]))
        return "sky", [ap[0] + math.sin(yaw) * 4.5, ap[1] + ah + 4.8, ap[2] + math.cos(yaw) * 4.5], None
    # 3. TV / text panel inspection (readable front normal)
    prop_tag = any(t.startswith(("looking_at_prop:", "target_prop:", "gaze_reveal")) for t in tags)
    texts = [tx for tx in (raw.get("texts") or []) if isinstance(tx, dict) and _is_v3(tx.get("at"))]
    if texts and winfo:
        aid = next(iter(subj_ids & set(winfo.keys()) or winfo.keys()))
        ap = _eval_u(winfo[aid], u, dur)
        yaw = math.radians(-_yaw_deg(figs.get(aid) or {}, winfo[aid]))
        fx, fz = math.sin(yaw), math.cos(yaw)
        for tx in texts:
            tp = [float(tx["at"][0]), float(tx["at"][1]), float(tx["at"][2])]
            dx, dz = tp[0] - ap[0], tp[2] - ap[2]
            d_xz = math.hypot(dx, dz)
            if 0.35 <= d_xz <= 8.5 and ((dx * fx + dz * fz) / d_xz > 0.25 or prop_tag):
                fn = FACE_NORMAL.get(str(tx.get("face") or "+z"), (0.0, 0.0, 1.0))
                return "prop", tp, fn
    # 4. Actor looking at a low target (dog/wolf/cat/prop) or elevated point via `fig.look`
    for aid in (subj_ids or set(winfo.keys())):
        fs = figs.get(aid) or {}
        ap = _eval_u(winfo[aid], u, dur)
        ah = cast_h.get(aid, 1.8)
        lk = fs.get("look")
        if _is_v3(lk):
            lp = [float(lk[0]), float(lk[1]), float(lk[2])]
            if lp[1] > ap[1] + ah + 0.9:
                return "sky", lp, None
            if lp[1] < ap[1] + 0.9:
                return "low_prop", lp, None
            if prop_tag:
                return "prop", lp, None
        elif isinstance(lk, str) and lk in winfo:
            mob_t = str((cast.get(lk) or {}).get("mob") or "")
            if mob_t in ("wolf", "dog", "cat", "pig", "chicken", "fox", "rabbit") or cast_h.get(lk, 1.8) < 1.1:
                lp = _eval_u(winfo[lk], u, dur)
                return "low_prop", [lp[0], lp[1] + cast_h.get(lk, 0.85) * 0.5, lp[2]], None
    # 5. Active point/reach/tap act pointing at a world target
    for aid in (subj_ids or set(winfo.keys())):
        ap = _eval_u(winfo[aid], u, dur)
        ah = cast_h.get(aid, 1.8)
        for act in (acts_map.get(aid) or []):
            if not isinstance(act, dict) or not _is_v3(act.get("target")):
                continue
            af = float(act.get("f") or 0) if isinstance(act.get("f"), (int, float)) else 0.0
            alen = float(act.get("len") or 24) if isinstance(act.get("len"), (int, float)) else 24.0
            if act.get("kind") in ("point", "reach", "tap", "careTap") and af - 2.0 <= f_now <= af + alen + 4.0:
                tp = [float(v) for v in act["target"][:3]]
                if tp[1] > ap[1] + ah + 0.8:
                    return "sky", tp, None
                if tp[1] < ap[1] + 0.9:
                    return "low_prop", tp, None
                if prop_tag:
                    return "prop", tp, None
    return None, None, None


def _is_v3(x: Any) -> bool:
    return isinstance(x, (list, tuple)) and len(x) >= 3 and all(isinstance(v, (int, float)) for v in x[:3])


def _load_set_grids(sets_dir: Path, set_id: str, cache: dict[str, tuple[set[tuple[int, int, int]], set[tuple[int, int, int]]]]) -> tuple[set[tuple[int, int, int]], set[tuple[int, int, int]]]:
    if set_id in cache:
        return cache[set_id]
    solids: set[tuple[int, int, int]] = set()
    lights: set[tuple[int, int, int]] = set()
    vf = sets_dir / f"{set_id}.voxel.json"
    if vf.is_file():
        vd = json.loads(vf.read_text(encoding="utf-8"))
        pal = vd.get("palette") or {}
        for op in vd.get("ops") or []:
            blk_key = op.get("block")
            if blk_key is None:
                continue
            bname = str(pal.get(blk_key, blk_key)).split("[")[0].replace("minecraft:", "")
            is_air = bname in ("air", "cave_air", "void_air")
            is_solid = bname not in NON_SOLID
            is_light = bname in EMISSIVE_BLOCKS
            if op.get("op") == "block" and _is_v3(op.get("at")):
                cell = (int(op["at"][0]), int(op["at"][1]), int(op["at"][2]))
                if is_air or not is_solid:
                    solids.discard(cell)
                else:
                    solids.add(cell)
                if is_light:
                    lights.add(cell)
                elif is_air:
                    lights.discard(cell)
            elif op.get("op") == "fill" and _is_v3(op.get("from")) and _is_v3(op.get("to")):
                a, b = op["from"], op["to"]
                for y in range(min(int(a[1]), int(b[1])), max(int(a[1]), int(b[1])) + 1):
                    for z in range(min(int(a[2]), int(b[2])), max(int(a[2]), int(b[2])) + 1):
                        for x in range(min(int(a[0]), int(b[0])), max(int(a[0]), int(b[0])) + 1):
                            cell = (x, y, z)
                            if is_air or not is_solid:
                                solids.discard(cell)
                            else:
                                solids.add(cell)
                            if is_light:
                                lights.add(cell)
                            elif is_air:
                                lights.discard(cell)
    cache[set_id] = (solids, lights)
    return solids, lights


def _fval(v, dur):
    if isinstance(v, (int, float)):
        return float(v)
    if v == "mid":
        return (dur - 1) / 2.0
    if v == "end":
        return float(max(0, dur - 1))
    return 0.0


def _path_at_dist(pts, d):
    """Point at XZ arc-distance d along pts (y lerped by segment progress)."""
    if not pts:
        return [0.0, 0.0, 0.0]
    if len(pts) == 1 or d <= 0:
        return list(pts[0])
    for a, b in zip(pts, pts[1:]):
        ln = math.hypot(b[0] - a[0], b[2] - a[2])
        if ln <= 1e-9 or d <= ln:
            t = (d / ln) if ln > 1e-9 else 0.0
            return [a[k] + (b[k] - a[k]) * t for k in range(3)]
        d -= ln
    return list(pts[-1])


_FACE_NORMALS = {"+z": (0.0, 0.0, 1.0), "-z": (0.0, 0.0, -1.0), "+x": (1.0, 0.0, 0.0), "-x": (-1.0, 0.0, 0.0)}


def _snap_ground(cells, x, z, y_hint=0.0, body_r=0.30):
    """Mirror autokey._legal_ground: the stage builder snaps every fig start / walk via point
    onto legal ground (<=1 m nudge) before emitting route keys, so the gate sees SNAPPED
    positions. The baker must validate the same points or its mirror misses edge clips on
    hand-placed sim coords (up to 0.5 m off). Returns [x, y, z] or None."""
    if not cells:
        return None
    y0 = math.floor(y_hint)

    def legal(px, pz):
        xi, zi = math.floor(px), math.floor(pz)
        top = None
        for probe in range(y0, y0 + 8):
            if (xi, probe, zi) not in cells and (xi, probe - 1, zi) in cells:
                top = probe
                break
        if top is None:
            return None
        for dy in (1, 2):
            for ox in (-body_r, 0.0, body_r):
                for oz in (-body_r, 0.0, body_r):
                    if (math.floor(px + ox), top + dy - 1, math.floor(pz + oz)) in cells:
                        return None
        return [round(px, 3), float(top), round(pz, 3)]

    hit = legal(x, z)
    if hit:
        return hit
    best = None
    for radius in (0.25, 0.5, 0.75, 1.0):
        for dx, dz in ((radius, 0), (-radius, 0), (0, radius), (0, -radius),
                       (radius, radius), (-radius, radius), (radius, -radius), (-radius, -radius)):
            spot = legal(x + dx, z + dz)
            if spot and (best is None or math.hypot(spot[0] - x, spot[2] - z) < math.hypot(best[0] - x, best[2] - z)):
                best = spot
        if best:
            return best
    return None


def _walk_pts(fs: dict, prev_pos: dict[str, list[float]], aid: str, dur: int, cells=None) -> list:
    """Frame-space breakpoints [(frame, pt), ...] mirroring autokey.py walk expansion:
    actor holds via[0] until walk.start, travels at walk.speed m/frame, stops at stopF."""
    last_f = float(max(0, dur - 1))
    wk = fs.get("walk")
    if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
        pts = [
            list(prev_pos[aid]) if (vp == "prev" and aid in prev_pos) else ([float(vp[0]), float(vp[1]), float(vp[2])] if _is_v3(vp) else None)
            for vp in wk["via"]
        ]
        pts = [q for q in pts if q is not None]
        if pts and cells:
            pts = [(_snap_ground(cells, q[0], q[2], q[1]) or q) for q in pts]
        if pts:
            total = sum(math.hypot(b[0] - a[0], b[2] - a[2]) for a, b in zip(pts, pts[1:]))
            if total < 0.25:
                return [(0.0, list(pts[-1])), (last_f, list(pts[-1]))]
            f_start = _fval(wk.get("start", 0), dur)
            ent = fs.get("enterF", fs.get("appearF", wk.get("enterF", wk.get("appearF"))))
            if ent is not None:
                f_start = max(f_start, _fval(ent, dur))
            spd = float(wk.get("speed") or 0.12)
            # Builder route() keys keep walking past walk.stopF until the via route is
            # exhausted (stopF only drives gait/act scheduling) — mirror that: travel the
            # FULL via at walk.speed, then hold. Freezing at stopF framed phantom positions
            # ~1m behind the gate's actor (shots 24/55 HEAD_CUT).
            travel = total
            end_f = f_start + (travel / spd if spd > 0 else 0.0)
            bps = [(0.0, list(pts[0]))]
            if f_start > 0:
                bps.append((min(f_start, last_f), list(pts[0])))
            acc = 0.0
            for j in range(1, len(pts)):
                acc += math.hypot(pts[j][0] - pts[j - 1][0], pts[j][2] - pts[j - 1][2])
                if acc <= travel + 1e-9 and spd > 0:
                    vf = f_start + acc / spd
                    if vf <= last_f:
                        bps.append((vf, list(pts[j])))
                    else:
                        break
            end_pt = _path_at_dist(pts, travel)
            if end_f < last_f:
                bps.append((end_f, list(end_pt)))
                bps.append((last_f, list(end_pt)))
            else:
                # Still walking at shot end: truncate at TRUE speed (never time-stretch the walk).
                bps.append((last_f, list(_path_at_dist(pts, max(0.0, (last_f - f_start) * spd)) if spd > 0 else end_pt)))
            bps.sort(key=lambda t: t[0])
            return bps
    ks = [k for k in (fs.get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
    if ks:
        _raw_bps = [(_fval(k.get("f", 0), dur), [float(k["at"][0]), float(k["at"][1]), float(k["at"][2])]) for k in ks]
        # Gate seg() eases each segment with the END key's ease (default inOut when absent) —
        # mirror that curve with densified breakpoints or slow-start keyframed walks (sim
        # sneak escapes) validate against phantom mid-segment positions ~1 m ahead of render.
        bps = [_raw_bps[0]]
        for _i in range(1, len(_raw_bps)):
            _fa, _pa = _raw_bps[_i - 1]
            _fb, _pb = _raw_bps[_i]
            _fn = _EASE_FN.get(str(ks[_i].get("ease") or "inOut"), _EASE_FN["inOut"])
            for _si in range(1, 9):
                _t = _si / 9.0
                _k = _fn(_t)
                bps.append((_fa + (_fb - _fa) * _t, [_pa[j] + (_pb[j] - _pa[j]) * _k for j in range(3)]))
            bps.append((_fb, list(_pb)))
        if bps[0][0] > 0:
            bps.insert(0, (0.0, list(bps[0][1])))
        if bps[-1][0] < last_f:
            bps.append((last_f, list(bps[-1][1])))
        bps.sort(key=lambda t: t[0])
        return bps
    ap = fs.get("at")
    if ap == "prev" and aid in prev_pos:
        return [(0.0, list(prev_pos[aid])), (last_f, list(prev_pos[aid]))]
    if _is_v3(ap):
        q = [float(ap[0]), float(ap[1]), float(ap[2])]
        if cells:
            q = _snap_ground(cells, q[0], q[2], q[1]) or q
        return [(0.0, q), (last_f, list(q))]
    return []

def _phantom_pts(fs: dict, prev_pos: dict[str, list[float]], aid: str) -> list[list[float]]:
    """Raw via/key point list (preflight's segment-index actor model, _walk_info mirror)."""
    wk = fs.get("walk")
    if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
        pts = []
        for vp in wk["via"]:
            if vp == "prev" and aid in prev_pos:
                pts.append(list(prev_pos[aid]))
            elif _is_v3(vp):
                pts.append([float(vp[0]), float(vp[1]), float(vp[2])])
        if pts:
            return pts
    ks = [k for k in (fs.get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
    if ks:
        return [[float(k["at"][0]), float(k["at"][1]), float(k["at"][2])] for k in ks]
    ap = fs.get("at")
    if ap == "prev" and aid in prev_pos:
        return [list(prev_pos[aid])]
    if _is_v3(ap):
        return [[float(ap[0]), float(ap[1]), float(ap[2])]]
    return []


def _eval_phantom(pts, u: float) -> list[float]:
    """Segment-index interpolation over the raw point list (preflight _eval_at_u mirror)."""
    if not pts:
        return [0.0, 0.0, 0.0]
    if len(pts) == 1:
        return list(pts[0])
    seg = max(0.0, min(1.0, u)) * (len(pts) - 1)
    idx = min(len(pts) - 2, max(0, int(seg)))
    t = seg - idx
    return [pts[idx][k] + (pts[idx + 1][k] - pts[idx][k]) * t for k in range(3)]


def _eval_u(bps, u: float, dur: int = 72) -> list[float]:
    """Actor position at shot-fraction u, interpolated in FRAME space (mirrors renderer/gate)."""
    if not bps:
        return [0.0, 0.0, 0.0]
    if len(bps) == 1:
        return list(bps[0][1])
    f = max(0.0, min(1.0, u)) * max(0.0, float(dur - 1))
    if f <= bps[0][0]:
        return list(bps[0][1])
    for (fa, pa), (fb, pb) in zip(bps, bps[1:]):
        if f <= fb:
            t = ((f - fa) / (fb - fa)) if fb > fa else 0.0
            return [pa[k] + (pb[k] - pa[k]) * t for k in range(3)]
    return list(bps[-1][1])

def _yaw_deg(fs: dict, pts: list[list[float]]) -> float:
    if isinstance(fs.get("facing"), (int, float)):
        return float(fs["facing"])
    pts = [q for _, q in pts] if pts and isinstance(pts[0], (list, tuple)) and len(pts[0]) == 2 and isinstance(pts[0][1], (list, tuple)) else pts
    if len(pts) >= 2:
        dx, dz = pts[-1][0] - pts[0][0], pts[-1][2] - pts[0][2]
        if math.hypot(dx, dz) > 0.05:
            return -math.degrees(math.atan2(dx, dz))
    return 0.0


def _clear_pt(
    pos: list[float],
    look: list[float],
    solids: set[tuple[int, int, int]],
    lights: set[tuple[int, int, int]],
    actor_pts: dict[str, tuple[list[float], float]],
    subj_ids: set[str],
) -> bool:
    if pos[1] < 0.45:
        return False
    # Solid-face clearance: lens must sit >=0.20m from any solid cell face (gate CAM_SOLID)
    _cx, _cy, _cz = math.floor(pos[0]), math.floor(pos[1]), math.floor(pos[2])
    for _dx in (-1, 0, 1):
        for _dy in (-1, 0, 1):
            for _dz in (-1, 0, 1):
                _cell = (_cx + _dx, _cy + _dy, _cz + _dz)
                if _cell in solids:
                    _qx = min(max(pos[0], _cell[0]), _cell[0] + 1)
                    _qy = min(max(pos[1], _cell[1]), _cell[1] + 1)
                    _qz = min(max(pos[2], _cell[2]), _cell[2] + 1)
                    if (_qx - pos[0]) ** 2 + (_qy - pos[1]) ** 2 + (_qz - pos[2]) ** 2 < 0.0676:
                        return False
    # Solid voxel check around camera box
    for dx in (-0.30, 0.0, 0.30):
        for dy in (-0.25, 0.0, 0.25):
            for dz in (-0.30, 0.0, 0.30):
                if (math.floor(pos[0] + dx), math.floor(pos[1] + dy), math.floor(pos[2] + dz)) in solids:
                    return False
    # Emissive glare clearance >= 0.85m
    for lx, ly, lz in lights:
        if math.dist(pos, (lx + 0.5, ly + 0.5, lz + 0.5)) < 0.85:
            return False
    # Camera outside ALL actor cylinders
    rx, ry, rz = look[0] - pos[0], look[1] - pos[1], look[2] - pos[2]
    rlen2 = rx * rx + ry * ry + rz * rz
    _first_aid = next(iter(actor_pts), None)
    for aid, (ap, ah) in actor_pts.items():
        if aid == _first_aid and rlen2 > 0.25:
            # Lead-in-front guard: never bake a lens the lead figure sits behind (gate BEHIND fails the shot).
            _tt = ((ap[0] - pos[0]) * rx + ((ap[1] + ah * 0.55) - pos[1]) * ry + (ap[2] - pos[2]) * rz) / rlen2
            if _tt < 0.04 and math.dist(pos, (ap[0], ap[1], ap[2])) < 15.0:
                return False
        if math.hypot(pos[0] - ap[0], pos[2] - ap[2]) < 0.72 and (ap[1] - 0.15) <= pos[1] <= (ap[1] + ah + 0.40):
            return False
        if aid not in subj_ids and rlen2 > 0.25:
            tt = ((ap[0] - pos[0]) * rx + ((ap[1] + ah * 0.55) - pos[1]) * ry + (ap[2] - pos[2]) * rz) / rlen2
            if 0.12 < tt < 0.88:
                qx, qy, qz = pos[0] + tt * rx, pos[1] + tt * ry, pos[2] + tt * rz
                if math.hypot(qx - ap[0], qz - ap[2]) < 0.56 and (ap[1] - 0.05) <= qy <= (ap[1] + ah + 0.25):
                    return False
    # Line-of-sight solid check (ignore very ends near subject/camera)
    dist = math.sqrt(rlen2)
    steps = max(3, int(dist / 0.4))
    for i in range(1, steps):
        u = i / steps
        if u > 0.90:
            break
        q = (pos[0] + rx * u, pos[1] + ry * u, pos[2] + rz * u)
        if (math.floor(q[0]), math.floor(q[1]), math.floor(q[2])) in solids:
            return False
    return True


def _resolve_subj(
    subj: Any,
    figs: dict,
    winfo: dict,
    cast_h: dict[str, float],
    u: float,
    aspect: float,
    dur: int = 72,
) -> tuple[list[float], float, float, float, bool, set[str]]:
    if isinstance(subj, dict) and _is_v3(subj.get("at")):
        pt = [float(v) for v in subj["at"]]
        return pt, float(subj.get("h") or 1.4), float(subj.get("span") or 1.0), math.radians(-float(subj.get("facing") or 0.0)), True, set()
    if isinstance(subj, str) and subj.startswith(("two:", "group:")):
        ids = [x.strip() for x in subj.split(":", 1)[1].split(",") if x.strip() in winfo]
        if ids:
            pts = [_eval_u(winfo[x], u, dur) for x in ids]
            mid = [sum(q[k] for q in pts) / len(pts) for k in range(3)]
            sh = max(cast_h.get(x, 1.8) for x in ids)
            span = min(16.0, math.hypot(max(q[0] for q in pts) - min(q[0] for q in pts), max(q[2] for q in pts) - min(q[2] for q in pts)) + 0.6)
            fx = sum(math.sin(-math.radians(_yaw_deg(figs[x], winfo[x]))) for x in ids)
            fz = sum(math.cos(-math.radians(_yaw_deg(figs[x], winfo[x]))) for x in ids)
            yaw = max(-0.72, min(0.72, math.atan2(fx, fz))) if math.hypot(fx, fz) > 0.25 else 0.35
            return mid, sh, span, yaw, False, set(ids)
    if isinstance(subj, dict) and isinstance(subj.get("targets"), list):
        ids = [str(x).strip() for x in subj["targets"] if isinstance(x, str) and x.strip() in winfo]
        extra_pts = [[float(x[0]), float(x[1]), float(x[2])] for x in subj["targets"] if _is_v3(x)]
        pts = [_eval_u(winfo[x], u, dur) for x in ids] + extra_pts
        if pts:
            mid = [sum(q[k] for q in pts) / len(pts) for k in range(3)]
            sh = max([cast_h.get(x, 1.8) for x in ids] + [1.6])
            span = min(16.0, math.hypot(max(q[0] for q in pts) - min(q[0] for q in pts), max(q[2] for q in pts) - min(q[2] for q in pts)) + float(subj.get("pad") or 1.0))
            return mid, sh, span, 0.2, False, set(ids)
    tid = str(subj or "").replace("face:", "").strip()
    if tid in winfo:
        return _eval_u(winfo[tid], u, dur), cast_h.get(tid, 1.8), 0.0, -math.radians(_yaw_deg(figs[tid], winfo[tid])), False, {tid}
    if winfo:
        fid = next(iter(winfo))
        return _eval_u(winfo[fid], u, dur), cast_h.get(fid, 1.8), 0.0, -math.radians(_yaw_deg(figs[fid], winfo[fid])), False, {fid}
    return [0.0, 0.0, 0.0], 1.8, 0.0, 0.0, True, set()


_EASE_FN = {
    "linear": lambda t: t,
    "inOut": lambda t: 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2,
    "cubicOut": lambda t: 1 - (1 - t) ** 3,
    "expoOut": lambda t: 1.0 if t >= 1 else 1 - 2 ** (-10 * t),
    "expoIn": lambda t: 0.0 if t <= 0 else 2 ** (10 * t - 10),
    "backOut": lambda t: 1 + 2.9 * (t - 1) ** 3 + 1.9 * (t - 1) ** 2,
}


def _repair_cam_keys(keys, winfo, cast_h, dur, aspect, subj_ids, solids, lights, lock=False, pinfo=None, exit_spans=None, signs=None):
    """Mirror the staging gate's eased interpolation over the baked keys; nudge keys until
    every figure's head stays in frame and framed subjects don't clip top/side or fall
    behind the lens at ANY frame (gate HEAD_CUT/BEHIND sample the interpolated stream)."""
    if not keys or not winfo or dur < 2:
        return keys
    last_f = dur - 1
    _stationary_ids = {aid for aid, bps in winfo.items() if len({(round(q[0], 2), round(q[2], 2)) for _f, q in bps}) <= 1}

    def cam_raw(fr):
        f = float(fr)
        for k in keys:
            if k.get("cut") and k["f"] - 1 < f < k["f"]:
                f = k["f"] - 1
        if f <= keys[0]["f"]:
            return list(keys[0]["pos"]), list(keys[0]["look"]), float(keys[0]["fov"])
        for i in range(1, len(keys)):
            if f < keys[i]["f"]:
                span = max(1e-9, float(keys[i]["f"] - keys[i - 1]["f"]))
                raw = max(0.0, min(1.0, (f - keys[i - 1]["f"]) / span))
                e = _EASE_FN.get(str(keys[i].get("ease") or "inOut"), _EASE_FN["inOut"])(raw)
                a, b = keys[i - 1], keys[i]
                pos = [a["pos"][j] + (b["pos"][j] - a["pos"][j]) * e for j in range(3)]
                look = [a["look"][j] + (b["look"][j] - a["look"][j]) * e for j in range(3)]
                return pos, look, a["fov"] + (b["fov"] - a["fov"]) * e
        lk = keys[-1]
        return list(lk["pos"]), list(lk["look"]), float(lk["fov"])

    _cuts = [k["f"] for k in keys if k.get("cut")]

    def cam_at(fr):
        # Mirror gate cam_at: eased seg + gaussian smoothing (sigma=2, never across cuts).
        def side(g):
            for c in _cuts:
                if fr < c and g >= c:
                    return c - 1
                if fr >= c and g < c:
                    return c
            return g
        pos, look, fov, ws = [0.0] * 3, [0.0] * 3, 0.0, 0.0
        for i in range(-4, 5):
            w = math.exp(-(i * i) / 8.0)
            pp, ll, fv = cam_raw(side(fr + i))
            for j in range(3):
                pos[j] += pp[j] * w
                look[j] += ll[j] * w
            fov += fv * w
            ws += w
        return [v / ws for v in pos], [v / ws for v in look], fov / ws

    def seg_at(fr):
        """(arrival_idx, eased_k) for frame fr, mirroring seg()."""
        for i in range(1, len(keys)):
            if fr < keys[i]["f"]:
                span = max(1e-9, float(keys[i]["f"] - keys[i - 1]["f"]))
                raw = max(0.0, min(1.0, (fr - keys[i - 1]["f"]) / span))
                e = _EASE_FN.get(str(keys[i].get("ease") or "inOut"), _EASE_FN["inOut"])(raw)
                return i, e
        return len(keys) - 1, 1.0

    def violations():
        out = []
        for fr in range(0, dur):
            u = fr / max(1.0, last_f)
            pos, look, fov = cam_at(fr)
            fw = [look[j] - pos[j] for j in range(3)]
            n = math.sqrt(sum(v * v for v in fw)) or 1e-9
            fw = [v / n for v in fw]
            rt = [-fw[2], 0.0, fw[0]]
            nr = math.hypot(rt[0], rt[2])
            rt = [1.0, 0.0, 0.0] if nr < 1e-6 else [rt[0] / nr, 0.0, rt[2] / nr]
            up = [rt[1] * fw[2] - rt[2] * fw[1], rt[2] * fw[0] - rt[0] * fw[2], rt[0] * fw[1] - rt[1] * fw[0]]
            th = math.tan(math.radians(max(8.0, fov)) / 2.0) or 1e-9
            tw = th * max(0.1, aspect)

            def proj(q, pos=pos, fw=fw, rt=rt, up=up, th=th, tw=tw):
                d = [q[j] - pos[j] for j in range(3)]
                z = sum(d[j] * fw[j] for j in range(3))
                if z <= 0.05:
                    return None
                sx = sum(d[j] * rt[j] for j in range(3)) / z / tw
                sy = sum(d[j] * up[j] for j in range(3)) / z / th
                return (0.5 + sx / 2, 0.5 - sy / 2, z)

            si, ek = seg_at(fr)
            _cell = (math.floor(pos[0]), math.floor(pos[1]), math.floor(pos[2]))
            _near_solid = _cell in solids
            if not _near_solid:
                _cx, _cy, _cz = _cell
                for _dx in (-1, 0, 1):
                    for _dy in (-1, 0, 1):
                        for _dz in (-1, 0, 1):
                            _cl = (_cx + _dx, _cy + _dy, _cz + _dz)
                            if _cl in solids:
                                _qx = min(max(pos[0], _cl[0]), _cl[0] + 1)
                                _qy = min(max(pos[1], _cl[1]), _cl[1] + 1)
                                _qz = min(max(pos[2], _cl[2]), _cl[2] + 1)
                                if (_qx - pos[0]) ** 2 + (_qy - pos[1]) ** 2 + (_qz - pos[2]) ** 2 < 0.0676:
                                    _near_solid = True
                                    break
                        if _near_solid:
                            break
                    if _near_solid:
                        break
            if _near_solid:
                out.append((fr, "camera", "solid", list(pos), 0.0, si, ek))
            if signs:
                for _tat, _fn in signs:
                    _vx2, _vz2 = pos[0] - _tat[0], pos[2] - _tat[2]
                    _vl2 = math.hypot(_vx2, _vz2)
                    if _vl2 > 0.3 and (_fn[0] * _vx2 + _fn[2] * _vz2) / _vl2 < 0.05:
                        out.append((fr, "camera", "sign", list(_tat), 0.0, si, ek))
                        break
            for aid, bps in winfo.items():
                if exit_spans and aid not in subj_ids:
                    # Exit-tagged BYSTANDERS are gate-exempt; subjects are not (gate SEE
                    # still requires see/subject actors visible across their exit span).
                    _ex = exit_spans.get(aid) or exit_spans.get("*")
                    if _ex and any(_a <= fr <= _b for _a, _b in _ex):
                        continue
                ap = _eval_u(bps, u, dur)
                ah = cast_h.get(aid, 1.8)
                hp = proj([ap[0], ap[1] + ah, ap[2]])
                nk = proj([ap[0], ap[1] + ah - 0.5 * min(1.0, ah / 1.8), ap[2]])
                iss = aid in subj_ids
                if hp is None or nk is None:
                    if iss:
                        out.append((fr, aid, "behind", ap, ah, si, ek))
                    continue
                if hp[1] < 0.02:
                    out.append((fr, aid, "top", ap, ah, si, ek))
                elif nk[1] > 0.98:
                    out.append((fr, aid, "bottom", ap, ah, si, ek))
                elif iss:
                    hwh = 0.32 * min(1.0, ah / 1.8) / hp[2] / tw / 2
                    if hp[0] - hwh * 0.8 < 0.01 or hp[0] + hwh * 0.8 > 0.99:
                        out.append((fr, aid, "side", ap, ah, si, ek))
                elif aid in _stationary_ids and len(winfo) <= 4:
                    _fp = proj(ap)
                    if _fp is not None:
                        # Mirror gate stationary_crop exactly: fully-off boxes are skipped,
                        # and share is the visible AREA fraction of the screen box (>=0.12).
                        hwh = 0.32 * min(1.0, ah / 1.8) / hp[2] / tw / 2
                        hwf = 0.16 / _fp[2] / tw
                        _x0 = min(_fp[0] - hwf, hp[0] - hwh)
                        _x1 = max(_fp[0] + hwf, hp[0] + hwh)
                        _y0, _y1 = hp[1], _fp[1]
                        if not (_x1 < 0 or _x0 > 1 or _y1 < 0 or _y0 > 1):
                            _share = (max(0.0, min(1.0, _x1) - max(0.0, _x0)) / max(1e-6, _x1 - _x0)) * (max(0.0, min(1.0, _y1) - max(0.0, _y0)) / max(1e-6, _y1 - _y0))
                            hx0, hx1 = hp[0] - hwh * 0.8, hp[0] + hwh * 0.8
                            if _share >= 0.12 and (hx0 < -0.10 or hx1 > 1.10 or hx1 < 0.04 or hx0 > 0.96):
                                out.append((fr, aid, "side", ap, ah, si, ek))
                if iss:
                    _hd = [ap[0], ap[1] + ah * 0.9, ap[2]]
                    _L = math.dist(pos, _hd)
                    if _L > 0.35:
                        _steps = max(2, int((_L - 0.35) / 0.1))
                        for _si2 in range(1, _steps):
                            _t = (0.05 + _si2 * 0.1) / _L
                            _q = [pos[j] + (_hd[j] - pos[j]) * _t for j in range(3)]
                            if (math.floor(_q[0]), math.floor(_q[1]), math.floor(_q[2])) in solids:
                                out.append((fr, aid, "blocked", ap, ah, si, ek))
                                break
        return out

    def _actor_pts_at(fr):
        u = fr / max(1.0, last_f)
        sp = {a2: (_eval_u(b2, u, dur), cast_h.get(a2, 1.8)) for a2, b2 in winfo.items()}
        ph = {a2: (_eval_phantom(q2, u), cast_h.get(a2, 1.8)) for a2, q2 in (pinfo or {}).items() if q2}
        return sp, ph

    def _pos_ok(cand, look, fr):
        sp, ph = _actor_pts_at(fr)
        if not _clear_pt(cand, look, solids, lights, sp, subj_ids):
            return False
        return not ph or _clear_pt(cand, look, solids, lights, ph, subj_ids)

    def _los_clear(ppos, target):
        L = math.dist(ppos, target)
        if L <= 0.35:
            return True
        steps = max(2, int((L - 0.35) / 0.1))
        for si2 in range(1, steps):
            t = (0.05 + si2 * 0.1) / L
            q = [ppos[j] + (target[j] - ppos[j]) * t for j in range(3)]
            if (math.floor(q[0]), math.floor(q[1]), math.floor(q[2])) in solids:
                return False
        return True

    def _fix_solid(key, fr, other_pos=None):
        bx, by, bz = (math.floor(key["pos"][0]), math.floor(key["pos"][1]), math.floor(key["pos"][2]))
        best = None
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    cl = (bx + dx, by + dy, bz + dz)
                    if cl in solids:
                        q = [min(max(key["pos"][j], cl[j]), cl[j] + 1) for j in range(3)]
                        d2 = sum((key["pos"][j] - q[j]) ** 2 for j in range(3))
                        if best is None or d2 < best[0]:
                            best = (d2, q)
        fw = [key["pos"][j] - key["look"][j] for j in range(3)]
        fw[1] = 0.0
        n = math.hypot(fw[0], fw[2]) or 1.0
        fw = [fw[0] / n, 0.0, fw[2] / n]
        perp = [-fw[2], 0.0, fw[0]]
        cands = []
        # Frame-aware push: shove the key off the solid the CAMERA grazes at frame fr
        # (key-pos nearest solid may be a different cell; hold-pose just relocates the graze).
        _fp = cam_at(fr)[0]
        _fbx, _fby, _fbz = (math.floor(_fp[0]), math.floor(_fp[1]), math.floor(_fp[2]))
        _fbest = None
        for _dx in (-1, 0, 1):
            for _dy in (-1, 0, 1):
                for _dz in (-1, 0, 1):
                    _cl = (_fbx + _dx, _fby + _dy, _fbz + _dz)
                    if _cl in solids:
                        _q = [min(max(_fp[j], _cl[j]), _cl[j] + 1) for j in range(3)]
                        _d2 = sum((_fp[j] - _q[j]) ** 2 for j in range(3))
                        if _fbest is None or _d2 < _fbest[0]:
                            _fbest = (_d2, _q)
        if _fbest is not None and _fbest[0] > 1e-9:
            _dv = [_fp[j] - _fbest[1][j] for j in range(3)]
            _n = math.sqrt(sum(v * v for v in _dv)) or 1.0
            for _mag in (0.65, 1.15, 0.35):
                cands.append([key["pos"][j] + _dv[j] / _n * _mag for j in range(3)])
        cands.append([key["pos"][j] + perp[j] * 1.1 for j in range(3)])
        cands.append([key["pos"][j] - perp[j] * 1.1 for j in range(3)])
        if best is not None:
            dv = [key["pos"][j] - best[1][j] for j in range(3)]
            n = math.sqrt(sum(v * v for v in dv)) or 1.0
            cands.append([key["pos"][j] + dv[j] / n * 0.4 for j in range(3)])
        if other_pos is not None:
            cands.append(list(other_pos))
        cands.append([key["pos"][j] + perp[j] * 0.45 for j in range(3)])
        cands.append([key["pos"][j] - perp[j] * 0.45 for j in range(3)])
        cands.append([key["pos"][j] + fw[j] * 0.4 for j in range(3)])
        cands.append([key["look"][j] + (key["pos"][j] - key["look"][j]) * 0.8 for j in range(3)])
        cands.append([key["look"][j] + (key["pos"][j] - key["look"][j]) * 0.62 for j in range(3)])
        if other_pos is not None:
            cands.append([(key["pos"][j] + other_pos[j]) * 0.5 for j in range(3)])
            cands.append([key["pos"][j] + perp[j] * 0.7 for j in range(3)])
            cands.append([key["pos"][j] - perp[j] * 0.7 for j in range(3)])
        for c in cands:
            c[1] = max(0.55, c[1])
            if _pos_ok(c, key["look"], fr):
                key["pos"] = [round(v, 3) for v in c]
                return True
        key["fov"] = round(min(64.0, float(key["fov"]) + 4.0), 2)
        return False

    def _fix_blocked(key, fr, ap, ah, other_pos):
        head = [ap[0], ap[1] + ah * 0.9, ap[2]]
        cands = []
        if other_pos is not None:
            cands.append(list(other_pos))
        rel = [key["pos"][j] - ap[j] for j in range(3)]
        dist_ap = math.sqrt(rel[0] * rel[0] + rel[2] * rel[2]) or 1.0
        for _ang in (25.0, -25.0, 50.0, -50.0):
            _a = math.radians(_ang)
            _ca, _sa = math.cos(_a), math.sin(_a)
            cands.append([ap[0] + rel[0] * _ca - rel[2] * _sa, key["pos"][1], ap[2] + rel[0] * _sa + rel[2] * _ca])
        cands.append([ap[j] + rel[j] * 0.75 for j in range(3)])
        dv = [ap[j] - key["pos"][j] for j in range(3)]
        dv[1] = 0.0
        n = math.hypot(dv[0], dv[2]) or 1.0
        dv = [dv[0] / n, 0.0, dv[2] / n]
        perp = [-dv[2], 0.0, dv[0]]
        step = max(0.45, 0.12 * dist_ap)
        cands.append([key["pos"][j] + dv[j] * 0.45 for j in range(3)])
        cands.append([key["pos"][j] + perp[j] * step for j in range(3)])
        cands.append([key["pos"][j] - perp[j] * step for j in range(3)])
        for c in cands:
            c[1] = max(0.55, c[1])
            if _pos_ok(c, key["look"], fr) and _los_clear(c, head):
                key["pos"] = [round(v, 3) for v in c]
                return True
        key["fov"] = round(min(64.0, float(key["fov"]) + 4.0), 2)
        return False

    def _sev_score(viol_list):
        """Gate-severity score: 3 per gate-real FAIL-class violation, 1 per margin-only flag.
        Snapshot selection must prefer gate-clean states over margin-noise-optimal ones."""
        _basis: dict[int, tuple] = {}

        def _basis_at(fr):
            if fr not in _basis:
                pos2, look2, fov2 = cam_at(fr)
                fw2 = [look2[j] - pos2[j] for j in range(3)]
                n2 = math.sqrt(sum(v * v for v in fw2)) or 1e-9
                fw2 = [v / n2 for v in fw2]
                rt2 = [-fw2[2], 0.0, fw2[0]]
                nr2 = math.hypot(rt2[0], rt2[2])
                rt2 = [1.0, 0.0, 0.0] if nr2 < 1e-6 else [rt2[0] / nr2, 0.0, rt2[2] / nr2]
                up2 = [rt2[1] * fw2[2] - rt2[2] * fw2[1], rt2[2] * fw2[0] - rt2[0] * fw2[2], rt2[0] * fw2[1] - rt2[1] * fw2[0]]
                th2 = math.tan(math.radians(max(8.0, fov2)) / 2.0) or 1e-9
                _basis[fr] = (pos2, fw2, rt2, up2, th2, th2 * max(0.1, aspect))
            return _basis[fr]

        def _prj(fr, q):
            pos2, fw2, rt2, up2, th2, tw2 = _basis_at(fr)
            d2 = [q[j] - pos2[j] for j in range(3)]
            z2 = sum(d2[j] * fw2[j] for j in range(3))
            if z2 <= 0.05:
                return None
            sx2 = sum(d2[j] * rt2[j] for j in range(3)) / z2 / tw2
            sy2 = sum(d2[j] * up2[j] for j in range(3)) / z2 / th2
            return (0.5 + sx2 / 2, 0.5 - sy2 / 2, z2)

        _score = 0
        for (fr, aid, kind, ap, ah, si, ek) in viol_list:
            if kind in ("solid", "blocked", "behind", "sign"):
                _score += 3
            elif kind == "top":
                _hp = _prj(fr, [ap[0], ap[1] + ah, ap[2]])
                _score += 3 if (_hp is None or _hp[1] < 0.0) else 1
            elif kind == "bottom":
                _nk = _prj(fr, [ap[0], ap[1] + ah - 0.5 * min(1.0, ah / 1.8), ap[2]])
                _score += 3 if (_nk is None or _nk[1] > 1.0) else 1
            elif kind == "side":
                _hp = _prj(fr, [ap[0], ap[1] + ah, ap[2]])
                if _hp is None:
                    _score += 3
                else:
                    _pos2, _fw2, _rt2, _up2, _th2, _tw2 = _basis_at(fr)
                    _hwh = 0.32 * min(1.0, ah / 1.8) / _hp[2] / _tw2 / 2
                    _hx0, _hx1 = _hp[0] - _hwh * 0.8, _hp[0] + _hwh * 0.8
                    _score += 3 if (_hx0 < -0.10 or _hx1 > 1.10 or _hx1 < 0.04 or _hx0 > 0.96) else 1
            else:
                _score += 1
        return _score

    stage: dict[int, int] = {}
    prev_count = None
    stall = 0
    step_scale = 1.0
    best_count = None
    best_keys = None
    best_round = -1
    last_count = None
    for _round in range(16):
        viol = violations()
        last_count = _sev_score(viol)
        if best_count is None or last_count < best_count:
            best_count = last_count
            best_keys = _copy.deepcopy(keys)
            best_round = _round
        if not viol:
            break
        if prev_count is not None and len(viol) >= prev_count:
            stall += 1
            step_scale = max(0.15, step_scale * 0.5)
            if stall >= 6:
                break
        else:
            stall = 0
        prev_count = len(viol)
        by_key: dict[int, list] = {}
        for (fr, aid, kind, ap, ah, si, ek) in viol:
            tgt = si if ek >= 0.35 else max(0, si - 1)
            by_key.setdefault((tgt, aid in subj_ids), []).append((fr, aid, kind, ap, ah, si, ek))
        for (ki, is_subj), items in by_key.items():
            key = keys[ki]
            kinds = {it[2] for it in items}
            fr0, aid0, _kind0, ap0, ah0, si0, _ek0 = items[0]
            if lock:
                # Locked tripod: rigid fixes across BOTH span endpoints (same delta) so the setup
                # stays locked while re-framing; single-key shifts barely move mid-span frames and
                # oscillate against the tilt/fov archetypes (sim HEAD_CUT/BEHIND leftovers).
                _ea = keys[si0] if 0 <= si0 < len(keys) else key
                _eb = keys[si0 - 1] if 0 <= si0 - 1 < len(keys) else key
                _pair = [_eb, _ea] if _eb is not _ea else [_ea]
                if "solid" in kinds:
                    _bef = list(_ea["pos"])
                    _fix_solid(_ea, fr0, _eb["pos"])
                    _d = [_ea["pos"][j] - _bef[j] for j in range(3)]
                    if _eb is not _ea:
                        _eb["pos"] = [round(_eb["pos"][j] + _d[j], 3) for j in range(3)]
                elif "behind" in kinds:
                    for _k in _pair:
                        _fw2 = [_k["look"][j] - _k["pos"][j] for j in range(3)]
                        _nn2 = math.sqrt(sum(v * v for v in _fw2)) or 1e-9
                        _fw2 = [v / _nn2 for v in _fw2]
                        _k["pos"] = [round(_k["pos"][j] - _fw2[j] * 0.7 * step_scale, 3) for j in range(3)]
                        _k["look"][0] = round(_k["look"][0] + (ap0[0] - _k["look"][0]) * 0.6 * step_scale, 3)
                        _k["look"][2] = round(_k["look"][2] + (ap0[2] - _k["look"][2]) * 0.6 * step_scale, 3)
                        _k["look"][1] = round(_k["look"][1] + (ap0[1] + ah0 * 0.55 - _k["look"][1]) * 0.5 * step_scale, 3)
                        _k["fov"] = round(min(64.0, float(_k["fov"]) + 4.0), 2)
                elif "top" in kinds:
                    _dy = (ap0[1] + ah0 * 0.88 - key["look"][1]) * 0.5 * step_scale
                    for _k in _pair:
                        _k["look"][1] = round(_k["look"][1] + _dy, 3)
                elif "bottom" in kinds:
                    _dy = (ap0[1] + ah0 * 0.35 - key["look"][1]) * 0.5 * step_scale
                    for _k in _pair:
                        _k["look"][1] = round(_k["look"][1] + _dy, 3)
                if "sign" in kinds:
                    _fn3 = next((fn for _t2, fn in (signs or []) if list(_t2) == list(ap0)), (0.0, 0.0, 1.0))
                    _vx3, _vz3 = _ea["pos"][0] - ap0[0], _ea["pos"][2] - ap0[2]
                    _vl3 = math.hypot(_vx3, _vz3)
                    _def3 = (0.05 * _vl3 - (_fn3[0] * _vx3 + _fn3[2] * _vz3)) + 0.35
                    _mv3 = min(1.2, max(0.15, _def3)) * step_scale
                    for _k in _pair:
                        _k["pos"][0] = round(_k["pos"][0] + _fn3[0] * _mv3, 3)
                        _k["pos"][2] = round(_k["pos"][2] + _fn3[2] * _mv3, 3)
                if "side" in kinds:  # side: pan the locked aim toward the actor + widen + pull back.
                    # (Independent of vertical/blocked so one kind never starves another in a mixed group.)
                    # Multi-actor frames: panning is zero-sum (partner exits the other edge),
                    # so widen/pull back cooperatively; solo subjects get a stronger pan.
                    _multi = len([a for a in subj_ids if a in winfo]) >= 2
                    _pan = 0.15 if _multi else 0.35
                    for _k in _pair:
                        _fw3 = [_k["look"][j] - _k["pos"][j] for j in range(3)]
                        _nn3 = math.sqrt(sum(v * v for v in _fw3)) or 1e-9
                        _fw3 = [v / _nn3 for v in _fw3]
                        _k["pos"] = [round(_k["pos"][j] - _fw3[j] * 0.45 * step_scale, 3) for j in range(3)]
                        _k["look"][0] = round(_k["look"][0] + (ap0[0] - _k["look"][0]) * _pan * step_scale, 3)
                        _k["look"][2] = round(_k["look"][2] + (ap0[2] - _k["look"][2]) * _pan * step_scale, 3)
                        _k["fov"] = round(min(64.0, float(_k["fov"]) + 4.0), 2)
                if "blocked" in kinds:
                    _bef = list(_ea["pos"])
                    _fix_blocked(_ea, fr0, ap0, ah0, _eb["pos"])
                    _d = [_ea["pos"][j] - _bef[j] for j in range(3)]
                    if _eb is not _ea:
                        _eb["pos"] = [round(_eb["pos"][j] + _d[j], 3) for j in range(3)]
                continue
            if "solid" in kinds:
                _other_s = None
                if ki >= 1 and ki == si0:
                    _other_s = keys[ki - 1]["pos"]
                elif ki + 1 < len(keys):
                    _other_s = keys[ki + 1]["pos"]
                _fix_solid(key, fr0, _other_s)
                continue
            if "blocked" in kinds:
                _other = None
                if ki >= 1 and ki == si0:
                    _other = keys[ki - 1]["pos"]
                elif ki + 1 < len(keys):
                    _other = keys[ki + 1]["pos"]
                _fix_blocked(key, fr0, ap0, ah0, _other)
                continue
            if "sign" in kinds:
                _fn4 = next((fn for _t2, fn in (signs or []) if list(_t2) == list(ap0)), (0.0, 0.0, 1.0))
                _vx4, _vz4 = key["pos"][0] - ap0[0], key["pos"][2] - ap0[2]
                _vl4 = math.hypot(_vx4, _vz4)
                _def4 = (0.05 * _vl4 - (_fn4[0] * _vx4 + _fn4[2] * _vz4)) + 0.35
                _mv4 = min(1.2, max(0.15, _def4)) * step_scale
                key["pos"][0] = round(key["pos"][0] + _fn4[0] * _mv4, 3)
                key["pos"][2] = round(key["pos"][2] + _fn4[2] * _mv4, 3)
                continue
            st = stage.get((ki, is_subj), 0)
            if not is_subj and "behind" not in kinds:
                # Bystander clipping: grow the frame / pull back from the aim point; keep aim on the subject.
                if st == 0 and ("top" in kinds or "bottom" in kinds):
                    # Vertical clip: aim shift toward the bystander fixes what fov/pull-back cannot.
                    _vb = [it for it in items if it[2] == "bottom"] or [it for it in items if it[2] == "top"]
                    _vf = 0.40 if _vb[0][2] == "bottom" else 0.78
                    _ty2 = sum(it[3][1] + it[4] * _vf for it in _vb) / len(_vb)
                    key["look"][1] = round(key["look"][1] + (_ty2 - key["look"][1]) * 0.5 * step_scale, 3)
                    stage[(ki, is_subj)] = 1
                elif st == 0:
                    key["fov"] = round(min(64.0, float(key["fov"]) + 5.0), 2)
                    stage[(ki, is_subj)] = 1
                elif st == 1:
                    cand = [key["look"][j] + (key["pos"][j] - key["look"][j]) * 1.22 for j in range(3)]
                    cand[1] = max(0.55, cand[1])
                    if _pos_ok(cand, key["look"], fr0):
                        key["pos"] = [round(v, 3) for v in cand]
                    else:
                        key["fov"] = round(min(64.0, float(key["fov"]) + 4.0), 2)
                    stage[(ki, is_subj)] = 2
                else:
                    cand = [key["look"][j] + (key["pos"][j] - key["look"][j]) * 1.15 for j in range(3)]
                    cand[1] = max(0.55, cand[1])
                    if _pos_ok(cand, key["look"], fr0):
                        key["pos"] = [round(v, 3) for v in cand]
                    elif float(key["fov"]) < 64.0:
                        key["fov"] = round(min(64.0, float(key["fov"]) + 4.0), 2)
                continue
            if st == 0:
                _tops = [it for it in items if it[2] == "top"]
                _bots = [it for it in items if it[2] == "bottom"]
                _sides = [it for it in items if it[2] in ("side", "behind")]
                if _tops:
                    _ty = sum(it[3][1] + it[4] * 0.78 for it in _tops) / len(_tops)
                    key["look"][1] = round(key["look"][1] + (_ty - key["look"][1]) * 0.45 * step_scale, 3)
                elif _bots:
                    _ty = sum(it[3][1] + it[4] * 0.40 for it in _bots) / len(_bots)
                    key["look"][1] = round(key["look"][1] + (_ty - key["look"][1]) * 0.45 * step_scale, 3)
                if _tops or _bots:
                    _src = _tops or _bots
                    _tx = sum(it[3][0] for it in _src) / len(_src)
                    _tz = sum(it[3][2] for it in _src) / len(_src)
                    key["look"][0] = round(key["look"][0] + (_tx - key["look"][0]) * 0.12 * step_scale, 3)
                    key["look"][2] = round(key["look"][2] + (_tz - key["look"][2]) * 0.12 * step_scale, 3)
                if _sides:
                    _tx = sum(it[3][0] for it in _sides) / len(_sides)
                    _ty = sum(it[3][1] + it[4] * 0.60 for it in _sides) / len(_sides)
                    _tz = sum(it[3][2] for it in _sides) / len(_sides)
                    key["look"][0] = round(key["look"][0] + (_tx - key["look"][0]) * 0.35 * step_scale, 3)
                    key["look"][2] = round(key["look"][2] + (_tz - key["look"][2]) * 0.35 * step_scale, 3)
                    if not (_tops or _bots):
                        key["look"][1] = round(key["look"][1] + (_ty - key["look"][1]) * 0.35 * step_scale, 3)
                stage[(ki, is_subj)] = 1
            elif st == 1:
                key["fov"] = round(min(64.0, float(key["fov"]) + 5.0), 2)
                stage[(ki, is_subj)] = 2
            elif st == 2:
                cand = [key["look"][j] + (key["pos"][j] - key["look"][j]) * 1.25 for j in range(3)]
                cand[1] = max(0.55, cand[1])
                mid = [(key["pos"][j] + cand[j]) * 0.5 for j in range(3)]
                if _pos_ok(cand, key["look"], fr0) and _pos_ok(mid, key["look"], fr0):
                    key["pos"] = [round(v, 3) for v in cand]
                else:
                    key["fov"] = round(min(64.0, float(key["fov"]) + 4.0), 2)
                stage[(ki, is_subj)] = 3
            else:
                if float(key["fov"]) < 64.0:
                    key["fov"] = round(min(64.0, float(key["fov"]) + 4.0), 2)
                _tops = [it for it in items if it[2] == "top"]
                _bots = [it for it in items if it[2] == "bottom"]
                _sides = [it for it in items if it[2] in ("side", "behind")]
                if _tops:
                    _ty = sum(it[3][1] + it[4] * 0.85 for it in _tops) / len(_tops)
                    key["look"][1] = round(key["look"][1] + (_ty - key["look"][1]) * 0.6 * step_scale, 3)
                elif _bots:
                    _ty = sum(it[3][1] + it[4] * 0.35 for it in _bots) / len(_bots)
                    key["look"][1] = round(key["look"][1] + (_ty - key["look"][1]) * 0.6 * step_scale, 3)
                if _sides:
                    _tx = sum(it[3][0] for it in _sides) / len(_sides)
                    _ty = sum(it[3][1] + it[4] * 0.60 for it in _sides) / len(_sides)
                    _tz = sum(it[3][2] for it in _sides) / len(_sides)
                    key["look"][0] = round(key["look"][0] + (_tx - key["look"][0]) * 0.4 * step_scale, 3)
                    key["look"][2] = round(key["look"][2] + (_tz - key["look"][2]) * 0.4 * step_scale, 3)
                    if not (_tops or _bots):
                        key["look"][1] = round(key["look"][1] + (_ty - key["look"][1]) * 0.4 * step_scale, 3)
                if float(key["fov"]) >= 64.0:
                    cand = [key["look"][j] + (key["pos"][j] - key["look"][j]) * 1.18 for j in range(3)]
                    cand[1] = max(0.55, cand[1])
                    if _pos_ok(cand, key["look"], fr0):
                        key["pos"] = [round(v, 3) for v in cand]
    if best_keys is not None and best_round >= 2 and last_count is not None and best_count is not None and best_count < last_count:
        return best_keys
    return keys


def _solve_pose(
    part: dict,
    def_subj: Any,
    figs: dict,
    winfo: dict[str, list[list[float]]],
    cast_h: dict[str, float],
    solids: set[tuple[int, int, int]],
    lights: set[tuple[int, int, int]],
    u: float,
    aspect: float,
    az_override: float | None = None,
    el_override: float | None = None,
    fov_override: float | None = None,
    check_us: list[float] | None = None,
    gaze_info: tuple[str | None, list[float] | None, tuple[float, float, float] | None] | None = None,
    dur: int = 72,
    pinfo: dict | None = None,
    signs: list | None = None,
) -> tuple[list[float], list[float], float]:
    stype = str(part.get("shot") or "medium")
    subj = part.get("subject", def_subj)
    pt, sh, span, syaw, is_pt, subj_ids = _resolve_subj(subj, figs, winfo, cast_h, u, aspect, dur)
    fov = float(fov_override if fov_override is not None else (part.get("fov") or DEF_FOV.get(stype, 46.0)))
    az = float(az_override if az_override is not None else (part.get("azimuth") if isinstance(part.get("azimuth"), (int, float)) else 0.0))
    el = float(el_override if el_override is not None else (part.get("elevation") if isinstance(part.get("elevation"), (int, float)) else DEF_EL.get(stype, 6.0)))
    g_kind, g_pt, g_norm = gaze_info if gaze_info else (None, None, None)
    allow_td = bool(part.get("allow_top_down"))
    if g_kind == "sky" and not allow_td and (stype in _TOP_DOWN_SHOTS or el > 14.0):
        # Never trap a sky/lookUp shot in a top-down angle; drop low to tilt up along the actor's gaze!
        el = min(el, -8.0) if el_override is None else el
    href = min(2.15, max(0.9, sh))
    dist = SHOT_DIST.get(stype, 1.95) * href * (1.0 + min(4.5, span) * 0.22)
    if span > 0:
        hfov = 2.0 * math.atan(math.tan(math.radians(fov) * 0.5) * aspect)
        dist = min(30.0, max(dist, (span * 0.68) / max(0.08, math.tan(hfov * 0.5))))
    look_y = pt[1] + (sh * 0.48 if is_pt else (sh * 0.78 if ("closeup" in stype or stype == "ecu_eye") else sh * 0.56))
    look = [round(pt[0], 3), round(look_y, 3), round(pt[2], 3)]
    if g_kind == "sky" and g_pt is not None:
        # Tilt camera aim upward to reveal what the actor sees in the sky (Earth-2 / birds / clouds)
        look = [round(pt[0] * 0.55 + g_pt[0] * 0.45, 3), round(max(look_y, pt[1] * 0.35 + g_pt[1] * 0.65), 3), round(pt[2] * 0.55 + g_pt[2] * 0.45, 3)]
        look_y = look[1]
    elif g_kind in ("prop", "low_prop") and g_pt is not None:
        blend_t = 0.45 if g_kind == "prop" else 0.40
        look = [round(pt[0] * (1.0 - blend_t) + g_pt[0] * blend_t, 3), round(look_y * (1.0 - blend_t) + g_pt[1] * blend_t, 3), round(pt[2] * (1.0 - blend_t) + g_pt[2] * blend_t, 3)]
        look_y = look[1]
        if g_kind == "low_prop" and el_override is None:
            el = min(el, 12.0)
    if not is_pt and look_y < pt[1] + sh * 0.50:
        # Gaze blends must never drag the aim to knee height: the head leaves the frame.
        look_y = pt[1] + sh * 0.50
        look[1] = round(look_y, 3)
    # Dense u-grid: CI retimes shots from real TTS, so a key's effective u shifts vs the
    # estimate-time u used here. Verify clearance at every walk phase, not just nominal u.
    sample_us = sorted(set([round(i / 10.0, 2) for i in range(11)] + ([u] if check_us else []) + (list(check_us) if check_us else [])))
    actor_pts_list = [{aid: (_eval_u(pts, su, dur), cast_h.get(aid, 1.8)) for aid, pts in winfo.items()} for su in sample_us]
    # Preflight clearance uses a segment-index phantom actor model; satisfy BOTH models.
    phantom_list = [{aid: (_eval_phantom(ppts, su), cast_h.get(aid, 1.8)) for aid, ppts in pinfo.items() if ppts} for su in sample_us] if pinfo else []

    def _clear_all(pos: list[float]) -> bool:
        if g_norm is not None and g_pt is not None:
            # Stay on the readable front side of a TV/news BlockText plane!
            if (pos[0] - g_pt[0]) * g_norm[0] + (pos[2] - g_pt[2]) * g_norm[2] <= 0.25:
                return False
        if signs:
            # BlockText sign must face the lens (common_sense BACKWARDS_OR_FLOATING_CHAIR_TEXT
            # judges the MID cam key; CI retime re-bakes can flip it behind the sign plane).
            for _tat, _fn in signs:
                _vx, _vz = pos[0] - _tat[0], pos[2] - _tat[2]
                _vl = math.hypot(_vx, _vz)
                if _vl > 0.3 and (_fn[0] * _vx + _fn[2] * _vz) / _vl < 0.05:
                    return False
        return all(_clear_pt(pos, look, solids, lights, ap_map, subj_ids) for ap_map in actor_pts_list) and all(_clear_pt(pos, look, solids, lights, ap_map, subj_ids) for ap_map in phantom_list)

    def _cand(az_d: float, el_d: float, sc: float) -> list[float]:
        th = syaw + math.radians(az_d)
        elr = math.radians(el_d)
        dd = dist * sc
        return [
            round(pt[0] + math.cos(elr) * math.sin(th) * dd, 3),
            round(max(0.55, (pt[1] + sh * 0.56 if g_kind == "sky" else look_y) + math.sin(elr) * dd), 3),
            round(pt[2] + math.cos(elr) * math.cos(th) * dd, 3),
        ]

    best = _cand(az, el, 1.0)
    if g_kind == "prop" and g_norm is not None and g_pt is not None and az_override is None:
        # Prefer an over-the-shoulder / 3/4 reverse position in front of the TV/text screen (never forcing actor to face cam)
        for da in (142.0, -142.0, 128.0, -128.0, 42.0, -42.0, 0.0):
            cand = _cand(da, max(4.0, min(18.0, el)), 1.08)
            if _clear_all(cand):
                best = cand
                break
    if not _clear_all(best):
        found = False
        # Search front/3/4 angles first across elevation & distance so actors never turn their backs to the lens
        for de in (0.0, 10.0, 22.0, 32.0):
            for sc in (1.0, 0.85, 1.18, 1.38):
                for da in (0.0, 24.0, -24.0, 44.0, -44.0, 62.0, -62.0):
                    cand = _cand(az + da, min(42.0, el + de), sc)
                    if _clear_all(cand):
                        best = cand
                        found = True
                        break
                if found:
                    break
            if found:
                break
        if not found:
            for sc in (1.0, 1.25, 1.6):
                for da in (90.0, -90.0, 120.0, -120.0, 150.0, -150.0, 180.0):
                    cand = _cand(az + da, min(44.0, el + 14.0), sc)
                    if _clear_all(cand):
                        best = cand
                        found = True
                        break
                if found:
                    break
    # Gate-exact framing validation: subject head/neck must stay in frame across the
    # local window around this key (the mcq gate samples every interpolated frame).
    if subj_ids:
        def _violations(p_pos, p_look, p_fov):
            fw = [p_look[k] - p_pos[k] for k in range(3)]
            nn2 = math.sqrt(sum(v * v for v in fw)) or 1e-9
            fw = [v / nn2 for v in fw]
            rt = [-fw[2], 0.0, fw[0]]
            nr = math.hypot(rt[0], rt[2])
            rt = [1.0, 0.0, 0.0] if nr < 1e-6 else [rt[0] / nr, 0.0, rt[2] / nr]
            up = [rt[1] * fw[2] - rt[2] * fw[1], rt[2] * fw[0] - rt[0] * fw[2], rt[0] * fw[1] - rt[1] * fw[0]]
            th = math.tan(math.radians(max(8.0, p_fov)) / 2.0) or 1e-9
            tw = th * max(0.1, aspect)
            def _proj(q):
                d = [q[k] - p_pos[k] for k in range(3)]
                z = sum(d[k] * fw[k] for k in range(3))
                if z <= 0.05:
                    return None
                sx = sum(d[k] * rt[k] for k in range(3)) / z / tw
                sy = sum(d[k] * up[k] for k in range(3)) / z / th
                return (0.5 + sx / 2, 0.5 - sy / 2, z)
            f_lo = max(0, int((u - 0.25) * (dur - 1)))
            f_hi = min(dur - 1, int((u + 0.25) * (dur - 1)) + 1)
            step = max(1, (f_hi - f_lo) // 16) if f_hi > f_lo else 1
            bad = 0
            for fr in range(f_lo, f_hi + 1, step):
                uu = fr / max(1.0, dur - 1)
                for aid in subj_ids:
                    if aid not in winfo:
                        continue
                    ap = _eval_u(winfo[aid], uu, dur)
                    ah = cast_h.get(aid, 1.8)
                    hp = _proj([ap[0], ap[1] + ah, ap[2]])
                    nk = _proj([ap[0], ap[1] + ah - 0.5 * min(1.0, ah / 1.8), ap[2]])
                    if hp is None or nk is None:
                        bad += 1
                        continue
                    hwh = 0.32 * min(1.0, ah / 1.8) / hp[2] / tw / 2
                    if hp[1] < 0.02 or nk[1] > 0.98 or (hp[0] - hwh * 0.8) < 0.01 or (hp[0] + hwh * 0.8) > 0.99:
                        bad += 1
            return bad
        _pre_best, _pre_look = list(best), list(look)
        _bad = _violations(best, look, fov)
        _tries = 0
        while _bad > 0 and _tries < 9:
            _tries += 1
            if _tries % 3 == 1:
                look = [look[0], round(look[1] + (pt[1] + sh * 0.78 - look[1]) * 0.4, 3), look[2]]
            elif _tries % 3 == 2:
                fov = min(64.0, fov + 5.0)
            else:
                cand = [pt[k] + (best[k] - pt[k]) * 1.22 for k in range(3)]
                cand[1] = max(0.55, cand[1])
                if _clear_all(cand):
                    best = [round(v, 3) for v in cand]
                else:
                    fov = min(64.0, fov + 5.0)
            _bad = _violations(best, look, fov)
        if not _clear_all(best):
            best, look = _pre_best, _pre_look
    if aspect > 1.0:
        # Landscape (simulation) rear-camera guard, mirroring common_sense.check_shot_rear_cam:
        # never emit a pose staring at the back of every subject actor (all dots < -0.35).
        # Portrait (ITT) rear/OTS presets are intentional and exempt.
        def _rear_dots(cpos):
            _ids = [a for a in subj_ids if a in winfo] or list(winfo.keys())
            _ds = []
            for _aid in _ids:
                # Preflight judges cam[0] against walk-END positions — mirror that.
                _ap = winfo[_aid][-1][1]
                _fac = math.radians(_yaw_deg(figs.get(_aid) or {}, winfo[_aid]))
                _vx, _vz = cpos[0] - _ap[0], cpos[2] - _ap[2]
                _vl = math.hypot(_vx, _vz)
                if _vl < 0.8:
                    continue
                _ds.append((-math.sin(_fac) * _vx + math.cos(_fac) * _vz) / _vl)
            return _ds
        _bd = _rear_dots(best)
        if _bd and all(_d < -0.30 for _d in _bd):
            _best_alt, _best_alt_score = None, -9.9
            for _da in (180.0, 140.0, -140.0, 90.0, -90.0, 62.0, -62.0, 24.0, -24.0):
                for _de in (0.0, 14.0, 26.0):
                    for _sc in (1.0, 0.85, 1.18, 0.72):
                        _cand2 = _cand(az + _da, min(44.0, el + _de), _sc)
                        if not _clear_all(_cand2):
                            continue
                        _cd = _rear_dots(_cand2)
                        if not _cd:
                            continue
                        if not all(_d < -0.30 for _d in _cd):
                            _best_alt, _best_alt_score = _cand2, 9.9
                            break
                        _sc2 = min(_cd)
                        if _sc2 > _best_alt_score:
                            _best_alt, _best_alt_score = _cand2, _sc2
                    if _best_alt_score > 9.0:
                        break
                if _best_alt_score > 9.0:
                    break
            if _best_alt is not None:
                best = _best_alt
    return best, look, round(fov, 2)


def bake_raw_cams(proj_dir: Path, *, force: bool = False) -> int:
    """Populate sightline-checked `raw.cam` for every shot missing explicit camera keys."""
    ak_path = proj_dir / "anim" / "autokey.json"
    if not ak_path.is_file():
        return 0
    ak = json.loads(ak_path.read_text(encoding="utf-8"))
    shots = ak.get("shots") or {}
    if not shots:
        return 0
    pj_path = proj_dir / "anim" / "project.json"
    pj = json.loads(pj_path.read_text(encoding="utf-8")) if pj_path.is_file() else {}
    w = float(ak.get("width") or pj.get("width") or 1080.0)
    h = float(ak.get("height") or pj.get("height") or 1920.0)
    aspect = w / max(1.0, h)
    cast = ak.get("cast") or {}
    # Gate heights come from the mob-kind table (meta heights: villager/witch/... = 1.95),
    # NOT autokey cast "h" (sim cast omits it) — mirror the gate or the repair mirror
    # under-reads head height by 0.15 m and misses top clips (sim shots 02/03).
    _tall_mobs = {"villager", "zombie_villager", "witch", "pillager", "vindicator", "evoker"}
    cast_h = {}
    for cid, cv in cast.items():
        _cv = cv or {}
        _h = float(_cv.get("h") or (1.95 if str(_cv.get("mob") or "") in _tall_mobs else 1.8))
        cast_h[cid] = _h * 0.5 if _cv.get("baby") else _h
    sets_dir = proj_dir / "sets"
    grid_cache: dict[str, tuple[set[tuple[int, int, int]], set[tuple[int, int, int]]]] = {}

    durs: dict[str, int] = {}
    sj_path = proj_dir / "anim" / "shots.json"
    if sj_path.is_file():
        for sr in (json.loads(sj_path.read_text(encoding="utf-8")).get("shots") or []):
            if isinstance(sr, dict) and sr.get("id") is not None:
                durs[str(sr["id"])] = max(12, int(sr.get("b", 71)) - int(sr.get("a", 0)) + 1)

    prev_pos: dict[str, list[float]] = {}
    baked = 0
    _valid_eases = {"linear", "inOut", "cubicOut", "expoOut", "backOut", "expoIn"}
    _ease_alias = {"sineInOut": "inOut", "easeInOut": "inOut", "in": "inOut", "out": "cubicOut"}

    def _norm_ease(val: Any, fallback: str = "cubicOut") -> str:
        s = str(val or "").strip()
        if s in _valid_eases:
            return s
        return _ease_alias.get(s, fallback)

    def _shot_key(sid_v: Any) -> tuple[int, str]:
        import re as _re
        m = _re.fullmatch(r"(\d+)([A-Za-z_]*)", str(sid_v).strip())
        return (int(m.group(1)), m.group(2) or "") if m else (10**9, str(sid_v))

    for sid in sorted(shots.keys(), key=_shot_key):
        sp = shots[sid]
        if not isinstance(sp, dict):
            continue
        raw = sp.setdefault("raw", {})
        figs = sp.get("figs") or {}
        dur = durs.get(str(sid), int(raw.get("dur") or 72))
        set_id = str(sp.get("set") or "")
        solids, lights = _load_set_grids(sets_dir, set_id, grid_cache) if set_id else (set(), set())
        winfo = {aid: _walk_pts(fs, prev_pos, aid, dur, cells=solids or None) for aid, fs in figs.items() if isinstance(fs, dict) and not fs.get("hidden")}
        winfo = {k: v for k, v in winfo.items() if v}
        pinfo = {aid: _phantom_pts(fs, prev_pos, aid) for aid, fs in figs.items() if isinstance(fs, dict) and not fs.get("hidden")}

        if (force or not raw.get("cam")) and winfo:
            _signs = []
            for _tx in (raw.get("texts") or []):
                if isinstance(_tx, dict) and _is_v3(_tx.get("at")):
                    _fn2 = _FACE_NORMALS.get(str(_tx.get("face") or "+z"))
                    if _fn2:
                        _signs.append(([float(_tx["at"][0]), float(_tx["at"][1]), float(_tx["at"][2])], _fn2))
            cam = sp.get("cam") or {}
            def_subj = cam.get("subject")
            sub_list = cam.get("shots") if isinstance(cam.get("shots"), list) and cam.get("shots") else [cam]
            all_subj: set[str] = set()
            shot_idx = sum(ord(ch) for ch in str(sid)) + (int(sid) * 7 if str(sid).isdigit() else 0)
            keys: list[dict] = []
            for pi, part in enumerate(sub_list):
                if not isinstance(part, dict):
                    continue
                st_r = part.get("start", 0)
                en_r = part.get("end", dur - 1)
                f0 = int(st_r) if isinstance(st_r, (int, float)) else (dur // 2 if st_r == "mid" else (dur - 1 if st_r == "end" else 0))
                f1 = int(en_r) if isinstance(en_r, (int, float)) else (dur // 2 if en_r == "mid" else (dur - 1 if en_r == "end" else dur - 1))
                f0 = max(0, min(dur - 2, f0))
                f1 = max(f0 + 1, min(dur - 1, f1))
                mv = str(part.get("move") or "")
                explicit_static = (mv == "hold") and bool(part.get("static_cam"))
                is_cut = pi > 0 and (mv in ("cut", "whip", "snap_zoom", "") or explicit_static or bool(part.get("lock_pos")))
                has_explicit_end = any(isinstance(part.get(kk), (int, float)) for kk in ("azimuthTo", "elevationTo", "fovTo"))
                u0 = f0 / max(1.0, dur - 1)
                u1 = f1 / max(1.0, dur - 1)
                # Sample across [f0, f1] so camera never gets walked into by a moving actor mid-shot!
                span_f = max(1, f1 - f0)
                n_chk = max(2, min(8, span_f // 10 + 1))
                check_us = [u0 + (u1 - u0) * (ci / n_chk) for ci in range(n_chk + 1)]
                az0 = float(part.get("azimuth") if isinstance(part.get("azimuth"), (int, float)) else 0.0)
                el0 = float(part.get("elevation") if isinstance(part.get("elevation"), (int, float)) else DEF_EL.get(str(part.get("shot") or "medium"), 6.0))
                fov0_spec = float(part.get("fov") or DEF_FOV.get(str(part.get("shot") or "medium"), 46.0))
                _, _, _, _, _, subj_ids0 = _resolve_subj(part.get("subject", def_subj), figs, winfo, cast_h, u0, aspect, dur)
                all_subj |= subj_ids0
                gaze0 = _detect_gaze_target(sp, figs, winfo, cast, cast_h, u0, dur, subj_ids0)
                gaze1 = _detect_gaze_target(sp, figs, winfo, cast, cast_h, u1, dur, subj_ids0)
                g_active = gaze1 if gaze1[0] else gaze0
                _travel = 0.0
                for _aid in subj_ids0:
                    if _aid in winfo:
                        _travel = max(_travel, math.dist(_eval_u(winfo[_aid], u0, dur), _eval_u(winfo[_aid], u1, dur)))

                def _alive_end(p_start: list[float], l_start: list[float], fv_start: float, arch: int, uf_end: float, travel: float = 0.0) -> tuple[list[float], list[float], float, str]:
                    """Synthesize a verified living end-pose across 6 rotating camera archetypes (zero dead [p0, p0] holds!)."""
                    side = 1.0 if ((shot_idx + pi) % 2 == 0) else -1.0
                    # Gaze-driven override: sky gaze keeps low angle tilted UP along gaze; prop/TV gaze pushes cleanly onto screen!
                    if g_active[0] == "sky":
                        az_e, el_e, fv_e, es = az0 + side * 8.0, max(-18.0, min(0.0, el0 - 4.0)), max(38.0, fv_start - 3.5), "cubicOut"
                    elif g_active[0] == "prop" and g_active[2] is not None:
                        az_e, el_e, fv_e, es = az0 + side * 6.0, max(2.0, min(14.0, el0)), max(34.0, fv_start - 6.5), "cubicOut"
                    elif g_active[0] == "low_prop":
                        az_e, el_e, fv_e, es = az0 + side * 8.0, max(-4.0, min(12.0, el0 - 4.0)), max(36.0, fv_start - 5.5), "cubicOut"
                    # Archetypes: 0=push_in, 1=pull_back, 2=tilt_drop, 3=diag_drift, 4=tilt_up, 5=arc_push
                    elif arch == 0:
                        az_e, el_e, fv_e, es = az0 + side * 6.0, max(-6.0, el0 - 2.0), max(34.0, fv_start - 8.5), "cubicOut"
                    elif arch == 1:
                        az_e, el_e, fv_e, es = az0 - side * 8.0, min(28.0, el0 + 5.0), min(60.0, fv_start + 8.0), "cubicOut"
                    elif arch == 2:
                        az_e, el_e, fv_e, es = az0 + side * 10.0, max(-4.0, el0 - 12.0), max(36.0, fv_start - 4.0), "cubicOut"
                    elif arch == 3:
                        az_e, el_e, fv_e, es = az0 + side * 20.0, max(-2.0, el0 - 4.0), max(36.0, fv_start - 5.0), "inOut"
                    elif arch == 4:
                        az_e, el_e, fv_e, es = az0 - side * 10.0, min(26.0, el0 + 12.0), max(38.0, fv_start - 3.5), "cubicOut"
                    else:
                        az_e, el_e, fv_e, es = az0 + side * 14.0, min(22.0, el0 + 4.0), max(34.0, fv_start - 7.5), "cubicOut"
                    p_try, l_try, fv_try = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, uf_end, aspect, az_e, el_e, fv_e, check_us=[uf_end], gaze_info=g_active, dur=dur, pinfo=pinfo, signs=_signs)
                    if math.dist(p_try, p_start) > 2.0 + 1.3 * travel or math.dist(l_try, l_start) > 2.0 + 1.3 * travel:
                        pass  # far swing: fall through to the optical fallback below
                    elif math.dist(p_try, p_start) >= 0.14 or abs(fv_try - fv_start) >= 2.0:
                        return p_try, l_try, fv_try, es
                    # Optical push/pull fallback along the exact same verified sightline (never clips blocks!)
                    fv_opt = round(max(32.0, fv_start - 7.5) if arch % 2 == 0 else min(62.0, fv_start + 7.5), 2)
                    if abs(fv_opt - fv_start) < 2.5:
                        fv_opt = round(min(62.0, fv_start + 7.5) if arch % 2 == 0 else max(32.0, fv_start - 7.5), 2)
                    return p_start, l_start, fv_opt, "cubicOut"

                if mv == "snap_zoom":
                    f_snap = min(f1, f0 + 9)
                    u_snap = f_snap / max(1.0, dur - 1)
                    snap_us = [u0, (u0 + u_snap) * 0.5, u_snap, u1]
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=snap_us, gaze_info=gaze0, dur=dur, pinfo=pinfo, signs=_signs)
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo") if isinstance(part.get("fovTo"), (int, float)) else max(32.0, fov0 - 10.0)
                    same_axis = (az1 is None or abs(float(az1) - az0) < 1.0) and (el1 is None or abs(float(el1) - el0) < 1.0)
                    if same_axis:
                        # Pure optical punch-in along the exact same verified sightline (never swings 48 deg mid-snap!)
                        p1, l1, fv1 = p0, l0, round(float(fov1), 2)
                    else:
                        p1, l1, fv1 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u_snap, aspect, az1, el1, fov1, check_us=[u_snap, u1], gaze_info=g_active, dur=dur, pinfo=pinfo, signs=_signs)
                    # Both direction.ts (`EASE[keys[i].ease]`) and tester.html (`ease[b.ease]`) apply easing on the ARRIVAL key!
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    keys.append({"f": f_snap, "pos": p1, "look": l1, "fov": fv1, "ease": "expoOut"})
                    if f1 > f_snap:
                        # Gentle living follow-through instead of a dead freeze after frame 9!
                        fv_tail = round(max(30.0, fv1 - 3.5), 2)
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv_tail, "ease": "linear"})
                elif mv == "whip":
                    # Crisp whip transition completes inside <=9f with expoOut arrival easing, then continues living push-in!
                    f_whip = min(f1, f0 + 9)
                    u_whip = f_whip / max(1.0, dur - 1)
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo")
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, gaze_info=gaze0, dur=dur, pinfo=pinfo, signs=_signs)
                    p1, l1, fv1 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u_whip, aspect, az1, el1, fov1, check_us=[u_whip, u1], gaze_info=g_active, dur=dur, pinfo=pinfo, signs=_signs)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    keys.append({"f": f_whip, "pos": p1, "look": l1, "fov": fv1, "ease": "expoOut"})
                    if f1 > f_whip:
                        fv_tail = round(max(32.0, fv1 - 3.0), 2)
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv_tail, "ease": "linear"})
                elif explicit_static:
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=check_us, gaze_info=gaze0, dur=dur, pinfo=pinfo, signs=_signs)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    if f1 > f0:
                        keys.append({"f": f1, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"})
                elif not has_explicit_end:
                    # Rotate 6 distinct living camera archetypes — NEVER emit dead identical [p0, p0] keys!
                    # (Owner: "remove slow pan repetitiveness = use other camera techniques & make it move!")
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=[u0], gaze_info=gaze0, dur=dur, pinfo=pinfo, signs=_signs)
                    arch = (shot_idx + pi * 2) % 6
                    p1, l1, fv1, ease = _alive_end(p0, l0, fov0, arch, u1, _travel)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    if f1 > f0:
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv1, "ease": ease})
                else:
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, gaze_info=gaze0, dur=dur, pinfo=pinfo, signs=_signs)
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo")
                    p1, l1, fv1 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u1, aspect, az1, el1, fov1, gaze_info=g_active, dur=dur, pinfo=pinfo, signs=_signs)
                    ease = _norm_ease(part.get("ease"), "cubicOut")
                    if part.get("lock_pos"):
                        # Locked tripod (simulation grammar): position/look held, optical FOV + tilt-look carry the move.
                        p1, l1, fv1 = list(p0), list(l0), fv1
                        if mv == "tilt_up":
                            l1[1] = l0[1] + 0.9
                        elif mv == "tilt_down":
                            l1[1] = l0[1] - 0.5
                    elif math.dist(p1, p0) < 0.08 and abs(fv1 - fov0) < 1.5:
                        p1, l1, fv1, ease = _alive_end(p0, l0, fov0, (shot_idx + pi) % 6, u1, _travel)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    if f1 > f0:
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv1, "ease": ease})
            if keys:
                # Safety net: a >2.5 m pose jump over <=2 frames is a part-boundary teleport -> cut, not a fly-through.
                # (Long moves legitimately travel metres across their span; only same-frame jumps are teleports.)
                for _i in range(1, len(keys)):
                    if not keys[_i].get("cut") and (keys[_i]["f"] - keys[_i - 1]["f"] <= 2) and (math.dist(keys[_i]["pos"], keys[_i - 1]["pos"]) > 2.5 or math.dist(keys[_i]["look"], keys[_i - 1]["look"]) > 2.5):
                        keys[_i]["cut"] = True
                # Deduplicate identical frame entries while preserving cut flags,
                # and insert a hold key at f-1 before every internal cut so neither Remotion nor Tester drifts across cuts.
                dedup: list[dict] = []
                for k in keys:
                    if k.get("cut") and dedup:
                        if dedup[-1]["f"] == k["f"] and not dedup[-1].get("cut") and k["f"] > 0:
                            dedup[-1]["f"] = k["f"] - 1
                        elif dedup[-1]["f"] < k["f"] - 1:
                            prev = dedup[-1]
                            dedup.append({
                                "f": k["f"] - 1,
                                "pos": list(prev["pos"]),
                                "look": list(prev["look"]),
                                "fov": prev["fov"],
                                "ease": "linear",
                            })
                    if dedup and dedup[-1]["f"] == k["f"] and not k.get("cut"):
                        dedup[-1] = k
                    else:
                        dedup.append(k)
                try:
                    _lock_shot = any(isinstance(_pp, dict) and _pp.get("lock_pos") for _pp in sub_list)
                    _strict_ids = set(all_subj)
                    for _t in ((sp.get("raw") or {}).get("tags") or []):
                        if isinstance(_t, str) and (_t.startswith("lead:") or _t.startswith("frame:")):
                            _strict_ids.add(_t.split(":", 1)[1].split("@")[0].strip())
                    for _it in ((sp.get("compose") or {}).get("see") or []):
                        if isinstance(_it, dict) and _it.get("id"):
                            _strict_ids.add(str(_it["id"]))
                    _exit_spans: dict[str, list[tuple[int, int]]] = {}
                    for _t in ((sp.get("raw") or {}).get("tags") or []):
                        if not isinstance(_t, str):
                            continue
                        _nm, _sep2, _rst = _t.partition(":")
                        if _nm in ("exit", "ignore") and _sep2:
                            if "@" in _rst:
                                _who2, _rng2 = _rst.split("@", 1)
                                _pp2 = _rng2.split("-")
                                _av = _pp2[0]
                                _a2 = 0 if _av in ("", "0") else (dur - 1 if _av == "end" else int(_av) if _av.isdigit() else None)
                                _bv = _pp2[1] if len(_pp2) > 1 else _av
                                _b2 = dur - 1 if _bv == "end" else (int(_bv) if _bv.isdigit() else _a2)
                            else:
                                _who2, _a2, _b2 = _rst, 0, dur - 1
                            if _a2 is not None and _b2 is not None:
                                _exit_spans.setdefault(_who2.strip(), []).append((_a2, _b2))
                    _prop_pts = []
                    for _pr in (sp.get("props") or []):
                        if not isinstance(_pr, dict) or _pr.get("heldBy"):
                            continue
                        if str(_pr.get("item") or "").lower() == "paper" and not _pr.get("chest"):
                            continue
                        _pat = _pr.get("at")
                        if isinstance(_pr.get("keys"), list) and _pr["keys"] and isinstance(_pr["keys"][len(_pr["keys"]) // 2], dict):
                            _pat = _pr["keys"][len(_pr["keys"]) // 2].get("at") or _pat
                        if isinstance(_pat, (list, tuple)) and len(_pat) >= 3:
                            _prop_pts.append([float(_pat[0]), float(_pat[1]), float(_pat[2])])
                    for _itd in (((sp.get("raw") or {}).get("items")) or []):
                        if isinstance(_itd, dict):
                            _iat = _itd.get("land") or _itd.get("from")
                            if isinstance(_iat, (list, tuple)) and len(_iat) >= 3:
                                _prop_pts.append([float(_iat[0]), float(_iat[1]), float(_iat[2])])
                    dedup = _repair_cam_keys(dedup, winfo, cast_h, dur, aspect, _strict_ids, solids, lights, lock=_lock_shot, pinfo=pinfo, exit_spans=_exit_spans or None, signs=_signs or None)
                    if _signs and dedup:
                        _cmid = dedup[len(dedup) // 2]
                        for _tat, _fn in _signs:
                            _vx5, _vz5 = _cmid["pos"][0] - _tat[0], _cmid["pos"][2] - _tat[2]
                            _vl5 = math.hypot(_vx5, _vz5)
                            if _vl5 > 0.3 and (_fn[0] * _vx5 + _fn[2] * _vz5) / _vl5 < 0.05:
                                _mv5 = (0.05 * _vl5 - (_fn[0] * _vx5 + _fn[2] * _vz5)) + 0.35
                                _cmid["pos"][0] = round(_cmid["pos"][0] + _fn[0] * _mv5, 3)
                                _cmid["pos"][2] = round(_cmid["pos"][2] + _fn[2] * _mv5, 3)
                    # Prop visibility post-pass (mirrors preflight PROP_OFFSCREEN): if a prop is
                    # unseen at every mid key, nudge the closest mid key's aim/fov toward it.
                    if _prop_pts and dedup and not _lock_shot:
                        _lastf = max(1, dur - 1)
                        def _pndc(_k, _pt):
                            _fw = [_k["look"][j] - _k["pos"][j] for j in range(3)]
                            _nn = math.sqrt(sum(v * v for v in _fw)) or 1e-9
                            _fw = [v / _nn for v in _fw]
                            _rt = [-_fw[2], 0.0, _fw[0]]
                            _rn = math.hypot(_rt[0], _rt[2])
                            _rt = [1.0, 0.0, 0.0] if _rn < 1e-6 else [_rt[0] / _rn, 0.0, _rt[2] / _rn]
                            _up = [_rt[1] * _fw[2] - _rt[2] * _fw[1], _rt[2] * _fw[0] - _rt[0] * _fw[2], _rt[0] * _fw[1] - _rt[1] * _fw[0]]
                            _th = math.tan(math.radians(max(8.0, float(_k.get("fov", 48)))) / 2.0) or 1e-9
                            _tw = _th * max(0.1, aspect)
                            _d = [_pt[j] - _k["pos"][j] for j in range(3)]
                            _z = sum(_d[j] * _fw[j] for j in range(3))
                            if _z <= 0.12:
                                return None
                            return (0.5 + (sum(_d[j] * _rt[j] for j in range(3)) / _z / _tw) / 2, 0.5 - (sum(_d[j] * _up[j] for j in range(3)) / _z / _th) / 2)
                        _midx = list(range(len(dedup) // 4, max(len(dedup) // 4 + 1, (3 * len(dedup)) // 4)))
                        for _pt in _prop_pts:
                            for _try in range(5):
                                _seen = False
                                for _i in _midx:
                                    _nd = _pndc(dedup[_i], _pt)
                                    if _nd is not None and -0.125 <= _nd[0] <= 1.125 and -0.125 <= _nd[1] <= 1.125:
                                        _seen = True
                                        break
                                if _seen:
                                    break
                                _bi, _bs = None, None
                                for _i in _midx:
                                    _nd = _pndc(dedup[_i], _pt)
                                    if _nd is None:
                                        continue
                                    _sc = max(abs(_nd[0] - 0.5), abs(_nd[1] - 0.5))
                                    if _bs is None or _sc < _bs:
                                        _bs, _bi = _sc, _i
                                if _bi is None or _bs is None or _bs > 1.1:
                                    break
                                _k = dedup[_bi]
                                _nl = [round(_k["look"][j] + (_pt[j] - _k["look"][j]) * 0.35, 3) for j in range(3)]
                                _nf = round(min(64.0, float(_k.get("fov", 48)) + 4.0), 2)
                                _u = float(_k.get("f", 0)) / _lastf
                                _apts = {a2: (_eval_u(b2, _u, dur), cast_h.get(a2, 1.8)) for a2, b2 in winfo.items()}
                                if _clear_pt(list(_k["pos"]), _nl, solids, lights, _apts, _strict_ids):
                                    _k["look"] = _nl
                                    _k["fov"] = _nf
                                else:
                                    break
                except Exception:
                    pass
                raw["cam"] = dedup
                baked += 1

        for aid, pts in winfo.items():
            prev_pos[aid] = list(pts[-1][1])

    if baked:
        ak_path.write_text(json.dumps(ak, indent=1) + "\n", encoding="utf-8")
    return baked
