#!/usr/bin/env python3
"""
Shot choreography for `in-this-town-skeleton-and-chained-dog` (V3 Full Direction Rework — 40 shots).

Fixes every single viewer-experience issue:
  - [01] Frame 0 INSIDE real organic rocky cavern + waterfall looking NORTH straight out at the GLOWING VILLAGE!
  - [02] Skeleton literally STEPS across the cave lip into open night air -> east-side profile tracking shot tilts
         up as he steps out and raises his arms to the open starry sky (420 stars; moon stays out of frame)!
  - [03] Over-the-shoulder wide reveal looking directly down at the multi-house glowing village & campfire plaza!
  - [04-35] FULL solid stone/wood/leaf privacy wall (x=0..1, z=-3..3, y=0..3) physically hides the secluded
         west oak-grove dog corner from the loud east rainbow party plaza! Zero party sightline to skeleton!
  - [04]/[24] Grounded `duck` stealth squat (feet on y=0, zero sinking, zero yellow glow)
  - [22] Grounded `trip` face-plant right in frame + real Minecraft chest tumbles open spilling bones
  - [25-27] Horror peek past lantern hedge corner + true 1st-person golem POV ("NOTHING" -> overflowing chest)
  - [28-31] Wide pan (golem fully framed), canopy reveal, grounded hop-down, tilted chest pouring 9 bones
  - [32-34] 3-cut 1st-person skeleton POV: iron chain -> hungry dog -> loud party ignoring it
  - [36-38] Golden sunrise sleepers + slumped golem -> bare oak trunk drops coiled lead ("GONE")
  - [39-40] Matching organic rocky cave room callback: dog eats happily from its wooden bowl on the wool mat beside
            scattered bones; skeleton stands smiling beside the warmly lit lantern-and-cake oak table, holding a
            bone in the wide final two-shot!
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
from prefabs import build_cast, walk_path, run_path  # noqa: E402

S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))
CM = S["cave_mouth"]
VP = S["party"]
CR = S["cave_room"]
CH = S["cave_home"]
DS = S["dawn"]

NIGHT_SKY = {"moon": [0.28, 0.52, -0.78], "stars": 420}
VILLAGE_SKY = {"moon": [-0.30, 0.58, -0.74], "stars": 420}


def face(a: list[float], b: list[float]) -> float:
    return round(-math.degrees(math.atan2(b[0] - a[0], b[2] - a[2])), 1)


def cam2(p0, l0, fov0, p1, l1, fov1, ease="linear"):
    return [
        {"f": 0, "pos": list(p0), "look": list(l0), "fov": fov0, "ease": ease},
        {"f": "end", "pos": list(p1), "look": list(l1), "fov": fov1, "ease": ease},
    ]


def leash() -> list[dict]:
    """Continuous iron chain tether linking the oak trunk to the chained dog."""
    return [{
        "from": [-4.5, 0.9, 2.5],
        "toActor": "dog",
        "yOffset": 0.45,
        "links": 24,
        "color": "#8e98aa",
    }]


def dog_bowl_prop(at: list[float]) -> dict:
    """Crisp solid wooden dog feeding bowl filled with warm food/kibble."""
    return {
        "path": [{"f": 0, "at": list(at), "facing": 0.0}],
        "boxes": [
            {"size": [0.58, 0.09, 0.58], "color": "#7a542d", "off": [0, 0.0, 0]},
            {"size": [0.58, 0.15, 0.09], "color": "#966939", "off": [0, 0.09, 0.245]},
            {"size": [0.58, 0.15, 0.09], "color": "#966939", "off": [0, 0.09, -0.245]},
            {"size": [0.09, 0.15, 0.40], "color": "#966939", "off": [0.245, 0.09, 0]},
            {"size": [0.09, 0.15, 0.40], "color": "#966939", "off": [-0.245, 0.09, 0]},
            {"size": [0.40, 0.10, 0.40], "color": "#c9a574", "off": [0, 0.09, 0]},
        ],
        "shadow": True,
    }


def party_confetti() -> list[dict]:
    return [
        {"f": 4, "at": [7.5, 2.8, 2.4], "colors": ["#ff5577", "#ffd84d", "#55ddff", "#77ff66", "#ff77ff"], "n": 18, "speed": 1.8},
        {"f": 24, "at": [6.2, 2.6, 2.6], "colors": ["#ffd84d", "#55ddff", "#ff5577"], "n": 12, "speed": 1.5},
    ]


def party_notes() -> list[dict]:
    return [
        {"at": [5.2, 2.8, 1.5], "text": "♪", "color": "#ffd84d", "scale": 0.95, "from": 2},
        {"at": [9.2, 3.0, 1.8], "text": "♫", "color": "#55ddff", "scale": 0.95, "from": 10},
    ]


def party_cast_figs() -> dict:
    return {
        "v1": {"at": VP["party_v1"], "facing": -45, "look": "p2"},
        "v2": {"at": VP["party_v2"], "facing": 40, "look": "p1"},
        "p1": {"at": VP["party_p1"], "facing": -20, "look": "v2"},
        "p2": {"at": VP["party_p2"], "facing": 25, "look": "v1"},
        "golem": {"at": VP["party_golem"], "facing": 55, "look": "p1"},
    }


def party_dance_acts() -> dict:
    return {
        "v1": [{"kind": "bounce", "f": 0, "len": 48}, {"kind": "wave", "f": 2, "len": 42}, {"kind": "pump", "f": 10, "len": 28}],
        "v2": [{"kind": "bounce", "f": 4, "len": 48}, {"kind": "armsUp", "f": 0, "len": 44}, {"kind": "shuffle", "f": 6, "len": 30}],
        "p1": [{"kind": "bounce", "f": 2, "len": 48}, {"kind": "wave", "f": 6, "len": 40}, {"kind": "pump", "f": 14, "len": 28}],
        "p2": [{"kind": "bounce", "f": 0, "len": 48}, {"kind": "armsUp", "f": 4, "len": 42}, {"kind": "shuffle", "f": 8, "len": 30}],
        "golem": [{"kind": "bounce", "f": 0, "len": 48}, {"kind": "nod", "f": 8, "n": 3}, {"kind": "wave", "f": 12, "len": 28}],
    }


def dawn_sleep_acts() -> dict:
    """Everyone flat asleep after the party: villagers in bed, kids seated, golem slumped sitting."""
    return {
        "v1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v1"][0] - 0.6, 0.0, DS["party_v1"][2]], "to": [DS["party_v1"][0] + 0.8, 0.0, DS["party_v1"][2]]}],
        "v2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v2"][0] - 0.6, 0.0, DS["party_v2"][2]], "to": [DS["party_v2"][0] + 0.8, 0.0, DS["party_v2"][2]]}],
        "p1": [{"kind": "sit", "f": -10, "len": 999}, {"kind": "headDrop", "f": -10, "len": 999}],
        "p2": [{"kind": "sit", "f": -10, "len": 999}, {"kind": "headDrop", "f": -10, "len": 999}],
        "golem": [{"kind": "sit", "f": -10, "len": 999}, {"kind": "headDrop", "f": -10, "len": 999}],
    }


def real_chest(at: list[int], *, facing: str = "south", open_k=0.0, pos=None, rot=None, scale: float = 1.0) -> dict:
    spec: dict = {"at": at, "facing": facing, "open": open_k}
    if pos is not None:
        spec["pos"] = pos
    if rot is not None:
        spec["rot"] = rot
    if scale != 1.0:
        spec["scale"] = scale
    return spec


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "skeleton",
        "dog": "stray_dog",
        "golem": "iron_golem",
        "v1": "villager_farmer",
        "v2": "villager_librarian",
        "p1": "kid_blue",
        "p2": "itt_girl",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=proj_dir.name)
    sb.cfg["maxCuts"] = 40

    # =========================================================================
    # ACT 1 — REAL ROCKY CAVE MOUTH, STARS & GLOWING VILLAGE HOOK (01–03)
    # =========================================================================
    # [01] Inside-cave retreat: hero walks out toward receding lens (cave mouth behind him) -> cut at @until to OTS look out at glowing village!
    sb.add_shot(
        "01", fit=False, cut=True, set_name="cave-mouth-night", subject={"targets": ["hero"]}, shot="three_quarter",
        card="hook: skeleton walks out of dark cave mouth toward camera, cut at @until to over-the-shoulder glowing village reveal",
        figs={"hero": walk_path([CM["hero_deep"], CM["hero_lip"]], speed=0.0948, facing=180)},
        acts={"hero": [
            {"kind": "doubleTake", "f": "@until+2", "len": 16},
            {"kind": "point", "f": "@until+4", "len": 28, "target": CM["distant_lights"]},
            {"kind": "expr", "f": "@until+4", "expr": "excited"},
        ]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["allow_rear_hook"],
            "cam": [
                {"f": 0, "pos": [-2.4, 1.72, 0.35], "look": [0.1, 0.95, 3.9], "fov": 50, "ease": "linear"},
                {"f": "@until-24", "pos": [-1.9, 1.68, -1.99], "look": [0.05, 0.95, 1.9], "fov": 48, "ease": "linear"},
                {"f": "@until-2", "pos": [-1.34, 1.63, -4.49], "look": [0.0, 0.95, -0.11], "fov": 46, "ease": "linear"},
                {"f": "@until-1", "pos": [-1.34, 1.63, -4.49], "look": [0.0, 0.95, -0.11], "fov": 46, "ease": "linear"},
                {"f": "@until", "pos": [-0.8, 1.8, 5.0], "look": [0.9, 0.3, -8.0], "fov": 52, "ease": "linear", "cut": True},
                {"f": "end", "pos": [-0.85, 1.78, 4.7], "look": [0.95, 0.3, -8.4], "fov": 50, "ease": "linear"},
            ],
        },
    )
    # [02] Literally STEPS OUT past the rocky overhang -> east-side profile track tilts UP into open starry sky!
    sb.add_shot(
        "02", fit=False, cut=True, set_name="cave-mouth-night", subject="hero", shot="low_angle",
        card="stars: skeleton steps out of cave threshold into cool night air and gazes up at 420 stars",
        figs={"hero": walk_path([[0.0, 0.0, 0.6], CM["hero_out"]], speed=0.085, facing=180)},
        acts={"hero": [{"kind": "lookUp", "f": 10, "len": 32}, {"kind": "armsUp", "f": 14, "len": 22}]},
        raw={
            "sky": NIGHT_SKY,
            "cam": [
                {"f": 0, "pos": [3.1, 1.0, 1.2], "look": [-0.05, 1.05, 0.45], "fov": 58, "ease": "linear"},
                {"f": 16, "pos": [3.3, 0.97, -0.1], "look": [-0.12, 1.1, -0.95], "fov": 60, "ease": "linear"},
                {"f": 32, "pos": [3.45, 0.94, -1.5], "look": [-0.18, 1.3, -2.2], "fov": 61, "ease": "linear"},
                {"f": 58, "pos": [3.55, 0.9, -2.75], "look": [-0.22, 1.5, -4.0], "fov": 62, "ease": "linear"},
            ],
        },
    )
    # [03] Over-the-shoulder wide reveal looking straight down at the glowing multi-house village!
    sb.add_shot(
        "03", fit=False, cut=True, set_name="cave-mouth-night", subject={"at": CM["distant_lights"]}, shot="wide",
        card="reveal: over-the-shoulder view past skeleton down at glowing multi-house village under starry sky",
        figs={"hero": {"at": CM["hero_out"], "facing": 165, "look": CM["distant_lights"]}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 26, "target": CM["distant_lights"]}]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["empty_beat"],
            "cam": cam2([-2.2, 2.8, -1.5], [1.6, 1.2, -14.0], 62, [-1.9, 2.5, -2.2], [2.0, 1.2, -14.5], 58),
        },
    )

    # =========================================================================
    # ACT 2 — SECLUDED OAK GROVE (HIDDEN BEHIND SOLID WALL!) & LOUD PARTY (04–15)
    # =========================================================================
    sb.add_shot(
        "04", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="follow_rear",
        card="stealth: skeleton creeps west and ducks low behind oak trunk in secluded grove behind village wall",
        figs={
            "hero": walk_path([VP["hero_enter"], VP["tree_hide"]], speed=0.11, facing=-65),
            "dog": {"at": VP["dog_spot"], "facing": 40},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "crouchRun", "f": 0, "len": 48, "crouch": 0.9}, {"kind": "duck", "f": 44, "len": 999}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 28}],
            **party_dance_acts(),
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "cam": cam2([-16.2, 2.6, 2.2], [-10.2, 1.15, 3.6], 62, [-12.8, 2.2, -0.2], [-5.2, 1.0, 0.6], 58),
        },
    )
    sb.add_shot(
        "05", fit=False, cut=True, set_name="village-party-night", subject={"targets": ["v1", "v2", "p1", "p2", "golem"], "pad": 1.6},
        shot="establishing",
        card="party: bright east dance floor, bunting, hanging lanterns, cake, confetti & music notes — zero skeleton visible",
        figs={"hero": {"at": "prev", "facing": -70}, "dog": {"at": "prev", "facing": 30}, **party_cast_figs()},
        acts={"hero": [{"kind": "duck", "f": 0, "len": 999}], "dog": [{"kind": "headDrop", "f": 0, "len": 28}], **party_dance_acts()},
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "cam": cam2([8.2, 3.8, 17.6], [8.4, 1.5, 2.2], 62, [8.6, 3.5, 16.0], [8.4, 1.5, 2.2], 58),
        },
    )
    sb.add_shot(
        "06", fit=False, cut=True, set_name="village-tree-night", subject="dog", shot="closeup",
        card="shock POV: skeleton's 1st-person view as chained dog lunges straight at lens",
        figs={
            "hero": {"at": [-3.8, 0.0, 3.8], "facing": -75},
            "dog": run_path([VP["dog_spot"], [-2.9, 0.0, 3.5]], speed=0.22, facing=75),
            **party_cast_figs(),
        },
        acts={
            "dog": [{"kind": "panicJump", "f": 2, "len": 16}, {"kind": "expr", "f": 0, "expr": "angry"}],
            **party_dance_acts(),
        },
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "cam": cam2([-5.2, 1.9, 5.2], [-2.0, 1.0, 2.8], 62, [-4.6, 1.7, 4.6], [-2.5, 0.85, 3.2], 54),
        },
    )
    sb.add_shot(
        "07", fit=False, cut=True, set_name="village-tree-night", subject="two:hero,dog", shot="two_shot",
        card="impact: dog slams skeleton down flat onto his back on dirt beside the privacy wall, bow knocked away",
        figs={
            "hero": {"at": VP["hero_pinned"], "facing": 35, "look": "dog"},
            "dog": {"at": [-2.6, 0.0, 3.35], "facing": face([-2.6, 0.0, 3.35], VP["hero_pinned"]), "look": "hero"},
            **party_cast_figs(),
        },
        acts={
            "hero": [
                {"kind": "throw", "f": 0, "len": 6, "height": 0.35, "from": [-2.55, 0.0, 3.95], "to": VP["hero_pinned"]},
                {"kind": "expr", "f": 0, "expr": "shock"},
            ],
            "dog": [{"kind": "bounce", "f": 0, "len": 26}, {"kind": "expr", "f": 0, "expr": "angry"}],
            **party_dance_acts(),
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "shake": [{"f": 6, "amp": 0.18, "len": 8}],
            "cam": cam2([-1.9, 2.05, 9.2], [-2.3, 0.75, 3.5], 52, [-1.7, 1.75, 8.2], [-2.3, 0.65, 3.5], 48),
        },
    )
    sb.add_shot(
        "08", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="medium",
        card="fear: skeleton lies FLAT on his back after tackle and reaches desperately for his bow",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 25}, "dog": {"at": "prev", "facing": -65}, **party_cast_figs()},
        acts={
            "hero": [
                {"kind": "throw", "f": -20, "len": 1, "height": 0.0, "from": [-1.88, 0.0, 3.45], "to": VP["hero_pinned"]},
                {"kind": "reach", "f": 4, "len": 32, "side": "r", "target": [-1.25, 0.18, 4.45]},
                {"kind": "expr", "f": 0, "expr": "worried"},
            ],
            "dog": [{"kind": "nod", "f": 4, "n": 2}],
            **party_dance_acts(),
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "items": [{"item": "bow", "from": [-1.25, 0.15, 4.45], "land": [-1.25, 0.15, 4.45], "f": 0}],
            "cam": cam2([0.3, 1.65, 8.2], [-1.75, 0.45, 3.9], 50, [-0.1, 1.5, 7.6], [-1.7, 0.42, 3.9], 46),
        },
    )
    sb.add_shot(
        "09", fit=False, cut=True, set_name="village-tree-night", subject="dog", shot="closeup",
        sub_shots=[
            {"shot": "closeup", "subject": "dog", "start": 0, "end": "@sniffing"},
            {"shot": "closeup", "subject": "dog", "start": "@sniffing", "end": "end"},
        ],
        card="POV lying down: at 'Then' skeleton's own low eye-level POV looking up at sniffing dog w/ bone arm on right",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 45, "look": "dog"}, "dog": {"at": "prev", "facing": -55, "look": "hero"}, **party_cast_figs()},
        acts={
            "hero": [{"kind": "expr", "f": 6, "expr": "worried"}],
            "dog": [{"kind": "sniff", "f": 2, "len": 38, "target": [-1.8, 0.55, 3.6]}],
            **party_dance_acts(),
        },
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero"],
            "items": [{"item": "bow", "from": [-1.25, 0.15, 4.45], "land": [-1.25, 0.15, 4.45], "f": 0}],
            "cam": [
                {"f": 0, "pos": [-1.2, 0.52, 4.1], "look": [-2.6, 0.4, 3.35], "fov": 60, "ease": "linear"},
                {"f": "@sniffing", "pos": [-1.27, 0.50, 4.03], "look": [-2.6, 0.39, 3.35], "fov": 55, "ease": "linear"},
                {"f": "end", "pos": [-1.31, 0.50, 4.0], "look": [-2.6, 0.38, 3.35], "fov": 54, "ease": "linear"},
            ],
        },
    )
    sb.add_shot(
        "10", fit=False, cut=True, set_name="village-party-night", subject={"targets": ["dog"], "pad": 1.8}, shot="three_quarter",
        card="clue: continuous iron chain tether clearly links dog to the oak trunk",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 65, "look": [-4.5, 0.9, 2.5]}, "dog": {"at": "prev", "facing": -55}, **party_cast_figs()},
        acts={"hero": [{"kind": "point", "f": 6, "len": 24, "target": [-4.5, 0.9, 2.5]}], "dog": [{"kind": "headDrop", "f": 0, "len": 30}], **party_dance_acts()},
        raw={"sky": VILLAGE_SKY, "tethers": leash(), "cam": cam2([-2.0, 1.55, 7.3], [-2.1, 0.68, 2.9], 56, [-2.35, 1.42, 6.6], [-2.0, 0.64, 2.95], 52)},
    )
    sb.add_shot(
        "11", fit=False, cut=True, set_name="village-tree-night", subject="two:hero,dog", shot="medium",
        card="gift: skeleton pulls a bone from his arm and tosses it to the chained dog",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 60, "look": "dog"}, "dog": {"at": "prev", "facing": -65, "look": "hero"}, **party_cast_figs()},
        acts={"hero": [{"kind": "duck", "f": 0, "len": 6}, {"kind": "reach", "f": "@tossed", "len": 22, "target": [-2.4, 0.65, 3.3]}], "dog": [{"kind": "bounce", "f": "@tossed", "len": 20}], **party_dance_acts()},
        props=[{"id": "arm-bone", "item": "bone", "heldBy": "hero"}],
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "held": {"hero": [{"f": 0, "item": None}, {"f": 4, "item": "arm-bone"}, {"f": "@tossed", "item": None}]},
            "items": [{"item": "bone", "from": [-1.9, 1.0, 3.5], "land": [-2.45, 0.12, 3.25], "f": "@tossed", "toss": 1}],
            "cam": cam2([-0.2, 1.9, 8.2], [-2.1, 0.9, 3.4], 50, [-0.8, 1.75, 7.2], [-2.1, 0.85, 3.4], 46),
        },
    )
    # [12] Dog hops a full 360-degree circle around the bone (starts from prev [-2.85, 0, 3.25], ends near (-3.05, 3.65))
    _cx, _cz = -2.45, 3.25
    _circle_n, _circle_ramp, _circle_r = 15, 5, 0.72
    _pts: list[tuple[float, float]] = []
    for _i in range(_circle_n + 1):
        _a = math.radians(146.31 - 360.0 * (_i / _circle_n))
        _r = 0.1803 if _i == 0 else 0.1803 + (_circle_r - 0.1803) * min(1.0, _i / _circle_ramp)
        _pts.append((round(_cx + _r * math.cos(_a), 3), round(_cz + _r * math.sin(_a), 3)))
    _cy: list[float] = []
    for _i in range(_circle_n):
        _dxp = _pts[_i + 1][0] - _pts[_i][0]
        _dzp = _pts[_i + 1][1] - _pts[_i][1]
        _cy.append(math.degrees(math.atan2(-_dxp, _dzp)))
    for _i in range(1, len(_cy)):
        while _cy[_i] - _cy[_i - 1] > 180.0:
            _cy[_i] -= 360.0
        while _cy[_i] - _cy[_i - 1] < -180.0:
            _cy[_i] += 360.0
    _dog_circle_keys = []
    for _i in range(_circle_n + 1):
        _fy = _cy[0] if _i == 0 else _cy[_i - 1]
        _dog_circle_keys.append({
            "f": _i * 4,
            "at": [_pts[_i][0], 0.36 if _i % 2 else 0.0, _pts[_i][1]],
            "facing": round(_fy, 1),
            "ease": "linear",
        })
    _dog_circle_keys.append({
        "f": "end",
        "at": [_pts[-1][0], 0.0, _pts[-1][1]],
        "facing": _dog_circle_keys[-1]["facing"],
        "ease": "linear",
    })
    sb.add_shot(
        "12", fit=False, cut=True, set_name="village-tree-night", subject="dog", shot="three_quarter",
        card="joy: dog physically hops in a full 360-degree circle around the bone on the grass",
        figs={
            "hero": {"at": "prev", "facing": 60, "look": "dog"},
            "dog": {"keys": _dog_circle_keys},
            **party_cast_figs(),
        },
        acts={"dog": [{"kind": "nod", "f": 4, "n": 4}], "hero": [{"kind": "nod", "f": 10, "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}], **party_dance_acts()},
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["airborne:dog@0-60"],
            "items": [{"item": "bone", "from": [_cx, 0.12, _cz], "land": [_cx, 0.12, _cz], "f": 0}],
            "bursts": [{"f": 6, "at": [-2.4, 0.95, 3.3], "colors": ["#ffd84d", "#ff8fa3", "#ffffff"], "n": 10, "speed": 1.6}],
            "cam": cam2([-5.6, 2.5, 6.2], [-2.2, 0.55, 3.3], 54, [-5.2, 2.3, 5.8], [-2.2, 0.5, 3.3], 50),
        },
    )
    sb.add_shot(
        "13", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="face_closeup",
        card="warmth: skeleton nods softly watching the happy dog (front 3/4 view of skeleton's face!)",
        figs={"hero": {"at": "prev", "facing": 35, "look": "dog"}, "dog": {"at": "prev", "facing": -40}, **party_cast_figs()},
        acts={"hero": [{"kind": "patChest", "f": 6, "len": 24}, {"kind": "expr", "f": 6, "expr": "happy"}], "dog": [{"kind": "bounce", "f": 4, "len": 26}], **party_dance_acts()},
        raw={"sky": VILLAGE_SKY, "tethers": leash(), "cam": cam2([-4.2, 1.65, 5.2], [-1.8, 1.45, 3.6], 46, [-3.9, 1.58, 4.9], [-1.8, 1.45, 3.6], 42)},
    )
    sb.add_shot(
        "14", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="medium",
        card="spark: idea glint pops beside skeleton's skull",
        figs={"hero": {"at": "prev", "facing": 10}, "dog": {"at": "prev", "facing": -35}, **party_cast_figs()},
        acts={"hero": [{"kind": "idea", "f": 6, "len": 22}, {"kind": "expr", "f": 6, "expr": "excited"}], "dog": [{"kind": "nod", "f": 6, "n": 2}], **party_dance_acts()},
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "glints": [{"actor": "hero", "f": 4}],
            "worldMarks": [{"at": [-0.85, 2.15, 3.5], "text": "!", "color": "#ffd84d", "scale": 1.4, "from": 6}],
            "cam": cam2([-0.35, 1.95, 7.4], [-1.65, 1.3, 3.6], 46, [-0.6, 1.85, 6.8], [-1.65, 1.3, 3.6], 42),
        },
    )
    sb.add_shot(
        "15", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="wide",
        card="action: skeleton grabs his bow (upright in frame) and hurries west back toward his cave",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": [-1.8, 0.0, 3.6], "facing": -33, "gait": "idle"},
                    {"f": 3, "at": [-1.62, 0.0, 3.98], "facing": -33, "gait": "walk"},
                    {"f": 5, "at": [-1.55, 0.0, 4.12], "facing": -33, "gait": "idle"},
                    {"f": 7, "at": [-1.55, 0.0, 4.12], "facing": -33, "gait": "idle"},
                    {"f": 9, "at": [-1.55, 0.0, 4.12], "facing": 90, "gait": "idle"},
                    {"f": 62, "at": [-10.5, 0.0, 4.65], "facing": 90, "gait": "run", "ease": "linear"},
                    {"f": 75, "at": [-10.5, 0.0, 4.65], "facing": 90, "ease": "linear"},
                ]
            },
            "dog": {"at": [-2.55, 0.0, 3.55], "facing": -55, "look": "hero"},
            **party_cast_figs(),
        },
        acts={"dog": [{"kind": "bounce", "f": 6, "len": 28}, {"kind": "expr", "f": 6, "expr": "happy"}]},
        actions=[{"do": "pickup", "who": "hero", "item": "bow", "f": 4, "from": [-1.25, 0.15, 4.35], "len": 6}],
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "cam": [
                {"f": 0, "pos": [-3.1, 1.6, 8.8], "look": [-1.6, 0.9, 4.12], "fov": 50, "ease": "linear"},
                {"f": 10, "pos": [-3.1, 1.58, 8.65], "look": [-1.65, 0.9, 4.12], "fov": 50, "ease": "linear"},
                {"f": 24, "pos": [-3.8, 1.5, 8.5], "look": [-3.7, 0.82, 4.28], "fov": 49, "ease": "linear"},
                {"f": 36, "pos": [-4.8, 1.46, 8.4], "look": [-5.6, 0.8, 4.4], "fov": 48, "ease": "linear"},
                {"f": 48, "pos": [-5.8, 1.42, 8.3], "look": [-7.7, 0.78, 4.5], "fov": 47, "ease": "linear"},
                {"f": 62, "pos": [-6.5, 1.4, 8.2], "look": [-9.6, 0.76, 4.62], "fov": 46, "ease": "linear"},
            ],
        },
    )

    # =========================================================================
    # ACT 3 — SKELETON'S ORGANIC ROCKY CAVE ROOM: REAL MINECRAFT CHEST! (16–18)
    # =========================================================================
    sb.add_shot(
        "16", fit=False, cut=True, set_name="cave-room", subject="hero", shot="three_quarter",
        card="cave chest: skeleton reaches down and swings real chest lid wide open",
        figs={"hero": {"at": CR["hero_at"], "facing": -145, "look": CR["chest_at"]}},
        acts={"hero": [{"kind": "reach", "f": "@open", "len": 16, "target": [0.5, 0.6, -0.5]}]},
        raw={
            "chests": [real_chest([0, 0, -1], facing="south", open_k=[[0, 0], ["@open", 0.92]])],
            "cam": cam2([2.4, 2.2, 5.6], [-0.5, 1.0, -0.3], 56, [2.0, 2.0, 5.0], [-0.7, 1.0, -0.2], 54),
        },
    )
    sb.add_shot(
        "17", fit=False, cut=True, set_name="cave-room", subject={"at": [0.5, 0.85, -0.5]}, shot="high_angle",
        card="payoff plant: bones glint brightly inside the open real wooden chest (front angle into open mouth!)",
        figs={"hero": {"at": "prev", "facing": -145, "look": CR["chest_at"]}},
        acts={"hero": [{"kind": "bounce", "f": 4, "len": 26}, {"kind": "expr", "f": 4, "expr": "excited"}]},
        raw={
            "chests": [real_chest([0, 0, -1], facing="south", open_k=[[0, 0.92]])],
            "items": [
                {"item": "bone", "from": [0.22, 0.58, -0.56], "land": [0.22, 0.58, -0.56], "f": 0},
                {"item": "bone", "from": [0.42, 0.64, -0.48], "land": [0.42, 0.64, -0.48], "f": 0},
                {"item": "bone", "from": [0.60, 0.60, -0.54], "land": [0.60, 0.60, -0.54], "f": 0},
                {"item": "bone", "from": [0.76, 0.66, -0.44], "land": [0.76, 0.66, -0.44], "f": 0},
                {"item": "bone", "from": [0.34, 0.72, -0.58], "land": [0.34, 0.72, -0.58], "f": 0},
                {"item": "bone", "from": [0.54, 0.74, -0.52], "land": [0.54, 0.74, -0.52], "f": 0},
                {"item": "bone", "from": [0.68, 0.76, -0.58], "land": [0.68, 0.76, -0.58], "f": 0},
                {"item": "bone", "from": [0.46, 0.80, -0.46], "land": [0.46, 0.80, -0.46], "f": 0},
            ],
            "cam": cam2([3.9, 3.05, 2.6], [-0.32, 0.74, -0.28], 58, [3.45, 2.9, 2.15], [-0.28, 0.7, -0.28], 54),
        },
    )
    _h18_a, _h18_b = CR["hero_at"], [0.6, 0.0, 2.2]
    _h18_yaw = face(_h18_a, _h18_b)
    _h18_len = math.hypot(_h18_b[0] - _h18_a[0], _h18_b[2] - _h18_a[2])
    _h18_ux, _h18_uz = (_h18_b[0] - _h18_a[0]) / _h18_len, (_h18_b[2] - _h18_a[2]) / _h18_len
    _c18_off = 0.78
    _c18_a = [round(_h18_a[0] + _c18_off * _h18_ux, 3), 0.78, round(_h18_a[2] + _c18_off * _h18_uz, 3)]
    _c18_b = [round(_h18_b[0] + _c18_off * _h18_ux, 3), 0.78, round(_h18_b[2] + _c18_off * _h18_uz, 3)]
    sb.add_shot(
        "18", fit=False, cut=True, set_name="cave-room", subject="hero", shot="medium",
        card="carry: skeleton walks holding real wooden chest cleanly in front of outstretched arms (zero rib clipping!)",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": _h18_a, "facing": _h18_yaw, "gait": "walk", "ease": "linear"},
                    {"f": "end", "at": _h18_b, "facing": _h18_yaw, "gait": "idle", "ease": "linear"},
                ]
            }
        },
        acts={"hero": [{"kind": "lift", "f": 0, "len": 999}]},
        raw={
            "chests": [
                real_chest(
                    [0, 0, -1], facing="south", open_k=0.0, scale=0.64,
                    pos=[[0, _c18_a], ["end", _c18_b]],
                    rot=[[0, [0, -_h18_yaw, 0]], ["end", [0, -_h18_yaw, 0]]],
                ),
            ],
            "cam": cam2([2.6, 1.9, 5.6], [-0.25, 1.05, 0.9], 54, [3.0, 1.8, 5.4], [0.65, 1.05, 2.2], 50),
        },
    )

    # =========================================================================
    # ACT 4 — GOLEM PATROL, REAL TRIP, REAL DUCK, HORROR PEEK & GOLEM POV (19–28)
    # =========================================================================
    # [19] Cut low-angle on the golem in the party: arms crossed watching, double-take toward the grove wall on "someone big"
    sb.add_shot(
        "19", fit=False, cut=True, set_name="village-party-night", subject="golem", shot="low_angle",
        card="threat: low angle on towering golem in party; arms crossed, then double-take toward the grove on 'someone big'",
        figs={
            "hero": {"at": [-10.5, 0.0, 4.6], "facing": -75},
            "dog": {"at": [-2.6, 0.0, 3.5], "facing": 40},
            "v1": {"at": VP["party_v1"], "facing": -45},
            "v2": {"at": VP["party_v2"], "facing": 40},
            "p1": {"at": VP["party_p1"], "facing": -20},
            "p2": {"at": VP["party_p2"], "facing": 25},
            "golem": {"at": [8.4, 0.0, 4.8], "facing": 99, "look": [-2.8, 0.8, 3.0]},
        },
        acts={
            "golem": [{"kind": "armsCrossed", "f": 0, "len": 999}, {"kind": "doubleTake", "f": 30, "len": 22}],
            "dog": [{"kind": "bounce", "f": 0, "len": 30}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "wave", "f": 2, "len": 34}], "p2": [{"kind": "armsUp", "f": 0, "len": 34}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "bursts": party_confetti(),
            "items": [{"item": "bone", "from": [-2.45, 0.12, 3.25], "land": [-2.45, 0.12, 3.25], "f": 0}],
            "tags": ["lead:golem"],
            "cam": cam2([4.6, 1.35, 7.6], [8.4, 1.95, 4.8], 52, [5.2, 1.3, 7.1], [8.4, 1.85, 4.8], 46),
        },
    )
    # [20] Over-golem's-shoulder menacing reveal: golem in foreground-left stares down at the chained dog chewing the bone
    sb.add_shot(
        "20", fit=False, cut=True, set_name="village-tree-night", subject="dog", shot="over_shoulder",
        card="suspicion: over-golem's-shoulder menacing reveal gazing at dog chewing bone in secluded grove",
        figs={
            "hero": {"at": [-10.5, 0.0, 4.6], "facing": -75},
            "dog": {"at": [-2.6, 0.0, 3.45], "facing": -25, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": [-2.6, 0.0, 5.2], "facing": face([-2.6, 0.0, 5.2], [-2.6, 0.0, 3.45]), "look": "dog"},
        },
        acts={
            "dog": [{"kind": "nod", "f": 2, "n": 3}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "golem": [{"kind": "armsCrossed", "f": 0, "len": 999}, {"kind": "headDrop", "f": 0, "len": 999}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "held": {"dog": [{"f": 0, "item": "bone"}]},
            "tags": ["lead:dog"],
            "items": [{"item": "bone", "from": [-2.45, 0.12, 3.25], "land": [-2.45, 0.12, 3.25], "f": 0}],
            "cam": cam2([0.6, 2.1, 8.0], [-2.54, 1.06, 4.25], 48, [0.5, 2.02, 7.6], [-2.55, 1.02, 4.05], 46),
        },
    )
    # [21] Dynamic side-tracking truck with booming heavy golem strides + villagers parting + locked chest carry!
    _h21_a, _h21_b = [-10.5, 0.0, 4.6], [-6.0, 0.0, 4.8]
    _h21_yaw = face(_h21_a, _h21_b)
    sb.add_shot(
        "21", fit=False, cut=True, set_name="village-party-night", subject="golem", shot="wide",
        card="patrol: dynamic tracking truck as golem storms past cheering crowd w/ heavy stomping footstep shakes",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": _h21_a, "facing": _h21_yaw, "gait": "walk", "ease": "linear"},
                    {"f": "end", "at": _h21_b, "facing": _h21_yaw, "gait": "idle", "ease": "linear"},
                ]
            },
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {
                "keys": [
                    {"f": 0, "at": [10.6, 0.0, 4.8], "facing": 90, "gait": "walk", "ease": "linear"},
                    {"f": "end", "at": [5.8, 0.0, 5.0], "facing": 90, "gait": "idle", "ease": "linear"},
                ]
            },
        },
        acts={
            "hero": [{"kind": "lift", "f": 0, "len": 999}],
            "golem": [{"kind": "armsCrossed", "f": 0, "len": 16}],
            "v1": [{"kind": "bounce", "f": 0, "len": 40}], "v2": [{"kind": "wave", "f": 4, "len": 36}],
            "p1": [{"kind": "bounce", "f": 2, "len": 40}], "p2": [{"kind": "armsUp", "f": 0, "len": 36}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "bursts": party_confetti(),
            "shake": [{"f": 12, "amp": 0.10, "len": 4}, {"f": 34, "amp": 0.10, "len": 4}, {"f": 56, "amp": 0.10, "len": 4}],
            "chests": [
                real_chest(
                    [-2, 0, 4], facing="east", open_k=0.0, scale=0.64,
                    pos=[[0, [-9.72, 0.78, 4.63]], ["end", [-5.22, 0.78, 4.83]]],
                ),
            ],
            "cam": cam2([10.4, 2.0, 11.4], [10.2, 1.45, 4.6], 58, [5.6, 1.9, 10.6], [5.8, 1.45, 4.8], 56),
        },
    )
    # [22] Single third-person shot: skeleton trudging with chest trips hard, chest tumbles open and spills bones
    sb.add_shot(
        "22", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="medium",
        card="trip: third-person skeleton trips hard carrying chest; chest tumbles open spilling bones across the grass",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": [-6.0, 0.0, 4.8], "facing": -90, "gait": "run", "ease": "linear"},
                    {"f": "@tripped", "at": [-3.65, 0.0, 4.8], "facing": -90, "gait": "idle"},
                    {"f": "end", "at": [-3.65, 0.0, 4.8], "facing": -90, "gait": "idle"},
                ]
            },
            "dog": {"at": [-2.6, 0.0, 3.45], "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": [5.8, 0.0, 5.0], "facing": 90},
        },
        acts={
            "hero": [
                {"kind": "lift", "f": 0, "len": 32},
                {"kind": "trip", "f": "@tripped", "len": 50},
                {"kind": "expr", "f": "@tripped", "expr": "shock"},
            ],
            "dog": [{"kind": "bounce", "f": "@dropped", "len": 20}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["ignore:v1", "ignore:v2", "ignore:p1", "ignore:p2", "ignore:golem"],
            "shake": [{"f": "@tripped", "amp": 0.24, "len": 10}, {"f": "@dropped", "amp": 0.28, "len": 10}],
            "chests": [
                real_chest(
                    [-2, 0, 4], facing="east", scale=0.68,
                    open_k=[[0, 0.0], ["@tripped", 0.15], ["@tripped+12", 0.88]],
                    pos=[
                        [0, [-5.22, 0.78, 4.8]],
                        ["@tripped", [-2.87, 0.78, 4.8]],
                        ["@tripped+12", [-1.68, 0.35, 4.74]],
                        ["@tripped+18", [-1.55, 0.0, 4.72]],
                    ],
                    rot=[
                        [0, [0, 0, 0]],
                        ["@tripped", [30, 0, -18]],
                        ["@tripped+12", [55, 0, -10]],
                        ["@tripped+18", [0, 0, 0]],
                    ],
                ),
            ],
            "items": [
                {"item": "bone", "from": [-1.70, 0.75, 4.70], "land": [-1.30, 0.10, 5.02], "f": "@tripped+10"},
                {"item": "bone", "from": [-1.72, 0.76, 4.68], "land": [-1.48, 0.10, 5.28], "f": "@tripped+10"},
                {"item": "bone", "from": [-1.68, 0.74, 4.72], "land": [-1.86, 0.10, 4.44], "f": "@tripped+10"},
                {"item": "bone", "from": [-1.74, 0.78, 4.70], "land": [-1.70, 0.10, 5.18], "f": "@tripped+10"},
                {"item": "bone", "from": [-1.70, 0.75, 4.74], "land": [-2.12, 0.10, 4.78], "f": "@tripped+10"},
                {"item": "bone", "from": [-1.76, 0.77, 4.68], "land": [-1.22, 0.10, 4.78], "f": "@tripped+10"},
                {"item": "bone", "from": [-1.72, 0.74, 4.72], "land": [-2.06, 0.10, 5.20], "f": "@tripped+10"},
            ],
            "bursts": [{"f": "@dropped", "at": [-1.8, 0.25, 4.8], "colors": ["#a0805a", "#d0c4a4", "#6e563a"], "n": 16, "speed": 2.2}],
            "cam": [
                {"f": 0, "pos": [-2.0, 2.2, 10.6], "look": [-5.0, 1.0, 4.8], "fov": 56, "ease": "linear"},
                {"f": 30, "pos": [-1.9, 2.1, 10.3], "look": [-3.45, 0.9, 4.8], "fov": 56, "ease": "linear"},
                {"f": 44, "pos": [-1.8, 2.0, 10.0], "look": [-2.8, 0.72, 4.8], "fov": 55, "ease": "linear"},
                {"f": "end", "pos": [-1.7, 1.9, 9.8], "look": [-2.55, 0.65, 4.85], "fov": 54, "ease": "linear"},
            ],
        },
    )
    # [23] Cut to skeleton LYING FLAT well clear of spilled chest -> snap crash-zoom onto golem reacting around hedge!
    sb.add_shot(
        "23", fit=False, cut=True, set_name="village-party-night", subject="golem", shot="medium",
        card="reaction: skeleton lying flat 1.8m clear of spilled chest -> crash-zoom whip onto golem hearing crash around wall",
        figs={
            "hero": {"at": [-3.65, 0.0, 4.8], "facing": -90},
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 92, "look": VP["chest_drop"]},
        },
        acts={
            "hero": [{"kind": "throw", "f": -20, "len": 1, "height": 0.0, "from": [-3.85, 0.0, 4.8], "to": [-3.65, 0.0, 4.8]}],
            "golem": [
                {"kind": "doubleTake", "f": 20, "len": 22},
                {"kind": "golemSmash", "f": 26, "n": 1, "every": 14},
                {"kind": "expr", "f": 18, "expr": "shock"},
            ],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "shake": [{"f": 22, "amp": 0.20, "len": 8}],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.85, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "items": [
                {"item": "bone", "from": [-1.75, 0.10, 5.25], "land": [-1.75, 0.10, 5.25], "f": 0},
                {"item": "bone", "from": [-1.25, 0.10, 5.05], "land": [-1.25, 0.10, 5.05], "f": 0},
                {"item": "bone", "from": [-1.5, 0.56, 4.7], "land": [-1.5, 0.56, 4.7], "f": 0},
            ],
            "worldMarks": [{"at": [5.8, 3.1, 5.0], "text": "?", "color": "#ff6655", "scale": 1.35, "from": 16}],
            "cam": [
                {"f": 0, "pos": [-2.6, 1.6, 9.2], "look": [-3.2, 0.52, 4.75], "fov": 56, "ease": "linear"},
                {"f": 14, "pos": [2.6, 1.55, 9.2], "look": [5.8, 1.85, 5.0], "fov": 56, "ease": "linear", "cut": True},
                {"f": 38, "pos": [3.05, 1.50, 8.4], "look": [5.8, 1.85, 5.0], "fov": 50, "ease": "linear"},
                {"f": "end", "pos": [3.5, 1.45, 7.6], "look": [5.8, 1.85, 5.0], "fov": 44, "ease": "linear"},
            ],
        },
    )
    # [24] Skeleton runs around the trunk and ducks behind it; golem approaches the grove corner
    sb.add_shot(
        "24", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="follow_rear",
        card="hide: skeleton runs around the oak trunk and ducks low behind it while golem nears the corner",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": [-5.9, 0.0, 0.9], "facing": -126, "gait": "run", "ease": "linear"},
                    {"f": 4, "at": [-5.22, 0.0, 0.4], "facing": -126, "gait": "idle"},
                    {"f": 8, "at": [-5.22, 0.0, 0.4], "facing": -45, "gait": "idle"},
                    {"f": "end", "at": [-5.22, 0.0, 0.4], "facing": -45, "gait": "idle"},
                ]
            },
            "dog": {"at": [-2.6, 0.0, 3.45], "facing": 40},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", [2.8, 0.0, 6.5]], speed=0.09),
        },
        acts={
            "hero": [{"kind": "duck", "f": 1, "len": 999}, {"kind": "doubleTake", "f": 10, "len": 20}],
            "dog": [{"kind": "nod", "f": 4, "n": 1}],
            "v1": [{"kind": "bounce", "f": 0, "len": 34}], "v2": [{"kind": "bounce", "f": 4, "len": 34}],
            "p1": [{"kind": "nod", "f": 2, "n": 2}], "p2": [{"kind": "nod", "f": 6, "n": 2}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["ignore:golem"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.88, pos=[[0, [-1.55, 0.0, 4.72]]])],
            "items": [
                {"item": "bone", "from": [-1.70, 0.10, 5.18], "land": [-1.70, 0.10, 5.18], "f": 0},
                {"item": "bone", "from": [-1.48, 0.10, 5.28], "land": [-1.48, 0.10, 5.28], "f": 0},
                {"item": "bone", "from": [-1.86, 0.10, 4.44], "land": [-1.86, 0.10, 4.44], "f": 0},
            ],
            "cam": cam2([-8.6, 1.9, 4.7], [-5.2, 0.85, 1.4], 52, [-7.8, 1.75, 4.1], [-5.15, 0.8, 1.1], 46),
        },
    )
    # [25] Heavy walking golem stops, steps to the trunk and peeks behind it; skeleton perched hidden in canopy
    sb.add_shot(
        "25", fit=False, cut=True, set_name="village-tree-night", subject="golem", shot="medium",
        sub_shots=[
            {"shot": "medium", "subject": "golem", "start": 0, "end": "@stopped"},
            {"shot": "closeup", "subject": "golem", "start": "@stopped", "end": "end"},
        ],
        card="peek: heavy golem strides to the oak, stops, sidesteps and leans around the trunk to peek behind it",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": [-2.6, 0.0, 3.45], "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {
                "keys": [
                    {"f": 0, "at": [2.8, 0.0, 6.5], "facing": 60.3, "gait": "walk", "ease": "linear"},
                    {"f": 5, "at": [1.4, 0.0, 7.05], "facing": 68.5, "gait": "walk", "ease": "linear"},
                    {"f": 13, "at": [-0.35, 0.0, 6.75], "facing": 99.7, "gait": "walk", "ease": "linear"},
                    {"f": 18, "at": [-2.6, 0.0, 5.4], "facing": 120.9, "gait": "walk", "ease": "linear"},
                    {"f": 21, "at": [-3.5, 0.0, 4.75], "facing": 125.8, "gait": "idle"},
                    {"f": "@peeked-8", "at": [-3.5, 0.0, 4.75], "facing": 125.8, "gait": "idle"},
                    {"f": "@peeked-4", "at": [-4.15, 0.0, 4.86], "facing": 90, "gait": "idle"},
                    {"f": "@peeked", "at": [-4.15, 0.0, 4.86], "facing": 166, "look": [-5.2, 0.7, 0.6], "gait": "idle"},
                    {"f": "end", "at": [-4.15, 0.0, 4.86], "facing": 166, "look": [-5.2, 0.7, 0.6], "gait": "idle"},
                ]
            },
        },
        acts={
            "golem": [
                {"kind": "doubleTake", "f": "@peeked-6", "len": 18},
                {"kind": "headShake", "f": "@peeked+20", "len": 26},
            ],
            "dog": [{"kind": "headDrop", "f": 0, "len": 999}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "lead:golem", "ignore:hero"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.88, pos=[[0, [-1.55, 0.0, 4.72]]])],
            "items": [
                {"item": "bone", "from": [-1.72, 0.56, 4.68], "land": [-1.72, 0.56, 4.68], "f": 0},
                {"item": "bone", "from": [-1.45, 0.62, 4.62], "land": [-1.45, 0.62, 4.62], "f": 0},
                {"item": "bone", "from": [-1.25, 0.50, 4.68], "land": [-1.25, 0.50, 4.68], "f": 0},
                {"item": "bone", "from": [-1.75, 0.10, 5.25], "land": [-1.75, 0.10, 5.25], "f": 0},
                {"item": "bone", "from": [-1.30, 0.10, 5.05], "land": [-1.30, 0.10, 5.05], "f": 0},
            ],
            "cam": [
                {"f": 0, "pos": [-8.4, 2.2, 7.4], "look": [-0.5, 1.45, 6.6], "fov": 54, "ease": "linear"},
                {"f": 5, "pos": [-8.6, 2.2, 7.2], "look": [-0.8, 1.45, 6.8], "fov": 54, "ease": "linear"},
                {"f": 13, "pos": [-8.5, 2.15, 7.0], "look": [-1.6, 1.45, 6.2], "fov": 54, "ease": "linear"},
                {"f": 18, "pos": [-8.3, 2.1, 6.6], "look": [-2.9, 1.45, 5.4], "fov": 52, "ease": "linear"},
                {"f": 21, "pos": [-8.0, 2.05, 6.2], "look": [-3.6, 1.45, 4.8], "fov": 52, "ease": "linear"},
                {"f": 43, "pos": [-8.2, 2.05, 6.1], "look": [-4.0, 1.4, 4.7], "fov": 52, "ease": "linear"},
                {"f": 47, "pos": [-8.35, 2.05, 6.2], "look": [-4.1, 1.38, 4.82], "fov": 52, "ease": "linear"},
                {"f": 51, "pos": [-8.4, 2.05, 6.2], "look": [-4.15, 1.35, 4.86], "fov": 52, "ease": "linear"},
                {"f": "end", "pos": [-8.45, 2.05, 6.1], "look": [-4.15, 1.3, 4.86], "fov": 52, "ease": "linear"},
            ],
        },
    )
    sb.add_shot(
        "26", fit=False, cut=True, set_name="village-tree-night", subject="golem", shot="medium",
        card="silence: golem stares at empty grass behind the tree and slowly shakes his head — nothing there",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": [-2.6, 0.0, 3.45], "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 166.8, "look": [-5.2, 0.7, 0.6]},
        },
        acts={
            "golem": [{"kind": "headShake", "f": 1, "len": 15}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 999}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "empty_beat", "lead:golem", "ignore:hero", "ignore:dog", "ignore:v1", "ignore:v2", "ignore:p1", "ignore:p2"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.88, pos=[[0, [-1.55, 0.0, 4.72]]])],
            "items": [
                {"item": "bone", "from": [-1.72, 0.56, 4.68], "land": [-1.72, 0.56, 4.68], "f": 0},
                {"item": "bone", "from": [-1.45, 0.62, 4.62], "land": [-1.45, 0.62, 4.62], "f": 0},
                {"item": "bone", "from": [-1.25, 0.50, 4.68], "land": [-1.25, 0.50, 4.68], "f": 0},
                {"item": "bone", "from": [-1.75, 0.10, 5.25], "land": [-1.75, 0.10, 5.25], "f": 0},
                {"item": "bone", "from": [-1.30, 0.10, 5.05], "land": [-1.30, 0.10, 5.05], "f": 0},
            ],
            "cam": cam2([-8.8, 1.9, 5.9], [-4.1, 1.12, 4.8], 52, [-8.5, 1.84, 5.8], [-4.09, 1.05, 4.8], 51),
        },
    )
    sb.add_shot(
        "27", fit=False, cut=True, set_name="village-tree-night", subject={"at": [-1.45, 0.55, 4.75]}, shot="high_angle",
        card="misdirect: golem's eyes land on the open wooden chest overflowing with bones on the grass",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": [-2.6, 0.0, 3.45], "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": face([-4.15, 0.0, 4.86], [-1.45, 0.55, 4.75]), "look": [-1.45, 0.55, 4.75]},
        },
        acts={"golem": [{"kind": "nod", "f": 10, "n": 1}], "dog": [{"kind": "bounce", "f": 6, "len": 24}]},
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "ignore:hero", "ignore:golem"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.92, pos=[[0, [-1.55, 0.0, 4.72]]])],
            "items": [
                {"item": "bone", "from": [-1.92, 0.56, 4.68], "land": [-1.92, 0.56, 4.68], "f": 0},
                {"item": "bone", "from": [-1.62, 0.68, 4.62], "land": [-1.62, 0.68, 4.62], "f": 0},
                {"item": "bone", "from": [-1.36, 0.62, 4.70], "land": [-1.36, 0.62, 4.70], "f": 0},
                {"item": "bone", "from": [-1.74, 0.76, 4.58], "land": [-1.74, 0.76, 4.58], "f": 0},
                {"item": "bone", "from": [-1.48, 0.78, 4.66], "land": [-1.48, 0.78, 4.66], "f": 0},
                {"item": "bone", "from": [-2.10, 0.12, 5.30], "land": [-2.10, 0.12, 5.30], "f": 0},
                {"item": "bone", "from": [-1.85, 0.12, 5.48], "land": [-1.85, 0.12, 5.48], "f": 0},
                {"item": "bone", "from": [-1.55, 0.12, 5.20], "land": [-1.55, 0.12, 5.20], "f": 0},
                {"item": "bone", "from": [-1.30, 0.12, 5.38], "land": [-1.30, 0.12, 5.38], "f": 0},
                {"item": "bone", "from": [-1.10, 0.12, 5.15], "land": [-1.10, 0.12, 5.15], "f": 0},
            ],
            "cam": cam2([-0.2, 2.4, 8.8], [-1.45, 0.55, 4.75], 46, [-0.55, 2.25, 8.3], [-1.45, 0.5, 4.72], 43),
        },
    )
    sb.add_shot(
        "28", fit=False, cut=True, set_name="village-party-night", subject="golem", shot="wide",
        card="relief: golem shrugs it off and walks cheerfully around the front wall corner back to the east party",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": [-2.6, 0.0, 3.45], "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", [-2.8, 0.0, 6.9], [2.0, 0.0, 7.2], [6.8, 0.0, 6.2], [10.2, 0.0, 4.4], VP["party_golem"]], start=8, speed=0.30),
        },
        acts={
            "golem": [{"kind": "shrug", "f": 2, "len": 24}, {"kind": "bounce", "f": 26, "len": 40}, {"kind": "wave", "f": 34, "len": 26}],
            "v1": [{"kind": "bounce", "f": 0, "len": 40}], "v2": [{"kind": "bounce", "f": 4, "len": 40}],
            "p1": [{"kind": "wave", "f": 2, "len": 38}], "p2": [{"kind": "armsUp", "f": 0, "len": 38}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "tags": ["airborne:hero@0-999", "ignore:hero"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.9, pos=[[0, [-1.55, 0.0, 4.72]]])],
            "items": [
                {"item": "bone", "from": [-2.10, 0.12, 5.30], "land": [-2.10, 0.12, 5.30], "f": 0},
                {"item": "bone", "from": [-1.85, 0.12, 5.48], "land": [-1.85, 0.12, 5.48], "f": 0},
                {"item": "bone", "from": [-1.55, 0.12, 5.20], "land": [-1.55, 0.12, 5.20], "f": 0},
            ],
            "cam": [
                {"f": 0, "pos": [0.12, 2.75, 15.21], "look": [-3.4, 1.2, 6.72], "fov": 55, "ease": "linear"},
                {"f": 8, "pos": [0.12, 2.75, 15.21], "look": [-3.4, 1.2, 6.72], "fov": 55, "ease": "linear"},
                {"f": 12, "pos": [0.46, 2.75, 15.17], "look": [-2.82, 1.2, 6.64], "fov": 55, "ease": "linear"},
                {"f": 20, "pos": [1.38, 2.75, 15.06], "look": [-1.2, 1.2, 6.44], "fov": 55, "ease": "linear"},
                {"f": 28, "pos": [2.58, 2.75, 14.91], "look": [0.91, 1.2, 6.18], "fov": 55, "ease": "linear"},
                {"f": 36, "pos": [3.76, 2.75, 14.77], "look": [3.0, 1.2, 5.92], "fov": 55, "ease": "linear"},
                {"f": 44, "pos": [4.94, 2.75, 14.63], "look": [5.06, 1.2, 5.66], "fov": 55, "ease": "linear"},
                {"f": 52, "pos": [6.06, 2.75, 14.5], "look": [7.04, 1.2, 5.41], "fov": 55, "ease": "linear"},
                {"f": 60, "pos": [6.93, 2.85, 15.83], "look": [7.93, 1.2, 5.03], "fov": 56, "ease": "linear"},
                {"f": 67, "pos": [7.8, 2.95, 17.3], "look": [8.75, 1.2, 4.6], "fov": 58, "ease": "linear"},
                {"f": "end", "pos": [7.8, 2.95, 17.3], "look": [8.75, 1.2, 4.6], "fov": 58, "ease": "linear"},
            ],
        },
    )

    # =========================================================================
    # ACT 5 — TREE REVEAL, HOP DOWN, POUR PILE, 3-CUT POV (29–35)
    # =========================================================================
    sb.add_shot(
        "29", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="low_angle",
        card="reveal tilt-up: camera pans UP oak trunk to skeleton wiping brow atop canopy",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "wipeBrow", "f": 18, "len": 24}, {"kind": "expr", "f": 18, "expr": "happy"}],
            "dog": [{"kind": "lookUp", "f": 6, "len": 24}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["airborne:hero@0-999"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.92, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "cam": cam2([-2.4, 3.0, 12.6], [-4.5, 4.2, 2.5], 54, [-2.8, 4.6, 11.2], [-4.5, 5.7, 2.5], 48),
        },
    )
    sb.add_shot(
        "30", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="three_quarter",
        card="hop down: skeleton hops down from canopy, reaches into his ribcage and tosses the dog another bone",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": VP["tree_perch"], "facing": -62, "ease": "linear"},
                    {"f": 4, "at": [-3.65, 5.6, 2.95], "facing": -62, "ease": "linear"},
                    {"f": 8, "at": [-2.55, 5.65, 3.55], "facing": -60, "ease": "linear"},
                    {"f": 11, "at": [-1.35, 5.35, 4.25], "facing": -58, "ease": "linear"},
                    {"f": 13, "at": [-0.6, 4.4, 4.75], "facing": -30, "ease": "linear"},
                    {"f": 15, "at": [-0.55, 2.4, 5.3], "facing": 25, "ease": "linear"},
                    {"f": 17, "at": [-0.8, 0.0, 5.45], "facing": 92, "ease": "linear"},
                    {"f": 20, "at": [-1.0, 0.0, 5.7], "facing": 75, "ease": "linear"},
                    {"f": 22, "at": [-2.3, 0.0, 5.2], "facing": 155, "ease": "linear"},
                    {"f": 24, "at": [-2.1, 0.0, 4.3], "facing": 150, "ease": "linear"},
                    {"f": 26, "at": [-2.1, 0.0, 4.3], "facing": -165.4, "look": "dog", "gait": "idle"},
                    {"f": "end", "at": [-2.1, 0.0, 4.3], "facing": -165.4, "look": "dog", "gait": "idle"},
                ]
            },
            "dog": {"at": [-1.8, 0.0, 3.15], "facing": face([-1.8, 0.0, 3.15], [-2.1, 0.0, 4.3]), "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "armsUp", "f": 3, "len": 14}, {"kind": "reach", "f": 26, "len": 18, "target": [-1.85, 0.45, 3.35]}],
            "dog": [{"kind": "bounce", "f": 28, "len": 22}, {"kind": "lookUp", "f": 26, "len": 20}],
            "v1": [{"kind": "bounce", "f": 0, "len": 30}], "v2": [{"kind": "bounce", "f": 4, "len": 30}],
            "p1": [{"kind": "nod", "f": 2, "n": 2}], "p2": [{"kind": "nod", "f": 6, "n": 2}],
        },
        props=[{"id": "bone-two", "item": "bone", "heldBy": "hero"}],
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["airborne:hero@0-17", "lead:hero", "frame:hero", "frame:dog"],
            "held": {"hero": [{"f": 0, "item": "bone-two"}, {"f": 28, "item": None}]},
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.92, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "items": [{"item": "bone", "from": [-2.05, 0.95, 4.2], "land": [-1.95, 0.12, 3.45], "f": 28}],
            "bursts": [
                {"f": 17, "at": [-0.8, 0.15, 5.45], "colors": ["#a0805a", "#d0c4a4"], "n": 10, "speed": 1.6},
                {"f": 40, "at": [-1.95, 0.45, 3.35], "colors": ["#ffd84d", "#ffffff"], "n": 8, "speed": 1.3},
            ],
            "cam": [
                {"f": 0, "pos": [-0.5, 6.0, -0.8], "look": [-4.2, 5.7, 2.6], "fov": 46, "ease": "linear"},
                {"f": 8, "pos": [-0.75, 4.3, -1.9], "look": [-2.6, 5.8, 3.6], "fov": 48, "ease": "linear"},
                {"f": 11, "pos": [-0.7, 4.4, -2.6], "look": [-1.5, 3.5, 4.1], "fov": 74, "ease": "linear"},
                {"f": 13, "pos": [-0.7, 4.0, -2.6], "look": [-1.0, 2.9, 4.5], "fov": 76, "ease": "linear"},
                {"f": 15, "pos": [-0.75, 3.4, -2.4], "look": [-1.0, 2.0, 4.8], "fov": 68, "ease": "linear"},
                {"f": 17, "pos": [-0.8, 2.7, -1.8], "look": [-1.2, 1.1, 4.8], "fov": 56, "ease": "linear"},
                {"f": 24, "pos": [-0.8, 2.0, -1.0], "look": [-2.0, 0.7, 4.1], "fov": 50, "ease": "linear"},
                {"f": "end", "pos": [-0.85, 1.9, -0.8], "look": [-1.95, 0.7, 3.9], "fov": 48, "ease": "linear"},
            ],
        },
    )
    sb.add_shot(
        "31", fit=False, cut=True, set_name="village-tree-night", subject="two:hero,dog", shot="over_shoulder",
        card="pour pile: dog wants more, so skeleton tips the real chest and pours a whole pile of bones out",
        figs={
            "hero": {"at": [-2.15, 0.0, 4.35], "facing": face([-2.15, 0.0, 4.35], [-2.9, 0.7, 3.45]), "look": [-2.9, 0.7, 3.45]},
            "dog": {"at": [-1.8, 0.0, 3.15], "facing": face([-1.8, 0.0, 3.15], [-2.15, 0.0, 4.35]), "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [
                {"kind": "lift", "f": 0, "len": 26},
                {"kind": "reach", "f": 6, "len": 26, "target": [-2.8, 0.7, 3.55]},
                {"kind": "expr", "f": 2, "expr": "happy"},
            ],
            "dog": [{"kind": "bounce", "f": 0, "len": 44}, {"kind": "nod", "f": 6, "n": 4}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "chests": [
                real_chest(
                    [-2, 0, 4], facing="west", scale=0.72,
                    open_k=[[0, 0.92], [5, 1.0], ["end", 0.92]],
                    pos=[
                        [0, [-1.55, 0.0, 4.72]],
                        [5, [-2.58, 0.95, 3.82]],
                        [26, [-2.58, 0.95, 3.82]],
                        ["end", [-1.55, 0.0, 4.72]],
                    ],
                    rot=[
                        [0, [0, 0, 0]],
                        [5, [-78, 0, 78]],
                        [26, [-78, 0, 78]],
                        ["end", [0, 0, 0]],
                    ],
                ),
            ],
            "items": [
                {"item": "bone", "from": [-2.90, 0.12, 3.42], "land": [-2.90, 0.12, 3.42], "f": 0},
                {"item": "bone", "from": [-3.02, 0.12, 3.58], "land": [-3.02, 0.12, 3.58], "f": 0},
                {"item": "bone", "from": [-2.62, 0.88, 3.68], "land": [-2.72, 0.10, 3.20], "f": 4},
                {"item": "bone", "from": [-2.64, 0.90, 3.70], "land": [-2.90, 0.12, 3.08], "f": 6},
                {"item": "bone", "from": [-2.60, 0.92, 3.72], "land": [-3.10, 0.10, 3.28], "f": 8},
                {"item": "bone", "from": [-2.66, 0.89, 3.68], "land": [-2.55, 0.12, 3.36], "f": 10},
                {"item": "bone", "from": [-2.62, 0.91, 3.72], "land": [-2.98, 0.16, 3.50], "f": 12},
                {"item": "bone", "from": [-2.64, 0.90, 3.70], "land": [-3.28, 0.10, 3.60], "f": 14},
                {"item": "bone", "from": [-2.60, 0.92, 3.68], "land": [-2.48, 0.12, 3.05], "f": 16},
            ],
            "bursts": [{"f": 12, "at": [-2.9, 0.55, 3.5], "colors": ["#ffffff", "#ffd84d", "#ff8fa3"], "n": 14, "speed": 1.6}],
            "cam": cam2([-5.8, 2.0, 5.9], [-2.28, 0.68, 4.15], 54, [-5.2, 1.88, 5.3], [-2.22, 0.62, 4.05], 50),
        },
    )
    sb.add_shot(
        "32", fit=False, cut=True, set_name="village-tree-night", subject={"at": [-3.35, 0.8, 2.8]}, shot="closeup",
        card="POV 1/3: skeleton's eyes snap tightly onto the iron chain locking the dog to the trunk",
        figs={
            "hero": {"at": [-2.1, 0.0, 4.3], "facing": 135},
            "dog": {"at": [-1.8, 0.0, 3.15], "facing": 16, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"dog": [{"kind": "headDrop", "f": 0, "len": 30}]},
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero", "ignore:dog"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.95, pos=[[0, [-1.55, 0.0, 4.72]]])],
            "items": [
                {"item": "bone", "from": [-2.85, 0.12, 3.15], "land": [-2.85, 0.12, 3.15], "f": 0},
                {"item": "bone", "from": [-2.55, 0.12, 3.30], "land": [-2.55, 0.12, 3.30], "f": 0},
                {"item": "bone", "from": [-2.95, 0.18, 3.10], "land": [-2.95, 0.18, 3.10], "f": 0},
                {"item": "bone", "from": [-2.70, 0.22, 3.20], "land": [-2.70, 0.22, 3.20], "f": 0},
            ],
            "cam": cam2([-1.0, 1.7, 6.4], [-3.35, 0.8, 2.8], 56, [-1.05, 1.68, 6.2], [-3.35, 0.8, 2.8], 54),
        },
    )
    sb.add_shot(
        "33", fit=False, cut=True, set_name="village-tree-night", subject="dog", shot="closeup",
        card="POV 2/3: skeleton's eyes snap right onto the hungry chained dog sitting in bones",
        figs={
            "hero": {"at": [-2.1, 0.0, 4.3], "facing": 145},
            "dog": {"at": "prev", "facing": face([-1.8, 0.0, 3.15], [-2.1, 0.0, 4.3]), "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"dog": [{"kind": "lookUp", "f": 0, "len": 30}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.95, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "items": [
                {"item": "bone", "from": [-2.26, 0.12, 3.62], "land": [-2.26, 0.12, 3.62], "f": 0},
                {"item": "bone", "from": [-2.05, 0.12, 3.55], "land": [-2.05, 0.12, 3.55], "f": 0},
                {"item": "bone", "from": [-1.80, 0.12, 3.76], "land": [-1.80, 0.12, 3.76], "f": 0},
                {"item": "bone", "from": [-1.52, 0.12, 3.62], "land": [-1.52, 0.12, 3.62], "f": 0},
            ],
            "cam": cam2([-2.15, 1.40, 4.55], [-1.82, 0.52, 3.25], 60, [-2.13, 1.37, 4.46], [-1.82, 0.51, 3.25], 57),
        },
    )
    sb.add_shot(
        "34", fit=False, cut=True, set_name="village-party-night", subject={"targets": ["v1", "p1", "p2"], "pad": 1.6}, shot="wide",
        card="POV 3/3: skeleton whips east onto the loud festive party completely ignoring the dog!",
        figs={
            "hero": {"at": [-2.1, 0.0, 4.3], "facing": -85},
            "dog": {"at": "prev", "facing": 0},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 55},
        },
        acts={**party_dance_acts()},
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero"],
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "cam": cam2([6.8, 2.4, 13.4], [6.8, 1.4, 2.4], 66, [6.8, 2.3, 12.6], [6.8, 1.4, 2.4], 64),
        },
    )
    sb.add_shot(
        "35", fit=False, cut=True, set_name="village-tree-night", subject="hero", shot="face_closeup",
        card="resolve: skeleton looks straight at the camera, then turns slowly down to the chained dog & nods",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": [-2.1, 0.0, 4.3], "facing": 35, "look": [-4.2, 1.65, 7.2]},
                    {"f": 20, "at": [-2.1, 0.0, 4.3], "facing": 35, "look": [-4.2, 1.65, 7.2]},
                    {"f": 32, "at": [-2.1, 0.0, 4.3], "facing": face([-2.1, 0.0, 4.3], [-1.8, 0.0, 3.15]), "look": [-1.8, 0.55, 3.15], "ease": "linear"},
                    {"f": "end", "at": [-2.1, 0.0, 4.3], "facing": face([-2.1, 0.0, 4.3], [-1.8, 0.0, 3.15]), "look": [-1.8, 0.55, 3.15]},
                ]
            },
            "dog": {"at": "prev", "facing": face([-1.8, 0.0, 3.15], [-2.1, 0.0, 4.3]), "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"hero": [{"kind": "nod", "f": 34, "n": 1}, {"kind": "expr", "f": 8, "expr": "neutral"}], "dog": [{"kind": "lookUp", "f": 6, "len": 22}]},
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.95, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "cam": cam2([-4.6, 1.85, 7.6], [-2.1, 1.35, 4.3], 46, [-4.35, 1.8, 7.15], [-2.1, 1.2, 4.3], 48),
        },
    )

    # =========================================================================
    # ACT 6 — GOLDEN SUNRISE + EMPTY TRUNK + HEARTWARMING CAVE ENDING (36–40)
    # =========================================================================
    sb.add_shot(
        "36", fit=False, cut=True, set_name="village-dawn-sleep", 
        subject={"targets": ["v1", "v2", "p1", "p2", "golem"], "pad": 1.6},
        shot="establishing",
        card="morning after: bunting & cake remain, everyone flat asleep, golem snoozing beside plaza",
        figs={
            "v1": {"at": DS["party_v1"], "facing": 20},
            "v2": {"at": DS["party_v2"], "facing": -30},
            "p1": {"at": DS["party_p1"], "facing": 45},
            "p2": {"at": DS["party_p2"], "facing": -20},
            "golem": {"at": DS["party_golem"], "facing": 15},
        },
        acts=dawn_sleep_acts(),
        raw={
            "cam": cam2([8.0, 3.8, 19.0], [8.45, 1.25, 2.9], 64, [8.0, 3.5, 18.0], [8.45, 1.15, 2.9], 60),
        },
    )
    sb.add_shot(
        "37", fit=False, cut=True, set_name="village-dawn-sleep", subject={"at": [-4.5, 1.0, 3.15]}, shot="medium",
        card="callback: slow push onto the bare oak trunk — dog and chain nowhere to be seen",
        figs={
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 15},
        },
        acts=dawn_sleep_acts(),
        raw={
            "tags": ["empty_beat", "ignore:v1", "ignore:v2", "ignore:p1", "ignore:p2", "ignore:golem"],
            "tethers": [{"from": [-4.5, 0.9, 3.1], "to": [-4.5, 0.35, 3.5], "yOffset": 0.0, "links": 10, "color": "#8e98aa"}],
            "cam": cam2([-2.8, 1.65, 8.8], [-4.5, 1.05, 3.15], 48, [-3.4, 1.45, 7.0], [-4.5, 0.95, 3.15], 42),
        },
    )
    sb.add_shot(
        "38", fit=False, cut=True, set_name="village-dawn-sleep", subject={"at": [-4.5, 0.9, 3.15]}, shot="closeup",
        card="empty trunk: real empty lead drops off the bare oak trunk onto sunrise grass",
        figs={
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 15},
        },
        acts=dawn_sleep_acts(),
        raw={
            "tags": ["empty_beat", "ignore:v1", "ignore:v2", "ignore:p1", "ignore:p2", "ignore:golem"],
            "items": [{"item": "lead", "from": [-4.5, 0.9, 3.15], "land": [-4.5, 0.08, 3.45], "f": "@gone"}],
            "tethers": [{"from": [-4.5, 0.9, 3.1], "to": [-4.5, 0.35, 3.5], "yOffset": 0.0, "links": 10, "color": "#8e98aa", "glow": [[0, 0.7], ["@gone", 0.0]]}],
            "cam": cam2([-3.4, 1.45, 7.0], [-4.5, 0.95, 3.15], 42, [-3.7, 1.3, 6.2], [-4.5, 0.9, 3.15], 40),
        },
    )
    sb.add_shot(
        "39", fit=False, cut=True, set_name="cave-room-home", subject="dog", shot="medium",
        card="warm cave ending 1/2: inside the matching rocky cave room, the dog eats happily from its wooden bowl on the wool mat with bones scattered around while the standing skeleton smiles beside the table",
        figs={
            "dog": {"at": CH["dog_eat"], "facing": 90, "look": CH["bowl_at"]},
            "hero": {"at": CH["hero_table"], "facing": -28, "look": "dog"},
        },
        acts={
            "dog": [{"kind": "nod", "f": 4, "n": 4}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": 8, "n": 3}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "blockProps": [dog_bowl_prop(CH["bowl_at"])],
            "tags": ["lead:dog"],
            "items": [
                {"item": "bone", "from": [0.80, 0.12, 2.50], "land": [0.80, 0.12, 2.50], "f": 0},
                {"item": "bone", "from": [1.15, 0.12, 2.60], "land": [1.15, 0.12, 2.60], "f": 0},
                {"item": "bone", "from": [1.55, 0.12, 2.38], "land": [1.55, 0.12, 2.38], "f": 0},
                {"item": "bone", "from": [0.98, 0.12, 2.82], "land": [0.98, 0.12, 2.82], "f": 0},
            ],
            "cam": cam2([0.68, 1.16, 6.62], [0.68, 0.62, 1.9], 50, [0.62, 1.14, 6.38], [0.66, 0.60, 1.9], 49),
        },
    )
    sb.add_shot(
        "40", fit=False, cut=True, set_name="cave-room-home", subject="hero", shot="medium",
        card="warm cave ending 2/2: wide two-shot — smiling skeleton stands beside the glowing lantern-and-cake table holding a bone while the dog eats from its bowl at his side",
        figs={
            "dog": {"at": CH["dog_eat"], "facing": 90, "look": CH["bowl_at"]},
            "hero": {"at": CH["hero_table"], "facing": -28, "look": "dog"},
        },
        acts={
            "dog": [{"kind": "nod", "f": 2, "n": 3}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": 6, "n": 3}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "blockProps": [dog_bowl_prop(CH["bowl_at"])],
            "held": {"hero": [{"f": 0, "item": "bone"}]},
            "tags": ["lead:hero"],
            "items": [
                {"item": "bone", "from": [0.80, 0.12, 2.50], "land": [0.80, 0.12, 2.50], "f": 0},
                {"item": "bone", "from": [1.15, 0.12, 2.60], "land": [1.15, 0.12, 2.60], "f": 0},
                {"item": "bone", "from": [1.55, 0.12, 2.38], "land": [1.55, 0.12, 2.38], "f": 0},
                {"item": "bone", "from": [0.98, 0.12, 2.82], "land": [0.98, 0.12, 2.82], "f": 0},
            ],
            "fadeBlack": [[0, 0], ["end", 0.0], ["end+65", 1.0]],
            "cam": cam2([0.42, 1.56, 8.30], [0.15, 0.98, 1.02], 60, [0.38, 1.48, 8.06], [0.15, 0.96, 1.06], 59),
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
