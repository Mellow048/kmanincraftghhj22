#!/usr/bin/env python3
"""
BeatKit Starter (`templates/beat_film_template.py`) — ONE file instead of 1,500 lines!

Edit ONLY this file (`story.py`), then compile:
  python3 scripts/beatkit.py build projects/<slug>/story.py
  python3 scripts/preflight.py <slug> --strict

Hit-formula reminder (from 75k competitor + Monster Village P1 + Creeper/Enderman Parents):
  1. Line 1 = concrete Minecraft rule/paradox readable on mute (NO abstract "expected/truth/promise" filler!).
  2. Use the 7-BEAT VIRAL SCRIPT CHAIN (never flat "and then" lists!):
       [1] CONCRETE RULE HOOK + NAME   ("claimed all 100 blocks around spawn")
       [2] SPECIFIC NUMBERS / STAKES   ("half of every harvest", "3 days a week", "day one")
       [3] SO -> BUT -> THEN PIVOTS    (every sentence flips the situation!)
       [4] 2-3 TINY QUOTED INTERRUPTS  ("Three days? For free?" / "Pay me or I'm leaving.")
       [5] ESCALATION + SKY/LIGHT SHIFT (bright day -> deep night / sepia flashback -> snap to bright day!)
       [6] EXACT PHRASE POWER REVERSAL ("he made me an offer" -> "now I made him the offer")
       [7] VISUAL CALLBACK / LOOP      (return to Beat 1's exact location, framing & prop!)
  3. Vanilla Minecraft mechanics ARE the jokes, obstacle, and climax (cats scare creepers, water stops booms, golems ignore creepers, pumpkins block endermen).
  4. Mix punchy 3-6 word beats with 7-12 word lines (median cut <= 2.0s; NEVER uniform metronome lengths!).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from beatkit import (  # noqa: E402
    Beat,
    BeatFilm,
    SceneSpec,
    cheer,
    crowd_flee,
    defend,
    drop,
    flashback_kid,
    handoff,
    open_chest,
    open_door,
    pickup,
    react,
    reveal_up,
    ring_bell,
    run,
    stare,
    talk,
    walk,
)

FILM = BeatFilm(
    title="{{TITLE}}",
    topic="{{TOPIC}}",
    premise="A kid whose town hides from iron golems raises a tiny cracked golem and guards the lane together when night comes.",
    hook_rule="In this town, our iron golem only guards one crooked house.",
    cost_act="When the village doors swing shut at night, the kid runs back out with his only lantern to stand beside the golem.",
    witness="The baker's kid and neighbor watch from the lit porch as the kid shields the cracked golem.",
    payoff="At dawn, the town finally walks up beside them and hands him warm bread.",
    setup_payoff=[
        ("The kid shares his bread with the lonely villager", "The town shares bread back at sunrise"),
        ("The iron golem watches the crooked door alone", "The kid returns to stand guard with him"),
    ],
    cast={
        "hero": "itt_hero",
        "friend": "itt_girl",
        "kid": "villager_kid",
        "golem": "iron_golem",
    },
    scenes={
        "town": SceneSpec("organic_village", sky="day", backdrop_seed=19),
        "porch": SceneSpec("town_porch", sky="night", backdrop_seed=41),
        "dawn": SceneSpec("organic_village", sky="sunset", backdrop_seed=19),
    },
    beats=[
        # [1] CONCRETE RULE HOOK + BRIGHT DAYLIGHT FRAME 0 (no abstract lore!)
        Beat(
            say="In this town, our iron golem only guards one house.",
            scene="town",
            shot="crane_dive",
            action=talk("hero", to="golem"),
            mood="town",
        ),
        # [2] SPECIFIC NUMBERS / STAKES
        Beat(
            say="Every morning, we paid him three loaves just to watch.",
            scene="town",
            shot="birds_eye",
            action=stare("kid", "golem", expr="worried"),
            props=["bread"],
            mood="town",
        ),
        # [3] SO -> BUT PIVOT + LITERAL ACTION
        Beat(
            say="So I grabbed one warm loaf and walked over.",
            scene="town",
            action=pickup("hero", "bread", at="loaf"),
            props=["bread"],
            mood="town",
        ),
        # [4] QUOTED POWER-FLIP INTERRUPT #1 (2-5 words — pair with two_shot on 2-actor handoff so sightline stays clear)
        Beat(
            say='"Three loaves? For one brick?"',
            scene="town",
            shot="two_shot",
            action=handoff("hero", "friend", "bread", at="loaves"),
            props=["bread"],
            mood="town",
        ),
        # [5] ESCALATION + ACT LIGHT SHIFT (bright day -> deep night!)
        Beat(
            say="Then midnight hit, and the porch door slammed open.",
            scene="porch",
            shot="whip_pan",
            action=open_door("hero", kick=False),
            mood="sad",
            pause=0.25,
        ),
        Beat(
            say="Our cracked golem stepped right out onto the dark lane.",
            scene="porch",
            shot="low_angle",
            action=walk("golem", dst="center", src="left", to="hero"),
            actors=["hero", "golem", "kid"],
            mood="tense",
        ),
        Beat(
            say="I sprinted out with my last lantern beside him.",
            scene="porch",
            action=run("hero", dst="right", src="prev", to="golem"),
            props=["lantern"],
            mood="reveal",
            pause=1.20,
            silence=True,
        ),
        # [6] QUOTED INTERRUPT #2 + EXACT PHRASE POWER REVERSAL
        Beat(
            say='"Now you owe me three."',
            scene="dawn",
            shot="quote_punch",
            action=reveal_up("hero", "golem"),
            mood="mercy",
            pause=0.25,
        ),
        Beat(
            say="At sunrise, my friend handed me warm bread back.",
            scene="dawn",
            action=handoff("friend", "hero", "bread", at="bread"),
            props=["bread"],
            mood="hope",
        ),
        # [7] VISUAL CALLBACK TO BEAT 1 ZONE + BRIGHT DAY
        Beat(
            say="Now our iron golem guards the whole town.",
            scene="dawn",
            shot="pull_back",
            action=cheer(["hero", "friend", "kid", "golem"]),
            mood="hope",
        ),
    ],
)
