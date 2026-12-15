#!/usr/bin/env python3
"""Voxel sets builder for `the-server-where-nobody-heard-me` (edit coordinates & props freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage
from prefabs import *  # noqa: F403


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    st, spots = build_smp_spawn_plaza()
    Stage.write_variant(sets_dir, "spawn", st.build_voxel("spawn"), backdrop_seed=77)
    Stage.write_anchors(
        sets_dir,
        "spawn",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["spawn_center"], "owner": spots["cabin_front"]},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
