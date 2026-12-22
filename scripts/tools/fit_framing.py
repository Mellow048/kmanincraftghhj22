"""Offline framing fitter: nudges each shot's camera keys so no figure leaves the Shorts safe zone.

Usage:
  python3 scripts/tools/fit_framing.py <slug> [shot ids...] [--apply]

Reads the staged direction.json (camera + mob keys) and the project's autokey.json (cast heights),
scores each shot with the same fig_box() the build uses, then searches per-shot camera tweaks:
a shared dolly toward/away from the subject, a small pan, and an fov widen. Prints the before/after
sample counts and, with --apply, writes the new camera keys back into direction.json.
"""
import json
import math
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import mcshort.core as core  # noqa: E402

ZONE = core.ZONE
STEP = 4


def load(slug):
    core.init(slug, "short")
    out = ROOT / "public" / "mc-preview" / slug / "short"
    d = json.loads((out / "direction.json").read_text(encoding="utf-8"))
    spec = json.loads((ROOT / "projects" / slug / "anim" / "autokey.json").read_text(encoding="utf-8"))
    heights = {fid: float(c.get("h", 1.8)) for fid, c in (spec.get("cast") or {}).items()}
    return out, d, heights


def shot_len(d, sid):
    return core.N(sid)


def score(cam, mobs, heights, n):
    bad = 0
    for mid, keys in mobs.items():
        h = heights.get(mid, 1.8)
        for f in list(range(0, n, STEP)) + [n - 1]:
            bx = core.fig_box(cam, keys, f, h)
            if bx is None or bx == "hidden":
                continue
            if bx[0] < ZONE[0] or bx[1] > ZONE[1] or bx[2] < ZONE[2] or bx[3] > ZONE[3]:
                bad += 1
    return bad


def transform(cam, dz, dx, dy, look_dx, look_dy, fov_k):
    """dolly along the shot's own forward axis, then pan the target, then scale fov"""
    out = []
    for k in cam:
        pos = list(k["pos"])
        look = list(k["look"])
        fw = [l - p for l, p in zip(look, pos)]
        ln = math.sqrt(sum(v * v for v in fw)) or 1e-9
        fw = [v / ln for v in fw]
        np_ = [p + f * dz for p, f in zip(pos, fw)]
        np_[0] += dx
        np_[1] += dy
        nl = [l + f * dz for l, f in zip(look, fw)]
        nl = [nl[0] + look_dx, nl[1] + look_dy, nl[2]]
        nk = dict(k)
        nk["pos"] = [round(v, 3) for v in np_]
        nk["look"] = [round(v, 3) for v in nl]
        nk["fov"] = round(min(90.0, max(20.0, k["fov"] * fov_k)), 1)
        out.append(nk)
    return out


MIN_FIG = 0.30      # a lead figure must still span at least this much of the frame height


def size_of(cam, keys, heights, mid, n):
    """smallest on-screen height of a figure across the shot (0 when never visible)"""
    h = heights.get(mid, 1.8)
    lo = 9.0
    for f in range(0, n, STEP):
        bx = core.fig_box(cam, keys, f, h)
        if bx is None or bx == "hidden":
            continue
        lo = min(lo, bx[3] - bx[2])
    return 0.0 if lo > 8.0 else lo


def cost(g):
    dz, dx, dy, lx, ly, fk = g
    return abs(dz) * 1.0 + abs(dx) * 1.6 + abs(dy) * 3.0 + (abs(lx) + abs(ly)) * 1.2 + max(0.0, fk - 1.0) * 60.0


def fit(cam, mobs, heights, n, debug=False):
    """smallest-weighted camera change that puts every figure in the safe zone without shrinking the lead away"""
    s0 = score(cam, mobs, heights, n)
    base = (s0, cam, (0, 0, 0, 0, 0, 1.0))
    if s0 == 0:
        return base
    lead = next(iter(mobs))
    lead_size = size_of(cam, mobs[lead], heights, lead, n)
    floor = min(MIN_FIG, lead_size * 0.92)      # never lose more than 8% of the figure's size
    if debug:
        print(f"   [dbg] lead={lead} lead_size={lead_size:.3f} floor={floor:.3f}")
    grid = []
    for dz in (0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, -0.5, -1.0, -1.5):
        for dx in (0, 0.3, 0.6, 1.0, 1.5, 2.0, 2.5, -0.3, -0.6, -1.0, -1.5, -2.0, -2.5):
            for dy in (0, 0.15, 0.3, -0.15, -0.3):
                for lx in (0, 0.3, 0.6, 1.0, 1.4, -0.3, -0.6, -1.0, -1.4):
                    for ly in (0, 0.25, 0.5, -0.25, -0.5):
                        for fk in (1.0, 1.04, 1.08, 1.14, 1.22):
                            grid.append((dz, dx, dy, lx, ly, fk))
    grid.sort(key=cost)
    best = base
    tried = rejected = 0
    for g in grid:
        c = transform(cam, *g)
        s = score(c, mobs, heights, n)
        tried += 1
        if s >= best[0]:
            continue
        if size_of(c, mobs[lead], heights, lead, n) < floor:
            rejected += 1
            if debug:
                print(f"   [dbg] better s={s} but shrunk by {g}")
            continue
        best = (s, c, g)
        if s == 0:
            break
    if debug:
        print(f"   [dbg] tried={tried} size_rejected={rejected} best={best[0]}")
    return best


def main():
    slug = sys.argv[1]
    av = sys.argv[2:]
    apply = "--apply" in av
    debug = "--debug" in av
    only = [a for a in av if not a.startswith("--")]
    out, d, heights = load(slug)
    shots = d["shots"]
    sids = only or [s for s in core.ORDER if s in shots and shots[s].get("cam")]
    total0 = total1 = 0
    changed = []
    for sid in sids:
        sh = shots[sid]
        cam = sh.get("cam")
        mobs = {**sh.get("cast", {}), **sh.get("mobs", {})}
        if not cam or not mobs:
            continue
        n = core.N(sid)
        s0 = score(cam, mobs, heights, n)
        if not s0:
            continue
        s1, ncam, g = fit(cam, mobs, heights, n)
        total0 += s0
        total1 += s1
        print(f"{sid}: {s0} -> {s1}   dolly {g[0]:+.1f} side {g[1]:+.1f} rise {g[2]:+.2f} "
              f"pan {g[3]:+.1f}/{g[4]:+.1f} fov x{g[5]:.2f}")
        if apply and s1 < s0:
            sh["cam"] = ncam
            changed.append(sid)
    print(f"total: {total0} -> {total1}")
    if apply and changed:
        (out / "direction.json").write_text(json.dumps(d, indent=1), encoding="utf-8")
        print("applied to direction.json:", " ".join(changed))


if __name__ == "__main__":
    main()
