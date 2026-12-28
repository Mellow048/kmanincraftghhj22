"""mcshort.autokey: first-pass keys for every shot from a compact spec, so keying agents only fix what is left.

Spec: projects/<slug>/anim/autokey.json (skeleton: `autokey.py <slug> --skeleton`; MC_LANG -> autokey.<lang>.json)
{
  "cast": {"ruby": {"skin": "ruby", "h": 1.8}, "kid": {"skin": "ruby", "h": 1.35, "scale": 0.75}},
  "shots": {
    "02": {
      "set": "<stage set id>",                      optional; default anchors.json shotSets[sid] / defaultSet
      "cam": {"from": "T1-row" | "02" | {"pos": [..], "look": [..], "fov": 50},
              "move": <one of MOVES>,  "amt": <see MOVES>,   or "moves": [{move, amt, start, end, ease}, ...],
              "start": 0, "end": "end", "ease": "linear", "fov": 50, "fov2": 45, "eye": "<fig id>",
              "shake": [{"f": "@BOOM", "amp": 0.3, "len": 12}]},   impact shakes (direction `shake`)
      "figs": {"ruby": {"at": "T1.m0" | [x, y, z], "facing": "cam" | <deg> | "<fig id>",
                        "look": "cam" | "<fig id>" | null,
                        "walk": {"via": [[x,y,z], ...] | ["spot", ...], "start": "@word", "speed": 0.12}}},
      "acts": {"ruby": [{"kind": "point", "f": "@MINED-2", "len": 20, "target": "cam" | "<fig id>" | [x,y,z]}]},
      "frame": ["ruby"],          figures auto-fit keeps inside the Shorts safe zone (default: every fig)
      "fit": true,                false = leave the camera exactly as specified
      "raw": {...}                extra direction fields merged verbatim (waves, mines, rims, grade, fx ...)
      "compose": {                what the row says the frame SHOWS (gate.py checks it; write it from the SHOTLIST row)
        "see": [{"id": "<fig id>", "min": 0.25, "f": ["@word", "end"]},     figure on screen, >= 25 % of frame height
                {"name": "egg", "at": "anchor" | [x, y, z], "f": [72, 95]}], a point (prop, landmark) on screen, unblocked
        "count": {"min": 4, "f": ["@families", "end"]},   at least 4 figures on screen (a crowd)
        "open": true}             frame 0 must show a figure or a `see` point (default true)
    }
  }
}
Frames anywhere: int (shot-local), "@word", "@word+3", "@word#2-4", "mid", "end", "end-6" (core.F).
A shot with no spec entry gets a placeholder (anchor camera, no cast).

Use from a section module:  env, d, figs = auto("07"); d["acts"]["ruby"].append({...}); S.shot("07", env, d, figs=figs)
or all at once:             apply(S, ["07", "08"])
CLI (repo root):
  python scripts/mcshort/autokey.py <slug> --skeleton          write anim/autokey.json for every shot (camera only)
  python scripts/mcshort/autokey.py <slug> [sid,sid | 31-39] [--base auto] [--no-gate] [--fresh]
                                                               build base <slug>/auto: spec shots keyed, rest placeholders,
                                                               then the safe-zone check and the staging gate. With a sid
                                                               list, only those are re-keyed: other keyed shots already in
                                                               the base are kept (--fresh: rebuild them as placeholders)
"""
import json
import math
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mcshort import cam_director, core  # noqa: E402
from mcshort.core import F, N, PLAYER, ZONE, cam, face, fig_box, lerp, named_cam, set_for, spot  # noqa: E402
from mcshort.motion import T, route, still  # noqa: E402

SPEC = {}
_PREV_CAM = {}
_PREV_POSE = {}
_PREV_FIG = {}
EYE = 0.89          # eye height / figure height

# move -> default amount (see ENGINE_API "Camera moves"): push/pull/drift/dolly_zoom/reveal = fraction of the
# camera-subject distance; orbit/arc/pan/whip/tilt = degrees (+ = left / up); rise/drop/crane/truck = blocks
# (truck + = right); zoom/crash/punch = fraction the fov narrows (- widens); handheld = wobble in blocks; track = follow
MOVES = {"hold": 0.0, "drift": 0.04, "push": 0.22, "pull": 0.22, "orbit": 14.0, "pan": 10.0, "rise": 1.0, "drop": 1.0,
         "track": 1.0, "truck": 1.5, "tilt": 12.0, "zoom": 0.25, "crash": 0.45, "crane": 1.5, "arc": 30.0,
         "dolly_zoom": 0.6, "whip": 70.0, "reveal": 0.35, "handheld": 0.05, "punch": 0.3,
         "glide": 0.0, "fly": 0.0, "retarget": 0.0}
# moves drawn as sampled keys (a curve, or a fov that is not linear in the distance); the rest are one eased key
SAMPLED = {"arc", "whip", "tilt", "dolly_zoom", "fly", "glide"}
# short by default: these end `LEN` frames after their start unless the spec gives "end"
LEN = {"whip": 8, "crash": 6}
EASES = {"linear": lambda t: t,
         "inOut": lambda t: 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2,
         "cubicOut": lambda t: 1 - (1 - t) ** 3,
         "expoOut": lambda t: 1 if t >= 1 else 1 - 2 ** (-10 * t),
         "expoIn": lambda t: 0 if t <= 0 else 2 ** (10 * t - 10),
         "backOut": lambda t: 1 + 2.9 * (t - 1) ** 3 + 1.9 * (t - 1) ** 2}


def load(path=None):
    p = Path(path) if path else core._lang_file(core.P / "anim", "autokey", "json")
    SPEC.clear()
    _PREV_CAM.clear()
    _PREV_POSE.clear()
    _PREV_FIG.clear()
    if p.exists():
        SPEC.update(json.loads(p.read_text(encoding="utf-8")))
    SPEC.setdefault("cast", {})
    SPEC.setdefault("shots", {})
    SPEC.setdefault("world", {})
    defs = SPEC.get("defaults") or {}
    cont = SPEC.get("continuous", defs.get("continuous"))
    d = core.CFG.setdefault("direction", {})
    if cont:
        SPEC["continuous"] = True
        d.setdefault("continuous", True)
        d.setdefault("maxCuts", SPEC.get("maxCuts", defs.get("maxCuts", 3)))
    topic = core.CFG.get("topic")
    topic_defaults = {
        "in-this-town": {"shader": "server-shaders", "cameraStyle": "in-this-town"},
        "explainer": {"shader": "explainer-clean", "cameraStyle": "explainer", "captions": {"style": "clean-sans", "y": 0.59, "size": 1.0, "letterCase": "keep", "motion": "on-beat"}},
        "server-lore": {"shader": "server-shaders", "cameraStyle": "server-lore", "captions": {"style": "smp-pixel", "y": 0.575, "size": 0.88, "letterCase": "upper", "accentColor": "#ffd84d", "motion": "on-beat"}},
        "story-time": {"shader": "explainer-clean", "cameraStyle": "story-time", "captions": {"style": "clean-sans", "y": 0.87, "size": 0.68, "letterCase": "keep", "motion": "on-beat"}},
        "simulation": {"shader": "server-shaders", "cameraStyle": "simulation", "captions": {"style": "none", "y": 0.9, "size": 0.0, "letterCase": "keep", "motion": "none"}},
    }.get(topic or "", {})
    for k in ("shader", "cameraStyle", "captions"):
        val = SPEC.get(k, defs.get(k, topic_defaults.get(k)))
        if val is not None:
            d.setdefault(k, val)
    if not path:                                     # one file per keying agent: anim/autokey/sec<n>.json (its own shots)
        lang = os.environ.get("MC_LANG")
        for f in sorted((core.P / os.environ.get("MC_AUTOKEY_DIR", "anim/autokey")).glob("*.json")):
            if f.stem.count(".") and lang and not f.stem.endswith("." + lang):
                continue
            part = json.loads(f.read_text(encoding="utf-8"))
            SPEC["cast"].update(part.get("cast", {}))
            SPEC["shots"].update(part.get("shots", {}))
            if part.get("prefix"):
                SPEC.setdefault("prefix", part["prefix"])
    return SPEC


def _pt(v):
    return spot(v) if isinstance(v, str) else list(v)


def _cam_pt(v):
    if isinstance(v, str):
        nc = named_cam(v)
        return list(nc[0]) if nc else spot(v)
    return list(v)


def _compose(sid, c):
    """compose spec -> shot-local frames and points for gate.py (COMPOSE rules)"""
    def rng(r):
        r = r or [0, "end"]
        return [F(sid, r[0]), F(sid, r[1], N(sid) - 1)]
    out = {"open": c.get("open", True), "see": []}
    for it in c.get("see") or []:
        q = {k: v for k, v in it.items() if k not in ("f", "at")}
        q["f"] = rng(it.get("f"))
        if "at" in it:
            q["at"] = _pt(it["at"])
        out["see"].append(q)
    if c.get("count"):
        out["count"] = {"min": int(c["count"]["min"]), "f": rng(c["count"].get("f"))}
    return out


def _rot_y(v, deg):
    a = math.radians(deg)
    return [v[0] * math.cos(a) - v[2] * math.sin(a), v[1], v[0] * math.sin(a) + v[2] * math.cos(a)]


def _base_cam(sid, c, allow_prev=True):
    src = c.get("from", "prev" if allow_prev and SPEC.get("continuous") and not c.get("cut") and core.prv(sid) in _PREV_CAM else sid)
    if src == "prev":
        ps = core.prv(sid)
        if ps in _PREV_CAM:
            p0, l0, f0 = _PREV_CAM[ps]
            return list(p0), list(l0), c.get("fov", f0)
    if isinstance(src, dict):
        return list(src["pos"]), list(src["look"]), src.get("fov", 50)
    if "pos" in c and "look" in c:
        return list(c["pos"]), list(c["look"]), c.get("fov", 50)
    got = named_cam(src) or named_cam(sid)
    if got:
        p, l, f = got
        return list(p), list(l), c.get("fov", f)
    if cam_director.is_director_cam(c) or SPEC.get("cameraEngine") == "sketch":
        return [0.0, 1.8, 4.0], [0.0, 1.2, 0.0], c.get("fov", 44)
    assert got, f"{sid}: camera {src!r} is not in anchors.json cameras (and the shot has no camera of its own)"


