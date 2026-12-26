#!/usr/bin/env python3
"""Build 26-shot ServerLore choreography for `the-player-who-built-a-wall-around-one-flower`."""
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
        "milo": {"mob": "player", "skin": "wide/server_hero", "h": 1.8, "tag": "Milo"},
        "jade": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8, "tag": "Jade"},
        "kyle": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8, "tag": "Kyle"},
        "owner": {
            "mob": "player", "skin": "wide/server_owner", "h": 1.8, "tag": "Owner",
            "wear": [wear_accessory("crown")],
        },
        "golem": {"mob": "iron_golem", "h": 2.7},
    }
    sb = ShotBuilder("server-lore", cast=cast, default_set="poppy-fort-day")
    meta: list[tuple[str, str, int]] = []
    anchors_by_shot: dict[str, str] = {}
    prev_set_name = None
    last_pos: dict[str, list[float]] = {}

    def add(sid: str, preset: str, dur_f: int, **kwargs) -> None:
        nonlocal prev_set_name, last_pos
        sn = kwargs.get("set_name", "poppy-fort-day")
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
        if sid in ['04', '15', '16'] and not kwargs.get("sub_shots"):
            _subj = kwargs.get("subject", "hero")
            _a0, _a1 = {'04': (30, 34), '15': (48, 62), '16': (48, 62)}[sid]
            _b0, _b1 = {'04': (18, -16), '15': (18, -16), '16': (48, 30)}[sid]
            kwargs["sub_shots"] = [
                sub_shot(preset, _subj, 0, max(16, int(dur_f // 2)), azimuth=_a0, azimuth_to=_a1, elevation=14, elevation_to=20, fov=48, fov_to=40),
                sub_shot("birds_eye" if preset != "birds_eye" else "two_shot", _subj, max(16, int(dur_f // 2)), "end", azimuth=_b0, azimuth_to=_b1, elevation=34 if preset != "birds_eye" else 12, elevation_to=14, fov=46, fov_to=38),
            ]
        sb.add_shot(sid, shot=preset, **kwargs)
        prev_set_name = sn
        last_pos = new_pos

    bp_500, tx_500 = _bb([0.0, 5.2, -1.6], "500 BLOCKS!")
    bp_mom, tx_mom = _bb([0.0, 5.2, -1.6], "MOM'S FLOWER")

    # --- ACT 1: POPPY FORTRESS DAY (01-06) ---
    add("01", "wide", 64, set_name="poppy-fort-day", subject="two:milo,jade",
        sub_shots=[
            sub_shot("crane_dive", "two:milo,jade", 0, 30, azimuth=-24, azimuth_to=14, elevation=54, elevation_to=13, fov=56, fov_to=46),
            sub_shot("two_shot", "two:milo,jade", 30, "end", azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
        ],
        figs={
            "milo": walk_path([[-2.2, 0.0, 2.0], [-1.4, 0.0, 2.2]], start=0, speed=0.04, look="jade"),
            "jade": walk_path([[2.4, 0.0, 2.0], [1.8, 0.0, 2.2]], start=0, speed=0.04, look="milo"),
            "kyle": {"at": [3.2, 0.0, 3.0], "facing": -145.0, "look": "milo"},
            "golem": {"at": [-4.6, 0.0, 4.4], "facing": 35.0, "look": "milo"},
        },
        acts={"milo": [{"kind": "crouch", "f": 10, "len": 26}], "jade": [{"kind": "point", "f": 14, "len": 26}]},
        props=[hold_item("milo", "cobblestone")],
        raw={"blockProps": bp_500, "texts": tx_500,
             "chatHud": [{"f": 4, "text": "<Jade> 500 blocks for 1 flower??", "color": "#fca5a5"}]})

    add("02", "birds_eye", 38, set_name="poppy-fort-day", subject="two:milo,golem",
        azimuth=24, azimuth_to=-20, elevation=42, elevation_to=16, fov=56, fov_to=44,
        figs={"milo": {"at": "prev", "look": "jade"}},
        acts={"milo": [{"kind": "nod", "f": 8, "len": 22}]},
        props=[hold_item("milo", "poppy")],
        raw={"blockProps": bp_500, "texts": tx_500})

    add("03", "hero_low", 62, set_name="poppy-fort-day", subject="milo",
        azimuth=-26, azimuth_to=14, elevation=2, elevation_to=14, fov=48, fov_to=39,
        figs={"milo": walk_path([[-1.4, 0.0, 2.2], [-0.8, 0.0, 2.0]], start=0, speed=0.04, look="jade")},
        acts={"milo": [{"kind": "swing", "f": 10, "len": 16}]},
        props=[hold_item("milo", "cobblestone")],
        raw={"bursts": [{"f": 16, "kind": "dust", "at": [-0.4, 0.6, 2.0], "n": 14, "color": "#9ca3af"}]})

    add("04", "quote_punch", 52, set_name="poppy-fort-day", subject="jade",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"jade": {"at": "prev", "look": "milo"}},
        acts={"jade": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": 10, "len": 26}]},
        raw={"worldMarks": [chat_bubble([1.8, 0.0, 2.2], "500 BLOCKS?!", f=4)], "whip": [{"f": 0, "dir": 1, "dur": 6}]})

    add("05", "two_shot", 36, set_name="poppy-fort-day", subject="two:kyle,milo",
        azimuth=-22, azimuth_to=18, elevation=10, elevation_to=18, fov=48, fov_to=40,
        figs={
            "kyle": walk_path([[3.2, 0.0, 3.0], [2.4, 0.0, 2.6]], start=0, speed=0.04, look="milo"),
            "milo": {"at": [-0.8, 0.0, 2.0], "facing": -90.0, "look": "kyle"},
        },
        acts={"kyle": [{"kind": "swing", "f": 8, "len": 16}]},
        props=[hold_item("kyle", "iron_axe")])

    add("06", "closeup", 64, set_name="poppy-fort-day", subject="two:golem,milo",
        azimuth=20, azimuth_to=-14, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={"golem": walk_path([[-4.6, 0.0, 4.4], [-4.2, 0.0, 4.2]], start=0, speed=0.03, look="milo")},
        acts={"golem": [{"kind": "nod", "f": 10, "len": 26}]})

    # --- ACT 2: NIGHT BREACH (07-12, breach-wall-night, cut #1) ---
    add("07", "high_angle", 48, set_name="breach-wall-night", cut=True, subject="kyle",
        azimuth=12, azimuth_to=26, elevation=26, elevation_to=12, fov=54, fov_to=44,
        figs={
            "kyle": walk_path([[3.4, 0.0, 2.6], [1.8, 0.0, 2.2]], start=0, speed=0.07, sneak=True),
            "milo": {"at": [-1.8, 0.0, 2.2], "facing": 35.0, "look": "kyle"},
            "golem": {"at": [-3.4, 0.0, 2.8], "facing": 30.0, "look": "kyle"},
            "jade": {"at": [3.2, 0.0, 1.4], "facing": -145.0, "look": "kyle"},
        },
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("08", "birds_eye", 36, set_name="breach-wall-night", subject="milo",
        azimuth=56, azimuth_to=20, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={"milo": walk_path([[-1.8, 0.0, 2.2], [-1.2, 0.0, 2.0]], start=0, speed=0.04, look="kyle")},
        acts={"milo": [{"kind": "crouch", "f": 8, "len": 22}]})

    add("09", "quote_punch", 52, set_name="breach-wall-night", subject="kyle",
        azimuth=24, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"kyle": {"at": "prev", "look": "milo"}},
        acts={"kyle": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "swing", "f": 10, "len": 16}]},
        props=[hold_item("kyle", "iron_axe")],
        raw={"worldMarks": [chat_bubble([1.8, 0.0, 2.2], "TEAR IT DOWN!", f=4)]})

    add("10", "two_shot", 42, set_name="breach-wall-night", subject="two:golem,kyle",
        azimuth=-20, azimuth_to=18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={
            "golem": {"at": [-3.0, 0.0, 2.2], "facing": -80.0, "look": "kyle"},
            "kyle": {"at": [1.8, 0.0, 2.2], "facing": -85.0, "look": "golem"},
        },
        acts={"golem": [{"kind": "nod", "f": 8, "len": 24}]})

    add("11", "hero_low", 58, set_name="breach-wall-night", subject="kyle",
        azimuth=-24, azimuth_to=18, elevation=2, elevation_to=16, fov=54, fov_to=42,
        figs={"kyle": walk_path([[1.8, 0.0, 2.2], [1.2, 0.0, 2.0]], start=0, speed=0.05, look="milo")},
        acts={"kyle": [{"kind": "swing", "f": 8, "len": 16}]},
        raw={"shake": [[12, 0.3], [24, 0.0]],
             "bursts": [{"f": 12, "kind": "dust", "at": [0.8, 1.2, 1.6], "n": 24, "color": "#9ca3af"}]})

    add("12", "two_shot", 36, set_name="breach-wall-night", subject="two:milo,kyle",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={
            "milo": walk_path([[-1.2, 0.0, 2.0], [-0.6, 0.0, 2.2]], start=0, speed=0.04, look="kyle"),
            "kyle": {"at": [1.2, 0.0, 2.0], "facing": 95.0, "look": "milo"},
        },
        acts={"milo": [{"kind": "crouch", "f": 8, "len": 22}]})

    # --- ACT 3: DISCOVERY & SILENCE SIGN REVEAL (13-18, poppy-fort-day, cut #2) ---
    add("13", "high_angle", 48, set_name="poppy-fort-day", cut=True, subject="jade",
        azimuth=-26, azimuth_to=16, elevation=26, elevation_to=12, fov=54, fov_to=44,
        figs={
            "jade": walk_path([[2.6, 0.0, 2.8], [1.2, 0.0, 2.2]], start=0, speed=0.06, look="milo"),
            "milo": {"at": [-1.8, 0.0, 2.2], "facing": 30.0, "look": "jade"},
            "owner": {"at": [3.0, 0.0, 1.4], "facing": -145.0, "look": "milo"},
            "kyle": {"at": [-3.4, 0.0, 2.6], "facing": 30.0, "look": "milo"},
        },
        props=[hold_item("jade", "lantern")],
        raw={"whip": [{"f": 0, "dir": 1, "dur": 7}]})

    add("14", "two_shot", 36, set_name="poppy-fort-day", subject="two:jade,milo",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=18, fov=48, fov_to=40,
        figs={
            "jade": {"at": "prev", "look": "milo"},
            "milo": {"at": [-1.8, 0.0, 2.2], "facing": 90.0, "look": "jade"},
        },
        acts={"jade": [{"kind": "headDrop", "f": 8, "len": 22}]})

    add("15", "two_shot", 50, set_name="poppy-fort-day", subject="two:milo,jade",
        azimuth=-20, azimuth_to=14, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={"milo": {"at": "prev", "look": "jade"}},
        acts={"milo": [{"kind": "headDrop", "f": 10, "len": 28}]},
        raw={"worldMarks": [chat_bubble([-1.8, 0.0, 2.2], "MOM'S FLOWER", f=8)]})

    add("16", "quote_punch", 62, set_name="poppy-fort-day", subject="owner",
        azimuth=26, azimuth_to=-8, elevation=6, elevation_to=2, fov=42, fov_to=34,
        figs={"owner": walk_path([[3.0, 0.0, 1.4], [2.2, 0.0, 1.8]], start=0, speed=0.04, look="milo")},
        acts={"owner": [{"kind": "talk", "f": 0, "len": 40}, {"kind": "point", "f": 14, "len": 26}]},
        raw={"worldMarks": [chat_bubble([2.2, 0.0, 1.8], "READ SIGN!", f=4)]})

    add("17", "birds_eye", 46, set_name="poppy-fort-day", subject="two:owner,milo",
        azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={"milo": {"at": "prev"}},
        acts={"owner": [{"kind": "headDrop", "f": 10, "len": 26}]},
        raw={"blockProps": bp_mom, "texts": tx_mom})

    add("18", "crane_dive", 52, set_name="poppy-fort-day", subject="milo",
        azimuth=-28, azimuth_to=18, elevation=46, elevation_to=14, fov=56, fov_to=44,
        figs={"milo": {"at": "prev"}},
        acts={"milo": [{"kind": "nod", "f": 10, "len": 26}]},
        raw={"flashback": flashback_grade(0, 52, 0.85)})

    # --- ACT 4: SUNLIT GLASS GARDEN (19-26, glass-garden-day, cut #3 -> poppy-fort-day callback) ---
    add("19", "hero_low", 50, set_name="glass-garden-day", cut=True, subject="owner",
        azimuth=18, azimuth_to=-16, elevation=2, elevation_to=14, fov=48, fov_to=38,
        figs={
            "owner": walk_path([[2.2, 0.0, 2.0], [1.4, 0.0, 2.2]], start=0, speed=0.04, look="milo"),
            "milo": {"at": [-1.8, 0.0, 2.2], "facing": 30.0, "look": "owner"},
            "jade": {"at": [-3.0, 0.0, 1.6], "facing": 30.0, "look": "owner"},
            "kyle": {"at": [3.2, 0.0, 2.8], "facing": -145.0, "look": "milo"},
        },
        acts={"owner": [{"kind": "wave", "f": 10, "len": 26}]},
        props=[hold_item("owner", "glass")],
        raw={"whip": [{"f": 0, "dir": -1, "dur": 6}]})

    add("20", "birds_eye", 38, set_name="glass-garden-day", subject="two:jade,milo",
        azimuth=-22, azimuth_to=18, elevation=38, elevation_to=16, fov=56, fov_to=44,
        figs={"jade": walk_path([[-3.0, 0.0, 1.6], [-2.4, 0.0, 2.0]], start=0, speed=0.04, look="milo")},
        acts={"jade": [{"kind": "thumbsUp", "f": 8, "len": 24}]},
        props=[hold_item("jade", "poppy")])

    add("21", "two_shot", 54, set_name="glass-garden-day", subject="two:kyle,milo",
        azimuth=-22, azimuth_to=18, elevation=10, elevation_to=16, fov=48, fov_to=40,
        figs={"kyle": walk_path([[3.2, 0.0, 2.8], [2.2, 0.0, 2.4]], start=0, speed=0.04, look="milo")},
        acts={"kyle": [{"kind": "headDrop", "f": 10, "len": 28}]},
        props=[hold_item("kyle", "iron_axe")],
        raw={"chatHud": [{"f": 6, "text": "<Kyle> sorry Milo...", "color": "#fef08a"}]})

    add("22", "two_shot", 36, set_name="glass-garden-day", subject="two:owner,milo",
        azimuth=20, azimuth_to=-16, elevation=10, elevation_to=18, fov=50, fov_to=42,
        figs={"owner": {"at": "prev", "look": "milo"}},
        acts={"owner": [{"kind": "swing", "f": 8, "len": 16}]},
        props=[hold_item("owner", "glass")])

    add("23", "pull_back", 60, set_name="glass-garden-day", subject="two:milo,owner",
        sub_shots=[
            sub_shot("two_shot", "two:milo,owner", 0, 28, azimuth=-22, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
            sub_shot("pull_back", "two:milo,owner", 28, "end", azimuth=16, azimuth_to=-20, elevation=18, elevation_to=32, fov=44, fov_to=56),
        ],
        figs={"milo": {"at": [-1.4, 0.0, 2.2], "facing": -70.0, "look": "owner"}},
        acts={"milo": [{"kind": "wave", "f": 8, "len": 28}], "owner": [{"kind": "thumbsUp", "f": 12, "len": 28}]},
        raw={"blockProps": bp_mom, "texts": tx_mom,
             "items": item_rain_burst("poppy", (0.0, 5.2, 2.6), count=10, spread=2.2, f=6, stagger=2, land_y=0.2),
             "bursts": [{"f": 10, "kind": "sparkle", "at": [0.0, 3.0, 2.4], "n": 24, "color": "#FDE047"}]})

    add("24", "closeup", 38, set_name="glass-garden-day", subject="two:jade,milo",
        azimuth=18, azimuth_to=-14, elevation=8, elevation_to=2, fov=42, fov_to=34,
        figs={"jade": {"at": "prev", "look": "milo"}},
        acts={"jade": [{"kind": "thumbsUp", "f": 8, "len": 24}]})

    add("25", "high_angle", 48, set_name="poppy-fort-day", cut=True, subject="two:milo,jade",
        azimuth=-22, azimuth_to=18, elevation=24, elevation_to=12, fov=54, fov_to=42,
        figs={
            "milo": {"at": [-1.2, 0.0, 2.2], "facing": -70.0, "look": "jade"},
            "jade": {"at": [1.8, 0.0, 2.4], "facing": -65.0, "look": "milo"},
        },
        acts={"milo": [{"kind": "wave", "f": 8, "len": 26}], "jade": [{"kind": "wave", "f": 10, "len": 26}]})

    add("26", "sky_jump", 62, set_name="poppy-fort-day", subject="two:milo,jade",
        sub_shots=[
            sub_shot("two_shot", "two:milo,jade", 0, 30, azimuth=16, azimuth_to=-14, elevation=9, fov=48, fov_to=40),
            sub_shot("pull_back", "two:milo,jade", 30, "end", azimuth=-16, azimuth_to=12, elevation=12, elevation_to=28, fov=44, fov_to=56),
        ],
        figs={"jade": walk_path([[1.8, 0.0, 2.4], [1.2, 0.0, 2.2]], start=0, speed=0.03, look="milo")},
        acts={"milo": [{"kind": "wave", "f": 22, "len": 28}], "jade": [{"kind": "thumbsUp", "f": 24, "len": 28}]},
        raw={"blockProps": bp_mom, "texts": tx_mom})

    _write_shots_json(PROJ, meta)
    sb.write(PROJ)
    (PROJ / "sets" / "anchors.json").write_text(
        json.dumps({"defaultSet": "poppy-fort-day", "shots": anchors_by_shot}, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
