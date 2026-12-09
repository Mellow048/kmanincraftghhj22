#!/usr/bin/env python3
"""Fast pre-CI actor-vs-voxel solid overlap check on `anim/autokey.json` `figs` (`at`, `keys`, `walk.via`).

Mirrors `mc-stage`'s per-shot cast `INSIDE_BLOCK` check closely enough to catch center-in-solid and body-grazing
placements locally without Node / mc-assets. Sunken actors (`y < -0.3`) in dug powder/totem pits are skipped by
default (they stand in carved air cells over y=-2 stone); pass `--strict-y` to check them too.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PASS = (
    "_leaves", "lantern", "trapdoor", "_carpet", "torch", "_button", "_pressure_plate", "poppy", "dandelion",
    "sapling", "short_grass", "tall_grass", "fern", "_pane", "glass", "powder_snow", "ladder", "vine", "_sign",
    "_banner", "wheat", "carrots", "potatoes", "water", "lava", "air",
)


def solid_h(state: str) -> float:
    b = state.split("[")[0]
    if any(s in b for s in PASS):
        return 0.0
    if b == "snow":
        return 0.0 if "[" not in state else 0.0
    if b.startswith("snow[layers="):
        n = int(state.split("layers=")[1].split("]")[0])
        return n / 8.0 if n > 2 else 0.0
    if "_slab" in b:
        return 0.5 if "type=bottom" in state else (0.0 if "type=top" in state else 1.0)
    if "_stairs" in b:
        return 0.5 if "half=bottom" in state else 0.0
    if "_door" in b:
        return 1.0 if "open=false" in state or "[" not in state else 0.0
    if b == "campfire":
        return 0.4
    return 1.0


def samples(fs: dict) -> list[list[float]]:
    out: list[list[float]] = []
    if isinstance(fs.get("at"), list):
        out.append(fs["at"])
    if isinstance(fs.get("keys"), list):
        ks = [k["at"] for k in fs["keys"] if isinstance(k.get("at"), list)]
        out.extend(ks)
        for a, b in zip(ks, ks[1:]):
            for t in (0.25, 0.5, 0.75):
                out.append([a[i] + (b[i] - a[i]) * t for i in range(3)])
    via = (fs.get("walk") or {}).get("via") or []
    out.extend(via)
    for a, b in zip(via, via[1:]):
        for t in (0.25, 0.5, 0.75):
            out.append([a[i] + (b[i] - a[i]) * t for i in range(3)])
    return out


def check(slug: str, *, radius_scale: float = 1.0, strict_y: bool = False) -> list[tuple]:
    proj = ROOT / "projects" / slug
    auto = json.loads((proj / "anim/autokey.json").read_text(encoding="utf-8"))
    cast = auto.get("cast") or {}
    grids: dict[str, dict[tuple[int, int, int], str]] = {}
    for v in (proj / "sets").glob("*.voxel.json"):
        d = json.loads(v.read_text(encoding="utf-8"))
        grids[d["id"]] = {
            tuple(op["at"]): d["palette"][op["block"]] for op in d["ops"] if op.get("op") == "block"
        }
    hits: list[tuple] = []
    seen: set[tuple] = set()
    for sid, s in sorted((auto.get("shots") or {}).items()):
        g = grids.get(s.get("set") or "")
        if not g:
            continue
        for fid, fs in (s.get("figs") or {}).items():
            c = cast.get(fid) or {}
            mob = c.get("mob", "player")
            sc = float(c.get("scale", 1.0))
            base_r = 0.60 if mob in ("iron_golem", "ravager") else (0.20 if mob in ("vex", "chicken") else 0.28)
            r = base_r * max(0.85, sc) * radius_scale
            hh = float(c.get("h", 1.8)) * sc * (0.5 if c.get("baby") and mob != "player" else 1.0)
            for at in samples(fs):
                x, y, z = at
                if y < -0.3 and not strict_y:
                    continue
                for bx in range(math.floor(x - r), math.floor(x + r) + 1):
                    for bz in range(math.floor(z - r), math.floor(z + r) + 1):
                        cx, cz = min(max(x, bx), bx + 1), min(max(z, bz), bz + 1)
                        center_in = (bx <= x < bx + 1 and bz <= z < bz + 1)
                        if not center_in and math.hypot(x - cx, z - cz) >= r:
                            continue
                        for by in range(math.floor(y), math.floor(y + hh) + 1):
                            st = g.get((bx, by, bz))
                            if not st:
                                continue
                            sh = solid_h(st)
                            if by + sh > y + 0.08 and by < y + hh - 0.05:
                                key = (sid, fid, (bx, by, bz))
                                if key not in seen:
                                    seen.add(key)
                                    hits.append((sid, s.get("set"), fid, [round(v, 2) for v in at], (bx, by, bz), st, center_in))
    return hits


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="+")
    ap.add_argument("--radius-scale", type=float, default=1.0)
    ap.add_argument("--strict-y", action="store_true")
    args = ap.parse_args()
    bad = 0
    for slug in args.slugs:
        hits = check(slug, radius_scale=args.radius_scale, strict_y=args.strict_y)
        center = [h for h in hits if h[6]]
        print(f"{slug}: {len(center)} center-in-solid, {len(hits) - len(center)} radius-graze")
        for h in hits:
            print("  ", "CENTER" if h[6] else "graze ", h[:6])
        bad += len(center)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
