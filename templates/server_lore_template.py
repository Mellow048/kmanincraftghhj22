#!/usr/bin/env python3
"""
Copy-paste runnable template for a `server-lore` SMP story with a wave build & emotional twist.

Key channel rules baked into this template:
  1. Strong curiosity hook in shot 01 with SMP chatHud toast + crouch habit.
  2. Multi-variant build reveal (`base` -> `fort`) animated cleanly via `waves`.
  3. Three-part emotional soundtrack: `up_happy.m4a` -> twist `up_sad.m4a` -> comeback `up_happy.m4a`.

Usage:
  python3 templates/server_lore_template.py <slug>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder, Stage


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
        if with_fort:
            for fx in range(10, 17):
                for fy in range(0, 4):
                    if fx in (10, 16) or fy == 3:
                        st.set(fx, fy, -1, "stone_bricks")
                        fort_cells.append([fx, fy, -1])
        else:
            for fx in range(10, 17):
                for fy in range(0, 4):
                    if fx in (10, 16) or fy == 3:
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


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("server-lore")

    # 01 HOOK: hero never speaks in chat, just drops supplies & builds silently
    sb.add_shot(
        "01",
        subject="hero",
        shot="wide",
        figs={
            "hero": {"at": [-0.5, 0.0, 5.2], "facing": 15, "look": "cam"},
            "owner": {"at": [1.6, 0.0, 5.6], "facing": 25, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 14, "len": 24, "n": 2}, {"kind": "place", "f": 42, "target": [-0.5, 0.2, 6.0]}],
            "owner": [{"kind": "badge", "f": 10, "len": 40, "badge": "?"}],
        },
        raw={
            "chatHud": {"lines": [{"f": 4, "text": "Noa joined the game"}, {"f": 26, "sender": "Owner", "senderColor": "#ffd84d", "text": "what are you building?"}]},
            "items": [{"item": "cobblestone", "from": [-0.5, 1.0, 5.3], "land": [-0.5, 0.1, 6.0], "f": 38, "dur": 10}],
        },
    )

    # 02 BULLY / MISUNDERSTANDING: griefer laughs & punches Hero's build
    sb.add_shot(
        "02",
        subject="two:hero,griefer",
        shot="two_shot",
        figs={
            "hero": {"at": [4.8, 0.0, 5.2], "facing": -25, "look": "griefer"},
            "griefer": {"at": [6.8, 0.0, 5.2], "facing": 35, "look": "hero"},
        },
        acts={
            "griefer": [{"kind": "expr", "f": 8, "expr": "laugh"}, {"kind": "point", "f": 40, "target": [4.8, 1.0, 5.2], "len": 24}],
            "hero": [{"kind": "expr", "f": 12, "expr": "sad"}],
        },
    )

    # 03 SAD REVEAL: quiet gift left for teammates (BGM switches to up_sad.m4a)
    sb.add_shot(
        "03",
        cut=True,
        subject="owner",
        shot="medium",
        figs={
            "owner": {"at": [12.0, 0.0, 5.2], "facing": -15, "look": "friend"},
            "friend": {"at": [13.8, 0.0, 5.2], "facing": 20, "look": "owner"},
        },
        acts={
            "owner": [{"kind": "expr", "f": 14, "expr": "shock"}],
            "friend": [{"kind": "expr", "f": 20, "expr": "nervous"}],
        },
        raw={
            "signs": [{"at": [13.2, 0.0, 2.2], "facing": 0, "text": "FOR THE\nSERVER", "w": 1.8, "h": 0.9, "post": 1.6, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
        },
    )

    # 04 WAVE BUILD REVEAL: walls assemble automatically from main -> fort!
    sb.add_shot(
        "04",
        set_name="fort",
        subject="owner",
        shot="wide",
        figs={
            "owner": {"at": [12.5, 0.0, 5.4], "facing": -145, "look": "hero"},
            "hero": {"at": [14.4, 0.0, 5.4], "facing": 35, "look": "owner"},
        },
        acts={"owner": [{"kind": "point", "f": 10, "target": [13.0, 2.0, -1.0], "len": 36}]},
        raw={"waves": [{"from": "main", "to": "fort", "cells": spots["fort_cells"], "f": 8, "dt": 1.5}]},
    )

    # 05 COMEBACK: Owner invites Hero back (BGM returns to up_happy.m4a)
    sb.add_shot(
        "05",
        set_name="fort",
        subject="two:owner,hero",
        shot="two_shot",
        figs={
            "hero": {"at": [12.0, 0.0, 5.2], "facing": -20, "look": "owner"},
            "owner": {"at": [13.8, 0.0, 5.2], "facing": 20, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 10, "expr": "joy"}],
            "owner": [{"kind": "thumbsUp", "f": 24, "len": 36}],
        },
    )

    # 06 SIGNATURE ENDING: entire squad crouching hello in a row
    sb.add_shot(
        "06",
        set_name="fort",
        subject="two:hero,friend",
        shot="wide",
        figs={
            "hero": {"at": [11.8, 0.0, 5.2], "facing": 0, "look": "cam"},
            "owner": {"at": [12.9, 0.0, 5.2], "facing": 0, "look": "cam"},
            "friend": {"at": [14.0, 0.0, 5.2], "facing": 0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 12, "len": 36, "n": 3}],
            "owner": [{"kind": "crouch", "f": 12, "len": 36, "n": 3}],
            "friend": [{"kind": "crouch", "f": 12, "len": 36, "n": 3}],
        },
        raw={"chatHud": {"lines": [{"f": 10, "sender": "Owner", "senderColor": "#ffd84d", "text": "welcome home <3"}]}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "server-lore-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
