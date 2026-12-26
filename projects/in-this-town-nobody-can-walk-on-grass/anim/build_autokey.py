#!/usr/bin/env python3
"""Build 26-shot choreography for `in-this-town-nobody-can-walk-on-grass`."""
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
        "sam": {"mob": "player", "skin": "wide/itt_kid", "h": 1.8, "tag": "Sam"},
        "clara": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8, "tag": "Clara"},
        "grin": {
            "mob": "player", "skin": "wide/server_bully", "h": 1.8, "tag": "MayorGrin",
            "wear": [wear_accessory("crown"), wear_accessory("sunglasses")],
        },
        "baker": {"mob": "villager", "type": "plains", "prof": "butcher", "h": 1.95},
        "golem": {"mob": "iron_golem", "h": 2.7},
        "chick": {"mob": "chicken", "h": 0.7},
    }
    sb = ShotBuilder("in-this-town", cast=cast, default_set="skybridge-market-day")
    meta: list[tuple[str, str, int]] = []
    anchors_by_shot: dict[str, str] = {}
    prev_set_name = None
    last_pos: dict[str, list[float]] = {}

    def add(sid: str, preset: str, dur_f: int, **kwargs) -> None:
        nonlocal prev_set_name, last_pos
        sn = kwargs.get("set_name", "skybridge-market-day")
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
        sb.add_shot(sid, shot=preset, **kwargs)
        prev_set_name = sn
        last_pos = new_pos

    bp_ban, tx_ban = _bb([0.0, 5.2, -1.6], "NO GRASS!")
    bp_free, tx_free = _bb([0.0, 5.2, -1.6], "GRASS FREE!")

    # --- ACT 1: SKYBRIDGE MARKET (01-06, skybridge-market-day) ---
    add("01", "wide", 64, set_name="skybridge-market-day", subject="two:sam,grin",
        sub_shots=[
            sub_shot("crane_dive", "two:sam,grin", 0, 30, azimuth=-24, azimuth_to=14, elevation=54, elevation_to=13, fov=56, fov_to=46),
            sub_shot("two_shot", "two:sam,grin", 30, "end", azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
        ],
        figs={
            "sam": walk_path([[-2.4, 0.0, 2.2], [-1.8, 0.0, 2.4]], start=0, speed=0.04, look="grin"),
            "grin": walk_path([[2.6, 0.0, 1.8], [2.0, 0.0, 2.0]], start=0, speed=0.04, look="sam"),
            "clara": {"at": [-0.4, 0.0, 2.0], "facing": 20.0, "look": "grin"},
            "chick": {"at": [0.4, 0.0, 1.2], "facing": 15.0},
        },
        acts={"sam": [{"kind": "wave", "f": 10, "len": 26}], "grin": [{"kind": "point", "f": 14, "len": 28}]},
        props=[hold_item("sam", "bread"), hold_item("grin", "emerald")],
        raw={"blockProps": bp_ban, "texts": tx_ban})

    add("02", "birds_eye", 46, set_name="skybridge-market-day", subject="two:sam,clara",
        azimuth=24, azimuth_to=-20, elevation=42, elevation_to=16, fov=56, fov_to=44,
        figs={"clara": walk_path([[-0.4, 0.0, 2.0], [-0.4, 0.0, 2.8]], start=0, speed=0.04, look="grin")},
        acts={"clara": [{"kind": "shrug", "f": 8, "len": 26}]},
        raw={"blockProps": bp_ban, "texts": tx_ban})

    add("03", "hero_low", 50, set_name="skybridge-market-day", subject="grin",
        azimuth=-26, azimuth_to=14, elevation=2, elevation_to=14, fov=48, fov_to=39,
        figs={"grin": walk_path([[2.0, 0.0, 2.0], [1.6, 0.0, 1.6]], start=0, speed=0.04, look="sam")},
        acts={"grin": [{"kind": "point", "f": 10, "len": 28}]},
        props=[hold_item("grin", "emerald")],
        raw={"blockProps": bp_ban, "texts": tx_ban, "worldMarks": [chat_bubble([1.6, 0.0, 1.6], "5 EMERALDS!", f=6)]})

    add("04", "quote_punch", 52, set_name="skybridge-market-day", subject="grin",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        sub_shots=[
            sub_shot("quote_punch", "grin", 0, 26, azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34, ease="expoOut", headroom=0.19),
            sub_shot("two_shot", "grin", 26, "end", azimuth=-8, azimuth_to=8, elevation=2, elevation_to=6, fov=46, fov_to=40, headroom=0.28),
        ],
        figs={"grin": {"at": "prev", "look": "sam"}},
        acts={"grin": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "wave", "f": 12, "len": 26}]},
        props=[hold_item("grin", "emerald")],
        raw={"worldMarks": [chat_bubble([1.6, 0.0, 1.6], "NO GREEN!", f=4)], "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    add("05", "two_shot", 48, set_name="skybridge-market-day", subject="two:sam,clara",
        azimuth=-22, azimuth_to=20, elevation=10, elevation_to=18, fov=50, fov_to=42,
        figs={
            "sam": walk_path([[-1.8, 0.0, 2.4], [-1.0, 0.0, 2.6]], start=0, speed=0.04, look="clara"),
            "clara": {"at": [-0.4, 0.0, 2.8], "facing": 10.0, "look": "sam"},
        },
        acts={"sam": [{"kind": "nod", "f": 8, "len": 26}]},
        props=[hold_item("sam", "bread")])

    add("06", "closeup", 48, set_name="skybridge-market-day", subject="clara",
        azimuth=20, azimuth_to=-14, elevation=8, elevation_to=2, fov=40, fov_to=34, headroom=0.26,
        figs={"clara": {"at": "prev", "facing": 127.0, "look": "sam"}},
        acts={"clara": [{"kind": "doubleTake", "f": 10, "len": 26}]})

    # --- ACT 2: WINDY NIGHT & DROPPED BREAD (07-12, meadow-valley-night, cut #1) ---
    add("07", "high_angle", 52, set_name="meadow-valley-night", cut=True, subject="sam",
        azimuth=-26, azimuth_to=16, elevation=26, elevation_to=12, fov=54, fov_to=44,
        figs={
            "sam": walk_path([[-2.6, 0.0, 2.4], [-1.2, 0.0, 2.0]], start=0, speed=0.06, look="grin"),
            "grin": {"at": [2.4, 0.0, 1.8], "facing": -145.0, "look": "sam"},
            "clara": {"at": [-3.2, 0.0, 3.2], "facing": 35.0, "look": "sam"},
            "golem": {"at": [2.8, 0.0, 0.8], "facing": -140.0, "look": "sam"},
        },
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("08", "birds_eye", 46, set_name="meadow-valley-night", subject="sam",
        azimuth=22, azimuth_to=-18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={"sam": walk_path([[-1.2, 0.0, 2.0], [-0.4, 0.0, 2.2]], start=0, speed=0.05, look="grin")},
        acts={"sam": [{"kind": "reach", "f": 8, "len": 24}]},
        raw={"items": item_rain_burst("bread", (-0.4, 2.8, 2.4), count=1, spread=0.1, f=10, stagger=1, land_y=0.2)})

    add("09", "quote_punch", 52, set_name="meadow-valley-night", subject="sam",
        azimuth=-24, azimuth_to=10, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"sam": {"at": "prev", "look": "grin"}},
        acts={"sam": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "reach", "f": 10, "len": 26}]},
        props=[hold_item("sam", "bread")],
        raw={"worldMarks": [chat_bubble([-0.4, 0.0, 2.2], "MY BREAD!", f=4)]})

    add("10", "two_shot", 48, set_name="meadow-valley-night", subject="two:sam,grin",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"sam": walk_path([[-0.4, 0.0, 2.2], [0.2, 0.0, 2.6]], start=0, speed=0.04, look="grin")},
        acts={"sam": [{"kind": "headDrop", "f": 10, "len": 26}]},
        raw={"bursts": [{"f": 14, "kind": "dust", "at": [0.2, 0.3, 2.4], "n": 14, "color": "#C2A178"}]})

    add("11", "hero_low", 48, set_name="meadow-valley-night", subject="grin",
        azimuth=-24, azimuth_to=18, elevation=2, elevation_to=14, fov=50, fov_to=40, headroom=0.28,
        figs={"grin": walk_path([[2.4, 0.0, 1.8], [1.8, 0.0, 2.2]], start=0, speed=0.04, look="sam")},
        acts={"grin": [{"kind": "point", "f": 10, "len": 26}]})

    add("12", "two_shot", 48, set_name="meadow-valley-night", subject="two:golem,sam",
        azimuth=22, azimuth_to=-16, elevation=12, elevation_to=18, fov=48, fov_to=40,
        figs={"golem": walk_path([[2.8, 0.0, 0.8], [2.6, 0.0, 2.8]], start=0, speed=0.04, look="sam")},
        acts={"golem": [{"kind": "nod", "f": 12, "len": 26}]})

    # --- ACT 3: STEPPING ON THE GRASS & TURN (13-18, flower-park-day, cut #2) ---
    add("13", "wide", 54, set_name="flower-park-day", cut=True, subject="two:sam,chick",
        sub_shots=[
            sub_shot("crane_dive", "sam", 0, 26, azimuth=-26, azimuth_to=14, elevation=48, elevation_to=14, fov=56, fov_to=44),
            sub_shot("two_shot", "two:sam,chick", 26, "end", azimuth=18, azimuth_to=-14, elevation=10, fov=46, fov_to=38),
        ],
        figs={
            "sam": walk_path([[-2.4, 0.0, 2.4], [-1.2, 0.0, 2.2]], start=0, speed=0.05, look="chick"),
            "chick": {"at": [-0.4, 0.0, 2.4], "facing": 10.0},
            "clara": {"at": [-3.0, 0.0, 1.6], "facing": 35.0, "look": "sam"},
            "baker": {"at": [3.2, 0.0, 1.8], "facing": -145.0, "look": "sam"},
        },
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("14", "closeup", 46, set_name="flower-park-day", subject="two:chick,sam",
        azimuth=20, azimuth_to=-14, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={"chick": walk_path([[-0.4, 0.0, 2.4], [0.0, 0.0, 2.4]], start=0, speed=0.03)},
        acts={"sam": [{"kind": "crouch", "f": 10, "len": 26}]})

    add("15", "birds_eye", 48, set_name="flower-park-day", subject="two:clara,baker",
        azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        sub_shots=[
            sub_shot("birds_eye", "two:clara,baker", 0, 26, azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44),
            sub_shot("two_shot", "two:clara,baker", 26, "end", azimuth=14, azimuth_to=-12, elevation=10, elevation_to=16, fov=46, fov_to=40),
        ],
        figs={"clara": walk_path([[-3.0, 0.0, 1.6], [-2.4, 0.0, 1.8]], start=0, speed=0.03, look="sam")},
        acts={"clara": [{"kind": "doubleTake", "f": 10, "len": 26}]})

    add("16", "three_quarter", 58, set_name="flower-park-day", subject="sam",
        azimuth=-20, azimuth_to=14, elevation=10, elevation_to=4, fov=44, fov_to=36,
        figs={"sam": walk_path([[-1.2, 0.0, 2.2], [-0.4, 0.0, 2.4]], start=0, speed=0.03, look="baker")},
        acts={"sam": [{"kind": "crouch", "f": 16, "len": 28}]},
        raw={"bursts": [{"f": 28, "kind": "sparkle", "at": [-0.4, 0.3, 2.4], "n": 18, "color": "#4ade80"}]})

    add("17", "hero_low", 48, set_name="flower-park-day", subject="sam",
        azimuth=22, azimuth_to=-16, elevation=2, elevation_to=14, fov=48, fov_to=38, headroom=0.30,
        figs={"sam": {"at": "prev", "look": "baker"}},
        acts={"sam": [{"kind": "shrug", "f": 10, "len": 28}]})

    add("18", "quote_punch", 52, set_name="flower-park-day", subject="sam",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"sam": {"at": "prev", "look": "baker"}},
        acts={"sam": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "thumbsUp", "f": 12, "len": 26}]},
        props=[hold_item("sam", "bread")],
        raw={"worldMarks": [chat_bubble([-0.4, 0.0, 2.4], "IT'S SOFT!", f=4)], "whip": [{"f": 0, "dir": -1, "dur": 6}]})

    # --- ACT 4: FLASHBACK & GRASS FREE PARK (19-26, skybridge-market-day, cut #3 -> flower-park-day) ---
    add("19", "crane_dive", 54, set_name="skybridge-market-day", cut=True, subject="grin",
        azimuth=30, azimuth_to=60, elevation=46, elevation_to=14, fov=56, fov_to=44,
        figs={
            "grin": {"at": [1.8, 0.0, 2.0], "facing": -145.0, "look": "sam"},
            "sam": {"at": [-2.0, 0.0, 2.4], "facing": 35.0, "look": "grin"},
            "clara": {"at": [-0.4, 0.0, 3.6], "facing": 20.0, "look": "grin"},
            "baker": {"at": [3.4, 0.0, 3.2], "facing": -145.0, "look": "grin"},
        },
        acts={"grin": [{"kind": "wave", "f": 10, "len": 28}]},
        props=[hold_item("grin", "oak_planks")],
        raw={"flashback": flashback_grade(0, 54, 0.85)})

    add("20", "two_shot", 48, set_name="skybridge-market-day", subject="two:grin,baker",
        azimuth=20, azimuth_to=-18, elevation=12, elevation_to=20, fov=48, fov_to=40,
        figs={"grin": walk_path([[1.8, 0.0, 2.0], [1.4, 0.0, 2.2]], start=0, speed=0.03, look="baker")},
        acts={"grin": [{"kind": "thumbsUp", "f": 10, "len": 26}]},
        raw={"flashback": flashback_grade(0, 48, 0.78)})

    add("21", "two_shot", 48, set_name="skybridge-market-day", subject="two:clara,sam",
        azimuth=-22, azimuth_to=18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"clara": walk_path([[-0.4, 0.0, 3.6], [-0.8, 0.0, 2.8]], start=0, speed=0.05, look="sam")},
        acts={"clara": [{"kind": "wave", "f": 8, "len": 26}]})

    add("22", "birds_eye", 46, set_name="skybridge-market-day", subject="two:baker,sam",
        azimuth=24, azimuth_to=-18, elevation=36, elevation_to=14, fov=54, fov_to=44,
        figs={"baker": walk_path([[3.4, 0.0, 3.2], [2.4, 0.0, 2.6]], start=0, speed=0.05, look="sam")},
        acts={"baker": [{"kind": "wave", "f": 8, "len": 26}]})

    add("23", "pull_back", 58, set_name="skybridge-market-day", subject="two:sam,clara",
        sub_shots=[
            sub_shot("two_shot", "two:sam,clara", 0, 28, azimuth=-22, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
            sub_shot("pull_back", "two:sam,clara", 28, "end", azimuth=16, azimuth_to=-20, elevation=18, elevation_to=32, fov=44, fov_to=56),
        ],
        figs={"sam": walk_path([[-2.0, 0.0, 2.4], [-2.4, 0.0, 2.8]], start=0, speed=0.04, look="clara")},
        acts={"sam": [{"kind": "thumbsUp", "f": 8, "len": 28}], "clara": [{"kind": "wave", "f": 12, "len": 26}]},
        raw={"blockProps": bp_free, "texts": tx_free,
             "items": item_rain_burst("emerald", (0.0, 5.2, 2.4), count=10, spread=1.4, f=6, stagger=2, land_y=0.2),
             "bursts": [{"f": 10, "kind": "sparkle", "at": [0.0, 3.0, 2.4], "n": 24, "color": "#4ade80"}]})

    add("24", "hero_low", 48, set_name="skybridge-market-day", subject="grin",
        azimuth=30, azimuth_to=46, elevation=12, elevation_to=22, fov=52, fov_to=42,
        figs={"grin": {"at": "prev", "look": "sam"}},
        acts={"grin": [{"kind": "headDrop", "f": 10, "len": 26}]},
        raw={"blockProps": bp_free, "texts": tx_free})

    add("25", "high_angle", 48, set_name="flower-park-day", cut=True, subject="two:sam,clara",
        azimuth=-22, azimuth_to=18, elevation=24, elevation_to=12, fov=54, fov_to=42,
        figs={
            "sam": walk_path([[-1.8, 0.0, 2.2], [-1.0, 0.0, 2.8]], start=0, speed=0.05, look="clara"),
            "clara": {"at": [1.8, 0.0, 2.4], "facing": 5.0, "look": "sam"},
            "chick": {"at": [0.4, 0.0, 3.0], "facing": 20.0},
        },
        acts={"sam": [{"kind": "wave", "f": 8, "len": 26}], "clara": [{"kind": "thumbsUp", "f": 10, "len": 26}]})

    add("26", "sky_jump", 60, set_name="flower-park-day", subject="two:sam,clara",
        sub_shots=[
            sub_shot("two_shot", "two:sam,clara", 0, 30, azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
            sub_shot("pull_back", "two:sam,clara", 30, "end", azimuth=-16, azimuth_to=12, elevation=12, elevation_to=28, fov=44, fov_to=56),
        ],
        figs={"clara": walk_path([[1.8, 0.0, 2.4], [1.2, 0.0, 2.2]], start=0, speed=0.04, look="sam")},
        acts={"sam": [{"kind": "wave", "f": 22, "len": 28}], "clara": [{"kind": "wave", "f": 24, "len": 28}]},
        raw={"blockProps": bp_free, "texts": tx_free, "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    _write_shots_json(PROJ, meta)
    sb.write(PROJ)
    (PROJ / "sets" / "anchors.json").write_text(
        json.dumps({"defaultSet": "skybridge-market-day", "shots": anchors_by_shot}, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
