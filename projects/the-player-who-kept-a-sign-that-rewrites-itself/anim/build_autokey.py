#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-a-sign-that-rewrites-itself` (22 cues).

The sign is the only thing in the film that changes state. Everything else is Pip
waiting, checking, and slowly realising what the count means.
Set changes: sign-day (01-03, 10-14) -> sign-night (04-09, 15-19) -> empty-night (20) -> empty-day (21-22).
"""
from __future__ import annotations

import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

SIGN = [1.0, 0.4, 2.0]          # the placard itself
SIGN_TOP = [1.0, 1.6, 2.0]      # where the letters float
HERO = [2.2, 0.0, 4.6]
BOARD = [-6.6, 1.0, 3.5]        # whitelist noticeboard
STREET = [6.0, 0.0, 6.4]
BENCH = [3.4, 0.0, 3.2]         # where Pip sits with the lantern


def sign_raw(text: str, f_from: int = 0, lit: bool = True) -> dict:
    return {"signs": [{"at": SIGN, "facing": 0, "text": text, "w": 1.7, "h": 0.9,
                       "post": 1.3, "appear": f_from, "lit": [[0, 0.95]] if lit else [[0, 0.5]]}]}


def letters(text_lines: list[str], f0: int = 6, step: int = 5) -> dict:
    return {"worldMarks": [
        {"at": SIGN_TOP, "text": t, "color": "#fde047", "scale": 0.62,
         "from": f0 + i * step}
        for i, t in enumerate(text_lines)
    ]}


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "witness": "server_friend_a",
        "skeptic": "server_griefer",
        "ghost": "server_friend_b",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: HOOK (sign-day) ----------------
    # 01 the sign changes every night, nobody knows why
    sb.add_shot(
        "01",
        set_name="sign-day",
        subject={"at": [1.0, 0.9, 2.0], "h": 2.6},
        shot="wide",
        elevation=6,
        figs={"hero": {"at": HERO, "facing": -140, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "point", "f": 6, "len": 22, "target": SIGN_TOP},
                       {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={**sign_raw("6 PLAYERS EXPECTED"), **letters(["SIX", "EXPECTED"], f0=10)},
    )

    # 02 it has stood there since the server opened
    sb.add_shot(
        "02",
        set_name="sign-day",
        subject={"at": [1.0, 1.0, 2.0], "h": 2.6},
        shot="wide",
        elevation=9,
        figs={"hero": {"at": "prev", "facing": -140, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 20}]},
        raw=sign_raw("6 PLAYERS EXPECTED", f_from=0),
    )

    # 03 every morning the words are different again
    sb.add_shot(
        "03",
        set_name="sign-day",
        subject={"at": SIGN_TOP, "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": -140, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "headShake", "f": 8, "len": 18}]},
        raw={**sign_raw("5 PLAYERS EXPECTED", f_from=4, lit=True),
             **letters(["FIVE"], f0=14)},
    )

    # ---------------- BLOCK 2: WATCH (sign-night) ----------------
    # 04 Pip decided to watch it
    sb.add_shot(
        "04",
        set_name="sign-night",
        cut=True,
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={"hero": {"at": BENCH, "facing": -160, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "sit", "f": 2, "len": 40}, {"kind": "expr", "f": 8, "expr": "worried"}]},
        props=[{"id": "pip-lantern", "item": "lantern", "at": [3.8, 0.4, 3.0]}],
        raw=sign_raw("5 PLAYERS EXPECTED"),
    )

    # 05 all night with a lantern and a stack of blocks
    sb.add_shot(
        "05",
        set_name="sign-night",
        subject={"at": [2.6, 0.6, 3.4], "h": 1.8},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": "prev", "facing": -160, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "sit", "f": 0, "len": 44},
                       {"kind": "place", "f": 14, "len": 12},
                       {"kind": "place", "f": 30, "len": 12}]},
        props=[{"id": "pip-lantern", "item": "lantern", "at": [3.8, 0.4, 3.0]},
               {"id": "pip-blocks", "item": "cobblestone", "at": [2.6, 0.2, 3.8]}],
        raw=sign_raw("5 PLAYERS EXPECTED"),
    )

    # 06 just after three the letters started moving
    sb.add_shot(
        "06",
        set_name="sign-night",
        subject={"at": SIGN_TOP, "h": 1.3},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": -160, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "lookUp", "f": 4, "len": 20}, {"kind": "expr", "f": 10, "expr": "shock"}]},
        raw={**sign_raw("5 PLAYERS EXPECTED", f_from=0),
             **letters(["F", "FO", "FOU", "FOUR", "FOUR EXPECTED"], f0=8, step=4)},
    )

    # 07 not a player, not a glitch, letters writing themselves
    sb.add_shot(
        "07",
        set_name="sign-night",
        subject={"at": SIGN_TOP, "h": 1.2},
        shot="detail",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": -160, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "lean", "f": 6, "len": 22}]},
        raw={**sign_raw("4 PLAYERS EXPECTED", f_from=0),
             "worldMarks": [{"at": SIGN_TOP, "text": "FOUR EXPECTED", "color": "#fde047",
                             "scale": 0.64, "from": 2}]},
    )

    # 08 the sign read four players are still expected
    sb.add_shot(
        "08",
        set_name="sign-night",
        subject={"at": SIGN_TOP, "h": 1.5},
        shot="medium",
        elevation=4,
        figs={"hero": {"at": BENCH, "facing": -160, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 16}, {"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={**sign_raw("4 PLAYERS EXPECTED"), **letters(["FOUR", "EXPECTED"], f0=6)},
    )

    # 09 Pip checked the whitelist. four dead names
    sb.add_shot(
        "09",
        set_name="sign-night",
        cut=True,
        subject={"at": BOARD, "h": 1.1},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": [-6.2, 0.0, 5.6], "facing": 160, "tag": "Pip", "look": BOARD}},
        acts={"hero": [{"kind": "reach", "f": 6, "len": 20, "target": BOARD},
                       {"kind": "expr", "f": 20, "expr": "sad"}]},
        raw={"worldMarks": [
            {"at": BOARD, "text": "WHITELIST: 4", "color": "#f87171", "scale": 0.6, "from": 4},
            {"at": [-6.6, 1.6, 3.5], "text": "dead", "color": "#7f1d1d", "scale": 0.45, "from": 18},
        ]},
    )

    # ---------------- BLOCK 3: DOUBT (sign-day) ----------------
    # 10 everyone told him he was reading it wrong
    sb.add_shot(
        "10",
        set_name="sign-day",
        cut=True,
        subject="two:hero,skeptic",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": {"at": [2.6, 0.0, 5.6], "facing": 168, "tag": "Pip", "look": "skeptic"},
            "skeptic": {"at": [0.0, 0.0, 4.9], "facing": -12, "tag": "Dara", "look": "hero"},
        },
        acts={
            "skeptic": [{"kind": "talk", "f": 4, "len": 20}, {"kind": "expr", "f": 26, "expr": "excited"}],
            "hero": [{"kind": "headShake", "f": 14, "len": 18}],
        },
        raw={"chatHud": {"lines": [
            {"f": 6, "sender": "Dara", "senderColor": "#fde047", "text": "youre reading a sign wrong"},
        ]}},
    )

    # 11 then one name vanished off the sign overnight
    sb.add_shot(
        "11",
        set_name="sign-day",
        subject={"at": SIGN_TOP, "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={
            "hero": {"at": "prev", "facing": -168, "tag": "Pip", "look": SIGN_TOP},
            "skeptic": {"at": "prev", "facing": -12, "tag": "Dara", "look": SIGN_TOP},
        },
        acts={
            "hero": [{"kind": "point", "f": 6, "len": 20, "target": SIGN_TOP}],
            "skeptic": [{"kind": "doubleTake", "f": 16, "len": 18}],
        },
        raw={"signs": [
            {"at": SIGN, "facing": 0, "text": "4 PLAYERS EXPECTED", "w": 1.7, "h": 0.9,
             "post": 1.3, "appear": 0, "until": 14},
            {"at": SIGN, "facing": 0, "text": "3 PLAYERS EXPECTED", "w": 1.7, "h": 0.9,
             "post": 1.3, "appear": 14},
        ], "items": [{"item": "paper", "from": [1.0, 1.5, 2.0], "land": [1.0, 1.5, 2.0],
                       "f": 0, "until": 14}],
             "worldMarks": [{"at": SIGN_TOP, "text": "THREE", "color": "#fde047", "scale": 0.64, "from": 16}]},
    )

    # 12 that same night somebody logged in
    sb.add_shot(
        "12",
        set_name="sign-day",
        cut=True,
        subject={"at": [1.0, 1.4, 2.0], "h": 2.4},
        shot="wide",
        elevation=9,
        figs={
            "hero": {"at": [3.4, 0.0, 5.8], "facing": -150, "tag": "Pip", "look": SIGN_TOP},
        },
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 20}, {"kind": "expr", "f": 10, "expr": "shock"}]},
        raw={**sign_raw("3 PLAYERS EXPECTED"),
             "chatHud": {"lines": [
                 {"f": 8, "text": "Moth joined the game"},
                 {"f": 22, "text": "Moth left the game"},
             ]}},
    )

    # 13 Pip sprinted to spawn but the name was already gone
    sb.add_shot(
        "13",
        set_name="sign-day",
        subject={"at": [1.0, 1.2, 2.0], "h": 2.2},
        shot="medium",
        elevation=6,
        figs={
            "hero": walk_path([[3.4, 0.0, 5.8], [2.6, 0.0, 4.2]], speed=0.11, facing=-150,
                              tag="Pip", look=SIGN_TOP),
        },
        acts={"hero": [{"kind": "headDrop", "f": 16, "len": 18}]},
        raw={"items": [{"item": "paper", "from": [1.0, 1.5, 2.0], "land": [1.0, 1.5, 2.0],
                        "f": 0, "until": 56}],
             "worldMarks": [{"at": SIGN_TOP, "text": "2 EXPECTED", "color": "#fde047",
                             "scale": 0.64, "from": 10}]},
    )

    # 14 next week another name disappeared, another login
    sb.add_shot(
        "14",
        set_name="sign-day",
        subject={"at": SIGN_TOP, "h": 1.3},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": -150, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "headShake", "f": 10, "len": 20}]},
        raw={"signs": [
            {"at": SIGN, "facing": 0, "text": "2 PLAYERS EXPECTED", "w": 1.7, "h": 0.9,
             "post": 1.3, "appear": 0, "until": 16},
            {"at": SIGN, "facing": 0, "text": "1 PLAYER EXPECTED", "w": 1.7, "h": 0.9,
             "post": 1.3, "appear": 16},
        ], "items": [{"item": "paper", "from": [1.0, 1.5, 2.0], "land": [1.0, 1.5, 2.0],
                       "f": 0, "until": 28}],
             "chatHud": {"lines": [
                 {"f": 4, "text": "Bram joined the game"},
                 {"f": 22, "text": "Bram left the game"},
             ]}},
    )

    # ---------------- BLOCK 4: COUNT (sign-night) ----------------
    # 15 he waited at the sign every single night
    sb.add_shot(
        "15",
        set_name="sign-night",
        cut=True,
        subject={"at": [1.6, 1.0, 2.6], "h": 2.0},
        shot="wide",
        elevation=9,
        figs={"hero": {"at": BENCH, "facing": -160, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "sit", "f": 0, "len": 44}, {"kind": "expr", "f": 12, "expr": "sad"}]},
        props=[{"id": "pip-lantern", "item": "lantern", "at": [3.8, 0.4, 3.0]}],
        raw=sign_raw("1 PLAYER EXPECTED"),
    )

    # 16 two names left, then one
    sb.add_shot(
        "16",
        set_name="sign-night",
        subject={"at": SIGN_TOP, "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": -160, "tag": "Pip", "look": SIGN_TOP}},
        acts={"hero": [{"kind": "lookUp", "f": 4, "len": 20}]},
        raw={**sign_raw("2 PLAYERS", f_from=0),
             **letters(["TWO", "ONE"], f0=8, step=10)},
    )

    # 17 Pip started checking the whitelist before bed
    sb.add_shot(
        "17",
        set_name="sign-night",
        cut=True,
        subject={"at": BOARD, "h": 1.1},
        shot="closeup",
        elevation=3,
        figs={"hero": {"at": [-6.2, 0.0, 5.6], "facing": 160, "tag": "Pip", "look": BOARD}},
        acts={"hero": [{"kind": "reach", "f": 8, "len": 18, "target": BOARD}]},
        raw={"worldMarks": [
            {"at": BOARD, "text": "WHITELIST: 1", "color": "#f87171", "scale": 0.6, "from": 6},
            {"at": [-6.6, 1.6, 3.5], "text": "Pip", "color": "#fef3c7", "scale": 0.5, "from": 20},
        ]},
    )

    # 18 only his own name was still on it
    sb.add_shot(
        "18",
        set_name="sign-night",
        subject={"at": [-6.6, 1.3, 3.5], "h": 0.9},
        shot="detail",
        elevation=3,
        figs={"hero": {"at": "prev", "facing": 160, "tag": "Pip", "look": BOARD}},
        acts={"hero": [{"kind": "backWalk", "f": 10, "len": 18}, {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={"worldMarks": [{"at": [-6.6, 1.4, 3.5], "text": "WHITELIST: PIP", "color": "#fca5a5",
                             "scale": 0.55, "from": 0}]},
    )

    # 19 so he stopped logging in at all
    sb.add_shot(
        "19",
        set_name="sign-night",
        cut=True,
        subject={"at": [4.4, 0.6, 4.6], "h": 2.0},
        shot="wide",
        elevation=10,
        figs={"hero": walk_path([[BENCH[0], BENCH[1], BENCH[2]], [8.0, 0.0, 7.4]], speed=0.12,
                              facing=120, tag="Pip", look=STREET)},
        acts={"hero": [{"kind": "headDrop", "f": 12, "len": 22}]},
        raw={"chatHud": {"lines": [{"f": 6, "text": "Pip left the game"}]}},
    )

    # ---------------- BLOCK 5: GONE (empty) ----------------
    # 20 the morning after, the sign had gone blank
    sb.add_shot(
        "20",
        set_name="empty-night",
        cut=True,
        subject={"at": SIGN_TOP, "h": 1.5},
        shot="low_angle",
        elevation=2,
        figs={},
        props=[{"id": "dropped-lantern", "item": "lantern", "at": [3.8, 0.4, 3.0]}],
        raw={"signs": [{"at": SIGN, "facing": 0, "text": "1 PLAYER EXPECTED", "w": 1.7, "h": 0.9,
                        "post": 1.3, "appear": 0, "until": 42}],
             "items": [{"item": "lantern", "from": [3.8, 0.4, 3.0], "land": [3.8, 0.0, 3.0],
                        "f": 4, "until": 42}]},
    )

    # 21 the server has been empty for two years now
    sb.add_shot(
        "21",
        set_name="empty-day",
        cut=True,
        subject={"at": [1.0, 1.0, 2.0], "h": 2.6},
        shot="high_angle",
        elevation=14,
        figs={},
        props=[{"id": "dead-lantern", "item": "lantern", "at": [3.8, 0.4, 3.0]}],
        raw={"signs": [{"at": SIGN, "facing": 0, "text": "", "w": 1.7, "h": 0.9,
                        "post": 1.3, "appear": 0}]},
    )

    # 22 but the sign still says one player is expected
    sb.add_shot(
        "22",
        set_name="empty-day",
        subject={"at": SIGN_TOP, "h": 1.3},
        shot="closeup",
        elevation=3,
        figs={},
        raw={**sign_raw("1 PLAYER EXPECTED", f_from=8, lit=True),
             **letters(["ONE", "EXPECTED"], f0=14, step=6),
             "endToast": {"f": 20, "text": "Subscribed"}},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
