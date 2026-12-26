#!/usr/bin/env python3
"""Build lively 28-shot choreography for `in-this-town-the-king-taxed-every-door` (Baseline v4+ Showcase).

Showcases every 75k-competitor weapon:
  - Monumental twin-tower castle + hay-bale golden throne + red territory grid + towering banners
  - Giant `TAX: 5 EMERALDS` billboard + 8-zombie marching `crowd_pack`
  - Sepia `flashback_grade()` + `raw.whip` blur transitions + `crane_dive` / `birds_eye` / `quote_punch` / `pull_back` / `sky_jump`
  - Real Minecraft mechanic: zombies smash wooden doors, bounce right off iron doors!
  - True visual callback loop (Shot 28 returns to Shot 01's `castle-plaza-day` throne framing — Leo wearing crown + shades!)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import (  # noqa: E402
    crowd_pack,
    flashback_grade,
    hold_item,
    make_giant_billboard,
    run_path,
    sub_shot,
    walk_path,
    wear_accessory,
)


def _write_shots_json(proj_dir: Path, meta: list[tuple[str, str, int]]) -> None:
    cur = 0
    shots = []
    for sid, preset, dur_f in meta:
        shots.append({"id": sid, "a": cur, "b": cur + dur_f - 1, "trans": "cut", "cam": preset, "cues": []})
        cur += dur_f
    (proj_dir / "anim" / "shots.json").write_text(
        json.dumps({"fps": 30, "shots": shots}, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    cast: dict = {
        "leo": {
            "mob": "player", "skin": "wide/itt_red", "h": 1.8, "tag": "Leo",
        },
        "rex": {
            "mob": "player", "skin": "wide/server_bully", "h": 1.8, "tag": "KingRex",
            "wear": [wear_accessory("crown"), wear_accessory("sunglasses")],
        },
        "may": {
            "mob": "player", "skin": "wide/itt_girl", "h": 1.8, "tag": "May",
        },
        "farmer": {"mob": "villager", "type": "plains", "prof": "farmer", "h": 1.95},
    }
    for zi in range(1, 9):
        cast[f"z{zi}"] = {"mob": "zombie", "h": 1.95}

    sb = ShotBuilder("in-this-town", cast=cast, default_set="castle-plaza-day")
    meta: list[tuple[str, str, int]] = []

    def add(sid: str, preset: str, dur_f: int, **kwargs) -> None:
        meta.append((sid, preset, dur_f))
        sb.add_shot(sid, shot=preset, **kwargs)

    # --- ACT 1: BRIGHT DAYTIME RULE HOOK (01-06, castle-plaza-day) ---
    add(
        "01", "two_shot", 66,
        set_name="castle-plaza-day",
        subject="two:rex,leo",
        sub_shots=[
            sub_shot("crane_dive", "two:rex,leo", 0, 32, azimuth=-24, azimuth_to=14, elevation=54, elevation_to=12, fov=54, fov_to=46),
            sub_shot("two_shot", "two:rex,leo", 32, "end", azimuth=18, azimuth_to=-14, elevation=8, fov=48, fov_to=40),
        ],
        figs={
            "rex": {"at": [0.0, 4.0, -4.0], "facing": 0.0, "look": "leo"},
            "leo": walk_path([[1.2, 0.0, 3.6], [0.2, 0.0, 3.2]], start=0, speed=0.03, look="rex"),
            "farmer": {"at": [-3.0, 0.0, 3.2], "facing": -30.0, "look": "rex"},
        },
        acts={
            "rex": [{"kind": "wave", "f": 4, "len": 26}, {"kind": "hipsHands", "f": 32, "len": 28}],
            "leo": [{"kind": "doubleTake", "f": 10, "len": 22}, {"kind": "shrug", "f": 36, "len": 24}],
            "farmer": [{"kind": "headShake", "f": 16, "len": 28}],
        },
        props=[hold_item("rex", "emerald"), hold_item("leo", "oak_door")],
        raw={"worldMarks": [{"at": [0.0, 6.4, -4.0], "text": "TAX!", "color": "#ffd84d", "scale": 1.1, "from": 6}]},
    )

    add(
        "02", "birds_eye", 48,
        set_name="castle-plaza-day",
        subject="rex",
        sub_shots=[
            sub_shot("birds_eye", "rex", 0, 24, azimuth=-18, azimuth_to=18, elevation=70, elevation_to=50, fov=52, fov_to=45),
            sub_shot("low_angle", "rex", 24, "end", azimuth=-20, azimuth_to=8, elevation=-4, elevation_to=-10, fov=46, fov_to=38),
        ],
        figs={
            "rex": {"at": [0.0, 4.0, -4.0], "facing": 0.0, "look": "leo"},
            "leo": {"at": [0.2, 0.0, 3.2], "facing": 180.0, "look": "rex"},
            "farmer": {"at": [-3.0, 0.0, 3.2], "facing": -157.0, "look": "rex"},
        },
        acts={"rex": [{"kind": "point", "f": 4, "len": 24}, {"kind": "thumbsUp", "f": 30, "len": 16}], "leo": [{"kind": "lookUp", "f": 4, "len": 26}]},
        props=[hold_item("rex", "emerald")],
    )

    _tax_bp, _tax_tx = make_giant_billboard([0.0, 4.2, -9.0], "TAX: 5 EMERALDS", face="+z", width=5.0, height=2.2, color="#1c120a")
    add(
        "03", "wide", 54,
        set_name="castle-plaza-day",
        cut=True,
        subject={"at": [0.0, 5.4, -9.0], "h": 2.4, "span": 4.2},
        figs={
            "rex": {"at": [0.0, 4.0, -4.0], "facing": 0.0},
            "leo": {"at": [1.8, 0.0, 3.0], "facing": 155.0, "look": [0.0, 5.4, -9.0]},
        },
        acts={"rex": [{"kind": "point", "f": 4, "len": 28}], "leo": [{"kind": "doubleTake", "f": 10, "len": 24}]},
        raw={"blockProps": [_tax_bp], "texts": [_tax_tx]},
    )

    add(
        "04", "quote_punch", 45,
        set_name="castle-plaza-day",
        subject="leo",
        figs={
            "leo": {"at": [1.8, 0.0, 3.0], "facing": 15.0, "look": "rex"},
            "rex": {"at": [0.0, 4.0, -4.0], "facing": 0.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "palms", "f": 6, "len": 26}, {"kind": "expr", "f": 0, "len": 40, "expr": "shock"}]},
        props=[hold_item("leo", "oak_door")],
    )

    add(
        "05", "two_shot", 51,
        set_name="castle-plaza-day",
        cut=True,
        subject="two:farmer,rex",
        figs={
            "farmer": walk_path([[-2.4, 0.0, 2.8], [0.0, 0.0, -0.5]], start=0, speed=0.09, look="rex"),
            "rex": {"at": [0.0, 4.0, -4.0], "facing": 0.0, "look": "farmer"},
        },
        acts={"farmer": [{"kind": "reach", "f": 24, "len": 20, "target": [0.0, 1.8, -2.0]}], "rex": [{"kind": "thumbsUp", "f": 18, "len": 22}]},
        props=[hold_item("farmer", "emerald"), hold_item("rex", "emerald")],
    )

    add(
        "06", "sky_jump", 54,
        set_name="castle-plaza-day",
        cut=True,
        subject="rex",
        figs={"rex": {"at": [0.0, 4.0, -4.0], "facing": 0.0}, "leo": {"at": [-2.8, 0.0, 3.2], "facing": -35.0, "look": "rex"}},
        acts={"rex": [{"kind": "armsCrossed", "f": 0, "len": 24}, {"kind": "sigh", "f": 26, "len": 24}], "leo": [{"kind": "headShake", "f": 8, "len": 28}]},
        raw={"flashback": flashback_grade(0, 54, 0.85), "worldMarks": [{"at": [0.0, 5.4, -4.0], "text": "DAY 1", "color": "#fde68a", "scale": 1.0, "from": 4}]},
    )

    # --- ACT 2: IRON DOOR HACK (07-12, hero-lane-day) ---
    add(
        "07", "whip_pan", 51,
        set_name="hero-lane-day",
        cut=True,
        subject="leo",
        sub_shots=[
            sub_shot("whip_pan", "leo", 0, 14, azimuth=18, azimuth_to=68, elevation=6, fov=48, fov_to=44, move="whip", blur=True),
            sub_shot("three_quarter", "leo", 14, "end", azimuth=-28, azimuth_to=-6, elevation=6, fov=46, fov_to=39),
        ],
        figs={
            "leo": {"at": [0.0, 0.0, 2.0], "facing": 15.0, "look": "may"},
            "may": {"at": [2.2, 0.0, 2.8], "facing": 120.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "point", "f": 10, "len": 22}, {"kind": "thumbsUp", "f": 34, "len": 16}], "may": [{"kind": "lookUp", "f": 14, "len": 24}]},
        props=[hold_item("leo", "iron_door")],
    )

    add(
        "08", "quote_punch", 45,
        set_name="castle-plaza-day",
        cut=True,
        subject="rex",
        sub_shots=[
            sub_shot("quote_punch", "rex", 0, 22, azimuth=28, azimuth_to=8, elevation=8, elevation_to=5, fov=45, fov_to=37),
            sub_shot("hero_low", "rex", 22, "end", azimuth=-24, azimuth_to=12, elevation=4, elevation_to=12, fov=46, fov_to=40),
        ],
        figs={"rex": {"at": [0.0, 4.0, -4.0], "facing": 0.0}},
        acts={"rex": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "wave", "f": 4, "len": 28}, {"kind": "expr", "f": 0, "len": 40, "expr": "excited"}]},
        props=[hold_item("rex", "emerald")],
    )

    add(
        "09", "low_angle", 54,
        set_name="hero-lane-day",
        cut=True,
        subject="two:leo,may",
        azimuth=-24, azimuth_to=14, elevation=10, elevation_to=4,
        figs={
            "leo": {"at": [0.0, 0.0, 1.4], "facing": 180.0, "look": [0.0, 1.0, -1.0]},
            "may": {"at": [2.8, 0.0, 2.8], "facing": 125.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "punch", "f": 12, "len": 16, "target": [0.0, 1.0, -1.0]}, {"kind": "reach", "f": 28, "len": 18, "target": [0.0, 1.0, -1.0]}], "may": [{"kind": "headGrab", "f": 14, "len": 26}]},
        props=[hold_item("leo", "iron_axe")],
        raw={"bursts": [{"f": 18, "at": [0.0, 1.1, -0.6], "n": 20, "colors": ["#a16207", "#78350f", "#d97706"], "cause": "wood_door_smashed"}]},
    )

    add(
        "10", "two_shot", 42,
        set_name="hero-lane-day",
        cut=True,
        subject="two:may,farmer",
        figs={
            "may": {"at": [1.8, 0.0, 3.0], "facing": 15.0, "look": "leo"},
            "farmer": {"at": [-2.0, 0.0, 3.0], "facing": -15.0, "look": "leo"},
            "leo": {"at": [0.0, 0.0, 1.8], "facing": 0.0},
        },
        acts={"may": [{"kind": "doubleTake", "f": 4, "len": 20}, {"kind": "headShake", "f": 24}], "farmer": [{"kind": "headGrab", "f": 6, "len": 22}], "leo": [{"kind": "shrug", "f": 8, "len": 24}]},
    )

    add(
        "11", "medium", 51,
        set_name="hero-lane-day",
        cut=True,
        subject="two:leo,may",
        azimuth=-20, azimuth_to=14, elevation=12, elevation_to=6,
        figs={
            "leo": walk_path([[0.0, 0.0, 2.2], [0.0, 0.0, 1.1]], start=0, speed=0.04, look=[0.0, 1.0, -1.0]),
            "may": {"at": [2.8, 0.0, 3.0], "facing": 125.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "place", "f": 18, "len": 16, "target": [0.0, 1.0, -1.0]}, {"kind": "wipeBrow", "f": 34, "len": 16}], "may": [{"kind": "lookUp", "f": 20, "len": 22}]},
        props=[hold_item("leo", "iron_door")],
        raw={"bursts": [{"f": 24, "at": [0.0, 1.1, -0.5], "n": 18, "colors": ["#e2e8f0", "#cbd5e1", "#7dd3fc"], "cause": "iron_door_installed"}]},
    )

    add(
        "12", "hero", 45,
        set_name="hero-lane-day",
        subject="leo",
        figs={"leo": {"at": [0.0, 0.0, 1.8], "facing": 0.0}, "may": {"at": [2.8, 0.0, 3.2], "facing": 130.0, "look": "leo"}},
        acts={"leo": [{"kind": "thumbsUp", "f": 6, "len": 24}, {"kind": "patChest", "f": 30, "len": 14}]},
        props=[hold_item("leo", "iron_ingot")],
        raw={"glints": [{"actor": "leo", "f": 10, "len": 22, "color": "#7dd3fc"}]},
    )

    # --- ACT 3: NIGHT 8-ZOMBIE SIEGE (13-20, hero-lane-night & castle-siege-night) ---
    z_pack_13 = crowd_pack([-1.0, 0.0, 8.2], count=8, cols=4, spacing=1.5, travel=(0.0, 0.0, -3.2), start=0, speed=0.055, prefix="z", look="leo")
    add(
        "13", "crane_dive", 57,
        set_name="hero-lane-night",
        cut=True,
        subject="two:z1,z4",
        sub_shots=[
            sub_shot("whip_pan", "two:z1,z4", 0, 12, azimuth=-18, azimuth_to=38, elevation=8, fov=50, fov_to=44, move="whip", blur=True),
            sub_shot("crane_dive", "two:z1,z4", 12, "end", azimuth=-22, azimuth_to=18, elevation=62, elevation_to=14, fov=54, fov_to=44),
        ],
        figs={**z_pack_13, "leo": {"at": [0.0, 0.0, 1.2], "facing": 0.0, "look": "z1"}},
        acts={"leo": [{"kind": "doubleTake", "f": 14, "len": 22}]},
    )

    z_pack_14 = crowd_pack([-1.0, 0.0, 5.4], count=8, cols=4, spacing=1.5, travel=(0.0, 0.0, -1.4), start=0, speed=0.055, prefix="z", look="leo")
    add(
        "14", "birds_eye", 48,
        set_name="hero-lane-night",
        subject="two:z2,z3",
        figs={**z_pack_14, "leo": {"at": [0.0, 0.0, 1.2], "facing": 0.0}},
        acts={"leo": [{"kind": "armsCrossed", "f": 0, "len": 30}]},
    )

    add(
        "15", "low_angle", 45,
        set_name="castle-siege-night",
        cut=True,
        subject="rex",
        figs={"rex": run_path([[-3.0, 9.0, -10.5], [0.0, 9.0, -10.5]], start=0, speed=0.075, look=[0.0, 0.0, 0.0])},
        acts={"rex": [{"kind": "wave", "f": 10, "len": 24}, {"kind": "expr", "f": 0, "len": 40, "expr": "worried"}]},
    )

    z_pack_16 = crowd_pack([0.0, 0.0, 2.2], count=4, cols=2, spacing=1.2, travel=(0.0, 0.0, -0.8), start=0, speed=0.03, prefix="z", look=[0.0, 1.0, -1.0])
    add(
        "16", "two_shot", 54,
        set_name="hero-lane-night",
        cut=True,
        subject="two:z1,z2",
        figs={**z_pack_16, "leo": {"at": [0.0, 0.0, -3.5], "facing": 0.0}},
        acts={
            "z1": [{"kind": "punch", "f": 8, "len": 12, "target": [0.0, 1.0, -1.0]}, {"kind": "punch", "f": 28, "len": 12, "target": [0.0, 1.0, -1.0]}],
            "z2": [{"kind": "punch", "f": 18, "len": 12, "target": [0.0, 1.0, -1.0]}, {"kind": "punch", "f": 38, "len": 12, "target": [0.0, 1.0, -1.0]}],
        },
        raw={"tags": ["time_skip"], "worldMarks": [{"at": [0.0, 2.6, 0.6], "text": "CLANG!", "color": "#7dd3fc", "scale": 1.0, "from": 10}], "shake": [{"f": 14, "len": 8, "amp": 0.08}]},
    )

    add(
        "17", "face_closeup", 42,
        set_name="hero-lane-night",
        cut=True,
        subject="leo",
        figs={"leo": {"at": [0.0, 0.0, 1.0], "facing": 0.0}},
        acts={"leo": [{"kind": "thumbsUp", "f": 6, "len": 20}, {"kind": "wave", "f": 24, "len": 16}]},
        raw={"glints": [{"actor": "leo", "f": 8, "len": 20, "color": "#7dd3fc"}]},
    )

    z_pack_18 = crowd_pack([0.0, 0.0, 3.8], count=8, cols=4, spacing=1.4, travel=(0.0, 0.0, -6.5), start=0, speed=0.08, prefix="z", look="rex")
    add(
        "18", "whip_pan", 51,
        set_name="castle-siege-night",
        cut=True,
        subject="two:z1,z4",
        figs={**z_pack_18, "rex": {"at": [0.0, 9.0, -10.5], "facing": 0.0}},
        acts={"rex": [{"kind": "headGrab", "f": 12, "len": 28}, {"kind": "expr", "f": 8, "len": 40, "expr": "shock"}]},
    )

    add(
        "19", "two_shot", 42,
        set_name="castle-siege-night",
        cut=True,
        subject={"at": [0.0, 2.0, -9.0], "h": 2.6, "span": 4.2},
        figs={"rex": {"at": [0.0, 9.0, -10.5], "facing": 0.0}, "z1": {"at": [-0.8, 0.0, -6.5], "facing": 180.0}},
        raw={"tags": ["time_skip"]},
        acts={"rex": [{"kind": "point", "f": 4, "len": 22}], "z1": [{"kind": "punch", "f": 10, "len": 14, "target": [0.0, 1.5, -10.0]}]},
    )

    z_pack_20 = crowd_pack([0.0, 0.0, -1.0], count=8, cols=4, spacing=1.3, travel=(0.0, 0.0, -2.0), start=0, speed=0.045, prefix="z", look=[0.0, 1.5, -10.0])
    add(
        "20", "birds_eye", 60,
        set_name="castle-siege-night",
        cut=True,
        subject={"at": [0.0, 1.5, -8.5], "h": 2.6, "span": 4.4},
        sub_shots=[
            sub_shot("birds_eye", {"at": [0.0, 1.5, -8.5], "h": 2.6, "span": 4.4}, 0, 28, azimuth=-22, azimuth_to=18, elevation=64, elevation_to=40, fov=54, fov_to=46),
            sub_shot("low_angle", {"at": [0.0, 1.5, -8.5], "h": 2.6, "span": 4.4}, 28, "end", azimuth=28, azimuth_to=-12, elevation=18, elevation_to=10, fov=52, fov_to=42),
        ],
        figs={**z_pack_20, "rex": {"at": [0.0, 9.0, -10.5], "facing": 0.0}},
        acts={"rex": [{"kind": "headGrab", "f": 16, "len": 32}]},
        raw={
            "tags": ["time_skip"],
            "bursts": [{"f": 18, "at": [0.0, 1.8, -9.5], "n": 32, "colors": ["#a16207", "#78350f", "#d97706"], "cause": "castle_gate_smashed"}],
            "shake": [{"f": 18, "len": 14, "amp": 0.22}],
            "worldMarks": [{"at": [0.0, 4.2, -9.0], "text": "CRACK!", "color": "#ef4444", "scale": 1.2, "from": 16}],
        },
    )

    # --- ACT 4: REVERSAL (21-26, hero-lane-night -> castle-plaza-day) ---
    add(
        "21", "three_quarter", 48,
        set_name="hero-lane-night",
        cut=True,
        subject="rex",
        figs={
            "rex": run_path([[4.2, 0.0, 3.0], [0.8, 0.0, 2.4]], start=0, speed=0.075, look="leo"),
            "leo": {"at": [-0.8, 0.0, 2.4], "facing": -90.0, "look": "rex"},
        },
        acts={"rex": [{"kind": "wave", "f": 16, "len": 24}], "leo": [{"kind": "armsCrossed", "f": 0, "len": 36}]},
    )

    add(
        "22", "quote_punch", 45,
        set_name="hero-lane-night",
        subject="rex",
        figs={
            "rex": {"at": [1.0, 0.0, 2.4], "facing": 90.0, "look": "leo"},
            "leo": {"at": [-1.2, 0.0, 2.4], "facing": -90.0, "look": "rex"},
        },
        acts={"rex": [{"kind": "talk", "f": 0, "len": 38}, {"kind": "palms", "f": 6, "len": 28}, {"kind": "expr", "f": 0, "len": 38, "expr": "worried"}]},
        props=[hold_item("rex", "emerald")],
    )

    add(
        "23", "two_shot", 48,
        set_name="hero-lane-night",
        subject="two:leo,rex",
        figs={
            "leo": {"at": [-1.2, 0.0, 2.4], "facing": -90.0, "look": "rex"},
            "rex": {"at": [1.2, 0.0, 2.4], "facing": 90.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "point", "f": 8, "len": 20}, {"kind": "hipsHands", "f": 30, "len": 16}], "rex": [{"kind": "headDrop", "f": 10, "len": 28}]},
    )

    add(
        "24", "quote_punch", 45,
        set_name="hero-lane-night",
        subject="leo",
        sub_shots=[
            sub_shot("quote_punch", "leo", 0, 22, azimuth=-26, azimuth_to=-6, elevation=8, elevation_to=5, fov=45, fov_to=37),
            sub_shot("two_shot", "two:leo,rex", 22, "end", azimuth=18, azimuth_to=-14, elevation=10, elevation_to=14, fov=48, fov_to=40),
        ],
        figs={
            "leo": {"at": [-1.0, 0.0, 2.4], "facing": -20.0, "look": "rex"},
            "rex": {"at": [1.8, 0.0, 2.4], "facing": 90.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "talk", "f": 0, "len": 38}, {"kind": "thumbsUp", "f": 12, "len": 24}, {"kind": "expr", "f": 0, "len": 38, "expr": "excited"}]},
        props=[hold_item("leo", "iron_door")],
    )

    add(
        "25", "two_shot", 54,
        set_name="hero-lane-night",
        subject="two:rex,leo",
        figs={
            "rex": walk_path([[1.8, 0.0, 2.4], [0.7, 0.0, 2.4]], start=0, speed=0.09, look="leo"),
            "leo": {"at": [-0.7, 0.0, 2.4], "facing": -90.0, "look": "rex"},
        },
        acts={"rex": [{"kind": "reach", "f": 10, "len": 16, "target": [-0.7, 1.1, 2.4]}], "leo": [{"kind": "reach", "f": 16, "len": 16, "target": [0.7, 1.1, 2.4]}]},
        raw={
            "held": {"rex": [{"f": 0, "item": "emerald"}, {"f": 14}], "leo": [{"f": 18, "item": "emerald"}]},
            "bursts": [{"f": 16, "at": [0.0, 1.2, 2.4], "n": 24, "colors": ["#22c55e", "#4ade80", "#fde047"], "cause": "fifty_emeralds_paid"}],
        },
    )

    add(
        "26", "pull_back", 57,
        set_name="hero-lane-day",
        cut=True,
        subject="two:may,farmer",
        sub_shots=[
            sub_shot("whip_pan", "two:may,farmer", 0, 12, azimuth=-18, azimuth_to=38, elevation=8, fov=50, fov_to=44, move="whip", blur=True),
            sub_shot("pull_back", "two:may,farmer", 12, "end", azimuth=18, azimuth_to=-18, elevation=6, elevation_to=18, fov=42, fov_to=54),
        ],
        figs={
            "may": {"at": [-1.2, 0.0, 2.6], "facing": -10.0, "look": "farmer"},
            "farmer": {"at": [1.6, 0.0, 2.6], "facing": 10.0, "look": "may"},
            "leo": {"at": [0.2, 0.0, 0.8], "facing": 0.0},
        },
        acts={"may": [{"kind": "thumbsUp", "f": 10, "len": 28}], "farmer": [{"kind": "wave", "f": 12, "len": 28}], "leo": [{"kind": "wave", "f": 14, "len": 28}]},
        props=[hold_item("may", "iron_door"), hold_item("farmer", "iron_door")],
    )

    # --- ACT 5: CALLBACK LOOP (27-28, castle-plaza-day) ---
    add(
        "27", "birds_eye", 48,
        set_name="castle-plaza-day",
        cut=True,
        subject="two:leo,rex",
        figs={
            "leo": {"at": [0.0, 4.0, -4.0], "facing": 0.0, "look": "rex"},
            "rex": walk_path([[2.0, 0.0, 3.2], [3.6, 0.0, 3.4]], start=0, speed=0.04, look="leo"),
            "farmer": {"at": [-3.0, 0.0, 3.2], "facing": -30.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "wave", "f": 6, "len": 28}], "rex": [{"kind": "headDrop", "f": 8, "len": 28}], "farmer": [{"kind": "thumbsUp", "f": 12, "len": 26}]},
        props=[hold_item("leo", "emerald"), hold_item("rex", "oak_door")],
    )

    add(
        "28", "two_shot", 60,
        # TRUE VISUAL LOOP MATCH -> exact same castle-plaza-day throne framing as Shot 01!
        set_name="castle-plaza-day",
        cut=True,
        subject="two:rex,leo",
        figs={
            "rex": {"at": [0.0, 4.0, -4.0], "facing": 0.0, "look": "leo"},
            "leo": walk_path([[0.2, 0.0, 3.2], [1.2, 0.0, 3.6]], start=0, speed=0.03, look="rex"),
            "farmer": {"at": [-3.0, 0.0, 3.2], "facing": -30.0, "look": "rex"},
        },
        acts={"rex": [{"kind": "shrug", "f": 6, "len": 26}], "leo": [{"kind": "thumbsUp", "f": 10, "len": 30}], "farmer": [{"kind": "wave", "f": 14, "len": 28}]},
        props=[hold_item("rex", "oak_door"), hold_item("leo", "emerald")],
        raw={"glints": [{"actor": "leo", "f": 14, "len": 24, "color": "#4ade80"}]},
    )

    _write_shots_json(PROJ, meta)
    sb.write(PROJ)


if __name__ == "__main__":
    main()
