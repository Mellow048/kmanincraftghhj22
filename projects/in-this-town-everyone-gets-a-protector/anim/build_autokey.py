#!/usr/bin/env python3
"""Handcrafted 42-shot choreography for `in-this-town-everyone-gets-a-protector`.

One cue = one shot. Every named object is physically staged; every emotional beat is
performed; the raid (23-33) is a continuous, causal sequence and the ending (34-42) pays
off the name tag and the fear-fuse planted in the first half.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402
from prefabs import build_cast  # noqa: E402

SLUG = PROJ.name
CAST = build_cast({
    "hero": "itt_kid",
    "mom": "itt_mom",
    "dad": "itt_dad",
    "hiss": "creeper_kid",
    "friend": "kid_blue",
    "warden-girl": "itt_girl",
    "big-kid-a": "kid_bully",
    "big-kid-b": "kid_stranger",
    "baker": "villager_butcher",
    "neighbor-a": "villager_farmer",
    "neighbor-b": "villager_librarian",
    "neighbor-c": "villager_cleric",
    "town-kid": "villager_kid",
    "golem": "iron_golem",
    "cat": "cat_tabby",
    "chicken": {"mob": "chicken", "h": 0.7},
    "ravager-a": {"mob": "ravager", "h": 2.6},
    "ravager-b": {"mob": "ravager", "h": 2.6},
    "pillager-a": "pillager",
    "pillager-b": "pillager",
    "pillager-c": "pillager",
})

D, PD, PN, RD, BL, ME = (
    "square-day", "porch-day", "porch-night", "square-raid", "square-blast", "square-memorial",
)
ALL_SETS = [D, PD, PN, RD, BL, ME]

# ------------------------------------------------------------------ lighting
DAY_L = {"hemi": 2.0, "hemiSky": "#fff4d6", "hemiGround": "#6b6a55", "sunI": 2.0,
         "sun": "#fff1d0", "sky": "#63a8ff", "fog": "#cfe6ff", "fogNear": 26, "fogFar": 96, "blockLight": 15}
NIGHT_L = {"hemi": 1.15, "hemiSky": "#9fb0e0", "hemiGround": "#26304a", "sunI": 0.35,
           "sun": "#c8d4ff", "sky": "#0e1526", "fog": "#18203a", "fogNear": 18, "fogFar": 68, "blockLight": 14}
STORM_N_L = {"hemi": 1.0, "hemiSky": "#8a9ac8", "hemiGround": "#1e2438", "sunI": 0.22,
             "sun": "#b8c8ff", "sky": "#0a0e1a", "fog": "#141a2c", "fogNear": 15, "fogFar": 58, "blockLight": 14}
RAID_L = {"hemi": 1.3, "hemiSky": "#b8b0d8", "hemiGround": "#2a2230", "sunI": 0.45,
          "sun": "#d8c8e8", "sky": "#140b18", "fog": "#241528", "fogNear": 16, "fogFar": 64, "blockLight": 14}
BLAST_L = {"hemi": 1.1, "hemiSky": "#a8b0c8", "hemiGround": "#26222c", "sunI": 0.30,
           "sun": "#c8d0e8", "sky": "#0e1119", "fog": "#1c202b", "fogNear": 16, "fogFar": 62, "blockLight": 13}
DAWN_L = {"hemi": 1.85, "hemiSky": "#fff0cc", "hemiGround": "#6b5a44", "sunI": 1.6,
          "sun": "#ffd08a", "sky": "#ffbe7a", "fog": "#f5d9bd", "fogNear": 24, "fogFar": 94, "blockLight": 15}

RAIN = {"storm": {"keys": [[0, 0.55], ["end", 0.9]], "rain": 0.9, "radius": 34, "splash": True}}
RAIN_SOFT = {"storm": {"keys": [[0, 0.42], ["end", 0.22]], "rain": 0.5, "radius": 30, "splash": True}}

# the creeper crater: 13 cells at y=-1 around centre (2.5, 4.5)
CRATER = [
    [2, -1, 4], [1, -1, 4], [3, -1, 4], [2, -1, 3], [2, -1, 5],
    [1, -1, 3], [3, -1, 3], [1, -1, 5], [3, -1, 5], [0, -1, 4],
    [4, -1, 4], [2, -1, 2], [2, -1, 6],
]
BOOM_AT = [2.5, 0.3, 4.5]
TAG_GROUND = [5.75, 0.03, 6.4]
STONE_TAG_ANCHOR = [-4.5, 1.55, 2.08]


# ------------------------------------------------------------------ geometry / prop helpers
def K(f, at, facing=None, **kw):
    d = {"f": f, "at": [round(float(v), 3) for v in at]}
    if facing is not None:
        d["facing"] = round(float(facing), 1)
    d.update(kw)
    return d


def SUB(shot, subject, start, end, az, az2=None, el=7, el2=None, fov=58, fov2=None,
        min_d=4.0, hr=None, move=None, **kw):
    d = {"shot": shot, "subject": subject, "start": start, "end": end,
         "azimuth": az, "azimuthTo": az if az2 is None else az2,
         "elevation": el, "elevationTo": el if el2 is None else el2,
         "fov": fov, "fovTo": fov if fov2 is None else fov2,
         "min_d": min_d}
    if hr is not None:
        d["headroom"] = hr
    if move:
        d["move"] = move
    d.update(kw)
    return d


def P(at, h, facing=0.0, **kw):
    d = {"at": [round(float(v), 3) for v in at], "h": float(h), "facing": float(facing)}
    d.update(kw)
    return d


def at3(at):
    return [round(float(v), 3) for v in at]


def face_to(pos, tgt):
    return round(-math.degrees(math.atan2(tgt[0] - pos[0], tgt[2] - pos[2])), 1)


def bx(size, off, tex=None, **kw):
    d = {"size": [round(float(v), 3) for v in size], "off": [round(float(v), 3) for v in off]}
    if tex is not None:
        d["tex"] = tex
    d.update(kw)
    return d


def held(item, who, pid=None):
    return {"id": pid or f"{item}-{who}", "item": item, "heldBy": who}


def bpk(f, at, **kw):
    d = {"f": f, "at": at3(at)}
    d.update(kw)
    return d


def bprop(path, boxes, **kw):
    d = {"path": path, "boxes": boxes}
    d.update(kw)
    return d


# ------------------------------------------------------------------ the Warden (giant blockProp)
WARDEN_BOXES = [
    # legs (sculk), body core, arms, head, cyan eyes + chest core, antennae
    bx([0.36, 0.82, 0.46], [0.24, 0.0, 0.0], "block/sculk"),
    bx([0.36, 0.82, 0.46], [-0.24, 0.0, 0.0], "block/sculk"),
    bx([1.05, 0.85, 0.66], [0, 0.78, 0], "block/deepslate_tiles"),
    bx([0.92, 0.92, 0.64], [0, 1.55, 0], "block/sculk"),
    bx([0.18, 1.12, 0.26], [0.64, 1.00, 0.0], "block/sculk"),
    bx([0.18, 1.12, 0.26], [-0.64, 1.00, 0.0], "block/sculk"),
    bx([0.74, 0.62, 0.68], [0, 2.42, 0], "block/deepslate_bricks"),
    bx([0.16, 0.10, 0.06], [-0.18, 2.52, 0.35], "block/cyan_concrete"),
    bx([0.16, 0.10, 0.06], [0.18, 2.52, 0.35], "block/cyan_concrete"),
    bx([0.44, 0.44, 0.10], [0, 1.62, 0.33], "block/cyan_concrete"),
    bx([0.10, 0.34, 0.10], [0.20, 3.02, -0.10], "block/cyan_concrete"),
    bx([0.10, 0.34, 0.10], [-0.20, 3.02, -0.10], "block/cyan_concrete"),
]


def warden_bp(at, facing=0.0, rot_keys=None):
    if rot_keys:
        path = [bpk(f, at, facing=facing, rot=list(r), **({"ease": "inOut"} if i else {}))
                for i, (f, r) in enumerate(rot_keys)]
    else:
        path = [bpk(0, at, facing=facing, rot=[0, 0, 0])]
    return bprop(path, WARDEN_BOXES, shadow=True, tags=["warden"])


def tag_bp(path, boxes, **kw):
    return bprop(path, boxes, **kw)


NAME_TAG_BOXES = [
    {"size": [0.28, 0.16, 0.03], "off": [0, 0, 0], "tex": "item/name_tag"},
]


def build(proj_dir: Path) -> None:
    f = Film(SLUG, CAST, default_set=D, sets=ALL_SETS)

    # ================================================================ 01-11 THE BIRTHDAY
    # 01 HOOK - the whole town with its protectors; the hero front and centre
    f.shot("01", set_name=D, scene=True,
        card="HOOK: sunlit square; kids stand with their protectors (huge golem, towering Warden) as the hero bounces in front",
        subject="group:hero,friend,warden-girl", shot="wide", fit=False,
        figs={
            "hero": {"at": [-1.6, 0.0, 3.6], "facing": 0.0, "look": "cam"},
            "friend": {"at": [2.0, 0.0, 2.8], "facing": -10.0, "look": "cam"},
            "golem": {"at": [3.2, 0.0, 1.8], "facing": 10.0},
            "warden-girl": {"at": [-6.4, 0.0, 2.6], "facing": 12.0, "look": "cam"},
            "town-kid": {"at": [0.6, 0.0, 4.6], "facing": -6.0, "look": "cam"},
            "baker": {"at": [4.6, 0.0, 4.4], "facing": 0.0},
        },
        acts={
            "hero": [{"kind": "armsUp", "f": "@protector", "len": 24},
                     {"kind": "bounce", "f": 0, "n": 2, "every": 16, "hop": 0.12},
                     {"kind": "expr", "f": 0, "expr": "excited"}],
            "friend": [{"kind": "nod", "f": 0, "len": 20}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "warden-girl": [{"kind": "armsCrossed", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "neutral"}],
            "golem": [{"kind": "nod", "f": "@ten", "len": 18}],
            "town-kid": [{"kind": "bounce", "f": 0, "n": 2, "every": 14, "hop": 0.10}],
            "baker": [{"kind": "wave", "f": 0, "len": 22}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={"light": DAY_L,
             "blockProps": [warden_bp([-7.6, 0.0, 0.9])],
             "rims": [{"actor": "warden-girl", "at": [-7.6, 2.9, 1.5], "color": "#5ffbff", "i": 2.0, "reach": 6.5}],
             "tags": ["lead:hero"]},
        azimuth=-10, azimuth_to=6, elevation=6, elevation_to=4, fov=68, fov_to=64, min_d=9.2, headroom=0.22,
        sub_shots=[
            SUB("wide", "group:hero,friend,warden-girl", 0, "@kid", -10, 6, 6, 4, 68, 64, 9.2, 0.22),
            SUB("medium", "hero", "@kid", "end", -6, 4, 4, 2, 52, 46, 4.2, 0.18),
        ])

    # 02 - "But mine hissed."
    f.shot("02", set_name=D, scene=True,
        card="Close on the small creeper protector hissing at his own shadow while the hero winces",
        subject="group:hero,hiss", shot="medium", fit=False,
        figs={
            "hero": {"at": [-1.7, 0.0, 3.5], "facing": 0.0, "look": "hiss"},
            "hiss": {"at": [-0.9, 0.0, 3.3], "facing": 0.0, "look": "hero"},
        },
        acts={
            "hiss": [{"kind": "twitch", "f": 0, "len": 28},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "fallBack", "f": "@mine", "len": 10, "dist": 0.3}],
            "hero": [{"kind": "headDrop", "f": "@mine", "len": 12},
                     {"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={"light": DAY_L,
        "bursts": [{"f": "@hissed", "at": [-0.9, 1.15, 3.45], "colors": ["#8cff5a", "#d9ffb0"], "n": 10, "speed": 1.4}]},
        azimuth=-12, azimuth_to=4, elevation=4, elevation_to=2, fov=54, fov_to=48, min_d=4.8, headroom=0.20)

    # 03 - "Tomorrow I turn ten. I already picked his name."
    f.shot("03", set_name=D, scene=True,
        card="The hero takes the blank name tag from Mom and turns it over, already deciding the name",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": [-2.4, 0.0, 3.8], "facing": -24.0, "look": "cam"},
            "mom": {"at": [-3.6, 0.0, 3.2], "facing": 20.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "lookUp", "f": "@Tomorrow", "len": 16},
                     {"kind": "nod", "f": "@ten", "len": 12},
                     {"kind": "lift", "f": "@picked", "len": 20}],
            "mom": [{"kind": "nod", "f": "@name", "len": 16}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        props=[held("name_tag", "hero", pid="name-tag-hero")],
        raw={"light": DAY_L,
             "held": {"hero": [{"f": 0, "item": None}, {"f": "@picked", "item": "name-tag-hero"}]},
             "tags": ["lead:hero"]},
        azimuth=-16, azimuth_to=2, elevation=5, elevation_to=3, fov=54, fov_to=48, min_d=3.6, headroom=0.20)

    # 04 - "Titan. Big, strong, and terrifying."
    f.shot("04", set_name=D, scene=True,
        card="The hero holds the name tag high and flexes; a floating TITAN tag pops over his head",
        subject="hero", shot="closeup", fit=False,
        figs={
            "hero": {"at": [-2.4, 0.0, 3.8], "facing": 0.0, "look": "cam"},
            "friend": {"at": [1.4, 0.0, 3.0], "facing": -14.0, "look": "hero"},
            "town-kid": {"at": [-5.4, 0.0, 4.2], "facing": 10.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "pose", "f": "@Titan", "len": 20},
                     {"kind": "armsUp", "f": "@Big", "len": 16},
                     {"kind": "expr", "f": "@Titan", "expr": "excited"},
                     {"kind": "tag", "f": "@Titan", "text": "TITAN", "len": 60, "size": 1.15}],
            "friend": [{"kind": "doubleTake", "f": "@terrifying", "len": 14}],
            "town-kid": [{"kind": "expr", "f": "@terrifying", "expr": "shock"}],
        },
        props=[held("name_tag", "hero", pid="name-tag-hero")],
        raw={"light": DAY_L, "held": {"hero": [{"f": 0, "item": "name-tag-hero"}]},
             "tags": ["lead:hero"]},
        azimuth=-10, azimuth_to=4, elevation=3, elevation_to=1, fov=50, fov_to=44, min_d=3.2, headroom=0.18)

    # 05 - "My friend's golem is big enough to block the sun."
    f.shot("05", set_name=D, scene=True,
        card="Low angle: the friend's iron golem towers over the square as the friend points up",
        subject=P([3.0, 1.8, 2.4], 2.8, 0, w=3.8), shot="low_angle", fit=False,
        figs={
            "friend": {"at": [2.2, 0.0, 3.0], "facing": -124.0, "look": "golem"},
            "golem": {"at": [3.4, 0.0, 2.2], "facing": 8.0},
            "hero": {"at": [0.2, 0.0, 4.2], "facing": -8.0, "look": "golem"},
        },
        acts={
            "friend": [{"kind": "point", "f": "@golem", "len": 26, "target": [3.4, 2.6, 2.2]}],
            "golem": [{"kind": "armsUp", "f": "@big", "len": 22}, {"kind": "nod", "f": "@sun", "len": 14}],
            "hero": [{"kind": "lookUp", "f": "@block", "len": 24}, {"kind": "expr", "f": "@block", "expr": "excited"}],
        },
        raw={"light": DAY_L},
        elevation=-6, elevation_to=-9, azimuth=-6, azimuth_to=8, fov=56, fov_to=60, min_d=5.6, headroom=0.20)

    # 06 - "A girl got a Warden. Nobody breathes near her."
    f.shot("06", set_name=D, scene=True,
        card="The Warden girl stands beside a towering Warden blockProp; villagers freeze and back off",
        subject=P([-7.4, 1.9, 1.0], 2.6, 0, w=3.8), shot="medium", fit=False,
        figs={
            "warden-girl": {"at": [-6.0, 0.0, 2.8], "facing": 0.0, "look": "cam"},
            "baker": {"at": [-2.8, 0.0, 4.6], "facing": 0.0, "look": "warden-girl"},
            "town-kid": {"at": [-2.0, 0.0, 5.0], "facing": 0.0, "look": "warden-girl"},
            "hero": {"at": [-3.4, 0.0, 4.2], "facing": 0.0, "look": "warden-girl"},
        },
        acts={
            "warden-girl": [{"kind": "armsCrossed", "f": 0, "len": 999}, {"kind": "lookCam", "f": "@Nobody", "len": 20}],
            "baker": [{"kind": "headGrab", "f": "@Nobody", "len": 20}, {"kind": "expr", "f": 0, "expr": "worried"}],
            "town-kid": [{"kind": "panicJump", "f": "@breathes", "len": 10, "hop": 0.15}],
            "hero": [{"kind": "twitch", "f": 0, "len": 40}, {"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={"light": DAY_L,
             "blockProps": [warden_bp([-7.6, 0.0, 0.9])],
             "rims": [{"actor": "warden-girl", "at": [-7.6, 2.9, 1.4], "color": "#5ffbff", "i": 2.4, "reach": 7.0}],
             "tags": ["ignore:baker", "ignore:town-kid"]},
        azimuth=-16, azimuth_to=4, elevation=2, elevation_to=-4, fov=54, fov_to=50, min_d=6.0, headroom=0.20)

    # 07 - birthday at the Protector Stone, the whole village watching
    f.shot("07", set_name=D, scene=True,
        card="Birthday at the Protector Stone: the hero bounces before the monolith while the village and his parents watch",
        subject="group:hero,mom,dad", shot="wide", fit=False,
        figs={
            "hero": {"at": [-4.1, 0.0, 3.35], "facing": 6.0, "look": "cam"},
            "mom": {"at": [-6.2, 0.0, 4.3], "facing": 14.0, "look": "hero"},
            "dad": {"at": [-1.9, 0.0, 4.2], "facing": -16.0, "look": "hero"},
            "friend": {"at": [0.8, 0.0, 3.2], "facing": 0.0, "look": "hero"},
            "warden-girl": {"at": [-7.9, 0.0, 4.9], "facing": 8.0, "look": "hero"},
            "baker": {"at": [2.4, 0.0, 4.9], "facing": -8.0, "look": "hero"},
            "neighbor-a": {"at": [3.8, 0.0, 3.9], "facing": -16.0, "look": "hero"},
            "neighbor-b": {"at": [-9.4, 0.0, 3.6], "facing": 22.0, "look": "hero"},
            "town-kid": {"at": [-8.4, 0.0, 5.2], "facing": 18.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "bounce", "f": "@birthday", "n": 2, "every": 14, "hop": 0.12},
                     {"kind": "armsUp", "f": "@watched", "len": 20},
                     {"kind": "expr", "f": 0, "expr": "excited"}],
            "mom": [{"kind": "palms", "f": "@watched", "len": 20}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "dad": [{"kind": "wave", "f": "@Even", "len": 16}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "friend": [{"kind": "wave", "f": 0, "len": 20}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "warden-girl": [{"kind": "nod", "f": "@watched", "len": 16}],
            "baker": [{"kind": "wave", "f": 0, "len": 30}],
            "neighbor-a": [{"kind": "bounce", "f": 4, "n": 2, "every": 12, "hop": 0.08}],
            "neighbor-b": [{"kind": "nod", "f": 0, "len": 24}],
            "town-kid": [{"kind": "bounce", "f": 0, "n": 2, "every": 16, "hop": 0.10}],
        },
        raw={"light": DAY_L,
             "bursts": [{"f": "@Stone", "at": [-4.5, 2.4, 1.7], "colors": ["#7dfffb", "#ffffff", "#c8f76a"], "n": 16, "speed": 1.6}],
             "tags": ["lead:hero"]},
        azimuth=-12, azimuth_to=4, elevation=8, elevation_to=5, fov=66, fov_to=60, min_d=8.6, headroom=0.22,
        sub_shots=[
            SUB("wide", "group:hero,mom,dad", 0, "@watched", -12, 4, 8, 5, 66, 60, 8.6, 0.22),
            SUB("medium", "hero", "@watched", "end", -6, 2, 4, 2, 50, 44, 4.0, 0.18),
        ])

    # 08 - the creeper steps out of the light
    f.shot("08", set_name=D, scene=True,
        card="Something green steps out of the Protector Stone's light: a small, shaky creeper",
        subject=P([-4.4, 1.4, 2.4], 2.0, 0, w=2.6), shot="medium", fit=False,
        figs={
            "hero": {"at": [-3.2, 0.0, 4.0], "facing": 8.0, "look": "hiss"},
            "hiss": {"at": [-4.3, 0.0, 2.3], "facing": 4.0,
                     "keys": [K(0, [-4.35, 0.0, 2.15], 4, look="hero"),
                              K("@green", [-4.3, 0.0, 2.45], 4, look="hero"),
                              K("@Small", [-4.2, 0.0, 2.85], 2, look="hero"),
                              K("end", [-4.15, 0.0, 3.05], 0, look="hero")]},
        },
        acts={
            "hiss": [{"kind": "twitch", "f": 0, "len": 100},
                     {"kind": "expr", "f": "@Small", "expr": "worried"},
                     {"kind": "headShake", "f": "@Shaky", "len": 24}],
            "hero": [{"kind": "doubleTake", "f": "@creeper", "len": 12},
                     {"kind": "expr", "f": "@creeper", "expr": "shock"}],
        },
        raw={"light": DAY_L,
             "bursts": [{"f": "@light", "at": [-4.5, 1.6, 1.9], "colors": ["#8cff5a", "#d9ffb0", "#ffffff"], "n": 14, "speed": 1.4}]},
        azimuth=-10, azimuth_to=4, elevation=4, elevation_to=2, fov=54, fov_to=48, min_d=3.8, headroom=0.20,
        sub_shots=[
            SUB("medium", P([-4.4, 1.4, 2.4], 2.0, 0, w=2.6), 0, "@creeper", -10, 4, 4, 2, 54, 48, 3.8, 0.20),
            SUB("closeup", "hiss", "@creeper", "end", 0, -6, 2, 0, 46, 42, 3.0, 0.16),
        ])

    # 09 - the baker's cat
    f.shot("09", set_name=D, scene=True,
        card="The baker's cat strolls past; the creeper hisses, leaps and ducks behind the hero",
        subject="group:hero,hiss,cat", shot="medium", fit=False,
        figs={
            "cat": {"at": [-1.6, 0.0, 2.6], "facing": -80.0,
                    "walk": {"via": [[-1.6, 0.0, 2.6], [-0.2, 0.0, 2.3]], "frames": [0, 54]}},
            "hero": {"at": [-3.4, 0.0, 3.5], "facing": -60.0, "look": "cat"},
            "hiss": {"at": [-2.6, 0.0, 3.3], "facing": -70.0,
                     "keys": [K(0, [-2.6, 0.0, 3.3], -70, look="cat"),
                              K("@hissed", [-2.9, 0.0, 3.5], -70, look="cat"),
                              K("@jumped", [-3.7, 0.0, 3.9], -80, look="cat"),
                              K("@behind", [-4.0, 0.0, 4.15], -90, look="cat")]},
        },
        acts={
            "cat": [{"kind": "nod", "f": 0, "len": 40}],
            "hiss": [{"kind": "panicJump", "f": "@hissed", "len": 16, "hop": 0.30},
                     {"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "twitch", "f": 0, "len": 40}],
            "hero": [{"kind": "doubleTake", "f": "@jumped", "len": 12}],
        },
        raw={"light": DAY_L, "tags": ["lead:hero"]},
        azimuth=-18, azimuth_to=6, elevation=5, elevation_to=3, fov=56, fov_to=50, min_d=4.8, headroom=0.20,
        sub_shots=[
            SUB("medium", "group:hero,hiss,cat", 0, "@jumped", -18, 6, 5, 3, 56, 50, 4.8, 0.20),
            SUB("closeup", "hiss", "@jumped", "end", -8, 8, 3, 1, 46, 42, 3.0, 0.16),
        ])

    # 10 - everyone laughs
    f.shot("10", set_name=D, scene=True,
        card="The crowd bursts out laughing; the hero's face falls as he looks at his small hissing protector",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": [-3.4, 0.0, 3.9], "facing": 0.0, "look": "cam"},
            "hiss": {"at": [-2.6, 0.0, 4.2], "facing": -20.0, "look": "hero"},
            "baker": {"at": [-0.8, 0.0, 4.8], "facing": -8.0, "look": "hero"},
            "neighbor-a": {"at": [0.8, 0.0, 4.4], "facing": -16.0, "look": "hero"},
            "friend": {"at": [-5.8, 0.0, 4.6], "facing": 22.0, "look": "hero"},
            "town-kid": {"at": [-6.6, 0.0, 4.0], "facing": 26.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": "@Everyone", "len": 16},
                     {"kind": "expr", "f": "@Titan", "expr": "sad"},
                     {"kind": "armsCrossed", "f": "@weed", "len": 20}],
            "hiss": [{"kind": "curl", "f": 0, "len": 60}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "baker": [{"kind": "bounce", "f": 0, "n": 2, "every": 14, "hop": 0.08}, {"kind": "expr", "f": 0, "expr": "excited"}],
            "neighbor-a": [{"kind": "bounce", "f": 4, "n": 2, "every": 14, "hop": 0.08}, {"kind": "expr", "f": 0, "expr": "excited"}],
            "friend": [{"kind": "bounce", "f": 2, "n": 2, "every": 16, "hop": 0.08}, {"kind": "expr", "f": 0, "expr": "excited"}],
            "town-kid": [{"kind": "bounce", "f": 0, "n": 2, "every": 14, "hop": 0.10}, {"kind": "expr", "f": 0, "expr": "excited"}],
        },
        raw={"light": DAY_L, "tags": ["lead:hero"]},
        azimuth=-14, azimuth_to=4, elevation=5, elevation_to=2, fov=54, fov_to=48, min_d=3.8, headroom=0.20,
        sub_shots=[
            SUB("medium", "hero", 0, "@Titan", -14, 4, 5, 2, 54, 48, 3.8, 0.20),
            SUB("reaction_closeup", "hero", "@Titan", "end", -4, 8, 3, 0, 46, 42, 3.0, 0.16),
        ])

    # 11 - writes HISS on the tag
    f.shot("11", set_name=D, scene=True,
        card="The hero writes one word on the name tag; the floating HISS tag appears over the creeper",
        subject="two:hero,hiss", shot="closeup", fit=False,
        figs={
            "hero": {"at": [-3.5, 0.0, 3.8], "facing": -83.0, "look": "hiss"},
            "hiss": {"at": [-2.7, 0.0, 3.9], "facing": 100.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "reach", "f": "@wrote", "len": 18, "target": [-2.7, 0.9, 3.9]},
                     {"kind": "nod", "f": "@Hiss", "len": 14},
                     {"kind": "expr", "f": "@Hiss", "expr": "happy"}],
            "hiss": [{"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "expr", "f": "@Hiss", "expr": "happy"},
                     {"kind": "bounce", "f": "@Hiss", "n": 2, "every": 10, "hop": 0.10},
                     {"kind": "tag", "f": "@Hiss", "text": "HISS", "len": 50, "size": 1.1}],
        },
        props=[held("name_tag", "hero", pid="name-tag-hero")],
        raw={"light": DAY_L, "held": {"hero": [{"f": 0, "item": "name-tag-hero"}]},
             "glints": [{"actor": "hiss", "f": "@Hiss", "mode": "joy"}]},
        azimuth=-10, azimuth_to=6, elevation=4, elevation_to=2, fov=52, fov_to=46, min_d=3.4, headroom=0.18,
        sub_shots=[
            SUB("three_quarter", "two:hero,hiss", 0, "@wrote", -10, 2, 4, 2, 52, 46, 3.6, 0.18),
            SUB("face_closeup", "hiss", "@wrote", "end", 6, -8, 2, 0, 44, 38, 2.6, 0.15),
        ])

    # ================================================================ 12-22 TRIES, STORM
    # 12 - guarding the porch
    f.shot("12", set_name=PD, scene=True,
        card="Next morning: the hero stands guard on the porch, chest out, creeper beside him",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": [-11.6, 0.0, 2.2], "facing": 0.0, "look": "cam"},
            "hiss": {"at": [-10.5, 0.0, 2.4], "facing": 0.0},
            "mom": {"at": [-12.6, 0.0, 2.45], "facing": 10.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "armsCrossed", "f": 0, "len": 40}, {"kind": "nod", "f": "@guarded", "len": 12},
                     {"kind": "expr", "f": 0, "expr": "happy"}],
            "hiss": [{"kind": "bounce", "f": 0, "n": 2, "every": 14, "hop": 0.08}],
            "mom": [{"kind": "wave", "f": "@morning", "len": 14}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        raw={"light": DAY_L, "tags": ["lead:hero"]},
        azimuth=-14, azimuth_to=4, elevation=5, elevation_to=3, fov=54, fov_to=48, min_d=3.8, headroom=0.20)

    # 13 - the chicken
    f.shot("13", set_name=PD, scene=True,
        card="A chicken clucks past the porch; the creeper jumps a clean foot in the air",
        subject="two:hiss,hero", shot="three_quarter", fit=False,
        figs={
            "chicken": {"at": [-8.8, 0.0, 3.4], "facing": 90.0,
                        "keys": [K(0, [-8.8, 0.0, 3.4], 90), K("end", [-7.9, 0.0, 3.2], 80)]},
            "hiss": {"at": [-10.45, 0.0, 2.35], "facing": -40.0, "look": "chicken"},
            "hero": {"at": [-11.6, 0.0, 2.2], "facing": -20.0, "look": "hiss"},
        },
        acts={
            "chicken": [{"kind": "peck", "f": 0, "len": 20}],
            "hiss": [{"kind": "panicJump", "f": "@jumped", "len": 14, "hop": 0.35},
                     {"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "headGrab", "f": "@clucked", "len": 12}],
            "hero": [{"kind": "headGrab", "f": "@clucked", "len": 12}, {"kind": "expr", "f": 0, "expr": "shock"}],
        },
        raw={"light": DAY_L},
        azimuth=-12, azimuth_to=6, elevation=4, elevation_to=2, fov=54, fov_to=48, min_d=3.6, headroom=0.20)

    # 14 - Mom and the neighbours laugh
    f.shot("14", set_name=PD, scene=True,
        card="Mom laughs on the porch, then the neighbours at the street join in; the hero shrinks",
        subject="mom", shot="reaction_closeup", fit=False,
        figs={
            "mom": {"at": [-12.5, 0.0, 2.45], "facing": 0.0, "look": "cam"},
            "neighbor-a": {"at": [-7.8, 0.0, 3.6], "facing": 20.0, "look": "mom"},
            "neighbor-b": {"at": [-6.6, 0.0, 3.9], "facing": 10.0, "look": "mom"},
            "hero": {"at": [-11.3, 0.0, 2.1], "facing": 0.0, "look": "mom"},
            "hiss": {"at": [-10.5, 0.0, 2.4], "facing": face_to([-10.5, 0, 2.4], [-11.3, 0, 2.1]), "look": "hero"},
        },
        acts={
            "mom": [{"kind": "bounce", "f": 0, "n": 2, "every": 12, "hop": 0.10},
                    {"kind": "expr", "f": 0, "expr": "excited"},
                    {"kind": "talk", "f": "@laughed", "len": 20}],
            "neighbor-a": [{"kind": "bounce", "f": 4, "n": 2, "every": 12, "hop": 0.08}, {"kind": "expr", "f": 0, "expr": "excited"}],
            "neighbor-b": [{"kind": "bounce", "f": 8, "n": 2, "every": 12, "hop": 0.08}, {"kind": "expr", "f": 0, "expr": "excited"}],
            "hero": [{"kind": "headDrop", "f": 0, "len": 20}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "hiss": [{"kind": "curl", "f": 0, "len": 40}, {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={"light": DAY_L},
        azimuth=-12, azimuth_to=4, elevation=5, elevation_to=3, fov=54, fov_to=48, min_d=4.0, headroom=0.20)

    # 15 - the big kids and their golem
    f.shot("15", set_name=PD, scene=True,
        card="The big kids arrive with their golem; one heavy stomp shakes the porch",
        subject=P([-9.2, 1.2, 3.5], 2.2, 0, w=5.0), shot="wide", fit=False,
        figs={
            "golem": {"at": [-8.4, 0.0, 4.9], "facing": 90.0,
                      "keys": [K(0, [-8.4, 0.0, 4.9], 90), K("@stomped", [-7.7, 0.0, 4.7], 90)]},
            "big-kid-a": {"at": [-7.0, 0.0, 5.4], "facing": 131.0, "look": "hero"},
            "big-kid-b": {"at": [-6.2, 0.0, 5.0], "facing": 40.0, "look": "hero"},
            "hero": {"at": [-11.3, 0.0, 2.1], "facing": -55.0, "look": "golem"},
            "hiss": {"at": [-10.5, 0.0, 2.4], "facing": -50.0, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "stomp", "f": "@stomped", "len": 16}, {"kind": "nod", "f": "@heavy", "len": 10}],
            "big-kid-a": [{"kind": "armsCrossed", "f": 0, "len": 40}, {"kind": "point", "f": "@protector", "len": 18, "target": [-10.45, 0.6, 2.4]}],
            "big-kid-b": [{"kind": "bounce", "f": "@stomped", "n": 1, "every": 10, "hop": 0.06}, {"kind": "expr", "f": 0, "expr": "excited"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "shuffle", "f": 0, "len": 20}],
            "hiss": [{"kind": "twitch", "f": 0, "len": 40}, {"kind": "expr", "f": 0, "expr": "worried"}],
        },
        raw={"light": DAY_L, "tags": ["lead:hero"]},
        shake=[{"f": "@stomped", "amp": 0.22, "len": 10}],
        azimuth=-20, azimuth_to=8, elevation=6, elevation_to=4, fov=64, fov_to=58, min_d=7.2, headroom=0.22,
        sub_shots=[
            SUB("wide", P([-9.2, 1.2, 3.5], 2.2, 0, w=5.0), 0, "@stomped", -20, 8, 6, 4, 64, 58, 7.2, 0.22),
            SUB("medium", "hiss", "@stomped", "end", -14, 6, 4, 2, 50, 44, 3.6, 0.18),
        ])

    # 16 - Hiss puffs and glows; the big kids run
    f.shot("16", set_name=PD, scene=True,
        card="The creeper puffs up glowing green; the big kids bolt, then laugh from the fence",
        subject="group:hiss,hero,big-kid-a,big-kid-b", shot="wide", fit=False,
        figs={
            "hiss": {"at": [-10.45, 0.0, 2.4], "facing": -40.0},
            "hero": {"at": [-11.5, 0.0, 2.2], "facing": -20.0, "look": "hiss"},
            "big-kid-a": {"at": [-7.4, 0.0, 5.4], "facing": 60.0,
                          "keys": [K(0, [-7.4, 0.0, 5.4], 60), K("@ran", [-4.6, 0.0, 5.8], 60)]},
            "big-kid-b": {"at": [-6.6, 0.0, 5.0], "facing": 50.0,
                          "keys": [K(0, [-6.6, 0.0, 5.0], 50), K("@ran", [-3.9, 0.0, 5.4], 60)]},
            "golem": {"at": [-7.9, 0.0, 4.8], "facing": 90.0},
        },
        acts={
            "hiss": [{"kind": "bounce", "f": "@puffed", "n": 2, "every": 10, "hop": 0.14},
                     {"kind": "expr", "f": "@glowed", "expr": "angry"},
                     {"kind": "twitch", "f": 0, "len": 30}],
            "big-kid-a": [{"kind": "expr", "f": "@puffed", "expr": "shock"},
                          {"kind": "expr", "f": "@laughed", "expr": "excited"},
                          {"kind": "bounce", "f": "@laughed", "n": 2, "every": 12, "hop": 0.08}],
            "big-kid-b": [{"kind": "expr", "f": "@puffed", "expr": "shock"},
                          {"kind": "expr", "f": "@laughed", "expr": "excited"},
                          {"kind": "bounce", "f": "@laughed", "n": 2, "every": 12, "hop": 0.08}],
            "hero": [{"kind": "armsUp", "f": "@glowed", "len": 16}, {"kind": "expr", "f": "@glowed", "expr": "excited"}],
            "golem": [{"kind": "nod", "f": "@ran", "len": 18}],
        },
        raw={"light": DAY_L,
             "bursts": [{"f": "@glowed", "at": [-10.45, 1.05, 2.75], "colors": ["#8cff5a", "#d9ffb0", "#ffffff"], "n": 16, "speed": 1.7}],
             "glints": [{"actor": "hiss", "f": "@glowed", "mode": "realise"}]},
        azimuth=-16, azimuth_to=6, elevation=5, elevation_to=3, fov=64, fov_to=58, min_d=7.6, headroom=0.22,
        sub_shots=[
            SUB("medium", "hiss", 0, "@ran", -16, 6, 4, 2, 50, 44, 3.4, 0.18),
            SUB("wide", "group:big-kid-a,big-kid-b", "@ran", "end", 10, -6, 6, 4, 60, 54, 6.0, 0.22),
        ])

    # 17 - "Nice protector... walking bomb!"
    f.shot("17", set_name=PD, scene=True,
        card="The big kids yell from the fence, pointing; the hero clenches his fists, the creeper hangs its head",
        subject="two:big-kid-a,big-kid-b", shot="medium", fit=False,
        figs={
            "big-kid-a": {"at": [-6.2, 0.0, 5.6], "facing": 124.0, "look": "hero"},
            "big-kid-b": {"at": [-5.2, 0.0, 6.0], "facing": 112.0, "look": "hero"},
            "hero": {"at": [-11.2, 0.0, 2.2], "facing": 0.0, "look": "big-kid-a"},
            "hiss": {"at": [-10.5, 0.0, 2.4], "facing": 0.0, "look": "big-kid-a"},
        },
        acts={
            "big-kid-a": [{"kind": "talk", "f": "@Nice", "len": 34},
                          {"kind": "point", "f": "@bomb", "len": 16, "target": [-10.5, 0.6, 2.4]},
                          {"kind": "bounce", "f": "@bomb", "n": 2, "every": 10, "hop": 0.08}],
            "big-kid-b": [{"kind": "talk", "f": "@bomb", "len": 20}, {"kind": "expr", "f": 0, "expr": "excited"}],
            "hero": [{"kind": "fists", "f": "@Nice", "len": 20}, {"kind": "expr", "f": "@bomb", "expr": "angry"}],
            "hiss": [{"kind": "headDrop", "f": 0, "len": 30}, {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={"light": DAY_L},
        azimuth=-12, azimuth_to=4, elevation=5, elevation_to=3, fov=54, fov_to=48, min_d=4.4, headroom=0.20)

    # 18 - calm night on the porch
    f.shot("18", set_name=PN, scene=True,
        card="Night: the hero sits on the porch with the creeper leaning against his knee, lantern warm",
        subject="two:hero,hiss", shot="three_quarter", fit=False,
        figs={
            "hero": {"at": [-11.6, 0.0, 1.9], "facing": 0.0, "look": "hiss"},
            "hiss": {"at": [-11.5, 0.0, 2.5], "facing": -10.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999}, {"kind": "sigh", "f": "@night", "len": 20},
                     {"kind": "expr", "f": 0, "expr": "neutral"}],
            "hiss": [{"kind": "curl", "f": 0, "len": 80}, {"kind": "expr", "f": 0, "expr": "neutral"},
                     {"kind": "lookUp", "f": "@sat", "len": 20}],
        },
        raw={"light": NIGHT_L,
             "rims": [{"actor": "hero", "color": "#ffcf8a", "i": 2.0, "reach": 5.0},
                      {"actor": "hiss", "color": "#ffcf8a", "i": 1.8, "reach": 5.0}]},
        azimuth=-12, azimuth_to=4, elevation=4, elevation_to=2, fov=54, fov_to=48, min_d=4.0, headroom=0.20)

    # 19 - thunder
    f.shot("19", set_name=PN, scene=True,
        card="Thunder cracks; the roof rattles and both kid and creeper flinch hard",
        subject="two:hero,hiss", shot="reaction_closeup", fit=False,
        figs={
            "hero": {"at": [-11.6, 0.0, 1.9], "facing": 0.0, "look": "cam"},
            "hiss": {"at": [-11.3, 0.0, 2.55], "facing": 0.0, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "headGrab", "f": "@thunder", "len": 22},
                     {"kind": "expr", "f": "@thunder", "expr": "shock"}],
            "hiss": [{"kind": "panicJump", "f": "@thunder", "len": 16, "hop": 0.30},
                     {"kind": "expr", "f": 0, "expr": "shock"}],
        },
        raw={**RAIN, "light": STORM_N_L},
        shake=[{"f": "@thunder", "amp": 0.28, "len": 14}],
        azimuth=-10, azimuth_to=6, elevation=4, elevation_to=2, fov=52, fov_to=46, min_d=4.0, headroom=0.20)

    # 20 - the roof tile crashes; Hiss leaps into his arms
    f.shot("20", set_name=PN, scene=True,
        card="A roof tile crashes down the porch roof; the creeper leaps into the hero's arms",
        subject="two:hero,hiss", shot="medium", fit=False,
        figs={
            "hero": {"at": [-11.6, 0.0, 1.9], "facing": 0.0, "look": "hiss"},
            "hiss": {"at": [-10.9, 0.0, 2.75], "facing": 0.0, "look": "hero",
                     "keys": [K(0, [-10.9, 0.0, 2.75], 0),
                              K("@leaped", [-11.2, 0.45, 2.4], 0),
                              K("end", [-11.0, 0.0, 2.6], 0)]},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "armsUp", "f": "@arms", "len": 20},
                     {"kind": "expr", "f": "@crashed", "expr": "shock"}],
            "hiss": [{"kind": "panicJump", "f": "@leaped", "len": 16, "hop": 0.5},
                     {"kind": "expr", "f": 0, "expr": "shock"}],
        },
        raw={**RAIN, "light": STORM_N_L,
             "blockProps": [bprop([bpk(0, [-12.4, 3.6, 2.9], rot=[0, 0, 0]),
                                   bpk("@crashed", [-12.4, 0.06, 3.05], rot=[18, 0, -24], ease="expoIn"),
                                   bpk("end", [-12.4, 0.06, 3.05], rot=[18, 0, -24])],
                                  [bx([0.5, 0.14, 0.5], [0, 0, 0], "block/spruce_planks")],
                                  shadow=True, tags=["tile"])],
             "bursts": [{"f": "@crashed", "at": [-12.4, 0.3, 3.0], "colors": ["#8a6a4a", "#c9b090", "#ffffff"], "n": 12, "speed": 1.5}]},
        azimuth=-14, azimuth_to=4, elevation=5, elevation_to=2, fov=52, fov_to=46, min_d=3.8, headroom=0.20,
        sub_shots=[
            SUB("medium", "two:hero,hiss", 0, "@leaped", -14, 4, 5, 2, 52, 46, 3.8, 0.20),
            SUB("closeup", "hiss", "@leaped", "end", -6, 8, 3, 1, 46, 42, 2.8, 0.16),
        ])

    # 21 - he shook at thunder, cats and falling leaves
    f.shot("21", set_name=PN, scene=True,
        card="The creeper trembles in the hero's lap at thunder, at the cat under the eave, at falling leaves",
        subject="two:hero,hiss", shot="medium", fit=False,
        figs={
            "hero": {"at": [-11.5, 0.0, 1.95], "facing": 0.0, "look": "hiss"},
            "hiss": {"at": [-11.0, 0.0, 2.3], "facing": -20.0, "look": "cat",
                     "keys": [K(0, [-11.0, 0.0, 2.3], -20), K("@cats", [-11.05, 0.0, 2.32], -30),
                              K("@falling", [-11.0, 0.0, 2.3], -10)]},
            "cat": {"at": [-9.4, 0.0, 1.5], "facing": 90.0, "look": "hiss"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "headShake", "f": "@supposed", "len": 20},
                     {"kind": "patChest", "f": "@shook", "len": 20},
                     {"kind": "expr", "f": 0, "expr": "sad"}],
            "hiss": [{"kind": "twitch", "f": 0, "len": 100},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "headGrab", "f": "@thunder", "len": 16},
                     {"kind": "fallBack", "f": "@cats", "len": 8, "dist": 0.2}],
            "cat": [{"kind": "curl", "f": 0, "len": 999}],
        },
        raw={**RAIN_SOFT, "light": NIGHT_L,
             "items": [{"item": "oak_leaves", "from": [-12.6, 3.2, 3.4], "land": [-12.3, 0.06, 3.5], "f": "@falling", "toss": 8, "arc": 0.2},
                       {"item": "oak_leaves", "from": [-11.2, 3.1, 3.6], "land": [-10.9, 0.06, 3.7], "f": "@falling+8", "toss": 8, "arc": 0.2}]},
        azimuth=-10, azimuth_to=4, elevation=4, elevation_to=1, fov=52, fov_to=46, min_d=3.6, headroom=0.18,
        sub_shots=[
            SUB("medium", "two:hero,hiss", 0, "@cats", -10, 4, 4, 1, 52, 46, 3.6, 0.18),
            SUB("closeup", "hiss", "@cats", "end", -4, 8, 3, 0, 46, 42, 2.8, 0.16),
        ])

    # 22 - the whisper
    f.shot("22", set_name=PN, scene=True,
        card="He holds the creeper close and whispers; the creeper calms in his arms",
        subject="two:hero,hiss", shot="closeup", fit=False,
        figs={
            "hero": {"at": [-11.6, 0.0, 1.9], "facing": 0.0, "look": "hiss"},
            "hiss": {"at": [-11.35, 0.0, 2.45], "facing": -6.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "sit", "f": 0, "len": 999},
                     {"kind": "talk", "f": "@okay", "len": 22},
                     {"kind": "nod", "f": "@whispered", "len": 16},
                     {"kind": "patChest", "f": "@too", "len": 16},
                     {"kind": "expr", "f": "@too", "expr": "happy_tears"}],
            "hiss": [{"kind": "expr", "f": 0, "expr": "sad"},
                     {"kind": "expr", "f": "@okay", "expr": "happy"},
                     {"kind": "curl", "f": "@too", "len": 40}],
        },
        raw={**RAIN_SOFT, "light": NIGHT_L,
             "rims": [{"actor": "hero", "color": "#ffcf8a", "i": 2.2, "reach": 4.5},
                      {"actor": "hiss", "color": "#ffcf8a", "i": 2.0, "reach": 4.5}]},
        azimuth=-8, azimuth_to=4, elevation=4, elevation_to=1, fov=48, fov_to=42, min_d=3.2, headroom=0.18,
        sub_shots=[
            SUB("closeup", "two:hero,hiss", 0, "@whispered", -8, 4, 4, 1, 48, 42, 3.2, 0.18),
            SUB("reaction_closeup", "hiss", "@whispered", "end", 4, -6, 2, 0, 42, 38, 2.6, 0.15),
        ])

    # ================================================================ 23-33 THE RAID
    # 23 - the horn; pillagers and two ravagers march through the gate
    f.shot("23", set_name=RD, scene=True,
        card="The raid horn howls; pillagers and two ravagers pour through the gate into the village",
        subject=P([8.5, 1.3, -3.6], 3.0, 0, w=5.0), shot="wide", fit=False,
        figs={
            "pillager-a": {"keys": [K(0, [8.5, 0.0, -6.8], 0), K("@marched", [8.5, 0.0, -2.8], 0)]},
            "pillager-b": {"keys": [K(0, [7.3, 0.0, -6.4], 0), K("@marched", [7.1, 0.0, -2.6], 0)]},
            "pillager-c": {"keys": [K(0, [9.8, 0.0, -6.6], 0), K("@marched", [9.9, 0.0, -2.9], 0)]},
            "ravager-a": {"keys": [K(0, [8.4, 0.0, -8.6], 0), K("@two", [8.4, 0.0, -4.6], 0)]},
            "ravager-b": {"keys": [K(0, [8.6, 0.0, -10.0], 0), K("@ravagers", [8.6, 0.0, -5.8], 0)]},
        },
        acts={
            "pillager-a": [{"kind": "aim", "f": 0, "len": 40}],
            "pillager-b": [{"kind": "aim", "f": 6, "len": 36}],
            "pillager-c": [{"kind": "aim", "f": 12, "len": 30}],
            "ravager-a": [{"kind": "roar", "f": "@two", "len": 20}],
            "ravager-b": [{"kind": "roar", "f": "@ravagers", "len": 20}],
        },
        raw={"light": RAID_L,
             "raidBar": {"label": "Raid"},
             "raidSky": [[0, 0.85]],
             "banners": [{"at": [5, 0, -5]}, {"at": [12, 0, -3]}]},
        azimuth=-6, azimuth_to=8, elevation=6, elevation_to=4, fov=64, fov_to=58, min_d=7.0, headroom=0.22,
        sub_shots=[
            SUB("wide", P([8.5, 1.3, -3.6], 3.0, 0, w=5.0), 0, "@Pillagers", -6, 8, 6, 4, 64, 58, 7.0, 0.22),
            SUB("medium", P([8.5, 1.3, -5.2], 2.6, 0, w=3.4), "@Pillagers", "end", 6, -6, 4, 2, 54, 48, 4.6, 0.18),
        ])

    # 24 - arrows; the golem charges and is knocked flat
    f.shot("24", set_name=RD, scene=True,
        card="Pillager arrows slam into the bakery wall; the golem charges a ravager and is knocked flat",
        subject=P([5.6, 1.0, 3.6], 2.2, 0, w=5.2), shot="wide", fit=False,
        figs={
            "pillager-a": {"at": [9.2, 0.0, -1.0], "facing": 67.0, "look": [4.6, 1.1, 1.0]},
            "neighbor-a": {"keys": [K(0, [-0.6, 0.0, 4.4], 90), K("@inside", [4.2, 0.0, 1.8], -118, gait="run")]},
            "golem": {"keys": [K(0, [6.6, 0.0, 6.6], -150), K("@charged", [6.9, 0.0, 3.3], -149),
                               K("@flat+8", [5.6, 0.0, 3.9], -120, tilt=[-72, 0])]},
            "ravager-a": {"at": [8.2, 0.0, 2.2], "facing": 30.0, "look": "golem"},
            "friend": {"at": [5.4, 0.0, 6.9], "facing": -157.0, "look": "golem"},
        },
        acts={
            "pillager-a": [{"kind": "fire", "f": "@arrows", "len": 10}],
            "golem": [{"kind": "hurt", "f": "@flat", "len": 12}, {"kind": "fallBack", "f": "@flat", "len": 14, "dist": 1.0}],
            "ravager-a": [{"kind": "bite", "f": "@flat", "len": 12}, {"kind": "roar", "f": "@flat+6", "len": 18}],
            "friend": [{"kind": "point", "f": "@charged", "len": 20, "target": [6.9, 1.0, 3.3]},
                       {"kind": "expr", "f": "@flat", "expr": "shock"}],
        },
        raw={"light": RAID_L, "raidBar": {"label": "Raid"}, "raidSky": [[0, 0.85]],
             "arrows": [
                 {"f": "@arrows", "from": [9.2, 1.5, -1.0], "to": [4.6, 1.1, 1.01], "n": 7},
                 {"f": "@arrows+8", "from": [9.6, 1.4, -1.2], "to": [5.2, 1.5, 1.01], "n": 7},
                 {"f": "@arrows+16", "from": [8.9, 1.6, -0.8], "to": [3.9, 0.9, 1.01], "n": 7},
             ]},
        azimuth=-10, azimuth_to=8, elevation=7, elevation_to=4, fov=62, fov_to=56, min_d=6.0, headroom=0.22,
        sub_shots=[
            SUB("wide", P([5.6, 1.0, 3.6], 2.2, 0, w=5.2), 0, "@charged", -10, 8, 7, 4, 62, 56, 6.0, 0.22),
            SUB("two_shot", "two:golem,ravager-a", "@charged", "end", -24, -6, 5, 2, 50, 44, 4.4, 0.18),
        ])

    # 25 - the Warden's blast flips one ravager
    f.shot("25", set_name=RD, scene=True,
        card="The Warden's cyan sonic blast knocks a ravager over; the second ravager keeps coming",
        subject=P([7.0, 1.3, 3.4], 2.6, 0, w=5.0), shot="three_quarter", fit=False,
        figs={
            "warden-girl": {"at": [6.2, 0.0, 5.8], "facing": 12.0, "look": "cam"},
            "ravager-a": {"keys": [K(0, [6.2, 0.0, 1.9], -25),
                                   K("@blast", [6.2, 0.0, 1.9], -25),
                                   K("@flipped+4", [5.4, 0.25, 2.4], -70, tilt=[-12, 100]),
                                   K("end", [5.2, 0.0, 2.6], -80, tilt=[-8, 96])]},
            "ravager-b": {"keys": [K(0, [8.8, 0.0, -1.6], 0), K("@kept", [7.8, 0.0, 2.4], 10)]},
        },
        acts={
            "warden-girl": [{"kind": "armsCrossed", "f": 0, "len": 40},
                            {"kind": "lookCam", "f": "@flipped", "len": 20}],
            "ravager-a": [{"kind": "hurt", "f": "@flipped", "len": 12}, {"kind": "roar", "f": "@blast", "len": 18}],
            "ravager-b": [{"kind": "roar", "f": "@kept", "len": 18}],
        },
        raw={"light": RAID_L, "raidBar": {"label": "Raid"}, "raidSky": [[0, 0.85]],
             "blockProps": [warden_bp([7.6, 0.0, 4.9], rot_keys=[(0, [0, 0, 0]), ("@blast", [0, 0, -7])])],
             "rims": [{"actor": "warden-girl", "at": [7.6, 2.9, 5.4], "color": "#5ffbff", "i": 2.2, "reach": 7.0}],
             "shocks": [{"f": "@blast", "at": [7.2, 0.5, 4.2], "radius": 5.5, "speed": 0.75,
                         "rings": "both", "color": "#6ffcff", "shake": [0.3, 10]}]},
        azimuth=-14, azimuth_to=6, elevation=6, elevation_to=3, fov=58, fov_to=52, min_d=5.6, headroom=0.20)

    # 26 - cornered by the second ravager
    f.shot("26", set_name=RD, scene=True,
        card="The second ravager corners the hero; its jaw opens wide and he cannot move",
        subject=P([0.0, 1.4, 3.7], 2.4, 0, w=4.4), shot="medium", fit=False,
        figs={
            "hero": {"at": [-0.9, 0.0, 4.3], "facing": -126.0, "look": "ravager-b"},
            "ravager-b": {"keys": [K(0, [0.9, 0.0, 3.0], 54), K("@cornered", [0.2, 0.0, 3.4], 60)]},
        },
        acts={
            "hero": [{"kind": "twitch", "f": 0, "len": 60},
                     {"kind": "expr", "f": 0, "expr": "shock"},
                     {"kind": "headShake", "f": "@move", "len": 18}],
            "ravager-b": [{"kind": "bite", "f": "@opened", "len": 12},
                          {"kind": "roar", "f": "@opened+6", "len": 22},
                          {"kind": "stomp", "f": 0, "len": 20}],
        },
        raw={"light": RAID_L, "raidBar": {"label": "Raid"}, "raidSky": [[0, 0.85]]},
        shake=[{"f": "@opened", "amp": 0.25, "len": 12}],
        azimuth=25, azimuth_to=8, elevation=7, elevation_to=4, fov=56, fov_to=50, min_d=4.8, headroom=0.20,
        sub_shots=[
            SUB("wide", P([0.0, 1.2, 3.8], 2.8, 0, w=6.0), 0, "@opened", 25, 8, 7, 4, 60, 54, 5.2, 0.22),
            SUB("closeup", P([0.2, 1.8, 3.4], 1.6, 0, w=2.4), "@opened", "end", 30, 10, 8, 2, 46, 40, 3.2, 0.16),
        ])

    # 27 - "Hiss! Run!"
    f.shot("27", set_name=RD, scene=True,
        card="The hero screams at his creeper to run, pointing past the ravager",
        subject="hero", shot="closeup", fit=False,
        figs={
            "hero": {"at": [-0.9, 0.0, 4.3], "facing": 69.0, "look": "hiss"},
            "hiss": {"at": [-2.2, 0.0, 4.8], "facing": -69.0, "look": "hero"},
            "ravager-b": {"at": [0.4, 0.0, 3.2], "facing": 60.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "scream", "f": "@Hiss", "len": 12},
                     {"kind": "talk", "f": "@Hiss", "len": 26},
                     {"kind": "point", "f": "@Run", "len": 14, "target": [-2.2, 0.9, 4.8]}],
            "hiss": [{"kind": "twitch", "f": 0, "len": 30},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "headShake", "f": "@Run", "len": 14}],
        },
        raw={"light": RAID_L, "raidBar": {"label": "Raid"}, "raidSky": [[0, 0.85]], "tags": ["lead:hero"]},
        azimuth=-16, azimuth_to=4, elevation=4, elevation_to=2, fov=46, fov_to=40, min_d=3.0, headroom=0.18)

    # 28 - the realization
    f.shot("28", set_name=RD, scene=True,
        card="The hero's eyes go wide: he finally understands what his jumpy creeper really is",
        subject="hero", shot="closeup", fit=False,
        figs={
            "hero": {"at": [-1.2, 0.0, 4.4], "facing": 66.0, "look": "hiss"},
            "hiss": {"at": [-2.3, 0.0, 4.9], "facing": -66.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "doubleTake", "f": "@realized", "len": 12},
                     {"kind": "expr", "f": "@realized", "expr": "shock"},
                     {"kind": "headGrab", "f": "@was", "len": 14}],
            "hiss": [{"kind": "twitch", "f": 0, "len": 30}, {"kind": "bounce", "f": "@was", "n": 1, "hop": 0.10}],
        },
        raw={"light": RAID_L, "glints": [{"actor": "hero", "f": "@realized", "mode": "realise"}],
             "raidSky": [[0, 0.85]]},
        azimuth=-14, azimuth_to=4, elevation=4, elevation_to=1, fov=46, fov_to=40, min_d=2.8, headroom=0.16)

    # 29 - every scare charged him; his fear was his fuse
    f.shot("29", set_name=RD, scene=True,
        card="The creeper trembles and flickers green; the hero nods as he sees the charge in him",
        subject="two:hiss,hero", shot="medium", fit=False,
        figs={
            "hiss": {"at": [-2.3, 0.0, 4.9], "facing": 0.0, "look": "cam"},
            "hero": {"at": [-1.4, 0.0, 4.3], "facing": 56.0, "look": "hiss"},
        },
        acts={
            "hiss": [{"kind": "bounce", "f": "@charged", "n": 2, "hop": 0.10},
                     {"kind": "expr", "f": 0, "expr": "worried"},
                     {"kind": "twitch", "f": 0, "len": 40}],
            "hero": [{"kind": "nod", "f": "@fuse", "len": 16},
                     {"kind": "point", "f": "@charged", "len": 16, "target": [-2.3, 0.9, 4.9]}],
        },
        raw={"light": RAID_L, "raidSky": [[0, 0.85]],
             "glints": [{"actor": "hiss", "f": "@charged", "mode": "tink"}],
             "bursts": [{"f": "@charged", "at": [-2.3, 0.9, 5.0], "colors": ["#8cff5a", "#ffffff"], "n": 10, "speed": 1.2}]},
        azimuth=-8, azimuth_to=6, elevation=4, elevation_to=1, fov=46, fov_to=40, min_d=3.0, headroom=0.18)

    # 30 - for the first time, toward danger
    f.shot("30", set_name=RD, scene=True,
        card="For the first time the creeper turns toward danger instead of away, and runs",
        subject=P([-1.4, 0.8, 4.7], 1.8, 0, w=3.6), shot="three_quarter", fit=False,
        figs={
            "hiss": {"keys": [K(0, [-2.3, 0.0, 4.9], -90),
                              K("@danger", [-1.4, 0.0, 4.7], -100, gait="run"),
                              K("@away", [-1.2, 0.0, 4.65], -100, gait="run"),
                              K("@Toward", [-0.6, 0.0, 4.5], -110, gait="run")]},
            "hero": {"at": [-1.9, 0.0, 4.6], "look": "hiss",
                     "keys": [K(0, [-1.9, 0.0, 4.6], 53), K("@danger", [-1.9, 0.0, 4.6], -60),
                              K("end", [-1.9, 0.0, 4.6], -94)]},
        },
        acts={
            "hiss": [{"kind": "expr", "f": "@danger", "expr": "angry"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "shock"}, {"kind": "armsUp", "f": "@danger", "len": 14}],
        },
        raw={"light": RAID_L, "raidSky": [[0, 0.85]]},
        azimuth=-30, azimuth_to=-12, elevation=5, elevation_to=2, fov=50, fov_to=44, min_d=3.4, headroom=0.18)

    # 31 - straight at the ravager, hissing loud; the ravager swings
    f.shot("31", set_name=RD, scene=True,
        card="The creeper charges the ravager hissing; the ravager swings its horned head",
        subject=P([0.8, 0.9, 3.9], 1.8, 0, w=4.2), shot="dutch", fit=False, roll=-6, roll_to=-9,
        figs={
            "hiss": {"keys": [K(0, [-0.6, 0.0, 4.5], -120, gait="run"),
                              K("@hissing", [1.0, 0.0, 4.1], -125, gait="run"),
                              K("@loud", [1.7, 0.0, 4.0], -125)]},
            "ravager-b": {"at": [1.9, 0.0, 3.0], "facing": 11.0, "look": "hiss"},
            "hero": {"at": [-1.4, 0.0, 4.6], "facing": -68.0, "look": "hiss"},
        },
        acts={
            "ravager-b": [{"kind": "roar", "f": "@swung", "len": 20}, {"kind": "bite", "f": "@swung", "len": 12}],
            "hero": [{"kind": "expr", "f": 0, "expr": "shock"}],
        },
        raw={"light": RAID_L, "raidBar": {"label": "Raid"}, "raidSky": [[0, 0.85]]},
        shake=[{"f": "@swung", "amp": 0.2, "len": 10}],
        azimuth=-24, azimuth_to=6, elevation=6, elevation_to=3, fov=54, fov_to=48, min_d=4.2, headroom=0.20)

    # 32 - the explosion
    f.shot("32", set_name=RD, scene=True,
        card="The creeper swells, flashes white and explodes; the blast swallows both ravagers and every pillager",
        subject=P([2.2, 1.0, 4.6], 2.0, 0, w=5.2), shot="wide", fit=False,
        figs={
            "hiss": {"at": [2.0, 0.0, 4.3], "facing": -63.0, "look": "ravager-b"},
            "ravager-a": {"at": [4.6, 0.0, 3.2], "facing": -60.0, "tilt": [0, 80]},
            "ravager-b": {"at": [3.4, 0.0, 5.0], "facing": 63.0, "look": "hiss"},
            "pillager-a": {"at": [4.8, 0.0, 6.2], "facing": 124.0, "look": "hiss"},
            "pillager-b": {"at": [1.0, 0.0, 6.4], "facing": -154.5, "look": "hiss"},
            "pillager-c": {"at": [5.6, 0.0, 4.6], "facing": 95.0, "look": "hiss"},
            "hero": {"at": [-1.6, 0.0, 4.8], "facing": -63.0, "look": "hiss"},
        },
        acts={
            "hiss": [{"kind": "expr", "f": 0, "expr": "angry"},
                     {"kind": "bounce", "f": "@swelled", "n": 1, "hop": 0.10}],
            "ravager-a": [{"kind": "poof", "f": "@swallowed", "len": 6}],
            "ravager-b": [{"kind": "poof", "f": "@swallowed", "len": 6}],
            "pillager-a": [{"kind": "poof", "f": "@swallowed+3", "len": 6}],
            "pillager-b": [{"kind": "poof", "f": "@swallowed+5", "len": 6}],
            "pillager-c": [{"kind": "poof", "f": "@swallowed+2", "len": 6}],
            "hero": [{"kind": "fallBack", "f": "@exploded", "len": 20, "dist": 0.8},
                     {"kind": "hurt", "f": "@exploded"},
                     {"kind": "expr", "f": "@exploded", "expr": "shock"}],
        },
        raw={"light": RAID_L, "raidBar": {"label": "Raid"}, "raidSky": [[0, 0.85]],
             "booms": [{"f": "@exploded", "at": BOOM_AT, "mob": "hiss", "fuse": 55, "cells": CRATER,
                        "shake": [0.5, 14], "smoke": 34, "power": 8, "size": 1.15}],
             "bursts": [{"f": "@exploded", "at": BOOM_AT, "colors": ["#ffffff", "#8cff5a", "#ffd84d", "#c8c8c8"],
                         "n": 24, "speed": 2.6}]},
        azimuth=-16, azimuth_to=10, elevation=8, elevation_to=4, fov=62, fov_to=56, min_d=6.4, headroom=0.22,
        sub_shots=[
            SUB("medium", "hiss", 0, "@exploded", -10, 4, 5, 3, 52, 46, 3.6, 0.18),
            SUB("wide", P([2.2, 1.0, 4.6], 2.0, 0, w=5.2), "@exploded", "end", 0, 14, 8, 4, 62, 56, 6.4, 0.22),
        ])

    # 33 - the smoke clears; the raid is over
    f.shot("33", set_name=BL, scene=True,
        card="Smoke drifts off the fresh crater; the raid bar lifts away and the hero steps toward the rim",
        subject=P([2.5, 0.6, 4.5], 1.2, 0, w=4.0), shot="wide", fit=False,
        figs={
            "hero": {"keys": [K(0, [-1.6, 0.0, 4.8], -90), K("@over", [-0.6, 0.0, 5.6], -70)]},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": "@cleared", "len": 20}, {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={"light": BLAST_L,
             "booms": [{"f": -14, "at": BOOM_AT, "smoke": 26, "size": 1.1, "shake": False}],
             "raidBar": {"out": "@over"}},
        azimuth=-16, azimuth_to=4, elevation=8, elevation_to=4, fov=60, fov_to=54, min_d=5.4, headroom=0.22)

    # ================================================================ 34-42 AFTERMATH & ENDING
    # 34 - the village stares at the crater
    f.shot("34", set_name=BL, scene=True,
        card="Villagers gather around the crater and stare, faces lit by the smoking hole",
        subject=P([2.5, 1.1, 3.2], 2.4, 0, w=5.4), shot="wide", fit=False,
        figs={
            "mom": {"at": [-1.8, 0.0, 1.9], "facing": 0.0, "look": [2.5, 0.0, 4.5]},
            "dad": {"at": [-1.0, 0.0, 1.7], "facing": 0.0, "look": [2.5, 0.0, 4.5]},
            "baker": {"at": [5.2, 0.0, 2.4], "facing": 0.0, "look": [2.5, 0.0, 4.5]},
            "friend": {"at": [6.2, 0.0, 3.6], "facing": 0.0, "look": [2.5, 0.0, 4.5]},
            "warden-girl": {"at": [7.2, 0.0, 5.0], "facing": 0.0, "look": [2.5, 0.0, 4.5]},
            "neighbor-a": {"at": [4.6, 0.0, 7.8], "facing": face_to([4.6, 0, 7.8], [2.5, 0, 4.5]), "look": [2.5, 0.0, 4.5]},
            "town-kid": {"at": [-3.2, 0.0, 5.4], "facing": 0.0, "look": [2.5, 0.0, 4.5]},
            "hero": {"at": [0.6, 0.0, 7.4], "facing": face_to([0.6, 0, 7.4], [2.5, 0, 4.5]), "look": [2.5, 0.0, 4.5]},
        },
        acts={
            "mom": [{"kind": "headDrop", "f": 0, "len": 30}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "dad": [{"kind": "sigh", "f": 0, "len": 24}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "baker": [{"kind": "headGrab", "f": 0, "len": 26}, {"kind": "expr", "f": 0, "expr": "shock"}],
            "friend": [{"kind": "headDrop", "f": 0, "len": 26}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "warden-girl": [{"kind": "armsCrossed", "f": 0, "len": 999}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "neighbor-a": [{"kind": "twitch", "f": 0, "len": 30}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "town-kid": [{"kind": "headDrop", "f": 0, "len": 26}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "hero": [{"kind": "headDrop", "f": "@staring", "len": 20}, {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={"light": BLAST_L, "tags": ["ignore:hero", "ignore:neighbor-a"]},
        azimuth=0, azimuth_to=-14, elevation=10, elevation_to=6, fov=62, fov_to=56, min_d=6.4, headroom=0.22)

    # 35 - parents run over; the golem pushes itself up
    f.shot("35", set_name=BL, scene=True,
        card="Mom and Dad run to the hero; behind them the battered golem pushes itself up",
        subject=P([0.4, 1.2, 6.4], 2.0, 0, w=4.6), shot="medium", fit=False,
        figs={
            "mom": {"keys": [K(0, [-2.0, 0.0, 7.6], -126, gait="run"), K("@over", [-0.6, 0.0, 6.6], -126)]},
            "dad": {"keys": [K(0, [-3.0, 0.0, 7.9], -120, gait="run"), K("@over", [-1.4, 0.0, 6.9], -120)]},
            "golem": {"keys": [K(0, [4.8, 0.0, 6.6], 60, tilt=[-78, 0]), K("@up", [4.5, 0.0, 6.25], 60, tilt=[0, 0])]},
            "hero": {"at": [0.2, 0.0, 5.8], "facing": 45.0, "look": "mom"},
        },
        acts={
            "mom": [{"kind": "reach", "f": "@over", "len": 20, "target": [0.2, 1.0, 5.8]}],
            "dad": [{"kind": "nod", "f": "@over", "len": 16}, {"kind": "expr", "f": 0, "expr": "worried"}],
            "golem": [{"kind": "headDrop", "f": 0, "len": 20}, {"kind": "nod", "f": "@up+10", "len": 16}],
            "hero": [{"kind": "armsUp", "f": "@over", "len": 16}, {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={"light": BLAST_L, "tags": ["ignore:hero", "ignore:golem"]},
        azimuth=150, azimuth_to=160, elevation=6, elevation_to=4, fov=58, fov_to=52, min_d=5.6, headroom=0.20)

    # 36 - the Warden girl beside us
    f.shot("36", set_name=BL, scene=True,
        card="The Warden girl stands beside the hero; nobody laughs at the creeper now",
        subject="two:hero,warden-girl", shot="medium", fit=False,
        figs={
            "hero": {"at": [0.4, 0.0, 6.2], "facing": 0.0, "look": "warden-girl"},
            "warden-girl": {"at": [-1.6, 0.0, 6.4], "facing": 0.0, "look": "hero"},
            "mom": {"at": [1.1, 0.0, 6.9], "facing": face_to([1.1, 0, 6.9], [0.4, 0, 6.2]), "look": "hero"},
            "dad": {"at": [1.8, 0.0, 7.3], "facing": face_to([1.8, 0, 7.3], [0.4, 0, 6.2]), "look": "hero"},
        },
        acts={
            "warden-girl": [{"kind": "nod", "f": "@Nobody", "len": 18},
                            {"kind": "talk", "f": "@laughed", "len": 26},
                            {"kind": "expr", "f": 0, "expr": "sad"}],
            "hero": [{"kind": "headDrop", "f": 0, "len": 20},
                     {"kind": "nod", "f": "@Hiss", "len": 14},
                     {"kind": "expr", "f": 0, "expr": "sad"}],
            "mom": [{"kind": "nod", "f": "@Nobody", "len": 16}, {"kind": "expr", "f": 0, "expr": "sad"}],
            "dad": [{"kind": "headDrop", "f": 0, "len": 24}],
        },
        raw={"light": BLAST_L, "tags": ["lead:hero"]},
        azimuth=-12, azimuth_to=4, elevation=4, elevation_to=2, fov=50, fov_to=44, min_d=3.8, headroom=0.18)

    # 37 - the walk to the crater; the name tag in the ash
    f.shot("37", set_name=BL, scene=True,
        card="The hero walks to the crater's edge: something small lies in the ash - the creeper's name tag",
        subject=P([5.2, 0.6, 6.7], 1.4, 0, w=3.2), shot="medium", fit=False,
        figs={
            "hero": {"keys": [K(0, [0.4, 0.0, 6.2], -45), K("@crater", [1.6, 0.0, 7.3], -60),
                              K("@ash", [4.0, 0.0, 7.4], -80), K("@small", [5.2, 0.0, 6.9], -123, gait="walk"),
                              K("end", [5.3, 0.0, 6.7], -123)]},
        },
        acts={
            "hero": [{"kind": "kneel", "f": "@ash", "len": 30},
                     {"kind": "reach", "f": "@small", "len": 20, "target": [5.75, 0.1, 6.4]},
                     {"kind": "expr", "f": "@ash", "expr": "sad"}],
        },
        raw={"light": BLAST_L,
             "items": [{"item": "name_tag", "from": TAG_GROUND, "land": TAG_GROUND, "f": 0, "spin": 0.3}],
             "bursts": [{"f": "@ash", "at": [5.7, 0.2, 6.4], "colors": ["#8e8e8a", "#c8c8c4", "#6f6f6b"], "n": 10, "speed": 0.8}]},
        azimuth=-30, azimuth_to=8, elevation=10, elevation_to=4, fov=52, fov_to=46, min_d=3.4, headroom=0.18,
        sub_shots=[
            SUB("wide", P([2.6, 0.8, 6.9], 1.6, 0, w=4.6), 0, "@ash", -20, 4, 8, 5, 56, 50, 5.0, 0.20),
            SUB("closeup", P([5.5, 0.4, 6.6], 1.0, 0, w=2.2), "@ash", "end", -6, 6, 12, 6, 46, 40, 2.8, 0.15),
        ])

    # 38 - he picks it up and closes his fist
    f.shot("38", set_name=BL, scene=True,
        card="The hero picks the name tag out of the ash and closes his fist around it",
        subject=P([5.55, 0.5, 6.6], 1.2, 0, w=2.4), shot="closeup", fit=False,
        figs={
            "hero": {"at": [5.3, 0.0, 6.8], "facing": -123.0, "look": [5.75, 0.1, 6.4]},
        },
        acts={
            "hero": [{"kind": "kneel", "f": 0, "len": 999},
                     {"kind": "reach", "f": "@picked", "len": 14, "target": [5.75, 0.1, 6.4]},
                     {"kind": "fist", "f": "@fist", "len": 20},
                     {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        props=[held("name_tag", "hero", pid="name-tag-hero")],
        raw={"light": BLAST_L,
             "items": [{"item": "name_tag", "from": TAG_GROUND, "land": TAG_GROUND, "f": 0,
                        "pickup": {"f": "@picked", "by": "hero", "len": 6}}],
             "held": {"hero": [{"f": 0, "item": None}, {"f": "@picked+5", "item": "name-tag-hero"}]},
             "glints": [{"actor": "hero", "f": "@picked", "mode": "realise"}]},
        azimuth=-24, azimuth_to=2, elevation=12, elevation_to=6, fov=46, fov_to=40, min_d=2.6, headroom=0.15)

    # 39 - next morning: the tag goes on the Protector Stone
    f.shot("39", set_name=ME, scene=True,
        card="Dawn: the hero reaches up and hangs the name tag on the Protector Stone; his parents watch",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": [-4.3, 0.0, 3.3], "facing": 171.0, "look": STONE_TAG_ANCHOR},
            "mom": {"at": [-6.5, 0.0, 4.2], "facing": 12.0, "look": "hero"},
            "dad": {"at": [-6.1, 0.0, 4.9], "facing": face_to([-6.1, 0, 4.9], [-4.3, 0, 3.3]), "look": "hero"},
            "town-kid": {"at": [-2.2, 0.0, 4.4], "facing": face_to([-2.2, 0, 4.4], STONE_TAG_ANCHOR), "look": STONE_TAG_ANCHOR},
        },
        acts={
            "hero": [{"kind": "reach", "f": "@hung", "len": 20, "target": STONE_TAG_ANCHOR},
                     {"kind": "place", "f": "@hung", "len": 10},
                     {"kind": "expr", "f": "@Stone", "expr": "happy_tears"}],
            "mom": [{"kind": "nod", "f": "@Stone", "len": 16}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "dad": [{"kind": "expr", "f": 0, "expr": "happy"}],
            "town-kid": [{"kind": "lookUp", "f": "@Stone", "len": 16}],
        },
        props=[held("name_tag", "hero", pid="name-tag-hero")],
        raw={"light": DAWN_L,
             "held": {"hero": [{"f": 0, "item": "name-tag-hero"}, {"f": "@hung", "item": None}]},
             "blockProps": [tag_bp([bpk(0, STONE_TAG_ANCHOR, hidden=True), bpk("@hung", STONE_TAG_ANCHOR, hidden=False)],
                                   NAME_TAG_BOXES, shadow=False, tags=["name-tag"])],
             "glints": [{"actor": "hero", "f": "@hung", "mode": "joy"}],
             "tags": ["lead:hero"]},
        azimuth=-55, azimuth_to=-35, elevation=5, elevation_to=3, fov=50, fov_to=44, min_d=3.6, headroom=0.18)

    # 40 - kids ask about the tag
    f.shot("40", set_name=ME, scene=True,
        card="Kids gather at the stone asking about the name tag; the hero tells them about the creeper who feared everything",
        subject="group:hero,town-kid", shot="medium", fit=False,
        figs={
            "hero": {"at": [-4.3, 0.0, 3.4], "facing": 0.0, "look": "town-kid"},
            "town-kid": {"at": [-3.0, 0.0, 4.3], "facing": face_to([-3.0, 0, 4.3], STONE_TAG_ANCHOR), "look": STONE_TAG_ANCHOR},
            "warden-girl": {"at": [-2.0, 0.0, 4.8], "facing": 0.0, "look": "hero"},
        },
        acts={
            "town-kid": [{"kind": "talk", "f": "@ask", "len": 20}, {"kind": "nod", "f": "@tell", "len": 16}],
            "hero": [{"kind": "talk", "f": "@tell", "len": 40}, {"kind": "nod", "f": "@everything", "len": 16}],
            "warden-girl": [{"kind": "nod", "f": "@everything", "len": 16}, {"kind": "expr", "f": 0, "expr": "sad"}],
        },
        raw={"light": DAWN_L,
             "blockProps": [tag_bp([bpk(0, STONE_TAG_ANCHOR)], NAME_TAG_BOXES, shadow=False, tags=["name-tag"])],
             "tags": ["lead:hero"]},
        azimuth=-16, azimuth_to=4, elevation=5, elevation_to=3, fov=54, fov_to=48, min_d=4.2, headroom=0.20,
        sub_shots=[
            SUB("medium", "group:hero,town-kid", 0, "@tell", -16, 4, 5, 3, 54, 48, 4.2, 0.20),
            SUB("reaction_closeup", "hero", "@tell", "end", -4, 8, 3, 0, 46, 40, 3.0, 0.16),
        ])

    # 41 - how he ran toward the monster anyway
    f.shot("41", set_name=ME, scene=True,
        card="Close on the hero as he tells the kids how the frightened creeper ran at the monster anyway",
        subject="hero", shot="closeup", fit=False,
        figs={
            "hero": {"keys": [K(0, [-4.3, 0.0, 3.4], 0, look="cam"), K("@ran", [-4.55, 0.0, 3.95], 0, look="cam"),
                              K("end", [-4.6, 0.0, 4.05], 0, look="cam")]},
            "town-kid": {"at": [-3.0, 0.0, 4.3], "facing": 0.0, "look": "hero"},
            "warden-girl": {"at": [-2.0, 0.0, 4.8], "facing": 0.0, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 34}, {"kind": "armsUp", "f": "@toward", "len": 20}],
            "town-kid": [{"kind": "nod", "f": "@monster", "len": 16}, {"kind": "expr", "f": "@monster", "expr": "worried"}],
            "warden-girl": [{"kind": "nod", "f": "@anyway", "len": 16}],
        },
        raw={"light": DAWN_L,
             "blockProps": [tag_bp([bpk(0, STONE_TAG_ANCHOR)], NAME_TAG_BOXES, shadow=False, tags=["name-tag"])]},
        azimuth=-12, azimuth_to=4, elevation=4, elevation_to=2, fov=48, fov_to=42, min_d=3.2, headroom=0.16)

    # 42 - "Mine was Hiss."
    f.shot("42", set_name=ME, scene=True,
        card="The hero smiles at the camera by the Protector Stone; the town and its protectors behind him",
        subject="hero", shot="medium", fit=False,
        figs={
            "hero": {"at": [-4.3, 0.0, 3.4], "facing": 0.0, "look": "cam"},
            "town-kid": {"at": [-3.0, 0.0, 4.3], "facing": 0.0, "look": "hero"},
            "warden-girl": {"at": [-1.8, 0.0, 4.8], "facing": 0.0, "look": "hero"},
            "mom": {"at": [-6.4, 0.0, 4.4], "facing": face_to([-6.4, 0, 4.4], [-4.3, 0, 3.4]), "look": "hero"},
            "dad": {"at": [-5.9, 0.0, 5.0], "facing": face_to([-5.9, 0, 5.0], [-4.3, 0, 3.4]), "look": "hero"},
            "friend": {"at": [2.4, 0.0, 3.2], "facing": -10.0, "look": "hero"},
            "golem": {"at": [3.4, 0.0, 2.6], "facing": 0.0},
        },
        acts={
            "hero": [{"kind": "talk", "f": 0, "len": 40},
                     {"kind": "nod", "f": "@Hiss", "len": 16},
                     {"kind": "expr", "f": "@Hiss", "expr": "happy_tears"}],
            "town-kid": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "bounce", "f": "@Hiss", "n": 1, "hop": 0.08}],
            "warden-girl": [{"kind": "nod", "f": "@Hiss", "len": 16}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "mom": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": "@protector", "len": 16}],
            "dad": [{"kind": "expr", "f": 0, "expr": "happy"}],
            "friend": [{"kind": "wave", "f": "@Hiss", "len": 16}],
            "golem": [{"kind": "nod", "f": "@Hiss", "len": 16}],
        },
        raw={"light": DAWN_L,
             "blockProps": [tag_bp([bpk(0, STONE_TAG_ANCHOR)], NAME_TAG_BOXES, shadow=False, tags=["name-tag"])],
             "fadeBlack": [[0, 0], ["end-18", 0], ["end", 0.75]],
             "tags": ["lead:hero"]},
        azimuth=-10, azimuth_to=6, elevation=5, elevation_to=3, fov=52, fov_to=46, min_d=4.0, headroom=0.20)

    f.write(proj_dir)
    for n in f._nudges:
        print("[nudge]", n)


def main() -> None:
    build(PROJ)
    ap = PROJ / "anim" / "autokey.json"
    spec = json.loads(ap.read_text(encoding="utf-8"))
    spec["maxCuts"] = 40
    ap.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")
    pj = PROJ / "anim" / "project.json"
    cfg = json.loads(pj.read_text(encoding="utf-8"))
    cfg.setdefault("direction", {})["maxCuts"] = 40
    pj.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
