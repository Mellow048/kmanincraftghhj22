"""mcshort.cam_director: Narration-locked constant-motion camera engine ported from Sketch_Engine (story_compiler.js).

Every shot targets a live subject (`actorId`, `face:<id>`, `two:<a,b>`, or world point `[x,y,z]` / spot) using
portrait-safe fraction-of-height framing (`SIZE_FRAC`), spherical relative coordinates `(azimuth, elevation, size,
fov, headroom, lead)` around the subject's facing, directional SLERP + arc blending (`mixPose`) out of the previous
shot's live pose so there are 0 unintended cuts, and optional `@word` `reveal` snap-zooms landing 0.3-0.6s early.
"""
from __future__ import annotations

import json
import math
from mcshort import core
from mcshort.core import EASE, F, N, cam

EMISSIVE_BLOCKS = frozenset({
    "lantern", "soul_lantern", "glowstone", "sea_lantern",
    "jack_o_lantern", "shroomlight", "redstone_lamp", "end_rod",
})
_EMISSIVE_CACHE: dict[tuple[str, int], set[tuple[int, int, int]]] = {}


def _load_emissive_cells(set_id: str | None) -> set[tuple[int, int, int]]:
    """Load emissive block coordinates from sets/<set_id>.voxel.json (cached by path + mtime)."""
    if not set_id or not getattr(core, "SETS", None):
        return set()
    vf = core.SETS / f"{set_id}.voxel.json"
    if not vf.is_file():
        return set()
    try:
        key = (str(vf), vf.stat().st_mtime_ns)
        if key in _EMISSIVE_CACHE:
            return _EMISSIVE_CACHE[key]
        vd = json.loads(vf.read_text(encoding="utf-8"))
        pal = vd.get("palette") or {}
        out: set[tuple[int, int, int]] = set()
        for op in vd.get("ops") or []:
            blk = op.get("block")
            if blk is None:
                continue
            name = str(pal.get(blk, blk)).split("[")[0].replace("minecraft:", "")
            if name not in EMISSIVE_BLOCKS:
                continue
            if op.get("op") == "block":
                at = op.get("at")
                if isinstance(at, list) and len(at) >= 3:
                    out.add((int(at[0]), int(at[1]), int(at[2])))
            elif op.get("op") == "fill":
                a, b = op.get("from") or [], op.get("to") or []
                if len(a) >= 3 and len(b) >= 3:
                    for y in range(min(int(a[1]), int(b[1])), max(int(a[1]), int(b[1])) + 1):
                        for z in range(min(int(a[2]), int(b[2])), max(int(a[2]), int(b[2])) + 1):
                            for x in range(min(int(a[0]), int(b[0])), max(int(a[0]), int(b[0])) + 1):
                                out.add((x, y, z))
        _EMISSIVE_CACHE[key] = out
        return out
    except Exception:
        return set()


def _near_emissive(pt, light_cells: set | None, min_dist: float = 0.80) -> bool:
    """Return True when camera position sits <0.80m from an emissive lantern/glowstone block (prevents whiteout glare)."""
    if not light_cells:
        return False
    px, py, pz = float(pt[0]), float(pt[1]), float(pt[2])
    md2 = float(min_dist) * float(min_dist)
    for lx, ly, lz in light_cells:
        dx, dy, dz = px - (lx + 0.5), py - (ly + 0.5), pz - (lz + 0.5)
        if dx * dx + dy * dy + dz * dz < md2:
            return True
    return False


def _subject_actor_ids(subj) -> set[str]:
    if isinstance(subj, str):
        if subj.startswith("face:"):
            return {subj[5:].strip()}
        if subj.startswith(("two:", "group:")):
            return {x.strip() for x in subj.split(":", 1)[1].split(",") if x.strip()}
        return {subj.strip()}
    if isinstance(subj, dict) and isinstance(subj.get("targets"), (list, tuple)):
        return {str(it).strip() for it in subj["targets"] if isinstance(it, str) and it.strip()}
    return set()


def _sightline_actor_blocked(pos, target_pt, f: float, keys: dict, heights: dict, set_mobs: dict, exclude_ids: set[str] | None = None, radius: float = 0.54) -> bool:
    """Return True if any non-subject actor cylinder sits between camera `pos` and `target_pt`."""
    rx, ry, rz = float(target_pt[0]) - float(pos[0]), float(target_pt[1]) - float(pos[1]), float(target_pt[2]) - float(pos[2])
    rlen2 = rx * rx + ry * ry + rz * rz
    if rlen2 <= 0.25:
        return False
    excl = exclude_ids or set()
    for fid in set(keys) | set(set_mobs):
        if fid in excl:
            continue
        st = _actor_state(fid, f, keys, heights, set_mobs)
        if not st or st.get("hidden"):
            continue
        ax, ay, az = st["at"]
        h = st.get("h", 1.8)
        tt = ((ax - pos[0]) * rx + ((ay + h * 0.55) - pos[1]) * ry + (az - pos[2]) * rz) / rlen2
        if 0.12 < tt < 0.88:
            qx, qy, qz = pos[0] + tt * rx, pos[1] + tt * ry, pos[2] + tt * rz
            if (ay - 0.05) <= qy <= (ay + h + 0.25) and math.hypot(qx - ax, qz - az) < radius:
                return True
    return False

DEG = math.pi / 180.0
ASPECT = 9.0 / 16.0
FPS = 30.0
EYE = 0.89


def _aspect() -> float:
    return float(getattr(core, "ASPECT", ASPECT))

SIZE_FRAC = {
    "wide": 0.40,
    "full": 0.58,
    "medium": 0.88,
    "close": 1.18,
    "ecu": 1.45,
}

# Camera over-zoom protection. `q = size_frac * 2 * tan(fov/2)` is proportional to
# 1/distance (subject height cancels), so q1/q0 is the zoom-in ratio across one camera part.
# Normal shots may not tighten more than 1.45x; the hook/first 3s is capped tighter (1.40x)
# and may not open/end in close/ECU framing unless the spec explicitly opts out via
# `"allow_zoom": true` (or `"allowOverzoom": true` / `"zoom_clamp": false`).
MAX_ZOOM_IN_RATIO = 1.45
HOOK_MAX_ZOOM_IN_RATIO = 1.40
HOOK_MAX_SIZE_FRAC = 0.90
HOOK_MIN_FOV = 34.0


def _size_frac(v) -> float:
    return SIZE_FRAC.get(v, 0.58) if isinstance(v, str) else float(v)


def _zoom_q(size, fov) -> float:
    return max(0.15, _size_frac(size)) * 2.0 * math.tan(max(10.0, float(fov)) * DEG * 0.5)


def _allow_zoom(spec: dict) -> bool:
    if not isinstance(spec, dict):
        return False
    return bool(
        spec.get("allow_zoom")
        or spec.get("allowOverzoom")
        or spec.get("zoomClamp") is False
        or spec.get("zoom_clamp") is False
    )


