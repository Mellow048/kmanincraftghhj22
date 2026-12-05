#!/usr/bin/env python3
"""
build_shots.py — writes anim/shots.json (TIMELINE ONLY, ids match narration.md clip order)
for `in-this-town-nobody-ever-sees-me-leave`.

The timeline gets its real frame numbers from `npm run narration -- build <slug>` (word-aligned).
Until that runs, each shot carries a `trans` + a nominal `dur` (seconds) so the plan is reviewable and
`check_shotlist.py` can run: `[{"id":"01","a":0,"b":0,...}]` would break the tools, so we emit the
scaffold shape the existing projects use (a/b from the nominal WPM estimate) and let narration.py
overwrite a/b at build time.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

# (id, clip/section, set, camera preset, trans, nominal seconds, what the frame must show)
SHOTS = [
    ("01", "01-hook",        "town-gate",  "gate-wide",     "cut",   7.0, "kid walking out through the gate at sunset, torches on the wall"),
    ("02", "01-hook",        "town-gate",  "gate-road",     "cut",   6.0, "kid on the road holding a torch, gate behind"),
    ("03", "02-setup",       "town-gate",  "gate-mayor",    "cut",   7.5, "mayor standing between kid and gate, lantern lit"),
    ("04", "02-setup",       "town-gate",  "gate-close",    "cut",   7.0, "mayor's face, lantern blown out"),
    ("05", "03-complication","night-road", "road-walk",     "cut",   8.0, "kid walking the dusk road, forest on both sides"),
    ("06", "03-complication","night-road", "road-back",     "cut",   7.5, "kid looking back, torch left on the road"),
    ("07", "03-complication","night-road", "road-far",      "cut",   7.0, "the road folding away, torch far off"),
    ("08", "04-escalation",  "night-road", "road-walk",     "cut",   8.0, "kid hurrying, something tracking behind"),
    ("09", "04-escalation",  "night-road", "road-pool",     "cut",   8.5, "the water, a shape walking when he stops"),
    ("10", "05-twist",       "night-road", "road-pool",     "cut",   7.5, "villager by the water, finger to lips"),
    ("11", "05-twist",       "night-road", "road-shelter",  "cut",   7.0, "villager turning back toward the gate, lantern"),
    ("12", "06-choice",      "night-road", "road-far",      "cut",   8.0, "footprints side by side, kid deciding"),
    ("13", "07-payoff",      "town-dawn",  "dawn-wide",     "cut",   8.0, "sunrise gate, town awake, crowd waiting"),
    ("14", "07-payoff",      "town-dawn",  "dawn-mayor",    "cut",   7.5, "mayor holding a new torch"),
    ("15", "07-payoff",      "town-dawn",  "dawn-gate",     "cut",   7.5, "mayor's face, the handover"),
    ("16", "08-end",         "town-dawn",  "dawn-crowd",    "cut",   8.0, "kid and the crowd at the open gate"),
]


def wrap(text: str, n: int) -> str:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return "\n".join("    " + l for l in lines)


def main() -> None:
    out = []
    for sid, clip, set_id, preset, trans, secs, shows in SHOTS:
        out.append({
            "id": sid,
            "clip": clip,
            "set": set_id,
            "cam": preset,
            "trans": trans,
            "dur": secs,
            "shows": shows,
        })
    doc = {
        "fps": 30,
        "note": "a/b frames + cues are written by `npm run narration -- build <slug>`; keep ids 1:1 with narration.md",
        "shots": out,
        "cuts": {"max": 1, "budget": "1 hard cut in the whole short (0-1 max); everything else chains with cam blend"},
    }
    (HERE / "shots.json").write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    print(f"wrote anim/shots.json ({len(out)} shots, {sum(s[5] for s in SHOTS):.1f}s nominal)")


if __name__ == "__main__":
    main()