def _merged_figs(sid, s, base):
    """Put shot-local `s['figs']` first so cast[0] is always the shot lead, then merge remaining `world` extras."""
    hide = set(s.get("hide") or [])
    w = (SPEC.get("world") or {}).get(base, {}).get("figs") or {}
    out = {}
    for fid, fs in (s.get("figs") or {}).items():
        if fid not in hide:
            out[fid] = {**w.get(fid, {}), **fs}
    for fid, fs in w.items():
        if fid not in hide and fid not in out:
            out[fid] = dict(fs)
    return out


def _is_allow_treadmill(obj) -> bool:
    return isinstance(obj, dict) and bool(obj.get("allow_treadmill") or obj.get("allowTreadmill"))


def _strip_stationary_gait(k: list[dict], *, allow_treadmill: bool = False, stop_f: float | None = None) -> list[dict]:
    """Strip trailing/stationary walk, run, or sprint gait keys whenever horizontal displacement stops (ZERO walk-in-place!)."""
    if not k or allow_treadmill:
        return k
    if k[0].get("gait") in ("walk", "run", "sprint") and not _is_allow_treadmill(k[0]):
        k[0]["gait"] = "idle"
    for i in range(1, len(k)):
        cur, prev = k[i], k[i - 1]
        if _is_allow_treadmill(cur):
            continue
        dx = float(cur["at"][0]) - float(prev["at"][0])
        dz = float(cur["at"][2]) - float(prev["at"][2])
        df = max(1.0, float(cur["f"]) - float(prev["f"]))
        horiz = math.hypot(dx, dz)
        spd = horiz / df
        if (stop_f is not None and float(cur["f"]) > stop_f) or horiz < 0.015 or spd < 0.008:
            if cur.get("gait") in ("walk", "run", "sprint"):
                cur["gait"] = "idle"
    return k


def _apply_enter_timing(k: list[dict], enter_f: int, at0: list[float], n_end: int) -> list[dict]:
    """Keep actor hidden before `enter_f` and cleanly visible from `enter_f` onward (no mid-frame spawn pops)."""
    if not k or enter_f is None or enter_f <= 0:
        return k
    out = []
    for item in k:
        q = dict(item)
        if q["f"] < enter_f:
            q["hidden"] = True
            q["gait"] = "idle"
        else:
            q["hidden"] = False
        out.append(q)
    if out[0]["f"] > 0:
        out.insert(0, {"f": 0, "at": [round(float(v), 3) for v in at0], "facing": out[0].get("facing", 0.0), "hidden": True, "gait": "idle"})
    if not any(x["f"] == enter_f - 1 for x in out):
        ref = next((x for x in reversed(out) if x["f"] < enter_f), out[0])
        out.append({"f": enter_f - 1, "at": list(ref["at"]), "facing": ref.get("facing", 0.0), "hidden": True, "gait": "idle"})
    if not any(x["f"] == enter_f for x in out):
        ref = next((x for x in out if x["f"] >= enter_f), out[-1])
        out.append({"f": enter_f, "at": list(ref["at"]), "facing": ref.get("facing", 0.0), "hidden": False, "gait": "idle"})
    out.sort(key=lambda item: (item["f"], 0 if item.get("hidden") else 1))
    # Deduplicate same-frame keys preferring the later (unhidden on enter_f) state
    dedup = []
    for item in out:
        if dedup and dedup[-1]["f"] == item["f"]:
            dedup[-1] = item
        else:
            dedup.append(item)
    if dedup[-1]["f"] < n_end:
        tail = {kk: vv for kk, vv in dedup[-1].items() if kk not in ("arc", "gait")}
        tail["f"] = n_end
        tail["gait"] = "idle"
        dedup.append(tail)
    return dedup


def _normalize_whips(sid, raw_whip) -> list[dict]:
    """Normalize whip specs to WhipSpec[] with dir strictly in {'h', 'v'} and valid numeric f/len/amt."""
    w_items = raw_whip if isinstance(raw_whip, list) else ([raw_whip] if isinstance(raw_whip, dict) else [])
    out = []
    for wi in w_items:
        if not isinstance(wi, dict):
            continue
        nw = dict(wi)
        if "f" in nw:
            try:
                nw["f"] = int(_fval(sid, nw["f"]))
            except Exception:
                continue
        else:
            nw["f"] = 0
        d_raw = str(nw.get("dir", "h")).lower()
        nw["dir"] = "v" if d_raw in ("v", "up", "down", "vertical") else "h"
        try:
            ln_v = int(nw.get("len", 8))
        except (TypeError, ValueError):
            ln_v = 8
        nw["len"] = max(1, ln_v)
        try:
            am_v = float(nw.get("amt", 1.0))
        except (TypeError, ValueError):
            am_v = 1.0
        nw["amt"] = am_v if math.isfinite(am_v) else 1.0
        out.append(nw)
    return out


