#!/usr/bin/env python3
"""
Copy-paste runnable template for an `explainer` short (Zack-D style visual proof).

Key channel rules baked into this template:
  1. Bright, high-contrast open-+Z classroom / workshop set.
  2. Never say medical/brain jargon over unrelated redstone props — match props directly to the metaphor!
  3. Use `signs`, `items`, `doors`, `floor_crack` so concepts are concrete visually on every shot.

Usage:
  python3 templates/explainer_template.py <slug>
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
    st = Stage(sky="day", fog_near=28, fog_far=96)
    st.set_ground(x0=-20, x1=42, path_z=(4, 7), path_block="oak_planks")
    st.add_trees([-14, 10, 32], z=-9, h=5)

    # Zone A: Cottage threshold with opening oak door
    h1 = st.add_house(-3, z0=-3, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    st.add_lamp(-5, 2, lit=True, use_lamp=True)

    # Zone B: Clean two-room comparison lab / classroom
    cls = st.add_classroom(14, z0=-1)
    st.add_lamp(13, 2, lit=False, use_lamp=True)
    st.add_lamp(20, 2, lit=True, use_lamp=True)

    spots = {
        "h1_door": h1["door_at"],
        "h1_front": h1["front"],
        "h1_inside": h1["inside"],
        "front_seat": cls["front_seat"],
        "back_seat": cls["back_seat"],
    }
    Stage.write_variant(sets_dir, "main", st.build_voxel("main"), backdrop_seed=24)
    Stage.write_anchors(
        sets_dir,
        "main",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["h1_front"], "colead": spots["front_seat"]},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("explainer")

    # 01 HOOK (loop start == 06 end): clear question sign + surprised hero
    sb.add_shot(
        "01",
        subject="two:hero,colead",
        shot="two_shot",
        figs={
            "hero": {"at": [-0.8, 0.0, 5.6], "facing": -10, "look": "cam"},
            "colead": {"at": [1.1, 0.0, 5.0], "facing": 40, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "badge", "f": 10, "len": 40, "badge": "?"}],
            "colead": [{"kind": "point", "f": 16, "target": [-0.8, 1.2, 5.6], "len": 30}],
        },
        raw={
            "doors": [{"at": spots["h1_door"], "hinge": "-x", "opens": "+z", "open": [[0, 0], [18, 1]]}],
            "signs": [{"at": [0.5, 0.0, 2.8], "facing": 0, "text": "WHY YOU\nFORGET", "w": 2.0, "h": 0.9, "post": 2.4, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
        },
    )

    # 02 THRESHOLD ACTION: hero walks across threshold and wipes blank
    sb.add_shot(
        "02",
        subject="hero",
        shot="medium",
        figs={
            "hero": {"walk": {"via": [spots["h1_inside"], [0.5, 0.0, 5.4]], "frames": [0, 38]}, "look": "cam"},
            "colead": {"at": [2.2, 0.0, 5.6], "facing": 25, "look": "hero"},
        },
        acts={"hero": [{"kind": "doubleTake", "f": 40}, {"kind": "shrug", "f": 52, "len": 26}]},
        raw={"doors": [{"at": spots["h1_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}]},
    )

    # 03 RESET VISUAL: floor crack boundary line across doorway threshold
    bfx, oln = ShotBuilder.floor_crack(-1, 3, 2, 3, f=14, color="#ffd84d")
    sb.add_shot(
        "03",
        cut=True,
        subject="two:colead,hero",
        shot="wide",
        figs={
            "colead": {"at": [16.5, 0.0, 4.8], "facing": -40, "look": "cam"},
            "hero": {"at": [18.5, 0.0, 5.4], "facing": 20, "look": "colead"},
        },
        acts={"colead": [{"kind": "talk", "f": 4, "len": 48}, {"kind": "point", "f": 24, "target": [18.5, 1.2, 5.4], "len": 30}]},
        raw={
            "blockfx": bfx,
            "outlines": oln,
            "signs": [
                {"at": [15.5, 0.0, 1.5], "facing": 0, "text": "ROOM 1\nSAVE", "w": 1.8, "h": 0.85, "post": 2.1, "planks": "block/oak_planks", "lit": [[0, 0.95]]},
                {"at": [20.5, 0.0, 1.5], "facing": 0, "text": "ROOM 2\nNEW", "w": 1.8, "h": 0.85, "post": 2.1, "planks": "block/quartz_block", "lit": [[0, 0.95]]},
            ],
        },
    )

    # 04 PROP REVEAL: diamond item drops neatly in front between Hero & Colead inside Room 1
    sb.add_shot(
        "04",
        subject="two:hero,colead",
        shot="two_shot",
        figs={
            "hero": {"at": [16.5, 0.0, 5.0], "facing": -35, "look": "cam"},
            "colead": {"at": [18.5, 0.0, 5.2], "facing": 35, "look": "hero"},
        },
        acts={"hero": [{"kind": "place", "f": 16, "target": [17.5, 0.4, 5.4]}, {"kind": "expr", "f": 20, "expr": "grin"}]},
        raw={"items": [{"item": "diamond", "from": [17.5, 1.8, 5.4], "land": [17.5, 0.25, 5.4], "f": 18, "dur": 10}]},
    )

    # 05 CONTRASTING PAYOFF: stepping through swaps active scene
    sb.add_shot(
        "05",
        subject="two:hero,colead",
        shot="two_shot",
        figs={
            "hero": {"walk": {"via": [[16.5, 0.0, 4.8], [20.2, 0.0, 4.8]], "frames": [0, 36]}, "look": "cam"},
            "colead": {"at": [22.0, 0.0, 5.2], "facing": 20, "look": "hero"},
        },
        acts={"hero": [{"kind": "nod", "f": 40, "n": 2}], "colead": [{"kind": "talk", "f": 6, "len": 40}]},
    )

    # 06 LOOP PUNCHLINE: glide back to initial porch spot (matches 01)
    sb.add_shot(
        "06",
        cut=True,
        subject="two:hero,colead",
        shot="two_shot",
        figs={
            "hero": {"at": [-0.8, 0.0, 5.6], "facing": -10, "look": "cam"},
            "colead": {"at": [1.1, 0.0, 5.0], "facing": 40, "look": "hero"},
        },
        acts={"hero": [{"kind": "expr", "f": 8, "expr": "grin"}, {"kind": "wave", "f": 18, "len": 30}]},
        raw={"doors": [{"at": spots["h1_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1], [48, 0]]}]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "explainer-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
