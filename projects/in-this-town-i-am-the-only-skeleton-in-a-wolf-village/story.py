#!/usr/bin/env python3
"""
In This Town, I Am The Only Skeleton In A Wolf Village
Built cleanly with BeatKit v4 (`story.py` — 6/6 on 4-Reference Baseline).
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
    defend,
    drop,
    open_door,
    pickup,
    react,
    reveal_up,
    run,
    stare,
    talk,
    walk,
)

FILM = BeatFilm(
    title="In This Town, I Am The Only Skeleton In A Wolf Village",
    topic="in-this-town",
    premise="A lone skeleton living in a wolf village gets chased every day for his bones, until he steps in front of a pillager to save a trapped wolf pup and earns the pack's trust.",
    hook_rule="In this town, I am the only skeleton in a wolf village.",
    cost_act="When a pillager corners the tiny wolf pup in the dark square, the skeleton leaves safety behind the door and steps directly between them, risking himself.",
    witness="The wolf dad watches from the porch lane as the skeleton shields his pup and drives the pillager back.",
    payoff="The wolves stop chasing his bones to bite him — at sunrise they stand beside him as his pack.",
    setup_payoff=[
        ("Every wolf chases the skeleton for his bones", "He drops a bone for the tiny pup and wins its trust"),
        ("He hides behind the porch door every time they bark", "He opens the door and runs out to save the pup"),
        ("The whole pack only stands behind him to chase", "At dawn the pack cheers right beside him"),
    ],
    cast={
        "hero": "skeleton",
        "wolf-dad": "wolf",
        "wolf-pup": "stray_dog",
        "raider": "pillager",
        "kid": "villager_kid",
    },
    scenes={
        "village_day": SceneSpec("organic_village", sky="day", backdrop_seed=23),
        "porch_night": SceneSpec("town_porch", sky="night", backdrop_seed=47),
        "square_night": SceneSpec("smp_spawn", sky="night", backdrop_seed=61),
        "house_in": SceneSpec("house_interior", sky="day", backdrop_seed=19),
        "dawn_square": SceneSpec("organic_village", sky="sunset", backdrop_seed=23),
    },
    beats=[
        # 01 — HOOK (bright daylight, concrete MC mob paradox!)
        Beat(
            say="In this town, I am the only skeleton.",
            scene="village_day",
            action=talk("hero", to="wolf-dad"),
            actors=["hero", "wolf-dad", "wolf-pup"],
            bubble="BONES!",
            mood="town",
        ),
        # 02 — Establish wolves
        Beat(
            say="Everyone else here is a wolf.",
            scene="village_day",
            action=stare("wolf-dad", "hero", expr="worried"),
            actors=["wolf-dad", "wolf-pup", "hero"],
            mood="town",
        ),
        # 03 — Core Minecraft rule
        Beat(
            say="And wolves always chase skeletons for bones.",
            scene="village_day",
            action=run("hero", dst="right", src="left"),
            actors=["hero", "wolf-dad", "wolf-pup"],
            props=["bone"],
            mood="town",
        ),
        # 04 — Try 1: drop a bone to distract them
        Beat(
            say="So I dropped a bone to distract them.",
            scene="village_day",
            action=drop("hero", "bone", at="bone"),
            actors=["hero", "wolf-pup"],
            props=["bone"],
            mood="town",
        ),
        # 05 — Physical reaction
        Beat(
            say="The little pup stared right back at me.",
            scene="village_day",
            action=stare("wolf-pup", "hero", expr="happy"),
            actors=["wolf-pup", "hero"],
            mood="town",
        ),
        # 06 — Try 2: duck away toward the porch to hide
        Beat(
            say="I sprinted across the lane to hide inside.",
            scene="village_day",
            action=run("hero", dst="far_left", src="prev"),
            actors=["hero"],
            mood="town",
        ),
        # 07 — Lonely beat inside house
        Beat(
            say="Alone in my room, I sat and shivered.",
            scene="house_in",
            action=react("hero", "sit"),
            actors=["hero"],
            mood="sad",
            pause=0.22,
        ),
        # 08 — Try 3: pick up bread to be a good neighbor
        Beat(
            say="Maybe warm bread would make them stop chasing.",
            scene="house_in",
            action=pickup("hero", "bread", at="bread"),
            actors=["hero"],
            props=["bread"],
            mood="town",
        ),
        # 09 — Walk back out to the porch at night
        Beat(
            say="That night, the door creaked open outside.",
            scene="porch_night",
            action=open_door("hero", kick=False),
            actors=["hero"],
            mood="tense",
            pause=0.22,
        ),
        # 10 — Threat arrives (pillager!)
        Beat(
            say="A pillager walked into our dark lane.",
            scene="porch_night",
            action=walk("raider", dst="center", src="right"),
            actors=["raider", "wolf-pup"],
            mood="tense",
        ),
        # 11 — Pup scared and cornered
        Beat(
            say="The little wolf pup froze in pure fear.",
            scene="porch_night",
            action=stare("wolf-pup", "raider", expr="worried"),
            actors=["wolf-pup", "raider"],
            mood="tense",
        ),
        # 12 — Witness watching
        Beat(
            say="Wolf dad stared from across the square.",
            scene="porch_night",
            action=stare("wolf-dad", "raider", expr="worried"),
            actors=["wolf-dad", "raider", "wolf-pup"],
            mood="tense",
        ),
        # 13 — Costly Causal Act part 1: skeleton runs out instead of hiding!
        Beat(
            say="I ran straight out toward the pillager.",
            scene="square_night",
            action=run("hero", dst="center", src="left"),
            actors=["hero", "raider", "wolf-pup"],
            mood="tense",
        ),
        # 14 — Costly Causal Act part 2: defends the pup!
        Beat(
            say="I stood right over the pup and fought back.",
            scene="square_night",
            action=defend("hero", ["raider"]),
            actors=["hero", "raider", "wolf-pup"],
            mood="tense",
        ),
        # 15 — Raider flees / drops threat
        Beat(
            say="The pillager turned and bolted out of town.",
            scene="square_night",
            action=run("raider", dst="far_right", src="center"),
            actors=["raider", "hero", "wolf-pup"],
            mood="reveal",
            pause=0.28,
        ),
        # 16 — Vulnerability climax (silent hold!)
        Beat(
            say="I closed my eyes waiting to be bitten.",
            scene="square_night",
            action=react("hero", "sad"),
            actors=["hero", "wolf-dad", "wolf-pup"],
            mood="mercy",
            pause=0.45,
            silence=True,
        ),
        # 17 — Turn / Reveal!
        Beat(
            say="Nothing happened. Wolf dad slowly looked up.",
            scene="square_night",
            action=reveal_up("wolf-dad", "hero"),
            actors=["wolf-dad", "hero", "wolf-pup"],
            mood="mercy",
            pause=0.30,
        ),
        # 18 — Earned payoff: sunrise acceptance
        Beat(
            say="At sunrise, nobody chased me for my bones.",
            scene="dawn_square",
            action=walk("hero", dst="center", src="left"),
            actors=["hero", "wolf-dad", "wolf-pup", "kid"],
            props=["bone"],
            mood="hope",
        ),
        # 19 — Community cheer
        Beat(
            say="The little pup bounced happily right beside me.",
            scene="dawn_square",
            action=cheer(["hero", "wolf-dad", "wolf-pup", "kid"]),
            actors=["hero", "wolf-dad", "wolf-pup", "kid"],
            mood="hope",
        ),
        # 20 — Landing callback line
        Beat(
            say="I walked in the sun with my own pack.",
            scene="dawn_square",
            action=walk("hero", dst="right", src="prev"),
            actors=["hero", "wolf-dad", "wolf-pup"],
            mood="hope",
        ),
    ],
)
