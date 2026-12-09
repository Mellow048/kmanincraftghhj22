#!/usr/bin/env python3
"""Shot choreography for `in-this-town-i-laughed-at-my-dads-rabbit-boots`.

Re-anchors from `anim/shots.json` + `audio/timing.json` on every run (estimator before TTS, real Edge-TTS /
PocketSphinx spans after). Three top-level hard cuts: `07` (school drift), `18` (across the pass to the fort),
`35` (next morning gate); maxCuts = 3. Other set / far-zone jumps wrap part 1 in `move:"cut"` (`reset`).

Visual grammar:
  - Native humanoid armor (`raw.armor` + `raw.boots` exactDye): teller in oversized flopping IRON boots (scale 1.18,
    flop 0.35) through `27a`, then Mum's red-patched LEATHER pair (`#9a6238`) from `27b`; Dad in tan rabbit-hide
    leather (`#c9a06a`) with pale fur cuffs + brown patches; both hunters in full four-piece IRON.
  - `bootProps` = real 3D boot meshes on the gate hook, kicked-off silver pair, sinking pair in `30`.
  - Deep snow = `powder_snow` cells at y=-1 (top y=0.0). Pits are dug air cells over dark y=-2 stone, ringed by low
    `drift_collar` BlockProps so waist/chest-deep actors read ON vs THROUGH the white surface at phone size.
  - Hemp rope = per-link Lambert `BlockProp`s keyed between endpoint frames (no neon magic tether), plus coils & knots.
  - Ridge skeletons hold curved pixel bows (`BlockProp`) with two-hand `reach`/`hold`; `raw.arrows` land in powder
    around Dad's patched boots (`24`).
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402

PROJ = Path(__file__).resolve().parents[1]
FPS = 30

CAST = {
    "me": {"mob": "player", "skin": "wide/itt_kid", "h": 1.8, "scale": 0.86},
    "dad": {"mob": "player", "skin": "wide/mv_hero", "h": 1.8},
    "mum": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
    "guard1": {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
    "guard2": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "kid-a": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8, "scale": 0.78},
    "kid-b": {"mob": "player", "skin": "wide/itt_red", "h": 1.8, "scale": 0.76},
    "kid-c": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8, "scale": 0.80},
    "teacher": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "hunt1": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
    "hunt2": {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
    "thief": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
    "sk1": {"mob": "skeleton", "h": 1.95},
    "sk2": {"mob": "skeleton", "h": 1.95},
    "sk3": {"mob": "skeleton", "h": 1.95},
    "golem": {"mob": "iron_golem", "h": 2.7},
    "vill1": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
}

RABBIT = "#c9a06a"
FUR = "#efe4cf"
PATCH = "#7a4e2e"
MY_LEATHER = "#9a6238"
MY_PATCH = "#c94b3c"
HEMP = "#d9be85"
HEMP_DARK = "#b89a63"
IRON = "#d8e0ea"
IRON_DARK = "#8e9aa9"
SNOW_PUFF = ["#ffffff", "#eef4fb", "#dfe9f5"]

DAD_ARMOR = [{"f": 0, "tier": "leather", "pieces": ["boots"], "dye": RABBIT}]
ME_IRON_ARMOR = [{"f": 0, "tier": "iron", "pieces": ["boots"]}]
ME_LEATHER_ARMOR = [{"f": 0, "tier": "leather", "pieces": ["boots"], "dye": MY_LEATHER}]
KID_LEATHER = {
    "kid-a": [{"f": 0, "tier": "leather", "pieces": ["boots"], "dye": "#85572f"}],
    "kid-b": [{"f": 0, "tier": "leather", "pieces": ["boots"], "dye": "#a66b3d"}],
    "kid-c": [{"f": 0, "tier": "leather", "pieces": ["boots"], "dye": "#6f4a2c"}],
}
KID_BOOTS = {"kid-a": {"scale": 1.0}, "kid-b": {"scale": 1.0}, "kid-c": {"scale": 1.0}}
LIGHT_SNOW = {"density": 0.22, "drive": [0.5, -0.15], "size": 0.055, "radius": 18}


def face_to(pos: list[float], target: list[float]) -> float:
    dx, dz = target[0] - pos[0], target[2] - pos[2]
    if math.hypot(dx, dz) < 1e-4:
        return 0.0
    return round(math.degrees(math.atan2(-dx, dz)), 1)


def real_h(fid: str) -> float:
    c = CAST.get(fid) or {}
    return float(c.get("h", 1.8)) * float(c.get("scale", 1.0))


def eye_of(fid: str, at: list[float]) -> list[float]:
    return [at[0], round(at[1] + real_h(fid) * 0.88, 3), at[2]]


def box(size: list[float], *, tex: str | None = None, color: str | None = None,
        off: list[float] | None = None, uv: list[float] | None = None) -> dict:
    d: dict = {"size": size}
    if tex:
        d["tex"] = tex
    if color:
        d["color"] = color
    if off is not None:
        d["off"] = off
    if uv is not None:
        d["uv"] = uv
    return d


def bprop(at: list[float], boxes: list[dict], *, keys: list[dict] | None = None,
          f0: int | None = None, f1: int | None = None, facing: float | None = None) -> dict:
    if keys is None:
        k0: dict = {"f": 0, "at": at}
        if facing is not None:
            k0["facing"] = facing
        path = [k0]
    else:
        path = keys
    d: dict = {"path": path, "boxes": boxes}
    if f0 is not None:
        d["f0"] = f0
    if f1 is not None:
        d["f1"] = f1
    return d


def dented_helmet(at: list[float], *, keys: list[dict] | None = None, f0: int | None = None,
                  f1: int | None = None, facing: float = 0.0) -> dict:
    """Bottom-centre iron helmet with an unmistakable diagonal dark dent on its front-right crown."""
    boxes = [
        box([0.46, 0.28, 0.46], tex="block/iron_block", color="#cfd8e3", off=[0, 0.10, 0]),
        box([0.50, 0.09, 0.50], tex="block/iron_block", color="#aebac8", off=[0, 0.02, 0]),
        box([0.08, 0.15, 0.05], tex="block/iron_block", color="#9aa7b8", off=[0, 0.0, 0.245]),
        box([0.17, 0.065, 0.04], color="#5b6676", off=[0.10, 0.26, 0.235]),
        box([0.12, 0.06, 0.04], color="#748092", off=[0.145, 0.20, 0.236]),
        box([0.06, 0.05, 0.14], color="#5b6676", off=[0.235, 0.22, 0.12]),
    ]
    if keys is None:
        return bprop(at, boxes, f0=f0, f1=f1, facing=facing)
    return bprop(at, boxes, keys=keys, f0=f0, f1=f1)


def fur_cuffs(pos: list[float], *, scale: float = 1.0, facing: float = 0.0) -> dict:
    """Pale fur cuff + brown patch accents about feet point `pos` (for boot closeups / medium shots)."""
    s = scale
    boxes: list[dict] = []
    for sx in (-0.15, 0.15):
        boxes.append(box([0.26 * s, 0.08 * s, 0.27 * s], tex="block/white_wool", color=FUR, off=[sx * s, 0.27 * s, 0]))
        boxes.append(box([0.12 * s, 0.11 * s, 0.03 * s], tex="block/spruce_planks", color=PATCH, off=[(sx + 0.03) * s, 0.10 * s, 0.135 * s]))
    return bprop(pos, boxes, facing=facing)


def red_stitch(pos: list[float], *, scale: float = 1.0) -> dict:
    s = scale
    return bprop(pos, [
        box([0.11 * s, 0.10 * s, 0.03 * s], tex="block/red_wool", color=MY_PATCH, off=[-0.13 * s, 0.11 * s, 0.13 * s]),
        box([0.11 * s, 0.10 * s, 0.03 * s], tex="block/red_wool", color=MY_PATCH, off=[0.15 * s, 0.11 * s, 0.13 * s]),
    ])


def coil_prop(at: list[float], *, scale: float = 1.0, vertical: bool = True) -> dict:
    """Fat hemp rope coil (belt hip or ground)."""
    s = scale
    boxes: list[dict] = []
    for i, col in enumerate((HEMP, HEMP_DARK, HEMP)):
        o = (i - 1) * 0.055 * s
        if vertical:
            boxes.extend([
                box([0.34 * s, 0.06 * s, 0.07 * s], tex="block/hay_block", color=col, off=[0, 0.30 * s, o]),
                box([0.34 * s, 0.06 * s, 0.07 * s], tex="block/hay_block", color=col, off=[0, 0.0, o]),
                box([0.06 * s, 0.30 * s, 0.07 * s], tex="block/hay_block", color=col, off=[-0.14 * s, 0.03 * s, o]),
                box([0.06 * s, 0.30 * s, 0.07 * s], tex="block/hay_block", color=col, off=[0.14 * s, 0.03 * s, o]),
            ])
        else:
            r = (0.28 - i * 0.06) * s
            boxes.extend([
                box([2 * r, 0.06 * s, 0.06 * s], tex="block/hay_block", color=col, off=[0, i * 0.055 * s, r]),
                box([2 * r, 0.06 * s, 0.06 * s], tex="block/hay_block", color=col, off=[0, i * 0.055 * s, -r]),
                box([0.06 * s, 0.06 * s, 2 * r], tex="block/hay_block", color=col, off=[r, i * 0.055 * s, 0]),
                box([0.06 * s, 0.06 * s, 2 * r], tex="block/hay_block", color=col, off=[-r, i * 0.055 * s, 0]),
            ])
    return bprop(at, boxes)


def hip_coil(pos: list[float], side: int = -1) -> dict:
    return coil_prop([round(pos[0] + 0.32 * side, 3), round(pos[1] + 0.82, 3), round(pos[2] + 0.06, 3)], scale=0.85)


def stick_prop(keys: list[dict], *, length: float = 1.9) -> dict:
    """Long spruce testing stick; path point = bottom tip (boxes rise along +Y, tilt via `rot` keys)."""
    return bprop([0, 0, 0], [
        box([0.07, length, 0.07], tex="block/spruce_log", color="#c9a878", off=[0, 0, 0], uv=[1, 3]),
        box([0.085, 0.10, 0.085], tex="block/spruce_planks", color="#7c5b38", off=[0, length - 0.35, 0]),
    ], keys=keys)


def knot_prop(at: list[float]) -> dict:
    return bprop(at, [
        box([0.22, 0.14, 0.20], tex="block/hay_block", color=HEMP),
        box([0.14, 0.12, 0.24], tex="block/hay_block", color=HEMP_DARK, off=[0.02, 0.10, 0.02]),
        box([0.08, 0.20, 0.08], tex="block/hay_block", color=HEMP, off=[-0.08, -0.14, 0.04]),
    ])


def rope_links(a_keys: list[tuple[int, list[float]]], b_keys: list[tuple[int, list[float]]], *,
               n: int = 18, sag: float = 0.12, f0: int = 0, f1: int | None = None) -> list[dict]:
    """Lambert-lit hemp rope made of `n` link BlockProps interpolated between two keyed endpoints."""
    frames = [f for f, _ in a_keys]
    out: list[dict] = []
    for i in range(n):
        t = (i + 0.5) / n
        droop = math.sin(t * math.pi) * sag
        keys = []
        for (f, pa), (_, pb) in zip(a_keys, b_keys):
            keys.append({"f": f, "at": [
                round(pa[0] + (pb[0] - pa[0]) * t, 3),
                round(pa[1] + (pb[1] - pa[1]) * t - droop, 3),
                round(pa[2] + (pb[2] - pa[2]) * t, 3),
            ]})
        out.append(bprop([0, 0, 0], [box([0.11, 0.075, 0.11], tex="block/hay_block",
                                        color=HEMP if i % 2 == 0 else HEMP_DARK)], keys=keys, f0=f0, f1=f1))
    _ = frames
    return out


def drift_collar(x: float, z: float, *, y: float = 0.0, r: float = 0.55) -> list[dict]:
    """Low soft snow lumps around a sunken pit so the powder surface closes around the body."""
    specs = [(-r, 0.0, 0.50, 0.16, 0.55), (r, 0.0, 0.50, 0.14, 0.55),
             (0.0, -r, 0.55, 0.15, 0.48), (0.0, r, 0.55, 0.12, 0.46)]
    return [
        bprop([round(x + dx, 3), y - 0.02, round(z + dz, 3)],
              [box([w, h, d], tex="block/snow", color="#f6f9fd")])
        for dx, dz, w, h, d in specs
    ]


def puff(f: int, at: list[float], n: int = 12, speed: float = 1.2) -> dict:
    return {"f": f, "at": at, "colors": SNOW_PUFF, "n": n, "speed": speed}


def pixel_bow(at: list[float], *, facing: float = 90.0) -> dict:
    """Curved 3-piece bow + pale string; local +Z is the draw side."""
    return bprop(at, [
        box([0.06, 0.55, 0.06], tex="block/spruce_planks", color="#9c6b3c", off=[0, 0.35, 0]),
        box([0.06, 0.28, 0.06], tex="block/spruce_planks", color="#9c6b3c", off=[0, 0.85, 0.06]),
        box([0.06, 0.28, 0.06], tex="block/spruce_planks", color="#9c6b3c", off=[0, 0.12, 0.06]),
        box([0.025, 0.95, 0.025], color="#f2eee2", off=[0, 0.15, 0.15]),
    ], facing=facing)


def iron_toe_caps(keys: list[dict], *, pair: bool = True) -> list[dict]:
    """Silver toe-cap/strap accents parented alongside a pale `bootProp` so kicked-off / sinking boots read IRON."""
    out = []
    offsets = (-0.12, 0.12) if pair else (0.0,)
    for ox in offsets:
        shifted = [{"f": k["f"], "at": [round(k["at"][0] + ox, 3), round(k["at"][1] + 0.08, 3), round(k["at"][2] + 0.07, 3)]} for k in keys]
        out.append(bprop([0, 0, 0], [box([0.18, 0.09, 0.16], tex="block/iron_block", color=IRON_DARK)], keys=shifted))
    return out


def hook_pair(at: list[float], *, f0: int | None = None, f1: int | None = None, keys: list[dict] | None = None) -> dict:
    d: dict = {"pair": True, "dye": MY_LEATHER, "scale": 1.05, "path": keys or [{"f": 0, "at": at}]}
    if f0 is not None:
        d["f0"] = f0
    if f1 is not None:
        d["f1"] = f1
    return d


class Clock:
    def __init__(self) -> None:
        self.shots = {s["id"]: s for s in json.loads((PROJ / "anim/shots.json").read_text(encoding="utf-8"))["shots"]}
        td = json.loads((PROJ / "audio/timing.json").read_text(encoding="utf-8"))
        self.words = td.get("words") or []
        self.cues = {c["id"]: c for c in td.get("cues") or []}

    def n(self, sid: str) -> int:
        s = self.shots[sid]
        return int(s["b"]) - int(s["a"]) + 1

    def w(self, sid: str, word: str, frac: float = 0.5, off: int = 0) -> int:
        n = self.n(sid)
        a = self.shots[sid]["a"] / FPS
        cue = self.cues.get(sid) or {}
        lo, hi = float(cue.get("start", a)), float(cue.get("end", a + n / FPS))
        want = re.sub(r"[^a-z0-9']", "", word.lower())
        for wd in self.words:
            bare = re.sub(r"[^a-z0-9']", "", str(wd.get("w", "")).lower())
            if bare == want and lo - 0.15 <= float(wd["s"]) < hi + 0.05:
                f = int(round((float(wd["s"]) - a) * FPS)) + off
                return max(2, min(n - 4, f))
        return max(2, min(n - 4, int(round(n * frac)) + off))


def reset(sb: ShotBuilder, sid: str) -> None:
    cam = dict(sb.shots[sid]["cam"])
    cam.pop("blend", None)
    if "shots" in cam:
        parts = [dict(p) for p in cam["shots"]]
        parts[0] = {"move": "cut", **parts[0]}
        parts[0].pop("blend", None)
        sb.shots[sid]["cam"] = {"shots": parts}
    else:
        sb.shots[sid]["cam"] = {"shots": [{"move": "cut", **cam}]}


def write_shotlist(ck: Clock, data: dict) -> None:
    lines = [
        "# SHOTLIST — In This Town, I Laughed At My Dad's Rabbit Boots",
        "",
        "Auto-generated by `anim/build_autokey.py` from `anim/shots.json` + `narration.md` (re-run after TTS).",
        "Top-level cuts: `07` (school drift), `18` (across the snow to the fort), `35` (next morning); maxCuts = 3.",
        "",
        "| # | Narration | Frames | Word cues | Camera | Trans | Set |",
        "|---|-----------|--------|-----------|--------|-------|-----|",
    ]
    for sid, s in ck.shots.items():
        a, b = int(s["a"]), int(s["b"])
        cue = ck.cues.get(sid) or {}
        text = str(cue.get("text") or s.get("text") or "").replace("|", "/")
        lo, hi = float(cue.get("start", a / FPS)), float(cue.get("end", (b + 1) / FPS))
        ws = [(w["w"], int(round((float(w["s"]) - a / FPS) * FPS))) for w in ck.words if lo - 0.05 <= float(w["s"]) < hi]

        def _cw(w: str) -> str:
            return re.sub("[^A-Za-z0-9'-]", "", w)

        cues = " ".join(f"@{_cw(w)}({max(0, f)})" for w, f in ws[::max(1, len(ws) // 4 or 1)][:4]) or "—"
        ak = data["shots"].get(sid) or {}
        cam = ak.get("cam") or {}
        parts = cam.get("shots") or [cam]
        cdesc = " → ".join(f"{p.get('shot', 'wide')}({p.get('move', 'hold')})" for p in parts)
        tr = "CUT" if ak.get("cut") else ("cut" if parts[0].get("move") == "cut" else "HC")
        lines.append(f"| {sid} | {text} | {a}-{b} ({b - a + 1} f) | {cues} | {cdesc} | {tr} | `{s.get('set') or ak.get('set') or 'snow-gate'}` |")
    (PROJ / "SHOTLIST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build() -> None:
    ck = Clock()
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="snow-gate")

    def add(sid: str, **kw) -> None:
        figs = kw.get("figs") or {}
        acts = kw.get("acts") or {}
        for fid, alist in acts.items():
            fs = figs.get(fid) or {}
            klist = fs.get("keys") or []
            pos = fs.get("at") or ((fs.get("walk") or {}).get("via") or [None])[0] or (klist[0].get("at") if klist else None)
            fc = fs.get("facing", klist[0].get("facing") if klist else None)
            if not (isinstance(pos, list) and len(pos) == 3 and isinstance(fc, (int, float))):
                continue
            contact_kinds = ("reach", "point", "punch", "place", "knock", "press")
            contacts = [a for a in alist if a.get("kind") in contact_kinds and isinstance(a.get("target"), list) and len(a["target"]) == 3
                        and math.hypot(float(a["target"][0]) - float(pos[0]), float(a["target"][2]) - float(pos[2])) >= 0.25]

            def _dot(ang_deg: float, tgt: list[float]) -> float:
                dx, dz = float(tgt[0]) - float(pos[0]), float(tgt[2]) - float(pos[2])
                r = math.radians(ang_deg)
                return (-math.sin(r) * dx + math.cos(r) * dz) / max(1e-6, math.hypot(dx, dz))

            if not contacts:
                continue
            lock_front = fs.get("look") == "cam" and abs(float(fc)) <= 25
            if not lock_front:
                worst = min(contacts, key=lambda a: _dot(float(fc), a["target"]))
                if _dot(float(fc), worst["target"]) < 0.05:
                    t0 = worst["target"]
                    ideal = round(math.degrees(math.atan2(-(float(t0[0]) - float(pos[0])), float(t0[2]) - float(pos[2]))), 1)
                    if klist and "facing" not in fs:
                        for kk in klist:
                            kk["facing"] = ideal
                        fc = ideal
                    else:
                        fs["facing"] = ideal
                        fc = ideal
            # Single chosen body yaw `fc`: clamp any remaining >65-deg contact around `pos` into the forward cone so
            # two contacts in one shot can never push one another behind the chest (safecraft threshold is dot < -0.05).
            for a in contacts:
                tgt = a["target"]
                if _dot(float(fc), tgt) >= math.cos(math.radians(65.0)):
                    continue
                dx, dz = float(tgt[0]) - float(pos[0]), float(tgt[2]) - float(pos[2])
                dist = math.hypot(dx, dz)
                ideal = math.degrees(math.atan2(-dx, dz))
                rel = (ideal - float(fc) + 180) % 360 - 180
                ang = math.radians(float(fc) + max(-65.0, min(65.0, rel)))
                a["target"] = [round(float(pos[0]) - math.sin(ang) * dist, 3), tgt[1], round(float(pos[2]) + math.cos(ang) * dist, 3)]
        sb.add_shot(sid, **kw)

    def expr(e: str, f: int | str = 0) -> dict:
        return {"kind": "expr", "f": f, "expr": e}

    # ================================================================ 01 HOOK: laughing at fuzzy rabbit boots
    n01 = ck.n("01")
    me01, dd01 = [-1.2, 0.0, 4.4], [0.4, 0.0, 3.9]
    add(
        "01", set_name="snow-gate", subject="two:me,dad", shot="three_quarter",
        azimuth=-24, azimuth_to=-12, elevation=7, elevation_to=4, fov=45, fov_to=39,
        figs={
            "me": {"at": me01, "facing": face_to(me01, [0.3, 0.3, 3.9]), "look": [0.35, 0.4, 3.95]},
            "dad": {"at": dd01, "facing": face_to(dd01, me01), "look": eye_of("me", me01)},
            "mum": {"at": [-2.6, 0.0, 4.6], "facing": 35, "look": [0.0, 1.2, 4.0]},
            "guard1": {"at": [3.2, 0.0, 3.6], "facing": -20, "look": "dad"},
            "golem": {"at": [7.9, 0.0, 3.4], "facing": 10},
        },
        acts={
            "me": [expr("excited", 2), {"kind": "point", "f": "@laughed", "len": 22, "target": [0.4, 0.25, 4.0]}, expr("worried", "@boots-2")],
            "dad": [expr("happy", 0), {"kind": "lookHands", "f": "@soft", "len": 18}, {"kind": "footTest", "f": "@rabbit", "len": 20}],
            "mum": [expr("happy", 4)],
        },
        raw={
            "actionBar": {"text": "DAD WORE RABBIT BOOTS", "f0": 0, "f1": min(80, n01 - 6), "fade": 6, "x": 46, "y": 11.0, "px": 4.2, "color": "#ffd866"},
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}, "dad": {"scale": 1.05}},
            "blockProps": [
                fur_cuffs([dd01[0], 0.0, dd01[2]]),
                hip_coil(dd01),
                coil_prop([-2.2, 0.02, 3.2], scale=1.1, vertical=False),
                knot_prop([-3.0, 1.9, 4.05]),
                bprop([-3.0, 0.02, 4.1], [box([0.9, 0.12, 0.5], tex="block/spruce_planks", color="#8a633e")]),
            ],
            "bootProps": [hook_pair([-3.0, 1.35, 4.08])],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:mum", "exit:guard1", "exit:golem"],
        },
        compose={"see": [{"id": "me"}, {"id": "dad"}, {"at": [0.4, 0.25, 3.9], "f": [0, "end"]}]},
    )

    # ================================================================ 02 PLANT 1: cleans dented iron helmet
    f_pol = ck.w("02", "cleaned", 0.55)
    dd02 = [2.6, 0.0, 2.55]
    add(
        "02", set_name="hearth-cabin", subject={"at": [2.9, 1.35, 1.1], "facing": 180, "h": 1.2, "min_d": 3.2},
        shot="prop_closeup", azimuth=14, azimuth_to=4, elevation=12, elevation_to=8, fov=46, fov_to=40,
        figs={
            "dad": {"at": dd02, "facing": 180, "look": [2.8, 1.15, 0.6]},
            "me": {"at": [4.3, 0.0, 2.6], "facing": face_to([4.3, 0, 2.6], [2.8, 1.1, 0.6]), "look": [2.8, 1.1, 0.6]},
        },
        acts={
            "dad": [
                {"kind": "reach", "f": 0, "len": n01, "target": [2.8, 1.15, 0.65]},
                {"kind": "reach", "f": f_pol, "len": 26, "target": [2.95, 1.22, 0.65], "side": "l"},
                expr("happy", 4),
            ],
            "me": [{"kind": "shrug", "f": "@captained", "len": 18}, expr("worried", "@dented")],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.3}, "dad": {"scale": 1.0}},
            "blockProps": [
                dented_helmet([2.8, 1.04, 0.62], keys=[
                    {"f": 0, "at": [2.8, 1.05, 0.62], "facing": 8},
                    {"f": f_pol, "at": [2.86, 1.10, 0.62], "facing": -10},
                    {"f": f_pol + 16, "at": [2.8, 1.04, 0.62], "facing": 0},
                ]),
                bprop([2.95, 1.05, 0.95], [box([0.24, 0.05, 0.20], tex="block/white_wool", color="#e9e2cf")]),
                hip_coil(dd02),
                bprop([5.0, 2.52, -2.35], [box([0.9, 0.04, 0.35], tex="block/spruce_planks", color="#6e4e30")]),
            ],
            "light": {"hemi": 0.9, "sunI": 0.55, "sun": "#ffd9a3"},
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"at": [2.85, 1.25, 0.62], "f": [0, "end"]}, {"id": "dad"}]},
    )
    reset(sb, "02")

    # ================================================================ 03 PLANT 1b: hangs helmet up, wears leather
    n03 = ck.n("03")
    dd03 = [5.0, 0.0, -0.8]
    f_hang = ck.w("03", "hung", 0.32)
    f_inst = ck.w("03", "patched", 0.68)
    add(
        "03", set_name="hearth-cabin", subject={"at": [4.9, 1.8, -1.5], "facing": 180, "h": 1.6, "min_d": 3.6},
        shot="three_quarter", azimuth=-18, azimuth_to=-8, elevation=6, elevation_to=3, fov=46, fov_to=41,
        cam_overrides={"shots": [
            {"shot": "three_quarter", "move": "cut", "subject": {"at": [4.9, 1.85, -1.6], "facing": 180, "h": 1.5, "min_d": 3.6},
             "start": 0, "end": f_inst, "azimuth": -18, "azimuthTo": -8, "elevation": 6, "elevationTo": 4, "fov": 46, "fovTo": 42, "headroom": 0.22},
            {"shot": "prop_closeup", "move": "pan", "subject": {"at": [4.9, 0.5, -0.8], "facing": 0, "h": 0.9, "min_d": 2.6},
             "start": f_inst, "azimuth": 12, "azimuthTo": 4, "elevation": 26, "elevationTo": 20, "fov": 44, "fovTo": 39, "headroom": 0.24},
        ]},
        figs={"dad": {"at": dd03, "facing": 180, "look": [5.0, 2.6, -2.3]}},
        acts={
            "dad": [
                {"kind": "reach", "f": 0, "len": f_hang + 12, "target": [5.0, 2.55, -2.25]},
                {"kind": "nod", "f": f_hang + 10, "len": 12},
                {"kind": "footTest", "f": f_inst + 2, "len": min(26, n03 - f_inst - 2)},
            ],
        },
        raw={
            "armor": {"dad": DAD_ARMOR},
            "boots": {"dad": {"scale": 1.06}},
            "blockProps": [
                dented_helmet([5.0, 1.5, -1.5], keys=[
                    {"f": 0, "at": [5.0, 1.55, -1.45], "facing": 0},
                    {"f": max(4, f_hang - 6), "at": [5.0, 1.95, -1.8], "facing": 0},
                    {"f": f_hang + 8, "at": [5.0, 2.52, -2.35], "facing": 0},
                ]),
                fur_cuffs([dd03[0], 0.0, dd03[2]], facing=180),
                hip_coil(dd03),
            ],
            "light": {"hemi": 0.88, "sunI": 0.5, "sun": "#ffd7a0"},
        },
        compose={"see": [{"at": [5.0, 2.75, -2.35], "f": [f_hang, f_inst]}, {"at": [5.0, 0.3, -0.8], "f": [f_inst, "end"]}]},
    )

    # ================================================================ 04 STAKE: deep snow looks like hard ground
    add(
        "04", set_name="snow-pass", subject={"at": [4.5, 0.6, -6.5], "facing": 180, "h": 2.4, "min_d": 8.5},
        shot="high_angle", azimuth=8, azimuth_to=-6, elevation=34, elevation_to=28, fov=50, fov_to=46,
        figs={
            "dad": {"at": [2.2, 0.0, 1.0], "facing": 180, "look": [4.5, 0.2, -6.0]},
            "me": {"at": [0.8, 0.0, 1.6], "facing": 175, "look": [4.5, 0.2, -6.0]},
            "golem": {"at": [0.0, 0.0, 2.2], "facing": 175},
        },
        acts={
            "dad": [{"kind": "point", "f": "@past", "len": 26, "target": [5.0, 0.2, -7.0]}],
            "me": [{"kind": "lookUp", "f": "@stones", "len": 18}],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}, "dad": {"scale": 1.0}},
            "blockProps": [
                hip_coil([2.2, 0, 1.0]),
                stick_prop([{"f": 0, "at": [2.4, 0.02, 0.2], "rot": [18, 0, -8]}, {"f": 30, "at": [2.5, 0.02, -0.6], "rot": [32, 0, -6]}]),
                bprop([2.0, 0.0, 0.0], [box([2.2, 0.10, 0.22], tex="block/cobblestone", color="#9aa0a6")]),
            ],
            "snowfall": {**LIGHT_SNOW, "sparkle": {"y": 0.02, "box": [-4, -14, 13, -2], "n": 55}},
            "tags": ["exit:dad@0-end", "exit:me@0-end", "exit:golem@0-end"],
        },
        compose={"see": [{"at": [2.0, 0.1, 0.0]}, {"at": [6.5, 0.1, -8.0]}], "open": True},
    )
    reset(sb, "04")

    # ================================================================ 05 RULE: heavy drops through, leather stays on top
    n05 = ck.n("05")
    f_drop5 = ck.w("05", "drop", 0.22)
    f_soft5 = ck.w("05", "Soft", 0.62)
    dd05, me05 = [-1.0, 0.0, -0.6], [-2.2, 0.0, -0.5]
    add(
        "05", set_name="snow-gate", subject={"at": [-2.0, 0.6, -3.8], "facing": 0, "h": 1.2, "min_d": 3.4},
        shot="ground_level", azimuth=18, azimuth_to=6, elevation=18, elevation_to=12, fov=46, fov_to=39,
        figs={
            "dad": {"at": dd05, "facing": face_to(dd05, [-2.0, 0.2, -4.8]), "look": [-2.0, 0.2, -4.8]},
            "me": {"at": me05, "facing": face_to(me05, [-2.2, 0.2, -4.5]), "look": [-2.0, 0.2, -4.8]},
            "guard2": {"at": [-3.6, 0.0, 2.6], "facing": 145, "look": [-2.0, 0.4, -4.5]},
        },
        acts={
            "me": [
                {"kind": "footTest", "f": "@Heavy", "len": 18},
                {"kind": "lookUp", "f": f_drop5 + 6, "len": 16},
                expr("shock", f_drop5 + 6),
            ],
            "dad": [
                {"kind": "reach", "f": f_soft5, "len": max(16, n05 - f_soft5 - 2), "target": [-1.4, 0.2, -4.2]},
                {"kind": "footTest", "f": f_soft5 + 4, "len": 20}, expr("happy", f_soft5 + 6),
            ],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR, "guard2": [{"f": 0, "tier": "leather", "pieces": ["boots"], "dye": "#8a5a33"}]},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}, "dad": {"scale": 1.06}, "guard2": {"scale": 1.0}},
            "blockProps": [
                fur_cuffs([dd05[0], 0.02, dd05[2]], facing=160),
                hip_coil(dd05),
                # Heavy test stone/iron block drops through pit [-2,-1,-5]; Dad steps out on top at [-1.2,0,-3.4]
                bprop([-2.0, 0.35, -4.6], [
                    box([0.42, 0.42, 0.42], tex="block/iron_block", color=IRON_DARK),
                ], keys=[
                    {"f": 0, "at": [-2.0, 0.35, -4.6]},
                    {"f": f_drop5 + 2, "at": [-2.0, 0.35, -4.8]},
                    {"f": f_drop5 + 9, "at": [-2.0, -1.65, -5.0]},
                ], f1=f_drop5 + 10),
                *drift_collar(-2.0, -5.0),
                stick_prop([{"f": 0, "at": [-1.0, 0.0, -3.2], "rot": [10, 0, 12]}]),
            ],
            "bursts": [puff(f_drop5 + 8, [-2.0, 0.1, -5.0], 14, 1.1)],
            "slumps": [{"f": f_drop5 + 12, "cells": [[-2, -1, -5]], "amt": 0.85, "len": 14}],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:guard2"],
        },
        compose={"see": [{"at": [-2.0, 0.2, -4.8], "f": [0, f_soft5]}, {"id": "dad", "f": [f_soft5, "end"]}]},
    )
    reset(sb, "05")

    # ================================================================ 06 PUNCHLINE: anvil disappears without a sound
    n06 = ck.n("06")
    f_tip = ck.w("06", "Drop", 0.18)
    f_gone = f_tip + 10
    g206 = [-6.6, 0.0, 2.7]
    add(
        "06", set_name="snow-gate", subject={"at": [-7.0, 0.75, -3.6], "facing": 0, "h": 1.2, "min_d": 3.2},
        shot="prop_closeup", azimuth=-26, azimuth_to=-14, elevation=10, elevation_to=14, fov=44, fov_to=40,
        figs={
            "guard2": {"at": g206, "facing": face_to(g206, [-7.2, 1.2, -3.1]), "look": [-7.1, 0.8, -3.6]},
            "me": {"at": [-2.2, 0.0, 2.2], "facing": face_to([-2.2, 0, 2.2], [-7.0, 0.6, -3.8]), "look": [-7.0, 0.3, -4.0]},
        },
        acts={
            "guard2": [{"kind": "press", "f": max(2, f_tip - 4), "len": 14, "target": [-7.2, 1.25, -3.1]}, {"kind": "shrug", "f": f_gone + 8, "len": 18}, expr("happy", f_gone + 10)],
            "me": [expr("shock", f_gone + 4), {"kind": "headGrab", "f": "@sound", "len": 16}],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.3}},
            "blockProps": [
                bprop([-7.2, 1.02, -3.05], [
                    box([0.52, 0.12, 0.36], color="#434a55"),
                    box([0.24, 0.18, 0.24], color="#525b68", off=[0, 0.12, 0]),
                    box([0.68, 0.16, 0.30], tex="block/iron_block", color="#687282", off=[0.04, 0.30, 0]),
                ], keys=[
                    {"f": 0, "at": [-7.2, 1.02, -3.05], "rot": [0, 0, 0]},
                    {"f": f_tip + 2, "at": [-7.15, 1.0, -3.35], "rot": [-24, 0, 0]},
                    {"f": f_gone, "at": [-7.0, -1.85, -4.0], "rot": [-70, 0, 8]},
                ], f1=f_gone + 1),
                *drift_collar(-7.0, -4.0),
            ],
            "bursts": [puff(f_gone, [-7.0, 0.1, -4.0], 16, 1.0)],
            "slumps": [{"f": f_gone + 3, "cells": [[-7, -1, -4]], "amt": 1.0, "len": 12}],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"at": [-7.1, 0.9, -3.4], "f": [0, f_gone]}, {"at": [-7.0, 0.05, -4.0], "f": [f_gone, "end"]}]},
    )
    reset(sb, "06")

    # ================================================================ 07 CUT 1: kids run across snow to school
    add(
        "07", cut=True, set_name="school-drift", subject={"at": [42.5, 0.8, 4.5], "facing": 0, "h": 2.2, "min_d": 7.5},
        shot="wide", azimuth=-14, azimuth_to=-4, elevation=12, elevation_to=9, fov=50, fov_to=45,
        figs={
            "kid-a": {"walk": {"via": [[39.0, 0.0, 5.6], [42.5, 0.0, 4.6], [44.6, 0.0, 2.4]], "start": 0, "speed": 0.13}},
            "kid-b": {"walk": {"via": [[38.2, 0.0, 6.2], [41.6, 0.0, 5.4], [44.3, 0.0, 2.6]], "start": 4, "speed": 0.12}},
            "kid-c": {"walk": {"via": [[40.0, 0.0, 6.6], [43.2, 0.0, 5.2], [45.2, 0.0, 2.5]], "start": 8, "speed": 0.12}},
            "teacher": {"at": [45.2, 0.0, 2.2], "facing": 20, "look": [42.5, 1.0, 4.5]},
        },
        acts={
            "kid-a": [expr("excited", 0)],
            "kid-b": [expr("happy", 0), {"kind": "wave", "f": "@morning-16", "len": 14}],
            "teacher": [{"kind": "wave", "f": 8, "len": 20}, expr("happy", 0)],
        },
        raw={
            "armor": KID_LEATHER,
            "boots": KID_BOOTS,
            "bursts": [puff(10 + i * 9, [40.0 + i * 1.3, 0.08, 5.4 - i * 0.4], 4, 0.45) for i in range(4)],
            "sunAim": {"az": 110, "el": 20},
            "light": {"hemi": 0.95, "sunI": 1.1, "sun": "#ffe9c4"},
            "tags": ["exit:teacher@0-end"],
        },
        compose={"see": [{"id": "kid-a"}, {"id": "kid-b"}, {"at": [44.8, 1.8, 1.2]}], "open": True},
    )

    # ================================================================ 08 DAILY COST: long stone path in heavy iron boots
    me08a, me08b = [39.5, 0.0, 9.6], [35.6, 0.0, 9.4]
    add(
        "08", set_name="school-drift", subject="me", shot="lead_front",
        azimuth=24, azimuth_to=14, elevation=6, elevation_to=4, fov=44, fov_to=40,
        figs={
            "me": {"walk": {"via": [me08a, me08b, [35.5, 0.0, 6.8]], "start": 0, "speed": 0.075}, "look": [43.0, 1.0, 4.0]},
            "kid-a": {"walk": {"via": [[44.0, 0.0, 4.0], [44.6, 0.0, 2.4]], "start": 0, "speed": 0.08}},
        },
        props=[{"id": "gbread", "item": "apple", "heldBy": "kid-a"}],
        acts={
            "me": [{"kind": "drag", "f": "@long", "len": 24}, {"kind": "wipeBrow", "f": "@heavy", "len": 18}, expr("sad", "@iron")],
            "kid-a": [expr("happy", 0)],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, **KID_LEATHER},
            "boots": {"me": {"scale": 1.2, "flop": 0.55}, **KID_BOOTS},
            "sunAim": {"az": 110, "el": 22},
            "light": {"hemi": 0.95, "sunI": 1.1, "sun": "#ffe9c4"},
            "tags": ["exit:kid-a@0-end"],
        },
        compose={"see": [{"id": "me"}]},
    )

    # ================================================================ 09 PLANT 2: Mum hangs patched pair on gate hook
    mu09, me09 = [-2.5, 0.0, 4.9], [-0.6, 0.0, 5.6]
    add(
        "09", set_name="snow-gate", subject={"at": [-2.9, 1.2, 4.1], "facing": 0, "h": 1.2, "min_d": 3.0},
        shot="prop_closeup", azimuth=22, azimuth_to=10, elevation=6, elevation_to=3, fov=45, fov_to=39,
        figs={
            "mum": {"at": mu09, "facing": face_to(mu09, [-3.0, 1.4, 4.1]), "look": [-3.0, 1.45, 4.1]},
            "me": {"at": me09, "facing": face_to(me09, mu09), "look": [-3.0, 1.4, 4.1]},
            "dad": {"at": [2.8, 0.0, 3.6], "facing": -25, "look": [3.2, 1.0, 3.5]},
        },
        acts={
            "mum": [
                {"kind": "reach", "f": 0, "len": 34, "target": [-3.0, 1.5, 4.05]},
                {"kind": "nod", "f": "@gate", "len": 12}, expr("happy", 2),
            ],
            "me": [expr("neutral", 0), {"kind": "brushShoulder", "f": "@hook", "len": 16}],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}, "dad": {"scale": 1.0}},
            "bootProps": [hook_pair([-3.0, 1.35, 4.08], keys=[
                {"f": 0, "at": [-2.85, 1.15, 4.45], "rot": [0, 0, -15]},
                {"f": 18, "at": [-3.0, 1.35, 4.08], "rot": [0, 0, 0]},
            ])],
            "blockProps": [
                bprop([-3.0, 1.42, 4.24], [box([0.12, 0.10, 0.03], tex="block/red_wool", color=MY_PATCH, off=[-0.1, 0.05, 0]),
                                          box([0.12, 0.10, 0.03], tex="block/red_wool", color=MY_PATCH, off=[0.12, 0.05, 0])]),
                hip_coil([2.8, 0, 3.6]),
            ],
            "tags": ["exit:me@0-end", "exit:dad@0-end"],
        },
        compose={"see": [{"at": [-3.0, 1.45, 4.1], "f": [0, "end"]}, {"id": "mum"}]},
    )
    reset(sb, "09")

    # ================================================================ 10 MISREAD: walks past them; iron = real guard
    me10a, me10b = [-1.4, 0.0, 5.2], [0.6, 0.0, 6.6]
    add(
        "10", set_name="snow-gate", subject="me", shot="low_angle",
        azimuth=-20, azimuth_to=-6, elevation=3, elevation_to=1, fov=45, fov_to=40,
        figs={
            "me": {"walk": {"via": [me10a, me10b], "start": 4, "speed": 0.08}, "look": "cam"},
            "mum": {"at": [-2.6, 0.0, 4.8], "facing": 55, "look": "me"},
        },
        acts={
            "me": [{"kind": "pump", "f": "@Iron", "len": 18}, {"kind": "thumbsUp", "f": "@guard-6", "len": 16}, expr("smug", "@Iron")],
            "mum": [expr("worried", "@past")],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR},
            "boots": {"me": {"scale": 1.2, "flop": 0.4}},
            "bootProps": [hook_pair([-3.0, 1.35, 4.08])],
            "blockProps": [bprop([-0.2, 1.02, 5.9], [box([0.28, 0.22, 0.08], tex="block/iron_block", color="#b8c4d4")])],
            "tags": ["exit:mum@0-end"],
        },
        compose={"see": [{"id": "me"}, {"at": [-3.0, 1.45, 4.1], "f": [0, "@walked"]}]},
    )

    # ================================================================ 11 PLANT 3: two pulls on every guard's laces
    dd11, g111, g211 = [2.9, 0.0, 4.0], [3.4, 0.0, 2.9], [5.1, 0.0, 3.9]
    f_p1 = ck.w("11", "pulled", 0.35)
    f_p2 = ck.w("11", "twice", 0.78)
    add(
        "11", set_name="snow-gate", subject={"at": [3.3, 0.65, 3.2], "facing": 0, "h": 1.1, "min_d": 3.0},
        shot="high_angle", azimuth=-24, azimuth_to=-12, elevation=30, elevation_to=24, fov=45, fov_to=40,
        figs={
            "dad": {"at": dd11, "facing": face_to(dd11, [3.4, 0.3, 2.8]), "look": [3.4, 0.25, 2.9]},
            "guard1": {"at": g111, "facing": face_to(g111, dd11), "look": eye_of("dad", dd11)},
            "guard2": {"at": g211, "facing": face_to(g211, dd11), "look": eye_of("dad", dd11)},
            "me": {"at": [1.6, 0.0, 4.8], "facing": face_to([1.6, 0, 4.8], dd11), "look": [3.3, 0.5, 3.0]},
        },
        acts={
            "dad": [
                {"kind": "reach", "f": max(2, f_p1 - 4), "len": 14, "target": [3.35, 0.22, 2.95]},
                {"kind": "reach", "f": max(f_p1 + 12, f_p2 - 6), "len": 14, "target": [3.35, 0.22, 2.95]},
                {"kind": "reach", "f": min(ck.n("11") - 14, f_p2 + 8), "len": 12, "target": [4.9, 0.24, 3.8], "side": "l"},
            ],
            "guard1": [expr("happy", 4), {"kind": "footTest", "f": f_p2 + 6, "len": 14}],
            "me": [{"kind": "sigh", "f": "@every", "len": 20}, expr("worried", "@twice")],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR,
                      "guard1": [{"f": 0, "tier": "leather", "pieces": ["boots"], "dye": "#875930"}],
                      "guard2": [{"f": 0, "tier": "leather", "pieces": ["boots"], "dye": "#875930"}]},
            "boots": {"me": {"scale": 1.18, "flop": 0.3}, "dad": {"scale": 1.05}, "guard1": {"scale": 1.0}, "guard2": {"scale": 1.0}},
            "blockProps": [
                hip_coil(dd11),
                # Two visible lace tugs: pale crossed laces jump up on each pull
                bprop([3.35, 0.22, 2.96], [box([0.16, 0.04, 0.06], color="#f3ead8"), box([0.06, 0.04, 0.16], color="#f3ead8")], keys=[
                    {"f": 0, "at": [3.35, 0.22, 2.96]},
                    {"f": f_p1 + 4, "at": [3.35, 0.34, 2.96]},
                    {"f": f_p1 + 10, "at": [3.35, 0.22, 2.96]},
                    {"f": max(f_p1 + 14, f_p2 + 2), "at": [3.35, 0.34, 2.96]},
                    {"f": max(f_p1 + 20, f_p2 + 8), "at": [3.35, 0.22, 2.96]},
                ]),
            ],
            "tags": ["exit:me@0-end", "exit:guard2@0-end"],
        },
        compose={"see": [{"at": [3.35, 0.3, 2.95], "f": [0, "end"]}, {"id": "dad"}]},
    )
    reset(sb, "11")

    # ================================================================ 12 PLANT 4: pokes fresh snow before stepping
    dd12 = [0.6, 0.0, -1.8]
    f_poke = ck.w("12", "poked", 0.30)
    add(
        "12", set_name="snow-gate", subject="dad", shot="three_quarter",
        azimuth=28, azimuth_to=16, elevation=10, elevation_to=8, fov=44, fov_to=39,
        figs={
            "dad": {"at": dd12, "facing": 168, "look": [0.9, 0.1, -3.4]},
            "me": {"at": [-0.6, 0.0, -0.9], "facing": 155, "look": [0.9, 0.2, -3.2]},
        },
        acts={
            "dad": [
                {"kind": "reach", "f": max(2, f_poke - 6), "len": 22, "target": [0.95, 1.0, -2.6]},
                {"kind": "footTest", "f": "@stepped-8", "len": 20}, expr("neutral", 0),
            ],
            "me": [{"kind": "twitch", "f": 4, "len": 20}, expr("worried", "@before")],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}, "dad": {"scale": 1.05}},
            "blockProps": [
                hip_coil(dd12),
                fur_cuffs([dd12[0], 0.0, dd12[2]], facing=168),
                stick_prop([
                    {"f": 0, "at": [0.8, 0.25, -2.6], "rot": [48, 0, -14]},
                    {"f": f_poke + 4, "at": [0.9, -0.06, -3.3], "rot": [34, 0, -10]},
                    {"f": f_poke + 12, "at": [0.85, 0.15, -3.0], "rot": [40, 0, -12]},
                    {"f": min(ck.n("12") - 4, f_poke + 24), "at": [0.95, -0.04, -3.5], "rot": [32, 0, -10]},
                ]),
            ],
            "bursts": [puff(f_poke + 5, [0.9, 0.08, -3.3], 6, 0.5), puff(min(ck.n("12") - 6, f_poke + 25), [0.95, 0.08, -3.5], 6, 0.5)],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"id": "dad"}, {"at": [0.9, 0.1, -3.3], "f": [f_poke, "end"]}]},
    )
    reset(sb, "12")

    # ================================================================ 13 PLANT 5: fat coil never leaves his belt
    dd13 = [5.0, 2.0, 2.65]
    add(
        "13", set_name="snow-gate", subject={"at": [4.7, 3.0, 2.75], "facing": 0, "h": 1.1, "min_d": 3.0},
        shot="prop_closeup", azimuth=-18, azimuth_to=-6, elevation=2, elevation_to=0, fov=44, fov_to=38,
        figs={"dad": {"at": dd13, "facing": -12, "look": "cam"}},
        acts={
            "dad": [
                {"kind": "reach", "f": "@coil", "len": 20, "target": [4.66, 2.95, 2.78], "side": "l"},
                {"kind": "patChest", "f": "@belt-4", "len": 16}, expr("neutral", 0),
            ],
        },
        raw={
            "armor": {"dad": DAD_ARMOR},
            "boots": {"dad": {"scale": 1.0}},
            "blockProps": [
                coil_prop([4.66, 2.84, 2.78], scale=1.25),
                bprop([5.0, 2.9, 2.88], [box([0.58, 0.10, 0.08], tex="block/spruce_planks", color="#5e3f24")]),
                stick_prop([{"f": 0, "at": [5.42, 2.0, 2.75], "rot": [0, 0, -6]}]),
            ],
            "light": {"hemi": 0.9, "sunI": 0.85, "sun": "#e9f0fa"},
        },
        compose={"see": [{"at": [4.7, 3.0, 2.8], "f": [0, "end"]}]},
    )
    reset(sb, "13")

    # ================================================================ 14 MEMORY: thieves run out; Dad stops at stones
    dd14, me14 = [2.2, 0.0, 0.8], [0.9, 0.0, 1.8]
    add(
        "14", set_name="snow-pass", subject={"at": [3.8, 0.8, -2.5], "facing": 180, "h": 2.0, "min_d": 6.0},
        shot="wide", azimuth=16, azimuth_to=6, elevation=8, elevation_to=6, fov=48, fov_to=44,
        figs={
            "thief": {"walk": {"via": [[2.0, 0.0, -0.6], [2.8, -0.85, -3.0], [3.6, -0.9, -5.2]], "start": 2, "speed": 0.11}},
            "dad": {"walk": {"via": [[2.1, 0.0, 1.6], [2.2, 0.0, 0.6]], "start": 0, "speed": 0.10}, "facing": 180, "look": [2.8, 0.8, -3.0]},
            "me": {"at": me14, "facing": 170, "look": [2.8, 0.8, -3.0]},
        },
        acts={
            "thief": [{"kind": "panicJump", "f": "@onto", "len": 18}, expr("shock", "@snow")],
            "dad": [{"kind": "hold", "f": "@stopped", "len": 22}, expr("worried", "@stopped")],
            "me": [expr("worried", "@stones")],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR, "thief": [{"f": 0, "tier": "iron", "pieces": ["boots", "chest"]}]},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}, "dad": {"scale": 1.05}, "thief": {"scale": 1.0}},
            "blockProps": [
                hip_coil([2.2, 0, 0.8]),
                *drift_collar(2.9, -3.2),
                bprop([2.0, 0.0, 0.0], [box([2.2, 0.10, 0.22], tex="block/cobblestone", color="#9aa0a6")]),
            ],
            "bursts": [puff(12, [2.8, 0.1, -3.0], 12, 1.1)],
            "light": {"hemi": 0.82, "sunI": 0.75, "sun": "#d6e4f5"},
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"id": "thief"}, {"id": "dad"}]},
    )
    reset(sb, "14")

    # ================================================================ 15 MISREAD LINE: thought checking = scared
    me15 = [-0.4, 0.0, 7.8]
    add(
        "15", set_name="snow-gate", subject="face:me", shot="reaction_closeup",
        azimuth=12, azimuth_to=-4, elevation=2, elevation_to=0, fov=42, fov_to=36,
        figs={
            "me": {"at": me15, "facing": 8, "look": "cam"},
            "dad": {"at": [1.2, 0.0, 3.2], "facing": 180, "look": [1.4, 0.2, -2.0]},
        },
        acts={
            "me": [{"kind": "armsCrossed", "f": 0, "len": 30}, {"kind": "headDrop", "f": "@scared", "len": 18}, expr("sad", "@scared")],
            "dad": [{"kind": "reach", "f": 6, "len": 24, "target": [1.4, 1.0, 2.4]}],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.3}, "dad": {"scale": 1.0}},
            "blockProps": [hip_coil([1.2, 0, 3.2])],
            "snowfall": LIGHT_SNOW,
        },
        compose={"see": [{"id": "me"}]},
    )
    reset(sb, "15")

    # ================================================================ 16 OUTSIDERS: two full-iron hunters march up
    add(
        "16", set_name="snow-gate", subject={"at": [0.2, 1.0, 8.6], "facing": 180, "h": 2.2, "min_d": 6.5},
        shot="lead_front", azimuth=-16, azimuth_to=-6, elevation=6, elevation_to=4, fov=46, fov_to=42,
        figs={
            "hunt1": {"walk": {"via": [[-0.6, 0.0, 11.5], [-0.6, 0.0, 7.8]], "start": 0, "speed": 0.11}, "look": "cam"},
            "hunt2": {"walk": {"via": [[0.9, 0.0, 12.2], [0.9, 0.0, 8.5]], "start": 0, "speed": 0.11}, "look": "cam"},
            "vill1": {"at": [-2.9, 0.0, 9.3], "facing": 80, "look": "hunt1"},
        },
        props=[{"id": "hs1", "item": "iron_sword", "heldBy": "hunt1"}, {"id": "hs2", "item": "iron_sword", "heldBy": "hunt2"}],
        acts={
            "hunt1": [expr("smug", 0)],
            "hunt2": [expr("smug", 0)],
            "vill1": [{"kind": "doubleTake", "f": "@iron", "len": 16}],
        },
        raw={
            "armor": {"hunt1": "iron", "hunt2": "iron"},
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:vill1@0-end"],
        },
        compose={"see": [{"id": "hunt1"}, {"id": "hunt2"}]},
    )
    reset(sb, "16")

    # ================================================================ 17 LAUGH AT RABBIT BOOTS (thumb candidate A)
    dd17, h117, h217, me17 = [0.2, 0.0, 4.6], [-0.7, 0.0, 6.2], [1.1, 0.0, 6.5], [-1.8, 0.0, 5.4]
    add(
        "17", set_name="snow-gate", subject={"at": [0.1, 0.85, 5.3], "facing": 0, "h": 1.5, "min_d": 3.6},
        shot="three_quarter", azimuth=22, azimuth_to=10, elevation=9, elevation_to=5, fov=47, fov_to=41,
        figs={
            "dad": {"at": dd17, "facing": 172, "look": eye_of("hunt1", h117)},
            "hunt1": {"at": h117, "facing": face_to(h117, [0.2, 0.3, 4.6]), "look": [0.2, 0.3, 4.6]},
            "hunt2": {"at": h217, "facing": face_to(h217, [0.2, 0.3, 4.6]), "look": [0.2, 0.3, 4.6]},
            "me": {"at": me17, "facing": face_to(me17, h117), "look": eye_of("hunt1", h117)},
        },
        props=[{"id": "hs2", "item": "iron_sword", "heldBy": "hunt2"}],
        acts={
            "hunt1": [{"kind": "point", "f": "@pointed", "len": 28, "target": [0.2, 0.28, 4.65]}, expr("laugh", "@laughed"), {"kind": "bounce", "f": "@laughed", "len": 18}],
            "hunt2": [expr("laugh", "@rabbit"), {"kind": "hipsHands", "f": "@laughed", "len": 22}],
            "dad": [expr("neutral", 0), {"kind": "footTest", "f": "@boots", "len": 16}],
            "me": [expr("angry", "@face")],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR, "hunt1": "iron", "hunt2": "iron"},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}, "dad": {"scale": 1.1}},
            "blockProps": [
                fur_cuffs([dd17[0], 0.0, dd17[2]], scale=1.15, facing=172),
                hip_coil(dd17),
                stick_prop([{"f": 0, "at": [0.55, 0.0, 4.4], "rot": [0, 0, -8]}]),
            ],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"id": "hunt1"}, {"id": "dad"}, {"at": [0.2, 0.3, 4.6], "f": [0, "end"]}]},
    )

    # ================================================================ 18 CUT 2: gold chest in old fort across snow
    add(
        "18", cut=True, set_name="snow-pass", subject={"at": [7.5, 1.3, -18.5], "facing": 0, "h": 2.8, "min_d": 9.5},
        shot="spot_distant", azimuth=-10, azimuth_to=-2, elevation=10, elevation_to=8, fov=46, fov_to=40,
        figs={
            "hunt1": {"at": [2.4, 0.0, 1.2], "facing": 180, "look": [7.5, 1.0, -20.0]},
            "hunt2": {"at": [3.6, 0.0, 1.5], "facing": 180, "look": [7.5, 1.0, -20.0]},
            "dad": {"at": [1.0, 0.0, 2.2], "facing": 180, "look": [7.5, 1.0, -20.0]},
            "me": {"at": [0.0, 0.0, 2.8], "facing": 180, "look": [7.5, 1.0, -20.0]},
        },
        acts={
            "hunt1": [{"kind": "point", "f": "@chest", "len": 24, "target": [7.5, 1.0, -20.0]}, expr("excited", "@gold")],
            "hunt2": [expr("excited", "@fort")],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR, "hunt1": "iron", "hunt2": "iron"},
            "boots": {"me": {"scale": 1.18, "flop": 0.3}, "dad": {"scale": 1.0}},
            "chests": [{"at": [7, 0, -20], "facing": "south", "open": [[0, 0.0], ["@chest", 1.0]]}],
            "blockProps": [
                bprop([7.0, 0.55, -19.7], [
                    box([0.7, 0.22, 0.25], tex="block/gold_block", color="#ffd447"),
                    box([0.45, 0.20, 0.22], tex="block/gold_block", color="#ffe47a", off=[0.05, 0.20, 0]),
                ]),
                bprop([8.0, 0.3, -20.2], [box([0.3, 0.3, 0.3], tex="block/gold_block", color="#f7c93d")]),
                hip_coil([1.0, 0, 2.2]),
            ],
            "glints": [{"actor": "hunt1", "f": "@gold"}],
            "snowfall": {**LIGHT_SNOW, "sparkle": {"y": 0.02, "box": [2, -22, 12, -2], "n": 45}},
            "tags": ["exit:dad@0-end", "exit:me@0-end"],
        },
        compose={"see": [{"at": [7.3, 0.8, -19.8], "f": [0, "end"]}], "open": True},
    )

    # ================================================================ 19 FOUR STEPS OFF STONE: dropped to their belts
    n19 = ck.n("19")
    f_step = ck.w("19", "Four", 0.18)
    f_drop19 = min(n19 - 18, ck.w("19", "dropped", 0.55))
    add(
        "19", set_name="snow-pass", subject={"at": [6.2, 0.7, -5.2], "facing": 180, "h": 2.2, "min_d": 6.2},
        shot="wide", azimuth=20, azimuth_to=8, elevation=12, elevation_to=9, fov=48, fov_to=42,
        figs={
            "hunt1": {"keys": [
                {"f": 0, "at": [3.0, 0.0, 0.8], "facing": 165},
                {"f": max(6, f_drop19 - 16), "at": [5.6, 0.0, -6.8], "facing": 165},
                {"f": max(10, f_drop19 - 10), "at": [6.0, 0.0, -7.8], "facing": 170},
                {"f": f_drop19 + 4, "at": [6.0, -1.05, -8.0], "facing": 170, "ease": "expoIn"},
            ]},
            "hunt2": {"keys": [
                {"f": 0, "at": [4.2, 0.0, 1.6], "facing": 160},
                {"f": max(6, f_drop19 - 14), "at": [8.4, 0.0, -8.6], "facing": 160},
                {"f": max(10, f_drop19 - 8), "at": [9.0, 0.0, -9.8], "facing": 165},
                {"f": f_drop19 + 6, "at": [9.0, -1.05, -10.0], "facing": 165, "ease": "expoIn"},
            ]},
            "dad": {"at": [2.0, 0.0, 1.6], "facing": 175, "look": [6.0, 0.5, -8.0]},
            "me": {"at": [0.8, 0.0, 2.2], "facing": 175, "look": [6.0, 0.5, -8.0]},
        },
        props=[{"id": "hs1", "item": "iron_sword", "heldBy": "hunt1"}, {"id": "hs2", "item": "iron_sword", "heldBy": "hunt2"}],
        acts={
            "hunt1": [expr("smug", 0), expr("shock", f_drop19 + 3), {"kind": "wriggle", "f": f_drop19 + 6, "len": max(10, n19 - f_drop19 - 8)}],
            "hunt2": [expr("smug", 0), expr("shock", f_drop19 + 5), {"kind": "armsUp", "f": f_drop19 + 8, "len": max(8, n19 - f_drop19 - 10)}],
            "dad": [expr("shock", f_drop19 + 4)],
            "me": [expr("shock", f_drop19 + 4)],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR, "hunt1": "iron", "hunt2": "iron"},
            "boots": {"me": {"scale": 1.18, "flop": 0.3}, "dad": {"scale": 1.0}, "hunt1": {"scale": 1.0}, "hunt2": {"scale": 1.0}},
            "blockProps": [
                *drift_collar(6.0, -8.0), *drift_collar(9.0, -10.0),
                hip_coil([2.0, 0, 1.6]),
                bprop([2.0, 0.0, 0.0], [box([2.2, 0.10, 0.22], tex="block/cobblestone", color="#9aa0a6")]),
            ],
            "bursts": [puff(f_drop19 + 4, [6.0, 0.1, -8.0], 16, 1.3), puff(f_drop19 + 6, [9.0, 0.1, -10.0], 16, 1.3)],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:dad@0-end", "exit:me@0-end"],
        },
        compose={"see": [{"id": "hunt1"}, {"id": "hunt2"}], "open": True},
    )
    reset(sb, "19")

    # ================================================================ 20 GAG: swords under; only iron helmets up (thumb B)
    n20 = ck.n("20")
    add(
        "20", set_name="snow-pass", subject={"at": [6.2, 0.25, -8.0], "facing": 0, "h": 0.9, "min_d": 3.4},
        shot="ground_level", azimuth=-14, azimuth_to=-4, elevation=8, elevation_to=5, fov=46, fov_to=40,
        figs={
            "hunt1": {"at": [6.0, -1.0, -8.0], "keys": [
                {"f": 0, "at": [6.0, -1.05, -8.0], "facing": 5},
                {"f": "@under", "at": [6.0, -1.10, -8.0], "facing": 5},
                {"f": min(n20 - 10, ck.w("20", "helmets", 0.72)), "at": [6.0, -1.42, -8.0], "facing": 5, "ease": "expoIn"},
            ]},
            "hunt2": {"at": [9.0, -1.0, -10.0], "facing": -10, "look": "hunt1"},
        },
        props=[{"id": "hs1", "item": "iron_sword", "heldBy": "hunt1"}],
        acts={
            "hunt1": [{"kind": "throw", "f": "@swords-4", "len": 14}, expr("shock", "@under"), {"kind": "wriggle", "f": "@helmets-6", "len": 18}],
            "hunt2": [{"kind": "armsUp", "f": 0, "len": n20}, expr("worried", 0)],
        },
        raw={
            "held": {"hunt1": [{"f": 0, "item": "hs1"}, {"f": "@under", "item": None}]},
            "armor": {"hunt1": "iron", "hunt2": "iron"},
            "boots": {"hunt1": {"scale": 1.0}, "hunt2": {"scale": 1.0}},
            "items": [
                {"item": "iron_sword", "f": "@swords", "from": [6.3, 0.8, -7.8], "land": [6.8, -1.4, -7.3], "spin": 1.5, "size": 1.0, "until": "@under+10"},
            ],
            "blockProps": [*drift_collar(6.0, -8.0), *drift_collar(9.0, -10.0)],
            "bursts": [puff(ck.w("20", "helmets", 0.72), [6.0, 0.08, -8.0], 10, 0.8)],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:hunt2@0-end"],
        },
        compose={"see": [{"at": [6.0, 0.35, -8.0], "f": [0, "end"]}]},
    )
    reset(sb, "20")

    # ================================================================ 21 ESCALATION: three skeletons stand up on ridge
    n21 = ck.n("21")
    add(
        "21", set_name="snow-pass", subject={"at": [16.3, 3.9, -13.0], "facing": 90, "h": 2.0, "min_d": 6.5},
        shot="low_angle", azimuth=-28, azimuth_to=-18, elevation=4, elevation_to=2, fov=48, fov_to=43,
        figs={
            "sk1": {"keys": [{"f": 0, "at": [17.6, 3.0, -11.0], "facing": -85}, {"f": "@stood", "at": [16.7, 3.0, -11.0], "facing": -85}]},
            "sk2": {"keys": [{"f": 3, "at": [17.8, 3.0, -13.0], "facing": -88}, {"f": "@stood+5", "at": [16.9, 3.0, -13.0], "facing": -88}]},
            "sk3": {"keys": [{"f": 6, "at": [17.6, 3.0, -15.0], "facing": -82}, {"f": "@stood+10", "at": [16.7, 3.0, -15.0], "facing": -82}]},
        },
        acts={
            "sk1": [{"kind": "reach", "f": "@bows-10", "len": max(16, n21 - 8), "target": [15.6, 4.1, -11.0]}, expr("angry", "@stood")],
            "sk2": [{"kind": "reach", "f": "@bows-6", "len": max(14, n21 - 6), "target": [15.8, 4.1, -13.0]}, expr("angry", "@stood+4")],
            "sk3": [{"kind": "reach", "f": "@bows-2", "len": max(12, n21 - 4), "target": [15.6, 4.1, -15.0]}, expr("angry", "@stood+8")],
        },
        raw={
            "blockProps": [
                pixel_bow([15.95, 3.45, -11.0], facing=-85),
                pixel_bow([16.15, 3.45, -13.0], facing=-88),
                pixel_bow([15.95, 3.45, -15.0], facing=-82),
            ],
            "snowfall": LIGHT_SNOW,
            "light": {"hemi": 0.75, "sunI": 0.7, "sun": "#cfdff2"},
        },
        compose={"see": [{"id": "sk1"}, {"id": "sk2"}, {"id": "sk3"}], "open": True},
    )
    reset(sb, "21")

    # ================================================================ 22 DAD PREP: ties rope to gatepost, pulls twice
    n22 = ck.n("22")
    dd22, gl22, me22 = [2.9, 0.0, 3.65], [0.0, 0.0, 2.0], [4.2, 0.0, 4.1]
    f_t1 = ck.w("22", "pulled", 0.62)
    f_t2 = ck.w("22", "twice", 0.82)
    add(
        "22", set_name="snow-pass", subject={"at": [2.1, 1.1, 2.0], "facing": 0, "h": 1.3, "min_d": 3.4},
        shot="three_quarter", azimuth=-26, azimuth_to=-14, elevation=10, elevation_to=6, fov=46, fov_to=40,
        figs={
            "dad": {"at": dd22, "facing": face_to(dd22, [2.0, 1.1, 1.7]), "look": [2.0, 1.15, 1.7]},
            "golem": {"at": gl22, "facing": 165, "look": [2.0, 1.2, 1.8]},
            "me": {"at": me22, "facing": face_to(me22, dd22), "look": [2.0, 1.15, 1.7]},
            "mum": {"at": [5.6, 0.0, 3.9], "facing": face_to([5.6, 0, 3.9], me22), "look": [4.0, 1.4, 3.1]},
        },
        acts={
            "dad": [
                {"kind": "reach", "f": 2, "len": max(14, f_t1), "target": [2.0, 1.12, 1.72]},
                {"kind": "reach", "f": f_t1, "len": 12, "target": [2.15, 1.2, 1.9]},
                {"kind": "reach", "f": f_t2, "len": 12, "target": [2.15, 1.2, 1.9]},
                expr("angry", "@pulled"),
            ],
            "golem": [{"kind": "lift", "f": "@pulled", "len": 22}],
            "me": [expr("worried", 0)],
            "mum": [expr("worried", 0), {"kind": "reach", "f": 6, "len": 22, "target": [4.0, 1.45, 3.08]}],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}, "dad": {"scale": 1.05}},
            "bootProps": [hook_pair([4.0, 1.35, 3.08])],
            "blockProps": [
                knot_prop([2.0, 1.10, 1.68]),
                hip_coil(dd22, side=1),
                *rope_links([(0, [2.0, 1.1, 1.7]), (n22, [2.0, 1.1, 1.7])],
                            [(0, [3.1, 0.95, 3.6]), (f_t1 + 4, [3.25, 1.0, 3.75]), (f_t1 + 10, [3.1, 0.95, 3.6]),
                             (f_t2 + 4, [3.25, 1.0, 3.75]), (n22, [3.1, 0.95, 3.6])], n=8, sag=0.08),
            ],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:me@0-end", "exit:mum@0-end", "exit:golem@0-end"],
        },
        compose={"see": [{"at": [2.0, 1.15, 1.7], "f": [0, "end"]}, {"id": "dad"}]},
    )
    reset(sb, "22")

    # ================================================================ 23 REVERSAL WALK: Dad on top of snow that ate iron
    n23 = ck.n("23")
    p0, p1 = [2.4, 0.0, 0.2], [6.6, 0.0, -6.2]
    f_end_walk = min(n23 - 4, int(round(math.dist(p0, p1) / 0.105)) + 2)
    add(
        "23", set_name="snow-pass", subject="dad", shot="ground_level",
        azimuth=30, azimuth_to=18, elevation=7, elevation_to=4, fov=46, fov_to=41,
        figs={
            "dad": {"walk": {"via": [p0, [4.5, 0.0, -3.0], p1], "start": 2, "speed": 0.105}, "look": [6.0, 0.4, -8.0]},
            "hunt1": {"at": [6.0, -1.0, -8.0], "facing": 5, "look": "dad"},
            "hunt2": {"at": [9.0, -1.0, -10.0], "facing": -15, "look": "dad"},
            "golem": {"at": [0.0, 0.0, 2.0], "facing": 165},
        },
        acts={
            "dad": [expr("angry", 0)],
            "hunt1": [expr("shock", "@walked")],
            "golem": [{"kind": "lift", "f": 0, "len": n23}],
        },
        raw={
            "armor": {"dad": DAD_ARMOR, "hunt1": "iron", "hunt2": "iron"},
            "boots": {"dad": {"scale": 1.08}, "hunt1": {"scale": 1.0}, "hunt2": {"scale": 1.0}},
            "blockProps": [
                knot_prop([2.0, 1.1, 1.7]),
                hip_coil(p0),
                *rope_links([(0, [2.0, 1.1, 1.7]), (n23, [2.0, 1.1, 1.7])],
                            [(0, [p0[0] - 0.25, 1.0, p0[2] + 0.1]), (f_end_walk, [p1[0] - 0.25, 1.0, p1[2] + 0.1])],
                            n=20, sag=0.10),
                *drift_collar(6.0, -8.0), *drift_collar(9.0, -10.0),
                # Crisp powder rim under each light step (stays ON y=0.02, never sinks)
                bprop([4.5, 0.0, -3.0], [box([0.7, 0.04, 0.55], tex="block/snow", color="#ffffff")]),
                bprop([5.6, 0.0, -4.6], [box([0.7, 0.04, 0.55], tex="block/snow", color="#ffffff")]),
            ],
            "bursts": [puff(14, [3.3, 0.06, -1.2], 5, 0.35), puff(28, [4.6, 0.06, -3.1], 5, 0.35), puff(42, [5.7, 0.06, -4.8], 5, 0.35)],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:hunt1@0-end", "exit:hunt2@0-end", "exit:golem@0-end"],
        },
        compose={"see": [{"id": "dad"}, {"at": [5.5, 0.15, -4.5], "f": ["mid", "end"]}]},
    )
    reset(sb, "23")

    # ================================================================ 24 ARROWS hit snow around patched boots
    n24 = ck.n("24")
    dd24 = [6.6, 0.0, -6.2]
    f_ar = ck.w("24", "Arrows", 0.15)
    add(
        "24", set_name="snow-pass", subject={"at": [6.6, 0.7, -6.2], "facing": 0, "h": 1.4, "min_d": 3.6},
        shot="low_angle", azimuth=-22, azimuth_to=-10, elevation=6, elevation_to=4, fov=46, fov_to=40,
        figs={"dad": {"at": dd24, "facing": -70, "look": [16.0, 4.0, -13.0]}},
        acts={
            "dad": [
                {"kind": "reach", "f": 0, "len": 18, "target": [6.2, 0.9, -7.6], "side": "l"},
                {"kind": "footTest", "f": "@patched", "len": 20},
                {"kind": "hold", "f": "@boots-6", "len": 18}, expr("angry", 0),
            ],
        },
        raw={
            "armor": {"dad": DAD_ARMOR},
            "boots": {"dad": {"scale": 1.1}},
            "arrows": [
                {"f": f_ar, "from": [15.8, 4.1, -11.0], "to": [5.7, 0.03, -5.7], "n": 8, "arc": 0.4, "depth": 0.42},
                {"f": f_ar + 5, "from": [16.0, 4.1, -13.0], "to": [7.35, 0.03, -5.9], "n": 8, "arc": 0.4, "depth": 0.42},
                {"f": f_ar + 11, "from": [15.8, 4.1, -15.0], "to": [6.15, 0.03, -7.1], "n": 8, "arc": 0.4, "depth": 0.42},
                {"f": f_ar + 17, "from": [16.0, 4.1, -13.0], "to": [7.15, 0.03, -6.85], "n": 8, "arc": 0.4, "depth": 0.42},
            ],
            "blockProps": [
                fur_cuffs([dd24[0], 0.02, dd24[2]], scale=1.15, facing=-70),
                hip_coil(dd24),
                stick_prop([{"f": 0, "at": [6.9, 0.02, -6.5], "rot": [12, 0, 10]}]),
                knot_prop([2.0, 1.1, 1.7]),
            ],
            "bursts": [puff(f_ar + 8, [5.7, 0.08, -5.7], 6, 0.5), puff(f_ar + 13, [7.35, 0.08, -5.9], 6, 0.5),
                       puff(f_ar + 19, [6.15, 0.08, -7.1], 6, 0.5), puff(f_ar + 25, [7.15, 0.08, -6.85], 6, 0.5)],
            "snowfall": LIGHT_SNOW,
        },
        compose={"see": [{"id": "dad"}, {"at": [6.6, 0.2, -6.2], "f": [f_ar, "end"]}]},
    )
    reset(sb, "24")

    # ================================================================ 25 WORST MOMENT: hunter grabs rope, pulls Dad in
    n25 = ck.n("25")
    f_grab = ck.w("25", "grabbed", 0.25)
    f_yank = ck.w("25", "pulled", 0.75)
    add(
        "25", set_name="snow-pass", subject={"at": [7.2, 0.55, -7.6], "facing": 0, "h": 1.6, "min_d": 4.0},
        shot="dolly_zoom", azimuth=18, azimuth_to=8, fov=48, fov_to=42,
        figs={
            "hunt1": {"at": [6.0, -1.0, -8.0], "facing": face_to([6.0, 0, -8.0], [7.2, 0.4, -7.2]), "look": [6.8, 0.8, -7.0]},
            "dad": {"at": [6.6, 0.0, -6.2], "keys": [
                {"f": 0, "at": [6.6, 0.0, -6.2], "facing": 175},
                {"f": f_grab + 6, "at": [6.9, 0.0, -6.6], "facing": 175},
                {"f": min(n25 - 6, f_yank + 6), "at": [8.0, -0.85, -7.0], "facing": 150, "ease": "expoIn"},
            ]},
            "hunt2": {"at": [9.0, -1.0, -10.0], "facing": -10, "look": "dad"},
        },
        acts={
            "hunt1": [{"kind": "reach", "f": f_grab, "len": max(18, n25 - f_grab - 2), "target": [6.8, 0.75, -7.2]}, expr("shock", "@deeper")],
            "dad": [expr("shock", f_grab + 6), {"kind": "balance", "f": f_grab + 8, "len": 22}, expr("angry", f_yank)],
            "hunt2": [expr("worried", 0)],
        },
        raw={
            "armor": {"dad": DAD_ARMOR, "hunt1": "iron", "hunt2": "iron"},
            "boots": {"dad": {"scale": 1.08}, "hunt1": {"scale": 1.0}, "hunt2": {"scale": 1.0}},
            "blockProps": [
                *drift_collar(6.0, -8.0), *drift_collar(8.0, -7.0), *drift_collar(9.0, -10.0),
                *rope_links([(0, [2.0, 1.1, 1.7]), (n25, [2.0, 1.1, 1.7])],
                            [(0, [6.4, 1.0, -6.1]), (f_grab + 6, [6.7, 1.0, -6.5]), (min(n25 - 4, f_yank + 6), [7.7, 0.35, -6.9])],
                            n=22, sag=0.05),
                hip_coil([6.6, 0.02, -6.2]),
            ],
            "bursts": [puff(min(n25 - 6, f_yank + 6), [8.0, 0.1, -7.0], 16, 1.3), puff(f_grab + 10, [6.0, 0.1, -8.0], 10, 0.9)],
            "shocks": [{"f": min(n25 - 8, f_yank + 4), "at": [8.0, 0.1, -7.0], "rings": "ground", "radius": 2.0, "shake": [0.12, 10]}],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:hunt2@0-end"],
        },
        compose={"see": [{"id": "dad"}, {"id": "hunt1"}]},
    )
    reset(sb, "25")

    # ================================================================ 26 RULE HOLDS: golem too heavy -> holds rope on stone
    gl26 = [0.0, 0.0, 2.0]
    add(
        "26", set_name="snow-pass", subject="golem", shot="low_angle",
        azimuth=24, azimuth_to=12, elevation=4, elevation_to=2, fov=46, fov_to=41,
        figs={
            "golem": {"at": gl26, "facing": 155, "look": [7.5, 0.8, -7.0]},
            "mum": {"at": [1.3, 0.0, 2.8], "facing": 150, "look": [7.5, 0.8, -7.0]},
            "me": {"at": [3.7, 0.0, 3.5], "facing": 160, "look": [7.5, 0.8, -7.0]},
        },
        acts={
            "golem": [{"kind": "lift", "f": 0, "len": ck.n("26")}, {"kind": "stomp", "f": "@stone-8", "len": 14}],
            "mum": [{"kind": "reach", "f": "@heavy", "len": 24, "target": [0.6, 1.2, 1.6]}, expr("worried", 0)],
            "me": [expr("shock", 0), {"kind": "lookHands", "f": "@stone", "len": 16}],
        },
        raw={
            "armor": {"me": ME_IRON_ARMOR},
            "boots": {"me": {"scale": 1.18, "flop": 0.35}},
            "blockProps": [
                *rope_links([(0, [0.2, 1.7, 1.8]), (ck.n("26"), [0.2, 1.7, 1.8])], [(0, [7.6, 0.4, -6.9]), (ck.n("26"), [7.6, 0.4, -6.9])], n=22, sag=0.04),
                bprop([0.0, 0.0, 0.4], [box([2.2, 0.12, 0.25], tex="block/cobblestone", color="#8d959e")]),
                bprop([0.0, 0.02, -1.2], [box([1.6, 0.08, 0.8], tex="block/powder_snow", color="#f2f6fb")]),
            ],
            "shocks": [{"f": "@stone-4", "at": [0.0, 0.0, 0.4], "rings": "ground", "radius": 1.8, "shake": [0.10, 8]}],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:mum@0-end", "exit:me@0-end"],
        },
        compose={"see": [{"id": "golem"}, {"at": [0.0, 0.1, 0.8], "f": [0, "end"]}]},
    )
    reset(sb, "26")

    # ================================================================ 27 BOOT SWAP: kick iron off, grab Mum's pair off hook
    n27 = ck.n("27")
    f_kick = min(n27 // 2 - 4, ck.w("27", "kicked", 0.28))
    f_grab27 = max(f_kick + 8, ck.w("27", "grabbed", 0.68))
    me27a, me27b = [3.4, 0.0, 3.7], [3.9, 0.0, 3.75]
    add(
        "27", set_name="snow-pass", subject={"at": [3.5, 0.8, 2.6], "facing": 0, "h": 1.3, "min_d": 3.2},
        shot="three_quarter", azimuth=-24, azimuth_to=-12, elevation=12, elevation_to=8, fov=46, fov_to=40,
        cam_overrides={"shots": [
            {"shot": "prop_closeup", "move": "cut", "subject": {"at": [3.4, 0.45, 3.7], "facing": 0, "h": 0.8, "min_d": 2.4},
             "start": 0, "end": f_kick + 6, "azimuth": -20, "azimuthTo": -8, "elevation": 26, "elevationTo": 20, "fov": 44, "fovTo": 40, "headroom": 0.24},
            {"shot": "three_quarter", "move": "cut", "subject": {"at": [3.9, 1.1, 2.9], "facing": 0, "h": 1.2, "min_d": 3.0},
             "start": f_kick + 6, "azimuth": 18, "azimuthTo": 8, "elevation": 8, "elevationTo": 5, "fov": 45, "fovTo": 39, "headroom": 0.24},
        ]},
        figs={
            "me": {"keys": [
                {"f": 0, "at": me27a, "facing": -10},
                {"f": f_kick + 6, "at": me27b, "facing": -35},
            ], "look": [4.0, 1.4, 3.08]},
            "mum": {"at": [5.3, 0.0, 4.0], "facing": face_to([5.3, 0, 4.0], me27b), "look": eye_of("me", me27b)},
        },
        acts={
            "me": [
                {"kind": "kick", "f": max(2, f_kick - 6), "len": 14},
                {"kind": "reach", "f": f_grab27, "len": max(12, n27 - f_grab27 - 2), "target": [4.0, 1.42, 3.08]},
                expr("angry", f_grab27),
            ],
            "mum": [{"kind": "nod", "f": "@pair", "len": 12}, expr("happy", "@pair")],
        },
        raw={
            "armor": {
                "me": [
                    {"f": 0, "tier": "iron", "pieces": ["boots"]},
                    {"f": f_kick + 2, "tier": "none"},
                    {"f": min(n27 - 4, f_grab27 + 12), "tier": "leather", "pieces": ["boots"], "dye": MY_LEATHER},
                ],
            },
            "boots": {"me": {"scale": 1.18, "flop": 0.4}},
            "bootProps": [
                # Kicked-off right iron boot arcs toward the snow lip [3.0,0.02,-3.8] (lands there, paid off in 30)
                {"pair": False, "dye": IRON, "scale": 1.1, "f1": f_kick + 18, "path": [
                    {"f": f_kick, "at": [3.3, 0.06, 3.6], "rot": [0, 0, 0]},
                    {"f": f_kick + 9, "at": [2.9, 0.9, -0.6], "rot": [-60, 20, 25]},
                    {"f": f_kick + 18, "at": [2.8, 0.04, -1.7], "rot": [-15, 20, 10]},
                ]},
                # Mum's patched pair comes off the hook into my hands at f_grab27
                hook_pair([4.0, 1.35, 3.08], f1=f_grab27 + 10, keys=[
                    {"f": 0, "at": [4.0, 1.35, 3.08]},
                    {"f": f_grab27 + 4, "at": [4.0, 1.35, 3.08]},
                    {"f": f_grab27 + 10, "at": [3.85, 1.05, 2.95]},
                ]),
            ],
            "blockProps": [
                coil_prop([2.6, 0.02, 3.2], scale=1.0, vertical=False),
            ],
            "snowfall": LIGHT_SNOW,
            "tags": ["exit:mum@0-end"],
        },
        compose={"see": [{"at": [3.4, 0.3, 3.7], "f": [0, f_kick + 6]}, {"at": [4.0, 1.4, 3.08], "f": [f_kick + 6, "end"]}]},
    )
    reset(sb, "27")

    # ================================================================ 28 HERO RUN: my feet stay on top; second rope out (SAD IN)
    n28 = ck.n("28")
    q0, q1 = [3.2, 0.0, 0.4], [6.9, 0.0, -6.0]
    f_run = ck.w("28", "ran", 0.45)
    f_arrive = min(n28 - 4, f_run + int(round(math.dist(q0, q1) / 0.115)))
    add(
        "28", set_name="snow-pass", subject="me", shot="lead_front",
        azimuth=28, azimuth_to=16, elevation=8, elevation_to=5, fov=46, fov_to=41,
        figs={
            "me": {"walk": {"via": [q0, [5.0, 0.0, -2.8], q1], "start": f_run, "speed": 0.115}, "look": [7.8, 0.6, -6.9]},
            "dad": {"at": [8.0, -1.0, -7.0], "facing": 140, "look": "me"},
        },
        acts={
            "me": [{"kind": "footTest", "f": 2, "len": max(12, f_run - 2)}, expr("shock", "@top"), expr("angry", f_run)],
            "dad": [expr("happy", "@Dad"), {"kind": "reach", "f": f_arrive - 4, "len": 18, "target": [7.2, 0.8, -6.4], "side": "l"}],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.0}, "dad": {"scale": 1.05}},
            "blockProps": [
                red_stitch([q0[0], 0.02, q0[2]], scale=0.9),
                hip_coil([8.0, -0.85, -7.0]),
                *drift_collar(8.0, -7.0),
                *rope_links([(0, [0.2, 1.5, 1.9]), (n28, [0.2, 1.5, 1.9])],
                            [(0, [q0[0] - 0.2, 0.85, q0[2] + 0.1]), (f_run, [q0[0] - 0.2, 0.85, q0[2] + 0.1]), (f_arrive, [q1[0] - 0.2, 0.85, q1[2] + 0.1])],
                            n=20, sag=0.08),
                bprop([5.0, 0.0, -2.8], [box([0.65, 0.04, 0.5], tex="block/snow", color="#ffffff")]),
                bprop([6.0, 0.0, -4.5], [box([0.65, 0.04, 0.5], tex="block/snow", color="#ffffff")]),
            ],
            "bursts": [puff(f_run + 10, [4.2, 0.06, -1.5], 5, 0.35), puff(f_run + 22, [5.3, 0.06, -3.3], 5, 0.35)],
            "snowfall": {**LIGHT_SNOW, "density": 0.15},
            "light": {"hemi": 0.85, "sunI": 0.85, "sun": "#ffe4b8"},
            "tags": ["exit:dad@0-end", "exit:golem@0-end"],
        },
        compose={"see": [{"id": "me"}, {"at": [5.0, 0.15, -2.8], "f": [f_run, f_arrive]}]},
    )
    reset(sb, "28")

    # ================================================================ 29 SAVE: pull Dad out, then both hunters onto stones
    n29 = ck.n("29")
    f_haul = min(n29 // 2 + 2, ck.w("29", "pulled", 0.40))
    add(
        "29", set_name="snow-pass", subject={"at": [3.2, 0.8, 1.2], "facing": 0, "h": 1.8, "min_d": 5.2},
        shot="wide", azimuth=-18, azimuth_to=-6, elevation=10, elevation_to=7, fov=48, fov_to=43,
        cam_overrides={"shots": [
            {"shot": "three_quarter", "move": "cut", "subject": {"at": [7.4, 0.5, -6.8], "facing": 0, "h": 1.5, "min_d": 4.2},
             "start": 0, "end": f_haul, "azimuth": 22, "azimuthTo": 12, "elevation": 8, "elevationTo": 5, "fov": 46, "fovTo": 42, "headroom": 0.24},
            {"shot": "wide", "move": "cut", "subject": {"at": [3.2, 0.8, 1.6], "facing": 0, "h": 1.8, "min_d": 5.2},
             "start": f_haul, "azimuth": -18, "azimuthTo": -6, "elevation": 10, "elevationTo": 7, "fov": 48, "fovTo": 43, "headroom": 0.24},
        ]},
        figs={
            "dad": {"at": [8.0, -1.0, -7.0], "keys": [
                {"f": 0, "at": [8.0, -0.85, -7.0], "facing": 150},
                {"f": f_haul - 1, "at": [5.4, 0.06, -3.8], "facing": 150},
                {"f": f_haul, "at": [2.4, 0.0, 1.0], "facing": 20},
            ]},
            "me": {"at": [6.9, 0.0, -6.0], "keys": [
                {"f": 0, "at": [6.9, 0.0, -6.0], "facing": 150},
                {"f": f_haul - 1, "at": [4.8, 0.06, -3.2], "facing": 150},
                {"f": f_haul, "at": [1.2, 0.0, 1.8], "facing": 40},
            ]},
            "hunt1": {"keys": [{"f": f_haul, "at": [3.8, 0.0, 1.6], "facing": 15}]},
            "hunt2": {"keys": [{"f": f_haul, "at": [5.9, 0.0, 3.4], "facing": 5}]},
            "golem": {"keys": [{"f": f_haul, "at": [0.0, 0.0, 2.2], "facing": 60}]},
            "mum": {"keys": [{"f": f_haul, "at": [4.6, 0.0, 4.2], "facing": 160}]},
        },
        acts={
            "dad": [{"kind": "drag", "f": 0, "len": f_haul}, {"kind": "sit", "f": f_haul + 2, "len": n29 - f_haul - 2}, expr("happy", f_haul + 4)],
            "me": [{"kind": "drag", "f": 0, "len": f_haul}, {"kind": "reach", "f": f_haul + 2, "len": 20, "target": [2.2, 0.9, 1.2]}, expr("happy", f_haul + 6)],
            "hunt1": [{"kind": "sit", "f": f_haul + 2, "len": n29 - f_haul - 2}, expr("sad", f_haul + 4)],
            "hunt2": [{"kind": "sit", "f": f_haul + 2, "len": n29 - f_haul - 2}, expr("worried", f_haul + 4)],
            "golem": [{"kind": "lift", "f": f_haul, "len": n29 - f_haul}],
            "mum": [{"kind": "reach", "f": f_haul + 4, "len": 20, "target": [3.8, 0.9, 1.8]}, expr("happy", f_haul + 4)],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR, "hunt1": "iron", "hunt2": "iron"},
            "boots": {"me": {"scale": 1.0}, "dad": {"scale": 1.05}, "hunt1": {"scale": 1.0}, "hunt2": {"scale": 1.0}},
            "blockProps": [
                *drift_collar(8.0, -7.0),
                *rope_links([(0, [2.0, 1.1, 1.7]), (f_haul, [2.0, 1.1, 1.7])],
                            [(0, [7.6, 0.4, -6.8]), (f_haul, [2.4, 0.9, 1.1])], n=20, sag=0.05),
                bprop([2.0, 0.02, 2.4], [box([0.6, 0.12, 0.6], tex="block/hay_block", color=HEMP)], f0=f_haul),
                # Mum's wool blanket over hunt1's shoulders on stone
                bprop([3.8, 0.55, 1.7], [box([0.72, 0.45, 0.55], tex="block/red_wool", color="#b84a3e")], f0=f_haul + 4),
            ],
            "snowfall": {**LIGHT_SNOW, "density": 0.14},
            "light": {"hemi": 0.88, "sunI": 0.9, "sun": "#ffe4b8"},
            "tags": ["exit:golem@0-end", "exit:mum@0-end", "exit:hunt1@0-end", "exit:hunt2@0-end"],
        },
        compose={"see": [{"id": "dad", "f": [0, "end"]}, {"id": "me", "f": [f_haul, "end"]}, {"id": "hunt1", "f": [f_haul + 4, "end"]}]},
    )
    reset(sb, "29")

    # ================================================================ 30 COST MADE VISIBLE: my big iron boots sink out of sight
    n30 = ck.n("30")
    f_sink30 = ck.w("30", "sinking", 0.62)
    sink_keys = [
        {"f": 0, "at": [2.8, 0.03, -1.8]},
        {"f": f_sink30, "at": [2.8, -0.25, -1.82]},
        {"f": min(n30 - 2, f_sink30 + 16), "at": [3.0, -1.55, -2.0]},
    ]
    add(
        "30", set_name="snow-pass", subject={"at": [2.85, 0.15, -1.85], "facing": 0, "h": 0.8, "min_d": 2.8},
        shot="prop_closeup", azimuth=16, azimuth_to=6, elevation=22, elevation_to=16, fov=44, fov_to=39,
        figs={
            "me": {"at": [2.1, 0.0, -0.3], "facing": 160, "look": [2.85, 0.1, -1.85]},
        },
        acts={"me": [{"kind": "lookHands", "f": 4, "len": 18}, expr("worried", "@behind"), expr("happy", "@sight-4")]},
        raw={
            "armor": {"me": ME_LEATHER_ARMOR},
            "boots": {"me": {"scale": 1.0}},
            "bootProps": [{"pair": True, "dye": IRON, "scale": 1.25, "path": sink_keys, "f1": min(n30 - 1, f_sink30 + 17)}],
            "blockProps": [
                *iron_toe_caps(sink_keys, pair=True),
                *drift_collar(3.0, -2.0),
                red_stitch([2.1, 0.0, -0.3], scale=0.9),
            ],
            "bursts": [puff(f_sink30 + 14, [3.0, 0.08, -2.0], 12, 0.8)],
            "slumps": [{"f": f_sink30 + 15, "cells": [[3, -1, -2]], "amt": 1.0, "len": 12}],
            "snowfall": {**LIGHT_SNOW, "density": 0.12},
            "light": {"hemi": 0.88, "sunI": 0.9, "sun": "#ffe4b8"},
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"at": [2.85, 0.15, -1.85], "f": [0, "end"]}]},
    )
    reset(sb, "30")

    # ================================================================ 31 CLUE LIST 1: patched leather + two pulls on every lace
    n31 = ck.n("31")
    dd31, me31 = [2.4, 0.0, 1.2], [3.3, 0.0, 2.0]
    f_lace31 = ck.w("31", "Two", 0.45)
    add(
        "31", set_name="snow-pass", subject={"at": [3.1, 0.8, 1.9], "facing": 0, "h": 1.8, "min_d": 4.2},
        shot="high_angle", azimuth=-120, azimuth_to=-108, elevation=40, elevation_to=36, fov=44, fov_to=39,
        figs={
            "me": {"at": me31, "facing": -15, "look": [3.2, 0.2, 2.0]},
            "dad": {"at": dd31, "facing": face_to(dd31, me31), "look": [3.2, 0.3, 2.0]},
        },
        acts={
            "me": [{"kind": "reach", "f": f_lace31, "len": 12, "target": [3.2, 0.2, 2.05]}, {"kind": "reach", "f": f_lace31 + 14, "len": 12, "target": [3.2, 0.2, 2.05]}, expr("happy", 4)],
            "dad": [expr("happy", 0), {"kind": "nod", "f": "@lace", "len": 12}],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.05}, "dad": {"scale": 1.08}},
            "blockProps": [
                red_stitch([me31[0], 0.0, me31[2]], scale=1.15),
                fur_cuffs([dd31[0], 0.0, dd31[2]], scale=1.1),
                hip_coil(dd31),
                bprop([3.2, 0.22, 2.12], [box([0.15, 0.035, 0.05], color="#f3ead8"), box([0.05, 0.035, 0.15], color="#f3ead8")], keys=[
                    {"f": 0, "at": [3.2, 0.22, 2.12]},
                    {"f": f_lace31 + 4, "at": [3.2, 0.32, 2.12]},
                    {"f": f_lace31 + 10, "at": [3.2, 0.22, 2.12]},
                    {"f": f_lace31 + 18, "at": [3.2, 0.32, 2.12]},
                    {"f": f_lace31 + 24, "at": [3.2, 0.22, 2.12]},
                ]),
            ],
            "light": {"hemi": 0.9, "sunI": 0.95, "sun": "#ffe7c2"},
            "tags": ["exit:dad@0-end"],
        },
        compose={"see": [{"at": [3.2, 0.25, 2.05], "f": [0, "end"]}]},
    )
    reset(sb, "31")

    # ================================================================ 32 CLUE LIST 2: rope on belt + stick before every step
    n32 = ck.n("32")
    dd32 = [2.0, 0.0, 0.8]
    f_stick32 = ck.w("32", "stick", 0.58)
    add(
        "32", set_name="snow-pass", subject={"at": [1.9, 1.0, 0.2], "facing": 180, "h": 1.5, "min_d": 3.6},
        shot="three_quarter", azimuth=26, azimuth_to=14, elevation=8, elevation_to=6, fov=45, fov_to=40,
        figs={
            "dad": {"at": dd32, "facing": 170, "look": [2.2, 0.2, -1.2]},
            "me": {"at": [1.0, 0.0, 1.3], "facing": 165, "look": [2.2, 0.2, -1.2]},
        },
        acts={
            "dad": [
                {"kind": "reach", "f": 2, "len": max(12, f_stick32), "target": [1.88, 0.98, 0.55], "side": "l"},
                {"kind": "reach", "f": f_stick32, "len": max(14, n32 - f_stick32 - 2), "target": [2.25, 1.0, -0.2]},
                expr("happy", "@step"),
            ],
            "me": [expr("happy", "@step"), {"kind": "nod", "f": "@before", "len": 12}],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.0}, "dad": {"scale": 1.05}},
            "blockProps": [
                coil_prop([1.84, 0.82, 0.58], scale=1.15),
                red_stitch([1.0, 0.0, 1.3], scale=0.9),
                knot_prop([2.0, 1.1, 1.7]),
                stick_prop([
                    {"f": 0, "at": [2.2, 0.1, -0.3], "rot": [30, 0, -10]},
                    {"f": f_stick32 + 6, "at": [2.25, -0.05, -1.2], "rot": [32, 0, -8]},
                    {"f": f_stick32 + 14, "at": [2.2, 0.12, -0.9], "rot": [36, 0, -10]},
                ]),
            ],
            "bursts": [puff(f_stick32 + 7, [2.25, 0.08, -1.2], 6, 0.45)],
            "light": {"hemi": 0.9, "sunI": 0.95, "sun": "#ffe7c2"},
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"at": [1.7, 1.0, 0.9], "f": [0, f_stick32]}, {"at": [2.25, 0.2, -1.1], "f": [f_stick32, "end"]}]},
    )
    reset(sb, "32")

    # ================================================================ 33 HELMET PAYOFF: first man Dad pulled out gave it
    n33 = ck.n("33")
    f_give = min(n33 // 2, ck.w("33", "gave", 0.65))
    add(
        "33", set_name="hearth-cabin", subject={"at": [5.0, 2.75, -2.35], "facing": 0, "h": 0.7, "min_d": 2.4},
        shot="prop_closeup", azimuth=8, azimuth_to=0, elevation=4, fov=42, fov_to=38,
        cam_overrides={"shots": [
            {"shot": "prop_closeup", "move": "cut", "subject": {"at": [5.0, 2.75, -2.35], "facing": 0, "h": 0.7, "min_d": 2.4},
             "start": 0, "end": f_give, "azimuth": 10, "azimuthTo": 2, "elevation": 4, "elevationTo": 2, "fov": 42, "fovTo": 37, "headroom": 0.24},
            {"shot": "three_quarter", "move": "cut", "subject": {"at": [4.6, 1.25, -0.6], "facing": 0, "h": 1.4, "min_d": 3.6},
             "start": f_give, "azimuth": -16, "azimuthTo": -6, "elevation": 6, "elevationTo": 4, "fov": 46, "fovTo": 41, "headroom": 0.24},
        ]},
        figs={
            "dad": {"keys": [{"f": f_give, "at": [4.6, 0.0, -0.6], "facing": 90}], "look": [5.8, 1.2, -0.5]},
            "hunt1": {"keys": [{"f": f_give, "at": [5.9, 0.0, -0.5], "facing": -90}], "look": eye_of("dad", [4.6, 0, -0.6])},
            "me": {"keys": [{"f": f_give, "at": [4.5, 0.0, 2.4], "facing": -35}], "look": [5.2, 1.5, -0.55]},
            "hunt2": {"at": [7.2, 0.0, 0.6], "facing": -60},
            "mum": {"at": [1.8, 0.0, 2.7], "facing": 55},
        },
        acts={
            "hunt1": [{"kind": "present", "f": f_give + 2, "len": max(16, n33 - f_give - 4)}, expr("happy", f_give + 4)],
            "dad": [{"kind": "reach", "f": f_give + 6, "len": max(14, n33 - f_give - 8), "target": [5.25, 1.45, -0.55]}, expr("happy", f_give + 8)],
            "me": [expr("shock", f_give + 6)],
            "hunt2": [{"kind": "sit", "f": 0, "len": n33}],
            "mum": [expr("happy", f_give)],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.0}, "dad": {"scale": 1.0}},
            "blockProps": [
                dented_helmet([5.0, 2.52, -2.35], f1=f_give - 1),
                dented_helmet([5.25, 1.35, -0.55], f0=f_give, keys=[
                    {"f": f_give, "at": [5.25, 1.35, -0.55], "facing": -90},
                    {"f": min(n33 - 4, f_give + 14), "at": [5.0, 1.42, -0.55], "facing": -60},
                ]),
                hip_coil([4.6, 0, -0.6]),
                bprop([7.2, 0.35, 0.7], [box([0.75, 0.55, 0.6], tex="block/cyan_wool", color="#4d8ea3")]),
            ],
            "light": {"hemi": 0.95, "sunI": 0.55, "sun": "#ffd79b"},
            "tags": ["exit:hunt2@0-end", "exit:mum@0-end", "exit:me@0-end"],
        },
        compose={"see": [{"at": [5.0, 2.75, -2.35], "f": [0, f_give]}, {"id": "hunt1", "f": [f_give, "end"]}, {"id": "dad", "f": [f_give, "end"]}]},
    )
    reset(sb, "33")

    # ================================================================ 34 THESIS: never scared to fight; ready to go get people
    n34 = ck.n("34")
    me34, dd34 = [4.5, 0.0, 2.3], [4.7, 0.0, -0.5]
    add(
        "34", set_name="hearth-cabin", subject="two:me,dad", shot="two_shot",
        azimuth=14, azimuth_to=4, elevation=5, elevation_to=3, fov=45, fov_to=39,
        figs={
            "me": {"at": me34, "facing": face_to(me34, [4.7, 1.3, -0.4]), "look": eye_of("dad", dd34)},
            "dad": {"at": dd34, "facing": face_to(dd34, me34), "look": eye_of("me", me34)},
            "mum": {"at": [2.4, 0.0, 2.8], "facing": 55, "look": "me"},
        },
        acts={
            "dad": [{"kind": "careTap", "f": "@ready", "len": 22}, expr("happy", "@ready")],
            "me": [expr("worried", 0), {"kind": "lookHands", "f": "@scared", "len": 16}, expr("happy", "@people-4"), {"kind": "nod", "f": "@people", "len": 12}],
            "mum": [expr("happy", 4)],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.0}, "dad": {"scale": 1.05}},
            "blockProps": [
                dented_helmet([4.75, 1.04, -0.55], facing=-30),
                fur_cuffs([dd34[0], 0.0, dd34[2]], facing=160),
                red_stitch([me34[0], 0.0, me34[2]], scale=0.9),
                hip_coil(dd34),
            ],
            "light": {"hemi": 0.95, "sunI": 0.6, "sun": "#ffdba6"},
            "tags": ["exit:mum@0-end"],
        },
        compose={"see": [{"id": "me"}, {"id": "dad"}]},
    )

    # ================================================================ 35 CUT 3: next morning, Dad pulls MY laces twice
    n35 = ck.n("35")
    dd35, me35 = [-0.2, 0.0, 2.2], [0.3, 0.0, 3.2]
    f_l1 = ck.w("35", "pulled", 0.55)
    f_l2 = ck.w("35", "twice", 0.82)
    add(
        "35", cut=True, set_name="snow-gate-dawn", subject={"at": [0.2, 0.55, 2.9], "facing": 0, "h": 1.1, "min_d": 3.0},
        shot="three_quarter", azimuth=-22, azimuth_to=-10, elevation=16, elevation_to=10, fov=45, fov_to=39,
        figs={
            "dad": {"at": dd35, "facing": face_to(dd35, [0.3, 0.25, 3.2]), "look": [0.3, 0.25, 3.2]},
            "me": {"at": me35, "facing": face_to(me35, dd35), "look": eye_of("dad", dd35)},
            "mum": {"at": [-1.9, 0.0, 4.4], "facing": 60, "look": [0.1, 0.8, 2.8]},
            "golem": {"at": [7.6, 0.0, 3.6], "facing": 15},
        },
        acts={
            "dad": [
                {"kind": "reach", "f": f_l1, "len": 12, "target": [0.3, 0.2, 3.22]},
                {"kind": "reach", "f": f_l2, "len": 12, "target": [0.3, 0.2, 3.22]},
                expr("happy", 2),
            ],
            "me": [expr("happy", 0), {"kind": "lookHands", "f": "@leather", "len": 18}, {"kind": "footTest", "f": f_l2 + 6, "len": 14}],
            "mum": [expr("happy", 0)],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.05}, "dad": {"scale": 1.06}},
            "blockProps": [
                red_stitch([me35[0], 0.0, me35[2]], scale=1.1),
                fur_cuffs([dd35[0], 0.0, dd35[2]], scale=1.05),
                hip_coil(dd35),
                bprop([0.3, 0.22, 3.28], [box([0.15, 0.035, 0.05], color="#f3ead8"), box([0.05, 0.035, 0.15], color="#f3ead8")], keys=[
                    {"f": 0, "at": [0.3, 0.22, 3.28]},
                    {"f": f_l1 + 4, "at": [0.3, 0.32, 3.28]},
                    {"f": f_l1 + 10, "at": [0.3, 0.22, 3.28]},
                    {"f": f_l2 + 4, "at": [0.3, 0.32, 3.28]},
                    {"f": f_l2 + 10, "at": [0.3, 0.22, 3.28]},
                ]),
                stick_prop([{"f": 0, "at": [-0.5, 0.0, 2.0], "rot": [0, 0, 8]}]),
            ],
            "sunAim": {"az": 105, "el": 18},
            "light": {"hemi": 0.9, "sunI": 1.15, "sun": "#ffe2b2"},
            "tags": ["exit:mum@0-end", "exit:golem@0-end"],
        },
        compose={"see": [{"id": "me"}, {"id": "dad"}, {"at": [0.3, 0.25, 3.25], "f": [f_l1, "end"]}]},
    )

    # ================================================================ 36 IMAGE PAYOFF: rope on my belt, we cross together
    n36 = ck.n("36")
    d0, d1 = [-0.3, 0.0, 0.6], [-0.5, 0.0, -4.6]
    m0, m1 = [0.5, 0.0, 1.0], [0.6, 0.0, -4.2]
    f_tie = ck.w("36", "tied", 0.22)
    f_cross = min(n36 - 30, ck.w("36", "crossed", 0.62))
    add(
        "36", set_name="snow-gate-dawn", subject="two:dad,me", shot="follow_rear",
        azimuth=12, azimuth_to=4, elevation=9, elevation_to=7, fov=47, fov_to=43,
        figs={
            "dad": {"walk": {"via": [d0, d1], "start": f_cross, "speed": 0.085}, "look": [0.0, 0.5, -8.0]},
            "me": {"walk": {"via": [m0, m1], "start": f_cross + 2, "speed": 0.085}, "look": "dad"},
            "mum": {"at": [-2.0, 0.0, 2.6], "facing": 170, "look": [0.0, 0.8, -2.0]},
            "golem": {"at": [7.4, 0.0, 3.6], "facing": 175},
        },
        acts={
            "dad": [{"kind": "reach", "f": f_tie, "len": max(12, f_cross - f_tie), "target": [0.35, 0.85, 1.0]}, expr("happy", 0)],
            "me": [expr("happy", 0), {"kind": "nod", "f": "@belt", "len": 12}],
            "mum": [{"kind": "wave", "f": f_cross + 6, "len": 18}, expr("happy", 0)],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.05}, "dad": {"scale": 1.06}},
            "blockProps": [
                hip_coil(d0),
                knot_prop([0.35, 0.85, 1.0]),
                *rope_links([(0, [-0.05, 0.95, 0.65]), (f_cross, [-0.05, 0.95, 0.65]), (n36, [-0.25, 0.95, -4.5])],
                            [(0, [0.35, 0.85, 1.0]), (f_cross, [0.35, 0.85, 1.0]), (n36, [0.45, 0.85, -4.15])],
                            n=12, sag=0.10),
                stick_prop([{"f": 0, "at": [-0.65, 0.02, 0.4], "rot": [16, 0, 8]},
                            {"f": f_cross, "at": [-0.65, 0.02, 0.4], "rot": [16, 0, 8]},
                            {"f": n36, "at": [-0.85, 0.02, -4.8], "rot": [16, 0, 8]}]),
                # Half-buried iron gear out in the drift: dull grey shoulder/boot top peeking from snow mound
                bprop([4.8, 0.35, -6.5], [box([0.42, 0.18, 0.42], tex="block/iron_block", color="#b9c4d2")]),
                bprop([-5.5, 0.30, -7.4], [box([0.38, 0.14, 0.30], tex="block/iron_block", color="#aeb9c8")]),
                bprop([0.0, 0.0, -2.6], [box([1.8, 0.03, 3.8], tex="block/snow", color="#ffffff")]),
            ],
            "sunAim": {"az": 105, "el": 20},
            "light": {"hemi": 0.92, "sunI": 1.18, "sun": "#ffe3b3"},
            "tags": ["exit:mum@0-end", "exit:golem@0-end"],
        },
        compose={"see": [{"id": "dad"}, {"id": "me"}, {"at": [0.0, 0.2, -3.5], "f": [f_cross, "end"]}]},
    )

    # ================================================================ 37 CTA over shared crossing (no chime, no pop) -> fade
    n37 = ck.n("37")
    add(
        "37", set_name="snow-gate-dawn", subject="two:dad,me", shot="three_quarter",
        azimuth=-16, azimuth_to=-4, elevation=8, elevation_to=6, fov=45, fov_to=42,
        figs={
            "dad": {"walk": {"via": [[-0.5, 0.0, -4.6], [-0.6, 0.0, -6.8]], "start": 0, "speed": 0.06}, "look": "me"},
            "me": {"walk": {"via": [[0.6, 0.0, -4.2], [0.65, 0.0, -6.2]], "start": 0, "speed": 0.055}, "look": "cam"},
            "mum": {"at": [-2.0, 0.0, 2.6], "facing": 175, "look": [0.0, 0.8, -5.0]},
        },
        acts={
            "dad": [expr("happy", 0), {"kind": "lookUp", "f": "@go-6", "len": 16}],
            "me": [expr("happy", 0), {"kind": "wave", "f": "@checks", "len": 20}, {"kind": "lookCam", "f": "@before", "len": 20}],
            "mum": [expr("happy", 0)],
        },
        raw={
            "armor": {"me": ME_LEATHER_ARMOR, "dad": DAD_ARMOR},
            "boots": {"me": {"scale": 1.05}, "dad": {"scale": 1.06}},
            "blockProps": [
                hip_coil([-0.5, 0.02, -4.6]),
                *rope_links([(0, [-0.25, 0.95, -4.5]), (n37, [-0.35, 0.95, -6.7])],
                            [(0, [0.45, 0.85, -4.15]), (n37, [0.5, 0.85, -6.1])], n=12, sag=0.10),
                bprop([4.8, 0.35, -6.5], [box([0.42, 0.18, 0.42], tex="block/iron_block", color="#b9c4d2")]),
                stick_prop([{"f": 0, "at": [-0.85, 0.02, -4.8], "rot": [16, 0, 8]}, {"f": n37, "at": [-0.95, 0.02, -7.0], "rot": [16, 0, 8]}]),
            ],
            "sunAim": {"az": 105, "el": 22},
            "light": {"hemi": 0.92, "sunI": 1.18, "sun": "#ffe5b8"},
            "fadeBlack": [["end-12", 0.0], ["end", 1.0]],
            "tags": ["exit:mum@0-end"],
        },
        compose={"see": [{"id": "dad"}, {"id": "me"}]},
    )

    from itw_director import apply as apply_director
    apply_director(sb, ck, reset)
    out = sb.write(PROJ)
    data = json.loads(out.read_text(encoding="utf-8"))
    write_shotlist(ck, data)
    print("shots:", len(data["shots"]), "| top-level cuts:", [k for k, v in data["shots"].items() if v.get("cut")])


if __name__ == "__main__":
    build()
