#!/usr/bin/env python3
"""
BeatKit Starter (`templates/beat_film_template.py`) — ONE file instead of 1,500 lines!

Edit ONLY this file (`story.py`), then compile:
  python3 scripts/beatkit.py build projects/<slug>/story.py
  python3 scripts/preflight.py <slug> --strict

Hit-formula reminder (from Monster Village P1, Creeper Parents, Enderman Parents):
  1. Line 1 = concrete Minecraft mob/body paradox readable on mute (NO abstract "expected/truth/promise" rules!).
  2. Vanilla Minecraft mechanics ARE the jokes, obstacle, and climax (fleeing cats, eye contact, sun burn, pumpkins, rain).
  3. Keep lines short (4-12 words), natural, first-person.
  4. Show 3 funny/physical tries -> threat -> costly causal act -> witness -> silent reveal -> earned payoff.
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
        Beat(
            say="In this town, our iron golem only guards one house.",
            scene="town",
            action=talk("hero", to="golem"),
            mood="town",
        ),
        Beat(
            say="Every kid stared at him from across the lane.",
            scene="town",
            action=stare("kid", "golem", expr="worried"),
            mood="town",
        ),
        Beat(
            say="I picked up a warm loaf of bread to share.",
            scene="town",
            action=pickup("hero", "bread", at="bread"),
            props=["bread"],
            mood="town",
        ),
        Beat(
            say="I handed the bread straight to my friend.",
            scene="town",
            action=handoff("hero", "friend", "bread", at="bread"),
            props=["bread"],
            mood="town",
        ),
        Beat(
            say="Until one night, the door swung open and I froze.",
            scene="porch",
            action=open_door("hero", kick=False),
            mood="sad",
            pause=0.25,
        ),
        Beat(
            say="Our golem stepped beside the dark porch to guard us.",
            scene="porch",
            action=walk("golem", dst="center", src="left", to="hero"),
            actors=["hero", "golem", "kid"],
            mood="tense",
        ),
        Beat(
            say="I ran right back out with a lantern beside him.",
            scene="porch",
            action=run("hero", dst="right", src="prev", to="golem"),
            props=["lantern"],
            mood="reveal",
            pause=1.20,
            silence=True,
        ),
        Beat(
            say="Then I realized why he watched that door all along.",
            scene="dawn",
            action=reveal_up("hero", "golem"),
            mood="mercy",
            pause=0.25,
        ),
        Beat(
            say="At sunrise, my friend handed me warm bread.",
            scene="dawn",
            action=handoff("friend", "hero", "bread", at="bread"),
            props=["bread"],
            mood="hope",
        ),
        Beat(
            say="Now our iron golem guards the whole town.",
            scene="dawn",
            action=cheer(["hero", "friend", "kid", "golem"]),
            mood="hope",
        ),
    ],
)
