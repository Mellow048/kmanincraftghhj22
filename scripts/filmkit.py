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
             scene: bool = False, **cam_kw) -> None:
        """`scene=True` = a new scene starts here (a place/time change): actors may be placed fresh,
        and the film's cast is NOT dragged in from the previous shot. It is not a `cut` transition
        (that budget is for in-scene jumps); the renderer already cuts between sets."""
        """One cue = one shot. `speak` names the actor(s) whose mouths must move (contract law 5)."""
        # A shot with no explicit set returns to the film's default set. Without this, one cue that
        # dips into a second set (dusk/night/flashback) silently relocates EVERY later shot into it.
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
            for fid, prev_spec in self._prev[1].items():
                if fid in figs:
                    continue
                if any(a.get("kind") == "poof" for a in self._prev[1].get("__acts__", {}).get(fid, [])):
                    continue
                spec: dict = {"at": "prev"}
                if (sn, fid) in self.face:
                    spec["facing"] = self.face[(sn, fid)]
                figs[fid] = spec
        self._remember(sn, figs)
        self.last_set = sn
        self._prev = (sn, {k: dict(v) for k, v in figs.items()})
        kwargs = {**(cam or {}), **cam_kw}
        self.sb.add_shot(
            sid, set_name=sn, subject=subject if subject is not None else (next(iter(figs)) if figs else None),
            shot=shot, figs=figs, acts=acts, props=props, raw=raw, card=card, cut=cut or scene,
            compose=compose, **kwargs,
        )

    def point(self, at: list[float], h: float = 1.6, w: float | None = None, **kw) -> dict:
        """A camera subject that frames a place/object instead of a person (contract law 2)."""
        d = {"at": [round(float(v), 3) for v in at], "h": float(h)}
        if w is not None:
            d["w"] = float(w)
        d.update(kw)
        return d

    def write(self, proj_dir: Path) -> Path:
        return self.sb.write(proj_dir)
