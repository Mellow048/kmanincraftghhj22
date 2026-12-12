#!/usr/bin/env python3
"""
`InThisTownTheMineTakesPeople`: 57 lines, 107.8 s, one street travelled by one camera.

  day      01-07 kitchen + plaza   08 the lane at sunrise   11-12 the door (a memory)   13-15 the bakery
           17 the mine by day      55-57 the kitchen again
  night    09-10 the cellar   16 the nailing   18-19 the kitchen   20-24 the boards   25-27 packing
           28-33 the lid comes off
  cave     34-47 down there
  sunrise  48-54 around the hole

Three hard cuts, where the story jumps: into the tunnel (34), out to the sunrise (48), the next morning (55).
Every other shot change is a glide. Inside one light the characters who are not in the new picture are kept
where they stood (hidden), so nobody pops off screen on a same-street glide (safecraft's same-set guard); a
character who has to be somewhere else is shown where they were for the first frames, then moved while hidden.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from mcshort import cam_director  # noqa: E402  (the preset table, to echo the previous shot's end framing)

CAST = {
    "kid": {"mob": "player", "skin": "wide/itt_kid", "h": 1.35, "scale": 0.75},
    "bro": {"mob": "player", "skin": "wide/itt_red", "h": 1.7, "scale": 0.94},
    "mom": {"mob": "player", "skin": "wide/server_mom", "h": 1.8},
    "baker": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "eld1": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "eld2": {"mob": "villager", "overlays": ["type/plains", "profession/butcher"], "h": 1.95},
    "npc1": {"mob": "villager", "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "npc2": {"mob": "villager", "overlays": ["type/plains", "profession/librarian"], "h": 1.95},
    "z1": {"mob": "zombie", "h": 1.95},
    "z2": {"mob": "zombie", "h": 1.95},
}

DAY, NIGHT, CAVE, CAVE_OPEN, SUN = "town-day", "town-night", "town-cave", "town-cave-open", "town-sunrise"

# the kitchen: the table is x -17..-14 at z 2; the family stands north of it, facing the lane, and the work
# counter is a stride behind them. Places, west to east: the kid, Mom, the brother's.
KID_P, MOM_P, BRO_P = [-15.9, 0.0, 1.62], [-15.0, 0.0, 1.72], [-14.0, 0.0, 1.7]
PLATE_A, PLATE_B = [-15.9, 0.53, 2.4], [-14.0, 0.53, 2.4]              # on the half-height table
PLATE_ROT = [-0.9, 0.0, 0.0]                  # a bowl sprite tipped back, so it reads as a plate from the lane
MOM_COUNTER = [-14.9, 0.0, 0.45]
KID_BED = [-5.5, 0.0, 2.5]                    # packing: at the foot of his bed, where his brother's things are
KID_DOOR_IN = [-3.5, 0.0, 2.4]                # just inside his door
BAKER, KID_BAKERY = [2.6, 0.0, 1.9], [1.4, 0.0, 4.7]
CAKE_CELL = [3.0, 1.0, 3.0]
CAKE_TOP = [3.5, 1.0, 3.5]                    # the top of the bakery counter, where the cake is set down


def act(kind: str, f=0, **kw):
    d = {"kind": kind, "f": f}
    d.update(kw)
    return d


def expr(e: str, f=0, n=999):
    return act("expr", f, expr=e, len=n)


def at(p, facing=0, **kw):
    d = {"at": list(p), "facing": facing}
    d.update(kw)
    return d


_PROJ = Path(__file__).resolve().parents[1]
_WORDS = json.loads((_PROJ / "audio" / "words.json").read_text(encoding="utf-8"))
_SHOTS = {s["id"]: s for s in json.loads((_PROJ / "anim" / "shots.json").read_text(encoding="utf-8"))["shots"]}


def wf(sid: str, word: str, nth: int = 1) -> int:
    """the frame of a spoken word inside its shot. Most keys take the anchor itself ("@word"); a walk's frames
    and a wave's per-cell frames have to be numbers, so they go through here."""
    import re

    norm = lambda w: re.sub(r"[^a-z]", "", w.lower())  # noqa: E731
    a = _SHOTS[sid]["a"]
    b = _SHOTS[sid]["b"]
    hits = [round(w["s"] * 30) - a for w in _WORDS if norm(w["w"]) == norm(word) and a <= round(w["s"] * 30) < b]
    if len(hits) < nth:
        raise SystemExit(f"shot {sid}: word '{word}' #{nth} not found in words.json")
    return hits[nth - 1]


