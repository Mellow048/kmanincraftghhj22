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
import re
from pathlib import Path
from typing import Any

# Mirror of preflight._PROP_NOUNS: item -> narration nouns that make the prop
# "narrated" for the stage PROP_OFFSCREEN check.
_PROP_NOUNS: dict[str, tuple[str, ...]] = {
    "cod": ("fish", "cod", "salmon"), "salmon": ("fish", "salmon", "cod"),
    "chest": ("chest", "box", "crate"), "stick": ("stick", "branch"),
    "paper": ("paper", "drawing", "note"), "poppy": ("poppy", "flower"),
    "book": ("book", "books"), "bread": ("bread", "loaf", "loaves"),
    "bundle": ("bag", "backpack", "bundle", "satchel"),
    "wooden_sword": ("sword", "blade"), "iron_sword": ("sword", "blade"),
    "diamond_sword": ("sword", "blade"), "apple": ("apple", "apples"),
    "golden_apple": ("apple", "apples"), "torch": ("torch", "torches"),
    "redstone_torch": ("torch", "torches"), "lantern": ("lantern", "lanterns"),
    "soul_lantern": ("lantern", "lanterns"), "emerald": ("emerald", "emeralds"),
    "iron_ingot": ("ingot", "iron"), "wooden_pickaxe": ("pickaxe",),
    "stone_pickaxe": ("pickaxe",), "iron_pickaxe": ("pickaxe",),
    "diamond_pickaxe": ("pickaxe",), "netherite_pickaxe": ("pickaxe",),
    "iron_axe": ("axe",), "diamond_axe": ("axe",), "bucket": ("bucket",),
    "water_bucket": ("bucket",), "lava_bucket": ("bucket",),
    "milk_bucket": ("bucket",), "potion": ("potion",),
    "splash_potion": ("potion",), "shield": ("shield",),
    "cat": ("cat", "kitten"), "kitten": ("kitten", "cat"),
    "vase": ("vase",), "flower_pot": ("vase", "pot", "flower"),
    "letter": ("letter", "note"), "map": ("map",), "clock": ("clock",),
    "basket": ("basket",), "key": ("key",), "ring": ("ring",),
    "rope": ("rope", "string"), "bottle": ("bottle",),
}


