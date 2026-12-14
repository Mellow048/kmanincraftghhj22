#!/usr/bin/env python3
"""
Copy-paste runnable template for a 16:9 `story-time` documentary + Minecraft reenactment film:
  - 1920x1080 widescreen landscape (`explainer-clean` crisp daylight/studio lighting, level camera)
  - 3 distinct locations (`bedroom` w/ DeskComputer, `grind-street`, `arena-stage`) -> zero corner camping
  - Ready-to-wire `StoryMedia` (`media=[{"kind": "image"|"video", "src": "...", "layout": "card"|"fullscreen"}]`)
  - Dynamic `hud` subscriber counter + `worldMarks` + multi-act body/facial acting (zero front-camera statue!)

Usage:
  python3 templates/story_time_template.py <slug>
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

    # Zone A: Young Creator's Cozy Bedroom & Gaming Desk (open +Z front wall removed!)
    st_bed = Stage(sky="night", fog_near=28, fog_far=96)
    st_bed.set_ground(x0=-12, x1=12, z0=-8, z1=14, path_z=(-4, 9), path_block="oak_planks")
    st_bed.fill(-6, 0, -5, 6, 4, -5, "spruce_planks")
    st_bed.fill(-6, 0, -5, -6, 4, 2, "spruce_planks")
    st_bed.fill(6, 0, -5, 6, 4, 2, "spruce_planks")
    st_bed.fill(-6, 5, -5, 6, 5, -1, "oak_planks")
    st_bed.fill(-1, 1, -5, 1, 2, -5, "glass")
    st_bed.fill(-1, 0, -3, 1, 0, -2, "oak_slab_top")
    st_bed.set(-3, 0, -3, "bookshelf")
    st_bed.set(-3, 1, -3, "lantern")
    st_bed.set(4, 0, -3, "oak_planks")
    st_bed.set(4, 1, -3, "red_carpet")
    Stage.write_variant(sets_dir, "bedroom", st_bed.build_voxel("bedroom"), backdrop_seed=12)

    # Zone B: Suburban Neighborhood Street (early hustles, poster runs, viral street stunts)
    st_st = Stage(sky="day", fog_near=32, fog_far=115)
    st_st.set_ground(x0=10, x1=44, z0=-12, z1=16, path_z=(3, 7), path_block="dirt_path")
    st_st.add_trees([14, 18, 36, 40], z=-8, h=5)
    st_st.add_house(22, z0=-5, w=7, d=6, wall="oak_planks", roof="bricks", door="open")
    st_st.add_lamp(20, z=2, lit=True)
    st_st.add_lamp(31, z=2, lit=True)
    Stage.write_variant(sets_dir, "street", st_st.build_voxel("street"), backdrop_seed=24)

    # Zone C: Grand Challenge Studio / Breakout Arena (big prize vault + crowd stage)
    st_ar = Stage(sky="day", fog_near=34, fog_far=120)
    st_ar.set_ground(x0=52, x1=86, z0=-12, z1=16, path_z=(2, 8), path_block="smooth_stone")
    st_ar.fill(58, 0, -5, 76, 5, -4, "white_concrete")
    st_ar.fill(61, 1, -4, 73, 4, -4, "light_blue_glass")
    # Cash/trophy vault stack
    st_ar.fill(64, 0, -1, 69, 1, 0, "emerald_block")
    st_ar.fill(65, 2, -1, 68, 2, 0, "gold_block")
    Stage.write_variant(sets_dir, "arena", st_ar.build_voxel("arena"), backdrop_seed=36)

    spots = {
        "desk_chair": [0.4, 0.0, -0.8],
        "desk_top": [0.4, 1.0, -2.5],
        "street_mid": [25.0, 0.0, 4.6],
        "arena_stage": [67.0, 0.0, 4.8],
    }
    Stage.write_anchors(
        sets_dir,
        "bedroom",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["desk_chair"], "colead": spots["street_mid"]},
        shot_sets={"04": "street", "05": "arena", "06": "arena"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    sb = ShotBuilder("story-time", slug=proj_dir.name)
    # Detect optional fetched media in projects/<slug>/media/ so clean scaffolds build out of the box too
    mdir = proj_dir / "media"
    has_thumb = (mdir / "first_video.jpg").is_file() or (mdir / "first_video.png").is_file()
    thumb_file = "first_video.png" if (mdir / "first_video.png").is_file() else "first_video.jpg"

    # 01 HOOK: Young hero at DeskComputer late at night imagining what comes next
    sb.add_shot(
        "01",
        set_name="bedroom",
        cut=True,
        subject="hero",
        shot="three_quarter",
        azimuth=128,
        azimuth_to=112,
        elevation=10,
        elevation_to=5,
        fov=52,
        fov_to=46,
        figs={"hero": {"at": [0.4, 0.0, -1.0], "facing": 180, "look": [0.4, 1.3, -2.5]}},
        acts={"hero": [{"kind": "tap", "f": 4, "len": 46, "target": [0.4, 1.0, -2.5]},
                       {"kind": "expr", "f": 0, "expr": "excited"}]},
        raw={"computers": [{"at": [0.4, 1.0, -2.5], "facing": 0, "screen": "mc", "click": [[0, 0], [18, 1], [32, 0]]}],
             "worldMarks": [{"at": [0.4, 2.2, -1.0], "text": "12 SUBS", "color": "#ffd84d", "scale": 1.0, "from": 12}]},
    )

    # 02 EARLY UPLOADS + PIP CARD (replaces raw card automatically once fetch_media.py downloads media)
    sb.add_shot(
        "02",
        set_name="bedroom",
        subject="hero",
        shot="medium",
        azimuth=118,
        azimuth_to=102,
        figs={"hero": {"at": [0.4, 0.0, -1.0], "facing": 165, "look": [0.4, 1.3, -2.5]}},
        acts={"hero": [{"kind": "sigh", "f": 18, "len": 24},
                       {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"computers": [{"at": [0.4, 1.0, -2.5], "facing": 0, "screen": "mc"}]},
        media=[{"kind": "image", "src": thumb_file, "layout": "card", "pos": "top-right", "caption": "2012 UPLOAD", "label": "Early Channel"}] if has_thumb else None,
    )

    # 03 SPECULATIVE BEHIND-THE-SCENES RECREATION: late-night notebook & title brainstorm
    sb.add_shot(
        "03",
        set_name="bedroom",
        subject="hero",
        shot="over_shoulder",
        figs={"hero": {"walk": {"via": [[0.4, 0.0, -1.0], [0.4, 0.0, 0.2], [-2.2, 0.0, 0.2]], "frames": [4, 48]}, "facing": 85, "look": [-3.0, 1.0, -3.0]}},
        acts={"hero": [{"kind": "point", "f": 52, "target": [-3.0, 1.2, -3.0], "len": 22},
                       {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"computers": [{"at": [0.4, 1.0, -2.5], "facing": 0, "screen": "mc"}],
             "worldMarks": [{"at": [-2.2, 2.1, 0.2], "text": "19 VIEWS", "color": "#f87171", "scale": 1.0, "from": 8}]},
    )

    # 04 THE STRUGGLE / HARD VALLEY (Zone B Street): walking alone past doubting peers
    sb.add_shot(
        "04",
        set_name="street",
        cut=True,
        subject="two:hero,colead",
        shot="wide",
        figs={
            "hero": {"walk": {"via": [[21.0, 0.0, 4.6], [26.0, 0.0, 4.6]], "frames": [4, 58]}, "facing": -90, "look": [32.0, 1.2, 4.6]},
            "colead": {"at": [28.0, 0.0, 3.2], "facing": 25, "look": "hero"},
        },
        acts={"hero": [{"kind": "headDrop", "f": 18, "len": 28}, {"kind": "expr", "f": 0, "expr": "sad"}],
              "colead": [{"kind": "headShake", "f": 28, "len": 22}, {"kind": "expr", "f": 28, "expr": "angry"}]},
    )

    # 05 BREAKOUT TURNING POINT (Zone C Arena): milestone counter races past 1,000,000!
    sb.add_shot(
        "05",
        set_name="arena",
        cut=True,
        subject={"targets": ["hero", "fan1", "fan2"], "facing": 0},
        shot="wide",
        fov=54,
        fov_to=48,
        figs={
            "hero": {"at": [65.0, 0.0, 4.8], "facing": 0, "look": "cam"},
            "fan1": {"at": [61.5, 0.0, 4.0], "facing": -30, "look": "hero"},
            "fan2": {"at": [68.5, 0.0, 4.0], "facing": 30, "look": "hero"},
        },
        acts={"hero": [{"kind": "armsUp", "f": 18, "len": 28}, {"kind": "expr", "f": 18, "expr": "excited"}],
              "fan1": [{"kind": "wave", "f": 10, "len": 30}],
              "fan2": [{"kind": "wave", "f": 14, "len": 30}]},
        raw={"hud": [{"label": "SUBSCRIBERS", "keys": [[0, 12000], [45, 1000000]], "x": 6, "y": 9, "size": 64}],
             "bursts": [{"f": 38, "at": [66.5, 2.5, 0.0], "colors": ["#ffd84d", "#4ade80"]}]},
    )

    # 06 TODAY / LEGACY CLOSE: full stadium circle back to the same computer dream
    sb.add_shot(
        "06",
        set_name="arena",
        cut=True,
        subject="two:hero,colead",
        shot="three_quarter",
        figs={
            "hero": {"at": [65.5, 0.0, 4.8], "facing": -20, "look": "colead"},
            "colead": {"at": [68.2, 0.0, 4.8], "facing": 20, "look": "hero"},
        },
        acts={"hero": [{"kind": "thumbsUp", "f": 8, "len": 32}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "colead": [{"kind": "nod", "f": 12, "len": 26}, {"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "prize", "item": "emerald", "heldBy": "hero"}],
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    if not p.is_absolute():
        p = ROOT / "projects" / sys.argv[1]
    build_sets(p)
    build_autokey(p)
