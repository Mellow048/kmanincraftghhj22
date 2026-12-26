#!/usr/bin/env python3
"""Build crisp 24-shot choreography (4x6 distinct acts, ZERO zone camp, 3 clean cuts!) for `in-this-town-every-lie-shrinks-your-house`."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import (  # noqa: E402
    chat_bubble,
    flashback_grade,
    hold_item,
    item_rain_burst,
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


def _bb(at, text: str, width: float = 4.6, height: float = 2.2) -> tuple[list[dict], list[dict]]:
    bp, tx = make_giant_billboard(at, text, width=width, height=height)
    return [bp], [tx]


def main() -> None:
    cast: dict = {
        "nico": {"mob": "player", "skin": "wide/itt_red", "h": 1.8, "tag": "Nico"},
        "vex": {
            "mob": "player", "skin": "wide/server_bully", "h": 1.8, "tag": "MayorVex",
            "wear": [wear_accessory("crown"), wear_accessory("sunglasses")],
        },
        "tessa": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8, "tag": "Tessa"},
        "butcher": {"mob": "villager", "type": "plains", "prof": "butcher", "h": 1.95},
        "golem": {"mob": "iron_golem", "h": 2.7},
    }
    sb = ShotBuilder("in-this-town", cast=cast, default_set="mayor-plaza-box")
    meta: list[tuple[str, str, int]] = []
    anchors_by_shot: dict[str, str] = {}
    prev_set_name = None
    last_pos: dict[str, list[float]] = {}

    def add(sid: str, preset: str, dur_f: int, **kwargs) -> None:
        nonlocal prev_set_name, last_pos
        sn = kwargs.get("set_name", "mayor-plaza-box")
        figs = dict(kwargs.get("figs") or {})
        new_pos: dict[str, list[float]] = {}
        if not kwargs.get("cut") and prev_set_name == sn:
            for a_id in list(last_pos.keys()):
                if a_id not in figs:
                    figs[a_id] = {"at": "prev"}
        for a_id, cfg in figs.items():
            if isinstance(cfg, dict):
                if "walk" in cfg and isinstance(cfg["walk"], dict) and cfg["walk"].get("via"):
                    end_pt = cfg["walk"]["via"][-1]
                    if isinstance(end_pt, list):
                        new_pos[a_id] = list(end_pt)
                elif cfg.get("at") == "prev" and a_id in last_pos:
                    new_pos[a_id] = list(last_pos[a_id])
                elif isinstance(cfg.get("at"), list):
                    new_pos[a_id] = list(cfg["at"])
        kwargs["figs"] = figs
        meta.append((sid, preset, dur_f))
        anchors_by_shot[sid] = sn
        if sid in ['15'] and not kwargs.get("sub_shots"):
            _subj = kwargs.get("subject", "hero")
            kwargs["sub_shots"] = [
                sub_shot(preset, _subj, 0, max(16, int(dur_f // 2)), azimuth=-20, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
                sub_shot("birds_eye" if preset != "birds_eye" else "two_shot", _subj, max(16, int(dur_f // 2)), "end", azimuth=18, azimuth_to=-16, elevation=34 if preset != "birds_eye" else 12, elevation_to=14, fov=46, fov_to=38),
            ]
        sb.add_shot(sid, shot=preset, **kwargs)
        prev_set_name = sn
        last_pos = new_pos

    bp14, tx14 = _bb([2.0, 4.9, -4.5], "LIES: 14")
    bp0, tx0 = _bb([0.0, 5.4, -3.5], "LIES: 0!")

    # --- ACT 1: BRIGHT DAYTIME RULE HOOK (01-06, mayor-plaza-box) ---
    add("01", "wide", 64, set_name="mayor-plaza-box", subject="two:vex,nico",
        sub_shots=[
            sub_shot("crane_dive", "two:vex,nico", 0, 30, azimuth=-24, azimuth_to=14, elevation=54, elevation_to=12, fov=56, fov_to=46),
            sub_shot("two_shot", "two:vex,nico", 30, "end", azimuth=16, azimuth_to=-14, elevation=8, fov=48, fov_to=40),
        ],
        figs={
            "vex": walk_path([[2.2, 0.0, 0.8], [1.8, 0.0, 1.4]], start=0, speed=0.04, look="nico"),
            "nico": walk_path([[-3.0, 0.0, 3.6], [-2.2, 0.0, 3.4]], start=0, speed=0.04, look="vex"),
            "tessa": {"at": [-0.4, 0.0, 4.6], "facing": 20.0, "look": "vex"},
            "butcher": {"at": [4.0, 0.0, 3.4], "facing": -30.0, "look": "vex"},
        },
        acts={"vex": [{"kind": "wave", "f": 10, "len": 28}], "nico": [{"kind": "nod", "f": 20, "len": 22}]},
        props=[hold_item("vex", "emerald"), hold_item("nico", "book")],
        raw={"blockProps": bp14, "texts": tx14})

    add("02", "birds_eye", 46, set_name="mayor-plaza-box", subject="two:vex,tessa",
        azimuth=24, azimuth_to=-20, elevation=42, elevation_to=16, fov=56, fov_to=44,
        figs={
            "vex": {"at": "prev", "look": "tessa"},
            "tessa": {"at": [-0.6, 0.0, 4.2], "facing": 60.0, "look": "vex"},
        },
        acts={"vex": [{"kind": "shrug", "f": 8, "len": 26}]},
        props=[hold_item("vex", "emerald")],
        raw={"blockProps": bp14, "texts": tx14})

    add("03", "quote_punch", 52, set_name="mayor-plaza-box", subject="vex",
        azimuth=26, azimuth_to=-8, elevation=2, elevation_to=6, fov=40, fov_to=34,
        figs={
            "vex": walk_path([[1.8, 0.0, 1.4], [1.6, 0.0, 2.0]], start=0, speed=0.04, look="nico"),
        },
        acts={"vex": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "thumbsUp", "f": 12, "len": 24}]},
        props=[hold_item("vex", "emerald")],
        raw={"worldMarks": [chat_bubble([1.6, 0.0, 2.0], "HUGE MANSION!", f=4)], "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    add("04", "two_shot", 48, set_name="mayor-plaza-box", subject="two:vex,nico",
        azimuth=-22, azimuth_to=22, elevation=10, elevation_to=22, fov=52, fov_to=42,
        figs={
            "vex": walk_path([[1.6, 0.0, 2.0], [1.8, 0.0, 1.2]], start=0, speed=0.04, look="nico") | {"facing": 67.0},
            "nico": {"at": "prev", "look": "vex"},
        },
        acts={"vex": [{"kind": "headDrop", "f": 10, "len": 28}], "nico": [{"kind": "point", "f": 14, "len": 24}]},
        raw={"blockProps": bp14, "texts": tx14, "bursts": [{"f": 18, "kind": "dust", "at": [2.2, 2.2, -1.5], "n": 18, "color": "#8B5A2B"}]})

    add("05", "closeup", 48, set_name="mayor-plaza-box", subject="tessa",
        azimuth=-24, azimuth_to=12, elevation=8, elevation_to=2, fov=40, fov_to=34,
        figs={
            "tessa": walk_path([[-0.8, 0.0, 3.8], [-0.4, 0.0, 3.4]], start=0, speed=0.03, look="vex"),
        },
        acts={"tessa": [{"kind": "doubleTake", "f": 8, "len": 28}]},
        props=[hold_item("tessa", "bread")],
        raw={"eyelids": [[0, 0.0], [10, 0.94], [28, 0.94], [44, 0.0]]})

    add("06", "quote_punch", 52, set_name="mayor-plaza-box", subject="tessa",
        azimuth=24, azimuth_to=-6, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={
            "tessa": walk_path([[-0.4, 0.0, 3.4], [0.2, 0.0, 3.6]], start=0, speed=0.04, look="butcher"),
        },
        acts={"tessa": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "shrug", "f": 14, "len": 24}]},
        props=[hold_item("tessa", "bread")],
        raw={"worldMarks": [chat_bubble([0.2, 0.0, 3.6], "WHERE'S STAIRS?", f=4)]})

    # --- ACT 2: NIGHT STEALTH & BUST (07-12, shrink-street-night, cut #1) ---
    add("07", "wide", 56, set_name="shrink-street-night", cut=True, subject="vex",
        sub_shots=[
            sub_shot("birds_eye", "vex", 0, 28, azimuth=-26, azimuth_to=14, elevation=44, elevation_to=20, fov=56, fov_to=44, headroom=0.30),
            sub_shot("follow_cam", "vex", 28, "end", azimuth=20, azimuth_to=-12, elevation=10, fov=46, fov_to=40, headroom=0.26),
        ],
        figs={
            "vex": walk_path([[3.6, 0.0, 3.0], [-0.8, 0.0, 1.6]], start=0, speed=0.07, sneak=True),
            "golem": {"at": [4.4, 0.0, 2.2], "facing": -30.0, "look": "vex"},
            "tessa": {"at": [-4.4, 0.0, 3.2], "facing": 35.0, "look": "vex"},
            "butcher": {"at": [4.2, 0.0, 2.8], "facing": 32.0, "look": "vex"},
        },
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("08", "closeup", 52, set_name="shrink-street-night", subject="vex",
        azimuth=-24, azimuth_to=14, elevation=11, elevation_to=16, fov=44, fov_to=35,
        figs={
            "vex": walk_path([[-0.8, 0.0, 1.6], [-1.6, 0.0, 0.8]], start=0, speed=0.04, look="tessa"),
        },
        acts={"vex": [{"kind": "reach", "f": 10, "len": 22}, {"kind": "swing", "f": 28, "len": 16}]},
        props=[hold_item("vex", "emerald")],
        raw={"chests": [{"at": [-2, 0, -1], "face": "+z", "open": [[0, 0.0], [10, 0.9], [46, 0.9], [52, 0.0]]}]})

    add("09", "hero_low", 54, set_name="shrink-street-night", subject="two:golem,vex",
        azimuth=28, azimuth_to=-14, elevation=2, elevation_to=12, fov=50, fov_to=40,
        figs={
            "golem": walk_path([[4.4, 0.0, 2.2], [1.2, 0.0, 1.8]], start=0, speed=0.055, look="vex"),
            "vex": {"at": "prev", "facing": 90.0},
        },
        acts={"vex": [{"kind": "wave", "f": 16, "len": 26}]},
        props=[hold_item("vex", "emerald")])

    add("10", "two_shot", 48, set_name="shrink-street-night", subject="two:vex,golem",
        azimuth=-18, azimuth_to=22, elevation=10, elevation_to=20, fov=46, fov_to=38,
        figs={
            "vex": walk_path([[-1.6, 0.0, 0.8], [-0.8, 0.0, 1.4]], start=0, speed=0.04, look="golem"),
            "golem": {"at": "prev", "look": "vex"},
        },
        acts={"vex": [{"kind": "headDrop", "f": 8, "len": 28}]},
        raw={"shake": [[10, 0.25], [22, 0.0]], "worldMarks": [chat_bubble([-0.8, 0.0, 1.4], "CREAK!", f=10)]})

    add("11", "low_angle", 54, set_name="shrink-street-night", subject="two:vex,golem",
        azimuth=-26, azimuth_to=16, elevation=11, elevation_to=16, fov=48, fov_to=40,
        figs={
            "vex": walk_path([[-0.8, 0.0, 1.4], [-1.8, 0.0, 2.0]], start=12, speed=0.05, look="golem"),
            "golem": walk_path([[1.2, 0.0, 1.8], [0.6, 0.0, 1.8]], start=0, speed=0.03, look="vex"),
        },
        acts={"vex": [{"kind": "swing", "f": 6, "len": 14}]},
        raw={"items": item_rain_burst("emerald", (-0.8, 2.2, 2.4), count=8, spread=1.2, f=14, stagger=2, land_y=0.2),
             "bursts": [{"f": 14, "kind": "sparkle", "at": [-0.8, 1.0, 2.4], "n": 18, "color": "#2ECC71"}]})

    add("12", "high_angle", 48, set_name="shrink-street-night", subject="two:tessa,butcher",
        azimuth=20, azimuth_to=-18, elevation=18, elevation_to=10, fov=56, fov_to=44,
        figs={
            "tessa": walk_path([[-4.4, 0.0, 3.2], [-3.2, 0.0, 3.0]], start=0, speed=0.04, look="vex"),
            "butcher": walk_path([[4.2, 0.0, 2.8], [3.2, 0.0, 2.8]], start=0, speed=0.04, look="vex"),
        },
        acts={"vex": [{"kind": "headDrop", "f": 8, "len": 28}], "tessa": [{"kind": "shrug", "f": 12, "len": 26}]})

    # --- ACT 3: SUNLIT TRUTH COURT (13-18, truth-court-day, cut #2) ---
    add("13", "wide", 58, set_name="truth-court-day", cut=True, subject="two:nico,vex",
        sub_shots=[
            sub_shot("crane_dive", "two:nico,vex", 0, 28, azimuth=-28, azimuth_to=14, elevation=50, elevation_to=14, fov=56, fov_to=45),
            sub_shot("two_shot", "two:nico,vex", 28, "end", azimuth=16, azimuth_to=-14, elevation=10, fov=46, fov_to=39),
        ],
        figs={
            "nico": {"at": [-2.0, 0.0, 3.2], "facing": 20.0, "look": "vex"},
            "vex": {"at": [1.6, 0.0, 2.8], "facing": 80.0, "look": "nico"},
            "tessa": {"at": [-3.8, 0.0, 2.6], "facing": 30.0, "look": "vex"},
            "butcher": {"at": [3.8, 0.0, 2.6], "facing": -30.0, "look": "vex"},
        },
        acts={"nico": [{"kind": "point", "f": 8, "len": 24}], "vex": [{"kind": "headDrop", "f": 10, "len": 26}]},
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("14", "pull_back", 56, set_name="truth-court-day", subject="two:nico,vex",
        sub_shots=[
            sub_shot("two_shot", "two:nico,vex", 0, 28, azimuth=-22, azimuth_to=12, elevation=10, elevation_to=16, fov=46, fov_to=40),
            sub_shot("pull_back", "two:nico,vex", 28, "end", azimuth=14, azimuth_to=-18, elevation=18, elevation_to=30, fov=44, fov_to=56),
        ],
        figs={
            "nico": {"at": [-2.0, 0.0, 3.2], "facing": -30.0, "look": "vex"},
            "vex": {"at": "prev", "facing": 60.0, "look": "nico"},
        },
        acts={"nico": [{"kind": "swing", "f": 10, "len": 14}, {"kind": "point", "f": 24, "len": 26}]},
        props=[hold_item("nico", "book")],
        raw={"bursts": [{"f": 18, "kind": "sparkle", "at": [-1.0, 1.8, 2.0], "n": 14, "color": "#FFFFFF"}]})

    add("15", "two_shot", 48, set_name="truth-court-day", subject="two:vex,nico",
        azimuth=22, azimuth_to=-18, elevation=14, elevation_to=22, fov=48, fov_to=41,
        figs={"vex": {"at": "prev", "look": "nico"}},
        acts={"vex": [{"kind": "shrug", "f": 10, "len": 26}]},
        props=[hold_item("nico", "book")])

    add("16", "over_shoulder", 58, set_name="truth-court-day", subject="two:vex,nico",
        azimuth=-20, azimuth_to=14, elevation=8, elevation_to=2, fov=46, fov_to=38,
        figs={
            "vex": {"at": [0.8, 0.0, 2.2], "facing": 70.0, "look": "nico"},
            "nico": {"at": [-2.0, 0.0, 3.2], "facing": -30.0, "look": "vex"},
        },
        acts={"vex": [{"kind": "headDrop", "f": 18, "len": 32}]})

    add("17", "quote_punch", 52, set_name="truth-court-day", subject="vex",
        azimuth=28, azimuth_to=-6, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"vex": {"at": "prev", "look": "nico"}},
        acts={"vex": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "wave", "f": 12, "len": 26}]},
        raw={"worldMarks": [chat_bubble([0.4, 0.0, 2.2], "I DID IT!", f=4)], "whip": [{"f": 0, "dir": -1, "dur": 6}]})

    add("18", "birds_eye", 46, set_name="truth-court-day", subject="two:vex,nico",
        azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={
            "tessa": walk_path([[-3.8, 0.0, 2.6], [-2.8, 0.0, 2.4]], start=0, speed=0.04, look="vex"),
        },
        acts={"vex": [{"kind": "nod", "f": 10, "len": 24}], "tessa": [{"kind": "wave", "f": 14, "len": 24}]})

    # --- ACT 4: RESTORED 3-STORY MANOR + FLASHBACK + LOOP (19-24, mayor-plaza-manor, cut #3) ---
    add("19", "pull_back", 60, set_name="mayor-plaza-manor", cut=True, subject="two:vex,nico",
        sub_shots=[
            sub_shot("two_shot", "two:vex,nico", 0, 28, azimuth=-22, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
            sub_shot("pull_back", "two:vex,nico", 28, "end", azimuth=16, azimuth_to=-20, elevation=18, elevation_to=32, fov=44, fov_to=56),
        ],
        figs={
            "vex": walk_path([[2.2, 0.0, 1.8], [1.6, 0.0, 2.4]], start=0, speed=0.04, look="nico"),
            "nico": {"at": [-2.2, 0.0, 3.4], "facing": -100.0, "look": "vex"},
            "tessa": {"at": [-0.4, 0.0, 4.6], "facing": -130.0, "look": "vex"},
        },
        acts={"vex": [{"kind": "wave", "f": 6, "len": 30}], "nico": [{"kind": "thumbsUp", "f": 10, "len": 28}]},
        raw={"blockProps": bp0, "texts": tx0,
             "items": item_rain_burst("emerald", (0.2, 5.2, 5.0), count=10, spread=2.0, f=4, stagger=2, land_y=0.2),
             "bursts": [{"f": 8, "kind": "sparkle", "at": [0.2, 3.0, 4.2], "n": 24, "color": "#2ECC71"}]})

    add("20", "hero_low", 48, set_name="mayor-plaza-manor", subject="vex",
        azimuth=12, azimuth_to=34, elevation=24, elevation_to=32, fov=54, fov_to=42,
        figs={"vex": walk_path([[1.6, 0.0, 2.4], [1.8, 0.0, 1.6]], start=0, speed=0.04, look="nico")},
        acts={"vex": [{"kind": "nod", "f": 10, "len": 24}]},
        raw={"blockProps": bp0, "texts": tx0})

    add("21", "crane_dive", 56, set_name="mayor-plaza-manor", subject="vex",
        azimuth=-28, azimuth_to=18, elevation=46, elevation_to=14, fov=56, fov_to=44,
        figs={"vex": {"at": "prev", "look": "nico"}},
        acts={"vex": [{"kind": "wave", "f": 10, "len": 30}]},
        raw={"flashback": flashback_grade(0, 56, 0.85)})

    add("22", "two_shot", 52, set_name="mayor-plaza-manor", subject="two:vex,nico",
        azimuth=70, azimuth_to=-18, elevation=16, elevation_to=22, fov=48, fov_to=41,
        figs={
            "nico": walk_path([[-2.2, 0.0, 3.4], [-1.6, 0.0, 3.2]], start=0, speed=0.03, look="vex"),
            "vex": {"at": [1.8, 0.0, 1.2], "facing": 65.0, "look": "nico"},
            "tessa": walk_path([[-0.4, 0.0, 4.6], [-1.4, 0.0, 5.0]], start=0, speed=0.04, look="vex"),
        },
        acts={"nico": [{"kind": "nod", "f": 12, "len": 24}]},
        props=[hold_item("vex", "emerald")],
        raw={"flashback": flashback_grade(0, 52, 0.78)})

    add("23", "sky_jump", 48, set_name="mayor-plaza-manor", subject="two:vex,tessa",
        azimuth=-24, azimuth_to=20, elevation=10, elevation_to=40, fov=44, fov_to=56,
        figs={"tessa": walk_path([[-1.4, 0.0, 5.0], [-0.4, 0.0, 4.6]], start=0, speed=0.04, look="vex")},
        acts={"tessa": [{"kind": "thumbsUp", "f": 10, "len": 28}]},
        raw={"blockProps": bp0, "texts": tx0})

    add("24", "birds_eye", 46, set_name="truth-court-day", cut=False, subject="two:tessa,butcher",
        azimuth=24, azimuth_to=-18, elevation=36, elevation_to=14, fov=54, fov_to=44,
        figs={
            "vex": {"at": [1.8, 0.0, 1.6], "facing": 20.0, "look": "nico"},
            "nico": {"at": [-1.6, 0.0, 3.2], "facing": 40.0, "look": "vex"},
            "tessa": {"at": [0.2, 0.0, 4.2], "facing": 15.0, "look": "vex"},
            "butcher": {"at": [3.6, 0.0, 3.0], "facing": 80.0, "look": "vex"},
        },
        acts={"tessa": [{"kind": "wave", "f": 6, "len": 28}], "butcher": [{"kind": "thumbsUp", "f": 10, "len": 26}]})

    add("25", "hero_low", 50, set_name="truth-court-day", subject="two:vex,nico",
        azimuth=-26, azimuth_to=16, elevation=2, elevation_to=14, fov=48, fov_to=40,
        figs={
            "vex": walk_path([[1.8, 0.0, 1.6], [1.2, 0.0, 2.2]], start=0, speed=0.04, look="nico"),
            "nico": {"at": "prev", "look": "vex"},
        },
        acts={"vex": [{"kind": "thumbsUp", "f": 10, "len": 26}]},
        raw={"blockProps": bp0, "texts": tx0})

    # Shot 26: Visual loop callback back to Shot 01's framing — now with restored 3-story manor & LIES: 0!
    add("26", "two_shot", 62, set_name="truth-court-day", subject="two:vex,nico",
        sub_shots=[
            sub_shot("two_shot", "two:vex,nico", 0, 32, azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
            sub_shot("pull_back", "two:vex,nico", 32, "end", azimuth=-16, azimuth_to=12, elevation=12, elevation_to=26, fov=44, fov_to=56),
        ],
        figs={
            "vex": {"at": [1.4, 0.0, 2.0], "facing": -80.0, "look": "nico"},
            "nico": {"at": "prev", "look": "vex"},
        },
        acts={"vex": [{"kind": "wave", "f": 26, "len": 28}], "nico": [{"kind": "thumbsUp", "f": 28, "len": 28}]},
        props=[hold_item("nico", "book")],
        raw={"blockProps": bp0, "texts": tx0, "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    _write_shots_json(PROJ, meta)
    sb.write(PROJ)
    (PROJ / "sets" / "anchors.json").write_text(
        json.dumps({"defaultSet": "mayor-plaza-box", "shots": anchors_by_shot}, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
