#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-a-sign-that-rewrites-itself` (22 cues).

The spawn sign is a real painted board on a post: its lettering is a sprite that
sits on the board face and rewrites itself on screen, so every count the
narration says is actually readable. Pip's whitelist is a real noticeboard with
name tags on it, the lantern and the stack of blocks are physical props, and no
beat relies on the dead `raw.signs` field or floating captions.

Story counts: 7->6 (01) -> 5 (03) -> FOUR letters write themselves (06-08)
-> 4 dead names (09) -> 4->3 (11) -> Moth joins/leaves (12-13)
-> 3->2 (14) -> 2 (15) -> 2->1 (16) -> whitelist 1 name PIP (17-18)
-> Pip leaves (19) -> blank sign (20-21) -> "1 PLAYER EXPECTED" (22)

Sets: sign-day (01-03, 10-11, 14) -> sign-night (04-09, 12-13, 15-20)
      -> empty-day (21) -> empty-day (22)
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

# ---- geography ------------------------------------------------------------
SIGN_AT = [1.0, 0.0, 2.0]       # base of the spawn sign post
SIGN_FACE = 2.12                # z of the lettering, just in front of the board
HERO = [3.0, 0.0, 3.0]          # Pip stands beside the sign, body turned toward the plaza
HERO_LOOK = [1.0, 1.9, 2.0]     # his head is turned to the lettering
HERO_YAW = 116.6                # body turned to the sign, three-quarter to camera
BENCH = [3.4, 0.0, 3.4]         # where Pip sits with the lantern
LANTERN_AT = [4.3, 0.0, 3.7]    # lantern on the ground beside the bench
WL_AT = [-4.6, 0.0, 4.0]        # whitelist noticeboard, left of the plaza
WL_STAND = [-3.3, 0.0, 4.9]     # beside the noticeboard, body turned to the plaza
WL_YAW = 124.7
WL_FACE = 4.06                  # z of the noticeboard face
STREET_EXIT = [8.0, 0.0, 7.4]   # where Pip walks off when he stops logging in

FRAME = "#6b4a2f"
BOARD_DARK = "#1f2d27"
LETTER = "#fde68a"
SLATE = "#33333d"
PAPER = "#efe6cf"


def FACE(a, b):
    """yaw that points from `a` to `b` (0 = +Z, -90 = +X)."""
    if isinstance(b, str):
        return 0.0
    return round(math.degrees(math.atan2(-(b[0] - a[0]), b[2] - a[2])), 1)


def actor(at, facing=0.0, tag=None, look=None, **kw):
    d = {"at": list(at) if isinstance(at, (list, tuple)) else at,
         "facing": facing if isinstance(facing, str) else float(facing)}
    if tag:
        d["tag"] = tag
    if look is not None:
        d["look"] = list(look) if isinstance(look, (list, tuple)) else look
    d.update(kw)
    return d


def cam_key(f, pos, look, fov, ease="inOut"):
    return {"f": int(f),
            "pos": [round(float(x), 3) for x in pos],
            "look": [round(float(x), 3) for x in look],
            "fov": float(fov), "ease": ease}


def cam(keys):
    return [cam_key(*k) for k in keys]


# ---- physical props -------------------------------------------------------
def spawn_sign(at=None):
    """The spawn sign: a thick post and a dark painted board he brackets every morning."""
    bx, by, bz = at or SIGN_AT
    boxes = [
        {"size": [0.18, 1.30, 0.18], "off": [0.0, 0.65, 0.0], "color": FRAME},
        {"size": [0.40, 0.12, 0.40], "off": [0.0, 0.06, 0.0], "color": "#5a3d26"},
        {"size": [2.50, 1.10, 0.11], "off": [0.0, 1.85, 0.0], "color": BOARD_DARK},
        {"size": [2.62, 0.09, 0.14], "off": [0.0, 2.44, 0.0], "color": FRAME},
        {"size": [2.62, 0.09, 0.14], "off": [0.0, 1.26, 0.0], "color": FRAME},
        {"size": [0.09, 1.10, 0.14], "off": [-1.27, 1.85, 0.0], "color": FRAME},
        {"size": [0.09, 1.10, 0.14], "off": [1.27, 1.85, 0.0], "color": FRAME},
        # carved groove the letters live in
        {"size": [2.20, 0.05, 0.02], "off": [0.0, 1.50, 0.06], "color": "#2c3d35"},
    ]
    return {"path": [{"f": 0, "at": [bx, by, bz]}], "boxes": boxes, "shadow": True}


def sline(text, *, y=2.02, f=0, to=None, scale=0.40, color=LETTER, gap=0.0):
    """One line of lettering on the sign face, readable day and night."""
    m = {"at": [SIGN_AT[0], y, SIGN_FACE], "text": text, "color": color,
         "scale": scale, "from": f}
    if to is not None:
        m["to"] = to
    return m


