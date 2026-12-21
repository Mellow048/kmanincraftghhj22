#!/usr/bin/env python3
"""
Shot choreography for `in-this-town-skeleton-and-chained-dog` (V3 Full Direction Rework — 40 shots).

Fixes every single viewer-experience issue:
  - [01] Frame 0 INSIDE real organic rocky cavern + waterfall looking NORTH straight out at the GLOWING VILLAGE!
  - [02] Skeleton literally STEPS across the cave mouth lip into open night air -> low-angle tilt WAY UP into
         REAL NightSky: 420 crisp stars + glowing square Minecraft moon!
  - [03] Over-the-shoulder wide reveal looking directly down at the multi-house glowing village & campfire plaza!
  - [04-35] FULL solid stone/wood/leaf privacy wall (x=0..1, z=-3..3, y=0..3) physically hides the secluded
         west oak-grove dog corner from the loud east rainbow party plaza! Zero party sightline to skeleton!
  - [04]/[24] Grounded `duck` stealth squat (feet on y=0, zero sinking, zero yellow glow)
  - [22] Grounded `trip` face-plant right in frame + real Minecraft chest tumbles open spilling bones
  - [25-27] Horror peek past lantern hedge corner + true 1st-person golem POV ("NOTHING" -> overflowing chest)
  - [28-31] Wide pan (golem fully framed), canopy reveal, grounded hop-down, tilted chest pouring 9 bones
  - [32-34] 3-cut 1st-person skeleton POV: iron chain -> hungry dog -> loud party ignoring it
  - [36-38] Golden sunrise sleepers + slumped golem -> bare oak trunk drops coiled lead ("GONE")
  - [39-40] Matching organic rocky cave room callback: dog eats from bowl -> pan LEFT to smiling skeleton
            sitting warmly lit right beside the glowing lantern-and-cake oak table!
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


def cam2(p0, l0, fov0, p1, l1, fov1):
    return [
        {"f": 0, "pos": list(p0), "look": list(l0), "fov": fov0, "ease": "inOut"},
        {"f": "end", "pos": list(p1), "look": list(l1), "fov": fov1, "ease": "inOut"},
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
            {"size": [0.76, 0.10, 0.76], "color": "#7a542d", "off": [0, 0.0, 0]},
            {"size": [0.76, 0.16, 0.10], "color": "#966939", "off": [0, 0.10, 0.33]},
            {"size": [0.76, 0.16, 0.10], "color": "#966939", "off": [0, 0.10, -0.33]},
            {"size": [0.10, 0.16, 0.56], "color": "#966939", "off": [0.33, 0.10, 0]},
            {"size": [0.10, 0.16, 0.56], "color": "#966939", "off": [-0.33, 0.10, 0]},
            {"size": [0.56, 0.10, 0.56], "color": "#c9a574", "off": [0, 0.10, 0]},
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

    # =========================================================================
    # ACT 1 — REAL ROCKY CAVE MOUTH, STARS & GLOWING VILLAGE HOOK (01–03)
    # =========================================================================
    # [01] Front wide shot of dark cave mouth (ZERO houses!) -> cut at @until to inside-cave glowing village reveal!
    sb.add_shot(
        "01", set_name="cave-mouth-night", subject={"targets": ["hero"], "at": CM["distant_lights"]}, shot="wide",
        card="hook: 00:00 front wide shot of dark cave mouth (no houses), cut at @until to inside-cave glowing village reveal",
        figs={"hero": walk_path([CM["hero_deep"], CM["hero_lip"]], speed=0.085, facing=180)},
        acts={"hero": [{"kind": "nod", "f": 14, "n": 1}]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["allow_rear_hook"],
            "cam": [
                {"f": 0, "pos": [0.0, 2.3, -9.4], "look": [0.0, 1.75, 0.8], "fov": 60, "ease": "inOut"},
                {"f": "@until-1", "pos": [0.0, 2.1, -8.2], "look": [0.0, 1.75, 0.6], "fov": 56, "ease": "inOut"},
                {"f": "@until", "pos": [0.6, 2.2, 7.6], "look": [0.0, 1.3, -12.0], "fov": 62, "ease": "inOut", "cut": True},
                {"f": "end", "pos": [0.5, 2.0, 5.4], "look": [0.0, 1.35, -13.0], "fov": 58, "ease": "inOut"},
            ],
        },
    )
    # [02] Literally STEPS OUT past the rocky overhang -> camera tilts WAY UP into 420 STARS + SQUARE MOON!
    sb.add_shot(
        "02", set_name="cave-mouth-night", subject="hero", shot="low_angle",
        card="stars: skeleton steps out of cave threshold into cool night air and gazes up at 420 stars + moon",
        figs={"hero": walk_path([[0.0, 0.0, 0.6], CM["hero_out"]], speed=0.085, facing=180)},
        acts={"hero": [{"kind": "lookUp", "f": 10, "len": 32}, {"kind": "armsUp", "f": 14, "len": 22}]},
        raw={
            "sky": NIGHT_SKY,
            "cam": cam2([-0.6, 1.15, 3.2], [-0.15, 1.35, -3.0], 68, [-0.6, 0.95, 0.2], [-0.15, 2.8, -10.5], 72),
        },
    )
    # [03] Over-the-shoulder wide reveal looking straight down at the glowing multi-house village!
    sb.add_shot(
        "03", set_name="cave-mouth-night", subject={"at": CM["distant_lights"]}, shot="wide",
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
        "04", set_name="village-tree-night", cut=True, subject="hero", shot="follow_rear",
        card="stealth: skeleton creeps west and ducks low behind oak trunk in secluded grove behind village wall",
        figs={
            "hero": walk_path([VP["hero_enter"], VP["tree_hide"]], speed=0.11, facing=-65),
            "dog": {"at": VP["dog_spot"], "facing": 40},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "crouchRun", "f": 0, "len": 46, "crouch": 0.9}, {"kind": "duck", "f": 46, "len": 999}],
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
        "05", set_name="village-party-night", subject={"targets": ["v1", "v2", "p1", "p2", "golem"], "pad": 1.6},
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
        "06", set_name="village-tree-night", cut=True, subject="dog", shot="closeup",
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
        "07", set_name="village-tree-night", cut=True, subject="two:hero,dog", shot="two_shot",
        card="impact: dog tackles skeleton flat onto his back on dirt beside the privacy wall",
        figs={
            "hero": {"at": VP["hero_pinned"], "facing": 35, "look": "dog"},
            "dog": {"at": [-2.85, 0.0, 3.25], "facing": face([-2.85, 0.0, 3.25], VP["hero_pinned"]), "look": "hero"},
            **party_cast_figs(),
        },
        acts={
            "hero": [
                {"kind": "throw", "f": 6, "len": 14, "height": 0.45, "from": [-2.25, 0.0, 3.75], "to": VP["hero_pinned"]},
                {"kind": "expr", "f": 6, "expr": "shock"},
            ],
            "dog": [{"kind": "bounce", "f": 4, "len": 26}],
            **party_dance_acts(),
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "shake": [{"f": 18, "amp": 0.16, "len": 8}],
            "cam": cam2([-1.8, 2.2, 10.4], [-2.5, 0.9, 3.5], 56, [-1.6, 1.85, 9.0], [-2.4, 0.72, 3.5], 52),
        },
    )
    sb.add_shot(
        "08", set_name="village-tree-night", subject="hero", shot="medium",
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
        "09", set_name="village-tree-night", cut=True, subject="dog", shot="closeup",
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
                {"f": 0, "pos": [-1.65, 0.52, 3.72], "look": [-2.75, 0.78, 3.25], "fov": 60, "ease": "inOut"},
                {"f": "@sniffing", "pos": [-1.72, 0.50, 3.68], "look": [-2.72, 0.74, 3.28], "fov": 54, "ease": "inOut"},
                {"f": "end", "pos": [-1.75, 0.48, 3.65], "look": [-2.68, 0.72, 3.30], "fov": 50, "ease": "inOut"},
            ],
        },
    )
    sb.add_shot(
        "10", set_name="village-party-night", subject={"targets": ["dog"], "pad": 1.8}, shot="three_quarter",
        card="clue: continuous iron chain tether clearly links dog to the oak trunk",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 65, "look": [-4.5, 0.9, 2.5]}, "dog": {"at": "prev", "facing": -55}, **party_cast_figs()},
        acts={"hero": [{"kind": "point", "f": 6, "len": 24, "target": [-4.5, 0.9, 2.5]}], "dog": [{"kind": "headDrop", "f": 0, "len": 30}], **party_dance_acts()},
        raw={"sky": VILLAGE_SKY, "tethers": leash(), "cam": cam2([-2.4, 1.6, 8.2], [-3.5, 0.85, 2.8], 50, [-3.2, 1.45, 7.2], [-3.6, 0.8, 2.7], 46)},
    )
    sb.add_shot(
        "11", set_name="village-tree-night", subject="two:hero,dog", shot="medium",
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
    # [12] Dog literally hops in a full 360-degree circle around the bone (starts smoothly at prev [-2.85, 0, 3.25]!)
    _cx, _cz, _cr = -2.45, 3.25, 0.72
    _dog_circle_keys = [
        {"f": 0, "at": [-2.85, 0.0, 3.25], "facing": 90, "ease": "linear"},
    ]
    for _step in range(1, 13):
        _ang = math.pi + (_step / 12.0) * 2.0 * math.pi
        _px = round(_cx + _cr * math.cos(_ang), 3)
        _pz = round(_cz + _cr * math.sin(_ang), 3)
        _py = 0.42 if (_step % 2 == 1) else 0.0
        _next_ang = math.pi + ((_step + 1) / 12.0) * 2.0 * math.pi
        _nx = _cx + _cr * math.cos(_next_ang)
        _nz = _cz + _cr * math.sin(_next_ang)
        _dog_circle_keys.append({
            "f": "end" if _step == 12 else _step * 5,
            "at": [-2.85, 0.0, 3.25] if _step == 12 else [_px, _py, _pz],
            "facing": face([_px, 0.0, _pz], [_nx, 0.0, _nz]),
            "ease": "linear",
        })
    sb.add_shot(
        "12", set_name="village-tree-night", subject="dog", shot="three_quarter",
        card="joy: dog physically hops in a full 360-degree circle around the bone on the grass",
        figs={
            "hero": {"at": "prev", "facing": 60, "look": "dog"},
            "dog": {"keys": _dog_circle_keys},
            **party_cast_figs(),
        },
        acts={"dog": [{"kind": "nod", "f": 4, "n": 4}], "hero": [{"kind": "nod", "f": 10, "n": 2}], **party_dance_acts()},
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["airborne:dog@0-60"],
            "items": [{"item": "bone", "from": [_cx, 0.12, _cz], "land": [_cx, 0.12, _cz], "f": 0}],
            "bursts": [{"f": 6, "at": [-2.4, 0.95, 3.3], "colors": ["#ffd84d", "#ff8fa3", "#ffffff"], "n": 10, "speed": 1.6}],
            "cam": cam2([-1.6, 2.35, 9.0], [-2.55, 0.65, 3.25], 54, [-2.1, 2.15, 8.2], [-2.55, 0.65, 3.25], 50),
        },
    )
    sb.add_shot(
        "13", set_name="village-tree-night", subject="hero", shot="face_closeup",
        card="warmth: skeleton nods softly watching the happy dog",
        figs={"hero": {"at": "prev", "facing": 35, "look": "dog"}, "dog": {"at": "prev", "facing": -40}, **party_cast_figs()},
        acts={"hero": [{"kind": "patChest", "f": 6, "len": 24}, {"kind": "expr", "f": 6, "expr": "happy"}], "dog": [{"kind": "bounce", "f": 4, "len": 26}], **party_dance_acts()},
        raw={"sky": VILLAGE_SKY, "tethers": leash(), "cam": cam2([-0.4, 1.85, 7.0], [-1.8, 1.45, 3.6], 44, [-0.7, 1.75, 6.3], [-1.8, 1.45, 3.6], 40)},
    )
    sb.add_shot(
        "14", set_name="village-tree-night", subject="hero", shot="medium",
        card="spark: idea glint pops beside skeleton's skull",
        figs={"hero": {"at": "prev", "facing": 10}, "dog": {"at": "prev", "facing": -35}, **party_cast_figs()},
        acts={"hero": [{"kind": "idea", "f": 6, "len": 22}, {"kind": "expr", "f": 6, "expr": "excited"}], "dog": [{"kind": "nod", "f": 6, "n": 2}], **party_dance_acts()},
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "glints": [{"actor": "hero", "f": 6}],
            "worldMarks": [{"at": [-1.8, 2.35, 3.6], "text": "!", "color": "#ffd84d", "scale": 1.15, "from": 6}],
            "cam": cam2([-0.5, 1.9, 7.6], [-1.8, 1.35, 3.6], 48, [-0.8, 1.8, 6.8], [-1.8, 1.35, 3.6], 44),
        },
    )
    sb.add_shot(
        "15", set_name="village-tree-night", subject="hero", shot="wide",
        card="action: skeleton grabs bow and runs west back toward his cave",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": VP["hero_pinned"], "facing": -33},
                    {"f": 10, "at": VP["hero_pinned"], "facing": -33},
                    {"f": 16, "at": [-2.8, 0.0, 3.7], "facing": 88, "gait": "run"},
                    {"f": "end", "at": [-10.5, 0.0, 4.2], "facing": 90, "gait": "run"},
                ]
            },
            "dog": {"at": "prev", "facing": 65},
            **party_cast_figs(),
        },
        acts={"dog": [{"kind": "bounce", "f": 6, "len": 24}], **party_dance_acts()},
        props=[{"id": "hero-bow", "item": "bow", "heldBy": "hero"}],
        actions=[{"do": "pickup", "who": "hero", "item": "bow", "f": 4, "from": [-1.25, 0.15, 4.45]}],
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "cam": cam2([-6.0, 3.1, 20.6], [-6.0, 1.25, 3.9], 68, [-6.6, 2.9, 19.8], [-6.6, 1.25, 3.9], 66),
        },
    )

    # =========================================================================
    # ACT 3 — SKELETON'S ORGANIC ROCKY CAVE ROOM: REAL MINECRAFT CHEST! (16–18)
    # =========================================================================
    sb.add_shot(
        "16", set_name="cave-room", cut=True, subject="hero", shot="three_quarter",
        card="cave chest: skeleton reaches down and swings real chest lid wide open",
        figs={"hero": {"at": CR["hero_at"], "facing": -145, "look": CR["chest_at"]}},
        acts={"hero": [{"kind": "reach", "f": "@open", "len": 16, "target": [0.5, 0.6, -0.5]}]},
        raw={
            "chests": [real_chest([0, 0, -1], facing="south", open_k=[[0, 0], ["@open", 0.92]])],
            "cam": cam2([2.4, 2.2, 5.6], [-0.5, 1.0, -0.3], 56, [2.0, 2.0, 5.0], [-0.7, 1.0, -0.2], 54),
        },
    )
    sb.add_shot(
        "17", set_name="cave-room", subject={"at": [0.5, 0.85, -0.5]}, shot="high_angle",
        card="payoff plant: bones glint brightly inside the open real wooden chest",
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
            "cam": cam2([1.6, 2.3, 5.4], [-0.8, 1.0, -0.3], 60, [1.4, 2.15, 5.1], [-0.85, 0.95, -0.3], 58),
        },
    )
    _h18_a, _h18_b = CR["hero_at"], [0.6, 0.0, 2.2]
    _h18_yaw = face(_h18_a, _h18_b)
    _h18_len = math.hypot(_h18_b[0] - _h18_a[0], _h18_b[2] - _h18_a[2])
    _h18_ux, _h18_uz = (_h18_b[0] - _h18_a[0]) / _h18_len, (_h18_b[2] - _h18_a[2]) / _h18_len
    _c18_off = 0.50
    _c18_a = [round(_h18_a[0] + _c18_off * _h18_ux, 3), 0.72, round(_h18_a[2] + _c18_off * _h18_uz, 3)]
    _c18_b = [round(_h18_b[0] + _c18_off * _h18_ux, 3), 0.72, round(_h18_b[2] + _c18_off * _h18_uz, 3)]
    sb.add_shot(
        "18", set_name="cave-room", subject="hero", shot="medium",
        card="carry: skeleton walks hugging the EXACT SAME real wooden chest snugly between both arms (pixel-locked)",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": _h18_a, "facing": _h18_yaw, "gait": "walk", "ease": "inOut"},
                    {"f": "end", "at": _h18_b, "facing": _h18_yaw, "gait": "walk", "ease": "inOut"},
                ]
            }
        },
        acts={"hero": [{"kind": "lift", "f": 0, "len": 999}]},
        raw={
            "chests": [
                real_chest(
                    [0, 0, -1], facing="south", open_k=0.0, scale=0.68,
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
    # [19] Heroic low-angle silhouette past dancing villagers -> looming golem turns ENTIRE heavy torso toward wall!
    sb.add_shot(
        "19", set_name="village-party-night", cut=True, subject="golem", shot="low_angle",
        card="threat: heroic low angle past partygoers as towering golem braces & turns whole heavy torso toward wall",
        figs={
            "hero": {"at": [-10.5, 0.0, 4.6], "facing": -75},
            "dog": {"at": VP["dog_spot"], "facing": -40},
            "v1": {"at": VP["party_v1"], "facing": -45},
            "v2": {"at": VP["party_v2"], "facing": 40},
            "p1": {"at": VP["party_p1"], "facing": -20},
            "p2": {"at": VP["party_p2"], "facing": 25},
            "golem": {
                "keys": [
                    {"f": 0, "at": VP["party_golem"], "facing": 55, "look": "p1"},
                    {"f": 20, "at": VP["party_golem"], "facing": 55, "look": "p1"},
                    {"f": 38, "at": [10.8, 0.0, 3.6], "facing": 100, "look": "dog", "gait": "walk", "ease": "inOut"},
                    {"f": "end", "at": [10.8, 0.0, 3.6], "facing": 100, "look": "dog"},
                ]
            },
        },
        acts={
            "golem": [{"kind": "armsCrossed", "f": 4, "len": 22}, {"kind": "doubleTake", "f": 22, "len": 24}],
            "dog": [{"kind": "bounce", "f": 0, "len": 30}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "wave", "f": 2, "len": 34}], "p2": [{"kind": "armsUp", "f": 0, "len": 34}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "bursts": party_confetti(),
            "items": [{"item": "bone", "from": [-2.45, 0.12, 3.25], "land": [-2.45, 0.12, 3.25], "f": 0}],
            "cam": cam2([6.8, 1.45, 8.8], [10.8, 1.95, 3.4], 54, [7.6, 1.35, 7.6], [10.8, 1.9, 3.5], 46),
        },
    )
    # [20] Over-the-golem's-shoulder perspective peeking down onto the chained dog chewing the bone!
    sb.add_shot(
        "20", set_name="village-tree-night", cut=True, subject="dog", shot="over_shoulder",
        card="suspicion: over-golem's-shoulder menacing reveal gazing at dog chewing bone in secluded grove",
        figs={
            "hero": {"at": "prev", "facing": -75},
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": [1.8, 0.0, 4.4], "facing": 122, "look": "dog"},
        },
        acts={
            "dog": [{"kind": "nod", "f": 2, "n": 3}, {"kind": "bounce", "f": 0, "len": 30}],
            "golem": [{"kind": "headDrop", "f": 4, "len": 26}, {"kind": "armsUp", "f": 0, "len": 6}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "items": [{"item": "bone", "from": [-2.45, 0.12, 3.25], "land": [-2.45, 0.12, 3.25], "f": 0}],
            "cam": cam2([2.9, 2.35, 5.2], [-2.75, 0.72, 3.0], 50, [2.5, 2.25, 4.9], [-2.8, 0.72, 3.0], 46),
        },
    )
    # [21] Dynamic side-tracking truck with booming heavy golem strides + villagers parting + locked chest carry!
    _h21_a, _h21_b = [-10.5, 0.0, 4.6], [-6.0, 0.0, 4.8]
    _h21_yaw = face(_h21_a, _h21_b)
    sb.add_shot(
        "21", set_name="village-party-night", cut=True, subject="golem", shot="wide",
        card="patrol: dynamic tracking truck as golem storms past cheering crowd w/ heavy stomping footstep shakes",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": _h21_a, "facing": _h21_yaw, "gait": "walk", "ease": "inOut"},
                    {"f": "end", "at": _h21_b, "facing": _h21_yaw, "gait": "walk", "ease": "inOut"},
                ]
            },
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {
                "keys": [
                    {"f": 0, "at": [10.6, 0.0, 4.8], "facing": 90, "gait": "walk", "ease": "linear"},
                    {"f": "end", "at": [5.8, 0.0, 5.0], "facing": 90, "gait": "walk", "ease": "linear"},
                ]
            },
        },
        acts={
            "hero": [{"kind": "lift", "f": 0, "len": 999}],
            "golem": [{"kind": "stomp", "f": 6, "len": 16}, {"kind": "stomp", "f": 28, "len": 16}, {"kind": "stomp", "f": 50, "len": 16}],
            "v1": [{"kind": "bounce", "f": 0, "len": 40}], "v2": [{"kind": "wave", "f": 4, "len": 36}],
            "p1": [{"kind": "bounce", "f": 2, "len": 40}], "p2": [{"kind": "armsUp", "f": 0, "len": 36}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "bursts": party_confetti(),
            "shake": [{"f": 12, "amp": 0.12, "len": 5}, {"f": 34, "amp": 0.12, "len": 5}, {"f": 56, "amp": 0.12, "len": 5}],
            "chests": [
                real_chest(
                    [-2, 0, 4], facing="east", open_k=0.0, scale=0.68,
                    pos=[[0, [-10.0, 0.72, 4.62]], ["end", [-5.5, 0.72, 4.82]]],
                ),
            ],
            "cam": cam2([10.4, 2.0, 11.4], [10.2, 1.45, 4.6], 58, [5.6, 1.9, 10.6], [5.8, 1.45, 4.8], 56),
        },
    )
    # [22] FULL SKELETON 1ST-PERSON POV: running with chest -> TRIPPING -> plunging to grass -> STAYING IN POV!
    sb.add_shot(
        "22", set_name="village-tree-night", cut=True, subject="hero", shot="closeup",
        card="trip POV: skeleton runs w/ chest bobbing ahead -> trips sharply to dirt -> chest flies open spilling bones (stays in POV!)",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": [-6.0, 0.0, 4.8], "facing": -90, "gait": "run", "ease": "linear"},
                    {"f": "@tripped", "at": [-3.4, 0.0, 4.8], "facing": -90, "gait": "run", "ease": "linear"},
                    {"f": "@dropped", "at": [-2.95, 0.0, 4.8], "facing": -90},
                    {"f": "end", "at": [-2.95, 0.0, 4.8], "facing": -90},
                ]
            },
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": [5.8, 0.0, 5.0], "facing": 90},
        },
        acts={
            "dog": [{"kind": "bounce", "f": "@dropped", "len": 20}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero"],
            "shake": [{"f": "@tripped", "amp": 0.24, "len": 10}, {"f": "@dropped", "amp": 0.28, "len": 10}],
            "chests": [
                real_chest(
                    [-2, 0, 4], facing="east", scale=0.72,
                    open_k=[[0, 0.0], ["@dropped", 0.15], ["@dropped+8", 0.85]],
                    pos=[
                        [0, [-5.15, 0.72, 4.8]],
                        ["@tripped", [-2.55, 0.76, 4.8]],
                        ["@dropped", [-1.75, 0.30, 4.72]],
                        ["@dropped+8", [-1.5, 0.0, 4.7]],
                    ],
                    rot=[
                        [0, [0, 0, 0]],
                        ["@tripped", [20, 0, -16]],
                        ["@dropped", [48, 0, -12]],
                        ["@dropped+8", [0, 0, 0]],
                    ],
                ),
            ],
            "items": [
                {"item": "bone", "from": [-1.8, 0.62, 4.7], "land": [-1.75, 0.10, 5.25], "f": "@dropped", "toss": 1},
                {"item": "bone", "from": [-1.7, 0.68, 4.65], "land": [-1.25, 0.10, 5.05], "f": "@dropped", "toss": 1},
                {"item": "bone", "from": [-1.6, 0.64, 4.7], "land": [-1.5, 0.56, 4.7], "f": "@dropped", "toss": 1},
                {"item": "bone", "from": [-1.65, 0.60, 4.75], "land": [-1.95, 0.10, 4.42], "f": "@dropped", "toss": 1},
            ],
            "bursts": [{"f": "@dropped", "at": [-1.8, 0.25, 4.8], "colors": ["#a0805a", "#d0c4a4", "#6e563a"], "n": 16, "speed": 2.2}],
            "cam": [
                {"f": 0, "pos": [-5.95, 1.56, 4.8], "look": [-3.0, 1.05, 4.8], "fov": 64, "ease": "linear"},
                {"f": 10, "pos": [-5.0, 1.66, 4.8], "look": [-2.2, 1.08, 4.8], "fov": 64, "ease": "linear"},
                {"f": 20, "pos": [-4.1, 1.50, 4.8], "look": [-1.6, 1.02, 4.8], "fov": 64, "ease": "linear"},
                {"f": "@tripped", "pos": [-3.35, 1.58, 4.8], "look": [-1.2, 0.85, 4.8], "fov": 66, "ease": "inOut"},
                {"f": "@tripped+7", "pos": [-3.05, 0.92, 4.78], "look": [-1.35, 0.15, 4.74], "fov": 68, "ease": "inOut"},
                {"f": "@dropped", "pos": [-2.9, 0.36, 4.76], "look": [-1.45, 0.35, 4.72], "fov": 66, "ease": "inOut"},
                {"f": "@dropped+6", "pos": [-2.92, 0.44, 4.77], "look": [-1.45, 0.38, 4.72], "fov": 65, "ease": "inOut"},
                {"f": "end", "pos": [-2.95, 0.36, 4.78], "look": [-1.45, 0.42, 4.72], "fov": 62, "ease": "inOut"},
            ],
        },
    )
    # [23] Cut to skeleton LYING FLAT beside spilled chest -> snap crash-zoom onto golem slamming foot down in alarm!
    sb.add_shot(
        "23", set_name="village-party-night", cut=True, subject="golem", shot="medium",
        card="reaction: skeleton lying flat beside spilled chest -> crash-zoom whip onto golem stomping around toward sound",
        figs={
            "hero": {"at": [-2.95, 0.0, 4.8], "facing": -90},
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 92, "look": VP["chest_drop"]},
        },
        acts={
            "hero": [{"kind": "throw", "f": -20, "len": 1, "height": 0.0, "from": [-3.1, 0.0, 4.8], "to": [-2.95, 0.0, 4.8]}],
            "golem": [
                {"kind": "stomp", "f": 20, "len": 14},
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
            "worldMarks": [{"at": [5.8, 3.1, 5.0], "text": "?", "color": "#ff6655", "scale": 1.35, "from": 20}],
            "cam": [
                {"f": 0, "pos": [-2.1, 1.55, 8.6], "look": [-2.3, 0.55, 4.75], "fov": 52, "ease": "inOut"},
                {"f": 17, "pos": [-2.0, 1.45, 8.2], "look": [-2.3, 0.52, 4.75], "fov": 50, "ease": "inOut"},
                {"f": 18, "pos": [2.6, 1.55, 9.2], "look": [5.8, 1.85, 5.0], "fov": 56, "ease": "inOut", "cut": True},
                {"f": "end", "pos": [3.5, 1.45, 7.6], "look": [5.8, 1.85, 5.0], "fov": 44, "ease": "inOut"},
            ],
        },
    )
    # [24] REAL crouchRun stealth-walk behind oak trunk (zero sliding!), then duck once stopped!
    sb.add_shot(
        "24", set_name="village-tree-night", subject="hero", shot="follow_rear",
        card="hide: skeleton crouch-walks (real bent-knee crouchRun, zero sliding!) behind oak trunk then ducks low",
        figs={
            "hero": run_path(["prev", [-7.2, 0.0, 4.0], [-7.2, 0.0, 0.9], VP["tree_hide"]], speed=0.20, facing=0),
            "dog": {"at": "prev", "facing": 40},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", VP["golem_patrol_l"]], speed=0.14, facing=90),
        },
        acts={
            "hero": [{"kind": "crouchRun", "f": 0, "len": 42, "crouch": 0.95}, {"kind": "duck", "f": 42, "len": 999}],
            "dog": [{"kind": "nod", "f": 4, "n": 1}],
            "v1": [{"kind": "bounce", "f": 0, "len": 34}], "v2": [{"kind": "bounce", "f": 4, "len": 34}],
            "p1": [{"kind": "nod", "f": 2, "n": 2}], "p2": [{"kind": "nod", "f": 6, "n": 2}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.85, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "cam": cam2([-14.5, 2.4, 2.0], [-6.2, 1.15, 2.0], 62, [-11.8, 2.1, -0.4], [-5.3, 1.0, 0.6], 58),
        },
    )
    # [25] 00:57 "Heavy footsteps stopped. The golem peeked behind the tree." -> TRUE GOLEM 1ST-PERSON POV!
    sb.add_shot(
        "25", set_name="village-tree-night", cut=True, subject={"at": [-4.5, 1.2, 2.2]}, shot="medium",
        sub_shots=[
            {"shot": "medium", "subject": {"at": [-4.5, 1.2, 2.2]}, "start": 0, "end": "@peeked"},
            {"shot": "medium", "subject": {"at": [-5.4, 1.0, 0.25]}, "start": "@peeked", "end": "end"},
        ],
        card="golem POV footsteps & peek: heavy stomping POV bob rounding wall corner -> abrupt stop -> slow menacing lean past oak trunk!",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path([[-1.6, 0.0, 3.8], [-2.8, 0.0, 1.5], [-3.3, 0.0, 0.9]], speed=0.09, facing=115, look=VP["tree_hide"]),
        },
        acts={
            "golem": [{"kind": "headShake", "f": "@peeked+10", "len": 22}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 30}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "golem", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "ignore:golem", "ignore:hero"],
            "shake": [{"f": 10, "amp": 0.14, "len": 6}, {"f": 28, "amp": 0.14, "len": 6}, {"f": "@stopped", "amp": 0.18, "len": 5}],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.85, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "cam": [
                {"f": 0, "pos": [-1.8, 2.35, 3.6], "look": [-4.4, 1.35, 2.2], "fov": 62, "ease": "linear"},
                {"f": 10, "pos": [-2.15, 2.18, 2.95], "look": [-4.5, 1.32, 2.0], "fov": 62, "ease": "linear"},
                {"f": 20, "pos": [-2.55, 2.38, 2.25], "look": [-4.6, 1.28, 1.7], "fov": 60, "ease": "linear"},
                {"f": "@stopped", "pos": [-2.95, 2.28, 1.55], "look": [-4.75, 1.18, 1.35], "fov": 58, "ease": "inOut"},
                {"f": "@peeked", "pos": [-3.05, 2.28, 1.42], "look": [-4.95, 1.12, 1.0], "fov": 56, "ease": "inOut"},
                {"f": "end", "pos": [-3.4, 2.3, 0.72], "look": [-5.4, 1.0, 0.25], "fov": 60, "ease": "inOut"},
            ],
        },
    )
    sb.add_shot(
        "26", set_name="village-tree-night", cut=True, subject={"at": [-5.2, 0.9, 0.4]}, shot="medium",
        card="golem POV silence hold: golem's own eyes sweep around the trunk onto completely empty grass",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": [-3.5, 0.0, 0.9], "facing": 120, "look": VP["tree_hide"]},
        },
        acts={"golem": [{"kind": "headShake", "f": 4, "len": 20}]},
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "golem", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "empty_beat", "ignore:golem", "ignore:hero"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.85, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "cam": cam2([-3.4, 2.3, 0.7], [-5.5, 1.0, 0.2], 62, [-3.7, 2.2, 0.6], [-5.3, 0.85, 0.3], 58),
        },
    )
    sb.add_shot(
        "27", set_name="village-tree-night", cut=True, subject={"at": [-1.5, 0.55, 4.7]}, shot="high_angle",
        card="golem POV misdirect: open real wooden chest overflowing with bones sits on grass",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": [-3.3, 0.0, 1.3], "facing": -35, "look": [-1.5, 0.4, 4.7]},
        },
        acts={"golem": [{"kind": "nod", "f": 10, "n": 1}]},
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "golem", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "ignore:hero", "ignore:golem", "ignore:dog"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.92, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "items": [
                {"item": "bone", "from": [-1.72, 0.56, 4.68], "land": [-1.72, 0.56, 4.68], "f": 0},
                {"item": "bone", "from": [-1.52, 0.64, 4.62], "land": [-1.52, 0.64, 4.62], "f": 0},
                {"item": "bone", "from": [-1.32, 0.60, 4.70], "land": [-1.32, 0.60, 4.70], "f": 0},
                {"item": "bone", "from": [-1.62, 0.72, 4.58], "land": [-1.62, 0.72, 4.58], "f": 0},
                {"item": "bone", "from": [-1.42, 0.74, 4.66], "land": [-1.42, 0.74, 4.66], "f": 0},
                {"item": "bone", "from": [-1.92, 0.12, 5.2], "land": [-1.92, 0.12, 5.2], "f": 0},
                {"item": "bone", "from": [-1.45, 0.12, 5.3], "land": [-1.45, 0.12, 5.3], "f": 0},
                {"item": "bone", "from": [-1.18, 0.12, 5.0], "land": [-1.18, 0.12, 5.0], "f": 0},
            ],
            "cam": cam2([-3.1, 2.1, 1.8], [-1.4, 0.55, 4.7], 50, [-2.8, 1.95, 2.1], [-1.4, 0.48, 4.7], 48),
        },
    )
    sb.add_shot(
        "28", set_name="village-party-night", cut=True, subject="golem", shot="wide",
        card="relief: golem shrugs and walks happily around front corner back to east party",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", [-3.2, 0.0, 6.0], [1.4, 0.0, 6.0], [6.4, 0.0, 5.6], [10.4, 0.0, 4.4], VP["party_golem"]], speed=0.14, facing=-90),
        },
        acts={
            "golem": [{"kind": "shrug", "f": 2, "len": 20}, {"kind": "bounce", "f": 22, "len": 46}, {"kind": "wave", "f": 28, "len": 28}],
            "v1": [{"kind": "bounce", "f": 0, "len": 40}], "v2": [{"kind": "bounce", "f": 4, "len": 40}],
            "p1": [{"kind": "wave", "f": 2, "len": 38}], "p2": [{"kind": "armsUp", "f": 0, "len": 38}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "tags": ["airborne:hero@0-999"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.92, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "cam": cam2([-3.6, 3.3, 21.8], [-3.2, 1.6, 3.2], 72, [6.8, 3.3, 21.8], [6.8, 1.6, 3.2], 72),
        },
    )

    # =========================================================================
    # ACT 5 — TREE REVEAL, HOP DOWN, POUR PILE, 3-CUT POV (29–35)
    # =========================================================================
    sb.add_shot(
        "29", set_name="village-tree-night", subject="hero", shot="low_angle",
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
        "30", set_name="village-tree-night", subject="two:hero,dog", shot="three_quarter",
        card="hop down: skeleton physically leaps down ballistic arc from y=5.0 oak canopy to y=0.0!",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": VP["tree_perch"], "facing": -30},
                    {"f": 6, "at": [-4.2, 5.55, 3.6], "facing": -30},
                    {"f": 12, "at": [-3.7, 5.1, 5.3], "facing": -32},
                    {"f": 18, "at": [-3.2, 2.6, 5.4], "facing": -35},
                    {"f": 24, "at": VP["tree_front"], "facing": face(VP["tree_front"], VP["dog_spot"]), "look": "dog"},
                    {"f": "end", "at": VP["tree_front"], "facing": face(VP["tree_front"], VP["dog_spot"]), "look": "dog"},
                ]
            },
            "dog": {"at": "prev", "facing": 40, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "armsUp", "f": 4, "len": 16}, {"kind": "duck", "f": 23, "len": 8}, {"kind": "reach", "f": "@tossed", "len": 18, "target": VP["dog_spot"]}],
            "dog": [{"kind": "bounce", "f": "@tossed", "len": 22}],
            "v1": [{"kind": "bounce", "f": 0, "len": 30}], "v2": [{"kind": "bounce", "f": 4, "len": 30}],
            "p1": [{"kind": "nod", "f": 2, "n": 2}], "p2": [{"kind": "nod", "f": 6, "n": 2}],
        },
        props=[{"id": "bone-two", "item": "bone", "heldBy": "hero"}],
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "tags": ["airborne:hero@0-24"],
            "held": {"hero": [{"f": 0, "item": None}, {"f": 28, "item": "bone-two"}, {"f": "@tossed", "item": None}]},
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.92, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "items": [{"item": "bone", "from": [-3.0, 1.0, 4.0], "land": [-2.8, 0.12, 3.1], "f": "@tossed", "toss": 1}],
            "bursts": [{"f": 24, "at": [-3.2, 0.15, 4.2], "colors": ["#a0805a", "#d0c4a4"], "n": 10, "speed": 1.6}],
            "cam": cam2([-1.2, 3.3, 14.6], [-3.5, 2.9, 3.2], 62, [-1.2, 2.0, 10.0], [-3.0, 1.0, 3.6], 54),
        },
    )
    sb.add_shot(
        "31", set_name="village-tree-night", cut=True, subject="two:hero,dog", shot="over_shoulder",
        card="pour pile: skeleton lifts & tilts the REAL chest 82° pouring 9 bones onto the grass!",
        figs={
            "hero": {"at": [-2.1, 0.0, 4.3], "facing": face([-2.1, 0.0, 4.3], VP["dog_spot"]), "look": "dog"},
            "dog": {"at": "prev", "facing": -35, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "reach", "f": 4, "len": 30, "target": VP["dog_spot"]}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "dog": [{"kind": "bounce", "f": 0, "len": 44}, {"kind": "nod", "f": 6, "n": 4}],
        },
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "chests": [
                real_chest(
                    [-2, 0, 4], facing="west", scale=0.88,
                    open_k=[[0, 0.9], [6, 1.0], ["end", 0.95]],
                    pos=[[0, [-1.5, 0.0, 4.7]], [8, [-1.7, 0.95, 3.9]], [30, [-1.7, 0.95, 3.9]], ["end", [-1.5, 0.0, 4.7]]],
                    rot=[[0, [0, 0, 0]], [10, [82, 0, 0]], [28, [82, 0, 0]], ["end", [0, 0, 0]]],
                ),
            ],
            "items": [
                {"item": "bone", "from": [-2.05, 1.05, 3.7], "land": [-2.85, 0.10, 3.15], "f": 8, "toss": 1},
                {"item": "bone", "from": [-2.00, 1.10, 3.65], "land": [-2.65, 0.12, 2.95], "f": 11, "toss": 1},
                {"item": "bone", "from": [-2.05, 1.08, 3.75], "land": [-3.10, 0.10, 3.05], "f": 14, "toss": 1},
                {"item": "bone", "from": [-2.02, 1.05, 3.7], "land": [-2.55, 0.12, 3.30], "f": 17, "toss": 1},
                {"item": "bone", "from": [-2.06, 1.12, 3.68], "land": [-2.95, 0.18, 3.10], "f": 20, "toss": 1},
                {"item": "bone", "from": [-2.04, 1.06, 3.72], "land": [-2.70, 0.22, 3.20], "f": 23, "toss": 1},
                {"item": "bone", "from": [-2.05, 1.10, 3.70], "land": [-3.25, 0.10, 3.25], "f": 26, "toss": 1},
                {"item": "bone", "from": [-2.02, 1.08, 3.68], "land": [-2.45, 0.10, 2.85], "f": 29, "toss": 1},
                {"item": "bone", "from": [-2.04, 1.06, 3.70], "land": [-2.80, 0.26, 3.05], "f": 32, "toss": 1},
            ],
            "bursts": [{"f": 18, "at": [-2.8, 0.7, 3.1], "colors": ["#ffffff", "#ffd84d", "#ff8fa3"], "n": 14, "speed": 1.6}],
            "cam": cam2([-4.2, 2.2, 9.8], [-2.4, 0.9, 3.6], 54, [-3.6, 1.95, 9.0], [-2.45, 0.88, 3.6], 50),
        },
    )
    sb.add_shot(
        "32", set_name="village-tree-night", cut=True, subject={"at": [-3.9, 0.85, 2.75]}, shot="closeup",
        card="POV 1/3: skeleton's eyes snap tightly onto the iron chain locking the dog to the trunk",
        figs={
            "hero": {"at": [-2.1, 0.0, 4.3], "facing": 135},
            "dog": {"at": "prev", "facing": 20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"dog": [{"kind": "headDrop", "f": 0, "len": 30}]},
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero", "ignore:dog"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.95, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "cam": cam2([-2.4, 1.5, 4.2], [-4.3, 0.85, 2.55], 42, [-2.5, 1.45, 4.1], [-4.3, 0.85, 2.55], 40),
        },
    )
    sb.add_shot(
        "33", set_name="village-tree-night", cut=True, subject="dog", shot="closeup",
        card="POV 2/3: skeleton's eyes snap right onto the hungry chained dog sitting in bones",
        figs={
            "hero": {"at": [-2.1, 0.0, 4.3], "facing": 145},
            "dog": {"at": "prev", "facing": -30, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"dog": [{"kind": "headDrop", "f": 0, "len": 30}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        raw={
            "sky": VILLAGE_SKY,
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero"],
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.95, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "items": [
                {"item": "bone", "from": [-2.85, 0.12, 3.15], "land": [-2.85, 0.12, 3.15], "f": 0},
                {"item": "bone", "from": [-2.55, 0.12, 3.30], "land": [-2.55, 0.12, 3.30], "f": 0},
            ],
            "cam": cam2([-2.1, 1.5, 4.2], [-2.8, 0.72, 3.0], 46, [-2.2, 1.45, 4.0], [-2.8, 0.7, 3.0], 42),
        },
    )
    sb.add_shot(
        "34", set_name="village-party-night", cut=True, subject={"targets": ["v1", "p1", "p2"], "pad": 1.6}, shot="wide",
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
        "35", set_name="village-tree-night", cut=True, subject="hero", shot="face_closeup",
        card="resolve: quiet contemplative close portrait as skeleton decides to free the dog",
        figs={
            "hero": {"at": [-2.1, 0.0, 4.3], "facing": 65, "look": [-4.5, 0.9, 2.5]},
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"hero": [{"kind": "nod", "f": 10, "n": 1}, {"kind": "expr", "f": 8, "expr": "neutral"}], "dog": [{"kind": "lookUp", "f": 6, "len": 22}]},
        raw={
            "sky": VILLAGE_SKY,
            "tethers": leash(),
            "chests": [real_chest([-2, 0, 4], facing="south", open_k=0.95, pos=[[0, [-1.5, 0.0, 4.7]]])],
            "cam": cam2([-4.6, 1.85, 7.6], [-2.1, 1.45, 4.3], 44, [-4.2, 1.78, 7.0], [-2.1, 1.45, 4.3], 40),
        },
    )

    # =========================================================================
    # ACT 6 — GOLDEN SUNRISE + EMPTY TRUNK + HEARTWARMING CAVE ENDING (36–40)
    # =========================================================================
    sb.add_shot(
        "36", set_name="village-dawn-sleep", cut=True,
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
        acts={
            "v1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v1"][0] - 0.6, 0.0, DS["party_v1"][2]], "to": [DS["party_v1"][0] + 0.8, 0.0, DS["party_v1"][2]]}],
            "v2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v2"][0] - 0.6, 0.0, DS["party_v2"][2]], "to": [DS["party_v2"][0] + 0.8, 0.0, DS["party_v2"][2]]}],
            "p1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p1"][0] - 0.5, 0.0, DS["party_p1"][2]], "to": [DS["party_p1"][0] + 0.7, 0.0, DS["party_p1"][2]]}],
            "p2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p2"][0] - 0.5, 0.0, DS["party_p2"][2]], "to": [DS["party_p2"][0] + 0.7, 0.0, DS["party_p2"][2]]}],
            "golem": [{"kind": "sit", "f": 0, "len": 999}, {"kind": "headDrop", "f": 0, "len": 999}],
        },
        raw={
            "cam": cam2([7.8, 3.8, 17.8], [7.8, 1.3, 2.6], 62, [7.8, 3.4, 16.4], [7.8, 1.2, 2.6], 58),
        },
    )
    sb.add_shot(
        "37", set_name="village-dawn-sleep", subject={"at": [-4.5, 1.0, 3.15]}, shot="medium",
        card="callback: slow push onto the bare oak trunk — dog and chain nowhere to be seen",
        figs={
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 15},
        },
        acts={
            "v1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v1"][0] - 0.6, 0.0, DS["party_v1"][2]], "to": [DS["party_v1"][0] + 0.8, 0.0, DS["party_v1"][2]]}],
            "v2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v2"][0] - 0.6, 0.0, DS["party_v2"][2]], "to": [DS["party_v2"][0] + 0.8, 0.0, DS["party_v2"][2]]}],
            "p1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p1"][0] - 0.5, 0.0, DS["party_p1"][2]], "to": [DS["party_p1"][0] + 0.7, 0.0, DS["party_p1"][2]]}],
            "p2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p2"][0] - 0.5, 0.0, DS["party_p2"][2]], "to": [DS["party_p2"][0] + 0.7, 0.0, DS["party_p2"][2]]}],
            "golem": [{"kind": "sit", "f": 0, "len": 999}, {"kind": "headDrop", "f": 0, "len": 999}],
        },
        raw={
            "tags": ["empty_beat", "ignore:v1", "ignore:v2", "ignore:p1", "ignore:p2", "ignore:golem"],
            "cam": cam2([-2.8, 1.65, 8.8], [-4.5, 1.05, 3.15], 48, [-3.4, 1.45, 7.0], [-4.5, 0.95, 3.15], 42),
        },
    )
    sb.add_shot(
        "38", set_name="village-dawn-sleep", subject={"at": [-4.5, 0.9, 3.15]}, shot="closeup",
        card="empty trunk: real empty lead drops off the bare oak trunk onto sunrise grass",
        figs={
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 15},
        },
        acts={
            "v1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v1"][0] - 0.6, 0.0, DS["party_v1"][2]], "to": [DS["party_v1"][0] + 0.8, 0.0, DS["party_v1"][2]]}],
            "v2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v2"][0] - 0.6, 0.0, DS["party_v2"][2]], "to": [DS["party_v2"][0] + 0.8, 0.0, DS["party_v2"][2]]}],
            "p1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p1"][0] - 0.5, 0.0, DS["party_p1"][2]], "to": [DS["party_p1"][0] + 0.7, 0.0, DS["party_p1"][2]]}],
            "p2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p2"][0] - 0.5, 0.0, DS["party_p2"][2]], "to": [DS["party_p2"][0] + 0.7, 0.0, DS["party_p2"][2]]}],
            "golem": [{"kind": "sit", "f": 0, "len": 999}, {"kind": "headDrop", "f": 0, "len": 999}],
        },
        raw={
            "tags": ["empty_beat", "ignore:v1", "ignore:v2", "ignore:p1", "ignore:p2", "ignore:golem"],
            "items": [{"item": "lead", "from": [-4.5, 0.9, 3.15], "land": [-4.5, 0.08, 3.45], "f": "@gone", "toss": 1}],
            "tethers": [{"from": [-4.5, 0.9, 3.1], "to": [-4.5, 0.35, 3.5], "yOffset": 0.0, "links": 10, "color": "#8e98aa", "glow": [[0, 0.7], ["@gone", 0.0]]}],
            "cam": cam2([-3.4, 1.45, 7.0], [-4.5, 0.95, 3.15], 42, [-3.7, 1.3, 6.2], [-4.5, 0.9, 3.15], 40),
        },
    )
    sb.add_shot(
        "39", set_name="cave-room-home", cut=True, subject="dog", shot="medium",
        card="warm cave ending 1/2: inside matching organic rocky cave, dog eats happily from wooden bowl",
        figs={
            "dog": {"at": CH["dog_eat"], "facing": 0, "look": CH["bowl_at"]},
            "hero": {"at": CH["hero_table"], "facing": 25, "look": CH["dog_eat"]},
        },
        acts={
            "dog": [{"kind": "nod", "f": 4, "n": 4}, {"kind": "bounce", "f": 0, "len": 40}],
            "hero": [{"kind": "sit", "f": 0, "len": 999}, {"kind": "nod", "f": 8, "n": 3}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "blockProps": [dog_bowl_prop(CH["bowl_at"])],
            "items": [
                {"item": "bone", "from": [2.42, 0.25, 1.52], "land": [2.42, 0.25, 1.52], "f": 0},
                {"item": "bone", "from": [2.58, 0.28, 1.58], "land": [2.58, 0.28, 1.58], "f": 0},
            ],
            "cam": cam2([2.4, 1.45, 5.4], [2.45, 0.55, 1.1], 46, [2.1, 1.45, 5.4], [2.1, 0.65, 1.0], 46),
        },
    )
    sb.add_shot(
        "40", set_name="cave-room-home", subject="hero", shot="medium",
        card="warm cave ending 2/2: smooth slow pan LEFT reveals smiling skeleton beside lantern-and-cake oak table!",
        figs={
            "dog": {"at": "prev", "facing": 0, "look": CH["bowl_at"]},
            "hero": {"at": "prev", "facing": 25, "look": CH["dog_eat"]},
        },
        acts={
            "dog": [{"kind": "nod", "f": 2, "n": 3}, {"kind": "bounce", "f": 0, "len": 40}],
            "hero": [{"kind": "sit", "f": 0, "len": 999}, {"kind": "nod", "f": 6, "n": 3}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "blockProps": [dog_bowl_prop(CH["bowl_at"])],
            "held": {"hero": [{"f": 0, "item": "bone"}]},
            "items": [
                {"item": "bone", "from": [2.42, 0.25, 1.52], "land": [2.42, 0.25, 1.52], "f": 0},
                {"item": "bone", "from": [2.58, 0.28, 1.58], "land": [2.58, 0.28, 1.58], "f": 0},
            ],
            "cam": [
                {"f": 0, "pos": [2.1, 1.45, 5.4], "look": [2.1, 0.65, 1.0], "fov": 46, "ease": "inOut"},
                {"f": 26, "pos": [-0.6, 1.65, 5.4], "look": [-1.1, 0.95, 0.15], "fov": 54, "ease": "inOut"},
                {"f": "end", "pos": [-0.6, 1.58, 5.0], "look": [-1.1, 0.95, 0.15], "fov": 52, "ease": "inOut"},
            ],
        },
    )
    sb.add_shot(
        "41", set_name="cave-room-home", subject="two:hero,dog", shot="wide",
        card="warm closing line: 'Now he has someone again.' -> holds warm cave table & dog -> slow 2.2s fadeBlack!",
        figs={
            "dog": {"at": "prev", "facing": 0, "look": CH["bowl_at"]},
            "hero": {"at": "prev", "facing": 25, "look": CH["dog_eat"]},
        },
        acts={
            "dog": [{"kind": "nod", "f": 4, "n": 3}, {"kind": "bounce", "f": 0, "len": 50}],
            "hero": [{"kind": "sit", "f": 0, "len": 999}, {"kind": "patChest", "f": 6, "len": 34}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={
            "blockProps": [dog_bowl_prop(CH["bowl_at"])],
            "held": {"hero": [{"f": 0, "item": "bone"}]},
            "items": [
                {"item": "bone", "from": [2.42, 0.25, 1.52], "land": [2.42, 0.25, 1.52], "f": 0},
                {"item": "bone", "from": [2.58, 0.28, 1.58], "land": [2.58, 0.28, 1.58], "f": 0},
            ],
            "fadeBlack": [[0, 0], ["end", 0.0], ["end+65", 1.0]],
            "cam": [
                {"f": 0, "pos": [0.9, 1.85, 6.4], "look": [0.85, 0.85, 0.6], "fov": 58, "ease": "inOut"},
                {"f": "end", "pos": [0.9, 1.92, 6.8], "look": [0.85, 0.88, 0.6], "fov": 60, "ease": "inOut"},
            ],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
