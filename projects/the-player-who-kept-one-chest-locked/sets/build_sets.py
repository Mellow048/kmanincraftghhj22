#!/usr/bin/env python3
"""Voxel sets builder for `the-player-who-kept-one-chest-locked`."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage
from prefabs import *  # noqa: F403

# the locked chest sits on a stone plinth in the middle of the plaza, clear of the walking lane
CHEST = (2, 3)
PLINTH = (1, 4)


def plaza(sky: str) -> tuple[Stage, dict]:
    st, spots = build_smp_spawn_plaza(sky=sky)
    # the chest is a raw.chests entry rendered at y=0 — no world block needed, and any block here
    # would sit in the actors' walking lane (INSIDE_BLOCK).
    # low plaza wall fragments so the mobs have something to pour through at the gate
    st.fill(-6, 0, 12, -5, 2, 14, "cobblestone")
    st.fill(7, 0, 12, 8, 2, 14, "cobblestone")
    st.fill(-5, 2, 13, 7, 2, 14, "cobblestone")
    return st, spots


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"
    spots_map = {}
    variants = {"plaza-day": ("day", 91), "plaza-dusk": ("sunset", 94),
                "plaza-night": ("night", 92), "plaza-dawn": ("sunset", 93)}
    for set_id, (sky, seed) in variants.items():
        st, spots = plaza(sky)
        Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
        spots_map = spots
    shot_sets = {
        "01": "plaza-day", "02": "plaza-day", "03": "plaza-day", "04": "plaza-day", "05": "plaza-day",
        "06": "plaza-dusk", "07": "plaza-dusk", "08": "plaza-dusk",
        "09": "plaza-night", "10": "plaza-night", "11": "plaza-night", "12": "plaza-night",
        "13": "plaza-night",
        "14": "plaza-dawn", "15": "plaza-dawn", "16": "plaza-dawn", "17": "plaza-dawn",
        "18": "plaza-dawn", "19": "plaza-dawn", "20": "plaza-dawn", "21": "plaza-dawn", "22": "plaza-dawn",
    }
    Stage.write_anchors(
        sets_dir,
        "plaza-day",
        list(shot_sets),
        {
            "hero": spots_map["spawn_center"],
            "chest": [CHEST[0], 1.0, CHEST[1]],
            "gate": [0.0, 0.0, 13.0],
            "friend": [3.4, 0.0, 4.2],
            "crowd": [-3.0, 0.0, 5.0],
        },
        shot_sets=shot_sets,
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots_map, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets(PROJ)