def _figs(sid, s, base=None):
    """{id: keys}, {id: height}, mobs for the set copy"""
    keys, heights, mobs = {}, {}, []
    n = N(sid)
    cast = SPEC["cast"]
    shot_tm = _is_allow_treadmill(s)
    fmap = _merged_figs(sid, s, base) if base else (s.get("figs") or {})
    prev_figs = _PREV_FIG.get(core.prv(sid), {}) if core.prv(sid) else {}
    def _fig_pt(fid, v):
        if v == "prev" and fid in prev_figs:
            return list(prev_figs[fid][0])
        return _pt(v)
    pos0 = {}
    for fid, fs in fmap.items():
        if fs.get("walk"):
            pos0[fid] = _fig_pt(fid, fs["walk"]["via"][0])
        elif "at" in fs:
            pos0[fid] = _fig_pt(fid, fs["at"])
        elif fid in prev_figs:
            pos0[fid] = list(prev_figs[fid][0])
        else:
            raise KeyError(f"{sid}: fig {fid!r} missing 'at' (and not in previous shot)")
    # Snap every figure's start onto legal ground before any act/camera math reads it. `cells` is
    # the set's own solidity, so this is the same test mcq applies (CLIP / FLOAT).
    _cells_for_ground = _solid(base) if base else {}
    for _fid, _p0 in list(pos0.items()):
        _snap, _why = _legal_ground(_cells_for_ground, float(_p0[0]), float(_p0[2]), float(_p0[1]))
        if _snap is None:
            _NUDGE_LOG.append(f"shot {sid} {_fid}: {_why}")
        elif _snap != [round(float(v), 3) for v in _p0[:3]]:
            _NUDGE_LOG.append(f"shot {sid} {_fid}: {_why}")
            pos0[_fid] = _snap
    camp = _base_cam(sid, s.get("cam") or {}, allow_prev=not s.get("cut"))[0]
    def _resolve_fc(fc_val, at_pt, fid=None):
        if fc_val == "prev" and fid and fid in prev_figs:
            return prev_figs[fid][1]
        if fc_val == "cam":
            return face(at_pt, camp)
        if isinstance(fc_val, str):
            return face(at_pt, pos0[fc_val])
        return fc_val

    def _resolve_lk(lk_val):
        if lk_val == "cam":
            return list(camp)
        if isinstance(lk_val, str):
            if lk_val in pos0:
                o = pos0[lk_val]
                return [o[0], o[1] + cast.get(lk_val, {}).get("h", 1.8) * EYE, o[2]]
            return None
        return list(lk_val) if isinstance(lk_val, (list, tuple)) else None

    for fid, fs in fmap.items():
        cf = cast.get(fid, {})
        h = cf.get("h", 1.8)
        at = pos0[fid]
        # A hand-written `keys` walk that goes the OTHER way from the declared `facing` makes the
        # figure moonwalk: mcq reports "facing -88 but moving toward yaw 98 (174 deg off)". The
        # declared facing describes the pose at the shot's `at`, but `keys` can start elsewhere
        # (shot 12 declared at x -2.2 facing -88 while its keys walked -0.6 -> -3.2). Face the path.
        if fs.get("keys") and isinstance(fs.get("facing"), (int, float)):
            kk = [k for k in fs["keys"] if isinstance(k.get("at"), list)]
            if len(kk) >= 2:
                dx = kk[-1]["at"][0] - kk[0]["at"][0]
                dz = kk[-1]["at"][2] - kk[0]["at"][2]
                if math.hypot(dx, dz) > 0.25:
                    want = face(kk[0]["at"], kk[-1]["at"])
                    d = (float(fs["facing"]) - want + 180) % 360 - 180
                    if abs(d) > 90:
                        old_fc = fs.get("facing")
                        fs = {**fs, "facing": round(want, 1)}
                        fmap[fid] = fs
                        _NUDGE_LOG.append(
                            f"shot {sid} {fid}: facing {old_fc} -> {round(want, 1)} "
                            f"(its keys walk the other way)")
        # a walk's own via-points are authored separately from `at`, so they need the same snap
        if fs.get("walk"):
            wv = [list(p) for p in (fs["walk"].get("via") or [])]
            changed = False
            for i, p in enumerate(wv):
                sp, _w = _legal_ground(_cells_for_ground, float(p[0]), float(p[2]), float(p[1]))
                if sp is not None and sp != [round(float(v), 3) for v in p[:3]]:
                    _NUDGE_LOG.append(f"shot {sid} {fid} walk via[{i}]: {_w}")
                    wv[i] = sp
                    changed = True
            if changed:
                fs = dict(fs)
                fs["walk"] = {**fs["walk"], "via": wv}
                fmap[fid] = fs
        look = _resolve_lk(fs.get("look"))
        if "facing" in fs:
            fc = _resolve_fc(fs.get("facing"), at, fid=fid)
        elif look is not None and fs.get("look") != "cam":
            # Never force actors to stare at the camera when inspecting a TV/phone/prop/partner!
            fc = face(at, look)
        else:
            raw_tags = [str(t).lower() for t in ((s.get("raw") or {}).get("tags") or []) if isinstance(t, str)]
            texts_in_shot = [tx for tx in ((s.get("raw") or {}).get("texts") or []) if isinstance(tx, dict) and isinstance(tx.get("at"), (list, tuple)) and len(tx["at"]) >= 3]
            if any(t.startswith(("looking_at_prop:", "target_prop:")) for t in raw_tags) and texts_in_shot:
                fc = face(at, texts_in_shot[0]["at"])
            else:
                fc = _resolve_fc("cam", at, fid=fid)
        allow_tm = shot_tm or _is_allow_treadmill(fs)
        enter_raw = fs.get("enterF", fs.get("appearF"))
        if enter_raw is None and isinstance(fs.get("walk"), dict):
            enter_raw = fs["walk"].get("enterF", fs["walk"].get("appearF"))
        enter_f = int(F(sid, enter_raw)) if enter_raw is not None else None
        if fs.get("walk"):
            w = fs["walk"]
            w_tm = allow_tm or _is_allow_treadmill(w)
            f_start = int(F(sid, w.get("start", 0)))
            if enter_f is not None and enter_f > f_start:
                f_start = enter_f
            pts_w = [_fig_pt(fid, p) for p in w["via"]]
            total_disp = sum(math.hypot(b[0] - a[0], b[2] - a[2]) for a, b in zip(pts_w, pts_w[1:]))
            spd_w = float(w.get("speed", 0.12))
            if "stopF" in w:
                stop_f = int(F(sid, w["stopF"]))
            elif spd_w > 0:
                stop_f = f_start + math.ceil(total_disp / spd_w)
            else:
                stop_f = f_start
            if total_disp < 0.25 and not w_tm:
                k = still(pts_w[-1] if pts_w else at, fc, n, look=look, hidden=bool(fs.get("hidden")))
                for x in k:
                    x["gait"] = "idle"
            else:
                k = route(pts_w, f_start, spd_w, n + T, facing0=fc)
                if fs.get("gait"):
                    for x in k:
                        if f_start < x["f"] <= stop_f:
                            x["gait"] = fs["gait"]
                        else:
                            x["gait"] = "idle"
                _strip_stationary_gait(k, allow_treadmill=w_tm, stop_f=stop_f)
            if fs.get("tilt"):
                for x in k:
                    x["tilt"] = fs["tilt"]
        elif fs.get("keys"):
            k = []
            for raw_k in fs["keys"]:
                ka = _pt(raw_k["at"])
                kf = F(sid, raw_k.get("f", 0), n - 1)
                kfc = _resolve_fc(raw_k.get("facing", fc), ka)
                pk = {"f": kf, "at": [round(float(v), 3) for v in ka], "facing": round(float(kfc), 1)}
                if "look" in raw_k:
                    klk = _resolve_lk(raw_k["look"])
                    if klk is not None:
                        pk["look"] = klk
                elif look is not None:
                    pk["look"] = list(look)
                for opt in ("arc", "tilt", "gait", "ease", "scale", "aim", "squash", "rot", "hidden", "allow_treadmill", "allowTreadmill"):
                    if opt in raw_k:
                        pk[opt] = raw_k[opt]
                if "tilt" not in pk and fs.get("tilt"):
                    pk["tilt"] = fs["tilt"]
                k.append(pk)
            k.sort(key=lambda item: item["f"])
            if not k:
                k = still(at, fc, n, look=look, hidden=bool(fs.get("hidden")))
            else:
                if k[0]["f"] > 0:
                    head0 = {kk: vv for kk, vv in k[0].items() if kk not in ("arc", "gait")}
                    head0["f"] = 0
                    if enter_f is not None and k[0]["f"] >= enter_f:
                        head0["hidden"] = True
                    head0["gait"] = "idle"
                    k.insert(0, head0)
                if k[-1]["f"] < n + T:
                    tail = {kk: vv for kk, vv in k[-1].items() if kk not in ("arc", "gait")}
                    tail["f"] = n + T
                    if not allow_tm:
                        tail["gait"] = "idle"
                    k.append(tail)
                _strip_stationary_gait(k, allow_treadmill=allow_tm)
        else:
            k = still(at, fc, n, look=look, hidden=bool(fs.get("hidden")))
            if fs.get("tilt"):
                for x in k:
                    x["tilt"] = fs["tilt"]
        if enter_f is not None and enter_f > 0:
            k = _apply_enter_timing(k, enter_f, k[0]["at"] if k else at, n + T)
        if look and fs.get("walk"):
            for x in k:
                x["look"] = look
        if cf.get("scale"):
            for x in k:
                x["scale"] = cf["scale"]
        keys[fid] = k
        heights[fid] = h
        if cf.get("mob") and cf["mob"] != "player":     # cast entry {"mob": "witch"} places that mob, not a player
            m = {"id": fid, "mob": cf["mob"], "at": at, "facing": k[0]["facing"], "action": "idle"}
            if cf.get("baby"):
                m["baby"] = True
            if cf.get("beard"):
                m["beard"] = True
            if cf.get("vampire"):
                m["vampire"] = True
            if cf.get("sunHat"):
                m["sunHat"] = True
            if fs["upsideDown"] if "upsideDown" in fs else cf.get("upsideDown"):
                m["upsideDown"] = True
            if cf.get("wear"):
                m["wear"] = [dict(w) for w in cf["wear"]]
            if cf.get("overlays"):
                m["overlays"] = cf["overlays"]
        else:
            m = PLAYER(fid, cf.get("skin", fid), at, k[0]["facing"], baby=cf.get("baby", False))
            if cf.get("beard"):
                m["beard"] = True
            if cf.get("vampire"):
                m["vampire"] = True
            if cf.get("sunHat"):
                m["sunHat"] = True
            if fs["upsideDown"] if "upsideDown" in fs else cf.get("upsideDown"):
                m["upsideDown"] = True
            if cf.get("wear"):
                m["wear"] = [dict(w) for w in cf["wear"]]
        mobs.append(m)
    return keys, heights, mobs


def _right(d):
    r = [-d[2], 0.0, d[0]]
    n = math.hypot(r[0], r[2]) or 1.0
    return [r[0] / n, 0.0, r[2] / n]


def _target(mv, amt, k, pos, look, fov, c):
    """camera state k (0..1) of the way through one move from (pos, look, fov)"""
    d = [a - b for a, b in zip(look, pos)]
    a = amt * k
    p2, l2, f2 = list(pos), list(look), fov
    if mv in ("push", "drift"):
        p2 = [p + v * a for p, v in zip(pos, d)]
    elif mv == "pull":
        p2 = [p - v * a for p, v in zip(pos, d)]
    elif mv == "orbit":
        p2 = [l + r for l, r in zip(look, _rot_y([-x for x in d], a))]
    elif mv == "arc":                                   # orbit + push in: a spiral onto the subject
        p2 = [l + r * (1 - c.get("push", 0.2) * k) for l, r in zip(look, _rot_y([-x for x in d], a))]
    elif mv in ("pan", "whip"):
        l2 = [p + r for p, r in zip(pos, _rot_y(d, a))]
    elif mv in ("rise", "drop"):
        dy = a if mv == "rise" else -a
        p2 = [pos[0], pos[1] + dy, pos[2]]
        l2 = [look[0], look[1] + dy * 0.3, look[2]]
    elif mv == "truck":                                 # slide sideways, the view stays parallel
        r = _right(d)
        p2 = [p + v * a for p, v in zip(pos, r)]
        l2 = [l + v * a for l, v in zip(look, r)]
    elif mv == "tilt":                                  # the head tips up (+) or down (-), the camera stays put
        h, L = math.hypot(d[0], d[2]) or 1e-6, math.sqrt(sum(v * v for v in d))
        pit = math.atan2(d[1], h) + math.radians(a)
        pit = max(-1.45, min(1.45, pit))
        l2 = [pos[0] + d[0] / h * L * math.cos(pit), pos[1] + L * math.sin(pit), pos[2] + d[2] / h * L * math.cos(pit)]
    elif mv in ("zoom", "crash"):
        f2 = fov * (1 - a)
    elif mv == "crane":                                 # up (and a little in), still looking at the subject
        p2 = [p + v * c.get("push", 0.2) * k for p, v in zip(pos, d)]
        p2[1] += a
        l2 = [look[0], look[1] + a * 0.25, look[2]]
    elif mv == "reveal":                                # back and up: the subject shrinks into its world
        p2 = [p - v * a for p, v in zip(pos, d)]
        p2[1] += c.get("up", 1.2) * k
        l2 = [look[0], look[1] + c.get("up", 1.2) * k * 0.3, look[2]]
    elif mv == "dolly_zoom":                            # back while the fov narrows: the subject stays, the world stretches
        p2 = [p - v * a for p, v in zip(pos, d)]
        f2 = math.degrees(2 * math.atan(math.tan(math.radians(fov) / 2) / (1 + a)))
    elif mv in ("fly", "glide"):                        # smooth 3D point-A to point-B camera travel (with optional arc lift)
        if "pos2" in c:
            p2 = lerp(pos, _cam_pt(c["pos2"]), k)
        if c.get("lift"):
            p2[1] += 4.0 * float(c["lift"]) * k * (1.0 - k)
        if "aim" in c:
            l2 = lerp(look, _pt(c["aim"]), k)
    if "fov2" in c and mv not in ("zoom", "crash", "dolly_zoom"):
        f2 = fov + (c["fov2"] - fov) * k
    if "pos2" in c and mv not in ("fly", "glide"):
        p2 = lerp(p2, _cam_pt(c["pos2"]), k)
    if "aim" in c and mv not in ("fly", "glide"):
        l2 = lerp(l2, _pt(c["aim"]), k)
    return p2, l2, round(f2, 2)


