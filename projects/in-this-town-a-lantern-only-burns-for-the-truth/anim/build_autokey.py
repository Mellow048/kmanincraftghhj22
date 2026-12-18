#!/usr/bin/env python3
"""Shot choreography for `in-this-town-a-lantern-only-burns-for-the-truth`."""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent
ROOT = PROJ.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import build_cast  # noqa: E402
import shots_a  # noqa: E402
import shots_b  # noqa: E402

SLUG = PROJ.name


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "itt_hero",
        "mira": "itt_girl",
        "dad": "itt_dad",
        "elder": "villager_librarian",
        "nb1": "villager_butcher",
        "nb2": "villager_cleric",
        "nbm": "server_friend_a",
        "nb3": "server_friend_c",
        "nb4": "villager_farmer",
        "nb5": "villager_desert",
        "nb6": "villager_taiga",
        "nb7": "villager_savanna",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)
    shots_a.add(sb)
    shots_b.add(sb)
    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