def clamp_part_zoom(part: dict, is_hook: bool = False) -> dict:
    """Clamp one expanded camera part so it cannot rush into an unreadable over-zoom."""
    if _allow_zoom(part):
        return part
    p = dict(part)
    if is_hook:
        f0 = _size_frac(p.get("size0", "full"))
        f1 = _size_frac(p.get("size1", "full"))
        if f0 > HOOK_MAX_SIZE_FRAC:
            p["size0"] = HOOK_MAX_SIZE_FRAC
        if f1 > HOOK_MAX_SIZE_FRAC:
            p["size1"] = HOOK_MAX_SIZE_FRAC
        if float(p.get("fov0", 44.0)) < HOOK_MIN_FOV:
            p["fov0"] = HOOK_MIN_FOV
        if float(p.get("fov1", p.get("fov0", 44.0))) < HOOK_MIN_FOV:
            p["fov1"] = HOOK_MIN_FOV
    q0 = _zoom_q(p.get("size0", "full"), p.get("fov0", 44.0))
    q1 = _zoom_q(p.get("size1", "full"), p.get("fov1", 44.0))
    cap = HOOK_MAX_ZOOM_IN_RATIO if is_hook else MAX_ZOOM_IN_RATIO
    if q0 > 1e-9 and q1 / q0 > cap + 1e-6:
        q1_max = q0 * cap
        tan_h = math.tan(max(10.0, float(p.get("fov1", 44.0))) * DEG * 0.5)
        frac_new = q1_max / max(1e-6, 2.0 * tan_h)
        # floor (not round) so the emitted size1 never exceeds the cap after serialization
        p["size1"] = max(0.20, math.floor(frac_new * 10000.0) / 10000.0)
    return p


def zoom_audit(raw_cam: dict, is_hook: bool = True) -> list[str]:
    """Pure spec audit used by preflight's HOOK_OVERZOOM gate (no project state needed)."""
    c = raw_cam if isinstance(raw_cam, dict) else {}
    if _allow_zoom(c):
        return []
    raw_parts = [p for p in (c.get("shots") or []) if isinstance(p, dict)]
    if not raw_parts:
        raw_parts = [c]
    out: list[str] = []
    for i, rp in enumerate(raw_parts):
        if _allow_zoom(rp):
            continue
        p = _expand_spec(rp, "hero", camera_style="in-this-town")
        label = f"cam.shots[{i}]" if len(raw_parts) > 1 and "shots" in c else "cam"
        f0 = _size_frac(p.get("size0", "full"))
        f1 = _size_frac(p.get("size1", "full"))
        fov0 = float(p.get("fov0", 44.0))
        fov1 = float(p.get("fov1", fov0))
        q0 = _zoom_q(p.get("size0", "full"), fov0)
        q1 = _zoom_q(p.get("size1", "full"), fov1)
        ratio = q1 / q0 if q0 > 1e-9 else 1.0
        if is_hook and (f0 > HOOK_MAX_SIZE_FRAC + 1e-6 or f1 > HOOK_MAX_SIZE_FRAC + 1e-6):
            out.append(
                f"{label} frames hook at size frac {max(f0, f1):.2f} (>{HOOK_MAX_SIZE_FRAC:.2f} close/ECU cap) — "
                "keep the first 3s readable with full/medium framing (or opt in with cam allow_zoom:true for an intentional closeup)"
            )
        if is_hook and min(fov0, fov1) < HOOK_MIN_FOV - 1e-6:
            out.append(
                f"{label} narrows hook lens to fov {min(fov0, fov1):.0f}° (<{HOOK_MIN_FOV:.0f}°) — "
                "widen the hook lens (or set cam allow_zoom:true if intentionally tight)"
            )
        cap = HOOK_MAX_ZOOM_IN_RATIO if is_hook else MAX_ZOOM_IN_RATIO
        if ratio > cap + 0.015:
            out.append(
                f"{label} zooms in {ratio:.2f}x (>{cap:.2f}x {'hook' if is_hook else ''} cap) — "
                "reduce sizeTo or widen fovTo (or set cam allow_zoom:true for an intentional snap)"
            )
    return out

MOVES = {
    "track":        {"size0": "full",   "size1": "full",   "az0": -14, "az1": 24,  "el0": 6,  "el1": 3,   "fov0": 46, "fov1": 42, "blend": 0.18, "ease": "linear",   "arc": 0.04},
    "orbit":        {"size0": "full",   "size1": "full",   "az0": -28, "az1": 28,  "el0": 8,  "el1": 4,   "fov0": 48, "fov1": 41, "blend": 0.20, "ease": "linear",   "arc": 0.08},
    "push":         {"size0": "full",   "size1": "medium", "az0": 22,  "az1": 4,   "el0": 6,  "el1": 2,   "fov0": 48, "fov1": 39, "blend": 0.18, "ease": "cubicOut", "arc": 0.09},
    "low_hero":     {"size0": "full",   "size1": "full",   "az0": 24,  "az1": -4,  "el0": 0,  "el1": -10, "fov0": 45, "fov1": 38, "blend": 0.20, "ease": "linear",   "arc": 0.09},
    "snap_zoom":    {"size0": "full",   "size1": "medium", "az0": 18,  "az1": 2,   "el0": 5,  "el1": 1,   "fov0": 46, "fov1": 37, "blend": 0.16, "ease": "expoOut",  "arc": 0.0},
    "crane":        {"size0": "wide",   "size1": "full",   "az0": 24,  "az1": -18, "el0": 28, "el1": 8,   "fov0": 52, "fov1": 44, "blend": 0.20, "ease": "linear",   "arc": 0.08},
    "whip":         {"size0": "full",   "size1": "full",   "az0": -16, "az1": 36,  "el0": 6,  "el1": 4,   "fov0": 48, "fov1": 44, "blend": 0.14, "ease": "expoOut",  "arc": 0.0},
    "hold":         {"size0": "full",   "size1": "full",   "az0": 10,  "az1": 20,  "el0": 5,  "el1": 4,   "fov0": 45, "fov1": 42, "blend": 0.18, "ease": "linear",   "arc": 0.0},
    "pull_back":    {"size0": "medium", "size1": "wide",   "az0": 18,  "az1": -18, "el0": 4,  "el1": 14,  "fov0": 40, "fov1": 52, "blend": 0.20, "ease": "cubicOut", "arc": 0.07},
    "face_closeup": {"size0": "medium", "size1": "close",  "az0": 16,  "az1": -12, "el0": 3,  "el1": -1,  "fov0": 44, "fov1": 38, "blend": 0.16, "ease": "cubicOut", "arc": 0.04, "headroom": 0.19},
    "cut":          {"size0": "full",   "size1": "full",   "az0": 14,  "az1": 14,  "el0": 5,  "el1": 5,   "fov0": 44, "fov1": 44, "blend": 0.0,  "ease": "linear",   "arc": 0.0},
}

