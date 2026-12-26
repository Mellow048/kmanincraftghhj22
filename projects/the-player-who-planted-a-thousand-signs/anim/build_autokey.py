#!/usr/bin/env python3
"""Build 26-shot ServerLore choreography for `the-player-who-planted-a-thousand-signs`."""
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
        "leo": {"mob": "player", "skin": "wide/server_hero", "h": 1.8, "tag": "Leo"},
        "rex": {"mob": "player", "skin": "wide/server_bully", "h": 1.8, "tag": "Rex"},
        "mina": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8, "tag": "Mina"},
        "owner": {
            "mob": "player", "skin": "wide/server_owner", "h": 1.8, "tag": "Owner",
            "wear": [wear_accessory("crown")],
        },
        "golem": {"mob": "iron_golem", "h": 2.7},
    }
    sb = ShotBuilder("server-lore", cast=cast, default_set="spawn-meadow-day")
    meta: list[tuple[str, str, int]] = []
    anchors_by_shot: dict[str, str] = {}
    prev_set_name = None
    last_pos: dict[str, list[float]] = {}

    def add(sid: str, preset: str, dur_f: int, **kwargs) -> None:
        nonlocal prev_set_name, last_pos
        sn = kwargs.get("set_name", "spawn-meadow-day")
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
        if sid in ['08'] and not kwargs.get("sub_shots"):
            _subj = kwargs.get("subject", "hero")
            kwargs["sub_shots"] = [
                sub_shot(preset, _subj, 0, max(16, int(dur_f // 2)), azimuth=-20, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
                sub_shot("birds_eye" if preset != "birds_eye" else "two_shot", _subj, max(16, int(dur_f // 2)), "end", azimuth=18, azimuth_to=-16, elevation=34 if preset != "birds_eye" else 12, elevation_to=14, fov=46, fov_to=38),
            ]
        sb.add_shot(sid, shot=preset, **kwargs)
        prev_set_name = sn
        last_pos = new_pos

    bp1k, tx1k = _bb([0.0, 5.2, -9.0], "1000 SIGNS")
    bp_home, tx_home = _bb([0.0, 5.4, -1.6], "HOME!")

    # --- ACT 1: BRIGHT SMP SPAWN & SIGN RING (01-06, spawn-meadow-day) ---
    add("01", "wide", 64, set_name="spawn-meadow-day", subject="two:leo,rex",
        sub_shots=[
            sub_shot("crane_dive", "two:leo,rex", 0, 30, azimuth=-24, azimuth_to=14, elevation=54, elevation_to=13, fov=56, fov_to=46),
            sub_shot("two_shot", "two:leo,rex", 30, "end", azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
        ],
        figs={
            "leo": walk_path([[0.0, 0.0, 0.6], [0.0, 0.0, 1.2]], start=0, speed=0.04, look="rex"),
            "rex": walk_path([[2.8, 0.0, 2.8], [2.2, 0.0, 2.4]], start=0, speed=0.04, look="leo"),
            "mina": {"at": [-2.6, 0.0, 2.8], "facing": 25.0, "look": "leo"},
            "golem": {"at": [-2.2, 0.0, -1.2], "facing": 20.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "crouch", "f": 10, "len": 28}], "rex": [{"kind": "point", "f": 14, "len": 26}]},
        props=[hold_item("leo", "oak_sign")],
        raw={"blockProps": bp1k, "texts": tx1k,
             "chatHud": [{"f": 4, "text": "Leo joined the game", "color": "#fef08a"}, {"f": 26, "text": "<Rex> lol what", "color": "#f8fafc"}]})

    add("02", "birds_eye", 48, set_name="spawn-meadow-day", subject="two:leo,mina",
        azimuth=24, azimuth_to=-20, elevation=42, elevation_to=16, fov=56, fov_to=44,
        figs={
            "leo": {"at": "prev", "look": "mina"},
            "mina": walk_path([[-2.6, 0.0, 2.8], [-2.0, 0.0, 2.2]], start=0, speed=0.04, look="leo"),
        },
        acts={"leo": [{"kind": "shrug", "f": 10, "len": 26}]},
        props=[hold_item("leo", "oak_sign")],
        raw={"chatHud": [{"f": 6, "text": "<Mina> broken keyboard?", "color": "#f8fafc"}]})

    add("03", "hero_low", 50, set_name="spawn-meadow-day", subject="leo",
        azimuth=-40, azimuth_to=-4, elevation=2, elevation_to=14, fov=48, fov_to=39, headroom=0.24,
        figs={"leo": walk_path([[0.0, 0.0, 1.2], [0.4, 0.0, 1.6]], start=0, speed=0.04, look="rex"),
              "golem": walk_path([[-2.2, 0.0, -1.2], [-1.2, 0.0, -0.6]], start=0, speed=0.06, look="leo")},
        acts={"leo": [{"kind": "swing", "f": 10, "len": 16}]},
        props=[hold_item("leo", "oak_sign")],
        raw={"bursts": [{"f": 16, "kind": "dust", "at": [0.4, 0.4, 2.0], "n": 14, "color": "#A67B5B"}],
             "worldMarks": [chat_bubble([0.4, 0.0, 1.6], "WAIT", f=8)]})

    add("04", "quote_punch", 52, set_name="spawn-meadow-day", subject="rex",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"rex": walk_path([[2.2, 0.0, 2.4], [1.8, 0.0, 2.0]], start=0, speed=0.04, look="leo")},
        acts={"rex": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": 10, "len": 26}]},
        raw={"worldMarks": [chat_bubble([1.8, 0.0, 2.0], "BAN SPAMMER!", f=4)],
             "chatHud": [{"f": 6, "text": "<Rex> ban the sign guy!", "color": "#fca5a5"}],
             "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    add("05", "closeup", 48, set_name="spawn-meadow-day", subject="two:golem,leo",
        azimuth=-22, azimuth_to=16, elevation=10, elevation_to=2, fov=42, fov_to=34, blend=0,
        figs={"golem": walk_path([[-1.2, 0.0, -0.6], [-0.4, 0.0, 0.2]], start=0, speed=0.04, look="leo")},
        acts={"golem": [{"kind": "nod", "f": 10, "len": 26}]})

    add("06", "quote_punch", 52, set_name="spawn-meadow-day", subject="mina",
        azimuth=24, azimuth_to=-6, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"mina": walk_path([[-2.0, 0.0, 2.2], [-1.4, 0.0, 2.0]], start=0, speed=0.04, look="leo")},
        acts={"mina": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "doubleTake", "f": 14, "len": 24}]},
        raw={"eyelids": [[0, 0.0], [10, 0.92], [28, 0.92], [44, 0.0]],
             "worldMarks": [chat_bubble([-1.4, 0.0, 2.0], "WHY 1 WORD?", f=4)]})

    # --- ACT 2: NIGHT MOCKERY & GRIEFING (07-12, spawn-meadow-day -> crater-night!) ---
    add("07", "high_angle", 48, set_name="spawn-dawn-circle", cut=True, subject="leo",
        azimuth=-26, azimuth_to=16, elevation=26, elevation_to=12, fov=54, fov_to=44,
        figs={
            "leo": walk_path([[0.0, 0.0, 1.4], [0.0, 0.0, -1.6]], start=0, speed=0.07, look="rex"),
            "rex": {"at": [2.6, 0.0, 2.2], "facing": -140.0, "look": "leo"},
            "mina": {"at": [-2.6, 0.0, 2.0], "facing": 140.0, "look": "leo"},
        },
        props=[hold_item("leo", "oak_sign")])

    add("08", "birds_eye", 46, set_name="spawn-dawn-circle", subject="two:leo,rex",
        azimuth=22, azimuth_to=-18, elevation=38, elevation_to=16, fov=54, fov_to=44,
        figs={"leo": walk_path([[0.0, 0.0, -1.6], [0.8, 0.0, -0.6]], start=0, speed=0.04, look="rex")},
        acts={"leo": [{"kind": "crouch", "f": 8, "len": 26}]},
        raw={"worldMarks": [chat_bubble([0.8, 0.0, -0.6], "STOP. HOLE.", f=4)]})

    add("09", "two_shot", 52, set_name="spawn-dawn-circle", subject="two:rex,leo",
        azimuth=-20, azimuth_to=20, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={
            "rex": walk_path([[2.6, 0.0, 2.2], [2.0, 0.0, 1.6]], start=0, speed=0.04, look="leo"),
            "leo": {"at": "prev", "look": "rex"},
        },
        acts={"rex": [{"kind": "swing", "f": 8, "len": 16}]},
        props=[hold_item("rex", "wooden_axe")],
        raw={"chatHud": [{"f": 8, "text": "<Rex> lol noob", "color": "#fca5a5"}]})

    add("10", "two_shot", 48, set_name="spawn-dawn-circle", subject="two:leo,rex",
        azimuth=18, azimuth_to=-16, elevation=8, elevation_to=2, fov=46, fov_to=38,
        figs={"leo": {"at": "prev", "look": "rex"}},
        acts={"leo": [{"kind": "nod", "f": 10, "len": 28}]})

    add("11", "wide", 54, set_name="crater-night", cut=True, subject="rex",
        sub_shots=[
            sub_shot("birds_eye", "rex", 0, 26, azimuth=-26, azimuth_to=14, elevation=44, elevation_to=20, fov=56, fov_to=44),
            sub_shot("follow_cam", "rex", 26, "end", azimuth=18, azimuth_to=-12, elevation=10, fov=46, fov_to=38, headroom=0.30),
        ],
        figs={
            "rex": walk_path([[3.4, 0.0, 3.0], [0.8, 0.0, 1.2]], start=0, speed=0.07, sneak=True),
            "leo": {"at": [-1.0, 0.0, 2.8], "facing": -140.0, "look": "rex"},
            "mina": {"at": [-4.0, 0.0, 3.4], "facing": 140.0, "look": "rex"},
            "owner": {"at": [3.1, 0.0, 3.6], "facing": -140.0, "look": "rex"},
        },
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("12", "hero_low", 50, set_name="crater-night", subject="rex",
        azimuth=30, azimuth_to=-10, elevation=2, elevation_to=18, fov=54, fov_to=42,
        figs={"rex": walk_path([[0.8, 0.0, 1.2], [2.4, 0.0, 2.2]], start=8, speed=0.08, look="leo"),
              "owner": {"at": [3.1, 0.0, 3.6], "facing": -140.0, "look": "rex"}},
        acts={"rex": [{"kind": "swing", "f": 4, "len": 14}]},
        raw={"shake": [[10, 0.4], [26, 0.0]],
             "bursts": [{"f": 10, "kind": "smoke", "at": [0.0, 1.4, -2.6], "n": 28, "color": "#2f2f2f"}]})

    # --- ACT 3: CRATER HEARTBREAK & SILENCE TURN (13-18, crater-night) ---
    add("13", "birds_eye", 48, set_name="crater-night", subject="two:leo,mina",
        azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={
            "leo": walk_path([[-1.0, 0.0, 2.8], [-0.3, 0.0, 2.55]], start=0, speed=0.04, look="mina"),
            "mina": {"at": [-4.0, 0.0, 3.4], "facing": -127.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "headDrop", "f": 12, "len": 26}]})

    add("14", "two_shot", 50, set_name="crater-night", subject="two:mina,leo",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"mina": walk_path([[-4.0, 0.0, 3.4], [-2.8, 0.0, 2.8]], start=0, speed=0.04, look="leo")},
        acts={"mina": [{"kind": "headShake", "f": 8, "len": 28}]},
        raw={"chatHud": [{"f": 6, "text": "<Rex> Leo blew up the bridge!", "color": "#fca5a5"}]})

    add("15", "closeup", 54, set_name="crater-night", subject="leo",
        azimuth=-18, azimuth_to=14, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={"leo": walk_path([[-0.4, 0.0, 2.4], [0.2, 0.0, 2.4]], start=0, speed=0.03, look="mina")},
        acts={"leo": [{"kind": "crouch", "f": 10, "len": 28}]},
        props=[hold_item("leo", "lantern")],
        raw={"worldMarks": [chat_bubble([0.2, 0.0, 2.4], "I TRIED", f=8)],
             "bursts": [{"f": 18, "kind": "sparkle", "at": [0.2, 0.8, 2.8], "n": 10, "color": "#38BDF8"}]})

    add("16", "pull_back", 56, set_name="crater-night", subject="leo",
        sub_shots=[
            sub_shot("three_quarter", "leo", 0, 28, azimuth=16, azimuth_to=-24, elevation=10, elevation_to=16, fov=44, fov_to=40),
            sub_shot("pull_back", "leo", 28, "end", azimuth=-24, azimuth_to=8, elevation=18, elevation_to=30, fov=44, fov_to=56),
        ],
        figs={"leo": {"at": "prev"}},
        acts={"leo": [{"kind": "headDrop", "f": 10, "len": 36}]},
        raw={"chatHud": [{"f": 28, "text": "Leo left the game", "color": "#cbd5e1"}]})

    add("17", "three_quarter", 58, set_name="spawn-dawn-circle", cut=True, subject="owner",
        azimuth=-20, azimuth_to=14, elevation=16, elevation_to=12, fov=44, fov_to=38,
        figs={
            "owner": walk_path([[2.2, 0.0, 3.0], [1.4, 0.0, 2.2]], start=0, speed=0.05, look="leo"),
            "leo": {"at": [-2.0, 0.0, 2.2], "facing": 35.0, "look": "owner"},
            "mina": {"at": [-2.8, 0.0, 2.8], "facing": -96.0, "look": "owner"},
            "rex": {"at": [2.8, 0.0, 2.8], "facing": -35.0, "look": "owner"},
        },
        acts={"owner": [{"kind": "headDrop", "f": 20, "len": 30}]})

    add("18", "crane_dive", 52, set_name="spawn-dawn-circle", subject="owner",
        azimuth=-28, azimuth_to=18, elevation=46, elevation_to=14, fov=56, fov_to=44,
        figs={"owner": {"at": "prev"}},
        acts={"owner": [{"kind": "doubleTake", "f": 14, "len": 26}]},
        raw={"flashback": flashback_grade(0, 52, 0.8)})

    # --- ACT 4: BRIGHT PIER REBUILD & WELCOME RING (19-26, pier-day, cut #3) ---
    add("19", "quote_punch", 54, set_name="pier-day", cut=True, subject="owner",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={
            "owner": walk_path([[-2.4, 0.0, 3.0], [-1.2, 0.0, 2.2]], start=0, speed=0.05, look="mina"),
            "mina": {"at": [1.8, 0.0, 2.8], "facing": 140.0, "look": "owner"},
            "rex": {"at": [3.4, 0.0, 2.0], "facing": 138.0, "look": "owner"},
            "leo": {"at": [-3.6, 0.0, 2.2], "facing": -138.0, "look": "owner"},
        },
        acts={"owner": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": 12, "len": 26}]},
        raw={"worldMarks": [chat_bubble([-1.2, 0.0, 2.2], "CHECK COORDS!", f=4)],
             "chatHud": [{"f": 6, "text": "<Owner> Leo saved 5 houses!", "color": "#86efac"}],
             "whip": [{"f": 0, "dir": -1, "dur": 6}]})

    add("20", "birds_eye", 46, set_name="pier-day", subject="two:owner,mina",
        azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={"mina": walk_path([[1.8, 0.0, 2.8], [1.0, 0.0, 2.0]], start=0, speed=0.04, look="owner")},
        acts={"owner": [{"kind": "wave", "f": 8, "len": 26}]})

    add("21", "two_shot", 50, set_name="pier-day", subject="two:mina,owner",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=18, fov=50, fov_to=42,
        figs={"mina": walk_path([[1.2, 0.0, 2.0], [0.3, 0.0, 2.16]], start=0, speed=0.04, look="owner")},
        acts={"mina": [{"kind": "swing", "f": 10, "len": 16}]},
        props=[hold_item("mina", "quartz_block")])

    add("22", "two_shot", 50, set_name="pier-day", subject="two:rex,leo",
        azimuth=-22, azimuth_to=18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"rex": walk_path([[3.4, 0.0, 2.0], [1.8, 0.0, 2.4]], start=0, speed=0.05, look="leo")},
        acts={"rex": [{"kind": "headDrop", "f": 10, "len": 26}]},
        props=[hold_item("rex", "oak_planks")],
        raw={"chatHud": [{"f": 6, "text": "<Rex> sorry Leo...", "color": "#fef08a"}]})

    add("23", "pull_back", 58, set_name="pier-day", subject="two:owner,leo",
        sub_shots=[
            sub_shot("two_shot", "two:owner,leo", 0, 28, azimuth=-22, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
            sub_shot("pull_back", "two:owner,leo", 28, "end", azimuth=16, azimuth_to=-20, elevation=18, elevation_to=32, fov=44, fov_to=56),
        ],
        figs={"leo": walk_path([[-3.6, 0.0, 2.2], [-1.8, 0.0, 2.4]], start=0, speed=0.05, look="owner")},
        acts={"owner": [{"kind": "thumbsUp", "f": 8, "len": 28}], "mina": [{"kind": "wave", "f": 12, "len": 28}]},
        raw={"blockProps": bp_home, "texts": tx_home,
             "items": item_rain_burst("emerald", (0.0, 5.2, 2.8), count=10, spread=2.2, f=6, stagger=2, land_y=0.2),
             "bursts": [{"f": 10, "kind": "sparkle", "at": [0.0, 3.0, 2.4], "n": 24, "color": "#FFFFFF"}]})

    add("24", "hero_low", 48, set_name="pier-day", subject="leo",
        azimuth=12, azimuth_to=30, elevation=12, elevation_to=22, fov=54, fov_to=42,
        figs={"leo": {"at": "prev", "look": "owner"}},
        acts={"leo": [{"kind": "wave", "f": 8, "len": 28}]},
        raw={"blockProps": bp_home, "texts": tx_home,
             "chatHud": [{"f": 4, "text": "Leo joined the game", "color": "#fef08a"}]})

    add("25", "closeup", 48, set_name="spawn-meadow-day", cut=True, subject="two:leo,mina",
        azimuth=-20, azimuth_to=16, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={
            "leo": walk_path([[-2.0, 0.0, 2.4], [-1.1, 0.0, 2.4]], start=0, speed=0.04, look="mina"),
            "mina": {"at": [1.4, 0.0, 2.4], "facing": 140.0, "look": "leo"},
            "owner": {"at": [3.0, 0.0, 2.8], "facing": 140.0, "look": "leo"},
        },
        acts={"leo": [{"kind": "wave", "f": 8, "len": 28}], "mina": [{"kind": "thumbsUp", "f": 12, "len": 26}]})

    add("26", "sky_jump", 60, set_name="spawn-meadow-day", subject="two:leo,owner",
        sub_shots=[
            sub_shot("two_shot", "two:leo,owner", 0, 30, azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
            sub_shot("pull_back", "two:leo,owner", 30, "end", azimuth=-16, azimuth_to=12, elevation=12, elevation_to=28, fov=44, fov_to=56),
        ],
        figs={"owner": walk_path([[3.0, 0.0, 2.8], [2.4, 0.0, 2.4]], start=0, speed=0.03, look="leo")},
        acts={"leo": [{"kind": "wave", "f": 22, "len": 28}], "owner": [{"kind": "thumbsUp", "f": 24, "len": 28}]},
        raw={"blockProps": bp1k, "texts": tx1k, "endToast": "Subscribed!"})

    _write_shots_json(PROJ, meta)
    sb.write(PROJ)
    (PROJ / "sets" / "anchors.json").write_text(
        json.dumps({"defaultSet": "spawn-meadow-day", "shots": anchors_by_shot}, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
