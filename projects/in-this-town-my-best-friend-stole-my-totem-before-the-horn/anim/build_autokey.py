#!/usr/bin/env python3
"""Shot choreography for `in-this-town-my-best-friend-stole-my-totem-before-the-horn`.

Re-anchors from `anim/shots.json` + `audio/timing.json` every run (works on --estimate before TTS, and on real
Edge-TTS/PocketSphinx aligned clocks after TTS). Three top-level hard cuts (`08` market, `20` tower interior,
`32` next-morning porch; maxCuts=3). Other set jumps wrap their first camera part in `move:"cut"` (except-me idiom)
so the picture switches cleanly with ZERO camera-path swing across unrelated world origins, and intra-cue reversals
use at most one internal `move:"cut"` (the three-item clue re-read in `30` is one unbroken hand -> rag -> wheel move).

Continuity locks:
  RED string (#d43838) = teller's totem (ripped in 12, saves friend in 24, consumed -> only empty red cord in 25..31)
  GREEN string (#46c25a) = friend's totem (tucked in brother's orange coat in 11, revealed 28, returned 32..33)
  Oil rag at friend's belt + rope-burned palms (`07` -> `18` -> `20` -> `30`); hay under landing (`13` -> `20` -> `24`)
  Keeper rings distant watch bell in `13` & `14` AFTER the horn, so `16` "the bell stopped" has a ringing bell to stop.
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
    "me": {"mob": "player", "skin": "wide/itt_red", "h": 1.8},
    "friend": {"mob": "player", "skin": "wide/itt_girl", "h": 1.8},
    "brother": {"mob": "player", "skin": "wide/itt_kid", "h": 1.8, "scale": 0.72},
    "keeper": {"mob": "villager", "overlays": ["type/plains", "profession/fletcher"], "h": 1.95},
    "baker": {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "guard1": {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
    "guard2": {"mob": "player", "skin": "wide/server_friend_a", "h": 1.8},
    "archer1": {"mob": "player", "skin": "wide/sterling", "h": 1.8},
    "archer2": {"mob": "player", "skin": "wide/explainer_builder", "h": 1.8},
    "drillguard": {"mob": "player", "skin": "wide/server_friend_b", "h": 1.8},
    "mum": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
    "fam1": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "fam2": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "vkid": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "golem1": {"mob": "iron_golem", "h": 2.7},
    "golem2": {"mob": "iron_golem", "h": 2.7},
    "ravager": {"mob": "ravager", "h": 2.2},
    "evoker": {"mob": "evoker", "h": 1.95},
    "pil1": {"mob": "pillager", "h": 1.95},
    "pil2": {"mob": "pillager", "h": 1.95},
    "pil3": {"mob": "pillager", "h": 1.95},
    "vex1": {"mob": "vex", "h": 0.9},
    "vex2": {"mob": "vex", "h": 0.9},
}

RED = "#d43838"
GREEN = "#46c25a"
GOLD_GREEN = ["#72e04c", "#ffd84d", "#fff3b0", "#4cc94a"]
TOTEM_PROPS = [
    {"id": "rtotem", "item": "totem_of_undying", "heldBy": "me"},
    {"id": "gtotem", "item": "totem_of_undying", "heldBy": "friend"},
]


def face_to(pos: list[float], target: list[float]) -> float:
    dx, dz = target[0] - pos[0], target[2] - pos[2]
    if math.hypot(dx, dz) < 1e-4:
        return 0.0
    return round(math.degrees(math.atan2(-dx, dz)), 1)


def real_h(fid: str) -> float:
    c = CAST.get(fid) or {}
    h = float(c.get("h", 1.8)) * float(c.get("scale", 1.0))
    if c.get("baby") and c.get("mob") != "player":
        h *= 0.5 if h > 1.4 else 1.0
    return h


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
          f0: int | None = None, f1: int | None = None) -> dict:
    path = [{"f": 0, "at": at}] if keys is None else keys
    d: dict = {"path": path, "boxes": boxes}
    if f0 is not None:
        d["f0"] = f0
    if f1 is not None:
        d["f1"] = f1
    return d


def cord(at: list[float], color: str, *, f0: int | None = None, f1: int | None = None,
         keys: list[dict] | None = None, scale: float = 1.0) -> dict:
    """A little pixel string loop + knot that reads red vs green even on a phone."""
    s = scale
    boxes = [
        box([0.05 * s, 0.20 * s, 0.05 * s], tex="block/white_wool", color=color, off=[-0.09 * s, 0.05 * s, 0]),
        box([0.05 * s, 0.20 * s, 0.05 * s], tex="block/white_wool", color=color, off=[0.09 * s, 0.05 * s, 0]),
        box([0.23 * s, 0.05 * s, 0.05 * s], tex="block/white_wool", color=color, off=[0, 0.25 * s, 0]),
        box([0.08 * s, 0.07 * s, 0.07 * s], tex="block/white_wool", color=color, off=[0, 0.0, 0.01]),
    ]
    return bprop(at, boxes, keys=keys, f0=f0, f1=f1)


def rope_prop(x: float, z: float, y0: float, y1: float, *, sway: bool = False) -> dict:
    h = y1 - y0
    keys = None
    if sway:
        keys = [
            {"f": 0, "at": [x, y0, z]},
            {"f": 14, "at": [x + 0.04, y0 - 0.05, z + 0.03]},
            {"f": 28, "at": [x, y0, z]},
        ]
    return bprop([x, y0, z], [box([0.09, h, 0.09], tex="block/spruce_planks", color="#d8b978", uv=[1, max(1, round(h * 2))])], keys=keys)


def wheel_prop(at: list[float], *, turn_keys: list[dict] | None = None) -> dict:
    boxes = [
        box([0.90, 0.14, 0.14], tex="block/dark_oak_planks", color="#ffffff", off=[0, 0.38, 0]),
        box([0.14, 0.90, 0.14], tex="block/dark_oak_planks", color="#ffffff", off=[0, -0.07, 0]),
        box([0.72, 0.12, 0.12], tex="block/oak_planks", color="#ffffff", off=[0, 0.39, 0]),
        box([0.22, 0.22, 0.24], tex="block/iron_block", color="#d9d9d9", off=[0, 0.34, 0.02]),
    ]
    # Second cross rotated 45 deg gives an 8-spoke read without custom meshes
    if turn_keys is not None:
        return bprop(at, boxes, keys=turn_keys)
    return bprop(at, boxes, keys=[{"f": 0, "at": at, "rot": [0, 0, 0]}])


def gate_prop(y: float = 3.2, *, keys: list[dict] | None = None) -> dict:
    """Big oak-and-iron town gate leaf across the x=-6.0..-2.0 arch (center x=-4.0), plane z=-3.85."""
    boxes: list[dict] = []
    for i in range(5):
        ox = -1.6 + i * 0.8
        boxes.append(box([0.72, 3.5, 0.20], tex="block/dark_oak_planks", color="#f2e6d4", off=[ox, 0.0, 0]))
        boxes.append(box([0.16, 0.22, 0.24], tex="block/iron_block", color="#c8ccd2", off=[ox, -0.05, 0.02]))
    for oy in (0.45, 2.75):
        boxes.append(box([3.95, 0.20, 0.26], tex="block/iron_block", color="#bfc5cc", off=[0, oy, 0.02]))
    return bprop([-4.0, y, -3.85], boxes, keys=keys)


def rag_belt(at: list[float], *, f0: int | None = None, f1: int | None = None) -> dict:
    return bprop(at, [
        box([0.18, 0.26, 0.07], tex="block/white_wool", color="#e2dccb"),
        box([0.12, 0.08, 0.075], tex="block/white_wool", color="#6f6352", off=[0.02, 0.10, 0.005]),
    ], f0=f0, f1=f1)


def wrap_prop(at: list[float]) -> dict:
    return bprop(at, [
        box([0.20, 0.30, 0.20], tex="block/white_wool", color="#f5f2e8"),
        box([0.22, 0.05, 0.22], tex="block/white_wool", color="#d9d4c5", off=[0, 0.12, 0]),
    ])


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
        """Shot-local integer frame of the first match of `word` in cue `sid` (fallback: frac of shot)."""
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
    """Zero-blend first camera part on a set change / distant-zone jump without using a top-level cut."""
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
    """Human-readable + core._parse_shotlist-compatible table kept in lockstep with shots.json / autokey.json."""
    lines = [
        "# SHOTLIST — In This Town, My Best Friend Stole My Totem Before the Horn",
        "",
        "Auto-generated by `anim/build_autokey.py` from `anim/shots.json` + `narration.md` (re-run after TTS).",
        "Top-level cuts: `08` (river market), `20` (tower interior), `32` (next-morning porch); maxCuts = 3.",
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
        lines.append(f"| {sid} | {text} | {a}-{b} ({b - a + 1} f) | {cues} | {cdesc} | {tr} | `{s.get('set') or ak.get('set') or 'gate-watch'}` |")
    (PROJ / "SHOTLIST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build() -> None:
    ck = Clock()
    spots = json.loads((PROJ / "sets/spots.json").read_text(encoding="utf-8"))
    leaves = spots["river_market"]["burst_leaves"]
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="gate-watch")

    def add(sid: str, **kw) -> None:
        # Physical arm guard: turn bodies toward world-point contacts; on lens-facing solo shots use the near
        # edge of the prop/jamb (within +-75 deg of the chest) so an arm never bends backward behind the torso.
        figs = kw.get("figs") or {}
        acts = kw.get("acts") or {}
        for fid, alist in acts.items():
            fs = figs.get(fid) or {}
            klist = fs.get("keys") or []
            pos = fs.get("at") or ((fs.get("walk") or {}).get("via") or [None])[0] or (klist[0].get("at") if klist else None)
            fc = fs.get("facing", klist[0].get("facing") if klist else None)
            if not (isinstance(pos, list) and len(pos) == 3 and isinstance(fc, (int, float))):
                continue
            for a in alist:
                tgt = a.get("target")
                if a.get("kind") not in ("reach", "point", "punch", "place", "knock", "press") or not (isinstance(tgt, list) and len(tgt) == 3):
                    continue
                dx, dz = float(tgt[0]) - float(pos[0]), float(tgt[2]) - float(pos[2])
                dist = math.hypot(dx, dz)
                if dist < 0.25:
                    continue
                rad = math.radians(float(fc))
                dot = (-math.sin(rad) * dx + math.cos(rad) * dz) / dist
                if dot < 0.05:
                    ideal = math.degrees(math.atan2(-dx, dz))
                    if fs.get("look") == "cam" and abs(float(fc)) <= 25:
                        rel = (ideal - float(fc) + 180) % 360 - 180
                        ang = math.radians(float(fc) + max(-75.0, min(75.0, rel)))
                        a["target"] = [round(float(pos[0]) - math.sin(ang) * dist, 3), tgt[1], round(float(pos[2]) + math.cos(ang) * dist, 3)]
                    elif klist and "facing" not in fs:
                        for kk in klist:
                            kk["facing"] = round(ideal, 1)
                    else:
                        fs["facing"] = round(ideal, 1)
        sb.add_shot(sid, **kw)

    def expr(e: str, f: int | str = 0) -> dict:
        return {"kind": "expr", "f": f, "expr": e}

    # ---------------------------------------------------------------- 01 HOOK: kind knot-tying vs theft line
    n01 = ck.n("01")
    me01, fr01, br01 = [-0.9, 0.0, 3.6], [0.5, 0.0, 3.35], [1.8, 0.0, 4.0]
    add(
        "01", set_name="gate-watch", subject="two:me,friend", shot="three_quarter",
        azimuth=-30, azimuth_to=-16, elevation=5, elevation_to=3, fov=44, fov_to=40,
        figs={
            "me": {"at": me01, "facing": face_to(me01, fr01), "look": "friend"},
            "friend": {"at": fr01, "facing": face_to(fr01, me01), "look": "me"},
            "brother": {"at": br01, "facing": -18, "look": eye_of("me", me01)},
            "keeper": {"at": [2.9, 0.0, 2.5], "facing": -35, "look": [2.0, 1.2, 1.4]},
            "golem1": {"at": [-7.9, 0.0, 0.8], "facing": 8},
            "guard1": {"at": [-2.4, 0.0, -1.5], "facing": 0},
        },
        props=[*TOTEM_PROPS, {"id": "bapple", "item": "apple", "heldBy": "brother"}],
        acts={
            "friend": [
                {"kind": "reach", "f": 0, "len": n01 - 12, "target": [-0.35, 1.15, 3.45]},
                expr("happy", 2), {"kind": "nod", "f": "@friend", "len": 12},
            ],
            "me": [expr("happy", 0), {"kind": "tap", "f": 6, "len": 18}, expr("worried", "@stole")],
            "brother": [{"kind": "lookHands", "f": 4, "len": 22}, expr("happy", 8)],
            "keeper": [{"kind": "reach", "f": 4, "len": 26, "target": [2.0, 1.2, 1.4]}],
        },
        raw={
            "actionBar": {"text": "SHE STOLE MY TOTEM", "f0": 0, "f1": min(82, n01 - 7), "fade": 6, "x": 44, "y": 11.5, "px": 4.5, "color": "#ffffff"},
            "bells": [{"at": [0, 0, 1], "attach": "floor", "rings": [2, max(24, n01 // 2)], "wave": "air", "radius": 3.5}],
            "blockProps": [
                cord([-0.55, 1.05, 3.82], RED),
                cord([0.32, 1.02, 3.60], GREEN, scale=0.9),
                rag_belt([0.78, 0.92, 3.42]),
                wheel_prop([2.0, 0.85, 1.45]),
                rope_prop(1.6, 1.7, 0.35, 2.4, sway=True),
                gate_prop(3.2),
            ],
            "glints": [{"actor": "me", "f": 10}],
            "tags": ["exit:keeper", "exit:golem1", "exit:guard1"],
        },
        compose={"see": [{"id": "me"}, {"id": "friend"}]},
    )

    # ---------------------------------------------------------------- 02 RULE 1: evoker totems + one-life drill
    f_drill = ck.w("02", "each", 0.50)
    f_save = ck.w("02", "saved", 0.66)
    add(
        "02", set_name="gate-watch", subject={"at": [-10.9, 0.8, 0.3], "facing": 0, "h": 1.4, "min_d": 3.6}, shot="prop_closeup",
        azimuth=-14, azimuth_to=-6, fov=44, fov_to=38,
        figs={
            "keeper": {"at": [-11.9, 0.0, 1.5], "facing": face_to([-11.9, 0, 1.5], [-11.0, 0.8, 0.3]), "look": [-11.0, 0.8, 0.3]},
            "drillguard": {"at": [-13.0, 0.0, 2.4], "facing": 10, "look": "cam"},
            "guard2": {"at": [-13.6, 0.0, 4.8], "facing": face_to([-13.6, 0.0, 4.8], [-13.0, 0.0, 2.4]), "look": eye_of("drillguard", [-13.0, 0.0, 2.4])},
        },
        acts={
            "keeper": [{"kind": "reach", "f": 2, "len": 22, "target": [-11.0, 0.6, 0.5]}, {"kind": "nod", "f": 14, "len": 12}],
            "drillguard": [
                expr("worried", 0), {"kind": "fallBack", "f": max(4, f_save - 12), "len": 26},
                {"kind": "totem", "f": f_save, "len": 26, "side": "l"},
                expr("shock", f_save), {"kind": "sitUp", "f": f_save + 18, "len": 20}, expr("happy", f_save + 24),
            ],
            "guard2": [{"kind": "point", "f": max(4, f_save - 14), "len": 18, "target": "drillguard"}, expr("happy", f_save + 20)],
        },
        raw={
            "chests": [{"at": [-11, 0, 0], "facing": "south", "open": [[0, 0.0], [8, 1.0]]}],
            "items": [
                {"item": "totem_of_undying", "f": 4, "from": [-11.0, 0.7, 0.5], "land": [-10.5, 1.0, -0.4], "spin": 0, "size": 1.25, "until": f_drill - 2},
                {"item": "totem_of_undying", "f": 10, "from": [-11.0, 0.7, 0.5], "land": [-11.6, 1.0, -0.4], "spin": 0, "size": 1.25, "until": f_drill - 2},
            ],
            "bursts": [
                {"f": f_save, "at": [-13.0, 2.2, 2.4], "colors": GOLD_GREEN, "n": 20, "speed": 2.6},
                {"f": f_save + 5, "at": [-13.0, 1.5, 2.4], "colors": GOLD_GREEN, "n": 14, "speed": 1.8},
            ],
            "blockProps": [cord([-11.0, 0.85, 0.65], RED, f1=f_drill - 2)],
        },
        compose={"see": [{"at": [-11.0, 0.7, 0.4], "f": [0, f_drill - 2]}, {"id": "drillguard", "f": [f_drill + 2, "end"]}], "open": True},
        cam_overrides={
            "shots": [
                {"shot": "prop_closeup", "move": "cut", "subject": {"at": [-10.9, 0.8, 0.3], "facing": 0, "h": 1.4, "min_d": 3.6}, "start": 0, "end": f_drill, "azimuth": -14, "azimuthTo": -6, "fov": 44, "fovTo": 38, "headroom": 0.24},
                {"shot": "three_quarter", "move": "push", "blend": 0.3, "subject": "drillguard", "start": f_drill, "azimuth": 60, "azimuthTo": 72, "elevation": 8, "elevationTo": 6, "fov": 46, "fovTo": 40, "headroom": 0.24},
            ]
        },
    )

    # ---------------------------------------------------------------- 03 RULE 2: birthday strings at twelve
    me03, fr03, kp03 = [-9.8, 0.0, 2.8], [-8.4, 0.0, 2.9], [-9.1, 0.0, 1.7]
    add(
        "03", set_name="gate-watch", subject="two:me,friend", shot="two_shot",
        azimuth=18, azimuth_to=8, elevation=5, elevation_to=3, fov=46, fov_to=40,
        figs={
            "me": {"at": me03, "facing": -14, "look": "friend"},
            "friend": {"at": fr03, "facing": 16, "look": "me"},
            "keeper": {"at": kp03, "facing": 180, "look": [-9.1, 1.2, 2.8]},
            "guard1": {"walk": {"via": [[-5.6, 0.0, -0.9], [-3.6, 0.0, -0.9]], "start": 4, "speed": 0.07}},
        },
        props=TOTEM_PROPS,
        acts={
            "keeper": [
                {"kind": "reach", "f": "@kids", "len": 20, "target": [-9.8, 1.1, 2.9]},
                {"kind": "reach", "f": "@twelve-8", "len": 20, "target": [-8.4, 1.1, 3.0]},
            ],
            "me": [expr("happy", 2), {"kind": "present", "f": "@twelve", "len": 22}, {"kind": "bump", "f": "end-18", "len": 14}],
            "friend": [expr("happy", 4), {"kind": "present", "f": "@twelve+3", "len": 22}, {"kind": "nod", "f": "end-14", "len": 12}],
        },
        raw={
            "blockProps": [cord([-9.75, 1.02, 3.08], RED), cord([-8.35, 1.02, 3.18], GREEN), rag_belt([-8.12, 0.90, 2.95])],
            "tags": ["exit:keeper@0-end", "exit:guard1"],
        },
        compose={"see": [{"id": "me"}, {"id": "friend"}]},
    )
    reset(sb, "03")

    # ---------------------------------------------------------------- 04 STAKE: brother eleven, bare wrist
    me04, fr04, br04 = [-6.4, 0.0, 6.0], [-5.2, 0.0, 5.2], [-5.8, 0.0, 6.5]
    add(
        "04", set_name="gate-watch", subject={"at": [-6.0, 1.0, 5.7], "facing": 0, "h": 1.0, "min_d": 3.4}, shot="overhead",
        azimuth=-8, azimuth_to=4, elevation=56, elevation_to=48, fov=52, fov_to=48,
        figs={
            "me": {"at": me04, "facing": face_to(me04, br04), "look": [-6.1, 0.9, 6.1]},
            "brother": {"at": br04, "facing": face_to(br04, [-6.2, 0.9, 5.9]), "look": eye_of("me", me04)},
            "friend": {"at": fr04, "facing": face_to(fr04, br04), "look": eye_of("brother", br04)},
        },
        props=TOTEM_PROPS,
        acts={
            "brother": [{"kind": "reach", "f": 4, "len": 40, "target": [-6.2, 0.95, 5.9]}, expr("worried", 8)],
            "me": [{"kind": "reach", "f": "@none-6", "len": 24, "target": [-6.1, 0.98, 6.0]}, {"kind": "careTap", "f": "@none", "len": 16}, expr("sad", "@none")],
            "friend": [expr("worried", 6)],
        },
        raw={
            "blockProps": [cord([-6.6, 1.02, 6.05], RED), cord([-5.55, 1.02, 5.25], GREEN)],
            "tags": ["exit:friend@0-end"],
        },
        compose={"see": [{"id": "brother"}, {"id": "me"}]},
    )
    reset(sb, "04")

    # ---------------------------------------------------------------- 05 RULE 3a: bell rings -> gate stays open
    r05 = ck.w("05", "rang", 0.72)
    add(
        "05", set_name="gate-watch", subject={"at": [-2.0, 1.5, 0.2], "facing": 0, "h": 2.8, "min_d": 7.4}, shot="wide",
        azimuth=-14, azimuth_to=-6, elevation=8, elevation_to=6, fov=50, fov_to=46,
        figs={
            "keeper": {"at": [0.9, 0.0, 2.8], "facing": face_to([0.9, 0, 2.8], [1.6, 1.2, 1.7]), "look": [0.0, 1.8, 1.0]},
            "fam1": {"walk": {"via": [[-4.3, 0.0, -7.2], [-4.3, 0.0, -1.2]], "start": 6, "speed": 0.11}},
            "golem1": {"at": [-7.9, 0.0, 0.8], "facing": 12},
            "guard1": {"at": [-2.4, 0.0, -1.5], "facing": -20, "look": [0.0, 1.8, 1.0]},
        },
        acts={
            "keeper": [{"kind": "reach", "f": 2, "len": 26, "target": [1.6, 1.1, 1.7]}, {"kind": "bell", "f": max(4, r05 - 8), "len": 24}],
            "guard1": [{"kind": "wave", "f": 10, "len": 18}],
        },
        raw={
            "bells": [{"at": [0, 0, 1], "attach": "floor", "rings": [max(5, r05 - 4)], "wave": "both", "radius": 5.5}],
            "blockProps": [gate_prop(3.2), wheel_prop([2.0, 0.85, 1.45], turn_keys=[{"f": 0, "at": [2.0, 0.85, 1.45], "rot": [0, 0, 0]}, {"f": max(5, r05 - 4), "at": [2.0, 0.85, 1.45], "rot": [0, 0, 28]}]), rope_prop(1.6, 1.7, 0.4, 2.4, sway=True)],
        },
        compose={"see": [{"id": "keeper"}, {"at": [-4.0, 2.0, -3.8]}]},
    )
    reset(sb, "05")

    # ---------------------------------------------------------------- 06 RULE 3b: bell stops -> morning 0.6 m test dip
    d06a = ck.w("06", "stopped", 0.42)
    add(
        "06", set_name="gate-watch", subject={"at": [-4.0, 2.2, -3.6], "facing": 0, "h": 3.4, "min_d": 5.4}, shot="low_angle",
        azimuth=-22, azimuth_to=-10, elevation=-4, elevation_to=2, fov=44, fov_to=38,
        figs={
            "guard1": {"at": [-2.4, 0.0, -1.4], "facing": -55, "look": [-4.0, 2.4, -3.8]},
            "guard2": {"at": [-5.7, 0.0, -0.6], "facing": 45, "look": [-4.0, 2.4, -3.8]},
            "keeper": {"at": [0.9, 0.0, 2.8], "facing": 35, "look": [-4.0, 2.4, -3.8]},
            "golem1": {"at": [-7.9, 0.0, 0.8], "facing": 15},
        },
        acts={
            "guard1": [{"kind": "wave", "f": d06a + 4, "len": 20}, {"kind": "point", "f": d06a + 10, "len": 18, "target": [-4.0, 2.6, -3.8]}],
            "guard2": [{"kind": "nod", "f": d06a + 6, "len": 12}],
        },
        raw={
            "blockProps": [
                gate_prop(3.2, keys=[
                    {"f": 0, "at": [-4.0, 3.2, -3.85]},
                    {"f": d06a + 4, "at": [-4.0, 3.2, -3.85]},
                    {"f": min(ck.n("06") - 3, d06a + 16), "at": [-4.0, 2.6, -3.85], "ease": "cubicOut"},
                ]),
            ],
        },
        compose={"see": [{"at": [-4.0, 2.8, -3.8]}, {"id": "guard1"}]},
    )
    reset(sb, "06")

    # ---------------------------------------------------------------- 07 PLANT: oil rag + rope-burned hands (absorbs 0.35s hold)
    fr07, me07, br07 = [3.2, 0.0, 3.4], [4.4, 0.0, 4.1], [3.4, 0.0, 5.6]
    add(
        "07", set_name="gate-watch", subject="friend", shot="prop_closeup",
        azimuth=16, azimuth_to=-10, elevation=8, elevation_to=4, fov=42, fov_to=35,
        figs={
            "friend": {"at": fr07, "facing": 8, "look": "cam"},
            "me": {"at": me07, "facing": face_to(me07, fr07), "look": [3.2, 1.0, 3.5]},
            "brother": {"at": br07, "facing": -10, "look": [3.2, 1.0, 3.5]},
        },
        acts={
            "friend": [
                expr("happy", 0),
                {"kind": "reach", "f": 3, "len": 22, "target": [2.2, 1.2, 1.6]},
                {"kind": "palms", "f": "@burned-6", "len": 36},
                expr("worried", "@burned-6"), {"kind": "shrug", "f": "end-22", "len": 18}, expr("happy", "end-16"),
            ],
            "me": [expr("worried", "@burned-4"), {"kind": "wipeBrow", "f": "@burned", "len": 18}],
        },
        raw={
            "blockProps": [
                wheel_prop([2.0, 0.85, 1.45]),
                rope_prop(1.6, 1.7, 0.4, 2.4),
                bprop([2.75, 1.1, 2.3], [box([0.18, 0.16, 0.08], tex="block/white_wool", color="#e2dccb")], keys=[
                    {"f": 0, "at": [2.9, 1.15, 3.1]},
                    {"f": 8, "at": [2.25, 1.2, 1.75]},
                    {"f": 22, "at": [3.45, 0.95, 3.45]},
                ], f1=24),
                rag_belt([3.47, 0.90, 3.44], f0=24),
                bprop([3.05, 1.12, 3.62], [box([0.13, 0.06, 0.13], color="#e79a8c")], f0=ck.w("07", "burned", 0.65) - 4),
                bprop([3.36, 1.12, 3.60], [box([0.13, 0.06, 0.13], color="#e79a8c")], f0=ck.w("07", "burned", 0.65) - 4),
            ],
            "tags": ["exit:me@0-end", "exit:brother"],
        },
        compose={"see": [{"id": "friend"}]},
    )
    reset(sb, "07")

    # ---------------------------------------------------------------- 08 CALM OUTSIDE: raid week not started (CUT 1)
    add(
        "08", set_name="river-market", cut=True, subject="two:me,friend", shot="lead_front",
        azimuth=-12, azimuth_to=12, elevation=5, elevation_to=3, fov=44, fov_to=38,
        figs={
            "me": {"walk": {"via": [[38.2, 0.0, 4.6], [39.8, 0.0, 4.4]], "start": 0, "speed": 0.065}, "look": "brother"},
            "friend": {"walk": {"via": [[38.0, 0.0, 6.1], [39.6, 0.0, 6.0]], "start": 0, "speed": 0.065}, "look": "cam"},
            "brother": {"walk": {"via": [[37.5, 0.0, 5.4], [39.1, 0.0, 5.3]], "start": 0, "speed": 0.065}, "look": "cam"},
            "baker": {"at": [43.8, 0.0, 2.2], "facing": 0},
            "fam2": {"at": [38.6, 0.0, 2.6], "facing": 180},
        },
        props=[*TOTEM_PROPS, {"id": "bapple", "item": "apple", "heldBy": "brother"}],
        acts={
            "me": [expr("happy", 0), {"kind": "nod", "f": "@brother", "len": 14}],
            "friend": [expr("happy", 0), {"kind": "wave", "f": 10, "len": 18}],
            "brother": [expr("excited", 2), {"kind": "lookHands", "f": 12, "len": 20}],
        },
        raw={
            "blockProps": [
                bprop([38.4, 0.75, 4.55], [box([0.34, 0.20, 0.24], tex="block/oak_planks", color="#c79a63")], keys=[
                    {"f": 0, "at": [38.4, 0.72, 4.55]}, {"f": "end", "at": [40.0, 0.72, 4.45]},
                ]),
                cord([37.55, 1.02, 5.68], RED, keys=[{"f": 0, "at": [37.55, 1.02, 5.68]}, {"f": "end", "at": [39.15, 1.02, 5.48]}]),
                cord([38.85, 1.02, 6.28], GREEN, keys=[{"f": 0, "at": [38.85, 1.02, 6.28]}, {"f": "end", "at": [40.45, 1.02, 6.08]}]),
                rag_belt([39.1, 0.9, 6.0]),
                # Counter apples on stall 1
                bprop([38.2, 1.0, 1.5], [box([0.22, 0.22, 0.22], color="#d63a2e"), box([0.22, 0.22, 0.22], color="#e0b437", off=[0.26, 0, 0]), box([0.22, 0.22, 0.22], color="#7fb843", off=[0.52, 0, 0])]),
            ],
            "tags": ["exit:baker", "exit:fam2"],
        },
        compose={"see": [{"id": "me"}, {"id": "friend"}, {"id": "brother"}]},
    )

    # ---------------------------------------------------------------- 09 ATTACK: ravager bursts trees + pillagers & evoker
    f09b = ck.w("09", "with", 0.56)
    add(
        "09", set_name="river-market", subject={"at": [43.0, 1.6, -5.0], "facing": 0, "h": 2.8, "min_d": 7.4}, shot="wide",
        azimuth=8, azimuth_to=-10, elevation=8, elevation_to=6, fov=52, fov_to=46,
        figs={
            "ravager": {"walk": {"via": [[43.5, 0.0, -5.4], [43.4, 0.0, -3.2]], "start": 2, "speed": 0.14}},
            "pil1": {"at": [41.3, 0.0, -2.6], "facing": 180, "look": "cam"},
            "pil2": {"at": [45.1, 0.0, -2.8], "facing": 180, "look": "cam"},
            "evoker": {"at": [41.8, 0.0, -3.5], "facing": 180, "look": "cam"},
            "pil3": {"at": [44.0, 0.0, -3.8], "facing": 175},
        },
        acts={
            "ravager": [{"kind": "roar", "f": 6, "len": 26}],
            "pil1": [{"kind": "aim", "f": f09b + 4, "len": 30}],
            "pil2": [{"kind": "aim", "f": f09b + 8, "len": 26}],
            "pil3": [{"kind": "charge", "f": f09b + 2, "len": 26}],
            "evoker": [{"kind": "cast", "f": "@evoker-6", "len": 30}],
        },
        raw={
            "shocks": [{"f": 4, "at": [43.0, 0.0, -5.5], "cells": leaves[:40], "rings": "both", "radius": 6, "color": "#d8c49a", "shake": [0.24, 12]}],
            "bursts": [
                {"f": 6, "at": [43.0, 1.2, -5.2], "colors": ["#5d7f35", "#7c5a34", "#cbb68d"], "n": 22, "speed": 3.4},
                {"f": f09b + 6, "at": [41.8, 1.6, -3.5], "colors": ["#c9a0ff", "#7d5ba6", "#e6d6ff"], "n": 12, "speed": 1.6},
            ],
            "tags": ["exit:pil3"],
        },
        compose={"see": [{"id": "ravager", "f": [4, f09b - 1]}, {"id": "evoker", "f": [f09b + 2, "end"]}]},
        cam_overrides={
            "shots": [
                {"shot": "wide", "move": "cut", "subject": {"at": [43.0, 1.6, -5.0], "facing": 0, "h": 2.8, "min_d": 7.4}, "start": 0, "end": f09b, "azimuth": 8, "azimuthTo": -10, "elevation": 8, "elevationTo": 6, "fov": 52, "fovTo": 46, "headroom": 0.28},
                {"shot": "low_angle", "move": "push", "blend": 0.3, "subject": "two:pil1,evoker", "start": f09b, "azimuth": 120, "azimuthTo": 132, "elevation": -6, "elevationTo": -3, "fov": 44, "fovTo": 38, "headroom": 0.24},
            ]
        },
    )

    # ---------------------------------------------------------------- 10 CART FLIP onto baker (no horn yet)
    f_hit10 = ck.w("10", "flipped", 0.36)
    cart_boxes = [
        box([1.30, 0.22, 0.80], tex="block/oak_planks", color="#e6cfa8", off=[0, 0.35, 0]),
        box([1.30, 0.30, 0.10], tex="block/oak_planks", color="#d9b982", off=[0, 0.55, -0.35]),
        box([0.34, 0.34, 0.12], tex="block/dark_oak_planks", color="#ffffff", off=[-0.48, 0.05, 0.42]),
        box([0.34, 0.34, 0.12], tex="block/dark_oak_planks", color="#ffffff", off=[0.48, 0.05, 0.42]),
        box([0.24, 0.24, 0.24], color="#d63a2e", off=[-0.3, 0.57, 0.0]),
        box([0.24, 0.24, 0.24], color="#e0b437", off=[0.0, 0.57, 0.05]),
        box([0.24, 0.24, 0.24], color="#d63a2e", off=[0.3, 0.57, -0.05]),
    ]
    add(
        "10", set_name="river-market", subject={"at": [43.9, 0.8, 3.0], "facing": 0, "h": 1.6, "min_d": 4.8}, shot="ground_level",
        azimuth=-90, azimuth_to=-78, elevation=3, elevation_to=1, fov=48, fov_to=42,
        figs={
            "baker": {"at": [44.8, 0.0, 3.4], "facing": 35, "look": "cam"},
            "ravager": {"walk": {"via": [[43.6, 0.0, -3.1], [43.7, 0.0, 1.5]], "start": 0, "speed": 0.17}},
            "me": {"at": [41.8, 0.0, 4.4], "facing": face_to([41.8, 0, 4.4], [44.2, 0, 3.0]), "look": [44.2, 0.8, 3.0]},
            "friend": {"at": [41.0, 0.0, 4.7], "facing": -40, "look": [44.2, 0.8, 3.0]},
            "brother": {"at": [40.3, 0.0, 5.3], "facing": -55, "look": [44.2, 0.8, 3.0]},
        },
        acts={
            "ravager": [{"kind": "bite", "f": max(3, f_hit10 - 4), "len": 16}],
            "baker": [expr("shock", max(2, f_hit10 - 6)), {"kind": "hurt", "f": f_hit10 + 4}, {"kind": "fallBack", "f": f_hit10 + 6, "len": 60}, {"kind": "reach", "f": f_hit10 + 14, "len": 30, "target": "cam"}],
            "me": [expr("shock", f_hit10 + 4), {"kind": "doubleTake", "f": f_hit10 + 6}],
            "friend": [expr("shock", f_hit10 + 4)],
            "brother": [expr("shock", f_hit10 + 5)],
        },
        raw={
            "blockProps": [bprop([43.6, 0.0, 3.0], cart_boxes, keys=[
                {"f": 0, "at": [43.6, 0.0, 3.0], "rot": [0, 0, 0]},
                {"f": f_hit10, "at": [43.6, 0.0, 3.0], "rot": [0, 0, 0]},
                {"f": f_hit10 + 8, "at": [44.1, 0.08, 3.15], "rot": [0, 0, 68], "ease": "expoOut"},
            ])],
            "items": [
                {"item": "apple", "f": f_hit10 + 5, "from": [43.8, 1.0, 3.1], "land": [42.7, 0.0, 3.9], "size": 1.2},
                {"item": "apple", "f": f_hit10 + 7, "from": [43.9, 1.0, 3.1], "land": [43.6, 0.0, 4.5], "size": 1.2},
                {"item": "apple", "f": f_hit10 + 9, "from": [44.0, 0.9, 3.1], "land": [45.5, 0.0, 4.2], "size": 1.2},
            ],
            "shocks": [{"f": f_hit10 + 5, "at": [44.0, 0.0, 3.1], "rings": "ground", "radius": 3.0, "color": "#d6c09a", "shake": [0.24, 10]}],
            "tags": ["exit:me@0-end", "exit:friend@0-end", "exit:brother@0-end"],
        },
        compose={"see": [{"id": "baker"}, {"at": [43.9, 0.6, 3.1]}]},
    )
    reset(sb, "10")

    # ---------------------------------------------------------------- 11 FAIR PLANT: me lifts cart; green totem into orange coat
    me11, fr11, br11, bk11 = [42.4, 0.0, 3.9], [41.0, 0.0, 4.7], [40.3, 0.0, 5.3], [44.8, 0.0, 3.4]
    f_tuck = ck.w("11", "hid", 0.58)
    add(
        "11", set_name="river-market", subject="friend", shot="over_shoulder",
        azimuth=120, azimuth_to=132, elevation=6, elevation_to=4, fov=44, fov_to=38,
        figs={
            "me": {"at": me11, "facing": face_to(me11, [43.8, 0.6, 3.2]), "look": [43.8, 0.6, 3.2]},
            "friend": {"at": fr11, "facing": face_to(fr11, br11), "look": eye_of("brother", br11)},
            "brother": {"at": br11, "facing": face_to(br11, fr11), "look": eye_of("friend", fr11)},
            "baker": {"at": bk11, "facing": 20, "look": [43.8, 0.6, 3.2]},
            "ravager": {"at": [43.8, 0.0, 1.2], "facing": 180},
        },
        props=[*TOTEM_PROPS],
        acts={
            "me": [{"kind": "lift", "f": 2, "len": ck.n("11") - 10}, expr("angry", 4)],
            "friend": [
                expr("worried", 0), {"kind": "reach", "f": max(4, f_tuck - 6), "len": 22, "target": [40.4, 0.95, 5.1]},
                {"kind": "tuck", "f": f_tuck + 4, "len": 18}, {"kind": "nod", "f": f_tuck + 12, "len": 10},
            ],
            "brother": [expr("worried", 2), {"kind": "lookHands", "f": f_tuck + 8, "len": 18}],
            "baker": [{"kind": "sitUp", "f": 14, "len": 24}, {"kind": "scramble", "f": 24, "len": 20}, expr("worried", 10)],
            "ravager": [{"kind": "roar", "f": 18, "len": 20}],
        },
        raw={
            "held": {"friend": [{"f": 0, "item": "gtotem"}, {"f": f_tuck + 8, "item": None}]},
            "blockProps": [
                bprop([44.1, 0.08, 3.15], cart_boxes, keys=[
                    {"f": 0, "at": [44.1, 0.08, 3.15], "rot": [0, 0, 68]},
                    {"f": 24, "at": [43.9, 0.45, 3.1], "rot": [0, 0, 26]},
                ]),
                # Orange coat front + green cord flash slipping inside at f_tuck
                bprop([40.32, 0.72, 5.08], [box([0.42, 0.48, 0.12], tex="block/white_wool", color="#e07a28")]),
                cord([40.55, 0.95, 5.02], GREEN, f0=max(3, f_tuck - 8), f1=f_tuck + 8, scale=0.85),
                rag_belt([40.78, 0.90, 4.72]),
                cord([42.3, 1.02, 4.18], RED),
            ],
            "glints": [{"actor": "friend", "f": max(3, f_tuck - 4)}],
            "tags": ["occluded:me@0-end", "exit:baker", "exit:ravager"],
        },
        compose={"see": [{"id": "friend"}, {"id": "brother"}]},
    )
    reset(sb, "11")

    # ---------------------------------------------------------------- 12 SNATCH: red string ripped -> she bolts toward tower
    me12, fr12 = [41.6, 0.0, 4.4], [40.9, 0.0, 4.7]
    f_rip = ck.w("12", "ripped", 0.30)
    f_run12 = ck.w("12", "ran", 0.62)
    add(
        "12", set_name="river-market", subject="me", shot="face_closeup",
        azimuth=10, azimuth_to=-8, fov=42, fov_to=36,
        figs={
            "me": {"at": me12, "facing": 8, "look": "cam"},
            "friend": {"facing": face_to(fr12, me12), "walk": {"via": [[40.9, 0.0, 4.7], [40.9, 0.0, 4.7], [37.0, 0.0, 4.5]], "start": f_run12, "speed": 0.16}},
            "brother": {"at": [40.3, 0.0, 5.3], "facing": -60, "look": "friend"},
            "baker": {"at": [44.6, 0.0, 3.6], "facing": 60},
        },
        props=TOTEM_PROPS,
        acts={
            "friend": [
                {"kind": "reach", "f": max(2, f_rip - 4), "len": 12, "target": [41.5, 1.1, 4.5]},
                {"kind": "snap", "f": f_rip + 2, "len": 10}, expr("worried", 0),
            ],
            "me": [expr("shock", f_rip + 3), {"kind": "doubleTake", "f": f_rip + 4}, expr("angry", f_rip + 16), {"kind": "reach", "f": f_run12 + 4, "len": 20, "target": [39.0, 1.2, 4.6]}],
            "brother": [expr("shock", f_rip + 5)],
        },
        raw={
            "held": {
                "me": [{"f": 0, "item": "rtotem"}, {"f": f_rip + 4, "item": None}],
                "friend": [{"f": 0, "item": None}, {"f": f_rip + 4, "item": "rtotem"}],
            },
            "blockProps": [
                cord([41.45, 1.05, 4.68], RED, f1=f_rip + 4),
                cord([41.0, 1.15, 4.85], RED, f0=f_rip + 4, keys=[
                    {"f": f_rip + 4, "at": [41.15, 1.10, 4.85], "rot": [0, 0, 30]},
                    {"f": f_run12, "at": [40.9, 1.18, 4.9], "rot": [0, 0, -25]},
                    {"f": "end", "at": [37.0, 1.18, 4.7], "rot": [0, 0, -35]},
                ]),
                rag_belt([41.15, 0.9, 4.72], f1=f_run12),
            ],
            "tags": ["exit:friend@0-end", "exit:brother", "exit:baker"],
        },
        compose={"see": [{"id": "me", "f": [0, f_run12 - 1]}, {"id": "friend", "f": [f_run12 + 2, "end"]}]},
        cam_overrides={
            "shots": [
                {"shot": "face_closeup", "move": "cut", "subject": "face:me", "start": 0, "end": f_run12, "azimuth": 10, "azimuthTo": -8, "fov": 42, "fovTo": 36, "headroom": 0.19},
                {"shot": "follow_rear", "move": "push", "blend": 0.3, "subject": "friend", "start": f_run12, "azimuth": -38, "azimuthTo": -24, "elevation": 6, "elevationTo": 5, "fov": 48, "fovTo": 44, "headroom": 0.24},
            ]
        },
    )

    # ---------------------------------------------------------------- 13 DOOR SLAM + HORN + keeper distant ring #1 (hay planted)
    f_slam = ck.w("13", "slammed", 0.30)
    f_horn = ck.w("13", "horn", 0.68)
    add(
        "13", set_name="gate-watch", subject={"at": [9.25, 0.1, 2.15], "facing": 0, "h": 1.5, "min_d": 4.0, "span": 2.54}, shot="low_angle",
        azimuth=-40, azimuth_to=-32, elevation=25, elevation_to=28, fov=48, fov_to=42,
        figs={
            "friend": {"walk": {"via": [[9.6, 0.0, 4.6], [9.6, 0.0, 3.4]], "start": 0, "speed": 0.13}},
            "guard2": {"at": [3.5, 6.0, -4.4], "facing": 0, "look": "cam"},
            "keeper": {"at": [0.9, 0.0, 2.8], "facing": 30, "look": [1.6, 1.2, 1.7]},
            "me": {"at": [8.2, 0.0, 5.2], "facing": face_to([8.2, 0, 5.2], [9.5, 1.0, 2.5]), "look": [9.5, 1.2, 2.5]},
        },
        props=[{"id": "rtotem", "item": "totem_of_undying", "heldBy": "friend"}],
        acts={
            "friend": [expr("worried", 0)],
            "guard2": [{"kind": "reach", "f": max(3, f_horn - 6), "len": 24, "target": [3.5, 7.6, -3.9]}],
            "keeper": [{"kind": "bell", "f": max(4, f_horn + 4), "len": 24}],
            "me": [expr("angry", 4), {"kind": "reach", "f": f_slam + 4, "len": 16, "target": [9.4, 1.2, 3.0]}],
        },
        raw={
            "doors": [{"at": [9, 0, 2], "hinge": "-x", "opens": "+z", "open": [[0, 1.0], [max(2, f_slam - 3), 1.0], [f_slam + 3, 0.0]]}],
            "bells": [{"at": [0, 0, 1], "attach": "floor", "rings": [min(ck.n("13") - 4, f_horn + 10)], "wave": "air", "radius": 3.0}],
            "blockProps": [
                bprop([3.5, 7.45, -3.95], [box([0.14, 0.14, 0.55], tex="block/iron_block", color="#e8c168"), box([0.26, 0.26, 0.16], tex="block/iron_block", color="#e8c168", off=[0, -0.06, 0.25])], f0=max(2, f_horn - 6)),
                cord([9.5, 1.15, 4.6], RED, f1=max(3, f_slam - 2)),
                gate_prop(3.2),
            ],
            "light": {"sunI": 0.85, "hemi": 0.55},
            "tags": ["exit:friend@0-end", "exit:me@0-end", "exit:keeper", "exit:guard2@0-end"],
        },
        compose={"see": [{"at": [9.5, 1.2, 2.8]}, {"at": [9.0, 1.0, 1.5], "f": [0, max(3, f_slam - 1)]}]},
    )

    # ---------------------------------------------------------------- 14 MISREAD: "hiding in there with my totem" + distant ring #2
    me14 = [8.4, 0.0, 4.2]
    add(
        "14", set_name="gate-watch", subject="me", shot="reaction_closeup",
        blend=0.3, azimuth=12, azimuth_to=-8, fov=40, fov_to=35,
        figs={
            "me": {"at": me14, "facing": 6, "look": "cam"},
            "keeper": {"at": [0.9, 0.0, 2.8], "facing": 30},
        },
        acts={
            "me": [
                expr("angry", 0), {"kind": "doubleTake", "f": 6},
                {"kind": "knock", "f": "@totem-8", "len": 14, "target": [9.0, 1.25, 3.05]},
                expr("sad", "end-14"),
            ],
            "keeper": [{"kind": "bell", "f": 6, "len": 20}],
        },
        raw={
            "doors": [{"at": [9, 0, 2], "hinge": "-x", "opens": "+z", "open": [[0, 0.0]]}],
            "bells": [{"at": [0, 0, 1], "attach": "floor", "rings": [10], "wave": "air", "radius": 2.5}],
            "tags": ["exit:keeper"],
        },
        compose={"see": [{"id": "me"}]},
    )

    # ---------------------------------------------------------------- 15 ARROWS IN STALLS -> brother under stone arch by baker
    f15b = ck.w("15", "hid", 0.42)
    me15, br15, bk15, vk15 = [53.6, 0.0, 6.2], [54.3, 0.0, 5.4], [55.4, 0.0, 5.0], [54.9, 0.0, 5.6]
    add(
        "15", set_name="river-market", subject={"at": [48.6, 1.2, 3.1], "facing": 0, "h": 1.8, "min_d": 4.8}, shot="medium",
        azimuth=-14, azimuth_to=8, fov=46, fov_to=40,
        figs={
            "me": {"at": me15, "facing": face_to(me15, br15), "look": eye_of("brother", br15)},
            "brother": {"at": br15, "facing": face_to(br15, me15), "look": eye_of("me", me15)},
            "baker": {"at": bk15, "facing": 10, "look": eye_of("brother", br15)},
            "vkid": {"at": vk15, "facing": 0, "look": eye_of("me", me15)},
        },
        acts={
            "me": [{"kind": "reach", "f": f15b + 3, "len": 24, "target": "brother"}, {"kind": "careTap", "f": f15b + 18, "len": 16}, expr("worried", f15b + 2)],
            "brother": [{"kind": "crouch", "f": f15b + 4, "len": 60}, expr("worried", f15b + 2)],
            "baker": [{"kind": "sit", "f": 0, "len": ck.n("15") + 10}, {"kind": "reach", "f": f15b + 10, "len": 26, "target": "brother"}, expr("worried", f15b + 4)],
            "vkid": [expr("sad", f15b + 4)],
        },
        raw={
            "arrows": [
                {"f": 4, "from": [45.0, 2.2, -3.0], "to": [47.5, 1.3, 3.02], "n": 7},
                {"f": 10, "from": [46.0, 2.3, -3.0], "to": [50.5, 1.2, 3.02], "n": 7},
                {"f": 16, "from": [45.5, 2.4, -3.0], "to": [48.6, 1.05, 3.02], "n": 6},
            ],
            "blockProps": [
                bprop([54.3, 0.55, 5.25], [box([0.40, 0.40, 0.14], tex="block/white_wool", color="#e07a28")], f0=f15b),
            ],
        },
        compose={"see": [{"at": [48.5, 1.2, 3.0], "f": [0, f15b - 1]}, {"id": "brother", "f": [f15b + 2, "end"]}, {"id": "me", "f": [f15b + 2, "end"]}]},
        cam_overrides={
            "shots": [
                {"shot": "medium", "move": "cut", "subject": {"at": [48.6, 1.2, 3.1], "facing": 0, "h": 1.8, "min_d": 4.8}, "start": 0, "end": f15b, "azimuth": -14, "azimuthTo": 8, "elevation": 4, "elevationTo": 3, "fov": 46, "fovTo": 40, "headroom": 0.24},
                {"shot": "ground_level", "move": "push", "blend": 0.3, "subject": "two:me,brother", "start": f15b, "azimuth": 10, "azimuthTo": -6, "elevation": 2, "elevationTo": 1, "fov": 46, "fovTo": 40, "headroom": 0.24},
            ]
        },
    )

    # ---------------------------------------------------------------- 16 KEEPER FALLS on steps; bell stops (non-graphic rail hit)
    f_hit16 = ck.w("16", "fell", 0.48)
    add(
        "16", set_name="gate-watch", subject="keeper", shot="spot_distant",
        azimuth=30, azimuth_to=42, elevation=12, elevation_to=6, fov=50, fov_to=36,
        figs={
            "keeper": {"keys": [
                {"f": 0, "at": [5.4, 0.0, 3.6], "facing": 25, "look": [5.5, 2.4, 2.8]},
                {"f": f_hit16, "at": [5.4, 0.0, 3.6], "facing": 25},
                {"f": f_hit16 + 8, "at": [5.9, 0.0, 4.3], "facing": 15},
            ]},
        },
        acts={
            "keeper": [
                {"kind": "bell", "f": 0, "len": max(6, f_hit16 - 2)},
                {"kind": "hurt", "f": f_hit16 + 3}, expr("shock", f_hit16 + 2),
                {"kind": "fallBack", "f": f_hit16 + 6, "len": 60},
            ],
        },
        raw={
            "arrows": [{"f": max(2, f_hit16 - 5), "from": [14.0, 4.5, -4.0], "to": [5.5, 2.55, 3.02], "n": 7}],
            "blockProps": [
                rope_prop(5.2, 2.9, 0.3, 2.4, sway=True),
                gate_prop(2.6),
            ],
            "bursts": [{"f": f_hit16 + 2, "at": [5.5, 2.6, 3.05], "colors": ["#fff1b8", "#d8dde3"], "n": 8, "speed": 2.0}],
        },
        compose={"see": [{"id": "keeper"}]},
    )

    # ---------------------------------------------------------------- 17 GATE DROPS with families still outside
    n17 = ck.n("17")
    add(
        "17", set_name="gate-watch", subject={"at": [-4.0, 1.6, -4.6], "facing": 0, "h": 3.0, "min_d": 6.6}, shot="low_angle",
        azimuth=180, azimuth_to=192, elevation=-2, elevation_to=4, fov=48, fov_to=44,
        figs={
            "fam1": {"walk": {"via": [[-5.1, 0.0, -10.0], [-5.0, 0.0, -6.6]], "start": 2, "speed": 0.12}},
            "fam2": {"walk": {"via": [[-3.1, 0.0, -10.4], [-3.4, 0.0, -7.0]], "start": 4, "speed": 0.12}},
            "vkid": {"walk": {"via": [[-4.0, 0.0, -9.6], [-4.1, 0.0, -6.8]], "start": 6, "speed": 0.10}},
            "guard1": {"at": [-2.4, 0.0, -2.4], "facing": 160, "look": [-4.5, 1.2, -6.5]},
            "golem1": {"at": [-7.9, 0.0, 0.8], "facing": 140},
        },
        acts={
            "fam1": [{"kind": "panicJump", "f": 12, "len": 20}],
            "guard1": [{"kind": "reach", "f": 10, "len": 28, "target": [-4.5, 1.2, -5.5]}, expr("shock", 8)],
        },
        raw={
            "blockProps": [gate_prop(2.6, keys=[
                {"f": 0, "at": [-4.0, 2.6, -3.85]},
                {"f": max(10, n17 - 8), "at": [-4.0, 1.15, -3.85], "ease": "linear"},
            ])],
        },
        compose={"see": [{"at": [-4.0, 2.2, -3.8]}, {"id": "fam1"}]},
    )
    reset(sb, "17")

    # ---------------------------------------------------------------- 18 WINDOW TURN: she is climbing toward the bell (not hiding)
    add(
        "18", set_name="gate-watch", subject={"at": [9.5, 6.5, 1.5], "facing": 0, "h": 1.8, "min_d": 6.8}, shot="over_shoulder",
        azimuth=12, azimuth_to=4, elevation=-16, elevation_to=-20, fov=46, fov_to=38,
        figs={
            "me": {"at": [8.2, 0.0, 5.6], "facing": face_to([8.2, 0, 5.6], [9.5, 6.5, 1.5]), "look": [9.5, 6.8, 1.5]},
            "friend": {"walk": {"via": [[8.6, 6.0, 1.2], [10.2, 6.0, 1.2]], "start": 4, "speed": 0.055}},
        },
        acts={
            "friend": [{"kind": "climb", "f": 2, "len": ck.n("18") - 8}, {"kind": "reach", "f": "@bell-8", "len": 22, "target": [9.5, 7.2, 0.6]}, expr("worried", 0)],
            "me": [expr("shock", "@friend"), {"kind": "headShake", "f": "@climbing", "len": 14}],
        },
        raw={
            "bells": [{"at": [9, 7, 0], "attach": "ceiling"}],
            "blockProps": [rag_belt([10.0, 6.9, 1.25]), rope_prop(9.7, 1.0, 6.0, 7.8, sway=True), gate_prop(1.15)],
            "rims": [{"actor": "friend", "color": "#ffd9a0", "i": 3.2}],
            "tags": ["occluded:me@0-end", "airborne:friend@0-end"],
        },
        compose={"see": [{"id": "friend"}, {"at": [9.5, 6.8, 1.6]}]},
    )
    reset(sb, "18")

    # ---------------------------------------------------------------- 19 CHOICE: stay down -> run after her
    me19a, me19b = [54.0, 0.0, 6.3], [53.4, 0.0, 6.0]
    br19, bk19 = [54.3, 0.0, 5.4], [55.4, 0.0, 5.0]
    add(
        "19", set_name="river-market", subject="two:me,brother", shot="two_shot",
        azimuth=25, azimuth_to=37, elevation=4, elevation_to=5, fov=44, fov_to=46,
        figs={
            "me": {"walk": {"via": [me19a, me19a, me19b], "start": ck.w("19", "ran", 0.62), "speed": 0.15}, "facing": face_to(me19a, br19), "look": eye_of("brother", br19)},
            "brother": {"at": br19, "facing": face_to(br19, me19a), "look": eye_of("me", me19a)},
            "baker": {"at": bk19, "facing": 15, "look": eye_of("brother", br19)},
            "vkid": {"at": [54.9, 0.0, 5.6], "facing": 0},
        },
        acts={
            "me": [{"kind": "point", "f": 3, "len": 18, "target": "brother"}, {"kind": "careTap", "f": "@down", "len": 14}, expr("worried", 0)],
            "brother": [{"kind": "crouch", "f": 0, "len": ck.n("19")}, {"kind": "nod", "f": "@down+4", "len": 12}],
            "baker": [{"kind": "sit", "f": 0, "len": ck.n("19")}, {"kind": "nod", "f": 8, "len": 12}],
        },
        raw={"blockProps": [bprop([54.3, 0.55, 5.25], [box([0.40, 0.40, 0.14], tex="block/white_wool", color="#e07a28")])], "tags": ["exit:baker", "exit:vkid"]},
        compose={"see": [{"id": "me"}, {"id": "brother"}]},
    )
    reset(sb, "19")

    # ---------------------------------------------------------------- 20 INSIDE: she is hauling the stuck rope with burned hands (CUT 2)
    fr20 = [6.7, 3.0, 0.1]
    add(
        "20", set_name="tower-inside", cut=True, subject={"at": [5.7, 2.3, 1.2], "facing": 0, "h": 3.4, "min_d": 6.8}, shot="wide",
        azimuth=15, azimuth_to=27, elevation=6, elevation_to=10, fov=52, fov_to=52,
        figs={
            "friend": {"at": fr20, "facing": 0, "look": [6.6, 4.3, -0.9]},
            "me": {"walk": {"via": [[4.8, 0.0, 4.8], [4.8, 0.0, 3.3]], "start": 0, "speed": 0.10}, "look": eye_of("friend", fr20)},
        },
        props=[{"id": "rtotem", "item": "totem_of_undying", "heldBy": "friend"}],
        acts={
            "friend": [{"kind": "hang", "f": 0, "len": ck.n("20")}, {"kind": "lift", "f": 6, "len": 30}, expr("angry", 4), expr("worried", "@burned")],
            "me": [expr("shock", "@hiding+4"), {"kind": "doubleTake", "f": "@pulling"}],
        },
        raw={
            "atmo": {"under": 0, "density": 0.008},
            "rims": [{"actor": "friend", "color": "#ffd9a0", "i": 3.0}, {"actor": "me", "color": "#9fc0ff", "i": 2.2}],
            "doors": [{"at": [3, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 1.0]]}],
            "blockProps": [
                wheel_prop([6.6, 3.95, -0.9]),
                rope_prop(6.6, 0.42, 1.2, 4.2),
                rope_prop(5.3, 0.42, 1.2, 4.2),
                rag_belt([6.95, 3.9, 0.15]),
                bprop([6.55, 4.15, 0.40], [box([0.13, 0.07, 0.12], color="#e79a8c")]),
                bprop([6.78, 4.05, 0.40], [box([0.13, 0.07, 0.12], color="#e79a8c")]),
                cord([6.55, 3.85, 0.42], RED, scale=0.85),
            ],
        },
        compose={"see": [{"id": "friend"}, {"at": [6.0, 1.1, 1.5]}]},
    )

    # ---------------------------------------------------------------- 21 VEXES THROUGH WALL + ravager rams tower base
    f21b = ck.w("21", "below", 0.55)
    add(
        "21", set_name="tower-inside", subject="two:friend,vex1", shot="dutch",
        azimuth=-24, azimuth_to=-14, roll=-10, roll_to=-6, fov=46, fov_to=40,
        figs={
            "friend": {"at": [6.7, 3.0, 0.1], "facing": 0, "look": [8.6, 4.3, 0.3]},
            "me": {"at": [4.4, 0.0, 3.1], "facing": -25, "look": [8.6, 4.3, 0.3]},
            "vex1": {"at": [8.8, 3.0, 0.3], "facing": 90},
            "vex2": {"at": [9.4, 3.0, -0.5], "facing": 90},
        },
        acts={
            "friend": [{"kind": "hang", "f": 0, "len": f21b + 6}, expr("shock", "@wall")],
            "me": [expr("shock", "@wall"), {"kind": "scramble", "f": f21b + 4, "len": 24}],
            "vex1": [{"kind": "charge", "f": 8, "len": 30}, {"kind": "swordUp", "f": 14, "len": 24}],
            "vex2": [{"kind": "charge", "f": 12, "len": 30}, {"kind": "swordUp", "f": 18, "len": 22}],
        },
        raw={
            "atmo": {"under": 0, "density": 0.008},
            "flows": {
                "vex1": [{"f": 0, "at": [13.2, 3.3, 0.3], "mode": "float"}, {"f": 10, "at": [9.5, 3.3, 0.5], "mode": "float", "facing": 90}, {"f": f21b + 8, "at": [8.6, 3.3, 0.35], "mode": "float", "facing": 90}],
                "vex2": [{"f": 0, "at": [13.4, 4.0, -0.6], "mode": "float"}, {"f": 14, "at": [11.0, 4.0, -0.6], "mode": "float", "facing": 90}, {"f": f21b + 10, "at": [9.2, 3.8, -0.4], "mode": "float", "facing": 90}],
            },
            "faceRings": [
                {"f": 9, "at": [11.0, 4.2, 0.3], "face": "west", "color": "#cfe8ff", "len": 14, "r": 0.9},
                {"f": 13, "at": [11.0, 4.9, -0.6], "face": "west", "color": "#cfe8ff", "len": 14, "r": 0.9},
            ],
            "shocks": [{"f": f21b + 8, "at": [9.0, 0.0, 0.6], "rings": "ground", "radius": 4.0, "color": "#cbb68d", "shake": [0.32, 14]}],
            "bursts": [{"f": f21b + 8, "at": [9.0, 1.2, 0.4], "colors": ["#b8a58a", "#8c7355", "#d9c8a8"], "n": 18, "speed": 2.4}],
            "blockProps": [wheel_prop([6.6, 3.95, -0.9]), rope_prop(6.6, 0.42, 1.2, 4.2, sway=True), rope_prop(5.3, 0.42, 1.2, 4.2), rag_belt([6.95, 3.9, 0.15])],
            "rims": [{"actor": "friend", "color": "#ffd9a0", "i": 2.8}],
        },
        compose={"see": [{"id": "friend", "f": [0, f21b - 1]}, {"id": "vex1", "f": [12, f21b - 1]}, {"id": "me", "f": [f21b + 2, "end"]}]},
        cam_overrides={
            "shots": [
                {"shot": "dutch", "move": "cut", "subject": "two:friend,vex1", "start": 0, "end": f21b, "azimuth": -24, "azimuthTo": -14, "roll": -10, "rollTo": -6, "fov": 46, "fovTo": 40, "headroom": 0.24},
                {"shot": "low_angle", "move": "push", "blend": 0.4, "subject": {"at": [8.2, 1.4, 0.6], "facing": 0, "h": 2.4, "min_d": 4.8}, "start": f21b, "azimuth": 16, "azimuthTo": 6, "elevation": -6, "elevationTo": 2, "fov": 48, "fovTo": 42, "headroom": 0.24},
            ]
        },
    )

    # ---------------------------------------------------------------- 22 TOGETHER: wheel turns & big bell booms
    me22, fr22 = [5.3, 3.0, 0.15], [6.7, 3.0, 0.1]
    f_turn = ck.w("22", "turned", 0.56)
    f_boom = max(f_turn + 6, ck.w("22", "boomed", 0.80) - 3)
    add(
        "22", set_name="tower-inside", subject="two:me,friend", shot="two_shot",
        azimuth=14, azimuth_to=-12, elevation=6, elevation_to=10, fov=44, fov_to=38,
        figs={
            "me": {"at": [5.3, 3.0, 0.35], "keys": [
                {"f": 0, "at": [5.3, 3.25, 0.35], "facing": 0, "look": [5.3, 4.1, 0.42]},
                {"f": 8, "at": me22, "facing": 0, "look": [5.3, 4.1, 0.42]},
            ]},
            "friend": {"at": fr22, "facing": 0, "look": [6.6, 4.2, 0.42]},
            "vex1": {"at": [8.8, 3.0, 0.3], "facing": 90},
            "vex2": {"at": [9.4, 3.0, -0.5], "facing": 90},
        },
        props=[{"id": "rtotem", "item": "totem_of_undying", "heldBy": "friend"}],
        acts={
            "me": [{"kind": "lift", "f": 6, "len": ck.n("22") - 10}, expr("angry", 8), expr("excited", f_boom)],
            "friend": [{"kind": "lift", "f": 2, "len": ck.n("22") - 8}, expr("worried", 0), expr("happy", f_boom)],
            "vex1": [{"kind": "charge", "f": f_turn, "len": 20}],
        },
        raw={
            "atmo": {"under": 0, "density": 0.008},
            "flows": {
                "vex1": [{"f": 0, "at": [8.8, 3.6, 0.4], "mode": "float", "facing": 90}, {"f": ck.n("22"), "at": [8.8, 3.6, 0.4], "mode": "float", "facing": 90}],
                "vex2": [{"f": 0, "at": [9.4, 4.1, -0.5], "mode": "float", "facing": 90}, {"f": ck.n("22"), "at": [9.4, 4.1, -0.5], "mode": "float", "facing": 90}],
            },
            "bells": [{"at": [6, 5, -1], "attach": "ceiling", "rings": [f_boom], "wave": "both", "radius": 7.0, "color": "#ffe9a3", "ground": 0.0, "swing": 2.4}],
            "blockProps": [
                wheel_prop([6.6, 3.95, -0.9], turn_keys=[
                    {"f": 0, "at": [6.6, 3.95, -0.9], "rot": [0, 0, 0]},
                    {"f": f_turn, "at": [6.6, 3.95, -0.9], "rot": [0, 0, 12]},
                    {"f": f_boom + 4, "at": [6.6, 3.95, -0.9], "rot": [0, 0, 105], "ease": "cubicOut"},
                ]),
                bprop([6.6, 1.2, 0.42], [box([0.09, 3.0, 0.09], tex="block/spruce_planks", color="#d8b978", uv=[1, 6])], keys=[
                    {"f": 0, "at": [6.6, 1.2, 0.42]}, {"f": f_turn + 4, "at": [6.6, 0.9, 0.42]},
                ]),
                bprop([5.3, 1.2, 0.42], [box([0.09, 3.0, 0.09], tex="block/spruce_planks", color="#d8b978", uv=[1, 6])], keys=[
                    {"f": 0, "at": [5.3, 1.2, 0.42]}, {"f": f_turn + 4, "at": [5.3, 0.9, 0.42]},
                ]),
                rag_belt([6.95, 3.9, 0.15]),
                cord([6.55, 3.8, 0.42], RED, scale=0.85),
            ],
            "rims": [{"actor": "friend", "color": "#ffe0a3", "i": 3.2}, {"actor": "me", "color": "#ffe0a3", "i": 2.8}],
            "light": {"hemi": 0.75, "sunI": 1.1, "keys": [[0, 0.0], [f_boom, 0.0], [min(ck.n("22") - 2, f_boom + 8), 1.0]]},
            "bursts": [{"f": f_boom + 2, "at": [6.6, 4.3, -0.7], "colors": ["#ffe9a3", "#fff6d6"], "n": 12, "speed": 1.5}],
            "tags": ["airborne:me@0-8", "exit:vex1", "exit:vex2"],
        },
        compose={"see": [{"id": "me"}, {"id": "friend"}]},
    )
    reset(sb, "22")

    # ---------------------------------------------------------------- 23 VEX SWORD knocks her off the landing
    f_swing = ck.w("23", "swung", 0.38)
    f_knock = max(f_swing + 6, ck.w("23", "knocked", 0.66) - 2)
    add(
        "23", set_name="tower-inside", subject="friend", shot="three_quarter",
        azimuth=-26, azimuth_to=-14, elevation=6, elevation_to=4, fov=44, fov_to=38,
        figs={
            "friend": {"keys": [
                {"f": 0, "at": [6.7, 3.0, 0.1], "facing": -35, "look": [7.6, 4.3, 0.4]},
                {"f": f_knock, "at": [6.7, 3.0, 0.1], "facing": -35},
                {"f": min(ck.n("23") - 3, f_knock + 10), "at": [6.5, 3.15, 0.72], "facing": 10, "tilt": [-28, 0, 12]},
            ]},
            "me": {"at": [5.3, 3.0, 0.15], "facing": face_to([5.3, 3.0, 0.15], [6.7, 3.0, 0.1]), "look": [6.6, 4.1, 0.3]},
            "vex1": {"at": [7.6, 3.0, 0.4], "facing": 90},
            "vex2": {"at": [9.0, 3.0, -0.4], "facing": 90},
        },
        props=[{"id": "rtotem", "item": "totem_of_undying", "heldBy": "friend"}],
        acts={
            "vex1": [{"kind": "charge", "f": 2, "len": f_knock + 6}, {"kind": "swing", "f": f_swing + 2, "len": 14}],
            "friend": [{"kind": "block", "f": f_swing + 2, "len": 10}, {"kind": "hurt", "f": f_knock}, expr("shock", f_knock), {"kind": "fall", "f": f_knock + 4, "len": 20}],
            "me": [expr("shock", f_knock), {"kind": "reach", "f": f_knock + 3, "len": 22, "target": [6.5, 4.0, 0.6]}],
        },
        raw={
            "atmo": {"under": 0, "density": 0.008},
            "flows": {
                "vex1": [{"f": 0, "at": [8.6, 3.3, 0.45], "mode": "float", "facing": 90}, {"f": f_knock + 4, "at": [7.5, 3.3, 0.4], "mode": "float", "facing": 90}],
                "vex2": [{"f": 0, "at": [9.0, 4.0, -0.4], "mode": "float", "facing": 90}, {"f": ck.n("23"), "at": [9.0, 4.0, -0.4], "mode": "float", "facing": 90}],
            },
            "blockProps": [wheel_prop([6.6, 3.95, -0.9]), rope_prop(6.6, 0.42, 0.9, 4.2), rope_prop(5.3, 0.42, 0.9, 4.2), rag_belt([6.95, 3.9, 0.15], f1=f_knock + 8), cord([6.55, 3.8, 0.42], RED, scale=0.85)],
            "rims": [{"actor": "friend", "color": "#ffd9a0", "i": 3.0}],
            "tags": ["airborne:friend@0-end", "exit:me@0-end", "exit:vex2"],
        },
        compose={"see": [{"id": "friend"}, {"id": "vex1", "f": [f_swing, "end"]}]},
    )

    # ---------------------------------------------------------------- 24 TOTEM SAVE: green & gold flash into hay (+1.2s hush tail)
    n24 = ck.n("24")
    f_land = min(22, max(12, ck.w("24", "hay", 0.45) - 2))
    f_flash = max(8, min(f_land - 2, ck.w("24", "flashed", 0.30)))
    add(
        "24", set_name="tower-inside", subject={"at": [6.1, 2.0, 1.3], "facing": 0, "h": 2.4, "min_d": 5.2}, shot="high_angle",
        azimuth=8, azimuth_to=-6, elevation=34, elevation_to=25, fov=50, fov_to=43,
        figs={
            "friend": {"at": [6.1, 1.0, 1.5], "facing": 0, "look": "cam"},
            "me": {"at": [5.4, 3.0, 0.2], "facing": 180, "look": [6.1, 1.4, 1.5]},
        },
        props=[{"id": "rtotem", "item": "totem_of_undying", "heldBy": "friend"}],
        acts={
            "friend": [
                {"kind": "totem", "f": f_flash, "len": 28, "side": "l"},
                {"kind": "glowing", "f": f_flash, "len": 24},
                expr("shock", f_flash), {"kind": "fallBack", "f": f_land, "len": n24},
            ],
            "me": [expr("shock", 0), {"kind": "reach", "f": 4, "len": 20, "target": [6.1, 2.0, 1.4]}, expr("worried", f_land + 6)],
        },
        raw={
            "atmo": {"under": 0, "density": 0.008},
            "flows": {
                "friend": [
                    {"f": 0, "at": [6.5, 3.15, 0.72], "mode": "fall", "facing": 0},
                    {"f": f_land, "at": [6.1, 1.0, 1.5], "mode": "fall", "facing": 0},
                ],
            },
            "held": {"friend": [{"f": 0, "item": "rtotem"}, {"f": f_flash + 16, "item": None}]},
            "bursts": [
                {"f": f_flash, "at": [6.35, 2.35, 1.1], "colors": GOLD_GREEN, "n": 26, "speed": 2.8, "size": 0.10},
                {"f": f_land, "at": [6.1, 1.35, 1.5], "colors": GOLD_GREEN, "n": 18, "speed": 1.8},
                {"f": f_land + 2, "at": [6.1, 1.05, 1.5], "colors": ["#e8cf7a", "#f4e3a1"], "n": 14, "speed": 1.6},
                {"f": min(n24 - 8, f_land + 26), "at": [6.2, 1.35, 1.65], "colors": ["#ffd84d", "#8be067"], "n": 6, "speed": 0.7, "size": 0.06},
            ],
            "blockProps": [
                cord([6.15, 1.18, 1.75], RED, f0=f_land, scale=0.9),
                rag_belt([6.4, 1.05, 1.45], f0=f_land),
            ],
            "rims": [{"actor": "friend", "color": "#d8ff9a", "i": 3.6}],
            "light": {"hemi": 0.85, "sunI": 0.9, "sun": "#fff2c4", "keys": [[0, 0.0], [f_flash, 0.2], [f_land + 4, 1.0]]},
            "tags": ["airborne:friend@0-end", "exit:me@0-end"],
        },
        compose={"see": [{"id": "friend"}]},
    )
    reset(sb, "24")

    # ---------------------------------------------------------------- 25 LOW POINT -> BREATH: gold sparks off her sleeve (sad track in)
    n25 = ck.n("25")
    add(
        "25", set_name="tower-inside", subject="friend", shot="reaction_closeup",
        azimuth=10, azimuth_to=-6, elevation=16, elevation_to=12, fov=40, fov_to=35,
        figs={
            "friend": {"at": [6.1, 1.0, 1.5], "facing": 0, "look": "cam"},
            "me": {"at": [5.0, 0.0, 2.7], "facing": face_to([5.0, 0, 2.7], [6.1, 1.0, 1.5]), "look": [6.1, 1.5, 1.5]},
        },
        acts={
            "friend": [
                {"kind": "fallBack", "f": 0, "len": n25},
                expr("sad", 0), {"kind": "headDrop", "f": 2, "len": 18},
                {"kind": "sigh", "f": "@still+8", "len": 20}, expr("neutral", "end-12"),
            ],
            "me": [{"kind": "kneel", "f": 0, "len": n25}, expr("worried", 0)],
        },
        raw={
            "atmo": {"under": 0, "density": 0.007},
            "bursts": [
                {"f": 4, "at": [6.25, 1.35, 1.65], "colors": ["#ffd84d", "#fff3b0", "#8be067"], "n": 8, "speed": 0.8, "size": 0.06},
                {"f": min(n25 - 8, 22), "at": [6.2, 1.30, 1.65], "colors": ["#ffd84d", "#fff3b0"], "n": 5, "speed": 0.6, "size": 0.05},
            ],
            "blockProps": [cord([6.15, 1.18, 1.75], RED, scale=0.9), rag_belt([6.4, 1.05, 1.45])],
            "rims": [{"actor": "friend", "color": "#ffe6ad", "i": 2.8}],
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"id": "friend"}]},
    )

    # ---------------------------------------------------------------- 26 CLEAR DANGER: wall archers drop vexes; golems shove ravager back
    f26b = ck.w("26", "and", 0.48)
    add(
        "26", set_name="gate-watch", subject="archer1", shot="spot_distant",
        azimuth=16, azimuth_to=-8, elevation=10, elevation_to=6, fov=46, fov_to=38,
        figs={
            "archer1": {"at": [-5.2, 6.0, -4.6], "facing": -35, "look": [10.5, 6.8, 3.2]},
            "archer2": {"at": [-3.0, 6.0, -4.6], "facing": -30, "look": [11.2, 7.2, 2.6]},
            "vex1": {"at": [10.5, 6.0, 2.6], "facing": 90},
            "vex2": {"at": [11.2, 6.0, 2.6], "facing": 90},
            "golem1": {"walk": {"via": [[-5.2, 0.0, -2.2], [-5.2, 0.0, -6.2]], "start": f26b + 2, "speed": 0.11}},
            "golem2": {"walk": {"via": [[-2.9, 0.0, -2.0], [-3.1, 0.0, -5.8]], "start": f26b + 4, "speed": 0.11}},
            "ravager": {"keys": [
                {"f": 0, "at": [-4.2, 0.0, -7.4], "facing": 0},
                {"f": f26b + 16, "at": [-4.2, 0.0, -7.4], "facing": 0},
                {"f": "end", "at": [-4.2, 0.0, -10.8], "facing": 0},
            ]},
        },
        acts={
            "archer1": [{"kind": "aim", "f": 2, "len": 16}, {"kind": "fire", "f": 8}],
            "archer2": [{"kind": "aim", "f": 4, "len": 16}, {"kind": "fire", "f": 13}],
            "vex1": [{"kind": "poof", "f": 16}],
            "vex2": [{"kind": "poof", "f": 21}],
            "golem1": [{"kind": "golemSmash", "f": f26b + 16, "len": 22}],
            "golem2": [{"kind": "golemSmash", "f": f26b + 20, "len": 18}],
            "ravager": [{"kind": "stun", "f": f26b + 20, "len": 24}],
        },
        raw={
            "flows": {
                "vex1": [{"f": 0, "at": [10.5, 6.2, 3.2], "mode": "float", "facing": 90}, {"f": ck.n("26"), "at": [10.5, 6.2, 3.2], "mode": "float", "facing": 90}],
                "vex2": [{"f": 0, "at": [11.2, 6.6, 2.6], "mode": "float", "facing": 90}, {"f": ck.n("26"), "at": [11.2, 6.6, 2.6], "mode": "float", "facing": 90}],
            },
            "arrows": [
                {"f": 8, "from": [-5.0, 7.3, -4.2], "to": [10.5, 7.1, 3.2], "n": 8, "hit": "vex1", "dist": 0.2},
                {"f": 13, "from": [-2.8, 7.3, -4.2], "to": [11.2, 7.5, 2.6], "n": 8, "hit": "vex2", "dist": 0.2},
            ],
            "blockProps": [gate_prop(3.2)],
            "tags": ["backstep:ravager@40-end"],
            "shocks": [{"f": f26b + 18, "at": [-4.2, 0.0, -7.6], "rings": "ground", "radius": 3.5, "color": "#d6c09a", "shake": [0.18, 10]}],
        },
        compose={"see": [{"id": "archer1", "f": [0, f26b - 1]}, {"id": "golem1", "f": [f26b + 2, "end"]}, {"id": "ravager", "f": [f26b + 2, "end"]}]},
        cam_overrides={
            "shots": [
                {"shot": "spot_distant", "move": "cut", "subject": "two:archer1,archer2", "start": 0, "end": f26b, "azimuth": 16, "azimuthTo": -8, "elevation": 10, "elevationTo": 6, "fov": 46, "fovTo": 38, "headroom": 0.24},
                {"shot": "wide", "move": "push", "blend": 0.6, "subject": {"at": [-4.0, 1.5, -6.2], "facing": 0, "h": 2.8, "min_d": 8.0}, "start": f26b, "azimuth": 165, "azimuthTo": 177, "elevation": 6, "elevationTo": 8, "fov": 52, "fovTo": 48, "headroom": 0.30},
            ]
        },
    )

    # ---------------------------------------------------------------- 27 BROTHER + BAKER arrive; coat opens
    n27 = ck.n("27")
    f_open = ck.w("27", "opened", 0.68)
    add(
        "27", set_name="tower-inside", subject="brother", shot="medium",
        azimuth=30, azimuth_to=42, elevation=6, elevation_to=4, fov=46, fov_to=40,
        figs={
            "brother": {"walk": {"via": [[4.9, 0.0, 5.5], [5.0, 0.0, 3.3]], "start": 0, "speed": 0.11}, "look": [6.1, 1.4, 1.5]},
            "baker": {"walk": {"via": [[4.5, 0.0, 6.3], [4.3, 0.0, 4.0]], "start": 4, "speed": 0.10}, "look": [6.1, 1.4, 1.5]},
            "me": {"at": [5.7, 0.0, 2.7], "facing": face_to([5.7, 0, 2.7], [5.0, 0, 3.1]), "look": eye_of("brother", [5.0, 0, 3.1])},
            "friend": {"at": [6.2, 1.0, 1.5], "facing": 0, "look": eye_of("brother", [5.0, 0, 3.1])},
        },
        acts={
            "brother": [{"kind": "reach", "f": max(4, f_open - 6), "len": 22, "target": [5.0, 0.85, 2.9]}, expr("worried", 0), expr("excited", f_open + 6)],
            "baker": [{"kind": "nod", "f": f_open, "len": 14}, expr("worried", 4)],
            "me": [{"kind": "kneel", "f": 0, "len": n27}, expr("worried", 0), expr("shock", f_open + 6)],
            "friend": [{"kind": "fallBack", "f": 0, "len": n27}, {"kind": "sitUp", "f": f_open + 4, "len": 20}, expr("sad", 0)],
        },
        raw={
            "atmo": {"under": 0, "density": 0.007},
            "doors": [{"at": [3, 0, 4], "hinge": "-x", "opens": "+z", "open": [[0, 1.0]]}],
            "blockProps": [
                bprop([5.0, 0.68, 2.95], [box([0.42, 0.44, 0.14], tex="block/white_wool", color="#e07a28")], f1=f_open + 2, keys=[
                    {"f": 0, "at": [4.9, 0.68, 5.4]}, {"f": max(6, f_open - 8), "at": [5.0, 0.68, 2.95]},
                ]),
                bprop([4.86, 0.68, 2.92], [box([0.18, 0.44, 0.10], tex="block/white_wool", color="#e07a28", off=[-0.08, 0, 0])], f0=f_open + 2),
                bprop([5.14, 0.68, 2.92], [box([0.18, 0.44, 0.10], tex="block/white_wool", color="#e07a28", off=[0.08, 0, 0])], f0=f_open + 2),
                cord([6.2, 1.18, 1.75], RED, scale=0.85),
                rag_belt([6.45, 1.05, 1.45]),
            ],
            "rims": [{"actor": "brother", "color": "#ffe0a3", "i": 2.6}],
            "tags": ["exit:me@0-end", "exit:friend@0-end", "exit:baker@0-end"],
        },
        compose={"see": [{"id": "brother"}]},
    )

    # ---------------------------------------------------------------- 28 REVEAL: her totem on its GREEN string inside orange coat
    add(
        "28", set_name="tower-inside", subject={"at": [5.05, 0.92, 2.9], "facing": 0, "h": 0.8, "min_d": 2.7}, shot="prop_closeup",
        azimuth=16, azimuth_to=-8, elevation=18, elevation_to=14, fov=42, fov_to=34,
        figs={
            "brother": {"at": [5.0, 0.0, 3.15], "facing": 0, "look": [5.05, 0.95, 2.85]},
            "me": {"at": [5.8, 0.0, 2.7], "facing": 45, "look": [5.05, 0.95, 2.85]},
        },
        acts={
            "brother": [{"kind": "palms", "f": 0, "len": ck.n("28")}, expr("worried", 0)],
            "me": [{"kind": "kneel", "f": 0, "len": ck.n("28")}, expr("shock", 4)],
        },
        raw={
            "atmo": {"under": 0, "density": 0.006},
            "items": [{"item": "totem_of_undying", "f": 0, "from": [5.05, 0.88, 2.84], "land": [5.05, 0.88, 2.84], "spin": 0, "size": 1.45}],
            "blockProps": [
                bprop([5.05, 0.70, 2.80], [box([0.44, 0.42, 0.08], tex="block/white_wool", color="#c9641c")]),
                bprop([4.82, 0.70, 2.88], [box([0.16, 0.44, 0.10], tex="block/white_wool", color="#e07a28", off=[-0.06, 0, 0])]),
                bprop([5.28, 0.70, 2.88], [box([0.16, 0.44, 0.10], tex="block/white_wool", color="#e07a28", off=[0.06, 0, 0])]),
                cord([5.05, 0.98, 2.86], GREEN, scale=1.25),
            ],
            "rims": [{"at": [5.05, 1.1, 2.6], "actor": "brother", "color": "#fff0b8", "i": 3.2, "reach": 3.0}],
            "tags": ["block_ecu", "exit:me@0-end", "exit:brother@0-end"],
        },
        compose={"see": [{"at": [5.05, 0.95, 2.86]}]},
    )
    reset(sb, "28")

    # ---------------------------------------------------------------- 29 UNDERSTANDING: she gave him hers first
    me29, br29, fr29 = [5.7, 0.0, 2.7], [5.0, 0.0, 3.1], [6.2, 1.0, 1.5]
    add(
        "29", set_name="tower-inside", subject="two:me,brother", shot="two_shot",
        azimuth=-12, azimuth_to=10, elevation=8, elevation_to=6, fov=44, fov_to=38,
        figs={
            "me": {"at": me29, "facing": face_to(me29, br29), "look": eye_of("brother", br29)},
            "brother": {"at": br29, "facing": face_to(br29, me29), "look": eye_of("me", me29)},
            "friend": {"at": fr29, "facing": 15, "look": eye_of("me", me29)},
        },
        acts={
            "me": [{"kind": "kneel", "f": 0, "len": ck.n("29")}, expr("sad", 0), expr("happy", "@hers"), {"kind": "headDrop", "f": "@mine-4", "len": 16}],
            "brother": [{"kind": "nod", "f": "@hers", "len": 14}, {"kind": "patChest", "f": "@before", "len": 18}, expr("sad", 0), expr("happy", "end-12")],
            "friend": [{"kind": "sit", "f": 0, "len": ck.n("29")}, expr("sad", 0)],
        },
        raw={
            "atmo": {"under": 0, "density": 0.007},
            "blockProps": [cord([6.2, 1.18, 1.75], RED, scale=0.85), rag_belt([6.45, 1.05, 1.45])],
            "rims": [{"actor": "me", "color": "#ffe0a3", "i": 2.6}],
            "tags": ["exit:friend@0-end"],
        },
        compose={"see": [{"id": "me"}, {"id": "brother"}]},
    )

    # ---------------------------------------------------------------- 30 CLUE RE-READ: burned hands -> oil rag -> up rope to bell (unbroken)
    add(
        "30", set_name="tower-inside", subject={"at": [6.2, 1.35, 1.7], "facing": 0, "h": 0.6, "min_d": 2.5}, shot="prop_closeup",
        azimuth=12, azimuth_to=4, elevation=16, fov=40, fov_to=36,
        figs={
            "friend": {"at": [6.2, 1.0, 1.5], "facing": 10, "look": "cam"},
            "me": {"at": [5.3, 0.0, 2.6], "facing": -40, "look": [6.2, 1.3, 1.6]},
        },
        acts={
            "friend": [{"kind": "sit", "f": 0, "len": ck.n("30")}, expr("sad", 0)],
            "me": [{"kind": "kneel", "f": 0, "len": ck.n("30")}],
        },
        raw={
            "atmo": {"under": 0, "density": 0.006},
            "blockProps": [
                cord([6.2, 1.22, 1.72], RED, scale=0.95),
                bprop([6.08, 1.30, 1.75], [box([0.13, 0.06, 0.12], color="#e79a8c")]),
                bprop([6.32, 1.28, 1.72], [box([0.13, 0.06, 0.12], color="#e79a8c")]),
                rag_belt([6.62, 1.38, 1.42]),
                wheel_prop([6.6, 3.95, -0.9], turn_keys=[{"f": 0, "at": [6.6, 3.95, -0.9], "rot": [0, 0, 105]}]),
                rope_prop(6.6, 0.42, 0.9, 4.2),
            ],
            "bells": [{"at": [6, 5, -1], "attach": "ceiling"}],
            "rims": [{"actor": "friend", "color": "#ffe0a3", "i": 2.6}],
            "tags": ["block_ecu", "exit:me@0-end", "exit:friend@0-end"],
        },
        compose={
            "see": [
                {"at": [6.2, 1.3, 1.72], "f": [0, "@oil-2"]},
                {"at": [6.62, 1.45, 1.42], "f": ["@oil+2", "@climbing-2"]},
                {"at": [6.6, 4.1, -0.8], "f": ["@climbing+3", "end"]},
            ],
            "open": False,
        },
        cam_overrides={
            "shots": [
                {"shot": "prop_closeup", "move": "push", "blend": 0.4, "subject": {"at": [6.2, 1.32, 1.72], "facing": 0, "h": 0.6, "min_d": 2.5}, "start": 0, "end": "@oil", "azimuth": 12, "azimuthTo": 4, "elevation": 16, "elevationTo": 14, "fov": 40, "fovTo": 36, "headroom": 0.22},
                {"shot": "prop_closeup", "move": "push", "subject": {"at": [6.62, 1.45, 1.42], "facing": 0, "h": 0.7, "min_d": 2.6}, "start": "@oil", "end": "@climbing", "blend": 0.22, "azimuth": -10, "azimuthTo": -16, "elevation": 10, "elevationTo": 8, "fov": 40, "fovTo": 36, "headroom": 0.22},
                {"shot": "low_angle", "move": "pull", "subject": {"at": [6.5, 4.1, -0.8], "facing": 0, "h": 2.0, "min_d": 4.0}, "start": "@climbing", "blend": 0.25, "azimuth": -14, "azimuthTo": -6, "elevation": -14, "elevationTo": -20, "fov": 46, "fovTo": 42, "headroom": 0.24},
            ]
        },
    )

    # ---------------------------------------------------------------- 31 WHISPER: "He had none... And the gate needed the bell." (+0.4s hold)
    me31, fr31 = [5.3, 0.0, 2.6], [6.2, 1.0, 1.5]
    add(
        "31", set_name="tower-inside", subject="two:me,friend", shot="two_shot",
        azimuth=10, azimuth_to=-8, elevation=10, elevation_to=8, fov=42, fov_to=37,
        figs={
            "me": {"at": me31, "facing": face_to(me31, fr31), "look": eye_of("friend", fr31)},
            "friend": {"at": fr31, "facing": face_to(fr31, me31), "look": eye_of("me", me31)},
        },
        acts={
            "friend": [
                {"kind": "sitUp", "f": 0, "len": 22}, {"kind": "talk", "f": 2, "len": ck.n("31") - 18},
                expr("sad", 0), {"kind": "reach", "f": "@none+4", "len": 20, "target": [5.6, 1.1, 2.3]},
                expr("happy", "@bell"), {"kind": "nod", "f": "@needed", "len": 14},
            ],
            "me": [
                {"kind": "kneel", "f": 0, "len": ck.n("31")}, expr("happy", 4),
                {"kind": "headShake", "f": "@gate", "len": 16},
                {"kind": "reach", "f": "@needed+4", "len": 22, "target": [6.0, 1.25, 1.8]},
                {"kind": "careTap", "f": "@bell+4", "len": 18},
            ],
        },
        raw={
            "atmo": {"under": 0, "density": 0.006},
            "blockProps": [
                cord([5.85, 1.20, 2.0], RED, scale=0.9, keys=[
                    {"f": 0, "at": [6.15, 1.20, 1.75]},
                    {"f": "@needed+6", "at": [5.85, 1.22, 2.0]},
                    {"f": "end", "at": [6.05, 1.25, 1.8]},
                ]),
                rag_belt([6.45, 1.05, 1.45]),
            ],
            "rims": [{"actor": "friend", "color": "#ffe4ad", "i": 3.0}, {"actor": "me", "color": "#ffe4ad", "i": 2.4}],
        },
        compose={"see": [{"id": "me"}, {"id": "friend"}]},
    )
    reset(sb, "31")

    # ---------------------------------------------------------------- 32 NEXT MORNING: brother gives green totem back (CUT 3)
    fr32, br32, me32 = [0.5, 0.0, 3.5], [1.5, 0.0, 4.3], [-0.8, 0.0, 4.4]
    f_give = ck.w("32", "back", 0.72)
    add(
        "32", set_name="friend-porch", cut=True, subject="two:friend,brother", shot="two_shot",
        azimuth=-14, azimuth_to=10, elevation=6, elevation_to=4, fov=44, fov_to=38,
        figs={
            "friend": {"at": fr32, "facing": face_to(fr32, br32), "look": eye_of("brother", br32)},
            "brother": {"keys": [
                {"f": 0, "at": br32, "facing": face_to(br32, fr32), "look": eye_of("friend", fr32)},
                {"f": 10, "at": [1.5, 0.08, 4.3], "facing": face_to(br32, fr32), "look": eye_of("friend", fr32)},
                {"f": 20, "at": br32, "facing": face_to(br32, fr32), "look": eye_of("friend", fr32)},
            ]},
            "me": {"at": me32, "facing": face_to(me32, fr32), "look": eye_of("friend", fr32)},
        },
        props=[{"id": "gtotem", "item": "totem_of_undying", "heldBy": "brother"}],
        acts={
            "brother": [{"kind": "present", "f": 4, "len": max(20, f_give + 6)}, expr("happy", 2)],
            "friend": [{"kind": "reach", "f": max(6, f_give - 6), "len": 20, "target": "brother", "side": "l"}, expr("happy", f_give), {"kind": "careTap", "f": f_give + 8, "len": 16, "side": "l"}],
            "me": [expr("happy", 0), {"kind": "nod", "f": f_give + 4, "len": 12}],
        },
        raw={
            "held": {
                "brother": [{"f": 0, "item": "gtotem"}, {"f": f_give + 4, "item": None}],
                "friend": [{"f": 0, "item": None}, {"f": f_give + 4, "item": "gtotem"}],
            },
            "blockProps": [
                wrap_prop([0.72, 0.95, 3.62]),
                cord([1.35, 1.05, 4.15], GREEN, f1=f_give + 4, scale=0.9),
                cord([0.62, 1.15, 3.72], GREEN, f0=f_give + 4, scale=0.9),
            ],
            "sunAim": {"az": 115, "el": 24},
            "tags": ["exit:me@0-end"],
        },
        compose={"see": [{"id": "friend"}, {"id": "brother"}]},
    )

    # ---------------------------------------------------------------- 33 KNOT: "Next year you get your own" -> green string on her wrist
    add(
        "33", set_name="friend-porch", subject={"at": [0.95, 1.1, 3.9], "facing": 0, "h": 0.8, "min_d": 2.8}, shot="prop_closeup",
        azimuth=14, azimuth_to=-10, elevation=14, elevation_to=6, fov=42, fov_to=36,
        figs={
            "friend": {"at": [0.5, 0.0, 3.5], "facing": -35, "look": eye_of("brother", [1.5, 0.0, 4.3])},
            "brother": {"at": [1.5, 0.0, 4.3], "facing": 55, "look": [0.8, 1.1, 3.8]},
            "me": {"at": [-0.8, 0.0, 4.4], "facing": -55, "look": [0.8, 1.1, 3.8]},
        },
        props=[{"id": "gtotem", "item": "totem_of_undying", "heldBy": "friend"}],
        acts={
            "friend": [
                {"kind": "talk", "f": 2, "len": 28}, expr("happy", 0),
                {"kind": "careTap", "f": "@own", "len": 16, "side": "l"}, {"kind": "nod", "f": "@wrist-4", "len": 12},
            ],
            "brother": [{"kind": "reach", "f": "@tying-6", "len": 24, "target": [0.72, 1.12, 3.75]}, expr("excited", "@own")],
            "me": [expr("happy", 4)],
        },
        raw={
            "blockProps": [
                wrap_prop([0.78, 0.88, 3.62]),
                cord([0.65, 1.10, 3.76], GREEN, scale=0.95, keys=[
                    {"f": 0, "at": [0.95, 1.08, 3.95], "rot": [0, 0, 20]},
                    {"f": "@wrist", "at": [0.62, 1.12, 3.74], "rot": [0, 0, 0]},
                ]),
            ],
            "sunAim": {"az": 115, "el": 24},
            "tags": ["block_ecu", "exit:me", "exit:friend@0-end", "exit:brother@0-end"],
        },
        compose={"see": [{"at": [0.8, 1.12, 3.8], "f": [0, "@tying-2"]}, {"id": "friend", "f": ["@tying+2", "end"]}], "open": True},
        cam_overrides={
            "shots": [
                {"shot": "prop_closeup", "move": "push", "blend": 0.4, "subject": {"at": [0.85, 1.12, 3.85], "facing": 0, "h": 0.8, "min_d": 2.8}, "start": 0, "end": "@tying", "azimuth": 14, "azimuthTo": -6, "elevation": 14, "elevationTo": 12, "fov": 42, "fovTo": 36, "headroom": 0.22},
                {"shot": "two_shot", "move": "pull", "subject": "two:friend,brother", "start": "@tying", "blend": 0.28, "azimuth": -10, "azimuthTo": 8, "elevation": 6, "elevationTo": 4, "fov": 44, "fovTo": 38, "headroom": 0.24},
            ]
        },
    )

    # ---------------------------------------------------------------- 34 FLINCH -> my hand beside hers on the forward jib rope
    f34b = ck.w("34", "flinched", 0.48)
    n34 = ck.n("34")
    jib_boxes = [box([0.14, 0.14, 2.1], tex="block/dark_oak_planks", color="#ffffff", off=[0, 0, -0.95])]
    add(
        "34", set_name="gate-watch-dawn", subject="friend", shot="face_closeup",
        azimuth=10, azimuth_to=-8, fov=42, fov_to=36,
        figs={
            "friend": {"keys": [
                {"f": 0, "at": [1.55, 0.0, 3.25], "facing": 25, "look": "cam"},
                {"f": f34b, "at": [1.55, 0.0, 3.25], "facing": 25, "look": "cam"},
                {"f": f34b + 6, "at": [1.62, 0.0, 3.48], "facing": 20, "look": "cam"},
                {"f": f34b + 18, "at": [1.60, 0.0, 3.30], "facing": 25, "look": [1.18, 1.25, 3.55]},
            ]},
            "me": {"at": [2.40, 0.0, 3.55], "facing": 65, "look": [1.22, 1.3, 3.58]},
            "keeper": {"at": [0.2, 0.0, 2.5], "facing": -30, "look": [0.0, 1.8, 1.0]},
            "brother": {"at": [0.4, 0.0, 4.6], "facing": -55, "look": [1.8, 1.3, 3.4]},
        },
        acts={
            "keeper": [{"kind": "bell", "f": 2, "len": 18}],
            "friend": [
                expr("worried", 0), expr("shock", max(4, f34b - 4)), {"kind": "twitch", "f": max(4, f34b - 4), "len": 10},
                expr("worried", f34b + 8), expr("happy", f34b + 22),
                {"kind": "reach", "f": f34b + 18, "len": n34 - f34b - 20, "target": [1.18, 1.2, 3.55], "side": "l"},
            ],
            "me": [{"kind": "reach", "f": f34b + 20, "len": n34 - f34b - 22, "target": [1.26, 1.32, 3.60]}, {"kind": "nod", "f": f34b + 22, "len": 12}, expr("happy", f34b + 18)],
        },
        raw={
            "bells": [{"at": [0, 0, 1], "attach": "floor", "rings": [4, min(n34 - 4, f34b + 28)], "wave": "air", "radius": 3.5, "color": "#fff1b8"}],
            "blockProps": [
                wheel_prop([2.0, 0.85, 1.45], turn_keys=[{"f": 0, "at": [2.0, 0.85, 1.45], "rot": [0, 0, 0]}, {"f": min(n34 - 3, f34b + 28), "at": [2.0, 0.85, 1.45], "rot": [0, 0, 32]}]),
                bprop([2.0, 2.25, 3.45], jib_boxes),
                rope_prop(1.18, 3.55, 0.35, 2.3, sway=True),
                wrap_prop([1.82, 0.95, 3.35]),
                gate_prop(3.2),
            ],
            "sunAim": {"az": 105, "el": 22},
            "tags": ["exit:me@0-end", "exit:keeper", "exit:brother"],
        },
        compose={"see": [{"id": "friend", "f": [0, f34b + 4]}, {"id": "me", "f": [f34b + 8, "end"]}, {"id": "friend", "f": [f34b + 8, "end"]}]},
        cam_overrides={
            "shots": [
                {"shot": "face_closeup", "move": "cut", "subject": "face:friend", "start": 0, "end": f34b + 6, "azimuth": 10, "azimuthTo": -8, "fov": 42, "fovTo": 36, "headroom": 0.19},
                {"shot": "two_shot", "move": "push", "blend": 0.6, "subject": "two:me,friend", "start": f34b + 6, "azimuth": -14, "azimuthTo": 10, "elevation": 6, "elevationTo": 4, "fov": 44, "fovTo": 38, "headroom": 0.24},
            ]
        },
    )

    # ---------------------------------------------------------------- 35 LINE-1 FLIP: pull back to open gate & town safe
    add(
        "35", set_name="gate-watch-dawn", subject={"at": [-1.0, 1.6, 1.0], "facing": 0, "h": 3.0, "min_d": 7.6}, shot="wide",
        blend=0.5, azimuth=12, azimuth_to=-10, elevation=6, elevation_to=8, fov=42, fov_to=52,
        figs={
            "me": {"at": [2.4, 0.0, 3.55], "facing": 65, "look": [1.25, 1.3, 3.6]},
            "friend": {"at": [1.6, 0.0, 3.3], "facing": 25, "look": [1.18, 1.2, 3.55]},
            "keeper": {"at": [0.2, 0.0, 2.5], "facing": -20, "look": [2.2, 1.4, 3.4]},
            "brother": {"at": [0.4, 0.0, 4.5], "facing": -15, "look": [2.2, 1.4, 3.4]},
            "baker": {"at": [-2.2, 0.0, 3.6], "facing": -45, "look": [0.2, 1.4, 2.5]},
            "golem1": {"at": [-7.9, 0.0, 0.8], "facing": 10},
            "golem2": {"at": [0.0, 0.0, -1.4], "facing": 0},
            "guard1": {"at": [-2.5, 0.0, -1.5], "facing": 0},
        },
        acts={
            "me": [{"kind": "reach", "f": 0, "len": ck.n("35"), "target": [1.26, 1.32, 3.60]}, expr("happy", 0), {"kind": "lookCam", "f": "@gate", "len": 18}],
            "friend": [{"kind": "reach", "f": 0, "len": ck.n("35"), "target": [1.18, 1.2, 3.55], "side": "l"}, expr("happy", 0), {"kind": "nod", "f": "@open", "len": 14}],
            "brother": [expr("excited", 4), {"kind": "wave", "f": 10, "len": 20}],
            "baker": [{"kind": "nod", "f": 8, "len": 14}],
        },
        raw={
            "blockProps": [gate_prop(3.2), wheel_prop([2.0, 0.85, 1.45]), bprop([2.0, 2.25, 3.45], jib_boxes), rope_prop(1.18, 3.55, 0.35, 2.3), wrap_prop([1.82, 0.95, 3.35])],
            "sunAim": {"az": 105, "el": 24},
            "light": {"hemi": 0.85, "sunI": 1.15, "sun": "#ffe7bd"},
            "tags": ["exit:baker", "exit:golem1", "exit:golem2", "exit:guard1", "exit:keeper@0-end", "exit:brother@0-end"],
        },
        compose={"see": [{"id": "me"}, {"id": "friend"}, {"at": [-4.0, 2.0, -3.8], "f": ["mid", "end"]}]},
    )

    # ---------------------------------------------------------------- 36 CTA AFTER IMAGE: shoulder bump on shared rope -> fadeBlack
    n36 = ck.n("36")
    me36, fr36 = [2.4, 0.0, 3.55], [1.6, 0.0, 3.3]
    add(
        "36", set_name="gate-watch-dawn", subject="two:me,friend", shot="three_quarter",
        blend=0.5, azimuth=-10, azimuth_to=6, elevation=6, elevation_to=7, fov=44, fov_to=47,
        figs={
            "me": {"at": me36, "facing": 60, "look": "friend"},
            "friend": {"at": fr36, "facing": 20, "look": "me"},
            "brother": {"at": [0.5, 0.0, 4.5], "facing": -20, "look": [2.2, 1.4, 3.4]},
            "keeper": {"at": [0.2, 0.0, 2.5], "facing": -20},
            "golem1": {"at": [-7.9, 0.0, 0.8], "facing": 10},
        },
        acts={
            "friend": [
                {"kind": "reach", "f": 0, "len": n36, "target": [1.18, 1.2, 3.55], "side": "l"},
                expr("happy", 0), {"kind": "bump", "f": "@friend", "len": 16}, {"kind": "lookCam", "f": "@hold", "len": 20},
            ],
            "me": [
                {"kind": "reach", "f": 0, "len": n36, "target": [1.26, 1.32, 3.60]},
                expr("happy", 0), {"kind": "nod", "f": "@friend+4", "len": 14}, {"kind": "lookCam", "f": "@rope", "len": 20},
            ],
            "brother": [expr("happy", 0)],
        },
        raw={
            "blockProps": [gate_prop(3.2), wheel_prop([2.0, 0.85, 1.45]), bprop([2.0, 2.25, 3.45], jib_boxes), rope_prop(1.18, 3.55, 0.35, 2.3), wrap_prop([1.82, 0.95, 3.35]), cord([1.45, 1.15, 3.5], GREEN, scale=0.8)],
            "sunAim": {"az": 105, "el": 24},
            "light": {"hemi": 0.85, "sunI": 1.15, "sun": "#ffe7bd"},
            "fadeBlack": [["end-12", 0.0], ["end", 1.0]],
            "tags": ["exit:brother", "exit:keeper", "exit:golem1"],
        },
        compose={"see": [{"id": "me"}, {"id": "friend"}]},
    )

    from itw_director import apply as apply_director
    apply_director(sb, ck, reset)
    # Door and hay sit at different depths; the generic span fitter over-enlarges this low-angle shot and
    # aims it at the tower wall. Use the staged, checked composition to keep both door and hay visible.
    sb.shots["13"]["cam"]["shots"][0]["subject"] = {
        "at": [9.25, 0.1, 2.15], "facing": 0, "h": 1.5, "min_d": 4.0, "span": 2.54,
    }
    out = sb.write(PROJ)
    data = json.loads(out.read_text(encoding="utf-8"))
    write_shotlist(ck, data)
    presets = [(sid, (s.get("cam", {}).get("shots") or [s.get("cam", {})])[0].get("shot")) for sid, s in data["shots"].items()]
    print("shots:", len(presets), "| top-level cuts:", [k for k, v in data["shots"].items() if v.get("cut")])


if __name__ == "__main__":
    build()
