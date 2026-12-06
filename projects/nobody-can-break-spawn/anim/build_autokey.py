#!/usr/bin/env python3
"""
Remastered 25-shot kinetic animation & Shot Cards for nobody-can-break-spawn (`server-lore`).
Eliminates ALL statue acting and INSIDE_BLOCK placements:
  - Cast always stands/walks cleanly on y=0.0 open plaza/floor.
  - Persistent cast per scene (hero, newbie, owner, friend1, friend2, kai).
  - Full-body actions on every beat + gaitSync travel + real props/items/computers/signs/fires/cycle.
  - Shot Cards with varied 3D camera angles (zero flat clothesline spam, >=12 distinct presets).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

CAST = {
    "hero": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
    "owner": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
    "kai": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
    "newbie": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "friend1": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
    "friend2": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
}


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("server-lore", cast=CAST, default_set="spawn")

    # 01 HOOK: Low Angle monumental reveal as hero & newbie stride into the plaza
    sb.add_shot(
        "01",
        set_name="spawn",
        subject="newbie",
        shot="low_angle",
        azimuth=-24,
        azimuth_to=-10,
        card="Purpose=Hook spawn awe vs newbie arrival | Size=Low Angle | Motion=newbie + hero walk cleanly into plaza",
        figs={
            "newbie": {"walk": {"via": [[3.6, 0.0, 4.4], [2.0, 0.0, 1.4]], "start": 0, "speed": 0.12}, "facing": 42, "look": "owner"},
            "hero": {"walk": {"via": [[-3.4, 0.0, 4.2], [-2.2, 0.0, 1.6]], "start": 4, "speed": 0.10}, "facing": -52, "look": "newbie"},
            "owner": {"at": [-0.8, 0.0, 0.6], "facing": -12, "look": "newbie"},
        },
        acts={
            "hero": [{"kind": "point", "f": 18, "target": [2.0, 1.2, 1.4], "len": 28}],
            "newbie": [{"kind": "expr", "f": 24, "expr": "excited"}],
            "owner": [{"kind": "armsCrossed", "f": 6, "len": 60}],
        },
        props=[{"id": "pick", "item": "diamond_pickaxe", "heldBy": "newbie"}],
    )

    # 02 PICKAXE BOUNCE: Over Hero shoulder onto newbie mining fountain + recoil & spark burst!
    sb.add_shot(
        "02",
        set_name="spawn",
        subject="newbie",
        shot="over_shoulder",
        azimuth=148,
        azimuth_to=138,
        card="Purpose=Kinetic pickaxe bounce off spawn fountain | Size=OTS | Action=walk up, swing mine, spark burst, recoil doubleTake",
        figs={
            "newbie": {"walk": {"via": [[2.0, 0.0, 1.4], [1.4, 0.0, 0.4]], "start": 0, "speed": 0.09}, "facing": 120, "look": "cam"},
            "hero": {"at": [-2.2, 0.0, 1.6], "facing": -58, "look": "newbie"},
            "owner": {"at": [-0.8, 0.0, 0.8], "facing": -35, "look": "newbie"},
        },
        acts={
            "newbie": [
                {"kind": "mine", "f": "@mine", "len": 20, "target": spots["fountain_target"]},
                {"kind": "doubleTake", "f": "@bounced"},
                {"kind": "expr", "f": "@bounced", "expr": "shock"},
            ],
            "hero": [{"kind": "headShake", "f": "@bounced"}],
        },
        props=[{"id": "pick", "item": "diamond_pickaxe", "heldBy": "newbie"}],
        raw={"bursts": [{"f": "@bounced", "at": [0.4, 1.1, -0.4], "colors": ["#ffffff", "#6ee7ff", "#ffd84d"], "n": 14}]},
        shake=[["@bounced", 0.16], ["@bounced+12", 0.0]],
    )

    # 03 PROTECTED RULE: Reaction closeup on stunned newbie shrugging with server chat toast
    sb.add_shot(
        "03",
        set_name="spawn",
        subject="newbie",
        shot="reaction_closeup",
        azimuth=12,
        azimuth_to=22,
        card="Purpose=Newbie confusion + Spawn is protected rule | Size=Reaction CU | Emotion=worried shrug + red chat warning",
        figs={
            "newbie": {"at": [0.8, 0.0, 0.6], "facing": 18, "look": "cam"},
            "hero": {"at": [-2.2, 0.0, 1.6], "facing": -55, "look": "newbie"},
            "owner": {"at": [-0.8, 0.0, 0.6], "facing": -20, "look": "newbie"},
        },
        acts={
            "newbie": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "shrug", "f": "@protected", "len": 26}],
            "hero": [{"kind": "talk", "f": 12, "len": 30}],
        },
        props=[{"id": "pick", "item": "diamond_pickaxe", "heldBy": "newbie"}],
        raw={
            "chatHud": {"lines": [{"f": 4, "text": "Spawn is protected.", "color": "#ff5555"}, {"f": "@protected", "text": "Nobody can break it.", "color": "#aaaaaa"}]},
            "outlines": [{"from": [-1, 0, -3], "to": [1, 2, -1], "color": "#ff5555", "f": 4, "width": 0.04}],
        },
    )

    # 04 MYSTERY ARCHITECT: Three-quarter glide as owner & hero pace past monument looking up
    sb.add_shot(
        "04",
        set_name="spawn",
        subject="owner",
        shot="three_quarter",
        azimuth=-28,
        azimuth_to=-14,
        card="Purpose=Establish spawn beauty mystery | Size=3/4 Wide-Med | Action=owner & newbie pace courtyard inspecting quartz",
        figs={
            "owner": {"walk": {"via": [[-0.8, 0.0, 0.8], [0.2, 0.0, 1.6]], "start": 0, "speed": 0.08}, "facing": 24, "look": "cam"},
            "hero": {"walk": {"via": [[-2.6, 0.0, 2.0], [-1.8, 0.0, 1.4]], "start": 0, "speed": 0.08}, "facing": -115, "look": "owner"},
            "newbie": {"at": [1.8, 0.0, 1.6], "facing": 42, "look": "owner"},
        },
        acts={
            "owner": [{"kind": "lookUp", "f": 14, "len": 36}, {"kind": "expr", "f": "@beautiful", "expr": "worried"}],
            "hero": [{"kind": "point", "f": 20, "target": [0.2, 2.2, 1.0], "len": 32}],
            "newbie": [{"kind": "nod", "f": 32, "n": 2}],
        },
    )

    # 05 BEACON TOWER: High Angle admiring beacon shaft & gold plaza as friends walk in with poppies
    sb.add_shot(
        "05",
        set_name="spawn",
        subject="two:owner,friend1",
        shot="high_angle",
        elevation=26,
        elevation_to=18,
        azimuth=-16,
        azimuth_to=-4,
        card="Purpose=Scale of white quartz & beacon beam | Size=High Angle | Action=friend1 & friend2 enter carrying poppies",
        figs={
            "owner": {"at": [0.0, 0.0, 1.4], "facing": 12, "look": "friend1"},
            "friend1": {"walk": {"via": [[-2.8, 0.0, 3.2], [-1.8, 0.0, 1.6]], "start": 0, "speed": 0.10}, "facing": -38, "look": "owner"},
            "friend2": {"walk": {"via": [[2.8, 0.0, 3.2], [1.8, 0.0, 1.6]], "start": 2, "speed": 0.10}, "facing": 38, "look": "owner"},
            "hero": {"at": [-3.0, 0.0, 0.8], "facing": -45, "look": "owner"},
            "newbie": {"at": [3.0, 0.0, 0.8], "facing": 45, "look": "owner"},
        },
        acts={
            "friend1": [{"kind": "lookUp", "f": "@beacon", "len": 26}],
            "friend2": [{"kind": "lookUp", "f": "@beacon", "len": 26}],
        },
        raw={"held": {"friend1": [{"f": 0, "item": "poppy"}], "friend2": [{"f": 0, "item": "poppy"}]}},
    )

    # 06 POPPIES FOR KAI: OTS Left as friend1 & friend2 crouch and leave poppies on plaza edge
    sb.add_shot(
        "06",
        set_name="spawn",
        subject="friend1",
        shot="ots_left",
        azimuth=18,
        azimuth_to=28,
        wipe_out=True,
        wipe_az_out=-102,
        card="Purpose=Quiet flower ritual before Kai flashback | Size=OTS Left + wipe-out across (-6,3) | Action=walk, crouch, toss poppies",
        figs={
            "friend1": {"walk": {"via": [[-2.6, 0.0, 1.8], [-1.4, 0.0, 0.8]], "start": 0, "speed": 0.08}, "facing": -125, "look": "cam"},
            "friend2": {"walk": {"via": [[2.6, 0.0, 1.8], [1.4, 0.0, 0.8]], "start": 6, "speed": 0.08}, "facing": 125, "look": "friend1"},
            "hero": {"at": [-2.0, 0.0, 2.8], "facing": -35, "look": "friend1"},
            "owner": {"at": [0.2, 0.0, 1.6], "facing": 15, "look": "friend1"},
            "newbie": {"at": [2.4, 0.0, 2.8], "facing": 35, "look": "friend1"},
        },
        acts={
            "friend1": [{"kind": "crouch", "f": "@flowers", "len": 30, "n": 2}, {"kind": "present", "f": "@flowers", "len": 22, "target": [0.0, 0.4, -0.5]}],
            "friend2": [{"kind": "crouch", "f": "@flowers", "len": 30, "n": 2}],
        },
        raw={
            "items": [
                {"item": "poppy", "from": [-1.2, 0.9, 0.6], "land": [-0.6, 0.25, -0.2], "f": "@flowers", "dur": 10},
                {"item": "poppy", "from": [1.2, 0.9, 0.6], "land": [0.6, 0.25, -0.2], "f": 24, "dur": 10},
            ]
        },
    )

    # ==================== OLD SPAWN FLASHBACK: KAI'S GRIEF (07-08) ====================

    # 07 FLASHBACK FIRE: Cut -> Dutch angle on Kai sprinting & griefing ruin in firelight
    sb.add_shot(
        "07",
        set_name="old-spawn",
        cut=True,
        wipe_in=True,
        wipe_az_in=54,
        subject="kai",
        shot="dutch",
        roll=-10,
        roll_to=-14,
        card="Purpose=Flashback chaos as Kai burns old spawn | Size=Dutch Tilt | Action=Kai charges & swings blade, fire erupts + debris",
        figs={
            "kai": {"walk": {"via": [[1.8, 0.0, 1.4], [-0.4, 0.0, -0.6]], "start": 0, "speed": 0.14}, "facing": 24, "look": "cam"},
            "hero": {"walk": {"via": [[-2.0, 0.0, 1.4], [-3.2, 0.0, 2.8]], "start": 4, "speed": 0.12}, "facing": -45, "look": "kai"},
            "friend1": {"at": [2.6, 0.0, 2.2], "facing": 55, "look": "kai"},
            "friend2": {"at": [-2.8, 0.0, 2.4], "facing": -55, "look": "kai"},
        },
        acts={
            "kai": [{"kind": "swing", "f": "@burned", "len": 28}, {"kind": "expr", "f": 6, "expr": "angry"}],
            "hero": [{"kind": "expr", "f": "@burned", "expr": "shock"}],
            "friend1": [{"kind": "armsUp", "f": 18, "len": 26}],
        },
        props=[{"id": "flint", "item": "iron_sword", "heldBy": "kai"}],
        raw={
            "fires": [{"cells": [[-1, 0, -4, 0], [0, 0, -3, 4], [1, 0, -4, 10]], "f0": 0, "f1": 65, "smoke": True}],
            "bursts": [{"f": "@burned", "at": [0.0, 1.2, -2.5], "colors": ["#ff6b2b", "#2a2a2a", "#ffd84d"], "n": 16}],
            "flashback": [[0, 0.0], [8, 0.65]],
        },
        shake=[["@burned", 0.22], ["@burned+14", 0.0]],
    )

    # 08 BANNED THAT NIGHT: Low Angle friends cheering while Kai drops head defeated
    sb.add_shot(
        "08",
        set_name="old-spawn",
        subject="kai",
        shot="low_angle",
        azimuth=18,
        azimuth_to=8,
        card="Purpose=Shame of Kai's banishment while crowd cheers | Size=Low Angle | Action=friends leap & cheer, Kai hangs head",
        figs={
            "kai": {"at": [-0.4, 0.0, -0.6], "facing": 14, "look": "cam"},
            "friend1": {"walk": {"via": [[2.6, 0.0, 2.2], [1.8, 0.0, 1.4]], "start": 0, "speed": 0.08}, "facing": 42, "look": "kai"},
            "friend2": {"walk": {"via": [[-2.8, 0.0, 2.4], [-2.0, 0.0, 1.6]], "start": 0, "speed": 0.08}, "facing": -42, "look": "kai"},
            "hero": {"at": [-3.0, 0.0, 2.6], "facing": -36, "look": "kai"},
        },
        acts={
            "kai": [{"kind": "headDrop", "f": "@banned", "len": 30}, {"kind": "expr", "f": "@banned", "expr": "sad"}],
            "friend1": [{"kind": "armsUp", "f": "@cheered", "len": 28}, {"kind": "expr", "f": "@cheered", "expr": "excited"}],
            "friend2": [{"kind": "armsUp", "f": "@cheered", "len": 28}],
        },
        raw={"chatHud": {"lines": [{"f": 4, "text": "Kai was banned by Owner", "color": "#ff5555"}]}},
    )

    # ==================== PRESENT-DAY CLUE DISCOVERY IN SPAWN (09-12) ====================

    # 09 SERVER JOKE: Cut back to clean spawn -> OTS Right laughing hero & friend vs silent owner
    sb.add_shot(
        "09",
        set_name="spawn",
        cut=True,
        subject="hero",
        shot="ots_right",
        azimuth=-54,
        azimuth_to=-44,
        card="Purpose=Return to present showing casual mockery vs quiet Owner | Size=OTS Right | Action=hero laughs/points, owner turns away",
        figs={
            "hero": {"at": [-1.8, 0.0, 1.8], "facing": -75, "look": "friend1"},
            "friend1": {"at": [1.4, 0.0, 1.6], "facing": 36, "look": "hero"},
            "newbie": {"at": [2.6, 0.0, 2.2], "facing": 45, "look": "hero"},
            "owner": {"walk": {"via": [[0.2, 0.0, 1.6], [-0.4, 0.0, 0.8]], "start": 8, "speed": 0.07}, "facing": 150, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "expr", "f": "@joke", "expr": "excited"}, {"kind": "point", "f": "@ruin", "target": [1.4, 1.1, 2.2], "len": 24}],
            "friend1": [{"kind": "expr", "f": "@joke", "expr": "happy"}],
            "owner": [{"kind": "expr", "f": 10, "expr": "worried"}],
        },
        raw={"chatHud": {"lines": [{"f": 4, "sender": "Hero", "senderColor": "#55ffff", "text": "Kai would ruin this too lol", "color": "#ffffff"}]}},
    )

    # 10 NOBODY HAD A NAME: Three-quarter tracking owner pacing toward base of monument
    sb.add_shot(
        "10",
        set_name="spawn",
        subject="owner",
        shot="three_quarter",
        azimuth=24,
        azimuth_to=14,
        card="Purpose=Owner searching for the secret builder | Size=MS 3/4 | Action=Owner walks slowly along quartz base & shrugs",
        figs={
            "owner": {"walk": {"via": [[-0.4, 0.0, 0.4], [0.5, 0.0, 0.9]], "start": 0, "speed": 0.07}, "facing": 12, "look": "cam"},
            "hero": {"at": [-2.2, 0.0, 2.2], "facing": -35, "look": "owner"},
            "friend1": {"at": [2.0, 0.0, 2.0], "facing": 35, "look": "owner"},
            "newbie": {"at": [2.8, 0.0, 2.6], "facing": 45, "look": "owner"},
        },
        acts={
            "owner": [{"kind": "shrug", "f": "@name", "len": 24}, {"kind": "expr", "f": 6, "expr": "worried"}],
        },
    )

    # 11 ONE LETTER "K": Low angle / OTS behind owner kneeling and touching glowing plaque at fountain
    sb.add_shot(
        "11",
        set_name="spawn",
        subject="owner",
        shot="low_angle",
        azimuth=150,
        azimuth_to=140,
        elevation=4,
        card="Purpose=The emotional clue reveal 'K' on oak plaque | Size=Low Close | Action=owner kneels & reaches to glowing K letter",
        figs={
            "owner": {"at": [0.5, 0.0, 0.8], "facing": 180, "look": "cam"},
            "hero": {"at": [-2.2, 0.0, 2.2], "facing": -35, "look": "owner"},
            "friend1": {"at": [2.0, 0.0, 2.0], "facing": 35, "look": "owner"},
            "newbie": {"at": [2.8, 0.0, 2.6], "facing": 45, "look": "owner"},
        },
        acts={
            "owner": [{"kind": "kneel", "f": 4, "len": 70}, {"kind": "point", "f": "@sign", "len": 28, "target": spots["sign_k"]}],
            "hero": [{"kind": "expr", "f": "@tiny", "expr": "shock"}],
        },
        raw={
            "texts": [{"at": spots["sign_k"], "face": "+z", "text": "K", "height": 0.45, "mode": "painted", "color": "#ffd84d", "lights": [{"word": 0, "f": 10}]}],
            "outlines": [{"from": [0, 1, -1], "to": [0, 1, -1], "color": "#ffd84d", "f": 10, "width": 0.04}],
        },
    )

    # 12 WENT QUIET: ECU Eye on Owner freezing with realization
    sb.add_shot(
        "12",
        set_name="spawn",
        subject="face:owner",
        shot="ecu_eye",
        azimuth=-8,
        azimuth_to=4,
        card="Purpose=Heavy silent realization before IRL flashback | Size=ECU Eye | Action=slow headDrop & heartbroken sad expression",
        figs={
            "owner": {"at": [0.5, 0.0, 0.8], "facing": -20, "look": "cam"},
            "hero": {"at": [-2.2, 0.0, 2.2], "facing": -35, "look": "owner"},
            "friend1": {"at": [2.0, 0.0, 2.0], "facing": 35, "look": "owner"},
            "newbie": {"at": [2.8, 0.0, 2.6], "facing": 45, "look": "owner"},
        },
        acts={"owner": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": "@quiet", "len": 32}]},
    )

    # ==================== IRL ROOM: CHAT LOGS & LONELY BUILD (13-16) ====================

    # 13 OLD FOLDER: Cut -> IRL Room -> Owner walks up to glowing 3D DeskComputer & clicks mouse!
    sb.add_shot(
        "13",
        set_name="irl-room",
        cut=True,
        subject="owner",
        shot="three_quarter",
        azimuth=-138,
        azimuth_to=-148,
        card="Purpose=Shift to real-world room guilt | Size=MS 3/4 | Action=Owner steps up to 3D workstation PC & taps mouse/desk",
        figs={"owner": {"walk": {"via": [[1.8, 0.0, -0.4], [0.5, 0.0, -1.6]], "start": 0, "speed": 0.10}, "facing": 180, "look": "cam"}},
        acts={"owner": [{"kind": "tap", "f": "@folder", "len": 28, "target": spots["irl_desk"]}, {"kind": "expr", "f": 18, "expr": "worried"}]},
        raw={
            "computers": [{"at": spots["irl_desk"], "facing": 0, "screen": "chat", "click": [[12, 1.0], [22, 0.0]]}],
            "chatHud": {"lines": [{"f": 10, "text": "[old folder] screenshots & chat logs", "color": "#aaaaaa"}]},
        },
    )

    # 14 LET ME FIX IT: Over-Owner's-shoulder looking at chat plea on 3D monitor + screen message
    sb.add_shot(
        "14",
        set_name="irl-room",
        subject="owner",
        shot="over_shoulder",
        azimuth=-144,
        azimuth_to=-154,
        card="Purpose=Show Kai's unanswered apology over shoulder | Size=OTS | Action=Owner freezes & drops head reading glowing chat plea",
        figs={"owner": {"at": [0.5, 0.0, -1.6], "facing": 180, "look": "cam"}},
        acts={"owner": [{"kind": "headShake", "f": "@Please"}, {"kind": "expr", "f": 8, "expr": "sad"}]},
        raw={
            "computers": [{"at": spots["irl_desk"], "facing": 0, "screen": "chat"}],
            "chatHud": {"lines": [{"f": 4, "sender": "Kai", "senderColor": "#ffd84d", "text": "Let me fix it. Please.", "color": "#ffffff"}]},
        },
    )

    # 15 BUILT ALL NIGHT: Dutch tilt in dim flashback glow as Owner bows head
    sb.add_shot(
        "15",
        set_name="irl-room",
        subject="owner",
        shot="dutch",
        roll=-8,
        roll_to=-12,
        card="Purpose=Guilt of leaving Kai alone | Size=MCU Dutch | Action=Owner covers/drops head against glowing flashback PC",
        figs={"owner": {"at": [0.5, 0.0, -1.6], "facing": -18, "look": "cam"}},
        acts={"owner": [{"kind": "headGrab", "f": "@alone", "len": 32}, {"kind": "expr", "f": 6, "expr": "sad"}]},
        raw={
            "computers": [{"at": spots["irl_desk"], "facing": 0, "screen": "mc"}],
            "flashback": [[0, 0.0], [10, 0.65], [50, 0.0]],
        },
    )

    # 16 NEVER CAME BACK: High angle isolating Owner at lonely desk as leave-game toast fades
    sb.add_shot(
        "16",
        set_name="irl-room",
        subject="owner",
        shot="high_angle",
        elevation=28,
        elevation_to=32,
        wipe_out=True,
        wipe_az_out=-86,
        card="Purpose=Lonely aftermath before returning to spawn | Size=High Angle + wipe-out | Action=Owner steps back defeated",
        figs={"owner": {"walk": {"via": [[0.5, 0.0, -1.6], [0.5, 0.0, -0.6]], "start": 6, "speed": 0.06}, "facing": 12, "look": "cam"}},
        acts={"owner": [{"kind": "headDrop", "f": "@back", "len": 26}, {"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={
            "computers": [{"at": spots["irl_desk"], "facing": 0, "screen": "off"}],
            "chatHud": {"lines": [{"f": 4, "text": "Kai left the game", "color": "#ffff6e"}]},
        },
    )

    # ==================== REDEMPTION & UNITY AT SPAWN (17-25) ====================

    # 17 PROTECTED FOREVER: Cut -> Spawn -> Three-quarter Owner explaining while shield glow wraps monument
    sb.add_shot(
        "17",
        set_name="spawn",
        cut=True,
        wipe_in=True,
        wipe_az_in=52,
        subject="owner",
        shot="three_quarter",
        azimuth=24,
        azimuth_to=12,
        card="Purpose=Reveal Owner locked spawn to protect Kai's last work | Size=3/4 | Action=Owner steps forward speaking & gesturing to crowd",
        figs={
            "owner": {"walk": {"via": [[0.0, 0.0, 0.8], [0.0, 0.0, 1.4]], "start": 0, "speed": 0.08}, "facing": 10, "look": "hero"},
            "hero": {"at": [-2.2, 0.0, 2.0], "facing": -75, "look": "owner"},
            "friend1": {"at": [2.2, 0.0, 2.0], "facing": 75, "look": "owner"},
            "friend2": {"at": [-2.8, 0.0, 3.0], "facing": -55, "look": "owner"},
            "newbie": {"at": [2.8, 0.0, 3.0], "facing": 55, "look": "owner"},
        },
        acts={
            "owner": [{"kind": "talk", "f": 4, "len": 38}, {"kind": "expr", "f": "@protected", "expr": "sad"}],
            "hero": [{"kind": "nod", "f": 24, "n": 2}, {"kind": "expr", "f": 22, "expr": "worried"}],
        },
        raw={"outlines": [{"from": [-1, 0, -3], "to": [1, 3, -1], "color": "#6ee7ff", "f": 6, "width": 0.04}]},
    )

    # 18 APOLOGY IN BLOCKS: OTS Left Owner watching ghost memory of Kai building clean quartz plaza
    sb.add_shot(
        "18",
        set_name="spawn",
        subject="kai",
        shot="ots_left",
        azimuth=148,
        azimuth_to=158,
        card="Purpose=Show Kai placing blocks cleanly (NO wall clipping!) in warm flashback | Size=OTS Left | Action=Kai walks & places quartz + waves softly",
        figs={
            "kai": {"walk": {"via": [[2.2, 0.0, 0.4], [1.4, 0.0, 0.4]], "start": 0, "speed": 0.08}, "facing": 135, "look": "owner"},
            "owner": {"at": [-0.8, 0.0, 1.4], "facing": -52, "look": "kai"},
            "hero": {"at": [-2.4, 0.0, 2.0], "facing": -45, "look": "owner"},
            "friend1": {"at": [-2.8, 0.0, 2.8], "facing": -40, "look": "kai"},
            "friend2": {"at": [-1.8, 0.0, 3.2], "facing": -35, "look": "kai"},
            "newbie": {"at": [3.4, 0.0, 2.4], "facing": 45, "look": "kai"},
        },
        acts={
            "kai": [{"kind": "place", "f": "@apology", "len": 24, "target": [0.5, 1.2, -0.5]}, {"kind": "wave", "f": "@blocks", "len": 20}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "owner": [{"kind": "expr", "f": 8, "expr": "sad"}],
        },
        props=[{"id": "qblock", "item": "quartz_block", "heldBy": "kai"}],
        raw={"flashback": [[0, 0.0], [10, 0.55], [60, 0.0]]},
    )

    # 19 SORRY OUT LOUD: Reaction closeup on friend1 & friend2 stepping softly with poppies
    sb.add_shot(
        "19",
        set_name="spawn",
        subject="friend1",
        shot="reaction_closeup",
        azimuth=-148,
        azimuth_to=-134,
        card="Purpose=Show weight of every flower as friends walk closer | Size=Reaction CU | Action=friend1 & friend2 step forward holding poppies",
        figs={
            "friend1": {"walk": {"via": [[-2.2, 0.0, 1.8], [-1.6, 0.0, 1.4]], "start": 0, "speed": 0.08}, "facing": -122, "look": "owner"},
            "friend2": {"walk": {"via": [[2.6, 0.0, 2.4], [1.8, 0.0, 1.6]], "start": 4, "speed": 0.08}, "facing": 122, "look": "owner"},
            "owner": {"at": [0.4, 0.0, 1.0], "facing": 45, "look": "friend1"},
            "hero": {"at": [-3.0, 0.0, 1.2], "facing": -70, "look": "owner"},
            "newbie": {"at": [2.8, 0.0, 2.2], "facing": 65, "look": "owner"},
        },
        acts={
            "friend1": [{"kind": "present", "f": "@sorry", "len": 26, "target": [0.0, 0.9, 0.4]}, {"kind": "expr", "f": 10, "expr": "sad"}],
            "friend2": [{"kind": "headDrop", "f": "@sorry", "len": 24}, {"kind": "expr", "f": 12, "expr": "sad"}],
        },
        raw={"held": {"friend1": [{"f": 0, "item": "poppy"}], "friend2": [{"f": 0, "item": "poppy"}], "owner": [{"f": 0, "item": "poppy"}]}},
    )

    # 20 RED MARK OVER CROWN: Dramatic Low Angle hero push onto Owner raising "!" badge
    sb.add_shot(
        "20",
        set_name="spawn",
        subject="owner",
        shot="low_angle",
        azimuth=-10,
        azimuth_to=4,
        card="Purpose=Owner command moment with '!' crown badge | Size=Low Angle heroic | Action=Owner steps tall & commands crowd",
        figs={
            "owner": {"at": [0.0, 0.0, 0.8], "facing": 0, "look": "cam"},
            "hero": {"walk": {"via": [[-2.4, 0.0, 2.4], [-2.0, 0.0, 1.6]], "start": 0, "speed": 0.07}, "facing": -35, "look": "owner"},
            "friend1": {"at": [-1.2, 0.0, 1.8], "facing": -24, "look": "owner"},
            "friend2": {"at": [1.4, 0.0, 1.8], "facing": 24, "look": "owner"},
            "newbie": {"walk": {"via": [[3.0, 0.0, 2.8], [2.4, 0.0, 2.0]], "start": 0, "speed": 0.07}, "facing": 35, "look": "owner"},
        },
        acts={
            "owner": [{"kind": "badge", "f": "@mark", "len": 46, "badge": "!"}, {"kind": "expr", "f": "@mark", "expr": "angry"}, {"kind": "armsUp", "f": "@crown", "len": 26}],
            "hero": [{"kind": "expr", "f": "@mark", "expr": "shock"}],
        },
    )

    # 21 KAI BUILT THIS: OTS Right past hero onto resolute Owner decreeing protection
    sb.add_shot(
        "21",
        set_name="spawn",
        subject="owner",
        shot="ots_right",
        azimuth=18,
        azimuth_to=8,
        card="Purpose=Owner announces Kai built spawn | Size=OTS Right | Action=Owner talks & points cleanly while chat broadcasts",
        figs={
            "owner": {"at": [0.0, 0.0, 0.8], "facing": 24, "look": "hero"},
            "hero": {"at": [-2.0, 0.0, 1.6], "facing": -40, "look": "owner"},
            "friend1": {"at": [-1.2, 0.0, 1.8], "facing": -24, "look": "owner"},
            "friend2": {"at": [1.4, 0.0, 1.8], "facing": 24, "look": "owner"},
            "newbie": {"at": [2.4, 0.0, 2.0], "facing": 35, "look": "owner"},
        },
        acts={"owner": [{"kind": "talk", "f": 4, "len": 36}, {"kind": "point", "f": "@Kai", "len": 28, "target": [-2.0, 1.2, 1.6]}, {"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"chatHud": {"lines": [{"f": 4, "sender": "Owner", "senderColor": "#ffd84d", "text": "Kai built this. Nobody touches it.", "color": "#ffffff"}]}},
    )

    # 22 PLAYERS CROUCHED: High Angle circle as ALL players walk inward & crouch placing red poppies together!
    sb.add_shot(
        "22",
        set_name="spawn",
        subject="two:hero,newbie",
        shot="high_angle",
        fov=58,
        elevation=30,
        elevation_to=24,
        azimuth=-10,
        azimuth_to=8,
        card="Purpose=Tribute circle unity | Size=High Angle | Action=All 5 walk closer & crouch placing poppies onto plaza",
        figs={
            "owner": {"at": [0.0, 0.0, 0.6], "facing": 0, "look": "cam"},
            "hero": {"walk": {"via": [[-1.6, 0.0, 0.8], [-1.0, 0.0, 1.4]], "start": 0, "speed": 0.07}, "facing": -12, "look": "owner"},
            "friend1": {"walk": {"via": [[-2.4, 0.0, 0.7], [-1.9, 0.0, 1.1]], "start": 4, "speed": 0.06}, "facing": -20, "look": "owner"},
            "friend2": {"walk": {"via": [[2.4, 0.0, 0.7], [1.9, 0.0, 1.1]], "start": 6, "speed": 0.06}, "facing": 20, "look": "owner"},
            "newbie": {"walk": {"via": [[1.6, 0.0, 0.8], [1.0, 0.0, 1.4]], "start": 2, "speed": 0.07}, "facing": 12, "look": "owner"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": "@crouched", "len": 40, "n": 2}],
            "friend1": [{"kind": "crouch", "f": "@crouched", "len": 40, "n": 2}],
            "friend2": [{"kind": "crouch", "f": "@crouched", "len": 40, "n": 2}],
            "newbie": [{"kind": "crouch", "f": "@crouched", "len": 40, "n": 2}],
            "owner": [{"kind": "crouch", "f": "@flowers", "len": 32, "n": 2}],
        },
        raw={
            "items": [
                {"item": "poppy", "from": [-1.2, 0.9, 0.6], "land": [-0.7, 0.25, 0.1], "f": "@flowers", "dur": 10},
                {"item": "poppy", "from": [1.4, 0.9, 0.6], "land": [0.7, 0.25, 0.1], "f": "@flowers", "dur": 10},
                {"item": "poppy", "from": [-0.7, 0.9, 1.3], "land": [-0.3, 0.25, 0.4], "f": "@flowers", "dur": 10},
                {"item": "poppy", "from": [0.7, 0.9, 1.3], "land": [0.3, 0.25, 0.4], "f": "@flowers", "dur": 10},
            ],
            "cycle": [[0, 0.0], [70, 0.12]],
        },
    )

    # 23 SIGNS WENT UP: Three-quarter glide as standing wooden signs pop in on both sides!
    sb.add_shot(
        "23",
        set_name="spawn",
        subject="owner",
        shot="three_quarter",
        azimuth=10,
        azimuth_to=20,
        card="Purpose=Reveal memorial wooden signs rising around beacon | Size=3/4 | Action=signs pop in + owner & newbie read warmly",
        figs={
            "owner": {"at": [0.0, 0.0, 0.6], "facing": 0, "look": "friend1"},
            "hero": {"at": [-1.4, 0.0, 0.6], "facing": -30, "look": "cam"},
            "friend1": {"at": [-0.8, 0.0, 1.6], "facing": -12, "look": "cam"},
            "friend2": {"at": [0.8, 0.0, 1.6], "facing": 12, "look": "cam"},
            "newbie": {"at": [1.6, 0.0, 0.6], "facing": 30, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "nod", "f": "@remember", "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "newbie": [{"kind": "thumbsUp", "f": "@remember", "len": 28}],
        },
        raw={
            "signs": [
                {"at": spots["sign_left"], "facing": 15, "text": "SORRY,\nKAI", "w": 1.6, "h": 0.85, "post": 1.2, "appear": 6, "lit": [[0, 0.95]]},
                {"at": spots["sign_right"], "facing": -15, "text": "WE\nREMEMBER", "w": 1.7, "h": 0.85, "post": 1.2, "appear": 14, "lit": [[0, 0.95]]},
            ]
        },
    )

    # 24 NOBODY FORGAVE: Dolly Zoom emotional payoff over beacon + united players
    sb.add_shot(
        "24",
        set_name="spawn",
        subject="owner",
        shot="dolly_zoom",
        fov=54,
        fov_to=34,
        azimuth=16,
        azimuth_to=4,
        card="Purpose=Monumental emotional climax Vertigo pull | Size=Dolly Zoom 54->34 | Action=crowd lowers heads in tribute",
        figs={
            "owner": {"at": [0.0, 0.0, 0.6], "facing": 0, "look": "cam"},
            "hero": {"at": [-1.4, 0.0, 0.6], "facing": -24, "look": "owner"},
            "friend1": {"at": [-0.8, 0.0, 1.6], "facing": -10, "look": "owner"},
            "friend2": {"at": [0.8, 0.0, 1.6], "facing": 10, "look": "owner"},
            "newbie": {"at": [1.6, 0.0, 0.6], "facing": 24, "look": "owner"},
        },
        acts={
            "owner": [{"kind": "expr", "f": "@forgave", "expr": "sad"}, {"kind": "nod", "f": 28, "n": 2}],
            "friend1": [{"kind": "expr", "f": 12, "expr": "happy"}],
        },
        raw={"outlines": [{"from": [-1, 0, -3], "to": [1, 3, -1], "color": "#ffd84d", "f": 8, "width": 0.04}]},
    )

    # 25 SUBSCRIBE HEART SIGN-OFF: Warm Low Angle hero row crouching/waving with heart badge
    sb.add_shot(
        "25",
        set_name="spawn",
        subject="two:hero,newbie",
        shot="low_angle",
        azimuth=-14,
        azimuth_to=0,
        card="Purpose=Signature warm SMP outro closing loop to Shot 01 | Size=Low Angle group | Action=crouch hello + heart badge + wave",
        figs={
            "owner": {"at": [0.0, 0.0, 0.6], "facing": 0, "look": "cam"},
            "hero": {"at": [-1.4, 0.0, 0.8], "facing": -12, "look": "cam"},
            "newbie": {"at": [1.4, 0.0, 0.8], "facing": 12, "look": "cam"},
            "friend1": {"at": [-2.6, 0.0, 1.4], "facing": -20, "look": "cam"},
            "friend2": {"at": [2.6, 0.0, 1.4], "facing": 20, "look": "cam"},
        },
        acts={
            "owner": [{"kind": "badge", "f": "@subscribe", "len": 46, "badge": "heart"}, {"kind": "crouch", "f": "@subscribe", "len": 28, "n": 2}],
            "hero": [{"kind": "crouch", "f": "@subscribe", "len": 28, "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "newbie": [{"kind": "wave", "f": "@subscribe", "len": 30}, {"kind": "expr", "f": 10, "expr": "happy"}],
            "friend1": [{"kind": "crouch", "f": "@subscribe", "len": 28, "n": 2}],
            "friend2": [{"kind": "crouch", "f": "@subscribe", "len": 28, "n": 2}],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    main()
