#!/usr/bin/env python3
"""
In This Town, My Dog Always Finds Me
Built with BeatKit v4 (`story.py`) — edit ONLY this file, then:
  python3 scripts/beatkit.py build projects/in-this-town-my-dog-always-finds-me/story.py
  python3 scripts/preflight.py in-this-town-my-dog-always-finds-me --strict

Story engine (original — no reference plot copied):
  Real vanilla mechanic: a tamed wolf teleports to its owner when left far behind
  (kid-measured as "twelve steps"). The dog finding him everywhere is the joke AND
  the obstacle (he cannot hide from Dad after breaking the prize pumpkin).
  Twist = the wording gap: the rule only promises the dog will FIND him — at the
  end Biscuit still finds him, but walks the whole way instead of popping up.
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
    drop,
    handoff,
    pickup,
    react,
    run,
    stare,
    talk,
    walk,
)

FILM = BeatFilm(
    title="In This Town, My Dog Always Finds Me",
    topic="in-this-town",
    premise="A kid who fed a stray dog one bone is followed everywhere by the tamed wolf, which teleports to him whenever he is left twelve steps behind; after he breaks Dad's prize pumpkin he hides three times in vain, then carries the pumpkin openly across the square and walks home with the dog at his heels.",
    hook_rule="In this town, my dog finds me every time.",
    cost_act="After hiding three times, the kid picks up Dad's broken prize pumpkin and carries it across the square in front of everybody, then hands it to Dad himself.",
    witness="The farmer and his sister watch the confession walk in the square; Dad receives the pumpkin at the porch and sees the boy walk home openly.",
    payoff="The rule never said the dog had to pop up beside him: from now on the kid walks home first, and Biscuit walks beside him the whole way.",
    setup_payoff=[
        ("One bone fed behind the bakery bonds the stray dog to the kid", "Biscuit teleports after him all film, then walks beside him at the end"),
        ("Dad's prize pumpkin on the porch table + \"Don't touch that pumpkin, son.\"", "The kid breaks it, hides, then carries it back across the square and hands it to Dad"),
        ("The kid hides by the well and Biscuit is suddenly sitting beside him", "The confession walk retraces the square openly instead of hiding"),
        ("\"My dog finds me every time\" (Frame 0)", "\"Biscuit still finds me. I just walk home first.\""),
    ],
    cast={
        "hero": "itt_kid",
        "dad": "itt_dad",
        "sister": "itt_girl",
        "dog": "stray_dog",
        "farmer": "villager_farmer",
        "librarian": "villager_librarian",
    },
    scenes={
        "square_day": SceneSpec("organic_village", sky="day", backdrop_seed=19),
        "bakery_interior_day": SceneSpec("house_interior", sky="day", backdrop_seed=31),
        "porch_day": SceneSpec("town_porch", sky="day", backdrop_seed=41),
        "porch_sunset": SceneSpec("town_porch", sky="sunset", backdrop_seed=47),
        "porch_night": SceneSpec("town_porch", sky="night", backdrop_seed=59),
        "square_sunset": SceneSpec("organic_village", sky="sunset", backdrop_seed=23),
        "square_dawn": SceneSpec("organic_village", sky="sunset", backdrop_seed=31),
    },
    beats=[
        # 01 — HOOK: kid double-takes at the dog sitting right beside him by the well (Frame 0 paradox)
        Beat(
            say="In this town, my dog finds me every time. But I run.",
            scene="square_day",
            shot="three_quarter",
            action=react("hero", "point", target="dog"),
            actors=["hero", "dog"],
            mood="town",
        ),
        # 02 — The rule + the number (real tamed-wolf teleport distance, kid-measured)
        Beat(
            say="Twelve steps behind — here.",
            scene="square_day",
            shot="two_shot",
            action=walk("dog", dst="right", to="hero"),
            actors=["hero", "dog"],
            mood="town",
        ),
        # 03 — Plant: the bone that bonded them
        Beat(
            say="I fed Biscuit one bone behind the bakery. \"There you go, boy.\" He thinks I'm his person now.",
            scene="bakery_interior_day",
            shot="hero",
            action=pickup("hero", "bone"),
            actors=["hero", "dog"],
            props=["bone"],
            montage_beats=[
                {"shot": "hero", "move": "push", "start": 0, "end": "mid", "azimuth": 38, "azimuthTo": 24, "elevation": 10, "fov": 50, "fovTo": 45, "ease": "cubicOut"},
                {"shot": "closeup", "move": "orbit", "start": "mid", "end": "end", "azimuth": 18, "azimuthTo": 8, "elevation": 6, "fov": 42, "fovTo": 38, "ease": "inOut"},
            ],
            mood="town",
        ),
        # 04 — Life under the rule: lost emerald found
        Beat(
            say="The farmer lost his emerald in the lane. Biscuit found it.",
            scene="square_day",
            action=walk("dog", dst="center", src="left", to="farmer"),
            actors=["hero", "dog", "farmer"],
            props=["emerald"],
            mood="town",
        ),
        # 05 — Life under the rule: lost book found
        Beat(
            say="The librarian lost her book in the hay. Biscuit dug it out.",
            scene="square_day",
            action=walk("librarian", dst="center", to="dog"),
            actors=["librarian", "dog", "hero"],
            props=["book"],
            mood="town",
        ),
        # 06 — Plant: the prize pumpkin + number of springs
        Beat(
            say="Dad's prize pumpkin won first prize three springs running.",
            scene="porch_day",
            action=react("hero", "happy", target="dad"),
            actors=["hero", "dad"],
            props=["pumpkin"],
            mood="town",
        ),
        # 07 — Dad's warning (quoted interrupt #1)
        Beat(
            say="\"Don't touch that pumpkin, son.\"",
            scene="porch_day",
            action=talk("dad", to="hero"),
            actors=["dad", "hero"],
            props=["pumpkin"],
            mood="town",
        ),
        # 08 — Comedy try: lose the dog in the market crowd
        Beat(
            say="Once I tried to lose him in the market crowd.",
            scene="square_day",
            action=walk("hero", dst="far_right", src="left", to="dog"),
            actors=["hero", "dog", "farmer"],
            mood="town",
        ),
        # 09 — The dog is just there, by the bread
        Beat(
            say="I turned around. Biscuit stood beside the bread.",
            scene="square_day",
            action=react("hero", "surprised", target="dog"),
            actors=["hero", "dog"],
            props=["bread"],
            mood="town",
        ),
        # 10 — Life under the rule: breakfast and bedtime
        Beat(
            say="Morning, noon and night — Biscuit is just there.",
            scene="bakery_interior_day",
            shot="medium",
            action=walk("dog", dst="far_right", src="far_left", to="hero"),
            actors=["hero", "dog"],
            mood="town",
        ),
        # 11 — Temptation: one closer look
        Beat(
            say="I only wanted a closer look. One tiny look.",
            scene="porch_day",
            action=walk("hero", dst="right", src="left", to="dad"),
            actors=["hero", "dad"],
            props=["pumpkin"],
            mood="town",
        ),
        # 12 — One step back (cause of the accident; trouble turn line)
        Beat(
            say="One afternoon I stepped back. Just one step back.",
            scene="porch_day",
            action=walk("hero", dst="left", src="prev", to="dad"),
            actors=["hero", "dad"],
            props=["pumpkin"],
            mood="tense",
        ),
        # 13 — TROUBLE ~35%: the prize pumpkin falls
        Beat(
            say="Thump. The prize pumpkin hit the porch stones. \"Oh no.\"",
            scene="porch_day",
            action=drop("hero", "pumpkin", at="pumpkin"),
            actors=["hero", "dad"],
            props=["pumpkin"],
            mood="tense",
        ),
        # 14 — Guilty snatch-back (Dad is right there — witness planted)
        Beat(
            say="I snatched the pumpkin up fast. \"Please don't turn.\"",
            scene="porch_day",
            action=pickup("hero", "pumpkin", at="pumpkin"),
            actors=["hero", "dad"],
            props=["pumpkin"],
            mood="tense",
        ),
        # 15 — Hide try #1: duck down by the well (pumpkin set down beside him)
        Beat(
            say="I ran across the square to the well.",
            scene="square_day",
            action=run("hero", dst="center", src="far_left"),
            actors=["hero"],
            props=["pumpkin"],
            mood="tense",
        ),
        # 16 — Hide #1 fails: Biscuit is already there
        Beat(
            say="One heartbeat later, Biscuit was right beside me.",
            scene="square_day",
            shot="reaction_closeup",
            action=react("hero", "surprised", target="dog"),
            actors=["hero", "dog"],
            mood="tense",
        ),
        # 17 — Hide try #2: the bakery, right behind Dad
        Beat(
            say="I ducked behind Dad in the bakery.",
            scene="bakery_interior_day",
            action=react("hero", "crouch_player"),
            actors=["hero", "dad"],
            mood="tense",
        ),
        # 18 — Dad notices (quoted interrupt #2)
        Beat(
            say="\"How did he-\" Dad stopped mid sentence.",
            scene="bakery_interior_day",
            action=talk("dad", to="hero"),
            actors=["dad", "hero", "dog"],
            mood="tense",
        ),
        # 19 — Hide #2 fails: Biscuit by the oven
        Beat(
            say="Biscuit sat by the oven like he'd never left.",
            scene="bakery_interior_day",
            action=react("hero", "surprised", target="dog"),
            actors=["hero", "dog", "dad"],
            mood="tense",
        ),
        # 20 — Hide try #3: the porch post at dusk (act light shift begins)
        Beat(
            say="At dusk I crouched by the porch post. Three steps away.",
            scene="porch_sunset",
            action=react("hero", "crouch_player"),
            actors=["hero"],
            props=["pumpkin"],
            mood="tense",
        ),
        # 21 — Hide #3 fails the funny way: three steps is just a short walk
        Beat(
            say="Then warm nails clicked beside my shoe.",
            scene="porch_sunset",
            action=stare("hero", "dog", expr="worried"),
            actors=["hero", "dog"],
            mood="tense",
        ),
        # 22 — THE IDEA (~64%) + earned silence
        Beat(
            say="That's when I realized. He never needed the hiding spot. But he needed me.",
            scene="porch_sunset",
            action=react("hero", "lean_hug", target="dog"),
            actors=["hero", "dog"],
            mood="sad",
            pause=1.5,
            silence=True,
        ),
        # 23 — The turn begins: pick the pumpkin back up
        Beat(
            say="So I picked up the prize pumpkin. \"Here goes.\"",
            scene="porch_sunset",
            shot="closeup",
            action=pickup("hero", "pumpkin", at="pumpkin"),
            actors=["hero", "dad", "dog"],
            props=["pumpkin"],
            mood="reveal",
        ),
        # 24 — COSTLY ACT: carry it across the square in front of everybody (witnesses present)
        Beat(
            say="I carried it across the square. Slow. For everybody to see.",
            scene="square_sunset",
            action=walk("hero", dst="far_right", src="left"),
            actors=["hero", "farmer", "dog", "sister"],
            props=["pumpkin"],
            mood="reveal",
        ),
        # 25 — Witness #1 reacts (quoted interrupt #3)
        Beat(
            say="\"The prize pumpkin?\"",
            scene="square_sunset",
            action=walk("farmer", dst="center", src="left", to="hero"),
            actors=["farmer", "hero", "dog"],
            props=["pumpkin"],
            mood="tense",
        ),
        # 26 — The confession handoff at the porch
        Beat(
            say="Pumpkin. \"I broke it. I hid it all day. I'm sorry, Dad.\"",
            scene="porch_sunset",
            action=handoff("hero", "dad", "pumpkin", at="pumpkin"),
            actors=["hero", "dad"],
            props=["pumpkin"],
            mood="mercy",
        ),
        # 27 — Vulnerability: waiting for the shout (silence)
        Beat(
            say="I waited for him to shout.",
            scene="porch_sunset",
            action=react("hero", "sad", target="dad"),
            actors=["hero", "dad", "dog"],
            mood="sad",
            pause=1.2,
            silence=True,
        ),
        # 28 — Mercy, earned by the visible act (Dad holds the returned prize)
        Beat(
            say="Dad held the pumpkin. He smiled slow, warm.",
            scene="porch_sunset",
            action=react("dad", "happy"),
            actors=["dad", "hero"],
            props=["pumpkin"],
            mood="mercy",
        ),
        # 29 — Dad's answer (exact-phrase reversal of the hook's "finds me")
        Beat(
            say="\"You carried it all the way home, son.\"",
            scene="porch_sunset",
            action=talk("dad", to="hero"),
            actors=["dad", "hero", "sister"],
            props=["pumpkin"],
            mood="hope",
        ),
        # 30 — Witness #2 corroborates on screen (quoted interrupt #5)
        Beat(
            say="\"He walked the whole way home.\"",
            scene="square_sunset",
            action=walk("sister", dst="center", src="left", to="hero"),
            actors=["sister", "hero", "dog"],
            mood="hope",
        ),
        # 31 — Reframed callback: this time the dog WALKED the lane
        Beat(
            say="Biscuit walked beside me. No popping. Just walking.",
            scene="square_sunset",
            action=walk("dog", dst="right", src="left", to="hero"),
            actors=["hero", "dog", "dad"],
            mood="hope",
        ),
        # 32 — Proportionate payoff: bread for the walk home
        Beat(
            say="Dad handed me warm bread. \"For the walk home.\"",
            scene="square_sunset",
            action=handoff("dad", "hero", "bread", at="bread"),
            actors=["dad", "hero", "dog"],
            props=["bread"],
            mood="hope",
        ),
        # 33 — Sharing beat: the dog gets his share too
        Beat(
            say="I held out my bread. \"One bite each, okay?\"",
            scene="porch_night",
            action=react("hero", "present", target="dog"),
            actors=["hero", "dog"],
            props=["bread"],
            mood="hope",
        ),
        # 34 — Dad walks beside them (relationship changed, shown not told)
        Beat(
            say="Dad walked beside us, quiet, all the way home.",
            scene="square_dawn",
            action=walk("dad", dst="center", src="left", to="hero"),
            actors=["dad", "hero", "dog"],
            mood="hope",
        ),
        # 35 — Rule restated with one thing changed
        Beat(
            say="Biscuit still finds me. I just walk home first.",
            scene="square_dawn",
            action=walk("dog", dst="center", src="left", to="hero"),
            actors=["hero", "dog"],
            mood="hope",
        ),
        # 36 — NEW NORMAL (Now...)
        Beat(
            say="Now I don't hide from Dad anymore.",
            scene="square_dawn",
            shot="high_angle",
            action=walk("hero", dst="far_right", src="prev"),
            actors=["hero", "dog"],
            mood="hope",
        ),
        # 37 — Final image: walking home together, held a beat before fade
        Beat(
            say="Come on, Biscuit. Walk home with me.",
            scene="square_dawn",
            shot="three_quarter",
            action=walk("hero", dst="far_right", src="prev"),
            actors=["hero", "dog", "sister", "dad"],
            mood="hope",
        ),
    ],
)
