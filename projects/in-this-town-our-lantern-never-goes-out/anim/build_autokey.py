#!/usr/bin/env python3
"""
Shot choreography for InThisTownOurLanternNeverGoesOut (26 cues, 3 zones, one hard cut per zone).

The rule of the town: one lantern is the only light allowed after dark. When it dies, the dark
shows every lie you told. Every visual keeps the promise the voice makes:

  01-05  sunset lamp street : Nia's flame on the square, the golem on watch, the always-empty chair
  06-08  the mistake        : the trader's torch, Nia's fall on the porch, the flame dying on palm
  09-11  the dark answers   : every window slams, a copy of the hero's voice, the door kicked open
  12-16  the bill           : the open school bag, the stolen loaf swept away, the golem's swing
  17-19  the courage        : alone in the square, the confession out loud, one far-off flame
  20-23  the light spreads  : the flare, Nia limping out with the little torch, neighbours' torches
  24-26  the close          : the two of them at the lantern, and the subscribe beat

Geometry conventions used here (they cost a whole render pass to learn):
  * A villager's face is -Z: facing 0 means "looking away from a +Z camera". To face the lens use 180.
  * Ground blocks live at y=-1, so a standing figure's feet are y=0 and a prop resting on soil sits at y=0
    (a prop on a table needs the table block under it).
  * walk_path(points) already points the figure along the path; only pass facing to override.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder
from prefabs import build_cast, walk_path


def face(pos, target) -> float:
    """Yaw that points a figure's body at `target` (0 = +Z, -90 = +X, +90 = -X)."""
    return round(-math.degrees(math.atan2(float(target[0]) - float(pos[0]), float(target[2]) - float(pos[2]))), 1)


# ---------------------------------------------------------------- camera solver
def _cells(env: str) -> dict:
    """Occupancy of a set, classified the same way the staging gate does.

    Prefer the STAGED world.json, but fall back to the committed `.voxel.json` source. A fresh
    clone has no public/ (it is deliberately untracked), and stage_composition.py rebuilds this
    file BEFORE it stages any voxels -- so on CI the staged world does not exist yet and the
    solver used to crash with FileNotFoundError before the film could be built at all.
    """
    sys.path.insert(0, str(ROOT / "scripts"))
    from mccheck.check import world as W
    staged = ROOT / "public" / "mc-preview" / PROJ.name / env / "world.json"
    if staged.is_file():
        w = json.loads(staged.read_text(encoding="utf-8"))
        out = {}
        for b in w["blocks"]:
            code, _ = W._classify(b)
            if code in (W.AIR, W.SOFT, W.FLUID):
                continue
            pos = b["positions"]
            for i in range(0, len(pos), 3):
                out[(pos[i], pos[i + 1], pos[i + 2])] = code
        return out
    # Unstaged (a fresh clone: public/ is deliberately untracked, and stage_composition.py runs
    # this file BEFORE it stages any voxel). Compile the committed set to a scratch dir with the
    # same stager and read THAT -- an approximation from block names got four scene-c cameras
    # wrong, because only the stager knows a block's shape, layer and element boxes.
    import subprocess
    import tempfile
    vox = PROJ / "sets" / f"{env}.voxel.json"
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            ["node", str(ROOT / "src" / "director" / "mc.ts"), "mc-stage", str(vox), "--out", tmp],
            cwd=ROOT, check=True, capture_output=True,
        )
        w = json.loads((Path(tmp) / "world.json").read_text(encoding="utf-8"))
    out = {}
    for b in w["blocks"]:
        code, _ = W._classify(b)
        if code in (W.AIR, W.SOFT, W.FLUID):
            continue
        pos = b["positions"]
        for i in range(0, len(pos), 3):
            out[(pos[i], pos[i + 1], pos[i + 2])] = code
    return out


def _solid(cells, pt) -> bool:
    return (math.floor(pt[0]), math.floor(pt[1]), math.floor(pt[2])) in cells


def _los(cells, a, b, n: int = 40) -> int:
    bad = 0
    for i in range(1, n):
        t = i / n
        if t > 0.94:                     # the last 6% is the subject itself, never an obstruction
            break
        if _solid(cells, [a[j] + (b[j] - a[j]) * t for j in range(3)]):
            bad += 1
    return bad


_CAST_PTS = {}
_H = {"hero": 1.35, "nia": 1.30, "golem": 2.70, "trader": 1.95,
      "neigh1": 1.80, "neigh2": 1.80, "neigh3": 1.80}


def _publish(figs):
    """Record where this shot's cast actually stands, so the camera never shows their backs."""
    _CAST_PTS.clear()
    for fid, fs in (figs or {}).items():
        at = fs.get("at") if isinstance(fs, dict) else None
        if at == "prev":
            at = _CAST_PTS.get(fid) or None
        if not isinstance(at, (list, tuple)):
            w = (fs or {}).get("walk") or {}
            via = w.get("via") or []
            at = via[0] if via else None
        if isinstance(at, (list, tuple)) and len(at) == 3:
            _CAST_PTS[fid] = [float(at[0]), float(at[1]) + _H.get(fid, 1.8) * 0.6, float(at[2])]


def _cast_pts():
    return list(_CAST_PTS.values())


