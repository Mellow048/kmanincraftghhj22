#!/usr/bin/env python3
"""Build 26-shot ServerLore choreography for `the-player-who-never-left-a-boat`."""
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
        "sam": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8, "tag": "Sam"},
        "cole": {"mob": "player", "skin": "wide/server_bully", "h": 1.8, "tag": "Cole"},
        "dana": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8, "tag": "Dana"},
        "owner": {
            "mob": "player", "skin": "wide/server_owner", "h": 1.8, "tag": "Owner",
            "wear": [wear_accessory("crown")],
        },
        "sheep": {"mob": "sheep", "h": 1.3},
    }
    sb = ShotBuilder("server-lore", cast=cast, default_set="ice-canal-day")
    meta: list[tuple[str, str, int]] = []
    anchors_by_shot: dict[str, str] = {}
    prev_set_name = None
    last_pos: dict[str, list[float]] = {}

    def add(sid: str, preset: str, dur_f: int, **kwargs) -> None:
        nonlocal prev_set_name, last_pos
        sn = kwargs.get("set_name", "ice-canal-day")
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
        if sid in ['09', '16'] and not kwargs.get("sub_shots"):
            _subj = kwargs.get("subject", "hero")
            kwargs["sub_shots"] = [
                sub_shot(preset, _subj, 0, max(16, int(dur_f // 2)), azimuth=-20, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
                sub_shot("birds_eye" if preset != "birds_eye" else "two_shot", _subj, max(16, int(dur_f // 2)), "end", azimuth=18, azimuth_to=-16, elevation=34 if preset != "birds_eye" else 12, elevation_to=14, fov=46, fov_to=38),
            ]
        sb.add_shot(sid, shot=preset, **kwargs)
        prev_set_name = sn
        last_pos = new_pos

    bp_no, tx_no = _bb([0.0, 5.2, -1.6], "NO WALKING")
    bp18, tx18 = _bb([0.0, 5.2, -1.6], "18 TRIPS!")

    # --- ACT 1: ICE CANAL DAY (01-06) ---
    add("01", "wide", 64, set_name="ice-canal-day", subject="two:sam,cole",
        sub_shots=[
            sub_shot("crane_dive", "two:sam,cole", 0, 30, azimuth=-24, azimuth_to=14, elevation=54, elevation_to=13, fov=56, fov_to=46),
            sub_shot("two_shot", "two:sam,cole", 30, "end", azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
        ],
        figs={
            "sam": walk_path([[-2.2, 0.0, 2.0], [-1.4, 0.0, 2.2]], start=0, speed=0.04, look="cole"),
            "cole": walk_path([[2.4, 0.0, 2.0], [1.8, 0.0, 2.2]], start=0, speed=0.04, look="sam"),
            "dana": {"at": [-3.0, 0.0, 3.2], "facing": 30.0, "look": "sam"},
            "sheep": {"at": [0.4, 0.0, 3.4], "facing": 20.0},
        },
        acts={"sam": [{"kind": "wave", "f": 10, "len": 26}], "cole": [{"kind": "point", "f": 14, "len": 26}]},
        props=[hold_item("sam", "oak_planks")],
        raw={"blockProps": bp_no, "texts": tx_no,
             "chatHud": [{"f": 4, "text": "Sam joined the game", "color": "#fef08a"}, {"f": 26, "text": "<Cole> legs broke?", "color": "#fca5a5"}]})

    add("02", "birds_eye", 38, set_name="ice-canal-day", subject="two:sam,dana",
        azimuth=24, azimuth_to=-20, elevation=42, elevation_to=16, fov=56, fov_to=44,
        figs={"dana": walk_path([[-3.0, 0.0, 3.2], [-2.2, 0.0, 2.8]], start=0, speed=0.04, look="sam")},
        acts={"sam": [{"kind": "shrug", "f": 10, "len": 26}]})

    add("03", "hero_low", 62, set_name="ice-canal-day", subject="sam",
        azimuth=-26, azimuth_to=14, elevation=2, elevation_to=14, fov=48, fov_to=39,
        figs={"sam": walk_path([[-1.4, 0.0, 2.2], [-0.4, 0.0, 2.0]], start=0, speed=0.05, look="cole")},
        acts={"sam": [{"kind": "swing", "f": 10, "len": 16}]},
        props=[hold_item("sam", "oak_planks")],
        raw={"bursts": [{"f": 16, "kind": "sparkle", "at": [-0.4, 0.5, 2.0], "n": 14, "color": "#38BDF8"}]})

    add("04", "quote_punch", 52, set_name="ice-canal-day", subject="cole",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"cole": {"at": "prev", "look": "sam"}},
        acts={"cole": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": 12, "len": 26}]},
        raw={"worldMarks": [chat_bubble([1.8, 0.0, 2.2], "LEGS BROKE?", f=4)], "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    add("05", "two_shot", 36, set_name="ice-canal-day", subject="two:dana,sheep",
        azimuth=-22, azimuth_to=18, elevation=10, elevation_to=18, fov=48, fov_to=40,
        figs={
            "dana": {"at": [-2.0, 0.0, 2.8], "facing": -35.0, "look": "sam"},
            "sheep": {"at": [0.4, 0.0, 3.4], "facing": -70.0},
        },
        acts={"dana": [{"kind": "shrug", "f": 10, "len": 26}]})

    add("06", "closeup", 68, set_name="ice-canal-day", subject="sam",
        azimuth=20, azimuth_to=-14, elevation=8, elevation_to=2, fov=40, fov_to=34,
        figs={"sam": {"at": "prev", "look": "cole"}},
        acts={"sam": [{"kind": "wave", "f": 10, "len": 26}]},
        props=[hold_item("sam", "oak_planks")])

    # --- ACT 2: NIGHT FLOOD (07-12, flood-dock-night, cut #1) ---
    add("07", "high_angle", 52, set_name="flood-dock-night", cut=True, subject="two:sam,cole",
        azimuth=-26, azimuth_to=16, elevation=26, elevation_to=12, fov=54, fov_to=44,
        figs={
            "sam": {"at": [-1.6, 0.0, 2.2], "facing": -35.0, "look": "cole"},
            "cole": {"at": [2.2, 0.0, 2.0], "facing": -145.0, "look": "sam"},
            "dana": {"at": [-3.2, 0.0, 3.0], "facing": 35.0, "look": "sam"},
            "sheep": {"at": [0.4, 0.0, 3.2], "facing": 20.0},
        },
        acts={"sam": [{"kind": "nod", "f": 8, "len": 26}]},
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("08", "birds_eye", 36, set_name="flood-dock-night", subject="two:cole,dana",
        azimuth=22, azimuth_to=-18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={"cole": walk_path([[2.2, 0.0, 2.0], [1.8, 0.0, 2.4]], start=0, speed=0.04, look="sam")},
        acts={"cole": [{"kind": "headDrop", "f": 10, "len": 26}]})

    add("09", "quote_punch", 52, set_name="flood-dock-night", subject="cole",
        azimuth=24, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"cole": {"at": "prev", "look": "sam"}},
        acts={"cole": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "wave", "f": 12, "len": 26}]},
        raw={"worldMarks": [chat_bubble([1.8, 0.0, 2.4], "ROADS GONE!", f=4)]})

    add("10", "two_shot", 34, set_name="flood-dock-night", subject="two:sam,cole",
        azimuth=-20, azimuth_to=18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"sam": walk_path([[-1.2, 0.0, 2.0], [-0.4, 0.0, 2.2]], start=0, speed=0.04, look="cole")},
        acts={"sam": [{"kind": "nod", "f": 8, "len": 26}]})

    add("11", "quote_punch", 52, set_name="flood-dock-night", subject="sam",
        azimuth=-24, azimuth_to=10, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"sam": {"at": "prev", "look": "cole"}},
        acts={"sam": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": 10, "len": 26}]},
        raw={"worldMarks": [chat_bubble([-0.4, 0.0, 2.2], "GET IN!", f=4)], "whip": [{"f": 0, "dir": -1, "dur": 6}]})

    add("12", "hero_low", 50, set_name="flood-dock-night", subject="sam",
        azimuth=24, azimuth_to=-18, elevation=2, elevation_to=8, fov=54, fov_to=42, headroom=0.26,
        figs={"sam": walk_path([[-0.4, 0.0, 2.2], [-1.2, 0.0, 2.0]], start=0, speed=0.05, look="cole")},
        acts={"sam": [{"kind": "swing", "f": 8, "len": 16}]},
        raw={"bursts": [{"f": 12, "kind": "smoke", "at": [0.0, 0.8, 1.8], "n": 20, "color": "#93C5FD"}]})

    # --- ACT 3: 18 TRIPS & TURN (13-16, ice-canal-day, cut #2) ---
    add("13", "high_angle", 64, set_name="ice-canal-day", cut=True, subject="two:sam,dana",
        azimuth=-26, azimuth_to=16, elevation=22, elevation_to=10, fov=56, fov_to=44,
        figs={
            "sam": {"at": [-1.6, 0.0, 2.2], "facing": -35.0, "look": "dana"},
            "dana": {"at": [1.8, 0.0, 2.6], "facing": -35.0, "look": "sam"},
            "cole": {"at": [3.2, 0.0, 1.8], "facing": -140.0, "look": "sam"},
            "sheep": {"at": [0.4, 0.0, 3.2], "facing": 20.0},
        },
        props=[hold_item("sam", "bread")],
        raw={"chatHud": [{"f": 4, "text": "Trip #5 complete!", "color": "#86efac"}]})

    add("14", "two_shot", 36, set_name="ice-canal-day", subject="two:cole,dana",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=18, fov=48, fov_to=40,
        figs={"cole": walk_path([[3.2, 0.0, 1.8], [2.4, 0.0, 2.2]], start=0, speed=0.04, look="dana")},
        acts={"cole": [{"kind": "nod", "f": 10, "len": 26}]},
        raw={"chatHud": [{"f": 6, "text": "Trip #12 complete!", "color": "#86efac"}]})

    add("15", "closeup", 52, set_name="ice-canal-day", subject="two:sam,sheep",
        azimuth=-20, azimuth_to=14, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={"sam": walk_path([[-1.0, 0.0, 2.0], [-0.4, 0.0, 2.6]], start=0, speed=0.04, look="sheep")},
        acts={"sam": [{"kind": "reach", "f": 8, "len": 22}]},
        raw={"bursts": [{"f": 16, "kind": "sparkle", "at": [0.4, 0.8, 3.0], "n": 14, "color": "#38BDF8"}]})

    add("16", "two_shot", 52, set_name="ice-canal-day", subject="sam",
        azimuth=22, azimuth_to=-18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"sam": {"at": "prev", "look": "cole"}},
        acts={"sam": [{"kind": "headDrop", "f": 10, "len": 30}]},
        raw={"shake": [[10, 0.3], [22, 0.0]]})

    # --- ACT 4: SILENCE TURN & LANTERN HARBOR (17-22, lantern-harbor-day, cut #3) ---
    add("17", "three_quarter", 58, set_name="lantern-harbor-day", cut=True, subject="sam",
        azimuth=-20, azimuth_to=14, elevation=10, elevation_to=6, fov=44, fov_to=38,
        figs={
            "sam": {"at": [-1.8, 0.0, 2.2], "facing": 30.0, "look": "owner"},
            "owner": walk_path([[2.8, 0.0, 2.4], [1.6, 0.0, 2.2]], start=0, speed=0.04, look="sam"),
            "cole": {"at": [3.2, 0.0, 1.4], "facing": -145.0, "look": "sam"},
            "dana": {"at": [-3.2, 0.0, 3.0], "facing": 30.0, "look": "sam"},
        },
        acts={"owner": [{"kind": "headDrop", "f": 20, "len": 28}]})

    add("18", "crane_dive", 52, set_name="lantern-harbor-day", subject="cole",
        azimuth=-28, azimuth_to=18, elevation=46, elevation_to=14, fov=56, fov_to=44,
        figs={"cole": {"at": "prev", "look": "sam"}},
        acts={"cole": [{"kind": "doubleTake", "f": 10, "len": 26}]},
        raw={"flashback": flashback_grade(0, 52, 0.85)})

    add("19", "hero_low", 36, set_name="lantern-harbor-day", subject="owner",
        azimuth=18, azimuth_to=-16, elevation=2, elevation_to=14, fov=48, fov_to=38,
        figs={"owner": walk_path([[1.6, 0.0, 2.2], [1.0, 0.0, 2.0]], start=0, speed=0.04, look="sam")},
        acts={"owner": [{"kind": "wave", "f": 10, "len": 26}]},
        props=[hold_item("owner", "oak_log")])

    add("20", "birds_eye", 66, set_name="lantern-harbor-day", subject="two:owner,dana",
        azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={
            "dana": walk_path([[-3.2, 0.0, 3.0], [-2.6, 0.0, 2.6]], start=0, speed=0.04, look="sam"),
            "owner": {"at": [1.0, 0.0, 2.0], "facing": 120.0, "look": "sam"},
        },
        acts={"dana": [{"kind": "thumbsUp", "f": 10, "len": 26}]})

    add("21", "two_shot", 50, set_name="lantern-harbor-day", subject="two:cole,sam",
        azimuth=-22, azimuth_to=18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"cole": walk_path([[3.2, 0.0, 1.4], [2.2, 0.0, 2.0]], start=0, speed=0.04, look="sam")},
        acts={"cole": [{"kind": "headDrop", "f": 10, "len": 28}]},
        raw={"chatHud": [{"f": 6, "text": "<Cole> sorry captain!", "color": "#fef08a"}]})

    add("22", "two_shot", 50, set_name="lantern-harbor-day", subject="two:owner,sam",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=18, fov=50, fov_to=42,
        figs={"owner": {"at": "prev", "look": "sam"}},
        acts={"owner": [{"kind": "swing", "f": 10, "len": 16}]},
        props=[hold_item("owner", "lantern")])

    # --- LOOP CALLBACK (23-26, ice-canal-day, cut #4) ---
    add("23", "pull_back", 58, set_name="ice-canal-day", cut=True, subject="two:sam,owner",
        sub_shots=[
            sub_shot("two_shot", "two:sam,owner", 0, 28, azimuth=-22, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
            sub_shot("pull_back", "two:sam,owner", 28, "end", azimuth=16, azimuth_to=-20, elevation=18, elevation_to=32, fov=44, fov_to=56),
        ],
        figs={
            "sam": {"at": [-1.6, 0.0, 2.2], "facing": -35.0, "look": "owner"},
            "owner": {"at": [1.8, 0.0, 2.2], "facing": -35.0, "look": "sam"},
            "cole": {"at": [3.2, 0.0, 1.8], "facing": -140.0, "look": "sam"},
        },
        acts={"sam": [{"kind": "wave", "f": 8, "len": 28}], "owner": [{"kind": "thumbsUp", "f": 12, "len": 28}]},
        raw={"blockProps": bp18, "texts": tx18,
             "items": item_rain_burst("emerald", (0.0, 5.2, 2.6), count=10, spread=2.2, f=6, stagger=2, land_y=0.2),
             "bursts": [{"f": 10, "kind": "sparkle", "at": [0.0, 3.0, 2.4], "n": 24, "color": "#FDE047"}]})

    add("24", "two_shot", 36, set_name="ice-canal-day", subject="two:cole,sam",
        azimuth=18, azimuth_to=-14, elevation=8, elevation_to=2, fov=40, fov_to=34,
        figs={"cole": {"at": "prev", "look": "sam"}},
        acts={"cole": [{"kind": "thumbsUp", "f": 10, "len": 26}]})

    add("25", "hero_low", 48, set_name="ice-canal-day", subject="sam",
        azimuth=14, azimuth_to=30, elevation=12, elevation_to=22, fov=52, fov_to=42,
        figs={"sam": {"at": "prev", "look": "owner"}},
        acts={"sam": [{"kind": "wave", "f": 8, "len": 28}]},
        raw={"blockProps": bp18, "texts": tx18})

    add("26", "sky_jump", 60, set_name="ice-canal-day", subject="two:sam,owner",
        sub_shots=[
            sub_shot("two_shot", "two:sam,owner", 0, 30, azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
            sub_shot("pull_back", "two:sam,owner", 30, "end", azimuth=-16, azimuth_to=12, elevation=12, elevation_to=28, fov=44, fov_to=56),
        ],
        figs={"owner": walk_path([[1.8, 0.0, 2.2], [1.2, 0.0, 2.4]], start=0, speed=0.03, look="sam")},
        acts={"sam": [{"kind": "wave", "f": 22, "len": 28}], "owner": [{"kind": "thumbsUp", "f": 24, "len": 28}]},
        raw={"blockProps": bp18, "texts": tx18, "endToast": "Subscribed!"})

    _write_shots_json(PROJ, meta)
    sb.write(PROJ)
    (PROJ / "sets" / "anchors.json").write_text(
        json.dumps({"defaultSet": "ice-canal-day", "shots": anchors_by_shot}, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
