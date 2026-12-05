#!/usr/bin/env python3
"""
build_sound.py — writes sound.json for `in-this-town-nobody-ever-sees-me-leave` from narration.md.

Why generated: the rejected film's mix was 7 effects, zero word-synced, and never built at all (no mix.mp3), so
the render played the bare voice. Worse, the first hand-written pass of this sheet drifted one cue out and
`scripts/sound.py build` refused all 30 of those effects — the sheet says "on the word 'lantern' of shot 49" and
shot 49 says something else. Every entry here names its cue AND its word, and the generator asserts the word is
really in that line, so a drift is a crash here instead of a silent effect at a cut.

Run: python3 projects/<slug>/anim/build_sound.py && python3 scripts/sound.py build <slug>
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = HERE.parent.name
NARRATION = HERE.parent / "narration.md"
OUT = HERE.parent / "sound.json"

md = NARRATION.read_text(encoding="utf-8").split("```narration")[1].split("```")[0]
LINES = {}
for line in md.splitlines():
    m = re.match(r"\s*\[(\d\d)\]\s*(.+)", line)
    if m:
        LINES[m.group(1)] = m.group(2).strip()
assert len(LINES) >= 40, f"only {len(LINES)} lines parsed from narration.md"


def C(cue: str, sfx: str, **kw) -> dict:
    """an effect on the cut into `cue`"""
    assert cue in LINES, cue
    return {"cue": cue, "sfx": sfx, **kw}


def W(cue: str, word: str, sfx: str, **kw) -> dict:
    """an effect on `word` inside `cue` — the word must be spoken there"""
    assert cue in LINES, f"cue {cue} does not exist"
    spoken = [w.lower() for w in re.findall(r"[A-Za-z']+", LINES[cue])]
    assert word.lower() in spoken, f"cue {cue} has no word {word!r}: {LINES[cue]!r}"
    return {"cue": cue, "word": word, "sfx": sfx, **kw}


# ---------------------------------------------------------------- land, ask, plant (beats 1-2)
SFX = [
    C("01", "whoosh", why="cut in on the gate queue"),
    W("01", "sunset", "gust", dur=1.8, trim=-2, why="open ground past the gate"),
    C("02", "swish", why="cut to the hands: the lantern doesn't need a sound, the cut does"),
    W("02", "ever", "sting", trim=-3, why="'not ever': the fact lands"),
    W("03", "why", "tick", trim=-5, why="nobody will say why"),
    C("04", "swish", why="cut to the two-shot"),
    W("04", "go", "blip", trim=-4, why="the mayor's non-answer"),
    W("05", "going", "bell", f=392, ring=1.4, trim=-4, why="the gate bell answers for him (returns at 11 and 45)"),
    W("06", "watched", "tick", why="he turns to watch the gate"),
    C("07", "whoosh_low", trim=-2, why="cut to the leaver from behind"),
    W("07", "lantern", "sparkle", trim=-2, why="THE PLANT: a lantern in every hand (returns at 20, 40, 49, 54)"),
    W("08", "single", "plink", trim=-3, why="'every single one'"),
    W("08", "one", "plink", trim=-4, pitch=1.08, why="the same note again"),
    # ---------------------------------------------------------------- the tour (beat 3)
    C("09", "whoosh", why="cut to the town wide"),
    W("09", "small", "step_grass", trim=-3, why="feet on the road"),
    C("10", "swish", why="cut to the smith"),
    W("10", "midnight", "clank", trim=-2, why="the hammer on the anvil"),
    W("10", "baker", "rustle", trim=-3, why="sleeves"),
    C("11", "swish", why="cut to the baker"),
    W("11", "well", "plink", trim=-2, pitch=0.9, why="a drop into the well"),
    W("11", "bell", "bell", f=523, ring=1.2, trim=-5, why="the bell is named and rings"),
    W("12", "bench", "creak", trim=-3, why="the bench nobody sits on"),
    W("12", "road", "gust", dur=1.2, trim=-2, why="the bench faces the open road"),
    # ---------------------------------------------------------------- the itch, the adults (beats 4-5)
    C("13", "whoosh", trim=-3, why="pull back from the bench"),
    W("13", "life", "chime", trim=-4, why="it was a good life"),
    W("14", "leave", "drop", trim=-3, why="the question that turns the film"),
    C("15", "swish", why="cut to the baker"),
    W("15", "long", "gust", dur=1.4, trim=-5, why="'the road is long'"),
    C("16", "swish", why="cut to the smith"),
    W("16", "dark", "whoosh_low", trim=-1, why="'the road is dark'"),
    C("17", "whoosh", trim=-2, why="whip to the farmer"),
    W("17", "walked", "step_grass", repeat=4, every=0.22, trim=1, why="he walks off"),
    # ---------------------------------------------------------------- the tease (beat 6)
    C("18", "whoosh", why="cut to the bedroom window at night"),
    W("18", "boots", "step_stone", repeat=4, every=0.34, trim=-1, why="boots on the road outside"),
    W("19", "empty", "gust", dur=1.6, trim=-3, why="the empty road"),
    W("20", "lantern", "pop", trim=-2, why="THE PLANT RETURNS: the lantern left in the dirt"),
    W("20", "dirt", "plink", trim=-5, why="it settles in the dust"),
    # ---------------------------------------------------------------- the refusal (beat 7)
    C("21", "swish", why="cut to the mayor"),
    W("21", "awake", "tick", trim=-4, why="already awake"),
    W("22", "long", "heartbeat", trim=-4, why="he stares at the lantern"),
    W("23", "alone", "sting", trim=-4, why="the rule, with no reason"),
    W("24", "away", "step_grass", repeat=4, every=0.26, trim=-2, why="he walks away"),
    # ---------------------------------------------------------------- the decision (beat 8)
    C("25", "whoosh", trim=-3, why="cut up to his face"),
    W("25", "silence", "tick", trim=-3, why="the silence he names"),
    W("26", "lamp", "rustle", trim=-2, why="packing the bag"),
    W("26", "plan", "blip", trim=-3, why="the plan"),
    W("27", "decided", "step_grass", repeat=6, every=0.3, trim=-2, why="he sets off"),
    # ---------------------------------------------------------------- the road folds (beats 9-10)
    C("28", "whoosh", why="cut to the road at night"),
    W("28", "easy", "step_grass", repeat=6, every=0.3, trim=-2, why="the easy walk"),
    W("29", "smaller", "whoosh_low", trim=-3, why="the pull back: the town shrinks"),
    C("30", "swish", why="cut to the low angle"),
    W("30", "folding", "creak", trim=-1, why="the road gives under him"),
    C("31", "whoosh", trim=-2, why="over the shoulder to the gate"),
    W("31", "behind", "thud", trim=-3, why="a step he did not take"),
    W("32", "lantern", "place", trim=-2, why="he sets the lantern down"),
    W("33", "town", "sting", trim=-6, why="the lantern is on the other side of town"),
    # ---------------------------------------------------------------- the follower (beats 11-12)
    C("34", "whoosh_low", why="cut to the walk"),
    W("34", "behind", "step_grass", repeat=5, every=0.3, trim=-1, why="the follower's feet, out of sync"),
    W("35", "pace", "step_stone", repeat=5, every=0.3, trim=-2, why="exactly his pace"),
    W("36", "kept", "sting", trim=-6, why="it keeps walking"),
    C("37", "whoosh", why="the run"),
    W("37", "ran", "step_grass", repeat=8, every=0.2, trim=-1, why="full stride"),
    W("38", "lungs", "heartbeat", repeat=2, every=0.42, trim=-3, why="out of breath"),
    W("39", "left", "riser", dur=1.4, trim=-3, why="rises into the turn"),
    # ---------------------------------------------------------------- the turn (beat 13)
    W("40", "lantern", "boom", trim=-3, why="THE REVEAL: he turns and holds the lantern up"),
    W("41", "too", "chime", trim=-3, why="it has a lantern too"),
    C("42", "swish", why="cut to the two-shot"),
    W("42", "player", "blip", trim=-3, why="a player, not a monster"),
    W("42", "green", "rustle", trim=-4, why="the green shirt"),
    W("43", "two", "ding", note="E6", trim=-2, why="it is carrying two"),
    # ---------------------------------------------------------------- the reason (beat 14)
    C("44", "whoosh", trim=-3, why="orbit to the other side"),
    W("44", "alone", "sting", trim=-7, why="nobody comes back alone"),
    W("45", "lantern", "bell", f=330, ring=1.6, trim=-6, why="the mayor is the one giving them"),
    W("46", "mayor", "boom", trim=-4, why="he understands: the reveal's boom comes back smaller"),
    # ---------------------------------------------------------------- sunrise (beats 15-16)
    C("47", "whoosh", why="cut to sunrise over the gate"),
    W("47", "sunrise", "chime", trim=-2, why="the town awake"),
    W("47", "lantern", "sparkle", trim=-3, why="a new lantern"),
    W("48", "want", "blip", trim=-3, why="'whenever you want'"),
    C("49", "swish", why="cut to the hands"),
    W("49", "alone", "chime", trim=-2, why="the handover lands on 'alone'"),
    W("50", "walked", "step_grass", repeat=6, every=0.3, trim=-2, why="walking together to the gate"),
    W("51", "alone", "ding", note="E6", trim=-3, why="the line repeats, so does the note"),
    # ---------------------------------------------------------------- the reason, the button (beats 17-18)
    C("52", "whoosh_low", trim=-3, why="low hero on the mayor"),
    W("52", "light", "sparkle", trim=-2, why="the light"),
    W("53", "why", "drop", trim=-3, why="the reason rewrites the first line"),
    C("54", "whoosh", trim=-3, why="cut back into the town"),
    W("54", "lantern", "sparkle", trim=-3, why="keep your lantern lit"),
    W("54", "lit", "chime", trim=-2, why="the last note"),
]

DOC = {
    "film": SLUG,
    "music": {
        "track": "assets/music/InThisTownMusic.aac",
        "gain": -16,
        "sections": [
            {"from": "01", "mood": "town", "why": "The town as he knew it."},
            {"from": "04", "mood": "curious", "why": "A question nobody answers."},
            {"from": "18", "mood": "sneak", "gain": -4, "why": "Night: the boots, the lantern, the mayor awake."},
            {"from": "34", "mood": "tense", "gain": -2, "why": "Something is walking behind him."},
            {"from": "39", "mood": "none", "why": "The held breath before the turn."},
            {"from": "40", "mood": "dark", "gain": -3, "why": "The reveal comes back lower."},
            {"from": "47", "mood": "hope", "why": "Sunrise: the town was never the danger."},
            {"from": "52", "mood": "sad", "gain": -2, "why": "The reason, then the button. Never cheerful."},
        ],
    },
    "beds": [
        {"from": "01", "to": "08", "bed": "village"},
        {"from": "18", "to": "27", "bed": "night"},
        {"from": "28", "to": "46", "bed": "wind", "trim": -4},
        {"from": "47", "to": "54", "bed": "crowd", "trim": -6},
    ],
    "sfx": SFX,
}


def main() -> None:
    OUT.write_text(json.dumps(DOC, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(HERE.parents[2])} ({len(SFX)} effects, {len(DOC['music']['sections'])} music sections, "
          f"{len(DOC['beds'])} beds)")


if __name__ == "__main__":
    main()
