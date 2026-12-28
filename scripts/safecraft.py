#!/usr/bin/env python3
"""
safecraft.py — Safe high-level Stage & Shot builders for weak-model-friendly Minecraft shorts.

Prevents the common 3D failure modes automatically:
  - Enforces open +Z camera corridor (buildings/trees at z <= 3, path at z = 4..7, camera free at z >= 8).
  - Restricts blocks to MC 1.21.10 cube-only SAFE_BLOCKS (bans multipart iron_bars/oak_fence & static bells).
  - Auto-locks camera subject facing=0 when actors turn north (>85 deg) so cameras never enter walls.
  - Auto-adds arrival exit tags when panning across zones and airborne tags on vertical drops/launches.
  - Auto-lowers SoulFlame/Tether Y offset when actors sit, and replaces floor box cracks with BlockFx+Outlines.
  - Auto-syncs anim/project.json section bounds whenever build_autokey.py writes autokey.json.
"""
from __future__ import annotations

import json
import math
import re
import sys

import director_contract as dc
from pathlib import Path

def _shot_sort_key(sid: str) -> tuple[int, str]:
    m = re.fullmatch(r"(\d+)([A-Za-z_]*)", str(sid).strip())
    return (int(m.group(1)), m.group(2) or "") if m else (10**9, str(sid))


# --------------------------------------------------------------------------- Film #4 core prop & cinema helpers
def make_box(cx: float, ybot: float, cz: float, w: float, h: float, d: float,
             color: str | None = None, tex: str | None = None) -> dict:
    """One blockProp box. `ybot` is the BOTTOM of the box; `cx`/`cz` offset from prop root."""
    out: dict = {
        "size": [round(float(w), 3), round(float(h), 3), round(float(d), 3)],
        "off": [round(float(cx), 3), round(float(ybot), 3), round(float(cz), 3)],
    }
    if tex:
        out["tex"] = tex
    else:
        out["color"] = color or "#cccccc"
    return out


def make_block_prop(boxes: list[dict], at: tuple[float, float, float] | list[float] = (0.0, 0.0, 0.0),
                    keys: list[dict] | None = None, shadow: bool = False,
                    tags: list[str] | None = None, yaw_mode: str | None = None) -> dict:
    """Build a raw.blockProps entry (physical board, crown, stall pile, sign frame)."""
    d: dict = {
        "path": keys or [{"f": 0, "at": [round(float(v), 3) for v in at]}],
        "boxes": boxes,
        "shadow": shadow,
    }
    if tags:
        d["tags"] = list(tags)
    if yaw_mode is not None:
        if yaw_mode not in ("three", "mc"):
            raise ValueError(f"make_block_prop: invalid yaw_mode={yaw_mode!r} (expected 'three' or 'mc')")
        d["yawMode"] = yaw_mode
    return d


def make_giant_billboard(at: tuple[float, float, float] | list[float], text: str,
                         *, face: str = "+z", width: float = 4.6, height: float = 2.6,
                         standing: bool = True, color: str = "#1c120a") -> tuple[dict, dict]:
    """Competitor-scale giant wooden billboard (`1351: NO PAY RISES` readability on mobile 9:16!).
    Returns `(block_prop_dict, text_dict)` — add to `raw['blockProps']` and `raw['texts']`."""
    w = max(2.8, float(width))
    h = max(1.6, float(height))
    bx, by, bz = float(at[0]), float(at[1]), float(at[2])
    boxes = [{"size": [round(w, 3), round(h, 3), 0.14], "off": [0.0, 0.0, 0.0], "tex": "block/oak_planks"}]
    if standing:
        post_x = round(w * 0.36, 3)
        boxes.append({"size": [0.22, round(by + 0.2, 3), 0.22], "off": [-post_x, -round(by + 0.2, 3), -0.02], "tex": "block/spruce_planks"})
        boxes.append({"size": [0.22, round(by + 0.2, 3), 0.22], "off": [post_x, -round(by + 0.2, 3), -0.02], "tex": "block/spruce_planks"})
    bp = make_block_prop(boxes, keys=[{"f": 0, "at": [round(bx, 3), round(by, 3), round(bz, 3)], "facing": 0.0, "rot": [0, 0, 0]}], shadow=True, tags=["giant_billboard"])
    eps = 0.12
    tx = {
        "at": [
            round(bx + (eps if face == "+x" else -eps if face == "-x" else 0.0), 3),
            round(by + h * 0.5, 3),
            round(bz + (eps if face == "+z" else -eps if face == "-z" else 0.0), 3),
        ],
        "face": face,
        "text": str(text),
        "color": color,
        "scale": round(min(2.0, max(1.0, w * 0.34)), 2),
    }
    return bp, tx


def flashback_grade(f0: int = 0, f1: int = 75, amt: float = 1.0) -> list[list[float]]:
    """Sepia/warm chapter-break color grade (`raw.flashback`) matching viral flashback contrast shifts."""
    a = max(0.0, min(1.0, float(amt)))
    f_in = int(f0) + 4
    f_out = max(f_in + 1, int(f1) - 4)
    return [[int(f0), 0.0], [f_in, a], [f_out, a], [int(f1), 0.0]]


def hook_punch_cut(subject, alt_subject, *, cut_f: int = 28,
                   shot_a: str = "macro_spectacle", shot_b: str = "low_angle",
                   az_a: float = -18.0, az_b: float = 16.0) -> list[dict]:
    """Punchy 2-beat Shot 01 `sub_shots` so Frame 0 hits hard immediately (`feudalism` 0-3s hook pace!)."""
    return [
        sub_shot(shot_a, subject, 0, int(cut_f), azimuth=az_a, azimuth_to=az_a * 0.4, elevation=18.0 if shot_a in ("high_angle", "macro_spectacle") else 6.0, fov=54.0, fov_to=48.0),
        sub_shot(shot_b, alt_subject, int(cut_f), "end", azimuth=az_b, azimuth_to=az_b * 0.3, elevation=-2.0 if shot_b in ("low_angle", "hero") else 4.0, fov=44.0, fov_to=39.0),
    ]


def make_sign_board(at: tuple[float, float, float] | list[float], facing: float = 0.0,
                    standing: bool = False,
                    width: float = 1.0, height: float = 0.5,
                    tags: tuple[str, ...] | list[str] = ("sign_board",)) -> dict:
    """Vanilla-style Minecraft oak sign board (uses real `block/oak_planks` texture — no dark AI bezel!).
    Pass `standing=True` to include a grounded oak post, or keep `standing=False` for a wall-mounted sign."""
    w = max(0.9, float(width))
    h = max(0.45, float(height))
    boxes = [
        {"size": [round(w, 3), round(h, 3), 0.08], "off": [0.0, round(0.0, 3), 0.0], "tex": "block/oak_planks"},
    ]
    if standing:
        boxes.append({"size": [0.12, 0.72, 0.12], "off": [0.0, -0.72, -0.01], "tex": "block/spruce_planks"})
    keys = [{"f": 0, "at": [round(float(v), 3) for v in at], "facing": float(facing), "rot": [0, 0, 0]}]
    return make_block_prop(boxes, keys=keys, shadow=True, tags=list(tags))


def make_boom(at: tuple[float, float, float] | list[float], f: int,
              *, mob: str | None = None, fuse: int = 45,
              cells: list[list[int]] | None = None,
              power: float = 7.0, size: float = 1.25, smoke: int = 42,
              flash: int = 2, shake: list[float] | bool | None = None,
              water: bool = False) -> dict:
    """Real Minecraft creeper/TNT explosion (`raw.booms` → `Boom.tsx` + `tester.html`!):
    Drives creeper swell + alternating white emissive flash during `[f - fuse, f)`,
    hides the detonating mob at `f`, triggers 2-frame white blast flash, damped shake,
    and rolling smoke/water-splash puffs. For a pure hiss/fuse buildup shot with no blast yet,
    set `f` past the shot end (e.g. `f=78`, `fuse=68`)."""
    d: dict = {
        "f": int(f),
        "at": [round(float(v), 3) for v in at],
        "fuse": int(fuse),
        "power": float(power),
        "size": float(size),
        "smoke": int(smoke),
        "flash": int(flash),
    }
    if mob:
        d["mob"] = str(mob)
    if cells:
        d["cells"] = [[int(c[0]), int(c[1]), int(c[2])] for c in cells]
    if shake is not None:
        d["shake"] = shake
    if water:
        d["water"] = True
    return d


def make_crown_prop(at: tuple[float, float, float] | list[float] = (0.0, 0.0, 0.0),
                    keys: list[dict] | None = None,
                    tags: tuple[str, ...] | list[str] = ("crown",)) -> dict:
    """Film #4 3D golden crown prop (attach/key above a villager/player head)."""
    gold = "#facc15"
    trim = "#d97706"
    gem = "#ef4444"
    boxes = [
        make_box(0.0, 0.0, 0.0, 0.56, 0.12, 0.56, trim),
        make_box(0.0, 0.12, 0.0, 0.54, 0.08, 0.54, gold),
        make_box(-0.20, 0.20, 0.20, 0.12, 0.18, 0.10, gold),
        make_box(0.0, 0.20, 0.20, 0.12, 0.24, 0.10, gold),
        make_box(0.20, 0.20, 0.20, 0.12, 0.18, 0.10, gold),
        make_box(0.0, 0.12, 0.28, 0.10, 0.10, 0.04, gem),
    ]
    return make_block_prop(boxes, at=at, keys=keys, shadow=False, tags=list(tags))


def glyph_line(text: str, cx: float, y: float, z: float, scale: float, color: str,
               *, f: int = 0, to: int | None = None, gap: float | None = None) -> list[dict]:
    """Single-character `worldMarks` sprites so the square text canvas never clips (Film #4 craft)."""
    n = len(text)
    g = gap if gap is not None else round(scale * 1.12, 3)
    out: list[dict] = []
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        x = cx + (i - (n - 1) / 2.0) * g
        m: dict = {"at": [round(x, 3), round(y, 3), round(z, 3)], "text": ch, "color": color, "scale": scale, "from": f}
        if to is not None:
            m["to"] = to
        out.append(m)
    return out


def item_rain_burst(item: str = "emerald", center: tuple[float, float, float] | list[float] = (0.0, 5.5, 0.0),
                    *, count: int = 12, spread: float = 2.8, f: int = 0,
                    stagger: int = 2, land_y: float = 0.25) -> list[dict]:
    """Explainer/ServerLore Frame-0 item rain (`raw.items`) — e.g. emeralds literally falling from the sky!"""
    cx, cy, cz = float(center[0]), float(center[1]), float(center[2])
    out: list[dict] = []
    n = max(1, int(count))
    for i in range(n):
        ang = (2.0 * math.pi * i) / n
        r = spread * (0.35 + 0.65 * ((i % 3) / 2.0))
        dx, dz = round(math.cos(ang) * r, 2), round(math.sin(ang) * r, 2)
        out.append({
            "item": item,
            "from": [round(cx + dx, 2), round(cy + (i % 4) * 0.45, 2), round(cz + dz, 2)],
            "land": [round(cx + dx, 2), float(land_y), round(cz + dz, 2)],
            "f": int(f + i * stagger),
            "toss": 1,
        })
    return out


def chat_bubble(actor_at: tuple[float, float, float] | list[float], text: str,
                *, f: int = 0, color: str = "#fef3c7", y_off: float = 2.55,
                scale: float = 0.65) -> dict:
    """Overhead short player speech/chat tag (`raw.worldMarks`) matching ServerLore hits."""
    return {
        "at": [float(actor_at[0]), round(float(actor_at[1]) + float(y_off), 2), float(actor_at[2])],
        "text": str(text),
        "color": color,
        "scale": float(scale),
        "from": int(f),
    }


def crowd_pack(origin: list[float] | tuple[float, float, float], count: int = 8, *,
               cols: int = 4, spacing: float = 1.6, travel: tuple[float, float, float] = (0.0, 0.0, 6.0),
               start: int = 0, speed: float = 0.055, prefix: str = "extra",
               look: str | list[float] | None = None) -> dict[str, dict]:
    """One-line synchronized marching/charging mob formation (matches 10-30 mob competitor scale!)."""
    out: dict[str, dict] = {}
    ox, oy, oz = float(origin[0]), float(origin[1]), float(origin[2])
    tx, ty, tz = float(travel[0]), float(travel[1]), float(travel[2])
    c = max(1, int(cols))
    for i in range(max(1, int(count))):
        r, col = divmod(i, c)
        dx = (col - (c - 1) * 0.5) * spacing
        dz = -r * spacing
        p0 = [round(ox + dx, 2), round(oy, 2), round(oz + dz, 2)]
        p1 = [round(p0[0] + tx, 2), round(p0[1] + ty, 2), round(p0[2] + tz, 2)]
        spec: dict = {"walk": {"via": [p0, p1], "start": start, "speed": speed}}
        if look is not None:
            spec["look"] = look
        out[f"{prefix}{i + 1}"] = spec
    return out


def sub_shot(shot: str, subject, start: int | str, end: int | str | None = None,
             azimuth: float = 0.0, elevation: float = 6.0, fov: float = 46.0,
             azimuth_to: float | None = None, elevation_to: float | None = None,
             fov_to: float | None = None, *, cut: bool = True,
             move: str | None = None, blur: bool = False, ease: str | None = None,
             roll: float | None = None, roll_to: float | None = None) -> dict:
    """One-line multi-beat sub-shot definition matching Film #4, Flower & 75k competitor `cam.shots`."""
    d: dict = {"shot": shot, "subject": subject, "start": start, "azimuth": azimuth, "elevation": elevation, "fov": fov}
    if end is not None:
        d["end"] = end
    if azimuth_to is not None:
        d["azimuthTo"] = azimuth_to
    if elevation_to is not None:
        d["elevationTo"] = elevation_to
    if fov_to is not None:
        d["fovTo"] = fov_to
    if move is not None:
        d["move"] = move
    elif cut:
        d["move"] = "cut"
    else:
        d["blend"] = 0
    if blur:
        d["blur"] = True
    if ease is not None:
        d["ease"] = ease
    if roll is not None:
        d["roll"] = roll
    if roll_to is not None:
        d["rollTo"] = roll_to
    return d


WEAR_DEFAULT_SLOTS: dict[str, str] = {
    "glasses": "eyes",
    "sunglasses": "eyes",
    "crown": "hat",
    "sun_hat": "hat",
    "cap": "hat",
    "beanie": "hat",
    "top_hat": "hat",
    "headphones": "hat",
    "beard": "chin",
    "mustache": "chin",
    "necklace": "neck",
    "bow": "neck",
    "scarf": "neck",
}

NON_DRAWABLE_CONTAINER_ITEMS: frozenset[str] = frozenset({
    "chest", "trapped_chest", "ender_chest", "shulker_box",
})


def _load_non_drawable_items() -> frozenset[str]:
    """Load Minecraft special-renderer items (no sprite, no block model -> PROP_NOT_DRAWABLE in mc-stage)."""
    fallback = {
        "air", "shield", "chest", "trapped_chest", "ender_chest", "shulker_box",
        "decorated_pot", "conduit", "big_dripleaf", "small_dripleaf",
        "player_head", "creeper_head", "skeleton_skull", "wither_skeleton_skull",
        "zombie_head", "piglin_head", "dragon_head",
        "white_banner", "red_banner", "blue_banner", "black_banner",
        "white_bed", "red_bed", "blue_bed", "black_bed",
    }
    manifest = Path(__file__).resolve().parents[1] / "mc-assets" / "manifest.json"
    if not manifest.is_file():
        return frozenset(fallback)
    try:
        items = json.loads(manifest.read_text(encoding="utf-8")).get("items") or {}
        found = {k for k, v in items.items() if isinstance(v, dict) and not v.get("blockModel") and not v.get("layers")}
        return frozenset(found | fallback)
    except Exception:
        return frozenset(fallback)


NON_DRAWABLE_ITEMS: frozenset[str] = _load_non_drawable_items()

ACT_ALIASES: dict[str, str] = {
    "lying": "bed",
}

SHIELD_REMOTION_TEX = "entity/shield/shield_base_nopattern"


def _ensure_shield_remotion_act(
    acts: dict,
    actor: str,
    f: int | str = 0,
    to: int | str | None = None,
    block: bool = False,
) -> None:
    """Guarantee Remotion renders a real 3D off-hand shield (Mob.tsx reads acts hold/block, NOT raw.held)."""
    lst = acts.setdefault(actor, [])
    if any(
        isinstance(a, dict)
        and (
            a.get("kind") in ("block", "clank")
            or (a.get("kind") == "hold" and "shield" in str(a.get("item") or "").lower())
        )
        for a in lst
    ):
        return
    if isinstance(f, (int, float)) and isinstance(to, (int, float)):
        span = max(4, int(to) - int(f))
    else:
        span = 9999
    if block:
        lst.append({"kind": "block", "side": "l", "f": f, "len": span})
    else:
        lst.append({"kind": "hold", "item": SHIELD_REMOTION_TEX, "side": "l", "f": f, "len": span})


def hold_item(actor: str, item: str, *, f: int = 0, to: int | None = None,
              prop_id: str | None = None) -> dict:
    """One-line bone-locked hand item spec for `add_shot(props=[hold_item(...)])`.
    Auto-syncs into `raw.held[actor]` so BOTH Tester HTML and Remotion lock it to the hand.
    Special-renderer items like `shield` are automatically stripped from `props` and routed
    into `raw.held` (+ Remotion off-hand shield act) so `mc-stage` never crashes with `PROP_NOT_DRAWABLE`."""
    safe_item = re.sub(r"[^a-z0-9]+", "-", str(item).strip().lower()).strip("-")
    safe_actor = re.sub(r"[^a-z0-9]+", "-", str(actor).strip().lower()).strip("-")
    d: dict = {
        "id": prop_id or f"held-{safe_actor}-{safe_item}",
        "item": str(item).strip().lower(),
        "heldBy": actor,
        "_hold_f": f,
    }
    if to is not None:
        d["_hold_to"] = to
    return d


def shield_equip(actor: str, f: int = 0, *, to: int | None = None, block: bool = False) -> dict:
    """Equip a real 3D off-hand shield on `actor` safely (never crashes `mc-stage`!).
    Pass inside `props=[shield_equip('leo')]`. `ShotBuilder.add_shot` auto-routes `'shield'`
    into `raw.held[actor]` (for Tester HTML + `SHIELD_NOT_HELD`) AND adds the Remotion
    `acts[actor]` `hold`/`block` entry for `entity/shield/shield_base_nopattern`."""
    spec = hold_item(actor, "shield", f=f, to=to)
    if block:
        spec["_shield_block"] = True
    return spec


def dig_action(
    actor: str,
    at: tuple[float, float, float] | list[float],
    f: int = 16,
    item: str = "iron_shovel",
    *,
    n: int = 14,
    length: int = 18,
    colors: tuple[str, ...] | list[str] = ("#7c5536", "#5c3d24", "#4ade80"),
    cause: str = "dig_dirt",
) -> dict:
    """One-line digging bundle (shovel/pickaxe in hand + `mine` swing + dirt `raw.bursts`).
    Returns `{'props', 'acts', 'raw'}` ready to merge into `sb.add_shot(...)`."""
    pt = [round(float(v), 3) for v in at]
    f_i = max(0, int(f))
    it = str(item).strip().lower()
    return {
        "props": [hold_item(actor, it)],
        "acts": {actor: [{"kind": "mine", "f": max(0, f_i - 4), "len": int(length), "target": pt}]},
        "raw": {
            "held": {actor: [{"f": 0, "item": it}]},
            "bursts": [{"f": f_i, "at": pt, "n": int(n), "colors": list(colors), "cause": str(cause)}],
        },
    }


def pour_water_action(
    actor: str,
    from_pt: tuple[float, float, float] | list[float],
    land_pt: tuple[float, float, float] | list[float],
    f: int = 24,
    *,
    f1: int | None = None,
    item: str = "water_bucket",
    n: int = 18,
    cells: list[list[int]] | None = None,
    cause: str = "water_pour",
) -> dict:
    """One-line water-pour bundle (`water_bucket` + reach + `raw.pours` stream + splash `raw.bursts`).
    Matches `src/minecraft/Build.tsx` `PourSpec` and Tester HTML splash particles."""
    fp = [round(float(v), 3) for v in from_pt]
    lp = [round(float(v), 3) for v in land_pt]
    f0_i = max(0, int(f))
    f1_i = int(f1) if f1 is not None else f0_i + 20
    it = str(item).strip().lower()
    pour_cells = (
        [[int(c) for c in row] for row in cells]
        if cells is not None
        else [[math.floor(lp[0]), math.floor(lp[1]), math.floor(lp[2]), f0_i + 3]]
    )
    return {
        "props": [hold_item(actor, it)],
        "acts": {actor: [{"kind": "reach", "f": max(0, f0_i - 6), "len": 16, "target": lp}]},
        "raw": {
            "held": {actor: [{"f": 0, "item": it}]},
            "pours": [{"from": fp, "to": lp, "f0": f0_i, "f1": f1_i, "cells": pour_cells, "kind": "water"}],
            "bursts": [{"f": f0_i + 4, "at": lp, "n": int(n), "colors": ["#e0f2fe", "#7dd3fc", "#38bdf8"], "cause": str(cause)}],
        },
    }


def blink_squint(mode: str = "squint_shut", *, f: int = 0, end_f: int = 74) -> list[list[float]]:
    """Return feathered `raw.eyelids` `[frame, 0..1]` keys (0=open, 1=shut).
    Modes: `'squint_shut'` (close tight for blast/sleep), `'blink_open'` (flutter awake),
    `'full_blink'` (single natural blink starting at `f`)."""
    f0 = max(0, int(f))
    ef = max(f0 + 26, int(end_f))
    if mode == "squint_shut":
        if f0 == 0:
            return [[0, 0.0], [min(18, ef - 12), 0.0], [min(32, ef - 4), 0.96], [ef, 0.98]]
        return [[0, 0.0], [f0, 0.0], [min(f0 + 14, ef - 2), 0.96], [ef, 0.98]]
    if mode == "blink_open":
        if f0 == 0:
            return [[0, 0.98], [min(14, ef - 30), 0.96], [min(28, ef - 18), 0.12], [min(38, ef - 10), 0.55], [min(50, ef - 2), 0.0], [ef, 0.0]]
        return [[0, 0.98], [f0, 0.96], [min(f0 + 14, ef - 14), 0.12], [min(f0 + 24, ef - 8), 0.55], [min(f0 + 36, ef - 1), 0.0], [ef, 0.0]]
    if mode == "full_blink":
        return [[f0, 0.0], [f0 + 8, 0.96], [f0 + 16, 0.96], [f0 + 26, 0.0]]
    raise ValueError(
        f"Unknown blink_squint mode '{mode}'. Use 'squint_shut', 'blink_open', or 'full_blink'."
    )


def sleep_zzz(
    actor: str,
    at: tuple[float, float, float] | list[float],
    f: int = 0,
    *,
    color: str = "#93c5fd",
    scale: float = 0.82,
    to: int | None = None,
    pose: str = "headDrop",
    y_off: float = 2.9,
) -> dict:
    """One-line sleeping gag bundle (drooping/resting pose + floating `'ZZZ'` `worldMarks`).
    `at` is the actor's feet `[x, y, z]`; `'ZZZ'` floats at `y + y_off`."""
    pt = [round(float(at[0]), 3), round(float(at[1]) + float(y_off), 3), round(float(at[2]), 3)]
    f_i = max(0, int(f))
    mark: dict = {"at": pt, "text": "ZZZ", "color": str(color), "scale": float(scale), "from": f_i}
    if to is not None:
        mark["to"] = int(to)
    norm_pose = ACT_ALIASES.get(str(pose), str(pose))
    return {
        "acts": {actor: [{"kind": norm_pose, "f": f_i, "len": 9999}]},
        "raw": {"worldMarks": [mark]},
    }


def creeper_wade(
    points: list[list[float] | tuple[float, ...] | str],
    speed: float = 0.055,
    *,
    start: int | str = 0,
    water_y: float = -0.55,
    facing: float | None = None,
    look=None,
    **extra,
) -> dict:
    """Build a wading creeper `figs[id]` entry (`y = -0.55` + `wading = True` on every waypoint).
    Prevents `WATER_WALKING_ACTOR` Jesus-walking automatically."""
    wy = round(float(water_y), 3)
    via: list = []
    for p in points:
        if isinstance(p, str):
            via.append(p)
        else:
            via.append([round(float(p[0]), 3), wy, round(float(p[2]), 3)])
    if facing is None and len(via) >= 2 and isinstance(via[-1], list) and isinstance(via[-2], list):
        dx = float(via[-1][0]) - float(via[-2][0])
        dz = float(via[-1][2]) - float(via[-2][2])
        if abs(dx) > 1e-4 or abs(dz) > 1e-4:
            facing = round(-math.degrees(math.atan2(dx, dz)), 1)
    out: dict = {
        "walk": {"via": via, "start": start, "speed": float(speed)},
        "wading": True,
    }
    if facing is not None:
        out["facing"] = float(facing)
    if look is not None:
        out["look"] = look
    out.update(extra)
    return out


def wear_accessory(kind_or_item: str, slot: str | None = None, *,
                   color: str | None = None, scale: float | None = None,
                   offset: tuple[float, float, float] | list[float] | None = None,
                   rot: tuple[float, float, float] | list[float] | None = None) -> dict:
    """One-line bone-locked accessory spec (goes inside `cast[id]['wear']`).
    Built-in kinds: glasses, sunglasses, crown, beard, mustache, sun_hat, cap, beanie,
    top_hat, headphones, necklace, bow, scarf. Any other string attaches a Minecraft item sprite."""
    key = str(kind_or_item).strip().lower()
    if key in WEAR_DEFAULT_SLOTS:
        spec: dict = {"kind": key, "slot": slot or WEAR_DEFAULT_SLOTS[key]}
    else:
        spec = {"item": key, "slot": slot or "hat"}
    if color:
        spec["color"] = str(color)
    if scale is not None:
        spec["scale"] = float(scale)
    if offset is not None:
        spec["offset"] = [round(float(v), 3) for v in offset]
    if rot is not None:
        spec["rot"] = [round(float(v), 3) for v in rot]
    return spec


# --------------------------------------------------------------------------- Turnkey Anime Studio Helpers
SIT_HIP_DROP_M = 0.625   # matches src/minecraft/mobs/acts.ts:349 (thigh underside rests at root_y + 0.0)
KNEEL_HIP_DROP_M = 0.348 # matches src/minecraft/mobs/acts.ts:1043 (knee & foot rest at root_y + 0.0)

_DEFAULT_CHILD_SKINS: tuple[str, ...] = (
    "wide/explainer_sam",
    "wide/explainer_maya",
    "wide/server_friend_a",
    "wide/server_friend_c",
    "wide/itt_girl",
    "wide/itt_kid",
)


def _yaw_to(frm: list[float] | tuple[float, ...], to: list[float] | tuple[float, ...]) -> float:
    """Engine yaw facing from `frm` toward `to` (+Z=0, +X=-90, -X=+90)."""
    dx, dz = float(to[0]) - float(frm[0]), float(to[2]) - float(frm[2])
    if abs(dx) < 1e-4 and abs(dz) < 1e-4:
        return 0.0
    return round(-math.degrees(math.atan2(dx, dz)), 1)


def _walk_total_dist(points: list) -> float:
    dist = 0.0
    prev: list[float] | None = None
    for p in points:
        if isinstance(p, (list, tuple)) and len(p) >= 3:
            cur = [float(p[0]), float(p[1]), float(p[2])]
            if prev is not None:
                dist += math.hypot(cur[0] - prev[0], cur[2] - prev[2])
            prev = cur
    return dist


def walk_path(
    points: list[list[float] | tuple[float, ...] | str],
    *,
    start: int | str = 0,
    speed: float = 0.075,
    facing: float | None = None,
    look=None,
    gait: str | None = None,
    allow_treadmill: bool = False,
    **extra,
) -> dict:
    """Build a continuous `figs[id]` walking spec with automatic heading yaw & arrival idle (`stopF`).

    Prevents trailing walk-in-place and absurdly slow treadmill drifts by validating displacement
    (`>= 0.25m`) and speed (`>= 0.025`) unless `allow_treadmill=True`, and writing `walk.stopF`
    plus `walk.autoIdle = True` so runtime settles legs cleanly to idle upon arrival.
    """
    via = [p if isinstance(p, str) else [round(float(p[0]), 3), round(float(p[1]), 3), round(float(p[2]), 3)] for p in points]
    num_pts = [p for p in via if isinstance(p, list) and len(p) >= 3]
    total_dist = _walk_total_dist(via)
    spd = float(speed)
    if not allow_treadmill:
        if spd < 0.025:
            raise ValueError(
                f"walk_path: speed={spd} is below 0.025 (causes slow walk-in-place treadmill). "
                "Use speed >= 0.045 (typical walk: 0.075, run: 0.135) or pass allow_treadmill=True."
            )
        if len(num_pts) >= 2 and total_dist < 0.25:
            # Auto-settle to stationary idle (NO `walk` key -> zero walk-in-place, safe for beatkit same-spot calls!)
            stay_pt = num_pts[-1]
            print(
                f"[safecraft WARN] walk_path: displacement {total_dist:.2f}m < 0.25m — "
                "emitting stationary idle pose (no walk gait) to prevent walk-in-place."
            )
            idle_out: dict = {"at": stay_pt}
            if facing is not None:
                idle_out["facing"] = float(facing)
            elif len(num_pts) >= 2:
                idle_out["facing"] = _yaw_to(num_pts[0], num_pts[-1])
            if look is not None:
                idle_out["look"] = look
            idle_out.update(extra)
            return idle_out
    if facing is None and len(via) >= 2 and isinstance(via[-1], list) and isinstance(via[-2], list):
        facing = _yaw_to(via[-2], via[-1])
    if look is not None and facing is not None and isinstance(look, (list, tuple)) and len(look) >= 3 and via and isinstance(via[0], list):
        if math.hypot(float(look[0]) - float(via[0][0]), float(look[2]) - float(via[0][2])) >= 0.8:
            want_yaw = _yaw_to(via[0], list(look))
            if abs(((want_yaw - float(facing) + 180.0) % 360.0) - 180.0) > 125.0:
                look = None
    walk_obj: dict = {"via": via, "start": start, "speed": round(spd, 4), "autoIdle": True}
    if isinstance(start, (int, float)) and not isinstance(start, bool) and total_dist > 0 and spd > 0:
        walk_obj["stopF"] = int(start) + max(1, math.ceil(total_dist / spd))
    out: dict = {"walk": walk_obj}
    if facing is not None:
        out["facing"] = float(facing)
    if look is not None:
        out["look"] = look
    if gait:
        out["gait"] = gait
    if allow_treadmill:
        out["allow_treadmill"] = True
    out.update(extra)
    return out


def run_path(
    points: list[list[float] | tuple[float, ...] | str],
    *,
    start: int | str = 0,
    speed: float = 0.135,
    facing: float | None = None,
    look=None,
    allow_treadmill: bool = False,
    **extra,
) -> dict:
    """Build a sprinting (`gait='run'`) `figs[id]` path with automatic heading yaw & arrival idle (`stopF`)."""
    return walk_path(points, start=start, speed=speed, facing=facing, look=look, gait="run", allow_treadmill=allow_treadmill, **extra)


