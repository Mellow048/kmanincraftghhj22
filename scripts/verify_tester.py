#!/usr/bin/env python3
"""verify_tester.py — Compile-time contract validator for exported `tools/tester/tester-*.html`.

Prevents silent "default demo" fallbacks by asserting the exact invariants Tester's
`commit()` expects:
  - `window.__PRELOADED_PROJECT__` exists, parses as JSON, matches expected slug, has shots > 0
  - Pair channels (`fadeBlack`, `eyelids`, `shake`, `flashback`) are lists of `[frame, number]` pairs
  - `glints` entries are objects with `actor` and `f`
  - `raw.held[actor][].item` is a real item name (never a `prop-NN-...` prop ID!)
  - `acts[actor][].kind` uses Tester-supported act names (flags `punch`, `hipsHands`, etc.)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TESTER_SUPPORTED_ACTS = set(
    "idle walk run duck crouch crouchRun throw fallBack sit kneel lift carry stomp golemSmash "
    "armsCrossed armsUp bed bounce doubleTake expr headDrop headGrab headShake hipsHands hold idea "
    "lean lookAround lookCam lookHands lookUp lying nod palms panicJump patChest point pose pump reach "
    "shrug shuffle sigh sniff swing talk thumbsUp trip tripped twitch wave wipeBrow jump tag".split()
)

_PRELOAD_RE = re.compile(r"window\.__PRELOADED_PROJECT__\s*=\s*(\{.*?\});\s*</script>", re.S)
_PROP_ID_RE = re.compile(r"^prop-\d+[a-z]?-[a-z0-9_-]+$", re.I)


def verify_html(html_path: Path, expected_slug: str | None = None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warns: list[str] = []
    if not html_path.exists():
        return [f"MISSING_FILE: {html_path}"], warns
    text = html_path.read_text(encoding="utf-8")
    m = _PRELOAD_RE.search(text)
    if not m:
        return [f"NO_PRELOAD: {html_path.name} has no window.__PRELOADED_PROJECT__ JSON payload (will show default demo!)"], warns
    try:
        payload = json.loads(m.group(1))
    except json.JSONDecodeError as exc:
        return [f"INVALID_JSON: {html_path.name}: {exc}"], warns

    slug = payload.get("slug") or (payload.get("project") or {}).get("slug")
    if expected_slug and slug != expected_slug:
        errors.append(f"SLUG_MISMATCH: expected '{expected_slug}', found '{slug}'")

    # Locate autokey/direction shots dict or list (supports dict, list of {path,content}, or [path,text] pairs)
    files_raw = payload.get("files") or {}
    files: dict[str, object] = {}
    if isinstance(files_raw, dict):
        files = files_raw
    elif isinstance(files_raw, list):
        for entry in files_raw:
            if isinstance(entry, (list, tuple)) and len(entry) >= 2:
                files[str(entry[0])] = entry[1]
            elif isinstance(entry, dict):
                k = entry.get("path") or entry.get("name") or entry.get("key")
                v = entry.get("content") if "content" in entry else entry.get("text")
                if k:
                    files[str(k)] = v
    autokey = files.get("anim/autokey.json") or files.get("autokey.json")
    if isinstance(autokey, str):
        try:
            autokey = json.loads(autokey)
        except json.JSONDecodeError as exc:
            errors.append(f"BAD_AUTOKEY_JSON: {exc}")
            autokey = None

    raw_shots = None
    if isinstance(autokey, dict) and autokey.get("shots"):
        raw_shots = autokey["shots"]
    elif isinstance(payload.get("shots"), (dict, list)) and payload.get("shots"):
        raw_shots = payload["shots"]
    elif isinstance(files.get("direction.json"), (dict, str)):
        dj = files["direction.json"]
        if isinstance(dj, str):
            dj = json.loads(dj)
        if isinstance(dj, dict) and dj.get("shots"):
            raw_shots = dj["shots"]

    if not raw_shots:
        errors.append(f"EMPTY_SHOTS: {html_path.name} embeds 0 shots (Tester will show default demo!)")
        return errors, warns

    items = raw_shots.items() if isinstance(raw_shots, dict) else [(str(s.get("id", i)), s) for i, s in enumerate(raw_shots)]
    for sid, shot in items:
        if not isinstance(shot, dict):
            errors.append(f"BAD_SHOT [{sid}]: expected object")
            continue
        raw = shot.get("raw") if isinstance(shot.get("raw"), dict) else {}
        for ch in ("fadeBlack", "eyelids", "flashback"):
            val = raw.get(ch) if ch in raw else shot.get(ch)
            if val is None:
                continue
            if not isinstance(val, list):
                errors.append(f"BAD_{ch.upper()} [{sid}]: expected [[frame, value], ...], got {type(val).__name__}")
                continue
            for idx, entry in enumerate(val):
                if not (isinstance(entry, list) and len(entry) >= 2 and isinstance(entry[1], (int, float))):
                    errors.append(f"BAD_{ch.upper()} [{sid}][{idx}]: expected [frame, number], got {entry!r}")

        shake = raw.get("shake") if "shake" in raw else shot.get("shake")
        if shake is not None:
            if not isinstance(shake, list):
                errors.append(f"BAD_SHAKE [{sid}]: expected list of {{f, amp, len}} objects, got {type(shake).__name__}")
            else:
                for idx, sh in enumerate(shake):
                    if not (isinstance(sh, dict) and "f" in sh):
                        errors.append(f"BAD_SHAKE [{sid}][{idx}]: expected {{f, amp, len}} object, got {sh!r}")

        glints = raw.get("glints") if "glints" in raw else shot.get("glints")
        if glints is not None:
            if not isinstance(glints, list):
                errors.append(f"BAD_GLINTS [{sid}]: expected list of {{actor, f}} objects")
            else:
                for idx, g in enumerate(glints):
                    if not (isinstance(g, dict) and "actor" in g and "f" in g):
                        errors.append(f"BAD_GLINTS [{sid}][{idx}]: expected {{actor, f}} object, got {g!r}")

        held = raw.get("held") if "held" in raw else shot.get("held")
        if isinstance(held, dict):
            for actor, hlist in held.items():
                if not isinstance(hlist, list):
                    continue
                for idx, h in enumerate(hlist):
                    if isinstance(h, dict) and isinstance(h.get("item"), str) and _PROP_ID_RE.match(h["item"]):
                        errors.append(
                            f"HELD_USES_PROP_ID [{sid}]: raw.held.{actor}[{idx}].item='{h['item']}' "
                            f"(must be item name like 'bone', not prop ID!)"
                        )

        acts = shot.get("acts")
        if isinstance(acts, dict):
            for actor, alist in acts.items():
                if not isinstance(alist, list):
                    continue
                for a in alist:
                    if isinstance(a, dict) and isinstance(a.get("kind"), str) and a["kind"] not in TESTER_SUPPORTED_ACTS:
                        warns.append(f"UNSUPPORTED_TESTER_ACT [{sid}]: {actor} uses '{a['kind']}'")

        meme_faces = raw.get("memeFaces")
        if meme_faces is not None:
            if not isinstance(meme_faces, list):
                errors.append(f"BAD_MEME_FACES [{sid}]: expected list of {{who, face, f}} objects")
            else:
                for idx, mf in enumerate(meme_faces):
                    if not (isinstance(mf, dict) and mf.get("who") and mf.get("face")):
                        errors.append(f"BAD_MEME_FACES [{sid}][{idx}]: expected {{who, face, f}}, got {mf!r}")

        sim_toasts = raw.get("simToasts")
        if sim_toasts is not None and not isinstance(sim_toasts, list):
            errors.append(f"BAD_SIM_TOASTS [{sid}]: expected list of toast dicts")

        sim_sidebar = raw.get("simSidebar")
        if sim_sidebar is not None and not isinstance(sim_sidebar, dict):
            errors.append(f"BAD_SIM_SIDEBAR [{sid}]: expected dict with title & rows")

    return errors, warns


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print("usage: python3 scripts/verify_tester.py <slug-or-html-path> [...]")
        return 2
    rc = 0
    for arg in args:
        p = Path(arg)
        expected_slug = None
        if not p.exists() and not p.suffix:
            expected_slug = arg
            p = ROOT / "tools" / "tester" / f"tester-{arg}.html"
        errs, warns = verify_html(p, expected_slug=expected_slug)
        for w in warns:
            print(f"WARN: {w}")
        for e in errs:
            print(f"FAIL: {e}")
        print(f"verify_tester: {p.name}: {len(errs)} FAIL, {len(warns)} WARN")
        if errs:
            rc = 1
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
