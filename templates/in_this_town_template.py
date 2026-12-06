#!/usr/bin/env python3
"""
Copy-paste runnable template for an `in-this-town` weird-rule & emotional-twist short.

Key channel rules baked into this template:
  1. Start with a weird supernatural town rule on Frame 0 ("In this town, ...").
  2. Use continuous gliding along open +Z (maxCuts=1, reserved for deep void plunge).
  3. Emotional confession section switches to `in_this_town_sad.m4a` with `"loop": false`.
  4. Never use cracked floor `cracks` (`box`) -> use `ShotBuilder.floor_crack(...)`.

Usage:
  python3 templates/in_this_town_template.py <slug>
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

    def make_stage(pit_open: bool = False) -> tuple[Stage, dict]:
        st = Stage(sky="night", fog_near=24, fog_far=86)
        st.set_ground(x0=-32, x1=108, path_z=(4, 7), path_block="stone_bricks")
        st.add_trees([-26, -18, 20, 36, 48], z=-9, h=5)
        h1 = st.add_house(-6, z0=-3, w=6, d=5, wall="bricks", roof="spruce_planks", door="open")
        p1 = st.add_porch(8, z0=0, w=5, wall="spruce_planks")
        c1 = st.add_clock_tower(24, z0=-3, h=11)
        st.add_lamp(-10, 2, lit=True)
        st.add_lamp(4, 2, lit=True)
        st.add_lamp(20, 2, lit=True)
        pit = st.add_pit(25, z0=4, w=3, d=3, depth=4, is_open=pit_open)
        vc = st.add_void_chamber(cx=94, w=24, with_bench=True)
        return st, {
            "h1_front": h1["front"],
            "h1_door": h1["door_at"],
            "porch_seat": p1["seat"],
            "square": c1["square"],
            "clock_at": c1["clock_at"],
            "pit_cells": pit["cells"],
            "pit_rim": pit["west_rim"],
            "pit_bot": pit["bottom"],
            "void_center": vc["center"],
            "void_left": vc["left_seat"],
            "void_right": vc["right_seat"],
        }

    st_main, spots = make_stage(pit_open=False)
    Stage.write_variant(sets_dir, "main", st_main.build_voxel("main"), backdrop_seed=41)

    st_open, _ = make_stage(pit_open=True)
    Stage.write_variant(sets_dir, "open", st_open.build_voxel("open"), backdrop_seed=41)

    Stage.write_anchors(
        sets_dir,
        "main",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["h1_front"], "girl": spots["porch_seat"], "square": spots["square"]},
        shot_sets={"04": "open"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town")

    # 01 HOOK: weird rule + bright glowing flames on street (loop anchor, 1.9m pair span for portrait)
    sb.add_shot(
        "01",
        subject="two:hero,girl",
        shot="wide",
        figs={
            "hero": {"at": [-1.0, 0.0, 5.2], "facing": -12, "look": "cam"},
            "girl": {"at": [0.9, 0.0, 5.4], "facing": 25, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 40}, {"kind": "expr", "f": 4, "expr": "nervous"}],
            "girl": [{"kind": "wave", "f": 10, "len": 28}],
        },
        raw={
            "doors": [{"at": spots["h1_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}],
            "soulFlames": [
                {"actor": "hero", "color": "#ffd24d", "glow": [[0, 1.0]], "light": True},
                {"actor": "girl", "color": "#ff7ab8", "glow": [[0, 1.0]], "light": True},
            ],
            "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ffd24d", "glow": [[0, 0.65]]}],
        },
    )

    # 02 PORCH MEMORY: characters sit together on bench -> low chest offsets automatic
    sb.add_shot(
        "02",
        subject="two:hero,girl",
        shot="two_shot",
        figs={
            "hero": {"at": [9.6, 0.0, 3.3], "facing": -12, "look": "girl"},
            "girl": {"at": [11.2, 0.0, 3.3], "facing": 12, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 80, "on": [9.6, 0.5, 2.2]}, {"kind": "headDrop", "f": 12, "len": 30}],
            "girl": [{"kind": "sit", "f": 0, "len": 80, "on": [11.2, 0.5, 2.2]}, {"kind": "talk", "f": 8, "len": 34}],
        },
        raw={
            "soulFlames": [
                {"actor": "hero", "color": "#ffd24d", "glow": [[0, 0.9]]},
                {"actor": "girl", "color": "#9aa0a8", "glow": [[0, 0.9], [40, 0.15]]},
            ],
            "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff88aa", "glow": [[0, 0.55], [40, 0.1]]}],
        },
    )

    # 03 MIDNIGHT SQUARE: clock face + cold dim flame warning
    sb.add_shot(
        "03",
        subject="two:hero,girl",
        shot="wide",
        figs={
            "hero": {"at": [24.2, 0.0, 5.2], "facing": -20, "look": "girl"},
            "girl": {"at": [26.2, 0.0, 5.0], "facing": 25, "look": "hero"},
        },
        acts={"girl": [{"kind": "expr", "f": 10, "expr": "shock"}, {"kind": "shrug", "f": 16, "len": 26}]},
        raw={
            "wallClocks": [{"at": spots["clock_at"], "facing": 0, "size": 1.6, "hour": 11.9, "minute": 55}],
            "soulFlames": [{"actor": "girl", "color": "#7b828d", "glow": [[0, 0.25], [45, 0.0]]}],
        },
    )

    # 04 CONSEQUENCE: floor cracks open underneath (`ShotBuilder.floor_crack` avoids Crack.tsx box crash!)
    bfx, oln = ShotBuilder.floor_crack(25, 4, 27, 6, f=10, color="#ff4040")
    sb.add_shot(
        "04",
        set_name="open",
        subject="two:hero,girl",
        shot="wide",
        figs={
            "hero": {"at": [24.0, 0.0, 5.4], "facing": -45, "look": "girl"},
            "girl": {"facing": 65, "walk": {"via": [[26.5, 0.0, 5.5], spots["pit_bot"]], "start": 28, "speed": 0.14}},
        },
        acts={
            "hero": [{"kind": "expr", "f": 8, "expr": "shock"}, {"kind": "reach", "f": 18, "target": [26.5, 0.8, 5.5]}],
            "girl": [{"kind": "reach", "f": 20, "target": [24.0, 1.0, 5.4]}],
        },
        raw={
            "tags": ["airborne:girl@0-end"],
            "blockfx": bfx,
            "outlines": oln,
            "waves": [{"from": "main", "to": "air", "cells": spots["pit_cells"], "f": 18, "dt": 1.5}],
        },
        compose={"open": False, "see": [{"id": "hero", "f": [8, "end"]}, {"id": "girl", "f": [8, 28]}]},
        shake=[[12, 0.16], [30, 0.0]],
    )

    # 05 VOID CONFESSION (ONLY cut in film -> enters void chamber cleanly, switch BGM to sad track loop: false)
    sb.add_shot(
        "05",
        set_name="open",
        cut=True,
        subject="two:hero,girl",
        shot="two_shot",
        figs={
            "hero": {"at": spots["void_left"], "facing": -40, "look": "girl"},
            "girl": {"at": spots["void_right"], "facing": 40, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 80, "on": [94.0, 0.5, 2.0]}, {"kind": "reach", "f": 38, "target": spots["void_right"]}],
            "girl": [{"kind": "sit", "f": 0, "len": 80, "on": [94.0, 0.5, 2.0]}, {"kind": "expr", "f": 12, "expr": "sad"}, {"kind": "expr", "f": 46, "expr": "joy"}],
        },
        raw={
            "soulFlames": [
                {"actor": "hero", "color": "#ffd24d", "glow": [[0, 0.7], [46, 1.0]], "light": True},
                {"actor": "girl", "color": "#ff8ec7", "glow": [[0, 0.1], [46, 1.0]], "light": True},
            ],
            "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ff9ad5", "glow": [[0, 0.2], [46, 0.9]]}],
        },
    )

    # 06 WARM RETURN LOOP (matches shot 01 framing)
    sb.add_shot(
        "06",
        subject="two:hero,girl",
        shot="wide",
        figs={
            "hero": {"at": [-1.0, 0.0, 5.2], "facing": -12, "look": "cam"},
            "girl": {"at": [0.9, 0.0, 5.4], "facing": 25, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 16, "len": 24, "n": 2}, {"kind": "expr", "f": 40, "expr": "joy"}],
            "girl": [{"kind": "crouch", "f": 16, "len": 24, "n": 2}, {"kind": "expr", "f": 40, "expr": "joy"}],
        },
        raw={
            "doors": [{"at": spots["h1_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}],
            "soulFlames": [
                {"actor": "hero", "color": "#ffd24d", "glow": [[0, 1.0]], "light": True},
                {"actor": "girl", "color": "#ff7ab8", "glow": [[0, 1.0]], "light": True},
            ],
            "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ffd24d", "glow": [[0, 0.85]]}],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "in-this-town-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
