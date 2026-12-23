#!/usr/bin/env python3
"""Shot choreography for `the-player-who-kept-one-chest-locked` (22 cues).

Story law used throughout: the chest's LOCK is the prop the film is about, so it is a real
box prop on screen from shot 01 until shot 12 (when Hal opens the chest) and again from
shot 21. Lines are performed by actors, props and the chest itself, never by floating text.

Continuity: the cast only changes at a set change (day -> dusk -> night -> dawn); positions
carry over through `"at": "prev"` so nobody teleports between shots.
"""
from __future__ import annotations

import copy
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import *  # noqa: F403

CHEST = [1.0, 0.0, 3.0]      # chest block origin
CHEST_S = [1.5, 0.75, 3.5]   # chest centre, for reach / point targets
SECOND = [3.0, 0.0, 3.0]     # the new chest Ava and Theo lock beside his
SECOND_S = [3.5, 0.75, 3.5]  # its centre
GATE = [0.0, 0.0, 12.0]

GOLDS = ["#fbbf24", "#fde047", "#f59e0b"]
GREYS = ["#9ca3af", "#d1d5db", "#6b7280"]
REDS = ["#ef4444", "#b91c1c", "#f87171"]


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


def cam_key(f, pos, look, fov, ease="inOut", cut=False):
    k = {"f": f, "pos": [round(float(x), 3) for x in pos],
         "look": [round(float(x), 3) for x in look], "fov": float(fov), "ease": ease}
    if cut:
        k["cut"] = True
    return k


def burst(f, at, colors, n=16, speed=1.0, size=0.12):
    return {"f": f, "at": list(at), "colors": list(colors), "n": n, "speed": speed, "size": size}


def held(pid, item, who):
    return {"id": pid, "item": item, "heldBy": who}


# ---------------------------------------------------------------- the lock prop
LOCK_BOXES = [
    {"size": [0.34, 0.30, 0.16], "off": [0.0, 0.02, 0.0], "color": "#6b7280"},
    {"size": [0.12, 0.16, 0.10], "off": [0.0, 0.30, 0.0], "color": "#9ca3af"},
]
LOCK_AT = [1.5, 0.78, 3.98]      # the chest's front face, at latch height


