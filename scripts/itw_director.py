#!/usr/bin/env python3
"""Post-ShotBuilder director pass for In This Town autokey specs (runs locally before sb.write).

Bridges ShotBuilder/cam_director output to scripts/mccheck/gate.py's explicit contract:
  - hard first-part camera reset on set changes (prev_pose never SLERPs across 40 m sets through walls)
  - explicit `lead:<id>` (gate otherwise defaults to the first keyed fig, often a background extra)
  - `ignore:<id>` for pure background extras (still drawn & animated; excluded from lead/see/edge checks)
  - `exit:<id>@a-end` for featured figures whose compose window ends before a later internal camera part
  - 9:16 horizontal `span` on point subjects so required `see` figures/points actually fit the narrow frame
  - per-contact-act forward-cone clamp evaluated at the act's own frame & live walk/key yaw (BACKWARD_ARM)
"""
from __future__ import annotations

import math
import re

AIMED = {"point", "reach", "tap", "knock", "press", "punch", "place", "mine", "bell"}


def frame_of(ck, sid: str, spec, default: int) -> int:
    n = ck.n(sid)
    if spec is None:
        return default
    if isinstance(spec, (int, float)):
        return max(0, min(n - 1, int(spec)))
    s = str(spec).strip()
    m = re.fullmatch(r"(end|mid)\s*([+-]\s*\d+)?", s)
    if m:
        base = n - 1 if m.group(1) == "end" else n // 2
        off = int(m.group(2).replace(" ", "")) if m.group(2) else 0
        return max(0, min(n - 1, base + off))
    if s.startswith("@"):
        body = s[1:].replace(" ", "")
        m = re.fullmatch(r"([A-Za-z']+)([+-]\d+)?", body)
        if m:
            word, off = m.group(1), int(m.group(2) or 0)
            return max(0, min(n - 1, ck.w(sid, word, 0.5, off)))
        m = re.fullmatch(r"(.+?)([+-]\d+)", body)
        if m:
            return max(0, min(n - 1, ck.w(sid, m.group(1), 0.5, int(m.group(2)))))
        return max(0, min(n - 1, ck.w(sid, body, 0.5)))
    return default


def _yaw(dx: float, dz: float) -> float:
    return math.degrees(math.atan2(-dx, dz)) if math.hypot(dx, dz) > 1e-6 else 0.0


def _pt3(v, default=(0.0, 0.0, 0.0)) -> list[float]:
    return [float(v[0]), float(v[1]), float(v[2])] if isinstance(v, (list, tuple)) and len(v) == 3 else list(default)


def pose_at(ck, sid: str, fs: dict, f: int) -> tuple[list[float], float]:
    """Approximate autokey._figs live feet + body yaw at shot-local frame f."""
    n = ck.n(sid)
    fc0 = float(fs.get("facing", 0.0)) if isinstance(fs.get("facing"), (int, float)) else 0.0
    w = fs.get("walk")
    if isinstance(w, dict) and w.get("via"):
        via = [_pt3(p) for p in w["via"]]
        f0 = frame_of(ck, sid, w.get("start", 0), 0)
        speed = float(w.get("speed", 0.12))
        if len(via) == 1:
            return via[0], fc0
        if f <= f0:
            return via[0], fc0
        rem = max(0.0, (f - f0) * speed)
        for a, b in zip(via, via[1:]):
            seg = math.dist(a, b)
            if rem <= seg and seg > 1e-6:
                t = rem / seg
                return [a[i] + (b[i] - a[i]) * t for i in range(3)], _yaw(b[0] - a[0], b[2] - a[2])
            rem -= seg
        a, b = via[-2], via[-1]
        return via[-1], _yaw(b[0] - a[0], b[2] - a[2])
    ks = fs.get("keys") or []
    if ks:
        rk = sorted(((frame_of(ck, sid, k.get("f", 0), 0), k) for k in ks), key=lambda x: x[0])
        if f <= rk[0][0]:
            k = rk[0][1]
            return _pt3(k.get("at") or fs.get("at")), float(k.get("facing", fc0))
        for (fa, a), (fb, b) in zip(rk, rk[1:]):
            if f <= fb:
                t = (f - fa) / max(1, fb - fa)
                pa, pb = _pt3(a.get("at") or fs.get("at")), _pt3(b.get("at") or fs.get("at"))
                ya = float(a.get("facing", b.get("facing", fc0)))
                yb = float(b.get("facing", ya))
                dy = (yb - ya + 180.0) % 360.0 - 180.0
                return [pa[i] + (pb[i] - pa[i]) * t for i in range(3)], ya + dy * t
        k = rk[-1][1]
        return _pt3(k.get("at") or fs.get("at")), float(k.get("facing", fc0))
    return _pt3(fs.get("at")), fc0


