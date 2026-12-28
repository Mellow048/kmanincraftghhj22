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


def _static_boxprop(at, boxes, *, f0=0, facing=0.0, shadow=True, tags=None) -> dict:
    spec = {
        "path": [{"f": int(f0), "at": _v3(at), "facing": float(facing)}],
        "boxes": boxes,
        "f0": int(f0),
        "shadow": bool(shadow),
    }
    if tags:
        spec["tags"] = [str(t) for t in tags]
    return spec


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
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["bed", "bedprop"])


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
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["chest"])


def _shift_frame(f, delta: int):
    """Add `delta` frames to an int or an `@word[+#]/end[+#]/mid[+#]` frame expression."""
    import re as _re
    if isinstance(f, (int, float)) and not isinstance(f, bool):
        return max(0, int(f) + int(delta))
    s = str(f).strip()
    m = _re.fullmatch(r"(end|mid|@[\w'.\-]+(?:#\d+)?)\s*([+-]\s*\d+)?", s)
    if not m:
        return s
    base = m.group(1)
    off = int(m.group(2).replace(" ", "")) if m.group(2) else 0
    new_off = off + int(delta)
    if new_off == 0:
        return base
    return f"{base}+{new_off}" if new_off > 0 else f"{base}{new_off}"


def chest_carry_slide(
    prop_id: str,
    frm,
    to,
    *,
    f=6,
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
    f0 = f if isinstance(f, str) else int(f)
    spec: dict = {
        "path": [
            {"f": 0, "at": a, "facing": float(facing)},
            {"f": f0, "at": a, "facing": float(facing)},
            {"f": _shift_frame(f, int(len)), "at": b, "facing": float(facing), "ease": "inOut"},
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
    return _static_boxprop(at, boxes, facing=facing, tags=["vase", "flower_pot"])


def visible_letter(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.52, 0.04, 0.36], "item/paper", off=[0, 0.0, 0]),
        _box([0.16, 0.03, 0.16], color="#c0392b", off=[0.06, 0.04, 0.10]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["letter", "note"])


def visible_potion(at, *, facing: float = 0.0, liquid: str = "#ff5da2") -> dict:
    """Readable splash-potion bottle: glass body, pink liquid fill, narrow neck, cork."""
    boxes = [
        _box([0.30, 0.06, 0.30], "block/glass", color="#d9f2f7", off=[0, 0.0, 0]),
        _box([0.26, 0.30, 0.26], "block/glass", color="#e8f6fa", off=[0, 0.06, 0]),
        _box([0.20, 0.20, 0.20], "block/white_wool", color=liquid, off=[0, 0.08, 0]),
        _box([0.12, 0.16, 0.12], "block/glass", color="#e8f6fa", off=[0, 0.36, 0]),
        _box([0.10, 0.08, 0.10], "block/oak_planks", color="#a9744f", off=[0, 0.52, 0]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["potion", "bottle", "glass_bottle"])


def visible_basket(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.52, 0.28, 0.52], color="#a4733f", off=[0, 0.0, 0]),
        _box([0.58, 0.06, 0.58], "block/oak_planks", off=[0, 0.28, 0]),
        _box([0.10, 0.14, 0.46], color="#7a5230", off=[-0.26, 0.34, 0]),
        _box([0.10, 0.14, 0.46], color="#7a5230", off=[0.26, 0.34, 0]),
        _box([0.48, 0.08, 0.10], color="#7a5230", off=[0, 0.44, 0]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["basket"])


def visible_key(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.18, 0.05, 0.18], color="#e8c34a", off=[0.0, 0.0, 0.0]),
        _box([0.06, 0.05, 0.36], color="#e8c34a", off=[0.0, 0.0, -0.26]),
        _box([0.14, 0.05, 0.07], color="#e8c34a", off=[0.08, 0.0, -0.36]),
        _box([0.10, 0.05, 0.07], color="#e8c34a", off=[-0.06, 0.0, -0.24]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["key"])


def visible_ring(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.28, 0.06, 0.06], color="#e8c34a", off=[0, 0.0, 0.11]),
        _box([0.28, 0.06, 0.06], color="#e8c34a", off=[0, 0.0, -0.11]),
        _box([0.06, 0.06, 0.28], color="#e8c34a", off=[0.11, 0.0, 0]),
        _box([0.06, 0.06, 0.28], color="#e8c34a", off=[-0.11, 0.0, 0]),
        _box([0.10, 0.10, 0.10], color="#8fe3ff", off=[0, 0.06, 0.11]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["ring"])


