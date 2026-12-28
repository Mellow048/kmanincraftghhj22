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
        anchor_y = max((_eval_u(winfo[a], u)[1] + cast_h.get(a, 1.8) for a in subj_ids if a in winfo), default=1.8)
        kind = "sky" if gp[1] > anchor_y + 0.9 else ("low_prop" if gp[1] < anchor_y - 0.9 else "prop")
        return kind, gp, None
    # 2. Sky reveal / lookUp act
    acts_map = sp.get("acts") or {}
    has_sky_tag = any(t == "sky_reveal" or t.startswith("sky_reveal:") for t in tags)
    for aid in (subj_ids or set(winfo.keys())):
        if aid not in winfo:
            continue
        ap = _eval_u(winfo[aid], u)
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
        ap = _eval_u(winfo[aid], u)
        ah = cast_h.get(aid, 1.8)
        yaw = math.radians(-_yaw_deg(figs.get(aid) or {}, winfo[aid]))
        return "sky", [ap[0] + math.sin(yaw) * 4.5, ap[1] + ah + 4.8, ap[2] + math.cos(yaw) * 4.5], None
    # 3. TV / text panel inspection (readable front normal)
    prop_tag = any(t.startswith(("looking_at_prop:", "target_prop:", "gaze_reveal")) for t in tags)
    texts = [tx for tx in (raw.get("texts") or []) if isinstance(tx, dict) and _is_v3(tx.get("at"))]
    if texts and winfo:
        aid = next(iter(subj_ids & set(winfo.keys()) or winfo.keys()))
        ap = _eval_u(winfo[aid], u)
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
        ap = _eval_u(winfo[aid], u)
        ah = cast_h.get(aid, 1.8)
        lk = fs.get("look")
        if _is_v3(lk):
            lp = [float(lk[0]), float(lk[1]), float(lk[2])]
            _gd = math.hypot(lp[0] - ap[0], lp[2] - ap[2])
            if lp[1] > ap[1] + ah + 0.9 and _gd <= 8.5:
                return "sky", lp, None
            if lp[1] < ap[1] + 0.9 and _gd <= 4.0:
                return "low_prop", lp, None
            if prop_tag and _gd <= 8.5:
                return "prop", lp, None
        elif isinstance(lk, str) and lk in winfo:
            mob_t = str((cast.get(lk) or {}).get("mob") or "")
            if mob_t in ("wolf", "dog", "cat", "pig", "chicken", "fox", "rabbit") or cast_h.get(lk, 1.8) < 1.1:
                lp = _eval_u(winfo[lk], u)
                # Only blend toward a NEARBY low mob: dragging the look point 40% toward an
                # animal 10 m away (walk-to-dog beats) swung the subject out of frame.
                if math.hypot(lp[0] - ap[0], lp[2] - ap[2]) <= 4.0:
                    return "low_prop", [lp[0], lp[1] + cast_h.get(lk, 0.85) * 0.5, lp[2]], None
    # 5. Active point/reach/tap act pointing at a world target
    for aid in (subj_ids or set(winfo.keys())):
        ap = _eval_u(winfo[aid], u)
        ah = cast_h.get(aid, 1.8)
        for act in (acts_map.get(aid) or []):
            if not isinstance(act, dict) or not _is_v3(act.get("target")):
                continue
            af = float(act.get("f") or 0) if isinstance(act.get("f"), (int, float)) else 0.0
            alen = float(act.get("len") or 24) if isinstance(act.get("len"), (int, float)) else 24.0
            if act.get("kind") in ("point", "reach", "tap", "careTap") and af - 2.0 <= f_now <= af + alen + 4.0:
                tp = [float(v) for v in act["target"][:3]]
                _gd5 = math.hypot(tp[0] - ap[0], tp[2] - ap[2])
                if tp[1] > ap[1] + ah + 0.8 and _gd5 <= 8.5:
                    return "sky", tp, None
                if tp[1] < ap[1] + 0.9 and _gd5 <= 4.0:
                    return "low_prop", tp, None
                if prop_tag and _gd5 <= 8.5:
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


