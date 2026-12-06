#!/usr/bin/env python3
"""
20-shot Shot-Card Choreography for InThisTownEveryPromiseTurnsYouToGlass.
Enforces:
  - 0-8s fast conflict hook (no 30s exposition!)
  - Isolated 3D scenes connected by intentional oak-pillar whip-wipe cuts
  - Persistent cast inside every scene
  - Shot Cards with >=12 distinct 3D camera languages (zero consecutive duplicate presets, zero 2D flat side spam)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town")

    a_door_raw = {"doors": [{"at": spots["a_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}]}

    # ==================== SCENE A: WARM BAKERY LANTERN COURTYARD (01-04) ====================

    # 01: HOOK RULE — Instant tight 3/4 face closeup on Maya (wide/itt_girl) under glowing lantern
    sb.add_shot(
        "01",
        set_name="scene-a",
        subject="girl",
        shot="face_closeup",
        azimuth=-8,
        azimuth_to=-2,
        card="Purpose=Instant curse rule hook on Maya face | Size=MCU face_closeup | Angle=eye-level -8->-2 | Continuity=Girl right, Hero front-left",
        figs={
            "girl": {"at": spots["a_seat"], "facing": 22, "look": "cam"},
            "hero": {"at": spots["a_hero"], "facing": -68, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "talk", "f": 2, "len": 50}, {"kind": "expr", "f": 4, "expr": "nervous"}],
            "hero": [{"kind": "nod", "f": 26, "n": 2}],
        },
        raw=a_door_raw,
    )

    # 02: PERSONAL BOND — Over-Hero-shoulder 3/4 view onto seated Maya smiling on clean porch pad
    sb.add_shot(
        "02",
        set_name="scene-a",
        subject="girl",
        shot="three_quarter",
        azimuth=24,
        azimuth_to=16,
        card="Purpose=Establish warm bond with Maya before betrayal | Size=MS 3/4 | Continuity=Hero left, Maya seated clear of backrest",
        figs={
            "girl": {"at": spots["a_seat"], "facing": 22, "look": "hero"},
            "hero": {"at": spots["a_hero"], "facing": -68, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 110}, {"kind": "expr", "f": 8, "expr": "smile"}, {"kind": "talk", "f": 18, "len": 40}],
            "hero": [{"kind": "expr", "f": 14, "expr": "relief"}],
        },
    )

    # 03: THE VOW MEMORY — Off-axis over_shoulder from front-left onto Maya (zero line-of-sight block!)
    sb.add_shot(
        "03",
        set_name="scene-a",
        subject="girl",
        shot="over_shoulder",
        azimuth=-24,
        azimuth_to=-16,
        card="Purpose=Intimate vow memory inside Scene A | Size=OTS Tight | Angle=off-axis clear of Hero | Continuity=Hero left, Maya center-right",
        figs={
            "girl": {"at": spots["a_seat"], "facing": 22, "look": "hero"},
            "hero": {"at": spots["a_hero"], "facing": -68, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 110}, {"kind": "expr", "f": 6, "expr": "grin"}, {"kind": "nod", "f": 30, "n": 2}],
            "hero": [{"kind": "talk", "f": 6, "len": 46}, {"kind": "reach", "f": 18, "target": spots["a_seat"], "len": 28}],
        },
    )

    # 04: SEALING THE VOW -> WOOD-PILLAR WHIP-WIPE OUT LEFT PAST (0, 2) TO SCENE B
    sb.add_shot(
        "04",
        set_name="scene-a",
        subject="hero",
        shot="ots_right",
        azimuth=-16,
        azimuth_to=-24,
        wipe_out=True,
        wipe_az_out=-108,
        card="Purpose=Reverse coverage on Hero vow then whip-wipe across oak beam (0,2) | Size=OTS Reverse | Continuity=matches reverse eye-line",
        figs={
            "hero": {"at": [2.0, 0.0, 1.8], "facing": -50, "look": "girl"},
            "girl": {"at": spots["a_seat"], "facing": 22, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "determined"}, {"kind": "reach", "f": 16, "target": spots["a_seat"], "len": 26}],
            "girl": [{"kind": "sit", "f": 0, "len": 110}, {"kind": "reach", "f": 18, "target": [2.0, 0.8, 1.8], "len": 26}],
        },
    )

    # ==================== SCENE B: STORMY COBBLESTONE NORTH GATE (05-10) ====================

    # 05: RIVAL BLOCKS GATE — Wipe-in across (3, 2) onto Low Angle menacing Marcus + persistent crowd
    sb.add_shot(
        "05",
        set_name="scene-b",
        cut=True,
        wipe_in=True,
        wipe_az_in=112,
        subject="rival",
        shot="low_angle",
        azimuth=14,
        azimuth_to=4,
        card="Purpose=Power imbalance at Storm Gate via wipe-in | Size=Low Angle | Continuity=Persistent 4-cast (rival/friend/npc1/hero) in Scene B",
        figs={
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "hero": {"at": spots["b_hero"], "facing": -50, "look": "rival"},
            "friend": {"at": spots["b_friend"], "facing": 52, "look": "hero"},
            "npc1": {"at": spots["b_npc1"], "facing": 12, "look": "hero"},
        },
        acts={
            "rival": [{"kind": "armsCrossed", "f": 6, "len": 56}, {"kind": "expr", "f": 8, "expr": "smug"}],
            "friend": [{"kind": "expr", "f": 12, "expr": "laugh"}, {"kind": "talk", "f": 14, "len": 40}],
            "hero": [{"kind": "expr", "f": 16, "expr": "nervous"}],
        },
    )

    # 06: MUD & MOCKERY — Tight OTS Left past Marcus's intimidating shoulder onto Hero
    sb.add_shot(
        "06",
        set_name="scene-b",
        subject="hero",
        shot="ots_left",
        azimuth=-14,
        azimuth_to=-8,
        elevation=7,
        card="Purpose=Social pressure trapping Hero behind Rival shoulder | Size=OTS Left | Angle=slight +7 down | Continuity=crowd stays present",
        figs={
            "hero": {"at": spots["b_hero"], "facing": -50, "look": "rival"},
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "friend": {"at": spots["b_friend"], "facing": 52, "look": "hero"},
            "npc1": {"at": spots["b_npc1"], "facing": 12, "look": "hero"},
        },
        acts={
            "rival": [{"kind": "point", "f": 10, "target": spots["b_hero"], "len": 30}, {"kind": "expr", "f": 8, "expr": "slygrin"}],
            "hero": [{"kind": "headDrop", "f": 18, "len": 24}],
            "friend": [{"kind": "expr", "f": 10, "expr": "grin"}],
        },
    )

    # 07: PANIC PARALYSIS — Dutch tilt (-14->-18 deg) closing onto Hero trembling under stare
    sb.add_shot(
        "07",
        set_name="scene-b",
        subject="hero",
        shot="dutch",
        roll=-14,
        roll_to=-18,
        card="Purpose=Psychological suffocation & panic | Size=MCU Dutch | Angle=-14->-18 deg tilt | Emotion=cornered cowardice",
        figs={
            "hero": {"at": spots["b_hero"], "facing": -40, "look": "cam"},
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "friend": {"at": spots["b_friend"], "facing": 52, "look": "hero"},
            "npc1": {"at": spots["b_npc1"], "facing": 12, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headShake", "f": 12}, {"kind": "expr", "f": 6, "expr": "fear"}],
            "rival": [{"kind": "expr", "f": 4, "expr": "smug"}],
        },
    )

    # 08: THE CRUEL LIE — Extreme Close-Up on Hero's guilty eye + micro-shake when betrayal speaks
    sb.add_shot(
        "08",
        set_name="scene-b",
        subject="face:hero",
        shot="ecu_eye",
        azimuth=-12,
        azimuth_to=4,
        card="Purpose=Maximize guilt as lie escapes Hero | Size=ECU Eye | Emotion=dread & self-betrayal",
        figs={
            "hero": {"at": spots["b_hero"], "facing": -32, "look": "cam"},
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "friend": {"at": spots["b_friend"], "facing": 52, "look": "hero"},
            "npc1": {"at": spots["b_npc1"], "facing": 12, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 48}, {"kind": "expr", "f": 8, "expr": "pained"}],
            "rival": [{"kind": "expr", "f": 38, "expr": "shock"}],
        },
        shake=[[34, 0.16], [52, 0.0]],
    )

    # 09: COLD CURSE TRIGGER — High Angle looking down as crowd recoils & frost flickers on cobbles
    bfx_b, oln_b = ShotBuilder.floor_crack(-2, 0, 1, 2, f=16, color="#6ee7ff")
    sb.add_shot(
        "09",
        set_name="scene-b",
        subject="two:hero,rival",
        shot="high_angle",
        elevation=30,
        elevation_to=34,
        card="Purpose=Isolate Hero & reveal eerie frost onset | Size=High Angle 30->34 deg | Composition=cold blue floor cracks beneath feet",
        figs={
            "hero": {"at": spots["b_hero"], "facing": -40, "look": "rival"},
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "friend": {"at": spots["b_friend"], "facing": 52, "look": "hero"},
            "npc1": {"at": spots["b_npc1"], "facing": 12, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 8, "expr": "shock"}, {"kind": "headGrab", "f": 18, "len": 32}],
            "rival": [{"kind": "doubleTake", "f": 10}, {"kind": "expr", "f": 12, "expr": "shock"}],
            "friend": [{"kind": "expr", "f": 12, "expr": "fear"}],
            "npc1": [{"kind": "expr", "f": 14, "expr": "nervous"}],
        },
        raw={"blockfx": bfx_b, "outlines": oln_b},
    )

    # 10: FRANTIC FLIGHT -> WHIP-WIPE LEFT PAST (-3, 2) INTO FROSTED BAKERY AWNING
    sb.add_shot(
        "10",
        set_name="scene-b",
        subject="hero",
        shot="lead_front",
        azimuth=8,
        azimuth_to=-8,
        wipe_out=True,
        wipe_az_out=-108,
        card="Purpose=Urgent kinetic sprint & whip-out across left beam (-3,2) | Size=Lead Front tracking sprint",
        figs={
            "hero": {"walk": {"via": [spots["b_hero"], [-1.6, 0.0, 3.6]], "start": 4, "speed": 0.12}, "facing": 16, "look": "cam"},
            "rival": {"at": spots["b_rival"], "facing": 45, "look": "hero"},
            "friend": {"at": spots["b_friend"], "facing": 52, "look": "hero"},
            "npc1": {"at": spots["b_npc1"], "facing": 12, "look": "hero"},
        },
        acts={"hero": [{"kind": "expr", "f": 4, "expr": "terror"}]},
        speedlines={"style": "radial", "amt": 0.65},
    )

    # ==================== SCENE C: FROSTED BAKERY OVERLOOK (11-19) ====================

    # 11: HORROR REVEAL — Wipe-in across (2, 2) -> Low Angle push onto Maya frozen to bench in blue crystal
    bfx_c1, oln_c1 = ShotBuilder.floor_crack(-1, 0, 2, 2, f=4, color="#5ce1ff")
    sb.add_shot(
        "11",
        set_name="scene-c",
        cut=True,
        wipe_in=True,
        wipe_az_in=52,
        subject="girl",
        shot="low_angle",
        azimuth=24,
        azimuth_to=12,
        card="Purpose=Shock discovery of crystal-locked Maya | Size=Low Angle push | Continuity=Scene C isolated overlook with Hero entering front-left",
        figs={
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
            "hero": {"walk": {"via": [[-2.6, 0.0, 3.0], spots["c_hero"]], "start": 4, "speed": 0.12}, "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 115}, {"kind": "expr", "f": 6, "expr": "pained"}],
            "hero": [{"kind": "expr", "f": 18, "expr": "shock"}],
        },
        raw={"blockfx": bfx_c1, "outlines": oln_c1},
    )

    # 12: BRAVE GOODBYE WAVE — Tight reaction close-up on Maya shaking her head sorrowfully
    sb.add_shot(
        "12",
        set_name="scene-c",
        subject="girl",
        shot="reaction_closeup",
        azimuth=28,
        azimuth_to=18,
        card="Purpose=Empathy peak seeing Maya try to protect Hero | Size=CU reaction | Continuity=keep Hero off-axis left",
        figs={
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
            "hero": {"at": spots["c_hero"], "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 115}, {"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headShake", "f": 14}, {"kind": "wave", "f": 28, "len": 30}],
            "hero": [{"kind": "expr", "f": 10, "expr": "terror"}],
        },
    )

    # 13: VERTIGO GUILT REALIZATION — Dolly Zoom push on Hero screaming at the rain
    sb.add_shot(
        "13",
        set_name="scene-c",
        subject="hero",
        shot="dolly_zoom",
        azimuth=26,
        azimuth_to=16,
        card="Purpose=Crushing internal collapse | Size=Dolly Zoom fov 58->30 | Emotion=desperation & denial",
        figs={
            "hero": {"at": spots["c_hero"], "facing": -55, "look": "cam"},
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headGrab", "f": 6, "len": 36}, {"kind": "expr", "f": 4, "expr": "angry"}],
            "girl": [{"kind": "sit", "f": 0, "len": 115}, {"kind": "expr", "f": 6, "expr": "sad"}],
        },
        shake=[[12, 0.14], [32, 0.0]],
    )

    # 14: CREEPING FROST — High Angle overhead showing cyan frost spiderweb engulfing Maya's platform
    bfx_c2, oln_c2 = ShotBuilder.floor_crack(-2, -1, 2, 3, f=4, color="#38d9ff")
    sb.add_shot(
        "14",
        set_name="scene-c",
        subject="girl",
        shot="high_angle",
        elevation=30,
        elevation_to=26,
        card="Purpose=Visual stakes showing crystal cage spreading across overlook | Size=High Angle | Composition=glowing cyan cracks below Girl",
        figs={
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
            "hero": {"at": [-0.9, 0.0, 1.3], "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 115}, {"kind": "expr", "f": 6, "expr": "cry"}],
            "hero": [{"kind": "kneel", "f": 24, "len": 80}, {"kind": "expr", "f": 10, "expr": "cry"}],
        },
        raw={
            "blockfx": bfx_c2,
            "outlines": oln_c2,
            "soulFlames": [{"actor": "girl", "color": "#4de1ff", "offset": [0, 0.25, 0.34]}],
        },
    )

    # ==================== EMOTIONAL CLIMAX UNDER in_this_town_sad.m4a (15-18, ~23s) ====================

    # 15: SAD MUSIC BEGINS — Slow intimate 3/4 glide as Hero kneels beside crystallized Maya
    sb.add_shot(
        "15",
        set_name="scene-c",
        subject="girl",
        shot="three_quarter",
        blend=0.35,
        azimuth=32,
        azimuth_to=20,
        elevation=4,
        card="Purpose=Transition to raw stillness as sad music enters | Size=MS 3/4 | Motion=gentle intimate glide",
        figs={
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
            "hero": {"at": [-0.8, 0.0, 1.2], "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 115}, {"kind": "expr", "f": 4, "expr": "sad"}],
            "hero": [{"kind": "kneel", "f": 0, "len": 115}, {"kind": "expr", "f": 6, "expr": "worried"}],
        },
        raw={"soulFlames": [{"actor": "girl", "color": "#6ce6ff", "offset": [0, 0.25, 0.34]}]},
    )

    # 16: MAYA'S WARNING — Over-Hero's-lowered-shoulder close-up on Maya's tearful lips
    sb.add_shot(
        "16",
        set_name="scene-c",
        subject="girl",
        shot="over_shoulder",
        azimuth=28,
        azimuth_to=20,
        card="Purpose=Intimate tearful warning | Size=CU Over-Shoulder | Continuity=Hero shoulder bottom-left foreground",
        figs={
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
            "hero": {"at": [-0.8, 0.0, 1.2], "facing": -55, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "sit", "f": 0, "len": 115}, {"kind": "talk", "f": 4, "len": 46}, {"kind": "expr", "f": 8, "expr": "cry"}],
            "hero": [{"kind": "kneel", "f": 0, "len": 115}, {"kind": "expr", "f": 6, "expr": "cry"}],
        },
    )

    # 17: LET IT CUT ME THEN — Reverse OTS onto Hero pressing bare palms onto crystal barrier
    sb.add_shot(
        "17",
        set_name="scene-c",
        subject="hero",
        shot="ots_right",
        azimuth=-24,
        azimuth_to=-16,
        card="Purpose=Selfless sacrifice pressing palms to glass | Size=OTS Right onto Hero | Emotion=love overcoming fear",
        figs={
            "hero": {"at": [-0.8, 0.0, 1.2], "facing": -55, "look": "girl"},
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 0, "len": 115}, {"kind": "reach", "f": 10, "target": spots["c_girl"], "len": 56}, {"kind": "expr", "f": 6, "expr": "cry"}],
            "girl": [{"kind": "sit", "f": 0, "len": 115}, {"kind": "expr", "f": 28, "expr": "shock"}],
        },
        raw={"tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ffd86b", "yOffset": 0.68}]},
    )

    # 18: THE TRUE VOW — Dutch recovery (8->0 deg tilt) onto Hero's fierce oath + crack on wall behind Maya
    sb.add_shot(
        "18",
        set_name="scene-c",
        subject="hero",
        shot="dutch",
        azimuth=-8,
        azimuth_to=4,
        fov=46,
        roll=8,
        roll_to=0,
        card="Purpose=Horizon levels from tilted dread to moral courage | Size=MCU Dutch-to-level | Continuity=Hero face clear front, Maya + tether right",
        figs={
            "hero": {"at": [-0.8, 0.0, 1.2], "facing": -22, "look": "cam"},
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 50}, {"kind": "expr", "f": 6, "expr": "angry"}],
            "girl": [{"kind": "sit", "f": 0, "len": 115}, {"kind": "expr", "f": 30, "expr": "happy"}],
        },
        raw={
            "cracks": [{"face": "+z", "from": spots["c_wall"], "len": 2, "at": [8, 38], "color": "#8be9ff"}],
            "tethers": [{"fromActor": "hero", "toActor": "girl", "color": "#ffe27a", "yOffset": 0.42}],
        },
        shake=[[22, 0.18], [44, 0.0]],
    )

    # ==================== WARM RESOLUTION & SEAMLESS LOOP BACK TO FRAME 0 (19-20) ====================

    # 19: CRYSTAL SHATTER REBIRTH -> WHIP-WIPE OUT RIGHT PAST (2, 2) INTO WARM COURTYARD LOOP
    sb.add_shot(
        "19",
        set_name="scene-c",
        subject="girl",
        shot="low_angle",
        azimuth=24,
        azimuth_to=14,
        wipe_out=True,
        wipe_az_out=102,
        card="Purpose=Golden liberation burst lifting Maya out of glass | Size=Low Angle triumphant | Continuity=whip-out across Scene C pillar",
        figs={
            "girl": {"at": spots["c_girl"], "facing": 36, "look": "hero"},
            "hero": {"at": [-0.8, 0.0, 1.2], "facing": -45, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": 4, "expr": "excited"}, {"kind": "reach", "f": 14, "target": [-0.8, 0.9, 1.2], "len": 40}],
            "hero": [{"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "reach", "f": 14, "target": spots["c_girl"], "len": 40}],
        },
        raw={
            "bursts": [{"f": 10, "at": [0.4, 1.0, 0.6], "colors": ["#ffd86b", "#8be9ff", "#ffffff"], "n": 18}],
            "glints": [{"actor": "girl", "f": 14, "mode": "joy", "at": [0.0, 1.5, 0.0], "color": "#fff5c8"}],
        },
    )

    # 20: SEAMLESS LOOP CLOSER BACK IN SCENE A — Hero & Maya together warm & happy under lanterns!
    sb.add_shot(
        "20",
        set_name="scene-a",
        cut=True,
        wipe_in=True,
        wipe_az_in=48,
        subject="two:hero,girl",
        shot="three_quarter",
        azimuth=8,
        azimuth_to=2,
        card="Purpose=Warm resolution showing Hero & Maya standing side-by-side under lanterns | Size=Medium 3/4 | Continuity=matches Frame-0 warmth",
        figs={
            "girl": {"at": spots["a_seat"], "facing": 18, "look": "cam"},
            "hero": {"at": [3.2, 0.0, 1.0], "facing": -18, "look": "cam"},
        },
        acts={
            "girl": [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "nod", "f": 28, "n": 2}],
            "hero": [{"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "nod", "f": 32, "n": 1}],
        },
        raw=a_door_raw,
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    main()