SHOT_PRESETS = {
    "establishing":     {"move": "orbit",        "size": "wide",   "sizeTo": "full",   "azimuth": -28, "azimuthTo": -2,  "elevation": 16, "elevationTo": 6,  "fov": 54, "fovTo": 46, "headroom": 0.22},
    "wide":             {"move": "orbit",        "size": "wide",   "sizeTo": "full",   "azimuth": -24, "azimuthTo": 22,  "elevation": 12, "elevationTo": 5,  "fov": 52, "fovTo": 44, "headroom": 0.25},
    "three_quarter":    {"move": "push",         "size": "full",   "sizeTo": "medium", "azimuth": -28, "azimuthTo": -6,  "elevation": 6,  "elevationTo": 2,  "fov": 46, "fovTo": 39, "headroom": 0.20},
    "medium":           {"move": "track",        "size": "full",   "sizeTo": "medium", "azimuth": -20, "azimuthTo": 20,  "elevation": 5,  "elevationTo": 2,  "fov": 46, "fovTo": 39, "headroom": 0.20},
    "closeup":          {"move": "push",         "size": "medium", "sizeTo": "close",  "azimuth": -18, "azimuthTo": 14,  "elevation": 3,  "elevationTo": -1, "fov": 44, "fovTo": 37, "headroom": 0.19},
    "face_closeup":     {"move": "face_closeup", "size": "medium", "sizeTo": "close",  "azimuth": 16,  "azimuthTo": -12, "elevation": 3,  "elevationTo": -1, "fov": 44, "fovTo": 37, "headroom": 0.19},
    "reaction_closeup": {"move": "push",         "size": "medium", "sizeTo": "close",  "azimuth": -16, "azimuthTo": 10,  "elevation": 3,  "elevationTo": -1, "fov": 42, "fovTo": 36, "headroom": 0.19},
    "quote_punch":      {"move": "snap_zoom",    "size": "full",   "sizeTo": "medium", "azimuth": 28,  "azimuthTo": 10,  "elevation": 8,  "elevationTo": 5,  "fov": 45, "fovTo": 37, "headroom": 0.18, "ease": "expoOut"},
    "punch_in":         {"move": "snap_zoom",    "size": "medium", "sizeTo": "close",  "azimuth": 0,   "azimuthTo": 0,   "elevation": 4,  "elevationTo": 2,  "fov": 48, "fovTo": 34, "headroom": 0.14, "ease": "expoOut"},
    "gag_snap":         {"move": "snap_zoom",    "size": "medium", "sizeTo": "close",  "azimuth": 6,   "azimuthTo": 0,   "elevation": 3,  "elevationTo": 1,  "fov": 46, "fovTo": 32, "headroom": 0.12, "ease": "expoOut"},
    "tilt_up":          {"move": "push",         "size": "full",   "sizeTo": "full",   "azimuth": 0,   "azimuthTo": 0,   "elevation": -8, "elevationTo": 26, "fov": 48, "fovTo": 48, "headroom": 0.16, "ease": "cubicOut"},
    "tilt_drop":        {"move": "crane",        "size": "wide",   "sizeTo": "medium", "azimuth": 0,   "azimuthTo": 0,   "elevation": 30, "elevationTo": 2,  "fov": 50, "fovTo": 44, "headroom": 0.16, "ease": "expoOut"},
    "ecu_eye":          {"move": "hold",         "size": "close",  "sizeTo": "ecu",    "azimuth": 8,   "azimuthTo": -8,  "elevation": 2,  "elevationTo": 0,  "fov": 36, "fovTo": 30, "headroom": 0.16},
    "two_shot":         {"move": "orbit",        "size": "full",   "sizeTo": "full",   "azimuth": -24, "azimuthTo": 22,  "elevation": 6,  "elevationTo": 3,  "fov": 48, "fovTo": 41, "headroom": 0.26},
    "prop_closeup":     {"move": "push",         "size": "full",   "sizeTo": "medium", "azimuth": 16,  "azimuthTo": -8,  "elevation": 10, "elevationTo": 4,  "fov": 46, "fovTo": 39, "headroom": 0.20},
    "over_shoulder":    {"move": "orbit",        "size": "full",   "sizeTo": "medium", "azimuth": 134, "azimuthTo": 118, "elevation": 6,  "elevationTo": 3,  "fov": 46, "fovTo": 39, "headroom": 0.18},
    "ots_left":         {"move": "orbit",        "size": "full",   "sizeTo": "medium", "azimuth": 136, "azimuthTo": 120, "elevation": 6,  "elevationTo": 3,  "fov": 46, "fovTo": 39, "headroom": 0.18},
    "ots_right":        {"move": "orbit",        "size": "full",   "sizeTo": "medium", "azimuth": -136,"azimuthTo": -120,"elevation": 6,  "elevationTo": 3,  "fov": 46, "fovTo": 39, "headroom": 0.18},
    "ots_dialogue":     {"move": "orbit",        "size": "full",   "sizeTo": "medium", "azimuth": 134, "azimuthTo": 116, "elevation": 7,  "elevationTo": 3,  "fov": 46, "fovTo": 39, "headroom": 0.18},
    "hero":             {"move": "low_hero",     "size": "full",   "sizeTo": "medium", "azimuth": 24,  "azimuthTo": 4,   "elevation": -2, "elevationTo": -9, "fov": 44, "fovTo": 37, "headroom": 0.18},
    "low_angle":        {"move": "low_hero",     "size": "full",   "sizeTo": "medium", "azimuth": -24, "azimuthTo": -4,  "elevation": -4, "elevationTo": -11,"fov": 44, "fovTo": 37, "headroom": 0.18},
    "sky_jump":         {"move": "low_hero",     "size": "wide",   "sizeTo": "full",   "azimuth": -20, "azimuthTo": 16,  "elevation": -14,"elevationTo": -6, "fov": 50, "fovTo": 42, "headroom": 0.28},
    "high_angle":       {"move": "crane",        "size": "wide",   "sizeTo": "full",   "azimuth": -26, "azimuthTo": 18,  "elevation": 34, "elevationTo": 18, "fov": 52, "fovTo": 44, "headroom": 0.24},
    "dutch":            {"move": "push",         "size": "medium", "sizeTo": "close",  "azimuth": -18, "azimuthTo": 10,  "elevation": 5,  "elevationTo": 1,  "fov": 48, "fovTo": 40, "headroom": 0.20, "roll": -6, "rollTo": -9},
    "follow_rear":      {"move": "track",        "size": "full",   "sizeTo": "medium", "azimuth": 156, "azimuthTo": 176, "elevation": 10, "elevationTo": 5,  "fov": 48, "fovTo": 41, "headroom": 0.20},
    "lead_front":       {"move": "track",        "size": "full",   "sizeTo": "medium", "azimuth": -18, "azimuthTo": 18,  "elevation": 5,  "elevationTo": 1,  "fov": 46, "fovTo": 39, "headroom": 0.20},
    "ground_level":     {"move": "track",        "size": "wide",   "sizeTo": "full",   "azimuth": -24, "azimuthTo": 18,  "elevation": -10,"elevationTo": -5, "fov": 50, "fovTo": 42, "headroom": 0.26},
    "overhead":         {"move": "crane",        "size": "wide",   "sizeTo": "wide",   "azimuth": -14, "azimuthTo": 18,  "elevation": 58, "elevationTo": 44, "fov": 54, "fovTo": 48, "headroom": 0.26},
    "birds_eye":        {"move": "crane",        "size": "wide",   "sizeTo": "wide",   "azimuth": -18, "azimuthTo": 18,  "elevation": 70, "elevationTo": 50, "fov": 52, "fovTo": 45, "headroom": 0.26},
    "crane_dive":       {"move": "crane",        "size": "wide",   "sizeTo": "full",   "azimuth": -22, "azimuthTo": 18,  "elevation": 64, "elevationTo": 12, "fov": 54, "fovTo": 44, "headroom": 0.24},
    "static_lock":      {"move": "hold",         "size": "medium", "sizeTo": "medium", "azimuth": 14,  "azimuthTo": 14,  "elevation": 4,  "elevationTo": 4,  "fov": 42, "fovTo": 42, "headroom": 0.20},
    "dolly_zoom":       {"move": "push",         "size": "full",   "sizeTo": "medium", "azimuth": 14,  "azimuthTo": -12, "elevation": 3,  "elevationTo": -1, "fov": 54, "fovTo": 37, "headroom": 0.19},
    "whip_pan":         {"move": "whip",         "size": "full",   "sizeTo": "full",   "azimuth": 18,  "azimuthTo": 72,  "elevation": 4,  "elevationTo": 4,  "fov": 48, "fovTo": 44, "headroom": 0.22, "ease": "expoIn", "blur": True},
    "dolly_focus":      {"move": "orbit",        "size": "full",   "sizeTo": "medium", "azimuth": -28, "azimuthTo": 20,  "elevation": 9,  "elevationTo": 2,  "fov": 48, "fovTo": 38, "headroom": 0.18},
    "spot_distant":     {"move": "orbit",        "size": "wide",   "sizeTo": "medium", "azimuth": -24, "azimuthTo": 16,  "elevation": 16, "elevationTo": 5,  "fov": 54, "fovTo": 36, "headroom": 0.20, "blend": 0.65},
    "macro_wide":       {"move": "orbit",        "size": "wide",   "sizeTo": "wide",   "azimuth": -24, "azimuthTo": 20,  "elevation": 20, "elevationTo": 9,  "fov": 58, "fovTo": 48, "headroom": 0.24},
    "macro_spectacle":  {"move": "crane",        "size": "wide",   "sizeTo": "full",   "azimuth": -28, "azimuthTo": 22,  "elevation": 28, "elevationTo": 10, "fov": 58, "fovTo": 46, "headroom": 0.22},
    "pull_back":        {"move": "pull_back",    "size": "medium", "sizeTo": "wide",   "azimuth": 18,  "azimuthTo": -18, "elevation": 4,  "elevationTo": 14, "fov": 40, "fovTo": 52, "headroom": 0.22},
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


def _roll_up(fvec, roll_deg: float):
    if abs(roll_deg) < 1e-3:
        return None
    fwd = _norm(fvec)
    world_up = [0.0, 1.0, 0.0] if abs(fwd[1]) < 0.96 else [0.0, 0.0, -1.0]
    right = _norm(_cross(fwd, world_up))
    up0 = _norm(_cross(right, fwd))
    r = roll_deg * DEG
    return _norm(_add(_mul(up0, math.cos(r)), _mul(right, math.sin(r))))


def _aim_pose(pos, tgt, fov: float, aspect: float, x_ndc: float, y_ndc: float, roll_deg: float = 0.0):
    """Exact port of Sketch_Engine aimPose: place target point T at screen NDC (x_ndc, y_ndc)."""
    dh = _sub(tgt, pos)
    tan_h = math.tan(fov * DEG * 0.5)
    ph = math.atan2(dh[1], math.hypot(dh[0], dh[2]))
    yh = math.atan2(dh[0], dh[2])
    pitch = ph - math.atan(y_ndc * tan_h)
    pitch = _clamp(pitch, -1.42, 1.42)
    yaw = yh + math.atan(x_ndc * tan_h * aspect)
    fvec = [math.sin(yaw) * math.cos(pitch), math.sin(pitch), math.cos(yaw) * math.cos(pitch)]
    res = {"pos": list(pos), "look": _add(pos, _mul(fvec, 10.0)), "fov": float(fov),
           "tgt": list(tgt), "xndc": float(x_ndc), "yndc": float(y_ndc), "roll": float(roll_deg)}
    up = _roll_up(fvec, roll_deg)
    if up:
        res["up"] = up
    return res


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
        roll_d = _lerp(a.get("roll", 0.0), b.get("roll", 0.0), w)
        return _aim_pose(pos, tgt, fov, _aspect(), x_ndc, y_ndc, roll_d)
    ya = math.atan2(da[0], da[2])
    yb = math.atan2(db[0], db[2])
    dy = ((yb - ya + math.pi) % (2.0 * math.pi)) - math.pi
    yaw = ya + dy * w
    pa = math.asin(_clamp(da[1], -0.99, 0.99))
    pb = math.asin(_clamp(db[1], -0.99, 0.99))
    pitch = _clamp(_lerp(pa, pb, w), -1.35, 1.35)
    vdir = [math.sin(yaw) * math.cos(pitch), math.sin(pitch), math.cos(yaw) * math.cos(pitch)]
    res = {"pos": pos, "look": _add(pos, _mul(vdir, 10.0)), "fov": fov}
    roll_d = _lerp(a.get("roll", 0.0), b.get("roll", 0.0), w)
    up = _roll_up(vdir, roll_d)
    if up:
        res["up"] = up
    res["roll"] = roll_d
    if "tgt" in b:
        res["tgt"] = list(b["tgt"])
        res["xndc"] = float(b.get("xndc", 0.0))
        res["yndc"] = float(b.get("yndc", 0.62))
    return res


def _ease_fn(name: str):
    return EASE.get(name, EASE["linear"])


def _actor_state(fid: str, f: float, keys: dict, heights: dict, set_mobs: dict):
    if not isinstance(fid, str):
        return None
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
                    # perpendicular facing along average actor forward; on E-W staging (abs(dx)>abs(dz)) keep +Z unless actors clearly face North
                    af_raw = _add(core.fwd(a["facing"], 1.0), core.fwd(b["facing"], 1.0))
                    p1 = _norm([-dz, 0.0, dx])
                    if _len(af_raw) < 0.35 or (abs(dx) > abs(dz) and _norm(af_raw)[2] >= -0.45):
                        fwd = p1 if p1[2] >= 0 else [-p1[0], 0.0, -p1[2]]
                    else:
                        af = _norm(af_raw)
                        fwd = p1 if _dot(p1, af) >= 0 else [-p1[0], 0.0, -p1[2]]
                else:
                    fwd = core.fwd(a["facing"], 1.0)
                return {"pos": [mid[0], low_y, mid[2]], "top": [mid[0], high_y, mid[2]], "fwd": fwd, "h": h, "span": span, "min_d": 2.4}
            elif sts:
                st = sts[0]
                return {"pos": st["at"], "top": [st["at"][0], st["at"][1] + st["h"], st["at"][2]], "fwd": core.fwd(st["facing"], 1.0), "h": st["h"], "min_d": 1.9}
        if subj.startswith("group:"):
            subj = {"targets": [x.strip() for x in subj[6:].split(",") if x.strip()]}
        else:
            st = _actor_state(subj, f, keys, heights, set_mobs)
            if st:
                return {"pos": st["at"], "top": [st["at"][0], st["at"][1] + st["h"], st["at"][2]], "fwd": core.fwd(st["facing"], 1.0), "h": st["h"], "min_d": max(2.15, st["h"] * 1.18)}
            pt = core.spot(subj, None)
            if pt:
                return {"pos": pt, "top": [pt[0], pt[1] + 1.5, pt[2]], "fwd": [0.0, 0.0, 1.0], "h": 1.5, "min_d": 1.8}
    if isinstance(subj, dict):
        if "targets" in subj and isinstance(subj["targets"], (list, tuple)):
            pts = []
            lows = []
            highs = []
            fwds = []
            for item in subj["targets"]:
                if isinstance(item, str):
                    st = _actor_state(item, f, keys, heights, set_mobs)
                    if st:
                        pts.append(st["at"])
                        lows.append(st["at"][1])
                        highs.append(st["at"][1] + st["h"])
                        fwds.append(core.fwd(st["facing"], 1.0))
                        continue
                    sp = core.spot(item, None)
                    if sp:
                        pts.append(sp)
                        lows.append(sp[1])
                        highs.append(sp[1] + float(subj.get("h", 1.5)))
                elif isinstance(item, dict) and "at" in item:
                    sp = core.spot(item["at"], None) if isinstance(item["at"], str) else list(item["at"])
                    pts.append(sp)
                    lows.append(sp[1])
                    highs.append(sp[1] + float(item.get("h", subj.get("h", 1.4))))
                elif isinstance(item, (list, tuple)) and len(item) == 3:
                    sp = [float(item[0]), float(item[1]), float(item[2])]
                    pts.append(sp)
                    lows.append(sp[1])
                    highs.append(sp[1] + float(subj.get("h", 1.4)))
            if pts:
                min_x, max_x = min(p[0] for p in pts), max(p[0] for p in pts)
                min_z, max_z = min(p[2] for p in pts), max(p[2] for p in pts)
                low_y = min(lows)
                high_y = max(highs)
                h = max(float(subj.get("h", 1.4)), high_y - low_y)
                pad = float(subj.get("pad", 1.1))
                span = math.hypot(max_x - min_x, max_z - min_z) + pad
                mid_x, mid_z = 0.5 * (min_x + max_x), 0.5 * (min_z + max_z)
                if isinstance(subj.get("facing"), (int, float)):
                    fwd = core.fwd(float(subj["facing"]), 1.0)
                elif fwds:
                    af = _add(fwds[0], fwds[-1]) if len(fwds) > 1 else fwds[0]
                    fwd = _norm(af) if _len(af) > 0.25 else [0.0, 0.0, 1.0]
                    if abs(max_x - min_x) > abs(max_z - min_z) and fwd[2] >= -0.45:
                        fwd = [0.0, 0.0, 1.0]
                else:
                    fwd = [0.0, 0.0, 1.0]
                return {"pos": [mid_x, low_y, mid_z], "top": [mid_x, low_y + h, mid_z], "fwd": fwd,
                        "h": h, "span": span, "min_d": float(subj.get("min_d", max(2.6, span * 0.85)))}
        if "box" in subj and isinstance(subj["box"], (list, tuple)) and len(subj["box"]) == 2:
            a, b = subj["box"][0], subj["box"][1]
            min_x, max_x = min(a[0], b[0]), max(a[0], b[0])
            low_y, high_y = min(a[1], b[1]), max(a[1], b[1])
            min_z, max_z = min(a[2], b[2]), max(a[2], b[2])
            h = max(float(subj.get("h", 1.4)), high_y - low_y)
            span = math.hypot(max_x - min_x, max_z - min_z) + float(subj.get("pad", 1.0))
            fc = subj.get("facing", 0.0)
            fwd = core.fwd(float(fc), 1.0) if isinstance(fc, (int, float)) else [0.0, 0.0, 1.0]
            mid_x, mid_z = 0.5 * (min_x + max_x), 0.5 * (min_z + max_z)
            return {"pos": [mid_x, low_y, mid_z], "top": [mid_x, low_y + h, mid_z], "fwd": fwd,
                    "h": h, "span": span, "min_d": float(subj.get("min_d", max(2.6, span * 0.85)))}
        if "at" in subj:
            pt = core.spot(subj["at"], None) if isinstance(subj["at"], str) else list(subj["at"])
            h = float(subj.get("h", 1.5))
            fc = subj.get("facing", 0.0)
            fwd = core.fwd(float(fc), 1.0) if isinstance(fc, (int, float)) else [0.0, 0.0, 1.0]
            res = {"pos": pt, "top": [pt[0], pt[1] + h, pt[2]], "fwd": fwd, "h": h, "min_d": float(subj.get("min_d", 1.6))}
            if "w" in subj:
                res["span"] = float(subj["w"])
            return res
    elif isinstance(subj, (list, tuple)) and len(subj) == 3:
        pt = list(subj)
        return {"pos": pt, "top": [pt[0], pt[1] + TOP_H, pt[2]], "fwd": [0.0, 0.0, 1.0], "h": TOP_H, "min_d": 1.8}
    # fallback: first cast member
    for fid in keys:
        st = _actor_state(fid, f, keys, heights, set_mobs)
        if st:
            return {"pos": st["at"], "top": [st["at"][0], st["at"][1] + st["h"], st["at"][2]], "fwd": core.fwd(st["facing"], 1.0), "h": st["h"], "min_d": 1.9}
    return {"pos": [0.0, 0.0, 0.0], "top": [0.0, 1.8, 0.0], "fwd": [0.0, 0.0, 1.0], "h": 1.8, "min_d": 1.9}


def _expand_spec(raw: dict, default_subj, camera_style: str = "in-this-town") -> dict:
    spec = dict(raw)
    for sk, ck in (
        ("azimuth_to", "azimuthTo"),
        ("elevation_to", "elevationTo"),
        ("fov_to", "fovTo"),
        ("roll_to", "rollTo"),
        ("size_to", "sizeTo"),
    ):
        if sk in spec and ck not in spec:
            spec[ck] = spec.pop(sk)
    raw_has_move = "move" in spec
    raw_has_az_to = "azimuthTo" in spec
    raw_has_fov_to = "fovTo" in spec
    raw_has_el_to = "elevationTo" in spec
    raw_has_size_to = "sizeTo" in spec
    if spec.get("shot") and spec["shot"] in SHOT_PRESETS:
        spec = {**SHOT_PRESETS[spec["shot"]], **spec}
    has_fov = "fov" in spec
    has_fov_to = "fovTo" in spec
    has_az = "azimuth" in spec
    has_az_to = "azimuthTo" in spec
    has_el = "elevation" in spec
    has_el_to = "elevationTo" in spec
    has_size = "size" in spec
    has_size_to = "sizeTo" in spec
    mv = spec.get("move") or ("orbit" if "shot" in spec else "push")
    base = MOVES.get(mv, MOVES["push"])
    s = {**base, **spec, "move": mv if mv in MOVES else "push"}
    s.setdefault("subject", default_subj)
    if camera_style == "explainer":
        # Match InflationReference: rock-steady level framing (roll=0), clean lateral/push moves, headroom for worldMarks/signs
        s["roll"] = 0.0
        s["rollTo"] = 0.0
        if "ease" not in spec:
            s["ease"] = "linear"
        if "blend" not in spec:
            s["blend"] = min(0.22, float(s.get("blend", 0.22)))
        if "headroom" not in spec:
            s["headroom"] = max(0.22, float(s.get("headroom", 0.22)))
        if "arc" not in spec:
            s["arc"] = float(s.get("arc", 0.03)) * 0.35
    elif camera_style == "server-lore":
        # Match ServerLoreReference: rock-steady level framing (roll=0), smooth contemplation & clean spawn reveals
        s["roll"] = 0.0
        s["rollTo"] = 0.0
        if "ease" not in spec:
            s["ease"] = "linear"
        if "blend" not in spec:
            s["blend"] = max(0.32, float(s.get("blend", 0.32)))
        if "headroom" not in spec:
            s["headroom"] = 0.19
    elif camera_style == "story-time":
        # Long-form 16:9 documentary/Judelow pace: rock-steady level camera, bottom-caption headroom, smooth glides
        s["roll"] = 0.0
        s["rollTo"] = 0.0
        if "ease" not in spec and mv not in ("snap_zoom", "whip"):
            s["ease"] = "linear"
        if "blend" not in spec:
            s["blend"] = min(0.28, float(s.get("blend", 0.28)))
        if "headroom" not in spec:
            s["headroom"] = max(0.18, float(s.get("headroom", 0.18)))
        if "arc" not in spec:
            s["arc"] = float(s.get("arc", 0.03)) * 0.40
    elif camera_style == "simulation":
        # Long-form 16:9 silent slapstick simulation: VARIED living camera moves (push, tilt, pull_back, diag orbit, snap_zoom, whip) —
        # NEVER strip motion to dead statues! Ban repetitive identical slow horizontal pans, not movement itself.
        s["roll"] = 0.0
        s["rollTo"] = 0.0
        if "ease" not in raw and mv not in ("snap_zoom", "whip"):
            s["ease"] = "expoOut" if mv == "snap_zoom" else "cubicOut"
        if "blend" not in raw:
            s["blend"] = 0.0 if mv == "cut" else min(0.14, float(s.get("blend", 0.14)))
        if "headroom" not in raw:
            s["headroom"] = 0.12
    elif camera_style == "in-this-town":
        # Story-driven Town drama: linear camera glide + tight blend avoids "moves 1s then stops" (25k-hit parity)
        if "ease" not in spec and mv not in ("snap_zoom", "whip"):
            s["ease"] = "linear"
        if "blend" not in spec:
            s["blend"] = min(0.22, float(s.get("blend", 0.22)))
    if has_az:
        s["az0"] = float(spec["azimuth"])
        s["az1"] = float(spec["azimuthTo"]) if has_az_to else s["az0"]
    if has_el:
        s["el0"] = float(spec["elevation"])
        s["el1"] = float(spec["elevationTo"]) if has_el_to else s["el0"]
    if has_fov:
        s["fov0"] = float(spec["fov"])
        s["fov1"] = float(spec["fovTo"]) if has_fov_to else s["fov0"]
    if has_size:
        s["size0"] = spec["size"]
        s["size1"] = spec["sizeTo"] if has_size_to else s["size0"]
    # Continuous motion guarantee (0/176 static holds across the 3 25k-view hits):
    # if both azimuth & fov & size stay flat and caller didn't explicitly request static_cam / hold, add a lively VARIED glide!
    if (
        mv != "hold"
        and not spec.get("static_cam")
        and abs(float(s["az1"]) - float(s["az0"])) < 1.0
        and abs(float(s["el1"]) - float(s["el0"])) < 1.0
        and abs(float(s["fov1"]) - float(s["fov0"])) < 0.8
        and s["size0"] == s["size1"]
    ):
        _sim_rot = int(round(abs(float(s.get("az0", 0.0))) * 3 + abs(float(s.get("fov0", 46.0))))) % 3
        if camera_style == "simulation" and _sim_rot == 0:
            s["fov1"] = round(max(34.0, float(s["fov0"]) - 7.0), 1)
            s["el1"] = round(max(-6.0, float(s["el0"]) - 3.0), 1)
        elif camera_style == "simulation" and _sim_rot == 1:
            s["el1"] = round(min(28.0, float(s["el0"]) + 9.0), 1)
            s["fov1"] = round(min(58.0, float(s["fov0"]) + 5.0), 1)
        else:
            s["az1"] = round(float(s["az0"]) + (16.0 if float(s["az0"]) <= 0 else -16.0), 1)
            s["fov1"] = round(max(34.0, float(s["fov0"]) - 6.0), 1)
    if "headroom" not in s:
        subj_str = str(s["subject"]) if isinstance(s["subject"], str) else ""
        s["headroom"] = 0.12 if (subj_str.startswith("face:") or s["size1"] in ("close", "ecu")) else 0.14
    s["lead"] = float(s.get("lead", 0.0))
    s["roll0"] = float(spec.get("roll", s.get("roll", 0.0)))
    s["roll1"] = float(spec.get("rollTo", spec.get("roll", s.get("rollTo", s["roll0"]))))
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


def _actor_blocked(pt, f: float, keys: dict, heights: dict, set_mobs: dict, radius: float = 0.68) -> bool:
    for fid in set(keys) | set(set_mobs):
        st = _actor_state(fid, f, keys, heights, set_mobs)
        if not st or st.get("hidden"):
            continue
        ax, ay, az = st["at"]
        h = st.get("h", 1.8)
        rad = max(radius, 0.88 if h >= 2.3 else radius)
        if ay - 0.10 <= pt[1] <= ay + h + 0.18:
            if math.hypot(pt[0] - ax, pt[2] - az) < rad:
                return True
    return False


def _unstick_pos(pos, cells: set, f: float = 0.0, keys: dict | None = None, heights: dict | None = None, set_mobs: dict | None = None, light_cells: set | None = None):
    """Push camera point out of solid voxels, <0.80m emissive lanterns, and live actor bodies."""
    p = list(pos)
    p[1] = max(0.35, p[1])
    bad = lambda pt: (
        (bool(cells) and _blocked_pt(pt, cells))
        or _near_emissive(pt, light_cells)
        or (keys is not None and _actor_blocked(pt, f, keys, heights or {}, set_mobs or {}))
    )
    if not bad(p):
        return p
    # Try small local radial offsets first (avoid stepping through actors/walls/lanterns)
    for dy in (0.0, 0.45, 0.9, 1.5, 2.4, 3.6):
        for dx, dz in ((0.0, 0.0), (0.7, 0.0), (-0.7, 0.0), (0.0, 0.7), (0.0, -0.7), (0.7, 0.7), (-0.7, -0.7)):
            c = [p[0] + dx, max(0.35, p[1] + dy), p[2] + dz]
            if not bad(c):
                return c
    p[1] = max(0.35, p[1] + 4.5)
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


_FACE_NORMAL = {"+z": (0.0, 0.0, 1.0), "-z": (0.0, 0.0, -1.0), "+x": (1.0, 0.0, 0.0), "-x": (-1.0, 0.0, 0.0)}


def infer_gaze_target(s_spec: dict | None, f: float, keys: dict, heights: dict, set_mobs: dict) -> dict | None:
    """Infer what the shot subject is actively looking at (sky / TV / phone / dog / prop) without forcing cam-stares."""
    if not isinstance(s_spec, dict):
        return None
    raw = s_spec.get("raw") or {}
    cam_spec = s_spec.get("cam") or {}
    tags = [str(t).lower() for t in (raw.get("tags") or []) if isinstance(t, str)]
    subj_ids = _subject_actor_ids(cam_spec.get("subject") or s_spec.get("subject"))
    if not subj_ids:
        subj_ids = set(keys.keys())
    gt = cam_spec.get("gazeTarget")
    if isinstance(gt, (list, tuple)) and len(gt) >= 3:
        gp = [float(gt[0]), float(gt[1]), float(gt[2])]
        ref_y = max((_actor_state(a, f, keys, heights, set_mobs)["at"][1] + heights.get(a, 1.8) for a in subj_ids if _actor_state(a, f, keys, heights, set_mobs)), default=1.8)
        return {"kind": "sky" if gp[1] > ref_y + 0.9 else ("low_prop" if gp[1] < ref_y - 0.9 else "prop"), "at": gp}
    acts_map = s_spec.get("acts") or {}
    for aid in subj_ids:
        st = _actor_state(aid, f, keys, heights, set_mobs)
        if not st or st.get("hidden"):
            continue
        for act in (acts_map.get(aid) or []):
            if not isinstance(act, dict):
                continue
            af = float(act.get("f") or 0) if isinstance(act.get("f"), (int, float)) else 0.0
            alen = float(act.get("len") or 30) if isinstance(act.get("len"), (int, float)) else 30.0
            if act.get("kind") == "lookUp" and af - 2.0 <= f <= af + alen + 4.0:
                if isinstance(act.get("target"), (list, tuple)) and len(act["target"]) >= 3:
                    return {"kind": "sky", "at": [float(v) for v in act["target"][:3]]}
                fw = core.fwd(st["facing"], 4.5)
                return {"kind": "sky", "at": [st["at"][0] + fw[0], st["at"][1] + st["h"] + 4.8, st["at"][2] + fw[2]]}
    if any(t == "sky_reveal" or t.startswith("sky_reveal:") for t in tags):
        for aid in subj_ids:
            st = _actor_state(aid, f, keys, heights, set_mobs)
            if st and not st.get("hidden"):
                fw = core.fwd(st["facing"], 4.5)
                return {"kind": "sky", "at": [st["at"][0] + fw[0], st["at"][1] + st["h"] + 4.8, st["at"][2] + fw[2]]}
    prop_tag = any(t.startswith(("looking_at_prop:", "target_prop:", "gaze_reveal")) for t in tags)
    texts = [tx for tx in (raw.get("texts") or []) if isinstance(tx, dict) and isinstance(tx.get("at"), (list, tuple)) and len(tx["at"]) >= 3]
    if texts:
        for aid in subj_ids:
            st = _actor_state(aid, f, keys, heights, set_mobs)
            if not st or st.get("hidden"):
                continue
            fw = core.fwd(st["facing"], 1.0)
            for tx in texts:
                tp = [float(tx["at"][0]), float(tx["at"][1]), float(tx["at"][2])]
                dx, dz = tp[0] - st["at"][0], tp[2] - st["at"][2]
                d_xz = math.hypot(dx, dz)
                if 0.35 <= d_xz <= 8.5 and ((dx * fw[0] + dz * fw[2]) / d_xz > 0.25 or prop_tag):
                    return {"kind": "prop", "at": tp, "face": str(tx.get("face") or "+z")}
    if prop_tag:
        for aid in subj_ids:
            st = _actor_state(aid, f, keys, heights, set_mobs)
            if not st or st.get("hidden"):
                continue
            for act in (acts_map.get(aid) or []):
                if isinstance(act, dict) and isinstance(act.get("target"), (list, tuple)) and len(act["target"]) >= 3:
                    tp = [float(v) for v in act["target"][:3]]
                    return {"kind": "low_prop" if tp[1] < st["at"][1] + 0.9 else "prop", "at": tp}
    return None


def gaze_cam_spec(actor: str, target, *, kind: str = "auto", split: float = 0.45) -> dict:
    """Build a 2-beat gaze-driven camera spec: Beat 1 frames actor looking; Beat 2 tilts/cuts to what they see."""
    if kind == "auto":
        kind = "sky" if (isinstance(target, (list, tuple)) and len(target) >= 3 and float(target[1]) > 3.0) else "prop"
    if kind == "sky":
        return {
            "shots": [
                {"shot": "low_angle", "subject": actor, "elevation": -8, "elevationTo": -2, "end": f"mid"},
                {"shot": "tilt_up", "subject": {"at": list(target), "h": 2.2} if isinstance(target, (list, tuple)) else target,
                 "elevation": -10, "elevationTo": 22, "start": "mid", "move": "push"},
            ],
            "gazeTarget": list(target) if isinstance(target, (list, tuple)) else None,
        }
    return {
        "shots": [
            {"shot": "three_quarter", "subject": actor, "end": "mid", "allow_ots": True},
            {"shot": "over_shoulder", "subject": {"at": list(target), "h": 1.4} if isinstance(target, (list, tuple)) else target,
             "start": "mid", "allow_ots": True, "move": "push"},
        ],
        "gazeTarget": list(target) if isinstance(target, (list, tuple)) else None,
    }


def _shot_target(s: dict, f: float, f0: int, f1: int, keys: dict, heights: dict, set_mobs: dict, cells: set, light_cells: set | None = None, s_spec: dict | None = None):
    u = _clamp((f - f0) / max(1e-6, float(f1 - f0)), 0.0, 1.0)
    e = _ease_fn(s["ease"])(u)
    S = _subject_state(s["subject"], f, keys, heights, set_mobs)
    subj_ids = _subject_actor_ids(s.get("subject"))
    gaze = infer_gaze_target(s_spec, f, keys, heights, set_mobs)
    az = _lerp(s["az0"], s["az1"], e)
    # Keep single-actor frontal shots out of back-of-head angles unless caller allows rear/OTS prop inspection!
    _subj_s = str(s.get("subject") or "")
    _is_single = isinstance(s.get("subject"), str) and not _subj_s.startswith(("two:", "group:"))
    _ots_ok = bool(s.get("allow_rear") or s.get("allow_ots") or s.get("shot") in ("follow_rear", "over_shoulder", "ots_left", "ots_right", "ots_dialogue") or (gaze and gaze["kind"] == "prop"))
    if _is_single and not _ots_ok and abs(az) > 72.0:
        az = math.copysign(48.0, az)
    el = _lerp(s["el0"], s["el1"], e)
    if gaze and gaze["kind"] == "sky" and not s.get("allow_top_down") and not s.get("static_cam"):
        # Tilt up smoothly to follow upward gaze instead of staying stuck front-on or top-down!
        el = min(el, -8.0) if el > 14.0 else el
    fov = _lerp(s["fov0"], s["fov1"], e)
    f0_val = SIZE_FRAC.get(s["size0"], 0.58) if isinstance(s["size0"], str) else float(s["size0"])
    f1_val = SIZE_FRAC.get(s["size1"], 0.58) if isinstance(s["size1"], str) else float(s["size1"])
    frac = _lerp(f0_val, f1_val, e)
    tan_h = math.tan(fov * DEG * 0.5)
    d = S["h"] / max(0.15, frac * 2.0 * tan_h)
    if "span" in S:
        # Leave comfortable horizontal margin on 9:16 vertical phone frames so signs/boards/two-shots never crop edges
        d_span = S["span"] / max(0.18, 1.05 * tan_h * _aspect())
        d = max(d, d_span)
    d = max(d, S.get("min_d", 2.0), float(s.get("min_d", 0.0)))
    fa = math.atan2(S["fwd"][0], S["fwd"][2])
    # Bias opposing two:/group: shots onto a 3/4 diagonal so neither E-W nor N-S pairs read as flat side profiles
    if isinstance(s.get("subject"), str) and s["subject"].startswith(("two:", "group:")):
        if abs(S["fwd"][0]) > 0.85 and abs(az) < 22.0:
            fa += math.copysign(28.0 * DEG, az if abs(az) > 1.0 else 1.0)
        elif abs(S["fwd"][2]) > 0.85 and abs(az) < 18.0:
            fa += math.copysign(22.0 * DEG, az if abs(az) > 1.0 else 1.0)
    center = [S["pos"][0], S["pos"][1] + S["h"] * 0.5, S["pos"][2]]
    chest = [S["pos"][0], S["pos"][1] + S["h"] * 0.6, S["pos"][2]]
    aim_tgt = list(S["top"])
    if gaze and not s.get("static_cam"):
        if gaze["kind"] == "sky":
            g_blend = 0.25 + 0.35 * e
            aim_tgt = _vlerp(S["top"], gaze["at"], g_blend)
        elif gaze["kind"] in ("prop", "low_prop"):
            aim_tgt = _vlerp(S["top"], gaze["at"], 0.40)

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
    g_norm = _FACE_NORMAL.get(gaze.get("face", "")) if gaze and gaze.get("face") else None
    g_pt = gaze.get("at") if gaze else None
    bad_pt = lambda pt: (
        (bool(cells) and (_blocked_pt(pt, cells) or _los_blocked(pt, S["top"], cells) or _los_blocked(pt, chest, cells)))
        or _near_emissive(pt, light_cells)
        or _actor_blocked(pt, f, keys, heights, set_mobs)
        or _sightline_actor_blocked(pt, chest, f, keys, heights, set_mobs, exclude_ids=subj_ids)
        or (g_norm is not None and g_pt is not None and (pt[0] - g_pt[0]) * g_norm[0] + (pt[2] - g_pt[2]) * g_norm[2] <= 0.25)
    )
    if not s.get("wipe") and not s.get("keepAngle") and bad_pt(pos):
        found = False
        # Exhaust front/side angles across heights and distances FIRST so obstacles never flip the camera behind an actor's back!
        for de in (0.0, 10.0, 20.0, 28.0):
            for scale_d in (1.0, 0.85, 0.72, 1.15, 1.32):
                for da in (0.0, 22.0, -22.0, 42.0, -42.0, 62.0, -62.0):
                    cp = cand_pos(az + da, min(38.0, el + de), scale_d)
                    if cp[1] >= 0.35 and not bad_pt(cp):
                        pos = cp
                        found = True
                        break
                if found:
                    break
            if found:
                break
        if not found:
            for scale_d in (1.0, 1.2):
                for da in (85.0, -85.0, 115.0, -115.0, 150.0, -150.0, 180.0):
                    for de in (6.0, 16.0):
                        cp = cand_pos(az + da, min(36.0, el + de), scale_d)
                        if cp[1] >= 0.35 and not bad_pt(cp):
                            pos = cp
                            found = True
                            break
                    if found:
                        break
                if found:
                    break
    if not s.get("wipe"):
        pos = _clear_solid(pos, S["top"], cells)
    roll_deg = _lerp(s.get("roll0", 0.0), s.get("roll1", 0.0), e)
    return _aim_pose(pos, aim_tgt, fov, _aspect(), s["lead"], 1.0 - 2.0 * float(s["headroom"]), roll_deg)


# The point a bare `subject: [x, y, z]` aims at. 1.5 m is a standing ADULT's chest; a child, a
# baby mob or a prop on the floor is far below it, and aiming that high put the subject out of the
# top of frame (shot 08: aim y 3.7 over a 0.95 m child). Callers that know the subject supply its
# height via `subject: {at, h}`.
TOP_H = 1.5


def _default_subject(s_spec: dict, keys: dict):
    if s_spec.get("subject"):
        return s_spec["subject"]
    _cam_subj = (s_spec.get("cam") or {}).get("subject")
    if _cam_subj:
        return _cam_subj
    see = (s_spec.get("compose") or {}).get("see") or []
    for it in see:
        if it.get("id") and it["id"] in keys:
            return it["id"]
        if it.get("at"):
            return {"at": it["at"], "h": 1.4}
    figs = s_spec.get("figs") or {}
    if figs:
        return next(iter(figs))
    return next(iter(keys)) if keys else [0.0, 0.0, 0.0]


def is_director_cam(c: dict) -> bool:
    return bool(c.get("shot") or c.get("shots") or c.get("subject") or c.get("reveal"))


def build_cam_keys(sid: str, s_spec: dict, keys: dict, heights: dict, prev_pose, set_mobs: dict, cells: set, continuous: bool, camera_style: str = "in-this-town", is_hook: bool = False, light_cells: set | None = None):
    """Build dense continuous CamKey list for one shot in Sketch_Engine style, returning (cam_keys, end_pose, whips)."""
    if light_cells is None:
        _set_id = s_spec.get("set") or ((getattr(core, "A", None) or {}).get("shotSets") or {}).get(sid) or (getattr(core, "A", None) or {}).get("defaultSet")
        light_cells = _load_emissive_cells(_set_id)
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
    if _allow_zoom(c):
        raw_parts = [{**rp, "allow_zoom": True} for rp in raw_parts if isinstance(rp, dict)]

    parts = [clamp_part_zoom(_expand_spec(p, def_subj, camera_style=camera_style), is_hook=is_hook) for p in raw_parts]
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
        if _allow_zoom(rev) or _allow_zoom(c):
            r_raw["allow_zoom"] = True
        snap_p = clamp_part_zoom(_expand_spec(r_raw, rsubj), is_hook=is_hook)
        snap_p["f0"], snap_p["f1"] = ts, int(te)
        parts.append(snap_p)
        if n - 1 - int(te) >= 6:
            hold_raw = {
                "move": "push", "subject": rsubj, "size": snap_p["size1"], "sizeTo": snap_p["size1"],
                "azimuth": snap_p["az1"], "azimuthTo": snap_p["az1"] + (4 if snap_p["az1"] >= snap_p["az0"] else -4),
                "elevation": snap_p["el1"], "elevationTo": snap_p["el1"],
                "fov": snap_p["fov1"], "fovTo": max(28.0, snap_p["fov1"] - 3.0),
                "headroom": snap_p["headroom"], "blend": 0.25, "ease": "linear",
            }
            if _allow_zoom(snap_p):
                hold_raw["allow_zoom"] = True
            hold_p = clamp_part_zoom(_expand_spec(hold_raw, rsubj), is_hook=is_hook)
            hold_p["f0"], hold_p["f1"] = int(te), n - 1
            parts.append(hold_p)

    # Sort/chain parts cleanly without gaps
    parts.sort(key=lambda x: x["f0"])
    for i in range(1, len(parts)):
        parts[i]["f0"] = parts[i - 1]["f1"]
        parts[i]["f1"] = max(parts[i]["f0"] + 1, parts[i]["f1"])
    parts[-1]["f1"] = max(parts[-1]["f0"] + 1, n - 1)

    whips = []
    for p in parts:
        if p["move"] == "whip" or p.get("blur"):
            whips.append({"f": p["f0"], "len": max(4, min(12, p["f1"] - p["f0"])), "dir": p.get("dir", "h"), "amt": 1.0})

    def eval_part(idx: int, f: float):
        p = parts[idx]
        tgt = _shot_target(p, f, p["f0"], p["f1"], keys, heights, set_mobs, cells, light_cells=light_cells, s_spec=s_spec)
        if idx == 0:
            if prev_pose is None or c.get("cut") or p["move"] == "cut" or not continuous:
                return tgt
            raw_bf = float(p["blend"]) * FPS
            if raw_bf <= 0.0:
                return tgt
            blend_f = max(4.0, raw_bf)
            if f >= blend_f:
                return tgt
            w = _ease_fn(p["ease"])(_clamp(f / blend_f, 0.0, 1.0))
            return _mix_pose(prev_pose, tgt, w, p["arc"], cells)
        raw_bf = float(p["blend"]) * FPS
        if p["move"] == "cut" or raw_bf <= 0.0:
            return tgt
        blend_f = max(3.0, raw_bf)
        if (f - p["f0"]) >= blend_f:
            return tgt
        w = _ease_fn(p["ease"])(_clamp((f - p["f0"]) / blend_f, 0.0, 1.0))
        return _mix_pose(eval_part(idx - 1, float(f)), tgt, w, p["arc"], cells)

    def eval_cam(f: float):
        idx = 0
        for i, p in enumerate(parts):
            if f >= p["f0"]:
                idx = i
        return eval_part(idx, f)

    # Sample densely every 2 frames + part boundaries (plus f0-1 before internal hard cuts so neither gate nor Remotion interpolates across cuts)
    cut_frames = {p["f0"] for i, p in enumerate(parts) if i > 0 and p["move"] == "cut"}
    sample_fs = sorted({0, n - 1, end_f, *range(0, n, 2), *[p["f0"] for p in parts], *[p["f1"] for p in parts], *[max(0, cf - 1) for cf in cut_frames]})
    cam_keys = []
    for f in sample_fs:
        sf = float(min(f, n - 1))
        pose = eval_cam(sf)
        new_pos = _unstick_pos(pose["pos"], cells, sf, keys, heights, set_mobs, light_cells=light_cells)
        delta = _sub(new_pos, pose["pos"])
        if any(abs(v) > 1e-4 for v in delta):
            if "tgt" in pose:
                pose = _aim_pose(
                    new_pos, pose["tgt"], pose["fov"], _aspect(),
                    pose.get("xndc", 0.0), pose.get("yndc", 0.62), pose.get("roll", 0.0),
                )
            else:
                pose["pos"] = new_pos
                pose["look"] = _add(pose["look"], delta)
        cam_keys.append(cam(f, pose["pos"], pose["look"], round(pose["fov"], 2), "linear", cut=(f in cut_frames), up=pose.get("up")))
    end_pose = eval_cam(float(n - 1))
    return cam_keys, end_pose, whips