def visible_rope(at, *, facing: float = 0.0, length: float = 1.2) -> dict:
    boxes = [
        _box([0.12, 0.12, float(length)], "item/lead", off=[0, 0.0, 0]),
        _box([0.18, 0.18, 0.18], "item/lead", off=[0, 0.0, length / 2]),
        _box([0.18, 0.18, 0.18], "item/lead", off=[0, 0.0, -length / 2]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["rope"])


def visible_ladder(at, *, facing: float = 0.0, height: float = 2.2) -> dict:
    boxes = [
        _box([0.10, float(height), 0.10], "block/oak_planks", off=[-0.28, 0, 0]),
        _box([0.10, float(height), 0.10], "block/oak_planks", off=[0.28, 0, 0]),
    ]
    n = max(2, int(float(height) / 0.42))
    for i in range(n):
        boxes.append(_box([0.56, 0.08, 0.08], "block/oak_planks", off=[0, 0.22 + i * 0.42, 0]))
    return _static_boxprop(at, boxes, facing=facing, tags=["ladder"])


def visible_mirror(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.86, 1.30, 0.10], "block/oak_planks", off=[0, 0.0, 0]),
        _box([0.66, 1.08, 0.04], "block/glass", off=[0, 0.11, 0.07]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["mirror"])


def visible_clock(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.70, 0.70, 0.14], "block/smooth_stone", off=[0, 0.0, 0]),
        _box([0.52, 0.52, 0.03], "block/white_wool", off=[0, 0.09, 0.08]),
        _box([0.06, 0.24, 0.03], color="#1b1612", off=[0, 0.34, 0.11]),
        _box([0.20, 0.06, 0.03], color="#1b1612", off=[0.09, 0.30, 0.11]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["clock"])


def visible_map(at, *, facing: float = 0.0) -> dict:
    boxes = [
        _box([0.92, 0.05, 0.72], "item/paper", off=[0, 0.0, 0]),
        _box([0.74, 0.02, 0.54], "block/moss_block", off=[0, 0.05, 0]),
        _box([0.20, 0.02, 0.20], color="#c0392b", off=[0.18, 0.07, 0.10]),
    ]
    return _static_boxprop(at, boxes, facing=facing, tags=["map"])


def visible_paper_bird(
    at,
    *,
    facing: float = 0.0,
    f0: int = 0,
    scale: float = 1.0,
    path=None,
) -> dict:
    """Readable 3D folded-paper bird (origami silhouette: body, folded wings, head, beak, tail).

    Stage in `raw.blockProps` whenever narration names a paper bird. The returned spec is tagged
    `tags: ["paper_bird", "bird"]` so preflight can verify the named object is really a bird
    instead of accepting a generic blank `paper` sprite. Pass `path=[{f, at, facing?}, ...]`
    to animate a handoff/toss; otherwise it rests at `at` from `f0`.
    """
    s = float(scale)
    def _sz(w, h, d):
        return [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    def _of(x, y, z):
        return [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(_sz(0.30, 0.12, 0.44), "item/paper", off=_of(0, 0.06, 0)),
        _box(_sz(0.40, 0.05, 0.26), "item/paper", off=_of(-0.27, 0.14, 0.0)),
        _box(_sz(0.40, 0.05, 0.26), "item/paper", off=_of(0.27, 0.14, 0.0)),
        _box(_sz(0.16, 0.12, 0.16), "item/paper", off=_of(0, 0.16, 0.22)),
        _box(_sz(0.07, 0.05, 0.12), color="#d9a441", off=_of(0, 0.17, 0.34)),
        _box(_sz(0.22, 0.05, 0.20), "item/paper", off=_of(0, 0.09, -0.27)),
        _box(_sz(0.06, 0.06, 0.06), color="#2b2b2b", off=_of(-0.045, 0.21, 0.27)),
        _box(_sz(0.06, 0.06, 0.06), color="#2b2b2b", off=_of(0.045, 0.21, 0.27)),
    ]
    if path:
        spec = {
            "path": [
                {
                    "f": k.get("f", 0),
                    "at": _v3(k.get("at", at)),
                    "facing": float(k.get("facing", facing)),
                    **({"hidden": bool(k["hidden"])} if "hidden" in k else {}),
                    **({"ease": k["ease"]} if k.get("ease") else {}),
                }
                for k in path
            ],
            "boxes": boxes,
            "f0": int(f0),
            "shadow": True,
            "tags": ["paper_bird", "bird"],
        }
        return spec
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["paper_bird", "bird"])

