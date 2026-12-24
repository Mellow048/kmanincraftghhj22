#!/usr/bin/env python3
"""Shot choreography for `in-this-town-skeleton-and-chained-dog` (full remaster, 40 shots).

Manual locked/tracking cameras (`fit=False` + raw.cam), front 3/4 subject staging,
clean acts on narration word anchors, explicit compose targets for every shot.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from prefabs import build_cast, walk_path  # noqa: E402

S = json.loads((PROJ / "sets" / "spots.json").read_text(encoding="utf-8"))
CM = S["cave_mouth"]
VP = S["party"]
CR = S["cave_room"]
CH = S["cave_home"]
DS = S["dawn"]

NIGHT_SKY = {"moon": [0.28, 0.52, -0.78], "stars": 420}
MOON_SKY = {"moon": [-0.08, 0.46, -0.88], "stars": 420}
BRIGHT = ["#ffd84d", "#ffffff", "#fef3c7"]
PARTY = ["#ff5577", "#ffd84d", "#55ddff", "#77ff66", "#ff77ff"]
DUST = ["#cbd5e1", "#e2e8f0", "#94a3b8"]
WARM = ["#ff8fa3", "#ffd84d", "#ffffff"]
CONFETTI = ["#ff5577", "#ffd84d", "#55ddff", "#77ff66"]


def FACE(a, b):
    if isinstance(b, str):
        return 0.0
    return round(math.degrees(math.atan2(-(b[0] - a[0]), b[2] - a[2])), 1)


def key(f, at, facing, gait="idle", ease="linear", **kw):
    d = {"f": f, "at": [round(float(v), 3) for v in at], "facing": round(float(facing), 1), "gait": gait, "ease": ease}
    d.update(kw)
    return d


def cam_key(f, pos, look, fov, ease="linear", cut=False):
    k = {"f": f, "pos": [round(float(x), 3) for x in pos],
         "look": [round(float(x), 3) for x in look], "fov": float(fov), "ease": ease}
    if cut:
        k["cut"] = True
    return k


def see_fig(fid, a=0, b="end", **kw):
    d = {"id": fid, "f": [a, b]}
    d.update(kw)
    return d


def see_point(name, at, a=0, b="end"):
    return {"name": name, "at": [round(float(v), 3) for v in at], "f": [a, b]}


def burst(f, at, colors, n=14, speed=1.6, size=0.12):
    return {"f": f, "at": [round(float(v), 3) for v in at], "colors": list(colors), "n": n, "speed": speed, "size": size}


def mark(at, text, color="#ffd84d", scale=1.3, start=0):
    return {"at": [round(float(v), 3) for v in at], "text": text, "color": color, "scale": scale, "from": start}


def sub(shot, subject, start, end, az, el, fov, cut=False):
    d = {"shot": shot, "subject": subject, "start": start, "end": end,
         "azimuth": az, "elevation": el, "fov": fov}
    if cut:
        d["move"] = "cut"
    return d


def held_prop(pid, item, who):
    return {"id": pid, "item": item, "heldBy": who}


def real_chest(at, *, facing="south", open_k=0.0, pos=None, rot=None, scale=1.0):
    spec = {"at": list(at), "facing": facing, "open": open_k}
    if pos is not None:
        spec["pos"] = pos
    if rot is not None:
        spec["rot"] = rot
    if scale != 1.0:
        spec["scale"] = float(scale)
    return spec


def leash():
    return [{"from": [-4.6, 0.95, 1.02], "toActor": "dog", "yOffset": 0.45, "links": 24, "color": "#8e98aa"}]


def dog_bowl_prop(at):
    return {
        "path": [{"f": 0, "at": [round(float(v), 3) for v in at], "facing": 0.0}],
        "boxes": [
            {"size": [0.58, 0.09, 0.58], "color": "#7a542d", "off": [0, 0.0, 0]},
            {"size": [0.58, 0.15, 0.09], "color": "#966939", "off": [0, 0.09, 0.245]},
            {"size": [0.58, 0.15, 0.09], "color": "#966939", "off": [0, 0.09, -0.245]},
            {"size": [0.09, 0.15, 0.40], "color": "#966939", "off": [0.245, 0.09, 0]},
            {"size": [0.09, 0.15, 0.40], "color": "#966939", "off": [-0.245, 0.09, 0]},
            {"size": [0.40, 0.10, 0.40], "color": "#c9a574", "off": [0, 0.09, 0]},
        ],
        "shadow": True,
    }


def dance_acts(n_frames=84, off=0):
    return {
        "v1": [{"kind": "bounce", "f": off, "len": n_frames}, {"kind": "wave", "f": off + 2, "len": n_frames - 8}, {"kind": "pump", "f": off + 10, "len": 30}],
        "v2": [{"kind": "bounce", "f": off + 4, "len": n_frames}, {"kind": "armsUp", "f": off, "len": n_frames - 12}, {"kind": "shuffle", "f": off + 6, "len": 30}],
        "p1": [{"kind": "bounce", "f": off + 2, "len": n_frames}, {"kind": "wave", "f": off + 6, "len": n_frames - 10}, {"kind": "pump", "f": off + 14, "len": 28}],
        "p2": [{"kind": "bounce", "f": off, "len": n_frames}, {"kind": "armsUp", "f": off + 4, "len": n_frames - 14}, {"kind": "shuffle", "f": off + 8, "len": 30}],
    }


def build_autokey(proj_dir: Path) -> None:
    cast = build_cast({
        "hero": "skeleton",
        "dog": "stray_dog",
        "golem": "iron_golem",
        "v1": "villager_farmer",
        "v2": "villager_librarian",
        "p1": "kid_blue",
        "p2": "itt_girl",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=proj_dir.name)
    sb.cfg["maxCuts"] = 40

    # =========================================================================
    # ACT 1 - CAVE MOUTH, NIGHT SKY, GLOWING VILLAGE (01-03)
    # =========================================================================
    sb.add_shot(
        "01", fit=False, cut=True, set_name="cave-mouth-night", subject={"at": [-2.3, 1.1, -2.6], "targets": ["hero"]}, shot="three_quarter",
        sub_shots=[sub("wide", "hero", 0, "@until", 0, 8, 50), sub("medium", "hero", "@until", "end", -8, 6, 50, cut=True)],
        card="hook: skeleton walks out of the lit cave mouth toward camera, then cut at 'until' to front 3/4 look at glowing village",
        figs={
            "hero": {
                "keys": [
                    key(0, [-4.0, 0.0, -4.7], 0, "walk"),
                    key("@until", [-3.6, 0.0, -1.0], -18.0, "idle"),
                    key("end", [-3.6, 0.0, -1.0], -18.0, "idle"),
                ]
            }
        },
        acts={"hero": [
            {"kind": "doubleTake", "f": "@until+2", "len": 14},
            {"kind": "point", "f": "@until+4", "len": 26, "target": [2.5, 1.4, 0.5]},
            {"kind": "expr", "f": "@until+4", "expr": "excited"},
        ]},
        compose={"see": [see_fig("hero", 0, "end"), see_point("glowing-village-lantern", [-1.4, 2.2, -1.8], "@until", "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "cam": [
                cam_key(0, [-4.7, 1.35, 1.2], [-4.0, 1.1, -2.8], 46),
                cam_key("@until-1", [-4.5, 1.45, 2.9], [-3.9, 1.1, -1.15], 52),
                cam_key("@until", [-3.0, 1.55, 4.8], [-2.8, 1.15, -1.5], 58, cut=True),
                cam_key("end", [-3.02, 1.54, 4.74], [-2.8, 1.15, -1.5], 58),
            ],
        },
    )
    sb.add_shot(
        "02", fit=False, cut=True, set_name="cave-mouth-night", subject="hero", shot="low_angle",
        card="stars: skeleton steps into cool night air, gazes up and raises arms under moon and stars",
        figs={
            "hero": {
                "keys": [
                    key(0, [-4.0, 0.0, -1.55], 0, "walk"),
                    key(16, [-4.0, 0.0, -0.75], 0, "idle"),
                    key("end", [-4.0, 0.0, -0.75], 0, "idle"),
                ]
            }
        },
        acts={"hero": [
            {"kind": "lookUp", "f": "@air", "len": 30},
            {"kind": "armsUp", "f": "@air+4", "len": 22},
            {"kind": "expr", "f": "@air+2", "expr": "happy"},
        ]},
        compose={"see": [see_fig("hero", 0, "end")]},
        raw={
            "sky": MOON_SKY,
            "tags": ["lead:hero"],
            "cam": [
                cam_key(0, [-2.7, 0.8, 3.6], [-4.0, 1.5, -0.8], 56),
                cam_key("end", [-2.7, 0.8, 3.6], [-4.0, 1.5, -0.8], 56),
            ],
        },
    )
    sb.add_shot(
        "03", fit=False, cut=True, set_name="village-night", subject={"at": [6.6, 1.8, 0.0]}, shot="wide",
        card="reveal: warm lanterns, bunting and a lit party square with golem and villagers across the village at night",
        figs={
            "v1": {"at": [5.6, 0.0, 3.0], "facing": -16},
            "v2": {"at": [7.9, 0.0, 3.0], "facing": 16},
            "golem": {"at": [6.6, 0.0, 1.25], "facing": 6.0},
        },
        acts={
            "golem": [{"kind": "nod", "f": 6, "n": 2}, {"kind": "wave", "f": 14, "len": 28}],
            "v1": [{"kind": "bounce", "f": 0, "len": 54}, {"kind": "wave", "f": 6, "len": 28}],
            "v2": [{"kind": "bounce", "f": 4, "len": 50}, {"kind": "wave", "f": 12, "len": 24}],
        },
        compose={"see": [see_point("village-glowing-lanterns", [6.5, 3.15, -3.6], 0, "end"),
                         see_fig("golem", 0, "end"), see_fig("v1", 0, "end"), see_fig("v2", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["wide"],
            "worldMarks": [mark([8.2, 3.1, 2.4], "♪", "#ffd84d", 1.0, 8)],
            "cam": [
                cam_key(0, [6.8, 2.45, 11.6], [7.1, 1.72, -1.4], 52),
                cam_key("end", [6.8, 2.45, 11.45], [7.1, 1.72, -1.4], 52),
            ],
        },
    )

    # =========================================================================
    # ACT 2 - CREEPING CLOSER, THE PARTY, AND THE DOG (04-15)
    # =========================================================================
    sb.add_shot(
        "04", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="stealth: skeleton creeps close and ducks low behind the big oak",
        figs={
            "hero": {
                "keys": [
                    key(0, [-6.35, 0.0, 0.8], -55.0, "walk"),
                    key("@ducked", [-5.75, 0.0, 1.1], -55.0, "idle"),
                    key("end", [-5.75, 0.0, 1.1], -55.0, "idle"),
                ]
            }
        },
        acts={"hero": [
            {"kind": "crouchRun", "f": 0, "len": 40, "crouch": 0.9},
            {"kind": "duck", "f": "@ducked", "len": 999},
            {"kind": "expr", "f": 0, "expr": "worried"},
        ]},
        compose={"see": [see_fig("hero", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "cam": [
                cam_key(0, [-7.6, 1.45, 5.6], [-5.55, 0.85, 1.15], 52),
                cam_key("end", [-7.6, 1.45, 5.6], [-5.55, 0.85, 1.15], 52),
            ],
        },
    )
    sb.add_shot(
        "05", fit=False, cut=True, set_name="village-night", subject="golem", shot="wide",
        card="party: villagers, players and an iron golem dance all night under bunting and lanterns",
        figs={
            "v1": {"at": [5.25, 0.0, 2.6], "facing": -20},
            "v2": {"at": [7.75, 0.0, 2.6], "facing": 20},
            "p1": {"at": [5.95, 0.0, 3.9], "facing": -15},
            "p2": {"at": [7.0, 0.0, 3.9], "facing": 15},
            "golem": {"at": [6.45, 0.0, 1.2], "facing": 0},
        },
        acts={
            **dance_acts(84),
            "golem": [{"kind": "bounce", "f": 0, "len": 60}, {"kind": "nod", "f": 8, "n": 3}, {"kind": "wave", "f": 12, "len": 40}],
        },
        compose={"see": [see_fig("golem"), see_fig("v1"), see_fig("v2"), see_fig("p1"), see_fig("p2")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:golem"],
            "bursts": [burst(4, [6.5, 3.0, 2.6], PARTY, 18, 1.8), burst(26, [6.3, 2.8, 2.9], PARTY, 14, 1.6), burst(50, [6.6, 2.9, 2.5], PARTY, 14, 1.6)],
            "worldMarks": [mark([5.0, 3.1, 1.9], "♪", "#ffd84d", 1.0, 2), mark([8.0, 3.2, 2.2], "♫", "#55ddff", 1.0, 12)],
            "cam": [
                cam_key(0, [6.45, 2.0, 8.0], [6.45, 1.3, 2.8], 56),
                cam_key("end", [6.45, 1.97, 7.85], [6.45, 1.3, 2.8], 56),
            ],
        },
    )
    sb.add_shot(
        "06", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="bam: the chained dog launches through the air straight at the ducked skeleton",
        figs={
            "hero": {"at": [-5.65, 0.0, 1.45], "facing": -9.0},
            "dog": {
                "keys": [
                    key(0, [-3.95, 0.0, 2.6], 118.2, "run"),
                    key(4, [-4.4, 0.55, 2.05], 118.2, "run"),
                    key("@bam", [-4.95, 0.95, 1.65], 118.2, "run"),
                    key(11, [-5.15, 0.7, 1.52], 118.2, "run"),
                    key(16, [-4.98, 0.0, 1.48], 118.2, "idle"),
                    key("end", [-4.95, 0.0, 1.48], 118.2, "idle"),
                ]
            },
        },
        acts={
            "hero": [
                {"kind": "duck", "f": -10, "len": 999},
                {"kind": "panicJump", "f": "@bam", "len": 14},
                {"kind": "expr", "f": "@bam", "expr": "shock"},
            ],
            "dog": [{"kind": "bounce", "f": "@bam+8", "len": 12}, {"kind": "expr", "f": 0, "expr": "angry"}],
        },
        compose={"see": [see_fig("hero", 0, "end"), see_fig("dog", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero", "airborne:dog@0-22"],
            "shake": [{"f": "@bam", "amp": 0.16, "len": 8}],
            "bursts": [burst("@bam", [-4.65, 1.25, 1.85], BRIGHT, 14, 2.0)],
            "worldMarks": [mark([-5.65, 2.2, 1.45], "!", "#ffd84d", 1.4, 7)],
            "cam": [
                cam_key(0, [-4.6, 1.55, 7.2], [-4.6, 0.9, 2.0], 56),
                cam_key("end", [-4.6, 1.55, 7.2], [-4.6, 0.9, 2.0], 56),
            ],
        },
    )
    sb.add_shot(
        "07", fit=False, cut=True, set_name="village-night", subject="two:hero,dog", shot="two_shot",
        card="pinned: dog knocks the skeleton flat beside the oak, bouncing over him",
        figs={
            "hero": {"at": [-5.5, 0.0, 1.5], "facing": -9.2},
            "dog": {
                "keys": [
                    key(0, [-4.95, 0.0, 1.62], 106.4, "idle"),
                    key("@pinned-3", [-4.72, 0.0, 1.74], 106.4, "idle"),
                    key("@pinned", [-4.6, 0.0, 1.78], 106.4, "idle"),
                    key("end", [-4.55, 0.0, 1.8], 106.4, "idle"),
                ]
            },
        },
        acts={
            "hero": [
                {"kind": "fallBack", "f": 0, "len": 16, "dist": 0.35},
                {"kind": "expr", "f": 0, "expr": "shock"},
                {"kind": "expr", "f": "@pinned+4", "expr": "worried"},
            ],
            "dog": [{"kind": "bounce", "f": "@pinned", "len": 14}, {"kind": "nod", "f": "@down", "n": 2}],
        },
        compose={"see": [see_fig("hero"), see_fig("dog")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero"],
            "shake": [{"f": 0, "amp": 0.14, "len": 6}],
            "bursts": [burst("@pinned", [-5.1, 0.25, 1.65], DUST, 12, 1.7)],
            "cam": [
                cam_key(0, [-4.9, 1.3, 5.5], [-5.0, 0.78, 1.65], 48),
                cam_key("end", [-4.9, 1.3, 5.5], [-5.0, 0.78, 1.65], 48),
            ],
        },
    )
    sb.add_shot(
        "08", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="fear: sitting pinned, the scared skeleton reaches desperately for his bow on the grass",
        figs={
            "hero": {"at": [-5.85, 0.0, 1.55], "facing": -9.0, "look": [-4.7, 0.75, 1.82]},
            "dog": {"at": [-4.75, 0.0, 1.78], "facing": 100.7, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "sit", "f": -10, "len": 999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@dogs-4", "expr": "shock"},
                {"kind": "reach", "f": "@reached-6", "len": 24, "target": [-5.02, 0.3, 2.02]},
            ],
            "dog": [{"kind": "bounce", "f": "@dogs", "len": 10}, {"kind": "expr", "f": 0, "expr": "angry"}],
        },
        compose={"see": [see_fig("hero"), see_fig("dog"), see_point("bow-on-grass", [-5.02, 0.2, 2.02], 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero"],
            "items": [{"item": "bow", "from": [-5.02, 0.1, 2.02], "land": [-5.02, 0.1, 2.02], "f": 0}],
            "cam": [
                cam_key(0, [-5.35, 1.35, 6.2], [-5.35, 0.72, 1.85], 52),
                cam_key("end", [-5.35, 1.35, 6.2], [-5.35, 0.72, 1.85], 52),
            ],
        },
    )
    sb.add_shot(
        "09", fit=False, cut=True, set_name="village-night", subject="hero", shot="closeup",
        sub_shots=[sub("tp_wide", "hero", 0, "@sniffing", 6, 8, 52), sub("tp_close", "hero", "@sniffing", "end", -4, 6, 46, cut=True)],
        card="freeze: skeleton freezes; cut at 'sniffing' to closer view as the dog gently sniffs his arm",
        figs={
            "hero": {"at": [-5.85, 0.0, 1.55], "facing": -9.0},
            "dog": {
                "keys": [
                    key(0, [-4.75, 0.0, 1.78], 100.7, "idle"),
                    key("@biting+14", [-5.05, 0.0, 1.72], 100.9, "walk"),
                    key("end", [-5.05, 0.0, 1.72], 100.9, "idle"),
                ]
            },
        },
        acts={
            "hero": [
                {"kind": "sit", "f": -10, "len": 999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "expr", "f": "@not+8", "expr": "neutral"},
            ],
            "dog": [
                {"kind": "sniff", "f": "@sniffing", "len": 18, "target": [-5.6, 1.05, 1.72]},
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
        },
        compose={"see": [see_fig("hero", 0, "end"), see_fig("dog", 0, "end"),
                         see_point("sniff-arm", [-5.62, 1.05, 1.76], "@sniffing", "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero"],
            "cam": [
                cam_key(0, [-5.0, 1.35, 6.0], [-5.15, 0.75, 1.85], 52),
                cam_key("@sniffing-1", [-5.0, 1.35, 6.0], [-5.15, 0.75, 1.85], 52),
                cam_key("@sniffing", [-5.25, 1.15, 5.5], [-5.25, 0.8, 1.68], 46, cut=True),
                cam_key("end", [-5.25, 1.15, 5.45], [-5.25, 0.8, 1.68], 46),
            ],
        },
    )
    sb.add_shot(
        "10", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="clue: skeleton notices the iron chain locking the dog to the oak trunk",
        figs={
            "hero": {"at": [-5.6, 0.0, 1.5], "facing": -9.0},
            "dog": {"at": [-3.7, 0.0, 2.5], "facing": 115.0, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "sit", "f": -10, "len": 999},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "doubleTake", "f": "@noticed", "len": 14},
                {"kind": "point", "f": "@iron", "len": 28, "target": [-4.3, 0.72, 1.74]},
                {"kind": "expr", "f": "@noticed", "expr": "shock"},
            ],
            "dog": [{"kind": "lookUp", "f": 0, "len": 999, "target": [-5.6, 1.15, 1.5]}],
        },
        compose={"see": [see_fig("hero"), see_fig("dog"), see_point("iron-chain", [-4.3, 0.68, 1.74], 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero"],
            "cam": [
                cam_key(0, [-4.4, 1.55, 6.5], [-4.55, 0.9, 1.55], 54),
                cam_key("end", [-4.4, 1.55, 6.5], [-4.55, 0.9, 1.55], 54),
            ],
        },
    )
    sb.add_shot(
        "11", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="gift: skeleton slowly gets up, pulls a bone from his arm and tosses it to the dog",
        figs={
            "hero": {"at": [-5.6, 0.0, 1.5], "facing": -9.0},
            "dog": {"at": [-3.95, 0.0, 2.5], "facing": 115.7, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "sit", "f": -10, "len": 10, "eout": 20},
                {"kind": "reach", "f": "@pulled-10", "len": 12, "target": [-5.3, 1.0, 1.75]},
                {"kind": "reach", "f": "@tossed-10", "len": 18, "target": [-3.95, 0.55, 2.5]},
                {"kind": "expr", "f": "@pulled", "expr": "happy"},
            ],
            "dog": [{"kind": "bounce", "f": "@tossed-2", "len": 22}, {"kind": "expr", "f": "@tossed", "expr": "happy"}],
        },
        props=[held_prop("arm-bone", "bone", "hero")],
        compose={"see": [see_fig("hero"), see_fig("dog")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero"],
            "held": {"hero": [{"f": 0, "item": None}, {"f": "@pulled", "item": "arm-bone"}, {"f": "@tossed", "item": None}]},
            "items": [{"item": "bone", "from": [-4.5, 1.05, 2.2], "land": [-4.0, 0.12, 2.55], "f": "@tossed", "toss": 1}],
            "bursts": [burst("@tossed", [-4.1, 0.6, 2.4], BRIGHT, 8, 1.5)],
            "cam": [
                cam_key(0, [-4.7, 1.45, 6.4], [-4.72, 0.85, 1.85], 56),
                cam_key("end", [-4.7, 1.45, 6.4], [-4.72, 0.85, 1.85], 56),
            ],
        },
    )
    # [12] dog hops a full circle around the bone
    _cx, _cz, _r = -4.0, 2.55, 0.48
    _n, _ramp = 14, 4
    _pts = []
    for _i in range(_n + 1):
        _a = math.radians(120.0 - 360.0 * (_i / _n))
        _rr = 0.12 if _i == 0 else 0.12 + (_r - 0.12) * min(1.0, _i / _ramp)
        _pts.append((round(_cx + _rr * math.cos(_a), 3), round(_cz + _rr * math.sin(_a), 3)))
    _yaw = []
    for _i in range(_n):
        _dx, _dz = _pts[_i + 1][0] - _pts[_i][0], _pts[_i + 1][1] - _pts[_i][1]
        _yaw.append(math.degrees(math.atan2(-_dx, _dz)))
    for _i in range(1, len(_yaw)):
        while _yaw[_i] - _yaw[_i - 1] > 180.0:
            _yaw[_i] -= 360.0
        while _yaw[_i] - _yaw[_i - 1] < -180.0:
            _yaw[_i] += 360.0
    _dog_keys = []
    for _i in range(_n + 1):
        _fy = _yaw[0] if _i == 0 else _yaw[_i - 1]
        _dog_keys.append(key(_i * 4, [_pts[_i][0], 0.28 if _i % 2 else 0.0, _pts[_i][1]], _fy, "run"))
    _dog_keys.append(key("end", [_pts[-1][0], 0.0, _pts[-1][1]], _dog_keys[-1]["facing"], "idle"))
    sb.add_shot(
        "12", fit=False, cut=True, set_name="village-night", subject="dog", shot="closeup",
        card="joy: dog chews the bone happily and hops in a full circle around it",
        figs={"dog": {"keys": _dog_keys}},
        acts={"dog": [{"kind": "expr", "f": 0, "expr": "happy"}]},
        compose={"see": [see_fig("dog", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:dog", "airborne:dog@0-60"],
            "items": [{"item": "bone", "from": [_cx, 0.12, _cz], "land": [_cx, 0.12, _cz], "f": 0}],
            "bursts": [burst(8, [-4.0, 0.95, 2.6], WARM, 10, 1.5), burst(26, [-4.0, 1.0, 2.5], WARM, 10, 1.5), burst(44, [-4.0, 0.95, 2.6], WARM, 10, 1.5)],
            "cam": [
                cam_key(0, [-4.0, 1.5, 7.2], [-4.0, 0.7, 2.55], 54),
                cam_key("end", [-4.0, 1.5, 7.12], [-4.0, 0.7, 2.55], 54),
            ],
        },
    )
    sb.add_shot(
        "13", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="warmth: watching the happy dog, the skeleton feels happy too and pats his chest",
        figs={
            "hero": {"at": [-5.6, 0.0, 1.5], "facing": -9.0, "look": [-4.1, 0.95, 2.4]},
            "dog": {"at": [-3.95, 0.0, 2.5], "facing": 10.9, "look": "hero"},
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "neutral"},
                {"kind": "patChest", "f": "@felt-6", "len": 22},
                {"kind": "expr", "f": "@felt", "expr": "happy"},
                {"kind": "nod", "f": "@time", "n": 2},
            ],
            "dog": [{"kind": "bounce", "f": 0, "len": 22}, {"kind": "nod", "f": 6, "n": 2}, {"kind": "expr", "f": 0, "expr": "happy"}],
        },
        compose={"see": [see_fig("hero"), see_fig("dog")]},
        props=[held_prop("bone", "bone", "dog")],
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero"],
            "held": {"dog": [{"f": 0, "item": "bone"}]},
            "bursts": [burst("@happy", [-5.5, 2.0, 1.75], WARM, 12, 1.4), burst("@happy+6", [-3.95, 1.05, 2.5], WARM, 8, 1.3)],
            "cam": [
                cam_key(0, [-4.25, 1.55, 7.5], [-4.62, 1.0, 1.8], 54),
                cam_key("end", [-4.25, 1.55, 7.4], [-4.62, 1.0, 1.8], 54),
            ],
        },
    )
    sb.add_shot(
        "14", fit=False, cut=True, set_name="village-night", subject="hero", shot="face_closeup",
        card="spark: an idea hits - the skeleton's face lights up with a glint and a !",
        figs={"hero": {"at": [-5.45, 0.0, 1.65], "facing": -9.4}},
        acts={"hero": [
            {"kind": "expr", "f": 0, "expr": "neutral"},
            {"kind": "idea", "f": "@idea", "len": 20},
            {"kind": "expr", "f": "@idea", "expr": "excited"},
        ]},
        compose={"see": [see_fig("hero", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "glints": [{"actor": "hero", "f": "@idea-3"}],
            "worldMarks": [mark([-5.45, 2.38, 1.65], "!", "#ffd84d", 1.5, 10)],
            "bursts": [burst("@hit", [-5.45, 2.15, 1.65], BRIGHT, 12, 1.6)],
            "cam": [
                cam_key(0, [-5.1, 1.62, 5.7], [-5.3, 1.4, 1.65], 44),
                cam_key("end", [-5.1, 1.62, 5.65], [-5.3, 1.4, 1.65], 44),
            ],
        },
    )
    sb.add_shot(
        "15", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="action: skeleton grabs his bow and hurries west back toward his cave",
        figs={
            "hero": {
                "keys": [
                    key(0, [-5.6, 0.0, 1.5], -9.0, "idle"),
                    key("@bow", [-5.6, 0.0, 1.5], 50.0, "idle"),
                    key("end", [-9.4, 0.0, 4.7], 50.0, "run"),
                ]
            }
        },
        acts={"hero": [
            {"kind": "reach", "f": "@grabbed-3", "len": 8, "target": [-5.15, 0.45, 1.95]},
            {"kind": "expr", "f": "@grabbed+2", "expr": "excited"},
        ]},
        actions=[{"do": "pickup", "who": "hero", "item": "bow", "f": 2, "from": [-5.15, 0.15, 1.95], "len": 6}],
        compose={"see": [see_fig("hero", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "cam": [
                cam_key(0, [-6.15, 1.65, 8.1], [-6.1, 1.0, 2.5], 54),
                cam_key("@bow", [-6.35, 1.65, 8.15], [-6.22, 1.0, 2.6], 54),
                cam_key(30, [-7.1, 1.65, 8.4], [-7.4, 0.95, 3.15], 54),
                cam_key(46, [-7.9, 1.65, 8.65], [-8.25, 0.92, 3.55], 54),
                cam_key("end", [-8.55, 1.65, 8.8], [-8.85, 0.9, 3.7], 54),
            ],
        },
    )

    # =========================================================================
    # ACT 3 — CAVE ROOM CHEST & CARRY (16-18)
    # =========================================================================
    sb.add_shot(
        "16", fit=False, cut=True, set_name="cave-room", subject="hero", shot="three_quarter",
        card="cave chest: skeleton reaches down and swings the real wooden chest lid wide open",
        figs={"hero": {"at": CR["hero_at"], "facing": -50.0, "look": CR["chest_at"]}},
        acts={"hero": [
            {"kind": "expr", "f": 0, "expr": "excited"},
            {"kind": "reach", "f": "@popped-8", "len": 16, "target": [-0.5, 0.72, 0.6]},
            {"kind": "expr", "f": "@open+2", "expr": "happy"},
            {"kind": "nod", "f": "@open+4", "n": 2},
        ]},
        compose={"see": [see_fig("hero", 0, "end"), see_point("open-wooden-chest", [-0.5, 0.58, 0.5], 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "chests": [real_chest([-1, 0, 0], facing="south", open_k=[[0, 0.0], ["@popped", 0.08], ["@open", 0.92]])],
            "bursts": [burst("@open", [-0.5, 0.95, 0.55], BRIGHT, 14, 1.7)],
            "cam": [
                cam_key(0, [0.9, 1.55, 4.8], [-0.9, 0.95, 0.1], 46),
                cam_key("end", [0.86, 1.5, 4.62], [-0.9, 0.93, 0.12], 46),
            ],
        },
    )
    sb.add_shot(
        "17", fit=False, cut=True, set_name="cave-room", subject={"at": [-0.5, 0.65, 0.5]}, shot="high_angle",
        card="payoff: open chest packed full of bright spare bones, seen from above the rim",
        figs={},
        compose={"see": [see_point("open-chest-bones", [-0.5, 0.7, 0.48], 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["empty_beat"],
            "chests": [real_chest([-1, 0, 0], facing="south", open_k=0.92)],
            "items": [
                {"item": "bone", "from": [-0.82, 0.72, 0.36], "land": [-0.82, 0.72, 0.36], "f": 0},
                {"item": "bone", "from": [-0.66, 0.66, 0.62], "land": [-0.66, 0.66, 0.62], "f": 0},
                {"item": "bone", "from": [-0.4, 0.74, 0.42], "land": [-0.4, 0.74, 0.42], "f": 0},
                {"item": "bone", "from": [-0.24, 0.68, 0.6], "land": [-0.24, 0.68, 0.6], "f": 0},
                {"item": "bone", "from": [-0.55, 0.78, 0.34], "land": [-0.55, 0.78, 0.34], "f": 0},
                {"item": "bone", "from": [-0.32, 0.76, 0.32], "land": [-0.32, 0.76, 0.32], "f": 0},
            ],
            "glints": [{"actor": "hero", "f": 0}],
            "bursts": [burst(6, [-0.5, 0.95, 0.5], BRIGHT, 10, 1.4)],
            "cam": [
                cam_key(0, [0.5, 2.2, 3.0], [-0.5, 0.55, 0.5], 40),
                cam_key("end", [0.5, 2.17, 2.9], [-0.5, 0.55, 0.5], 40),
            ],
        },
    )
    sb.add_shot(
        "18", fit=False, cut=True, set_name="cave-room", subject="hero", shot="medium",
        card="carry: skeleton hugs the heavy chest to his chest and hauls it straight back toward the village",
        figs={
            "hero": {
                "keys": [
                    key(0, [-2.8, 0.0, -0.8], -35.9, "walk"),
                    key("end", [-0.7, 0.0, 2.1], -35.9, "walk"),
                ]
            }
        },
        acts={"hero": [
            {"kind": "lift", "f": 0, "len": 999},
            {"kind": "expr", "f": "@lifted", "expr": "excited"},
            {"kind": "nod", "f": "@carried", "n": 1},
        ]},
        compose={"see": [see_fig("hero", 0, "end"), see_point("carried-chest", [-1.29, 1.0, 1.28], 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "chests": [
                real_chest(
                    [-2, 0, -1], facing="south", open_k=0.0, scale=0.64,
                    pos=[[0, [-2.34, 0.78, -0.17]], ["end", [-0.24, 0.78, 2.73]]],
                    rot=[[0, [0, 35.9, 0]], ["end", [0, 35.9, 0]]],
                )
            ],
            "cam": [
                cam_key(0, [1.0, 1.5, 6.4], [-1.2, 0.95, 0.6], 44),
                cam_key("end", [0.96, 1.48, 6.2], [-1.1, 0.93, 0.72], 44),
            ],
        },
    )

    # =========================================================================
    # ACT 4 — GOLEM WATCHES, PATROLS, HERO TRIPS (19-28)
    # =========================================================================
    sb.add_shot(
        "19", fit=False, cut=True, set_name="village-night", subject="golem", shot="medium",
        card="ominous: someone big was watching - iron golem stands arms crossed in front of the party, double-takes west",
        figs={
            "golem": {"at": [6.8, 0.0, 2.4], "facing": 10.0, "look": [-2.8, 0.9, 2.6]},
            "v1": {"at": [5.25, 0.0, 1.0], "facing": 10}, "v2": {"at": [8.1, 0.0, 1.0], "facing": -10},
            "p1": {"at": [6.1, 0.0, 0.4], "facing": 0}, "p2": {"at": [7.3, 0.0, 0.4], "facing": 0},
        },
        acts={
            "golem": [
                {"kind": "armsCrossed", "f": 0, "len": 52},
                {"kind": "doubleTake", "f": "@big", "len": 20},
                {"kind": "nod", "f": "@golem", "n": 1},
                {"kind": "expr", "f": "@someone", "expr": "neutral"},
            ],
            **dance_acts(88),
        },
        compose={"see": [see_fig("golem", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:golem"],
            "bursts": [burst(8, [6.2, 2.9, 1.8], PARTY, 14, 1.6), burst(36, [7.6, 2.6, 1.6], PARTY, 12, 1.5)],
            "worldMarks": [mark([8.5, 3.2, 1.8], "♪", "#ffd84d", 1.0, 6)],
            "cam": [
                cam_key(0, [5.2, 1.65, 8.6], [6.6, 1.25, 2.4], 52),
                cam_key("end", [5.25, 1.64, 8.42], [6.6, 1.27, 2.4], 52),
            ],
        },
    )
    sb.add_shot(
        "20", fit=False, cut=True, set_name="village-night", subject="two:dog,golem", shot="two_shot",
        card="stare: golem looms beside the chained dog still happily chewing its bone",
        figs={
            "dog": {"at": [-3.45, 0.0, 2.7], "facing": 0.0},
            "golem": {"at": [-1.9, 0.0, 2.0], "facing": 40.2, "look": "dog"},
        },
        acts={
            "dog": [
                {"kind": "lookUp", "f": "@stared", "len": 22},
                {"kind": "bounce", "f": "@chewing", "len": 18},
                {"kind": "nod", "f": "@bone", "n": 2},
                {"kind": "expr", "f": 0, "expr": "happy"},
            ],
            "golem": [
                {"kind": "armsCrossed", "f": 0, "len": 999},
                {"kind": "doubleTake", "f": "@stared", "len": 16},
                {"kind": "expr", "f": "@bone", "expr": "neutral"},
            ],
        },
        props=[held_prop("bone", "bone", "dog")],
        compose={"see": [see_fig("dog", 0, "end"), see_fig("golem", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:dog"],
            "held": {"dog": [{"f": 0, "item": "bone"}]},
            "bursts": [burst("@chewing", [-3.4, 0.75, 2.55], WARM, 10, 1.4)],
            "cam": [
                cam_key(0, [-2.1, 1.65, 7.8], [-2.65, 1.0, 2.05], 55),
                cam_key("end", [-2.08, 1.64, 7.68], [-2.64, 1.01, 2.05], 55),
            ],
        },
    )
    sb.add_shot(
        "21", fit=False, cut=True, set_name="village-night", subject="golem", shot="wide",
        card="patrol: crowd keeps dancing in the background while the golem unfolds its arms and stomps west across the plaza",
        figs={
            "golem": {
                "keys": [
                    key(0, [7.25, 0.0, 6.4], 20.0, "idle"),
                    key("@started", [7.25, 0.0, 6.4], 90.0, "walk"),
                    key("end", [5.35, 0.0, 6.4], 90.0, "walk"),
                ]
            },
            "v1": {"at": [5.25, 0.0, 2.6], "facing": -20}, "v2": {"at": [7.75, 0.0, 2.6], "facing": 20},
            "p1": {"at": [5.95, 0.0, 3.9], "facing": -15}, "p2": {"at": [7.0, 0.0, 3.9], "facing": 15},
        },
        acts={
            "golem": [
                {"kind": "armsCrossed", "f": 0, "len": 44},
                {"kind": "expr", "f": "@started", "expr": "neutral"},
            ],
            **dance_acts(74),
        },
        compose={"see": [see_fig("golem", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:golem"],
            "shake": [{"f": "@started", "amp": 0.09, "len": 5}, {"f": "@started+13", "amp": 0.09, "len": 5}, {"f": "@started+26", "amp": 0.07, "len": 5}],
            "bursts": [burst(4, [6.5, 2.9, 2.9], PARTY, 16, 1.7), burst(40, [6.2, 2.8, 2.8], PARTY, 12, 1.5)],
            "worldMarks": [mark([5.0, 3.1, 2.0], "♪", "#ffd84d", 1.0, 2), mark([8.0, 3.1, 2.2], "♫", "#55ddff", 1.0, 14)],
            "cam": [
                cam_key(0, [6.4, 2.1, 12.6], [6.4, 1.15, 2.8], 56),
                cam_key("end", [6.4, 2.1, 12.6], [6.15, 1.15, 2.8], 56),
            ],
        },
    )
    sb.add_shot(
        "22", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="trip: hero trips on the path, hugs the chest, then drops it - the real chest tumbles open and bones spill out",
        figs={
            "hero": {
                "keys": [
                    key(0, [-6.9, 0.0, 3.4], -41.0, "walk"),
                    key("@tripped", [-5.9, 0.0, 4.55], -41.0, "idle"),
                    key("end", [-5.9, 0.0, 4.55], -41.0, "idle"),
                ]
            }
        },
        acts={"hero": [
            {"kind": "lift", "f": 0, "len": 34},
            {"kind": "trip", "f": "@tripped", "len": 30},
            {"kind": "expr", "f": "@tripped", "expr": "shock"},
            {"kind": "expr", "f": "@tripped+14", "expr": "worried"},
        ]},
        compose={
            "see": [
                see_fig("hero", 0, "end"),
                see_point("chest-spill", [-4.65, 0.55, 5.55], "@tripped", "end"),
            ]
        },
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "shake": [{"f": "@tripped", "amp": 0.16, "len": 7}, {"f": "@tripped+12", "amp": 0.12, "len": 6}],
            "bursts": [
                burst("@tripped+2", [-5.7, 0.35, 4.75], DUST, 14, 1.8),
                burst("@tripped+12", [-4.65, 0.6, 5.55], BRIGHT, 12, 1.7),
            ],
            "worldMarks": [mark([-5.9, 2.35, 4.55], "!", "#ffd84d", 1.5, "@tripped")],
            "chests": [
                real_chest(
                    [-2, 0, 4], facing="south", scale=0.68,
                    open_k=[[0, 0.0], ["@tripped", 0.15], ["@tripped+12", 0.9]],
                    pos=[
                        [0, [-6.39, 0.78, 3.99]],
                        ["@tripped", [-5.39, 0.78, 5.14]],
                        ["@tripped+10", [-4.85, 0.35, 5.55]],
                        ["@tripped+16", [-4.65, 0.0, 5.55]],
                        ["end", [-4.65, 0.0, 5.55]],
                    ],
                    rot=[
                        [0, [0, 0, 0]],
                        ["@tripped", [28, 0, -15]],
                        ["@tripped+10", [52, 0, -8]],
                        ["@tripped+16", [0, 0, 0]],
                        ["end", [0, 0, 0]],
                    ],
                )
            ],
            "items": [
                {"item": "bone", "from": [-4.95, 0.52, 5.5], "land": [-5.25, 0.12, 5.78], "f": "@tripped+12", "toss": 10},
                {"item": "bone", "from": [-4.75, 0.54, 5.42], "land": [-4.98, 0.12, 5.96], "f": "@tripped+12", "toss": 11},
                {"item": "bone", "from": [-4.55, 0.55, 5.5], "land": [-4.7, 0.12, 6.08], "f": "@tripped+12", "toss": 12},
                {"item": "bone", "from": [-4.35, 0.54, 5.46], "land": [-4.42, 0.12, 5.98], "f": "@tripped+12", "toss": 11},
                {"item": "bone", "from": [-4.7, 0.58, 5.6], "land": [-4.28, 0.12, 5.7], "f": "@tripped+12", "toss": 9},
                {"item": "bone", "from": [-4.5, 0.52, 5.65], "land": [-4.88, 0.12, 5.62], "f": "@tripped+13", "toss": 8},
            ],
            "cam": [
                cam_key(0, [-5.2, 1.75, 10.8], [-5.55, 0.9, 4.8], 54),
                cam_key("end", [-5.18, 1.72, 10.6], [-5.52, 0.9, 4.82], 54),
            ],
        },
    )
    sb.add_shot(
        "23", fit=False, cut=True, set_name="village-night", subject="golem", shot="three_quarter",
        card="snap: golem freezes mid-party, then whips around toward the sound with a ! over its head",
        figs={"golem": {
            "keys": [
                key(0, [5.8, 0.0, 4.6], 13.0, "idle"),
                key("@snapped-2", [5.8, 0.0, 4.6], 13.0, "idle"),
                key("@snapped+2", [5.8, 0.0, 4.6], 85.2, "idle"),
                key("end", [5.8, 0.0, 4.6], 85.2, "idle"),
            ]
        }},
        acts={"golem": [
            {"kind": "armsCrossed", "f": 0, "len": 13},
            {"kind": "expr", "f": "@snapped", "expr": "shock"},
            {"kind": "doubleTake", "f": "@snapped-3", "len": 16},
        ]},
        compose={"see": [see_fig("golem", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:golem"],
            "shake": [{"f": "@snapped", "amp": 0.13, "len": 5}],
            "bursts": [burst("@snapped", [5.8, 2.75, 4.5], BRIGHT, 12, 1.7)],
            "worldMarks": [mark([5.8, 3.15, 4.5], "!", "#ffd84d", 1.4, "@snapped")],
            "cam": [
                cam_key(0, [2.4, 1.55, 8.7], [5.7, 1.35, 4.55], 48),
                cam_key("end", [2.42, 1.55, 8.55], [5.7, 1.35, 4.55], 48),
            ],
        },
    )
    sb.add_shot(
        "24", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="hide: nowhere to run - skeleton scuttles west and ducks low behind the big oak trunk",
        figs={
            "hero": {
                "keys": [
                    key(0, [-4.8, 0.0, 1.9], 114.7, "run"),
                    key("@ducked", [-5.75, 0.0, 1.15], 114.7, "idle"),
                    key("end", [-5.75, 0.0, 1.15], 114.7, "idle"),
                ]
            }
        },
        acts={"hero": [
            {"kind": "crouchRun", "f": 0, "len": 40, "crouch": 0.9},
            {"kind": "duck", "f": "@ducked", "len": 34},
            {"kind": "expr", "f": 0, "expr": "worried"},
        ]},
        compose={"see": [see_fig("hero", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "bursts": [burst("@ducked", [-5.7, 0.35, 1.25], DUST, 10, 1.4)],
            "cam": [
                cam_key(0, [-7.4, 1.55, 5.7], [-5.0, 0.85, 1.2], 54),
                cam_key("end", [-7.4, 1.55, 5.62], [-5.0, 0.85, 1.2], 54),
            ],
        },
    )
    sb.add_shot(
        "25", fit=False, cut=True, set_name="village-night", subject="golem", shot="medium",
        sub_shots=[sub("medium", "golem", 0, "@stopped", 6, 6, 50),
                   sub("closeup", "golem", "@stopped", "end", 0, 2, 48, cut=True)],
        card="peek: heavy footsteps stop at the tree; hard cut to golem closeup as it leans and peeks behind the trunk",
        figs={
            "golem": {
                "keys": [
                    key(0, [-0.8, 0.0, 1.3], 95.4, "run"),
                    key("@stopped", [-2.9, 0.0, 1.1], 95.4, "idle"),
                    key("@peeked-16", [-2.9, 0.0, 1.1], 95.4, "idle"),
                    key("@peeked-13", [-2.9, 0.0, 1.1], 90.0, "idle"),
                    key("@peeked-2", [-3.22, 0.0, 1.05], 90.0, "walk"),
                    key("@peeked", [-3.3, 0.0, 1.05], 82.0, "idle"),
                    key("end", [-3.3, 0.0, 1.05], 82.0, "idle"),
                ]
            }
        },
        acts={"golem": [
            {"kind": "doubleTake", "f": "@peeked-4", "len": 18},
            {"kind": "expr", "f": 0, "expr": "neutral"},
        ]},
        compose={"see": [see_fig("golem", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:golem"],
            "shake": [{"f": 4, "amp": 0.07, "len": 4}, {"f": 13, "amp": 0.09, "len": 4}, {"f": "@stopped", "amp": 0.1, "len": 5}],
            "bursts": [burst("@stopped", [-2.9, 0.3, 1.2], DUST, 10, 1.5), burst("@peeked-2", [-3.22, 0.35, 1.1], DUST, 8, 1.3)],
            "cam": [
                cam_key(0, [1.6, 1.65, 7.2], [-0.6, 1.45, 1.4], 50),
                cam_key("@stopped-1", [-1.5, 1.6, 6.9], [-2.7, 1.45, 1.1], 50),
                cam_key("@stopped", [-8.5, 1.45, 4.6], [-3.75, 1.3, 1.05], 48, cut=True),
                cam_key("end", [-8.35, 1.45, 4.52], [-3.72, 1.3, 1.05], 48),
            ],
        },
    )
    sb.add_shot(
        "26", fit=False, cut=True, set_name="village-night", subject="golem", shot="closeup",
        card="beat: golem closeup shakes its head - 'Nothing.'",
        figs={"golem": {"at": [-3.3, 0.0, 1.05], "facing": 1.4}},
        acts={"golem": [
            {"kind": "headShake", "f": 1, "len": 14},
            {"kind": "expr", "f": 0, "expr": "neutral"},
        ]},
        compose={"see": [see_fig("golem", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:golem"],
            "cam": [
                cam_key(0, [-3.3, 1.55, 5.2], [-3.3, 1.55, 1.05], 46),
                cam_key("end", [-3.3, 1.55, 5.15], [-3.3, 1.55, 1.05], 46),
            ],
        },
    )
    sb.add_shot(
        "27", fit=False, cut=True, set_name="village-night", subject={"at": [-4.65, 0.55, 5.55]}, shot="high_angle",
        card="reveal: only a wooden chest overflowing with spare bones",
        figs={},
        compose={"see": [see_point("overflowing-chest", [-4.65, 0.6, 5.6], 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["empty_beat"],
            "chests": [real_chest([-5, 0, 5], facing="south", open_k=0.92, scale=0.85,
                                  pos=[[0, [-4.65, 0.0, 5.55]], ["end", [-4.65, 0.0, 5.55]]])],
            "items": [
                {"item": "bone", "from": [-4.9, 0.72, 5.42], "land": [-4.9, 0.72, 5.42], "f": 0},
                {"item": "bone", "from": [-4.74, 0.66, 5.66], "land": [-4.74, 0.66, 5.66], "f": 0},
                {"item": "bone", "from": [-4.55, 0.74, 5.36], "land": [-4.55, 0.74, 5.36], "f": 0},
                {"item": "bone", "from": [-4.42, 0.7, 5.62], "land": [-4.42, 0.7, 5.62], "f": 0},
                {"item": "bone", "from": [-4.64, 0.78, 5.46], "land": [-4.64, 0.78, 5.46], "f": 0},
                {"item": "bone", "from": [-4.36, 0.76, 5.42], "land": [-4.36, 0.76, 5.42], "f": 0},
                {"item": "bone", "from": [-4.95, 0.12, 5.98], "land": [-4.95, 0.12, 5.98], "f": 0},
                {"item": "bone", "from": [-4.62, 0.12, 6.12], "land": [-4.62, 0.12, 6.12], "f": 0},
                {"item": "bone", "from": [-4.34, 0.12, 5.96], "land": [-4.34, 0.12, 5.96], "f": 0},
                {"item": "bone", "from": [-4.78, 0.12, 5.78], "land": [-4.78, 0.12, 5.78], "f": 0},
            ],
            "bursts": [burst("@overflowing", [-4.65, 0.85, 5.6], BRIGHT, 14, 1.6)],
            "cam": [
                cam_key(0, [-4.3, 1.9, 8.2], [-4.65, 0.5, 5.55], 44),
                cam_key("end", [-4.34, 1.87, 8.05], [-4.65, 0.5, 5.55], 44),
            ],
        },
    )
    sb.add_shot(
        "28", fit=False, cut=True, set_name="village-night", subject="golem", shot="wide",
        card="shrug: golem shrugs it off and happily stomps back toward the dancing party",
        figs={
            "golem": {
                "keys": [
                    key(0, [-1.5, 0.0, 1.8], 10.0, "idle"),
                    key("@walked-12", [-1.5, 0.0, 1.8], -34.2, "walk"),
                    key("end", [0.4, 0.0, 4.6], -34.2, "walk"),
                ]
            },
            "v1": {"at": [1.3, 0.0, 2.2], "facing": -20}, "v2": {"at": [2.45, 0.0, 2.2], "facing": 20},
            "p1": {"at": [1.6, 0.0, 1.2], "facing": -15}, "p2": {"at": [2.5, 0.0, 1.2], "facing": 15},
        },
        acts={
            "golem": [
                {"kind": "shrug", "f": "@shrugged", "len": 18},
                {"kind": "bounce", "f": "@walked", "len": 28},
                {"kind": "expr", "f": "@happily", "expr": "happy"},
                {"kind": "wave", "f": "@back", "len": 22},
                {"kind": "nod", "f": "@party", "n": 1},
            ],
            **dance_acts(78),
        },
        compose={"see": [see_fig("golem", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:golem"],
            "bursts": [
                burst("@shrugged", [-1.5, 2.7, 1.9], PARTY, 12, 1.5),
                burst("@walked+10", [-0.5, 2.2, 3.0], PARTY, 14, 1.6),
                burst("@back", [0.6, 2.2, 4.9], PARTY, 14, 1.7),
                burst("@party", [1.8, 2.8, 2.4], PARTY, 16, 1.8),
            ],
            "worldMarks": [
                mark([1.0, 3.3, 2.2], "♪", "#ffd84d", 1.0, 8),
                mark([2.8, 3.0, 1.8], "♫", "#55ddff", 1.0, 22),
            ],
            "cam": [
                cam_key(0, [0.6, 1.75, 11.8], [0.6, 1.15, 3.9], 58),
                cam_key("end", [0.6, 1.75, 11.7], [0.62, 1.15, 3.92], 58),
            ],
        },
    )

    # =========================================================================
    # ACT 5 — TREE CANOPY, HOP DOWN, BONE POUR, CHAIN, CROWD (29-35)
    # =========================================================================
    sb.add_shot(
        "29", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        card="clever: skeleton stands high above the party on the oak canopy, wipes his brow and waves down",
        figs={"hero": {"at": [-4.5, 5.0, 0.5], "facing": 0.0}},
        acts={"hero": [
            {"kind": "wipeBrow", "f": 4, "len": 16},
            {"kind": "wave", "f": "@skeleton", "len": 24},
            {"kind": "expr", "f": "@skeleton", "expr": "happy"},
            {"kind": "nod", "f": "@climbed", "n": 2},
        ]},
        compose={"see": [see_fig("hero", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "bursts": [burst("@skeleton", [-4.5, 6.2, 0.6], WARM, 10, 1.3)],
            "cam": [
                cam_key(0, [-4.6, 5.1, 5.8], [-4.5, 5.95, 0.5], 46),
                cam_key("end", [-4.58, 5.12, 5.72], [-4.5, 5.95, 0.5], 46),
            ],
        },
    )
    sb.add_shot(
        "30", fit=False, cut=True, set_name="village-night", subject="hero", shot="medium",
        sub_shots=[sub("wide", "hero", 0, 18, -8, 8, 58),
                   sub("medium", "two:hero,dog", 18, "end", -4, 4, 54, cut=True)],
        card="hop & toss: skeleton hops down from the canopy, then cut to two-shot as he tosses another bone to the waiting dog",
        figs={
            "hero": {
                "keys": [
                    key(0, [-4.5, 5.0, 0.5], -8.0, "run"),
                    key(2, [-4.46, 5.25, 1.3], -8.0, "run"),
                    key(4, [-4.42, 5.15, 2.7], -8.0, "run"),
                    key(6, [-4.38, 4.4, 3.55], -8.0, "run"),
                    key(9, [-4.33, 2.3, 3.85], -8.0, "run"),
                    key(12, [-4.3, 0.0, 3.85], -8.0, "idle"),
                    key(18, [-4.3, 0.0, 3.85], -43.5, "idle"),
                    key("end", [-4.3, 0.0, 3.85], -43.5, "idle"),
                ]
            },
            "dog": {"at": [-3.35, 0.0, 4.5], "facing": -6.7},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": 18, "len": 14, "target": [-3.3, 0.55, 4.65]},
                {"kind": "expr", "f": 18, "expr": "excited"},
                {"kind": "expr", "f": "@tossed", "expr": "happy"},
            ],
            "dog": [
                {"kind": "lookUp", "f": 0, "len": 30},
                {"kind": "bounce", "f": "@tossed+2", "len": 20},
                {"kind": "expr", "f": "@tossed+2", "expr": "happy"},
            ],
        },
        props=[held_prop("bone-hand", "bone", "hero"), held_prop("bone", "bone", "dog")],
        compose={"see": [see_fig("hero", 0, "end"), see_fig("dog", 18, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero", "airborne:hero@0-13"],
            "held": {
                "hero": [{"f": 0, "item": None}, {"f": 18, "item": "bone-hand"}, {"f": "@tossed", "item": None}],
                "dog": [{"f": 0, "item": None}, {"f": "@tossed+2", "item": "bone"}],
            },
            "items": [{"item": "bone", "from": [-3.95, 1.05, 4.1], "land": [-3.3, 0.12, 4.72], "f": "@tossed", "toss": 8}],
            "bursts": [
                burst(12, [-4.3, 0.3, 3.85], DUST, 14, 1.8),
                burst("@tossed+4", [-3.3, 0.85, 4.5], WARM, 12, 1.5),
            ],
            "shake": [{"f": 12, "amp": 0.12, "len": 5}],
            "cam": [
                cam_key(0, [-1.8, 2.6, 10.0], [-4.0, 3.2, 2.2], 62),
                cam_key(17, [-1.8, 2.6, 10.0], [-4.0, 3.2, 2.2], 62),
                cam_key(18, [-3.0, 1.5, 7.6], [-3.65, 0.85, 3.9], 54, cut=True),
                cam_key("end", [-2.98, 1.5, 7.5], [-3.65, 0.85, 3.9], 54),
            ],
        },
    )
    sb.add_shot(
        "31", fit=False, cut=True, set_name="village-night", subject="two:hero,dog", shot="wide",
        card="treat: hero tips the chest over and pours out a whole pile of bones while the delighted dog bounces",
        figs={
            "hero": {"at": [-5.0, 0.0, 4.8], "facing": -75.0},
            "dog": {"at": [-3.35, 0.0, 4.5], "facing": 102.8},
        },
        acts={
            "hero": [
                {"kind": "reach", "f": 10, "len": 18, "target": [-4.65, 0.55, 5.55]},
                {"kind": "lift", "f": "@poured-2", "len": 999},
                {"kind": "expr", "f": "@poured+4", "expr": "happy"},
                {"kind": "nod", "f": "@poured+8", "n": 2},
            ],
            "dog": [
                {"kind": "bounce", "f": 0, "len": 24},
                {"kind": "nod", "f": "@wanted", "n": 3},
                {"kind": "bounce", "f": "@poured", "len": 26},
                {"kind": "expr", "f": "@poured", "expr": "happy"},
            ],
        },
        compose={"see": [
            see_fig("hero", 0, "end"), see_fig("dog", 0, "end"),
            see_point("chest-pour", [-4.1, 0.95, 4.95], "@poured-6", "end"),
        ]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero"],
            "shake": [{"f": "@poured", "amp": 0.08, "len": 5}],
            "bursts": [
                burst("@poured+4", [-4.05, 0.9, 4.9], BRIGHT, 12, 1.5),
                burst("@poured+12", [-3.4, 0.45, 4.45], WARM, 12, 1.5),
            ],
            "chests": [
                real_chest(
                    [-5, 0, 5], facing="south", open_k=1.0, scale=0.68,
                    pos=[
                        [0, [-4.65, 0.0, 5.55]],
                        ["@wanted+10", [-4.65, 0.0, 5.55]],
                        ["@poured-4", [-4.1, 0.92, 4.95]],
                        ["end", [-4.1, 0.9, 4.95]],
                    ],
                    rot=[
                        [0, [0, 0, 0]],
                        ["@wanted+10", [0, 0, 0]],
                        ["@poured-4", [-78, 0, 120]],
                        ["end", [-78, 0, 120]],
                    ],
                )
            ],
            "items": [
                {"item": "bone", "from": [-4.05, 0.9, 4.8], "land": [-3.78, 0.12, 4.35], "f": "@poured", "toss": 8},
                {"item": "bone", "from": [-4.02, 0.92, 4.78], "land": [-3.64, 0.12, 4.68], "f": "@poured+2", "toss": 9},
                {"item": "bone", "from": [-4.08, 0.88, 4.84], "land": [-3.44, 0.12, 4.16], "f": "@poured+4", "toss": 8},
                {"item": "bone", "from": [-4.04, 0.91, 4.8], "land": [-3.2, 0.12, 4.72], "f": "@poured+6", "toss": 10},
                {"item": "bone", "from": [-4.06, 0.9, 4.82], "land": [-3.04, 0.12, 4.32], "f": "@poured+8", "toss": 9},
                {"item": "bone", "from": [-4.0, 0.89, 4.78], "land": [-2.94, 0.12, 4.56], "f": "@poured+10", "toss": 10},
                {"item": "bone", "from": [-4.05, 0.92, 4.8], "land": [-3.55, 0.14, 4.5], "f": "@poured+11", "toss": 7},
                {"item": "bone", "from": [-4.02, 0.9, 4.84], "land": [-3.82, 0.1, 4.62], "f": "@poured+12", "toss": 8},
                {"item": "bone", "from": [-4.07, 0.9, 4.78], "land": [-3.34, 0.1, 4.86], "f": "@poured+13", "toss": 8},
            ],
            "cam": [
                cam_key(0, [-2.55, 1.8, 9.4], [-4.35, 0.85, 4.4], 58),
                cam_key("end", [-2.57, 1.78, 9.25], [-4.35, 0.85, 4.4], 58),
            ],
        },
    )
    sb.add_shot(
        "32", fit=False, cut=True, set_name="village-night", subject="dog", shot="medium",
        card="clue: dog looks up, then drops its head - the iron chain hangs taut from its collar to the oak",
        figs={"dog": {"at": [-3.6, 0.0, 3.6], "facing": 28.0}},
        acts={"dog": [
            {"kind": "expr", "f": 0, "expr": "sad"},
            {"kind": "lookUp", "f": 0, "len": 12},
            {"kind": "headDrop", "f": "@saw+6", "len": 8},
        ]},
        compose={"see": [see_fig("dog", 0, "end"), see_point("iron-chain", [-4.75, 0.75, 1.95], 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:dog"],
            "cam": [
                cam_key(0, [-7.5, 1.05, 8.5], [-4.0, 0.62, 2.55], 52),
                cam_key("end", [-7.48, 1.05, 8.38], [-4.0, 0.62, 2.55], 52),
            ],
        },
    )
    sb.add_shot(
        "33", fit=False, cut=True, set_name="village-night", subject="dog", shot="closeup",
        card="heartbreak: the hungry dog lifts its sad eyes, then hangs its head",
        figs={"dog": {"at": [-3.6, 0.0, 3.6], "facing": 0.0}},
        acts={"dog": [
            {"kind": "expr", "f": 0, "expr": "sad"},
            {"kind": "lookUp", "f": 0, "len": 10},
            {"kind": "headDrop", "f": "@hungry", "len": 12},
        ]},
        compose={"see": [see_fig("dog", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:dog"],
            "cam": [
                cam_key(0, [-3.6, 0.92, 6.1], [-3.6, 0.52, 3.7], 42),
                cam_key("end", [-3.6, 0.92, 6.0], [-3.6, 0.52, 3.7], 42),
            ],
        },
    )
    sb.add_shot(
        "34", fit=False, cut=True, set_name="village-night", subject="group:v1,v2,p1,p2", shot="medium",
        card="ignored: the crowd keeps dancing and celebrating, paying the chained dog no mind at all",
        figs={
            "v1": {"at": [5.25, 0.0, 2.6], "facing": -18},
            "v2": {"at": [7.45, 0.0, 2.6], "facing": 18},
            "p1": {"at": [6.05, 0.0, 3.9], "facing": -12},
            "p2": {"at": [6.7, 0.0, 3.9], "facing": 12},
        },
        acts=dance_acts(29),
        compose={"see": [see_fig("v1", 0, "end"), see_fig("v2", 0, "end"), see_fig("p1", 0, "end"), see_fig("p2", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:v1"],
            "bursts": [burst(2, [6.5, 2.8, 2.9], PARTY, 16, 1.8), burst(14, [6.3, 2.6, 3.2], PARTY, 14, 1.7)],
            "worldMarks": [mark([5.4, 3.1, 2.4], "♪", "#ffd84d", 1.0, 1), mark([7.2, 2.9, 2.6], "♫", "#55ddff", 1.0, 8)],
            "cam": [
                cam_key(0, [6.45, 1.8, 8.2], [6.45, 1.3, 2.9], 56),
                cam_key("end", [6.45, 1.8, 8.08], [6.45, 1.3, 2.9], 56),
            ],
        },
    )
    sb.add_shot(
        "35", fit=False, cut=True, set_name="village-night", subject="hero", shot="two_shot",
        card="decision: hero sighs, nods to himself, touches his chest and decides to help the chained dog",
        figs={
            "hero": {"at": [-5.15, 0.0, 1.55], "facing": -6.0, "look": "dog"},
            "dog": {"at": [-4.45, 0.0, 2.3], "facing": 137.0},
        },
        acts={
            "hero": [
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "sigh", "f": "@quiet-6", "len": 10},
                {"kind": "nod", "f": "@decision", "n": 2},
                {"kind": "patChest", "f": "@decision+4", "len": 18},
                {"kind": "expr", "f": "@decision+4", "expr": "happy"},
            ],
            "dog": [
                {"kind": "expr", "f": 0, "expr": "sad"},
                {"kind": "lookUp", "f": 0, "len": 999, "target": [-5.15, 1.42, 1.6]},
            ],
        },
        compose={"see": [see_fig("hero", 0, "end"), see_fig("dog", 0, "end")]},
        raw={
            "sky": NIGHT_SKY,
            "tethers": leash(),
            "tags": ["lead:hero"],
            "cam": [
                cam_key(0, [-6.9, 1.5, 5.8], [-4.9, 0.95, 1.8], 52),
                cam_key("end", [-6.88, 1.5, 5.68], [-4.9, 0.95, 1.8], 52),
            ],
        },
    )

    # =========================================================================
    # ACT 6 — SUNRISE, EMPTY TRUNK, HOME AT LAST (36-40)
    # =========================================================================
    sb.add_shot(
        "36", fit=False, cut=True, set_name="village-dawn", subject="group:v1,v2,p1,p2,golem", shot="wide",
        card="sunrise: the whole party crashed asleep around the plaza, heads drooping and z's floating up",
        figs={
            "golem": {"at": [6.45, 0.0, 1.2], "facing": -4},
            "v1": {"at": [4.9, 0.0, 2.4], "facing": 8},
            "v2": {"at": [8.0, 0.0, 2.4], "facing": -8},
            "p1": {"at": [5.65, 0.0, 3.1], "facing": -6},
            "p2": {"at": [7.25, 0.0, 3.1], "facing": 6},
        },
        acts={
            **{k: [
                {"kind": "sit", "f": -10, "len": 999},
                {"kind": "headDrop", "f": -10, "len": 999},
                {"kind": "expr", "f": 0, "expr": "neutral"},
            ] for k in ("golem", "v1", "v2", "p1", "p2")},
        },
        compose={"see": [
            see_fig("golem", 0, "end"), see_fig("v1", 0, "end"), see_fig("v2", 0, "end"),
            see_fig("p1", 0, "end"), see_fig("p2", 0, "end"),
        ]},
        raw={
            "tags": ["lead:golem"],
            "worldMarks": [
                mark([6.45, 2.75, 1.2], "z", "#eaf2ff", 1.1, 4),
                mark([4.9, 1.95, 2.4], "z", "#eaf2ff", 1.0, 10),
                mark([8.0, 1.95, 2.4], "z", "#eaf2ff", 1.0, 18),
                mark([5.65, 1.65, 3.1], "z", "#eaf2ff", 0.9, 26),
                mark([7.25, 1.95, 3.1], "z", "#eaf2ff", 1.0, 34),
            ],
            "cam": [
                cam_key(0, [6.45, 1.9, 9.0], [6.45, 1.1, 2.6], 54),
                cam_key("end", [6.45, 1.9, 8.85], [6.45, 1.1, 2.6], 54),
            ],
        },
    )
    sb.add_shot(
        "37", fit=False, cut=True, set_name="village-dawn", subject={"at": [-4.6, 0.95, 0.9]}, shot="medium",
        card="empty trunk: bare oak trunk in the morning sun where the leash used to hang - no chain, no dog",
        figs={},
        compose={"see": [
            see_point("bare-trunk", [-4.5, 1.5, 1.08], 0, "end"),
            see_point("leash-anchor-spot", [-4.6, 0.98, 1.08], 0, "end"),
        ]},
        raw={
            "tags": ["empty_beat"],
            "bursts": [burst("@leash", [-4.4, 3.8, 1.2], ["#6d9e3a", "#8fbf4d", "#c9b073"], 8, 0.7, 0.09)],
            "cam": [
                cam_key(0, [-2.6, 1.75, 8.2], [-4.5, 1.7, 1.06], 44),
                cam_key("end", [-2.75, 1.72, 7.75], [-4.5, 1.68, 1.06], 44),
            ],
        },
    )
    sb.add_shot(
        "38", fit=False, cut=True, set_name="village-dawn", subject={"at": [-4.6, 0.95, 1.05]}, shot="closeup",
        card="gone: quiet closeup on the empty iron hook where the leash used to hang, two pale feathers drifting down",
        figs={},
        compose={"see": [see_point("empty-anchor-hook", [-4.58, 1.02, 1.14], 0, "end")]},
        raw={
            "tags": ["empty_beat"],
            "blockProps": [
                {"path": [{"f": 0, "at": [-4.6, 0.94, 1.12], "facing": 0.0}],
                 "boxes": [
                     {"size": [0.16, 0.06, 0.05], "off": [0, 0.18, 0.02], "color": "#aab4c0"},
                     {"size": [0.05, 0.16, 0.05], "off": [0.06, 0.03, 0.03], "color": "#8f99a6"},
                     {"size": [0.15, 0.05, 0.05], "off": [0, 0.0, 0.03], "color": "#aab4c0"},
                     {"size": [0.07, 0.07, 0.06], "off": [0.0, 0.24, 0.02], "color": "#6c7684"},
                 ],
                 "shadow": False, "tags": ["hook"]},
                {"path": [
                     {"f": 0, "at": [-4.95, 1.72, 1.75], "facing": 0.0, "rot": [0, 0, 24]},
                     {"f": 14, "at": [-4.76, 1.24, 1.54], "facing": 40.0, "rot": [22, 18, -14], "ease": "linear"},
                     {"f": "end", "at": [-4.36, 0.12, 1.35], "facing": 80.0, "rot": [78, 0, 8], "ease": "linear"},
                 ],
                 "boxes": [
                     {"size": [0.11, 0.035, 0.36], "off": [-0.05, 0, 0], "tex": "block/white_wool", "color": "#fff7e6"},
                     {"size": [0.06, 0.04, 0.24], "off": [0.07, 0.004, 0.06], "tex": "block/white_wool", "color": "#e9dfca"},
                 ], "shadow": False, "tags": ["feather"]},
                {"path": [
                     {"f": 2, "at": [-4.34, 1.64, 1.62], "facing": 20.0, "rot": [10, -12, -26], "ease": "linear"},
                     {"f": 18, "at": [-4.52, 1.1, 1.42], "facing": 60.0, "rot": [40, 10, 12], "ease": "linear"},
                     {"f": "end", "at": [-4.68, 0.12, 1.27], "facing": 100.0, "rot": [85, 0, -10], "ease": "linear"},
                 ],
                 "boxes": [
                     {"size": [0.10, 0.035, 0.32], "off": [-0.04, 0, 0], "tex": "block/white_wool", "color": "#fff7e6"},
                     {"size": [0.055, 0.04, 0.22], "off": [0.065, 0.004, 0.05], "tex": "block/white_wool", "color": "#e2d8c2"},
                 ], "shadow": False, "tags": ["feather"]},
            ],
            "bursts": [burst(4, [-4.6, 1.35, 1.5], ["#fff7e6", "#e9dfca", "#ffffff"], 5, 0.45, 0.07)],
            "cam": [
                cam_key(0, [-4.0, 1.15, 5.6], [-4.55, 1.0, 1.08], 38),
                cam_key("end", [-4.05, 1.13, 5.15], [-4.55, 1.0, 1.08], 38),
            ],
        },
    )
    sb.add_shot(
        "39", fit=False, cut=True, set_name="cave-room-home", subject="dog", shot="two_shot",
        card="home: inside the cozy cave home, the dog finally eats from its own bowl while the skeleton sits beside it smiling",
        figs={
            "hero": {"at": [-0.34, 0.0, 2.15], "facing": 8.0, "look": [0.02, 0.72, 2.66]},
            "dog": {"at": [0.38, 0.0, 2.45], "facing": 48.0},
        },
        acts={
            "hero": [
                {"kind": "sit", "f": -10, "len": 999},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@ate-14", "n": 2},
                {"kind": "patChest", "f": "@ate+8", "len": 22},
            ],
            "dog": [
                {"kind": "lookUp", "f": 0, "len": 30},
                {"kind": "expr", "f": 0, "expr": "worried"},
                {"kind": "sniff", "f": "@ate-10", "len": 999, "target": [0.02, 0.32, 2.72]},
                {"kind": "expr", "f": "@ate+4", "expr": "happy"},
            ],
        },
        compose={"see": [
            see_fig("hero", 0, "end"), see_fig("dog", 0, "end"),
            see_point("food-bowl", [0.02, 0.32, 2.72], 0, "end"),
        ]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:dog"],
            "blockProps": [dog_bowl_prop([0.02, 0.0, 2.72])],
            "items": [
                {"item": "bone", "from": [0.78, 0.12, 3.0], "land": [0.78, 0.12, 3.0], "f": 0},
                {"item": "bone", "from": [-0.72, 0.12, 2.5], "land": [-0.72, 0.12, 2.5], "f": 0},
                {"item": "bone", "from": [0.5, 0.12, 1.6], "land": [0.5, 0.12, 1.6], "f": 0},
            ],
            "bursts": [burst("@ate+6", [0.02, 0.62, 2.72], WARM, 12, 1.4)],
            "cam": [
                cam_key(0, [0.0, 0.98, 6.35], [0.0, 0.53, 2.25], 48),
                cam_key("end", [0.0, 0.97, 6.23], [0.0, 0.53, 2.25], 48),
            ],
        },
    )
    sb.add_shot(
        "40", fit=False, cut=True, set_name="cave-room-home", subject="two:hero,dog", shot="two_shot",
        sub_shots=[sub("group", "two:hero,dog", 0, "@someone", 0, 5, 46),
                   sub("two", "two:hero,dog", "@someone", "end", -4, 3, 46)],
        card="finale: skeleton sits beside the dog eating from its own bowl, reaches out a bone and smiles with someone to eat with",
        figs={
            "hero": {"at": [-0.34, 0.0, 2.15], "facing": 8.0, "look": [0.0, 0.72, 2.62]},
            "dog": {"at": [0.38, 0.0, 2.45], "facing": 48.0},
        },
        acts={
            "hero": [
                {"kind": "sit", "f": -10, "len": 999},
                {"kind": "expr", "f": 0, "expr": "happy"},
                {"kind": "nod", "f": "@finally", "n": 2},
                {"kind": "reach", "f": "@eat-14", "len": 26, "target": [-0.18, 0.95, 2.62]},
                {"kind": "expr", "f": "@someone", "expr": "happy"},
            ],
            "dog": [
                {"kind": "lookUp", "f": 0, "len": 46},
                {"kind": "sniff", "f": "@eat-10", "len": 999, "target": [0.02, 0.32, 2.72]},
                {"kind": "expr", "f": "@eat", "expr": "happy"},
            ],
        },
        props=[held_prop("bone-hand", "bone", "hero")],
        compose={"see": [
            see_fig("hero", 0, "end"), see_fig("dog", 0, "end"),
            see_point("food-bowl", [0.02, 0.32, 2.72], 0, "end"),
        ]},
        raw={
            "sky": NIGHT_SKY,
            "tags": ["lead:hero"],
            "held": {"hero": [{"f": 0, "item": "bone-hand"}]},
            "blockProps": [dog_bowl_prop([0.02, 0.0, 2.72])],
            "items": [
                {"item": "bone", "from": [0.78, 0.12, 3.0], "land": [0.78, 0.12, 3.0], "f": 0},
                {"item": "bone", "from": [-0.72, 0.12, 2.5], "land": [-0.72, 0.12, 2.5], "f": 0},
                {"item": "bone", "from": [0.5, 0.12, 1.6], "land": [0.5, 0.12, 1.6], "f": 0},
            ],
            "bursts": [
                burst("@someone", [0.02, 1.05, 2.55], WARM, 14, 1.5),
                burst("@finally+14", [-0.25, 0.95, 2.25], WARM, 10, 1.3),
            ],
            "cam": [
                cam_key(0, [0.05, 1.0, 6.75], [0.06, 0.55, 2.35], 48),
                cam_key("@someone", [0.02, 0.95, 6.05], [0.02, 0.55, 2.34], 46, cut=True),
                cam_key("end", [0.02, 0.94, 5.98], [0.02, 0.55, 2.34], 46),
            ],
        },
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
