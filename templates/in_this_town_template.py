#!/usr/bin/env python3
"""
Copy-paste runnable template for an `in-this-town` short:
  - Fast rule + personal conflict in 0-8s (NO 30s documentary stall!)
  - Isolated 3D scenes (`scene-a`, `scene-b`, `scene-c`) connected by wood-pillar whip-wipe cuts
  - Persistent cast per scene + girl skin `wide/itt_girl` + non-clipping slab/backrest seating
  - Full 3D camera choreography (over_shoulder, ots_right, dutch, low_angle, high_angle, reaction_closeup, dolly_zoom)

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

    # Scene A: Warm evening town cafe (isolated 3D courtyard; oak wipe pillar at x=6, z=1 along right-edge whip arc)
    st_a = Stage(sky="night", fog_near=24, fog_far=84)
    st_a.set_ground(x0=-16, x1=16, z0=-12, z1=16, path_z=(-2, 6), path_block="stone_bricks")
    st_a.add_trees([-10, -7, 8], z=-8, h=5)
    h1 = st_a.add_house(-6, z0=-4, w=7, d=5, wall="bricks", roof="spruce_planks", door="open")
    p1 = st_a.add_porch(2, z0=-2, w=5, wall="spruce_planks")
    st_a.add_lamp(-8, 1, lit=True)
    st_a.add_lamp(8, 1, lit=True)
    wipe_a = st_a.add_wipe_pillar(6, 1, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-a", st_a.build_voxel("scene-a"), backdrop_seed=41)

    # Scene B: Stormy Town Gate Confrontation (isolated scene; oak pillars off to sides on whip arcs)
    st_b = Stage(sky="night", fog_near=20, fog_far=72)
    st_b.set_ground(x0=-16, x1=16, z0=-12, z1=16, path_z=(-2, 7), path_block="cobblestone")
    st_b.fill(-6, 0, -5, 6, 4, -4, "deepslate_bricks")
    st_b.fill(-1, 0, -5, 1, 2, -4, "air")
    st_b.add_lamp(-4, -2, lit=True)
    st_b.add_lamp(4, -2, lit=True)
    st_b.add_wipe_pillar(3, 2, h=5, block="oak_log")
    st_b.add_wipe_pillar(-3, 2, h=5, block="oak_log")
    Stage.write_variant(sets_dir, "scene-b", st_b.build_voxel("scene-b"), backdrop_seed=52)

    # Scene C: Cracked Glass Overlook (isolated sunset/rain shrine for emotional climax)
    st_c = Stage(sky="night", fog_near=18, fog_far=68)
    st_c.set_ground(x0=-14, x1=14, z0=-10, z1=14, path_z=(-2, 6), path_block="deepslate_bricks")
    st_c.fill(-3, -1, 0, 3, -1, 4, "light_blue_glass")
    st_c.fill(-2, 0, -1, 2, 0, -1, "oak_stairs_n")  # Backrest 1m behind sitting spots!
    st_c.add_lamp(-4, 1, lit=True)
    st_c.add_lamp(4, 1, lit=True)
    Stage.write_variant(sets_dir, "scene-c", st_c.build_voxel("scene-c"), backdrop_seed=63)

    spots = {
        "a_door": h1["door_at"],
        "a_seat": p1["seat"],
        "a_wipe": wipe_a["at"],
        "b_hero": [-1.2, 0.0, 2.2],
        "b_rival": [1.4, 0.0, 1.4],
        "c_girl": [0.4, 0.0, 0.2],
        "c_hero": [-1.4, 0.0, 1.8],
    }
    Stage.write_anchors(
        sets_dir,
        "scene-a",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": h1["front"], "girl": p1["seat"]},
        shot_sets={"01": "scene-a", "02": "scene-a", "03": "scene-b", "04": "scene-b", "05": "scene-c", "06": "scene-c"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", slug=proj_dir.name)

    # 01 HOOK: 3/4 Face Close-up on Girl + glass floor rule crack tease
    bfx0, oln0 = ShotBuilder.floor_crack(2, 0, 5, 2, f=16, color="#4dd2ff")
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="girl",
        shot="face_closeup",
        card="Purpose=Hook rule on girl's reaction | Size=MCU | Angle=3/4 eye-level | Continuity=establishes girl right, hero front-left",
        figs={
            "girl": {"at": [4.5, 0.0, 0.6], "facing": -12, "look": "cam"},
            "hero": {"at": [1.8, 0.0, 2.2], "facing": -115, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "talk", "f": 2, "len": 44}, {"kind": "expr", "f": 4, "expr": "worried"}],
            "hero": [{"kind": "nod", "f": 24, "n": 2}],
        },
        raw={
            "doors": [{"at": spots["a_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}],
            "blockfx": bfx0,
            "outlines": oln0,
        },
    )

    # 02 PROMISE HANDOFF: Over-the-shoulder / two-shot — Girl physically hands emerald to Hero!
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="two:hero,girl",
        shot="three_quarter",
        azimuth=28,
        azimuth_to=18,
        wipe_out=True,
        wipe_az_out=92,
        card="Purpose=Warm emerald promise handoff | Size=MS 3/4 | Continuity=hero walks up from prev, girl sits on porch",
        figs={
            "hero": {"walk": {"via": ["prev", [3.0, 0.0, 1.4]], "start": 0, "speed": 0.08}, "facing": -65, "look": "girl"},
            "girl": {"at": spots["a_seat"], "facing": 40, "look": "hero"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 80}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": 26, "n": 2}],
        },
        actions=[
            {"do": "handoff", "from": "girl", "to": "hero", "item": "emerald", "f": 24},
        ],
    )

    # 03 SOCIAL PRESSURE (Scene B after wood-pillar wipe cut): Low Angle menacing Rival off-axis from Hero!
    sb.add_shot(
        "03",
        set_name="scene-b",
        cut=True,
        wipe_in=True,
        wipe_az_in=92,
        subject="two:hero,rival",
        shot="low_angle",
        azimuth=18,
        azimuth_to=6,
        card="Purpose=Rival intimidation at dark gate | Size=Cowboy Low Angle | Continuity=frames both Rival and Hero cleanly",
        figs={
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "hero": {"at": spots["b_hero"], "facing": -45, "look": "rival"},
        },
        acts={
            "rival": [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "point", "f": 14, "target": spots["b_hero"], "len": 26}],
            "hero": [{"kind": "expr", "f": 16, "expr": "worried"}],
        },
        props=[{"id": "emerald", "item": "emerald", "heldBy": "hero"}],
    )

    # 04 BETRAYAL LIE: Dutch-tilted Reaction Close-up on Hero's guilty face -> whip out left past oak log (-3, 2)!
    sb.add_shot(
        "04",
        set_name="scene-b",
        subject="hero",
        shot="dolly_zoom",
        fov=54,
        fov_to=36,
        card="Purpose=Hero's guilty lie | Size=MCU | Angle=clean tense push | Continuity=reverse coverage on Hero",
        figs={
            "hero": {"at": "prev", "facing": -45, "look": "rival"},
            "rival": {"at": "prev", "facing": 45, "look": "hero"},
        },
        acts={"hero": [{"kind": "headShake", "f": 10}, {"kind": "expr", "f": 12, "expr": "worried"}]},
        shake=[[24, 0.14], [42, 0.0]],
    )

    # 05 CONSEQUENCE (Scene C isolated Glass Overlook): High Angle onto cracking crystal & Girl walking up
    bfx, oln = ShotBuilder.floor_crack(-2, -1, 2, 2, f=10, color="#4dd2ff")
    sb.add_shot(
        "05",
        set_name="scene-c",
        cut=True,
        subject="two:girl,hero",
        shot="high_angle",
        card="Purpose=Vulnerability & cracking consequence | Size=High Angle | Angle=28 deg downward showing floor cracks",
        figs={
            "girl": {"walk": {"via": [[1.6, 0.0, 0.6], spots["c_girl"]], "start": 0, "speed": 0.08}, "facing": 25, "look": "hero"},
            "hero": {"at": spots["c_hero"], "facing": -145, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": 8, "expr": "sad"}],
            "hero": [{"kind": "expr", "f": 20, "expr": "shock"}],
        },
        raw={"blockfx": bfx, "outlines": oln},
    )

    # 06 EMOTIONAL CONFESSION & MERCY: Hero kneels & hands back emerald (happy_tears, in_this_town_sad.m4a loop=false!)
    sb.add_shot(
        "06",
        set_name="scene-c",
        subject="two:hero,girl",
        shot="dolly_zoom",
        fov=54,
        fov_to=36,
        card="Purpose=Heartfelt confession & forgiveness | Size=Dolly Zoom 54->36 framing both | Emotion=regret turning to happy_tears",
        figs={
            "hero": {"at": "prev", "facing": -45, "look": "girl"},
            "girl": {"at": "prev", "facing": 35, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 0, "len": 80}, {"kind": "expr", "f": 10, "expr": "sad"}],
            "girl": [{"kind": "sit", "f": 0, "len": 80}, {"kind": "expr", "f": 42, "expr": "happy_tears"}],
        },
        actions=[
            {"do": "handoff", "from": "hero", "to": "girl", "item": "emerald", "f": 24},
        ],
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "in-this-town-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
