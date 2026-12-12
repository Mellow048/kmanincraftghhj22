#!/usr/bin/env python3
"""Original shot choreography for `in-this-town-nobody-threw-anything-away`.

Story: in a town that never throws anything away, the new witch kid Rue hoards string, wool,
bottles and flowers on her porch. When the school bridge breaks, her "junk" turns out to be
the rope bridge that gets every kid to school. One narration line = one shot. Set: town
(west homes and porch -> centre lane -> east gorge, broken bridge and school).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402

CAST = {
    "kid": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "mum": {"mob": "villager", "overlays": ["type/plains"], "h": 1.95},
    "rue": {"mob": "witch", "baby": True, "h": 0.95},
    "teacher": {"mob": "villager", "overlays": ["type/plains"], "h": 1.95},
    "vkid1": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "vkid2": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
}

STRING = {"id": "stringroll", "item": "string", "heldBy": "rue"}
WOOL = {"id": "woolball", "item": "gray_wool", "heldBy": "rue"}
BOTTLE = {"id": "bottle", "item": "glass_bottle", "heldBy": "rue"}
BOAT = lambda x, y, z: {"id": "boat", "block": "spruce_planks", "at": [x, y, z], "facing": 20, "scale": 1.5}


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="town")
    T = "town"

    # 01 HOOK: junk everywhere in the lane, kid centre.
    sb.add_shot("01", set_name=T, subject="kid", shot="wide", azimuth=-18, azimuth_to=-10, fov=60, fov_to=56,
        card="Hook=nothing ever thrown away | Size=wide | Continuity=lane cluttered, kid/mum/vkids among junk",
        figs={
            "kid": {"at": [-4.0, 0.0, 4.5], "facing": -20, "look": "cam"},
            "mum": {"at": [-13.0, 0.0, 3.4], "facing": -60, "look": "kid"},
            "vkid1": {"at": [-2.0, 0.0, 4.4], "facing": -80, "look": "cam"},
        },
        acts={"kid": [{"kind": "expr", "f": "@away", "expr": "worried"}]},
        props=[{"id": "junk1", "block": "barrel", "at": [-5.2, 0.0, 3.4], "facing": 0},
               {"id": "junk2", "block": "oak_planks", "at": [-2.8, 0.0, 5.2], "facing": 30, "scale": 1.3},
               {"id": "junk3", "block": "hay_block", "at": [-6.2, 0.0, 4.8], "facing": 0}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 02 Broken toys stayed in the street.
    sb.add_shot("02", set_name=T, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=broken toys in the street | Size=medium | Continuity=kid stepping around toy junk",
        figs={"kid": {"at": [-4.0, 0.0, 4.5], "facing": -30, "look": "cam"}},
        acts={"kid": [{"kind": "headDrop", "f": "@street", "len": 24}, {"kind": "expr", "f": "@toys", "expr": "worried"}]},
        props=[{"id": "toy1", "block": "oak_planks", "at": [-4.3, 0.0, 5.3], "facing": 40, "scale": 1.2},
               {"id": "toy2", "block": "barrel", "at": [-3.4, 0.0, 5.0], "facing": 0}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 03 Bent nails stayed in every doorway.
    sb.add_shot("03", set_name=T, subject="mum", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=nail junk at every doorway | Size=medium | Continuity=mum pointing at doorstep pile",
        figs={
            "mum": {"at": [-13.0, 0.0, 3.4], "facing": -120, "look": [-12.2, 0.5, 3.0]},
            "kid": {"at": [-11.8, 0.0, 4.2], "facing": 70, "look": "mum"},
        },
        acts={"mum": [{"kind": "point", "f": "@doorway", "target": [-12.2, 0.3, 3.0], "len": 26}]},
        props=[{"id": "nails", "block": "oak_planks", "at": [-12.2, 0.0, 3.0], "facing": 10, "scale": 1.2}],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-13.2, 0.7, 3.6], "facing": 0, "h": 1.6, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 2, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 04 Old socks hung on every fence.
    sb.add_shot("04", set_name=T, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=sock fence along the lane | Size=wide | Continuity=white wool socks on fence posts, kid walking past",
        figs={
            "kid": {"walk": {"via": [[-5.0, 0.0, 4.8], [-1.0, 0.0, 4.7]], "frames": [0, 44]}, "facing": -90, "look": "cam"},
            "vkid1": {"at": [2.0, 0.0, 4.4], "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "point", "f": "@fence", "target": [2.0, 1.2, 2.0], "len": 24}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 05 Mum kept every jar. Even cracked ones.
    sb.add_shot("05", set_name=T, subject="mum", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=mum's jar collection at the door | Size=medium | Continuity=jar row by mum, kid counting",
        figs={
            "mum": {"at": [-13.0, 0.0, 3.4], "facing": -20, "look": "cam"},
            "kid": {"at": [-11.8, 0.0, 4.2], "facing": 140, "look": [-12.4, 0.6, 3.0]},
        },
        acts={
            "mum": [{"kind": "present", "f": "@jar", "len": 28}],
            "kid": [{"kind": "point", "f": "@cracked", "target": [-12.4, 0.4, 3.0], "len": 24}],
        },
        props=[{"id": "jar1", "item": "glass_bottle", "at": [-13.4, 0.0, 3.0], "facing": 0},
               {"id": "jar2", "item": "glass_bottle", "at": [-13.0, 0.0, 3.2], "facing": 0},
               {"id": "jar3", "item": "glass_bottle", "at": [-12.6, 0.0, 3.4], "facing": 0}],
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 06 I hid my broken boat under the porch.
    sb.add_shot("06", set_name=T, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=kid hiding the broken boat at mum's porch | Size=medium | Continuity=kid placing boat planks by home door",
        figs={
            "kid": {"at": [-11.6, 0.0, 4.4], "facing": 120, "look": [-16.0, 0.5, 2.0]},
            "mum": {"at": [-12.8, 0.0, 3.9], "facing": -40, "look": "kid"},
        },
        acts={"kid": [{"kind": "place", "f": "@porch", "target": [-16.0, 0.5, 2.0], "len": 26}]},
        props=[],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-13.2, 0.7, 3.6], "facing": 0, "h": 1.6, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 2, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 07 Everyone cheered. "Good kid," Mum said.
    sb.add_shot("07", set_name=T, subject="two:mum,kid", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=town praises keeping junk | Size=two-shot | Continuity=mum arms up, kid beaming by boat",
        figs={
            "mum": {"at": [-13.2, 0.0, 3.4], "facing": -30, "look": "kid"},
            "kid": {"at": [-12.0, 0.0, 4.0], "facing": 65, "look": "mum"},
        },
        acts={
            "mum": [{"kind": "armsUp", "f": "@cheered", "len": 26}, {"kind": "expr", "f": "@kid", "expr": "happy"}],
            "kid": [{"kind": "bounce", "f": "@cheered", "n": 2, "every": 12, "hop": 0.2}, {"kind": "expr", "f": "@cheered", "expr": "happy"}],
        },
        props=[],
        compose={"see": [{"id": "mum", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 08 Then Rue moved in that week.
    sb.add_shot("08", set_name=T, subject="rue", shot="wide", azimuth=14, azimuth_to=8, fov=58, fov_to=54,
        card="Purpose=Rue arrives next door | Size=wide tracking | Continuity=rue walks west from lane to her porch house",
        figs={
            "rue": {"walk": {"via": [[-4.0, 0.0, 3.8], [-8.5, 0.0, 3.6]], "frames": [0, 44]}, "facing": 90, "look": "kid"},
            "kid": {"at": [-11.5, 0.0, 4.0], "facing": -70, "look": "rue"},
        },
        acts={"rue": [{"kind": "wave", "f": "@Rue", "side": "l", "len": 24}]},
        props=[STRING],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "rue", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": 78, "azimuthTo": 70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 09 Rue was a witch kid from the swamp.
    sb.add_shot("09", set_name=T, subject="two:kid,rue", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=introducing the witch kid | Size=two-shot | Continuity=faces together at rue's porch",
        figs={
            "kid": {"at": [-10.6, 0.0, 3.6], "facing": -70, "look": "rue"},
            "rue": {"at": [-9.2, 0.0, 3.4], "facing": 75, "look": "kid"},
        },
        acts={
            "rue": [{"kind": "present", "f": "@swamp", "len": 26}, {"kind": "expr", "f": "@witch", "expr": "happy"}],
            "kid": [{"kind": "expr", "f": "@swamp", "expr": "worried"}],
        },
        props=[STRING],
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "rue", "f": [4, "end"]}], "open": False})

    # 10 Rue carried string everywhere. (PLANT 1)
    sb.add_shot("10", set_name=T, subject="rue", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant: string roll | Size=medium | Continuity=rue presenting string, first porch junk appears",
        figs={"rue": {"at": [-9.0, 0.0, 3.9], "facing": 10, "look": "cam"}},
        acts={"rue": [{"kind": "present", "f": "@string", "len": 28}]},
        props=[STRING, {"id": "pile1", "item": "string", "at": [-9.8, 0.0, 3.2], "facing": 0}],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 11 Rue picked gray wool off the fences. (PLANT 2)
    sb.add_shot("11", set_name=T, subject="rue", shot="three_quarter", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant: gray wool collected | Size=medium | Continuity=rue at fence holding wool ball",
        figs={
            "rue": {"at": [-2.0, 0.0, 3.2], "facing": -60, "look": "cam"},
            "kid": {"at": [-3.4, 0.0, 4.2], "facing": -80, "look": "rue"},
        },
        acts={"rue": [{"kind": "reach", "f": "@fences", "target": [2.0, 1.2, 2.0], "len": 26}]},
        props=[WOOL, {"id": "pile1", "item": "string", "at": [-9.8, 0.0, 3.2], "facing": 0},
               {"id": "pile2", "item": "gray_wool", "at": [-9.3, 0.0, 3.2], "facing": 0}],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 12 Rue kept unlabeled bottles in her bag. (PLANT 3)
    sb.add_shot("12", set_name=T, subject="rue", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant: unlabeled bottles | Size=medium | Continuity=rue holding bottle up, porch pile growing",
        figs={"rue": {"at": [-9.0, 0.0, 3.9], "facing": 10, "look": "cam"}},
        acts={"rue": [{"kind": "present", "f": "@bottles", "len": 28}]},
        props=[BOTTLE, {"id": "pile1", "item": "string", "at": [-9.8, 0.0, 3.2], "facing": 0},
               {"id": "pile2", "item": "gray_wool", "at": [-9.3, 0.0, 3.2], "facing": 0},
               {"id": "pile3", "item": "glass_bottle", "at": [-8.8, 0.0, 3.2], "facing": 0}],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 13 Rue sneezed at every flower. (PLANT 4)
    sb.add_shot("13", set_name=T, subject="rue", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant: flower sneezes | Size=medium | Continuity=rue by porch flowers, sneeze bounce",
        figs={
            "rue": {"at": [-9.0, 0.0, 3.9], "facing": 10, "look": "cam"},
            "kid": {"at": [-10.2, 0.0, 3.8], "facing": -70, "look": "rue"},
        },
        acts={
            "rue": [{"kind": "bounce", "f": "@sneezed", "n": 2, "every": 10, "hop": 0.16}, {"kind": "headShake", "f": "@sneezed", "len": 18}],
            "kid": [{"kind": "expr", "f": "@flower", "expr": "happy"}],
        },
        props=[{"id": "flowers", "block": "poppy", "at": [-9.0, 0.0, 3.2], "facing": 0, "scale": 1.4},
               BOTTLE],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 14 Everyone called Rue the junk kid.
    sb.add_shot("14", set_name=T, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=town labels Rue | Size=wide | Continuity=kid+vkids whispering lane-side, rue at porch",
        figs={
            "kid": {"at": [-6.5, 0.0, 4.4], "facing": 115, "look": "rue"},
            "vkid1": {"at": [-5.2, 0.0, 4.6], "facing": 90, "look": "rue"},
            "rue": {"at": [-9.0, 0.0, 3.9], "facing": -60, "look": "kid"},
        },
        acts={"kid": [{"kind": "point", "f": "@everything", "target": [-9.0, 0.8, 3.2], "len": 26}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-7.5, 0.7, 3.8], "facing": 0, "h": 1.9, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        props=[STRING, {"id": "pile1", "item": "string", "at": [-9.8, 0.0, 3.2], "facing": 0},
               {"id": "pile2", "item": "gray_wool", "at": [-9.3, 0.0, 3.2], "facing": 0},
               {"id": "pile3", "item": "glass_bottle", "at": [-8.8, 0.0, 3.2], "facing": 0}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 15 I thought her porch was just messy.
    sb.add_shot("15", set_name=T, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=hero misreads the porch | Size=medium | Continuity=kid shrugging at porch pile, rue unbothered",
        figs={
            "kid": {"at": [-10.4, 0.0, 3.8], "facing": -70, "look": "rue"},
            "rue": {"at": [-9.0, 0.0, 3.9], "facing": 70, "look": "kid"},
        },
        acts={"kid": [{"kind": "headShake", "f": "@messy", "len": 22}, {"kind": "expr", "f": "@thought", "expr": "worried"}]},
        props=[{"id": "pile1", "item": "string", "at": [-9.8, 0.0, 3.2], "facing": 0},
               {"id": "pile2", "item": "gray_wool", "at": [-9.3, 0.0, 3.2], "facing": 0},
               {"id": "pile3", "item": "glass_bottle", "at": [-8.8, 0.0, 3.2], "facing": 0},
               {"id": "pile4", "block": "barrel", "at": [-8.8, 0.0, 3.2], "facing": 0}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 16 Rue's porch grew taller every day.
    sb.add_shot("16", set_name=T, subject="rue", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=porch pile grows a layer taller | Size=wide | Continuity=two-layer junk stack, rue proud beside it",
        figs={
            "rue": {"at": [-8.2, 0.0, 3.4], "facing": -30, "look": "cam"},
            "kid": {"at": [-10.6, 0.0, 4.0], "facing": -70, "look": "rue"},
        },
        acts={"rue": [{"kind": "present", "f": "@taller", "len": 28}]},
        props=[{"id": "pile1", "item": "string", "at": [-9.8, 0.0, 3.2], "facing": 0},
               {"id": "pile2", "item": "gray_wool", "at": [-9.3, 0.0, 3.2], "facing": 0},
               {"id": "pile3", "item": "glass_bottle", "at": [-8.8, 0.0, 3.2], "facing": 0},
               {"id": "pile4", "block": "barrel", "at": [-8.8, 0.0, 3.2], "facing": 0},
               {"id": "pile5", "block": "oak_planks", "at": [-8.6, 1.0, 3.2], "facing": 0, "scale": 1.3},
               {"id": "pile6", "block": "hay_block", "at": [-9.3, 1.0, 3.2], "facing": 0}],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 17 Then the school bridge broke.
    sb.add_shot("17", set_name=T, subject="kid", shot="three_quarter", azimuth=-16, azimuth_to=-8, fov=60, fov_to=56,
        card="Purpose=broken bridge over the gorge | Size=wide | Continuity=kid+rue at west rim staring at gap, stubs both sides",
        figs={
            "kid": {"at": [12.8, 0.0, 4.5], "facing": -90, "look": "cam"},
            "rue": {"at": [13.6, 0.0, 4.8], "facing": -90, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@broke", "expr": "shock"}, {"kind": "headDrop", "f": "@bridge", "len": 24}],
            "rue": [{"kind": "expr", "f": "@broke", "expr": "worried"}],
        },
        props=[STRING],
        cam_overrides={"shots": [{"shot": "three_quarter", "move": "cut", "subject": {"at": [15.2, 0.7, 4.5], "facing": 0, "h": 2.0, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 18 Our school sat across the gorge.
    sb.add_shot("18", set_name=T, subject="teacher", shot="wide", azimuth=14, azimuth_to=8, fov=60, fov_to=56,
        card="Purpose=school across the gorge | Size=wide | Continuity=teacher east rim waving, school house behind",
        figs={
            "teacher": {"at": [20.5, 0.0, 4.5], "facing": 90, "look": "kid"},
            "kid": {"at": [13.0, 0.0, 4.5], "facing": -90, "look": "teacher"},
        },
        acts={"teacher": [{"kind": "wave", "f": "@gorge", "side": "r", "len": 26}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [20.0, 0.7, 4.4], "facing": 0, "h": 2.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -10, "azimuthTo": 4, "fov": 58, "fovTo": 54, "headroom": 0.3}]},
        compose={"see": [{"id": "teacher", "f": [4, "end"]}], "open": False})

    # 19 School started at the noon bell.
    sb.add_shot("19", set_name=T, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=deadline: noon bell | Size=medium low | Continuity=kid looking up at clock tower",
        figs={"kid": {"at": [3.5, 0.0, 4.3], "facing": -60, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@bell", "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "low_angle", "move": "hold", "subject": {"at": [4.5, 1.2, 2.5], "facing": 0, "h": 4.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -14, "azimuthTo": -6, "elevation": -8, "elevationTo": -6, "fov": 58, "fovTo": 54, "headroom": 0.28}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 20 The teacher waved from the far side.
    sb.add_shot("20", set_name=T, subject="teacher", shot="medium", azimuth=14, azimuth_to=8,
        card="Purpose=teacher waiting across | Size=medium | Continuity=teacher east rim waving west over the gorge",
        figs={
            "teacher": {"at": [20.0, 0.0, 4.5], "facing": 95, "look": "cam"},
            "kid": {"at": [13.5, 0.0, 4.5], "facing": -90, "look": "teacher"},
        },
        acts={"teacher": [{"kind": "wave", "f": "@waved", "side": "r", "len": 28}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [19.5, 0.9, 4.5], "facing": 0, "h": 2.0, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -10, "azimuthTo": 4, "fov": 54, "fovTo": 50}]},
        compose={"see": [{"id": "teacher", "f": [4, "end"]}], "open": False})

    # 21 I carried Rue's biggest string ball.
    sb.add_shot("21", set_name=T, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=kid hauling the string ball to the cliff | Size=wide tracking | Continuity=kid east with string, rue behind",
        figs={
            "kid": {"walk": {"via": [[7.0, 0.0, 4.6], [12.8, 0.0, 4.6]], "frames": [0, 48]}, "facing": -90, "look": "cam"},
            "rue": {"walk": {"via": [[6.2, 0.0, 4.1], [11.8, 0.0, 4.1]], "frames": [0, 48]}, "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@ball", "expr": "happy"}]},
        props=[{"id": "stringball", "item": "string", "heldBy": "kid", "scale": 2.2}],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 22 "Tie it tight," Rue said.
    sb.add_shot("22", set_name=T, subject="two:kid,rue", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=Rue directs the tying | Size=two-shot | Continuity=pair at west cliff post, gorge east",
        figs={
            "kid": {"at": [13.8, 0.0, 4.5], "facing": -80, "look": "rue"},
            "rue": {"at": [14.4, 0.0, 4.9], "facing": -145, "look": "cam"},
        },
        acts={
            "rue": [{"kind": "point", "f": "@tight", "target": [15.0, 1.0, 4.0], "len": 26}, {"kind": "expr", "f": "@said", "expr": "happy"}],
            "kid": [{"kind": "nod", "f": "@tight", "len": 18}],
        },
        props=[{"id": "stringball", "item": "string", "heldBy": "kid", "scale": 2.2}, STRING],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [14.1, 0.7, 4.6], "facing": 0, "h": 1.9, "min_d": 9.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "rue", "f": [4, "end"]}], "open": False})

    # 23 We tied the string to both cliffs.
    sb.add_shot("23", set_name=T, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-6, fov=60, fov_to=56,
        card="Purpose=string shot across to both cliffs | Size=wide | Continuity=string arc west rim to teacher east, kid+rue west",
        figs={
            "kid": {"at": [13.8, 0.0, 4.5], "facing": -85, "look": "cam"},
            "rue": {"at": [14.3, 0.0, 4.15], "facing": -85, "look": "kid"},
            "teacher": {"at": [19.8, 0.0, 4.5], "facing": 90, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": "@cliffs", "target": [19.5, 1.0, 4.5], "len": 28}],
            "teacher": [{"kind": "reach", "f": "@cliffs", "target": [14.0, 1.0, 4.5], "len": 28}],
        },
        props=[{"id": "stringball", "item": "string", "heldBy": "kid", "scale": 2.2}],
        raw={"items": [{"item": "string", "from": [14.2, 1.2, 4.5], "land": [19.5, 1.0, 4.5], "f": "@cliffs", "dur": 12}]},
        cam_overrides={"shots": [{"shot": "three_quarter", "move": "hold", "subject": {"at": [16.2, 0.7, 4.5], "facing": 0, "h": 2.0, "min_d": 11.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 24 The string sagged in the middle.
    sb.add_shot("24", set_name=T, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=first bridge fails: sagging rope | Size=medium | Continuity=kid leaning over gorge, rue behind",
        figs={
            "kid": {"at": [14.0, 0.0, 4.5], "facing": -85, "look": "cam"},
            "rue": {"at": [13.4, 0.0, 4.9], "facing": -85, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "headDrop", "f": "@sagged", "len": 28}, {"kind": "expr", "f": "@sagged", "expr": "worried"}],
            "rue": [{"kind": "headShake", "f": "@middle", "len": 20}],
        },
        props=[{"id": "stringball", "item": "string", "heldBy": "kid", "scale": 2.2}],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [13.9, 0.7, 4.6], "facing": 0, "h": 1.9, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 25 Too stretchy for walking shoes.
    sb.add_shot("25", set_name=T, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-8,
        card="Purpose=kid tests the saggy string with one foot | Size=medium | Continuity=kid toe-testing rope at rim",
        figs={"kid": {"at": [14.2, 0.0, 4.5], "facing": -90, "look": "cam"}},
        acts={"kid": [{"kind": "bounce", "f": "@loose", "n": 2, "every": 12, "hop": 0.12}, {"kind": "expr", "f": "@loose", "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [13.9, 0.7, 4.6], "facing": 0, "h": 1.9, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 26 Rue opened an unlabeled bottle.
    sb.add_shot("26", set_name=T, subject="rue", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant 3 pays off: the bottle opens | Size=medium | Continuity=rue presenting bottle at cliff",
        figs={
            "rue": {"at": [13.8, 0.0, 4.8], "facing": -40, "look": "cam"},
            "kid": {"at": [14.4, 0.0, 4.4], "facing": 80, "look": "rue"},
        },
        acts={"rue": [{"kind": "present", "f": "@bottle", "len": 28}]},
        props=[BOTTLE],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [13.9, 0.7, 4.6], "facing": 0, "h": 1.9, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 27 Sticky glue coated the whole string.
    sb.add_shot("27", set_name=T, subject="rue", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=glue smeared along the rope | Size=medium | Continuity=rue reaching east along the string line",
        figs={
            "rue": {"at": [14.2, 0.0, 4.8], "facing": -85, "look": "cam"},
            "kid": {"at": [13.6, 0.0, 4.4], "facing": -85, "look": "rue"},
        },
        acts={"rue": [{"kind": "reach", "f": "@wool", "target": [19.0, 1.0, 4.5], "len": 30}]},
        props=[WOOL],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [14.0, 0.7, 4.6], "facing": 0, "h": 1.9, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 28 Gray wool pads went under our shoes.
    sb.add_shot("28", set_name=T, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant 2 pays off: wool pads on feet | Size=medium | Continuity=kid presenting wool pad, rue holding ball",
        figs={
            "kid": {"at": [14.2, 0.0, 4.5], "facing": -40, "look": "cam"},
            "rue": {"at": [13.6, 0.0, 4.9], "facing": 80, "look": "kid"},
        },
        acts={"kid": [{"kind": "present", "f": "@pads", "len": 26}]},
        props=[WOOL],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [13.9, 0.7, 4.6], "facing": 0, "h": 1.9, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 29 Teacher bounced on the rope bridge.
    sb.add_shot("29", set_name=T, subject="teacher", shot="medium", azimuth=14, azimuth_to=8,
        card="Purpose=bridge test from the far side | Size=medium | Continuity=teacher bouncing on east stub ropes",
        figs={
            "teacher": {"walk": {"via": [[19.2, 0.0, 4.5], [20.0, 0.0, 4.5]], "frames": [0, 36]}, "facing": 90, "look": "cam"},
            "kid": {"at": [13.8, 0.0, 4.5], "facing": -90, "look": "teacher"},
        },
        acts={"teacher": [{"kind": "bounce", "f": "@bounced", "n": 3, "every": 12, "hop": 0.24}, {"kind": "expr", "f": "@bounced", "expr": "happy"}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [19.5, 0.9, 4.5], "facing": 0, "h": 2.0, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -10, "azimuthTo": 4, "fov": 54, "fovTo": 50}]},
        compose={"see": [{"id": "teacher", "f": [4, "end"]}], "open": False})

    # 30 The bridge held!
    sb.add_shot("30", set_name=T, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=bridge holds, celebration | Size=medium | Continuity=kid arms up at west rim, rue cheering",
        figs={
            "kid": {"at": [14.0, 0.0, 4.5], "facing": -30, "look": "cam"},
            "rue": {"at": [13.4, 0.0, 4.9], "facing": -60, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "armsUp", "f": "@held", "len": 26}, {"kind": "expr", "f": "@held", "expr": "happy"}],
            "rue": [{"kind": "bounce", "f": "@held", "n": 2, "every": 12, "hop": 0.22}],
        },
        props=[STRING, WOOL],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 31 I crossed first. Slow. Very slow.
    sb.add_shot("31", set_name=T, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=kid crosses the rope bridge slowly | Size=wide tracking | Continuity=kid east across gorge on ropes",
        figs={
            "kid": {"walk": {"via": [[14.0, 0.0, 4.5], [19.5, 0.0, 4.5]], "frames": [0, 54]}, "facing": -90, "look": "cam"},
            "rue": {"at": [13.6, 0.0, 4.9], "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@slow", "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [16.5, 0.7, 4.6], "facing": 0, "h": 2.0, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 32 Rue carried her last jar behind me.
    sb.add_shot("32", set_name=T, subject="rue", shot="three_quarter", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=Rue crosses carrying the last jar | Size=wide tracking | Continuity=rue east across gorge, jar held high",
        figs={
            "rue": {"walk": {"via": [[14.2, 0.0, 4.7], [19.5, 0.0, 4.6]], "frames": [0, 52]}, "facing": -90, "look": "cam"},
            "kid": {"at": [20.2, 0.0, 4.8], "facing": 90, "look": "rue"},
        },
        acts={"rue": [{"kind": "expr", "f": "@jar", "expr": "happy"}]},
        props=[{"id": "lastjar", "item": "glass_bottle", "heldBy": "rue", "scale": 1.8}],
        cam_overrides={"shots": [{"shot": "three_quarter", "move": "hold", "subject": {"at": [16.5, 0.7, 4.6], "facing": 0, "h": 2.0, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.32}]},
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 33 Then the little kids crossed behind us.
    sb.add_shot("33", set_name=T, subject="vkid1", shot="wide", azimuth=-16, azimuth_to=-8, fov=60, fov_to=56,
        card="Purpose=little kids cross one by one | Size=wide | Continuity=vkids filing east across the bridge",
        figs={
            "vkid1": {"walk": {"via": [[14.2, 0.0, 4.4], [19.5, 0.0, 4.4]], "frames": [4, 52]}, "facing": -90, "look": "cam"},
            "vkid2": {"walk": {"via": [[14.0, 0.0, 4.8], [19.0, 0.0, 4.8]], "frames": [14, 56]}, "facing": -90, "look": "cam"},
            "teacher": {"at": [20.5, 0.0, 4.6], "facing": 90, "look": "vkid1"},
        },
        acts={"vkid1": [{"kind": "expr", "f": "@behind", "expr": "happy"}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [16.8, 0.7, 4.6], "facing": 0, "h": 2.0, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.32}]},
        compose={"see": [{"id": "vkid1", "f": [4, "end"]}], "open": False})

    # 34 The teacher rang the school bell.
    sb.add_shot("34", set_name=T, subject="teacher", shot="medium", azimuth=14, azimuth_to=8,
        card="Purpose=school bell rung at the school side | Size=medium | Continuity=teacher raising lantern-bell at school door yard",
        figs={
            "teacher": {"at": [21.0, 0.0, 3.6], "facing": 170, "look": [21.0, 2.2, 3.4]},
            "kid": {"at": [19.8, 0.0, 4.6], "facing": 90, "look": "teacher"},
        },
        acts={"teacher": [{"kind": "reach", "f": "@bell", "target": [21.0, 2.2, 3.4], "len": 28}, {"kind": "expr", "f": "@rang", "expr": "happy"}]},
        props=[{"id": "schoolbell", "item": "lantern", "heldBy": "teacher"}],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [20.5, 0.7, 4.2], "facing": 0, "h": 2.0, "min_d": 9.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "teacher", "f": [4, "end"]}], "open": False})

    # 35 Everyone cheered on the school side.
    sb.add_shot("35", set_name=T, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=60, fov_to=56,
        card="Purpose=whole class arrived, cheering | Size=wide | Continuity=all kids+teacher east schoolyard arms up",
        figs={
            "kid": {"at": [20.0, 0.0, 4.6], "facing": -20, "look": "cam"},
            "rue": {"at": [19.4, 0.0, 4.2], "facing": 30, "look": "cam"},
            "vkid1": {"at": [21.2, 0.0, 4.8], "facing": 0, "look": "cam"},
            "teacher": {"at": [22.0, 0.0, 3.8], "facing": -30, "look": "cam"},
        },
        acts={
            "kid": [{"kind": "armsUp", "f": "@cheered", "len": 26}],
            "rue": [{"kind": "bounce", "f": "@cheered", "n": 3, "every": 12, "hop": 0.24}],
            "vkid1": [{"kind": "armsUp", "f": "@cheered", "len": 26}],
        },
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [20.5, 0.7, 4.4], "facing": 0, "h": 2.0, "min_d": 12.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 60, "fovTo": 56, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 36 Mum stared at Rue's empty porch.
    sb.add_shot("36", set_name=T, subject="mum", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=mum discovers the empty porch | Size=medium | Continuity=mum at rue's porch, junk gone, shelf bare",
        figs={
            "mum": {"at": [-9.2, 0.0, 3.8], "facing": -40, "look": "cam"},
            "kid": {"at": [-10.8, 0.0, 4.2], "facing": 80, "look": "mum"},
        },
        acts={"mum": [{"kind": "expr", "f": "@stared", "expr": "shock"}, {"kind": "headShake", "f": "@empty", "len": 22}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 37 "The string. The wool. The bottles. The sneezes." LIST PAYOFF
    sb.add_shot("37", set_name=T, subject="rue", shot="three_quarter", azimuth=-12, azimuth_to=-6,
        card="Purpose=plant list re-read | Size=medium push | Continuity=rue with string+wool+bottle in frame, sneeze lands last",
        figs={"rue": {"at": [-9.0, 0.0, 3.4], "facing": 0, "look": "cam"}},
        acts={"rue": [{"kind": "present", "f": "@string", "len": 44}, {"kind": "bounce", "f": "@sneezes", "n": 1, "every": 1, "hop": 0.16}]},
        props=[STRING, WOOL, BOTTLE],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 38 "You planned this," Mum whispered.
    sb.add_shot("38", set_name=T, subject="mum", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=mum gets it | Size=medium | Continuity=mum earnest toward rue",
        figs={
            "mum": {"at": [-10.4, 0.0, 3.9], "facing": -50, "look": "rue"},
            "rue": {"at": [-9.0, 0.0, 3.6], "facing": 70, "look": "mum"},
        },
        acts={"mum": [{"kind": "expr", "f": "@planned", "expr": "happy"}, {"kind": "nod", "f": "@whispered", "len": 18}]},
        props=[STRING],
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 39 Rue shrugged. "Somebody had to."
    sb.add_shot("39", set_name=T, subject="rue", shot="three_quarter", azimuth=-14, azimuth_to=-8,
        card="Purpose=Rue's shrug answer | Size=medium | Continuity=rue presenting palms-up to mum",
        figs={
            "rue": {"at": [-9.0, 0.0, 3.6], "facing": -10, "look": "cam"},
            "mum": {"at": [-10.4, 0.0, 3.9], "facing": -50, "look": "rue"},
        },
        acts={"rue": [{"kind": "present", "f": "@had", "len": 24}, {"kind": "expr", "f": "@had", "expr": "happy"}]},
        props=[STRING],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 40 I showed Mum my broken boat.
    sb.add_shot("40", set_name=T, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=kid shows his kept boat | Size=medium | Continuity=kid presenting boat planks, mum softened",
        figs={
            "kid": {"at": [-11.2, 0.0, 4.0], "facing": -30, "look": "cam"},
            "mum": {"at": [-12.6, 0.0, 3.6], "facing": -50, "look": "kid"},
        },
        acts={"kid": [{"kind": "present", "f": "@boat", "len": 28}]},
        props=[],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-13.0, 0.7, 3.6], "facing": 0, "h": 1.6, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 2, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 41 "Good thing junk kids keep everything."
    sb.add_shot("41", set_name=T, subject="two:kid,rue", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=hero says the theme plainly | Size=two-shot | Continuity=kid+rue together, boat between",
        figs={
            "kid": {"at": [-10.2, 0.0, 3.9], "facing": -60, "look": "rue"},
            "rue": {"at": [-8.9, 0.0, 3.7], "facing": 70, "look": "kid"},
        },
        acts={"kid": [{"kind": "present", "f": "@everything", "len": 28}, {"kind": "expr", "f": "@everything", "expr": "happy"}]},
        props=[STRING],
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "rue", "f": [4, "end"]}], "open": False})

    # 42 Mum hugged us both tight.
    sb.add_shot("42", set_name=T, subject="mum", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=group hug | Size=medium | Continuity=mum arms wide around kid+rue",
        figs={
            "mum": {"at": [-10.0, 0.0, 3.8], "facing": -10, "look": "cam"},
            "kid": {"at": [-10.9, 0.0, 4.2], "facing": 40, "look": "mum"},
            "rue": {"at": [-9.1, 0.0, 4.1], "facing": -50, "look": "mum"},
        },
        acts={
            "mum": [{"kind": "armsUp", "f": "@hugged", "len": 30}, {"kind": "expr", "f": "@hugged", "expr": "happy_tears"}],
            "kid": [{"kind": "bounce", "f": "@hugged", "n": 1, "every": 1, "hop": 0.14}],
        },
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-10.0, 0.7, 4.0], "facing": 0, "h": 1.9, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 43 Now Rue's porch is our bridge shelf.
    sb.add_shot("43", set_name=T, subject="rue", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=porch becomes tidy bridge-kits shelf | Size=wide | Continuity=labelled shelf row at porch, rue dusting it",
        figs={
            "rue": {"at": [-9.2, 0.0, 3.4], "facing": -20, "look": "cam"},
            "kid": {"at": [-10.6, 0.0, 4.0], "facing": -70, "look": "rue"},
        },
        acts={"rue": [{"kind": "present", "f": "@shelf", "len": 28}]},
        props=[{"id": "shelfjar1", "item": "glass_bottle", "at": [-10.2, 0.0, 3.2], "facing": 0},
               {"id": "shelfjar2", "item": "glass_bottle", "at": [-9.6, 0.0, 3.2], "facing": 0},
               {"id": "shelfstring", "item": "string", "at": [-9.0, 0.0, 3.2], "facing": 0},
               {"id": "shelfwool", "item": "gray_wool", "at": [-8.4, 0.0, 3.2], "facing": 0}],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 44 Every saved thing gets a label.
    sb.add_shot("44", set_name=T, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=kid labelling the shelf jars | Size=medium | Continuity=kid pointing along labelled row",
        figs={
            "kid": {"at": [-9.6, 0.0, 3.8], "facing": 175, "look": [-9.4, 0.5, 3.2]},
            "rue": {"at": [-8.6, 0.0, 3.6], "facing": 70, "look": "kid"},
        },
        acts={"kid": [{"kind": "point", "f": "@label", "target": [-9.4, 0.5, 3.2], "len": 28}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-9.4, 0.7, 3.6], "facing": 0, "h": 1.9, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        props=[{"id": "shelfjar1", "item": "glass_bottle", "at": [-10.2, 0.0, 3.2], "facing": 0},
               {"id": "shelfjar2", "item": "glass_bottle", "at": [-9.6, 0.0, 3.2], "facing": 0},
               {"id": "shelfstring", "item": "string", "at": [-9.0, 0.0, 3.2], "facing": 0}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 45 Even my boat. Especially my boat.
    sb.add_shot("45", set_name=T, subject="kid", shot="face_closeup",
        card="Purpose=tender boat rhyme | Size=face close-up | Continuity=kid solo with boat at his feet, smiling",
        figs={"kid": {"at": [-12.4, 0.0, 3.6], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@boat", "expr": "happy_tears"}, {"kind": "nod", "f": "@Especially", "len": 16}]},
        props=[],
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-13.6, 0.7, 3.2], "facing": 0, "h": 1.4, "min_d": 7.5}, "start": 0, "end": "end", "size": "medium", "azimuth": -12, "azimuthTo": -4, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 46 Tomorrow we fix the bakery roof.
    sb.add_shot("46", set_name=T, subject="two:kid,rue", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=next job promised | Size=two-shot | Continuity=pair looking west toward stall roof, pointing",
        figs={
            "kid": {"at": [-6.0, 0.0, 4.2], "facing": -130, "look": [-1.5, 3.0, 0.5]},
            "rue": {"at": [-7.2, 0.0, 4.0], "facing": -60, "look": "kid"},
        },
        acts={"kid": [{"kind": "point", "f": "@roof", "target": [-1.5, 3.0, 0.5], "len": 26}]},
        props=[STRING],
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "rue", "f": [4, "end"]}], "open": False})

    # 47 Rue already packed her string.
    sb.add_shot("47", set_name=T, subject="rue", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=Rue ready for tomorrow | Size=medium | Continuity=rue holding packed string roll high",
        figs={"rue": {"at": [-7.2, 0.0, 4.0], "facing": 10, "look": "cam"}},
        acts={"rue": [{"kind": "present", "f": "@packed", "len": 26}, {"kind": "expr", "f": "@packed", "expr": "happy"}]},
        props=[STRING],
        compose={"see": [{"id": "rue", "f": [4, "end"]}], "open": False})

    # 48 Best friends fix what the town saves.
    sb.add_shot("48", set_name=T, subject="two:kid,rue", shot="two_shot", azimuth=-16, azimuth_to=-8,
        card="Purpose=final image at the fixed bridge | Size=wide two-shot | Continuity=pair at west rim looking east to school, bridge between cliffs",
        figs={
            "kid": {"at": [13.8, 0.0, 4.5], "facing": -80, "look": "rue"},
            "rue": {"at": [14.6, 0.0, 4.8], "facing": 80, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@saves", "expr": "happy"}],
            "rue": [{"kind": "bounce", "f": "@friends", "n": 1, "every": 1, "hop": 0.14}],
        },
        props=[STRING],
        raw={"fadeBlack": [[0, 0.0], ["end-20", 0.0], ["end", 1.0]]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [15.5, 0.7, 4.5], "facing": 0, "h": 2.0, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 60, "fovTo": 56, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "rue", "f": [4, "end"]}], "open": False})

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
