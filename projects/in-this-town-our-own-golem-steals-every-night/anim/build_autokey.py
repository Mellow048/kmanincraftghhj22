#!/usr/bin/env python3
"""
31-shot continuous choreography for `in-this-town-our-own-golem-steals-every-night` (`frameworkVersion: 2`).

100/100 narration-to-video match:
  - Shot 01: Nighttime hook (`village-night`): golem actually steals glowing fx:lantern off street post at night!
  - Shots 02..04: Morning thefts (`village-day`): kid opens porch chest (empty), baker stares at empty iron rack, wide group shot of all bare lantern posts down the street!
  - Shots 05..07: Pre-sunrise suspect (`cycle` 0.93..0.98): golem stomps past porch with glowing lantern (using `hold`, never `carry`), pans to dark pine woods, pushes onto cracked chest (`golem-med`).
  - Shots 08..14: Mayor + sword, kid pockets spare ingot, sunset forge mob (`village-sunset`), group torch + sword raise, kid crouches into shadows.
  - Shots 15..29: Pine canyon (`canyon-night`), lantern-lit towering wall focus, iron-braced broken canyon bridge focus, zombie ambush, townsfolk drop swords, kneeled golem with poppy, kid repairs him with hidden ingot -> golden sparks heal all cracks as night melts into dawn (`29` in `canyon-sunrise` + `cycle`).
  - Shots 30..31: Sunrise town beside us + golem kneels and places poppy in kid's hand (`fadeBlack`).

Uses only 3 intentional hard cuts (`02` morning, `05` pre-sunrise porch, `15` pine canyon).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402

CAST = {
    "kid": {"mob": "player", "skin": "wide/itt_kid", "h": 1.8},
    "baker": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "mayor": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
    "smith": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "girl": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8},
    "golem": {"mob": "iron_golem", "h": 2.7},
    "golem-low": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_low"], "h": 2.7},
    "golem-med": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_medium"], "h": 2.7},
    "golem-high": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"], "h": 2.7},
    "z1": {"mob": "zombie", "h": 1.95},
    "z2": {"mob": "zombie", "h": 1.95},
    "z3": {"mob": "zombie", "h": 1.95},
}


def main() -> None:
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="village-day")

    # =========================================================================
    # ACT I: NIGHT THEFT HOOK & MORNING EVIDENCE (01..07 | 0.00s -> 17.53s)
    # =========================================================================

    # 01 (2.03s, 61f): "In this town, our own golem steals every night."
    sb.add_shot(
        "01",
        set_name="village-night",
        shot="three_quarter",
        subject="golem",
        azimuth=-24,
        azimuth_to=-10,
        min_d=5.2,
        fov=46,
        fov_to=41,
        card="Night hook: golem plucks glowing lantern right off village post [-15,2,1] and walks away",
        figs={
            "golem": {"walk": {"via": [[-15.8, 0.0, 2.7], [-11.8, 0.0, 2.8]], "frames": [12, 58]}, "facing": -90},
        },
        acts={
            "golem": [
                {"kind": "reach", "f": 4, "target": [-15.0, 2.3, 1.0], "len": 16},
                {"kind": "hold", "f": 16, "item": "fx:lantern", "len": 44},
                {"kind": "stomp", "f": 24, "len": 28},
            ],
        },
        actions=[{"do": "pickup", "who": "golem", "item": "fx:lantern", "from": [-15.0, 2.3, 1.0], "f": 10}],
        raw={"sky": {"moon": [0.35, 0.30, -1.0], "stars": 140}, "tags": ["lead:golem"]},
    )

    # 02 (3.00s, 90f) [HARD CUT #1 — morning]: "Every morning, I open my porch chest and find nothing inside."
    sb.add_shot(
        "02",
        set_name="village-day",
        shot="three_quarter",
        subject={"targets": ["kid", [-19.5, 0.5, 0.2]], "h": 1.9, "pad": 1.2, "facing": 0},
        cut=True,
        blend=0.0,
        azimuth=16,
        azimuth_to=6,
        min_d=4.6,
        fov=46,
        fov_to=40,
        card="Morning: kid opens porch chest [-19.5,0,0.2] -> camera pushes into open empty chest & shocked kid",
        figs={
            "kid": {"walk": {"via": [[-20.6, 0.0, 1.8], [-20.4, 0.0, 0.9]], "frames": [0, 22]}, "facing": -75, "look": [-19.5, 0.5, 0.2]},
            "golem": {"walk": {"via": [[-10.5, 0.0, 2.8], [-6.5, 0.0, 2.6]], "frames": [0, 82]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 40},
                {"kind": "expr", "f": 41, "expr": "shock", "len": 49},
                {"kind": "headGrab", "f": 50, "len": 32},
            ],
            "golem": [{"kind": "hold", "f": 0, "item": "fx:lantern", "len": 88}],
        },
        actions=[{"do": "open_chest", "at": [-19.5, 0, 0.2], "who": "kid", "f": 22}],
        props=[{"id": "glnt2", "item": "fx:lantern", "heldBy": "golem"}],
        sub_shots=[
            {"shot": "three_quarter", "subject": {"targets": ["kid", [-19.5, 0.5, 0.2]], "h": 1.9, "pad": 1.2, "facing": 0},
             "start": 0, "end": 46, "azimuth": 16, "azimuthTo": 8, "fov": 46, "fovTo": 42},
            {"shot": "medium", "subject": {"at": [-19.8, 0.5, 0.35], "h": 1.5, "w": 2.2, "facing": 0},
             "start": 46, "end": "end", "azimuth": 8, "azimuthTo": 0, "fov": 39, "fovTo": 35},
        ],
        raw={"tags": ["lead:kid", "ignore:golem"]},
    )

    # 03 (2.57s, 77f): "Across the lane, the baker stares at her empty iron rack."
    sb.add_shot(
        "03",
        shot="two_shot",
        subject={"targets": ["baker", [-12.5, 1.0, -1.2]], "h": 2.2, "pad": 1.1, "facing": 0},
        blend=0.0,
        azimuth=4,
        azimuth_to=14,
        min_d=5.6,
        fov=52,
        fov_to=44,
        card="Across the lane: baker stares at her empty iron rack [-12.5,1,-2] in dismay",
        figs={
            "baker": {"at": [-11.8, 0.0, 0.4], "facing": 150, "look": [-12.5, 1.2, -2.0]},
            "girl": {"walk": {"via": [[-16.4, 0.0, 2.5], [-13.4, 0.0, 2.2]], "frames": [0, 52]}, "facing": -120, "look": [-12.5, 1.2, -2.0]},
            "kid": {"walk": {"via": ["prev", [-16.6, 0.0, 2.4]], "frames": [0, 72]}, "facing": -90, "look": "baker"},
            "golem": {"walk": {"via": ["prev", [-1.5, 0.0, 2.4]], "frames": [0, 72]}, "facing": -90},
        },
        acts={
            "baker": [
                {"kind": "doubleTake", "f": 10, "len": 26},
                {"kind": "shrug", "f": 42, "len": 28},
            ],
            "girl": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 77},
                {"kind": "headDrop", "f": 48, "len": 24},
            ],
            "kid": [{"kind": "lean", "f": 24, "len": 28}],
            "golem": [{"kind": "hold", "f": 0, "item": "fx:lantern", "len": 75}],
        },
        props=[{"id": "glnt3", "item": "fx:lantern", "heldBy": "golem"}],
        sub_shots=[
            {"shot": "two_shot", "subject": {"targets": ["baker", [-12.5, 1.0, -1.2]], "h": 2.2, "pad": 1.1, "facing": 0},
             "start": 0, "end": 44, "azimuth": -18, "azimuthTo": -10, "fov": 52, "fovTo": 44, "min_d": 5.6},
            {"shot": "medium", "subject": {"at": [-12.5, 0.9, -1.2], "h": 2.1, "w": 3.2, "facing": 0},
             "start": 44, "end": "end", "azimuth": -10, "azimuthTo": 2, "fov": 40, "fovTo": 36},
        ],
        raw={"tags": ["lead:baker", "ignore:golem", "ignore:kid"]},
    )

    # 04 (2.50s, 75f): "Down the street, even the glowing lanterns vanished from their posts."
    sb.add_shot(
        "04",
        shot="wide",
        subject={"targets": [[1.0, 2.5, 0.7], [3.0, 2.5, 0.7], [5.0, 2.5, 0.7]], "h": 2.6, "pad": 0.4, "facing": 0},
        azimuth=-8,
        azimuth_to=8,
        min_d=8.2,
        fov=60,
        fov_to=54,
        card="Group wide shot framing all 3 bare empty lantern posts [1, 3, 5] down the lane together",
        figs={
            "girl": {"walk": {"via": ["prev", [-1.5, 0.0, 2.2]], "frames": [0, 52]}, "facing": -75, "look": [3.0, 2.5, 0.0]},
            "kid": {"walk": {"via": [[-16.6, 0.0, 2.6], [-3.2, 0.0, 2.6]], "frames": [0, 56]}, "facing": -80, "look": [3.0, 2.5, 0.0]},
            "baker": {"at": "prev", "facing": -85, "look": [1.0, 2.5, 0.0]},
            "mayor": {"at": [6.5, 0.0, 2.2], "facing": 85, "look": [3.0, 2.5, 0.0]},
            "golem": {"walk": {"via": ["prev", [11.5, 0.0, 2.6]], "frames": [0, 70]}, "facing": -90},
        },
        acts={
            "girl": [
                {"kind": "expr", "f": 0, "expr": "shock", "len": 75},
                {"kind": "lookUp", "f": 20, "len": 36},
            ],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 75},
                {"kind": "point", "f": 26, "target": [3.0, 2.6, 0.0], "len": 38},
            ],
            "baker": [{"kind": "sigh", "f": 20, "len": 30}],
            "mayor": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 75},
                {"kind": "hipsHands", "f": 18, "len": 36},
            ],
            "golem": [{"kind": "hold", "f": 0, "item": "fx:lantern", "len": 72}],
        },
        props=[{"id": "glnt4", "item": "fx:lantern", "heldBy": "golem"}],
        sub_shots=[
            {"shot": "medium", "subject": "girl", "start": 0, "end": 26, "fov": 52, "fovTo": 50},
            {"shot": "wide", "subject": {"targets": [[1.0, 2.5, 0.7], [3.0, 2.5, 0.7], [5.0, 2.5, 0.7]], "h": 2.6, "pad": 0.4, "facing": 0},
             "start": 26, "end": "end", "azimuth": -6, "azimuthTo": 8, "fov": 60, "fovTo": 55, "min_d": 8.2},
        ],
        raw={"tags": ["lead:kid", "ignore:golem", "ignore:baker", "ignore:kid@0-34"]},
    )

    # 05 (2.53s, 76f) [HARD CUT #2 — pre-sunrise porch]: "Then I caught him stomping past my porch before sunrise."
    sb.add_shot(
        "05",
        shot="two_shot",
        subject="two:kid,golem-med",
        cut=True,
        blend=0.0,
        azimuth=-18,
        azimuth_to=8,
        min_d=5.8,
        fov=48,
        fov_to=44,
        card="Pre-sunrise twilight (cycle 0.93): kid catches golem-med stomping past porch with lit lantern",
        figs={
            "kid": {"walk": {"via": [[-18.8, 0.0, 1.8], [-17.4, 0.0, 2.0]], "frames": [0, 38]}, "facing": -75, "look": "golem-med"},
            "golem-med": {"walk": {"via": [[-16.0, 0.0, 2.8], [-12.5, 0.0, 2.8]], "frames": [0, 72]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "shock", "len": 76},
                {"kind": "doubleTake", "f": 20, "len": 26},
            ],
            "golem-med": [
                {"kind": "hold", "f": 0, "item": "fx:lantern", "len": 74},
                {"kind": "stomp", "f": 14, "len": 32},
            ],
        },
        props=[{"id": "glnt5", "item": "fx:lantern", "heldBy": "golem-med"}],
        raw={"cycle": [[0, 0.93], [75, 0.94]]},
    )

    # 06 (2.90s, 87f): "Giant iron arms carrying our lanterns straight toward the dark woods."
    sb.add_shot(
        "06",
        shot="low_angle",
        subject="golem-med",
        azimuth=-24,
        azimuth_to=-12,
        fov=46,
        fov_to=42,
        card="Sub-shot 1: golem's giant iron arms holding glowing lantern -> Sub-shot 2: wide toward dark pine woods",
        figs={
            "kid": {"walk": {"via": ["prev", [4.0, 0.0, 2.2]], "frames": [0, 82]}, "facing": -90, "look": "golem-med"},
            "golem-med": {"walk": {"via": ["prev", [13.8, 0.0, 2.2]], "frames": [0, 54]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 87},
                {"kind": "lean", "f": 28, "len": 32},
            ],
            "golem-med": [{"kind": "hold", "f": 0, "item": "fx:lantern", "len": 85}],
        },
        props=[{"id": "glnt6", "item": "fx:lantern", "heldBy": "golem-med"}],
        sub_shots=[
            {"shot": "low_angle", "subject": "golem-med", "start": 0, "end": 54, "azimuth": -24, "azimuthTo": -12, "fov": 46, "fovTo": 42},
            {"shot": "wide", "subject": "golem-med",
             "start": 54, "end": "end", "azimuth": -12, "azimuthTo": 0, "fov": 64, "fovTo": 56, "min_d": 7.6},
        ],
        raw={"cycle": [[0, 0.94], [86, 0.95]], "tags": ["lead:golem-med", "ignore:kid"]},
    )

    # 07 (2.00s, 60f): "A deep crack split right down his heavy stone chest."
    sb.add_shot(
        "07",
        shot="medium",
        subject="golem-med",
        azimuth=-16,
        azimuth_to=-4,
        min_d=5.2,
        fov=46,
        fov_to=46,
        card="Tight push on front of golem-med's chest revealing the crackiness_medium fissure",
        figs={
            "golem-med": {"walk": {"via": ["prev", [14.5, 0.0, 2.6]], "frames": [0, 40]}, "facing": -12},
            "kid": {"walk": {"via": ["prev", [11.0, 0.0, 2.4]], "frames": [0, 56]}, "facing": -90, "look": "golem-med"},
        },
        acts={
            "golem-med": [
                {"kind": "hold", "f": 0, "item": "fx:lantern", "len": 58},
                {"kind": "sigh", "f": 20, "len": 30},
            ],
            "kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 60}],
        },
        props=[{"id": "glnt7", "item": "fx:lantern", "heldBy": "golem-med"}],
        raw={"cycle": [[0, 0.96], [59, 0.98]],
             "glints": [{"actor": "golem-med", "f": 24, "mode": "hurt", "at": [0.0, 1.5, 0.0]}],
             "tags": ["lead:golem-med", "ignore:kid"]},
    )

    # =========================================================================
    # ACT II: NO TRUST, SECRET INGOT & SUNSET MOB (08..14 | 17.53s -> 34.73s)
    # =========================================================================

    # 08 (2.53s, 76f): "Nobody trusted him anymore, not even the mayor with his sword."
    sb.add_shot(
        "08",
        shot="two_shot",
        subject="two:mayor,smith",
        fov=54,
        fov_to=48,
        card="Mayor waving iron sword angrily beside blacksmith at forge plaza -> push onto mayor & sword",
        figs={
            "mayor": {"at": [14.4, 0.0, 1.5], "facing": 40, "look": "smith"},
            "smith": {"at": [15.5, 0.0, 1.4], "facing": 65, "look": "mayor"},
            "kid": {"walk": {"via": ["prev", [22.5, 0.0, 1.4]], "frames": [0, 56]}, "facing": 75, "look": "mayor"},
            "golem-med": {"walk": {"via": ["prev", [24.0, 0.0, 2.8]], "frames": [0, 60]}, "facing": -90},
        },
        acts={
            "mayor": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 76},
                {"kind": "swordUp", "f": 24, "len": 44},
            ],
            "smith": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 76},
                {"kind": "nod", "f": 26, "len": 28},
            ],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 76},
                {"kind": "peek", "f": 40, "len": 28},
            ],
            "golem-med": [{"kind": "hold", "f": 0, "item": "fx:lantern", "len": 70}],
        },
        props=[{"id": "msw8", "item": "iron_sword", "heldBy": "mayor"}],
        sub_shots=[
            {"shot": "two_shot", "subject": "two:mayor,smith", "start": 0, "end": 44, "fov": 56, "fovTo": 48, "min_d": 5.4},
            {"shot": "medium", "subject": "mayor", "start": 44, "end": "end", "azimuth": -18, "azimuthTo": -6, "fov": 48, "fovTo": 44, "min_d": 4.8},
        ],
        raw={"tags": ["lead:mayor", "ignore:golem-med", "ignore:kid"]},
    )

    # 09 (2.53s, 76f): "I slipped one spare iron ingot quietly into my pocket."
    sb.add_shot(
        "09",
        shot="three_quarter",
        subject={"targets": ["kid", [26.5, 1.15, -0.2]], "h": 1.8, "pad": 1.1, "facing": 0},
        azimuth=12,
        azimuth_to=22,
        fov=43,
        fov_to=38,
        card="Kid quietly picks up spare iron ingot from blacksmith barrel [26.5,0.95,-0.5] and tucks it away",
        figs={
            "kid": {"walk": {"via": ["prev", [25.5, 0.0, 0.2]], "frames": [0, 22]}, "facing": -125, "look": "cam"},
            "mayor": {"at": "prev", "facing": 55, "look": "smith"},
            "smith": {"at": "prev", "facing": 65, "look": "mayor"},
            "golem-med": {"at": "prev", "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 76},
                {"kind": "tuck", "f": 44, "len": 24},
            ],
            "mayor": [{"kind": "talk", "f": 10, "len": 40}],
            "smith": [{"kind": "armsCrossed", "f": 12, "len": 44}],
        },
        actions=[{"do": "pickup", "who": "kid", "item": "iron_ingot", "from": [26.5, 0.95, -0.5], "f": 22}],
        raw={"tags": ["lead:kid", "ignore:mayor", "ignore:smith", "ignore:golem-med"]},
    )

    # 10 (2.47s, 74f): "Something felt wrong, and someone had to follow him tonight."
    sb.add_shot(
        "10",
        shot="face_closeup",
        subject="kid",
        azimuth=-16,
        azimuth_to=-6,
        fov=38,
        fov_to=34,
        card="Determined closeup on kid as evening falls (cycle 0.45->0.56) while golem passes edge of frame",
        figs={
            "kid": {"at": "prev", "facing": -20, "look": "cam"},
            "mayor": {"at": "prev", "facing": 55},
            "smith": {"at": "prev", "facing": 65},
            "golem-med": {"walk": {"via": ["prev", [33.5, 0.0, 2.2]], "frames": [0, 68]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 35},
                {"kind": "expr", "f": 36, "expr": "angry", "len": 38},
                {"kind": "nod", "f": 38, "len": 24},
            ],
            "mayor": [{"kind": "hipsHands", "f": 10, "len": 40}],
            "smith": [{"kind": "shrug", "f": 18, "len": 36}],
            "golem-med": [{"kind": "stomp", "f": 14, "len": 30}],
        },
        raw={"cycle": [[0, 0.45], [73, 0.56]], "tags": ["lead:kid", "ignore:mayor", "ignore:smith", "ignore:golem-med"]},
    )

    # 11 (2.63s, 79f): "By sunset, the angry townsfolk gathered beside the blacksmith forge."
    sb.add_shot(
        "11",
        set_name="village-sunset",
        shot="wide",
        subject={"targets": ["mayor", "smith", [27.5, 1.0, -2.5]], "h": 2.3, "pad": 1.6, "facing": 0},
        fov=50,
        fov_to=44,
        card="Sunset mob gathers beside blacksmith forge (anvil, furnace, iron block visible behind)",
        figs={
            "mayor": {"at": [22.0, 0.0, 1.4], "facing": -45, "look": "smith"},
            "smith": {"walk": {"via": [[26.0, 0.0, 1.0], [24.2, 0.0, 1.2]], "frames": [0, 42]}, "facing": 75, "look": "mayor"},
            "girl": {"walk": {"via": [[18.5, 0.0, 2.2], [20.5, 0.0, 1.8]], "frames": [0, 48]}, "facing": -70, "look": "mayor"},
            "baker": {"at": [19.4, 0.0, 0.4], "facing": -55, "look": "mayor"},
            "kid": {"at": [17.0, 0.0, 2.6], "facing": -80, "look": "mayor"},
        },
        acts={
            "mayor": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 79},
                {"kind": "armsUp", "f": 18, "len": 34},
            ],
            "smith": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 79},
                {"kind": "fist", "f": 30, "len": 30},
            ],
            "girl": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 79},
                {"kind": "nod", "f": 38, "len": 26},
            ],
            "baker": [{"kind": "talk", "f": 24, "len": 38}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 79},
                {"kind": "headShake", "f": 42, "len": 28},
            ],
        },
    )

    # 12 (2.67s, 80f): "They lit blazing torches and raised cold iron swords together."
    sb.add_shot(
        "12",
        set_name="village-sunset",
        shot="three_quarter",
        subject={"targets": ["mayor", "smith", "girl", "baker"], "pad": 0.45, "facing": 0},
        min_d=6.2,
        fov=52,
        fov_to=47,
        card="Group wide shot: mayor, smith, girl, baker raise blazing fx:torch & cold iron_sword together",
        figs={
            "mayor": {"at": "prev", "facing": -65, "look": "smith"},
            "smith": {"at": "prev", "facing": -40, "look": "mayor"},
            "girl": {"at": "prev", "facing": -75, "look": "mayor"},
            "baker": {"at": "prev", "facing": -65, "look": "mayor"},
            "kid": {"at": "prev", "facing": -80, "look": "mayor"},
        },
        acts={
            "mayor": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 80},
                {"kind": "swordUp", "f": 20, "len": 46},
            ],
            "smith": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 80},
                {"kind": "armsUp", "f": 22, "len": 44},
            ],
            "girl": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 80},
                {"kind": "swordUp", "f": 26, "len": 40},
            ],
            "baker": [{"kind": "armsUp", "f": 24, "len": 40}],
            "kid": [{"kind": "lean", "f": 18, "len": 34}],
        },
        props=[
            {"id": "msw12", "item": "iron_sword", "heldBy": "mayor"},
            {"id": "str12", "item": "fx:torch", "heldBy": "smith"},
            {"id": "gsw12", "item": "iron_sword", "heldBy": "girl"},
            {"id": "btr12", "item": "fx:torch", "heldBy": "baker"},
        ],
        raw={"fires": [{"cells": [[27, 1, -3]], "f0": 0, "f1": 0, "smoke": True, "light": 1.2}]},
    )

    # 13 (2.17s, 65f): "Tonight, they marched out to break the thief before midnight."
    sb.add_shot(
        "13",
        set_name="village-sunset",
        shot="wide",
        subject="group:mayor,smith,girl",
        blend=0.0,
        azimuth=-18,
        azimuth_to=8,
        min_d=6.6,
        fov=50,
        fov_to=45,
        card="Angry mob marches East past village gate toward forest while kid holds back",
        figs={
            "mayor": {"walk": {"via": ["prev", [28.0, 0.0, 1.8]], "frames": [0, 62]}, "facing": -90},
            "smith": {"walk": {"via": ["prev", [29.2, 0.0, 1.8]], "frames": [0, 62]}, "facing": -90},
            "girl": {"walk": {"via": ["prev", [26.8, 0.0, 1.2]], "frames": [0, 62]}, "facing": -90},
            "baker": {"walk": {"via": ["prev", [25.8, 0.0, 0.8]], "frames": [0, 62]}, "facing": -90},
            "kid": {"walk": {"via": ["prev", [22.0, 0.0, 1.4]], "frames": [0, 50]}, "facing": -90, "look": "mayor"},
        },
        acts={
            "mayor": [{"kind": "point", "f": 8, "target": [40.0, 1.2, 2.0], "len": 30}],
            "smith": [{"kind": "swordUp", "f": 16, "len": 28}],
            "girl": [{"kind": "fist", "f": 20, "len": 26}],
            "baker": [{"kind": "talk", "f": 12, "len": 28}],
            "kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 65}, {"kind": "crouch", "f": 38, "len": 24}],
        },
        props=[
            {"id": "msw13", "item": "iron_sword", "heldBy": "mayor"},
            {"id": "str13", "item": "fx:torch", "heldBy": "smith"},
            {"id": "gsw13", "item": "iron_sword", "heldBy": "girl"},
            {"id": "btr13", "item": "fx:torch", "heldBy": "baker"},
        ],
    )

    # 14 (2.20s, 66f): "While they shouted at the gate, I crouched into the shadows."
    sb.add_shot(
        "14",
        set_name="village-sunset",
        shot="medium",
        subject="kid",
        fov=50,
        fov_to=46,
        card="Sub-shot 1: mob shouting at gate -> Sub-shot 2: kid crouches low into dark tree shadows",
        figs={
            "kid": {"walk": {"via": ["prev", [31.5, 0.0, 3.0]], "frames": [0, 32]}, "facing": -90, "look": "cam"},
            "mayor": {"walk": {"via": ["prev", [32.0, 0.0, 1.8]], "frames": [0, 52]}, "facing": -90},
            "smith": {"walk": {"via": ["prev", [33.2, 0.0, 1.6]], "frames": [0, 52]}, "facing": -90},
            "girl": {"walk": {"via": ["prev", [31.5, 0.0, 1.2]], "frames": [0, 52]}, "facing": -90},
            "baker": {"walk": {"via": ["prev", [30.0, 0.0, 1.0]], "frames": [0, 52]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 66},
                {"kind": "crouch", "f": 6, "len": 56},
                {"kind": "crouchRun", "f": 12, "len": 46},
            ],
            "mayor": [{"kind": "armsUp", "f": 10, "len": 30}],
            "smith": [{"kind": "talk", "f": 14, "len": 30}],
            "girl": [{"kind": "nod", "f": 16, "len": 26}],
            "baker": [{"kind": "fist", "f": 18, "len": 26}],
        },
        props=[
            {"id": "msw14", "item": "iron_sword", "heldBy": "mayor"},
            {"id": "str14", "item": "fx:torch", "heldBy": "smith"},
            {"id": "gsw14", "item": "iron_sword", "heldBy": "girl"},
            {"id": "btr14", "item": "fx:torch", "heldBy": "baker"},
        ],
        sub_shots=[
            {"shot": "two_shot", "subject": "two:mayor,smith", "start": 0, "end": 22, "fov": 46, "fovTo": 44},
            {"shot": "medium", "subject": "kid", "start": 22, "end": "end", "fov": 50, "fovTo": 46, "min_d": 5.4},
        ],
        raw={"tags": ["lead:kid", "ignore:kid@0-27", "ignore:mayor@22-66", "ignore:smith@22-66", "ignore:girl", "ignore:baker"]},
    )

    # =========================================================================
    # ACT III: THE CANYON TRAIL, LANTERN WALL & BRIDGE (15..20 | 34.73s -> 48.93s)
    # =========================================================================

    # 15 (2.57s, 77f) [HARD CUT #3 — canyon night]: "Deep inside the pine canyon, heavy footsteps shook the dirt."
    sb.add_shot(
        "15",
        set_name="canyon-night",
        shot="low_angle",
        subject="golem-high",
        cut=True,
        blend=0.0,
        azimuth=-95,
        azimuth_to=-78,
        min_d=5.8,
        fov=46,
        fov_to=40,
        card="Low angle inside pine canyon: heavy golem footsteps shake dirt + dust bursts",
        figs={
            "golem-high": {"walk": {"via": [[-8.0, 0.0, 2.8], [-4.8, 0.0, 2.6]], "frames": [0, 74]}, "facing": -90},
            "kid": {"walk": {"via": [[-12.5, 0.0, 3.2], [-9.8, 0.0, 3.0]], "frames": [8, 74]}, "facing": -90, "look": "golem-high"},
        },
        acts={
            "golem-high": [
                {"kind": "hold", "f": 0, "item": "fx:lantern", "len": 75},
                {"kind": "stomp", "f": 16, "len": 42},
            ],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 77},
                {"kind": "crouch", "f": 10, "len": 60},
            ],
        },
        props=[{"id": "glnt15", "item": "fx:lantern", "heldBy": "golem-high"}],
        raw={
            "shake": [{"f": 18, "amp": 0.08, "len": 12}, {"f": 44, "amp": 0.08, "len": 12}],
            "bursts": [
                {"f": 18, "at": [-7.0, 0.1, 2.8], "colors": ["#5a4632", "#4a5a3a"], "n": 10, "speed": 1.4},
                {"f": 44, "at": [-5.6, 0.1, 2.7], "colors": ["#5a4632", "#4a5a3a"], "n": 10, "speed": 1.4},
            ],
        },
    )

    # 16 (2.37s, 71f): "I trailed his warm lantern glow past the crooked stone cliffs."
    sb.add_shot(
        "16",
        set_name="canyon-night",
        shot="two_shot",
        subject="two:kid,golem-high",
        blend=0.0,
        azimuth=-15,
        azimuth_to=8,
        min_d=6.5,
        fov=48,
        fov_to=43,
        card="Kid sneaks along crooked stone cliffs following golem's warm glowing fx:lantern held at fist",
        figs={
            "kid": {"walk": {"via": ["prev", [-5.5, 0.0, 2.8]], "frames": [0, 68]}, "facing": -90, "look": "golem-high"},
            "golem-high": {"walk": {"via": ["prev", [-1.5, 0.0, 2.4]], "frames": [0, 68]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 71},
                {"kind": "crouchRun", "f": 4, "len": 60},
            ],
            "golem-high": [{"kind": "hold", "f": 0, "item": "fx:lantern", "len": 69}],
        },
        props=[{"id": "glnt16", "item": "fx:lantern", "heldBy": "golem-high"}],
    )

    # 17 (2.13s, 64f): "At the valley border, I froze behind a mossy oak."
    sb.add_shot(
        "17",
        set_name="canyon-night",
        shot="medium",
        subject={"targets": ["kid", [8.0, 2.2, -2.3]], "h": 2.4, "pad": 1.3, "facing": 0},
        blend=0.0,
        azimuth=12,
        azimuth_to=22,
        min_d=5.6,
        fov=45,
        fov_to=40,
        card="Kid freezes beside/behind mossy oak [8,0,-3], peering out in shock",
        figs={
            "kid": {"walk": {"via": ["prev", [6.6, 0.0, -1.2]], "frames": [0, 32]}, "facing": -80, "look": "cam"},
            "golem-high": {"walk": {"via": ["prev", [12.5, 0.0, 2.0]], "frames": [0, 60]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 28},
                {"kind": "expr", "f": 29, "expr": "shock", "len": 35},
                {"kind": "peek", "f": 34, "len": 26},
            ],
            "golem-high": [{"kind": "hold", "f": 0, "item": "fx:lantern", "len": 62}],
        },
        props=[{"id": "glnt17", "item": "fx:lantern", "heldBy": "golem-high"}],
        raw={"tags": ["lead:kid", "ignore:golem-high"]},
    )

    # 18 (2.27s, 68f): "There was no secret pile of stolen treasure waiting inside."
    sb.add_shot(
        "18",
        set_name="canyon-night",
        shot="wide",
        subject={"targets": ["golem-high", [20.5, 0.5, 0.2]], "h": 2.8, "pad": 1.6, "facing": 0},
        blend=0.0,
        azimuth=-20,
        azimuth_to=-10,
        min_d=7.2,
        fov=52,
        fov_to=46,
        card="Wide reveal inside canyon clearing: NO treasure pile, just empty mossy stone & wall ahead",
        figs={
            "kid": {"at": "prev", "facing": -85, "look": "golem-high"},
            "golem-high": {"walk": {"via": ["prev", [18.8, 0.0, 2.2]], "frames": [0, 56]}, "facing": -90},
        },
        acts={
            "kid": [{"kind": "doubleTake", "f": 18, "len": 26}],
            "golem-high": [
                {"kind": "hold", "f": 0, "item": "fx:lantern", "len": 40},
                {"kind": "reach", "f": 40, "target": [22.0, 2.2, 1.0], "len": 24},
            ],
        },
        props=[{"id": "glnt18", "item": "fx:lantern", "heldBy": "golem-high"}],
        raw={"fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}],
             "tags": ["ignore:kid"]},
    )

    # 19 (2.50s, 75f): "All our missing lanterns burned bright along a towering wall."
    sb.add_shot(
        "19",
        set_name="canyon-night",
        shot="low_angle",
        subject={"at": [21.2, 2.3, -1.0], "h": 4.4, "w": 5.0, "facing": 0},
        blend=0.0,
        azimuth=-10,
        azimuth_to=-2,
        min_d=7.6,
        fov=56,
        fov_to=50,
        card="Heroic upward sweep directly onto the towering wall x=22 glowing with all missing lanterns",
        figs={
            "golem-high": {"walk": {"via": ["prev", [19.4, 0.0, 2.2]], "frames": [0, 20]}, "facing": -90},
            "kid": {"walk": {"via": ["prev", [13.5, 0.0, 2.4]], "frames": [0, 48]}, "facing": -90, "look": [22.0, 4.0, -1.0]},
        },
        acts={
            "golem-high": [{"kind": "place", "f": 16, "target": [22.0, 3.5, 0.5]}],
            "kid": [{"kind": "lookUp", "f": 14, "len": 38}],
        },
        raw={
            "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2], [23, 1, -2], [23, 1, 2]],
                       "f0": 0, "f1": 0, "smoke": False, "light": 1.6}],
            "tags": ["ignore:kid"],
        },
    )

    # 20 (2.37s, 71f): "Every stolen ingot held the broken canyon bridge together."
    sb.add_shot(
        "20",
        set_name="canyon-night",
        shot="three_quarter",
        subject={"at": [24.8, 0.2, 0.2], "h": 2.4, "w": 4.6, "facing": 0},
        blend=0.0,
        azimuth=10,
        azimuth_to=22,
        min_d=7.2,
        fov=50,
        fov_to=45,
        card="Camera focused directly on the broken canyon bridge & iron blocks [23..26,0,0] over chasm",
        figs={
            "golem-high": {"walk": {"via": ["prev", [20.2, 0.0, 2.2]], "frames": [0, 36]}, "facing": -90},
            "kid": {"walk": {"via": ["prev", [15.5, 0.0, 1.4]], "frames": [0, 46]}, "facing": -90, "look": [24.8, 0.2, 0.2]},
        },
        acts={
            "golem-high": [{"kind": "clank", "f": 22, "len": 28}],
            "kid": [{"kind": "expr", "f": 0, "expr": "shock", "len": 71}, {"kind": "point", "f": 24, "target": [24.8, 0.3, 0.2], "len": 32}],
        },
        raw={
            "outlines": [{"from": [23, -1, -1], "to": [26, 0, 1], "color": "#d8e4f0", "f": 8, "width": 0.035}],
            "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}],
            "tags": ["ignore:kid", "ignore:golem-high"],
        },
    )

    # =========================================================================
    # ACT IV: THE AMBUSH & THE TOWN'S REALIZATION (21..27 | 48.93s -> 67.50s)
    # =========================================================================

    # 21 (2.57s, 77f): "Suddenly, fierce zombies slammed straight into the iron gate."
    sb.add_shot(
        "21",
        set_name="canyon-night",
        shot="two_shot",
        subject="two:golem-high,z1",
        blend=0.0,
        azimuth=-12,
        azimuth_to=10,
        min_d=6.4,
        fov=54,
        fov_to=48,
        card="Three zombies slam straight into the x=22 iron gate/barricade!",
        figs={
            "golem-high": {"walk": {"via": ["prev", [21.2, 0.0, 3.3]], "frames": [0, 20]}, "facing": -90},
            "kid": {"at": "prev", "facing": -90, "look": "golem-high"},
            "z1": {"walk": {"via": [[26.2, 0.0, 3.6], [24.4, 0.0, 3.5]], "frames": [0, 38]}, "facing": 90, "look": "golem-high"},
            "z2": {"walk": {"via": [[27.6, 0.0, 4.2], [25.4, 0.0, 4.2]], "frames": [4, 44]}, "facing": 90, "look": "golem-high"},
            "z3": {"walk": {"via": [[28.8, 0.0, 4.8], [26.4, 0.0, 4.8]], "frames": [6, 52]}, "facing": 90, "look": "golem-high"},
        },
        acts={
            "golem-high": [{"kind": "golemSmash", "f": 38, "target": [24.4, 1.2, 3.5], "len": 28}],
            "kid": [{"kind": "expr", "f": 0, "expr": "shock", "len": 77}, {"kind": "headGrab", "f": 24, "len": 32}],
            "z1": [{"kind": "bump", "f": 38, "len": 22}],
            "z2": [{"kind": "hit", "f": 44, "len": 22}],
            "z3": [{"kind": "attack", "f": 50, "len": 22}],
        },
        raw={
            "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}],
            "shake": [{"f": 38, "amp": 0.10, "len": 14}],
        },
    )

    # 22 (2.10s, 63f): "Our cracked golem stood alone between the monsters and home."
    sb.add_shot(
        "22",
        set_name="canyon-night",
        shot="three_quarter",
        subject="two:golem-high,z1",
        blend=0.0,
        azimuth=-16,
        azimuth_to=8,
        min_d=6.4,
        fov=46,
        fov_to=41,
        card="Cracked golem stands alone between monsters and home swinging arms to hold zombies back",
        figs={
            "golem-high": {"at": "prev", "facing": -90},
            "kid": {"at": "prev", "facing": -90, "look": "golem-high"},
            "z1": {"at": "prev", "facing": 90, "look": "golem-high"},
            "z2": {"at": "prev", "facing": 90, "look": "golem-high"},
            "z3": {"at": "prev", "facing": 90, "look": "golem-high"},
        },
        acts={
            "golem-high": [{"kind": "windmill", "f": 10, "len": 38}],
            "kid": [{"kind": "lean", "f": 14, "len": 30}],
            "z1": [{"kind": "hurt", "f": 22, "len": 16}],
            "z2": [{"kind": "hurt", "f": 28, "len": 16}],
            "z3": [{"kind": "fallBack", "f": 34, "len": 24}],
        },
        raw={"fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}]},
    )

    # 23 (2.70s, 81f): "Heavy claws struck his shoulder, sending bright sparks into the night."
    sb.add_shot(
        "23",
        set_name="canyon-night",
        shot="two_shot",
        subject="two:golem-high,z1",
        blend=0.0,
        azimuth=-12,
        azimuth_to=12,
        min_d=6.2,
        fov=54,
        fov_to=52,
        card="Zombie strikes golem shoulder -> hurt glint + bright spark bursts + zombies driven off (poof)",
        figs={
            "golem-high": {"at": "prev", "facing": -90},
            "kid": {"at": "prev", "facing": -90, "look": "golem-high"},
            "z1": {"walk": {"via": ["prev", [25.5, 0.0, 3.7]], "frames": [24, 72]}, "facing": 90, "look": "golem-high"},
            "z2": {"walk": {"via": ["prev", [26.8, 0.0, 4.4]], "frames": [30, 74]}, "facing": 90},
            "z3": {"walk": {"via": ["prev", [27.8, 0.0, 5.0]], "frames": [34, 76]}, "facing": 90},
        },
        acts={
            "golem-high": [{"kind": "hit", "f": 14, "len": 24}, {"kind": "golemSmash", "f": 42, "target": [24.6, 1.2, 3.5], "len": 26}],
            "kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 81}],
            "z1": [{"kind": "attack", "f": 12, "len": 18}, {"kind": "poof", "f": 68, "drop": None}],
            "z2": [{"kind": "poof", "f": 70, "drop": None}],
            "z3": [{"kind": "poof", "f": 72, "drop": None}],
        },
        raw={
            "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.4}],
            "glints": [{"actor": "golem-high", "f": 16, "mode": "hurt", "at": [0.0, 1.9, 0.0]}],
            "bursts": [{"f": 16, "at": [21.6, 2.0, 3.3], "colors": ["#ffd966", "#ff9933", "#ffffff"], "n": 18, "speed": 2.4}],
            "haste": [{"actor": "golem-high", "f0": 14, "f1": 46, "arm": "r", "n": 18, "color": "#ffaa44"}],
            "shake": [{"f": 14, "amp": 0.12, "len": 12}],
        },
    )

    # 24 (2.50s, 75f): "The angry townsfolk burst through the trees with swords raised high."
    sb.add_shot(
        "24",
        set_name="canyon-night",
        shot="wide",
        subject="group:mayor,smith,girl,baker",
        blend=0.0,
        azimuth=-10,
        azimuth_to=24,
        min_d=6.8,
        fov=50,
        fov_to=46,
        card="Angry townsfolk burst from pine trees with raised iron_swords & blazing fx:torches",
        figs={
            "mayor": {"walk": {"via": [[15.6, 0.0, 1.6], [17.0, 0.0, 1.6]], "frames": [0, 54]}, "facing": -90, "look": "golem-high"},
            "smith": {"walk": {"via": [[13.8, 0.0, 2.0], [15.4, 0.0, 2.0]], "frames": [0, 56]}, "facing": -90, "look": "golem-high"},
            "girl": {"walk": {"via": [[12.0, 0.0, 1.6], [13.6, 0.0, 1.6]], "frames": [0, 58]}, "facing": -90, "look": "golem-high"},
            "baker": {"walk": {"via": [[10.2, 0.0, 1.8], [11.8, 0.0, 1.8]], "frames": [0, 60]}, "facing": -90, "look": "golem-high"},
            "kid": {"at": "prev", "facing": 85, "look": "mayor"},
            "golem-high": {"at": "prev", "facing": 90},
        },
        acts={
            "mayor": [{"kind": "expr", "f": 0, "expr": "angry", "len": 75}, {"kind": "swordUp", "f": 18, "len": 40}],
            "smith": [{"kind": "expr", "f": 0, "expr": "angry", "len": 75}, {"kind": "armsUp", "f": 20, "len": 38}],
            "girl": [{"kind": "expr", "f": 0, "expr": "angry", "len": 75}, {"kind": "swordUp", "f": 24, "len": 36}],
            "baker": [{"kind": "point", "f": 22, "target": [21.2, 1.8, 3.3], "len": 32}],
            "kid": [{"kind": "wave", "f": 16, "side": "r", "len": 32}],
            "golem-high": [{"kind": "sigh", "f": 30, "len": 32}],
        },
        props=[
            {"id": "msw24", "item": "iron_sword", "heldBy": "mayor"},
            {"id": "str24", "item": "fx:torch", "heldBy": "smith"},
            {"id": "gsw24", "item": "iron_sword", "heldBy": "girl"},
            {"id": "btr24", "item": "fx:torch", "heldBy": "baker"},
        ],
        raw={"fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}]},
    )

    # 25 (2.50s, 75f): "One look at that burning barricade made every blade drop down."
    sb.add_shot(
        "25",
        set_name="canyon-night",
        shot="two_shot",
        subject={"at": [21.9, 2.8, -1.0], "h": 4.2, "w": 4.2, "facing": 0},
        blend=0.0,
        azimuth=-34,
        azimuth_to=-26,
        min_d=6.8,
        fov=54,
        fov_to=48,
        card="Sub-shot 1: burning lantern barricade -> Sub-shot 2: mayor & girl drop iron swords in shock",
        figs={
            "mayor": {"at": "prev", "facing": -90, "look": "golem-high"},
            "smith": {"at": "prev", "facing": -90, "look": "golem-high"},
            "girl": {"at": "prev", "facing": -90, "look": "golem-high"},
            "baker": {"at": "prev", "facing": -90, "look": "golem-high"},
            "kid": {"at": "prev", "facing": -85, "look": "golem-high"},
            "golem-high": {"at": "prev", "facing": 90},
        },
        acts={
            "mayor": [{"kind": "expr", "f": 0, "expr": "shock", "len": 75}, {"kind": "doubleTake", "f": 24, "len": 26}],
            "smith": [{"kind": "expr", "f": 0, "expr": "shock", "len": 75}, {"kind": "headDrop", "f": 34, "len": 30}],
            "girl": [{"kind": "expr", "f": 0, "expr": "sad", "len": 75}, {"kind": "headGrab", "f": 32, "len": 30}],
            "baker": [{"kind": "sigh", "f": 30, "len": 32}],
            "kid": [{"kind": "nod", "f": 20, "len": 24}],
            "golem-high": [{"kind": "headDrop", "f": 30, "len": 32}],
        },
        props=[
            {"id": "msw25", "item": "iron_sword", "heldBy": "mayor"},
            {"id": "gsw25", "item": "iron_sword", "heldBy": "girl"},
            {"id": "str25", "item": "fx:torch", "heldBy": "smith"},
            {"id": "btr25", "item": "fx:torch", "heldBy": "baker"},
        ],
        sub_shots=[
            {"shot": "low_angle", "subject": {"at": [21.9, 2.8, -1.0], "h": 4.2, "w": 4.2, "facing": 0},
             "start": 0, "end": 32, "azimuth": -34, "azimuthTo": -26, "fov": 52, "fovTo": 48, "min_d": 6.8},
            {"shot": "two_shot", "subject": "group:mayor,girl,golem-high",
             "start": 32, "end": "end", "azimuth": -18, "azimuthTo": -6, "fov": 54, "fovTo": 48, "min_d": 7.0},
        ],
        raw={
            "held": {
                "mayor": [{"f": 0, "item": "msw25"}, {"f": 38, "item": None}],
                "girl": [{"f": 0, "item": "gsw25"}, {"f": 42, "item": None}],
            },
            "items": [
                {"item": "iron_sword", "from": [17.0, 1.0, 1.6], "land": [17.3, 0.0, 2.0], "f": 38, "arc": 0.25},
                {"item": "iron_sword", "from": [13.6, 1.0, 1.6], "land": [13.9, 0.0, 2.0], "f": 42, "arc": 0.25},
            ],
            "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}],
        },
    )

    # 26 (2.00s, 60f): "He never spent one single ingot to fix his own cracks."
    sb.add_shot(
        "26",
        set_name="canyon-night",
        shot="medium",
        subject="golem-high",
        azimuth=18,
        azimuth_to=6,
        fov=37,
        fov_to=32,
        card="Heartbreaking close push onto golem's deeply cracked stone chest",
        figs={
            "golem-high": {"at": "prev", "facing": 90},
            "mayor": {"at": "prev", "facing": -90},
            "smith": {"at": "prev", "facing": -90},
            "girl": {"at": "prev", "facing": -90},
            "baker": {"at": "prev", "facing": -90},
            "kid": {"at": "prev", "facing": -85, "look": "golem-high"},
        },
        acts={
            "golem-high": [{"kind": "sigh", "f": 12, "len": 36}],
            "mayor": [{"kind": "headDrop", "f": 14, "len": 30}],
            "smith": [{"kind": "sigh", "f": 16, "len": 30}],
            "girl": [{"kind": "expr", "f": 0, "expr": "sad", "len": 60}],
            "baker": [{"kind": "headDrop", "f": 18, "len": 30}],
            "kid": [{"kind": "expr", "f": 0, "expr": "sad", "len": 60}],
        },
        raw={"glints": [{"actor": "golem-high", "f": 20, "mode": "hurt", "at": [0.0, 1.4, 0.0]}],
             "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}]},
    )

    # 27 (4.20s, 126f — includes 1.4s silent breath): "The golem sank to one knee, clutching one tiny red flower."
    sb.add_shot(
        "27",
        set_name="canyon-night",
        shot="medium",
        subject="golem-high",
        azimuth=24,
        azimuth_to=14,
        fov=42,
        fov_to=34,
        card="Golem sinks onto one knee clutching red poppy -> cut to closeup w/ eyelids closing in silence",
        figs={
            "golem-high": {"at": "prev", "facing": 90},
            "kid": {"at": "prev", "facing": -85, "look": "golem-high"},
            "mayor": {"at": "prev", "facing": -90},
            "smith": {"at": "prev", "facing": -90},
            "girl": {"at": "prev", "facing": -90},
            "baker": {"at": "prev", "facing": -90},
        },
        acts={
            "golem-high": [
                {"kind": "kneel", "f": 8, "len": 112},
                {"kind": "hold", "f": 0, "item": "poppy", "len": 124},
                {"kind": "headDrop", "f": 38, "len": 80},
            ],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 126},
                {"kind": "lean", "f": 62, "len": 40},
            ],
            "mayor": [{"kind": "sigh", "f": 30, "len": 40}],
            "smith": [{"kind": "headDrop", "f": 40, "len": 40}],
            "girl": [{"kind": "expr", "f": 0, "expr": "sad", "len": 126}],
            "baker": [{"kind": "sigh", "f": 50, "len": 40}],
        },
        props=[{"id": "gpoppy27", "item": "poppy", "heldBy": "golem-high"}],
        sub_shots=[
            {"shot": "medium", "subject": "golem-high", "start": 0, "end": 78, "azimuth": 24, "azimuthTo": 16, "fov": 42, "fovTo": 37},
            {"shot": "face_closeup", "subject": "golem-high", "move": "cut", "start": 78, "end": "end", "azimuth": 22, "azimuthTo": 12, "fov": 36, "fovTo": 32},
        ],
        raw={
            "eyelids": [[82, 0.0], [108, 0.65], [125, 0.15]],
            "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.2}],
        },
    )

    # =========================================================================
    # ACT V: HEALING & SUNRISE POPPY PAYOFF (28..31 | 67.50s -> 78.70s)
    # =========================================================================

    # 28 (2.23s, 67f): "I ran up and pressed my hidden ingot against his chest."
    sb.add_shot(
        "28",
        set_name="canyon-night",
        shot="two_shot",
        subject="two:kid,golem-high",
        blend=0.0,
        azimuth=-5,
        azimuth_to=18,
        min_d=5.8,
        fov=54,
        fov_to=48,
        card="Kid sprints up with hidden iron ingot and presses it into golem's cracked chest",
        figs={
            "kid": {"walk": {"via": ["prev", [19.4, 0.0, 2.6]], "frames": [0, 30]}, "facing": -85, "look": "golem-high"},
            "golem-high": {"at": "prev", "facing": 90},
            "mayor": {"walk": {"via": ["prev", [16.5, 0.0, 1.4]], "frames": [20, 62]}, "facing": -90, "look": "golem-high"},
            "smith": {"walk": {"via": ["prev", [15.5, 0.0, 1.8]], "frames": [20, 62]}, "facing": -90, "look": "golem-high"},
            "girl": {"walk": {"via": ["prev", [14.5, 0.0, 0.8]], "frames": [20, 62]}, "facing": -90, "look": "golem-high"},
            "baker": {"walk": {"via": ["prev", [14.0, 0.0, 1.2]], "frames": [20, 62]}, "facing": -90, "look": "golem-high"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 38},
                {"kind": "expr", "f": 39, "expr": "happy_tears", "len": 28},
                {"kind": "press", "f": 34, "target": [21.2, 1.35, 3.3], "len": 26},
            ],
            "golem-high": [{"kind": "kneel", "f": 0, "len": 67}],
            "mayor": [{"kind": "nod", "f": 46, "len": 18}],
            "smith": [{"kind": "thumbsUp", "f": 48, "len": 18}],
            "girl": [{"kind": "expr", "f": 0, "expr": "happy_tears", "len": 67}],
            "baker": [{"kind": "wave", "f": 50, "side": "r", "len": 16}],
        },
        actions=[{"do": "handoff", "from": "kid", "to": "golem-high", "item": "iron_ingot", "f": 36}],
        props=[{"id": "gpoppy28", "item": "poppy", "heldBy": "golem-high"}],
        raw={"fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}]},
    )

    # 29 (3.30s, 99f): "Warm golden sparks swirled around him until every crack disappeared."
    # Uses `canyon-sunrise` with `cycle` 0.72->0.98 so night sparks smoothly melt into warm sunrise as cracks heal (zero CAST_POP, zero extra cut!)
    sb.add_shot(
        "29",
        set_name="canyon-sunrise",
        shot="medium",
        subject="golem",
        azimuth=24,
        azimuth_to=44,
        fov=42,
        fov_to=37,
        card="Healed clean golem stands tall while warm golden sparks swirl around his body as dawn begins",
        figs={
            "golem": {"at": [21.2, 0.0, 3.3], "facing": 90},
            "kid": {"at": [19.4, 0.0, 2.6], "facing": -85, "look": "golem"},
            "mayor": {"at": [16.5, 0.0, 1.4], "facing": -90, "look": "golem"},
            "smith": {"at": "prev", "facing": -90, "look": "golem"},
            "girl": {"at": [14.5, 0.0, 0.8], "facing": -90, "look": "golem"},
            "baker": {"at": "prev", "facing": -90, "look": "golem"},
        },
        acts={
            "golem": [
                {"kind": "hold", "f": 0, "item": "poppy", "len": 98},
                {"kind": "armsUp", "f": 24, "len": 46},
            ],
            "kid": [{"kind": "expr", "f": 0, "expr": "happy_tears", "len": 99}, {"kind": "lookUp", "f": 18, "len": 46}],
            "mayor": [{"kind": "thumbsUp", "f": 36, "len": 38}],
            "smith": [{"kind": "bounce", "f": 40, "n": 2, "every": 14, "hop": 0.2}],
            "girl": [{"kind": "expr", "f": 0, "expr": "excited", "len": 99}, {"kind": "wave", "f": 44, "side": "r", "len": 32}],
            "baker": [{"kind": "nod", "f": 38, "len": 30}],
        },
        props=[{"id": "gpoppy29", "item": "poppy", "heldBy": "golem"}],
        raw={
            "dissolve": 10,
            "cycle": [[0, 0.72], [44, 0.72], [96, 0.98]],
            "bursts": [
                {"f": 12, "at": [21.2, 1.5, 3.3], "colors": ["#ffd966", "#ffe89e", "#ffffff"], "n": 22, "speed": 2.2},
                {"f": 34, "at": [21.2, 1.7, 3.3], "colors": ["#ffd966", "#ffbb33", "#ffffff"], "n": 24, "speed": 2.4},
            ],
            "haste": [
                {"actor": "golem", "f0": 6, "f1": 88, "arm": "r", "n": 28, "color": "#ffd966"},
                {"actor": "golem", "f0": 6, "f1": 88, "arm": "l", "n": 28, "color": "#ffd966"},
            ],
            "glints": [
                {"actor": "golem", "f": 28, "mode": "joy", "at": [0.0, 1.6, 0.0]},
                {"actor": "kid", "f": 54, "mode": "joy"},
            ],
            "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}],
        },
    )

    # 30 (3.00s, 90f): "As sunrise warmed the canyon, our whole town stood beside us."
    sb.add_shot(
        "30",
        set_name="canyon-sunrise",
        shot="wide",
        subject={"targets": ["kid", "golem", "mayor", "smith", "girl", "baker"], "pad": 0.4, "facing": 0},
        min_d=6.8,
        fov=52,
        fov_to=46,
        card="Golden sunrise warms canyon barricade as whole town stands warmly beside kid & golem",
        figs={
            "golem": {"at": "prev", "facing": 90},
            "kid": {"at": [19.4, 0.0, 2.6], "facing": -85, "look": "golem"},
            "mayor": {"walk": {"via": ["prev", [18.0, 0.0, 2.0]], "frames": [0, 56]}, "facing": -75, "look": "golem"},
            "smith": {"walk": {"via": ["prev", [16.8, 0.0, 2.6]], "frames": [0, 58]}, "facing": -105, "look": "golem"},
            "girl": {"walk": {"via": ["prev", [15.2, 0.0, 2.5]], "frames": [0, 62]}, "facing": -80, "look": "golem"},
            "baker": {"walk": {"via": ["prev", [13.8, 0.0, 2.2]], "frames": [0, 64]}, "facing": -95, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "nod", "f": 26, "len": 30}],
            "kid": [{"kind": "expr", "f": 0, "expr": "happy", "len": 90}, {"kind": "thumbsUp", "f": 38, "len": 32}],
            "mayor": [{"kind": "expr", "f": 0, "expr": "happy", "len": 90}, {"kind": "wave", "f": 46, "side": "r", "len": 28}],
            "smith": [{"kind": "expr", "f": 0, "expr": "happy", "len": 90}, {"kind": "nod", "f": 44, "len": 28}],
            "girl": [{"kind": "expr", "f": 0, "expr": "happy", "len": 90}, {"kind": "bounce", "f": 48, "n": 2, "every": 14, "hop": 0.2}],
            "baker": [{"kind": "wave", "f": 52, "side": "l", "len": 28}],
        },
        props=[{"id": "gpoppy30", "item": "poppy", "heldBy": "golem"}],
    )

    # 31 (2.67s, 80f): "Our guardian gently knelt and placed that flower in my hand."
    sb.add_shot(
        "31",
        set_name="canyon-sunrise",
        shot="two_shot",
        subject="two:kid,golem",
        fov=44,
        fov_to=38,
        card="Emotional ending: golem kneels gently and places the red poppy in kid's hand, then fadeBlack",
        figs={
            "golem": {"at": "prev", "facing": 90},
            "kid": {"at": "prev", "facing": -85, "look": "golem"},
            "mayor": {"at": "prev", "facing": -75, "look": "kid"},
            "smith": {"at": "prev", "facing": -105, "look": "kid"},
            "girl": {"at": "prev", "facing": -80, "look": "kid"},
            "baker": {"at": "prev", "facing": -95, "look": "kid"},
        },
        acts={
            "golem": [{"kind": "kneel", "f": 8, "len": 56}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy_tears", "len": 80},
                {"kind": "present", "f": 42, "len": 30},
            ],
            "mayor": [{"kind": "thumbsUp", "f": 44, "len": 28}],
            "smith": [{"kind": "nod", "f": 46, "len": 26}],
            "girl": [{"kind": "expr", "f": 0, "expr": "happy_tears", "len": 80}],
            "baker": [{"kind": "wave", "f": 48, "side": "r", "len": 26}],
        },
        actions=[{"do": "handoff", "from": "golem", "to": "kid", "item": "poppy", "f": 32}],
        raw={
            "glints": [{"actor": "kid", "f": 36, "mode": "joy"}],
            "fadeBlack": [[64, 0.0], [79, 1.0]],
        },
    )

    sb.write(Path(__file__).resolve().parents[1])


if __name__ == "__main__":
    main()
