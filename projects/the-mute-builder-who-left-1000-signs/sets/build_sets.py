#!/usr/bin/env python3
"""Voxel sets builder for `the-mute-builder-who-left-1000-signs` (edit coordinates & props freely!)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    def make_town(with_fort: bool = False) -> tuple[Stage, dict]:
        st = Stage(sky="day", fog_near=26, fog_far=92)
        st.set_ground(x0=-24, x1=44, path_z=(4, 7), path_block="cobblestone")
        st.add_trees([-18, -12, 18, 28], z=-9, h=5)
        h1 = st.add_house(-4, z0=-3, w=6, d=5, wall="oak_planks", roof="bricks", door=True)
        st.add_lamp(-8, 2, lit=True)
        st.add_lamp(6, 2, lit=True)

        fort_cells = []
        for fx in range(10, 17):
            for fy in range(0, 4):
                if fx in (10, 16) or fy == 3:
                    if with_fort:
                        st.set(fx, fy, -1, "stone_bricks")
                    fort_cells.append([fx, fy, -1])

        spots = {
            "h1_front": h1["front"],
            "square": [13.0, 0.0, 5.2],
            "fort_cells": fort_cells,
        }
        return st, spots

    st_base, spots = make_town(with_fort=False)
    Stage.write_variant(sets_dir, "main", st_base.build_voxel("main"), backdrop_seed=77)

    st_fort, _ = make_town(with_fort=True)
    Stage.write_variant(sets_dir, "fort", st_fort.build_voxel("fort"), backdrop_seed=77)

    Stage.write_anchors(
        sets_dir,
        "main",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["h1_front"], "owner": spots["square"]},
        shot_sets={"04": "fort", "05": "fort", "06": "fort"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
