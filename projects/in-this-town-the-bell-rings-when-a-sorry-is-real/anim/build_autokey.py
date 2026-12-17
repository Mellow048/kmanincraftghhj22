#!/usr/bin/env python3
"""Shot choreography for `in-this-town-the-bell-rings-when-a-sorry-is-real` (87 shots).

Every shot is a declared scene cut (`_scene`) with an explicit open-+Z camera so the
square, cottage, drain and tunnel sets read cleanly. Sync frames come from the aligned
words (core.L), so a re-record keeps the timing. All named story objects (bell tower,
blue disc, basket, crate, bread, flowers, bucket, SORRY banner, candle, grate, string,
towel, jukebox, coins) are staged as real props and animated on their spoken words.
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
from prefabs import build_cast  # noqa: E402
from mcshort import core  # noqa: E402

SLUG = PROJ.name
ANCH = json.loads((PROJ / "sets" / "anchors.json").read_text(encoding="utf-8"))
SS = ANCH["shotSets"]
BELL = [-2, 9, -7]


# ---------------------------------------------------------------- prop builders
def _box(size, *, off=(0, 0, 0), color=None, tex=None, faces=None, uv=None):
    b = {"size": [round(float(v), 3) for v in size], "off": [round(float(v), 3) for v in off]}
    if color:
        b["color"] = color
    if tex:
        b["tex"] = tex
    if faces:
        b["faces"] = faces
    if uv:
        b["uv"] = uv
    return b


def bp_at(at, boxes, *, tags=None, facing=0.0, f0=0):
    spec = {
        "path": [{"f": int(f0), "at": [round(float(v), 3) for v in at], "facing": float(facing)}],
        "boxes": boxes,
        "f0": int(f0),
        "shadow": True,
    }
    if tags:
        spec["tags"] = list(tags)
    return spec


def bp_path(path, boxes, *, tags=None, f0=0):
    spec = {"path": path, "boxes": boxes, "f0": int(f0), "shadow": True}
    if tags:
        spec["tags"] = list(tags)
    return spec


def _key(f, at, *, ease=None, rot=None, facing=None, hidden=None):
    k = {"f": int(f), "at": [round(float(v), 3) for v in at]}
    if ease:
        k["ease"] = ease
    if rot is not None:
        k["rot"] = [round(float(v), 2) for v in rot]
    if facing is not None:
        k["facing"] = float(facing)
    if hidden is not None:
        k["hidden"] = bool(hidden)
    return k


def bell_raw(*, rings=None, silent_at=None, wave="both", radius=7, color="#ffd76a", swing=3, ground=0.0):
    d = {
        "at": list(BELL),
        "attach": "ceiling",
        "facing": "north",
        "from": "south",
        "rings": [int(r) for r in (rings or [])],
        "swing": swing,
        "wave": wave,
        "radius": radius,
        "color": color,
    }
    if ground is not None:
        d["ground"] = float(ground)
    return d


def disc_prop(at, *, path=None, hidden_f=None, tags=("disc", "blue", "song")):
    boxes = [
        _box([0.66, 0.055, 0.66], color="#1f5fae", off=[0, 0, 0]),
        _box([0.54, 0.075, 0.54], color="#4a9bea", off=[0, 0, 0]),
        _box([0.24, 0.095, 0.24], color="#c5e6ff", off=[0, 0, 0]),
        _box([0.10, 0.105, 0.10], color="#153f78", off=[0, 0, 0]),
    ]
    if path is not None:
        p = list(path)
        if hidden_f is not None:
            last_at = p[-1]["at"]
            p.append({"f": int(hidden_f), "at": list(last_at), "hidden": True})
        return bp_path(p, boxes, tags=list(tags))
    if hidden_f is not None:
        return bp_path([_key(0, at), _key(hidden_f, at, hidden=True)], boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def basket_prop(at, *, full=False, path=None, hidden_f=None, tags=("basket",)):
    boxes = [
        _box([0.86, 0.46, 0.62], color="#96652f", off=[0, 0.23, 0]),
        _box([0.92, 0.10, 0.68], color="#b98547", off=[0, 0.48, 0]),
        _box([0.12, 0.34, 0.64], color="#c79a5b", off=[-0.30, 0.30, 0]),
        _box([0.12, 0.34, 0.64], color="#7d5226", off=[0.30, 0.30, 0]),
        _box([0.10, 0.34, 0.10], color="#b98547", off=[-0.34, 0.62, 0]),
        _box([0.10, 0.34, 0.10], color="#b98547", off=[0.34, 0.62, 0]),
        _box([0.68, 0.08, 0.08], color="#b98547", off=[0, 0.80, 0]),
    ]
    if full:
        boxes.append(_box([0.44, 0.24, 0.30], color="#c98a45", off=[0, 0.58, 0]))
    if path is not None:
        p = list(path)
        if hidden_f is not None:
            p.append({"f": int(hidden_f), "at": list(p[-1]["at"]), "hidden": True})
        return bp_path(p, boxes, tags=list(tags))
    if hidden_f is not None:
        return bp_path([_key(0, at), _key(hidden_f, at, hidden=True)], boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def bread_prop(at, *, count=2, path=None, tags=("bread", "loaf", "loaves", "tray")):
    boxes = [_box([1.14, 0.10, 0.66], color="#6d4a2b", off=[0, 0.05, 0])]
    for i in range(count):
        ox = (-0.28 + i * 0.56) if count > 1 else 0.0
        boxes.append(_box([0.46, 0.26, 0.38], color="#b97835", off=[ox, 0.23, 0.01]))
        boxes.append(_box([0.40, 0.10, 0.34], color="#d59a52", off=[ox, 0.41, 0.01]))
        boxes.append(_box([0.10, 0.04, 0.28], color="#8d5627", off=[ox - 0.10, 0.47, 0.01]))
    if path is not None:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def flowers_prop(at, *, path=None):
    boxes = [
        _box([0.10, 0.46, 0.10], color="#427a35", off=[-0.20, 0.23, 0]),
        _box([0.28, 0.22, 0.28], color="#d83b36", off=[-0.20, 0.55, 0]),
        _box([0.10, 0.54, 0.10], color="#427a35", off=[0.04, 0.27, 0.05]),
        _box([0.30, 0.22, 0.30], color="#e94a41", off=[0.04, 0.65, 0.05]),
        _box([0.10, 0.42, 0.10], color="#427a35", off=[0.26, 0.21, 0]),
        _box([0.24, 0.20, 0.24], color="#f0c83a", off=[0.26, 0.52, 0]),
        _box([0.34, 0.10, 0.24], color="#56713d", off=[0.04, 0.06, 0.02]),
    ]
    if path is not None:
        return bp_path(path, boxes, tags=["poppy", "flowers", "dandelion"])
    return bp_at(at, boxes, tags=["poppy", "flowers", "dandelion"])


def bucket_prop(at, *, path=None, water_hidden_f=None):
    boxes = [
        _box([0.54, 0.50, 0.54], color="#465565", off=[0, 0.25, 0]),
        _box([0.62, 0.09, 0.62], color="#8c9aa8", off=[0, 0.53, 0]),
        _box([0.12, 0.30, 0.10], color="#6f7e8c", off=[0, 0.62, 0]),
    ]
    water = _box([0.46, 0.07, 0.46], color="#4fa8dd", off=[0, 0.56, 0])
    if path is not None:
        return bp_path(path, boxes + [water], tags=["bucket", "water"])
    if water_hidden_f is not None:
        # water visible from 0, hidden on the fill word? invert: start hidden, reveal
        base = bp_path([_key(0, at, hidden=True), _key(water_hidden_f, at, hidden=False)], [water], tags=["water", "bucket"])
        return [bp_at(at, boxes, tags=["bucket"]), base]
    return bp_at(at, boxes + [water], tags=["bucket", "water"])


def broom_prop(at, *, path=None):
    boxes = [
        _box([0.08, 1.46, 0.08], color="#8a5f35", off=[0, 0.55, 0]),
        _box([0.50, 0.22, 0.16], color="#c9a65a", off=[0, -0.26, 0]),
        _box([0.58, 0.08, 0.20], color="#8f713b", off=[0, -0.16, 0]),
    ]
    if path is not None:
        return bp_path(path, boxes, tags=["broom", "porch", "sweep"])
    return bp_at(at, boxes, tags=["broom", "porch", "sweep"])


def banner_prop(at, *, path=None, tags=("banner", "sorry", "paper", "sign")):
    boxes = [
        _box([3.3, 1.15, 0.08], color="#f1ead6", off=[0, 0, 0]),
        _box([3.5, 0.10, 0.10], color="#6b4d2a", off=[0, 0.64, 0]),
        _box([0.36, 0.54, 0.08], color="#b23b34", off=[-1.10, 0, 0.06]),
        _box([0.36, 0.54, 0.08], color="#b23b34", off=[-0.55, 0, 0.06]),
        _box([0.36, 0.54, 0.08], color="#b23b34", off=[0.0, 0, 0.06]),
        _box([0.36, 0.54, 0.08], color="#b23b34", off=[0.55, 0, 0.06]),
        _box([0.36, 0.54, 0.08], color="#b23b34", off=[1.10, 0, 0.06]),
    ]
    if path is not None:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def crate_prop(at, *, path=None, tags=("crate", "wood")):
    boxes = [
        _box([0.92, 0.84, 0.92], color="#8a5f33", off=[0, 0.42, 0]),
        _box([1.00, 0.10, 1.00], color="#a87842", off=[0, 0.82, 0]),
        _box([1.00, 0.10, 1.00], color="#6f4a26", off=[0, 0.08, 0]),
        _box([0.10, 0.84, 0.98], color="#a87842", off=[-0.44, 0.42, 0]),
        _box([0.10, 0.84, 0.98], color="#6f4a26", off=[0.44, 0.42, 0]),
    ]
    if path is not None:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def grate_prop(at, *, vertical=True, bent=False, path=None, tags=("grate", "bars", "iron", "drain")):
    if vertical:
        boxes = [
            _box([1.74, 0.14, 0.16], color="#3f464d", off=[0, 0.76, 0]),
            _box([1.74, 0.14, 0.16], color="#3f464d", off=[0, -0.70, 0]),
            _box([0.14, 1.56, 0.16], color="#4a525a", off=[-0.82, 0.03, 0]),
            _box([0.14, 1.56, 0.16], color="#4a525a", off=[0.82, 0.03, 0]),
            _box([0.11, 1.46, 0.11], color="#5c656e", off=[-0.58, 0.03, 0.02]),
            _box([0.11, 1.46, 0.11], color="#5c656e", off=[-0.32, 0.03, 0.02]),
            _box([0.11, 1.46, 0.11], color="#5c656e", off=[-0.06, 0.03, 0.02]),
        ]
        if bent:
            # one bent bar bowed wider on the right leaving a kid-sized gap
            boxes.append(_box([0.11, 1.10, 0.11], color="#6b747d", off=[0.30, 0.18, 0.10]))
            boxes.append(_box([0.11, 0.42, 0.11], color="#6b747d", off=[0.42, -0.48, 0.16]))
            boxes.append(_box([0.11, 1.30, 0.11], color="#5c656e", off=[0.66, 0.03, 0.02]))
            boxes.append(_box([0.42, 0.10, 0.12], color="#8a929a", off=[0.42, 0.78, 0.12]))
            boxes.append(_box([0.40, 0.10, 0.12], color="#8a929a", off=[0.42, -0.72, 0.12]))
        else:
            boxes.append(_box([0.11, 1.46, 0.11], color="#5c656e", off=[0.20, 0.03, 0.02]))
            boxes.append(_box([0.11, 1.46, 0.11], color="#5c656e", off=[0.46, 0.03, 0.02]))
            boxes.append(_box([0.11, 1.46, 0.11], color="#5c656e", off=[0.66, 0.03, 0.02]))
        if path is not None:
            return bp_path(path, boxes, tags=list(tags))
        return bp_at(at, boxes, tags=list(tags))
    # flat storm-drain grate lying on the cobbles
    boxes = [
        _box([1.72, 0.10, 1.24], color="#3e454c", off=[0, 0, 0]),
        _box([0.12, 0.12, 1.18], color="#5c656e", off=[-0.62, 0.03, 0]),
        _box([0.12, 0.12, 1.18], color="#5c656e", off=[-0.32, 0.03, 0]),
        _box([0.12, 0.12, 1.18], color="#5c656e", off=[-0.02, 0.03, 0]),
        _box([0.12, 0.12, 1.18], color="#5c656e", off=[0.28, 0.03, 0]),
        _box([0.12, 0.12, 1.18], color="#5c656e", off=[0.58, 0.03, 0]),
    ]
    if bent:
        boxes.append(_box([0.12, 0.14, 0.70], color="#8a929a", off=[0.43, 0.06, 0.14]))
    if path is not None:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def window_prop(at, *, broken=True):
    boxes = [
        _box([1.60, 0.14, 0.14], color="#5f4126", off=[0, 0.83, 0]),
        _box([1.60, 0.14, 0.14], color="#5f4126", off=[0, -0.83, 0]),
        _box([0.14, 1.80, 0.14], color="#5f4126", off=[-0.73, 0, 0]),
        _box([0.14, 1.80, 0.14], color="#5f4126", off=[0.73, 0, 0]),
        _box([0.10, 1.58, 0.10], color="#7a5836", off=[0, 0, 0.02]),
        _box([1.48, 0.10, 0.10], color="#7a5836", off=[0, 0.05, 0.02]),
    ]
    if broken:
        boxes += [
            _box([0.42, 0.44, 0.06], color="#9fd4ef", off=[-0.42, 0.42, 0.04]),
            _box([0.36, 0.50, 0.06], color="#bfe6f8", off=[0.38, 0.44, 0.04]),
            _box([0.34, 0.30, 0.06], color="#8bc6e4", off=[-0.44, -0.36, 0.04]),
            _box([0.26, 0.22, 0.06], color="#d6effb", off=[0.52, -0.44, 0.04]),
        ]
    else:
        boxes += [
            _box([0.68, 0.68, 0.06], color="#a9d9f1", off=[-0.35, 0.38, 0.04]),
            _box([0.68, 0.68, 0.06], color="#a9d9f1", off=[0.35, 0.38, 0.04]),
            _box([0.68, 0.68, 0.06], color="#a9d9f1", off=[-0.35, -0.38, 0.04]),
            _box([0.68, 0.68, 0.06], color="#a9d9f1", off=[0.35, -0.38, 0.04]),
        ]
    return bp_at(at, boxes, tags=["window", "glass", "broken" if broken else "whole"])


def shards_prop(at):
    boxes = [
        _box([0.30, 0.06, 0.22], color="#a9d9f1", off=[-0.25, 0.03, 0.06], ),
        _box([0.22, 0.06, 0.18], color="#d6effb", off=[0.18, 0.03, -0.08]),
        _box([0.18, 0.05, 0.20], color="#8bc6e4", off=[0.46, 0.025, 0.14]),
        _box([0.16, 0.05, 0.14], color="#bfe6f8", off=[-0.52, 0.025, -0.14]),
    ]
    return bp_at(at, boxes, tags=["shards", "glass", "broken"])


def string_nail_prop(path):
    boxes = [
        _box([0.04, 0.92, 0.04], color="#dcd6c4", off=[0, -0.46, 0]),
        _box([0.05, 0.34, 0.05], color="#e7e1cf", off=[0, -1.05, 0]),
        _box([0.20, 0.42, 0.10], color="#7b838c", off=[0.02, -1.36, 0]),
        _box([0.10, 0.14, 0.12], color="#98a1aa", off=[0.14, -1.50, 0]),
    ]
    return bp_path(path, boxes, tags=["string", "nail", "hook"])


def candle_prop(at):
    boxes = [
        _box([0.18, 0.36, 0.18], color="#efe3b0", off=[0, 0.18, 0]),
        _box([0.04, 0.08, 0.04], color="#3a2c1f", off=[0, 0.40, 0]),
        _box([0.30, 0.06, 0.30], color="#6b6658", off=[0, 0.03, 0]),
    ]
    return bp_at(at, boxes, tags=["candle", "wax"])


def flame_prop(at, *, hidden_f=None, path=None):
    boxes = [
        _box([0.16, 0.26, 0.16], color="#ffb347", off=[0, 0, 0]),
        _box([0.09, 0.15, 0.09], color="#fff1a8", off=[0, 0.02, 0]),
    ]
    if path is not None:
        return bp_path(path, boxes, tags=["flame", "fire", "candle", "light"])
    if hidden_f is not None:
        return bp_path([_key(0, at), _key(hidden_f, at, hidden=True)], boxes, tags=["flame", "fire", "candle", "light"])
    return bp_at(at, boxes, tags=["flame", "fire", "candle", "light"])


def jukebox_prop(at, *, glow_f=None, tags=("jukebox", "radio", "music")):
    boxes = [
        _box([1.45, 1.62, 0.92], color="#6b4426", off=[0, 0.81, 0]),
        _box([1.58, 0.20, 1.02], color="#4a2f1b", off=[0, 1.70, 0]),
        _box([0.94, 0.52, 0.08], color="#d9a441", off=[0, 1.20, 0.49]),
        _box([0.72, 0.15, 0.08], color="#231a12", off=[0, 1.42, 0.53]),
        _box([0.36, 0.36, 0.08], color="#2d2118", off=[-0.36, 0.58, 0.49]),
        _box([0.36, 0.36, 0.08], color="#2d2118", off=[0.36, 0.58, 0.49]),
        _box([1.26, 0.10, 0.10], color="#8b5a34", off=[0, 0.06, 0.47]),
    ]
    if glow_f is not None:
        boxes.append(_box([0.90, 0.14, 0.06], color="#ffe37a", off=[0, 1.02, 0.53]))
    return bp_at(at, boxes, tags=list(tags))


def coins_prop(at, *, path=None, count=5, tags=("coin", "coins", "gold")):
    boxes = []
    for i in range(count):
        ox = (-0.16 + (i % 3) * 0.16)
        oz = (-0.08 + (i // 3) * 0.16)
        boxes.append(_box([0.15, 0.05, 0.15], color="#f2cf4a", off=[ox, 0.03 + i * 0.012, oz]))
        boxes.append(_box([0.09, 0.055, 0.09], color="#fff0a0", off=[ox, 0.045 + i * 0.012, oz]))
    if path is not None:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def towel_prop(at, *, path=None, tags=("towel", "cloth")):
    boxes = [
        _box([0.64, 0.16, 0.44], color="#f2f2ea", off=[0, 0, 0]),
        _box([0.64, 0.05, 0.44], color="#7fb2d8", off=[0, 0.11, 0]),
        _box([0.14, 0.17, 0.46], color="#dfe6ea", off=[-0.26, 0, 0]),
    ]
    if path is not None:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def water_prop(at, *, size=(1.4, 0.06, 1.0), color="#356a94", tags=("water", "puddle"), path=None):
    boxes = [
        _box(list(size), color=color, off=[0, 0, 0]),
        _box([size[0] * 0.55, 0.03, size[2] * 0.45], color="#6fb4de", off=[size[0] * 0.12, 0.045, -size[2] * 0.1]),
    ]
    if path is not None:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def fountain_prop():
    return [
        water_prop([4.0, 1.04, 4.0], size=(2.3, 0.06, 2.3), color="#4b8fc2", tags=("water", "fountain")),
        bp_at([4.0, 0.0, 6.45],
              [_box([3.4, 0.34, 0.9], color="#8b8f96", off=[0, 0.17, 0]),
               _box([3.6, 0.10, 1.0], color="#a4a8af", off=[0, 0.36, 0])],
              tags=["step", "stone", "fountain"]),
    ]


def drip_prop(at, *, count=2, tags=("water", "drip", "wet")):
    boxes = []
    for i in range(count):
        ox = -0.18 + i * 0.34
        boxes.append(_box([0.08, 0.46, 0.08], color="#6fb4de", off=[ox, 0, 0]))
        boxes.append(_box([0.13, 0.13, 0.13], color="#bfe6f8", off=[ox, -0.30, 0]))
    return bp_at(at, boxes, tags=list(tags))


def mud_prop(at, *, hidden_f=None):
    boxes = [
        _box([0.22, 0.06, 0.18], color="#5f482c", off=[-0.12, 0.02, 0.06]),
        _box([0.16, 0.05, 0.14], color="#725736", off=[0.16, 0.02, -0.04]),
        _box([0.12, 0.05, 0.12], color="#4c3a22", off=[0.02, 0.04, 0.14]),
    ]
    if hidden_f is not None:
        return bp_path([_key(0, at), _key(hidden_f, at, hidden=True)], boxes, tags=["mud", "dirt"])
    return bp_at(at, boxes, tags=["mud", "dirt"])


def gravel_prop(at, *, size=(1.6, 0.06, 1.1)):
    boxes = [
        _box(list(size), color="#6c7069", off=[0, 0, 0]),
        _box([0.26, 0.10, 0.22], color="#8d9188", off=[-size[0] * 0.25, 0.04, 0.1]),
        _box([0.20, 0.09, 0.18], color="#565b54", off=[size[0] * 0.22, 0.04, -0.12]),
        _box([0.16, 0.09, 0.16], color="#a0a399", off=[size[0] * 0.05, 0.04, size[2] * 0.26]),
    ]
    return bp_at(at, boxes, tags=["gravel", "stone", "tunnel"])


def moss_prop(at, *, size=(1.0, 1.2, 0.2), tags=("moss", "stone", "wall")):
    boxes = [
        _box(list(size), color="#4f6b3c", off=[0, 0, 0]),
        _box([size[0] * 0.7, size[1] * 0.35, 0.16], color="#66864d", off=[-0.1, size[1] * 0.22, 0.12]),
        _box([size[0] * 0.5, size[1] * 0.25, 0.16], color="#3f5730", off=[0.2, -size[1] * 0.2, 0.12]),
    ]
    return bp_at(at, boxes, tags=list(tags))


def door_prop(at, *, path=None, tags=("door", "doorway", "wood")):
    boxes = [
        _box([1.06, 1.98, 0.14], color="#7a5230", off=[0, 1.0, 0]),
        _box([0.82, 0.72, 0.16], color="#986a3f", off=[0, 1.48, 0.02]),
        _box([0.82, 0.72, 0.16], color="#986a3f", off=[0, 0.58, 0.02]),
        _box([0.10, 0.10, 0.18], color="#e0c15a", off=[0.34, 0.95, 0.04]),
    ]
    if path is not None:
        return bp_path(path, boxes, tags=list(tags))
    return bp_at(at, boxes, tags=list(tags))


def posts_prop(at, *, spread=2.0, tags=("posts", "wood", "banner")):
    boxes = [
        _box([0.16, 2.6, 0.16], color="#7d5a37", off=[-spread, 1.2, 0]),
        _box([0.16, 2.6, 0.16], color="#7d5a37", off=[spread, 1.2, 0]),
        _box([0.30, 0.14, 0.30], color="#5e442a", off=[-spread, 2.54, 0]),
        _box([0.30, 0.14, 0.30], color="#5e442a", off=[spread, 2.54, 0]),
    ]
    return bp_at(at, boxes, tags=list(tags))


# ---------------------------------------------------------------- camera helper
STYLES = ["three_quarter", "two_shot", "medium", "wide", "closeup", "low_angle", "high_angle", "over_shoulder"]
DISTS = {"closeup": 4.2, "face_closeup": 3.9, "medium": 5.4, "three_quarter": 6.1, "two_shot": 6.2,
         "low_angle": 6.4, "high_angle": 6.6, "over_shoulder": 5.8, "wide": 8.2, "establishing": 9.0}


def _fig_pt(fv):
    if isinstance(fv.get("at"), list):
        return list(fv["at"])
    w = fv.get("walk")
    if isinstance(w, dict) and isinstance(w.get("via"), list) and w["via"]:
        p = w["via"][0]
        if isinstance(p, list):
            return list(p)
    ks = fv.get("keys")
    if isinstance(ks, list) and ks and isinstance(ks[0].get("at"), list):
        return list(ks[0]["at"])
    return [0.0, 0.0, 4.5]


def build():
    core.init(SLUG)

    def N(sid):
        try:
            return int(core.N(sid))
        except Exception:
            return 60

    def W(sid, word, nth=0, default=None):
        try:
            return int(core.L(sid, word, nth))
        except Exception:
            return int(default) if default is not None else max(2, N(sid) // 2)

    F2 = lambda a, b: round(-math.degrees(math.atan2(float(b[0]) - float(a[0]), float(b[2]) - float(a[2]))), 1)

    cast = build_cast({
        "hero": "itt_hero",
        "friend": "itt_girl",
        "mom": "itt_mom",
        "boy": "kid_stranger",
        "older1": "kid_blue",
        "older2": "kid_friend",
        "older3": "kid_bully",
        "older4": ("explainer_paul", {"h": 1.35, "scale": 0.75}),
        "towelkid": ("explainer_maya", {"h": 1.35, "scale": 0.75}),
        "trader": "villager_taiga",
        "baker": "villager_butcher",
        "helper1": "villager_snow",
        "helper2": "villager_savanna",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=SLUG)
    style_hist: list[str] = []

    def add(sid, subject, figs, acts, *, raw=None, props=None, style=None, view=None, set_name=None, compose=None):
        set_name = set_name or SS[sid]
        n = N(sid)
        idx = int(sid) - 1
        st = style or STYLES[idx % len(STYLES)]
        if len(style_hist) >= 2 and style_hist[-1] == style_hist[-2] == st:
            for _cand in STYLES:
                if _cand not in style_hist[-2:]:
                    st = _cand
                    break
        style_hist.append(st)
        names = []
        if isinstance(subject, str) and subject.startswith(("two:", "group:")):
            names = [x.strip() for x in subject.split(":", 1)[1].split(",") if x.strip() in figs]
        elif isinstance(subject, str) and subject in figs:
            names = [subject]
        if not names:
            names = list(figs.keys())
        pts = [_fig_pt(figs[x]) for x in names if x in figs] or [[0.0, 0.0, 4.5]]
        dx = [-1.1, 1.4, -0.6, 1.8, 0.4, -1.7, 0.9, 2.0][idx % 8]
        dz0 = max(3.4, DISTS.get(st, 6.2))
        fov = [50, 52, 48, 54, 46, 53, 51, 49][idx % 8]
        hint_look = None
        if view:
            hint_look = list(view.get("look", [0, 0, 0]))
            dx = float(view.get("dx", dx))
            dz0 = float(view.get("dz", dz0))
            fov = float(view.get("fov", fov))
        # Portrait framing: fit ALL staged figures (plus any explicit prop hint point) inside
        # the 9:16 frustum with margin, aiming from the open +Z lane. Keeps heads uncut and
        # every actor on screen; never puts the camera inside a wall or under the tunnel roof.
        targets = []
        for _fid, _fv in figs.items():
            _ps = []
            if isinstance(_fv.get("at"), list):
                _ps.append(_fv["at"])
            if isinstance(_fv.get("walk"), dict):
                _ps.extend([p for p in (_fv["walk"].get("via") or []) if isinstance(p, list)])
            if isinstance(_fv.get("keys"), list):
                _ps.extend([k["at"] for k in _fv["keys"] if isinstance(k, dict) and isinstance(k.get("at"), list)])
            for _p in _ps:
                for _ox in (-0.42, 0.42):
                    targets.append([float(_p[0]) + _ox, float(_p[1]) + 0.05, float(_p[2])])
                    targets.append([float(_p[0]) + _ox, float(_p[1]) + 1.78, float(_p[2])])
        if hint_look is not None:
            targets.append([float(hint_look[0]), float(hint_look[1]), float(hint_look[2])])
        if not targets:
            targets = [[0.0, 0.05, 4.5], [0.0, 1.78, 4.5]]
        xs = [p[0] for p in targets]; ys = [p[1] for p in targets]; zs = [p[2] for p in targets]
        look = [round((min(xs) + max(xs)) / 2, 2),
                round((min(ys) + max(ys)) / 2, 2),
                round((min(zs) + max(zs)) / 2, 2)]
        dx = max(-1.4, min(1.4, dx))
        ang = math.atan2(dx, max(3.5, dz0))
        cy = max(1.75, min(3.35, look[1] + 1.0))
        tan_v = math.tan(math.radians(fov) / 2.0)
        aspect = 9.0 / 16.0

        def _fits(cam_pos, look_pt):
            fx = look_pt[0] - cam_pos[0]; fy = look_pt[1] - cam_pos[1]; fz = look_pt[2] - cam_pos[2]
            fl = math.sqrt(fx * fx + fy * fy + fz * fz) or 1.0
            fx, fy, fz = fx / fl, fy / fl, fz / fl
            rx = fz; ry = 0.0; rz = -fx
            rl = math.sqrt(rx * rx + rz * rz) or 1.0
            rx, rz = rx / rl, rz / rl
            ux = ry * fz - rz * fy; uy = rz * fx - rx * fz; uz = rx * fy - ry * fx
            for _p in targets:
                vx, vy, vz = _p[0] - cam_pos[0], _p[1] - cam_pos[1], _p[2] - cam_pos[2]
                zc = vx * fx + vy * fy + vz * fz
                if zc <= 0.4:
                    return False
                nx = (vx * rx + vy * ry + vz * rz) / (zc * tan_v * aspect)
                ny = (vx * ux + vy * uy + vz * uz) / (zc * tan_v)
                if abs(nx) > 0.86 or abs(ny) > 0.86:
                    return False
            return True

        dist = max(4.2, dz0)
        while dist < 48.0:
            cam_pos = [look[0] + math.sin(ang) * dist, cy, look[2] + math.cos(ang) * dist]
            if cam_pos[2] >= 8.35 and _fits(cam_pos, look):
                break
            dist += 0.25
        p0 = [round(look[0] + math.sin(ang) * dist, 2), round(cy, 2), round(max(8.35, look[2] + math.cos(ang) * dist), 2)]
        l0 = [round(look[0], 2), round(look[1], 2), round(look[2], 2)]
        p1 = [round(p0[0] + 0.18, 2), round(max(1.75, p0[1] - 0.04), 2), round(p0[2] + 0.35, 2)]
        l1 = [round(l0[0] + 0.03, 2), round(l0[1], 2), round(l0[2], 2)]
        rw = dict(raw or {})
        if "cam" not in rw:
            rw["cam"] = [
                {"f": 0, "pos": p0, "look": l0, "fov": fov, "ease": "inOut"},
                {"f": n, "pos": p1, "look": l1, "fov": max(40, fov - 2), "ease": "inOut"},
            ]
        tags = list(rw.get("tags") or [])
        if "_scene" not in tags:
            tags.append("_scene")
        rw["tags"] = tags
        sb.add_shot(
            sid, set_name=set_name, cut=True, subject=subject, shot=st,
            azimuth=round(math.degrees(ang), 1),
            elevation=round(math.degrees(math.atan2(cy - look[1], max(1.0, dist))), 1),
            fov=fov, figs=figs, acts=acts, props=props or [], raw=rw, compose=compose,
        )

    # ================================================================== 01-15 rule + blue disc
    # 01 the rule: the square bell rings when a sorry is real
    add("01", "hero",
        {"hero": {"at": [-1.6, 0.0, 5.4], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 14, "len": 30},
                  {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"bells": [bell_raw(rings=[])],
             "bursts": [{"f": 18, "at": [-1.5, 9.6, -6.5], "colors": ["#ffe37a", "#fff2b3"], "n": 12, "speed": 1.4}],
             "blockProps": [water_prop([4.0, 1.04, 4.0], size=(2.5, 0.06, 2.5), color="#4b8fc2", tags=("water", "fountain"))]},
        style="wide", view={"look": [-1.5, 6.8, -6.2], "dx": 0.4, "dz": 7.2, "fov": 52})

    # 02 it swings by itself above the stone tower
    add("02", "hero",
        {"hero": {"at": [-2.0, 0.0, 3.8], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 4, "len": 40},
                  {"kind": "expr", "f": 6, "expr": "excited"}]},
        raw={"bells": [bell_raw(rings=[])],
             "bursts": [{"f": 10, "at": [-1.5, 9.4, -6.4], "colors": ["#ffe37a", "#9fd4ef"], "n": 10, "speed": 1.1}]},
        style="low_angle", view={"look": [-1.5, 8.2, -6.7], "dx": -0.3, "dz": 7.4, "fov": 50})

    # 03 a boy broke a window and said sorry
    add("03", "boy",
        {"boy": {"at": [11.4, 0.0, 2.6], "facing": -10}},
        {"boy": [{"kind": "talk", "f": max(0, W("03", "said") - 2), "len": 22},
                 {"kind": "expr", "f": W("03", "sorry"), "expr": "sad"},
                 {"kind": "headDrop", "f": max(4, W("03", "sorry")), "len": 24},
                 {"kind": "present", "f": W("03", "broke"), "len": 24, "target": [12.4, 1.8, 0.6]}]},
        raw={"bursts": [{"f": W("03", "broke"), "at": [12.4, 1.8, 0.6], "colors": ["#bfe6f8", "#f2fbff", "#8bc6e4"], "n": 16, "speed": 2.0}],
             "blockProps": [window_prop([12.4, 1.75, 0.42], broken=True),
                            shards_prop([12.2, 0.06, 1.35])]},
        style="medium", view={"look": [12.3, 1.5, 1.4], "dx": 0.6, "dz": 5.0, "fov": 48})

    # 04 the bell stayed silent above his head
    add("04", "boy",
        {"boy": {"at": [-1.6, 0.0, 3.5], "facing": 0}},
        {"boy": [{"kind": "lookUp", "f": 2, "len": 44}, {"kind": "expr", "f": 10, "expr": "worried"},
                 {"kind": "headDrop", "f": max(12, N("04") // 2), "len": 22}]},
        raw={"bells": [bell_raw(rings=[])]},
        style="medium", view={"look": [-1.5, 6.6, -5.6], "dx": -0.4, "dz": 6.4, "fov": 50})

    # 05 he paid for the glass and said it again
    add("05", "two:boy,baker",
        {"boy": {"at": [11.1, 0.0, 2.7], "facing": 4},
         "baker": {"at": [12.5, 0.0, 2.2], "facing": -18}},
        {"boy": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": W("05", "paid"), "len": 26, "target": [12.2, 1.1, 2.4]},
                 {"kind": "expr", "f": W("05", "said"), "expr": "sad"}],
         "baker": [{"kind": "reach", "f": W("05", "paid"), "len": 22, "target": [11.7, 1.1, 2.6]},
                   {"kind": "nod", "f": W("05", "paid") + 14, "len": 18}]},
        raw={"bursts": [{"f": W("05", "paid"), "at": [11.9, 1.15, 2.4], "colors": ["#f2cf4a", "#fff0a0"], "n": 10, "speed": 1.4}],
             "blockProps": [window_prop([12.4, 1.75, 0.42], broken=False),
                            coins_prop([11.7, 1.1, 2.5], path=[
                                _key(0, [11.6, 1.15, 2.45]),
                                _key(W("05", "paid"), [12.2, 1.15, 2.25], ease="inOut")])]},
        style="two_shot", view={"look": [11.9, 1.5, 1.8], "dx": 0.4, "dz": 5.2, "fov": 48})

    # 06 the bell rang once and shook the square
    add("06", "group:hero,boy",
        {"hero": {"at": [-1.8, 0.0, 4.9], "facing": 0},
         "boy": {"at": [0.8, 0.0, 4.7], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 0, "len": 9999},
                  {"kind": "expr", "f": W("06", "rang"), "expr": "shock"}],
         "boy": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "expr", "f": W("06", "rang"), "expr": "shock"}]},
        raw={"bells": [bell_raw(rings=[W("06", "rang")], wave="both", radius=8)],
             "bursts": [{"f": W("06", "rang"), "at": [-1.5, 9.6, -6.4], "colors": ["#ffe37a", "#fff2b3", "#ffd76a"], "n": 18, "speed": 2.0},
                        {"f": W("06", "rang") + 6, "at": [0.0, 0.2, 4.8], "colors": ["#ffe37a", "#fff2b3"], "n": 12, "speed": 1.6}]},
        style="wide", view={"look": [-1.5, 6.8, -5.8], "dx": 0.5, "dz": 7.6, "fov": 54})

    # 07 everyone looked up and knew it was true
    add("07", "group:hero,friend,baker",
        {"hero": {"at": [-1.8, 0.0, 5.0], "facing": 0},
         "friend": {"at": [0.4, 0.0, 5.4], "facing": 0},
         "baker": {"at": [1.3, 0.0, 5.8], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 0, "len": 9999},
                  {"kind": "nod", "f": W("07", "knew"), "len": 22}, {"kind": "expr", "f": 6, "expr": "happy"}],
         "friend": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"}],
         "baker": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "nod", "f": W("07", "knew"), "len": 20}]},
        raw={"bells": [bell_raw(rings=[])],
             "bursts": [{"f": 8, "at": [-1.5, 9.5, -6.4], "colors": ["#ffe37a", "#fff2b3", "#9fd4ef"], "n": 14, "speed": 1.3}]},
        style="wide", view={"look": [-1.5, 6.4, -5.2], "dx": 0.6, "dz": 7.8, "fov": 54})

    # 08 I used to think I could trick that bell
    add("08", "hero",
        {"hero": {"at": [-2.0, 0.0, 5.0], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "idea", "f": W("08", "trick"), "len": 22},
                  {"kind": "expr", "f": W("08", "trick"), "expr": "excited"}]},
        raw={"bells": [bell_raw(rings=[])],
             "bursts": [{"f": W("08", "trick"), "at": [-1.5, 2.4, 4.6], "colors": ["#ffe37a", "#fff2b3"], "n": 10, "speed": 1.2}]},
        style="three_quarter", view={"look": [-1.6, 4.4, 0.2], "dx": 0.8, "dz": 5.4, "fov": 48})

    # 09 my best friend carried her mother's blue disc everywhere
    add("09", "two:friend,mom",
        {"friend": {"walk": {"via": [[0.4, 0.0, 7.25], [3.1, 0.0, 7.5]], "speed": 0.065},
                    "facing": -70},
         "mom": {"at": [4.5, 0.0, 7.3], "facing": -22}},
        {"friend": [{"kind": "present", "f": 0, "len": 9999, "target": [4.55, 1.15, 7.4]},
                    {"kind": "expr", "f": 6, "expr": "happy"}],
         "mom": [{"kind": "nod", "f": 16, "len": 22}, {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"bursts": [{"f": 14, "at": [2.4, 1.4, 7.35], "colors": ["#4a9bea", "#bfe6f8"], "n": 10, "speed": 1.2}],
             "blockProps": [disc_prop([1.05, 1.15, 7.35], path=[
                 _key(0, [1.05, 1.15, 7.35]),
                 _key(max(8, N("09") - 6), [3.65, 1.15, 7.55], ease="inOut")])]},
        style="wide", view={"look": [2.4, 1.2, 7.1], "dx": 0.7, "dz": 6.2, "fov": 52})

    # 10 her mother played it each evening
    add("10", "two:mom,friend",
        {"mom": {"at": [2.8, 0.0, 7.3], "facing": 0},
         "friend": {"at": [1.5, 0.0, 7.6], "facing": 6}},
        {"mom": [{"kind": "present", "f": 0, "len": 9999, "target": [3.1, 1.25, 7.1]},
                 {"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "talk", "f": 8, "len": 26}],
         "friend": [{"kind": "bounce", "f": 10, "len": 30}, {"kind": "expr", "f": 6, "expr": "happy"}]},
        raw={"bursts": [{"f": 10, "at": [3.2, 1.7, 7.0], "colors": ["#4a9bea", "#ffe37a", "#fff2b3"], "n": 14, "speed": 1.4},
                        {"f": 26, "at": [3.0, 2.0, 7.0], "colors": ["#ffe37a", "#fff2b3"], "n": 10, "speed": 1.2}],
             "blockProps": [disc_prop([3.1, 1.2, 7.1], path=[
                 _key(0, [3.1, 1.2, 7.1], rot=[0, 0, 0]),
                 _key(N("10") - 4, [3.1, 1.32, 7.1], rot=[0, 360, 0], ease="linear")]),
                 bp_at([3.6, 0.45, 7.0], [_box([0.9, 0.7, 0.6], color="#6b4426", off=[0, 0.35, 0]),
                                          _box([0.5, 0.3, 0.1], color="#d9a441", off=[0, 0.4, 0.32])],
                       tags=["radio", "music", "speaker"])]},
        style="two_shot", view={"look": [2.4, 1.3, 7.2], "dx": 0.5, "dz": 5.2, "fov": 48})

    # 11 older kids dared me to swipe the shiny disc
    add("11", "group:older1,older2,hero",
        {"hero": {"at": [0.0, 0.0, 7.4], "facing": 0},
         "older1": {"at": [-1.0, 0.0, 7.2], "facing": -92},
         "older2": {"at": [1.0, 0.0, 7.5], "facing": -80},
         "older3": {"at": [-2.2, 0.0, 7.5], "facing": 0},
         "friend": {"at": [2.3, 0.0, 7.2], "facing": -20}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 14, "expr": "worried"}],
         "older1": [{"kind": "point", "f": max(4, W("11", "disc") - 8), "len": 28, "target": [2.8, 1.15, 7.1]},
                    {"kind": "expr", "f": 8, "expr": "excited"}],
         "older2": [{"kind": "present", "f": 12, "len": 34, "target": [2.8, 1.15, 7.1]},
                    {"kind": "expr", "f": 6, "expr": "happy"}],
         "older3": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "nod", "f": 18, "len": 20}],
         "friend": [{"kind": "present", "f": 0, "len": 9999, "target": [2.85, 1.15, 7.05]}]},
        raw={"bursts": [{"f": max(6, W("11", "disc") - 4), "at": [2.8, 1.4, 7.05], "colors": ["#4a9bea", "#bfe6f8"], "n": 10, "speed": 1.2}],
             "blockProps": [disc_prop([2.8, 1.15, 7.1])]},
        style="wide", view={"look": [0.9, 1.2, 7.2], "dx": 0.6, "dz": 6.0, "fov": 52})

    # 12 they promised me a seat
    add("12", "group:older1,older2,hero",
        {"hero": {"at": [0.0, 0.0, 7.8], "facing": 0},
         "older1": {"at": [-1.0, 0.0, 7.2], "facing": -92},
         "older2": {"at": [1.0, 0.0, 7.3], "facing": -65},
         "older3": {"at": [0.2, 0.0, 7.4], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 12, "expr": "excited"}],
         "older1": [{"kind": "point", "f": W("12", "seat"), "len": 24, "target": [2.1, 0.7, 7.1]},
                    {"kind": "expr", "f": 4, "expr": "happy"}],
         "older2": [{"kind": "present", "f": 6, "len": 28, "target": [2.1, 0.7, 7.1]},
                    {"kind": "expr", "f": 6, "expr": "happy"}],
         "older3": [{"kind": "nod", "f": 10, "len": 22}, {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"blockProps": [bp_at([2.1, 0.0, 7.1], [
            _box([1.35, 0.14, 0.52], color="#8a5f35", off=[0, 0.46, 0]),
            _box([1.35, 0.14, 0.12], color="#a87842", off=[0, 0.82, -0.22]),
            _box([0.14, 0.46, 0.14], color="#6f4a26", off=[-0.54, 0.23, 0.18]),
            _box([0.14, 0.46, 0.14], color="#6f4a26", off=[0.54, 0.23, 0.18]),
            _box([0.14, 0.86, 0.14], color="#6f4a26", off=[-0.54, 0.43, -0.22]),
            _box([0.14, 0.86, 0.14], color="#6f4a26", off=[0.54, 0.43, -0.22])],
            tags=["seat", "bench", "wood"])]},
        style="two_shot", view={"look": [0.6, 1.2, 7.4], "dx": 0.6, "dz": 5.6, "fov": 50})

    # 13 I slipped it from her basket while she bought bread
    add("13", "two:hero,friend",
        {"friend": {"at": [12.1, 0.0, 2.5], "facing": -10},
         "hero": {"at": [10.8, 0.0, 2.8], "facing": -118}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "reach", "f": W("13", "slipped"), "len": 22, "target": [11.85, 0.8, 2.25]},
                  {"kind": "present", "f": max(6, W("13", "slipped") + 8), "len": 30, "target": [10.7, 1.2, 2.55]},
                  {"kind": "expr", "f": 10, "expr": "happy"}],
         "friend": [{"kind": "present", "f": 0, "len": 9999, "target": [12.7, 0.95, 1.45]},
                    {"kind": "nod", "f": W("13", "bought"), "len": 18}]},
        raw={"bursts": [{"f": W("13", "slipped"), "at": [11.85, 0.9, 2.2], "colors": ["#4a9bea", "#bfe6f8"], "n": 10, "speed": 1.2}],
             "blockProps": [crate_prop([12.7, 0.0, 1.25]),
                            bread_prop([12.7, 0.90, 1.25], count=2),
                            basket_prop([11.6, 0.04, 2.25], tags=("basket", "empty")),
                            disc_prop([11.8, 0.72, 2.2], path=[
                                _key(0, [11.8, 0.72, 2.2]),
                                _key(W("13", "slipped"), [11.82, 0.92, 2.18], ease="inOut"),
                                _key(max(8, W("13", "slipped") + 8), [10.75, 1.18, 2.55], ease="cubicOut")])]},
        style="medium", view={"look": [11.6, 1.4, 2.0], "dx": 0.5, "dz": 5.2, "fov": 48})

    # 14 I laughed and sent it spinning to the older kids
    add("14", "group:hero,older1,older2",
        {"hero": {"at": [-0.8, 0.0, 7.2], "facing": 0},
         "older1": {"at": [1.4, 0.0, 7.2], "facing": -12},
         "older2": {"at": [2.2, 0.0, 7.5], "facing": 104},
         "older3": {"at": [0.4, 0.0, 7.9], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "bounce", "f": W("14", "laughed"), "len": 18},
                  {"kind": "expr", "f": W("14", "laughed"), "expr": "excited"},
                  {"kind": "throw", "f": W("14", "sent"), "len": 18, "target": [1.8, 2.2, 7.4]}],
         "older1": [{"kind": "present", "f": W("14", "sent") + 4, "len": 26, "target": [1.8, 2.2, 7.4]},
                    {"kind": "expr", "f": 10, "expr": "excited"}],
         "older2": [{"kind": "reach", "f": W("14", "sent") + 6, "len": 22, "target": [1.8, 2.2, 7.4]},
                    {"kind": "expr", "f": 8, "expr": "happy"}],
         "older3": [{"kind": "bounce", "f": W("14", "sent") + 4, "len": 20}, {"kind": "expr", "f": 10, "expr": "excited"}]},
        raw={"bursts": [{"f": W("14", "sent"), "at": [0.0, 1.5, 7.2], "colors": ["#4a9bea", "#bfe6f8", "#ffe37a"], "n": 12, "speed": 1.8},
                        {"f": W("14", "sent") + 8, "at": [1.6, 2.4, 7.4], "colors": ["#4a9bea", "#bfe6f8"], "n": 10, "speed": 1.4}],
             "blockProps": [disc_prop([1.8, 2.2, 7.4], path=[
                 _key(0, [-0.4, 1.25, 7.2], rot=[0, 0, 0]),
                 _key(W("14", "sent"), [0.6, 2.35, 7.35], rot=[0, 360, 0], ease="cubicOut"),
                 _key(max(10, N("14") - 2), [1.6, 1.25, 7.5], rot=[0, 720, 0], ease="inOut")])]},
        style="two_shot", view={"look": [0.8, 1.8, 7.3], "dx": 0.6, "dz": 5.8, "fov": 50})

    # 15 they reached too late
    add("15", "group:older1,older2,older3",
        {"older1": {"at": [-0.6, 0.0, 7.2], "facing": -93},
         "older2": {"at": [0.6, 0.0, 7.3], "facing": -90},
         "older3": {"at": [1.6, 0.0, 7.5], "facing": -42},
         "hero": {"at": [-1.8, 0.0, 7.6], "facing": 6}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "happy"}],
         "older1": [{"kind": "reach", "f": 2, "len": 24, "target": [1.6, 2.2, 7.4]}, {"kind": "expr", "f": 8, "expr": "shock"}],
         "older2": [{"kind": "reach", "f": 4, "len": 22, "target": [1.8, 2.3, 7.5]}, {"kind": "expr", "f": 8, "expr": "worried"}],
         "older3": [{"kind": "reach", "f": 0, "len": 24, "target": [1.9, 2.2, 7.75]}, {"kind": "expr", "f": 10, "expr": "shock"}]},
        raw={"bursts": [{"f": 6, "at": [2.2, 2.4, 7.6], "colors": ["#bfe6f8", "#9fd4ef"], "n": 12, "speed": 2.0}],
             "blockProps": [disc_prop([2.4, 2.5, 7.7], path=[
                 _key(0, [1.6, 2.2, 7.4], rot=[0, 0, 0]),
                 _key(N("15") - 2, [3.0, 2.7, 7.8], rot=[0, 420, 0], ease="linear")])]},
        style="two_shot", view={"look": [1.4, 1.8, 7.4], "dx": 0.4, "dz": 5.6, "fov": 50})

    # 16 it bounced off a crate toward the storm drain
    add("16", "group:older1,older2,hero",
        {"hero": {"at": [-3.6, 0.0, 6.6], "facing": 84},
         "older1": {"at": [-2.7, 0.0, 6.0], "facing": 80},
         "older2": {"at": [-1.8, 0.0, 6.4], "facing": 72}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "excited"},
                  {"kind": "point", "f": max(4, W("16", "crate") - 4), "len": 26, "target": [-5.8, 0.8, 6.6]}],
         "older1": [{"kind": "reach", "f": 8, "len": 22, "target": [-5.8, 0.8, 6.6]},
                    {"kind": "expr", "f": 6, "expr": "shock"}],
         "older2": [{"kind": "reach", "f": 10, "len": 22, "target": [-5.8, 0.8, 6.6]},
                    {"kind": "expr", "f": 8, "expr": "shock"}]},
        raw={"bursts": [{"f": W("16", "bounced"), "at": [-5.8, 0.95, 6.6], "colors": ["#4a9bea", "#bfe6f8"], "n": 12, "speed": 1.8}],
             "blockProps": [crate_prop([-5.8, 0.0, 6.6]),
                            grate_prop([-8.0, 0.06, 6.2], vertical=False, bent=False),
                            disc_prop([-8.0, 0.16, 6.2], path=[
                                _key(0, [-3.3, 1.7, 6.4], rot=[0, 0, 0]),
                                _key(W("16", "bounced"), [-5.55, 1.08, 6.6], rot=[0, 280, 0], ease="cubicOut"),
                                _key(max(8, N("16") - 2), [-7.3, 0.5, 6.25], rot=[0, 640, 0], ease="inOut")])]},
        style="two_shot", view={"look": [-5.4, 1.2, 6.5], "dx": 0.5, "dz": 6.0, "fov": 50})

    # 17 it slipped through a bent bar into the dark water
    add("17", "group:older1,older2,hero",
        {"hero": {"at": [-4.5, 0.0, 6.2], "facing": 82},
         "older1": {"at": [-3.5, 0.0, 6.6], "facing": 78},
         "older2": {"at": [-2.6, 0.0, 6.2], "facing": 70}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 0, "len": 20},
                  {"kind": "expr", "f": W("17", "dark"), "expr": "shock"}],
         "older1": [{"kind": "lookUp", "f": 4, "len": 20}, {"kind": "expr", "f": 10, "expr": "shock"}],
         "older2": [{"kind": "lookUp", "f": 6, "len": 18}, {"kind": "expr", "f": 12, "expr": "worried"}]},
        raw={"bursts": [{"f": W("17", "dark"), "at": [-8.0, 0.15, 6.2], "colors": ["#356a94", "#6fb4de", "#bfe6f8"], "n": 16, "speed": 1.8},
                        {"f": W("17", "slipped"), "at": [-7.7, 0.45, 6.2], "colors": ["#bfe6f8", "#4a9bea"], "n": 8, "speed": 1.2}],
             "blockProps": [grate_prop([-8.0, 0.06, 6.2], vertical=False, bent=True),
                            water_prop([-8.0, -0.20, 6.2], size=(1.8, 0.05, 1.3), color="#223f5c", tags=("water", "dark")),
                            disc_prop([-8.0, 0.10, 6.2], path=[
                                _key(0, [-6.9, 0.55, 6.2], rot=[0, 0, 0]),
                                _key(W("17", "slipped"), [-7.8, 0.58, 6.2], rot=[0, 180, 0], ease="inOut"),
                                _key(W("17", "dark"), [-8.0, -0.10, 6.2], rot=[0, 300, 0], ease="cubicOut")])]},
        style="two_shot", view={"look": [-7.0, 1.0, 6.2], "dx": 0.5, "dz": 5.6, "fov": 48})

    # 18 the older kids stared at the grate and backed away
    add("18", "group:older1,older2,older3,older4",
        {"older1": {"at": [-6.2, 0.0, 7.4], "facing": 76},
         "older2": {"at": [-5.3, 0.0, 7.7], "facing": 72},
         "older3": {"at": [-4.4, 0.0, 7.5], "facing": 68},
         "older4": {"at": [-3.4, 0.0, 7.8], "facing": 64}},
        {"older1": [{"kind": "backWalk", "f": 0, "len": 30}, {"kind": "expr", "f": 6, "expr": "worried"}],
         "older2": [{"kind": "backWalk", "f": 6, "len": 26}, {"kind": "expr", "f": 8, "expr": "worried"}],
         "older3": [{"kind": "headShake", "f": 8, "len": 22}, {"kind": "expr", "f": 6, "expr": "worried"}],
         "older4": [{"kind": "backWalk", "f": 10, "len": 24}, {"kind": "expr", "f": 10, "expr": "worried"}]},
        raw={"blockProps": [grate_prop([-8.0, 0.06, 6.2], vertical=False, bent=True)]},
        style="wide", view={"look": [-6.2, 1.2, 6.1], "dx": 0.5, "dz": 6.2, "fov": 52})

    # 19 my friend ran over to her empty basket
    add("19", "friend",
        {"friend": {"walk": {"via": [[9.8, 0.0, 3.4], [11.4, 0.0, 3.0]], "speed": 0.10}, "facing": -72}},
        {"friend": [{"kind": "present", "f": W("19", "basket"), "len": 9999, "target": [12.0, 0.7, 2.4]},
                    {"kind": "expr", "f": 6, "expr": "worried"}, {"kind": "talk", "f": 12, "len": 26}]},
        raw={"blockProps": [crate_prop([12.7, 0.0, 1.3]),
                            bread_prop([12.7, 0.90, 1.3], count=2),
                            basket_prop([12.0, 0.04, 2.35], full=False, tags=("basket", "empty"))]},
        style="medium", view={"look": [11.4, 1.2, 2.6], "dx": 0.4, "dz": 5.0, "fov": 48})

    # 20 where is my mother's song? she asked
    add("20", "two:friend,hero",
        {"friend": {"at": [11.3, 0.0, 2.9], "facing": 20},
         "hero": {"at": [9.9, 0.0, 3.5], "facing": -22}},
        {"friend": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "worried"},
                    {"kind": "present", "f": W("20", "song"), "len": 22, "target": [12.0, 0.7, 2.4]}],
         "hero": [{"kind": "headShake", "f": 8, "len": 18}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"blockProps": [basket_prop([12.0, 0.04, 2.35], full=False, tags=("basket", "empty")),
                            crate_prop([12.7, 0.0, 1.3])]},
        style="two_shot", view={"look": [10.9, 1.3, 2.8], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 21 the wind blew it away, I lied
    add("21", "two:hero,friend",
        {"hero": {"at": [10.0, 0.0, 3.3], "facing": 24},
         "friend": {"at": [11.5, 0.0, 2.9], "facing": -20}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": W("21", "wind"), "len": 26, "target": [9.0, 1.5, 3.6]},
                  {"kind": "expr", "f": 8, "expr": "worried"}],
         "friend": [{"kind": "headShake", "f": W("21", "away"), "len": 18}, {"kind": "expr", "f": 10, "expr": "sad"}]},
        raw={"bursts": [{"f": W("21", "wind"), "at": [9.4, 1.6, 3.5], "colors": ["#d7e7f2", "#bfe6f8", "#f2fbff"], "n": 14, "speed": 2.2},
                        {"f": W("21", "wind") + 8, "at": [10.4, 1.9, 3.2], "colors": ["#d7e7f2", "#f2fbff"], "n": 10, "speed": 1.8}],
             "blockProps": [basket_prop([12.0, 0.04, 2.35], full=False, tags=("basket", "empty"))]},
        style="two_shot", view={"look": [10.8, 1.4, 2.9], "dx": 0.5, "dz": 4.8, "fov": 46})

    # 22 I'm sorry, I added, and waited for the bell
    add("22", "two:hero,friend",
        {"hero": {"at": [-1.6, 0.0, 5.0], "facing": 10},
         "friend": {"at": [-0.2, 0.0, 5.3], "facing": -14}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": W("22", "waited"), "len": 30},
                  {"kind": "expr", "f": 8, "expr": "sad"}],
         "friend": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "expr", "f": 10, "expr": "sad"}]},
        raw={"bells": [bell_raw(rings=[])]},
        style="medium", view={"look": [-1.0, 4.9, 1.4], "dx": 0.4, "dz": 5.6, "fov": 48})

    # 23 the bell hung silent
    add("23", "hero",
        {"hero": {"at": [-2.0, 0.0, 4.6], "facing": 6}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 0, "len": 9999},
                  {"kind": "expr", "f": 10, "expr": "worried"}, {"kind": "headDrop", "f": max(14, N("23") // 2), "len": 22}]},
        raw={"bells": [bell_raw(rings=[])]},
        style="low_angle", view={"look": [-1.8, 7.4, -5.6], "dx": -0.2, "dz": 6.8, "fov": 50})

    # 24 my friend looked at the grate, then at me
    add("24", "two:friend,hero",
        {"friend": {"at": [-4.7, 0.0, 6.9], "facing": -34},
         "hero": {"at": [-3.0, 0.0, 7.1], "facing": 14}},
        {"friend": [{"kind": "present", "f": 0, "len": 22, "target": [-7.8, 0.3, 6.2]},
                    {"kind": "headShake", "f": max(8, W("24", "me") - 4), "len": 20},
                    {"kind": "expr", "f": 10, "expr": "sad"}],
         "hero": [{"kind": "headDrop", "f": W("24", "me"), "len": 22}, {"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"blockProps": [grate_prop([-8.0, 0.06, 6.2], vertical=False, bent=True),
                            water_prop([-8.0, -0.20, 6.2], size=(1.8, 0.05, 1.3), color="#223f5c", tags=("water", "dark"))]},
        style="two_shot", view={"look": [-5.2, 1.2, 6.4], "dx": 0.4, "dz": 5.4, "fov": 48})

    # 25 she lifted her basket and walked away silently
    add("25", "group:friend,hero",
        {"friend": {"walk": {"via": [[-4.4, 0.0, 6.8], [-1.2, 0.0, 7.2]], "speed": 0.075}, "facing": -84},
         "hero": {"at": [-4.4, 0.0, 7.9], "facing": 34}},
        {"friend": [{"kind": "present", "f": 0, "len": 9999, "target": [-3.2, 0.85, 7.0]},
                    {"kind": "expr", "f": 6, "expr": "sad"}],
         "hero": [{"kind": "headDrop", "f": max(10, W("25", "away")), "len": 24},
                  {"kind": "expr", "f": 10, "expr": "sad"}]},
        raw={"blockProps": [basket_prop([-4.5, 0.06, 6.6], path=[
            _key(0, [-4.5, 0.06, 6.6], ease="inOut"),
            _key(max(6, W("25", "lifted")), [-4.05, 0.86, 6.85], ease="cubicOut"),
            _key(max(10, N("25") - 2), [-0.85, 0.88, 7.25], ease="linear")])]},
        style="two_shot", view={"look": [-2.8, 1.2, 7.0], "dx": 0.4, "dz": 6.0, "fov": 50})

    # ================================================================== 26-35 fake sorries
    # 26 I shouted sorry at the tower until my throat hurt
    add("26", "hero",
        {"hero": {"at": [-1.8, 0.0, 4.6], "facing": 6}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsUp", "f": W("26", "sorry"), "len": 22},
                  {"kind": "hurt", "f": W("26", "hurt"), "len": 24}, {"kind": "expr", "f": W("26", "hurt"), "expr": "sad"},
                  {"kind": "lookUp", "f": 0, "len": 9999}]},
        raw={"bells": [bell_raw(rings=[])]},
        style="medium", view={"look": [-1.8, 5.4, 0.4], "dx": 0.4, "dz": 5.6, "fov": 48})

    # 27 the bell stayed silent
    add("27", "hero",
        {"hero": {"at": [-2.0, 0.0, 4.4], "facing": 0}},
        {"hero": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "expr", "f": 10, "expr": "worried"},
                  {"kind": "headDrop", "f": max(16, N("27") // 2), "len": 22}]},
        raw={"bells": [bell_raw(rings=[])]},
        style="low_angle", view={"look": [-1.9, 7.2, -5.4], "dx": -0.2, "dz": 6.8, "fov": 50})

    # 28 I ran to the trader and bought a blue replacement disc
    add("28", "group:hero,trader",
        {"hero": {"walk": {"via": [[14.4, 0.0, 9.5], [11.5, 0.0, 10.2]], "speed": 0.11}, "facing": 77},
         "trader": {"at": [10.5, 0.0, 9.2], "facing": 26}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": W("28", "bought"), "len": 9999, "target": [11.6, 1.2, 9.9]},
                  {"kind": "expr", "f": 10, "expr": "excited"}],
         "trader": [{"kind": "present", "f": 0, "len": 9999, "target": [11.6, 1.2, 9.9]},
                    {"kind": "nod", "f": W("28", "bought"), "len": 20}]},
        raw={"bursts": [{"f": W("28", "bought"), "at": [11.1, 1.35, 9.7], "colors": ["#4a9bea", "#bfe6f8", "#f2cf4a"], "n": 14, "speed": 1.6}],
             "blockProps": [coins_prop([10.7, 1.12, 9.3], path=[
                                _key(0, [11.8, 1.18, 10.0]),
                                _key(W("28", "bought"), [10.7, 1.12, 9.3], ease="inOut")]),
                            disc_prop([11.7, 1.2, 9.95], path=[
                                _key(0, [10.8, 1.28, 9.35]),
                                _key(W("28", "bought"), [11.2, 1.3, 9.7], ease="inOut"),
                                _key(max(8, W("28", "bought") + 12), [11.7, 1.2, 9.95], ease="cubicOut")],
                                tags=("disc", "blue", "replacement", "song"))]},
        style="two_shot", view={"look": [12.1, 1.2, 9.8], "dx": 0.4, "dz": 5.8, "fov": 50})

    # 29 I held it out at her cottage door
    add("29", "two:hero,friend",
        {"hero": {"at": [-0.7, 0.0, 2.6], "facing": 14},
         "friend": {"at": [0.5, 0.0, 2.0], "facing": -12}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [-0.25, 1.2, 2.6]},
                  {"kind": "expr", "f": 8, "expr": "worried"}],
         "friend": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "sad"}]},
        raw={"blockProps": [door_prop([0.0, 0.0, 0.32]),
                            window_prop([1.5, 1.5, 0.22], broken=False),
                            disc_prop([-0.25, 1.2, 2.6], tags=("disc", "blue", "replacement", "song"))]},
        style="two_shot", view={"look": [0.1, 1.4, 1.8], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 30 she turned it over and shook her head
    add("30", "two:hero,friend",
        {"hero": {"at": [-0.7, 0.0, 2.6], "facing": 22},
         "friend": {"at": [0.4, 0.0, 2.1], "facing": -22}},
        {"hero": [{"kind": "present", "f": 0, "len": 16, "target": [-0.2, 1.2, 2.5]},
                  {"kind": "expr", "f": 12, "expr": "worried"}, {"kind": "headDrop", "f": max(16, N("30") // 2), "len": 22}],
         "friend": [{"kind": "present", "f": 4, "len": 9999, "target": [0.15, 1.25, 2.05]},
                    {"kind": "headShake", "f": W("30", "shook"), "len": 24}, {"kind": "expr", "f": 6, "expr": "sad"}]},
        raw={"blockProps": [door_prop([0.0, 0.0, 0.32]),
                            window_prop([1.5, 1.5, 0.22], broken=False),
                            disc_prop([0.15, 1.25, 2.05], path=[
                                _key(0, [-0.22, 1.2, 2.5], rot=[0, 0, 0]),
                                _key(max(6, W("30", "turned")), [0.15, 1.28, 2.05], rot=[0, 180, 0], ease="inOut"),
                                _key(N("30") - 2, [0.15, 1.25, 2.05], rot=[0, 360, 0], ease="inOut")],
                                tags=("disc", "blue", "replacement", "song"))]},
        style="two_shot", view={"look": [0.0, 1.4, 2.1], "dx": 0.4, "dz": 4.4, "fov": 44})

    # 31 that's not her song, she said softly
    add("31", "two:friend,hero",
        {"friend": {"at": [0.4, 0.0, 2.1], "facing": -14},
         "hero": {"at": [-0.7, 0.0, 2.6], "facing": 16}},
        {"friend": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "headShake", "f": W("31", "song"), "len": 22},
                    {"kind": "expr", "f": 8, "expr": "sad"}],
         "hero": [{"kind": "headDrop", "f": W("31", "said"), "len": 22}, {"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"blockProps": [door_prop([0.0, 0.0, 0.32]), window_prop([1.5, 1.5, 0.22], broken=False)]},
        style="closeup", view={"look": [0.0, 1.4, 2.1], "dx": 0.3, "dz": 4.0, "fov": 42})

    # 32 she went inside and shut the door
    add("32", "two:friend,hero",
        {"friend": {"keys": [{"f": 0, "at": [0.55, 0.0, 1.95]},
                             {"f": max(8, W("32", "shut") - 4), "at": [0.55, 0.0, 1.45], "hidden": True}],
                    "facing": 62},
         "hero": {"at": [-0.9, 0.0, 2.9], "facing": 22}},
        {"friend": [{"kind": "headDrop", "f": 0, "len": 20}, {"kind": "expr", "f": 0, "expr": "sad"}],
         "hero": [{"kind": "present", "f": 0, "len": 16, "target": [0.55, 1.1, 1.5]},
                  {"kind": "headDrop", "f": W("32", "shut"), "len": 24}, {"kind": "expr", "f": 8, "expr": "sad"}]},
        raw={"bursts": [{"f": W("32", "shut"), "at": [0.0, 1.1, 0.55], "colors": ["#d9c7a8", "#a98a62"], "n": 8, "speed": 1.0}],
             "blockProps": [door_prop([0.0, 0.0, 0.32], path=[
                                _key(0, [0.0, 0.0, 0.32], hidden=True),
                                _key(W("32", "shut"), [0.0, 0.0, 0.32], hidden=False)]),
                            window_prop([1.5, 1.5, 0.22], broken=False)]},
        compose={"see": [{"id": "friend", "f": [0, max(4, W("32", "shut") - 5)]}, {"id": "hero"}]},
        style="medium", view={"look": [0.0, 1.3, 1.8], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 33 I left flowers on her step
    add("33", "two:hero,friend",
        {"hero": {"at": [0.1, 0.0, 3.1], "facing": 4},
         "friend": {"at": [0.9, 0.0, 1.2], "facing": -10}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": W("33", "flowers"), "len": 9999, "target": [0.45, 0.35, 1.55]},
                  {"kind": "headDrop", "f": max(14, N("33") // 2), "len": 26}, {"kind": "expr", "f": 8, "expr": "sad"}],
         "friend": [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "headShake", "f": max(12, N("33") // 2), "len": 20}]},
        raw={"blockProps": [door_prop([0.0, 0.0, 0.32]),
                            window_prop([1.5, 1.5, 0.22], broken=False),
                            flowers_prop([0.45, 0.02, 1.55])]},
        style="medium", view={"look": [0.45, 1.0, 1.9], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 34 I swept her porch and filled her bucket
    add("34", "hero",
        {"hero": {"at": [-0.5, 0.0, 2.7], "facing": -95}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [0.3, 1.0, 2.5]},
                  {"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "reach", "f": W("34", "swept"), "len": 20, "target": [0.95, 1.15, 2.15]},
                  {"kind": "expr", "f": 8, "expr": "sad"}]},
        raw={"bursts": [{"f": W("34", "swept"), "at": [0.55, 0.35, 2.35], "colors": ["#c9b98f", "#a98a62"], "n": 10, "speed": 1.2},
                        {"f": W("34", "filled"), "at": [1.3, 0.65, 2.0], "colors": ["#6fb4de", "#bfe6f8"], "n": 12, "speed": 1.4}],
             "blockProps": [door_prop([0.0, 0.0, 0.32]),
                            broom_prop([0.3, 1.0, 2.5], path=[
                                _key(0, [0.15, 0.98, 2.55], ease="inOut"),
                                _key(W("34", "swept"), [0.55, 0.92, 2.35], ease="inOut"),
                                _key(max(10, W("34", "swept") + 8), [0.95, 0.98, 2.15], ease="inOut")]),
                            *bucket_prop([1.3, 0.02, 2.0], water_hidden_f=W("34", "filled"))]},
        style="medium", view={"look": [0.35, 1.2, 2.3], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 35 she stepped out and walked around the flowers and bucket
    add("35", "group:friend,hero",
        {"friend": {"walk": {"via": [[0.4, 0.0, 1.6], [2.7, 0.0, 2.3]], "speed": 0.075}, "facing": -73},
         "hero": {"at": [3.4, 0.0, 3.5], "facing": -30}},
        {"friend": [{"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "headDrop", "f": max(12, N("35") // 2), "len": 22}],
         "hero": [{"kind": "expr", "f": 8, "expr": "sad"}, {"kind": "headDrop", "f": max(14, W("35", "silently")), "len": 24}]},
        raw={"blockProps": [door_prop([0.0, 0.0, 0.32]),
                            flowers_prop([0.45, 0.02, 1.55]),
                            bucket_prop([1.3, 0.02, 2.0])]},
        style="two_shot", view={"look": [1.5, 1.2, 2.4], "dx": 0.4, "dz": 5.6, "fov": 48})

    # ================================================================== 36-42 grand gestures
    # 36 I painted SORRY on a huge paper banner
    add("36", "hero",
        {"hero": {"at": [-0.3, 0.0, 5.0], "facing": -73}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "reach", "f": W("36", "painted"), "len": 26, "target": [1.0, 1.25, 5.55]},
                  {"kind": "present", "f": max(8, W("36", "sorry")), "len": 9999, "target": [1.7, 1.2, 5.5]},
                  {"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"bursts": [{"f": W("36", "painted"), "at": [1.45, 1.4, 5.5], "colors": ["#b23b34", "#f1ead6"], "n": 10, "speed": 1.2}],
             "blockProps": [banner_prop([1.7, 1.15, 5.5]),
                            bp_path([
                                _key(0, [0.1, 1.3, 5.25]),
                                _key(W("36", "painted"), [0.75, 1.45, 5.45], ease="inOut"),
                                _key(W("36", "sorry"), [1.2, 1.15, 5.5], ease="inOut"),
                                _key(max(10, N("36") - 2), [1.6, 1.05, 5.52], ease="inOut")],
                                [_box([0.12, 0.34, 0.12], color="#7a5230", off=[0, 0, 0]),
                                 _box([0.16, 0.18, 0.16], color="#b23b34", off=[0, -0.22, 0])],
                                tags=["brush", "paint", "red"])]},
        style="two_shot", view={"look": [0.9, 1.4, 5.2], "dx": 0.4, "dz": 5.2, "fov": 48})

    # 37 I hung it between two posts in the square
    add("37", "hero",
        {"hero": {"at": [0.5, 0.0, 7.0], "facing": 0}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "armsUp", "f": W("37", "hung"), "len": 28},
                  {"kind": "present", "f": 0, "len": 9999, "target": [0.5, 1.9, 5.1]},
                  {"kind": "expr", "f": 10, "expr": "happy"}]},
        raw={"blockProps": [posts_prop([0.5, 0.0, 5.0], spread=1.8),
                            banner_prop([0.5, 1.9, 5.05])]},
        style="wide", view={"look": [0.5, 1.6, 5.2], "dx": 0.3, "dz": 6.4, "fov": 50})

    # 38 a gust tore it into the mud
    add("38", "hero",
        {"hero": {"at": [-0.2, 0.0, 7.3], "facing": 12}},
        {"hero": [{"kind": "headGrab", "f": W("38", "gust"), "len": 26}, {"kind": "expr", "f": W("38", "gust"), "expr": "shock"},
                  {"kind": "armsUp", "f": max(8, W("38", "gust") + 6), "len": 22}]},
        raw={"bursts": [{"f": W("38", "gust"), "at": [0.9, 1.9, 5.6], "colors": ["#d7e7f2", "#f2fbff", "#c9b98f"], "n": 16, "speed": 2.2},
                        {"f": W("38", "mud"), "at": [2.4, 0.25, 6.8], "colors": ["#5f482c", "#725736"], "n": 12, "speed": 1.4}],
             "blockProps": [posts_prop([0.5, 0.0, 5.0], spread=1.8),
                            banner_prop([2.4, 0.12, 6.8], path=[
                                _key(0, [0.5, 1.9, 5.05], rot=[0, 0, 0]),
                                _key(W("38", "gust"), [0.9, 2.35, 5.65], rot=[12, 18, -10], ease="cubicOut"),
                                _key(W("38", "mud"), [2.25, 0.75, 6.55], rot=[70, 60, -40], ease="inOut"),
                                _key(max(10, N("38") - 2), [2.4, 0.12, 6.8], rot=[90, 90, -20], ease="inOut")]),
                            mud_prop([2.4, 0.02, 6.8])]},
        style="wide", view={"look": [1.0, 1.6, 5.8], "dx": 0.4, "dz": 6.0, "fov": 50})

    # 39 I paid the baker to apologize for me
    add("39", "two:hero,baker",
        {"hero": {"at": [-0.6, 0.0, 2.3], "facing": -79},
         "baker": {"at": [0.9, 0.0, 2.6], "facing": 100}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "reach", "f": W("39", "paid"), "len": 24, "target": [0.2, 1.1, 2.45]},
                  {"kind": "expr", "f": 8, "expr": "worried"}],
         "baker": [{"kind": "reach", "f": W("39", "paid") + 4, "len": 22, "target": [0.2, 1.1, 2.45]},
                   {"kind": "nod", "f": W("39", "apologize"), "len": 22}]},
        raw={"bursts": [{"f": W("39", "paid"), "at": [0.2, 1.2, 2.45], "colors": ["#f2cf4a", "#fff0a0"], "n": 12, "speed": 1.4}],
             "blockProps": [door_prop([0.0, 0.0, 0.32]),
                            window_prop([1.5, 1.5, 0.22], broken=False),
                            coins_prop([0.2, 1.1, 2.45], path=[
                                _key(0, [-0.25, 1.14, 2.35]),
                                _key(W("39", "paid"), [0.2, 1.1, 2.45], ease="inOut"),
                                _key(max(8, W("39", "paid") + 10), [0.55, 1.1, 2.52], ease="inOut")])]},
        style="two_shot", view={"look": [0.15, 1.3, 2.3], "dx": 0.4, "dz": 4.6, "fov": 46})

    # 40 she listened at the door, then shut it in his face
    add("40", "two:baker,friend",
        {"baker": {"at": [1.2, 0.0, 1.3], "facing": 86},
         "friend": {"keys": [{"f": 0, "at": [0.55, 0.0, 1.85]},
                             {"f": max(8, W("40", "shut") - 4), "at": [0.55, 0.0, 1.45], "hidden": True}],
                    "facing": 0}},
        {"baker": [{"kind": "knock", "f": 2, "len": 18},
                   {"kind": "expr", "f": W("40", "shut"), "expr": "shock"},
                   {"kind": "shrug", "f": max(10, W("40", "shut") + 6), "len": 24}],
         "friend": [{"kind": "talk", "f": 4, "len": 18}, {"kind": "headShake", "f": W("40", "shut"), "len": 18},
                    {"kind": "expr", "f": 4, "expr": "sad"}]},
        raw={"bursts": [{"f": W("40", "shut"), "at": [0.0, 1.1, 0.55], "colors": ["#d9c7a8", "#a98a62"], "n": 8, "speed": 1.2}],
             "blockProps": [door_prop([0.0, 0.0, 0.32], path=[
                                _key(0, [0.0, 0.0, 0.32], hidden=True),
                                _key(W("40", "shut"), [0.0, 0.0, 0.32], hidden=False)]),
                            window_prop([1.5, 1.5, 0.22], broken=False)]},
        compose={"see": [{"id": "baker"}, {"id": "friend", "f": [0, max(4, W("40", "shut") - 5)]}]},
        style="two_shot", view={"look": [0.5, 1.3, 1.4], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 41 the baker shrugged and pushed my coins back
    add("41", "two:hero,baker",
        {"hero": {"at": [-0.6, 0.0, 2.4], "facing": -76},
         "baker": {"at": [0.9, 0.0, 2.6], "facing": 98}},
        {"hero": [{"kind": "reach", "f": W("41", "pushed"), "len": 20, "target": [0.2, 1.1, 2.45]},
                  {"kind": "headDrop", "f": max(10, W("41", "pushed") + 6), "len": 22}, {"kind": "expr", "f": 6, "expr": "sad"}],
         "baker": [{"kind": "shrug", "f": 0, "len": 28}, {"kind": "reach", "f": W("41", "pushed"), "len": 22, "target": [0.2, 1.1, 2.45]},
                   {"kind": "headShake", "f": max(10, W("41", "pushed") + 6), "len": 20}]},
        raw={"bursts": [{"f": W("41", "pushed"), "at": [0.1, 1.15, 2.45], "colors": ["#f2cf4a", "#fff0a0"], "n": 8, "speed": 1.0}],
             "blockProps": [door_prop([0.0, 0.0, 0.32]),
                            window_prop([1.5, 1.5, 0.22], broken=False),
                            coins_prop([0.2, 1.1, 2.45], path=[
                                _key(0, [0.5, 1.12, 2.5]),
                                _key(W("41", "pushed"), [0.2, 1.1, 2.45], ease="inOut"),
                                _key(max(10, W("41", "pushed") + 8), [-0.3, 1.12, 2.38], ease="inOut")])]},
        style="two_shot", view={"look": [0.15, 1.3, 2.3], "dx": 0.4, "dz": 4.6, "fov": 46})

    # 42 I stood under the silent bell as night fell
    add("42", "hero",
        {"hero": {"at": [-1.6, 0.0, 5.0], "facing": 4}},
        {"hero": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "headDrop", "f": max(16, N("42") // 2), "len": 26},
                  {"kind": "expr", "f": 8, "expr": "sad"}]},
        raw={"bells": [bell_raw(rings=[])]},
        style="wide", view={"look": [-1.6, 5.8, 0.0], "dx": 0.3, "dz": 6.4, "fov": 50})

    # ================================================================== 43-45 drain at night
    # 43 that night, I went to the drain with a candle
    add("43", "hero",
        {"hero": {"at": [0.4, 0.0, 1.1], "facing": 4}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [0.95, 1.25, 1.0]},
                  {"kind": "expr", "f": 10, "expr": "worried"}]},
        raw={"blockProps": [candle_prop([0.95, 0.82, 1.0]),
                            flame_prop([0.95, 1.28, 1.0]),
                            grate_prop([0.0, 0.8, -3.62], vertical=True, tags=("grate", "bars", "iron", "drain"))]},
        style="medium", view={"look": [-0.1, 1.3, -2.8], "dx": 0.4, "dz": 5.6, "fov": 48})

    # 44 I knelt on the cold stones and listened
    add("44", "hero",
        {"hero": {"at": [0.4, 0.0, -1.0], "facing": 12}},
        {"hero": [{"kind": "kneel", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [0.0, 0.8, -3.5]},
                  {"kind": "talk", "f": 6, "len": 26}, {"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"blockProps": [candle_prop([1.05, 0.02, -0.85]),
                            flame_prop([1.05, 0.5, -0.85]),
                            grate_prop([0.0, 0.8, -3.62], vertical=True, tags=("grate", "bars", "iron", "drain")),
                            water_prop([0.0, 0.18, -3.55], size=(1.6, 0.05, 0.5), color="#2b557a", tags=("water", "tunnel"))]},
        style="medium", view={"look": [0.1, 1.0, -2.4], "dx": 0.4, "dz": 5.2, "fov": 46})

    # 45 water moved softly in the dark tunnel
    add("45", "hero",
        {"hero": {"at": [1.8, 0.0, -0.9], "facing": 76}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [0.0, 0.45, -3.4]},
                  {"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "headShake", "f": max(12, N("45") // 2), "len": 20}]},
        raw={"bursts": [{"f": 6, "at": [0.0, 0.42, -3.35], "colors": ["#6fb4de", "#bfe6f8", "#356a94"], "n": 12, "speed": 1.0},
                        {"f": max(14, N("45") // 2), "at": [0.3, 0.38, -3.3], "colors": ["#6fb4de", "#bfe6f8"], "n": 8, "speed": 0.9}],
             "blockProps": [grate_prop([0.0, 0.8, -3.62], vertical=True, tags=("grate", "bars", "iron", "drain")),
                            water_prop([0.0, 0.18, -3.52], size=(1.9, 0.06, 0.6), color="#274f73", tags=("water", "tunnel", "dark"))]},
        style="two_shot", view={"look": [0.4, 1.0, -2.4], "dx": 0.4, "dz": 5.2, "fov": 46})

    # ================================================================== 46-51 the drain
    # 46 I lowered a bent nail on a string
    add("46", "hero",
        {"hero": {"at": [1.0, 0.0, -0.9], "facing": 86}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [0.8, 1.0, -1.8]},
                  {"kind": "reach", "f": W("46", "lowered"), "len": 24, "target": [0.75, 1.1, -1.9]},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"blockProps": [grate_prop([0.0, 0.8, -3.62], vertical=True, tags=("grate", "bars", "iron", "drain")),
                            string_nail_prop([
                                _key(0, [0.85, 1.9, -1.5], ease="inOut"),
                                _key(W("46", "lowered"), [0.6, 1.52, -2.15], ease="inOut"),
                                _key(max(10, N("46") - 2), [0.5, 1.36, -2.4], ease="inOut")]),
                            water_prop([0.0, 0.18, -3.5], size=(1.9, 0.05, 0.6), color="#274f73", tags=("water", "dark", "tunnel"))]},
        style="two_shot", view={"look": [0.5, 1.0, -1.9], "dx": 0.4, "dz": 5.0, "fov": 46})

    # 47 the nail snagged, and the string snapped
    add("47", "hero",
        {"hero": {"at": [1.1, 0.0, -0.7], "facing": 78}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [0.7, 1.0, -1.8]},
                  {"kind": "headGrab", "f": W("47", "snapped"), "len": 24},
                  {"kind": "expr", "f": W("47", "snapped"), "expr": "shock"}, {"kind": "talk", "f": 6, "len": 22}]},
        raw={"bursts": [{"f": W("47", "snapped"), "at": [0.45, 0.36, -2.3], "colors": ["#dcd6c4", "#7b838c", "#f2fbff"], "n": 16, "speed": 2.0},
                        {"f": W("47", "snapped") + 5, "at": [0.9, 1.2, -1.2], "colors": ["#dcd6c4", "#f2fbff"], "n": 10, "speed": 1.4}],
             "blockProps": [grate_prop([0.0, 0.8, -3.62], vertical=True, tags=("grate", "bars", "iron", "drain")),
                            string_nail_prop([
                                _key(0, [0.5, 1.36, -2.4], ease="inOut"),
                                _key(W("47", "snagged"), [0.48, 1.32, -2.45], ease="inOut"),
                                _key(W("47", "snapped"), [1.0, 1.62, -1.25], rot=[0, 20, 32], ease="cubicOut"),
                                _key(max(10, N("47") - 2), [1.06, 1.3, -0.95], rot=[0, 30, 58], ease="inOut")]),
                            bp_at([0.42, 0.26, -2.3], [_box([0.18, 0.42, 0.1], color="#7b838c", off=[0, 0, 0]),
                                                       _box([0.1, 0.12, 0.12], color="#98a1aa", off=[0.12, -0.1, 0])],
                                  tags=["nail", "bent", "metal"])]},
        style="two_shot", view={"look": [0.5, 1.1, -1.9], "dx": 0.4, "dz": 5.0, "fov": 46})

    # 48 I tried to lift the iron grate with both arms
    add("48", "hero",
        {"hero": {"at": [2.2, 0.0, -2.5], "facing": 105}},
        {"hero": [{"kind": "armsUp", "f": 0, "len": 9999},
                  {"kind": "reach", "f": W("48", "lift"), "len": 28, "target": [0.55, 0.95, -3.35]},
                  {"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": W("48", "lift"), "at": [0.55, 0.95, -3.4], "colors": ["#8a929a", "#dcd6c4"], "n": 10, "speed": 1.2}],
             "blockProps": [grate_prop([0.0, 0.8, -3.62], vertical=True, tags=("grate", "bars", "iron", "drain")),
                            water_prop([0.0, 0.18, -3.5], size=(1.9, 0.05, 0.6), color="#274f73", tags=("water", "dark", "tunnel"))]},
        style="two_shot", view={"look": [0.8, 1.0, -2.8], "dx": 0.4, "dz": 5.0, "fov": 46})

    # 49 it was rusted shut
    add("49", "hero",
        {"hero": {"at": [2.4, 0.0, -2.5], "facing": 96}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [0.1, 0.9, -3.5]},
                  {"kind": "headShake", "f": max(8, N("49") // 2), "len": 22},
                  {"kind": "expr", "f": 6, "expr": "worried"}, {"kind": "armsCrossed", "f": max(10, N("49") // 2), "len": 20}]},
        raw={"blockProps": [grate_prop([0.0, 0.8, -3.62], vertical=True, tags=("grate", "bars", "iron", "drain")),
                            bp_at([0.0, 0.8, -3.5], [_box([0.22, 0.5, 0.12], color="#7a4a2a", off=[-0.5, 0.1, 0.06]),
                                                       _box([0.18, 0.36, 0.12], color="#8c5a35", off=[0.16, -0.3, 0.06]),
                                                       _box([0.16, 0.28, 0.12], color="#6a3d22", off=[0.54, 0.34, 0.06])],
                                  tags=["rust", "iron", "grate"])]},
        style="two_shot", view={"look": [0.8, 1.0, -3.1], "dx": 0.4, "dz": 5.0, "fov": 46})

    # 50 then I noticed one bent bar was wider
    add("50", "hero",
        {"hero": {"at": [2.3, 0.0, -2.5], "facing": 104}},
        {"hero": [{"kind": "point", "f": W("50", "bent"), "len": 30, "target": [0.45, 0.85, -3.45]},
                  {"kind": "idea", "f": W("50", "wider"), "len": 20}, {"kind": "expr", "f": 8, "expr": "excited"}]},
        raw={"bursts": [{"f": W("50", "bent"), "at": [0.45, 0.85, -3.42], "colors": ["#ffe37a", "#fff2b3"], "n": 8, "speed": 0.9}],
             "blockProps": [grate_prop([0.0, 0.8, -3.62], vertical=True, bent=True, tags=("grate", "bars", "iron", "drain"))]},
        style="two_shot", view={"look": [0.6, 0.95, -3.2], "dx": 0.4, "dz": 5.0, "fov": 46})

    # 51 the gap was wide enough for a kid
    add("51", "hero",
        {"hero": {"at": [2.6, 0.0, -2.5], "facing": 95}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [0.45, 0.85, -3.42]},
                  {"kind": "armsUp", "f": W("51", "wide"), "len": 24},
                  {"kind": "expr", "f": 8, "expr": "excited"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": W("51", "gap"), "at": [0.45, 0.85, -3.4], "colors": ["#ffe37a", "#fff2b3", "#bfe6f8"], "n": 12, "speed": 1.1}],
             "blockProps": [grate_prop([0.0, 0.8, -3.62], vertical=True, bent=True, tags=("grate", "bars", "iron", "drain")),
                            bp_at([0.0, 0.8, -3.48], [_box([0.08, 1.25, 0.1], color="#ffe37a", off=[0.16, 0.03, 0.02]),
                                                       _box([0.08, 1.25, 0.1], color="#ffe37a", off=[0.74, 0.03, 0.02])],
                                  tags=["gap", "edge", "iron"])]},
        style="two_shot", view={"look": [0.8, 0.95, -3.2], "dx": 0.4, "dz": 5.0, "fov": 46})

    # ================================================================== 52-58 inside the drain
    # 52 I blew out the candle and climbed down into cold water
    add("52", "hero",
        {"hero": {"at": [0.0, 0.0, 4.6], "facing": 0}},
        {"hero": [{"kind": "present", "f": 0, "len": 20, "target": [0.9, 0.6, 4.4]},
                  {"kind": "climb", "f": W("52", "climbed"), "len": 26},
                  {"kind": "armsUp", "f": W("52", "climbed"), "len": 24},
                  {"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": W("52", "blew"), "at": [0.9, 0.65, 4.4], "colors": ["#c9d4dc", "#e9eef2"], "n": 10, "speed": 1.2},
                        {"f": W("52", "climbed"), "at": [0.0, 0.3, 4.2], "colors": ["#6fb4de", "#bfe6f8"], "n": 14, "speed": 1.6}],
             "blockProps": [candle_prop([0.9, 0.02, 4.4]),
                            flame_prop([0.9, 0.48, 4.4], hidden_f=W("52", "blew")),
                            water_prop([0.0, 0.02, 4.2], size=(4.2, 0.06, 2.0), color="#2f648c", tags=("water", "cold", "tunnel"))]},
        style="medium", view={"look": [0.2, 1.2, 4.2], "dx": 0.4, "dz": 4.6, "fov": 46})

    # 53 the tunnel smelled like wet stone and moss
    add("53", "hero",
        {"hero": {"at": [0.0, 0.0, 3.2], "facing": 0}},
        {"hero": [{"kind": "sniff", "f": 4, "len": 26},
                  {"kind": "present", "f": 0, "len": 9999, "target": [-1.6, 1.2, -2.4]},
                  {"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"blockProps": [moss_prop([-1.9, 1.5, -4.2], size=(2.0, 2.2, 0.3)),
                            moss_prop([1.6, 1.2, -4.1], size=(1.5, 1.7, 0.3)),
                            water_prop([0.0, 0.02, 2.2], size=(3.2, 0.05, 1.6), color="#274f6b", tags=("water", "wet", "tunnel")),
                            drip_prop([0.9, 1.7, 1.9], count=2),
                            gravel_prop([0.0, 0.02, 0.6], size=(2.6, 0.05, 1.6))]},
        style="medium", view={"look": [-0.6, 1.5, -1.4], "dx": 0.4, "dz": 5.2, "fov": 48})

    # 54 my feet slipped while I felt along the wall
    add("54", "hero",
        {"hero": {"at": [-7.2, 0.0, 2.2], "facing": 92}},
        {"hero": [{"kind": "balance", "f": 0, "len": 22},
                  {"kind": "tumble", "f": W("54", "slipped"), "len": 20},
                  {"kind": "reach", "f": W("54", "felt"), "len": 24, "target": [-9.4, 1.2, 2.3]},
                  {"kind": "expr", "f": W("54", "slipped"), "expr": "worried"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": W("54", "slipped"), "at": [-7.1, 0.25, 2.2], "colors": ["#6fb4de", "#bfe6f8", "#356a94"], "n": 14, "speed": 1.7}],
             "blockProps": [water_prop([-7.2, 0.02, 2.2], size=(3.6, 0.06, 2.4), color="#2b557a", tags=("water", "wet", "tunnel")),
                            moss_prop([-9.6, 1.6, 2.2], size=(0.3, 2.4, 2.6), tags=("moss", "wall", "stone"))]},
        style="two_shot", view={"look": [-8.2, 1.3, 2.2], "dx": 0.4, "dz": 5.0, "fov": 46})

    # 55 I crawled through shallow water with my arms out
    add("55", "hero",
        {"hero": {"walk": {"via": [[-1.2, 0.0, 2.6], [0.9, 0.0, 2.3]], "speed": 0.035}, "facing": -82}},
        {"hero": [{"kind": "crouch", "f": 0, "len": 9999},
                  {"kind": "present", "f": 0, "len": 9999, "target": [0.8, 0.9, 1.2]},
                  {"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "talk", "f": 6, "len": 24}]},
        raw={"bursts": [{"f": 8, "at": [-0.4, 0.25, 2.5], "colors": ["#6fb4de", "#bfe6f8"], "n": 12, "speed": 1.4},
                        {"f": max(14, N("55") // 2), "at": [0.5, 0.25, 2.35], "colors": ["#6fb4de", "#bfe6f8"], "n": 10, "speed": 1.2}],
             "blockProps": [water_prop([0.0, 0.02, 2.4], size=(5.0, 0.06, 2.6), color="#2f648c", tags=("water", "shallow", "tunnel")),
                            gravel_prop([0.0, 0.02, 0.5], size=(3.2, 0.05, 1.8))]},
        style="two_shot", view={"look": [0.0, 1.0, 2.3], "dx": 0.4, "dz": 5.0, "fov": 46})

    # 56 then my fingers touched a scratched round edge
    add("56", "hero",
        {"hero": {"at": [0.2, 0.0, 1.2], "facing": 0}},
        {"hero": [{"kind": "kneel", "f": 0, "len": 9999},
                  {"kind": "reach", "f": W("56", "touched"), "len": 26, "target": [0.28, 0.3, 2.05]},
                  {"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": W("56", "touched"), "at": [0.3, 0.28, 2.05], "colors": ["#4a9bea", "#bfe6f8"], "n": 8, "speed": 0.8}],
             "blockProps": [gravel_prop([0.25, 0.02, 1.95], size=(1.8, 0.08, 1.2)),
                            disc_prop([0.32, 0.16, 2.15], tags=("disc", "blue", "scratched", "round"))]},
        style="medium", view={"look": [0.28, 1.0, 1.9], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 57 I pulled the blue disc from the gravel
    add("57", "hero",
        {"hero": {"at": [0.25, 0.0, 1.4], "facing": 0}},
        {"hero": [{"kind": "kneel", "f": 0, "len": 9999},
                  {"kind": "reach", "f": W("57", "pulled"), "len": 24, "target": [0.3, 0.48, 2.0]},
                  {"kind": "present", "f": max(6, W("57", "pulled") + 8), "len": 9999, "target": [0.35, 1.05, 1.65]},
                  {"kind": "expr", "f": 10, "expr": "excited"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": W("57", "pulled"), "at": [0.32, 0.4, 1.95], "colors": ["#4a9bea", "#bfe6f8", "#8d9188"], "n": 14, "speed": 1.5}],
             "blockProps": [gravel_prop([0.25, 0.02, 1.95], size=(1.8, 0.08, 1.2)),
                            disc_prop([0.35, 1.05, 1.65], path=[
                                _key(0, [0.32, 0.16, 2.05], rot=[0, 0, 0]),
                                _key(W("57", "pulled"), [0.3, 0.52, 2.0], rot=[0, 120, 0], ease="inOut"),
                                _key(max(10, W("57", "pulled") + 8), [0.35, 1.05, 1.65], rot=[0, 260, 0], ease="cubicOut")],
                                tags=("disc", "blue", "scratched", "wet"))]},
        style="medium", view={"look": [0.3, 1.1, 1.7], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 58 it was scratched, wet, and still whole
    add("58", "hero",
        {"hero": {"at": [0.3, 0.0, 3.2], "facing": 0}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [0.32, 1.25, 3.55]},
                  {"kind": "expr", "f": 6, "expr": "happy_tears"}, {"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "nod", "f": max(12, W("58", "whole")), "len": 20}]},
        raw={"bursts": [{"f": 8, "at": [0.32, 1.3, 3.55], "colors": ["#4a9bea", "#bfe6f8", "#f2fbff"], "n": 10, "speed": 1.1}],
             "blockProps": [gravel_prop([0.3, 0.02, 2.2], size=(2.6, 0.06, 1.8)),
                            disc_prop([0.32, 1.25, 3.55], tags=("disc", "blue", "scratched", "wet", "whole")),
                            drip_prop([0.6, 1.15, 3.45], count=2),
                            water_prop([0.3, 0.02, 3.1], size=(2.2, 0.05, 1.4), color="#2f648c", tags=("water", "wet", "tunnel"))]},
        style="medium", view={"look": [0.32, 1.45, 3.35], "dx": 0.4, "dz": 4.2, "fov": 44})

    # ================================================================== 59-60 back through the streets
    # 59 I climbed out and ran through the dark streets
    add("59", "hero",
        {"hero": {"walk": {"via": [[-5.4, 0.0, 6.4], [1.2, 0.0, 7.4]], "speed": 0.13}, "facing": -81}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [-2.0, 1.2, 6.9]},
                  {"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": 6, "at": [-4.2, 0.4, 6.6], "colors": ["#6fb4de", "#bfe6f8"], "n": 10, "speed": 1.4},
                        {"f": max(12, N("59") // 2), "at": [-1.0, 0.4, 7.0], "colors": ["#6fb4de", "#bfe6f8"], "n": 10, "speed": 1.2}],
             "blockProps": [disc_prop([-2.0, 1.18, 6.9], path=[
                                _key(0, [-5.2, 1.18, 6.55], rot=[0, 0, 0]),
                                _key(N("59") - 2, [1.45, 1.18, 7.5], rot=[0, 180, 0], ease="linear")],
                                tags=("disc", "blue", "wet", "song")),
                            drip_prop([-3.6, 1.25, 6.7], count=2),
                            water_prop([-2.0, 0.03, 6.9], size=(5.4, 0.05, 1.2), color="#2f5f85", tags=("water", "wet", "street"))]},
        style="wide", view={"look": [-2.0, 1.2, 6.9], "dx": 0.4, "dz": 5.8, "fov": 50})

    # 60 cold air stung my wet clothes
    add("60", "hero",
        {"hero": {"at": [0.5, 0.0, 6.2], "facing": 6}},
        {"hero": [{"kind": "armsCrossed", "f": 0, "len": 9999},
                  {"kind": "wipeBrow", "f": W("60", "stung"), "len": 24},
                  {"kind": "expr", "f": W("60", "stung"), "expr": "worried"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": W("60", "cold"), "at": [0.5, 1.4, 6.2], "colors": ["#bfe6f8", "#f2fbff", "#6fb4de"], "n": 12, "speed": 1.6}],
             "blockProps": [drip_prop([0.25, 1.3, 6.2], count=2),
                            drip_prop([0.85, 1.05, 6.25], count=2),
                            water_prop([0.5, 0.03, 6.4], size=(2.0, 0.05, 1.3), color="#2f5f85", tags=("water", "puddle", "wet")),
                            bp_at([1.05, 1.15, 6.15], [_box([0.2, 0.44, 0.24], color="#4f6f9a", off=[0, 0, 0]),
                                                         _box([0.22, 0.1, 0.26], color="#7fa5cc", off=[0, 0.18, 0])],
                                  tags=["sleeve", "wet", "clothes"])]},
        style="medium", view={"look": [0.55, 1.3, 6.3], "dx": 0.4, "dz": 4.6, "fov": 46})

    # ================================================================== 61-71 the fountain confession
    # 61 the square was empty except for her
    add("61", "friend",
        {"friend": {"at": [4.2, 0.0, 7.05], "facing": 0}},
        {"friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "sad"},
                    {"kind": "headDrop", "f": max(10, N("61") // 2), "len": 24}]},
        raw={"blockProps": [*fountain_prop(), basket_prop([5.25, 0.04, 7.0])]},
        style="wide", view={"look": [4.4, 1.3, 6.4], "dx": 0.4, "dz": 5.4, "fov": 50})

    # 62 she sat alone on the fountain steps with her basket
    add("62", "friend",
        {"friend": {"at": [4.2, 0.0, 7.05], "facing": 0}},
        {"friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": W("62", "basket"), "len": 9999, "target": [5.15, 0.75, 7.0]},
                    {"kind": "expr", "f": 8, "expr": "sad"}, {"kind": "headDrop", "f": 14, "len": 24}]},
        raw={"blockProps": [*fountain_prop(), basket_prop([5.25, 0.04, 7.0])]},
        style="medium", view={"look": [4.5, 1.2, 6.7], "dx": -0.5, "dz": 4.6, "fov": 46})

    # 63 the fountain still splashed behind her
    add("63", "friend",
        {"friend": {"at": [4.2, 0.0, 7.05], "facing": 0}},
        {"friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "sad"},
                    {"kind": "headShake", "f": max(12, N("63") // 2), "len": 20}]},
        raw={"bursts": [{"f": 6, "at": [4.0, 1.35, 5.4], "colors": ["#6fb4de", "#bfe6f8", "#f2fbff"], "n": 14, "speed": 1.4},
                        {"f": max(14, N("63") // 2), "at": [4.2, 1.3, 5.2], "colors": ["#6fb4de", "#bfe6f8"], "n": 10, "speed": 1.2}],
             "blockProps": [*fountain_prop(), basket_prop([5.25, 0.04, 7.0])]},
        style="high_angle", view={"look": [4.1, 1.2, 6.0], "dx": 0.5, "dz": 5.0, "fov": 48})

    # 64 market helpers packed their stalls
    add("64", "group:helper1,helper2",
        {"helper1": {"at": [7.0, 0.0, 6.4], "facing": -117},
         "helper2": {"at": [8.5, 0.0, 6.7], "facing": 20}},
        {"helper1": [{"kind": "present", "f": 0, "len": 9999, "target": [8.0, 0.8, 5.9]},
                     {"kind": "reach", "f": W("64", "packed"), "len": 22, "target": [7.9, 0.9, 5.95]},
                     {"kind": "expr", "f": 8, "expr": "neutral"}],
         "helper2": [{"kind": "present", "f": 0, "len": 9999, "target": [9.0, 0.7, 6.0]},
                     {"kind": "nod", "f": max(10, W("64", "packed") + 8), "len": 20},
                     {"kind": "expr", "f": 8, "expr": "neutral"}]},
        raw={"bursts": [{"f": W("64", "packed"), "at": [8.4, 0.95, 5.95], "colors": ["#d9c7a8", "#a98a62"], "n": 8, "speed": 1.0}],
             "blockProps": [crate_prop([8.0, 0.0, 5.9]), crate_prop([8.95, 0.0, 6.1]),
                            basket_prop([6.35, 0.04, 6.0], full=True),
                            bp_at([7.6, 0.0, 5.6], [_box([0.55, 0.8, 0.55], color="#6b4426", off=[0, 0.4, 0]),
                                                       _box([0.6, 0.1, 0.6], color="#8a5f35", off=[0, 0.82, 0])],
                                  tags=["barrel", "stall", "market"])]},
        style="two_shot", view={"look": [7.8, 1.2, 6.2], "dx": 0.4, "dz": 4.8, "fov": 48})

    # 65 I walked up slowly and held out the blue disc
    add("65", "group:hero,friend",
        {"hero": {"walk": {"via": [[0.0, 0.0, 7.4], [2.8, 0.0, 7.55]], "speed": 0.045}, "facing": -84},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 84}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [3.55, 1.18, 7.45]},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 10, "expr": "sad"}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "sad"},
                    {"kind": "headDrop", "f": 16, "len": 22}]},
        raw={"bursts": [{"f": W("65", "held"), "at": [3.55, 1.25, 7.45], "colors": ["#4a9bea", "#bfe6f8"], "n": 8, "speed": 0.9}],
             "blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.55, 1.18, 7.45], path=[
                                _key(0, [0.65, 1.18, 7.45], rot=[0, 0, 0]),
                                _key(W("65", "held"), [3.55, 1.18, 7.45], rot=[0, 180, 0], ease="inOut")],
                                tags=("disc", "blue", "song"))]},
        style="two_shot", view={"look": [3.5, 1.3, 7.2], "dx": 0.4, "dz": 5.0, "fov": 48})

    # 66 she stared with her mouth open
    add("66", "two:friend,hero",
        {"friend": {"at": [4.3, 0.0, 7.4], "facing": 78},
         "hero": {"at": [2.8, 0.0, 7.55], "facing": -80}},
        {"friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": W("66", "stared"), "expr": "shock"},
                    {"kind": "headShake", "f": max(12, N("66") // 2), "len": 18}],
         "hero": [{"kind": "present", "f": 0, "len": 9999, "target": [3.55, 1.18, 7.45]},
                  {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.55, 1.18, 7.45], tags=("disc", "blue", "song"))]},
        style="closeup", view={"look": [4.0, 1.35, 7.2], "dx": 0.4, "dz": 4.2, "fov": 44})

    # 67 I slipped it from your basket, I said
    add("67", "two:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.55], "facing": -84},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 84}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [3.55, 1.18, 7.45]},
                  {"kind": "present", "f": W("67", "basket"), "len": 9999, "target": [5.25, 0.75, 7.35]},
                  {"kind": "expr", "f": 10, "expr": "sad"}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "sad"},
                    {"kind": "headDrop", "f": max(12, W("67", "basket")), "len": 22}]},
        raw={"blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.55, 1.18, 7.45], tags=("disc", "blue", "song"))]},
        style="two_shot", view={"look": [3.8, 1.3, 7.3], "dx": 0.4, "dz": 4.8, "fov": 48})

    # 68 it was my fault, I showed off for them
    add("68", "two:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.55], "facing": -86},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 86}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [3.55, 1.18, 7.45]},
                  {"kind": "expr", "f": W("68", "fault"), "expr": "sad"}, {"kind": "headDrop", "f": max(12, W("68", "showed")), "len": 22}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "sad"},
                    {"kind": "headShake", "f": max(12, W("68", "fault")), "len": 20}]},
        raw={"blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.55, 1.18, 7.45], tags=("disc", "blue", "song"))]},
        style="medium", view={"look": [3.8, 1.35, 7.3], "dx": 0.4, "dz": 4.4, "fov": 44})

    # 69 I lied about the wind, and I hurt you
    add("69", "two:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.55], "facing": -84},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 84}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [3.55, 1.18, 7.45]},
                  {"kind": "hurt", "f": W("69", "hurt"), "len": 26}, {"kind": "expr", "f": W("69", "hurt"), "expr": "sad"},
                  {"kind": "headDrop", "f": max(14, W("69", "hurt") + 4), "len": 22}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": W("69", "hurt"), "expr": "sad"},
                    {"kind": "headDrop", "f": max(12, W("69", "hurt")), "len": 22}]},
        raw={"bursts": [{"f": W("69", "wind"), "at": [2.2, 1.7, 7.2], "colors": ["#bfe6f8", "#d7e7f2"], "n": 10, "speed": 1.6}],
             "blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.55, 1.18, 7.45], tags=("disc", "blue", "song"))]},
        style="two_shot", view={"look": [3.8, 1.35, 7.3], "dx": -0.4, "dz": 4.6, "fov": 46})

    # 70 I'm sorry, I said, I'm really sorry
    add("70", "two:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.55], "facing": -82},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 82}},
        {"hero": [{"kind": "talk", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [3.55, 1.18, 7.45]},
                  {"kind": "headDrop", "f": max(14, W("70", "really")), "len": 24},
                  {"kind": "expr", "f": 8, "expr": "sad"}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": max(6, W("70", "sorry")), "expr": "sad"},
                    {"kind": "headDrop", "f": max(12, W("70", "really")), "len": 22}]},
        raw={"blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.55, 1.18, 7.45], tags=("disc", "blue", "song"))]},
        style="two_shot", view={"look": [3.7, 1.35, 7.3], "dx": 0.4, "dz": 4.2, "fov": 44})

    # 71 for a moment, only the fountain made a sound
    add("71", "two:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.55], "facing": -84},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 84}},
        {"hero": [{"kind": "present", "f": 0, "len": 9999, "target": [3.55, 1.18, 7.45]},
                  {"kind": "expr", "f": 6, "expr": "sad"}, {"kind": "headDrop", "f": 12, "len": 26}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "sad"},
                    {"kind": "lookUp", "f": max(14, N("71") // 2), "len": 22}]},
        raw={"bursts": [{"f": 6, "at": [4.0, 1.3, 5.4], "colors": ["#6fb4de", "#bfe6f8"], "n": 12, "speed": 1.0},
                        {"f": max(14, N("71") // 2), "at": [4.2, 1.25, 5.2], "colors": ["#6fb4de", "#bfe6f8"], "n": 8, "speed": 0.9}],
             "blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.55, 1.18, 7.45], tags=("disc", "blue", "song"))]},
        style="wide", view={"look": [3.9, 1.3, 6.6], "dx": 0.4, "dz": 5.4, "fov": 50})

    # ================================================================== 72-79 the bell answers
    # 72 then the tower bell swung on its own
    add("72", "hero",
        {"hero": {"at": [-1.8, 0.0, 4.8], "facing": 4}},
        {"hero": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "expr", "f": max(4, W("72", "swung")), "expr": "shock"},
                  {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bells": [bell_raw(rings=[W("72", "swung")], wave="both", radius=7)],
             "bursts": [{"f": W("72", "swung"), "at": [-1.5, 9.6, -6.3], "colors": ["#ffe37a", "#fff2b3", "#ffd76a"], "n": 18, "speed": 1.8}]},
        style="low_angle", view={"look": [-1.8, 6.9, -5.2], "dx": 0.3, "dz": 6.6, "fov": 50})

    # 73 one clear ring rolled across the square
    add("73", "hero",
        {"hero": {"at": [-1.6, 0.0, 5.2], "facing": 4}},
        {"hero": [{"kind": "lookUp", "f": 0, "len": 9999}, {"kind": "armsUp", "f": max(4, W("73", "ring")), "len": 24},
                  {"kind": "expr", "f": max(4, W("73", "ring")), "expr": "happy"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bells": [bell_raw(rings=[W("73", "ring")], wave="both", radius=11, swing=4)],
             "bursts": [{"f": W("73", "ring"), "at": [-1.5, 9.5, -6.2], "colors": ["#ffe37a", "#fff2b3", "#ffd76a"], "n": 20, "speed": 2.2},
                        {"f": W("73", "ring") + 8, "at": [0.2, 0.6, 4.6], "colors": ["#ffe37a", "#fff2b3"], "n": 15, "speed": 1.9},
                        {"f": W("73", "ring") + 16, "at": [1.8, 0.6, 6.0], "colors": ["#ffe37a", "#fff2b3"], "n": 12, "speed": 1.6}]},
        style="wide", view={"look": [-1.5, 5.8, -1.2], "dx": 0.4, "dz": 7.0, "fov": 52})

    # 74 my friend reached out and lifted the disc
    add("74", "two:friend,hero",
        {"friend": {"at": [4.3, 0.0, 7.4], "facing": 84},
         "hero": {"at": [2.8, 0.0, 7.55], "facing": -84}},
        {"friend": [{"kind": "sit", "f": 0, "len": 9999},
                    {"kind": "reach", "f": W("74", "reached"), "len": 22, "target": [3.7, 1.25, 7.42]},
                    {"kind": "present", "f": W("74", "lifted"), "len": 9999, "target": [3.75, 1.32, 7.35]},
                    {"kind": "expr", "f": W("74", "lifted"), "expr": "happy"}],
         "hero": [{"kind": "present", "f": 0, "len": 9999, "target": [3.62, 1.22, 7.45]},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "worried"}]},
        raw={"bursts": [{"f": W("74", "lifted"), "at": [3.78, 1.4, 7.4], "colors": ["#4a9bea", "#bfe6f8", "#ffe37a"], "n": 10, "speed": 1.0}],
             "blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.75, 1.32, 7.35], path=[
                                _key(0, [3.52, 1.18, 7.45], rot=[0, 0, 0]),
                                _key(W("74", "reached"), [3.65, 1.2, 7.43], rot=[0, 40, 0], ease="inOut"),
                                _key(W("74", "lifted"), [3.78, 1.34, 7.34], rot=[0, 120, 0], ease="cubicOut")],
                                tags=("disc", "blue", "song"))]},
        style="two_shot", view={"look": [3.7, 1.4, 7.3], "dx": 0.4, "dz": 4.2, "fov": 44})

    # 75 she wiped the mud off with her sleeve
    add("75", "two:friend,hero",
        {"friend": {"at": [4.3, 0.0, 7.4], "facing": 84},
         "hero": {"at": [2.8, 0.0, 7.55], "facing": -84}},
        {"friend": [{"kind": "sit", "f": 0, "len": 9999},
                    {"kind": "reach", "f": W("75", "wiped"), "len": 24, "target": [3.76, 1.32, 7.33]},
                    {"kind": "present", "f": 0, "len": 9999, "target": [3.76, 1.32, 7.33]},
                    {"kind": "expr", "f": W("75", "wiped"), "expr": "happy"}],
         "hero": [{"kind": "present", "f": 0, "len": 9999, "target": [3.76, 1.32, 7.33]},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"bursts": [{"f": W("75", "wiped"), "at": [3.84, 1.4, 7.3], "colors": ["#5f482c", "#725736", "#4a9bea"], "n": 10, "speed": 1.1}],
             "blockProps": [*fountain_prop(), basket_prop([5.3, 0.04, 7.35]),
                            disc_prop([3.76, 1.32, 7.33], tags=("disc", "blue", "song", "clean")),
                            mud_prop([3.76, 1.36, 7.33], hidden_f=W("75", "wiped"))]},
        style="two_shot", view={"look": [3.72, 1.42, 7.3], "dx": 0.4, "dz": 4.2, "fov": 44})

    # 76 she carried it to the old jukebox
    add("76", "friend",
        {"friend": {"walk": {"via": [[7.0, 0.0, 4.9], [8.4, 0.0, 4.6]], "speed": 0.06}, "facing": -78}},
        {"friend": [{"kind": "present", "f": 0, "len": 9999, "target": [8.45, 1.15, 4.55]},
                    {"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": max(10, N("76") // 2), "at": [8.3, 1.5, 4.5], "colors": ["#ffe37a", "#4a9bea"], "n": 8, "speed": 1.0}],
             "blockProps": [jukebox_prop([8.3, 0.0, 1.9]),
                            disc_prop([8.45, 1.15, 4.55], path=[
                                _key(0, [7.1, 1.15, 4.88], rot=[0, 0, 0]),
                                _key(N("76") - 2, [8.45, 1.17, 4.55], rot=[0, 180, 0], ease="linear")],
                                tags=("disc", "blue", "song"))]},
        style="two_shot", view={"look": [7.75, 1.4, 4.4], "dx": 0.4, "dz": 5.4, "fov": 48})

    # 77 she slid the disc in and the song began
    add("77", "group:friend,hero",
        {"friend": {"at": [7.25, 0.0, 2.55], "facing": -100},
         "hero": {"at": [8.9, 0.0, 3.7], "facing": 33}},
        {"friend": [{"kind": "reach", "f": W("77", "slid"), "len": 22, "target": [7.95, 1.18, 2.38]},
                    {"kind": "present", "f": max(8, W("77", "slid") + 8), "len": 9999, "target": [8.2, 1.5, 2.3]},
                    {"kind": "expr", "f": W("77", "began"), "expr": "happy"}, {"kind": "talk", "f": 0, "len": 9999}],
         "hero": [{"kind": "present", "f": 0, "len": 9999, "target": [8.0, 1.3, 2.4]},
                  {"kind": "expr", "f": W("77", "began"), "expr": "happy"}, {"kind": "talk", "f": 8, "len": 24}]},
        raw={"bursts": [{"f": W("77", "began"), "at": [8.2, 1.8, 2.4], "colors": ["#ffe37a", "#fff2b3", "#4a9bea"], "n": 16, "speed": 1.6},
                        {"f": W("77", "began") + 8, "at": [7.5, 2.1, 3.0], "colors": ["#ffe37a", "#fff2b3"], "n": 12, "speed": 1.4}],
             "blockProps": [jukebox_prop([8.3, 0.0, 1.9], glow_f=W("77", "began")),
                            disc_prop([8.1, 1.2, 2.36], path=[
                                _key(0, [6.95, 1.14, 2.46], rot=[0, 0, 0]),
                                _key(W("77", "slid"), [8.12, 1.2, 2.34], rot=[0, 140, 0], ease="inOut")],
                                hidden_f=W("77", "slid"), tags=("disc", "blue", "song"))]},
        style="two_shot", view={"look": [7.4, 1.4, 2.9], "dx": 0.4, "dz": 5.4, "fov": 48})

    # 78 she patted the fountain step beside her
    add("78", "group:friend,hero",
        {"friend": {"at": [4.3, 0.0, 7.4], "facing": 0},
         "hero": {"at": [2.8, 0.0, 7.55], "facing": 0}},
        {"friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "sitTap", "f": W("78", "patted"), "len": 26},
                    {"kind": "present", "f": 0, "len": 9999, "target": [5.15, 0.35, 7.3]},
                    {"kind": "expr", "f": W("78", "patted"), "expr": "happy"}],
         "hero": [{"kind": "present", "f": 0, "len": 9999, "target": [5.15, 0.35, 7.3]},
                  {"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "talk", "f": 0, "len": 9999}]},
        raw={"bursts": [{"f": max(8, W("78", "patted")), "at": [7.7, 1.8, 3.4], "colors": ["#ffe37a", "#fff2b3"], "n": 8, "speed": 1.1},
                        {"f": max(14, W("78", "patted") + 8), "at": [6.6, 1.9, 4.6], "colors": ["#ffe37a", "#4a9bea"], "n": 8, "speed": 1.0}],
             "blockProps": [*fountain_prop(), basket_prop([5.6, 0.04, 7.15])]},
        style="two_shot", view={"look": [4.0, 1.25, 7.2], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 79 I sat down dripping while the music played
    add("79", "group:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.5], "facing": 0},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 0}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "nod", "f": max(12, W("79", "music")), "len": 20}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [3.0, 1.0, 7.4]},
                    {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"bursts": [{"f": 8, "at": [6.6, 1.9, 4.6], "colors": ["#ffe37a", "#4a9bea"], "n": 10, "speed": 1.1},
                        {"f": max(14, W("79", "music")), "at": [5.4, 2.0, 5.8], "colors": ["#ffe37a", "#fff2b3"], "n": 10, "speed": 1.0}],
             "blockProps": [*fountain_prop(), basket_prop([5.6, 0.04, 7.15]),
                            drip_prop([2.55, 1.15, 7.55], count=2),
                            water_prop([2.8, 0.03, 7.6], size=(1.9, 0.05, 1.1), color="#2f5f85", tags=("water", "puddle", "wet")),
                            bp_at([3.45, 1.05, 7.3], [_box([0.2, 0.44, 0.24], color="#4f6f9a", off=[0, 0, 0])],
                                  tags=["sleeve", "wet", "clothes"])]},
        style="two_shot", view={"look": [3.6, 1.25, 7.2], "dx": 0.4, "dz": 4.8, "fov": 46})

    # ================================================================== 80-87 the town answers back
    # 80 the baker brought two warm loaves and set them down
    add("80", "group:baker,hero,friend",
        {"baker": {"at": [5.95, 0.0, 7.45], "facing": 76},
         "hero": {"at": [2.8, 0.0, 7.5], "facing": -44},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": -54}},
        {"baker": [{"kind": "present", "f": 0, "len": 28, "target": [5.35, 1.2, 7.42]},
                   {"kind": "place", "f": W("80", "set"), "len": 26, "target": [4.95, 0.4, 7.75]},
                   {"kind": "expr", "f": W("80", "set"), "expr": "happy"}, {"kind": "talk", "f": 0, "len": 9999}],
         "hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [4.95, 0.4, 7.75]},
                  {"kind": "expr", "f": W("80", "set"), "expr": "happy"}, {"kind": "talk", "f": 0, "len": 9999}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [4.95, 0.4, 7.75]},
                    {"kind": "expr", "f": W("80", "set"), "expr": "happy"}, {"kind": "talk", "f": 8, "len": 20}]},
        raw={"bursts": [{"f": W("80", "set"), "at": [4.95, 0.45, 7.75], "colors": ["#ffd27a", "#fff2b3", "#d59a52"], "n": 12, "speed": 1.2}],
             "blockProps": [*fountain_prop(), basket_prop([5.6, 0.04, 7.15]),
                            bread_prop([4.95, 0.06, 7.75], count=2, path=[
                                _key(0, [5.55, 1.22, 7.42], rot=[0, 0, 0]),
                                _key(W("80", "set"), [5.1, 0.72, 7.65], rot=[0, 12, 0], ease="inOut"),
                                _key(max(8, W("80", "set") + 10), [4.95, 0.08, 7.75], rot=[0, 0, 0], ease="inOut")])]},
        style="two_shot", view={"look": [4.4, 1.25, 7.3], "dx": 0.4, "dz": 4.8, "fov": 46})

    # 81 the older kids watched from the edge, one holding a towel
    add("81", "group:older1,older2,older3,towelkid",
        {"older1": {"at": [8.0, 0.0, 7.65], "facing": 93},
         "older2": {"at": [9.0, 0.0, 7.7], "facing": 87},
         "older3": {"at": [10.0, 0.0, 7.85], "facing": 84},
         "towelkid": {"at": [6.2, 0.0, 7.45], "facing": 88}},
        {"older1": [{"kind": "present", "f": 0, "len": 9999, "target": [4.9, 1.0, 7.5]},
                    {"kind": "expr", "f": 6, "expr": "worried"}],
         "older2": [{"kind": "armsCrossed", "f": 0, "len": 9999}, {"kind": "expr", "f": 6, "expr": "worried"}],
         "older3": [{"kind": "nod", "f": 10, "len": 20}, {"kind": "expr", "f": 8, "expr": "happy"}],
         "towelkid": [{"kind": "present", "f": 0, "len": 9999, "target": [6.98, 1.1, 7.32]},
                      {"kind": "expr", "f": 8, "expr": "worried"}, {"kind": "talk", "f": 8, "len": 20}]},
        raw={"blockProps": [towel_prop([6.18, 1.08, 7.42])]},
        style="two_shot", view={"look": [8.2, 1.25, 7.6], "dx": 0.4, "dz": 5.2, "fov": 46})

    # 82 that kid walked over and pressed the towel into my arms
    add("82", "group:towelkid,hero,friend",
        {"towelkid": {"walk": {"via": [[6.2, 0.0, 7.45], [4.75, 0.0, 7.62]], "speed": 0.075}, "facing": 84},
         "hero": {"at": [2.8, 0.0, 7.5], "facing": -40},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": -22}},
        {"towelkid": [{"kind": "present", "f": 0, "len": 9999, "target": [4.9, 1.05, 7.62]},
                      {"kind": "reach", "f": W("82", "pressed"), "len": 24, "target": [3.3, 1.08, 7.52]},
                      {"kind": "expr", "f": 8, "expr": "worried"}],
         "hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [3.15, 1.08, 7.5]},
                  {"kind": "expr", "f": W("82", "pressed"), "expr": "happy_tears"}, {"kind": "talk", "f": 0, "len": 9999}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [3.15, 1.08, 7.5]},
                    {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"bursts": [{"f": W("82", "pressed"), "at": [3.3, 1.15, 7.52], "colors": ["#f2f2ea", "#7fb2d8"], "n": 8, "speed": 0.9}],
             "blockProps": [*fountain_prop(), basket_prop([5.6, 0.04, 7.15]),
                            towel_prop([3.15, 1.08, 7.5], path=[
                                _key(0, [5.85, 1.06, 7.42], ease="inOut"),
                                _key(W("82", "walked"), [4.9, 1.06, 7.62], ease="inOut"),
                                _key(W("82", "pressed"), [3.35, 1.08, 7.52], ease="cubicOut")])]},
        style="two_shot", view={"look": [4.4, 1.25, 7.5], "dx": 0.4, "dz": 5.4, "fov": 48})

    # 83 I dried my face while my friend moved closer
    add("83", "group:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.5], "facing": 0},
         "friend": {"keys": [{"f": 0, "at": [4.3, 0.0, 7.4]},
                             {"f": max(12, N("83") - 6), "at": [3.55, 0.0, 7.45]}],
                    "facing": 0}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999},
                  {"kind": "wipeBrow", "f": W("83", "dried"), "len": 26},
                  {"kind": "present", "f": 0, "len": 9999, "target": [2.85, 1.5, 7.66]},
                  {"kind": "expr", "f": W("83", "dried"), "expr": "happy_tears"}, {"kind": "talk", "f": 0, "len": 9999}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [2.85, 1.45, 7.62]},
                    {"kind": "expr", "f": 10, "expr": "happy"}]},
        raw={"blockProps": [*fountain_prop(), basket_prop([5.6, 0.04, 7.15]),
                            towel_prop([2.82, 1.52, 7.68], path=[
                                _key(0, [2.86, 1.48, 7.68], ease="inOut"),
                                _key(W("83", "dried"), [2.74, 1.57, 7.72], ease="inOut"),
                                _key(max(10, W("83", "dried") + 10), [2.62, 1.4, 7.6], ease="inOut")])]},
        style="two_shot", view={"look": [3.2, 1.35, 7.2], "dx": 0.4, "dz": 4.6, "fov": 46})

    # 84 the next evening, her song played again by the fountain
    add("84", "group:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.5], "facing": 0},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 0}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"},
                  {"kind": "talk", "f": 0, "len": 9999}, {"kind": "nod", "f": max(12, W("84", "played")), "len": 22}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "expr", "f": 8, "expr": "happy"},
                    {"kind": "bounce", "f": max(10, W("84", "played")), "len": 24}, {"kind": "talk", "f": 6, "len": 22}]},
        raw={"bursts": [{"f": W("84", "played"), "at": [7.9, 1.7, 3.2], "colors": ["#ffe37a", "#fff2b3", "#4a9bea"], "n": 12, "speed": 1.3},
                        {"f": W("84", "played") + 10, "at": [6.2, 1.9, 4.8], "colors": ["#ffe37a", "#4a9bea"], "n": 10, "speed": 1.1},
                        {"f": W("84", "played") + 20, "at": [4.8, 2.0, 6.0], "colors": ["#ffe37a", "#fff2b3"], "n": 8, "speed": 0.9}],
             "blockProps": [*fountain_prop(), jukebox_prop([8.3, 0.0, 1.9], glow_f=W("84", "played")),
                            basket_prop([5.6, 0.04, 7.15])]},
        style="wide", view={"look": [7.2, 1.4, 3.0], "dx": 0.4, "dz": 6.2, "fov": 50})

    # 85 the bell stayed quiet, and that felt right
    add("85", "group:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.5], "facing": 0},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 0}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 0, "len": 9999},
                  {"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "talk", "f": 0, "len": 9999}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 4, "len": 9999},
                    {"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "nod", "f": max(14, N("85") // 2), "len": 20}]},
        raw={"bells": [bell_raw(rings=[])], "blockProps": [*fountain_prop(), basket_prop([5.6, 0.04, 7.15])]},
        style="wide", view={"look": [-1.8, 8.0, -6.2], "dx": 0.4, "dz": 7.0, "fov": 52})

    # 86 in this town, the bell rings when a sorry is real
    add("86", "group:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.5], "facing": 0},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 0}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [-1.8, 6.8, -5.6]},
                  {"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "talk", "f": 0, "len": 9999}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "present", "f": 0, "len": 9999, "target": [-1.8, 6.8, -5.6]},
                    {"kind": "expr", "f": 8, "expr": "happy"}]},
        raw={"bells": [bell_raw(rings=[])], "blockProps": [*fountain_prop(), basket_prop([5.6, 0.04, 7.15])]},
        style="wide", view={"look": [-1.6, 7.4, -5.8], "dx": -0.4, "dz": 7.2, "fov": 52})

    # 87 mine finally rang
    add("87", "group:hero,friend",
        {"hero": {"at": [2.8, 0.0, 7.5], "facing": 0},
         "friend": {"at": [4.3, 0.0, 7.4], "facing": 0}},
        {"hero": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "talk", "f": 0, "len": 9999},
                  {"kind": "present", "f": 0, "len": 9999, "target": [-1.8, 6.8, -5.6]},
                  {"kind": "armsUp", "f": W("87", "rang"), "len": 26},
                  {"kind": "expr", "f": W("87", "rang"), "expr": "happy_tears"}],
         "friend": [{"kind": "sit", "f": 0, "len": 9999}, {"kind": "lookUp", "f": 0, "len": 9999},
                    {"kind": "expr", "f": W("87", "rang"), "expr": "happy"}, {"kind": "nod", "f": max(12, W("87", "rang") + 4), "len": 20}]},
        raw={"bells": [bell_raw(rings=[W("87", "rang")], wave="both", radius=12, swing=4)],
             "bursts": [{"f": W("87", "rang"), "at": [-1.5, 9.5, -6.2], "colors": ["#ffe37a", "#fff2b3", "#ffd76a"], "n": 22, "speed": 2.2},
                        {"f": W("87", "rang") + 8, "at": [0.6, 2.0, 4.6], "colors": ["#ffe37a", "#fff2b3"], "n": 14, "speed": 1.7},
                        {"f": W("87", "rang") + 14, "at": [3.2, 1.8, 6.8], "colors": ["#ffe37a", "#fff2b3", "#4a9bea"], "n": 14, "speed": 1.5}],
             "blockProps": [*fountain_prop(), basket_prop([5.6, 0.04, 7.15])]},
        style="wide", view={"look": [-1.7, 7.6, -5.6], "dx": 0.4, "dz": 7.2, "fov": 52})

    # SHOTS_MARKER

    sb.write(PROJ)


if __name__ == "__main__":
    build()
