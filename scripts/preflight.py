#!/usr/bin/env python3
"""
preflight.py — everything that can be checked before spending a CI render.

The 2026-12-05 rebuild lost six dispatches to faults that need nothing but the
project folder to find (empty camera arrays, undefined palette keys, camera marks
inside blocks, a stale anchor book, word anchors on words no one says). Each one
was diagnosed from an Actions annotation after a queue, because `mc-stage` needs
the extracted Minecraft manifest and the sandbox has none.

This runs, in order, and stops at the first class of failure:

  1. sets      scripts/check_sets.py      - schema shape, palette keys, camera marks, prop shape
  2. anchors   scripts/check_anchors.py   - anchor book covers the sets + every @word is spoken in its shot
  3. staging   scripts/mcshort/prestage.py - the camera solve runs for every shot

Usage:  python3 scripts/preflight.py [project ...]
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable


def run(label: str, cmd: list[str]) -> int:
    print(f"\n=== {label}")
    r = subprocess.run(cmd, cwd=ROOT)
    return r.returncode


def main(argv: list[str]) -> int:
    projects = argv[1:]
    if not projects:
        projects = sorted(p.name for p in (ROOT / "projects").iterdir()
                          if p.is_dir() and (p / "sets" / "anchors.json").is_file())
    args = projects or []
    failed = []
    if run("sets", [PY, "scripts/check_sets.py", *args]):
        failed.append("sets")
    if run("anchors", [PY, "scripts/check_anchors.py", *args]):
        failed.append("anchors")
    for proj in projects:
        if run(f"staging  {proj}", [PY, "scripts/mcshort/prestage.py", proj]):
            failed.append(f"staging:{proj}")
    print("\n" + ("FAILED: " + ", ".join(failed) if failed else "preflight clean"))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