def _narrated_prop_points(sp: dict, cue: str) -> list[list[float]]:
    """Ground-prop points the stage preflight requires inside some mid-key frustum
    (PROP_OFFSCREEN): non-held props / raw items whose noun is narrated this shot."""
    if not cue:
        return []
    _cl = cue.lower()
    _pts: list[list[float]] = []

    def _narrated(it: str) -> bool:
        _nouns = _PROP_NOUNS.get(it, (it,) if it else ())
        return bool(_nouns) and any(re.search(rf"\b{re.escape(n)}\b", _cl) for n in _nouns)

    for _pr in (sp.get("props") or []):
        if not isinstance(_pr, dict) or _pr.get("heldBy"):
            continue
        _it = str(_pr.get("item") or ("chest" if _pr.get("chest") else "")).lower()
        if not _narrated(_it):
            continue
        _pat = _pr.get("at")
        _pks = _pr.get("keys")
        if isinstance(_pks, list) and _pks and _is_v3(_pks[len(_pks) // 2].get("at")):
            _pat = _pks[len(_pks) // 2]["at"]
        if _is_v3(_pat):
            _pts.append([float(_pat[0]), float(_pat[1]), float(_pat[2])])
    for _itd in ((sp.get("raw") or {}).get("items") or []):
        if not isinstance(_itd, dict):
            continue
        if not _narrated(str(_itd.get("item") or "").lower()):
            continue
        _iat = _itd.get("land") or _itd.get("from")
        if _is_v3(_iat):
            _pts.append([float(_iat[0]), float(_iat[1]), float(_iat[2])])
    return _pts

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
        _speed = wk.get("speed")
        if timed and len(pts) >= 2 and isinstance(_start, (int, float)) and isinstance(_speed, (int, float)) and float(_speed) > 0:
            # Gate staging (mcshort.motion.route) walks the via at `speed` blocks/frame
            # from `start`; stopF only labels gait. The previous stopF-arrival model
            # raced ahead of the render on walks whose stopF was fitted to the shot
            # (dog31: stopF=91 vs speed-implied arrival 344 -> camera chased a ghost,
            # SEE 91% + WALL in CI). Sample the exact route path per frame.
            _seglen = []
            for _a, _b in zip(pts, pts[1:]):
                _d = math.hypot(_b[0] - _a[0], _b[2] - _a[2])
                _seglen.append(max(_d, 0.25 if _a[1] != _b[1] else 0.0))
            _tot = sum(_seglen)

            def _route_at(_f: float) -> list[float]:
                _s = max(0.0, min(_tot, (float(_f) - float(_start)) * float(_speed)))
                for (_a, _b), _L in zip(zip(pts, pts[1:]), _seglen):
                    if _s <= _L:
                        _t = 0.0 if _L == 0 else _s / _L
                        return [_a[k] + (_b[k] - _a[k]) * _t for k in range(3)]
                    _s -= _L
                return list(pts[-1])

            return [_route_at(_f) for _f in range(max(2, int(dur)))]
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


def _walk_end_pt(fs: dict, prev_pos: dict[str, list[float]], aid: str) -> list[float] | None:
    """Builder prev-end semantics (safecraft): walk destination / last key / at."""
    wk = fs.get("walk")
    if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
        for vp in reversed(wk["via"]):
            if vp == "prev" and aid in prev_pos:
                return list(prev_pos[aid])
            if _is_v3(vp):
                return [float(vp[0]), float(vp[1]), float(vp[2])]
    ks = [k for k in (fs.get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
    if ks:
        return [float(ks[-1]["at"][0]), float(ks[-1]["at"][1]), float(ks[-1]["at"][2])]
    ap = fs.get("at")
    if ap == "prev" and aid in prev_pos:
        return list(prev_pos[aid])
    if _is_v3(ap):
        return [float(ap[0]), float(ap[1]), float(ap[2])]
    return None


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


_REAR_PRESETS = {"over_shoulder", "follow_rear", "ots_left", "ots_right", "ots_dialogue", "pov"}
_REAR_TAGS = {"allow_rear", "looking_at_prop", "target_prop", "phone_call", "watching_tv"}


def _allow_rear(preset: str, tags: set) -> bool:
    if preset in _REAR_PRESETS:
        return True
    return any(t in _REAR_TAGS or t.startswith(("allow_rear", "looking_at_prop", "target_prop")) for t in tags)


_EASE_FN = {
    "linear": lambda t: t,
    "inOut": lambda t: 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2,
    "cubicOut": lambda t: 1 - (1 - t) ** 3,
    "expoOut": lambda t: 1.0 if t >= 1 else 1 - 2 ** (-10 * t),
    "expoIn": lambda t: 0.0 if t <= 0 else 2 ** (10 * t - 10),
    "backOut": lambda t: 1 + 2.9 * (t - 1) ** 3 + 1.9 * (t - 1) ** 2,
    "sineInOut": lambda t: 0.5 - 0.5 * math.cos(math.pi * t),
}


def _cam_raw_at(keys: list[dict], f: float) -> tuple[list[float], list[float], float]:
    """Gate-identical raw camera at frame f (mccheck motion.seg: ease of the ARRIVAL key)."""
    keys = [k for k in keys if isinstance(k.get("f"), (int, float)) and k.get("pos") and k.get("look")]
    if not keys:
        return [0.0, 1.0, 6.0], [0.0, 1.0, 0.0], 46.0
    if f <= keys[0]["f"]:
        k0 = keys[0]
        return list(k0["pos"]), list(k0["look"]), float(k0["fov"])
    for i in range(1, len(keys)):
        if f < keys[i]["f"]:
            a, b = keys[i - 1], keys[i]
            span = max(1, b["f"] - a["f"])
            raw = max(0.0, min(1.0, (f - a["f"]) / span))
            kk = _EASE_FN.get(str(b.get("ease") or "inOut"), _EASE_FN["inOut"])(raw)
            return (
                [a["pos"][j] + (b["pos"][j] - a["pos"][j]) * kk for j in range(3)],
                [a["look"][j] + (b["look"][j] - a["look"][j]) * kk for j in range(3)],
                float(a["fov"]) + (float(b["fov"]) - float(a["fov"])) * kk,
            )
    kl = keys[-1]
    return list(kl["pos"]), list(kl["look"]), float(kl["fov"])


def _cam_smooth_at(keys: list[dict], f: int) -> tuple[list[float], list[float], float]:
    """Gate cam_at: gaussian smoothing sigma=2 (never across cuts) + handheld drift."""
    keys = [k for k in keys if isinstance(k.get("f"), (int, float)) and k.get("pos") and k.get("look")]
    if not keys:
        return [0.0, 1.0, 6.0], [0.0, 1.0, 0.0], 46.0
    cuts = [k["f"] for k in keys if k.get("cut")]

    def _side(g: int) -> int:
        for c in cuts:
            if f < c and g >= c:
                return c - 1
            if f >= c and g < c:
                return c
        return g

    pos, look, fov, ws = [0.0] * 3, [0.0] * 3, 0.0, 0.0
    for i in range(-4, 5):
        w = math.exp(-(i * i) / 8.0)
        pp, ll, fv = _cam_raw_at(keys, _side(f + i))
        for j in range(3):
            pos[j] += pp[j] * w
            look[j] += ll[j] * w
        fov += fv * w
        ws += w
    pos = [v / ws for v in pos]
    look = [v / ws for v in look]
    fov /= ws
    pos[0] += math.sin(f / 23) * 0.015
    pos[1] += math.sin(f / 29) * 0.012
    return pos, look, fov


def _pose_bad(pos, look, fov, solids, actor_pts, subj_ids, aspect, tags: list | None = None, alt_actor_pts: dict | None = None, lights: set | None = None, facings: dict | None = None, allow_rear: bool = False) -> int:
    """Count gate FAIL conditions for one evaluated pose (mcq CAM_SOLID/BLOCKED/HEAD_CUT/SEE)."""
    bad = 0
    if pos[1] < 0.45:
        bad += 1
        if tags is not None:
            tags.append("low")
    # CAM_SOLID: inside a solid cell or within ~0.25m of a face (box +-0.30 with margin)
    _hit = False
    for _cx in range(math.floor(pos[0] - 0.30), math.floor(pos[0] + 0.30) + 1):
        for _cy in range(math.floor(pos[1] - 0.30), math.floor(pos[1] + 0.30) + 1):
            for _cz in range(math.floor(pos[2] - 0.30), math.floor(pos[2] + 0.30) + 1):
                if (_cx, _cy, _cz) in solids:
                    _hit = True
                    break
            if _hit:
                break
        if _hit:
            break
    if _hit:
        bad += 1
        if tags is not None:
            tags.append("solid")
    # CAM_NEAR_EMISSIVE_BLOCK (preflight raw-key check): <0.85m from a glowing block centre
    if lights:
        _lhit = False
        for _cx in range(math.floor(pos[0] - 1), math.floor(pos[0] + 1) + 1):
            for _cy in range(math.floor(pos[1] - 1), math.floor(pos[1] + 1) + 1):
                for _cz in range(math.floor(pos[2] - 1), math.floor(pos[2] + 1) + 1):
                    if (_cx, _cy, _cz) in lights and math.dist(pos, (_cx + 0.5, _cy + 0.5, _cz + 0.5)) < 0.85:
                        _lhit = True
                        break
                if _lhit:
                    break
            if _lhit:
                break
        if _lhit:
            bad += 1
            if tags is not None:
                tags.append("light")
    fx, fy, fz = look[0] - pos[0], look[1] - pos[1], look[2] - pos[2]
    fl = math.sqrt(fx * fx + fy * fy + fz * fz) or 1e-6
    fx, fy, fz = fx / fl, fy / fl, fz / fl
    rx, rz = -fz, fx
    rl = math.hypot(rx, rz) or 1e-6
    rx, rz = rx / rl, rz / rl
    ux, uy, uz = -rz * fy, rz * fx - rx * fz, rx * fy
    th = math.tan(math.radians(max(5.0, min(120.0, fov))) * 0.5)
    tw = th * aspect

    def _proj(px: float, py: float, pz: float):
        dx, dy, dz = px - pos[0], py - pos[1], pz - pos[2]
        z = dx * fx + dy * fy + dz * fz
        if z <= 0.05:
            return None
        return (0.5 + (dx * rx + dz * rz) / z / tw / 2, 0.5 - (dx * ux + dy * uy + dz * uz) / z / th / 2, z)

    def _los_blocked(tx: float, ty: float, tz: float) -> bool:
        # Gate segment_hit samples every 0.05m from 0.05m to L-0.3m; 0.3m steps in
        # bake missed thin corner clips (BLOCKED at 0.6-3m that CI caught).
        dx, dy, dz = tx - pos[0], ty - pos[1], tz - pos[2]
        dl = math.sqrt(dx * dx + dy * dy + dz * dz)
        if dl <= 0.35:
            return False
        t = 0.05
        _end = dl - 0.3
        while t < _end:
            u = t / dl
            cell = (math.floor(pos[0] + dx * u), math.floor(pos[1] + dy * u), math.floor(pos[2] + dz * u))
            if cell in solids:
                return True
            t += 0.1
        return False

    def _wall_hit() -> bool:
        # Gate WALL: 45 frustum rays, FAIL when >=62% first-hit a solid within 2.0m.
        # Bake proxy: 25 rays (5x5), >=16 hits (64%) within 2.0m at 0.1m sampling.
        if not solids:
            return False
        _hits = 0
        for _u in (0.1, 0.3, 0.5, 0.7, 0.9):
            for _v in (0.1, 0.3, 0.5, 0.7, 0.9):
                _dx = fx + rx * (2 * _u - 1) * tw + ux * (1 - 2 * _v) * th
                _dy = fy + uy * (1 - 2 * _v) * th
                _dz = fz + rz * (2 * _u - 1) * tw + uz * (1 - 2 * _v) * th
                _dl = math.sqrt(_dx * _dx + _dy * _dy + _dz * _dz) or 1e-6
                _dx, _dy, _dz = _dx / _dl, _dy / _dl, _dz / _dl
                _t = 0.1
                while _t < 2.0:
                    if (math.floor(pos[0] + _dx * _t), math.floor(pos[1] + _dy * _t), math.floor(pos[2] + _dz * _t)) in solids:
                        _hits += 1
                        break
                    _t += 0.1
            if _hits >= 16:
                return True
        return _hits >= 16

    if _wall_hit():
        bad += 1
        if tags is not None:
            tags.append("wall")
    _subj_dots: list[float] = []
    _all_dots: list[float] = []
    for aid, (ap, ah) in actor_pts.items():
        if facings and aid in facings:
            _vx, _vz = pos[0] - ap[0], pos[2] - ap[2]
            _vl = math.hypot(_vx, _vz)
            if _vl >= 0.8:
                _fr = math.radians(float(facings[aid]))
                _dval = (-math.sin(_fr) * _vx + math.cos(_fr) * _vz) / _vl
                _all_dots.append(_dval)
                if aid in subj_ids:
                    _subj_dots.append(_dval)
        # CAM_INSIDE_ACTOR: camera inside the figure's cylinder (gate + preflight raw-key check)
        if math.hypot(pos[0] - ap[0], pos[2] - ap[2]) < 0.78 and (ap[1] - 0.15) <= pos[1] <= (ap[1] + ah + 0.40):
            bad += 1
            if tags is not None:
                tags.append("inactor:" + str(aid))
        if alt_actor_pts and aid in alt_actor_pts:
            _ap2, _ah2 = alt_actor_pts[aid]
            if math.hypot(pos[0] - _ap2[0], pos[2] - _ap2[2]) < 0.80 and (_ap2[1] - 0.15) <= pos[1] <= (_ap2[1] + _ah2 + 0.40):
                bad += 1
                if tags is not None:
                    tags.append("inactorAlt:" + str(aid))
        hp = _proj(ap[0], ap[1] + ah, ap[2])
        nk = _proj(ap[0], ap[1] + ah - 0.5 * min(1.0, ah / 1.8), ap[2])
        if aid in subj_ids:
            if hp is None or nk is None:
                bad += 2
                if tags is not None:
                    tags.append("behind:" + str(aid))
                continue
            hwh = 0.32 * min(1.0, ah / 1.8) / hp[2] / tw / 2
            if hp[1] < 0.002 or nk[1] > 0.998:
                bad += 1
                if tags is not None:
                    tags.append("vcuts:" + str(aid))
            if hp[0] - hwh * 0.8 < 0.002 or hp[0] + hwh * 0.8 > 0.998:
                bad += 1
                if tags is not None:
                    tags.append("scuts:" + str(aid))
            # BLOCKED: gate segment to head (0.9h) and chest (0.62h) through solids
            if _los_blocked(ap[0], ap[1] + ah * 0.9, ap[2]) or _los_blocked(ap[0], ap[1] + ah * 0.62, ap[2]):
                bad += 1
                if tags is not None:
                    tags.append("blocked:" + str(aid))
            # SEE_BLOCKED: another figure between camera and this subject's head
            hx, hy, hz = ap[0], ap[1] + ah * 0.9, ap[2]
            dx, dy, dz = hx - pos[0], hy - pos[1], hz - pos[2]
            d2 = dx * dx + dy * dy + dz * dz
            if d2 > 0.36:
                for oid, (op, oh) in actor_pts.items():
                    if oid == aid:
                        continue
                    t = ((op[0] - pos[0]) * dx + ((op[1] + oh * 0.5) - pos[1]) * dy + (op[2] - pos[2]) * dz) / d2
                    if 0.12 < t < 0.88:
                        qx, qy, qz = pos[0] + dx * t, pos[1] + dy * t, pos[2] + dz * t
                        if math.hypot(qx - op[0], qz - op[2]) < 0.5 and (op[1] - 0.05) <= qy <= (op[1] + oh + 0.25):
                            bad += 1
                            if tags is not None:
                                tags.append("between:" + str(aid))
                            break
        else:
            if hp is None or nk is None:
                continue
            if hp[1] < 0 or nk[1] > 1:
                ft = _proj(ap[0], ap[1], ap[2])
                if ft is not None:
                    hwf = 0.32 / ft[2] / tw / 2
                    hwh = 0.32 * min(1.0, ah / 1.8) / hp[2] / tw / 2
                    bx0, bx1 = min(ft[0] - hwf, hp[0] - hwh), max(ft[0] + hwf, hp[0] + hwh)
                    by0, by1 = hp[1], ft[1]
                    if not (bx1 < 0 or bx0 > 1 or by1 < 0 or by0 > 1):
                        bad += 1
                        if tags is not None:
                            tags.append("xcut:" + str(aid))
    # REAR_CAMERA_RAW (common_sense/preflight): camera behind every framed head
    # (subjects if any carry an explicit facing, else all explicit-facing actors)
    if not allow_rear:
        _chk = _subj_dots if _subj_dots else _all_dots
        if _chk and all(_d < -0.35 for _d in _chk):
            bad += 2
            if tags is not None:
                tags.append("rear")
    return bad


def _repair_cam_keys(keys, solids, winfo, cast_h, figs, part_ranges, def_subj, dur, aspect, winfo_alt=None, lights=None, _swept_once: bool = False, shot_tags=None, prop_pts=None):
    """Simulate the mcq gate's smoothed/lerped evaluation; insert re-solved keys at bad frames.

    Candidates are scored on their RAW pose first, then the best few are verified on the
    SMOOTHED path the gate actually evaluates (gaussian sigma=2 over the key sequence).
    An insertion is accepted only if it strictly reduces the bad-sample count in its
    +-6f window, so corridor threading cannot oscillate; if the final sim is worse than
    the initial one the original keys are returned unchanged.
    """
    if not keys or not winfo or dur < 4:
        return keys
    _orig_keys = [dict(k) for k in keys]

    # Per-frame memoization: every-frame detection re-evaluates the same frames
    # across rounds, verifications and segment-shift trials.
    _subj_cache: dict[int, set] = {}
    _actors_cache: dict[int, dict] = {}
    _alt_cache: dict[int, dict] = {}

    def _subj_at(f: int):
        if f in _subj_cache:
            return _subj_cache[f]
        u = f / max(1.0, dur - 1)
        part = part_ranges[-1][2] if part_ranges else {}
        for (pf0, pf1, pp) in part_ranges:
            if pf0 <= f <= pf1:
                part = pp
                break
        _v = _resolve_subj(part.get("subject", def_subj), figs, winfo, cast_h, u, aspect)[5]
        _subj_cache[f] = _v
        return _v

    def _actors_at(f: int):
        _v = _actors_cache.get(f)
        if _v is None:
            u = f / max(1.0, dur - 1)
            _v = {aid: (_eval_u(pts, u), cast_h.get(aid, 1.8)) for aid, pts in winfo.items()}
            _actors_cache[f] = _v
        return _v

    def _actors_alt_at(f: int):
        if not winfo_alt:
            return {}
        _v = _alt_cache.get(f)
        if _v is None:
            u = f / max(1.0, dur - 1)
            _v = {aid: (_eval_u(pts, u), cast_h.get(aid, 1.8)) for aid, pts in winfo_alt.items()}
            _alt_cache[f] = _v
        return _v

    def _trial_with(ks, f: int, cand: dict) -> list[dict]:
        out = []
        done = False
        for k in ks:
            if k.get("f") == f and not done:
                if k.get("cut"):
                    cand = dict(cand)
                    cand["cut"] = True
                out.append(cand)
                done = True
            else:
                out.append(k)
        if not done:
            out.append(cand)
            out.sort(key=lambda kk: kk["f"] if isinstance(kk.get("f"), (int, float)) else 0)
        return out

    _tags_set = set(shot_tags or ())

    _facings_const = {aid: float(fs["facing"]) for aid, fs in figs.items() if isinstance(fs, dict) and isinstance(fs.get("facing"), (int, float))}
    _rear_cache: dict[int, bool] = {}

    def _facings_at(f: int):
        return _facings_const

    def _allow_rear_at(f: int) -> bool:
        if f in _rear_cache:
            return _rear_cache[f]
        part = part_ranges[-1][2] if part_ranges else {}
        for (pf0, pf1, pp) in part_ranges:
            if pf0 <= f <= pf1:
                part = pp
                break
        _v = _allow_rear(str(part.get("shot") or ""), _tags_set)
        _rear_cache[f] = _v
        return _v

    def _bad_at(ks, f: int) -> int:
        _pos, _look, _fov = _cam_smooth_at(ks, f)
        return _pose_bad(_pos, _look, _fov, solids, _actors_at(f), _subj_at(f), aspect, None, None, None, _facings_at(f), _allow_rear_at(f))

    def _window_bad(ks, f: int) -> int:
        tot = 0
        for wf in range(max(0, f - 6), min(dur, f + 7)):
            tot += 1 if _bad_at(ks, wf) > 0 else 0
        return tot

    def _total_bad(ks) -> int:
        # Every frame: the gate checks every frame, and 1-2 frame clusters
        # (whip transitions, close pass-bys) hide between step-3 samples.
        tot = 0
        for f in range(dur):
            if _bad_at(ks, f) > 0:
                tot += 1
        return tot

    _cands = []
    for _dyaw in (0, 12, -12, 25, -25, 40, -40, 60, -60, 85, -85, 115, -115, 150, -150, 180):
        for _sc in (1.0, 0.82, 1.22, 1.5, 0.65, 1.9, 2.4):
            for _lift in (0.0, 0.6, 1.4, 2.8):
                for _fdv in (0.0, 8.0):
                    _cands.append((abs(_dyaw) / 60.0 + abs(math.log(_sc)) * 2.0 + _lift * 0.7 + (1.5 if _fdv else 0.0), _dyaw, _sc, _lift, _fdv))
    _cands.sort()

    _init_bad = _total_bad(keys)
    if _init_bad == 0 and not prop_pts:
        return keys

    for _round in range(14):
        _bad = [f for f in range(dur) if _bad_at(keys, f) > 0]
        if not _bad:
            break
        _clusters = []
        _cur = [_bad[0]]
        for f in _bad[1:]:
            if f - _cur[-1] <= 3:
                _cur.append(f)
            else:
                _clusters.append(_cur)
                _cur = [f]
        _clusters.append(_cur)
        _targets: list[int] = []
        for _cl in _clusters:
            _ts = _cl[::2]
            if _cl[-1] not in _ts:
                _ts.append(_cl[-1])
            _targets.extend(_ts)
        _any_accepted = False
        for f in _targets[:24]:
            if _bad_at(keys, f) == 0:
                continue
            rp, rl, rfv = _cam_raw_at(keys, f)
            _sids = _subj_at(f)
            _acts = _actors_at(f)
            _win_before = _window_bad(keys, f)
            # --- collect raw-scored candidate poses (cost order), tier A then look-blend tier B
            _pool: list[tuple[int, float, dict, int]] = []
            _clean_found = 0
            for _cost, _dyaw, _sc, _lift, _fdv in _cands:
                _dx, _dy, _dz = rp[0] - rl[0], rp[1] - rl[1], rp[2] - rl[2]
                _th = math.radians(_dyaw)
                _c, _s = math.cos(_th), math.sin(_th)
                _np = [rl[0] + (_dx * _c + _dz * _s) * _sc, rl[1] + _dy * _sc + _lift, rl[2] + (-_dx * _s + _dz * _c) * _sc]
                _b = _pose_bad(_np, rl, rfv + _fdv, solids, _acts, _sids, aspect, None, _actors_alt_at(f), lights, _facings_at(f), _allow_rear_at(f))
                _pool.append((_b, _cost, {"f": f, "pos": [round(v, 3) for v in _np], "look": [round(v, 3) for v in rl], "fov": round(rfv + _fdv, 2), "ease": "linear"}, 0, (_dyaw, _sc, _lift, _fdv)))
                if _b == 0:
                    _clean_found += 1
                    if _clean_found >= 10:
                        break

            def _tier_b_pool():
                _out = []
                _heads = [[_acts[a][0][0], _acts[a][0][1] + _acts[a][1] * 0.62, _acts[a][0][2]] for a in _sids if a in _acts]
                if not _heads:
                    return _out
                _hm = [sum(q[j] for q in _heads) / len(_heads) for j in range(3)]
                for _w in (0.5, 0.8, 1.0):
                    _nl = [rl[j] + (_hm[j] - rl[j]) * _w for j in range(3)]
                    for _dyaw2 in (0, 25, -25, 50, -50, 80, -80, 115, -115):
                        for _sc2 in (1.0, 1.35, 1.7, 0.8):
                            _dx2, _dy2, _dz2 = rp[0] - _nl[0], rp[1] - _nl[1], rp[2] - _nl[2]
                            _th2 = math.radians(_dyaw2)
                            _c2, _s2 = math.cos(_th2), math.sin(_th2)
                            _np2 = [_nl[0] + (_dx2 * _c2 + _dz2 * _s2) * _sc2, _nl[1] + _dy2 * _sc2, _nl[2] + (-_dx2 * _s2 + _dz2 * _c2) * _sc2]
                            _b2 = _pose_bad(_np2, _nl, rfv + 8.0, solids, _acts, _sids, aspect, None, _actors_alt_at(f), lights, _facings_at(f), _allow_rear_at(f))
                            _out.append((_b2, 5.0 + abs(_dyaw2) / 60.0, {"f": f, "pos": [round(v, 3) for v in _np2], "look": [round(v, 3) for v in _nl], "fov": round(rfv + 8.0, 2), "ease": "linear"}, 1, None))
                return _out

            def _verify_pool(_cand_list):
                # Rank by (window bad, target-frame bad): among window ties the
                # candidate that actually cleans the target frame must win, or
                # acceptance below discards the whole target for a tie-breaker
                # that merely shifts badness sideways.
                _bk = None
                _bw = 10 ** 9
                _bt = 1
                for _rb, _cost2, _cand, _tier, *_rest in _cand_list:
                    _trial = _trial_with(keys, f, _cand)
                    _wa = _window_bad(_trial, f)
                    _tb = 1 if _bad_at(_trial, f) > 0 else 0
                    if (_wa, _tb) < (_bw, _bt):
                        _bw, _bt, _bk = _wa, _tb, _cand
                        if _wa == 0 and _tb == 0:
                            break
                return _bk, _bw

            if not _pool:
                continue
            _best_key, _best_win = _verify_pool(sorted(_pool, key=lambda t: (t[0], t[1]))[:20])
            if _best_win >= _win_before:
                _bk2, _bw2 = _verify_pool(sorted(_tier_b_pool(), key=lambda t: (t[0], t[1]))[:10])
                if _bw2 < _best_win:
                    _best_key, _best_win = _bk2, _bw2
            if _best_win >= _win_before:
                # Triple-insertion move: a single key only pulls the gaussian-
                # smoothed path ~25% toward the candidate, so brief crossings
                # (a walker on the sightline for 1-2 frames) survive every
                # single-key trial. Apply the best tier-A fan transform at
                # f-2/f/f+2 (each about its own raw look) and accept only on a
                # strict window improvement.
                _tri_best = None
                _tri_win = _best_win
                _tri_tb = 1
                for _rb, _cost2, _cand0, _tier0, _params in sorted(_pool, key=lambda t: (t[0], t[1]))[:10]:
                    if not _params:
                        continue
                    _dyaw3, _sc3, _lift3, _fdv3 = _params
                    _th3 = math.radians(_dyaw3)
                    _c3, _s3 = math.cos(_th3), math.sin(_th3)
                    _trial3 = keys
                    for _tf in (f - 2, f, f + 2):
                        if _tf < 0 or _tf >= dur:
                            continue
                        _rp3, _rl3, _rfv3 = _cam_raw_at(keys, _tf)
                        _dx3, _dy3, _dz3 = _rp3[0] - _rl3[0], _rp3[1] - _rl3[1], _rp3[2] - _rl3[2]
                        _np3 = [_rl3[0] + (_dx3 * _c3 + _dz3 * _s3) * _sc3, _rl3[1] + _dy3 * _sc3 + _lift3, _rl3[2] + (-_dx3 * _s3 + _dz3 * _c3) * _sc3]
                        _trial3 = _trial_with(_trial3, _tf, {"f": _tf, "pos": [round(v, 3) for v in _np3], "look": [round(v, 3) for v in _rl3], "fov": round(_rfv3 + _fdv3, 2), "ease": "linear"})
                    _w3 = _window_bad(_trial3, f)
                    _tb3 = 1 if _bad_at(_trial3, f) > 0 else 0
                    if (_w3, _tb3) < (_tri_win, _tri_tb):
                        _tri_win = _w3
                        _tri_tb = _tb3
                        _tri_best = _trial3
                if _tri_best is not None and (_tri_win < _win_before or (_tri_win == _win_before and _tri_tb == 0)):
                    keys = _tri_best
                    _any_accepted = True
                    continue
            if _best_key is None or _best_win > _win_before:
                continue
            if _best_win == _win_before and _bad_at(_trial_with(keys, f, _best_key), f) > 0:
                continue
            keys = _trial_with(keys, f, _best_key)
            _any_accepted = True
        # Segment-shift move: when single-key insertions cannot beat the smoothing
        # window (whole corridor grazes a hedge/post), transform every key across
        # the bad cluster by one consistent rotate/scale/lift about its own look
        # point and keep the shift only if the extended window strictly improves.
        for _cl in _clusters:
            _c0, _c1 = _cl[0], _cl[-1]
            _win_idx = {i for i, k in enumerate(keys) if isinstance(k.get("f"), (int, float)) and _c0 - 6 <= k["f"] <= _c1 + 6}
            if not _win_idx:
                continue

            def _range_bad(ks, _a=_c0, _b=_c1):
                return sum(1 for _f in range(max(0, _a - 9), min(dur, _b + 10)) if _bad_at(ks, _f) > 0)

            _before = _range_bad(keys)
            if _before == 0:
                continue
            _best_trial = None
            _best_n = _before
            for _dyaw in (0, 15, -15, 30, -30, 50, -50, 80, -80, 120, -120, 180):
                _th = math.radians(_dyaw)
                _c, _s = math.cos(_th), math.sin(_th)
                for _sc in (0.7, 0.85, 1.0, 1.25, 1.6):
                    for _lift in (0.0, 0.8, 1.8):
                        _trial = []
                        for _i, _k in enumerate(keys):
                            if _i in _win_idx and _k.get("pos") and _k.get("look"):
                                _rl = _k["look"]
                                _dx, _dy, _dz = _k["pos"][0] - _rl[0], _k["pos"][1] - _rl[1], _k["pos"][2] - _rl[2]
                                _nk = dict(_k)
                                _nk["pos"] = [round(_rl[0] + (_dx * _c + _dz * _s) * _sc, 3), round(_rl[1] + _dy * _sc + _lift, 3), round(_rl[2] + (-_dx * _s + _dz * _c) * _sc, 3)]
                                _trial.append(_nk)
                            else:
                                _trial.append(_k)
                        _n = _range_bad(_trial)
                        if _n < _best_n:
                            _best_n = _n
                            _best_trial = _trial
                            if _n == 0:
                                break
                    if _best_n == 0:
                        break
                if _best_n == 0:
                    break
            if _best_trial is not None:
                keys = _best_trial
                _any_accepted = True
        keys.sort(key=lambda kk: kk["f"] if isinstance(kk.get("f"), (int, float)) else 0)
        _dd: list[dict] = []
        for _k in keys:
            if _dd and _dd[-1].get("f") == _k.get("f") and not _k.get("cut") and not _dd[-1].get("cut"):
                _dd[-1] = _k
            else:
                _dd.append(_k)
        keys = _dd
        if not _any_accepted:
            break
    # Raw-key sweep: preflight checks every key directly (solid cell, emissive
    # proximity, actor cylinders under BOTH walk models) — smoothed-sample
    # cleanliness alone does not guarantee key-level compliance.
    def _raw_violating(ks):
        _out = []
        for _k in ks:
            _f = _k.get("f")
            _pos = _k.get("pos")
            if not isinstance(_f, (int, float)) or not _pos:
                continue
            _ff = int(round(_f))
            _score = _pose_bad(list(_pos), list(_k.get("look") or _pos), float(_k.get("fov") or 46.0), solids, _actors_at(_ff), _subj_at(_ff), aspect, None, _actors_alt_at(_ff), lights, _facings_at(_ff), _allow_rear_at(_ff))
            if _score > 0:
                _out.append(_k)
        return _out

    _violating = _raw_violating(keys)
    if _violating:
        for _bk in _violating:
            _f = int(round(_bk["f"]))
            _rl = list(_bk.get("look") or _bk["pos"])
            _rp = list(_bk["pos"])
            _rfv = float(_bk.get("fov") or 46.0)
            _sids = _subj_at(_f)
            _acts = _actors_at(_f)
            _alt = _actors_alt_at(_f)
            _best = None
            _bestscore = 10 ** 9
            for _cost, _dyaw, _sc, _lift, _fdv in _cands:
                _dx, _dy, _dz = _rp[0] - _rl[0], _rp[1] - _rl[1], _rp[2] - _rl[2]
                _th = math.radians(_dyaw)
                _c, _s = math.cos(_th), math.sin(_th)
                _np = [_rl[0] + (_dx * _c + _dz * _s) * _sc, _rl[1] + _dy * _sc + _lift, _rl[2] + (-_dx * _s + _dz * _c) * _sc]
                _score = _pose_bad(_np, _rl, _rfv + _fdv, solids, _acts, _sids, aspect, None, _alt, lights, _facings_at(_f), _allow_rear_at(_f))
                if _score < _bestscore:
                    _bestscore = _score
                    _best = (_np, _rfv + _fdv)
                    if _score == 0:
                        break
            if _best is not None:
                _bk["pos"] = [round(v, 3) for v in _best[0]]
                _bk["fov"] = round(_best[1], 2)
        if not _swept_once:
            return _repair_cam_keys(keys, solids, winfo, cast_h, figs, part_ranges, def_subj, dur, aspect, winfo_alt, lights, True, shot_tags, prop_pts)
    # Escape polish: the main rounds only evaluate the first cheap raw-clean
    # fan candidates (cost-ordered pool breaks early), so frames whose only
    # fixes are expensive fan poses (big yaw/scale) stay stranded. Re-scan the
    # FULL fan per remaining bad frame; accept only moves that strictly reduce
    # the bad count over a +-16f window (monotonic, cannot oscillate).
    def _win16(ks, f):
        return sum(1 for _f in range(max(0, f - 16), min(dur, f + 17)) if _bad_at(ks, _f) > 0)

    def _win16_lt(ks, f, limit):
        # Count bads in +-16f window with early exit once the count reaches
        # `limit` (callers only ask "strictly fewer than before?").
        _n = 0
        for _f in range(max(0, f - 16), min(dur, f + 17)):
            if _bad_at(ks, _f) > 0:
                _n += 1
                if _n >= limit:
                    return _n
        return _n

    for _esc in range(8):
        _badf = [f for f in range(dur) if _bad_at(keys, f) > 0]
        if not _badf:
            break
        _improved = False
        for f in _badf[:10]:
            rp, rl, rfv = _cam_raw_at(keys, f)
            _sids = _subj_at(f)
            _acts = _actors_at(f)
            _alt = _actors_alt_at(f)
            _pool_e = []
            for _cost, _dyaw, _sc, _lift, _fdv in _cands:
                _dx, _dy, _dz = rp[0] - rl[0], rp[1] - rl[1], rp[2] - rl[2]
                _th = math.radians(_dyaw)
                _c, _s = math.cos(_th), math.sin(_th)
                _np = [rl[0] + (_dx * _c + _dz * _s) * _sc, rl[1] + _dy * _sc + _lift, rl[2] + (-_dx * _s + _dz * _c) * _sc]
                _b = _pose_bad(_np, rl, rfv + _fdv, solids, _acts, _sids, aspect, None, _alt, lights, _facings_at(f), _allow_rear_at(f))
                _pool_e.append((_b, _cost, _dyaw, _sc, _lift, _fdv, _np))
            _pool_e.sort(key=lambda t: (t[0], t[1]))
            _before = _win16(keys, f)
            _done = False
            # Trial EVERY raw-clean fan pose (expensive yaw/scale fixes rank
            # past any cost-ordered top-N), then the best few raw-imperfect ones.
            _trial_list = [_t for _t in _pool_e if _t[0] == 0][:240] + [_t for _t in _pool_e if _t[0] > 0][:20]
            for _b, _cost, _dyaw, _sc, _lift, _fdv, _np in _trial_list:
                _trial = _trial_with(keys, f, {"f": f, "pos": [round(v, 3) for v in _np], "look": [round(v, 3) for v in rl], "fov": round(rfv + _fdv, 2), "ease": "linear"})
                if _win16_lt(_trial, f, _before) < _before:
                    keys = _trial
                    _done = True
                    _improved = True
                    break
            if not _done:
                _seen = set()
                _ntri = 0
                for _b, _cost, _dyaw, _sc, _lift, _fdv, _np in _pool_e:
                    _pkey = (_dyaw, _sc, _lift, _fdv)
                    if _pkey in _seen:
                        continue
                    _seen.add(_pkey)
                    _ntri += 1
                    if _ntri > 24:
                        break
                    _th = math.radians(_dyaw)
                    _c, _s = math.cos(_th), math.sin(_th)
                    _trial = keys
                    for _tf in (f - 2, f, f + 2):
                        if _tf < 0 or _tf >= dur:
                            continue
                        _rp3, _rl3, _rfv3 = _cam_raw_at(keys, _tf)
                        _dx3, _dy3, _dz3 = _rp3[0] - _rl3[0], _rp3[1] - _rl3[1], _rp3[2] - _rl3[2]
                        _np3 = [_rl3[0] + (_dx3 * _c + _dz3 * _s) * _sc, _rl3[1] + _dy3 * _sc + _lift, _rl3[2] + (-_dx3 * _s + _dz3 * _c) * _sc]
                        _trial = _trial_with(_trial, _tf, {"f": _tf, "pos": [round(v, 3) for v in _np3], "look": [round(v, 3) for v in _rl3], "fov": round(_rfv3 + _fdv3, 2), "ease": "linear"})
                    if _win16_lt(_trial, f, _before) < _before:
                        keys = _trial
                        _done = True
                        _improved = True
                        break
            if _done:
                break
        if not _improved:
            break
    # Prop-framing phase (stage preflight PROP_OFFSCREEN): every narrated
    # ground prop must fall inside the frustum of at least one middle-quartile
    # camera key. Director/repair solve for actors only, so props placed at
    # fixed set anchors routinely fall out of frame (or behind the lens).
    # Try fan transforms / look-blends on the closest mid keys; accept only
    # raw-clean poses that do not increase the whole-shot bad count.
    if prop_pts:
        def _frustum(pos, look, fov, pt):
            fx, fy, fz = look[0] - pos[0], look[1] - pos[1], look[2] - pos[2]
            fl = math.sqrt(fx * fx + fy * fy + fz * fz)
            if fl < 1e-6:
                return True, 1.0, 0.0, 0.0
            fx, fy, fz = fx / fl, fy / fl, fz / fl
            rx, rz = -fz, fx
            rl = math.hypot(rx, rz)
            rx, ry, rz = (1.0, 0.0, 0.0) if rl < 1e-6 else (rx / rl, 0.0, rz / rl)
            ux, uy, uz = ry * fz - rz * fy, rz * fx - rx * fz, rx * fy - ry * fx
            px, py, pz = pt[0] - pos[0], pt[1] - pos[1], pt[2] - pos[2]
            zc = px * fx + py * fy + pz * fz
            if zc <= 0.12:
                return False, zc, 99.0, 99.0
            xc = px * rx + py * ry + pz * rz
            yc = px * ux + py * uy + pz * uz
            _ty = math.tan(math.radians(max(15.0, float(fov))) * 0.5)
            _tx = _ty * aspect
            _xr, _yr = (xc / zc) / _tx, (yc / zc) / _ty
            # Bake margin 1.20 (preflight allows 1.25): keep a cushion so
            # duration jitter / float noise cannot flip a borderline prop.
            return (abs(_xr) <= 1.20 and abs(_yr) <= 1.20), zc, _xr, _yr

        for _pt in prop_pts:
            _cks = [k for k in keys if isinstance(k.get("f"), (int, float)) and k.get("pos") and k.get("look")]
            if len(_cks) < 4:
                continue
            _mid = _cks[len(_cks) // 4: max(len(_cks) // 4 + 1, (3 * len(_cks)) // 4)]
            if any(_frustum(_k["pos"], _k["look"], float(_k.get("fov") or 46.0), _pt)[0] for _k in _mid):
                continue
            _base = _total_bad(keys)
            _scored = []
            for _k in _mid:
                _v, _zc, _xr, _yr = _frustum(_k["pos"], _k["look"], float(_k.get("fov") or 46.0), _pt)
                _scored.append((max(abs(_xr), abs(_yr)) if _zc > 0.12 else 99.0, _k))
            _scored.sort(key=lambda t: t[0])
            _try_keys = [k for _s2, k in _scored[:5]]
            _midk = _mid[len(_mid) // 2]
            if _midk not in _try_keys:
                _try_keys.append(_midk)
            _fixed = False
            _checks = 0
            for _k in _try_keys:
                if _fixed:
                    break
                _f = int(round(_k["f"]))
                _rp = list(_k["pos"])
                _rl = list(_k["look"])
                _rfv = float(_k.get("fov") or 46.0)
                _cands_p = []
                for _dyaw in (0, 15, -15, 30, -30, 50, -50, 85, -85, 115, -115, 150, -150, 180):
                    for _sc2 in (1.0, 1.3, 1.7, 2.2):
                        for _lift in (0.0, 0.8):
                            for _fdv in (0.0, 10.0):
                                _th = math.radians(_dyaw)
                                _c, _s = math.cos(_th), math.sin(_th)
                                _dx, _dy, _dz = _rp[0] - _rl[0], _rp[1] - _rl[1], _rp[2] - _rl[2]
                                _np = [_rl[0] + (_dx * _c + _dz * _s) * _sc2, _rl[1] + _dy * _sc2 + _lift, _rl[2] + (-_dx * _s + _dz * _c) * _sc2]
                                _cands_p.append((abs(_dyaw) / 60.0 + abs(math.log(_sc2)) * 2.0 + _lift * 0.7 + (1.5 if _fdv else 0.0), _np, list(_rl), _rfv + _fdv, ("fan", _dyaw, _sc2, _lift, _fdv)))
                for _w in (0.35, 0.55, 0.8, 1.0):
                    _nl = [_rl[j] + (_pt[j] - _rl[j]) * _w for j in range(3)]
                    for _sc2 in (1.0, 1.3, 1.7):
                        for _fdv in (0.0, 10.0):
                            _np = [_nl[j] + (_rp[j] - _rl[j]) * _sc2 for j in range(3)]
                            _cands_p.append((3.0 + _w + abs(math.log(_sc2)) * 2.0 + (1.5 if _fdv else 0.0), _np, _nl, _rfv + _fdv, ("blend", _w, _sc2, _fdv)))
                _cands_p.sort(key=lambda t: t[0])
                # Comfort first: among raw-clean + visible candidates prefer
                # props well inside the frustum (normalized <=1.0) over ones
                # grazing the 1.25 preflight margin.
                _okc = []
                for _costp, _np, _nl, _nfv, _how in _cands_p:
                    _vis, _zc2, _xr2, _yr2 = _frustum(_np, _nl, _nfv, _pt)
                    if not _vis:
                        continue
                    if _pose_bad(_np, _nl, _nfv, solids, _actors_at(_f), _subj_at(_f), aspect, None, _actors_alt_at(_f), lights, _facings_at(_f), _allow_rear_at(_f)) > 0:
                        continue
                    _sc3 = max(abs(_xr2), abs(_yr2))
                    _okc.append((0 if _sc3 <= 1.0 else 1, _sc3, _costp, _np, _nl, _nfv, _how))
                _okc.sort(key=lambda t: (t[0], t[1], t[2]))
                for _bkt, _scorep, _costp, _np, _nl, _nfv, _how in _okc:
                    if _fixed or _checks >= 20:
                        break
                    _checks += 1
                    _cand = {"f": _f, "pos": [round(v, 3) for v in _np], "look": [round(v, 3) for v in _nl], "fov": round(_nfv, 2), "ease": "linear"}
                    _trial = _trial_with(keys, _f, _cand)
                    if _total_bad(_trial) <= _base:
                        keys = _trial
                        _fixed = True
                        break
                    _trial3 = _trial
                    for _tf in (_f - 2, _f + 2):
                        if _tf < 0 or _tf >= dur:
                            continue
                        _rp3, _rl3, _rfv3 = _cam_raw_at(keys, _tf)
                        if _how[0] == "fan":
                            _dyaw, _sc2, _lift, _fdv = _how[1], _how[2], _how[3], _how[4]
                            _th = math.radians(_dyaw)
                            _c, _s = math.cos(_th), math.sin(_th)
                            _dx, _dy, _dz = _rp3[0] - _rl3[0], _rp3[1] - _rl3[1], _rp3[2] - _rl3[2]
                            _np3 = [_rl3[0] + (_dx * _c + _dz * _s) * _sc2, _rl3[1] + _dy * _sc2 + _lift, _rl3[2] + (-_dx * _s + _dz * _c) * _sc2]
                            _nl3, _nfv3 = list(_rl3), _rfv3 + _fdv
                        else:
                            _w, _sc2, _fdv = _how[1], _how[2], _how[3]
                            _nl3 = [_rl3[j] + (_pt[j] - _rl3[j]) * _w for j in range(3)]
                            _np3 = [_nl3[j] + (_rp3[j] - _rl3[j]) * _sc2 for j in range(3)]
                            _nfv3 = _rfv3 + _fdv
                        _trial3 = _trial_with(_trial3, _tf, {"f": _tf, "pos": [round(v, 3) for v in _np3], "look": [round(v, 3) for v in _nl3], "fov": round(_nfv3, 2), "ease": "linear"})
                    if _total_bad(_trial3) <= _base:
                        keys = _trial3
                        _fixed = True
                        break
    keys.sort(key=lambda kk: kk["f"] if isinstance(kk.get("f"), (int, float)) else 0)
    # Cut-marking pass: repair insertions can leave a zigzag (far-apart poses
    # 1-2f apart) whose gaussian blend path grazes a solid corner that
    # neither endpoint touches — grouped fan transforms cannot fix a missing
    # cut. Where consecutive keys jump >= 2.5m in XZ with no cut flag, mark
    # the arrival key as a whip-style cut when that does not increase the
    # whole-shot bad count (gate cam_at clamps smoothing at cuts, so the
    # fictional blend path disappears).
    _cb = _total_bad(keys)
    if _cb > 0:
        for _i in range(1, len(keys)):
            _a, _b = keys[_i - 1], keys[_i]
            if _b.get("cut") or not (isinstance(_b.get("f"), (int, float)) and _a.get("pos") and _b.get("pos")):
                continue
            if math.hypot(_b["pos"][0] - _a["pos"][0], _b["pos"][2] - _a["pos"][2]) < 2.5:
                continue
            _nb = dict(_b)
            _nb["cut"] = True
            _trial = keys[:_i] + [_nb] + keys[_i + 1:]
            _tb = _total_bad(_trial)
            if _tb < _cb:
                keys = _trial
                _cb = _tb
                if _cb == 0:
                    break
    keys.sort(key=lambda kk: kk["f"] if isinstance(kk.get("f"), (int, float)) else 0)
    if _total_bad(keys) > _init_bad and not _raw_violating(_orig_keys):
        return _orig_keys
    return keys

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
    _fwd_by_aid: dict[str, tuple[float, float]] = {}
    for _fa, _ffs in figs.items():
        if isinstance(_ffs, dict) and isinstance(_ffs.get("facing"), (int, float)):
            _fyaw = math.radians(float(_ffs["facing"]))
            _fwd_by_aid[_fa] = (-math.sin(_fyaw), math.cos(_fyaw))
    _rear_ok = stype in _REAR_PRESETS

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
        _sdots: list[float] = []
        _adots: list[float] = []
        for _ap_map in actor_pts_list:
            for _aid, (_ap, _ah) in _ap_map.items():
                if _aid in _fwd_by_aid:
                    _vx, _vz = cpos[0] - _ap[0], cpos[2] - _ap[2]
                    _vl = math.hypot(_vx, _vz)
                    if _vl >= 0.8:
                        _fx2, _fz2 = _fwd_by_aid[_aid]
                        _dv = (_fx2 * _vx + _fz2 * _vz) / _vl
                        _adots.append(_dv)
                        if _aid in subj_ids:
                            _sdots.append(_dv)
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
                    elif _hp[1] < 0.05 or _nk[1] > 0.95:
                        _sv += 0.25
                    if _hp[0] - _hwh * 0.8 < 0 or _hp[0] + _hwh * 0.8 > 1:
                        _sv += 1.0
                    elif _hp[0] - _hwh * 0.8 < 0.05 or _hp[0] + _hwh * 0.8 > 0.95:
                        _sv += 0.25
                elif _top_cut:
                    _ft = _proj(_ap[1])
                    if _ft is not None:
                        _hwf = 0.32 / _ft[2] / _tw / 2
                        _bx0, _bx1 = min(_ft[0] - _hwf, _hp[0] - _hwh), max(_ft[0] + _hwf, _hp[0] + _hwh)
                        _by0, _by1 = _hp[1], _ft[1]
                        if not (_bx1 < 0 or _bx0 > 1 or _by1 < 0 or _by0 > 1):
                            _ov += 1.0
                    # Gate subjects include actor-slot companions (two-shots frame both
                    # figures); extras chained from a previous shot's end queue here too
                    # and their top-cuts fail the gate. Weight off-subject actors at 1.0
                    # per head/neck cut plus 0.5 per side cut while overlapping the frame.
                    else:
                        _ov += 0.75
        if not _rear_ok:
            _chk2 = _sdots if _sdots else _adots
            if _chk2 and all(_d < -0.35 for _d in _chk2):
                _sv += 2.0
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

    _cues: dict[str, str] = {}
    _nar = proj_dir / "narration.md"
    if _nar.is_file():
        for _line in _nar.read_text(encoding="utf-8", errors="replace").splitlines():
            _m = re.match(r"^\s*\[(\d+[A-Za-z]?)\]\s+(.+)$", _line.strip())
            if _m:
                _cues[_m.group(1)] = _m.group(2).strip()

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
            part_ranges: list[tuple[int, int, dict]] = []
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
                part_ranges.append((f0, f1, part))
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
                raw["cam"] = _repair_cam_keys(dedup, solids, winfo, cast_h, figs, part_ranges, def_subj, dur, aspect, winfo_alt, lights, shot_tags={str(t).lower() for t in (raw.get("tags") or [])}, prop_pts=_narrated_prop_points(sp, _cues.get(str(sid), "")))
                baked += 1

        for aid, pts in winfo.items():
            _ep = _walk_end_pt(figs.get(aid) or {}, prev_pos, aid)
            prev_pos[aid] = list(_ep) if _ep is not None else list(pts[-1])
        for aid, pts in winfo_alt.items():
            prev_pos_alt[aid] = list(pts[-1])

    if baked:
        ak_path.write_text(json.dumps(ak, indent=1) + "\n", encoding="utf-8")
    return baked