def _measure_5x7(text: str) -> tuple[int, int]:
    """Exact 5x7 font pixel units matching `src/minecraft/fxCommon.ts::layoutText`."""
    lines = [l.strip().split() for l in str(text).upper().split("\n")]
    if not lines:
        return 1, 7
    line_ws = [sum(len(w) * 6 - 1 for w in ws) + max(0, len(ws) - 1) * 3 for ws in lines]
    w_units = max(1, *line_ws)
    h_units = len(lines) * 7 + max(0, len(lines) - 1) * 3
    return w_units, h_units


def _wrap_for_lines(words: list[str], target_chars: int) -> list[str]:
    lines: list[str] = []
    cur = ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= target_chars:
            cur = f"{cur} {w}"
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def fit_block_text(
    text: str,
    at: tuple[float, float, float] | list[float],
    *,
    face: str = "+z",
    panel_w: float = 2.6,
    panel_h: float = 1.4,
    color: str = "#f8fafc",
    mode: str = "painted",
    glow: str | None = None,
    max_h: float = 0.28,
    min_h: float = 0.08,
    pad_w: float = 0.84,
    pad_h: float = 0.76,
    appear: int | None = None,
) -> dict:
    """Auto-wrap and size a `raw.texts` BlockText spec so it NEVER clips its backing TV/sign panel.

    Uses the exact 5x7 pixel font geometry from `src/minecraft/fxCommon.ts::layoutText`.
    """
    usable_w = max(0.3, float(panel_w) * float(pad_w))
    usable_h = max(0.2, float(panel_h) * float(pad_h))
    cleaned = re.sub(r"[^\x20-\x7e\n]", "", str(text)).upper().strip() or " "
    candidates: list[str] = [cleaned]
    flat_words = [w for w in re.split(r"\s+", cleaned.replace("\n", " ")) if w]
    if flat_words:
        total_chars = sum(len(w) for w in flat_words) + max(0, len(flat_words) - 1)
        for n_lines in range(1, min(6, len(flat_words)) + 1):
            t_chars = max(1, math.ceil(total_chars / n_lines))
            for slack in (0, 2, 4):
                wrapped = "\n".join(_wrap_for_lines(flat_words, t_chars + slack))
                if wrapped not in candidates:
                    candidates.append(wrapped)

    best_text = cleaned
    best_h = 0.0
    for cand in candidates:
        wu, hu = _measure_5x7(cand)
        fit_h = min(float(max_h), (usable_w / wu) * 7.0, (usable_h / hu) * 7.0)
        if fit_h > best_h:
            best_h = fit_h
            best_text = cand

    # Guarantee even a single unbroken mega-word never overflows panel width/height.
    wu, hu = _measure_5x7(best_text)
    if best_h < float(min_h) and any(len(w) > 10 for w in flat_words):
        chunk = max(6, int(math.floor((usable_w / (float(min_h) / 7.0) + 1) / 6.0)))
        sliced_lines: list[str] = []
        for w in flat_words:
            for i in range(0, len(w), chunk):
                sliced_lines.append(w[i : i + chunk])
        cand = "\n".join(sliced_lines)
        c_wu, c_hu = _measure_5x7(cand)
        c_h = min(float(max_h), (usable_w / c_wu) * 7.0, (usable_h / c_hu) * 7.0)
        if c_h >= best_h:
            best_text, best_h, wu, hu = cand, c_h, c_wu, c_hu

    final_h = round(max(0.03, min(float(max_h), (usable_w / wu) * 7.0, (usable_h / hu) * 7.0)), 3)
    out: dict = {
        "at": [round(float(v), 3) for v in at],
        "face": str(face),
        "text": best_text,
        "height": final_h,
        "mode": str(mode),
        "color": str(color),
        "maxWidth": round(float(panel_w), 3),
        "maxHeight": round(float(panel_h), 3),
        "pad": round(min(float(pad_w), float(pad_h)), 2),
    }
    if glow:
        out["glow"] = str(glow)
    if appear is not None:
        out["appear"] = int(appear)
    return out


def sit_on_seat(
    actor: str,
    seat_at: tuple[float, float, float] | list[float],
    *,
    seat_y: float = 0.61,
    floor_y: float = 0.0,
    facing: float = 0.0,
    look=None,
    f: int = 0,
    length: int = 9999,
    table_at: tuple[float, float, float] | list[float] | None = None,
    table_half_d: float = 0.46,
    min_table_clear: float = 0.80,
    seat_forward_off: float = 0.14,
    expr: str | None = None,
) -> dict:
    """Seat an actor flush on a chair/bench/slab surface with exact `acts.ts` grounding math.

    In `src/minecraft/mobs/acts.ts:349`, `sitPose` lowers the hip pivot by 0.625m so the thigh
    underside sits at `root_y + 0.0`. Therefore `root_y = max(floor_y, seat_y)` seats the actor
    cleanly ON the seat without submerging inside chairs or floors. When `table_at` is provided,
    the actor is automatically pushed back to maintain >= `min_table_clear` clearance.
    """
    sy = round(max(float(floor_y), float(seat_y)), 3)
    fc = float(facing)
    rad = math.radians(fc)
    fwd_x, fwd_z = -math.sin(rad), math.cos(rad)
    px = float(seat_at[0]) + fwd_x * float(seat_forward_off)
    pz = float(seat_at[2]) + fwd_z * float(seat_forward_off)
    clearance: float | None = None
    if table_at is not None:
        tx, tz = float(table_at[0]), float(table_at[2])
        dx, dz = px - tx, pz - tz
        dist = math.hypot(dx, dz)
        req = max(float(min_table_clear), float(table_half_d) + 0.34)
        if dist < req:
            if dist < 1e-4:
                ax, az = -fwd_x, -fwd_z
            else:
                ax, az = dx / dist, dz / dist
            push = req - dist
            px += ax * push
            pz += az * push
            dist = req
        clearance = round(dist, 3)
    fig: dict = {"at": [round(px, 3), sy, round(pz, 3)], "facing": round(fc, 1)}
    if look is not None:
        fig["look"] = look
    act_list: list[dict] = [{"kind": "sit", "f": int(f), "len": int(length)}]
    if expr:
        act_list.append({"kind": "expr", "f": int(f), "expr": str(expr)})
    return {
        "fig": fig,
        "acts": {str(actor): act_list},
        "y": sy,
        "seat_y": round(float(seat_y), 3),
        "floor_y": round(float(floor_y), 3),
        "table_clearance_m": clearance,
        "tags": [f"grounded_seat:{actor}"],
    }


def kneel_grounded(
    actor: str,
    at: tuple[float, float, float] | list[float],
    *,
    floor_y: float = 0.0,
    facing: float = 0.0,
    look=None,
    f: int = 0,
    length: int = 48,
    expr: str | None = None,
    wipe_tears: bool = False,
) -> dict:
    """Kneel an actor flush on `floor_y` using exact `acts.ts` knee/foot grounding math.

    In `src/minecraft/mobs/acts.ts:1043`, `kneel` drops hips by ~0.348m so the left knee and
    right foot rest at `root_y + 0.0`. Submerged `at[1] < floor_y` is clamped up to `floor_y`.
    """
    gy = round(max(float(floor_y), float(at[1])), 3)
    fig: dict = {"at": [round(float(at[0]), 3), gy, round(float(at[2]), 3)], "facing": round(float(facing), 1)}
    if look is not None:
        fig["look"] = look
    act_list: list[dict] = [{"kind": "kneel", "f": int(f), "len": int(length)}]
    if wipe_tears:
        act_list.append({"kind": "wipeBrow", "f": int(f) + 6, "len": max(14, min(28, int(length) - 6))})
        expr = expr or "cry"
    if expr:
        act_list.append({"kind": "expr", "f": int(f), "expr": str(expr)})
    return {
        "fig": fig,
        "acts": {str(actor): act_list},
        "y": gy,
        "floor_y": round(float(floor_y), 3),
        "tags": [f"grounded_kneel:{actor}"],
    }


def living_room_with_tv(
    *,
    stage: "Stage | None" = None,
    cx: int = 0,
    z0: int = -5,
    w: int = 12,
    d: int = 8,
    h: int = 5,
    headline: str = "BREAKING NEWS\nWORLD IMPACT",
    wall_block: str = "oak_planks",
    floor_block: str = "oak_planks",
    trim_block: str = "spruce_planks",
    rug_block: str = "red_wool",
    rug_accent: str = "white_wool",
    sky: str = "day",
    tv_w: float = 3.2,
    tv_h: float = 1.85,
    stand_h: float = 0.78,
    with_sofa: bool = True,
    with_window: bool = True,
    text_color: str = "#f8fafc",
) -> dict:
    """Complete indoor living room prefab: wood floor, rug inlay, walls, warm lighting, voxel TV stand,
    voxel TV bezel/screen, auto-wrapped non-clipping `BlockText` news headline, and sofa seats.

    Never places bare floating news text on grass or brick walls.
    """
    st = stage if stage is not None else Stage(sky=sky, fog_near=18, fog_far=52)
    x0 = int(cx) - int(w) // 2
    x1 = x0 + int(w) - 1
    z1 = int(z0) + int(d) - 1
    if stage is None:
        st.add_interior_subfloor(x0 - 6, z0 - 6, x1 + 6, z1 + 10)
    # Warm wood floor + perimeter trim + recessed rug inlay flush at y=-1 (zero walk collision!)
    st.fill(x0, -1, z0, x1, -1, z1 + 3, floor_block)
    st.fill(x0, -1, z0, x0, -1, z1 + 3, trim_block)
    st.fill(x1, -1, z0, x1, -1, z1 + 3, trim_block)
    st.fill(x0 + 2, -1, z0 + 2, x1 - 2, -1, z0 + 5, rug_block)
    if x1 - x0 >= 6:
        st.fill(x0 + 3, -1, z0 + 3, x1 - 3, -1, z0 + 4, rug_accent)
    # Back, left, right walls with corner posts (open +Z camera corridor!)
    st.fill(x0, 0, z0, x1, h - 1, z0, wall_block)
    st.fill(x0, 0, z0, x0, h - 1, z1 - 1, wall_block)
    st.fill(x1, 0, z0, x1, h - 1, z1 - 1, wall_block)
    for px in (x0, x1):
        for pz in (z0, z1 - 1):
            st.fill(px, 0, pz, px, h, pz, "dark_oak_log")
    # Partial ceiling over back 5 rows so cameras never clip ceiling blocks
    st.fill(x0, h, z0, x1, h, z0 + 4, trim_block)
    st.set(x0 + 2, h - 1, z0 + 2, "lantern_hang")
    st.set(x1 - 2, h - 1, z0 + 2, "lantern_hang")
    # Warm side table lamp (away from camera path) + bookshelves + optional window
    st.set(x0 + 1, 0, z0 + 1, "bookshelf")
    st.set(x0 + 1, 1, z0 + 1, "potted_poppy")
    st.set(x1 - 1, 0, z0 + 1, "oak_planks")
    st.set(x1 - 1, 1, z0 + 1, "lantern")
    if with_window:
        st.fill(x0, 1, z0 + 3, x0, 2, z0 + 4, "glass")
    # East-wall doorway alcove for enter_from_offscreen
    st.fill(x1, 0, z0 + 4, x1, 1, z0 + 4, "air")

    # Textured voxel TV stand/cabinet grounded at y=0.0
    tv_cx = float(cx) + 0.5
    tv_z = float(z0) + 1.15
    stand_w = round(max(2.6, float(tv_w) + 0.45), 3)
    stand_d = 0.78
    sh = round(float(stand_h), 3)
    stand_boxes = [
        {"size": [stand_w, 0.10, stand_d], "off": [0.0, sh - 0.10, 0.0], "tex": "block/oak_planks", "uv": [3, 1]},
        {"size": [round(stand_w - 0.24, 3), round(sh - 0.24, 3), round(stand_d - 0.12, 3)], "off": [0.0, 0.14, 0.0], "tex": "block/spruce_planks", "uv": [3, 1]},
        {"size": [0.14, 0.14, 0.14], "off": [round(-stand_w * 0.42, 3), 0.0, 0.24], "tex": "block/dark_oak_planks"},
        {"size": [0.14, 0.14, 0.14], "off": [round(stand_w * 0.42, 3), 0.0, 0.24], "tex": "block/dark_oak_planks"},
        {"size": [0.14, 0.14, 0.14], "off": [round(-stand_w * 0.42, 3), 0.0, -0.24], "tex": "block/dark_oak_planks"},
        {"size": [0.14, 0.14, 0.14], "off": [round(stand_w * 0.42, 3), 0.0, -0.24], "tex": "block/dark_oak_planks"},
    ]
    tv_stand_bp = make_block_prop(
        stand_boxes,
        keys=[{"f": 0, "at": [round(tv_cx, 3), 0.0, round(tv_z, 3)], "facing": 0.0}],
        shadow=True,
        tags=["tv_stand", "table", "furniture", "custom_prop"],
        yaw_mode="mc",
    )

    # Textured voxel TV bezel + glowing recessed screen seated flush on TV stand
    tw = round(max(2.0, float(tv_w)), 3)
    th = round(max(1.2, float(tv_h)), 3)
    border = 0.14
    inner_w = round(tw - border * 2.0, 3)
    inner_h = round(th - border * 2.0, 3)
    tv_base_y = round(sh + 0.08, 3)
    tv_boxes = [
        # TV base foot & neck
        {"size": [0.95, 0.06, 0.34], "off": [0.0, -0.08, 0.0], "tex": "block/gray_concrete"},
        {"size": [0.24, 0.12, 0.16], "off": [0.0, -0.02, -0.04], "tex": "block/gray_concrete"},
        # Rear obsidian housing + cyan glowing screen face
        {"size": [tw, th, 0.14], "off": [0.0, 0.0, -0.04], "tex": "block/obsidian", "uv": [3, 2]},
        {"size": [inner_w, inner_h, 0.05], "off": [0.0, border, 0.05], "tex": "block/cyan_concrete", "uv": [2, 1]},
        # Four black_concrete bezel rails framing screen
        {"size": [tw, border, 0.09], "off": [0.0, th - border, 0.07], "tex": "block/black_concrete"},
        {"size": [tw, border, 0.09], "off": [0.0, 0.0, 0.07], "tex": "block/black_concrete"},
        {"size": [border, inner_h, 0.09], "off": [round(-(tw * 0.5 - border * 0.5), 3), border, 0.07], "tex": "block/black_concrete"},
        {"size": [border, inner_h, 0.09], "off": [round(tw * 0.5 - border * 0.5, 3), border, 0.07], "tex": "block/black_concrete"},
    ]
    tv_bp = make_block_prop(
        tv_boxes,
        keys=[{"f": 0, "at": [round(tv_cx, 3), tv_base_y, round(tv_z, 3)], "facing": 0.0}],
        shadow=True,
        tags=["tv", "tv_screen", "custom_prop"],
        yaw_mode="mc",
    )

    screen_center = [round(tv_cx, 3), round(tv_base_y + border + inner_h * 0.5, 3), round(tv_z + 0.10, 3)]
    tv_text = fit_block_text(
        headline,
        screen_center,
        face="+z",
        panel_w=inner_w,
        panel_h=inner_h,
        color=text_color,
        mode="painted",
        glow="#bae6fd",
    )

    block_props: list[dict] = [tv_stand_bp, tv_bp]
    seat_y = 0.52
    spots: dict[str, list[float]] = {
        "room_center": [round(tv_cx, 3), 0.0, round(tv_z + 3.2, 3)],
        "stand_left": [round(tv_cx - 2.1, 3), 0.0, round(tv_z + 2.3, 3)],
        "stand_right": [round(tv_cx + 2.1, 3), 0.0, round(tv_z + 2.3, 3)],
        "tv_stand_at": [round(tv_cx, 3), 0.0, round(tv_z, 3)],
        "tv_at": screen_center,
        "tv_face": [round(tv_cx, 3), round(screen_center[1], 3), round(tv_z + 0.14, 3)],
        "door_entry": [round(float(x1) - 0.5, 3), 0.0, round(float(z0) + 4.5, 3)],
        "door_outside": [round(float(x1) + 1.8, 3), 0.0, round(float(z0) + 4.5, 3)],
        "window": [round(float(x0) + 0.5, 3), 1.4, round(float(z0) + 4.0, 3)],
    }

    if with_sofa:
        # 3/4 side armchairs/sofa facing the TV so +Z cameras see BOTH seated faces AND the TV screen!
        for side_key, sx, s_fc in (("sofa_left", tv_cx - 2.8, -125.0), ("sofa_right", tv_cx + 2.8, 125.0)):
            sz_pos = round(tv_z + 2.55, 3)
            sofa_boxes = [
                {"size": [1.10, 0.36, 0.72], "off": [0.0, 0.16, 0.0], "tex": "block/white_wool", "color": "#b91c1c", "uv": [2, 1]},
                {"size": [1.10, 0.16, 0.72], "off": [0.0, 0.0, 0.0], "tex": "block/dark_oak_planks", "uv": [2, 1]},
                {"size": [1.10, 0.62, 0.16], "off": [0.0, 0.36, -0.32], "tex": "block/white_wool", "color": "#991b1b"},
                {"size": [0.16, 0.44, 0.72], "off": [-0.52, 0.16, 0.0], "tex": "block/dark_oak_planks"},
                {"size": [0.16, 0.44, 0.72], "off": [0.52, 0.16, 0.0], "tex": "block/dark_oak_planks"},
            ]
            block_props.append(
                make_block_prop(
                    sofa_boxes,
                    keys=[{"f": 0, "at": [round(sx, 3), 0.0, sz_pos], "facing": s_fc}],
                    shadow=True,
                    tags=["sofa", "couch", "chair", "furniture", "custom_prop"],
                    yaw_mode="mc",
                )
            )
            spots[side_key] = [round(sx, 3), seat_y, sz_pos]

    return {
        "stage": st,
        "spots": spots,
        "blockProps": block_props,
        "texts": [tv_text],
        "tags": ["room_interior", "tv_scene"],
        "tv_at": screen_center,
        "tv_face": "+z",
        "tv_screen_size": [inner_w, inner_h],
        "seat_y": seat_y,
        "floor_y": 0.0,
        "room_bounds": [x0, x1, int(z0), z1],
    }


def look_and_reveal_shot(
    actor: str,
    actor_at: tuple[float, float, float] | list[float],
    target_at: tuple[float, float, float] | list[float],
    *,
    cut_f: int = 28,
    mode: str = "tilt_up",
    target_prop: str | None = None,
    target_h: float = 2.0,
    target_span: float | None = None,
    sky_reveal: bool | None = None,
    actor_look_act: str | None = None,
    beat1_az: float = -26.0,
    beat1_el: float = 4.0,
    beat2_az: float = 0.0,
    beat2_fov: float = 48.0,
    expr: str = "shock",
    extra_figs: dict | None = None,
    dur: int = 72,
) -> dict:
    """2-beat gaze-driven shot helper: Beat 1 actor looks toward target; Beat 2 camera reveals target.

    Modes:
      - `'tilt_up'`: smooth upward/target tilt from Beat 1 into target framing
      - `'pov'`: hard cut from actor gaze direction straight onto `target_at`
      - `'reverse'`: reverse-angle framing revealing `target_at`
      - `'cut_to_target'`: crisp direct cut to `target_at`
    """
    valid_modes = ("tilt_up", "pov", "reverse", "cut_to_target")
    if mode not in valid_modes:
        raise ValueError(f"look_and_reveal_shot: invalid mode '{mode}'. Use one of {valid_modes}.")
    aa = [round(float(v), 3) for v in actor_at]
    ta = [round(float(v), 3) for v in target_at]
    fc = _yaw_to(aa, ta)
    dx, dy, dz = ta[0] - aa[0], ta[1] - (aa[1] + 1.5), ta[2] - aa[2]
    horiz = max(0.5, math.hypot(dx, dz))
    elev_to = round(max(-25.0, min(68.0, math.degrees(math.atan2(dy, horiz)))), 1)
    is_sky = bool(sky_reveal) if sky_reveal is not None else (ta[1] > aa[1] + 1.8)
    look_act = actor_look_act or ("lookUp" if is_sky else "doubleTake")
    if look_act not in CANONICAL_ACTS:
        raise ValueError(f"look_and_reveal_shot: unknown actor_look_act '{look_act}'.")

    b1_az = max(-80.0, min(80.0, float(beat1_az)))
    span = round(float(target_span), 2) if target_span is not None else round(max(2.0, float(target_h) * 1.15), 2)
    tgt_subj = {"at": ta, "h": round(float(target_h), 2), "span": span}
    cf = max(12, int(cut_f))
    if mode == "tilt_up":
        b2 = sub_shot(
            "tilt_up",
            tgt_subj,
            cf,
            "end",
            azimuth=float(beat2_az),
            azimuth_to=float(beat2_az) + 4.0,
            elevation=float(beat1_el),
            elevation_to=elev_to,
            fov=float(beat2_fov),
            fov_to=max(36.0, float(beat2_fov) - 5.0),
            cut=False,
            move="orbit",
            ease="cubicOut",
        )
    else:
        az2 = float(beat2_az) if (mode != "reverse" or float(beat2_az) != 0.0) else 18.0
        b2 = sub_shot(
            "prop_closeup" if target_prop else "wide",
            tgt_subj,
            cf,
            "end",
            azimuth=az2,
            elevation=elev_to,
            fov=float(beat2_fov),
            cut=True,
            ease="cubicOut",
        )
    b1 = sub_shot(
        "three_quarter",
        str(actor),
        0,
        cf,
        azimuth=b1_az,
        azimuth_to=round(b1_az * 0.65, 1),
        elevation=float(beat1_el),
        fov=44.0,
        fov_to=40.0,
        cut=False,
    )
    figs: dict[str, dict] = {str(actor): {"at": aa, "facing": fc, "look": ta}}
    if extra_figs:
        figs.update(extra_figs)
    acts: dict[str, list[dict]] = {
        str(actor): [
            {"kind": look_act, "f": 0, "len": max(cf + 8, 28)},
            {"kind": "expr", "f": 2, "expr": str(expr)},
        ]
    }
    tags: list[str] = ["gaze_reveal"]
    if target_prop:
        tp_slug = re.sub(r"[^a-z0-9_-]+", "_", str(target_prop).strip().lower()).strip("_")
        tags.append(f"looking_at_prop:{tp_slug}")
        tags.append(f"target_prop:{tp_slug}")
    if is_sky:
        tags.append("sky_reveal")
    if mode == "pov":
        tags.append("pov_reveal")
    return {
        "sub_shots": [b1, b2],
        "cam_shots": [b1, b2],
        "figs": figs,
        "acts": acts,
        "raw": {"dur": int(dur), "tags": list(tags)},
        "tags": tags,
        "target_at": ta,
        "looking_at": target_prop or ta,
    }


def enter_from_offscreen(
    actor: str,
    from_pt: tuple[float, float, float] | list[float],
    to_pt: tuple[float, float, float] | list[float],
    *,
    enter_f: int = 8,
    speed: float = 0.095,
    via: list[list[float] | tuple[float, ...]] | None = None,
    arrive_facing: float | None = None,
    look_at=None,
    gait: str | None = None,
    then_act: str | dict | None = None,
    seat_y: float | None = None,
    floor_y: float = 0.0,
    table_at: tuple[float, float, float] | list[float] | None = None,
    door_at: tuple[int, int, int] | list[int] | list[float] | None = None,
    door_hinge: str = "-x",
    door_opens: str = "+z",
    expr: str | None = None,
    end_f: int = 90,
) -> dict:
    """Enter an actor cleanly from offscreen/door/stairs (absent before `enter_f`, idle on arrival).

    Emits `keys` (never `walk` + `keys` together, since `autokey.py` ignores `keys` if `walk` exists):
      - hidden=True from frame 0 through `enter_f - 1` (zero mid-frame spawn pops!)
      - smooth walk/run gait ONLY during `[enter_f, arrive_f)`
      - zero `gait` key from `arrive_f` onward (zero trailing walk-in-place!)
      - optional `then_act`: `'sit'`, `'kneel'`, any canonical act string, or an act dict
    """
    pts = [[round(float(v), 3) for v in from_pt]]
    for wp in (via or []):
        pts.append([round(float(v), 3) for v in wp])
    pts.append([round(float(v), 3) for v in to_pt])
    total_dist = _walk_total_dist(pts)
    spd = float(speed)
    if total_dist < 0.25:
        raise ValueError(f"enter_from_offscreen: path distance {total_dist:.2f}m < 0.25m (no real entrance).")
    if spd < 0.025:
        raise ValueError(f"enter_from_offscreen: speed={spd} < 0.025 (causes slow walk-in-place).")
    ef = max(0, int(enter_f))
    eff_gait = str(gait or ("run" if spd >= 0.12 else "walk"))
    p0 = pts[0]
    p_end = list(pts[-1])
    start_yaw = _yaw_to(pts[0], pts[1])
    end_yaw = float(arrive_facing) if arrive_facing is not None else _yaw_to(pts[-2], pts[-1])
    keys: list[dict] = []
    if ef > 0:
        keys.append({"f": 0, "at": p0, "facing": start_yaw, "hidden": True})
        if ef >= 2:
            keys.append({"f": ef - 1, "at": p0, "facing": start_yaw, "hidden": True})
    acc_f = ef
    keys.append({"f": acc_f, "at": p0, "facing": start_yaw, "hidden": False, "gait": eff_gait})
    for i in range(1, len(pts)):
        seg_d = math.hypot(pts[i][0] - pts[i - 1][0], pts[i][2] - pts[i - 1][2])
        seg_len = max(1, math.ceil(seg_d / spd))
        acc_f += seg_len
        seg_yaw = _yaw_to(pts[i - 1], pts[i])
        if i < len(pts) - 1:
            keys.append({"f": acc_f, "at": pts[i], "facing": seg_yaw, "hidden": False, "gait": eff_gait})
    arrive_f = acc_f
    tags: list[str] = [f"offscreen_entry:{actor}"]
    act_list: list[dict] = []
    if then_act == "sit":
        grounded = sit_on_seat(
            actor,
            p_end,
            seat_y=float(seat_y if seat_y is not None else 0.52),
            floor_y=float(floor_y),
            facing=end_yaw,
            look=look_at,
            f=arrive_f + 2,
            length=max(24, int(end_f) - arrive_f),
            table_at=table_at,
            expr=expr,
        )
        p_end = grounded["fig"]["at"]
        act_list.extend(grounded["acts"][str(actor)])
        tags.extend(grounded["tags"])
    elif then_act == "kneel":
        grounded = kneel_grounded(
            actor,
            p_end,
            floor_y=float(floor_y),
            facing=end_yaw,
            look=look_at,
            f=arrive_f + 2,
            length=max(24, int(end_f) - arrive_f),
            expr=expr,
        )
        p_end = grounded["fig"]["at"]
        act_list.extend(grounded["acts"][str(actor)])
        tags.extend(grounded["tags"])
    elif isinstance(then_act, dict):
        ad = dict(then_act)
        ad.setdefault("f", arrive_f + 2)
        act_list.append(ad)
    elif isinstance(then_act, str) and then_act:
        act_list.append({"kind": ACT_ALIASES.get(then_act, then_act), "f": arrive_f + 2, "len": max(18, int(end_f) - arrive_f)})
    if expr and not any(a.get("kind") == "expr" for a in act_list):
        act_list.append({"kind": "expr", "f": arrive_f, "expr": str(expr)})

    # Arrival key keeps `gait` so autokey `_strip_stationary_gait` won't strip `run` when 0.12 <= speed < 0.17;
    # tail key omits `gait` so limbs settle cleanly to idle upon arrival!
    if then_act == "sit" and p_end[1] > pts[-1][1] + 0.05:
        walk_end_pt = [p_end[0], pts[-1][1], p_end[2]]
        keys.append({"f": arrive_f, "at": walk_end_pt, "facing": round(end_yaw, 1), "hidden": False, "gait": eff_gait})
        keys.append({"f": arrive_f + 2, "at": p_end, "facing": round(end_yaw, 1), "hidden": False})
    else:
        keys.append({"f": arrive_f, "at": p_end, "facing": round(end_yaw, 1), "hidden": False, "gait": eff_gait})
    tail_f = max(int(end_f), arrive_f + 4)
    keys.append({"f": tail_f, "at": p_end, "facing": round(end_yaw, 1), "hidden": False})

    fig: dict = {"at": p0, "facing": start_yaw, "keys": keys}
    if look_at is not None:
        fig["look"] = look_at
    raw_out: dict = {"tags": list(tags)}
    if door_at is not None:
        dc_pt = [int(math.floor(float(door_at[0]))), int(math.floor(float(door_at[1]))), int(math.floor(float(door_at[2])))]
        raw_out["doors"] = [{
            "at": dc_pt,
            "hinge": str(door_hinge),
            "opens": str(door_opens),
            "open": [[0, 0], [max(1, ef - 2), 0], [ef + 2, 1.0], [tail_f, 1.0]],
        }]
    return {
        "fig": fig,
        "acts": {str(actor): act_list},
        "raw": raw_out,
        "arrive_f": arrive_f,
        "tags": tags,
    }