def visible_rose_bush(
    at,
    *,
    facing: float = 0.0,
    f0: int = 0,
    scale: float = 1.0,
    path=None,
) -> dict:
    """Readable 3D rose bush (green stems/leaves + several red poppy-textured blooms).

    Tagged `tags: ["rose", "roses", "rose_bush"]` so narration naming a rose/bush cannot be
    satisfied by a generic poppy/dandelion block. Pass `path=[{f, at, hidden?, ease?}, ...]`
    for a hidden->visible pop or movement.
    """
    s = float(scale)
    def _sz(w, h, d):
        return [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    def _of(x, y, z):
        return [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(_sz(0.16, 0.55, 0.16), color="#2f6b24", off=_of(0, 0.0, 0)),
        _box(_sz(0.52, 0.34, 0.44), color="#3a7d2c", off=_of(-0.24, 0.32, 0)),
        _box(_sz(0.52, 0.34, 0.44), color="#3a7d2c", off=_of(0.24, 0.32, 0)),
        _box(_sz(0.64, 0.30, 0.50), color="#2f6b24", off=_of(0, 0.64, 0)),
        _box(_sz(0.32, 0.28, 0.32), "block/poppy", off=_of(-0.28, 0.58, 0.12)),
        _box(_sz(0.32, 0.28, 0.32), "block/poppy", off=_of(0.28, 0.62, 0.08)),
        _box(_sz(0.36, 0.30, 0.36), "block/poppy", off=_of(0, 0.90, 0.0)),
        _box(_sz(0.28, 0.24, 0.28), "block/poppy", off=_of(-0.06, 0.70, 0.28)),
        _box(_sz(0.26, 0.22, 0.26), "block/poppy", off=_of(0.18, 0.48, 0.30)),
    ]
    if path:
        spec = {
            "path": [
                {
                    "f": k.get("f", 0),
                    "at": _v3(k.get("at", at)),
                    "facing": float(k.get("facing", facing)),
                    **({"hidden": bool(k["hidden"])} if "hidden" in k else {}),
                    **({"ease": k["ease"]} if k.get("ease") else {}),
                }
                for k in path
            ],
            "boxes": boxes,
            "f0": int(f0),
            "shadow": True,
            "tags": ["rose", "roses", "rose_bush"],
        }
        return spec
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["rose", "roses", "rose_bush"])


def visible_alarm_clock(at, *, facing: float = 0.0, f0: int = 0, scale: float = 1.0) -> dict:
    """Classic twin-bell red alarm clock (`BlockPropSpec`) with white dial, dark hands, and brass bells."""
    s = float(scale)
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(sz(0.10, 0.12, 0.10), color="#3b332e", off=of(-0.18, 0.0, 0.0)),
        _box(sz(0.10, 0.12, 0.10), color="#3b332e", off=of(0.18, 0.0, 0.0)),
        _box(sz(0.56, 0.56, 0.24), "block/white_wool", color="#c62828", off=of(0.0, 0.10, 0.0)),
        _box(sz(0.42, 0.42, 0.04), "block/white_wool", color="#f8f4ea", off=of(0.0, 0.17, 0.13)),
        _box(sz(0.04, 0.18, 0.03), color="#1a1a1a", off=of(0.0, 0.36, 0.15)),
        _box(sz(0.15, 0.04, 0.03), color="#1a1a1a", off=of(0.07, 0.36, 0.15)),
        _box(sz(0.18, 0.12, 0.16), "block/iron_block", color="#e0a82e", off=of(-0.20, 0.64, 0.0)),
        _box(sz(0.18, 0.12, 0.16), "block/iron_block", color="#e0a82e", off=of(0.20, 0.64, 0.0)),
        _box(sz(0.06, 0.10, 0.06), color="#d09420", off=of(0.0, 0.66, 0.0)),
    ]
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["alarm", "alarm_clock", "clock"])


