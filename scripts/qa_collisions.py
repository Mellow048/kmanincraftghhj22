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


NON_SOLID = (
    "poppy", "dandelion", "sapling", "short_grass", "tall_grass", "fern", "wheat", "carrots", "potatoes",
    "water", "lava", "air", "torch", "_button", "vine", "ladder", "_sign",
)
FULL_CUBE_EXTRA = ("powder_snow", "glass", "_leaves", "snow_block", "furnace")
PARTIAL_MODEL = ("_slab", "_stairs", "snow[layers=", "trapdoor", "_carpet", "lantern", "chest", "campfire", "_fence", "_wall", "_pane", "bell")


def body_shape(state: str | None) -> str | None:
    """Approximate mc.ts shapeAt: 'cube' | 'model' | None (air/cross/fluid)."""
    if not state:
        return None
    b = state.split("[")[0]
    if any(s in b for s in NON_SOLID):
        return None
    if "_door" in b:
        return "model" if ("open=false" in state or "[" not in state) else None
    if "_slab" in b:
        return "cube" if "type=double" in state else "model"
    if any(s in state for s in PARTIAL_MODEL) or any(s in b for s in PARTIAL_MODEL):
        return "model"
    if any(s in b for s in FULL_CUBE_EXTRA):
        return "cube"
    return "cube"


def check_pos0(slug: str) -> list[tuple]:
    """Exact port of src/director/validate/minecraft.ts checkBody on each shot's staged pos0 (walk.via[0] else at)."""
    heights = json.loads((ROOT / "src/director/config/minecraft.json").read_text(encoding="utf-8"))["heights"]
    proj = ROOT / "projects" / slug
    auto = json.loads((proj / "anim/autokey.json").read_text(encoding="utf-8"))
    cast = auto.get("cast") or {}
    grids: dict[str, dict[tuple[int, int, int], str]] = {}
    for v in (proj / "sets").glob("*.voxel.json"):
        d = json.loads(v.read_text(encoding="utf-8"))
        grids[d["id"]] = {tuple(op["at"]): d["palette"][op["block"]] for op in d["ops"] if op.get("op") == "block"}
    issues: list[tuple] = []
    shots = auto.get("shots") or {}
    shots = list(shots.values()) if isinstance(shots, list) else list(shots.items())
    for key, s in shots:
        sid = s.get("id") or key
        g = grids.get(s.get("set") or "")
        if g is None:
            continue
        for fid, fs in (s.get("figs") or {}).items():
            at = fs["walk"]["via"][0] if fs.get("walk") else fs.get("at")
            if not isinstance(at, (list, tuple)) or len(at) != 3:
                issues.append((sid, fid, "NO_POS0", at))
                continue
            c = cast.get(fid) or {}
            mob = c.get("mob") or "player"
            h = heights.get(mob, heights["default"]) * (0.5 if c.get("baby") else 1.0)
            x, y, z = (float(v) for v in at)
            bx, bz = math.floor(x), math.floor(z)
            on_top = abs(y - round(y)) < 0.02
            foot_y = round(y) if on_top else math.floor(y)
            if on_top:
                sup = body_shape(g.get((bx, foot_y - 1, bz))) in ("cube", "model", "multipart")
                sup_cell = (bx, foot_y - 1, bz)
            else:
                sup = body_shape(g.get((bx, foot_y, bz))) == "model"
                sup_cell = (bx, foot_y, bz)
            if not sup:
                issues.append((sid, fid, "FLOATING", at, sup_cell, g.get(sup_cell)))
            yy = foot_y if on_top else foot_y + 1
            while yy < y + h - 0.02:
                st = g.get((bx, yy, bz))
                if body_shape(st) in ("cube", "model", "multipart"):
                    issues.append((sid, fid, "INSIDE", at, (bx, yy, bz), st))
                    break
                yy += 1
    return issues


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
        p0 = check_pos0(slug)
        hits = check(slug, radius_scale=args.radius_scale, strict_y=args.strict_y)
        center = [h for h in hits if h[6]]
        print(f"{slug}: {len(p0)} pos0(gate) errors | {len(center)} center-in-solid, {len(hits) - len(center)} radius-graze")
        for p in p0:
            print("   POS0 ", p)
        for h in hits:
            print("  ", "CENTER" if h[6] else "graze ", h[:6])
        bad += len(center) + len(p0)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
