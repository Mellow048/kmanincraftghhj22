#!/usr/bin/env python3
"""
Shot choreography for `in-this-town-skeleton-and-chained-dog`.

36 cinematic shots matching every single beat of the owner's script literally:
  01-03  cave-mouth-night     Hook: skeleton exits cave, spots distant village glow
  04-15  village-party-night  Hides behind tree, party, 1st-person POV dog lunge, chained dog, arm-bone gift, idea + bow
  16-18  cave-room            Opens real wooden chest full of bones, carries chest back
  19-33  village-party-night  Golem spots dog + bone, patrols, dropped chest, tree peek, 1.3s silence, shrug,
                              tilt UP to skeleton perched in tree, drops down, pile of bones, chains + decision
  34-36  village-dawn-sleep   Sunrise sleepy town (villagers lying flat, golem stuck on oak tree!),
                              empty tree trunk (leash gone) -> smooth fadeBlack!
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
from prefabs import build_cast, walk_path, run_path, chest_carry_slide  # noqa: E402

SLUG = PROJ.name
S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))
CM = S["cave_mouth"]
VP = S["party"]
CR = S["cave_room"]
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


def solid_chest_slide(frm, to, *, f=0, len: int = 18, facing: float = 0.0, scale: float = 0.85) -> dict:
    """Crisp solid 3-box wooden chest with dark spruce rim and silver iron latch (zero UV atlas glitch!)."""
    s = float(scale)
    end_f = (f + int(len)) if isinstance(f, int) else f"{f}+{int(len)}"
    return {
        "path": [
            {"f": 0, "at": list(frm), "facing": float(facing)},
            {"f": f, "at": list(frm), "facing": float(facing)},
            {"f": end_f, "at": list(to), "facing": float(facing), "ease": "inOut"},
        ],
        "boxes": [
            {"size": [0.88 * s, 0.56 * s, 0.88 * s], "color": "#9a6f3a", "off": [0, 0.0, 0]},
            {"size": [0.92 * s, 0.24 * s, 0.92 * s], "color": "#6e4d26", "off": [0, 0.56 * s, 0]},
            {"size": [0.16 * s, 0.20 * s, 0.08 * s], "color": "#d4dae2", "off": [0, 0.44 * s, 0.46 * s]},
        ],
        "shadow": True,
    }


def party_confetti() -> list[dict]:
    return [
        {"f": 4, "at": [5.5, 2.8, 2.4], "colors": ["#ff5577", "#ffd84d", "#55ddff", "#77ff66", "#ff77ff"], "n": 18, "speed": 1.8},
        {"f": 28, "at": [4.2, 2.6, 2.6], "colors": ["#ffd84d", "#55ddff", "#ff5577"], "n": 12, "speed": 1.5},
    ]


def party_notes() -> list[dict]:
    return [
        {"at": [3.2, 2.8, 1.5], "text": "♪", "color": "#ffd84d", "scale": 0.95, "from": 2},
        {"at": [7.2, 3.0, 1.8], "text": "♫", "color": "#55ddff", "scale": 0.95, "from": 10},
    ]


def party_cast_figs() -> dict:
    # Everyone faces each other / across the dance floor (NOT staring silently at the campfire!)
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
    # [01] HOOK: "This skeleton went out of the cave at night, straight toward a glowing village."
    sb.add_shot(
        "01", set_name="cave-mouth-night", subject={"targets": ["hero"], "at": [0.0, 1.5, -1.0]}, shot="three_quarter",
        card="hook: skeleton steps out of arched cave mouth into moonlit night",
        figs={"hero": walk_path([CM["hero_in"], CM["hero_out"]], speed=0.075, facing=0)},
        acts={"hero": [{"kind": "nod", "f": 10, "n": 1}]},
        raw={"cam": cam2([2.4, 2.0, 9.8], [0.0, 1.35, 1.6], 52, [1.8, 1.85, 8.8], [0.0, 1.35, 2.4], 48)},
    )

    # [02] "He stepped into the cool air to see the stars."
    sb.add_shot(
        "02", set_name="cave-mouth-night", subject="hero", shot="low_angle",
        card="wonder: skeleton tilts head up under the starry night sky",
        figs={"hero": {"at": "prev", "facing": -12}},
        acts={"hero": [{"kind": "lookUp", "f": 4, "len": 30}, {"kind": "armsUp", "f": 10, "len": 20}]},
        raw={"cam": cam2([-2.8, 1.5, 7.8], [0.0, 1.8, 2.8], 50, [-2.2, 1.45, 7.2], [0.2, 2.0, 2.6], 46)},
    )

    # [03] "Far away, warm lanterns glowed across a village."
    sb.add_shot(
        "03", set_name="cave-mouth-night", subject={"at": CM["distant_lights"]}, shot="wide",
        card="reveal: distant glowing lanterns and campfire shimmer across the valley",
        figs={"hero": {"at": "prev", "facing": -45, "look": CM["distant_lights"]}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 24, "target": CM["distant_lights"]}]},
        raw={"cam": cam2([-0.5, 4.2, 14.8], [4.0, 1.3, -1.0], 64, [0.4, 4.4, 15.6], [4.4, 1.3, -1.0], 64)},
    )

    # =========================================================================
    # ACT 2 — VILLAGE PARTY + CHAINED DOG (04–15)
    # =========================================================================
    # [04] "Quietly, he crept closer and hid behind a big tree."
    sb.add_shot(
        "04", set_name="village-tree-night", cut=True, subject="hero", shot="follow_rear",
        card="stealth: skeleton crouches low creeping behind hero oak tree + bushes",
        figs={
            "hero": walk_path([VP["hero_enter"], VP["tree_hide"]], speed=0.11, facing=-65),
            "dog": {"at": VP["dog_spot"], "facing": 40},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 0, "len": 999}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 28}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "cam": cam2([-15.2, 2.6, 2.2], [-9.2, 1.15, 3.6], 62, [-11.8, 2.2, -0.2], [-4.2, 1.0, 0.6], 58),
        },
    )

    # [05] "Villagers, players, and an iron golem were partying all night."
    sb.add_shot(
        "05", set_name="village-party-night", subject={"targets": ["v1", "v2", "p1", "p2", "golem"], "pad": 1.6},
        shot="establishing",
        card="party: festive bunting, cake, confetti & music notes as crowd dances",
        figs={"hero": {"at": "prev", "facing": -70}, "dog": {"at": "prev", "facing": 30}, **party_cast_figs()},
        acts={"hero": [{"kind": "headDrop", "f": 0, "len": 999}], "dog": [{"kind": "headDrop", "f": 0, "len": 28}], **party_dance_acts()},
        raw={
            "tethers": leash(),
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "cam": cam2([6.2, 3.8, 17.6], [6.4, 1.5, 2.2], 62, [6.6, 3.5, 16.0], [6.4, 1.5, 2.2], 58),
        },
    )

    # [06] "Then bam!" — FIRST-PERSON POV of skeleton looking toward the village as dog lunges!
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

    # [07] "A dog lunged straight at him and pinned him down."
    sb.add_shot(
        "07", set_name="village-tree-night", cut=True, subject="two:hero,dog", shot="two_shot",
        card="impact: skeleton knocked flat seated on grass with dog right beside him",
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

    # [08] "Scared of dogs, he reached desperately for his bow."
    sb.add_shot(
        "08", set_name="village-tree-night", subject="hero", shot="medium",
        card="fear: skeleton reaches nervously for his bow on the grass",
        figs={
            "hero": {"at": VP["hero_pinned"], "facing": 0},
            "dog": {"at": "prev", "facing": -65},
            **party_cast_figs(),
        },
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

    # [09] "Then he froze. The dog was not biting. It was sniffing his arm."
    sb.add_shot(
        "09", set_name="village-tree-night", subject="two:hero,dog", shot="closeup",
        sub_shots=[
            {"shot": "two_shot", "subject": "two:hero,dog", "start": 0, "end": "@sniffing"},
            {"shot": "closeup", "subject": "dog", "start": "@sniffing", "end": "end"},
        ],
        card="turn: dog gently sniffs skeleton's outstretched arm",
        figs={
            "hero": {"at": VP["hero_pinned"], "facing": 35, "look": "dog"},
            "dog": {"at": "prev", "facing": -65, "look": "hero"},
            **party_cast_figs(),
        },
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

    # [10] "Then he noticed the iron chain locking it to the tree."
    sb.add_shot(
        "10", set_name="village-party-night", subject={"targets": ["dog"], "pad": 1.8}, shot="three_quarter",
        card="clue: iron chain tether clearly links dog to the oak trunk",
        figs={
            "hero": {"at": VP["hero_pinned"], "facing": 65, "look": [-3.5, 0.9, 2.5]},
            "dog": {"at": "prev", "facing": -55},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "point", "f": 6, "len": 24, "target": [-3.5, 0.9, 2.5]}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 30}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "cam": cam2([-1.4, 1.6, 8.2], [-2.5, 0.85, 2.8], 50, [-2.2, 1.45, 7.2], [-2.6, 0.8, 2.7], 46),
        },
    )

    # [11] "Slowly he got up, pulled a bone from his arm, and tossed it over."
    sb.add_shot(
        "11", set_name="village-tree-night", subject="two:hero,dog", shot="medium",
        card="gift: skeleton pulls a bone from his arm and tosses it to the chained dog",
        figs={
            "hero": {"at": VP["hero_pinned"], "facing": 60, "look": "dog"},
            "dog": {"at": "prev", "facing": -65, "look": "hero"},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "present", "f": "@tossed", "len": 22, "target": [-1.4, 0.65, 3.3]}],
            "dog": [{"kind": "bounce", "f": "@tossed", "len": 20}],
            **party_dance_acts(),
        },
        props=[{"id": "arm-bone", "item": "bone", "heldBy": "hero"}],
        raw={
            "tethers": leash(),
            "held": {"hero": [{"f": 0, "item": None}, {"f": 4, "item": "arm-bone"}, {"f": "@tossed", "item": None}]},
            "items": [{"item": "bone", "from": [-0.9, 1.0, 3.5], "land": [-1.45, 0.12, 3.25], "f": "@tossed", "toss": 1}],
            "cam": cam2([0.8, 1.9, 8.2], [-1.1, 0.9, 3.4], 50, [0.2, 1.75, 7.2], [-1.1, 0.85, 3.4], 46),
        },
    )

    # [12] "The dog chewed it happily and hopped in circles."
    sb.add_shot(
        "12", set_name="village-tree-night", subject="dog", shot="three_quarter",
        card="joy: dog bounces joyfully around the bone on the grass",
        figs={
            "hero": {"at": "prev", "facing": 60, "look": "dog"},
            "dog": {"at": "prev", "facing": -35, "look": "hero"},
            **party_cast_figs(),
        },
        acts={
            "dog": [{"kind": "bounce", "f": 0, "len": 38}, {"kind": "nod", "f": 8, "n": 3}],
            "hero": [{"kind": "nod", "f": 10, "n": 2}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "items": [{"item": "bone", "from": [-1.45, 0.12, 3.25], "land": [-1.45, 0.12, 3.25], "f": 0}],
            "bursts": [{"f": 6, "at": [-1.4, 0.95, 3.3], "colors": ["#ffd84d", "#ff8fa3", "#ffffff"], "n": 10, "speed": 1.6}],
            "cam": cam2([-0.8, 1.85, 8.6], [-1.8, 0.72, 3.2], 50, [-1.2, 1.7, 7.8], [-1.8, 0.72, 3.2], 46),
        },
    )

    # [13] "For the first time, the skeleton felt happy too."
    sb.add_shot(
        "13", set_name="village-tree-night", subject="hero", shot="face_closeup",
        card="warmth: skeleton nods softly watching the happy dog",
        figs={
            "hero": {"at": "prev", "facing": 35, "look": "dog"},
            "dog": {"at": "prev", "facing": -40},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "patChest", "f": 6, "len": 24}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "dog": [{"kind": "bounce", "f": 4, "len": 26}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "cam": cam2([0.6, 1.85, 7.0], [-0.8, 1.45, 3.6], 44, [0.3, 1.75, 6.3], [-0.8, 1.45, 3.6], 40),
        },
    )

    # [14] "Then an idea hit him."
    sb.add_shot(
        "14", set_name="village-tree-night", subject="hero", shot="medium",
        card="spark: idea glint pops beside skeleton's skull",
        figs={
            "hero": {"at": "prev", "facing": 10},
            "dog": {"at": "prev", "facing": -35},
            **party_cast_figs(),
        },
        acts={
            "hero": [{"kind": "idea", "f": 6, "len": 22}, {"kind": "expr", "f": 6, "expr": "excited"}],
            "dog": [{"kind": "nod", "f": 6, "n": 2}],
            **party_dance_acts(),
        },
        raw={
            "tethers": leash(),
            "glints": [{"actor": "hero", "f": 6}],
            "worldMarks": [{"at": [-0.8, 2.35, 3.6], "text": "!", "color": "#ffd84d", "scale": 1.15, "from": 6}],
            "cam": cam2([0.5, 1.9, 7.6], [-0.8, 1.35, 3.6], 48, [0.2, 1.8, 6.8], [-0.8, 1.35, 3.6], 44),
        },
    )

    # [15] "He grabbed his bow and hurried back to his cave."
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
        acts={
            "dog": [{"kind": "bounce", "f": 6, "len": 24}],
            **party_dance_acts(),
        },
        props=[{"id": "hero-bow", "item": "bow", "heldBy": "hero"}],
        actions=[{"do": "pickup", "who": "hero", "item": "bow", "f": 4, "from": [-0.25, 0.15, 4.45]}],
        raw={
            "tethers": leash(),
            "cam": cam2([-5.0, 3.1, 20.6], [-5.0, 1.25, 3.9], 68, [-5.6, 2.9, 19.8], [-5.6, 1.25, 3.9], 66),
        },
    )

    # =========================================================================
    # ACT 3 — SKELETON'S CAVE ROOM (16–18)
    # =========================================================================
    # [16] "Inside his room, he popped open his wooden chest."
    sb.add_shot(
        "16", set_name="cave-room", cut=True, subject="hero", shot="three_quarter",
        card="cave chest: skeleton reaches down and swings real chest lid wide open",
        figs={"hero": {"at": CR["hero_at"], "facing": -145, "look": CR["chest_at"]}},
        acts={"hero": [{"kind": "reach", "f": "@open", "len": 16, "target": [0.5, 0.6, -0.5]}]},
        raw={
            "chests": [{"at": [0, 0, -1], "facing": "south", "open": [[0, 0], ["@open", 0.92]]}],
            "cam": cam2([2.4, 2.2, 5.6], [-0.5, 1.0, -0.3], 56, [2.0, 2.0, 5.0], [-0.7, 1.0, -0.2], 54),
        },
    )

    # [17] "It was packed full of spare bones."
    sb.add_shot(
        "17", set_name="cave-room", subject={"at": [0.5, 0.85, -0.5]}, shot="high_angle",
        card="payoff plant: bones glint brightly overflowing inside open chest",
        figs={"hero": {"at": "prev", "facing": -145, "look": CR["chest_at"]}},
        acts={"hero": [{"kind": "bounce", "f": 4, "len": 26}, {"kind": "expr", "f": 4, "expr": "excited"}]},
        raw={
            "chests": [{"at": [0, 0, -1], "facing": "south", "open": [[0, 0.92]]}],
            "items": [
                {"item": "bone", "from": [0.32, 0.62, -0.52], "land": [0.32, 0.62, -0.52], "f": 0},
                {"item": "bone", "from": [0.64, 0.66, -0.46], "land": [0.64, 0.66, -0.46], "f": 0},
                {"item": "bone", "from": [0.48, 0.72, -0.58], "land": [0.48, 0.72, -0.58], "f": 0},
            ],
            "cam": cam2([1.6, 2.3, 5.4], [-0.8, 1.0, -0.3], 60, [1.4, 2.15, 5.1], [-0.85, 0.95, -0.3], 58),
        },
    )

    # [18] "He lifted the heavy chest and carried it straight back."
    sb.add_shot(
        "18", set_name="cave-room", subject="hero", shot="medium",
        card="carry: skeleton walks carrying real wooden chest forward",
        figs={"hero": walk_path([CR["hero_at"], [0.6, 0.0, 2.2]], speed=0.075, facing=-35)},
        acts={"hero": [{"kind": "hold", "f": 0, "len": 50}]},
        raw={
            "blockProps": [
                solid_chest_slide([-0.25, 0.55, 0.55], [1.0, 0.55, 2.55], f=0, len=36, scale=0.82),
            ],
            "items": [{"item": "bone", "from": [-0.25, 1.1, 0.55], "land": [1.0, 1.1, 2.55], "f": 0, "toss": 1}],
            "cam": cam2([2.8, 2.0, 5.8], [-0.2, 1.1, 1.2], 54, [3.2, 1.9, 5.6], [0.6, 1.1, 2.0], 50),
        },
    )

    # =========================================================================
    # ACT 4 — THE GOLEM, DROPPED CHEST, TREE HIDE & 1.3s SILENCE (19–33)
    # =========================================================================
    # [19] "Back near the party, someone big was watching. The golem."
    sb.add_shot(
        "19", set_name="village-party-night", cut=True, subject="golem", shot="low_angle",
        card="threat: towering iron golem turns and watches the chained dog",
        figs={
            "hero": {"at": [-9.5, 0.0, 4.4], "facing": -75},
            "dog": {"at": VP["dog_spot"], "facing": -40},
            "v1": {"at": VP["party_v1"], "facing": 0},
            "v2": {"at": VP["party_v2"], "facing": 0},
            "p1": {"at": VP["party_p1"], "facing": 0},
            "p2": {"at": VP["party_p2"], "facing": 0},
            "golem": {"at": VP["party_golem"], "facing": 85, "look": "dog"},
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 8, "len": 28}],
            "dog": [{"kind": "bounce", "f": 0, "len": 30}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}],
            "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "wave", "f": 2, "len": 34}],
            "p2": [{"kind": "armsUp", "f": 0, "len": 34}],
        },
        raw={
            "tethers": leash(),
            "items": [{"item": "bone", "from": [-1.45, 0.12, 3.25], "land": [-1.45, 0.12, 3.25], "f": 0}],
            "cam": cam2([6.8, 1.8, 8.8], [9.2, 1.8, 3.0], 50, [6.2, 1.75, 7.8], [9.0, 1.8, 3.0], 46),
        },
    )

    # [20] "The golem stared at the dog still chewing that bone."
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

    # [21] "While the crowd kept partying, the golem started patrolling."
    sb.add_shot(
        "21", set_name="village-party-night", subject="golem", shot="wide",
        card="patrol: golem marches heavily west past dancing partygoers",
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
            "blockProps": [solid_chest_slide([-8.5, 0.55, 4.4], [-3.0, 0.55, 4.6], f=0, len=42, scale=0.82)],
            "cam": cam2([5.2, 2.8, 13.8], [6.4, 1.5, 3.6], 60, [4.6, 2.6, 13.2], [5.8, 1.5, 3.6], 58),
        },
    )

    # [22] "Right then, the skeleton tripped and dropped his chest."
    sb.add_shot(
        "22", set_name="village-tree-night", subject="hero", shot="three_quarter",
        card="oops: skeleton trips and chest crashes to the dirt path with dust",
        figs={
            "hero": {"at": [-3.0, 0.0, 4.6], "facing": -20},
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": VP["golem_patrol_r"], "facing": 90},
        },
        acts={
            "hero": [{"kind": "panicJump", "f": 4, "len": 16}, {"kind": "expr", "f": 4, "expr": "shock"}],
            "v1": [{"kind": "bounce", "f": 0, "len": 38}], "v2": [{"kind": "bounce", "f": 4, "len": 38}],
            "p1": [{"kind": "bounce", "f": 2, "len": 38}], "p2": [{"kind": "bounce", "f": 6, "len": 38}],
        },
        raw={
            "tethers": leash(),
            "blockProps": [solid_chest_slide([-2.2, 0.62, 4.6], VP["chest_drop"], f="@dropped", len=10, scale=0.86)],
            "bursts": [{"f": "@dropped", "at": VP["chest_drop"], "colors": ["#a0805a", "#d0c4a4", "#6e563a"], "n": 14, "speed": 2.0}],
            "cam": cam2([-1.4, 2.1, 10.6], [-2.5, 1.0, 4.5], 54, [-1.8, 1.95, 9.8], [-2.6, 1.0, 4.5], 52),
        },
    )

    # [23] "The golem froze and snapped around toward the sound."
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

    # [24] "Nowhere to run, the skeleton ducked behind the tree."
    sb.add_shot(
        "24", set_name="village-tree-night", subject="hero", shot="three_quarter",
        card="hide: skeleton ducks low behind the oak trunk and bush hedge",
        figs={
            "hero": run_path(["prev", [-6.2, 0.0, 4.0], [-6.2, 0.0, 0.9], VP["tree_hide"]], speed=0.18, facing=0),
            "dog": {"at": "prev", "facing": 40},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", VP["golem_patrol_l"]], speed=0.12, facing=90),
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 18, "len": 999}],
            "dog": [{"kind": "nod", "f": 4, "n": 1}],
            "v1": [{"kind": "bounce", "f": 0, "len": 34}], "v2": [{"kind": "bounce", "f": 4, "len": 34}],
            "p1": [{"kind": "nod", "f": 2, "n": 2}], "p2": [{"kind": "nod", "f": 6, "n": 2}],
        },
        raw={
            "tethers": leash(),
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.78]]}],
            "cam": cam2([-13.5, 2.4, 2.0], [-5.2, 1.15, 2.0], 62, [-10.8, 2.1, -0.4], [-4.3, 1.0, 0.6], 58),
        },
    )

    # [25] "Heavy footsteps stopped. The golem peeked behind the tree."
    sb.add_shot(
        "25", set_name="village-tree-night", cut=True, subject="golem", shot="low_angle",
        sub_shots=[
            {"shot": "wide", "subject": "golem", "start": 0, "end": "@golem"},
            {"shot": "low_angle", "subject": "golem", "start": "@golem", "end": "end"},
        ],
        card="tension: golem leans right around the oak trunk peering behind it",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},  # climbed up out of sight!
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", VP["golem_peek"]], speed=0.10, facing=115, look=VP["tree_hide"]),
        },
        acts={
            "golem": [{"kind": "doubleTake", "f": 20, "len": 26}, {"kind": "headShake", "f": 46, "len": 24}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 30}],
        },
        raw={
            "tethers": leash(),
            "tags": ["airborne:hero@0-999"],
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.78]]}],
            "cam": [
                {"f": 0, "pos": [-7.2, 2.2, -3.4], "look": [-2.8, 1.5, 1.2], "fov": 56, "ease": "inOut"},
                {"f": "@golem", "pos": [-6.6, 2.05, -2.7], "look": [-2.8, 1.48, 1.2], "fov": 53, "ease": "inOut"},
                {"f": "end", "pos": [-6.0, 1.95, -2.1], "look": [-2.6, 1.45, 1.25], "fov": 50, "ease": "inOut"},
            ],
        },
    )

    # [26] (1.3s dead silence before!) "Nothing."
    sb.add_shot(
        "26", set_name="village-tree-night", subject={"at": [-4.2, 0.9, 0.4]}, shot="medium",
        card="silence hold: completely empty space behind the oak tree",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 120, "look": VP["tree_hide"]},
        },
        acts={"golem": [{"kind": "headShake", "f": 8, "len": 24}]},
        raw={
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "empty_beat"],
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.78]]}],
            "cam": cam2([-7.8, 1.85, -1.8], [-3.4, 1.0, 0.8], 52, [-7.2, 1.75, -1.4], [-3.5, 0.95, 0.7], 48),
        },
    )

    # [27] "Only a wooden chest overflowing with bones."
    sb.add_shot(
        "27", set_name="village-tree-night", subject={"at": [-0.5, 0.55, 4.5]}, shot="high_angle",
        card="misdirect: open wooden chest full of bones sits innocently on grass",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": -20},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": -35, "look": [-0.5, 0.4, 4.5]},
        },
        acts={"golem": [{"kind": "nod", "f": 10, "n": 1}]},
        raw={
            "tethers": leash(),
            "tags": ["airborne:hero@0-999", "ignore:hero"],
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.9]]}],
            "items": [
                {"item": "bone", "from": [-0.65, 0.56, 4.48], "land": [-0.65, 0.56, 4.48], "f": 0},
                {"item": "bone", "from": [-0.35, 0.62, 4.42], "land": [-0.35, 0.62, 4.42], "f": 0},
                {"item": "bone", "from": [-0.85, 0.12, 5.0], "land": [-0.85, 0.12, 5.0], "f": 0},
            ],
            "cam": cam2([2.0, 2.2, 9.0], [-0.4, 0.9, 4.4], 50, [1.8, 2.05, 8.6], [-0.4, 0.92, 4.4], 49),
        },
    )

    # [28] "The golem shrugged it off and walked happily back to the party."
    sb.add_shot(
        "28", set_name="village-party-night", subject="golem", shot="wide",
        card="relief: golem shrugs and walks south of campfire back east to dancing party",
        figs={
            "hero": {"at": VP["tree_perch"], "facing": 0},
            "dog": {"at": "prev", "facing": -35},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": walk_path(["prev", [1.0, 0.0, 4.6], [8.8, 0.0, 4.6], VP["party_golem"]], speed=0.14, facing=-90),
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
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.9]]}],
            "cam": cam2([-0.8, 3.0, 16.4], [-1.2, 1.5, 2.6], 62, [7.6, 2.9, 16.4], [8.4, 1.5, 3.6], 60),
        },
    )

    # [29] "Above his head, the skeleton had climbed high into the tree." — TILT UP!
    sb.add_shot(
        "29", set_name="village-tree-night", subject="hero", shot="low_angle",
        card="reveal tilt-up: camera pans from oak trunk base UP to skeleton perched on canopy!",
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
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.9]]}],
            # Iconic tilt-up straight up to hero perched clearly on y=5.0 oak canopy (clear of leaf edge!)
            "cam": cam2([-1.4, 3.0, 12.6], [-3.5, 4.2, 2.5], 54, [-1.8, 4.6, 11.2], [-3.5, 5.7, 2.5], 48),
        },
    )

    # [30] "He hopped back down and tossed the dog another bone."
    sb.add_shot(
        "30", set_name="village-tree-night", cut=True, subject="two:hero,dog", shot="three_quarter",
        card="kindness: skeleton lands safely and tosses another bone to dog",
        figs={
            "hero": {"at": VP["tree_front"], "facing": -35, "look": "dog"},
            "dog": {"at": "prev", "facing": 40, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "present", "f": "@tossed", "len": 20, "target": VP["dog_spot"]}],
            "dog": [{"kind": "bounce", "f": "@tossed", "len": 22}],
            "v1": [{"kind": "bounce", "f": 0, "len": 30}], "v2": [{"kind": "bounce", "f": 4, "len": 30}],
            "p1": [{"kind": "nod", "f": 2, "n": 2}], "p2": [{"kind": "nod", "f": 6, "n": 2}],
        },
        props=[{"id": "bone-two", "item": "bone", "heldBy": "hero"}],
        raw={
            "tethers": leash(),
            "held": {"hero": [{"f": 0, "item": "bone-two"}, {"f": "@tossed", "item": None}]},
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.9]]}],
            "items": [{"item": "bone", "from": [-2.0, 1.0, 4.0], "land": [-1.8, 0.12, 3.1], "f": "@tossed", "toss": 1}],
            "cam": cam2([0.4, 1.9, 8.8], [-1.9, 0.95, 3.5], 50, [-0.1, 1.75, 7.8], [-1.9, 0.9, 3.5], 46),
        },
    )

    # [31] "The dog wanted more, so he poured out a whole pile."
    sb.add_shot(
        "31", set_name="village-tree-night", subject="two:hero,dog", shot="medium",
        card="generosity: skeleton tosses a shower of bones around the delighted dog",
        figs={
            "hero": {"at": "prev", "facing": -35, "look": "dog"},
            "dog": {"at": "prev", "facing": 40, "look": "hero"},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "throw", "f": 4, "len": 16}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "dog": [{"kind": "bounce", "f": 0, "len": 40}, {"kind": "nod", "f": 6, "n": 3}],
        },
        raw={
            "tethers": leash(),
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.9]]}],
            "items": [
                {"item": "bone", "from": [-1.0, 0.8, 4.3], "land": [-1.9, 0.12, 3.2], "f": 4, "toss": 1},
                {"item": "bone", "from": [-1.0, 0.8, 4.3], "land": [-1.6, 0.12, 2.8], "f": 9, "toss": 1},
                {"item": "bone", "from": [-1.0, 0.8, 4.3], "land": [-2.2, 0.12, 3.0], "f": 14, "toss": 1},
                {"item": "bone", "from": [-1.0, 0.8, 4.3], "land": [-1.4, 0.12, 3.3], "f": 19, "toss": 1},
            ],
            "bursts": [{"f": 18, "at": [-1.8, 0.8, 3.0], "colors": ["#ffffff", "#ffd84d", "#ff8fa3"], "n": 12, "speed": 1.6}],
            "cam": cam2([0.4, 2.1, 10.6], [-2.1, 0.95, 3.4], 54, [-0.4, 1.9, 9.6], [-2.2, 0.9, 3.4], 50),
        },
    )

    # [32] "Then he saw the chain, the hungry dog, and the crowd ignoring it."
    sb.add_shot(
        "32", set_name="village-party-night", subject={"targets": ["hero", "dog", "v1", "p1"], "pad": 1.4},
        shot="wide",
        card="contrast: foreground chained dog vs glowing carefree party behind",
        figs={
            "hero": {"at": "prev", "facing": -55, "look": VP["campfire"]},
            "dog": {"at": "prev", "facing": 0},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 8, "len": 30}, {"kind": "expr", "f": 8, "expr": "sad"}],
            "dog": [{"kind": "headDrop", "f": 0, "len": 30}],
            "v1": [{"kind": "bounce", "f": 0, "len": 40}], "v2": [{"kind": "bounce", "f": 4, "len": 40}],
            "p1": [{"kind": "wave", "f": 2, "len": 38}], "p2": [{"kind": "armsUp", "f": 0, "len": 38}],
        },
        raw={
            "tethers": leash(),
            "bursts": party_confetti(),
            "worldMarks": party_notes(),
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.9]]}],
            "cam": cam2([0.6, 3.2, 18.4], [0.4, 1.25, 2.8], 64, [0.4, 3.0, 17.4], [0.4, 1.25, 2.8], 62),
        },
    )

    # [33] "He made a quiet decision."
    sb.add_shot(
        "33", set_name="village-tree-night", subject="hero", shot="face_closeup",
        card="resolve: close portrait of skeleton stepping firmly toward the chain",
        figs={
            "hero": {"at": "prev", "facing": 65, "look": [-3.5, 0.9, 2.5]},
            "dog": {"at": "prev", "facing": 30},
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 40},
        },
        acts={
            "hero": [{"kind": "nod", "f": 10, "n": 1}, {"kind": "expr", "f": 8, "expr": "neutral"}],
            "dog": [{"kind": "lookUp", "f": 6, "len": 22}],
        },
        raw={
            "tethers": leash(),
            "chests": [{"at": [-1, 0, 4], "facing": "south", "open": [[0, 0.9]]}],
            "cam": cam2([-4.6, 1.9, 7.6], [-2.2, 1.45, 4.0], 46, [-4.2, 1.82, 7.0], [-2.2, 1.45, 4.1], 42),
        },
    )

    # =========================================================================
    # ACT 5 — SUNRISE SLEEPY TOWN + GOLEM STUCK ON TREE + LEASH GONE -> BLACK
    # =========================================================================
    # [34] "By sunrise, everyone crashed asleep — even the golem stuck in a tree."
    sb.add_shot(
        "34", set_name="village-dawn-sleep", cut=True,
        subject={"targets": ["v1", "v2", "p1", "p2", "golem"], "pad": 1.6},
        shot="establishing",
        card="dawn comedy payoff: villagers passed out flat, golem stuck on oak tree!",
        figs={
            "v1": {"at": DS["party_v1"], "facing": 20},
            "v2": {"at": DS["party_v2"], "facing": -30},
            "p1": {"at": DS["party_p1"], "facing": 45},
            "p2": {"at": DS["party_p2"], "facing": -20},
            "golem": {"at": DS["tree_perch"], "facing": 0},
        },
        acts={
            "v1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v1"][0] - 0.6, 0.0, DS["party_v1"][2]], "to": [DS["party_v1"][0] + 0.8, 0.0, DS["party_v1"][2]]}],
            "v2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v2"][0] - 0.6, 0.0, DS["party_v2"][2]], "to": [DS["party_v2"][0] + 0.8, 0.0, DS["party_v2"][2]]}],
            "p1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p1"][0] - 0.5, 0.0, DS["party_p1"][2]], "to": [DS["party_p1"][0] + 0.7, 0.0, DS["party_p1"][2]]}],
            "p2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p2"][0] - 0.5, 0.0, DS["party_p2"][2]], "to": [DS["party_p2"][0] + 0.7, 0.0, DS["party_p2"][2]]}],
            "golem": [{"kind": "shrug", "f": 10, "len": 28}, {"kind": "headShake", "f": 32, "len": 24}],
        },
        raw={
            "tags": ["airborne:golem@0-999"],
            "cam": cam2([2.0, 4.6, 21.4], [2.0, 3.0, 2.6], 68, [1.8, 4.2, 20.4], [2.0, 2.8, 2.6], 66),
        },
    )

    # [35] "On the tree where the dog leash used to hang..."
    sb.add_shot(
        "35", set_name="village-dawn-sleep", subject={"at": [-3.5, 1.0, 3.15]}, shot="medium",
        card="callback: slow push onto the bare oak trunk — dog and chain nowhere to be seen",
        figs={
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 0},
        },
        acts={
            "v1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v1"][0] - 0.6, 0.0, DS["party_v1"][2]], "to": [DS["party_v1"][0] + 0.8, 0.0, DS["party_v1"][2]]}],
            "v2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v2"][0] - 0.6, 0.0, DS["party_v2"][2]], "to": [DS["party_v2"][0] + 0.8, 0.0, DS["party_v2"][2]]}],
            "p1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p1"][0] - 0.5, 0.0, DS["party_p1"][2]], "to": [DS["party_p1"][0] + 0.7, 0.0, DS["party_p1"][2]]}],
            "p2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p2"][0] - 0.5, 0.0, DS["party_p2"][2]], "to": [DS["party_p2"][0] + 0.7, 0.0, DS["party_p2"][2]]}],
            "golem": [{"kind": "headShake", "f": 6, "len": 26}],
        },
        raw={
            "tags": ["airborne:golem@0-999", "empty_beat", "ignore:v1", "ignore:v2", "ignore:p1", "ignore:p2", "ignore:golem"],
            "cam": cam2([-1.8, 1.65, 8.8], [-3.5, 1.05, 3.15], 48, [-2.4, 1.45, 7.0], [-3.5, 0.95, 3.15], 42),
        },
    )

    # [36] "It was gone." -> smooth fadeBlack!
    sb.add_shot(
        "36", set_name="village-dawn-sleep", subject={"at": [-3.5, 0.9, 3.15]}, shot="closeup",
        card="ending: hold on empty sunlit tree trunk, fade smoothly to black",
        figs={
            "v1": {"at": "prev"}, "v2": {"at": "prev"}, "p1": {"at": "prev"}, "p2": {"at": "prev"},
            "golem": {"at": "prev", "facing": 0},
        },
        acts={
            "v1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v1"][0] - 0.6, 0.0, DS["party_v1"][2]], "to": [DS["party_v1"][0] + 0.8, 0.0, DS["party_v1"][2]]}],
            "v2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_v2"][0] - 0.6, 0.0, DS["party_v2"][2]], "to": [DS["party_v2"][0] + 0.8, 0.0, DS["party_v2"][2]]}],
            "p1": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p1"][0] - 0.5, 0.0, DS["party_p1"][2]], "to": [DS["party_p1"][0] + 0.7, 0.0, DS["party_p1"][2]]}],
            "p2": [{"kind": "bed", "f": -10, "ein": 0, "target": [DS["party_p2"][0] - 0.5, 0.0, DS["party_p2"][2]], "to": [DS["party_p2"][0] + 0.7, 0.0, DS["party_p2"][2]]}],
        },
        raw={
            "tags": ["airborne:golem@0-999", "empty_beat", "ignore:v1", "ignore:v2", "ignore:p1", "ignore:p2", "ignore:golem"],
            # Real empty lead slips gently off the bare oak trunk right on "gone", then fades smoothly to black!
            "items": [{"item": "lead", "from": [-3.5, 0.9, 3.15], "land": [-3.5, 0.08, 3.45], "f": "@gone", "toss": 1}],
            "tethers": [{"from": [-3.5, 0.9, 3.1], "to": [-3.5, 0.35, 3.5], "yOffset": 0.0, "links": 5, "color": "#9aa3b2", "glow": [[0, 0.7], ["@gone", 0.0]]}],
            "fadeBlack": [[0, 0], ["@gone", 0], ["end", 1]],
            "cam": cam2([-2.4, 1.45, 7.0], [-3.5, 0.95, 3.15], 42, [-2.7, 1.3, 6.2], [-3.5, 0.9, 3.15], 40),
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
