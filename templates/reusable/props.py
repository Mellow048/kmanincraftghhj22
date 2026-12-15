#!/usr/bin/env python3
"""Exact, renderer-verified custom prop builders (`fxProps` / `blockProps`).

Every texture key here is in `scripts/mc_fx_textures.py::KEYS`, so `BlockProp` actually draws it.
Use these for animated/3D props (moving/sliding chests, beds, vases, letters...) instead of:
  * `item="barrel"` when narration says chest (`BARREL_FOR_CHEST`)
  * fake wool-carpet beds (invisible/mis-scaled)
  * `fxProps` with unknown item names (renderer silently falls back to coin art)
"""
from __future__ import annotations


def _v3(p) -> list[float]:
    return [round(float(p[0]), 3), round(float(p[1]), 3), round(float(p[2]), 3)]


def _static_boxprop(at, boxes, *, f0=0, facing=0.0, shadow=True) -> dict:
    return {
        "path": [{"f": int(f0), "at": _v3(at), "facing": float(facing)}],
        "boxes": boxes,
        "f0": int(f0),
        "shadow": bool(shadow),
    }


def _box(size, tex=None, *, off=(0, 0, 0), color=None, faces=None, uv=None) -> dict:
    b: dict = {"size": [float(v) for v in size], "off": [float(v) for v in off]}
    if faces:
        b["faces"] = dict(faces)
    elif tex:
        b["tex"] = str(tex)
    if color:
        b["color"] = str(color)
    if uv:
        b["uv"] = [float(uv[0]), float(uv[1])]
    return b


def visible_bed(
    at,
    *,
    blanket: str = "block/poppy",
    pillow: str = "block/white_wool",
    frame: str = "block/oak_planks",
    facing: float = 0.0,
    f0: int = 0,
) -> dict:
    """Visible 3D bed (wood frame + white pillow + coloured blanket box) as a BlockPropSpec."""
    boxes = [
        _box([0.95, 0.22, 1.9], frame, off=[0, 0.0, 0]),
        _box([0.82, 0.20, 0.48], pillow, off=[0, 0.22, 0.66]),
        _box([0.88, 0.20, 1.22], blanket, off=[0, 0.22, -0.28]),
        _box([0.95, 0.38, 0.12], frame, off=[0, 0.0, 0.99]),
    ]
    return _static_boxprop(at, boxes, f0=f0, facing=facing)


def visible_chest(
    at,
    *,
    facing: float = 0.0,
    f0: int = 0,
    scale: float = 1.0,
    open_base: bool = False,
) -> dict:
    """Visible 3D chest body + lid (static; use `chest:true` prop when the lid must hinge open)."""
    s = float(scale)
    boxes = [
        _box([0.88 * s, 0.62 * s, 0.88 * s], "entity/chest/normal", off=[0, 0.0, 0]),
        _box([0.92 * s, 0.20 * s, 0.92 * s], "entity/chest/normal", off=[0, 0.62 * s, 0.08 * s if open_base else 0.0]),
    ]
    return _static_boxprop(at, boxes, f0=f0, facing=facing)


def chest_carry_slide(
    prop_id: str,
    frm,
    to,
    *,
    f: int = 6,
    len: int = 18,
    facing: float = 0.0,
    scale: float = 1.0,
    pop: bool = False,
) -> dict:
    """A visible chest that physically slides/carries from `frm` to `to` (`BlockPropSpec` path).

    Returns a ready-to-use BlockPropSpec dict (`raw.blockProps = [spec]`) — never a barrel proxy.
    `prop_id` is only used for diagnostics/docs; the spec itself is anonymous.
    """
    _ = prop_id
    s = float(scale)
    boxes = [
        _box([0.88 * s, 0.62 * s, 0.88 * s], "entity/chest/normal", off=[0, 0.0, 0]),
        _box([0.92 * s, 0.20 * s, 0.92 * s], "entity/chest/normal", off=[0, 0.62 * s, 0.0]),
    ]
    a, b = _v3(frm), _v3(to)
    f = int(f)
    spec: dict = {
        "path": [
            {"f": 0, "at": a, "facing": float(facing)},
            {"f": f, "at": a, "facing": float(facing)},
            {"f": f + int(len), "at": b, "facing": float(facing), "ease": "inOut"},
        ],
        "boxes": boxes,
        "shadow": True,
    }
    if pop:
        spec["path"][0]["hidden"] = True
        spec["path"][1]["hidden"] = False
    return spec


