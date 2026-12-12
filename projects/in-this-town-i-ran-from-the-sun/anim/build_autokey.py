#!/usr/bin/env python3
"""Original shot choreography for `in-this-town-i-ran-from-the-sun`.

Story: a baby piglin kid runs shade-to-shade through a sunny villager town (piglins burn in
the overworld sun). His new neighbour Pip the villager kid secretly practices piglin habits
(bucket, shady side, gold bell, snort laugh) so the kid will not feel alone. One narration
line = one shot. Sets: town-sun (sunset) and town-dusk (night), cut only at 55.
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
    "kid": {"mob": "piglin", "baby": True, "h": 0.95},
    "mum": {"mob": "piglin", "h": 1.9},
    "pip": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "baker": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "vkid1": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "vkid2": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
}

HAT = {"id": "hatkid", "block": "oak_leaves", "heldBy": "kid", "scale": 1.25}
BUCKET = {"id": "bucket", "item": "water_bucket", "heldBy": "pip"}
BELL = {"id": "bell", "block": "gold_block", "heldBy": "pip", "scale": 0.45}
BUCKETKID = {"id": "bucketkid", "item": "water_bucket", "heldBy": "kid"}
GOLD = {"id": "goldlunch", "block": "gold_block", "scale": 0.9}


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="town-sun")
    S, D = "town-sun", "town-dusk"

    # 01 HOOK: piglin kid dashing shade to shade while villager kids dance in the sun.
    sb.add_shot("01", set_name=S, subject="kid", shot="wide", azimuth=-18, azimuth_to=-10, fov=60, fov_to=56,
        card="Hook=kid dashes shade strips, others dance in sun | Size=wide | Continuity=kid north shade lane, vkids south sun lane",
        figs={
            "kid": {"walk": {"via": [[-7.0, 0.0, 2.4], [-3.0, 0.0, 2.3]], "frames": [0, 44]}, "facing": -90, "look": "cam"},
            "vkid1": {"at": [1.0, 0.0, 4.5], "facing": -70, "look": "cam"},
            "vkid2": {"at": [3.0, 0.0, 4.4], "facing": -110, "look": "cam"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@ran", "expr": "worried"}],
            "vkid1": [{"kind": "bounce", "f": 8, "n": 3, "every": 13, "hop": 0.22}, {"kind": "expr", "f": "@sun", "expr": "happy"}],
            "vkid2": [{"kind": "bounce", "f": 16, "n": 3, "every": 13, "hop": 0.22}],
        },
        props=[],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 60, "fovTo": 56, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 02 Everyone else loved the sunshine.
    sb.add_shot("02", set_name=S, subject="vkid1", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=villager kids loving the sun | Size=medium | Continuity=vkids south lane, arms spread to sky",
        figs={
            "vkid1": {"at": [1.0, 0.0, 4.5], "facing": 0, "look": "cam"},
            "vkid2": {"at": [3.0, 0.0, 4.4], "facing": 20, "look": "cam"},
        },
        acts={
            "vkid1": [{"kind": "armsUp", "f": "@sunshine", "len": 28}, {"kind": "expr", "f": "@sunshine", "expr": "happy"}],
            "vkid2": [{"kind": "bounce", "f": "@sunshine", "n": 3, "every": 12, "hop": 0.24}],
        },
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [2.0, 0.6, 4.5], "facing": 0, "h": 1.2, "min_d": 6.5}, "start": 0, "end": "end", "size": "medium", "azimuth": -12, "azimuthTo": -4, "fov": 50, "fovTo": 46, "blend": 0.0}]},
        compose={"see": [{"id": "vkid1", "f": [4, "end"]}], "open": False})

    # 03 The baker baked bread in the sun.
    sb.add_shot("03", set_name=S, subject="baker", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=baker working in full sun at his stall | Size=medium | Continuity=baker at stall counter south-facing",
        figs={
            "baker": {"at": [-11.5, 0.0, 2.4], "facing": 0, "look": "cam"},
            "kid": {"at": [-6.0, 0.0, 2.3], "facing": -80, "look": "baker"},
        },
        acts={
            "baker": [{"kind": "present", "f": "@baker", "len": 28}, {"kind": "expr", "f": "@sun", "expr": "happy"}],
        },
        props=[{"id": "bread", "item": "bread", "heldBy": "baker"}],
        compose={"see": [{"id": "baker", "f": [4, "end"]}], "open": False})

    # 04 The kids danced in the sun at noon.
    sb.add_shot("04", set_name=S, subject="vkid2", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=kids dancing at noon | Size=wide | Continuity=vkids spinning in sunny square",
        figs={
            "vkid1": {"at": [0.0, 0.0, 4.5], "facing": -60, "look": "cam"},
            "vkid2": {"at": [2.5, 0.0, 4.4], "facing": -120, "look": "cam"},
            "kid": {"at": [-4.0, 0.0, 2.3], "facing": -90, "look": "cam"},
        },
        acts={
            "vkid1": [{"kind": "bounce", "f": "@danced", "n": 4, "every": 12, "hop": 0.26}],
            "vkid2": [{"kind": "bounce", "f": "@noon", "n": 4, "every": 12, "hop": 0.26}, {"kind": "expr", "f": "@noon", "expr": "happy"}],
            "kid": [{"kind": "headDrop", "f": "@noon", "len": 24}],
        },
        compose={"see": [{"id": "vkid2", "f": [4, "end"]}], "open": False})

    # 05 But I dashed from shade to shade.
    sb.add_shot("05", set_name=S, subject="kid", shot="medium", azimuth=-20, azimuth_to=-12,
        card="Purpose=kid dashing shade strip under tree and well | Size=medium tracking | Continuity=kid north shade lane eastward",
        figs={
            "kid": {"walk": {"via": [[-6.5, 0.0, 2.3], [-2.5, 0.0, 2.25]], "frames": [0, 40]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "expr", "f": "@shade", "expr": "worried"}]},
        props=[],
        cam_overrides={"shots": [{"shot": "medium", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "medium", "azimuth": -78, "azimuthTo": -70, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 06 Mum gave me a water bucket.
    sb.add_shot("06", set_name=S, subject="mum", shot="three_quarter", azimuth=-14, azimuth_to=-8,
        card="Purpose=mum hands over the water bucket | Size=medium | Continuity=mum at home door, kid taking bucket",
        figs={
            "mum": {"at": [-13.0, 0.0, 3.2], "facing": -30, "look": "kid"},
            "kid": {"at": [-11.8, 0.0, 4.2], "facing": -20, "look": "mum"},
        },
        acts={
            "mum": [{"kind": "present", "f": "@bucket", "len": 30}],
            "kid": [{"kind": "expr", "f": "@gave", "expr": "happy"}],
        },
        props=[BUCKETKID],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-12.4, 0.7, 3.8], "facing": 0, "h": 1.9, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 07 I wore the bucket all morning.
    sb.add_shot("07", set_name=S, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=kid wearing the bucket as a hat | Size=medium | Continuity=kid looking down at the bucket on the path",
        figs={"kid": {"at": [-11.8, 0.0, 4.2], "facing": 10, "look": "cam"}},
        acts={"kid": [{"kind": "headDrop", "f": "@morning", "len": 28}, {"kind": "expr", "f": "@bucket", "expr": "worried"}]},
        props=[BUCKETKID],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 08 The bucket rolled off the roof.
    sb.add_shot("08", set_name=S, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=bucket rolls off the stall roof | Size=medium | Continuity=kid reaching up as bucket falls",
        figs={"kid": {"at": [-10.6, 0.0, 3.4], "facing": 165, "look": [-12.0, 3.8, 1.8]}},
        acts={"kid": [{"kind": "reach", "f": "@rolled", "target": [-12.0, 3.8, 1.8], "len": 28}, {"kind": "expr", "f": "@rolled", "expr": "shock"}]},
        props=[{"id": "bucketroof", "item": "water_bucket", "at": [-12.0, 4.6, 1.8], "facing": 0}],
        raw={"items": [{"item": "water_bucket", "from": [-12.0, 4.6, 1.8], "land": [-11.9, 0.1, 2.6], "f": "@rolled", "dur": 10}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-11.8, 0.6, 3.4], "facing": 0, "h": 1.4, "min_d": 6.5}, "start": 0, "end": "end", "size": "medium", "azimuth": -10, "azimuthTo": 2, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 09 Soon the bucket leaked everywhere.
    sb.add_shot("09", set_name=S, subject="kid", shot="prop_closeup",
        card="Purpose=leaking bucket held up | Size=prop close-up | Continuity=kid solo holding dripping bucket to lens",
        figs={"kid": {"at": [-11.8, 0.0, 4.2], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "present", "f": "@bucket", "len": 28}, {"kind": "expr", "f": "@leaked", "expr": "worried"}, {"kind": "headShake", "f": "@leaked", "len": 20}]},
        props=[BUCKETKID],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 10 In the morning, I crossed the square.
    sb.add_shot("10", set_name=S, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=morning crossing works | Size=wide tracking | Continuity=kid strolls east across sunny square",
        figs={
            "kid": {"walk": {"via": [[-3.0, 0.0, 4.5], [3.0, 0.0, 4.4]], "frames": [0, 48]}, "facing": -90, "look": "cam"},
            "vkid1": {"at": [2.0, 0.0, 4.6], "facing": -80, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@morning", "expr": "happy"}]},
        props=[BUCKETKID],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 11 At dusk, I crossed it too.
    sb.add_shot("11", set_name=S, subject="kid", shot="wide", azimuth=16, azimuth_to=8, fov=58, fov_to=54,
        card="Purpose=dusk crossing works | Size=wide tracking | Continuity=kid strolls west across the square",
        figs={
            "kid": {"walk": {"via": [[3.0, 0.0, 4.4], [-2.0, 0.0, 4.5]], "frames": [0, 48]}, "facing": 90, "look": "cam"},
            "vkid2": {"at": [1.0, 0.0, 4.7], "facing": 90, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@dusk", "expr": "happy"}]},
        props=[],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": 78, "azimuthTo": 70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 12 But at noon, the sun won.
    sb.add_shot("12", set_name=S, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=noon defeat in the shade | Size=medium | Continuity=kid cowering under tree, vkids sunny behind",
        figs={
            "kid": {"at": [-5.0, 0.0, 2.2], "facing": -40, "look": "cam"},
            "vkid1": {"at": [0.5, 0.0, 4.6], "facing": -80, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "headDrop", "f": "@won", "len": 30}, {"kind": "expr", "f": "@noon", "expr": "worried"}],
            "vkid1": [{"kind": "bounce", "f": "@won", "n": 2, "every": 13, "hop": 0.2}],
        },
        props=[],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 13 Then Pip moved in next door.
    sb.add_shot("13", set_name=S, subject="pip", shot="wide", azimuth=14, azimuth_to=8, fov=58, fov_to=54,
        card="Purpose=Pip arrives from the next-door house | Size=wide tracking | Continuity=pip walks west to kid home door",
        figs={
            "pip": {"walk": {"via": [[-6.0, 0.0, 3.2], [-9.5, 0.0, 3.8]], "frames": [0, 44]}, "facing": 90, "look": "kid"},
            "kid": {"at": [-12.5, 0.0, 4.0], "facing": -60, "look": "pip"},
        },
        acts={
            "pip": [{"kind": "wave", "f": "@Pip", "side": "r", "len": 24}],
            "kid": [{"kind": "expr", "f": "@moved", "expr": "worried"}],
        },
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "pip", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": 78, "azimuthTo": 70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 14 Pip was a new villager kid.
    sb.add_shot("14", set_name=S, subject="two:kid,pip", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=new neighbour introduction | Size=two-shot | Continuity=kid west, pip east, facing each other",
        figs={
            "kid": {"at": [-10.5, 0.0, 4.2], "facing": -70, "look": "pip"},
            "pip": {"at": [-9.0, 0.0, 4.1], "facing": 75, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "nod", "f": "@new", "len": 18}],
            "pip": [{"kind": "expr", "f": "@villager", "expr": "happy"}],
        },
        props=[BUCKET],
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]}], "open": False})

    # 15 Pip carried a bucket everywhere. (PLANT 1)
    sb.add_shot("15", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant: Pip's bucket | Size=medium | Continuity=pip solo presenting bucket, kid at edge",
        figs={
            "pip": {"at": [1.2, 0.0, 2.4], "facing": 180, "look": [1.0, 0.5, 0.0]},
            "kid": {"at": [-1.0, 0.0, 3.0], "facing": -80, "look": "pip"},
        },
        acts={"pip": [{"kind": "reach", "f": "@bucket", "target": [1.0, 0.5, 0.0], "len": 28}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [0.8, 0.6, 2.4], "facing": 0, "h": 1.3, "min_d": 6.5}, "start": 0, "end": "end", "size": "medium", "azimuth": -10, "azimuthTo": -2, "fov": 52, "fovTo": 48}]},
        props=[BUCKET],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 16 Pip always walked on the shady side. (PLANT 2)
    sb.add_shot("16", set_name=S, subject="pip", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=plant: Pip takes the north shade strip | Size=wide | Continuity=pip north strip east, kid south sunny lane",
        figs={
            "pip": {"walk": {"via": [[-9.0, 0.0, 2.3], [-4.5, 0.0, 2.3]], "frames": [0, 44]}, "facing": -90, "look": "cam"},
            "kid": {"at": [-7.0, 0.0, 4.6], "facing": -80, "look": "pip"},
        },
        acts={"kid": [{"kind": "expr", "f": "@shady", "expr": "worried"}]},
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "pip", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 17 Pip wore a shiny gold charm. (PLANT 3)
    sb.add_shot("17", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant: Pip's gold charm glints | Size=medium | Continuity=pip solo, charm held up",
        figs={"pip": {"at": [-6.0, 0.0, 3.4], "facing": 10, "look": "cam"}},
        acts={"pip": [{"kind": "present", "f": "@charm", "len": 28}, {"kind": "expr", "f": "@shiny", "expr": "happy"}]},
        props=[BELL],
        raw={"glints": [{"actor": "pip", "f": "@charm", "kind": "joy"}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 18 Pip snorted when he laughed. (PLANT 4)
    sb.add_shot("18", set_name=S, subject="pip", shot="three_quarter", azimuth=-14, azimuth_to=-8,
        card="Purpose=plant: Pip's piglin-like snort laugh | Size=medium | Continuity=pip bouncing with laughter, kid smiling",
        figs={
            "pip": {"at": [-6.0, 0.0, 3.4], "facing": 15, "look": "cam"},
            "kid": {"at": [-7.2, 0.0, 3.8], "facing": -60, "look": "pip"},
        },
        acts={
            "pip": [{"kind": "bounce", "f": "@snorted", "n": 2, "every": 12, "hop": 0.2}, {"kind": "expr", "f": "@laughed", "expr": "happy"}],
            "kid": [{"kind": "expr", "f": "@snorted", "expr": "happy"}],
        },
        props=[BUCKET, BELL],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 19 I thought Pip was scared of the sun.
    sb.add_shot("19", set_name=S, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=hero misreads Pip | Size=medium | Continuity=kid worried toward pip in shade",
        figs={
            "kid": {"at": [-7.0, 0.0, 2.6], "facing": -50, "look": "pip"},
            "pip": {"at": [-5.2, 0.0, 3.6], "facing": 70, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@copying", "expr": "worried"}, {"kind": "headShake", "f": "@copying", "len": 20}]},
        props=[BUCKET],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 20 So I showed him my shade spots.
    sb.add_shot("20", set_name=S, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=shade tour begins | Size=medium | Continuity=kid pointing east toward tree and well, pip following",
        figs={
            "kid": {"at": [-6.5, 0.0, 2.6], "facing": -80, "look": "pip"},
            "pip": {"at": [-8.0, 0.0, 2.8], "facing": -85, "look": "kid"},
        },
        acts={"kid": [{"kind": "point", "f": "@spots", "target": [-5.0, 1.2, 0.0], "len": 28}]},
        props=[BUCKET],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 21 The bakery wall was my favorite.
    sb.add_shot("21", set_name=S, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=spot 1: bakery wall shade | Size=wide | Continuity=kid+pip at stall south shade, baker behind",
        figs={
            "kid": {"walk": {"via": [[-13.5, 0.0, 2.7], [-11.8, 0.0, 2.5]], "frames": [0, 26]}, "facing": -90, "look": "pip"},
            "pip": {"walk": {"via": [[-12.2, 0.0, 2.9], [-10.6, 0.0, 2.7]], "frames": [4, 30]}, "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "point", "f": "@favorite", "target": [-11.0, 0.8, 1.5], "len": 26}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        props=[BUCKET],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 22 The big tree kept the coolest shade.
    sb.add_shot("22", set_name=S, subject="kid", shot="three_quarter", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=spot 2: big tree shade | Size=wide | Continuity=kid+pip under the lane tree",
        figs={
            "kid": {"at": [-5.4, 0.0, 2.2], "facing": 170, "look": [-5.0, 2.5, 0.5]},
            "pip": {"walk": {"via": [[-4.2, 0.0, 2.4], [-2.0, 0.0, 2.5]], "frames": [4, 44]}, "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "point", "f": "@coolest", "target": [-5.0, 2.5, 0.5], "len": 26}, {"kind": "expr", "f": "@tree", "expr": "happy"}]},
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-4.8, 0.7, 2.3], "facing": 0, "h": 1.8, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -10, "azimuthTo": 4, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 23 The old well had shade all day.
    sb.add_shot("23", set_name=S, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=spot 3: well shade | Size=wide | Continuity=kid+pip at well south side",
        figs={
            "kid": {"walk": {"via": [[-1.5, 0.0, 2.4], [0.6, 0.0, 2.4]], "frames": [0, 30]}, "facing": -90, "look": "pip"},
            "pip": {"walk": {"via": [[-0.2, 0.0, 2.6], [1.8, 0.0, 2.6]], "frames": [4, 34]}, "facing": -90, "look": "cam"},
        },
        acts={"kid": [{"kind": "point", "f": "@well", "target": [1.0, 1.2, 0.0], "len": 26}]},
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [1.2, 0.7, 2.5], "facing": 0, "h": 1.8, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -10, "azimuthTo": 4, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 24 Pip nodded at every spot.
    sb.add_shot("24", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=Pip accepts the tour | Size=medium | Continuity=pip at well nodding, kid relieved",
        figs={
            "pip": {"at": [1.8, 0.0, 2.6], "facing": 20, "look": "cam"},
            "kid": {"at": [0.6, 0.0, 2.4], "facing": -60, "look": "pip"},
        },
        acts={
            "pip": [{"kind": "nod", "f": "@nodded", "len": 24}],
            "kid": [{"kind": "expr", "f": "@every", "expr": "happy"}],
        },
        props=[BUCKET],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 25 That noon, Mum called me over.
    sb.add_shot("25", set_name=S, subject="mum", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=mum calls from home door at noon | Size=medium | Continuity=mum west waving, kid east turning",
        figs={
            "mum": {"at": [-13.0, 0.0, 3.2], "facing": -30, "look": "kid"},
            "kid": {"at": [-9.5, 0.0, 3.4], "facing": 90, "look": "mum"},
        },
        acts={"mum": [{"kind": "wave", "f": "@called", "side": "r", "len": 26}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": {"at": [-12.2, 0.7, 3.5], "facing": 0, "h": 1.9, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32, "blend": 0.0}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 26 Her shiny gold lunch sat in the sun.
    sb.add_shot("26", set_name=S, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=gold lunch waiting mid-square in the sun | Size=wide | Continuity=gold stack centre, kid west shade, mum far west",
        figs={
            "kid": {"at": [-2.5, 0.0, 3.0], "facing": -80, "look": "cam"},
            "mum": {"at": [-12.5, 0.0, 3.2], "facing": -70, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "point", "f": "@lunch", "target": [2.0, 0.6, 4.5], "len": 26}],
            "mum": [{"kind": "expr", "f": "@shiny", "expr": "worried"}],
        },
        props=[{**GOLD, "at": [2.0, 0.0, 4.5]}, {"id": "goldlunch2", "block": "gold_block", "at": [2.0, 1.0, 4.5], "scale": 0.9}],
        raw={"glints": [{"actor": "kid", "f": "@lunch", "kind": "joy"}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-0.5, 0.7, 3.8], "facing": 0, "h": 2.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -10, "azimuthTo": 4, "fov": 60, "fovTo": 56, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 27 "Carry it straight across," Mum said.
    sb.add_shot("27", set_name=S, subject="two:mum,kid", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=mum gives the noon task | Size=two-shot | Continuity=mum pointing east across the square",
        figs={
            "mum": {"at": [-12.5, 0.0, 3.4], "facing": -60, "look": "kid"},
            "kid": {"at": [-10.8, 0.0, 3.8], "facing": 75, "look": "mum"},
        },
        acts={"mum": [{"kind": "point", "f": "@across", "target": [2.0, 0.8, 4.5], "len": 28}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 28 "Before the noon bell rings."
    sb.add_shot("28", set_name=S, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=deadline: the noon bell | Size=medium low | Continuity=kid looking up at clock tower bell",
        figs={"kid": {"at": [3.0, 0.0, 4.3], "facing": -60, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@bell", "expr": "worried"}, {"kind": "headDrop", "f": "@rings", "len": 22}]},
        cam_overrides={"shots": [{"shot": "low_angle", "move": "hold", "subject": {"at": [4.2, 1.2, 2.5], "facing": 0, "h": 4.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -14, "azimuthTo": -6, "elevation": -8, "elevationTo": -6, "fov": 58, "fovTo": 54, "headroom": 0.28}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 29 I took one step into the sun.
    sb.add_shot("29", set_name=S, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-8,
        card="Purpose=first brave step into noon sun | Size=medium tracking | Continuity=kid steps east from shade strip",
        figs={"kid": {"walk": {"via": [[-1.5, 0.0, 3.2], [0.5, 0.0, 4.4]], "frames": [0, 24]}, "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@step", "expr": "worried"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 30 My ears smoked. I ran back!
    sb.add_shot("30", set_name=S, subject="kid", shot="medium", azimuth=14, azimuth_to=8,
        card="Purpose=burn panic, bolts back to shade | Size=medium tracking | Continuity=kid sprints west out of the sun",
        figs={
            "kid": {"walk": {"via": [[0.5, 0.0, 4.4], [-3.0, 0.0, 3.4]], "frames": [4, 32]}, "facing": 95, "look": "cam", "gait": "run"},
            "mum": {"at": [-6.5, 0.0, 3.0], "facing": -80, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "headShake", "f": "@smoked", "len": 22}, {"kind": "bounce", "f": "@smoked", "n": 3, "every": 7, "hop": 0.14}, {"kind": "expr", "f": "@smoked", "expr": "shock"}],
            "mum": [{"kind": "expr", "f": "@back", "expr": "shock"}, {"kind": "reach", "f": "@back", "target": [-3.0, 0.8, 3.4], "len": 24}],
        },
        props=[{"id": "bucketmum", "item": "water_bucket", "heldBy": "mum"}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 31 Pip watched from the bakery wall.
    sb.add_shot("31", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=Pip watching from the shade wall | Size=medium | Continuity=pip at stall shade looking east to square",
        figs={
            "pip": {"at": [-11.2, 0.0, 2.6], "facing": -80, "look": "kid"},
            "kid": {"at": [-3.0, 0.0, 3.2], "facing": 80, "look": "pip"},
        },
        acts={"pip": [{"kind": "expr", "f": "@watched", "expr": "worried"}]},
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": {"at": [-7.1, 0.7, 3.0], "facing": 0, "h": 1.8, "min_d": 14.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -10, "azimuthTo": 4, "fov": 58, "fovTo": 54, "headroom": 0.32, "blend": 0.0}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 32 Then Pip picked up the gold lunch.
    sb.add_shot("32", set_name=S, subject="pip", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=Pip reaches the gold lunch | Size=wide tracking | Continuity=pip walks east to the gold stack",
        figs={
            "pip": {"walk": {"via": [[-2.0, 0.0, 4.2], [1.6, 0.0, 4.4]], "frames": [0, 36]}, "facing": -90, "look": "cam"},
            "kid": {"at": [-3.5, 0.0, 3.0], "facing": -80, "look": "pip"},
        },
        acts={"pip": [{"kind": "reach", "f": "@picked", "target": [2.0, 0.6, 4.5], "len": 24}]},
        props=[{**GOLD, "at": [2.0, 0.0, 4.5]}],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "pip", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 33 Pip crossed the whole sunny square.
    sb.add_shot("33", set_name=S, subject="pip", shot="wide", azimuth=-16, azimuth_to=-8, fov=60, fov_to=56,
        card="Purpose=Pip crosses the noon square carrying lunch | Size=wide tracking | Continuity=pip strolls east in full sun, gold in hands",
        figs={
            "pip": {"walk": {"via": [[2.0, 0.0, 4.4], [7.5, 0.0, 4.3]], "frames": [0, 48]}, "facing": -90, "look": "cam"},
            "kid": {"at": [-3.0, 0.0, 3.0], "facing": -80, "look": "pip"},
        },
        acts={"pip": [{"kind": "expr", "f": "@crossed", "expr": "happy"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "pip", "scale": 0.9}],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "pip", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 60, "fovTo": 56, "headroom": 0.32}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 34 He did not run. He did not hide.
    sb.add_shot("34", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=Pip calm in the sun | Size=medium tracking | Continuity=pip slow walk east, unbothered",
        figs={
            "pip": {"walk": {"via": [[7.5, 0.0, 4.3], [9.8, 0.0, 4.35]], "frames": [0, 40]}, "facing": -90, "look": "cam"},
            "vkid1": {"at": [6.0, 0.0, 4.8], "facing": -90, "look": "pip"},
        },
        acts={"pip": [{"kind": "expr", "f": "@hide", "expr": "happy"}]},
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "pip", "scale": 0.9}],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 35 He gave the lunch to Mum.
    sb.add_shot("35", set_name=S, subject="two:pip,mum", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=Pip delivers lunch to Mum | Size=two-shot | Continuity=pip returns west, hands gold to mum at stall",
        figs={
            "pip": {"walk": {"via": [[-6.0, 0.0, 4.2], [-9.8, 0.0, 3.4]], "frames": [0, 40]}, "facing": 90, "look": "mum"},
            "mum": {"at": [-11.0, 0.0, 3.0], "facing": -60, "look": "pip"},
        },
        acts={
            "pip": [{"kind": "reach", "f": "@gave", "target": [-11.0, 0.9, 3.0], "len": 26}],
            "mum": [{"kind": "expr", "f": "@Mum", "expr": "happy"}],
        },
        props=[{"id": "goldlunch", "block": "gold_block", "heldBy": "pip", "scale": 0.9}],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-9.8, 0.7, 3.4], "facing": 0, "h": 1.9, "min_d": 9.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}, {"id": "mum", "f": [4, "end"]}], "open": False})

    # 36 Everyone in the square stared.
    sb.add_shot("36", set_name=S, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=60, fov_to=56,
        card="Purpose=whole square staring at Pip | Size=wide | Continuity=all faces turned to pip centre-west",
        figs={
            "kid": {"at": [-3.0, 0.0, 3.0], "facing": -80, "look": "pip"},
            "pip": {"at": [-9.5, 0.0, 3.4], "facing": 80, "look": "cam"},
            "baker": {"at": [-11.5, 0.0, 2.8], "facing": -30, "look": "pip"},
            "vkid1": {"at": [0.0, 0.0, 4.6], "facing": 90, "look": "pip"},
            "vkid2": {"at": [2.5, 0.0, 4.5], "facing": 100, "look": "pip"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@stared", "expr": "shock"}],
            "vkid1": [{"kind": "expr", "f": "@stared", "expr": "shock"}],
        },
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-3.0, 0.7, 4.0], "facing": 0, "h": 2.0, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 37 Then Pip lifted his bucket high.
    sb.add_shot("37", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=Pip raises the bucket | Size=medium | Continuity=pip reaching high with bucket, kid approaching",
        figs={
            "pip": {"at": [-7.0, 0.0, 3.6], "facing": -60, "look": "kid"},
            "kid": {"at": [-5.5, 0.0, 3.8], "facing": 80, "look": "pip"},
        },
        acts={"pip": [{"kind": "reach", "f": "@lifted", "target": [-5.5, 1.6, 3.8], "len": 28}]},
        props=[BUCKET],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 38 "Walk under this," Pip said.
    sb.add_shot("38", set_name=S, subject="two:pip,kid", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=bucket offered as shade | Size=two-shot | Continuity=pip holding bucket over kid's side",
        figs={
            "pip": {"at": [-5.8, 0.0, 3.8], "facing": -70, "look": "kid"},
            "kid": {"at": [-4.6, 0.0, 4.0], "facing": 80, "look": "pip"},
        },
        acts={
            "pip": [{"kind": "present", "f": "@under", "len": 28}, {"kind": "expr", "f": "@said", "expr": "happy"}],
            "kid": [{"kind": "expr", "f": "@under", "expr": "worried"}],
        },
        props=[BUCKET],
        compose={"see": [{"id": "pip", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 39 I took one step into the sun.
    sb.add_shot("39", set_name=S, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=rhyme: brave step, now under the bucket | Size=medium | Continuity=kid steps east, pip right behind with bucket",
        figs={
            "kid": {"walk": {"via": [[-4.0, 0.0, 4.2], [-2.0, 0.0, 4.4]], "frames": [0, 26]}, "facing": -90, "look": "cam"},
            "pip": {"walk": {"via": [[-5.2, 0.0, 4.0], [-3.2, 0.0, 4.2]], "frames": [0, 26]}, "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@step", "expr": "worried"}]},
        props=[BUCKET],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 40 Water dripped on my ears.
    sb.add_shot("40", set_name=S, subject="two:kid,pip", shot="two_shot", azimuth=-16, azimuth_to=-8,
        card="Purpose=bucket water keeps the kid safe crossing | Size=medium tracking | Continuity=pair walking east under bucket",
        figs={
            "kid": {"walk": {"via": [[-2.0, 0.0, 4.4], [1.5, 0.0, 4.35]], "frames": [0, 44]}, "facing": -90, "look": "cam"},
            "pip": {"walk": {"via": [[-2.9, 0.0, 3.9], [0.6, 0.0, 3.85]], "frames": [0, 44]}, "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@dripped", "expr": "happy"}]},
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]}], "open": False})

    # 41 I crossed the square with Pip.
    sb.add_shot("41", set_name=S, subject="kid", shot="wide", azimuth=-16, azimuth_to=-8, fov=60, fov_to=56,
        card="Purpose=shared crossing in full sun | Size=wide tracking | Continuity=pair east across the square, crowd watching",
        figs={
            "kid": {"walk": {"via": [[1.5, 0.0, 4.35], [6.5, 0.0, 4.3]], "frames": [0, 50]}, "facing": -90, "look": "cam"},
            "pip": {"walk": {"via": [[0.3, 0.0, 4.15], [5.3, 0.0, 4.1]], "frames": [0, 50]}, "facing": -90, "look": "kid"},
            "vkid1": {"at": [2.0, 0.0, 4.9], "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@crossed", "expr": "happy"}]},
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 60, "fovTo": 56, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 42 Mum clapped by the bakery door.
    sb.add_shot("42", set_name=S, subject="mum", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=mum applauding at the stall | Size=medium | Continuity=mum arms up cheering west end",
        figs={
            "mum": {"at": [-11.0, 0.0, 3.0], "facing": -20, "look": "cam"},
            "kid": {"at": [-5.0, 0.0, 4.2], "facing": 80, "look": "mum"},
        },
        acts={"mum": [{"kind": "armsUp", "f": "@clapped", "len": 26}, {"kind": "expr", "f": "@clapped", "expr": "happy"}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 43 The baker and the kids cheered.
    sb.add_shot("43", set_name=S, subject="baker", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=square cheering | Size=wide | Continuity=baker west, vkids east, all arms up",
        figs={
            "baker": {"at": [-11.5, 0.0, 2.4], "facing": 0, "look": "cam"},
            "vkid1": {"at": [0.5, 0.0, 4.7], "facing": -40, "look": "cam"},
            "vkid2": {"at": [3.0, 0.0, 4.6], "facing": -10, "look": "cam"},
            "pip": {"at": [-6.5, 0.0, 4.0], "facing": 80, "look": "baker"},
        },
        acts={
            "baker": [{"kind": "armsUp", "f": "@cheered", "len": 26}],
            "vkid1": [{"kind": "bounce", "f": "@cheered", "n": 3, "every": 12, "hop": 0.24}],
            "vkid2": [{"kind": "armsUp", "f": "@kids", "len": 26}],
        },
        props=[BUCKET],
        compose={"see": [{"id": "baker", "f": [4, "end"]}], "open": False})

    # 44 Pip laughed. His snort echoed!
    sb.add_shot("44", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=snort payoff, joyful close | Size=medium | Continuity=pip laughing solo-ish, kid grinning",
        figs={
            "pip": {"at": [-6.5, 0.0, 4.0], "facing": 10, "look": "cam"},
            "kid": {"at": [-7.8, 0.0, 4.2], "facing": -60, "look": "pip"},
        },
        acts={
            "pip": [{"kind": "bounce", "f": "@echoed", "n": 3, "every": 12, "hop": 0.22}, {"kind": "expr", "f": "@laughed", "expr": "happy"}],
            "kid": [{"kind": "expr", "f": "@snort", "expr": "happy"}],
        },
        props=[BUCKET, BELL],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 45 Then I asked Pip one question.
    sb.add_shot("45", set_name=S, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=the question beat | Size=medium | Continuity=kid turning to pip, curious",
        figs={
            "kid": {"at": [-7.2, 0.0, 4.0], "facing": -60, "look": "pip"},
            "pip": {"at": [-6.0, 0.0, 3.8], "facing": 70, "look": "kid"},
        },
        acts={"kid": [{"kind": "point", "f": "@question", "target": [-6.0, 0.8, 3.8], "len": 26}, {"kind": "expr", "f": "@asked", "expr": "worried"}]},
        props=[BUCKET],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 46 "Why did you practice hiding from the sun?"
    sb.add_shot("46", set_name=S, subject="two:kid,pip", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=asking why | Size=two-shot | Continuity=faces together, the big question",
        figs={
            "kid": {"at": [-7.0, 0.0, 3.9], "facing": -65, "look": "pip"},
            "pip": {"at": [-5.8, 0.0, 3.7], "facing": 70, "look": "kid"},
        },
        acts={"kid": [{"kind": "present", "f": "@carry", "len": 28}]},
        props=[BUCKET, BELL],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-6.4, 0.7, 3.9], "facing": 0, "h": 1.6, "min_d": 7.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "pip", "f": [4, "end"]}], "open": False})

    # 47 Pip pointed at his bucket and bell.
    sb.add_shot("47", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=Pip gestures to the planted props | Size=medium | Continuity=pip pointing at bucket then bell",
        figs={
            "pip": {"at": [-5.8, 0.0, 3.7], "facing": 15, "look": "cam"},
            "kid": {"at": [-7.0, 0.0, 3.9], "facing": -60, "look": "pip"},
        },
        acts={"pip": [{"kind": "point", "f": "@pointed", "target": [-5.8, 0.5, 4.4], "len": 28}]},
        props=[BUCKET, BELL],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 48 "The bucket. The shady side. The bell. The snort." LIST PAYOFF
    sb.add_shot("48", set_name=S, subject="pip", shot="three_quarter", azimuth=-12, azimuth_to=-6,
        card="Purpose=plant list re-read | Size=medium push | Continuity=pip with bucket+bell in frame, snort bounce lands last word",
        figs={"pip": {"at": [-5.8, 0.0, 3.7], "facing": 0, "look": "cam"}},
        acts={"pip": [{"kind": "present", "f": "@bucket", "len": 40}, {"kind": "bounce", "f": "@snort", "n": 1, "every": 1, "hop": 0.18}]},
        props=[BUCKET, BELL],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 49 "I practiced being a piglin kid," Pip said.
    sb.add_shot("49", set_name=S, subject="pip", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=the truth | Size=medium | Continuity=pip earnest to lens",
        figs={"pip": {"at": [-5.8, 0.0, 3.7], "facing": 0, "look": "cam"}},
        acts={"pip": [{"kind": "expr", "f": "@job", "expr": "happy"}, {"kind": "nod", "f": "@trained", "len": 20}]},
        props=[BUCKET, BELL],
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 50 "So you would not feel alone."
    sb.add_shot("50", set_name=S, subject="kid", shot="face_closeup",
        card="Purpose=kid receiving the reason | Size=face close-up | Continuity=solo kid, tears to smile",
        figs={"kid": {"at": [-6.6, 0.0, 3.9], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@faint", "expr": "happy_tears"}, {"kind": "nod", "f": "@carry", "len": 18}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 51 Now Pip walks on the sunny side.
    sb.add_shot("51", set_name=S, subject="pip", shot="wide", azimuth=-16, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=Pip chooses the sunny lane now | Size=wide tracking | Continuity=pip strutting south sunny strip eastward",
        figs={
            "pip": {"walk": {"via": [[-7.0, 0.0, 4.7], [-3.0, 0.0, 4.6]], "frames": [0, 44]}, "facing": -90, "look": "cam"},
            "kid": {"at": [-6.0, 0.0, 2.6], "facing": -80, "look": "pip"},
        },
        acts={"pip": [{"kind": "expr", "f": "@sunny", "expr": "happy"}]},
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "pip", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 52 I still dash from shade to shade.
    sb.add_shot("52", set_name=S, subject="kid", shot="medium", azimuth=-18, azimuth_to=-10,
        card="Purpose=kid still dashes (rhyme) | Size=medium tracking | Continuity=kid north shade strip eastward run",
        figs={"kid": {"walk": {"via": [[-6.0, 0.0, 2.3], [-2.0, 0.0, 2.25]], "frames": [0, 34]}, "facing": -90, "look": "cam", "gait": "run"}},
        acts={"kid": [{"kind": "expr", "f": "@dash", "expr": "happy"}]},
        props=[],
        cam_overrides={"shots": [{"shot": "medium", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "medium", "azimuth": -78, "azimuthTo": -70, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 53 But now my best friend dashes too.
    sb.add_shot("53", set_name=S, subject="pip", shot="three_quarter", azimuth=-18, azimuth_to=-10,
        card="Purpose=Pip dashes beside him | Size=medium tracking | Continuity=pip north strip run matching kid",
        figs={
            "pip": {"walk": {"via": [[-6.0, 0.0, 2.3], [-2.0, 0.0, 2.3]], "frames": [0, 34]}, "facing": -90, "look": "kid", "gait": "run"},
            "kid": {"walk": {"via": [[-6.4, 0.0, 2.5], [-2.4, 0.0, 2.45]], "frames": [0, 34]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"pip": [{"kind": "bounce", "f": "@friend", "n": 2, "every": 14, "hop": 0.2}]},
        props=[BUCKET],
        cam_overrides={"shots": [{"shot": "three_quarter", "move": "track", "subject": "pip", "start": 0, "end": "end", "size": "medium", "azimuth": -78, "azimuthTo": -70, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    # 54 At dusk, we hung the bucket by the tree. (CUT to town-dusk)
    sb.add_shot("54", set_name=D, cut=True, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=bucket hung by the shade tree for tomorrow | Size=medium | Continuity=kid reaching to tree branch, pip holding bucket up",
        figs={
            "kid": {"at": [-6.0, 0.0, 2.6], "facing": -60, "look": "pip"},
            "pip": {"at": [-4.8, 0.0, 2.5], "facing": 70, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": "@tree", "target": [-4.9, 1.1, 2.5], "len": 28}, {"kind": "expr", "f": "@dusk", "expr": "happy"}],
            "pip": [{"kind": "expr", "f": "@bucket", "expr": "happy"}],
        },
        props=[BUCKET],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 55 Pip's bell rang all the way home.
    sb.add_shot("55", set_name=D, subject="pip", shot="wide", azimuth=16, azimuth_to=8, fov=58, fov_to=54,
        card="Purpose=final image: pair walks home at dusk, bell ringing | Size=wide tracking | Continuity=both westward along lane into lantern light",
        figs={
            "pip": {"walk": {"via": [[-4.8, 0.0, 2.5], [-9.0, 0.0, 2.8]], "frames": [0, 50]}, "facing": 90, "look": "cam"},
            "kid": {"walk": {"via": [[-6.0, 0.0, 2.6], [-10.0, 0.0, 2.9]], "frames": [0, 50]}, "facing": 90, "look": "cam"},
        },
        acts={
            "pip": [{"kind": "expr", "f": "@charm", "expr": "happy"}],
            "kid": [{"kind": "expr", "f": "@home", "expr": "happy"}],
        },
        props=[BELL],
        raw={"fadeBlack": [[0, 0.0], ["end-20", 0.0], ["end", 1.0]]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "pip", "start": 0, "end": "end", "size": 0.26, "sizeTo": 0.24, "azimuth": 78, "azimuthTo": 70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "pip", "f": [4, "end"]}], "open": False})

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
