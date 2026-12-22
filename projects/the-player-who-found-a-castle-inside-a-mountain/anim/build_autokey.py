#!/usr/bin/env python3
"""Shot choreography for `the-player-who-found-a-castle-inside-a-mountain` (22 cues).

Cass is the only figure in the film. The castle is the second character: it is
lit, swept, and set for a dinner that never happened.

Sets: mine-tunnel (01-07) -> castle-hall (08-15, 20-21) -> castle-throne (16-19, 22)
      -> surface-night (17-18)
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

WALL = [0.0, 1.6, -7.4]         # the hollow-sounding far wall
HOLE = [0.0, 1.4, -7.4]         # where the first block comes out
PLATE = [0.0, 4.4, -13.0]       # gold nameplate over the throne
THRONE = [0.0, 1.6, -12.0]

TUNNEL_HERO = [1.6, 0.0, 2.4]
DOOR_HERO = [-6.4, 0.0, 3.4]
TABLE_HERO = [0.0, 0.0, 1.6]
THRONE_HERO = [0.0, 0.0, -7.0]
MOUTH_HERO = [4.0, 0.0, -13.0]


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "owner": "server_owner",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: DIG (mine-tunnel) ----------------
    # 01 Cass dug a tunnel under the village and broke into a castle
    sb.add_shot(
        "01",
        set_name="mine-tunnel",
        subject={"at": [1.6, 1.2, 2.4], "h": 2.6},
        shot="wide",
        elevation=7,
        figs={"hero": {"at": TUNNEL_HERO, "facing": 180, "tag": "Cass", "look": WALL}},
        acts={"hero": [{"kind": "mine", "f": 8, "len": 20},
                       {"kind": "expr", "f": 24, "expr": "worried"}]},
        props=[{"id": "cass-pick", "item": "iron_pickaxe", "heldBy": "hero"}],
        raw={"chatHud": {"lines": [{"f": 2, "text": "Cass joined the game"}]}},
    )

    # 02 the mountain behind spawn is hollow
    sb.add_shot(
        "02",
        set_name="mine-tunnel",
        subject={"at": WALL, "h": 1.7},
        shot="low_angle",
        elevation=2,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Cass", "look": WALL}},
        acts={"hero": [{"kind": "tap", "f": 6, "len": 10},
                       {"kind": "tap", "f": 20, "len": 10}]},
        props=[{"id": "cass-pick", "item": "iron_pickaxe", "heldBy": "hero"}],
    )

    # 03 three years of mining, nobody above knew
    sb.add_shot(
        "03",
        set_name="mine-tunnel",
        subject={"at": [0.0, 1.4, 0.0], "h": 3.2},
        shot="high_angle",
        elevation=13,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Cass", "look": WALL}},
        acts={"hero": [{"kind": "wipeBrow", "f": 8, "len": 26},
                       {"kind": "mine", "f": 40, "len": 30}]},
        props=[{"id": "cass-pick", "item": "iron_pickaxe", "heldBy": "hero"}],
    )

    # 04 every night one more block toward the noise
    sb.add_shot(
        "04",
        set_name="mine-tunnel",
        subject={"at": [1.6, 1.0, 2.4], "h": 1.9},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Cass", "look": WALL}},
        acts={"hero": [{"kind": "mine", "f": 4, "len": 16},
                       {"kind": "mine", "f": 26, "len": 16},
                       {"kind": "expr", "f": 46, "expr": "neutral"}]},
        props=[{"id": "cass-pick", "item": "iron_pickaxe", "heldBy": "hero"}],
    )

    # ---------------- BLOCK 2: HOLLOW (mine-tunnel) ----------------
    # 05 the far wall started ringing hollow
    sb.add_shot(
        "05",
        set_name="mine-tunnel",
        subject={"at": [0.0, 1.8, -7.4], "h": 1.1},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Cass", "look": WALL}},
        acts={"hero": [{"kind": "tap", "f": 8, "len": 12},
                       {"kind": "expr", "f": 24, "expr": "shock"}]},
        raw={"worldMarks": [{"at": [0.0, 1.9, -7.2], "text": "hollow", "color": "#fbbf24",
                             "scale": 0.45, "from": 22}]},
    )

    # 06 one block out, warm air through the hole
    sb.add_shot(
        "06",
        set_name="mine-tunnel",
        subject={"at": [0.0, 1.3, 2.0], "h": 1.8},
        shot="over_shoulder",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Cass", "look": HOLE}},
        acts={"hero": [{"kind": "punch", "f": 10, "len": 14},
                       {"kind": "lean", "f": 30, "len": 20}]},
        raw={"items": [{"item": "cobblestone", "from": HOLE, "land": [1.0, 0.0, -2.0],
                        "f": 22, "arc": 0.7}],
             "worldMarks": [{"at": [0.0, 1.4, -7.2], "text": "warm", "color": "#fdba74",
                             "scale": 0.5, "from": 34}]},
    )

    # 07 not a cave. a room. somebody had been in it
    sb.add_shot(
        "07",
        set_name="mine-tunnel",
        subject={"at": HOLE, "h": 1.5},
        shot="detail",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Cass", "look": HOLE}},
        acts={"hero": [{"kind": "reach", "f": 10, "len": 18, "target": HOLE},
                       {"kind": "expr", "f": 34, "expr": "shock"}]},
        raw={"worldMarks": [{"at": [0.0, 1.5, -6.9], "text": "lantern light", "color": "#fde68a",
                             "scale": 0.46, "from": 16}]},
    )

    # ---------------- BLOCK 3: HALL (castle-hall) ----------------
    # 08 she climbed through into a hall with banners still hanging straight
    sb.add_shot(
        "08",
        set_name="castle-hall",
        cut=True,
        subject={"at": [0.0, 1.8, 2.0], "h": 3.0},
        shot="wide",
        elevation=8,
        figs={"hero": {"at": DOOR_HERO, "facing": 140, "tag": "Cass", "look": [0.0, 2.0, -8.0]}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 24},
                       {"kind": "expr", "f": 16, "expr": "shock"}]},
    )

    # 09 a long table, four chairs, no dust on the plates
    sb.add_shot(
        "09",
        set_name="castle-hall",
        subject={"at": [0.0, 1.0, 1.4], "h": 1.8},
        shot="three_quarter",
        elevation=5,
        figs={"hero": {"at": DOOR_HERO, "facing": 140, "tag": "Cass", "look": [0.0, 1.0, -2.0]}},
        acts={"hero": [{"kind": "point", "f": 8, "len": 20, "target": [0.0, 1.0, -2.0]}]},
    )

    # 10 a cake, uncut, still standing
    sb.add_shot(
        "10",
        set_name="castle-hall",
        cut=True,
        subject={"at": [1.0, 1.2, -2.0], "h": 0.9},
        shot="detail",
        elevation=3,
        figs={"hero": {"at": [3.2, 0.0, 1.2], "facing": 200, "tag": "Cass", "look": [1.0, 1.2, -2.0]}},
        acts={"hero": [{"kind": "reach", "f": 8, "len": 16, "target": [1.0, 1.2, -2.0]},
                       {"kind": "expr", "f": 26, "expr": "worried"}]},
    )

    # 11 she called out; her voice went the whole length of the hall
    sb.add_shot(
        "11",
        set_name="castle-hall",
        subject={"at": TABLE_HERO, "h": 1.9},
        shot="medium",
        elevation=5,
        figs={"hero": {"at": [3.2, 0.0, 1.2], "facing": 185, "tag": "Cass", "look": [0.0, 2.0, -12.0]}},
        acts={"hero": [{"kind": "talk", "f": 6, "len": 24},
                       {"kind": "headShake", "f": 36, "len": 18}]},
    )

    # 12 nobody answered, but every lantern was still burning
    sb.add_shot(
        "12",
        set_name="castle-hall",
        subject={"at": [0.0, 1.6, -4.0], "h": 3.0},
        shot="dutch",
        elevation=7,
        roll=6,
        figs={"hero": {"at": "prev", "facing": 175, "tag": "Cass", "look": [0.0, 4.0, -8.0]}},
        acts={"hero": [{"kind": "shrug", "f": 12, "len": 20}]},
    )

    # ---------------- BLOCK 4: THRONE ----------------
    # 13 past the table, a red carpet ran to a throne of deepslate
    sb.add_shot(
        "13",
        set_name="castle-hall",
        cut=True,
        subject={"at": [0.0, 1.5, -6.0], "h": 2.2},
        shot="low_angle",
        elevation=2,
        figs={"hero": walk_path([[4.4, 0.0, 1.2], [4.4, 0.0, -4.4]], speed=0.13,
                                  facing=180, tag="Cass", look=THRONE)},
        acts={"hero": [{"kind": "lookUp", "f": 10, "len": 22}]},
    )

    # 14 above it, a nameplate in solid gold
    sb.add_shot(
        "14",
        set_name="castle-throne",
        cut=True,
        subject={"at": PLATE, "h": 1.0},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": [3.4, 0.0, -7.0], "facing": 190, "tag": "Cass", "look": PLATE}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 24}]},
        raw={"worldMarks": [{"at": PLATE, "text": "WARLOCK_07", "color": "#fbbf24",
                             "scale": 0.5, "from": 10}]},
    )

    # 15 the name on it owned the whole server
    sb.add_shot(
        "15",
        set_name="castle-throne",
        subject={"at": THRONE_HERO, "h": 2.0},
        shot="three_quarter",
        elevation=6,
        figs={"hero": {"at": "prev", "facing": 190, "tag": "Cass", "look": PLATE}},
        acts={"hero": [{"kind": "backWalk", "f": 8, "len": 28},
                       {"kind": "expr", "f": 30, "expr": "worried"}]},
    )

    # 16 the player who had not logged in for eleven years
    sb.add_shot(
        "16",
        set_name="castle-throne",
        subject={"at": [0.0, 3.4, -13.0], "h": 2.4},
        shot="high_angle",
        elevation=11,
        figs={"hero": {"at": "prev", "facing": 180, "tag": "Cass", "look": PLATE}},
        acts={"hero": [{"kind": "headDrop", "f": 14, "len": 20}]},
        raw={"worldMarks": [{"at": [0.0, 3.0, -13.0], "text": "last seen: 11 years ago",
                             "color": "#f87171", "scale": 0.42, "from": 12}]},
    )

    # ---------------- BLOCK 5: TELL (surface) ----------------
    # 17 she went up the tunnel and told the village
    sb.add_shot(
        "17",
        set_name="surface-night",
        cut=True,
        subject={"at": [2.0, 1.2, -10.0], "h": 2.6},
        shot="wide",
        elevation=8,
        figs={"hero": {"at": MOUTH_HERO, "facing": 0, "tag": "Cass", "look": [0.0, 1.0, 0.0]}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 20}]},
        raw={"chatHud": {"lines": [
            {"f": 8, "text": "Cass: there is a castle under the mountain"},
            {"f": 24, "sender": "Dara", "senderColor": "#fde047", "text": "the mountain is solid rock"},
        ]}},
    )

    # 18 they laughed; the mountain is solid rock
    sb.add_shot(
        "18",
        set_name="surface-night",
        subject={"at": [0.0, 1.0, 2.0], "h": 3.2},
        shot="high_angle",
        elevation=14,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Cass", "look": [0.0, 1.0, 2.0]}},
        acts={"hero": [{"kind": "headShake", "f": 10, "len": 22}]},
        raw={"chatHud": {"lines": [
            {"f": 6, "sender": "Bram", "senderColor": "#93c5fd", "text": "next youll say it has a throne"},
        ]}},
    )

    # ---------------- BLOCK 6: DOOR ----------------
    # 19 so she walked back down and read the nameplate out loud
    sb.add_shot(
        "19",
        set_name="castle-throne",
        cut=True,
        subject={"at": [0.0, 1.8, -10.0], "h": 2.1},
        shot="medium",
        elevation=5,
        figs={"hero": walk_path([[3.4, 0.0, -4.0], [3.4, 0.0, -8.4]], speed=0.1,
                                  facing=190, tag="Cass", look=PLATE)},
        acts={"hero": [{"kind": "talk", "f": 6, "len": 22},
                       {"kind": "point", "f": 30, "len": 16, "target": PLATE}]},
        raw={"worldMarks": [{"at": PLATE, "text": "WARLOCK_07", "color": "#fbbf24",
                             "scale": 0.5, "from": 4}]},
    )

    # 20 and somewhere above her, a door opened
    sb.add_shot(
        "20",
        set_name="castle-hall",
        cut=True,
        subject={"at": [0.0, 2.4, 0.0], "h": 3.0},
        shot="wide",
        elevation=7,
        figs={"hero": {"at": [3.4, 0.0, -5.0], "facing": 0, "tag": "Cass", "look": [0.0, 2.4, 4.0]}},
        acts={"hero": [{"kind": "doubleTake", "f": 10, "len": 18},
                       {"kind": "expr", "f": 34, "expr": "shock"}]},
        raw={"doors": [{"at": [-9, 0, 3], "hinge": "-x", "opens": "+z", "open": [[0, 0], [14, 1]]}],
             "worldMarks": [{"at": [-5.0, 2.4, 4.0], "text": "above", "color": "#e2e8f0",
                             "scale": 0.45, "from": 30}]},
    )

    # 21 the castle had been kept clean by someone who never left
    sb.add_shot(
        "21",
        set_name="castle-hall",
        subject={"at": [0.0, 1.6, -6.0], "h": 3.0},
        shot="over_shoulder",
        elevation=6,
        figs={"hero": {"at": "prev", "facing": 0, "tag": "Cass", "look": [0.0, 2.2, 4.0]}},
        acts={"hero": [{"kind": "lean", "f": 10, "len": 26}]},
    )

    # 22 the castle had been waiting. Subscribe
    sb.add_shot(
        "22",
        set_name="castle-throne",
        cut=True,
        subject={"at": PLATE, "h": 1.1},
        shot="low_angle",
        elevation=2,
        figs={},
        raw={"worldMarks": [{"at": PLATE, "text": "WARLOCK_07", "color": "#fbbf24",
                             "scale": 0.54, "from": 2},
                            {"at": [0.0, 3.0, -13.0], "text": "still online", "color": "#4ade80",
                             "scale": 0.42, "from": 16}],
             "endToast": {"f": 22, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
