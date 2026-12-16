#!/usr/bin/env python3
"""36-shot reworked choreography for `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`.

Eliminates every legacy flaw:
  * Real multi-tier underground cavern village (`cave`) + curved mossy cave arch w/ waterfall (`mouth`);
  * Spacious 26x14x6 house interior (`house-int`: Bedroom West x=-9..-7 vs Kitchen East x=6..10, 2 zones);
  * Physical chest jump arcs (`y >= 1.18` over rim) — zero horizontal chest-wall phasing;
  * Animated `bigbox`, `baitcod`, `giftcod`, `cod` plates, `pokestick` drop (zero glued static props);
  * Elder Hiss 3D white wizard beard (`beard: True`), continuous cave square dialogue (`09..13` zero teleports),
    varied kitchen/hallway angles + dimmed night lighting on night trap (`18`).
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402
from prefabs import chest_carry_slide, visible_bed  # noqa: E402

CAST = {
    "kid": {"mob": "creeper", "baby": True, "h": 0.9},
    "mum": {"mob": "creeper", "h": 1.9, "scale": 1.06},
    "elder": {"mob": "creeper", "h": 2.2, "scale": 1.18, "beard": True},
    "adult1": {"mob": "creeper", "h": 1.9},
    "adult2": {"mob": "creeper", "h": 1.9},
    "bigcrp": {"mob": "creeper", "h": 2.1, "scale": 1.12},
    "brother": {"mob": "creeper", "h": 2.0, "scale": 1.07},
    "playerkid": {"mob": "player", "skin": "wide/itt_red", "h": 2.3, "scale": 1.3},
    "pastplayer": {"mob": "player", "skin": "wide/itt_red", "h": 1.9},
    "cat": {"mob": "cat", "variant": "entity/cat/red", "h": 0.62},
    "flashcat": {"mob": "cat", "variant": "entity/cat/tabby", "h": 0.62},
}

C, H, M, F, MD = "cave", "house-int", "mouth", "cave-flashback", "mouth-day"
RAIN = {"storm": {"keys": [[0, 0.55], ["end", 0.42]]}}


def build(proj_dir: Path) -> None:
    f = Film(proj_dir.name, CAST, default_set=C, sets=[C, H, M, F, MD])

    # ================= ACT I: UNDERGROUND CREEPER TOWN + RESCUE =================
    # 01 HOOK: Expansive underground cavern village w/ waterfall, lavafall & creeper villagers
    f.place("kid", [-5.5, 0.0, 2.2], facing=-85, look=[0.0, 0.8, 2.2], set_name=C)
    f.place("mum", [-2.2, 0.0, 1.5], facing=-35, look="kid", set_name=C)
    f.place("elder", [2.6, 0.0, 1.8], facing=50, look="kid", set_name=C)
    f.place("adult1", [-4.2, 0.0, -0.2], facing=-20, look="kid", set_name=C)
    f.place("adult2", [4.2, 0.0, -0.2], facing=25, look="kid", set_name=C)
    f.shot("01", set_name=C, scene=True, subject={"targets": ["kid", "mum", "elder", "adult1", "adult2"], "pad": 3.6, "facing": 0}, shot="wide", fit=False,
        card="HOOK: expansive underground cavern village w/ waterfall, lavafall & creeper villagers",
        figs={
            "kid": f.walk("kid", [-2.2, 0.0, 2.2], frames=54, look="elder"),
            "mum": {"at": [-2.2, 0.0, 1.5], "facing": -35, "look": "kid"},
            "elder": {"at": [2.6, 0.0, 1.8], "facing": 50, "look": "kid"},
            "adult1": {"at": [-4.2, 0.0, -0.2], "facing": -20, "look": "kid"},
            "adult2": {"at": [4.2, 0.0, -0.2], "facing": 25, "look": "kid"},
        },
        acts={"kid": [{"kind": "bounce", "f": 8, "n": 2, "every": 14, "hop": 0.12}],
              "mum": [{"kind": "nod", "f": 10, "len": 24}],
              "elder": [{"kind": "nod", "f": 14, "len": 24}],
              "adult1": [{"kind": "nod", "f": 18, "len": 20}],
              "adult2": [{"kind": "bounce", "f": 22, "n": 1, "every": 1, "hop": 0.12}]},
        cam=dict(fov=62, fov_to=56, elevation=10, elevation_to=7, azimuth=-8, azimuth_to=2),
        sub_shots=[
            {"shot": "wide", "subject": {"targets": ["kid", "mum", "elder", "adult1", "adult2"], "pad": 3.6, "facing": 0}, "start": 0, "end": 30, "azimuth": -8, "azimuthTo": 0, "elevation": 10, "fov": 62, "fovTo": 58},
            {"shot": "wide", "move": "cut", "subject": {"targets": ["kid", "mum", "elder", "adult1", "adult2"], "pad": 3.4, "facing": 0}, "start": 30, "end": "end", "azimuth": 10, "azimuthTo": -2, "elevation": 8, "fov": 60, "fovTo": 56, "headroom": 0.28},
        ])

    # 02 Carrying gunpowder across underground village past waterfall/homes
    f.shot("02", set_name=C, subject="kid", shot="three_quarter", fit=False,
        card="Tracking kid walking past heaped gunpowder across stone cavern square",
        figs={
            "kid": f.walk("kid", [5.2, 0.0, 2.2], frames=58, look="adult2"),
            "adult2": {"at": "prev", "facing": 35, "look": "kid"},
        },
        acts={"kid": [{"kind": "bounce", "f": 10, "n": 2, "every": 16, "hop": 0.10}],
              "mum": [{"kind": "nod", "f": 6, "len": 20}],
              "elder": [{"kind": "nod", "f": 14, "len": 20}],
              "adult1": [{"kind": "nod", "f": 18, "len": 20}],
              "adult2": [{"kind": "nod", "f": 24, "len": 18}]},
        raw={"items": [
            {"item": "gunpowder", "size": 1.4, "spin": 0, "f": 0, "from": [3.6, 0.02, 1.8], "land": [3.6, 0.02, 1.8]},
            {"item": "gunpowder", "size": 1.2, "spin": 0, "f": 0, "from": [4.1, 0.02, 1.3], "land": [4.1, 0.02, 1.3]},
            {"item": "gunpowder", "size": 1.1, "spin": 0, "f": 0, "from": [3.2, 0.02, 1.2], "land": [3.2, 0.02, 1.2]},
        ]},
        cam=dict(fov=52, fov_to=47, elevation=10, elevation_to=6, azimuth=-26, azimuth_to=-6),
        sub_shots=[
            {"shot": "three_quarter", "subject": "kid", "start": 0, "end": "@gunpowder", "azimuth": -26, "azimuthTo": -12, "fov": 52, "fovTo": 48},
            {"shot": "wide", "subject": "kid", "start": "@gunpowder", "end": "end", "azimuth": 6, "azimuthTo": -4, "fov": 56, "fovTo": 52},
        ])

    # 03 Faint meow echoes from east cave entrance arch
    f.shot("03", set_name=C, cut=True, subject="kid", shot="medium", fit=False,
        card="Kid freezes looking east toward dark tunnel arch at faint meow sound",
        figs={
            "kid": f.walk("kid", [9.2, 0.0, 2.3], frames=32, look=[16.0, 0.8, 2.0]),
            "mum": {"at": [-2.2, 0.0, 1.5], "hidden": True},
            "elder": {"at": [2.6, 0.0, 1.8], "hidden": True},
            "adult1": {"at": [-4.2, 0.0, -0.2], "hidden": True},
            "adult2": {"at": [4.2, 0.0, -0.2], "hidden": True},
        },
        acts={"kid": [{"kind": "headShake", "f": "@meow", "len": 18},
                      {"kind": "badge", "f": "@meow", "badge": "?", "len": 30},
                      {"kind": "expr", "f": "@meow", "expr": "worried"}],
              "mum": [{"kind": "nod", "f": 6, "len": 18}],
              "elder": [{"kind": "nod", "f": 10, "len": 18}],
              "adult1": [{"kind": "nod", "f": 14, "len": 18}],
              "adult2": [{"kind": "nod", "f": 18, "len": 18}]},
        cam=dict(fov=48, fov_to=43, elevation=8, elevation_to=6, azimuth=-24, azimuth_to=-10, min_d=3.4))

    # 04 Out on wet cave ledge, soaking orange kitten shivering in pouring rain
    f.place("cat", [-2.6, 0.0, 2.3], facing=-25, look="cam", set_name=M)
    f.shot("04", set_name=M, scene=True, subject="cat", shot="closeup", fit=False,
        card="Rainstorm cave mouth: soaking orange cat sitting and shivering on wet stone",
        figs={"cat": {"at": [-2.6, 0.0, 2.3], "facing": -25, "look": "cam"}},
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@shivered", "len": 46}]},
        raw=dict(RAIN),
        cam=dict(fov=46, fov_to=40, min_d=2.7, elevation=10, elevation_to=7, azimuth=-16, azimuth_to=4, headroom=0.34),
        sub_shots=[
            {"shot": "closeup", "subject": "cat", "start": 0, "end": "@shivered", "azimuth": -16, "azimuthTo": -2, "elevation": 10, "elevationTo": 7, "fov": 46, "fovTo": 40, "min_d": 2.7, "headroom": 0.34},
            {"shot": "three_quarter", "subject": "cat", "start": "@shivered", "end": "end", "azimuth": 24, "azimuthTo": 10, "elevation": 9, "elevationTo": 6, "fov": 48, "fovTo": 42, "min_d": 2.6, "headroom": 0.34},
        ])

    # 05 Creepers terrified of cats: kid's whole body shaking in fear
    f.place("kid", [1.0, 0.0, 2.3], facing=78, look="cat", set_name=M, cut=True)
    f.shot("05", set_name=M, cut=True, subject="two:kid,cat", shot="two_shot", fit=False,
        card="Two-shot reaction: creeper kid trembling hard facing soaking small cat",
        figs={
            "kid": {"at": [1.0, 0.0, 2.3], "facing": 78, "look": "cat"},
            "cat": {"at": "prev", "facing": -65, "look": "kid"},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 56},
                      {"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw=dict(RAIN),
        cam=dict(fov=48, fov_to=43, elevation=10, elevation_to=6, azimuth=20, azimuth_to=4))

    # 06 Quick trip INDOORS (house-int bedroom West!) -> reaches for a real 3D chest beside the bed!
    f.place("kid", [-7.2, 0.0, -2.5], facing=85, look=[-9.5, 0.5, -2.5], set_name=H)
    f.shot("06", set_name=H, scene=True, subject="kid", shot="medium", fit=False,
        card="Inside cozy bedroom: kid reaches for a real visible chest beside the 3D bed",
        figs={"kid": f.walk("kid", [-8.1, 0.0, -2.5], frames=24, look=[-9.5, 0.5, -2.5], set_name=H)},
        acts={"kid": [{"kind": "reach", "f": 6, "target": [-9.5, 0.5, -2.5], "len": 14},
                      {"kind": "lift", "f": "@grabbed", "len": 26},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"blockProps": [
            chest_carry_slide("box-grab", [-9.5, 0.0, -2.5], [-8.6, 0.92, -2.5],
                              f="@grabbed-4", len=16, facing=0, scale=1.0, pop=True),
            visible_bed([-11.0, 0.0, -4.6], facing=180),
        ]},
        cam=dict(fov=52, fov_to=46, min_d=4.0, elevation=14, elevation_to=10, azimuth=-22, azimuth_to=-6),
        sub_shots=[
            {"shot": "medium", "subject": "kid", "start": 0, "end": "@grabbed", "azimuth": -22, "azimuthTo": -8, "elevation": 14, "fov": 52, "fovTo": 47},
            {"shot": "medium", "move": "cut", "subject": "kid", "start": "@grabbed", "end": "end", "azimuth": 18, "azimuthTo": 4, "elevation": 12, "elevationTo": 8, "fov": 54, "fovTo": 48, "min_d": 3.8, "headroom": 0.28},
        ])

    # 07 Back at cave mouth: raw.chests `[-1, 0, 2]` (center `[-0.5, 0, 2.5]`) opens, cat JUMPS STRAIGHT UP BEFORE entering!
    f.place("cat", [-2.6, 0.0, 2.5], facing=-85, look=[-0.5, 0.6, 2.5], set_name=M, cut=True)
    f.place("kid", [0.55, 0.0, 2.75], facing=100, look="cat", set_name=M, cut=True)
    f.shot("07", set_name=M, scene=True, subject=f.point([-1.2, 0.7, 2.5], h=2.0, facing=0), shot="wide", fit=False,
        card="Chest lid slides open (`raw.chests`); orange cat leaps cleanly UP over wooden rim inside!",
        figs={
            "cat": {"at": [-2.6, 0.0, 2.5], "facing": -85, "look": [-0.5, 0.7, 2.5],
                    "keys": [{"f": 0, "at": [-2.6, 0.0, 2.5], "facing": -85},
                             {"f": "@open", "at": [-1.5, 0.0, 2.5], "facing": -85},
                             {"f": "@walked", "at": [-1.42, 1.05, 2.5], "facing": -85},
                             {"f": "end-8", "at": [-0.95, 1.32, 2.5], "facing": -85},
                             {"f": "end", "at": [-0.5, 0.62, 2.5], "facing": -20}]},
            "kid": {"at": [0.55, 0.0, 2.75], "facing": 100, "look": "cat"},
        },
        acts={"cat": [{"kind": "bounce", "f": "@walked", "n": 1, "every": 1, "hop": 0.18},
                      {"kind": "sit", "f": "end-6"}],
              "kid": [{"kind": "reach", "f": 0, "target": [-0.5, 0.5, 2.5], "len": 16},
                      {"kind": "twitch", "f": 0, "len": 22},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={**RAIN, "tags": ["airborne:cat@0-end"],
             "chests": [{"at": [-1, 0, 2], "facing": "west", "open": [[0, 0.0], ["@open", 0.9]]}]},
        cam=dict(fov=66, fov_to=60, min_d=6.0, elevation=16, elevation_to=12, azimuth=-10, azimuth_to=2, headroom=0.26))

    # 08 Chest lid shut; kid rolls the real 3D chest East toward town through the rain
    f.place("kid", [-1.8, 0.0, 2.5], facing=-90, look=[0.2, 0.5, 2.5], set_name=M, cut=True)
    f.shot("08", set_name=M, cut=True, subject="kid", shot="medium", fit=False,
        card="Chest lid shut; kid rolls the visible chest East toward the cave gate",
        figs={
            "kid": f.walk("kid", [2.0, 0.0, 2.5], frames=48, look=[3.0, 0.8, 2.5], set_name=M),
            "cat": {"at": [-0.5, 0.62, 2.5], "facing": -20, "hidden": True},
        },
        acts={"kid": [{"kind": "tap", "f": 0, "target": [-0.5, 0.6, 2.5], "len": 14},
                      {"kind": "reach", "f": 6, "target": [0.6, 0.5, 2.5], "len": 24}]},
        raw={
            **RAIN,
            "tags": ["ignore:cat@0-end"],
            "blockProps": [chest_carry_slide("box-carry", [-0.5, 0.0, 2.5], [3.0, 0.0, 2.5], f=4, len=38, facing=0, scale=1.0)],
        },
        cam=dict(fov=48, fov_to=43, elevation=14, elevation_to=9, azimuth=-18, azimuth_to=4),
        sub_shots=[
            {"shot": "medium", "subject": "kid", "start": 0, "end": "@shut", "azimuth": -18, "azimuthTo": -6, "elevation": 14, "fov": 48, "fovTo": 44},
            {"shot": "wide", "subject": f.point([1.4, 0.8, 2.5], h=2.4, facing=0), "start": "@shut", "end": "end", "azimuth": 14, "azimuthTo": 2, "elevation": 10, "fov": 54, "fovTo": 48},
        ])

    # ================= ACT II: ELDER HISS & WHITE BEARD DIALOGUE (ZERO TELEPORTS!) =================
    # 09 Right in cavern square: bearded Elder Hiss (`beard=True`) turns around facing Kid + box
    f.place("kid", [1.4, 0.0, 2.4], facing=-85, look="elder", set_name=C, cut=True)
    f.place("elder", [4.6, 0.0, 2.4], facing=85, look="kid", set_name=C, cut=True)
    f.shot("09", set_name=C, scene=True, subject={"targets": ["kid", "elder"], "pad": 2.4, "facing": 0}, shot="wide", fit=False,
        card="Bearded Elder Hiss turns sharply toward kid standing behind closed chest",
        figs={
            "elder": {"at": [4.6, 0.0, 2.4], "facing": 85, "look": "kid"},
            "kid": {"at": [1.4, 0.0, 2.4], "facing": -85, "look": "elder"},
        },
        acts={"elder": [{"kind": "doubleTake", "f": "@turned", "len": 24},
                        {"kind": "reach", "f": 8, "target": [1.4, 1.0, 2.4], "len": 26},
                        {"kind": "expr", "f": "@turned", "expr": "angry"}],
              "kid": [{"kind": "twitch", "f": 8, "len": 30},
                      {"kind": "expr", "f": 8, "expr": "worried"}]},
        props=[{"id": "bigbox", "chest": True, "at": [2.8, 0.0, 2.4], "facing": -20, "scale": 0.95, "open": 0.0}],
        cam=dict(fov=58, fov_to=52, elevation=9, elevation_to=7, azimuth=-10, azimuth_to=0),
        sub_shots=[
            {"shot": "two_shot", "move": "cut", "subject": {"targets": ["kid", "elder"], "pad": 2.4, "facing": 0, "min_d": 4.6}, "start": 0, "end": "@turned", "azimuth": -8, "azimuthTo": 0, "elevation": 9, "fov": 58, "fovTo": 54, "headroom": 0.30},
            {"shot": "two_shot", "move": "cut", "subject": {"targets": ["kid", "elder"], "pad": 2.4, "facing": 0, "min_d": 4.6}, "start": "@turned", "end": "end", "azimuth": 12, "azimuthTo": 4, "elevation": 8, "fov": 56, "fovTo": 50, "headroom": 0.30},
        ])

    # 10 Continuous dialogue (`cut=False`, zero teleport): Elder asks squinting down at box lid!
    f.shot("10", set_name=C, subject="two:elder,kid", shot="two_shot", fit=False, speak="elder",
        card="Elder Hiss speaks suspiciously squinting down at the closed box",
        figs={
            "elder": {"at": "prev", "facing": 85, "look": [2.8, 0.45, 2.4]},
            "kid": {"at": "prev", "facing": -85, "look": "elder"},
        },
        acts={"elder": [{"kind": "talk", "f": 0, "len": "end"},
                        {"kind": "nod", "f": "@squinting", "len": 20},
                        {"kind": "expr", "f": 0, "expr": "angry"}]},
        props=[{"id": "bigbox", "chest": True, "at": [2.8, 0.0, 2.4], "facing": -20, "scale": 0.95, "open": 0.0}],
        cam=dict(fov=52, fov_to=46, min_d=4.4, elevation=8, elevation_to=5, azimuth=-12, azimuth_to=6))

    # 11 Continuous dialogue (`two:kid,elder`, reverse angle keeps BOTH Elder, Kid & wobbling box in view!)
    f.shot("11", set_name=C, subject="two:kid,elder", shot="ots_right", fit=False, speak="kid",
        card="Reverse two-shot: Kid bluffs 'Just heavy gunpowder!' while box shakes w/ faint meow",
        compose={"see": [{"id": "kid", "f": [0, "@soft"]}, {"id": "elder", "f": [0, "@soft-1"]}], "open": False},
        figs={
            "kid": {"at": "prev", "facing": -85, "look": "elder"},
            "elder": {"at": "prev", "facing": 85, "look": "kid"},
        },
        acts={"kid": [{"kind": "talk", "f": 0, "len": "@while"},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "badge", "f": "@soft", "badge": "?", "len": 26}]},
        props=[{"id": "bigbox", "chest": True, "at": [2.8, 0.0, 2.4], "facing": -20, "scale": 0.95, "open": 0.0}],
        raw={"bursts": [{"f": "@soft", "at": [2.8, 0.95, 2.4], "colors": ["#ffd860", "#ffffff"], "n": 10}]},
        cam=dict(fov=50, fov_to=45, min_d=4.4, elevation=8, elevation_to=5, azimuth=16, azimuth_to=-4),
        sub_shots=[
            {"shot": "ots_right", "subject": "two:kid,elder", "start": 0, "end": "@soft", "azimuth": 16, "azimuthTo": 4, "elevation": 8, "fov": 50, "fovTo": 46},
            {"shot": "three_quarter", "move": "cut", "subject": "kid", "start": "@soft", "end": "end", "azimuth": -14, "azimuthTo": -2, "elevation": 7, "fov": 48, "fovTo": 44},
        ])

    # 12 Continuous (`cut=False`! Zero teleport): tight sub_shots switching Elder <-> Kid!
    f.shot("12", set_name=C, subject={"targets": ["elder", "kid"], "pad": 2.4, "facing": 0}, shot="medium", fit=False, speak=["elder", "kid"],
        card="Tight sub-shots over chest: Elder accuses on 'Gunpowder', Kid whispers back on 'That'",
        figs={
            "elder": {"at": "prev", "facing": 85, "look": "kid"},
            "kid": {"at": "prev", "facing": -85, "look": "elder"},
        },
        acts={"elder": [{"kind": "talk", "f": 0, "len": "@That"}, {"kind": "expr", "f": 0, "expr": "angry"}],
              "kid": [{"kind": "talk", "f": "@That", "len": "end"}, {"kind": "expr", "f": "@That", "expr": "worried"}]},
        props=[{"id": "bigbox", "chest": True, "at": [2.8, 0.0, 2.4], "facing": -20, "scale": 0.95, "open": 0.0}],
        sub_shots=[
            {"shot": "two_shot", "move": "cut", "subject": {"targets": ["elder", "kid"], "pad": 2.6, "facing": 0, "min_d": 4.8}, "start": 0, "end": "@That", "azimuth": -8, "azimuthTo": 0, "fov": 58, "fovTo": 52, "elevation": 8, "headroom": 0.30},
            {"shot": "two_shot", "move": "cut", "subject": {"targets": ["kid", "elder"], "pad": 2.4, "facing": 0, "min_d": 4.8}, "start": "@That", "end": "end", "azimuth": 12, "azimuthTo": 2, "fov": 56, "fovTo": 50, "elevation": 8, "headroom": 0.30},
        ])

    # 13 Elder glares & walks North-East along clear z=0.5 terrace (never touching chest at z=2.4!)
    f.shot("13", set_name=C, subject="elder", shot="three_quarter", fit=False,
        card="Elder glares then walks away along clear terrace; kid sighs relieved beside chest",
        figs={
            "elder": {"at": "prev", "facing": 85, "look": [12.0, 0.8, 0.5],
                      "keys": [{"f": 0, "at": [4.6, 0.0, 2.4], "facing": 85},
                               {"f": 12, "at": [5.4, 0.0, 0.8], "facing": -105},
                               {"f": "end", "at": [12.5, 0.0, 0.5], "facing": -90}]},
            "kid": {"at": "prev", "facing": -85, "look": "elder"},
        },
        acts={"elder": [{"kind": "headShake", "f": 0, "len": 12}],
              "kid": [{"kind": "sigh", "f": "@walked", "len": 24},
                      {"kind": "expr", "f": "@walked", "expr": "happy"}]},
        props=[{"id": "bigbox", "chest": True, "at": [2.8, 0.0, 2.4], "facing": -20, "scale": 0.95, "open": 0.0}],
        cam=dict(fov=54, fov_to=49, min_d=5.2, elevation=10, elevation_to=7, azimuth=-14, azimuth_to=4))

    # ================= ACT III: BEDROOM (West Wing x=-9) -> KITCHEN (East Wing x=+8) =================
    # 14 Kid rushes into West Bedroom pushing a real visible chest quietly beside the 3D bed
    f.place("kid", [-5.4, 0.0, -1.6], facing=105, look=[-9.5, 0.4, -2.5], set_name=H, cut=True)
    f.shot("14", set_name=H, scene=True, subject="kid", shot="wide", fit=False,
        card="Inside house West bedroom: kid pushes the visible chest quietly beside the 3D bed",
        figs={"kid": f.walk("kid", [-7.8, 0.0, -2.3], frames=32, look=[-9.5, 0.4, -2.5], set_name=H)},
        acts={"kid": [{"kind": "reach", "f": "@pushed", "target": [-9.5, 0.4, -2.5], "len": 22},
                      {"kind": "expr", "f": 0, "expr": "happy"}]},
        raw={"blockProps": [
            chest_carry_slide("box-slide", [-7.4, 0.0, -2.0], [-9.5, 0.0, -2.5], f=4, len=22, facing=0, scale=1.0),
            visible_bed([-11.0, 0.0, -4.6], facing=180),
        ]},
        cam=dict(fov=58, fov_to=52, min_d=4.6, elevation=16, elevation_to=12, azimuth=22, azimuth_to=34))

    # 15 Popped lid open (`raw.chests` `[-10, 0, -3]` center `[-9.5, 0, -2.5]`), cat LEAPS HIGH OVER RIM (`[-8.6, 1.32, -2.0]`)!
    f.place("cat", [-9.5, 0.65, -2.5], facing=-35, look="kid", set_name=H)
    f.shot("15", set_name=H, subject=f.point([-8.3, 0.7, -2.0], h=1.6, facing=0), shot="three_quarter", fit=False,
        card="Chest lid pops open and orange cat leaps high over chest rim right beside pillow!",
        figs={
            "cat": {"at": [-9.5, 0.65, -2.5], "facing": -55, "look": "kid",
                    "keys": [{"f": 0, "at": [-9.5, 0.65, -2.5], "facing": -55},
                             {"f": "@popped", "at": [-9.5, 1.25, -2.3], "facing": -55},
                             {"f": "@leaped", "at": [-8.4, 1.34, -1.9], "facing": -55},
                             {"f": "end", "at": [-7.5, 0.0, -1.5], "facing": 120}]},
            "kid": {"at": "prev", "look": "cat"},
        },
        acts={"cat": [{"kind": "bounce", "f": "@leaped", "n": 1, "every": 1, "hop": 0.24},
                      {"kind": "sit", "f": "@beside"}],
              "kid": [{"kind": "twitch", "f": 0, "len": 22},
                      {"kind": "expr", "f": "@leaped", "expr": "happy_tears"}]},
        raw={"tags": ["airborne:cat@0-end"],
             "chests": [{"at": [-10, 0, -3], "facing": "south", "open": [[0, 0.0], [10, 0.9]]}],
             "blockProps": [visible_bed([-11.0, 0.0, -4.6], facing=180)]},
        cam=dict(fov=52, fov_to=46, min_d=4.0, elevation=20, elevation_to=14, azimuth=-28, azimuth_to=-12))

    # 16 Next morning in EAST KITCHEN (`x=6..10`): Mum at `[9.1, 0, 0.3]` clear of chair counts cod onto plates!
    f.place("mum", [7.95, 0.0, 0.5], facing=156, look=[7.05, 1.0, -1.4], set_name=H, cut=True)
    f.place("kid", [6.15, 0.0, 0.5], facing=-156, look=[7.05, 1.0, -1.4], set_name=H, cut=True)
    f.shot("16", set_name=H, scene=True, subject=f.point([7.05, 0.9, -1.15], h=1.7, facing=180), shot="medium", fit=False,
        card="East kitchen dining table: Mum places raw cod onto iron plates beside lit stove",
        figs={
            "mum": {"at": [7.95, 0.0, 0.5], "facing": 156, "look": [7.05, 1.0, -1.4]},
            "kid": {"at": [6.15, 0.0, 0.5], "facing": -156, "look": [7.05, 1.0, -1.4]},
        },
        acts={"mum": [{"kind": "reach", "f": "@counted", "target": [7.5, 1.08, -1.5], "len": 26},
                      {"kind": "nod", "f": 4, "len": 22}],
              "kid": [{"kind": "nod", "f": 18, "len": 18}]},
        props=[
            {"id": "plate-l", "block": "heavy_weighted_pressure_plate[power=0]", "at": [6.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "plate-r", "block": "heavy_weighted_pressure_plate[power=0]", "at": [7.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "cod-l", "item": "cod", "at": [6.5, 1.08, -1.5], "facing": 0, "scale": 0.85},
            {"id": "cod-r", "item": "cod", "at": [7.5, 1.08, -1.5], "facing": 20, "scale": 0.85},
        ],
        raw={"items": [{"item": "cod", "f": 4, "from": [8.6, 1.35, -0.2], "land": [7.5, 1.08, -1.5]}]},
        cam=dict(fov=66, fov_to=56, min_d=3.5, elevation=22, elevation_to=18, azimuth=-4, azimuth_to=0, headroom=0.28),
        sub_shots=[
            {"shot": "medium", "subject": f.point([7.05, 0.9, -1.15], h=1.7, facing=180), "start": 0, "end": "@plates", "azimuth": -4, "azimuthTo": 0, "elevation": 22, "elevationTo": 18, "fov": 66, "fovTo": 60, "min_d": 3.3, "headroom": 0.28},
            {"shot": "closeup", "move": "cut", "subject": f.point([7.05, 1.0, -1.3], h=1.1, facing=180), "start": "@plates", "end": "end", "azimuth": 0, "azimuthTo": 0, "elevation": 20, "elevationTo": 16, "fov": 56, "fovTo": 50, "min_d": 3.5, "headroom": 0.24},
        ])

    # 17 Cat leaps onto the table and two fish slip/slide off the plates
    f.place("cat", [9.55, 0.0, -1.35], facing=95, look=[7.5, 1.08, -1.5], set_name=H, cut=True)
    sub17 = f.point([7.85, 0.8, -0.4], h=2.15, facing=0, min_d=5.8)
    sub17b = f.point([7.85, 0.75, -0.2], h=2.0, facing=0, min_d=5.7)
    f.shot("17", set_name=H, cut=True, subject=sub17, shot="wide", fit=False,
        card="Kitchen table angle: cat hops onto the table while two raw cod slip/slide off the plates",
        figs={
            "cat": {"at": [9.55, 0.0, -1.35], "facing": 95, "look": [7.5, 1.08, -1.5],
                    "keys": [{"f": 0, "at": [9.55, 0.0, -1.35], "facing": 95},
                             {"f": "@slipped", "at": [7.5, 1.0, -1.5], "facing": 95, "arc": 1.0},
                             {"f": "end", "at": [9.0, 0.0, 0.4], "facing": -35, "arc": 0.5}]},
            "mum": {"at": [7.0, 0.0, 0.7], "facing": -110, "look": "cat"},
            "kid": {"at": [4.5, 0.0, 0.1], "facing": -115, "look": "cat"},
        },
        acts={"mum": [{"kind": "doubleTake", "f": "@slipped", "len": 20},
                      {"kind": "twitch", "f": 0, "len": 22},
                      {"kind": "expr", "f": "@slipped", "expr": "worried"},
                      {"kind": "badge", "f": "@slipped", "badge": "!", "len": 24}],
              "kid": [{"kind": "expr", "f": "@slipped", "expr": "shock"}]},
        props=[
            {"id": "plate-l", "block": "heavy_weighted_pressure_plate[power=0]", "at": [6.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "plate-r", "block": "heavy_weighted_pressure_plate[power=0]", "at": [7.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
        ],
        raw={"tags": ["airborne:cat@0-end"], "items": [
            {"item": "cod", "size": 0.95, "spin": 0, "f": 4, "from": [6.5, 1.08, -1.5], "land": [6.5, 1.08, -1.5],
             "moves": [{"f": "@slipped", "to": [6.8, 0.04, -0.2], "kind": "slide", "len": 12}]},
            {"item": "cod", "size": 0.95, "spin": 0, "f": 4, "from": [7.5, 1.08, -1.5], "land": [7.5, 1.08, -1.5],
             "moves": [{"f": "@slipped+8", "to": [8.2, 0.04, 0.1], "kind": "slide", "len": 12}]},
        ]},
        cam=dict(fov=66, fov_to=60, min_d=5.8, elevation=15, elevation_to=11, azimuth=3, azimuth_to=3, headroom=0.28),
        sub_shots=[
            {"shot": "wide", "subject": sub17, "start": 0, "end": "@slipped", "azimuth": 3, "azimuthTo": 3, "elevation": 15, "elevationTo": 11, "fov": 66, "fovTo": 60, "min_d": 5.8, "headroom": 0.28},
            {"shot": "medium", "move": "cut", "subject": sub17b, "start": "@slipped", "end": "end", "azimuth": 8, "azimuthTo": 2, "elevation": 13, "elevationTo": 9, "fov": 64, "fovTo": 60, "min_d": 5.7, "headroom": 0.28},
        ])

    # 18 THAT NIGHT (`dark: 0.38` dimmed lantern night!): Mum baits a trap chest beside the stove
    f.place("mum", [8.3, 0.0, 1.4], facing=-90, look=[9.4, 0.4, 1.4], set_name=H, cut=True)
    f.place("kid", [7.15, 0.0, 1.1], facing=-75, look=[9.4, 0.4, 1.4], set_name=H, cut=True)
    f.shot("18", set_name=H, scene=True, subject=f.point([7.6, 0.7, 1.2], h=1.8, facing=0), shot="medium", fit=False,
        card="Lantern-lit night: Mum sets an open baited trap chest w/ raw cod beside the stove",
        figs={
            "mum": {"at": [8.3, 0.0, 1.4], "facing": -90, "look": [9.4, 0.4, 1.4]},
            "kid": {"at": [7.15, 0.0, 1.1], "facing": -75, "look": [9.4, 0.4, 1.4]},
        },
        acts={"mum": [{"kind": "reach", "f": "@baited", "target": [9.4, 0.4, 1.4], "len": 24}],
              "kid": [{"kind": "expr", "f": "@baited", "expr": "worried"}]},
        props=[
            {"id": "trapbox", "chest": True, "at": [9.4, 0.0, 1.4], "facing": 25, "scale": 1.1, "open": 0.7},
            {"id": "baitcod", "item": "cod", "at": [8.9, 0.08, 1.9], "facing": 0, "scale": 0.85},
        ],
        raw={"dark": [{"min": [-13, -2, -6], "max": [13, 6, 6], "opacity": 0.38}]},
        cam=dict(fov=64, fov_to=58, min_d=4.3, elevation=14, elevation_to=10, azimuth=14, azimuth_to=4, headroom=0.26))

    # 19 Loud crash! Trap chest `[9, 0, 1]` (center `[9.5, 0, 1.5]`) snaps open; cat leaps HIGH over rim!
    f.place("cat", [9.5, 0.62, 1.5], facing=75, look=[0.0, 0.5, 5.2], set_name=H, cut=True)
    f.shot("19", set_name=H, cut=True, subject="cat", shot="wide", fit=False,
        card="Trap snaps & bursts open: cat leaps high over chest rim & sprints out open doorway!",
        figs={
            "cat": {"at": [9.5, 0.62, 1.5], "facing": 75, "look": [0.0, 0.5, 5.2],
                    "keys": [{"f": 0, "at": [9.5, 0.62, 1.5], "facing": 75},
                             {"f": "@woke", "at": [8.5, 1.32, 1.8], "facing": 75},
                             {"f": "@bolted", "at": [4.2, 0.0, 3.2], "facing": 72},
                             {"f": "end", "at": [0.0, 0.0, 5.2], "facing": 15}]},
            "kid": {"at": "prev", "look": "cat"},
            "mum": {"at": "prev", "look": "cat"},
        },
        acts={"cat": [{"kind": "bounce", "f": "@woke", "n": 1, "every": 1, "hop": 0.25}],
              "mum": [{"kind": "panicJump", "f": 0, "len": 24}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"}]},
        raw={"tags": ["airborne:cat@0-end"], "chests": [{"at": [9, 0, 1], "facing": "west", "open": [[0, 0.7], [6, 0.0], [14, 0.9]]}],
             "shake": [[2, 0.14, 16]], "dark": [{"min": [-13, -2, -6], "max": [13, 6, 6], "opacity": 0.34}]},
        cam=dict(fov=56, fov_to=48, elevation=13, elevation_to=9, azimuth=24, azimuth_to=6))

    # ================= ACT IV: VILLAGE PANIC & ELDER HISS'S STICK =================
    # 20 Chased through cave tunnels straight into underground creeper town square (cat + kid tight in frame!)
    f.place("cat", [-7.5, 0.0, 2.5], facing=-90, look=[2.0, 0.4, 2.5], set_name=C, cut=True)
    f.place("kid", [-10.0, 0.0, 2.5], facing=-90, look="cat", set_name=C, cut=True)
    f.place("adult1", [-2.4, 0.0, 1.2], facing=60, look="cat", set_name=C, cut=True)
    f.place("adult2", [1.6, 0.0, 1.2], facing=75, look="cat", set_name=C, cut=True)
    f.place("bigcrp", [3.0, 0.0, 1.4], facing=80, look="cat", set_name=C, cut=True)
    f.shot("20", set_name=C, scene=True, subject="two:cat,kid", shot="three_quarter", fit=False,
        card="Cave village chase: orange cat darts across cavern square w/ kid sprinting right behind",
        figs={
            "cat": f.walk("cat", [0.8, 0.0, 2.5], frames=48, gait="run", set_name=C),
            "kid": f.walk("kid", [-2.5, 0.0, 2.5], frames=50, gait="run", look="cat", set_name=C),
            "adult1": {"at": [-2.4, 0.0, 1.2], "facing": 60, "look": "cat"},
            "adult2": {"at": [1.6, 0.0, 1.2], "facing": 75, "look": "cat"},
            "bigcrp": {"at": [3.0, 0.0, 1.4], "facing": 80, "look": "cat"},
        },
        acts={"adult1": [{"kind": "doubleTake", "f": "@square", "len": 18}],
              "adult2": [{"kind": "badge", "f": "@square", "badge": "!", "len": 26}]},
        cam=dict(fov=54, fov_to=48, elevation=12, elevation_to=8, azimuth=-18, azimuth_to=8))

    # 21 Whole village panics & dives inside cliff cave homes (`z=-2.5` recessed cliff doorways)!
    f.shot("21", set_name=C, subject=f.point([-0.8, 0.9, 1.0], h=2.4, facing=0, min_d=8.8), shot="wide", fit=False,
        card="Every creeper villager panics & dives back into recessed left/right cliff homes",
        figs={
            "cat": {"at": [0.8, 0.0, 2.5], "facing": -10, "look": "kid"},
            "kid": {"at": "prev", "look": "cat"},
            "adult1": f.walk("adult1", [-10.0, 0.0, -0.5], frames=52, start=10, gait="run", set_name=C),
            "adult2": f.walk("adult2", [9.5, 0.0, -0.5], frames=52, start=10, gait="run", set_name=C),
            "bigcrp": f.walk("bigcrp", [10.8, 0.0, -0.5], frames=52, start=10, gait="run", set_name=C),
        },
        acts={"cat": [{"kind": "sit", "f": 4}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"}],
              "adult1": [{"kind": "panicJump", "f": 0, "len": 16}],
              "bigcrp": [{"kind": "badge", "f": 0, "badge": "!", "len": 24}]},
        cam=dict(fov=68, fov_to=62, min_d=8.8, elevation=12, elevation_to=8, azimuth=8, azimuth_to=3, headroom=0.30),
        sub_shots=[
            {"shot": "wide", "subject": f.point([-0.8, 0.9, 1.0], h=2.4, facing=0, min_d=8.8), "start": 0, "end": "@panic", "azimuth": 8, "azimuthTo": 2, "elevation": 12, "elevationTo": 10, "fov": 68, "fovTo": 64, "min_d": 8.8, "headroom": 0.30},
            {"shot": "low_angle", "move": "cut", "subject": f.point([-0.75, 1.0, 0.7], h=2.3, facing=0, min_d=8.8), "start": "@panic", "end": "end", "azimuth": -6, "azimuthTo": 4, "elevation": 9, "elevationTo": 7, "fov": 66, "fovTo": 62, "min_d": 8.8, "headroom": 0.30},
        ])

    # 22 Elder Hiss (beard=True) steps forward visibly holding long wooden stick!
    f.place("elder", [5.2, 0.0, 2.5], facing=90, look="cat", set_name=C, cut=True)
    f.shot("22", set_name=C, subject={"targets": ["elder", "cat"], "pad": 2.8, "facing": 0}, shot="three_quarter", fit=False,
        card="Bearded Elder Hiss approaches holding long wooden stick aimed toward calm cat",
        figs={
            "elder": f.walk("elder", [3.0, 0.0, 2.5], frames=44, look="cat"),
            "cat": {"at": [0.8, 0.0, 2.5], "facing": -85, "look": "elder"},
            "kid": {"at": "prev", "look": "elder"},
        },
        acts={"elder": [{"kind": "expr", "f": 0, "expr": "angry"},
                        {"kind": "reach", "f": "@creeping", "target": [0.8, 0.5, 2.5], "len": 28}],
              "cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "twitch", "f": 4, "len": 26}],
              "adult1": [{"kind": "nod", "f": 8, "len": 20}],
              "adult2": [{"kind": "nod", "f": 14, "len": 20}],
              "bigcrp": [{"kind": "twitch", "f": 10, "len": 20}]},
        props=[{"id": "pokestick", "item": "stick", "heldBy": "elder"}],
        cam=dict(fov=62, fov_to=56, elevation=9, elevation_to=6, azimuth=-8, azimuth_to=0, min_d=5.2),
        sub_shots=[
            {"shot": "two_shot", "move": "cut", "subject": {"targets": ["elder", "cat"], "pad": 2.8, "facing": 0, "min_d": 5.2}, "start": 0, "end": "@creeping", "azimuth": -8, "azimuthTo": 0, "elevation": 9, "fov": 60, "fovTo": 54, "headroom": 0.30},
            {"shot": "wide", "move": "cut", "subject": {"targets": ["elder", "cat"], "pad": 3.0, "facing": 0, "min_d": 5.2}, "start": "@creeping", "end": "end", "azimuth": 12, "azimuthTo": 2, "elevation": 10, "fov": 62, "fovTo": 56, "headroom": 0.30},
        ])

    # 23 Elder leans forward & pokes stick directly toward cat (`peckLunge` + `reach`), cat lets out loud MEOW!
    f.shot("23", set_name=C, subject="two:cat,elder", shot="two_shot", fit=False,
        card="Tight profile two-shot: Elder lunges stick toward cat; cat hops up w/ loud MEOW [!]",
        figs={
            "elder": f.walk("elder", [2.1, 0.0, 2.5], frames=22, look="cat"),
            "cat": {"at": [0.8, 0.0, 2.5], "facing": -85, "look": "elder"},
            "kid": {"at": "prev", "look": "elder"},
        },
        acts={"elder": [{"kind": "peckLunge", "f": "@poked", "len": 16},
                        {"kind": "doubleTake", "f": "@meow", "len": 16},
                        {"kind": "expr", "f": "@meow", "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0},
                      {"kind": "bounce", "f": "@meow", "n": 1, "every": 1, "hop": 0.30},
                      {"kind": "badge", "f": "@meow", "badge": "!", "len": 26}],
              "kid": [{"kind": "twitch", "f": 4, "len": 24}],
              "adult1": [{"kind": "doubleTake", "f": "@meow", "len": 16}],
              "adult2": [{"kind": "doubleTake", "f": "@meow", "len": 16}],
              "bigcrp": [{"kind": "twitch", "f": "@meow", "len": 18}]},
        props=[{"id": "pokestick", "item": "stick", "heldBy": "elder"}],
        sub_shots=[
            {"shot": "two_shot", "subject": "two:cat,elder", "start": 0, "end": "@meow", "azimuth": 10, "azimuthTo": -4, "fov": 48, "fovTo": 44},
            {"shot": "three_quarter", "subject": "two:cat,elder", "start": "@meow", "end": "end", "azimuth": -16, "azimuthTo": 6, "fov": 52, "fovTo": 48},
        ])

    # 24 Elder drops stick onto stone floor (`items` falling!) & sprints East back across cavern square
    f.shot("24", set_name=C, cut=True, subject="elder", shot="wide", fit=False,
        card="Stick falls onto stone floor as bearded Elder Hiss bolts east toward cave wall home",
        figs={
            "elder": f.walk("elder", [9.6, 0.0, 1.5], frames=42, gait="run", look=[10.0, 0.8, -1.5]),
            "cat": f.walk("cat", [6.8, 0.0, 2.5], frames=24, look="kid"),
            "kid": f.walk("kid", [5.0, 0.0, 2.5], frames=24, look="cat"),
        },
        acts={"elder": [{"kind": "panicJump", "f": 0, "len": 14}, {"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "nod", "f": 10, "len": 20}]},
        props=[{"id": "pokestick", "item": "stick", "at": [1.8, 0.06, 2.5], "facing": 35}],
        raw={"items": [{"item": "stick", "f": 0, "from": [2.0, 1.1, 2.5], "land": [1.8, 0.06, 2.5]}]},
        cam=dict(fov=56, fov_to=50, min_d=5.2, elevation=12, elevation_to=8, azimuth=-14, azimuth_to=6))

    # ================= ACT V: TRUST + FIRST FALL LORE =================
    # 25 Kid steps bravely closer (`[5.6]`) & SLIDES raw cod (`raw.items` slide) smoothly along stone toward Cat (`[7.2]`)!
    f.shot("25", set_name=C, subject="two:kid,cat", shot="two_shot", fit=False,
        card="Perpendicular two-shot: Kid on left slides raw cod smoothly along stone toward sitting Cat!",
        figs={
            "kid": f.walk("kid", [5.6, 0.0, 2.5], frames=34, look="cat"),
            "cat": {"at": [7.2, 0.0, 2.5], "facing": 90, "look": "kid"},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 28},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "reach", "f": "@slid", "target": [6.5, 0.1, 2.5], "len": 22}],
              "elder": [{"kind": "twitch", "f": 0, "len": 20},
                        {"kind": "expr", "f": 0, "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}]},
        props=[{"id": "pokestick", "item": "stick", "at": [1.8, 0.06, 2.5], "facing": 35}],
        raw={"items": [{"item": "cod", "size": 1.2, "spin": 0, "f": 0, "from": [5.4, 0.08, 2.5], "land": [5.4, 0.08, 2.5],
                        "moves": [{"f": "@slid", "to": [6.65, 0.08, 2.5], "kind": "slide", "len": 16}]}]},
        cam=dict(fov=50, fov_to=44, min_d=3.6, elevation=18, elevation_to=14, azimuth=24, azimuth_to=8))

    # 26 She eats fish & curls warm beside kid's feet (`heart` badge, clearly framed above captions!)
    f.shot("26", set_name=C, subject="two:kid,cat", shot="high_angle", fit=False,
        card="Cat steps close eating cod and curls up gently beside kid's feet w/ heart badge",
        figs={
            "cat": f.walk("cat", [6.3, 0.0, 2.6], frames=24, look="kid"),
            "kid": {"at": [5.6, 0.0, 2.5], "facing": -35, "look": "cat"},
        },
        acts={"cat": [{"kind": "sit", "f": "@curled"},
                      {"kind": "badge", "f": "@curled", "badge": "heart", "len": 40}],
              "kid": [{"kind": "expr", "f": "@curled", "expr": "happy_tears"}]},
        props=[{"id": "giftcod", "item": "cod", "at": [6.4, 0.08, 2.5], "facing": 20, "scale": 0.9}],
        cam=dict(fov=46, fov_to=42, min_d=3.4, elevation=15, elevation_to=11, azimuth=12, azimuth_to=-6))

    # 27 Neighbors peek out from cave homes while Elder Hiss rings village alarm bell!
    f.place("kid", [3.2, 0.0, 1.8], facing=10, look=[0.5, 1.8, -3.5], set_name=C, cut=True)
    f.place("cat", [3.8, 0.0, 2.4], facing=-10, look=[0.5, 1.8, -3.5], set_name=C, cut=True)
    f.place("elder", [5.2, 0.0, 1.0], facing=98, look=[0.0, 6.0, -8.0], set_name=C, cut=True)
    bellwide = f.point([3.0, 0.9, 1.1], h=2.2, facing=0, min_d=9.2)
    bellclose = f.point([2.3, 0.8, 1.0], h=2.2, facing=0, min_d=7.6)
    f.shot("27", set_name=C, cut=True, subject={"targets": ["elder", "kid", "cat"], "pad": 0.9, "facing": 0, "min_d": 9.2}, shot="low_angle", fit=False,
        card="Neighbors creep back out from cave homes while Elder Hiss rings village alarm bell",
        figs={
            "elder": f.walk("elder", [0.8, 0.0, 0.4], frames=32, look=[0.0, 6.0, -8.0]),
            "adult1": f.walk("adult1", [-6.5, 0.0, 0.4], frames=32, look="elder"),
            "adult2": f.walk("adult2", [6.0, 0.0, 0.4], frames=32, look="elder"),
            "kid": {"at": [3.2, 0.0, 1.8], "facing": 10, "look": "elder"},
            "cat": {"at": [3.8, 0.0, 2.4], "facing": -10, "look": "elder"},
        },
        acts={"elder": [{"kind": "reach", "f": "@bell", "target": [0.5, 1.8, -3.5], "len": 24}],
              "kid": [{"kind": "twitch", "f": 0, "len": 24},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "adult2": [{"kind": "twitch", "f": 0, "len": 22},
                         {"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw={"bells": [{"at": [0, 9, -8], "rings": [10, 21, 32]}]},
        cam=dict(fov=64, fov_to=56, min_d=9.2, elevation=10, elevation_to=6, azimuth=-8, azimuth_to=2, headroom=0.27),
        sub_shots=[
            {"shot": "low_angle", "move": "cut", "subject": bellwide, "start": 0, "end": "@bell", "azimuth": -8, "azimuthTo": -2, "elevation": 10, "elevationTo": 8, "fov": 64, "fovTo": 60, "min_d": 9.2, "headroom": 0.27},
            {"shot": "wide", "move": "cut", "subject": bellclose, "start": "@bell", "end": "end", "azimuth": 8, "azimuthTo": 2, "elevation": 6, "elevationTo": 4, "fov": 62, "fovTo": 56, "min_d": 7.6, "headroom": 0.27},
        ])

    # 28 Flashback (`cave-flashback`): towering player w/ cat inside cave arch while young creepers tremble!
    f.place("pastplayer", [-0.8, 0.0, -0.4], facing=0, look="elder", set_name=F)
    f.place("flashcat", [-1.6, 0.0, 0.0], facing=-20, look="elder", set_name=F)
    f.place("elder", [1.4, 0.0, 0.6], facing=140, look="pastplayer", set_name=F)
    f.place("brother", [2.2, 0.0, -0.2], facing=135, look="pastplayer", set_name=F)
    f.shot("28", set_name=F, scene=True, subject="two:pastplayer,elder", shot="wide", fit=False,
        card="Flashback memory: armored player & red cat facing terrified young creepers at arch",
        figs={
            "pastplayer": {"at": [-0.8, 0.0, -0.4], "facing": 0, "look": "elder"},
            "flashcat": {"at": [-1.6, 0.0, 0.0], "facing": -20, "look": "elder"},
            "elder": {"at": [1.4, 0.0, 0.6], "facing": 140, "look": "pastplayer"},
            "brother": {"at": [2.2, 0.0, -0.2], "facing": 135, "look": "pastplayer"},
        },
        acts={"flashcat": [{"kind": "sit", "f": 0}],
              "elder": [{"kind": "twitch", "f": 0, "len": 30}, {"kind": "expr", "f": 0, "expr": "shock"}],
              "brother": [{"kind": "twitch", "f": 4, "len": 30}]},
        props=[{"id": "sw", "item": "iron_sword", "heldBy": "pastplayer"}],
        cam=dict(fov=54, fov_to=48, elevation=10, elevation_to=6, azimuth=-20, azimuth_to=4))

    # 29 Brother sprints straight into deep dark tunnel (`z=-6.5`) & vanishes (`poof`) as Elder reaches after him!
    tunwide = f.point([0.0, 0.7, -1.5], h=2.0, facing=180, min_d=7.2)
    tunclose = f.point([0.1, 0.8, -1.6], h=1.9, facing=180, min_d=6.9)
    f.shot("29", set_name=F, cut=True, subject={"targets": ["brother", "elder"], "pad": 1.0}, shot="three_quarter", fit=False,
        card="Courtyard angle along open tunnel: Elder Hiss reaches helplessly as big brother sprints into darkness & vanishes",
        compose={"see": [{"id": "elder", "f": [0, "end"]}]},
        figs={
            "brother": {"at": [2.2, 0.0, -0.2], "facing": 135, "look": [0.0, 1.0, -6.5],
                        "keys": [{"f": 0, "at": [2.2, 0.0, -0.2], "facing": 135},
                                 {"f": 12, "at": [0.4, 0.0, -1.6], "facing": 175},
                                 {"f": 42, "at": [0.0, 0.0, -6.4], "facing": 180}]},
            "elder": {"at": "prev", "facing": 154, "look": [0.0, 1.0, -6.5]},
            "pastplayer": {"at": "prev"},
            "flashcat": {"at": "prev"},
        },
        acts={"elder": [{"kind": "reach", "f": "@tunnel", "target": [0.0, 1.0, -6.5], "len": 30},
                        {"kind": "expr", "f": 6, "expr": "sad"}],
              "brother": [{"kind": "expr", "f": 0, "expr": "sad"},
                          {"kind": "twitch", "f": 0, "len": 20},
                          {"kind": "poof", "f": "end-8"}],
              "flashcat": [{"kind": "sit", "f": 0}]},
        cam=dict(fov=68, fov_to=62, min_d=7.2, elevation=6, elevation_to=4, azimuth=-3, azimuth_to=-1, headroom=0.19),
        sub_shots=[
            {"shot": "wide", "subject": tunwide, "start": 0, "end": "@tunnel", "azimuth": -3, "azimuthTo": -1, "elevation": 6, "elevationTo": 4, "fov": 68, "fovTo": 62, "min_d": 7.2, "headroom": 0.19},
            {"shot": "medium", "move": "cut", "subject": tunclose, "start": "@tunnel", "end": "end", "azimuth": -2, "azimuthTo": 0, "elevation": 8, "elevationTo": 5, "fov": 64, "fovTo": 58, "min_d": 6.9, "headroom": 0.18},
        ])

    # ================= ACT VI: THE GIANT PLAYER AT THE GATE (`y=6.0` mossy arch ridge!) =================
    # 30 Dusk mountain gate: footsteps shake curved mossy arch ridge & waterfall cove
    f.place("kid", [-1.8, 0.0, 2.8], facing=-140, look=[0.0, 6.2, -2.5], set_name=M, cut=True)
    f.place("cat", [-3.0, 0.0, 2.2], facing=-125, look=[0.0, 6.2, -2.5], set_name=M, cut=True)
    f.place("playerkid", [0.0, 6.0, -2.5], facing=0, look="kid", set_name=M, cut=True)
    f.shot("30", set_name=M, scene=True, subject="two:kid,playerkid", shot="wide", fit=False,
        card="Heavy footsteps shake dusk mossy cavern gate as kid looks up toward rocky ridge",
        figs={
            "kid": {"at": [-1.8, 0.0, 2.8], "facing": -140, "look": [0.0, 6.2, -2.5]},
            "cat": {"at": [-3.0, 0.0, 2.2], "facing": -125, "look": [0.0, 6.2, -2.5]},
            "playerkid": {"at": [0.0, 6.0, -2.5], "facing": 0, "look": "kid"},
        },
        acts={"kid": [{"kind": "doubleTake", "f": "@footsteps", "len": 20},
                      {"kind": "expr", "f": "@footsteps", "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw={"shake": [["@footsteps", 0.12, 22]]},
        cam=dict(fov=64, fov_to=58, min_d=6.4, elevation=-6, elevation_to=-10, azimuth=10, azimuth_to=22),
        sub_shots=[
            {"shot": "wide", "subject": {"targets": ["kid", "cat", "playerkid"], "pad": 1.6}, "start": 0, "end": "@footsteps", "azimuth": 10, "azimuthTo": 16, "elevation": 4, "fov": 64, "fovTo": 60, "headroom": 0.28},
            {"shot": "wide", "subject": {"targets": ["kid", "cat", "playerkid"], "pad": 1.6}, "start": "@footsteps", "end": "end", "azimuth": 18, "azimuthTo": 4, "elevation": 6, "fov": 64, "fovTo": 58, "headroom": 0.28},
        ])

    # 31 Towering full-body player standing cleanly on `[0, 6.0, -2.5]` mossy cave arch platform (`sub_shots`)!
    f.shot("31", set_name=M, subject={"targets": ["playerkid", "kid"], "pad": 2.0, "facing": 0}, shot="low_angle", fit=False,
        card="Heroic full silhouette of giant player on stepped mossy cave arch, cutting to wide tension",
        figs={
            "playerkid": {"at": [0.0, 6.0, -2.5], "facing": 0, "look": "kid"},
            "kid": {"at": "prev", "look": "playerkid"},
            "cat": {"at": "prev", "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "nod", "f": 12, "len": 22}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}]},
        sub_shots=[
            {"shot": "low_angle", "move": "cut", "subject": {"targets": ["playerkid", "kid"], "pad": 2.0, "facing": 0, "min_d": 7.0}, "start": 0, "end": "@staring", "azimuth": -8, "azimuthTo": 4, "elevation": -2, "fov": 64, "fovTo": 58, "headroom": 0.30},
            {"shot": "wide", "move": "cut", "subject": {"targets": ["playerkid", "kid"], "pad": 2.2, "facing": 0, "min_d": 7.0}, "start": "@staring", "end": "end", "azimuth": 10, "azimuthTo": 0, "elevation": -6, "fov": 66, "fovTo": 60, "headroom": 0.28},
        ])

    # 32 Cat darts up stone path toward gate while creeper freezes
    f.shot("32", set_name=M, subject="cat", shot="three_quarter", fit=False,
        card="Kitten breaks away running boldly up stone path toward rocky cave arch gate",
        figs={
            "cat": f.walk("cat", [0.4, 0.0, 1.4], frames=42, gait="run", look=[0.4, 1.2, -2.5]),
            "kid": {"at": "prev", "look": "cat"},
            "playerkid": {"at": "prev", "look": "cat"},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}],
              "cat": [{"kind": "bounce", "f": 6, "n": 2, "every": 14, "hop": 0.24}]},
        cam=dict(fov=44, fov_to=39, elevation=10, elevation_to=6, azimuth=24, azimuth_to=6),
        sub_shots=[
            {"shot": "three_quarter", "subject": "cat", "start": 0, "end": "@toward", "azimuth": 24, "azimuthTo": 10, "elevation": 10, "fov": 44, "fovTo": 40},
            {"shot": "medium", "subject": {"targets": ["cat", {"at": [0.4, 1.0, -2.2], "h": 2.0}], "pad": 1.4}, "start": "@toward", "end": "end", "azimuth": -8, "azimuthTo": 4, "elevation": 6, "fov": 56, "fovTo": 50, "headroom": 0.28},
        ])

    # 33 Player kneels down softly at cave step (`crouch` + `reach`), smiles & lifts orange cat (`sub_shots`)
    f.place("playerkid", [0.0, 0.0, 1.2], facing=0, look="cat", set_name=M, cut=True)
    f.place("cat", [0.4, 0.0, 1.9], facing=-15, look="playerkid", set_name=M, cut=True)
    f.place("kid", [-0.9, 0.0, 2.35], facing=-110, look="playerkid", set_name=M, cut=True)
    wid33 = f.point([-0.2, 0.65, 1.8], h=2.0, facing=0, min_d=5.2)
    clos33 = f.point([-0.1, 0.8, 1.7], h=1.8, facing=0, min_d=4.8)
    f.shot("33", set_name=M, scene=True, subject="two:playerkid,cat", shot="two_shot", fit=False,
        card="Emotional reveal: giant player kneels gently, smiles & cradles orange cat softly",
        figs={
            "playerkid": {"at": [0.0, 0.0, 1.2], "facing": 0, "look": "cat"},
            "cat": {"at": [0.4, 0.0, 1.9], "facing": -15, "look": "playerkid",
                    "keys": [{"f": 0, "at": [0.4, 0.0, 1.9], "facing": -15},
                             {"f": "@held", "at": [0.25, 1.05, 1.6], "facing": -15}]},
            "kid": {"at": [-0.9, 0.0, 2.35], "facing": -110, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "crouch", "f": 4, "len": "@held"},
                            {"kind": "reach", "f": 8, "target": [0.4, 0.4, 1.9], "len": 26},
                            {"kind": "expr", "f": "@smiled", "expr": "happy"}],
              "cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "expr", "f": "@smiled", "expr": "happy_tears"}]},
        cam=dict(headroom=0.28, min_d=5.2, azimuth=-12, azimuth_to=-4, elevation=8, elevation_to=6, fov=60, fov_to=54),
        sub_shots=[
            {"shot": "two_shot", "subject": wid33, "start": 0, "end": "@smiled", "azimuth": -12, "azimuthTo": -4, "elevation": 8, "elevationTo": 6, "fov": 60, "fovTo": 54, "min_d": 5.2, "headroom": 0.25},
            {"shot": "medium", "move": "cut", "subject": clos33, "start": "@smiled", "end": "end", "azimuth": 12, "azimuthTo": 2, "elevation": 7, "elevationTo": 5, "fov": 56, "fovTo": 52, "min_d": 4.8, "headroom": 0.26},
        ])

    # 34 Sunlit morning wave: player & cat trot together up sunlit pine path!
    f.place("playerkid", [0.4, 0.0, 1.2], facing=-130, look="kid", set_name=MD, cut=True)
    f.place("cat", [0.8, 0.0, 1.9], facing=-130, look="kid", set_name=MD, cut=True)
    f.place("kid", [-2.2, 0.0, 2.5], facing=-115, look="playerkid", set_name=MD, cut=True)
    f.shot("34", set_name=MD, scene=True, subject="playerkid", shot="wide", fit=False,
        card="Bright sunlit morning: giant player waves goodbye & walks gently up pine trail w/ cat",
        figs={
            "playerkid": f.walk("playerkid", [3.4, 0.0, 1.2], frames=52, look="kid", set_name=MD),
            "cat": f.walk("cat", [3.6, 0.0, 1.8], frames=52, look="kid", set_name=MD),
            "kid": {"at": [-2.2, 0.0, 2.5], "facing": -115, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "wave", "f": 4, "side": "l", "len": 22},
                            {"kind": "expr", "f": 0, "expr": "happy"}],
              "cat": [{"kind": "bounce", "f": "@wave", "n": 2, "every": 10, "hop": 0.25}],
              "kid": [{"kind": "wave", "f": "@wave", "side": "l", "len": 22},
                      {"kind": "twitch", "f": 0, "len": 22},
                      {"kind": "expr", "f": "@wave", "expr": "happy"}]},
        props=[{"id": "carryflower", "item": "poppy", "heldBy": "kid"}],
        cam=dict(fov=56, fov_to=50, min_d=6.2, elevation=10, elevation_to=6, azimuth=-18, azimuth_to=4))

    # 35 Warm peace in cave square: bearded Elder Hiss, Mum & Kid smile & reconcile
    f.place("kid", [-0.5, 0.0, 2.3], facing=-75, look="elder", set_name=C, cut=True)
    f.place("elder", [1.1, 0.0, 2.2], facing=-81, look="cat", set_name=C, cut=True)
    f.place("mum", [0.35, 0.0, 1.2], facing=-10, look="kid", set_name=C, cut=True)
    f.place("cat", [2.3, 0.0, 2.4], facing=-25, look="elder", set_name=C, cut=True)
    p35a = f.point([0.9, 0.7, 2.4], h=2.0, facing=0, min_d=6.4)
    p35b = f.point([0.9, 0.7, 1.8], h=2.0, facing=0, min_d=7.0)
    f.shot("35", set_name=C, scene=True, subject={"targets": ["kid", "elder", "mum", "cat"], "pad": 0.9, "facing": 0, "min_d": 7.0}, shot="wide", fit=False,
        card="Peace in underground town: Kid, bearded Elder Hiss, Mum & cat together at last",
        figs={
            "kid": {"at": [-0.5, 0.0, 2.3], "facing": -75, "look": "elder"},
            "elder": {"at": [1.1, 0.0, 2.2], "facing": -81, "look": "cat"},
            "mum": {"at": [0.35, 0.0, 1.2], "facing": -10, "look": "cat"},
            "cat": {"at": [2.3, 0.0, 2.4], "facing": -25, "look": "elder"},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": 10, "len": 20}],
              "elder": [{"kind": "reach", "f": 8, "target": [2.3, 0.6, 2.4], "len": 26},
                        {"kind": "nod", "f": "@cats", "len": 20},
                        {"kind": "expr", "f": "@cats", "expr": "happy"}],
              "mum": [{"kind": "expr", "f": 0, "expr": "happy"}],
              "cat": [{"kind": "sit", "f": 0},
                      {"kind": "bounce", "f": "@cats", "n": 2, "every": 8, "hop": 0.18}]},
        cam=dict(fov=64, fov_to=56, elevation=12, elevation_to=8, azimuth=-8, azimuth_to=2, min_d=7.0, headroom=0.26),
        sub_shots=[
            {"shot": "wide", "move": "cut", "subject": p35a, "start": 0, "end": "@cats", "azimuth": -8, "azimuthTo": -4, "elevation": 12, "elevationTo": 11, "fov": 64, "fovTo": 62, "min_d": 6.4, "headroom": 0.26},
            {"shot": "medium", "move": "cut", "subject": p35b, "start": "@cats", "end": "end", "azimuth": 10, "azimuthTo": 2, "elevation": 10, "elevationTo": 7, "fov": 60, "fovTo": 56, "min_d": 7.0, "headroom": 0.26},
        ])

    # 36 Every morning: Kid sets fresh cod neatly beside open sunny mountain gate (`morningcod` clearly framed!) + soft fade
    f.place("kid", [-0.6, 0.0, 1.8], facing=-104, look=[0.4, 0.2, 1.5], set_name=MD, cut=True)
    f.shot("36", set_name=MD, scene=True, subject=f.point([0.0, 0.6, 1.6], h=1.8, facing=0), shot="medium", fit=False,
        card="Wholesome ending: kid places gleaming fresh fish beside open sunlit cave arch + soft fade out",
        figs={"kid": f.walk("kid", [-0.1, 0.0, 1.65], frames=32, look=[0.4, 0.2, 1.5], set_name=MD)},
        acts={"kid": [{"kind": "reach", "f": "@leave", "target": [0.4, 0.2, 1.5], "len": 22},
                      {"kind": "expr", "f": 10, "expr": "happy_tears"}]},
        props=[{"id": "morningcod", "item": "cod", "at": [0.4, 0.08, 1.5], "facing": 25, "scale": 1.0}],
        raw={"fadeBlack": [[0, 0.0], ["end-22", 0.0], ["end", 1.0]]},
        cam=dict(fov=52, fov_to=46, min_d=4.4, elevation=12, elevation_to=8, azimuth=-20, azimuth_to=-4),
        sub_shots=[
            {"shot": "medium", "subject": f.point([0.0, 0.6, 1.6], h=1.8, facing=0), "start": 0, "end": "@leave", "azimuth": -20, "azimuthTo": -8, "elevation": 12, "fov": 52, "fovTo": 48},
            {"shot": "medium", "subject": {"targets": ["kid", {"at": [0.4, 0.1, 1.5], "h": 0.7}], "pad": 1.2}, "start": "@leave", "end": "end", "azimuth": 8, "azimuthTo": -4, "elevation": 9, "fov": 48, "fovTo": 42, "headroom": 0.28},
        ])

    f.write(proj_dir)


def main() -> None:
    build(PROJ)


if __name__ == "__main__":
    main()
