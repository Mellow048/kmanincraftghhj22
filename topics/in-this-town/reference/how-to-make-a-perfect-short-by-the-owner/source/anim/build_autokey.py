#!/usr/bin/env python3
"""
Complete 35-shot remaster for `in-this-town-except-me` (`InThisTownExceptMe`).

Every camera angle keeps the open South (+Z) street/clearing unobstructed:
  - When actor facing = -90 (+X East), negative azimuth (-10..-36) stays +Z South!
  - When actor facing = +90 (-X West), positive azimuth (+10..+36) stays +Z South!
  - Forest rain/mercy beats stagger golem-cracked slightly North [35.8, 0, 3.2] and kid
    slightly South [37.4, 0, 4.6] (facing +42) so +Z closeups NEVER get blocked!
  - Multi-sub-shot reversals use clean "move": "cut" inside continuous dissolve slots
    where sweeping 180 deg across actors would put the new subject BEHIND the lens.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402

CAST = {
    "golem": {"mob": "iron_golem", "h": 2.7},
    "golem-cracked-low": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_low"], "h": 2.7},
    "golem-cracked-med": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_medium"], "h": 2.7},
    "golem-cracked": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"], "h": 2.7},
    "kid": {"mob": "zombie_villager", "baby": True, "h": 1.0},
    "vkid1": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "vkid2": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "elder1": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "mom": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "pig1": {"mob": "pig", "h": 0.9},
    "pig2": {"mob": "pig", "h": 0.9},
    "pigbaby": {"mob": "pig", "baby": True, "h": 0.45},
    "z1": {"mob": "zombie", "h": 1.95},
    "z2": {"mob": "zombie", "h": 1.95},
    "z3": {"mob": "zombie", "h": 1.95},
    "z4": {"mob": "zombie", "h": 1.95},
    "z5": {"mob": "zombie", "h": 1.95},
    "z6": {"mob": "zombie", "h": 1.95},
    "z7": {"mob": "zombie", "h": 1.95},
    "z8": {"mob": "zombie", "h": 1.95},
}


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="village-day")

    # =========================================================================
    # ACT I: CURVED VILLAGE REJECTION (01..06 | 0.00s -> 16.33s)
    # =========================================================================

    # 01 (0.00-1.77s, 53f): "In this town, I was hated by others."
    sb.add_shot(
        "01",
        shot="face_closeup",
        subject="kid",
        fov=38,
        fov_to=35,
        elevation=3,
        card="Hook: isolated green baby zombie at West cottage curve [-26.5,0,6.2] while flower delivery begins",
        figs={
            "kid": {"at": [-26.5, 0.0, 6.2], "facing": 0, "look": "cam"},
            "golem": {"at": [-17.6, 0.0, 4.8], "facing": -90},
            "vkid1": {"at": [-14.2, 0.0, 3.4], "facing": 65},
            "vkid2": {"at": [-9.5, 0.0, 3.1], "facing": 75},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 53},
                {"kind": "sigh", "f": 10, "len": 26},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem"}],
    )

    # 02 (1.77-6.07s, 129f): "Every morning, the iron golem walked down the curving lane handing red flowers to all the other kids."
    sb.add_shot(
        "02",
        shot="three_quarter",
        subject="golem",
        card="Track golem down curved road -> sub-cut two_shot on gifting red poppy to vkid1 (+Z South camera!)",
        figs={
            "golem": {"walk": {"via": [[-17.6, 0.0, 4.8], [-15.4, 0.0, 3.8]], "frames": [0, 68]}, "facing": -90, "look": "vkid1"},
            "vkid1": {"at": [-14.2, 0.0, 3.4], "facing": 65, "look": "golem"},
            "vkid2": {"at": [-9.5, 0.0, 3.1], "facing": 75, "look": "golem"},
            "kid": {"walk": {"via": [[-26.5, 0.0, 6.2], [-17.2, 0.0, 4.4]], "frames": [10, 120]}, "facing": -90, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "reach", "f": "@handing", "target": [-14.2, 0.9, 3.4], "len": 30}],
            "vkid1": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 129},
                {"kind": "bounce", "f": "@handing", "n": 2, "every": 14, "hop": 0.25},
            ],
            "kid": [{"kind": "expr", "f": 0, "expr": "happy", "len": 129}],
        },
        props=[
            {"id": "gpoppy", "item": "poppy", "heldBy": "golem"},
            {"id": "v1poppy", "item": "poppy", "heldBy": "vkid1"},
        ],
        raw={
            "held": {
                "golem": [{"f": 0, "item": "gpoppy"}],
                "vkid1": [{"f": 0, "item": None}, {"f": "@handing", "item": "v1poppy"}],
            },
            "glints": [{"actor": "vkid1", "f": "@handing", "kind": "joy"}],
            "tags": ["ignore:vkid2"],
        },
        compose={"see": [{"id": "golem", "f": [12, "end"]}, {"id": "vkid1", "f": ["@handing", "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "three_quarter", "subject": "golem", "start": 0, "end": "@handing", "azimuth": -28, "azimuthTo": -14, "fov": 46, "fovTo": 42, "headroom": 0.26},
                {"shot": "two_shot", "move": "cut", "subject": {"at": [-14.8, 0.7, 3.6], "facing": 0, "h": 2.7, "min_d": 7.6}, "start": "@handing", "size": "wide", "azimuth": -12, "azimuthTo": 10, "elevation": 6, "elevationTo": 4, "fov": 54, "fovTo": 50, "headroom": 0.34},
            ]
        },
    )

    # 03 (6.07-8.50s, 73f): "I walked right up, hoping he would give me one too."
    sb.add_shot(
        "03",
        shot="three_quarter",
        subject="kid",
        card="Clear +Z South foreground view (no behind-house/golem clipping!) as kid walks up hoping for a flower",
        figs={
            "kid": {"walk": {"via": [[-17.2, 0.0, 4.4], [-14.2, 0.0, 3.8]], "frames": [0, 58]}, "facing": -90, "look": "golem"},
            "golem": {"walk": {"via": [[-15.4, 0.0, 3.8], [-12.5, 0.0, 3.6]], "frames": [0, 42]}, "facing": 85, "look": "kid"},
            "vkid2": {"at": [-9.5, 0.0, 3.1], "facing": 75, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 45},
                {"kind": "expr", "f": 46, "expr": "worried", "len": 27},
                {"kind": "wave", "f": "@hoping", "side": "r", "len": 22},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem"}],
        raw={"tags": ["lead:kid", "ignore:vkid2", "exit:vkid1@0-end"]},
        compose={"see": [{"id": "kid", "f": [8, "end"]}, {"id": "golem", "f": [8, 22]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "two_shot", "move": "cut", "subject": {"at": [-14.8, 0.8, 3.8], "facing": 0, "h": 2.7, "min_d": 9.8}, "start": 0, "end": "@hoping", "size": "wide", "azimuth": 4, "azimuthTo": 14, "elevation": 8, "elevationTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.34},
                {"shot": "three_quarter", "move": "cut", "subject": "kid", "start": "@hoping", "size": "full", "sizeTo": "medium", "azimuth": -62, "azimuthTo": -48, "elevation": 6, "elevationTo": 4, "fov": 48, "fovTo": 44, "headroom": 0.28},
            ]
        },
    )

    # 04 (8.50-11.13s, 79f): "He stopped right above me and stared straight down at my face."
    sb.add_shot(
        "04",
        shot="low_angle",
        subject="golem",
        card="Low angle golem staring down -> clean internal cut to kid worried reaction closeup",
        figs={
            "golem": {"at": [-12.5, 0.0, 3.6], "facing": 85, "look": "kid"},
            "kid": {"at": [-14.2, 0.0, 3.8], "facing": -85, "look": "golem"},
            "vkid2": {"at": [-9.5, 0.0, 3.1], "facing": 75, "look": "golem"},
        },
        acts={
            "kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 79}],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem"}],
        raw={"tags": ["lead:kid", "exit:golem@28-end", "ignore:vkid2"]},
        compose={"see": [{"id": "golem", "f": [14, 28]}, {"id": "kid", "f": [44, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "low_angle", "move": "cut", "subject": {"at": [-13.4, 0.8, 3.7], "facing": 0, "h": 2.7, "min_d": 7.6}, "start": 0, "end": "@stared", "size": "wide", "azimuth": -18, "azimuthTo": 8, "elevation": -6, "elevationTo": -10, "fov": 54, "fovTo": 48, "headroom": 0.34},
                {"shot": "reaction_closeup", "move": "cut", "subject": "face:kid", "start": "@stared", "azimuth": -66, "azimuthTo": -48, "elevation": 14, "elevationTo": 18, "fov": 42, "fovTo": 36, "headroom": 0.24},
            ]
        },
    )

    # 05 (11.13-13.27s, 64f): "I felt so small I looked down at my shoes."
    sb.add_shot(
        "05",
        shot="face_closeup",
        subject="face:kid",
        fov=40,
        fov_to=34,
        elevation=14,
        elevation_to=20,
        azimuth=-20,
        azimuth_to=-8,
        card="Kid looks down at his own shoes in humiliation",
        figs={
            "kid": {"at": [-14.2, 0.0, 3.8], "facing": -40, "look": [-13.9, 0.05, 4.1]},
            "golem": {"at": [-12.5, 0.0, 3.6], "facing": 85, "look": "kid"},
            "vkid2": {"at": [-9.5, 0.0, 3.1], "facing": 75, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 64},
                {"kind": "headDrop", "f": "@looked", "len": 40},
                {"kind": "sigh", "f": 10, "len": 28},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem"}],
        raw={"tags": ["lead:kid", "ignore:vkid2"]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
    )

    # 06 (13.27-16.33s, 92f): "Then he walked right past me and gave the flower to the kid beside me instead."
    sb.add_shot(
        "06",
        shot="two_shot",
        subject="two:golem,vkid2",
        card="South +Z open corridor: Golem walks past kid and gifts flower to vkid2 at [-9.2,0,3.8]",
        figs={
            "kid": {"at": [-14.2, 0.0, 3.8], "facing": -85, "look": "golem"},
            "golem": {"walk": {"via": [[-12.5, 0.0, 3.6], [-11.0, 0.0, 3.3]], "frames": [0, 42]}, "facing": -90, "look": "vkid2"},
            "vkid2": {"walk": {"via": [[-9.5, 0.0, 3.1], [-9.2, 0.0, 3.8]], "frames": [0, 34]}, "facing": 80, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "reach", "f": "@gave", "target": [-9.2, 0.85, 3.8], "len": 32}],
            "vkid2": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 92},
                {"kind": "bounce", "f": "@gave", "n": 2, "every": 12, "hop": 0.25},
            ],
            "kid": [{"kind": "expr", "f": 0, "expr": "sad", "len": 92}],
        },
        props=[
            {"id": "gpoppy", "item": "poppy", "heldBy": "golem"},
            {"id": "v2poppy", "item": "poppy", "heldBy": "vkid2"},
        ],
        raw={
            "held": {
                "golem": [{"f": 0, "item": "gpoppy"}, {"f": "@gave", "item": None}],
                "vkid2": [{"f": 0, "item": None}, {"f": "@gave", "item": "v2poppy"}],
            },
            "glints": [{"actor": "vkid2", "f": "@gave", "kind": "joy"}],
            "tags": ["lead:golem"],
        },
        compose={"see": [{"id": "golem", "f": [8, "end"]}, {"id": "vkid2", "f": ["@gave", "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "subject": {"at": [-11.2, 0.7, 3.5], "facing": 0, "h": 2.7, "min_d": 7.8}, "start": 0, "end": "@gave", "azimuth": -24, "azimuthTo": -12, "fov": 56, "fovTo": 52, "headroom": 0.34},
                {"shot": "wide", "move": "cut", "subject": {"at": [-10.2, 0.6, 3.5], "facing": 0, "h": 2.6, "min_d": 6.8}, "start": "@gave", "azimuth": -12, "azimuthTo": 14, "elevation": 6, "elevationTo": 4, "fov": 54, "fovTo": 48, "headroom": 0.32},
            ]
        },
    )

    # =========================================================================
    # ACT II: COPYING KIDS, BAKERY & WATER WELL REFLECTION (07..12 | 16.33s -> 35.50s)
    # =========================================================================

    # 07 (16.33-20.10s, 113f): "Maybe I just wasn't acting like them, so I tried copying everything the other kids did."
    sb.add_shot(
        "07",
        shot="high_angle",
        subject="kid",
        card="vkid1/vkid2 waving cheerfully -> crisp cut at @copying (~f60) onto kid copying their waves",
        figs={
            "kid": {"walk": {"via": [[-14.2, 0.0, 3.8], [-5.2, 0.0, 3.4]], "frames": [0, 56]}, "facing": -90, "look": "vkid1"},
            "vkid1": {"at": [-3.0, 0.0, 2.5], "facing": 40, "look": "vkid2"},
            "vkid2": {"at": [-1.2, 0.0, 2.3], "facing": -40, "look": "vkid1"},
        },
        acts={
            "vkid1": [{"kind": "wave", "f": 10, "side": "r", "len": 45}, {"kind": "expr", "f": 0, "expr": "happy", "len": 113}],
            "vkid2": [{"kind": "wave", "f": 14, "side": "l", "len": 45}, {"kind": "expr", "f": 0, "expr": "happy", "len": 113}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 113},
                {"kind": "wave", "f": "@copying", "side": "r", "len": 42},
                {"kind": "wave", "f": "@copying", "side": "l", "len": 42},
            ],
        },
        raw={"tags": ["lead:kid", "exit:kid@0-68", "exit:vkid1@48-end", "exit:vkid2@48-end"]},
        compose={"see": [{"id": "vkid1", "f": [8, 46]}, {"id": "kid", "f": [68, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "move": "cut", "subject": {"at": [-2.1, 0.5, 2.4], "facing": 0, "h": 1.4, "min_d": 5.8}, "start": 0, "end": "@copying", "azimuth": -12, "azimuthTo": 12, "fov": 50, "fovTo": 46, "headroom": 0.28},
                {"shot": "medium", "move": "cut", "subject": "kid", "start": "@copying", "size": "full", "sizeTo": "medium", "azimuth": -22, "azimuthTo": -10, "fov": 46, "fovTo": 40, "headroom": 0.26},
            ]
        },
    )

    # 08 (20.10-22.70s, 78f): "I waved and hopped along behind them while they laughed and played."
    sb.add_shot(
        "08",
        shot="follow_rear",
        subject="kid",
        card="Natural 2.3 m/s joyful hop behind playing villager kids across Town Square",
        figs={
            "vkid1": {"walk": {"via": [[-3.0, 0.0, 2.5], [3.6, 0.0, 2.4]], "frames": [0, 74]}, "facing": -90, "look": "vkid2"},
            "vkid2": {"walk": {"via": [[-1.2, 0.0, 2.3], [5.8, 0.0, 2.2]], "frames": [0, 74]}, "facing": -90, "look": "vkid1"},
            "kid": {"walk": {"via": [[-5.2, 0.0, 3.4], [1.2, 0.0, 3.0]], "frames": [0, 74]}, "facing": -90, "look": "vkid1"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 78},
                {"kind": "wave", "f": 4, "side": "r", "len": 55},
                {"kind": "panicJump", "f": 10, "n": 4, "every": 15, "hop": 0.24},
            ],
            "vkid1": [{"kind": "bounce", "f": "@while", "n": 2, "every": 14, "hop": 0.24}, {"kind": "expr", "f": 0, "expr": "happy", "len": 78}],
            "vkid2": [{"kind": "bounce", "f": "@while", "n": 2, "every": 14, "hop": 0.24}, {"kind": "expr", "f": 0, "expr": "happy", "len": 78}],
        },
        raw={"tags": ["lead:kid"]},
        compose={"see": [{"id": "kid", "f": [8, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "move": "cut", "subject": "kid", "start": 0, "end": "@while", "size": "wide", "azimuth": -18, "azimuthTo": -8, "fov": 56, "fovTo": 52, "headroom": 0.34},
                {"shot": "wide", "move": "cut", "subject": {"at": [-0.2, 0.6, 2.8], "facing": 0, "h": 1.6, "min_d": 9.8}, "start": "@while", "size": "wide", "azimuth": -10, "azimuthTo": 10, "fov": 60, "fovTo": 56, "headroom": 0.34},
            ]
        },
    )

    # 09 (22.70-26.07s, 101f): "I even carried warm bread straight from the bakery to share with the villagers."
    sb.add_shot(
        "09",
        shot="prop_closeup",
        subject="kid",
        card="Kid carries warm bakery bread -> offers toward elder1 & mom with wide generous headroom",
        figs={
            "kid": {"walk": {"via": [[1.2, 0.0, 3.0], [9.6, 0.0, 1.8], [12.4, 0.0, 2.2]], "frames": [0, 50]}, "facing": -90, "look": "elder1"},
            "elder1": {"at": [14.2, 0.0, 2.1], "facing": 85, "look": "kid"},
            "mom": {"at": [15.4, 0.0, 3.1], "facing": 75, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 101},
                {"kind": "reach", "f": "@share", "target": [14.2, 0.85, 2.1], "len": 35},
            ],
        },
        props=[{"id": "bread", "item": "bread", "heldBy": "kid"}],
        raw={"tags": ["lead:kid", "exit:vkid1@0-end", "exit:vkid2@0-end"]},
        compose={"see": [{"id": "kid", "f": [10, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "subject": "kid", "start": 0, "end": "@share", "size": "wide", "azimuth": -30, "azimuthTo": -14, "fov": 54, "fovTo": 50, "headroom": 0.36},
                {"shot": "two_shot", "move": "cut", "subject": {"at": [13.0, 0.6, 2.2], "facing": 0, "h": 2.0, "min_d": 7.6}, "start": "@share", "size": "wide", "azimuth": -18, "azimuthTo": -8, "fov": 56, "fovTo": 52, "headroom": 0.36},
            ]
        },
    )

    # 10 (26.07-29.30s, 97f): "Nobody even looked at me. They shook their heads and shut their doors."
    sb.add_shot(
        "10",
        shot="reaction_closeup",
        subject="elder1",
        card="Fixed +Z facing=0 world framing on Elder & mom walking away -> clean cut onto crushed kid holding bread",
        figs={
            "elder1": {"walk": {"via": [[14.2, 0.0, 2.1], [17.8, 0.0, 2.0]], "frames": [42, 92]}, "facing": 85},
            "mom": {"walk": {"via": [[15.4, 0.0, 3.1], [19.0, 0.0, 3.0]], "frames": [45, 92]}, "facing": 75},
            "kid": {"at": [12.4, 0.0, 2.2], "facing": -85, "look": "elder1"},
        },
        acts={
            "elder1": [{"kind": "headShake", "f": "@shook", "len": 30}, {"kind": "expr", "f": 0, "expr": "worried", "len": 97}],
            "mom": [{"kind": "headShake", "f": "@shook", "len": 30}, {"kind": "expr", "f": 0, "expr": "worried", "len": 97}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 97},
                {"kind": "headDrop", "f": "@shut", "len": 36},
            ],
        },
        props=[{"id": "bread", "item": "bread", "heldBy": "kid"}],
        raw={"tags": ["lead:kid", "exit:elder1@36-end", "exit:mom@36-end"]},
        compose={"see": [{"id": "elder1", "f": [8, 36]}, {"id": "kid", "f": [68, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "subject": {"at": [15.5, 0.8, 2.5], "facing": 0, "h": 2.0, "min_d": 6.6}, "start": 0, "end": "@shut", "azimuth": -16, "azimuthTo": 16, "fov": 52, "fovTo": 48, "headroom": 0.30},
                {"shot": "medium", "move": "cut", "subject": "kid", "start": "@shut", "size": "full", "sizeTo": "medium", "azimuth": -22, "azimuthTo": -10, "elevation": 10, "elevationTo": 14, "fov": 46, "fovTo": 40, "headroom": 0.28},
            ]
        },
    )

    # 11 (29.30-31.93s, 79f): "Then I walked to the village well and looked down into the water."
    sb.add_shot(
        "11",
        shot="lead_front",
        subject="kid",
        fov=54,
        fov_to=50,
        elevation=18,
        elevation_to=26,
        azimuth=-14,
        azimuth_to=4,
        card="Walk to Well North rim [21.8, 0, -0.45] beside vkid1 cleanly and look down into water",
        figs={
            "kid": {"walk": {"via": [[12.4, 0.0, 2.2], [18.5, 0.0, 0.8], [21.8, 0.0, -0.45]], "frames": [0, 56]}, "facing": 0, "look": [21.8, -0.6, 1.2]},
            "vkid1": {"at": [22.8, 0.0, -0.45], "facing": 0, "look": [22.8, -0.6, 1.2]},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 79},
                {"kind": "headDrop", "f": "@looked", "len": 32},
            ],
            "vkid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": 79}],
        },
        raw={
            "waterReflections": [
                {"actor": "vkid1", "waterY": -0.04, "alpha": 0.68, "tint": "#6caad8", "zOffset": 0.72},
                {"actor": "kid", "waterY": -0.04, "alpha": 0.72, "tint": "#579880", "zOffset": 0.72},
            ],
            "tags": ["lead:kid", "exit:elder1@0-end", "exit:mom@0-end"],
        },
        compose={"see": [{"id": "kid", "f": [8, "end"]}], "open": False},
        cam_overrides={"size": "wide", "headroom": 0.30},
    )

    # 12 (31.93-35.50s, 107f): "In the reflection, their faces were smooth and clean, while mine was ugly mossy green."
    sb.add_shot(
        "12",
        shot="high_angle",
        subject={"at": [22.3, -0.15, 0.35], "facing": 0, "h": 1.8, "min_d": 4.8},
        card="SIGNATURE REFLECTION: crisp angled downward framing showing real vkid1 & kid AND BOTH inverted faces shimmering side-by-side in water!",
        figs={
            "vkid1": {"at": [22.8, 0.0, -0.45], "facing": 0, "look": [22.8, -0.8, 1.0], "tilt": [18, 0]},
            "kid": {"at": [21.8, 0.0, -0.45], "facing": 0, "look": [21.8, -0.8, 1.0], "tilt": [18, 0]},
        },
        acts={
            "vkid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": 107}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 56},
                {"kind": "expr", "f": "@green", "expr": "shock", "len": 50},
                {"kind": "headGrab", "f": "@green", "len": 40},
            ],
        },
        raw={
            "waterReflections": [
                {"actor": "vkid1", "waterY": -0.04, "alpha": 0.74, "tint": "#6caad8", "zOffset": 0.72},
                {"actor": "kid", "waterY": -0.04, "alpha": 0.78, "tint": "#579880", "zOffset": 0.72},
            ],
            "tags": ["clear", "lead:kid"],
        },
        compose={"see": [{"id": "kid", "f": [10, "end"]}, {"id": "vkid1", "f": [10, 62]}], "open": False},
        cam_overrides={
            "shots": [
                {
                    "shot": "high_angle",
                    "subject": {"at": [22.4, -0.15, 0.35], "facing": 0, "h": 1.8, "min_d": 4.8},
                    "start": 0,
                    "end": "@mine",
                    "size": "wide",
                    "azimuth": -8,
                    "azimuthTo": 8,
                    "elevation": 36,
                    "elevationTo": 34,
                    "fov": 52,
                    "fovTo": 48,
                    "headroom": 0.28,
                    "keepAngle": True,
                },
                {
                    "shot": "high_angle",
                    "subject": {"at": [21.7, -0.10, 0.30], "facing": 0, "h": 1.4, "min_d": 2.9},
                    "start": "@mine",
                    "blend": 0.25,
                    "size": "wide",
                    "azimuth": 6,
                    "azimuthTo": -4,
                    "elevation": 32,
                    "elevationTo": 30,
                    "fov": 40,
                    "fovTo": 35,
                    "headroom": 0.28,
                    "keepAngle": True,
                },
            ]
        },
    )

    # =========================================================================
    # ACT III: PIG FARM MUD BATH & ACCEPTANCE PAYOFF (13..17 | 35.50s -> 51.83s)
    # =========================================================================

    # 13 (35.50-39.00s): "Then I looked behind the pig farm, where thick brown mud filled every inch of the pen."
    sb.add_shot(
        "13",
        shot="wide",
        subject="kid",
        card="NO static stall! Bright-green kid trots along pig-pen fence watching pigs splash mud -> tight excited idea reaction!",
        figs={
            "kid": {"walk": {"via": [[35.6, 0.0, 2.5], [37.4, 0.0, 2.4]], "frames": [0, 38]}, "facing": -90, "look": "pig1"},
            "pig1": {"at": [41.6, 0.0, 1.8], "facing": 80},
            "pig2": {"at": [42.6, 0.0, 3.0], "facing": 60},
            "pigbaby": {"at": [41.2, 0.0, 2.6], "facing": 85},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": "@where"},
                {"kind": "expr", "f": "@where", "expr": "excited", "len": 75},
                {"kind": "idea", "f": "@where", "len": 30},
            ],
            "pig1": [{"kind": "bounce", "f": 10, "n": 4, "every": 14, "hop": 0.25}],
            "pigbaby": [{"kind": "bounce", "f": 16, "n": 4, "every": 14, "hop": 0.22}],
        },
        raw={
            "mudTints": {"kid": [[0, 0.0], ["end", 0.0]]},
            "bursts": [
                {"f": "@filled", "at": [41.4, 0.15, 2.2], "colors": ["#6b472d", "#4f321f", "#845b3e"], "n": 16, "speed": 2.4, "size": 0.11},
            ],
            "glints": [{"actor": "kid", "f": "@where", "kind": "realise"}],
            "tags": ["clear", "lead:kid", "exit:vkid1@0-end"],
        },
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "high_angle", "move": "cut", "subject": {"at": [38.2, 0.5, 2.4], "facing": 0, "h": 2.0, "min_d": 10.4}, "start": 0, "end": "@filled", "size": "wide", "azimuth": -8, "azimuthTo": 8, "elevation": 28, "elevationTo": 22, "fov": 56, "fovTo": 52, "headroom": 0.30, "keepAngle": True},
                {"shot": "reaction_closeup", "move": "cut", "subject": "face:kid", "start": "@filled", "azimuth": -18, "azimuthTo": -6, "elevation": 6, "elevationTo": 4, "fov": 36, "fovTo": 32, "headroom": 0.22},
            ]
        },
    )

    # 14 (39.00-42.40s): "I jumped straight in, scooped the mud up, and rubbed it over my arms and face."
    sb.add_shot(
        "14",
        shot="dutch",
        subject="kid",
        card="Kid stays 100% GREEN mid-air until splash impact (@scooped - 2) -> close track + mud splash + happy mud-rubbing closeup!",
        figs={
            "kid": {
                "keys": [
                    {"f": 0, "at": [37.4, 0.0, 2.4], "facing": -90, "look": "pig1"},
                    {"f": "@jumped", "at": [38.0, 0.0, 2.3], "facing": -90},
                    {"f": "@scooped + 4", "at": [39.2, 0.0, 2.2], "facing": -90, "arc": 1.35, "look": "cam"},
                    {"f": 52, "at": [39.2, 0.0, 2.2], "facing": 0, "look": "cam"},
                    {"f": "end", "at": [39.2, 0.0, 2.2], "facing": 0, "look": "cam"},
                ]
            },
            "pig1": {"at": [41.6, 0.0, 1.8], "facing": 80},
            "pig2": {"at": [42.6, 0.0, 3.0], "facing": 60},
            "pigbaby": {"at": [41.2, 0.0, 2.6], "facing": 85},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "excited", "len": 102},
                {"kind": "brushShoulder", "f": "@scooped + 4", "len": 26},
                {"kind": "wipeBrow", "f": "@rubbed", "len": 38},
            ],
        },
        raw={
            "mudTints": {"kid": [[0, 0.0], ["@scooped + 2", 0.0], ["@scooped + 7", 0.85], ["@rubbed", 1.0], ["end", 1.0]]},
            "bursts": [
                {"f": "@scooped + 4", "at": [39.2, 0.1, 2.2], "colors": ["#6b472d", "#4f321f", "#845b3e"], "n": 24, "speed": 2.8, "size": 0.12},
                {"f": "@rubbed", "at": [39.2, 0.65, 2.2], "colors": ["#6b472d", "#583923"], "n": 12, "speed": 1.5, "size": 0.08},
            ],
            "tags": ["airborne:kid@8-56", "lead:kid"],
        },
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "subject": {"at": [37.8, 0.6, 2.3], "facing": 0, "h": 2.2, "min_d": 7.6}, "start": 0, "end": "@rubbed", "size": "wide", "azimuth": -8, "azimuthTo": 8, "elevation": 14, "elevationTo": 10, "fov": 52, "fovTo": 46, "headroom": 0.34},
                {"shot": "face_closeup", "move": "cut", "subject": "face:kid", "start": "@rubbed", "azimuth": -8, "azimuthTo": 8, "elevation": 3, "elevationTo": 1, "fov": 42, "fovTo": 36, "headroom": 0.24},
            ]
        },
    )

    # 15 (42.40-44.50s, 63f): "My green zombie skin was finally gone."
    sb.add_shot(
        "15",
        shot="medium",
        subject="kid",
        fov=44,
        fov_to=36,
        azimuth=-8,
        azimuth_to=6,
        card="Kid looks at muddy brown arms in delight — zombie green completely covered!",
        figs={
            "kid": {"at": [39.2, 0.0, 2.2], "facing": 0, "look": "cam"},
            "pigbaby": {"at": [41.8, 0.0, 2.6], "facing": 85},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 63},
                {"kind": "lookHands", "f": 4, "len": 28},
                {"kind": "thumbsUp", "f": "@gone", "len": 28},
            ],
        },
        raw={
            "mudTints": {"kid": [[0, 1.0], ["end", 1.0]]},
            "glints": [{"actor": "kid", "f": "@gone", "kind": "joy"}],
            "tags": ["lead:kid", "exit:pig1@0-end", "exit:pig2@0-end", "exit:pigbaby@0-end"],
        },
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={"size": "full", "sizeTo": "medium", "headroom": 0.24},
    )

    # 16 (44.50-48.07s, 107f): "Nervous, I walked back into the square, and for the first time nobody ran away."
    sb.add_shot(
        "16",
        shot="three_quarter",
        subject="kid",
        card="Clean whip-free arrival back into Town Square (preserving multi-shot sub-cuts!): muddy kid greeted warmly by villagers!",
        figs={
            "kid": {"walk": {"via": [[0.5, 0.0, 3.6], [3.0, 0.0, 3.3]], "frames": [8, 72]}, "facing": -90, "look": "elder1"},
            "elder1": {"at": [4.8, 0.0, 2.4], "facing": 75, "look": "kid"},
            "mom": {"at": [6.0, 0.0, 2.5], "facing": 85, "look": "kid"},
            "vkid1": {"at": [4.4, 0.0, 1.6], "facing": 40, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 56},
                {"kind": "expr", "f": "@first", "expr": "happy", "len": 51},
            ],
            "elder1": [{"kind": "nod", "f": "@first", "len": 30}, {"kind": "expr", "f": 0, "expr": "happy", "len": 107}],
            "mom": [{"kind": "wave", "f": "@first", "side": "r", "len": 35}, {"kind": "expr", "f": 0, "expr": "happy", "len": 107}],
            "vkid1": [{"kind": "wave", "f": "@first", "side": "r", "len": 35}, {"kind": "expr", "f": 0, "expr": "happy", "len": 107}],
        },
        raw={"mudTints": {"kid": [[0, 1.0], ["end", 1.0]]}, "tags": ["lead:kid"]},
        compose={"see": [{"id": "kid", "f": [8, "end"]}, {"id": "elder1", "f": [62, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "three_quarter", "move": "whip", "subject": "kid", "start": 0, "end": "@first", "size": "full", "azimuth": -28, "azimuthTo": -16, "fov": 46, "fovTo": 42, "headroom": 0.26, "blur": True},
                {"shot": "wide", "move": "cut", "subject": {"at": [4.0, 0.8, 2.8], "facing": 0, "h": 2.1, "min_d": 8.4}, "start": "@first", "azimuth": -8, "azimuthTo": 8, "fov": 56, "fovTo": 52, "headroom": 0.34},
            ]
        },
    )

    # 17 (48.07-51.83s, 113f): "Even the iron golem paused beside me, nodded kindly, and handed me a red poppy."
    sb.add_shot(
        "17",
        shot="two_shot",
        subject="two:golem,kid",
        card="CRITICAL PAYOFF: Iron Golem pauses beside muddy kid, nods kindly, and hands him red poppy! (+Z South profile!)",
        figs={
            "kid": {"at": [3.0, 0.0, 3.3], "facing": -90, "look": "golem"},
            "golem": {"walk": {"via": [[7.8, 0.0, 2.8], [4.9, 0.0, 3.0]], "frames": [0, 38]}, "facing": 90, "look": "kid"},
            "vkid1": {"at": [4.8, 0.0, 1.6], "facing": 40, "look": "kid"},
            "elder1": {"at": [5.4, 0.0, 2.3], "facing": 75, "look": "kid"},
            "mom": {"at": [6.5, 0.0, 3.6], "facing": 85, "look": "kid"},
        },
        acts={
            "golem": [
                {"kind": "nod", "f": "@nodded", "len": 26},
                {"kind": "reach", "f": "@handed", "target": [3.0, 0.85, 3.3], "len": 44},
            ],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 48},
                {"kind": "expr", "f": "@handed", "expr": "happy", "len": 65},
            ],
        },
        props=[
            {"id": "gpoppy", "item": "poppy", "heldBy": "golem"},
            {"id": "kpoppy", "item": "poppy", "heldBy": "kid"},
        ],
        raw={
            "mudTints": {"kid": [[0, 1.0], ["end", 1.0]]},
            "held": {
                "golem": [{"f": 0, "item": "gpoppy"}, {"f": "@handed", "item": None}],
                "kid": [{"f": 0, "item": None}, {"f": "@handed", "item": "kpoppy"}],
            },
            "glints": [{"actor": "kid", "f": "@handed", "kind": "joy"}],
            "tags": ["lead:kid", "ignore:vkid1", "ignore:elder1", "ignore:mom"],
        },
        compose={"see": [{"id": "kid", "f": [8, "end"]}, {"id": "golem", "f": [12, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "subject": {"at": [4.0, 0.6, 3.1], "facing": 0, "h": 2.7, "min_d": 6.2}, "start": 0, "end": "@handed", "azimuth": -14, "azimuthTo": 12, "elevation": 6, "elevationTo": 4, "fov": 52, "fovTo": 46, "headroom": 0.30},
                {"shot": "wide", "subject": {"at": [3.8, 0.5, 3.2], "facing": 0, "h": 2.6, "min_d": 5.4}, "start": "@handed", "blend": 0.24, "azimuth": 12, "azimuthTo": 24, "elevation": 4, "elevationTo": 2, "fov": 46, "fovTo": 42, "headroom": 0.28},
            ]
        },
    )

    # =========================================================================
    # ACT IV: NIGHT BATTLE, GOLEM SMASH & CRACK COLLAPSE (18..24 | 51.83s -> 76.83s)
    # =========================================================================

    # 18 (51.83-55.57s, 112f): "That night, the town bell rang out as a huge swarm of zombies poured out of the trees."
    sb.add_shot(
        "18",
        set_name="village-night",
        cut=True,
        shot="low_angle",
        subject={"at": [-2.0, 5.2, -4.5], "facing": 0, "h": 5.4, "min_d": 8.6},
        card="[CUT #1 -> Night] Golem beneath Clock Tower looking up at tolling bell -> cut East to zombie swarm pouring into plaza!",
        figs={
            "golem": {"walk": {"via": [[-1.5, 0.0, -3.5], [2.2, 0.0, 3.0]], "frames": [35, 110]}, "facing": -40, "look": "z1"},
            "z1": {"walk": {"via": [[18.0, 0.0, 2.2], [10.0, 0.0, 2.5]], "frames": [32, 110]}, "facing": 90, "gait": "run"},
            "z2": {"walk": {"via": [[19.5, 0.0, 3.8], [11.0, 0.0, 3.8]], "frames": [32, 110]}, "facing": 90, "gait": "run"},
            "z3": {"walk": {"via": [[21.0, 0.0, 2.6], [12.5, 0.0, 2.6]], "frames": [35, 110]}, "facing": 90, "gait": "run"},
            "z4": {"walk": {"via": [[22.0, 0.0, 4.6], [13.5, 0.0, 4.6]], "frames": [38, 110]}, "facing": 90, "gait": "run"},
            "z5": {"walk": {"via": [[24.0, 0.0, 3.2], [14.5, 0.0, 3.2]], "frames": [40, 110]}, "facing": 90, "gait": "run"},
            "z6": {"walk": {"via": [[25.5, 0.0, 4.0], [15.5, 0.0, 4.2]], "frames": [42, 110]}, "facing": 90, "gait": "run"},
        },
        raw={
            "bells": [{"at": spots["bell_at"], "rings": ["@bell", 32, 44]}],
            "sky": {"moon": [-24, 18, -32], "stars": 36},
            "rim": {"from": [8, 10, -14], "color": "#5d7db8", "i": 0.9},
            "tags": ["lead:golem", "exit:golem@36-end", "exit:z1@0-56", "ignore:z2", "ignore:z3", "ignore:z4", "ignore:z5", "ignore:z6"],
        },
        compose={"see": [{"at": [-2.0, 7.2, -5.6], "f": [4, 46]}, {"id": "z1", "f": [68, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "low_angle", "subject": {"at": [-2.0, 4.8, -4.4], "facing": 0, "h": 5.8, "min_d": 8.8}, "start": 0, "end": "@swarm", "azimuth": 14, "azimuthTo": 4, "elevation": -10, "elevationTo": -6, "fov": 54, "fovTo": 48, "headroom": 0.30},
                {"shot": "wide", "move": "cut", "subject": {"at": [12.0, 1.0, 3.2], "facing": 0, "h": 2.6, "min_d": 9.4}, "start": "@swarm", "azimuth": -18, "azimuthTo": 10, "elevation": 14, "elevationTo": 10, "fov": 56, "fovTo": 52, "headroom": 0.34},
            ]
        },
    )

    # 19 (55.57-59.27s, 111f): "The iron golem charged straight in, swinging both arms and knocking them into the air!"
    sb.add_shot(
        "19",
        set_name="village-night",
        shot="hero",
        subject="golem",
        card="PURE COMBAT: Golem charges in with golemSmash hurling z1 & z2 airborne across the night square!",
        figs={
            "golem": {"walk": {"via": [[2.2, 0.0, 3.0], [7.2, 0.0, 3.0]], "frames": [0, 56]}, "facing": -90, "gait": "run", "look": "z1"},
            "z1": {
                "keys": [
                    {"f": 0, "at": [10.0, 0.0, 2.5], "facing": 90, "gait": "run"},
                    {"f": "@knocking", "at": [8.6, 0.0, 2.6], "facing": 90},
                    {"f": "@air", "at": [12.0, 2.9, 1.8], "facing": 90, "tilt": [-38, 18]},
                    {"f": "end", "at": [15.0, 0.0, 1.4], "facing": 90, "tilt": [-75, 24]},
                ]
            },
            "z2": {
                "keys": [
                    {"f": 0, "at": [11.0, 0.0, 3.8], "facing": 90, "gait": "run"},
                    {"f": 58, "at": [9.0, 0.0, 3.5], "facing": 90},
                    {"f": 82, "at": [12.6, 2.8, 4.4], "facing": 90, "tilt": [-32, -20]},
                    {"f": "end", "at": [15.5, 0.0, 4.8], "facing": 90, "tilt": [-72, -18]},
                ]
            },
            "z3": {"at": [12.5, 0.0, 2.6], "facing": 90},
            "z4": {"at": [13.5, 0.0, 4.6], "facing": 90},
            "z5": {"at": [14.5, 0.0, 3.2], "facing": 90},
            "z6": {"at": [15.5, 0.0, 4.2], "facing": 90},
        },
        acts={
            "golem": [{"kind": "golemSmash", "f": "@swinging", "target": [8.8, 1.1, 3.0], "n": 3, "every": 24, "amt": 1.15}],
            "z1": [{"kind": "hurt", "f": "@knocking"}],
            "z2": [{"kind": "hurt", "f": 58}],
        },
        shake=[{"f": "@knocking", "amp": 0.35, "len": 12}, {"f": 62, "amp": 0.30, "len": 10}],
        raw={
            "bursts": [
                {"f": "@knocking", "at": [8.8, 1.2, 2.8], "colors": ["#ffffff", "#d8e0e8", "#74a852"], "n": 14, "speed": 3.4, "size": 0.12},
                {"f": 60, "at": [9.0, 1.2, 3.5], "colors": ["#ffffff", "#74a852"], "n": 12, "speed": 3.2, "size": 0.12},
            ],
            "tags": ["lead:golem", "airborne:z1@40-end", "airborne:z2@55-end", "ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4", "ignore:z5", "ignore:z6"],
            "sky": {"moon": [-24, 18, -32], "stars": 36},
            "rim": {"from": [8, 10, -14], "color": "#5d7db8", "i": 0.9},
        },
        compose={"see": [{"id": "golem", "f": [6, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "low_angle", "move": "cut", "subject": "golem", "start": 0, "end": "@knocking", "size": "wide", "azimuth": -26, "azimuthTo": -10, "elevation": -6, "elevationTo": -8, "fov": 52, "fovTo": 48, "headroom": 0.32},
                {"shot": "wide", "move": "cut", "subject": {"at": [9.2, 1.3, 3.0], "facing": 0, "h": 3.0, "min_d": 8.6}, "start": "@knocking", "azimuth": -12, "azimuthTo": 14, "elevation": 8, "elevationTo": 10, "fov": 54, "fovTo": 50, "headroom": 0.36},
            ]
        },
    )

    # 20 (59.27-62.60s, 100f): "One after another he threw them back, until more surrounded him from behind."
    sb.add_shot(
        "20",
        set_name="village-night",
        shot="high_angle",
        subject="golem-cracked-low",
        card="Low-cracked Golem keeps flinging front zombie while swarm closes from BEHIND!",
        figs={
            "golem-cracked-low": {"at": [7.2, 0.0, 3.4], "facing": -90, "look": "z3"},
            "z3": {
                "keys": [
                    {"f": 0, "at": [9.0, 0.0, 2.6], "facing": 90},
                    {"f": "@threw", "at": [12.5, 2.1, 2.0], "facing": 90, "tilt": [-35, 16]},
                    {"f": "end", "at": [15.5, 0.0, 1.5], "facing": 90, "tilt": [-70, 16]},
                ]
            },
            "z4": {"walk": {"via": [[13.5, 0.0, 4.6], [8.8, 0.0, 2.8]], "frames": [10, 95]}, "facing": 90, "gait": "run"},
            "z5": {"walk": {"via": [[0.0, 0.0, 2.2], [5.4, 0.0, 2.6]], "frames": [15, 95]}, "facing": -90, "gait": "run"},
            "z6": {"walk": {"via": [[-1.0, 0.0, 3.2], [5.8, 0.0, 2.0]], "frames": [20, 95]}, "facing": -90, "gait": "run"},
            "z7": {"walk": {"via": [[1.5, 0.0, 1.2], [6.8, 0.0, 1.8]], "frames": [25, 95]}, "facing": -10, "gait": "run"},
            "z8": {"walk": {"via": [[3.0, 0.0, 0.8], [7.6, 0.0, 1.8]], "frames": [25, 95]}, "facing": -15, "gait": "run"},
        },
        acts={
            "golem-cracked-low": [{"kind": "golemSmash", "f": "@threw", "target": [9.0, 1.0, 2.6], "n": 2, "every": 20, "amt": 1.0}],
            "z3": [{"kind": "hurt", "f": "@threw"}],
            "z5": [{"kind": "attack", "f": 80, "target": [7.2, 1.2, 3.4], "n": 2}],
            "z6": [{"kind": "attack", "f": 82, "target": [7.2, 1.2, 3.4], "n": 2}],
        },
        shake=[{"f": "@threw", "amp": 0.25, "len": 10}],
        raw={
            "tags": ["lead:golem-cracked-low", "airborne:z3@10-end", "ignore:z3", "ignore:z4", "ignore:z5", "ignore:z6", "ignore:z7", "ignore:z8"],
            "sky": {"moon": [-24, 18, -32], "stars": 36},
            "rim": {"from": [8, 10, -14], "color": "#5d7db8", "i": 0.9},
        },
        compose={"see": [{"id": "golem-cracked-low", "f": [8, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "three_quarter", "subject": "golem-cracked-low", "start": 0, "end": "@surrounded", "azimuth": -24, "azimuthTo": -8, "fov": 50, "fovTo": 46, "headroom": 0.32},
                {"shot": "high_angle", "subject": "golem-cracked-low", "start": "@surrounded", "blend": 0.22, "azimuth": -22, "azimuthTo": 18, "elevation": 28, "elevationTo": 32, "fov": 54, "fovTo": 50, "headroom": 0.32},
            ]
        },
    )

    # 21 (62.60-65.60s, 90f): "Too many hands dragged him down, cracking his stone body onto the grass."
    sb.add_shot(
        "21",
        set_name="village-night",
        shot="dutch",
        subject="golem-cracked-med",
        card="Medium-cracked Golem dragged forward onto knees on grass — zombies strictly North/sides so foreground is 100% clear!",
        figs={
            "golem-cracked-med": {
                "keys": [
                    {"f": 0, "at": [7.2, 0.0, 3.4], "facing": -90},
                    {"f": "@cracking", "at": [7.1, 0.0, 3.4], "facing": -90, "tilt": [12, -5]},
                    {"f": "@grass", "at": [6.9, 0.0, 3.5], "facing": -90, "tilt": [32, -8]},
                ]
            },
            "z4": {"at": [8.8, 0.0, 2.8], "facing": 90, "look": "golem-cracked-med"},
            "z5": {"at": [5.4, 0.0, 2.6], "facing": -90, "look": "golem-cracked-med"},
            "z6": {"at": [5.8, 0.0, 2.0], "facing": -40, "look": "golem-cracked-med"},
            "z7": {"at": [6.8, 0.0, 1.8], "facing": -10, "look": "golem-cracked-med"},
            "z8": {"at": [7.6, 0.0, 1.8], "facing": 15, "look": "golem-cracked-med"},
        },
        acts={
            "golem-cracked-med": [{"kind": "hurt", "f": "@cracking"}, {"kind": "fallBack", "f": "@grass"}],
            "z4": [{"kind": "attack", "f": 10, "target": [7.2, 1.2, 3.4], "n": 4, "every": 14}],
            "z5": [{"kind": "attack", "f": 12, "target": [7.2, 1.2, 3.4], "n": 4, "every": 14}],
            "z6": [{"kind": "attack", "f": 16, "target": [7.2, 1.2, 3.4], "n": 4, "every": 14}],
            "z7": [{"kind": "attack", "f": 18, "target": [7.2, 1.2, 3.4], "n": 3, "every": 16}],
        },
        shake=[{"f": "@cracking", "amp": 0.25, "len": 10}, {"f": "@grass", "amp": 0.35, "len": 14}],
        raw={
            "bursts": [
                {"f": "@cracking", "at": [7.1, 1.4, 3.4], "colors": ["#a0a0a0", "#686868"], "n": 14, "speed": 2.4, "size": 0.11},
                {"f": "@grass", "at": [6.9, 0.35, 3.5], "colors": ["#7b7b7b", "#4e7037"], "n": 16, "speed": 2.6, "size": 0.12},
            ],
            "tags": ["lead:golem-cracked-med", "ignore:z4", "ignore:z5", "ignore:z6", "ignore:z7", "ignore:z8"],
            "sky": {"moon": [-24, 18, -32], "stars": 36},
            "rim": {"from": [8, 10, -14], "color": "#5d7db8", "i": 0.9},
        },
        compose={"see": [{"id": "golem-cracked-med", "f": [6, "end"]}], "open": False},
        cam_overrides={"azimuth": -22, "azimuthTo": -6, "size": "wide", "fov": 52, "fovTo": 48, "headroom": 0.32},
    )

    # 22 (65.60-69.20s, 108f): "Wait. In this brown mud coat, I looked just like a defenseless kid."
    sb.add_shot(
        "22",
        set_name="village-night",
        shot="reaction_closeup",
        subject="kid",
        card="Crisp reverse cut onto muddy kid realizing his disguise -> wide framing both kid & fallen cracked Golem!",
        figs={
            "kid": {"at": [13.5, 0.0, 4.4], "facing": 45, "look": "cam"},
            "golem-cracked": {"at": [6.9, 0.0, 3.5], "facing": -90, "tilt": [32, -8]},
            "z4": {"at": [8.8, 0.0, 2.8], "facing": 90},
            "z5": {"at": [5.4, 0.0, 2.6], "facing": -90},
            "z6": {"at": [5.8, 0.0, 2.0], "facing": -40},
            "z7": {"at": [6.8, 0.0, 1.8], "facing": -10},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 40},
                {"kind": "lookHands", "f": "@brown", "len": 28},
                {"kind": "expr", "f": "@kid", "expr": "angry", "len": 44},
            ],
            "z4": [{"kind": "attack", "f": 8, "target": [6.9, 0.9, 3.5], "n": 3, "every": 18}],
        },
        raw={
            "mudTints": {"kid": [[0, 1.0], ["end", 1.0]]},
            "glints": [{"actor": "kid", "f": "@brown", "kind": "realise"}],
            "tags": ["lead:kid", "ignore:z4", "ignore:z5", "ignore:z6", "ignore:z7", "ignore:golem-cracked"],
            "sky": {"moon": [-24, 18, -32], "stars": 36},
        },
        compose={"see": [{"id": "kid", "f": [8, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "medium", "move": "cut", "subject": "kid", "start": 0, "end": "@kid", "size": "full", "sizeTo": "medium", "azimuth": 14, "azimuthTo": 24, "fov": 44, "fovTo": 40, "headroom": 0.28},
                {"shot": "wide", "move": "cut", "subject": {"at": [10.2, 0.6, 3.8], "facing": 0, "h": 2.4, "min_d": 12.2}, "start": "@kid", "azimuth": -6, "azimuthTo": 6, "elevation": 8, "elevationTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.38},
            ]
        },
    )

    # 23 (69.20-73.03s, 115f): "So I waved both arms under the lantern light, and every zombie chased after me instead."
    sb.add_shot(
        "23",
        set_name="village-night",
        shot="medium",
        subject="kid",
        card="Kid sprints from [13.5,0,4.4] under lantern -> waves both arms -> EVERY zombie chases kid East!",
        figs={
            "kid": {"walk": {"via": [[13.5, 0.0, 4.4], [15.0, 0.0, 2.8], [29.0, 0.0, 4.6]], "frames": [0, 110]}, "facing": -90, "gait": "run", "look": "z4"},
            "z4": {"walk": {"via": [[8.8, 0.0, 2.8], [13.5, 0.0, 3.2], [24.0, 0.0, 4.2]], "frames": [18, 110]}, "facing": -90, "gait": "run"},
            "z5": {"walk": {"via": [[5.4, 0.0, 2.6], [12.0, 0.0, 2.8], [22.0, 0.0, 3.8]], "frames": [24, 110]}, "facing": -90, "gait": "run"},
            "z6": {"walk": {"via": [[5.8, 0.0, 2.0], [11.5, 0.0, 3.8], [21.5, 0.0, 4.8]], "frames": [28, 110]}, "facing": -90, "gait": "run"},
            "z7": {"walk": {"via": [[6.8, 0.0, 1.8], [11.0, 0.0, 2.2], [20.5, 0.0, 3.2]], "frames": [32, 110]}, "facing": -90, "gait": "run"},
            "golem-cracked": {"at": [6.9, 0.0, 3.5], "facing": -90, "tilt": [32, -8]},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "excited", "len": 115},
                {"kind": "armsUp", "f": 2, "len": 38},
                {"kind": "panicJump", "f": 6, "n": 2, "every": 14, "hop": 0.28},
            ],
        },
        raw={
            "mudTints": {"kid": [[0, 1.0], ["end", 1.0]]},
            "tags": ["lead:kid", "ignore:golem-cracked", "ignore:z5", "ignore:z6", "ignore:z7"],
            "sky": {"moon": [-24, 18, -32], "stars": 36},
            "rim": {"from": [8, 10, -14], "color": "#5d7db8", "i": 0.9},
        },
        compose={"see": [{"id": "kid", "f": [6, "@chased"]}, {"id": "z4", "f": ["@chased", "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "medium", "subject": "kid", "start": 0, "end": "@chased", "size": "wide", "azimuth": -24, "azimuthTo": -12, "fov": 48, "fovTo": 44, "headroom": 0.28},
                {"shot": "wide", "subject": "two:kid,z4", "start": "@chased", "blend": 0.22, "size": "wide", "azimuth": -26, "azimuthTo": -10, "elevation": 12, "elevationTo": 8, "fov": 56, "fovTo": 50, "headroom": 0.30},
            ]
        },
    )

    # 24 (72.83-76.63s): "Injured and cracked, the golem pushed himself up and followed our tracks into the dark woods."
    sb.add_shot(
        "24",
        set_name="village-night",
        shot="low_angle",
        subject="golem-cracked",
        card="FIXED: ZERO rise spin! Injured cracked golem steadily pushes tilt up facing East (-90) clutching red poppy",
        figs={
            "golem-cracked": {
                "keys": [
                    {"f": 0, "at": [6.9, 0.0, 3.5], "facing": -90, "tilt": [32, -8]},
                    {"f": "@pushed", "at": [7.4, 0.0, 3.5], "facing": -90, "tilt": [12, 0]},
                    {"f": "end", "at": [13.0, 0.0, 3.5], "facing": -90, "tilt": [4, 0]},
                ]
            },
        },
        acts={
            "golem-cracked": [{"kind": "headDrop", "f": 0, "len": 24}],
        },
        shake=[{"f": 20, "amp": 0.10, "len": 8}, {"f": "@followed", "amp": 0.12, "len": 8}],
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "sky": {"moon": [-24, 18, -32], "stars": 36},
            "rim": {"from": [8, 10, -14], "color": "#5d7db8", "i": 0.8},
            "tags": ["lead:golem-cracked", "exit:kid@0-end", "exit:z4@0-end", "exit:z5@0-end", "exit:z6@0-end", "exit:z7@0-end"],
        },
        compose={"see": [{"id": "golem-cracked", "f": [8, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "low_angle", "move": "cut", "subject": "golem-cracked", "start": 0, "end": "@followed", "size": "wide", "azimuth": -24, "azimuthTo": -10, "elevation": -6, "elevationTo": -2, "fov": 52, "fovTo": 48, "headroom": 0.34},
                {"shot": "three_quarter", "move": "cut", "subject": "golem-cracked", "start": "@followed", "size": "wide", "azimuth": -34, "azimuthTo": -14, "elevation": 8, "elevationTo": 4, "fov": 56, "fovTo": 52, "headroom": 0.38},
            ]
        },
    )

    # =========================================================================
    # ACT V: FOREST PIT TRAP, RAIN WASH, MERCY & HAPPY TEARS (25..32 | 76.83s -> 102.27s)
    # =========================================================================

    # 25 (76.83-80.40s, 107f): "Meanwhile I jumped across my hidden pit, and the whole swarm tumbled right inside!"
    sb.add_shot(
        "25",
        set_name="forest-open",
        cut=True,
        shot="wide",
        subject="kid",
        card="[CUT #2 -> forest-open] Wide fixed pit-leap corridor [min_d=12.6, h=2.8] covers kid leap 30.2->37.4 AND zombies dropping (-3.0y)!",
        figs={
            "kid": {
                "keys": [
                    {"f": 0, "at": [30.2, 0.0, 4.0], "facing": -90, "gait": "run"},
                    {"f": 18, "at": [32.6, 0.0, 4.0], "facing": -90, "gait": "run"},
                    {"f": "@pit", "at": [37.4, 0.0, 4.6], "facing": -90, "arc": 1.25},
                    {"f": 56, "at": [37.4, 0.0, 4.6], "facing": 42},
                ]
            },
            "z1": {
                "keys": [
                    {"f": 0, "at": [26.5, 0.0, 3.6], "facing": -90, "gait": "run"},
                    {"f": "@pit", "at": [33.2, 0.0, 3.6], "facing": -90, "gait": "run"},
                    {"f": "@tumbled", "at": [34.8, -3.0, 3.6], "facing": -90, "arc": 0.5, "tilt": [30, 14]},
                ]
            },
            "z2": {
                "keys": [
                    {"f": 0, "at": [25.2, 0.0, 4.5], "facing": -90, "gait": "run"},
                    {"f": "@pit", "at": [33.0, 0.0, 4.5], "facing": -90, "gait": "run"},
                    {"f": "end", "at": [35.4, -3.0, 4.5], "facing": -90, "arc": 0.5, "tilt": [25, -16]},
                ]
            },
            "z3": {
                "keys": [
                    {"f": 0, "at": [23.8, 0.0, 3.9], "facing": -90, "gait": "run"},
                    {"f": 45, "at": [32.8, 0.0, 3.9], "facing": -90, "gait": "run"},
                    {"f": "end", "at": [35.6, -3.0, 3.8], "facing": -90, "arc": 0.4, "tilt": [20, 12]},
                ]
            },
            "z4": {
                "keys": [
                    {"f": 0, "at": [22.5, 0.0, 4.4], "facing": -90, "gait": "run"},
                    {"f": 52, "at": [32.8, 0.0, 4.4], "facing": -90, "gait": "run"},
                    {"f": "end", "at": [34.5, -3.0, 4.6], "facing": -90, "arc": 0.4, "tilt": [-20, -14]},
                ]
            },
        },
        acts={
            "kid": [{"kind": "expr", "f": 0, "expr": "excited", "len": 107}],
            "z1": [{"kind": "armsUp", "f": "@pit", "len": 50}],
            "z2": [{"kind": "armsUp", "f": "@pit", "len": 50}],
        },
        raw={
            "mudTints": {"kid": [[0, 1.0], ["end", 1.0]]},
            "tags": [
                "lead:kid",
                "airborne:kid@14-end",
                "exit:kid@32-end",
                "airborne:z1@25-end", "ignore:z1",
                "airborne:z2@25-end", "ignore:z2",
                "airborne:z3@30-end", "ignore:z3",
                "airborne:z4@35-end", "ignore:z4",
                "clear",
            ],
            "sky": {"moon": [-18, 16, -24], "stars": 28},
            "mist": {"y": 0.15, "n": 18, "opacity": 0.25},
        },
        compose={"see": [{"id": "kid", "f": [6, 30]}, {"at": [35.0, -0.5, 4.0], "f": [52, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "subject": {"at": [33.8, 0.6, 4.2], "facing": 0, "h": 2.8, "min_d": 13.0}, "start": 0, "end": "@pit", "size": "wide", "azimuth": -6, "azimuthTo": 6, "elevation": 16, "elevationTo": 12, "fov": 62, "fovTo": 58, "headroom": 0.40},
                {"shot": "high_angle", "subject": {"at": [35.0, -0.5, 4.0], "facing": 0, "h": 2.2, "min_d": 6.4}, "start": "@pit", "blend": 0.20, "azimuth": -16, "azimuthTo": 14, "elevation": 32, "elevationTo": 26, "fov": 52, "fovTo": 48, "headroom": 0.30, "keepAngle": True},
            ]
        },
    )

    # 26 (80.40-83.87s, 104f): "Just as I slammed the oak trap doors shut over the last zombie, I turned around and froze."
    sb.add_shot(
        "26",
        set_name="forest-open",
        shot="two_shot",
        subject="kid",
        card="Trapdoor slam (0->@last) -> wide two-shot showing BOTH looming golem-cracked left & frozen kid right (@last->end)!",
        figs={
            "kid": {"at": [37.4, 0.0, 4.6], "facing": 42, "look": "golem-cracked"},
            "golem-cracked": {"walk": {"via": [[28.8, 0.0, 3.2], [31.0, 0.0, 3.2]], "frames": [24, 96]}, "facing": -58, "look": "kid"},
            "z1": {"at": [35.0, -3.0, 4.0], "facing": 90},
        },
        acts={
            "kid": [
                {"kind": "reach", "f": 4, "target": [35.5, 0.1, 4.0], "len": 26},
                {"kind": "expr", "f": 0, "expr": "worried", "len": "@last"},
                {"kind": "expr", "f": "@last", "expr": "shock", "len": 60},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        shake=[{"f": "@slammed", "amp": 0.24, "len": 10}],
        raw={
            "mudTints": {"kid": [[0, 1.0], ["end", 1.0]]},
            "waves": [{"from": "air", "to": "forest-closed", "cells": spots["pit_cells"], "dust": True}],
            "tags": ["lead:kid", "ignore:z1", "pit:z1"],
            "sky": {"moon": [-18, 16, -24], "stars": 28},
            "mist": {"y": 0.15, "n": 18, "opacity": 0.25},
        },
        compose={"see": [{"at": [35.5, 0.4, 4.0], "f": [6, 38]}, {"id": "golem-cracked", "f": [58, "end"]}, {"id": "kid", "f": [58, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "three_quarter", "subject": {"at": [36.2, 0.4, 4.2], "facing": 0, "h": 2.0, "min_d": 8.8}, "start": 0, "end": "@last", "size": "wide", "azimuth": -8, "azimuthTo": 8, "elevation": 18, "elevationTo": 14, "fov": 56, "fovTo": 52, "headroom": 0.34},
                {"shot": "wide", "move": "cut", "subject": {"at": [34.2, 0.8, 3.9], "facing": 0, "h": 2.8, "min_d": 12.8}, "start": "@last", "azimuth": -6, "azimuthTo": 6, "elevation": 8, "elevationTo": 4, "fov": 62, "fovTo": 60, "headroom": 0.36},
            ]
        },
    )

    # 27 (83.87-87.00s, 94f): "Heavy footsteps came closer while the golem carried one red flower."
    sb.add_shot(
        "27",
        set_name="forest-closed",
        shot="ots_left",
        subject="golem-cracked",
        card="Reverse cut onto cracked Golem stomping across closed trapdoors holding 1 red poppy!",
        figs={
            "kid": {"at": [37.4, 0.0, 4.4], "facing": 36, "look": "golem-cracked"},
            "golem-cracked": {"walk": {"via": [[31.0, 0.0, 3.4], [34.4, 0.0, 3.9]], "frames": [0, 88]}, "facing": -75, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 94}],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        shake=[{"f": 18, "amp": 0.08, "len": 6}, {"f": 46, "amp": 0.08, "len": 6}, {"f": 72, "amp": 0.08, "len": 6}],
        raw={
            "mudTints": {"kid": [[0, 1.0], ["end", 1.0]]},
            "sky": {"moon": [-18, 16, -24], "stars": 28},
            "mist": {"y": 0.15, "n": 18, "opacity": 0.25},
            "rim": {"from": [39, 5, 8], "color": "#ffd9a8", "i": 0.9},
            "tags": ["lead:golem-cracked", "exit:z1@0-end"],
        },
        compose={"see": [{"id": "golem-cracked", "f": [6, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "low_angle", "move": "cut", "subject": "golem-cracked", "start": 0, "end": "@carried", "size": "wide", "azimuth": -20, "azimuthTo": -8, "elevation": -8, "elevationTo": -10, "fov": 50, "fovTo": 44, "headroom": 0.32},
                {"shot": "prop_closeup", "subject": "golem-cracked", "start": "@carried", "blend": 0.24, "size": "wide", "sizeTo": "full", "azimuth": -22, "azimuthTo": -10, "elevation": 2, "elevationTo": 0, "fov": 46, "fovTo": 38, "headroom": 0.30},
            ]
        },
    )

    # 28 (87.00-90.57s, 107f): "Then cold rain began falling, washing every drop of brown mud right off my face."
    sb.add_shot(
        "28",
        set_name="forest-closed",
        shot="face_closeup",
        subject="face:kid",
        fov=40,
        fov_to=34,
        elevation=4,
        azimuth=-10,
        azimuth_to=8,
        card="Front-lit bare-faced kid (+Z unblocked w/ warm lantern key) as cold rain washes rich brown mud off!",
        figs={
            "kid": {"at": [37.4, 0.0, 4.4], "facing": 25, "look": "cam"},
            "golem-cracked": {"walk": {"via": [[34.4, 0.0, 3.9], [35.0, 0.0, 4.1]], "frames": [0, 80]}, "facing": -75, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 60},
                {"kind": "expr", "f": "@washing", "expr": "shock", "len": 47},
                {"kind": "wipeBrow", "f": "@washing", "len": 34},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "storm": {"keys": [[0, 0.3], [20, 0.95], ["end", 1.0]]},
            "mudTints": {"kid": [[0, 1.0], ["@washing", 0.72], ["end", 0.0]]},
            "rim": {"from": [39, 5, 8], "color": "#ffd9a8", "i": 1.0},
            "glints": [{"actor": "kid", "f": "@off", "kind": "hurt"}],
            "tags": ["lead:kid"],
        },
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={"move": "cut", "size": "full", "sizeTo": "medium", "headroom": 0.24},
    )

    # 29 (90.13-96.30s): "My green skin was wide open in the dark. I had nowhere to hide, so I closed my eyes." [INCLUDES 2.0s HELD SILENCE!]
    sb.add_shot(
        "29",
        set_name="forest-closed",
        shot="over_shoulder",
        subject="kid",
        card="TRUE KID POV! Bare wet green kid reaction -> POV looking down at ground -> tilts up to towering cracked Golem -> realistic closing eyelids through 2.0s silence!",
        figs={
            "kid": {
                "keys": [
                    {"f": 0, "at": [38.0, 0.0, 4.4], "facing": 28, "look": "golem-cracked"},
                    {"f": "@nowhere - 1", "at": [38.0, 0.0, 4.4], "facing": 28, "look": "golem-cracked"},
                    {"f": "@nowhere", "at": [38.0, 0.0, 4.4], "facing": -75, "hidden": True},
                    {"f": "end", "at": [38.0, 0.0, 4.4], "facing": -75, "hidden": True},
                ]
            },
            "golem-cracked": {"walk": {"via": [[35.0, 0.0, 4.1], [35.2, 0.0, 4.2]], "frames": [0, 60]}, "facing": -75, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": "@nowhere"},
                {"kind": "headGrab", "f": 6, "len": 28},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "cam": [
                {"f": 0, "pos": [39.1, 1.35, 6.8], "look": [36.8, 0.85, 4.3], "fov": 46, "ease": "inOut"},
                {"f": "@nowhere - 1", "pos": [38.8, 1.25, 6.4], "look": [37.0, 0.80, 4.35], "fov": 42, "ease": "inOut"},
                {"f": "@nowhere", "pos": [38.0, 0.92, 4.42], "look": [35.20, 0.65, 4.20], "fov": 68, "ease": "inOut", "cut": True},
                {"f": "@hide", "pos": [38.0, 0.92, 4.42], "look": [35.20, 1.65, 4.20], "fov": 64, "ease": "inOut"},
                {"f": "@closed", "pos": [38.0, 0.92, 4.42], "look": [35.20, 2.25, 4.20], "fov": 60, "ease": "inOut"},
                {"f": "end", "pos": [38.0, 0.92, 4.42], "look": [35.20, 2.28, 4.20], "fov": 58, "ease": "inOut"},
            ],
            "eyelids": [[0, 0.0], ["@closed - 6", 0.0], ["@closed + 4", 0.56], ["@eyes", 0.30], ["@eyes + 14", 1.0], ["end", 1.0]],
            "storm": {"keys": [[0, 1.0], ["end", 0.9]]},
            "mudTints": {"kid": [[0, 0.0], ["end", 0.0]]},
            "rim": {"from": [39, 5, 8], "color": "#ffd9a8", "i": 1.0},
            "tags": ["lead:golem-cracked", "ignore:kid", "exit:kid@@nowhere-end"],
        },
        compose={"see": [{"id": "golem-cracked", "f": ["@nowhere + 4", "@eyes + 10"]}], "open": False},
    )

    # 30 (96.30-97.37s): "Nothing happened?"
    sb.add_shot(
        "30",
        set_name="forest-closed",
        shot="ecu_eye",
        subject="face:kid",
        fov=34,
        fov_to=30,
        azimuth=8,
        azimuth_to=-8,
        card="Eyelids blink cleanly back open onto wide shocked eyes: no blow landed!",
        figs={
            "kid": {"at": [37.4, 0.0, 4.4], "facing": 25, "look": "cam"},
            "golem-cracked": {"at": [35.2, 0.0, 4.2], "facing": -75, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "expr", "f": 0, "expr": "shock", "len": 32}],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "eyelids": [[0, 0.92], [8, 0.0], ["end", 0.0]],
            "storm": {"keys": [[0, 0.85], ["end", 0.65]]},
            "rim": {"from": [39, 5, 8], "color": "#ffd9a8", "i": 1.0},
            "tags": ["lead:kid"],
        },
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False},
    )

    # 31 (96.67-99.67s, 90f): "Then I opened my eyes to see that the golem was handing me a flower."
    sb.add_shot(
        "31",
        set_name="forest-closed",
        shot="two_shot",
        subject="two:golem-cracked,kid",
        card="EMOTIONAL CLIMAX: Rain softens to mist, cracked Golem bends arm handing bright red poppy to bare green kid (+Z open!)",
        figs={
            "kid": {"at": [37.4, 0.0, 4.4], "facing": 48, "look": "golem-cracked"},
            "golem-cracked": {"at": [35.2, 0.0, 4.2], "facing": -75, "look": "kid"},
        },
        acts={
            "golem-cracked": [{"kind": "reach", "f": "@golem", "target": [37.4, 0.72, 4.4], "len": 56}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "shock", "len": "@flower"},
                {"kind": "expr", "f": "@flower", "expr": "happy", "len": 40},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "storm": {"keys": [[0, 0.6], ["end", 0.15]]},
            "rim": {"from": [39, 5, 8], "color": "#ffd9a8", "i": 1.0},
            "glints": [{"actor": "golem-cracked", "f": "@flower", "kind": "joy"}],
            "tags": ["lead:kid"],
        },
        compose={"see": [{"id": "kid", "f": [8, "end"]}, {"id": "golem-cracked", "f": [48, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "reaction_closeup", "subject": "face:kid", "start": 0, "end": "@golem", "size": "full", "azimuth": -12, "azimuthTo": 4, "fov": 40, "fovTo": 42, "headroom": 0.24},
                {"shot": "wide", "subject": {"at": [36.3, 0.6, 4.3], "facing": 0, "h": 2.6, "min_d": 6.6}, "start": "@golem", "blend": 0.24, "azimuth": -14, "azimuthTo": 16, "elevation": 6, "elevationTo": 4, "fov": 52, "fovTo": 46, "headroom": 0.30},
            ]
        },
    )

    # 32 (99.67-102.27s, 78f): "Happy tears rolled down my cheeks as I took it in both hands."
    sb.add_shot(
        "32",
        set_name="forest-closed",
        shot="face_closeup",
        subject="face:kid",
        fov=38,
        fov_to=32,
        azimuth=8,
        azimuth_to=-8,
        card="HAPPY TEARS! Front-lit bare green kid faces cam with glowing blue tear drops holding bright red poppy!",
        figs={
            "kid": {"at": [37.4, 0.0, 4.4], "facing": 25, "look": "cam"},
            "golem-cracked": {"at": [35.2, 0.0, 4.2], "facing": -75, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy_tears", "len": 78},
                {"kind": "reach", "f": "@took", "target": [36.1, 0.75, 4.3], "len": 30},
            ],
        },
        props=[
            {"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"},
            {"id": "kpoppy", "item": "poppy", "heldBy": "kid"},
        ],
        raw={
            "held": {
                "golem-cracked": [{"f": 0, "item": "gpoppy"}, {"f": "@took", "item": None}],
                "kid": [{"f": 0, "item": None}, {"f": "@took", "item": "kpoppy"}],
            },
            "rim": {"from": [39, 5, 8], "color": "#ffd9a8", "i": 1.05},
            "glints": [{"actor": "kid", "f": "@hands", "kind": "joy"}],
            "tags": ["lead:kid"],
        },
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={"size": "full", "sizeTo": "medium", "headroom": 0.24},
    )

    # =========================================================================
    # ACT VI: GOLDEN SUNRISE ACCEPTANCE & SHOULDER RIDE FINALE (33..35 | 102.27s -> 114.03s)
    # =========================================================================

    # 33 (102.27-105.67s, 102f): "The next morning, villagers opened their doors and stared down the sunlit street."
    sb.add_shot(
        "33",
        set_name="sunrise-street",
        cut=True,
        shot="establishing",
        subject={"at": [-4.0, 1.0, 1.8], "facing": 0, "h": 2.4, "min_d": 7.6},
        card="[CUT #3 -> Golden Sunrise] Doors swing open; lead:golem so mom exiting doorway never causes late BEHIND FAIL!",
        figs={
            "elder1": {"walk": {"via": [[-14.0, 0.0, 1.4], [-13.0, 0.0, 2.2]], "frames": [10, 48]}, "facing": -90, "look": "golem"},
            "mom": {"walk": {"via": [[-4.0, 0.0, -0.65], [-2.2, 0.0, 2.0]], "frames": [14, 52]}, "facing": -90, "look": "golem"},
            "vkid1": {"walk": {"via": [[7.0, 0.0, 0.4], [8.2, 0.0, 1.6]], "frames": [18, 55]}, "facing": -90, "look": "golem"},
            "golem": {"walk": {"via": [[18.5, 0.0, 3.8], [13.5, 0.0, 3.2]], "frames": [35, 98]}, "facing": 90},
            "kid": {"walk": {"via": [[18.5, 0.0, 3.8], [13.5, 0.0, 3.2]], "frames": [35, 98]}, "facing": 90},
        },
        acts={
            "elder1": [{"kind": "expr", "f": 0, "expr": "shock", "len": 102}],
            "mom": [{"kind": "expr", "f": 0, "expr": "shock", "len": 102}],
            "vkid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": 102}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 102},
                {"kind": "sit", "f": 0, "len": 999},
                {"kind": "ride", "f": 0, "on": "golem", "side": "r", "len": 999},
            ],
        },
        props=[{"id": "kpoppy", "item": "poppy", "heldBy": "kid"}],
        raw={
            "doors": [
                {"at": d, "hinge": "-x", "opens": "-z", "swing": 105, "open": [[6 + idx * 4, 0], [22 + idx * 4, 1]]}
                for idx, d in enumerate(spots["sunrise_doors"])
            ],
            "tags": ["clear", "lead:golem", "exit:golem@0-64", "ignore:kid", "exit:mom@52-end", "exit:elder1@52-end", "exit:vkid1@52-end"],
        },
        compose={"see": [{"id": "mom", "f": [20, 48]}, {"id": "golem", "f": [62, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "establishing", "subject": {"at": [-4.0, 1.0, 1.2], "facing": 0, "h": 2.4, "min_d": 7.6}, "start": 0, "end": "@stared", "azimuth": -34, "azimuthTo": -12, "elevation": 10, "elevationTo": 8, "fov": 52, "fovTo": 48, "headroom": 0.28},
                {"shot": "wide", "move": "cut", "subject": "golem", "start": "@stared", "size": "wide", "azimuth": 24, "azimuthTo": 14, "elevation": 8, "elevationTo": 4, "fov": 56, "fovTo": 52, "headroom": 0.38},
            ]
        },
    )

    # 34 (105.67-109.43s, 113f): "Everyone watched the golem walk home with a small green zombie sitting proudly on his shoulder."
    sb.add_shot(
        "34",
        set_name="sunrise-street",
        shot="three_quarter",
        subject="golem",
        card="HERO SHOULDER RIDE: Clean iron golem strides home along sunlit road w/ happy kid sitting on right shoulder!",
        figs={
            "golem": {"walk": {"via": [[13.5, 0.0, 3.2], [5.5, 0.0, 2.8]], "frames": [0, 108]}, "facing": 90, "look": "elder1"},
            "kid": {"walk": {"via": [[13.5, 0.0, 3.2], [5.5, 0.0, 2.8]], "frames": [0, 108]}, "facing": 90, "look": "cam"},
            "elder1": {"walk": {"via": [[-13.0, 0.0, 2.2], [-4.2, 0.0, 1.8]], "frames": [0, 95]}, "facing": -75, "look": "golem"},
            "mom": {"walk": {"via": [[-2.2, 0.0, 2.0], [-2.0, 0.0, 4.2]], "frames": [0, 90]}, "facing": -120, "look": "golem"},
            "vkid1": {"walk": {"via": [[8.2, 0.0, 1.6], [-3.2, 0.0, 4.1]], "frames": [0, 95]}, "facing": -115, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 113},
                {"kind": "sit", "f": 0, "len": 999},
                {"kind": "ride", "f": 0, "on": "golem", "side": "r", "len": 999},
                {"kind": "wave", "f": "@shoulder", "side": "l", "len": 40},
            ],
            "vkid1": [{"kind": "wave", "f": "@watched", "side": "r", "len": 40}, {"kind": "expr", "f": 0, "expr": "happy", "len": 113}],
            "mom": [{"kind": "expr", "f": 0, "expr": "happy", "len": 113}, {"kind": "wave", "f": 25, "side": "r", "len": 35}],
            "elder1": [{"kind": "expr", "f": 0, "expr": "happy", "len": 113}, {"kind": "nod", "f": 30, "len": 25}],
        },
        props=[{"id": "kpoppy", "item": "poppy", "heldBy": "kid"}],
        raw={
            "glints": [{"actor": "kid", "f": "@shoulder", "kind": "joy"}],
            "tags": ["clear", "lead:golem", "ignore:kid", "ignore:elder1", "ignore:mom", "ignore:vkid1"],
        },
        compose={"see": [{"id": "golem", "f": [8, "end"]}], "open": False},
        cam_overrides={
            "shots": [
                {"shot": "wide", "subject": "golem", "start": 0, "end": "@with", "size": "wide", "azimuth": 28, "azimuthTo": 14, "elevation": 6, "elevationTo": 2, "fov": 50, "fovTo": 46, "headroom": 0.34},
                {"shot": "three_quarter", "subject": "golem", "start": "@with", "blend": 0.24, "size": "wide", "sizeTo": "full", "azimuth": 14, "azimuthTo": 32, "elevation": 4, "elevationTo": 0, "fov": 48, "fovTo": 44, "headroom": 0.34},
            ]
        },
    )

    # 35 (110.13-112.47s): "From that sunrise on, I was hated no more."
    sb.add_shot(
        "35",
        set_name="sunrise-street",
        shot="follow_rear",
        subject="golem",
        card="REAR HOMECOMING: Behind-the-golem follow shot heading West back into the sunrise street as villagers & baby kids jump for joy!",
        figs={
            "golem": {"walk": {"via": [[4.5, 0.0, 2.8], [-1.0, 0.0, 2.8]], "frames": [0, 68]}, "facing": 90, "look": "elder1"},
            "kid": {"walk": {"via": [[4.5, 0.0, 2.8], [-1.0, 0.0, 2.8]], "frames": [0, 68]}, "facing": 90, "look": "vkid1"},
            "elder1": {"at": [-7.2, 0.0, 1.15], "facing": -68, "look": "golem"},
            "mom": {"at": [-8.4, 0.0, 3.95], "facing": -115, "look": "golem"},
            "vkid1": {"at": [-5.4, 0.0, 1.35], "facing": -65, "look": "golem"},
            "vkid2": {"at": [-6.6, 0.0, 4.15], "facing": -120, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 70},
                {"kind": "sit", "f": 0, "len": 999},
                {"kind": "ride", "f": 0, "on": "golem", "side": "r", "len": 999},
                {"kind": "wave", "f": 6, "side": "l", "len": 60},
            ],
            "elder1": [{"kind": "wave", "f": 8, "side": "r", "len": 60}, {"kind": "bounce", "f": 4, "n": 4, "every": 14, "hop": 0.32}, {"kind": "expr", "f": 0, "expr": "happy", "len": 70}],
            "mom": [{"kind": "wave", "f": 10, "side": "r", "len": 60}, {"kind": "bounce", "f": 8, "n": 4, "every": 14, "hop": 0.32}, {"kind": "expr", "f": 0, "expr": "happy", "len": 70}],
            "vkid1": [{"kind": "bounce", "f": 2, "n": 5, "every": 12, "hop": 0.45}, {"kind": "wave", "f": 4, "side": "r", "len": 60}, {"kind": "expr", "f": 0, "expr": "happy", "len": 70}],
            "vkid2": [{"kind": "bounce", "f": 6, "n": 5, "every": 12, "hop": 0.45}, {"kind": "wave", "f": 6, "side": "l", "len": 60}, {"kind": "expr", "f": 0, "expr": "happy", "len": 70}],
        },
        props=[{"id": "kpoppy", "item": "poppy", "heldBy": "kid"}],
        raw={
            "tags": ["clear", "lead:golem", "ignore:kid", "ignore:elder1", "ignore:mom", "ignore:vkid1", "ignore:vkid2"],
        },
        compose={"see": [{"id": "golem", "f": [6, "end"]}], "open": False},
        cam_overrides={"shot": "follow_rear", "move": "cut", "subject": "golem", "size": "wide", "azimuth": 154, "azimuthTo": 160, "elevation": 16, "elevationTo": 18, "fov": 60, "fovTo": 64, "headroom": 0.32},
    )

    # 36 (112.47-119.00s): "This is the first time I felt loved without putting a mask on. I finally belong." [NO CTA + JOYFUL BEHIND WALK + FADE TO BLACK]
    sb.add_shot(
        "36",
        set_name="sunrise-street",
        shot="follow_rear",
        subject="golem",
        card="FINAL BEHIND WALK HOME: Golem & poppy-waving green kid walk deeper into sunlit square past villagers/kids jumping for joy -> TTS ends -> soft fade to black!",
        figs={
            "golem": {"walk": {"via": [[-1.0, 0.0, 2.8], [-5.2, 0.0, 2.8]], "frames": [0, 175]}, "facing": 90, "look": "elder1"},
            "kid": {"walk": {"via": [[-1.0, 0.0, 2.8], [-5.2, 0.0, 2.8]], "frames": [0, 175]}, "facing": 90, "look": "vkid1"},
            "elder1": {"at": [-7.2, 0.0, 1.15], "facing": -68, "look": "golem"},
            "mom": {"at": [-8.4, 0.0, 3.95], "facing": -115, "look": "golem"},
            "vkid1": {"at": [-5.4, 0.0, 1.35], "facing": -65, "look": "golem"},
            "vkid2": {"at": [-6.6, 0.0, 4.15], "facing": -120, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 195},
                {"kind": "sit", "f": 0, "len": 999},
                {"kind": "ride", "f": 0, "on": "golem", "side": "r", "len": 999},
                {"kind": "wave", "f": 10, "side": "l", "len": 140},
            ],
            "elder1": [{"kind": "bounce", "f": 4, "n": 11, "every": 14, "hop": 0.32}, {"kind": "wave", "f": 4, "side": "r", "len": 150}, {"kind": "expr", "f": 0, "expr": "happy", "len": 195}],
            "mom": [{"kind": "bounce", "f": 8, "n": 11, "every": 14, "hop": 0.32}, {"kind": "wave", "f": 8, "side": "r", "len": 150}, {"kind": "expr", "f": 0, "expr": "happy", "len": 195}],
            "vkid1": [{"kind": "bounce", "f": 2, "n": 13, "every": 12, "hop": 0.45}, {"kind": "wave", "f": 2, "side": "r", "len": 150}, {"kind": "expr", "f": 0, "expr": "happy", "len": 195}],
            "vkid2": [{"kind": "bounce", "f": 6, "n": 13, "every": 12, "hop": 0.45}, {"kind": "wave", "f": 6, "side": "l", "len": 150}, {"kind": "expr", "f": 0, "expr": "happy", "len": 195}],
        },
        props=[{"id": "kpoppy", "item": "poppy", "heldBy": "kid"}],
        raw={
            "glints": [{"actor": "kid", "f": "@belong", "kind": "joy"}],
            "fadeBlack": [[0, 0.0], ["@belong + 24", 0.0], ["end", 1.0]],
            "tags": ["clear", "lead:golem", "ignore:kid", "ignore:elder1", "ignore:mom", "ignore:vkid1", "ignore:vkid2"],
        },
        compose={"see": [{"id": "golem", "f": [6, "@belong + 20"]}], "open": False},
        cam_overrides={"shot": "follow_rear", "subject": "golem", "size": "wide", "azimuth": 160, "azimuthTo": 168, "elevation": 18, "elevationTo": 20, "fov": 64, "fovTo": 68, "headroom": 0.32},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    main()
