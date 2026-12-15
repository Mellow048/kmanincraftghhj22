#!/usr/bin/env python3
"""
Copy-paste runnable template for an `explainer` short matching `InflationReference.mp4`:
  - Bright daylight (`explainer-clean` shader), vibrant town market & Capitol treasury sets
  - Floating player nametags (`tag`), bold `worldMarks` (?, X, 1000, $20), `FRI -> SUN` time signs
  - Command-block wall `texts`, synchronized builder crew, rock-steady level camera (`roll=0`)
  - Uses `prefabs` (`walk_path`, `villagers_dance_joy`, `slide_item_across`, `CAST_PRESETS`)
  - Exact Frame-0 loop closer (shot 01 matches final beat for seamless replay)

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
from prefabs import build_cast, slide_item_across, walk_path


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    # Scene A: Bright Village Market Stall (isolated street for Paul's bread/emerald shop)
    st_a = Stage(sky="day", fog_near=32, fog_far=110)
    st_a.set_ground(x0=-20, x1=20, z0=-10, z1=26, path_z=(2, 7), path_block="dirt_path")
    st_a.add_trees([-12, -8, 10], z=-8, h=5)
    h1 = st_a.add_house(-4, z0=-4, w=7, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    st_a.fill(-1, 0, 2, 1, 0, 2, "emerald_block")
    st_a.set(0, 0, 1, "barrel")
    Stage.write_variant(sets_dir, "market", st_a.build_voxel("market"), backdrop_seed=24)

    # Scene B: Capitol Treasury & Command Wall (isolated grand hall for MOD emerald printing)
    st_b = Stage(sky="day", fog_near=32, fog_far=110)
    st_b.set_ground(x0=10, x1=38, z0=-10, z1=26, path_z=(2, 7), path_block="quartz_block")
    st_b.fill(15, 0, -4, 29, 5, -3, "white_concrete")
    st_b.fill(18, 0, 0, 26, 0, 1, "gold_block")
    st_b.set(22, 1, 0, "emerald_block")
    Stage.write_variant(sets_dir, "capitol", st_b.build_voxel("capitol"), backdrop_seed=30)

    spots = {
        "paul_shop": [0.0, 0.0, 4.4],
        "shop_door": h1["door_at"],
        "treasury": [22.0, 0.0, 4.4],
    }
    Stage.write_anchors(
        sets_dir,
        "market",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["paul_shop"], "colead": spots["treasury"]},
        shot_sets={"03": "capitol", "04": "capitol", "05": "capitol"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "explainer_paul",
        "colead": "explainer_mod",
        "builder": "explainer_builder",
        "sam": "explainer_sam",
    })
    sb = ShotBuilder("explainer", cast=cast, slug=proj_dir.name)

    # 01 HOOK (matches final frame loop!): Paul at emerald shop with glowing price jump
    sb.add_shot(
        "01",
        set_name="market",
        subject="two:hero,sam",
        shot="three_quarter",
        elevation=6,
        figs={
            "hero": {"at": [-0.8, 0.0, 4.5], "facing": -12, "tag": "Paul", "look": "cam"},
            "sam": {"at": [1.2, 0.0, 4.6], "facing": 35, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 40}, {"kind": "expr", "f": 10, "expr": "shock"}],
            "sam": [{"kind": "present", "f": 14, "target": [-0.8, 1.2, 4.5], "len": 28}],
        },
        props=[{"id": "gem", "item": "emerald", "heldBy": "hero"}, {"id": "loaf", "item": "bread", "heldBy": "sam"}],
        raw={
            "signs": [{"at": [0.4, 0.0, 2.2], "facing": 0, "text": "BREAD\n10 -> 20", "w": 2.2, "h": 0.95, "post": 2.3, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
            "worldMarks": [{"at": [-0.8, 2.5, 4.5], "text": "$20", "color": "#4ade80", "scale": 1.15, "from": 10}],
        },
    )

    # 02 QUESTION / TIMELAPSE: Question mark overhead + Friday -> Sunday wall sign
    sb.add_shot(
        "02",
        set_name="market",
        subject="two:hero,sam",
        shot="wide",
        elevation=8,
        figs={
            "hero": walk_path(["prev", [0.6, 0.0, 4.8]], speed=0.07, facing=-25, tag="Paul"),
            "sam": {"at": "prev", "facing": 35, "look": "hero"},
        },
        acts={"hero": [{"kind": "shrug", "f": 20, "len": 24}], "sam": [{"kind": "nod", "f": 18, "n": 2}]},
        raw={
            "worldMarks": [{"at": [0.2, 2.6, 4.6], "text": "?", "color": "#ffffff", "scale": 1.35, "from": 4}],
            "signs": [{"at": [0.4, 0.0, 1.8], "facing": 0, "text": "FRI -> SUN\nPRICES x2", "w": 2.1, "h": 0.9, "post": 2.2, "planks": "block/spruce_planks", "lit": [[0, 0.95]]}],
        },
    )

    # 03 COMMAND WALL PROOF (Scene B Capitol): Mods spawn 1000 emeralds — sliding proof + command text!
    sb.add_shot(
        "03",
        set_name="capitol",
        cut=True,
        subject="two:colead,builder",
        shot="three_quarter",
        elevation=7,
        figs={
            "colead": {"at": [20.4, 0.0, 2.2], "facing": -45, "tag": "MOD", "look": [22.2, 0.8, 3.6]},
            "builder": {"at": [23.8, 0.0, 2.4], "facing": 42, "look": [22.2, 0.8, 3.6]},
        },
        acts={
            "colead": [{"kind": "point", "f": 10, "target": [22.2, 0.8, 3.6], "len": 32}],
            "builder": [{"kind": "nod", "f": 16, "n": 2}],
        },
        raw={
            "texts": [{"at": [22.0, 2.6, -2.8], "face": "+z", "text": "/give @mods emerald 1000", "color": "#4ade80"}],
            "items": [slide_item_across("emerald", [22.2, 1.2, 1.8], [22.2, 0.3, 3.6], f=14, toss=12)],
            "worldMarks": [{"at": [22.2, 2.3, 3.4], "text": "+1000", "color": "#22c55e", "scale": 1.3, "from": 16}],
        },
    )

    # 04 GREEDY MYTH BUSTED: Big red "X" stamped across "GREEDY?" + scale sign!
    sb.add_shot(
        "04",
        set_name="capitol",
        subject="two:colead,builder",
        shot="high_angle",
        elevation=18,
        figs={
            "colead": {"at": "prev", "facing": -20, "tag": "MOD", "look": "builder"},
            "builder": {"at": "prev", "facing": 40, "look": "colead"},
        },
        acts={"colead": [{"kind": "headShake", "f": 10}], "builder": [{"kind": "talk", "f": 6, "len": 40}]},
        raw={
            "signs": [{"at": [22.3, 0.0, 1.4], "facing": 0, "text": "GREEDY?", "w": 2.3, "h": 0.9, "post": 2.4, "planks": "block/white_concrete", "lit": [[0, 0.95]]}],
            "worldMarks": [{"at": [22.3, 2.55, 1.6], "text": "X", "color": "#ef4444", "scale": 1.9, "from": 14}],
        },
    )

    # 05 REAL-WORLD BRIDGE: Same money chasing the same pickaxes -> price doubles
    sb.add_shot(
        "05",
        set_name="capitol",
        subject="builder",
        shot="hero",
        elevation=5,
        figs={
            "builder": walk_path(["prev", [21.8, 0.0, 4.2]], speed=0.07, facing=20, look="colead"),
            "colead": {"at": "prev", "facing": -20, "tag": "MOD", "look": "builder"},
        },
        acts={"builder": [{"kind": "lift", "f": 16, "len": 30}, {"kind": "expr", "f": 12, "expr": "worried"}]},
        props=[{"id": "pick", "item": "diamond_pickaxe", "heldBy": "builder"}],
        raw={
            "worldMarks": [{"at": [21.8, 2.6, 4.2], "text": "x2 PRICE", "color": "#facc15", "scale": 1.15, "from": 18}],
        },
    )

    # 06 LOOP CLOSER (exact visual match back to Shot 01 Frame 0!)
    sb.add_shot(
        "06",
        set_name="market",
        cut=True,
        subject="two:hero,sam",
        shot="three_quarter",
        elevation=6,
        figs={
            "hero": {"at": [-0.8, 0.0, 4.5], "facing": -12, "tag": "Paul", "look": "cam"},
            "sam": {"at": [1.2, 0.0, 4.6], "facing": 35, "look": "hero"},
        },
        acts={"hero": [{"kind": "shrug", "f": 8, "len": 28}, {"kind": "expr", "f": 12, "expr": "worried"}]},
        props=[{"id": "gem", "item": "emerald", "heldBy": "hero"}, {"id": "loaf", "item": "bread", "heldBy": "sam"}],
        raw={
            "signs": [{"at": [0.4, 0.0, 2.2], "facing": 0, "text": "BREAD\n10 -> 20", "w": 2.2, "h": 0.95, "post": 2.3, "planks": "block/oak_planks", "lit": [[0, 0.95]]}],
            "worldMarks": [{"at": [-0.8, 2.5, 4.5], "text": "?", "color": "#ffffff", "scale": 1.25, "from": 10}],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "explainer-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
