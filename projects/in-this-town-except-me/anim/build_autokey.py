#!/usr/bin/env python3
"""
Remastered 32-shot kinetic animation & Shot Cards for in-this-town-except-me (`in-this-town`).
Fixes ALL statue acting, flat side-shot spam, disappearing villagers, and fake floating 2D helmet props:
  - Uses real 3D ArmorCue iron helmet on kid (`01..23`), physically knocked off in `24` (`items` + `tier: none`),
    bare green zombie face in `25..28`, picked up & restored in `29` (`items` + `tier: iron`), then gifted red poppy in `30`.
  - Persistent village cast across village-day (`01..20`) and village-night (`21..32`) with ONLY 1 cut (`20->21`).
  - Varied 3D camera choreography (low_angle, lead_front, reaction_closeup, ots_left/right, dutch, ecu_eye, dolly_zoom).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

CAST = {
    "golem": {"mob": "iron_golem", "h": 2.7},
    "kid": {"mob": "zombie_villager", "overlays": ["type/plains", "profession/nitwit"], "baby": True, "h": 1.0},
    "mum": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "elder": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "k1": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "k2": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "k3": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "pill1": {"mob": "pillager", "h": 1.95},
    "pill2": {"mob": "pillager", "h": 1.95},
}

HELMET_ON = {"kid": [{"f": 0, "tier": "iron", "pieces": ["helmet"]}]}
HELMET_OFF = {"kid": [{"f": 0, "tier": "none"}]}


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    _spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="village-day")

    # 01 HOOK: Low angle looming contrast as golem hands k1 a poppy in background while helmeted kid walks toward camera
    sb.add_shot(
        "01",
        set_name="village-day",
        subject="kid",
        shot="low_angle",
        azimuth=-16,
        azimuth_to=10,
        card="Purpose=Immediate visual hook: every kid gets a flower except helmeted kid | Size=Low Angle | Action=kid walks forward sadly facing camera while golem gifts k1 behind",
        figs={
            "kid": {"walk": {"via": [[-1.0, 0.0, 3.2], [-0.8, 0.0, 4.0]], "start": 0, "speed": 0.08}, "facing": -10, "look": "cam"},
            "golem": {"walk": {"via": [[0.4, 0.0, 2.0], [1.0, 0.0, 2.4]], "start": 4, "speed": 0.06}, "facing": -25, "look": "k1"},
            "k1": {"at": [2.2, 0.0, 2.4], "facing": 45, "look": "golem"},
            "k2": {"at": [2.8, 0.0, 1.4], "facing": 40, "look": "golem"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": -20, "look": "golem"},
            "mum": {"at": [-4.4, 0.0, 2.8], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "present", "f": 18, "len": 28, "target": [2.2, 0.9, 2.4]}],
            "k1": [{"kind": "bounce", "f": 24, "len": 28}, {"kind": "expr", "f": 20, "expr": "happy"}],
            "kid": [{"kind": "headDrop", "f": "@except"}, {"kind": "expr", "f": "@except", "expr": "worried"}],
        },
        raw={"armor": HELMET_ON, "held": {"golem": [{"f": 0, "item": "poppy"}]}},
    )

    # 02 MORNING PATROL: Depth 2-shot showing golem reaching red poppy right to k1 in 9:16 frame
    sb.add_shot(
        "02",
        set_name="village-day",
        subject="two:golem,k1",
        shot="two_shot",
        fov=52,
        azimuth=-16,
        azimuth_to=12,
        card="Purpose=Kinetic morning patrol energy keeping golem & k1 both in 9:16 frame | Size=2-Shot | Action=golem strides down cobblestone street gifting poppy to k1",
        figs={
            "golem": {"walk": {"via": [[0.6, 0.0, 2.0], [0.6, 0.0, 3.4]], "start": 0, "speed": 0.07}, "facing": 6, "look": "cam"},
            "k1": {"walk": {"via": [[2.0, 0.0, 2.6], [1.6, 0.0, 4.0]], "start": 4, "speed": 0.07}, "facing": 24, "look": "golem"},
            "k2": {"at": [3.0, 0.0, 2.2], "facing": 35, "look": "golem"},
            "k3": {"at": [2.0, 0.0, 1.4], "facing": -15, "look": "golem"},
            "kid": {"at": [-2.4, 0.0, 3.8], "facing": -20, "look": "golem"},
            "mum": {"at": [-4.4, 0.0, 2.8], "facing": -20, "look": "golem"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -12, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "present", "f": "@gets", "len": 24, "target": [1.6, 0.8, 4.0]}],
            "k1": [{"kind": "bounce", "f": "@gets", "len": 20}, {"kind": "expr", "f": "@gets", "expr": "happy"}],
            "kid": [{"kind": "expr", "f": 10, "expr": "sad"}],
        },
        raw={"armor": HELMET_ON, "held": {"golem": [{"f": 0, "item": "poppy"}], "k1": [{"f": "@gets", "item": "poppy"}]}},
    )

    # 03 NOT ME: Tight sad reaction closeup on helmeted kid as golem passes behind
    sb.add_shot(
        "03",
        set_name="village-day",
        subject="kid",
        shot="reaction_closeup",
        azimuth=-16,
        azimuth_to=10,
        card="Purpose=Emotional isolation beat | Size=Reaction CU | Action=kid shakes head & shrugs wistfully toward lens",
        figs={
            "kid": {"at": [-1.8, 0.0, 4.2], "facing": 8, "look": "cam"},
            "golem": {"walk": {"via": [[0.8, 0.0, 4.2], [1.2, 0.0, 2.4]], "start": 0, "speed": 0.07}, "facing": 160, "look": "k2"},
            "k1": {"at": [2.4, 0.0, 2.4], "facing": 30, "look": "golem"},
            "k2": {"at": [3.0, 0.0, 1.8], "facing": 25, "look": "golem"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 10, "look": "golem"},
            "mum": {"at": [-4.4, 0.0, 2.8], "facing": -20, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -12, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "headShake", "f": 6}, {"kind": "shrug", "f": "@never"}, {"kind": "expr", "f": 4, "expr": "sad"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 04 SKIPPED MY HOUSE: Three-quarter depth shot keeping kid front-left + golem right inside 9:16 frame
    sb.add_shot(
        "04",
        set_name="village-day",
        subject="two:kid,golem",
        shot="three_quarter",
        fov=54,
        azimuth=-16,
        azimuth_to=12,
        card="Purpose=Show physical distance keeping both kid & skipped golem inside 9:16 frame | Size=3/4 2-Shot | Action=kid points forward toward golem & k1 across courtyard",
        figs={
            "kid": {"walk": {"via": [[-1.8, 0.0, 2.0], [-1.0, 0.0, 2.6]], "start": 0, "speed": 0.08}, "facing": -48, "look": "golem"},
            "golem": {"walk": {"via": [[1.0, 0.0, 3.2], [1.4, 0.0, 3.4]], "start": 10, "speed": 0.05}, "facing": -25, "look": "k1"},
            "k1": {"at": [2.2, 0.0, 3.6], "facing": 45, "look": "golem"},
            "k2": {"at": [3.0, 0.0, 2.0], "facing": 40, "look": "golem"},
            "k3": {"at": [1.6, 0.0, 1.2], "facing": 10, "look": "golem"},
            "mum": {"at": [-4.4, 0.0, 2.6], "facing": -20, "look": "kid"},
            "elder": {"at": [-2.6, 0.0, 1.0], "facing": -18, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "point", "f": "@skipped", "target": [1.4, 1.4, 3.4], "len": 32}, {"kind": "headDrop", "f": "@skipped+28"}],
            "mum": [{"kind": "talk", "f": 18, "len": 32}, {"kind": "expr", "f": 14, "expr": "worried"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 05 WATCHING ALL NIGHT: Front-facing eerie low-angle Dutch vigil outside kid's twilight window
    sb.add_shot(
        "05",
        set_name="village-day",
        subject="golem",
        shot="low_angle",
        azimuth=-16,
        azimuth_to=12,
        roll=-6,
        roll_to=3,
        card="Purpose=Eerie dusk vigil from golem's towering front face | Size=Low Angle Dutch | Action=golem stands outside window facing lens while kid peeks nervously",
        figs={
            "golem": {"walk": {"via": [[-1.0, 0.0, 3.6], [-0.6, 0.0, 4.2]], "start": 0, "speed": 0.06}, "facing": 8, "look": "cam"},
            "kid": {"at": [-2.6, 0.0, 3.2], "facing": -20, "look": "golem"},
            "mum": {"at": [-4.6, 0.0, 2.2], "facing": -15, "look": "golem"},
            "elder": {"at": [-2.0, 0.0, 1.0], "facing": 24, "look": "golem"},
            "k1": {"at": [2.2, 0.0, 1.8], "facing": 35, "look": "golem"},
            "k2": {"at": [2.8, 0.0, 2.4], "facing": 42, "look": "golem"},
            "k3": {"at": [1.4, 0.0, 1.2], "facing": 20, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "lookUp", "f": "@watching", "len": 32}],
            "kid": [{"kind": "peek", "f": "@watching", "len": 28}, {"kind": "expr", "f": 10, "expr": "worried"}],
        },
        raw={"armor": HELMET_ON, "cycle": [[0, 0.36], [56, 0.42]]},
    )

    # 06 OUR SMALL TOWN: High angle cobblestone sweep down oak houses & glowing lanterns
    sb.add_shot(
        "06",
        set_name="village-day",
        subject="kid",
        shot="high_angle",
        fov=56,
        elevation=28,
        elevation_to=22,
        azimuth=-18,
        azimuth_to=14,
        card="Purpose=Establish lively sunlit cobblestone town without stopping action | Size=High Angle | Action=kid walks down street glancing at glowing lanterns & playing kids",
        figs={
            "kid": {"walk": {"via": [[-3.2, 0.0, 3.4], [-0.4, 0.0, 4.2]], "start": 0, "speed": 0.08}, "facing": -18, "look": "cam"},
            "golem": {"at": [0.4, 0.0, 1.4], "facing": 0, "look": "kid"},
            "k1": {"walk": {"via": [[2.8, 0.0, 1.8], [1.6, 0.0, 3.2]], "start": 4, "speed": 0.08}, "facing": 35, "look": "kid"},
            "k2": {"at": [2.6, 0.0, 2.4], "facing": 25, "look": "k1"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 15, "look": "golem"},
            "mum": {"at": [-4.4, 0.0, 2.6], "facing": -20, "look": "kid"},
            "elder": {"at": [-2.6, 0.0, 1.2], "facing": -10, "look": "golem"},
        },
        acts={
            "kid": [{"kind": "lookUp", "f": "@lanterns", "len": 36}, {"kind": "expr", "f": 6, "expr": "neutral"}],
            "k1": [{"kind": "bounce", "f": 24, "len": 28}],
        },
        raw={"armor": HELMET_ON, "cycle": [[0, 0.0]]},
    )

    # 07 FARMER, CLERIC, GOLEM: OTS Right past kid toward patrolling golem with wheat & potions behind
    sb.add_shot(
        "07",
        set_name="village-day",
        subject="golem",
        shot="ots_right",
        azimuth=-24,
        azimuth_to=-8,
        card="Purpose=Show town roles around plaza | Size=OTS Right | Action=golem patrols armsCrossed with villagers working behind",
        figs={
            "golem": {"walk": {"via": [[0.4, 0.0, 1.4], [1.2, 0.0, 2.8]], "start": 0, "speed": 0.06}, "facing": 12, "look": "cam"},
            "kid": {"at": [-1.2, 0.0, 3.8], "facing": -28, "look": "golem"},
            "k1": {"at": [2.2, 0.0, 3.0], "facing": 35, "look": "golem"},
            "k2": {"at": [2.8, 0.0, 2.0], "facing": 25, "look": "golem"},
            "k3": {"at": [1.6, 0.0, 1.2], "facing": 10, "look": "golem"},
            "mum": {"at": [-4.4, 0.0, 2.6], "facing": -20, "look": "golem"},
            "elder": {"at": [-2.4, 0.0, 1.0], "facing": -15, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "armsCrossed", "f": "@safe", "len": 40}, {"kind": "nod", "f": "@safe+8"}],
            "kid": [{"kind": "nod", "f": 28}, {"kind": "expr", "f": 12, "expr": "happy"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 08 PRETTY GOOD LIFE: Quick warm 2-shot of kid & k1 grinning together
    sb.add_shot(
        "08",
        set_name="village-day",
        subject="two:kid,k1",
        shot="two_shot",
        azimuth=16,
        azimuth_to=4,
        card="Purpose=Warm town beat before longing returns | Size=2-Shot | Action=kid nods warmly while k1 waves & bounces",
        figs={
            "kid": {"at": [-0.8, 0.0, 3.6], "facing": -18, "look": "k1"},
            "k1": {"at": [0.9, 0.0, 3.4], "facing": 18, "look": "kid"},
            "golem": {"at": [1.2, 0.0, 1.4], "facing": 10, "look": "kid"},
            "k2": {"at": [2.4, 0.0, 2.0], "facing": 25, "look": "k1"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 15, "look": "k1"},
            "mum": {"at": [-4.4, 0.0, 2.6], "facing": -20, "look": "kid"},
            "elder": {"at": [-2.4, 0.0, 1.0], "facing": -10, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "nod", "f": "@good", "n": 2}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "k1": [{"kind": "wave", "f": 6, "len": 22}, {"kind": "expr", "f": 4, "expr": "excited"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 09 WHY NOT ME?: Face closeup push-in onto kid gripping head in nagging doubt
    sb.add_shot(
        "09",
        set_name="village-day",
        subject="face:kid",
        shot="face_closeup",
        azimuth=-16,
        azimuth_to=-4,
        card="Purpose=Internal obsession hook | Size=Face CU | Action=kid steps forward holding head & shrugs at why",
        figs={
            "kid": {"walk": {"via": [[-0.8, 0.0, 3.6], [-0.4, 0.0, 4.4]], "start": 0, "speed": 0.07}, "facing": 8, "look": "cam"},
            "golem": {"at": [1.4, 0.0, 1.6], "facing": 12, "look": "kid"},
            "k1": {"at": [2.2, 0.0, 2.6], "facing": 25, "look": "kid"},
            "k2": {"at": [2.8, 0.0, 2.0], "facing": 25, "look": "kid"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 15, "look": "kid"},
            "mum": {"at": [-4.4, 0.0, 2.6], "facing": -20, "look": "kid"},
            "elder": {"at": [-2.4, 0.0, 1.0], "facing": -10, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "headGrab", "f": 18, "len": 28}, {"kind": "shrug", "f": "@why"}, {"kind": "expr", "f": 20, "expr": "worried"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 10 MUM & CLERIC EXCUSES: 2-shot keeping mum & kid together in 9:16 as mum reassures kid
    sb.add_shot(
        "10",
        set_name="village-day",
        subject="two:mum,kid",
        shot="two_shot",
        fov=50,
        azimuth=-16,
        azimuth_to=14,
        card="Purpose=Villagers brush off warning signs with both mum & kid visible | Size=2-Shot | Action=mum steps in talking reassuringly beside kid",
        figs={
            "mum": {"walk": {"via": [[-3.6, 0.0, 2.8], [-2.2, 0.0, 3.6]], "start": 0, "speed": 0.08}, "facing": -18, "look": "cam"},
            "kid": {"at": [-3.6, 0.0, 3.8], "facing": -24, "look": "mum"},
            "elder": {"at": [-1.4, 0.0, 1.2], "facing": 15, "look": "mum"},
            "golem": {"at": [1.6, 0.0, 1.8], "facing": 15, "look": "mum"},
            "k1": {"at": [2.4, 0.0, 2.8], "facing": 30, "look": "mum"},
            "k2": {"at": [2.8, 0.0, 1.8], "facing": 25, "look": "mum"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 15, "look": "mum"},
        },
        acts={
            "mum": [{"kind": "talk", "f": 14, "len": 46}, {"kind": "wave", "f": "@busy", "len": 24}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "kid": [{"kind": "headDrop", "f": "@busy+20"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 11 WANTED IT MORE: Front low angle resolve as kid strides toward lens reaching out excitedly
    sb.add_shot(
        "11",
        set_name="village-day",
        subject="kid",
        shot="low_angle",
        azimuth=-16,
        azimuth_to=10,
        card="Purpose=Desire intensifies facing camera | Size=Low Angle | Action=kid steps forward determinedly reaching toward camera",
        figs={
            "kid": {"walk": {"via": [[-2.0, 0.0, 3.4], [-1.2, 0.0, 4.4]], "start": 0, "speed": 0.11}, "facing": -10, "look": "cam"},
            "golem": {"at": [1.4, 0.0, 2.2], "facing": 28, "look": "kid"},
            "mum": {"at": [-3.4, 0.0, 2.6], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.0, 0.0, 1.2], "facing": -10, "look": "kid"},
            "k1": {"at": [2.4, 0.0, 2.6], "facing": 35, "look": "kid"},
            "k2": {"at": [3.0, 0.0, 1.8], "facing": 30, "look": "kid"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 20, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": "@flower", "target": [0.2, 1.2, 4.8], "len": 26}, {"kind": "expr", "f": 10, "expr": "angry"}],
        },
        raw={"armor": HELMET_ON, "held": {"golem": [{"f": 0, "item": "poppy"}]}},
    )

    # 12 STARING AT HELMET: Two-shot/3/4 tension as golem catches kid's helmet & turns away worried
    sb.add_shot(
        "12",
        set_name="village-day",
        subject="two:golem,kid",
        shot="two_shot",
        fov=52,
        azimuth=-16,
        azimuth_to=10,
        card="Purpose=Plant clue on iron helmet with both visible | Size=2-Shot | Action=golem stares closely down at kid's helmet then shakes head away",
        figs={
            "golem": {"walk": {"via": [[1.2, 0.0, 2.4], [0.6, 0.0, 3.0]], "start": 0, "speed": 0.06}, "facing": 22, "look": "kid"},
            "kid": {"at": [-1.2, 0.0, 4.2], "facing": -25, "look": "golem"},
            "mum": {"at": [-3.6, 0.0, 2.6], "facing": -25, "look": "golem"},
            "elder": {"at": [-2.0, 0.0, 1.2], "facing": -15, "look": "golem"},
            "k1": {"at": [2.4, 0.0, 2.6], "facing": 35, "look": "golem"},
            "k2": {"at": [3.0, 0.0, 1.8], "facing": 30, "look": "golem"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 20, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "doubleTake", "f": 18}, {"kind": "headShake", "f": "@turn"}, {"kind": "expr", "f": "@turn", "expr": "worried"}],
            "kid": [{"kind": "lookUp", "f": 12, "len": 30}, {"kind": "expr", "f": 16, "expr": "worried"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 13 NEVER TAKE HELMET OFF: Tight two-shot crouch warning keeping both mum & kid clearly framed
    sb.add_shot(
        "13",
        set_name="village-day",
        subject="two:mum,kid",
        shot="reaction_closeup",
        fov=48,
        azimuth=-18,
        azimuth_to=12,
        card="Purpose=Show mum's strict secret rule on helmet | Size=2-Shot on mum & kid | Action=mum rushes forward crouching & pointing firmly at kid's helmet",
        figs={
            "mum": {"walk": {"via": [[-3.2, 0.0, 2.8], [-2.2, 0.0, 3.8]], "start": 0, "speed": 0.08}, "facing": -22, "look": "kid"},
            "kid": {"at": [-0.8, 0.0, 4.2], "facing": 24, "look": "mum"},
            "golem": {"at": [1.2, 0.0, 2.2], "facing": 20, "look": "mum"},
            "elder": {"at": [-2.0, 0.0, 1.2], "facing": -10, "look": "mum"},
            "k1": {"at": [2.4, 0.0, 2.6], "facing": 30, "look": "mum"},
            "k2": {"at": [3.0, 0.0, 1.8], "facing": 25, "look": "mum"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 15, "look": "mum"},
        },
        acts={
            "mum": [{"kind": "crouch", "f": 16, "len": 44, "n": 2}, {"kind": "point", "f": "@helmet", "target": [-0.8, 0.9, 4.2], "len": 28}, {"kind": "headShake", "f": "@never"}, {"kind": "expr", "f": 12, "expr": "worried"}],
            "kid": [{"kind": "nod", "f": "@never"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 14 ELDER'S CRYPTIC HINT: Front 3/4 on oldest villager walking forward speaking warning into camera
    sb.add_shot(
        "14",
        set_name="village-day",
        subject="elder",
        shot="three_quarter",
        azimuth=-18,
        azimuth_to=12,
        card="Purpose=Foreshadow golem's hidden sight directly to viewer | Size=3/4 on elder | Action=elder walks forward talking & gestures behind toward golem",
        figs={
            "elder": {"walk": {"via": [[-1.6, 0.0, 2.0], [-0.8, 0.0, 3.2]], "start": 0, "speed": 0.06}, "facing": -8, "look": "cam"},
            "kid": {"at": [-1.8, 0.0, 4.0], "facing": -20, "look": "elder"},
            "mum": {"at": [-3.6, 0.0, 3.2], "facing": -30, "look": "elder"},
            "golem": {"at": [1.4, 0.0, 2.0], "facing": 18, "look": "elder"},
            "k1": {"at": [2.4, 0.0, 2.6], "facing": 30, "look": "elder"},
            "k2": {"at": [3.0, 0.0, 1.8], "facing": 25, "look": "elder"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 15, "look": "elder"},
        },
        acts={
            "elder": [{"kind": "point", "f": 22, "target": [1.4, 1.5, 2.0], "len": 26}, {"kind": "talk", "f": 18, "len": 38}, {"kind": "expr", "f": 14, "expr": "worried"}],
            "kid": [{"kind": "lookUp", "f": "@walked", "len": 26}],
        },
        raw={"armor": HELMET_ON},
    )

    # 15 DECIDED TO MAKE HIM LIKE ME: Energetic low angle hero pose with iron_ingot glint!
    sb.add_shot(
        "15",
        set_name="village-day",
        subject="kid",
        shot="low_angle",
        azimuth=20,
        azimuth_to=6,
        card="Purpose=Active turning point — kid launches kindness campaign | Size=Low Angle | Action=kid holds iron ingot up excitedly",
        figs={
            "kid": {"at": [-0.8, 0.0, 4.2], "facing": -10, "look": "cam"},
            "golem": {"at": [1.4, 0.0, 2.0], "facing": 18, "look": "kid"},
            "mum": {"at": [-3.6, 0.0, 2.8], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.4, 0.0, 2.2], "facing": -20, "look": "kid"},
            "k1": {"at": [2.4, 0.0, 2.6], "facing": 30, "look": "kid"},
            "k2": {"at": [3.0, 0.0, 1.8], "facing": 25, "look": "kid"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 15, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "idea", "f": "@decided"}, {"kind": "pump", "f": "@decided+10", "len": 22}, {"kind": "expr", "f": 6, "expr": "excited"}],
        },
        raw={
            "armor": HELMET_ON,
            "held": {"kid": [{"f": "@decided", "item": "iron_ingot"}]},
            "glints": [{"actor": "kid", "f": "@decided", "kind": "realise"}],
        },
    )

    # 16 BROUGHT IRON INGOTS: Two-shot as eager kid presents 1st & 2nd iron ingot while golem stares blankly
    sb.add_shot(
        "16",
        set_name="village-day",
        subject="two:kid,golem",
        shot="two_shot",
        fov=52,
        azimuth=-52,
        azimuth_to=-28,
        card="Purpose=Plant critical emotional payoff: kid gifts iron | Size=2-Shot | Action=kid walks to golem presenting two iron ingots as items drop",
        figs={
            "kid": {"walk": {"via": [[-1.6, 0.0, 4.2], [-0.4, 0.0, 3.6]], "start": 0, "speed": 0.08}, "facing": -58, "look": "golem"},
            "golem": {"at": [1.0, 0.0, 3.0], "facing": 52, "look": "kid"},
            "mum": {"at": [-3.6, 0.0, 2.6], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.4, 0.0, 1.8], "facing": -20, "look": "kid"},
            "k1": {"at": [2.4, 0.0, 2.6], "facing": 35, "look": "kid"},
            "k2": {"at": [3.0, 0.0, 1.8], "facing": 30, "look": "kid"},
            "k3": {"at": [1.8, 0.0, 1.2], "facing": 20, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "present", "f": "@ingot", "len": 24, "target": [1.0, 1.4, 3.0]},
                {"kind": "present", "f": "@two", "len": 24, "target": [1.0, 1.4, 3.0]},
                {"kind": "expr", "f": 10, "expr": "excited"},
                {"kind": "expr", "f": "@nothing", "expr": "sad"},
            ],
            "golem": [{"kind": "headShake", "f": "@nothing"}],
        },
        raw={
            "armor": HELMET_ON,
            "held": {"kid": [{"f": 0, "item": "iron_ingot"}]},
            "items": [
                {"item": "iron_ingot", "from": [-0.3, 0.85, 3.5], "land": [0.3, 0.2, 3.1], "f": "@ingot", "dur": 10},
                {"item": "iron_ingot", "from": [-0.3, 0.85, 3.5], "land": [0.5, 0.2, 3.3], "f": "@two", "dur": 10},
            ],
        },
    )

    # 17 KIDS LAUGHED: Two-shot across laughing k1 & drooping kid while golem won't blink
    sb.add_shot(
        "17",
        set_name="village-day",
        subject="two:k1,kid",
        shot="two_shot",
        fov=54,
        azimuth=-18,
        azimuth_to=14,
        card="Purpose=Social humiliation showing both bullies & hurt kid in 9:16 | Size=2-Shot | Action=k1 laughs & points while kid droops",
        figs={
            "k1": {"at": [1.4, 0.0, 3.6], "facing": 24, "look": "kid"},
            "k2": {"at": [2.2, 0.0, 2.8], "facing": 35, "look": "kid"},
            "k3": {"at": [2.0, 0.0, 1.8], "facing": 25, "look": "kid"},
            "kid": {"at": [-0.8, 0.0, 3.8], "facing": -18, "look": "cam"},
            "golem": {"at": [0.2, 0.0, 1.6], "facing": 8, "look": "kid"},
            "mum": {"at": [-3.8, 0.0, 2.6], "facing": -30, "look": "kid"},
            "elder": {"at": [-2.4, 0.0, 1.4], "facing": -20, "look": "kid"},
        },
        acts={
            "k1": [{"kind": "bounce", "f": "@laughed", "len": 28}, {"kind": "point", "f": "@laughed", "target": [-0.8, 0.9, 3.8], "len": 24}, {"kind": "expr", "f": "@laughed", "expr": "excited"}],
            "k2": [{"kind": "bounce", "f": "@laughed+4", "len": 24}, {"kind": "expr", "f": "@laughed+4", "expr": "excited"}],
            "kid": [{"kind": "headDrop", "f": "@laughed+8"}, {"kind": "expr", "f": 10, "expr": "sad"}],
        },
        raw={"armor": HELMET_ON},
    )

    # 18 POLISHED CRACKS & PULLED WEEDS: Two-shot showing kid + golem together in frame on cracks & weeds
    sb.add_shot(
        "18",
        set_name="village-day",
        subject="two:kid,golem",
        shot="three_quarter",
        fov=54,
        azimuth=-20,
        azimuth_to=16,
        card="Purpose=Deepen bond keeping both kid & golem inside 9:16 frame | Size=2-Shot | Action=kid buffs golem's arm with sparks & crouches pulling weeds",
        figs={
            "kid": {"walk": {"via": [[-0.2, 0.0, 3.0], [0.0, 0.0, 3.4]], "start": 0, "speed": 0.08}, "facing": -10, "look": "golem"},
            "golem": {"at": [1.0, 0.0, 2.2], "facing": 14, "look": "kid"},
            "k1": {"at": [2.8, 0.0, 1.4], "facing": 40, "look": "kid"},
            "k2": {"at": [3.2, 0.0, 0.8], "facing": 35, "look": "kid"},
            "k3": {"at": [2.0, 0.0, 0.4], "facing": 25, "look": "kid"},
            "mum": {"at": [-3.8, 0.0, 2.6], "facing": -28, "look": "kid"},
            "elder": {"at": [-2.2, 0.0, 1.4], "facing": -18, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "brushSand", "f": "@polished", "len": 32},
                {"kind": "crouch", "f": "@pulled", "len": 38, "n": 2},
                {"kind": "expr", "f": 8, "expr": "happy"},
            ],
            "golem": [{"kind": "nod", "f": "@pulled+8"}],
        },
        raw={
            "armor": HELMET_ON,
            "bursts": [{"f": "@polished", "at": [0.6, 1.35, 2.5], "colors": ["#ffffff", "#d8f0ff", "#ffd84d"], "n": 12}],
        },
    )

    # 19 STOOD IN THE RAIN: High angle lone soaked kid in heavy 3D StormSpec rain!
    sb.add_shot(
        "19",
        set_name="village-day",
        subject="kid",
        shot="high_angle",
        elevation=26,
        elevation_to=18,
        azimuth=-20,
        azimuth_to=-6,
        card="Purpose=Pathos peak before turning away | Size=High Angle | Action=kid stands alone looking up in pouring 3D storm",
        figs={
            "kid": {"at": [0.0, 0.0, 4.0], "facing": 0, "look": "lookUp"},
            "golem": {"at": [1.4, 0.0, 1.8], "facing": 18, "look": "kid"},
            "k1": {"at": [4.2, 0.0, 2.0], "facing": 35, "look": "kid"},
            "k2": {"at": [4.6, 0.0, 2.8], "facing": 40, "look": "kid"},
            "k3": {"at": [4.4, 0.0, 1.2], "facing": 25, "look": "kid"},
            "mum": {"at": [-4.4, 0.0, 2.8], "facing": -25, "look": "kid"},
            "elder": {"at": [-3.0, 0.0, 1.4], "facing": -15, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "lookUp", "f": "@rain", "len": 36}, {"kind": "expr", "f": 4, "expr": "sad"}],
        },
        raw={"armor": HELMET_ON, "storm": {"keys": [[0, 0.72], [38, 0.92]], "rain": 0.78}},
    )

    # 20 STILL WALKED PAST ME: Dolly Zoom front heartbreak on kid while golem marches past behind!
    sb.add_shot(
        "20",
        set_name="village-day",
        subject="kid",
        shot="dolly_zoom",
        fov=50,
        fov_to=62,
        azimuth=-18,
        azimuth_to=12,
        card="Purpose=Act 1 heartbreak keeping kid's sad face toward camera as golem walks past behind | Size=Dolly Zoom",
        figs={
            "kid": {"at": [-0.6, 0.0, 4.0], "facing": 0, "look": "cam"},
            "golem": {"walk": {"via": [[1.2, 0.0, 1.6], [1.4, 0.0, 4.8]], "start": 0, "speed": 0.08}, "facing": 8, "look": "cam"},
            "k1": {"at": [4.2, 0.0, 2.0], "facing": 35, "look": "golem"},
            "k2": {"at": [4.6, 0.0, 2.8], "facing": 40, "look": "golem"},
            "k3": {"at": [4.4, 0.0, 1.2], "facing": 25, "look": "golem"},
            "mum": {"at": [-4.4, 0.0, 2.8], "facing": -25, "look": "kid"},
            "elder": {"at": [-3.0, 0.0, 1.4], "facing": -15, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "headDrop", "f": "@why"}, {"kind": "shrug", "f": "@why"}, {"kind": "expr", "f": 10, "expr": "sad"}],
        },
        raw={"armor": HELMET_ON, "storm": {"keys": [[0, 0.85], [64, 0.2]], "rain": 0.5}},
    )

    # ==================== ACT II: NIGHT RAID & REVEAL (21-32) ====================

    # 21 RAID SKY TURNED RED: Cut -> Village-Night Low Angle pillagers storming in under red raid sky & burning roofs!
    sb.add_shot(
        "21",
        set_name="village-night",
        cut=True,
        subject="pill1",
        shot="low_angle",
        azimuth=-24,
        azimuth_to=12,
        elevation=10,
        elevation_to=4,
        card="Purpose=Sharp dramatic shift: Raid begins! | Size=Low Angle | Action=pill1 & pill2 advance across avenue under red sky & burning roofs",
        figs={
            "pill1": {"walk": {"via": [[1.4, 0.0, 3.2], [0.6, 0.0, 4.6]], "start": 0, "speed": 0.09}, "facing": 18, "look": "golem"},
            "pill2": {"walk": {"via": [[2.6, 0.0, 3.6], [2.0, 0.0, 4.8]], "start": 4, "speed": 0.09}, "facing": 24, "look": "golem"},
            "golem": {"at": [-1.4, 0.0, 2.6], "facing": -20, "look": "pill1"},
            "kid": {"at": [-2.8, 0.0, 3.2], "facing": -25, "look": "pill1"},
            "mum": {"at": [-4.2, 0.0, 2.0], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "pill1"},
            "k1": {"at": [3.4, 0.0, 2.4], "facing": 35, "look": "pill1"},
            "k2": {"at": [3.8, 0.0, 1.6], "facing": 30, "look": "pill1"},
            "k3": {"at": [3.0, 0.0, 1.0], "facing": 20, "look": "pill1"},
        },
        acts={
            "pill1": [{"kind": "aim", "f": "@raid", "len": 40}, {"kind": "expr", "f": 10, "expr": "angry"}],
            "pill2": [{"kind": "aim", "f": "@raid+10", "len": 40}, {"kind": "expr", "f": 14, "expr": "angry"}],
            "golem": [{"kind": "windup", "f": "@raid+18", "len": 26}, {"kind": "expr", "f": 20, "expr": "angry"}],
        },
        raw={
            "armor": HELMET_ON,
            "raidSky": [[0, 0.35], [40, 1.0]],
            "fires": [{"cells": [[-9, 4, 2], [-7, 4, 4], [7, 4, 2], [9, 4, 4]], "f0": 8, "f1": 60, "smoke": True}],
        },
    )

    # 22 BATTLE IN STREET: Dutch chaos angle as golem slams invaders, arrows whip past camera lens, fires rage
    sb.add_shot(
        "22",
        set_name="village-night",
        subject="golem",
        shot="dutch",
        azimuth=18,
        azimuth_to=-14,
        roll=-7,
        roll_to=5,
        card="Purpose=Viscous street combat climax | Size=Dutch | Action=golem charges forward punching pill1 beside him as arrows whip past lens",
        figs={
            "golem": {"walk": {"via": [[-1.4, 0.0, 2.6], [-0.4, 0.0, 4.2]], "start": 0, "speed": 0.10}, "facing": -24, "look": "pill1"},
            "pill1": {"at": [1.4, 0.0, 4.4], "facing": 42, "look": "golem"},
            "pill2": {"at": [2.2, 0.0, 3.4], "facing": 35, "look": "golem"},
            "kid": {"at": [-2.6, 0.0, 3.2], "facing": -28, "look": "golem"},
            "mum": {"at": [-4.2, 0.0, 2.0], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "golem"},
            "k1": {"at": [3.4, 0.0, 2.4], "facing": 35, "look": "golem"},
            "k2": {"at": [3.8, 0.0, 1.6], "facing": 30, "look": "golem"},
            "k3": {"at": [3.0, 0.0, 1.0], "facing": 20, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "punch", "f": 22, "target": [1.4, 1.2, 4.4]}, {"kind": "swing", "f": "@arrows", "len": 28}, {"kind": "expr", "f": 6, "expr": "angry"}],
            "pill1": [{"kind": "hurt", "f": 26}],
            "pill2": [{"kind": "aim", "f": 12, "len": 30}],
        },
        raw={
            "armor": HELMET_ON,
            "raidSky": [[0, 1.0]],
            "fires": [{"cells": [[-9, 4, 2], [-7, 4, 4], [7, 4, 2], [9, 4, 4]], "f0": 0, "f1": 24, "smoke": True}],
            "arrows": [
                {"f": "@arrows", "from": [1.4, 1.4, 4.4], "lens": {"side": 0.34, "up": 0.08}, "n": 6},
                {"f": "@arrows+14", "from": [2.2, 1.4, 3.4], "to": [-5.95, 2.2, 2.0], "n": 7},
            ],
        },
        shake=[[24, 0.22], [38, 0.0]],
    )

    # 23 I RAN TO HELP: Kinetic chase angle as brave tiny kid sprints forward & pill2 swings at kid!
    sb.add_shot(
        "23",
        set_name="village-night",
        subject="kid",
        shot="three_quarter",
        azimuth=14,
        azimuth_to=-18,
        card="Purpose=Heroic rush sets up helmet knockoff! | Size=3/4 | Action=kid sprints to front plaza as pill2 charges & golem whips around",
        figs={
            "kid": {"walk": {"via": [[-2.4, 0.0, 3.2], [0.0, 0.0, 4.6]], "start": 0, "speed": 0.12}, "facing": -18, "look": "pill2"},
            "pill2": {"walk": {"via": [[2.2, 0.0, 3.6], [1.4, 0.0, 4.8]], "start": 10, "speed": 0.09}, "facing": 48, "look": "kid"},
            "pill1": {"at": [-2.2, 0.0, 2.6], "facing": 15, "look": "golem"},
            "golem": {"at": [-0.4, 0.0, 2.8], "facing": 12, "look": "kid"},
            "mum": {"at": [-4.2, 0.0, 2.0], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "kid"},
            "k1": {"at": [3.4, 0.0, 2.4], "facing": 35, "look": "kid"},
            "k2": {"at": [3.8, 0.0, 1.6], "facing": 30, "look": "kid"},
            "k3": {"at": [3.0, 0.0, 1.0], "facing": 20, "look": "kid"},
        },
        acts={
            "pill2": [{"kind": "windup", "f": "@swung", "len": 16}, {"kind": "attack", "f": "@swung+10", "len": 20}],
            "golem": [{"kind": "doubleTake", "f": "@turned"}, {"kind": "expr", "f": "@turned", "expr": "shock"}],
        },
        raw={
            "armor": HELMET_ON,
            "raidSky": [[0, 1.0]],
            "fires": [{"cells": [[-9, 4, 2], [-7, 4, 4], [7, 4, 2], [9, 4, 4]], "f0": 0, "f1": 10, "smoke": True}],
        },
    )

    # 24 HELMET KNOCKED OFF!: Sharp impact recoil closeup as 3D helmet flies off & lands on street!
    sb.add_shot(
        "24",
        set_name="village-night",
        subject="kid",
        shot="reaction_closeup",
        azimuth=-20,
        azimuth_to=14,
        card="Purpose=Climax reveal #1: Helmet knocked cleanly off green zombie kid! | Size=Reaction CU | Action=pill2 strikes, helmet launches onto cobblestones, street freezes in shock",
        figs={
            "kid": {"at": [0.0, 0.0, 4.6], "facing": -12, "look": "cam"},
            "pill2": {"at": [1.3, 0.0, 4.8], "facing": 75, "look": "kid"},
            "pill1": {"at": [-2.2, 0.0, 3.0], "facing": 15, "look": "kid"},
            "golem": {"at": [0.2, 0.0, 2.4], "facing": 8, "look": "kid"},
            "mum": {"at": [-4.0, 0.0, 2.2], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "kid"},
            "k1": {"at": [3.2, 0.0, 2.4], "facing": 35, "look": "kid"},
            "k2": {"at": [3.6, 0.0, 1.6], "facing": 30, "look": "kid"},
            "k3": {"at": [2.8, 0.0, 1.0], "facing": 20, "look": "kid"},
        },
        acts={
            "pill2": [{"kind": "attack", "f": "@knocked", "len": 16}],
            "kid": [{"kind": "hurt", "f": "@knocked"}, {"kind": "fallBack", "f": "@knocked", "len": 26}, {"kind": "expr", "f": "@knocked", "expr": "shock"}],
            "golem": [{"kind": "expr", "f": "@quiet", "expr": "shock"}],
            "mum": [{"kind": "expr", "f": "@quiet", "expr": "shock"}],
        },
        raw={
            "armor": {"kid": [{"f": 0, "tier": "iron", "pieces": ["helmet"]}, {"f": "@knocked", "tier": "none"}]},
            "items": [{"item": "iron_helmet", "from": [0.0, 0.95, 4.6], "land": [-0.8, 0.25, 5.2], "f": "@knocked", "dur": 14}],
            "raidSky": [[0, 0.85]],
        },
        shake=[["@knocked", 0.22], ["@knocked+14", 0.0]],
    )

    # 25 GREEN SKIN. DARK EYES. I WAS A ZOMBIE.: ECU tight onto bare green baby zombie face!
    sb.add_shot(
        "25",
        set_name="village-night",
        subject="face:kid",
        shot="ecu_eye",
        azimuth=-12,
        azimuth_to=12,
        card="Purpose=Hold emotional twist: bare green baby zombie eyes & skin | Size=ECU Eye | Action=kid trembles helmetless while discarded helmet lies nearby",
        figs={
            "kid": {"at": [0.0, 0.0, 4.6], "facing": 0, "look": "cam"},
            "golem": {"at": [0.2, 0.0, 2.2], "facing": 6, "look": "kid"},
            "pill2": {"at": [1.6, 0.0, 3.0], "facing": 30, "look": "kid"},
            "pill1": {"at": [-2.2, 0.0, 2.8], "facing": 15, "look": "kid"},
            "mum": {"at": [-4.0, 0.0, 2.2], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "kid"},
            "k1": {"at": [3.2, 0.0, 2.4], "facing": 35, "look": "kid"},
            "k2": {"at": [3.6, 0.0, 1.6], "facing": 30, "look": "kid"},
            "k3": {"at": [2.8, 0.0, 1.0], "facing": 20, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "lookCam", "f": 4, "len": 40}, {"kind": "shrug", "f": "@zombie"}, {"kind": "expr", "f": 4, "expr": "worried"}],
        },
        raw={
            "armor": HELMET_OFF,
            "items": [{"item": "iron_helmet", "from": [-0.8, 0.25, 5.2], "land": [-0.8, 0.25, 5.2], "f": 0, "dur": 1}],
            "raidSky": [[0, 0.7]],
        },
    )

    # 26 RAISED ITS ARM TO SMASH: Terrifying low angle on towering golem lifting iron fist over crouched kid
    sb.add_shot(
        "26",
        set_name="village-night",
        subject="golem",
        shot="low_angle",
        elevation=18,
        elevation_to=12,
        azimuth=-22,
        azimuth_to=-8,
        card="Purpose=Maximum suspense — built to destroy zombies! | Size=Low Angle | Action=golem steps forward raising fist high while kid cowers front-left",
        figs={
            "golem": {"walk": {"via": [[0.2, 0.0, 2.2], [0.2, 0.0, 3.2]], "start": 0, "speed": 0.07}, "facing": 8, "look": "kid"},
            "kid": {"at": [-1.2, 0.0, 4.4], "facing": -14, "look": "golem"},
            "pill2": {"at": [2.2, 0.0, 3.0], "facing": 35, "look": "golem"},
            "pill1": {"at": [-2.6, 0.0, 2.8], "facing": 15, "look": "golem"},
            "mum": {"at": [-4.0, 0.0, 2.2], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "golem"},
            "k1": {"at": [3.2, 0.0, 2.4], "facing": 35, "look": "golem"},
            "k2": {"at": [3.6, 0.0, 1.6], "facing": 30, "look": "golem"},
            "k3": {"at": [2.8, 0.0, 1.0], "facing": 20, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "windup", "f": "@raised", "len": 38}, {"kind": "expr", "f": 10, "expr": "angry"}],
            "kid": [{"kind": "crouch", "f": 14, "len": 56, "n": 2}, {"kind": "expr", "f": 10, "expr": "worried"}],
        },
        raw={"armor": HELMET_OFF, "raidSky": [[0, 0.55]]},
    )

    # 27 CLOSED EYES: Face closeup holding breath on scared bare green kid waiting for blow
    sb.add_shot(
        "27",
        set_name="village-night",
        subject="kid",
        shot="face_closeup",
        azimuth=16,
        azimuth_to=4,
        card="Purpose=Hold tense beat right before forgiveness | Size=Face CU | Action=kid squeezes eyes shut & ducks while blow never lands",
        figs={
            "kid": {"at": [-1.0, 0.0, 4.5], "facing": 4, "look": "cam"},
            "golem": {"at": [0.2, 0.0, 3.2], "facing": 12, "look": "kid"},
            "pill2": {"at": [2.2, 0.0, 3.0], "facing": 35, "look": "kid"},
            "pill1": {"at": [-2.6, 0.0, 2.8], "facing": 15, "look": "kid"},
            "mum": {"at": [-4.0, 0.0, 2.2], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "kid"},
            "k1": {"at": [3.2, 0.0, 2.4], "facing": 35, "look": "kid"},
            "k2": {"at": [3.6, 0.0, 1.6], "facing": 30, "look": "kid"},
            "k3": {"at": [2.8, 0.0, 1.0], "facing": 20, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "crouch", "f": 0, "len": 50, "n": 2}, {"kind": "headDrop", "f": "@eyes"}, {"kind": "expr", "f": 4, "expr": "sad"}],
            "golem": [{"kind": "idle" if False else "sigh", "f": "@never"}],
        },
        raw={"armor": HELMET_OFF, "raidSky": [[0, 0.45], [50, 0.2]]},
    )

    # 28 REMEMBERED THE IRON: Two-shot flashback glaze & glint as golem softens toward camera above crouching kid
    sb.add_shot(
        "28",
        set_name="village-night",
        subject="two:golem,kid",
        shot="three_quarter",
        fov=50,
        azimuth=-16,
        azimuth_to=12,
        card="Purpose=Callback payoff keeping golem face + crouching kid both visible | Size=2-Shot | Action=golem lowers arm & nods softly with realisation glint",
        figs={
            "golem": {"at": [0.2, 0.0, 3.4], "facing": 10, "look": "cam"},
            "kid": {"at": [-1.0, 0.0, 4.5], "facing": -18, "look": "golem"},
            "pill2": {"at": [2.4, 0.0, 2.8], "facing": 35, "look": "golem"},
            "pill1": {"at": [-2.6, 0.0, 2.6], "facing": 15, "look": "golem"},
            "mum": {"at": [-4.0, 0.0, 2.2], "facing": -25, "look": "golem"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "golem"},
            "k1": {"at": [3.2, 0.0, 2.4], "facing": 35, "look": "golem"},
            "k2": {"at": [3.6, 0.0, 1.6], "facing": 30, "look": "golem"},
            "k3": {"at": [2.8, 0.0, 1.0], "facing": 20, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "nod", "f": "@remembered", "n": 2}, {"kind": "expr", "f": "@remembered", "expr": "sad"}],
            "kid": [{"kind": "lookUp", "f": 14, "len": 40}, {"kind": "expr", "f": 16, "expr": "worried"}],
        },
        raw={
            "armor": HELMET_OFF,
            "flashback": [[10, 0.45], [58, 0.45], [88, 0.0]],
            "glints": [{"actor": "golem", "f": "@remembered", "kind": "realise"}],
            "raidSky": [[0, 0.18], [40, 0.0]],
        },
    )

    # 29 PUT HELMET BACK ON: Two-shot payoff as golem kneels gently & places real 3D helmet back on kid!
    sb.add_shot(
        "29",
        set_name="village-night",
        subject="two:golem,kid",
        shot="two_shot",
        fov=50,
        azimuth=-22,
        azimuth_to=-8,
        card="Purpose=Climax payoff #2: Helmet lifted off street & snapped back onto kid! | Size=2-Shot | Action=golem crouches reaching helmet back onto kid's head",
        figs={
            "golem": {"walk": {"via": [[0.2, 0.0, 3.4], [0.0, 0.0, 3.8]], "start": 0, "speed": 0.06}, "facing": 32, "look": "kid"},
            "kid": {"at": [-1.0, 0.0, 4.5], "facing": -24, "look": "golem"},
            "mum": {"at": [-3.8, 0.0, 2.2], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "kid"},
            "k1": {"at": [2.8, 0.0, 2.4], "facing": 35, "look": "kid"},
            "k2": {"at": [3.4, 0.0, 1.6], "facing": 30, "look": "kid"},
            "k3": {"at": [2.4, 0.0, 1.0], "facing": 20, "look": "kid"},
            "pill1": {"at": [-3.0, 0.0, 0.4], "facing": 15, "look": "golem"},
            "pill2": {"at": [3.2, 0.0, 0.4], "facing": -15, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "crouch", "f": 10, "len": 46, "n": 2}, {"kind": "reach", "f": "@put", "target": [-1.0, 0.95, 4.5], "len": 26}, {"kind": "expr", "f": "@put", "expr": "happy"}],
            "kid": [{"kind": "expr", "f": "@put", "expr": "happy"}],
        },
        raw={
            "armor": {"kid": [{"f": 0, "tier": "none"}, {"f": "@put", "tier": "iron", "pieces": ["helmet"]}]},
            "items": [{"item": "iron_helmet", "from": [-0.8, 0.25, 5.2], "land": [-1.0, 0.95, 4.5], "f": 6, "dur": 20}],
            "bursts": [{"f": "@put", "at": [-1.0, 1.0, 4.5], "colors": ["#ffffff", "#d8ecff"], "n": 10}],
        },
    )

    # 30 POPPY FOR ME!: Warm two-shot climax as golem extends red poppy & happy kid faces near lens reaching for it
    sb.add_shot(
        "30",
        set_name="village-night",
        subject="two:kid,golem",
        shot="reaction_closeup",
        fov=50,
        azimuth=-18,
        azimuth_to=12,
        card="Purpose=Tears payoff keeping joyful kid + golem + poppy centered in 9:16 | Size=Reaction 2-Shot | Action=golem presents glowing poppy & kid beams reaching",
        figs={
            "kid": {"at": [-0.8, 0.0, 4.1], "facing": -24, "look": "cam"},
            "golem": {"at": [0.5, 0.0, 3.8], "facing": 36, "look": "kid"},
            "mum": {"at": [-3.8, 0.0, 2.2], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.8, 0.0, 1.0], "facing": -10, "look": "kid"},
            "k1": {"at": [2.8, 0.0, 2.4], "facing": 35, "look": "kid"},
            "k2": {"at": [3.4, 0.0, 1.6], "facing": 30, "look": "kid"},
            "k3": {"at": [2.4, 0.0, 1.0], "facing": 20, "look": "kid"},
            "pill1": {"at": [-3.0, 0.0, 0.4], "facing": 15, "look": "golem"},
            "pill2": {"at": [3.2, 0.0, 0.4], "facing": -15, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "present", "f": 4, "len": 30, "target": [-0.4, 0.9, 4.3]}],
            "kid": [{"kind": "reach", "f": "@poppy", "target": [-0.1, 1.1, 4.4], "len": 26}, {"kind": "expr", "f": "@poppy", "expr": "excited"}],
        },
        raw={
            "armor": HELMET_ON,
            "held": {"golem": [{"f": 0, "item": "poppy"}], "kid": [{"f": "@poppy", "item": "poppy"}]},
            "glints": [{"actor": "kid", "f": "@poppy", "kind": "joy"}],
        },
    )

    # 31 KEEPING ME ALIVE: Emotional dolly zoom as villager family watches guardian golem & happy kid
    sb.add_shot(
        "31",
        set_name="village-night",
        subject="two:golem,kid",
        shot="dolly_zoom",
        fov=50,
        fov_to=62,
        azimuth=-12,
        azimuth_to=10,
        card="Purpose=Re-contextualize entire story twist | Size=Dolly Zoom | Action=kid steps close holding poppy beside towering protective golem",
        figs={
            "kid": {"walk": {"via": [[-1.0, 0.0, 4.5], [-0.7, 0.0, 4.6]], "start": 0, "speed": 0.06}, "facing": 0, "look": "golem"},
            "golem": {"at": [0.4, 0.0, 3.6], "facing": 10, "look": "cam"},
            "mum": {"at": [-3.4, 0.0, 2.8], "facing": -25, "look": "kid"},
            "elder": {"at": [-2.4, 0.0, 1.8], "facing": -15, "look": "golem"},
            "k1": {"at": [2.6, 0.0, 2.6], "facing": 30, "look": "kid"},
            "k2": {"at": [3.2, 0.0, 1.8], "facing": 25, "look": "kid"},
            "k3": {"at": [2.0, 0.0, 1.2], "facing": 15, "look": "golem"},
            "pill1": {"at": [-3.0, 0.0, 0.4], "facing": 15, "look": "golem"},
            "pill2": {"at": [3.2, 0.0, 0.4], "facing": -15, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "armsCrossed", "f": "@alive", "len": 44}, {"kind": "nod", "f": "@alive+10"}],
            "kid": [{"kind": "expr", "f": 4, "expr": "happy"}],
            "mum": [{"kind": "nod", "f": 16, "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        raw={"armor": HELMET_ON, "held": {"kid": [{"f": 0, "item": "poppy"}]}},
    )

    # 32 SUBSCRIBE CTA: Heroic low-angle salute keeping golem & kid united
    sb.add_shot(
        "32",
        set_name="village-night",
        subject="two:golem,kid",
        shot="low_angle",
        fov=56,
        elevation=14,
        elevation_to=10,
        azimuth=12,
        azimuth_to=0,
        card="Purpose=Iconic closing salute CTA | Size=Low Angle | Action=kid waves poppy with thumbsUp beside proud standing golem",
        figs={
            "golem": {"at": [0.4, 0.0, 3.6], "facing": 4, "look": "cam"},
            "kid": {"at": [-0.8, 0.0, 4.6], "facing": -8, "look": "cam"},
            "mum": {"at": [-3.4, 0.0, 2.8], "facing": -25, "look": "cam"},
            "elder": {"at": [-2.4, 0.0, 1.8], "facing": -15, "look": "cam"},
            "k1": {"at": [2.6, 0.0, 2.6], "facing": 30, "look": "cam"},
            "k2": {"at": [3.2, 0.0, 1.8], "facing": 25, "look": "cam"},
            "k3": {"at": [2.0, 0.0, 1.2], "facing": 15, "look": "cam"},
            "pill1": {"at": [-3.0, 0.0, 0.4], "facing": 15, "look": "golem"},
            "pill2": {"at": [3.2, 0.0, 0.4], "facing": -15, "look": "golem"},
        },
        acts={
            "kid": [{"kind": "thumbsUp", "f": "@standing", "len": 28}, {"kind": "expr", "f": 2, "expr": "excited"}],
            "golem": [{"kind": "wave", "f": 4, "len": 28}, {"kind": "expr", "f": 6, "expr": "happy"}],
        },
        raw={"armor": HELMET_ON, "held": {"kid": [{"f": 0, "item": "poppy"}]}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    main()
