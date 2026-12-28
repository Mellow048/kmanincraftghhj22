#!/usr/bin/env python3
"""
In This Town, We Plant Two of Everything
Built with BeatKit v4 (`story.py`) — edit ONLY this file, then:
  python3 scripts/beatkit.py build projects/in-this-town-we-plant-two-of-everything/story.py
  python3 scripts/preflight.py in-this-town-we-plant-two-of-everything --strict

Story engine (owner-approved unfinished concept 05, beats kept in order):
  Rule: the town plants two of everything — one row for us, one for whoever
  can't. Grandpa's spare row fed forty families for forty springs (the first
  row was always for Ada, his late wife). This spring his hands shake and he
  stops, ashamed. The boy suspects selling, finds the blue book of names,
  plants the rows alone at night (the pigs eat the seed), then knocks on
  forty doors: the town plants pairs for every family, and the boy steadies
  Grandpa's hands for the last seed. Costly act = staying up all night
  planting alone and failing, then asking forty doors for help.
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
    drop,
    handoff,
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
    title="In This Town, We Plant Two of Everything",
    topic="in-this-town",
    premise="Every spring the town plants two rows of wheat: one for us, one for whoever can't. Grandpa's spare row fed forty families for forty years, the first row always for Ada, his late wife. This spring his hands shake and he plants nothing, ashamed. His grandson follows his muddy boot at dawn, finds the blue book of names, tries planting the rows alone at night (the pigs eat the seed), then knocks on forty doors so the whole town plants pairs again — and steadies Grandpa's shaking hands for the last seed.",
    hook_rule="In this town, we plant two rows of wheat. Every spring.",
    cost_act="The boy stays up all night planting Grandpa's rows alone in the dark and fails when the pigs eat the seed, then knocks on forty doors before dawn and talks the whole town into planting pairs for Grandpa's field.",
    witness="His sister finds him covered in dirt at the porch and carries saplings door-to-door with him; the town stands still and watches Grandpa plant the last seed at his side.",
    payoff="The rule was never one farmer planting two: it is every family planting for whoever can't. This year the town planted for Grandpa, every pair came up, and the boy plants two rows himself now.",
    setup_payoff=[
        ("Grandpa's left boot is always muddy before dawn", "The boy follows the clue to the far field and finds the blue book under the porch bench"),
        ("\"Row one for Ada\" written in the blue book", "The boy plants Grandpa's rows and tags every pair with a family's name from the book"),
        ("Grandpa's hands shake so much he stops planting, ashamed", "The boy kneels and steadies Grandpa's hands under his own for the last seed"),
        ("\"We plant two of everything\" (Frame 0)", "\"Now I plant two rows every spring\" (final beat)"),
    ],
    cast={
        "hero": "itt_kid",
        "grandpa": "villager_farmer",
        "sister": "itt_girl",
        "pig": "pig",
    },
    scenes={
        "field_day": SceneSpec("organic_village", sky="day", backdrop_seed=19),
        "field_sunset": SceneSpec("organic_village", sky="sunset", backdrop_seed=23),
        "field_night": SceneSpec("organic_village", sky="night", backdrop_seed=41),
        "field_dawn": SceneSpec("organic_village", sky="sunset", backdrop_seed=31),
        "porch_day": SceneSpec("town_porch", sky="day", backdrop_seed=47),
        "porch_sunset": SceneSpec("town_porch", sky="sunset", backdrop_seed=53),
        "porch_night": SceneSpec("town_porch", sky="night", backdrop_seed=59),
        "house_interior_day": SceneSpec("house_interior", sky="day", backdrop_seed=67),
    },
    beats=[
        # 01 — HOOK: two rows of wheat, hands dropping seed in pairs (Frame 0 paradox)
        Beat(
            say="In this town, we plant two rows of wheat. Every spring — until Grandpa planted none.",
            scene="field_day",
            shot="three_quarter",
            action=run("hero", dst="far_right", src="far_left"),
            actors=["hero", "grandpa"],
            props=["wheat"],
            mood="town",
        ),
        # 02 — The rule split in two (short line: no sub-shot split)
        Beat(
            say="One row for us.",
            scene="field_day",
            shot="two_shot",
            action=walk("grandpa", dst="far_right", src="far_left"),
            actors=["hero", "grandpa"],
            props=["wheat"],
            mood="town",
        ),
        # 03 — The second row completes the rule
        Beat(
            say="One row for whoever can't plant. He carried seed for both.",
            scene="field_day",
            action=walk("hero", dst="center", src="far_right"),
            actors=["hero", "grandpa"],
            props=["wheat"],
            mood="town",
        ),
        # 04 — Grandpa's spare row was Grandma's
        Beat(
            say="Grandpa kept his spare row for Grandma. Every single spring, without fail.",
            scene="porch_day",
            action=walk("grandpa", dst="right", src="far_left"),
            actors=["grandpa", "hero"],
            mood="town",
        ),
        # 05 — Forty years of the rule holding
        Beat(
            say="Forty springs. Two perfect rows. He carried both himself.",
            scene="field_day",
            action=walk("grandpa", dst="far_right", src="far_left"),
            actors=["grandpa", "hero"],
            props=["wheat"],
            mood="town",
        ),
        # 06 — The spare row was never for money
        Beat(
            say="The second row was never sold. Never weighed. Never eaten.",
            scene="field_day",
            action=react("grandpa", "point", target="hero"),
            actors=["grandpa", "hero"],
            props=["wheat"],
            mood="town",
        ),
        # 07 — Countdown begins (numbers: ten, then three)
        Beat(
            say="Then this spring, he managed ten rows. Then only three.",
            scene="porch_day",
            action=run("hero", dst="far_right", src="far_left"),
            actors=["hero", "grandpa"],
            mood="town",
        ),
        # 08 — Countdown ends (one, then none)
        Beat(
            say="Yesterday, just one row. Today — none.",
            scene="field_day",
            action=walk("grandpa", dst="center", src="far_right"),
            actors=["grandpa", "hero"],
            mood="town",
        ),
        # 09 — Plant: the muddy boot clue
        Beat(
            say="He left before dawn every day. His left boot was always muddy.",
            scene="field_day",
            action=walk("hero", dst="far_left", src="right"),
            actors=["hero", "grandpa"],
            mood="tense",
        ),
        # 10 — The boy's wrong suspicion (spoken, walking)
        Beat(
            say="\"Selling his row?\" I whispered it at the fence.",
            scene="field_day",
            action=walk("hero", dst="far_right", src="far_left"),
            actors=["hero", "grandpa"],
            mood="tense",
        ),
        # 11 — The boy follows (three dawns of watching)
        Beat(
            say="So I followed him before dawn, quiet as I could. Three mornings straight.",
            scene="porch_day",
            action=run("hero", dst="far_right", src="far_left"),
            actors=["hero", "grandpa"],
            mood="tense",
        ),
        # 12 — Evidence against selling
        Beat(
            say="He never went to market. He went to the far rows instead.",
            scene="field_day",
            action=walk("grandpa", dst="far_left", src="right"),
            actors=["grandpa", "hero"],
            mood="tense",
        ),
        # 13 — TROUBLE turn-line (~35%): the blue book found under the porch bench
        Beat(
            say="One morning I found the blue book. Under his porch bench. I held it tight.",
            scene="porch_day",
            action=walk("hero", dst="far_left", src="right"),
            actors=["hero"],
            props=["book"],
            mood="tense",
        ),
        # 14 — Inside the book: Ada named (silence-adjacent sad beat)
        Beat(
            say="\"Row one for Ada. Every row after, for whoever needs it.\"",
            scene="house_interior_day",
            action=pickup("hero", "book"),
            actors=["hero"],
            props=["book"],
            mood="sad",
        ),
        # 15 — Forty years of names
        Beat(
            say="Forty years of names. Forty families fed by his spare row. He carried them all.",
            scene="house_interior_day",
            action=react("hero", "happy"),
            actors=["hero"],
            props=["book"],
            mood="sad",
        ),
        # 16 — Ada was Grandma (the name lands)
        Beat(
            say="Ada was Grandma. He planted her row first. Every spring.",
            scene="house_interior_day",
            action=stare("hero", "hero"),
            actors=["hero"],
            props=["book"],
            mood="sad",
        ),
        # 17 — The real reason he stopped: shaking hands, shame
        Beat(
            say="His hands shake now. He stopped because he was ashamed.",
            scene="porch_sunset",
            action=stare("hero", "grandpa"),
            actors=["hero", "grandpa"],
            mood="sad",
        ),
        # 18 — Earned silence: the boy closes the book
        Beat(
            say="I closed the book slowly. I shook too.",
            scene="porch_sunset",
            action=walk("hero", dst="far_right", src="far_left"),
            actors=["hero"],
            props=["book"],
            mood="sad",
            pause=1.5,
            silence=True,
        ),
        # 19 — Night planting begins (alone, in the dark)
        Beat(
            say="That night, I planted his rows myself. In the dark.",
            scene="field_night",
            action=walk("hero", dst="far_right", src="far_left"),
            actors=["hero"],
            props=["wheat"],
            mood="tense",
        ),
        # 20 — Funny failure: the pigs eat the seed
        Beat(
            say="The pigs found the seed before I did. Row by row.",
            scene="field_night",
            action=run("pig", dst="far_right", src="far_left"),
            actors=["pig", "hero"],
            props=["wheat"],
            mood="tense",
        ),
        # 21 — Failure lands (bonemeal mess, dawn coming)
        Beat(
            say="Bonemeal everywhere. Seed nowhere. Dawn coming fast.",
            scene="field_night",
            shot="reaction_closeup",
            action=react("hero", "surprised", target="pig"),
            actors=["hero", "pig"],
            props=["bone"],
            mood="tense",
        ),
        # 22 — Stakes: Grandpa will see the empty rows at dawn
        Beat(
            say="At dawn Grandpa would see two empty rows. And he would know.",
            scene="field_night",
            action=walk("hero", dst="far_left", src="right"),
            actors=["hero"],
            mood="tense",
        ),
        # 23 — The boy tries once more, pockets full of seed
        Beat(
            say="I filled my pockets with seed. One pair of arms could still try.",
            scene="porch_night",
            action=walk("hero", dst="far_right", src="far_left"),
            actors=["hero"],
            props=["wheat"],
            mood="tense",
        ),
        # 24 — Witness arrives: his sister finds him covered in dirt
        Beat(
            say="\"You're covered in dirt.\" My sister stared at me.",
            scene="porch_night",
            action=open_door("sister"),
            actors=["sister", "hero"],
            mood="tense",
        ),
        # 25 — The count that matters: forty families, forty doors
        Beat(
            say="Forty families ate from those rows. Forty doors. I carried seed to all forty.",
            scene="porch_night",
            action=walk("hero", dst="left", src="far_right"),
            actors=["hero", "sister"],
            props=["wheat"],
            mood="tense",
        ),
        # 26 — THE IDEA (~64%): the rule was never one pair of hands
        Beat(
            say="That's when I realized. One pair of arms was never the rule.",
            scene="porch_night",
            action=walk("hero", dst="far_right", src="left"),
            actors=["hero", "sister"],
            mood="reveal",
        ),
        # 27 — COSTLY ACT begins: forty doors before dawn, sister carries saplings
        Beat(
            say="So before dawn, I knocked on forty doors. My sister carried the saplings.",
            scene="field_dawn",
            action=open_door("hero"),
            actors=["hero", "sister"],
            props=["dandelion"],
            mood="reveal",
        ),
        # 28 — The pitch, said forty times (walking speaker)
        Beat(
            say="\"One row is yours. One row is Grandpa's.\" I said it forty times.",
            scene="field_dawn",
            action=pickup("hero", "wheat"),
            actors=["hero", "sister"],
            mood="reveal",
        ),
        # 29 — The town answers by sunset (pairs everywhere)
        Beat(
            say="By sunset, forty yards had forty small rows. Every one in pairs. She carried them home.",
            scene="field_sunset",
            action=walk("sister", dst="far_right", src="far_left"),
            actors=["sister", "hero"],
            props=["dandelion"],
            mood="hope",
        ),
        # 30 — The boy watches the field become pairs again
        Beat(
            say="I stood on the porch. The lines reached into the dusk.",
            scene="porch_sunset",
            action=reveal_up("hero", "grandpa"),
            actors=["hero"],
            props=["wheat"],
            mood="hope",
        ),
        # 31 — Eve of festival: tagging every pair with a name from the book (silence)
        Beat(
            say="The night before the festival, I tagged every pair with a name.",
            scene="field_night",
            action=walk("hero", dst="far_right", src="far_left"),
            actors=["hero"],
            props=["book"],
            mood="hope",
            pause=1.2,
            silence=True,
        ),
        # 32 — Grandpa finds him at dawn (his quote, walking)
        Beat(
            say="\"You did this for an old man?\"",
            scene="field_dawn",
            action=drop("grandpa", "wheat"),
            actors=["grandpa", "hero"],
            mood="hope",
        ),
        # 33 — The boy's answer (walking speaker)
        Beat(
            say="\"You planted for forty years. I just carried seed.\"",
            scene="field_dawn",
            action=pickup("hero", "wheat"),
            actors=["hero", "grandpa"],
            props=["wheat"],
            mood="hope",
        ),
        # 34 — Vulnerability: Grandpa's hands shake too much
        Beat(
            say="He knelt by the furrow. He could not let a seed go.",
            scene="field_dawn",
            action=react("hero", "kneel", target="grandpa"),
            actors=["grandpa", "hero"],
            props=["wheat"],
            mood="hope",
        ),
        # 35 — THE CLOSE ACT: the boy steadies his hands and they plant together
        Beat(
            say="So I knelt beside him and steadied him. We let it fall together.",
            scene="field_dawn",
            action=react("hero", "crouch_player"),
            actors=["hero", "grandpa"],
            props=["wheat"],
            mood="hope",
        ),
        # 36 — Witness: the town watches, nobody laughs
        Beat(
            say="The town stood still and watched. Nobody laughed. Not once.",
            scene="field_day",
            action=cheer(["sister", "hero", "grandpa"]),
            actors=["hero", "grandpa", "sister"],
            props=["wheat", "dandelion"],
            mood="hope",
        ),
        # 37 — Pairs in rows (rule made visible one last time)
        Beat(
            say="His row. Her row. One after another, in pairs.",
            scene="field_day",
            action=reveal_up("grandpa", "hero"),
            actors=["grandpa", "hero"],
            props=["wheat"],
            mood="hope",
        ),
        # 38 — Payoff restated: the town planted for him
        Beat(
            say="This year, the town carried seed for him. Every pair came up.",
            scene="porch_sunset",
            action=react("hero", "happy"),
            actors=["hero", "grandpa"],
            props=["wheat"],
            mood="hope",
        ),
        # 39 — His hands steady now (boy's hands under his paid off)
        Beat(
            say="Grandpa let the last seed go himself. Slow. Steady.",
            scene="field_sunset",
            action=walk("grandpa", dst="far_left", src="right"),
            actors=["grandpa", "hero"],
            props=["wheat"],
            mood="hope",
        ),
        # 40 — NEW NORMAL (Now...)
        Beat(
            say="Now I plant two rows every spring.",
            scene="field_sunset",
            action=run("hero", dst="far_right", src="far_left"),
            actors=["hero", "grandpa"],
            props=["wheat"],
            mood="hope",
        ),
        # 41 — Final image: the boy walks Grandpa to his waiting row
        Beat(
            say="\"Come on, Grandpa. Yours is waiting.\"",
            scene="field_sunset",
            action=pickup("hero", "wheat"),
            actors=["hero", "grandpa"],
            mood="hope",
        ),
    ],
)