def plan_cam(env: str, subj_at, subj_h, pts, *, frac: float = 0.50, margin: float = 0.66,
             aspect: float = 9 / 16, prefer: float = 0.0, span: float = 70.0, avoid=None):
    margin = float(margin)
    """Solve a camera the way the DIRECTOR will build it (cam_director._shot_target).

    The renderer ignores a literal `pos`: it derives the camera from the subject, the azimuth,
    the elevation and the fov. This walks those three knobs, computes the exact camera point the
    engine will compute, and keeps the first setup that is out of the voxels, has a clear line to
    every point in `pts`, and projects them all inside the frame. Returns the kwargs to hand to
    add_shot: subject/azimuth/elevation/fov/min_d.
    """
    cells = _cells(env)
    at = [float(v) for v in subj_at]
    center = [at[0], at[1] + subj_h * 0.5, at[2]]
    top = [at[0], at[1] + subj_h, at[2]]          # the engine aims the lens here
    best = None
    for fov in (36.0, 44.0, 52.0, 60.0, 68.0, 76.0):
        th = math.tan(math.radians(fov) / 2.0)
        d0 = subj_h / max(0.15, frac * 2.0 * th)
        for dmul in (1.0, 1.25, 1.55, 1.9, 2.4, 3.0, 3.8):
            d = d0 * dmul
            for el in (-6.0, 0.0, 5.0, 10.0, 16.0, 24.0):
                for az in [prefer + _a for _a in range(int(-span), int(span) + 1, 7)]:
                    a, e = math.radians(az), math.radians(el)
                    pos = [center[0] + math.cos(e) * math.sin(a) * d,
                           center[1] + math.sin(e) * d,
                           center[2] + math.cos(e) * math.cos(a) * d]
                    if pos[1] < 0.6 or _solid(cells, pos) or _solid(cells, [pos[0], pos[1] - 0.4, pos[2]]):
                        continue
                    look = [top[0], top[1], top[2]]
                    dd = [look[i] - pos[i] for i in range(3)]
                    n = math.sqrt(sum(x * x for x in dd))
                    if n < 1.2:
                        continue
                    fwd = [x / n for x in dd]
                    right = [fwd[2], 0.0, -fwd[0]]
                    rn = math.sqrt(right[0] ** 2 + right[2] ** 2) or 1.0
                    right = [right[0] / rn, 0.0, right[2] / rn]
                    up = [right[1] * fwd[2] - right[2] * fwd[1],
                          right[2] * fwd[0] - right[0] * fwd[2],
                          right[0] * fwd[1] - right[1] * fwd[0]]
                    ok = True
                    for pt in pts:
                        v = [pt[i] - pos[i] for i in range(3)]
                        z = sum(v[i] * fwd[i] for i in range(3))
                        if z <= 1.0:
                            ok = False
                            break
                        x = sum(v[i] * right[i] for i in range(3)) / z / th / aspect
                        y = sum(v[i] * up[i] for i in range(3)) / z / th
                        if abs(x) > margin or abs(y) > margin:
                            ok = False
                            break
                    if not ok:
                        continue
                    # nobody in the cast may sit BEHIND the lens: the gate calls the first cast
                    # entry the lead and fails the shot when it is off the back of the camera
                    behind = False
                    for ap in (avoid or []):
                        v = [ap[i] - pos[i] for i in range(3)]
                        if sum(v[i] * fwd[i] for i in range(3)) < 1.1:
                            behind = True
                            break
                    if behind:
                        continue
                    if any(_los(cells, pos, pt) for pt in pts):
                        continue
                    score = abs(d - 4.4) + abs(el) / 12.0 + abs(((az - prefer + 180) % 360) - 180) / 70.0
                    if best is None or score < best[0]:
                        # a slow drift turns a held setup into a move; the solved position stands
                        _sign = 1.0 if az >= prefer else -1.0
                        best = (score, {"subject": {"at": [round(v, 2) for v in at], "h": float(subj_h)},
                                        "azimuth": float(az), "azimuth_to": float(az) + _sign * 9.0,
                                        "elevation": float(el), "elevation_to": float(el) + 1.5,
                                        "fov": float(fov), "fov_to": float(fov) - 3.0,
                                        "min_d": round(max(1.8, d0), 2)})
            if best:
                break
        if best:
            break
    if best is None:
        raise ValueError(f"plan_cam({env}): no clear setup for {subj_at} framing {pts}")
    return best[1]