def visible_bucket(at, *, fill: str = "blue", facing: float = 0.0, f0: int = 0, scale: float = 1.0) -> dict:
    """Readable 3D bucket (hollow rim walls + optional paint/water fill + iron handle)."""
    s = float(scale)
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    fill_colors = {"blue": "#4fa8ff", "water": "#3d8be0", "red": "#d84040", "green": "#4ec85c", "pink": "#ff8acb", "gold": "#ffd84d"}
    boxes = [
        _box(sz(0.62, 0.08, 0.62), "block/iron_block", color="#9fa6b0", off=of(0.0, 0.0, 0.0)),
        _box(sz(0.62, 0.56, 0.08), "block/iron_block", color="#b4bcc6", off=of(0.0, 0.08, 0.27)),
        _box(sz(0.62, 0.56, 0.08), "block/iron_block", color="#b4bcc6", off=of(0.0, 0.08, -0.27)),
        _box(sz(0.08, 0.56, 0.46), "block/iron_block", color="#9fa6b0", off=of(-0.27, 0.08, 0.0)),
        _box(sz(0.08, 0.56, 0.46), "block/iron_block", color="#9fa6b0", off=of(0.27, 0.08, 0.0)),
        _box(sz(0.05, 0.34, 0.05), color="#5b626c", off=of(-0.32, 0.44, 0.0)),
        _box(sz(0.05, 0.34, 0.05), color="#5b626c", off=of(0.32, 0.44, 0.0)),
        _box(sz(0.68, 0.05, 0.05), color="#5b626c", off=of(0.0, 0.76, 0.0)),
    ]
    if fill != "empty":
        tex = "block/water_still" if fill == "water" else "block/white_wool"
        boxes.append(_box(sz(0.46, 0.14, 0.46), tex, color=fill_colors.get(fill, "#4fa8ff"), off=of(0.0, 0.44, 0.0)))
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["bucket", "paint_bucket", "paint"])


def visible_paintbrush(at, *, paint_color: str = "#4fa8ff", facing: float = 0.0, f0: int = 0, scale: float = 1.0) -> dict:
    """Oversized wooden paintbrush with metal ferrule, tan bristles, and dipped paint tip."""
    s = float(scale)
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(sz(0.14, 0.95, 0.10), "block/oak_planks", color="#b8844c", off=of(0.0, 0.0, 0.0)),
        _box(sz(0.56, 0.14, 0.18), "block/iron_block", color="#b0b8c2", off=of(0.0, 0.95, 0.0)),
        _box(sz(0.62, 0.22, 0.18), "block/white_wool", color="#e4c287", off=of(0.0, 1.09, 0.0)),
        _box(sz(0.64, 0.18, 0.20), "block/white_wool", color=paint_color, off=of(0.0, 1.29, 0.0)),
    ]
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["brush", "paintbrush", "paint"])