def padlock(f0=0, drop=None, at=None, rot=None):
    """The padlock: one textured box prop on the latch, optionally flying off on `drop`."""
    base = list(at or LOCK_AT)
    path = [{"f": int(f0), "at": base}]
    if rot:
        path[0]["rot"] = list(rot)
    if drop is not None:
        path.append({"f": int(drop), "at": base})
        path.append({"f": int(drop) + 10, "at": [base[0] + 0.62, 0.06, base[2] + 0.38],
                     "rot": [0, 0, 72]})
    return {"path": path, "boxes": copy.deepcopy(LOCK_BOXES), "shadow": True}


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "server_hero",
        "rico": "server_griefer",
        "ava": "server_friend_a",
        "theo": "server_friend_b",
    })
    sb = ShotBuilder("server-lore", cast=cast, slug=proj_dir.name)

    def chest(open_f=None, at=(1, 0, 3), shift=None, facing="east"):
        e = {"id": "plaza-chest", "at": list(at), "facing": facing}
        e["open"] = [[0, 0], [open_f, 0.92]] if open_f else [[0, 0]]
        if shift:
            e["pos"] = shift
        return e

    HERO_DAY = [0.2, 0.0, 5.0]

    # ---------------- DAY: the lock (01-05) ----------------
    # 01 HOOK — the chest with its real padlock, the owner standing guard
    sb.add_shot(
        "01",
        set_name="plaza-day",
        subject={"at": [1.5, 0.6, 3.5], "h": 1.0},
        shot="three_quarter",
        elevation=7,
        figs={
            "hero": actor(HERO_DAY, FACE(HERO_DAY, CHEST_S), tag="Hal", look=CHEST_S),
            "ava": actor([-2.6, 0.0, 5.4], FACE([-2.6, 0.0, 5.4], CHEST_S), tag="Ava", look=CHEST_S),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "bursts": [burst(18, [1.5, 1.4, 3.9], GOLDS, n=10, speed=0.5)],
            "cam": [
                {"f": 0, "pos": [2.61, 1.25, 3], "look": [0.42, 0.86, 4.18], "fov": 44, "ease": "inOut"},
                {"f": 24, "pos": [3.31, 1.25, 2.6], "look": [0.83, 0.84, 3.92], "fov": 44, "ease": "inOut"},
                {"f": 60, "pos": [4.36, 1.25, 1.99], "look": [0.83, 0.84, 3.92], "fov": 44, "ease": "inOut"},
                {"f": 89, "pos": [5.21, 1.25, 1.5], "look": [0.83, 0.84, 3.92], "fov": 44, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "worried"},
                     {"kind": "headShake", "f": 26, "len": 22},
                     {"kind": "handsBehindBack", "f": 6, "len": 70}],
            "ava": [{"kind": "expr", "f": 12, "expr": "excited"},
                    {"kind": "point", "f": 20, "len": 26, "target": CHEST_S}],
        },
    )

    # 02 PUSH — the padlock itself, nothing else on it
    sb.add_shot(
        "02",
        set_name="plaza-day",
        subject={"at": [1.5, 0.85, 3.98], "h": 0.4},
        shot="closeup",
        elevation=2,
        figs={
            "hero": actor(HERO_DAY, "prev", tag="Hal", look=CHEST_S),
            "ava": actor("prev", "prev", tag="Ava", look=CHEST_S),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "cam": [
                {"f": 0, "pos": [2.61, 1.25, 3], "look": [0.42, 0.89, 4.47], "fov": 38, "ease": "inOut"},
                {"f": 40, "pos": [3.89, 1.25, 2.26], "look": [0.83, 0.87, 4.29], "fov": 38, "ease": "inOut"},
                {"f": 81, "pos": [5.21, 1.25, 1.5], "look": [0.83, 0.87, 4.29], "fov": 38, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "reach", "f": 18, "len": 20, "target": [1.5, 0.9, 3.95]},
                     {"kind": "headShake", "f": 44, "len": 20}],
            "ava": [{"kind": "expr", "f": 30, "expr": "worried"}],
        },
    )

    # 03 RUMOR — the crowd laughs; Rico walks in and raps the lid
    sb.add_shot(
        "03",
        set_name="plaza-day",
        subject="two:ava,rico",
        shot="two_shot",
        elevation=6,
        figs={
            "hero": actor(HERO_DAY, "prev", tag="Hal", look=CHEST_S),
            "ava": actor([-2.6, 0.0, 5.4], FACE([-2.6, 0.0, 5.4], CHEST_S), tag="Ava",
                         look=CHEST_S),
            "rico": walk_path([[-5.2, 0.0, 6.2], [-1.2, 0.0, 5.1]], speed=0.09, facing=-90,
                              tag="Rico", look=CHEST_S),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "chatHud": {"lines": [
                {"f": 6, "sender": "Rico", "senderColor": "#fde047", "text": "bet it's one dirt block"},
                {"f": 32, "sender": "Ava", "senderColor": "#4ade80", "text": "ten emeralds it's empty"},
            ]},
            "cam": [
                {"f": 0, "pos": [2.27, 1.62, 2.49], "look": [0.42, 0.86, 4.18], "fov": 46, "ease": "inOut"},
                {"f": 30, "pos": [3.34, 1.62, 1.65], "look": [0.83, 0.84, 3.92], "fov": 46, "ease": "inOut"},
                {"f": 66, "pos": [4.63, 1.62, 0.64], "look": [0.83, 0.84, 3.92], "fov": 46, "ease": "inOut"},
            ],
        },
        acts={
            "ava": [{"kind": "expr", "f": 4, "expr": "excited"},
                    {"kind": "talk", "f": 30, "len": 18}],
            "rico": [{"kind": "expr", "f": 10, "expr": "excited"},
                     {"kind": "tap", "f": 34, "len": 12, "target": [1.5, 1.1, 3.6]}],
        },
    )

    # 04 THE BOUNCE — Rico swings, the pickaxe kicks back off the lock
    sb.add_shot(
        "04",
        set_name="plaza-day",
        subject="rico",
        shot="over_shoulder",
        elevation=5,
        figs={
            "rico": walk_path([[-1.2, 0.0, 5.1], [0.15, 0.0, 4.4]], speed=0.10, facing=-152,
                              tag="Rico", look=CHEST_S),
            "hero": actor(HERO_DAY, FACE(HERO_DAY, CHEST_S), tag="Hal", look="rico"),
            "ava": actor("prev", "prev", tag="Ava", look="rico"),
        },
        props=[{"id": "rico-pickaxe", "item": "iron_pickaxe", "heldBy": "rico"}],
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "shake": [{"f": 20, "amp": 0.05, "len": 7}],
            "bursts": [burst(20, [1.5, 1.0, 3.95], GREYS, n=14, speed=1.1)],
            "cam": [
                {"f": 0, "pos": [4.64, 1.42, 8.52], "look": [0.4, 0.91, 4.57], "fov": 50, "ease": "inOut"},
                {"f": 20, "pos": [5.36, 1.48, 8.09], "look": [1.17, 0.87, 4.16], "fov": 50, "ease": "inOut"},
                {"f": 44, "pos": [6.23, 1.54, 7.57], "look": [1.17, 0.87, 4.16], "fov": 50, "ease": "inOut"},
                {"f": 71, "pos": [7.21, 1.62, 6.99], "look": [1.17, 0.87, 4.16], "fov": 50, "ease": "inOut"},
            ],
        },
        acts={
            "rico": [{"kind": "expr", "f": 2, "expr": "angry"},
                     {"kind": "swing", "f": 18, "len": 10},
                     {"kind": "fallBack", "f": 30, "len": 16},
                     {"kind": "expr", "f": 34, "expr": "shock"}],
            "hero": [{"kind": "headShake", "f": 44, "len": 18}],
            "ava": [{"kind": "expr", "f": 30, "expr": "shock"}],
        },
    )

    # 05 DARKER — Ava backs away from the chest, Rico still on the floor
    sb.add_shot(
        "05",
        set_name="plaza-day",
        subject="face:ava",
        shot="reaction_closeup",
        elevation=4,
        figs={
            "ava": walk_path([[-2.6, 0.0, 5.4], [-4.0, 0.0, 6.6]], speed=0.08, facing=28,
                             tag="Ava", look=CHEST_S),
            "hero": actor(HERO_DAY, "prev", tag="Hal", look="ava"),
            "rico": actor([0.15, 0.0, 4.4], FACE([0.15, 0.0, 4.4], [-4.0, 0.0, 6.6]), tag="Rico",
                          look="ava"),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "chatHud": {"lines": [
                {"f": 10, "sender": "Ava", "senderColor": "#4ade80", "text": "or something way worse"}]},
            "cam": [
                {"f": 0, "pos": [6.74, 1.5, 16.12], "look": [0.42, 0.86, 4.18], "fov": 52, "ease": "inOut"},
                {"f": 40, "pos": [6.97, 1.5, 15.95], "look": [-0.88, 0.91, 5.11], "fov": 52, "ease": "inOut"},
                {"f": 68, "pos": [7.13, 1.5, 15.83], "look": [-0.88, 0.91, 5.11], "fov": 52, "ease": "inOut"},
            ],
        },
        acts={
            "ava": [{"kind": "expr", "f": 4, "expr": "worried"},
                    {"kind": "talk", "f": 10, "len": 18},
                    {"kind": "backWalk", "f": 36, "len": 18}],
            "hero": [{"kind": "expr", "f": 20, "expr": "sad"}],
            "rico": [{"kind": "expr", "f": 22, "expr": "worried"}],
        },
    )

    # ---------------- DUSK: the guesses (06-08) ----------------
    DUSK_HERO = [0.2, 0.0, 5.0]

    # 06 GUESSES — Ava shows off her books, Theo holds an apple up like a pet
    sb.add_shot(
        "06",
        cut=True,
        set_name="plaza-dusk",
        subject="two:ava,theo",
        shot="two_shot",
        elevation=6,
        figs={
            "hero": actor(DUSK_HERO, FACE(DUSK_HERO, CHEST_S), tag="Hal", look=CHEST_S),
            "ava": actor([-2.9, 0.0, 5.6], FACE([-2.9, 0.0, 5.6], CHEST_S), tag="Ava", look=CHEST_S),
            "theo": actor([3.6, 0.0, 5.5], FACE([3.6, 0.0, 5.5], CHEST_S), tag="Theo", look=CHEST_S),
        },
        props=[
            {"id": "ava-books", "item": "bookshelf", "at": [-2.9, 0.0, 4.75]},
            held("theo-apple", "golden_apple", "theo"),
        ],
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "chatHud": {"lines": [
                {"f": 8, "sender": "Ava", "senderColor": "#4ade80", "text": "enchanted books. easy."},
                {"f": 44, "sender": "Theo", "senderColor": "#60a5fa", "text": "no, it's a pet. alive."},
            ]},
            "cam": [
                {"f": 0, "pos": [2.46, 1.25, 3.1], "look": [0.36, 0.86, 4.22], "fov": 47, "ease": "inOut"},
                {"f": 30, "pos": [3.42, 1.25, 2.54], "look": [0.79, 0.84, 3.95], "fov": 47, "ease": "inOut"},
                {"f": 60, "pos": [4.39, 1.25, 1.99], "look": [0.79, 0.84, 3.95], "fov": 47, "ease": "inOut"},
                {"f": 81, "pos": [5.06, 1.25, 1.6], "look": [0.79, 0.84, 3.95], "fov": 47, "ease": "inOut"},
            ],
        },
        acts={
            "ava": [{"kind": "expr", "f": 2, "expr": "excited"},
                    {"kind": "talk", "f": 8, "len": 20},
                    {"kind": "place", "f": 30, "len": 12}],
            "theo": [{"kind": "expr", "f": 36, "expr": "excited"},
                     {"kind": "lift", "f": 40, "len": 16},
                     {"kind": "talk", "f": 44, "len": 20}],
            "hero": [{"kind": "headShake", "f": 12, "len": 26},
                     {"kind": "headShake", "f": 54, "len": 24}],
        },
    )

    # 07 HE NEVER ANSWERS — Hal refuses both guesses without a word
    sb.add_shot(
        "07",
        set_name="plaza-dusk",
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": actor(DUSK_HERO, FACE(DUSK_HERO, CHEST_S), tag="Hal", look=CHEST_S),
            "ava": actor("prev", "prev", tag="Ava", look="hero"),
            "theo": actor("prev", "prev", tag="Theo", look="hero"),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "cam": [
                {"f": 0, "pos": [2.46, 1.25, 3.1], "look": [-0.5, 0.91, 4.76], "fov": 42, "ease": "inOut"},
                {"f": 44, "pos": [3.81, 1.25, 2.32], "look": [0.79, 0.84, 3.95], "fov": 42, "ease": "inOut"},
                {"f": 85, "pos": [5.06, 1.25, 1.6], "look": [0.79, 0.84, 3.95], "fov": 42, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "sad"},
                     {"kind": "headShake", "f": 10, "len": 30},
                     {"kind": "handsBehindBack", "f": 2, "len": 82},
                     {"kind": "sigh", "f": 56, "len": 22}],
            "ava": [{"kind": "expr", "f": 24, "expr": "worried"}],
            "theo": [{"kind": "point", "f": 18, "len": 20, "target": [0.2, 1.3, 5.0]}],
        },
    )

    # 08 DUSK — the lamps, the crowd drifting off toward their doors
    sb.add_shot(
        "08",
        set_name="plaza-dusk",
        subject={"at": [0.0, 0.0, 8.0], "h": 2.0},
        shot="wide",
        elevation=13,
        figs={
            "hero": actor(DUSK_HERO, FACE(DUSK_HERO, CHEST_S), tag="Hal", look=CHEST_S),
            "ava": walk_path([[-2.9, 0.0, 5.6], [-4.2, 0.0, 7.8]], speed=0.09, facing=-172,
                             tag="Ava", look=CHEST_S),
            "theo": walk_path([[3.6, 0.0, 5.5], [4.4, 0.0, 7.9]], speed=0.09, facing=168,
                              tag="Theo", look=CHEST_S),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "cam": [
                {"f": 0, "pos": [5.7, 1.5, 15.01], "look": [0.36, 0.86, 4.22], "fov": 62, "ease": "inOut"},
                {"f": 40, "pos": [5.87, 1.5, 15.17], "look": [-1.37, 0.93, 5.88], "fov": 62, "ease": "inOut"},
                {"f": 79, "pos": [6.03, 1.5, 15.32], "look": [-1.37, 0.93, 5.88], "fov": 62, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "lookUp", "f": 20, "len": 22}],
            "ava": [{"kind": "expr", "f": 14, "expr": "worried"}],
            "theo": [{"kind": "expr", "f": 16, "expr": "worried"}],
        },
    )

    # ---------------- NIGHT: the raid (09-14) ----------------
    NIGHT_AVA = [-4.2, 0.0, 7.8]
    NIGHT_THEO = [4.4, 0.0, 7.9]
    NIGHT_HERO = [0.2, 0.0, 5.0]

    # 09 THE RAID — the mobs come in through the gate
    sb.add_shot(
        "09",
        set_name="plaza-night",
        subject={"at": [0.0, 0.0, 10.5], "h": 2.0},
        shot="establishing",
        elevation=8,
        figs={
            "hero": actor(NIGHT_HERO, -37.5, tag="Hal", look=[0.0, 1.4, 11.5]),
            "ava": actor(NIGHT_AVA, -48.5, tag="Ava", look=[0.0, 1.4, 11.5]),
            "theo": actor(NIGHT_THEO, 76.0, tag="Theo", look=[0.0, 1.4, 11.5]),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "shake": [{"f": 8, "amp": 0.06, "len": 24}],
            "bursts": [burst(10, [0.0, 0.6, 11.4], REDS, n=18, speed=1.2),
                       burst(40, [-2.5, 0.5, 10.6], REDS, n=14, speed=1.0)],
            "cam": [
                {"f": 0, "pos": [1.47, 1.25, 3.69], "look": [-2, 0.96, 6.4], "fov": 47, "ease": "inOut"},
                {"f": 30, "pos": [2.49, 1.25, 2.89], "look": [-2, 0.96, 6.4], "fov": 47, "ease": "inOut"},
                {"f": 69, "pos": [3.83, 1.25, 1.84], "look": [-2, 0.96, 6.4], "fov": 47, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "shock"},
                     {"kind": "swordUp", "f": 16, "len": 22}],
            "ava": [{"kind": "expr", "f": 4, "expr": "shock"},
                    {"kind": "panicJump", "f": 12, "len": 16}],
            "theo": [{"kind": "expr", "f": 4, "expr": "shock"},
                     {"kind": "swordUp", "f": 18, "len": 22}],
        },
    )

    # 10 RUN FOR THE WALLS — Ava and Theo bolt out left and right
    sb.add_shot(
        "10",
        set_name="plaza-night",
        subject="group:ava,theo",
        shot="two_shot",
        elevation=7,
        figs={
            "ava": walk_path([NIGHT_AVA, [-6.6, 0.0, 6.6]], speed=0.17, facing=-108,
                             tag="Ava", look=[-6.6, 1.2, 6.6]),
            "theo": walk_path([NIGHT_THEO, [6.8, 0.0, 6.8]], speed=0.17, facing=104,
                              tag="Theo", look=[6.8, 1.2, 6.8]),
            "hero": actor(NIGHT_HERO, FACE(NIGHT_HERO, CHEST_S), tag="Hal", look=CHEST_S),
        },
        props=[{"id": "gate-torch", "item": "torch", "at": [0.0, 2.1, 11.8]}],
        raw={
            "tags": ["ignore:ava", "ignore:theo"],
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "cam": [
                {"f": 0, "pos": [9.05, 1.5, 8.79], "look": [0.02, 1.14, 7.36], "fov": 52, "ease": "inOut"},
                {"f": 30, "pos": [9.7, 1.5, 7.91], "look": [0.09, 0.98, 6.75], "fov": 52, "ease": "inOut"},
                {"f": 71, "pos": [10.6, 1.5, 6.7], "look": [0.02, 1.14, 7.08], "fov": 52, "ease": "inOut"},
            ],
        },
        acts={
            "ava": [{"kind": "expr", "f": 2, "expr": "shock"}],
            "theo": [{"kind": "expr", "f": 2, "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 6, "expr": "angry"}],
        },
    )

    # 11 TOWARD IT, NOT AWAY — Hal walks at the chest and puts a hand on the lock
    sb.add_shot(
        "11",
        set_name="plaza-night",
        subject="hero",
        shot="three_quarter",
        elevation=5,
        figs={
            "hero": walk_path([NIGHT_HERO, [0.55, 0.0, 4.25]], speed=0.06, facing=-158,
                              tag="Hal", look=CHEST_S),
            "ava": actor([-6.6, 0.0, 6.6], FACE([-6.6, 0.0, 6.6], [0.55, 0.0, 4.25]), tag="Ava",
                         look="hero"),
            "theo": actor([6.8, 0.0, 6.8], FACE([6.8, 0.0, 6.8], [0.55, 0.0, 4.25]), tag="Theo",
                          look="hero"),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(0)],
            "cam": [
                {"f": 0, "pos": [4.16, 1.25, 5.03], "look": [-3.2, 0.96, 5.8], "fov": 44, "ease": "inOut"},
                {"f": 36, "pos": [2.98, 1.44, 4.25], "look": [-3.02, 0.96, 5.42], "fov": 44, "ease": "inOut"},
                {"f": 72, "pos": [1.8, 1.62, 3.48], "look": [-3.02, 0.96, 5.42], "fov": 44, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "angry"},
                     {"kind": "reach", "f": 44, "len": 22, "target": [1.5, 0.85, 3.9]}],
            "ava": [{"kind": "expr", "f": 30, "expr": "shock"}],
            "theo": [{"kind": "expr", "f": 32, "expr": "shock"}],
        },
    )

    # 12 HE OPENS IT — the padlock drops off and the lid swings up
    sb.add_shot(
        "12",
        set_name="plaza-night",
        subject={"at": [1.5, 0.8, 3.5], "h": 1.0},
        shot="over_shoulder",
        elevation=5,
        figs={
            "hero": actor([0.55, 0.0, 4.25], -158, tag="Hal", look=CHEST_S),
            "ava": actor([-6.6, 0.0, 6.6], FACE([-6.6, 0.0, 6.6], CHEST_S), tag="Ava", look=CHEST_S),
            "theo": actor([6.8, 0.0, 6.8], FACE([6.8, 0.0, 6.8], CHEST_S), tag="Theo", look=CHEST_S),
        },
        raw={
            "chests": [chest(open_f=20)],
            "blockProps": [padlock(0, drop=18)],
            "bursts": [burst(20, [1.5, 1.0, 3.9], GOLDS, n=16, speed=0.8)],
            "cam": [
                {"f": 0, "pos": [2.99, 1.25, 3.92], "look": [0.37, 0.84, 3.98], "fov": 62, "ease": "inOut"},
                {"f": 20, "pos": [3.27, 1.37, 3.5], "look": [0.37, 0.84, 3.98], "fov": 62, "ease": "inOut"},
                {"f": 44, "pos": [3.61, 1.52, 2.99], "look": [0.37, 0.84, 3.98], "fov": 62, "ease": "inOut"},
                {"f": 60, "pos": [3.84, 1.62, 2.65], "look": [0.37, 0.84, 3.98], "fov": 62, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "reach", "f": 8, "len": 16, "target": [1.5, 0.85, 3.9]},
                     {"kind": "lift", "f": 22, "len": 14}],
            "ava": [{"kind": "lean", "f": 26, "len": 18}],
            "theo": [{"kind": "lean", "f": 28, "len": 18}],
        },
    )

    # 13 WHAT CAME OUT — torches, apples and iron tumbling onto the bricks
    sb.add_shot(
        "13",
        set_name="plaza-night",
        subject={"at": [1.6, 0.5, 4.1], "h": 0.9},
        shot="closeup",
        elevation=3,
        figs={
            "hero": actor([0.55, 0.0, 4.25], -160, tag="Hal", look=[1.6, 0.5, 4.1]),
            "ava": actor([-6.6, 0.0, 6.6], FACE([-6.6, 0.0, 6.6], [1.6, 0.5, 4.1]), tag="Ava",
                         look=[1.6, 0.5, 4.1]),
            "theo": actor([6.8, 0.0, 6.8], FACE([6.8, 0.0, 6.8], [1.6, 0.5, 4.1]), tag="Theo",
                          look=[1.6, 0.5, 4.1]),
        },
        props=[
            {"id": "loot-torch", "item": "torch", "at": [0.85, 0.0, 4.15]},
            {"id": "loot-apple", "item": "golden_apple", "at": [1.7, 0.0, 4.45]},
            {"id": "loot-iron", "item": "iron_block", "at": [2.35, 0.0, 4.05]},
        ],
        raw={
            "chests": [chest(open_f=0)],
            "items": [
                {"item": "torch", "f": 6, "from": [1.5, 0.95, 3.7], "land": [0.85, 0.06, 4.15],
                 "toss": 10, "arc": 0.5, "spin": 2},
                {"item": "golden_apple", "f": 14, "from": [1.5, 0.95, 3.7], "land": [1.7, 0.06, 4.45],
                 "toss": 12, "arc": 0.6, "spin": 3},
                {"item": "iron_block", "f": 24, "from": [1.5, 0.95, 3.7], "land": [2.35, 0.06, 4.05],
                 "toss": 12, "arc": 0.5, "spin": 1},
            ],
            "bursts": [burst(30, [1.7, 0.3, 4.1], GOLDS, n=12, speed=0.7)],
            "cam": [
                {"f": 0, "pos": [9.81, 1.5, 9.6], "look": [-0.94, 0.69, 4.83], "fov": 52, "ease": "inOut"},
                {"f": 34, "pos": [10.83, 1.5, 8.31], "look": [-0.25, 0.59, 4.63], "fov": 52, "ease": "inOut"},
                {"f": 69, "pos": [11.89, 1.5, 6.99], "look": [0.44, 0.5, 4.43], "fov": 52, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "expr", "f": 2, "expr": "sad"},
                     {"kind": "headDrop", "f": 34, "len": 26}],
            "ava": [{"kind": "expr", "f": 8, "expr": "shock"}],
            "theo": [{"kind": "expr", "f": 10, "expr": "shock"}],
        },
    )

    # 14 THE FIGHT — everyone swings by torchlight, the plaza holds
    sb.add_shot(
        "14",
        set_name="plaza-night",
        subject={"at": [0.0, 0.0, 8.4], "h": 2.1},
        shot="wide",
        elevation=14,
        figs={
            "hero": walk_path([[0.55, 0.0, 4.25], [0.1, 0.0, 5.6]], speed=0.10, facing=178,
                              tag="Hal", look=[0.0, 1.4, 11.0]),
            "ava": walk_path([[-6.6, 0.0, 6.6], [-3.2, 0.0, 7.4]], speed=0.13, facing=160,
                             tag="Ava", look=[0.0, 1.4, 11.0]),
            "theo": walk_path([[6.8, 0.0, 6.8], [3.4, 0.0, 7.6]], speed=0.13, facing=-160,
                              tag="Theo", look=[0.0, 1.4, 11.0]),
        },
        props=[{"id": "fight-torch-a", "item": "torch", "at": [-2.2, 0.0, 8.2]},
               {"id": "fight-torch-b", "item": "torch", "at": [2.4, 0.0, 8.4]}],
        raw={
            "chests": [chest(open_f=0)],
            "shake": [{"f": 12, "amp": 0.05, "len": 28}],
            "bursts": [burst(24, [0.0, 1.1, 9.6], GREYS, n=16, speed=1.0),
                       burst(52, [-1.2, 1.0, 9.2], GREYS, n=14, speed=1.0)],
            "cam": [
                {"f": 0, "pos": [3.14, 1.62, 4.78], "look": [-3.02, 0.96, 5.42], "fov": 62, "ease": "inOut"},
                {"f": 34, "pos": [3.74, 1.62, 6.57], "look": [-1.55, 0.96, 6.5], "fov": 62, "ease": "inOut"},
                {"f": 69, "pos": [4.35, 1.62, 8.42], "look": [-1.55, 0.96, 6.5], "fov": 62, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "swing", "f": 16, "len": 12}, {"kind": "swing", "f": 48, "len": 12}],
            "ava": [{"kind": "swing", "f": 22, "len": 12}, {"kind": "swing", "f": 58, "len": 12}],
            "theo": [{"kind": "swing", "f": 28, "len": 12}, {"kind": "swing", "f": 62, "len": 12}],
        },
    )

    # ---------------- DAWN: aftermath (15-21) ----------------
    DAWN_HERO = [0.1, 0.0, 5.6]
    DAWN_AVA = [-3.2, 0.0, 7.4]
    DAWN_THEO = [3.4, 0.0, 7.6]

    # 15 THE PLAZA HOLDS — three of them standing in the wreckage at sunrise
    sb.add_shot(
        "15",
        set_name="plaza-dawn",
        subject={"at": [0.0, 0.0, 6.4], "h": 2.0},
        shot="wide",
        elevation=10,
        figs={
            "hero": actor(DAWN_HERO, FACE(DAWN_HERO, CHEST_S), tag="Hal", look=CHEST_S),
            "ava": actor(DAWN_AVA, FACE(DAWN_AVA, CHEST_S), tag="Ava", look=CHEST_S),
            "theo": actor(DAWN_THEO, FACE(DAWN_THEO, CHEST_S), tag="Theo", look=CHEST_S),
        },
        raw={
            "chests": [chest(open_f=0)],
            "cam": [
                {"f": 0, "pos": [2.53, 1.25, 4.85], "look": [-1.55, 0.96, 6.5], "fov": 49, "ease": "inOut"},
                {"f": 25, "pos": [1.81, 1.33, 4.7], "look": [-1.55, 0.96, 6.5], "fov": 49, "ease": "inOut"},
                {"f": 54, "pos": [0.97, 1.42, 4.53], "look": [-1.55, 0.96, 6.5], "fov": 49, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "sigh", "f": 8, "len": 18}],
            "ava": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "headDrop", "f": 14, "len": 20}],
            "theo": [{"kind": "nod", "f": 26, "n": 2}],
        },
    )

    # 16 EMPTY — the lid hangs open, the lock lies on the bricks
    sb.add_shot(
        "16",
        set_name="plaza-dawn",
        subject={"at": [1.5, 0.6, 3.6], "h": 1.0},
        shot="closeup",
        elevation=3,
        figs={
            "hero": actor(DAWN_HERO, FACE(DAWN_HERO, CHEST_S), tag="Hal", look=CHEST_S),
            "ava": actor(DAWN_AVA, FACE(DAWN_AVA, CHEST_S), tag="Ava", look=CHEST_S),
            "theo": actor(DAWN_THEO, FACE(DAWN_THEO, CHEST_S), tag="Theo", look=CHEST_S),
        },
        raw={
            "chests": [chest(open_f=0)],
            "blockProps": [padlock(0, drop=50)],
            "cam": [
                {"f": 0, "pos": [3.34, 1.25, 2.68], "look": [0.74, 0.84, 4.25], "fov": 50, "ease": "inOut"},
                {"f": 32, "pos": [3.06, 1.44, 1.58], "look": [0.74, 0.84, 4.25], "fov": 50, "ease": "inOut"},
                {"f": 63, "pos": [2.8, 1.62, 0.51], "look": [0.74, 0.84, 4.25], "fov": 50, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "headShake", "f": 10, "len": 20},
                     {"kind": "reach", "f": 28, "len": 16, "target": [1.5, 0.5, 3.6]}],
            "ava": [{"kind": "duck", "f": 6, "len": 14}],
        },
        actions=[{"do": "pickup", "who": "hero", "item": "iron_block",
                  "from": [1.5, 0.5, 3.6], "f": 46}],
    )

    # 17 WHAT DID YOU KEEP IN THERE — Ava and Theo turn on him
    sb.add_shot(
        "17",
        set_name="plaza-dawn",
        subject="group:ava,theo",
        shot="two_shot",
        elevation=5,
        figs={
            "ava": walk_path([DAWN_AVA, [-1.05, 0.0, 5.9]], speed=0.06, facing=-118,
                             tag="Ava", look="hero"),
            "theo": actor(DAWN_THEO, FACE(DAWN_THEO, DAWN_HERO), tag="Theo", look="hero"),
            "hero": actor(DAWN_HERO, FACE(DAWN_HERO, DAWN_AVA), tag="Hal", look="ava"),
        },
        raw={
            "chests": [chest(open_f=0)],
            "cam": [
                {"f": 0, "pos": [9.19, 1.5, 2.25], "look": [0.52, 0.91, 6.3], "fov": 66, "ease": "inOut"},
                {"f": 36, "pos": [9.08, 1.68, 2.25], "look": [1.08, 0.93, 6.27], "fov": 66, "ease": "inOut"},
                {"f": 72, "pos": [8.97, 1.85, 2.25], "look": [1.24, 0.93, 6.17], "fov": 66, "ease": "inOut"},
            ],
        },
        acts={
            "ava": [{"kind": "point", "f": 6, "len": 26, "target": [0.1, 1.25, 5.6]}],
            "theo": [{"kind": "point", "f": 12, "len": 24, "target": [0.1, 1.25, 5.6]}],
            "hero": [{"kind": "expr", "f": 16, "expr": "sad"}, {"kind": "sigh", "f": 44, "len": 20}],
        },
    )

    # 18 "I NEVER KEPT ANYTHING FOR MYSELF" — his face answers for him
    sb.add_shot(
        "18",
        set_name="plaza-dawn",
        subject="face:hero",
        shot="reaction_closeup",
        elevation=4,
        figs={
            "hero": actor(DAWN_HERO, -118, tag="Hal", look="ava"),
            "ava": walk_path([[-1.05, 0.0, 5.9], [-1.12, 0.0, 5.68]], speed=0.05,
                             facing=FACE([-1.12, 0.0, 5.68], DAWN_HERO), tag="Ava", look="hero"),
            "theo": actor(DAWN_THEO, FACE(DAWN_THEO, DAWN_HERO), tag="Theo", look="hero"),
        },
        raw={
            "chests": [chest(open_f=0)],
            "cam": [
                {"f": 0, "pos": [1.75, 1.25, 3.45], "look": [-0.48, 0.96, 5.75], "fov": 40, "ease": "inOut"},
                {"f": 30, "pos": [2.76, 1.25, 2.4], "look": [-0.48, 0.96, 5.75], "fov": 40, "ease": "inOut"},
                {"f": 62, "pos": [3.83, 1.25, 1.29], "look": [-0.48, 0.96, 5.75], "fov": 40, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "talk", "f": 4, "len": 24},
                     {"kind": "headShake", "f": 32, "len": 18},
                     {"kind": "expr", "f": 2, "expr": "sad"}],
            "ava": [{"kind": "expr", "f": 28, "expr": "sad"}],
            "theo": [{"kind": "expr", "f": 34, "expr": "sad"}],
        },
    )

    # 19 THE TRUTH — four in the morning, he carries the chest back to the plaza
    sb.add_shot(
        "19",
        cut=True,
        set_name="plaza-night",
        subject="hero",
        shot="three_quarter",
        elevation=6,
        figs={
            "hero": walk_path([[-3.4, 0.0, 6.9], [0.35, 0.0, 4.75]], speed=0.055, facing=-150,
                              tag="Hal", look=CHEST_S),
            "ava": actor([-4.6, 0.0, 7.6], FACE([-4.6, 0.0, 7.6], [-1.0, 0.0, 6.0]), tag="Ava",
                         look="hero"),
            "theo": actor([4.6, 0.0, 7.6], FACE([4.6, 0.0, 7.6], [-1.0, 0.0, 6.0]), tag="Theo",
                          look="hero"),
        },
        raw={
            "chests": [chest(open_f=0, shift=[[0, [-3.0, 0.55, 6.9]], [46, [1.0, 0.0, 3.0]]])],
            "cam": [
                {"f": 0, "pos": [-0.19, 1.25, 5.05], "look": [-4, 0.96, 7.25], "fov": 45, "ease": "inOut"},
                {"f": 44, "pos": [1.32, 1.25, 4.62], "look": [-2.95, 0.96, 6.65], "fov": 45, "ease": "inOut"},
                {"f": 84, "pos": [2.7, 1.25, 4.23], "look": [-2.12, 0.96, 6.17], "fov": 45, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "palms", "f": 0, "len": 46},
                     {"kind": "place", "f": 52, "len": 16},
                     {"kind": "expr", "f": 4, "expr": "worried"}],
            "ava": [{"kind": "expr", "f": 58, "expr": "shock"}],
            "theo": [{"kind": "expr", "f": 60, "expr": "shock"}],
        },
    )

    # 20 BEFORE ANYONE LOGS ON — he fills it while the plaza is empty
    sb.add_shot(
        "20",
        set_name="plaza-night",
        subject={"at": [1.4, 0.85, 3.6], "h": 1.0},
        shot="over_shoulder",
        elevation=5,
        figs={
            "hero": actor([0.35, 0.0, 4.75], -150, tag="Hal", look=CHEST_S),
            "ava": actor([-4.6, 0.0, 7.6], FACE([-4.6, 0.0, 7.6], CHEST_S), tag="Ava", look=CHEST_S,
                         hidden=True),
            "theo": actor([4.6, 0.0, 7.6], FACE([4.6, 0.0, 7.6], CHEST_S), tag="Theo", look=CHEST_S,
                          hidden=True),
        },
        raw={
            "chests": [chest(open_f=12)],
            "items": [
                {"item": "golden_apple", "f": 20, "from": [0.35, 1.15, 4.75], "land": [1.5, 0.65, 3.4],
                 "toss": 10, "arc": 0.35, "spin": 2},
                {"item": "iron_block", "f": 34, "from": [0.35, 1.15, 4.75], "land": [1.5, 0.65, 3.6],
                 "toss": 10, "arc": 0.35, "spin": 1},
                {"item": "torch", "f": 48, "from": [0.35, 1.15, 4.75], "land": [1.5, 0.65, 3.3],
                 "toss": 10, "arc": 0.35, "spin": 2},
            ],
            "bursts": [burst(24, [1.5, 0.9, 3.5], GOLDS, n=8, speed=0.5)],
            "cam": [
                {"f": 0, "pos": [2.57, 1.25, 2.45], "look": [1.21, 0.84, 3.81], "fov": 40, "ease": "inOut"},
                {"f": 32, "pos": [3.62, 1.25, 1.37], "look": [1.21, 0.84, 3.81], "fov": 40, "ease": "inOut"},
                {"f": 64, "pos": [4.66, 1.25, 0.29], "look": [1.21, 0.84, 3.81], "fov": 40, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 18, "target": [1.5, 0.8, 3.5]},
                     {"kind": "reach", "f": 40, "len": 16, "target": [1.5, 0.8, 3.5]},
                     {"kind": "expr", "f": 2, "expr": "neutral"}],
        },
    )

    # 21 THE LOCK WAS NEVER FOR HIM — he pats the chest, a fresh lock goes on
    sb.add_shot(
        "21",
        set_name="plaza-day",
        subject={"at": [1.5, 0.8, 3.5], "h": 1.0},
        shot="closeup",
        elevation=3,
        figs={
            "hero": actor([0.35, 0.0, 4.6], FACE([0.35, 0.0, 4.6], CHEST_S), tag="Hal", look=CHEST_S),
            "ava": walk_path([[-3.4, 0.0, 6.9], [-1.5, 0.0, 5.1]], speed=0.052,
                             facing=FACE([-1.5, 0.0, 5.1], SECOND_S), tag="Ava", look=CHEST_S),
            "theo": walk_path([[3.6, 0.0, 6.9], [3.3, 0.0, 5.2]], speed=0.052,
                              facing=FACE([3.3, 0.0, 5.2], SECOND_S), tag="Theo", look=CHEST_S),
        },
        raw={
            "chests": [chest()],
            "blockProps": [padlock(30)],
            "bursts": [burst(44, [1.5, 1.0, 3.95], GOLDS, n=10, speed=0.6)],
            "cam": [
                {"f": 0, "pos": [1.77, 1.25, 3.85], "look": [-1.52, 0.96, 5.75], "fov": 40, "ease": "inOut"},
                {"f": 40, "pos": [2.62, 1.33, 4.95], "look": [-0.77, 0.96, 5.03], "fov": 40, "ease": "inOut"},
                {"f": 86, "pos": [3.61, 1.42, 6.21], "look": [-0.57, 0.96, 4.85], "fov": 40, "ease": "inOut"},
            ],
        },
        acts={
            "hero": [{"kind": "patChest", "f": 8, "len": 20}, {"kind": "nod", "f": 40, "n": 2}],
            "ava": [{"kind": "nod", "f": 30, "n": 2}],
            "theo": [{"kind": "expr", "f": 26, "expr": "happy"}],
        },
    )

    # 22 A SECOND CHEST — Ava and Theo lock one beside his
    sb.add_shot(
        "22",
        set_name="plaza-day",
        subject={"at": [1.9, 0.5, 4.3], "h": 1.6},
        shot="wide",
        elevation=8,
        figs={
            "hero": actor([0.35, 0.0, 4.6], FACE([0.35, 0.0, 4.6], CHEST_S), tag="Hal", look=CHEST_S),
            "ava": actor("prev", "prev", tag="Ava", look=SECOND_S),
            "theo": actor("prev", "prev", tag="Theo", look=SECOND_S),
        },
        raw={
            "chests": [chest(), chest(at=(3, 0, 3))],
            "blockProps": [
                padlock(0),
                {"path": [{"f": 0, "at": [3.5, 0.78, 3.98]}, {"f": 26, "at": [3.5, 0.78, 3.98]}],
                 "boxes": copy.deepcopy(LOCK_BOXES), "shadow": True},
            ],
            "bursts": [burst(34, [3.5, 1.1, 3.9], GOLDS, n=14, speed=0.8)],
            "endToast": {"f": 44, "text": "Subscribed"},
            "cam": [
                {"f": 0, "pos": [1.65, 1.25, 2.55], "look": [-0.57, 0.96, 4.85], "fov": 46, "ease": "inOut"},
                {"f": 44, "pos": [2.68, 1.25, 1.48], "look": [-0.57, 0.96, 4.85], "fov": 46, "ease": "inOut"},
                {"f": 89, "pos": [3.73, 1.25, 0.39], "look": [-0.57, 0.96, 4.85], "fov": 46, "ease": "inOut"},
            ],
        },
        acts={
            "ava": [{"kind": "thumbsUp", "f": 20, "len": 26}],
            "theo": [{"kind": "wave", "f": 26, "len": 22}],
            "hero": [{"kind": "expr", "f": 6, "expr": "happy"}, {"kind": "wave", "f": 40, "len": 24}],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
