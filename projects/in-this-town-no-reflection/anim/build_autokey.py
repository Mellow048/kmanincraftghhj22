#!/usr/bin/env python3
"""Build anim/autokey.json for `in-this-town-no-reflection` (40 shots, 10 clips)."""
from __future__ import annotations

import sys
from pathlib import Path

ANIM = Path(__file__).resolve().parent
if str(ANIM) not in sys.path:
    sys.path.insert(0, str(ANIM))

from _kit import CAST  # noqa: E402
from safecraft import ShotBuilder  # noqa: E402
import shots_a, shots_b, shots_c  # noqa: E402


def main() -> None:
    proj_dir = ANIM.parent
    sb = ShotBuilder(
        "in-this-town",
        cast=CAST,
        default_set="pond-day",
        slug="in-this-town-no-reflection",
    )
    # 40-cue beat-cut short: each narration beat lands on its own setup; the continuous
    # one-take cut budget is declared up front (same convention as the apology/heart films).
    sb.cfg["maxCuts"] = 25
    shots_a.add(sb)
    shots_b.add(sb)
    shots_c.add(sb)
    sb.write(proj_dir)


if __name__ == "__main__":
    main()