def sign_words(top, bottom="EXPECTED", *, f=0, to_top=None, to_bottom=None):
    """A full sign reading: count line on top, EXPECTED under it."""
    out = [sline(top, y=2.04, f=f, to=to_top)]
    if bottom:
        out.append(sline(bottom, y=1.58, f=f, to=to_bottom, scale=0.36))
    return out


def whitelist_board(at=None):
    """A real noticeboard with four paper name-tags pinned to a slate sheet."""
    bx, by, bz = at or WL_AT
    boxes = [
        {"size": [0.16, 1.30, 0.16], "off": [-0.86, 0.65, 0.0], "color": FRAME},
        {"size": [0.16, 1.30, 0.16], "off": [0.86, 0.65, 0.0], "color": FRAME},
        {"size": [2.10, 1.30, 0.09], "off": [0.0, 1.85, 0.0], "color": SLATE},
        {"size": [2.22, 0.08, 0.12], "off": [0.0, 2.52, 0.0], "color": FRAME},
        {"size": [2.22, 0.08, 0.12], "off": [0.0, 1.18, 0.0], "color": FRAME},
        # paper tags, two columns
        {"size": [0.72, 0.17, 0.02], "off": [-0.46, 2.28, 0.06], "color": PAPER},
        {"size": [0.72, 0.17, 0.02], "off": [0.46, 2.28, 0.06], "color": PAPER},
        {"size": [0.72, 0.17, 0.02], "off": [-0.46, 1.94, 0.06], "color": PAPER},
        {"size": [0.72, 0.17, 0.02], "off": [0.46, 1.94, 0.06], "color": PAPER},
        {"size": [0.72, 0.17, 0.02], "off": [-0.46, 1.60, 0.06], "color": PAPER},
        {"size": [0.72, 0.17, 0.02], "off": [0.46, 1.60, 0.06], "color": PAPER},
        {"size": [0.72, 0.17, 0.02], "off": [-0.46, 1.26, 0.06], "color": PAPER},
        {"size": [0.72, 0.17, 0.02], "off": [0.46, 1.26, 0.06], "color": PAPER},
    ]
    return {"path": [{"f": 0, "at": [bx, by, bz]}], "boxes": boxes, "shadow": True}


WL_ROWS = [(2.28, -0.46), (2.28, 0.46), (1.94, -0.46), (1.94, 0.46)]


def wl_title(f=0, to=None):
    m = {"at": [WL_AT[0], 2.70, WL_FACE], "text": "WHITELIST", "color": "#fca5a5",
         "scale": 0.34, "from": f}
    if to is not None:
        m["to"] = to
    return m


def wl_names(names, f=0, to=None, dead=False):
    """Name-tags as sprite lettering on the papers, in reading order."""
    marks = []
    for i, name in enumerate(names[:4]):
        y, x = WL_ROWS[i]
        m = {"at": [WL_AT[0] + x, y + 0.06, WL_FACE + 0.03], "text": name,
             "color": "#b91c1c" if dead else "#1f2937", "scale": 0.26, "from": f}
        if to is not None:
            m["to"] = to
        marks.append(m)
    return marks


def bench_prop(at=None):
    bx, by, bz = at or BENCH
    boxes = [
        {"size": [1.65, 0.13, 0.58], "off": [0.0, 0.50, 0.0], "color": FRAME},
        {"size": [0.14, 0.50, 0.14], "off": [-0.68, 0.25, 0.20], "color": "#5a3d26"},
        {"size": [0.14, 0.50, 0.14], "off": [0.68, 0.25, 0.20], "color": "#5a3d26"},
        {"size": [0.14, 0.50, 0.14], "off": [-0.68, 0.25, -0.20], "color": "#5a3d26"},
        {"size": [0.14, 0.50, 0.14], "off": [0.68, 0.25, -0.20], "color": "#5a3d26"},
        {"size": [1.65, 0.42, 0.10], "off": [0.0, 0.86, -0.26], "color": FRAME},
        {"size": [0.10, 0.42, 0.10], "off": [-0.72, 0.68, -0.26], "color": "#5a3d26"},
        {"size": [0.10, 0.42, 0.10], "off": [0.72, 0.68, -0.26], "color": "#5a3d26"},
    ]
    return {"path": [{"f": 0, "at": [bx, by, bz]}], "boxes": boxes, "shadow": True}