def visible_frame(at, *, blank: bool = False, facing: float = 0.0, f0: int = 0, scale: float = 1.0) -> dict:
    """Wooden picture frame (solid sepia/grayscale picture or open hollow lamp frame when `blank=True`)."""
    s = float(scale)
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(sz(1.40, 0.14, 0.16), "block/spruce_planks", off=of(0.0, 0.0, 0.0)),
        _box(sz(1.40, 0.14, 0.16), "block/spruce_planks", off=of(0.0, 1.26, 0.0)),
        _box(sz(0.14, 1.12, 0.16), "block/spruce_planks", off=of(-0.63, 0.14, 0.0)),
        _box(sz(0.14, 1.12, 0.16), "block/spruce_planks", off=of(0.63, 0.14, 0.0)),
    ]
    if not blank:
        boxes.append(_box(sz(1.12, 1.12, 0.06), "block/smooth_stone", color="#9ea2a8", off=of(0.0, 0.14, -0.02)))
        boxes.append(_box(sz(0.58, 0.24, 0.04), "block/white_wool", color="#e6e6e6", off=of(-0.08, 0.72, 0.02)))
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["frame", "picture", "photo"])


def visible_cake(at, *, candles: bool = True, facing: float = 0.0, f0: int = 0, scale: float = 1.0) -> dict:
    """Two-tier frosted birthday cake with red cherry studs and optional glowing candles."""
    s = float(scale)
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(sz(0.96, 0.34, 0.96), "block/white_wool", color="#d8a268", off=of(0.0, 0.0, 0.0)),
        _box(sz(0.98, 0.12, 0.98), "block/white_wool", color="#fff4f0", off=of(0.0, 0.34, 0.0)),
        _box(sz(0.68, 0.24, 0.68), "block/white_wool", color="#fff4f0", off=of(0.0, 0.46, 0.0)),
        _box(sz(0.14, 0.08, 0.14), "block/poppy", color="#e03030", off=of(-0.26, 0.46, 0.26)),
        _box(sz(0.14, 0.08, 0.14), "block/poppy", color="#e03030", off=of(0.26, 0.46, -0.24)),
    ]
    if candles:
        for cx, cz in ((-0.16, 0.10), (0.0, -0.10), (0.18, 0.06)):
            boxes.append(_box(sz(0.06, 0.22, 0.06), color="#ff6fa8", off=of(cx, 0.70, cz)))
            boxes.append(_box(sz(0.07, 0.09, 0.07), "block/jack_o_lantern", color="#ffe45c", off=of(cx, 0.92, cz)))
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["cake", "birthday_cake"])


def visible_lamp(at, *, chain_h: float = 1.6, facing: float = 0.0, f0: int = 0, scale: float = 1.0) -> dict:
    """Hanging square warm sun/street lamp suspended on a dark chain cord."""
    s = float(scale)
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(sz(0.68, 0.68, 0.68), "block/jack_o_lantern", color="#ffea85", off=of(0.0, 0.0, 0.0)),
        _box(sz(0.76, 0.08, 0.76), color="#2d2b2a", off=of(0.0, 0.66, 0.0)),
        _box(sz(0.76, 0.08, 0.76), color="#2d2b2a", off=of(0.0, -0.02, 0.0)),
        _box(sz(0.08, max(0.4, chain_h), 0.08), color="#3a3d42", off=of(0.0, 0.74, 0.0)),
    ]
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["lamp", "sun_lamp", "light"])


def visible_plate(at, *, chipped: bool = False, facing: float = 0.0, f0: int = 0, scale: float = 1.0) -> dict:
    """Ceramic white dinner plate (optional chipped/crescent look with `chipped=True`)."""
    s = float(scale)
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(sz(0.78, 0.06, 0.78), "block/white_wool", color="#f2efe4", off=of(0.0, 0.0, 0.0)),
        _box(sz(0.56 if chipped else 0.90, 0.04, 0.10), "block/white_wool", color="#e6dfc9", off=of(-0.10 if chipped else 0.0, 0.06, 0.36)),
        _box(sz(0.90, 0.04, 0.10), "block/white_wool", color="#e6dfc9", off=of(0.0, 0.06, -0.36)),
        _box(sz(0.10, 0.04, 0.62), "block/white_wool", color="#e6dfc9", off=of(-0.40, 0.06, 0.0)),
    ]
    if not chipped:
        boxes.append(_box(sz(0.10, 0.04, 0.62), "block/white_wool", color="#e6dfc9", off=of(0.40, 0.06, 0.0)))
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["plate", "dinner_plate", "dish"])


