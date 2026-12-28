#!/usr/bin/env python3
"""common_sense.py — Studio Common-Sense Physics, Visual-Truth & Continuity Validator.

Built so even weak / 200k-context models CANNOT accidentally ship physically broken or
narration-blind videos (floating houses, cut-off world slabs, back-of-head shots, frozen
"sank closer" planets, missing crash/baby flashbacks, prop IDs in hands, or Subscribe CTAs
on tragic endings).

Used directly by:
  - CLI: `python3 scripts/common_sense.py <slug> [--strict]`
  - `scripts/safecraft.py` (`ShotBuilder.add_shot` & `ShotBuilder.write`)
  - `scripts/reference_gate.py` (invoked by `preflight.py`, `ship_check.py`, `ci_gate.py`)
  - `scripts/tester.py --copy` (hard gatekeeper refusing to export broken HTML!)
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

_REAR_PRESETS = {"over_shoulder", "follow_rear", "ots_left", "ots_right", "ots_dialogue"}
_STRUCT_BLKS = (
    "planks", "log", "bricks", "cobblestone", "stone_bricks",
    "oak_door", "shroomlight", "spruce_stairs", "oak_stairs",
)
_PLANET_BLKS = (
    "blue_concrete", "lapis_block", "cyan_concrete", "light_blue_concrete",
    "snow_block", "packed_ice", "green_concrete", "lime_concrete",
    "green_wool", "green_terracotta", "brown_terracotta", "white_wool",
)
_GROUND_BLKS = (
    "grass_block", "dirt", "dirt_path", "stone", "cobblestone", "sand",
    "gravel", "podzol", "snow", "mud", "clay", "deepslate", "moss_block",
    "oak_planks", "spruce_planks", "stone_bricks", "andesite",
)
_OUTDOOR_FLOOR_BLKS = {
    "grass_block", "dirt", "coarse_dirt", "podzol", "rooted_dirt",
    "sand", "red_sand", "gravel", "mud",
}
_INDOOR_TOKENS = ("cave", "mine", "room", "int", "shop", "lab", "inside", "tunnel", "hall", "chamber")

_CRASH_RE = re.compile(
    r"\b(?:car\s+(?:crash|accident)|crash(?:ed|ing)?|accident|wreck(?:ed)?|hit\s+by\s+a\s+car|run\s+over)\b",
    re.I,
)
_CRASH_NEG_RE = re.compile(r"\b(?:no|never|without|didn'?t)\s+(?:car\s+)?(?:crash|accident)\b", re.I)
_YOUNG_SELF_RE = re.compile(
    r"\b(?:when\s+i\s+was\s+(?:a\s+)?(?:baby|kid|child|toddler|two|three|four|five|little|young|\d+)|as\s+a\s+(?:baby|toddler|kid))\b",
    re.I,
)
_CRY_RE = re.compile(r"\b(?:burst\s+into\s+tears|started\s+crying|started\s+to\s+cry|cried|crying|weeping|sobbed)\b", re.I)
_SKY_APPROACH_RE = re.compile(
    r"\b(?:earth|world|planet|moon|sun|sky|asteroid|meteor(?:ite)?|ceiling|roof)\b[^.!?]{0,36}\b(?:sank\s+closer|sink(?:ing)?\s+closer|moved?\s+closer|came\s+closer|drop(?:ped|ping)\s+(?:closer|down|toward)|fell\s+toward|collid(?:e|es|ed|ing))\b",
    re.I,
)
_TRAGIC_RE = re.compile(r"\b(?:died|dead|no\s+more\s+pain|goodbye|forever\s+gone|collid(?:e|ed)|lost\s+everything|one\s+last\s+moment)\b", re.I)
_CTA_RE = re.compile(r"\b(?:subscribe|smash\s+like|hit\s+like|follow\s+for\s+more|comment\s+below)\b", re.I)
_PROP_ID_RE = re.compile(r"^prop-\d+[a-z]?-[a-z0-9_-]+$", re.I)

_SOLAR_ORDER: dict[str, int] = {
    "dawn": 0, "sunrise": 0,
    "day": 1, "morning": 1, "noon": 1,
    "sunset": 2, "dusk": 2, "golden": 2, "evening": 2,
    "night": 3, "midnight": 3,
}
_ZONE_SUFFIX_RE = re.compile(
    r"-(?:day|night|dawn|dusk|sunset|sunrise|morning|evening|noon|midnight|"
    r"storm|rain|snow|lit|dark|dim|dead|alive|open|closed|cured|party|sleep|"
    r"feast|empty|full|broken|fixed|burnt|warm|cold|winter|summer|home|after|descend|roof)$",
    re.I,
)
_ZONE_TOD_RE = re.compile(
    r"-(?:day|night|dawn|dusk|sunset|sunrise|morning|evening|noon|midnight|"
    r"storm|rain|snow|lit|dark|dim|dead|alive|open|closed|cured|party|sleep|"
    r"feast|empty|full|broken|fixed|burnt|warm|cold|winter|summer|after)$",
    re.I,
)
_META_ACTS = {"tag", "expr", "badge", "glowing", "pose"}
_ALT_SUFFIX_RE = re.compile(r"[-_](?:e2|alt|mirror|twin|clone|future|past|fb|young|old|\d+)$", re.I)
_ROYAL_NARR_RE = re.compile(
    r"\b(?:king|queen|royal|prince|princess|emperor|empress|monarch|crown|throne|"
    r"palace|castle|mayor|ruler|knight|duke|admin)\b",
    re.I,
)
_ROYAL_ROLE_RE = re.compile(
    r"\b(?:king|queen|royal|prince|princess|emperor|empress|monarch|crown|throne|"
    r"palace|castle|owner|mayor|ruler|lord|lady|knight|duke|boss|chief|admin)\b",
    re.I,
)
_CROWN_SKIN_RE = re.compile(r"(?:owner|king|queen|royal|prince|princess|emperor|monarch|crown)", re.I)
_NEWS_TEXT_RE = re.compile(r"\b(?:breaking|news|headline|impact|alert|live|broadcast|weather|emergency|channel)\b", re.I)
_NEWS_CUE_RE = re.compile(r"\b(?:tv|television|news|anchor|broadcast|headline)\b", re.I)
_PHONE_CALL_RE = re.compile(
    r"\b(?:phone\s+(?:rang|ringing|buzz(?:ed|ing)?|vibrat\w*|call(?:ed|ing)?)|"
    r"text(?:ed|ing)?\s+(?:me|him|her|them|back)|sent\s+(?:a\s+)?(?:text|message)|"
    r"voicemail|caller\s+id|answered\s+(?:the|my|his|her)\s+phone|"
    r"picked\s+up\s+(?:the|my|his|her)\s+phone|on\s+the\s+phone)\b",
    re.I,
)
_RAIN_ACTIVE_RE = re.compile(
    r"\b(?:rainy|raining|rain\s+poured|pouring\s+rain|heavy\s+rain|downpour|"
    r"thunderstorm|storm\s+raged|in\s+the\s+rain|in\s+the\s+storm|hurricane|tornado)\b",
    re.I,
)
_RAIN_NEG_RE = re.compile(
    r"\b(?:no\s+rain|before\s+the\s+storm|after\s+the\s+storm|storm\s+passed|"
    r"storm\s+ended|storm\s+left\s+behind|stopped\s+raining)\b",
    re.I,
)
_DISASTER_CUE_RE = re.compile(
    r"\b(?:wreck(?:ed)?|collapse[ds]?|earthquake|tsunami|explosion|exploded|impact|collision|collid(?:e|ed|ing))\b",
    re.I,
)
_TRAVEL_CUE_RE = re.compile(
    r"\b(?:climbed\s+up|went\s+to|headed\s+(?:to|home|back)|back\s+(?:home|on\s+our)|"
    r"ran\s+through|reached\s+our|walked\s+home|before\s+i\s+left)\b",
    re.I,
)
_TOD_SKIP_RE = re.compile(
    r"\b(?:next\s+morning|next\s+day|the\s+next\s+\w+|days?\s+later|weeks?\s+later|"
    r"months?\s+later|years?\s+later|hours?\s+later|earlier|before\s+that|"
    r"when\s+i\s+was|remember(?:ed)?|that\s+morning|at\s+dawn|at\s+sunrise|at\s+dusk|"
    r"at\s+sunset|that\s+night|meanwhile)\b",
    re.I,
)
_RAIN_COLOR_HEX = {
    "#e0f2fe", "#7dd3fc", "#38bdf8", "#60a5fa", "#0ea5e9", "#2563eb", "#93c5fd",
    "#bae6fd",
}
_INCURSION_TAGS = {"mirror_city", "sky_city", "inverted_city", "upper_earth", "incursion", "earth", "planet"}
_PROP_TAG_WORDS = {"tv", "tv_screen", "television", "monitor", "phone", "smartphone", "screen", "sign", "table", "desk", "chair", "photo", "photo_frame", "painting", "mirror", "book", "map"}
_FACE_NORMALS: dict[str, tuple[float, float, float]] = {
    "+z": (0.0, 0.0, 1.0),
    "-z": (0.0, 0.0, -1.0),
    "+x": (1.0, 0.0, 0.0),
    "-x": (-1.0, 0.0, 0.0),
}
_FAMILY_IDS = {"hero", "dad", "mom", "colead", "kid", "baby"}
_FAMILY_WORDS_RE = re.compile(
    r"\b(?:mom|mum|dad|mama|papa|mother|father|uncle|aunt|brother|sister|grandma|grandpa|wife|husband|son|daughter|toby|maya|milo)\b",
    re.I,
)
_FURNITURE_SKIP_TAGS = {"mirror_city", "sky_city", "inverted_city", "upper_earth", "earth", "planet", "cloud", "clouds", "rug", "carpet", "floor", "ui", "hud", "fx"}
_CHAIR_TAGS = {"chair", "chairprop", "bench", "stool", "seat"}
_TABLE_TAGS = {"table", "tableprop", "desk", "counter"}
_SKIN_CACHE: dict[str, Any] = {}


def _shot_sort_key(sid: str) -> tuple[int, str]:
    m = re.fullmatch(r"(\d+)([A-Za-z_]*)", str(sid).strip())
    return (int(m.group(1)), m.group(2) or "") if m else (10**9, str(sid))


def _base_zone(set_name: str) -> str:
    cur = str(set_name or "").strip().lower()
    for _ in range(3):
        nxt = _ZONE_TOD_RE.sub("", cur)
        if nxt == cur or not nxt:
            break
        cur = nxt
    return cur


def _norm_yaw_deg(yaw: float) -> float:
    return ((float(yaw) + 180.0) % 360.0) - 180.0


def _is_v3(v: Any) -> bool:
    return isinstance(v, (list, tuple)) and len(v) >= 3 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v[:3])


def _safe_f(v: Any, default: float = 0.0) -> float:
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    if isinstance(v, str):
        try:
            return float(v)
        except ValueError:
            return default
    return default


def _load_shot_durs(proj_dir: Path, shots: dict[str, Any]) -> dict[str, int]:
    durs: dict[str, int] = {}
    sj = _read_json(proj_dir / "anim" / "shots.json")
    for sr in sj.get("shots") or []:
        if isinstance(sr, dict) and sr.get("id") is not None:
            durs[str(sr["id"])] = max(1, int(sr.get("b", 60)) - int(sr.get("a", 0)) + 1)
    for sid, sp in shots.items():
        if str(sid) not in durs and isinstance(sp, dict):
            raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
            d = raw.get("dur")
            if isinstance(d, (int, float)) and d > 0:
                durs[str(sid)] = int(d)
            else:
                rc = raw.get("cam") or []
                mx = max((int(_safe_f(k.get("f"), 0.0)) for k in rc if isinstance(k, dict) and isinstance(k.get("f"), (int, float))), default=60)
                durs[str(sid)] = max(30, mx)
    return durs


def _bp_at_frame(bp: dict[str, Any], fq: float = 0.0) -> tuple[list[float], float]:
    ks = [k for k in (bp.get("path") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
    if not ks:
        return [0.0, 0.0, 0.0], 0.0
    if len(ks) == 1 or fq <= _safe_f(ks[0].get("f"), 0.0):
        return [float(ks[0]["at"][i]) for i in range(3)], float(ks[0].get("facing") or 0.0)
    for i in range(1, len(ks)):
        f0 = _safe_f(ks[i - 1].get("f"), 0.0)
        f1 = _safe_f(ks[i].get("f"), 0.0)
        if fq <= f1 or i == len(ks) - 1:
            t = 1.0 if f1 <= f0 else max(0.0, min(1.0, (fq - f0) / (f1 - f0)))
            p0, p1 = ks[i - 1]["at"], ks[i]["at"]
            at = [float(p0[j]) + (float(p1[j]) - float(p0[j])) * t for j in range(3)]
            fc = float(ks[i - 1].get("facing") or 0.0)
            return at, fc
    return [float(ks[-1]["at"][i]) for i in range(3)], float(ks[-1].get("facing") or 0.0)


def _bp_world_boxes(bp: dict[str, Any], fq: float = 0.0) -> list[tuple[float, float, float, float, float, float]]:
    """Exact Itw04Fx.tsx bottom-center offset math: off=[cx, y0, cz] -> AABB (x0,x1,y0,y1,z0,z1).
    Honors `yawMode == "mc"` (`-facing`, matching Actors.tsx); omitted/`"three"` keeps legacy `+facing`."""
    if not isinstance(bp, dict) or bp.get("attach"):
        return []
    base, facing = _bp_at_frame(bp, fq)
    ang = (-1.0 if bp.get("yawMode") == "mc" else 1.0) * math.radians(facing)
    ca, sa = math.cos(ang), math.sin(ang)
    out: list[tuple[float, float, float, float, float, float]] = []
    for bx in bp.get("boxes") or []:
        if not isinstance(bx, dict) or not _is_v3(bx.get("size")):
            continue
        w, h, d = float(bx["size"][0]), float(bx["size"][1]), float(bx["size"][2])
        off = bx.get("off") or [0.0, 0.0, 0.0]
        ox, oy, oz = (float(off[0]), float(off[1]), float(off[2])) if _is_v3(off) else (0.0, 0.0, 0.0)
        if abs(facing) < 1.0:
            x0, x1 = base[0] + ox - w * 0.5, base[0] + ox + w * 0.5
            z0, z1 = base[2] + oz - d * 0.5, base[2] + oz + d * 0.5
        else:
            corners = []
            for sx in (-w * 0.5, w * 0.5):
                for sz in (-d * 0.5, d * 0.5):
                    lx, lz = ox + sx, oz + sz
                    corners.append((base[0] + lx * ca + lz * sa, base[2] - lx * sa + lz * ca))
            x0, x1 = min(c[0] for c in corners), max(c[0] for c in corners)
            z0, z1 = min(c[1] for c in corners), max(c[1] for c in corners)
        y0, y1 = base[1] + oy, base[1] + oy + h
        out.append((x0, x1, y0, y1, z0, z1))
    return out


def _estimate_block_text_size(text: str, height: float) -> tuple[float, float]:
    """Exact src/minecraft/fxCommon.ts:layoutText bounding box in blocks."""
    lines = str(text or "").upper().split("\n")
    max_lw = 1
    for ln in lines:
        ws = [w for w in ln.strip().split() if w]
        if not ws:
            continue
        lw = sum(len(w) * 6 - 1 for w in ws) + max(0, len(ws) - 1) * 3
        max_lw = max(max_lw, lw)
    lh = max(1, len(lines)) * 7 + max(0, len(lines) - 1) * 3
    unit = max(0.01, float(height)) / 7.0
    return (max_lw + 2) * unit, (lh + 2) * unit


def _in_cam_frustum(cpos: list[float], clook: list[float], fov_deg: float, pt: list[float], margin: float = 1.1, aspect: float = 9.0 / 16.0) -> bool:
    fx, fy, fz = float(clook[0]) - float(cpos[0]), float(clook[1]) - float(cpos[1]), float(clook[2]) - float(cpos[2])
    fl = math.sqrt(fx * fx + fy * fy + fz * fz)
    if fl < 1e-6:
        return True
    fx, fy, fz = fx / fl, fy / fl, fz / fl
    rx, rz = -fz, fx
    rl = math.hypot(rx, rz)
    if rl < 1e-6:
        rx, ry, rz = 1.0, 0.0, 0.0
    else:
        rx, ry, rz = rx / rl, 0.0, rz / rl
    ux = ry * fz - rz * fy
    uy = rz * fx - rx * fz
    uz = rx * fy - ry * fx
    px, py, pz = float(pt[0]) - float(cpos[0]), float(pt[1]) - float(cpos[1]), float(pt[2]) - float(cpos[2])
    zc = px * fx + py * fy + pz * fz
    if zc <= 0.12:
        return False
    xc = px * rx + py * ry + pz * rz
    yc = px * ux + py * uy + pz * uz
    tan_y = math.tan(math.radians(max(15.0, float(fov_deg))) * 0.5)
    tan_x = tan_y * float(aspect)
    return abs(xc / zc) <= tan_x * margin and abs(yc / zc) <= tan_y * margin


def _fig_pos_endpoints(fs: dict[str, Any], prev_pt: list[float] | None = None) -> tuple[list[float] | None, list[float] | None]:
    if not isinstance(fs, dict):
        return None, None
    wk = fs.get("walk")
    if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
        pts = []
        for vp in wk["via"]:
            if vp == "prev" and prev_pt is not None:
                pts.append([float(x) for x in prev_pt[:3]])
            elif _is_v3(vp):
                pts.append([float(x) for x in vp[:3]])
        if pts:
            return pts[0], pts[-1]
    ks = [k for k in (fs.get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
    if ks:
        def _kf_sort(k: dict[str, Any]) -> tuple[int, float]:
            fv = k.get("f")
            if isinstance(fv, (int, float)) and not isinstance(fv, bool):
                return (1, float(fv))
            fs_s = str(fv or "").strip().lower()
            if fs_s == "mid":
                return (1, 10**5)
            if fs_s.startswith("end"):
                return (3, _safe_f(fs_s[3:].replace(" ", ""), 0.0))
            return (2, 0.0)
        ks.sort(key=_kf_sort)
        return [float(x) for x in ks[0]["at"][:3]], [float(x) for x in ks[-1]["at"][:3]]
    at = fs.get("at")
    if at == "prev" and prev_pt is not None:
        p = [float(x) for x in prev_pt[:3]]
        return p, p
    if _is_v3(at):
        p = [float(x) for x in at[:3]]
        return p, p
    return None, None


def _effective_figs(sp: dict[str, Any]) -> dict[str, Any]:
    """Merge `sp['figs']` with direct `sp['raw']['mobs']` tracks so weak models cannot bypass gates via `raw.mobs`."""
    figs = {str(k): v for k, v in (sp.get("figs") or {}).items()} if isinstance(sp.get("figs"), dict) else {}
    raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
    rmobs = raw.get("mobs") if isinstance(raw.get("mobs"), dict) else {}
    for aid, track in rmobs.items():
        if not isinstance(track, list) or not track:
            continue
        klist = [k for k in track if isinstance(k, dict)]
        if not klist:
            continue
        base = dict(figs[str(aid)]) if isinstance(figs.get(str(aid)), dict) else {}
        base.pop("walk", None)
        base["keys"] = klist
        if "at" not in base and _is_v3(klist[0].get("at")):
            base["at"] = klist[0]["at"]
        if "facing" not in base and isinstance(klist[0].get("facing"), (int, float)):
            base["facing"] = klist[0]["facing"]
        if "hidden" not in base and "hidden" in klist[0]:
            base["hidden"] = bool(klist[0]["hidden"])
        figs[str(aid)] = base
    return figs


def _has_real_sign(tx: dict[str, Any], cells_here: dict[tuple[int, int, int], str], raw: dict[str, Any]) -> bool:
    ons = tx.get("onSign")
    if not _is_v3(ons):
        return False
    sx, sy, sz = math.floor(float(ons[0])), math.floor(float(ons[1])), math.floor(float(ons[2]))
    for sr in raw.get("signs") or []:
        if isinstance(sr, dict) and _is_v3(sr.get("at")):
            if abs(float(sr["at"][0]) - float(ons[0])) <= 1.2 and abs(float(sr["at"][1]) - float(ons[1])) <= 1.2 and abs(float(sr["at"][2]) - float(ons[2])) <= 1.2:
                return True
    if not cells_here:
        return False
    for ox in (-1, 0, 1):
        for oy in (-1, 0, 1):
            for oz in (-1, 0, 1):
                if "sign" in str(cells_here.get((sx + ox, sy + oy, sz + oz)) or "").lower():
                    return True
    return False


def _has_phone_ui(raw: dict[str, Any]) -> bool:
    ch = raw.get("chatHud")
    if isinstance(ch, dict) and any(isinstance(ln, dict) and str(ln.get("text") or "").strip() for ln in (ch.get("lines") or [])):
        return True
    hud = raw.get("hud")
    if isinstance(hud, dict) and bool(hud.get("keys")):
        return True
    if isinstance(hud, list) and any(isinstance(h, dict) and bool(h.get("keys")) for h in hud):
        return True
    ab = raw.get("actionBar")
    if isinstance(ab, str) and ab.strip():
        return True
    if isinstance(ab, dict) and bool(str(ab.get("text") or "").strip() or ab.get("lines")):
        return True
    if isinstance(ab, list) and any(
        (isinstance(x, str) and x.strip()) or (isinstance(x, dict) and str(x.get("text") or "").strip())
        for x in ab
    ):
        return True
    return False


def _has_active_storm(raw: dict[str, Any]) -> bool:
    st = raw.get("storm")
    if isinstance(st, dict):
        ks = st.get("keys")
        if isinstance(ks, list) and any(
            isinstance(p, (list, tuple)) and len(p) >= 2 and isinstance(p[1], (int, float)) and not isinstance(p[1], bool) and float(p[1]) > 0.05
            for p in ks
        ):
            return True
    elif isinstance(st, list) and any(
        isinstance(p, (list, tuple)) and len(p) >= 2 and isinstance(p[1], (int, float)) and not isinstance(p[1], bool) and float(p[1]) > 0.05
        for p in st
    ):
        return True
    bolts = raw.get("bolts")
    return isinstance(bolts, list) and any(isinstance(b, dict) for b in bolts)


def _fig_pos_at_u(fs: dict[str, Any], u: float, prev_pt: list[float] | None = None) -> list[float] | None:
    p0, p1 = _fig_pos_endpoints(fs, prev_pt)
    if p0 is None:
        return None
    if p1 is None:
        return p0
    return [p0[i] + (p1[i] - p0[i]) * u for i in range(3)]


def _resolve_skin_path(proj_dir: Path, skin: str) -> Path | None:
    s = str(skin or "").strip().lstrip("/")
    if not s:
        return None
    fname = s if s.endswith(".png") else f"{s}.png"
    base = fname.split("/")[-1]
    cands = [
        ROOT / "assets" / "skins" / fname,
        ROOT / "mc-assets" / "custom" / "skins" / fname,
        ROOT / "public" / "mc-assets" / "entity" / "player" / fname,
        ROOT / "public" / "mc-assets" / "skins" / fname,
        proj_dir / "skins" / fname,
    ]
    for c in cands:
        if c.is_file():
            return c
    # Fallback to rendered preview cache (read-only!)
    prev_dir = ROOT / "public" / "mc-preview" / proj_dir.name
    if prev_dir.is_dir():
        for hit in sorted(prev_dir.rglob(base)):
            if hit.is_file():
                return hit
    return None


def _load_skin_rgba(path: Path) -> Any | None:
    key = str(path)
    if key in _SKIN_CACHE:
        return _SKIN_CACHE[key]
    try:
        import numpy as np
        from PIL import Image
        arr = np.array(Image.open(path).convert("RGBA"))
        _SKIN_CACHE[key] = arr
        return arr
    except Exception:
        _SKIN_CACHE[key] = None
        return None


def _has_crown_hat(arr: Any) -> bool:
    """Detect golden crown band on Minecraft skin hat layer (front/sides x=32..63, y=8..15).
    Requires a horizontal gold band (>=6/8 px on row y=10 or y=11) with notched/non-gold pixels above,
    distinguishing crowns (e.g. server_owner) from solid blonde bangs (e.g. server_friend_a).
    """
    try:
        if arr is None or arr.shape[0] < 16 or arr.shape[1] < 64:
            return False
        front = arr[8:13, 40:48]
        def _is_gold(px: Any) -> bool:
            return bool(px[3] > 128 and px[0] > 170 and px[1] > 120 and px[2] < 105)
        band_counts = [sum(1 for x in range(8) if _is_gold(front[r, x])) for r in range(5)]
        # Look for a full/near-full band row (r=1..4) whose row above is NOT solid blonde hair (<=6 gold px and has non-gold)
        for r in (2, 3, 4, 1):
            if band_counts[r] >= 6:
                above_gold = band_counts[r - 1]
                top_gold = band_counts[0] if r >= 2 else 0
                if above_gold <= 6 and top_gold <= 4:
                    return True
        return False
    except Exception:
        return False


def _actor_faces_in_scene_prop(
    sp: dict[str, Any],
    aid: str,
    fs: dict[str, Any],
    *,
    pos_override: list[float] | None = None,
    facing_override: float | None = None,
) -> bool:
    """True when an actor intentionally faces an in-scene prop/TV/phone/table/sign/door/chest.
    Used by BOTH common_sense.py (REAR_CAMERA_RAW) and preflight.py (BACK_TO_CAMERA) so we NEVER
    force actors to stare unnaturally at the camera!
    """
    raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
    tags_low = [str(t).lower() for t in (raw.get("tags") or [])]
    has_prop_tag = any(
        t in ("phone_call", "looking_at_prop", "target_prop", "watching_tv")
        or t.startswith(("looking_at_prop:", "target_prop:"))
        for t in tags_low
    )
    # Attached phone/book/map/screen held by this actor
    for bp in raw.get("blockProps") or []:
        if not isinstance(bp, dict):
            continue
        btags = {str(t).lower() for t in (bp.get("tags") or [])}
        if bp.get("attach") and any(isinstance(a, dict) and str(a.get("who") or "") == aid for a in bp["attach"]):
            if btags & _PROP_TAG_WORDS:
                return True
    at = pos_override
    if at is None:
        p0, _ = _fig_pos_endpoints(fs)
        at = p0
    fac = facing_override if facing_override is not None else fs.get("facing")
    if not isinstance(fac, (int, float)) and isinstance(fs.get("keys"), list) and fs["keys"]:
        if isinstance(fs["keys"][0], dict) and isinstance(fs["keys"][0].get("facing"), (int, float)):
            fac = fs["keys"][0]["facing"]
    cands: list[list[float]] = []
    for bp in raw.get("blockProps") or []:
        if not isinstance(bp, dict) or bp.get("attach"):
            continue
        btags = {str(t).lower() for t in (bp.get("tags") or [])}
        if btags & {"mirror_city", "sky_city", "earth", "planet", "cloud", "clouds"}:
            continue
        bpos, _ = _bp_at_frame(bp, 0.0)
        if btags & _PROP_TAG_WORDS:
            cands.append(bpos)
    for tx in raw.get("texts") or []:
        if isinstance(tx, dict) and _is_v3(tx.get("at")):
            cands.append([float(tx["at"][i]) for i in range(3)])
    for key in ("chests", "doors"):
        for obj in raw.get(key) or []:
            if isinstance(obj, dict) and _is_v3(obj.get("at")):
                cands.append([float(obj["at"][i]) for i in range(3)])
    for it in raw.get("items") or []:
        if isinstance(it, dict):
            pt = it.get("land") or it.get("from")
            if _is_v3(pt):
                cands.append([float(pt[i]) for i in range(3)])
    for pr in sp.get("props") or []:
        if isinstance(pr, dict) and not pr.get("heldBy") and _is_v3(pr.get("at")):
            cands.append([float(pr["at"][i]) for i in range(3)])
    if has_prop_tag and (cands or _has_phone_ui(raw) or any(isinstance(bp, dict) and bp.get("attach") for bp in (raw.get("blockProps") or []))):
        return True
    if not _is_v3(at) or not isinstance(fac, (int, float)):
        return False
    fx = -math.sin(math.radians(float(fac)))
    fz = math.cos(math.radians(float(fac)))
    for pt in cands:
        dx, dz = pt[0] - float(at[0]), pt[2] - float(at[2])
        dist = math.hypot(dx, dz)
        if 0.25 <= dist <= 6.5:
            if (fx * dx + fz * dz) / dist >= 0.55:
                return True
    return False


def _same_char_alt(cid_a: str, ca: dict[str, Any], cid_b: str, cb: dict[str, Any]) -> bool:
    """True only for deliberate alternate-universe/time-variant copies of the SAME character (e.g. hero vs toby-e2)."""
    if str(ca.get("altOf") or "") == cid_b or str(cb.get("altOf") or "") == cid_a:
        return True
    def _root_tag(cid: str, info: dict[str, Any]) -> tuple[str, bool]:
        tag = str(info.get("tag") or "").strip().lower()
        is_alt = bool(_ALT_SUFFIX_RE.search(cid)) or any(k in tag for k in ("earth-2", "earth 2", "(alt)", "mirror", "twin", "clone"))
        root = re.sub(r"\s*\([^)]*\)", "", tag).strip()
        root = _ALT_SUFFIX_RE.sub("", root or cid.lower()).strip()
        return root, is_alt
    is_kid_a = bool(ca.get("baby")) or float(ca.get("scale") or 1.0) < 0.85
    is_kid_b = bool(cb.get("baby")) or float(cb.get("scale") or 1.0) < 0.85
    ra, aa = _root_tag(cid_a, ca)
    rb, ab = _root_tag(cid_b, cb)
    # Never exempt baby/child reusing an adult parent's skin unless both roots explicitly match the same name!
    if is_kid_a != is_kid_b:
        return bool(ra and rb and ra == rb and ra not in ("kid", "baby", "child", "boy", "girl"))
    if ra and rb and ra == rb and (aa or ab):
        return True
    sa = Path(str(ca.get("skin") or "")).stem.lower()
    sb = Path(str(cb.get("skin") or "")).stem.lower()
    if sa and sb and bool(ca.get("upsideDown")) != bool(cb.get("upsideDown")):
        if sa in (sb + "_e2", sb + "-e2") or sb in (sa + "_e2", sa + "-e2"):
            return True
    return False


def _is_incursion_bp(bp: dict[str, Any]) -> bool:
    if not isinstance(bp, dict):
        return False
    tags = {str(t).lower() for t in (bp.get("tags") or [])}
    if tags & _INCURSION_TAGS:
        return True
    path_pts = bp.get("path") or []
    max_y = max((float(pt["at"][1]) for pt in path_pts if isinstance(pt, dict) and _is_v3(pt.get("at"))), default=0.0)
    wide = any(
        isinstance(bx, dict) and _is_v3(bx.get("size"))
        and float(bx["size"][0]) >= 8.0 and float(bx["size"][2]) >= 6.0 and float(bx["size"][1]) <= 3.5
        for bx in (bp.get("boxes") or [])
    )
    return max_y >= 9.0 and wide


def _read_json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _load_set_cells(vf: Path, max_fill_vol: int = 4000) -> dict[tuple[int, int, int], str]:
    vd = _read_json(vf)
    pal = vd.get("palette") or {}
    cells: dict[tuple[int, int, int], str] = {}
    for op in vd.get("ops") or []:
        bname = str(pal.get(op.get("block"), op.get("block")) or "").split("[")[0].replace("minecraft:", "").strip().lower()
        is_air = not bname or bname in ("air", "cave_air", "void_air")
        if op.get("op") == "block" and isinstance(op.get("at"), list) and len(op["at"]) >= 3:
            key = (int(op["at"][0]), int(op["at"][1]), int(op["at"][2]))
            if is_air:
                cells.pop(key, None)
            else:
                cells[key] = bname
        elif op.get("op") == "fill" and isinstance(op.get("from"), list) and isinstance(op.get("to"), list):
            a, b = op["from"], op["to"]
            vol = (abs(int(b[0]) - int(a[0])) + 1) * (abs(int(b[1]) - int(a[1])) + 1) * (abs(int(b[2]) - int(a[2])) + 1)
            is_thin_slab = abs(int(b[1]) - int(a[1])) <= 1
            if vol > (18000 if is_thin_slab else max_fill_vol):
                continue
            for y in range(min(int(a[1]), int(b[1])), max(int(a[1]), int(b[1])) + 1):
                for z in range(min(int(a[2]), int(b[2])), max(int(a[2]), int(b[2])) + 1):
                    for x in range(min(int(a[0]), int(b[0])), max(int(a[0]), int(b[0])) + 1):
                        if is_air:
                            cells.pop((x, y, z), None)
                        else:
                            cells[(x, y, z)] = bname
    return cells


def _sky_struct_ymin(cells: dict[tuple[int, int, int], str]) -> int | None:
    ys = [
        p[1] for p, bn in cells.items()
        if p[1] >= 6 and (any(sb in bn for sb in _STRUCT_BLKS) or any(pb in bn for pb in _PLANET_BLKS))
        and "leaves" not in bn
    ]
    return min(ys) if ys else None


def check_shot_rear_cam(sid: str, sp: dict[str, Any]) -> str | None:
    """Return error string if raw.cam[0] stares straight at the back of every framed subject actor.
    Smart exemption: actors intentionally facing an in-scene prop/TV/phone/table/sign/door/chest
    are NOT forced to stare at the camera!
    """
    raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
    tags = [str(t).lower() for t in (raw.get("tags") or [])]
    cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
    preset = str(cam.get("shot") or "")
    if preset in _REAR_PRESETS or preset == "pov" or any(
        t.startswith(("allow_rear", "looking_at_prop", "target_prop")) or t in ("phone_call", "watching_tv")
        for t in tags
    ):
        return None
    rc = raw.get("cam") or []
    if not rc or not isinstance(rc[0], dict) or not isinstance(rc[0].get("pos"), list):
        return None
    cp = rc[0]["pos"]
    figs = _effective_figs(sp)
    subj_raw = str(cam.get("subject") or "")
    subj_ids = (
        {x.strip() for x in subj_raw.split(":", 1)[1].split(",") if x.strip()}
        if subj_raw.startswith(("two:", "group:"))
        else ({subj_raw.replace("face:", "").strip()} if subj_raw else set())
    )
    all_dots: list[float] = []
    subj_dots: list[float] = []
    prop_exempt_any = False
    for aid, fs in figs.items():
        if not isinstance(fs, dict) or fs.get("hidden"):
            continue
        fac = fs.get("facing")
        if not isinstance(fac, (int, float)) and isinstance(fs.get("keys"), list) and fs["keys"]:
            if isinstance(fs["keys"][0], dict) and isinstance(fs["keys"][0].get("facing"), (int, float)):
                fac = fs["keys"][0]["facing"]
        at = fs.get("at")
        if not isinstance(at, list) and isinstance(fs.get("walk"), dict):
            via = fs["walk"].get("via") or []
            at = next((v for v in reversed(via) if isinstance(v, list) and len(v) >= 3), None)
        if not isinstance(at, list):
            p0_k, _ = _fig_pos_endpoints(fs)
            at = p0_k
        if not isinstance(at, list) or len(at) < 3 or not isinstance(fac, (int, float)):
            continue
        if _actor_faces_in_scene_prop(sp, aid, fs, pos_override=at, facing_override=float(fac)):
            if not subj_ids or aid in subj_ids:
                prop_exempt_any = True
            continue
        vx, vz = float(cp[0]) - float(at[0]), float(cp[2]) - float(at[2])
        vl = math.hypot(vx, vz)
        if vl < 0.8:
            continue
        fx = -math.sin(math.radians(float(fac)))
        fz = math.cos(math.radians(float(fac)))
        dval = (fx * vx + fz * vz) / vl
        all_dots.append(dval)
        if aid in subj_ids:
            subj_dots.append(dval)
    if prop_exempt_any:
        return None
    chk = subj_dots if subj_dots else all_dots
    if chk and all(d < -0.35 for d in chk):
        return f"{sid}(dot={max(chk):.2f})"
    return None


def check_common_sense(
    proj_dir: Path,
    *,
    ak: dict[str, Any] | None = None,
    cues: dict[str, str] | None = None,
    include_world_bounds: bool = False,
    include_tester_warns: bool = False,
) -> tuple[list[str], list[str]]:
    """Run all common-sense physics, continuity, grounding, and literal narration-truth checks.

    Returns (fails, warns) with `[<slug>] FAIL:` / `[<slug>] WARN:` prefixes.
    """
    slug = proj_dir.name
    fails: list[str] = []
    warns: list[str] = []

    def fail(msg: str) -> None:
        fails.append(f"[{slug}] FAIL: {msg}")

    def warn(msg: str) -> None:
        warns.append(f"[{slug}] WARN: {msg}")

    if ak is None:
        ak = _read_json(proj_dir / "anim" / "autokey.json")
    shots = ak.get("shots") if isinstance(ak.get("shots"), dict) else {}
    cast = ak.get("cast") if isinstance(ak.get("cast"), dict) else {}
    topic = str(ak.get("topic") or _read_json(proj_dir / "anim" / "project.json").get("topic") or "")
    if not shots:
        return fails, warns

    if cues is None and (proj_dir / "narration.md").is_file():
        try:
            import director_contract as dc
            cues = dc.parse_narration(proj_dir / "narration.md")
        except Exception:
            cues = {}
    cues = cues or {}

    unique_sets = {str(sp.get("set") or "") for sp in shots.values() if isinstance(sp, dict) and sp.get("set")}
    sets_dir = proj_dir / "sets"
    set_cells_cache: dict[str, dict[tuple[int, int, int], str]] = {}
    set_ymin_cache: dict[str, int | None] = {}

    # 1. FLOATING_STRUCTURE_DETACHED (midair buildings / detached floating islands / twig bridges!)
    float_hits: list[str] = []
    if sets_dir.is_dir():
        for vf in sorted(sets_dir.glob("*.voxel.json")):
            sname = vf.stem.replace(".voxel", "")
            if sname not in unique_sets:
                continue
            bd_path = sets_dir / f"{sname}.backdrop.json"
            bd_s = _read_json(bd_path) if bd_path.is_file() else {}
            if str(bd_s.get("mode") or "").lower() == "void":
                continue
            cells = _load_set_cells(vf)
            set_cells_cache[sname] = cells
            set_ymin_cache[sname] = _sky_struct_ymin(cells)
            struct_pts = {
                p for p, bn in cells.items()
                if p[1] >= 5 and any(sb in bn for sb in _STRUCT_BLKS) and "leaves" not in bn and "cloud" not in bn
            }
            seen_s: set[tuple[int, int, int]] = set()
            for seed_p in struct_pts:
                if seed_p in seen_s:
                    continue
                comp: set[tuple[int, int, int]] = set()
                stack = [seed_p]
                seen_s.add(seed_p)
                while stack:
                    cur = stack.pop()
                    comp.add(cur)
                    cx, cy, cz = cur
                    for dx, dy, dz in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                        nb = (cx + dx, cy + dy, cz + dz)
                        if nb in struct_pts and nb not in seen_s:
                            seen_s.add(nb)
                            stack.append(nb)
                if len(comp) < 20:
                    continue
                y_min = min(p[1] for p in comp)
                y_max = max(p[1] for p in comp)
                # True 3D connectivity down to ground (handles pitched hollow roofs, arches & windows cleanly!)
                grounded = False
                g_seen = set(comp)
                g_stack = [p for p in comp if p[1] == y_min]
                while g_stack and not grounded:
                    gx, gy, gz = g_stack.pop()
                    if gy <= 1:
                        grounded = True
                        break
                    for dx, dy, dz in ((0, -1, 0), (1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1)):
                        nb = (gx + dx, gy + dy, gz + dz)
                        if nb[1] < 0 or nb in g_seen:
                            continue
                        bn_nb = cells.get(nb)
                        if bn_nb and "air" not in bn_nb and "leaves" not in bn_nb and "cloud" not in bn_nb:
                            if nb[1] <= 1:
                                grounded = True
                                break
                            g_seen.add(nb)
                            g_stack.append(nb)
                if grounded:
                    continue
                top_xy = {(x, z) for x, y, z in comp if y == y_max}
                anchored_xy = sum(
                    1 for x, z in top_xy
                    if any(
                        (x, y_max + dy, z) in cells
                        and any(t in cells[(x, y_max + dy, z)] for t in ("grass_block", "moss_block", "dirt", "stone", "deepslate", *_PLANET_BLKS))
                        for dy in (1, 2)
                    )
                )
                if not top_xy or (anchored_xy / len(top_xy)) < 0.50:
                    float_hits.append(f"{sname}(y={y_min}..{y_max},n={len(comp)},anc={anchored_xy}/{len(top_xy)})")
                    continue
                hx0, hx1 = min(p[0] for p in comp), max(p[0] for p in comp)
                hz0, hz1 = min(p[2] for p in comp), max(p[2] for p in comp)
                local_crust = {
                    (x, y, z) for (x, y, z), bn in cells.items()
                    if (hx0 - 5) <= x <= (hx1 + 5) and (hz0 - 5) <= z <= (hz1 + 5)
                    and y_max + 1 <= y <= y_max + 8
                    and any(t in bn for t in ("grass_block", "moss_block", "dirt", "stone", "deepslate", *_PLANET_BLKS))
                }
                if len(local_crust) < len(top_xy) * 4.0:
                    float_hits.append(f"{sname}(floating_house_island,y={y_min}..{y_max},local_crust={len(local_crust)}<{len(top_xy)*4})")
    if float_hits:
        fail(
            f"FLOATING_STRUCTURE_DETACHED: detached midair building/island detected: {float_hits[:4]}! "
            "FIX: anchor buildings cleanly to ground `y=0`, OR embed upside-down buildings flush into a broad continuous overhead planet crust (never a floating slab or thin twig tether in front of a sphere!)."
        )

    # 2. Optional standalone world-cutoff check (used when CLI / standalone checks run)
    if include_world_bounds and sets_dir.is_dir():
        small_w: list[str] = []
        bad_bd: list[str] = []
        for vf in sorted(sets_dir.glob("*.voxel.json")):
            sname = vf.stem.replace(".voxel", "")
            if sname not in unique_sets:
                continue
            vd = _read_json(vf)
            sky_p = str(((vd.get("sky") or {}).get("preset")) or "").lower()
            if sky_p in ("cave", "end") or any(tok in sname.lower() for tok in _INDOOR_TOKENS):
                continue
            pal = vd.get("palette") or {}
            gx0, gx1, gz0, gz1 = 10**9, -(10**9), 10**9, -(10**9)
            for op in vd.get("ops") or []:
                braw = str(pal.get(op.get("block"), op.get("block")) or "").split("[")[0].replace("minecraft:", "")
                if not any(gn in braw for gn in _GROUND_BLKS):
                    continue
                if op.get("op") == "fill" and isinstance(op.get("from"), list) and isinstance(op.get("to"), list):
                    a, b = op["from"], op["to"]
                    if min(int(a[1]), int(b[1])) <= 2 and (abs(int(b[0]) - int(a[0])) + 1) * (abs(int(b[2]) - int(a[2])) + 1) >= 4:
                        gx0, gx1 = min(gx0, int(a[0]), int(b[0])), max(gx1, int(a[0]), int(b[0]))
                        gz0, gz1 = min(gz0, int(a[2]), int(b[2])), max(gz1, int(a[2]), int(b[2]))
            if gx1 >= gx0 and gz1 >= gz0 and ((gx1 - gx0 + 1) < 40 or (gz1 - gz0 + 1) < 40):
                small_w.append(f"{sname}({gx1-gx0+1}x{gz1-gz0+1})")
            bd_p = sets_dir / f"{sname}.backdrop.json"
            bd = _read_json(bd_p) if bd_p.is_file() else {}
            if not bd_p.is_file():
                bad_bd.append(f"{sname}(missing)")
            elif bd.get("off") is True and str(bd.get("mode") or "land").lower() != "void":
                bad_bd.append(f"{sname}(off=true)")
            elif str(bd.get("mode") or "land").lower() in ("", "land", "ocean") and int(bd.get("radius") or 0) < 150:
                bad_bd.append(f"{sname}(radius={int(bd.get('radius') or 0)}<150)")
        if small_w:
            fail(f"WORLD_TOO_SMALL: outdoor set(s) {small_w[:6]} have ground footprint < 40×40 blocks!")
        if bad_bd:
            fail(f"BACKDROP_DISABLED_CUT_WORLD: outdoor set(s) {bad_bd[:6]} lack `radius >= 150` `.backdrop.json`!")

    # 3. Shot-level checks: rear camera, prop IDs in hands, unsupported Tester acts, literal narration events, world motion!
    rear_raw_hits: list[str] = []
    prop_id_hits: list[str] = []
    crash_miss: list[str] = []
    baby_miss: list[str] = []
    cry_miss: list[str] = []
    motion_frozen: list[str] = []
    unsupported_acts: list[str] = []

    try:
        from verify_tester import TESTER_SUPPORTED_ACTS
    except Exception:
        TESTER_SUPPORTED_ACTS = set()

    sorted_sids = sorted(shots.keys(), key=_shot_sort_key)
    prev_sky_ymin: int | None = None
    prev_set_name = ""
    for sid in sorted_sids:
        sp = shots[sid] if isinstance(shots[sid], dict) else {}
        raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
        figs = _effective_figs(sp)
        acts = sp.get("acts") or {}
        sname = str(sp.get("set") or "")

        rh = check_shot_rear_cam(sid, sp)
        if rh:
            rear_raw_hits.append(rh)

        for aid, seq in (raw.get("held") or {}).items():
            if isinstance(seq, list):
                for ev in seq:
                    if isinstance(ev, dict) and isinstance(ev.get("item"), str) and _PROP_ID_RE.match(ev["item"]):
                        prop_id_hits.append(f"{sid}:{aid}->{ev['item']}")

        if include_tester_warns and TESTER_SUPPORTED_ACTS:
            for aid, alst in acts.items():
                if not isinstance(alst, list):
                    continue
                for a in alst:
                    if isinstance(a, dict) and a.get("kind") and a["kind"] not in TESTER_SUPPORTED_ACTS:
                        unsupported_acts.append(f"{sid}:{aid}:{a['kind']}")

        cur_ymin = set_ymin_cache.get(sname)
        if topic != "simulation" and cues:
            txt = str(cues.get(sid) or "").strip()
            tlow = txt.lower()
            if txt:
                if _CRASH_RE.search(tlow) and not _CRASH_NEG_RE.search(tlow):
                    has_fx = bool(raw.get("booms") or raw.get("bursts") or raw.get("shake"))
                    has_crash_set = any(tok in sname.lower() for tok in ("crash", "road", "car", "wreck", "accident", "street"))
                    has_fb = bool(raw.get("flashback"))
                    if not (has_fx and (has_crash_set or has_fb)):
                        crash_miss.append(sid)
                if _YOUNG_SELF_RE.search(tlow):
                    has_kid = any(
                        isinstance(cast.get(aid), dict) and (
                            bool(cast[aid].get("baby"))
                            or float(cast[aid].get("scale") or 1.0) < 0.78
                            or float(cast[aid].get("h") or 1.8) < 1.2
                        )
                        for aid in figs
                    )
                    if not has_kid:
                        baby_miss.append(sid)
                if _CRY_RE.search(tlow):
                    has_cry = any(
                        isinstance(a, dict) and a.get("kind") == "expr" and str(a.get("expr") or "") in ("sad", "happy_tears", "cry")
                        for alst in acts.values() if isinstance(alst, list) for a in alst
                    )
                    if not has_cry:
                        cry_miss.append(sid)
                if _SKY_APPROACH_RE.search(tlow):
                    sky_dropped = (
                        cur_ymin is not None
                        and prev_sky_ymin is not None
                        and (prev_sky_ymin - cur_ymin) >= 2
                    )
                    has_dyn_fx = bool(raw.get("booms") or raw.get("shake") or raw.get("items") or raw.get("bursts"))
                    if not sky_dropped and not has_dyn_fx and (sname == prev_set_name or cur_ymin is None):
                        motion_frozen.append(sid)

        if cur_ymin is not None:
            prev_sky_ymin = cur_ymin
        prev_set_name = sname

    # Tragic ending + Subscribe CTA check
    if topic != "simulation" and sorted_sids and cues:
        tail_txt = " ".join(str(cues.get(s) or "") for s in sorted_sids[-3:])
        if _TRAGIC_RE.search(tail_txt) and _CTA_RE.search(str(cues.get(sorted_sids[-1]) or "")):
            fail("DEAD_ENDING_CTA: tragic/emotional ending ruined by a 'Subscribe / like' CTA! Cut the CTA and end on quiet `fadeBlack`.")

    if rear_raw_hits:
        fail(
            f"REAR_CAMERA_RAW: shot(s) {rear_raw_hits[:8]} film the BACK of every actor's head (all dot < -0.35)! "
            "FIX: shoot from a 3/4 front/side angle (actor `facing` turned toward camera-side, dot >= -0.25) so viewers see faces & emotion!"
        )
    if prop_id_hits:
        fail(f"PROP_ID_AS_ITEM: `raw.held` uses prop IDs instead of item names: {prop_id_hits[:6]}!")
    if crash_miss:
        fail(
            f"NARRATION_CRASH_MISSING: shot(s) {crash_miss[:6]} narrate a crash/accident WITHOUT a crash set + boom/burst/shake flashback! "
            "FIX: add a real `road-crash` set using `st.add_car(..., wrecked=True)` + sepia `flashback` + `bursts`/`booms`/`shake`."
        )
    if baby_miss:
        fail(
            f"NARRATION_YOUNGER_SELF_MISSING: shot(s) {baby_miss[:6]} mention being a baby/toddler/young kid WITHOUT a visible `baby: True` / child-scale actor in that shot! "
            "FIX: stage a distinct `kid-fb` cast member with `baby: True` (or `scale: 0.62`) right in that flashback shot."
        )
    if cry_miss:
        fail(
            f"NARRATION_CRY_MISSING_EXPR: shot(s) {cry_miss[:6]} narrate crying/tears WITHOUT `sad` or `happy_tears` `expr`! "
            "FIX: add `{\"kind\": \"expr\", \"f\": ..., \"expr\": \"happy_tears\"}` (or `\"sad\"`)."
        )
    if motion_frozen:
        fail(
            f"WORLD_MOTION_FROZEN: shot(s) {motion_frozen[:6]} narrate something moving/sinking closer, yet the sky structure did NOT drop >=2 blocks AND no shake/boom/burst/item motion ran! "
            "FIX: drop the sky structure (`deck_y`) across sets and add `shake` / falling dust `bursts` so viewers SEE the descent!"
        )
    if unsupported_acts:
        warn(
            f"UNSUPPORTED_TESTER_ACT: {len(unsupported_acts)} act(s) won't animate in Tester preview ({unsupported_acts[:6]}) — prefer `crouch`/`kneel`/`sit`/`armsUp`/`headDrop`/`patChest`."
        )

    # 3. ROBOTIC_CRABWALK_MOONWALK — ban walking sideways or backward while facing straight at the camera!
    crab_hits: list[str] = []
    for sid in sorted_sids:
        sp = shots.get(sid)
        if not isinstance(sp, dict):
            continue
        raw_s = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
        tags_s = {str(t).lower() for t in (raw_s.get("tags") or [])}
        if tags_s & {"allow_strafe", "allow_moonwalk", "backstep", "hug"}:
            continue
        acts_s = sp.get("acts") if isinstance(sp.get("acts"), dict) else {}
        figs_s = _effective_figs(sp)
        for fid, fv in figs_s.items():
            if not isinstance(fv, dict) or fv.get("hidden"):
                continue
            a_kinds = {str(a.get("kind") or "") for a in (acts_s.get(fid) or []) if isinstance(a, dict)}
            if "backWalk" in a_kinds:
                continue
            wk = fv.get("walk")
            via = [p for p in (wk.get("via") or []) if isinstance(p, list) and len(p) == 3] if isinstance(wk, dict) else []
            fac = fv.get("facing")
            if len(via) < 2:
                ks_c = [k for k in (fv.get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
                if len(ks_c) >= 2:
                    via = [ks_c[0]["at"], ks_c[-1]["at"]]
                    if not isinstance(fac, (int, float)) or isinstance(fac, bool):
                        fac = ks_c[0].get("facing")
                    # Ensure facing stays aligned with mid-segment too
                    if isinstance(ks_c[-1].get("facing"), (int, float)) and abs(_norm_yaw_deg(float(ks_c[-1]["facing"]) - float(fac or 0.0))) > 45.0:
                        continue
            if len(via) < 2:
                continue
            dx = float(via[-1][0]) - float(via[0][0])
            dz = float(via[-1][2]) - float(via[0][2])
            dist = math.hypot(dx, dz)
            if dist < 0.40:
                continue
            fac = fv.get("facing")
            if not isinstance(fac, (int, float)) or isinstance(fac, bool):
                continue
            rad = math.radians(float(fac))
            fx, fz = -math.sin(rad), math.cos(rad)
            dot_wf = (dx / dist) * fx + (dz / dist) * fz
            if dot_wf < 0.25:
                crab_hits.append(f"{sid}:{fid}(dot={dot_wf:.2f},dist={dist:.2f}m)")
    if crab_hits:
        fail(
            f"ROBOTIC_CRABWALK_MOONWALK: actor(s) walk sideways/backward while facing away from travel path in {crab_hits[:6]}! "
            "FIX: omit `facing` in `walk_path()` (or set facing = travel yaw) so actors walk forward naturally — never sideways/backward staring at the camera!"
        )

    # 4. PLANET_HOOK_OVERLAP — two animated earth/planet blockProps in Shot 01 (hook) must NEVER already collide/overlap!
    planet_overlap_hits: list[str] = []
    if sorted_sids:
        s0_id = sorted_sids[0]
        s0 = shots.get(s0_id) or {}
        s0_raw = s0.get("raw") if isinstance(s0.get("raw"), dict) else {}
        s0_dur = int(s0_raw.get("dur") or 60)
        p_props = [
            bp for bp in (s0_raw.get("blockProps") or [])
            if isinstance(bp, dict) and any(t in ("planet", "earth") for t in (bp.get("tags") or []))
            and isinstance(bp.get("path"), list) and len(bp["path"]) >= 1
        ]
        if len(p_props) >= 2:
            def _bp_radius(bp: dict) -> float:
                mr = 0.0
                for bx in (bp.get("boxes") or []):
                    if not isinstance(bx, dict):
                        continue
                    ox, oy, oz = (bx.get("off") or [0, 0, 0])[:3]
                    sx, sy, sz = (bx.get("size") or [0, 0, 0])[:3]
                    mr = max(mr, math.sqrt((abs(float(ox)) + float(sx) * 0.5) ** 2 + (abs(float(oy)) + float(sy) * 0.5) ** 2 + (abs(float(oz)) + float(sz) * 0.5) ** 2))
                return mr

            def _bp_at(bp: dict, fq: float) -> tuple[float, float, float]:
                ks = bp["path"]
                if len(ks) == 1 or fq <= _safe_f(ks[0].get("f"), 0.0):
                    p = ks[0].get("at") or [0, 0, 0]
                    return (float(p[0]), float(p[1]), float(p[2]))
                for i in range(1, len(ks)):
                    f0, f1 = _safe_f(ks[i - 1].get("f"), 0.0), _safe_f(ks[i].get("f"), 0.0)
                    if fq <= f1 or i == len(ks) - 1:
                        t = 1.0 if f1 <= f0 else max(0.0, min(1.0, (fq - f0) / (f1 - f0)))
                        p0, p1 = ks[i - 1].get("at") or [0, 0, 0], ks[i].get("at") or [0, 0, 0]
                        return (float(p0[0]) + (float(p1[0]) - float(p0[0])) * t,
                                float(p0[1]) + (float(p1[1]) - float(p0[1])) * t,
                                float(p0[2]) + (float(p1[2]) - float(p0[2])) * t)
                p = ks[-1].get("at") or [0, 0, 0]
                return (float(p[0]), float(p[1]), float(p[2]))

            r0, r1 = _bp_radius(p_props[0]), _bp_radius(p_props[1])
            min_gap = 999.0
            for fq in range(0, max(1, s0_dur), 6):
                a = _bp_at(p_props[0], float(fq))
                b = _bp_at(p_props[1], float(fq))
                min_gap = min(min_gap, math.dist(a, b) - (r0 + r1))
            if min_gap < 2.0:
                planet_overlap_hits.append(f"{s0_id}(min_gap={min_gap:.1f}m<2.0m)")
    if planet_overlap_hits:
        fail(
            f"PLANET_HOOK_OVERLAP: approaching planet/earth blockProps in the hook already collide/overlap: {planet_overlap_hits}! "
            "FIX: keep >=2.0 blocks of clear dark space gap throughout Shot 01 so they visibly DRIFT closer instead of starting collided."
        )

    # 5. LAZY_VANILLA_ITEM_STANDIN — ban gold/iron bars, bricks, plain paper, or yellow MC clocks
    #    standing in for narrated non-Minecraft objects (keys, gears, origami stars, watches, phones, etc.)!
    standin_hits: list[str] = []
    _ingot_items = {"iron_ingot", "gold_ingot", "copper_ingot", "brick", "nether_brick", "emerald", "diamond"}
    _ingot_obj_re = re.compile(
        r"\b(keys?|spare\s+keys?|car\s+keys?|bike\s+gear|gears?|cogs?|sprockets?|wallets?|phones?|smartphones?|"
        r"laptops?|medals?|troph(?:y|ies)|wristwatches?|pocket\s+watch(?:es)?|watch|cameras?|remotes?|"
        r"dinner\s+plates?|plates?|mugs?|cups?|headphones|earbuds|umbrellas?|backpacks?|ring)\b",
        re.I,
    )
    _paper_obj_re = re.compile(r"\b(origami|paper\s+star|folded\s+(?:paper\s+)?star|smartphone|phone|polaroid|passport|photo(?:graph)?)\b", re.I)
    _watch_obj_re = re.compile(r"\b(wrist\s*watch|pocket\s*watch|stopwatch|watch|alarm\s+clock)\b", re.I)
    if topic != "simulation" and cues:
        for sid in sorted_sids:
            sp = shots.get(sid)
            if not isinstance(sp, dict):
                continue
            txt = str(cues.get(sid) or "")
            if not txt:
                continue
            raw_s = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
            held_map = raw_s.get("held") if isinstance(raw_s.get("held"), dict) else {}
            bp_tags = {
                str(t).lower()
                for bp in (raw_s.get("blockProps") or [])
                if isinstance(bp, dict)
                for t in (bp.get("tags") or [])
            }
            held_items = {
                str(e.get("item")).strip().lower().removeprefix("minecraft:")
                for seq in held_map.values() if isinstance(seq, list)
                for e in seq if isinstance(e, dict) and e.get("item")
            }
            bad_ingot = sorted(held_items & _ingot_items)
            if bad_ingot:
                m = _ingot_obj_re.search(txt)
                if m and m.group(1).lower() not in {"emerald", "diamond", "gold", "iron", "brick"}:
                    if not (bp_tags & {"key", "keys", "gear", "cog", "watch", "phone", "wallet", "plate", "star", "mug", "cup", "ring"}):
                        standin_hits.append(f"{sid}:held={bad_ingot} for '{m.group(1)}'")
            if "paper" in held_items:
                m = _paper_obj_re.search(txt)
                if m and not (bp_tags & {"star", "origami", "phone", "photo"}):
                    standin_hits.append(f"{sid}:held=['paper'] for '{m.group(1)}'")
            if "clock" in held_items:
                m = _watch_obj_re.search(txt)
                if m and not (bp_tags & {"watch", "stopwatch"}):
                    standin_hits.append(f"{sid}:held=['clock'] for '{m.group(1)}'")
    if standin_hits:
        fail(
            f"LAZY_VANILLA_ITEM_STANDIN: unrelated Minecraft item used instead of a custom voxel prop in {standin_hits[:6]}! "
            "FIX: if the item doesn't exist in Minecraft or doesn't look like what the narrator described (keys, bike gear, origami star, pocket watch, phone, plate), "
            "build a textured custom `blockProps` voxel prop (tagged e.g. `[\"custom_prop\", \"keys\"]`) instead of holding `iron_ingot`/`gold_ingot`/`paper`/`clock`!"
        )

    # ── INVALID_WHIP_SPEC & SKY_WORLD_SINGLE_SLAB (Zero TapperFx crash & full descending Earth-2 skyline!) ──
    whip_hits: list[str] = []
    slab_hits: list[str] = []
    flat_hits: list[str] = []
    for sid, sh in shots.items():
        if not isinstance(sh, dict):
            continue
        raw = sh.get("raw") if isinstance(sh.get("raw"), dict) else {}
        if "whip" in raw and raw["whip"] is not None:
            w = raw["whip"]
            if not isinstance(w, list):
                whip_hits.append(f"{sid}:whip={type(w).__name__}")
            else:
                for wi in w:
                    _wf = wi.get("f") if isinstance(wi, dict) else None
                    _wf_ok = (
                        (isinstance(_wf, (int, float)) and not isinstance(_wf, bool) and math.isfinite(float(_wf)))
                        or (isinstance(_wf, str) and bool(re.fullmatch(r"@[\w'\-.#+]+|(?:mid|end)(?:[+-]\d+)?", _wf.strip())))
                    )
                    if (
                        not isinstance(wi, dict)
                        or str(wi.get("dir", "h")) not in ("h", "v")
                        or not _wf_ok
                        or ("len" in wi and (not isinstance(wi["len"], (int, float)) or isinstance(wi["len"], bool) or float(wi["len"]) <= 0))
                        or ("amt" in wi and (not isinstance(wi["amt"], (int, float)) or isinstance(wi["amt"], bool) or not math.isfinite(float(wi["amt"]))))
                    ):
                        whip_hits.append(f"{sid}:bad_whip={wi}")
        for bi, bp in enumerate(raw.get("blockProps") or []):
            if not isinstance(bp, dict):
                continue
            tags = {str(t).lower() for t in (bp.get("tags") or [])}
            boxes = bp.get("boxes") or []
            # Tagless detection: catch elevated floating slabs even if a lazy AI omits "mirror_city" tags or raises via box.off[1]!
            path_pts = bp.get("path") or []
            max_path_y = max(
                (float(pt["at"][1]) for pt in path_pts if isinstance(pt, dict) and len(pt.get("at") or []) == 3 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in pt["at"][:3])),
                default=0.0,
            )
            slab_ref_y = 0.0
            slab_ref_z = 0.0
            has_elev_wide_slab = False
            for bx in boxes:
                if not isinstance(bx, dict) or len(bx.get("size") or []) != 3:
                    continue
                sx, sy, sz = float(bx["size"][0]), float(bx["size"][1]), float(bx["size"][2])
                if max(sx, sz) >= 8.0 and min(sx, sz) >= 6.0 and sy <= 3.0:
                    boff = bx.get("off") or bx.get("at") or bx.get("pos") or [0.0, 0.0, 0.0]
                    by_off = float(boff[1]) if len(boff) == 3 and isinstance(boff[1], (int, float)) else 0.0
                    bz_off = float(boff[2]) if len(boff) == 3 and isinstance(boff[2], (int, float)) else 0.0
                    if max_path_y + by_off >= 9.0:
                        has_elev_wide_slab = True
                        slab_ref_y = by_off
                        slab_ref_z = bz_off
                        break
            is_sky_city = bool(tags & {"sky_city", "mirror_city", "inverted_city", "upper_earth"}) or (
                has_elev_wide_slab and not (tags & {"earth", "planet", "cloud", "clouds", "sun", "moon", "billboard"})
            )
            if is_sky_city:
                # Count distinct skyscrapers/street/tree boxes placed behind/below the terrace (z <= slab_z - 8 or y <= slab_y - 1.2)
                bg_boxes = [
                    bx for bx in boxes
                    if isinstance(bx, dict)
                    and len(bx.get("off") or bx.get("at") or bx.get("pos") or []) == 3
                    and (
                        float((bx.get("off") or bx.get("at") or bx.get("pos"))[2]) <= slab_ref_z - 8.0
                        or float((bx.get("off") or bx.get("at") or bx.get("pos"))[1]) <= slab_ref_y - 1.2
                    )
                ]
                if len(bg_boxes) < 12:
                    slab_hits.append(f"{sid}:bp[{bi}] only {len(bg_boxes)} bg city/street boxes")
            # FLAT_COLOR_PLASTIC_PROP: block flat untextured hex boxes on custom voxel models (>= 4 boxes, >50% untextured)
            if len(boxes) >= 4 and not (tags & {"ui", "hud", "fx", "glow", "beam", "ring", "aura"}):
                untex = sum(1 for bx in boxes if isinstance(bx, dict) and not bx.get("tex") and bx.get("color"))
                if untex > len(boxes) * 0.5:
                    flat_hits.append(f"{sid}:bp[{bi}] {untex}/{len(boxes)} flat-color boxes")
    if flat_hits:
        fail(
            f"FLAT_COLOR_PLASTIC_PROP: custom voxel props use flat hex colors instead of Minecraft textures in {flat_hits[:6]}! "
            "FIX: use real `\"tex\": \"block/...\"` + `\"uv\": [w, h]` repeats on every box (zero plastic untextured blobs)."
        )
    if whip_hits:
        fail(
            f"INVALID_WHIP_SPEC: bad `raw.whip` shape in {whip_hits[:6]} (crashes Remotion TapperFx.tsx:411)! "
            "FIX: pass `raw.whip` as a list of `{f: int, dir: \"h\"|\"v\", len: int}` dicts."
        )
    if slab_hits:
        fail(
            f"SKY_WORLD_SINGLE_SLAB: descending Earth/sky city looks like one isolated floating slab in {slab_hits[:4]}! "
            "FIX: add inverted skyscrapers with glowing windows, asphalt street + lane stripes + crosswalk, streetlamps & leafy trees inside the portrait camera frustum (`z <= -8`, hanging below the slab) behind the mirrored roof!"
        )

    # ── 6. Deterministic Visual-Quality & Honesty Gates (impossible to dodge via omitted tags/docs) ──
    shot_durs = _load_shot_durs(proj_dir, shots)
    aspect = (16.0 / 9.0) if topic in ("story-time", "simulation") else (9.0 / 16.0)
    all_nar_low = " ".join(str(cues.get(s) or "") for s in sorted_sids).lower()

    # Load set sky metadata & voxel grids lazily for every used set
    set_sky_cache: dict[str, str] = {}
    set_void_cache: dict[str, bool] = {}
    if sets_dir.is_dir():
        for sn in unique_sets:
            vf = sets_dir / f"{sn}.voxel.json"
            if vf.is_file():
                vd_s = _read_json(vf)
                set_sky_cache[sn] = str(((vd_s.get("sky") or {}).get("preset")) or "").strip().lower()
                if sn not in set_cells_cache:
                    set_cells_cache[sn] = _load_set_cells(vf)
                    set_ymin_cache[sn] = _sky_struct_ymin(set_cells_cache[sn])
            bd_p = sets_dir / f"{sn}.backdrop.json"
            set_void_cache[sn] = bd_p.is_file() and str(_read_json(bd_p).get("mode") or "").lower() == "void"

    walk_in_place_hits: list[str] = []
    lookup_streaks: list[str] = []
    cur_lookup_streak: list[str] = []
    pose_consec_hits: list[str] = []
    pose_seen: dict[tuple, list[str]] = {}
    prev_pose_sig: tuple | None = None
    prev_pose_sid: str = ""
    gaze_hits: list[str] = []
    text_support_hits: list[str] = []
    clipped_text_hits: list[str] = []
    prop_phasing_hits: list[str] = []
    sit_submerged_hits: list[str] = []
    side_talk_shots: list[str] = []
    phone_ui_hits: list[str] = []
    rain_static_hits: list[str] = []
    spawn_pop_hits: list[str] = []
    teleport_hits: list[str] = []
    chair_text_hits: list[str] = []
    tod_hits: list[str] = []

    prev_end_pos: dict[str, list[float]] = {}
    walk_streak_dist: dict[str, float] = {}
    walk_prev_shot: set[str] = set()
    prev_hidden_state: dict[str, bool] = {}
    prev_zone_of: dict[str, str] = {}
    prev_shot_travel: dict[str, float] = {}
    prev_zone_furniture: dict[str, tuple[str, set[str], list[float] | None]] = {}
    prev_ext_tod: tuple[str, str, int] | None = None
    prev_ext_incursion: tuple[str, str] | None = None
    prev_set_for_text: str = ""
    prev_shot_had_incursion: bool = False

    # Pre-scan narration mentions per character tag for UNMOTIVATED_NPC_OR_CROWN
    npc_shots_by_cid: dict[str, list[str]] = {}
    npc_sets_by_cid: dict[str, set[str]] = {}
    npc_mentioned_by_cid: dict[str, int] = {}

    # Track recent cues (window ±2) for chair-label motivation check
    cue_list_low = [(sid, str(cues.get(sid) or "").lower()) for sid in sorted_sids]
    cue_idx_map = {sid: i for i, sid in enumerate(sorted_sids)}

    for s_idx, sid in enumerate(sorted_sids):
        sp = shots.get(sid) if isinstance(shots.get(sid), dict) else {}
        raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
        figs = _effective_figs(sp)
        acts = sp.get("acts") if isinstance(sp.get("acts"), dict) else {}
        sname = str(sp.get("set") or "")
        zname = _base_zone(sname)
        tags_raw = [str(t) for t in (raw.get("tags") or [])]
        tags_low = {t.lower() for t in tags_raw}
        cue = str(cues.get(sid) or "")
        clow = cue.lower()
        dur = shot_durs.get(sid, 60)
        rc = raw.get("cam") if isinstance(raw.get("cam"), list) else []
        cam_keys = [k for k in rc if isinstance(k, dict) and _is_v3(k.get("pos")) and _is_v3(k.get("look"))]
        bps = [bp for bp in (raw.get("blockProps") or []) if isinstance(bp, dict)]
        txs = [tx for tx in (raw.get("texts") or []) if isinstance(tx, dict) and str(tx.get("text") or "").strip()]
        is_flashback = bool(raw.get("flashback")) or ("flashback" in tags_low)
        is_room = "room_interior" in tags_low
        is_time_skip = ("time_skip" in tags_low) or ("travel_bridge" in tags_low) or any(t.startswith("travel_bridge:") for t in tags_low) or bool(_TOD_SKIP_RE.search(clow))
        sky_preset = set_sky_cache.get(sname, "")
        is_space_or_void = sky_preset in ("end", "nether", "cave") or set_void_cache.get(sname, False)
        is_exterior = not is_room and not is_space_or_void
        cells_here = set_cells_cache.get(sname, {})

        # Resolve per-actor positions, travel distances, and visible status
        _pep_snapshot = dict(prev_end_pos)
        vis_figs = {aid: fv for aid, fv in figs.items() if isinstance(fv, dict) and not fv.get("hidden")}
        actor_p0: dict[str, list[float]] = {}
        actor_p1: dict[str, list[float]] = {}
        actor_dist: dict[str, float] = {}
        for aid, fv in figs.items():
            if not isinstance(fv, dict):
                continue
            p0, p1 = _fig_pos_endpoints(fv, prev_end_pos.get(aid))
            if p0 is not None:
                actor_p0[aid] = p0
            if p1 is not None:
                actor_p1[aid] = p1
            wk = fv.get("walk")
            if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
                wpts = []
                for vp in wk["via"]:
                    if vp == "prev" and aid in prev_end_pos:
                        wpts.append([float(x) for x in prev_end_pos[aid][:3]])
                    elif _is_v3(vp):
                        wpts.append([float(x) for x in vp[:3]])
                td = sum(math.hypot(wpts[i][0] - wpts[i - 1][0], wpts[i][2] - wpts[i - 1][2]) for i in range(1, len(wpts))) if len(wpts) >= 2 else 0.0
                _pp = _pep_snapshot.get(aid)
                if _pp is not None and wpts and (wpts[0][0] != float(_pp[0]) or wpts[0][2] != float(_pp[2])):
                    # Chained walk: this shot's via starts where the previous
                    # shot ended the actor (adjacent-shot splits of one trip).
                    # Measure the carried leg from the true entry point, not
                    # just the intra-shot remainder (else 34.4->35.0->35.2
                    # trips the <0.25m treadmill rule on its tail leg).
                    td += math.hypot(wpts[0][0] - float(_pp[0]), wpts[0][2] - float(_pp[2]))
                actor_dist[aid] = td
            elif p0 is not None and p1 is not None:
                actor_dist[aid] = math.hypot(p1[0] - p0[0], p1[2] - p0[2])
            else:
                actor_dist[aid] = 0.0

        # 6.1 WALK_ANIM_IN_PLACE — ban <0.25m walks, snail micro-walks (<0.65m @ <=0.020 b/f), and stuck walk gait on static keys
        _cur_walkers: set[str] = set()
        if "allow_treadmill" not in tags_low:
            for aid, fv in vis_figs.items():
                wk = fv.get("walk")
                if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
                    _cur_walkers.add(aid)
                    wpts = []
                    for vp in wk["via"]:
                        if vp == "prev" and aid in _pep_snapshot:
                            wpts.append([float(x) for x in _pep_snapshot[aid][:3]])
                        elif _is_v3(vp):
                            wpts.append([float(x) for x in vp[:3]])
                    _pep61 = _pep_snapshot.get(aid)
                    if _pep61 is not None and wpts and (wpts[0][0] != float(_pep61[0]) or wpts[0][2] != float(_pep61[2])):
                        wpts.insert(0, [float(_pep61[0]), float(_pep61[1]), float(_pep61[2])])
                    if len(wpts) >= 2:
                        td = actor_dist.get(aid, 0.0)
                        # Adjacent-shot split of one continuous trip (27->28->29):
                        # judge the accumulated streak, not this shot's tail leg.
                        _streak = (walk_streak_dist.get(aid, 0.0) if aid in walk_prev_shot else 0.0) + td
                        walk_streak_dist[aid] = _streak
                        if td < 0.25 and _streak >= 0.65:
                            td = _streak
                        spd = float(wk.get("speed") or 0.0) if isinstance(wk.get("speed"), (int, float)) else 0.0
                        if td < 0.25:
                            walk_in_place_hits.append(f"{sid}:{aid}(dist={td:.2f}m<0.25m)")
                        elif 0.0 < spd <= 0.020 and td < 0.65:
                            walk_in_place_hits.append(f"{sid}:{aid}(micro_walk={td:.2f}m@{spd:.3f}b/f)")
                ks = [k for k in (fv.get("keys") or []) if isinstance(k, dict)]
                for k0, k1 in zip(ks, ks[1:]):
                    # Engine convention (direction.ts, autokey.py): k1.gait drives the segment k0 -> k1
                    g1 = str(k1.get("gait") or "")
                    if g1 in ("walk", "run", "sprint") and _is_v3(k0.get("at")) and _is_v3(k1.get("at")):
                        if not isinstance(k0.get("f"), (int, float)) or not isinstance(k1.get("f"), (int, float)):
                            continue
                        df = float(k1["f"]) - float(k0["f"])
                        dxz = math.hypot(float(k1["at"][0]) - float(k0["at"][0]), float(k1["at"][2]) - float(k0["at"][2]))
                        if df >= 15.0 and dxz < 0.10:
                            walk_in_place_hits.append(f"{sid}:{aid}(stuck_{g1}_over_{df:.0f}f)")
                            break
                if str(fv.get("gait") or "") in ("walk", "run", "sprint") and not wk and actor_dist.get(aid, 0.0) < 0.25:
                    walk_in_place_hits.append(f"{sid}:{aid}(gait={fv['gait']}_0m)")

        # 6.2 REPETITIVE_LOOKUP_STREAK & COPY_PASTED_SHOT_POSE
        shot_has_lookup = any(
            isinstance(a, dict) and a.get("kind") == "lookUp"
            for aid in vis_figs
            for a in (acts.get(aid) or [])
        )
        cam_pitches = [
            (float(k["look"][1]) - float(k["pos"][1])) / max(0.1, math.hypot(float(k["look"][0]) - float(k["pos"][0]), float(k["look"][2]) - float(k["pos"][2])))
            for k in cam_keys
        ]
        is_upward_reveal = ("sky_reveal" in tags_low) and bool(cam_pitches) and max(cam_pitches) > 0.28
        if shot_has_lookup and not is_upward_reveal:
            cur_lookup_streak.append(sid)
        elif shot_has_lookup and len(cur_lookup_streak) >= 3:
            cur_lookup_streak.append(sid)
        else:
            if len(cur_lookup_streak) >= 3:
                lookup_streaks.append(f"{cur_lookup_streak[0]}..{cur_lookup_streak[-1]}({len(cur_lookup_streak)}x)")
            cur_lookup_streak = []

        if vis_figs and not (tags_low & {"held_beat", "allow_repeat_pose"}):
            sig_parts = []
            max_mv = max((actor_dist.get(aid, 0.0) for aid in vis_figs), default=0.0)
            for aid in sorted(vis_figs):
                p0 = actor_p0.get(aid)
                akinds = tuple(sorted({
                    str(a.get("kind") or "")
                    for a in (acts.get(aid) or [])
                    if isinstance(a, dict) and str(a.get("kind") or "") not in _META_ACTS
                }))
                if p0 is not None and akinds:
                    sig_parts.append((aid, round(p0[0] * 2.0) / 2.0, round(p0[2] * 2.0) / 2.0, akinds))
            if sig_parts and max_mv < 0.65:
                psig = (zname, tuple(sig_parts))
                if psig == prev_pose_sig:
                    pose_consec_hits.append(f"{prev_pose_sid}~{sid}({zname})")
                pose_seen.setdefault(psig, []).append(sid)
                prev_pose_sig = psig
                prev_pose_sid = sid
            else:
                prev_pose_sig = None
                prev_pose_sid = ""
        else:
            prev_pose_sig = None
            prev_pose_sid = ""

        # 6.3 GAZE_CAMERA_MISMATCH — lookUp while camera looks steeply down, or narrated target (birds/dog/TV) outside frustum
        if cam_keys and not (tags_low & {"gaze_reaction_only", "gaze_ok"}):
            cam_samples = [cam_keys[0], cam_keys[len(cam_keys) // 2], cam_keys[-1]]
            if shot_has_lookup and max(cam_pitches) < -0.22:
                gaze_hits.append(f"{sid}(lookUp_while_cam_pitch_down={max(cam_pitches):.2f})")
            if re.search(r"\b(?:birds?|flock)\b", clow):
                bird_bps = [
                    bp for bp in bps
                    if any(t in ("bird", "birds", "flock") for t in (str(x).lower() for x in (bp.get("tags") or [])))
                    or (
                        not bp.get("attach")
                        and len(bp.get("path") or []) >= 2
                        and _bp_at_frame(bp, 0.0)[0][1] >= 3.0
                        and math.dist(_bp_at_frame(bp, 0.0)[0], _bp_at_frame(bp, float(dur))[0]) >= 0.5
                    )
                ]
                if bird_bps:
                    # Use actual position check (safe across single/multi-key paths)
                    any_seen = False
                    for bp in bird_bps:
                        for ck, fq in zip(cam_samples, (0.0, dur * 0.5, float(dur))):
                            bpt, _ = _bp_at_frame(bp, fq)
                            if bpt[1] >= 3.0 and _in_cam_frustum(ck["pos"], ck["look"], ck.get("fov", 48), bpt, margin=1.1, aspect=aspect):
                                any_seen = True
                                break
                        if any_seen:
                            break
                    if not any_seen:
                        gaze_hits.append(f"{sid}(birds_outside_camera_frustum)")
            if re.search(r"\b(?:dog|milo|puppy|pup|wolf)\b", clow):
                dogs = [aid for aid in vis_figs if str((cast.get(aid) or {}).get("mob") or "") == "wolf"]
                if dogs and not any(
                    _in_cam_frustum(ck["pos"], ck["look"], ck.get("fov", 48), [actor_p0[d][0], actor_p0[d][1] + 0.5, actor_p0[d][2]], margin=1.15, aspect=aspect)
                    for d in dogs if d in actor_p0 for ck in cam_samples
                ):
                    gaze_hits.append(f"{sid}(dog_outside_camera_frustum)")
            if _NEWS_CUE_RE.search(clow) and txs:
                if not any(
                    _in_cam_frustum(ck["pos"], ck["look"], ck.get("fov", 48), tx["at"], margin=1.15, aspect=aspect)
                    for tx in txs if _is_v3(tx.get("at")) for ck in cam_samples
                ):
                    gaze_hits.append(f"{sid}(tv_text_outside_camera_frustum)")
                elif max(cam_pitches) < -0.25 and not is_room:
                    gaze_hits.append(f"{sid}(tv_scene_cam_pitched_down={max(cam_pitches):.2f})")

        # 6.5 Track side-NPC appearances for UNMOTIVATED_NPC_OR_CROWN
        for aid in vis_figs:
            cinfo = cast.get(aid) if isinstance(cast.get(aid), dict) else {}
            if str(cinfo.get("mob") or "") != "player":
                continue
            tag_nm = str(cinfo.get("tag") or "").strip()
            if not tag_nm or aid.lower() in _FAMILY_IDS or _ALT_SUFFIX_RE.search(aid):
                continue
            if _FAMILY_WORDS_RE.search(tag_nm):
                continue
            npc_shots_by_cid.setdefault(aid, []).append(sid)
            npc_sets_by_cid.setdefault(aid, set()).add(zname)
            if tag_nm.lower() in clow or aid.lower() in clow:
                npc_mentioned_by_cid[aid] = npc_mentioned_by_cid.get(aid, 0) + 1

        # 6.6 TEXT_WITHOUT_SUPPORT_PROP & CLIPPED_BLOCK_TEXT
        # Build flat list of world boxes across static blockProps for TV/text/phasing/chair checks
        bp_boxes_tagged: list[tuple[dict[str, Any], set[str], tuple[float, float, float, float, float, float]]] = []
        for bp in bps:
            if bp.get("attach"):
                continue
            btags = {str(t).lower() for t in (bp.get("tags") or [])}
            for box in _bp_world_boxes(bp, 0.0):
                bp_boxes_tagged.append((bp, btags, box))

        for tx in txs:
            txt_s = str(tx.get("text") or "").strip()
            if not _is_v3(tx.get("at")):
                continue
            tx_at = [float(tx["at"][i]) for i in range(3)]
            tx_face = str(tx.get("face") or "+z")
            tx_mode = str(tx.get("mode") or "")
            # Check if this text actually sits on/near a TV blockProp (prevents flagging chair labels like 'MOM' just because narration says 'news')
            tv_boxes = [
                box for _, btags, box in bp_boxes_tagged
                if (btags & {"tv", "tv_screen", "television", "monitor"})
                or ((box[1] - box[0]) >= 0.8 and (box[3] - box[2]) >= 0.45 and (box[5] - box[4]) <= 0.45)
            ]
            near_tv = [
                box for box in tv_boxes
                if (box[0] - 2.0) <= tx_at[0] <= (box[1] + 2.0)
                and (box[2] - 1.5) <= tx_at[1] <= (box[3] + 1.5)
                and (box[4] - 1.0) <= tx_at[2] <= (box[5] + 1.0)
            ]
            on_real_sign = _has_real_sign(tx, cells_here, raw)
            is_news = bool(_NEWS_TEXT_RE.search(txt_s)) or (tx_mode != "carved" and bool(near_tv) and bool(_NEWS_CUE_RE.search(clow)))

            if is_news and not on_real_sign:
                # 1) Must have a real TV blockProp near tx_at
                if not near_tv:
                    text_support_hits.append(f"{sid}(no_tv_prop_for='{txt_s.splitlines()[0][:24]}')")
                else:
                    tv_ymin = min(b[2] for b in near_tv)
                    tv_x0, tv_x1 = min(b[0] for b in near_tv), max(b[1] for b in near_tv)
                    tv_z0, tv_z1 = min(b[4] for b in near_tv), max(b[5] for b in near_tv)
                    # 2) Must have a floor-grounded stand/table/legs directly underneath the TV bottom (y<=0.15)
                    has_stand_bp = any(
                        b[2] <= 0.15 and b[3] >= tv_ymin - 0.35
                        and b[1] >= tv_x0 - 0.6 and b[0] <= tv_x1 + 0.6
                        and b[5] >= tv_z0 - 0.6 and b[4] <= tv_z1 + 0.6
                        for _, btags, b in bp_boxes_tagged
                        if not (btags & _FURNITURE_SKIP_TAGS)
                    )
                    fn_tv = _FACE_NORMALS.get(tx_face, (0.0, 0.0, 1.0))
                    # Sample directly underneath the TV front plane and require continuous voxel support (no floor-only false pass!)
                    cx_tv = (tv_x0 + tv_x1) * 0.5
                    cz_tv = (tv_z0 + tv_z1) * 0.5 + fn_tv[2] * 0.12
                    tv_sup_top = math.floor(tv_ymin - 0.05)
                    has_stand_vox = tv_ymin <= 0.30 or (
                        tv_sup_top >= 0
                        and all((math.floor(cx_tv), y, math.floor(cz_tv)) in cells_here for y in range(0, tv_sup_top + 1))
                    )
                    # 3) Indoor room enclosure ON THE VIEWER SIDE — `room_interior` tag NEVER bypasses real voxel geometry!
                    outdoor_ok = bool(tags_low & {"outdoor_billboard", "stadium"}) and bool(re.search(r"\b(?:billboard|jumbotron|square|avenue|times\s+square|street)\b", clow))
                    if not outdoor_ok:
                        cx_i, cz_i = math.floor(tx_at[0]), math.floor(tx_at[2])
                        use_x_norm = abs(fn_tv[0]) > 0.5
                        dir_s = 1 if (fn_tv[0] if use_x_norm else fn_tv[2]) >= 0 else -1
                        side_a = 0
                        side_b = 0
                        front_ceil = 0
                        outdoor_floor = 0
                        def _is_struct_cell(pos: tuple[int, int, int]) -> bool:
                            bn = cells_here.get(pos)
                            return bool(bn) and "leaves" not in bn
                        for fwd_d in range(1, 6):
                            for lat_d in range(-7, 8):
                                wx = cx_i + (fwd_d * dir_s if use_x_norm else lat_d)
                                wz = cz_i + (lat_d if use_x_norm else fwd_d * dir_s)
                                if lat_d <= -2:
                                    side_a += sum(1 for y in range(1, 5) if _is_struct_cell((wx, y, wz)))
                                elif lat_d >= 2:
                                    side_b += sum(1 for y in range(1, 5) if _is_struct_cell((wx, y, wz)))
                                if abs(lat_d) <= 3 and any(_is_struct_cell((wx, y, wz)) for y in range(3, 9)):
                                    front_ceil += 1
                                if fwd_d <= 3 and abs(lat_d) <= 2:
                                    f_bn = cells_here.get((wx, 0, wz)) or cells_here.get((wx, -1, wz)) or ""
                                    if f_bn in _OUTDOOR_FLOOR_BLKS:
                                        outdoor_floor += 1
                        has_enclosure = (side_a >= 6 and side_b >= 6) or front_ceil >= 10
                        if outdoor_floor >= 6:
                            text_support_hits.append(f"{sid}(news_text_on_outdoor_floor:grass_or_dirt={outdoor_floor})")
                        elif not has_enclosure:
                            text_support_hits.append(f"{sid}(news_text_without_room_enclosure:sideL={side_a},sideR={side_b},ceil={front_ceil})")
                    if not (has_stand_bp or has_stand_vox):
                        text_support_hits.append(f"{sid}(tv_floating_y={tv_ymin:.2f}_no_stand_or_table)")

            # CLIPPED_BLOCK_TEXT — exact bottom-center backing panel vs layoutText bounds
            if not on_real_sign:
                tw, th = _estimate_block_text_size(txt_s, float(tx.get("height") or 0.3))
                if isinstance(tx.get("maxWidth"), (int, float)) and tx["maxWidth"] > 0 and tw > float(tx["maxWidth"]):
                    sc = float(tx["maxWidth"]) / tw
                    tw *= sc
                    th *= sc
                if isinstance(tx.get("maxHeight"), (int, float)) and tx["maxHeight"] > 0 and th > float(tx["maxHeight"]):
                    sc = float(tx["maxHeight"]) / th
                    tw *= sc
                    th *= sc
                use_x = tx_face in ("+z", "-z")
                u_at = tx_at[0] if use_x else tx_at[2]
                n_at = tx_at[2] if use_x else tx_at[0]
                backing = []
                for _, btags, b in bp_boxes_tagged:
                    if btags & _FURNITURE_SKIP_TAGS:
                        continue
                    bn0, bn1 = (b[4], b[5]) if use_x else (b[0], b[1])
                    bu0, bu1 = (b[0], b[1]) if use_x else (b[4], b[5])
                    # Parallel thin/panel backing within 0.55m in normal axis & overlapping Y
                    if (bu1 - bu0) >= 0.45 and (b[3] - b[2]) >= 0.25 and (bn0 - 0.55) <= n_at <= (bn1 + 0.55) and b[2] - 0.25 <= tx_at[1] <= b[3] + 0.25:
                        # Exclude boxes far away laterally (>4m)
                        if u_at >= bu0 - 2.0 and u_at <= bu1 + 2.0:
                            is_screen = bool(btags & {"tv", "tv_screen", "television", "monitor", "sign"})
                            backing.append((bu1 - bu0, bu0, bu1, b[2], b[3], is_screen))
                if backing:
                    screen_back = [x for x in backing if x[5]]
                    _, p0, p1, py0, py1, _ = min(screen_back, key=lambda x: x[0]) if screen_back else min(backing, key=lambda x: x[0])
                    if (u_at - tw * 0.5) < (p0 - 0.04) or (u_at + tw * 0.5) > (p1 + 0.04):
                        clipped_text_hits.append(
                            f"{sid}('{txt_s.splitlines()[0][:20]}' span=[{u_at - tw*0.5:.2f}..{u_at + tw*0.5:.2f}] vs panel=[{p0:.2f}..{p1:.2f}])"
                        )
                    elif (tx_at[1] - th * 0.5) < (py0 - 0.06) or (tx_at[1] + th * 0.5) > (py1 + 0.06):
                        clipped_text_hits.append(
                            f"{sid}('{txt_s.splitlines()[0][:20]}' y=[{tx_at[1] - th*0.5:.2f}..{tx_at[1] + th*0.5:.2f}] vs panel=[{py0:.2f}..{py1:.2f}])"
                        )

            # 6.13 BACKWARDS_OR_FLOATING_CHAIR_TEXT
            if cam_keys:
                cmid = cam_keys[len(cam_keys) // 2]
                fn = _FACE_NORMALS.get(tx_face)
                if fn:
                    vx, vz = float(cmid["pos"][0]) - tx_at[0], float(cmid["pos"][2]) - tx_at[2]
                    vl = math.hypot(vx, vz)
                    if vl > 0.3 and (fn[0] * vx + fn[2] * vz) / vl < 0.05:
                        chair_text_hits.append(f"{sid}('{txt_s[:16]}'_faces_away_from_cam)")
                if any(isinstance(k.get("up"), list) and len(k["up"]) >= 2 and float(k["up"][1]) < -0.5 for k in cam_keys) and "allow_inverted_text" not in tags_low:
                    chair_text_hits.append(f"{sid}('{txt_s[:16]}'_upside_down_under_inverted_cam_up)")
            if not on_real_sign and tx_mode != "carved":
                # Must attach within 0.35m (0.45m for longer headers) of a solid voxel or blockProp box surface
                near_surf = False
                max_gap = 0.35 if len(txt_s) <= 10 else 0.45
                for _, _, b in bp_boxes_tagged:
                    dx = max(0.0, b[0] - tx_at[0], tx_at[0] - b[1])
                    dy = max(0.0, b[2] - tx_at[1], tx_at[1] - b[3])
                    dz = max(0.0, b[4] - tx_at[2], tx_at[2] - b[5])
                    if math.sqrt(dx * dx + dy * dy + dz * dz) <= max_gap:
                        near_surf = True
                        break
                if not near_surf and cells_here:
                    txi, tyi, tzi = math.floor(tx_at[0]), math.floor(tx_at[1]), math.floor(tx_at[2])
                    near_surf = any((txi + ox, tyi + oy, tzi + oz) in cells_here for ox in (-1, 0, 1) for oy in (-1, 0, 1) for oz in (-1, 0, 1))
                if not near_surf:
                    chair_text_hits.append(f"{sid}('{txt_s.splitlines()[0][:20]}'_floating_no_prop_or_wall)")
                elif len(txt_s) <= 10 and txt_s.upper() in ("MOM", "DAD", "MUM", "BRO", "SIS"):
                    lbl_low = txt_s.lower()
                    # Motivated if this cue (or adjacent ±1 cue on same set) mentions the label or 'chair'
                    near_cue_ok = False
                    for off_i in (-1, 0, 1):
                        j = s_idx + off_i
                        if 0 <= j < len(cue_list_low):
                            osid, ocue = cue_list_low[j]
                            if (j == s_idx or str((shots.get(osid) or {}).get("set") or "") == sname) and (
                                re.search(rf"\b(?:{re.escape(lbl_low)}|chair)\b", ocue)
                            ):
                                # Only let "MOM"/"DAD" stand if it's specifically a chair-label cue, not merely "Dad and I..."
                                if "chair" in ocue or (j == s_idx and re.search(rf"\b{re.escape(lbl_low)}(?:'s)?\s+(?:chair|seat|empty|name|watch)\b", ocue)):
                                    near_cue_ok = True
                                    break
                    if not near_cue_ok and lbl_low not in ("chair",):
                        # Only flag if the cue doesn't mention chair/empty/still said MOM/DAD
                        chair_text_hits.append(f"{sid}('{txt_s}'_unmotivated_label_text)")

        # 6.7 ACTOR_PROP_PHASING & SIT_KNEEL_SUBMERGED
        if "allow_overlap" not in tags_low:
            for aid, fv in vis_figs.items():
                akinds = {str(a.get("kind") or "") for a in (acts.get(aid) or []) if isinstance(a, dict)}
                ah = float((cast.get(aid) or {}).get("h") or (1.0 if (cast.get(aid) or {}).get("baby") else 1.8))
                is_sitting = "sit" in akinds
                sample_pts = [p for p in (_fig_pos_at_u(fv, u, prev_end_pos.get(aid)) for u in (0.0, 0.5, 1.0)) if p is not None]
                # Table / furniture bbox phasing
                hit_table = False
                for bp, btags, b in bp_boxes_tagged:
                    if btags & _FURNITURE_SKIP_TAGS:
                        continue
                    bp_y0 = _bp_at_frame(bp, 0.0)[0][1]
                    bw, bd = b[1] - b[0], b[5] - b[4]
                    if bw < 0.45 or bd < 0.45 or max(bw, bd) >= 5.5:
                        continue
                    if not (0.35 <= (b[3] - bp_y0) <= 1.65):
                        continue
                    if (btags & _CHAIR_TAGS) and is_sitting:
                        continue
                    for ap in sample_pts:
                        # Actor center strictly inside tabletop/furniture footprint by >=0.08m
                        if (b[0] + 0.08) <= ap[0] <= (b[1] - 0.08) and (b[4] + 0.08) <= ap[2] <= (b[5] - 0.08):
                            if ap[1] < b[3] - 0.05 and (ap[1] + ah) > b[2] + 0.05:
                                prop_phasing_hits.append(f"{sid}:{aid}(inside_prop_[{b[0]:.1f}..{b[1]:.1f},{b[4]:.1f}..{b[5]:.1f}])")
                                hit_table = True
                                break
                    if hit_table:
                        break
                # SIT_KNEEL_SUBMERGED: sit on a chair seat at y below seat top - 0.30m (hips buried in chair!)
                if is_sitting and sample_pts:
                    ap = sample_pts[0]
                    for bp, btags, b in bp_boxes_tagged:
                        if not (btags & _CHAIR_TAGS):
                            continue
                        bp_y0 = _bp_at_frame(bp, 0.0)[0][1]
                        seat_h = b[3] - bp_y0
                        if 0.35 <= seat_h <= 0.78 and (b[1] - b[0]) >= 0.4 and (b[5] - b[4]) >= 0.4:
                            if (b[0] - 0.25) <= ap[0] <= (b[1] + 0.25) and (b[4] - 0.25) <= ap[2] <= (b[5] + 0.25):
                                if ap[1] < b[3] - 0.30:
                                    sit_submerged_hits.append(f"{sid}:{aid}(sit_y={ap[1]:.2f}<seat_top={b[3]:.2f})")
                                    break
                if (is_sitting or "kneel" in akinds) and sample_pts and cells_here:
                    ap = sample_pts[0]
                    fx_i, fz_i = math.floor(ap[0]), math.floor(ap[2])
                    # Check if feet are below the top of a solid floor block at actor XZ
                    fy_i = math.floor(ap[1] + 0.05)
                    bn_at = cells_here.get((fx_i, fy_i, fz_i))
                    if bn_at and any(gn in bn_at for gn in _GROUND_BLKS) and ap[1] < fy_i + 0.85:
                        sit_submerged_hits.append(f"{sid}:{aid}(submerged_in_floor_y={ap[1]:.2f})")

        # 6.8 REPEATED_SIDE_LOOK_TALK_SPAM — sideways profile relative to camera + talk/wave/wipeBrow spam
        for aid, fv in vis_figs.items():
            akinds = {str(a.get("kind") or "") for a in (acts.get(aid) or []) if isinstance(a, dict)}
            if not (akinds & {"talk", "wave", "wipeBrow"}):
                continue
            fac = fv.get("facing")
            if isinstance(fac, (int, float)) and not fv.get("walk"):
                ap_s = actor_p0.get(aid)
                if cam_keys and _is_v3(ap_s):
                    cmid_s = cam_keys[len(cam_keys) // 2]
                    vx_s, vz_s = float(cmid_s["pos"][0]) - float(ap_s[0]), float(cmid_s["pos"][2]) - float(ap_s[2])
                    vl_s = math.hypot(vx_s, vz_s)
                    if vl_s >= 0.5:
                        fx_s = -math.sin(math.radians(float(fac)))
                        fz_s = math.cos(math.radians(float(fac)))
                        if abs((fx_s * vx_s + fz_s * vz_s) / vl_s) <= 0.65:
                            side_talk_shots.append(f"{sid}:{aid}")
                            break
                        continue
                if 45.0 <= abs(_norm_yaw_deg(fac)) <= 135.0:
                    side_talk_shots.append(f"{sid}:{aid}")
                    break

        # 6.9 PHONE_CALL_MISSING_UI — spoken phone call / text / message without real Remotion chatHud/hud/actionBar
        if _PHONE_CALL_RE.search(clow):
            if not _has_phone_ui(raw):
                phone_ui_hits.append(sid)

        # 6.11 DISASTER_RAIN_STIFF_STATIC — narrated active rain/storm without real storm/bolts/rain bursts, or disaster with 0 motion
        if _RAIN_ACTIVE_RE.search(clow) and not _RAIN_NEG_RE.search(clow):
            has_rain = _has_active_storm(raw) or any(
                isinstance(b, dict) and (
                    bool(re.search(r"rain|storm|drop|drizzle|water", str(b.get("cause") or b.get("tag") or ""), re.I))
                    or any(str(c).lower() in _RAIN_COLOR_HEX for c in (b.get("colors") or []))
                )
                for b in (raw.get("bursts") or [])
            )
            if not has_rain:
                rain_static_hits.append(f"{sid}(rain_missing_weather_fx)")
        elif _DISASTER_CUE_RE.search(clow) and not _RAIN_NEG_RE.search(clow):
            has_dyn = any(raw.get(k) for k in ("booms", "shake", "waves", "shatter", "bursts")) or any(
                isinstance(bp, dict) and len(bp.get("path") or []) >= 2
                and math.dist(_bp_at_frame(bp, 0.0)[0], _bp_at_frame(bp, float(dur))[0]) >= 0.25
                for bp in bps
            )
            if not has_dyn and s_idx > 0:
                rain_static_hits.append(f"{sid}(disaster_static_zero_motion)")

        # 6.12 MIDFRAME_SPAWN_POP & NO_AB_ENTRANCE_OR_TELEPORT
        for aid, fv in figs.items():
            if not isinstance(fv, dict):
                continue
            cur_hid = bool(fv.get("hidden"))
            is_offscreen_ok = (f"offscreen_entry:{aid.lower()}" in tags_low) or any(
                isinstance(a, dict) and a.get("kind") in ("poof", "spawn") for a in (acts.get(aid) or [])
            )
            if (
                prev_hidden_state.get(aid) is True
                and not cur_hid
                and prev_zone_of.get(aid) == zname
                and not is_offscreen_ok
                and not is_time_skip
                and not is_flashback
                and aid in actor_p0
                and cam_keys
            ):
                if _in_cam_frustum(cam_keys[0]["pos"], cam_keys[0]["look"], cam_keys[0].get("fov", 48), [actor_p0[aid][0], actor_p0[aid][1] + 0.9, actor_p0[aid][2]], margin=0.82, aspect=aspect):
                    spawn_pop_hits.append(f"{sid}:{aid}(hidden->visible_midframe)")
            # Mid-shot hidden: True -> False pop
            ks = [k for k in (fv.get("keys") or []) if isinstance(k, dict) and "hidden" in k and isinstance(k.get("f"), (int, float))]
            ks.sort(key=lambda k: float(k["f"]))
            for k0, k1 in zip(ks, ks[1:]):
                if k0.get("hidden") is True and k1.get("hidden") is False and float(k1["f"]) > 4.0 and not is_offscreen_ok:
                    kf = float(k1["f"])
                    pt = k1.get("at") if _is_v3(k1.get("at")) else actor_p0.get(aid)
                    if pt and cam_keys:
                        ck_pop = min(cam_keys, key=lambda c: abs(_safe_f(c.get("f"), 0.0) - kf))
                        if _in_cam_frustum(ck_pop["pos"], ck_pop["look"], ck_pop.get("fov", 48), [pt[0], pt[1] + 0.9, pt[2]], margin=0.82, aspect=aspect):
                            spawn_pop_hits.append(f"{sid}:{aid}(midshot_pop@f={kf:.0f})")
            # Direct enterF / appearF pop without offscreen entry (catches static keys & in-frustum walk starts too!)
            ef_raw = fv.get("enterF", fv.get("appearF"))
            if isinstance(ef_raw, (int, float)) and not isinstance(ef_raw, bool) and float(ef_raw) > 4.0 and not is_offscreen_ok:
                has_hidden_pre = any(
                    isinstance(k_h, dict) and k_h.get("hidden") is True and _safe_f(k_h.get("f"), 9999.0) < float(ef_raw)
                    for k_h in (fv.get("keys") or [])
                )
                pt_e = actor_p0.get(aid)
                if pt_e and cam_keys and not has_hidden_pre:
                    ck_e = min(cam_keys, key=lambda c: abs(_safe_f(c.get("f"), 0.0) - float(ef_raw)))
                    if _in_cam_frustum(ck_e["pos"], ck_e["look"], ck_e.get("fov", 48), [pt_e[0], pt_e[1] + 0.9, pt_e[2]], margin=0.82, aspect=aspect):
                        spawn_pop_hits.append(f"{sid}:{aid}(enterF_pop@f={float(ef_raw):.0f})")
            # NO_AB_ENTRANCE_OR_TELEPORT across zones without travel/time_skip
            if (
                aid in prev_zone_of
                and prev_zone_of[aid] != zname
                and not cur_hid
                and not is_time_skip
                and not is_flashback
                and _TRAVEL_CUE_RE.search(clow)
                and max(prev_shot_travel.get(aid, 0.0), actor_dist.get(aid, 0.0)) < 1.5
            ):
                teleport_hits.append(f"{sid}:{aid}({prev_zone_of[aid]}->{zname}_no_travel)")
            prev_hidden_state[aid] = cur_hid
            prev_zone_of[aid] = zname
            prev_shot_travel[aid] = actor_dist.get(aid, 0.0)
            if aid not in _cur_walkers:
                walk_streak_dist[aid] = 0.0
            if aid in actor_p1:
                prev_end_pos[aid] = list(actor_p1[aid])

        walk_prev_shot = set(_cur_walkers)

        # Magically spawned furniture on consecutive shots of the SAME exact base set AND overlapping camera target (<=2.5m)
        furn_here = {
            t for bp in bps for t in (str(x).lower() for x in (bp.get("tags") or []))
            if t in (_TABLE_TAGS | _CHAIR_TAGS)
        }
        cur_look = [float(x) for x in cam_keys[0]["look"][:3]] if cam_keys else None
        if sname in prev_zone_furniture:
            psid_f, pfurn, plook = prev_zone_furniture[sname]
            same_area = (plook is None or cur_look is None) or (math.hypot(cur_look[0] - plook[0], cur_look[2] - plook[2]) <= 2.5)
            if (psid_f == sorted_sids[s_idx - 1] if s_idx > 0 else False) and same_area:
                added_furn = furn_here - pfurn
                if added_furn and not is_time_skip and not is_flashback and not raw.get("waves") and not raw.get("appear"):
                    teleport_hits.append(f"{sid}(furniture_spawned={sorted(added_furn)}_since_{psid_f})")
        prev_zone_furniture[sname] = (sid, furn_here, cur_look)

        # 6.14 TIME_OF_DAY_BACKWARD_JUMP & disappearing incursion across consecutive exterior shots
        has_incursion_here = any(_is_incursion_bp(bp) for bp in bps) or (set_ymin_cache.get(sname) is not None and (set_ymin_cache.get(sname) or 0) >= 9)
        if is_exterior and not is_flashback:
            name_m = re.search(r"-(dawn|sunrise|day|morning|noon|sunset|dusk|evening|night|midnight)$", sname.lower())
            name_tod = name_m.group(1) if name_m else ""
            norm_sky = sky_preset.removeprefix("server-shaders-")
            raw_shader_tod = str(raw.get("shader") or "").strip().lower().removeprefix("server-shaders-")
            # Flag blatant polar contradiction between set name & sky.preset (day<->night), ignoring dawn<->sunset warmth
            if (name_tod in ("night", "midnight") and norm_sky in ("day", "morning", "noon")) or (
                name_tod in ("day", "morning", "noon") and norm_sky in ("night", "midnight")
            ):
                tod_hits.append(f"{sid}(set='{sname}'_sky='{sky_preset}'_mismatch)")
            # Honor warm golden sunrise sets (`*-dawn`/`*-sunrise` styled with Remotion's `sunset` horizon preset)
            base_sky = norm_sky if norm_sky in _SOLAR_ORDER else (raw_shader_tod if raw_shader_tod in _SOLAR_ORDER else name_tod)
            eff_sky = name_tod if (name_tod in ("dawn", "sunrise") and base_sky == "sunset") else base_sky
            tod_val = _SOLAR_ORDER.get(eff_sky)
            if tod_val is not None:
                if prev_ext_tod is not None and not is_time_skip:
                    psid_t, psky_t, ptod_t = prev_ext_tod
                    if tod_val < ptod_t and not (ptod_t == 3 and tod_val == 0) and psid_t == (sorted_sids[s_idx - 1] if s_idx > 0 else ""):
                        tod_hits.append(f"{psid_t}({psky_t})->{sid}({eff_sky})")
                prev_ext_tod = (sid, eff_sky, tod_val)
            if prev_shot_had_incursion and not has_incursion_here and not is_time_skip and prev_ext_incursion is not None:
                psid_i, _ = prev_ext_incursion
                if psid_i == (sorted_sids[s_idx - 1] if s_idx > 0 else ""):
                    tod_hits.append(f"{psid_i}->{sid}(incursion_disappeared)")
            if has_incursion_here:
                prev_ext_incursion = (sid, sname)
            prev_shot_had_incursion = has_incursion_here
        else:
            prev_ext_tod = None
            prev_shot_had_incursion = False
            prev_ext_incursion = None
        prev_set_for_text = sname

    # Flush trailing lookUp streak
    if len(cur_lookup_streak) >= 3:
        lookup_streaks.append(f"{cur_lookup_streak[0]}..{cur_lookup_streak[-1]}({len(cur_lookup_streak)}x)")

    # 6.2 repeated identical poses >= 3x anywhere (non-consecutive clones)
    pose_rep_hits = [
        f"{sids_p}({sig[0]})"
        for sig, sids_p in pose_seen.items()
        if len(sids_p) >= 3
    ]

    # 6.5 UNMOTIVATED_NPC_OR_CROWN
    crown_npc_hits: list[str] = []
    for cid, cinfo in cast.items():
        if not isinstance(cinfo, dict) or str(cinfo.get("mob") or "") != "player":
            continue
        skin = str(cinfo.get("skin") or "")
        tag_nm = str(cinfo.get("tag") or "")
        has_royal_role = bool(_ROYAL_NARR_RE.search(all_nar_low)) or bool(_ROYAL_ROLE_RE.search(f"{cid} {tag_nm}")) or bool(cinfo.get("allowCrown"))
        if not has_royal_role and skin:
            sp_path = _resolve_skin_path(proj_dir, skin)
            skin_crown = bool(_CROWN_SKIN_RE.search(skin)) or (sp_path is not None and _has_crown_hat(_load_skin_rgba(sp_path)))
            if skin_crown:
                crown_npc_hits.append(f"{cid}('{tag_nm}',skin='{skin}'_crown_with_no_royal_role)")
    for cid, sids_c in npc_shots_by_cid.items():
        if len(sids_c) >= 3 and len(npc_sets_by_cid.get(cid, set())) >= 2:
            ment = npc_mentioned_by_cid.get(cid, 0)
            tag_nm = str((cast.get(cid) or {}).get("tag") or cid)
            total_ment = len(re.findall(rf"\b{re.escape(tag_nm.lower())}\b", all_nar_low)) if tag_nm else 0
            if ment / len(sids_c) < 0.35 and total_ment <= 2:
                crown_npc_hits.append(f"{cid}('{tag_nm}',{len(sids_c)}_shots/{len(npc_sets_by_cid[cid])}_sets,mentioned={ment}x)")

    # 6.10 DUPLICATE_OR_CLONED_SKIN (pixel similarity + exact string check, matching safecraft.distinct_cast_check)
    cloned_skin_hits: list[str] = []
    player_cids = [
        cid for cid, ci in cast.items()
        if isinstance(ci, dict)
        and str(ci.get("mob") or "player") == "player"
        and ci.get("allowClone") is not True
        and ci.get("skin")
    ]
    for i in range(len(player_cids)):
        ca_id = player_cids[i]
        ca = cast[ca_id]
        sa = str(ca.get("skin") or "")
        stem_a = Path(sa).stem.lower()
        is_kid_a = bool(ca.get("baby")) or float(ca.get("scale") or 1.0) < 0.85
        pa = _resolve_skin_path(proj_dir, sa)
        aa = _load_skin_rgba(pa) if pa is not None else None
        for j in range(i + 1, len(player_cids)):
            cb_id = player_cids[j]
            cb = cast[cb_id]
            sb = str(cb.get("skin") or "")
            stem_b = Path(sb).stem.lower()
            is_kid_b = bool(cb.get("baby")) or float(cb.get("scale") or 1.0) < 0.85
            if _same_char_alt(ca_id, ca, cb_id, cb):
                continue
            if sa == sb:
                cloned_skin_hits.append(f"{ca_id}~{cb_id}(same_skin='{sa}')")
                continue
            if is_kid_a != is_kid_b and (
                stem_a.startswith(stem_b + "_") or stem_a.startswith(stem_b + "-")
                or stem_b.startswith(stem_a + "_") or stem_b.startswith(stem_a + "-")
            ):
                cloned_skin_hits.append(f"{ca_id}({sa})~{cb_id}({sb})(derived_parent_skin)")
                continue
            pb = _resolve_skin_path(proj_dir, sb)
            ab = _load_skin_rgba(pb) if pb is not None else None
            if aa is not None and ab is not None and aa.shape == ab.shape:
                try:
                    import numpy as np
                    am, bm = aa[:, :, 3] > 128, ab[:, :, 3] > 128
                    iou = float((am & bm).sum()) / max(1, int((am | bm).sum()))
                    both = am & bm
                    if int(both.sum()) > 0:
                        mad = float(np.abs(aa[both, :3].astype(float) - ab[both, :3].astype(float)).mean())
                        if mad < 7.5:
                            cloned_skin_hits.append(f"{ca_id}({sa})~{cb_id}({sb})(diff={mad:.1f}<7.5)")
                        elif iou >= 0.90 and int(both.sum()) > 100:
                            la = 0.299 * aa[:, :, 0] + 0.587 * aa[:, :, 1] + 0.114 * aa[:, :, 2]
                            lb = 0.299 * ab[:, :, 0] + 0.587 * ab[:, :, 1] + 0.114 * ab[:, :, 2]
                            corr = float(np.corrcoef(la[both], lb[both])[0, 1]) if la[both].std() > 1 and lb[both].std() > 1 else 0.0
                            ga = np.abs(np.diff(la, axis=1)).ravel()
                            gb = np.abs(np.diff(lb, axis=1)).ravel()
                            gcorr = float(np.corrcoef(ga, gb)[0, 1]) if ga.std() > 1 and gb.std() > 1 else 0.0
                            if corr >= 0.90 or (gcorr >= 0.93 and mad < 42.0):
                                cloned_skin_hits.append(f"{ca_id}({sa})~{cb_id}({sb})(iou={iou:.2f},corr={corr:.2f},gcorr={gcorr:.2f},mad={mad:.1f})")
                except Exception:
                    pass

    if walk_in_place_hits:
        fail(
            f"WALK_ANIM_IN_PLACE: walk/run gait active with <0.25m displacement, snail micro-walk, or stuck gait in {walk_in_place_hits[:8]}! "
            "FIX: remove fake micro-walks; use real walk_path(..., speed>=0.025, dist>=0.65m) or keep actor standing idle with `walk.autoIdle=True` (opt-out: tag `allow_treadmill`)."
        )
    if lookup_streaks:
        fail(
            f"REPETITIVE_LOOKUP_STREAK: `lookUp` repeats across 3+ consecutive shots in {lookup_streaks[:6]}! "
            "FIX: alternate gaze beats with `look_and_reveal_shot(...)` sky cutaways, reaction close-ups, and varied physical acting."
        )
    if pose_consec_hits or pose_rep_hits:
        fail(
            f"COPY_PASTED_SHOT_POSE: cloned actor pose/blocking reused across shots (only camera changed): consec={pose_consec_hits[:4]}, repeat3+={pose_rep_hits[:4]}! "
            "FIX: stage fresh blocking, movement, props, or acting beats on every repeated shot instead of copy-pasting poses."
        )
    if gaze_hits:
        fail(
            f"GAZE_CAMERA_MISMATCH: camera ignores gaze/narrated target in {gaze_hits[:8]}! "
            "FIX: use `look_and_reveal_shot(...)` so cameras tilt up for `lookUp` (never steep top-down!) and actually frame birds, dogs, TVs, and phones."
        )
    if crown_npc_hits:
        fail(
            f"UNMOTIVATED_NPC_OR_CROWN: unmotivated royal/crown skin or recurring unnamed-role NPC in {crown_npc_hits[:6]}! "
            "FIX: replace crown/owner skins (`wide/server_owner`) unless narration actually features a king/queen/owner, and keep unnamed side NPCs out of unrelated sets."
        )
    if text_support_hits:
        fail(
            f"TEXT_WITHOUT_SUPPORT_PROP: news/TV BlockText lacks a real voxel TV, floor-grounded stand/table, or indoor room enclosure in {text_support_hits[:6]}! "
            "FIX: build the room & TV with `living_room_with_tv(...)` (floor, walls, warm light, grounded stand/table, TV bezel/screen) instead of floating text on bare bricks."
        )
    if clipped_text_hits:
        fail(
            f"CLIPPED_BLOCK_TEXT: BlockText overflows its backing panel bounds in {clipped_text_hits[:6]}! "
            "FIX: set `tx.maxWidth`/`tx.maxHeight` to auto-fit inside the screen, reduce `height`, or fix `blockProps` box `off` (**BOTTOM-CENTER** `[cx, y0, cz]`, NOT corner!)."
        )
    if prop_phasing_hits:
        fail(
            f"ACTOR_PROP_PHASING: actor bbox clips inside table/furniture in {prop_phasing_hits[:6]}! "
            "FIX: place actors outside table edges (`>=0.15m` clearance) or use `sit_on_seat(...)` / `kneel_grounded(...)`."
        )
    if sit_submerged_hits:
        fail(
            f"SIT_KNEEL_SUBMERGED: actor sits/kneels below chair seat or floor surface in {sit_submerged_hits[:6]}! "
            "FIX: use `sit_on_seat(actor, seat_pos, seat_top_y=...)` or `kneel_grounded(actor, floor_y=...)` so hips never submerge inside chairs/floors."
        )
    if len(side_talk_shots) >= 5 or (
        len(side_talk_shots) >= 4 and len(side_talk_shots) / max(1, len(sorted_sids)) >= 0.15
    ):
        fail(
            f"REPEATED_SIDE_LOOK_TALK_SPAM: {len(side_talk_shots)} shot(s) repeat sideways-profile `talk`/`wave`/`wipeBrow` gestures ({side_talk_shots[:8]})! "
            "FIX: angle actors in 3/4 depth (`±15..40°`) facing their partner/prop and replace filler wave/wipeBrow spam with story actions."
        )
    if phone_ui_hits:
        fail(
            f"PHONE_CALL_MISSING_UI: phone call/text/message narration lacks `raw.chatHud` / `raw.hud` / `raw.actionBar` UI in {phone_ui_hits[:6]}! "
            "FIX: call `phone_call_chat(...)` to attach a voxel phone, aim gaze at the phone, and display a crisp Minecraft `chatHud` message."
        )
    if cloned_skin_hits:
        fail(
            f"DUPLICATE_OR_CLONED_SKIN: distinct characters share identical or lazy-recolored skins in {cloned_skin_hits[:6]}! "
            "FIX: call `distinct_cast_check(...)` / `assign_child_skin(...)` so baby/younger-self and side characters use genuinely distinct skins (only explicit `-e2`/`altOf` same-character variants are exempt)."
        )
    if rain_static_hits:
        fail(
            f"DISASTER_RAIN_STIFF_STATIC: narrated rain/storm/disaster lacks weather/rain FX or dynamic block motion in {rain_static_hits[:6]}! "
            "FIX: add `raw.storm` / rain `raw.bursts` for rain/storm beats and `raw.shake` / `raw.booms` / moving `blockProps` for wrecks/collapses."
        )
    if spawn_pop_hits:
        fail(
            f"MIDFRAME_SPAWN_POP: actor pops into frame mid-shot/hidden->visible without entering from offscreen/door/stairs in {spawn_pop_hits[:6]}! "
            "FIX: use `enter_from_offscreen(...)` to walk actors in smoothly from offscreen/door/stairs (or add `poof`/`spawn` act for magic)."
        )
    if teleport_hits:
        fail(
            f"NO_AB_ENTRANCE_OR_TELEPORT: actor teleports between locations or furniture pops in without travel/time-skip in {teleport_hits[:6]}! "
            "FIX: bridge location changes with `travel_transition(...)` (A->B walk/climb or `time_skip` tag) instead of magic teleports."
        )
    if chair_text_hits:
        fail(
            f"BACKWARDS_OR_FLOATING_CHAIR_TEXT: BlockText faces away, renders upside-down under inverted camera, floats unattached, or stamps unmotivated labels in {chair_text_hits[:6]}! "
            "FIX: orient `face` toward camera, keep `cam.up=[0,1,0]` upright for readable text, attach labels flush (`<=0.35m`) on the chair/wall, and only stamp `'MOM'`/`'DAD'` on shots mentioning that chair."
        )
    if tod_hits:
        fail(
            f"TIME_OF_DAY_BACKWARD_JUMP: solar time jumps backward or sky incursion vanishes between consecutive exterior shots in {tod_hits[:6]}! "
            "FIX: preserve monotonic time-of-day (`dawn->day->sunset->night`) and keep sky incursion `blockProps` consistent across consecutive exterior shots (or tag `time_skip` / `flashback`)."
        )

    return list(dict.fromkeys(fails)), list(dict.fromkeys(warns))


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    strict = "--strict" in sys.argv[1:]
    if not args:
        print("Usage: python3 scripts/common_sense.py <slug> [--strict]", file=sys.stderr)
        return 2
    target = Path(args[0])
    if not target.is_dir():
        target = ROOT / "projects" / args[0]
    if not target.is_dir():
        print(f"Project folder not found: {args[0]}", file=sys.stderr)
        return 2
    fails, warns = check_common_sense(target, include_world_bounds=True, include_tester_warns=True)
    for line in warns:
        print(line)
    for line in fails:
        print(line)
    print(f"common_sense: {target.name}: {len(fails)} FAIL, {len(warns)} WARN")
    return 1 if (fails or (strict and warns)) else 0


if __name__ == "__main__":
    raise SystemExit(main())