def phone_call_chat(
    actor: str,
    actor_at: tuple[float, float, float] | list[float],
    text: str,
    *,
    sender: str = "Mom",
    facing: float = 0.0,
    f: int = 0,
    to_f: int = 75,
    msg_f: int = 6,
    type_len: int | None = 18,
    sender_color: str = "#ffd84d",
    text_color: str = "#ffffff",
    bottom_pct: float = 24.0,
    hand: str = "r",
    speak: bool = True,
    expr: str = "worried",
    scale: float = 1.0,
) -> dict:
    """Attach a custom voxel smartphone via `blockProps[].attach`, aim actor head/eyes AT the phone
    (NOT the camera!), and emit an in-game Minecraft `chatHud` message UI."""
    s = float(scale)
    fc = float(facing)
    rad = math.radians(fc)
    fwd_x, fwd_z = -math.sin(rad), math.cos(rad)
    right_x, right_z = -math.cos(rad), -math.sin(rad)
    side_sign = 1.0 if str(hand).lower().startswith("r") else -1.0
    # World-space offset from actor feet matching Itw04Fx.tsx:317 (`attPos + off`)
    off_x = round(fwd_x * 0.44 + right_x * 0.18 * side_sign, 3)
    off_y = round(1.16, 3)
    off_z = round(fwd_z * 0.44 + right_z * 0.18 * side_sign, 3)
    phone_at = [round(float(actor_at[0]) + off_x, 3), round(float(actor_at[1]) + off_y, 3), round(float(actor_at[2]) + off_z, 3)]
    boxes = [
        {"size": [round(0.18 * s, 3), round(0.32 * s, 3), round(0.04 * s, 3)], "off": [0.0, 0.0, 0.0], "tex": "block/black_concrete"},
        {"size": [round(0.14 * s, 3), round(0.26 * s, 3), round(0.02 * s, 3)], "off": [0.0, round(0.03 * s, 3), round(0.02 * s, 3)], "tex": "block/light_blue_concrete"},
        {"size": [round(0.06 * s, 3), round(0.02 * s, 3), round(0.02 * s, 3)], "off": [0.0, round(0.29 * s, 3), round(0.02 * s, 3)], "tex": "block/gray_concrete"},
    ]
    phone_bp: dict = {
        "path": [{"f": int(f), "at": phone_at, "facing": round(fc + 180.0, 1), "rot": [-18, 0, 0]}],
        "boxes": boxes,
        "attach": [{"who": str(actor), "f0": int(f), "f1": int(to_f), "off": [round(-0.18 * side_sign, 3), off_y, 0.44], "local": True}],
        "f0": int(f),
        "f1": int(to_f),
        "shadow": False,
        "yawMode": "mc",
        "tags": ["phone", "smartphone", "custom_prop"],
    }
    line_obj: dict = {"f": int(msg_f), "sender": str(sender), "senderColor": str(sender_color), "text": str(text), "color": str(text_color)}
    if type_len is not None:
        line_obj["typeLen"] = int(type_len)
    chat_hud: dict = {"lines": [line_obj], "from": int(f), "to": int(to_f), "bottomPct": float(bottom_pct)}
    act_list: list[dict] = [{"kind": "hold", "item": "phone", "side": "r" if side_sign > 0 else "l", "f": int(f), "len": max(12, int(to_f) - int(f))}]
    if speak:
        act_list.append({"kind": "talk", "f": max(int(f), int(msg_f)), "len": max(16, int(to_f) - max(int(f), int(msg_f)))})
    if expr:
        act_list.append({"kind": "expr", "f": int(f), "expr": str(expr)})
    tags = ["phone_call", "looking_at_prop:phone", "target_prop:phone"]
    return {
        "blockProps": [phone_bp],
        "chatHud": chat_hud,
        "acts": {str(actor): act_list},
        "look": phone_at,
        "phone_at": phone_at,
        "tags": tags,
    }


def travel_transition(
    actor_or_actors: str | list[str] | tuple[str, ...],
    from_pt: tuple[float, float, float] | list[float],
    to_pt: tuple[float, float, float] | list[float],
    *,
    from_set: str = "",
    to_set: str = "",
    mode: str = "walk_bridge",
    start_f: int = 0,
    speed: float = 0.11,
    dur: int = 60,
    time_jump: str | None = None,
    whip_dir: str = "h",
    facing: float | None = None,
) -> dict:
    """Point A -> B movement bridge or cut transition between locations (prevents magic teleportation)."""
    valid_modes = ("walk_bridge", "fade_cut", "whip_cut")
    if mode not in valid_modes:
        raise ValueError(f"travel_transition: invalid mode '{mode}'. Use one of {valid_modes}.")
    actors = [actor_or_actors] if isinstance(actor_or_actors, str) else [str(a) for a in actor_or_actors]
    if not actors:
        raise ValueError("travel_transition: pass at least one actor id.")
    fp = [round(float(v), 3) for v in from_pt]
    tp = [round(float(v), 3) for v in to_pt]
    route_tag = f"travel_bridge:{from_set}->{to_set}" if (from_set or to_set) else "travel_bridge"
    tags: list[str] = ["travel_bridge", route_tag] if route_tag != "travel_bridge" else ["travel_bridge"]
    if time_jump:
        tags.append("time_skip")
        tags.append(f"time_skip:{re.sub(r'[^a-z0-9_-]+', '_', str(time_jump).lower()).strip('_')}")
    figs: dict[str, dict] = {}
    acts: dict[str, list[dict]] = {}
    raw_out: dict = {"dur": int(dur), "tags": tags}
    if mode == "walk_bridge":
        dx, dz = tp[0] - fp[0], tp[2] - fp[2]
        hl = max(1e-4, math.hypot(dx, dz))
        px_u, pz_u = -dz / hl, dx / hl
        for idx, aid in enumerate(actors):
            lat = (idx - (len(actors) - 1) * 0.5) * 0.95
            p0 = [round(fp[0] + px_u * lat, 3), fp[1], round(fp[2] + pz_u * lat, 3)]
            p1 = [round(tp[0] + px_u * lat, 3), tp[1], round(tp[2] + pz_u * lat, 3)]
            figs[aid] = walk_path([p0, p1], start=int(start_f), speed=float(speed), facing=facing)
            acts[aid] = [{"kind": "expr", "f": int(start_f), "expr": "determined"}]
        return {"figs": figs, "acts": acts, "raw": raw_out, "cut": False, "tags": tags}
    if mode == "fade_cut":
        d_i = max(24, int(dur))
        raw_out["dur"] = d_i
        raw_out["fadeBlack"] = [[max(0, d_i - 10), 0.0], [d_i, 1.0]]
    else:
        if whip_dir not in ("h", "v"):
            raise ValueError(f"travel_transition: whip_dir must be 'h' or 'v' (got '{whip_dir}').")
        raw_out["whip"] = [{"f": max(0, int(dur) - 8), "len": 8, "dir": whip_dir, "amt": 1.0}]
    end_fc = float(facing) if facing is not None else _yaw_to(fp, tp)
    for idx, aid in enumerate(actors):
        lat = (idx - (len(actors) - 1) * 0.5) * 0.95
        figs[aid] = {"at": [round(tp[0] + lat, 3), tp[1], tp[2]], "facing": end_fc}
    return {"figs": figs, "acts": acts, "raw": raw_out, "cut": True, "tags": tags}


def _resolve_skin_png(skin_ref: str, skin_dir: Path | None = None) -> Path | None:
    root = Path(__file__).resolve().parents[1]
    clean = str(skin_ref or "").strip().removeprefix("skins/").removesuffix(".png")
    if not clean:
        return None
    bases = ([Path(skin_dir)] if skin_dir else []) + [
        root / "assets" / "skins",
        root / "mc-assets" / "custom" / "skins",
    ]
    for base in bases:
        p = base / f"{clean}.png"
        if p.is_file():
            return p
    return None


def _compare_skin_pngs(path_a: Path, path_b: Path) -> tuple[float, float, float, float] | None:
    """Return `(rgb_mean_diff, alpha_iou, luma_corr, grad_corr)` matching `common_sense.py`."""
    try:
        from PIL import Image
    except Exception:
        return None
    a = Image.open(path_a).convert("RGBA")
    b = Image.open(path_b).convert("RGBA")
    if a.size != b.size:
        b = b.resize(a.size)
    w, h = a.size
    pa = list(a.getdata())
    pb = list(b.getdata())
    rgb_sum = 0.0
    vis_n = 0
    inter = 0
    union = 0
    la_all: list[float] = []
    lb_all: list[float] = []
    la_both: list[float] = []
    lb_both: list[float] = []
    for (ra, gaa, ba, aa), (rb, gbb, bb, ab) in zip(pa, pb):
        la = 0.299 * ra + 0.587 * gaa + 0.114 * ba
        lb = 0.299 * rb + 0.587 * gbb + 0.114 * bb
        la_all.append(la)
        lb_all.append(lb)
        oa = aa > 128
        ob = ab > 128
        if oa or ob:
            union += 1
        if oa and ob:
            inter += 1
            vis_n += 1
            rgb_sum += (abs(ra - rb) + abs(gaa - gbb) + abs(ba - bb)) / 3.0
            la_both.append(la)
            lb_both.append(lb)
    if vis_n == 0:
        return None

    def _pearson(xs: list[float], ys: list[float]) -> float:
        n = len(xs)
        if n < 2:
            return 0.0
        mx = sum(xs) / n
        my = sum(ys) / n
        vx = sum((x - mx) ** 2 for x in xs)
        vy = sum((y - my) ** 2 for y in ys)
        if vx <= n or vy <= n:
            return 0.0
        return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(vx * vy)

    ga: list[float] = []
    gb: list[float] = []
    for y in range(h):
        row = y * w
        for x in range(w - 1):
            ga.append(abs(la_all[row + x + 1] - la_all[row + x]))
            gb.append(abs(lb_all[row + x + 1] - lb_all[row + x]))
    mean_diff = rgb_sum / vis_n
    alpha_iou = inter / max(1, union)
    corr = _pearson(la_both, lb_both)
    gcorr = _pearson(ga, gb)
    return mean_diff, alpha_iou, corr, gcorr


def _is_cloned_skin_metrics(cmp_res: tuple[float, float, float, float], min_pixel_diff: float = 7.5) -> tuple[bool, str]:
    mdiff, iou, corr, gcorr = cmp_res
    if mdiff < float(min_pixel_diff):
        return True, f"diff={mdiff:.1f}<{min_pixel_diff}"
    if iou >= 0.90 and (corr >= 0.90 or (gcorr >= 0.93 and mdiff < 42.0)):
        return True, f"alpha_iou={iou:.2f}, luma_corr={corr:.2f}, grad_corr={gcorr:.2f}, diff={mdiff:.1f}"
    return False, ""


def distinct_cast_check(
    cast: dict,
    *,
    skin_dir: Path | None = None,
    check_pixels: bool = True,
    raise_on_error: bool = True,
    min_pixel_diff: float = 7.5,
) -> list[str]:
    """Validate that distinct player characters use distinct skins (no baby mini-parent clones or lazy recolors).

    Opt out per character ONLY when intentionally identical via `"allowClone": True`.
    """
    issues: list[str] = []
    players: list[tuple[str, dict, str]] = []
    for cid, cfg in (cast or {}).items():
        if not isinstance(cfg, dict) or cfg.get("mob", "player") != "player":
            continue
        if cfg.get("allowClone") is True:
            continue
        skin = str(cfg.get("skin") or "").strip()
        if not skin:
            issues.append(f"Cast '{cid}': player entry is missing 'skin'.")
            continue
        players.append((str(cid), cfg, skin))

    import common_sense as _cs
    for i in range(len(players)):
        id_a, cfg_a, skin_a = players[i]
        stem_a = Path(skin_a).stem.lower()
        is_kid_a = bool(cfg_a.get("baby")) or float(cfg_a.get("scale") or 1.0) < 0.85
        for j in range(i + 1, len(players)):
            id_b, cfg_b, skin_b = players[j]
            stem_b = Path(skin_b).stem.lower()
            is_kid_b = bool(cfg_b.get("baby")) or float(cfg_b.get("scale") or 1.0) < 0.85
            if _cs._same_char_alt(id_a, cfg_a, id_b, cfg_b):
                continue
            if skin_a == skin_b:
                if is_kid_a != is_kid_b:
                    issues.append(
                        f"MINI_PARENT_CLONE: '{id_a}' and '{id_b}' share identical skin '{skin_a}' with one scaled as baby/child! "
                        "Use assign_child_skin(...) for a distinct child skin."
                    )
                else:
                    issues.append(
                        f"DUPLICATE_SKIN: '{id_a}' and '{id_b}' share identical skin '{skin_a}'. "
                        "Assign distinct skins or set allowClone=True if intentional twins."
                    )
                continue
            if is_kid_a != is_kid_b and (
                stem_a.startswith(stem_b + "_") or stem_a.startswith(stem_b + "-")
                or stem_b.startswith(stem_a + "_") or stem_b.startswith(stem_a + "-")
            ):
                issues.append(
                    f"MINI_PARENT_CLONE: child '{id_a if is_kid_a else id_b}' uses derived parent skin "
                    f"('{skin_a}' vs '{skin_b}'). Use assign_child_skin(...) for a distinct child outfit!"
                )
                continue
            if check_pixels:
                pa = _resolve_skin_png(skin_a, skin_dir)
                pb = _resolve_skin_png(skin_b, skin_dir)
                if pa and pb:
                    cmp_res = _compare_skin_pngs(pa, pb)
                    if cmp_res is not None:
                        is_dup, reason = _is_cloned_skin_metrics(cmp_res, min_pixel_diff=min_pixel_diff)
                        if is_dup:
                            label = "DUPLICATE_SKIN_PIXELS" if reason.startswith("diff=") else "LAZY_RECOLOR_CLONE"
                            issues.append(
                                f"{label}: '{id_a}' ({skin_a}) and '{id_b}' ({skin_b}) match too closely "
                                f"({reason}). Pick or generate a distinct skin & outfit!"
                            )
    if issues and raise_on_error:
        raise ValueError("distinct_cast_check failed:\n  - " + "\n  - ".join(issues))
    return issues


def assign_child_skin(
    child_name: str,
    parent_skins: list[str] | tuple[str, ...] | set[str] | None = None,
    *,
    role: str = "kid",
    exclude_skins: list[str] | tuple[str, ...] | set[str] | None = None,
    cast: dict | None = None,
    seed=None,
    force_unique: bool = False,
    skin_dir: Path | None = None,
) -> dict:
    """Return a distinct child cast config (never a `baby: True` mini-parent clone or recolored duplicate!)."""
    blocked: set[str] = {str(s).strip() for s in (parent_skins or ()) if s}
    blocked.update(str(s).strip() for s in (exclude_skins or ()) if s)
    if isinstance(cast, dict):
        for cfg in cast.values():
            if isinstance(cfg, dict) and cfg.get("skin"):
                blocked.add(str(cfg["skin"]).strip())
    blocked_stems = {Path(s).stem.lower() for s in blocked}
    parent_pngs = [p for p in (_resolve_skin_png(s, skin_dir) for s in blocked) if p is not None]

    if not force_unique:
        for cand in _DEFAULT_CHILD_SKINS:
            cstem = Path(cand).stem.lower()
            if cand in blocked or cstem in blocked_stems:
                continue
            if any(cstem.startswith(bs + "_") or cstem.startswith(bs + "-") for bs in blocked_stems):
                continue
            cpath = _resolve_skin_png(cand, skin_dir)
            if cpath and parent_pngs:
                too_close = False
                for ppng in parent_pngs:
                    res = _compare_skin_pngs(cpath, ppng)
                    if res is not None and _is_cloned_skin_metrics(res, min_pixel_diff=10.0)[0]:
                        too_close = True
                        break
                if too_close:
                    continue
            return {
                "mob": "player",
                "skin": cand,
                "h": 1.28,
                "scale": 0.72,
                "tag": str(child_name),
            }

    root = Path(__file__).resolve().parents[1]
    tpl_dir = root / "templates"
    if str(tpl_dir) not in sys.path:
        sys.path.insert(0, str(tpl_dir))
    from reusable.character_builder import character
    cfg = character(child_name, role=role, seed=seed)
    cfg["h"] = 1.28
    cfg["scale"] = 0.72
    cfg.pop("baby", None)
    cfg["tag"] = str(child_name)
    return cfg


SAFE_BLOCKS: dict[str, str] = {
    "air": "air",
    "grass_block": "grass_block",
    "dirt": "dirt",
    "dirt_path": "dirt_path",
    "stone": "stone",
    "stone_bricks": "stone_bricks",
    "cobblestone": "cobblestone",
    "mossy_cobblestone": "mossy_cobblestone",
    "deepslate_bricks": "deepslate_bricks",
    "gravel": "gravel",
    "sand": "sand",
    "smooth_stone": "smooth_stone",
    "quartz_block": "quartz_block",
    "black_concrete": "black_concrete",
    "white_concrete": "white_concrete",
    "light_gray_concrete": "light_gray_concrete",
    "cyan_terracotta": "cyan_terracotta",
    "obsidian": "obsidian",
    "gilded_blackstone": "gilded_blackstone",
    "bricks": "bricks",
    "wheat": "wheat[age=7]",
    "farmland": "farmland[moisture=7]",
    "hay_block": "hay_block",
    "poppy": "poppy",
    "dandelion": "dandelion",
    "short_grass": "short_grass",
    "fern": "fern",
    "cauldron": "water_cauldron[level=3]",
    "barrel": "barrel[facing=up,open=false]",
    "anvil": "anvil[facing=south]",
    "iron_block": "iron_block",
    "furnace": "furnace[facing=south,lit=true]",
    "flower_pot": "flower_pot",
    "potted_poppy": "potted_poppy",
    "water": "water",
    "mud": "mud",
    "packed_mud": "packed_mud",
    "coarse_dirt": "coarse_dirt",
    "podzol": "podzol[snowy=false]",
    "dark_oak_log": "dark_oak_log[axis=y]",
    "spruce_leaves": "spruce_leaves",
    "oak_trapdoor": "oak_trapdoor[facing=north,half=top,open=false]",
    "oak_trapdoor_open": "oak_trapdoor[facing=north,half=bottom,open=true]",
    "spruce_trapdoor": "spruce_trapdoor[facing=north,half=top,open=false]",
    "oak_planks": "oak_planks",
    "spruce_planks": "spruce_planks",
    "birch_planks": "birch_planks",
    "dark_oak_planks": "dark_oak_planks",
    "oak_log": "oak_log",
    "spruce_log": "spruce_log",
    "oak_stairs_n": "oak_stairs[facing=north]",
    "oak_stairs_s": "oak_stairs[facing=south]",
    "glass": "glass",
    "light_blue_glass": "light_blue_stained_glass",
    "cyan_glass": "cyan_stained_glass",
    "ice": "packed_ice",
    "cracked_stone": "cracked_stone_bricks",
    "oak_slab_bot": "oak_slab[type=bottom]",
    "stone_slab_bot": "stone_brick_slab[type=bottom]",
    "oak_leaves": "oak_leaves",
    "bookshelf": "bookshelf",
    "diamond_block": "diamond_block",
    "gold_block": "gold_block",
    "emerald_block": "emerald_block",
    "andesite": "andesite",
    "tuff": "tuff",
    "deepslate": "deepslate[axis=y]",
    "cobbled_deepslate": "cobbled_deepslate",
    "polished_deepslate": "polished_deepslate",
    "dripstone_block": "dripstone_block",
    "dripstone_down": "pointed_dripstone[thickness=tip,vertical_direction=down]",
    "moss_block": "moss_block",
    "lava": "lava",
    "coal_ore": "coal_ore",
    "iron_ore": "iron_ore",
    "emerald_ore": "emerald_ore",
    "torch": "torch",
    "lantern": "lantern",
    "lantern_hang": "lantern[hanging=true]",
    "soul_lantern": "soul_lantern[hanging=false]",
    "campfire": "campfire[facing=south,lit=true]",
    "crafting_table": "crafting_table",
    "spruce_stairs_n": "spruce_stairs[facing=north]",
    "spruce_stairs_s": "spruce_stairs[facing=south]",
    "spruce_stairs_e": "spruce_stairs[facing=east]",
    "spruce_stairs_w": "spruce_stairs[facing=west]",
    "oak_stairs_e": "oak_stairs[facing=east]",
    "oak_stairs_w": "oak_stairs[facing=west]",
    "oak_slab_top": "oak_slab[type=top]",
    "dark_oak_slab_top": "dark_oak_slab[type=top]",
    "spruce_slab_bot": "spruce_slab[type=bottom]",
    "lightning_rod": "lightning_rod[facing=up]",
    "end_rod": "end_rod[facing=up]",
    "water_cauldron": "water_cauldron[level=3]",
    "faucet_hook": "tripwire_hook[facing=north,powered=true]",
    "red_wool": "red_wool",
    "white_wool": "white_wool",
    "purple_wool": "purple_wool",
    "yellow_wool": "yellow_wool",
    "light_blue_wool": "light_blue_wool",
    "orange_wool": "orange_wool",
    "lime_wool": "lime_wool",
    "magenta_wool": "magenta_wool",
    "cyan_wool": "cyan_wool",
    "plate_iron": "heavy_weighted_pressure_plate[power=0]",
    "plate_oak": "oak_pressure_plate[powered=false]",
    "red_carpet": "red_carpet",
    "white_carpet": "white_carpet",
    "brown_carpet": "brown_carpet",
    "shroomlight": "shroomlight",
    "lamp_off": "redstone_lamp[lit=false]",
    "lamp_on": "redstone_lamp[lit=true]",
    "magma_block": "magma_block",
    "cake": "cake[bites=0]",
    "oak_door_lower": "oak_door[facing=north,half=lower,hinge=left,open=false]",
    "oak_door_upper": "oak_door[facing=north,half=upper,hinge=left,open=false]",
    "blue_concrete": "blue_concrete",
    "light_blue_concrete": "light_blue_concrete",
    "cyan_concrete": "cyan_concrete",
    "lapis_block": "lapis_block",
    "green_concrete": "green_concrete",
    "lime_concrete": "lime_concrete",
    "green_terracotta": "green_terracotta",
    "brown_terracotta": "brown_terracotta",
    "snow_block": "snow_block",
    "blue_wool": "blue_wool",
    "green_wool": "green_wool",
    "gray_concrete": "gray_concrete",
    "yellow_concrete": "yellow_concrete",
    "red_concrete": "red_concrete",
    "gray_terracotta": "gray_terracotta",
    "light_gray_terracotta": "light_gray_terracotta",
    "white_terracotta": "white_terracotta",
    "polished_andesite": "polished_andesite",
    "sea_lantern": "sea_lantern",
    "gray_glass": "gray_stained_glass",
}

BANNED_BLOCKS = {"iron_bars", "oak_fence", "spruce_fence", "birch_fence", "bell", "stone_brick_wall", "cobblestone_wall"}

CANONICAL_ACTS = {
    "tap", "wave", "talk", "point", "headDrop", "nod", "doubleTake", "shrug", "lift", "reach", "pose",
    "punch", "place", "knock", "press", "idea", "frame", "hipsHands", "armsCrossed", "headGrab", "panicJump",
    "wipeBrow", "brushShoulder", "thumbsUp", "lookCam", "sit", "sigh", "fallBack", "golemSmash", "hit", "bump", "giveUp",
    "spawn", "hurt", "poof", "glowing", "tag", "captain", "phase", "aim", "charge", "fire", "swing", "cast",
    "cross", "bite", "stun", "roar", "hold", "drink", "block", "clank", "bell", "totem", "throw", "bed",
    "sitUp", "jumpOut", "wool", "curl", "kick", "wriggle", "fists", "sneeze", "scream", "armsUp", "carry",
    "careTap", "stomp", "tumble", "peek", "mine", "windup", "rise", "windmill", "fall", "tuck", "lean",
    "snap", "far", "ghost", "strobe", "flap", "wings", "peck", "peckLunge", "land", "patChest", "lookHands",
    "footTest", "shuffle", "twitch", "pump", "palms", "bounce", "sitTap", "lookUp", "fist", "attack",
    "fpDown", "drag", "climb", "scramble", "hang", "balance", "crouchRun", "backWalk", "kneel", "sniff",
    "brushSand", "ride", "charged", "swordUp", "potion", "potionThrow", "present", "headShake",
    "handsBehindBack", "expr", "crouch", "badge", "trip", "duck",
}

CANONICAL_EXPRS = {
    "neutral", "happy", "excited", "sad", "cry", "happy_tears",
    "shock", "worried", "angry", "determined", "scared", "confused",
    "smirk", "blink", "squint", "sleep",
}

EXPR_ALIASES: dict[str, str] = {
    "neutral": "neutral",
    "shock": "shock", "terror": "shock", "dazed": "shock",
    "happy": "happy", "grin": "happy", "smile": "happy", "smile_closed": "happy", "joy": "happy", "relief": "happy", "relief_open": "happy", "smug": "happy", "slygrin": "happy",
    "happy_tears": "happy_tears", "cry_happy": "happy_tears", "tears_of_joy": "happy_tears",
    "sad": "sad", "cry": "sad",
    "angry": "angry", "furious": "angry", "determined": "angry", "stern": "angry",
    "worried": "worried", "nervous": "worried", "fear": "worried", "pained": "worried", "confused": "worried", "skeptic": "worried",
    "excited": "excited", "laugh": "excited", "biggrin": "excited", "aha": "excited", "idea": "excited",
}

TOPIC_CONFIGS: dict[str, dict] = {
    "in-this-town": {
        "shader": "server-shaders",
        "cameraStyle": "in-this-town",
        "captions": {"style": "mc-pixel", "y": 0.60, "size": 1.05, "letterCase": "upper", "motion": "on-beat", "autoColor": True},
        "maxCuts": 3,
        "cast": {
            "hero": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
            "girl": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8},
            "rival": {"mob": "player", "skin": "wide/server_bully", "h": 1.8},
            "friend": {"mob": "player", "skin": "wide/server_friend_c", "h": 1.8},
            "mom": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
            "dad": {"mob": "player", "skin": "wide/mv_hero", "h": 1.8},
            "eld1": {"mob": "villager", "type": "plains", "prof": "librarian"},
            "eld2": {"mob": "villager", "type": "plains", "prof": "farmer"},
            "npc1": {"mob": "villager", "type": "plains", "prof": "butcher"},
            "npc2": {"mob": "villager", "type": "plains", "prof": "cleric"},
        },
    },
    "explainer": {
        "shader": "explainer-clean",
        "cameraStyle": "explainer",
        "captions": {"style": "clean-sans", "y": 0.59, "size": 1.0, "letterCase": "keep", "motion": "on-beat"},
        "maxCuts": 7,
        "cast": {
            "hero": {"mob": "player", "skin": "wide/felint", "h": 1.8},
            "colead": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
            "builder": {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
            "sam": {"mob": "player", "skin": "wide/explainer_sam", "h": 1.8},
            "vil": {"mob": "villager", "type": "plains", "prof": "librarian"},
        },
    },
    "server-lore": {
        "shader": "server-shaders",
        "cameraStyle": "server-lore",
        "captions": {"style": "smp-pixel", "y": 0.575, "size": 0.88, "letterCase": "upper", "accentColor": "#ffd84d", "motion": "on-beat"},
        "maxCuts": 6,
        "cast": {
            "hero": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
            "owner": {"mob": "player", "skin": "wide/server_owner", "h": 1.8},
            "friend": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
            "griefer": {"mob": "player", "skin": "wide/server_griefer", "h": 1.8},
            "mom": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
        },
    },
    "story-time": {
        "shader": "explainer-clean",
        "cameraStyle": "story-time",
        "captions": {"style": "clean-sans", "y": 0.87, "size": 0.68, "letterCase": "keep", "motion": "on-beat"},
        "maxCuts": 12,
        "width": 1920,
        "height": 1080,
        "cast": {
            "hero": {"mob": "player", "skin": "wide/server_hero", "h": 1.8},
            "colead": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
            "rival": {"mob": "player", "skin": "wide/server_bully", "h": 1.8},
            "fan1": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
            "fan2": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8},
        },
    },
    "simulation": {
        "shader": "server-shaders",
        "cameraStyle": "simulation",
        "captions": {"style": "none", "y": 0.9, "size": 0.0, "letterCase": "keep", "motion": "none"},
        "maxCuts": 16,
        "width": 1920,
        "height": 1080,
        "silent": True,
        "cast": {
            "v001": {"mob": "villager", "type": "plains", "prof": "farmer", "tag": "#001"},
            "v002": {"mob": "villager", "type": "plains", "prof": "librarian", "tag": "#002"},
            "v003": {"mob": "villager", "type": "plains", "prof": "butcher", "tag": "#003"},
            "v004": {"mob": "villager", "type": "plains", "prof": "cleric", "tag": "#004"},
            "v005": {"mob": "villager", "type": "plains", "prof": "blacksmith", "tag": "#005"},
            "golem": {"mob": "iron_golem", "h": 2.7},
        },
    },
}

MEME_FACES: tuple[str, ...] = (
    "derp_bandaid",
    "wrinkle_shock",
    "wrinkle_tear",
    "melting_derp",
    "jaw_scream",
    "wojak_grimace",
    "manic_kid",
    "dizzy_grin",
    "blank_stare_o",
)


def meme_face(who: str, face: str, f: int = 0, length: int | None = None) -> dict:
    """Create a 2D snap-swap villager meme/troll face cue (`raw.memeFaces`) for simulation/slapstick videos."""
    if face not in MEME_FACES:
        raise ValueError(f"Unknown meme face '{face}'. Valid: {MEME_FACES}")
    out: dict = {"who": str(who), "face": face, "f": int(f)}
    if length is not None:
        out["len"] = int(length)
    return out


def sim_toast(
    title: str,
    subtitle: str = "",
    kind: str = "advancement",
    f: int = 0,
    to: int = 95,
    icon: str = "emerald",
) -> dict:
    """Create a Minecraft Achievement / Challenge popup toast (`raw.simToasts`) for silent storytelling."""
    if kind not in ("advancement", "goal", "challenge"):
        raise ValueError(f"Invalid sim_toast kind '{kind}'. Use 'advancement', 'goal', or 'challenge'.")
    return {
        "title": str(title),
        "subtitle": str(subtitle),
        "kind": kind,
        "f": int(f),
        "to": int(to),
        "icon": str(icon),
    }


def sim_sidebar(title: str, rows: list[tuple[str, str | int] | list], f: int = 0, to: int = 9999) -> dict:
    """Create a Minecraft scoreboard sidebar counter (`raw.simSidebar`) showing live simulation metrics."""
    clean_rows = [[str(r[0]), str(r[1])] for r in rows]
    return {"title": str(title), "rows": clean_rows, "f": int(f), "to": int(to)}