def visible_swing(at, *, rope_h: float = 2.8, facing: float = 0.0, f0: int = 0, scale: float = 1.0) -> dict:
    """Wooden plank swing seat hanging from two vertical ropes."""
    s = float(scale)
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        _box(sz(1.60, 0.12, 0.56), "block/oak_planks", off=of(0.0, 0.0, 0.0)),
        _box(sz(0.07, rope_h, 0.07), color="#c8a870", off=of(-0.72, 0.12, 0.0)),
        _box(sz(0.07, rope_h, 0.07), color="#c8a870", off=of(0.72, 0.12, 0.0)),
    ]
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["swing", "rope_swing"])


def visible_chair(
    at,
    *,
    facing: float = 0.0,
    f0: int = 0,
    scale: float = 1.0,
    mat: str = "oak",
) -> dict:
    """Visible 3D wooden chair: 4 legs, flat seat slab, tall slatted backrest (tags: chair, chairprop).
    Use this whenever narration says 'chair' — never a bare slab/stairs block."""
    s = float(scale)
    tex = "block/oak_planks" if str(mat).lower().startswith("oak") else "block/spruce_planks"
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    boxes = [
        # seat slab
        _box(sz(0.62, 0.09, 0.62), tex, off=of(0.0, 0.52, 0.0)),
        # four legs
        _box(sz(0.09, 0.52, 0.09), tex, off=of(-0.25, 0.0, -0.25)),
        _box(sz(0.09, 0.52, 0.09), tex, off=of(0.25, 0.0, -0.25)),
        _box(sz(0.09, 0.52, 0.09), tex, off=of(-0.25, 0.0, 0.25)),
        _box(sz(0.09, 0.52, 0.09), tex, off=of(0.25, 0.0, 0.25)),
        # backrest posts + top rail + slats
        _box(sz(0.09, 0.62, 0.09), tex, off=of(-0.25, 0.61, -0.27)),
        _box(sz(0.09, 0.62, 0.09), tex, off=of(0.25, 0.61, -0.27)),
        _box(sz(0.62, 0.12, 0.09), tex, off=of(0.0, 1.10, -0.27)),
        _box(sz(0.48, 0.08, 0.06), tex, off=of(0.0, 0.84, -0.27)),
        _box(sz(0.44, 0.08, 0.06), tex, off=of(0.0, 0.66, -0.27)),
    ]
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["chair", "chairprop"])


def visible_table(
    at,
    *,
    facing: float = 0.0,
    f0: int = 0,
    scale: float = 1.0,
    mat: str = "oak",
    length: float = 1.7,
    width: float = 0.92,
) -> dict:
    """Visible 3D wooden dining table: thick top slab + apron + 4 legs (tags: table, tableprop).
    Use whenever narration says 'table' — never a bare slab placed on the floor."""
    s = float(scale)
    tex = "block/oak_planks" if str(mat).lower().startswith("oak") else "block/spruce_planks"
    sz = lambda w, h, d: [round(w * s, 3), round(h * s, 3), round(d * s, 3)]
    of = lambda x, y, z: [round(x * s, 3), round(y * s, 3), round(z * s, 3)]
    hx, hz = length * 0.5 - 0.08, width * 0.5 - 0.08
    boxes = [
        _box(sz(length, 0.12, width), tex, off=of(0.0, 0.72, 0.0)),
        _box(sz(length - 0.16, 0.10, width - 0.16), tex, off=of(0.0, 0.63, 0.0)),
        _box(sz(0.10, 0.62, 0.10), tex, off=of(-hx, 0.0, -hz)),
        _box(sz(0.10, 0.62, 0.10), tex, off=of(hx, 0.0, -hz)),
        _box(sz(0.10, 0.62, 0.10), tex, off=of(-hx, 0.0, hz)),
        _box(sz(0.10, 0.62, 0.10), tex, off=of(hx, 0.0, hz)),
    ]
    return _static_boxprop(at, boxes, f0=f0, facing=facing, tags=["table", "tableprop"])
