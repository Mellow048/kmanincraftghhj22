#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-one-chest-locked` (22 cues).

Continuity rule used throughout: the cast only changes at a SET change
(day -> dusk -> night -> dawn), which is free, so the film needs almost no hard
cuts. Every figure present in a block stays present for the whole block.
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

CHEST = [2.0, 1.0, 3.0]      # chest block origin (plinth top is y=1)
CHEST_S = [2.5, 1.7, 3.5]    # chest centre, for reach targets / point targets
GATE = [0.0, 0.0, 13.0]

# where everyone stands during the day block
DAY = {
    "hero": {"at": [0.4, 0.0, 5.4], "facing": -150, "tag": "Hal", "look": CHEST_S},
    "ava": {"at": [-2.4, 0.0, 5.0], "facing": -107, "tag": "Ava", "look": CHEST_S},
}
# dusk / night / dawn blocks add one witness
DUSK = {
    "hero": {"at": [0.4, 0.0, 5.4], "facing": -150, "tag": "Hal", "look": CHEST_S},
    "ava": {"at": [-2.4, 0.0, 5.0], "facing": -107, "tag": "Ava", "look": CHEST_S},
    "theo": {"at": [4.0, 0.0, 5.2], "facing": 60, "tag": "Theo", "look": CHEST_S},
}


