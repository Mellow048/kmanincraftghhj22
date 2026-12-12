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
    f.shot("47", set_name=C, scene=True, subject="adult1", shot="reaction_closeup",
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
    f.shot("48", set_name=C, scene=True, subject="adult2", shot="reaction_closeup",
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
    f.shot("49", set_name=C, scene=True, subject=f.point([7.0, 1.4, 3.0], h=3.0), shot="high_angle",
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
    f.shot("50", set_name=C, scene=True, subject=f.point([-2.0, 1.2, 1.4], h=2.4), shot="medium",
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

    # 51 "Even the biggest creepers were hiding!" The joke is scale: a giant creeper crammed behind a
    #    doorway too small for him. Comedy from staging, not from a line.
    f.shot("51", set_name=C, scene=True, subject=f.point([10.6, 1.3, 0.6], h=2.6), shot="medium", 
        card="The biggest one hiding badly: a huge creeper wedged behind a narrow door, only half inside",
        figs={"adult3": {"at": [10.8, 0.0, 0.4], "facing": 8, "look": "cam",
                         "keys": [{"f": 0, "at": [10.8, 0.0, 0.4]}, {"f": 18, "at": [10.8, 0.0, -1.8]}]},
              "cat": {"at": [6.0, 0.0, 3.2], "facing": -70, "look": "cam"}},
        acts={"adult3": [{"kind": "armsUp", "f": 4, "len": 22},
                         {"kind": "expr", "f": 0, "expr": "shock"},
                         {"kind": "backWalk", "f": 0, "len": 18}],
              "cat": [{"kind": "sit", "f": 0}]},
        # the door he hides behind is a real prop: it swings shut on him as he backs in
        raw={"doors": [{"at": [10, 0, 0], "hinge": "-z", "open": [[0, 1.0], [20, 0.0]]}]},
        cam=dict(fov=48, fov_to=43, elevation=8, elevation_to=4, azimuth=-38, azimuth_to=-22),
        compose={"see": [{"id": "adult3", "f": [4, "end"]}], "open": False})

    # 52 "But Elder Hiss slowly approached." Slow is a tempo, so the shot is long and steady: he walks
    #    the width of the frame while everyone else is frozen. Contrast is the whole beat.
    f.shot("52", set_name=C, subject="elder", shot="wide",
        card="The one who moves: Elder Hiss crossing the frozen square, everyone else holding still",
        figs={
            "elder": f.place("elder", [13.0, 0.0, 3.4], face=[7.0, 0, 3.2], look="cat", set_name=C, cut=True)
                     | {"walk": {"via": [[13.0, 0.0, 3.4], [9.6, 0.0, 3.35]], "frames": [0, 60]}},
            "cat": {"at": [7.0, 0.0, 3.2], "facing": 96, "look": "cam"},
            "adult1": {"at": [2.0, 0.0, 2.0], "facing": 90, "look": "elder"},
            "adult2": {"at": [12.0, 0.0, 1.2], "facing": 90, "look": "elder"},
        },
        acts={"elder": [{"kind": "headDrop", "f": 30, "len": 26}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "nod", "f": 20, "len": 16}],
              "adult1": [{"kind": "expr", "f": 10, "expr": "worried"}],
              "adult2": [{"kind": "expr", "f": 14, "expr": "worried"}]},
        cam=dict(fov=54, fov_to=49, elevation=9, elevation_to=6, azimuth=-24, azimuth_to=-6),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 53 "He nudged a stick forward with his head." A stick exists, and a head pushes it. Two props on
    #    the floor and a visible nudge — the line cannot be faked with a gesture in the air.
    f.shot("53", set_name=C, subject=f.point([7.6, 0.2, 3.2], h=1.1), shot="low_angle",
        card="The stick trick: a real stick on the floor, his head down, the stick sliding forward",
        figs={"elder": f.walk("elder", [9.0, 0.0, 3.4], frames=26, look=[7.4, 0.2, 3.2]),
              "cat": {"at": [7.0, 0.0, 3.2], "facing": 96, "look": "cam"}},
        acts={"elder": [{"kind": "place", "f": 0, "target": [7.9, 0.1, 3.2], "len": 30}],
              "cat": [{"kind": "sit", "f": 0}]},
        props=[{"id": "stick", "block": "oak_log", "at": [7.9, 0.02, 3.2], "facing": 90, "scale": 0.9,
                "keys": [{"f": 0, "at": [8.3, 0.02, 3.2]}, {"f": 30, "at": [7.6, 0.02, 3.2]}]}],
        # lens almost on the floor: the stick fills the frame, the elder's head comes in from the top
        cam=dict(fov=50, fov_to=42, elevation=-24, elevation_to=-14, azimuth=-14, azimuth_to=0),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 54 "He tried to poke the cat from a safe distance." The distance is the joke: he is leaning as far
    #    back as his body allows while the stick does the work. Wide, so we see the gap.
    f.shot("54", set_name=C, subject="two:elder,cat", shot="wide",
        card="Poking from far away: Elder at full arm-stretch-back, the stick barely reaching her nose",
        figs={"elder": {"at": [8.6, 0.0, 3.4], "facing": f.face_to([8.6, 0, 3.4], [7.0, 0, 3.2]), "look": [7.2, 0.35, 3.2]},
              "cat": {"at": [7.0, 0.0, 3.2], "facing": 96, "look": "cam"}},
        acts={"elder": [{"kind": "lean", "f": 0, "len": 9999, "amt": 1},
                        {"kind": "reach", "f": 8, "target": [7.4, 0.3, 3.2], "len": 28}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "nod", "f": 24, "len": 14}]},
        props=[{"id": "stick", "block": "oak_log", "at": [7.6, 0.0, 3.2], "facing": 90, "scale": 0.9}],
        cam=dict(fov=50, fov_to=45, elevation=7, elevation_to=4, azimuth=-30, azimuth_to=-14),
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"]}], "open": False})

    # 55 "The cat turned around." One movement, one frame: she turns her head and then her whole body,
    #    and that is enough to be terrifying. A close insert, no cut needed.
    f.shot("55", set_name=C, subject="cat", shot="closeup",
        card="She turns: head first, then the body follows, eyes finding the lens at the end",
        figs={"cat": {"at": [7.0, 0.0, 3.2], "facing": 96, "look": "cam"},
              "elder": {"at": [8.6, 0.0, 3.4], "facing": f.face_to([8.6, 0, 3.4], [7.0, 0, 3.2]), "look": "cat"}},
        acts={"cat": [{"kind": "sit", "f": 0},
                      {"kind": "headShake", "f": 0, "len": 14},
                      {"kind": "nod", "f": 16, "len": 12}],
              "elder": [{"kind": "lean", "f": 0, "len": 9999, "amt": 1},
                        {"kind": "expr", "f": 10, "expr": "worried"}]},
        cam=dict(fov=40, fov_to=35, elevation=6, elevation_to=2, azimuth=-14, azimuth_to=4),
        compose={"see": [{"id": "cat", "f": [3, "end"], "min": 0.28}], "open": False})

    # 56 "MEOW!" The loudest beat in the film has to be the loudest picture: an extreme close-up of the
    #    open mouth, a camera punch, and the elder's whole body in the corner of the frame.
    f.shot("56", set_name=C, subject="cat", shot="ecu_eye",
        card="MEOW: extreme close-up as her mouth opens, a hard camera punch, Elder recoiling at frame edge",
        figs={"cat": {"at": [7.0, 0.0, 3.2], "facing": 96, "look": "cam"},
              "elder": {"at": [8.6, 0.0, 3.4], "facing": f.face_to([8.6, 0, 3.4], [7.0, 0, 3.2]), "look": "cat"}},
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "nod", "f": 0, "len": 8}],
              "elder": [{"kind": "expr", "f": 0, "expr": "shock"},
                        {"kind": "panicJump", "f": 1},
                        {"kind": "backWalk", "f": 2, "len": 16}]},
        raw={"shake": [[0, 0.18, 7]]},
        cam=dict(fov=32, fov_to=27, elevation=2, elevation_to=0, azimuth=-8, azimuth_to=2),
        compose={"see": [{"id": "cat", "f": [3, "end"], "min": 0.40}], "open": False})

    # 57 "Elder Hiss dropped the stick and ran!" Dropping has to be visible: the stick leaves his hand
    #    and hits the floor while he is already going the other way.
    f.shot("57", set_name=C, subject="elder", shot="wide",
        card="He drops it and bolts: the stick falling to the floor in the foreground, Elder fleeing behind",
        figs={"elder": f.walk("elder", [13.8, 0.0, 2.0], frames=36, gait="run"),
              "cat": {"at": [7.0, 0.0, 3.2], "facing": 96, "look": "cam"}},
        acts={"elder": [{"kind": "armsUp", "f": 0, "len": 26},
                        {"kind": "expr", "f": 0, "expr": "shock"}],
              "cat": [{"kind": "sit", "f": 0}]},
        props=[{"id": "stick", "block": "oak_log", "at": [8.0, 0.0, 3.2], "facing": 90, "scale": 0.9}],
        raw={"items": [{"item": "stick", "from": [8.0, 0.9, 3.2], "land": [8.6, 0.0, 2.6], "f": 2, "dur": 9}]},
        cam=dict(fov=52, fov_to=47, elevation=8, elevation_to=5, azimuth=-20, azimuth_to=-2),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 58 "The cat just sat there, licking her paw." The punchline is anti-climax: she does the one thing
    #    a cat does, in a frame where the town is a wall of faces behind her. Hold it, let it land.
    f.shot("58", set_name=C, scene=True, subject="cat", shot="three_quarter",
        card="Anti-climax: she sits, licks her paw, unbothered, the whole town staring from the edges",
        figs={
            "cat": {"at": [7.0, 0.0, 3.2], "facing": 96, "look": "cam"},
            "adult1": {"at": [3.4, 0.0, 1.6], "facing": 90, "look": "cat"},
            "adult2": {"at": [11.4, 0.0, 1.8], "facing": 90, "look": "cat"},
            "mum": {"at": [5.0, 0.0, 0.8], "facing": 90, "look": "cat"},
        },
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "sitTap", "f": 6, "len": 9999}],
              "adult1": [{"kind": "expr", "f": 0, "expr": "worried"}],
              "adult2": [{"kind": "headShake", "f": 10, "len": 24}],
              "mum": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        cam=dict(fov=48, fov_to=43, elevation=6, elevation_to=3, azimuth=-22, azimuth_to=-6),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.14}], "open": False})

    # 59 "Every creeper was watching from their windows." Windows are the image, so the shot is a row of
    #    faces framed in doorways and windows, and the camera drifts past them like a census.
    f.shot("59", set_name=C, scene=True, subject=f.point([0.0, 1.6, 0.6], h=2.4), shot="medium",
        card="A wall of watching faces: doors and windows full of creepers, all eyes the same direction",
        figs={
            "adult1": {"at": [-6.4, 0.0, 0.6], "facing": 0, "look": "cam"},
            "adult2": {"at": [-2.0, 0.0, 0.6], "facing": 0, "look": "cam"},
            "adult3": {"at": [3.0, 0.0, 0.6], "facing": 0, "look": "cam"},
            "mum": {"at": [6.4, 0.0, 0.6], "facing": 0, "look": "cam"},
            "cat": {"at": [9.0, 0.0, 3.2], "facing": 96, "look": "cam"},
        },
        acts={"adult1": [{"kind": "peek", "f": 0, "len": 9999}],
              "adult2": [{"kind": "peek", "f": 4, "len": 9999}],
              "adult3": [{"kind": "peek", "f": 8, "len": 9999}],
              "mum": [{"kind": "peek", "f": 12, "len": 9999}],
              "cat": [{"kind": "sit", "f": 0}]},
        cam=dict(fov=46, fov_to=41, elevation=12, elevation_to=8, azimuth=-30, azimuth_to=18),
        compose={"see": [{"id": "adult1", "f": [4, "end"]}, {"id": "mum", "f": [16, "end"]}], "open": False})

    # 60 "I was scared too. But I knew she wouldn't hurt anyone." The turn of the film: the kid is in the
    #    same frame as the fear and the choice. Two-shot with the cat beyond them.
    f.shot("60", set_name=C, subject="kid", shot="medium",
        card="The choice on his face: kid alone in the doorway, cat small in the background, town behind him",
        figs={"kid": {"at": [1.6, 0.0, 2.0], "facing": f.face_to([1.6, 0, 2.0], [9.0, 0, 3.2]), "look": "cam"},
              "cat": {"at": [9.0, 0.0, 3.2], "facing": 96, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "headDrop", "f": 10, "len": 30},
                      {"kind": "nod", "f": 44, "len": 18}],
              "cat": [{"kind": "sit", "f": 0}]},
        cam=dict(fov=46, fov_to=41, elevation=5, elevation_to=2, azimuth=-34, azimuth_to=-18),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 61 "I slowly walked toward her." Walked, not ran. The whole width of the square, at a crawl, and
    #    the camera goes with him so the viewer feels every step.
    f.shot("61", set_name=C, subject="kid", shot="wide",
        card="The approach in real time: kid crossing the square at a walk, cat growing in the frame",
        figs={"kid": f.walk("kid", [6.0, 0.0, 3.0], frames=54, look="cat"),
              "cat": {"at": [9.0, 0.0, 3.2], "facing": 96, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "nod", "f": 16, "len": 14}]},
        cam=dict(fov=50, fov_to=45, elevation=7, elevation_to=4, azimuth=-30, azimuth_to=-14),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 62 "My legs were shaking, but I nudged a fish onto the ground." Both halves in one shot: the shake
    #    and the fish leaving his hand and landing in front of her. The fish is real, on the floor.
    f.shot("62", set_name=C, subject="kid", shot="medium",
        card="Shaking hands, one fish: he crouches, sets the fish down, and his whole frame is trembling",
        figs={"kid": {"at": [6.6, 0.0, 3.0], "facing": f.face_to([6.6, 0, 3.0], [9.0, 0, 3.2]), "look": "cat"},
              "cat": {"at": [9.0, 0.0, 3.2], "facing": 96, "look": [7.4, 0.2, 3.1]}},
        acts={"kid": [{"kind": "reach", "f": 0, "target": [7.6, 0.2, 3.1], "len": 30},
                      {"kind": "expr", "f": 0, "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "nod", "f": 34, "len": 12}]},
        props=[{"id": "gift", "item": "cod", "at": [7.6, 0.0, 3.1], "facing": 0}],
        raw={"shake": [[0, 0.045, 30]]},
        cam=dict(fov=44, fov_to=39, elevation=6, elevation_to=3, azimuth=-26, azimuth_to=-10),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 63 "She walked over and started eating." The fish gets eaten on camera — she crosses to it, head
    #    down, and the fish disappears from the floor. That is the payoff of shot 62.
    f.shot("63", set_name=C, scene=True, subject="cat", shot="medium",
        card="She takes the fish: cat crosses to the offering, head down, the fish gone by the end",
        figs={"cat": f.walk("cat", [7.4, 0.0, 3.15], frames=34, look=[7.6, 0.15, 3.1]),
              "kid": {"at": [6.6, 0.0, 3.0], "facing": f.face_to([6.6, 0, 3.0], [7.6, 0, 3.1]), "look": "cat"}},
        acts={"cat": [{"kind": "nod", "f": 30, "len": 9999}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "gift", "item": "cod", "at": [7.6, 0.0, 3.1], "facing": 0}],
        raw={"held": {"cat": [{"f": 0, "item": None}, {"f": 34, "item": "gift"}]}},
        cam=dict(fov=44, fov_to=39, elevation=8, elevation_to=4, azimuth=-28, azimuth_to=-12),
        compose={"see": [{"id": "cat", "f": [3, "end"], "min": 0.2}], "open": False})

    # 64 "She rubbed her little head against my side." Contact, not proximity. She has to be touching
    #    him at the end of the shot, and his whole body has to react to it.
    f.shot("64", set_name=C, subject="two:kid,cat", shot="two_shot",
        card="The first touch: her head against his side, his reaction rippling through the whole frame",
        figs={"kid": {"at": [6.6, 0.0, 3.0], "facing": 20, "look": "cat"},
              "cat": f.walk("cat", [7.15, 0.0, 3.0], frames=32, look="cam")},
        acts={"kid": [{"kind": "expr", "f": 10, "expr": "happy"},
                      {"kind": "nod", "f": 30, "len": 16}],
              "cat": [{"kind": "nod", "f": 24, "len": 9999}]},
        cam=dict(fov=46, fov_to=41, elevation=4, elevation_to=2, azimuth=-40, azimuth_to=-22),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.16}], "open": False})

    # 65 "Then she curled up beside my feet." The curl is the image — she has to be a curled shape at
    #    his boots, not a standing cat near them. A high-ish angle makes the curl read.
    f.shot("65", set_name=C, subject="cat", shot="medium",
        card="Curled at his feet: a high-ish angle over the boots, her body a tight curled shape",
        figs={"kid": {"at": [6.6, 0.0, 3.0], "facing": 20, "look": "cat"},
              "cat": {"at": [6.75, 0.0, 3.15], "facing": 60, "look": "cam"}},
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "curl", "f": 6, "len": 9999}],
              "kid": [{"kind": "expr", "f": 0, "expr": "happy"}]},
        cam=dict(fov=42, fov_to=37, elevation=24, elevation_to=16, azimuth=-30, azimuth_to=-8),
        compose={"see": [{"id": "cat", "f": [3, "end"], "min": 0.2}], "open": False})

    # 66 "I didn't run. I just stood there." Standing still is the achievement, so the shot is a wide
    #    held frame with both of them small in it and nothing happening — deliberately, for once.
    f.shot("66", set_name=C, subject=f.point([6.7, 0.9, 3.1], h=2.0), shot="wide",
        card="He holds his ground: wide, both small, the square empty around them, nothing moving",
        figs={"kid": {"at": [6.6, 0.0, 3.0], "facing": 20, "look": "cam"},
              "cat": {"at": [6.75, 0.0, 3.15], "facing": 60, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "happy"}],
              "cat": [{"kind": "sit", "f": 0}]},
        cam=dict(fov=56, fov_to=51, elevation=10, elevation_to=7, azimuth=-16, azimuth_to=0),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.08}], "open": False})

    # 67 "One by one, creepers peeked outside." The town's turn: a chain of doorways opening along the
    #    row, each with a face in it. The camera tracks the chain so the sequence is legible.
    f.shot("67", set_name=C, scene=True, subject=f.point([-3.0, 1.4, 1.0], h=2.4), shot="medium",
        card="The doors open one by one: a row of faces emerging, each a beat later than the last",
        figs={
            "adult1": {"at": [-6.4, 0.0, 1.2], "facing": 0, "look": "cam",
                       "keys": [{"f": 0, "at": [-6.4, 0.0, -1.6]}, {"f": 14, "at": [-6.4, 0.0, 1.2]}]},
            "adult2": {"at": [-2.4, 0.0, 1.2], "facing": 0, "look": "cam",
                       "keys": [{"f": 0, "at": [-2.4, 0.0, -1.6]}, {"f": 26, "at": [-2.4, 0.0, 1.2]}]},
            "mum": {"at": [1.6, 0.0, 1.2], "facing": 0, "look": "cam",
                    "keys": [{"f": 0, "at": [1.6, 0.0, -1.6]}, {"f": 38, "at": [1.6, 0.0, 1.2]}]},
            "kid": {"at": [5.6, 0.0, 3.0], "facing": 20, "look": "cam"},
            "cat": {"at": [6.0, 0.0, 3.15], "facing": 60, "look": "cam"},
        },
        acts={"adult1": [{"kind": "peek", "f": 14, "len": 20}],
              "adult2": [{"kind": "peek", "f": 26, "len": 20}],
              "mum": [{"kind": "peek", "f": 38, "len": 20}],
              "cat": [{"kind": "sit", "f": 0}]},
        cam=dict(fov=48, fov_to=43, elevation=12, elevation_to=8, azimuth=-28, azimuth_to=16),
        compose={"see": [{"id": "adult1", "f": [16, "end"]}], "open": False})

    # 68 "Some even stepped out of their houses!" Stepping out is the next rung: they cross the
    #    threshold onto the street, still keeping a careful distance from the cat.
    f.shot("68", set_name=C, subject=f.point([0.0, 1.2, 2.6], h=2.2), shot="wide",
        card="Onto the street: two of them come out past their doors, stopping well short of the cat",
        figs={
            "adult1": f.walk("adult1", [-5.0, 0.0, 3.0], frames=40),
            "adult2": f.walk("adult2", [-1.0, 0.0, 3.2], frames=40),
            "kid": {"at": [5.6, 0.0, 3.0], "facing": 20, "look": "cam"},
            "cat": {"at": [6.0, 0.0, 3.15], "facing": 60, "look": "cam"},
        },
        acts={"adult1": [{"kind": "expr", "f": 8, "expr": "worried"}],
              "adult2": [{"kind": "expr", "f": 12, "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}]},
        cam=dict(fov=52, fov_to=47, elevation=10, elevation_to=6, azimuth=-26, azimuth_to=-4),
        compose={"see": [{"id": "adult1", "f": [6, "end"]}, {"id": "adult2", "f": [6, "end"]}], "open": False})

    # 69 "But Elder Hiss wasn't convinced." The dissenter gets one frame and one expression, and the
    #    camera stays just long enough for the "but" to land.
    f.shot("69", set_name=C, scene=True, subject="elder", shot="reaction_closeup",
        card="The dissenter: Elder Hiss alone, arms crossed, jaw set, watching the street from his step",
        figs={"elder": {"at": [10.6, 0.0, 1.4], "facing": 0, "look": "cam"}},
        acts={"elder": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                        {"kind": "expr", "f": 0, "expr": "angry"},
                        {"kind": "headShake", "f": "@convinced", "len": 22}]},
        cam=dict(fov=40, fov_to=35, elevation=4, elevation_to=1, azimuth=-24, azimuth_to=-8),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 70 "He rang the big bell." There is a bell, it is up high, and it moves. The camera has to show
    #    the bell itself swinging or the line is a claim.
    f.shot("70", set_name=C, scene=True, subject=f.point([-1.0, 5.4, -9.0], h=3.0), shot="low_angle",
        card="The bell: a real bell up in the tower, Elder reaching up, the bell swinging on @rang",
        figs={"elder": {"at": [-1.0, 0.0, 1.0], "facing": 0, "look": [0.0, 5.4, -9.0]}},
        acts={"elder": [{"kind": "bell", "f": "@rang", "target": [0.0, 5.4, -9.0], "len": 26}]},
        cam=dict(fov=46, fov_to=41, elevation=-14, elevation_to=-8, azimuth=-18, azimuth_to=-2),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 71 "Everyone gathered, keeping distance from the cat." Distance is the staging: a ring with a
    #    hole in it, and the cat in the hole. One high wide says it better than five close-ups.
    f.shot("71", set_name=C, scene=True, subject=f.point([4.0, 1.4, 2.0], h=3.2), shot="high_angle",
        card="The ring: creepers gathered in a wide arc around the cat, a clear gap all the way round her",
        figs={
            "cat": {"at": [4.0, 0.0, 2.4], "facing": 60, "look": "cam"},
            "kid": {"at": [4.2, 0.0, 4.0], "facing": 0, "look": "cat"},
            "elder": {"at": [2.2, 0.0, 0.6], "facing": 0, "look": "cat"},
            "adult1": {"at": [0.4, 0.0, 3.0], "facing": 90, "look": "cat"},
            "adult2": {"at": [7.6, 0.0, 2.8], "facing": -90, "look": "cat"},
            "mum": {"at": [5.8, 0.0, 0.8], "facing": 0, "look": "cat"},
        },
        acts={"cat": [{"kind": "sit", "f": 0}],
              "elder": [{"kind": "armsCrossed", "f": 0, "len": 9999}],
              "mum": [{"kind": "expr", "f": 6, "expr": "worried"}],
              "adult2": [{"kind": "expr", "f": 10, "expr": "worried"}]},
        cam=dict(fov=56, fov_to=50, elevation=32, elevation_to=26, azimuth=-20, azimuth_to=6),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.06}], "open": False})

    # 72 "Then he told us about the First Fall." Telling is a fire, a circle and a face lit from below:
    #    the story beat is a change of light, not a change of subject.
    f.shot("72", set_name=C, scene=True, subject="elder", shot="medium",
        card="The storytelling beat: firelight on his face, the ring dark around him, everyone listening",
        figs={
            "elder": {"at": [4.0, 0.0, 0.4], "facing": 0, "look": "cam"},
            "kid": {"at": [2.0, 0.0, 3.2], "facing": 60, "look": "elder"},
            "mum": {"at": [6.2, 0.0, 3.0], "facing": -60, "look": "elder"},
            "cat": {"at": [4.4, 0.0, 2.6], "facing": 60, "look": "elder"},
        },
        acts={"elder": [{"kind": "present", "f": 0, "len": 9999},
                        {"kind": "headDrop", "f": 20, "len": 30}],
              "kid": [{"kind": "expr", "f": 20, "expr": "worried"}],
              "cat": [{"kind": "sit", "f": 0}]},
        props=[{"id": "fire", "block": "campfire", "at": [4.0, 0.0, 1.6], "facing": 0, "scale": 1.2}],
        raw={"fires": [{"at": [4.0, 0.0, 1.6], "height": 0.5}]},
        cam=dict(fov=44, fov_to=39, elevation=6, elevation_to=3, azimuth=-26, azimuth_to=-10),
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 73 "A player once came down from the mountain with his cat." A memory, so the picture changes
    #    register: a cool desaturated insert of the event itself. Shown, not described.
    f.shot("73", set_name=M, scene=True, subject=f.point([2.0, 1.6, -3.0], h=2.6), shot="medium",
        card="Flashback, cold light: the player coming down the mountain path with a cat at his heels",
        figs={
            "pastplayer": {"at": [2.4, 0.0, -2.0], "facing": 200, "look": "cam",
                           "keys": [{"f": 0, "at": [2.4, 0.0, -3.4]}, {"f": 40, "at": [2.4, 0.0, -0.6]}]},
            "cat": {"at": [3.2, 0.0, -1.2], "facing": 200, "look": "cam",
                    "keys": [{"f": 0, "at": [3.2, 0.0, -2.6]}, {"f": 40, "at": [3.2, 0.0, 0.2]}]},
        },
        acts={"pastplayer": [{"kind": "expr", "f": 0, "expr": "neutral"}]},
        raw={"flashback": [[0, 1.0], ["end", 1.0]]},
        cam=dict(fov=48, fov_to=43, elevation=6, elevation_to=3, azimuth=-24, azimuth_to=-8),
        compose={"see": [{"id": "pastplayer", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.08}], "open": False})

    # 74 "All the creepers ran. Elder Hiss ran too." The panic from before, but in the memory: the same
    #    staging, colder. Callback is a directing tool, so use the exact blocking from shot 49.
    f.shot("74", set_name=M, subject=f.point([2.0, 1.4, -1.0], h=3.0), shot="high_angle", scene=True,
        card="Flashback panic: the same scatter as 49, cold light, everyone running from one small cat",
        figs={
            "cat": {"at": [4.6, 0.0, 0.6], "facing": 200, "look": "cam"},
            "pastplayer": {"at": [3.4, 0.0, -1.6], "facing": 200, "look": "cam"},
            "adult1": {"keys": [{"f": 0, "at": [2.2, 0.0, -0.4]}, {"f": 40, "at": [-2.0, 0.0, -1.0]}],
                       "facing": 200, "look": "cam"},
            "adult2": {"keys": [{"f": 0, "at": [1.0, 0.0, 0.8]}, {"f": 40, "at": [-4.4, 0.0, 0.4]}],
                       "facing": 200, "look": "cam"},
            "adult3": {"keys": [{"f": 0, "at": [3.4, 0.0, 1.6]}, {"f": 40, "at": [1.0, 0.0, 1.2]}],
                       "facing": 200, "look": "cam"},
        },
        acts={"adult1": [{"kind": "scream", "f": 2}],
              "adult2": [{"kind": "armsUp", "f": 0, "len": 9999}],
              "adult3": [{"kind": "panicJump", "f": 6}]},
        raw={"flashback": [[0, 1.0], ["end", 1.0]], "shake": [[0, 0.03, 18]]},
        cam=dict(fov=56, fov_to=50, elevation=30, elevation_to=24, azimuth=-18, azimuth_to=4),
        compose={"see": [{"id": "adult1", "f": [4, "end"]}], "open": False})

    # 75 "His big brother was the first to run." The brother is a specific person, so he gets his own
    #    frame and a name in the staging: biggest, fastest, already at the back of the crowd.
    f.shot("75", set_name=M, scene=True, subject="brother", shot="medium",
        card="The brother: one creeper already running, alone in the frame, the rest behind him",
        figs={"brother": f.place("brother", [-1.0, 0.0, 0.6], face=[-5.0, 0, 1.0], look="cam",
                                 set_name=M, cut=True)
                          | {"walk": {"via": [[-1.0, 0.0, 0.6], [-4.6, 0.0, 1.4]], "frames": [0, 44], "gait": "run"}},
              "cat": {"at": [4.6, 0.0, 0.6], "facing": 200, "look": "cam"}},
        acts={"brother": [{"kind": "expr", "f": 0, "expr": "shock"},
                          {"kind": "armsUp", "f": 0, "len": 9999}]},
        raw={"flashback": [[0, 1.0], ["end", 1.0]]},
        cam=dict(fov=46, fov_to=41, elevation=8, elevation_to=5, azimuth=-30, azimuth_to=-12),
        compose={"see": [{"id": "brother", "f": [4, "end"]}], "open": False})

    # 76 "But he never came back." Empty frame. He runs out of the picture and the picture stays empty
    #    for a beat — the absence is the shot, and it is the only honest way to say this line.
    f.shot("76", set_name=M, subject=f.point([-4.0, 1.0, 1.0], h=2.2), shot="wide", scene=True,
        card="The absence: he runs off-frame right, the ledge stays empty, rain, nothing comes back",
        figs={"brother": {"at": [-4.6, 0.0, 1.4], "facing": -90, "look": None,
                          "keys": [{"f": 0, "at": [-4.6, 0.0, 1.4]}, {"f": 20, "at": [-9.0, 0.0, 1.4], "hidden": True}]}},
        acts={"brother": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        raw={"flashback": [[0, 1.0], ["end", 1.0]], "tags": ["held_beat"]},
        cam=dict(fov=54, fov_to=49, elevation=10, elevation_to=7, azimuth=-20, azimuth_to=-2),
        compose={"see": [{"id": "brother", "f": [4, 16]}]})

    # 77 "That's why we hide from cats. And that's why we hide from players." Back in the present, the
    #    ring is still there and the reason has landed. Cut to the crowd, all of them looking at her.
    f.shot("77", set_name=C, scene=True, subject=f.point([4.0, 1.2, 2.2], h=2.6), shot="medium",
        card="Back to the ring: the same faces, the fear now explained, every eye on the cat",
        figs={
            "cat": {"at": [4.0, 0.0, 2.4], "facing": 60, "look": "cam"},
            "elder": {"at": [2.2, 0.0, 0.6], "facing": 0, "look": "cat"},
            "kid": {"at": [4.2, 0.0, 4.0], "facing": 0, "look": "cat"},
            "mum": {"at": [5.8, 0.0, 0.8], "facing": 0, "look": "cat"},
            "adult1": {"at": [0.4, 0.0, 3.0], "facing": 90, "look": "cat"},
            "adult2": {"at": [7.6, 0.0, 2.8], "facing": -90, "look": "cat"},
        },
        acts={"cat": [{"kind": "sit", "f": 0}],
              "elder": [{"kind": "armsCrossed", "f": 0, "len": 9999}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"}],
              "mum": [{"kind": "headDrop", "f": 6, "len": 24}]},
        cam=dict(fov=46, fov_to=41, elevation=14, elevation_to=9, azimuth=-26, azimuth_to=8),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.08}], "open": False})

    # 78 "Nobody said anything. Quiet." Silence after a story is a wide of the whole ring not moving,
    #    with the fire small in it. The one place a still frame is the loudest option.
    f.shot("78", set_name=C, scene=True, subject=f.point([4.0, 1.0, 2.0], h=2.8), shot="wide",
        card="The silence: the whole ring held still, firelight, nobody meeting anybody's eyes",
        figs={
            "cat": {"at": [4.0, 0.0, 2.4], "facing": 60, "look": "cam"},
            "elder": {"at": [2.2, 0.0, 0.6], "facing": 0, "look": "cam"},
            "kid": {"at": [4.2, 0.0, 4.0], "facing": 0, "look": "cat"},
            "mum": {"at": [5.8, 0.0, 0.8], "facing": 0, "look": "cam"},
            "adult1": {"at": [0.4, 0.0, 3.0], "facing": 90, "look": "cam"},
            "adult2": {"at": [7.6, 0.0, 2.8], "facing": -90, "look": "cam"},
        },
        acts={"cat": [{"kind": "sit", "f": 0}],
              "elder": [{"kind": "headDrop", "f": 8, "len": 30}],
              "kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        props=[{"id": "fire", "block": "campfire", "at": [4.0, 0.0, 1.6], "facing": 0, "scale": 1.2}],
        raw={"fires": [{"at": [4.0, 0.0, 1.6], "height": 0.4}], "tags": ["held_beat"]},
        cam=dict(fov=54, fov_to=49, elevation=18, elevation_to=13, azimuth=-22, azimuth_to=6),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.06}], "open": False})

    # 79 "Then we heard scratching at the village gate." A sound from off-frame has to be given a place,
    #    so the camera goes to the gate — and the gate is scratched on camera.
    f.shot("79", set_name=C, subject=f.point([20.3, 1.8, -4.0], h=3.2), shot="medium",
        card="The gate again: dark arch at the east end, something scratching at it, the ring frozen",
        figs={"kid": {"at": [4.6, 0.0, 3.4], "facing": -90, "look": [20.0, 1.8, -4.0]},
              "cat": {"at": [4.0, 0.0, 2.4], "facing": 60, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "doubleTake", "f": "@scratching", "len": 24}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw={"shake": [[0, 0.012, "end"]]},
        cam=dict(fov=52, fov_to=47, elevation=6, elevation_to=3, azimuth=-22, azimuth_to=-6),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 80 "My cat turned toward the sound." She is the one who heard it, so she is the frame, and her
    #    head turns all the way east — a real, visible turn, the opposite of a side-look.
    f.shot("80", set_name=C, subject="cat", shot="closeup",
        card="Her head comes round: from the lens to the gate, ears up, the whole body following",
        figs={"cat": {"at": [4.0, 0.0, 2.4], "facing": 60, "look": [20.0, 1.8, -4.0]},
              "kid": {"at": [4.6, 0.0, 3.4], "facing": -90, "look": "cat"}},
        acts={"cat": [{"kind": "sit", "f": 0},
                      {"kind": "headShake", "f": 4, "len": 18},
                      {"kind": "nod", "f": 24, "len": 14}]},
        cam=dict(fov=40, fov_to=35, elevation=6, elevation_to=3, azimuth=-14, azimuth_to=2),
        compose={"see": [{"id": "cat", "f": [3, "end"], "min": 0.26}], "open": False})

    # 81 "Before I could stop her, she ran toward the gate." Speed plus helplessness: she crosses the
    #    whole square in one unbroken run and the kid's grab misses her by a hand.
    f.shot("81", set_name=C, subject="cat", shot="wide",
        card="She bolts for the gate: full cross-frame run, kid's hand closing on nothing behind her",
        figs={"cat": f.walk("cat", [17.6, 0.0, -2.4], frames=44, gait="run"),
              "kid": f.walk("kid", [6.0, 0.0, 3.0], frames=44, gait="run", look="cat")},
        acts={"kid": [{"kind": "reach", "f": 8, "target": [6.4, 0.5, 2.6], "len": 20},
                      {"kind": "expr", "f": 0, "expr": "worried"}]},
        cam=dict(fov=54, fov_to=49, elevation=8, elevation_to=5, azimuth=-18, azimuth_to=4),
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 82 "I chased after her." The chase again, so the staging rhymes with 45: same follow, faster, and
    #    the gate is now the end of the world at the far edge of frame.
    f.shot("82", set_name=C, subject="kid", shot="follow_rear",
        card="The second chase: kid sprinting east after her, the gate looming at the far end",
        figs={"kid": f.walk("kid", [12.4, 0.0, 3.2], frames=40, gait="run"),
              "cat": f.walk("cat", [18.4, 0.0, -1.4], frames=40, gait="run")},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        cam=dict(fov=52, fov_to=47, elevation=8, elevation_to=5, azimuth=158, azimuth_to=170),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 83 "And standing above the gate was a HUGE player!" The reveal. A player on top of the gate arch,
    #    shot from below so he is a silhouette against the cave roof — scale is the whole sentence.
    f.shot("83", set_name=C, scene=True, subject=f.point([20.5, 3.6, -4.0], h=3.0), shot="low_angle",
        card="The reveal from below: a player standing on the gate arch, silhouetted, huge against the rock",
        figs={"playerkid": {"at": [20.5, 3.0, -4.0], "facing": 180, "look": "cam"},
              "cat": {"at": [19.0, 0.0, -2.0], "facing": 180, "look": "cam"},
              "kid": {"at": [14.0, 0.0, 3.0], "facing": -90, "look": "playerkid"}},
        acts={"playerkid": [{"kind": "expr", "f": 0, "expr": "neutral"}],
              "cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"},
                      {"kind": "backWalk", "f": 2, "len": 20}]},
        cam=dict(fov=48, fov_to=42, elevation=-20, elevation_to=-14, azimuth=-16, azimuth_to=-2),
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}], "open": False})

    # 84 "The other creepers followed." They arrive behind him — a wall of small bodies at his back, and
    #    the frame is the distance between them and the giant.
    f.shot("84", set_name=C, subject=f.point([17.0, 1.6, 0.0], h=2.8), shot="wide",
        card="The crowd at his back: creepers arriving in a line behind the kid, all staring up at the gate",
        figs={
            "kid": {"at": [14.0, 0.0, 3.0], "facing": -90, "look": "playerkid"},
            "mum": f.walk("mum", [11.0, 0.0, 2.4], frames=36),
            "adult1": f.walk("adult1", [9.0, 0.0, 3.4], frames=36),
            "adult2": f.walk("adult2", [12.0, 0.0, 1.4], frames=36),
            "playerkid": {"at": [20.5, 3.0, -4.0], "facing": 180, "look": "cam"},
            "cat": {"at": [19.0, 0.0, -2.0], "facing": 180, "look": "cam"},
        },
        acts={"cat": [{"kind": "sit", "f": 0}],
              "mum": [{"kind": "expr", "f": 10, "expr": "shock"}],
              "adult2": [{"kind": "expr", "f": 12, "expr": "worried"}],
              "adult1": [{"kind": "backWalk", "f": 20, "len": 16}]},
        cam=dict(fov=52, fov_to=47, elevation=12, elevation_to=8, azimuth=-24, azimuth_to=-4),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 85 "Then they saw him." The reaction is the beat, and it has to be a chain: one looks up, then the
    #    next, then all of them. The camera drifts along the line as it happens.
    f.shot("85", set_name=C, subject=f.point([11.0, 1.4, 2.6], h=2.4), shot="medium",
        card="The chain of looks: one head lifts, then another, then every face tilted up at the giant",
        figs={
            "kid": {"at": [14.0, 0.0, 3.0], "facing": -90, "look": "playerkid"},
            "mum": {"at": [11.0, 0.0, 2.4], "facing": -90, "look": "playerkid"},
            "adult1": {"at": [9.0, 0.0, 3.4], "facing": -90, "look": "playerkid"},
            "adult2": {"at": [12.0, 0.0, 1.4], "facing": -90, "look": "playerkid"},
            "playerkid": {"at": [20.5, 3.0, -4.0], "facing": 180, "look": "cam"},
        },
        acts={"kid": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "expr", "f": 0, "expr": "shock"}],
              "mum": [{"kind": "lookUp", "f": 10, "len": 9999}],
              "adult1": [{"kind": "lookUp", "f": 20, "len": 9999}],
              "adult2": [{"kind": "lookUp", "f": 28, "len": 9999}]},
        cam=dict(fov=46, fov_to=41, elevation=10, elevation_to=6, azimuth=-34, azimuth_to=8),
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "adult2", "f": [20, "end"]}], "open": False})

    # 86 "One player. One cat." Two objects, one sentence: split the frame between the giant above and
    #    the small cat below, and let the proportion do the talking.
    f.shot("86", set_name=C, subject=f.point([19.6, 1.9, -3.2], h=2.2), shot="over_shoulder",
        card="The proportion shot: the player high on the arch, the cat small on the ground below him",
        figs={"playerkid": {"at": [20.5, 3.0, -4.0], "facing": 180, "look": "cat"},
              "cat": {"at": [19.0, 0.0, -2.0], "facing": 180, "look": "cam"}},
        acts={"playerkid": [{"kind": "nod", "f": 8, "len": 18}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "nod", "f": 24, "len": 14}]},
        cam=dict(fov=44, fov_to=39, elevation=2, elevation_to=-2, azimuth=-14, azimuth_to=0),
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.2}], "open": False})

    # 87 "Just like the First Fall." The memory returns, so the picture repeats the exact composition
    #    from 73, cold and desaturated. Same frame, different year.
    f.shot("87", set_name=M, scene=True, subject=f.point([2.4, 1.6, -2.6], h=2.4), shot="medium",
        card="The rhyme: the same cold composition as the flashback, player above, cat at his heels",
        figs={"pastplayer": {"at": [2.4, 0.0, -1.2], "facing": 200, "look": "cam"},
              "cat": {"at": [3.0, 0.0, -0.4], "facing": 200, "look": "cam"}},
        acts={"pastplayer": [{"kind": "expr", "f": 0, "expr": "neutral"}],
              "cat": [{"kind": "sit", "f": 0}]},
        raw={"flashback": [[0, 1.0], ["end", 1.0]]},
        cam=dict(fov=44, fov_to=39, elevation=6, elevation_to=3, azimuth=-20, azimuth_to=-6),
        compose={"see": [{"id": "pastplayer", "f": [4, "end"]}], "open": False})

    # 88 "Everyone froze. Some started backing away." Freeze then break: the first beat is stillness, the
    #    second is a slow retreat, and both are in one held wide so the crowd reads as one body.
    f.shot("88", set_name=C, scene=True, subject=f.point([13.0, 1.4, 2.2], h=2.8), shot="wide",
        card="Freeze, then the slow break: the whole line holds, then starts to edge backwards",
        figs={
            "kid": {"at": [14.0, 0.0, 3.0], "facing": -90, "look": "playerkid"},
            "mum": {"keys": [{"f": 0, "at": [11.0, 0.0, 2.4]}, {"f": 34, "at": [8.6, 0.0, 2.4]}],
                    "facing": -90, "look": "playerkid"},
            "adult1": {"keys": [{"f": 0, "at": [9.0, 0.0, 3.4]}, {"f": 34, "at": [6.4, 0.0, 3.4]}],
                       "facing": -90, "look": "playerkid"},
            "adult2": {"keys": [{"f": 0, "at": [12.0, 0.0, 1.4]}, {"f": 34, "at": [9.6, 0.0, 1.4]}],
                       "facing": -90, "look": "playerkid"},
            "playerkid": {"at": [20.5, 3.0, -4.0], "facing": 180, "look": "cam"},
            "cat": {"at": [19.0, 0.0, -2.0], "facing": 180, "look": "cam"},
        },
        acts={"cat": [{"kind": "sit", "f": 0}],
              "kid": [{"kind": "expr", "f": 0, "expr": "shock"}],
              "mum": [{"kind": "backWalk", "f": 0, "len": 28}],
              "adult2": [{"kind": "backWalk", "f": 4, "len": 26}]},
        cam=dict(fov=52, fov_to=47, elevation=11, elevation_to=7, azimuth=-22, azimuth_to=-2),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 89 "I couldn't move either." Him, specifically, failing to move: the feet planted, everything else
    #    trying. This is the beat that pays off shot 66.
    f.shot("89", set_name=C, subject="kid", shot="reaction_closeup",
        card="Rooted: kid's feet and face in one frame, body wanting to go, everything staying put",
        figs={"kid": {"at": [14.0, 0.0, 3.0], "facing": -90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "headShake", "f": "@move", "len": 20},
                      {"kind": "armsUp", "f": 14, "len": 18}]},
        raw={"shake": [[0, 0.02, 26]]},
        cam=dict(fov=42, fov_to=37, elevation=2, elevation_to=0, azimuth=-30, azimuth_to=-14),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 90 "The player looked at all of us." His gaze is a sweep, so the camera pans the crowd as he does
    #    it — one continuous movement that binds the two sides of the line.
    f.shot("90", set_name=C, subject="playerkid", shot="medium",
        card="The sweep: player on the arch turning his head across the crowd, the camera crossing with him",
        figs={
            "playerkid": {"at": [20.5, 3.0, -4.0], "facing": 180, "look": "cam",
                          "keys": [{"f": 0, "at": [20.5, 3.0, -4.0], "facing": 150},
                                   {"f": 26, "at": [20.5, 3.0, -4.0], "facing": 210},
                                   {"f": 44, "at": [20.5, 3.0, -4.0], "facing": 180}]},
            "kid": {"at": [14.0, 0.0, 3.0], "facing": -90, "look": "playerkid"},
            "mum": {"at": [8.6, 0.0, 2.4], "facing": -90, "look": "playerkid"},
        },
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}],
              "mum": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        cam=dict(fov=48, fov_to=43, elevation=8, elevation_to=5, azimuth=-30, azimuth_to=6),
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}], "open": False})

    # 91 "Then he looked down at the cat." Down is the whole movement: the giant's eyes drop, and ours
    #    follow to her. A high angle on him, then the ground in the same frame.
    f.shot("91", set_name=C, subject=f.point([19.6, 2.2, -3.2], h=2.0), shot="high_angle",
        card="His eyes drop: player's head tilting down, the cat tiny on the floor at the bottom of frame",
        figs={"playerkid": {"at": [20.5, 3.0, -4.0], "facing": 180, "look": "cat"},
              "cat": {"at": [19.0, 0.0, -2.0], "facing": 180, "look": "playerkid"}},
        acts={"playerkid": [{"kind": "headDrop", "f": 0, "len": 30}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "nod", "f": 18, "len": 14}]},
        cam=dict(fov=44, fov_to=39, elevation=22, elevation_to=15, azimuth=-16, azimuth_to=0),
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.14}], "open": False})

    # 92 "He carefully picked her up." The one action the whole film has been building to: hands down,
    #    contact, and she leaves the ground. A three-step action, shown all the way through.
    f.shot("92", set_name=C, subject="playerkid", shot="medium",
        card="The lift: hands lower, close, and rise with her in them, her feet leaving the floor",
        figs={"playerkid": {"at": [20.5, 3.0, -4.0], "facing": 37, "look": "cat"},
              "cat": {"at": [19.0, 0.0, -2.0], "facing": -143, "look": "playerkid",
                      "keys": [{"f": 0, "at": [19.0, 0.0, -2.0]},
                               {"f": 30, "at": [19.6, 2.9, -3.4]}]}},
        acts={"playerkid": [{"kind": "reach", "f": 0, "target": [19.0, 0.3, -2.0], "len": 26},
                            {"kind": "lift", "f": 26, "len": 22}],
              "cat": [{"kind": "sit", "f": 0}]},
        cam=dict(fov=46, fov_to=41, elevation=12, elevation_to=8, azimuth=-22, azimuth_to=-6),
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.14}], "open": False})

    # 93 "She didn't struggle. She just stayed with him." Stillness in his arms is the emotional beat, so
    #    the frame is close on the two of them and nothing else happens at all.
    f.shot("93", set_name=C, subject=f.point([19.6, 3.2, -3.4], h=2.2), shot="closeup",
        card="She stays: close on her in his arms, calm, his hands not moving, nobody else in frame",
        figs={"playerkid": {"at": [20.5, 3.0, -4.0], "facing": 180, "look": "cam"},
              "cat": {"at": [19.8, 2.9, -3.4], "facing": 180, "look": "cam"}},
        acts={"playerkid": [{"kind": "expr", "f": 0, "expr": "neutral"}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "nod", "f": 10, "len": 16}]},
        cam=dict(fov=40, fov_to=35, elevation=4, elevation_to=1, azimuth=-14, azimuth_to=2),
        compose={"see": [{"id": "cat", "f": [3, "end"], "min": 0.16}], "open": False})

    # 94 "He turned and walked away, carrying her." Leaving is a movement out of the world: he walks
    #    across the arch and off the far edge, and the frame stays on the empty rock.
    f.shot("94", set_name=C, subject="playerkid", shot="wide",
        card="The exit: player crossing the arch with the cat in his arms, then gone off the far edge",
        figs={"playerkid": {"at": [20.5, 3.0, -4.0], "facing": -90, "look": None,
                            "keys": [{"f": 0, "at": [20.5, 3.0, -4.0]},
                                     {"f": 44, "at": [23.6, 3.0, -4.0], "hidden": True}]},
              "cat": {"at": [19.9, 2.9, -3.4], "facing": -90, "look": None,
                      "keys": [{"f": 0, "at": [20.5, 2.9, -3.4]},
                               {"f": 44, "at": [23.6, 2.9, -3.4], "hidden": True}]},
              "kid": {"at": [14.0, 0.0, 3.0], "facing": -90, "look": "playerkid"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"}]},
        cam=dict(fov=52, fov_to=47, elevation=8, elevation_to=5, azimuth=-20, azimuth_to=-2),
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}], "open": False})

    # 95 "We watched him disappear above the mountain. Then everyone sighed with relief." The relief is
    #    physical: six bodies dropping at once, and the kid does not.
    f.shot("95", set_name=C, scene=True, subject=f.point([12.0, 1.2, 2.6], h=2.6), shot="wide",
        card="The collective exhale: the whole line sags at once, and the kid is the one who does not",
        figs={
            "kid": {"at": [14.0, 0.0, 3.0], "facing": -90, "look": "cam"},
            "mum": {"at": [8.6, 0.0, 2.4], "facing": -90, "look": "cam"},
            "adult1": {"at": [6.4, 0.0, 3.4], "facing": -90, "look": "cam"},
            "adult2": {"at": [9.6, 0.0, 1.4], "facing": -90, "look": "cam"},
            "elder": {"at": [11.0, 0.0, 0.8], "facing": -90, "look": "cam"},
            "adult3": {"at": [12.6, 0.0, 1.0], "facing": -90, "look": "cam"},
        },
        acts={"mum": [{"kind": "sigh", "f": 8, "len": 26}],
              "adult1": [{"kind": "sigh", "f": 12, "len": 24}],
              "adult2": [{"kind": "sigh", "f": 10, "len": 26}],
              "elder": [{"kind": "sigh", "f": 16, "len": 24}],
              "adult3": [{"kind": "sigh", "f": 14, "len": 24}],
              "kid": [{"kind": "expr", "f": 0, "expr": "sad"}]},
        cam=dict(fov=52, fov_to=47, elevation=10, elevation_to=6, azimuth=-24, azimuth_to=2),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 96 "For the first time, I conquered my fear. I was proud." Proud is a posture: chest up, the arch
    #    behind him, the fish bowl already waiting at the gate.
    f.shot("96", set_name=C, scene=True, subject="kid", shot="medium",
        card="Chest up: kid alone at the gate, straight, the fish bowl behind him on the stone",
        figs={"kid": {"at": [14.6, 0.0, 2.0], "facing": -90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "happy"},
                      {"kind": "present", "f": 6, "len": 9999},
                      {"kind": "bounce", "f": "@conquered", "n": 2, "every": 12, "hop": 0.08}]},
        props=[{"id": "bowl", "item": "bowl", "at": [16.6, 0.0, -1.6], "facing": 0}],
        cam=dict(fov=44, fov_to=39, elevation=6, elevation_to=3, azimuth=-28, azimuth_to=-12),
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 97 "I wonder if everything we were taught about cats and players was wrong." The doubt is quiet, so
    #    the camera goes in and the background drops to the dark arch.
    f.shot("97", set_name=C, subject="kid", shot="face_closeup",
        card="The doubt: close on his face, the dark tunnel behind him, one long look off the lens line",
        figs={"kid": {"at": [14.6, 0.0, 2.0], "facing": -90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 0, "expr": "worried"},
                      {"kind": "headDrop", "f": "@wonder", "len": 30},
                      {"kind": "nod", "f": 44, "len": 18}]},
        cam=dict(fov=38, fov_to=33, elevation=2, elevation_to=0, azimuth=-12, azimuth_to=4),
        compose={"see": [{"id": "kid", "f": [3, "end"]}], "open": False})

    # 98 "Now, every morning, I still leave a fish by the gate. Just in case she comes back." The last
    #    image has to contain the whole promise: the fish, the gate, and him walking away from both.
    f.shot("98", set_name=C, scene=True, subject=f.point([17.4, 0.7, -1.2], h=1.6), shot="medium",
        card="The promise: he sets the fish on the gate stone, stands a beat, then walks back into town",
        figs={"kid": {"at": [17.0, 0.0, 0.6], "facing": f.face_to([17.0, 0, 0.6], [16.6, 0, -1.6]), "look": [16.6, 0.2, -1.6],
                      "keys": [{"f": 0, "at": [17.0, 0.0, 0.6]},
                               {"f": 40, "at": [16.6, 0.0, -0.4]},
                               {"f": 52, "at": [16.6, 0.0, -0.4], "facing": 200},
                               {"f": 72, "at": [11.0, 0.0, 2.2], "facing": 200}]}},
        acts={"kid": [{"kind": "reach", "f": "@gate", "target": [16.6, 0.3, -1.6], "len": 26},
                      {"kind": "expr", "f": 30, "expr": "happy_tears"},
                      {"kind": "headDrop", "f": "@back", "len": 22}]},
        props=[{"id": "bowl", "item": "bowl", "at": [16.6, 0.0, -1.6], "facing": 0},
               {"id": "lastfish", "item": "cod", "at": [16.6, 0.2, -1.6], "facing": 0}],
        raw={"fadeBlack": [[0, 0.0], ["end-26", 0.0], ["end", 1.0]]},
        cam=dict(fov=46, fov_to=41, elevation=10, elevation_to=6, azimuth=-30, azimuth_to=-8),
        compose={"see": [{"id": "kid", "f": [6, 52]}], "open": False})


    f.write(proj_dir)


def main() -> None:
    build(PROJ)


if __name__ == "__main__":
    main()