def _move(sid, c, pos, look, fov, keys, heights):
    """camera keys for one shot: `move` (one move) or `moves` (a list run one after another, each from where the last
    ended: e.g. [{"move": "push", "end": "@word"}, {"move": "whip", "start": "@word"}])"""
    end = N(sid) + T
    segs = c.get("moves") or [c]
    if len(segs) == 1 and segs[0].get("move", "drift") == "track" and keys:
        ks = []
        for f in range(0, end + 1, 6):
            cs = [core.at_frame(k, f) for k in keys.values()]
            cx = [sum(p[i] for p in cs) / len(cs) for i in range(3)]
            hy = sum(heights.values()) / len(heights) * 0.6
            tgt = [cx[0], cx[1] + hy, cx[2]]
            off = [a - b for a, b in zip(pos, look)]
            ks.append(cam(f, [t + o for t, o in zip(tgt, off)], tgt, fov, "linear"))
        if ks[-1]["f"] != end:
            ks.append(dict(ks[-1], f=end))
        return ks
    ks = [cam(0, pos, look, fov)]
    for sg in segs:
        mv = sg.get("move", "drift")
        assert mv in MOVES and mv != "track", f"{sid}: camera move {mv!r} unknown (or `track` inside `moves`)"
        amt = sg.get("amt", MOVES[mv])
        f0 = max(F(sid, sg.get("start", 0)), ks[-1]["f"])
        f1 = F(sid, sg["end"], N(sid) - 1) if "end" in sg else (f0 + LEN[mv] if mv in LEN else N(sid) - 1)
        f1 = max(f1, f0 + 1)
        ease = sg.get("ease", "expoOut" if mv == "crash" else "linear")
        if f0 > ks[-1]["f"]:
            ks.append(cam(f0, pos, look, fov))
        if mv == "punch":                               # fov snaps in, holds, springs back past its start and settles
            fi = f0 + sg.get("in", 4)
            fh = fi + sg.get("hold", 6)
            fo = max(F(sid, sg["end"]), fh + 1) if "end" in sg else fh + sg.get("out", 12)
            ks.append(cam(fi, pos, look, round(fov * (1 - amt), 2), "expoOut"))
            ks.append(cam(fh, pos, look, round(fov * (1 - amt), 2), "linear"))
            ks.append(cam(fo, pos, look, fov, sg.get("ease", "backOut")))
            continue
        if mv == "handheld":                            # a held camera breathing: small offsets every 6 frames
            for i, f in enumerate(range(f0 + 6, f1 + 1, 6)):
                w = [math.sin(i * 1.9 + 0.3), math.sin(i * 1.3 + 2.1) * 0.7, math.sin(i * 2.3 + 1.1)]
                ks.append(cam(f, [p + v * amt for p, v in zip(pos, w)],
                              [l + v * amt * 1.6 for l, v in zip(look, w[::-1])], fov, "linear"))
            ks.append(cam(f1, pos, look, fov, "linear"))
            continue
        if mv in SAMPLED:
            for f in range(f0 + 3, f1, 3):
                p, l, fv = _target(mv, amt, EASES[ease]((f - f0) / (f1 - f0)), pos, look, fov, sg)
                ks.append(cam(f, p, l, fv, "linear"))
            pos, look, fov = _target(mv, amt, 1.0, pos, look, fov, sg)
            ks.append(cam(f1, pos, look, fov, "linear"))
        else:
            pos, look, fov = _target(mv, amt, 1.0, pos, look, fov, sg)
            ks.append(cam(f1, pos, look, fov, ease))
    if end > ks[-1]["f"]:
        # Extend subtle final motion for standalone shots, OR lock exact N(sid)-1 state when continuous so next shot matches cleanly
        if SPEC.get("continuous"):
            ks.append(cam(end, pos, look, fov, "linear"))
        else:
            d_tail = [a - b for a, b in zip(look, pos)]
            last_mv = segs[-1].get("move", "drift") if segs else "drift"
            pos_end = pos if last_mv == "hold" else [p + v * 0.03 for p, v in zip(pos, d_tail)]
            ks.append(cam(end, pos_end, look, fov, "linear"))
    return ks


def _solid(env):
    try:
        from mcshort.waves import world_solid_cells
        return world_solid_cells(env)
    except Exception:
        return {}


def _inside(cells, p):
    return (math.floor(p[0]), math.floor(p[1]), math.floor(p[2])) in cells


# ---------------------------------------------------------------- ground legality
# mcq refuses a render for CLIP ("body inside a block") and FLOAT ("feet above the solid top").
# Both come from the same mistake: a builder writes a round number like [-12.6, 0.0, 2.2] beside a
# raised plank floor and a shoulder ends up inside the neighbouring cell. Every figure's position
# passes through _figs(), so the check belongs here rather than in each builder.
_NUDGE_LOG: list[str] = []


def _legal_ground(cells, x, z, y_hint=0.0, body_r=0.30):
    """([x, y, z] legal stand, why) or (None, why). Ground under the feet, body footprint open."""
    if not cells:
        return None, "no set cells (set not staged)"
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
        for dy in (1, 2):                      # knees to chest must be clear
            for ox in (-body_r, 0.0, body_r):
                for oz in (-body_r, 0.0, body_r):
                    if (math.floor(px + ox), top + dy - 1, math.floor(pz + oz)) in cells:
                        return None
        return [round(px, 3), float(top), round(pz, 3)]

    hit = legal(x, z)
    if hit:
        return hit, "ok"
    best = None
    for radius in (0.25, 0.5, 0.75, 1.0):
        for dx, dz in ((radius, 0), (-radius, 0), (0, radius), (0, -radius),
                       (radius, radius), (-radius, radius), (radius, -radius), (-radius, -radius)):
            spot = legal(x + dx, z + dz)
            if spot and (best is None or math.hypot(spot[0] - x, spot[2] - z) < math.hypot(best[0] - x, best[2] - z)):
                best = spot
        if best:
            return best, f"nudged {math.hypot(best[0] - x, best[2] - z):.2f} m onto legal ground"
    return None, "no legal standing spot within 1 m (no floor, or solid at body height)"


def _set_mobs(env):
    """Static mob specs {id: (at, facing, h)} from the staged/source set so fit() respects compose.see set mobs."""
    try:
        from mcshort.waves import set_file
        v = json.loads(set_file(env).read_text(encoding="utf-8"))
        out = {}
        for m in v.get("mobs") or []:
            h = 0.9 if m.get("baby") else (1.95 if m.get("mob") in ("villager", "zombie_villager", "witch", "pillager", "vindicator", "evoker") else 1.8)
            out[m["id"]] = (list(m["at"]), m.get("facing", 0), h)
        return out
    except Exception:
        return {}


def _cam_clear(cells, p, clearance=0.32):
    """True when the lens is clear of set geometry, using mcq's own CAM_SOLID test.

    gate.py fails a camera inside a solid block, or within 0.25 m of a solid face, by sampling 26
    unit directions at 0.08 / 0.16 / 0.25 m. _near_solid samples a 3x3x3 box instead, which misses
    a face directly above or below a lens hovering 0.47 m off the floor - exactly the CAM_SOLID
    the gate kept reporting on `low_angle` shots.
    """
    if not cells:
        return True
    base = (math.floor(p[0]), math.floor(p[1]), math.floor(p[2]))
    if base in cells:
        return False
    d = 0.7071067811865476
    dirs = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)]
    for r in (0.08, 0.16, 0.25, clearance):
        for dx, dy, dz in dirs:
            n = math.sqrt(dx * dx + dy * dy + dz * dz)
            q = (math.floor(p[0] + dx / n * r), math.floor(p[1] + dy / n * r), math.floor(p[2] + dz / n * r))
            if q in cells:
                return False
    return True


def _near_solid(cells, p, r=0.35):
    for dx in (-r, 0.0, r):
        for dy in (-0.25, 0.0, 0.3):
            for dz in (-r, 0.0, r):
                if _inside(cells, [p[0] + dx, p[1] + dy, p[2] + dz]):
                    return True
    return False


def _boxes(ck, keys, heights, who, n, see_pts=()):
    # Every frame, not every 3rd. The gate checks every frame, so a 3-frame stride left a cut
    # head (or a figure sliding out) invisible to the fitter between samples.
    out = []
    # n arrives as a float for some shots (N() reads the plan's frame span); range() needs an int.
    for f in range(0, int(n)):
        for fid in who:
            b = fig_box(ck, keys[fid], f, heights[fid])
            if b != "hidden":
                out.append(b)
        for (fa, fb), pt in see_pts:
            if fa <= f <= fb:
                p = core.project(ck, f, pt)
                out.append((p[0] - 0.03, p[0] + 0.03, p[1] - 0.03, p[1] + 0.03) if p else None)
    return out


def _fits(bx):
    return all(b is not None and b[0] >= ZONE[0] and b[1] <= ZONE[1] and b[2] >= ZONE[2] and b[3] <= ZONE[3] for b in bx)


