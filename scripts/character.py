#!/usr/bin/env python3
"""character.py — CLI for the unique character builder.

Usage:
    python3 scripts/character.py "Mayor Ash" --role hero
    python3 scripts/character.py "Leo" --role kid
    python3 scripts/character.py --cast "hero=new:Leo:kid" "mom=new:Mara:hero"

Prints the JSON cast config (skin PNG is written to assets/skins/wide + mc-assets/custom/skins/wide).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from prefabs import build_cast, character  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name", nargs="?")
    ap.add_argument("--role", default="hero")
    ap.add_argument("--seed", default=None)
    ap.add_argument("--cast", nargs="*", help="id=new:Name:role pairs")
    a = ap.parse_args()
    if a.cast:
        spec = {}
        for pair in a.cast:
            k, _, v = pair.partition("=")
            if not k or not v:
                raise SystemExit(f"bad --cast pair '{pair}' (expected id=new:Name:role)")
            spec[k] = v
        print(json.dumps(build_cast(spec), indent=2))
        return 0
    if not a.name:
        ap.error("give a name or --cast ...")
    print(json.dumps(character(a.name, role=a.role, seed=a.seed), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
