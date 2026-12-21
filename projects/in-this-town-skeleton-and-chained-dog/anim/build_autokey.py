#!/usr/bin/env python3
"""
Shot choreography for `in-this-town-skeleton-and-chained-dog` (V2 full rework — 40 shots).

Fixes every single issue flagged in owner review:
  - Fixed global wolf floating ear dots (src/minecraft/mobs/models.ts)
  - Real animated/tiltable Minecraft wooden chest via raw.chests (src/minecraft/Chest.tsx) — exact same chest from cave!
  - [04]/[24] Real deep stealth `duck` act behind thick oak trunk + bush hedge (zero yellow peek glow, hidden from seeker!)
  - [05]/[21]/[28]/[34] Festive party plaza (colorful wool floor, bunting, hanging lanterns, real cake, confetti, ♪/♫, dancing!)
  - [07] Grounded `sit` + `shock` impact beside wolf (zero vertical floating!)
  - [22] Real physical `trip` act (stumbles flat face-down onto dirt!) while real chest flies open & spills bones!
  - [25] Dramatic low behind-the-tree horror peek (oak trunk edge framing left lens as golem leans sideways around it!)
  - [26] Actual 1st-person GOLEM POV (`raw.pov`) turning behind tree -> empty grass -> 1.3s silence -> "Nothing."
  - [27] Golem POV tilts down onto the real open chest overflowing with bones!
  - [30] Animated ballistic jump arc down from y=5.0 oak canopy to y=0.0 grass (ZERO teleport!)
  - [31] Skeleton lifts & tilts the REAL Minecraft chest 82 deg, pouring 9 spinning bones into a big pile!
  - [32-34] 3 rapid 1st-person SKELETON POV cuts: "the chain," -> "the hungry dog," -> "and the crowd ignoring it."
  - [36] Golden sunrise morning-after: ALL 4 partygoers flat asleep (`bed`), golem slumped asleep (`sit` + `headDrop`) beside plaza
  - [37-38] Bare oak trunk -> empty lead drops gently on "gone"
  - [39-40] Heartwarming callback to the EXACT SAME stone-brick cave room: dog eats from a wooden bowl -> smooth pan LEFT revealing skeleton sitting at an oak table eating! Gentle linger + soft fade.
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
        "from": [-3.5, 0.9, 2.5],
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
        {"f": 4, "at": [5.5, 2.8, 2.4], "colors": ["#ff5577", "#ffd84d", "#55ddff", "#77ff66", "#ff77ff"], "n": 18, "speed": 1.8},
        {"f": 24, "at": [4.2, 2.6, 2.6], "colors": ["#ffd84d", "#55ddff", "#ff5577"], "n": 12, "speed": 1.5},
    ]


def party_notes() -> list[dict]:
    return [
        {"at": [3.2, 2.8, 1.5], "text": "♪", "color": "#ffd84d", "scale": 0.95, "from": 2},
        {"at": [7.2, 3.0, 1.8], "text": "♫", "color": "#55ddff", "scale": 0.95, "from": 10},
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
    # ACT 1 — CAVE MOUTH HOOK (01–03)
    # =========================================================================
    sb.add_shot(
        "01", set_name="cave-mouth-night", subject={"targets": ["hero"], "at": [0.0, 1.5, -1.0]}, shot="three_quarter",
        card="hook: skeleton steps out of arched stone cave mouth into moonlit night",
        figs={"hero": walk_path([CM["hero_in"], CM["hero_out"]], speed=0.075, facing=0)},
        acts={"hero": [{"kind": "nod", "f": 10, "n": 1}]},
        raw={"cam": cam2([2.4, 2.0, 9.8], [0.0, 1.35, 1.6], 52, [1.8, 1.85, 8.8], [0.0, 1.35, 2.4], 48)},
    )
    sb.add_shot(
        "02", set_name="cave-mouth-night", subject="hero", shot="low_angle",
        card="wonder: skeleton tilts head up under the starry night sky",
        figs={"hero": {"at": "prev", "facing": -12}},
        acts={"hero": [{"kind": "lookUp", "f": 4, "len": 30}, {"kind": "armsUp", "f": 10, "len": 20}]},
        raw={"cam": cam2([-2.8, 1.5, 7.8], [0.0, 1.8, 2.8], 50, [-2.2, 1.45, 7.2], [0.2, 2.0, 2.6], 46)},
    )
    sb.add_shot(
        "03", set_name="cave-mouth-night", subject={"at": CM["distant_lights"]}, shot="wide",
        card="reveal: distant glowing lanterns and campfire shimmer across the valley",
        figs={"hero": {"at": "prev", "facing": -45, "look": CM["distant_lights"]}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 24, "target": CM["distant_lights"]}]},
        raw={"cam": cam2([-0.5, 4.2, 14.8], [4.0, 1.3, -1.0], 64, [0.4, 4.4, 15.6], [4.4, 1.3, -1.0], 64)},
    )

    # =========================================================================
    # ACT 2 — STEALTH APPROACH, FESTIVE PARTY & CHAINED DOG (04–15)
    # =========================================================================
    # [04] Real deep stealth duck behind thick oak trunk + bush hedge!
    sb.add_shot(
        "04", set_name="village-tree-night", cut=True, subject="hero", shot="follow_rear",
        card="stealth: skeleton creeps west and ducks low right behind oak trunk + bushes",
        figs={
            "hero": walk_path([VP["hero_enter"], VP["tree_hide"]], speed=0.11, facing=-65),
            "dog": {"at": VP["dog_spot"], "facing": 40},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "duck", "f": 18, "len": 999}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 28}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "cam": cam2([-15.2, 2.6, 2.2], [-9.2, 1.15, 3.6], 62, [-11.8, 2.2, -0.2], [-4.2, 1.0, 0.6], 58),
        },
    )
    # [05] Vibrant festive party square!
    sb.add_shot(
        "05", set_name="village-party-night", subject={"targets": ["v1", "v2", "p1", "p2", "golem"], "pad": 1.6},
        shot="establishing",
        card="party: colorful dance floor, bunting, hanging lanterns, cake, confetti & music notes",
        figs={"hero": {"at": "prev", "facing": -70}, "dog": {"at": "prev", "facing": 30}, **party_cast_figs()},
        acts={"hero": [{"kind": "duck", "f": 0, "len": 999}], "dog": [{"kind": "headDrop", "f": 0, "len": 28}], **party_dance_acts()},
        raw={
            "tethers": leash(),
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "cam": cam2([6.2, 3.8, 17.6], [6.4, 1.5, 2.2], 62, [6.6, 3.5, 16.0], [6.4, 1.5, 2.2], 58),
        },
    )
    # [06] First-person POV of skeleton looking at village as dog lunges!
    sb.add_shot(
        "06", set_name="village-tree-night", cut=True, subject="dog", shot="closeup",
        card="shock POV: skeleton's 1st-person view as dog lunges straight at lens",
        figs={
            "hero": {"at": [-2.8, 0.0, 3.8], "facing": -75},
            "dog": run_path([VP["dog_spot"], [-1.9, 0.0, 3.5]], speed=0.22, facing=75),
            **party_cast_figs(),
        },
        acts={
            "dog": [{"kind": "panicJump", "f": 2, "len": 16}, {"kind": "expr", "f": 0, "expr": "angry"}],
            **party_dance_acts(),
        },
        raw={
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "cam": cam2([-4.2, 1.9, 5.2], [-1.0, 1.0, 2.8], 62, [-3.6, 1.7, 4.6], [-1.5, 0.85, 3.2], 54),
        },
    )
    # [07] Grounded sit + shock beside wolf (NO floating on nose!)
    sb.add_shot(
        "07", set_name="village-tree-night", cut=True, subject="two:hero,dog", shot="two_shot",
        card="impact: skeleton knocked flat seated on grass with wolf right beside him",
        figs={
            "hero": {"at": VP["hero_pinned"], "facing": 35, "look": "dog"},
            "dog": {"at": [-1.85, 0.0, 3.25], "facing": face([-1.85, 0.0, 3.25], VP["hero_pinned"]), "look": "hero"},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "shock"}],
            "dog": [{"kind": "bounce", "f": 4, "len": 26}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "cam": cam2([-0.8, 2.2, 10.4], [-1.5, 0.9, 3.5], 56, [-0.6, 1.9, 9.2], [-1.4, 0.85, 3.5], 52),
        },
    )
    sb.add_shot(
        "08", set_name="village-tree-night", subject="hero", shot="medium",
        card="fear: skeleton reaches nervously for his bow on the grass",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 0}, "dog": {"at": "prev", "facing": -65}, **party_cast_figs()},
        acts={
            "hero": [{"kind": "reach", "f": 4, "len": 26, "target": [-0.3, 0.25, 4.4]}, {"kind": "expr", "f": 0, "expr": "worried"}],
            "dog": [{"kind": "nod", "f": 4, "n": 2}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "items": [{"item": "bow", "from": [-0.25, 0.15, 4.45], "land": [-0.25, 0.15, 4.45], "f": 0}],
            "cam": cam2([1.2, 2.0, 8.6], [-0.6, 0.85, 3.9], 52, [0.8, 1.85, 7.9], [-0.6, 0.85, 3.9], 48),
        },
    )
    sb.add_shot(
        "09", set_name="village-tree-night", subject="two:hero,dog", shot="closeup",
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,dog", "start": 0, "end": "@sniffing"},
            {"shot": "closeup", "subject": "dog", "start": "@sniffing", "end": "end"},
        ],
        card="turn: dog gently sniffs skeleton's outstretched arm",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 35, "look": "dog"}, "dog": {"at": "prev", "facing": -65, "look": "hero"}, **party_cast_figs()},
        acts={
            "hero": [{"kind": "lookHands", "f": 4, "len": 26}, {"kind": "expr", "f": 6, "expr": "worried"}],
            "dog": [{"kind": "sniff", "f": 2, "len": 30}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "items": [{"item": "bow", "from": [-0.25, 0.15, 4.45], "land": [-0.25, 0.15, 4.45], "f": 0}],
            "cam": [
                {"f": 0, "pos": [0.8, 1.85, 8.6], "look": [-1.1, 0.95, 3.5], "fov": 52, "ease": "inOut"},
                {"f": "@sniffing", "pos": [0.3, 1.72, 7.8], "look": [-1.15, 0.92, 3.45], "fov": 50, "ease": "inOut"},
                {"f": "end", "pos": [0.05, 1.62, 7.2], "look": [-1.2, 0.92, 3.45], "fov": 49, "ease": "inOut"},
            ],
        },
    )
    sb.add_shot(
        "10", set_name="village-party-night", subject={"targets": ["dog"], "pad": 1.8}, shot="three_quarter",
        card="clue: continuous iron chain tether clearly links dog to the oak trunk",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 65, "look": [-3.5, 0.9, 2.5]}, "dog": {"at": "prev", "facing": -55}, **party_cast_figs()},
        acts={"hero": [{"kind": "point", "f": 6, "len": 24, "target": [-3.5, 0.9, 2.5]}], "dog": [{"kind": "headDrop", "f": 0, "len": 30}], **party_dance_acts()},
        raw={"tethers": leash(), "cam": cam2([-1.4, 1.6, 8.2], [-2.5, 0.85, 2.8], 50, [-2.2, 1.45, 7.2], [-2.6, 0.8, 2.7], 46)},
    )
    sb.add_shot(
        "11", set_name="village-tree-night", subject="two:hero,dog", shot="medium",
        card="gift: skeleton pulls a bone from his arm and tosses it to the chained dog",
        figs={"hero": {"at": VP["hero_pinned"], "facing": 60, "look": "dog"}, "dog": {"at": "prev", "facing": -65, "look": "hero"}, **party_cast_figs()},
        acts={"hero": [{"kind": "present", "f": "@tossed", "len": 22, "target": [-1.4, 0.65, 3.3]}], "dog": [{"kind": "bounce", "f": "@tossed", "len": 20}], **party_dance_acts()},
        props=[{"id": "arm-bone", "item": "bone", "heldBy": "hero"}],
        raw={
            "tethers": leash(),
            "held": {"hero": [{"f": 0, "item": None}, {"f": 4, "item": "arm-bone"}, {"f": "@tossed", "item": None}]},
            "items": [{"item": "bone", "from": [-0.9, 1.0, 3.5], "land": [-1.45, 0.12, 3.25], "f": "@tossed", "toss": 1}],
            "cam": cam2([0.8, 1.9, 8.2], [-1.1, 0.9, 3.4], 50, [0.2, 1.75, 7.2], [-1.1, 0.85, 3.4], 46),
        },
    )
    sb.add_shot(
        "12", set_name="village-tree-night", subject="dog", shot="three_quarter",
        card="joy: dog bounces joyfully around the bone on the grass",
        figs={"hero": {"at": "prev", "facing": 60, "look": "dog"}, "dog": {"at": "prev", "facing": -35, "look": "hero"}, **party_cast_figs()},
        acts={"dog": [{"kind": "bounce", "f": 0, "len": 38}, {"kind": "nod", "f": 8, "n": 3}], "hero": [{"kind": "nod", "f": 10, "n": 2}], **party_dance_acts()},
        raw={
            "tethers": leash(),
            "items": [{"item": "bone", "from": [-1.45, 0.12, 3.25], "land": [-1.45, 0.12, 3.25], "f": 0}],
            "bursts": [{"f": 6, "at": [-1.4, 0.95, 3.3], "colors": ["#ffd84d", "#ff8fa3", "#ffffff"], "n": 10, "speed": 1.6}],
            "cam": cam2([-0.8, 1.85, 8.6], [-1.8, 0.72, 3.2], 50, [-1.2, 1.7, 7.8], [-1.8, 0.72, 3.2], 46),
        },
    )
    sb.add_shot(
        "13", set_name="village-tree-night", subject="hero", shot="face_closeup",
        card="warmth: skeleton nods softly watching the happy dog",
        figs={"hero": {"at": "prev", "facing": 35, "look": "dog"}, "dog": {"at": "prev", "facing": -40}, **party_cast_figs()},
        acts={"hero": [{"kind": "patChest", "f": 6, "len": 24}, {"kind": "expr", "f": 6, "expr": "happy"}], "dog": [{"kind": "bounce", "f": 4, "len": 26}], **party_dance_acts()},
        raw={"tethers": leash(), "cam": cam2([0.6, 1.85, 7.0], [-0.8, 1.45, 3.6], 44, [0.3, 1.75, 6.3], [-0.8, 1.45, 3.6], 40)},
    )
    sb.add_shot(
        "14", set_name="village-tree-night", subject="hero", shot="medium",
        card="spark: idea glint pops beside skeleton's skull",
        figs={"hero": {"at": "prev", "facing": 10}, "dog": {"at": "prev", "facing": -35}, **party_cast_figs()},
        acts={"hero": [{"kind": "idea", "f": 6, "len": 22}, {"kind": "expr", "f": 6, "expr": "excited"}], "dog": [{"kind": "nod", "f": 6, "n": 2}], **party_dance_acts()},
        raw={
            "tethers": leash(),
            "glints": [{"actor": "hero", "f": 6}],
            "worldMarks": [{"at": [-0.8, 2.35, 3.6], "text": "!", "color": "#ffd84d", "scale": 1.15, "from": 6}],
            "cam": cam2([0.5, 1.9, 7.6], [-0.8, 1.35, 3.6], 48, [0.2, 1.8, 6.8], [-0.8, 1.35, 3.6], 44),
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
                    {"f": 16, "at": [-1.8, 0.0, 3.7], "facing": 88, "gait": "run"},
                    {"f": "end", "at": [-9.5, 0.0, 4.0], "facing": 90, "gait": "run"},
                ]
            },
            "dog": {"at": "prev", "facing": 65},
            **party_cast_figs(),
        },
        acts={"dog": [{"kind": "bounce", "f": 6, "len": 24}], **party_dance_acts()},
        props=[{"id": "hero-bow", "item": "bow", "heldBy": "hero"}],
        actions=[{"do": "pickup", "who": "hero", "item": "bow", "f": 4, "from": [-0.25, 0.15, 4.45]}],
        raw={
            "tethers": leash(),
            "cam": cam2([-5.0, 3.1, 20.6], [-5.0, 1.25, 3.9], 68, [-5.6, 2.9, 19.8], [-5.6, 1.25, 3.9], 66),
        },
    )

    # =========================================================================
    # ACT 3 — SKELETON'S CAVE ROOM: REAL MINECRAFT CHEST! (16–18)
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
                {"item": "bone", "from": [0.32, 0.62, -0.52], "land": [0.32, 0.62, -0.52], "f": 0},
                {"item": "bone", "from": [0.64, 0.66, -0.46], "land": [0.64, 0.66, -0.46], "f": 0},
                {"item": "bone", "from": [0.48, 0.72, -0.58], "land": [0.48, 0.72, -0.58], "f": 0},
            ],
            "cam": cam2([1.6, 2.3, 5.4], [-0.8, 1.0, -0.3], 60, [1.4, 2.15, 5.1], [-0.85, 0.95, -0.3], 58),
        },
    )
    # [18] Carries the EXACT SAME real Minecraft wooden chest!
    sb.add_shot(
        "18", set_name="cave-room", subject="hero", shot="medium",
        card="carry: skeleton walks carrying the EXACT SAME real Minecraft wooden chest",
        figs={"hero": walk_path([CR["hero_at"], [0.6, 0.0, 2.2]], speed=0.075, facing=-35)},
        acts={"hero": [{"kind": "hold", "f": 0, "len": 50}]},
        raw={
            "chests": [
                real_chest(
                    [0, 0, -1], facing="south", open_k=0.0, scale=0.84,
                    pos=[[0, [-0.35, 0.55, 0.65]], ["end", [1.05, 0.55, 2.55]]],
                    rot=[[0, [0, 28, 0]], ["end", [0, 28, 0]]],
                ),
            ],
            "cam": cam2([2.8, 2.0, 5.8], [-0.2, 1.1, 1.2], 54, [3.2, 1.9, 5.6], [0.6, 1.1, 2.0], 50),
        },
    )

    # =========================================================================
    # ACT 4 — GOLEM PATROL, REAL TRIP, REAL DUCK, HORROR PEEK & GOLEM POV (19–28)
    # =========================================================================
    sb.add_shot(
        "19", set_name="village-party-night", cut=True, subject="golem", shot="low_angle",
        card="threat: towering iron golem turns and watches the chained dog",
        figs={
            "hero": {"at": [-9.5, 0.0, 4.4], "facing": -75},
            "dog": {"at": VP["dog_spot"], "facing": -40},
            "v1": {"at": VP["party_v1"], "facing": -45},
            "v2": {"at": VP["party_v2"], "facing": 40},
            "p1": {"at": VP["party_p1"], "facing": -20},
            "p2": {"at": VP["party_p2"], "facing": 25},
            "golem": {"at": VP["party_golem"], "facing": 85, "look": "dog"},
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 8, "len": 28}],
            "dog": [{"kind": "bounce", "f": 0, "len": 30}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "wave", "f": 2, "len": 34}], "p2": [{"kind": "armsUp", "f": 0, "len": 34}],
        },
        raw={
            "tethers": leash(),
            "items": [{"item": "bone", "from": [-1.45, 0.12, 3.25], "land": [-1.45, 0.12, 3.25], "f": 0}],
            "cam": cam2([6.8, 1.8, 8.8], [9.2, 1.8, 3.0], 50, [6.2, 1.75, 7.8], [9.0, 1.8, 3.0], 46),
        },
    )
    sb.add_shot(
        "20", set_name="village-tree-night", subject="dog", shot="medium",
        card="suspicion: dog munches bone while golem watches from plaza",
        figs={
            "hero": {"at": "prev", "facing": -75},
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 85, "look": "dog"},
        },
        acts={
            "dog": [{"kind": "nod", "f": 2, "n": 3}, {"kind": "bounce", "f": 0, "len": 30}],
            "golem": [{"kind": "headDrop", "f": 4, "len": 26}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "tethers": leash(),
            "items": [{"item": "bone", "from": [-1.45, 0.12, 3.25], "land": [-1.45, 0.12, 3.25], "f": 0}],
            "cam": cam2([0.4, 1.65, 7.8], [-1.7, 0.72, 3.0], 48, [-0.1, 1.55, 7.0], [-1.8, 0.7, 3.0], 44),
        },
    )
    sb.add_shot(
        "21", set_name="village-party-night", subject="golem", shot="wide",
        card="patrol: golem marches west past festive dancing partygoers",
        figs={
            "hero": walk_path(["prev", [-3.8, 0.0, 4.6]], speed=0.10, facing=-75),
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", VP["golem_patrol_r"]], speed=0.09, facing=90),
        },
        acts={
            "hero": [{"kind": "hold", "f": 0, "len": 40}],
            "v1": [{"kind": "bounce", "f": 0, "len": 40}], "v2": [{"kind": "wave", "f": 4, "len": 36}],
            "p1": [{"kind": "bounce", "f": 2, "len": 40}], "p2": [{"kind": "armsUp", "f": 0, "len": 36}],
        },
        raw={
            "tethers": leash(),
            "bursts": party_confetti(),
            "chests": [
                real_chest(
                    [-1, 0, 4], facing="east", open_k=0.0, scale=0.84,
                    pos=[[0, [-8.6, 0.55, 4.4]], ["end", [-3.0, 0.55, 4.6]]],
                ),
            ],
            "cam": cam2([5.2, 2.8, 13.8], [6.4, 1.5, 3.6], 60, [4.6, 2.6, 13.2], [5.8, 1.5, 3.6], 58),
        },
    )
    # [22] REAL PHYSICAL TRIP (`trip` act: slams face-down!) + REAL Minecraft chest tumbles open spilling bones!
    sb.add_shot(
        "22", set_name="village-tree-night", subject="hero", shot="three_quarter",
        card="oops: skeleton physically trips flat face-down as REAL chest tumbles open spilling bones",
        figs={
            "hero": {"at": [-3.0, 0.0, 4.6], "facing": -65},
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": VP["golem_patrol_r"], "facing": 90},
        },
        acts={
            "hero": [{"kind": "trip", "f": "@tripped", "len": 36}, {"kind": "expr", "f": "@tripped", "expr": "shock"}],
            "dog": [{"kind": "bounce", "f": "@dropped", "len": 20}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "tethers": leash(),
            "chests": [
                real_chest(
                    [-1, 0, 4], facing="south", scale=0.88,
                    open_k=[[0, 0.0], ["@dropped", 0.15], ["@dropped+8", 0.85]],
                    pos=[[0, [-2.25, 0.62, 4.6]], ["@tripped", [-1.9, 0.72, 4.55]], ["@dropped", [-0.95, 0.25, 4.5]], ["@dropped+8", [-0.5, 0.0, 4.5]]],
                    rot=[[0, [0, 0, 0]], ["@tripped", [16, 0, -18]], ["@dropped", [34, 0, -10]], ["@dropped+8", [0, 0, 0]]],
                ),
            ],
            "items": [
                {"item": "bone", "from": [-0.8, 0.65, 4.5], "land": [-0.75, 0.10, 5.1], "f": "@dropped", "toss": 1},
                {"item": "bone", "from": [-0.7, 0.70, 4.45], "land": [-0.25, 0.10, 4.9], "f": "@dropped", "toss": 1},
                {"item": "bone", "from": [-0.6, 0.68, 4.5], "land": [-0.5, 0.56, 4.5], "f": "@dropped", "toss": 1},
            ],
            "bursts": [{"f": "@dropped", "at": [-0.8, 0.25, 4.6], "colors": ["#a0805a", "#d0c4a4", "#6e563a"], "n": 16, "speed": 2.2}],
            "cam": cam2([-1.0, 2.2, 11.4], [-1.8, 0.75, 4.5], 56, [-1.2, 2.0, 10.6], [-1.8, 0.72, 4.5], 54),
        },
    )
    sb.add_shot(
        "23", set_name="village-party-night", subject="golem", shot="medium",
        card="alert: golem stops dead and snaps head west toward the dropped chest",
        figs={
            "hero": {"at": "prev", "facing": -30},
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 92, "look": VP["chest_drop"]},
        },
        acts={
            "golem": [{"kind": "doubleTake", "f": 4, "len": 20}, {"kind": "expr", "f": 0, "expr": "shock"}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "tethers": leash(),
            "worldMarks": [{"at": [7.6, 3.1, 4.4], "text": "?", "color": "#ff6655", "scale": 1.25, "from": 4}],
            "cam": cam2([4.2, 2.0, 9.6], [7.2, 1.75, 4.2], 48, [4.6, 1.95, 8.6], [7.3, 1.75, 4.2], 44),
        },
    )
    # [24] REAL DEEP STEALTH DUCK completely behind trunk + bush hedge!
    sb.add_shot(
        "24", set_name="village-tree-night", subject="hero", shot="follow_rear",
        card="hide: skeleton scrambles and ducks deep behind oak trunk + bushes out of golem sight",
        figs={
            "hero": run_path(["prev", [-6.2, 0.0, 4.0], [-6.2, 0.0, 0.9], VP["tree_hide"]], speed=0.20, facing=0),
            "dog": {"at": "prev", "facing": 40},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", VP["golem_patrol_l"]], speed=0.12, facing=90),
        },
        acts={
            "hero": [{"kind": "duck", "f": 18, "len": 999}],
            "dog": [{"kind": "nod", "f": 4, "n": 1}],
            "v1": [{"kind": "bounce", "f": 0, "len": 34}], "v2": [{"kind": "bounce", "f": 4, "len": 34}],
            "p1": [{"kind": "nod", "f": 2, "n": 2}], "p2": [{"kind": "nod", "f": 6, "n": 2}],
        },
        raw={
            "tethers": leash(),
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.85)],
            "cam": cam2([-13.5, 2.4, 2.0], [-5.2, 1.15, 2.0], 62, [-10.8, 2.1, -0.4], [-4.3, 1.0, 0.6], 58),
        },
    )
    # [25] KILLER BEHIND-THE-TREE HORROR PEEK (oak trunk frames left lens as golem leans sideways around it!)
    sb.add_shot(
        "25", set_name="village-tree-night", cut=True, subject="golem", shot="low_angle",
        sub_shots=[
            {"shot": "wide", "subject": "golem", "start": 0, "end": "@golem"},
            {"shot": "low_angle", "subject": "golem", "start": "@golem", "end": "end"},
        ],
        card="horror peek: thick oak trunk fills foreground edge as golem steps & leans around to peer behind it",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},  # climbed up out of sight!
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", [0.6, 0.0, 3.6], [-0.8, 0.0, 2.8], [-1.8, 0.0, 1.2], [-2.1, 0.0, 0.75]], speed=0.11, facing=115, look=VP["tree_hide"]),
        },
        acts={
            "golem": [{"kind": "doubleTake", "f": "@peeked", "len": 26}, {"kind": "headShake", "f": "@peeked+22", "len": 22}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 30}],
        },
        raw={
            "tethers": leash(),
            "tags": ["airborne:hero@0-999"],
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.85)],
            "cam": [
                {"f": 0, "pos": [-7.4, 2.0, -3.6], "look": [-2.8, 1.45, 1.2], "fov": 54, "ease": "inOut"},
                {"f": "@golem", "pos": [-6.2, 1.7, -2.5], "look": [-2.7, 1.55, 1.0], "fov": 48, "ease": "inOut"},
                {"f": "end", "pos": [-5.2, 1.5, -1.8], "look": [-2.6, 1.65, 0.95], "fov": 44, "ease": "inOut"},
            ],
        },
    )
    # [26] 1.3s dead silence -> "Nothing." — ACTUAL 1st-PERSON GOLEM POV turning around the trunk onto empty grass!
    sb.add_shot(
        "26", set_name="village-tree-night", cut=True, subject={"at": [-4.2, 0.9, 0.4]}, shot="medium",
        card="golem POV silence hold: golem's own eyes sweep around the trunk onto completely empty grass",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": [-2.5, 0.0, 0.9], "facing": 120, "look": VP["tree_hide"]},
        },
        acts={"golem": [{"kind": "headShake", "f": 4, "len": 20}]},
        raw={
            "pov": [{"actor": "golem", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "empty_beat", "ignore:golem", "ignore:hero"],
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.85)],
            "cam": cam2([-2.4, 2.3, 0.7], [-4.5, 1.0, 0.2], 62, [-2.7, 2.2, 0.6], [-4.3, 0.85, 0.3], 58),
        },
    )
    # [27] Golem POV tilts down onto the REAL open wooden chest overflowing with bones!
    sb.add_shot(
        "27", set_name="village-tree-night", cut=True, subject={"at": [-0.5, 0.55, 4.5]}, shot="high_angle",
        card="golem POV misdirect: open real wooden chest overflowing with bones sits on grass",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": [-2.3, 0.0, 1.3], "facing": -35, "look": [-0.5, 0.4, 4.5]},
        },
        acts={"golem": [{"kind": "nod", "f": 10, "n": 1}]},
        raw={
            "pov": [{"actor": "golem", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "ignore:hero", "ignore:golem", "ignore:dog"],
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.92)],
            "items": [
                {"item": "bone", "from": [-0.65, 0.56, 4.48], "land": [-0.65, 0.56, 4.48], "f": 0},
                {"item": "bone", "from": [-0.35, 0.62, 4.42], "land": [-0.35, 0.62, 4.42], "f": 0},
                {"item": "bone", "from": [-0.85, 0.12, 5.0], "land": [-0.85, 0.12, 5.0], "f": 0},
                {"item": "bone", "from": [-0.25, 0.12, 4.9], "land": [-0.25, 0.12, 4.9], "f": 0},
            ],
            "cam": cam2([-2.1, 2.1, 1.8], [-0.4, 0.55, 4.5], 50, [-1.8, 1.95, 2.1], [-0.4, 0.48, 4.5], 48),
        },
    )
    sb.add_shot(
        "28", set_name="village-party-night", cut=True, subject="golem", shot="wide",
        card="relief: golem shrugs and walks happily back east to festive dancing party",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", [-2.2, 0.0, 5.8], [0.4, 0.0, 5.8], [5.2, 0.0, 5.4], [8.8, 0.0, 4.4], VP["party_golem"]], speed=0.16, facing=-90),
        },
        acts={
            "golem": [{"kind": "shrug", "f": 2, "len": 20}],
            "v1": [{"kind": "bounce", "f": 0, "len": 40}], "v2": [{"kind": "bounce", "f": 4, "len": 40}],
            "p1": [{"kind": "wave", "f": 2, "len": 38}], "p2": [{"kind": "armsUp", "f": 0, "len": 38}],
        },
        raw={
            "tethers": leash(),
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "tags": ["airborne:hero@0-999"],
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.92)],
            "cam": cam2([-1.4, 3.2, 18.8], [0.2, 1.6, 3.2], 66, [6.2, 3.2, 18.8], [7.2, 1.6, 3.2], 66),
        },
    )

    # =========================================================================
    # ACT 5 — TREE REVEAL, ANIMATED HOP DOWN, POUR PILE, 3-CUT POV (29–35)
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
            "tethers": leash(),
            "tags": ["airborne:hero@0-999"],
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.92)],
            "cam": cam2([-1.4, 3.0, 12.6], [-3.5, 4.2, 2.5], 54, [-1.8, 4.6, 11.2], [-3.5, 5.7, 2.5], 48),
        },
    )
    # [30] REAL ANIMATED BALLISTIC JUMP DOWN (ZERO TELEPORT!)
    sb.add_shot(
        "30", set_name="village-tree-night", subject="two:hero,dog", shot="three_quarter",
        card="hop down: skeleton physically leaps down ballistic arc from y=5.0 oak canopy to y=0.0!",
        figs={
            "hero": {
                "keys": [
                    {"f": 0, "at": VP["tree_perch"], "facing": -30},
                    {"f": 6, "at": [-3.2, 5.55, 3.6], "facing": -30},
                    {"f": 12, "at": [-2.7, 5.1, 5.3], "facing": -32},
                    {"f": 18, "at": [-2.2, 2.6, 5.4], "facing": -35},
                    {"f": 24, "at": VP["tree_front"], "facing": -35, "look": "dog"},
                    {"f": "end", "at": VP["tree_front"], "facing": -35, "look": "dog"},
                ]
            },
            "dog": {"at": "prev", "facing": 40, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "armsUp", "f": 4, "len": 16}, {"kind": "duck", "f": 23, "len": 8}, {"kind": "present", "f": "@tossed", "len": 18, "target": VP["dog_spot"]}],
            "dog": [{"kind": "bounce", "f": "@tossed", "len": 22}],
            "v1": [{"kind": "bounce", "f": 0, "len": 30}], "v2": [{"kind": "bounce", "f": 4, "len": 30}],
            "p1": [{"kind": "nod", "f": 2, "n": 2}], "p2": [{"kind": "nod", "f": 6, "n": 2}],
        },
        props=[{"id": "bone-two", "item": "bone", "heldBy": "hero"}],
        raw={
            "tethers": leash(),
            "tags": ["airborne:hero@0-24"],
            "held": {"hero": [{"f": 0, "item": None}, {"f": 28, "item": "bone-two"}, {"f": "@tossed", "item": None}]},
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.92)],
            "items": [{"item": "bone", "from": [-2.0, 1.0, 4.0], "land": [-1.8, 0.12, 3.1], "f": "@tossed", "toss": 1}],
            "bursts": [{"f": 24, "at": [-2.2, 0.15, 4.2], "colors": ["#a0805a", "#d0c4a4"], "n": 10, "speed": 1.6}],
            "cam": cam2([-0.2, 3.3, 14.6], [-2.5, 2.9, 3.2], 62, [-0.2, 2.0, 10.0], [-2.0, 1.0, 3.6], 54),
        },
    )
    # [31] LIFTS & TILTS REAL MINECRAFT CHEST 82° — POURING 9 REAL BONES INTO A BIG PILE!
    sb.add_shot(
        "31", set_name="village-tree-night", subject="two:hero,dog", shot="medium",
        card="pour pile: skeleton lifts & tilts the REAL chest 82° pouring 9 bones onto the grass!",
        figs={
            "hero": walk_path(["prev", [-1.1, 0.0, 4.3]], speed=0.18, facing=135, look="dog"),
            "dog": {"at": "prev", "facing": -35, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "present", "f": 4, "len": 30, "target": VP["dog_spot"]}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "dog": [{"kind": "bounce", "f": 0, "len": 44}, {"kind": "nod", "f": 6, "n": 4}],
        },
        raw={
            "tethers": leash(),
            "chests": [
                real_chest(
                    [-1, 0, 4], facing="west", scale=0.88,
                    open_k=[[0, 0.9], [6, 1.0], ["end", 0.95]],
                    pos=[[0, [-0.5, 0.0, 4.5]], [8, [-0.7, 0.95, 3.9]], [30, [-0.7, 0.95, 3.9]], ["end", [-0.5, 0.0, 4.5]]],
                    rot=[[0, [0, 0, 0]], [10, [82, 0, 0]], [28, [82, 0, 0]], ["end", [0, 0, 0]]],
                ),
            ],
            "items": [
                {"item": "bone", "from": [-1.05, 1.05, 3.7], "land": [-1.85, 0.10, 3.15], "f": 8, "toss": 1},
                {"item": "bone", "from": [-1.00, 1.10, 3.65], "land": [-1.65, 0.12, 2.95], "f": 11, "toss": 1},
                {"item": "bone", "from": [-1.05, 1.08, 3.75], "land": [-2.10, 0.10, 3.05], "f": 14, "toss": 1},
                {"item": "bone", "from": [-1.02, 1.05, 3.7], "land": [-1.55, 0.12, 3.30], "f": 17, "toss": 1},
                {"item": "bone", "from": [-1.06, 1.12, 3.68], "land": [-1.95, 0.18, 3.10], "f": 20, "toss": 1},
                {"item": "bone", "from": [-1.04, 1.06, 3.72], "land": [-1.70, 0.22, 3.20], "f": 23, "toss": 1},
                {"item": "bone", "from": [-1.05, 1.10, 3.70], "land": [-2.25, 0.10, 3.25], "f": 26, "toss": 1},
                {"item": "bone", "from": [-1.02, 1.08, 3.68], "land": [-1.45, 0.10, 2.85], "f": 29, "toss": 1},
                {"item": "bone", "from": [-1.04, 1.06, 3.70], "land": [-1.80, 0.26, 3.05], "f": 32, "toss": 1},
            ],
            "bursts": [{"f": 18, "at": [-1.8, 0.7, 3.1], "colors": ["#ffffff", "#ffd84d", "#ff8fa3"], "n": 14, "speed": 1.6}],
            "cam": cam2([-3.2, 2.2, 9.8], [-1.4, 0.9, 3.6], 54, [-2.6, 1.95, 9.0], [-1.45, 0.88, 3.6], 50),
        },
    )
    # [32–34] 3 RAPID 1st-PERSON SKELETON POV CUTS! ("the chain," -> "the hungry dog," -> "and the crowd ignoring it.")
    sb.add_shot(
        "32", set_name="village-tree-night", cut=True, subject={"at": [-2.9, 0.85, 2.75]}, shot="closeup",
        card="POV 1/3: skeleton's eyes snap tightly onto the iron chain locking the dog to the trunk",
        figs={
            "hero": {"at": [-1.1, 0.0, 4.3], "facing": 135},
            "dog": {"at": "prev", "facing": 20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"dog": [{"kind": "headDrop", "f": 0, "len": 30}]},
        raw={
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero", "ignore:dog"],
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.95)],
            "cam": cam2([-1.4, 1.5, 4.2], [-3.3, 0.85, 2.55], 42, [-1.5, 1.45, 4.1], [-3.3, 0.85, 2.55], 40),
        },
    )
    sb.add_shot(
        "33", set_name="village-tree-night", cut=True, subject="dog", shot="closeup",
        card="POV 2/3: skeleton's eyes snap right onto the hungry chained dog sitting in bones",
        figs={
            "hero": {"at": [-1.1, 0.0, 4.3], "facing": 145},
            "dog": {"at": "prev", "facing": -30, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"dog": [{"kind": "headDrop", "f": 0, "len": 30}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        raw={
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero"],
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.95)],
            "items": [
                {"item": "bone", "from": [-1.85, 0.12, 3.15], "land": [-1.85, 0.12, 3.15], "f": 0},
                {"item": "bone", "from": [-1.55, 0.12, 3.30], "land": [-1.55, 0.12, 3.30], "f": 0},
            ],
            "cam": cam2([-1.1, 1.5, 4.2], [-1.8, 0.72, 3.0], 46, [-1.2, 1.45, 4.0], [-1.8, 0.7, 3.0], 42),
        },
    )
    sb.add_shot(
        "34", set_name="village-party-night", cut=True, subject={"targets": ["v1", "p1", "p2"], "pad": 1.6}, shot="wide",
        card="POV 3/3: skeleton whips east onto the loud festive party completely ignoring the dog!",
        figs={
            "hero": {"at": [-1.1, 0.0, 4.3], "facing": -85},
            "dog": {"at": "prev", "facing": 0},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 55},
        },
        acts={**party_dance_acts()},
        raw={
            "pov": [{"actor": "hero", "f0": 0, "f1": 999}],
            "tethers": leash(),
            "tags": ["ignore:hero"],
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "cam": cam2([5.2, 2.7, 13.8], [5.4, 1.4, 2.4], 60, [5.4, 2.5, 13.2], [5.4, 1.4, 2.4], 58),
        },
    )
    sb.add_shot(
        "35", set_name="village-tree-night", cut=True, subject="hero", shot="face_closeup",
        card="resolve: quiet contemplative close portrait as skeleton decides to free the dog",
        figs={
            "hero": {"at": [-1.1, 0.0, 4.3], "facing": 65, "look": [-3.5, 0.9, 2.5]},
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={"hero": [{"kind": "nod", "f": 10, "n": 1}, {"kind": "expr", "f": 8, "expr": "neutral"}], "dog": [{"kind": "lookUp", "f": 6, "len": 22}]},
        raw={
            "tethers": leash(),
            "chests": [real_chest([-1, 0, 4], facing="south", open_k=0.95)],
            "cam": cam2([-3.6, 1.85, 7.6], [-1.1, 1.45, 4.3], 44, [-3.2, 1.78, 7.0], [-1.1, 1.45, 4.3], 40),
        },
    )

    # =========================================================================
    # ACT 6 — GOLDEN SUNRISE + EMPTY TRUNK + HEARTWARMING CAVE ENDING (36–40)
    # =========================================================================
    # [36] Everyone crashed asleep on the morning-after party floor (golem slumped sitting asleep — NO unexplained tree!)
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
            "cam": cam2([5.8, 3.8, 17.8], [5.8, 1.3, 2.6], 62, [5.8, 3.4, 16.4], [5.8, 1.2, 2.6], 58),
        },
    )
    sb.add_shot(
        "37", set_name="village-dawn-sleep", subject={"at": [-3.5, 1.0, 3.15]}, shot="medium",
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
            "cam": cam2([-1.8, 1.65, 8.8], [-3.5, 1.05, 3.15], 48, [-2.4, 1.45, 7.0], [-3.5, 0.95, 3.15], 42),
        },
    )
    sb.add_shot(
        "38", set_name="village-dawn-sleep", subject={"at": [-3.5, 0.9, 3.15]}, shot="closeup",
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
            "items": [{"item": "lead", "from": [-3.5, 0.9, 3.15], "land": [-3.5, 0.08, 3.45], "f": "@gone", "toss": 1}],
            "tethers": [{"from": [-3.5, 0.9, 3.1], "to": [-3.5, 0.35, 3.5], "yOffset": 0.0, "links": 10, "color": "#8e98aa", "glow": [[0, 0.7], ["@gone", 0.0]]}],
            "cam": cam2([-2.4, 1.45, 7.0], [-3.5, 0.95, 3.15], 42, [-2.7, 1.3, 6.2], [-3.5, 0.9, 3.15], 40),
        },
    )
    # [39] HEARTWARMING CAVE CALLBACK — dog eating happily from a wooden bowl!
    sb.add_shot(
        "39", set_name="cave-room-home", cut=True, subject="dog", shot="medium",
        card="warm cave ending 1/2: inside the same stone-brick cave, dog eats happily from wooden bowl",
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
    # [40] SMOOTH CAMERA PAN LEFT -> reveals skeleton sitting warmly at wooden table eating! Gentle linger + soft fade!
    sb.add_shot(
        "40", set_name="cave-room-home", subject="hero", shot="medium",
        card="warm cave ending 2/2: smooth slow pan LEFT reveals skeleton sitting at oak table eating!",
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
            "fadeBlack": [[0, 0], ["end-16", 0], ["end", 1]],
            "cam": [
                {"f": 0, "pos": [2.1, 1.45, 5.4], "look": [2.1, 0.65, 1.0], "fov": 46, "ease": "inOut"},
                {"f": 26, "pos": [-0.6, 1.65, 5.4], "look": [-1.1, 0.95, 0.15], "fov": 54, "ease": "inOut"},
                {"f": "end", "pos": [-0.6, 1.58, 5.0], "look": [-1.1, 0.95, 0.15], "fov": 52, "ease": "inOut"},
            ],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
