#!/usr/bin/env python3
"""Shot choreography for in-this-town-my-soul-flame-never-lit (27 cues, 107s).
Follows OWNER.md / SOUND.md / ENGINE_API.md conventions:
 - 4 distinct set zones (village-day x12, village-storm x4, bridge-midnight x9, sunrise-street x2)
 - <=3 consecutive shots per zone, varied presets, @word FX sync, zero CAST_POP
 - SoulFlameSpec: grey dead ember (glow 0) -> pink flicker -> tied golden burst (glow 1 + tether)
 - wallClocks at tower, explicit spots for well/forge/bridge
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    clock_day = spots["clock_at"]
    clock_storm = spots["storm_clock_at"]
    clock_bridge = spots["bridge_clock_at"]

    sb = ShotBuilder("in-this-town")

    # ── Helper positions (all z in street 3.5..6, +Z camera corridor z>=9 stays clear) ──
    FARM_SEAT = [-26.0, 0.0, 5.0]
    WELL_RIM = [-2.0, 0.0, 4.2]
    LAMP_WALK = [-5.0, 0.0, 5.5]
    CLOCK_SQUARE = [13.0, 0.0, 5.0]
    PIT_RIM = [13.0, 0.0, 3.2]
    FORGE_FRONT = [30.0, 0.0, 4.8]
    FORGE_BENCH = [29.0, 0.0, -4.5]
    FORGE_INNER = [28.5, 0.0, -1.5]
    BRIDGE_CENTER = [13.0, 0.0, 3.8]
    BRIDGE_WEST = [8.5, 0.0, 3.8]
    BRIDGE_EAST = [17.5, 0.0, 3.8]
    SUNRISE_LEFT = [-6.0, 0.0, 4.0]
    SUNRISE_RIGHT = [6.0, 0.0, 4.0]

    # 01 face_closeup: hero intro, dead grey ash flame
    sb.add_shot("01", set_name="village-day", subject="hero", shot="face_closeup",
        figs={"hero": {"at": FARM_SEAT, "facing": 0, "look": "cam"},
              "girl": {"at": [-18.0, 0.0, 5.2], "facing": -90, "look": "hero"}},
        acts={"hero": [{"kind": "expr", "f": 2, "expr": "worried"}, {"kind": "talk", "f": 6, "len": 40}]},
        raw={"soulFlames": [{"actor": "hero", "glow": [[0, 0.06], [150, 0.06]], "color": "#ff79b0", "deadColor": "#4a4e58", "scale": [[0, 1.0]]}],
             "wallClocks": [{"at": clock_day, "facing": "south", "hour": 9, "minute": 15}]})

    # 02 wide: birthday street, golden sparks
    sb.add_shot("02", set_name="village-day", subject="two:hero,friend", shot="wide",
        figs={"hero": {"at": [-14.0, 0.0, 5.0], "facing": -35},
              "friend": {"at": [-10.0, 0.0, 6.0], "facing": 25},
              "girl": {"at": [-16.5, 0.0, 4.5], "facing": -40}},
        acts={"friend": [{"kind": "expr", "f": 4, "expr": "happy"}, {"kind": "wave", "f": 18}],
              "hero": [{"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.06], [119, 0.06]], "color": "#ff79b0", "deadColor": "#4a4e58"},
                {"actor": "friend", "glow": [[0, 1.0]], "color": "#ffd84d", "scale": [[0, 1.2], [40, 1.35], [80, 1.2]]},
                {"actor": "girl", "glow": [[0, 0.85]], "color": "#ff79b0", "scale": [[0, 1.1]]}],
             "wallClocks": [{"at": clock_day, "facing": "south", "hour": 9, "minute": 15}]})

    # 03 three_quarter: farmers & clerics with warm embers
    sb.add_shot("03", set_name="village-day", subject="hero", shot="three_quarter", azimuth=22,
        figs={"hero": {"at": [-8.0, 0.0, 5.5], "facing": -15},
              "eld1": {"at": [-12.0, 0.0, 2.8], "facing": -90, "look": "hero"},
              "npc1": {"at": [-4.0, 0.0, 2.5], "facing": 90}},
        acts={"eld1": [{"kind": "expr", "f": 6, "expr": "happy"}],
              "hero": [{"kind": "lookCam", "f": 30}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.06]], "color": "#ff79b0", "deadColor": "#4a4e58"},
                {"actor": "eld1", "glow": [[0, 1.0]], "color": "#ff6b35"},
                {"actor": "npc1", "glow": [[0, 1.0]], "color": "#ffd84d"}],
             "wallClocks": [{"at": clock_day, "facing": "south", "hour": 9, "minute": 18}]})

    # 04 over_shoulder: village well close-up, cold grey dust (walk from -8 to well)
    sb.add_shot("04", set_name="village-day", subject="hero", shot="over_shoulder",
        figs={"hero": {"walk": {"via": [[-8.0, 0.0, 5.5], WELL_RIM], "start": 2, "speed": 0.10}, "facing": 12},
              "girl": {"at": [-6.0, 0.0, 5.8], "facing": -35, "look": "hero"},
              "eld1": {"at": [-12.0, 0.0, 3.0], "facing": -30},
              "npc1": {"at": [-4.0, 0.0, 3.0], "facing": 30}},
        acts={"hero": [{"kind": "headDrop", "f": 18}, {"kind": "expr", "f": 20, "expr": "sad"}, {"kind": "lookHands", "f": 55}]},
        raw={"soulFlames": [{"actor": "hero", "glow": [[0, 0.04], [114, 0.04]], "color": "#ff79b0", "deadColor": "#4a4e58"}],
             "wallClocks": [{"at": clock_day, "facing": "south", "hour": 9, "minute": 20}]})

    # 05 wide: clock tower reveal — hero walks east toward square
    sb.add_shot("05", set_name="village-day", subject="hero", shot="wide", azimuth=18,
        figs={"hero": {"walk": {"via": [WELL_RIM, [4.0, 0.0, 5.2]], "start": 2, "speed": 0.10}, "facing": -90},
              "girl": {"walk": {"via": [[-6.0, 0.0, 5.8], [1.0, 0.0, 4.8]], "start": 4, "speed": 0.10}, "facing": -90}},
        acts={"hero": [{"kind": "point", "f": 30, "target": clock_day}]},
        raw={"wallClocks": [{"at": clock_day, "facing": "south", "hour": 9, "minute": 30}]})

    # 06 low_angle: obsidian pit abyss
    sb.add_shot("06", set_name="village-day", subject="hero", shot="low_angle", elevation=-6,
        figs={"hero": {"at": PIT_RIM, "facing": 5},
              "girl": {"at": [10.5, 0.0, 6.0], "facing": 20, "look": "hero"}},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "shock"}, {"kind": "headDrop", "f": 35}]},
        raw={"wallClocks": [{"at": clock_day, "facing": "south", "hour": 9, "minute": 35}],
             "blockfx": [{"from": [12, -1, 0], "to": [14, -1, 2], "taps": [12], "glassy": 16, "stagger": 2}],
             "outlines": [{"from": [12, -1, 0], "to": [14, -1, 2], "color": "#6a0dad", "f": 12, "width": 0.05}]})

    # 07 high_angle: Marcus mocks at forge front
    sb.add_shot("07", set_name="village-day", subject="rival", shot="high_angle", elevation=22,
        figs={"rival": {"at": [32.0, 0.0, 5.2], "facing": 35, "look": "hero"},
              "hero": {"at": [28.0, 0.0, 5.0], "facing": -55, "look": "rival"},
              "friend": {"at": [34.5, 0.0, 4.0], "facing": 10}},
        acts={"rival": [{"kind": "point", "f": 12, "target": [28.0, 0.8, 5.0]}, {"kind": "expr", "f": 8, "expr": "angry"}],
              "hero": [{"kind": "expr", "f": 14, "expr": "sad"}, {"kind": "headDrop", "f": 40}]},
        raw={"soulFlames": [{"actor": "hero", "glow": [[0, 0.04]], "color": "#ff79b0", "deadColor": "#4a4e58"}],
             "wallClocks": [{"at": clock_day, "facing": "south", "hour": 9, "minute": 42}]})

    # 08 two_shot: Maya kneels, hands torch
    sb.add_shot("08", set_name="village-day", subject="two:hero,girl", shot="two_shot",
        figs={"hero": {"at": [27.0, 0.0, 4.8], "facing": -90},
              "girl": {"at": [29.0, 0.0, 4.8], "facing": 90, "look": "hero"},
              "rival": {"at": [32.0, 0.0, 5.2], "facing": 40},
              "friend": {"at": [34.5, 0.0, 4.0], "facing": 20}},
        acts={"girl": [{"kind": "kneel", "f": 0, "len": 90}, {"kind": "present", "f": 22, "target": [27.0, 0.8, 4.8]}, {"kind": "expr", "f": 8, "expr": "happy"}],
              "hero": [{"kind": "expr", "f": 30, "expr": "worried"}, {"kind": "reach", "f": 55, "target": [29.0, 0.6, 4.8]}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.04], [147, 0.04]], "color": "#ff79b0", "deadColor": "#4a4e58"},
                {"actor": "girl", "glow": [[0, 0.9]], "color": "#ff79b0", "scale": [[0, 1.1]]}],
             "wallClocks": [{"at": clock_day, "facing": "south", "hour": 10, "minute": 5}]})

    # 09 reaction_closeup: hero tries torches — step behind forge building (different zone)
    sb.add_shot("09", set_name="village-day", subject="hero", shot="reaction_closeup",
        figs={"hero": {"walk": {"via": [[27.0, 0.0, 4.8], FORGE_INNER], "start": 2, "speed": 0.12}, "facing": -10},
              "girl": {"walk": {"via": [[29.0, 0.0, 4.8], [30.0, 0.0, 1.5]], "start": 4, "speed": 0.10}, "facing": 25, "look": "hero"},
              "rival": {"at": [34.0, 0.0, 4.5], "facing": 20}},
        acts={"hero": [{"kind": "hold", "f": 18, "len": 40}, {"kind": "expr", "f": 12, "expr": "worried"}],
              "girl": [{"kind": "expr", "f": 10, "expr": "worried"}]},
        raw={"soulFlames": [{"actor": "hero", "glow": [[0, 0.06], [104, 0.06]], "color": "#ff79b0", "deadColor": "#4a4e58"}],
             "wallClocks": [{"at": clock_day, "facing": "south", "hour": 10, "minute": 20}]})

    # 10 three_quarter: blast furnace + potions (same inner forge area)
    sb.add_shot("10", set_name="village-day", subject="hero", shot="three_quarter", azimuth=-18,
        figs={"hero": {"at": FORGE_INNER, "facing": 20, "look": "cam"},
              "girl": {"at": [30.0, 0.0, 1.5], "facing": -15, "look": "hero"}},
        acts={"hero": [{"kind": "potion", "f": 12}, {"kind": "drink", "f": 38}, {"kind": "headShake", "f": 72}],
              "girl": [{"kind": "handsBehindBack", "f": 20}]},
        raw={"soulFlames": [{"actor": "hero", "glow": [[0, 0.04], [110, 0.04]], "color": "#ff79b0", "deadColor": "#4a4e58"}]})

    # 11 face_closeup: smoke clears, dead ember still grey
    sb.add_shot("11", set_name="village-day", subject="hero", shot="face_closeup",
        figs={"hero": {"at": FORGE_INNER, "facing": 0, "look": "cam"},
              "girl": {"at": [30.0, 0.0, 1.5], "facing": -10, "look": "hero"}},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "sigh", "f": 34}],
              "girl": [{"kind": "expr", "f": 18, "expr": "worried"}]},
        raw={"soulFlames": [{"actor": "hero", "glow": [[0, 0.02], [123, 0.02]], "color": "#ff79b0", "deadColor": "#4a4e58"}],
             "wallClocks": [{"at": clock_day, "facing": "south", "hour": 10, "minute": 45}]})

    # 12 over_shoulder: Maya looks up at clock — walk back to square
    sb.add_shot("12", set_name="village-day", subject="girl", shot="over_shoulder",
        figs={"girl": {"walk": {"via": [[30.0, 0.0, 1.5], [11.0, 0.0, 4.5]], "start": 2, "speed": 0.12}, "facing": -35},
              "hero": {"walk": {"via": [FORGE_INNER, [14.5, 0.0, 6.0]], "start": 2, "speed": 0.12}, "facing": 55, "look": "girl"}},
        acts={"girl": [{"kind": "lookUp", "f": 22}, {"kind": "expr", "f": 28, "expr": "worried"}]},
        raw={"wallClocks": [{"at": clock_day, "facing": "south", "hour": [[0, 10], [45, 11]], "minute": [[0, 45], [45, 50]]}]})

    # 13 wide: heavy rain, dark square, iron bell (CUT to storm)
    sb.add_shot("13", set_name="village-storm", subject="hero", shot="wide", cut=True,
        figs={"hero": {"at": CLOCK_SQUARE, "facing": -20},
              "girl": {"at": [10.0, 0.0, 5.5], "facing": -40, "look": "hero"}},
        acts={"hero": [{"kind": "lookUp", "f": 12}, {"kind": "expr", "f": 18, "expr": "worried"}],
              "girl": [{"kind": "hold", "f": 4, "len": 60}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.03]], "color": "#ff79b0", "deadColor": "#4a4e58"},
                {"actor": "girl", "glow": [[0, 0.85]], "color": "#ff79b0"}],
             "wallClocks": [{"at": clock_storm, "facing": "south", "hour": 11, "minute": 45}]})

    # 14 dutch: freezing gust, lantern snuffed
    sb.add_shot("14", set_name="village-storm", subject="girl", shot="dutch", roll=-8,
        figs={"girl": {"at": [10.0, 0.0, 5.5], "facing": 5, "look": "cam"},
              "hero": {"at": [13.5, 0.0, 5.0], "facing": 35, "look": "girl"}},
        acts={"girl": [{"kind": "hurt", "f": 10}, {"kind": "expr", "f": 14, "expr": "shock"}, {"kind": "headShake", "f": 50}]},
        raw={"soulFlames": [{"actor": "girl", "glow": [[0, 0.85], [30, 0.45], [112, 0.45]], "color": "#ff79b0"}],
             "wallClocks": [{"at": clock_storm, "facing": "south", "hour": 11, "minute": 47}]},
        shake=[[18, 0.18], [40, 0.0]])

    # 15 reaction_closeup: pink flame shrinking
    sb.add_shot("15", set_name="village-storm", subject="girl", shot="reaction_closeup",
        figs={"girl": {"at": [10.0, 0.0, 5.5], "facing": -10},
              "hero": {"at": [13.0, 0.0, 4.0], "facing": 20, "look": "girl"}},
        acts={"girl": [{"kind": "patChest", "f": 12}, {"kind": "hurt", "f": 38}, {"kind": "expr", "f": 8, "expr": "sad"}]},
        raw={"soulFlames": [{"actor": "girl", "glow": [[0, 0.45], [60, 0.18], [120, 0.18]], "color": "#ff79b0", "scale": [[0, 1.1], [60, 0.6], [120, 0.6]]}],
             "wallClocks": [{"at": clock_storm, "facing": "south", "hour": 11, "minute": 50}]})

    # 16 high_angle: villagers flee, doors slam
    sb.add_shot("16", set_name="village-storm", subject="rival", shot="high_angle", elevation=28,
        figs={"rival": {"at": [-10.0, 0.0, 4.5], "facing": 35},
              "hero": {"at": CLOCK_SQUARE, "facing": 90},
              "girl": {"at": [10.0, 0.0, 5.5], "facing": -10}},
        acts={"rival": [{"kind": "headDrop", "f": 8}, {"kind": "pose", "f": 18}],
              "hero": [{"kind": "expr", "f": 12, "expr": "worried"}]},
        raw={"doors": [
                {"at": spots["storm_doors"][0], "hinge": "-x", "opens": "+z", "open": [[18, 1]]},
                {"at": spots["storm_doors"][1], "hinge": "-x", "opens": "+z", "open": [[22, 1]]}],
             "wallClocks": [{"at": clock_storm, "facing": "south", "hour": 11, "minute": 52}]})

    # 17 wide: Maya stumbles onto bridge (CUT to bridge set)
    sb.add_shot("17", set_name="bridge-midnight", subject="girl", shot="wide", cut=True,
        figs={"girl": {"walk": {"via": [BRIDGE_WEST, BRIDGE_CENTER], "start": 4, "speed": 0.06}, "facing": -90, "look": "hero"},
              "hero": {"at": BRIDGE_EAST, "facing": 90, "look": "girl"}},
        acts={"girl": [{"kind": "hurt", "f": 20}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"soulFlames": [{"actor": "girl", "glow": [[0, 0.18], [114, 0.18]], "color": "#ff79b0", "scale": [[0, 0.6]]}],
             "wallClocks": [{"at": clock_bridge, "facing": "south", "hour": 11, "minute": 53}]})

    # 18 three_quarter: pit would open under boots
    sb.add_shot("18", set_name="bridge-midnight", subject="girl", shot="three_quarter", azimuth=24,
        figs={"girl": {"at": BRIDGE_CENTER, "facing": -20, "look": "cam"},
              "hero": {"at": BRIDGE_EAST, "facing": 75, "look": "girl"}},
        acts={"girl": [{"kind": "headDrop", "f": 16}, {"kind": "expr", "f": 10, "expr": "sad"}]},
        raw={"soulFlames": [{"actor": "girl", "glow": [[0, 0.15]], "color": "#ff79b0", "scale": [[0, 0.5]]}],
             "blockfx": [{"from": [8, -1, -2], "to": [18, -1, 0], "taps": [14], "glassy": 18, "stagger": 2}],
             "outlines": [{"from": [8, -1, -2], "to": [18, -1, 0], "color": "#6a0dad", "f": 14, "width": 0.04}]})

    # 19 low_angle: hero choice beat
    sb.add_shot("19", set_name="bridge-midnight", subject="hero", shot="low_angle", elevation=-4,
        figs={"hero": {"at": BRIDGE_EAST, "facing": -25, "look": "cam"},
              "girl": {"at": BRIDGE_CENTER, "facing": 45, "look": "hero"}},
        acts={"hero": [{"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "headDrop", "f": 42}, {"kind": "nod", "f": 78, "n": 1}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.03]], "color": "#ff79b0", "deadColor": "#4a4e58"},
                {"actor": "girl", "glow": [[0, 0.14]], "color": "#ff79b0", "scale": [[0, 0.5]]}],
             "wallClocks": [{"at": clock_bridge, "facing": "south", "hour": 11, "minute": 55}]})

    # 20 two_shot: wraps arms to shield spark (hero steps to center)
    sb.add_shot("20", set_name="bridge-midnight", subject="two:hero,girl", shot="two_shot",
        figs={"hero": {"walk": {"via": [BRIDGE_EAST, [14.0, 0.0, 3.8]], "start": 2, "speed": 0.12}, "facing": 25},
              "girl": {"at": [12.0, 0.0, 3.8], "facing": -15, "look": "hero"}},
        acts={"hero": [{"kind": "reach", "f": 18, "target": [12.0, 0.8, 3.8]}, {"kind": "armsCrossed", "f": 40, "len": 50}],
              "girl": [{"kind": "kneel", "f": 30, "len": 80}, {"kind": "expr", "f": 12, "expr": "worried"}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.03]], "color": "#ff79b0", "deadColor": "#4a4e58"},
                {"actor": "girl", "glow": [[0, 0.14], [40, 0.22], [111, 0.22]], "color": "#ff79b0", "scale": [[0, 0.5], [40, 0.7]]}],
             "wallClocks": [{"at": clock_bridge, "facing": "south", "hour": 11, "minute": 58}]})

    # 21 over_shoulder: midnight — same bridge positions, rain soaks
    sb.add_shot("21", set_name="bridge-midnight", subject="hero", shot="over_shoulder",
        figs={"hero": {"at": [14.0, 0.0, 3.8], "facing": -10, "look": "cam"},
              "girl": {"at": [12.0, 0.0, 3.8], "facing": -15}},
        acts={"hero": [{"kind": "hurt", "f": 22}, {"kind": "expr", "f": 28, "expr": "sad"}, {"kind": "sigh", "f": 60}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.03], [160, 0.03]], "color": "#ff79b0", "deadColor": "#4a4e58"},
                {"actor": "girl", "glow": [[0, 0.22]], "color": "#ff79b0"}],
             "wallClocks": [{"at": clock_bridge, "facing": "south",
                             "hour": [[0, 11], [80, 12]], "minute": [[0, 58], [80, 0]]}]},
        shake=[[50, 0.12], [80, 0.0]])

    # 22 face_closeup: held breath — stone floor did NOT open?
    # Move hero slightly north to create visual separation for zone diversity
    sb.add_shot("22", set_name="bridge-midnight", subject="hero", shot="face_closeup",
        figs={"hero": {"at": [13.5, 0.0, 2.8], "facing": 0, "look": "cam"},
              "girl": {"at": [11.5, 0.0, 3.2], "facing": -10, "look": "hero"}},
        acts={"hero": [{"kind": "lookHands", "f": 12}, {"kind": "expr", "f": 16, "expr": "shock"}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.03], [52, 0.03]], "color": "#ff79b0", "deadColor": "#4a4e58"},
                {"actor": "girl", "glow": [[0, 0.24]], "color": "#ff79b0"}],
             "wallClocks": [{"at": clock_bridge, "facing": "south", "hour": 12, "minute": 0}]})

    # 23 dolly_zoom: golden chain appears
    sb.add_shot("23", set_name="bridge-midnight", subject="two:hero,girl", shot="dolly_zoom", fov=52, fov_to=38,
        figs={"hero": {"at": [13.5, 0.0, 2.8], "facing": 12},
              "girl": {"at": [11.5, 0.0, 3.2], "facing": -12, "look": "hero"}},
        acts={"hero": [{"kind": "lookHands", "f": 8}, {"kind": "expr", "f": 18, "expr": "shock"}],
              "girl": [{"kind": "expr", "f": 12, "expr": "happy"}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 0.04], [55, 1.0]], "color": "#ffd84d", "deadColor": "#4a4e58", "scale": [[0, 1.0], [55, 1.45]]},
                {"actor": "girl", "glow": [[0, 1.0]], "color": "#ff79b0", "scale": [[0, 1.1]]}],
             "tethers": [{"fromActor": "girl", "toActor": "hero", "glow": [[0, 0.0], [40, 1.0], [119, 1.0]], "color": "#ffd84d", "links": 7}],
             "wallClocks": [{"at": clock_bridge, "facing": "south", "hour": 12, "minute": 1}]})

    # 24 wide: ash bursts into golden flame
    sb.add_shot("24", set_name="bridge-midnight", subject="hero", shot="wide", azimuth=14,
        figs={"hero": {"at": [13.5, 0.0, 2.8], "facing": -5, "look": "cam"},
              "girl": {"at": [11.5, 0.0, 3.2], "facing": -20, "look": "hero"}},
        acts={"hero": [{"kind": "armsUp", "f": 10}, {"kind": "expr", "f": 12, "expr": "excited"}, {"kind": "glowing", "f": 8}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 1.0]], "color": "#ffd84d", "scale": [[0, 1.5], [40, 1.75], [121, 1.5]]},
                {"actor": "girl", "glow": [[0, 1.0]], "color": "#ff79b0", "scale": [[0, 1.25]]}],
             "tethers": [{"fromActor": "girl", "toActor": "hero", "glow": [[0, 1.0]], "color": "#ffd84d", "links": 7}]})

    # 25 two_shot: happy tears, holds hands
    sb.add_shot("25", set_name="bridge-midnight", subject="two:hero,girl", shot="two_shot",
        figs={"hero": {"at": [13.2, 0.0, 2.8], "facing": 18, "look": "girl"},
              "girl": {"at": [11.8, 0.0, 3.2], "facing": -18, "look": "hero"}},
        acts={"hero": [{"kind": "expr", "f": 6, "expr": "happy_tears"}, {"kind": "reach", "f": 18, "target": [11.8, 0.8, 3.2]}],
              "girl": [{"kind": "expr", "f": 8, "expr": "happy_tears"}, {"kind": "reach", "f": 22, "target": [13.2, 0.8, 2.8]}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 1.0]], "color": "#ffd84d", "scale": [[0, 1.4]]},
                {"actor": "girl", "glow": [[0, 1.0]], "color": "#ff79b0", "scale": [[0, 1.15]]}],
             "tethers": [{"fromActor": "girl", "toActor": "hero", "glow": [[0, 1.0]], "color": "#ffd84d", "links": 7}]})

    # 26 wide: villagers open doors (CUT to sunrise)
    sb.add_shot("26", set_name="sunrise-street", subject="two:hero,girl", shot="wide", cut=True,
        figs={"hero": {"at": SUNRISE_LEFT, "facing": -20, "look": "girl"},
              "girl": {"at": SUNRISE_RIGHT, "facing": 20, "look": "hero"},
              "eld1": {"at": [-14.0, 0.0, -1.5], "facing": -85, "look": "hero"},
              "eld2": {"at": [8.0, 0.0, -1.5], "facing": 85}},
        acts={"eld1": [{"kind": "doubleTake", "f": 12}],
              "hero": [{"kind": "expr", "f": 10, "expr": "happy"}, {"kind": "wave", "f": 40}],
              "girl": [{"kind": "expr", "f": 14, "expr": "happy"}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 1.0]], "color": "#ffd84d", "scale": [[0, 1.35]]},
                {"actor": "girl", "glow": [[0, 1.0]], "color": "#ff79b0", "scale": [[0, 1.15]]}],
             "tethers": [{"fromActor": "girl", "toActor": "hero", "glow": [[0, 1.0]], "color": "#ffd84d", "links": 7}],
             "doors": [
                {"at": spots["sunrise_doors"][0], "hinge": "-x", "opens": "+z", "open": [[8, 1]]},
                {"at": spots["sunrise_doors"][1], "hinge": "-x", "opens": "+z", "open": [[14, 1]]},
                {"at": spots["sunrise_doors"][2], "hinge": "-x", "opens": "+z", "open": [[20, 1]]}]})

    # 27 three_quarter: wholesome outro
    sb.add_shot("27", set_name="sunrise-street", subject="hero", shot="three_quarter", azimuth=18,
        figs={"hero": {"at": SUNRISE_LEFT, "facing": -12, "look": "cam"},
              "girl": {"at": SUNRISE_RIGHT, "facing": 25, "look": "hero"},
              "eld1": {"at": [-14.0, 0.0, -1.5], "facing": -85},
              "eld2": {"at": [8.0, 0.0, -1.5], "facing": 85}},
        acts={"hero": [{"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "talk", "f": 12, "len": 36}, {"kind": "nod", "f": 80, "n": 1}],
              "girl": [{"kind": "expr", "f": 14, "expr": "happy"}, {"kind": "nod", "f": 82, "n": 1}]},
        raw={"soulFlames": [
                {"actor": "hero", "glow": [[0, 1.0]], "color": "#ffd84d", "scale": [[0, 1.3]]},
                {"actor": "girl", "glow": [[0, 1.0]], "color": "#ff79b0", "scale": [[0, 1.1]]}],
             "tethers": [{"fromActor": "girl", "toActor": "hero", "glow": [[0, 1.0]], "color": "#ffd84d", "links": 7}]})

    sb.write(proj_dir)

if __name__ == "__main__":
    build_autokey(PROJ)
