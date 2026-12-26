#!/usr/bin/env python3
"""Build 26-shot choreography for `in-this-town-every-trade-costs-a-chicken`."""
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
        "ben": {"mob": "player", "skin": "wide/itt_red", "h": 1.8, "tag": "Ben"},
        "tessa": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8, "tag": "Tessa"},
        "bruno": {"mob": "villager", "type": "plains", "prof": "armorer", "h": 1.95},
        "golem": {"mob": "iron_golem", "h": 2.7},
        "wolf": {"mob": "wolf", "h": 0.85},
        "c1": {"mob": "chicken", "h": 0.7},
        "c2": {"mob": "chicken", "h": 0.7},
        "c3": {"mob": "chicken", "h": 0.7},
    }
    sb = ShotBuilder("in-this-town", cast=cast, default_set="chicken-bazaar-day")
    meta: list[tuple[str, str, int]] = []
    anchors_by_shot: dict[str, str] = {}
    prev_set_name = None
    last_pos: dict[str, list[float]] = {}

    def add(sid: str, preset: str, dur_f: int, **kwargs) -> None:
        nonlocal prev_set_name, last_pos
        sn = kwargs.get("set_name", "chicken-bazaar-day")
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
        if sid in ['04', '15'] and not kwargs.get("sub_shots"):
            _subj = kwargs.get("subject", "hero")
            kwargs["sub_shots"] = [
                sub_shot(preset, _subj, 0, max(16, int(dur_f // 2)), azimuth=-20, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
                sub_shot("birds_eye" if preset != "birds_eye" else "two_shot", _subj, max(16, int(dur_f // 2)), "end", azimuth=18, azimuth_to=-16, elevation=34 if preset != "birds_eye" else 12, elevation_to=14, fov=46, fov_to=38),
            ]
        sb.add_shot(sid, shot=preset, **kwargs)
        prev_set_name = sn
        last_pos = new_pos

    bp12, tx12 = _bb([0.0, 5.2, -1.6], "12 CHICKENS")
    bp_free, tx_free = _bb([0.0, 5.2, -1.6], "FREE!")

    # --- ACT 1: SANDSTONE BAZAAR (01-06) ---
    add("01", "wide", 64, set_name="chicken-bazaar-day", subject="two:ben,bruno",
        sub_shots=[
            sub_shot("crane_dive", "two:ben,bruno", 0, 30, azimuth=-24, azimuth_to=14, elevation=54, elevation_to=13, fov=56, fov_to=46),
            sub_shot("two_shot", "two:ben,bruno", 30, "end", azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
        ],
        figs={
            "ben": walk_path([[-2.4, 0.0, 2.2], [-1.6, 0.0, 2.2]], start=0, speed=0.04, look="bruno"),
            "bruno": {"at": [2.2, 0.0, 2.0], "facing": -145.0, "look": "ben"},
            "tessa": {"at": [-3.0, 0.0, 3.2], "facing": 30.0, "look": "bruno"},
            "c1": {"at": [0.2, 0.0, 1.4], "facing": 15.0},
            "c2": {"at": [0.8, 0.0, 3.2], "facing": -20.0},
            "c3": {"at": [-0.4, 0.0, 3.4], "facing": 25.0},
        },
        acts={"ben": [{"kind": "wave", "f": 10, "len": 26}], "bruno": [{"kind": "shrug", "f": 14, "len": 26}]},
        props=[hold_item("ben", "emerald"), hold_item("bruno", "iron_sword")],
        raw={"blockProps": bp12, "texts": tx12})

    add("02", "birds_eye", 38, set_name="chicken-bazaar-day", subject="two:ben,c1",
        azimuth=24, azimuth_to=-20, elevation=42, elevation_to=16, fov=56, fov_to=44,
        figs={"c1": walk_path([[0.2, 0.0, 1.4], [0.6, 0.0, 1.8]], start=0, speed=0.03)},
        acts={"bruno": [{"kind": "point", "f": 8, "len": 24}]},
        raw={"blockProps": bp12, "texts": tx12})

    add("03", "hero_low", 62, set_name="chicken-bazaar-day", subject="two:bruno,ben",
        azimuth=-26, azimuth_to=14, elevation=2, elevation_to=14, fov=48, fov_to=39,
        figs={"ben": walk_path([[-1.6, 0.0, 2.2], [-0.8, 0.0, 2.0]], start=0, speed=0.04, look="bruno")},
        acts={"ben": [{"kind": "swing", "f": 8, "len": 16}]},
        props=[hold_item("bruno", "iron_sword")],
        raw={"blockProps": bp12, "texts": tx12,
             "bursts": [{"f": 14, "kind": "sparkle", "at": [-0.4, 1.2, 2.0], "n": 14, "color": "#2ECC71"}]})

    add("04", "quote_punch", 52, set_name="chicken-bazaar-day", subject="ben",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"ben": {"at": "prev", "look": "bruno"}},
        acts={"ben": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "doubleTake", "f": 10, "len": 26}]},
        raw={"worldMarks": [chat_bubble([-0.8, 0.0, 2.0], "12 BIRDS?!", f=4)], "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    add("05", "two_shot", 38, set_name="chicken-bazaar-day", subject="two:bruno,ben",
        azimuth=-22, azimuth_to=18, elevation=10, elevation_to=18, fov=48, fov_to=40,
        figs={"bruno": walk_path([[2.2, 0.0, 2.0], [1.6, 0.0, 2.2]], start=0, speed=0.03, look="ben")},
        acts={"bruno": [{"kind": "shrug", "f": 8, "len": 24}]})

    add("06", "closeup", 64, set_name="chicken-bazaar-day", subject="two:tessa,c2",
        azimuth=20, azimuth_to=-14, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={"tessa": walk_path([[-3.0, 0.0, 3.2], [-2.0, 0.0, 3.0]], start=0, speed=0.04, look="bruno")},
        acts={"tessa": [{"kind": "wave", "f": 10, "len": 26}]},
        props=[hold_item("tessa", "bread")])

    # --- ACT 2: NIGHT COOP & WOLF SCARE (07-12, coop-yard-night, cut #1) ---
    add("07", "high_angle", 48, set_name="coop-yard-night", cut=True, subject="two:wolf,c1",
        azimuth=-26, azimuth_to=16, elevation=26, elevation_to=12, fov=54, fov_to=44, headroom=0.26,
        figs={
            "wolf": walk_path([[-3.4, 0.0, 1.8], [-1.6, 0.0, 1.8]], start=0, speed=0.08, look="c1"),
            "bruno": {"at": [2.4, 0.0, 2.0], "facing": -145.0, "look": "wolf"},
            "golem": {"at": [3.6, 0.0, 3.0], "facing": -140.0, "look": "wolf"},
            "c1": {"at": [0.2, 0.0, 1.8], "facing": -65.0},
            "c2": {"at": [1.0, 0.0, 3.2], "facing": -145.0},
        },
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("08", "birds_eye", 36, set_name="coop-yard-night", subject="two:bruno,wolf",
        azimuth=22, azimuth_to=-18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={"bruno": walk_path([[2.4, 0.0, 2.0], [1.8, 0.0, 2.4]], start=0, speed=0.04, look="wolf")},
        acts={"bruno": [{"kind": "doubleTake", "f": 6, "len": 22}]})

    add("09", "quote_punch", 54, set_name="coop-yard-night", subject="bruno",
        azimuth=24, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"bruno": {"at": "prev", "look": "wolf"}},
        acts={"bruno": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "wave", "f": 10, "len": 26}]},
        raw={"worldMarks": [chat_bubble([1.8, 0.0, 2.4], "MY COINS!", f=4)]})

    add("10", "two_shot", 42, set_name="coop-yard-night", subject="two:golem,wolf",
        azimuth=-20, azimuth_to=18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={
            "golem": walk_path([[3.6, 0.0, 3.0], [2.4, 0.0, 0.4], [0.2, 0.0, 1.4]], start=0, speed=0.10, look="wolf"),
            "wolf": run_path([[-1.6, 0.0, 1.8], [-3.8, 0.0, 1.6]], start=12, speed=0.10),
        })

    add("11", "hero_low", 58, set_name="coop-yard-night", subject="two:c1,bruno",
        azimuth=-24, azimuth_to=18, elevation=2, elevation_to=16, fov=54, fov_to=42,
        figs={
            "c1": run_path([[0.2, 0.0, 1.8], [-2.2, 0.0, 3.2]], start=0, speed=0.08),
            "c2": run_path([[1.0, 0.0, 3.2], [3.2, 0.0, 3.6]], start=0, speed=0.08),
        },
        raw={"bursts": [{"f": 10, "kind": "dust", "at": [0.4, 0.6, 2.2], "n": 20, "color": "#FFFFFF"}]})

    add("12", "two_shot", 36, set_name="coop-yard-night", subject="bruno",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=16, fov=46, fov_to=38,
        figs={"bruno": {"at": "prev"}},
        acts={"bruno": [{"kind": "headDrop", "f": 8, "len": 24}]})

    # --- ACT 3: HAY PYRAMID HERDING & TURN (13-18, hay-feast-day, cut #2) ---
    add("13", "high_angle", 62, set_name="hay-feast-day", cut=True, subject="two:ben,c1",
        azimuth=-26, azimuth_to=16, elevation=26, elevation_to=12, fov=56, fov_to=44,
        figs={
            "ben": {"at": [-1.6, 0.0, 2.2], "facing": -70.0, "look": "bruno"},
            "bruno": {"at": [2.2, 0.0, 2.0], "facing": -145.0, "look": "ben"},
            "tessa": {"at": [-3.2, 0.0, 3.0], "facing": 35.0, "look": "ben"},
            "golem": {"at": [6.0, 0.0, 5.0], "facing": -140.0, "look": "ben"},
            "c1": {"at": [0.4, 0.0, 3.0], "facing": -65.0},
            "c2": {"at": [-1.4, 0.0, 1.4], "facing": 20.0},
            "c3": {"at": [1.8, 0.0, 1.6], "facing": -140.0},
        },
        props=[hold_item("ben", "bread")],
        acts={"ben": [{"kind": "nod", "f": 8, "len": 26}]},
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("14", "closeup", 38, set_name="hay-feast-day", subject="two:c1,ben",
        azimuth=20, azimuth_to=-14, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={"c1": {"at": [0.0, 0.0, 2.8], "facing": 20.0}},
        props=[hold_item("ben", "bread")])

    add("15", "birds_eye", 48, set_name="hay-feast-day", subject="two:ben,c2",
        azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        sub_shots=[
            sub_shot("birds_eye", "two:ben,c2", 0, 24, azimuth=0, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
            sub_shot("two_shot", "two:ben,c2", 24, "end", azimuth=18, azimuth_to=-16, elevation=12, elevation_to=14, fov=46, fov_to=38),
        ],
        figs={"c2": walk_path([[-1.4, 0.0, 1.4], [-1.8, 0.0, 1.6]], start=0, speed=0.04),
              "c3": walk_path([[1.8, 0.0, 1.6], [1.4, 0.0, 1.0]], start=0, speed=0.04),
              "tessa": walk_path([[-3.2, 0.0, 3.0], [-4.2, 0.0, 3.2]], start=0, speed=0.04, look="ben"),
              "bruno": {"at": [2.6, 0.0, 2.8], "facing": -120.0, "look": "ben"}},
        acts={"ben": [{"kind": "wave", "f": 8, "len": 26}]})

    add("16", "three_quarter", 62, set_name="hay-feast-day", subject="bruno",
        azimuth=-20, azimuth_to=14, elevation=10, elevation_to=4, fov=44, fov_to=36,
        figs={"bruno": walk_path([[2.2, 0.0, 2.0], [1.6, 0.0, 2.2]], start=0, speed=0.03, look="ben")},
        acts={"bruno": [{"kind": "nod", "f": 18, "len": 30}]})

    add("17", "hero_low", 36, set_name="hay-feast-day", subject="two:c1,c2",
        azimuth=22, azimuth_to=-16, elevation=2, elevation_to=14, fov=48, fov_to=38, headroom=0.30,
        figs={"c1": walk_path([[-0.4, 0.0, 2.4], [0.0, 0.0, 2.2]], start=0, speed=0.03),
              "c2": {"at": [-2.6, 0.0, 1.6], "facing": 20.0}},
        acts={"bruno": [{"kind": "thumbsUp", "f": 10, "len": 22}]})

    add("18", "quote_punch", 54, set_name="hay-feast-day", subject="bruno",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"bruno": {"at": "prev", "look": "ben"}},
        acts={"bruno": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "thumbsUp", "f": 12, "len": 26}]},
        props=[hold_item("bruno", "iron_sword")],
        raw={"worldMarks": [chat_bubble([1.6, 0.0, 2.2], "KEEP IT!", f=4)], "whip": [{"f": 0, "dir": -1, "dur": 6}]})

    # --- ACT 4: FLASHBACK & BAZAAR CALLBACK (19-26, chicken-bazaar-day, cut #3) ---
    add("19", "crane_dive", 56, set_name="chicken-bazaar-day", cut=True, subject="bruno",
        azimuth=30, azimuth_to=60, elevation=46, elevation_to=14, fov=56, fov_to=44,
        figs={
            "bruno": {"at": [2.0, 0.0, 2.0], "facing": -145.0, "look": "ben"},
            "ben": {"at": [-2.0, 0.0, 2.2], "facing": 35.0, "look": "bruno"},
            "tessa": {"at": [-3.2, 0.0, 3.0], "facing": 30.0, "look": "bruno"},
            "golem": {"at": [3.4, 0.0, 2.8], "facing": -140.0, "look": "bruno"},
            "c1": {"at": [0.2, 0.0, 1.4], "facing": 15.0},
        },
        acts={"bruno": [{"kind": "wave", "f": 10, "len": 28}]},
        raw={"flashback": flashback_grade(0, 56, 0.85)})

    add("20", "two_shot", 36, set_name="chicken-bazaar-day", subject="two:ben,bruno",
        azimuth=20, azimuth_to=-18, elevation=12, elevation_to=20, fov=48, fov_to=40,
        figs={"ben": walk_path([[-2.0, 0.0, 2.2], [-1.4, 0.0, 2.2]], start=0, speed=0.03, look="bruno")},
        acts={"ben": [{"kind": "nod", "f": 8, "len": 22}]},
        raw={"flashback": flashback_grade(0, 36, 0.78)})

    add("21", "two_shot", 54, set_name="chicken-bazaar-day", subject="two:tessa,ben",
        azimuth=-22, azimuth_to=18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"tessa": walk_path([[-3.2, 0.0, 3.0], [-2.4, 0.0, 2.8]], start=0, speed=0.04, look="ben")},
        acts={"tessa": [{"kind": "wave", "f": 8, "len": 26}], "ben": [{"kind": "thumbsUp", "f": 12, "len": 26}]})

    add("22", "birds_eye", 38, set_name="chicken-bazaar-day", subject="two:golem,bruno",
        azimuth=24, azimuth_to=-18, elevation=36, elevation_to=14, fov=54, fov_to=44,
        figs={"golem": walk_path([[3.4, 0.0, 2.8], [2.8, 0.0, 2.6]], start=0, speed=0.03, look="bruno")},
        acts={"golem": [{"kind": "nod", "f": 8, "len": 24}]})

    add("23", "pull_back", 60, set_name="chicken-bazaar-day", subject="two:ben,bruno",
        sub_shots=[
            sub_shot("two_shot", "two:ben,bruno", 0, 28, azimuth=-22, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
            sub_shot("pull_back", "two:ben,bruno", 28, "end", azimuth=16, azimuth_to=-20, elevation=18, elevation_to=32, fov=44, fov_to=56),
        ],
        figs={"ben": {"at": [-1.2, 0.0, 2.0], "facing": -70.0, "look": "bruno"}},
        acts={"ben": [{"kind": "thumbsUp", "f": 8, "len": 28}], "bruno": [{"kind": "wave", "f": 12, "len": 28}]},
        props=[hold_item("ben", "iron_sword")],
        raw={"blockProps": bp_free, "texts": tx_free,
             "items": item_rain_burst("emerald", (0.0, 5.2, 2.6), count=10, spread=2.2, f=6, stagger=2, land_y=0.2),
             "bursts": [{"f": 10, "kind": "sparkle", "at": [0.0, 3.0, 2.4], "n": 24, "color": "#FDE047"}]})

    add("24", "hero_low", 36, set_name="chicken-bazaar-day", subject="bruno",
        azimuth=14, azimuth_to=30, elevation=12, elevation_to=22, fov=52, fov_to=42, headroom=0.30,
        figs={"bruno": {"at": "prev", "look": "ben"}},
        acts={"bruno": [{"kind": "wave", "f": 8, "len": 24}]},
        props=[hold_item("bruno", "bread")],
        raw={"blockProps": bp_free, "texts": tx_free})

    add("25", "hay_feast_check" if False else "high_angle", 48, set_name="hay-feast-day", cut=True, subject="two:ben,c1",
        azimuth=-22, azimuth_to=18, elevation=24, elevation_to=12, fov=54, fov_to=42,
        figs={
            "ben": {"at": [-1.4, 0.0, 2.2], "facing": -70.0, "look": "bruno"},
            "bruno": {"at": [1.8, 0.0, 2.2], "facing": -145.0, "look": "ben"},
            "c1": {"at": [0.4, 0.0, 2.8], "facing": 20.0},
        },
        acts={"ben": [{"kind": "wave", "f": 8, "len": 26}], "bruno": [{"kind": "thumbsUp", "f": 10, "len": 26}]})

    add("26", "sky_jump", 62, set_name="hay-feast-day", subject="two:ben,bruno",
        sub_shots=[
            sub_shot("two_shot", "two:ben,bruno", 0, 30, azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
            sub_shot("pull_back", "two:ben,bruno", 30, "end", azimuth=-16, azimuth_to=12, elevation=12, elevation_to=28, fov=44, fov_to=56),
        ],
        figs={"bruno": walk_path([[1.8, 0.0, 2.2], [1.2, 0.0, 2.4]], start=0, speed=0.03, look="ben")},
        acts={"ben": [{"kind": "wave", "f": 22, "len": 28}], "bruno": [{"kind": "wave", "f": 24, "len": 28}]},
        props=[hold_item("ben", "bread")],
        raw={"blockProps": bp_free, "texts": tx_free, "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    _write_shots_json(PROJ, meta)
    sb.write(PROJ)
    (PROJ / "sets" / "anchors.json").write_text(
        json.dumps({"defaultSet": "chicken-bazaar-day", "shots": anchors_by_shot}, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
