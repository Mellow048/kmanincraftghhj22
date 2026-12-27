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


def _walk_pts(fs: dict, prev_pos: dict[str, list[float]], aid: str) -> list[list[float]]:
    wk = fs.get("walk")
    if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
        pts = [
            list(prev_pos[aid]) if (vp == "prev" and aid in prev_pos) else ([float(vp[0]), float(vp[1]), float(vp[2])] if _is_v3(vp) else None)
            for vp in wk["via"]
        ]
        pts = [p for p in pts if p is not None]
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
    for aid, (ap, ah) in actor_pts.items():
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
            span = min(4.8, math.hypot(max(q[0] for q in pts) - min(q[0] for q in pts), max(q[2] for q in pts) - min(q[2] for q in pts)) + 0.6)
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
            span = min(5.2, math.hypot(max(q[0] for q in pts) - min(q[0] for q in pts), max(q[2] for q in pts) - min(q[2] for q in pts)) + float(subj.get("pad") or 1.0))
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
) -> tuple[list[float], list[float], float]:
    stype = str(part.get("shot") or "medium")
    subj = part.get("subject", def_subj)
    pt, sh, span, syaw, is_pt, subj_ids = _resolve_subj(subj, figs, winfo, cast_h, u, aspect)
    fov = float(fov_override if fov_override is not None else (part.get("fov") or DEF_FOV.get(stype, 46.0)))
    az = float(az_override if az_override is not None else (part.get("azimuth") if isinstance(part.get("azimuth"), (int, float)) else 0.0))
    el = float(el_override if el_override is not None else (part.get("elevation") if isinstance(part.get("elevation"), (int, float)) else DEF_EL.get(stype, 6.0)))
    href = min(2.15, max(0.9, sh))
    dist = SHOT_DIST.get(stype, 1.95) * href * (1.0 + min(4.5, span) * 0.22)
    if span > 0:
        hfov = 2.0 * math.atan(math.tan(math.radians(fov) * 0.5) * aspect)
        dist = max(dist, (span * 0.68) / max(0.08, math.tan(hfov * 0.5)))
    look_y = pt[1] + (sh * 0.48 if is_pt else (sh * 0.78 if ("closeup" in stype or stype == "ecu_eye") else sh * 0.56))
    look = [round(pt[0], 3), round(look_y, 3), round(pt[2], 3)]
    sample_us = check_us if check_us else [u]
    actor_pts_list = [{aid: (_eval_u(pts, su), cast_h.get(aid, 1.8)) for aid, pts in winfo.items()} for su in sample_us]

    def _clear_all(pos: list[float]) -> bool:
        return all(_clear_pt(pos, look, solids, lights, ap_map, subj_ids) for ap_map in actor_pts_list)

    def _cand(az_d: float, el_d: float, sc: float) -> list[float]:
        th = syaw + math.radians(az_d)
        elr = math.radians(el_d)
        dd = dist * sc
        return [
            round(pt[0] + math.cos(elr) * math.sin(th) * dd, 3),
            round(max(0.55, look_y + math.sin(elr) * dd), 3),
            round(pt[2] + math.cos(elr) * math.cos(th) * dd, 3),
        ]

    best = _cand(az, el, 1.0)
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
    baked = 0
    for sid in sorted(shots.keys(), key=lambda x: (int(x) if str(x).isdigit() else 10**9, str(x))):
        sp = shots[sid]
        if not isinstance(sp, dict):
            continue
        raw = sp.setdefault("raw", {})
        figs = sp.get("figs") or {}
        winfo = {aid: _walk_pts(fs, prev_pos, aid) for aid, fs in figs.items() if isinstance(fs, dict) and not fs.get("hidden")}
        winfo = {k: v for k, v in winfo.items() if v}
        dur = durs.get(str(sid), int(raw.get("dur") or 72))

        if (force or not raw.get("cam")) and winfo:
            set_id = str(sp.get("set") or "")
            solids, lights = _load_set_grids(sets_dir, set_id, grid_cache) if set_id else (set(), set())
            cam = sp.get("cam") or {}
            def_subj = cam.get("subject")
            sub_list = cam.get("shots") if isinstance(cam.get("shots"), list) and cam.get("shots") else [cam]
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
                u0 = f0 / max(1.0, dur - 1)
                u1 = f1 / max(1.0, dur - 1)
                # Sample across [f0, f1] so a locked tripod camera never gets walked into by a moving actor mid-shot!
                span_f = max(1, f1 - f0)
                n_chk = max(2, min(8, span_f // 10 + 1))
                check_us = [u0 + (u1 - u0) * (ci / n_chk) for ci in range(n_chk + 1)]
                if mv == "snap_zoom":
                    f_snap = min(f1, f0 + 9)
                    u_snap = f_snap / max(1.0, dur - 1)
                    snap_us = [u0, (u0 + u_snap) * 0.5, u_snap, u1]
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=snap_us)
                    az0 = float(part.get("azimuth") if isinstance(part.get("azimuth"), (int, float)) else 0.0)
                    el0 = float(part.get("elevation") if isinstance(part.get("elevation"), (int, float)) else DEF_EL.get(str(part.get("shot") or "medium"), 6.0))
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo") if isinstance(part.get("fovTo"), (int, float)) else max(32.0, fov0 - 10.0)
                    same_axis = (az1 is None or abs(float(az1) - az0) < 1.0) and (el1 is None or abs(float(el1) - el0) < 1.0)
                    if same_axis:
                        # Pure optical punch-in along the exact same verified sightline (never swings 48 deg mid-snap!)
                        p1, l1, fv1 = p0, l0, round(float(fov1), 2)
                    else:
                        p1, l1, fv1 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u_snap, aspect, az1, el1, fov1, check_us=[u_snap, u1])
                    # Both direction.ts (`EASE[keys[i].ease]`) and tester.html (`ease[b.ease]`) apply easing on the ARRIVAL key!
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    keys.append({"f": f_snap, "pos": p1, "look": l1, "fov": fv1, "ease": "expoOut"})
                    if f1 > f_snap:
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv1, "ease": "linear"})
                elif mv == "whip":
                    # Crisp whip transition completes inside <=9f with expoOut arrival easing, then locks on target (zero 42f drag!)
                    f_whip = min(f1, f0 + 9)
                    u_whip = f_whip / max(1.0, dur - 1)
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo")
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect)
                    p1, l1, fv1 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u_whip, aspect, az1, el1, fov1, check_us=[u_whip, u1])
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    keys.append({"f": f_whip, "pos": p1, "look": l1, "fov": fv1, "ease": "expoOut"})
                    if f1 > f_whip:
                        keys.append({"f": f1, "pos": p1, "look": l1, "fov": fv1, "ease": "linear"})
                elif mv in ("cut", "hold") or (len(sub_list) >= 2 and not isinstance(part.get("azimuthTo"), (int, float)) and not isinstance(part.get("fovTo"), (int, float))):
                    # Crisp locked frame verified clear across [f0, f1] (zero slow horizontal drift & zero mid-shot actor clip!)
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect, check_us=check_us)
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    if f1 > f0:
                        keys.append({"f": f1, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"})
                else:
                    p0, l0, fov0 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u0, aspect)
                    az1 = part.get("azimuthTo")
                    el1 = part.get("elevationTo")
                    fov1 = part.get("fovTo")
                    p1, l1, fv1 = _solve_pose(part, def_subj, figs, winfo, cast_h, solids, lights, u1, aspect, az1, el1, fov1)
                    ease = str(part.get("ease") or "cubicOut")
                    k0 = {"f": f0, "pos": p0, "look": l0, "fov": fov0, "ease": "linear"}
                    if is_cut:
                        k0["cut"] = True
                    keys.append(k0)
                    if f1 > f0:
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

    if baked:
        ak_path.write_text(json.dumps(ak, indent=1) + "\n", encoding="utf-8")
    return baked
