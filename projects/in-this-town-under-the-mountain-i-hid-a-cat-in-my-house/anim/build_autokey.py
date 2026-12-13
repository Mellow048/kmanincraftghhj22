#!/usr/bin/env python3
"""36-shot tight reworked choreography for `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`.

Eliminates every legacy flaw:
  * Real multi-level underground cavern village (`cave`: waterfall, lavafall, ores, cliff homes);
  * Real house interior (`house-int`: bedroom w/ bed & chest, kitchen w/ stove, table, plates & cod);
  * Elder Hiss wears 3D white wizard beard + brows (`beard: True`) & visibly holds/pokes/drops `stick`;
  * `sub_shots` on all long dialogue & action beats (`<= 3.8s` per framing, zero ventriloquism, zero clips).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402

CAST = {
    "kid": {"mob": "creeper", "baby": True, "h": 0.9},
    "mum": {"mob": "creeper", "h": 1.9, "scale": 1.06},
    "elder": {"mob": "creeper", "h": 2.2, "scale": 1.18, "beard": True},
    "adult1": {"mob": "creeper", "h": 1.9},
    "adult2": {"mob": "creeper", "h": 1.9},
    "bigcrp": {"mob": "creeper", "h": 2.1, "scale": 1.12},
    "brother": {"mob": "creeper", "h": 2.0},
    "playerkid": {"mob": "player", "skin": "wide/itt_red", "h": 2.3, "scale": 1.3},
    "pastplayer": {"mob": "player", "skin": "wide/itt_red", "h": 1.9},
    "cat": {"mob": "cat", "variant": "entity/cat/red", "h": 0.62},
    "flashcat": {"mob": "cat", "variant": "entity/cat/red", "h": 0.62},
}

C, H, M, F, MD = "cave", "house-int", "mouth", "cave-flashback", "mouth-day"
RAIN = {"storm": {"keys": [[0, 0.55], ["end", 0.42]]}}


def build(proj_dir: Path) -> None:
    f = Film(proj_dir.name, CAST, default_set=C, sets=[C, H, M, F, MD])

    # ================= ACT I: UNDERGROUND CREEPER TOWN + RESCUE =================
    # 01 HOOK: Sweep across stepped cavern waterfall/lavafall/cliff village while creeper kid walks w/ gunpowder
    f.place("kid", [-5.5, 0.0, 2.2], facing=-85, look=[0.0, 0.8, 2.2], set_name=C)
    f.place("mum", [-2.2, 0.0, 1.5], facing=-35, look="kid", set_name=C)
    f.place("elder", [2.6, 0.0, 1.8], facing=50, look="kid", set_name=C)
    f.place("adult1", [-4.2, 0.0, -0.2], facing=-20, look="kid", set_name=C)
    f.place("adult2", [4.2, 0.0, -0.2], facing=25, look="kid", set_name=C)
    f.shot("01", set_name=C, scene=True, subject=f.point([0.0, 1.4, 1.0], h=3.6), shot="wide",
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
        props=[{"id": "powder", "item": "gunpowder", "heldBy": "kid"}],
        cam=dict(fov=64, fov_to=58, elevation=11, elevation_to=8, azimuth=-14, azimuth_to=6),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 02 Carrying gunpowder across underground village past waterfall/homes
    f.shot("02", set_name=C, subject="kid", shot="three_quarter",
        card="Tracking kid carrying gunpowder across stone cavern square past neighbor creepers",
        figs={
            "kid": f.walk("kid", [5.2, 0.0, 2.2], frames=58, look="adult2"),
            "adult2": {"at": "prev", "facing": 35, "look": "kid"},
        },
        acts={"kid": [{"kind": "bounce", "f": 10, "n": 2, "every": 16, "hop": 0.10}],
              "mum": [{"kind": "nod", "f": 6, "len": 20}],
              "elder": [{"kind": "nod", "f": 14, "len": 20}],
              "adult1": [{"kind": "nod", "f": 18, "len": 20}],
              "adult2": [{"kind": "nod", "f": 24, "len": 18}]},
        props=[{"id": "powder", "item": "gunpowder", "heldBy": "kid"}],
        cam=dict(fov=52, fov_to=47, elevation=10, elevation_to=6, azimuth=-26, azimuth_to=-6))

    # 03 Faint meow echoes from east cave entrance arch
    f.shot("03", set_name=C, subject="kid", shot="medium",
        card="Kid freezes looking east toward dark tunnel arch at faint meow sound",
        figs={"kid": f.walk("kid", [9.2, 0.0, 2.3], frames=32, look=[16.0, 0.8, 2.0])},
        acts={"kid": [{"kind": "headShake", "f": "@meow", "len": 18},
                      {"kind": "badge", "f": "@meow", "badge": "?", "len": 30},
                      {"kind": "expr", "f": "@meow", "expr": "worried"}],
              "mum": [{"kind": "nod", "f": 6, "len": 18}],
              "elder": [{"kind": "nod", "f": 10, "len": 18}],
              "adult1": [{"kind": "nod", "f": 14, "len": 18}],
              "adult2": [{"kind": "nod", "f": 18, "len": 18}]},
        props=[{"id": "powder", "item": "gunpowder", "heldBy": "kid"}],
        cam=dict(fov=46, fov_to=41, elevation=8, elevation_to=5, azimuth=-34, azimuth_to=-18))

    # 04 Out on wet cave ledge, soaking orange kitten shivering in pouring rain
    f.place("cat", [-2.6, 0.0, 2.3], facing=-25, look="cam", set_name=M)
    f.shot("04", set_name=M, scene=True, subject="cat", shot="closeup",
        card="Rainstorm cave mouth: soaking orange cat sitting and shivering on wet stone",
        figs={"cat": {"at": [-2.6, 0.0, 2.3], "facing": -25, "look": "cam"}},
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@shivered", "len": 46}]},
        raw=dict(RAIN),
        cam=dict(fov=42, fov_to=37, min_d=2.8, elevation=10, elevation_to=6, azimuth=-16, azimuth_to=4),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.14}], "open": False})

    # 05 Creepers terrified of cats: kid's whole body shaking in fear
    f.place("kid", [1.2, 0.0, 2.3], facing=75, look="cat", set_name=M, cut=True)
    f.shot("05", set_name=M, cut=True, subject="kid", shot="two_shot",
        card="Two-shot reaction: creeper kid backed slightly and trembling hard facing small cat",
        figs={
            "kid": {"at": [1.2, 0.0, 2.3], "facing": 75, "look": "cat"},
            "cat": {"at": "prev", "facing": -35, "look": "kid"},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 56},
                      {"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw=dict(RAIN),
        cam=dict(fov=48, fov_to=43, elevation=10, elevation_to=6, azimuth=22, azimuth_to=8))

    # 06 Quick trip INDOORS (house-int!) to grab big empty chest from beside bed
    f.place("kid", [-1.4, 0.0, -2.0], facing=95, look=[-3.0, 0.5, -2.1], set_name=H)
    f.shot("06", set_name=H, scene=True, subject=f.point([-2.3, 0.6, -2.1], h=1.8), shot="medium",
        card="Inside cozy house bedroom: kid reaches for big empty chest next to oak/red bed",
        figs={"kid": f.walk("kid", [-1.8, 0.0, -2.1], frames=28, look=[-3.0, 0.5, -2.1], set_name=H)},
        acts={"kid": [{"kind": "reach", "f": "@grabbed", "target": [-3.0, 0.5, -2.1], "len": 24},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "bigbox", "chest": True, "at": [-3.0, 0.0, -2.1], "facing": 25, "scale": 1.15, "open": 0.0}],
        cam=dict(fov=52, fov_to=46, min_d=4.2, elevation=16, elevation_to=12, azimuth=-14, azimuth_to=4))

    # 07 Back outside at cave mouth: slid chest open on stone ledge, orange cat walks inside
    f.place("cat", [-2.6, 0.0, 2.3], facing=-75, look=[-0.8, 0.4, 2.3], set_name=M, cut=True)
    f.place("kid", [1.6, 0.0, 2.3], facing=78, look="cat", set_name=M, cut=True)
    f.shot("07", set_name=M, scene=True, subject=f.point([-1.4, 0.5, 2.3], h=1.6), shot="three_quarter",
        card="Chest open on wet stone ledge: cat walks straight inside and sits cleanly",
        figs={
            "cat": f.walk("cat", [-0.8, 0.0, 2.3], frames=34, look="kid", set_name=M),
            "kid": {"at": [1.6, 0.0, 2.3], "facing": 78, "look": "cat"},
        },
        acts={"cat": [{"kind": "sit", "f": "@inside"}],
              "kid": [{"kind": "reach", "f": 0, "target": [-0.8, 0.4, 2.3], "len": 18}]},
        props=[{"id": "bigbox", "chest": True, "at": [-0.8, 0.0, 2.3], "facing": -20, "scale": 1.45, "open": 0.9}],
        raw=dict(RAIN),
        cam=dict(fov=46, fov_to=41, elevation=22, elevation_to=17, azimuth=-20, azimuth_to=-4))

    # 08 Nudged chest lid shut and lifted heavy box toward town
    f.shot("08", set_name=M, subject="kid", shot="medium",
        card="Chest lid snaps shut onto cat, then kid carries box left toward cave gate",
        figs={
            "kid": f.walk("kid", [0.2, 0.0, 2.3], frames=50, look=[-1.5, 0.9, 2.2]),
            "cat": {"at": [-0.8, 0.0, 2.3], "facing": -20, "hidden": True},
        },
        acts={"kid": [{"kind": "tap", "f": "@shut", "target": [-0.8, 0.5, 2.3], "len": 16},
                      {"kind": "lift", "f": "@lifted", "len": 22}]},
        props=[{"id": "bigbox", "chest": True, "at": [-0.8, 0.0, 2.3], "facing": -20, "scale": 1.45,
                "open": [[0, 0.9], [22, 0.0]]}],
        raw={**RAIN, "tags": ["ignore:cat@0-end"]},
        cam=dict(fov=48, fov_to=43, elevation=14, elevation_to=9, azimuth=-16, azimuth_to=4))

    # ================= ACT II: ELDER HISS & WHITE BEARD DIALOGUE =================
    # 09 Right in east cavern square near waterfall, Elder Hiss turns around showing 3D white wizard beard
    f.place("kid", [1.4, 0.0, 2.4], facing=-85, look="elder", set_name=C, cut=True)
    f.place("elder", [4.6, 0.0, 2.4], facing=85, look="kid", set_name=C, cut=True)
    f.shot("09", set_name=C, scene=True, subject="elder", shot="medium",
        card="Bearded Elder Hiss turns directly toward kid holding closed chest in cave square",
        figs={
            "elder": {"at": [4.6, 0.0, 2.4], "facing": 85, "look": "kid"},
            "kid": {"at": [1.4, 0.0, 2.4], "facing": -85, "look": "elder"},
        },
        acts={"elder": [{"kind": "doubleTake", "f": "@turned", "len": 24},
                        {"kind": "expr", "f": "@turned", "expr": "angry"}],
              "kid": [{"kind": "twitch", "f": 8, "len": 30},
                      {"kind": "expr", "f": 8, "expr": "worried"}]},
        props=[{"id": "bigbox", "chest": True, "at": [2.9, 0.0, 2.4], "facing": -20, "scale": 0.95, "open": 0.0}],
        cam=dict(fov=48, fov_to=43, elevation=9, elevation_to=6, azimuth=-20, azimuth_to=-6))

    # 10 Elder asks what is inside (mouth moves on speak="elder", full bearded face + box framed!)
    f.shot("10", set_name=C, subject="two:elder,kid", shot="two_shot", speak="elder",
        card="Elder Hiss speaks suspiciously squinting down at the closed chest",
        figs={
            "elder": {"at": [4.6, 0.0, 2.4], "facing": 85, "look": [2.9, 0.4, 2.4]},
            "kid": {"at": "prev", "look": "elder"},
        },
        acts={"elder": [{"kind": "talk", "f": 0, "len": "end"},
                        {"kind": "nod", "f": "@squinting", "len": 20},
                        {"kind": "expr", "f": 0, "expr": "angry"}]},
        props=[{"id": "bigbox", "chest": True, "at": [2.9, 0.0, 2.4], "facing": -20, "scale": 0.95, "open": 0.0}],
        cam=dict(fov=52, fov_to=47, min_d=4.6, elevation=7, elevation_to=4, azimuth=-14, azimuth_to=4))

    # 11 Kid lies "Just heavy gunpowder!" while chest wobbles w/ meow
    f.shot("11", set_name=C, subject="kid", shot="over_shoulder", speak="kid",
        card="Kid bluffs while a faint meow leaks out of the box",
        figs={
            "kid": {"at": [1.4, 0.0, 2.4], "facing": -80, "look": "elder"},
            "elder": {"at": "prev", "look": "kid"},
        },
        acts={"kid": [{"kind": "talk", "f": 0, "len": "@while"},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "badge", "f": "@soft", "badge": "?", "len": 26}]},
        props=[{"id": "bigbox", "chest": True, "at": [2.9, 0.0, 2.4], "facing": -20, "scale": 0.95, "open": 0.0}],
        cam=dict(fov=44, fov_to=39, elevation=7, elevation_to=4, azimuth=18, azimuth_to=4))

    # 12 Rapid back-and-forth exchange (>3.8s -> clean sub_shots!) -> cut cleanly front-centered on both speakers
    f.shot("12", set_name=C, cut=True, subject=f.point([6.7, 0.9, 2.3], h=2.0), shot="two_shot", speak=["elder", "kid"],
        card="Two sub-shots: Elder accuses on 'Gunpowder', Kid whispers back on 'That'",
        figs={
            "elder": f.walk("elder", [8.0, 0.0, 2.2], frames=20, look="kid"),
            "kid": f.walk("kid", [5.4, 0.0, 2.4], frames=20, look="elder"),
        },
        acts={"elder": [{"kind": "talk", "f": 0, "len": "@That"}, {"kind": "expr", "f": 0, "expr": "angry"}],
              "kid": [{"kind": "talk", "f": "@That", "len": "end"}, {"kind": "expr", "f": "@That", "expr": "worried"}]},
        props=[{"id": "bigbox", "chest": True, "at": [6.7, 0.0, 2.3], "facing": -20, "scale": 0.95, "open": 0.0}],
        sub_shots=[
            {"shot": "two_shot", "move": "push", "subject": {"at": [6.7, 0.9, 2.3], "facing": 0, "h": 2.0, "min_d": 5.8}, "start": 0, "end": "@That", "azimuth": -6, "azimuthTo": 2, "fov": 56, "fovTo": 52},
            {"shot": "three_quarter", "move": "hold", "subject": {"at": [6.7, 0.9, 2.3], "facing": 0, "h": 2.0, "min_d": 5.8}, "start": "@That", "end": "end", "azimuth": 2, "azimuthTo": 10, "fov": 54, "fovTo": 50},
        ],
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 13 Elder Hiss glares hard then walks cleanly east along open z=0.5 terrace toward right home
    f.shot("13", set_name=C, cut=True, subject="elder", shot="three_quarter",
        card="Elder glares then turns and walks off toward his cave house; kid exhales",
        figs={
            "elder": f.walk("elder", [13.5, 0.0, 0.5], frames=48, look=[10.0, 0.8, -1.5]),
            "kid": {"at": "prev", "look": "elder"},
        },
        acts={"elder": [{"kind": "headShake", "f": 0, "len": 14}],
              "kid": [{"kind": "sigh", "f": "@walked", "len": 24},
                      {"kind": "expr", "f": "@walked", "expr": "happy"}]},
        props=[{"id": "bigbox", "chest": True, "at": [6.4, 0.0, 2.4], "facing": -35, "scale": 1.35, "open": 0.0}],
        cam=dict(fov=54, fov_to=49, min_d=5.2, elevation=10, elevation_to=7, azimuth=-14, azimuth_to=4))

    # ================= ACT III: INSIDE BEDROOM & KITCHEN TABLE =================
    # 14 Rushed inside house bedroom and slid chest quietly beside oak/red bed
    f.place("kid", [-1.6, 0.0, -0.6], facing=120, look=[-3.0, 0.5, -2.1], set_name=H, cut=True)
    f.shot("14", set_name=H, scene=True, subject=f.point([-2.8, 0.6, -2.2], h=1.8), shot="medium",
        card="Inside house bedroom: kid slides closed chest right beside red/white bed",
        figs={"kid": f.walk("kid", [-1.9, 0.0, -1.5], frames=32, look=[-3.0, 0.4, -2.1], set_name=H)},
        acts={"kid": [{"kind": "reach", "f": "@slid", "target": [-3.0, 0.4, -2.1], "len": 22},
                      {"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "bigbox", "chest": True, "at": [-3.0, 0.0, -2.1], "facing": 25, "scale": 1.15, "open": 0.0}],
        cam=dict(fov=52, fov_to=46, min_d=4.2, elevation=16, elevation_to=12, azimuth=16, azimuth_to=28),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 15 Popped lid open, cat leaps up out beside pillow & curls cleanly in full view
    f.place("cat", [-3.0, 0.0, -2.1], facing=-35, look="kid", set_name=H)
    f.shot("15", set_name=H, subject=f.point([-2.3, 0.6, -1.8], h=1.6), shot="three_quarter",
        card="High 3/4 view into open chest: lid flies up, orange cat leaps onto bedroom floor by bed",
        figs={
            "cat": f.walk("cat", [-1.4, 0.0, -1.3], frames=24, look="kid", set_name=H),
            "kid": {"at": "prev", "look": "cat"},
        },
        acts={"cat": [{"kind": "bounce", "f": "@leaped", "n": 1, "every": 1, "hop": 0.42},
                      {"kind": "sit", "f": "@beside"}],
              "kid": [{"kind": "expr", "f": "@leaped", "expr": "happy_tears"}]},
        props=[{"id": "bigbox", "chest": True, "at": [-3.0, 0.0, -2.1], "facing": 25, "scale": 1.15,
                "open": [[0, 0.0], [10, 0.9]]}],
        cam=dict(fov=50, fov_to=44, min_d=4.0, elevation=22, elevation_to=17, azimuth=18, azimuth_to=30))

    # 16 Next morning INSIDE KITCHEN: Mum & Kid at oak table w/ iron plates & real raw cod on plates!
    f.place("mum", [3.4, 0.0, -0.5], facing=135, look=[2.0, 1.0, -1.5], set_name=H, cut=True)
    f.place("kid", [0.6, 0.0, -0.4], facing=-130, look=[2.0, 1.0, -1.5], set_name=H, cut=True)
    f.shot("16", set_name=H, scene=True, subject=f.point([2.0, 1.0, -1.3], h=1.5), shot="medium",
        card="Real kitchen table scene: Mum counting raw cod on iron plates in front of lit stove",
        figs={
            "mum": {"at": [3.4, 0.0, -0.5], "facing": 135, "look": [2.0, 1.0, -1.5]},
            "kid": {"at": [0.6, 0.0, -0.4], "facing": -130, "look": [2.0, 1.0, -1.5]},
        },
        acts={"mum": [{"kind": "reach", "f": "@counted", "target": [2.5, 1.06, -1.5], "len": 26},
                      {"kind": "nod", "f": 4, "len": 22}],
              "kid": [{"kind": "nod", "f": 18, "len": 18}]},
        props=[
            {"id": "plate-l", "block": "heavy_weighted_pressure_plate[power=0]", "at": [1.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "plate-r", "block": "heavy_weighted_pressure_plate[power=0]", "at": [2.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "cod-l", "item": "cod", "at": [1.5, 1.08, -1.5], "facing": 0, "scale": 0.85},
            {"id": "cod-r", "item": "cod", "at": [2.5, 1.08, -1.5], "facing": 20, "scale": 0.85},
        ],
        cam=dict(fov=42, fov_to=37, min_d=3.6, elevation=24, elevation_to=20, azimuth=-14, azimuth_to=6))

    # 17 One fish vanishes off the table behind them as sneaky orange cat grabs it!
    f.place("cat", [2.6, 0.0, -0.5], facing=160, look=[2.0, 1.0, -1.5], set_name=H, cut=True)
    f.shot("17", set_name=H, cut=True, subject=f.point([2.2, 0.9, -1.1], h=1.4), shot="three_quarter",
        card="Kitchen theft: cat sneaks beside table, cod vanishes off plate in front of stunned Mum",
        figs={
            "cat": f.walk("cat", [3.1, 0.0, 0.5], frames=34, look=[1.5, 1.0, -1.5]),
            "mum": {"at": "prev", "look": "kid"},
            "kid": {"at": "prev", "look": "cat"},
        },
        acts={"mum": [{"kind": "doubleTake", "f": "@vanished", "len": 20},
                      {"kind": "badge", "f": "@vanished", "badge": "!", "len": 24}],
              "kid": [{"kind": "expr", "f": "@vanished", "expr": "shock"}]},
        props=[
            {"id": "plate-l", "block": "heavy_weighted_pressure_plate[power=0]", "at": [1.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "plate-r", "block": "heavy_weighted_pressure_plate[power=0]", "at": [2.5, 1.0, -1.5], "facing": 0, "scale": 0.72},
            {"id": "cod-l", "item": "cod", "at": [1.5, 1.08, -1.5], "facing": 0, "scale": 0.85},
        ],
        raw={"items": [{"item": "cod", "f": 4, "from": [2.5, 1.08, -1.5], "land": [2.6, 0.45, -0.4]}]},
        cam=dict(fov=42, fov_to=37, min_d=3.6, elevation=22, elevation_to=17, azimuth=10, azimuth_to=-8))

    # 18 That night: Mum baits wooden trap chest with cod beside kitchen pantry barrel
    f.place("mum", [2.6, 0.0, 0.8], facing=-90, look=[4.0, 0.3, 0.8], set_name=H, cut=True)
    f.place("kid", [-0.6, 0.0, 0.6], facing=-75, look=[4.0, 0.3, 0.8], set_name=H, cut=True)
    f.shot("18", set_name=H, scene=True, subject=f.point([2.8, 0.6, 0.8], h=1.8), shot="medium",
        card="Kitchen trap: Mum sets open baited trap chest w/ raw cod beside pantry barrel",
        figs={
            "mum": {"at": [2.6, 0.0, 0.8], "facing": -90, "look": [4.0, 0.3, 0.8]},
            "kid": {"at": [-0.6, 0.0, 0.6], "facing": -75, "look": [4.0, 0.3, 0.8]},
        },
        acts={"mum": [{"kind": "reach", "f": "@baited", "target": [4.0, 0.3, 0.8], "len": 24}],
              "kid": [{"kind": "expr", "f": "@baited", "expr": "worried"}]},
        props=[
            {"id": "trapbox", "chest": True, "at": [4.0, 0.0, 0.8], "facing": 18, "scale": 1.1, "open": 0.65},
            {"id": "baitcod", "item": "cod", "at": [3.8, 0.08, 1.3], "facing": 0, "scale": 0.8},
        ],
        cam=dict(fov=48, fov_to=42, min_d=4.8, elevation=16, elevation_to=12, azimuth=-12, azimuth_to=8),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 19 Loud crash! Trap slams/shakes and orange cat bursts out past doorway!
    f.place("cat", [3.6, 0.0, 1.1], facing=60, look="doorway", set_name=H, cut=True)
    f.shot("19", set_name=H, cut=True, subject="cat", shot="three_quarter",
        card="Trap snaps & bursts open: cat bolts fast out open house doorway",
        figs={
            "cat": f.walk("cat", [-0.5, 0.0, 3.8], frames=34, gait="run", look=[-0.5, 0.4, 5.0]),
            "kid": {"at": "prev", "look": "cat"},
            "mum": {"at": "prev", "look": "cat"},
        },
        acts={"cat": [{"kind": "bounce", "f": 4, "n": 2, "every": 10, "hop": 0.35}],
              "mum": [{"kind": "panicJump", "f": 0, "len": 24}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"}]},
        props=[{"id": "trapbox", "chest": True, "at": [4.0, 0.0, 0.8], "facing": 18, "scale": 1.3,
                "open": [[0, 0.65], [6, 0.0], [14, 0.9]]}],
        raw={"shake": [[2, 0.14, 16]]},
        cam=dict(fov=54, fov_to=48, elevation=14, elevation_to=10, azimuth=-18, azimuth_to=12))

    # ================= ACT IV: VILLAGE PANIC & ELDER HISS'S STICK =================
    # 20 Chased through cave tunnels straight into underground creeper town square
    f.place("cat", [-8.5, 0.0, 2.5], facing=-90, look=[2.0, 0.4, 2.5], set_name=C, cut=True)
    f.place("kid", [-10.5, 0.0, 2.6], facing=-90, look="cat", set_name=C, cut=True)
    f.place("adult1", [-2.4, 0.0, 1.2], facing=60, look="cat", set_name=C, cut=True)
    f.place("adult2", [1.6, 0.0, 1.2], facing=75, look="cat", set_name=C, cut=True)
    f.place("bigcrp", [3.0, 0.0, 1.4], facing=80, look="cat", set_name=C, cut=True)
    f.shot("20", set_name=C, scene=True, subject="cat", shot="wide",
        card="Cave village chase: orange cat darts across cavern square w/ kid sprinting behind",
        figs={
            "cat": f.walk("cat", [0.8, 0.0, 2.5], frames=48, gait="run", set_name=C),
            "kid": f.walk("kid", [-3.5, 0.0, 2.6], frames=50, gait="run", look="cat", set_name=C),
            "adult1": {"at": [-2.4, 0.0, 1.2], "facing": 60, "look": "cat"},
            "adult2": {"at": [1.6, 0.0, 1.2], "facing": 75, "look": "cat"},
            "bigcrp": {"at": [3.0, 0.0, 1.4], "facing": 80, "look": "cat"},
        },
        acts={"adult1": [{"kind": "doubleTake", "f": "@square", "len": 18}],
              "adult2": [{"kind": "badge", "f": "@square", "badge": "!", "len": 26}]},
        cam=dict(fov=56, fov_to=50, elevation=12, elevation_to=8, azimuth=-22, azimuth_to=8))

    # 21 Whole village panics & bolts toward cliff cottage doors/windows!
    f.shot("21", set_name=C, subject=f.point([0.2, 0.9, 1.6], h=3.2), shot="wide",
        card="Every villager panics & flees back toward left/right cliff homes away from cat",
        figs={
            "cat": {"at": [0.8, 0.0, 2.5], "facing": -10, "look": "kid"},
            "kid": {"at": "prev", "look": "cat"},
            "adult1": f.walk("adult1", [-1.6, 0.0, -0.4], frames=54, start=14, gait="run"),
            "adult2": f.walk("adult2", [1.8, 0.0, -0.4], frames=54, start=14, gait="run"),
            "bigcrp": f.walk("bigcrp", [2.6, 0.0, -0.4], frames=54, start=14, gait="run"),
        },
        acts={"cat": [{"kind": "sit", "f": 4}],
              "adult1": [{"kind": "panicJump", "f": 0, "len": 16}],
              "bigcrp": [{"kind": "badge", "f": 0, "badge": "!", "len": 24}]},
        cam=dict(fov=64, fov_to=58, min_d=8.2, elevation=14, elevation_to=10, azimuth=0, azimuth_to=4))

    # 22 Elder Hiss (beard=True) steps forward visibly holding wooden stick!
    f.place("elder", [5.2, 0.0, 2.4], facing=90, look="cat", set_name=C, cut=True)
    f.shot("22", set_name=C, subject="elder", shot="three_quarter",
        card="Bearded Elder Hiss approaches holding stick clearly out in front toward calm cat",
        figs={
            "elder": f.walk("elder", [3.0, 0.0, 2.5], frames=44, look="cat"),
            "cat": {"at": [0.8, 0.0, 2.5], "facing": -85, "look": "elder"},
            "kid": {"at": "prev", "look": "elder"},
        },
        acts={"elder": [{"kind": "expr", "f": 0, "expr": "angry"}],
              "cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "twitch", "f": 4, "len": 26}],
              "adult1": [{"kind": "nod", "f": 8, "len": 20}],
              "adult2": [{"kind": "nod", "f": 14, "len": 20}],
              "bigcrp": [{"kind": "twitch", "f": 10, "len": 20}]},
        props=[{"id": "pokestick", "item": "stick", "heldBy": "elder"}],
        cam=dict(fov=46, fov_to=40, elevation=9, elevation_to=6, azimuth=-26, azimuth_to=-8))

    # 23 Elder pokes stick forward toward cat, cat cries one loud meow!
    f.shot("23", set_name=C, subject=f.point([1.5, 0.7, 2.5], h=2.0), shot="two_shot",
        card="Action two-shot: Elder lunges stick forward at cat; cat sits up & fires loud MEOW",
        figs={
            "elder": f.walk("elder", [2.2, 0.0, 2.5], frames=22, look="cat"),
            "cat": {"at": [0.8, 0.0, 2.5], "facing": -85, "look": "elder"},
            "kid": {"at": "prev", "look": "elder"},
        },
        acts={"elder": [{"kind": "nod", "f": "@poked", "len": 18},
                        {"kind": "doubleTake", "f": "@meow", "len": 16},
                        {"kind": "expr", "f": "@meow", "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0},
                      {"kind": "bounce", "f": "@meow", "n": 1, "every": 1, "hop": 0.28},
                      {"kind": "badge", "f": "@meow", "badge": "!", "len": 26}],
              "kid": [{"kind": "twitch", "f": 4, "len": 24}],
              "adult1": [{"kind": "doubleTake", "f": "@meow", "len": 16}],
              "adult2": [{"kind": "doubleTake", "f": "@meow", "len": 16}],
              "bigcrp": [{"kind": "twitch", "f": "@meow", "len": 18}]},
        props=[{"id": "pokestick", "item": "stick", "heldBy": "elder"}],
        sub_shots=[
            {"shot": "two_shot", "move": "push", "subject": {"at": [1.5, 0.7, 2.5], "facing": 0, "h": 2.0, "min_d": 4.8}, "start": 0, "end": "@meow", "azimuth": 8, "azimuthTo": 0, "fov": 54, "fovTo": 50},
            {"shot": "three_quarter", "move": "hold", "subject": {"at": [1.5, 0.7, 2.5], "facing": 0, "h": 2.0, "min_d": 4.8}, "start": "@meow", "end": "end", "azimuth": 0, "azimuthTo": -10, "fov": 52, "fovTo": 48},
        ],
        raw={"tags": ["ignore:kid@0-end", "ignore:adult1@0-end", "ignore:adult2@0-end", "ignore:bigcrp@0-end"]},
        compose={"see": [{"id": "cat", "f": [4, "end"]}, {"id": "elder", "f": [4, "end"]}], "open": False})

    # 24 Elder drops stick onto stone floor and sprints back toward waterfall ledge!
    f.shot("24", set_name=C, cut=True, subject="elder", shot="wide",
        card="Stick hits stone floor as bearded Elder Hiss bolts east toward waterfall home",
        figs={
            "elder": f.walk("elder", [12.8, 0.0, 0.5], frames=42, gait="run", look=[10.0, 0.8, -1.5]),
            "cat": f.walk("cat", [6.6, 0.0, 2.5], frames=24, look="kid"),
            "kid": f.walk("kid", [5.0, 0.0, 2.5], frames=24, look="cat"),
        },
        acts={"elder": [{"kind": "panicJump", "f": 0, "len": 14}, {"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "nod", "f": 10, "len": 20}],
              "adult1": [{"kind": "nod", "f": 8, "len": 20}],
              "adult2": [{"kind": "nod", "f": 14, "len": 20}],
              "bigcrp": [{"kind": "nod", "f": 18, "len": 20}]},
        props=[{"id": "pokestick", "item": "stick", "at": [1.8, 0.06, 2.5], "facing": 35}],
        cam=dict(fov=56, fov_to=50, min_d=5.2, elevation=12, elevation_to=8, azimuth=-10, azimuth_to=8),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # ================= ACT V: TRUST + FIRST FALL LORE =================
    # 25 Kid steps bravely closer near waterfall ledge & slides raw cod toward cat
    f.shot("25", set_name=C, subject="kid", shot="two_shot",
        card="Trembling kid steps slowly forward and pushes raw cod along cavern stone",
        figs={
            "kid": f.walk("kid", [5.8, 0.0, 2.5], frames=34, look="cat"),
            "cat": {"at": [6.8, 0.0, 2.5], "facing": 90, "look": "kid"},
        },
        acts={"kid": [{"kind": "twitch", "f": 0, "len": 28},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "reach", "f": "@slid", "target": [6.4, 0.1, 2.5], "len": 22}],
              "cat": [{"kind": "sit", "f": 0}],
              "elder": [{"kind": "nod", "f": 8, "len": 20}],
              "adult1": [{"kind": "nod", "f": 12, "len": 20}],
              "adult2": [{"kind": "nod", "f": 16, "len": 20}],
              "bigcrp": [{"kind": "nod", "f": 20, "len": 20}]},
        props=[{"id": "pokestick", "item": "stick", "at": [1.8, 0.06, 2.5], "facing": 35},
               {"id": "giftcod", "item": "cod", "at": [6.4, 0.08, 2.5], "facing": 20, "scale": 0.85}],
        cam=dict(fov=46, fov_to=40, elevation=10, elevation_to=6, azimuth=-22, azimuth_to=-6))

    # 26 She eats fish & curls warm beside kid's feet (heart badge!)
    f.shot("26", set_name=C, subject=f.point([5.85, 0.55, 2.3], h=1.5), shot="two_shot",
        card="Cat steps to kid, rubs gently & sits curled beside him w/ heart glow",
        figs={
            "cat": f.walk("cat", [6.2, 0.0, 2.6], frames=24, look="kid"),
            "kid": f.walk("kid", [5.4, 0.0, 2.0], frames=24, look="cat"),
        },
        acts={"cat": [{"kind": "sit", "f": "@curled"},
                      {"kind": "badge", "f": "@curled", "badge": "heart", "len": 40}],
              "kid": [{"kind": "expr", "f": "@curled", "expr": "happy_tears"}],
              "elder": [{"kind": "nod", "f": 8, "len": 20}],
              "adult1": [{"kind": "nod", "f": 12, "len": 20}],
              "adult2": [{"kind": "nod", "f": 16, "len": 20}],
              "bigcrp": [{"kind": "nod", "f": 20, "len": 20}]},
        props=[{"id": "giftcod", "item": "cod", "at": [6.4, 0.08, 2.5], "facing": 20, "scale": 0.7}],
        raw={"tags": ["ignore:elder@0-end", "ignore:adult1@0-end", "ignore:adult2@0-end", "ignore:bigcrp@0-end"]},
        cam=dict(fov=48, fov_to=44, min_d=3.8, elevation=10, elevation_to=6, azimuth=8, azimuth_to=-4),
        compose={"see": [{"id": "cat", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 27 Neighbors peek out while Elder rings tower alarm bell (open z=0.4 lane!)
    f.shot("27", set_name=C, cut=True, subject=f.point([0.5, 2.2, -3.0], h=3.8), shot="low_angle",
        card="Neighbors peek out from cave homes while Elder Hiss rings village alarm bell",
        figs={
            "elder": f.walk("elder", [0.8, 0.0, 0.4], frames=32, look=[0.0, 6.0, -8.0]),
            "adult1": f.walk("adult1", [-10.0, 0.0, 0.4], frames=32, look="elder"),
            "adult2": f.walk("adult2", [8.5, 0.0, 0.4], frames=32, look="elder"),
            "kid": {"at": "prev", "look": "elder"},
            "cat": {"at": "prev", "look": "elder"},
        },
        acts={"elder": [{"kind": "reach", "f": "@bell", "target": [0.5, 1.8, -3.5], "len": 24}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw={"bells": [{"at": [0, 9, -8], "rings": [10, 21, 32]}]},
        cam=dict(fov=62, fov_to=56, min_d=6.2, elevation=6, elevation_to=4, azimuth=-18, azimuth_to=6),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 28 Flashback (cave-flashback): armored towering player standing right inside cave arch w/ cat
    f.place("pastplayer", [-0.8, 0.0, -0.4], facing=0, look="elder", set_name=F)
    f.place("flashcat", [-1.6, 0.0, 0.0], facing=-20, look="elder", set_name=F)
    f.place("elder", [1.4, 0.0, 0.6], facing=140, look="pastplayer", set_name=F)
    f.place("brother", [2.2, 0.0, -0.2], facing=135, look="pastplayer", set_name=F)
    f.shot("28", set_name=F, scene=True, subject="pastplayer", shot="wide",
        card="Flashback memory at arch: player w/ cat while young creepers freeze in terror",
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
        cam=dict(fov=54, fov_to=48, elevation=10, elevation_to=6, azimuth=-24, azimuth_to=-6))

    # 29 Brother bolts deep into dark tunnel and disappears (sad music moment!)
    f.shot("29", set_name=F, subject=f.point([0.4, 0.9, -1.2], h=2.2), shot="three_quarter",
        card="Elder Hiss's brother sprints into dark cave tunnel & vanishes; Elder reaches helplessly",
        figs={
            "brother": f.walk("brother", [0.0, 0.0, -4.6], frames=42, gait="run"),
            "elder": {"at": "prev", "facing": 154, "look": [0.0, 1.0, -4.6]},
            "pastplayer": {"at": "prev"},
            "flashcat": {"at": "prev"},
        },
        acts={"elder": [{"kind": "reach", "f": "@tunnel", "target": [0.0, 1.0, -4.5], "len": 28},
                        {"kind": "expr", "f": 6, "expr": "sad"}],
              "brother": [{"kind": "poof", "f": "end-8"}],
              "flashcat": [{"kind": "sit", "f": 0}]},
        cam=dict(fov=52, fov_to=46, elevation=10, elevation_to=7, azimuth=-14, azimuth_to=4))

    # ================= ACT VI: THE GIANT PLAYER AT THE GATE =================
    # 30 Dusk mountain gate: heavy footsteps shake stone ledge, camera looks up toward mountain arch
    f.place("kid", [-2.4, 0.0, 2.6], facing=-125, look=[0.0, 5.5, -2.5], set_name=M, cut=True)
    f.place("cat", [-1.6, 0.0, 2.4], facing=-120, look=[0.0, 5.5, -2.5], set_name=M, cut=True)
    f.place("playerkid", [0.0, 7.0, -3.5], facing=0, look="kid", set_name=M, cut=True)
    f.shot("30", set_name=M, scene=True, subject=f.point([0.0, 4.6, -2.0], h=4.4), shot="wide",
        card="Heavy footsteps shake dusk mountain gate as kid looks up toward rocky ridge",
        figs={
            "kid": {"at": [-2.4, 0.0, 2.6], "facing": -125, "look": [0.0, 5.5, -2.5]},
            "cat": {"at": [-1.6, 0.0, 2.4], "facing": -120, "look": [0.0, 5.5, -2.5]},
            "playerkid": {"at": [0.0, 7.0, -3.5], "facing": 0, "look": "kid"},
        },
        acts={"kid": [{"kind": "doubleTake", "f": "@footsteps", "len": 20},
                      {"kind": "expr", "f": "@footsteps", "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw={"shake": [["@footsteps", 0.12, 22]]},
        cam=dict(fov=58, fov_to=52, min_d=6.0, elevation=-6, elevation_to=-10, azimuth=-14, azimuth_to=4),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 31 Standing high above cave arch: giant player silhouette staring down (>3.8s -> 2 sub_shots!)
    f.shot("31", set_name=M, subject=f.point([0.0, 5.2, -2.5], h=4.5), shot="low_angle",
        card="Low heroic framing on giant player towering over cave arch, cutting to shocked creepers below",
        figs={
            "playerkid": {"at": [0.0, 7.0, -3.5], "facing": 0, "look": "kid"},
            "kid": {"at": "prev", "look": "playerkid"},
            "cat": {"at": "prev", "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "nod", "f": 12, "len": 22}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}]},
        sub_shots=[
            {"shot": "low_angle", "move": "push", "subject": {"at": [0.0, 5.2, -2.5], "facing": 0, "h": 4.4, "min_d": 5.5}, "start": 0, "end": "@staring", "azimuth": -18, "azimuthTo": 6, "elevation": -16, "elevationTo": -20, "fov": 44, "fovTo": 38},
            {"shot": "wide", "move": "hold", "subject": {"targets": ["kid", "playerkid"], "facing": 0}, "start": "@staring", "end": "end", "azimuth": 14, "azimuthTo": -4, "elevation": -8, "elevationTo": -12, "fov": 56, "fovTo": 50},
        ],
        raw={},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "kid", "f": ["@staring", "end"]}], "open": False})

    # 32 Cat darts forward up toward mountain step while creepers freeze
    f.shot("32", set_name=M, subject="cat", shot="three_quarter",
        card="Kitten breaks away running boldly up stone path toward rocky cave arch gate",
        figs={
            "cat": f.walk("cat", [0.4, 0.0, 1.4], frames=42, gait="run", look=[0.4, 1.2, -2.5]),
            "kid": {"at": "prev", "look": "cat"},
            "playerkid": {"at": "prev", "look": "cat"},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}],
              "cat": [{"kind": "bounce", "f": 6, "n": 2, "every": 14, "hop": 0.24}]},
        cam=dict(fov=44, fov_to=39, elevation=10, elevation_to=6, azimuth=24, azimuth_to=6),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.10}], "open": False})

    # 33 Giant player kneels softly at gate step, smiles & gently cradles cat!
    f.place("playerkid", [0.0, 0.0, 1.2], facing=0, look="cat", set_name=M, cut=True)
    f.place("cat", [0.4, 0.0, 1.9], facing=170, look="playerkid", set_name=M, cut=True)
    f.place("kid", [-2.4, 0.0, 2.6], facing=-110, look="playerkid", set_name=M, cut=True)
    f.shot("33", set_name=M, scene=True, subject=f.point([0.2, 0.9, 1.6], h=1.8), shot="two_shot",
        card="Emotional reveal: giant player bends down gently (`crouch`), smiles & lifts orange cat",
        figs={
            "playerkid": {"at": [0.0, 0.0, 1.2], "facing": 0, "look": "cat"},
            "cat": {"at": [0.4, 0.0, 1.9], "facing": 170, "look": "playerkid",
                    "keys": [{"f": 0, "at": [0.4, 0.0, 1.9]},
                             {"f": "@held", "at": [0.25, 1.05, 1.6]}]},
            "kid": {"at": [-2.4, 0.0, 2.6], "facing": -110, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "crouch", "f": 4, "len": "@held"},
                            {"kind": "reach", "f": 8, "target": [0.4, 0.4, 1.9], "len": 26},
                            {"kind": "expr", "f": "@smiled", "expr": "happy"}],
              "cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "expr", "f": "@smiled", "expr": "happy_tears"}]},
        sub_shots=[
            {"shot": "closeup", "move": "push", "subject": {"at": [0.2, 0.9, 1.6], "facing": 0, "h": 1.6, "min_d": 3.0}, "start": 0, "end": "@smiled", "azimuth": -18, "azimuthTo": -4, "fov": 42, "fovTo": 36},
            {"shot": "two_shot", "move": "hold", "subject": {"at": [0.2, 1.1, 1.5], "facing": 0, "h": 1.9, "min_d": 3.8}, "start": "@smiled", "end": "end", "azimuth": 14, "azimuthTo": 2, "fov": 44, "fovTo": 40},
        ])

    # 34 Sunlight breaks over mountain! Player gives warm wave & carries cat up into sunlit trees
    f.place("playerkid", [0.4, 0.0, 1.2], facing=-130, look="kid", set_name=MD)
    f.place("cat", [0.6, 0.0, 1.4], facing=-130, look="kid", set_name=MD)
    f.place("kid", [-2.2, 0.0, 2.5], facing=-115, look="playerkid", set_name=MD)
    f.shot("34", set_name=MD, scene=True, subject="playerkid", shot="wide",
        card="Bright sunlit morning: giant player waves goodbye & walks gently up pine trail w/ cat",
        figs={
            "playerkid": f.walk("playerkid", [3.4, 0.0, 1.2], frames=52, look="kid", set_name=MD),
            "cat": {"at": [0.6, 0.0, 1.4], "facing": -130, "look": "kid",
                    "keys": [{"f": 0, "at": [0.6, 1.25, 1.4]},
                             {"f": 52, "at": [3.6, 1.25, 1.4]}]},
            "kid": {"at": [-2.2, 0.0, 2.5], "facing": -115, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "wave", "f": 4, "side": "l", "len": 22},
                            {"kind": "lift", "f": 24, "len": 26},
                            {"kind": "expr", "f": 0, "expr": "happy"}],
              "cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "wave", "f": "@wave", "side": "l", "len": 22},
                      {"kind": "expr", "f": "@wave", "expr": "happy"}]},
        props=[{"id": "carryflower", "item": "poppy", "heldBy": "kid"}],
        cam=dict(fov=56, fov_to=50, min_d=6.2, elevation=10, elevation_to=6, azimuth=-18, azimuth_to=4),
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}], "open": False})

    # 35 Warm peace in cave square: bearded Elder Hiss, Mum & Kid smile & reconcile
    f.place("kid", [-1.4, 0.0, 2.4], facing=-75, look="elder", set_name=C, cut=True)
    f.place("elder", [1.6, 0.0, 2.3], facing=75, look="kid", set_name=C, cut=True)
    f.place("mum", [0.2, 0.0, 1.2], facing=-10, look="kid", set_name=C, cut=True)
    f.shot("35", set_name=C, scene=True, subject=f.point([0.2, 1.0, 2.0], h=2.0), shot="wide",
        card="Peace in underground town: Kid, Elder Hiss & Mum smile warmly together",
        figs={
            "kid": {"at": [-1.4, 0.0, 2.4], "facing": -75, "look": "elder"},
            "elder": {"at": [1.6, 0.0, 2.3], "facing": 75, "look": "kid"},
            "mum": {"at": [0.2, 0.0, 1.2], "facing": -10, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": 10, "len": 20}],
              "elder": [{"kind": "nod", "f": "@cats", "len": 20}, {"kind": "expr", "f": "@cats", "expr": "happy"}],
              "mum": [{"kind": "expr", "f": 0, "expr": "happy"}]},
        cam=dict(fov=50, fov_to=44, elevation=10, elevation_to=6, azimuth=-20, azimuth_to=6))

    # 36 Every morning: Kid sets fresh cod neatly beside open sunny mountain gate + soft fade out
    f.place("kid", [-0.6, 0.0, 1.8], facing=-104, look=[0.4, 0.2, 1.5], set_name=MD, cut=True)
    f.shot("36", set_name=MD, scene=True, subject=f.point([0.0, 0.6, 1.6], h=1.8), shot="medium",
        card="Wholesome ending: kid places gleaming fresh fish beside open sunlit cave arch & looks toward trees",
        figs={"kid": f.walk("kid", [-0.1, 0.0, 1.65], frames=32, look=[0.4, 0.2, 1.5], set_name=MD)},
        acts={"kid": [{"kind": "reach", "f": "@leave", "target": [0.4, 0.2, 1.5], "len": 22},
                      {"kind": "expr", "f": 10, "expr": "happy_tears"}]},
        props=[{"id": "morningcod", "item": "cod", "at": [0.4, 0.08, 1.5], "facing": 25, "scale": 0.9}],
        raw={"fadeBlack": [[0, 0.0], ["end-24", 0.0], ["end", 1.0]]},
        cam=dict(fov=52, fov_to=46, min_d=4.6, elevation=10, elevation_to=7, azimuth=-20, azimuth_to=-4),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    f.write(proj_dir)


def main() -> None:
    build(PROJ)


if __name__ == "__main__":
    main()
