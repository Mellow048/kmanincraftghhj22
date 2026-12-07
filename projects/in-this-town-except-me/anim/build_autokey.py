#!/usr/bin/env python3
"""
Remastered 28-shot multi-world choreography for `in-this-town-except-me` (`in-this-town`):
  Faithful beat-by-beat adaptation of the owner's heartfelt outline:
    - 01        (0-2s)  : Curiosity hook — "In this town, I was hated by others." (solo tight green zombie kid)
    - 02-05     (2-15s) : Flower Street — Golem gifts poppies -> stops & stares at Kid -> Kid looks down intimidated ->
                          Golem skips past Kid and hands flower to another baby villager
    - 06-08     (15-25s): Copying kids' waves -> carrying fresh bread to Market Bakery & villagers walking away indoors
    - 09-12     (25-41s): Water Well reflection comparison -> Pig Farm Mud Jump (`Burst` + `mudTints` -> brown mud coat)
                          -> dusk lantern avenue test
    - 13-16     (41-57s): Night Bell + Zombie Swarm batters Golem to knees -> Kid lures swarm away in mud coat into dark woods
    - 17        (57-62s): [CUE in_this_town_sad.m4a, loop=false] Cracked injured Golem pushes up to follow Kid into woods
    - 18-20     (62-75s): Deep Forest search -> Empty clearing -> Pit + Oak Trapdoor slam over trapped zombies -> sees Golem
    - 21-25     (75-97s): Approach w/ poppy -> Cold Rain washes mud coat off (`mudTints` 1.0->0.0) -> Helmetless bare green
                          face looks down shutting eyes -> "Nothing happened?" -> Poppy offered -> Happy crying tears (`happy_tears`)
    - 26-28    (97-111s): Golden Sunrise Doors opening -> Villagers stare down road -> Kid riding proudly on Golem's shoulder + CTA
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

CAST = {
    "golem": {"mob": "iron_golem", "h": 2.7},
    "golem-cracked": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"], "h": 2.7},
    "kid": {"mob": "zombie_villager", "baby": True, "h": 1.0},
    "vkid1": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "vkid2": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "vkid3": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "elder1": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "elder2": {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "mom": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "pig1": {"mob": "pig", "h": 0.9},
    "pig2": {"mob": "pig", "h": 0.9},
    "pigbaby": {"mob": "pig", "baby": True, "h": 0.45},
    "z1": {"mob": "zombie", "h": 1.95},
    "z2": {"mob": "zombie", "h": 1.95},
    "z3": {"mob": "zombie", "h": 1.95},
    "z4": {"mob": "zombie", "h": 1.95},
    "z5": {"mob": "zombie", "h": 1.95},
}


def trap_cells() -> list[list[int]]:
    cells = []
    idx = 0
    for tx in range(40, 43):
        for tz in range(4, 7):
            cells.append([tx, -1, tz, 40 + (idx % 3) * 3])
            idx += 1
    return cells


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="village-day")

    # 01 (0-1.73s, 52f): "In this town, I was hated by others."
    sb.add_shot(
        "01",
        shot="face_closeup",
        subject="kid",
        fov=38,
        fov_to=40,
        elevation=4,
        card="Hook: isolated baby zombie villager on Flower Street opening on the eyes",
        figs={
            "kid": {"at": [-23.5, 0.0, 5.4], "facing": 0, "look": "cam"},
            "golem": {"at": [-18.5, 0.0, 5.0], "facing": -90},
            "vkid1": {"at": [-14.0, 0.0, 4.3], "facing": 90},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 52},
                {"kind": "sigh", "f": 12, "len": 24},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem"}],
    )

    # 02 (1.73-5.73s, 120f): "Every morning, the iron golem walked down the street handing bright poppies..."
    sb.add_shot(
        "02",
        shot="three_quarter",
        subject="golem",
        fov=46,
        fov_to=42,
        elevation=10,
        card="Flower Street: golem gifts red poppies to cheerful villager kids while Kid watches",
        figs={
            "golem": {"walk": {"via": [[-18.5, 0.0, 5.0], [-12.0, 0.0, 5.0]], "frames": [0, 92]}, "facing": -90, "look": "vkid1"},
            "vkid1": {"at": [-14.0, 0.0, 4.3], "facing": 40, "look": "golem"},
            "vkid2": {"at": [-9.5, 0.0, 4.3], "facing": 60, "look": "golem"},
            "kid": {"walk": {"via": [[-23.5, 0.0, 5.4], [-15.5, 0.0, 5.5]], "frames": [10, 110]}, "facing": -90, "look": "golem"},
        },
        acts={
            "golem": [
                {"kind": "reach", "f": 40, "len": 28, "target": [-13.5, 0.9, 4.3]},
                {"kind": "reach", "f": 84, "len": 28, "target": [-9.6, 0.9, 4.3]},
            ],
            "vkid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": 120}, {"kind": "wave", "f": 32, "len": 40}],
            "vkid2": [{"kind": "expr", "f": 0, "expr": "excited", "len": 120}, {"kind": "armsUp", "f": 70, "len": 40}],
            "kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 120}],
        },
        props=[
            {"id": "gpoppy", "item": "poppy", "heldBy": "golem"},
            {"id": "k1poppy", "item": "poppy", "heldBy": "vkid1"},
        ],
    )

    # 03 (5.73-8.87s, 94f): "When I stepped closer hoping for one, he stopped right over me and stared."
    sb.add_shot(
        "03",
        shot="low_angle",
        subject="two:kid,golem",
        fov=44,
        fov_to=38,
        elevation=-8,
        card="Low angle confrontation: Kid approaches hoping for poppy, Golem stops coldly overhead",
        figs={
            "kid": {"walk": {"via": [[-15.5, 0.0, 5.5], [-12.2, 0.0, 5.2]], "frames": [0, 38]}, "facing": -90, "look": "golem"},
            "golem": {"walk": {"via": [[-12.0, 0.0, 5.0], [-10.2, 0.0, 5.0]], "frames": [0, 26]}, "facing": 90, "look": "kid"},
            "vkid1": {"at": [-14.0, 0.0, 4.3], "facing": -40, "look": "golem"},
            "vkid2": {"at": [-9.5, 0.0, 4.3], "facing": 70, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy", "len": 40},
                {"kind": "armsUp", "f": 28, "len": 24},
                {"kind": "expr", "f": 42, "expr": "worried", "len": 52},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem"}],
    )

    # 04 (8.87-11.3s, 73f): "I looked away at my shoes, too scared to meet his eyes."
    sb.add_shot(
        "04",
        shot="reaction_closeup",
        subject="kid",
        fov=36,
        fov_to=34,
        elevation=12,
        card="Intimidated close-up: Kid drops eyes toward boots while Golem looms silently beside him",
        figs={
            "kid": {"at": [-12.2, 0.0, 5.2], "facing": 0, "look": [-11.8, 0.05, 5.9]},
            "golem": {"at": [-10.2, 0.0, 5.0], "facing": 90, "look": "kid"},
            "vkid1": {"at": [-14.0, 0.0, 4.3], "facing": -40, "look": "golem"},
            "vkid2": {"at": [-9.5, 0.0, 4.3], "facing": 70, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "worried", "len": 73},
                {"kind": "headDrop", "f": 10, "len": 50},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem"}],
    )

    # 05 (11.3-15.5s, 126f): "He did not give me a flower. Instead, he stepped right past me and handed one to another kid."
    sb.add_shot(
        "05",
        shot="two_shot",
        subject="two:golem,vkid3",
        fov=50,
        fov_to=46,
        elevation=10,
        min_d=5.0,
        card="Golem marches cleanly past rejected Kid toward East Square and gifts poppy to vkid3",
        figs={
            "golem": {"walk": {"via": [[-10.2, 0.0, 5.0], [-6.8, 0.0, 4.9]], "frames": [8, 68]}, "facing": -45, "look": "vkid3"},
            "vkid3": {"at": [-4.8, 0.0, 4.8], "facing": 65, "look": "golem"},
            "kid": {"walk": {"via": [[-12.2, 0.0, 5.2], [-9.2, 0.0, 5.5]], "frames": [24, 96]}, "facing": -35, "look": "golem"},
            "vkid1": {"at": [-14.0, 0.0, 4.3], "facing": -75, "look": "golem"},
            "vkid2": {"at": [-9.5, 0.0, 4.3], "facing": -75, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "reach", "f": 72, "len": 38, "target": [-5.0, 0.9, 4.8]}],
            "vkid3": [{"kind": "expr", "f": 60, "expr": "excited", "len": 66}, {"kind": "wave", "f": 74, "len": 40}],
            "kid": [{"kind": "expr", "f": 0, "expr": "sad", "len": 126}, {"kind": "sigh", "f": 72, "len": 36}],
        },
        props=[
            {"id": "gpoppy", "item": "poppy", "heldBy": "golem"},
            {"id": "k3poppy", "item": "poppy", "heldBy": "vkid3"},
        ],
        raw={"held": {"golem": [{"f": 0, "item": "gpoppy"}, {"f": 88, "item": None}], "vkid3": [{"f": 0, "item": None}, {"f": 88, "item": "k3poppy"}]}},
    )

    # 06 (15.5-18.3s, 84f): "So I tried my best to show the golem I was just a kid like them."
    sb.add_shot(
        "06",
        shot="three_quarter",
        subject="kid",
        fov=52,
        fov_to=48,
        elevation=10,
        azimuth=-100,
        azimuth_to=-95,
        min_d=6.0,
        card="Travel to Sunny Courtyard: Kid jogs east along Flower Street toward courtyard while cam tracks from south-front (+Z -> -Z)",
        figs={
            "kid": {"walk": {"via": [[-9.2, 0.0, 5.5], [7.2, 0.0, 5.3]], "frames": [0, 83], "gait": "run"}, "facing": -20, "look": "cam"},
            "golem": {"walk": {"via": [[-6.8, 0.0, 4.9], [7.5, 0.0, 4.8]], "frames": [6, 80]}, "facing": -45},
            "vkid1": {"at": [10.5, 0.0, 4.1], "facing": 20},
            "vkid2": {"at": [12.0, 0.0, 4.2], "facing": -20},
        },
        acts={
            "kid": [{"kind": "expr", "f": 0, "expr": "excited", "len": 84}],
            "vkid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": 84}],
            "vkid2": [{"kind": "expr", "f": 0, "expr": "happy", "len": 84}],
        },
    )

    # 07 (18.3-21.53s, 97f): "I waved just like they waved, and followed along while the others laughed and played."
    sb.add_shot(
        "07",
        shot="three_quarter",
        subject={"at": [9.0, 0.0, 4.8], "facing": 0, "h": 1.6, "min_d": 8.0},
        fov=56,
        fov_to=48,
        elevation=10,
        azimuth=4,
        azimuth_to=-14,
        compose={"see": [{"id": "kid"}, {"id": "vkid1"}]},
        card="Courtyard play area: Kid enters smoothly at x=7.2 and waves copying village kids within full courtyard framing",
        figs={
            "kid": {"walk": {"via": [[7.2, 0.0, 5.3], [9.6, 0.0, 5.1]], "frames": [4, 54]}, "facing": 0, "look": "vkid1"},
            "vkid1": {"at": [10.5, 0.0, 4.1], "facing": 0, "look": "golem"},
            "vkid2": {"at": [12.0, 0.0, 4.2], "facing": -25, "look": "golem"},
            "golem": {"walk": {"via": [[7.5, 0.0, 4.4], [14.5, 0.0, 4.4]], "frames": [0, 90]}, "facing": -35},
        },
        acts={
            "vkid1": [{"kind": "wave", "f": 8, "len": 36}, {"kind": "expr", "f": 0, "expr": "happy", "len": 97}],
            "vkid2": [{"kind": "armsUp", "f": 18, "len": 40}, {"kind": "expr", "f": 0, "expr": "excited", "len": 97}],
            "kid": [
                {"kind": "wave", "f": 24, "len": 42},
                {"kind": "panicJump", "f": 40, "len": 32, "hop": 0.25},
                {"kind": "expr", "f": 0, "expr": "happy", "len": 60},
                {"kind": "expr", "f": 62, "expr": "worried", "len": 35},
            ],
        },
        raw={"tags": ["ignore:golem@0-end"]},
    )

    # 08 (21.53-25.3s, 113f): "I carried freshly baked bread to the market, but every villager hurried inside without looking back."
    sb.add_shot(
        "08",
        shot="two_shot",
        subject={"at": [27.8, 0.0, 4.5], "facing": 0, "h": 1.9, "min_d": 8.4},
        fov=56,
        fov_to=48,
        elevation=12,
        azimuth=4,
        azimuth_to=-12,
        compose={"see": [{"id": "kid"}], "open": False},
        card="Market Bakery: fast whip-glide from Courtyard lands on Bakery where Kid & elders fit comfortably inside frustum",
        figs={
            "kid": {"walk": {"via": [[25.8, 0.0, 4.8], [27.6, 0.0, 4.6]], "frames": [10, 58]}, "facing": -15, "look": "elder1"},
            "elder1": {"walk": {"via": [[29.2, 0.0, 4.2], [29.2, 0.0, 4.2], [29.6, 0.0, 2.2]], "frames": [0, 48, 108]}, "facing": 35, "look": "kid"},
            "elder2": {"walk": {"via": [[30.8, 0.0, 4.0], [30.8, 0.0, 4.0], [30.8, 0.0, 2.2]], "frames": [0, 52, 108]}, "facing": 35},
        },
        acts={
            "kid": [{"kind": "lift", "f": 40, "len": 28}, {"kind": "expr", "f": 0, "expr": "happy", "len": 56}, {"kind": "expr", "f": 58, "expr": "sad", "len": 55}],
            "elder1": [{"kind": "headShake", "f": 34, "len": 18}, {"kind": "expr", "f": 30, "expr": "angry", "len": 40}],
        },
        props=[{"id": "loaf", "item": "bread", "heldBy": "kid"}],
        raw={"tags": ["exit:elder1@55-end", "exit:elder2@55-end"]},
    )

    # 09 (25.3-30.17s, 146f): "Then I saw my reflection in the water well. Their faces were smooth, while mine was pale green zombie skin."
    sb.add_shot(
        "09",
        shot="high_angle",
        subject={"at": [40.8, 0.0, 3.55], "facing": 0, "h": 1.4, "min_d": 7.6},
        fov=54,
        fov_to=46,
        elevation=26,
        azimuth=4,
        azimuth_to=-12,
        compose={"see": [{"id": "kid"}, {"id": "vkid1"}], "open": False},
        card="Water Well reflection: Kid & villager kid stand safely at z=3.55 peering into blue well water",
        figs={
            "kid": {"walk": {"via": [[39.3, 0.0, 3.85], [40.1, 0.0, 3.55]], "frames": [10, 48]}, "facing": -35, "look": [41.0, 0.2, 1.0]},
            "vkid1": {"at": [42.0, 0.0, 3.55], "facing": 35, "look": [41.0, 0.2, 1.0]},
        },
        acts={
            "kid": [{"kind": "expr", "f": 40, "expr": "sad", "len": 106}, {"kind": "headDrop", "f": 72, "len": 52}],
            "vkid1": [{"kind": "expr", "f": 0, "expr": "happy", "len": 146}],
        },
    )

    # 10 (30.17-34.43s, 128f): "That gave me a desperate idea. Behind the pig farm, deep brown mud filled the pen."
    sb.add_shot(
        "10",
        shot="high_angle",
        subject="kid",
        fov=52,
        fov_to=44,
        elevation=20,
        azimuth=0,
        min_d=5.4,
        card="Muddy Pig Farm arrival: Kid jogs cleanly along open z=6.4 grass past pigs in mud pen — idea flashes",
        figs={
            "kid": {"walk": {"via": [[48.5, 0.0, 6.4], [54.4, 0.0, 6.4]], "frames": [6, 56], "gait": "run"}, "facing": -10, "look": "pig1"},
            "pig1": {"walk": {"via": [[57.5, 0.0, 3.4], [59.8, 0.0, 3.6]], "frames": [0, 110]}, "facing": -60},
            "pig2": {"at": [62.0, 0.0, 2.8], "facing": 45},
            "pigbaby": {"at": [56.0, 0.0, 3.8], "facing": -30},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 48, "expr": "excited", "len": 80},
                {"kind": "idea", "f": 64, "len": 44},
            ],
        },
    )

    # 11 (34.43-38.3s, 116f): "I jumped straight into the mud and rubbed it across my face until I looked just like every other child."
    sb.add_shot(
        "11",
        shot="three_quarter",
        subject={"at": [57.2, 0.0, 4.4], "facing": 0, "h": 1.6, "min_d": 5.8},
        fov=48,
        fov_to=42,
        elevation=14,
        azimuth=12,
        compose={"see": [{"id": "kid"}]},
        card="Pig Pen mud dive: camera locked on +Z looking north into mud pen as Kid leaps in + mud coats skin",
        figs={
            "kid": {
                "walk": {"via": [[54.4, 0.0, 6.4], [58.4, 0.0, 3.6]], "frames": [6, 36], "arc": 1.35},
                "facing": 0,
                "look": "cam",
            },
            "pig1": {"walk": {"via": [[59.8, 0.0, 3.6], [60.8, 0.0, 3.0]], "frames": [0, 80]}, "facing": 90, "look": "kid"},
            "pig2": {"at": [62.0, 0.0, 2.8], "facing": 110},
            "pigbaby": {"walk": {"via": [[56.0, 0.0, 3.8], [56.2, 0.0, 2.8]], "frames": [0, 70]}, "facing": -40},
        },
        acts={
            "kid": [
                {"kind": "wipeBrow", "f": 42, "len": 40},
                {"kind": "expr", "f": 58, "expr": "happy", "len": 58},
            ],
        },
        raw={
            "mudTints": {"kid": [[0, 0.0], [34, 0.0], [42, 0.65], [58, 1.0], [116, 1.0]]},
            "bursts": [
                {"f": 34, "at": [58.4, 0.25, 3.6], "colors": ["#5c3b22", "#875838", "#3e2615"], "n": 24, "speed": 3.8, "size": 0.11},
                {"f": 48, "at": [58.4, 0.45, 3.7], "colors": ["#754a2c", "#5c3b22"], "n": 14, "speed": 2.4, "size": 0.09},
            ],
        },
    )

    # 12 (38.3-41.5s, 96f): "That dusk I stepped back onto the lantern street in my mud coat, holding my breath."
    sb.add_shot(
        "12",
        shot="wide",
        subject="kid",
        fov=52,
        fov_to=46,
        elevation=12,
        azimuth=0,
        min_d=6.2,
        wipe_in=True,
        wipe_az_in=24,
        card="Dusk Lantern Avenue: wipe past dusk oak post onto mud-coated Kid walking nervously",
        figs={
            "kid": {"walk": {"via": [[75.5, 0.0, 4.6], [83.2, 0.0, 5.2]], "frames": [8, 90]}, "facing": 0, "look": "cam"},
            "golem": {"walk": {"via": [[88.5, 0.0, 5.0], [86.0, 0.0, 5.0]], "frames": [0, 88]}, "facing": 45},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 96}]},
        raw={
            "cycle": [[0, 0.23], [96, 0.25]],
            "mudTints": {"kid": [[0, 1.0], [96, 1.0]]},
        },
    )

    # === CUT 1 -> village-night (Bell Gate & Battleground) ===
    # 13 (41.5-45.1s, 108f): "Suddenly the village alarm rang out as a huge swarm of zombies poured out of the dark!"
    sb.add_shot(
        "13",
        cut=True,
        set_name="village-night",
        shot="wide",
        subject="two:golem,z1",
        fov=54,
        fov_to=50,
        elevation=16,
        min_d=5.6,
        card="Night Alarm: belfry rings as 5 zombies charge straight toward the Golem",
        figs={
            "golem": {"at": [98.5, 0.0, 5.6], "facing": -45, "look": "z1"},
            "kid": {"at": [94.5, 0.0, 6.2], "facing": -35, "look": "golem"},
            "z1": {"walk": {"via": [[105.0, 0.0, 4.4], [100.5, 0.0, 4.7]], "frames": [0, 86], "gait": "run"}, "facing": 60},
            "z2": {"walk": {"via": [[106.5, 0.0, 5.0], [101.2, 0.0, 5.1]], "frames": [4, 90], "gait": "run"}, "facing": 70},
            "z3": {"walk": {"via": [[107.2, 0.0, 3.8], [101.8, 0.0, 4.0]], "frames": [8, 94], "gait": "run"}, "facing": 60},
            "z4": {"walk": {"via": [[108.0, 0.0, 4.7], [102.6, 0.0, 4.8]], "frames": [10, 98], "gait": "run"}, "facing": 70},
            "z5": {"walk": {"via": [[108.8, 0.0, 5.3], [103.5, 0.0, 5.3]], "frames": [12, 102], "gait": "run"}, "facing": 80},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "shock", "len": 108}]},
        raw={
            "mudTints": {"kid": [[0, 1.0], [108, 1.0]]},
            "bells": [{"at": [95, 9, -1], "rings": [8, 22, 36, 50, 64], "swing": 2.4, "attach": "ceiling"}],
        },
        shake=[{"f": 10, "amp": 0.14, "len": 10}],
    )

    # 14 (45.1-49.33s, 127f): "There were way too many. Even our iron golem cracked under their blows and crashed to one knee."
    sb.add_shot(
        "14",
        set_name="village-night",
        shot="three_quarter",
        subject="golem",
        fov=50,
        fov_to=44,
        elevation=12,
        min_d=5.0,
        card="Swarm overwhelms Golem: Golem stands in foreground (+z=5.6) while zombies strike from behind (z<=5.2)",
        figs={
            "golem": {"at": [98.5, 0.0, 5.6], "facing": -35, "tilt": [32, -8]},
            "kid": {"at": [94.5, 0.0, 6.2], "facing": -35, "look": "golem"},
            "z1": {"at": [100.5, 0.0, 4.7], "facing": 90},
            "z2": {"at": [101.2, 0.0, 5.1], "facing": 110},
            "z3": {"at": [101.8, 0.0, 4.0], "facing": 75},
            "z4": {"at": [102.6, 0.0, 4.8], "facing": 90},
            "z5": {"at": [103.5, 0.0, 5.2], "facing": 95},
        },
        acts={
            "golem": [{"kind": "hurt", "f": 24, "dir": 180}, {"kind": "hurt", "f": 62, "dir": 180}, {"kind": "hurt", "f": 94, "dir": 180}],
            "z1": [{"kind": "hit", "f": 24, "target": [98.5, 1.4, 5.6]}, {"kind": "hit", "f": 62, "target": [98.5, 1.4, 5.6]}],
            "z2": [{"kind": "hit", "f": 40, "target": [98.5, 1.4, 5.6]}, {"kind": "hit", "f": 94, "target": [98.5, 1.4, 5.6]}],
            "kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 127}],
        },
        raw={
            "mudTints": {"kid": [[0, 1.0], [127, 1.0]]},
            "hurtFlash": [{"actor": "golem", "f": 24, "white": 0.7}, {"actor": "golem", "f": 62, "white": 0.7}, {"actor": "golem", "f": 94, "white": 0.85}],
            "bursts": [{"f": 62, "at": [98.5, 1.4, 5.6], "colors": ["#cfd4d8", "#7d8287"], "n": 18, "speed": 3.5}],
        },
        shake=[{"f": 62, "amp": 0.18, "len": 8}, {"f": 94, "amp": 0.22, "len": 10}],
    )

    # 15 (49.33-53.93s, 138f): "Then the zombies spotted my muddy coat. To them, I looked like one small helpless villager kid."
    sb.add_shot(
        "15",
        set_name="village-night",
        shot="three_quarter",
        subject="kid",
        fov=52,
        fov_to=46,
        elevation=12,
        azimuth=0,
        min_d=6.4,
        card="Diversion bait: mud-coated Kid sprints east to clear lantern trail waving to lure zombies (cam locked +Z)",
        figs={
            "kid": {"walk": {"via": [[94.5, 0.0, 6.2], [108.5, 0.0, 6.0]], "frames": [6, 68], "gait": "run"}, "facing": 0, "look": "cam"},
            "golem": {"at": [98.5, 0.0, 5.6], "facing": -35, "tilt": [34, -8]},
            "z1": {"walk": {"via": [[100.5, 0.0, 4.7], [105.5, 0.0, 4.8]], "frames": [40, 120]}, "facing": -25, "look": "kid"},
            "z2": {"walk": {"via": [[101.2, 0.0, 5.1], [104.8, 0.0, 5.1]], "frames": [44, 124]}, "facing": -25, "look": "kid"},
            "z3": {"walk": {"via": [[101.8, 0.0, 4.0], [104.2, 0.0, 4.2]], "frames": [48, 126]}, "facing": -25, "look": "kid"},
            "z4": {"walk": {"via": [[102.6, 0.0, 4.8], [105.2, 0.0, 4.9]], "frames": [48, 126]}, "facing": -25, "look": "kid"},
            "z5": {"walk": {"via": [[103.5, 0.0, 5.2], [106.0, 0.0, 5.2]], "frames": [50, 126]}, "facing": -25, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "wave", "f": 52, "len": 64},
                {"kind": "panicJump", "f": 64, "len": 52, "hop": 0.32},
                {"kind": "expr", "f": 0, "expr": "excited", "len": 138},
            ],
        },
        raw={"mudTints": {"kid": [[0, 1.0], [138, 1.0]]}, "tags": ["ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4", "ignore:z5"]},
    )

    # 16 (53.93-57.57s, 109f): "Every zombie abandoned the fallen golem and came sprinting right after me into the dark woods!"
    sb.add_shot(
        "16",
        set_name="village-night",
        shot="wide",
        subject="kid",
        fov=54,
        fov_to=48,
        elevation=14,
        azimuth=-25,
        min_d=5.8,
        card="Forest bait sprint: mud-coated Kid sprints east into spruce woods edge pulling zombies behind",
        figs={
            "kid": {"walk": {"via": [[108.5, 0.0, 5.8], [115.5, 0.0, 5.2]], "frames": [6, 98], "gait": "run"}, "facing": -35},
            "z1": {"walk": {"via": [[105.5, 0.0, 4.8], [113.5, 0.0, 4.8]], "frames": [6, 100], "gait": "run"}, "facing": -45},
            "z2": {"walk": {"via": [[104.8, 0.0, 5.1], [112.5, 0.0, 5.2]], "frames": [8, 104], "gait": "run"}, "facing": -45},
            "z3": {"walk": {"via": [[104.2, 0.0, 4.2], [111.5, 0.0, 4.3]], "frames": [10, 104], "gait": "run"}, "facing": -45},
            "z4": {"walk": {"via": [[105.2, 0.0, 4.9], [111.0, 0.0, 5.0]], "frames": [12, 105], "gait": "run"}, "facing": -45},
            "z5": {"walk": {"via": [[106.0, 0.0, 5.2], [110.5, 0.0, 5.4]], "frames": [14, 105], "gait": "run"}, "facing": -45},
            "golem": {"at": [98.5, 0.0, 5.6], "facing": -35, "tilt": [34, -8]},
        },
        raw={"mudTints": {"kid": [[0, 1.0], [109, 1.0]]}},
        speedlines={"keys": [[0, 0.35], [45, 0.72], [108, 0.50]], "dir": "radial"},
    )

    # 17 (57.57-62.03s, 134f): [SAD MUSIC CUE!] "Through cracked stone eyes, the injured golem pushed himself off the grass..."
    sb.add_shot(
        "17",
        set_name="village-night",
        shot="dolly_zoom",
        subject="golem",
        fov=46,
        fov_to=36,
        elevation=6,
        card="SAD CUE: Downed Golem slowly pushes upright from tilt=[34,-8] gazing after Kid into dark woods",
        figs={
            "golem": {
                "at": [98.5, 0.0, 5.6],
                "facing": -40,
                "keys": [
                    {"f": 0, "at": [98.5, 0.0, 5.6], "facing": -40, "tilt": [34, -8]},
                    {"f": 55, "at": [98.5, 0.0, 5.6], "facing": -55, "tilt": [18, -3]},
                    {"f": 100, "at": [99.2, 0.0, 5.6], "facing": -75, "tilt": [6, 0]},
                ],
                "look": [122.0, 1.0, 5.2],
            },
        },
        acts={"golem": [{"kind": "headDrop", "f": 8, "len": 46}]},
        raw={"atmo": {"color": "#26395e", "density": 0.045}},
    )

    # === CUT 2 -> forest-night (Dark Spruce Woods + Dug Pit w/ Trapped Zombies) ===
    # 18 (62.03-66.23s, 126f): "Limping past dark trunks and twisted roots, he followed our footsteps deeper into the quiet forest."
    sb.add_shot(
        "18",
        cut=True,
        set_name="forest-night",
        shot="three_quarter",
        subject="golem-cracked",
        fov=50,
        fov_to=46,
        elevation=10,
        azimuth=18,
        min_d=6.0,
        card="Deep Woods search: heavily cracked Golem walks smoothly along mossy podzol roots trail (tracked via walk!)",
        figs={
            "golem-cracked": {
                "walk": {"via": [[5.0, 0.0, 5.0], [19.5, 0.0, 5.0]], "frames": [0, 124]},
                "facing": -35,
                "tilt": [9, 2],
                "look": [24.0, 0.8, 5.0],
            },
            # Zombies already sealed safely inside pit area downrange at y=-4.0 for continuity
            "z1": {"at": [40.7, -4.0, 4.6], "facing": 90},
            "z2": {"at": [41.7, -4.0, 4.7], "facing": 120},
            "z3": {"at": [40.8, -4.0, 5.6], "facing": 40},
            "z4": {"at": [41.8, -4.0, 5.6], "facing": -40},
        },
        raw={
            "mist": {"y": 0.25, "n": 24, "color": "#8ca6cc", "opacity": 0.35},
            "rim": {"from": [-1, 0.6, -1], "color": "#8cb8ff", "i": 1.1},
            "tags": ["ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4"],
        },
    )

    # 19 (66.23-70.3s, 122f): "The trees stood completely still. Not a single zombie was left anywhere in sight."
    sb.add_shot(
        "19",
        set_name="forest-night",
        shot="three_quarter",
        subject="golem-cracked",
        fov=52,
        fov_to=48,
        elevation=12,
        azimuth=20,
        azimuth_to=-72,
        min_d=6.8,
        compose={"see": [{"id": "golem-cracked"}]},
        card="Moonlight clearing: cam continues tracking golem-cracked smoothly while orbiting to south-front (+Z -> NE toward Pit)",
        figs={
            "golem-cracked": {
                "walk": {"via": [[19.5, 0.0, 5.0], [30.5, 0.0, 5.0]], "frames": [0, 121]},
                "facing": -90,
                "tilt": [7, 0],
                "look": [40.0, 0.8, 5.2],
            },
            "z1": {"at": [40.7, -4.0, 4.6], "facing": 90},
            "z2": {"at": [41.7, -4.0, 4.7], "facing": 120},
            "z3": {"at": [40.8, -4.0, 5.6], "facing": 40},
            "z4": {"at": [41.8, -4.0, 5.6], "facing": -40},
        },
        raw={
            "sky": {"moon": [34, 24, -40], "stars": 70},
            "mist": {"y": 0.2, "n": 18, "color": "#8ca6cc", "opacity": 0.3},
            "tags": ["ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4"],
        },
    )

    # 20 (70.3-75.13s, 145f): "Until he stepped past an old pine and spotted me alone, slamming an oak trap door shut over every zombie trapped inside a pit."
    sb.add_shot(
        "20",
        set_name="forest-night",
        shot="high_angle",
        subject={"at": [39.2, 0.0, 5.2], "facing": 0, "h": 2.4, "min_d": 8.2},
        fov=54,
        fov_to=46,
        elevation=24,
        azimuth=-8,
        azimuth_to=0,
        compose={"see": [{"id": "kid"}]},
        card="Pit reveal & Trapdoor slam: f0 keeps golem-cracked in frame during pan onto Kid sealing 4 zombies under oak_trapdoor",
        figs={
            "kid": {
                "at": [39.1, 0.0, 5.2],
                "facing": -45,
                "keys": [
                    {"f": 0, "at": [39.1, 0.0, 5.2], "facing": -45, "look": [41.0, -1.2, 5.0]},
                    {"f": 68, "at": [39.1, 0.0, 5.2], "facing": -45, "look": [41.0, -0.5, 5.0]},
                    {"f": 92, "at": [39.1, 0.0, 5.2], "facing": 45, "look": "golem-cracked"},
                    {"f": 144, "at": [39.1, 0.0, 5.2], "facing": 45, "look": "golem-cracked"},
                ],
            },
            "golem-cracked": {
                "walk": {"via": [[30.5, 0.0, 5.0], [36.8, 0.0, 5.1]], "frames": [10, 88]},
                "facing": -45,
                "look": "kid",
            },
            "z1": {"at": [40.7, -4.0, 4.6], "facing": 0, "look": "kid"},
            "z2": {"at": [41.7, -4.0, 4.7], "facing": 0, "look": "kid"},
            "z3": {"at": [40.8, -4.0, 5.6], "facing": 180, "look": "kid"},
            "z4": {"at": [41.8, -4.0, 5.6], "facing": 180, "look": "kid"},
        },
        acts={
            "kid": [
                {"kind": "punch", "f": 40, "target": [40.5, 0.0, 5.0], "n": 1},
                {"kind": "doubleTake", "f": 88, "target": [36.8, 1.5, 5.1]},
                {"kind": "expr", "f": 0, "expr": "determined", "len": 80},
                {"kind": "expr", "f": 82, "expr": "shock", "len": 63},
            ],
            "z1": [{"kind": "armsUp", "f": 0, "len": 46}],
            "z2": [{"kind": "armsUp", "f": 0, "len": 46}],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "mudTints": {"kid": [[0, 1.0], [145, 1.0]]},
            "waves": [{"from": "air", "to": "base", "cells": trap_cells()}],
            "bursts": [{"f": 46, "at": [41.0, 0.1, 5.0], "colors": ["#755534", "#5c3f24"], "n": 16, "speed": 2.2}],
        },
        shake=[{"f": 44, "amp": 0.12, "len": 6}],
    )

    # 21 (75.13-79.57s, 133f): "I froze when I finally saw him. Heavy footsteps came closer, clutching one red poppy."
    sb.add_shot(
        "21",
        set_name="forest-night",
        shot="wide",
        subject={"at": [39.0, 0.0, 5.2], "facing": 0, "h": 2.7, "min_d": 9.8},
        fov=58,
        fov_to=52,
        elevation=10,
        azimuth=0,
        min_d=9.8,
        headroom=0.28,
        compose={"see": [{"id": "golem-cracked"}, {"id": "kid"}]},
        card="Tension approach: wide 9.8m +Z frame keeps both Golem (36.8->39.6) and Kid (39.1->41.2) comfortably in view",
        figs={
            "kid": {"walk": {"via": [[39.1, 0.0, 5.2], [41.2, 0.0, 5.2]], "frames": [36, 120]}, "facing": 35, "look": "golem-cracked"},
            "golem-cracked": {"walk": {"via": [[36.8, 0.0, 5.1], [39.6, 0.0, 5.2]], "frames": [10, 126]}, "facing": -35, "look": "kid"},
            "z1": {"at": [40.7, -4.0, 4.6], "facing": 0},
            "z2": {"at": [41.7, -4.0, 4.7], "facing": 0},
            "z3": {"at": [40.8, -4.0, 5.6], "facing": 180},
            "z4": {"at": [41.8, -4.0, 5.6], "facing": 180},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried", "len": 133}]},
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "mudTints": {"kid": [[0, 1.0], [133, 1.0]]},
            "tags": ["ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4"],
        },
    )

    # 22 (79.57-83.33s, 113f): "Then cold rain began falling from the night sky, washing the brown mud straight off my face."
    sb.add_shot(
        "22",
        set_name="forest-night",
        shot="reaction_closeup",
        subject="kid",
        fov=36,
        fov_to=34,
        elevation=6,
        card="Cold night rain washes mud disguise off Kid's face — green zombie skin visibly emerges",
        figs={
            "kid": {"walk": {"via": [[41.2, 0.0, 5.2], [46.2, 0.0, 5.2]], "frames": [0, 56]}, "facing": 0, "look": "cam"},
            "golem-cracked": {"walk": {"via": [[39.4, 0.0, 5.2], [44.0, 0.0, 5.2]], "frames": [0, 80]}, "facing": -90, "look": "kid"},
            "z1": {"at": [40.7, -4.0, 4.6], "facing": 0},
            "z2": {"at": [41.7, -4.0, 4.7], "facing": 0},
            "z3": {"at": [40.8, -4.0, 5.6], "facing": 180},
            "z4": {"at": [41.8, -4.0, 5.6], "facing": 180},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "shock", "len": 60}, {"kind": "expr", "f": 62, "expr": "worried", "len": 51}]},
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "storm": {"keys": [[0, 0.25], [22, 0.85], [113, 0.85]], "rain": 0.78, "splash": True},
            "mudTints": {"kid": [[0, 1.0], [18, 1.0], [50, 0.45], [86, 0.0], [113, 0.0]]},
            "tags": ["ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4"],
            "bursts": [
                {"f": 32, "at": [46.2, 0.72, 5.4], "colors": ["#7c4e2e", "#5e3b22"], "n": 14, "speed": 1.6, "size": 0.06},
                {"f": 64, "at": [46.2, 0.55, 5.4], "colors": ["#7c4e2e", "#5e3b22"], "n": 16, "speed": 1.5, "size": 0.06},
            ],
        },
    )

    # 23 (83.33-88.57s, 157f): "I had forgotten my helmet. Now my green zombie face was bare. I looked down and squeezed my eyes shut."
    sb.add_shot(
        "23",
        set_name="forest-night",
        shot="face_closeup",
        subject="kid",
        fov=38,
        fov_to=35,
        elevation=10,
        card="Exposed without helmet: bare green Kid looks down closing eyes in quiet defeat",
        figs={
            "kid": {"at": [46.2, 0.0, 5.2], "facing": 0, "look": [46.0, 0.05, 6.2]},
            "golem-cracked": {"at": [44.0, 0.0, 5.2], "facing": -90, "look": "kid"},
            "z1": {"at": [40.7, -4.0, 4.6], "facing": 0},
            "z2": {"at": [41.7, -4.0, 4.7], "facing": 0},
            "z3": {"at": [40.8, -4.0, 5.6], "facing": 180},
            "z4": {"at": [41.8, -4.0, 5.6], "facing": 180},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 157},
                {"kind": "headDrop", "f": 24, "len": 120},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={"storm": {"keys": [[0, 0.8], [157, 0.45]], "rain": 0.65, "splash": True}, "tags": ["ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4"]},
    )

    # 24 (88.57-93.77s, 156f): "Wait. Nothing happened? I opened my eyes, and the giant was holding that red poppy gently out to me."
    sb.add_shot(
        "24",
        set_name="forest-night",
        shot="three_quarter",
        subject="two:golem-cracked,kid",
        fov=50,
        fov_to=44,
        elevation=10,
        min_d=5.4,
        headroom=0.28,
        card="Mercy & Acceptance: Kid looks up shocked seeing Golem holding bright red poppy gently down to him",
        figs={
            "kid": {
                "at": [46.2, 0.0, 5.2],
                "facing": 35,
                "keys": [
                    {"f": 0, "at": [46.2, 0.0, 5.2], "facing": 35, "look": [45.6, 0.1, 5.2]},
                    {"f": 46, "at": [46.2, 0.0, 5.2], "facing": 45, "look": "golem-cracked"},
                    {"f": 156, "at": [46.2, 0.0, 5.2], "facing": 45, "look": "golem-cracked"},
                ],
            },
            "golem-cracked": {"at": [43.8, 0.0, 5.2], "facing": -40, "look": "kid"},
            "z1": {"at": [40.7, -4.0, 4.6], "facing": 0},
            "z2": {"at": [41.7, -4.0, 4.7], "facing": 0},
            "z3": {"at": [40.8, -4.0, 5.6], "facing": 180},
            "z4": {"at": [41.8, -4.0, 5.6], "facing": 180},
        },
        acts={
            "golem-cracked": [{"kind": "reach", "f": 52, "len": 96, "target": [45.6, 0.85, 5.2]}],
            "kid": [
                {"kind": "expr", "f": 0, "expr": "sad", "len": 38},
                {"kind": "doubleTake", "f": 40, "target": [43.8, 2.0, 5.2]},
                {"kind": "expr", "f": 44, "expr": "shock", "len": 112},
            ],
        },
        props=[{"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"}],
        raw={
            "storm": {"keys": [[0, 0.45], [80, 0.05], [156, 0.0]], "rain": 0.4},
            "tags": ["ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4"],
        },
    )

    # 25 (93.77-97.17s, 102f): "Warm happy tears rolled down my cheeks as I reached up and held my very first flower."
    sb.add_shot(
        "25",
        set_name="forest-night",
        shot="reaction_closeup",
        subject="kid",
        fov=38,
        fov_to=35,
        elevation=4,
        card="Emotional Payoff: Happy crying tears (happy_tears) as Kid reaches up and takes his first poppy!",
        figs={
            "kid": {"at": [46.2, 0.0, 5.2], "facing": 0, "look": "cam"},
            "golem-cracked": {"at": [44.0, 0.0, 5.2], "facing": -90, "look": "kid"},
            "z1": {"at": [40.7, -4.0, 4.6], "facing": 0},
            "z2": {"at": [41.7, -4.0, 4.7], "facing": 0},
            "z3": {"at": [40.8, -4.0, 5.6], "facing": 180},
            "z4": {"at": [41.8, -4.0, 5.6], "facing": 180},
        },
        acts={
            "kid": [
                {"kind": "expr", "f": 0, "expr": "happy_tears", "len": 102},
                {"kind": "lift", "f": 18, "len": 46},
            ],
            "golem-cracked": [{"kind": "reach", "f": 0, "len": 36, "target": [45.6, 0.85, 5.2]}],
        },
        props=[
            {"id": "gpoppy", "item": "poppy", "heldBy": "golem-cracked"},
            {"id": "kpoppy", "item": "poppy", "heldBy": "kid"},
        ],
        raw={
            "held": {"golem-cracked": [{"f": 0, "item": "gpoppy"}, {"f": 38, "item": None}], "kid": [{"f": 0, "item": None}, {"f": 38, "item": "kpoppy"}]},
            "tags": ["ignore:z1", "ignore:z2", "ignore:z3", "ignore:z4"],
            "bursts": [{"f": 40, "at": [46.2, 0.9, 5.3], "colors": ["#ffd94a", "#ff4f5a", "#ffffff"], "n": 20, "speed": 2.4, "size": 0.08}],
            "rim": {"from": [1, 0.5, 1], "color": "#ffd580", "i": 1.4},
        },
    )

    # === CUT 3 -> sunrise-street (Golden Dawn Cottages & Hero Shoulder Parade) ===
    # 26 (97.17-101.23s, 122f): "The next morning at sunrise, villagers pushed open their wooden doors and stepped into the amber light."
    sb.add_shot(
        "26",
        cut=True,
        set_name="sunrise-street",
        shot="wide",
        subject="two:elder1,mom",
        fov=54,
        fov_to=48,
        elevation=12,
        min_d=6.2,
        card="Golden Sunrise: Wooden cottage doors swing open as amazed villagers step onto porches into morning light",
        figs={
            "elder1": {"walk": {"via": [[-22.5, 0.0, 2.6], [-22.5, 0.0, 4.0]], "frames": [8, 92]}, "facing": -35, "look": [14.0, 1.8, 5.2]},
            "mom": {"walk": {"via": [[-13.5, 0.0, 2.6], [-13.5, 0.0, 4.0]], "frames": [12, 98]}, "facing": -35, "look": [14.0, 1.8, 5.2]},
            "vkid1": {"walk": {"via": [[-3.5, 0.0, 2.6], [-3.5, 0.0, 4.2]], "frames": [16, 102]}, "facing": -35, "look": [14.0, 1.8, 5.2]},
            "vkid2": {"at": [0.2, 0.0, 4.0], "facing": -45, "look": [14.0, 1.8, 5.2]},
            "vkid3": {"at": [3.5, 0.0, 4.0], "facing": -45, "look": [14.0, 1.8, 5.2]},
        },
        acts={
            "elder1": [{"kind": "expr", "f": 45, "expr": "shock", "len": 77}],
            "mom": [{"kind": "expr", "f": 50, "expr": "excited", "len": 72}],
            "vkid1": [{"kind": "wave", "f": 64, "len": 48}, {"kind": "expr", "f": 48, "expr": "happy", "len": 74}],
        },
        raw={
            "sunAim": {"az": 90, "el": 14},
            "doors": [
                {"at": [-23, 0, 1], "hinge": "-x", "opens": "-z", "open": [[0, 0], [28, 1]]},
                {"at": [-14, 0, 1], "hinge": "-x", "opens": "-z", "open": [[4, 0], [32, 1]]},
                {"at": [-4, 0, 1], "hinge": "-x", "opens": "-z", "open": [[8, 0], [36, 1]]},
            ],
        },
    )

    # 27 (101.23-105.37s, 124f): "Every villager stopped and stared down the road, watching a tall silhouette march home from the forest."
    sb.add_shot(
        "27",
        set_name="sunrise-street",
        shot="three_quarter",
        subject="two:golem,kid",
        fov=50,
        fov_to=44,
        elevation=8,
        azimuth=15,
        min_d=6.2,
        headroom=0.28,
        card="Golden Sunrise Reveal: Golem marches heroically up the road from the forest with Kid riding on his shoulder!",
        figs={
            "golem": {"walk": {"via": [[13.5, 0.0, 5.2], [7.5, 0.0, 5.2]], "frames": [6, 124]}, "facing": 40},
            "kid": {"walk": {"via": [[13.5, 0.0, 5.2], [7.5, 0.0, 5.2]], "frames": [6, 124]}, "facing": 40},
            "vkid1": {"walk": {"via": [[-3.5, 0.0, 4.2], [-4.5, 0.0, 4.2]], "frames": [0, 30]}, "facing": -55, "look": "golem"},
            "vkid2": {"at": [0.2, 0.0, 4.0], "facing": -55, "look": "golem"},
            "vkid3": {"at": [3.5, 0.0, 4.0], "facing": -55, "look": "golem"},
            "elder1": {"walk": {"via": [[-22.5, 0.0, 4.0], [-7.5, 0.0, 3.9]], "frames": [0, 100], "gait": "run"}, "facing": -55, "look": "golem"},
            "mom": {"walk": {"via": [[-13.5, 0.0, 4.0], [-6.0, 0.0, 3.8]], "frames": [0, 96]}, "facing": -55, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "sit", "f": -20, "len": 200},
                {"kind": "ride", "f": -20, "on": "golem", "side": "r", "len": 200},
                {"kind": "expr", "f": 0, "expr": "happy", "len": 124},
            ],
            "vkid1": [{"kind": "expr", "f": 0, "expr": "excited", "len": 124}],
        },
        props=[{"id": "kpoppy", "item": "poppy", "heldBy": "kid"}],
        raw={"sunAim": {"az": 90, "el": 14}, "tags": ["airborne:kid@0-end"]},
    )

    # 28 (105.37-111.23s, 176f): "Sitting proudly on the iron golem's shoulder with my poppy in hand, I was hated no more. Like and subscribe if you cheered too!"
    sb.add_shot(
        "28",
        set_name="sunrise-street",
        shot="three_quarter",
        subject="two:kid,golem",
        fov=50,
        fov_to=44,
        elevation=8,
        min_d=5.8,
        headroom=0.28,
        card="Wholesome Shoulder Finale: smiling green Kid with red poppy sitting happily on Golem shoulder waving to cheering kids & viewers!",
        figs={
            "golem": {"walk": {"via": [[7.5, 0.0, 5.2], [1.2, 0.0, 5.2]], "frames": [0, 156]}, "facing": 35, "look": "cam"},
            "kid": {"walk": {"via": [[7.5, 0.0, 5.2], [1.2, 0.0, 5.2]], "frames": [0, 156]}, "facing": 0, "look": "cam"},
            "vkid1": {"walk": {"via": [[-4.5, 0.0, 4.2], [-3.2, 0.0, 4.1]], "frames": [0, 60]}, "facing": -55, "look": "kid"},
            "vkid2": {"at": [0.2, 0.0, 3.6], "facing": -35, "look": "kid"},
            "vkid3": {"at": [3.5, 0.0, 3.6], "facing": 35, "look": "kid"},
            "elder1": {"at": [-7.5, 0.0, 3.9], "facing": -65, "look": "golem"},
            "mom": {"at": [-6.0, 0.0, 3.8], "facing": -60, "look": "golem"},
        },
        acts={
            "kid": [
                {"kind": "sit", "f": -20, "len": 240},
                {"kind": "ride", "f": -20, "on": "golem", "side": "r", "len": 240},
                {"kind": "expr", "f": 0, "expr": "happy_tears", "len": 60},
                {"kind": "expr", "f": 60, "expr": "happy", "len": 116},
            ],
            "vkid1": [{"kind": "wave", "f": 10, "len": 140}, {"kind": "expr", "f": 0, "expr": "happy", "len": 176}],
            "vkid2": [{"kind": "armsUp", "f": 20, "len": 120}, {"kind": "expr", "f": 0, "expr": "excited", "len": 176}],
            "vkid3": [{"kind": "wave", "f": 16, "len": 140}, {"kind": "expr", "f": 0, "expr": "happy", "len": 176}],
        },
        props=[{"id": "kpoppy", "item": "poppy", "heldBy": "kid"}],
        raw={
            "sunAim": {"az": 90, "el": 16},
            "tags": ["airborne:kid@0-end", "ignore:vkid1", "ignore:vkid2", "ignore:vkid3", "ignore:elder1", "ignore:mom"],
            "bursts": [{"f": 20, "at": [6.0, 2.5, 5.2], "colors": ["#ffd94a", "#ff4f5a", "#ffffff"], "n": 22, "speed": 2.8}],
        },
    )

    out_path = sb.write(proj_dir)
    print(f"wrote {out_path} (28 multi-zone shots, synced project.json 1=01..28)")


if __name__ == "__main__":
    main()