def visible_vase(at, *, facing: float = 0.0, color: str = "#b06a4a", flower: bool = False) -> dict:
    boxes = [
        _box([0.36, 0.10, 0.36], color=color, off=[0, 0.0, 0]),
        _box([0.46, 0.38, 0.46], color=color, off=[0, 0.10, 0]),
        _box([0.28, 0.12, 0.28], color=color, off=[0, 0.48, 0]),
    ]
    if flower:
        boxes.append(_box([0.10, 0.34, 0.10], "block/poppy", off=[0, 0.60, 0]))
        boxes.append(_box([0.28, 0.18, 0.28], "block/poppy", off=[0, 0.94, 0]))
    return _static_boxprop(at, boxes, facing=facing)


def visible_letter(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.52, 0.04, 0.36], "item/paper", off=[0, 0.0, 0]),
        _box([0.16, 0.03, 0.16], color="#c0392b", off=[0.06, 0.04, 0.10]),
    ]
    return _static_boxprop(at, boxes, facing=facing)


def visible_basket(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.52, 0.28, 0.52], color="#a4733f", off=[0, 0.0, 0]),
        _box([0.58, 0.06, 0.58], "block/oak_planks", off=[0, 0.28, 0]),
        _box([0.10, 0.14, 0.46], color="#7a5230", off=[-0.26, 0.34, 0]),
        _box([0.10, 0.14, 0.46], color="#7a5230", off=[0.26, 0.34, 0]),
        _box([0.48, 0.08, 0.10], color="#7a5230", off=[0, 0.44, 0]),
    ]
    return _static_boxprop(at, boxes, facing=facing)


def visible_key(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.18, 0.05, 0.18], color="#e8c34a", off=[0.0, 0.0, 0.0]),
        _box([0.06, 0.05, 0.36], color="#e8c34a", off=[0.0, 0.0, -0.26]),
        _box([0.14, 0.05, 0.07], color="#e8c34a", off=[0.08, 0.0, -0.36]),
        _box([0.10, 0.05, 0.07], color="#e8c34a", off=[-0.06, 0.0, -0.24]),
    ]
    return _static_boxprop(at, boxes, facing=facing)


def visible_ring(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.28, 0.06, 0.06], color="#e8c34a", off=[0, 0.0, 0.11]),
        _box([0.28, 0.06, 0.06], color="#e8c34a", off=[0, 0.0, -0.11]),
        _box([0.06, 0.06, 0.28], color="#e8c34a", off=[0.11, 0.0, 0]),
        _box([0.06, 0.06, 0.28], color="#e8c34a", off=[-0.11, 0.0, 0]),
        _box([0.10, 0.10, 0.10], color="#8fe3ff", off=[0, 0.06, 0.11]),
    ]
    return _static_boxprop(at, boxes, facing=facing)


def visible_rope(at, *, facing: float = 0.0, length: float = 1.2) -> dict:
    boxes = [
        _box([0.12, 0.12, float(length)], "item/lead", off=[0, 0.0, 0]),
        _box([0.18, 0.18, 0.18], "item/lead", off=[0, 0.0, length / 2]),
        _box([0.18, 0.18, 0.18], "item/lead", off=[0, 0.0, -length / 2]),
    ]
    return _static_boxprop(at, boxes, facing=facing)


def visible_ladder(at, *, facing: float = 0.0, height: float = 2.2) -> dict:
    boxes = [
        _box([0.10, float(height), 0.10], "block/oak_planks", off=[-0.28, 0, 0]),
        _box([0.10, float(height), 0.10], "block/oak_planks", off=[0.28, 0, 0]),
    ]
    n = max(2, int(float(height) / 0.42))
    for i in range(n):
        boxes.append(_box([0.56, 0.08, 0.08], "block/oak_planks", off=[0, 0.22 + i * 0.42, 0]))
    return _static_boxprop(at, boxes, facing=facing)


def visible_mirror(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.86, 1.30, 0.10], "block/oak_planks", off=[0, 0.0, 0]),
        _box([0.66, 1.08, 0.04], "block/glass", off=[0, 0.11, 0.07]),
    ]
    return _static_boxprop(at, boxes, facing=facing)


def visible_clock(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.70, 0.70, 0.14], "block/smooth_stone", off=[0, 0.0, 0]),
        _box([0.52, 0.52, 0.03], "block/white_wool", off=[0, 0.09, 0.08]),
        _box([0.06, 0.24, 0.03], color="#1b1612", off=[0, 0.34, 0.11]),
        _box([0.20, 0.06, 0.03], color="#1b1612", off=[0.09, 0.30, 0.11]),
    ]
    return _static_boxprop(at, boxes, facing=facing)


def visible_map(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.92, 0.05, 0.72], "item/paper", off=[0, 0.0, 0]),
        _box([0.74, 0.02, 0.54], "block/moss_block", off=[0, 0.05, 0]),
        _box([0.20, 0.02, 0.20], color="#c0392b", off=[0.18, 0.07, 0.10]),
    ]
    return _static_boxprop(at, boxes, facing=facing)
