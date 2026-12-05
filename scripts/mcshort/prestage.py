#!/usr/bin/env python3
"""
prestage.py — run the staging math locally, so a KeyError costs a second instead of a CI round.

The sandbox cannot stage (it has no Minecraft manifest), but everything before `mc-stage` is pure Python: the
autokey spec, the camera solver, the anchor lookups, the frame fit. Four render dispatches in the 2026-12-05
rebuild died on faults this would have caught:

  * `subject: "detail:gate"` -> KeyError "no anchor spot 'detail:gate'"   (cam_director asked the spots table)
  * a set with an empty camera array                                     (check_sets.py now)
  * palette keys an op used but nobody defined                           (check_sets.py now)
  * a storyboard row with no staging                                     (autokey reports it)

Usage:  python3 scripts/mcshort/prestage.py <slug>     (exits 1 on the first fault, with its shot and traceback)
"""
from __future__ import annotations

import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))


def main(argv: list[str]) -> int:
    slug = argv[1] if len(argv) > 1 else ""
    if not slug:
        print("usage: prestage.py <slug>")
        return 2
    from mcshort import autokey, core  # noqa: PLC0415

    core.init(slug)
    autokey.load()
    shots = sorted(autokey.SPEC.get("shots") or {})
    staged = sorted(core.SHOTS)
    print(f"{slug}: {len(staged)} timed shots, {len(shots)} staged")
    missing = [s for s in staged if s not in shots]
    if missing:
        print(f"  ! no staging for {missing} (these render as an empty set: the rejected film's fault)")
    extra = [s for s in shots if s not in staged]
    if extra:
        print(f"  ! staging for shots that do not exist: {extra}")
    fails = 0
    for sid in shots:
        try:
            autokey.auto(sid, prefix="chk")
        except KeyError as e:
            fails += 1
            print(f"  ! {sid}: KeyError {e}")
        except Exception as e:                       # a set that cannot be staged stops the walk; report it and go on
            if "manifest not found" in str(e):
                print(f"  (stopped at {sid}: staging needs the Minecraft manifest, which only CI has)")
                break
            fails += 1
            print(f"  ! {sid}: {type(e).__name__}: {e}")
            traceback.print_exc(limit=2)
    print("OK" if not fails and not missing else f"{fails} fault(s), {len(missing)} unstaged")
    return 1 if fails or missing else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