def _walk_pts(fs: dict, prev_pos: dict[str, list[float]], aid: str, dur: int = 72, timed: bool = True) -> list[list[float]]:
    wk = fs.get("walk")
    if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
        pts = [
            list(prev_pos[aid]) if (vp == "prev" and aid in prev_pos) else ([float(vp[0]), float(vp[1]), float(vp[2])] if _is_v3(vp) else None)
            for vp in wk["via"]
        ]
        pts = [p for p in pts if p is not None]
        _start = wk.get("start")
        _stop = wk.get("stopF")
        if timed and len(pts) >= 2 and isinstance(_start, (int, float)) and isinstance(_stop, (int, float)) and _stop > _start:
            # Honor safecraft walk timing (arrive at stopF, then idle): resample the via path
            # (by distance) onto a uniform u grid so _eval_u matches the gate's timed keys.
            # Assuming arrival at shot end made cameras chase ghosts and drifted tails off-frame.
            _cum = [0.0]
            for _i in range(1, len(pts)):
                _cum.append(_cum[-1] + math.dist(pts[_i - 1], pts[_i]))
            _tot = _cum[-1] or 1e-6

            def _at_frac(_fr: float) -> list[float]:
                _d = max(0.0, min(1.0, _fr)) * _tot
                for _i in range(1, len(pts)):
                    if _d <= _cum[_i] or _i == len(pts) - 1:
                        _seg = max(1e-6, _cum[_i] - _cum[_i - 1])
                        _t = (_d - _cum[_i - 1]) / _seg
                        return [pts[_i - 1][k] + (pts[_i][k] - pts[_i - 1][k]) * _t for k in range(3)]
                return list(pts[-1])

            _frames = max(1, dur - 1)
            return [_at_frac((_u * _frames - float(_start)) / max(1.0, float(_stop) - float(_start))) for _u in (i / 32.0 for i in range(33))]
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


def _eval_u(pts: list[list[float]], u: float) -> list[float]:
    if not pts:
        return [0.0, 0.0, 0.0]
    if len(pts) == 1:
        return list(pts[0])
    s = max(0.0, min(1.0, u)) * (len(pts) - 1)
    i = min(len(pts) - 2, max(0, int(s)))
    t = s - i
    return [pts[i][k] + (pts[i + 1][k] - pts[i][k]) * t for k in range(3)]


def _yaw_deg(fs: dict, pts: list[list[float]]) -> float:
    if isinstance(fs.get("facing"), (int, float)):
        return float(fs["facing"])
    if len(pts) >= 2:
        dx, dz = pts[-1][0] - pts[0][0], pts[-1][2] - pts[0][2]
        if math.hypot(dx, dz) > 0.05:
            return -math.degrees(math.atan2(dx, dz))
    return 0.0


def _seg_dist_xz(px, pz, ax, az_, bx, bz):
    vx, vz = bx - ax, bz - az_
    wx, wz = px - ax, pz - az_
    _l2 = vx * vx + vz * vz
    _t = 0.0 if _l2 < 1e-9 else max(0.0, min(1.0, (wx * vx + wz * vz) / _l2))
    return math.hypot(wx - _t * vx, wz - _t * vz)


