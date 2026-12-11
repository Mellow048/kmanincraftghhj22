#!/usr/bin/env python3
"""
Copy-paste runnable template for an `explainer` short (Zack-D style visual proof with 3D camera variety).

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

    # Scene A: Cottage Threshold (isolated) + wood beam wipe on right
    st_a = Stage(sky="day", fog_near=28, fog_far=96)
    st_a.set_ground(x0=-16, x1=16, z0=-10, z1=14, path_z=(1, 7), path_block="oak_planks")
    st_a.add_trees([-10, 8], z=-8, h=5)
    h1 = st_a.add_house(-3, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    st_a.add_lamp(-5, 2, lit=True, use_lamp=True)
    st_a.add_wipe_pillar(5, 5, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-a", st_a.build_voxel("scene-a"), backdrop_seed=24)

    # Scene B: Dual-Folder Lab (isolated)
    st_b = Stage(sky="day", fog_near=28, fog_far=96)
    st_b.set_ground(x0=8, x1=32, z0=-10, z1=14, path_z=(1, 7), path_block="oak_planks")
    cls = st_b.add_classroom(14, z0=-1)
    st_b.add_lamp(13, 2, lit=False, use_lamp=True)
    st_b.add_lamp(20, 2, lit=True, use_lamp=True)
    st_b.add_wipe_pillar(12, 5, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-b", st_b.build_voxel("scene-b"), backdrop_seed=30)

    spots = {
        "h1_door": h1["door_at"],
        "h1_front": h1["front"],
        "h1_inside": h1["inside"],
        "front_seat": cls["front_seat"],
    }
    Stage.write_anchors(
        sets_dir,
        "scene-a",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["h1_front"], "colead": spots["front_seat"]},
        shot_sets={"03": "scene-b", "04": "scene-b", "05": "scene-b"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("explainer")

    # 01 HOOK: Main idea first — 64 emeralds for 1 loaf of bread!
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="hero",
        shot="three_quarter",
        figs={
            "hero": {"at": [-0.8, 0.0, 5.4], "facing": -18, "look": "cam"},
            "colead": {"at": [1.1, 0.0, 4.8], "facing": 35, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "shock"}, {"kind": "badge", "f": 10, "len": 40, "badge": "!"}],
            "colead": [{"kind": "point", "f": 16, "target": [-0.8, 1.2, 5.4], "len": 30}],
        },
        props=[{"id": "emerald", "item": "emerald", "heldBy": "hero"}],
        raw={
            "signs": [{"at": [0.5, 0.0, 2.8], "facing": 0, "text": "1 BREAD =\n64 GEMS", "w": 2.0, "h": 0.9, "post": 2.4, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
        },
    )

    # 02 THRESHOLD ACTION: Hero opens the cottage door and walks out holding one emerald
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="hero",
        shot="lead_front",
        wipe_out=True,
        figs={
            "hero": {"walk": {"via": ["prev", [0.4, 0.0, 5.2]], "start": 0, "speed": 0.08}, "look": "cam"},
            "colead": {"at": "prev", "facing": 25, "look": "hero"},
        },
        acts={"hero": [{"kind": "doubleTake", "f": 28}, {"kind": "shrug", "f": 42, "len": 24}]},
        props=[{"id": "emerald", "item": "emerald", "heldBy": "hero"}],
        actions=[{"do": "open_door", "at": spots["h1_door"], "who": "hero", "f": 6}],
    )

    # 03 MARKET LAB (Scene B via wood-pillar wipe cut): Dumping 50 extra gems pushes COST up
    bfx, oln = ShotBuilder.floor_crack(17, 1, 18, 5, f=14, color="#ffd84d")
    sb.add_shot(
        "03",
        set_name="scene-b",
        cut=True,
        wipe_in=True,
        subject="two:colead,hero",
        shot="high_angle",
        figs={
            "colead": {"at": [16.5, 0.0, 4.8], "facing": -35, "look": "cam"},
            "hero": {"at": [18.5, 0.0, 5.2], "facing": 25, "look": "colead"},
        },
        acts={"colead": [{"kind": "talk", "f": 4, "len": 44}, {"kind": "point", "f": 24, "target": [18.5, 1.2, 5.2], "len": 28}]},
        raw={
            "blockfx": bfx,
            "outlines": oln,
            "hud": [{"label": "COST", "keys": [[0, 1], [40, 50]], "unit": " EM", "x": 8, "y": 14}],
            "signs": [
                {"at": [15.5, 0.0, 1.5], "facing": 0, "text": "MORE\nGEMS", "w": 1.8, "h": 0.85, "post": 2.1, "planks": "block/oak_planks", "lit": [[0, 0.95]]},
                {"at": [20.5, 0.0, 1.5], "facing": 0, "text": "SAME\nWHEAT", "w": 1.8, "h": 0.85, "post": 2.1, "planks": "block/quartz_block", "lit": [[0, 0.95]]},
            ],
        },
    )

    # 04 MINECRAFT UI PROOF + REACTION: Trade GUI shows emerald price jumping 38 -> 64 for bread
    sb.add_shot(
        "04",
        set_name="scene-b",
        subject="hero",
        shot="face_closeup",
        figs={
            "hero": {"at": "prev", "facing": -10, "look": "cam"},
            "colead": {"at": "prev", "facing": 35, "look": "hero"},
        },
        acts={"hero": [{"kind": "place", "f": 16, "target": [17.5, 0.4, 5.4]}, {"kind": "expr", "f": 20, "expr": "worried"}]},
        raw={
            "items": [{"item": "emerald", "from": [17.5, 1.8, 5.4], "land": [17.5, 0.25, 5.4], "f": 18, "toss": 10}],
            "tradeGui": {"f0": 4, "f1": 64, "portrait": {"face": "villager"}, "rows": [{"give": [{"item": "item/emerald", "n": 38}], "get": {"item": "item/bread"}, "price": {"n": 1, "strike": 38, "to": 64}}]},
        },
    )

    # 05 CONTRASTING PAYOFF: OTS over Colead onto Hero walking away from the counter
    sb.add_shot(
        "05",
        set_name="scene-b",
        subject="colead",
        shot="over_shoulder",
        figs={
            "colead": {"at": "prev", "facing": -85, "look": "hero"},
            "hero": {"walk": {"via": ["prev", [20.4, 0.0, 4.8]], "start": 0, "speed": 0.09}, "facing": -60, "look": "cam"},
        },
        acts={"hero": [{"kind": "nod", "f": 38, "n": 2}], "colead": [{"kind": "talk", "f": 6, "len": 40}]},
    )

    # 06 LOOP PUNCHLINE: Cut back to Scene A holding real bread
    sb.add_shot(
        "06",
        set_name="scene-a",
        cut=True,
        subject="hero",
        shot="three_quarter",
        figs={
            "hero": {"at": [-0.8, 0.0, 5.4], "facing": -18, "look": "cam"},
            "colead": {"at": [1.1, 0.0, 4.8], "facing": 35, "look": "hero"},
        },
        acts={"hero": [{"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "wave", "f": 18, "len": 30}]},
        props=[{"id": "bread", "item": "bread", "heldBy": "hero"}],
        raw={"doors": [{"at": spots["h1_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1], [48, 0]]}]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "explainer-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