def block_stack(at=None, n=4):
    """A half-built stack of cobble cubes beside the bench (his 'stack of blocks')."""
    bx, by, bz = at or [3.0, 0.0, 4.4]
    boxes = []
    offs = [(0.0, 0.28, 0.0), (0.56, 0.28, 0.0), (0.0, 0.84, 0.0), (0.56, 0.84, 0.0),
            (0.0, 1.40, 0.0)]
    for i in range(min(n, len(offs))):
        ox, oy, oz = offs[i]
        boxes.append({"size": [0.52, 0.52, 0.52], "off": [ox, oy, oz], "color": "#8b8b8f"})
    return {"path": [{"f": 0, "at": [bx, by, bz]}], "boxes": boxes, "shadow": True}


def one_block(from_at, to_at, f=0, f1=30):
    """A single cobble block he lifts from the ground onto the stack."""
    return {"path": [{"f": f, "at": list(from_at)}, {"f": f1, "at": list(to_at)}],
            "boxes": [{"size": [0.52, 0.52, 0.52], "off": [0.0, 0.0, 0.0],
                       "color": "#8b8b8f"}],
            "shadow": True}



def name_slip(f_drop=24, f_land=48, x=1.72, z=2.16):
    """A paper name-slip pinned to the sign that lets go the moment a name vanishes."""
    y = 2.32
    return {"path": [{"f": 0, "at": [x, y, z]},
                     {"f": f_drop, "at": [x, y, z]},
                     {"f": f_land, "at": [round(x + 0.35, 3), 0.60, round(z + 0.55, 3)]},
                     {"f": f_land + 1, "at": [round(x + 0.35, 3), 0.60, round(z + 0.55, 3)],
                      "hidden": True}],
            "boxes": [{"size": [0.34, 0.20, 0.03], "off": [0.0, 0.0, 0.0], "color": PAPER}],
            "shadow": True}


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "witness": "server_friend_a",
        "skeptic": "server_griefer",
        "ghost": "server_friend_b",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    # ---------------- BLOCK 1: HOOK (sign-day) ----------------
    # 01 the spawn sign rewrites itself -- 7 PLAYERS becomes 6 PLAYERS on screen
    sb.add_shot(
        "01",
        set_name="sign-day",
        subject={"at": [1.0, 1.8, 2.0], "h": 2.6},
        shot="wide",
        elevation=6,
        figs={"hero": actor(HERO, HERO_YAW, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "point", "f": 6, "len": 22, "target": HERO_LOOK},
                       {"kind": "expr", "f": 4, "expr": "worried"},
                       {"kind": "headShake", "f": 38, "len": 16}]},
        raw={
            "blockProps": [spawn_sign()],
            "worldMarks": ([sline("7 PLAYERS", y=2.04, f=0, to=29),
                            sline("6 PLAYERS", y=2.04, f=30)]
                           + [sline("EXPECTED", y=1.58, f=0, scale=0.36)]),
            "bursts": [{"at": [1.0, 1.95, 2.25], "f": 30, "n": 12,
                        "colors": ["#fde68a", "#fef3c7"], "size": 0.07, "speed": 1.2}],
             "cam": cam([
                (0, [-0.871, 1.35, 4.4], [1.9, 1.4, 2.8], 42),
                (31, [-0.788, 1.33, 4.352], [1.9, 1.4, 2.8], 42),
                (62, [-0.705, 1.31, 4.304], [1.9, 1.4, 2.8], 42),
            ])},
    )

    # 02 it has stood there since the server opened -- the sign in its plaza
    sb.add_shot(
        "02",
        set_name="sign-day",
        subject={"at": [1.0, 1.8, 2.0], "h": 3.4},
        shot="wide",
        elevation=10,
        figs={"hero": actor(HERO, HERO_YAW, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 22}]},
        raw={
            "blockProps": [spawn_sign()],
            "worldMarks": sign_words("6 PLAYERS", f=0),
             "cam": cam([
                (0, [-1.044, 2.25, 6.07], [1.9, 1.4, 2.8], 42),
                (32, [-0.956, 2.23, 5.972], [1.9, 1.4, 2.8], 42),
                (64, [-0.868, 2.21, 5.874], [1.9, 1.4, 2.8], 42),
            ])},
    )

    # 03 every morning the words are different again -- 6 becomes 5
    sb.add_shot(
        "03",
        set_name="sign-day",
        subject={"at": [1.0, 1.8, 2.0], "h": 1.5},
        shot="closeup",
        elevation=3,
        figs={"hero": actor(HERO, HERO_YAW, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "headShake", "f": 10, "len": 20}]},
        raw={
            "blockProps": [spawn_sign()],
            "worldMarks": ([sline("6 PLAYERS", y=2.04, f=0, to=27),
                            sline("5 PLAYERS", y=2.04, f=28)]
                           + [sline("EXPECTED", y=1.58, f=0, scale=0.36)]),
            "bursts": [{"at": [1.0, 1.95, 2.25], "f": 28, "n": 10,
                        "colors": ["#fde68a"], "size": 0.07, "speed": 1.1}],
             "cam": cam([
                (0, [-0.174, 1.55, 7.459], [1.9, 1.4, 2.8], 46),
                (30, [-0.112, 1.53, 7.319], [1.9, 1.4, 2.8], 46),
                (60, [-0.05, 1.51, 7.18], [1.9, 1.4, 2.8], 46),
            ])},
    )

    # ---------------- BLOCK 2: WATCH (sign-night) ----------------
    # 04 Pip decided to watch the sign -- lantern beside him, stack of blocks
    sb.add_shot(
        "04",
        set_name="sign-night",
        cut=True,
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={"hero": actor(BENCH, 8.0, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "sit", "f": 2, "len": 40},
                       {"kind": "expr", "f": 8, "expr": "worried"}]},
        props=[{"id": "pip-lantern", "item": "lantern", "at": [LANTERN_AT[0], 0.05, LANTERN_AT[2]]}],
        raw={
            "blockProps": [spawn_sign(), bench_prop(), block_stack(n=2)],
            "worldMarks": sign_words("5 PLAYERS", f=0),
             "cam": cam([
                (0, [4.6, 1.95, 6.811], [2.4, 1.3, 3.0], 46),
                (24, [4.534, 1.93, 6.696], [2.4, 1.3, 3.0], 46),
                (47, [4.468, 1.91, 6.582], [2.4, 1.3, 3.0], 46),
            ])},
    )

    # 05 all night with a lantern and a stack of blocks -- he sets another block
    sb.add_shot(
        "05",
        set_name="sign-night",
        subject={"at": [2.8, 0.8, 3.6], "h": 2.0},
        shot="medium",
        elevation=5,
        figs={"hero": actor(BENCH, 8.0, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "sit", "f": 0, "len": 72},
                       {"kind": "place", "f": 18, "len": 14},
                       {"kind": "place", "f": 44, "len": 14}]},
        props=[{"id": "pip-lantern", "item": "lantern", "at": [LANTERN_AT[0], 0.05, LANTERN_AT[2]]}],
        raw={
            "blockProps": [spawn_sign(), bench_prop(), block_stack(n=3),
                           one_block([3.1, 0.30, 4.95], [3.0, 1.66, 4.4], f=28, f1=46)],
            "worldMarks": sign_words("5 PLAYERS", f=0),
             "cam": cam([
                (0, [-0.73, 1.35, 3.665], [2.4, 1.3, 3.0], 42),
                (41, [-0.636, 1.33, 3.645], [2.4, 1.3, 3.0], 42),
                (81, [-0.542, 1.31, 3.625], [2.4, 1.3, 3.0], 42),
            ])},
    )

    # 06 just after three the letters started moving -- F -> FO -> FOU -> FOUR
    sb.add_shot(
        "06",
        set_name="sign-night",
        cut=True,
        subject={"at": [1.0, 1.8, 2.0], "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={"hero": actor(HERO, HERO_YAW, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "lookUp", "f": 4, "len": 24},
                       {"kind": "expr", "f": 10, "expr": "shock"}]},
        raw={
            "blockProps": [spawn_sign()],
            "worldMarks": [
                sline("F", y=2.04, f=6, to=12),
                sline("FO", y=2.04, f=13, to=18),
                sline("FOU", y=2.04, f=19, to=24),
                sline("FOUR", y=2.04, f=25, to=35),
                sline("4 PLAYERS", y=2.04, f=36),
                sline("EXPECTED", y=1.58, f=0, scale=0.36),
            ],
            "bursts": [{"at": [1.0, 2.0, 2.25], "f": 36, "n": 10,
                        "colors": ["#fde68a"], "size": 0.06, "speed": 1.0}],
             "cam": cam([
                (0, [3.127, 2.25, 8.571], [1.9, 1.4, 2.8], 42),
                (26, [3.09, 2.23, 8.398], [1.9, 1.4, 2.8], 42),
                (52, [3.053, 2.21, 8.225], [1.9, 1.4, 2.8], 42),
            ])},
    )

    # 07 not a player, not a glitch, letters writing themselves -- detail on the board
    sb.add_shot(
        "07",
        set_name="sign-night",
        subject={"at": [1.0, 1.8, 2.0], "h": 1.2},
        shot="detail",
        elevation=3,
        figs={"hero": actor(HERO, HERO_YAW, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "lean", "f": 6, "len": 24}]},
        raw={
            "blockProps": [spawn_sign()],
            "worldMarks": sign_words("4 PLAYERS", f=0),
            "bursts": [{"at": [1.0, 2.05, 2.25], "f": 4, "n": 14,
                        "colors": ["#fde68a", "#fef3c7"], "size": 0.055, "speed": 0.9}],
             "cam": cam([
                (0, [1.283, 2.55, 8.668], [1.9, 1.4, 2.8], 42),
                (36, [1.302, 2.53, 8.492], [1.9, 1.4, 2.8], 42),
                (71, [1.32, 2.51, 8.316], [1.9, 1.4, 2.8], 42),
            ])},
    )

    # 08 the sign read: four players are still expected -- wide with Pip
    sb.add_shot(
        "08",
        set_name="sign-night",
        subject={"at": [1.0, 1.8, 2.0], "h": 1.8},
        shot="medium",
        elevation=4,
        figs={"hero": actor(HERO, HERO_YAW, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 18},
                       {"kind": "expr", "f": 4, "expr": "shock"}]},
        raw={
            "blockProps": [spawn_sign()],
            "worldMarks": sign_words("4 PLAYERS", f=0),
             "cam": cam([
                (0, [-2.517, 1.55, 5.35], [1.9, 1.4, 2.8], 42),
                (25, [-2.384, 1.53, 5.274], [1.9, 1.4, 2.8], 42),
                (49, [-2.252, 1.51, 5.197], [1.9, 1.4, 2.8], 42),
            ])},
    )

    # 09 Pip checked the whitelist -- four dead names on the noticeboard
    sb.add_shot(
        "09",
        set_name="sign-night",
        cut=True,
        subject={"at": [WL_AT[0], 2.0, WL_AT[2]], "h": 1.4},
        shot="medium",
        elevation=4,
        figs={"hero": actor(WL_STAND, WL_YAW, tag="Pip", look=[WL_AT[0], 2.0, WL_AT[2]])},
        acts={"hero": [{"kind": "reach", "f": 6, "len": 22,
                        "target": [WL_AT[0], 2.0, WL_AT[2] + 0.1]},
                       {"kind": "expr", "f": 22, "expr": "sad"}]},
        raw={
            "blockProps": [whitelist_board()],
            "worldMarks": ([wl_title(f=0)]
                           + wl_names(["MOTH", "BRAM", "OTIS", "PIP"], f=4)
                           + [{"at": [WL_AT[0] + 0.72, 2.70, WL_FACE], "text": "DEAD",
                               "color": "#ef4444", "scale": 0.28, "from": 24}]),
             "cam": cam([
                (0, [-7.043, 2.55, 5.689], [-4.0, 1.7, 4.7], 42),
                (31, [-6.952, 2.53, 5.659], [-4.0, 1.7, 4.7], 42),
                (61, [-6.861, 2.51, 5.63], [-4.0, 1.7, 4.7], 42),
            ])},
    )

    # ---------------- BLOCK 3: DOUBT (sign-day) ----------------
    # 10 everyone told him he was reading it wrong -- Dara argues with him at the sign
    sb.add_shot(
        "10",
        set_name="sign-day",
        cut=True,
        subject="two:hero,skeptic",
        shot="two_shot",
        elevation=5,
        figs={
            "hero": actor([0.4, 0.0, 4.7], FACE([0.4, 0.0, 4.7], [-1.1, 0.0, 4.1]),
                          tag="Pip", look=[-1.1, 1.4, 4.1]),
            "skeptic": actor([-1.1, 0.0, 4.1], FACE([-1.1, 0.0, 4.1], [0.4, 0.0, 4.7]),
                             tag="Dara", look=[0.4, 1.4, 4.7]),
        },
        acts={
            "skeptic": [{"kind": "talk", "f": 4, "len": 22},
                        {"kind": "expr", "f": 28, "expr": "excited"}],
            "hero": [{"kind": "headShake", "f": 14, "len": 18}],
        },
        raw={
            "blockProps": [spawn_sign()],
            "worldMarks": sign_words("4 PLAYERS", f=0),
            "chatHud": {"lines": [
                {"f": 6, "sender": "Dara", "senderColor": "#fde047",
                 "text": "youre reading a sign wrong"},
            ]},
             "cam": cam([
                (0, [-4.417, 2.25, 6.95], [0.0, 1.4, 4.4], 42),
                (28, [-4.284, 2.23, 6.873], [0.0, 1.4, 4.4], 42),
                (55, [-4.152, 2.21, 6.797], [0.0, 1.4, 4.4], 42),
            ])},
    )

    # 11 then one name vanished off the sign overnight -- 4 becomes 3, both react
    sb.add_shot(
        "11",
        set_name="sign-day",
        subject={"at": [1.0, 1.8, 2.0], "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={
            "hero": actor([0.4, 0.0, 4.7], FACE([0.4, 0.0, 4.7], SIGN_AT),
                          tag="Pip", look=[1.0, 1.9, 2.0]),
            "skeptic": actor([-1.1, 0.0, 4.1], FACE([-1.1, 0.0, 4.1], SIGN_AT),
                             tag="Dara", look=[1.0, 1.9, 2.0]),
        },
        acts={
            "hero": [{"kind": "point", "f": 6, "len": 20, "target": HERO_LOOK},
                     {"kind": "expr", "f": 28, "expr": "shock"}],
            "skeptic": [{"kind": "doubleTake", "f": 30, "len": 18}],
        },
        raw={
            "blockProps": [spawn_sign(), name_slip(f_drop=24, f_land=46)],
            "worldMarks": ([sline("4 PLAYERS", y=2.04, f=0, to=23),
                            sline("3 PLAYERS", y=2.04, f=24)]
                           + [sline("EXPECTED", y=1.58, f=0, scale=0.36)]),
            "bursts": [{"at": [1.0, 1.95, 2.25], "f": 24, "n": 10,
                        "colors": ["#fde68a"], "size": 0.07, "speed": 1.0}],
             "cam": cam([
                (0, [3.76, 1.55, 6.286], [0.2, 1.4, 3.7], 46),
                (27, [3.653, 1.53, 6.209], [0.2, 1.4, 3.7], 46),
                (54, [3.546, 1.51, 6.131], [0.2, 1.4, 3.7], 46),
            ])},
    )

    # 12 that same night somebody logged in -- chat: Moth joined then left
    sb.add_shot(
        "12",
        set_name="sign-night",
        cut=True,
        subject={"at": [1.0, 1.8, 2.0], "h": 2.2},
        shot="wide",
        elevation=9,
        figs={"hero": actor([7.0, 0.0, 2.5], 95.0, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "lookUp", "f": 6, "len": 22},
                       {"kind": "expr", "f": 10, "expr": "shock"}]},
        raw={
            "blockProps": [spawn_sign(), bench_prop()],
            "worldMarks": sign_words("3 PLAYERS", f=0),
            "chatHud": {"lines": [
                {"f": 8, "text": "Moth joined the game"},
                {"f": 26, "text": "Moth left the game"},
            ]},
             "cam": cam([
                (0, [1.077, 1.35, 4.002], [4.0, 1.4, 2.7], 42),
                (24, [1.164, 1.33, 3.963], [4.0, 1.4, 2.7], 42),
                (47, [1.252, 1.31, 3.923], [4.0, 1.4, 2.7], 42),
            ])},
    )

    # 13 Pip sprinted to spawn, but the name was already gone -- he runs up too late
    sb.add_shot(
        "13",
        set_name="sign-night",
        subject={"at": [1.0, 1.5, 2.4], "h": 2.0},
        shot="medium",
        elevation=5,
        figs={"hero": walk_path([[7.0, 0.0, 2.5], [5.9, 0.0, 3.5], [4.4, 0.0, 3.35], [3.3, 0.0, 3.05]],
                                speed=0.13, gait="run", facing=82.0,
                                tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "headDrop", "f": 30, "len": 22}]},
        raw={
            "blockProps": [spawn_sign(), bench_prop(), name_slip(f_drop=52, f_land=62)],
            "worldMarks": sign_words("3 PLAYERS", f=0),
            "chatHud": {"lines": [
                {"f": 22, "text": "Moth left the game"},
            ]},
             "cam": cam([
                (0, [1.04, 2.55, 5.386], [4.6, 1.4, 2.8], 38),
                (32, [1.147, 2.53, 5.309], [4.6, 1.4, 2.8], 38),
                (63, [1.254, 2.51, 5.231], [4.6, 1.4, 2.8], 38),
            ])},
    )

    # 14 next week another name disappeared. Another login. -- 3 becomes 2
    sb.add_shot(
        "14",
        set_name="sign-day",
        cut=True,
        subject={"at": [1.0, 1.8, 2.0], "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={"hero": actor(HERO, HERO_YAW, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "headShake", "f": 12, "len": 22},
                       {"kind": "expr", "f": 34, "expr": "sad"}]},
        raw={
            "blockProps": [spawn_sign(), name_slip(f_drop=32, f_land=56)],
            "worldMarks": ([sline("3 PLAYERS", y=2.04, f=0, to=31),
                            sline("2 PLAYERS", y=2.04, f=32)]
                           + [sline("EXPECTED", y=1.58, f=0, scale=0.36)]),
            "bursts": [{"at": [1.0, 1.95, 2.25], "f": 32, "n": 10,
                        "colors": ["#fde68a"], "size": 0.07, "speed": 1.0}],
            "chatHud": {"lines": [
                {"f": 4, "text": "Bram joined the game"},
                {"f": 22, "text": "Bram left the game"},
            ]},
             "cam": cam([
                (0, [-1.143, 1.35, 3.789], [1.9, 1.4, 2.8], 42),
                (35, [-1.052, 1.33, 3.759], [1.9, 1.4, 2.8], 42),
                (69, [-0.961, 1.31, 3.73], [1.9, 1.4, 2.8], 42),
            ])},
    )

    # ---------------- BLOCK 4: COUNT (sign-night) ----------------
    # 15 he waited at the sign every single night after that -- two names left
    sb.add_shot(
        "15",
        set_name="sign-night",
        cut=True,
        subject={"at": [1.6, 1.2, 2.6], "h": 2.2},
        shot="wide",
        elevation=9,
        figs={"hero": actor(BENCH, 8.0, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "sit", "f": 0, "len": 60},
                       {"kind": "expr", "f": 12, "expr": "sad"}]},
        props=[{"id": "pip-lantern", "item": "lantern", "at": [LANTERN_AT[0], 0.05, LANTERN_AT[2]]}],
        raw={
            "blockProps": [spawn_sign(), bench_prop(), block_stack(n=4)],
            "worldMarks": sign_words("2 PLAYERS", f=0),
             "cam": cam([
                (0, [5.96, 2.55, 5.586], [2.4, 1.3, 3.0], 46),
                (32, [5.853, 2.53, 5.509], [2.4, 1.3, 3.0], 46),
                (64, [5.746, 2.51, 5.431], [2.4, 1.3, 3.0], 46),
            ])},
    )

    # 16 two names left. Then one. -- the sign flips from 2 to 1
    sb.add_shot(
        "16",
        set_name="sign-night",
        subject={"at": [1.0, 1.8, 2.0], "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={"hero": actor(BENCH, 8.0, tag="Pip", look=HERO_LOOK)},
        acts={"hero": [{"kind": "lookUp", "f": 4, "len": 20}]},
        raw={
            "blockProps": [spawn_sign(), bench_prop(), name_slip(f_drop=18, f_land=32)],
            "worldMarks": ([sline("2 PLAYERS", y=2.04, f=0, to=17),
                            sline("1 PLAYER", y=2.04, f=18)]
                           + [sline("EXPECTED", y=1.58, f=0, scale=0.36)]),
            "bursts": [{"at": [1.0, 1.95, 2.25], "f": 18, "n": 10,
                        "colors": ["#fde68a"], "size": 0.07, "speed": 1.0}],
             "cam": cam([
                (0, [6.889, 2.25, 3.86], [1.9, 1.4, 2.8], 46),
                (18, [6.739, 2.23, 3.829], [1.9, 1.4, 2.8], 46),
                (35, [6.589, 2.21, 3.797], [1.9, 1.4, 2.8], 46),
            ])},
    )

    # 17 Pip started checking the whitelist before bed -- one name left: PIP
    sb.add_shot(
        "17",
        set_name="sign-night",
        cut=True,
        subject={"at": [WL_AT[0], 2.0, WL_AT[2]], "h": 1.4},
        shot="medium",
        elevation=4,
        figs={"hero": actor(WL_STAND, WL_YAW, tag="Pip", look=[WL_AT[0], 2.0, WL_AT[2]])},
        acts={"hero": [{"kind": "reach", "f": 8, "len": 20,
                        "target": [WL_AT[0], 2.0, WL_AT[2] + 0.1]},
                       {"kind": "expr", "f": 20, "expr": "sad"}]},
        raw={
            "blockProps": [whitelist_board()],
            "worldMarks": ([wl_title(f=0)] + wl_names(["PIP"], f=8)),
             "cam": cam([
                (0, [-5.9, 1.95, 7.991], [-4.0, 1.7, 4.7], 42),
                (26, [-5.843, 1.93, 7.892], [-4.0, 1.7, 4.7], 42),
                (52, [-5.786, 1.91, 7.793], [-4.0, 1.7, 4.7], 42),
            ])},
    )

    # 18 only his own name was still on it -- close on the single tag
    sb.add_shot(
        "18",
        set_name="sign-night",
        subject={"at": [WL_AT[0] - 0.46, 2.3, WL_AT[2]], "h": 0.9},
        shot="detail",
        elevation=3,
        figs={"hero": actor(WL_STAND, FACE(WL_STAND, WL_AT), tag="Pip",
                            look=[WL_AT[0] - 0.46, 2.3, WL_AT[2]])},
        acts={"hero": [{"kind": "backWalk", "f": 10, "len": 18},
                       {"kind": "expr", "f": 4, "expr": "worried"}]},
        raw={
            "blockProps": [whitelist_board()],
            "worldMarks": ([wl_title(f=0)]
                           + [{"at": [WL_AT[0] - 0.46, 2.34, WL_FACE + 0.03],
                               "text": "PIP", "color": "#fef3c7", "scale": 0.32,
                               "from": 0},
                              {"at": [WL_AT[0] - 0.46, 1.70, WL_FACE + 0.03],
                               "text": "1 NAME", "color": "#fca5a5", "scale": 0.28,
                               "from": 14}]),
             "cam": cam([
                (0, [-7.274, 1.35, 6.834], [-4.2, 1.9, 4.6], 42),
                (24, [-7.182, 1.33, 6.767], [-4.2, 1.9, 4.6], 42),
                (47, [-7.09, 1.31, 6.7], [-4.2, 1.9, 4.6], 42),
            ])},
    )

    # 19 so he stopped logging in at all -- Pip walks off, chat says he left
    sb.add_shot(
        "19",
        set_name="sign-night",
        cut=True,
        subject={"at": [4.4, 0.8, 4.6], "h": 2.2},
        shot="wide",
        elevation=10,
        figs={"hero": walk_path([BENCH, [5.4, 0.0, 5.6], STREET_EXIT], speed=0.12,
                                facing=FACE([5.4, 0.0, 5.6], STREET_EXIT),
                                tag="Pip", look=STREET_EXIT)},
        acts={"hero": [{"kind": "headDrop", "f": 14, "len": 22}]},
        raw={
            "blockProps": [spawn_sign(), bench_prop(), block_stack(n=4)],
            "worldMarks": sign_words("1 PLAYER", f=0),
            "chatHud": {"lines": [{"f": 10, "text": "Pip left the game"}]},
             "cam": cam([
                (0, [9.681, 2.25, 9.71], [5.8, 1.1, 5.4], 38),
                (30, [9.565, 2.23, 9.581], [5.8, 1.1, 5.4], 38),
                (59, [9.448, 2.21, 9.452], [5.8, 1.1, 5.4], 38),
            ])},
    )

    # ---------------- BLOCK 5: GONE (empty) ----------------
    # 20 the morning after, the sign had gone blank -- lantern left on the ground
    sb.add_shot(
        "20",
        set_name="empty-night",
        cut=True,
        subject={"at": [1.0, 1.8, 2.0], "h": 1.6},
        shot="low_angle",
        elevation=2,
        figs={},
        props=[{"id": "dropped-lantern", "item": "lantern", "at": [LANTERN_AT[0], 0.05, LANTERN_AT[2]]}],
        raw={
            "blockProps": [spawn_sign(), bench_prop(), block_stack(n=4),
                           name_slip(f_drop=8, f_land=34)],
            "tags": ["empty_beat"],
             "cam": cam([
                (0, [1.05, 0.95, 6.1], [1.0, 1.75, 2.0], 44),
                (26, [0.98, 0.93, 5.8], [1.0, 1.75, 2.0], 44),
                (53, [0.9, 0.9, 5.5], [1.0, 1.75, 2.0], 44),
            ])},
    )

    # 21 the server has been empty for two years now -- high, empty plaza, blank sign
    sb.add_shot(
        "21",
        set_name="empty-day",
        cut=True,
        subject={"at": [1.0, 1.4, 2.6], "h": 3.0},
        shot="high_angle",
        elevation=14,
        figs={},
        props=[{"id": "dead-lantern", "item": "lantern", "at": [LANTERN_AT[0], 0.12, LANTERN_AT[2]]}],
        raw={
            "blockProps": [spawn_sign(), bench_prop(), block_stack(n=4)],
            "tags": ["empty_beat"],
             "cam": cam([
                (0, [7.0, 5.4, 10.4], [-0.2, 1.0, 3.2], 52),
                (28, [6.6, 5.1, 9.8], [-0.2, 1.0, 3.2], 52),
                (56, [6.2, 4.8, 9.2], [-0.2, 1.0, 3.2], 52),
            ])},
    )

    # 22 but the sign still says one player is expected -- the letters write back
    sb.add_shot(
        "22",
        set_name="empty-day",
        subject={"at": [1.0, 1.8, 2.0], "h": 1.4},
        shot="closeup",
        elevation=3,
        figs={},
        raw={
            "blockProps": [spawn_sign()],
            "tags": ["empty_beat"],
            "worldMarks": ([sline("1 PLAYER", y=2.04, f=8)] +
                           [sline("EXPECTED", y=1.58, f=8, scale=0.36)]),
            "bursts": [{"at": [1.0, 1.95, 2.25], "f": 8, "n": 12,
                        "colors": ["#fde68a"], "size": 0.06, "speed": 1.0}],
            "endToast": {"f": 24, "text": "Subscribed"},
             "cam": cam([
                (0, [1.0, 1.75, 5.9], [1.0, 1.82, 2.05], 40),
                (38, [1.0, 1.73, 5.6], [1.0, 1.82, 2.05], 40),
                (77, [1.0, 1.7, 5.3], [1.0, 1.82, 2.05], 40),
            ])},
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
