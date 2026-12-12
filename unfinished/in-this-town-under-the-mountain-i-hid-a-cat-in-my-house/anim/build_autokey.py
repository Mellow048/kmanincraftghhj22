#!/usr/bin/env python3
"""Original shot choreography for `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`.

Anime adaptation of the owner's script (narration is the manga; these shots are the film):
baby creeper kid delivers gunpowder in an underground creeper cave village, rescues a wet
cat at the cave mouth with a box (scared the whole time, shown not narrated), hides her,
she escapes into the square, the elder's First Fall grief surfaces, a lost kid player
reclaims his cat, and the kid leaves fish at the gate just in case.
One narration line = one shot. Sets: cave (interior village) and mouth (sunset ledge).
Cuts only at 06 (cave->mouth), 20 (mouth->cave), 83 (cave->mouth gate).
The cat is a real animated cat mob (OcelotModel/CatModel, tail sway, ear flicks, wet shiver, sit);
carried shots use the held fx:cat sprite, the only shot left that needs it.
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

CAST = {
    "kid": {"mob": "creeper", "baby": True, "h": 0.9},
    "mum": {"mob": "creeper", "h": 1.9},
    "elder": {"mob": "creeper", "h": 2.2, "scale": 1.18},
    "adult1": {"mob": "creeper", "h": 1.9},
    "adult2": {"mob": "creeper", "h": 1.9},
    "adult3": {"mob": "creeper", "h": 2.1},
    "playerkid": {"mob": "player", "skin": "wide/itt_red", "h": 2.3, "scale": 1.3},
    # the past player of the First Fall and Elder Hiss's big brother (memory only)
    "pastplayer": {"mob": "player", "skin": "wide/itt_red", "h": 1.9},
    "brother": {"mob": "creeper", "h": 2.1},
    # the cat is a real cat mob; the red skin is the orange cat of the media
    "cat": {"mob": "cat", "variant": "entity/cat/red", "h": 0.62},
}

RAIN = {"storm": {"keys": [[0, 0.55], ["end", 0.45]]}}
CAT = lambda x, z, f=0: {"cat": {"item": "fx:cat", "at": [x, 0, z], "facing": f, "scale": 1.7}}
FLASH = {"flashback": [[0, 1.0], ["end", 1.0]]}


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="cave")
    C, M = "cave", "mouth"

    # The old fx:cat marker now lifts into the animated cat mob: a static marker becomes a sitting cat that looks at
    # camera; shots that need the cat on the move pass an explicit "cat" fig (walk/keys) and their own cat acts.
    _add_shot = sb.add_shot
    def add_shot(sid, **kw):
        raw = dict(kw.get("raw") or {})
        fx = raw.get("fxProps")
        made_cat = False
        if isinstance(fx, dict) and "cat" in fx:
            marker = fx["cat"]
            figs = dict(kw.get("figs") or {})
            if "cat" not in figs:
                figs["cat"] = {"at": [float(marker["at"][0]), 0.0, float(marker["at"][2])],
                               "facing": float(marker.get("facing", 0)), "look": "cam"}
                made_cat = True
            kw["figs"] = figs
            rest = {k: v for k, v in fx.items() if k != "cat"}
            if rest:
                raw["fxProps"] = rest
            else:
                raw.pop("fxProps", None)
            kw["raw"] = raw
        if made_cat:
            acts = dict(kw.get("acts") or {})
            if not any(a.get("kind") == "sit" for a in acts.get("cat", [])):
                acts["cat"] = [{"kind": "sit", "f": 0}, *acts.get("cat", [])]
                kw["acts"] = acts
        # Camera azimuths in this builder are signed for the south (+Z) corridor: a west-facing actor
        # (+90) needs a positive relative azimuth and an east-facing actor (-90) a negative one, or
        # cam_director puts the lens on the north/behind side. Flip the small authored angles to match.
        _figs0 = kw.get("figs") or {}
        _subj0 = kw.get("subject")
        _fid0 = None
        if isinstance(_subj0, str):
            _fid0 = _subj0[5:] if _subj0.startswith("face:") else (_subj0[4:].split(",")[0].strip() if _subj0.startswith("two:") else _subj0)
        def _flip(az, facing):
            if isinstance(az, (int, float)) and isinstance(facing, (int, float)) and abs(az) <= 30:
                if facing > 45 and az < 0:
                    return -az
                if facing < -45 and az > 0:
                    return -az
            return az
        _face0 = (_figs0.get(_fid0) or {}).get("facing") if _fid0 else None
        # Eyeline integrity: travelling/profile figures look at their reach target, nearest partner,
        # or destination — never into the lens (front-on "look cam" spam). Tight reactions keep "cam".
        if kw.get("shot") not in ("face_closeup", "reaction_closeup", "ecu_eye", "closeup"):
            _acts0 = kw.get("acts") or {}
            _see0 = [it.get("id") for it in ((kw.get("compose") or {}).get("see") or []) if isinstance(it, dict)]
            def _start0(fs):
                if isinstance(fs.get("at"), list):
                    return fs["at"]
                _w = fs.get("walk") or {}
                if _w.get("via"):
                    return _w["via"][0]
                if fs.get("keys"):
                    return fs["keys"][0].get("at")
                return None
            for _fid, _fs in list(_figs0.items()):
                if _fs.get("look") != "cam":
                    continue
                _p0 = _start0(_fs)
                _tgt = None
                for _a in _acts0.get(_fid, []):
                    if _a.get("kind") in ("reach", "point", "place") and isinstance(_a.get("target"), list):
                        _tgt = _a["target"]
                        break
                if _tgt is None and _p0 is not None:
                    _best, _bd = None, 3.5
                    for _oid, _ofs in _figs0.items():
                        if _oid == _fid:
                            continue
                        _op = _start0(_ofs)
                        if _op is None:
                            continue
                        _dd = math.hypot(_op[0] - _p0[0], _op[2] - _p0[2])
                        if _dd < _bd:
                            _best, _bd = _oid, _dd
                    if _best:
                        _tgt = _best
                if _tgt is None:
                    _w0 = _fs.get("walk") or {}
                    if _w0.get("via") and len(_w0["via"]) >= 2:
                        _end = _w0["via"][-1]
                        _tgt = [_end[0], _end[1] + 0.8, _end[2]]
                if _tgt is None:
                    for _sid2 in _see0:
                        if _sid2 and _sid2 != _fid and _sid2 in _figs0:
                            _tgt = _sid2
                            break
                if _tgt is not None:
                    _figs0[_fid]["look"] = _tgt
            kw["figs"] = _figs0
        # BIG held packages (creepers have no hands: the barrel rides at the mouth, near head-size)
        # and Elder Hiss's white beard (held white block at the chin; absent in the young-elder flashback).
        _props0 = list(kw.get("props") or [])
        for _p in _props0:
            if isinstance(_p, dict) and _p.get("heldBy") == "kid" and _p.get("block") == "barrel":
                _p.setdefault("scale", 1.7)
            if isinstance(_p, dict) and _p.get("id") == "box" and _p.get("at") is not None:
                _p.setdefault("scale", 1.25)
        if "elder" in _figs0 and sid not in ("73", "74", "75", "76", "56", "87") and not any(_p.get("heldBy") == "elder" for _p in _props0 if isinstance(_p, dict)):
            _props0.append({"id": "elderstick", "item": "stick", "scale": 0.55, "heldBy": "elder"})
        if _props0:
            kw["props"] = _props0
        if "azimuth" in kw:
            kw["azimuth"] = _flip(kw["azimuth"], _face0)
        if "azimuth_to" in kw:
            kw["azimuth_to"] = _flip(kw["azimuth_to"], _face0)
        _co = kw.get("cam_overrides")
        if isinstance(_co, dict):
            _co = dict(_co)
            if "shots" in _co:
                _parts = []
                for _p in _co["shots"]:
                    _p = dict(_p)
                    _ps = _p.get("subject")
                    _pf = _face0
                    if isinstance(_ps, dict) and isinstance(_ps.get("facing"), (int, float)):
                        _pf = _ps["facing"]
                    elif isinstance(_ps, str) and _ps in _figs0:
                        _pf = (_figs0.get(_ps) or {}).get("facing", _pf)
                    if "azimuth" in _p:
                        _p["azimuth"] = _flip(_p["azimuth"], _pf)
                    if "azimuthTo" in _p:
                        _p["azimuthTo"] = _flip(_p["azimuthTo"], _pf)
                    if _p.get("move") != "cut" and "blend" not in _p:
                        _p["blend"] = 0.12
                    _parts.append(_p)
                _co["shots"] = _parts
            kw["cam_overrides"] = _co
        # Street travel reads in PROFILE from the south (+Z) corridor (template grammar), not front-on:
        # an east/west-walking live subject tracks from due south (~±80° relative azimuth) so the
        # street, houses and destination stay in frame. Tight reactions keep their authored front angle.
        _TIGHT = ("face_closeup", "reaction_closeup", "ecu_eye", "closeup")
        _fspec0 = (_figs0.get(_fid0) or {}) if _fid0 else {}
        _via0 = ((_fspec0.get("walk") or {}).get("via") or [])
        _horiz = (len(_via0) >= 2 and abs(_via0[-1][0] - _via0[0][0]) > 1.0
                  and abs(_via0[-1][0] - _via0[0][0]) >= abs(_via0[-1][2] - _via0[0][2]))
        _co_now = kw.get("cam_overrides") or {}
        if _horiz and kw.get("shot") not in _TIGHT and not (isinstance(_co_now, dict) and "subject" in _co_now):
            _fc0 = _fspec0.get("facing")
            _az0 = -80 if (isinstance(_fc0, (int, float)) and _fc0 < 0) else 80
            _az20 = -72 if _az0 < 0 else 72
            if isinstance(_co_now, dict) and "shots" in _co_now:
                _parts2 = []
                for _p in _co_now["shots"]:
                    _p = dict(_p)
                    if _p.get("move") == "track" and _p.get("subject") in (None, _fid0) and not (isinstance(_p.get("azimuth"), (int, float)) and abs(_p["azimuth"]) > 30):
                        _p["azimuth"] = _az0
                        _p["azimuthTo"] = _az20
                    _parts2.append(_p)
                _co_now = {**_co_now, "shots": _parts2}
                kw["cam_overrides"] = _co_now
            elif not (isinstance(_co_now, dict) and "shots" in _co_now):
                kw["azimuth"] = _az0
                kw["azimuth_to"] = _az20
        if not kw.get("cut"):
            kw.setdefault("blend", 0.12)
        _add_shot(sid, **kw)
    sb.add_shot = add_shot

    # 01 HOOK: "everyone here is a creeper" — the whole town in frame 0, kid delivering through the middle.
    sb.add_shot("01", set_name=C, subject="kid", shot="wide", fov=60, fov_to=56,
        card="Hook=everyone is a creeper: mum, elder, neighbours + kid with package | Size=wide group, south corridor | Continuity=kid west-to-east through the group",
        figs={
            "kid": {"walk": {"via": [[-5.2, 0.0, 4.5], [-3.0, 0.0, 4.4]], "frames": [0, 52]}, "facing": -90, "look": [0.0, 0.9, 8.0]},
            "mum": {"at": [0.5, 0.0, 2.6], "facing": -100, "look": "kid"},
            "elder": {"at": [-2.0, 0.0, 3.2], "facing": -80, "look": "kid"},
            "adult1": {"at": [-4.5, 0.0, 2.4], "facing": -60, "look": "kid"},
            "adult2": {"at": [1.2, 0.0, 3.0], "facing": 100, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "wave", "f": 12, "side": "r", "len": 24}, {"kind": "bounce", "f": 4, "n": 1, "every": 1, "hop": 0.12}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "mum": [{"kind": "wave", "f": 20, "side": "r", "len": 26}],
            "elder": [{"kind": "nod", "f": 26, "len": 20}],
        },
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [
            {"shot": "closeup", "move": "push", "subject": "kid", "start": 0, "end": "@everyone", "size": "medium", "sizeTo": "medium", "azimuth": -38, "azimuthTo": -30, "fov": 46, "fovTo": 42},
            {"shot": "wide", "move": "hold", "subject": {"at": [-1.8, 0.7, 3.4], "facing": 0, "h": 2.2, "min_d": 12.0}, "start": "@everyone", "size": "wide", "azimuth": -8, "azimuthTo": 0, "fov": 60, "fovTo": 56, "headroom": 0.3, "blend": 0.35}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "mum", "f": ["@everyone", "end"]}, {"id": "elder", "f": ["@everyone", "end"]}], "open": False})

    # 02 Under the mountain: cavern scale — houses carved under the rock ceiling, town below.
    sb.add_shot("02", set_name=C, subject="kid", shot="wide", fov=62, fov_to=58,
        card="Purpose=under-the-mountain cavern world | Size=wide elevated | Continuity=kid east past houses, creepers at doorways",
        figs={
            "kid": {"walk": {"via": [[-3.0, 0.0, 4.4], [1.1, 0.0, 4.35]], "frames": [0, 41]}, "facing": -90, "look": "cam"},
            "adult1": {"at": [-4.5, 0.0, 2.4], "facing": -60, "look": "kid"},
            "mum": {"at": [0.5, 0.0, 2.6], "facing": -100, "look": "kid"},
            "elder": {"at": [-2.0, 0.0, 3.2], "facing": -80, "look": "kid"},
            "adult2": {"walk": {"via": [[1.2, 0.0, 3.0], [6.5, 0.0, 2.9]], "frames": [6, 41]}, "facing": -90, "look": "kid"},
        },
        acts={"kid": [{"kind": "bounce", "f": 14, "n": 2, "every": 13, "hop": 0.15}], "adult1": [{"kind": "wave", "f": 20, "side": "l", "len": 22}]},
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"subject": {"at": [-0.5, 1.2, 2.4], "facing": 0, "h": 3.4, "min_d": 15.0}, "elevation": 10, "elevationTo": 8, "fov": 62, "fovTo": 58},
        compose={"see": [{"id": "kid", "f": [6, "end"]}, {"id": "mum", "f": [6, "end"]}], "open": False})

    # 03 Delivery: kid carries the big package east to adult2's door, handoff, gate arch ahead.
    sb.add_shot("03", set_name=C, subject="kid", shot="medium", fov=52, fov_to=48,
        card="Purpose=gunpowder delivery handoff at east doorway, package stack visible | Size=medium side-track | Continuity=kid east to adult2, cave gate ahead",
        figs={
            "kid": {"walk": {"via": [[1.1, 0.0, 4.35], [7.5, 0.0, 4.35]], "frames": [0, 64]}, "facing": -90, "look": [20.0, 0.8, 4.0]},
            "adult2": {"at": [8.6, 0.0, 2.9], "facing": 68, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": 44, "target": [8.6, 0.8, 2.9], "len": 22}, {"kind": "expr", "f": 30, "expr": "worried"}],
            "adult2": [{"kind": "reach", "f": 50, "target": [7.5, 0.8, 4.3], "len": 20}, {"kind": "nod", "f": 18, "len": 18}],
        },
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid"},
               {"id": "pkg1", "block": "barrel", "at": [7.6, 0.0, 2.2], "facing": 0},
               {"id": "pkg2", "block": "barrel", "at": [7.6, 1.0, 2.2], "facing": 0}],
        cam_overrides={"shots": [{"shot": "medium", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.32, "sizeTo": 0.36, "azimuth": -78, "azimuthTo": -70, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 04 Heard a meow outside: freeze mid-delivery near the gate, look UP toward the arch.
    sb.add_shot("04", set_name=C, subject="kid", shot="medium",
        card="Purpose=meow heard from the gate, freeze and look up east | Size=medium profile | Continuity=kid stops east-street, package in mouth, arch ahead",
        figs={"kid": {"at": [7.5, 0.0, 4.35], "facing": -90, "look": [20.0, 2.6, -3.0]}},
        acts={"kid": [{"kind": "expr", "f": "@meow", "expr": "shock"}, {"kind": "armsUp", "f": "@meow", "len": 20}, {"kind": "headShake", "f": "@outside", "len": 20}]},
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"subject": "kid", "azimuth": -78, "azimuthTo": -70, "fov": 46, "fovTo": 42},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 05 Meow meow meow: kid looks up-east, then CUT to the cave entrance the sound came from.
    sb.add_shot("05", set_name=C, subject="kid", shot="reaction_closeup",
        card="Purpose=meow x3: look up, then cut to the cave gate entrance | Size=reaction + entrance wide | Continuity=kid east-street to gate arch",
        figs={"kid": {"at": [7.5, 0.0, 4.35], "facing": -80, "look": [20.0, 2.6, -3.0]}},
        acts={"kid": [{"kind": "expr", "f": "@meow", "expr": "worried"}, {"kind": "headShake", "f": "@meow", "len": 16}]},
        props=[{"id": "powder", "block": "barrel", "heldBy": "kid"}],
        raw={"tags": ["ignore:kid@45-end"]},
        cam_overrides={"shots": [
            {"shot": "reaction_closeup", "subject": "kid", "start": 0, "end": "@meow#2", "azimuth": -14, "azimuthTo": 8, "fov": 42, "fovTo": 38},
            {"shot": "wide", "move": "cut", "subject": {"at": [20.0, 1.2, -4.0], "facing": 0, "h": 4.5, "min_d": 11.0}, "start": "@meow#2", "size": "wide", "azimuth": -10, "azimuthTo": 6, "fov": 58, "fovTo": 54, "headroom": 0.3}]},
        compose={"see": [{"id": "kid", "f": [4, "@meow#2"]}], "open": False})

    # 06 Curious: kid comes out of the cave mouth, climbs to the arch entrance, looks west. (CUT to mouth)
    sb.add_shot("06", set_name=M, cut=True, subject="kid", shot="wide", fov=58, fov_to=54,
        card="Purpose=curious, exits the cave mouth to the arch entrance | Size=wide follow-rear | Continuity=kid south-to-north into the arch, gaze west",
        figs={
            "kid": {"keys": [
                {"at": [6.0, 0.0, 4.2], "f": 0, "facing": 180, "gait": "walk"},
                {"at": [5.5, 0.0, -0.5], "f": 30, "facing": 140, "gait": "walk"},
                {"at": [4.2, 0.0, -1.6], "f": "end", "facing": 95, "gait": "walk"},
            ], "look": [-7.0, 0.5, -5.5]},
        },
        acts={"kid": [{"kind": "expr", "f": "@curious", "expr": "worried"}]},
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60)},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": 120, "azimuthTo": 100, "fov": 58, "fovTo": 54, "headroom": 0.3}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 07 Tiny cat under the tree in the rain: OTS from behind the kid at the arch reveals her.
    sb.add_shot("07", set_name=M, subject="kid", shot="medium",
        card="Purpose=OTS reveal: tiny wet cat under the tree across the ledge | Size=over-shoulder medium | Continuity=kid at arch mouth turned west, cat distant under canopy",
        figs={
            "kid": {"keys": [
                {"at": [4.2, 0.0, -1.6], "f": 0, "facing": 120},
                {"at": [4.2, 0.0, -1.6], "f": 12, "facing": 95, "gait": "walk"},
                {"at": [1.8, 0.0, -2.4], "f": "end", "facing": 95, "gait": "walk"},
            ], "look": [-7.0, 0.5, -5.5]},
        },
        acts={"kid": [{"kind": "headDrop", "f": "@rain", "len": 26}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60)},
        cam_overrides={"shots": [
            {"shot": "medium", "move": "hold", "subject": {"at": [3.1, 0.5, -1.8], "facing": 0, "h": 1.3, "min_d": 6.0}, "start": 0, "end": "@rain", "size": "medium", "azimuth": -10, "azimuthTo": -4, "fov": 52, "fovTo": 48},
            {"shot": "wide", "move": "cut", "subject": {"at": [-6.5, 0.5, -4.5], "facing": 0, "h": 1.4, "min_d": 7.0}, "start": "@rain", "size": "wide", "azimuth": -8, "azimuthTo": 0, "fov": 58, "fovTo": 54, "headroom": 0.3}]},
        compose={"see": [{"id": "kid", "f": [4, "@rain"]}, {"id": "cat", "f": ["@rain", "end"], "min": 0.05}], "open": False})

    # 08 Shivering, fur all wet: CUT to the cat close under the tree, rain dripping off the canopy.
    sb.add_shot("08", set_name=M, subject="cat", shot="three_quarter",
        card="Purpose=shivering wet cat shown close under the tree | Size=close three-quarter | Continuity=cat solo, twitch shiver on @wet",
        figs={"cat": {"at": [-7.0, 0.0, -5.5], "facing": -60, "look": "cam"}},
        acts={"cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@wet", "len": 70}]},
        raw={**RAIN, "tags": ["block_ecu"]},
        cam_overrides={"shots": [{"shot": "three_quarter", "move": "hold", "subject": {"at": [-7.0, 0.2, -5.5], "facing": 0, "h": 0.62, "min_d": 3.4}, "start": 0, "end": "end", "size": "close", "azimuth": -10, "azimuthTo": 6, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "cat", "f": [4, "end"], "min": 0.08}], "open": False})

    # 09 Cats scare creepers: kid dry under the arch lintel, WHOLE BODY trembling at the sight.
    sb.add_shot("09", set_name=M, subject="kid", shot="medium",
        card="Purpose=scared of cats, whole body shaking under the arch | Size=medium | Continuity=kid at arch mouth, cat distant west",
        figs={"kid": {"at": [6.8, 0.0, -5.3], "facing": 90, "look": [-7.0, 0.5, -5.5]}},
        acts={"kid": [{"kind": "expr", "f": "@scare", "expr": "worried"}, {"kind": "headShake", "f": "@shaking", "len": 28}, {"kind": "bounce", "f": "@shaking", "n": 6, "every": 5, "hop": 0.035}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.0, 0.5, -5.2], "facing": 0, "h": 1.2, "min_d": 3.8}, "start": 0, "end": "end", "size": "medium", "azimuth": -6, "azimuthTo": 0, "fov": 52, "fovTo": 48}]},
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 10 Wanted to run back inside: kid backs north into the tunnel shadow, glancing at her.
    sb.add_shot("10", set_name=M, subject="kid", shot="three_quarter",
        card="Purpose=wants to run back inside | Size=medium | Continuity=kid retreats into the arch dark, stops",
        figs={"kid": {"walk": {"via": [[6.8, 0.0, -5.3], [7.6, 0.0, -5.6]], "frames": [0, 32]}, "facing": 180, "look": [-7.0, 0.5, -5.5]}},
        acts={"kid": [{"kind": "headDrop", "f": "@inside", "len": 26}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.0, 0.5, -5.2], "facing": 0, "h": 1.2, "min_d": 3.8}, "start": 0, "end": "end", "size": "medium", "azimuth": -6, "azimuthTo": 0, "fov": 52, "fovTo": 48}]},
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 11 Cold and wet, she needed help: kid turns at the arch, CUT to him crossing the ledge west.
    sb.add_shot("11", set_name=M, subject="kid", shot="medium",
        card="Purpose=cold wet cat needs help, he turns and crosses to her | Size=medium, cut mid-walk | Continuity=turn at arch, cut to ledge crossing, stop 6m short",
        figs={"kid": {"keys": [
            {"at": [7.6, 0.0, -5.6], "f": 0, "facing": 180},
            {"at": [7.4, 0.0, -5.2], "f": 8, "facing": 55, "gait": "walk"},
            {"at": [6.5, 0.0, -3.0], "f": 16, "facing": 80, "gait": "walk"},
            {"at": [1.5, 0.0, -1.0], "f": 17, "facing": 90, "gait": "walk"},
            {"at": [-1.0, 0.0, 0.8], "f": "end", "facing": 100, "gait": "walk"},
        ], "look": [-7.0, 0.5, -5.5]}},
        acts={"kid": [{"kind": "reach", "f": "@help", "target": [-7.0, 0.5, -5.5], "len": 28}, {"kind": "expr", "f": "@cold", "expr": "worried"}]},
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60)},
        cam_overrides={"shots": [
            {"shot": "medium", "move": "track", "subject": "kid", "start": 0, "end": 17, "size": 0.4, "sizeTo": 0.36, "azimuth": 160, "azimuthTo": 150, "fov": 50, "fovTo": 48},
            {"shot": "medium", "move": "cut", "subject": {"at": [0.2, 0.5, -0.7], "facing": 0, "h": 1.3, "min_d": 7.0}, "start": 17, "size": "medium", "azimuth": -8, "azimuthTo": 0, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 12 Too scared to get close: kid stops 6m short, reach hovering, cat far under the tree.
    sb.add_shot("12", set_name=M, subject="kid", shot="three_quarter",
        card="Purpose=too scared to get close, fear distance visible | Size=medium two-pane | Continuity=kid east reaching west, cat under tree west",
        figs={"kid": {"at": [-1.0, 0.0, 0.8], "facing": 135, "look": [-7.0, 0.5, -5.5]}},
        acts={"kid": [{"kind": "reach", "f": "@close", "target": [-7.0, 0.5, -5.5], "len": 36}, {"kind": "headShake", "f": "@scared", "len": 22}, {"kind": "expr", "f": "@scared", "expr": "worried"}]},
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60)},
        cam_overrides={"shots": [
            {"shot": "medium", "move": "hold", "subject": {"at": [-1.0, 0.5, 0.8], "facing": 0, "h": 1.2, "min_d": 6.0}, "start": 0, "end": "@scared", "size": "medium", "azimuth": -8, "azimuthTo": -2, "fov": 52, "fovTo": 48},
            {"shot": "wide", "move": "cut", "subject": {"at": [-6.5, 0.5, -4.5], "facing": 0, "h": 1.6, "min_d": 9.0}, "start": "@scared", "size": "wide", "azimuth": -8, "azimuthTo": 0, "fov": 58, "fovTo": 54, "headroom": 0.3}]},
        compose={"see": [{"id": "kid", "f": [4, "@scared"]}, {"id": "cat", "f": ["@scared", "end"], "min": 0.05}], "open": False})

    # 13 Idea! (excited spark)
    sb.add_shot("13", set_name=M, subject="kid", shot="face_closeup",
        card="Purpose=idea spark | Size=face close-up | Continuity=solo kid, badge pops",
        figs={"kid": {"at": [-1.0, 0.0, 0.8], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@idea", "expr": "excited"}, {"kind": "badge", "f": "@idea", "len": 26, "badge": "!"}]},
        raw=RAIN,
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 14 Runs back to his house in the cave (north into the mouth arch).
    sb.add_shot("14", set_name=M, subject="kid", shot="wide", azimuth=16, azimuth_to=10,
        card="Purpose=runs back inside for a box | Size=wide tracking | Continuity=kid sprints north into the dark arch",
        figs={"kid": {"keys": [
            {"at": [-1.0, 0.0, 0.8], "f": 0, "facing": -55, "gait": "run"},
            {"at": [1.2, 0.0, 2.2], "f": 20, "facing": -80, "gait": "run"},
            {"at": [6.2, 0.0, 0.5], "f": 21, "facing": -165, "gait": "run"},
            {"at": [7.2, 0.0, -3.4], "f": "end", "facing": -165, "gait": "run"},
        ], "look": [7.2, 0.8, -3.4]}},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "excited"}]},
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60)},
        cam_overrides={"shots": [
            {"shot": "wide", "move": "hold", "subject": {"at": [3.2, 0.7, 1.2], "facing": 0, "h": 2.2, "min_d": 11.0}, "start": 0, "end": 21, "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 62, "fovTo": 58, "headroom": 0.3},
            {"shot": "wide", "move": "cut", "subject": {"at": [6.8, 0.7, -1.0], "facing": 0, "h": 2.0, "min_d": 10.0}, "start": 21, "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 58, "fovTo": 54, "headroom": 0.3}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 15 Finds a big box at home (cave interior, kid house front).
    sb.add_shot("15", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=found a big box at home | Size=medium | Continuity=kid at his house doorway west end",
        figs={"kid": {"walk": {"via": [[-8.0, 0.0, 4.4], [-12.5, 0.0, 3.4]], "frames": [0, 38]}, "facing": 90, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@box", "target": [-14.0, 0.8, 3.0], "len": 26}, {"kind": "expr", "f": "@found", "expr": "happy"}]},
        props=[{"id": "box", "block": "barrel", "at": [-14.0, 0.0, 3.0], "facing": 0}],
        cam_overrides={"shots": [{"shot": "medium", "move": "cut", "subject": "kid", "start": 0, "end": 2, "azimuth": 14, "azimuthTo": 14, "fov": 46, "fovTo": 46}, {"shot": "medium", "subject": "kid", "start": 2, "end": "@box", "azimuth": 45, "azimuthTo": 38, "fov": 46, "fovTo": 42}, {"shot": "medium", "subject": "kid", "start": "@box", "size": 0.5, "azimuth": 40, "azimuthTo": 32, "fov": 48, "fovTo": 44}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 16 Runs back outside, rain still falling (out of the arch, then west).
    sb.add_shot("16", set_name=M, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10,
        card="Purpose=runs back outside with the box | Size=wide tracking | Continuity=kid emerges from the arch and turns west",
        figs={"kid": {"keys": [
            {"at": [7.2, 0.0, -3.0], "f": 0, "facing": 90, "gait": "run"},
            {"at": [7.0, 0.0, 0.2], "f": 23, "facing": 90, "gait": "run"},
            {"at": [1.5, 0.0, 2.8], "f": 24, "facing": 95, "gait": "run"},
            {"at": [-3.5, 0.0, 0.2], "f": "end", "facing": 95, "gait": "walk"},
        ], "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 8, "expr": "excited"}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [
            {"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": 24, "size": 0.26, "sizeTo": 0.28, "azimuth": 78, "azimuthTo": 70, "fov": 58, "fovTo": 54, "headroom": 0.32},
            {"shot": "wide", "move": "cut", "subject": {"at": [-1.0, 0.7, 1.2], "facing": 0, "h": 2.0, "min_d": 11.0}, "start": 24, "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60), "tags": ["ignore:kid@0-4"]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 17 Kid sets the big box down beside the tree and backs off to wait.
    sb.add_shot("17", set_name=M, subject="kid", shot="medium",
        card="Purpose=box placed beside the tree, kid retreats to wait | Size=medium | Continuity=box down SE of cat, kid east of it",
        figs={"kid": {"at": [-3.5, 0.0, 0.2], "facing": 145, "look": [-7.0, 0.5, -5.5]}},
        acts={"kid": [{"kind": "place", "f": "@side", "target": [-5.8, 0.5, -3.2], "len": 26}, {"kind": "expr", "f": "@side", "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-4.6, 0.5, -1.8], "facing": 0, "h": 1.4, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -4, "azimuthTo": 0, "fov": 60, "fovTo": 56}]},
        props=[{"id": "box", "block": "barrel", "at": [-5.8, 0.0, -3.2], "facing": 90}],
        raw={**RAIN, "fxProps": CAT(-7, -5.5, -60)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 18 Cat walks in herself while the scared kid waits east. Cats love boxes.
    sb.add_shot("18", set_name=M, subject="kid", shot="three_quarter",
        card="Purpose=cat walks into the box herself, kid waiting | Size=medium | Continuity=cat crosses to box NW side, kid east watching",
        acts={"kid": [{"kind": "expr", "f": "@walked", "expr": "happy"}, {"kind": "bounce", "f": "@love", "n": 2, "every": 12, "hop": 0.18}],
              "cat": [{"kind": "sit", "f": "@love"}]},
        figs={
            "kid": {"at": [-3.5, 0.0, 0.2], "facing": 145, "look": [-7.0, 0.5, -5.5]},
            "cat": {"walk": {"via": [[-7.0, 0.0, -5.5], [-6.4, 0.0, -4.3]], "frames": [8, 34]}, "facing": -30, "look": "kid"},
        },
        props=[{"id": "box", "block": "barrel", "at": [-5.8, 0.0, -3.2], "facing": 90}],
        raw={**RAIN},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-4.9, 0.5, -2.0], "facing": 0, "h": 1.4, "min_d": 10.0}, "start": 0, "end": "end", "size": "medium", "azimuth": -6, "azimuthTo": 0, "fov": 54, "fovTo": 50, "shake": [{"f": "@love", "amp": 0.35, "len": 8}]}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, 34], "min": 0.04}], "open": False})

    # 19 Kid nudges the lid shut from the east side; the box never moves, cat hidden inside.
    sb.add_shot("19", set_name=M, subject="kid", shot="medium",
        card="Purpose=lid nudged shut, box stays put with cat inside | Size=medium | Continuity=kid east reaching to box top",
        figs={"kid": {"keys": [
            {"at": [-3.5, 0.0, 0.2], "f": 0, "facing": 145},
            {"at": [-4.6, 0.0, -1.6], "f": 20, "facing": 150, "gait": "walk"},
            {"at": [-4.6, 0.0, -1.6], "f": "end", "facing": 150},
        ], "look": [-5.8, 0.8, -3.2]}},
        acts={"kid": [{"kind": "reach", "f": "@shut", "target": [-5.8, 1.0, -3.2], "len": 28}, {"kind": "expr", "f": "@shut", "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-4.6, 0.5, -1.8], "facing": 0, "h": 1.4, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -4, "azimuthTo": 0, "fov": 60, "fovTo": 56}]},
        props=[{"id": "box", "block": "barrel", "at": [-5.8, 0.0, -3.2], "facing": 90}],
        raw=RAIN,
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 20 (CUT BACK TO CAVE) Kid carries the box home west; Elder watches from the background.
    sb.add_shot("20", set_name=C, cut=True, subject="kid", shot="wide", fov=58, fov_to=54,
        card="Purpose=carrying box home west, elder watching in background | Size=wide, cut mid-carry | Continuity=box on head, elder east bg, kid westward",
        figs={
            "kid": {"keys": [
                {"at": [-2.0, 0.0, 4.3], "f": 0, "facing": 90, "gait": "run"},
                {"at": [-5.0, 0.0, 4.35], "f": 18, "facing": 90, "gait": "run"},
                {"at": [-9.0, 0.0, 4.4], "f": 19, "facing": 90, "gait": "walk"},
                {"at": [-10.0, 0.0, 4.4], "f": 36, "facing": 90, "gait": "walk"},
            ], "look": "elder"},
            "elder": {"at": [0.0, 0.0, 2.8], "facing": 90, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": 8, "expr": "worried"}], "elder": [{"kind": "headDrop", "f": 24, "len": 20}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [
            {"shot": "wide", "move": "hold", "subject": {"at": [-3.8, 0.7, 4.0], "facing": 0, "h": 2.0, "min_d": 8.5}, "start": 0, "end": 18, "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 62, "fovTo": 60, "headroom": 0.32},
            {"shot": "wide", "move": "cut", "subject": {"at": [-9.8, 0.7, 4.25], "facing": 0, "h": 1.8, "min_d": 8.5}, "start": 18, "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 21 Faint meow from inside the box.
    sb.add_shot("21", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=faint meow from the box, kid freezes | Size=medium | Continuity=kid stops mid-street, box in hands",
        figs={
            "kid": {"at": [-10.0, 0.0, 4.4], "facing": -80, "look": "cam"},
            "elder": {"at": [0.0, 0.0, 2.8], "facing": 90, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@meow", "expr": "shock"}, {"kind": "headShake", "f": "@faint", "len": 20}],
              "elder": [{"kind": "expr", "f": "@meow", "expr": "worried"}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={"tags": ["ignore:kid@0-2"]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-10.0, 0.5, 4.35], "facing": 0, "h": 1.4, "min_d": 5.0}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 22 Elder Hiss turns around. He saw me. He saw the box.
    sb.add_shot("22", set_name=C, subject="elder", shot="wide", azimuth=16, azimuth_to=10, fov=58, fov_to=54,
        card="Purpose=elder notices kid and box | Size=wide tracking | Continuity=elder turns west toward kid",
        figs={
            "elder": {"walk": {"via": [[0.0, 0.0, 2.8], [-4.5, 0.0, 3.6]], "frames": [0, 40]}, "facing": 90, "look": "kid"},
            "kid": {"at": [-10.0, 0.0, 4.4], "facing": -80, "look": "elder"},
        },
        acts={
            "elder": [{"kind": "expr", "f": "@turned", "expr": "worried"}],
            "kid": [{"kind": "expr", "f": "@saw", "expr": "shock"}],
        },
        raw={"tags": ["ignore:elder@0-2"]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "elder", "start": 0, "end": "end", "size": "wide", "azimuth": 16, "azimuthTo": 10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 23 "What's in the box?" (held wide two-shot)
    sb.add_shot("23", set_name=C, subject="two:elder,kid", shot="two_shot",
        card="Purpose=elder interrogates the box | Size=held wide two-shot | Continuity=elder east pointing west at box",
        figs={
            "elder": {"at": [-4.5, 0.0, 3.6], "facing": 85, "look": "kid"},
            "kid": {"at": [-10.0, 0.0, 4.4], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "point", "f": "@box", "target": [-10.0, 1.0, 4.4], "len": 28}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-7.0, 0.7, 4.0], "facing": 0, "h": 2.2, "min_d": 11.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -6, "azimuthTo": 2, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 24 "Gunpowder! Lots and lots of gunpowder!"
    sb.add_shot("24", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=kid's gunpowder excuse | Size=medium | Continuity=kid presenting the box east to elder",
        figs={
            "kid": {"at": [-10.0, 0.0, 4.4], "facing": -80, "look": "elder"},
            "elder": {"at": [-4.5, 0.0, 3.6], "facing": 85, "look": "kid"},
        },
        acts={"kid": [{"kind": "present", "f": "@gunpowder", "len": 30}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": "kid", "start": 0, "end": "end", "size": 0.55, "sizeTo": 0.5, "azimuth": -16, "azimuthTo": -10, "fov": 44, "fovTo": 42}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 25 "Gunpowder doesn't meow."
    sb.add_shot("25", set_name=C, subject="elder", shot="three_quarter", azimuth=14, azimuth_to=10,
        card="Purpose=elder deadpans the contradiction | Size=medium | Continuity=elder west-facing, kid with box",
        figs={
            "elder": {"at": [-4.5, 0.0, 3.6], "facing": 85, "look": "kid"},
            "kid": {"at": [-10.0, 0.0, 4.4], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "headShake", "f": "@meow", "len": 26}, {"kind": "point", "f": 10, "target": [-10.0, 1.0, 4.4], "len": 22}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={"tags": ["ignore:elder@0-2"]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": "elder", "start": 0, "end": "end", "size": 0.55, "sizeTo": 0.5, "azimuth": 16, "azimuthTo": 10, "fov": 44, "fovTo": 42}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 26 "It's the wind... through the air holes."
    sb.add_shot("26", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=air-holes excuse | Size=medium | Continuity=kid tapping the box side toward elder",
        figs={
            "kid": {"at": [-10.0, 0.0, 4.4], "facing": -80, "look": "elder"},
            "elder": {"at": [-4.5, 0.0, 3.6], "facing": 85, "look": "kid"},
        },
        acts={"kid": [{"kind": "reach", "f": "@holes", "target": [-9.2, 1.0, 4.4], "len": 28}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={"tags": ["ignore:kid@0-2"]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": "kid", "start": 0, "end": "end", "size": 0.5, "azimuth": -20, "azimuthTo": -14, "fov": 48, "fovTo": 44}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 27 Stare... then slowly walked away.
    sb.add_shot("27", set_name=C, subject="two:elder,kid", shot="two_shot",
        card="Purpose=the long stare, then release | Size=held wide two-shot | Continuity=elder exits west after staring",
        figs={
            "elder": {"walk": {"via": [[-4.5, 0.0, 3.6], [-1.5, 0.0, 3.1]], "frames": [28, 64]}, "facing": -70, "look": "kid"},
            "kid": {"walk": {"via": [[-10.0, 0.0, 4.4], [-8.0, 0.0, 4.3]], "frames": [30, 64]}, "facing": -70, "look": "elder"},
        },
        acts={
            "elder": [{"kind": "expr", "f": "@stared", "expr": "worried"}, {"kind": "headDrop", "f": "@slowly", "len": 24}],
            "kid": [{"kind": "expr", "f": "@stared", "expr": "worried"}],
        },
        raw={"tags": ["ignore:elder@0-2", "exit:elder@44-end"]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-5.8, 0.7, 4.0], "facing": 0, "h": 2.2, "min_d": 13.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 28 Rushed home, box pushed under the bed.
    sb.add_shot("28", set_name=C, subject="kid", shot="wide", azimuth=14, azimuth_to=10,
        card="Purpose=rushing the box home under the bed | Size=wide tracking | Continuity=kid sprints west to his house",
        figs={"kid": {"walk": {"via": [[-8.0, 0.0, 4.3], [-12.5, 0.0, 3.2]], "frames": [0, 44]}, "facing": 90, "look": "cam", "gait": "run"}},
        acts={"kid": [{"kind": "expr", "f": 8, "expr": "worried"}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={"held": {"kid": [{"f": 0, "item": "box"}, {"f": 58, "item": None}]}},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": 14, "azimuthTo": 10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 29 Lid nudged open; cat curled up beside him.
    sb.add_shot("29", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=lid open, cat curled beside him | Size=medium | Continuity=bed nook at kishouse front",
        figs={
            "kid": {"at": [-12.8, 0.0, 3.0], "facing": 90, "look": "cam"},
            "cat": {"keys": [
                {"at": [-13.6, 0.0, 2.2], "f": 0, "facing": 0},
                {"at": [-12.9, 0.75, 2.4], "f": 7, "facing": 0},
                {"at": [-12.2, 0.0, 2.6], "f": 14, "facing": 0},
            ], "look": "kid"},
        },
        acts={"kid": [{"kind": "reach", "f": "@opened", "target": [-14.0, 0.8, 3.0], "len": 28}, {"kind": "expr", "f": "@curled", "expr": "happy"}],
              "cat": [{"kind": "sit", "f": 16}]},
        props=[{"id": "box", "block": "barrel", "at": [-14.0, 0.0, 3.0], "facing": 0}],
        raw={"tags": ["airborne:cat@0-14"]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-13.2, 0.4, 2.7], "facing": 0, "h": 1.2, "min_d": 5.2}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 30 Mum counting fish for breakfast.
    sb.add_shot("30", set_name=C, subject="mum", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=mum counting fish at breakfast | Size=medium | Continuity=mum at fish barrel, kid house west bg",
        figs={"mum": {"walk": {"via": [[6.0, 0.0, 3.0], [3.6, 0.0, 2.4]], "frames": [0, 36]}, "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "point", "f": "@counting", "target": [2.5, 0.9, 1.3], "len": 24}]},
        props=[{"id": "plate", "item": "bowl", "scale": 2.0, "at": [3.3, 0.0, 3.0], "facing": 0},
               {"id": "fish1", "item": "cod", "at": [2.7, 0.0, 2.0], "facing": 0},
               {"id": "fish2", "item": "cod", "at": [3.2, 0.0, 2.1], "facing": 0},
               {"id": "fish3", "item": "cod", "at": [2.4, 0.0, 3.0], "facing": 0}],
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [4.2, 0.7, 2.4], "facing": 0, "h": 1.9, "min_d": 8.0}, "azimuth": -4, "azimuthTo": 2, "fov": 54, "fovTo": 50}]},
        compose={"see": [{"id": "mum", "f": [6, "end"]}], "open": False})

    # 31 One was missing.
    sb.add_shot("31", set_name=C, subject="mum", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=one fish missing | Size=medium | Continuity=mum staring into the barrel",
        figs={"mum": {"at": [3.6, 0.0, 2.4], "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "point", "f": "@missing", "target": [2.5, 0.9, 1.3], "len": 26}, {"kind": "expr", "f": "@missing", "expr": "worried"}]},
        props=[{"id": "plate", "item": "bowl", "scale": 2.0, "at": [3.3, 0.0, 3.0], "facing": 0},
               {"id": "fish1", "item": "cod", "at": [2.7, 0.0, 2.0], "facing": 0},
               {"id": "fish2", "item": "cod", "at": [3.2, 0.0, 2.1], "facing": 0}],
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [4.2, 0.7, 2.4], "facing": 0, "h": 1.9, "min_d": 8.0}, "azimuth": -4, "azimuthTo": 2, "fov": 54, "fovTo": 50}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 32 Another fish gone (next morning).
    sb.add_shot("32", set_name=C, subject="mum", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=another fish gone | Size=medium | Continuity=same barrel, mum drooping",
        figs={"mum": {"at": [3.6, 0.0, 2.4], "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "headDrop", "f": "@gone", "len": 28}, {"kind": "expr", "f": "@gone", "expr": "worried"}]},
        props=[{"id": "plate", "item": "bowl", "scale": 2.0, "at": [3.3, 0.0, 3.0], "facing": 0},
               {"id": "fish1", "item": "cod", "at": [2.7, 0.0, 2.0], "facing": 0}],
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [4.2, 0.7, 2.4], "facing": 0, "h": 1.9, "min_d": 8.0}, "azimuth": -4, "azimuthTo": 2, "fov": 54, "fovTo": 50}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 33 Another one disappeared.
    sb.add_shot("33", set_name=C, subject="mum", shot="reaction_closeup",
        card="Purpose=third fish gone, suspicion rising | Size=reaction close-up | Continuity=mum solo, barrel edge frame",
        figs={"mum": {"at": [3.6, 0.0, 2.4], "facing": 30, "look": "cam"}},
        acts={"mum": [{"kind": "headDrop", "f": "@disappeared", "len": 28}, {"kind": "expr", "f": "@disappeared", "expr": "worried"}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 34 Mum started getting suspicious (confronts the kid's doorway).
    sb.add_shot("34", set_name=C, subject="two:mum,kid", shot="two_shot",
        card="Purpose=mum suspicious, confronts kid | Size=held wide two-shot | Continuity=mum east pointing west at kid",
        figs={
            "mum": {"walk": {"via": [[3.4, 0.0, 2.4], [2.9, 0.0, 2.6]], "frames": [8, 30]}, "facing": 54, "look": "kid"},
            "kid": {"at": [2.0, 0.0, 3.4], "facing": 80, "look": "mum"},
        },
        acts={
            "mum": [{"kind": "point", "f": "@suspicious", "target": [2.0, 1.0, 3.4], "len": 26}],
            "kid": [{"kind": "headDrop", "f": "@suspicious", "len": 26}],
        },
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [2.6, 0.7, 2.9], "facing": 0, "h": 2.0, "min_d": 7.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 35 Mum sets a trap beside the fish barrel.
    sb.add_shot("35", set_name=C, subject="mum", shot="wide", azimuth=-14, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=setting the crate trap | Size=wide | Continuity=mum walks to the crate frame east of barrel",
        figs={"mum": {"walk": {"via": [[3.4, 0.0, 2.4], [7.5, 0.0, 3.4]], "frames": [0, 40]}, "facing": -90, "look": "cam"}},
        acts={"mum": [{"kind": "place", "f": "@trap", "target": [7.0, 1.0, 0.5], "len": 28}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [5.5, 0.7, 2.6], "facing": 0, "h": 2.0, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 60, "fovTo": 56, "headroom": 0.32}]},
        compose={"see": [{"id": "mum", "f": [6, "end"]}], "open": False})

    # 36 Fish under the raised crate; she waits.
    sb.add_shot("36", set_name=C, subject="mum", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=fish under crate, waiting | Size=medium | Continuity=mum crouched... leaning watch at crate east side",
        figs={"mum": {"at": [7.5, 0.0, 3.4], "facing": 90, "look": [7.0, 0.5, 0.5]}},
        acts={"mum": [{"kind": "headDrop", "f": "@waited", "len": 30}, {"kind": "expr", "f": "@waited", "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.2, 0.7, 1.9], "facing": 0, "h": 1.9, "min_d": 7.5}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        props=[{"id": "fish", "item": "cod", "at": [6.8, 0.0, 1.2], "facing": 0}],
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 37 CLANG!
    sb.add_shot("37", set_name=C, subject="mum", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=CLANG, trap springs | Size=medium | Continuity=mum jolts upright at crate",
        figs={"mum": {"at": [7.5, 0.0, 3.4], "facing": 90, "look": [7.0, 0.5, 0.5]}},
        acts={"mum": [{"kind": "expr", "f": "@clang", "expr": "shock"}, {"kind": "armsUp", "f": "@clang", "len": 22}]},
        cam_overrides={"shots": [{"shot": "three_quarter", "move": "hold", "subject": {"at": [7.2, 0.7, 1.9], "facing": 0, "h": 1.9, "min_d": 7.5}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        props=[{"id": "fish", "item": "cod", "at": [6.8, 0.0, 1.2], "facing": 0}],
        raw={"fxProps": CAT(6.8, 1.2)},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 38 Loud noise woke the kid.
    sb.add_shot("38", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=noise wakes the kid | Size=medium | Continuity=kid bolts upright at his doorway",
        figs={"kid": {"at": [-12.5, 0.0, 3.0], "facing": -60, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@noise", "expr": "shock"}, {"kind": "armsUp", "f": "@woke", "len": 24}, {"kind": "bounce", "f": "@woke", "n": 1, "every": 1, "hop": 0.1}]},
        raw={"tags": ["ignore:kid@0-2"]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 39 Mum standing beside the trap; kid hurries in from west.
    sb.add_shot("39", set_name=C, subject="mum", shot="wide", azimuth=-14, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=mum beside sprung trap, kid arriving | Size=wide | Continuity=mum east at crate, kid west entering",
        figs={
            "mum": {"at": [7.5, 0.0, 3.4], "facing": 90, "look": "cam"},
            "kid": {"walk": {"via": [[-12.5, 0.0, 3.2], [-6.0, 0.0, 3.6]], "frames": [0, 44]}, "facing": -90, "look": "mum", "gait": "run"},
        },
        acts={"mum": [{"kind": "expr", "f": 8, "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [5.0, 0.7, 3.0], "facing": 0, "h": 2.2, "min_d": 13.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -6, "azimuthTo": 2, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        props=[{"id": "fish", "item": "cod", "at": [6.8, 0.0, 1.2], "facing": 0}],
        raw={"fxProps": CAT(6.8, 1.2), "tags": ["ignore:mum@0-2"]},
        compose={"see": [{"id": "mum", "f": [6, "end"]}], "open": False})

    # 40 Crate shaking.
    sb.add_shot("40", set_name=C, subject="mum", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=crate shaking with something inside | Size=medium | Continuity=mum leaning in at crate",
        figs={"mum": {"at": [7.5, 0.0, 3.4], "facing": 90, "look": [7.0, 0.5, 0.5]}},
        acts={"mum": [{"kind": "headShake", "f": "@shaking", "len": 28}, {"kind": "reach", "f": "@shaking", "target": [7.0, 0.8, 0.5], "len": 24}, {"kind": "expr", "f": "@shaking", "expr": "worried"}],
              "cat": [{"kind": "twitch", "f": "@shaking", "len": 30}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.2, 0.7, 1.9], "facing": 0, "h": 1.9, "min_d": 7.5}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        props=[{"id": "fish", "item": "cod", "at": [6.8, 0.0, 1.2], "facing": 0}],
        raw={"fxProps": CAT(6.8, 1.2)},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 41 Mum backed away.
    sb.add_shot("41", set_name=C, subject="mum", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=mum backs away from the crate | Size=medium | Continuity=mum retreats east, facing crate",
        figs={"mum": {"walk": {"via": [[7.5, 0.0, 3.4], [9.5, 0.0, 3.8]], "frames": [0, 30]}, "facing": 90, "look": [7.0, 0.5, 0.5]}},
        acts={"mum": [{"kind": "backWalk", "f": 0, "len": 30}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.8, 0.7, 2.2], "facing": 0, "h": 1.9, "min_d": 9.5}, "azimuth": -8, "azimuthTo": 4, "fov": 52, "fovTo": 48}]},
        props=[{"id": "fish", "item": "cod", "at": [6.8, 0.0, 1.2], "facing": 0}],
        raw={"fxProps": CAT(6.8, 1.2)},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 42 Something small scratching underneath.
    sb.add_shot("42", set_name=C, subject="mum", shot="wide",
        card="Purpose=scratching under the crate | Size=wide held | Continuity=crate centre, mum right edge",
        figs={
            "mum": {"at": [9.5, 0.0, 3.8], "facing": 95, "look": "cam"},
            "kid": {"walk": {"via": [[-6.0, 0.0, 3.6], [0.0, 0.0, 4.0]], "frames": [0, 40]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"mum": [{"kind": "headDrop", "f": "@scratching", "len": 26}]},
        props=[{"id": "fish", "item": "cod", "at": [6.8, 0.0, 1.2], "facing": 0}],
        raw={"fxProps": CAT(6.8, 1.2)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [7.2, 0.7, 3.0], "facing": 0, "h": 2.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 43 Then— (held breath)
    sb.add_shot("43", set_name=C, subject="mum", shot="reaction_closeup",
        card="Purpose=held breath before the reveal | Size=reaction close-up | Continuity=mum solo frozen",
        figs={"mum": {"at": [9.5, 0.0, 3.8], "facing": 20, "look": "cam"}},
        acts={"mum": [{"kind": "expr", "f": "@then", "expr": "shock"}, {"kind": "headDrop", "f": "@then", "len": 20}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 44 Cat shot out of the trap, bolted through the doorway.
    sb.add_shot("44", set_name=C, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=cat bolts out, kid gives chase west-to-east | Size=wide tracking | Continuity=cat east out of the trap, kid behind",
        figs={
            "kid": {"walk": {"via": [[-2.0, 0.0, 3.8], [5.0, 0.0, 4.2]], "frames": [0, 48]}, "facing": -90, "look": "cam", "gait": "run"},
            "mum": {"at": [12.0, 0.0, 3.2], "facing": 95, "look": "kid"},
            "cat": {"walk": {"via": [[6.5, 0.0, 1.6], [6.9, 0.0, 3.8], [9.4, 0.0, 3.9]], "frames": [4, 40]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "expr", "f": "@shot", "expr": "shock"}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [4.5, 0.7, 3.5], "facing": 0, "h": 2.0, "min_d": 14.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 60, "fovTo": 56, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 45 Chased after her through the tunnels.
    sb.add_shot("45", set_name=C, subject="kid", shot="medium", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=chase through the tunnels | Size=wide tracking | Continuity=kid east, cat stretching her lead east",
        figs={
            "kid": {"walk": {"via": [[5.0, 0.0, 4.2], [12.0, 0.0, 4.3]], "frames": [0, 52]}, "facing": -90, "look": "cam", "gait": "run"},
            "cat": {"walk": {"via": [[9.4, 0.0, 3.9], [13.4, 0.0, 4.2]], "frames": [0, 44]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "reach", "f": "@chased", "target": [14.0, 0.8, 4.2], "len": 24}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [9.0, 0.7, 4.0], "facing": 0, "h": 2.0, "min_d": 12.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 46 She ran straight into the village square.
    sb.add_shot("46", set_name=C, subject="kid", shot="wide",
        card="Purpose=into the square, cat centre stage | Size=held wide | Continuity=cat skids to a stop centre, kid entering west",
        figs={
            "kid": {"walk": {"via": [[12.0, 0.0, 4.3], [10.6, 0.0, 4.2]], "frames": [0, 42]}, "facing": 90, "look": "cat"},
            "mum": {"at": [5.0, 0.0, 2.6], "facing": -100, "look": "cam"},
            "adult1": {"at": [6.8, 0.0, 3.4], "facing": -90, "look": "cat"},
            "cat": {"walk": {"via": [[13.4, 0.0, 4.2], [10.0, 0.0, 4.2]], "frames": [0, 30]}, "facing": 90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "expr", "f": "@square", "expr": "shock"}], "cat": [{"kind": "sit", "f": 32}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [10.4, 0.7, 4.1], "facing": 0, "h": 2.0, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 47 One creeper spotted her.
    sb.add_shot("47", set_name=C, subject="adult1", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=first creeper spots the cat | Size=medium | Continuity=adult1 west pointing east at cat",
        figs={
            "adult1": {"at": [6.8, 0.0, 3.4], "facing": -90, "look": "cat"},
            "kid": {"walk": {"via": [[10.6, 0.0, 4.2], [7.0, 0.0, 3.9]], "frames": [0, 30]}, "facing": 90, "look": "adult1"},
        },
        acts={"adult1": [{"kind": "point", "f": "@spotted", "target": [10.0, 0.5, 4.2], "len": 28}, {"kind": "expr", "f": "@spotted", "expr": "shock"}]},
        raw={"fxProps": CAT(10, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [8.4, 0.7, 4.05], "facing": 0, "h": 1.8, "min_d": 11.0}, "azimuth": -8, "azimuthTo": 4, "fov": 58, "fovTo": 54}]},
        compose={"see": [{"id": "adult1", "f": [6, "end"]}, {"id": "cat", "f": [6, "end"], "min": 0.04}], "open": False})

    # 48 Then another.
    sb.add_shot("48", set_name=C, subject="adult2", shot="medium", azimuth=14, azimuth_to=10,
        card="Purpose=second creeper spots her | Size=medium | Continuity=adult2 east pointing west at cat",
        figs={
            "adult2": {"at": [12.0, 0.0, 3.0], "facing": 95, "look": "cam"},
            "kid": {"walk": {"via": [[7.0, 0.0, 3.9], [3.8, 0.0, 4.2]], "frames": [0, 36]}, "facing": 90, "look": "cam"},
        },
        acts={"adult2": [{"kind": "point", "f": "@another", "target": [10.0, 0.5, 4.2], "len": 26}, {"kind": "expr", "f": "@another", "expr": "shock"}]},
        raw={"fxProps": CAT(10, 4.2, -90), "tags": ["ignore:adult2@0-2"]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [11.0, 0.6, 3.9], "facing": 0, "h": 1.8, "min_d": 8.5}, "azimuth": -12, "azimuthTo": 8, "fov": 54, "fovTo": 50}]},
        compose={"see": [{"id": "adult2", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 49 Suddenly the whole village went into panic!
    sb.add_shot("49", set_name=C, subject="kid", shot="wide",
        card="Purpose=village panic, adults scatter | Size=held wide | Continuity=cat calm centre, creepers fleeing edges",
        figs={
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -80, "look": "cam"},
            "adult1": {"walk": {"via": [[6.8, 0.0, 3.4], [-4.0, 0.0, 3.2]], "frames": [0, 44]}, "facing": 90, "look": "cam", "gait": "run"},
            "adult2": {"walk": {"via": [[12.0, 0.0, 3.0], [16.0, 0.0, 3.4]], "frames": [4, 48]}, "facing": -90, "look": "cam"},
            "mum": {"walk": {"via": [[5.4, 0.0, 2.8], [4.0, 0.0, 2.3]], "frames": [8, 48]}, "facing": 160, "look": "cam", "gait": "run"},
        },
        acts={
            "adult1": [{"kind": "panicJump", "f": "@panic", "n": 3, "every": 12, "hop": 0.3}],
            "adult2": [{"kind": "panicJump", "f": "@panic", "n": 3, "every": 12, "hop": 0.3}],
            "kid": [{"kind": "expr", "f": "@panic", "expr": "shock"}],
        },
        raw={"fxProps": CAT(10, 4.2, -90), "tags": ["ignore:kid@0-2"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.5, 0.7, 4.05], "facing": 0, "h": 2.0, "min_d": 13.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}, {"id": "cat", "f": [6, "end"], "min": 0.04}], "open": False})

    # 50 Doors slammed, windows closed, lockdown.
    sb.add_shot("50", set_name=C, subject="adult1", shot="wide",
        card="Purpose=doors slam, village lockdown | Size=wide held | Continuity=house row doors slamming, adults ducking in",
        figs={
            "adult1": {"walk": {"via": [[-4.0, 0.0, 3.2], [-12.0, 0.0, 2.3]], "frames": [0, 36]}, "facing": 150, "look": "cam", "gait": "run"},
            "adult2": {"walk": {"via": [[16.0, 0.0, 3.4], [13.0, 0.0, 2.3]], "frames": [4, 40]}, "facing": 170, "look": "cam"},
            "mum": {"at": [4.0, 0.0, 2.3], "facing": 160, "look": "cam"},
        },
        acts={
            "adult1": [{"kind": "headDrop", "f": "@slammed", "len": 24}],
            "mum": [{"kind": "headDrop", "f": "@closed", "len": 24}],
        },
        raw={"doors": [
            {"at": [-12, 0, 0], "hinge": "-x", "opens": "+z", "open": [[0, 1], [16, 0], ["end", 0]]},
            {"at": [-4, 0, 0], "hinge": "-x", "opens": "+z", "open": [[4, 1], [20, 0], ["end", 0]]},
            {"at": [4, 0, 0], "hinge": "-x", "opens": "+z", "open": [[8, 1], [24, 0], ["end", 0]]},
            {"at": [13, 0, 0], "hinge": "-x", "opens": "+z", "open": [[12, 1], [28, 0], ["end", 0]]},
        ], "fxProps": CAT(10, 4.2, -90)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-9.5, 0.7, 2.6], "facing": 0, "h": 2.0, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "adult1", "f": [6, "end"]}], "open": False})

    # 51 Even the biggest creepers were hiding (adult3 behind barrels).
    sb.add_shot("51", set_name=C, subject="adult3", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=biggest creeper hiding behind barrels | Size=medium | Continuity=adult3 peeking west at cat",
        figs={
            "adult3": {"walk": {"via": [[13.8, 0.0, 2.45], [13.4, 0.0, 2.3]], "frames": [0, 24]}, "facing": 95, "look": [10.0, 0.5, 4.2]},
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -80, "look": "adult3"},
        },
        acts={
            "adult3": [{"kind": "headDrop", "f": "@hiding", "len": 34}, {"kind": "expr", "f": "@hiding", "expr": "worried"}],
        },
        raw={"fxProps": CAT(10, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [11.8, 0.7, 3.3], "facing": 0, "h": 2.0, "min_d": 8.5}, "azimuth": -12, "azimuthTo": 8, "fov": 54, "fovTo": 50}]},
        compose={"see": [{"id": "adult3", "f": [4, "end"]}], "open": False})

    # 52 Elder Hiss slowly approached.
    sb.add_shot("52", set_name=C, subject="elder", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=elder approaches the cat slowly | Size=wide tracking | Continuity=elder east toward cat at barrels",
        figs={
            "elder": {"keys": [
                {"at": [-4.0, 0.0, 3.4], "f": 0, "facing": -90, "gait": "walk"},
                {"at": [-1.5, 0.0, 3.6], "f": 18, "facing": -90, "gait": "walk"},
                {"at": [4.5, 0.0, 3.9], "f": 19, "facing": -90, "gait": "walk"},
                {"at": [8.0, 0.0, 4.0], "f": "end", "facing": -90, "gait": "walk"},
            ], "look": "cam"},
            "kid": {"walk": {"via": [[3.8, 0.0, 4.2], [3.2, 0.0, 3.1]], "frames": [0, 44]}, "facing": 140, "look": "elder"},
        },
        acts={"elder": [{"kind": "expr", "f": 10, "expr": "worried"}]},
        raw={"fxProps": CAT(10, 4.2, 90), "tags": ["ignore:elder@0-2"]},
        cam_overrides={"shots": [
            {"shot": "wide", "move": "track", "subject": "elder", "start": 0, "end": 19, "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34},
            {"shot": "wide", "move": "cut", "subject": "elder", "start": 19, "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 54, "fovTo": 50, "headroom": 0.3}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 53 Stick nudged forward with his head.
    sb.add_shot("53", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=stick nudged forward with his head | Size=medium | Continuity=elder leaning to stick toward cat",
        figs={
            "elder": {"at": [8.0, 0.0, 4.0], "facing": -85, "look": "cam"},
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "headDrop", "f": "@stick", "len": 30}, {"kind": "reach", "f": "@forward", "target": [10.0, 0.5, 4.2], "len": 28}, {"kind": "expr", "f": "@stick", "expr": "worried"}]},
        props=[{"id": "stick", "item": "stick", "heldBy": "elder"}],
        raw={"fxProps": CAT(10, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [9.0, 0.5, 4.1], "facing": 0, "h": 1.8, "min_d": 6.5}, "azimuth": -12, "azimuthTo": 8, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 54 Poke the cat from a safe distance (two-shot elder+cat).
    sb.add_shot("54", set_name=C, subject="elder", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=poking the cat from a safe distance | Size=medium two-shot | Continuity=stick extended east to cat",
        figs={"elder": {"at": [8.0, 0.0, 4.0], "facing": -85, "look": "cam"}},
        acts={"elder": [{"kind": "reach", "f": "@poke", "target": [10.0, 0.5, 4.2], "len": 30}]},
        props=[{"id": "stick", "item": "stick", "heldBy": "elder"}],
        raw={"fxProps": CAT(10, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "three_quarter", "move": "hold", "subject": {"at": [9.0, 0.5, 4.1], "facing": 0, "h": 1.8, "min_d": 6.5}, "azimuth": -12, "azimuthTo": 8, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 55 The cat turned around.
    sb.add_shot("55", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat turns to face the elder | Size=medium | Continuity=elder frozen, cat now facing him",
        figs={"elder": {"at": [8.0, 0.0, 4.0], "facing": -85, "look": "cam"}},
        acts={"elder": [{"kind": "expr", "f": "@turned", "expr": "worried"}]},
        props=[{"id": "stick", "item": "stick", "heldBy": "elder"}],
        raw={"fxProps": CAT(10, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [9.0, 0.5, 4.1], "facing": 0, "h": 1.8, "min_d": 6.5}, "azimuth": -12, "azimuthTo": 8, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 56 MEOW!
    sb.add_shot("56", set_name=C, subject="elder", shot="reaction_closeup",
        card="Purpose=MEOW! elder reaction | Size=reaction close-up | Continuity=solo elder face",
        figs={"elder": {"at": [8.0, 0.0, 4.0], "facing": 5, "look": "cam"}},
        acts={"elder": [{"kind": "expr", "f": "@meow", "expr": "shock"}, {"kind": "armsUp", "f": "@meow", "len": 20}]},
        raw={"fxProps": CAT(10, 4.2, 0)},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 57 Elder dropped the stick and ran!
    sb.add_shot("57", set_name=C, subject="elder", shot="wide", azimuth=16, azimuth_to=10, fov=58, fov_to=54,
        card="Purpose=stick dropped, elder bolts west | Size=wide tracking | Continuity=stick falls at cat's feet",
        figs={
            "elder": {"walk": {"via": [[8.0, 0.0, 4.0], [-2.0, 0.0, 4.2]], "frames": [0, 46]}, "facing": 90, "look": "cam", "gait": "run"},
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "expr", "f": "@dropped", "expr": "shock"}]},
        props=[{"id": "stick", "item": "stick", "heldBy": "elder"}],
        raw={"held": {"elder": [{"f": 0, "item": "stick"}, {"f": "@dropped", "item": None}]},
             "items": [{"item": "stick", "from": [8.6, 1.0, 4.2], "land": [9.2, 0.05, 4.2], "f": "@dropped", "dur": 8}],
             "fxProps": CAT(10, 4.2, 0), "tags": ["exit:elder@40-end"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "elder", "start": 0, "end": "end", "size": "wide", "azimuth": 16, "azimuthTo": 10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 58 Cat just sat there licking her paw; kid arrives.
    sb.add_shot("58", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat unbothered, licking paw; kid approaches | Size=medium | Continuity=kid arrives west of cat",
        figs={
            "kid": {"walk": {"via": [[3.8, 0.0, 4.2], [8.8, 0.0, 4.3]], "frames": [0, 40]}, "facing": -90, "look": "cam"},
        },
        acts={"kid": [{"kind": "expr", "f": "@sat", "expr": "happy"}]},
        raw={"fxProps": CAT(10, 4.2, 0), "tags": ["ignore:kid@0-4"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": 0.34, "sizeTo": 0.3, "azimuth": -78, "azimuthTo": -70, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 59 Every creeper watching from their windows.
    sb.add_shot("59", set_name=C, subject="kid", shot="wide",
        card="Purpose=creepers watching from doorways/windows | Size=held wide | Continuity=house row north, kid+cat east",
        figs={
            "kid": {"at": [8.8, 0.0, 4.3], "facing": -80, "look": "cam"},
            "adult1": {"at": [-12.0, 0.0, 2.3], "facing": -60, "look": "cam"},
            "mum": {"at": [4.0, 0.0, 2.3], "facing": -80, "look": "cam"},
            "adult2": {"at": [13.0, 0.0, 2.3], "facing": 95, "look": "cam"},
            "cat": {"at": [10.5, 0.0, 4.2], "facing": -90, "look": "cam"},
        },
        acts={
            "adult1": [{"kind": "headDrop", "f": 10, "len": 24}],
            "mum": [{"kind": "expr", "f": 8, "expr": "worried"}],
            "adult2": [{"kind": "headDrop", "f": 14, "len": 24}],
        },
        raw={"fxProps": CAT(10, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "high_angle", "move": "hold", "subject": {"at": [7.2, 0.7, 3.5], "facing": 0, "h": 2.0, "min_d": 12.5}, "start": 0, "end": "end", "size": "wide", "elevation": 15, "elevationTo": 12, "azimuth": -6, "azimuthTo": 0, "fov": 64, "fovTo": 62, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 60 Scared too, but I knew she wouldn't hurt anyone.
    sb.add_shot("60", set_name=C, subject="kid", shot="face_closeup",
        card="Purpose=scared but certain she is kind | Size=face close-up | Continuity=solo kid look cam",
        figs={"kid": {"at": [8.8, 0.0, 4.3], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@scared", "expr": "worried"}, {"kind": "expr", "f": "@hurt", "expr": "happy"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 61 Slowly walked toward her.
    sb.add_shot("61", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=slow walk toward the cat | Size=medium tracking | Continuity=kid east, cat ahead east",
        figs={"kid": {"walk": {"via": [[8.8, 0.0, 4.3], [10.8, 0.0, 4.25]], "frames": [0, 40]}, "facing": -90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"fxProps": CAT(12, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [10.6, 0.5, 4.2], "facing": 0, "h": 1.4, "min_d": 6.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48, "headroom": 0.3}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 62 Legs shaking, nudged a fish onto the ground.
    sb.add_shot("62", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=shaking legs, fish nudged down | Size=medium | Continuity=kid offers fish east to cat",
        figs={"kid": {"at": [10.8, 0.0, 4.25], "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@nudged", "target": [11.8, 0.3, 4.2], "len": 28}, {"kind": "expr", "f": "@shaking", "expr": "worried"}]},
        props=[{"id": "fishhand", "item": "cod", "heldBy": "kid"}],
        raw={"held": {"kid": [{"f": 0, "item": "fishhand"}, {"f": "@nudged", "item": None}]},
             "items": [{"item": "cod", "from": [11.2, 0.8, 4.2], "land": [11.8, 0.05, 4.2], "f": "@nudged", "dur": 8}],
             "fxProps": CAT(12, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [11.4, 0.5, 4.2], "facing": 0, "h": 1.4, "min_d": 6.0}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 63 She walked over and started eating.
    sb.add_shot("63", set_name=C, subject="two:kid,cat", shot="two_shot",
        card="Purpose=cat eats the fish beside him | Size=held wide two-shot | Continuity=kid west, cat east at fish",
        figs={
            "kid": {"at": [10.8, 0.0, 4.25], "facing": -80, "look": "cam"},
            "adult1": {"at": [9.2, 0.0, 3.4], "facing": -100, "look": "cam"},
        },
        acts={"kid": [{"kind": "expr", "f": "@eating", "expr": "happy"}],
              "cat": [{"kind": "sniff", "f": "@eating", "len": 44}]},
        props=[{"id": "fishbowl", "item": "cod", "at": [11.8, 0.0, 4.2], "facing": 0}],
        raw={"fxProps": CAT(12.1, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [11.2, 0.7, 4.2], "facing": 0, "h": 1.6, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.04}], "open": False})

    # 64 Cat rubbed her head against his side.
    sb.add_shot("64", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=head rub against his side | Size=medium | Continuity=cat east touching his side",
        figs={"kid": {"at": [10.8, 0.0, 4.25], "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@rubbed", "expr": "happy_tears"}]},
        raw={"fxProps": CAT(11.6, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [11.2, 0.5, 4.2], "facing": 0, "h": 1.4, "min_d": 5.5}, "azimuth": -12, "azimuthTo": 8, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 65 Curled up beside his feet.
    sb.add_shot("65", set_name=C, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat curled up beside his feet | Size=medium | Continuity=kid seated, cat at his feet south",
        figs={"kid": {"at": [10.8, 0.0, 4.25], "facing": -30, "look": "cam"}},
        acts={"kid": [{"kind": "sit", "f": 16, "len": 56}, {"kind": "expr", "f": "@curled", "expr": "happy"}]},
        raw={"fxProps": CAT(11.5, 4.6, 0)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [11.1, 0.5, 4.35], "facing": 0, "h": 1.2, "min_d": 5.2}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 66 I didn't run. I just stood there.
    sb.add_shot("66", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=standing still, not running | Size=medium | Continuity=kid upright, cat at feet",
        figs={"kid": {"at": [10.8, 0.0, 4.25], "facing": -10, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@stood", "expr": "happy"}]},
        raw={"fxProps": CAT(11.5, 4.6, 0)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [11.1, 0.5, 4.35], "facing": 0, "h": 1.2, "min_d": 5.2}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 67 One by one, creepers peeking outside.
    sb.add_shot("67", set_name=C, subject="kid", shot="wide",
        card="Purpose=creepers peeking out one by one | Size=held wide | Continuity=doorway figures emerging north row",
        figs={
            "kid": {"at": [10.8, 0.0, 4.25], "facing": -80, "look": "cam"},
            "adult1": {"walk": {"via": [[-12.0, 0.0, 2.3], [-12.0, 0.0, 2.8]], "frames": [0, 40]}, "facing": -80, "look": "cam"},
            "mum": {"walk": {"via": [[4.0, 0.0, 2.3], [4.0, 0.0, 2.8]], "frames": [8, 44]}, "facing": -80, "look": "cam"},
            "adult2": {"walk": {"via": [[13.0, 0.0, 2.3], [13.0, 0.0, 2.8]], "frames": [16, 48]}, "facing": -100, "look": "cam"},
        },
        acts={"kid": [{"kind": "expr", "f": 10, "expr": "happy"}]},
        raw={"fxProps": CAT(11.5, 4.6, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [8.2, 0.7, 3.7], "facing": 0, "h": 2.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 68 Some even stepped out of their houses.
    sb.add_shot("68", set_name=C, subject="kid", shot="wide",
        card="Purpose=creepers step out into the street | Size=held wide | Continuity=adults south into the lane",
        figs={
            "kid": {"at": [10.8, 0.0, 4.25], "facing": 80, "look": "mum"},
            "adult1": {"walk": {"via": [[-12.0, 0.0, 2.8], [-12.0, 0.0, 4.0]], "frames": [0, 36]}, "facing": -80, "look": "cam"},
            "mum": {"walk": {"via": [[4.0, 0.0, 2.8], [4.0, 0.0, 4.0]], "frames": [4, 40]}, "facing": -80, "look": "cam"},
            "adult2": {"walk": {"via": [[13.0, 0.0, 2.8], [13.0, 0.0, 4.0]], "frames": [8, 44]}, "facing": -100, "look": "cam"},
        },
        acts={
            "mum": [{"kind": "nod", "f": "@stepped", "len": 20}],
            "kid": [{"kind": "expr", "f": "@stepped", "expr": "happy"}],
        },
        raw={"fxProps": CAT(11.5, 4.6, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [8.2, 0.7, 3.7], "facing": 0, "h": 2.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -6, "azimuthTo": 0, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 69 Elder wasn't convinced.
    sb.add_shot("69", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=elder unconvinced | Size=medium | Continuity=elder at bell front, arms crossed energy",
        figs={"elder": {"walk": {"via": [[0.0, 0.0, 3.4], [0.8, 0.0, 3.6]], "frames": [10, 40]}, "facing": -80, "look": [10.5, 0.5, 4.2]}},
        acts={"elder": [{"kind": "headShake", "f": "@convinced", "len": 28}, {"kind": "expr", "f": "@convinced", "expr": "worried"}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [1.6, 0.7, 3.6], "facing": 0, "h": 2.2, "min_d": 9.0}, "azimuth": -6, "azimuthTo": 2, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 70 He rang the big bell.
    sb.add_shot("70", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=ringing the big bell | Size=medium | Continuity=elder reaching up to the bell rope point",
        figs={"elder": {"at": [0.0, 0.0, 3.4], "facing": 175, "look": [1.0, 6.0, -5.0]}},
        acts={"elder": [{"kind": "reach", "f": "@bell", "target": [spots["bell_at"][0], spots["bell_at"][1] - 1.5, spots["bell_at"][2]], "len": 30}]},
        cam_overrides={"shots": [{"shot": "low_angle", "move": "hold", "subject": {"at": [1.0, 0.7, 2.6], "facing": 0, "h": 6.2, "min_d": 9.5}, "azimuth": -12, "azimuthTo": 8, "elevation": -12, "elevationTo": -14, "fov": 52, "fovTo": 48, "headroom": 0.24}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 71 Everyone gathered, keeping distance from the cat.
    sb.add_shot("71", set_name=C, subject="elder", shot="wide",
        card="Purpose=gathered at a distance from the cat | Size=held wide | Continuity=arc of creepers west, cat east",
        figs={
            "elder": {"at": [2.0, 0.0, 3.6], "facing": -40, "look": "cam"},
            "adult1": {"walk": {"via": [[-3.0, 0.0, 3.6], [-2.2, 0.0, 3.8]], "frames": [10, 44]}, "facing": -70, "look": "cam"},
            "mum": {"walk": {"via": [[5.0, 0.0, 3.2], [5.6, 0.0, 3.4]], "frames": [6, 40]}, "facing": -90, "look": "cam"},
            "kid": {"at": [9.0, 0.0, 4.3], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "present", "f": "@gathered", "len": 26}], "mum": [{"kind": "headDrop", "f": 12, "len": 24}]},
        raw={"fxProps": CAT(10.5, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "high_angle", "move": "hold", "subject": {"at": [6.2, 0.7, 4.05], "facing": 0, "h": 2.0, "min_d": 16.0}, "start": 0, "end": "end", "size": "wide", "elevation": 13, "elevationTo": 10, "azimuth": -6, "azimuthTo": 0, "fov": 62, "fovTo": 60, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 72 He told us about the First Fall.
    sb.add_shot("72", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=telling the First Fall | Size=medium | Continuity=elder presenting to the gathered creepers",
        figs={"elder": {"at": [2.0, 0.0, 3.6], "facing": -70, "look": [8.0, 1.0, 4.0]}},
        acts={"elder": [{"kind": "present", "f": "@fall", "len": 30}, {"kind": "headDrop", "f": "@told", "len": 24}, {"kind": "expr", "f": "@fall", "expr": "sad"}]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [3.4, 0.7, 3.8], "facing": 0, "h": 2.2, "min_d": 8.5}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 73 FLASHBACK: a player once came down from the mountain with his cat.
    sb.add_shot("73", set_name=C, subject="pastplayer", shot="wide", azimuth=-14, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=memory: player comes down from the mountain with his cat | Size=wide tracking | Continuity=pastplayer west from the gate, cat at his heel, villagers frozen",
        figs={
            "pastplayer": {"walk": {"via": [[19.2, 0.0, 3.0], [11.5, 0.0, 3.5]], "frames": [0, 50]}, "facing": 90, "look": "cam"},
            "cat": {"walk": {"via": [[19.6, 0.0, 4.2], [12.2, 0.0, 4.3]], "frames": [6, 52]}, "facing": 90, "look": "cam"},
            "adult1": {"at": [6.5, 0.0, 2.4], "facing": -60, "look": "pastplayer"},
            "mum": {"at": [4.0, 0.0, 2.0], "facing": -70, "look": "pastplayer"},
        },
        acts={
            "adult1": [{"kind": "expr", "f": "@player", "expr": "shock"}],
            "mum": [{"kind": "expr", "f": "@player", "expr": "worried"}],
        },
        raw=FLASH,
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "two:pastplayer,cat", "start": 0, "end": "end", "size": "wide", "azimuth": 6, "azimuthTo": 12, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "pastplayer", "f": [6, "end"]}, {"id": "cat", "f": [6, "end"], "min": 0.05}], "open": False})

    # 74 FLASHBACK: all the creepers ran. Elder Hiss ran too.
    sb.add_shot("74", set_name=C, subject="elder", shot="wide", azimuth=14, azimuth_to=8, fov=58, fov_to=54,
        card="Purpose=memory: the whole village runs, Elder Hiss too | Size=wide tracking | Continuity=brother at the front, elder behind, player+cat advancing east",
        figs={
            "brother": {"walk": {"via": [[2.0, 0.0, 4.0], [-8.0, 0.0, 3.4]], "frames": [0, 46]}, "facing": 90, "look": "cam", "gait": "run"},
            "elder": {"walk": {"via": [[4.0, 0.0, 3.6], [-6.0, 0.0, 3.4]], "frames": [0, 52]}, "facing": 90, "look": "cam", "gait": "run"},
            "mum": {"walk": {"via": [[8.0, 0.0, 3.0], [-2.0, 0.0, 3.9]], "frames": [4, 54]}, "facing": 90, "look": "cam", "gait": "run"},
            "adult1": {"walk": {"via": [[10.0, 0.0, 2.6], [0.0, 0.0, 3.0]], "frames": [8, 56]}, "facing": 90, "look": "cam", "gait": "run"},
            "pastplayer": {"walk": {"via": [[11.5, 0.0, 3.5], [8.0, 0.0, 3.6]], "frames": [0, 52]}, "facing": 90, "look": "cam"},
            "cat": {"walk": {"via": [[12.2, 0.0, 4.3], [9.0, 0.0, 4.3]], "frames": [0, 50]}, "facing": 90, "look": "cam"},
        },
        acts={"elder": [{"kind": "panicJump", "f": "@ran", "n": 2, "every": 14, "hop": 0.24}]},
        raw={**FLASH, "tags": ["ignore:elder@0-2"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "elder", "start": 0, "end": "end", "size": "wide", "azimuth": 16, "azimuthTo": 10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 75 FLASHBACK: his big brother was the first to run.
    sb.add_shot("75", set_name=C, subject="brother", shot="medium", azimuth=16, azimuth_to=10, fov=52, fov_to=48,
        card="Purpose=memory: big brother leads the run, first and fastest | Size=medium tracking | Continuity=brother ahead west, elder chasing",
        figs={
            "brother": {"walk": {"via": [[-8.0, 0.0, 3.4], [-16.0, 0.0, 3.1]], "frames": [0, 40]}, "facing": 90, "look": "cam", "gait": "run"},
            "elder": {"walk": {"via": [[-6.0, 0.0, 3.4], [-13.0, 0.0, 3.6]], "frames": [0, 42]}, "facing": 90, "look": "brother", "gait": "run"},
        },
        acts={"elder": [{"kind": "reach", "f": "@first", "target": [-17.0, 1.0, 3.0], "len": 34}]},
        raw=FLASH,
        cam_overrides={"shots": [{"shot": "medium", "move": "track", "subject": "two:brother,elder", "start": 0, "end": "end", "size": "medium", "sizeTo": "medium", "azimuth": 16, "azimuthTo": 10, "fov": 52, "fovTo": 48, "headroom": 0.24}]},
        compose={"see": [{"id": "brother", "f": [4, "end"]}, {"id": "elder", "f": [4, "end"]}], "open": False})

    # 76 FLASHBACK END: but he never came back (the grade fades back to the present).
    sb.add_shot("76", set_name=C, subject="elder", shot="medium", azimuth=10, azimuth_to=6,
        card="Purpose=memory's end: the brother walks into the dark and never returns | Size=medium | Continuity=elder west, reaching after the receding brother",
        figs={
            "elder": {"at": [-12.5, 0.0, 4.0], "facing": 90, "look": "brother"},
            "brother": {"walk": {"via": [[-16.5, 0.0, 2.8], [-18.6, 0.0, 2.6]], "frames": [0, 30]}, "facing": 90, "look": "cam"},
        },
        acts={"elder": [{"kind": "reach", "f": 0, "target": [-19.0, 1.0, 2.4], "len": 30},
                        {"kind": "headDrop", "f": "@never", "len": 30},
                        {"kind": "expr", "f": "@never", "expr": "sad"}]},
        raw={"flashback": [[0, 1.0], ["end-14", 1.0], ["end", 0.0]]},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-14.2, 0.7, 3.5], "facing": 0, "h": 2.1, "min_d": 10.0}, "azimuth": -6, "azimuthTo": 2, "fov": 54, "fovTo": 50}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 77 That's why we hide from cats... and players.
    sb.add_shot("77", set_name=C, subject="two:elder,kid", shot="two_shot",
        card="Purpose=the law stated plainly | Size=held wide two-shot | Continuity=elder west pointing east at cat",
        figs={
            "elder": {"at": [2.0, 0.0, 3.6], "facing": -80, "look": "kid"},
            "kid": {"at": [9.0, 0.0, 4.3], "facing": 80, "look": "elder"},
        },
        acts={"elder": [{"kind": "point", "f": "@cats", "target": [10.5, 0.5, 4.2], "len": 28}]},
        raw={"fxProps": CAT(10.5, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [5.5, 0.7, 3.9], "facing": 0, "h": 2.0, "min_d": 13.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 78 Nobody said anything. The whole village went quiet.
    sb.add_shot("78", set_name=C, subject="kid", shot="wide",
        card="Purpose=village quiet after the story | Size=held wide | Continuity=all still, cat sitting east",
        figs={
            "kid": {"at": [9.0, 0.0, 4.3], "facing": -80, "look": "elder"},
            "elder": {"at": [2.0, 0.0, 3.6], "facing": -80, "look": "kid"},
            "mum": {"at": [4.0, 0.0, 4.0], "facing": -85, "look": "cam"},
            "adult1": {"at": [-8.0, 0.0, 3.8], "facing": -80, "look": "cam"},
        },
        acts={
            "kid": [{"kind": "headDrop", "f": "@quiet", "len": 36}],
            "elder": [{"kind": "headDrop", "f": "@quiet", "len": 30}],
            "mum": [{"kind": "expr", "f": "@quiet", "expr": "sad"}],
            "adult1": [{"kind": "headDrop", "f": "@quiet", "len": 28}],
        },
        raw={"fxProps": CAT(10.5, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.2, 0.7, 4.1], "facing": 0, "h": 2.0, "min_d": 13.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -8, "azimuthTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 79 Scratching at the village gate.
    sb.add_shot("79", set_name=C, subject="kid", shot="wide", azimuth=-14, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=scratching at the gate, all turn | Size=wide | Continuity=cat turns east, kid stares east",
        acts={
            "kid": [{"kind": "expr", "f": "@scratching", "expr": "shock"}],
            "elder": [{"kind": "expr", "f": "@scratching", "expr": "worried"}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        figs={
            "kid": {"at": [9.0, 0.0, 4.3], "facing": -90, "look": "cam"},
            "elder": {"at": [3.8, 0.0, 3.8], "facing": -80, "look": "kid"},
            "cat": {"at": [11.8, 0.0, 3.4], "facing": -90, "look": [20.0, 0.6, 4.0]},
        },
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [7.4, 0.7, 4.0], "facing": 0, "h": 2.0, "min_d": 13.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 80 My cat turned toward the sound.
    sb.add_shot("80", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat turns east toward the gate sound | Size=medium | Continuity=kid watching cat orient east",
        figs={
            "kid": {"at": [9.0, 0.0, 4.3], "facing": -80, "look": "cam"},
            "cat": {"at": [11.8, 0.0, 3.4], "facing": -90, "look": [20.0, 0.6, 4.0]},
        },
        acts={"kid": [{"kind": "expr", "f": "@turned", "expr": "worried"}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [10.4, 0.5, 3.9], "facing": 0, "h": 1.5, "min_d": 7.0}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 81 She ran toward the gate before he could stop her.
    sb.add_shot("81", set_name=C, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=cat bolts east, kid chases | Size=wide tracking | Continuity=kid sprint east, cat racing for the gate",
        figs={
            "kid": {"walk": {"via": [[9.0, 0.0, 4.3], [16.0, 0.0, 4.2]], "frames": [0, 44]}, "facing": -90, "look": "cam", "gait": "run"},
            "cat": {"walk": {"via": [[11.8, 0.0, 3.4], [16.0, 0.0, 3.8], [19.4, 0.0, 4.0]], "frames": [0, 40]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "reach", "f": "@stop", "target": [18.0, 0.8, 4.0], "len": 24}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [14.5, 0.7, 4.0], "facing": 0, "h": 1.7, "min_d": 13.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 60, "fovTo": 56, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 82 I chased after her.
    sb.add_shot("82", set_name=C, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=chasing her to the gate | Size=wide tracking | Continuity=kid east into the gate mouth",
        figs={"kid": {"walk": {"via": [[16.0, 0.0, 4.2], [19.0, 0.0, 4.1]], "frames": [0, 36]}, "facing": -90, "look": "cam", "gait": "run"}},
        acts={"kid": [{"kind": "expr", "f": "@chased", "expr": "worried"}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [17.6, 0.7, 4.0], "facing": 0, "h": 1.7, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.32}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 83 HUGE player on top of the gate arch. (CUT to mouth)
    sb.add_shot("83", set_name=M, cut=True, subject="playerkid", shot="low_angle", azimuth=-20, azimuth_to=-14, fov=54, fov_to=50,
        card="Purpose=huge player silhouetted on the arch, cat at the gate below | Size=low-angle wide | Continuity=player on top of the arch, kid small below, cat looking up",
        figs={
            "playerkid": {"at": [7.5, 7.0, -5.0], "facing": 0, "look": "kid"},
            "kid": {"at": [9.6, 0.0, -2.2], "facing": 175, "look": [7.5, 8.2, -5.0]},
            "cat": {"at": [8.4, 0.0, -2.6], "facing": 180, "look": [7.5, 7.8, -5.0]},
        },
        acts={
            "playerkid": [{"kind": "expr", "f": 8, "expr": "neutral"}, {"kind": "headDrop", "f": 16, "len": 30}],
            "kid": [{"kind": "expr", "f": "@above", "expr": "shock"}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        raw={},
        cam_overrides={"shots": [{"shot": "low_angle", "move": "hold", "subject": {"at": [7.5, 0.0, -3.8], "facing": 0, "h": 10.5, "min_d": 13.0}, "azimuth": -12, "azimuthTo": 8, "elevation": -3, "elevationTo": -5, "fov": 58, "fovTo": 54, "headroom": 0.2}]},
        compose={"see": [{"id": "playerkid", "f": [6, "end"]}, {"id": "kid", "f": [6, "end"]}], "open": False})

    # 84 The other creepers followed to see. The player drops down among them.
    sb.add_shot("84", set_name=M, subject="kid", shot="wide",
        card="Purpose=creepers spill out of the arch, player leaps down | Size=held wide | Continuity=player lands centre, cat runs to him, crowd rings them",
        figs={
            "kid": {"at": [9.6, 0.0, -2.2], "facing": 168, "look": "playerkid"},
            "playerkid": {"keys": [
                {"at": [7.5, 7.0, -4.6], "f": 0, "facing": 0},
                {"at": [7.2, 7.0, -3.6], "f": 8, "facing": 0},
                {"at": [6.8, 0.0, 1.4], "f": 24, "facing": 5},
                {"at": [6.8, 0.0, 1.4], "f": "end", "facing": 5},
            ], "look": "cam"},
            "cat": {"walk": {"via": [[8.4, 0.0, -2.6], [8.3, 0.0, 0.6]], "frames": [10, 34]}, "facing": 0, "look": "playerkid"},
            "elder": {"walk": {"via": [[7.0, 0.0, -4.6], [6.6, 0.0, -1.8], [4.6, 0.0, 1.6]], "frames": [4, 44]}, "facing": -90, "look": "playerkid", "gait": "run"},
            "mum": {"walk": {"via": [[8.4, 0.0, -4.6], [9.6, 0.0, 1.8]], "frames": [8, 48]}, "facing": -90, "look": "playerkid", "gait": "run"},
            "adult1": {"walk": {"via": [[6.4, 0.0, -4.6], [6.8, 0.0, -2.0], [3.6, 0.0, 0.6]], "frames": [12, 52]}, "facing": -90, "look": "playerkid", "gait": "run"},
        },
        acts={
            "playerkid": [{"kind": "land", "f": 24, "len": 14}],
            "elder": [{"kind": "expr", "f": 22, "expr": "shock"}],
            "cat": [{"kind": "sit", "f": 38}],
        },
        raw={"tags": ["airborne:playerkid@0-24"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.4, 0.7, 3.4], "facing": 0, "h": 2.2, "min_d": 12.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "kid", "f": [6, "end"]}], "open": False})

    # 85 Then they saw him.
    sb.add_shot("85", set_name=M, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=elder sees the huge player | Size=medium reaction | Continuity=elder staring up-east at the player, cat at his feet",
        figs={
            "elder": {"at": [4.6, 0.0, 1.6], "facing": -90, "look": "playerkid"},
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": 170, "look": "elder"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={"elder": [{"kind": "expr", "f": "@saw", "expr": "shock"}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [5.9, 0.7, 1.5], "facing": 0, "h": 2.2, "min_d": 7.0}, "azimuth": -6, "azimuthTo": 0, "fov": 48, "fovTo": 44}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 86 One player. One cat.
    sb.add_shot("86", set_name=M, subject="two:playerkid,cat", shot="two_shot",
        card="Purpose=one player, one cat tableau | Size=held wide | Continuity=player standing over the sitting cat at his feet",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": -115, "look": "cat"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "expr", "f": 6, "expr": "neutral"}, {"kind": "nod", "f": 18, "len": 14}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [7.6, 0.7, 1.2], "facing": 0, "h": 2.4, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 56, "fovTo": 52, "headroom": 0.3}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 87 Just like the First Fall.
    sb.add_shot("87", set_name=M, subject="elder", shot="dutch", azimuth=-16, azimuth_to=-12,
        card="Purpose=just like the First Fall (dread tilt) | Size=dutch medium | Continuity=elder frozen staring at the player",
        figs={"elder": {"at": [4.6, 0.0, 1.6], "facing": -90, "look": [6.8, 1.2, 1.4]}},
        acts={"elder": [{"kind": "expr", "f": "@fall", "expr": "worried"}, {"kind": "headDrop", "f": "@fall", "len": 26}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [4.6, 0.9, 1.6], "facing": 0, "h": 2.2, "min_d": 7.5}, "start": 0, "end": "end", "size": "medium", "azimuth": -16, "azimuthTo": -12, "fov": 52, "fovTo": 48, "headroom": 0.3}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 88 Everyone froze. Some started backing away.
    sb.add_shot("88", set_name=M, subject="kid", shot="wide",
        card="Purpose=freeze, backing away | Size=held wide | Continuity=creepers stepping back west, kid frozen centre, player and cat still",
        figs={
            "kid": {"at": [6.2, 0.0, 3.8], "facing": 168, "look": "playerkid"},
            "elder": {"at": [4.6, 0.0, 1.6], "facing": -90, "look": "playerkid"},
            "mum": {"walk": {"via": [[4.4, 0.0, 3.2], [3.0, 0.0, 3.5]], "frames": [0, 36]}, "facing": -90, "look": "playerkid"},
            "adult1": {"walk": {"via": [[3.4, 0.0, 2.6], [1.8, 0.0, 2.9]], "frames": [0, 36]}, "facing": -90, "look": "playerkid"},
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": 170, "look": "kid"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={
            "elder": [{"kind": "expr", "f": "@froze", "expr": "shock"}],
            "mum": [{"kind": "backWalk", "f": 0, "len": 30}],
            "adult1": [{"kind": "backWalk", "f": 2, "len": 30}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [4.8, 0.7, 3.8], "facing": 0, "h": 2.2, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 60, "fovTo": 56, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 89 I couldn't move either.
    sb.add_shot("89", set_name=M, subject="kid", shot="face_closeup",
        card="Purpose=couldn't move (frozen kid) | Size=face close-up | Continuity=solo kid look cam",
        figs={"kid": {"at": [6.2, 0.0, 3.8], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@move", "expr": "shock"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 90 The player looked at all of us.
    sb.add_shot("90", set_name=M, subject="playerkid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=player looks over the crowd | Size=medium | Continuity=player slow head sweep over the frozen creepers",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": 0, "look": "kid"},
            "kid": {"at": [6.2, 0.0, 3.8], "facing": 168, "look": "playerkid"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "headShake", "f": "@looked", "len": 24}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [6.6, 0.7, 2.4], "facing": 0, "h": 2.3, "min_d": 9.0}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}], "open": False})

    # 91 Then he looked down at the cat.
    sb.add_shot("91", set_name=M, subject="playerkid", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=looks down at the cat | Size=medium | Continuity=player head drops to the cat at his feet",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": -115, "look": "cat"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "headDrop", "f": "@down", "len": 26}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.5, 0.7, 1.0], "facing": 0, "h": 2.4, "min_d": 7.5}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.04}], "open": False})

    # 92 He carefully picked her up.
    sb.add_shot("92", set_name=M, subject="playerkid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=carefully picking her up (kneel + reach) | Size=medium | Continuity=player kneels to the cat at his feet",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": -115, "look": "cat"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={
            "playerkid": [{"kind": "kneel", "f": 8, "len": 44}, {"kind": "reach", "f": "@picked", "target": [8.3, 0.3, 0.6], "len": 28}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.5, 0.7, 1.0], "facing": 0, "h": 2.4, "min_d": 7.5}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}], "open": False})

    # 93 She didn't struggle. She just stayed with him. (cat now held fx sprite)
    sb.add_shot("93", set_name=M, subject="two:playerkid,kid", shot="two_shot",
        card="Purpose=cat stays with him, held | Size=held wide two-shot | Continuity=player standing holding cat, kid watching",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": 0, "look": "kid"},
            "kid": {"at": [6.2, 0.0, 3.8], "facing": 168, "look": "playerkid"},
            "cat": {"at": [6.8, 0.85, 2.0], "facing": 0, "look": "kid"},
        },
        acts={"playerkid": [{"kind": "expr", "f": "@struggle", "expr": "happy"}], "kid": [{"kind": "bounce", "f": "@struggle", "n": 1, "every": 1, "hop": 0.08}], "cat": [{"kind": "sit", "f": 0}]},
        raw={"tags": ["airborne:cat@0-end"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.6, 0.7, 2.4], "facing": 0, "h": 2.3, "min_d": 9.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 55, "fovTo": 51, "headroom": 0.3}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.04}], "open": False})

    # 94 He turned and walked away, carrying her.
    sb.add_shot("94", set_name=M, subject="playerkid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=player walks away carrying her | Size=wide tracking | Continuity=player east along the ledge, kid watching",
        figs={
            "playerkid": {"walk": {"via": [[6.8, 0.0, 1.4], [12.6, 0.0, 1.0]], "frames": [0, 48]}, "facing": -90, "look": "cam"},
            "kid": {"at": [6.2, 0.0, 3.8], "facing": -80, "look": "playerkid"},
            "cat": {"keys": [
                {"at": [7.55, 0.85, 1.55], "f": 0, "facing": -60},
                {"at": [10.45, 0.85, 1.35], "f": 24, "facing": -80},
                {"at": [13.35, 0.85, 1.15], "f": 48, "facing": -80},
            ], "look": "kid"},
        },
        acts={"playerkid": [{"kind": "expr", "f": 10, "expr": "neutral"}], "cat": [{"kind": "sit", "f": 0}]},
        raw={"tags": ["airborne:cat@0-end"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "playerkid", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "playerkid", "f": [6, "end"]}], "open": False})

    # 95 Watched until he disappeared. Sigh of relief.
    sb.add_shot("95", set_name=M, subject="kid", shot="wide",
        card="Purpose=watching him go, sigh of relief | Size=held wide | Continuity=player exits east, creepers sag with relief",
        figs={
            "kid": {"at": [6.2, 0.0, 3.8], "facing": -80, "look": "playerkid"},
            "playerkid": {"keys": [
                {"at": [12.6, 0.0, 1.0], "f": 0},
                {"at": [13.6, 0.0, 1.0], "f": 26},
                {"at": [13.6, 0.0, 1.0], "f": 30, "hidden": True},
            ], "facing": -90, "look": "cam"},
            "cat": {"keys": [
                {"at": [13.35, 0.85, 1.15], "f": 0, "facing": -80},
                {"at": [13.9, 0.85, 1.1], "f": 26, "facing": -80},
                {"at": [13.9, 0.85, 1.1], "f": 30, "hidden": True},
            ], "look": "kid"},
            "elder": {"at": [4.6, 0.0, 1.6], "facing": -80, "look": "playerkid"},
            "mum": {"at": [4.4, 0.0, 3.2], "facing": -80, "look": "playerkid"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@relief", "expr": "happy"}],
            "elder": [{"kind": "headDrop", "f": "@sighed", "len": 28}],
            "mum": [{"kind": "headDrop", "f": "@sighed", "len": 24}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        raw={"tags": ["airborne:cat@0-end"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [5.6, 0.7, 3.8], "facing": 0, "h": 2.2, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 96 For the first time I conquered my fear. Proud.
    sb.add_shot("96", set_name=M, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=conquered my fear, proud | Size=medium | Continuity=kid at the arch, fish bowl waiting by the dark opening behind him",
        figs={"kid": {"at": [7.1, 0.0, 2.2], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@proud", "expr": "happy_tears"}, {"kind": "bounce", "f": "@conquered", "n": 2, "every": 13, "hop": 0.2}]},
        props=[{"id": "fishbowl", "item": "bowl", "at": [7.6, 0.0, -2.8], "facing": 0}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 97 I wonder if everything we were taught was wrong.
    sb.add_shot("97", set_name=M, subject="kid", shot="face_closeup",
        card="Purpose=wondering if the teachings were wrong | Size=face close-up | Continuity=solo kid look cam, arch dark behind",
        figs={"kid": {"at": [7.1, 0.0, 2.2], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@wrong", "expr": "worried"}, {"kind": "headDrop", "f": "@wonder", "len": 28}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 98 Fish by the gate just in case; the parting look back, then north into the dark. Fade.
    sb.add_shot("98", set_name=M, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=leaves a fish by the gate, looks back, walks north into the dark | Size=wide tracking | Continuity=fish onto the bowl, kid enters the arch with a last look at us",
        figs={"kid": {"keys": [
            {"at": [7.1, 0.0, 2.2], "f": 0, "facing": 180, "gait": "walk", "look": [7.6, 0.4, -2.8]},
            {"at": [7.5, 0.0, -1.5], "f": 47, "facing": 180, "gait": "walk", "look": [7.6, 0.4, -2.8]},
            {"at": [7.6, 0.0, -4.6], "f": 62, "facing": 180, "look": "cam"},
        ]}},
        acts={
            "kid": [{"kind": "reach", "f": "@gate", "target": [7.6, 0.4, -2.8], "len": 26},
                    {"kind": "expr", "f": "@back", "expr": "happy_tears"}],
        },
        props=[{"id": "fishbowl", "item": "bowl", "at": [7.6, 0.0, -2.8], "facing": 0},
               {"id": "fishhand", "item": "cod", "heldBy": "kid"}],
        raw={
            "held": {"kid": [{"f": 0, "item": "fishhand"}, {"f": "@gate", "item": None}]},
            "items": [{"item": "cod", "from": [7.6, 0.8, -2.2], "land": [7.6, 0.14, -2.8], "f": "@gate", "dur": 8}],
            "fadeBlack": [[0, 0.0], ["end-24", 0.0], ["end", 1.0]],
        },
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": 168, "azimuthTo": 172, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})


    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