def _subj_ids(subj, figs: dict) -> list[str]:
    if not isinstance(subj, str):
        return []
    if subj.startswith("two:"):
        return [x.strip() for x in subj[4:].split(",") if x.strip() in figs]
    if subj.startswith("face:"):
        return [subj[5:]] if subj[5:] in figs else []
    return [subj] if subj in figs else []


def apply(sb, ck, reset_fn) -> None:  # noqa: C901
    shots = sb.shots
    prev_set = None
    for sid in sorted(shots):
        s = shots[sid]
        figs = s.get("figs") or {}
        acts = s.get("acts") or {}
        raw = s.setdefault("raw", {})
        tags = list(raw.get("tags") or [])
        n = ck.n(sid)

        # 1) Never blend across set changes (40 m cross-map SLERP flies through walls and opens on blank sky).
        if prev_set is not None and s.get("set") != prev_set and not s.get("cut"):
            cam = s.get("cam") or {}
            p0 = (cam.get("shots") or [cam])[0]
            if p0.get("move") != "cut":
                reset_fn(sb, sid)
        prev_set = s.get("set")

        cam = s.get("cam") or {}
        parts = cam.get("shots") or [cam]
        comp = s.setdefault("compose", {})
        see = list(comp.get("see") or [])
        see_ids = [it["id"] for it in see if it.get("id") in figs]

        # Match cam_director.build_cam_keys: explicit starts take precedence, otherwise parts chain at the
        # preceding end (not end+1); an unspecified intermediate end shares the remaining time evenly.
        part_ranges = []
        cur = 0
        for i, p in enumerate(parts):
            pf0 = frame_of(ck, sid, p.get("start", p.get("at", cur)), cur) if ("start" in p or "at" in p) else cur
            if i == len(parts) - 1 and "end" not in p:
                pf1 = n - 1
            elif "end" in p:
                pf1 = frame_of(ck, sid, p["end"], n - 1)
            elif "dur" in p:
                pf1 = pf0 + max(3, round(float(p["dur"]) * 30))
            else:
                pf1 = pf0 + max(6, (n - 1 - pf0) // max(1, len(parts) - i))
            pf0 = max(0, min(n - 2, pf0))
            pf1 = max(pf0 + 1, min(n - 1, pf1))
            part_ranges.append((pf0, pf1))
            cur = pf1
        timed_parts = sorted(zip(part_ranges, parts), key=lambda item: item[0][0])
        parts = [p for _, p in timed_parts]
        part_ranges = []
        for i, ((pf0, pf1), _) in enumerate(timed_parts):
            if i:
                pf0 = part_ranges[-1][1]
                pf1 = max(pf0 + 1, pf1)
            if i == len(timed_parts) - 1:
                pf1 = max(pf0 + 1, n - 1)
            part_ranges.append((pf0, pf1))

        # 2) Featured participants vs pure scenery.
        featured: set[str] = set(see_ids)
        for p in parts:
            featured.update(_subj_ids(p.get("subject"), figs))
        for pr in s.get("props") or []:
            if pr.get("heldBy") in figs:
                featured.add(pr["heldBy"])
        for fid, fs in figs.items():
            if isinstance(fs.get("look"), str) and fs["look"] in figs:
                featured.add(fs["look"])
        for ar in raw.get("arrows") or []:
            if ar.get("hit") in figs:
                featured.add(ar["hit"])

        # 3) Explicit lead: first see figure framed in part 0, else first see figure, else part-0 subject figure.
        p0_ids = _subj_ids(parts[0].get("subject"), figs)
        lead = next((x for x in see_ids if x in p0_ids), None) or (see_ids[0] if see_ids else None) or (p0_ids[0] if p0_ids else None)
        if lead is None and isinstance(parts[0].get("subject"), dict) and figs:
            pt = _pt3(parts[0]["subject"].get("at"))
            lead = min(figs, key=lambda fid: math.dist(pose_at(ck, sid, figs[fid], 0)[0], pt))
        if lead is None and figs:
            lead = next(iter(figs))
        if lead and not any(t.startswith("lead:") for t in tags):
            tags.append(f"lead:{lead}")

        # Scenery with no non-expr act and no subject/see role: keep drawn, exclude from lead/see/edge checks.
        for fid, alist in acts.items():
            if fid in figs and fid not in featured and fid != lead:
                if not any(a.get("kind") != "expr" for a in alist):
                    tags.append(f"ignore:{fid}")
        for fid in figs:
            if fid not in featured and fid != lead and fid not in acts:
                tags.append(f"ignore:{fid}")

        # 4) Featured figures only needed in an earlier internal part: exit tag after their last see window.
        last_part_ids = set(_subj_ids(parts[-1].get("subject"), figs))
        if len(parts) > 1:
            for fid in sorted(featured):
                wins = []
                for it in see:
                    if it.get("id") == fid:
                        r = it.get("f") or [0, "end"]
                        wins.append((frame_of(ck, sid, r[0], 0), frame_of(ck, sid, r[1], n - 1)))
                if not wins and fid in p0_ids and len(parts) > 1:
                    wins = [part_ranges[0]]
                if wins:
                    last_end = max(b for _, b in wins)
                    cut_at = max(b for _, b in wins)
                    # Only when a later part starts after that window and does not name this figure.
                    later = [(a, b, p) for (a, b), p in zip(part_ranges, parts) if a > last_end]
                    if later and all(fid not in _subj_ids(p.get("subject"), figs) for _, _, p in later):
                        tags.append(f"exit:{fid}@{min(n - 1, cut_at + 2)}-end")

        # 5) 9:16 width fit on point subjects: cover overlapping see figures & see points via `span`.
        for (pf0, pf1), p in zip(part_ranges, parts):
            subj = p.get("subject")
            if not (isinstance(subj, dict) and isinstance(subj.get("at"), (list, tuple))):
                continue
            pt = _pt3(subj["at"])
            h = float(subj.get("h", 1.5))
            pmid = (pf0 + pf1) // 2
            pts = [(pt[0], pt[1], pt[2], h)]
            for it in see:
                r = it.get("f") or [0, "end"]
                a = frame_of(ck, sid, r[0], 0)
                b = frame_of(ck, sid, r[1], n - 1)
                if b < pf0 or a > pf1:
                    continue
                ff = max(a, min(b, pmid))
                if it.get("id") in figs:
                    pos, _ = pose_at(ck, sid, figs[it["id"]], ff)
                    fh = float((sb.cast.get(it["id"]) or {}).get("h", 1.8)) * float((sb.cast.get(it["id"]) or {}).get("scale", 1.0))
                    pts.append((pos[0], pos[1], pos[2], fh))
                elif isinstance(it.get("at"), (list, tuple)):
                    q = _pt3(it["at"])
                    pts.append((q[0], q[1], q[2], 0.4))
            xs = [q[0] for q in pts]
            zs = [q[2] for q in pts]
            ylo = min(q[1] for q in pts)
            yhi = max(q[1] + q[3] for q in pts)
            span_x, span_z = max(xs) - min(xs), max(zs) - min(zs)
            # Conservative oblique-azimuth horizontal span; only widen when see targets actually spread out.
            if max(span_x, span_z) > 1.2:
                cx, cz = (min(xs) + max(xs)) * 0.5, (min(zs) + max(zs)) * 0.5
                dx, dz = cx - pt[0], cz - pt[2]
                shift = math.hypot(dx, dz)
                cap = min(1.0, 2.2 / shift) if shift > 1e-6 else 0.0
                ns = dict(subj)
                ns["at"] = [round(pt[0] + dx * cap, 3), round(max(ylo, min(pt[1], (ylo + yhi) * 0.5 - h * 0.5)), 3), round(pt[2] + dz * cap, 3)]
                ns["h"] = round(max(h, yhi - ylo + 0.25), 3)
                ns["span"] = round(math.hypot(span_x, span_z) * 0.78 + max(span_x, span_z) * 0.35 + 1.0, 3)
                p["subject"] = ns

        # 6) Per-act forward-cone clamp at the act's own frame against live walk/key yaw (dot >= cos 55 deg).
        for fid, alist in acts.items():
            fs = figs.get(fid) or {}
            if not fs:
                continue
            for a in alist:
                tgt = a.get("target")
                if a.get("kind") not in AIMED or not (isinstance(tgt, list) and len(tgt) == 3):
                    continue
                af = frame_of(ck, sid, a.get("f", 0), 0)
                pos, yaw = pose_at(ck, sid, fs, af)
                vx, vz = float(tgt[0]) - pos[0], float(tgt[2]) - pos[2]
                dist = math.hypot(vx, vz)
                if dist <= 0.15:
                    continue
                rad = math.radians(yaw)
                dot = (-math.sin(rad) * vx + math.cos(rad) * vz) / dist
                if dot < math.cos(math.radians(55.0)):
                    ideal = _yaw(vx, vz)
                    rel = (ideal - yaw + 180.0) % 360.0 - 180.0
                    ang = math.radians(yaw + max(-55.0, min(55.0, rel)))
                    a["target"] = [round(pos[0] - math.sin(ang) * dist, 3), tgt[1], round(pos[2] + math.cos(ang) * dist, 3)]

        # Dedupe tags preserving order; avoid empty raw dicts on shots that had none.
        seen_t: set[str] = set()
        tags = [t for t in tags if not (t in seen_t or seen_t.add(t))]
        if tags:
            raw["tags"] = tags
        elif not raw:
            s.pop("raw", None)
