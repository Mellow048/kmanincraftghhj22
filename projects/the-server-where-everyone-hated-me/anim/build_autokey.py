#!/usr/bin/env python3
"""Shot choreography for the-server-where-everyone-hated-me — 27 shots, 95.7s
Structure: spawn-day (01-12) -> irl-room (13-18) -> spawn-rally (19-27)
- Gap is x=6..11, z=3..5 at spawn center; far landing at x~14.5
- IRL room isolated with desk/tablet prop
- Bridge rally with slime/honey visual
"""
from __future__ import annotations
import json, sys
from pathlib import Path
PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from safecraft import ShotBuilder

def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("server-lore")

    GAP_WEST = [5.0, 0.0, 5.0]
    GAP_CENTER = [8.5, 0.0, 4.5]
    GAP_EAST = [12.0, 0.0, 4.5]
    GAP_FAR = [16.0, 0.0, 4.5]
    SIGN_BOARD = [1.0, 0.0, 2.5]
    DESK = [3.0, 0.0, -3.5]
    BED = [-6.0, 0.0, -6.0]

    # 01 face_closeup - hook: dies 83 times, stat visible via hud
    sb.add_shot("01", set_name="spawn-day", subject="hero", shot="face_closeup",
        figs={"hero": {"at": GAP_WEST, "facing": -20, "look": "cam"}, "friend": {"at": [3.0,0.0,5.5], "facing": 40}},
        acts={"hero": [{"kind":"expr","f":6,"expr":"worried"}]},
        raw={"hud": {"text": "Deaths: 83", "f0": 6, "f1": 54}})

    # 02 wide - worst parkour label with friend mock
    sb.add_shot("02", set_name="spawn-day", subject="two:hero,friend", shot="wide",
        figs={"hero": {"at": GAP_WEST, "facing": -15}, "friend": {"at": [3.0,0.0,5.5], "facing": -25, "look":"hero"}, "griefer": {"at": [7.0,0.0,5.0], "facing": 15}},
        acts={"friend": [{"kind":"point","f":12,"target":GAP_WEST}], "hero": [{"kind":"headDrop","f":18}]},
        raw={"chatHud": {"lines":[{"f":10,"sender":"Kai","text":"worst parkour ever lol"},{"f":28,"sender":"Alex","text":"83 deaths 💀"}]}})

    # 03 three_quarter - promise: built staircase to sky (tease)
    sb.add_shot("03", set_name="spawn-day", subject="hero", shot="three_quarter", azimuth=20,
        figs={"hero": {"at": GAP_WEST, "facing": 10, "look":"cam"}, "friend": {"at": [5.5,0.0,5.8], "facing": 30}},
        acts={"hero": [{"kind":"lookUp","f":12},{"kind":"expr","f":18,"expr":"worried"}]})

    # 04 over_shoulder - tries gap daily
    sb.add_shot("04", set_name="spawn-day", subject="hero", shot="over_shoulder",
        figs={"hero": {"walk":{"via":[GAP_WEST, GAP_CENTER],"start":4,"speed":0.07},"facing":-90}, "friend": {"at": [2.0,0.0,5.0], "facing":-30}},
        acts={"hero": [{"kind":"fall","f":28}]})

    # 05 two_shot - fell straight down
    sb.add_shot("05", set_name="spawn-day", subject="hero", shot="two_shot",
        figs={"hero": {"at": GAP_WEST, "facing": 5}, "friend": {"at": [3.0,0.0,5.5], "facing": -20}},
        acts={"hero": [{"kind":"hurt","f":12},{"kind":"expr","f":16,"expr":"sad"}]},
        raw={"chatHud": {"lines":[{"f":8,"sender":"Sam","text":"fell again lol"}]}})

    # 06 low_angle - sign do not jump like him
    sb.add_shot("06", set_name="spawn-day", subject="hero", shot="low_angle", elevation=-8,
        figs={"hero": {"at": SIGN_BOARD, "facing": -10, "look":"cam"}, "friend": {"at": [4.0,0.0,4.0], "facing": 20}},
        acts={"hero": [{"kind":"headDrop","f":16}]},
        raw={"signs": [{"at":[1.0,1.0,0.2],"facing":0,"text":"DO NOT\nJUMP LIKE\nHIM","w":1.6,"h":0.9,"post":1.0, "lit":[[0,0.9]]}]},
        shake=[[18,0.06],[30,0.0]])

    # 07 reaction_closeup - chat lol falls
    sb.add_shot("07", set_name="spawn-day", subject="hero", shot="reaction_closeup",
        figs={"hero": {"at": GAP_WEST, "facing": 0}, "friend": {"at": [3.0,0.0,5.5], "facing":-15}},
        acts={"hero": [{"kind":"expr","f":8,"expr":"sad"}]},
        raw={"chatHud": {"lines":[{"f":6,"sender":"Mika","text":"lol"},{"f":14,"sender":"Jay","text":"lol again"}]}})

    # 08 wide - Leo not bad at game (bridge zone)
    sb.add_shot("08", set_name="spawn-day", subject="hero", shot="wide", azimuth=18,
        figs={"hero": {"at": GAP_WEST, "facing": 15}, "owner": {"at": GAP_FAR, "facing": 90, "look":"hero"}},
        acts={"hero": [{"kind":"expr","f":10,"expr":"neutral"}]},
        raw={"chatHud": {"lines":[{"f":8,"text":"Leo joined the game"}]}})

    # 09 three_quarter - cracked tablet where jump button sits
    sb.add_shot("09", set_name="spawn-day", subject="hero", shot="three_quarter", azimuth=-22,
        figs={"hero": {"at": GAP_WEST, "facing": -25}, "friend": {"at": [4.5,0.0,6.0], "facing": 25}},
        acts={"hero": [{"kind":"patChest","f":14}]},
        raw={"cracks": []})

    # 10 dutch - tablet missed finger
    sb.add_shot("10", set_name="spawn-day", subject="hero", shot="dutch", roll=-7,
        figs={"hero": {"at": GAP_WEST, "facing": -10}, "griefer": {"at": [7.5,0.0,5.0], "facing": 25}},
        acts={"hero": [{"kind":"headShake","f":12},{"kind":"expr","f":14,"expr":"worried"}]})

    # 11 over_shoulder - brother ten minutes before dinner
    sb.add_shot("11", set_name="spawn-day", subject="hero", shot="over_shoulder",
        figs={"hero": {"at": GAP_WEST, "facing": 20, "look":"cam"}, "friend": {"at": [3.0,0.0,6.0], "facing":-20}},
        acts={"hero": [{"kind":"talk","f":8,"len":18}]})

    # 12 face_closeup - wanted to reach other side
    sb.add_shot("12", set_name="spawn-day", subject="hero", shot="face_closeup",
        figs={"hero": {"at": GAP_WEST, "facing": 0, "look":"cam"}, "owner": {"at": GAP_FAR, "facing": 85}},
        acts={"hero": [{"kind":"lookUp","f":10},{"kind":"expr","f":16,"expr":"worried"}]})

    # 13 wide - CUT to irl-room: player on other side typed jump noob
    sb.add_shot("13", set_name="irl-room", subject="hero", shot="wide", cut=True,
        figs={"hero": {"at": DESK, "facing": 10}, "griefer": {"at": [6.0,0.0,-4.0], "facing": 90, "look":"hero"}},
        acts={"griefer": [{"kind":"point","f":14,"target":DESK}], "hero": [{"kind":"expr","f":18,"expr":"worried"}]},
        raw={"chatHud": {"lines":[{"f":10,"sender":"Bully","text":"jump noob"}]}})

    # 14 three_quarter - jumped and fell again
    sb.add_shot("14", set_name="irl-room", subject="hero", shot="three_quarter",
        figs={"hero": {"at": DESK, "facing": -20}, "mom": {"at": BED, "facing": -30, "look":"hero"}},
        acts={"hero": [{"kind":"fall","f":18},{"kind":"expr","f":22,"expr":"sad"}]})

    # 15 reaction_closeup - broke dirt block under him (grief)
    sb.add_shot("15", set_name="irl-room", subject="griefer", shot="reaction_closeup",
        figs={"griefer": {"at": [6.0,0.0,-4.0], "facing": 45, "look":"hero"}, "hero": {"at": DESK, "facing": 20, "look":"griefer"}},
        acts={"griefer": [{"kind":"hit","f":12}], "hero": [{"kind":"hurt","f":18}]},
        raw={"blockfx": [{"from":[8,-1,4],"to":[8,-1,4],"taps":[12],"glassy":16}]})

    # 16 dutch - typed sorry and logged off
    sb.add_shot("16", set_name="irl-room", subject="hero", shot="dutch", roll=-6,
        figs={"hero": {"at": DESK, "facing": 0, "look":"cam"}, "griefer": {"at": [7.0,0.0,-4.5], "facing": 30}},
        acts={"hero": [{"kind":"headDrop","f":14},{"kind":"expr","f":18,"expr":"sad"}]},
        raw={"chatHud": {"lines":[{"f":12,"sender":"Leo","text":"sorry"},{"f":30,"text":"Leo left the game"}]}})

    # 17 low_angle - owner saw empty gap next morning? (silence breath)
    sb.add_shot("17", set_name="irl-room", subject="owner", shot="low_angle", elevation=-6,
        figs={"owner": {"at": DESK, "facing": -10, "look":"cam"}, "hero": {"at": BED, "facing": 25}},
        acts={"owner": [{"kind":"badge","f":12,"badge":"!"},{"kind":"expr","f":16,"expr":"shock"}]})

    # 18 two_shot - owner checked death logs 83 falls (still irl-room, discovery)
    sb.add_shot("18", set_name="irl-room", subject="owner", shot="two_shot",
        figs={"owner": {"at": [2.0,0.0,-5.0], "facing": -25, "look":"hero"}, "hero": {"at": DESK, "facing": 25, "look":"owner"}},
        acts={"owner": [{"kind":"point","f":12,"target":DESK}], "hero": [{"kind":"talk","f":18,"len":20}]})

    # 19 wide - CUT to spawn-rally: knew exactly what to do (rally start)
    sb.add_shot("19", set_name="spawn-rally", subject="owner", shot="wide", cut=True,
        figs={"owner": {"at": GAP_WEST, "facing": -20, "look":"hero"}, "hero": {"at": GAP_CENTER, "facing": 20, "look":"owner"}, "friend": {"at": [2.0,0.0,5.5], "facing":-15}},
        acts={"owner": [{"kind":"expr","f":8,"expr":"happy"},{"kind":"wave","f":18}]},
        raw={"chatHud": {"lines":[{"f":10,"sender":"Owner","text":"we build a bridge!"}]}})

    # 20 three_quarter - slime block can hold you
    sb.add_shot("20", set_name="spawn-rally", subject="owner", shot="three_quarter",
        figs={"owner": {"at": GAP_WEST, "facing": 15, "look":"hero"}, "hero": {"at": GAP_CENTER, "facing": -10, "look":"owner"}},
        acts={"owner": [{"kind":"present","f":12,"target":GAP_CENTER}]},
        raw={"items": [{"item":"slime_ball","from":[6,0.5,4],"land":[8,0,4],"f":14,"dur":10}]})

    # 21 over_shoulder - bounces you back up
    sb.add_shot("21", set_name="spawn-rally", subject="hero", shot="over_shoulder",
        figs={"hero": {"at": GAP_WEST, "facing": -25, "look":"owner"}, "owner": {"at": [2.0,0.0,5.0], "facing": -15}},
        acts={"hero": [{"kind":"armsUp","f":14},{"kind":"expr","f":18,"expr":"excited"}]})

    # 22 wide - every player built staircase
    sb.add_shot("22", set_name="spawn-rally", subject="two:hero,friend", shot="wide",
        figs={"hero": {"at": GAP_WEST, "facing": -20}, "friend": {"at": [3.0,0.0,5.5], "facing":-20, "look":"hero"}, "owner": {"at": [5.0,0.0,5.8], "facing": 20}},
        acts={"friend": [{"kind":"place","f":14,"target":GAP_CENTER}], "hero": [{"kind":"wave","f":22}]},
        raw={"waves": []})

    # 23 two_shot - honey blocks so no one slip
    sb.add_shot("23", set_name="spawn-rally", subject="hero", shot="two_shot",
        figs={"hero": {"at": GAP_CENTER, "facing": 10, "look":"friend"}, "friend": {"at": [3.5,0.0,5.5], "facing":-10, "look":"hero"}},
        acts={"friend": [{"kind":"place","f":12,"target":GAP_CENTER}], "hero": [{"kind":"nod","f":18,"n":1}]})

    # 24 reaction_closeup - Leo logged back on, ran across
    sb.add_shot("24", set_name="spawn-rally", subject="hero", shot="reaction_closeup",
        figs={"hero": {"walk":{"via":[GAP_WEST, GAP_FAR],"start":4,"speed":0.09},"facing":-90}, "friend": {"at": [6.5,0.0,5.5], "facing":-15}},
        acts={"hero": [{"kind":"expr","f":6,"expr":"happy"}]})

    # 25 face_closeup - did not fall once
    sb.add_shot("25", set_name="spawn-rally", subject="hero", shot="face_closeup",
        figs={"hero": {"at": GAP_FAR, "facing": 0, "look":"cam"}, "friend": {"at": [10.0,0.0,4.5], "facing": 30, "look":"hero"}},
        acts={"hero": [{"kind":"armsUp","f":10},{"kind":"expr","f":12,"expr":"happy_tears"}]})

    # 26 wide - i made it chat cheered + sign jump with Leo
    sb.add_shot("26", set_name="spawn-rally", subject="two:hero,friend", shot="wide",
        figs={"hero": {"at": GAP_FAR, "facing": -15, "look":"friend"}, "friend": {"at": [10.0,0.0,4.5], "facing":-15, "look":"hero"}, "owner": {"at": [5.0,0.0,5.0], "facing":-10}},
        acts={"hero": [{"kind":"wave","f":12}]},
        raw={"chatHud": {"lines":[{"f":8,"sender":"Leo","text":"i made it!"},{"f":18,"sender":"Server","text":"<3 <3 <3"}]},
             "signs": [{"at":[1.0,1.0,0.2],"facing":0,"text":"JUMP WITH\nLEO!","w":1.6,"h":0.9,"post":1.0,"lit":[[0,0.95]]}]})

    # 27 three_quarter - subscribe if you would build a bridge too (CTA)
    sb.add_shot("27", set_name="spawn-rally", subject="hero", shot="three_quarter", azimuth=18,
        figs={"hero": {"at": GAP_FAR, "facing": -12, "look":"cam"}, "friend": {"at": [10.0,0.0,4.5], "facing": 20, "look":"hero"}, "owner": {"at": [5.0,0.0,5.0], "facing":-10}},
        acts={"hero": [{"kind":"wave","f":12},{"kind":"expr","f":16,"expr":"happy"}]})

    sb.write(proj_dir)

if __name__ == "__main__":
    build_autokey(PROJ)
