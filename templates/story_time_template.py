#!/usr/bin/env python3
"""
Copy-paste runnable starter template for a `story-time` long-form (`16:9`, `1920x1080`) documentary story.
  - FACT-SAFE: every numeric label/text is a placeholder ("EARLY ERA", "TINY AUDIENCE"). Replace only with facts verified in RESEARCH-AND-MEDIA.md — never copy invented dates/views/subscriber counts.
  - Uses `prefabs` (`build_storytime_bedroom`, `build_organic_village`, `desk_computer_play`,
    `walk_path`, `villagers_dance_joy`, `storytime_media_overlay`, `build_cast`)
  - Desk on left side of room -> actor faces 3/4 sideways so +Z cameras NEVER hit walls/ceilings!
  - Neutral `DeskComputer` HUD (`Minecraft 1.21` / configurable) + multi-part `sub_shots` on >4s lines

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
from prefabs import (
    build_cast,
    build_organic_village,
    build_storytime_bedroom,
    desk_computer_play,
    villagers_dance_joy,
    walk_path,
)


def build_sets(proj_dir: Path) -> None:
    sets_dir = proj_dir / "sets"

    # Set 1: Cozy Creator Bedroom w/ Side Desk + Bookshelf + Morning Trees (100% clear +Z lane)
    st_bed, b_spots = build_storytime_bedroom(cx=0, z0=-5, desk_x=-2.0, desk_z=-0.5, sky="day")
    Stage.write_variant(sets_dir, "bedroom", st_bed.build_voxel("bedroom"), backdrop_seed=12)

    # Set 2: Organic Daytime Neighborhood (Friends & Doubters)
    st_st, s_spots = build_organic_village(fog_near=32, fog_far=120, sky="day", campfire=False)
    Stage.write_variant(sets_dir, "street", st_st.build_voxel("street"), backdrop_seed=34)

    # Set 3: Grand Emerald & Gold Milestone Arena
    st_ar = Stage(sky="day", fog_near=32, fog_far=120)
    st_ar.set_ground(x0=60, x1=100, z0=-14, z1=26, path_z=(1, 7), path_block="quartz_block")
    st_ar.fill(74, 0, -5, 86, 6, -4, "white_concrete")
    st_ar.fill(77, 0, -1, 83, 0, 1, "emerald_block")
    st_ar.fill(78, 0, 0, 82, 0, 0, "gold_block")
    st_ar.add_trees([64, 68, 92, 96], z=-10, h=5)
    Stage.write_variant(sets_dir, "arena", st_ar.build_voxel("arena"), backdrop_seed=56)

    spots = {
        "desk_chair": b_spots["actor_at_desk"],
        "desk_top": b_spots["desk_top"],
        "monitor_look": b_spots["monitor_look"],
        "bedroom_mid": b_spots["bedroom_mid"],
        "street_hero": s_spots["plaza"],
        "street_rival": [3.8, 0.0, 4.9],
        "arena_center": [80.0, 0.0, 4.2],
    }
    Stage.write_anchors(
        sets_dir,
        "bedroom",
        ["01", "02", "03", "04", "05", "06"],
        {"hero": spots["desk_chair"], "rival": spots["street_rival"], "colead": [77.6, 0.0, 4.4]},
        shot_sets={"04": "street", "05": "arena"},
    )
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    cast = build_cast({
        "hero": "story_creator",
        "colead": "story_colead",
        "rival": "story_rival",
    })
    sb = ShotBuilder("story-time", cast=cast, slug=proj_dir.name)
    desk_top = spots["desk_top"]
    chair = spots["desk_chair"]

    # 01 HOOK: Creator seated right of desk facing slightly SW (-X), cameras glide cleanly in +Z corridor!
    dc1 = desk_computer_play(desk_top, chair, chat_text="Minecraft 1.21", prompt_text="Uploading #01...", expr="excited")
    sb.add_shot(
        "01",
        set_name="bedroom",
        sub_shots=[
            {"shot": "three_quarter", "subject": "hero", "azimuth": -75, "azimuthTo": -55, "elevation": 8, "end": "mid"},
            {"shot": "hero", "subject": {"targets": ["hero", {"at": desk_top, "h": 0.9}]}, "azimuth": -42, "azimuthTo": -25, "elevation": 10},
        ],
        figs={"hero": dc1["fig"]},
        acts={"hero": dc1["acts"]},
        raw={
            "computers": [dc1["computer"]],
            "worldMarks": [{"at": [chair[0], 2.1, chair[2]], "text": "FIRST UPLOAD", "color": "#ffd84d", "scale": 1.0, "from": 10}],
        },
    )

    # 02 FIRST UPLOADS: Late-night editing & tiny audience (smooth +Z sweep)
    dc2 = desk_computer_play(desk_top, chair, chat_text="Minecraft 1.21", prompt_text="Uploading #02...", expr="neutral")
    sb.add_shot(
        "02",
        set_name="bedroom",
        sub_shots=[
            {"shot": "two_shot", "subject": {"targets": ["hero", {"at": desk_top, "h": 0.8}]}, "azimuth": -50, "azimuthTo": -70, "elevation": 9, "end": "mid"},
            {"shot": "hero", "subject": "hero", "azimuth": -80, "azimuthTo": -60, "elevation": 7},
        ],
        figs={"hero": dc2["fig"]},
        acts={"hero": [{"kind": "tap", "f": 4, "len": 40, "target": desk_top}, {"kind": "sigh", "f": 38, "len": 18}]},
        raw={
            "computers": [dc2["computer"]],
            "worldMarks": [{"at": [desk_top[0], 2.2, desk_top[2]], "text": "EARLY ERA", "color": "#38bdf8", "scale": 1.05, "from": 8}],
        },
    )

    # 03 OBSESSIVE STUDY: Stepping away across the bedroom while studying titles
    sb.add_shot(
        "03",
        set_name="bedroom",
        sub_shots=[
            {"shot": "wide", "subject": "hero", "azimuth": -18, "azimuthTo": 6, "elevation": 10, "end": "mid"},
            {"shot": "three_quarter", "subject": "hero", "azimuth": 12, "azimuthTo": 24, "elevation": 7},
        ],
        figs={"hero": walk_path(["prev", spots["bedroom_mid"]], speed=0.055, facing=20, look=spots["monitor_look"])},
        acts={"hero": [{"kind": "headDrop", "f": 28, "len": 20}, {"kind": "expr", "f": 18, "expr": "worried"}]},
        raw={
            "computers": [dc2["computer"]],
            "worldMarks": [{"at": [spots["bedroom_mid"][0], 2.2, spots["bedroom_mid"][2]], "text": "TINY AUDIENCE", "color": "#ffffff", "scale": 1.0, "from": 10}],
        },
    )

    # 04 THE STRUGGLE: Out on the neighborhood street as doubters laugh
    sb.add_shot(
        "04",
        set_name="street",
        cut=True,
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,rival", "azimuth": -18, "azimuthTo": 8, "elevation": 6, "end": "mid"},
            {"shot": "hero", "subject": "two:hero,rival", "azimuth": 14, "azimuthTo": 28, "elevation": 7},
        ],
        figs={
            "hero": walk_path([spots["street_hero"], [0.4, 0.0, 4.9]], speed=0.055, look="rival"),
            "rival": {"at": spots["street_rival"], "facing": 85, "look": "hero"},
        },
        acts={
            "rival": [{"kind": "point", "f": 12, "target": [0.8, 1.1, 4.9], "len": 26}, {"kind": "expr", "f": 10, "expr": "angry"}],
            "hero": [{"kind": "headDrop", "f": 18, "len": 24}, {"kind": "expr", "f": 16, "expr": "sad"}],
        },
        raw={"worldMarks": [{"at": [0.8, 2.5, 4.9], "text": "DOUBTED", "color": "#ef4444", "scale": 1.2, "from": 14}]},
    )

    # 05 BREAKTHROUGH: Arena milestone + animated celebration
    a_figs, a_acts = villagers_dance_joy({"hero": spots["arena_center"], "colead": [77.6, 0.0, 4.4]}, look_target="cam")
    sb.add_shot(
        "05",
        set_name="arena",
        cut=True,
        sub_shots=[
            {"shot": "hero", "subject": "hero", "azimuth": -22, "azimuthTo": 10, "elevation": 8, "end": "mid"},
            {"shot": "high_angle", "subject": "two:hero,colead", "azimuth": 14, "azimuthTo": -14, "elevation": 18},
        ],
        figs=a_figs,
        acts=a_acts,
        raw={"hud": [{"label": "MILESTONE", "keys": [[0, 0], [50, 100]], "x": 6, "y": 9, "size": 64}]},
    )

    # 06 PAYOFF CALLBACK: Full-circle back to creator typing warmly at his bedroom desk
    dc6 = desk_computer_play(desk_top, chair, chat_text="Minecraft 1.21", prompt_text="Still building", expr="happy")
    sb.add_shot(
        "06",
        set_name="bedroom",
        cut=True,
        sub_shots=[
            {"shot": "three_quarter", "subject": "hero", "azimuth": -72, "azimuthTo": -52, "elevation": 8, "end": "mid"},
            {"shot": "wide", "subject": {"targets": ["hero", {"at": desk_top, "h": 0.9}]}, "azimuth": -38, "azimuthTo": -20, "elevation": 10},
        ],
        figs={"hero": dc6["fig"]},
        acts={"hero": [{"kind": "tap", "f": 4, "len": 30, "target": desk_top}, {"kind": "wave", "f": 34, "len": 22}, {"kind": "expr", "f": 10, "expr": "happy"}]},
        raw={"computers": [dc6["computer"]]},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    slug = sys.argv[1] if len(sys.argv) > 1 else "story-time-demo"
    p = ROOT / "projects" / slug
    build_sets(p)
    build_autokey(p)
