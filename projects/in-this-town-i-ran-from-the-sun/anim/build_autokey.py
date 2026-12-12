#!/usr/bin/env python3
"""REWORKED shot choreography for `in-this-town-i-ran-from-the-sun` (film 07).

The narration is the script; this file is the picture. Every one of the 55 narration lines maps to
exactly one cue, in order, and each cue stages the thing the line actually says:

  * the sun is a character — an aim/elevation that visibly moves across the day, noon glare, dusk
    shadows, and it is what the shot is about in every "sun" line;
  * every object named is a real object in frame at the moment it is named: water bucket, gold lunch,
    gold charm, bread, the well, the tree, the bakery wall, the noon bell;
  * every quoted line is a mouth we can see (`speak=`), not a caption;
  * the shade-hop is the film's grammar: light, dash, dark, breathe — repeated at 05, 10, 11, 12, 49, 50;
  * Pip's competence is shown *doing* the impossible thing next to the kid who cannot, and his kindness
    is the bucket held over both their heads;
  * the last shot pays off the first: the charm still flashing, two friends still running the shade.

Sets/cast/narration/timing/sound are untouched. Run:
  python3 projects/in-this-town-i-ran-from-the-sun/anim/build_autokey.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402

CAST = {
    "kid": {"mob": "piglin", "baby": True, "h": 0.95},
    "mum": {"mob": "piglin", "h": 1.9},
    "pip": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "baker": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "vkid1": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "vkid2": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
}

S, D = "town-sun", "town-dusk"


def build(proj_dir: Path) -> Film:
    f = Film(proj_dir.name, CAST, default_set=S, sets=[S, D])

    # ---- fixed marks in the town (from sets/build_sets.py)
    KID_HOME = [-13.0, 0.0, 3.6]      # kid's doorway, deep in the shade band
    PIP_HOME = [-6.4, 0.0, 1.4]       # Pip's doorway, next door
    BAKERY = [-11.5, 0.0, 2.4]        # bakery stall in the open sun
    WALL = [-12.6, 0.0, 0.8]          # the bakery wall (kid's favourite shade spot)
    TREE = [-5.0, 0.0, 0.0]           # the big shade tree
    WELL = [1.0, 0.0, 0.0]            # the old well
    SQUARE = [0.0, 0.0, 3.6]          # the sunny middle
    TOWER = [6.0, 7.4, -4.0]          # the clock tower bell

    # ================================================== CLIP 1 — the rule of the film (01–11)
    # 01 HOOK "In this town, I ran from the sun." The whole premise in one frame: a hot white square,
    #    one dark shade strip along the houses, and a tiny piglin already mid-dash inside it.
    f.shot("01", scene=True, subject="kid", shot="wide",
        card="HOOK: white noon square, one shadow strip, a tiny piglin sprinting it flat out",
        figs={"kid": f.place("kid", [-9.6, 0.0, 3.4], face=[-11.6, 0, 1.4], look="cam", set_name=S,
                             cut=True, gait="run") | {"walk": {"via": [[-9.6, 0.0, 3.4], [-11.4, 0.0, 3.4]],
                                                             "frames": [0, 34]}, "gait": "run"},
              "vkid1": {"at": [-1.6, 0.0, 2.8], "facing": -88, "look": "cam"},
              "vkid2": {"at": [1.4, 0.0, 3.6], "facing": -88, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}],
              "vkid1": [{"kind": "bounce", "f": 2, "n": 3, "every": 10, "hop": 0.14}, {"kind": "lookUp", "f": 0, "len": 9999}],
              "vkid2": [{"kind": "bounce", "f": 8, "n": 2, "every": 10, "hop": 0.12}]},
        raw={"sunAim": {"elKeys": [[0, 64], ["end", 60]]}, "shake": [[0, 0.02, 10]]},
        cam=dict(fov=58, fov_to=52, elevation=12, elevation_to=8, azimuth=-34, azimuth_to=-8),
        compose={"see": [{"id": "kid", "f": [2, "end"]}], "open": False})

    # 02 "Everyone else loved the sunshine." Faces up, arms out, the whole street basking. The contrast is
    #    the shot: they are enjoying the thing that hunts him.
    f.shot("02", scene=True, subject=[-4.0, 1.3, 3.0], shot="wide",
        card="The town basking: villagers with arms out and faces up, sunlight everywhere",
        figs={"vkid1": {"at": [-1.6, 0.0, 2.8], "facing": -88, "look": "cam"},
              "vkid2": {"at": [1.4, 0.0, 3.6], "facing": -88, "look": "cam"},
              "pip": {"at": PIP_HOME, "facing": 20, "look": "cam"},
              "baker": {"at": BAKERY, "facing": 180, "look": "cam"}},
        acts={"vkid1": [{"kind": "armsUp", "f": 0, "len": 9999}, {"kind": "bounce", "f": 6, "n": 3, "every": 9, "hop": 0.12}],
              "vkid2": [{"kind": "armsUp", "f": 4, "len": 9999}, {"kind": "bounce", "f": 12, "n": 2, "every": 9, "hop": 0.12}],
              "pip": [{"kind": "lookUp", "f": 0, "len": 9999}],
              "baker": [{"kind": "lookUp", "f": 6, "len": 9999}]},
        raw={"sunAim": {"elKeys": [[0, 62], ["end", 58]]}},
        cam=dict(fov=56, fov_to=50, elevation=10, elevation_to=6, azimuth=-20, azimuth_to=6),
        compose={"see": [{"id": "vkid1", "f": [4, "end"]}, {"id": "vkid2", "f": [4, "end"]}], "open": False})

    # 03 "The baker baked bread in the sun." Bread is the subject: real loaves on the counter, heat coming
    #    off the stall, the baker working in the glare because he likes it.
    f.shot("03", scene=True, subject=BAKERY, shot="medium",
        card="Bread in the sun: loaves steaming on the sunny counter, baker working, wiping his brow",
        figs={"baker": {"at": [-11.5, 0.0, 3.0], "facing": 180, "look": "cam"}},
        acts={"baker": [{"kind": "place", "f": 4, "target": [-11.9, 0.9, 2.2], "len": 22},
                        {"kind": "wipeBrow", "f": 26, "len": 20}, {"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "loaf1", "item": "bread", "at": [-12.0, 1.0, 2.2], "facing": 0, "heldBy": None},
               {"id": "loaf2", "item": "bread", "at": [-11.2, 1.0, 2.2], "facing": 0, "heldBy": None}],
        raw={"sunAim": {"elKeys": [[0, 60], ["end", 56]]}},
        cam=dict(fov=46, fov_to=40, elevation=6, elevation_to=3, azimuth=-28, azimuth_to=-10),
        compose={"see": [{"id": "baker", "f": [4, "end"]}], "open": False})

    # 04 "The kids danced in the sun at noon." Dancing is bodies in motion in the glare: two toddlers
    #    spinning, dust coming up, the square white. Joy with a cost they cannot feel.
    f.shot("04", scene=True, subject=[0.2, 1.0, 3.2], shot="wide",
        card="Dancing at noon: two kids spinning in the middle of the hot square, dust and glare",
        figs={"vkid1": {"at": [-1.0, 0.0, 2.8], "facing": -88, "look": "cam"},
              "vkid2": {"at": [1.6, 0.0, 3.4], "facing": -88, "look": "cam"},
              "pip": {"at": [-3.4, 0.0, 2.4], "facing": 20, "look": "cam"}},
        acts={"vkid1": [{"kind": "bounce", "f": 0, "n": 5, "every": 8, "hop": 0.18}],
              "vkid2": [{"kind": "bounce", "f": 4, "n": 4, "every": 8, "hop": 0.18},
                        {"kind": "armsUp", "f": 0, "len": 9999}],
              "pip": [{"kind": "bounce", "f": 8, "n": 3, "every": 9, "hop": 0.12}]},
        raw={"sunAim": {"elKeys": [[0, 66], ["end", 62]]}},
        cam=dict(fov=54, fov_to=48, elevation=8, elevation_to=4, azimuth=-24, azimuth_to=4),
        compose={"see": [{"id": "vkid1", "f": [4, "end"]}, {"id": "vkid2", "f": [4, "end"]}], "open": False})

    # 05 "But I dashed from shade to shade." THE grammar of the film, established: he can only move inside
    #    the dark. Low tracking run, the shadow strip razor-thin, lit sand at both edges of frame.
    f.shot("05", scene=True, subject="kid", shot="follow_rear",
        card="The dash: kid sprinting a thin shadow strip, bright sand burning past on both sides",
        figs={"kid": f.place("kid", [-13.6, 0.0, 1.2], face=[-11.0, 0, 1.4], look="cam", set_name=S, cut=True,
                             gait="run") | {"gait": "run", "look": "cam",
                                            "walk": {"via": [[-13.6, 0.0, 3.4], [-10.6, 0.0, 3.6]],
                                                     "frames": [0, 30]}}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"sunAim": {"elKeys": [[0, 64], ["end", 60]]}},
        cam=dict(fov=52, fov_to=46, elevation=4, elevation_to=1, azimuth=158, azimuth_to=168),
        compose={"see": [{"id": "kid", "f": [2, "end"]}], "open": False})

    # 06 "Mum gave me a water bucket." The handover is the beat: her hands holding the rim, water sloshing,
    #    his small hands closing on it. The object that will save him is now his.
    f.shot("06", scene=True, subject="two:kid,mum", shot="two_shot",
        card="The handover: bucket of water passing from Mum's hands to the kid's, water slapping the sides",
        figs={"kid": {"at": [-12.6, 0.0, 2.2], "facing": 124, "look": "mum"},
              "mum": {"at": [-13.8, 0.0, 1.2], "facing": 150, "look": "kid"}},
        acts={"mum": [{"kind": "present", "f": 0, "len": 26}, {"kind": "nod", "f": 28, "len": 16},
                      {"kind": "expr", "f": 0, "expr": "neutral"}],
              "kid": [{"kind": "reach", "f": 16, "target": [-13.2, 0.8, 1.8], "len": 20},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "jug", "item": "water_bucket", "heldBy": "mum", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 58], ["end", 54]]}},
        cam=dict(fov=46, fov_to=41, elevation=8, elevation_to=4, azimuth=-38, azimuth_to=-20),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "mum", "f": [4, "end"]}], "open": False})

    # 07 "I carried the bucket all morning." Carrying is the story: he walks his shade strip with the
    #    bucket in both hands, arms tiring visibly, and the sun crosses behind him.
    f.shot("07", scene=True, subject="kid", shot="follow_rear",
        card="All morning: kid walking the shade with the bucket in both hands, arms sagging, sun moving",
        figs={"kid": f.place("kid", [-11.0, 0.0, 3.4], face=[-8.0, 0, 1.2], look="cam", set_name=S, cut=True)
                     | {"walk": {"via": [[-11.0, 0.0, 3.4], [-8.2, 0.0, 3.6]], "frames": [0, 44]}}},
        acts={"kid": [{"kind": "expr", "f": 4, "expr": "sad"},
                      {"kind": "headDrop", "f": 26, "len": 26},
                      {"kind": "wipeBrow", "f": 12, "len": 18}]},
        props=[{"id": "bucket", "item": "water_bucket", "heldBy": "kid", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 66], ["end", 70]]}, "held": {"kid": [{"f": 0, "item": "bucket"}]}},
        cam=dict(fov=46, fov_to=41, elevation=8, elevation_to=4, azimuth=-150, azimuth_to=-158),
        compose={"see": [{"id": "kid", "f": [2, "end"]}], "open": False})

    # 08 "The bucket rolled off the roof." Two things and a fall: the bucket on the roof lip, the roll,
    #    the drop, the water slapping the dust. It has to actually hit the ground.
    f.shot("08", scene=True, subject=[-9.0, 2.2, 0.6], shot="medium",
        card="The accident: bucket on the roof edge, tipping, tumbling, burst of water in the dust below",
        figs={"kid": {"at": [-10.6, 0.0, 3.4], "facing": -60, "look": [-9.0, 1.6, 0.6]}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "shock"},
                      {"kind": "armsUp", "f": 16, "len": 22},
                      {"kind": "panicJump", "f": 26}]},
        # The bucket's fall is the raw.items fountain below (props are static placements: the
        # PropPlacement schema is strict and has no `keys`).
        props=[{"id": "bucket", "item": "water_bucket", "at": [-9.0, 5.0, 0.4], "facing": 0, "heldBy": None}],
        raw={"sunAim": {"elKeys": [[0, 60], ["end", 56]]},
             "items": [{"item": "water_bucket", "from": [-9.0, 5.0, 0.4], "land": [-9.0, 0.0, 2.8],
                        "f": 2, "dur": 24}]},
        cam=dict(fov=48, fov_to=42, elevation=14, elevation_to=10, azimuth=-26, azimuth_to=-6),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 09 "Soon the bucket leaked everywhere." The evidence: a dark wet trail down the hot sand, drip by
    #    drip, and the kid walking beside his useless bucket. Low angle so the leak fills the frame.
    f.shot("09", scene=True, subject=[-8.6, 0.3, 1.4], shot="low_angle",
        card="The leak: a long wet streak down the sand, dripping bucket in hand, steam coming off it",
        figs={"kid": {"at": [-9.0, 0.0, 2.0], "facing": -88, "look": "cam"}},
        acts={"kid": [{"kind": "headDrop", "f": 4, "len": 30}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        props=[{"id": "bucket", "item": "water_bucket", "heldBy": "kid", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 68], ["end", 64]]},
             "items": [{"item": "water_bucket", "from": [-8.8, 0.5, 1.6], "land": [-8.8, 0.0, 1.0],
                        "f": 6, "dur": 26}]},
        cam=dict(fov=46, fov_to=40, elevation=-18, elevation_to=-10, azimuth=-18, azimuth_to=-2),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 10 "In the morning, I crossed the square." A policy, not a stroll: he measures the gap, then sprints
    #    it. Wide so the audience does the arithmetic on the sun themselves.
    f.shot("10", scene=True, subject=[-1.0, 1.0, 3.2], shot="wide",
        card="The morning crossing: kid sprinting the open square, low sun, long shadows behind him",
        figs={"kid": f.place("kid", [-4.6, 0.0, 2.8], face=[2.0, 0, 3.6], look="cam", set_name=S, cut=True,
                             gait="run") | {"gait": "run",
                                            "walk": {"via": [[-4.6, 0.0, 2.8], [1.8, 0.0, 3.6]],
                                                     "frames": [0, 46]}}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "expr", "f": 30, "expr": "happy"}]},
        raw={"sunAim": {"elKeys": [[0, 34], ["end", 30]]}},
        cam=dict(fov=54, fov_to=48, elevation=10, elevation_to=6, azimuth=-30, azimuth_to=2),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 11 "At dusk, I crossed it too." The same crossing, different hour, different body language: long
    #    orange shadows, and this time he walks. The rhyme is the point, so the staging repeats 10.
    f.shot("11", set_name=D, scene=True, subject=[-1.0, 1.0, 3.2], shot="wide",
        card="The dusk crossing: same marks, long shadows, kid strolling because the sun is leaving",
        figs={"kid": f.place("kid", [-4.6, 0.0, 2.8], face=[1.8, 0, 3.6], look="cam", set_name=D, cut=True)
                     | {"walk": {"via": [[-4.6, 0.0, 2.8], [1.8, 0.0, 3.6]], "frames": [0, 54]}}},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "neutral"}, {"kind": "nod", "f": 34, "len": 18}]},
        raw={"sunAim": {"elKeys": [[0, 8], ["end", 3]]}},
        cam=dict(fov=54, fov_to=48, elevation=10, elevation_to=6, azimuth=-30, azimuth_to=2),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 12 "But at noon, the sun won." The loss must look like a loss: white glare, smoke off the ears, the
    #    sprint dying mid-square, a small body sitting down hard in the open.
    f.shot("12", scene=True, subject="kid", shot="closeup",
        card="The sun wins: noon whiteout, ears smoking, kid collapsing mid-square and sitting down hard",
        # `facing: 90` is -X, which is where the keys walk (-0.6 -> -3.2). It was -88 (i.e. +X), so
        # the kid moonwalked backwards while the gate reported "174 deg off".
        figs={"kid": {"at": [-2.2, 0.0, 3.0], "facing": 90, "look": "cam",
                      "keys": [{"f": 0, "at": [-0.6, 0.0, 3.0]},
                               {"f": 12, "at": [-2.0, 0.0, 2.8]},
                               {"f": 30, "at": [-3.2, 0.0, 2.6]}]}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "scream", "f": 14},
                      {"kind": "sit", "f": 30},
                      {"kind": "headDrop", "f": 34, "len": 22}]},
        raw={"sunAim": {"elKeys": [[0, 88], ["end", 86]]}, "shake": [[10, 0.04, 20]]},
        cam=dict(fov=42, fov_to=36, elevation=4, elevation_to=0, azimuth=-16, azimuth_to=2),
        compose={"see": [{"id": "kid", "f": [2, "end"]}], "open": False})

    # ================================================== CLIP 2 — Pip arrives (13–24)
    # 13 "Then Pip moved in next door." A new neighbour is a door and too much luggage. Pip steps out
    #    with the bucket already in hand; the kid watches from his own doorway, suspicious.
    f.shot("13", scene=True, subject="pip", shot="medium",
        card="New neighbour: Pip's door opens, small villager steps out carrying a bucket, kid watching",
        figs={"pip": {"at": [-5.2, 0.0, 1.4], "facing": 20, "look": "cam"},
              "kid": {"at": [-8.4, 0.0, 2.2], "facing": -20, "look": "pip"}},
        acts={"pip": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "wave", "f": 10, "len": 22}],
              "kid": [{"kind": "doubleTake", "f": 10, "len": 20}, {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 62], ["end", 58]]}},
        cam=dict(fov=46, fov_to=41, elevation=8, elevation_to=4, azimuth=-34, azimuth_to=-14),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 14 "Pip was a new villager kid." A portrait beat: the right species, tidy, standing in the sun he has
    #    no reason to fear. Hold long enough to read "villager".
    f.shot("14", scene=True, subject="pip", shot="three_quarter",
        card="Pip introduced: villager kid, bucket in one hand, standing unbothered in the light",
        figs={"pip": {"at": [-5.2, 0.0, 1.4], "facing": 20, "look": "cam"}},
        acts={"pip": [{"kind": "nod", "f": 4, "len": 18}, {"kind": "lookUp", "f": 24, "len": 18},
                      {"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 60], ["end", 56]]}},
        cam=dict(fov=44, fov_to=39, elevation=6, elevation_to=3, azimuth=-30, azimuth_to=-12),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 15 "Pip carried a bucket everywhere." "Everywhere" needs a second place: he passes the bakery in full
    #    sun, bucket swinging, and nothing happens to him. His comfort is the proof.
    f.shot("15", scene=True, subject="pip", shot="follow_rear",
        card="Bucket everywhere: Pip walking past the bakery in open sun, unhurried, bucket swinging",
        figs={"pip": f.place("pip", [-3.0, 0.0, 3.0], face=[8.0, 0, 3.4], look="cam", set_name=S, cut=True)
                     | {"walk": {"via": [[-3.0, 0.0, 3.0], [7.6, 0.0, 3.4]], "frames": [0, 48]}},
              "vkid1": {"at": [2.0, 0.0, 3.4], "facing": 0, "look": "pip"}},
        acts={"pip": [{"kind": "expr", "f": 0, "expr": "happy"}],
              "vkid1": [{"kind": "nod", "f": 12, "len": 16}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 64], ["end", 60]]}},
        cam=dict(fov=48, fov_to=43, elevation=6, elevation_to=3, azimuth=-160, azimuth_to=-170),
        compose={"see": [{"id": "pip", "f": [2, "end"]}], "open": False})

    # 16 "Pip always walked on the shady side." The behavioural clue, framed as evidence: he hugs the wall
    #    in the shadow band while the bleached middle of the street stays empty.
    f.shot("16", scene=True, subject=[-8.0, 1.2, 1.2], shot="wide",
        card="The shady side: Pip pressed along the shadow wall, bright empty street to his left",
        figs={"pip": f.place("pip", [10.6, 0.0, 1.0], face=[3.4, 0, 1.0], look="cam", set_name=S, cut=True)
                     | {"walk": {"via": [[10.6, 0.0, 3.6], [4.2, 0.0, 3.6]], "frames": [0, 48]}},
              "kid": {"at": [12.0, 0.0, 2.8], "facing": 200, "look": "pip"}},
        acts={"pip": [{"kind": "expr", "f": 0, "expr": "neutral"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "headShake", "f": 16, "len": 20}]},
        raw={"sunAim": {"elKeys": [[0, 62], ["end", 58]]}},
        cam=dict(fov=54, fov_to=48, elevation=12, elevation_to=8, azimuth=-28, azimuth_to=0),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 17 "Pip wore a shiny gold charm." The plot device gets its own frame: a real gold block at his chest,
    #    swinging, the brightest thing in shot, his hand closing on it.
    f.shot("17", scene=True, subject="pip", shot="closeup",
        card="The charm: gold block swinging on Pip's chest, sun flashing off it, his fingers on it",
        figs={"pip": {"at": [8.4, 0.0, 2.0], "facing": 200, "look": "cam"}},
        acts={"pip": [{"kind": "patChest", "f": 4, "len": 26}, {"kind": "expr", "f": 0, "expr": "happy"},
                      {"kind": "nod", "f": 30, "len": 16}]},
        props=[{"id": "charm", "block": "gold_block", "heldBy": "pip", "scale": 0.35, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 58], ["end", 54]]}},
        cam=dict(fov=40, fov_to=35, elevation=4, elevation_to=1, azimuth=-14, azimuth_to=4),
        compose={"see": [{"id": "pip", "f": [2, "end"], "min": 0.3}], "open": False})

    # 18 "Pip snorted when he laughed." The tell: a laugh that comes out wrong. Pip doubled over, the kid
    #    behind him doing the mental arithmetic.
    f.shot("18", scene=True, subject="pip", shot="reaction_closeup",
        card="The snort: Pip doubled over laughing, snout up, kid's suspicious face over his shoulder",
        figs={"pip": {"at": [8.4, 0.0, 2.0], "facing": 200, "look": "cam"},
              "kid": {"at": [10.2, 0.0, 2.8], "facing": 220, "look": "pip"}},
        acts={"pip": [{"kind": "bounce", "f": 0, "n": 4, "every": 8, "hop": 0.09},
                      {"kind": "expr", "f": 0, "expr": "happy"},
                      {"kind": "headShake", "f": 12, "len": 22}],
              "kid": [{"kind": "doubleTake", "f": 6, "len": 22}, {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "charm", "block": "gold_block", "heldBy": "pip", "scale": 0.35, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 60], ["end", 56]]}},
        cam=dict(fov=40, fov_to=35, elevation=4, elevation_to=1, azimuth=-22, azimuth_to=-6),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 19 "I thought Pip was just copying me." Suspicion as a pose: arms crossed, eyes narrowed down the
    #    street, the kid deciding his neighbour is a mockery.
    f.shot("19", scene=True, subject="kid", shot="reaction_closeup",
        card="The suspicion: kid with arms crossed, glaring down the lane at Pip, jaw set",
        figs={"kid": {"at": [10.2, 0.0, 2.8], "facing": 220, "look": "cam"},
              "pip": {"at": [8.4, 0.0, 2.0], "facing": 200, "look": "kid"}},
        acts={"kid": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                      {"kind": "expr", "f": 0, "expr": "angry"},
                      {"kind": "headShake", "f": 14, "len": 20}]},
        raw={"sunAim": {"elKeys": [[0, 62], ["end", 58]]}},
        cam=dict(fov=40, fov_to=35, elevation=3, elevation_to=0, azimuth=-30, azimuth_to=-14),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 20 "So I showed him my shade spots." The tour begins: kid leading, pointing, Pip following. A walking
    #    two-shot so the audience learns the geography of the town with him.
    f.shot("20", scene=True, subject="two:kid,pip", shot="two_shot",
        card="The tour starts: kid leading Pip along the shade band, pointing ahead, Pip hurrying to keep up",
        figs={"kid": f.place("kid", [-7.4, 0.0, 1.4], face=[-12.0, 0, 1.0], look="pip", set_name=S, cut=True)
                     | {"walk": {"via": [[-7.4, 0.0, 3.4], [-11.4, 0.0, 3.6]], "frames": [0, 46]}},
              "pip": f.place("pip", [-6.4, 0.0, 1.8], face=[-11.4, 0, 1.0], look="kid", set_name=S, cut=True)
                     | {"walk": {"via": [[-6.4, 0.0, 3.8], [-10.6, 0.0, 3.6]], "frames": [0, 48]}}},
        acts={"kid": [{"kind": "point", "f": 8, "target": [-13.0, 0.4, 0.8], "len": 22},
                      {"kind": "expr", "f": 0, "expr": "neutral"}],
              "pip": [{"kind": "nod", "f": 16, "len": 16}, {"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 62], ["end", 58]]}},
        cam=dict(fov=48, fov_to=42, elevation=8, elevation_to=4, azimuth=-40, azimuth_to=-16),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]}], "open": False})

    # 21 "The bakery wall was my favorite." Spot one, named and framed: the wall in deep shadow, the kid
    #    flattening himself against it with real affection, Pip arriving behind.
    f.shot("21", scene=True, subject=WALL, shot="medium",
        card="Spot one - the bakery wall: kid pressed flat into the cool shadow, patting the bricks",
        figs={"kid": {"at": [-12.4, 0.0, 3.4], "facing": 60, "look": "cam"},
              "pip": {"at": [-10.8, 0.0, 3.6], "facing": -60, "look": "kid"}},
        acts={"kid": [{"kind": "lean", "f": 0, "len": 9999}, {"kind": "expr", "f": 2, "expr": "happy"},
                      {"kind": "present", "f": 14, "len": 20}],
              "pip": [{"kind": "nod", "f": 18, "len": 16}]},
        raw={"sunAim": {"elKeys": [[0, 60], ["end", 56]]}},
        cam=dict(fov=44, fov_to=38, elevation=6, elevation_to=2, azimuth=-44, azimuth_to=-24),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 22 "The big tree kept the coolest shade." Spot two: the tree has to be a physical presence, so the
    #    camera goes wide and low under the canopy, kid standing in the dark circle at its foot.
    f.shot("22", scene=True, subject=TREE, shot="low_angle",
        card="Spot two - the big tree: dark canopy overhead, kid standing in the circle of shade",
        figs={"kid": {"at": [-5.6, 0.0, 0.6], "facing": 60, "look": "cam"},
              "pip": {"at": [-4.0, 0.0, 1.0], "facing": -60, "look": "kid"}},
        acts={"kid": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "expr", "f": 4, "expr": "happy"},
                      {"kind": "armsUp", "f": 20, "len": 20}],
              "pip": [{"kind": "lookUp", "f": 6, "len": 9999}, {"kind": "nod", "f": 22, "len": 16}]},
        raw={"sunAim": {"elKeys": [[0, 64], ["end", 60]]}},
        cam=dict(fov=56, fov_to=50, elevation=-10, elevation_to=-16, azimuth=-40, azimuth_to=-18),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 23 "The old well had shade all day." Spot three: the well's shadow, permanent, and the kid leaning
    #    on the stone rim like it is his living room. The last stop of the tour.
    f.shot("23", scene=True, subject=WELL, shot="medium",
        card="Spot three - the old well: stone rim, permanent shadow, kid leaning on it, Pip beside him",
        figs={"kid": {"at": [0.2, 0.0, 4.2], "facing": 90, "look": "cam"},
              "pip": {"at": [1.8, 0.0, 4.4], "facing": -90, "look": "kid"}},
        acts={"kid": [{"kind": "lean", "f": 0, "len": 9999}, {"kind": "sigh", "f": 16, "len": 20},
                      {"kind": "expr", "f": 4, "expr": "happy"}],
              "pip": [{"kind": "nod", "f": 10, "len": 16}, {"kind": "expr", "f": 0, "expr": "happy"}]},
        raw={"sunAim": {"elKeys": [[0, 66], ["end", 62]]}},
        cam=dict(fov=46, fov_to=40, elevation=8, elevation_to=4, azimuth=-46, azimuth_to=-22),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 24 "Pip nodded at every spot." Agreement, but the beat is "every": three nods at three shadows in one
    #    shot, the two of them walking the route again, in sync.
    f.shot("24", scene=True, subject="two:kid,pip", shot="two_shot",
        card="Every spot: the pair walking the shade route again, Pip nodding at each dark patch",
        figs={"kid": f.place("kid", [-11.0, 0.0, 3.4], face=[-5.0, 0, 1.0], look="pip", set_name=S, cut=True)
                     | {"walk": {"via": [[-11.0, 0.0, 3.4], [-5.6, 0.0, 3.6]], "frames": [0, 50]}},
              "pip": f.place("pip", [-10.2, 0.0, 3.8], face=[-5.0, 0, 0.8], look="kid", set_name=S, cut=True)
                     | {"walk": {"via": [[-10.2, 0.0, 3.8], [-5.0, 0.0, 3.8]], "frames": [0, 52]}}},
        acts={"pip": [{"kind": "nod", "f": 6, "len": 12}, {"kind": "nod", "f": 24, "len": 12},
                      {"kind": "nod", "f": 42, "len": 12}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "neutral"}, {"kind": "nod", "f": 30, "len": 14}]},
        raw={"sunAim": {"elKeys": [[0, 64], ["end", 60]]}},
        cam=dict(fov=48, fov_to=42, elevation=8, elevation_to=4, azimuth=-44, azimuth_to=-10),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]}], "open": False})

    # ================================================== CLIP 3 — the task (25–36)
    # 25 "That noon, Mum called me over." The summons: Mum at the door, arm up, kid dragging his feet
    #    toward her. Blocking shows reluctance without a line.
    f.shot("25", scene=True, subject="two:kid,mum", shot="two_shot",
        card="The summons: Mum waving the kid over, kid approaching slowly with his bucket",
        figs={"kid": {"at": [-11.2, 0.0, 2.6], "facing": -30, "look": "mum"},
              "mum": {"at": [-13.6, 0.0, 1.2], "facing": 40, "look": "kid"}},
        acts={"mum": [{"kind": "wave", "f": 0, "len": 22}, {"kind": "present", "f": 26, "len": 18}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "shuffle", "f": 4, "len": 24}]},
        raw={"sunAim": {"elKeys": [[0, 74], ["end", 70]]}},
        cam=dict(fov=46, fov_to=40, elevation=8, elevation_to=4, azimuth=-32, azimuth_to=-12),
        compose={"see": [{"id": "mum", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 26 "Her shiny gold lunch sat in the sun." The lunch is the object of the errand and the brightest thing
    #    in town: gold on a sunny counter, glare coming off it, the kid's face lit gold.
    f.shot("26", scene=True, subject=[-12.4, 0.9, 1.4], shot="closeup",
        card="The gold lunch: gold block on the sunny counter, glare off it, kid's face glowing with it",
        figs={"kid": {"at": [-10.8, 0.0, 2.2], "facing": -40, "look": [-12.4, 0.9, 1.4]},
              "mum": {"at": [-13.6, 0.0, 2.0], "facing": 60, "look": "kid"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "lookHands", "f": 6, "len": 20},
                      {"kind": "lookUp", "f": 26, "len": 16}],
              "mum": [{"kind": "nod", "f": 10, "len": 14}]},
        props=[{"id": "goldlunch", "block": "gold_block", "at": [-12.5, 1.0, 1.5], "scale": 0.7, "heldBy": None}],
        raw={"sunAim": {"elKeys": [[0, 78], ["end", 76]]}},
        cam=dict(fov=40, fov_to=34, elevation=-8, elevation_to=-2, azimuth=-24, azimuth_to=-2),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 27 "\"Carry it straight across,\" Mum said." A spoken line by a visible mouth, and the ask is insane:
    #    the whole bright square is behind her when she says it.
    f.shot("27", scene=True, subject="two:mum,kid", shot="over_shoulder",
        card="Mum's order: her mouth moving, the sunlit square huge behind her, kid small in frame",
        figs={"mum": {"at": [-13.6, 0.0, 1.4], "facing": 40, "look": "kid"},
              "kid": {"at": [-11.4, 0.0, 2.2], "facing": -40, "look": "mum"}},
        acts={"mum": [{"kind": "present", "f": 0, "len": 26}, {"kind": "point", "f": 28, "len": 20},
                      {"kind": "expr", "f": 0, "expr": "neutral"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "sad"}, {"kind": "headDrop", "f": 22, "len": 22}]},
        speak=["mum"],
        raw={"sunAim": {"elKeys": [[0, 76], ["end", 74]]}},
        cam=dict(fov=42, fov_to=36, elevation=4, elevation_to=1, azimuth=-40, azimuth_to=-16),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 28 "\"Before the noon bell rings.\"" A deadline is a clock in frame: the tower against white sky, the
    #    bell, then the kid's face going up at it.
    # The SUBJECT is the kid, not the tower: a subject sets where the lens stands, and a tower as
    # subject puts the lens 7.4 m up aiming at sky with the kid a speck below. The tower rides in the
    # frame as what he is squinting at (compose.see), which is what the card describes.
    f.shot("28", scene=True, subject={"at": [2.2, 0.0, 2.6], "h": 1.0}, shot="low_angle",
        card="The deadline: clock tower against hard noon sky, bronze bell, kid squinting up at it",
        figs={"kid": {"at": [2.2, 0.0, 2.6], "facing": 60, "look": TOWER}},
        acts={"kid": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "worried"},
                      {"kind": "sigh", "f": 24, "len": 18}]},
        raw={"sunAim": {"elKeys": [[0, 86], ["end", 84]]}},
        # The card needs BOTH the tower and the kid in frame ("kid squinting up at it"), but the
        # tower is 7.4 m up and the kid is on the ground. A wide lens from low behind the kid holds
        # both; the old fov 50 / elevation -14 could only do one, so the fitter chased the kid and
        # left the camera 7.4 m in the air aiming at sky.
        cam=dict(fov=64, fov_to=58, elevation=-8, elevation_to=-3, azimuth=-14, azimuth_to=8),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "tower", "at": TOWER, "f": [4, "end"], "min": 0.1}],
                 "open": False})

    # 29 "I took one step into the sun." One step is one shot: the shade line at his toes, the toe out, the
    #    smoke. The camera looks straight down the edge so the two worlds meet at his foot.
    f.shot("29", scene=True, subject="kid", shot="low_angle",
        card="The step: kid's toe crossing the shadow line onto hot sand, a wisp of smoke off the ear",
        # The step goes +X (toward the sun, -6.6 -> -5.0), so facing is -88, not 88, and `at` must
        # agree with the first key or the body starts 1.2 m from where its own path begins.
        figs={"kid": {"at": [-6.6, 0.0, 1.7], "facing": -88, "look": "cam",
                      "keys": [{"f": 0, "at": [-6.6, 0.0, 1.7]}, {"f": 24, "at": [-5.0, 0.0, 1.7]}]}},
        acts={"kid": [{"kind": "footTest", "f": 0, "len": 22},
                      {"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "expr", "f": 26, "expr": "shock"}]},
        props=[{"id": "sunedge", "block": "sand", "at": [-5.0, 0.0, 1.7], "scale": 0.6, "heldBy": None}],
        raw={"sunAim": {"elKeys": [[0, 88], ["end", 86]]}, "shake": [[24, 0.03, 14]]},
        cam=dict(fov=44, fov_to=38, elevation=-20, elevation_to=-14, azimuth=88, azimuth_to=98),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 30 "My ears smoked. I ran back!" The consequence, in close-up and far too close for comfort: smoke off
    #    both ears, then a scramble backwards into the shadow.
    f.shot("30", scene=True, subject="kid", shot="closeup",
        card="Smoked ears: smoke curling off both ears, kid shrieking, then scrambling back into shadow",
        # z 1.2 rubs the z=0 wall row (stone_bricks at x -7/-5): a 0.3 m body radius still reaches
        # z 0.9, so the shoulder clipped the wall for the whole scramble. z 1.7 clears it.
        figs={"kid": {"at": [-5.0, 0.0, 1.7], "facing": 88, "look": "cam",
                      "keys": [{"f": 0, "at": [-5.0, 0.0, 1.7]},
                               {"f": 12, "at": [-5.8, 0.0, 1.7]},
                               {"f": 30, "at": [-7.4, 0.0, 1.7]}]}},
        acts={"kid": [{"kind": "scream", "f": 0}, {"kind": "panicJump", "f": 16},
                      {"kind": "expr", "f": 24, "expr": "worried"}, {"kind": "headGrab", "f": 32, "len": 16}]},
        props=[{"id": "smoke1", "block": "gray_concrete", "at": [-4.9, 1.4, 1.2], "scale": 0.32, "heldBy": None},
               {"id": "smoke2", "block": "gray_concrete", "at": [-5.3, 1.5, 1.1], "scale": 0.28, "heldBy": None}],
        raw={"sunAim": {"elKeys": [[0, 88], ["end", 86]]}, "shake": [[0, 0.06, 22]]},
        cam=dict(fov=38, fov_to=32, elevation=2, elevation_to=0, azimuth=78, azimuth_to=94),
        compose={"see": [{"id": "kid", "f": [2, "end"]}], "open": False})

    # 31 "Pip watched from the bakery wall." The witness: Pip in the foreground off the action, the humiliated
    #    kid behind him. A real spectator, not a narration aside.
    f.shot("31", scene=True, subject="pip", shot="over_shoulder",
        card="Pip watching: his shoulder in foreground, kid collapsed in the shade behind, saying nothing",
        figs={"pip": {"at": [-11.0, 0.0, 3.6], "facing": 130, "look": "cam"},
              "kid": {"at": [-8.0, 0.0, 2.6], "facing": -60, "look": "pip"}},
        acts={"pip": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "expr", "f": 0, "expr": "neutral"},
                      {"kind": "nod", "f": 22, "len": 18}],
              "kid": [{"kind": "headDrop", "f": 0, "len": 9999}, {"kind": "sigh", "f": 10, "len": 22}]},
        raw={"sunAim": {"elKeys": [[0, 86], ["end", 84]]}},
        cam=dict(fov=46, fov_to=40, elevation=6, elevation_to=2, azimuth=-56, azimuth_to=-38),
        compose={"see": [{"id": "pip", "f": [4, "end"]}, {"id": "kid", "f": [3, "end"]}], "open": False})

    # 32 "Then Pip picked up the gold lunch." The turn: Pip does the impossible errand, quietly. Gold lifted
    #    in his hands, full sun on him, absolutely nothing happening to his skin.
    f.shot("32", scene=True, subject="pip", shot="medium",
        card="Pip takes the lunch: gold block lifted in both hands, full sun on him, kid staring",
        figs={"pip": {"at": [-12.0, 0.0, 2.0], "facing": 150, "look": "cam"},
              "kid": {"at": [-9.4, 0.0, 2.6], "facing": -40, "look": "pip"}},
        acts={"pip": [{"kind": "reach", "f": 0, "target": [-12.4, 0.9, 1.4], "len": 18},
                      {"kind": "lift", "f": 20, "len": 20}, {"kind": "expr", "f": 22, "expr": "happy"}],
              "kid": [{"kind": "doubleTake", "f": 18, "len": 24}, {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "pip", "scale": 0.7, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 86], ["end", 84]]}},
        cam=dict(fov=46, fov_to=40, elevation=6, elevation_to=2, azimuth=-38, azimuth_to=-18),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 33 "Pip crossed the whole sunny square." The proof, in a single wide take: the entire journey across
    #    the open square with the gold, no shade, no hurry. The shot the film has been building toward.
    f.shot("33", scene=True, subject=[-2.0, 1.0, 3.4], shot="wide",
        card="Pip crosses the sun: gold in both hands, walking the open square, kid watching appalled",
        figs={"pip": f.place("pip", [-8.0, 0.0, 3.2], face=[6.0, 0, 3.8], look="cam", set_name=S, cut=True)
                     | {"walk": {"via": [[-8.0, 0.0, 3.2], [5.6, 0.0, 3.8]], "frames": [0, 60]}},
              "kid": {"at": [-6.2, 0.0, 1.4], "facing": -80, "look": "pip"}},
        acts={"pip": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": 30, "len": 18}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"}, {"kind": "headShake", "f": 14, "len": 26}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "pip", "scale": 0.7, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 88], ["end", 86]]}},
        cam=dict(fov=54, fov_to=46, elevation=10, elevation_to=6, azimuth=-38, azimuth_to=-4),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 34 "He did not run. He did not hide." The line is a contrast, so the frame holds him at a walk in
    #    pouring sun while nothing bad happens. Chin up, gold steady, deliberately unhurried.
    f.shot("34", scene=True, subject="pip", shot="three_quarter",
        card="Unbothered: Pip strolling through full sun, gold in hand, chin up, no smoke, no hurry",
        figs={"pip": f.place("pip", [3.4, 0.0, 3.6], face=[-2.0, 0, 3.4], look="cam", set_name=S, cut=True)
                     | {"walk": {"via": [[3.4, 0.0, 3.6], [-1.6, 0.0, 3.4]], "frames": [0, 40]}}},
        acts={"pip": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": 18, "len": 18},
                      {"kind": "thumbsUp", "f": 30, "len": 16}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "pip", "scale": 0.7, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 88], ["end", 86]]}},
        cam=dict(fov=44, fov_to=38, elevation=4, elevation_to=1, azimuth=-8, azimuth_to=10),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 35 "He gave the lunch to Mum." The handover closes the errand: gold passing into her hands, Pip's
    #    little bow, the kid in the corner excluded from his own task.
    f.shot("35", scene=True, subject="two:pip,mum", shot="two_shot",
        card="Handover: gold block passing from Pip's hands to Mum's, Pip bowing, kid watching from shade",
        figs={"pip": {"at": [2.6, 0.0, 2.6], "facing": -30, "look": "mum"},
              "mum": {"at": [1.2, 0.0, 4.2], "facing": 40, "look": "pip"},
              "kid": {"at": [4.4, 0.0, 3.2], "facing": -60, "look": "pip"}},
        acts={"pip": [{"kind": "present", "f": 0, "len": 24}, {"kind": "nod", "f": 26, "len": 16}],
              "mum": [{"kind": "present", "f": 22, "len": 18}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "headDrop", "f": 6, "len": 28}, {"kind": "expr", "f": 0, "expr": "sad"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "mum", "scale": 0.7, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 86], ["end", 84]]}},
        cam=dict(fov=46, fov_to=40, elevation=6, elevation_to=3, azimuth=-44, azimuth_to=-24),
        compose={"see": [{"id": "pip", "f": [4, "end"]}, {"id": "mum", "f": [4, "end"]}], "open": False})

    # 36 "Everyone in the square stared." One wide frame with the whole town turned — that is what "everyone"
    #    means, and it is the emotional centre of the scene.
    f.shot("36", scene=True, subject=[-5.0, 1.3, 3.2], shot="wide",
        card="The whole square turned: every villager frozen mid-task, staring at the villager in the sun",
        figs={"vkid1": {"at": [5.0, 0.0, 3.4], "facing": 240, "look": "pip"},
              "vkid2": {"at": [7.4, 0.0, 4.0], "facing": 240, "look": "pip"},
              "baker": {"at": [9.0, 0.0, 4.0], "facing": 250, "look": "pip"},
              "kid": {"at": [4.4, 0.0, 3.2], "facing": -60, "look": "pip"},
              "pip": {"at": [2.6, 0.0, 2.6], "facing": 30, "look": "cam"}},
        acts={"vkid1": [{"kind": "expr", "f": 0, "expr": "shock"}],
              "vkid2": [{"kind": "expr", "f": 0, "expr": "shock"}, {"kind": "doubleTake", "f": 6, "len": 20}],
              "baker": [{"kind": "expr", "f": 0, "expr": "shock"}, {"kind": "sneeze", "f": 20}],
              "kid": [{"kind": "expr", "f": 0, "expr": "sad"}],
              "pip": [{"kind": "nod", "f": 10, "len": 18}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "pip", "scale": 0.7, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 88], ["end", 86]]}},
        cam=dict(fov=56, fov_to=50, elevation=10, elevation_to=6, azimuth=-20, azimuth_to=6),
        compose={"see": [{"id": "vkid1", "f": [4, "end"]}, {"id": "vkid2", "f": [4, "end"]},
                         {"id": "pip", "f": [4, "end"]}], "open": False})

    # ================================================== CLIP 4 — the bucket lesson (37–44)
    # 37 "Then Pip lifted his bucket high." The idea arrives before the explanation: a bucket raised over
    #    his head, a hard shadow falling on his own face. The kid sees the plan before he hears it.
    f.shot("37", scene=True, subject="pip", shot="medium",
        card="Bucket lifted high: water bucket raised over Pip's head, hard shadow across his face",
        figs={"pip": {"at": [3.2, 0.0, 2.4], "facing": 200, "look": "cam"},
              "kid": {"at": [5.0, 0.0, 2.8], "facing": 250, "look": "pip"}},
        acts={"pip": [{"kind": "lift", "f": 0, "len": 26}, {"kind": "expr", "f": 0, "expr": "happy"},
                      {"kind": "armsUp", "f": 24, "len": 22}],
              "kid": [{"kind": "lookUp", "f": 10, "len": 9999}, {"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 84], ["end", 82]]}, "held": {"pip": [{"f": 0, "item": "water_bucket"}]}},
        cam=dict(fov=46, fov_to=40, elevation=8, elevation_to=4, azimuth=-40, azimuth_to=-22),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 38 "\"Walk under this,\" Pip said." The offer, spoken, with the bucket still up and the shadow
    #    visibly covering both of them. The line is an invitation to a visible shelter.
    f.shot("38", scene=True, subject="two:pip,kid", shot="over_shoulder",
        card="The offer: Pip talking with the bucket overhead, kid half under it, the shadow between them",
        figs={"pip": {"at": [3.2, 0.0, 2.4], "facing": 220, "look": "kid"},
              "kid": {"at": [4.6, 0.0, 4.4], "facing": 210, "look": "pip"}},
        acts={"pip": [{"kind": "present", "f": 0, "len": 24}, {"kind": "nod", "f": 26, "len": 16}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "nod", "f": 20, "len": 14}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        speak=["pip"],
        raw={"sunAim": {"elKeys": [[0, 84], ["end", 82]]}, "held": {"pip": [{"f": 0, "item": "water_bucket"}]}},
        cam=dict(fov=42, fov_to=36, elevation=4, elevation_to=1, azimuth=-46, azimuth_to=-28),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 39 "I took one step into the sun." The same step as 29, same framing, deliberately repeated: the payoff
    #    only works if the audience remembers exactly where he got burned.
    f.shot("39", scene=True, subject="kid", shot="low_angle",
        card="The second step: kid's toe at the shadow edge again - but now a bucket shadow lies over him",
        # Same as shot 29: the step goes +X, so facing is -88 and `at` matches the first key.
        figs={"kid": {"at": [-6.8, 0.0, 2.2], "facing": -88, "look": "cam",
                      "keys": [{"f": 0, "at": [-6.8, 0.0, 2.2]}, {"f": 28, "at": [-5.4, 0.0, 2.2]}]},
              "pip": {"at": [-5.4, 0.0, 1.9], "facing": 90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "peek", "f": 6, "len": 16},
                      {"kind": "expr", "f": 30, "expr": "neutral"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 86], ["end", 84]]}, "held": {"pip": [{"f": 0, "item": "water_bucket"}]}},
        cam=dict(fov=44, fov_to=38, elevation=-18, elevation_to=-12, azimuth=88, azimuth_to=100),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 40 "Water dripped on my ears." The miracle, close and specific: a drip coming off the bucket rim and
    #    landing on the ear, and the ear NOT smoking. The picture is a droplet.
    f.shot("40", scene=True, subject="kid", shot="closeup",
        card="The drip: water running off the rim, one drop landing on the ear, no smoke, no panic",
        figs={"kid": {"at": [-5.4, 0.0, 2.2], "facing": 88, "look": "cam"},
              "pip": {"at": [-5.2, 0.0, 1.4], "facing": 90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}, {"kind": "expr", "f": 16, "expr": "neutral"},
                      {"kind": "expr", "f": 30, "expr": "happy"}, {"kind": "twitch", "f": 20}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 86], ["end", 84]]},
             "items": [{"item": "water_bucket", "from": [-5.2, 2.1, 1.4], "land": [-5.4, 0.7, 2.2], "f": 2, "dur": 40}]},
        cam=dict(fov=36, fov_to=30, elevation=2, elevation_to=0, azimuth=74, azimuth_to=86),
        compose={"see": [{"id": "kid", "f": [2, "end"]}], "open": False})

    # 41 "I crossed the square with Pip." The pair, one bucket, the full square at noon. Wide, because the
    #    distance is the achievement and both of them should be small in the middle of a lot of sun.
    f.shot("41", scene=True, subject=[-2.0, 1.2, 3.4], shot="wide",
        card="Under the bucket: two kids side by side crossing the noon square, one shadow between them",
        figs={"kid": f.place("kid", [-7.4, 0.0, 3.2], face=[5.0, 0, 3.4], look="cam", set_name=S, cut=True)
                     | {"walk": {"via": [[-7.4, 0.0, 3.2], [4.6, 0.0, 3.4]], "frames": [0, 58]}},
              "pip": f.place("pip", [-8.2, 0.0, 2.8], face=[4.6, 0, 2.8], look="kid", set_name=S, cut=True)
                     | {"walk": {"via": [[-8.2, 0.0, 2.8], [4.0, 0.0, 3.0]], "frames": [0, 60]}}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": 32, "len": 18}],
              "pip": [{"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 88], ["end", 86]]}, "held": {"pip": [{"f": 0, "item": "water_bucket"}]}},
        cam=dict(fov=54, fov_to=46, elevation=8, elevation_to=3, azimuth=-30, azimuth_to=0),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]}], "open": False})

    # 42 "Mum clapped by the bakery door." The authority who said it was impossible is now applauding from
    #    the shade. Her hands are the subject; her face sells the approval.
    f.shot("42", scene=True, subject=[-13.0, 1.4, 0.6], shot="medium",
        card="Mum clapping: hands together in the bakery doorway, proud, watching the two kids cross",
        figs={"mum": {"at": [-13.0, 0.0, 3.6], "facing": 30, "look": "cam"}},
        acts={"mum": [{"kind": "armsUp", "f": 0, "len": 9999},
                      {"kind": "bounce", "f": 2, "n": 5, "every": 9, "hop": 0.1},
                      {"kind": "expr", "f": 0, "expr": "happy_tears"},
                      {"kind": "nod", "f": 28, "len": 18}]},
        raw={"sunAim": {"elKeys": [[0, 86], ["end", 84]]}},
        cam=dict(fov=44, fov_to=38, elevation=6, elevation_to=3, azimuth=-36, azimuth_to=-18),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 43 "The baker and the kids cheered." The town joins in: toddlers jumping, the baker with flour on his
    #    hands going up too. A crowd with real faces and real bodies.
    f.shot("43", scene=True, subject=[-4.0, 1.3, 3.0], shot="wide",
        card="The cheer: toddlers jumping, baker's hands in the air, the square finally on the kid's side",
        figs={"vkid1": {"at": [-2.0, 0.0, 2.8], "facing": -88, "look": "cam"},
              "vkid2": {"at": [1.0, 0.0, 3.6], "facing": -88, "look": "cam"},
              "baker": {"at": [-9.4, 0.0, 2.2], "facing": 60, "look": "cam"},
              "kid": {"at": [-5.0, 0.0, 3.0], "facing": 30, "look": "cam"},
              "pip": {"at": [-5.8, 0.0, 2.4], "facing": 30, "look": "cam"}},
        acts={"vkid1": [{"kind": "armsUp", "f": 0, "len": 9999}, {"kind": "bounce", "f": 0, "n": 5, "every": 8, "hop": 0.18}],
              "vkid2": [{"kind": "armsUp", "f": 4, "len": 9999}, {"kind": "bounce", "f": 6, "n": 4, "every": 8, "hop": 0.18}],
              "baker": [{"kind": "armsUp", "f": 0, "len": 9999}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "wave", "f": 10, "len": 20}],
              "pip": [{"kind": "expr", "f": 0, "expr": "happy"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 86], ["end", 84]]}},
        cam=dict(fov=54, fov_to=48, elevation=10, elevation_to=6, azimuth=-24, azimuth_to=4),
        compose={"see": [{"id": "vkid1", "f": [4, "end"]}, {"id": "vkid2", "f": [4, "end"]},
                         {"id": "baker", "f": [4, "end"]}], "open": False})

    # 44 "Pip laughed. His snort echoed!" The callback: the snort that sounded wrong at 18 now sounds like
    #    home. Same framing family as 18, but this time the kid is laughing with him, not staring.
    f.shot("44", scene=True, subject="two:pip,kid", shot="two_shot",
        card="The shared snort: both kids doubled over laughing, Pip's snort loud, kid copying it badly",
        figs={"pip": {"at": [2.4, 0.0, 2.6], "facing": 220, "look": "kid"},
              "kid": {"at": [0.8, 0.0, 3.0], "facing": 200, "look": "pip"}},
        acts={"pip": [{"kind": "bounce", "f": 0, "n": 5, "every": 8, "hop": 0.1}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "bounce", "f": 6, "n": 4, "every": 8, "hop": 0.1}, {"kind": "expr", "f": 4, "expr": "happy"}]},
        props=[{"id": "charm", "block": "gold_block", "heldBy": "pip", "scale": 0.35, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 84], ["end", 82]]}},
        cam=dict(fov=44, fov_to=38, elevation=6, elevation_to=2, azimuth=-48, azimuth_to=-26),
        compose={"see": [{"id": "pip", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # ================================================== CLIP 5 — the reveal (45–50)
    # 45 "Then I asked Pip one question." A question needs a face asking it: kid stepping in, uncertain,
    #    Pip's shoulder in the foreground so we are on the answer's side.
    f.shot("45", scene=True, subject="kid", shot="over_shoulder",
        card="The question: kid leaning in, Pip's shoulder in the foreground, afternoon light going gold",
        figs={"kid": {"at": [9.0, 0.0, 4.2], "facing": 240, "look": "pip"},
              "pip": {"at": [10.6, 0.0, 3.8], "facing": 260, "look": "kid"}},
        acts={"kid": [{"kind": "reach", "f": 6, "target": [10.2, 1.0, 3.9], "len": 18},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "pip": [{"kind": "expr", "f": 0, "expr": "neutral"}]},
        raw={"sunAim": {"elKeys": [[0, 54], ["end", 50]]}},
        cam=dict(fov=44, fov_to=38, elevation=6, elevation_to=3, azimuth=-56, azimuth_to=-30),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 46 "\"Why do you carry all that stuff?\"" The actual question, spoken, with bucket and charm both in
    #    frame so "all that stuff" is visible while it is said.
    f.shot("46", scene=True, subject="two:kid,pip", shot="over_shoulder",
        card="The actual question: kid's mouth moving, gesturing at bucket and charm, Pip listening",
        figs={"kid": {"at": [9.0, 0.0, 4.2], "facing": 240, "look": "pip"},
              "pip": {"at": [10.6, 0.0, 3.8], "facing": 260, "look": "kid"}},
        acts={"kid": [{"kind": "present", "f": 0, "len": 26},
                      {"kind": "point", "f": 14, "target": [10.6, 1.0, 3.8], "len": 18},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "pip": [{"kind": "nod", "f": 22, "len": 14}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None},
               {"id": "charm", "block": "gold_block", "heldBy": "pip", "scale": 0.35, "at": None}],
        speak=["kid"],
        raw={"sunAim": {"elKeys": [[0, 52], ["end", 48]]}},
        cam=dict(fov=38, fov_to=33, elevation=4, elevation_to=1, azimuth=-66, azimuth_to=-44),
        compose={"see": [{"id": "kid", "f": [3, "end"]}], "open": False})

    # 47 "Pip pointed at his bucket and charm." He answers by pointing: the props, named by his hand, and the
    #    camera tracks across them so the answer is a picture of two objects.
    f.shot("47", scene=True, subject="pip", shot="medium",
        card="The answer: Pip's hand on the bucket, then on the charm, both catching the low sun",
        figs={"pip": {"at": [2.4, 0.0, 2.6], "facing": 220, "look": "kid"},
              "kid": {"at": [0.8, 0.0, 3.0], "facing": 200, "look": "pip"}},
        acts={"pip": [{"kind": "point", "f": 2, "target": [7.2, 0.9, 3.4], "len": 18},
                      {"kind": "patChest", "f": 22, "len": 20},
                      {"kind": "expr", "f": 0, "expr": "neutral"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None},
               {"id": "charm", "block": "gold_block", "heldBy": "pip", "scale": 0.35, "at": None}],
        raw={"sunAim": {"elKeys": [[0, 48], ["end", 44]]}},
        cam=dict(fov=42, fov_to=36, elevation=4, elevation_to=1, azimuth=-70, azimuth_to=-48),
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 48 "\"The bucket. The shady side. The charm. The snort.\"" Four things, one shot, the list IS the
    #    montage: his hand lands on each as he says it. This is the film's thesis in a single line.
    f.shot("48", scene=True, subject=[4.2, 1.2, 4.0], shot="closeup",
        card="The list: bucket, shade, gold charm, and a wide grinning snort, each one touched as it is named",
        figs={"pip": {"at": [-4.2, 0.0, 1.6], "facing": 220, "look": "kid"},
              "kid": {"at": [-5.8, 0.0, 2.0], "facing": 200, "look": "pip"}},
        acts={"pip": [{"kind": "point", "f": 0, "target": [7.2, 0.9, 3.4], "len": 10},
                      {"kind": "patChest", "f": 18, "len": 10},
                      {"kind": "bounce", "f": 30, "n": 3, "every": 8, "hop": 0.07},
                      {"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "nod", "f": 8, "len": 9999}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None},
               {"id": "charm", "block": "gold_block", "heldBy": "pip", "scale": 0.35, "at": None}],
        speak=["pip"],
        raw={"sunAim": {"elKeys": [[0, 44], ["end", 40]]}},
        cam=dict(fov=40, fov_to=34, elevation=4, elevation_to=1, azimuth=-74, azimuth_to=-52),
        compose={"see": [{"id": "pip", "f": [3, "end"]}], "open": False})

    # 49 "\"I trained for the noon market job,\" Pip said." The confession, face to face: he practised for
    #    this, he was not showing off. Close enough to see him mean it.
    f.shot("49", scene=True, subject="two:pip,kid", shot="over_shoulder",
        card="The confession: Pip's mouth moving, charm on his chest, no joke anywhere in his face",
        figs={"pip": {"at": [-4.2, 0.0, 1.6], "facing": 220, "look": "kid"},
              "kid": {"at": [-5.8, 0.0, 2.0], "facing": 200, "look": "pip"}},
        acts={"pip": [{"kind": "present", "f": 0, "len": 26}, {"kind": "nod", "f": 28, "len": 16},
                      {"kind": "expr", "f": 0, "expr": "neutral"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "charm", "block": "gold_block", "heldBy": "pip", "scale": 0.35, "at": None}],
        speak=["pip"],
        raw={"sunAim": {"elKeys": [[0, 40], ["end", 36]]}},
        cam=dict(fov=38, fov_to=33, elevation=4, elevation_to=1, azimuth=-66, azimuth_to=-44),
        compose={"see": [{"id": "pip", "f": [3, "end"]}], "open": False})

    # 50 "\"Piglin kids faint in the sun. I carry water.\"" The reason, stated flat: this was never a game.
    #    The kid stops moving entirely. Hold the silence on his face.
    f.shot("50", scene=True, subject="two:pip,kid", shot="over_shoulder",
        card="The reason: Pip talking plainly, bucket between them, kid's face going completely still",
        figs={"pip": {"at": [7.0, 0.0, 3.4], "facing": 220, "look": "kid"},
              "kid": {"at": [5.4, 0.0, 3.8], "facing": 200, "look": "pip"}},
        acts={"pip": [{"kind": "present", "f": 0, "len": 24}, {"kind": "lift", "f": 26, "len": 18},
                      {"kind": "expr", "f": 0, "expr": "neutral"}],
              "kid": [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "headDrop", "f": 24, "len": 9999}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        speak=["pip"],
        raw={"sunAim": {"elKeys": [[0, 34], ["end", 30]]}},
        cam=dict(fov=40, fov_to=34, elevation=3, elevation_to=0, azimuth=-60, azimuth_to=-38),
        compose={"see": [{"id": "pip", "f": [3, "end"]}], "open": False})

    # ================================================== CLIP 6 — ending (51–55)
    # 51 "Now Pip walks on the sunny side." The new normal as a reversal: Pip deliberately in the light with
    #    the bucket, the kid in the shade beside him, both talking. Together, different, fine.
    f.shot("51", scene=True, subject=[-6.0, 1.2, 2.8], shot="wide",
        card="The reversal: Pip strolling the bright sand, kid walking the shadow strip, both chatting",
        figs={"pip": f.place("pip", [-9.4, 0.0, 3.4], face=[-2.0, 0, 3.8], look="kid", set_name=S, cut=True)
                     | {"walk": {"via": [[-9.4, 0.0, 3.4], [-2.6, 0.0, 3.8]], "frames": [0, 56]}},
              "kid": f.place("kid", [-10.4, 0.0, 3.6], face=[-3.0, 0, 1.2], look="pip", set_name=S, cut=True)
                     | {"walk": {"via": [[-10.4, 0.0, 3.6], [-3.6, 0.0, 1.2]], "frames": [0, 58]}}},
        acts={"pip": [{"kind": "expr", "f": 0, "expr": "happy"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": 24, "len": 16}]},
        props=[{"id": "pipbucket", "item": "water_bucket", "heldBy": "pip", "at": None}],
        raw={"sunAim": {"elKeys": [[0, 46], ["end", 42]]}},
        cam=dict(fov=52, fov_to=45, elevation=8, elevation_to=4, azimuth=-28, azimuth_to=2),
        compose={"see": [{"id": "pip", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 52 "I still dash from shade to shade." Honesty: the kid has not changed, and that is the point. Same
    #    grammar as 05 and 10 — the film's own visual rhyme, now as a habit we love him for.
    f.shot("52", scene=True, subject="kid", shot="follow_rear",
        card="Still dashing: kid sprinting the shadow strip exactly as in the opening, old habits, same fear",
        figs={"kid": f.place("kid", [-9.0, 0.0, 1.2], face=[-13.0, 0, 1.4], look="cam", set_name=S, cut=True,
                             gait="run") | {"gait": "run",
                                            "walk": {"via": [[-9.0, 0.0, 3.4], [-12.8, 0.0, 3.6]],
                                                     "frames": [0, 32]}}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"sunAim": {"elKeys": [[0, 40], ["end", 36]]}},
        cam=dict(fov=52, fov_to=46, elevation=4, elevation_to=1, azimuth=158, azimuth_to=170),
        compose={"see": [{"id": "kid", "f": [2, "end"]}], "open": False})

    # 53 "But now my best friend dashes too." The friend joins the ritual: two kids running the shade line in
    #    a row, a tiny procession. This is the emotional payoff of the entire film.
    f.shot("53", cut=True, subject=[-9.0, 1.0, 1.4], shot="wide",
        card="Both dashing: two kids running the shade line one behind the other, laughing",
        # The card says "one behind the other", so they must START in a line on the same lane and
        # hold it. They used to come from x -12.8 and x -2.6 (10 m apart) and converge only at the
        # last frame, so for most of the shot one of them was off screen and the two-shot never read.
        # place() first: walk() starts from the actor's remembered position (shot 52), so both kids
        # would still enter from 10 m apart and only meet at the last frame. A cut lets us stage
        # them on the lane immediately, which is what "one behind the other" means.
        figs={"kid": {**f.place("kid", [-6.2, 0.0, 2.4], look="cam", cut=True),
                      "walk": {"via": [[-6.2, 0.0, 2.4], [-4.4, 0.0, 2.2]], "start": 0, "speed": 0.039},
                      "gait": "run"},
              "pip": {**f.place("pip", [-7.0, 0.0, 3.4], look="kid", cut=True),
                      "walk": {"via": [[-7.0, 0.0, 3.4], [-5.2, 0.0, 3.2]], "start": 0, "speed": 0.039},
                      "gait": "run"}},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "happy"}],
              "pip": [{"kind": "expr", "f": 0, "expr": "happy"}]},
        raw={"sunAim": {"elKeys": [[0, 34], ["end", 30]]}},
        cam=dict(fov=52, fov_to=45, elevation=6, elevation_to=2, azimuth=-26, azimuth_to=-4),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]}], "open": False})

    # 54 "At dusk, we hung the bucket by the tree." Night, the object retired: bucket on a branch of the shade
    #    tree, both kids reaching up. A quiet ceremony, and the end of the bucket's working life.
    f.shot("54", set_name=D, scene=True, subject=[-5.0, 1.8, 0.0], shot="medium",
        card="Hanging the bucket: dusk, the old shade tree, bucket on a branch, two kids reaching up",
        figs={"kid": {"at": [-5.8, 0.0, 0.9], "facing": 40, "look": "cam"},
              "pip": {"at": [-4.2, 0.0, 3.6], "facing": 135, "look": "cam"}},
        acts={"kid": [{"kind": "lift", "f": 4, "len": 26}, {"kind": "expr", "f": 0, "expr": "happy"}],
              "pip": [{"kind": "reach", "f": 10, "target": [-5.0, 1.9, 0.0], "len": 24},
                      {"kind": "nod", "f": 34, "len": 16}]},
        props=[{"id": "bucket", "item": "water_bucket", "heldBy": "kid", "at": None}],
        raw={"held": {"kid": [{"f": 0, "item": "bucket"}]}, "sunAim": {"elKeys": [[0, 6], ["end", 2]]}},
        cam=dict(fov=44, fov_to=38, elevation=6, elevation_to=2, azimuth=-40, azimuth_to=-16),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]}], "open": False})

    # 55 "Pip's gold charm flashed all the way home." The last image pays off the first: gold catching the
    #    torchlight, two small friends walking home, the frame closing on the charm.
    f.shot("55", set_name=D, subject="two:kid,pip", shot="two_shot",
        card="The last flash: gold charm swinging between two kids walking home, lamps coming on in the dusk",
        figs={"kid": f.walk("kid", [-3.0, 0.0, 3.2], frames=56, look="pip"),
              "pip": f.walk("pip", [-3.8, 0.0, 2.6], frames=56, look="kid")},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "happy"}],
              "pip": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "nod", "f": 24, "len": 18}]},
        props=[{"id": "charm", "block": "gold_block", "heldBy": "pip", "scale": 0.35, "at": None}],
        raw={"fadeBlack": [[48, 1.0]], "sunAim": {"elKeys": [[0, 4], ["end", 2]]}},
        cam=dict(fov=42, fov_to=33, elevation=4, elevation_to=1, azimuth=-44, azimuth_to=-22),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]},
                         {"id": "charm", "f": [12, "end"], "min": 0.2}], "open": False})
    return f


def main() -> None:
    f = build(PROJ)
    f.write(PROJ)
    # Placement nudges: the builder asked for a spot where a body clips the floor or a neighbour
    # block, and Film.place() moved it to legal ground. Printed so a director can see them instead
    # of reading them off a gate failure later.
    nudges = getattr(f, "_nudges", [])
    if nudges:
        print(f"placement nudges ({len(nudges)}):")
        for n in nudges:
            print("  -", n)


if __name__ == "__main__":
    main()
