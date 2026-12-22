#!/usr/bin/env python3
"""
In This Town, The Bell Only Chimes For Someone Coming Home
Built cleanly with BeatKit v4 (`story.py`), then hand-built sets + choreography.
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
    handoff,
    pickup,
    react,
    ring_bell,
    talk,
    walk,
)

FILM = BeatFilm(
    title="In This Town, The Bell Only Chimes For Someone Coming Home",
    topic="in-this-town",
    premise="A baker's kid tugs the town's silent homecoming bell every morning; when a storm strands a homeless girl outside the town gate, he picks up the last warm loaf, steps outside the gate into the rain, takes her hand, and walks her home through the gate so the bell finally chimes.",
    hook_rule="In this town, the bell only chimes for someone coming home.",
    cost_act="When the shivering stranger whispers that she has no home, the baker's kid steps out through the safe town gate into the pouring rain, takes her hand, and leads her back inside the walls.",
    witness="Dad and the whole town watch from the bakery and square as the bell rings and the girl shares warm bread with everyone.",
    payoff="The rule never said she had to already live here: bringing her home makes the bell ring for her, and now the gate never leaves anyone out in the cold.",
    setup_payoff=[
        ("The bell only rings for someone coming home; every morning the kid's rope goes slack", "The kid walks the homeless girl home through the gate; the rope pulls tight and the bell chimes over every rooftop"),
        ("The kid pulls the last warm loaf from the rack in the storm", "Dad brings a basket of warm loaves out and hands her the first one at the feast"),
        ("Dad says nobody new ever comes to town", "The whole town spills out with bread and lanterns to welcome her home"),
        ("Every night the big bell stays silent", "Now the bell chimes every time someone comes home"),
    ],
    cast={
        "hero": "itt_kid",
        "dad": "itt_dad",
        "traveler": "itt_girl",
        "neighbor-a": "villager_farmer",
        "neighbor-b": "villager_librarian",
        "neighbor-c": "villager_butcher",
        "town-kid": "villager_kid",
    },
    scenes={
        "square_day": SceneSpec("organic_village", sky="day", backdrop_seed=23),
        "bakery_day": SceneSpec("house_interior", sky="day", backdrop_seed=19),
        "square_storm": SceneSpec("organic_village", sky="night", backdrop_seed=41),
        "bakery_storm": SceneSpec("house_interior", sky="night", backdrop_seed=19),
        "gate_storm": SceneSpec("town_porch", sky="night", backdrop_seed=47),
        "square_feast": SceneSpec("organic_village", sky="sunset", backdrop_seed=23),
        "square_dawn": SceneSpec("organic_village", sky="sunset", backdrop_seed=23),
    },
    beats=[
        # 01 — HOOK: the rule + silent bell / slack rope
        Beat(
            say="In this town, the bell only chimes for someone coming home.",
            scene="square_day",
            action=ring_bell("hero", spot="door_at"),
            actors=["hero"],
            props=["rope"],
            mood="town",
        ),
        # 02 — Show the belfry + bell high above the square
        Beat(
            say="Our big bell hangs high in the belfry. It leans over the whole square.",
            scene="square_day",
            action=ring_bell("hero", spot="door_at"),
            actors=["hero"],
            props=["rope"],
            mood="town",
        ),
        # 03 — Baker dad + kid
        Beat(
            say="Dad runs the bakery right below it. I'm his only kid.",
            scene="bakery_day",
            action=talk("hero", to="dad"),
            actors=["hero", "dad"],
            mood="town",
        ),
        # 04 — Townsfolk buy bread and leave early
        Beat(
            say="Our neighbors buy his warm bread. Then they hurry home before dark.",
            scene="square_day",
            action=walk("neighbor-a", dst="right", src="left"),
            actors=["hero", "dad", "neighbor-a", "neighbor-b"],
            props=["bread"],
            mood="town",
        ),
        # 05 — Morning rope tug
        Beat(
            say="Every morning, I tug that rope and pull hard.",
            scene="square_day",
            action=ring_bell("hero", spot="door_at"),
            actors=["hero"],
            props=["rope"],
            mood="town",
        ),
        # 06 — Nothing happens; bell dead still, rope slack
        Beat(
            say="Nothing. The old bell just creaks. The rope goes slack.",
            scene="square_day",
            action=ring_bell("hero", spot="door_at", silent=True),
            actors=["hero"],
            props=["rope"],
            mood="town",
        ),
        # 07 — Dad explains the rule
        Beat(
            say="\"It only chimes when someone comes home,\" Dad says.",
            scene="bakery_day",
            action=talk("dad", to="hero"),
            actors=["hero", "dad"],
            mood="town",
        ),
        # 08 — Nobody new ever comes
        Beat(
            say="\"But nobody new ever comes to this town.\"",
            scene="bakery_day",
            action=talk("dad", to="hero"),
            actors=["hero", "dad"],
            mood="town",
        ),
        # 09 — Night bell silent
        Beat(
            say="So every single night, our big bell stays silent.",
            scene="square_storm",
            action=ring_bell("hero", spot="door_at", silent=True),
            actors=["hero"],
            props=["rope"],
            mood="town",
        ),
        # 10 — Warm loaf + wish at oven
        Beat(
            say="I pull a warm loaf from the oven and quietly make a wish.",
            scene="bakery_storm",
            action=pickup("hero", "bread", at="loaf", spot="table_top"),
            actors=["hero"],
            props=["bread"],
            mood="town",
        ),
        # 11 — TROUBLE line: storm clouds swallow sunset
        Beat(
            say="One evening, black storm clouds swallow the whole sunset.",
            scene="square_storm",
            action=react("hero", "worried"),
            actors=["hero"],
            mood="tense",
            rain=True,
        ),
        # 12 — Rain pours, thunder
        Beat(
            say="Rain pours over the square. Thunder rattles the bakery windows.",
            scene="square_storm",
            action=react("hero", "scared"),
            actors=["hero"],
            mood="tense",
            rain=True,
        ),
        # 13 — Wind howls down empty street
        Beat(
            say="The wind howls down the street. Shutters bang in the dark.",
            scene="square_storm",
            action=walk("hero", dst="center", src="left"),
            actors=["hero"],
            mood="tense",
            rain=True,
        ),
        # 14 — Traveler arrives at gate
        Beat(
            say="A girl in rags stumbles to our gate.",
            scene="gate_storm",
            action=walk("traveler", dst="center", src="left", expr="worried"),
            actors=["traveler"],
            mood="tense",
            rain=True,
        ),
        # 15 — Soaked, shivering, no home
        Beat(
            say="She's soaked and shivering. She has no coat and no home.",
            scene="gate_storm",
            action=react("traveler", "sad"),
            actors=["traveler"],
            mood="sad",
            rain=True,
        ),
        # 16 — Grabbing the last warm loaf
        Beat(
            say="I grab the last warm loaf. Then I run out into the storm.",
            scene="bakery_storm",
            action=pickup("hero", "bread", at="loaf", spot="table_top"),
            actors=["hero"],
            props=["bread"],
            mood="tense",
        ),
        # 17 — Offering bread in pouring rain
        Beat(
            say="I hold the warm bread out to her.",
            scene="gate_storm",
            action=react("hero", "present"),
            actors=["hero", "traveler"],
            props=["bread"],
            mood="tense",
            rain=True,
        ),
        # 18 — She stares at bread, shakes head
        Beat(
            say="She stares at the bread. Then she slowly shakes her head.",
            scene="gate_storm",
            action=react("traveler", "headShake"),
            actors=["hero", "traveler"],
            props=["bread"],
            mood="sad",
            rain=True,
        ),
        # 19 — Her refusal + no home
        Beat(
            say="\"I can't come in,\" she whispers. \"I've got no home.\"",
            scene="gate_storm",
            action=talk("traveler", to="hero", expr="sad"),
            actors=["hero", "traveler"],
            props=["bread"],
            mood="sad",
            rain=True,
        ),
        # 20 — Hero looks up at dark belfry, then at her
        Beat(
            say="I look up at the dark belfry. Then I look back at her.",
            scene="square_storm",
            action=react("hero", "worried"),
            actors=["hero", "traveler"],
            mood="sad",
            rain=True,
        ),
        # 21 — REALIZATION
        Beat(
            say="That's when I realized what the rule never actually said.",
            scene="gate_storm",
            action=react("hero", "surprised"),
            actors=["hero", "traveler"],
            mood="reveal",
            rain=True,
        ),
        # 22 — The loophole
        Beat(
            say="Nobody said she had to live here first.",
            scene="gate_storm",
            action=talk("hero", to="traveler"),
            actors=["hero", "traveler"],
            props=["bread"],
            mood="reveal",
            rain=True,
        ),
        # 23 — Costly act: step out through gate, take her hand
        Beat(
            say="I step out through the gate, into the rain. I reach for her.",
            scene="square_storm",
            action=walk("hero", dst="center", src="prev", to="traveler"),
            actors=["hero", "traveler"],
            mood="hope",
            rain=True,
        ),
        # 24 — Invitation
        Beat(
            say="\"Come on,\" I tell her. \"You're coming home with me.\"",
            scene="gate_storm",
            action=talk("hero", to="traveler"),
            actors=["hero", "traveler"],
            props=["bread"],
            mood="hope",
            rain=True,
        ),
        # 25 — She follows
        Beat(
            say="She hesitates, then holds on tight and follows me.",
            scene="gate_storm",
            action=walk("traveler", dst="center", src="prev", to="hero"),
            actors=["hero", "traveler"],
            mood="hope",
            rain=True,
        ),
        # 26 — Walk back through gate under bell
        Beat(
            say="Together, we walk back through the gate. We stop right under the bell.",
            scene="square_storm",
            action=ring_bell("hero", spot="door_at"),
            actors=["hero", "traveler"],
            props=["bread"],
            mood="hope",
            rain=True,
        ),
        # 27 — Rope pulls tight, bell swings
        Beat(
            say="The rope pulls tight all by itself. High above, the bell begins to sway.",
            scene="square_storm",
            action=ring_bell("hero", spot="door_at"),
            actors=["hero", "traveler"],
            props=["rope"],
            mood="reveal",
            rain=True,
        ),
        # 28 — BELL RINGS!
        Beat(
            say="BOOM! The bell chimes out over every rooftop.",
            scene="square_storm",
            action=ring_bell("hero", spot="door_at"),
            actors=["hero", "traveler", "dad"],
            props=["rope"],
            mood="reveal",
            rain=True,
        ),
        # 29 — Dad brings basket of loaves and hands her one
        Beat(
            say="Dad runs out with warm loaves in a basket. He hands her one.",
            scene="square_feast",
            action=handoff("dad", "traveler", "bread"),
            actors=["hero", "dad", "traveler"],
            props=["basket", "bread"],
            mood="hope",
        ),
        # 30 — Town spills out with bread + lanterns
        Beat(
            say="The whole town spills out. Everyone carries bread and lanterns.",
            scene="square_feast",
            action=walk("neighbor-a", dst="right", src="left"),
            actors=["hero", "dad", "traveler", "neighbor-a", "neighbor-b", "neighbor-c", "town-kid"],
            props=["bread", "lantern"],
            mood="hope",
        ),
        # 31 — She bites the loaf and laughs
        Beat(
            say="She bites into the warm loaf. She laughs for the first time.",
            scene="square_feast",
            action=react("traveler", "happy"),
            actors=["hero", "dad", "traveler"],
            props=["bread"],
            mood="hope",
        ),
        # 32 — Warm loaf in both hands
        Beat(
            say="She cradles the warm loaf in both arms and smiles.",
            scene="square_feast",
            action=react("traveler", "happy_tears"),
            actors=["hero", "traveler"],
            props=["bread"],
            mood="hope",
        ),
        # 33 — NOW line: gate never leaves anyone out
        Beat(
            say="Now our gate never leaves anyone out in the cold.",
            scene="square_dawn",
            action=walk("hero", dst="center", src="prev", to="traveler"),
            actors=["hero", "traveler", "dad"],
            props=["bread"],
            mood="hope",
        ),
        # 34 — Final callback
        Beat(
            say="And the bell chimes every time someone comes home.",
            scene="square_dawn",
            action=ring_bell("hero", spot="door_at"),
            actors=["hero", "traveler", "dad"],
            props=["rope"],
            mood="hope",
        ),
    ],
)