def _clear_pt(
    pos: list[float],
    look: list[float],
    solids: set[tuple[int, int, int]],
    lights: set[tuple[int, int, int]],
    actor_pts: dict[str, tuple[list[float], float]],
    subj_ids: set[str],
    alt_actor_pts: dict[str, tuple[list[float], float]] | None = None,
) -> bool:
    if pos[1] < 0.45:
        return False
    # Solid voxel check around camera box: any solid cell intersecting [pos±0.38]^3
    for _cx in range(math.floor(pos[0] - 0.38), math.floor(pos[0] + 0.38) + 1):
        for _cy in range(math.floor(pos[1] - 0.38), math.floor(pos[1] + 0.38) + 1):
            for _cz in range(math.floor(pos[2] - 0.38), math.floor(pos[2] + 0.38) + 1):
                if (_cx, _cy, _cz) in solids:
                    return False
    # Emissive glare clearance >= 0.85m
    for lx, ly, lz in lights:
        if math.dist(pos, (lx + 0.5, ly + 0.5, lz + 0.5)) < 0.85:
            return False
    # Camera outside ALL actor cylinders
    rx, ry, rz = look[0] - pos[0], look[1] - pos[1], look[2] - pos[2]
    rlen2 = rx * rx + ry * ry + rz * rz
    for aid, (ap, ah) in actor_pts.items():
        if alt_actor_pts and aid in alt_actor_pts:
            # Dual-model clearance: the gate times walks by stopF while preflight interpolates
            # linearly over the shot — both positions lie on the same via segment, so require
            # the camera to clear the whole swept segment between the two models.
            _ap2, _ah2 = alt_actor_pts[aid]
            if _seg_dist_xz(pos[0], pos[2], ap[0], ap[2], _ap2[0], _ap2[2]) < 0.72 and (min(ap[1], _ap2[1]) - 0.15) <= pos[1] <= (max(ap[1], _ap2[1]) + ah + 0.40):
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
    # Subject head/chest rays (gate BLOCKED points): segment may not cross solids.
    for aid in subj_ids:
        if aid not in actor_pts:
            continue
        ap, ah = actor_pts[aid]
        for _fy in (0.9, 0.62):
            tx, ty, tz = ap[0], ap[1] + ah * _fy, ap[2]
            _dx, _dy, _dz = tx - pos[0], ty - pos[1], tz - pos[2]
            _dl = math.sqrt(_dx * _dx + _dy * _dy + _dz * _dz)
            if _dl < 0.6:
                continue
            _st = max(3, int(_dl / 0.4))
            for i in range(1, _st):
                u = i / _st
                if u > 0.92:
                    break
                q = (pos[0] + _dx * u, pos[1] + _dy * u, pos[2] + _dz * u)
                if q[0] == ap[0] and q[2] == ap[2]:
                    continue
                if (math.floor(q[0]), math.floor(q[1]), math.floor(q[2])) in solids:
                    return False
    return True


