#!/usr/bin/env python3
"""
Copy-paste runnable template for an `in-this-town` story built cleanly with `prefabs`:
  - Curving organic neighborhood (`build_organic_village`, zero straight-line walls)
  - Separate dark gate & icy blue-glass overlook sets (`cut=True` on zone transitions)
  - Physical acting on every emotional beat (`talk`, `present`, `kneel`, `happy_tears`, `floor_crack`)
  - Guaranteed zero chest-phasing, zero sideways sliding, zero statue shots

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
from prefabs import (
    build_cast,
    build_organic_village,
    glyph_line,
    make_sign_board,
    slide_item_across,
    sub_shot,
    walk_path,
)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    # Scene A: Organic sunlit village neighborhood (tree ring, staggered cottages, central well — Film #4 density!)
    st_a, s_spots = build_organic_village(fog_near=20, fog_far=52, sky="day")
    Stage.write_variant(sets_dir, "scene-a", st_a.build_voxel("scene-a"), backdrop_seed=19)

    # Scene B: Isolated dark oak outskirts gate (360° tree ring — zero void bleed!)
    st_b = Stage(sky="night", fog_near=14, fog_far=40)
    st_b.set_ground(x0=24, x1=84, z0=-28, z1=32, path_z=(3, 7), path_block="cobblestone")
    st_b.fill(48, 0, -3, 56, 4, -2, "dark_oak_log")
    st_b.fill(51, 0, -3, 53, 2, -2, "air")
    st_b.set(49, 0, -1, "oak_log")
    st_b.set(49, 1, -1, "soul_lantern")
    st_b.set(55, 0, -1, "oak_log")
    st_b.set(55, 1, -1, "soul_lantern")
    st_b.add_tree_ring(x0=32, x1=72, z_back=-13, z_front=19)
    Stage.write_variant(sets_dir, "scene-b", st_b.build_voxel("scene-b"), backdrop_seed=42)

    # Scene C: Translucent cyan-glass overlook platform (360° tree ring + grounded lamps!)
    st_c = Stage(sky="night", fog_near=14, fog_far=44)
    st_c.set_ground(x0=64, x1=124, z0=-28, z1=32, path_z=(2, 7), path_block="deepslate_bricks")
    st_c.fill(88, -1, 1, 96, -1, 6, "cyan_glass")
    st_c.set(87, 0, 0, "stone_bricks")
    st_c.set(87, 1, 0, "soul_lantern")
    st_c.set(97, 0, 0, "stone_bricks")
    st_c.set(97, 1, 0, "soul_lantern")
    st_c.add_tree_ring(x0=72, x1=112, z_back=-13, z_front=19)
    Stage.write_variant(sets_dir, "scene-c", st_c.build_voxel("scene-c"), backdrop_seed=63)

    spots = {
        "a_door": s_spots["west_door"],
        "a_hero": [-18.2, 0.0, 4.4],
        "a_girl": [-15.8, 0.0, 4.6],
        "a_eld1": [0.2, 0.0, 4.8],
        "b_hero": [50.8, 0.0, 4.6],
        "b_rival": [52.6, 0.0, 4.6],
        "c_hero": [90.8, 0.0, 4.5],
        "c_girl": [93.2, 0.0, 4.5],
    }
    Stage.write_anchors(
        sets_dir,
        "scene-a",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["a_hero"], "girl": spots["a_girl"], "rival": spots["b_rival"]},
        shot_sets={"03": "scene-b", "04": "scene-b", "05": "scene-c", "06": "scene-c"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    cast = build_cast({
        "hero": "itt_hero",
        "girl": "itt_girl",
        "rival": "itt_rival",
        "eld1": "villager_librarian",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=proj_dir.name)

    # 01 HOOK: Bright daylight curiosity question + physical village door + sign board + sub_shot!
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="two:hero,girl",
        shot="three_quarter",
        elevation=6,
        sub_shots=[
            sub_shot("three_quarter", "hero", 0, "mid", azimuth=14, elevation=6, fov=46),
            sub_shot("two_shot", "two:hero,girl", "mid", azimuth=-12, elevation=5, fov=48),
        ],
        figs={
            "hero": {"at": spots["a_hero"], "facing": -75, "look": "girl"},
            "girl": {"at": spots["a_girl"], "facing": 85, "look": "hero"},
            "eld1": {"at": spots["a_eld1"], "facing": 70, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "point", "f": 8, "target": [-17.5, 0.0, 4.6], "len": 24}, {"kind": "doubleTake", "f": 32, "len": 16}, {"kind": "expr", "f": 10, "expr": "worried"}],
            "girl": [{"kind": "talk", "f": 4, "len": 30}, {"kind": "nod", "f": 36, "n": 1}],
        },
        raw={
            "doors": [{"at": spots["a_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}],
            "blockProps": [make_sign_board([-17.0, 2.2, 1.0])],
            "worldMarks": glyph_line("WAIT", -17.0, 2.7, 1.09, 0.32, "#38bdf8", f=6),
        },
    )

    # 02 PROMISE HANDOFF: Sister hands glowing emerald cleanly across
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="two:hero,girl",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": walk_path(["prev", [-17.4, 0.0, 4.5]], speed=0.05, facing=-85, look="girl"),
            "girl": {"at": "prev", "facing": 85, "look": "hero"},
            "eld1": {"at": "prev", "facing": 75, "look": "hero"},
        },
        acts={
            "girl": [{"kind": "reach", "f": 6, "len": 24, "target": [-17.4, 1.1, 4.5]}, {"kind": "expr", "f": 14, "expr": "happy"}],
            "hero": [{"kind": "reach", "f": 12, "len": 22, "target": spots["a_girl"]}, {"kind": "nod", "f": 24, "n": 2}],
        },
        props=[{"id": "emerald-gem", "item": "emerald", "heldBy": "hero"}],
    )

    # 03 DARK GATE THREAT: Rival demands emerald while hero freezes
    sb.add_shot(
        "03",
        set_name="scene-b",
        cut=True,
        subject="two:hero,rival",
        shot="over_shoulder",
        elevation=6,
        figs={
            "hero": {"at": spots["b_hero"], "facing": -85, "look": "rival"},
            "rival": walk_path([[54.6, 0.0, 4.7], spots["b_rival"]], speed=0.06, facing=85, look="hero"),
        },
        acts={
            "rival": [{"kind": "point", "f": 10, "target": spots["b_hero"], "len": 28}, {"kind": "expr", "f": 8, "expr": "angry"}],
            "hero": [{"kind": "headDrop", "f": 12, "len": 24}, {"kind": "expr", "f": 10, "expr": "worried"}],
        },
        props=[{"id": "emerald-gem", "item": "emerald", "heldBy": "hero"}],
    )

    # 04 THE LIE: Headshake & talk while hiding the gem
    sb.add_shot(
        "04",
        set_name="scene-b",
        subject="two:hero,rival",
        shot="hero",
        elevation=6,
        figs={
            "hero": {"at": "prev", "facing": -55, "look": "rival"},
            "rival": {"at": "prev", "facing": 85, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 32}, {"kind": "headShake", "f": 12}, {"kind": "expr", "f": 8, "expr": "worried"}],
            "rival": [{"kind": "armsCrossed", "f": 8, "len": 30}],
        },
        props=[{"id": "emerald-gem", "item": "emerald", "heldBy": "hero"}],
    )

    # 05 GLASS CRACK REVEAL: Overlook cracks beneath them as sister arrives
    bfx, outs = ShotBuilder.floor_crack(90, 3, 93, 5, f=10, color="#38bdf8", tap_step=4)
    sb.add_shot(
        "05",
        set_name="scene-c",
        cut=True,
        subject={"targets": ["hero", "girl"], "pad": 1.6},
        shot="high_angle",
        elevation=20,
        figs={
            "hero": {"at": spots["c_hero"], "facing": -85, "look": "girl"},
            "girl": walk_path([[95.0, 0.0, 4.6], spots["c_girl"]], speed=0.075, facing=85, look="hero"),
        },
        acts={
            "hero": [{"kind": "panicJump", "f": 14, "len": 12}, {"kind": "expr", "f": 12, "expr": "shock"}],
            "girl": [{"kind": "expr", "f": 16, "expr": "sad"}],
        },
        raw={"blockfx": bfx, "outlines": outs},
    )

    # 06 WARM REUNION: Hero kneels & hands back emerald -> happy tears!
    sb.add_shot(
        "06",
        set_name="scene-c",
        subject="two:hero,girl",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": -85, "look": "girl"},
            "girl": {"at": "prev", "facing": 85, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 4, "len": 20}, {"kind": "reach", "f": 16, "len": 26, "target": spots["c_girl"]}],
            "girl": [{"kind": "expr", "f": 18, "expr": "happy_tears"}, {"kind": "nod", "f": 22, "n": 2}],
        },
        raw={"items": [slide_item_across("emerald", [91.2, 1.1, 4.5], [92.8, 1.1, 4.5], f=16, toss=6)]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "in-this-town-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