class Stage:
    """Linear open-+Z Minecraft set builder with automatic collision & palette safety."""

    VALID_SKY_PRESETS = ("day", "sunset", "night", "nether", "cave", "end")

    def __init__(self, sky: str = "day", fog_near: int = 20, fog_far: int = 52,
                 sky_color: str | None = None, fog_color: str | None = None) -> None:
        if sky not in self.VALID_SKY_PRESETS:
            raise ValueError(
                f"Invalid sky preset '{sky}'. Must be one of {self.VALID_SKY_PRESETS} "
                "(use sky='sunset' with sky_color/fog_color for sunrise)."
            )
        self.grid: dict[tuple[int, int, int], str] = {}
        self.sky = sky
        self.fog_near = fog_near
        self.fog_far = fog_far
        self.sky_color = sky_color
        self.fog_color = fog_color

    def _resolve(self, name: str) -> str:
        low = name.split("[")[0].replace("minecraft:", "").strip()
        if low in BANNED_BLOCKS:
            raise ValueError(
                f"Block '{name}' is banned in this framework (causes multipart/STALE errors). "
                "Use 'glass', 'oak_log', or 'gilded_blackstone' instead."
            )
        if name in SAFE_BLOCKS:
            return name
        for key, full in SAFE_BLOCKS.items():
            if full == name:
                return key
        raise ValueError(f"Unknown block '{name}'. Allowed SAFE_BLOCKS: {sorted(SAFE_BLOCKS)}")

    def set(self, x: int, y: int, z: int, block: str) -> None:
        key = self._resolve(block)
        if key == "air":
            self.grid.pop((int(x), int(y), int(z)), None)
        else:
            self.grid[(int(x), int(y), int(z))] = key

    def pop(self, x: int, y: int, z: int) -> None:
        self.grid.pop((int(x), int(y), int(z)), None)

    def fill(self, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int, block: str) -> None:
        key = self._resolve(block)
        xa, xb = sorted((int(x0), int(x1)))
        ya, yb = sorted((int(y0), int(y1)))
        za, zb = sorted((int(z0), int(z1)))
        for y in range(ya, yb + 1):
            for z in range(za, zb + 1):
                for x in range(xa, xb + 1):
                    if key == "air":
                        self.grid.pop((x, y, z), None)
                    else:
                        self.grid[(x, y, z)] = key

    def set_ground(self, x0: int = -60, x1: int = 112, z0: int = -48, z1: int = 48,
                   top: str = "grass_block", path_z: tuple[int, int] = (4, 7),
                   path_block: str = "stone_bricks") -> "Stage":
        self.fill(x0, -2, z0, x1, -2, z1, "dirt")
        self.fill(x0, -1, z0, x1, -1, z1, top)
        if path_z:
            self.fill(x0 + 4, -1, path_z[0], x1 - 4, -1, path_z[1], path_block)
        return self

    def add_interior_subfloor(
        self,
        x0: int,
        z0: int,
        x1: int,
        z1: int,
        *,
        subfloor: str = "cobblestone",
        collar_block: str = "stone",
        collar: int = 4,
    ) -> "Stage":
        """Lay solid y=-2 ground subfloor + outer y=-1 perimeter collar so backdropLand.ts never injects grass hills into rooms."""
        xa, xb = sorted((int(x0), int(x1)))
        za, zb = sorted((int(z0), int(z1)))
        if collar > 0:
            self.fill(xa - collar, -1, za - collar, xb + collar, -1, zb + collar, collar_block)
        self.fill(xa, -2, za, xb, -2, zb, subfloor)
        return self

    def add_trees(self, xs: list[int] | tuple[int, ...], z: int = -9, h: int = 5) -> None:
        if z > -6:
            raise ValueError(f"Trees must be at z <= -6 so foliage stays behind buildings (got z={z}).")
        for tx in xs:
            for y in range(0, h):
                self.set(tx, y, z, "oak_log")
            self.fill(tx - 2, h - 1, z - 2, tx + 2, h, z + 2, "oak_leaves")
            self.fill(tx - 1, h + 1, z - 1, tx + 1, h + 1, z + 1, "oak_leaves")

    def add_shade_tree(self, x: int, z: int, h: int = 5, overhang_dx: int = 0, overhang_dz: int = 0, radius: int = 2) -> None:
        """Build a real oak shade tree with an optional cantilevered canopy directly over an actor's XZ spot."""
        for y in range(0, h):
            self.set(x, y, z, "oak_log")
        cx, cz = x + int(overhang_dx), z + int(overhang_dz)
        if overhang_dx or overhang_dz:
            # Connect trunk to canopy center with a branch log so the canopy never floats disconnected.
            xa, xb = sorted((int(x), int(cx)))
            za, zb = sorted((int(z), int(cz)))
            self.fill(xa, h - 1, za, xb, h - 1, zb, "oak_log")
        self.fill(cx - radius, h, cz - radius, cx + radius, h + 1, cz + radius, "oak_leaves")
        if radius >= 2:
            self.fill(cx - (radius - 1), h + 2, cz - (radius - 1), cx + (radius - 1), h + 2, cz + (radius - 1), "oak_leaves")

    def add_lamp(self, x: int, z: int = 2, lit: bool = True, use_lamp: bool = False) -> None:
        self.set(x, 0, z, "oak_log")
        self.set(x, 1, z, ("lamp_on" if lit else "lamp_off") if use_lamp else "lantern")

    def add_house(self, x0: int, z0: int = -3, w: int = 6, d: int = 5,
                  wall: str = "bricks", roof: str = "spruce_planks",
                  door: bool | str = True, lanterns: bool = True,
                  allow_south: bool = False) -> dict[str, list]:
        if not allow_south and z0 + d - 1 > 3:
            raise ValueError(f"House front z={z0 + d - 1} would invade z>=4 street! Keep z0+d-1 <= 3 (or pass allow_south=True for far south-side houses).")
        self.fill(x0, -1, z0, x0 + w - 1, -1, z0 + d - 1, "stone_bricks")
        for y in range(0, 4):
            blk = wall if y > 0 else "stone_bricks"
            for x in range(x0, x0 + w):
                self.set(x, y, z0, blk)
                self.set(x, y, z0 + d - 1, blk)
            for z in range(z0, z0 + d):
                self.set(x0, y, z, blk)
                self.set(x0 + w - 1, y, z, blk)
        self.fill(x0, 4, z0, x0 + w - 1, 4, z0 + d - 1, roof)
        self.fill(x0 + 1, 5, z0 + 1, x0 + w - 2, 5, z0 + d - 2, roof)
        dz = z0 + d - 1
        dx = x0 + w // 2
        if door == "open" or door is False:
            self.pop(dx, 0, dz)
            self.pop(dx, 1, dz)
        else:
            self.set(dx, 0, dz, "oak_door_lower")
            self.set(dx, 1, dz, "oak_door_upper")
        if lanterns:
            self.set(dx - 1, 2, dz, "lantern")
        self.set(dx + 1, 1, dz, "glass")
        return {
            "door_at": [dx, 0, dz],
            "front": [dx + 0.5, 0.0, float(dz + 1.6)],
            "inside": [dx + 0.5, 0.0, float(z0 + 1.6)],
        }

    def add_wipe_pillar(self, x: int, z: int, h: int = 5, block: str = "oak_log") -> dict[str, list]:
        """Foreground beam/trunk positioned to sweep across camera lens for an invisible wood-wipe cut."""
        for y in range(0, h):
            self.set(x, y, z, block)
        return {"at": [float(x) + 0.5, 1.5, float(z) + 0.5], "cells": [[x, y, z] for y in range(0, h)]}

    def add_porch(self, x0: int, z0: int = 0, w: int = 5, wall: str = "spruce_planks") -> dict[str, list[float]]:
        self.fill(x0, -1, z0, x0 + w - 1, -1, z0 + 4, "oak_planks")
        self.fill(x0, 0, z0, x0 + w - 1, 3, z0, wall)
        mx = x0 + w // 2
        # Place backrest slab 1m BEHIND seat pad [mx+0.5, 0.0, z0+2.6] so sitting legs/torso never clip stairs!
        self.set(mx, 0, z0 + 1, "oak_stairs_n")
        self.set(x0 + 1, 2, z0 + 1, "lantern")
        return {"seat": [mx + 0.5, 0.0, float(z0 + 2.6)], "center": [mx + 0.5, 0.0, float(z0 + 3.2)]}

    def add_clock_tower(self, x0: int, z0: int = -3, h: int = 11) -> dict[str, list]:
        # Keeps belfry open at y=9 with gilded_blackstone frame; never places static bell block
        self.fill(x0, 0, z0, x0 + 4, h, z0 + 3, "deepslate_bricks")
        self.pop(x0 + 2, 9, z0 + 3)
        self.pop(x0 + 2, 9, z0 + 2)
        self.set(x0 + 2, 10, z0 + 2, "gilded_blackstone")
        dz = z0 + 3
        return {
            "clock_at": [x0 + 2.5, 3.6, dz + 0.15],
            "bell_at": [x0 + 2, 9, z0 + 2],
            "square": [x0 + 2.5, 0.0, 5.0],
        }

    def add_pit(self, x0: int, z0: int = 4, w: int = 3, d: int = 3, depth: int = 4,
                is_open: bool = False) -> dict[str, list]:
        x1, z1 = x0 + w - 1, z0 + d - 1
        bot_y = -(depth + 1)
        self.fill(x0, bot_y, z0, x1, bot_y, z1, "black_concrete")
        for yy in range(-depth, -1):
            for zz in range(z0 - 1, z1 + 2):
                for xx in range(x0 - 1, x1 + 2):
                    if xx in (x0 - 1, x1 + 1) or zz in (z0 - 1, z1 + 1):
                        self.set(xx, yy, zz, "black_concrete")
            for zz in range(z0, z1 + 1):
                for xx in range(x0, x1 + 1):
                    self.pop(xx, yy, zz)
        if is_open:
            for zz in range(z0, z1 + 1):
                for xx in range(x0, x1 + 1):
                    self.pop(xx, -1, zz)
        cx, cz = x0 + w / 2.0, z0 + d / 2.0
        return {
            "cells": [[xx, -1, zz] for xx in range(x0, x1 + 1) for zz in range(z0, z1 + 1)],
            "box": [x0, -1, z0, x1, -1, z1],
            "north_rim": [cx, 0.0, z0 - 0.45],
            "west_rim": [x0 - 0.6, 0.0, cz],
            "center": [cx, 0.0, cz],
            "bottom": [cx, float(-depth), cz],
        }

    def add_classroom(self, x0: int, z0: int = -1) -> dict[str, list[float]]:
        self.fill(x0, -1, z0, x0 + 5, -1, z0 + 5, "oak_planks")
        self.fill(x0, 0, z0, x0 + 5, 3, z0, "bricks")
        self.fill(x0 + 1, 1, z0, x0 + 4, 2, z0, "black_concrete")
        self.set(x0 + 2, 0, z0 + 1, "oak_stairs_n")
        self.set(x0 + 2, 0, z0 + 3, "oak_stairs_n")
        self.set(x0 + 1, 2, z0 + 1, "lantern")
        self.set(x0 + 4, 2, z0 + 1, "lantern")
        return {"front_seat": [x0 + 2.5, 0.0, z0 + 2.5], "back_seat": [x0 + 2.5, 0.0, z0 + 4.4]}

    def add_void_chamber(self, cx: int = 94, w: int = 24, with_bench: bool = True) -> dict[str, list[float]]:
        x0, x1 = cx - w // 2, cx + w // 2
        self.fill(x0, -1, -4, x1, -1, 16, "gravel")
        for dx, fz in ((-7, 1), (-6, 2), (5, 1), (4, 2), (-4, 6), (3, 7)):
            self.set(cx + dx, -1, fz, "magma_block")
        # Side walls stop at z=8 so continuous cameras gliding along z>=9 never clip!
        for y in range(0, 11):
            for x in range(x0, x1 + 1):
                self.set(x, y, -4, "black_concrete")
            for z in range(-4, 9):
                self.set(x0, y, z, "black_concrete")
                self.set(x1, y, z, "black_concrete")
        self.fill(x0, 10, -4, x1, 10, 8, "black_concrete")
        if with_bench:
            for bx in (cx - 1, cx, cx + 1):
                self.set(bx, 0, 2, "oak_stairs_n")
        return {
            "center": [float(cx), 0.0, 4.2],
            "left_seat": [cx - 0.65, 0.0, 3.6],
            "right_seat": [cx + 0.65, 0.0, 3.6],
        }

    def add_cavern(
        self,
        x0: int = -24,
        x1: int = 24,
        z0: int = -14,
        z1: int = 6,
        ceil_y: int = 11,
        with_village: bool = True,
    ) -> dict[str, list[float]]:
        """Multi-tier stepped underground cavern w/ waterfall, lavafall, stalactites & optional creeper cliff homes.
        Keeps foreground camera zone (z >= 1, y in 0..7) unobstructed so cameras never clip ceiling/pillars.
        """
        # 1. Deep bedrock & multi-tone stone floor extending past camera range
        self.fill(x0, -2, z0, x1, -2, z1 + 10, "deepslate")
        for z in range(z0, z1 + 11):
            for x in range(x0, x1 + 1):
                h = (x * 7 + z * 13) % 11
                blk = "andesite" if h in (1, 4) else ("cobbled_deepslate" if h in (2, 7) else ("mossy_cobblestone" if h == 9 and z < 2 else "stone"))
                self.set(x, -1, z, blk)

        # 2. Stepped organic back cliff & terraces (rising progressively toward z0)
        for z in range(z0, -1):
            depth = -1 - z  # 0 at z=-2, up to 12 at z=-14
            for x in range(x0, x1 + 1):
                edge = max(0, max((x0 + 6) - x, x - (x1 - 6)))
                ridge = ((x * 5 + z * 3) % 3) if depth > 2 else 0
                wall_h = min(ceil_y, max(0, (depth - 1) // 2 + edge // 2 + (1 if ridge == 0 and depth >= 4 else 0)))
                # Carve central arch alcove / village path clearance in mid-ground
                if -5 <= x <= 5 and z >= -8 and wall_h > 3:
                    wall_h = min(wall_h, 3 if z >= -6 else 5)
                for y in range(0, wall_h + 1):
                    rock = "deepslate" if y >= ceil_y - 2 else ("andesite" if (x + y + z) % 5 == 0 else ("tuff" if (x * 3 + y) % 7 == 0 else "stone"))
                    self.set(x, y, z, rock)
                if depth >= 5 and (x * 11 + z * 7) % 19 == 0 and 1 <= wall_h <= ceil_y - 2:
                    ore = "emerald_ore" if (x + z) % 3 == 0 else ("iron_ore" if (x + z) % 2 == 0 else "coal_ore")
                    self.set(x, wall_h, z, ore)

        # 3. Left & right enclosing rocky wings (stay behind z <= 3 so +Z cameras stay 100% clear)
        for sx in (range(x0, x0 + 5), range(x1 - 4, x1 + 1)):
            for x in sx:
                d_side = min(x - x0, x1 - x)
                for z in range(z0, 4):
                    top = max(2, ceil_y - d_side - max(0, z))
                    for y in range(0, top + 1):
                        self.set(x, y, z, "cobbled_deepslate" if y < 2 else ("andesite" if (x + y + z) % 4 == 0 else "stone"))

        # 4. Vaulted back cavern ceiling + hanging stalactites (strictly z <= 0, y >= 7)
        for z in range(z0, 1):
            for x in range(x0 + 1, x1):
                cy = ceil_y - (1 if z >= -1 else 0)
                for y in range(cy, ceil_y + 2):
                    self.set(x, y, z, "deepslate" if y > ceil_y else "stone")
                if z <= -3 and (x * 13 + z * 17) % 13 == 0:
                    drop = 2 if (x + z) % 2 == 0 else 1
                    for dy in range(1, drop + 1):
                        self.set(x, cy - dy, z, "dripstone_block" if dy < drop else "dripstone_down")

        # 5. Tall blue waterfall (right cliff -> sunken pool, matching cave reference photos)
        wx, wz = x1 - 7, -5
        self.fill(wx - 1, -1, wz - 1, wx + 2, -1, wz + 3, "water")
        self.fill(wx - 2, -1, wz - 1, wx - 2, -1, wz + 3, "moss_block")
        for y in range(0, ceil_y):
            self.set(wx, y, wz - 1, "stone")
            self.set(wx, y, wz, "water")
        self.set(wx + 2, 0, wz + 2, "lantern")

        # 6. Warm orange lavafall (left cliff -> magma splash accent)
        lx, lz = x0 + 6, -6
        self.fill(lx - 1, -1, lz, lx + 1, -1, lz + 1, "magma_block")
        for y in range(0, ceil_y - 1):
            self.set(lx, y, lz - 1, "deepslate")
            self.set(lx, y, lz, "lava")

        # 7. Underground creeper village cliff homes (optional multi-house terraces)
        spots: dict[str, list[float]] = {
            "center": [0.0, 0.0, 2.0],
            "waterfall": [float(wx - 2.0), 0.0, float(wz + 2.5)],
            "lavafall": [float(lx + 3.0), 0.0, float(lz + 2.5)],
        }
        if with_village:
            # Left & Right terraced creeper cliff homes facing +Z plaza
            for side, hx in (("left_home", max(x0 + 8, -14)), ("right_home", min(x1 - 13, 8))):
                hz = -6
                self.fill(hx, 0, hz, hx + 4, 4, hz + 3, "air")
                self.fill(hx, -1, hz, hx + 4, -1, hz + 3, "cobblestone")
                self.fill(hx, 0, hz, hx + 4, 3, hz, "stone_bricks")
                self.fill(hx, 0, hz, hx, 3, hz + 3, "oak_log")
                self.fill(hx + 4, 0, hz, hx + 4, 3, hz + 3, "oak_log")
                self.fill(hx, 4, hz, hx + 4, 4, hz + 3, "spruce_planks")
                self.set(hx + 1, 2, hz + 3, "glass")
                self.set(hx + 3, 2, hz + 3, "glass")
                self.set(hx + 2, 2, hz + 4, "lantern")
                self.set(hx + 2, 3, hz + 4, "oak_log")
                self.set(hx + 4, 0, hz + 2, "bookshelf")
                spots[side] = [float(hx + 2.0), 0.0, float(hz + 5.0)]
            # Cozy center lantern path & mossy stepping stones
            for lx_p in (-7, -3, 3, 7):
                self.set(lx_p, -1, 1, "mossy_cobblestone")
            self.set(-5, 0, -2, "lantern")
            self.set(5, 0, -2, "lantern")
        return spots

    def add_house_interior(
        self,
        cx: int = 0,
        z0: int = -5,
        w: int = 12,
        d: int = 8,
        h: int = 5,
    ) -> dict[str, list[float]]:
        """Enclosed Minecraft house interior (bedroom + kitchen table/plates/stove, open +Z camera side).
        Gives indoor shots a distinct bedroom (under-bed hiding space) & dining table so indoor narration matches 100%.
        """
        x0 = cx - w // 2
        x1 = x0 + w - 1
        z1 = z0 + d - 1
        # Warm plank floor + recessed herringbone rug inlay flush at y=-1 (zero walk collision!)
        self.fill(x0 - 2, -2, z0 - 4, x1 + 2, -2, z1 + 8, "stone")
        self.fill(x0, -1, z0, x1, -1, z1 + 4, "oak_planks")
        self.fill(x0 + 2, -1, z0 + 2, x1 - 2, -1, z0 + 5, "bricks")
        self.fill(x0, -1, z0, x0, -1, z1 + 4, "spruce_planks")
        self.fill(x1, -1, z0, x1, -1, z1 + 4, "spruce_planks")
        # Cavern/backdrop visible behind back window
        self.fill(x0 - 1, -1, z0 - 3, x1 + 1, h + 1, z0 - 2, "deepslate")
        self.set(cx, 1, z0 - 1, "lantern")

        # Walls (back z=z0, left x=x0, right x=x1; leave +Z z>=z1 open for camera!)
        self.fill(x0, 0, z0, x1, h - 1, z0, "oak_planks")
        self.fill(x0, 0, z0, x0, h - 1, z1 - 1, "oak_planks")
        self.fill(x1, 0, z0, x1, h - 1, z1 - 1, "oak_planks")
        for px in (x0, x1):
            for pz in (z0, z1 - 1):
                self.fill(px, 0, pz, px, h, pz, "dark_oak_log")
        # High wooden ceiling over back 5 rows only (clear of cameras!)
        self.fill(x0, h, z0, x1, h, z0 + 4, "spruce_planks")
        self.set(x0 + 2, h - 1, z0 + 2, "lantern")
        self.set(x1 - 2, h - 1, z0 + 2, "lantern")

        # Back cave window looking outside
        self.fill(cx - 1, 1, z0, cx + 1, 2, z0, "glass")

        # Left side: Cozy Bedroom — visible 3D wool bed (planks frame + white pillow + red blanket), no fake carpet;
        # chest alcove beside the bed is a lantern-lit shelf (never a barrel proxy — add a visible chest prop in shots).
        bx = x0 + 1
        bz = z0 + 1
        self.set(bx, 0, bz, "oak_planks")
        self.set(bx + 1, 0, bz, "oak_planks")
        self.set(bx, 0, bz, "oak_planks")
        self.set(bx, 1, bz, "white_wool")
        self.set(bx + 1, 1, bz, "red_wool")
        self.set(bx, 1, bz + 2, "white_wool")
        self.set(bx + 1, 1, bz + 2, "red_wool")
        self.set(bx + 2, 0, bz, "oak_planks")
        self.set(bx + 2, 1, bz, "lantern")

        # Right side: Real Kitchen (lit furnace stove + crafting counter + 2-block oak_slab table + iron plates + chairs)
        kx = x1 - 4
        kz = z0 + 3
        self.set(x1 - 1, 0, z0 + 1, "furnace")
        self.set(x1 - 2, 0, z0 + 1, "crafting_table")
        self.set(x1 - 3, 0, z0 + 1, "oak_planks")
        # Dining table (z=kz, x=kx..kx+1) at y=0 (keep y=1 air clear so plate/food props can sit cleanly on top!)
        self.set(kx, 0, kz, "oak_slab_top")
        self.set(kx + 1, 0, kz, "oak_slab_top")
        # Pull-up chairs across table (north & south of table? Or left/right ends so cameras see faces!)
        self.set(kx - 1, 0, kz, "oak_stairs_e")
        self.set(kx + 2, 0, kz, "oak_stairs_w")

        return {
            "center": [float(cx), 0.0, float(z0 + 4.5)],
            "bed": [float(bx + 1.0), 0.0, float(bz + 1.5)],
            "chest_spot": [float(bx + 1.8), 0.0, float(bz + 1.8)],
            "table": [float(kx + 1.0), 1.0, float(kz + 0.5)],
            "plate_left": [float(kx + 0.5), 1.06, float(kz + 0.5)],
            "plate_right": [float(kx + 1.5), 1.06, float(kz + 0.5)],
            "chair_left": [float(kx - 1.2), 0.0, float(kz + 0.5)],
            "chair_right": [float(kx + 2.8), 0.0, float(kz + 0.5)],
            "kitchen_front": [float(kx + 0.8), 0.0, float(kz + 2.1)],
            "window": [float(cx + 0.5), 1.0, float(z0 + 1.0)],
        }

    # ----------------------------------------------------------------------- Film #4 core world-building builders
    def add_tree_ring(self, x0: int = -24, x1: int = 24, z_back: int = -13, z_front: int = 21,
                      spacing: int = 4, wood: str = "oak_log", leaves: str = "oak_leaves") -> "Stage":
        """Dense 360-degree horizon tree ring (straight from Film #4) so no camera ever sees an empty void."""
        def _tree(tx: int, tz: int, th: int) -> None:
            for ty in range(0, th):
                self.set(tx, ty, tz, wood)
            self.fill(tx - 2, th - 1, tz - 2, tx + 2, th, tz + 2, leaves)
            self.fill(tx - 1, th + 1, tz - 1, tx + 1, th + 1, tz + 1, leaves)

        for tx in range(x0, x1 + 1, spacing):
            _tree(tx, z_back, 7)
            _tree(tx, z_back - 8, 8)
            _tree(tx, z_front, 6)
            _tree(tx, z_front + 8, 7)
        for tz in range(z_back + 4, z_front, spacing):
            _tree(x0, tz, 6)
            _tree(x1 + 6, tz, 6)
        for tz in range(z_back - 4, z_front + 4, 8):
            _tree(x0 - 12, tz, 7)
            _tree(x1 + 16, tz, 7)
        return self

    def add_dressed_plaza(self, *, sky: str | None = None, plaza_box: tuple[int, int, int, int] = (-6, 3, 11, 12),
                          with_tree_ring: bool = True) -> dict[str, list[float]]:
        """One-line Film #4 base outdoor world (~18k-22k ops): deep ground, stone plaza, lamps, flowers, 360° forest."""
        if sky:
            self.sky = sky
        if self.sky == "night":
            self.fog_near, self.fog_far = min(self.fog_near, 12), min(self.fog_far, 36)
        elif self.sky == "sunset":
            self.fog_near, self.fog_far = min(self.fog_near, 16), min(self.fog_far, 44)
        else:
            self.fog_near, self.fog_far = min(self.fog_near, 20), min(self.fog_far, 52)
        self.set_ground(x0=-48, x1=52, z0=-40, z1=44, top="grass_block", path_z=None)
        px0, pz0, px1, pz1 = plaza_box
        self.fill(px0, -1, pz0, px1, -1, pz1, "stone_bricks")
        for x in range(px0, px1 + 1, 3):
            for z in range(pz0, pz1 + 1, 3):
                self.set(x, -1, z, "mossy_cobblestone")
        self.fill(-10, -1, 1, -6, -1, 3, "stone_bricks")
        self.fill(5, -1, 1, 10, -1, 3, "stone_bricks")
        lit = self.sky != "day"
        self.add_lamp(-14, 2, lit=lit)
        self.add_lamp(12, 2, lit=lit)
        self.add_lamp(-15, 7, lit=lit)
        self.add_lamp(13, 7, lit=lit)
        for fx, fz, blk in ((-4, 4, "poppy"), (-3, 5, "dandelion"), (4, 5, "poppy"), (10, 4, "poppy")):
            self.set(fx, 0, fz, blk)
        if with_tree_ring:
            self.add_tree_ring()
        return {
            "plaza_center": [round((px0 + px1) / 2.0, 2), 0.0, round((pz0 + pz1) / 2.0, 2)],
            "plaza_front": [0.5, 0.0, 4.2],
            "plaza_east": [3.5, 0.0, 2.0],
        }

    def add_market_stall(self, x0: int = 6, z0: int = -2, w: int = 4, d: int = 3,
                         stripe_a: str = "red_wool", stripe_b: str = "white_wool",
                         display_block: str = "diamond_block") -> dict[str, list[float]]:
        """Film #4 striped market stall with oak posts, wool awning, barrel counters, lantern, & hero block stack."""
        x1, z1 = x0 + w - 1, z0 + d - 1
        for px, pz in ((x0, z0), (x1, z0), (x0, z1 - 1), (x1, z1 - 1)):
            self.fill(px, 0, pz, px, 2, pz, "oak_log")
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                self.set(x, 3, z, stripe_a if (x + z) % 2 == 0 else stripe_b)
        for x in range(x0, x1 + 1):
            self.set(x, 0, z0 + 1, "barrel")
        if display_block in SAFE_BLOCKS:
            self.set(x1 + 2, 0, z0 + 1, display_block)
            self.set(x1 + 2, 1, z0 + 1, display_block)
        self.set(x0, 2, z1, "lantern_hang")
        cx = round((x0 + x1) / 2.0, 2)
        return {
            "counter": [cx, 0.0, float(z0 + 1.4)],
            "vendor": [cx, 0.0, float(z0 - 1.1)],
            "buyer": [cx, 0.0, float(z1 + 0.8)],
            "display": [float(x1 + 2), 1.0, float(z0 + 1)],
        }

    def add_library(self, x0: int = -12, z0: int = -5, w: int = 9, d: int = 6,
                    door_dx: int = 2) -> dict[str, list[float]]:
        """Film #4 multi-layer library: stone base, bookshelves, upper windows, gable roof, hanging lanterns & sign spot."""
        x1, z1 = x0 + w - 1, z0 + d - 1
        self.fill(x0, -1, z0, x1, -1, z1, "stone_bricks")
        self.fill(x0 + 1, -1, z0 + 1, x1 - 1, -1, z1 - 1, "oak_planks")
        self.fill(x0, 0, z0, x1, 5, z0, "oak_planks")
        self.fill(x0, 0, z0, x0, 5, z1, "oak_planks")
        self.fill(x1, 0, z0, x1, 5, z1, "oak_planks")
        self.fill(x0, 0, z1, x1, 5, z1, "oak_planks")
        for px in (x0, x1):
            for pz in (z0, z1):
                self.fill(px, 0, pz, px, 5, pz, "oak_log")
        # Doorway opening on front (+Z) face
        door_x = x0 + door_dx
        for dx in range(door_x, min(x1, door_x + 3)):
            self.fill(dx, 0, z1, dx, 1, z1, "air")
        # Bookshelves & upper windows flanking the door
        for fx in range(x0 + 1, x1):
            if door_x <= fx < door_x + 3:
                continue
            self.fill(fx, 1, z1, fx, 2, z1, "bookshelf")
            self.fill(fx, 3, z1, fx, 4, z1, "glass")
        self.fill(x0 + 1, 0, z0 + 1, x1 - 1, 2, z0 + 1, "bookshelf")
        self.fill(x0, 6, z0, x1, 6, z1, "oak_planks")
        self.fill(x0, 7, z0, x1, 7, z1, "oak_slab_bot")
        # Interior barrel pedestals + ceiling-hung lanterns
        self.set(door_x + 1, 0, z0 + 2, "barrel")
        self.set(door_x + 2, 0, z0 + 2, "barrel")
        for lx in (x0 + 3, x1 - 2):
            for lz in (z0 + 3, z1 - 1):
                self.set(lx, 5, lz, "lantern_hang")
        # Grounded exterior post lanterns + potted poppies
        self.set(x0, 0, z1 + 1, "oak_log")
        self.set(x0, 1, z1 + 1, "lantern")
        self.set(x1, 0, z1 + 1, "oak_log")
        self.set(x1, 1, z1 + 1, "lantern")
        self.set(x0 + 1, 0, z1 + 1, "potted_poppy")
        self.set(x1 - 1, 0, z1 + 1, "potted_poppy")
        return {
            "door_front": [float(door_x + 1.5), 0.0, float(z1 + 1.5)],
            "inside": [float(door_x + 1.5), 0.0, float(z0 + 3.0)],
            "sign_board": [float(door_x + 1.5), 2.125, float(z1 + 1.03)],
        }

    def add_glass_cage(self, cx: int = 0, cz: int = 1, radius: int = 2,
                       with_hatch: bool = True) -> dict[str, list[float]]:
        """Film #4 clear 3-high glass enclosure with mossy stone base, feeding hatch, open top, & corner lanterns."""
        x0, x1, z0, z1 = cx - radius, cx + radius, cz - radius, cz + radius
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                edge = x in (x0, x1) or z in (z0, z1)
                corner = x in (x0, x1) and z in (z0, z1)
                if not edge:
                    continue
                self.set(x, 0, z, "mossy_cobblestone" if (x + z) % 3 == 0 else "stone_bricks")
                self.fill(x, 1, z, x, 3, z, "glass")
                if with_hatch and x == cx + 1 and z == z1:
                    self.set(x, 1, z, "air")
                if corner:
                    self.set(x, 4, z, "lantern")
        for x in range(x0, x1 + 1):
            for z in (z0, z1):
                self.set(x, 4, z, "smooth_stone")
        for z in range(z0 + 1, z1):
            for x in (x0, x1):
                self.set(x, 4, z, "smooth_stone")
        self.fill(x0 + 1, -1, z0 + 1, x1 - 1, -1, z1 - 1, "stone_bricks")
        return {
            "center": [float(cx + 0.5), 0.0, float(cz + 0.5)],
            "front": [float(cx + 0.5), 0.0, float(z1 + 1.2)],
            "east": [float(x1 + 1.45), 0.0, float(cz + 0.6)],
        }

    def build_voxel(self, set_id: str, cameras: list[dict] | None = None) -> dict:
        if "_" in set_id or any(c.isupper() for c in set_id):
            raise ValueError(f"VoxelSet id '{set_id}' must be kebab-case (e.g. 'scene-a', never underscores!).")
        used_keys = sorted(set(self.grid.values()))
        palette = {k: SAFE_BLOCKS[k] for k in used_keys}
        # Greedy 1D-to-2D box RLE compression (shrinks huge 40k-block worlds by 4x-6x with 100% identical voxels!)
        by_key: dict[str, set[tuple[int, int, int]]] = {}
        for pos, k in self.grid.items():
            by_key.setdefault(k, set()).add(pos)
        ops: list[dict] = []
        for k in used_keys:
            pts = sorted(by_key[k], key=lambda p: (p[1], p[2], p[0]))
            # Merge contiguous X runs first on each (y, z) row
            x_runs: dict[tuple[int, int], list[tuple[int, int]]] = {}
            for x, y, z in pts:
                row = x_runs.setdefault((y, z), [])
                if row and row[-1][1] + 1 == x:
                    row[-1] = (row[-1][0], x)
                else:
                    row.append((x, x))
            # Merge identical (x0, x1) runs across contiguous Z rows on the same Y plane
            by_y_xr: dict[tuple[int, int, int], list[int]] = {}
            for (y, z), segs in x_runs.items():
                for x0, x1 in segs:
                    by_y_xr.setdefault((y, x0, x1), []).append(z)
            for (y, x0, x1), zs in sorted(by_y_xr.items()):
                z_start = zs[0]
                z_prev = zs[0]
                for z in zs[1:]:
                    if z == z_prev + 1:
                        z_prev = z
                    else:
                        if x0 == x1 and z_start == z_prev:
                            ops.append({"op": "block", "at": [x0, y, z_start], "block": k})
                        else:
                            ops.append({"op": "fill", "from": [x0, y, z_start], "to": [x1, y, z_prev], "block": k})
                        z_start = z_prev = z
                if x0 == x1 and z_start == z_prev:
                    ops.append({"op": "block", "at": [x0, y, z_start], "block": k})
                else:
                    ops.append({"op": "fill", "from": [x0, y, z_start], "to": [x1, y, z_prev], "block": k})
        sky_obj: dict = {"preset": self.sky, "fogNear": self.fog_near, "fogFar": self.fog_far}
        if self.sky_color:
            sky_obj["skyColor"] = self.sky_color
        if self.fog_color:
            sky_obj["fogColor"] = self.fog_color
        return {
            "schemaVersion": "1.0.0",
            "kind": "VoxelSet",
            "id": set_id,
            "theme": "village",
            "mcVersion": "1.21.10",
            "palette": palette,
            "ops": ops,
            "sky": sky_obj,
            "mobs": [],
            "props": [],
            "characters": [],
            "cameras": cameras or [{"id": "wide", "position": [0.0, 2.0, 11.5], "lookAt": [0.0, 1.0, 3.5], "fov": 48}],
        }

    def add_territory_grid(self, x0: int = -10, z0: int = -8, x1: int = 10, z1: int = 8,
                           *, step: int = 4, border: str = "red_wool",
                           corner: str = "gold_block") -> None:
        """Competitor-scale bright claimed-land grid embedded at ground y=-1 (instant mute read from `birds_eye`!)."""
        s = max(2, int(step))
        for x in range(int(x0), int(x1) + 1):
            for z in range(int(z0), int(z1) + 1):
                on_x = (x - int(x0)) % s == 0 or x == int(x1)
                on_z = (z - int(z0)) % s == 0 or z == int(z1)
                if on_x and on_z:
                    self.set(x, -1, z, corner)
                elif on_x or on_z:
                    self.set(x, -1, z, border)

    def add_banner_tower(self, x: int, z: int, *, h: int = 6,
                         pole: str = "oak_log", flag: str = "red_wool",
                         emblem: str = "gold_block") -> None:
        """Towering landmark banner pole with 3x2 flag + emblem readable from 30 blocks away."""
        for y in range(0, max(3, int(h))):
            self.set(x, y, z, pole)
        top = max(3, int(h)) - 1
        for fx in range(1, 4):
            self.set(x + fx, top, z, flag)
            self.set(x + fx, top - 1, z, emblem if fx == 2 else flag)

    def add_hay_pyramid(self, cx: int = 0, cz: int = -3, *, base: int = 5,
                        throne: bool = True) -> dict[str, list[float]]:
        """Iconic Frame-0 paradox centerpiece: stepped hay-bale pyramid topped with an optional golden throne!"""
        half = max(1, int(base) // 2)
        level = 0
        while half >= 0:
            for x in range(cx - half, cx + half + 1):
                for z in range(cz - half, cz + half + 1):
                    self.set(x, level, z, "hay_block")
            half -= 1
            level += 1
        if throne:
            self.set(cx, level, cz, "gold_block")
            self.set(cx, level + 1, cz - 1, "gold_block")
            self.set(cx - 1, level, cz, "yellow_wool")
            self.set(cx + 1, level, cz, "yellow_wool")
        return {"throne_top": [float(cx), float(level + 1), float(cz)]}

    def add_castle_backdrop(self, x0: int = -12, z0: int = -16, *, w: int = 24,
                            h: int = 9, wall: str = "stone_bricks",
                            trim: str = "cobblestone", roof: str = "red_wool") -> dict[str, list[float]]:
        """Monumental twin-tower castle silhouette behind any town/kingdom scene for instant 75k-style scale."""
        x1 = int(x0) + int(w)
        # Main curtain wall with battlements & central gate arch
        cx = (int(x0) + x1) // 2
        for x in range(int(x0), x1 + 1):
            for y in range(0, int(h)):
                if abs(x - cx) <= 2 and y < 5:
                    continue
                self.set(x, y, int(z0), wall if y > 0 else trim)
            if x % 2 == 0:
                self.set(x, int(h), int(z0), wall)
        # Twin corner towers w/ peaked wool spires + grounded torches
        for tx in (int(x0), x1 - 4):
            for x in range(tx, tx + 5):
                for z in range(int(z0) - 2, int(z0) + 3):
                    edge = x in (tx, tx + 4) or z in (int(z0) - 2, int(z0) + 2)
                    if not edge:
                        continue
                    for y in range(0, int(h) + 4):
                        self.set(x, y, z, wall if y > 0 else trim)
            for lvl in range(3):
                for x in range(tx + lvl, tx + 5 - lvl):
                    for z in range(int(z0) - 2 + lvl, int(z0) + 3 - lvl):
                        self.set(x, int(h) + 4 + lvl, z, roof)
        for ly in range(0, 3):
            self.set(cx - 3, ly, int(z0) + 1, "oak_log")
            self.set(cx + 3, ly, int(z0) + 1, "oak_log")
        self.set(cx - 3, 3, int(z0) + 1, "lantern")
        self.set(cx + 3, 3, int(z0) + 1, "lantern")
        return {"castle_gate": [float(cx), 0.0, float(z0) + 2.0], "balcony": [float(cx), float(h), float(z0)]}

    def add_sign_ring(self, cx: int = 0, cz: int = 0, *, radius: float = 4.2,
                      count: int = 12, post: str = "oak_log",
                      planks: tuple[str, ...] = ("oak_planks", "birch_planks", "spruce_planks", "dark_oak_planks")) -> list[list[float]]:
        """Concentric ring of colorful signs surrounding a lone player (Another_Server_Lore_reference mute-test gag!)."""
        pts: list[list[float]] = []
        n = max(4, int(count))
        for i in range(n):
            ang = (2.0 * math.pi * i) / n
            sx = int(round(cx + math.cos(ang) * radius))
            sz = int(round(cz + math.sin(ang) * radius))
            self.set(sx, 0, sz, post)
            self.set(sx, 1, sz, planks[i % len(planks)])
            pts.append([float(sx), 1.5, float(sz)])
        return pts

    def add_car(
        self,
        cx: int,
        cy: int,
        cz: int,
        *,
        body: str = "red_wool",
        wrecked: bool = False,
        facing: str = "+x",
    ) -> dict[str, list[float]]:
        """Build a grounded blocky Minecraft car (4 wheels, body, glass cab, headlights, optional crash dent)."""
        x0, y0, z0 = int(cx), int(cy), int(cz)
        if facing in ("+x", "-x"):
            # 5 long (X) x 3 wide (Z)
            for wx in (x0 - 1, x0 + 1):
                for wz in (z0 - 1, z0 + 1):
                    self.set(wx, y0, wz, "black_concrete")
            self.fill(x0 - 2, y0, z0 - 1, x0 + 2, y0, z0 + 1, body)
            for wx in (x0 - 1, x0 + 1):
                for wz in (z0 - 1, z0 + 1):
                    self.set(wx, y0, wz, "black_concrete")
            self.fill(x0 - 1, y0 + 1, z0 - 1, x0 + 1, y0 + 1, z0 + 1, body)
            self.fill(x0, y0 + 1, z0 - 1, x0 + 1, y0 + 1, z0 + 1, "glass")
            self.set(x0 - 1, y0 + 2, z0 - 1, body)
            self.fill(x0 - 1, y0 + 2, z0 - 1, x0 + 1, y0 + 2, z0 + 1, body)
            hx = x0 + 2 if facing == "+x" else x0 - 2
            self.set(hx, y0, z0 - 1, "shroomlight")
            self.set(hx, y0, z0 + 1, "shroomlight")
            if wrecked:
                self.pop(hx, y0, z0)
                self.set(hx, y0 + 1, z0, "magma_block")
                self.set(x0 + (1 if facing == "+x" else -1), y0 + 2, z0, "cracked_stone")
                self.set(hx + (1 if facing == "+x" else -1), y0, z0, "cobblestone")
        else:
            for wx in (x0 - 1, x0 + 1):
                for wz in (z0 - 1, z0 + 1):
                    self.set(wx, y0, wz, "black_concrete")
            self.fill(x0 - 1, y0, z0 - 2, x0 + 1, y0, z0 + 2, body)
            for wx in (x0 - 1, x0 + 1):
                for wz in (z0 - 1, z0 + 1):
                    self.set(wx, y0, wz, "black_concrete")
            self.fill(x0 - 1, y0 + 1, z0 - 1, x0 + 1, y0 + 1, z0 + 1, "glass")
            self.fill(x0 - 1, y0 + 2, z0 - 1, x0 + 1, y0 + 2, z0 + 1, body)
            hz = z0 + 2 if facing == "+z" else z0 - 2
            self.set(x0 - 1, y0, hz, "shroomlight")
            self.set(x0 + 1, y0, hz, "shroomlight")
            if wrecked:
                self.set(x0, y0 + 1, hz, "magma_block")
        return {"center": [float(x0), float(y0 + 1), float(z0)], "hood": [float(x0 + (2 if facing == "+x" else -2)), float(y0 + 0.5), float(z0)]}

    def add_planet_sphere(
        self,
        cx: int,
        cy: int,
        cz: int,
        radius: int = 14,
        *,
        clouds: bool = True,
        crack_arc: bool = False,
        seed: int = 7,
    ) -> dict[str, list[float]]:
        """Build a real 3D hollow spherical Minecraft planet (oceans, continents, beaches, polar caps, clouds).

        Use this for Earth-2 / incursion / moon / sky-planet spectacles instead of flat pancake slabs!
        """
        r = max(6, int(radius))
        r_in = max(0.0, r - 1.35)
        r_out = r + 0.35

        def _h3(x: float, y: float, z: float, s: float) -> float:
            v = math.sin(x * 127.1 + y * 311.7 + z * 74.7 + s * 19.3) * 43758.5453
            return v - math.floor(v)

        def _vn3(x: float, y: float, z: float, s: float) -> float:
            xi, yi, zi = math.floor(x), math.floor(y), math.floor(z)
            xf, yf, zf = x - xi, y - yi, z - zi
            u = xf * xf * (3 - 2 * xf)
            v = yf * yf * (3 - 2 * yf)
            w = zf * zf * (3 - 2 * zf)
            c000 = _h3(xi, yi, zi, s)
            c100 = _h3(xi + 1, yi, zi, s)
            c010 = _h3(xi, yi + 1, zi, s)
            c110 = _h3(xi + 1, yi + 1, zi, s)
            c001 = _h3(xi, yi, zi + 1, s)
            c101 = _h3(xi + 1, yi, zi + 1, s)
            c011 = _h3(xi, yi + 1, zi + 1, s)
            c111 = _h3(xi + 1, yi + 1, zi + 1, s)
            x00 = c000 + (c100 - c000) * u
            x10 = c010 + (c110 - c010) * u
            x01 = c001 + (c101 - c001) * u
            x11 = c011 + (c111 - c011) * u
            y0 = x00 + (x10 - x00) * v
            y1 = x01 + (x11 - x01) * v
            return y0 + (y1 - y0) * w

        def _fbm3(x: float, y: float, z: float, s: float) -> float:
            return (
                0.55 * _vn3(x, y, z, s)
                + 0.30 * _vn3(x * 2.1, y * 2.1, z * 2.1, s + 11.0)
                + 0.15 * _vn3(x * 4.3, y * 4.3, z * 4.3, s + 23.0)
            )

        for dx in range(-r, r + 1):
            for dy in range(-r, r + 1):
                for dz in range(-r, r + 1):
                    d = math.sqrt(dx * dx + dy * dy + dz * dz)
                    if d < r_in or d > r_out:
                        continue
                    nx, ny, nz = dx / r, dy / r, dz / r
                    lat = abs(ny)
                    n_val = _fbm3(nx * 2.3 + 4.1, ny * 2.1 - 1.7, nz * 2.3 + 2.9, float(seed))
                    # Polar ice caps, vibrant green/lime continents, sandy shores, rich Blue Marble oceans!
                    if lat > 0.80 + (n_val - 0.5) * 0.14:
                        blk = "snow_block" if n_val > 0.36 else "packed_ice"
                    elif crack_arc and ny < -0.52 and abs(nx * 1.4 - nz * 0.8) < 0.08:
                        blk = "magma_block" if (dx + dz) % 2 == 0 else "purple_wool"
                    elif n_val > 0.68:
                        blk = "brown_terracotta" if (n_val > 0.76) else ("green_terracotta" if (dx + dy + dz) % 3 == 0 else "green_concrete")
                    elif n_val > 0.555:
                        blk = "lime_concrete" if ((dx * 3 + dz) % 4 == 0) else "green_wool"
                    elif n_val > 0.52:
                        blk = "sand"
                    elif n_val > 0.43:
                        blk = "cyan_concrete" if (dx + dy) % 2 == 0 else "light_blue_concrete"
                    else:
                        blk = "lapis_block" if (n_val < 0.33) else "blue_concrete"
                    self.set(cx + dx, cy + dy, cz + dz, blk)

        if clouds:
            rc = r + 1
            rc_in = r + 0.55
            rc_out = r + 1.45
            for dx in range(-rc, rc + 1):
                for dy in range(-rc, rc + 1):
                    for dz in range(-rc, rc + 1):
                        d = math.sqrt(dx * dx + dy * dy + dz * dz)
                        if d < rc_in or d > rc_out:
                            continue
                        nx, ny, nz = dx / rc, dy / rc, dz / rc
                        if abs(ny) > 0.88:
                            continue
                        c_val = _fbm3(nx * 3.1 - 2.3, ny * 4.2 + 5.1, nz * 3.1 + 1.4, float(seed + 41))
                        if c_val > 0.64:
                            self.set(cx + dx, cy + dy, cz + dz, "white_wool")

        return {
            "center": [float(cx), float(cy), float(cz)],
            "south_pole": [float(cx), float(cy - r), float(cz)],
            "north_pole": [float(cx), float(cy + r), float(cz)],
        }

    # --- Modern Voxel City / Park / House Builders (Minecraft = art style only!) ---
    def add_city_street(
        self,
        cx: int,
        cz: int,
        *,
        length: int = 100,
        road_w: int = 12,
        sidewalk_w: int = 4,
        axis: str = "z",
        bus_lane: bool = True,
        crosswalks: bool = True,
        lamps: bool = True,
    ) -> None:
        """Modern asphalt avenue: gray_concrete road, yellow center line, red BUS lane, white zebra crosswalks, stone sidewalks & streetlamps."""
        hl = length // 2
        hr = road_w // 2
        if axis == "z":
            self.fill(cx - hr - sidewalk_w, -1, cz - hl, cx + hr + sidewalk_w, -1, cz + hl, "smooth_stone")
            self.fill(cx - hr, -1, cz - hl, cx + hr, -1, cz + hl, "gray_concrete")
            for zz in range(cz - hl, cz + hl + 1, 2):
                self.set(cx, -1, zz, "yellow_concrete")
            if bus_lane:
                self.fill(cx + hr - 2, -1, cz - hl, cx + hr - 1, -1, cz + hl, "red_concrete")
            if crosswalks:
                for zc in (cz - 6, cz + 12):
                    for xx in range(cx - hr + 1, cx + hr, 2):
                        self.fill(xx, -1, zc, xx, -1, zc + 2, "white_concrete")
            if lamps:
                for zz in range(cz - hl + 8, cz + hl - 4, 16):
                    for sx in (cx - hr - 1, cx + hr + 1):
                        self.fill(sx, 0, zz, sx, 3, zz, "polished_andesite")
                        self.set(sx, 4, zz, "sea_lantern")
        else:
            self.fill(cx - hl, -1, cz - hr - sidewalk_w, cx + hl, -1, cz + hr + sidewalk_w, "smooth_stone")
            self.fill(cx - hl, -1, cz - hr, cx + hl, -1, cz + hr, "gray_concrete")
            for xx in range(cx - hl, cx + hl + 1, 2):
                self.set(xx, -1, cz, "yellow_concrete")
            if bus_lane:
                self.fill(cx - hl, -1, cz + hr - 2, cx + hl, -1, cz + hr - 1, "red_concrete")
            if crosswalks:
                for xc in (cx - 8, cx + 10):
                    for zz in range(cz - hr + 1, cz + hr, 2):
                        self.fill(xc, -1, zz, xc + 2, -1, zz, "white_concrete")
            if lamps:
                for xx in range(cx - hl + 8, cx + hl - 4, 16):
                    for sz in (cz - hr - 1, cz + hr + 1):
                        self.fill(xx, 0, sz, xx, 3, sz, "polished_andesite")
                        self.set(xx, 4, sz, "sea_lantern")

    def add_skyscraper(
        self,
        x: int,
        z: int,
        *,
        w: int = 9,
        d: int = 9,
        h: int = 28,
        wall: str = "light_gray_concrete",
        trim: str = "gray_concrete",
        window: str = "light_blue_glass",
        crown: bool = True,
    ) -> None:
        """Manhattan-style voxel skyscraper with recessed window bands, vertical mullions & mechanical penthouse crown."""
        x1, z1 = x + w - 1, z + d - 1
        self.fill(x, 0, z, x1, h, z1, wall)
        # Floor bands + glass window bays
        for yy in range(2, h - 1, 3):
            self.fill(x, yy, z, x1, yy, z, window)
            self.fill(x, yy, z1, x1, yy, z1, window)
            self.fill(x, yy, z, x, yy, z1, window)
            self.fill(x1, yy, z, x1, yy, z1, window)
        # Vertical corner mullions
        for cx_m in (x, x1):
            for cz_m in (z, z1):
                self.fill(cx_m, 0, cz_m, cx_m, h, cz_m, trim)
        # Dark horizontal parapet cap & rooftop mechanical penthouse
        self.fill(x, h, z, x1, h, z1, trim)
        if crown and w >= 5 and d >= 5:
            self.fill(x + 2, h + 1, z + 2, x1 - 2, h + 3, z1 - 2, trim)
            self.set((x + x1) // 2, h + 4, (z + z1) // 2, "sea_lantern")

    def add_rowhouse(
        self,
        x: int,
        z: int,
        *,
        w: int = 7,
        d: int = 8,
        h: int = 11,
        wall: str = "bricks",
        trim: str = "smooth_stone",
        awning: str | None = None,
        tree_roof: bool = True,
    ) -> None:
        """Brownstone/brick/terracotta mid-rise urban apartment with window bays, parapet roof, AC unit & optional storefront awning."""
        x1, z1 = x + w - 1, z + d - 1
        self.fill(x, 0, z, x1, h, z1, wall)
        self.fill(x, h, z, x1, h, z1, trim)
        for yy in range(2, h - 1, 3):
            for xx in range(x + 1, x1, 2):
                self.set(xx, yy, z1, "glass")
                self.set(xx, yy, z, "glass")
            for zz in range(z + 1, z1, 2):
                self.set(x, yy, zz, "glass")
                self.set(x1, yy, zz, "glass")
        if awning:
            for xx in range(x, x1 + 1):
                self.set(xx, 2, z1 + 1, awning if xx % 2 == 0 else "white_concrete")
        # Rooftop AC unit & terrace greenery
        self.fill(x + 1, h + 1, z + 1, x + 2, h + 1, z + 2, "polished_andesite")
        if tree_roof:
            self.set(x1 - 1, h + 1, z1 - 1, "oak_leaves")
            self.set(x1 - 2, h + 1, z1 - 1, "oak_leaves")

    def add_city_park(
        self,
        cx: int,
        cz: int,
        *,
        rx: int = 20,
        rz: int = 16,
        fountain: bool = True,
    ) -> None:
        """Lush Central-Park-style voxel park with paved walkways, circular stone fountain, benches, lamps & layered canopy trees."""
        self.fill(cx - rx, -1, cz - rz, cx + rx, -1, cz + rz, "grass_block")
        self.fill(cx - 2, -1, cz - rz, cx + 2, -1, cz + rz, "smooth_stone")
        self.fill(cx - rx, -1, cz - 2, cx + rx, -1, cz + 2, "smooth_stone")
        if fountain:
            self.fill(cx - 2, 0, cz - 4, cx + 2, 0, cz - 2, "polished_andesite")
            self.fill(cx - 1, 0, cz - 3, cx + 1, 0, cz - 3, "water")
            self.set(cx, 1, cz - 3, "quartz_block")
        # Park benches & lamps along main path
        for bx in (cx - 5, cx + 4):
            self.fill(bx, 0, cz + 3, bx + 1, 0, cz + 3, "dark_oak_planks")
        for lx, lz in ((cx - 4, cz - 6), (cx + 4, cz - 6), (cx - 4, cz + 6), (cx + 4, cz + 6)):
            self.fill(lx, 0, lz, lx, 3, lz, "polished_andesite")
            self.set(lx, 4, lz, "sea_lantern")
        # Lush multi-layered canopy trees framing the park edges (never blocking center path!)
        tree_pts = []
        for dx in range(-rx + 3, rx - 2, 6):
            for dz in (-rz + 3, -rz + 8, rz - 7, rz - 3):
                if abs(dx) < 5:
                    continue
                tree_pts.append((cx + dx, cz + dz))
        for dx in (-rx + 3, rx - 3):
            for dz in range(-rz + 10, rz - 8, 6):
                if abs(dz) < 4:
                    continue
                tree_pts.append((cx + dx, cz + dz))
        for tx, tz in tree_pts:
            th = 4 + ((tx * 7 + tz * 3) % 3)
            self.fill(tx, 0, tz, tx, th, tz, "oak_log")
            self.fill(tx - 2, th - 1, tz - 2, tx + 2, th, tz + 2, "oak_leaves")
            self.fill(tx - 1, th + 1, tz - 1, tx + 1, th + 1, tz + 1, "oak_leaves")

    def add_modern_house(
        self,
        x: int,
        z: int,
        *,
        w: int = 11,
        d: int = 9,
        h: int = 6,
        wall: str = "white_concrete",
        trim: str = "gray_concrete",
    ) -> None:
        """Modern flat-roof suburban home with floor-to-ceiling glass, paved driveway & low patio overhang."""
        x1, z1 = x + w - 1, z + d - 1
        self.fill(x - 1, -1, z1 + 1, x + 3, -1, z1 + 7, "light_gray_concrete")  # driveway
        self.fill(x, 0, z, x1, h, z1, wall)
        self.fill(x - 1, h, z - 1, x1 + 1, h, z1 + 1, trim)
        self.fill(x + 1, 1, z1, x + w - 3, 2, z1, "light_blue_glass")
        self.fill(x + 1, 4, z1, x + w - 3, 5, z1, "light_blue_glass")
        self.set(x + 2, 0, z1, "oak_door_lower")
        self.set(x + 2, 1, z1, "oak_door_upper")
        self.set(x + 1, 2, z1 + 1, "sea_lantern")
        self.set(x + w - 2, 2, z1 + 1, "sea_lantern")

    def add_city_car(
        self,
        x: int,
        z: int,
        *,
        color: str = "yellow_concrete",
        kind: str = "taxi",
        axis: str = "z",
    ) -> None:
        """Grounded voxel city vehicle (yellow taxi, white box van, or black sedan) on y=0 road."""
        if kind == "van":
            if axis == "z":
                self.fill(x, 0, z, x + 2, 2, z + 4, "white_concrete")
                self.fill(x, 1, z + 4, x + 2, 1, z + 4, "light_blue_glass")
                self.set(x, 0, z, "black_concrete")
                self.set(x + 2, 0, z, "black_concrete")
                self.set(x, 0, z + 3, "black_concrete")
                self.set(x + 2, 0, z + 3, "black_concrete")
            else:
                self.fill(x, 0, z, x + 4, 2, z + 2, "white_concrete")
                self.fill(x + 4, 1, z, x + 4, 1, z + 2, "light_blue_glass")
                self.set(x, 0, z, "black_concrete")
                self.set(x, 0, z + 2, "black_concrete")
                self.set(x + 3, 0, z, "black_concrete")
                self.set(x + 3, 0, z + 2, "black_concrete")
        else:
            if axis == "z":
                self.fill(x, 0, z, x + 1, 0, z + 3, color)
                self.fill(x, 1, z + 1, x + 1, 1, z + 2, "light_blue_glass")
                self.set(x, 0, z, "black_concrete")
                self.set(x + 1, 0, z + 3, "black_concrete")
            else:
                self.fill(x, 0, z, x + 3, 0, z + 1, color)
                self.fill(x + 1, 1, z, x + 2, 1, z + 1, "light_blue_glass")
                self.set(x, 0, z, "black_concrete")
                self.set(x + 3, 0, z + 1, "black_concrete")

    @staticmethod
    def write_variant(sets_dir: Path, set_id: str, voxel_data: dict, backdrop_seed: int = 41) -> None:
        sets_dir.mkdir(parents=True, exist_ok=True)
        (sets_dir / f"{set_id}.voxel.json").write_text(json.dumps(voxel_data, indent=2) + "\n", encoding="utf-8")
        # radius=220 exceeds server-shaders fogFar=185 so the world NEVER visibly cuts off into void!
        bd = {"radius": 220, "hills": 7, "mountains": 28, "trees": 0.45, "carry": 24, "clouds": False, "seed": backdrop_seed}
        (sets_dir / f"{set_id}.backdrop.json").write_text(json.dumps(bd, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {set_id}.voxel.json ({len(voxel_data['ops'])} ops)")

    @staticmethod
    def write_anchors(sets_dir: Path, default_set: str, shot_ids: list[str],
                      spots: dict[str, list[float]], shot_sets: dict[str, str] | None = None) -> None:
        anchors = {
            "defaultSet": default_set,
            "defaultCamera": "wide",
            "shotSets": {sid: (shot_sets or {}).get(sid, default_set) for sid in shot_ids},
            "spots": spots,
            "cameras": {"wide": {"pos": [0.0, 2.0, 11.5], "look": [0.0, 1.0, 3.5], "fov": 48}},
        }
        (sets_dir / "anchors.json").write_text(json.dumps(anchors, indent=2) + "\n", encoding="utf-8")
        print(f"wrote anchors.json ({len(shot_ids)} shots)")


class ShotBuilder:
    """Safe continuous shot choreography builder with automatic guardrails for weaker models."""

    def __init__(self, topic: str = "in-this-town", cast: dict | None = None, default_set: str = "main",
                 slug: str | None = None, cues: dict[str, str] | None = None) -> None:
        if topic not in TOPIC_CONFIGS:
            raise ValueError(f"Unknown topic '{topic}'. Use one of: {sorted(TOPIC_CONFIGS)}")
        self.topic = topic
        self.slug = slug
        self.cfg = TOPIC_CONFIGS[topic]
        self.cast = cast if cast is not None else dict(self.cfg["cast"])
        _itt_player_idx = 0
        for cid, cval in list(self.cast.items()):
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(cid)):
                raise ValueError(f"Cast id '{cid}' must be a kebab-case slug (^[a-z0-9]+(-[a-z0-9]+)*$, no underscores).")
            if isinstance(cval, dict) and cval.get("mob", "player") == "player" and self.topic == "in-this-town":
                if not cval.get("skin"):
                    cval = dict(cval)
                    cval["skin"] = "wide/itt_red" if _itt_player_idx == 0 else "wide/itt_girl"
                    self.cast[cid] = cval
                _itt_player_idx += 1
        self.default_set = default_set
        self.shots: dict[str, dict] = {}
        self._last_x: float | None = None
        self._cuts = 0
        self._shot_presets: list[str] = []
        self._prev_set: str | None = None
        self._prev_figs: set[str] = set()
        self._prev_end_pos: dict[str, list[float]] = {}
        self._prev_acts: dict[str, list[dict]] = {}
        self._prev_zone: tuple[str, int, int] | None = None
        self._zone_streak: int = 0
        self._zone_counts: dict[tuple[str, int, int], int] = {}
        # narration lines for this film, used by the auto-talk / auto-expression safety nets.
        # Populated from projects/<slug>/narration.md when the caller passes `slug=` (recommended).
        self._cues: dict[str, str] = {}
        if cues:
            self._cues = dict(cues)
        elif slug:
            for base in (Path(__file__).resolve().parents[1] / "projects", Path.cwd() / "projects"):
                nar = base / slug / "narration.md"
                if nar.is_file():
                    self._cues = dc.parse_narration(nar)
                    break

    def _fw_ver(self) -> int:
        if self.slug:
            for base in (Path(__file__).resolve().parents[1] / "projects", Path.cwd() / "projects"):
                pj = base / self.slug / "anim" / "project.json"
                if pj.is_file():
                    try:
                        return int(json.loads(pj.read_text(encoding="utf-8")).get("frameworkVersion") or 4)
                    except Exception:
                        return 4
        return 4

    def _framed_actor(self, subject, figs: dict) -> str | None:
        """The visible person id a shot is framed on, for auto-talk / auto-expression."""
        def _is_visible(fid: str) -> bool:
            fs = figs.get(fid)
            if not isinstance(fs, dict) or fs.get("hidden") is True:
                return False
            ks = fs.get("keys")
            if isinstance(ks, list) and ks and all(isinstance(k, dict) and k.get("hidden") is True for k in ks):
                return False
            return True

        if isinstance(subject, str):
            s = subject.replace("face:", "").strip()
            if s in figs and _is_visible(s):
                return s
            if s.startswith(("two:", "group:")):
                for part in s.split(":", 1)[1].split(","):
                    part = part.strip()
                    if part in figs and _is_visible(part):
                        return part
        for fid in figs:
            if _is_visible(fid):
                return fid
        return None

    @staticmethod
    def _shift_f(f: int | str, delta: int) -> int | str:
        if isinstance(f, (int, float)):
            return max(0, int(f) + delta)
        s = str(f).strip()
        m = re.fullmatch(r"(end|mid|@[\w'\-.]+(?:#\d+)?)\s*([+-]\s*\d+)?", s)
        if not m:
            return s
        base = m.group(1)
        off = int(m.group(2).replace(" ", "")) if m.group(2) else 0
        new_off = off + delta
        if new_off == 0:
            return base
        return f"{base}+{new_off}" if new_off > 0 else f"{base}{new_off}"

    def _compile_actions(self, sid: str, actions: list[dict], figs: dict, acts: dict, props: list, raw: dict) -> None:
        """Compile high-level physical interactions ('pickup', 'handoff', 'equip', 'open_chest', 'open_door')
        into real animated acts + item flights + held switches + armor/chest/door keyframes."""
        held = {k: list(v) for k, v in (raw.get("held") or {}).items()}
        items = list(raw.get("items") or [])
        chests = list(raw.get("chests") or [])
        doors = list(raw.get("doors") or [])
        armor = dict(raw.get("armor") or {})

        def _actor_pos(fid: str) -> list[float]:
            fs = figs.get(fid) or {}
            at = fs.get("at") or (fs.get("walk", {}).get("via") or [None])[0]
            if isinstance(at, list) and len(at) >= 3:
                return [float(at[0]), float(at[1]), float(at[2])]
            if fid in self._prev_end_pos:
                return list(self._prev_end_pos[fid])
            return [0.0, 0.0, 4.5]

        for act in actions:
            do = str(act.get("do") or "")
            f = act.get("f", "@mid")
            if do == "pickup":
                who = str(act["who"])
                item = str(act["item"])
                is_fx = item.startswith("fx:")
                vanilla_item = item[3:] if is_fx else item
                base_id = re.sub(r"[^a-z0-9-]+", "-", str(act.get("prop_id") or vanilla_item).lower()).strip("-")
                item_id = f"{base_id}-{who}"
                src = list(act["from"])
                acts.setdefault(who, []).append({
                    "f": self._shift_f(f, -4), "kind": "reach",
                    "target": [round(src[0], 3), round(src[1], 3), round(src[2], 3)],
                    "len": int(act.get("len", 22)),
                })
                acts.setdefault(who, []).append({"f": self._shift_f(f, 10), "kind": "lookHands", "len": 88})
                items.append({
                    "item": vanilla_item, "from": src, "land": src, "f": 0, "toss": 1,
                    "pickup": {"f": f, "by": who, "len": int(act.get("fly_len", 5)), "height": float(act.get("height", 0.95))},
                })
                if act.get("hold", True):
                    seq = held.setdefault(who, [{"f": 0, "item": None}])
                    if is_fx:
                        seq.append({"f": self._shift_f(f, 4), "item": item})
                    else:
                        if not any(p.get("id") == item_id for p in props):
                            props.append({"id": item_id, "item": item, "heldBy": who})
                        seq.append({"f": self._shift_f(f, 4), "item": item})
            elif do == "handoff":
                giver = str(act["from"])
                receiver = str(act["to"])
                item = str(act["item"])
                is_fx = item.startswith("fx:")
                vanilla_item = item[3:] if is_fx else item
                base_id = re.sub(r"[^a-z0-9-]+", "-", str(act.get("prop_id") or vanilla_item).lower()).strip("-")
                giver_id = f"{base_id}-{giver}"
                recv_id = f"{base_id}-{receiver}"
                gp = list(act.get("from_pt") or _actor_pos(giver))
                rp = list(act.get("to_pt") or _actor_pos(receiver))
                g_hand = [round(gp[0], 3), round(gp[1] + 1.05, 3), round(gp[2], 3)]
                r_hand = [round(rp[0], 3), round(rp[1] + 1.05, 3), round(rp[2], 3)]
                acts.setdefault(giver, []).append({"f": self._shift_f(f, -5), "kind": "reach", "target": r_hand, "len": 24})
                acts.setdefault(receiver, []).append({"f": self._shift_f(f, -1), "kind": "reach", "target": g_hand, "len": 20})
                acts.setdefault(receiver, []).append({"f": self._shift_f(f, 12), "kind": "lookHands", "len": 110})
                if is_fx:
                    g_seq = held.setdefault(giver, [{"f": 0, "item": item}])
                    g_seq.append({"f": f, "item": None})
                    r_seq = held.setdefault(receiver, [{"f": 0, "item": None}])
                    r_seq.append({"f": self._shift_f(f, 5), "item": item})
                else:
                    if not any(p.get("id") == giver_id for p in props):
                        props.append({"id": giver_id, "item": item, "heldBy": giver})
                    if not any(p.get("id") == recv_id for p in props):
                        props.append({"id": recv_id, "item": item, "heldBy": receiver})
                    g_seq = held.setdefault(giver, [{"f": 0, "item": item}])
                    g_seq.append({"f": f, "item": None})
                    r_seq = held.setdefault(receiver, [{"f": 0, "item": None}])
                    r_seq.append({"f": self._shift_f(f, 5), "item": item})
                items.append({
                    "item": vanilla_item, "from": g_hand, "land": g_hand, "f": f, "toss": 1,
                    "pickup": {"f": self._shift_f(f, 1), "by": receiver, "len": 5, "height": 1.0},
                })
            elif do == "equip":
                who = str(act["who"])
                tier = str(act.get("tier") or "leather")
                pieces = list(act.get("pieces") or ["chest"])
                entry = {"f": f, "tier": tier, "pieces": pieces}
                if act.get("dye"):
                    entry["dye"] = str(act["dye"])
                acts.setdefault(who, []).append({"f": self._shift_f(f, -4), "kind": str(act.get("act_kind") or "patChest"), "len": 10})
                armor[who] = [{"f": 0, "tier": "none"}, entry]
                if act.get("clear_held", True) and who in held:
                    held[who].append({"f": f, "item": None})
            elif do == "open_chest":
                at = [int(v) for v in act["at"]]
                facing = str(act.get("facing") or "south")
                chests.append({"at": at, "facing": facing, "open": [[0, 0], [f, 1]]})
                who = act.get("who")
                if who:
                    acts.setdefault(str(who), []).append({
                        "f": self._shift_f(f, -4), "kind": "reach",
                        "target": [at[0] + 0.5, at[1] + 0.72, at[2] + 0.5], "len": 10,
                    })
                loot = act.get("loot")
                if loot:
                    pop_pt = [at[0] + 0.5, at[1] + 0.85, at[2] + 0.5]
                    it_entry = {
                        "item": str(loot), "from": pop_pt,
                        "land": list(act.get("loot_land") or [at[0] + 0.5, at[1] + 1.05, at[2] + 0.9]),
                        "f": self._shift_f(f, 2), "arc": 0.4,
                    }
                    if who and act.get("take_loot", True):
                        it_entry["pickup"] = {"f": self._shift_f(f, 10), "by": str(who), "len": 5}
                    items.append(it_entry)
            elif do == "close_chest":
                at = [int(v) for v in act["at"]]
                facing = str(act.get("facing") or "south")
                chests.append({"at": at, "facing": facing, "open": [[0, 1], [f, 0]]})
                who = act.get("who")
                if who:
                    acts.setdefault(str(who), []).append({
                        "f": self._shift_f(f, -4), "kind": "reach",
                        "target": [at[0] + 0.5, at[1] + 0.9, at[2] + 0.5], "len": 10,
                    })
            elif do in ("slide_prop", "slide_item"):
                item = str(act["item"])
                is_fx = item.startswith("fx:")
                frm = [round(float(v), 3) for v in act["from"]]
                to = [round(float(v), 3) for v in act["to"]]
                items.append({
                    "item": item[3:] if is_fx else item,
                    "from": frm, "land": frm, "f": 0,
                    "moves": [{"f": f, "to": to, "kind": "slide", "len": int(act.get("len", 18))}],
                })
                who = act.get("who")
                if who:
                    acts.setdefault(str(who), []).append({
                        "f": self._shift_f(f, -4), "kind": "reach", "target": frm, "len": 12,
                    })
            elif do == "drop_prop":
                item = str(act["item"])
                is_fx = item.startswith("fx:")
                if is_fx and item[3:] not in dc.FX_HELD_ITEMS:
                    raise ValueError(f"Shot {sid}: drop_prop fx item '{item}' invalid (valid: {sorted(dc.FX_HELD_ITEMS)})")
                frm = [round(float(v), 3) for v in act["from"]]
                to = [round(float(v), 3) for v in act["to"]]
                items.append({
                    "item": item[3:] if is_fx else item,
                    "from": frm, "land": to, "f": f, "toss": int(act.get("toss", 2)),
                })
                who = act.get("who")
                if who and who in held:
                    held[who].append({"f": f, "item": None})
            elif do == "fx_prop":
                # Add a resting/flying Tapper fx sprite prop (`raw.fxProps`)
                pid = str(act.get("id") or act.get("prop_id") or "")
                item = str(act.get("item") or "")
                if item not in dc.FX_ITEMS:
                    raise ValueError(f"Shot {sid}: fx_prop item '{item}' invalid (valid: {sorted(dc.FX_ITEMS)})")
                if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", pid):
                    raise ValueError(f"Shot {sid}: fx_prop id '{pid}' must be kebab-case")
                spec = {"item": item}
                if act.get("at") is not None:
                    spec["at"] = [round(float(v), 3) for v in act["at"]]
                if act.get("facing") is not None:
                    spec["facing"] = float(act["facing"])
                if act.get("scale") is not None:
                    spec["scale"] = float(act["scale"])
                if act.get("tint") is not None:
                    spec["tint"] = str(act["tint"])
                fxmap = dict(raw.get("fxProps") or {})
                fxmap[pid] = spec
                raw["fxProps"] = fxmap
            elif do == "block_prop":
                # Add a textured BlockPropSpec (`raw.blockProps`) — validate shape immediately
                spec = act.get("spec")
                if not isinstance(spec, dict):
                    raise ValueError(f"Shot {sid}: block_prop requires a 'spec' dict ({{path, boxes}})")
                bps = list(raw.get("blockProps") or [])
                bps.append(spec)
                raw["blockProps"] = bps
                errs = dc.validate_block_props({"blockProps": [spec]})
                if errs:
                    raise ValueError(f"Shot {sid}: block_prop invalid: {'; '.join(errs)}")
            elif do == "open_door":
                at = [int(v) for v in act["at"]]
                doors.append({
                    "at": at, "hinge": str(act.get("hinge") or "-x"),
                    "opens": str(act.get("opens") or "+z"),
                    "open": [[0, 0], [f, float(act.get("amount", 1.0))]],
                    "swing": int(act.get("swing", 90)),
                })
                who = act.get("who")
                if who:
                    acts.setdefault(str(who), []).append({
                        "f": self._shift_f(f, -4), "kind": "reach",
                        "target": [at[0] + 0.5, at[1] + 1.0, at[2] + 0.5], "len": 10,
                    })
            else:
                raise ValueError(
                    f"Shot {sid}: unknown ShotBuilder action do='{do}'. "
                    "Use one of: 'pickup', 'handoff', 'equip', 'open_chest', 'close_chest', 'open_door', 'slide_prop', 'drop_prop', 'fx_prop', 'block_prop'."
                )

        if held:
            raw["held"] = held
        if items:
            raw["items"] = items
        if chests:
            raw["chests"] = chests
        if doors:
            raw["doors"] = doors
        if armor:
            raw["armor"] = armor

    @staticmethod
    def floor_crack(x0: int, z0: int, x1: int, z1: int, f: int | str = 12,
                    color: str = "#ff4040", tap_step: int = 2) -> tuple[list[dict], list[dict]]:
        """Safe ground fissure visual (BlockFx glassy + white crack flash + glowing red outline)."""
        blockfx = [{"from": [int(x0), -1, int(z0)], "to": [int(x1), -1, int(z1)],
                    "taps": [f] if isinstance(f, int) else [12],
                    "glassy": (f + 4) if isinstance(f, int) else 16,
                    "stagger": tap_step}]
        outlines = [{"from": [int(x0), -1, int(z0)], "to": [int(x1), -1, int(z1)],
                     "color": color, "f": f if isinstance(f, int) else 12, "width": 0.04}]
        return blockfx, outlines

    @staticmethod
    def chest_leap(
        from_at: list[float],
        chest_at: list[float],
        land_at: list[float],
        *,
        start_f: int = 0,
        takeoff_f: int | str = "@open",
        peak_f: int | str = "end-6",
        end_f: int | str = "end",
        facing: float | None = None,
        facing_to: float | None = None,
        lift_y: float = 1.12,
        peak_y: float = 1.34,
    ) -> dict:
        """Build collision-safe chest/fence leap keys (climbs steeply OUTSIDE ±0.55m rim before arcing inside, avoiding CHEST_PHASE & FLOAT)."""
        fa = [round(float(v), 3) for v in from_at]
        ca = [round(float(v), 3) for v in chest_at]
        la = [round(float(v), 3) for v in land_at]
        dx, dz = ca[0] - fa[0], ca[2] - fa[2]
        dist = math.hypot(dx, dz) or 1.0
        ux, uz = dx / dist, dz / dist
        rim_dist = min(max(0.88, dist - 0.15), 1.05) if dist > 0.95 else 0.92
        tx = round(ca[0] - ux * rim_dist, 3)
        tz = round(ca[2] - uz * rim_dist, 3)
        mx = round(0.5 * (tx + la[0]), 3)
        mz = round(0.5 * (tz + la[2]), 3)
        f_approach = facing if facing is not None else round(-math.degrees(math.atan2(dx, dz)), 1)
        f_end = facing_to if facing_to is not None else f_approach
        lift = round(max(fa[1] + lift_y, float(lift_y)), 3)
        return {
            "at": fa,
            "facing": f_approach,
            "keys": [
                {"f": start_f, "at": fa, "facing": f_approach},
                {"f": takeoff_f, "at": [tx, fa[1], tz], "facing": f_approach},
                {"f": f"{takeoff_f}+3" if isinstance(takeoff_f, str) else int(takeoff_f) + 3, "at": [tx, lift, tz], "facing": f_approach},
                {"f": peak_f, "at": [mx, round(float(peak_y), 3), mz], "facing": f_approach},
                {"f": end_f, "at": la, "facing": f_end},
            ],
        }

    def _mean_x(self, figs: dict) -> float | None:
        xs = []
        for spec in figs.values():
            at = spec.get("at") or (spec.get("walk", {}).get("via") or [None])[0]
            if isinstance(at, list) and len(at) >= 1:
                xs.append(float(at[0]))
        return sum(xs) / len(xs) if xs else None

    def _midpoint(self, figs: dict, subj) -> list[float]:
        if isinstance(subj, dict):
            if isinstance(subj.get("at"), (list, tuple)) and len(subj["at"]) == 3:
                return [round(float(v), 2) for v in subj["at"]]
            if isinstance(subj.get("box"), (list, tuple)) and len(subj["box"]) == 2:
                a, b = subj["box"][0], subj["box"][1]
                return [round(0.5 * (float(a[0]) + float(b[0])), 2), round(min(float(a[1]), float(b[1])), 2), round(0.5 * (float(a[2]) + float(b[2])), 2)]
            if isinstance(subj.get("targets"), (list, tuple)):
                pts = []
                for it in subj["targets"]:
                    if isinstance(it, str) and it in figs:
                        at = figs[it].get("at") or (figs[it].get("walk", {}).get("via") or [None])[0]
                        if isinstance(at, list) and len(at) == 3:
                            pts.append(at)
                    elif isinstance(it, (list, tuple)) and len(it) == 3:
                        pts.append([float(v) for v in it])
                if pts:
                    return [round(sum(p[0] for p in pts) / len(pts), 2), round(min(p[1] for p in pts), 2), round(sum(p[2] for p in pts) / len(pts), 2)]
        ids = []
        if isinstance(subj, str):
            if subj.startswith("two:"):
                ids = [x.strip() for x in subj[4:].split(",") if x.strip()]
            elif subj.startswith("group:"):
                ids = [x.strip() for x in subj[6:].split(",") if x.strip()]
            elif subj.startswith("face:"):
                ids = [subj[5:].strip()]
            else:
                ids = [subj]
        pts = []
        for fid in ids:
            spec = figs.get(fid)
            if spec:
                at = spec.get("at") or (spec.get("walk", {}).get("via") or [None])[0]
                if isinstance(at, list) and len(at) == 3:
                    pts.append(at)
        if not pts:
            for spec in figs.values():
                at = spec.get("at") or (spec.get("walk", {}).get("via") or [None])[0]
                if isinstance(at, list) and len(at) == 3:
                    pts.append(at)
                    break
        if not pts:
            return [0.0, 0.0, 4.5]
        return [round(sum(p[0] for p in pts) / len(pts), 2), round(min(p[1] for p in pts), 2), round(sum(p[2] for p in pts) / len(pts), 2)]

    def add_shot(self, sid: str, *, set_name: str | None = None,
                 subject=None, shot: str = "three_quarter", blend: float = 0.22,
                 fov: float | None = None, fov_to: float | None = None,
                 elevation: float | None = None, elevation_to: float | None = None,
                 azimuth: float | None = None, azimuth_to: float | None = None,
                 roll: float | None = None, roll_to: float | None = None,
                 min_d: float = 3.2, headroom: float | None = None,
                 figs: dict | None = None, acts: dict | None = None,
                 props: list | None = None, held: dict | None = None, raw: dict | None = None,
                 compose: dict | None = None, shake: list | None = None,
                 speedlines: dict | None = None, cut: bool = False,
                 wipe_out: bool = False, wipe_in: bool = False,
                 wipe_az_in: float = 48.0, wipe_az_out: float = -78.0,
                 card: str | None = None,
                 actions: list[dict] | None = None,
                 sub_shots: list[dict] | None = None,
                 media: list[dict] | None = None,
                 fit: bool | None = None,
                 frame: list[str] | None = None,
                 cam_overrides: dict | None = None) -> None:
        figs = {k: dict(v) for k, v in (figs or {}).items()}
        acts = {k: [dict(a) for a in v] for k, v in (acts or {}).items()}
        # Contract law 5 (safety net): a line that quotes an actor gets a `talk` act on that actor
        # unless the author already keyed one. This is the difference between a film and a
        # ventriloquist dummy; authors may still override by keying talk themselves.
        cue_txt = self._cues.get(sid)
        raw = {k: v for k, v in (raw or {}).items()}
        if media:
            media_list = [dict(m) for m in media]
            if self.slug:
                src_json = Path(__file__).resolve().parents[1] / "projects" / self.slug / "media" / "sources.json"
                if src_json.is_file():
                    try:
                        s_items = json.loads(src_json.read_text(encoding="utf-8")).get("items") or {}
                        for mi in media_list:
                            if mi.get("kind") == "video" and "durationSec" not in mi:
                                ms = str(mi.get("src") or "").removeprefix("media/")
                                meta = s_items.get(ms) or s_items.get(Path(ms).name)
                                if isinstance(meta, dict) and meta.get("durationSec"):
                                    mi["durationSec"] = float(meta["durationSec"])
                    except Exception:
                        pass
            raw["media"] = media_list
        clean_props: list[dict] = []
        held_map = {k: list(v) for k, v in (raw.get("held") or {}).items()}
        for h_actor, h_spec in (held or {}).items():
            if isinstance(h_spec, str):
                h_seq = [{"f": 0, "item": h_spec}]
            elif isinstance(h_spec, dict):
                h_seq = [dict(h_spec)]
            elif isinstance(h_spec, list):
                h_seq = [dict(x) for x in h_spec if isinstance(x, dict)]
            else:
                h_seq = []
            if h_seq:
                held_map[h_actor] = h_seq
                first_it = str(h_seq[0].get("item") or "").strip().lower()
                if first_it == "shield":
                    _ensure_shield_remotion_act(acts, h_actor, h_seq[0].get("f", 0), h_seq[1].get("f") if len(h_seq) > 1 and not h_seq[1].get("item") else None)
                elif (
                    first_it
                    and not first_it.startswith("fx:")
                    and first_it not in NON_DRAWABLE_ITEMS
                    and not any(
                        isinstance(ep, dict) and ep.get("heldBy") == h_actor and ep.get("item") == first_it
                        for ep in (props or [])
                    )
                ):
                    clean_props.append({"id": f"held-{re.sub(r'[^a-z0-9]+', '-', h_actor.lower()).strip('-')}-{re.sub(r'[^a-z0-9]+', '-', first_it.lower()).strip('-')}", "item": first_it, "heldBy": h_actor})
        for p in (props or []):
            pd = dict(p)
            hold_f = pd.pop("_hold_f", 0)
            hold_to = pd.pop("_hold_to", None)
            shield_block = bool(pd.pop("_shield_block", False))
            it = str(pd.get("item") or "").strip().lower()
            hb = pd.get("heldBy")
            if it.startswith("fx:"):
                if not hb:
                    raise ValueError(f"Shot {sid}: fx item '{it}' cannot be in VoxelSet props without 'heldBy'; use raw.fxProps instead.")
                if hb not in held_map:
                    seq = [{"f": hold_f, "item": it}]
                    if hold_to is not None:
                        seq.append({"f": hold_to})
                    held_map[hb] = seq
            else:
                if it and not re.fullmatch(r"[a-z0-9_]+", it):
                    raise ValueError(f"Shot {sid}: prop item '{it}' must match ^[a-z0-9_]+$ for VoxelSet validation.")
                if it in NON_DRAWABLE_ITEMS:
                    if hb:
                        # Auto-route special-renderer hand items (e.g. shield) into raw.held instead of crashing mc-stage!
                        if hb not in held_map or not any(isinstance(e, dict) and e.get("item") == it for e in held_map.get(hb, [])):
                            seq = [{"f": hold_f, "item": it}]
                            if hold_to is not None:
                                seq.append({"f": hold_to})
                            held_map[hb] = seq
                        if it == "shield":
                            _ensure_shield_remotion_act(acts, hb, hold_f, hold_to, block=shield_block)
                        continue
                    if it in NON_DRAWABLE_CONTAINER_ITEMS:
                        raise ValueError(
                            f"Shot {sid}: item='{it}' has a special renderer and crashes mc-stage (PROP_NOT_DRAWABLE)! "
                            "Use props=[{'id': 'box', 'chest': True, 'at': [x,y,z], 'open': [[0,0],[f,0.9]]}] or raw.chests=[...] (NEVER swap a chest for 'barrel'!)."
                        )
                    if it == "shield":
                        raise ValueError(
                            f"Shot {sid}: item='shield' cannot be placed in VoxelSet props (PROP_NOT_DRAWABLE)! "
                            "Use props=[shield_equip('<actor>')] or raw.held={'<actor>': [{'f': 0, 'item': 'shield'}]}."
                        )
                    raise ValueError(
                        f"Shot {sid}: item='{it}' has a special renderer and crashes mc-stage (PROP_NOT_DRAWABLE)! "
                        "Use a blockProp helper (visible_bed/visible_chest/...) or pass heldBy via hold_item('<actor>', '<item>')."
                    )
                clean_props.append(pd)
                # Auto-sync every held prop into raw.held[hb] so Tester HTML & Remotion ALWAYS lock it to the hand!
                if hb and it and hb not in held_map:
                    seq = [{"f": hold_f, "item": it}]
                    if hold_to is not None:
                        seq.append({"f": hold_to})
                    held_map[hb] = seq
        for h_actor, h_seq in list(held_map.items()):
            for hi_idx, h_entry in enumerate(h_seq):
                if isinstance(h_entry, dict) and str(h_entry.get("item") or "").strip().lower() == "shield":
                    nxt_off = h_seq[hi_idx + 1].get("f") if hi_idx + 1 < len(h_seq) and isinstance(h_seq[hi_idx + 1], dict) and not h_seq[hi_idx + 1].get("item") else None
                    _ensure_shield_remotion_act(acts, h_actor, h_entry.get("f", 0), nxt_off)
                    break
        if held_map:
            raw["held"] = held_map
        props = clean_props
        for idx_it, raw_it in enumerate(raw.get("items") or []):
            if isinstance(raw_it, dict) and raw_it.get("item") in ("chest", "trapped_chest", "ender_chest", "shulker_box"):
                bad_it = raw_it["item"]
                raise ValueError(
                    f"Shot {sid}: raw.items[{idx_it}] item='{bad_it}' has a special renderer and fails mc-stage (PROP_NOT_DRAWABLE)! "
                    "Use props=[{'id': 'box', 'chest': True, 'at': [x,y,z], 'open': [[0,0],[f,0.9]]}] or raw.chests=[...] (NEVER swap a chest for 'barrel'!)."
                )

        # Auto-resolve "prev" coordinates/facing, tag/unarmed shorthands, walk["frames"] = [f0, f1], and "keys" start pos
        for fid, fspec in figs.items():
            _cf_tag = (self.cast.get(fid) or {}).get("tag")
            _tag_val = fspec.pop("tag", None)
            if _tag_val is None and _cf_tag and _cf_tag is not False:
                _tag_val = _cf_tag
            if _tag_val:
                acts.setdefault(fid, [])
                if not any(a.get("kind") == "tag" for a in acts[fid]):
                    acts[fid].insert(0, {"kind": "tag", "f": 0, "text": str(_tag_val), "len": 999})
            if fspec.pop("unarmed", False):
                _held_map = {k: list(v) for k, v in (raw.get("held") or {}).items()}
                _held_map.setdefault(fid, [{"f": 0, "item": None}])
                raw["held"] = _held_map
            if fspec.get("at") == "prev":
                if fid not in self._prev_end_pos:
                    raise ValueError(f"Shot {sid}: '{fid}' used at='prev' but did not exist in the previous shot!")
                fspec["at"] = list(self._prev_end_pos[fid])
            if isinstance(fspec.get("walk"), dict):
                fspec["walk"] = dict(fspec["walk"])
                via = list(fspec["walk"].get("via") or [])
                if via and via[0] == "prev":
                    if fid not in self._prev_end_pos:
                        raise ValueError(f"Shot {sid}: '{fid}' used walk.via[0]='prev' but did not exist in the previous shot!")
                    via[0] = list(self._prev_end_pos[fid])
                    fspec["walk"]["via"] = via
                if "at" not in fspec and via and isinstance(via[0], list):
                    fspec["at"] = list(via[0])
            if "at" not in fspec and isinstance(fspec.get("keys"), list) and fspec["keys"]:
                k0 = fspec["keys"][0]
                if "at" in k0:
                    fspec["at"] = k0["at"]
                if "facing" not in fspec and "facing" in k0:
                    fspec["facing"] = k0["facing"]
            w = fspec.get("walk")
            if isinstance(w, dict):
                fspec["walk"] = dict(w)
                if "frames" in fspec["walk"]:
                    fr = fspec["walk"].pop("frames")
                    via = fspec["walk"].get("via") or []
                    if isinstance(fr, (list, tuple)) and len(fr) >= 2:
                        fspec["walk"].setdefault("start", int(fr[0]))
                        dist = sum(math.dist(via[i], via[i + 1]) for i in range(max(0, len(via) - 1)) if isinstance(via[i], list) and isinstance(via[i + 1], list))
                        if dist > 0 and "speed" not in fspec["walk"]:
                            fspec["walk"]["speed"] = round(max(0.04, dist / max(1, int(fr[1]) - int(fr[0]))), 4)
                _via_w = fspec["walk"].get("via") or []
                _spd_w = float(fspec["walk"].get("speed") or 0.075)
                _dist_w = _walk_total_dist(_via_w)
                _allow_tm = bool(fspec.pop("allow_treadmill", False)) or ("allow_treadmill" in (raw.get("tags") or []))
                if self._fw_ver() >= 4 and not _allow_tm and len([p for p in _via_w if isinstance(p, (list, tuple)) and len(p) >= 3]) >= 2:
                    if _spd_w < 0.025:
                        raise ValueError(
                            f"Shot {sid}: '{fid}' walk speed={_spd_w} < 0.025 (walk-in-place treadmill!). "
                            "Use walk_path() with speed >= 0.045 or tag raw.tags=['allow_treadmill']."
                        )
                    if _dist_w < 0.25:
                        fspec.pop("walk", None)
                        if "at" not in fspec and _via_w and isinstance(_via_w[-1], (list, tuple)):
                            fspec["at"] = list(_via_w[-1])
                        print(
                            f"[safecraft WARN] Shot {sid}: '{fid}' walk displacement {_dist_w:.2f}m < 0.25m — "
                            "stripped walk gait (stationary idle) to prevent walk-in-place."
                        )
                    else:
                        fspec["walk"].setdefault("autoIdle", True)
                        if "stopF" not in fspec["walk"] and isinstance(fspec["walk"].get("start", 0), (int, float)) and _dist_w > 0 and _spd_w > 0:
                            fspec["walk"]["stopF"] = int(fspec["walk"].get("start", 0)) + max(1, math.ceil(_dist_w / _spd_w))
                else:
                    fspec["walk"].setdefault("autoIdle", True)
                    if "stopF" not in fspec["walk"] and isinstance(fspec["walk"].get("start", 0), (int, float)) and _dist_w > 0 and _spd_w > 0:
                        fspec["walk"]["stopF"] = int(fspec["walk"].get("start", 0)) + max(1, math.ceil(_dist_w / _spd_w))

        # Compile high-level physical interactions ("pickup", "handoff", "equip", "open_chest", "open_door")
        if actions:
            self._compile_actions(sid, actions, figs, acts, props, raw)

        # Auto-talk safety net (contract law 5): a quoted/dialogue line must move a mouth.
        # NEVER run on silent `simulation` episodes (no narration / no voiceover / no lip-flapping!).
        if self.topic != "simulation" and cue_txt and dc.quotes_are_spoken(cue_txt) and not raw.get("no_auto_talk"):
            if not any(a.get("kind") == "talk" for al in acts.values() for a in al):
                guess = self._framed_actor(subject, figs)
                if guess:
                    acts.setdefault(guess, []).append({"f": 0, "kind": "talk", "len": 9999})
                    print(f"[safecraft] Shot {sid}: auto-added 'talk' to '{guess}' (dialogue line, no mouth keyed).")

        # Guard 0: validate canonical act kinds, player-only crouch & facial expressions
        for afid, alist in acts.items():
            mob_type = str((self.cast.get(afid) or {}).get("mob") or "player")
            for a in alist:
                k = a.get("kind")
                if k in ACT_ALIASES:
                    k = ACT_ALIASES[k]
                    a["kind"] = k
                if self.topic == "simulation" and k == "talk" and "allow_talk" not in (raw.get("tags") or []):
                    raise ValueError(
                        f"Shot {sid}: 'talk' act on '{afid}' is forbidden in silent 'simulation' topic (ZERO narration!). "
                        "Show the action physically (lookUp, stomp, reach, pickup, throw, panicJump, crouch) + meme_face() snap!"
                    )
                if k not in CANONICAL_ACTS:
                    raise ValueError(
                        f"Shot {sid}: unknown act kind '{k}' on '{afid}'. "
                        "Common acts: talk, wave, point, crouch, sit, reach, headDrop, headShake, doubleTake, shrug, nod, expr, badge."
                    )
                if k in ("crouch", "crouchRun") and mob_type not in (
                    "player", "skeleton", "zombie", "zombie_villager", "pillager", "vindicator", "enderman", "villager", "wandering_trader",
                ):
                    raise ValueError(
                        f"Shot {sid}: '{k}' is not supported on quadruped/special mob '{afid}' (mob='{mob_type}')."
                    )
                if k == "carry" and not a.get("baby"):
                    raise ValueError(
                        f"Shot {sid}: 'carry' on '{afid}' requires 'baby' id — calling 'carry' without a baby crosses empty arms inward! "
                        "Use {'kind': 'hold', 'item': '...'} with props/held instead."
                    )
                if k == "expr":
                    raw_expr = str(a.get("expr") or "neutral")
                    if raw_expr in EXPR_ALIASES:
                        a["expr"] = EXPR_ALIASES[raw_expr]
                    elif raw_expr not in CANONICAL_EXPRS:
                        raise ValueError(
                            f"Shot {sid}: unknown expr '{raw_expr}' on '{afid}'. "
                            f"Use one of the 7 rendered 3D MobExpr values: {sorted(CANONICAL_EXPRS)}."
                        )
                if k in ("reach", "point", "punch", "place", "knock", "press") and isinstance(a.get("target"), list):
                    fspec = figs.get(afid, {})
                    fc = fspec.get("facing")
                    pos = fspec.get("at") or (fspec.get("walk", {}).get("via") or [None])[0]
                    tgt = a["target"]
                    if isinstance(fc, (int, float)) and isinstance(pos, list) and len(pos) >= 3 and len(tgt) >= 3:
                        dx, dz = float(tgt[0]) - float(pos[0]), float(tgt[2]) - float(pos[2])
                        if math.hypot(dx, dz) > 0.25:
                            rad = math.radians(float(fc))
                            dot = (-math.sin(rad) * dx + math.cos(rad) * dz) / math.hypot(dx, dz)
                            if dot < -0.05:
                                ideal = round(math.degrees(math.atan2(-dx, dz)))
                                raise ValueError(
                                    f"Shot {sid}: '{afid}' facing={fc} would break arm reaching backward to {tgt} "
                                    f"(remember 0=+Z, -90=+X right, +90=-X left! Set facing={ideal})."
                                )

        # Guard 1: forbid broken Crack.tsx floor box usage
        for cr in raw.get("cracks") or []:
            if "box" in cr or not cr.get("face") or not cr.get("from"):
                raise ValueError(
                    f"Shot {sid}: 'cracks' only draws on vertical wall faces (requires 'face' and 'from', NEVER 'box'). "
                    "Use ShotBuilder.floor_crack(x0, z0, x1, z1) for ground fissures!"
                )

        # Guard 2: ONLY override facing=0 on frontal flat wide/establishing single-actor shots so OTS, 3/4, rear, low/high & dynamic two:A,B stay truly 3D & framed!
        # Never force camera-facing when inspecting an in-scene prop (TV, phone, table, target_prop)!
        _raw_tags = list(raw.get("tags") or [])
        _prop_focus_shot = bool(raw.get("chatHud")) or any(
            isinstance(t, str) and (t.startswith(("looking_at_prop", "target_prop")) or t in ("phone_call", "tv_scene"))
            for t in _raw_tags
        )
        orig_subject = subject
        subj = subject or (next(iter(figs)) if figs else [0.0, 0.0, 4.5])
        if not _prop_focus_shot and shot in ("wide", "two_shot", "establishing", "macro_wide") and isinstance(subj, str) and not subj.startswith(("two:", "group:")):
            check_ids = [subj.replace("face:", "").strip()]
            if any(
                isinstance(figs.get(fid, {}).get("facing"), (int, float))
                and abs(float(figs[fid]["facing"])) > 82
                and not figs.get(fid, {}).get("walk")
                and not figs.get(fid, {}).get("keys")
                for fid in check_ids
            ):
                subj = {"at": self._midpoint(figs, subj), "facing": 0, "h": 2.2, "min_d": max(min_d, 4.2)}

        # Guard 2b: in a narrative film, actors look at OTHER actors/props (NOT dead-eyed into the camera lens!).
        # Only leave `look="cam"` when explicitly requested with `allow_fourth_wall` / `pov`.
        _cam_closeups = {"face_closeup", "reaction_closeup", "ecu_eye", "closeup"}
        _allow_sidelook = any(isinstance(t, str) and t == "allow_sidelook" for t in _raw_tags)
        if not _allow_sidelook and isinstance(orig_subject, str) and not orig_subject.startswith(("two:", "group:")) and shot in _cam_closeups:
            _sfid = orig_subject.replace("face:", "").strip()
            if _sfid in figs and not figs[_sfid].get("keys") and not figs[_sfid].get("walk"):
                _lk = figs[_sfid].get("look")
                if isinstance(_lk, str) and _lk != "cam" and _lk in figs:
                    _p_self = figs[_sfid].get("at") or [0.0, 0.0, 0.0]
                    _p_other = figs[_lk].get("at") or (figs[_lk].get("walk", {}).get("via") or [None])[0]
                    if isinstance(_p_self, list) and isinstance(_p_other, list) and len(_p_self) >= 3 and len(_p_other) >= 3:
                        _dx, _dz = float(_p_other[0]) - float(_p_self[0]), float(_p_other[2]) - float(_p_self[2])
                        _dist = math.hypot(_dx, _dz)
                        if _dist > 2.4 and abs(math.degrees(math.atan2(_dx, _dz))) > 55.0:
                            raise ValueError(
                                f"Shot {sid}: tight face closeup '{shot}' has '{_sfid}' looking away at off-screen '{_lk}' "
                                f"({_dist:.1f}m away). Switch to 'two_shot'/'over_shoulder' to show both, "
                                "or bring them closer / aim naturally at a visible prop/actor."
                            )

        # Guard 2b-sign: ensure sign/board `prop_closeup` sub-shots include `span` so 9:16 vertical phones never crop edges.
        _sign_pts_sb = [
            tx["at"] for tx in (raw.get("texts") or [])
            if isinstance(tx, dict) and isinstance(tx.get("at"), list) and len(tx["at"]) >= 3
        ]
        if _sign_pts_sb and sub_shots:
            for _ss in sub_shots:
                _sj = _ss.get("subject")
                if isinstance(_sj, dict) and isinstance(_sj.get("at"), list) and "span" not in _sj:
                    if any(math.dist(_sj["at"], sp) <= 1.8 for sp in _sign_pts_sb):
                        _sj["span"] = 2.0
                        _sj["h"] = max(float(_sj.get("h") or 1.2), 1.4)

        # Guard 2b-bis: ban back-of-head rear angles on single actors unless tagged 'allow_rear' (fw >= 4).
        _is_single_subj = isinstance(orig_subject, str) and not orig_subject.startswith(("two:", "group:"))
        if (
            self._fw_ver() >= 4
            and _is_single_subj
            and "allow_rear" not in _raw_tags
            and not any(isinstance(t, str) and t.startswith("allow_rear") for t in _raw_tags)
        ):
            if shot in ("over_shoulder", "ots_left", "ots_right", "ots_dialogue", "follow_rear"):
                raise ValueError(
                    f"Shot {sid}: '{shot}' on single actor '{orig_subject}' points at the actor's BACK! "
                    "Use 'three_quarter' / 'two_shot' / 'hero' / 'medium' from the front, frame both actors with 'two:a,b', "
                    "or add raw.tags=['allow_rear'] only for an intentional over-the-shoulder reveal."
                )
            if azimuth is not None and abs(float(azimuth)) > 85.0:
                raise ValueError(
                    f"Shot {sid}: azimuth={azimuth}° on single actor '{orig_subject}' puts the camera behind their BACK! "
                    "Keep single-actor shots in [-85°, +85°] (or add raw.tags=['allow_rear'])."
                )

        # Guard 2c: prevent frozen mannequin shots (STIFF_SHOT)
        _has_motion = any(
            bool(fspec.get("walk"))
            or (
                isinstance(fspec.get("keys"), list)
                and len(fspec["keys"]) >= 2
                and any(
                    isinstance(k.get("at"), list)
                    and isinstance(fspec["keys"][0].get("at"), list)
                    and math.dist(k["at"], fspec["keys"][0]["at"]) >= 0.15
                    for k in fspec["keys"][1:]
                )
            )
            for fspec in figs.values()
        )
        _PASSIVE_ACTS = {"expr", "badge", "glowing", "tag"}
        _has_acts = any(isinstance(a, dict) and a.get("kind") not in _PASSIVE_ACTS for v in acts.values() for a in (v or []))
        _has_raw_acts = any(isinstance(a, dict) and a.get("kind") not in _PASSIVE_ACTS for v in (raw.get("acts") or {}).values() for a in (v or []))
        _interactive_fx_keys = {
            "doors", "chests", "items", "fxProps", "blockProps", "waves", "shatter", "booms", "blockfx", "fires",
            "storm", "snowfall", "slumps", "snifferEggs", "eggs", "volley", "computers", "media",
            "toilets", "brains", "muscleGates", "pouches", "soulFlames", "tethers", "wallClocks",
            "pours", "armor", "boots", "cracks", "bursts", "bolts", "lavaColumns", "lavapops",
            "embers", "mudTints", "makeupTints", "waterReflections", "arrows", "banners",
            "eyelids", "fadeBlack", "tradeGui", "craftGrid", "chatHud", "hud", "actionBar",
            "chickHud", "signs", "texts", "eyes", "glints", "worldMarks", "endToast",
        }
        _has_fx = bool(actions) or _has_raw_acts or any(bool(raw.get(k)) for k in _interactive_fx_keys)
        _is_cu = str(shot or "") in ("face_closeup", "reaction_closeup", "ecu_eye", "detail", "closeup")
        # A held breath is a real directing choice ("Then—"), so it can be asked for explicitly:
        # raw.tags ["held_beat"] on an empty-stage prop shot. Everything else still needs life.
        _held_beat = "held_beat" in (raw.get("tags") or [])
        if figs and not (_has_motion or _has_acts or _has_fx or (_is_cu and any(bool(v) for v in acts.values()))) and not _held_beat:
            raise ValueError(
                f"Shot {sid}: frozen mannequin / STATUE_EXPR_ONLY shot (passive expr/badge/sunDisc do not excuse zero physical motion/acts)! "
                "Add physical acting ('talk', 'crouch', 'headDrop', 'golemSmash', 'fallBack', etc.), movement ('walk'/'keys'), or interactive FX."
            )

        # NO hash-picked idle-filler injection (sigh/lookHands/hipsHands/shrug/patChest/armsCrossed/lean/headDrop):
        # weak models used to rely on ShotBuilder to "keep actors alive", which spammed unmotivated filler that
        # clashed with the narration. Authors (or beatkit) must now key motivated physical acts themselves;
        # reference_gate.FILLER_ACTING and ACT_DEAD_TAIL_FREEZE catch lazy/frozen shots instead of papering over them.
        # Facial expression parity (zombie-ref `expr=74/29` = 2.55/shot): motivate a facial expr from cue/card mood!
        if self._fw_ver() >= 4 and self.topic != "simulation" and figs:
            _has_any_expr = any(
                isinstance(_a, dict) and _a.get("kind") == "expr"
                for _alst in acts.values() if isinstance(_alst, list) for _a in _alst
            )
            if not _has_any_expr:
                _lead_id = next((k for k, v in figs.items() if not v.get("hidden")), None)
                _mood_txt = f"{card or ''} {cue_txt or ''}".lower()
                if _lead_id:
                    _auto_ex = (
                        "sad" if re.search(r"\b(?:sad|cry|cried|tears|alone|sorry|hurt|lost|miss|gone|died|empty|broken|dark|hungry|ate nothing|without)\b", _mood_txt)
                        else "shock" if re.search(r"\b(?:wait|what|no way|sudden|shock|gasp|froze|stared|grabbed|stole|boom|explod|crack|disappear)\b", _mood_txt)
                        else "angry" if re.search(r"\b(?:angry|mad|furious|hate|stole|cheat|greedy|lied|shout|yell|smashed|banned)\b", _mood_txt)
                        else "worried" if re.search(r"\b(?:worried|scared|afraid|fear|nervous|quiet|whisper|hide|hid|danger|warning|only one|never)\b", _mood_txt)
                        else "happy" if re.search(r"\b(?:smile|smiled|grin|laughed|happy|warm|kind|share|shared|gave|saved|bright|baked|together|friend|finally|home)\b", _mood_txt)
                        else "worried" if len(str(sid)) and (sum(ord(ch) for ch in str(sid)) % 3 == 0)
                        else "happy"
                    )
                    acts.setdefault(_lead_id, []).append({"kind": "expr", "f": 4, "expr": _auto_ex})

        # Guard 3: auto-adjust SoulFlames & Tethers lower when actors are sitting
        sitting = {fid for fid, lst in acts.items() if any(a.get("kind") in ("sit", "fallBack") for a in lst)}
        if raw.get("soulFlames"):
            new_flames = []
            for sf in raw["soulFlames"]:
                sf = dict(sf)
                if sf.get("actor") in sitting and "offset" not in sf:
                    sf["offset"] = [0, 0.34, 0.30]
                new_flames.append(sf)
            raw["soulFlames"] = new_flames
        if raw.get("tethers"):
            new_teth = []
            for th in raw["tethers"]:
                th = dict(th)
                if (th.get("fromActor") in sitting or th.get("toActor") in sitting) and "yOffset" not in th:
                    th["yOffset"] = 0.68
                new_teth.append(th)
            raw["tethers"] = new_teth

        # Guard 4: auto-add arrival exit tags on blended shots & airborne tags on vertical walks
        tags = list(raw.get("tags") or [])
        cur_x = self._mean_x(figs)
        is_cut = cut or not self.shots
        # Tight/directional solo shots (OTS, closeups, 3/4, low_angle, dutch, dolly_zoom) allow persistent companion edges/shoulders
        solo_subj_id = orig_subject.replace("face:", "") if isinstance(orig_subject, str) and not orig_subject.startswith("two:") else None
        full_exit_ids: set[str] = set()
        if solo_subj_id and shot in ("over_shoulder", "ots_left", "ots_right", "ots_dialogue", "face_closeup", "reaction_closeup", "ecu_eye", "dutch", "dolly_zoom", "low_angle", "high_angle", "three_quarter"):
            for fid in figs:
                if fid != solo_subj_id:
                    full_exit_ids.add(fid)
                    if not any(t == f"exit:{fid}" or t == f"exit:{fid}@0-end" or t.startswith(f"ignore:{fid}") for t in tags):
                        tags.append(f"exit:{fid}@0-end")
        if not is_cut:
            for fid in figs:
                if fid not in full_exit_ids and not any(t.startswith(f"exit:{fid}@") or t == f"exit:{fid}" for t in tags):
                    tags.append(f"exit:{fid}@0-18")
        if wipe_out or wipe_in:
            if "block_ecu" not in tags:
                tags.append("block_ecu")
            if solo_subj_id:
                tags.append(f"occluded:{solo_subj_id}@0-end")
            else:
                tags.append("occluded")
            for fid in figs:
                if fid not in full_exit_ids:
                    if wipe_in:
                        tags.append(f"exit:{fid}@0-10")
                    if wipe_out:
                        tags.append(f"exit:{fid}@end-9-end")
        for fid, fspec in figs.items():
            via = fspec.get("walk", {}).get("via") or []
            if len(via) >= 2 and any(abs(via[i][1] - via[0][1]) > 0.4 for i in range(1, len(via))):
                if not any(t.startswith(f"airborne:{fid}@") for t in tags):
                    tags.append(f"airborne:{fid}@0-end")
            fk_pts = [k.get("at") for k in (fspec.get("keys") or []) if isinstance(k, dict) and isinstance(k.get("at"), (list, tuple)) and len(k.get("at")) == 3]
            if len(fk_pts) >= 3:
                ys = [float(p[1]) for p in fk_pts]
                if max(ys) > max(ys[0], ys[-1]) + 0.35 and not any(t.startswith(f"airborne:{fid}@") for t in tags):
                    tags.append(f"airborne:{fid}@0-end")
        if tags:
            raw["tags"] = tags

        hr = headroom if headroom is not None else (0.28 if shot in ("wide", "two_shot", "establishing", "macro_wide", "overhead", "birds_eye", "crane_dive", "sky_jump") else 0.19)
        cam_obj: dict = {"shot": shot, "subject": subj, "headroom": hr}
        for k_name, v_val in (
            ("azimuth", azimuth), ("azimuthTo", azimuth_to),
            ("elevation", elevation), ("elevationTo", elevation_to),
            ("fov", fov), ("fovTo", fov_to),
            ("roll", roll), ("rollTo", roll_to),
        ):
            if v_val is not None:
                cam_obj[k_name] = v_val
        # Guard 2d: prevent impossible >125° owl-neck facing vs look conflicts (fw >= 4)
        if self._fw_ver() >= 4 and "allow_turn_back" not in _raw_tags:
            for _af_id, _af_spec in figs.items():
                _lk_v = _af_spec.get("look")
                if _lk_v is None or _lk_v == "cam" or _lk_v == _af_id:
                    continue
                _via_a = (_af_spec.get("walk") or {}).get("via") or []
                _pos_a = _af_spec.get("at") or (_via_a[0] if _via_a else None)
                if not (isinstance(_pos_a, list) and len(_pos_a) >= 3):
                    continue
                _tgt_a = None
                if isinstance(_lk_v, str) and _lk_v in figs:
                    _tvia = (figs[_lk_v].get("walk") or {}).get("via") or []
                    _tgt_a = figs[_lk_v].get("at") or (_tvia[0] if _tvia else None)
                elif isinstance(_lk_v, (list, tuple)) and len(_lk_v) >= 3:
                    _tgt_a = list(_lk_v)
                if not (isinstance(_tgt_a, (list, tuple)) and len(_tgt_a) >= 3):
                    continue
                _dx_l = float(_tgt_a[0]) - float(_pos_a[0])
                _dz_l = float(_tgt_a[2]) - float(_pos_a[2])
                if math.hypot(_dx_l, _dz_l) < 0.8:
                    continue
                _want_yaw = round(-math.degrees(math.atan2(_dx_l, _dz_l)), 1)
                _has_move = bool(_af_spec.get("walk")) or (isinstance(_af_spec.get("keys"), list) and len(_af_spec["keys"]) >= 2)
                if _has_move and len(_via_a) >= 2 and isinstance(_via_a[0], list) and isinstance(_via_a[-1], list):
                    _mv_dx = float(_via_a[-1][0]) - float(_via_a[0][0])
                    _mv_dz = float(_via_a[-1][2]) - float(_via_a[0][2])
                    _mv_dist = math.hypot(_mv_dx, _mv_dz)
                    if _mv_dist >= 0.40:
                        _tags_l = {str(t).lower() for t in (raw.get("tags") or [])}
                        _a_kinds_l = {str(a.get("kind") or "") for a in (acts.get(_af_id) or []) if isinstance(a, dict)}
                        _walk_yaw = round(-math.degrees(math.atan2(_mv_dx, _mv_dz)), 1)
                        if not (_tags_l & {"allow_strafe", "allow_moonwalk", "backstep", "hug"}) and "backWalk" not in _a_kinds_l:
                            _cur_f = _af_spec.get("facing")
                            _diff_w = abs(((_walk_yaw - float(_cur_f) + 180.0) % 360.0) - 180.0) if isinstance(_cur_f, (int, float)) else 999.0
                            if _diff_w > 70.0:
                                _af_spec["facing"] = _walk_yaw
                        _body_yaw = float(_af_spec["facing"]) if isinstance(_af_spec.get("facing"), (int, float)) else _walk_yaw
                        _diff_l = abs(((_want_yaw - _body_yaw + 180.0) % 360.0) - 180.0)
                        if _diff_l > 125.0:
                            _af_spec.pop("look", None)
                            print(f"[safecraft] Shot {sid}: dropped owl-neck look='{_lk_v}' on moving '{_af_id}' ({_diff_l:.0f}° behind heading).")
                elif not _has_move and isinstance(_af_spec.get("facing"), (int, float)):
                    _body_yaw = float(_af_spec["facing"])
                    _diff_l = abs(((_want_yaw - _body_yaw + 180.0) % 360.0) - 180.0)
                    if _diff_l > 125.0:
                        _reach_bad = any(
                            isinstance(_a_r.get("target"), list) and len(_a_r["target"]) >= 3
                            and (
                                -math.sin(math.radians(_want_yaw)) * (float(_a_r["target"][0]) - float(_pos_a[0]))
                                + math.cos(math.radians(_want_yaw)) * (float(_a_r["target"][2]) - float(_pos_a[2]))
                            ) < -0.05
                            for _a_r in (acts.get(_af_id) or [])
                            if isinstance(_a_r, dict) and _a_r.get("kind") in ("reach", "point", "punch", "place", "knock", "press")
                        )
                        if not _reach_bad:
                            _af_spec["facing"] = _want_yaw
                            print(f"[safecraft] Shot {sid}: auto-turned '{_af_id}' facing {_body_yaw:.0f}° -> {_want_yaw:.0f}° to match look='{_lk_v}'.")

        # Forward signature high-energy SHOT_PRESETS defaults straight into autokey.json (so tester.py --raw & Remotion stay 1:1!)
        # AND emit raw.whip automatically on whip_pan / whip sub-shots!
        _sig_presets = {
            "birds_eye":       {"azimuth": -18.0, "azimuthTo": 18.0, "elevation": 70.0, "elevationTo": 50.0, "fov": 52.0, "fovTo": 45.0, "ease": "linear"},
            "crane_dive":      {"azimuth": -22.0, "azimuthTo": 18.0, "elevation": 64.0, "elevationTo": 12.0, "fov": 54.0, "fovTo": 44.0, "ease": "cubicOut"},
            "sky_jump":        {"azimuth": -20.0, "azimuthTo": 16.0, "elevation": -14.0, "elevationTo": -6.0, "fov": 50.0, "fovTo": 42.0, "ease": "linear"},
            "quote_punch":     {"azimuth": 28.0,  "azimuthTo": 10.0, "elevation": 8.0,  "elevationTo": 5.0,  "fov": 45.0, "fovTo": 37.0, "ease": "expoOut"},
            "punch_in":        {"move": "snap_zoom", "azimuth": 0.0, "azimuthTo": 0.0, "elevation": 4.0, "elevationTo": 2.0, "fov": 48.0, "fovTo": 34.0, "ease": "expoOut"},
            "gag_snap":        {"move": "snap_zoom", "azimuth": 6.0, "azimuthTo": 0.0, "elevation": 3.0, "elevationTo": 1.0, "fov": 46.0, "fovTo": 32.0, "ease": "expoOut"},
            "tilt_up":         {"azimuth": 0.0, "azimuthTo": 0.0, "elevation": -8.0, "elevationTo": 26.0, "fov": 48.0, "fovTo": 48.0, "ease": "cubicOut"},
            "tilt_drop":       {"azimuth": 0.0, "azimuthTo": 0.0, "elevation": 30.0, "elevationTo": 2.0, "fov": 50.0, "fovTo": 44.0, "ease": "expoOut"},
            "whip_pan":        {"azimuth": 18.0,  "azimuthTo": 72.0, "elevation": 4.0,  "elevationTo": 4.0,  "fov": 48.0, "fovTo": 44.0, "ease": "expoIn"},
            "pull_back":       {"azimuth": 18.0,  "azimuthTo": -18.0,"elevation": 4.0,  "elevationTo": 14.0, "fov": 40.0, "fovTo": 52.0, "ease": "cubicOut"},
            "macro_spectacle": {"azimuth": -28.0, "azimuthTo": 22.0, "elevation": 28.0, "elevationTo": 10.0, "fov": 58.0, "fovTo": 46.0, "ease": "linear"},
        }
        if shot in _sig_presets and self._fw_ver() >= 4:
            for _pk, _pv in _sig_presets[shot].items():
                if _pk not in cam_obj:
                    cam_obj[_pk] = _pv
            if shot == "whip_pan":
                raw.setdefault("whip", []).append({"f": 0, "len": 8, "dir": "h", "amt": 1.0})
            if shot in ("crane_dive", "birds_eye") and elevation is not None and float(elevation) < 28.0:
                print(f"[safecraft WARN] Shot {sid}: elevation={elevation} overrides '{shot}' high sweep (expected ~{_sig_presets[shot]['elevation']:.0f}°) — remove elevation= override!")
        # Camera motion defaults:
        #   - simulation: NEVER inject slow lazy horizontal orbit pans! Lock tripod frame (move='cut', static_cam)
        #     or snap-zoom briskly on reaction closeups unless caller explicitly asked for camera movement.
        #   - narrative topics: rotate 4 distinct camera archetypes (diagonal push, vertical tilt drop, pull-back reveal,
        #     crisp axial dolly) instead of repeating the same 0 -> ±18° horizontal pan back and forth.
        _has_explicit_cam_move = bool(
            cam_overrides
            or sub_shots
            or raw.get("cam")
            or any(v is not None for v in (azimuth_to, elevation_to, fov_to, roll_to))
            or shot in _sig_presets
            or "static_cam" in tags
        )
        if not _has_explicit_cam_move and self._fw_ver() >= 4:
            _base_fov = float(fov) if fov is not None else (52.0 if shot in ("wide", "establishing", "birds_eye", "crane_dive") else 46.0)
            _base_az = float(azimuth) if azimuth is not None else 0.0
            if self.topic == "simulation":
                cam_obj["fov"] = _base_fov
                cam_obj["azimuth"] = _base_az
                if shot in ("reaction_closeup", "face_closeup", "prop_closeup"):
                    cam_obj["move"] = "snap_zoom"
                    cam_obj["fov"] = round(min(54.0, _base_fov + 6.0), 1)
                    cam_obj["fovTo"] = round(max(32.0, _base_fov - 6.0), 1)
                    cam_obj["ease"] = "expoOut"
                else:
                    cam_obj["move"] = "cut"
                    if "static_cam" not in tags:
                        tags.append("static_cam")
                    raw["tags"] = tags
            else:
                _arch = len(self.shots) % 4
                if _arch == 0:
                    # Archetype 0: diagonal push-in (fast ease, crisp depth)
                    cam_obj["fov"] = _base_fov
                    cam_obj["fovTo"] = round(max(35.0, _base_fov - 8.0), 1)
                    cam_obj["azimuth"] = _base_az
                    cam_obj["azimuthTo"] = round(_base_az + 14.0, 1)
                    cam_obj["ease"] = "cubicOut"
                    if elevation is None and shot not in ("birds_eye", "crane_dive", "overhead"):
                        cam_obj["elevation"] = -3.0 if shot in ("low_angle", "hero", "sky_jump") else 7.0
                        cam_obj["elevationTo"] = -8.0 if shot in ("low_angle", "hero", "sky_jump") else 3.0
                elif _arch == 1:
                    # Archetype 1: vertical drop / tilt (minimal sideways pan!)
                    cam_obj["fov"] = _base_fov
                    cam_obj["fovTo"] = round(max(36.0, _base_fov - 5.0), 1)
                    cam_obj["azimuth"] = _base_az
                    cam_obj["azimuthTo"] = round(_base_az + 2.0, 1)
                    cam_obj["ease"] = "cubicOut"
                    if elevation is None and shot not in ("birds_eye", "crane_dive", "overhead"):
                        cam_obj["elevation"] = -10.0 if shot in ("low_angle", "hero", "sky_jump") else 22.0
                        cam_obj["elevationTo"] = 4.0 if shot in ("low_angle", "hero", "sky_jump") else 5.0
                elif _arch == 2:
                    # Archetype 2: pull-back reveal (widens frame instead of endless zoom-in!)
                    cam_obj["fov"] = round(max(36.0, _base_fov - 5.0), 1)
                    cam_obj["fovTo"] = round(min(58.0, _base_fov + 6.0), 1)
                    cam_obj["azimuth"] = _base_az
                    cam_obj["azimuthTo"] = round(_base_az - 4.0, 1)
                    cam_obj["ease"] = "cubicOut"
                    if elevation is None and shot not in ("birds_eye", "crane_dive", "overhead"):
                        cam_obj["elevation"] = 3.5
                        cam_obj["elevationTo"] = 13.0
                else:
                    # Archetype 3: punchy axial dolly-in (almost pure forward depth, expoOut snap!)
                    cam_obj["fov"] = _base_fov
                    cam_obj["fovTo"] = round(max(34.0, _base_fov - 9.0), 1)
                    cam_obj["azimuth"] = _base_az
                    cam_obj["azimuthTo"] = round(_base_az - 2.0, 1)
                    cam_obj["ease"] = "expoOut"
                    if elevation is None and shot not in ("birds_eye", "crane_dive", "overhead"):
                        cam_obj["elevation"] = 2.5
                        cam_obj["elevationTo"] = -1.5
        # Guard 2e: auto-dodge non-subject actor cylinders along single-subject camera lens axis (CAM_INSIDE_ACTOR / CAM_OCCLUDED_BY_ACTOR)
        if (
            self._fw_ver() >= 4
            and not cam_overrides
            and not sub_shots
            and not raw.get("cam")
            and "static_cam" not in tags
            and isinstance(subj, str)
            and not subj.startswith(("two:", "group:"))
        ):
            _cs_id = subj.replace("face:", "").strip()
            _cs_spec = figs.get(_cs_id) or {}
            def _interp_fig_pos(_fs: dict, _u: float) -> list[float] | None:
                _via = (_fs.get("walk") or {}).get("via") or []
                _pts = [p for p in _via if isinstance(p, list) and len(p) >= 3]
                if not _pts:
                    _ks = [k.get("at") for k in (_fs.get("keys") or []) if isinstance(k, dict) and isinstance(k.get("at"), list) and len(k["at"]) >= 3]
                    _pts = _ks
                if not _pts:
                    _at = _fs.get("at")
                    return [float(_at[0]), float(_at[1]), float(_at[2])] if (isinstance(_at, list) and len(_at) >= 3) else None
                if len(_pts) == 1:
                    return [float(_pts[0][0]), float(_pts[0][1]), float(_pts[0][2])]
                _segs = [math.dist(_pts[i], _pts[i + 1]) for i in range(len(_pts) - 1)]
                _tot = sum(_segs)
                if _tot <= 1e-6:
                    return [float(_pts[0][0]), float(_pts[0][1]), float(_pts[0][2])]
                _goal = max(0.0, min(1.0, _u)) * _tot
                _acc = 0.0
                for _i, _sl in enumerate(_segs):
                    if _acc + _sl >= _goal or _i == len(_segs) - 1:
                        _t = (_goal - _acc) / max(1e-6, _sl)
                        _a, _b = _pts[_i], _pts[_i + 1]
                        return [float(_a[j]) + (float(_b[j]) - float(_a[j])) * _t for j in range(3)]
                    _acc += _sl
                return [float(_pts[-1][0]), float(_pts[-1][1]), float(_pts[-1][2])]
            _other_specs = [(_oid, _os, float((self.cast.get(_oid) or {}).get("h") or 1.8)) for _oid, _os in figs.items() if _oid != _cs_id]
            if _other_specs and _interp_fig_pos(_cs_spec, 0.0) is not None:
                _sh_c = float((self.cast.get(_cs_id) or {}).get("h") or 1.8)
                _href_c = min(2.15, max(0.9, _sh_c))
                _shot_mult = {
                    "wide": 2.9, "establishing": 3.2, "macro_wide": 3.5, "two_shot": 2.4,
                    "medium": 1.9, "three_quarter": 1.9, "closeup": 1.35, "face_closeup": 1.25,
                    "reaction_closeup": 1.3, "ecu_eye": 0.95, "low_angle": 1.9, "high_angle": 2.5,
                    "overhead": 3.2, "birds_eye": 3.6, "crane_dive": 3.4, "sky_jump": 2.3, "quote_punch": 1.6, "dutch": 1.9, "hero": 1.9, "pull_back": 2.4,
                }.get(shot, 1.9)
                _def_el_c = {"wide": 10, "establishing": 14, "high_angle": 30, "low_angle": -6, "hero": -4, "sky_jump": -12, "overhead": 56, "birds_eye": 68, "crane_dive": 62}.get(shot, 6)
                _el_c = math.radians(float(cam_obj.get("elevation", _def_el_c)))
                def _yaw_fig_at_u(_fs: dict, _u: float) -> float:
                    if isinstance(_fs.get("facing"), (int, float)):
                        return float(_fs["facing"])
                    _p0 = _interp_fig_pos(_fs, max(0.0, _u - 0.05))
                    _p1 = _interp_fig_pos(_fs, min(1.0, _u + 0.05))
                    if _p0 is not None and _p1 is not None and math.hypot(_p1[0] - _p0[0], _p1[2] - _p0[2]) > 0.05:
                        return -math.degrees(math.atan2(_p1[0] - _p0[0], _p1[2] - _p0[2]))
                    return 0.0
                _az0_c = float(cam_obj.get("azimuth", -16.0 if shot == "three_quarter" else 0.0))
                _az1_c = float(cam_obj.get("azimuthTo", _az0_c))
                def _cam_hits_other_at_u(_a0: float, _a1: float) -> bool:
                    for _u in (0.15, 0.5, 0.85):
                        _sp_u = _interp_fig_pos(_cs_spec, _u)
                        if _sp_u is None:
                            continue
                        _syaw_u = -math.radians(_yaw_fig_at_u(_cs_spec, _u))
                        _ly_c = _sp_u[1] + (_sh_c * 0.78 if ("closeup" in shot or shot == "ecu_eye") else _sh_c * 0.56)
                        _azu = _a0 + (_a1 - _a0) * _u
                        _th = _syaw_u + math.radians(_azu)
                        for _d_c in {_shot_mult * _href_c * (1.0 - 0.06 * _u), max(float(min_d or 3.2), _shot_mult * _href_c)}:
                            _cp = [
                                _sp_u[0] + math.cos(_el_c) * math.sin(_th) * _d_c,
                                max(0.45, _ly_c + math.sin(_el_c) * _d_c),
                                _sp_u[2] + math.cos(_el_c) * math.cos(_th) * _d_c,
                            ]
                            _rx, _ry, _rz = _sp_u[0] - _cp[0], _ly_c - _cp[1], _sp_u[2] - _cp[2]
                            _rl2 = _rx * _rx + _ry * _ry + _rz * _rz
                            for _oid, _os, _oh in _other_specs:
                                _op = _interp_fig_pos(_os, _u)
                                if _op is None:
                                    continue
                                if math.hypot(_cp[0] - _op[0], _cp[2] - _op[2]) < 0.82 and _op[1] - 0.15 <= _cp[1] <= _op[1] + _oh + 0.4:
                                    return True
                                if _rl2 > 0.25:
                                    _tt = ((_op[0] - _cp[0]) * _rx + (_op[1] + _oh * 0.55 - _cp[1]) * _ry + (_op[2] - _cp[2]) * _rz) / _rl2
                                    if 0.12 < _tt < 0.88:
                                        _qx, _qy, _qz = _cp[0] + _tt * _rx, _cp[1] + _tt * _ry, _cp[2] + _tt * _rz
                                        if math.hypot(_qx - _op[0], _qz - _op[2]) < 0.55 and _op[1] - 0.05 <= _qy <= _op[1] + _oh + 0.25:
                                            return True
                    return False
                if _cam_hits_other_at_u(_az0_c, _az1_c):
                    _delta_az = _az1_c - _az0_c
                    for _off in (28.0, -28.0, 44.0, -44.0, 62.0, -62.0, 72.0, -72.0):
                        _na0 = max(-72.0, min(72.0, _az0_c + _off))
                        _na1 = max(-78.0, min(78.0, _na0 + _delta_az))
                        if not _cam_hits_other_at_u(_na0, _na1):
                            cam_obj["azimuth"] = round(_na0, 1)
                            cam_obj["azimuthTo"] = round(_na1, 1)
                            print(f"[safecraft] Shot {sid}: auto-shifted camera azimuth {_az0_c:.0f}°->{_na0:.0f}° to clear non-subject actor cylinder.")
                            break
        if min_d and float(min_d) > 2.4:
            cam_obj["min_d"] = float(min_d)
        if not is_cut and self.shots:
            cam_obj["blend"] = blend
        if sub_shots:
            cam_overrides = dict(cam_overrides or {})
            norm_sub = []
            for ss in sub_shots:
                d_ss = dict(ss)
                for sk, ck in (
                    ("azimuth_to", "azimuthTo"),
                    ("elevation_to", "elevationTo"),
                    ("fov_to", "fovTo"),
                    ("roll_to", "rollTo"),
                    ("size_to", "sizeTo"),
                ):
                    if sk in d_ss and ck not in d_ss:
                        d_ss[ck] = d_ss.pop(sk)
                # Inherit signature preset sweeps inside sub_shots so raw Tester & Remotion stay 1:1!
                _ss_nm = str(d_ss.get("shot") or "")
                if _ss_nm in _sig_presets:
                    for _spk, _spv in _sig_presets[_ss_nm].items():
                        if _spk not in d_ss:
                            d_ss[_spk] = _spv
                norm_sub.append(d_ss)
            cam_overrides["shots"] = norm_sub
            for i in range(len(norm_sub) - 2):
                p0, p1, p2 = norm_sub[i].get("shot"), norm_sub[i + 1].get("shot"), norm_sub[i + 2].get("shot")
                if p0 and p0 == p1 == p2:
                    raise ValueError(f"Shot {sid}: sub_shots repeats '{p0}' 3 times in a row — vary sub-shot framing!")
            if self._fw_ver() >= 4:
                _existing_wf = {str(w.get("f")) for w in (raw.get("whip") or []) if isinstance(w, dict)}
                for _ss_i, _ss_p in enumerate(norm_sub):
                    if _ss_p.get("move") == "whip" or _ss_p.get("blur") or _ss_p.get("shot") == "whip_pan":
                        _wf_s = _ss_p.get("start", 0)
                        _wf_val: int | str | None = int(_wf_s) if isinstance(_wf_s, (int, float)) else (str(_wf_s) if _wf_s in ("mid", "end") else None)
                        if _wf_val is not None and str(_wf_val) not in _existing_wf:
                            raw.setdefault("whip", []).append({"f": _wf_val, "len": 8, "dir": str(_ss_p.get("dir", "h")), "amt": 1.0})
                            _existing_wf.add(str(_wf_val))
        if cam_overrides:
            cam_obj.update(cam_overrides)

        if wipe_out or wipe_in:
            # Wrap camera in multi-part whip wipe crossing foreground wood pillar for ~7 frames at wide orbit radius
            base_part = {k: v for k, v in cam_obj.items() if k != "blend"}
            parts = []
            if wipe_in:
                parts.append({"move": "whip", "size": "wide", "sizeTo": "wide", "subject": subj, "azimuth": float(wipe_az_in), "azimuthTo": float(azimuth if azimuth is not None else 18.0), "blur": True, "wipe": True, "start": 0, "end": 7, "ease": "expoOut"})
                base_part["start"] = 7
            else:
                base_part["start"] = 0
            if wipe_out:
                base_part["end"] = "end-7"
            parts.append(base_part)
            if wipe_out:
                end_az = float(azimuth_to if azimuth_to is not None else (azimuth if azimuth is not None else 18.0))
                parts.append({"move": "whip", "size": "wide", "sizeTo": "wide", "subject": subj, "azimuth": end_az, "azimuthTo": float(wipe_az_out), "blur": True, "wipe": True, "start": "end-7", "end": "end", "ease": "expoIn"})
            cam_obj = {"shots": parts, **({"blend": cam_obj["blend"]} if "blend" in cam_obj else {})}

        entry: dict = {
            "set": set_name or self.default_set,
            "cam": cam_obj,
            "figs": figs,
        }
        _ = card  # Shot Card metadata validated during planning; kept readable in build_autokey.py
        if cut:
            # A set change is already a hard cut in the renderer, so it does not spend the in-scene
            # cut budget; only a same-set jump does. (The budget exists to stop cut-cut-cut editing
            # inside one location, not to forbid a film from changing location.)
            same_set = self._prev_set == (set_name or self.default_set) and self._prev_set is not None
            # A montage is a deliberate run of short cuts (doors slamming, faces reacting). It is
            # allowed to run longer than the default editing budget, but it must say so out loud so
            # a lazy film cannot hide behind it.
            _budget = self.cfg["maxCuts"] * (3 if "montage" in (raw.get("tags") or []) else 1)
            _scene = "_scene" in (raw.get("tags") or [])
            if _scene:
                self._cuts = 0          # a declared scene boundary starts a fresh editing run
            elif same_set:
                self._cuts += 1
                if self._cuts > _budget:
                    raise ValueError(f"Shot {sid}: exceeds maxCuts={self.cfg['maxCuts']} for topic '{self.topic}'")
            else:
                self._cuts = 0          # a new location starts a fresh editing run
            entry["cut"] = True
        if props:
            entry["props"] = props
        if acts:
            entry["acts"] = acts
        if shake:
            entry["shake"] = shake
        if speedlines:
            if "keys" in speedlines:
                raw.setdefault("speedlines", dict(speedlines))
            else:
                amt = float(speedlines.get("amt", 0.65))
                sdir = str(speedlines.get("dir", speedlines.get("style", "up")))
                raw.setdefault("speedlines", {"dir": sdir, "keys": [[0, 0.0], [8, amt], [60, amt], [75, 0.0]]})
        if raw.get("bursts"):
            norm_b = []
            for b in raw["bursts"]:
                nb = dict(b)
                if "colors" not in nb:
                    c_one = nb.pop("color", "#ffffff")
                    nb["colors"] = [c_one]
                if "n" not in nb and "count" in nb:
                    nb["n"] = nb.pop("count")
                norm_b.append(nb)
            raw["bursts"] = norm_b
        for gl in raw.get("glints") or []:
            if not gl.get("actor"):
                raise ValueError(f"Shot {sid}: glints item requires 'actor' id (e.g. 'girl' or 'hero')")
        if raw:
            entry["raw"] = raw
        if compose is not None:
            entry["compose"] = compose
        else:
            ref_subj = sub_shots[0].get("subject", orig_subject) if sub_shots else (orig_subject if orig_subject is not None else subj)
            f_span = [0, sub_shots[0].get("end", "end")] if (sub_shots and isinstance(sub_shots[0].get("end"), (int, str))) else ([8, "end"] if not is_cut else None)
            see_items: list[dict] = []
            if isinstance(ref_subj, dict):
                if isinstance(ref_subj.get("at"), (list, tuple)) and len(ref_subj["at"]) == 3:
                    see_items.append({"at": [float(v) for v in ref_subj["at"]], "name": "target", **({"f": f_span} if f_span else {})})
                elif isinstance(ref_subj.get("targets"), (list, tuple)):
                    for idx_t, it in enumerate(ref_subj["targets"]):
                        if isinstance(it, str) and it in figs:
                            see_items.append({"id": it, **({"f": f_span} if f_span else {})})
                        elif isinstance(it, (list, tuple)) and len(it) == 3:
                            see_items.append({"at": [float(v) for v in it], "name": f"target{idx_t}", **({"f": f_span} if f_span else {})})
                elif isinstance(ref_subj.get("box"), (list, tuple)) and len(ref_subj["box"]) == 2:
                    a, b = ref_subj["box"][0], ref_subj["box"][1]
                    mid = [0.5 * (float(a[0]) + float(b[0])), 0.5 * (float(a[1]) + float(b[1])), 0.5 * (float(a[2]) + float(b[2]))]
                    see_items.append({"at": mid, "name": "box", **({"f": f_span} if f_span else {})})
            if not see_items:
                if isinstance(ref_subj, str) and ref_subj.startswith("two:"):
                    req_ids = [x.strip() for x in ref_subj[4:].split(",") if x.strip() in figs]
                elif isinstance(ref_subj, str) and ref_subj.startswith("group:"):
                    req_ids = [x.strip() for x in ref_subj[6:].split(",") if x.strip() in figs]
                elif isinstance(ref_subj, str):
                    k = ref_subj.replace("face:", "")
                    req_ids = [k] if k in figs else list(figs.keys())[:1]
                else:
                    req_ids = list(figs.keys())[:2]
                see_items = [{"id": fid, **({"f": f_span} if f_span else {})} for fid in req_ids]
            entry["compose"] = {"see": see_items, **({} if is_cut else {"open": False})}
        if frame is not None:
            entry["frame"] = [fid for fid in frame if fid in figs]
        elif entry.get("compose") and fit is not False:
            # Frame only the spoken/subject actors rather than yanking camera 25m out to cram every background extra in `figs`.
            see_ids = [it["id"] for it in (entry["compose"].get("see") or []) if it.get("id") and it["id"] in figs]
            if see_ids:
                entry["frame"] = see_ids
        if fit is not None:
            entry["fit"] = bool(fit)
        elif sub_shots or isinstance(orig_subject, dict):
            # cam_director already frames live multi-part sub_shots & point subjects cleanly without single-centroid fit() distortion.
            entry["fit"] = False

        # NO automatic hash-picked keep-alive tail (sigh/lookHands/hipsHands/shrug/patChest/armsCrossed/lean/headDrop).
        # Those random tail acts were the "filler acting" complaint: they did not match the narration beat.
        # Authors/beatkit must key motivated acts that carry through the shot; gates flag dead tails instead.
        if acts:
            entry["acts"] = acts

        # Warn on sudden cast disappearance, on-camera teleporting, or excessive same-spot scene reuse
        cur_set = set_name or self.default_set
        cur_figs = set(figs.keys())
        cur_pt = self._midpoint(figs, orig_subject or subject)
        cur_zone = (cur_set, round(cur_pt[0] / 10), round(cur_pt[2] / 10))
        self._zone_counts[cur_zone] = self._zone_counts.get(cur_zone, 0) + 1
        if cur_zone == self._prev_zone and not is_cut:
            self._zone_streak += 1
        else:
            self._zone_streak = 1
        if self._zone_streak >= 4:
            print(f"[safecraft WARN] Shot {sid}: {self._zone_streak} consecutive shots in the same area {cur_zone} — move to a distinct location so you don't reuse 1 scene over & over!")
        if not is_cut and self._prev_set == cur_set:
            missing_cast = {
                fid for fid in (self._prev_figs - cur_figs)
                if not any(a.get("kind") == "poof" for a in self._prev_acts.get(fid, []))
            }
            if missing_cast:
                raise ValueError(
                    f"Shot {sid}: CAST_POP — {sorted(missing_cast)} disappeared on camera inside '{cur_set}' without cut=True! "
                    "Keep characters persistent (e.g. 'at': 'prev') or set cut=True."
                )
            for fid in self._prev_figs & cur_figs:
                s0 = figs[fid].get("at") or (figs[fid].get("walk", {}).get("via") or [None])[0]
                p0 = self._prev_end_pos.get(fid)
                if isinstance(s0, list) and isinstance(p0, list) and len(s0) >= 3 and len(p0) >= 3:
                    jump = math.hypot(float(s0[0]) - float(p0[0]), float(s0[2]) - float(p0[2]))
                    if jump > 1.0:
                        raise ValueError(
                            f"Shot {sid}: '{fid}' teleported {jump:.1f}m ON CAMERA ({p0} -> {s0}) without cut=True! "
                            f"Either start at 'prev' ({p0}) and walk with 'walk': {{'via': ['prev', {s0}]}} or set cut=True."
                        )
        # Contract law 6: nobody stands still. A shot where every figure is a statue (no walk, no
        # keys, no act) is the "dead statue" film the owner keeps rejecting. Warn loudly here so the
        # author sees it while writing, in addition to preflight's FAIL.
        _is_move = lambda fs: bool(fs.get("walk")) or (isinstance(fs.get("keys"), list) and len(fs["keys"]) >= 2)
        _acting_ids = {fid for fid, al in acts.items() if al}
        _held = "held_beat" in (raw.get("tags") or [])
        if figs and not _held and not any(_is_move(fs) for fs in figs.values()) and not _acting_ids:
            print(
                f"[safecraft WARN] Shot {sid}: every figure is a statue (no walk, no keys, no act). "
                "Viewers read stills as 'the video is broken' — add acting, a step, or interactive FX."
            )
        _inert = [fid for fid, fs in figs.items() if fid not in _acting_ids and not _is_move(fs)]
        if len(_inert) >= 3 and len(figs) >= 4:
            print(
                f"[safecraft WARN] Shot {sid}: {len(_inert)} of {len(figs)} figures are inert props "
                f"({_inert}) — give the background crowd something to do (a turn, a step, a gesture)."
            )

        end_pos: dict[str, list[float]] = {}
        for fid, fspec in figs.items():
            via = fspec.get("walk", {}).get("via") or []
            keys = fspec.get("keys") or []
            ep = via[-1] if via else (keys[-1].get("at") if keys else None) or fspec.get("at")
            if isinstance(ep, list) and len(ep) >= 3:
                end_pos[fid] = [float(ep[0]), float(ep[1]), float(ep[2])]
        self._prev_end_pos = end_pos
        self._prev_acts = acts
        self._prev_zone = cur_zone
        self._prev_set = cur_set
        self._prev_figs = cur_figs
        eff_shot = (
            f"{sub_shots[0].get('shot', shot)}+{sub_shots[-1].get('shot', shot)}"
            if sub_shots and len(sub_shots) >= 2
            else shot
        )
        self._shot_presets.append(eff_shot)

        # Inline common-sense builder guard (catches bad raw.cam / prop-ID items RIGHT when author calls add_shot!)
        if self._fw_ver() >= 4 and self.topic != "simulation":
            _held_cs = raw.get("held") if isinstance(raw.get("held"), dict) else {}
            for _hid, _hseq in _held_cs.items():
                if isinstance(_hseq, list):
                    for _hev in _hseq:
                        if isinstance(_hev, dict) and isinstance(_hev.get("item"), str) and re.match(r"^prop-\d+[a-z]?-[a-z0-9_-]+$", _hev["item"], re.I):
                            raise ValueError(
                                f"Shot {sid}: PROP_ID_AS_ITEM — raw.held['{_hid}'] uses prop ID '{_hev['item']}' instead of a real item name (e.g. 'lantern', 'bone', 'bread')!"
                            )
            try:
                import common_sense as _cs
                _rh = _cs.check_shot_rear_cam(sid, entry)
                if _rh:
                    raise ValueError(
                        f"Shot {sid}: REAR_CAMERA_RAW [{_rh}] — raw.cam[0] stares straight at the BACK of every framed actor's head! "
                        "Move camera or turn actor `facing` toward camera-side (dot >= -0.25), or tag raw.tags=['allow_rear'] for an intentional OTS shot."
                    )
            except ValueError:
                raise
            except Exception:
                pass

        self.shots[sid] = entry
        if cur_x is not None:
            self._last_x = cur_x

    def write(self, proj_dir: Path, *, strict_common_sense: bool = False) -> Path:
        # Backfill spoken dialogue auto-talk even if ShotBuilder was constructed without `slug=` (NEVER for silent simulation!)
        if self.topic != "simulation" and not self._cues and (proj_dir / "narration.md").is_file():
            cues = dc.parse_narration(proj_dir / "narration.md")
            for sid, sentry in self.shots.items():
                cue_txt = cues.get(sid)
                raw = sentry.get("raw") or {}
                acts = sentry.get("acts") or {}
                figs = sentry.get("figs") or {}
                if cue_txt and dc.quotes_are_spoken(cue_txt) and not raw.get("no_auto_talk"):
                    if not any(a.get("kind") == "talk" for al in acts.values() for a in (al or [])):
                        guess = self._framed_actor((sentry.get("cam") or {}).get("subject"), figs)
                        if guess:
                            acts.setdefault(guess, []).append({"f": 0, "kind": "talk", "len": 9999})
                            sentry["acts"] = acts
                            print(f"[safecraft] Shot {sid}: auto-added 'talk' to '{guess}' (dialogue line, no mouth keyed).")
        if len(self.shots) >= 12 and self._zone_counts:
            top_cnt = max(self._zone_counts.values())
            if top_cnt > max(4, int(len(self.shots) * 0.45)):
                print(f"[safecraft WARN] Heavy scene reuse: {top_cnt}/{len(self.shots)} shots clustered in 1 area — spread beats across distinct sets/zones!")
        # Guard anti-repetition (>=3 consecutive identical presets banned per CAMERA-TECHNIQUES.md)
        for i in range(len(self._shot_presets) - 2):
            if self._shot_presets[i] == self._shot_presets[i + 1] == self._shot_presets[i + 2]:
                raise ValueError(
                    f"Cinematography anti-repetition failure: 3 consecutive '{self._shot_presets[i]}' shots! "
                    "Vary shot types (three_quarter, over_shoulder, ots_right, reaction_closeup, face_closeup, low_angle, high_angle, dutch)."
                )
        anim_dir = proj_dir / "anim"
        anim_dir.mkdir(parents=True, exist_ok=True)
        pjson = anim_dir / "project.json"
        fw_ver = 4
        if pjson.exists():
            try:
                _cur_cfg = json.loads(pjson.read_text(encoding="utf-8"))
                if _cur_cfg.get("frameworkVersion") is not None:
                    fw_ver = int(_cur_cfg["frameworkVersion"])
            except Exception:
                fw_ver = 4
        out = {
            "topic": self.topic,
            "frameworkVersion": fw_ver,
            "continuous": True,
            "maxCuts": self.cfg["maxCuts"],
            "shader": self.cfg["shader"],
            "cameraStyle": self.cfg["cameraStyle"],
            "captions": self.cfg["captions"],
            **({"width": int(self.cfg["width"]), "height": int(self.cfg["height"])} if "width" in self.cfg else {}),
            "cast": self.cast,
            "shots": self.shots,
        }
        autokey_path = anim_dir / "autokey.json"
        autokey_path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")

        # Keep project.json sections & shots.json cleanly synchronized
        sids = sorted(self.shots.keys(), key=_shot_sort_key)
        if pjson.exists() and sids:
            cfg = json.loads(pjson.read_text(encoding="utf-8"))
            cfg["frameworkVersion"] = max(int(cfg.get("frameworkVersion") or fw_ver), fw_ver)
            cfg["sections"] = {"1": [sids[0], sids[-1]]}
            pjson.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")

        sjson = anim_dir / "shots.json"
        if sids:
            existing = json.loads(sjson.read_text(encoding="utf-8")).get("shots", []) if sjson.exists() else []
            by_id = {s["id"]: s for s in existing}
            cues_map = dict(self._cues)
            if not cues_map and (proj_dir / "narration.md").is_file():
                try:
                    cues_map = dc.parse_narration(proj_dir / "narration.md")
                except Exception:
                    cues_map = {}
            is_sim = self.topic == "simulation"
            merged = []
            cursor_f = 0
            for idx, sid in enumerate(sids):
                shot_obj = self.shots.get(sid) or {}
                raw_obj = shot_obj.get("raw") or {}
                cam_obj = shot_obj.get("cam") or {}
                cam_preset = str(cam_obj.get("shot") or ("wide" if idx == 0 else "medium"))
                if sid in by_id and int(by_id[sid].get("b", 0)) > int(by_id[sid].get("a", 0)):
                    prev_rec = dict(by_id[sid])
                    dur_f = int(prev_rec["b"]) - int(prev_rec["a"]) + 1
                    prev_rec["a"] = cursor_f
                    prev_rec["b"] = cursor_f + dur_f - 1
                    if not prev_rec.get("cam") or prev_rec["cam"] == "wide":
                        prev_rec["cam"] = cam_preset
                    merged.append(prev_rec)
                    cursor_f += dur_f
                else:
                    raw_dur = raw_obj.get("dur")
                    if isinstance(raw_dur, (int, float)) and raw_dur >= 18:
                        dur_f = int(round(float(raw_dur)))
                    elif is_sim:
                        # Varied visual-gag rhythm (2.0s–4.5s) instead of flat 90f metronome
                        dur_f = (72, 96, 66, 114, 84, 126, 78, 102)[idx % 8]
                    else:
                        cue_txt = str(cues_map.get(sid) or "").strip()
                        n_words = len(cue_txt.split()) if cue_txt else 0
                        if n_words > 0:
                            # ~3.15 words/sec + brief breath, varied naturally by shot length
                            dur_f = max(48, min(145, int(round((n_words / 3.15 + 0.35) * 30.0))))
                        else:
                            dur_f = (66, 84, 58, 92, 74, 104)[idx % 6]
                    merged.append({
                        "id": sid,
                        "a": cursor_f,
                        "b": cursor_f + dur_f - 1,
                        "trans": "cut",
                        "cam": cam_preset,
                        "cues": [],
                    })
                    cursor_f += dur_f
            sjson.write_text(json.dumps({"fps": 30, "shots": merged}, indent=2) + "\n", encoding="utf-8")

        print(f"wrote {autokey_path} ({len(self.shots)} shots, synced project.json 1={sids[0]}..{sids[-1]})")

        if fw_ver >= 4 and self.topic != "simulation":
            for _di in distinct_cast_check(self.cast, raise_on_error=False):
                print(f"[safecraft CAST WARN] {_di}")

        # Run scripts/common_sense.py straight from safecraft.py so agents see (and block!) physical/visual lies at build time!
        if fw_ver >= 4 and len(sids) >= 8:
            try:
                import common_sense as _cs
                _cs_fails, _cs_warns = _cs.check_common_sense(proj_dir, ak=out, include_world_bounds=False)
                for _cw in _cs_warns[:8]:
                    print(f"[safecraft COMMON SENSE WARN] {_cw}")
                for _cf in _cs_fails[:12]:
                    print(f"[safecraft COMMON SENSE FAIL] {_cf}")
                if _cs_fails and (strict_common_sense or (len(sids) >= 12 and (proj_dir / "sets").is_dir() and any((proj_dir / "sets").glob("*.voxel.json")))):
                    raise ValueError(
                        f"safecraft.py blocked build ({len(_cs_fails)} common-sense FAILs)! Fix every item printed above:\n"
                        + "\n".join(_cs_fails[:10])
                    )
            except ValueError:
                raise
            except Exception:
                pass
        return autokey_path


# ------------------------------------------------------------------ 20 Ready-to-Drop-In Animation Templates + Face Presets
MC_FACE_EXPRS: tuple[str, ...] = (
    "neutral", "happy", "excited", "sad", "cry", "happy_tears",
    "shock", "worried", "angry", "determined", "scared", "confused",
    "smirk", "blink", "squint", "sleep",
)

ANIM_TEMPLATES: dict[str, list[dict]] = {
    "walk_cycle":       [{"kind": "walk", "f": 0, "len": 40}],
    "run_sprint":       [{"kind": "run", "f": 0, "len": 36}, {"kind": "expr", "f": 0, "expr": "determined"}],
    "sad_slouch_walk":  [{"kind": "walk", "f": 0, "len": 44}, {"kind": "headDrop", "f": 4, "len": 36}, {"kind": "expr", "f": 0, "expr": "sad"}],
    "idle_breathe":     [{"kind": "idle", "f": 0, "len": 48}, {"kind": "expr", "f": 0, "expr": "neutral"}],
    "wave_hello":       [{"kind": "wave", "f": 0, "len": 34}, {"kind": "expr", "f": 0, "expr": "happy"}],
    "hug_embrace":      [{"kind": "reach", "f": 0, "len": 36}, {"kind": "expr", "f": 0, "expr": "happy_tears"}],
    "sit_talk":         [{"kind": "sit", "f": 0, "len": 48}, {"kind": "talk", "f": 6, "len": 32}, {"kind": "expr", "f": 2, "expr": "neutral"}],
    "kneel_cry":        [{"kind": "kneel", "f": 0, "len": 48}, {"kind": "wipeBrow", "f": 10, "len": 28}, {"kind": "expr", "f": 0, "expr": "cry"}],
    "jump_cheer":       [{"kind": "jump", "f": 0, "len": 24}, {"kind": "armsUp", "f": 0, "len": 34}, {"kind": "expr", "f": 0, "expr": "excited"}],
    "reach_up_plead":   [{"kind": "armsUp", "f": 0, "len": 44}, {"kind": "lookUp", "f": 0, "len": 44}, {"kind": "expr", "f": 0, "expr": "happy_tears"}],
    "point_sky_shock":  [{"kind": "point", "f": 0, "len": 32}, {"kind": "lookUp", "f": 0, "len": 32}, {"kind": "expr", "f": 0, "expr": "shock"}],
    "wipe_tears":       [{"kind": "wipeBrow", "f": 0, "len": 30}, {"kind": "expr", "f": 0, "expr": "cry"}],
    "pat_chest_grief":  [{"kind": "patChest", "f": 0, "len": 30}, {"kind": "headDrop", "f": 8, "len": 24}, {"kind": "expr", "f": 0, "expr": "sad"}],
    "look_around_alert": [{"kind": "lookAround", "f": 0, "len": 36}, {"kind": "expr", "f": 0, "expr": "worried"}],
    "hand_offer_give":  [{"kind": "reach", "f": 0, "len": 28}, {"kind": "expr", "f": 0, "expr": "smirk"}],
    "head_drop_shame":  [{"kind": "headDrop", "f": 0, "len": 34}, {"kind": "expr", "f": 0, "expr": "sad"}],
    "nod_agree":        [{"kind": "nod", "f": 0, "len": 22}, {"kind": "expr", "f": 0, "expr": "determined"}],
    "cower_flinch":     [{"kind": "crouch", "f": 0, "len": 32}, {"kind": "armsUp", "f": 0, "len": 20}, {"kind": "expr", "f": 0, "expr": "scared"}],
    "shock_double_take": [{"kind": "doubleTake", "f": 0, "len": 26}, {"kind": "expr", "f": 0, "expr": "shock"}],
    "sneak_duck":       [{"kind": "duck", "f": 0, "len": 38}, {"kind": "expr", "f": 0, "expr": "squint"}],
}


def apply_anim(name: str, *, f: int = 0, length: int | None = None, expr: str | None = None, target: list[float] | None = None) -> list[dict]:
    """Return a ready-to-drop-in list of `acts` dicts from `ANIM_TEMPLATES` (`20` presets!)."""
    if name not in ANIM_TEMPLATES:
        raise ValueError(f"Unknown animation template '{name}'. Available: {sorted(ANIM_TEMPLATES)}")
    out: list[dict] = []
    for raw_act in ANIM_TEMPLATES[name]:
        a = dict(raw_act)
        a["f"] = int(f + int(a.get("f", 0)))
        if length is not None and "len" in a:
            a["len"] = int(length)
        if expr is not None and a.get("kind") == "expr":
            a["expr"] = expr
        if target is not None and a.get("kind") in ("reach", "point"):
            a["target"] = list(target)
        out.append(a)
    if expr is not None and not any(a.get("kind") == "expr" for a in out):
        out.append({"kind": "expr", "f": int(f), "expr": expr})
    return out