def _resolve_subj(
    subj: Any,
    figs: dict,
    winfo: dict[str, list[list[float]]],
    cast_h: dict[str, float],
    u: float,
    aspect: float,
) -> tuple[list[float], float, float, float, bool, set[str]]:
    if isinstance(subj, dict) and _is_v3(subj.get("at")):
        pt = [float(v) for v in subj["at"]]
        return pt, float(subj.get("h") or 1.4), float(subj.get("span") or 1.0), math.radians(-float(subj.get("facing") or 0.0)), True, set()
    if isinstance(subj, str) and subj.startswith(("two:", "group:")):
        ids = [x.strip() for x in subj.split(":", 1)[1].split(",") if x.strip() in winfo]
        if ids:
            pts = [_eval_u(winfo[x], u) for x in ids]
            mid = [sum(q[k] for q in pts) / len(pts) for k in range(3)]
            sh = max(cast_h.get(x, 1.8) for x in ids)
            span = min(20.0, math.hypot(max(q[0] for q in pts) - min(q[0] for q in pts), max(q[2] for q in pts) - min(q[2] for q in pts)) + 0.6)
            fx = sum(math.sin(-math.radians(_yaw_deg(figs[x], winfo[x]))) for x in ids)
            fz = sum(math.cos(-math.radians(_yaw_deg(figs[x], winfo[x]))) for x in ids)
            yaw = max(-0.72, min(0.72, math.atan2(fx, fz))) if math.hypot(fx, fz) > 0.25 else 0.35
            return mid, sh, span, yaw, False, set(ids)
    if isinstance(subj, dict) and isinstance(subj.get("targets"), list):
        ids = [str(x).strip() for x in subj["targets"] if isinstance(x, str) and x.strip() in winfo]
        extra_pts = [[float(x[0]), float(x[1]), float(x[2])] for x in subj["targets"] if _is_v3(x)]
        pts = [_eval_u(winfo[x], u) for x in ids] + extra_pts
        if pts:
            mid = [sum(q[k] for q in pts) / len(pts) for k in range(3)]
            sh = max([cast_h.get(x, 1.8) for x in ids] + [1.6])
            span = min(20.0, math.hypot(max(q[0] for q in pts) - min(q[0] for q in pts), max(q[2] for q in pts) - min(q[2] for q in pts)) + float(subj.get("pad") or 1.0))
            return mid, sh, span, 0.2, False, set(ids)
    tid = str(subj or "").replace("face:", "").strip()
    if tid in winfo:
        return _eval_u(winfo[tid], u), cast_h.get(tid, 1.8), 0.0, -math.radians(_yaw_deg(figs[tid], winfo[tid])), False, {tid}
    if winfo:
        fid = next(iter(winfo))
        return _eval_u(winfo[fid], u), cast_h.get(fid, 1.8), 0.0, -math.radians(_yaw_deg(figs[fid], winfo[fid])), False, {fid}
    return [0.0, 0.0, 0.0], 1.8, 0.0, 0.0, True, set()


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
    winfo_alt: dict | None = None,
) -> tuple[list[float], list[float], float]:
    stype = str(part.get("shot") or "medium")
    subj = part.get("subject", def_subj)
    pt, sh, span, syaw, is_pt, subj_ids = _resolve_subj(subj, figs, winfo, cast_h, u, aspect)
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
        dist = max(dist, (span * 0.68) / max(0.08, math.tan(hfov * 0.5)))
    # Height floor: a tight closeup at SHOT_DIST put heads/feet on the frame edge the moment
    # the subject moved (mcq HEAD_CUT). Never let the subject fill more than ~66% of height.
    dist = max(dist, sh / max(0.12, 2.0 * 0.66 * math.tan(math.radians(fov) * 0.5)))
    look_y = pt[1] + (sh * 0.48 if is_pt else (sh * 0.78 if ("closeup" in stype or stype == "ecu_eye") else sh * 0.56))
    look = [round(pt[0], 3), round(look_y, 3), round(pt[2], 3)]
    if g_kind == "sky" and g_pt is not None:
        # Tilt camera aim upward to reveal the sky WITHOUT losing the subject: keep the look
        # point above the subject's head with xz locked to the subject, instead of chasing the
        # gaze point meters away, which pushed heads/feet out of frame in the mcq gate.
        _sky_y = pt[1] + sh * 1.25
        look = [round(pt[0], 3), round(min(max(look_y, _sky_y), pt[1] + sh * 1.55), 3), round(pt[2], 3)]
        look_y = look[1]
    elif g_kind in ("prop", "low_prop") and g_pt is not None:
        blend_t = 0.45 if g_kind == "prop" else 0.40
        # Cap the gaze drag: the look point may shift toward the gaze target by at most
        # ~25% of the camera distance (never enough to push the subject off-frame).
        _gx, _gz = g_pt[0] - pt[0], g_pt[2] - pt[2]
        _gl = math.hypot(_gx, _gz)
        _cap = max(0.35, 0.25 * dist)
        if _gl > 1e-6 and blend_t * _gl > _cap:
            blend_t = _cap / _gl
        look = [round(pt[0] * (1.0 - blend_t) + g_pt[0] * blend_t, 3), round(look_y * (1.0 - blend_t) + g_pt[1] * blend_t, 3), round(pt[2] * (1.0 - blend_t) + g_pt[2] * blend_t, 3)]
        look_y = look[1]
        if g_kind == "low_prop" and el_override is None:
            el = min(el, 12.0)
    sample_us = check_us if check_us else [u]
    actor_pts_list = [{aid: (_eval_u(pts, su), cast_h.get(aid, 1.8)) for aid, pts in winfo.items()} for su in sample_us]
    alt_actor_pts_list = [{aid: (_eval_u(pts, su), cast_h.get(aid, 1.8)) for aid, pts in winfo_alt.items()} for su in sample_us] if winfo_alt else [{} for _ in sample_us]

    def _clear_all(pos: list[float]) -> bool:
        if g_norm is not None and g_pt is not None:
            # Stay on the readable front side of a TV/news BlockText plane!
            if (pos[0] - g_pt[0]) * g_norm[0] + (pos[2] - g_pt[2]) * g_norm[2] <= 0.25:
                return False
        return all(_clear_pt(pos, look, solids, lights, ap_map, subj_ids, alt_map) for ap_map, alt_map in zip(actor_pts_list, alt_actor_pts_list))

    def _cand(az_d: float, el_d: float, sc: float) -> list[float]:
        th = syaw + math.radians(az_d)
        elr = math.radians(el_d)
        dd = dist * sc
        return [
            round(pt[0] + math.cos(elr) * math.sin(th) * dd, 3),
            round(max(0.55, (pt[1] + sh * 0.56 if g_kind == "sky" else look_y) + math.sin(elr) * dd), 3),
            round(pt[2] + math.cos(elr) * math.cos(th) * dd, 3),
        ]

    # Gate-faithful framing score for a candidate pose (mcq HEAD_CUT/SEE semantics):
    # subjects must keep head box + neck in frame; other keyed actors must not top-cut
    # while their box overlaps the frame. Lower is better; (0, 0) is a clean pose.
    def _frame_score(cpos: list[float], cfov: float) -> tuple[float, float]:
        _fx, _fy, _fz = look[0] - cpos[0], look[1] - cpos[1], look[2] - cpos[2]
        _fl = math.sqrt(_fx * _fx + _fy * _fy + _fz * _fz) or 1e-6
        _fx, _fy, _fz = _fx / _fl, _fy / _fl, _fz / _fl
        _rx, _rz = -_fz, _fx
        _rl = math.hypot(_rx, _rz) or 1e-6
        _rx, _rz = _rx / _rl, _rz / _rl
        _ux, _uy, _uz = -_rz * _fy, _rz * _fx - _rx * _fz, _rx * _fy
        _th = math.tan(math.radians(cfov) * 0.5)
        _tw = _th * aspect
        _sv = 0.0
        _ov = 0.0
        for _ap_map in actor_pts_list:
            for _aid, (_ap, _ah) in _ap_map.items():
                def _proj(_py: float):
                    _dx, _dy, _dz = _ap[0] - cpos[0], _py - cpos[1], _ap[2] - cpos[2]
                    _z = _dx * _fx + _dy * _fy + _dz * _fz
                    if _z <= 0.05:
                        return None
                    return (
                        0.5 + (_dx * _rx + _dz * _rz) / _z / _tw / 2,
                        0.5 - (_dx * _ux + _dy * _uy + _dz * _uz) / _z / _th / 2,
                        _z,
                    )

                _hp = _proj(_ap[1] + _ah)
                _nk = _proj(_ap[1] + _ah - 0.5 * min(1.0, _ah / 1.8))
                _is_subj = _aid in subj_ids
                if _hp is None or _nk is None:
                    if _is_subj:
                        _sv += 2.0
                    continue
                _hwh = 0.32 * min(1.0, _ah / 1.8) / _hp[2] / _tw / 2
                _top_cut = _hp[1] < 0 or _nk[1] > 1
                if _is_subj:
                    if _top_cut:
                        _sv += 1.0
                    if _hp[0] - _hwh * 0.8 < 0 or _hp[0] + _hwh * 0.8 > 1:
                        _sv += 1.0
                elif _top_cut:
                    _ft = _proj(_ap[1])
                    if _ft is not None:
                        _hwf = 0.32 / _ft[2] / _tw / 2
                        _bx0, _bx1 = min(_ft[0] - _hwf, _hp[0] - _hwh), max(_ft[0] + _hwf, _hp[0] + _hwh)
                        _by0, _by1 = _hp[1], _ft[1]
                        if not (_bx1 < 0 or _bx0 > 1 or _by1 < 0 or _by0 > 1):
                            _ov += 1.0
        return (_sv, _ov)

    def _candidates():
        yield _cand(az, el, 1.0)
        if g_kind == "prop" and g_norm is not None and g_pt is not None and az_override is None:
            # Prefer an over-the-shoulder / 3/4 reverse position in front of the TV/text screen (never forcing actor to face cam)
            for da in (142.0, -142.0, 128.0, -128.0, 42.0, -42.0, 0.0):
                yield _cand(da, max(4.0, min(18.0, el)), 1.08)
        # Search front/3/4 angles first across elevation & distance so actors never turn their backs to the lens
        for de in (0.0, 10.0, 22.0, 32.0):
            for sc in (1.0, 0.85, 1.18, 1.38):
                for da in (0.0, 24.0, -24.0, 44.0, -44.0, 62.0, -62.0):
                    yield _cand(az + da, min(42.0, el + de), sc)
        for sc in (1.0, 1.25, 1.6):
            for da in (90.0, -90.0, 120.0, -120.0, 150.0, -150.0, 180.0):
                yield _cand(az + da, min(44.0, el + 14.0), sc)
        # Last-resort wide sweep (full circle, higher, nearer/farther) so a pose is never
        # returned unchecked inside a block or behind a wall (mcq CAM_SOLID/SEE).
        for de in (24.0, 38.0, 50.0):
            for sc in (0.75, 1.5, 2.1):
                for dai in range(0, 360, 30):
                    yield _cand(az + float(dai), min(64.0, el + de), sc)

    _primary = _cand(az, el, 1.0)
    best = _primary
    _best_score: tuple[float, float] | None = None
    _seen: set[tuple[float, float, float]] = set()
    _n_clear = 0
    _n_try = 0
    for _cand_pos in _candidates():
        _key = (round(_cand_pos[0], 2), round(_cand_pos[1], 2), round(_cand_pos[2], 2))
        if _key in _seen:
            continue
        _seen.add(_key)
        _n_try += 1
        if _n_try > 260:
            break
        if not _clear_all(_cand_pos):
            continue
        _n_clear += 1
        _score = _frame_score(_cand_pos, fov)
        if _best_score is None or _score < _best_score:
            _best_score = _score
            best = _cand_pos
        if _score == (0.0, 0.0):
            break
        if _n_clear >= 18:
            break
    if _best_score is None:
        # Nothing cleared at all: vertical-lift fallback on the primary pose.
        for lift in (0.6, 1.2, 2.0, 3.0, 4.5, 6.5):
            cand = list(_primary)
            cand[1] = round(cand[1] + lift, 3)
            if _clear_all(cand):
                best = cand
                break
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
    cast_h = {cid: float((cv or {}).get("h") or 1.8) for cid, cv in cast.items()}
    sets_dir = proj_dir / "sets"
    grid_cache: dict[str, tuple[set[tuple[int, int, int]], set[tuple[int, int, int]]]] = {}

    durs: dict[str, int] = {}
    sj_path = proj_dir / "anim" / "shots.json"
    if sj_path.is_file():
        for sr in (json.loads(sj_path.read_text(encoding="utf-8")).get("shots") or []):
            if isinstance(sr, dict) and sr.get("id") is not None:
                durs[str(sr["id"])] = max(12, int(sr.get("b", 71)) - int(sr.get("a", 0)) + 1)

    prev_pos: dict[str, list[float]] = {}
    prev_pos_alt: dict[str, list[float]] = {}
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
        winfo = {aid: _walk_pts(fs, prev_pos, aid, dur) for aid, fs in figs.items() if isinstance(fs, dict) and not fs.get("hidden")}
        winfo = {k: v for k, v in winfo.items() if v}
        # Linear-u model (preflight's interpolation) for dual-model camera clearance.
        winfo_alt = {aid: _walk_pts(fs, prev_pos_alt, aid, dur, timed=False) for aid, fs in figs.items() if isinstance(fs, dict) and not fs.get("hidden")}
        winfo_alt = {k: v for k, v in winfo_alt.items() if v}

        def _solve2(part, def_subj_, figs_, winfo_, cast_h_, solids_, lights_, u_, aspect_, az_override=None, el_override=None, fov_override=None, check_us=None, gaze_info=None):
            return _solve_pose(part, def_subj_, figs_, winfo_, cast_h_, solids_, lights_, u_, aspect_, az_override, el_override, fov_override, check_us, gaze_info, winfo_alt=winfo_alt)

        if (force or not raw.get("cam")) and winfo:
            set_id = str(sp.get("set") or "")
            solids, lights = _load_set_grids(sets_dir, set_id, grid_cache) if set_id else (set(), set())
            cam = sp.get("cam") or {}
            def_subj = cam.get("subject")

            def _densify(part, fa, fb, az_a, el_a, fv_a, az_b, el_b, fv_b, gaze):
                """Intermediate keys every <=10f re-solved at that u, so walking subjects never
                drift to the frame edge between sparse endpoint keys (gate lerps linearly)."""
                out = []
                _span = fb - fa
                if _span <= 6:
                    return out
                _nseg = (_span + 5) // 6
                for _i in range(1, _nseg):
                    _fm = fa + round(_span * _i / _nseg)
                    _um = _fm / max(1.0, dur - 1)
                    _t = (_fm - fa) / max(1, _span)
                    _p, _l, _fv = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, _um, aspect,
                                              az_a + (az_b - az_a) * _t, el_a + (el_b - el_a) * _t,
                                              fv_a + (fv_b - fv_a) * _t, check_us=[max(0.0, _um - 10.0 / max(1.0, dur - 1)), _um, min(1.0, _um + 10.0 / max(1.0, dur - 1))], gaze_info=gaze)
                    out.append({"f": _fm, "pos": _p, "look": _l, "fov": _fv, "ease": "linear"})
                return out
            sub_list = cam.get("shots") if isinstance(cam.get("shots"), list) and cam.get("shots") else [cam]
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
                is_cut = pi > 0 and mv in ("cut", "whip", "snap_zoom", "")
                explicit_static = (mv == "hold") and bool(part.get("static_cam"))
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
                _, _, _, _, _, subj_ids0 = _resolve_subj(part.get("subject", def_subj), figs, winfo, cast_h, u0, aspect)
                gaze0 = _detect_gaze_target(sp, figs, winfo, cast, cast_h, u0, dur, subj_ids0)
                gaze1 = _detect_gaze_target(sp, figs, winfo, cast, cast_h, u1, dur, subj_ids0)
                g_active = gaze1 if gaze1[0] else gaze0

                def _alive_end(p_start: list[float], l_start: list[float], fv_start: float, arch: int, uf_end: float) -> tuple[list[float], list[float], float, str, float, float]:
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
                    p_try, l_try, fv_try = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, uf_end, aspect, az_e, el_e, fv_e, check_us=check_us, gaze_info=g_active)
                    if math.dist(p_try, p_start) >= 0.14 or abs(fv_try - fv_start) >= 2.0:
                        return p_try, l_try, fv_try, es, az_e, el_e
                    # Optical push/pull fallback along the exact same verified sightline (never clips blocks!)
                    fv_opt = round(max(32.0, fv_start - 7.5) if arch % 2 == 0 else min(62.0, fv_start + 7.5), 2)
                    return p_start, l_start, fv_opt, "cubicOut", az0, el0

                if mv == "snap_zoom":
                    f_snap = min(f1, f0 + 9)
                    u_snap = f_snap / max(1.0, dur - 1)
                    snap_us = [u0, (u0 + u_snap) * 0.5, u_snap, u1]
                    p0, l0, fov0 = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=snap_us, gaze_info=gaze0)
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo") if isinstance(part.get("fovTo"), (int, float)) else max(32.0, fov0 - 10.0)
                    az1v = float(az1) if isinstance(az1, (int, float)) else az0
                    el1v = float(el1) if isinstance(el1, (int, float)) else el0
                    same_axis = (az1 is None or abs(float(az1) - az0) < 1.0) and (el1 is None or abs(float(el1) - el0) < 1.0)
                    if same_axis:
                        # Pure optical punch-in along the exact same verified sightline (never swings 48 deg mid-snap!)
                        p1, l1, fv1 = p0, l0, round(float(fov1), 2)
                    else:
                        p1, l1, fv1 = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, u_snap, aspect, az1, el1, fov1, check_us=[u_snap, u1], gaze_info=g_active)
                    # Both direction.ts (`EASE[keys[i].ease]`) and tester.html (`ease[b.ease]`) apply easing on the ARRIVAL key!
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    keys.append({"f": f_snap, "pos": p1, "look": l1, "fov": fv1, "ease": "expoOut"})
                    if f1 > f_snap:
                        # Gentle living follow-through instead of a dead freeze after frame 9!
                        fv_tail = round(max(30.0, fv1 - 3.5), 2)
                        keys.extend(_densify(part, f_snap, f1, az1v, el1v, fv1, az1v, el1v, fv_tail, g_active))
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv_tail, "ease": "linear"})
                elif mv == "whip":
                    # Crisp whip transition completes inside <=9f with expoOut arrival easing, then continues living push-in!
                    f_whip = min(f1, f0 + 9)
                    u_whip = f_whip / max(1.0, dur - 1)
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo")
                    p0, l0, fov0 = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=check_us, gaze_info=gaze0)
                    p1, l1, fv1 = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, u_whip, aspect, az1, el1, fov1, check_us=[u_whip, u1], gaze_info=g_active)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    keys.append({"f": f_whip, "pos": p1, "look": l1, "fov": fv1, "ease": "expoOut"})
                    if f1 > f_whip:
                        fv_tail = round(max(32.0, fv1 - 3.0), 2)
                        _azw = float(az1) if isinstance(az1, (int, float)) else az0
                        _elw = float(el1) if isinstance(el1, (int, float)) else el0
                        keys.extend(_densify(part, f_whip, f1, _azw, _elw, fv1, _azw, _elw, fv_tail, g_active))
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv_tail, "ease": "linear"})
                elif explicit_static:
                    p0, l0, fov0 = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=check_us, gaze_info=gaze0)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    if f1 > f0:
                        keys.extend(_densify(part, f0, f1, az0, el0, fov0, az0, el0, fov0, gaze0))
                        keys.append({"f": f1, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"})
                elif not has_explicit_end:
                    # Rotate 6 distinct living camera archetypes — NEVER emit dead identical [p0, p0] keys!
                    # (Owner: "remove slow pan repetitiveness = use other camera techniques & make it move!")
                    p0, l0, fov0 = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=check_us, gaze_info=gaze0)
                    arch = (shot_idx + pi * 2) % 6
                    p1, l1, fv1, ease, az_e, el_e = _alive_end(p0, l0, fov0, arch, u1)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    if f1 > f0:
                        keys.extend(_densify(part, f0, f1, az0, el0, fov0, az_e, el_e, fv1, g_active))
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv1, "ease": ease})
                else:
                    p0, l0, fov0 = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=check_us, gaze_info=gaze0)
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo")
                    p1, l1, fv1 = _solve2(part, def_subj, figs, winfo, cast_h, solids, lights, u1, aspect, az1, el1, fov1, check_us=check_us, gaze_info=g_active)
                    ease = _norm_ease(part.get("ease"), "cubicOut")
                    _azb = float(az1) if isinstance(az1, (int, float)) else az0
                    _elb = float(el1) if isinstance(el1, (int, float)) else el0
                    if math.dist(p1, p0) < 0.08 and abs(fv1 - fov0) < 1.5:
                        p1, l1, fv1, ease, _azb, _elb = _alive_end(p0, l0, fov0, (shot_idx + pi) % 6, u1)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    if f1 > f0:
                        keys.extend(_densify(part, f0, f1, az0, el0, fov0, _azb, _elb, fv1, g_active))
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv1, "ease": ease})
            if keys:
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
                raw["cam"] = dedup
                baked += 1

        for aid, pts in winfo.items():
            prev_pos[aid] = list(pts[-1])
        for aid, pts in winfo_alt.items():
            prev_pos_alt[aid] = list(pts[-1])

    if baked:
        ak_path.write_text(json.dumps(ak, indent=1) + "\n", encoding="utf-8")
    return baked