def main() -> None:
    proj_dir = Path(__file__).resolve().parents[1]
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    BOARDS, LAMPS, TUN = spots["boards"], spots["lamps"], spots["tunnel"]
    LAST_LAMP = TUN["last_lamp"]
    sb = ShotBuilder("in-this-town", cast=CAST, default_set=DAY)

    def never(w):
        """a wave scheduled past the last frame: its cells keep their `from` state for the whole shot"""
        w["f0"], w["f1"] = 9990, 9999
        return w

    NO_BOARDS = never({"from": "air", "to": "base", "cells": [list(c) for c in BOARDS]})     # before the nailing
    ALL_OFF = {"from": "base", "to": "air", "cells": [list(c) for c in BOARDS], "f0": -20, "f1": -10, "style": "cut"}   # after the prying
    PIT_DARK = never({"from": "base", "to": "air", "cells": [list(c) for c in LAMPS]})       # the shaft off camera

    def lamps(n, f0=-20, f1=-10, style="cut"):
        """the first n of the brother's lamps are out (they are listed in going-out order)"""
        return {"from": "base", "to": "air", "cells": [list(c) for c in LAMPS[:n]], "f0": f0, "f1": f1, "style": style}

    def plate(pid, p, show=0, hide=None):
        keys = []
        if show != 0:                                  # not there at the start: shown on this frame (or word)
            keys.append({"f": 0, "at": list(p), "rot": PLATE_ROT, "hidden": True})
        keys.append({"f": show, "at": list(p), "rot": PLATE_ROT})
        if hide is not None:
            keys.append({"f": hide, "at": list(p), "rot": PLATE_ROT, "hidden": True})
        return pid, keys

    def hop(p0, p1, facing0, facing1, hide=2, gait0=None, gait1=None, more=()):
        """somewhere else this shot: in the old picture until the frame before the cut (head=3), there on the cut frame"""
        k = [{"f": 0, "at": list(p0), "facing": facing0, **({"gait": gait0} if gait0 else {})},
             {"f": hide, "at": list(p0), "facing": facing0, "hidden": True},
             {"f": hide + 1, "at": list(p1), "facing": facing1, **({"gait": gait1} if gait1 else {})}]
        return k + list(more)

    LAST: dict[str, list] = {}
    NIGHT_SKY = {"moon": [-26, 18, -30], "stars": 30}
    CAVE_AIR = {"density": 0.03}
    SUN_LIGHT = {"rim": {"from": [-9, 4, 2], "color": "#ffb070", "i": 1.2}, "sky": {"stars": 10}}
    PACK = [{"id": "pick", "item": "iron_pickaxe", "heldBy": "kid"}, {"id": "lantern-kid", "item": "lantern", "heldBy": "kid"}]
    CAKE = {"id": "cake-kid", "item": "cake", "heldBy": "kid"}

    CUR = [DAY]      # the sky stays as last set until a shot changes it (a cut or a set swap)
    PREV: dict = {}  # the previous shot's last camera setup: what the next shot holds before it cut
    FEND: dict = {}  # the facing each figure of the previous shot ended ons
    CAM_KEYS = (("azimuth", "azimuth"), ("azimuth_to", "azimuthTo"), ("elevation", "elevation"), ("elevation_to", "elevationTo"),
                ("fov", "fov"), ("fov_to", "fovTo"), ("min_d", "min_d"), ("headroom", "headroom"))

    def add(sid, *, set_name=None, cut=False, figs=None, acts=None, tags=(), raw=None, head=0, cam_overrides=None, **kw):
        """sb.add_shot + the same-street carry + two ways of arriving in a shot.
        Default: the camera glides out of the previous picture. `head=N`: the previous picture holds for N frames,
        then a clean cut to this shot's own framing (for a change of place that no glide could sell)."""
        if set_name is None:
            set_name = CUR[0]
        CUR[0] = set_name
        figs, acts, raw = dict(figs or {}), dict(acts or {}), dict(raw or {})
        tags = list(raw.get("tags", [])) + list(tags)
        if sb.shots and not cut and set_name == sb._prev_set:
            for fid in sorted(sb._prev_figs - set(figs)):
                figs[fid] = {"keys": [{"f": 0, "at": list(LAST[fid]), "facing": 0, "hidden": True}]}
                tags.append(f"ignore:{fid}")
        if head:
            # the hold frames are still the previous picture: nobody in this shot is on screen yet
            for fid in figs:
                tags.append(f"ignore:{fid}@0-{head}")
            for it in (kw.get("compose") or {}).get("see") or []:
                if (it.get("f") or [0])[0] == 0:
                    it["f"] = [head, it["f"][1]]
        raw["tags"] = tags
        if not acts:
            acts = {next(iter(figs)): [expr("neutral")]}

        co = dict(cam_overrides or {})
        parts = [dict(p) for p in co.get("shots", [])]
        base = {"shot": kw.get("shot", "three_quarter"), "subject": kw.get("subject") or next(iter(figs))}
        for a, b in CAM_KEYS:
            if a in kw:
                base[b] = kw[a]
        if "size" in kw:                               # a framing size is a director part field, not a shot field
            sz, sz1 = kw.pop("size"), kw.pop("size_to", kw.pop("sizeTo", None))
            if not parts:
                parts = [dict(base)]
            for p in parts:
                p.setdefault("size", sz)
                p.setdefault("sizeTo", sz1 or sz)
        if head:
            if not PREV:
                raise SystemExit(f"shot {sid}: head= needs a previous shot")
            real = parts or [dict(base)]
            real[0] = {**real[0], "start": head, "move": "cut"}
            # the hold part blends toward its target over 9 s, so for three frames it is the previous pose exactly
            parts = [{**PREV["part"], "start": 0, "end": head, "move": "hold", "blend": 9.0, "ease": "linear"}] + real
        for p in parts:
            for a, b in (("azimuth", "azimuthTo"), ("elevation", "elevationTo"), ("fov", "fovTo")):   # a part ends where it says
                if a in p and b not in p:
                    p[b] = p[a]
            if "size" in p and "sizeTo" not in p:
                p["sizeTo"] = p["size"]
        if parts:
            co["shots"] = parts
            kw["cam_overrides"] = co
        if not cut and sb.shots:
            kw.setdefault("blend", 0.45)
        sb.add_shot(sid, set_name=set_name, cut=cut, figs=figs, acts=acts, raw=raw, **kw)
        LAST.update(sb._prev_end_pos)
        last = {k: v for k, v in (parts[-1] if parts else base).items() if k not in ("start", "end", "move")}
        end = cam_director._expand_spec(last, None, camera_style="in-this-town")
        subj, az1 = end["subject"], end["az1"]
        if isinstance(subj, str) and subj.replace("face:", "") in LAST:    # anchored where that person stood at the end
            fid = subj.replace("face:", "")
            subj = {"at": list(LAST[fid]), "h": CAST[fid]["h"] * (0.55 if subj.startswith("face:") else 1.0), "facing": 0, "min_d": 1.6}
            az1 -= FEND.get(fid, 0.0)
        PREV["part"] = {"shot": last.get("shot", "three_quarter"), "subject": subj, "move": "hold", "azimuth": az1,
                        "elevation": end["el1"], "fov": end["fov1"], "size": end["size1"], "headroom": end["headroom"],
                        **({"min_d": last["min_d"]} if "min_d" in last else {})}
        for fid, fs in figs.items():               # the facing each figure ends on
            for k in reversed(fs.get("keys") or [{"facing": fs.get("facing", 0.0)}]):
                if "facing" in k:
                    FEND[fid] = float(k["facing"])
                    break

    # =========================================================================
    # MORNING: two plates (01-07)
    # =========================================================================

    # 01 (2.43s): "In this town, the mine takes people, and everyone forgets them."
    MINE_LID = {"at": [18.5, 0.0, 1.5], "h": 2.0, "facing": 0, "min_d": 7.0}      # the nailed mouth, from above the lane
    add("01", shot="three_quarter", subject="kid", fov=50, min_d=2.6, headroom=0.17,
        card="Hook: the kid big at his place, facing the lens. On the word 'mine', one flash of the nailed mouth of the mine. "
             "Back to him: behind him Mom holds a plate she cannot explain, and her head goes down",
        figs={"kid": at(KID_P, -8, look="cam"), "mom": at(MOM_COUNTER, 30, look=[-14.9, 1.1, 0.8])},
        acts={"kid": [expr("sad"), act("sigh", "@town", len=30)],
              "mom": [expr("neutral"), act("headDrop", "@everyone", len=50)]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}, {"id": "bowl-mom", "item": "bowl", "heldBy": "mom"}],
        raw={"waves": [NO_BOARDS, PIT_DARK], "props": dict([plate("plate-a", PLATE_A)])},
        compose={"see": [{"id": "kid", "f": [0, "@mine - 3"]}, {"at": [18.5, 0.2, 1.5], "f": ["@mine - 3", "@and + 2"]},
                         {"id": "kid", "f": ["@and + 2", "end"]}], "open": True},
        cam_overrides={"shots": [
            {"shot": "three_quarter", "subject": "kid", "start": 0, "end": "@mine - 3", "azimuth": 8, "azimuthTo": 14, "elevation": 4, "elevationTo": 6, "fov": 50, "min_d": 2.6, "headroom": 0.17},
            {"shot": "high_angle", "subject": MINE_LID, "start": "@mine - 3", "move": "cut", "azimuth": 29, "azimuthTo": 22, "elevation": 27, "elevationTo": 24, "fov": 50, "fovTo": 50},
            {"shot": "three_quarter", "subject": "kid", "start": "@and + 2", "move": "cut", "azimuth": 10, "azimuthTo": 20, "elevation": 5, "elevationTo": 10, "fov": 50, "min_d": 2.6, "headroom": 0.17},
        ]})

    # 02 (1.87s): "That morning, Mom set out two plates."
    add("02", shot="medium", subject="mom", fov=44, elevation=10, azimuth=-14, azimuth_to=12, min_d=3.0,
        card="That morning: Mom steps to the table and sets a plate at each place",
        figs={"mom": {"walk": {"via": [[-14.7, 0.0, 1.2], [-15.1, 0.0, 1.75]], "frames": [0, 14]}, "facing": 0, "look": [PLATE_A[0], 1.1, PLATE_A[2]]},
              "kid": at(KID_P, 10, look="mom")},
        acts={"mom": [expr("neutral"), act("place", 18, target=[PLATE_A[0], 0.62, PLATE_A[2]], len=10),
                      act("place", "@two", target=[PLATE_B[0], 0.62, PLATE_B[2]], len=10)],
              "kid": [expr("neutral")]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}, {"id": "plate-b", "item": "bowl", "at": PLATE_B},
               {"id": "bowl-mom", "item": "bowl", "heldBy": "mom"}],
        raw={"waves": [NO_BOARDS, PIT_DARK],
             "props": dict([plate("plate-a", PLATE_A, show=20), plate("plate-b", PLATE_B, show="@two + 2")]),
             "held": {"mom": [{"f": 0, "item": "bowl-mom"}, {"f": "@two + 2", "item": None}]}},
        compose={"see": [{"id": "mom", "f": [0, "end"]}], "open": False})

    # 03 (2.07s): "She stared at the extra one for a long time."
    add("03", shot="prop_closeup", subject={"at": [-14.0, 0.85, 2.4], "h": 0.5, "facing": 0, "min_d": 2.2}, fov=40,
        card="The extra plate, then Mom's blank face above it",
        figs={"mom": at(MOM_P, 25, look=[PLATE_B[0], 1.1, PLATE_B[2]]), "kid": at(KID_P, 10, look=[PLATE_B[0], 1.1, PLATE_B[2]])},
        acts={"mom": [expr("neutral"), act("headDrop", "@extra", len=50)], "kid": [expr("sad")]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}, {"id": "plate-b", "item": "bowl", "at": PLATE_B}],
        raw={"waves": [NO_BOARDS, PIT_DARK], "props": dict([plate("plate-a", PLATE_A), plate("plate-b", PLATE_B)])},
        compose={"see": [{"id": "mom", "f": ["@extra", "end"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "prop_closeup", "subject": {"at": [-14.0, 0.9, 2.4], "h": 0.5, "facing": 0, "min_d": 2.2}, "start": 0, "end": "@extra", "azimuth": 10, "azimuthTo": -4, "elevation": 26, "fov": 40},
            {"shot": "reaction_closeup", "move": "cut", "subject": "face:mom", "start": "@extra", "azimuth": 14, "azimuthTo": 2, "elevation": 10, "fov": 40, "fovTo": 36},
        ]})

    # 04 (1.20s): "Then she put it away."
    add("04", shot="medium", subject="mom", fov=42, elevation=8, azimuth=10, azimuth_to=-8, min_d=2.9,
        card="Mom lifts the extra plate and holds it against her",
        figs={"mom": at(MOM_P, 25, look=[PLATE_B[0], 1.1, PLATE_B[2]]), "kid": at(KID_P, 10, look=[PLATE_B[0], 1.1, PLATE_B[2]])},
        acts={"mom": [expr("neutral"), act("reach", "@put - 6", target=[PLATE_B[0], 1.2, PLATE_B[2]], len=8),
                      act("lift", "@put + 6", len=30)], "kid": [expr("sad")]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}, {"id": "plate-b", "item": "bowl", "at": PLATE_B},
               {"id": "bowl-away", "item": "bowl", "heldBy": "mom"}],
        raw={"waves": [NO_BOARDS, PIT_DARK],
             "props": dict([plate("plate-a", PLATE_A), plate("plate-b", PLATE_B, hide="@put - 2")]),
             "items": [{"item": "bowl", "from": [PLATE_B[0], 0.75, PLATE_B[2]], "land": list(PLATE_B), "f": "@put - 2", "toss": 1,
                        "pickup": {"f": "@put", "by": "mom", "len": 5, "height": 1.3}}],
             "held": {"mom": [{"f": 0, "item": None}, {"f": "@put + 3", "item": "bowl-away"}]}},
        compose={"see": [{"id": "mom", "f": [0, "end"]}], "open": False})

    # 05 (2.03s): "Twelve days ago, the mine took my brother."
    add("05", shot="closeup", subject="kid", fov=42, azimuth=-10, azimuth_to=8, elevation=3, min_d=2.2,
        card="The kid at his plate, then the mine by day: his brother on the ladder, going down",
        figs={"kid": at(KID_P, -6, look="cam"), "mom": at(MOM_P, 0),
              "bro": {"keys": [{"f": 0, "at": [18.5, 0.0, 2.5], "facing": 180}, {"f": "@took", "at": [18.5, 0.0, 2.5], "facing": 180},
                               {"f": "end", "at": [18.5, -2.6, 2.5], "facing": 180, "hidden": True}]}},
        acts={"kid": [expr("sad"), act("headDrop", "@days", len=40)],
              "bro": [act("climb", "@took", target=[18.5, 0.4, 3.0], len=50, every=4, height=0)], "mom": [expr("neutral")]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}],
        raw={"waves": [NO_BOARDS], "props": dict([plate("plate-a", PLATE_A)]), "tags": ["airborne:bro@0-end", "ignore:kid@30-60"]},
        compose={"see": [{"id": "kid", "f": [10, "@mine"]}, {"id": "bro", "f": ["@mine + 4", "end-10"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "closeup", "subject": "kid", "start": 0, "end": "@mine", "azimuth": -10, "azimuthTo": 8, "elevation": 3, "fov": 42, "fovTo": 38},
            {"shot": "high_angle", "move": "cut", "subject": {"at": [18.5, -1.6, 2.5], "h": 3.2, "facing": 0, "min_d": 4.4}, "start": "@mine", "azimuth": 180, "azimuthTo": 172, "elevation": 26, "elevationTo": 32, "fov": 46, "fovTo": 42},
        ]})

    # 06 (2.63s): "Mom didn't remember him. Nobody in town did."
    add("06", head=3, shot="face_closeup", subject="face:mom", fov=40, azimuth=10, azimuth_to=-6,
        card="Mom's blank face, one small shake of the head; then two neighbours shaking theirs",
        figs={"mom": at(MOM_P, 20, look="cam"), "kid": at(KID_P, 0, look="mom"),
              "eld1": at([8.6, 0.0, 2.2], 12, look="cam"), "npc1": at([9.6, 0.0, 0.4], -20, look="cam")},
        acts={"mom": [expr("neutral"), act("headShake", "@remember", n=1, amt=16, len=26), act("lookCam", "@him", len=40)],
              "kid": [expr("sad")],
              "eld1": [expr("neutral"), act("headShake", "@town", n=2, amt=26, len=36), act("shrug", "end-22", len=22)],
              "npc1": [expr("neutral"), act("headShake", "@did", n=2, amt=26, len=30)]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}],
        raw={"waves": [NO_BOARDS], "props": dict([plate("plate-a", PLATE_A)])},
        compose={"see": [{"id": "mom", "f": [0, "@town - 6"]}, {"id": "eld1", "f": ["@town", "end"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "face_closeup", "subject": "face:mom", "start": 0, "end": "@town - 6", "azimuth": 10, "azimuthTo": -6, "fov": 40, "fovTo": 36},
            {"shot": "two_shot", "move": "cut", "subject": {"targets": ["eld1", "npc1"], "facing": 0, "pad": 0.5, "min_d": 4.4}, "start": "@town - 6", "azimuth": 8, "azimuthTo": -6, "elevation": 9, "fov": 44},
        ]})

    # 07 (1.93s): "The grown ups said forgetting kept us from being sad."
    add("07", shot="medium", subject="eld1", fov=44, azimuth=-16, azimuth_to=-24, elevation=6, min_d=2.9,
        card="The farmer explains with a shrug; the cleric nods behind him",
        figs={"eld1": at([8.6, 0.0, 2.2], 8, look="cam"), "npc1": at([9.6, 0.0, 0.4], -16, look="cam")},
        acts={"eld1": [expr("neutral"), act("talk", 0, len=34), act("shrug", "@forgetting", len=30)],
              "npc1": [expr("neutral"), act("nod", "@said", n=2, len=26)]},
        raw={"waves": [NO_BOARDS]},
        compose={"see": [{"id": "eld1", "f": [0, "end"]}], "open": False})

    # =========================================================================
    # THE RULE, THE CELLAR, THE MEMORY, THE CAKE (08-15)
    # =========================================================================

    # 08 (2.40s): "The forgetting comes in with the sun, on the first morning."
    add("08", head=3, set_name=SUN, shot="lead_front", subject="baker", fov=50, azimuth=-44, azimuth_to=-30, elevation=4, elevation_to=6, headroom=0.24,
        card="Sunrise on the lane: the baker walks to work toward the sun, two neighbours just behind; when the light reaches them their heads drop",
        figs={"baker": {"walk": {"via": [[0.6, 0.0, 6.1], [2.8, 0.0, 6.1]], "frames": [0, wf("08", "sun")]}, "facing": -90, "look": "cam"},
              "eld1": {"walk": {"via": [[-0.3, 0.0, 6.5], [1.9, 0.0, 6.5]], "frames": [0, wf("08", "sun")]}, "facing": -90, "look": "cam"},
              "npc1": {"walk": {"via": [[-1.0, 0.0, 5.5], [1.2, 0.0, 5.5]], "frames": [0, wf("08", "sun")]}, "facing": -90, "look": "cam"}},
        acts={w: [expr("neutral"), act("headDrop", "@sun", len=60)] for w in ("eld1", "baker", "npc1")},
        raw={"waves": [NO_BOARDS, PIT_DARK], **SUN_LIGHT},
        compose={"see": [{"id": "baker", "f": [0, "end"]}], "open": False})

    # 09 (2.53s): "That night I was asleep in the cellar, where it couldn't reach me."
    add("09", head=3, set_name=NIGHT, shot="three_quarter", subject={"at": [-9.5, 1.0, 0.6], "h": 1.4, "facing": 0, "min_d": 2.8},
        fov=46, azimuth=-26, azimuth_to=-14, elevation=4, blend=0.3,
        card="Night. The kid asleep sitting on the hay in the stone cellar, one lantern over him",
        figs={"kid": at([-9.5, 1.0, 0.6], 0, look="cam")},
        acts={"kid": [act("sit", 0, len=999), act("headDrop", 0, len=999), expr("neutral"), act("sigh", 18, len=26), act("sigh", 50, len=24)]},
        raw={"waves": [PIT_DARK], "sky": NIGHT_SKY, "tags": ["lead:kid"]},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 10 (1.77s): "So I was the only one who still remembered him."
    add("10", set_name=NIGHT, shot="closeup", subject={"at": [-9.5, 1.25, 0.6], "h": 1.15, "facing": 0, "min_d": 2.4}, fov=40, azimuth=10, azimuth_to=-8, elevation=0,
        card="He wakes: his head comes up and he looks straight down the lens",
        figs={"kid": at([-9.5, 1.0, 0.6], 0, look="cam")},
        acts={"kid": [act("sit", 0, len=999), expr("sad"), act("lookCam", "@only", len=999)]},
        raw={"waves": [PIT_DARK], "sky": NIGHT_SKY, "tags": ["lead:kid"]},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 11 (2.23s): "He used to knock three times on my door every morning."
    BRO_DOOR = [-3.5, 0.0, 4.4]
    add("11", head=3, set_name=DAY, shot="medium", subject="bro", fov=42, azimuth=90, azimuth_to=84, elevation=5, min_d=3.0, blend=0.4,
        card="A memory, in a soft glow: his brother at the door in profile, knocking three times",
        figs={"bro": at(BRO_DOOR, 180, look=[-3.5, 1.3, 3.6]), "kid": {"keys": [{"f": 0, "at": KID_DOOR_IN, "facing": 0, "hidden": True}]}},
        acts={"bro": [expr("happy"), act("knock", "@knock", target=[-3.6, 1.45, 3.6], n=3, every=7, len=30)], "kid": [expr("neutral")]},
        raw={"waves": [NO_BOARDS, PIT_DARK], "dream": [[0, 0.8]], "tags": ["ignore:kid"]},
        compose={"see": [{"id": "bro", "f": [0, "end"]}], "open": False})

    # 12 (1.30s): "I always yelled at him to stop."
    KID_OUT = [-3.45, 0.0, 3.95]          # on the doorstep, clear of the door's own block
    add("12", head=3, shot="closeup", subject={"at": KID_OUT, "h": 1.35, "facing": 0, "min_d": 2.6}, fov=44, azimuth=55, azimuth_to=45, elevation=-5, size="medium",
        card="From the lane, low: the door flies open and the kid storms out on the doorstep and yells at his brother",
        figs={"kid": {"keys": [{"f": 0, "at": [-3.5, 0.0, 2.5], "facing": 0}, {"f": 6, "at": [-3.5, 0.0, 2.5], "facing": 0},
                               {"f": 14, "at": KID_OUT, "facing": 60, "gait": "run"},
                               {"f": "end", "at": KID_OUT, "facing": 60, "look": [-5.2, 1.4, 4.8]}]}},
        acts={"kid": [expr("angry"), act("pump", "@yelled", n=2, every=10, len=22), act("point", "@stop", target=[-5.2, 1.4, 4.6], len=14)]},
        raw={"waves": [NO_BOARDS, PIT_DARK], "dream": [[0, 0.8]], "tags": ["lead:kid", "ignore:kid@0-10"],
             "doors": [{"at": [-4, 0, 3], "hinge": "-x", "opens": "-z", "open": [[0, 0], [6, 1]], "swing": 100}]},
        compose={"see": [{"id": "kid", "f": [11, "end"]}], "open": False})

    # 13 (2.27s): "The baker made a cake and couldn't say who it was for."
    add("13", head=3, shot="medium", subject="baker", fov=46, azimuth=-12, azimuth_to=10, elevation=8, min_d=2.8,
        card="The baker sets a cake on her counter and cannot say who it is for",
        figs={"baker": at(BAKER, 0, look="cam"),
              "kid": {"keys": hop(KID_OUT, KID_BAKERY, 60, 180, 2, more=[{"f": "end", "at": KID_BAKERY, "facing": 180, "look": [CAKE_CELL[0] + 0.5, 1.0, CAKE_CELL[2] + 0.5]}])}},
        acts={"baker": [expr("neutral"), act("place", "@cake - 4", target=[CAKE_CELL[0] + 0.5, 1.15, CAKE_CELL[2]], len=10),
                        act("headGrab", "@couldn't", len=30), act("shrug", "end-20", len=20)],
              "kid": [expr("neutral")]},
        raw={"waves": [NO_BOARDS, PIT_DARK],
             "items": [{"item": "cake", "from": [BAKER[0], 1.25, 2.5], "land": CAKE_TOP, "f": "@cake - 10", "toss": 8, "arc": 0.3}]},
        compose={"see": [{"id": "baker", "f": [0, "end"]}], "open": False})

    # 14 (1.23s): "So she gave it to me."
    add("14", shot="two_shot", subject={"targets": ["baker", "kid"], "facing": 0, "pad": 0.3, "min_d": 3.4}, fov=46, azimuth=22, azimuth_to=10, elevation=8,
        card="She hands the cake across the counter",
        figs={"baker": at(BAKER, 0, look="kid"),
              "kid": {"walk": {"via": [KID_BAKERY, [1.9, 0.0, 4.3]], "frames": [0, 10]}, "facing": 180, "look": "baker"}},
        acts={"baker": [expr("neutral"), act("reach", "@gave - 5", target=[2.4, 1.3, 3.2], len=12)],
              "kid": [expr("neutral"), act("reach", "@gave - 3", target=[3.0, 1.25, 3.6], len=10)]},
        props=[CAKE],
        raw={"waves": [NO_BOARDS, PIT_DARK],
             "items": [{"item": "cake", "from": CAKE_TOP, "land": CAKE_TOP, "f": 0, "toss": 1,
                        "pickup": {"f": "@gave", "by": "kid", "len": 5, "height": 1.0}}],
             "held": {"kid": [{"f": 0, "item": None}, {"f": "@gave + 4", "item": "cake-kid"}]}},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 15 (0.90s): "It was his birthday."
    add("15", shot="closeup", subject="kid", fov=40, azimuth=-10, azimuth_to=8, elevation=6, min_d=2.1,
        card="The kid turns to the lens with the cake in his hands",
        figs={"kid": at([1.9, 0.0, 4.3], 14, look="cam"), "baker": at(BAKER, 0)},
        acts={"kid": [expr("sad"), act("lift", 0, len=40)], "baker": [expr("neutral")]},
        props=[CAKE],
        raw={"waves": [NO_BOARDS, PIT_DARK]},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # =========================================================================
    # NIGHT: the nailing, the boards, the countdown (16-24)
    # =========================================================================

    EL_W, EL_E = [17.8, 0.0, 3.45], [19.2, 0.0, 3.45]                      # at the two south boards
    NPC_S, KID_WATCH = [20.9, 0.0, 4.6], [16.1, 0.0, 4.7]
    LID = {"at": [18.5, 0.0, 1.5], "h": 2.4, "facing": 0, "min_d": 6.6}       # the mouth, seen through the headframe

    # 16 (2.33s): "That same night, the grown ups nailed the mine gate shut."
    add("16", set_name=NIGHT, head=3, shot="high_angle", subject=LID, fov=54, azimuth=2, azimuth_to=-2, elevation=20, elevation_to=17,
        card="Night. Through the south opening of the headframe: two grown-ups hammer the last two boards over the mouth, "
             "a third watches with his arms crossed, the kid from the lane",
        figs={"eld1": at(EL_W, 180, look=[17.6, 0.4, 2.6]), "eld2": at(EL_E, 180, look=[19.4, 0.4, 2.6]),
              "npc1": at(NPC_S, 150, look=[18.5, 0.2, 1.5]), "kid": at(KID_WATCH, -25, look=[18.5, 0.2, 1.5])},
        acts={"eld1": [expr("neutral"), act("punch", 10, target=[17.6, 0.4, 2.6], len=10)],
              "eld2": [expr("neutral"), act("punch", 18, target=[19.4, 0.4, 2.6], len=10)],
              "npc1": [expr("worried"), act("armsCrossed", 0, len=999)],
              "kid": [expr("worried")]},
        raw={"waves": [PIT_DARK, {"from": "air", "to": "base", "cells": [[17, 0, 2, 14], [19, 0, 2, 24]]}],
             "sky": NIGHT_SKY, "tags": ["lead:eld1"]},
        compose={"see": [{"id": "eld1", "f": [0, "end"]}, {"id": "eld2", "f": [0, "end"]}], "open": False})

    # 17 (1.60s): "By morning, they were asking who had done it."
    add("17", set_name=DAY, head=3, shot="high_angle", subject=LID, fov=54, azimuth=-2, azimuth_to=2, elevation=17, elevation_to=19,
        card="The same frame in daylight: the same three grown-ups stare at the boards they nailed, baffled. The kid says nothing",
        figs={"eld1": at(EL_W, 180, look=[17.5, 0.3, 2.6]), "eld2": at(EL_E, 180, look=[19.5, 0.3, 2.6]),
              "npc1": at(NPC_S, 150, look=[18.5, 0.2, 1.5]), "kid": at(KID_WATCH, -25, look=[18.5, 0.2, 1.5])},
        acts={"eld1": [expr("shock"), act("headGrab", "@asking", len=30), act("shrug", "end-18", len=18)],
              "eld2": [expr("shock"), act("point", "@who", target=[18.5, 0.3, 1.5], len=24), act("headShake", "end-18", n=1, amt=24, len=18)],
              "npc1": [expr("shock"), act("shrug", "@asking + 8", len=30)],
              "kid": [expr("neutral"), act("lookCam", "@done", len=999)]},
        raw={"waves": [PIT_DARK], "tags": ["lead:eld1"]},
        compose={"see": [{"id": "eld1", "f": [0, "@who + 8"]}, {"id": "kid", "f": ["@done - 4", "end"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "high_angle", "subject": LID, "start": 0, "end": "@done - 4", "azimuth": -2, "azimuthTo": 2, "elevation": 17, "elevationTo": 19, "fov": 54},
            {"shot": "closeup", "move": "cut", "subject": "kid", "start": "@done - 4", "azimuth": -8, "azimuthTo": 8, "elevation": 4, "fov": 42, "fovTo": 38},
        ]})

    # 18 (1.87s): "For twelve days, I tried to tell Mom."
    add("18", head=3, set_name=NIGHT, shot="medium", subject={"targets": ["kid", "mom"], "facing": 0, "pad": 0.25, "min_d": 3.3},
        fov=46, azimuth=-14, azimuth_to=12, elevation=9, blend=0.3,
        card="Night after night at the table: the kid pulls her sleeve and talks; she stares through him",
        figs={"kid": at([-15.4, 0.0, 1.7], -52, look="mom"), "mom": at([-14.7, 0.0, 1.15], 20, look="cam")},
        acts={"kid": [expr("worried"), act("reach", "@tried", target=[-14.75, 1.0, 1.25], len=24), act("talk", "@tell", len=30)],
              "mom": [expr("neutral"), act("headDrop", "@Mom", len=40)]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}],
        raw={"waves": [PIT_DARK], "props": dict([plate("plate-a", PLATE_A)]), "sky": NIGHT_SKY},
        compose={"see": [{"id": "kid", "f": [0, "end"]}, {"id": "mom", "f": [0, "end"]}], "open": False})

    # 19 (1.93s): "She felt my forehead and put me back to bed."
    add("19", shot="two_shot", subject={"targets": ["kid", "mom"], "facing": 0, "pad": 0.25, "min_d": 3.3}, fov=44, azimuth=12, azimuth_to=-10, elevation=6,
        card="Her hand on his forehead, a little pat, and he is sent off to his room",
        figs={"kid": {"keys": [{"f": 0, "at": [-15.4, 0.0, 1.7], "facing": -52}, {"f": "@felt + 14", "at": [-15.4, 0.0, 1.7], "facing": -52},
                               {"f": "end", "at": [-13.0, 0.0, 1.6], "facing": -90, "gait": "walk"}]},
              "mom": at([-14.7, 0.0, 1.15], 52)},
        acts={"mom": [expr("neutral"), act("reach", 6, target=[-15.3, 1.22, 1.62], len=22), act("careTap", "@forehead", target=[-15.3, 1.22, 1.62], len=12),
                      act("sigh", "@bed", len=24)],
              "kid": [expr("sad"), act("headDrop", "@put", len=40)]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}],
        raw={"waves": [PIT_DARK], "props": dict([plate("plate-a", PLATE_A)]), "sky": NIGHT_SKY},
        compose={"see": [{"id": "mom", "f": [0, "end"]}], "open": False})

    # 20 (2.03s): "Every night, I watched his lights through the boards."
    KID_RIM = [18.5, 0.0, 3.6]
    # his eye view: straight down the shaft, from above the headframe (the camera cannot go below ground). His
    # brother's lamps are on the west, east and north walls, four each; the cross-shaped gap in the lid frames them
    POV = {"at": [18.5, -4.0, 1.5], "h": 4.0, "facing": 0, "min_d": 5.4}

    def lamp_face(c):
        """a point just in front of a lamp, on the side that faces into the shaft"""
        x, y, z = c[:3]
        if z == -1:
            return [x + 0.5, y + 0.5, 0.06]
        return [x + 1.06 if x < 18 else x - 0.06, y + 0.5, z + 0.5]

    LAMP_SEE = [{"at": lamp_face(c), "f": [0, "end"]} for c in LAMPS]      # same order as the lamps go out

    def pov(size=0.58, fov=54):
        """the lower the camera sinks (size up), the more of the north wall it sees: each night it is a little closer"""
        return {"shot": "overhead", "subject": POV, "size": size, "azimuth": 0, "elevation": 80, "fov": fov, "headroom": 0.43}

    add("20", head=3, shot="follow_rear", subject="kid", fov=44, azimuth=170, azimuth_to=178, elevation=32, elevation_to=26, min_d=2.6,
        card="Over the kid's shoulder at the rim, then his eye view: a hand's width of dark between the boards, and lights",
        figs={"kid": {"keys": hop([-13.0, 0.0, 1.6], [18.5, 0.0, 4.6], -90, 180, 2, gait0="walk",
                                  more=[{"f": "@Every + 12", "at": KID_RIM, "facing": 180}, {"f": "@lights - 6", "at": KID_RIM, "facing": 180, "hidden": True}])}},
        acts={"kid": [expr("worried"), act("crouch", "@lights - 16", len=999)]},
        raw={"tags": ["lead:kid"]},
        compose={"see": [{"id": "kid", "f": [0, "@lights - 6"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "follow_rear", "subject": "kid", "start": 0, "end": "@lights - 6", "azimuth": 170, "azimuthTo": 178, "elevation": 32, "elevationTo": 28, "fov": 44},
            {**pov(0.50), "move": "cut", "start": "@lights - 6"},
        ]})

    # 21 (2.07s): "Three nights ago, I counted twelve lanterns."
    add("21", shot="static_lock", subject=POV, fov=54, elevation=80, min_d=5.4,
        card="His eye view, three nights ago: straight down the shaft, twelve lamps burning on three walls",
        figs={"kid": {"keys": [{"f": 0, "at": KID_RIM, "facing": 180, "hidden": True}]}},
        raw={"tags": ["lead:kid", "ignore:kid"]},
        compose={"see": LAMP_SEE, "open": False},
        cam_overrides={"shots": [pov()]})

    # 22 (1.63s): "Two nights ago, there were seven."
    add("22", shot="dolly_zoom", subject=POV, fov=54, elevation=80, min_d=5.4,
        card="The same shaft, the next night: five go out on the side walls while he watches",
        figs={"kid": {"keys": [{"f": 0, "at": KID_RIM, "facing": 180, "hidden": True}]}},
        raw={"waves": [lamps(5, 4, 34, "pop")], "tags": ["lead:kid", "ignore:kid"]},
        compose={"see": LAMP_SEE[5:], "open": False},
        cam_overrides={"shots": [pov(0.60)]})

    # 23 (1.47s): "Last night, there were three."
    add("23", shot="push", subject=POV, fov=54, elevation=80, min_d=5.4,
        card="Closer, last night: the east wall goes out, then the bottom of the north wall. Three left, at the top",
        figs={"kid": {"keys": [{"f": 0, "at": KID_RIM, "facing": 180, "hidden": True}]}},
        raw={"waves": [lamps(5), {"from": "base", "to": "air", "cells": [list(c) for c in LAMPS[5:9]], "f0": 4, "f1": 30}],
             "tags": ["lead:kid", "ignore:kid"]},
        compose={"see": LAMP_SEE[9:], "open": False},
        cam_overrides={"shots": [pov(0.72)]})

    # 24 (2.10s): "When the last one goes out, the monsters come."
    Z_PIT_1, Z_PIT_2 = [17.6, -4.0, 1.4], [18.6, -4.0, 0.4]
    add("24", shot="ecu_eye", subject="face:kid", fov=36,
        card="Three lamps at the top of the shaft. Below them, on the floor, eyes open. Then the kid's own eye, wide",
        figs={"kid": {"keys": [{"f": 0, "at": KID_RIM, "facing": 180, "hidden": True}, {"f": "@last + 10", "at": KID_RIM, "facing": 200, "look": "cam"}]},
              "z1": at(Z_PIT_1, 30), "z2": at(Z_PIT_2, -20)},
        acts={"kid": [expr("shock", "@last + 10"), act("crouch", 0, len=999)], "z1": [act("giveUp", 0, len=999)], "z2": [act("giveUp", 0, len=999)]},
        raw={"waves": [lamps(9)], "eyes": [{"mob": "z1", "open": "@monsters", "tease": 0.25, "color": "#c8ff9a"},
                                          {"mob": "z2", "open": "@monsters + 5", "tease": 0.25, "color": "#c8ff9a"}],
             "rim": {"from": [18.5, -0.5, -0.8], "color": "#ffd9a0", "i": 1.2},
             "tags": ["lead:kid", "ignore:z1", "ignore:z2"]},
        compose={"see": [{"at": l["at"], "f": [0, "@last + 10"]} for l in LAMP_SEE[9:]]
                          + [{"at": [Z_PIT_1[0], -2.5, Z_PIT_1[2]], "f": ["@monsters + 6", "@last + 10"]},
                                          {"id": "kid", "f": ["@last + 10", "end"]}], "open": False},
        cam_overrides={"shots": [
            {**pov(0.72), "end": "@last + 10"},
            {"shot": "ecu_eye", "move": "cut", "subject": "face:kid", "start": "@last + 10", "azimuth": -8, "azimuthTo": 8, "elevation": 2, "fov": 36, "fovTo": 32},
        ]})

    # =========================================================================
    # NIGHT: packing, the lid comes off (25-33)
    # =========================================================================

    # his brother's things lie in a row along his bed (x -6..-5, z -1..2, its top at y 1); he stands at the foot of
    # it, facing north up the row. The camera films him and the things from the east, the clear side of the room
    KID_BED = [-5.5, 0.0, 2.5]
    PICK_AT = [-5.5, 1.0, 1.35]
    LANTERNS = [[-5.5, 1.0, 0.75], [-5.5, 1.0, 0.2], [-5.5, 1.0, -0.35]]
    LYING = ([{"item": "iron_pickaxe", "from": PICK_AT, "land": PICK_AT, "f": 0, "toss": 1}]
             + [{"item": "lantern", "from": p, "land": p, "f": 0, "toss": 1} for p in LANTERNS])
    ITEM = {"facing": 0, "min_d": 1.9}
    KID_CORNER, KID_PRY = [17.3, 0.0, 4.5], [17.6, 0.0, 3.9]      # at the mine: clear of the south-west post
    LANE_AT = [14.2, 0.0, 5.2]

    # 25 (1.93s): "So that night, while she slept, I packed."
    add("25", head=3, shot="three_quarter", subject="kid", fov=46, azimuth=-85, azimuth_to=-70, elevation=14, elevation_to=9, min_d=1.7,
        card="His room: the kid at the foot of his bed, where his brother's pickaxe and three lanterns lie. He reaches for them",
        figs={"kid": {"keys": hop(KID_RIM, KID_BED, 180, 180, more=[{"f": "end", "at": KID_BED, "facing": 180}])}},
        acts={"kid": [expr("worried", 4), act("reach", "@packed - 6", target=PICK_AT, len=20), act("headDrop", "@packed + 8", len=20)]},
        raw={"waves": [PIT_DARK], "items": LYING, "sky": NIGHT_SKY},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 26 (2.07s): "His pickaxe. Three lanterns."
    add("26", head=3, shot="prop_closeup", subject={"at": PICK_AT, "h": 0.5, **ITEM}, fov=42,
        card="On the bed: his brother's pickaxe, then three lanterns in a row. Each flies up to his hand",
        figs={"kid": at(KID_BED, 180, look=PICK_AT)},
        acts={"kid": [expr("neutral"), act("reach", "@pickaxe + 6", target=PICK_AT, len=14), act("reach", "@lanterns + 6", target=LANTERNS[1], len=14)]},
        props=PACK,
        raw={"items": [dict(LYING[0], pickup={"f": "@pickaxe + 10", "by": "kid", "len": 5, "height": 1.0}),
                       {"item": "lantern", "from": LANTERNS[0], "land": LANTERNS[0], "f": 0, "toss": 1, "until": "@lanterns + 10"},
                       {"item": "lantern", "from": LANTERNS[1], "land": LANTERNS[1], "f": 0, "toss": 1,
                        "pickup": {"f": "@lanterns + 10", "by": "kid", "len": 5, "height": 1.0}},
                       {"item": "lantern", "from": LANTERNS[2], "land": LANTERNS[2], "f": 0, "toss": 1, "until": "@lanterns + 12"}],
             "held": {"kid": [{"f": 0, "item": None}, {"f": "@pickaxe + 14", "item": "pick"}, {"f": "@lanterns + 14", "item": "lantern-kid"}]}},
        compose={"see": [{"at": PICK_AT, "f": [0, "@pickaxe + 8"]}, {"at": LANTERNS[1], "f": ["@Three", "@lanterns + 8"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "prop_closeup", "subject": {"at": PICK_AT, "h": 0.5, **ITEM}, "start": 3, "end": "@Three", "azimuth": 96, "azimuthTo": 88, "elevation": 20, "fov": 42},
            {"shot": "prop_closeup", "subject": {"at": LANTERNS[1], "h": 0.5, **ITEM}, "start": "@Three", "move": "cut", "azimuth": 92, "azimuthTo": 84, "elevation": 20, "fov": 42},
        ]})

    # 27 (0.70s): "And the cake."
    add("27", head=3, shot="closeup", subject="kid", fov=40, azimuth=-105, azimuth_to=-95, elevation=8, min_d=1.8,
        card="He turns to the lens with the cake held up, last",
        figs={"kid": at(KID_BED, 160, look="cam")},
        acts={"kid": [expr("sad"), act("lift", 0, len=30)]},
        props=PACK + [CAKE],
        raw={"held": {"kid": [{"f": 0, "item": "cake-kid"}]}},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 28 (1.73s): "The pickaxe was heavier than I thought."
    add("28", head=3, shot="wide", subject="kid", fov=48, azimuth=-20, azimuth_to=16, elevation=10, elevation_to=6, min_d=3.4,
        card="He staggers along the lane with the pickaxe dragging, and goes down on one knee at the mine",
        figs={"kid": {"keys": hop(KID_BED, LANE_AT, 180, -103, gait1="walk",
                                  more=[{"f": 20, "at": LANE_AT, "facing": -103, "gait": "walk"},
                                        {"f": 38, "at": KID_CORNER, "facing": -103, "gait": "walk", "tilt": [0, 0, 16]},
                                        {"f": "end", "at": KID_CORNER, "facing": -103, "tilt": [0, 0, 0]}])}},
        acts={"kid": [expr("worried"), act("kneel", "@heavier", len=999)]},
        props=PACK,
        raw={"sky": NIGHT_SKY},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 29 (2.97s): "So I didn't swing it. I stuck it under a board and hung on."
    add("29", shot="low_angle", subject="kid", fov=44, azimuth=-102, azimuth_to=-94, elevation=-4, min_d=2.4,
        card="Kneeling at the south-west corner he wedges the pickaxe under a board and leans on it; it tears loose",
        figs={"kid": {"keys": [{"f": 0, "at": KID_CORNER, "facing": -103}, {"f": 2, "at": KID_CORNER, "facing": -153},
                               {"f": 8, "at": KID_PRY, "facing": -153, "gait": "walk"}, {"f": 10, "at": KID_PRY, "facing": 200},
                               {"f": "end", "at": KID_PRY, "facing": 200}]}},
        acts={"kid": [expr("angry"), act("kneel", 0, len=44), act("reach", "@stuck", target=[17.45, 0.4, 2.85], len=16),
                      act("press", "@hung", target=[17.45, 0.7, 2.9], len=30), expr("shock", "@hung + 18", 40)]},
        props=PACK,
        raw={"waves": [{"from": "base", "to": "air", "cells": [[17, 0, 2, "@hung + 20"]], "f0": 0, "f1": 30}],
             "shake": [{"f": "@hung + 20", "amp": 0.25, "len": 10}], "sky": NIGHT_SKY},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 30 (1.80s): "The boards popped off, one by one."
    add("30", head=3, shot="high_angle", subject={"at": [18.5, -0.2, 1.0], "h": 2.6, "facing": 0, "min_d": 5.4}, fov=48, azimuth=8, azimuth_to=16, elevation=26, elevation_to=22,
        card="From the south, over the kid's shoulder: the last three boards tear off one after another",
        figs={"kid": at(KID_PRY, 200, look=[18.5, 0.0, 1.0])},
        acts={"kid": [expr("shock"), act("pump", "@one", n=3, every=10, len=34)]},
        props=[PACK[0]],
        raw={"waves": [{"from": "base", "to": "air", "cells": [[19, 0, 2, "@one + 2"], [17, 0, 0, "@one + 12"], [19, 0, 0, "@one + 22"]], "f0": 0, "f1": 36},
                       {"from": "base", "to": "air", "cells": [[17, 0, 2]], "f0": -20, "f1": -10, "style": "cut"}],
             "sky": NIGHT_SKY, "tags": ["ignore:kid"]},
        compose={"see": [{"at": [18.5, 0.3, 1.5], "f": [0, "end"]}], "open": False})

    # 31 (2.10s): "Inside, a ladder went down into the dark."
    add("31", head=3, shot="overhead", subject={"at": [18.5, -2.6, 1.0], "h": 3.4, "facing": 0, "min_d": 5.0}, fov=50, azimuth=6, azimuth_to=-6, elevation=86, elevation_to=82, size=0.5,
        card="Straight down the open mouth: the ladder on the south wall, three lamps still burning under it, and dark",
        figs={"kid": {"keys": hop(KID_PRY, KID_RIM, 200, 200, more=[{"f": "end", "at": KID_RIM, "facing": 200, "look": [18.5, -2.0, 2.5]}])}},
        acts={"kid": [expr("worried"), act("lookUp", "@ladder", len=50)]},
        props=[PACK[0]],
        raw={"waves": [lamps(9), ALL_OFF], "atmo": {"under": 0.6, "density": 0.02}, "tags": ["ignore:kid", "wide"], "sky": NIGHT_SKY},
        compose={"see": [{"at": [18.5, -1.0, 2.9], "f": [0, "end"]}], "open": False})

    # 32 (2.80s): "I was scared of the dark and of ladders. A mine is both."
    KID_HEAD = {"at": [KID_RIM[0], 0.55, KID_RIM[2]], "h": 0.85, "facing": 0, "min_d": 2.2}   # the lens must stay above the ladder's top rung
    add("32", head=3, shot="closeup", subject=KID_HEAD, fov=40, azimuth=180, azimuth_to=170, elevation=0, elevation_to=4,
        card="From inside the mouth, at rim height: the kid on the edge above the ladder, lit by the last three lamps. He stares down, "
             "shakes his head, glances up at us, and stares down again",
        figs={"kid": {"keys": [{"f": 0, "at": KID_RIM, "facing": 200, "look": [18.5, -1.5, 0.5]},
                               {"f": "@ladders", "at": KID_RIM, "facing": 200, "look": "cam"},
                               {"f": "@mine", "at": KID_RIM, "facing": 200, "look": [18.5, -1.5, 0.5]}]}},
        acts={"kid": [expr("worried"), act("headShake", "@ladders", n=1, amt=18, len=20), act("sigh", "@both", len=24)]},
        props=[PACK[0]],
        raw={"waves": [lamps(9), ALL_OFF], "rim": {"from": [18.5, -1.0, 1.5], "color": "#ffd9a0", "i": 1.3}, "sky": NIGHT_SKY},
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 33 (1.33s): "I took a breath, and I climbed."
    add("33", head=3, shot="high_angle", subject={"at": [18.5, -0.4, 1.0], "h": 2.8, "facing": 0, "min_d": 5.7}, fov=46, azimuth=180, azimuth_to=174, elevation=31, elevation_to=34, size="full",
        card="From the north side, over the mouth: he steps off the far rim onto the ladder and goes down that wall into the dark",
        figs={"kid": {"keys": [{"f": 0, "at": KID_RIM, "facing": 200}, {"f": 10, "at": KID_RIM, "facing": 180},
                               {"f": 18, "at": [18.5, 0.0, 2.5], "facing": 180, "gait": "walk"},
                               {"f": "end - 2", "at": [18.5, -2.6, 2.5], "facing": 180}, {"f": "end", "at": [18.5, -2.6, 2.5], "facing": 180, "hidden": True}]}},
        acts={"kid": [expr("angry"), act("sigh", "@breath", len=14), act("climb", 18, target=[18.5, 0.4, 3.0], len=60, every=4, height=0)]},
        props=PACK,
        raw={"waves": [lamps(9), ALL_OFF], "fadeBlack": [["end-5", 0.0], ["end", 1.0]], "sky": NIGHT_SKY, "tags": ["airborne:kid@10-end"]},
        compose={"see": [{"id": "kid", "f": [0, "end-8"]}], "open": False})

    # =========================================================================
    # DOWN THERE (34-47): cut #1
    # =========================================================================
    # The tunnel is three blocks high inside solid rock, so every lens stands inside it (x 23..31, z -4..3, half a
    # metre clear of any wall) or in the hollow beyond the hole (x 32..38, z -3..3). People keep to the north side
    # of the tunnel and the lenses to the south, or ahead of a walker. A lens never crosses rock for a glide (the
    # engine lifts it through the ceiling), so in here a change of angle is a cut.

    LAD = [23.25, 1.0, 1.5]                # hanging on the ladder: its plane is the west face of the x 23 column
    LAD_FOOT, A_OFF = [23.25, 0.0, 1.5], [24.4, 0.0, 1.2]
    WALK0, WALK1 = [26.6, 0.0, -1.9], [28.3, 0.0, -1.35]
    K_CALL, K_DIG = [29.4, 0.0, -1.2], [30.15, 0.0, -1.15]          # at the rock: calls, knocks, digs
    K_BACK, K_SHOW, K_FACE = [29.6, 0.0, 0.3], [30.1, 0.0, -0.3], [30.1, 0.0, -1.0]   # thrown back; at the hole; turned to the lens
    K_SIDE, K_GRAB = [29.4, 0.0, 1.4], [30.3, 0.0, -1.0]            # beside the lens; reaching through the hole
    B_TUN = [32.6, 0.0, -1.3]             # the brother, an arm's length beyond the hole
    HOLE = [[31, y, z] for y in (0, 1) for z in (-2, -1)]            # what the last swing opens: two wide, two high
    # the wall breaks on camera: until then the cells hold the closed tunnel's rock (the shot plays on the open set)
    BREAK = {"from": CAVE, "to": "air", "cells": [[31, 1, -1, "@broke"], [31, 1, -2, "@broke + 1"], [31, 0, -1, "@broke + 3"], [31, 0, -2, "@broke + 4"]],
             "f0": "@broke", "f1": "@broke + 6"}
    ROCK = [30.95, 1.3, -1.3]              # the face he knocks on
    LAMP_P = [LAST_LAMP[0] + 0.5, 1.5, LAST_LAMP[2] + 1.1]           # in front of his last lamp, the far wall of the hollow
    Z1, Z2 = [35.2, 0.0, -2.2], [35.0, 0.0, 0.8]
    LAMPS2 = [27.0, 2.4, -3.4]             # between two of his dead lamps on the tunnel's back wall
    HID = {"bro": {"keys": [{"f": 0, "at": B_TUN, "facing": 90, "hidden": True}]},
           "z1": {"keys": [{"f": 0, "at": Z1, "facing": 90, "hidden": True}]},
           "z2": {"keys": [{"f": 0, "at": Z2, "facing": 90, "hidden": True}]}}
    IDLE = {w: [expr("neutral")] for w in ("bro", "z1", "z2")}
    THROUGH = {"at": [33.3, 0.0, -1.0], "h": 1.9, "facing": 0, "min_d": 6.1}      # the hollow, seen through the hole
    HAND = {"facing": 0, "min_d": 2.9}
    LANTERN = {"actor": "kid", "color": "#ffd9a0", "i": 3, "reach": 6, "up": 1.5, "back": 0}    # the light he carries
    CAVE_LIGHT = {"hemi": 0.6, "sunI": 0, "blockLight": 12, "keys": [[0, 1]]}
    PICK_DOWN = [{"item": "iron_pickaxe", "from": [29.75, 0.0, -0.45], "land": [29.75, 0.0, -0.45], "f": 0, "toss": 1}]   # laid at the wall while he knocks

    def cave(**kw):
        """down there: the shaft's lamps off camera, cave air, the light he carries"""
        return {"waves": [PIT_DARK], "atmo": CAVE_AIR, "rims": [LANTERN], "light": dict(CAVE_LIGHT), **kw}

    # 34 (3.40s): "Down there, his lanterns hung on the walls. Every single one was out."
    add("34", set_name=CAVE, cut=True, shot="wide", subject={"at": [23.9, 0.0, 1.5], "h": 2.4, "facing": 0, "min_d": 5.0}, fov=46, azimuth=91, azimuth_to=97, elevation=2, elevation_to=4,
        card="CUT. The tunnel from deep inside it: the kid comes down the ladder out of a hole in the roof, under the one lit lantern. "
             "Then, over his shoulder, two of his brother's lamps on the wall: dead",
        figs={"kid": {"keys": [{"f": 0, "at": LAD, "facing": 90}, {"f": 18, "at": LAD_FOOT, "facing": 90},
                               {"f": 22, "at": A_OFF, "facing": -90, "gait": "walk"},
                               {"f": "@walls - 5", "at": A_OFF, "facing": -90, "look": LAMPS2},
                               {"f": "@walls - 4", "at": WALK0, "facing": -90, "hidden": True},
                               {"f": "@walls - 3", "at": WALK0, "facing": -90, "look": LAMPS2},
                               {"f": "@single", "at": WALK0, "facing": -90, "look": "cam"},
                               {"f": "@out - 6", "at": WALK0, "facing": -90, "look": LAMPS2},
                               {"f": "end", "at": WALK0, "facing": -90, "look": LAMPS2}]}, **HID},
        acts={"kid": [expr("worried"), act("climb", 0, target=[23.0, 1.4, 1.5], len=18, every=4, height=0),
                      act("lookUp", "@walls", len=40), act("headShake", "@was", n=1, amt=10, len=16)], **IDLE},
        props=PACK,
        raw=cave(steams=[{"kind": "wisp", "path": [[27.5, 2.9, -3.6], [27.7, 3.0, -3.3]], "keys": [[0, 0.5], [40, 0.9], [100, 0.4]], "speed": 0.02, "rate": 0.25, "size": 0.3}],
                 tags=["lead:kid", "airborne:kid@0-20", "wide"]),
        compose={"see": [{"id": "kid", "f": [0, "@walls - 5"]}, {"at": [26.5, 2.5, -2.9], "f": ["@walls - 4", "end"]},
                         {"id": "kid", "f": ["@walls - 3", "end"]}], "open": True},
        cam_overrides={"shots": [
            {"shot": "wide", "subject": {"at": [23.9, 0.0, 1.5], "h": 2.4, "facing": 0, "min_d": 5.0}, "start": 0, "end": "@walls - 4",
             "azimuth": 91, "azimuthTo": 97, "elevation": 2, "elevationTo": 4, "fov": 46},
            {"shot": "static_lock", "move": "cut", "subject": {"at": [27.0, 1.4, -3.3], "h": 1.6, "facing": 0, "min_d": 4.6}, "start": "@walls - 4",
             "azimuth": -6, "azimuthTo": 6, "elevation": -7, "fov": 46, "fovTo": 46, "size": "full", "sizeTo": "full"},
        ]})

    # 35 (2.23s): "At the end of the tunnel, the roof had come down."
    add("35", shot="lead_front", subject="kid", fov=44, azimuth=-62, azimuth_to=-52, elevation=2, min_d=2.7,
        card="He walks the tunnel with the pickaxe over his shoulder, the dead lamps passing overhead; then, from behind him, "
             "the rock that has come down at the end of it",
        figs={"kid": {"keys": [{"f": 0, "at": WALK0, "facing": -90, "look": LAMPS2},
                               {"f": "@the#1", "at": WALK0, "facing": -90, "look": [31.0, 1.5, -1.3]},
                               {"f": "@roof - 10", "at": WALK1, "facing": -90, "gait": "walk", "look": [31.0, 1.5, -1.3]},
                               {"f": "@roof + 6", "at": K_CALL, "facing": -90, "gait": "walk", "look": [30.95, 1.8, -1.3]},
                               {"f": "end", "at": K_CALL, "facing": -107, "look": [30.95, 1.8, -1.3]}]}, **HID},
        acts={"kid": [expr("worried"), act("lookUp", "@end", len=40), act("headDrop", "@come", len=40)], **IDLE},
        props=PACK,
        raw=cave(tags=["lead:kid"]),
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "lead_front", "subject": "kid", "start": 0, "end": "@roof - 8", "azimuth": -62, "azimuthTo": -52, "elevation": 2, "fov": 44},
            {"shot": "over_shoulder", "move": "cut", "subject": "kid", "start": "@roof - 8", "azimuth": -150, "azimuthTo": -138,
             "elevation": 8, "elevationTo": 6, "fov": 46, "fovTo": 46, "min_d": 2.6},
        ]})

    # 36 (1.17s): "I called his name."
    add("36", head=3, shot="closeup", subject="face:kid", fov=40, azimuth=-96, azimuth_to=-84, elevation=4,
        card="Close, in profile: he lays the pickaxe down, puts a hand on the rock and calls",
        figs={"kid": at(K_CALL, -107, look=ROCK), **HID},
        acts={"kid": [expr("worried"), act("reach", "@called - 6", target=ROCK, len=12), act("talk", "@called", len=20)], **IDLE},
        raw=cave(items=PICK_DOWN, held={"kid": [{"f": 0, "item": None}]}, tags=["lead:kid", "allow_sidelook"]),
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 37 (1.10s): "Nothing came back."
    add("37", head=3, shot="static_lock", subject={"at": [29.5, 0.0, -1.2], "h": 2.4, "facing": 0, "min_d": 4.4}, fov=50, azimuth=-84, azimuth_to=-96, elevation=4, size="full", sizeTo="full",
        card="The length of the tunnel from the ladder foot: one small boy at the end of it, and a wall of rock. Nothing",
        figs={"kid": at(K_CALL, -107, look=[30.95, 1.6, -1.3]), **HID},
        acts={"kid": [expr("worried"), act("press", 0, target=ROCK, len=36), act("headDrop", "@back + 2", len=40)], **IDLE},
        raw=cave(items=PICK_DOWN, held={"kid": [{"f": 0, "item": None}]}, tags=["lead:kid", "wide"]),
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 38 (3.60s): "So I did what he always did on my door." (then the silence, held)
    add("38", head=3, shot="over_shoulder", subject="kid", fov=44, azimuth=-160, azimuth_to=-146, elevation=8, elevation_to=6, min_d=2.8, size="full", sizeTo="medium",
        card="From behind his shoulder: he steps to the rock and knocks three times, the way his brother knocked on his door. "
             "Then hands and ear against it, waiting",
        figs={"kid": {"keys": [{"f": 0, "at": K_CALL, "facing": -107, "look": ROCK}, {"f": 10, "at": K_DIG, "facing": -90, "gait": "walk", "look": ROCK},
                               {"f": "end", "at": K_DIG, "facing": -90, "look": ROCK}]}, **HID},
        acts={"kid": [expr("worried"), act("knock", "@door - 4", target=ROCK, n=3, every=7, len=22), act("press", "@door + 22", target=ROCK, len=70)], **IDLE},
        raw=cave(items=PICK_DOWN, held={"kid": [{"f": 0, "item": None}]},
                 shake=[{"f": wf("38", "door") - 4 + 7 * i, "amp": 0.08, "len": 5} for i in range(3)], tags=["lead:kid"]),
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 39 (1.30s): "Three knocks came back."
    F_KID = {"at": [K_FACE[0], 0.4, K_FACE[2]], "h": 0.95, "facing": 0, "min_d": 2.65}
    add("39", head=3, shot="closeup", subject=F_KID, fov=40, azimuth=-52, azimuth_to=-40, elevation=4,
        card="Close on him, hands still on the rock. Three knocks answer from the other side. He spins round to the lens",
        figs={"kid": {"keys": [{"f": 0, "at": K_DIG, "facing": -90, "look": ROCK},
                               {"f": "@knocks + 3", "at": K_FACE, "facing": 45, "look": "cam"},
                               {"f": "end", "at": K_FACE, "facing": 45, "look": "cam"}]}, **HID},
        acts={"kid": [expr("worried"), expr("shock", "@knocks + 2"), act("doubleTake", "@knocks + 3", len=36)], **IDLE},
        raw=cave(items=PICK_DOWN, held={"kid": [{"f": 0, "item": None}]},
                 knockRings=[{"f": "@knocks", "at": ROCK, "n": 3, "every": 7, "len": 14, "color": "#ffe6b0"}],
                 shake=[{"f": wf("39", "knocks") + 7 * i, "amp": 0.1, "len": 6} for i in range(3)],
                 dusts=[{"min": [30.9, 0.9, -1.7], "max": [31.0, 1.8, -0.9], "f0": "@knocks", "f1": "@knocks + 24", "keys": [[0, 1], [1, 0.2]],
                         "rate": 0.5, "size": 0.07, "color": "#b9b2a6"}], tags=["lead:kid"]),
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 40 (1.40s): "Best sound I ever heard."
    add("40", shot="face_closeup", subject=F_KID, fov=38, azimuth=-26, azimuth_to=-12, elevation=4,
        card="He turns to the lens and laughs before he can stop himself, fists up",
        figs={"kid": {"keys": [{"f": 0, "at": K_FACE, "facing": 45, "look": "cam"}, {"f": 5, "at": K_FACE, "facing": 20, "look": "cam"},
                               {"f": "end", "at": K_FACE, "facing": 20, "look": "cam"}]}, **HID},
        acts={"kid": [expr("shock", 0, 3), expr("happy", 3), act("pump", "@Best + 2", n=2, every=11, len=26)], **IDLE},
        raw=cave(items=PICK_DOWN, held={"kid": [{"f": 0, "item": None}]}, glints=[{"actor": "kid", "f": "@heard", "mode": "joy", "scale": 0.75}], tags=["lead:kid"]),
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 41 (1.23s): "We dug toward each other."
    K_CAM = {"at": K_DIG, "h": 1.35, "facing": 0, "min_d": 3.2}
    add("41", shot="three_quarter", subject=K_CAM, fov=44, azimuth=-22, azimuth_to=-12, elevation=6, size="full", sizeTo="full",
        card="He spins back to the rock, pickaxe up, and swings. Dust kicks back out of it at him: someone on the other side is digging too",
        figs={"kid": {"keys": [{"f": 0, "at": K_FACE, "facing": 20, "look": "cam"}, {"f": 6, "at": K_DIG, "facing": -90, "gait": "walk", "look": ROCK},
                               {"f": "end", "at": K_DIG, "facing": -90, "look": ROCK}]}, **HID},
        acts={"kid": [expr("angry"), act("mine", "@dug", target=[30.95, 1.2, -1.3], len=16), act("mine", "@each", target=[30.95, 1.0, -1.3], len=16)], **IDLE},
        props=PACK,
        raw=cave(mines=[{"at": [31, 1, -1], "hits": ["@dug", "@each", "@other + 4"], "break": "end + 1", "face": "-x"}],
                 dusts=[{"min": [30.8, 0.6, -1.9], "max": [31.0, 1.9, -0.6], "f0": "@dug", "f1": "end", "keys": [[0, 0.3], ["@each", 0.8], [1, 0.5]],
                         "rate": 1.0, "size": 0.09, "color": "#c9c2b4"}],
                 shake=[{"f": "@dug", "amp": 0.12, "len": 6}, {"f": "@each", "amp": 0.12, "len": 6}, {"f": "@other + 4", "amp": 0.2, "len": 8}], tags=["lead:kid"]),
        compose={"see": [{"id": "kid", "f": [0, "end"]}], "open": False})

    # 42 (1.80s): "Then the wall broke, and there he was."
    add("42", set_name=CAVE_OPEN, shot="three_quarter", subject=K_CAM, fov=44, azimuth=-16, azimuth_to=-26, elevation=6, size="full", sizeTo="full",
        card="The last swing. The rock bursts and he is thrown back. CUT: through the hole, lit by one lamp, his brother's face",
        figs={"kid": {"keys": [{"f": 0, "at": K_DIG, "facing": -90, "look": ROCK}, {"f": "@broke - 1", "at": K_DIG, "facing": -90, "look": ROCK},
                               {"f": "@broke + 4", "at": K_BACK, "facing": -60, "gait": "run", "look": [32.6, 1.4, -1.3]},
                               {"f": "end", "at": K_BACK, "facing": -60, "look": [32.6, 1.4, -1.3]}]},
              "bro": {"keys": [{"f": 0, "at": B_TUN, "facing": 90, "hidden": True}, {"f": "@broke + 3", "at": B_TUN, "facing": 90, "hidden": True},
                               {"f": "@broke + 4", "at": B_TUN, "facing": 90, "look": [30.0, 1.3, 0.0]}]},
              "z1": HID["z1"], "z2": HID["z2"]},
        acts={"kid": [expr("angry"), act("mine", "@broke - 7", target=ROCK, len=14), expr("shock", "@broke + 2")],
              "bro": [expr("shock", "@broke + 4"), act("reach", "@there", target=[31.3, 1.2, -1.3], len=22)], "z1": [expr("neutral")], "z2": [expr("neutral")]},
        props=PACK,
        raw=cave(waves=[PIT_DARK, BREAK],
                 mines=[{"at": [31, 1, -1], "hits": ["@broke - 7"], "break": "@broke", "face": "-x"}],
                 bursts=[{"f": "@broke", "at": [31.2, 1.2, -1.4], "colors": ["#8f8a80", "#6f6b63", "#b7b0a2"], "n": 16, "speed": 0.3, "size": 0.12}],
                 shake=[{"f": "@broke", "amp": 0.4, "len": 12}],
                 dusts=[{"min": [30.6, 0.4, -2.2], "max": [31.2, 2.2, -0.6], "f0": "@broke", "f1": "end", "keys": [[0, 1.0], [1, 0.2]], "rate": 1.4, "size": 0.12, "color": "#c9c2b4"}],
                 tags=["lead:bro", f"ignore:bro@0-{wf('42', 'broke') + 3}", f"ignore:kid@{wf('42', 'broke') + 4}-end"]),
        compose={"see": [{"id": "kid", "f": [0, "@broke + 3"]}, {"id": "bro", "f": ["@broke + 4", "end"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "three_quarter", "subject": K_CAM, "start": 0, "end": "@broke + 3", "azimuth": -16, "azimuthTo": -26, "elevation": 6, "fov": 44, "size": "full", "sizeTo": "full"},
            {"shot": "face_closeup", "move": "cut", "subject": "face:bro", "start": "@broke + 3", "azimuth": 11, "azimuthTo": -3, "elevation": 6, "fov": 40, "fovTo": 36},
        ]})

    # 43 (3.63s): "He saw the pickaxe. He saw the lanterns. Then he saw the cake."  (his face / the kid's hands, each from the other's side of the hole)
    add("43", shot="reaction_closeup", subject="face:bro", fov=40, azimuth=4, azimuth_to=-6, elevation=6,
        card="His brother's eyes go to the kid's hands. The pickaxe, seen from the brother's side of the hole. His face again. The cake, held up last",
        figs={"kid": {"keys": [{"f": 0, "at": K_BACK, "facing": -60, "look": [32.6, 1.4, -1.3]},
                               {"f": "@saw#1 + 2", "at": K_SHOW, "facing": -90, "gait": "walk", "look": [32.6, 1.4, -1.3]},
                               {"f": "end", "at": K_SHOW, "facing": -90, "look": [32.6, 1.4, -1.3]}]},
              "bro": {"keys": [{"f": 0, "at": B_TUN, "facing": 90, "look": [30.0, 1.3, 0.0]},
                               {"f": "@saw#1", "at": B_TUN, "facing": 90, "look": [30.5, 1.4, -0.3]},
                               {"f": "@Then + 6", "at": B_TUN, "facing": 90, "look": [30.5, 1.5, -0.3]},
                               {"f": "end", "at": B_TUN, "facing": 90, "look": [30.3, 1.3, -0.3]}]},
              "z1": HID["z1"], "z2": HID["z2"]},
        acts={"bro": [expr("shock"), act("reach", "@lanterns", target=[31.3, 1.3, -1.2], len=30), expr("happy_tears", "@lanterns + 12"),
                      act("headGrab", "@cake + 2", len=40)],
              "kid": [expr("happy_tears"), act("lift", "@pickaxe - 2", len=40), act("lift", "@lanterns - 2", len=40), act("lift", "@cake - 2", len=60)],
              "z1": [expr("neutral")], "z2": [expr("neutral")]},
        props=PACK + [CAKE],
        raw=cave(held={"kid": [{"f": 0, "item": "pick"}, {"f": "@lanterns - 2", "item": "lantern-kid"}, {"f": "@cake - 2", "item": "cake-kid"}]},
                 tags=["lead:bro", f"ignore:bro@{wf('43', 'saw', 1) + 5}-{wf('43', 'saw', 2) + 1}", f"ignore:bro@{wf('43', 'then') + 3}-end"]),
        compose={"see": [{"id": "bro", "f": [0, "@saw#1 + 4"]}, {"id": "kid", "f": ["@saw#1 + 4", "@saw#2 + 2"]},
                         {"id": "bro", "f": ["@saw#2 + 2", "@Then + 2"]}, {"id": "kid", "f": ["@Then + 2", "end"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "reaction_closeup", "subject": "face:bro", "start": 0, "end": "@saw#1 + 4", "azimuth": 4, "azimuthTo": -6, "elevation": 6, "fov": 40, "fovTo": 38},
            {"shot": "prop_closeup", "move": "cut", "subject": {"at": [30.05, 0.5, -0.3], "h": 1.3, **HAND}, "start": "@saw#1 + 4", "end": "@saw#2 + 2",
             "azimuth": 96, "azimuthTo": 86, "elevation": 4, "fov": 40},
            {"shot": "reaction_closeup", "move": "cut", "subject": "face:bro", "start": "@saw#2 + 2", "end": "@Then + 2", "azimuth": -12, "azimuthTo": -22, "elevation": 6, "fov": 40, "fovTo": 36},
            {"shot": "prop_closeup", "move": "cut", "subject": {"at": [30.1, 0.9, -0.4], "h": 0.7, "facing": 0, "min_d": 2.7}, "start": "@Then + 2",
             "azimuth": 92, "azimuthTo": 84, "elevation": 2, "fov": 40},
        ]})

    # 44 (3.23s): "He cried. I did too. It was mostly the lantern smoke."
    add("44", head=3, shot="closeup", subject="face:bro", fov=40, azimuth=-20, azimuth_to=-10, elevation=6,
        card="His brother cries, a hand over his mouth. CUT: the kid cries too, then turns to the lens and wipes his eyes: lantern smoke",
        figs={"kid": {"keys": [{"f": 0, "at": K_SHOW, "facing": -90, "look": [32.6, 1.4, -1.3]},
                               {"f": "@mostly + 2", "at": K_SHOW, "facing": 20, "look": "cam"},
                               {"f": "end", "at": K_SHOW, "facing": 20, "look": "cam"}]},
              "bro": {"keys": [{"f": 0, "at": B_TUN, "facing": 90, "look": [30.3, 1.3, -0.3]}, {"f": "end", "at": B_TUN, "facing": 90, "look": [30.3, 1.4, -0.3]}]},
              "z1": HID["z1"], "z2": HID["z2"]},
        acts={"bro": [expr("happy_tears"), act("careTap", "@cried + 4", target=[32.2, 1.6, -1.0], len=22), act("headShake", "@too", n=1, amt=10, len=24)],
              "kid": [expr("happy_tears"), act("wipeBrow", "@mostly + 6", len=30)], "z1": [expr("neutral")], "z2": [expr("neutral")]},
        props=PACK + [CAKE],
        raw=cave(held={"kid": [{"f": 0, "item": "cake-kid"}]},
                 steams=[{"kind": "wisp", "path": [[30.4, 1.4, -0.8], [30.7, 2.1, -0.5]], "keys": [[0, 0.6], [1, 0.6]], "speed": 0.02, "rate": 0.2, "size": 0.3}],
                 tags=["lead:bro", f"ignore:bro@{wf('44', 'i') - 4}-end"]),
        compose={"see": [{"id": "bro", "f": [0, "@i - 4"]}, {"id": "kid", "f": ["@i - 4", "end"]}], "open": False},
        cam_overrides={"shots": [
            {"shot": "closeup", "subject": "face:bro", "start": 0, "end": "@i - 4", "azimuth": -20, "azimuthTo": -10, "elevation": 6, "fov": 40},
            {"shot": "face_closeup", "move": "cut", "subject": {"at": [K_SHOW[0], 0.4, K_SHOW[2]], "h": 0.95, "facing": 0, "min_d": 2.65}, "start": "@i - 4", "azimuth": -14, "azimuthTo": -4, "elevation": 4, "fov": 38},
        ]})

    # 45 (1.50s): "Behind him, something growled."
    add("45", head=3, shot="static_lock", subject=THROUGH, fov=54, azimuth=-87, elevation=4, size="full", sizeTo="full",
        card="From the tunnel, through the hole: his brother still facing us, his last lamp on the far wall. In the dark behind him, eyes open",
        figs={"kid": {"keys": hop(K_SHOW, K_SIDE, 20, -90, more=[{"f": "end", "at": K_SIDE, "facing": -90, "look": [35.2, 1.5, -2.5]}])},
              "bro": {"keys": [{"f": 0, "at": B_TUN, "facing": 90, "look": [30.3, 1.4, -0.3]},
                               {"f": "@growled + 6", "at": B_TUN, "facing": 90, "look": [30.3, 1.4, -0.3]},
                               {"f": "end", "at": B_TUN, "facing": 120, "look": [35.2, 1.6, -2.5]}]},
              "z1": {"keys": [{"f": 0, "at": Z1, "facing": 90, "hidden": True}, {"f": "@growled", "at": Z1, "facing": 90, "look": [32.6, 1.4, -1.3]}]},
              "z2": HID["z2"]},
        acts={"bro": [expr("happy_tears", 0, 26), expr("shock", "@growled + 4"), act("doubleTake", "@growled + 6", len=30)],
              "z1": [expr("angry"), act("hit", "@growled + 10", target=[34.2, 1.3, -1.9], len=16)],
              "kid": [expr("happy_tears", 0, 26), expr("shock", "@growled + 2")], "z2": [expr("neutral")]},
        props=PACK + [CAKE],
        raw=cave(held={"kid": [{"f": 0, "item": "cake-kid"}]}, eyes=[{"mob": "z1", "open": "@growled", "tease": 0.3, "color": "#c8ff9a"}],
                 shake=[{"f": "@growled", "amp": 0.2, "len": 14}], tags=["lead:bro", "ignore:z2"]),
        compose={"see": [{"id": "bro", "f": [0, "end"]}], "open": False})

    # 46 (1.47s): "His last lantern went out."
    add("46", shot="static_lock", subject=THROUGH, fov=54, azimuth=-87, elevation=4, size="full", sizeTo="full",
        card="Held: on the far wall his last lamp goes out. The dark comes down over the hollow; only the eyes are left",
        figs={"kid": at(K_SIDE, -90, look=[35.2, 1.5, -2.5]),
              "bro": {"keys": [{"f": 0, "at": B_TUN, "facing": 120, "look": [35.2, 1.6, -2.5]},
                               {"f": "@out + 2", "at": B_TUN, "facing": 120, "look": [34.5, 1.5, -2.9]},
                               {"f": "end", "at": B_TUN, "facing": 150, "look": [34.5, 1.5, -2.9]}]},
              "z1": at(Z1, 90, look=[32.6, 1.4, -1.3]), "z2": HID["z2"]},
        acts={"bro": [expr("shock"), act("giveUp", "@out + 4", len=40)], "kid": [expr("shock"), act("headDrop", "@out + 8", len=30)],
              "z1": [act("hit", 6, target=[34.2, 1.3, -1.9], len=14)], "z2": [expr("neutral")]},
        props=PACK + [CAKE],
        raw=cave(waves=[PIT_DARK, {"from": "base", "to": "air", "cells": [list(LAST_LAMP)], "f0": "@out", "f1": "@out + 2"}],
                 held={"kid": [{"f": 0, "item": "cake-kid"}]}, eyes=[{"mob": "z1", "open": 0, "color": "#c8ff9a"}],
                 light={"hemi": 0.6, "sunI": 0, "blockLight": 12, "keys": [[0, 1], ["@out + 2", 1], ["@out + 16", 0]]},
                 veil=[[0, 0.0], ["@out + 2", 0.0], ["@out + 16", 0.72]],
                 steams=[{"kind": "wisp", "path": [[34.5, 1.5, -2.9], [34.6, 2.2, -2.7]], "keys": [["@out", 0.0], ["@out + 4", 1.0], ["end", 0.3]], "speed": 0.03, "rate": 0.5, "size": 0.35, "color": "#d8d2c6"}],
                 tags=["lead:bro", "ignore:z2"]),
        compose={"see": [{"id": "bro", "f": [0, "end"]}, {"at": LAMP_P, "f": [0, "@out"]}], "open": False})

    # 47 (1.43s): "I grabbed his hand, and we climbed."
    add("47", head=3, shot="wide", subject={"at": [31.4, 0.0, -1.2], "h": 2.2, "facing": 0, "min_d": 4.2}, fov=54, azimuth=-45, elevation=6, size="full", sizeTo="full",
        card="From the side of the hole: he grabs his brother's hand through it and pulls him out of the dark, a hand reaching after them",
        figs={"kid": {"keys": hop(K_SIDE, K_GRAB, -90, -90, more=[
            {"f": "@and", "at": K_GRAB, "facing": -90, "look": [31.2, 1.2, -1.2]},
            {"f": "@and + 6", "at": [29.7, 0.0, 0.3], "facing": 135, "gait": "run"},
            {"f": "end", "at": [29.0, 0.0, 0.7], "facing": 135, "gait": "run"}])},
              "bro": {"keys": [{"f": 0, "at": B_TUN, "facing": 150, "look": [34.5, 1.5, -2.9]},
                               {"f": 3, "at": [32.2, 0.0, -1.2], "facing": 90, "look": [30.3, 1.3, -1.0]},
                               {"f": "@and", "at": [32.2, 0.0, -1.2], "facing": 135, "gait": "run"},
                               {"f": "@and + 8", "at": [30.6, 0.0, -0.4], "facing": 135, "gait": "run"},
                               {"f": "end", "at": [29.6, 0.0, -0.2], "facing": 135, "gait": "run"}]},
              "z1": {"keys": [{"f": 0, "at": Z1, "facing": 90, "look": [32.6, 1.4, -1.3]},
                               {"f": "@and - 6", "at": [33.6, 0.0, -1.9], "facing": 90, "gait": "walk"},
                               {"f": "end", "at": [33.6, 0.0, -1.9], "facing": 90, "look": [30.3, 1.3, -0.6]}]},
              "z2": {"keys": [{"f": 0, "at": Z2, "facing": 90, "hidden": True}, {"f": "@and", "at": Z2, "facing": 90, "look": [30.3, 1.3, 0.0]}]}},
        acts={"kid": [expr("shock"), act("reach", 3, target=[31.1, 1.1, -1.15], len=9), act("reach", "@hand", target=[31.2, 1.2, -1.15], len=14)],
              "bro": [expr("shock"), act("reach", 3, target=[31.3, 1.1, -1.15], len=9), act("climb", "@and", target=[31.0, 1.0, -1.2], len=20, every=4, height=0)],
              "z1": [expr("angry"), act("hit", "@climbed", target=[31.6, 1.3, -1.4], len=16)], "z2": [expr("angry")]},
        props=PACK + [CAKE],
        raw=cave(waves=[PIT_DARK, {"from": "base", "to": "air", "cells": [list(LAST_LAMP)], "f0": -20, "f1": -10, "style": "cut"}],
                 held={"kid": [{"f": 0, "item": "lantern-kid"}]},
                 eyes=[{"mob": "z1", "open": 0, "color": "#c8ff9a"}, {"mob": "z2", "open": "@and", "tease": 0.3, "color": "#c8ff9a"}],
                 veil=[[0, 0.6], ["@grabbed", 0.3], ["end", 0.35]], light={"hemi": 0.6, "sunI": 0, "blockLight": 12, "keys": [[0, 0.6], ["@grabbed", 0.9], ["end", 0.8]]},
                 shake=[{"f": "@grabbed", "amp": 0.15, "len": 8}], tags=["lead:bro", f"ignore:z2@0-{wf('47', 'and') - 1}", f"exit:bro@{wf('47', 'and') + 12}-end"]),
        compose={"see": [{"id": "kid", "f": [0, "end - 5"]}, {"id": "bro", "f": [0, "@and + 10"]}], "open": False})

    # =========================================================================
    # =========================================================================
    # The ladder comes up the south wall, so he climbs out on the side where Mom and the kid stand: the two of them at
    # the south rim, the neighbours round the other three sides. Lenses work from the lane and from inside the mouth,
    # keeping to its middle column and to rim height (its four corner blocks and the ladder still count as solid to
    # the camera planner, which works from the set as built, boards on).

    MOM_S, KID_S, BRO_OUT = [17.6, 0.0, 4.9], [18.75, 0.0, 5.2], [19.2, 0.0, 3.9]
    HOLE = [18.5, -1.0, 1.0]
    crowd = {"baker": at([17.3, 0.0, -2.6], 6), "npc1": at([19.3, 0.0, -2.6], -8),
             "eld1": at([16.5, 0.0, 0.4], -90), "eld2": at([20.4, 0.0, 0.4], 90), "npc2": at([20.8, 0.0, 4.7], 150)}
    SUNG = lambda **kw: {**SUN_LIGHT, "waves": [lamps(12)], **kw}  # noqa: E731  the shaft's lamps are out by morning
    WATCH = lambda e="worried": {  # noqa: E731  the crowd's faces
        "mom": [expr(e)], "kid": [expr("sad")], "baker": [expr("worried")], "npc1": [expr("neutral")],
        "eld1": [expr("neutral")], "eld2": [expr("worried")], "npc2": [expr("neutral")]}

    # 48 (1.87s): "The whole town was standing around the hole."
    add("48", set_name=SUN, cut=True, shot="high_angle", subject={"at": [18.3, -0.5, 1.6], "h": 4.2, "facing": 0, "min_d": 8.0}, fov=50, azimuth=2, azimuth_to=-2, elevation=19, elevation_to=17, size="full",
        card="CUT. Sunrise. From the lane, over Mom's and the kid's shoulders: the open hole, and the town round it",
        figs={**crowd, "mom": at(MOM_S, 192, look=HOLE), "kid": at(KID_S, 177, look=HOLE)},
        acts=WATCH(),
        raw=SUNG(tags=["wide"]),
        compose={"see": [{"id": "mom", "f": [0, "end"]}, {"id": "kid", "f": [0, "end"]}], "open": True})

    # 49 (1.53s): "They didn't know who I'd gone to get."
    add("49", head=3, shot="two_shot", subject={"targets": ["baker", "npc1"], "facing": 0, "pad": 0.4, "min_d": 4.0}, fov=46, azimuth=8, azimuth_to=-2, elevation=12,
        card="Over the hole: two neighbours look at each other. Nobody knows who is down there",
        figs={**crowd, "mom": at(MOM_S, 192), "kid": at(KID_S, 177)},
        acts={**WATCH(), "baker": [expr("worried"), act("doubleTake", "@know", len=30), act("shrug", "@gone", len=24)],
              "npc1": [expr("neutral"), act("headShake", "@who", n=1, amt=22, len=24)]},
        raw=SUNG(),
        compose={"see": [{"id": "baker", "f": [0, "end"]}, {"id": "npc1", "f": [0, "end"]}], "open": False})

    # 50 (1.07s): "They came anyway."
    add("50", head=3, shot="closeup", subject="face:mom", fov=40, azimuth=-24, azimuth_to=-16, elevation=4,
        card="From inside the mouth: Mom looking down at us, hands coming up to her mouth",
        figs={**crowd, "mom": at(MOM_S, 192, look=[18.9, -1.0, 1.4]), "kid": at(KID_S, 177)},
        acts={**WATCH(), "mom": [expr("worried"), act("lift", "@came", len=40)]},
        raw=SUNG(),
        compose={"see": [{"id": "mom", "f": [0, "end"]}], "open": False})

    # 51 (1.90s): "Then my brother climbed out into the sun."
    add("51", head=3, shot="low_angle", subject={"at": [18.5, -0.4, 2.9], "h": 2.6, "facing": 0, "min_d": 3.6}, fov=46, azimuth=180, azimuth_to=186, elevation=-6, elevation_to=-2, size="medium",
        card="From the north side of the mouth: up the ladder he comes, out of the dark into the light, Mom and the kid behind him",
        figs={**crowd, "mom": at(MOM_S, 192, look=[18.5, 1.2, 2.5]), "kid": at(KID_S, 177, look=[18.5, 1.2, 2.5]),
              "bro": {"keys": [{"f": 0, "at": [18.5, -1.9, 2.5], "facing": 180}, {"f": "@climbed - 8", "at": [18.5, 0.0, 2.5], "facing": 180},
                               {"f": "@climbed + 10", "at": BRO_OUT, "facing": -27, "gait": "walk"},
                               {"f": "@climbed + 13", "at": BRO_OUT, "facing": 200, "look": "cam"},
                               {"f": "end", "at": BRO_OUT, "facing": 200, "look": "cam"}]}},
        acts={**WATCH(), "bro": [expr("worried"), act("climb", 0, target=[18.5, -0.6, 3.0], len=44, every=4, height=0), expr("happy_tears", "@sun")],
              "mom": [expr("worried", 0, wf("51", "sun")), expr("shock", "@sun")], "kid": [expr("sad", 0, wf("51", "sun")), expr("happy", "@sun")]},
        raw=SUNG(mudTints={"bro": [[0, 0.7]]}, tags=[f"airborne:bro@0-{wf('51', 'climbed') + 10}"]),
        compose={"see": [{"id": "bro", "f": [0, "end"]}], "open": False})

    # 52 (1.20s): "Mom said his name."
    add("52", head=3, shot="closeup", subject="face:mom", fov=40, azimuth=38, azimuth_to=30, elevation=8,
        card="From the mouth again: Mom's hands come down. She says a name",
        figs={**crowd, "mom": at(MOM_S, 238, look=[BRO_OUT[0], 1.5, BRO_OUT[2]]), "kid": at(KID_S, 177), "bro": at(BRO_OUT, 200, look="mom")},
        acts={**WATCH("shock"), "mom": [expr("shock"), expr("happy_tears", "@name"), act("talk", "@said", len=16)],
              "bro": [expr("happy_tears")], "kid": [expr("happy")]},
        raw=SUNG(mudTints={"bro": [[0, 0.7]]}),
        compose={"see": [{"id": "mom", "f": [0, "end"]}], "open": False})

    # 53 (1.63s): "Everyone remembered him at once."
    add("53", head=3, shot="high_angle", subject={"targets": ["baker", "npc1"], "facing": 0, "pad": 0.4, "min_d": 4.2}, fov=46, azimuth=26, azimuth_to=14, elevation=22, elevation_to=18,
        card="Every face changes at the same moment: a star over each head",
        figs={**crowd, "mom": at(MOM_S, 238, look=[BRO_OUT[0], 1.5, BRO_OUT[2]]), "kid": at(KID_S, 177), "bro": at(BRO_OUT, 200, look="mom")},
        acts={**WATCH("shock"), "baker": [expr("shock", 0, 14), expr("happy", "@at + 2"), act("wave", "@remembered + 6", side="l", len=30)],
              "npc1": [expr("shock", 0, 14), expr("happy", "@at + 2"), act("wave", "@remembered + 8", side="r", len=30)],
              "mom": [expr("happy_tears", "@at + 2")], "kid": [expr("happy", "@at + 2")], "bro": [expr("happy_tears")]},
        raw=SUNG(mudTints={"bro": [[0, 0.7]]},
                 glints=[{"actor": w, "f": f"@remembered + {2 + 3 * i}", "mode": "realise"} for i, w in enumerate(("baker", "npc1", "eld1", "eld2", "npc2", "mom", "kid"))]),
        compose={"see": [{"id": "baker", "f": [0, "end"]}], "open": False})

    # 54 (1.43s): "She ran and held on to both of us."
    add("54", head=3, shot="two_shot", subject={"targets": ["kid", "bro"], "facing": 0, "pad": 0.4, "min_d": 4.2}, fov=46, azimuth=6, azimuth_to=-6, elevation=12, elevation_to=15, headroom=0.22,
        card="Mom runs in and wraps both of them up; the brothers' faces over her shoulders",
        figs={**crowd,
              "mom": {"keys": [{"f": 0, "at": MOM_S, "facing": 238}, {"f": "@ran", "at": MOM_S, "facing": -73, "gait": "run"},
                               {"f": "@held", "at": [18.6, 0.0, 5.2], "facing": 180}, {"f": "end", "at": [18.6, 0.0, 5.2], "facing": 180}]},
              "kid": {"keys": [{"f": 0, "at": KID_S, "facing": 177}, {"f": "@held - 8", "at": KID_S, "facing": 130, "gait": "walk"},
                               {"f": "@held - 2", "at": [17.9, 0.0, 4.5], "facing": 0}, {"f": "end", "at": [17.9, 0.0, 4.5], "facing": 0, "look": "cam"}]},
              "bro": {"keys": [{"f": 0, "at": BRO_OUT, "facing": 200}, {"f": "@held - 8", "at": BRO_OUT, "facing": -10, "gait": "walk"},
                               {"f": "@held - 2", "at": [19.3, 0.0, 4.5], "facing": 0}, {"f": "end", "at": [19.3, 0.0, 4.5], "facing": 0, "look": "cam"}]}},
        acts={"mom": [expr("happy_tears"), act("lift", "@held", len=999), act("crouch", "@held + 4", len=999)],
              "kid": [expr("happy_tears"), act("lift", "@held + 6", len=999)],
              "bro": [expr("happy_tears"), act("lift", "@held + 6", len=999)], **{w: [expr("happy")] for w in crowd}},
        raw=SUNG(mudTints={"bro": [[0, 0.7]]}, fadeBlack=[["end-6", 0.0], ["end", 1.0]]),
        compose={"see": [{"id": "kid", "f": ["@held", "end"]}, {"id": "bro", "f": ["@held", "end"]}], "open": False})

    # =========================================================================
    # THE NEXT MORNING (55-57): cut #3
    # =========================================================================

    # 55 (1.97s): "The next morning, Mom set out two plates."
    add("55", set_name=DAY, cut=True, shot="wide", subject={"targets": ["kid", "bro"], "facing": 0, "pad": 0.6, "min_d": 3.8}, fov=52, azimuth=-10, azimuth_to=10, elevation=12, elevation_to=8, headroom=0.24,
        card="CUT. The same kitchen, the same morning as the first frame, with one difference: the third place is taken",
        figs={"mom": {"keys": [{"f": 0, "at": [-15.3, 0.0, 1.75], "facing": 0, "look": [PLATE_A[0], 1.1, PLATE_A[2]]},
                               {"f": "@two - 14", "at": [-14.8, 0.0, 1.75], "facing": 0, "gait": "walk"}, {"f": "end", "at": [-14.8, 0.0, 1.75], "facing": 0, "look": "cam"}]},
              "kid": at(KID_P, -6, look="cam"), "bro": at(BRO_P, 8, look="cam")},
        acts={"mom": [expr("happy"), act("place", "@set", target=[PLATE_A[0], 0.62, PLATE_A[2]], len=10), act("place", "@two", target=[PLATE_B[0], 0.62, PLATE_B[2]], len=10)],
              "kid": [expr("happy")], "bro": [expr("happy"), act("sitTap", "@morning", len=30)]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}, {"id": "plate-b", "item": "bowl", "at": PLATE_B},
               {"id": "bowl-mom", "item": "bowl", "heldBy": "mom"}],
        raw={"waves": [NO_BOARDS, PIT_DARK], "props": dict([plate("plate-a", PLATE_A, show="@set + 4"), plate("plate-b", PLATE_B, show="@two + 2")]),
             "held": {"mom": [{"f": 0, "item": "bowl-mom"}, {"f": "@set + 6", "item": "bowl-mom"}, {"f": "@two + 2", "item": None}]}},
        compose={"see": [{"id": "bro", "f": [0, "end"]}, {"id": "mom", "f": [0, "end"]}], "open": True})

    # 56 (1.60s): "The mine kept him for twelve days."
    add("56", shot="closeup", subject="bro", fov=42, azimuth=-12, azimuth_to=10, elevation=6, min_d=2.5,
        card="The brother looks down at his own hands, as if checking he is the one who came back",
        figs={"mom": at([-14.8, 0.0, 1.75], 40, look="bro"), "kid": at(KID_P, -4, look="bro"), "bro": at(BRO_P, 6, look=[BRO_P[0], 1.0, 2.5])},
        acts={"bro": [expr("happy", 0, 30), expr("neutral", "@twelve"), act("lookHands", "@kept", len=50)],
              "kid": [expr("happy", 0, 40), expr("neutral", "@twelve")], "mom": [expr("happy"), act("headDrop", "@twelve", len=40)]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}, {"id": "plate-b", "item": "bowl", "at": PLATE_B}],
        raw={"waves": [NO_BOARDS, PIT_DARK], "props": dict([plate("plate-a", PLATE_A), plate("plate-b", PLATE_B)])},
        compose={"see": [{"id": "bro", "f": [0, "end"]}], "open": False})

    # 57 (1.83s): "It couldn't keep him from breakfast."
    add("57", shot="medium", subject={"targets": ["kid", "bro"], "facing": 0, "pad": 0.5, "min_d": 3.4}, fov=48, azimuth=10, azimuth_to=-8, elevation=9,
        card="He eats. The kid grins at the lens. Mom holds them both. Black",
        figs={"mom": {"keys": [{"f": 0, "at": [-14.8, 0.0, 1.75], "facing": 40}, {"f": "@couldn't", "at": [-14.95, 0.0, 1.45], "facing": 0}]},
              "kid": {"keys": [{"f": 0, "at": KID_P, "facing": -4}, {"f": "@breakfast", "at": KID_P, "facing": 0, "look": "cam"}]},
              "bro": {"keys": [{"f": 0, "at": BRO_P, "facing": 6, "look": [BRO_P[0], 1.0, 2.5]}, {"f": "@breakfast + 8", "at": BRO_P, "facing": 6, "look": "cam"}]}},
        acts={"bro": [expr("neutral"), expr("happy", "@keep"), act("drink", 0, len=34), act("thumbsUp", "@breakfast + 8", len=26)],
              "kid": [expr("neutral"), expr("happy", "@couldn't"), act("bounce", "@breakfast", n=1, hop=0.2, len=14)],
              "mom": [expr("happy_tears"), act("lift", "@couldn't + 8", len=999)]},
        props=[{"id": "plate-a", "item": "bowl", "at": PLATE_A}, {"id": "plate-b", "item": "bowl", "at": PLATE_B}],
        raw={"waves": [NO_BOARDS, PIT_DARK], "props": dict([plate("plate-a", PLATE_A), plate("plate-b", PLATE_B)]),
             "fadeBlack": [["end-10", 0.0], ["end", 1.0]]},
        compose={"see": [{"id": "bro", "f": [0, "end"]}], "open": False})

    sb.write(proj_dir)


if __name__ == "__main__":
    main()
