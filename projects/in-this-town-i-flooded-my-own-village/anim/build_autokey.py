#!/usr/bin/env python3
"""30-shot Viral Level 4 Remake: `in-this-town-i-flooded-my-own-village` (v4).
Implements the full Minecraft-logic story:
  - Shots 01-04: Clear hands-on digging (`iron_shovel` + dirt bursts) & pouring (`water_bucket` + splashes) around Leo's moat-ringed cottage!
  - Shots 05-06: Running MC-logic gag — Iron Golem is blind & sleeping (`ZZZ`) right past creepers!
  - Shots 07-08: Neighbor's house literally explodes (`make_boom` with flying `cells` wood/stone debris) -> persistent `town-ruins-*` craters!
  - Shots 09-11: Villagers suspect Leo is "just crazy fast at rebuilding!"
  - Shots 12-16: Pack of 3 creepers marches past sleeping Golem, blows up houses 1 by 1, villagers sprint `4.4m` to Leo's intact house!
  - Shots 17-20: Intact moat-ringed cottage reveal -> continuous chase -> creepers splash & SWIM into moat (`y=-0.55, wading=True`)!
  - Shots 21-28: Leo steps out holding 3D `shield` -> Creeper #1 hiss/swell/WHITE/`BOOM!` + realistic `eyelids` squint shut & blink open -> STILL ALIVE! -> Creeper #2 double-tap `BOOM!` -> ZERO DAMAGE! -> "Water cancels creeper blasts!"
  - Shots 29-30: Dawn role-reversal (villagers digging moats around their houses, Golem STILL asleep `ZZZ`!) -> seamless visual + audio loop (`30 -> 01`)!
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import (  # noqa: E402
    chat_bubble,
    hold_item,
    make_boom,
    make_giant_billboard,
    make_sign_board,
    run_path,
    sub_shot,
    walk_path,
    wear_accessory,
)


def _write_shots_json(proj_dir: Path, shot_presets: list[tuple[str, str, int]]) -> None:
    shots = []
    cur = 0
    for sid, preset, dur_f in shot_presets:
        shots.append({"id": sid, "a": cur, "b": cur + dur_f - 1, "trans": "cut", "cam": preset, "cues": []})
        cur += dur_f
    (proj_dir / "anim" / "shots.json").write_text(
        json.dumps({"fps": 30, "shots": shots}, indent=2) + "\n",
        encoding="utf-8",
    )


def _diag_face(ax: float, az: float, tx: float, tz: float, front_bias: float = 0.5) -> float:
    dx = tx - ax
    dz = tz - az
    bx = dx * (1.0 - front_bias * 0.45)
    bz = dz * (1.0 - front_bias) + max(0.9, abs(dx) * front_bias)
    if abs(bx) < 0.05 and abs(bz) < 0.05:
        return 0.0
    ang = -math.degrees(math.atan2(bx, bz))
    return round(max(-42.0, min(42.0, ang)), 1)


def main() -> None:
    cast = {
        "leo": {
            "mob": "player",
            "skin": "wide/itt_red",
            "h": 1.85,
            "tag": "Leo",
            "wear": [
                wear_accessory("cap", color="#2563eb"),
                wear_accessory("scarf", color="#dc2626"),
            ],
        },
        "mom": {
            "mob": "player",
            "skin": "wide/server_mom",
            "h": 1.82,
            "tag": "Mom",
            "wear": [
                wear_accessory("sun_hat", color="#e8c468"),
            ],
        },
        "mayor": {
            "mob": "villager",
            "overlays": ["type/plains", "profession/librarian"],
            "h": 1.95,
            "tag": "Mayor",
            "wear": [
                wear_accessory("crown", color="#f5c83c"),
                wear_accessory("glasses", color="#1a1f28"),
            ],
        },
        "farmer": {
            "mob": "villager",
            "overlays": ["type/plains", "profession/farmer"],
            "h": 1.95,
            "tag": "Farmer",
            "wear": [
                wear_accessory("mustache", color="#5c3a21"),
            ],
        },
        "golem": {
            "mob": "iron_golem",
            "h": 2.7,
            "tag": "Golem",
        },
        "creeper1": {"mob": "creeper", "h": 1.7, "tag": "Creeper"},
        "creeper2": {"mob": "creeper", "h": 1.7, "tag": "Creeper"},
        "creeper3": {"mob": "creeper", "h": 1.7, "tag": "Creeper"},
    }

    sb = ShotBuilder("in-this-town", cast=cast, default_set="hero-house-day", slug=PROJ.name)
    sb.cfg["maxCuts"] = 18
    meta: list[tuple[str, str, int]] = []

    def add(sid: str, preset: str, dur_f: int, **kwargs) -> None:
        meta.append((sid, preset, dur_f))
        figs = kwargs.get("figs")
        if isinstance(figs, dict):
            pos_map: dict[str, list[float]] = {}
            for aid, fv in figs.items():
                if not isinstance(fv, dict):
                    continue
                at_v = fv.get("at")
                if isinstance(at_v, list) and len(at_v) >= 3:
                    pos_map[aid] = at_v
                elif at_v == "prev" and aid in sb._prev_end_pos:
                    pos_map[aid] = sb._prev_end_pos[aid]
                elif isinstance(fv.get("walk"), dict) and fv["walk"].get("via"):
                    v0 = fv["walk"]["via"][0]
                    if isinstance(v0, list) and len(v0) >= 3:
                        pos_map[aid] = v0
                    elif v0 == "prev" and aid in sb._prev_end_pos:
                        pos_map[aid] = sb._prev_end_pos[aid]
            for aid, fv in figs.items():
                if not isinstance(fv, dict) or "walk" in fv or "facing" in fv:
                    continue
                lk = fv.get("look")
                if isinstance(lk, str) and lk in pos_map and aid in pos_map:
                    ax, _, az = pos_map[aid]
                    tx, _, tz = pos_map[lk]
                    fv["facing"] = _diag_face(ax, az, tx, tz)
                elif isinstance(lk, list) and len(lk) >= 3 and aid in pos_map:
                    ax, _, az = pos_map[aid]
                    fv["facing"] = _diag_face(ax, az, float(lk[0]), float(lk[2]))
        if sid in ['05', '06', '07', '10', '11', '13', '20', '22', '26'] and not kwargs.get("sub_shots"):
            _subj = kwargs.get("subject", "hero")
            kwargs["sub_shots"] = [
                sub_shot(preset, _subj, 0, max(16, int(dur_f // 2)), azimuth=-20, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40),
                sub_shot("birds_eye" if preset != "birds_eye" else "two_shot", _subj, max(16, int(dur_f // 2)), "end", azimuth=18, azimuth_to=-16, elevation=34 if preset != "birds_eye" else 12, elevation_to=14, fov=46, fov_to=38),
            ]
        sb.add_shot(sid, shot=preset, **kwargs)

    # Geometry cheatsheet:
    #   hero-house-*: cottage x[-2..2], z[-5..-1]; front dry island z in [-0.6..0.6];
    #                 WATER MOAT front x[-4..4], z[1..2]; outer dry grass yard z >= 3.3!
    #                 Keep dry yard actors at z >= 3.3, swimmers inside moat at y = -0.55 + wading=True!
    #   town-*:       west cottage x[-8..-4], z[-5..-1]; east cottage x[4..8], z[-5..-1];
    #                 wide dry cobble road z in [2..5] (100% solid!).

    # =========================================================================
    # ACT 1 — SETUP: Digging & pouring moat + Blind Sleeping Golem gag (01-06)
    # =========================================================================
    add(
        "01", "two_shot", 75,
        set_name="hero-house-day",
        subject="two:leo,mom",
        sub_shots=[
            sub_shot("crane_dive", "two:leo,mom", 0, 34, azimuth=-24, azimuth_to=10, elevation=48, elevation_to=12, fov=54, fov_to=46),
            sub_shot("medium", "leo", 34, "end", azimuth=10, azimuth_to=-18, elevation=5, fov=44, fov_to=37),
        ],
        figs={
            "leo": walk_path([[0.8, 0.0, 4.0], [0.2, 0.0, 3.6]], start=0, speed=0.025, look=[0.2, 0.1, 2.2]),
            "mom": {"at": [-2.0, 0.0, 3.8], "look": "leo"},
            "mayor": {"at": [-3.8, 0.0, 3.9], "look": "leo"},
        },
        acts={
            "leo": [{"kind": "reach", "f": 10, "len": 16, "target": [0.2, 0.1, 2.6]}, {"kind": "tap", "f": 28, "len": 16}, {"kind": "thumbsUp", "f": 48, "len": 22}],
            "mom": [{"kind": "headGrab", "f": 8, "len": 26}, {"kind": "headShake", "f": 38}],
            "mayor": [{"kind": "armsCrossed", "f": 10, "len": 28}, {"kind": "headShake", "f": 42}],
        },
        props=[hold_item("leo", "iron_shovel")],
        raw={
            "bursts": [{"f": 18, "at": [0.2, 0.15, 2.7], "n": 14, "colors": ["#7c5536", "#5c3d24", "#4ade80"], "cause": "moat_dig_dirt"}],
            "worldMarks": [{"at": [-2.0, 2.55, 3.8], "text": "?", "color": "#ffd84d", "scale": 0.9, "from": 20}],
        },
    )

    add(
        "02", "three_quarter", 54,
        set_name="hero-house-day",
        subject="leo",
        elevation=12, fov=48, fov_to=40, azimuth=28, azimuth_to=-6,
        figs={
            "leo": walk_path([[0.2, 0.0, 3.6], [2.2, 0.0, 3.6]], start=0, speed=0.045, facing=165.0, look=[2.0, 0.1, 2.2]),
            "mom": {"at": [-2.0, 0.0, 3.8], "look": "leo"},
            "mayor": {"at": [-3.8, 0.0, 3.9], "look": "leo"},
        },
        acts={
            "leo": [{"kind": "reach", "f": 14, "len": 16, "target": [1.8, 0.1, 2.6]}, {"kind": "tap", "f": 32, "len": 14}, {"kind": "wipeBrow", "f": 48, "len": 20}],
            "mom": [{"kind": "sigh", "f": 16, "len": 26}],
            "mayor": [{"kind": "shrug", "f": 20, "len": 24}],
        },
        props=[hold_item("leo", "iron_shovel")],
        raw={
            "bursts": [
                {"f": 18, "at": [1.2, 0.15, 2.7], "n": 14, "colors": ["#7c5536", "#5c3d24", "#6b7280"], "cause": "moat_dig_dirt"},
                {"f": 38, "at": [2.1, 0.15, 2.7], "n": 14, "colors": ["#7c5536", "#5c3d24", "#6b7280"], "cause": "moat_dig_dirt"},
            ],
        },
    )

    add(
        "03", "birds_eye", 51,
        set_name="hero-house-day",
        subject="leo",
        sub_shots=[
            sub_shot("birds_eye", "leo", 0, 26, azimuth=-20, azimuth_to=14, elevation=68, elevation_to=48, fov=52, fov_to=46),
            sub_shot("low_angle", "leo", 26, "end", azimuth=16, azimuth_to=-12, elevation=-4, elevation_to=-10, fov=46, fov_to=38),
        ],
        figs={
            "leo": walk_path([[2.2, 0.0, 3.6], [0.4, 0.0, 3.6]], start=0, speed=0.04, facing=168.0, look=[0.4, 0.0, 1.8]),
            "mom": {"at": [-2.0, 0.0, 3.8], "look": "leo"},
            "mayor": {"at": [-3.8, 0.0, 3.9], "look": "leo"},
        },
        acts={
            "leo": [{"kind": "lift", "f": 8, "len": 18}, {"kind": "reach", "f": 28, "len": 20, "target": [0.4, 0.1, 2.0]}, {"kind": "hipsHands", "f": 52, "len": 18}],
            "mom": [{"kind": "handsBehindBack", "f": 18, "len": 28}],
        },
        props=[hold_item("leo", "water_bucket")],
        raw={
            "items": [{"item": "water_bucket", "from": [0.4, 1.2, 3.2], "land": [0.4, 0.1, 1.9], "f": 26, "toss": 6}],
            "bursts": [{"f": 32, "at": [0.4, 0.2, 1.9], "n": 18, "colors": ["#e0f2fe", "#7dd3fc", "#38bdf8"], "cause": "moat_water_pour"}],
        },
    )

    add(
        "04", "quote_punch", 48,
        set_name="hero-house-day",
        cut=True,
        subject="two:mom,farmer",
        figs={
            "mom": walk_path([[-2.2, 0.0, 3.9], [-1.4, 0.0, 3.9]], start=0, speed=0.025, look="farmer"),
            "farmer": walk_path([[2.0, 0.0, 4.0], [1.2, 0.0, 4.0]], start=0, speed=0.025, look="mom"),
            "leo": {"at": [-0.1, 0.0, 4.8], "look": "mom"},
        },
        acts={
            "mom": [{"kind": "talk", "f": 0, "len": 46}, {"kind": "sigh", "f": 46, "len": 20}, {"kind": "expr", "f": 0, "len": 56, "expr": "worried"}],
            "farmer": [{"kind": "wave", "f": 10, "len": 24}, {"kind": "shrug", "f": 38, "len": 24}, {"kind": "expr", "f": 10, "len": 50, "expr": "excited"}],
            "leo": [{"kind": "armsCrossed", "f": 14, "len": 28}],
        },
        props=[hold_item("farmer", "bread")],
        raw={
            "worldMarks": [
                {"at": [1.2, 2.65, 4.0], "text": "HA!", "color": "#ffd84d", "scale": 0.85, "from": 22},
                chat_bubble([-2.2, 0.0, 3.9], "RUINING STREET!", f=8, color="#fef08a", y_off=2.6, scale=0.62),
            ],
        },
    )

    add(
        "05", "wide", 60,
        set_name="town-intact-day",
        cut=True,
        subject="two:golem,creeper1",
        figs={
            # MC-LOGIC GAG: Golem literally SLEEPING (ZZZ) while Creeper casually strolls past!
            "golem": {"at": [-1.2, 0.0, 3.2], "facing": 20.0},
            "creeper1": walk_path([[3.8, 0.0, 2.6], [1.8, 0.0, 2.6]], start=0, speed=0.032, look="golem"),
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 0, "len": 75}],
            "creeper1": [{"kind": "bounce", "f": 16, "len": 28}],
        },
        props=[hold_item("golem", "poppy")],
        raw={
            "worldMarks": [{"at": [-1.2, 3.15, 3.2], "text": "ZZZ", "color": "#93c5fd", "scale": 0.82, "from": 4}],
        },
    )

    add(
        "06", "two_shot", 54,
        set_name="town-intact-day",
        subject="two:golem,creeper1",
        elevation=8, elevation_to=12, fov=50, fov_to=42, azimuth=22, azimuth_to=-14,
        figs={
            "golem": {"at": [-1.2, 0.0, 3.2], "facing": 20.0},
            # Continuous walk past sleeping golem (stays >=2.9m? Pass behind at z=2.0 -> 3.0m away!)
            "creeper1": walk_path([[1.8, 0.0, 2.6], [-4.2, 0.0, 2.2]], start=0, speed=0.085, look=[-5.5, 0.0, 2.2]),
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 0, "len": 72}],
            "creeper1": [{"kind": "lean", "f": 10, "len": 46}],
        },
        props=[hold_item("golem", "poppy")],
        raw={
            "worldMarks": [{"at": [-1.2, 3.15, 3.2], "text": "ZZZ", "color": "#93c5fd", "scale": 0.82, "from": 0}],
        },
    )

    # =========================================================================
    # ACT 2 — FIRST HOUSE BLAST + SUSPICIOUS REBUILDING THEORY (07-11)
    # =========================================================================
    add(
        "07", "whip_pan", 51,
        set_name="town-ruins-night",
        cut=True,
        subject="creeper1",
        sub_shots=[
            sub_shot("whip_pan", "creeper1", 0, 25, azimuth=-20, azimuth_to=14, elevation=10, elevation_to=16, fov=48, fov_to=40, ease="expoIn"),
            sub_shot("birds_eye", "two:golem,creeper1", 25, "end", azimuth=18, azimuth_to=-16, elevation=34, elevation_to=14, fov=46, fov_to=38),
        ],
        figs={
            "golem": {"at": [-2.6, 0.0, 3.4], "facing": 15.0},
            "creeper1": walk_path([[2.2, 0.0, 2.8], [5.5, 0.0, 1.4]], start=0, speed=0.056, look=[6.5, 1.0, -1.0]),
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 0, "len": 72}],
            "creeper1": [{"kind": "lean", "f": 12, "len": 48}],
        },
        raw={
            "worldMarks": [{"at": [-2.6, 3.15, 3.4], "text": "ZZZ", "color": "#93c5fd", "scale": 0.78, "from": 0}],
        },
    )

    add(
        "08", "low_angle", 78,
        set_name="town-ruins-night",
        subject={"at": [6.5, 1.2, -0.4], "h": 2.4, "span": 3.2},
        elevation=0, elevation_to=-8, fov=56, fov_to=46, azimuth=-22, azimuth_to=8,
        figs={
            "creeper1": {"at": [5.8, 0.0, 1.3], "look": [6.5, 1.0, -1.0]},
            "golem": {"at": [-2.6, 0.0, 3.4], "facing": 15.0},
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 0, "len": 78}],
        },
        raw={
            "booms": [
                make_boom([6.5, 0.8, -0.4], f=26, mob="creeper1", fuse=24, cells=[[6, 0, -1], [5, 1, -1], [7, 1, -1], [6, 2, -1]], size=1.45, smoke=50, shake=[0.22, 14], water=False),
            ],
            "worldMarks": [{"at": [6.5, 3.2, -0.4], "text": "BOOM!", "color": "#fde047", "scale": 1.15, "from": 26, "to": 60}],
        },
    )

    add(
        "09", "crane_dive", 54,
        set_name="town-ruins-day",
        cut=True,
        subject="two:mom,mayor",
        sub_shots=[
            sub_shot("whip_pan", "two:mom,mayor", 0, 12, azimuth=18, azimuth_to=64, elevation=6, fov=48, fov_to=44, move="whip", blur=True),
            sub_shot("crane_dive", "two:mom,mayor", 12, "end", azimuth=-22, azimuth_to=18, elevation=58, elevation_to=12, fov=54, fov_to=44),
        ],
        figs={
            "mom": walk_path([[2.2, 0.0, 3.6], [3.6, 0.0, 3.4]], start=0, speed=0.04, look=[6.5, 1.0, -1.0]),
            "mayor": walk_path([[0.2, 0.0, 3.8], [1.6, 0.0, 3.6]], start=0, speed=0.04, look=[6.5, 1.0, -1.0]),
            "farmer": {"at": [-1.8, 0.0, 3.8], "look": [6.5, 1.0, -1.0]},
        },
        acts={
            "mom": [{"kind": "headGrab", "f": 10, "len": 28}, {"kind": "doubleTake", "f": 42, "len": 24}],
            "mayor": [{"kind": "shrug", "f": 14, "len": 28}, {"kind": "hipsHands", "f": 44, "len": 22}],
            "farmer": [{"kind": "armsCrossed", "f": 16, "len": 28}],
        },
        raw={
            "worldMarks": [{"at": [3.6, 2.55, 3.4], "text": "WHOA!", "color": "#f87171", "scale": 0.85, "from": 18}],
        },
    )

    add(
        "10", "two_shot", 51,
        set_name="hero-house-day",
        cut=True,
        subject="two:mayor,leo",
        figs={
            "mayor": walk_path([[-2.4, 0.0, 4.0], [-1.4, 0.0, 3.8]], start=0, speed=0.03, look="leo"),
            "farmer": {"at": [-3.6, 0.0, 3.9], "look": "leo"},
            "leo": {"at": [1.2, 0.0, 3.8], "look": "mayor"},
        },
        acts={
            "mayor": [{"kind": "lean", "f": 10, "len": 28}, {"kind": "headShake", "f": 42}],
            "farmer": [{"kind": "shrug", "f": 14, "len": 28}],
            "leo": [{"kind": "hipsHands", "f": 12, "len": 26}, {"kind": "patChest", "f": 42, "len": 22}],
        },
        props=[hold_item("leo", "water_bucket")],
        raw={
            "worldMarks": [{"at": [-1.4, 2.65, 3.8], "text": "SUS...", "color": "#facc15", "scale": 0.82, "from": 18}],
        },
    )

    add(
        "11", "quote_punch", 48,
        set_name="hero-house-day",
        subject="mayor",
        figs={
            "mayor": {"at": "prev", "look": "leo"},
            "leo": {"at": "prev", "look": "mayor"},
            "farmer": {"at": "prev", "look": "leo"},
        },
        acts={
            "mayor": [{"kind": "talk", "f": 0, "len": 50}, {"kind": "point", "f": 24, "len": 26, "target": [1.2, 1.4, 3.8]}, {"kind": "expr", "f": 0, "len": 56, "expr": "angry"}],
            "leo": [{"kind": "shrug", "f": 18, "len": 28}],
        },
        props=[hold_item("leo", "water_bucket")],
        raw={
            "worldMarks": [chat_bubble([0.0, 0.0, 3.8], "FAST REBUILDER?", f=6, color="#fde68a", y_off=2.7, scale=0.64)],
        },
    )

    # =========================================================================
    # ACT 3 — PACK OF CREEPERS, SLEEPING GOLEM, HOUSES BLOWN 1 BY 1! (12-16)
    # =========================================================================
    add(
        "12", "crane_dive", 57,
        set_name="town-ruins-night",
        cut=True,
        subject="two:creeper1,creeper2",
        sub_shots=[
            sub_shot("whip_pan", "two:creeper1,creeper2", 0, 12, azimuth=-18, azimuth_to=36, elevation=8, fov=50, fov_to=44, move="whip", blur=True),
            sub_shot("crane_dive", "two:creeper1,creeper2", 12, "end", azimuth=22, azimuth_to=-18, elevation=56, elevation_to=14, fov=54, fov_to=44),
        ],
        figs={
            "creeper1": run_path([[-6.8, 0.0, 3.2], [-3.2, 0.0, 3.2]], start=0, speed=0.06, look=[0.0, 0.0, 3.2]),
            "creeper2": run_path([[-8.0, 0.0, 4.2], [-4.6, 0.0, 4.0]], start=0, speed=0.058, look=[0.0, 0.0, 3.8]),
            "creeper3": run_path([[-9.2, 0.0, 2.4], [-5.8, 0.0, 2.6]], start=0, speed=0.056, look=[0.0, 0.0, 2.6]),
            "golem": {"at": [1.8, 0.0, 3.2], "facing": 20.0},
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 0, "len": 72}],
            "creeper1": [{"kind": "lean", "f": 8, "len": 56}],
            "creeper2": [{"kind": "lean", "f": 12, "len": 50}],
        },
        raw={
            "worldMarks": [{"at": [1.8, 3.15, 3.2], "text": "ZZZ", "color": "#93c5fd", "scale": 0.78, "from": 0}],
        },
    )

    add(
        "13", "two_shot", 45,
        set_name="town-ruins-night",
        subject="two:golem,creeper1",
        elevation=8, elevation_to=12, fov=50, fov_to=42, azimuth=22, azimuth_to=-14,
        figs={
            "golem": {"at": [1.8, 0.0, 3.2], "facing": 20.0},
            # Continuous walk RIGHT past sleeping golem (stays >3m from golem or running fast!)
            "creeper1": run_path([[-3.2, 0.0, 3.2], [1.2, 0.0, 2.4]], start=0, speed=0.068, look=[5.0, 0.0, 2.0]),
            "creeper2": run_path([[-4.6, 0.0, 4.0], [-1.2, 0.0, 3.8]], start=0, speed=0.056, look=[3.0, 0.0, 3.5]),
            "creeper3": run_path([[-5.4, 0.0, 3.2], [-4.2, 0.0, 1.4]], start=0, speed=0.032, look=[-5.5, 1.0, -1.0]),
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 0, "len": 72}],
        },
        raw={
            "worldMarks": [{"at": [1.8, 3.15, 3.2], "text": "ZZZ", "color": "#93c5fd", "scale": 0.85, "from": 0}],
        },
    )

    add(
        "14", "birds_eye", 75,
        set_name="town-ruins-night",
        subject={"at": [-6.0, 1.2, -0.4], "h": 2.4, "span": 3.2},
        elevation=56, elevation_to=34, fov=56, fov_to=46, azimuth=24, azimuth_to=-10,
        figs={
            "creeper3": {"at": [-4.6, 0.0, 1.0], "look": [-5.5, 1.0, -1.0]},
            "creeper1": run_path([[1.2, 0.0, 2.4], [5.0, 0.0, 1.0]], start=0, speed=0.06, look=[6.5, 1.0, -1.0]),
            "creeper2": run_path([[-1.2, 0.0, 3.8], [1.6, 0.0, 3.8]], start=0, speed=0.045, look=[5.0, 0.0, 3.5]),
            "golem": {"at": [1.8, 0.0, 3.2], "facing": 20.0},
        },
        acts={"golem": [{"kind": "headDrop", "f": 0, "len": 75}]},
        raw={
            "booms": [
                make_boom([-6.0, 0.8, -0.4], f=26, mob="creeper3", fuse=24, cells=[[-6, 0, -1], [-5, 1, -1], [-7, 1, -1]], size=1.45, smoke=48, shake=[0.20, 12], water=False),
            ],
            "worldMarks": [{"at": [-6.0, 3.1, -0.4], "text": "BOOM!", "color": "#fde047", "scale": 1.1, "from": 26, "to": 60}],
        },
    )

    add(
        "15", "high_angle", 75,
        set_name="town-ruins-night",
        cut=True,
        subject={"at": [6.5, 1.2, -0.4], "h": 2.4, "span": 3.4},
        sub_shots=[
            sub_shot("birds_eye", {"at": [6.5, 1.2, -0.4], "h": 2.4, "span": 3.4}, 0, 34, azimuth=-24, azimuth_to=16, elevation=62, elevation_to=42, fov=56, fov_to=46),
            sub_shot("low_angle", {"at": [6.5, 1.2, -0.4], "h": 2.4, "span": 3.4}, 34, "end", azimuth=22, azimuth_to=-8, elevation=0, elevation_to=-8, fov=52, fov_to=44),
        ],
        figs={
            "creeper1": {"at": [5.8, 0.0, 1.3], "look": [6.5, 1.0, -1.0]},
            "creeper2": run_path([[1.6, 0.0, 3.8], [4.6, 0.0, 4.2]], start=0, speed=0.045, look=[6.5, 0.0, 4.2]),
            "golem": {"at": [1.8, 0.0, 3.2], "facing": 20.0},
            "mom": run_path([[-1.6, 0.0, 4.4], [-3.8, 0.0, 4.4]], start=0, speed=0.045, facing=95.0, look=[6.5, 0.8, -0.4]),
            "mayor": run_path([[-3.2, 0.0, 4.6], [-5.2, 0.0, 4.6]], start=0, speed=0.045, facing=95.0, look=[6.5, 0.8, -0.4]),
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 0, "len": 75}],
            "mom": [{"kind": "armsUp", "f": 20, "len": 40}],
            "mayor": [{"kind": "armsUp", "f": 22, "len": 40}],
        },
        raw={
            "booms": [
                make_boom([6.5, 0.8, -0.4], f=20, mob="creeper1", fuse=18, cells=[[6, 0, -1], [5, 1, -1], [7, 1, -1]], size=1.5, smoke=48, shake=[0.24, 14], water=False),
            ],
            "worldMarks": [{"at": [6.5, 3.2, -0.4], "text": "BOOM!", "color": "#ff9e64", "scale": 1.15, "from": 20, "to": 58}],
        },
    )

    add(
        "16", "three_quarter", 51,
        set_name="town-ruins-night",
        cut=True,
        subject="two:mom,mayor",
        figs={
            # REAL 4.4m continuous sprint away from the blown-up lane!
            "mom": run_path([[-3.8, 0.0, 4.4], [-8.2, 0.0, 4.4]], start=0, speed=0.072, look=[-9.5, 1.0, 4.4]),
            "mayor": run_path([[-5.2, 0.0, 4.6], [-9.4, 0.0, 4.6]], start=0, speed=0.070, look=[-10.5, 1.0, 4.6]),
            "creeper2": run_path([[4.6, 0.0, 4.2], [0.2, 0.0, 4.2]], start=0, speed=0.072, look="mom"),
            "golem": {"at": [1.8, 0.0, 3.2], "facing": 20.0},
        },
        acts={
            "mom": [{"kind": "armsUp", "f": 6, "len": 50}],
            "mayor": [{"kind": "armsUp", "f": 8, "len": 48}],
            "golem": [{"kind": "headDrop", "f": 0, "len": 72}],
        },
        raw={
            "worldMarks": [{"at": [-5.2, 2.75, 4.4], "text": "RUN!", "color": "#ef4444", "scale": 0.9, "from": 10}],
        },
    )

    # =========================================================================
    # ACT 4 — LEO'S INTACT MOAT HOUSE, CREEPERS SWIM, SHIELD FAKE-OUT! (17-28)
    # =========================================================================
    add(
        "17", "pull_back", 54,
        set_name="hero-house-night",
        cut=True,
        subject="two:mom,mayor",
        sub_shots=[
            sub_shot("whip_pan", "two:mom,mayor", 0, 12, azimuth=18, azimuth_to=64, elevation=6, fov=48, fov_to=44, move="whip", blur=True),
            sub_shot("pull_back", "two:mom,mayor", 12, "end", azimuth=18, azimuth_to=-18, elevation=4, elevation_to=16, fov=42, fov_to=54),
        ],
        figs={
            "mom": walk_path([[2.6, 0.0, 4.4], [1.6, 0.0, 4.0]], start=0, speed=0.025, look=[0.0, 1.6, -2.0]),
            "mayor": walk_path([[4.0, 0.0, 4.6], [3.0, 0.0, 4.2]], start=0, speed=0.025, look=[0.0, 1.6, -2.0]),
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 148.0, "look": [0.0, 1.6, -2.0]},
        },
        acts={
            "mom": [{"kind": "doubleTake", "f": 10, "len": 26}, {"kind": "patChest", "f": 40, "len": 24}],
            "mayor": [{"kind": "doubleTake", "f": 14, "len": 26}],
            "farmer": [{"kind": "armsUp", "f": 12, "len": 30}],
        },
    )

    add(
        "18", "birds_eye", 48,
        set_name="hero-house-night",
        subject={"at": [0.0, 1.2, -1.0], "h": 2.6, "span": 4.2},
        elevation=66, elevation_to=44, fov=56, fov_to=48, azimuth=22, azimuth_to=-16,
        compose={"see": [{"name": "target", "at": [0.0, 5.05, -1.0], "f": [8, "end"]}]},
        figs={
            "mom": {"at": [1.6, 0.0, 4.0], "look": [0.0, 1.6, -2.0]},
            "mayor": {"at": [3.0, 0.0, 4.2], "look": [0.0, 1.6, -2.0]},
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 148.0, "look": [0.0, 1.6, -2.0]},
        },
        acts={
            "mom": [{"kind": "lookUp", "f": 10, "len": 36}],
            "mayor": [{"kind": "lookUp", "f": 14, "len": 36}],
        },
    )

    add(
        "19", "two_shot", 45,
        set_name="hero-house-night",
        subject="two:creeper1,creeper2",
        elevation=12, elevation_to=6, fov=54, fov_to=46, azimuth=-26, azimuth_to=8,
        figs={
            "mom": {"at": [1.6, 0.0, 4.0], "facing": 95.0, "look": "creeper1"},
            "mayor": {"at": [3.0, 0.0, 4.2], "facing": 95.0, "look": "creeper1"},
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 115.0, "look": "creeper1"},
            # Two creepers charge down the outer grass lane TOWARD the moat edge!
            "creeper1": run_path([[-7.6, 0.0, 3.3], [-4.6, 0.0, 2.8]], start=0, speed=0.056, look=[0.0, 0.0, 1.5]),
            "creeper2": run_path([[-8.8, 0.0, 3.8], [-5.8, 0.0, 3.2]], start=0, speed=0.056, look=[0.0, 0.0, 1.5]),
        },
        acts={
            "mom": [{"kind": "doubleTake", "f": 8, "len": 24}, {"kind": "headGrab", "f": 36, "len": 26}],
            "mayor": [{"kind": "armsUp", "f": 14, "len": 34}],
        },
    )

    add(
        "20", "crane_dive", 57,
        set_name="hero-house-night",
        subject="two:creeper1,creeper2",
        elevation=48, elevation_to=16, fov=54, fov_to=46, azimuth=22, azimuth_to=-10,
        figs={
            # REAL water entry! Both creepers splash DOWN into the moat (y=-0.55, wading=True)!
            "creeper1": walk_path([[-4.6, 0.0, 2.8], [-3.4, -0.55, 1.6], [-2.6, -0.55, 1.6]], start=0, speed=0.036, look=[0.0, 0.0, 0.2], wading=True),
            "creeper2": walk_path([[-5.8, 0.0, 3.2], [-4.2, -0.55, 2.1], [-3.8, -0.55, 1.8]], start=4, speed=0.042, look=[0.0, 0.0, 0.2], wading=True),
            "mom": {"at": [1.6, 0.0, 4.0], "facing": 125.0, "look": "creeper1"},
            "mayor": {"at": [3.0, 0.0, 4.2], "facing": 125.0, "look": "creeper1"},
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 115.0, "look": "creeper1"},
        },
        acts={
            "creeper1": [{"kind": "bounce", "f": 24, "len": 28}],
            "creeper2": [{"kind": "bounce", "f": 32, "len": 28}],
        },
        raw={
            "bursts": [
                {"f": 22, "at": [-3.2, 0.15, 1.6], "n": 18, "colors": ["#e0f2fe", "#7dd3fc", "#38bdf8"], "cause": "creeper_moat_splash"},
                {"f": 30, "at": [-3.8, 0.15, 2.1], "n": 18, "colors": ["#e0f2fe", "#7dd3fc", "#38bdf8"], "cause": "creeper_moat_splash"},
            ],
            "worldMarks": [{"at": [-3.2, 1.7, 1.6], "text": "SPLASH!", "color": "#7dd3fc", "scale": 0.82, "from": 22}],
        },
    )

    add(
        "21", "low_angle", 51,
        set_name="hero-house-night",
        subject="leo",
        elevation=-2, elevation_to=-9, fov=45, fov_to=37, azimuth=-22, azimuth_to=4,
        figs={
            # Leo steps straight out his dry front doorstep holding a 3D wooden+iron SHIELD!
            "leo": walk_path([[0.0, 0.0, 0.1], [0.0, 0.0, 0.45]], start=0, speed=0.015, look="creeper1"),
            "creeper1": walk_path([[-2.6, -0.55, 1.6], [-0.8, -0.55, 1.5]], start=0, speed=0.026, look="leo", wading=True),
            "creeper2": {"at": [-3.8, -0.55, 1.8], "look": "leo", "wading": True},
            "mom": {"at": [1.6, 0.0, 4.0], "facing": 145.0, "look": "leo"},
            "mayor": {"at": [3.0, 0.0, 4.2], "facing": 140.0, "look": "leo"},
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 135.0, "look": "leo"},
        },
        acts={
            "leo": [{"kind": "lift", "f": 10, "len": 30}, {"kind": "hipsHands", "f": 44, "len": 22}],
            "mom": [{"kind": "doubleTake", "f": 16, "len": 26}],
        },
        raw={
            "held": {"leo": [{"f": 0, "item": "shield"}]},
            "glints": [{"actor": "leo", "f": 18, "len": 22, "color": "#fde047"}],
        },
    )

    add(
        "22", "quote_punch", 48,
        # Cutaway to smoking town ruins + sleeping Golem (breaks zone streak cleanly!)
        set_name="town-ruins-night",
        cut=True,
        subject="mom",
        figs={
            "mom": {"at": [-1.2, 0.0, 4.2], "look": "golem"},
            "golem": {"at": [1.8, 0.0, 3.2], "facing": 20.0},
        },
        acts={
            "mom": [{"kind": "talk", "f": 0, "len": 48}, {"kind": "headGrab", "f": 44, "len": 24}, {"kind": "expr", "f": 0, "len": 60, "expr": "worried"}],
            "golem": [{"kind": "headDrop", "f": 0, "len": 72}],
        },
        raw={
            "worldMarks": [
                {"at": [-1.2, 2.55, 4.2], "text": "?!", "color": "#ef4444", "scale": 0.9, "from": 14},
                {"at": [1.8, 3.15, 3.2], "text": "ZZZ", "color": "#93c5fd", "scale": 0.85, "from": 4},
            ],
        },
    )

    add(
        "23", "two_shot", 48,
        set_name="hero-house-night",
        cut=True,
        subject="two:leo,creeper1",
        figs={
            "leo": walk_path([[0.0, 0.0, 0.45], [-0.4, 0.0, 0.5]], start=0, speed=0.015, look="creeper1"),
            "creeper1": {"at": [-0.8, -0.55, 1.5], "look": "leo", "wading": True},
            "creeper2": {"at": [-3.8, -0.55, 1.8], "look": "leo", "wading": True},
            "mom": {"at": [1.6, 0.0, 4.0], "facing": 145.0, "look": "leo"},
            "mayor": {"at": [3.0, 0.0, 4.2], "facing": 140.0, "look": "leo"},
            "farmer": {"at": [6.5, 0.0, 3.4], "facing": 135.0, "look": "leo"},
        },
        acts={
            "leo": [{"kind": "lift", "f": 8, "len": 44}],
            "mom": [{"kind": "headGrab", "f": 12, "len": 32}],
        },
        raw={
            "held": {"leo": [{"f": 0, "item": "shield"}]},
            "booms": [
                make_boom([-0.8, -0.1, 1.5], f=145, mob="creeper1", fuse=115, size=1.35, water=True, shake=False),
            ],
        },
    )

    add(
        "24", "closeup", 72,
        set_name="hero-house-night",
        cut=True,
        subject="creeper1",
        sub_shots=[
            sub_shot("quote_punch", "creeper1", 0, 32, azimuth=18, azimuth_to=-6, elevation=4, elevation_to=0, fov=44, fov_to=35, headroom=0.50),
            sub_shot("low_angle", "creeper1", 32, "end", azimuth=-18, azimuth_to=12, elevation=-4, elevation_to=-10, fov=42, fov_to=35, headroom=0.50),
        ],
        figs={
            "creeper1": {"at": [-0.8, -0.55, 1.5], "look": "leo", "wading": True},
            "creeper2": {"at": [-3.8, -0.55, 1.8], "look": "leo", "wading": True},
            "leo": {"at": [-0.8, 0.0, 0.9], "look": "creeper1"},
        },
        acts={
            "leo": [{"kind": "crouch", "f": 8, "len": 56}],
        },
        raw={
            "held": {"leo": [{"f": 0, "item": "shield"}]},
            "booms": [
                make_boom([-0.8, -0.1, 1.5], f=84, mob="creeper1", fuse=76, size=1.35, water=True, shake=False),
            ],
            "shake": [{"f": 18, "len": 32, "amp": 0.032}],
            "worldMarks": [{"at": [-0.8, 1.9, 1.5], "text": "HISS!", "color": "#4ade80", "scale": 0.85, "from": 8}],
        },
    )

    add(
        "25", "wide", 75,
        set_name="hero-house-night",
        cut=True,
        subject="two:creeper1,leo",
        compose={"see": [{"id": "creeper1", "f": [0, 12]}, {"id": "leo", "f": [0, 34]}]},
        sub_shots=[
            sub_shot("birds_eye", "two:creeper1,leo", 0, 34, azimuth=-20, azimuth_to=18, elevation=58, elevation_to=40, fov=54, fov_to=46),
            sub_shot("face_closeup", "leo", 34, "end", azimuth=14, azimuth_to=-10, elevation=2, fov=44, fov_to=37),
        ],
        figs={
            "creeper1": {"at": [-0.8, -0.55, 1.5], "look": "leo", "wading": True},
            "creeper2": {"at": [-3.8, -0.55, 1.8], "look": "leo", "wading": True},
            "leo": {"at": [-0.4, 0.0, 0.5], "look": "creeper1"},
            "mom": {"at": [1.6, 0.0, 4.0], "facing": 145.0, "look": "leo"},
            "mayor": {"at": [3.0, 0.0, 4.2], "facing": 140.0, "look": "leo"},
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 135.0, "look": "leo"},
        },
        acts={
            "leo": [{"kind": "crouch", "f": 0, "len": 36}, {"kind": "lift", "f": 38, "len": 28}],
            "mom": [{"kind": "headGrab", "f": 12, "len": 38}],
            "mayor": [{"kind": "headGrab", "f": 14, "len": 38}],
        },
        raw={
            "held": {"leo": [{"f": 0, "item": "shield"}]},
            "booms": [
                make_boom([-0.8, 0.1, 1.5], f=12, mob="creeper1", fuse=14, size=1.45, smoke=54, flash=2, shake=[0.22, 14], water=True),
            ],
            # Realistic feathered eyelids squeeze tightly shut right after the blast!
            "eyelids": [[0, 0.0], [18, 0.0], [32, 0.96], [74, 0.98]],
            "worldMarks": [{"at": [-0.8, 2.5, 1.5], "text": "BOOM!", "color": "#ffffff", "scale": 1.15, "from": 12, "to": 42}],
        },
    )

    add(
        "26", "face_closeup", 75,
        set_name="hero-house-night",
        cut=True,
        subject="leo",
        figs={
            "leo": {"at": [-0.4, 0.0, 0.5], "look": [0.4, 1.6, 2.0]},
            "creeper2": {"at": [-3.8, -0.55, 1.8], "look": "leo", "wading": True},
            "mom": {"at": [1.6, 0.0, 4.0], "facing": 145.0, "look": "leo"},
            "mayor": {"at": [3.0, 0.0, 4.2], "facing": 140.0, "look": "leo"},
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 135.0, "look": "leo"},
        },
        acts={
            "leo": [{"kind": "thumbsUp", "f": 28, "len": 32}, {"kind": "expr", "f": 24, "len": 46, "expr": "excited"}],
            "mom": [{"kind": "doubleTake", "f": 30, "len": 26}],
            "mayor": [{"kind": "doubleTake", "f": 32, "len": 26}],
        },
        raw={
            "held": {"leo": [{"f": 0, "item": "shield"}]},
            # Realistic slow blink open -> squint-flutter -> crystal clear reveal!
            "eyelids": [[0, 0.98], [14, 0.96], [28, 0.12], [38, 0.55], [50, 0.0], [74, 0.0]],
            "glints": [{"actor": "leo", "f": 34, "len": 22, "color": "#4ade80"}],
        },
    )

    add(
        "27", "wide", 78,
        set_name="hero-house-night",
        subject="two:creeper2,leo",
        sub_shots=[
            sub_shot("birds_eye", "two:creeper2,leo", 0, 38, azimuth=-22, azimuth_to=18, elevation=56, elevation_to=40, fov=54, fov_to=46),
            sub_shot("two_shot", "two:creeper2,leo", 38, "end", azimuth=-18, azimuth_to=-6, elevation=14, elevation_to=8, fov=48, fov_to=41, headroom=0.36),
        ],
        figs={
            # COMEDIC DOUBLE-TAP! Creeper #2 swims right in, flashes white, BOOMS — STILL ZERO DAMAGE!
            "creeper2": walk_path([[-3.8, -0.55, 1.8], [-0.4, -0.55, 1.5]], start=0, speed=0.095, look="leo", wading=True),
            "leo": {"at": [-0.4, 0.0, 0.5], "look": "creeper2"},
            "mom": {"at": [1.6, 0.0, 4.0], "facing": 145.0, "look": "leo"},
            "mayor": {"at": [3.4, 0.0, 4.4], "facing": 140.0, "look": "leo"},
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 135.0, "look": "leo"},
        },
        acts={
            "leo": [{"kind": "shrug", "f": 48, "len": 24}],
            "mom": [{"kind": "doubleTake", "f": 44, "len": 26}],
            "mayor": [{"kind": "doubleTake", "f": 46, "len": 26}],
        },
        raw={
            "held": {"leo": [{"f": 0, "item": "shield"}]},
            "booms": [
                make_boom([-0.4, 0.1, 1.5], f=36, mob="creeper2", fuse=26, size=1.4, smoke=46, flash=2, shake=[0.20, 12], water=True),
            ],
            "worldMarks": [{"at": [-0.4, 2.4, 1.5], "text": "BOOM!", "color": "#7dd3fc", "scale": 1.1, "from": 36, "to": 68}],
        },
    )

    _wb_bp, _wb_tx = make_giant_billboard([0.0, 4.2, -9.0], "WATER = NO BOOM!", face="+z", width=5.4, height=2.2, color="#1c120a")
    add(
        "28", "quote_punch", 54,
        set_name="hero-house-night",
        cut=True,
        subject="two:leo,mom",
        azimuth=-22, azimuth_to=-4, elevation=10, elevation_to=6,
        figs={
            "leo": {"at": [-0.4, 0.0, 0.5], "look": "mom"},
            "mom": {"at": [1.6, 0.0, 4.0], "facing": 145.0, "look": "leo"},
            "mayor": {"at": [3.4, 0.0, 4.4], "facing": 140.0, "look": "leo"},
            "farmer": {"at": [4.6, 0.0, 3.4], "facing": 135.0, "look": "leo"},
        },
        acts={
            "leo": [{"kind": "talk", "f": 0, "len": 56}, {"kind": "point", "f": 18, "len": 30, "target": [-0.4, 0.0, 1.5]}],
            "mom": [{"kind": "patChest", "f": 20, "len": 28}],
            "mayor": [{"kind": "nod", "f": 26, "n": 2}],
        },
        raw={
            "held": {"leo": [{"f": 0, "item": "shield"}]},
            "blockProps": [_wb_bp],
            "texts": [_wb_tx],
            "worldMarks": [chat_bubble([-0.4, 0.0, 0.5], "WATER = NO BOOM!", f=14, color="#7dd3fc", y_off=2.65, scale=0.72)],
        },
    )

    # =========================================================================
    # ACT 5 — DAWN ROLE-REVERSAL PUNCHLINE & TRUE VISUAL LOOP (29-30)
    # =========================================================================
    add(
        "29", "pull_back", 60,
        set_name="town-ruins-day",
        cut=True,
        subject="two:mom,mayor",
        sub_shots=[
            sub_shot("whip_pan", "two:mom,mayor", 0, 12, azimuth=-18, azimuth_to=36, elevation=8, fov=50, fov_to=44, move="whip", blur=True),
            sub_shot("pull_back", "two:mom,mayor", 12, "end", azimuth=18, azimuth_to=-18, elevation=6, elevation_to=20, fov=42, fov_to=54),
        ],
        figs={
            # EVERYONE digging moats around their ruined houses + Golem STILL SLEEPING (ZZZ)!
            "mom": walk_path([[-3.0, 0.0, 3.8], [-2.2, 0.0, 3.6]], start=0, speed=0.02, look=[-2.2, 0.1, 2.4]),
            "mayor": walk_path([[2.6, 0.0, 3.8], [3.4, 0.0, 3.6]], start=0, speed=0.02, look=[3.4, 0.1, 2.4]),
            "farmer": walk_path([[-0.2, 0.0, 4.4], [0.4, 0.0, 4.2]], start=0, speed=0.02, look=[0.4, 0.1, 2.8]),
            "golem": {"at": [-6.2, 0.0, 3.6], "facing": 15.0},
        },
        acts={
            "mom": [{"kind": "reach", "f": 10, "len": 16, "target": [-2.2, 0.1, 2.6]}, {"kind": "tap", "f": 28, "len": 16}],
            "mayor": [{"kind": "reach", "f": 16, "len": 16, "target": [3.4, 0.1, 2.6]}, {"kind": "tap", "f": 34, "len": 16}],
            "farmer": [{"kind": "reach", "f": 22, "len": 16, "target": [0.4, 0.1, 3.0]}, {"kind": "tap", "f": 40, "len": 16}],
            "golem": [{"kind": "headDrop", "f": 0, "len": 78}],
        },
        props=[hold_item("mom", "iron_shovel")],
        raw={
            "bursts": [
                {"f": 20, "at": [-2.2, 0.15, 2.6], "n": 14, "colors": ["#7c5536", "#5c3d24", "#4ade80"], "cause": "villager_moat_dig"},
                {"f": 28, "at": [3.4, 0.15, 2.6], "n": 14, "colors": ["#7c5536", "#5c3d24", "#4ade80"], "cause": "villager_moat_dig"},
            ],
            "worldMarks": [{"at": [-6.2, 3.15, 3.6], "text": "ZZZ", "color": "#93c5fd", "scale": 0.9, "from": 0}],
        },
    )

    add(
        "30", "two_shot", 75,
        # TRUE VISUAL + AUDIO LOOP -> exact match with Shot 01!
        set_name="hero-house-day",
        cut=True,
        subject="two:leo,mom",
        elevation=10, fov=52, fov_to=52, azimuth=-6, azimuth_to=-18,
        figs={
            "leo": walk_path([[0.2, 0.0, 3.6], [0.8, 0.0, 4.0]], start=0, speed=0.025, facing=58.0, look="mom"),
            "mom": {"at": [-2.0, 0.0, 3.8], "look": "leo"},
            "mayor": {"at": [-3.8, 0.0, 3.9], "look": "leo"},
        },
        acts={
            "leo": [{"kind": "thumbsUp", "f": 8, "len": 30}, {"kind": "expr", "f": 8, "len": 54, "expr": "excited"}],
            "mom": [{"kind": "wave", "f": 12, "len": 34}],
            "mayor": [{"kind": "nod", "f": 20, "n": 2}, {"kind": "wave", "f": 40, "len": 24}],
        },
        props=[hold_item("leo", "iron_shovel")],
        raw={
            "glints": [{"actor": "leo", "f": 18, "len": 24, "color": "#7dd3fc"}],
        },
    )

    _write_shots_json(PROJ, meta)
    sb.write(PROJ)


if __name__ == "__main__":
    main()
