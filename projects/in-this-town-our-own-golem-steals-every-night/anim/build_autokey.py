#!/usr/bin/env python3
"""
31-shot continuous choreography for `in-this-town-our-own-golem-steals-every-night` (`frameworkVersion: 2`).

Uses only 3 intentional hard cuts (05 dawn reveal, 08 forge confrontation, 29 healed-golem reveal)
and seamless continuous camera/actor paths ("at": "prev" / "walk": {"via": ["prev", ...]}) everywhere else.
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
    # ACT I: THE MORNING THEFTS (01..07 | 0.00s -> 17.53s)
    # =========================================================================

    # 01 (2.03s, 61f): "In this town, our own golem steals every night."
    sb.add_shot(
        "01",
        shot="medium",
        subject="kid",
        fov=44,
        fov_to=40,
        card="Hook: kid on cottage porch watching golem walk away down lane holding glowing lantern",
        figs={
            "kid": {"at": [-21.0, 0.0, 1.4], "facing": -35, "look": "cam"},
            "golem": {"walk": {"via": [[-14.5, 0.0, 3.8], [-11.5, 0.0, 3.2]], "frames": [0, 58]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 61},
                {"kind": "point", "f": 18, "target": [-12.5, 1.4, 3.4], "len": 26},
            ],
            "golem": [{"kind": "stomp", "f": 12, "len": 28}],
        },
        props=[{"id": "glnt1", "item": "fx:lantern", "heldBy": "golem"}],
        raw={"tags": ["lead:kid"]},
    )

    # 02 (3.00s, 90f): "Every morning, I open my porch chest and find nothing inside."
    sb.add_shot(
        "02",
        shot="three_quarter",
        subject="kid",
        azimuth=-68,
        azimuth_to=-54,
        fov=46,
        fov_to=40,
        card="Kid turns to porch chest, opens lid wide, sees nothing inside (headGrab + shock)",
        figs={
            "kid": {"walk": {"via": ["prev", [-20.0, 0.0, 1.1]], "frames": [0, 26]}, "facing": -75, "look": "cam"},
            "golem": {"walk": {"via": ["prev", [-9.0, 0.0, 2.8]], "frames": [0, 82]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 32},
                {"kind": "expr", "f": 33, "expr": "shock", "len": 57},
                {"kind": "headGrab", "f": 46, "len": 32},
            ],
            "golem": [{"kind": "carry", "f": 6, "len": 40}],
        },
        actions=[{"do": "open_chest", "at": [-19, 0, 0], "who": "kid", "f": 28}],
        props=[{"id": "glnt2", "item": "fx:lantern", "heldBy": "golem"}],
        raw={"tags": ["ignore:golem"]},
    )

    # 03 (2.57s, 77f): "Across the lane, the baker stares at her empty iron rack."
    sb.add_shot(
        "03",
        shot="two_shot",
        subject="two:baker,girl",
        blend=0.0,
        azimuth=-18,
        azimuth_to=-6,
        fov=46,
        fov_to=41,
        card="Baker beside her empty outdoor barrel/iron rack reacting in dismay as kid & girl look on",
        figs={
            "baker": {"at": [-4.4, 0.0, -0.4], "facing": -25, "look": [-3.0, 0.9, -1.6]},
            "girl": {"walk": {"via": [[-7.2, 0.0, 1.6], [-5.6, 0.0, 1.0]], "frames": [0, 52]}, "facing": -70, "look": "baker"},
            "kid": {"walk": {"via": ["prev", [-12.0, 0.0, 1.8]], "frames": [0, 72]}, "facing": -90, "look": "baker"},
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
            "golem": [{"kind": "carry", "f": 12, "len": 36}],
        },
        props=[{"id": "glnt3", "item": "fx:lantern", "heldBy": "golem"}],
        raw={"tags": ["ignore:golem", "ignore:kid"]},
    )

    # 04 (2.50s, 75f): "Down the street, even the glowing lanterns vanished from their posts."
    sb.add_shot(
        "04",
        shot="wide",
        subject="girl",
        azimuth=-28,
        azimuth_to=-14,
        fov=48,
        fov_to=42,
        card="Kid & girl walk down lane pointing up at bare empty oak_log lantern posts",
        figs={
            "girl": {"walk": {"via": ["prev", [-0.4, 0.0, 1.5]], "frames": [0, 52]}, "facing": -50, "look": [-1.0, 2.3, 0.0]},
            "kid": {"walk": {"via": ["prev", [-2.4, 0.0, 2.0]], "frames": [0, 56]}, "facing": -55, "look": [-1.0, 2.3, 0.0]},
            "baker": {"at": "prev", "facing": -85, "look": [-1.0, 2.3, 0.0]},
            "mayor": {"at": [5.5, 0.0, 1.4], "facing": 80, "look": [7.0, 2.3, 0.0]},
            "golem": {"walk": {"via": ["prev", [9.5, 0.0, 2.4]], "frames": [0, 70]}, "facing": -90},
        },
        acts={
            "girl": [
                {"kind": "expr", "f": 0, "expr": "shock", "len": 75},
                {"kind": "lookUp", "f": 24, "len": 30},
            ],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 75},
                {"kind": "point", "f": 32, "target": [-1.0, 2.4, 0.0], "len": 32},
            ],
            "baker": [{"kind": "sigh", "f": 20, "len": 30}],
            "mayor": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 75},
                {"kind": "hipsHands", "f": 18, "len": 36},
            ],
            "golem": [{"kind": "stomp", "f": 10, "len": 32}],
        },
        props=[{"id": "glnt4", "item": "fx:lantern", "heldBy": "golem"}],
        raw={"tags": ["ignore:golem", "ignore:baker"]},
    )

    # 05 (2.53s, 76f) [HARD CUT #1 — dawn next morning]: "Then I caught him stomping past my porch before sunrise."
    sb.add_shot(
        "05",
        shot="two_shot",
        subject="two:kid,golem-low",
        cut=True,
        blend=0.0,
        azimuth=-18,
        azimuth_to=8,
        min_d=5.8,
        fov=48,
        fov_to=44,
        card="Dawn reveal: kid catches slightly cracked golem-low stomping past porch with stolen lanterns",
        figs={
            "kid": {"walk": {"via": [[-18.8, 0.0, 1.8], [-17.4, 0.0, 2.0]], "frames": [0, 38]}, "facing": -75, "look": "golem-low"},
            "golem-low": {"walk": {"via": [[-16.0, 0.0, 2.8], [-13.6, 0.0, 2.8]], "frames": [0, 72]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "shock", "len": 76},
                {"kind": "doubleTake", "f": 20, "len": 26},
            ],
            "golem-low": [{"kind": "stomp", "f": 14, "len": 32}],
        },
        props=[{"id": "glnt5", "item": "fx:lantern", "heldBy": "golem-low"}],
    )

    # 06 (2.90s, 87f): "Giant iron arms carrying our lanterns straight toward the dark woods."
    sb.add_shot(
        "06",
        shot="low_angle",
        subject="golem-low",
        azimuth=-26,
        azimuth_to=-14,
        fov=46,
        fov_to=40,
        card="Low heroic/ominous track on golem carrying glowing lanterns East toward woods",
        figs={
            "kid": {"walk": {"via": ["prev", [-15.2, 0.0, 2.2]], "frames": [0, 62]}, "facing": -90, "look": "golem-low"},
            "golem-low": {"walk": {"via": ["prev", [-3.5, 0.0, 2.6]], "frames": [0, 84]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 87},
                {"kind": "lean", "f": 28, "len": 32},
            ],
            "golem-low": [{"kind": "carry", "f": 4, "len": 46}],
        },
        props=[{"id": "glnt6", "item": "fx:lantern", "heldBy": "golem-low"}],
        raw={"tags": ["ignore:kid"]},
    )

    # 07 (2.00s, 60f): "A deep crack split right down his heavy stone chest."
    sb.add_shot(
        "07",
        shot="medium",
        subject="golem-low",
        azimuth=-22,
        azimuth_to=-10,
        fov=38,
        fov_to=34,
        card="Tight push on golem chest revealing the fresh crackiness_low fissure (planted clue!)",
        figs={
            "golem-low": {"walk": {"via": ["prev", [-1.5, 0.0, 2.5]], "frames": [0, 44]}, "facing": -20},
            "kid": {"at": "prev", "facing": -90, "look": "golem-low"},
        },
        acts={
            "golem-low": [{"kind": "sigh", "f": 20, "len": 30}],
            "kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 60}],
        },
        props=[{"id": "glnt7", "item": "fx:lantern", "heldBy": "golem-low"}],
        raw={"glints": [{"actor": "golem-low", "f": 24, "mode": "hurt", "at": [0.0, 1.5, 0.0]}],
             "tags": ["ignore:kid"]},
    )

    # =========================================================================
    # ACT II: NO TRUST, SECRET INGOT & SUNSET MOB (08..14 | 17.53s -> 34.73s)
    # =========================================================================

    # 08 (2.53s, 76f) [HARD CUT #2 — forge plaza]: "Nobody trusted him anymore, not even the mayor with his sword."
    sb.add_shot(
        "08",
        shot="two_shot",
        subject="two:mayor,smith",
        cut=True,
        fov=46,
        fov_to=41,
        card="Mayor waving iron sword angrily beside blacksmith at forge plaza",
        figs={
            "mayor": {"at": [22.0, 0.0, 1.4], "facing": 40, "look": "smith"},
            "smith": {"at": [24.2, 0.0, 1.2], "facing": 65, "look": "mayor"},
            "kid": {"walk": {"via": [[18.0, 0.0, 2.4], [20.2, 0.0, 2.2]], "frames": [0, 56]}, "facing": -75, "look": "mayor"},
        },
        acts={
            "mayor": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 76},
                {"kind": "swordUp", "f": 18, "len": 36},
            ],
            "smith": [
                {"kind": "expr", "f": 0, "expr": "angry", "len": 76},
                {"kind": "nod", "f": 26, "len": 28},
            ],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 76},
                {"kind": "peek", "f": 40, "len": 28},
            ],
        },
        props=[{"id": "msw8", "item": "iron_sword", "heldBy": "mayor"}],
    )

    # 09 (2.53s, 76f): "I slipped one spare iron ingot quietly into my pocket."
    sb.add_shot(
        "09",
        shot="medium",
        subject="kid",
        azimuth=-72,
        azimuth_to=-58,
        fov=42,
        fov_to=36,
        card="Kid quietly picks up spare iron ingot from blacksmith barrel and tucks it into pocket",
        figs={
            "kid": {"walk": {"via": ["prev", [24.9, 0.0, 0.9]], "frames": [0, 24]}, "facing": -70, "look": "cam"},
            "mayor": {"at": "prev", "facing": 55, "look": "smith"},
            "smith": {"at": "prev", "facing": 65, "look": "mayor"},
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
        raw={"tags": ["ignore:mayor", "ignore:smith"]},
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
        card="Determined closeup on kid looking to camera while cracked golem passes edge of frame",
        figs={
            "kid": {"at": "prev", "facing": -20, "look": "cam"},
            "mayor": {"at": "prev", "facing": 55},
            "smith": {"at": "prev", "facing": 65},
            "golem-med": {"walk": {"via": [[30.5, 0.0, 2.2], [33.5, 0.0, 2.2]], "frames": [0, 68]}, "facing": -90},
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
        raw={"tags": ["ignore:mayor", "ignore:smith", "ignore:golem-med"]},
    )

    # 11 (2.63s, 79f): "By sunset, the angry townsfolk gathered beside the blacksmith forge."
    sb.add_shot(
        "11",
        set_name="village-sunset",
        shot="wide",
        subject="two:mayor,smith",
        fov=50,
        fov_to=44,
        card="Sunset mob gathers outside blacksmith forge with amber sky",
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
        shot="two_shot",
        subject="two:mayor,smith",
        fov=45,
        fov_to=40,
        card="Mayor, smith, girl raise blazing torches & iron swords together at sunset",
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
            "baker": [{"kind": "fist", "f": 30, "len": 32}],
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
        subject="two:mayor,smith",
        blend=0.0,
        azimuth=-18,
        azimuth_to=8,
        min_d=6.2,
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
        fov=42,
        fov_to=37,
        card="Kid crouches low and slips East past the edge of town while mob argues ahead",
        figs={
            "kid": {"walk": {"via": ["prev", [30.5, 0.0, 3.0]], "frames": [0, 60]}, "facing": -90, "look": "cam"},
            "mayor": {"walk": {"via": ["prev", [38.0, 0.0, 2.2]], "frames": [0, 60]}, "facing": -90},
            "smith": {"walk": {"via": ["prev", [39.5, 0.0, 1.8]], "frames": [0, 60]}, "facing": -90},
            "girl": {"walk": {"via": ["prev", [37.0, 0.0, 2.0]], "frames": [0, 60]}, "facing": -90},
            "baker": {"walk": {"via": ["prev", [36.0, 0.0, 1.2]], "frames": [0, 60]}, "facing": -90},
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
        raw={"tags": ["ignore:mayor", "ignore:smith", "ignore:girl", "ignore:baker"]},
    )

    # =========================================================================
    # ACT III: THE CANYON TRAIL & WALL REVEAL (15..20 | 34.73s -> 48.93s)
    # =========================================================================

    # 15 (2.57s, 77f): "Deep inside the pine canyon, heavy footsteps shook the dirt."
    sb.add_shot(
        "15",
        set_name="canyon-night",
        shot="three_quarter",
        subject="golem-high",
        blend=0.0,
        azimuth=-95,
        azimuth_to=-80,
        min_d=6.0,
        fov=46,
        fov_to=41,
        card="Heavy golem stomping down dark pine canyon trail leaving shaking dust puffs",
        figs={
            "golem-high": {"walk": {"via": [[-8.0, 0.0, 2.8], [-4.8, 0.0, 2.6]], "frames": [0, 74]}, "facing": -90},
            "kid": {"walk": {"via": [[-12.5, 0.0, 3.2], [-9.8, 0.0, 3.0]], "frames": [8, 74]}, "facing": -90, "look": "golem-high"},
        },
        acts={
            "golem-high": [{"kind": "stomp", "f": 16, "len": 38}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 77},
                {"kind": "crouch", "f": 10, "len": 60},
            ],
        },
        props=[{"id": "glnt15", "item": "fx:lantern", "heldBy": "golem-high"}],
        raw={"shake": [{"f": 18, "amp": 0.07, "len": 12}, {"f": 44, "amp": 0.07, "len": 12}]},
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
        card="Kid sneaks along stone cliff trail following golem's warm golden lantern glow",
        figs={
            "kid": {"walk": {"via": ["prev", [-5.5, 0.0, 2.8]], "frames": [0, 68]}, "facing": -90, "look": "golem-high"},
            "golem-high": {"walk": {"via": ["prev", [-1.5, 0.0, 2.4]], "frames": [0, 68]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 71},
                {"kind": "crouchRun", "f": 4, "len": 60},
            ],
            "golem-high": [{"kind": "carry", "f": 8, "len": 44}],
        },
        props=[{"id": "glnt16", "item": "fx:lantern", "heldBy": "golem-high"}],
    )

    # 17 (2.13s, 64f): "At the valley border, I froze behind a mossy oak."
    sb.add_shot(
        "17",
        set_name="canyon-night",
        shot="medium",
        subject="kid",
        blend=0.0,
        azimuth=-78,
        azimuth_to=-62,
        fov=40,
        fov_to=35,
        card="Kid ducks behind mossy oak at [8, 0, -3], peering out in pure shock",
        figs={
            "kid": {"walk": {"via": ["prev", [4.0, 0.0, 1.2]], "frames": [0, 32]}, "facing": -30, "look": "cam"},
            "golem-high": {"walk": {"via": ["prev", [11.5, 0.0, 2.0]], "frames": [0, 60]}, "facing": -90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 28},
                {"kind": "expr", "f": 29, "expr": "shock", "len": 35},
                {"kind": "peek", "f": 34, "len": 26},
            ],
            "golem-high": [{"kind": "carry", "f": 10, "len": 38}],
        },
        props=[{"id": "glnt17", "item": "fx:lantern", "heldBy": "golem-high"}],
        raw={"tags": ["ignore:golem-high"]},
    )

    # 18 (2.27s, 68f): "There was no secret pile of stolen treasure waiting inside."
    sb.add_shot(
        "18",
        set_name="canyon-night",
        shot="wide",
        subject="golem-high",
        blend=0.0,
        azimuth=-95,
        azimuth_to=-80,
        min_d=6.2,
        fov=48,
        fov_to=43,
        card="Camera sweeps East to golem at x=18 beside towering defense wall (NO treasure cave!)",
        figs={
            "kid": {"at": "prev", "facing": -85, "look": "golem-high"},
            "golem-high": {"walk": {"via": ["prev", [18.2, 0.0, 2.4]], "frames": [0, 56]}, "facing": -90},
        },
        acts={
            "kid": [{"kind": "doubleTake", "f": 18, "len": 26}],
            "golem-high": [{"kind": "reach", "f": 40, "target": [22.0, 2.2, 1.0], "len": 24}],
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
        subject="golem-high",
        blend=0.0,
        azimuth=-98,
        azimuth_to=-82,
        min_d=6.0,
        fov=48,
        fov_to=42,
        card="Heroic upward sweep on the towering wall glowing with every stolen town lantern",
        figs={
            "golem-high": {"walk": {"via": ["prev", [20.2, 0.0, 2.6]], "frames": [0, 20]}, "facing": -90},
            "kid": {"walk": {"via": ["prev", [13.5, 0.0, 2.4]], "frames": [0, 48]}, "facing": -90, "look": "golem-high"},
        },
        acts={
            "golem-high": [{"kind": "place", "f": 16, "target": [22.0, 3.5, 0.5]}],
            "kid": [{"kind": "lookUp", "f": 14, "len": 38}],
        },
        raw={
            "fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2], [23, 1, -2], [23, 1, 2]],
                       "f0": 0, "f1": 0, "smoke": False, "light": 1.5}],
            "tags": ["ignore:kid"],
        },
    )

    # 20 (2.37s, 71f): "Every stolen ingot held the broken canyon bridge together."
    sb.add_shot(
        "20",
        set_name="canyon-night",
        shot="three_quarter",
        subject="golem-high",
        blend=0.0,
        azimuth=-95,
        azimuth_to=-80,
        min_d=6.0,
        fov=46,
        fov_to=40,
        card="Showing iron block braces welded onto broken canyon bridge over dark chasm",
        figs={
            "golem-high": {"walk": {"via": ["prev", [21.2, 0.0, 3.3]], "frames": [0, 36]}, "facing": -90},
            "kid": {"walk": {"via": ["prev", [15.5, 0.0, 1.4]], "frames": [0, 46]}, "facing": -90, "look": "golem-high"},
        },
        acts={
            "golem-high": [{"kind": "clank", "f": 22, "len": 28}],
            "kid": [{"kind": "expr", "f": 0, "expr": "shock", "len": 71}, {"kind": "point", "f": 24, "target": [24.0, 0.5, 0.5], "len": 32}],
        },
        raw={"fires": [{"cells": [[22, 4, -4], [22, 4, -2], [22, 4, 0], [22, 4, 2]], "f0": 0, "f1": 0, "smoke": False, "light": 1.3}]},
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
        card="Three zombies lunge from East woods slamming straight into the x=22 iron gate!",
        figs={
            "golem-high": {"at": "prev", "facing": -90},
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
        card="Cracked golem blocks the bridge gap alone swinging giant arms to push zombies back",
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
        card="Zombie lands heavy blow on golem shoulder -> hurt glint + sparks + zombies driven off (poof)",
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
            "haste": [{"actor": "golem-high", "f0": 14, "f1": 46, "arm": "r", "n": 18, "color": "#ffaa44"}],
            "shake": [{"f": 14, "amp": 0.12, "len": 12}],
        },
    )

    # 24 (2.50s, 75f): "The angry townsfolk burst through the trees with swords raised high."
    sb.add_shot(
        "24",
        set_name="canyon-night",
        shot="wide",
        subject="two:smith,mayor",
        blend=0.0,
        azimuth=-18,
        azimuth_to=8,
        min_d=6.2,
        fov=50,
        fov_to=45,
        card="Angry townsfolk burst from West woods with raised swords & blazing torches",
        figs={
            "mayor": {"walk": {"via": [[14.5, 0.0, 2.4], [17.6, 0.0, 2.6]], "frames": [0, 54]}, "facing": -90, "look": "golem-high"},
            "smith": {"walk": {"via": [[12.5, 0.0, 2.2], [15.8, 0.0, 2.2]], "frames": [0, 56]}, "facing": -90, "look": "golem-high"},
            "girl": {"walk": {"via": [[11.5, 0.0, 1.0], [14.8, 0.0, 1.2]], "frames": [0, 58]}, "facing": -90, "look": "golem-high"},
            "baker": {"walk": {"via": [[10.8, 0.0, 1.2], [14.0, 0.0, 1.4]], "frames": [0, 60]}, "facing": -90, "look": "golem-high"},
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
        subject="two:mayor,golem-high",
        blend=0.0,
        azimuth=-10,
        azimuth_to=15,
        min_d=6.0,
        fov=56,
        fov_to=52,
        card="Townsfolk freeze in shock seeing the lantern wall & drop their iron swords to the dirt",
        figs={
            "mayor": {"at": "prev", "facing": -90, "look": "golem-high"},
            "smith": {"at": "prev", "facing": -90, "look": "golem-high"},
            "girl": {"at": "prev", "facing": -90, "look": "golem-high"},
            "baker": {"at": "prev", "facing": -90, "look": "golem-high"},
            "kid": {"at": "prev", "facing": -85, "look": "golem-high"},
            "golem-high": {"at": "prev", "facing": 90},
        },
        acts={
            "mayor": [{"kind": "expr", "f": 0, "expr": "shock", "len": 75}, {"kind": "doubleTake", "f": 14, "len": 26}],
            "smith": [{"kind": "expr", "f": 0, "expr": "shock", "len": 75}, {"kind": "headDrop", "f": 28, "len": 30}],
            "girl": [{"kind": "expr", "f": 0, "expr": "sad", "len": 75}, {"kind": "headGrab", "f": 26, "len": 30}],
            "baker": [{"kind": "sigh", "f": 24, "len": 32}],
            "kid": [{"kind": "nod", "f": 20, "len": 24}],
            "golem-high": [{"kind": "headDrop", "f": 30, "len": 32}],
        },
        props=[
            {"id": "msw25", "item": "iron_sword", "heldBy": "mayor"},
            {"id": "gsw25", "item": "iron_sword", "heldBy": "girl"},
            {"id": "str25", "item": "fx:torch", "heldBy": "smith"},
            {"id": "btr25", "item": "fx:torch", "heldBy": "baker"},
        ],
        raw={
            "held": {
                "mayor": [{"f": 0, "item": "msw25"}, {"f": 36, "item": None}],
                "girl": [{"f": 0, "item": "gsw25"}, {"f": 40, "item": None}],
            },
            "items": [
                {"item": "iron_sword", "from": [16.8, 1.0, 2.2], "land": [17.1, 0.0, 2.6], "f": 36, "arc": 0.25},
                {"item": "iron_sword", "from": [13.8, 1.0, 1.0], "land": [14.1, 0.0, 1.4], "f": 40, "arc": 0.25},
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
        azimuth=26,
        azimuth_to=14,
        fov=38,
        fov_to=34,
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
        card="Kid sprints up with the hidden iron ingot and presses it into golem's cracked chest",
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

    # 29 (3.30s, 99f) [HARD CUT #3 — repaired golem reveal]: "Warm golden sparks swirled around him until every crack disappeared."
    sb.add_shot(
        "29",
        set_name="canyon-night",
        shot="medium",
        subject="golem",
        cut=True,
        azimuth=75,
        azimuth_to=90,
        fov=42,
        fov_to=37,
        card="Healed clean golem stands tall while warm golden sparks swirl around his whole body",
        figs={
            "golem": {"at": [21.2, 0.0, 3.3], "facing": 90},
            "kid": {"at": [19.4, 0.0, 2.6], "facing": -85, "look": "golem"},
            "mayor": {"at": [16.5, 0.0, 1.4], "facing": -90, "look": "golem"},
            "smith": {"at": "prev", "facing": -90, "look": "golem"},
            "girl": {"at": [14.5, 0.0, 0.8], "facing": -90, "look": "golem"},
            "baker": {"at": "prev", "facing": -90, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "armsUp", "f": 24, "len": 46}],
            "kid": [{"kind": "expr", "f": 0, "expr": "happy_tears", "len": 99}, {"kind": "lookUp", "f": 18, "len": 46}],
            "mayor": [{"kind": "thumbsUp", "f": 36, "len": 38}],
            "smith": [{"kind": "bounce", "f": 40, "n": 2, "every": 14, "hop": 0.2}],
            "girl": [{"kind": "expr", "f": 0, "expr": "excited", "len": 99}, {"kind": "wave", "f": 44, "side": "r", "len": 32}],
            "baker": [{"kind": "nod", "f": 38, "len": 30}],
        },
        props=[{"id": "gpoppy29", "item": "poppy", "heldBy": "golem"}],
        raw={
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
        subject="two:kid,golem",
        fov=50,
        fov_to=44,
        card="Golden sunrise warms canyon barricade as whole town gathers warmly around golem & kid",
        figs={
            "golem": {"at": "prev", "facing": 90},
            "kid": {"at": "prev", "facing": -85, "look": "golem"},
            "mayor": {"walk": {"via": ["prev", [17.4, 0.0, 0.6]], "frames": [0, 56]}, "facing": -75, "look": "golem"},
            "smith": {"walk": {"via": ["prev", [17.0, 0.0, 2.8]], "frames": [0, 58]}, "facing": -105, "look": "golem"},
            "girl": {"walk": {"via": ["prev", [15.8, 0.0, 0.4]], "frames": [0, 62]}, "facing": -80, "look": "golem"},
            "baker": {"walk": {"via": ["prev", [15.5, 0.0, 2.2]], "frames": [0, 64]}, "facing": -95, "look": "golem"},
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
