#!/usr/bin/env python3
"""Prepare LOCAL-ONLY staged geometry for fast mcshort/gate iteration.

Prefer exact world.json files from an Actions stills artifact (mc-stage knows all block models).
With --approximate, make missing worlds from expanded VoxelSet block ops and simplified model boxes;
this is useful for quick diagnosis but is NOT a replacement for mc-stage, visual review, or the CI gate.

Usage:
    python scripts/dev_fast_world.py <slug> --approximate  # only if exact staged sets are unavailable
    python scripts/dev_fast_world.py <slug>               # refresh shot cast in existing exact base worlds
    FAST=1 python scripts/mcshort/build.py <slug> --base short --no-gate
    python scripts/mccheck/mcq.py gate <slug>/short -v

All output lives in gitignored public/mc-preview. The script never overwrites a base world.
Run it after editing autokey figure placements, or FAST would reuse stale staged-cast metadata.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from mcshort import autokey, core  # noqa: E402


def part(fr, to):
    return {"from": fr, "to": to}


def block_model(state: str) -> dict:
    """Small conservative approximation; exact boxes come from the Minecraft assets on CI."""
    bid = state.split("[")[0].replace("minecraft:", "")
    props = dict(re.findall(r"([a-z_]+)=([a-z0-9_]+)", state))
    shape, layer, elements = "cube", "opaque", []
    if bid in ("water", "lava"):
        shape, layer = "fluid", "translucent"
    elif bid in ("poppy", "dandelion", "short_grass", "tall_grass", "fern"):
        shape, layer = "cross", "cutout"
    elif bid in ("glass", "ice"):
        layer = "translucent"
    elif bid.endswith("_leaves"):
        layer = "cutout"
    elif bid in ("snow", "flower_pot", "potted_poppy", "lantern", "dirt_path", "campfire") or any(
        x in bid for x in ("_slab", "_stairs", "_door", "_trapdoor")
    ):
        shape, layer = "model", "cutout"
        if bid == "snow":
            elements = [part([0, 0, 0], [16, min(16, int(props.get("layers", "1")) * 2), 16])]
        elif bid == "lantern":
            elements = [part([5, 0, 5], [11, 1, 11]), part([4, 1, 4], [12, 8, 12]),
                        part([5, 8, 5], [11, 10, 11]), part([7, 10, 7], [9, 15, 9])]
        elif bid in ("flower_pot", "potted_poppy"):
            elements = [part([5, 0, 5], [11, 6, 11])]
        elif bid == "dirt_path":
            elements = [part([0, 0, 0], [16, 15, 16])]
        elif bid == "campfire":
            elements = [part([0, 0, 0], [16, 7, 16])]
        elif bid.endswith("_slab"):
            typ = props.get("type", "bottom")
            elements = [part([0, 8 if typ == "top" else 0, 0], [16, 8 if typ == "bottom" else 16, 16])]
        elif bid.endswith("_stairs"):
            elements = [part([0, 0, 0], [16, 8, 16]), part([0, 8, 0], [16, 16, 8])]
        elif bid.endswith("_trapdoor"):
            elements = [part([0, 0, 13], [16, 16, 16])] if props.get("open") == "true" else [part([0, 0, 0], [16, 3, 16])]
        else:  # door
            elements = [part([0, 0, 0], [16, 16, 3])]
    ans = {"id": bid, "shape": shape, "layer": layer}
    if elements:
        ans["elements"] = elements
    return ans


def approximate_world(src: Path) -> dict:
    v = json.loads(src.read_text(encoding="utf-8"))
    palette = v.get("palette") or {}
    cells = {}
    for op in v.get("ops") or []:
        # Reject unsupported operators instead of silently manufacturing an empty/misleading world.
        if op.get("op") != "block" or not isinstance(op.get("at"), list):
            raise ValueError(f"{src}: unsupported op {op.get('op')!r}; use a real mc-stage world")
        state = palette.get(op.get("block"), op.get("block"))
        if not state:
            continue
        pt = tuple(int(x) for x in op["at"])
        if state.split("[")[0].replace("minecraft:", "") in ("air", "cave_air", "void_air"):
            cells.pop(pt, None)
        else:
            cells[pt] = state
    if not cells:
        raise ValueError(f"{src}: no blocks")
    by_state = defaultdict(list)
    for p, state in cells.items():
        by_state[state].extend(p)
    lo = [min(p[i] for p in cells) for i in range(3)]
    hi = [max(p[i] for p in cells) + 1 for i in range(3)]
    heights = json.loads((ROOT / "src/director/config/minecraft.json").read_text(encoding="utf-8"))["heights"]
    return {"id": v["id"], "__approximate": "local only; use real mc-stage for final QA", "bounds": {"min": lo, "max": hi},
            "blocks": [{**block_model(state), "positions": positions} for state, positions in by_state.items()],
            "mobs": v.get("mobs") or [], "characters": v.get("characters") or [], "props": v.get("props") or [],
            "cameras": v.get("cameras") or [], "heights": heights}


def prepare(slug: str, approximate: bool = False) -> None:
    core.init(slug, "short")
    autokey.load()
    sets = {}
    for src in sorted(core.SETS.glob("*.voxel.json")):
        ident = json.loads(src.read_text(encoding="utf-8"))["id"]
        dest = core.STAGE / ident
        world = dest / "world.json"
        if not world.exists():
            if not approximate:
                raise FileNotFoundError(f"{world}: obtain exact staging artifact, or explicitly use --approximate")
            dest.mkdir(parents=True, exist_ok=True)
            world.write_text(json.dumps(approximate_world(src), separators=(",", ":")), encoding="utf-8")
        backdrop = core.SETS / f"{ident}.backdrop.json"
        if backdrop.is_file() and not (dest / "backdrop.json").exists():
            shutil.copyfile(backdrop, dest / "backdrop.json")
        sets[ident] = json.loads(world.read_text(encoding="utf-8"))
    for sid, shot in autokey.SPEC["shots"].items():
        base = shot.get("set") or core.set_for(sid) or core.A.get("defaultSet")
        if base not in sets:
            raise ValueError(f"shot {sid}: unknown base set {base!r}")
        _, _, mobs = autokey._figs(sid, shot, base=base)
        ident = f"{autokey.SPEC.get('prefix', 'a')}{sid}"
        dest = core.STAGE / ident
        dest.mkdir(parents=True, exist_ok=True)
        world = dict(sets[base])
        world["id"] = ident
        world["mobs"] = list(world.get("mobs") or []) + mobs
        (dest / "world.json").write_text(json.dumps(world, separators=(",", ":")), encoding="utf-8")
        backdrop = core.STAGE / base / "backdrop.json"
        if backdrop.exists():
            shutil.copyfile(backdrop, dest / "backdrop.json")
        else:
            (dest / "backdrop.json").unlink(missing_ok=True)
    approx = [k for k, w in sets.items() if w.get("__approximate")]
    print(f"{slug}: prepared {len(sets)} base sets and {len(autokey.SPEC['shots'])} cast copies; "
          f"approximate sets: {', '.join(approx) if approx else 'none (using staged base worlds)'}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("slug")
    ap.add_argument("--approximate", action="store_true", help="synthesize only missing worlds; NOT final QA")
    args = ap.parse_args()
    prepare(args.slug, args.approximate)


if __name__ == "__main__":
    main()