def fit(sid, ck, keys, heights, who, cells, see_pts=()):
    """Keep `who` (and compose.see landmarks/mobs) inside the Shorts safe zone without plunging look.y underground:
    nudge only edge overflows (clamped above ground level), then dolly back, then widen fov."""
    who = [w for w in who if w in keys]
    n = N(sid)
    # NOTE: do not early-return "fit ok" here. Framing may already fit while the LENS is on the
    # floor, inside a wall, or aiming at the dirt - all of which the gate fails (CAM_SOLID, WALL,
    # CAM_TELEPORT). The safety passes below (aim / level / clearance) must always run; the
    # overflow passes are skipped by their own `_fits` checks anyway.
    framing_ok_at_entry = (not who and not see_pts) or _fits(_boxes(ck, keys, heights, who, n, see_pts))
    orig_look_y = [k["look"][1] for k in ck]
    min_floor_y = min(heights[w] * 0.25 for w in who) if who else 0.45
    notes = []
    for _ in range(4):                                   # re-aim: only fix zone overflow (never yank foreground feet up to cy=0.42 at background depth)
        bx = _boxes(ck, keys, heights, who, n, see_pts)
        if any(b is None for b in bx):
            break
        if _fits(bx):
            break
        bx0, bx1 = min(b[0] for b in bx), max(b[1] for b in bx)
        by0, by1 = min(b[2] for b in bx), max(b[3] for b in bx)
        cx = (bx0 + bx1) / 2
        dx = (bx0 - ZONE[0]) if bx0 < ZONE[0] else ((bx1 - ZONE[1]) if bx1 > ZONE[1] else (cx - 0.44) * 0.5)
        if by0 < ZONE[2] and by1 > ZONE[3]:
            dy = 0.0                                     # taller than zone -> needs dolly-back / widen, not pitching into dirt
        elif by0 < ZONE[2]:
            dy = by0 - (ZONE[2] + 0.02)
        elif by1 > ZONE[3]:
            dy = by1 - (ZONE[3] - 0.02)
        else:
            dy = 0.0
        if abs(dx) < 0.02 and abs(dy) < 0.02:
            break
        for i, k in enumerate(ck):
            d = [l - p for l, p in zip(k["look"], k["pos"])]
            dist = math.sqrt(sum(v * v for v in d))
            th = math.tan(math.radians(k["fov"]) / 2)
            rt = [-d[2], 0, d[0]]
            rn = math.sqrt(rt[0] ** 2 + rt[2] ** 2) or 1
            ny = k["look"][1] - dy * 1.4 * th * dist
            floor_y = min(orig_look_y[i], min_floor_y)
            k["look"] = [round(k["look"][0] + rt[0] / rn * dx * 1.5 * th * core.ASPECT * dist, 3),
                         round(max(floor_y, ny), 3),
                         round(k["look"][2] + rt[2] / rn * dx * 1.5 * th * core.ASPECT * dist, 3)]
        if "re-aim" not in notes:
            notes.append("re-aim")
    # AIM AT THE SUBJECT FIRST. The re-aim pass above only nudges by the amount a box overflows the
    # zone, so it cannot recover a camera that is pointed at nothing (shot 08 aimed 2.75 m over a
    # 0.95 m child: the box sat at y 1.83-2.11, entirely above frame, and every later pass just
    # dollied further away). Point the lens at the centroid of what must be visible, which is what
    # the shot means to show, and only then correct the residual overflow.
    aim_pt = None
    if who:
        _a = [0.0, 0.0, 0.0]
        _c = 0
        for fid in who:
            for f in (0, n // 2, n - 1):
                k = keys[fid]
                pt = core.at_frame(k, f, "at") if isinstance(k, list) else k["at"]
                _a[0] += pt[0]; _a[1] += pt[1] + heights[fid] * 0.55; _a[2] += pt[2]
                _c += 1
        if _c:
            aim_pt = [v / _c for v in _a]
    if who and not framing_ok_at_entry and aim_pt:
        for k in ck:
            d = [l - p for l, p in zip(k["look"], k["pos"])]
            dist = math.sqrt(sum(v * v for v in d)) or 1.0
            newd = [aim_pt[i] - k["pos"][i] for i in range(3)]
            nd = math.sqrt(sum(v * v for v in newd)) or 1.0
            k["look"] = [round(k["pos"][i] + newd[i] / nd * max(dist, nd), 3) for i in range(3)]
        notes.append("aim")
    # A dolly-back that leaves the set is a worse failure than a slightly loose frame: mcq reports
    # OUT_OF_SET ("camera outside the set bounds ... and no backdrop") and the shot renders against
    # void. The old guard was a hardcoded +-24 that is larger than most sets, so the fitter happily
    # pushed lenses past the set edge (23 OUT_OF_SET FAILs). Derive the real bounds from the cells.
    bx = [c[0] for c in cells] or [0]
    bz = [c[2] for c in cells] or [0]
    lim_x = (min(bx) + 1.0, max(bx) + 1.0)
    lim_z = (min(bz) + 1.0, max(bz) + 1.0)

    def _in_set(p):
        return lim_x[0] <= p[0] <= lim_x[1] and lim_z[0] <= p[2] <= lim_z[1]

    for i in range(12):                                  # dolly back
        if _fits(_boxes(ck, keys, heights, who, n, see_pts)):
            break
        moved = False
        for k in ck:
            # Retreat HORIZONTALLY. Receding along the look vector climbs the lens whenever the
            # camera looks down (a `low_angle` beat aims up from the floor, so the dolly lifted it to
            # y 6.9-7.4 and turned a knee-height shot into a rooftop one). Keep the height, back off
            # along the ground-projected view direction.
            dx, dz = k["pos"][0] - k["look"][0], k["pos"][2] - k["look"][2]
            horiz_d = math.hypot(dx, dz)
            if horiz_d < 1e-6:
                continue
            step = max(0.35, horiz_d * 0.08)
            p2 = [k["pos"][0] + dx / horiz_d * step, k["pos"][1], k["pos"][2] + dz / horiz_d * step]
            # every key must stay inside the set AND out of solid blocks, or this dolly step is
            # refused - a lens pushed into the void is not a fix for a cut head.
            if _in_set(p2) and not _near_solid(cells, p2):
                if aim_pt:
                    newd = [aim_pt[j] - p2[j] for j in range(3)]
                    nd = math.sqrt(sum(v * v for v in newd)) or 1.0
                    old_d = math.sqrt(sum((k["look"][j] - k["pos"][j]) ** 2 for j in range(3))) or 1.0
                    span = max(old_d, nd)
                    k["look"] = [round(p2[j] + newd[j] / nd * span, 3) for j in range(3)]
                else:
                    k["look"] = [round(k["look"][i] + (p2[i] - k["pos"][i]), 3) for i in range(3)]
                k["pos"] = [round(v, 3) for v in p2]
                moved = True
        if not moved:
            break
        notes.append("back") if "back" not in notes else None
    for i in range(6):                                   # widen
        if _fits(_boxes(ck, keys, heights, who, n, see_pts)):
            break
        for k in ck:
            # 78 deg is still a normal short lens. 75 stopped the pass short of fitting figure-heavy
            # shots that had no dolly room left (the lens was already at the set edge).
            k["fov"] = min(78, k["fov"] + 3)
        notes.append("fov+") if "fov+" not in notes else None
    # PITCH SANITY: a shot of standing figures never needs to stare at the dirt. A look vector that
    # points below the horizon by more than ~18 deg means the camera is aiming under the cast, so
    # everyone is out of the top of frame (shot 54: -24.7 deg, both figures invisible 100% of the
    # shot). Clamp the aim back to a level-ish framing before the clearance pass.
    min_subj_y = min(
        (core.at_frame(keys[fid], f, "at")[1] if isinstance(keys[fid], list) else keys[fid]["at"][1])
        for fid in who for f in (0, n // 2, n - 1)
    ) if who else 0.0
    for k in ck:
        d = [l - p for l, p in zip(k["look"], k["pos"])]
        horiz = math.hypot(d[0], d[2]) or 1e-9
        pitch = math.atan2(d[1], horiz)
        max_down = math.radians(-18.0)
        if pitch < max_down:
            d[1] = math.tan(max_down) * horiz
            k["look"] = [round(k["pos"][i] + d[i], 3) for i in range(3)]
            if "level" not in notes:
                notes.append("level")
        if k["look"][1] < min_subj_y - 0.35 and (k["pos"][1] - (min_subj_y - 0.35)) / max(1.0, horiz) < 0.35:
            # Never plunge camera look deep underground in front of flat ground subjects
            if aim_pt:
                newd = [aim_pt[j] - k["pos"][j] for j in range(3)]
                nd = math.sqrt(sum(v * v for v in newd)) or 1.0
                k["look"] = [round(k["pos"][j] + newd[j] / nd * max(horiz, nd), 3) for j in range(3)]
            else:
                k["look"] = [k["look"][0], round(max(k["look"][1], min_subj_y - 0.2), 3), k["look"][2]]
    # FINAL CLEARANCE: the lens must not sit in, or within a hair of, set geometry. cam_director
    # clears each key when it builds it, but every pass above moves the lens, and a camera inside a
    # wall is a black frame (mcq CAM_SOLID / WALL). Lift it out, keeping the aim.
    for _ in range(8):
        dirty = [k for k in ck if _near_solid(cells, k["pos"], r=0.30)]
        if not dirty:
            break
        for k in dirty:
            # Step back along the ground-plane view direction, not up. Climbing was how a
            # knee-height beat ended up shot from a rooftop (y 7.2 on a subject at y 0.0): the lens
            # had to clear a wall, and 0.55 m per step of altitude was the only way it found.
            dx, dz = k["pos"][0] - k["look"][0], k["pos"][2] - k["look"][2]
            n = math.hypot(dx, dz) or 1.0
            # A lens must also stay off the FLOOR: mcq fails CAM_SOLID at 0.16 m from a face, and a
            # `low_angle` preset starts the camera ~0.5 m up, i.e. right on top of it. 0.9 m is a
            # knee-height camera that still reads as low.
            y = max(k["pos"][1], 0.9)
            moved_ok = False
            for step in (0.45, 0.9, 1.4):        # back off progressively, then accept a lift
                cand = [k["pos"][0] + dx / n * step, y, k["pos"][2] + dz / n * step]
                if not _near_solid(cells, cand, r=0.30) and _in_set(cand):
                    k["pos"] = [round(v, 3) for v in cand]
                    moved_ok = True
                    break
            if not moved_ok:
                k["pos"] = [k["pos"][0], round(y + 0.45, 3), k["pos"][2]]
        notes.append("clear") if "clear" not in notes else None

    ok = _fits(_boxes(ck, keys, heights, who, n, see_pts))
    if not notes:
        return "fit ok"
    return ("fit " + "+".join(notes) + (" ok" if ok else " STILL OUT (fix by hand)"))


_FRAME_KEYS = {"f", "f0", "f1", "pop", "break", "bite", "start", "out", "until", "burn", "appear"}
_FRAME_LISTS = {"hits", "press", "front"}
_KEYPAIR_LISTS = {"open", "keys", "dream", "veil", "storm", "flashback", "eyelids", "fadeBlack", "click", "cycle", "lit", "lid", "flush"}
_TIMED_OVERLAY_KEYS = {"worldMarks", "hud", "endToast", "media"}


def _fval(sid, v):
    if isinstance(v, str) and (v.startswith("@") or v in ("mid", "end") or v.startswith("end") or v.startswith("mid")):
        return F(sid, v)
    return v


def _resolve_raw(sid, obj):
    """Resolve @word / mid / end frame expressions inside direction `raw` blocks so JS gets clean integers."""
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "tags" and isinstance(v, list):
                resolved_tags = []
                for tg in v:
                    if isinstance(tg, str) and ":" in tg:
                        name, _, rest = tg.partition(":")
                        if "@" in rest and ":" not in rest:
                            who, _, rng = rest.partition("@")
                            m_rng = re.match(r"^(.*?)-((?:\d+|mid|end(?:[+-]\d+)?|@[\w'\-.#+-]+))$", rng)
                            if m_rng:
                                p0, p1 = m_rng.group(1), m_rng.group(2)
                                a = int(p0) if p0.isdigit() else _fval(sid, p0 if (p0.startswith("@") or p0.startswith("mid") or p0.startswith("end")) else ("@" + p0))
                                b = int(p1) if p1.isdigit() else _fval(sid, p1 if (p1.startswith("@") or p1.startswith("mid") or p1.startswith("end")) else ("@" + p1))
                            else:
                                p0 = rng if (rng.startswith("@") or rng.startswith("mid") or rng.startswith("end") or rng.isdigit()) else ("@" + rng)
                                a = int(p0) if str(p0).isdigit() else _fval(sid, p0)
                                b = N(sid) + 12
                            resolved_tags.append(f"{name}:{who}@{a}-{b}")
                            continue
                        elif ":" in rest:
                            who, _, rng = rest.partition(":")
                            if "-" in rng and not rng.startswith("@") or (rng.count("-") == 1 and "@" in rng):
                                a, b = rng.split("-", 1) if rng.count("-") == 1 else (rng, str(N(sid) + 12))
                                resolved_tags.append(f"{name}:{who}@{_fval(sid, a)}-{_fval(sid, b)}")
                            else:
                                resolved_tags.append(f"{name}:{who}@{_fval(sid, rng)}-{N(sid) + 12}")
                            continue
                    resolved_tags.append(tg)
                out[k] = resolved_tags
            elif k == "cells" and isinstance(v, list):
                out[k] = [[*row[:3], _fval(sid, row[3]), *row[4:]] if isinstance(row, list) and len(row) >= 4 else row for row in v]
            elif k in _FRAME_KEYS:
                out[k] = _fval(sid, v)
            elif k in _FRAME_LISTS and isinstance(v, list):
                out[k] = [_fval(sid, x) for x in v]
            elif k in _KEYPAIR_LISTS and isinstance(v, list):
                out[k] = [[_fval(sid, pair[0]), *pair[1:]] if isinstance(pair, list) and pair else pair for pair in v]
            elif k in _TIMED_OVERLAY_KEYS and isinstance(v, list):
                resolved_items = []
                for item in v:
                    if isinstance(item, dict):
                        ni = _resolve_raw(sid, item)
                        for tk in ("from", "to"):
                            if tk in ni and isinstance(ni[tk], str):
                                ni[tk] = _fval(sid, ni[tk])
                        resolved_items.append(ni)
                    else:
                        resolved_items.append(_resolve_raw(sid, item))
                out[k] = resolved_items
            elif k == "whip":
                # Normalize whip to WhipSpec[] with dir in {"h", "v"} so TapperFx.tsx never crashes!
                norm_whips = _normalize_whips(sid, [_resolve_raw(sid, wi) for wi in (v if isinstance(v, list) else ([v] if isinstance(v, dict) else [])) if isinstance(wi, dict)])
                if norm_whips:
                    out[k] = norm_whips
            elif k == "shake" and isinstance(v, list):
                resolved_shakes = []
                for item in v:
                    if isinstance(item, list) and len(item) >= 3:
                        f0_v = _fval(sid, item[0])
                        ln_v = item[2]
                        if isinstance(ln_v, str):
                            ln_v = max(1, int(_fval(sid, ln_v)) - int(f0_v)) if isinstance(f0_v, (int, float)) else 12
                        resolved_shakes.append([f0_v, item[1], ln_v, *item[3:]])
                    else:
                        resolved_shakes.append(_resolve_raw(sid, item))
                out[k] = resolved_shakes
            elif k == "fxProps" and isinstance(v, dict):
                fp_out = {}
                for pid, spec in v.items():
                    if isinstance(spec, dict):
                        ns = dict(spec)
                        # fxProps has no frame keys in renderer; keep numeric shape intact
                        fp_out[pid] = ns
                    else:
                        fp_out[pid] = spec
                out[k] = fp_out
            elif k == "chests" and isinstance(v, list):
                ch_out = []
                for spec in v:
                    if not isinstance(spec, dict):
                        ch_out.append(spec); continue
                    ns = dict(spec)
                    for ck in ("open", "pos", "rot"):
                        if isinstance(ns.get(ck), list):
                            ns[ck] = [[_fval(sid, pair[0]), *pair[1:]] if isinstance(pair, list) and pair else pair for pair in ns[ck]]
                    if "pop" in ns and isinstance(ns["pop"], str):
                        ns["pop"] = _fval(sid, ns["pop"])
                    ch_out.append(ns)
                out[k] = ch_out
            elif k == "blockProps" and isinstance(v, list):
                bp_out = []
                for spec in v:
                    if not isinstance(spec, dict):
                        bp_out.append(spec); continue
                    ns = dict(spec)
                    if isinstance(ns.get("path"), list):
                        np = []
                        for key in ns["path"]:
                            if isinstance(key, dict):
                                nk = dict(key)
                                if "f" in nk:
                                    nk["f"] = _fval(sid, nk["f"])
                                np.append(nk)
                            else:
                                np.append(key)
                        ns["path"] = np
                    for fk in ("f0", "f1"):
                        if fk in ns:
                            ns[fk] = _fval(sid, ns[fk])
                    bp_out.append(ns)
                out[k] = bp_out
            elif k in ("mudTints", "makeupTints", "sunHats") and isinstance(v, dict):
                out[k] = {
                    actor: [[_fval(sid, pair[0]), *pair[1:]] if isinstance(pair, list) and pair else pair for pair in pairs]
                    if isinstance(pairs, list) else pairs
                    for actor, pairs in v.items()
                }
            else:
                out[k] = _resolve_raw(sid, v)
        return out
    if isinstance(obj, list):
        return [_resolve_raw(sid, x) for x in obj]
    return obj


def _resolve_act(sid, a, keys, heights, ck):
    a = dict(a)
    f = F(sid, a.get("f", 0))
    a["f"] = f
    if "f2" in a:
        a["f2"] = F(sid, a["f2"])
    if isinstance(a.get("len"), str):
        a["len"] = max(1, F(sid, a["len"]) - f)
    t = a.get("target")
    if t == "cam":
        a["target"] = [round(v, 3) for v in core.at_frame(ck, f, "pos")]
    elif isinstance(t, str) and t in keys:
        p = core.at_frame(keys[t], f)
        a["target"] = [round(p[0], 3), round(p[1] + heights[t] * EYE, 3), round(p[2], 3)]
    return a


def auto(sid, prefix=None):
    """(env, d, figs) for one shot from its spec; d is a plain direction dict the caller may extend"""
    if not SPEC:
        load()
    s = SPEC["shots"].get(sid)
    assert s is not None, f"{sid}: no autokey spec"
    base = s.get("set") or set_for(sid) or core.A.get("defaultSet")
    assert base, f"{sid}: no stage set (spec 'set', anchors shotSets or defaultSet)"
    c = s.get("cam") or {}
    defs = SPEC.get("defaults") or {}
    use_sketch = cam_director.is_director_cam(c) or bool(s.get("reveal")) or (SPEC.get("cameraEngine") == "sketch") or (defs.get("cameraEngine") == "sketch")
    from_prev = (c.get("from") == "prev") or (bool(SPEC.get("continuous")) and not s.get("cut") and not c.get("cut") and "from" not in c and core.prv(sid) in _PREV_CAM)
    keys, heights, mobs = _figs(sid, s, base=base)
    set_mobs = _set_mobs(base)
    cells = _solid(base)
    whips = []
    if use_sketch and not ("pos" in c and "look" in c and c.get("move") in ("fly", "glide")):
        ps = core.prv(sid)
        prev_pose = None
        if bool(SPEC.get("continuous", True)) and not s.get("cut") and not c.get("cut") and ps in _PREV_CAM:
            p0, l0, f0 = _PREV_CAM[ps]
            prev_pose = dict(_PREV_POSE[ps]) if ps in _PREV_POSE else {"pos": list(p0), "look": list(l0), "fov": float(f0)}
            prev_pose.update({"pos": list(p0), "look": list(l0), "fov": float(f0)})
        cam_style = str(SPEC.get("cameraStyle") or defs.get("cameraStyle") or (core.CFG.get("direction") or {}).get("cameraStyle") or "in-this-town")
        first_sid = core.ORDER[0] if core.ORDER else None
        shot_start_f = core.SHOTS.get(sid, (999, 0))[0] if hasattr(core, "SHOTS") else 999
        is_hook = (sid == first_sid) or (shot_start_f / max(1.0, float(getattr(core, "FPS", 30))) < 3.0)
        ck, end_pose, whips = cam_director.build_cam_keys(
            sid, s, keys, heights, prev_pose, set_mobs, cells, continuous=bool(SPEC.get("continuous", True)), camera_style=cam_style,
            is_hook=is_hook,
        )
        _PREV_POSE[sid] = dict(end_pose)
        # Re-update any "cam" look targets using real interpolated camera position at each keyframe `f`
        fmap = _merged_figs(sid, s, base)
        def _ck_pos(ff: float):
            if not ck:
                return [0.0, 1.5, 8.0]
            if ff <= ck[0]["f"]:
                return ck[0]["pos"]
            for i in range(1, len(ck)):
                if ff <= ck[i]["f"]:
                    a, b = ck[i - 1], ck[i]
                    u = (ff - a["f"]) / max(1e-6, b["f"] - a["f"])
                    return [a["pos"][j] + (b["pos"][j] - a["pos"][j]) * u for j in range(3)]
            return ck[-1]["pos"]
        for fid, fs in fmap.items():
            if fid not in keys:
                continue
            top_cam = fs.get("look") == "cam"
            cam_frames = {F(sid, rk.get("f", 0), N(sid) - 1) for rk in (fs.get("keys") or []) if rk.get("look") == "cam"}
            if top_cam or cam_frames:
                for k in keys[fid]:
                    if top_cam or k["f"] in cam_frames or (cam_frames and k["f"] >= max(cam_frames)):
                        k["look"] = [round(v, 3) for v in _ck_pos(k["f"])]
    else:
        pos, look, fov = _base_cam(sid, c, allow_prev=not s.get("cut"))
        if c.get("eye") in keys:
            e = keys[c["eye"]][0]["at"]
            y = e[1] + heights[c["eye"]] * EYE
            look = [look[0], look[1] + (y - pos[1]), look[2]]
            pos = [pos[0], y, pos[2]]
        ck = _move(sid, c, pos, look, fov, keys, heights)
    env = base
    w_props = list((SPEC.get("world") or {}).get(base, {}).get("props") or [])
    props = w_props + list(s.get("props") or [])         # e.g. [{"id": "pick", "item": "netherite_pickaxe", "heldBy": "griefer"}]: a held item
    if mobs or props:
        from mcshort.waves import cast_set
        # PropPlacement is a strictObject with `at` and `heldBy` BOTH required (nullable): a resting
        # prop must carry heldBy: null and a held prop must carry at: null, or zod rejects the copy
        # with "expected string/array, received undefined". Fill both, let an explicit value win.
        props = [{"at": None, "heldBy": None, "facing": 0, **p} for p in props]
        env = cast_set(base, f"{prefix or SPEC.get('prefix', 'a')}{sid}", mobs=mobs, props=props)
        cells = _solid(env)
    # The fitter used to run ONLY for non-sketch cameras. Every shot of a sketch-directed film
    # therefore skipped the safe-zone guarantee entirely, and the staging gate found 100 framing
    # FAILs (cut heads, figures off screen) that no build step had ever checked.
    note = "sketch" if use_sketch else "no fit"
    if s.get("fit", not from_prev) and not s.get("pov") and not from_prev:
        # Include static set mobs referenced in `frame` or `compose.see`, plus `compose.see` point landmarks
        fit_keys = dict(keys)
        fit_heights = dict(heights)
        for mid, (mat, mfc, mh) in set_mobs.items():
            if mid not in fit_keys:
                fit_keys[mid] = still(mat, mfc, N(sid))
                fit_heights[mid] = mh
        # Fit the shot's SUBJECTS (`frame`), not every keyed figure. Widening to all keys made the
        # lens pull back to include background extras that are badly placed, which turned 2
        # OUT_OF_SET findings into 23: the film's defects were only hidden by tight framing.
        # A figure the shot does not frame is allowed to sit off screen (the gate skips it).
        who = list(s.get("frame") or list((s.get("figs") or {}).keys()) or list(keys))
        see_pts = []
        for it in (s.get("compose") or {}).get("see") or []:
            if it.get("id") and it["id"] in fit_keys and it["id"] not in who:
                who.append(it["id"])
            if "at" in it:
                r = it.get("f") or [0, "end"]
                see_pts.append(((F(sid, r[0]), F(sid, r[1], N(sid) - 1)), _pt(it["at"])))
        note = fit(sid, ck, fit_keys, fit_heights, who, cells, see_pts=see_pts)
    _ca, _cb, _ck = core.seg(ck, N(sid) - 1)
    _fov_end = _ca["fov"] + (_cb["fov"] - _ca["fov"]) * _ck
    _PREV_CAM[sid] = (core.at_frame(ck, N(sid) - 1, "pos"), core.at_frame(ck, N(sid) - 1, "look"), _fov_end)
    d = {"cam": ck}
    if s.get("cut"):
        d["cut"] = True
    if s.get("revisit"):
        d["revisit"] = True
    if c.get("shake"):                  # impact shakes: [{"f": "@BOOM", "amp": 0.3, "len": 12}]
        d["shake"] = [{"f": F(sid, x.get("f", 0)), "amp": x.get("amp", 0.3), "len": x.get("len", 12)} for x in c["shake"]]
    if not use_sketch:
        cur_f = 0
        for sg in (c.get("moves") or [c]):
            f0 = max(F(sid, sg.get("start", 0)), cur_f)
            mv = sg.get("move", "drift")
            f1 = max(f0 + 1, F(sid, sg["end"], N(sid) - 1) if "end" in sg else (f0 + LEN[mv] if mv in LEN else N(sid) - 1))
            if mv == "whip" or sg.get("blur"):
                whips.append({"f": f0, "len": max(4, f1 - f0), "dir": sg.get("dir", "h"), "amt": sg.get("blur", 1.0) if not isinstance(sg.get("blur"), bool) else 1.0})
            cur_f = f1
    if whips:
        d["whip"] = _normalize_whips(sid, whips)
    if s.get("pov"):
        pvs = s["pov"] if isinstance(s["pov"], list) else [s["pov"]]
        d["pov"] = [_resolve_raw(sid, pv) for pv in pvs]
    if keys:
        d["mobs"] = keys
    shot_tm = _is_allow_treadmill(s)
    fmap_acts = _merged_figs(sid, s, base) if base else (s.get("figs") or {})
    acts = {}
    for fid, lst in (s.get("acts") or {}).items():
        actor_tm = shot_tm or _is_allow_treadmill(fmap_acts.get(fid) or {})
        resolved_lst = []
        for a in lst:
            ra = _resolve_act(sid, a, keys, heights, ck)
            if not actor_tm and fid in keys and ra.get("kind") in ("walk", "run", "sprint"):
                f0_a = int(ra.get("f", 0))
                f1_a = f0_a + max(1, int(ra.get("len", 12)))
                p0_a = core.at_frame(keys[fid], f0_a)
                p1_a = core.at_frame(keys[fid], f1_a)
                if math.hypot(p1_a[0] - p0_a[0], p1_a[2] - p0_a[2]) < 0.25:
                    continue
            resolved_lst.append(ra)
        if resolved_lst:
            acts[fid] = resolved_lst
    if acts:
        d["acts"] = acts
    held = {}
    for p in props:                       # a held prop is in the hand from frame 0 unless the shot keys `held` itself
        if p.get("heldBy") and p["heldBy"] not in held:
            held[p["heldBy"]] = [{"f": 0, "item": p["id"]}]
    if held:
        d["held"] = held
    if s.get("raw"):
        raw_res = _resolve_raw(sid, s["raw"])
        if "held" in raw_res and "held" in d:
            merged_held = dict(d["held"])
            merged_held.update(raw_res["held"])
            raw_res["held"] = merged_held
        if "acts" in raw_res and "acts" in d:
            merged_acts = {k: list(v) for k, v in d["acts"].items()}
            for ak, av in raw_res["acts"].items():
                merged_acts[ak] = merged_acts.get(ak, []) + list(av)
            raw_res["acts"] = merged_acts
        import director_contract as _dc  # lives in scripts/, next to this package
        for _err in _dc.validate_fx_props(raw_res):
            raise ValueError(f"shot {sid}: {_err}")
        for _err in _dc.validate_block_props(raw_res):
            raise ValueError(f"shot {sid}: {_err}")
        d.update(raw_res)
        if "whip" in d:
            norm_w = _normalize_whips(sid, d["whip"])
            if norm_w:
                d["whip"] = norm_w
            else:
                d.pop("whip", None)
        if isinstance(raw_res.get("mobs"), dict) and isinstance(d.get("mobs"), dict):
            shot_tm_r = _is_allow_treadmill(s)
            fmap_r = _merged_figs(sid, s, base) if base else (s.get("figs") or {})
            for fid_r, track_r in list(d["mobs"].items()):
                if fid_r not in raw_res["mobs"] or not isinstance(track_r, list):
                    continue
                actor_tm_r = shot_tm_r or _is_allow_treadmill(fmap_r.get(fid_r) or {})
                clean_k = [
                    dict(item) for item in track_r
                    if isinstance(item, dict)
                    and isinstance(item.get("f"), (int, float))
                    and isinstance(item.get("at"), (list, tuple))
                    and len(item["at"]) >= 3
                ]
                if clean_k:
                    clean_k.sort(key=lambda item: float(item["f"]))
                    _strip_stationary_gait(clean_k, allow_treadmill=actor_tm_r)
                    d["mobs"][fid_r] = clean_k
        if isinstance(raw_res.get("acts"), dict) and isinstance(d.get("acts"), dict):
            shot_tm_a = _is_allow_treadmill(s)
            fmap_a = _merged_figs(sid, s, base) if base else (s.get("figs") or {})
            mobs_now = d.get("mobs") if isinstance(d.get("mobs"), dict) else {}
            for fid_a in list(raw_res["acts"].keys()):
                if fid_a not in d["acts"] or not isinstance(d["acts"][fid_a], list):
                    continue
                if shot_tm_a or _is_allow_treadmill(fmap_a.get(fid_a) or {}) or fid_a not in mobs_now:
                    continue
                kept_a = []
                for ra_item in d["acts"][fid_a]:
                    if isinstance(ra_item, dict) and ra_item.get("kind") in ("walk", "run", "sprint"):
                        f0_a = int(ra_item.get("f", 0)) if isinstance(ra_item.get("f"), (int, float)) else 0
                        f1_a = f0_a + max(1, int(ra_item.get("len", 12)) if isinstance(ra_item.get("len"), (int, float)) else 12)
                        p0_a = core.at_frame(mobs_now[fid_a], f0_a)
                        p1_a = core.at_frame(mobs_now[fid_a], f1_a)
                        if math.hypot(p1_a[0] - p0_a[0], p1_a[2] - p0_a[2]) < 0.25:
                            continue
                    kept_a.append(ra_item)
                if kept_a:
                    d["acts"][fid_a] = kept_a
                else:
                    d["acts"].pop(fid_a, None)
        # An explicit raw.cam replaces the director camera keys. Keep the continuity pose in sync so the
        # NEXT continuous shot blends from the camera actually on screen, not the discarded auto pose.
        if isinstance(raw_res.get("cam"), list) and raw_res["cam"]:
            try:
                _ra, _rb, _rk = core.seg(raw_res["cam"], N(sid) - 1)
                _rp = core.at_frame(raw_res["cam"], N(sid) - 1, "pos")
                _rl = core.at_frame(raw_res["cam"], N(sid) - 1, "look")
                _rf = float(_ra.get("fov", 50.0)) + (float(_rb.get("fov", _ra.get("fov", 50.0))) - float(_ra.get("fov", 50.0))) * _rk
                _PREV_CAM[sid] = (list(_rp), list(_rl), _rf)
                _PREV_POSE[sid] = {"pos": list(_rp), "look": list(_rl), "fov": _rf}
            except Exception:
                pass
    if keys:
        pf = {}
        end_f_shot = max(0, N(sid) - 1)
        for fid, ks in keys.items():
            st_a, st_b, kk = core.seg(ks, end_f_shot)
            end_at = [round(st_a["at"][j] + (st_b["at"][j] - st_a["at"][j]) * kk, 3) for j in range(3)]
            f0_fc = float(st_a.get("facing", 0.0))
            f1_fc = float(st_b.get("facing", f0_fc))
            df_fc = ((f1_fc - f0_fc + 180.0) % 360.0) - 180.0
            pf[fid] = (end_at, round(f0_fc + df_fc * kk, 1))
        _PREV_FIG[sid] = pf
    if use_sketch:
        tags = list(d.get("tags") or [])
        if not any(isinstance(t, str) and t.startswith("lead:") for t in tags):
            subj = (c.get("shots")[0].get("subject") if c.get("shots") else c.get("subject")) or cam_director._default_subject(s, keys)
            lid = None
            if isinstance(subj, str):
                if subj.startswith("face:"):
                    lid = subj[5:]
                elif subj.startswith("two:"):
                    lid = subj[4:].split(",")[0].strip()
                elif subj in keys:
                    lid = subj
            if not lid or lid not in keys:
                for it in (s.get("compose") or {}).get("see") or []:
                    if it.get("id") and it["id"] in keys:
                        lid = it["id"]
                        break
            if lid and lid in keys:
                tags.append(f"lead:{lid}")
            def _extract_subjs(sv):
                if isinstance(sv, str):
                    if sv.startswith(("two:", "group:")):
                        return [x.strip() for x in sv.split(":", 1)[1].split(",") if x.strip() and x.strip() in keys]
                    if sv.startswith("face:") and sv[5:] in keys:
                        return [sv[5:]]
                    if sv in keys:
                        return [sv]
                elif isinstance(sv, dict) and isinstance(sv.get("targets"), list):
                    return [str(x) for x in sv["targets"] if isinstance(x, str) and x in keys]
                return []

            if isinstance(c.get("shots"), list) and c.get("shots"):
                n_s = N(sid)
                cur_s = 0
                raw_sub_s = list(c["shots"])
                for idx_ss, sp_ss in enumerate(raw_sub_s):
                    ss_f0 = F(sid, sp_ss.get("start", sp_ss.get("at", cur_s))) if ("start" in sp_ss or "at" in sp_ss) else cur_s
                    if idx_ss == len(raw_sub_s) - 1 and "end" not in sp_ss:
                        ss_f1 = n_s - 1
                    elif "end" in sp_ss:
                        ss_f1 = F(sid, sp_ss["end"], n_s - 1)
                    elif "dur" in sp_ss:
                        ss_f1 = ss_f0 + max(3, int(round(float(sp_ss["dur"]) * 30.0)))
                    else:
                        ss_f1 = ss_f0 + max(6, (n_s - 1 - ss_f0) // max(1, len(raw_sub_s) - idx_ss))
                    ss_f0 = max(0, min(n_s - 2, ss_f0))
                    ss_f1 = max(ss_f0 + 1, min(n_s - 1, ss_f1))
                    cur_s = ss_f1
                    for fid_t in _extract_subjs(sp_ss.get("subject", c.get("subject"))):
                        tg = f"frame:{fid_t}@{ss_f0}-{ss_f1}"
                        if tg not in tags:
                            tags.append(tg)
            else:
                for fid_t in _extract_subjs(subj):
                    if f"frame:{fid_t}" not in tags:
                        tags.append(f"frame:{fid_t}")
            if tags:
                d["tags"] = tags
    if s.get("compose"):
        d["compose"] = _compose(sid, s["compose"])
    d["autokey"] = note
    return env, d, heights


def check_eases():
    """every `ease` in the spec (cam, moves, figs, raw ...) must be one the renderer knows: a typo ("in", "out",
    "easeInOut") used to surface as a KeyError deep in the gate. Stops with every bad one listed."""
    bad = []

    def walk(v, path):
        if isinstance(v, dict):
            for k, x in v.items():
                if k == "ease" and isinstance(x, str) and x not in EASES:
                    bad.append(f"{path}.ease = {x!r}")
                else:
                    walk(x, f"{path}.{k}")
        elif isinstance(v, list):
            for i, x in enumerate(v):
                walk(x, f"{path}[{i}]")
    for sid, s in SPEC["shots"].items():
        walk(s, sid)
    if bad:
        raise SystemExit("autokey: unknown ease (valid: " + " | ".join(EASES) + ")\n  " + "\n  ".join(bad))


def apply(S, sids=None):
    """keys every spec shot in `sids` (default: all spec shots not yet in S); returns {sid: fit note}"""
    if not SPEC:
        load()
    check_eases()
    out = {}
    for sid in sids if sids is not None else [s for s in core.ORDER if s in SPEC["shots"] and s not in S.D]:
        env, d, figs = auto(sid)
        S.shot(sid, env, d, figs=figs)
        out[sid] = d["autokey"]
    return out


def keep_base(S, only):
    """a subset run (`autokey.py <slug> 39`) re-keys only those shots: every other keyed shot already in the base is
    kept as it was, instead of turning into a placeholder (proof run _sbtest 2026-12-02: re-keying 39 wiped 31-38
    on the storyboard board). Returns the kept shot ids. `--fresh` turns this off."""
    dj, pj = core.OUT / "direction.json", core.OUT / "plan.json"
    if not (dj.exists() and pj.exists()):
        return []
    old = json.loads(dj.read_text(encoding="utf-8")).get("shots", {})
    env = {s["shotId"]: s["environmentId"] for s in json.loads(pj.read_text(encoding="utf-8")).get("shots", [])}
    kept = []
    for sid in core.ORDER:
        d = old.get(sid)
        if sid in only or not d or d.get("placeholder") or sid not in env:
            continue
        S.D[sid], S.ENV[sid], S.TRANS[sid] = d, env[sid], core.TRANS[sid]   # stored as built: on_shot already ran
        S.TEXT[sid] = " ".join(t for t, _ in core.words_in(sid))
        S.figs[sid] = {}
        kept.append(sid)
    return kept


def skeleton():
    """anim/autokey.json with a camera entry per shot (named camera from the shot's camera note, else its own)"""
    load()
    names = sorted([n for n in core.CAMS if not n[:2].isdigit()], key=len, reverse=True)
    for sid in core.ORDER:
        if sid in SPEC["shots"]:
            continue
        src = sid if sid in core.CAMS else next((n for n in names if n in core.CAMNOTE.get(sid, "")), sid)
        SPEC["shots"][sid] = {"cam": {"from": src, "move": "drift"}, "figs": {}, "acts": {}}
    p = core.P / "anim/autokey.json"
    p.write_text(json.dumps(SPEC, indent=1), encoding="utf-8")
    print("wrote", p, len(SPEC["shots"]), "shots")


if __name__ == "__main__":
    import subprocess
    av = sys.argv[1:]
    slug = av[0]
    base = av[av.index("--base") + 1] if "--base" in av else "auto"
    os.environ["MC_BASE"] = base
    core.init(slug, base)
    if "--skeleton" in av:
        skeleton()
        raise SystemExit(0)
    spec = av[av.index("--spec") + 1] if "--spec" in av else None
    load(spec)
    only = []
    for a in av[1:]:
        if a.startswith("--") or a in (base, spec):
            continue
        for t in a.split(","):
            if "-" in t and all(x.strip().isdigit() for x in t.split("-", 1)):     # "31-39" -> 31..39, width kept
                lo, hi = t.split("-", 1)
                only += [str(i).zfill(len(lo)) for i in range(int(lo), int(hi) + 1)]
            elif t:
                only.append(t)
    bad = [t for t in only if t not in SPEC["shots"]]
    if bad:
        raise SystemExit(f"autokey: no spec entry for {bad} (spec shots: {', '.join(sorted(SPEC['shots']))})")
    S = core.Short()
    kept = keep_base(S, only) if only and "--fresh" not in av else []
    notes = apply(S, only or None)
    filled = S.fill()
    S.write()
    for sid, nt in notes.items():
        print(f"  {sid} {S.ENV[sid]:20s} {nt}")
    print(f"{len(notes)} auto-keyed, {len(kept)} kept from the previous {base}, {len(filled)} placeholders -> {core.OUT}")
    if _NUDGE_LOG:
        print(f"ground nudges ({len(_NUDGE_LOG)}):")
        for n in _NUDGE_LOG:
            print("  -", n)
    core.check(S, list(notes))
    if "--no-gate" not in av and notes:
        r = subprocess.run([sys.executable, str(core.ROOT / "scripts/mccheck/mcq.py"), "gate", f"{slug}/{base}", ",".join(notes)], cwd=core.ROOT)
        raise SystemExit(r.returncode)
