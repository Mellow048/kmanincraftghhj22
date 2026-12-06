#!/usr/bin/env python3
"""
Remastered 20-shot Narration-Locked Choreography for InThisTownEveryPromiseTurnsYouToGlass.
Every spoken beat manifests visually in 3D + smooth continuous inOut camera arcs across full cue duration:
  - 01: Cyan glass spire flashes beside Maya on "@glass" + held light_blue_stained_glass
  - 02: Hero walks up under glowing BAKERY eaves to meet worried Maya
  - 03: Real 3D falling rain (storm) during the rain-night vow memory
  - 04: Maya hands red scarf item to Hero's wrist (@scarf) then steps under eaves + wipe to Scene B
  - 05: North deepslate gatehouse behind smug Marcus stepping in to block walking Hero + laughing crowd
  - 06: Marcus kicks mud burst directly across Hero's boots on "@kicking"
  - 07: Sweeping Dutch alley pan showing crowd staring at backed-up Hero
  - 08: Panicked lie closeup with crowd shock recoil on "@rolls"
  - 09: Marcus literally steps back jaw-dropped ("@stepped") while cyan frost cracks spiderweb under Hero
  - 10: Cyan chest ring bursts out from Hero's chest ("@freezing") before he bolts down the street
  - 11-18: Progressive 3D translucent crystal blocks (scene-c -> scene-c-shoes -> scene-c-sleeves) swallow
           Maya's shoes ("@shoes"), climb past her wool sleeves ("@sleeves"), pour real rain ("@rain"),
           hero kneels pressing hands onto crystal ("@pressing"), and swears before the whole gathered street
  - 19: Warm gold cracks + waves shatter crystal blocks -> golden mist -> Maya steps out catching Hero's sleeves
  - 20: Both walk home side-by-side down glowing lantern street watched by the town
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

GLASS_SHOES_CELLS = [[-1, 0, 0], [1, 0, 0], [0, 0, 1]]
GLASS_SLEEVES_CELLS = [
    [-2, 0, -1], [2, 0, -1], [-1, 1, -1], [0, 1, -1], [1, 1, -1],
    [-2, 1, -1], [2, 1, -1], [-1, 2, -1], [0, 2, -1], [1, 2, -1],
]


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town")

    a_door_raw = {"doors": [{"at": spots["a_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}]}

    # ==================== SCENE A: WARM BAKERY LANTERN COURTYARD (01-04) ====================

    # 01: HOOK RULE — Sweeping 3/4 onto Maya + crystal glass flashing beside porch on "@glass"
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="girl",
        shot="three_quarter",
        azimuth=18,
        azimuth_to=-24,
        card="Purpose=Instant visual premise: glass curse strikes Maya's porch on '@glass' | Size=3/4 sweep | Action=Maya walks forward holding blue glass unobstructed as crystal pillars rise",
        figs={
            "girl": {"walk": {"via": [[4.2, 0.0, 1.2], [4.0, 0.0, 1.6]], "start": 0, "speed": 0.07}, "facing": -18, "look": "cam"},
            "hero": {"at": [1.4, 0.0, 1.8], "facing": -58, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "talk", "f": 4, "len": 46}, {"kind": "expr", "f": "@glass", "expr": "worried"}],
            "hero": [{"kind": "doubleTake", "f": "@glass"}, {"kind": "expr", "f": "@glass", "expr": "shock"}],
        },
        raw={
            **a_door_raw,
            "held": {"girl": [{"f": 0, "item": "light_blue_stained_glass"}]},
            "waves": [{"cells": [[3, 0, 0], [5, 0, 0], [3, 1, 0], [5, 1, 0], [4, 2, 0]], "f0": "@glass", "f1": "@glass+20", "from": "air", "to": "scene-a-glass", "style": "ghost", "ghostColor": "#4de1ff", "ghostAlpha": 0.65}],
            "bursts": [{"f": "@glass", "at": [4.0, 1.1, 1.0], "colors": ["#6ee7ff", "#ffffff"], "n": 14}],
        },
    )

    # 02: BAKERY LANTERN MEET — Hero walks up under glowing BAKERY eaves to meet questioning Maya
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="two:hero,girl",
        shot="two_shot",
        fov=54,
        azimuth=16,
        azimuth_to=-18,
        card="Purpose=Show Bakery lantern setting & Hero approaching Maya | Size=2-Shot sweep | Action=Hero walks in beneath BAKERY facade as Maya steps close asking",
        figs={
            "hero": {"walk": {"via": [[1.4, 0.0, 1.8], [2.2, 0.0, 2.4]], "start": 0, "speed": 0.08}, "facing": 28, "look": "girl"},
            "girl": {"walk": {"via": [[4.0, 0.0, 1.6], [3.8, 0.0, 2.4]], "start": 4, "speed": 0.06}, "facing": -28, "look": "hero"},
        },
        acts={
            "girl": [{"kind": "talk", "f": "@asked", "len": 36}, {"kind": "expr", "f": 8, "expr": "worried"}],
            "hero": [{"kind": "nod", "f": "@asked+18", "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        raw={
            **a_door_raw,
            "held": {"girl": [{"f": 0, "item": "bread"}]},
            "texts": [{"at": [-3.5, 3.0, 1.0], "face": "+z", "text": "BAKERY", "color": "#ffd84d", "lights": [{"word": 0, "f": 6}]}],
        },
    )

    # 03: LAST RAIN VOW — Real 3D falling rain flashback as Hero swears loyalty solemnly
    sb.add_shot(
        "03",
        set_name="scene-a",
        subject="hero",
        shot="low_angle",
        azimuth=-28,
        azimuth_to=16,
        elevation=6,
        elevation_to=0,
        card="Purpose=Match 'last rain, I swore' with real 3D storm rain & oath gesture | Size=Low Angle sweep",
        figs={
            "hero": {"at": [2.2, 0.0, 2.4], "facing": 24, "look": "girl"},
            "girl": {"at": [3.8, 0.0, 2.4], "facing": -28, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": "@rain", "len": 46}, {"kind": "patChest", "f": "@swore", "len": 26}, {"kind": "expr", "f": "@swore", "expr": "determined"}],
            "girl": [{"kind": "nod", "f": "@swore+12", "n": 2}, {"kind": "expr", "f": 20, "expr": "happy"}],
        },
        raw={
            "storm": {"keys": [[0, 0.58], [45, 0.82], [95, 0.42]], "rain": 0.68},
            "flashback": [[4, 0.32], [85, 0.32], [110, 0.0]],
        },
    )

    # 04: SCARF LOOPED -> UNDER EAVES BEFORE SCENE CUT
    sb.add_shot(
        "04",
        set_name="scene-a",
        subject="girl",
        shot="ots_right",
        azimuth=-24,
        azimuth_to=16,
        card="Purpose=Visualize faded scarf hand-off + stepping under eaves | Size=OTS Right",
        figs={
            "girl": {"walk": {"via": [[3.8, 0.0, 2.4], [3.2, 0.0, 2.2], [4.2, 0.0, 1.4]], "start": 0, "speed": 0.07}, "facing": 36, "look": "hero"},
            "hero": {"at": [2.2, 0.0, 2.4], "facing": -32, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "present", "f": "@scarf", "len": 22, "target": [2.2, 1.0, 2.4]}, {"kind": "wave", "f": "@eaves", "len": 22}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "hero": [{"kind": "reach", "f": "@scarf", "target": [3.2, 1.0, 2.2], "len": 22}, {"kind": "expr", "f": "@scarf", "expr": "happy"}],
        },
        raw={
            "held": {"girl": [{"f": 0, "item": "red_wool"}], "hero": [{"f": "@scarf+10", "item": "red_wool"}]},
            "items": [{"item": "red_wool", "from": [3.2, 1.0, 2.2], "land": [2.2, 1.0, 2.4], "f": "@scarf", "dur": 10}],
            "glints": [{"actor": "hero", "f": "@scarf+10", "kind": "joy"}],
        },
    )

    # ==================== SCENE B: STORMY COBBLESTONE NORTH GATE (05-10) ====================

    # 05: MARCUS BLOCKS NORTH GATE — Hero walks up, Marcus strides into gatehouse gap, laughing square behind!
    sb.add_shot(
        "05",
        set_name="scene-b",
        cut=True,
        subject="rival",
        shot="low_angle",
        azimuth=28,
        azimuth_to=-18,
        card="Purpose=Hero physically blocked at arched North Gate while square laughs behind Marcus | Size=Low Angle sweep",
        figs={
            "rival": {"walk": {"via": [[0.2, 0.0, -0.6], [0.4, 0.0, 1.2]], "start": 0, "speed": 0.08}, "facing": 38, "look": "hero"},
            "hero": {"walk": {"via": [[-2.2, 0.0, 3.0], [-1.0, 0.0, 2.0]], "start": 4, "speed": 0.09}, "facing": -54, "look": "rival"},
            "friend": {"at": [2.0, 0.0, -0.2], "facing": 42, "look": "hero"},
            "npc1": {"at": [-0.8, 0.0, -1.2], "facing": -12, "look": "hero"},
        },
        acts={
            "rival": [{"kind": "armsCrossed", "f": "@blocked", "len": 46}, {"kind": "expr", "f": 8, "expr": "happy"}],
            "friend": [{"kind": "bounce", "f": "@laughing", "len": 32}, {"kind": "expr", "f": "@laughing", "expr": "excited"}],
            "npc1": [{"kind": "bounce", "f": "@laughing+4", "len": 28}, {"kind": "expr", "f": "@laughing", "expr": "excited"}],
            "hero": [{"kind": "expr", "f": 18, "expr": "worried"}],
        },
    )

    # 06: KICKING MUD ACROSS BOOTS — Marcus steps up, sneers, KICKS dirt burst onto Hero's boots!
    sb.add_shot(
        "06",
        set_name="scene-b",
        subject="hero",
        shot="ots_left",
        azimuth=-26,
        azimuth_to=12,
        elevation=10,
        elevation_to=4,
        card="Purpose=Literal kick + mud splat across Hero boots on '@kicking' | Size=OTS Left sweep",
        figs={
            "rival": {"walk": {"via": [[0.4, 0.0, 1.2], [0.0, 0.0, 1.5]], "start": 0, "speed": 0.06}, "facing": 62, "look": "hero"},
            "hero": {"at": [-1.0, 0.0, 2.0], "facing": -50, "look": "rival"},
            "friend": {"at": [2.0, 0.0, -0.2], "facing": 42, "look": "hero"},
            "npc1": {"at": [-0.8, 0.0, -1.2], "facing": -12, "look": "hero"},
        },
        acts={
            "rival": [{"kind": "point", "f": 12, "target": [-1.0, 1.3, 2.0], "len": 24}, {"kind": "kick", "f": "@kicking", "len": 18}, {"kind": "expr", "f": "@sneered", "expr": "angry"}],
            "hero": [{"kind": "headDrop", "f": "@kicking+6", "len": 24}, {"kind": "expr", "f": "@kicking", "expr": "worried"}],
        },
        raw={
            "bursts": [{"f": "@kicking+4", "at": [-0.9, 0.2, 1.9], "colors": ["#5c3a21", "#7a5230", "#3b2314"], "n": 22}],
        },
        shake=[["@kicking+4", 0.12], ["@kicking+14", 0.0]],
    )

    # 07: EVERY EYE LOCKED — Sweeping Dutch crowd pan around cornered Hero stepping back
    sb.add_shot(
        "07",
        set_name="scene-b",
        subject="hero",
        shot="dutch",
        azimuth=-28,
        azimuth_to=22,
        roll=-12,
        roll_to=8,
        card="Purpose=Show closing crowd eyes trapping Hero | Size=Dutch sweeping orbit",
        figs={
            "hero": {"walk": {"via": [[-1.0, 0.0, 2.0], [-1.4, 0.0, 2.4]], "start": 4, "speed": 0.06}, "facing": -36, "look": "cam"},
            "rival": {"at": [0.0, 0.0, 1.5], "facing": 52, "look": "hero"},
            "friend": {"at": [1.8, 0.0, 0.2], "facing": 45, "look": "hero"},
            "npc1": {"at": [-0.8, 0.0, -1.0], "facing": -10, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headShake", "f": 14}, {"kind": "expr", "f": "@locked", "expr": "worried"}],
            "rival": [{"kind": "expr", "f": 6, "expr": "angry"}],
        },
    )

    # 08: MAYA IS NOBODY — Tight face closeup sweep as Hero blurts lie loudly & throws dismissive shrug
    sb.add_shot(
        "08",
        set_name="scene-b",
        subject="face:hero",
        shot="face_closeup",
        azimuth=-20,
        azimuth_to=18,
        card="Purpose=Moment of loud verbal betrayal | Size=Face CU 38-deg continuous sweep",
        figs={
            "hero": {"at": [-1.4, 0.0, 2.4], "facing": -28, "look": "cam"},
            "rival": {"at": [0.0, 0.0, 1.5], "facing": 52, "look": "hero"},
            "friend": {"at": [1.8, 0.0, 0.2], "facing": 45, "look": "hero"},
            "npc1": {"at": [-0.8, 0.0, -1.0], "facing": -10, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 56}, {"kind": "shrug", "f": "@nobody"}, {"kind": "expr", "f": "@nobody", "expr": "angry"}],
            "rival": [{"kind": "expr", "f": "@rolls", "expr": "shock"}],
        },
        shake=[["@nobody", 0.14], ["@nobody+14", 0.0]],
    )

    # 09: SILENCE + MARCUS STEPPED BACK OPEN-MOUTHED — Marcus walks backwards shocked while frost cracks!
    bfx_b, oln_b = ShotBuilder.floor_crack(-2, 1, 0, 3, f=14, color="#6ee7ff")
    sb.add_shot(
        "09",
        set_name="scene-b",
        subject="two:hero,rival",
        shot="two_shot",
        fov=54,
        elevation=24,
        elevation_to=12,
        azimuth=24,
        azimuth_to=-20,
        card="Purpose=Crowd recoil + frost crack curse firing on cobblestones | Size=High-to-mid 2-shot sweep",
        figs={
            "hero": {"at": [-1.4, 0.0, 2.4], "facing": -40, "look": "rival"},
            "rival": {"walk": {"via": [[0.0, 0.0, 1.5], [1.4, 0.0, 2.2]], "start": 34, "speed": 0.08}, "facing": 55, "look": "hero"},
            "friend": {"at": [2.2, 0.0, 0.2], "facing": 45, "look": "hero"},
            "npc1": {"at": [-0.8, 0.0, -1.0], "facing": -10, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headGrab", "f": 24, "len": 32}, {"kind": "expr", "f": 8, "expr": "shock"}],
            "rival": [{"kind": "doubleTake", "f": 18}, {"kind": "expr", "f": "@stepped", "expr": "shock"}],
            "friend": [{"kind": "expr", "f": 18, "expr": "worried"}],
            "npc1": [{"kind": "expr", "f": 18, "expr": "shock"}],
        },
        raw={"blockfx": bfx_b, "outlines": oln_b, "tags": ["backstep:rival"]},
    )

    # 10: FREEZING RING IN CHEST -> SPRINT BACK + WHIP-OUT LEFT (-3, 2)
    sb.add_shot(
        "10",
        set_name="scene-b",
        subject="hero",
        shot="lead_front",
        azimuth=20,
        azimuth_to=-20,
        fov=44,
        fov_to=56,
        card="Purpose=Visualize chest frost pulse & frantic flight sprint down gate street | Size=Lead Front wide sweep",
        figs={
            "hero": {"walk": {"via": [[-1.4, 0.0, 2.4], [-2.2, 0.0, 3.8]], "start": 28, "speed": 0.12}, "facing": 18, "look": "cam"},
            "rival": {"at": [1.4, 0.0, 2.2], "facing": 55, "look": "hero"},
            "friend": {"at": [2.2, 0.0, 0.2], "facing": 45, "look": "hero"},
            "npc1": {"at": [-0.8, 0.0, -1.0], "facing": -10, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "patChest", "f": "@freezing", "len": 22}, {"kind": "crouch", "f": "@dropped", "len": 20}, {"kind": "expr", "f": 4, "expr": "shock"}],
        },
        raw={
            "bursts": [{"f": "@freezing", "at": [-1.4, 1.15, 2.4], "colors": ["#6ee7ff", "#bff8ff", "#ffffff"], "n": 24}],
            "glints": [{"actor": "hero", "f": "@freezing", "kind": "hurt"}],
        },
        speedlines={"style": "radial", "amt": 0.65},
    )

    # ==================== SCENE C: FROSTED BAKERY OVERLOOK CRYSTAL CLIMAX (11-19) ====================

    # 11: BLUE CRYSTAL SWALLOWS HER SHOES — Waves pop real translucent glass around Maya's feet!
    bfx_c1, oln_c1 = ShotBuilder.floor_crack(-1, 0, 1, 2, f=4, color="#5ce1ff")
    sb.add_shot(
        "11",
        set_name="scene-c",
        cut=True,
        subject="girl",
        shot="low_angle",
        azimuth=16,
        azimuth_to=-22,
        card="Purpose=Literally freeze crystal around Maya's shoes on '@shoes' | Size=Low Angle 38-deg sweep",
        figs={
            "girl": {"at": spots["c_girl"], "facing": -18, "look": "hero"},
            "hero": {"walk": {"via": [[-2.6, 0.0, 3.0], [-1.3, 0.0, 1.8]], "start": 4, "speed": 0.12}, "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "lookHands", "f": "@moved", "len": 32}, {"kind": "expr", "f": "@shoes", "expr": "shock"}],
            "hero": [{"kind": "doubleTake", "f": "@shoes"}, {"kind": "expr", "f": "@shoes", "expr": "shock"}],
        },
        raw={
            "blockfx": bfx_c1,
            "outlines": oln_c1,
            "waves": [{"cells": GLASS_SHOES_CELLS, "f0": "@shoes", "f1": "@shoes+22", "from": "air", "to": "scene-c-shoes"}],
            "bursts": [{"f": "@shoes", "at": [0.5, 0.3, 0.6], "colors": ["#6ee7ff", "#ffffff"], "n": 16}],
        },
    )

    # 12: SHAKING HER HEAD, WAVING ME AWAY — Maya rooted in shoe crystal waves Hero back
    sb.add_shot(
        "12",
        set_name="scene-c-shoes",
        subject="girl",
        shot="reaction_closeup",
        azimuth=12,
        azimuth_to=-26,
        card="Purpose=Heroic selflessness: shoe-trapped Maya shaking head & waving away | Size=Reaction CU 38-deg sweep",
        figs={
            "girl": {"at": spots["c_girl"], "facing": -18, "look": "hero"},
            "hero": {"walk": {"via": [[-1.3, 0.0, 1.8], [-1.2, 0.0, 1.8]], "start": 10, "speed": 0.04}, "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "headShake", "f": "@shaking"}, {"kind": "wave", "f": "@wave", "len": 28}, {"kind": "expr", "f": 4, "expr": "sad"}],
            "hero": [{"kind": "reach", "f": "@wave", "target": spots["c_girl"], "len": 24}, {"kind": "expr", "f": 10, "expr": "worried"}],
        },
    )

    # 13: SHOUTED AT THE RAIN — Real 3D falling rain pours as Hero screams skyward in Dolly Zoom
    sb.add_shot(
        "13",
        set_name="scene-c-shoes",
        subject="hero",
        shot="dolly_zoom",
        azimuth=24,
        azimuth_to=-16,
        fov=56,
        fov_to=34,
        card="Purpose=Match 'shouted at the rain' with real pouring 3D storm | Size=Dolly Zoom 40-deg sweep",
        figs={
            "hero": {"at": [-1.2, 0.0, 1.8], "facing": -42, "look": "lookUp"},
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "armsUp", "f": "@shouted", "len": 28}, {"kind": "headGrab", "f": "@rain+10", "len": 28}, {"kind": "expr", "f": 4, "expr": "angry"}],
            "girl": [{"kind": "expr", "f": 6, "expr": "sad"}],
        },
        raw={"storm": {"keys": [[0, 0.72], [45, 0.90]], "rain": 0.78}},
        shake=[["@shouted", 0.14], ["@shouted+16", 0.0]],
    )

    # 14: FROSTED GLASS CREPT PAST WOOL SLEEVES — Towering translucent ice spires shoot up beside Maya's arms!
    bfx_c2, oln_c2 = ShotBuilder.floor_crack(-2, -1, 2, 3, f=4, color="#38d9ff")
    sb.add_shot(
        "14",
        set_name="scene-c-shoes",
        subject="girl",
        shot="high_angle",
        elevation=22,
        elevation_to=12,
        azimuth=18,
        azimuth_to=-24,
        card="Purpose=Frost literally climbs past Maya's wool sleeves via wave blocks + tink glints | Size=High Angle crane sweep",
        figs={
            "girl": {"at": spots["c_girl"], "facing": -18, "look": "hero"},
            "hero": {"at": [-1.2, 0.0, 1.8], "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": 6, "expr": "sad"}],
            "hero": [{"kind": "kneel", "f": 24, "len": 60}, {"kind": "expr", "f": 10, "expr": "sad"}],
        },
        raw={
            "blockfx": bfx_c2,
            "outlines": oln_c2,
            "waves": [{"cells": GLASS_SLEEVES_CELLS, "f0": "@sleeves", "f1": "@crystal+12", "from": "air", "to": "scene-c-sleeves"}],
            "glints": [{"actor": "girl", "f": "@crystal", "kind": "tink"}],
            "bursts": [{"f": "@sleeves", "at": [0.5, 1.2, 0.4], "colors": ["#9ff4ff", "#ffffff"], "n": 18}],
        },
    )

    # 15: RULE MEASURED CLEANLY — Continuous 3/4 orbit as Hero steps right up beside glass-framed Maya
    sb.add_shot(
        "15",
        set_name="scene-c-sleeves",
        subject="girl",
        shot="three_quarter",
        azimuth=18,
        azimuth_to=-24,
        elevation=10,
        elevation_to=2,
        card="Purpose=Intimate stake escalation beneath cyan crystal arch | Size=3/4 42-deg continuous orbit",
        figs={
            "girl": {"at": spots["c_girl"], "facing": -18, "look": "hero"},
            "hero": {"walk": {"via": [[-1.2, 0.0, 1.8], [-1.1, 0.0, 1.8]], "start": 0, "speed": 0.05}, "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": 4, "expr": "sad"}],
            "hero": [{"kind": "talk", "f": "@shook", "len": 32}, {"kind": "expr", "f": 6, "expr": "worried"}],
        },
        raw={"soulFlames": [{"actor": "girl", "color": "#6ce6ff", "offset": [0, 0.4, 0.34]}]},
    )

    # 16: DO NOT TOUCH FROST — Over-Hero-shoulder onto shivering Maya warning Hero as crystal sparks
    sb.add_shot(
        "16",
        set_name="scene-c-sleeves",
        subject="girl",
        shot="over_shoulder",
        azimuth=34,
        azimuth_to=8,
        card="Purpose=Show fragile ice barrier danger between their hands | Size=OTS continuous arc",
        figs={
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
            "hero": {"at": [-1.1, 0.0, 1.8], "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "talk", "f": 4, "len": 46}, {"kind": "headShake", "f": "@touch"}, {"kind": "expr", "f": 8, "expr": "sad"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "sad"}],
        },
        raw={"outlines": [{"from": [0, 0, 1], "to": [1, 1, 2], "color": "#6ee7ff", "f": "@splinter", "width": 0.05}]},
    )

    # 17: PRESSING BOTH BARE HANDS ON CRYSTAL — Hero steps right to crystal edge pressing palms onto blue barrier!
    sb.add_shot(
        "17",
        set_name="scene-c-sleeves",
        subject="hero",
        shot="ots_right",
        azimuth=-32,
        azimuth_to=4,
        card="Purpose=Hero physically touches freezing crystal on '@pressing' | Size=OTS Right 36-deg sweep",
        figs={
            "hero": {"walk": {"via": [[-1.1, 0.0, 1.8], [-0.6, 0.0, 1.5]], "start": 0, "speed": 0.06}, "facing": -55, "look": "girl"},
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "press", "f": "@pressing", "target": [0.3, 0.85, 1.4], "len": 46}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "girl": [{"kind": "expr", "f": 24, "expr": "shock"}],
        },
        raw={
            "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ffd86b", "yOffset": 0.72}],
            "bursts": [{"f": "@pressing", "at": [0.3, 0.85, 1.4], "colors": ["#6ee7ff", "#ffd86b", "#ffffff"], "n": 18}],
        },
    )

    # 18: SWORE BEFORE THE WHOLE STREET — Pull wide to show Rival, Friend & Townsfolk gathered witnessing Hero's oath!
    sb.add_shot(
        "18",
        set_name="scene-c-sleeves",
        subject="two:hero,girl",
        shot="two_shot",
        fov=58,
        azimuth=-18,
        azimuth_to=16,
        elevation=14,
        elevation_to=8,
        card="Purpose=Visualize Hero swearing BEFORE THE WHOLE STREET — townsfolk gathered around | Size=Wide 2-shot sweep",
        figs={
            "hero": {"at": [-1.0, 0.0, 1.4], "facing": 24, "look": "cam"},
            "girl": {"at": spots["c_girl"], "facing": 18, "look": "hero"},
            "rival": {"at": [3.0, 0.0, 1.6], "facing": -45, "look": "hero"},
            "friend": {"at": [-2.8, 0.0, 1.6], "facing": 45, "look": "hero"},
            "npc1": {"at": [2.4, 0.0, 0.2], "facing": -25, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "armsUp", "f": "@swore", "len": 30}, {"kind": "talk", "f": "@street", "len": 34}, {"kind": "expr", "f": 4, "expr": "angry"}],
            "girl": [{"kind": "expr", "f": "@street", "expr": "happy"}],
            "rival": [{"kind": "doubleTake", "f": "@street"}],
        },
        raw={
            "cracks": [{"face": "+z", "from": spots["c_wall"], "len": 2, "at": [8, 38], "color": "#ffd86b"}],
            "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ffe27a", "yOffset": 0.75}],
        },
        shake=[["@swore", 0.16], ["@swore+12", 0.0]],
    )

    # 19: WARM CRACKS SHATTER BLUE GLASS -> GOLDEN MIST -> CATCHES SLEEVES
    sb.add_shot(
        "19",
        set_name="scene-c-sleeves",
        subject="girl",
        shot="low_angle",
        azimuth=28,
        azimuth_to=-18,
        card="Purpose=Shining liberation: crystal prison explodes into gold dust & Maya steps out grabbing Hero | Size=Low Angle 46-deg sweep",
        figs={
            "girl": {"walk": {"via": [spots["c_girl"], [0.1, 0.0, 1.2]], "start": 24, "speed": 0.08}, "facing": -16, "look": "hero"},
            "hero": {"at": [-0.9, 0.0, 1.4], "facing": -45, "look": "girl"},
            "rival": {"at": [3.0, 0.0, 1.6], "facing": -45, "look": "girl"},
            "friend": {"at": [-2.8, 0.0, 1.6], "facing": 45, "look": "girl"},
            "npc1": {"at": [2.4, 0.0, 0.2], "facing": -25, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "reach", "f": "@caught", "target": [-0.9, 1.0, 1.4], "len": 34}, {"kind": "expr", "f": 6, "expr": "excited"}],
            "hero": [{"kind": "reach", "f": "@caught", "target": [0.1, 1.0, 1.2], "len": 34}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "rival": [{"kind": "nod", "f": "@caught", "n": 2}],
        },
        raw={
            "cracks": [{"face": "+z", "from": spots["c_wall"], "len": 3, "at": [4, 24], "color": "#ffd86b"}],
            "waves": [{"cells": GLASS_SHOES_CELLS + GLASS_SLEEVES_CELLS, "f0": "@warm", "f1": "@bursting+8", "from": "scene-c-sleeves", "to": "air"}],
            "bursts": [{"f": "@bursting", "at": [0.4, 1.0, 0.6], "colors": ["#ffd86b", "#ffaa2b", "#ffffff"], "n": 24}],
            "glints": [{"actor": "girl", "f": "@caught", "kind": "joy"}],
        },
    )

    # 20: WALKING HOME SIDE BY SIDE WATCHED BY TOWN — Both walk down lantern courtyard while town watches warmly!
    sb.add_shot(
        "20",
        set_name="scene-a",
        cut=True,
        subject="two:hero,girl",
        shot="lead_front",
        fov=54,
        azimuth=-22,
        azimuth_to=18,
        card="Purpose=True visual resolution matching narration: Hero & Maya literally walk side-by-side under lanterns watched by town",
        figs={
            "girl": {"walk": {"via": [[3.8, 0.0, 1.0], [2.2, 0.0, 2.8]], "start": 0, "speed": 0.07}, "facing": 8, "look": "cam"},
            "hero": {"walk": {"via": [[2.8, 0.0, 1.0], [1.2, 0.0, 2.8]], "start": 0, "speed": 0.07}, "facing": -12, "look": "cam"},
            "rival": {"at": [-2.4, 0.0, 1.2], "facing": -45, "look": "hero"},
            "friend": {"at": [-3.6, 0.0, 1.8], "facing": -40, "look": "hero"},
            "npc1": {"at": [-1.2, 0.0, 1.6], "facing": -35, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "wave", "f": "@walking", "len": 28}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": "@side", "n": 2}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "npc1": [{"kind": "nod", "f": "@side", "n": 2}, {"kind": "expr", "f": 6, "expr": "happy"}],
        },
        raw=a_door_raw,
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    main()
