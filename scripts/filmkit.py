#!/usr/bin/env python3
"""filmkit.py — the small, honest wrapper every `in-this-town` rework uses.

It exists because `ShotBuilder` is strict in ways that are easy to get wrong from an MD file:
casts must persist inside a set (CAST_POP), actors may not step more than 1.0 m without a cut,
a quoted line needs a mouth, and a named object needs the camera on it. This wrapper keeps the
author honest by construction:

  * `Film` holds the cast, the sets and the last known position of every actor per set, so a
    character never teleports and never pops.
  * `shot()` takes `subject` as *the thing the line names* (an actor id, or a point for a prop /
    place). If you pass a point, the camera frames it; if you pass an actor on a line that names
    a thing, `warn_named()` tells you.
  * `walk()` builds a legal path from the actor's last position, so a long move becomes a walk,
    not a teleport.
  * `say()` adds the `talk` act and returns the shot id, so dialogue cannot ship silent.
  * `step()` uses motion.gait_keys so a "step closer" beat is 0.6 m of real movement instead of a
    snap.

Everything it produces is plain `ShotBuilder` input; nothing here changes the renderer.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402
from mcshort.motion import gait_keys  # noqa: E402


class Film:
    def __init__(self, slug: str, cast: dict, default_set: str, sets: list[str], topic: str = "in-this-town"):
        self.slug = slug
        self.sets = sets
        self.sb = ShotBuilder(topic, cast=cast, default_set=default_set, slug=slug)
        self.cast = cast
        self.default_set = default_set
        # last legal position per (set, actor), so walks start where the actor really is
        self.pos: dict[tuple[str, str], list[float]] = {}
        self.face: dict[tuple[str, str], float] = {}
        self.last_set = default_set
        self._nudges: list[str] = []
        self._cur_shot: str = "__next__"
        self._prev: tuple[str, dict] | None = None

    # ---------------------------------------------------------------- bookkeeping
    def where(self, actor: str, set_name: str | None = None) -> list[float] | None:
        return self.pos.get((set_name or self.last_set, actor))

    def _remember(self, set_name: str, figs: dict) -> None:
        for fid, fs in figs.items():
            if isinstance(fs.get("facing"), (int, float)):
                self.face[(set_name, fid)] = float(fs["facing"])
            pts = []
            if isinstance(fs.get("at"), list):
                pts.append(fs["at"])
            via = (fs.get("walk") or {}).get("via") or []
            if via and isinstance(via[-1], list):
                pts.append(via[-1])
            for k in fs.get("keys") or []:
                if isinstance(k, dict) and isinstance(k.get("at"), list):
                    pts.append(k["at"])
            if pts:
                self.pos[(set_name, fid)] = [float(v) for v in pts[-1]]

    # ---------------------------------------------------------------- movement helpers
    def walk(self, actor: str, to: list[float], start: int | str = 0, frames: int | None = None,
             gait: str = "walk", set_name: str | None = None, look=None, facing: float | None = None) -> dict:
        """A legal figure spec: begin where the actor really is, walk to `to`.

        If the actor has never been placed in this set the caller must give an explicit `at`
        (use `place()`), because a character cannot walk in from nowhere.
        """
        sn = set_name or self.last_set
        frm = self.where(actor, sn)
        if frm is None:
            raise ValueError(f"{self.slug}: walk({actor}) in '{sn}' with no prior position — call place() first")
        via = [[round(frm[0], 3), round(frm[1], 3), round(frm[2], 3)], [round(to[0], 3), round(to[1], 3), round(to[2], 3)]]
        dist = math.hypot(to[0] - frm[0], to[2] - frm[2])
        if frames is None:
            speed = {"walk": 0.11, "hurry": 0.17, "run": 0.24}[gait]
            frames = max(8, int(round(dist / speed)))
        spec: dict = {"walk": {"via": via, "frames": [0, int(frames)]}}
        if facing is not None:
            spec["facing"] = facing
        elif dist > 0.2:
            spec["facing"] = round(-math.degrees(math.atan2(to[0] - frm[0], to[2] - frm[2])), 1)
        if look is not None:
            spec["look"] = look
        if gait == "run":
            spec["gait"] = "run"
        self._remember(sn, {actor: spec})
        return spec

    # ---------------------------------------------------------------- ground
    def _set_solids(self, set_name: str) -> dict | None:
        """{(x,y,z): block-id} for a set's voxel file, cached. None when the set has no file."""
        cache = self.__dict__.setdefault("_solids", {})
        if set_name in cache:
            return cache[set_name]
        from pathlib import Path
        import json as _json
        root = Path(__file__).resolve().parents[1]
        f = root / "projects" / self.slug / "sets" / f"{set_name}.voxel.json"
        if not f.is_file():
            cache[set_name] = None
            return None
        v = _json.loads(f.read_text(encoding="utf-8"))
        pal = v.get("palette") or {}
        cells: dict = {}
        for o in v.get("ops") or []:
            op = o.get("op")
            if op == "block" and o.get("at"):
                cells[tuple(int(v2) for v2 in o["at"][:3])] = pal.get(o.get("block"), o.get("block"))
            elif op == "fill":
                a, b = o.get("from"), o.get("to")
                if not (isinstance(a, list) and isinstance(b, list)):
                    continue
                for x in range(min(a[0], b[0]), max(a[0], b[0]) + 1):
                    for y in range(min(a[1], b[1]), max(a[1], b[1]) + 1):
                        for z in range(min(a[2], b[2]), max(a[2], b[2]) + 1):
                            cells[(x, y, z)] = pal.get(o.get("block"), o.get("block"))
        cache[set_name] = cells
        return cells

    def stand_y(self, set_name: str, x: float, z: float, y_hint: float = 0.0) -> float | None:
        """The y a body's feet belong at, standing at (x, z).

        mcq fails a figure whose body is inside a solid block (CLIP) and a figure floating above the
        solid top under it (FLOAT). Both come from the same mistake: a caller writing `y=0.0` for a
        spot where the floor is at y=1 (a plank floor, a step, a log). Returns the height of the
        first open cell at or above `y_hint` whose cell below is solid, or None if it cannot tell.
        """
        cells = self._set_solids(set_name)
        if cells is None:
            return None
        xi, zi = math.floor(x), math.floor(z)
        y = math.floor(y_hint)
        for probe in range(y, y + 8):
            if (xi, probe, zi) not in cells and (xi, probe - 1, zi) in cells:
                return float(probe)
        return None

    def legal_spot(self, set_name: str, x: float, z: float, y_hint: float = 0.0,
                   body_r: float = 0.30) -> tuple[list[float], str] | None:
        """Nearest (x, y, z) where a body of radius `body_r` stands legally.

        "Legally" is mcq's own test: solid ground under the feet, and no solid cell in the body's
        footprint from the knees up. A caller writing a round number like [-12.6, 0, 2.2] next to a
        raised plank floor puts a shoulder inside the neighbouring cell, which mcq reports as
        CLIP ("body inside a block") and refuses the render for.
        """
        cells = self._set_solids(set_name)
        if cells is None:
            return None

        def legal(px, pz):
            xi, zi = math.floor(px), math.floor(pz)
            top = None
            for probe in range(math.floor(y_hint), math.floor(y_hint) + 8):
                if (xi, probe, zi) not in cells and (xi, probe - 1, zi) in cells:
                    top = probe
                    break
            if top is None:
                return None
            # the body's footprint at knee and chest height must be open
            for dy in (1, 2):
                for ox in (-body_r, 0.0, body_r):
                    for oz in (-body_r, 0.0, body_r):
                        if (math.floor(px + ox), top + dy - 1, math.floor(pz + oz)) in cells:
                            return None
            return [round(px, 3), float(top), round(pz, 3)]

        hit = legal(x, z)
        if hit:
            return hit, "as placed"
        # spiral out in 0.25 m steps up to 1 m; prefer the closest legal spot
        for radius in (0.25, 0.5, 0.75, 1.0):
            best = None
            for dx, dz in ((radius, 0), (-radius, 0), (0, radius), (0, -radius),
                           (radius, radius), (-radius, radius), (radius, -radius), (-radius, -radius)):
                spot = legal(x + dx, z + dz)
                if spot and (best is None or math.hypot(spot[0] - x, spot[2] - z) < math.hypot(best[0] - x, best[2] - z)):
                    best = spot
            if best:
                return best, f"nudged {math.hypot(best[0] - x, best[2] - z):.2f} m to legal ground"
        return None

    @staticmethod
    def face_to(frm: list[float], to: list[float]) -> float:
        """The engine's facing convention: 0 = +Z, -90 = +X (right), +90 = -X (left)."""
        return round(math.degrees(math.atan2(to[0] - frm[0], to[2] - frm[2])), 1) * -1

    def place(self, actor: str, at: list[float], facing: float | None = 0, look=None,
              set_name: str | None = None, face: list[float] | None = None, **extra) -> dict:
        sn = set_name or self.last_set
        prev = self.where(actor, sn)
        if prev is not None and not extra.get("allow_jump") and not extra.get("cut"):
            jump = math.hypot(at[0] - prev[0], at[2] - prev[2])
            if jump > 1.0:
                raise ValueError(
                    f"{self.slug}: place({actor}) jumps {jump:.1f} m inside '{sn}' — use walk() or cut=True")
        # A body at a round number is often half inside the floor or the block beside it; mcq
        # refuses the render for that (CLIP). Snap to the nearest legal spot instead.
        _spot = self.legal_spot(sn, float(at[0]), float(at[2]), float(at[1]))
        if _spot is not None and _spot[1] != "as placed":
            at = _spot[0]
            self._nudges.append(f"shot {self._cur_shot} {actor} in '{sn}': {_spot[1]}")
        elif _spot is None:
            self._nudges.append(
                f"shot {self._cur_shot} {actor} at {list(at)} in '{sn}' has no legal standing spot "
                f"within 1 m (no floor, or solid at body height) - mcq will refuse this shot")
        if face is not None:
            facing = self.face_to(at, face)
        spec = {"at": [round(float(v), 3) for v in at], "facing": facing}
        if look is not None:
            spec["look"] = look
        spec.update({k: v for k, v in extra.items() if k not in ("allow_jump", "cut")})
        self._remember(sn, {actor: spec})
        return spec

    def step(self, actor: str, at: list[float], facing: float, n: int, dist: float = 0.62, look=None,
             set_name: str | None = None) -> dict:
        """A real 0.6 m step-and-return (gait_keys): a beat the viewer can see, not a snap."""
        sn = set_name or self.last_set
        keys = gait_keys([round(float(v), 3) for v in at], facing, n, dist=dist, look=look)
        spec = {"keys": keys, "facing": facing}
        if look is not None:
            spec["look"] = look
        self._remember(sn, {actor: {"keys": [{"at": at}]}})
        return spec

    # ---------------------------------------------------------------- shots
    def shot(self, sid: str, *, set_name: str | None = None, subject=None, shot: str = "medium",
             figs: dict | None = None, acts: dict | None = None, props: list | None = None,
             raw: dict | None = None, card: str = "", speak: str | list[str] | None = None,
             cut: bool = False, compose: dict | None = None, cam: dict | None = None,
             scene: bool = False, fit: bool | None = None, frame: list[str] | None = None,
             **cam_kw) -> None:
        """`scene=True` = a new scene starts here (a place/time change): actors may be placed fresh,
        and the film's cast is NOT dragged in from the previous shot. It is not a `cut` transition
        (that budget is for in-scene jumps); the renderer already cuts between sets."""
        """One cue = one shot. `speak` names the actor(s) whose mouths must move (contract law 5)."""
        # A shot with no explicit set returns to the film's default set. Without this, one cue that
        # dips into a second set (dusk/night/flashback) silently relocates EVERY later shot into it.
        # builders call place() BEFORE shot(), so attribute a nudge to the shot being built: it is
        # recorded as "next shot" and resolves to sid once this shot starts.
        if self._nudges:
            resolved = [n.replace("shot __next__", f"shot {sid}") for n in self._nudges]
            self._nudges[:] = resolved
        self._cur_shot = sid
        sn = set_name or (self.default_set if scene else self.last_set)
        figs = dict(figs or {})
        acts = {k: list(v) for k, v in (acts or {}).items()}
        if speak:
            for who in ([speak] if isinstance(speak, str) else speak):
                if who in figs and not any(a.get("kind") == "talk" for a in acts.get(who, [])):
                    acts.setdefault(who, []).append({"f": 0, "kind": "talk", "len": 9999})
        if scene:
            raw = {**(raw or {}), "tags": [*(raw or {}).get("tags", []), "_scene"]}
        if card:
            raw = {**(raw or {}), "tags": [*(raw or {}).get("tags", [])]}
        # Law 1 by construction: inside a set, everyone already there stays there (`at: prev`)
        # unless the author moves them or genuinely removes them (poof / hidden).
        if not cut and not scene and self._prev and self._prev[0] == sn:
            prev_figs = self._prev[1]
            prev_acts = self._prev[2] if len(self._prev) > 2 else {}
            for fid, prev_spec in prev_figs.items():
                if fid in figs:
                    continue
                if any(a.get("kind") == "poof" for a in prev_acts.get(fid, [])):
                    continue
                spec: dict = {"at": "prev"}
                if (sn, fid) in self.face:
                    spec["facing"] = self.face[(sn, fid)]
                figs[fid] = spec
        self._remember(sn, figs)
        self.last_set = sn
        self._prev = (sn, {k: dict(v) for k, v in figs.items()}, {k: list(v) for k, v in acts.items()})
        kwargs = {**(cam or {}), **cam_kw}
        self.sb.add_shot(
            sid, set_name=sn, subject=subject if subject is not None else (next(iter(figs)) if figs else None),
            shot=shot, figs=figs, acts=acts, props=props, raw=raw, card=card, cut=cut or scene,
            compose=compose, fit=fit, frame=frame, **kwargs,
        )

    def point(self, at: list[float], h: float = 1.6, w: float | None = None, **kw) -> dict:
        """A camera subject that frames a place/object instead of a person (contract law 2)."""
        d = {"at": [round(float(v), 3) for v in at], "h": float(h)}
        if w is not None:
            d["w"] = float(w)
        d.update(kw)
        return d

    @staticmethod
    def chest_leap(from_at: list[float], chest_at: list[float], land_at: list[float], **kw) -> dict:
        """Jump-over-rim chest arc helper (delegates to ShotBuilder.chest_leap)."""
        return ShotBuilder.chest_leap(from_at, chest_at, land_at, **kw)

    def write(self, proj_dir: Path) -> Path:
        return self.sb.write(proj_dir)