def main() -> None:
    proj_dir = PROJ
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    cast = build_cast({
        "hero": "itt_kid",
        "nia": "itt_girl",
        "golem": "iron_golem",
        "trader": "wandering_trader",
        "neigh1": "villager_librarian",
        "neigh2": "villager_farmer",
        "neigh3": "villager_butcher",
    })
    sb = ShotBuilder("in-this-town", cast=cast, slug=proj_dir.name)
    LANT = spots["lantern_at"]                     # [-18.5 , 3.0 , 2.5]
    LANT_HAND = [LANT[0], 1.4, LANT[2]]

    # ============================================================ 01-05  SUNSET LAMP STREET
    # 01 HOOK: the town under one burning lantern; Nia's hand still resting on the glass.
    sb.add_shot(
        "01",
        set_name="scene-a",
        figs={
            "hero": {"at": spots["hero_start"], "facing": -150, "look": "nia"},
            "nia": {"at": spots["nia_stand"], "facing": 34, "look": LANT},
            "golem": {"at": spots["golem_watch"], "facing": 186, "look": LANT},
        },
        acts={
            "nia": [{"kind": "present", "f": 6, "len": 30, "target": LANT}],
            "hero": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": 12, "len": 20}],
            "golem": [{"kind": "nod", "f": 12, "len": 24}],
        },
        raw={"tags": ["held_beat"], "sky": {"moon": [0, 0, -1], "stars": 90}},
        **plan_cam("scene-a", [-18.5, 0.0, 4.4], 1.6, [[-18.5,4.2,2.5],[-15.4,1.0,2.6],[-18.5,1.0,5.6]], span=90, avoid=_cast_pts()),
        shot="establishing",
    )

    # 02 the hook's promise, shown once: a red-eyed copy wearing his own face, and he backs away.
    sb.add_shot(
        "02",
        set_name="scene-a",
        figs={
            "hero": {"at": spots["hero_start"], "facing": 178, "look": "cam"},
            "nia": {"at": spots["nia_stand"], "facing": 26, "look": LANT},
            "golem": {"at": spots["golem_watch"], "facing": 186, "look": LANT},
        },
        acts={
            "hero": [{"kind": "expr", "f": 2, "expr": "worried", "len": 80},
                     {"kind": "doubleTake", "f": 12, "len": 20},
                     {"kind": "backWalk", "f": 40, "len": 16}],
            "nia": [{"kind": "point", "f": 8, "target": LANT, "len": 26}],
        },
        raw={
            "eyes": [{"mob": "hero", "open": 22, "tease": 14, "color": "#ff4d4d"}],
            "veil": [[0, 0.0], [18, 0.5], [46, 0.58]],
            "worldMarks": [{"at": [spots["hero_start"][0] + 0.9, 2.3, spots["hero_start"][2]], "text": "!", "color": "#ff5d5d", "scale": 1.2, "from": 20}],
        },
        **plan_cam("scene-a", [-18.5, 0.0, 5.0], 1.35, [[-18.5,1.0,5.0]], avoid=_cast_pts()),
        shot="low_angle",
    )

    # 03 every sunset Nia carries the flame out and hangs it on the square.
    sb.add_shot(
        "03",
        set_name="scene-a",
        figs={
            "hero": {"at": spots["hero_start"], "facing": -152, "look": "nia"},
            "nia": {"at": spots["nia_stand"], "facing": 30, "look": LANT},
            "golem": {"at": spots["golem_watch"], "facing": 190, "look": "nia"},
        },
        acts={
            "nia": [{"kind": "reach", "f": 8, "len": 30, "target": LANT},
                    {"kind": "talk", "f": 4, "len": 26},
                    {"kind": "expr", "f": 20, "expr": "happy"}],
            "hero": [{"kind": "nod", "f": 26, "n": 2}],
        },
        raw={
            "held": {"nia": [{"f": 0, "item": "fx:lantern"}, {"f": 26, "item": None}]},
            "items": [{"item": "lantern", "from": [spots["nia_stand"][0], 1.0, spots["nia_stand"][2]],
                       "land": [LANT[0], LANT[1], LANT[2]], "f": 20, "dur": 12, "toss": 1}],
            "glints": [{"actor": "nia", "f": 28, "kind": "joy"}],
        },
        **plan_cam("scene-a", [-16.5, 0.0, 3.6], 1.4, [[-15.4,1.0,2.6],[-18.5,4.2,2.5]], avoid=_cast_pts()),
        shot="two_shot",
        sub_shots=[{'subject': {'at': [-16.5, 0.0, 3.6], 'h': 1.4}, 'shot': 'two_shot', 'size': 'full', 'sizeTo': 'medium'}, {'subject': {'at': [-16.5, 0.0, 3.6], 'h': 1.4}, 'shot': 'two_shot', 'size': 'medium', 'sizeTo': 'close'}],
    )

    # 04 even the iron golem will not step past the lantern's edge after dark.
    sb.add_shot(
        "04",
        set_name="scene-a",
        figs={
            "hero": {"walk": walk_path([spots["hero_start"], [-9.0, 0.0, 5.4]], speed=0.075)["walk"], "look": "golem"},
            "nia": {"at": spots["nia_stand"], "facing": 26, "look": LANT},
            "golem": {"at": spots["golem_watch"], "facing": 178, "look": [-16.0, 1.2, 3.0]},
        },
        acts={
            "golem": [{"kind": "headDrop", "f": 6, "len": 34}, {"kind": "expr", "f": 10, "expr": "worried"}],
            "hero": [{"kind": "armsCrossed", "f": 16, "len": 24}, {"kind": "expr", "f": 6, "expr": "worried"}],
        },
        raw={"mist": {"y": 0.1, "n": 6, "color": "#141a2b", "opacity": 0.30}},
        **plan_cam("scene-a", [3.0, 0.0, 7.4], 2.2, [[3.0,1.5,7.4]], span=150, avoid=_cast_pts()),
        shot="medium",
        sub_shots=[{'subject': {'at': [3.0, 0.0, 7.4], 'h': 2.2}, 'shot': 'medium', 'size': 'full', 'sizeTo': 'medium'}, {'subject': {'at': [3.0, 0.0, 7.4], 'h': 2.2}, 'shot': 'medium', 'size': 'medium', 'sizeTo': 'close'}],
    )

    # 05 the kid who tested the rule never came home: an empty stool beside the porch says it.
    sb.add_shot(
        "05",
        cut=True,
        set_name="scene-a",
        figs={
            "hero": {"at": [-15.6, 0.0, 3.6], "facing": -150, "look": spots["hero_chair"]},
            "nia": {"at": spots["nia_stand"], "facing": 12, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "headDrop", "f": 8, "len": 32}, {"kind": "expr", "f": 6, "expr": "sad"}],
            "nia": [{"kind": "talk", "f": 2, "len": 28}],
        },
        raw={"tags": ["held_beat"], "atmo": {"groundY": 0.0, "density": 0.006, "falloff": 30}},
        **plan_cam("scene-a", [-17.0, 0.0, 4.2], 1.4, [[-18.5,1.0,5.6],[-15.4,1.0,2.6]], avoid=_cast_pts()),
        shot="two_shot",
    )

    # ============================================================ 06-08  THE MISTAKE
    # 06 the trade: the trader swaps a little redstone torch for his wooden sword.
    sb.add_shot(
        "06",
        set_name="scene-a",
        figs={
            "hero": {"walk": walk_path([[-15.6, 0.0, 3.6], [-17.4, 0.0, 5.4]], speed=0.12)["walk"], "facing": 84, "look": "trader"},
            "trader": {"at": [-19.6, 0.0, 5.8], "facing": -84, "look": "hero"},
            "nia": {"at": spots["nia_stand"], "facing": 22, "look": "hero"},
        },
        acts={
            "trader": [{"kind": "present", "f": 10, "len": 26, "target": [-18.4, 1.1, 5.6]},
                       {"kind": "talk", "f": 6, "len": 30}],
            "hero": [{"kind": "reach", "f": 16, "len": 24, "target": [-18.8, 1.0, 5.7]},
                     {"kind": "expr", "f": 20, "expr": "excited"}],
        },
        raw={
            "held": {"hero": [{"f": 0, "item": "oak_planks"}, {"f": 18, "item": "fx:torch"}]},
            "glints": [{"actor": "hero", "f": 22, "kind": "joy"}],
        },
        **plan_cam("scene-a", [-18.5, 0.0, 5.6], 1.5, [[-17.4,1.0,5.4],[-19.6,1.2,5.8]], avoid=_cast_pts()),
        shot="over_shoulder",
    )

    # 07 Nia trips on the porch steps; the lantern jar leaves her hands.
    sb.add_shot(
        "07",
        set_name="scene-a-lit",
        figs={
            "nia": {"keys": [
                {"f": 0, "at": [-15.2, 0.0, 2.4], "facing": 16, "look": "hero"},
                {"f": "@tripped", "at": [-15.0, 0.0, 3.2], "facing": 8},
                {"f": "@tripped+8", "at": [-15.4, 0.0, 4.0], "facing": 0},
                {"f": "end", "at": [-15.4, 0.0, 4.0], "facing": -4},
            ]},
            "hero": {"at": [-17.0, 0.0, 6.2], "facing": face([-17.0, 0.0, 6.2], [-15.4, 0.0, 4.0]), "look": "nia"},
        },
        acts={
            "nia": [{"kind": "tumble", "f": "@tripped", "f2": "@tripped+6"},
                    {"kind": "expr", "f": "@tripped", "expr": "shock"},
                    {"kind": "sit", "f": "@tripped+12", "ein": 8}],
            "hero": [{"kind": "panicJump", "f": "@jar", "len": 16},
                     {"kind": "expr", "f": "@jar", "expr": "shock"}],
        },
        raw={
            "held": {"nia": [{"f": 0, "item": "fx:lantern"}, {"f": "@tripped+4", "item": None}]},
            "items": [{"item": "lantern", "from": [-14.6, 1.1, 2.2], "land": [-16.2, 0.0, 2.8],
                       "f": "@tripped+4", "dur": 10, "toss": 4}],
            "tags": ["held_beat"],
        },
        **plan_cam("scene-a-lit", [-16.2, 0.0, 5.1], 1.4, [[-15.4,1.0,4.0],[-17.0,1.0,6.2]], avoid=_cast_pts()),
        shot="dutch",
        sub_shots=[{'subject': {'at': [-16.2, 0.0, 5.1], 'h': 1.4}, 'shot': 'dutch', 'size': 'full', 'sizeTo': 'medium'}, {'subject': {'at': [-16.2, 0.0, 5.1], 'h': 1.4}, 'shot': 'dutch', 'size': 'medium', 'sizeTo': 'close'}],
    )

    # 08 the flame dies on his palm — the whole film turns here.
    sb.add_shot(
        "08",
        set_name="scene-a-unlit",
        figs={
            "hero": {"at": [-16.2, 0.0, 3.4], "facing": 22, "look": "hands"},
            "nia": {"at": [-15.4, 0.0, 3.0], "facing": face([-15.4, 0.0, 3.0], [-16.2, 0.0, 3.4]), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "lookHands", "f": 4, "len": 26},
                     {"kind": "expr", "f": 6, "expr": "shock"},
                     {"kind": "headShake", "f": 30}],
            "nia": [{"kind": "expr", "f": 2, "expr": "worried"}, {"kind": "headDrop", "f": 12, "len": 24}],
        },
        raw={
            "held": {"hero": [{"f": 0, "item": "fx:lantern"}, {"f": 14, "item": None}]},
            "bursts": [{"f": 12, "at": [-16.2, 1.0, 3.4], "colors": ["#3a2a1a", "#ffb347", "#12141c"], "n": 18, "speed": 0.7}],
            "veil": [[0, 0.0], [14, 0.5], [70, 0.64]],
        },
        **plan_cam("scene-a-unlit", [-15.8, 0.0, 3.35], 1.3, [[-16.2,1.0,3.4],[-15.4,1.0,3.3]], avoid=_cast_pts()),
        shot="reaction_closeup",
    )

    # ============================================================ 09-11  THE DARK ANSWERS
    # 09 every window in town slams shut and the street goes black.
    sb.add_shot(
        "09",
        set_name="scene-a-unlit",
        figs={
            "hero": {"at": [-16.2, 0.0, 3.4], "facing": face([-16.2, 0.0, 3.4], [-9.0, 1.4, 4.0]), "look": [-9.0, 1.4, 4.0]},
            "nia": {"at": [-15.4, 0.0, 3.0], "facing": face([-15.4, 0.0, 3.0], [-16.2, 0.0, 3.4]), "look": "hero"},
        },
        acts={
            "hero": [{"kind": "expr", "f": 0, "expr": "shock"}, {"kind": "panicJump", "f": 18, "len": 14}],
            "nia": [{"kind": "headGrab", "f": 8, "len": 26}],
        },
        raw={
            "doors": [
                {"at": [-27.5, 0, -2.9], "hinge": "-x", "opens": "+z", "open": [[4, 0.0], [10, 0.0]]},
                {"at": [-22.5, 0, -2.9], "hinge": "-x", "opens": "+z", "open": [[8, 0.0], [14, 0.0]]},
                {"at": [-12.5, 0, 1.1], "hinge": "+x", "opens": "-z", "open": [[6, 0.0], [12, 0.0]]},
            ],
            "veil": [[0, 0.3], [12, 0.78], ["end", 0.82]],
            "tags": ["held_beat"],
        },
        **plan_cam("scene-a-unlit", [-16.2, 0.0, 3.4], 1.35, [[-16.2,1.0,3.4]], avoid=_cast_pts()),
        shot="wide",
    )

    # 10 something copies his voice and asks where he hid his little sister.
    sb.add_shot(
        "10",
        set_name="scene-b-dark",
        figs={
            "hero": {"walk": walk_path([spots["b_hero"], [37.4, 0.0, 6.6]], speed=0.045)["walk"], "look": [34.6, 1.4, 5.0]},
        },
        acts={
            "hero": [{"kind": "talk", "f": 8, "len": 30},
                     {"kind": "doubleTake", "f": 22, "len": 16},
                     {"kind": "expr", "f": 20, "expr": "worried"}],
        },
        raw={
            "held": {"hero": [{"f": 0, "item": "torch"}]},
            "veil": [[0, 0.68], ["end", 0.62]],
            "eyes": [{"mob": "hero", "open": 26, "tease": 10, "color": "#ff3a3a"}],
            "worldMarks": [{"at": [36.2, 2.3, 6.6], "text": "?", "color": "#8b5cf6", "scale": 1.15, "from": 20}],
        },
        **plan_cam("scene-b-dark", [37.4, 0.0, 6.6], 1.35, [[37.4,1.0,6.6]], avoid=_cast_pts()),
        shot="ots_right",
    )

    # 11 he kicks the market gate open and shouts into the square — the first thing he breaks.
    sb.add_shot(
        "11",
        set_name="scene-b-dark",
        figs={
            "hero": {"keys": [
                {"f": 0, "at": [37.4, 0.0, 6.6], "facing": -20},
                {"f": "@kicked", "at": [37.9, 0.0, 7.8], "facing": -8},
                {"f": "end", "at": [38.6, 0.0, 8.4], "facing": -4},
            ]},
        },
        acts={
            "hero": [{"kind": "kick", "f": "@kicked", "len": 8},
                     {"kind": "talk", "f": "@kicked+6", "len": 34},
                     {"kind": "expr", "f": "@kicked", "expr": "angry"}],
        },
        raw={
            "doors": [{"at": [40, 0, 1], "hinge": "-x", "opens": "+z", "open": [["@kicked", 0.0], ["@kicked+8", 1.0]]}],
            "shake": [{"f": "@kicked", "amp": 0.14, "len": 10}],
            "veil": [[0, 0.6], ["end", 0.56]],
        },
        **plan_cam("scene-b-dark", [38.6, 0.0, 8.4], 1.35, [[38.6,1.0,8.4]], avoid=_cast_pts()),
        shot="hero",
    )

    # ============================================================ 12-16  THE BILL
    # 12 the old school bag is open on the porch rail, packed with lies.
    sb.add_shot(
        "12",
        cut=True,
        set_name="scene-b-dark",
        figs={
            "hero": {"walk": walk_path([[34.4, 0.0, 9.0], [35.0, 0.0, 9.4]], speed=0.04)["walk"],
                     "facing": -62, "look": spots["b_bag"]},
        },
        acts={
            "hero": [{"kind": "reach", "f": 6, "len": 30, "target": [36.5, 0.9, 9.6]}],
        },
        raw={
            "items": [{"item": "bread", "from": [36.5, 0.85, 9.6], "land": [36.5, 0.32, 9.6], "f": 10, "toss": 1}],
            "props": [{"id": "bag-lies", "block": "chest", "chest": True, "at": [36.5, 0.0, 9.6]}],
            "veil": [[0, 0.52], ["end", 0.46]],
        },
        **plan_cam("scene-b-dark", [37.2, 0.0, 9.9], 1.0, [[36.5,0.8,9.6],[38.0,1.0,10.2]], avoid=_cast_pts()),
        shot="prop_closeup",
    )

    # 13 there's the bread he stole and blamed on a stray dog — the neighbour names it.
    sb.add_shot(
        "13",
        set_name="scene-b-dark",
        figs={
            "hero": {"at": [35.0, 0.0, 9.4], "facing": face([35.0, 0.0, 9.4], [45.0, 0.0, 9.4]), "look": "neigh1"},
            "neigh1": {"at": [45.0, 0.0, 9.4], "facing": face([45.0, 0.0, 9.4], [38.4, 0.0, 10.2]), "look": "hero"},
        },
        acts={
            "neigh1": [{"kind": "point", "f": 6, "len": 26, "target": [40.9, 0.9, 5.2]}, {"kind": "talk", "f": 4, "len": 30}],
            "hero": [{"kind": "expr", "f": 10, "expr": "worried"}],
        },
        raw={
            "items": [{"item": "bread", "from": [40.9, 0.25, 5.2], "land": [40.9, 0.55, 5.2], "f": 6, "toss": 1}],
            "veil": [[0, 0.5], ["end", 0.44]],
        },
        **plan_cam("scene-b-dark", [41.7, 0.0, 9.8], 1.35, [[38.4,1.0,10.2],[45.0,1.1,9.4]], span=176, avoid=_cast_pts()),
        shot="medium",
    )

    # 14 the dark sweeps that loaf straight off the ground.
    sb.add_shot(
        "14",
        set_name="scene-b-dark",
        figs={
            "hero": {"at": "prev", "facing": face([35.0, 0.0, 9.4], [40.9, 0.9, 5.2]), "look": [40.9, 0.8, 5.2]},
            "neigh1": {"at": "prev", "facing": face([45.0, 0.0, 9.4], [40.9, 0.9, 5.2]), "look": [40.9, 0.8, 5.2]},
        },
        acts={
            "hero": [{"kind": "expr", "f": 4, "expr": "shock"}],
        },
        raw={
            "items": [{"item": "bread", "from": [40.9, 0.35, 5.2], "land": [47.6, 0.1, 4.4], "f": 8, "toss": 1}],
            "ghostTrails": [{"f": 8, "at": [42.6, 0.55, 5.0], "to": [47.4, 0.4, 4.4], "color": "#4b1f8f"}],
            "veil": [[0, 0.5], [8, 0.66], ["end", 0.7]],
            "shake": [{"f": 10, "amp": 0.06, "len": 8}],
        },
        **plan_cam("scene-b-dark", [39.6, 0.0, 7.7], 1.0, [[40.9,0.7,5.2],[38.4,1.0,10.2]], avoid=_cast_pts()),
        shot="prop_closeup",
    )

    # 15 he runs for the golem, and the golem swings at him like a stranger.
    sb.add_shot(
        "15",
        set_name="scene-b-dark",
        figs={
            "hero": {"walk": walk_path([[35.0, 0.0, 9.4], [42.2, 0.0, 6.1]], speed=0.09)["walk"], "look": "golem"},
            "neigh1": {"at": "prev", "facing": face([45.0, 0.0, 9.4], [44.6, 0.0, 3.6]), "look": "golem"},
            "golem": {"at": [44.4, 0.0, 4.2], "facing": face([44.4, 0.0, 4.2], [42.2, 0.0, 6.1]), "look": "hero"},
        },
        acts={
            "golem": [{"kind": "armsUp", "f": 20, "len": 22}, {"kind": "expr", "f": 18, "expr": "angry"}],
            "hero": [{"kind": "headShake", "f": 26, "n": 2}, {"kind": "expr", "f": 22, "expr": "shock"}],
        },
        raw={
            "speedlines": {"keys": [[18, 0.0], [24, 0.7], [38, 0.0]], "dir": "radial", "n": 16},
            "shake": [{"f": 24, "amp": 0.1, "len": 8}],
            "veil": [[0, 0.44], ["end", 0.48]],
        },
        **plan_cam("scene-b-dark", [43.3, 0.0, 5.2], 1.7, [[42.2,1.0,6.1],[44.4,1.6,4.2]], avoid=_cast_pts()),
        shot="over_shoulder",
        sub_shots=[{'subject': {'at': [43.3, 0.0, 5.2], 'h': 1.7}, 'shot': 'over_shoulder', 'size': 'full', 'sizeTo': 'medium'}, {'subject': {'at': [43.3, 0.0, 5.2], 'h': 1.7}, 'shot': 'over_shoulder', 'size': 'medium', 'sizeTo': 'close'}],
    )

    # 16 he slams his own post door: nobody lets the dark inside.
    sb.add_shot(
        "16",
        set_name="scene-b-dark",
        figs={
            "hero": {"at": [42.4, 0.0, 5.9], "facing": face([42.4, 0.0, 5.9], [44.6, 0.0, 3.9]), "look": "golem"},
            "neigh1": {"at": "prev", "facing": face([45.0, 0.0, 9.4], [42.4, 0.0, 5.9]), "look": "hero"},
            "golem": {"at": [44.4, 0.0, 4.2], "facing": face([44.4, 0.0, 4.2], [42.4, 0.0, 5.9]), "look": "hero"},
        },
        acts={
            "golem": [{"kind": "headShake", "f": 10, "n": 3}, {"kind": "expr", "f": 8, "expr": "sad"}],
            "hero": [{"kind": "expr", "f": 14, "expr": "shock"}, {"kind": "talk", "f": 20, "len": 26}],
        },
        raw={
            "doors": [{"at": [45, 0, 1], "hinge": "+x", "opens": "-z", "open": [[18, 0.0], [26, 1.0]]}],
            "shake": [{"f": 26, "amp": 0.12, "len": 8}],
            "veil": [[0, 0.5], ["end", 0.58]],
        },
        **plan_cam("scene-b-dark", [43.5, 0.0, 4.9], 1.4, [[42.4,1.0,5.9],[44.4,1.6,4.2]], avoid=_cast_pts()),
        shot="two_shot",
    )

    # ============================================================ 17-19  THE COURAGE
    # 17 alone in the middle of the square, he finally stops running. Camera parked
    #    BELOW the slum roofline (y<3) and south of the plaza so no wall can eat the lens.
    sb.add_shot(
        "17",
        cut=True,
        set_name="scene-b-dark",
        figs={
            "hero": {"keys": [
                {"f": 0, "at": [45.0, 0.0, 8.2], "facing": 190},
                {"f": "@alone", "at": [44.4, 0.0, 8.6], "facing": 186},
                {"f": "end", "at": [44.4, 0.0, 8.6], "facing": 186},
            ]},
        },
        acts={
            "hero": [{"kind": "sigh", "f": "@alone", "len": 24},
                     {"kind": "expr", "f": "@alone", "expr": "sad"}],
        },
        raw={
            "veil": [[0, 0.42], [20, 0.24], ["end", 0.14]],
        },
        **plan_cam("scene-b-dark", [44.4, 0.0, 8.6], 1.35, [[44.4,1.0,8.6]], avoid=_cast_pts()),
        shot="high_angle",
    )

    # 18 the confession: crouched, small, the camera down at his eyeline.
    sb.add_shot(
        "18",
        set_name="scene-b-dark",
        figs={
            "hero": {"at": [44.0, 0.0, 8.8], "facing": 14, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "crouch", "f": 6, "len": 70},
                     {"kind": "expr", "f": 4, "expr": "sad"},
                     {"kind": "headDrop", "f": 20, "len": 30}],
        },
        raw={
            "veil": [[0, 0.3], ["end", 0.2]],
            "held": {"hero": [{"f": 0, "item": "bread"}]},
            "glints": [{"actor": "hero", "f": 40, "kind": "sad"}],
        },
        **plan_cam("scene-b-dark", [44.0, 0.0, 8.8], 1.0, [[44.0,0.7,8.8]], avoid=_cast_pts()),
        shot="low_angle",
        # "I stole the bread. I lied about my chores. I was scared." is three admissions: hold him
        # small on the low angle for the first two, then cut to his face for the last one. Two
        # real beats instead of one 3.6 s setup, which preflight rejects outright.
        sub_shots=[
            {"subject": {"at": [44.0, 0.0, 8.8], "h": 1.0}, "shot": "high_angle",
             "size": "full", "sizeTo": "medium", "end": 44},
            {"subject": {"at": [44.0, 0.0, 8.8], "h": 1.0}, "shot": "closeup",
             "size": "medium", "sizeTo": "close"},
        ],
    )

    # 19 one small flame way down the street: the whole dark gets a horizon again.
    sb.add_shot(
        "19",
        set_name="scene-b-dark",
        figs={
            "nia": {"walk": walk_path([[57.6, 0.0, 7.2], [54.4, 0.0, 7.6]], speed=0.03)["walk"], "look": "hero"},
            "hero": {"at": [44.0, 0.0, 8.8], "facing": -96, "look": [60.0, 0.9, 7.0]},
        },
        acts={
            "hero": [{"kind": "expr", "f": 2, "expr": "shock"}, {"kind": "lookCam", "f": 30}],
        },
        raw={
            "held": {"nia": [{"f": 0, "item": "fx:torch"}]},
            "veil": [[0, 0.4], ["end", 0.2]],
            "rim": [{"actor": "nia", "color": "#ffb347", "f": 0}],
        },
        **plan_cam("scene-b-dark", [49.0, 0.0, 8.2], 1.6, [[54.4,1.0,7.6]], span=150, frac=0.40, avoid=[]),
        shot="spot_distant",
    )

    # ============================================================ 20-23  THE LIGHT SPREADS
    # 20 the flare: the town lantern takes its light back and the whole square jumps.
    sb.add_shot(
        "20",
        set_name="scene-a-flare",
        figs={
            "nia": {"at": [spots["nia_stand"][0] - 1.4, 0.0, 4.8], "facing": face([spots["nia_stand"][0] - 1.4, 0.0, 4.8], LANT), "look": LANT},
            "hero": {"at": [spots["nia_stand"][0] + 1.6, 0.0, 5.2], "facing": face([spots["nia_stand"][0] + 1.6, 0.0, 5.2], LANT), "look": LANT},
        },
        acts={
            "nia": [{"kind": "armsUp", "f": 8, "len": 26}, {"kind": "reach", "f": 2, "len": 30, "target": [LANT[0], 1.1, LANT[2]]},
                    {"kind": "expr", "f": 8, "expr": "excited"}],
            "hero": [{"kind": "expr", "f": 8, "expr": "happy"}, {"kind": "lookCam", "f": 20}],
        },
        raw={
            "bursts": [{"f": 8, "at": [LANT[0], 2.6, LANT[2]], "colors": ["#ffd36b", "#ffb347", "#ffffff"], "n": 26, "speed": 1.4}],
            "glints": [{"actor": "hero", "f": 14, "kind": "joy"}],
            "cycle": [[0, 0.02], [60, 0.1]],
        },
        **plan_cam("scene-a-flare", [-16.4, 0.0, 4.0], 2.6, [[-18.5,5.3,2.5],[-16.8,1.0,4.8],[-13.8,1.0,5.2]], span=110, avoid=_cast_pts()),
        shot="pull_back",
    )

    # 21 Nia limps out of the lantern's own light: wide, low, the whole plaza lit.
    sb.add_shot(
        "21",
        set_name="scene-c",
        figs={
            "nia": {"walk": walk_path([spots["c_nia"], [117.4, 0.0, 4.7]], speed=0.03)["walk"], "look": "hero"},
            "hero": {"at": spots["c_hero"], "facing": 172, "look": "nia"},
        },
        acts={
            "nia": [{"kind": "expr", "f": 0, "expr": "sad"}],
            "hero": [{"kind": "expr", "f": 20, "expr": "shock"}],
        },
        raw={
            "held": {"nia": [{"f": 0, "item": "fx:torch"}]},
            "glints": [{"actor": "nia", "f": 6, "kind": "tear"}],
        },
        **plan_cam("scene-c", [118.5, 0.0, 4.55], 1.5, [[117.2,1.0,4.5],[119.8,1.0,4.6]], avoid=_cast_pts()),
        shot="medium",
        sub_shots=[{'subject': {'at': [118.5, 0.0, 4.55], 'h': 1.5}, 'shot': 'medium', 'size': 'full', 'sizeTo': 'medium'}, {'subject': {'at': [118.5, 0.0, 4.55], 'h': 1.5}, 'shot': 'medium', 'size': 'medium', 'sizeTo': 'close'}],
    )

    # 22 the lantern flares warm and every door in town bangs open.
    sb.add_shot(
        "22",
        set_name="scene-c",
        figs={
            "nia": {"at": [117.4, 0.0, 4.7], "facing": 150, "look": LANT},
            "hero": {"at": [119.8, 0.0, 5.0], "facing": -30, "look": LANT},
        },
        acts={
            "nia": [{"kind": "point", "f": 8, "len": 26, "target": LANT}],
            "hero": [{"kind": "expr", "f": 4, "expr": "excited"}],
        },
        raw={
            "doors": [{"at": [118, 0, 1], "hinge": "+x", "opens": "-z", "open": [[6, 1.0]]}],
            "bursts": [{"f": 6, "at": [118.5, 3.1, 3.0], "colors": ["#ffe29a", "#ffd36b"], "n": 18, "speed": 1.2}],
            "held": {"nia": [{"f": 0, "item": "fx:torch"}]},
        },
        **plan_cam("scene-c", [118.6, 0.0, 4.0], 2.2, [[117.4,1.0,4.7],[119.8,1.0,5.0]], avoid=_cast_pts()),
        shot="wide",
    )

    # 23 the neighbours spill out with torches of their own — the town answering.
    sb.add_shot(
        "23",
        set_name="scene-c",
        figs={
            "nia": {"at": "prev", "facing": 150, "look": LANT},
            "hero": {"at": "prev", "facing": -30, "look": "golem"},
            "neigh1": {"walk": walk_path([spots["c_crowd1"], [115.2, 0.0, 7.4]], speed=0.05)["walk"], "facing": face([114.0, 0.0, 8.0], [115.2, 0.0, 7.4])},
            "neigh2": {"walk": walk_path([spots["c_crowd2"], [113.4, 0.0, 6.2]], speed=0.055)["walk"], "facing": face([121.0, 0.0, 8.4], [113.4, 0.0, 6.2])},
            "neigh3": {"walk": walk_path([spots["c_crowd3"], [114.4, 0.0, 8.8]], speed=0.05)["walk"], "facing": face([123.4, 0.0, 7.6], [114.4, 0.0, 8.8])},
        },
        acts={
            "neigh1": [{"kind": "wave", "f": 14, "len": 20}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "neigh2": [{"kind": "nod", "f": 16, "n": 2}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "neigh3": [{"kind": "armsUp", "f": 18, "len": 16}, {"kind": "expr", "f": 6, "expr": "excited"}],
        },
        raw={
            "held": {"neigh1": [{"f": 0, "item": "fx:torch"}],
                     "neigh2": [{"f": 0, "item": "fx:torch"}],
                     "neigh3": [{"f": 0, "item": "fx:torch"}]},
            "tags": ["wide"],
        },
        **plan_cam("scene-c", [116.0, 0.0, 7.1], 1.6, [[115.2,1.0,7.4],[113.4,1.0,6.2],[114.4,1.0,8.8]], span=150, margin=0.9, avoid=[]),
        shot="medium",
    )

    # ============================================================ 24-26  THE HEARTH
    # 24 now Nia lights it and he stands beside her: the ritual, restored.
    sb.add_shot(
        "24",
        set_name="scene-c",
        figs={
            "nia": {"at": [117.2, 0.0, 4.4], "facing": 128, "look": [117.9, 3.4, 2.6]},
            "hero": {"at": [119.6, 0.0, 4.4], "facing": -140, "look": "nia"},
            "neigh1": {"at": "prev", "facing": 26, "look": LANT},
            "neigh2": {"at": "prev", "facing": 34, "look": LANT},
            "neigh3": {"at": "prev", "facing": 18, "look": LANT},
        },
        acts={
            "nia": [{"kind": "point", "f": 6, "len": 30, "target": [118.5, 3.4, 2.5]}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "lookCam", "f": 30}],
        },
        raw={
            "held": {"nia": [{"f": 0, "item": "fx:torch"}]},
            "doors": [{"at": [118, 0, 1], "hinge": "+x", "opens": "-z", "open": [[0, 1.0]]}],
        },
        **plan_cam("scene-c", [118.4, 0.0, 4.6], 1.5, [[117.2,1.0,4.4],[119.6,1.0,4.4]], span=95, avoid=_cast_pts()),
        shot="two_shot",
    )

    # 25 she kept the little torch lit the whole time — his eyes on the torch, tight.
    sb.add_shot(
        "25",
        set_name="scene-c",
        figs={
            "nia": {"at": [117.4, 0.0, 4.7], "facing": -82, "look": "hero"},
            "hero": {"at": [119.8, 0.0, 5.0], "facing": 98, "look": "nia"},
            "neigh1": {"at": "prev", "facing": 26, "look": LANT},
            "neigh2": {"at": "prev", "facing": 34, "look": LANT},
            "neigh3": {"at": "prev", "facing": 18, "look": LANT},
        },
        acts={
            "nia": [{"kind": "reach", "f": 4, "len": 34, "target": [119.6, 1.0, 5.0]},
                    {"kind": "expr", "f": 0, "expr": "happy"}, {"kind": "lookCam", "f": 30}],
            "hero": [{"kind": "nod", "f": 8, "n": 3}, {"kind": "expr", "f": 6, "expr": "happy"}],
        },
        raw={
            "held": {"nia": [{"f": 0, "item": "fx:torch"}]},
            "rim": [{"actor": "nia", "color": "#ffd36b", "f": 0}],
        },
        **plan_cam("scene-c", [118.6, 0.0, 4.85], 1.5, [[117.4,1.0,4.7],[119.8,1.0,5.0]], avoid=_cast_pts()),
        shot="two_shot",
    )

    # 26 the CTA: pull back off the lantern and let the lit town fill the last frame.
    sb.add_shot(
        "26",
        set_name="scene-c",
        figs={
            "nia": {"at": "prev", "facing": 146, "look": LANT},
            "hero": {"at": "prev", "facing": -20, "look": LANT},
            "neigh1": {"at": "prev", "facing": 20, "look": LANT},
            "neigh2": {"at": "prev", "facing": -20, "look": LANT},
            "neigh3": {"at": "prev", "facing": 160, "look": LANT},
        },
        acts={
            "nia": [{"kind": "point", "f": 10, "len": 24, "target": LANT}, {"kind": "expr", "f": 0, "expr": "happy"}],
            "hero": [{"kind": "lookCam", "f": 14}, {"kind": "expr", "f": 12, "expr": "happy"}],
            "neigh1": [{"kind": "wave", "f": 16, "len": 20}],
            "neigh2": [{"kind": "nod", "f": 18, "n": 2}],
            "neigh3": [{"kind": "armsUp", "f": 20, "len": 16}],
        },
        raw={
            "held": {"nia": [{"f": 0, "item": "fx:torch"}],
                     "neigh1": [{"f": 0, "item": "fx:torch"}],
                     "neigh2": [{"f": 0, "item": "fx:torch"}],
                     "neigh3": [{"f": 0, "item": "fx:torch"}]},
            "endToast": {"f": 20, "text": "Subscribed"},
            "tags": ["wide"],
        },
        **plan_cam("scene-c", [118.6, 0.0, 4.9], 1.6, [[117.4,1.0,4.7],[119.8,1.0,5.0]], span=100, avoid=_cast_pts()),
        shot="establishing",
        sub_shots=[{'subject': {'at': [118.6, 0.0, 4.9], 'h': 1.6}, 'shot': 'establishing', 'size': 'full', 'sizeTo': 'medium'}, {'subject': {'at': [118.6, 0.0, 4.9], 'h': 1.6}, 'shot': 'establishing', 'size': 'medium', 'sizeTo': 'close'}],
    )

    sb.write(proj_dir)


if __name__ == "__main__":
    main()
