#!/usr/bin/env python3
"""
Remastered 25-shot kinetic animation & Shot Cards for why-the-rarest-ore-is-worthless (`explainer`).
Fixes ALL statue acting, buried `sterling`, and static cameras:
  - Felint actively mines emerald & diamond veins in `mine` (`mine` act + spark bursts + held pickaxe/ores).
  - Persistent cast per scene: `mine` = {felint}; `hall` = {felint, sterling, trader, zv} (ZERO popping!).
  - Kinetic trading hall comedy: Sterling smugly hits Redstone Emerald Printer (`press` + emerald `items` shower),
    `zv` cures (`glints` + `shrug`/`nod`), `trader` trades sticks/wheat/paper, prices inflate (`PRICES UP`, `1 -> 2 -> 5`,
    `SUPPLY x DEMAND`, `WATER = FREE` via valid `texts` with `"face": "+z"` & standing `signs`), ending on seamless loop.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder

CAST = {
    "felint": {"mob": "player", "skin": "wide/felint", "h": 1.8},
    "sterling": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
    "zv": {"mob": "zombie_villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "trader": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
}


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("explainer", cast=CAST, default_set="hall")

    # 01 HOOK: Punchy opener in gleaming trading hall — Sterling grinning beside emerald vault while Felint holds raw ore!
    sb.add_shot(
        "01",
        set_name="hall",
        subject="two:felint,sterling",
        shot="two_shot",
        fov=58,
        headroom=0.26,
        elevation=10,
        elevation_to=6,
        azimuth=-12,
        azimuth_to=10,
        card="Purpose=Visual thesis hook in 1.7s: Value explained | Size=Low 2-shot | Action=Felint presents emerald ore while Sterling grins smugly",
        figs={
            "felint": {"walk": {"via": [[-2.0, 0.0, 1.2], [-1.2, 0.0, 2.0]], "start": 0, "speed": 0.08}, "facing": -12, "look": "cam"},
            "sterling": {"walk": {"via": [[2.0, 0.0, 1.2], [1.2, 0.0, 1.8]], "start": 2, "speed": 0.08}, "facing": 14, "look": "cam"},
            "trader": {"at": [-4.4, 0.0, 1.6], "facing": -20, "look": "sterling"},
            "zv": {"at": [-3.2, 0.0, 2.4], "facing": -18, "look": "felint"},
        },
        acts={
            "felint": [{"kind": "present", "f": "@value", "len": 24, "target": [-0.2, 1.3, 3.0]}, {"kind": "expr", "f": 4, "expr": "excited"}],
            "sterling": [{"kind": "armsCrossed", "f": 8, "len": 30}, {"kind": "expr", "f": 6, "expr": "happy"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "emerald"}], "sterling": [{"f": 0, "item": "diamond"}]},
            "texts": [{"at": [0.0, 3.0, -5.0], "face": "+z", "text": "VALUE?", "color": "#ffd84d", "lights": [{"word": 0, "f": "@value"}]}],
        },
    )

    # 02 THIS IS EMERALD ORE: Cut -> Deep deepslate mine! Macro tight reveal on glowing emerald vein & Felint swinging pickaxe!
    sb.add_shot(
        "02",
        set_name="mine",
        cut=True,
        subject="felint",
        shot="three_quarter",
        azimuth=-155,
        azimuth_to=-140,
        card="Purpose=Show emerald ore rarity in dark mine | Size=3/4 | Action=Felint mines vein with emerald spark burst & glint",
        figs={
            "felint": {"walk": {"via": [[-1.2, 0.0, -2.0], [-0.4, 0.0, -2.4]], "start": 0, "speed": 0.08}, "facing": -135, "look": "cam"},
        },
        acts={
            "felint": [{"kind": "mine", "f": "@rarest", "len": 28, "target": spots["mine_vein"]}, {"kind": "expr", "f": "@rarest", "expr": "excited"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "diamond_pickaxe"}]},
            "outlines": [{"from": [-1, 1, -4], "to": [1, 3, -4], "color": "#2ce66b", "f": 6, "width": 0.05}],
            "bursts": [{"f": "@rarest", "at": [0.0, 1.6, -3.4], "colors": ["#2ce66b", "#9effb8", "#ffffff"], "n": 14}],
            "glints": [{"actor": "felint", "f": "@rarest", "kind": "joy"}],
        },
    )

    # 03 WORTH LESS THAN BREAD: Cut -> Hall OTS Right! Bread sits on counter & Sterling carelessly tosses a tiny emerald worth less than bread!
    sb.add_shot(
        "03",
        set_name="hall",
        cut=True,
        subject="sterling",
        shot="ots_right",
        azimuth=-24,
        azimuth_to=-10,
        card="Purpose=Sharp comedic irony: rarest gem worth less than bread | Size=OTS Right | Action=Sterling shrugs & tosses emerald beside bread counter",
        figs={
            "sterling": {"at": [1.0, 0.0, 1.4], "facing": 24, "look": "felint"},
            "felint": {"at": [-1.2, 0.0, 2.2], "facing": -32, "look": "sterling"},
            "trader": {"at": spots["trader_spot"], "facing": -25, "look": "sterling"},
            "zv": {"at": spots["zv_spot"], "facing": -20, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "shrug", "f": "@bread"}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "felint": [{"kind": "doubleTake", "f": "@bread"}, {"kind": "expr", "f": "@bread", "expr": "shock"}],
        },
        raw={
            "held": {"sterling": [{"f": 0, "item": "emerald"}], "felint": [{"f": 0, "item": "bread"}]},
            "items": [{"item": "emerald", "from": [0.9, 1.2, 1.4], "land": [0.2, 0.3, -2.5], "f": "@bread", "dur": 14}],
        },
    )

    # 04 RARER THAN DIAMOND. CHEAPER THAN DIRT. HOW?: Cut -> Mine Dutch reaction angle onto baffled Felint holding emerald & dirt!
    sb.add_shot(
        "04",
        set_name="mine",
        cut=True,
        subject="felint",
        shot="dutch",
        azimuth=-24,
        azimuth_to=18,
        roll=-6,
        roll_to=4,
        card="Purpose=Core paradox hook | Size=Dutch | Action=Felint shrugs & drops head holding worthless emerald",
        figs={
            "felint": {"walk": {"via": [[-0.6, 0.0, -1.8], [0.2, 0.0, -1.4]], "start": 0, "speed": 0.06}, "facing": 12, "look": "cam"},
        },
        acts={
            "felint": [{"kind": "shrug", "f": "@how"}, {"kind": "armsUp", "f": "@how+10", "len": 24}, {"kind": "expr", "f": "@how", "expr": "worried"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "emerald"}]},
            "outlines": [{"from": [3, 1, -4], "to": [5, 3, -3], "color": "#4df0ff", "f": 6, "width": 0.05}],
        },
    )

    # 05 MINED FOR DAYS: High angle kinetic mining frenzy ending with ONE emerald block popping out!
    sb.add_shot(
        "05",
        set_name="mine",
        subject="felint",
        shot="high_angle",
        elevation=26,
        elevation_to=18,
        azimuth=124,
        azimuth_to=158,
        card="Purpose=Establish Felint's hard grind for 1 emerald | Size=High Angle | Action=Felint swings pickaxe hard into vein & catches dropped emerald",
        figs={
            "felint": {"walk": {"via": [[0.8, 0.0, -1.4], [0.2, 0.0, -2.2]], "start": 0, "speed": 0.08}, "facing": 143, "look": "cam"},
        },
        acts={
            "felint": [{"kind": "mine", "f": "@mined", "len": 32, "target": spots["mine_vein"]}, {"kind": "wipeBrow", "f": "@emerald"}, {"kind": "expr", "f": "@emerald", "expr": "happy"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "diamond_pickaxe"}, {"f": "@emerald", "item": "emerald"}]},
            "bursts": [{"f": "@emerald", "at": [0.0, 1.5, -3.4], "colors": ["#2ce66b", "#ffffff"], "n": 14}],
        },
        shake=[["@emerald", 0.14], ["@emerald+10", 0.0]],
    )

    # 06 HELD LIKE A TROPHY: Heroic low-angle triumph as Felint raises gleaming gem sky-high
    sb.add_shot(
        "06",
        set_name="mine",
        subject="felint",
        shot="low_angle",
        elevation=18,
        elevation_to=10,
        azimuth=-22,
        azimuth_to=14,
        card="Purpose=Peak delusion before crash | Size=Low Angle | Action=Felint lifts trophy emerald with excited jump & glint",
        figs={
            "felint": {"at": [0.0, 0.0, -1.6], "facing": -10, "look": "cam"},
        },
        acts={
            "felint": [{"kind": "armsUp", "f": "@trophy", "len": 32}, {"kind": "bounce", "f": "@rich", "len": 22}, {"kind": "expr", "f": 4, "expr": "excited"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "emerald"}]},
            "glints": [{"actor": "felint", "f": "@rich", "kind": "joy"}],
            "speedlines": {"dir": "up", "keys": [[0, 0.0], [10, 0.55], [48, 0.55], [68, 0.0]]},
        },
    )

    # 07 RAN TO TRADING HALL: Cut -> Lead front camera tracking backwards as Felint sprints proudly through hall doors!
    sb.add_shot(
        "07",
        set_name="hall",
        cut=True,
        subject="felint",
        shot="lead_front",
        azimuth=18,
        azimuth_to=-8,
        card="Purpose=Energetic location arrival | Size=Lead Front | Action=Felint jogs briskly center hall waving emerald",
        figs={
            "felint": {"walk": {"via": [[-1.6, 0.0, 0.6], [-1.2, 0.0, 2.2]], "start": 0, "speed": 0.11}, "facing": -12, "look": "sterling"},
            "sterling": {"at": [1.4, 0.0, 1.8], "facing": 28, "look": "felint"},
            "trader": {"at": spots["trader_spot"], "facing": -25, "look": "felint"},
            "zv": {"at": spots["zv_spot"], "facing": -20, "look": "felint"},
        },
        acts={
            "felint": [{"kind": "present", "f": "@hall", "len": 20, "target": [1.4, 1.3, 1.8]}, {"kind": "expr", "f": 2, "expr": "excited"}],
        },
        raw={"held": {"felint": [{"f": 0, "item": "emerald"}]}},
    )

    # 08 STERLING SMILED AT THE LITTLE ORE: OTS Left past Felint onto smug boss Sterling!
    sb.add_shot(
        "08",
        set_name="hall",
        subject="sterling",
        shot="ots_left",
        azimuth=24,
        azimuth_to=12,
        card="Purpose=Introduce villainous economist boss Sterling cleanly | Size=OTS Left | Action=Sterling crosses arms smirking at Felint's tiny emerald",
        figs={
            "sterling": {"at": [1.2, 0.0, 1.6], "facing": 48, "look": "felint"},
            "felint": {"at": [-1.2, 0.0, 2.4], "facing": -45, "look": "sterling"},
            "trader": {"at": spots["trader_spot"], "facing": -25, "look": "sterling"},
            "zv": {"at": spots["zv_spot"], "facing": -20, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "armsCrossed", "f": 6, "len": 40}, {"kind": "headShake", "f": "@smiled"}, {"kind": "expr", "f": "@smiled", "expr": "happy"}],
            "felint": [{"kind": "expr", "f": "@smiled", "expr": "worried"}],
        },
        raw={"held": {"felint": [{"f": 0, "item": "emerald"}]}},
    )

    # 09 EMERALD PRINTER ON!: Three-quarter kinetic dash as Sterling hits printer control & emerald outline blazes!
    sb.add_shot(
        "09",
        set_name="hall",
        subject="sterling",
        shot="three_quarter",
        azimuth=92,
        azimuth_to=124,
        card="Purpose=Kick off exponential inflation reveal | Size=3/4 | Action=Sterling strides to redstone printer & slams switch",
        figs={
            "sterling": {"walk": {"via": [[1.2, 0.0, 1.6], [-2.0, 0.0, 0.4]], "start": 0, "speed": 0.14}, "facing": 110, "look": "cam"},
            "felint": {"at": [0.2, 0.0, 2.2], "facing": 24, "look": "sterling"},
            "trader": {"at": spots["trader_spot"], "facing": -25, "look": "sterling"},
            "zv": {"at": spots["zv_spot"], "facing": -20, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "press", "f": "@printer", "target": spots["printer_ctrl"], "len": 18}, {"kind": "expr", "f": "@printer", "expr": "excited"}],
            "felint": [{"kind": "doubleTake", "f": "@printer"}],
        },
        raw={
            "outlines": [{"from": [-5, 0, -3], "to": [-3, 3, -1], "color": "#2ce66b", "f": "@printer", "width": 0.06}],
            "bursts": [{"f": "@printer", "at": [-3.0, 1.2, -0.5], "colors": ["#2ce66b", "#ff3b30", "#ffd84d"], "n": 16}],
        },
        shake=[["@printer", 0.16], ["@printer+10", 0.0]],
    )

    # 10 STICKS, WHEAT, PAPER: Two-shot at western villager trade stall as items rain into emeralds!
    sb.add_shot(
        "10",
        set_name="hall",
        subject="two:trader,sterling",
        shot="two_shot",
        fov=56,
        azimuth=-10,
        azimuth_to=10,
        card="Purpose=Visualize effortless farm-to-emerald loop | Size=2-Shot | Action=Sterling swaps sticks/wheat/paper with trader as emeralds spit out",
        figs={
            "trader": {"at": [-4.4, 0.0, 1.8], "facing": -16, "look": "sterling"},
            "sterling": {"walk": {"via": [[-2.0, 0.0, 0.6], [-2.6, 0.0, 1.8]], "start": 0, "speed": 0.09}, "facing": 28, "look": "trader"},
            "felint": {"at": [0.4, 0.0, 1.6], "facing": 30, "look": "trader"},
            "zv": {"at": [-5.8, 0.0, 0.4], "facing": -15, "look": "trader"},
        },
        acts={
            "sterling": [{"kind": "present", "f": "@sticks", "len": 16, "target": [-4.4, 1.2, 1.8]}, {"kind": "present", "f": "@paper", "len": 16, "target": [-4.4, 1.2, 1.8]}],
            "trader": [{"kind": "nod", "f": "@wheat", "n": 2}, {"kind": "expr", "f": "@wheat", "expr": "happy"}],
            "felint": [{"kind": "expr", "f": 24, "expr": "worried"}],
        },
        raw={
            "held": {"sterling": [{"f": 0, "item": "stick"}, {"f": "@wheat", "item": "wheat"}, {"f": "@paper", "item": "paper"}], "trader": [{"f": 0, "item": "emerald"}]},
            "items": [
                {"item": "emerald", "from": [-4.4, 1.2, 1.8], "land": [-3.4, 0.25, 1.9], "f": "@sticks", "dur": 12},
                {"item": "emerald", "from": [-4.4, 1.2, 1.8], "land": [-3.2, 0.25, 2.2], "f": "@wheat", "dur": 12},
                {"item": "emerald", "from": [-4.4, 1.2, 1.8], "land": [-3.0, 0.25, 1.6], "f": "@paper", "dur": 12},
            ],
        },
    )

    # 11 CURE ZOMBIE VILLAGER: Reaction closeup on zombie villager transforming/cheering with green-gold healing burst!
    sb.add_shot(
        "11",
        set_name="hall",
        subject="zv",
        shot="reaction_closeup",
        azimuth=-24,
        azimuth_to=-8,
        card="Purpose=Explain infinite 1-emerald discount mechanic visually | Size=Reaction CU on zv | Action=Sterling tosses potion/apple & zv shakes then beams happily",
        figs={
            "zv": {"at": [-4.2, 0.0, 2.8], "facing": -12, "look": "cam"},
            "sterling": {"at": [-2.8, 0.0, 1.8], "facing": 42, "look": "zv"},
            "trader": {"at": [-5.2, 0.0, 1.4], "facing": -20, "look": "zv"},
            "felint": {"at": [0.4, 0.0, 2.2], "facing": 30, "look": "zv"},
        },
        acts={
            "zv": [{"kind": "twitch" if False else "doubleTake", "f": "@cure"}, {"kind": "nod", "f": "@nothing", "n": 2}, {"kind": "expr", "f": "@cure", "expr": "happy"}],
            "sterling": [{"kind": "thumbsUp", "f": "@nothing", "len": 22}],
        },
        raw={
            "held": {"sterling": [{"f": 0, "item": "golden_apple"}], "zv": [{"f": "@nothing", "item": "emerald"}]},
            "bursts": [{"f": "@cure", "at": [-4.2, 1.2, 2.8], "colors": ["#ffd84d", "#ff4da6", "#2ce66b"], "n": 18}],
            "glints": [{"actor": "zv", "f": "@cure", "kind": "realise"}],
        },
    )

    # 12 ONE STACK AN HOUR: High angle down on Sterling hauling giant emerald cascade while Felint winces!
    sb.add_shot(
        "12",
        set_name="hall",
        subject="sterling",
        shot="high_angle",
        elevation=28,
        elevation_to=20,
        azimuth=18,
        azimuth_to=-12,
        card="Purpose=Scale output rate visually (64/hr fountain!) | Size=High Angle | Action=Sterling tosses armfuls of printed emeralds",
        figs={
            "sterling": {"walk": {"via": [[-2.8, 0.0, 1.8], [-1.0, 0.0, 1.2]], "start": 0, "speed": 0.09}, "facing": -18, "look": "cam"},
            "zv": {"at": [-4.2, 0.0, 2.4], "facing": -25, "look": "sterling"},
            "trader": {"at": [-5.2, 0.0, 1.4], "facing": -20, "look": "sterling"},
            "felint": {"at": [0.8, 0.0, 2.4], "facing": 35, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "armsUp", "f": "@stack", "len": 24}, {"kind": "expr", "f": 4, "expr": "excited"}],
            "felint": [{"kind": "headGrab", "f": "@stack", "len": 24}, {"kind": "expr", "f": "@stack", "expr": "worried"}],
        },
        raw={
            "items": [
                {"item": "emerald", "from": [-3.6, 1.3, 1.8], "land": [-1.4, 0.3, 1.4], "f": 4, "dur": 12},
                {"item": "emerald", "from": [-3.6, 1.3, 1.8], "land": [-0.8, 0.3, 1.6], "f": 14, "dur": 12},
                {"item": "emerald", "from": [-3.6, 1.3, 1.8], "land": [-1.2, 0.3, 0.8], "f": "@stack", "dur": 12},
                {"item": "emerald", "from": [-3.6, 1.3, 1.8], "land": [-0.6, 0.3, 1.0], "f": "@stack+6", "dur": 12},
            ],
        },
    )

    # 13 TEN VILLAGERS A CHEST FULL: Low angle over glowing giant emerald vault wall on northeast hall!
    sb.add_shot(
        "13",
        set_name="hall",
        subject="sterling",
        shot="low_angle",
        elevation=14,
        elevation_to=8,
        azimuth=-88,
        azimuth_to=-62,
        card="Purpose=Overwhelming vault supply scale | Size=Low Angle | Action=Sterling gestures heroically toward 4-high emerald blocks vault",
        figs={
            "sterling": {"walk": {"via": [[1.6, 0.0, -2.6], [3.0, 0.0, -2.2]], "start": 0, "speed": 0.09}, "facing": -74, "look": "cam"},
            "felint": {"at": [0.4, 0.0, 0.2], "facing": -30, "look": "sterling"},
            "trader": {"at": [-4.8, 0.0, 1.4], "facing": -20, "look": "sterling"},
            "zv": {"at": [-3.8, 0.0, 2.2], "facing": -20, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "point", "f": "@chest", "target": spots["vault_center"], "len": 28}, {"kind": "expr", "f": 4, "expr": "excited"}],
            "felint": [{"kind": "lookUp", "f": 18, "len": 26}],
        },
        raw={
            "outlines": [{"from": [5, 0, -5], "to": [10, 4, -2], "color": "#2ce66b", "f": 6, "width": 0.05}],
        },
    )

    # 14 POCKET CHANGE: Dolly zoom dread shot crushing onto devastated Felint staring at his 1 emerald!
    sb.add_shot(
        "14",
        set_name="hall",
        subject="felint",
        shot="dolly_zoom",
        fov=50,
        fov_to=62,
        azimuth=18,
        azimuth_to=-12,
        card="Purpose=Emotional deflation hit! | Size=Dolly Zoom | Action=Felint looks down at tiny emerald in hands & slumps",
        figs={
            "felint": {"at": [0.2, 0.0, 0.4], "facing": 0, "look": "cam"},
            "sterling": {"at": [2.2, 0.0, 0.4], "facing": 24, "look": "felint"},
            "trader": {"at": [-4.8, 0.0, 1.4], "facing": -20, "look": "felint"},
            "zv": {"at": [-3.8, 0.0, 2.2], "facing": -20, "look": "felint"},
        },
        acts={
            "felint": [{"kind": "lookHands", "f": 4, "len": 30}, {"kind": "headDrop", "f": "@change"}, {"kind": "expr", "f": "@change", "expr": "sad"}],
        },
        raw={"held": {"felint": [{"f": 0, "item": "emerald"}]}},
    )

    # 15 FLOODED WITH EMERALDS. DOUBLED. TRIPLED: Three-quarter wall reveal with PRICES UP neon text + emerald shower!
    sb.add_shot(
        "15",
        set_name="hall",
        subject="sterling",
        shot="three_quarter",
        azimuth=20,
        azimuth_to=-14,
        elevation=10,
        elevation_to=6,
        card="Purpose=Show price inflation dynamically on quartz wall | Size=3/4 | Action=Sterling steps south while PRICES UP flashes + emeralds cascade",
        figs={
            "sterling": {"walk": {"via": [[1.4, 0.0, 0.2], [1.2, 0.0, 1.0]], "start": 0, "speed": 0.07}, "facing": 12, "look": "cam"},
            "felint": {"at": [-1.2, 0.0, 2.0], "facing": -12, "look": "sterling"},
            "trader": {"at": [-4.6, 0.0, 1.4], "facing": -20, "look": "sterling"},
            "zv": {"at": [-3.6, 0.0, 2.2], "facing": -20, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "armsUp", "f": "@doubled", "len": 32}, {"kind": "talk", "f": "@doubled", "len": 36}, {"kind": "expr", "f": 4, "expr": "excited"}],
            "felint": [{"kind": "panicJump", "f": "@tripled"}, {"kind": "expr", "f": "@doubled", "expr": "shock"}],
        },
        raw={
            "texts": [{"at": [0.0, 3.0, -5.0], "face": "+z", "text": "PRICES UP", "color": "#ff5555", "lights": [{"word": 0, "f": "@doubled"}, {"word": 1, "f": "@tripled"}]}],
            "items": [
                {"item": "emerald", "from": [-2.0, 2.6, -2.0], "land": [-0.8, 0.25, 0.6], "f": 6, "dur": 16},
                {"item": "emerald", "from": [0.0, 2.6, -2.0], "land": [0.4, 0.25, 0.8], "f": "@doubled", "dur": 16},
                {"item": "emerald", "from": [2.0, 2.6, -2.0], "land": [1.8, 0.25, 1.0], "f": "@tripled", "dur": 16},
            ],
        },
        shake=[["@tripled", 0.14], ["@tripled+10", 0.0]],
    )

    # 16 BREAD COST ONE -> TWO -> FIVE: Tight closeup on north wall & bread counter lighting "1   2   5" word-by-word!
    sb.add_shot(
        "16",
        set_name="hall",
        subject="felint",
        shot="face_closeup",
        azimuth=-18,
        azimuth_to=12,
        card="Purpose=Crystal-clear inflation punchline with wall counter | Size=Face CU | Action=1 -> 2 -> 5 snaps on behind shocked Felint clutching 1 loaf",
        figs={
            "felint": {"walk": {"via": [[-0.6, 0.0, 0.2], [-0.2, 0.0, 1.0]], "start": 0, "speed": 0.08}, "facing": 8, "look": "cam"},
            "sterling": {"at": [2.2, 0.0, 0.8], "facing": 24, "look": "felint"},
            "trader": {"at": [-4.6, 0.0, 1.4], "facing": -20, "look": "felint"},
            "zv": {"at": [-3.6, 0.0, 2.2], "facing": -20, "look": "felint"},
        },
        acts={
            "felint": [{"kind": "shrug", "f": "@five"}, {"kind": "expr", "f": "@two", "expr": "shock"}],
            "sterling": [{"kind": "nod", "f": "@five", "n": 2}, {"kind": "expr", "f": 10, "expr": "happy"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "bread"}]},
            "texts": [{"at": [0.0, 2.9, -5.0], "face": "+z", "text": "1  2  5", "color": "#ffd84d", "lights": [{"word": 0, "f": "@one"}, {"word": 1, "f": "@two"}, {"word": 2, "f": "@five"}]}],
        },
    )

    # 17 BOUGHT LESS THAN BEFORE: Quick punchy reaction closeup on stunned Felint
    sb.add_shot(
        "17",
        set_name="hall",
        subject="felint",
        shot="reaction_closeup",
        azimuth=16,
        azimuth_to=4,
        card="Purpose=Hold beat on inflation punchline | Size=Reaction CU | Action=Felint shakes head in disbelief",
        figs={
            "felint": {"at": [-0.2, 0.0, 1.2], "facing": 0, "look": "cam"},
            "sterling": {"at": [2.0, 0.0, 0.6], "facing": 22, "look": "felint"},
            "trader": {"at": [-4.6, 0.0, 1.4], "facing": -20, "look": "felint"},
            "zv": {"at": [-3.6, 0.0, 2.2], "facing": -20, "look": "felint"},
        },
        acts={
            "felint": [{"kind": "headShake", "f": 6}, {"kind": "giveUp", "f": "@less", "len": 26}, {"kind": "expr", "f": 2, "expr": "sad"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "emerald"}]},
            "signs": [{"at": [-2.2, 0.0, -2.6], "facing": 15, "text": "BREAD\n5 EMERALDS", "w": 1.8, "h": 0.9, "post": 1.1, "appear": 2, "lit": [[0, 0.95]]}],
        },
    )

    # 18 THE SECRET: OTS Right past Felint onto lecturing professor Sterling stepping forward with emerald & diamond
    sb.add_shot(
        "18",
        set_name="hall",
        subject="sterling",
        shot="ots_right",
        azimuth=-24,
        azimuth_to=-10,
        card="Purpose=Shift from story to economic rule cleanly | Size=OTS Right on Sterling | Action=Sterling steps center pointing at SUPPLY vs DEMAND wall",
        figs={
            "sterling": {"walk": {"via": [[2.0, 0.0, -1.2], [0.8, 0.0, 0.4]], "start": 0, "speed": 0.08}, "facing": 18, "look": "cam"},
            "felint": {"at": [-1.8, 0.0, 1.4], "facing": -24, "look": "sterling"},
            "trader": {"at": [-4.6, 0.0, 1.4], "facing": -20, "look": "sterling"},
            "zv": {"at": [-3.6, 0.0, 2.2], "facing": -20, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "idea", "f": "@secret"}, {"kind": "talk", "f": "@secret", "len": 36}, {"kind": "expr", "f": 6, "expr": "excited"}],
            "felint": [{"kind": "nod", "f": "@secret+12"}],
        },
        raw={
            "glints": [{"actor": "sterling", "f": "@secret", "kind": "realise"}],
            "texts": [{"at": [0.0, 3.0, -5.0], "face": "+z", "text": "VALUE RULE", "color": "#4df0ff", "lights": [{"word": 0, "f": "@secret"}, {"word": 1, "f": "@secret+10"}]}],
        },
    )

    # 19 HOW MUCH EXISTS VS WANT IT: Two-shot lecture at wall illuminating "SUPPLY  X  DEMAND" on quartz!
    sb.add_shot(
        "19",
        set_name="hall",
        subject="two:sterling,felint",
        shot="two_shot",
        fov=54,
        azimuth=-16,
        azimuth_to=14,
        card="Purpose=Core economic equation on physical wall | Size=2-Shot | Action=Sterling & Felint point out SUPPLY & DEMAND lighting up",
        figs={
            "sterling": {"at": [1.0, 0.0, 0.6], "facing": 12, "look": "cam"},
            "felint": {"at": [-1.0, 0.0, 0.8], "facing": -12, "look": "cam"},
            "trader": {"at": [-4.6, 0.0, 1.4], "facing": -20, "look": "cam"},
            "zv": {"at": [-3.6, 0.0, 2.2], "facing": -20, "look": "cam"},
        },
        acts={
            "sterling": [{"kind": "armsUp", "f": "@exists", "len": 22}, {"kind": "talk", "f": "@want", "len": 24}],
            "felint": [{"kind": "idea", "f": "@want"}, {"kind": "nod", "f": "@want+6", "n": 2}, {"kind": "expr", "f": "@want", "expr": "happy"}],
        },
        raw={
            "texts": [{"at": [0.0, 3.0, -5.0], "face": "+z", "text": "SUPPLY X DEMAND", "color": "#ffd84d", "lights": [{"word": 0, "f": "@exists"}, {"word": 2, "f": "@want"}]}],
        },
    )

    # 20 DIAMOND MORE COMMON THAN EMERALD: Cut -> Mine Low Angle onto glowing cyan diamond ore vein & Felint mining!
    sb.add_shot(
        "20",
        set_name="mine",
        cut=True,
        subject="felint",
        shot="low_angle",
        elevation=14,
        elevation_to=8,
        azimuth=-128,
        azimuth_to=-108,
        card="Purpose=Concrete proof: diamond vein richer than emerald! | Size=Low Angle | Action=Felint swings pickaxe into glowing cyan diamond cluster",
        figs={
            "felint": {"walk": {"via": [[1.4, 0.0, -1.8], [3.2, 0.0, -2.2]], "start": 0, "speed": 0.10}, "facing": -103, "look": "cam"},
        },
        acts={
            "felint": [{"kind": "mine", "f": "@diamond", "len": 26, "target": spots["diamond_vein"]}, {"kind": "expr", "f": "@diamond", "expr": "excited"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "diamond_pickaxe"}]},
            "outlines": [{"from": [3, 1, -4], "to": [5, 3, -4], "color": "#4df0ff", "f": 4, "width": 0.05}],
            "bursts": [{"f": "@diamond", "at": [3.5, 1.6, -3.4], "colors": ["#4df0ff", "#ffffff"], "n": 14}],
        },
    )

    # 21 CANNOT PRINT DIAMONDS: Tight ECU on gleaming cyan diamond in Felint's hand with sparkle glint!
    sb.add_shot(
        "21",
        set_name="mine",
        subject="face:felint",
        shot="ecu_eye",
        azimuth=-16,
        azimuth_to=14,
        card="Purpose=Explain why scarcity locks diamond value high | Size=ECU Eye | Action=Felint presents sparkling uncuttable diamond & nods",
        figs={
            "felint": {"at": [3.2, 0.0, -1.6], "facing": 0, "look": "cam"},
        },
        acts={
            "felint": [{"kind": "present", "f": "@dear", "len": 26, "target": [3.2, 1.3, 0.2]}, {"kind": "nod", "f": "@dear+10", "n": 2}, {"kind": "expr", "f": 6, "expr": "excited"}],
        },
        raw={
            "held": {"felint": [{"f": 0, "item": "diamond"}]},
            "glints": [{"actor": "felint", "f": "@dear", "kind": "joy"}],
        },
    )

    # 22 WATER IS FREE: Cut -> Hall High Angle over glowing light-blue water pool & WATER = FREE sign!
    sb.add_shot(
        "22",
        set_name="hall",
        cut=True,
        subject="sterling",
        shot="high_angle",
        elevation=28,
        elevation_to=20,
        azimuth=-32,
        azimuth_to=-56,
        card="Purpose=Second counterexample: infinite supply kills price! | Size=High Angle | Action=Sterling splashes/points at bright water pool beside WATER = FREE sign",
        figs={
            "sterling": {"walk": {"via": [[3.6, 0.0, 0.2], [4.0, 0.0, 0.6]], "start": 0, "speed": 0.07}, "facing": -45, "look": "cam"},
            "felint": {"at": [-1.2, 0.0, 2.0], "facing": -28, "look": "sterling"},
            "trader": {"at": [-4.6, 0.0, 1.4], "facing": -20, "look": "sterling"},
            "zv": {"at": [-3.6, 0.0, 2.2], "facing": -20, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "point", "f": "@free", "target": spots["water_pool"], "len": 28}, {"kind": "shrug", "f": "@sell"}, {"kind": "expr", "f": "@free", "expr": "happy"}],
            "felint": [{"kind": "nod", "f": "@sell"}],
        },
        raw={
            "signs": [{"at": [4.2, 0.0, -2.0], "facing": -12, "text": "WATER\n= FREE", "w": 1.6, "h": 0.9, "post": 1.1, "appear": 6, "lit": [[0, 0.95]]}],
            "outlines": [{"from": [5, -1, -1], "to": [9, 0, 3], "color": "#4df0ff", "f": 4, "width": 0.05}],
        },
    )

    # 23 DIAMONDS COST A FORTUNE: Low angle triumphant compare — Sterling holds gleaming diamond towering over emerald!
    sb.add_shot(
        "23",
        set_name="hall",
        subject="sterling",
        shot="low_angle",
        elevation=14,
        elevation_to=8,
        azimuth=44,
        azimuth_to=62,
        card="Purpose=Synthesis payoff — Wanted + Hard to Print = Fortune! | Size=Low Angle | Action=Sterling lifts shining diamond with sparkle burst",
        figs={
            "sterling": {"walk": {"via": [[2.6, 0.0, 0.8], [1.4, 0.0, 1.4]], "start": 0, "speed": 0.10}, "facing": 58, "look": "cam"},
            "felint": {"at": [-1.2, 0.0, 2.0], "facing": -20, "look": "sterling"},
            "trader": {"at": [-4.6, 0.0, 1.4], "facing": -20, "look": "sterling"},
            "zv": {"at": [-3.6, 0.0, 2.2], "facing": -20, "look": "sterling"},
        },
        acts={
            "sterling": [{"kind": "armsUp", "f": "@fortune", "len": 28}, {"kind": "expr", "f": 4, "expr": "excited"}],
            "felint": [{"kind": "expr", "f": "@fortune", "expr": "happy"}],
        },
        raw={
            "held": {"sterling": [{"f": 0, "item": "diamond"}], "felint": [{"f": 0, "item": "emerald"}]},
            "glints": [{"actor": "sterling", "f": "@fortune", "kind": "joy"}],
            "bursts": [{"f": "@fortune", "at": [1.4, 1.9, 1.4], "colors": ["#4df0ff", "#ffd84d", "#ffffff"], "n": 14}],
        },
    )

    # 24 FELINT WANTED TO BE RICH: Three-quarter comedic mirror as Felint sighs holding single sad emerald
    sb.add_shot(
        "24",
        set_name="hall",
        subject="felint",
        shot="three_quarter",
        azimuth=24,
        azimuth_to=-10,
        card="Purpose=Callback resolution before loop | Size=3/4 | Action=Felint looks at emerald & shrugs helplessly while Sterling grins",
        figs={
            "felint": {"at": [-1.0, 0.0, 2.0], "facing": -10, "look": "cam"},
            "sterling": {"at": [1.4, 0.0, 1.6], "facing": 20, "look": "felint"},
            "trader": {"at": [-4.6, 0.0, 1.4], "facing": -20, "look": "felint"},
            "zv": {"at": [-3.6, 0.0, 2.2], "facing": -20, "look": "felint"},
        },
        acts={
            "felint": [{"kind": "sigh", "f": 10}, {"kind": "shrug", "f": "@mined"}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "sterling": [{"kind": "armsCrossed", "f": 8, "len": 40}, {"kind": "expr", "f": 6, "expr": "happy"}],
        },
        raw={"held": {"felint": [{"f": 0, "item": "emerald"}], "sterling": [{"f": 0, "item": "diamond"}]}},
    )

    # 25 "AND THAT IS...": Tight punchy loop-back 2-shot setting up Shot 01 ("Value, explained using Minecraft.")!
    sb.add_shot(
        "25",
        set_name="hall",
        subject="two:felint,sterling",
        shot="two_shot",
        fov=54,
        azimuth=-12,
        azimuth_to=4,
        card="Purpose=Seamless infinite-loop ending into Shot 01 | Size=2-Shot | Action=Both present gems directly toward lens matching opening beat",
        figs={
            "felint": {"at": [-1.1, 0.0, 2.0], "facing": -10, "look": "cam"},
            "sterling": {"at": [1.2, 0.0, 1.8], "facing": 12, "look": "cam"},
            "trader": {"at": spots["trader_spot"], "facing": -25, "look": "cam"},
            "zv": {"at": spots["zv_spot"], "facing": -20, "look": "cam"},
        },
        acts={
            "felint": [{"kind": "present", "f": 2, "len": 22, "target": [-0.2, 1.3, 3.0]}, {"kind": "expr", "f": 2, "expr": "excited"}],
            "sterling": [{"kind": "present", "f": 4, "len": 22, "target": [0.2, 1.3, 3.0]}, {"kind": "expr", "f": 2, "expr": "excited"}],
        },
        raw={"held": {"felint": [{"f": 0, "item": "emerald"}], "sterling": [{"f": 0, "item": "diamond"}]}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    main()
