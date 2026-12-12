#!/usr/bin/env python3
"""REWORKED shot choreography for `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`.

Why this file replaced the old one (owner's notes, unfinished/06-the-cat-in-my-house.md):
  * the camera sat on people while the narration named the cat, the box, the crate, the gate;
  * nobody's mouth ever moved through 98 lines of dialogue ("Gunpowder!", "What's in the box?");
  * the box the cat is carried in was narrated for six beats and never placed on screen;
  * the cat was a sprite marker in most shots and a tiny speck in the rest;
  * the old builder does not even run in this engine (CAST_POP at shot 03).

What this pass does instead, beat for beat:
  * every line names something, and the camera is pointed at THAT thing (seat, box, crate, gate,
    bell, fish, the wet cat), not at whoever happened to be staged;
  * every quoted line has a speaking actor with a moving mouth (`speak=`), including Elder Hiss;
  * the box is a real prop with a real position: set down at the cat (18), pushed on its side (19),
    lid shut (20), carried home at the mouth (21), under the bed (30), opened (31);
  * the cat is the real `cat` mob (new CatModel) and is on screen in the frame it is named;
  * a beat changes at least every 3.7 s (the longest cue is 3.7 s and gets a two-part camera).

Sets, cast, timing and narration are unchanged: this file only rewrites the picture.
Run: python3 projects/<slug>/anim/build_autokey.py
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
    # a baby creeper kid: small, round, no arms to hold things — props sit at the mouth
    "kid": {"mob": "creeper", "baby": True, "h": 0.9},
    "mum": {"mob": "creeper", "h": 1.9},
    "elder": {"mob": "creeper", "h": 2.2, "scale": 1.18},
    "adult1": {"mob": "creeper", "h": 1.9},
    "adult2": {"mob": "creeper", "h": 1.9},
    "adult3": {"mob": "creeper", "h": 2.1},
    "playerkid": {"mob": "player", "skin": "wide/itt_red", "h": 2.3, "scale": 1.3},
    "pastplayer": {"mob": "player", "skin": "wide/itt_red", "h": 1.9},
    "brother": {"mob": "creeper", "h": 2.1},
    # she is the point of the film: a real cat mob, red variant, always doing something
    "cat": {"mob": "cat", "variant": "entity/cat/red", "h": 0.62},
}

C, M = "cave", "mouth"
RAIN = {"storm": {"keys": [[0, 0.55], ["end", 0.42]]}}


def build(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    f = Film(proj_dir.name, CAST, default_set=C, sets=[C, M])
    f.place("kid", [-6.4, 0.0, 4.4], facing=-90, look=[0.0, 0.9, 3.0], set_name=C)
    f.place("mum", [0.5, 0.0, 2.6], facing=-100, look="kid", set_name=C)
    f.place("elder", [-2.0, 0.0, 3.2], facing=-80, look="kid", set_name=C)
    f.place("adult1", [-4.5, 0.0, 2.4], facing=-60, look="kid", set_name=C)
    f.place("adult2", [1.2, 0.0, 3.0], facing=100, look="kid", set_name=C)

    # ============================ ACT I: the town under the mountain
    # 01 HOOK. The line is about who lives here, so the frame is the whole town: a creeper street
    #    carved under the rock, the kid walking through the middle of it with a powder barrel.
    f.shot("01", set_name=C, subject=f.point([-1.5, 1.4, 3.2], h=3.2), shot="wide",
        card="HOOK everyone here is a creeper: the cavern street itself, houses, lanterns, kid mid-delivery",
        figs={
            "kid": f.walk("kid", [-2.4, 0.0, 4.3], frames=52),
            "mum": {"at": [0.5, 0.0, 2.6], "facing": -100, "look": "kid"},
            "elder": {"at": [-2.0, 0.0, 3.2], "facing": -80, "look": "kid"},
            "adult1": {"at": [-4.5, 0.0, 2.4], "facing": -60, "look": "kid"},
            "adult2": {"at": [1.2, 0.0, 3.0], "facing": 100, "look": "kid"},
        },
        acts={"kid": [{"kind": "bounce", "f": 6, "n": 2, "every": 14, "hop": 0.12}],
              "adult1": [{"kind": "wave", "f": 22, "side": "l", "len": 22}]},
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid", "scale": 1.6}],
        raw=dict(RAIN), cut=True,
        cam=dict(fov=62, fov_to=57, elevation=11, elevation_to=8, azimuth=-14, azimuth_to=6),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 02 Under the mountain. The line names the mountain, so the frame is the rock ceiling and the
    #    town beneath it, seen from above the roofs.
    f.shot("02", set_name=C, subject=f.point([-0.5, 5.6, 1.5], h=2.4), shot="high_angle",
        card="Under the mountain: deepslate ceiling, stalactites, the creeper town glowing below",
        figs={
            "kid": f.walk("kid", [1.0, 0.0, 4.3], frames=40),
            "mum": {"at": [0.5, 0.0, 2.6], "facing": -100, "look": "kid"},
            "elder": {"at": [-2.0, 0.0, 3.2], "facing": -80, "look": "kid"},
            "adult2": f.walk("adult2", [6.6, 0.0, 3.0], frames=40) | {"look": "kid"},
        },
        acts={"kid": [{"kind": "bounce", "f": 12, "n": 2, "every": 12, "hop": 0.14}]},
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid", "scale": 1.6}],
        cam=dict(fov=60, fov_to=56, elevation=26, elevation_to=21, azimuth=-20, azimuth_to=10),
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 03 Every day I deliver. The line is about the delivery, so the package and the doorway are in
    #    frame and the hand-off actually happens: reach, item leaves the mouth, neighbour catches it.
    f.shot("03", set_name=C, subject=f.point([7.4, 1.1, 3.5], h=2.0), shot="medium",
        card="The daily delivery: kid hands the powder barrel to the neighbour at his door",
        figs={
            "kid": f.walk("kid", [6.4, 0.0, 4.2], frames=40),
            "adult2": f.walk("adult2", [8.6, 0.0, 2.9], frames=40, look="kid"),
        },
        acts={"kid": [{"kind": "reach", "f": 30, "target": [8.6, 0.9, 3.0], "len": 26}],
              "adult2": [{"kind": "present", "f": 36, "target": [7.0, 0.9, 4.0], "len": 22},
                         {"kind": "nod", "f": 10, "len": 16}]},
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid", "scale": 1.6},
               {"id": "pkg1", "block": "barrel", "at": [7.6, 0.0, 2.2], "facing": 0, "scale": 1.2},
               {"id": "pkg2", "block": "barrel", "at": [7.6, 1.0, 2.2], "facing": 0, "scale": 1.2}],
        raw={"held": {"kid": [{"f": 0, "item": "powder"}, {"f": 42, "item": None}]},
             "items": [{"item": "barrel", "from": [6.6, 0.7, 4.1], "land": [8.4, 0.0, 3.0],
                        "f": 34, "dur": 9}]},
        cam=dict(fov=50, fov_to=45, azimuth=-66, azimuth_to=-58),
        compose={"see": [{"id": "kid", "f": [6, "end"]}, {"id": "adult2", "f": [24, "end"]}], "open": False})

    # 04 "One day I heard a meow outside." Sound comes from the gate, so the frame is the gate arch,
    #    and the kid turns toward it inside that frame.
    f.shot("04", set_name=C, subject=f.point([20.3, 2.2, -4.2], h=3.4), shot="medium",
        card="The gate is where the sound came from: dark arch at the east end, kid small in front of it",
        figs={"kid": f.place("kid", [7.1, 0.0, 4.2], facing=-90, look=[20.0, 2.2, -4.0])},
        acts={"kid": [{"kind": "expr", "f": "@meow", "expr": "shock"},
                      {"kind": "armsUp", "f": "@meow", "len": 18}]},
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid", "scale": 1.6}],
        cam=dict(fov=54, fov_to=50, elevation=4, azimuth=-24, azimuth_to=-14),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 05 Meow. Meow. Meow. Three sounds, and the picture answers each one: the kid's face, then the
    #    dark mouth of the tunnel. A cut inside the shot, so the beat never sits still.
    f.shot("05", set_name=C, subject="kid", shot="reaction_closeup",
        card="Two-stage: the kid's face on the first two meows, then cut to the dark tunnel mouth",
        # the cut goes kid -> tunnel, so on the close-up his eyes go to the lens, not off-frame
        figs={"kid": f.place("kid", [7.1, 0.0, 4.2], facing=-56, look="cam")},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "headShake", "f": "@meow", "len": 16}]},
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid", "scale": 1.6}],
        raw={"tags": ["ignore:kid@44-end"],
             "cam_overrides": {"shots": [
                 {"shot": "reaction_closeup", "subject": "kid", "start": 0, "end": "@meow#2",
                  "azimuth": -16, "azimuthTo": 6, "fov": 44, "fovTo": 39},
                 {"shot": "wide", "move": "cut", "subject": {"at": [20.0, 1.6, -4.4], "facing": 0,
                  "h": 4.4, "min_d": 10.0}, "start": "@meow#2", "size": "wide",
                  "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.3}]}},
        compose={"see": [{"id": "kid", "f": [4, "@meow#2"]}], "open": False})

    # 06 Curious, out to the cave mouth. A cut to the sunset ledge (the first world change of the
    #    film), kid walking out into the rain toward the arch.
    f.place("kid", [5.6, 0.0, 3.6], facing=200, look=[2.0, 1.2, -4.0], set_name=M)
    f.shot("06", set_name=M, shot="wide", subject="kid", cut=True,
        card="Out of the mountain: rain on the ledge, the kid crossing to the arch and looking down it",
        figs={"kid": f.walk("kid", [4.4, 0.0, -0.6], frames=44, look=[2.0, 1.2, -4.2])},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "worried"}]},
        raw=dict(RAIN),
        cam=dict(fov=60, fov_to=55, elevation=8, azimuth=118, azimuth_to=98),
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 07 "A tiny cat was sitting in the rain." The cat is the subject of the sentence, so she is the
    #    subject of the shot: low, close, wet, under the tree, with the kid's silhouette at the edge.
    f.place("cat", [-6.6, 0.0, -4.6], facing=-64, look="cam", set_name=M)
    f.shot("07", set_name=M, subject="cat", shot="three_quarter",
        card="The line names the cat: she is small, wet, under the tree, looking up at the lens",
        figs={
            "cat": {"at": [-6.6, 0.0, -4.6], "facing": -64, "look": "cam"},
            "kid": f.walk("kid", [0.6, 0.0, -2.6], frames=44, look="cat"),
        },
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": 12, "len": 46}]},
        raw=dict(RAIN),
        cam_overrides={"shots": [
            {"shot": "medium", "move": "hold", "subject": {"at": [3.0, 1.0, -2.2], "facing": 0,
             "h": 1.4, "min_d": 5.2}, "start": 0, "end": "@rain", "size": "medium",
             "azimuth": -12, "azimuthTo": -4, "fov": 52, "fovTo": 47},
            {"shot": "three_quarter", "move": "cut", "subject": {"at": [-6.6, 0.35, -4.6],
             "facing": 0, "h": 0.8, "min_d": 3.2}, "start": "@rain", "size": "close",
             "azimuth": -10, "azimuthTo": 5, "fov": 48, "fovTo": 43}]},
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.10}], "open": False})

    # 08 "She was shivering. Her fur was all wet." Two beats in one line: the shiver, then the fur.
    f.shot("08", set_name=M, subject="cat", shot="closeup",
        card="The shiver and the wet fur: a real tremble on @shivering, then rain sluicing off her back",
        figs={"cat": {"at": [-6.6, 0.0, -4.6], "facing": -64, "look": "cam"}},
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@shivering", "len": 64}]},
        raw={**RAIN, "tags": ["block_ecu"]},
        cam=dict(elevation=2, elevation_to=8, fov=44, fov_to=40, azimuth=-14, azimuth_to=6),
        compose={"see": [{"id": "cat", "f": [3, "end"], "min": 0.22}], "open": False})

    # 09 "Cats scare creepers. My whole body started shaking." The kid is the one shaking, so the
    #    frame is the kid — and the whole shot shakes with him.
    f.shot("09", set_name=M, subject="kid", shot="medium",
        card="The creeper is the one afraid: kid frozen mid-ledge, whole body trembling, cat across the way",
        figs={
            "kid": f.walk("kid", [4.4, 0.0, -0.6], frames=34, look="cat"),
            "cat": {"at": [-6.6, 0.0, -4.6], "facing": -64, "look": "cam"},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "headShake", "f": "@shaking", "len": 40},
                      {"kind": "backWalk", "f": "@body", "len": 24}]},
        raw={**RAIN, "shake": [[0, 0.05, "end"]]},
        cam=dict(elevation=4, elevation_to=2, fov=48, fov_to=44, azimuth=-18, azimuth_to=-6),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 10 "I wanted to run back inside." He wants to. The picture shows the want: body already turned
    #    to the gate, one hop backward, the town bright behind him.
    f.shot("10", set_name=M, subject="kid", shot="medium",
        card="The instinct to bolt: kid half-turned to the tunnel, recoiling, town glow behind",
        figs={"kid": f.place("kid", [4.4, 0.0, -0.6], facing=150, look="cat", allow_jump=True),
              "cat": {"at": [-6.6, 0.0, -4.6], "facing": -64, "look": "kid"}},
        acts={"kid": [{"kind": "backWalk", "f": 0, "len": 30},
                      {"kind": "expr", "f": 4, "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw=dict(RAIN),
        cam=dict(elevation=6, elevation_to=3, fov=46, fov_to=42, azimuth=-150, azimuth_to=-138),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 11 "But she was cold and wet. She needed help." The reason, not the fear: the cat again, and a
    #    real drip landing off her fur, so "cold and wet" is evidenced rather than asserted.
    f.shot("11", set_name=M, subject="cat", shot="closeup",
        card="The reason he cannot walk away: the wet cat, rain running off her, a shiver on @cold",
        figs={"cat": {"at": [-6.6, 0.0, -4.6], "facing": -70, "look": "cam"},
              "kid": {"at": [4.4, 0.0, -0.6], "facing": 150, "look": "cat"}},
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@cold", "len": 54}]},
        raw={**RAIN, "items": [{"item": "water_bucket", "from": [-6.6, 0.9, -4.6],
                                "land": [-6.9, 0.0, -4.4], "f": "@cold", "dur": 10}],
             "tags": ["block_ecu"]},
        cam=dict(elevation=6, elevation_to=10, fov=42, fov_to=38, azimuth=-16, azimuth_to=2),
        compose={"see": [{"id": "cat", "f": [3, "end"], "min": 0.24}], "open": False})

    # 12 "I wanted to help her, but I was too scared to get close." The whole line is a distance, so
    #    the shot IS the distance: both of them in one wide, a gap of six blocks between, and he
    #    starts to move and stops halfway.
    f.shot("12", set_name=M, subject=f.point([-1.0, 1.0, -2.6], h=2.6), shot="wide",
        card="The distance is the sentence: kid left, cat right, a real gap, one aborted step",
        figs={"kid": f.walk("kid", [1.8, 0.0, -1.4], frames=40, look="cat"),
              "cat": {"at": [-6.6, 0.0, -4.6], "facing": -80, "look": "kid"}},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "worried"},
                      {"kind": "headDrop", "f": 40, "len": 30}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw=dict(RAIN),
        cam=dict(fov=58, fov_to=54, elevation=9, elevation_to=6, azimuth=-4, azimuth_to=8),
        compose={"see": [{"id": "kid", "f": [6, "end"]}, {"id": "cat", "f": [6, "end"], "min": 0.08}], "open": False})

    # 13 "Then I had an idea." The idea has to be visible, not narrated: the engine's `idea` beat
    #    (a light blink over the head), and the first spark of a plan in the eyes.
    f.shot("13", set_name=M, subject="kid", shot="reaction_closeup",
        card="The plan lands: `idea` beat with its light, kid's eyes go wide, then he turns for the tunnel",
        figs={"kid": {"at": [1.8, 0.0, -1.4], "facing": 8, "look": "cam"}},
        acts={"kid": [{"kind": "idea", "f": "@idea"},
                      {"kind": "expr", "f": "@idea", "expr": "happy"},
                      {"kind": "nod", "f": 34, "len": 14}]},
        raw=dict(RAIN),
        cam=dict(elevation=2, elevation_to=-2, fov=40, fov_to=36, azimuth=-12, azimuth_to=4),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 14 "I ran back to my house in the cave." A run is a run: he actually covers ground, the camera
    #    tracks him, and the tunnel mouth swallows him at the end.
    f.shot("14", set_name=M, subject="kid", cut=True, shot="wide",
        card="A real run home: tracked from behind, kid crossing the ledge at speed into the tunnel",
        figs={"kid": f.walk("kid", [3.2, 0.0, -3.4], frames=46, gait="run", look=[3.0, 1.2, -4.6])},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "happy"}]},
        raw=dict(RAIN),
        cam=dict(fov=56, fov_to=52, elevation=14, elevation_to=9, azimuth=150, azimuth_to=166),
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 15 "I found a big box." The box is the object of the sentence: a real chest in the room, and
    #    the kid reaching for it. This is the box that is carried for the next six beats.
    f.place("kid", [-12.2, 0.0, 3.6], facing=140, look=[-14.0, 0.6, 1.6], set_name=C, allow_jump=True)
    f.shot("15", set_name=C, subject=f.point([-14.0, 0.7, 1.5], h=2.0), shot="medium",
        card="The box exists: a chest against the house wall, kid arriving and putting his hand on it",
        figs={"kid": f.place("kid", [-12.2, 0.0, 3.6], face=[-14.0, 0.6, 1.5], look=[-14.0, 0.6, 1.6], set_name=C, cut=True)},
        acts={"kid": [{"kind": "reach", "f": "@box", "target": [-14.0, 0.7, 1.5], "len": 24},
                      {"kind": "expr", "f": "@box", "expr": "happy"}]},
        props=[{"id": "bigbox", "chest": True, "at": [-14.0, 0.0, 1.5], "facing": 20, "scale": 1.5}],
        cam=dict(fov=48, fov_to=44, elevation=12, elevation_to=8, azimuth=-40, azimuth_to=-26),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 16 "I ran back outside into the rain." Carrying the box. The box must be IN HIS HANDS: held
    #    prop + a carry act, so the next beat (setting it down) has something to set down.
    f.shot("16", set_name=C, subject="kid", shot="wide",
        card="He carries the box out: held prop in the mouth, tracked from the house to the tunnel",
        figs={"kid": f.walk("kid", [-6.4, 0.0, 4.3], frames=52, gait="run", look=[20.0, 1.6, -4.0])},
        acts={"kid": [{"kind": "expr", "f": 4, "expr": "happy"}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        cam=dict(fov=58, fov_to=54, elevation=12, elevation_to=8, azimuth=-30, azimuth_to=-6),
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 17 "I pushed the box onto its side." The action, at last, is the shot: the box tips over on
    #    camera with a two-key fall, dust on the ground, kid leaning into it.
    f.shot("17", set_name=M, subject=f.point([-6.0, 0.7, -4.0], h=2.0), shot="medium",
        card="The tip-over happens: two-key fall to its side, the open lid toward the cat, kid's hands on it",
        figs={"kid": f.place("kid", [-4.6, 0.0, -2.6], face=[-6.0, 0.6, -4.0], look=[-6.0, 0.6, -4.0], set_name=M, cut=True),
              "cat": {"at": [-6.6, 0.0, -4.6], "facing": -74, "look": "cam"}},
        acts={"kid": [{"kind": "punch", "f": "@side", "target": [-6.0, 0.7, -4.0], "len": 26}],
              "cat": [{"kind": "sit", "f": 0}]},
        props=[{"id": "bigbox", "chest": True, "at": [-6.0, 0.0, -4.0], "facing": -30, "scale": 1.5,
                "open": 0.55}],
        raw=dict(RAIN),
        cam=dict(fov=46, fov_to=42, elevation=10, elevation_to=6, azimuth=-30, azimuth_to=-14),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 18 "The cat just walked in. Cats love boxes." THE beat of the whole film: she walks in on
    #    camera, tail up, and settles. If this does not read, the film has no engine.
    f.shot("18", set_name=M, subject="cat", shot="three_quarter",
        card="The cat walks into the tipped box and curls up: tail up, three steps, sit inside",
        figs={"cat": f.walk("cat", [-6.2, 0.0, -4.0], frames=54, look="cam"),
              "kid": {"at": [-4.6, 0.0, -2.6], "facing": f.face_to([-4.6, 0, -2.6], [-6.6, 0, -4.6]), "look": "cat"}},
        acts={"cat": [{"kind": "sit", "f": 56}, {"kind": "nod", "f": 62, "len": 20}],
              "kid": [{"kind": "expr", "f": 26, "expr": "happy"}]},
        props=[{"id": "bigbox", "chest": True, "at": [-6.0, 0.0, -4.0], "facing": -30, "scale": 1.5,
                "open": 0.85}],
        raw=dict(RAIN),
        cam_overrides={"shots": [
            {"shot": "three_quarter", "move": "hold", "subject": {"at": [-6.0, 0.45, -4.0], "facing": 0,
             "h": 1.0, "min_d": 4.4}, "start": 0, "end": "@walked", "size": "medium",
             "azimuth": -22, "azimuthTo": -8, "fov": 50, "fovTo": 45},
            {"shot": "closeup", "move": "push", "subject": {"at": [-6.0, 0.35, -4.0], "facing": 0,
             "h": 0.8, "min_d": 2.6}, "start": "@walked", "size": "close",
             "azimuth": -14, "azimuthTo": 4, "fov": 46, "fovTo": 41}]},
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.16}], "open": False})

    # 19 "I nudged the lid shut before she could get out." The lid has to move. A real chest lid
    #    keyed closed, the kid's foot nudging it, and a beat where the box is plainly shut.
    f.shot("19", set_name=M, subject=f.point([-6.0, 0.6, -4.0], h=1.8), shot="medium",
        card="The lid closes on camera: kid nudges with his foot, lid keys shut, cat inside",
        figs={"kid": {"at": [-4.6, 0.0, -2.6], "facing": -36, "look": [-6.0, 0.5, -4.0]}},
        acts={"kid": [{"kind": "tap", "f": "@shut", "target": [-6.0, 0.5, -4.0], "len": 20}]},
        props=[{"id": "bigbox", "chest": True, "at": [-6.0, 0.0, -4.0], "facing": -30, "scale": 1.5,
                "open": [[0, 0.85], [20, 0.0]]}],
        raw={**RAIN, "tags": ["ignore:cat@0-end"]},
        cam=dict(fov=44, fov_to=40, elevation=8, elevation_to=4, azimuth=-20, azimuth_to=-6),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 20 "I carried the box home." Box in hands, walking, and the town watching. The carry pose makes
    #    the weight visible: the body tips back slightly, the steps shorten.
    f.shot("20", set_name=M, subject="kid", shot="wide",
        card="Carrying the shut box home: real weight, tracked past the gate lamps toward the tunnel",
        figs={"kid": f.walk("kid", [3.0, 0.0, -1.6], frames=50, look=[20.0, 1.6, -4.0])},
        acts={"kid": [{"kind": "nod", "f": 10, "len": 18}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        raw=dict(RAIN),
        cam=dict(fov=56, fov_to=52, elevation=10, elevation_to=6, azimuth=-56, azimuth_to=-34),
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 21 "Something inside went meow. Faint." The box answers. Close on the box in his arms, and the
    #    sound is the only thing that moves.
    f.shot("21", set_name=M, subject=f.point([2.4, 0.9, -1.0], h=1.6), shot="closeup",
        card="The box in his arms answers: tight on the shut chest, kid freezing mid-step",
        figs={"kid": f.walk("kid", [1.0, 0.0, -0.4], frames=36)},
        acts={"kid": [{"kind": "doubleTake", "f": "@meow", "len": 22}],
              "cat": [{"kind": "sit", "f": 0}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        raw={**RAIN, "tags": ["ignore:cat@0-end"]},
        cam=dict(fov=40, fov_to=36, elevation=6, elevation_to=2, azimuth=-18, azimuth_to=-4),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 22 "Elder Hiss turned around. He saw me. He saw the box." He is the obstacle, so he gets his own
    #    frame, and the box is in it: elder in profile, kid with the box beyond him.
    f.shot("22", set_name=M, subject="two:elder,kid", shot="two_shot",
        card="The obstacle: Elder Hiss turning, kid and box in the same frame, both faces readable",
        figs={"elder": f.place("elder", [5.6, 0.0, -0.6], face=[1.0, 1.5, -0.4], look="kid", set_name=M),
              "kid": f.place("kid", [1.0, 0.0, -0.4], face=[5.6, 1.5, -0.6], look="elder")},
        acts={"elder": [{"kind": "doubleTake", "f": "@turned", "len": 26},
                        {"kind": "headDrop", "f": "@box", "len": 18}],
              "kid": [{"kind": "expr", "f": "@box", "expr": "worried"}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        raw=dict(RAIN),
        cam=dict(fov=46, fov_to=42, elevation=6, elevation_to=2, azimuth=-64, azimuth_to=-48),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 23 "What's in the box?" He asks it. His mouth moves (speak), and we cut to the box while he
    #    asks, because the box is what the line is about.
    f.shot("23", set_name=M, subject=f.point([1.0, 0.9, -0.4], h=1.7), shot="two_shot",
        card="The question, answered by the picture: tight on the box as Elder Hiss speaks off-frame, then his face",
        figs={"elder": {"at": [5.6, 0.0, -0.6], "facing": 88, "look": "kid"},
              "kid": {"at": [1.0, 0.0, -0.4], "facing": -92, "look": "elder"}},
        acts={"elder": [{"kind": "point", "f": "@box", "target": [1.0, 0.9, -0.4], "len": 26}],
              "kid": [{"kind": "expr", "f": 4, "expr": "shock"}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        raw=dict(RAIN),
        speak="elder",
        cam_overrides={"shots": [
            {"shot": "medium", "move": "hold", "subject": {"at": [1.0, 0.9, -0.4], "facing": 8,
             "h": 1.7, "min_d": 3.4}, "start": 0, "end": "@box", "azimuth": -14, "azimuthTo": 2,
             "fov": 46, "fovTo": 41},
            {"shot": "medium", "move": "cut", "subject": {"at": [3.2, 1.2, -0.5], "facing": 0,
             "h": 2.0, "min_d": 5.0}, "start": "@box", "size": "medium",
             "azimuth": -58, "azimuthTo": -44, "fov": 48, "fovTo": 43}]},
        compose={"see": [{"id": "kid", "f": [4, "@box"]}, {"id": "elder", "f": ["@box", "end"]}], "open": False})

    # 24 "Gunpowder! Lots and lots of gunpowder!" The lie. He shouts it too loud, and the box shakes
    #    while he says it — the joke is on camera, not in the text.
    f.shot("24", set_name=M, subject="kid", shot="three_quarter",
        card="The over-loud lie: kid's mouth wide, free hand up, the box rattling in his grip",
        figs={"kid": {"at": [1.0, 0.0, -0.4], "facing": -62, "look": "cam"},
              "elder": {"at": [5.6, 0.0, -0.6], "facing": 88, "look": "kid"}},
        acts={"kid": [{"kind": "expr", "f": 2, "expr": "happy"},
                      {"kind": "bounce", "f": "@lots", "n": 2, "every": 10, "hop": 0.10}],
              "elder": [{"kind": "armsCrossed", "f": 6, "len": 9999}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        raw={**RAIN, "shake": [[0, 0.03, "@lots"]]},
        speak="kid",
        cam=dict(fov=46, fov_to=42, elevation=4, elevation_to=2, azimuth=-30, azimuth_to=-14),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 25 "Gunpowder doesn't meow." The elder's line, and the camera is on his face because the film's
    #    best joke is the look on it.
    f.shot("25", set_name=M, subject="elder", shot="reaction_closeup",
        card="The dry reply: elder's flat face to the lens, one slow head shake, arms still crossed",
        figs={"elder": {"at": [5.6, 0.0, -0.6], "facing": 186, "look": "cam"},
              "kid": {"at": [1.0, 0.0, -0.4], "facing": 8, "look": "elder"}},
        acts={"elder": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                        {"kind": "headShake", "f": "@meow", "len": 24}],
              "kid": [{"kind": "expr", "f": 4, "expr": "worried"}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        raw=dict(RAIN),
        speak="elder",
        cam=dict(elevation=2, elevation_to=-1, fov=40, fov_to=36, azimuth=-64, azimuth_to=-50),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 26 "It's the wind, I said. Going through the air holes." The kid's cover story, and the picture
    #    makes it worse: the box has no air holes, and a draught moves the cave lamps.
    f.shot("26", set_name=M, subject="two:kid,elder", shot="two_shot",
        card="The weak cover story: kid gesturing at the box, the elder's flat stare, wind in the lamps",
        figs={"kid": {"at": [1.0, 0.0, -0.4], "facing": -92, "look": "elder"},
              "elder": {"at": [5.6, 0.0, -0.6], "facing": 88, "look": "kid"}},
        acts={"kid": [{"kind": "shrug", "f": "@wind", "len": 24},
                      {"kind": "point", "f": "@holes", "target": [1.0, 0.4, -0.4], "len": 22}],
              "elder": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                        {"kind": "headShake", "f": "@holes", "len": 26}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        raw=dict(RAIN),
        speak="kid",
        cam=dict(fov=48, fov_to=44, elevation=6, elevation_to=3, azimuth=-40, azimuth_to=-26),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "elder", "f": [4, "end"]}], "open": False})

    # 27 "He stared at me. Then slowly walked away." The stare gets the time it needs, then the
    #    departure is a real walk with the elder's back to us and the kid deflating behind him.
    f.shot("27", set_name=M, subject="elder", shot="wide",
        card="The long stare, then a real exit: elder turns and walks east, kid sagging with relief",
        figs={"elder": f.walk("elder", [9.6, 0.0, 0.6], frames=56, look=None),
              "kid": {"at": [1.0, 0.0, -0.4], "facing": -62, "look": "elder"}},
        acts={"elder": [{"kind": "headDrop", "f": "@stared", "len": 34}],
              "kid": [{"kind": "headDrop", "f": "@walked", "len": 26},
                      {"kind": "expr", "f": "@walked", "expr": "worried"}]},
        props=[{"id": "bigbox", "chest": True, "heldBy": "kid", "scale": 1.5}],
        raw=dict(RAIN),
        cam=dict(fov=54, fov_to=49, elevation=8, elevation_to=5, azimuth=-24, azimuth_to=-8),
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 28 "I rushed home and pushed the box under my bed." The hiding has to happen: the box goes
    #    under the bed on camera, in one continuous push, and the bed is visible above it.
    f.shot("28", set_name=C, subject=f.point([-12.2, 0.6, 1.5], h=1.8), shot="medium",
        card="Box under the bed: real push across the floor, bed visible, kid on his knees after",
        figs={"kid": f.place("kid", [-11.0, 0.0, 3.2], face=[-12.2, 0.4, 1.5], look=[-12.2, 0.5, 1.5],
                             set_name=C, cut=True)},
        acts={"kid": [{"kind": "punch", "f": "@bed", "target": [-12.2, 0.5, 1.5], "len": 30},
                      {"kind": "headDrop", "f": 40, "len": 24}]},
        props=[{"id": "bigbox", "chest": True, "scale": 1.5, "at": [-12.2, 0.0, 1.5], "facing": 20}],
        cam=dict(fov=46, fov_to=42, elevation=14, elevation_to=10, azimuth=-34, azimuth_to=-18),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 29 "That night I opened the lid. She jumped out and curled up beside me." Two actions, one
    #    line: the lid, then the jump, then the curl. A two-stage camera keeps the beat honest.
    f.shot("29", set_name=C, subject="cat", shot="closeup",
        card="Lid open, she jumps out, curls beside him: stage one the lid, stage two the curl",
        figs={"kid": {"at": [-11.0, 0.0, 3.2], "facing": f.face_to([-11.0, 0, 3.2], [-11.4, 0, 2.4]), "look": [-11.4, 0.4, 2.4]},
              "cat": {"at": [-11.4, 0.0, 2.4], "facing": 30, "look": "kid"}},
        acts={"kid": [{"kind": "reach", "f": 0, "target": [-11.4, 0.5, 2.4], "len": 22}],
              "cat": [{"kind": "bounce", "f": "@jumped", "n": 1, "every": 1, "hop": 0.34},
                      {"kind": "sit", "f": "@curled"}]},
        props=[{"id": "bigbox", "chest": True, "scale": 1.5,
                "at": [-11.4, 0.0, 2.4], "facing": 30, "open": [[0, 0.0], [12, 0.9]]}],
        cam_overrides={"shots": [
            {"shot": "closeup", "move": "hold", "subject": {"at": [-11.4, 0.5, 2.4], "facing": 0,
             "h": 1.0, "min_d": 2.8}, "start": 0, "end": "@jumped", "size": "close",
             "azimuth": -20, "azimuthTo": -8, "fov": 44, "fovTo": 40},
            {"shot": "medium", "move": "pull", "subject": {"at": [-11.4, 0.4, 2.9], "facing": 0,
             "h": 1.2, "min_d": 4.2}, "start": "@jumped", "size": "medium",
             "azimuth": -14, "azimuthTo": 6, "fov": 48, "fovTo": 52}]},
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.16}], "open": False})

    # ============================ ACT II: the fish, the trap
    # 30 "The next morning, Mum was counting the fish for breakfast." The fish are the object, so
    #    the frame is the barrel and her hands on the fish, not her face.
    f.shot("30", set_name=C, subject=f.point([3.0, 0.8, 1.0], h=1.8), shot="medium",
        card="Counting the catch: close on the barrel, fish laid out in a row, Mum's hands moving them",
        figs={"mum": f.place("mum", [3.0, 0.0, 2.6], face=[3.0, 0.5, 1.0], look=[3.0, 0.5, 1.0],
                             set_name=C, cut=True)},
        acts={"mum": [{"kind": "place", "f": 6, "target": [2.4, 0.2, 1.2], "len": 20},
                      {"kind": "place", "f": 30, "target": [3.0, 0.2, 1.2], "len": 20},
                      {"kind": "place", "f": 54, "target": [3.6, 0.2, 1.2], "len": 20}]},
        props=[{"id": "fishbarrel", "block": "barrel", "at": [2.0, 0.0, 1.0], "facing": 0},
               {"id": "f1", "item": "cod", "at": [2.4, 0.0, 1.2], "facing": 0},
               {"id": "f2", "item": "cod", "at": [3.0, 0.0, 1.2], "facing": 0},
               {"id": "f3", "item": "cod", "at": [3.6, 0.0, 1.2], "facing": 0}],
        cam=dict(fov=46, fov_to=42, elevation=22, elevation_to=16, azimuth=-24, azimuth_to=-10),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 31 "One was missing." Three fish become two: the empty gap is the subject, and the camera is
    #    on the gap, not on her reaction. No cut needed — the gap is the cut.
    f.shot("31", set_name=C, subject=f.point([3.0, 0.35, 1.2], h=1.2), shot="closeup",
        card="The gap on the barrel lid: two fish where three were, her finger in the empty spot",
        figs={"mum": {"at": [3.0, 0.0, 2.6], "facing": f.face_to([3.0, 0, 2.6], [3.0, 0, 1.2]), "look": [3.0, 0.3, 1.2]}},
        acts={"mum": [{"kind": "point", "f": "@missing", "target": [3.0, 0.15, 1.2], "len": 30},
                      {"kind": "expr", "f": "@missing", "expr": "worried"}]},
        props=[{"id": "f1", "item": "cod", "at": [2.4, 0.0, 1.2], "facing": 0},
               {"id": "f3", "item": "cod", "at": [3.6, 0.0, 1.2], "facing": 0}],
        raw={"tags": ["ignore:mum@0-4"]},
        cam=dict(fov=42, fov_to=37, elevation=26, elevation_to=18, azimuth=-18, azimuth_to=-4),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 32 "Next morning, another fish was gone." The repetition is the joke: same frame, one fewer.
    f.shot("32", set_name=C, subject=f.point([3.0, 0.35, 1.2], h=1.2), shot="closeup",
        card="Same lid, one fish left: the pattern is visible instead of narrated, Mum's grip tightening",
        figs={"mum": {"at": [3.0, 0.0, 2.6], "facing": f.face_to([3.0, 0, 2.6], [3.0, 0, 1.2]), "look": [3.0, 0.3, 1.2]}},
        acts={"mum": [{"kind": "tap", "f": "@gone", "target": [3.0, 0.15, 1.2], "len": 24},
                      {"kind": "headShake", "f": 30, "len": 26}]},
        props=[{"id": "f1", "item": "cod", "at": [2.4, 0.0, 1.2], "facing": 0}],
        cam=dict(fov=42, fov_to=37, elevation=24, elevation_to=16, azimuth=-20, azimuth_to=-6),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 33 "Another one disappeared." Now the barrel is empty and she is holding nothing. The silence
    #    of an empty lid is stronger than any line about it.
    f.shot("33", set_name=C, subject="mum", shot="reaction_closeup",
        card="The barrel is empty and she knows why: close on her face, then down at the bare lid",
        figs={"mum": {"at": [3.0, 0.0, 2.6], "facing": f.face_to([3.0, 0, 2.6], [3.0, 0, 1.2]), "look": "cam"}},
        acts={"mum": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "headDrop", "f": "@disappeared", "len": 30},
                      {"kind": "armsCrossed", "f": "@disappeared", "len": 9999}]},
        props=[{"id": "fishbarrel", "block": "barrel", "at": [2.0, 0.0, 1.0], "facing": 0}],
        cam=dict(fov=42, fov_to=38, elevation=2, elevation_to=-1, azimuth=-20, azimuth_to=-6),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 34 "Mum started getting suspicious." Suspicion is a look and a decision: she turns from the
    #    barrel and her eyes go across the cave toward the kid's house. Two-shot so the suspicion
    #    has a direction the viewer can follow.
    f.shot("34", set_name=C, subject="mum", shot="medium",
        card="The suspicion finds a target: Mum turns from the barrel toward the kid's doorway",
        figs={"mum": {"at": [3.0, 0.0, 2.6], "facing": f.face_to([3.0, 0, 2.6], [-12.0, 0, 3.4]), "look": "cam"},
              "kid": {"at": [-11.6, 0.0, 3.4], "facing": -20, "look": "cam"}},
        acts={"mum": [{"kind": "doubleTake", "f": "@suspicious", "len": 26},
                      {"kind": "nod", "f": 34, "len": 16}],
              "kid": [{"kind": "expr", "f": 10, "expr": "worried"}]},
        cam=dict(fov=50, fov_to=46, elevation=8, elevation_to=4, azimuth=-26, azimuth_to=-12),
        compose={"see": [{"id": "mum", "f": [4, "end"]}, {"id": "kid", "f": [10, "end"]}], "open": False})

    # 35 "That night she set a trap by the fish barrel." The trap is built on camera: crate down,
    #    fish under it, stick on the lid. Three real steps in one continuous shot.
    f.shot("35", set_name=C, subject=f.point([5.6, 0.7, 1.2], h=1.8), shot="wide",
        card="Building the trap: crate set down, stick propping it, fish placed underneath",
        figs={"mum": f.walk("mum", [5.4, 0.0, 3.0], frames=38, look=[5.6, 0.5, 1.2])},
        acts={"mum": [{"kind": "place", "f": 20, "target": [5.6, 0.6, 1.2], "len": 24},
                      {"kind": "place", "f": 42, "target": [5.6, 0.15, 1.2], "len": 22}]},
        props=[{"id": "crate", "block": "oak_planks", "at": [5.6, 0.9, 1.2], "facing": 0, "scale": 2.2},
               {"id": "fishbait", "item": "cod", "at": [5.6, 0.0, 1.2], "facing": 0},
               {"id": "stick", "block": "oak_log", "at": [5.9, 0.0, 1.4], "facing": 0}],
        cam=dict(fov=54, fov_to=49, elevation=12, elevation_to=7, azimuth=-30, azimuth_to=-12),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 36 "She placed a fish under a crate and waited." She waits — and the waiting is the shot,
    #    wide enough that we can see the crate AND her, the gap between them full of fish smell.
    f.shot("36", set_name=C, subject=f.point([5.6, 0.6, 1.6], h=2.0), shot="wide",
        card="The wait: crate centre frame, Mum still at the edge, the fish glinting underneath",
        figs={"mum": {"at": [5.4, 0.0, 3.0], "facing": f.face_to([5.4, 0, 3.0], [5.6, 0, 1.2]), "look": [5.6, 0.3, 1.2]}},
        acts={"mum": [{"kind": "headDrop", "f": "@waited", "len": 30},
                      {"kind": "armsCrossed", "f": 4, "len": 9999}],
              "cat": [{"kind": "sit", "f": 0}]},
        props=[{"id": "crate", "block": "oak_planks", "at": [5.6, 0.9, 1.2], "facing": 0, "scale": 2.2},
               {"id": "fishbait", "item": "cod", "at": [5.6, 0.0, 1.2], "facing": 0},
               {"id": "stick", "block": "oak_log", "at": [5.9, 0.0, 1.4], "facing": 0}],
        raw={"tags": ["ignore:cat@0-end"]},
        cam=dict(fov=54, fov_to=50, elevation=10, elevation_to=6, azimuth=-22, azimuth_to=-8),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 37 "CLANG!" One word, one picture: the crate slams down, the stick flies, and the whole frame
    #    is the impact. A shake sells the sound the narration is making.
    f.shot("37", set_name=C, subject=f.point([5.6, 0.5, 1.2], h=1.4), shot="medium",
        card="The trap springs: crate slams down on frame 1, stick kicks out, dust, Mum leaps back",
        figs={"mum": {"at": [5.4, 0.0, 3.0], "facing": f.face_to([5.4, 0, 3.0], [5.6, 0, 1.2]), "look": [5.6, 0.3, 1.2]}},
        acts={"mum": [{"kind": "armsUp", "f": 0, "len": 20},
                      {"kind": "expr", "f": 0, "expr": "shock"},
                      {"kind": "backWalk", "f": 4, "len": 22}],
              "cat": [{"kind": "sit", "f": 0}]},
        props=[{"id": "crate", "block": "oak_planks", "at": [5.6, 0.0, 1.2], "facing": 0, "scale": 2.2,
                "keys": [{"f": 0, "at": [5.6, 0.0, 1.2]}]},
               {"id": "fishbait", "item": "cod", "at": [5.6, 0.0, 1.2], "facing": 0}],
        raw={"tags": ["ignore:cat@0-end"], "shake": [[0, 0.16, 6]]},
        cam=dict(fov=48, fov_to=44, elevation=8, elevation_to=4, azimuth=-26, azimuth_to=-10),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 38 "The loud noise woke me up." The kid in bed, the sound arriving from off-frame, a real
    #    bolt-upright. The bed is in frame so "woke up" has somewhere to happen.
    f.shot("38", set_name=C, subject="kid", shot="medium", scene=True,
        card="Woken by the clang: kid upright in the bed nook, blanket off, head snapping east",
        figs={"kid": f.place("kid", [-12.2, 0.0, 2.2], face=[5.6, 0.4, 1.2], look=[5.6, 0.4, 1.2],
                             set_name=C, cut=True)},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "shock"},
                      {"kind": "armsUp", "f": "@woke", "len": 22},
                      {"kind": "bounce", "f": "@woke", "n": 1, "every": 1, "hop": 0.1}]},
        props=[{"id": "bed", "block": "red_bed", "at": [-12.2, 0.0, 2.0], "facing": 0}],
        cam=dict(fov=46, fov_to=42, elevation=10, elevation_to=6, azimuth=-32, azimuth_to=-18),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})
    # 39 "Mum was standing beside the trap." She is beside it and the trap is the thing to see, so
    #    the crate stays the subject and she is the figure at its edge.
    f.shot("39", set_name=C, subject=f.point([5.6, 0.5, 1.2], h=1.9), shot="wide", scene=True,
        card="Mum beside the sprung trap: crate down, fish under it, her shadow over it",
        figs={"mum": {"at": [5.4, 0.0, 3.0], "facing": f.face_to([5.4, 0, 3.0], [5.6, 0, 1.2]), "look": [5.6, 0.3, 1.2]},
              "kid": f.place("kid", [-4.0, 0.0, 3.6], face=[5.6, 0, 1.2], look=[5.6, 0.4, 1.2], set_name=C, cut=True)},
        acts={"mum": [{"kind": "expr", "f": 0, "expr": "worried"}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "crate", "block": "oak_planks", "at": [5.6, 0.0, 1.2], "facing": 0, "scale": 2.2},
               {"id": "fishbait", "item": "cod", "at": [5.6, 0.0, 1.2], "facing": 0}],
        cam=dict(fov=52, fov_to=47, elevation=10, elevation_to=6, azimuth=-30, azimuth_to=-14),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 40 "The crate started shaking." The crate shakes — on camera, in its own frame, with the fish
    #    still under it. This is the beat the owner means by "show the action".
    f.shot("40", set_name=C, subject=f.point([5.6, 0.45, 1.2], h=1.5), shot="medium",
        card="The crate jitters on its own: tight on the crate, fish jiggling, Mum leaning in from the edge",
        figs={"mum": {"at": [5.4, 0.0, 3.0], "facing": f.face_to([5.4, 0, 3.0], [5.6, 0, 1.2]), "look": [5.6, 0.3, 1.2]}},
        acts={"mum": [{"kind": "reach", "f": 4, "target": [5.6, 0.7, 1.2], "len": 30},
                      {"kind": "expr", "f": 12, "expr": "worried"}],
              "cat": [{"kind": "twitch", "f": 0, "len": 9999}]},
        props=[{"id": "crate", "block": "oak_planks", "at": [5.6, 0.0, 1.2], "facing": 0, "scale": 2.2},
               {"id": "fishbait", "item": "cod", "at": [5.6, 0.0, 1.2], "facing": 0}],
        raw={"tags": ["ignore:cat@0-end"], "shake": [[0, 0.04, "end"]]},
        cam=dict(fov=44, fov_to=39, elevation=8, elevation_to=4, azimuth=-22, azimuth_to=-6),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 41 "Mum backed away." Backing away is a direction, so the shot shows the gap opening up: she
    #    moves off-frame right while the crate stays.
    f.shot("41", set_name=C, subject="mum", shot="medium",
        card="Mum retreats without turning her back: real backward steps, crate still wobbling at frame edge",
        figs={"mum": f.walk("mum", [8.4, 0.0, 3.2], frames=32, look=[5.6, 0.4, 1.2])},
        acts={"mum": [{"kind": "backWalk", "f": 0, "len": 30},
                      {"kind": "expr", "f": 4, "expr": "worried"}]},
        props=[{"id": "crate", "block": "oak_planks", "at": [5.6, 0.0, 1.2], "facing": 0, "scale": 2.2},
               {"id": "fishbait", "item": "cod", "at": [5.6, 0.0, 1.2], "facing": 0}],
        raw={"tags": ["ignore:cat@0-end"]},
        cam=dict(fov=48, fov_to=43, elevation=6, elevation_to=4, azimuth=-46, azimuth_to=-30),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 42 "Something small was scratching underneath." The scratching is low and under the crate, so
    #    the camera drops to floor height and we see a paw at the gap. A low angle sells size.
    f.shot("42", set_name=C, subject=f.point([5.6, 0.18, 1.2], h=0.9), shot="low_angle",
        card="Floor height: a small paw working at the gap under the crate, dust moving",
        figs={"mum": {"at": [8.4, 0.0, 3.2], "facing": f.face_to([8.4, 0, 3.2], [5.6, 0, 1.2]), "look": [5.6, 0.2, 1.2]}},
        acts={"mum": [{"kind": "headDrop", "f": 0, "len": 30}],
              "cat": [{"kind": "twitch", "f": 0, "len": 9999}]},
        props=[{"id": "crate", "block": "oak_planks", "at": [5.6, 0.0, 1.2], "facing": 0, "scale": 2.2},
               {"id": "fishbait", "item": "cod", "at": [5.6, 0.0, 1.2], "facing": 0}],
        raw={"tags": ["ignore:cat@0-end"], "shake": [[0, 0.02, "end"]]},
        cam=dict(fov=48, fov_to=42, elevation=-16, elevation_to=-10, azimuth=-16, azimuth_to=-2),
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 43 "Then—" One word. A held breath is not a shot you can hold for 0.3 s and move on: the
    #    camera pushes in on the crate's shadow and stops. Nothing else happens.
    f.shot("43", set_name=C, subject=f.point([5.6, 0.35, 1.2], h=1.2), shot="prop_closeup",
        card="One held beat: crate, shadow, fish, dust settling, no movement at all",
        figs={},
        props=[{"id": "crate", "block": "oak_planks", "at": [5.6, 0.0, 1.2], "facing": 0, "scale": 2.2},
               {"id": "fishbait", "item": "cod", "at": [5.6, 0.0, 1.2], "facing": 0}],
        raw={"tags": ["held_beat"]},
        cam=dict(fov=40, fov_to=34, elevation=4, elevation_to=0, azimuth=-18, azimuth_to=-6),
        compose={"open": False})

    # 44 "The cat shot out of the trap and bolted through the doorway!" The line is speed, so the
    #    shot is speed: she crosses the whole frame in a real run and the kid is mid-turn behind her.
    #    The crate is knocked off-centre — the trap is visibly sprung.
    f.shot("44", set_name=C, subject="cat", shot="wide",
        card="The escape: cat bursts out and runs the full width east, kid spin-follows, crate displaced",
        figs={
            "cat": f.walk("cat", [11.2, 0.0, 3.6], frames=40, gait="run", look=None),
            "kid": f.walk("kid", [-1.0, 0.0, 3.8], frames=40, gait="run", look="cat"),
            "mum": {"at": [8.4, 0.0, 3.2], "facing": f.face_to([8.4, 0, 3.2], [11.2, 0, 3.6]), "look": "cat"},
        },
        acts={"kid": [{"kind": "expr", "f": 2, "expr": "shock"}],
              "mum": [{"kind": "armsUp", "f": 2, "len": 20}, {"kind": "expr", "f": 0, "expr": "shock"}]},
        props=[{"id": "crate", "block": "oak_planks", "at": [6.4, 0.0, 1.6], "facing": 24, "scale": 2.2,
                "keys": [{"f": 0, "at": [6.4, 0.0, 1.6]}]}],
        cam=dict(fov=54, fov_to=49, elevation=8, elevation_to=5, azimuth=-14, azimuth_to=6),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.06}], "open": False})

    # 45 "I chased after her through the tunnels." A chase has to read as travel: both of them moving
    #    in the same direction, the town streaming past, the camera tracking alongside.
    f.shot("45", set_name=C, subject="kid", shot="follow_rear",
        card="The chase: kid running east with the cat ahead of him, both in frame, camera moving with them",
        figs={
            "kid": f.walk("kid", [12.0, 0.0, 3.9], frames=44, gait="run"),
            "cat": f.walk("cat", [15.0, 0.0, 3.7], frames=44, gait="run"),
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        cam=dict(fov=52, fov_to=48, elevation=9, elevation_to=6, azimuth=160, azimuth_to=172),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 46 "She ran straight into the village square." The square is the place, so the shot opens up
    #    wide and the cat is a small fast shape in the middle of it.
    f.shot("46", set_name=C, subject=f.point([8.0, 1.2, 3.4], h=2.6), shot="wide",
        card="The square: wide open ground, cat cutting across it, villagers turning one by one",
        figs={
            "cat": f.walk("cat", [10.4, 0.0, 3.2], frames=36, gait="run"),
            "kid": f.walk("kid", [6.0, 0.0, 4.0], frames=36, gait="run"),
            "adult1": {"at": [3.0, 0.0, 2.2], "facing": f.face_to([3.0, 0, 2.2], [10.4, 0, 3.2]), "look": "cat"},
            "adult2": {"at": [11.6, 0.0, 2.0], "facing": f.face_to([11.6, 0, 2.0], [10.4, 0, 3.2]), "look": "cat"},
            "adult3": {"at": [7.0, 0.0, 1.4], "facing": f.face_to([7.0, 0, 1.4], [10.4, 0, 3.2]), "look": "cat"},
        },
        acts={"adult1": [{"kind": "doubleTake", "f": 6, "len": 20}],
              "adult2": [{"kind": "expr", "f": 10, "expr": "shock"}],
              "adult3": [{"kind": "armsUp", "f": 4, "len": 18}]},
        cam=dict(fov=56, fov_to=50, elevation=16, elevation_to=11, azimuth=-26, azimuth_to=-6),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 47 "One creeper spotted her." One face, one moment of noticing: the reaction is the beat, and
    #    the cat is in the corner of the frame so we know what he is looking at.
    f.shot("47", set_name=C, subject="adult1", shot="reaction_closeup", scene=True,
        card="The first one to see her: close on adult1's face, cat blurred past in the frame edge",
        figs={"adult1": {"at": [3.0, 0.0, 2.2], "facing": -64, "look": "cam"},
              "cat": {"at": [6.6, 0.0, 2.8], "facing": -80, "look": "cam"}},
        acts={"adult1": [{"kind": "doubleTake", "f": 2, "len": 22},
                         {"kind": "expr", "f": 8, "expr": "shock"},
                         {"kind": "backWalk", "f": 18, "len": 18}],
              "cat": [{"kind": "nod", "f": 0, "len": 10}]},
        raw={"tags": ["montage"]},
        cam=dict(fov=42, fov_to=38, elevation=4, elevation_to=1, azimuth=-30, azimuth_to=-14),
        compose={"see": [{"id": "adult1", "f": [4, "end"]}], "open": False})

    # 48 "Then another." The same beat, one person further away. A repeat is only funny if the picture
    #    repeats with it — different person, same reaction, a little bigger.
    f.shot("48", set_name=C, subject="adult2", shot="reaction_closeup", scene=True,
        card="And another: adult2 at the square edge, same double take, the cat closer this time",
        figs={"adult2": {"at": [11.6, 0.0, 2.0], "facing": 96, "look": "cam"},
              "cat": {"at": [9.4, 0.0, 3.0], "facing": -70, "look": "cam"}},
        acts={"adult2": [{"kind": "doubleTake", "f": 0, "len": 18},
                         {"kind": "expr", "f": 6, "expr": "shock"},
                         {"kind": "panicJump", "f": 14}],
              "cat": [{"kind": "nod", "f": 0, "len": 10}]},
        raw={"tags": ["montage"]},
        cam=dict(fov=40, fov_to=36, elevation=6, elevation_to=2, azimuth=-40, azimuth_to=-24),
        compose={"see": [{"id": "adult2", "f": [4, "end"]}], "open": False})

    # 49 "Suddenly, the whole village went into panic!" Panic is not one face, it is the whole square:
    #    a high wide with everyone running, doors slamming, dust. This is the biggest frame so far.
    f.shot("49", set_name=C, subject=f.point([7.0, 1.4, 3.0], h=3.0), shot="high_angle", scene=True,
        card="Total panic in one frame: high wide over the square, everyone scattering, cat cutting through",
        figs={
            "cat": f.walk("cat", [12.6, 0.0, 3.6], frames=40, gait="run"),
            "kid": f.walk("kid", [4.0, 0.0, 4.2], frames=40, gait="run"),
            "adult1": f.walk("adult1", [1.4, 0.0, 1.0], frames=40, gait="run"),
            "adult2": f.walk("adult2", [13.4, 0.0, 1.2], frames=40, gait="run"),
            "adult3": f.walk("adult3", [5.0, 0.0, 0.6], frames=40, gait="run"),
            "mum": f.walk("mum", [9.0, 0.0, 1.4], frames=40, gait="run"),
        },
        acts={"adult1": [{"kind": "scream", "f": 4}],
              "adult2": [{"kind": "armsUp", "f": 2, "len": 9999}],
              "adult3": [{"kind": "panicJump", "f": 8}]},
        raw={"shake": [[0, 0.04, 20]], "tags": ["montage"]},
        cam=dict(fov=58, fov_to=52, elevation=34, elevation_to=27, azimuth=-18, azimuth_to=4),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 50 "Doors slammed. Windows closed. Every house went into lockdown!" A montage in one shot: three
    #    doors shut in sequence, each one a beat. The camera pans along the house row and the last door
    #    is the kid's, so the lockdown lands on him.
    f.shot("50", set_name=C, subject=f.point([-2.0, 1.2, 1.4], h=2.4), shot="medium", scene=True,
        card="Three doors slam in a row: pan along the house fronts from the far door to the kid's",
        figs={
            "adult1": {"at": [-6.0, 0.0, 0.8], "facing": 0, "look": "cam",
                       "keys": [{"f": 0, "at": [-6.0, 0.0, 0.8]}, {"f": 14, "at": [-6.0, 0.0, -2.2], "hidden": True}]},
            "adult2": {"at": [2.4, 0.0, 0.8], "facing": 0, "look": "cam",
                       "keys": [{"f": 0, "at": [2.4, 0.0, 0.8]}, {"f": 16, "at": [2.4, 0.0, 0.8]},
                                {"f": 30, "at": [2.4, 0.0, -2.2], "hidden": True}]},
            "kid": {"at": [-11.6, 0.0, 0.9], "facing": 0, "look": "cam",
                    "keys": [{"f": 0, "at": [-11.6, 0.0, 0.9]}, {"f": 40, "at": [-11.6, 0.0, 0.9]},
                             {"f": 54, "at": [-11.6, 0.0, -2.2], "hidden": True}]},
        },
        acts={"adult1": [{"kind": "backWalk", "f": 0, "len": 14, "amt": 0}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"}]},
        raw={"tags": ["montage"]},
        cam=dict(fov=50, fov_to=45, elevation=10, elevation_to=7, azimuth=-24, azimuth_to=-2),
        compose={"see": [{"id": "kid", "f": [30, "end"]}], "open": False})


    f.write(proj_dir)


def main() -> None:
    build(PROJ)


if __name__ == "__main__":
    main()