def locked_chest(fid="plaza-chest", at=(2, 1, 3), open_f=None, facing="east"):
    entry = {"id": fid, "at": list(at), "facing": facing}
    entry["open"] = [[0, 0], [open_f, 0.92]] if open_f else [[0, 0], [0, 0]]
    return entry


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "rico": "server_griefer",
        "ava": "server_friend_a",
        "theo": "server_friend_b",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)
    chest_closed = raw_chest = {"chests": [locked_chest()]}

    # ---------- DAY BLOCK (hero + ava) ----------
    # 01 HOOK: the locked chest dead centre, owner standing guard beside it
    sb.add_shot(
        "01",
        set_name="plaza-day",
        subject={"at": CHEST_S, "h": 1.2},
        shot="three_quarter",
        elevation=6,
        figs=dict(DAY),
        raw={**chest_closed,
             "worldMarks": [{"at": [2.5, 2.3, 3.5], "text": "LOCKED", "color": "#f87171",
                             "scale": 1.0, "from": 4}]},
        acts={
            "hero": [{"kind": "headShake", "f": 10, "len": 20}, {"kind": "expr", "f": 6, "expr": "worried"}],
            "ava": [{"kind": "point", "f": 8, "len": 24, "target": CHEST_S}, {"kind": "expr", "f": 10, "expr": "excited"}],
        },
    )

    # 02 PUSH IN: no sign, no name, just the lock
    sb.add_shot(
        "02",
        set_name="plaza-day",
        subject={"at": [2.5, 1.2, 3.5], "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": 60, "tag": "Ava", "look": CHEST_S},
        },
        raw=dict(chest_closed),
        acts={"hero": [{"kind": "crouch", "f": 8, "len": 18}], "ava": [{"kind": "nod", "f": 12, "n": 2}]},
    )

    # 03 RUMOR: the crowd laughing it off (Rico joins — entering is allowed)
    sb.add_shot(
        "03",
        set_name="plaza-day",
        subject="group:ava,rico",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": -110, "tag": "Ava", "look": "rico"},
            "rico": walk_path([[-4.6, 0.0, 5.6], [-3.4, 0.0, 5.5]], speed=0.08, facing=-90,
                              tag="Rico", look="ava"),
        },
        acts={
            "ava": [{"kind": "expr", "f": 6, "expr": "excited"}],
            "rico": [{"kind": "expr", "f": 10, "expr": "excited"}, {"kind": "point", "f": 16, "len": 18, "target": CHEST_S}],
        },
        raw={"chatHud": {"lines": [
            {"f": 4, "sender": "Rico", "senderColor": "#fde047", "text": "bet it's one dirt block"},
            {"f": 18, "sender": "Ava", "senderColor": "#4ade80", "text": "ten emeralds it's empty"},
        ]}},
    )

    # 04 RICO TRIES: pickaxe bounces off the lock
    sb.add_shot(
        "04",
        set_name="plaza-day",
        subject="rico",
        shot="over_shoulder",
        elevation=4,
        figs={
            "rico": walk_path([[-3.4, 0.0, 5.5], [-1.1, 0.0, 4.6]], speed=0.09, facing=-140, tag="Rico", look=CHEST_S),
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": 60, "tag": "Ava", "look": "rico"},
        },
        props=[{"id": "rico-pickaxe", "item": "iron_pickaxe", "at": [-1.3, 1.2, 4.9]}],
        raw={**chest_closed, "shake": [{"f": 10, "amp": 0.05, "len": 6}]},
        acts={
            "rico": [{"kind": "swing", "f": 10, "len": 12}, {"kind": "fallBack", "f": 24, "len": 14},
                     {"kind": "expr", "f": 6, "expr": "angry"}],
            "hero": [{"kind": "headShake", "f": 26, "len": 16}],
            "ava": [{"kind": "expr", "f": 24, "expr": "shock"}],
        },
    )

    # 05 FEAR: the rumor turns dark (whole day cast stays on screen)
    sb.add_shot(
        "05",
        set_name="plaza-day",
        subject="face:ava",
        shot="reaction_closeup",
        elevation=4,
        figs={
            "ava": {"at": "prev", "facing": -100, "tag": "Ava", "look": CHEST_S},
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": "ava"},
            "rico": {"at": "prev", "facing": -140, "tag": "Rico", "look": "ava"},
        },
        acts={
            "ava": [{"kind": "expr", "f": 6, "expr": "shock"}, {"kind": "backWalk", "f": 14, "len": 16}],
            "hero": [{"kind": "expr", "f": 12, "expr": "sad"}],
        },
        raw={"chatHud": {"lines": [
            {"f": 8, "sender": "Ava", "senderColor": "#4ade80", "text": "or something way worse"}]}},
    )

    # ---------- DUSK BLOCK (set change = free cast change) ----------
    # 06 GUESS ROUND
    sb.add_shot(
        "06",
        set_name="plaza-dusk",
        subject="group:ava,theo",
        shot="two_shot",
        elevation=5,
        figs=dict(DUSK),
        acts={
            "ava": [{"kind": "talk", "f": 4, "len": 16}],
            "theo": [{"kind": "talk", "f": 20, "len": 16}, {"kind": "nod", "f": 30, "n": 2}],
        },
        props=[{"id": "ava-books", "item": "bookshelf", "at": [-2.4, 0.0, 4.2]},
               {"id": "theo-books", "item": "book", "at": [4.0, 1.2, 4.6]}],
        raw={"chatHud": {"lines": [
            {"f": 4, "sender": "Ava", "senderColor": "#4ade80", "text": "enchanted books. easy."},
            {"f": 20, "sender": "Theo", "senderColor": "#60a5fa", "text": "no, it's a pet. alive."},
        ]}},
        cut=True,
    )

    # 07 HE NEVER ANSWERS
    sb.add_shot(
        "07",
        set_name="plaza-dusk",
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": 60, "tag": "Ava", "look": "hero"},
            "theo": {"at": "prev", "facing": 87, "tag": "Theo", "look": "hero"},
        },
        raw=dict(chest_closed),
        acts={
            "hero": [{"kind": "headShake", "f": 8, "len": 26}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "theo": [{"kind": "point", "f": 16, "len": 18, "target": [0.4, 1.5, 5.4]}],
        },
    )

    # 08 DUSK: they drift toward the gate, lamps come on
    sb.add_shot(
        "08",
        set_name="plaza-dusk",
        subject={"at": [0.0, 0.0, 8.0], "h": 2.0},
        shot="wide",
        elevation=12,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": walk_path([[-2.4, 0.0, 5.0], [-3.0, 0.0, 7.6]], speed=0.09, facing=30,
                             tag="Ava", look=[0.0, 1.6, 11.0]),
            "theo": walk_path([[4.0, 0.0, 5.2], [3.4, 0.0, 7.8]], speed=0.09, facing=-30,
                              tag="Theo", look=[0.0, 1.6, 11.0]),
        },
        raw={"worldMarks": [{"at": [GATE[0], 2.8, GATE[2]], "text": "gate", "color": "#fbbf24",
                             "scale": 0.9, "from": 10}]},
        acts={
            "hero": [{"kind": "lookUp", "f": 12, "len": 18}],
            "ava": [{"kind": "expr", "f": 10, "expr": "worried"}],
            "theo": [{"kind": "expr", "f": 12, "expr": "worried"}],
        },
    )

    # ---------- NIGHT BLOCK (raid) ----------
    # 09 THE RAID ARRIVES AT THE GATE
    sb.add_shot(
        "09",
        set_name="plaza-night",
        subject={"at": [0.0, 0.0, 10.0], "h": 2.0},
        shot="wide",
        elevation=10,
        figs={
            "hero": {"at": [0.4, 0.0, 5.4], "facing": 0, "tag": "Hal", "look": [0.0, 1.6, 11.0]},
            "ava": {"at": [-3.0, 0.0, 7.6], "facing": 0, "tag": "Ava", "look": [0.0, 1.6, 11.0]},
            "theo": {"at": [3.4, 0.0, 7.8], "facing": 0, "tag": "Theo", "look": [0.0, 1.6, 11.0]},
        },
        raw={"worldMarks": [{"at": [GATE[0], 2.6, GATE[2]], "text": "!!", "color": "#ef4444",
                             "scale": 1.2, "from": 4}],
             "shake": [{"f": 6, "amp": 0.06, "len": 20}],
             "chests": [locked_chest()]},
        acts={
            "hero": [{"kind": "expr", "f": 6, "expr": "shock"}],
            "ava": [{"kind": "panicJump", "f": 10, "len": 16}, {"kind": "expr", "f": 6, "expr": "shock"}],
            "theo": [{"kind": "backWalk", "f": 12, "len": 14}, {"kind": "expr", "f": 6, "expr": "shock"}],
        },
        cut=True,
    )

    # 10 EVERYONE RUNS FOR THE WALLS
    sb.add_shot(
        "10",
        set_name="plaza-night",
        subject="group:ava,theo",
        shot="two_shot",
        elevation=6,
        figs={
            "ava": walk_path([[-3.0, 0.0, 7.6], [-6.2, 0.0, 6.4]], speed=0.16, facing=-90,
                             tag="Ava", look=[0.0, 1.6, 11.0]),
            "theo": walk_path([[3.4, 0.0, 7.8], [6.4, 0.0, 6.6]], speed=0.16, facing=90,
                              tag="Theo", look=[0.0, 1.6, 11.0]),
            "hero": {"at": "prev", "facing": -132, "tag": "Hal", "look": CHEST_S},
        },
        props=[{"id": "gate-torch", "item": "torch", "at": [0.0, 2.0, 12.6]}],
        acts={
            "ava": [{"kind": "expr", "f": 4, "expr": "shock"}],
            "theo": [{"kind": "expr", "f": 4, "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 10, "expr": "angry"}, {"kind": "swordUp", "f": 14, "len": 20}],
        },
    )

    # 11 HE WALKS TOWARD IT, NOT AWAY, AND TAKES THE LOCK OFF
    sb.add_shot(
        "11",
        set_name="plaza-night",
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": walk_path([[0.4, 0.0, 5.4], [1.5, 0.0, 4.3]], speed=0.09, facing=-150,
                              tag="Hal", look=CHEST_S),
            "ava": {"at": "prev", "facing": -60, "tag": "Ava", "look": "hero"},
            "theo": {"at": "prev", "facing": 60, "tag": "Theo", "look": "hero"},
        },
        raw=dict(chest_closed),
        acts={
            "hero": [{"kind": "expr", "f": 8, "expr": "angry"}, {"kind": "reach", "f": 18, "len": 14,
                                                                "target": CHEST_S}],
            "ava": [{"kind": "expr", "f": 16, "expr": "shock"}],
        },
    )

    # 12 HE OPENS IT
    sb.add_shot(
        "12",
        set_name="plaza-night",
        subject={"at": CHEST_S, "h": 1.2},
        shot="over_shoulder",
        elevation=4,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": -60, "tag": "Ava", "look": CHEST_S},
            "theo": {"at": "prev", "facing": 60, "tag": "Theo", "look": CHEST_S},
        },
        raw={"chests": [locked_chest(open_f=14)]},
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 14, "target": CHEST_S}],
            "ava": [{"kind": "lean", "f": 20, "len": 18}],
            "theo": [{"kind": "lean", "f": 22, "len": 18}],
        },
    )

    # 13 EVERYTHING HE HAD, ON THE GROUND
    sb.add_shot(
        "13",
        set_name="plaza-night",
        subject={"at": CHEST_S, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": -60, "tag": "Ava", "look": CHEST_S},
            "theo": {"at": "prev", "facing": 60, "tag": "Theo", "look": CHEST_S},
        },
        props=[
            {"id": "loot-torch", "item": "torch", "at": [1.6, 1.1, 4.2]},
            {"id": "loot-apple", "item": "golden_apple", "at": [2.4, 1.1, 4.4]},
            {"id": "loot-iron", "item": "iron_block", "at": [3.2, 1.1, 4.0]},
        ],
        raw={"chests": [locked_chest(open_f=0)]},
        acts={
            "hero": [{"kind": "place", "f": 10, "len": 10}, {"kind": "headDrop", "f": 20, "len": 20}],
            "ava": [{"kind": "expr", "f": 8, "expr": "shock"}],
            "theo": [{"kind": "expr", "f": 10, "expr": "shock"}],
        },
    )

    # 14 THE WHOLE SERVER FIGHTS BY TORCHLIGHT (dawn arrives on the swing)
    sb.add_shot(
        "14",
        set_name="plaza-night",
        subject={"at": [0.0, 0.0, 9.0], "h": 2.2},
        shot="wide",
        elevation=13,
        figs={
            "hero": {"at": "prev", "facing": 0, "tag": "Hal", "look": [0.0, 1.6, 11.0]},
            "ava": walk_path([[-6.2, 0.0, 6.4], [-2.2, 0.0, 6.2]], speed=0.14, facing=0,
                             tag="Ava", look=[0.0, 1.6, 11.0]),
            "theo": walk_path([[6.4, 0.0, 6.6], [2.4, 0.0, 6.4]], speed=0.14, facing=0,
                              tag="Theo", look=[0.0, 1.6, 11.0]),
        },
        raw={"shake": [{"f": 10, "amp": 0.05, "len": 26}]},
        acts={
            "hero": [{"kind": "swing", "f": 14, "len": 12}, {"kind": "swing", "f": 38, "len": 12}],
            "ava": [{"kind": "swing", "f": 18, "len": 12}],
            "theo": [{"kind": "swing", "f": 26, "len": 12}],
        },
    )

    # ---------- DAWN BLOCK (aftermath) ----------
    # 15 THE PLAZA HOLDS
    sb.add_shot(
        "15",
        set_name="plaza-dawn",
        subject={"at": [0.5, 0.0, 5.0], "h": 2.0},
        shot="wide",
        elevation=11,
        figs={
            "hero": {"at": [1.5, 0.0, 4.3], "facing": 20, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": [-2.2, 0.0, 6.2], "facing": 30, "tag": "Ava", "look": CHEST_S},
            "theo": {"at": [2.4, 0.0, 6.4], "facing": -30, "tag": "Theo", "look": CHEST_S},
        },
        raw={"chests": [locked_chest(open_f=0)]},
        acts={
            "ava": [{"kind": "headDrop", "f": 10, "len": 18}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "theo": [{"kind": "nod", "f": 20, "n": 2}],
            "hero": [{"kind": "sigh", "f": 12, "len": 16}],
        },
        cut=True,
    )

    # 16 EMPTY CHEST, PADLOCK GONE
    sb.add_shot(
        "16",
        set_name="plaza-dawn",
        subject={"at": CHEST_S, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={
            "hero": {"at": "prev", "facing": -129, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": 30, "tag": "Ava", "look": CHEST_S},
            "theo": {"at": "prev", "facing": -30, "tag": "Theo", "look": CHEST_S},
        },
        raw={"chests": [locked_chest(open_f=0)],
             "worldMarks": [{"at": [2.5, 2.1, 3.5], "text": "empty", "color": "#94a3b8",
                             "scale": 0.9, "from": 4}]},
        acts={
            "hero": [{"kind": "headShake", "f": 12, "len": 18},
                     {"kind": "reach", "f": 22, "len": 14, "target": CHEST_S}],
            "ava": [{"kind": "duck", "f": 6, "len": 14}],
        },
        actions=[{"do": "pickup", "who": "hero", "item": "iron_block",
                  "from": [2.5, 1.9, 3.5], "f": 53}],
    )

    # 17 SO WHAT DID YOU KEEP IN THERE?
    sb.add_shot(
        "17",
        set_name="plaza-dawn",
        subject="group:ava,theo",
        shot="two_shot",
        elevation=5,
        figs={
            "ava": {"at": "prev", "facing": -120, "tag": "Ava", "look": "hero"},
            "theo": {"at": "prev", "facing": 157, "tag": "Theo", "look": "hero"},
            "hero": {"at": "prev", "facing": 20, "tag": "Hal", "look": "ava"},
        },
        acts={
            "ava": [{"kind": "point", "f": 4, "len": 24, "target": [2.5, 1.2, 3.5]}],
            "theo": [{"kind": "point", "f": 8, "len": 22, "target": [1.5, 1.5, 4.3]}],
            "hero": [{"kind": "expr", "f": 14, "expr": "sad"}],
        },
    )

    # 18 "I NEVER KEPT ANYTHING FOR MYSELF"
    sb.add_shot(
        "18",
        set_name="plaza-dawn",
        subject="two:hero,ava",
        shot="two_shot",
        elevation=4,
        figs={
            "hero": {"at": "prev", "facing": 40, "tag": "Hal", "look": "ava"},
            "ava": {"at": "prev", "facing": 40, "tag": "Ava", "look": "hero"},
            "theo": {"at": "prev", "facing": -40, "tag": "Theo", "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 20}, {"kind": "headShake", "f": 26, "len": 16}],
            "ava": [{"kind": "expr", "f": 22, "expr": "sad"}],
        },
    )

    # 19 THE TRUTH: restocking at four in the morning
    sb.add_shot(
        "19",
        set_name="plaza-night",
        subject="hero",
        shot="three_quarter",
        elevation=6,
        figs={
            "hero": {"at": [1.4, 0.0, 4.4], "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": [-2.0, 0.0, 6.2], "facing": 30, "tag": "Ava", "look": "hero"},
            "theo": {"at": [2.6, 0.0, 6.4], "facing": -30, "tag": "Theo", "look": "hero"},
        },
        raw={"chests": [locked_chest(open_f=0)],
             "card": "meanwhile",
             "worldMarks": [{"at": [2.5, 2.3, 3.5], "text": "4:00", "color": "#93c5fd",
                             "scale": 0.9, "from": 4}]},
        acts={
            "hero": [{"kind": "crouch", "f": 8, "len": 26}, {"kind": "place", "f": 20, "len": 12}],
            "ava": [{"kind": "sit", "f": 10, "len": 20}],
        },
        cut=True,
    )

    # 20 HE STOCKS IT BEFORE ANYONE LOGS ON
    sb.add_shot(
        "20",
        set_name="plaza-night",
        subject={"at": CHEST_S, "h": 1.2},
        shot="over_shoulder",
        elevation=4,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": 30, "tag": "Ava", "look": CHEST_S},
            "theo": {"at": "prev", "facing": -30, "tag": "Theo", "look": CHEST_S},
        },
        raw={"chests": [locked_chest(open_f=14)]},
        props=[{"id": "stock-apple", "item": "golden_apple", "at": [2.4, 1.1, 4.3]}],
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 16, "target": CHEST_S}],
            "theo": [{"kind": "lean", "f": 18, "len": 16}],
        },
    )

    # 21 THE LOCK WAS NEVER FOR HIM
    sb.add_shot(
        "21",
        set_name="plaza-day",
        subject={"at": CHEST_S, "h": 1.2},
        shot="closeup",
        elevation=3,
        figs={
            "hero": {"at": [1.5, 0.0, 4.3], "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": [-2.2, 0.0, 6.2], "facing": 30, "tag": "Ava", "look": CHEST_S},
            "theo": {"at": [2.4, 0.0, 6.4], "facing": -30, "tag": "Theo", "look": CHEST_S},
        },
        raw={"chests": [locked_chest()]},
        acts={
            "hero": [{"kind": "patChest", "f": 8, "len": 16}],
            "ava": [{"kind": "nod", "f": 16, "n": 2}],
        },
        cut=True,
    )

    # 22 A SECOND CHEST, BOTH LOCKED
    sb.add_shot(
        "22",
        set_name="plaza-day",
        subject={"at": [2.0, 0.0, 4.6], "h": 2.0},
        shot="wide",
        elevation=8,
        figs={
            "hero": {"at": "prev", "facing": -150, "tag": "Hal", "look": CHEST_S},
            "ava": {"at": "prev", "facing": 40, "tag": "Ava", "look": CHEST_S},
            "theo": {"at": "prev", "facing": -40, "tag": "Theo", "look": CHEST_S},
        },
        raw={"chests": [locked_chest(), locked_chest(fid="second-chest", at=(0, 1, 3))],
             "endToast": {"f": 16, "text": "Subscribed"}},
        acts={
            "hero": [{"kind": "expr", "f": 6, "expr": "happy"}],
            "ava": [{"kind": "thumbsUp", "f": 12, "len": 24}],
            "theo": [{"kind": "wave", "f": 14, "len": 22}],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
