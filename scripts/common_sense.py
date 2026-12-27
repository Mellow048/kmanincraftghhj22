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
        bname = str(pal.get(op.get("block"), op.get("block")) or "").split("[")[0].replace("minecraft:", "")
        if op.get("op") == "block" and isinstance(op.get("at"), list) and len(op["at"]) >= 3:
            cells[(int(op["at"][0]), int(op["at"][1]), int(op["at"][2]))] = bname
        elif op.get("op") == "fill" and isinstance(op.get("from"), list) and isinstance(op.get("to"), list):
            a, b = op["from"], op["to"]
            vol = (abs(int(b[0]) - int(a[0])) + 1) * (abs(int(b[1]) - int(a[1])) + 1) * (abs(int(b[2]) - int(a[2])) + 1)
            if vol > max_fill_vol:
                continue
            for y in range(min(int(a[1]), int(b[1])), max(int(a[1]), int(b[1])) + 1):
                for z in range(min(int(a[2]), int(b[2])), max(int(a[2]), int(b[2])) + 1):
                    for x in range(min(int(a[0]), int(b[0])), max(int(a[0]), int(b[0])) + 1):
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
    """Return error string if raw.cam[0] stares straight at the back of every framed subject actor."""
    raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
    tags = [str(t) for t in (raw.get("tags") or [])]
    cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
    preset = str(cam.get("shot") or "")
    if preset in _REAR_PRESETS or preset == "pov" or any(t.startswith("allow_rear") for t in tags):
        return None
    rc = raw.get("cam") or []
    if not rc or not isinstance(rc[0], dict) or not isinstance(rc[0].get("pos"), list):
        return None
    cp = rc[0]["pos"]
    figs = sp.get("figs") or {}
    subj_raw = str(cam.get("subject") or "")
    subj_ids = (
        {x.strip() for x in subj_raw.split(":", 1)[1].split(",") if x.strip()}
        if subj_raw.startswith(("two:", "group:"))
        else ({subj_raw.replace("face:", "").strip()} if subj_raw else set())
    )
    all_dots: list[float] = []
    subj_dots: list[float] = []
    for aid, fs in figs.items():
        if not isinstance(fs, dict) or fs.get("hidden"):
            continue
        fac = fs.get("facing")
        at = fs.get("at")
        if not isinstance(at, list) and isinstance(fs.get("walk"), dict):
            via = fs["walk"].get("via") or []
            at = next((v for v in reversed(via) if isinstance(v, list) and len(v) >= 3), None)
        if not isinstance(at, list) or len(at) < 3 or not isinstance(fac, (int, float)):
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

    sorted_sids = sorted(shots.keys(), key=lambda x: (int(x) if str(x).isdigit() else 10**9, str(x)))
    prev_sky_ymin: int | None = None
    prev_set_name = ""
    for sid in sorted_sids:
        sp = shots[sid] if isinstance(shots[sid], dict) else {}
        raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
        figs = sp.get("figs") or {}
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
        figs_s = sp.get("figs") if isinstance(sp.get("figs"), dict) else {}
        for fid, fv in figs_s.items():
            if not isinstance(fv, dict) or fv.get("hidden"):
                continue
            a_kinds = {str(a.get("kind") or "") for a in (acts_s.get(fid) or []) if isinstance(a, dict)}
            if "backWalk" in a_kinds:
                continue
            wk = fv.get("walk")
            if not isinstance(wk, dict):
                continue
            via = [p for p in (wk.get("via") or []) if isinstance(p, list) and len(p) == 3]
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
                if len(ks) == 1 or fq <= float(ks[0].get("f", 0)):
                    p = ks[0].get("at") or [0, 0, 0]
                    return (float(p[0]), float(p[1]), float(p[2]))
                for i in range(1, len(ks)):
                    f0, f1 = float(ks[i - 1].get("f", 0)), float(ks[i].get("f", 0))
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
            if "custom_prop" in bp_tags:
                continue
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
