#!/usr/bin/env python3
"""
In This Town, Stray Cats Only Follow Fish
Built cleanly with BeatKit v4 (`story.py`).

Rule (real MC tempt/follow mechanic): stray cats approach and follow a
player who is carrying fish — empty hands get ignored.
Wording gap: the rule counts *carrying* a fish, never whose fish it is
or when the cat gets to eat it. The costly act is surrendering the
family's only dinner fish (planted in the chest, beat 06).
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
    open_chest,
    pickup,
    react,
    run,
    stare,
    talk,
    walk,
)

FILM = BeatFilm(
    title="In This Town, Stray Cats Only Follow Fish",
    topic="in-this-town",
    premise="A kid whose stray cat Miso ignores his empty hands every evening watches cats trail the neighbors' fish hands home; when Miso stays out past sunset while a zombie shambles down the lane, he risks Mum's last dinner fish from the chest, carries it high through the dark lane, and Miso trails his fish hand all the way home.",
    hook_rule="In this town, stray cats only follow fish.",
    cost_act="When the sun sinks and a zombie shambles toward his frozen cat, the hero runs home, takes the family's last dinner fish from the chest against his mum's gasp, and carries it high through the dark lane so Miso trails his hand home.",
    witness="Mum watches from the porch as the cat trails the fish hand home, then hands her hungry kid warm bread while Miso eats the fish beside them.",
    payoff="The rule never said the fish had to be neighbor-owned: carrying the fish is enough for the cat to follow, the cat gets fed after the walk home, Mum quietly replaces his dinner with warm bread, and now Miso follows his fish hand home every night.",
    setup_payoff=[
        ("Mum keeps one fish in the chest for my dinner ('Don't touch that fish, love')", "The hero takes our last fish and finally gives it to Miso; Mum replaces his dinner with warm bread on the porch"),
        ("Mina's cat follows her fish pieces everywhere and gets fed every night", "Miso follows the hero's fish hand home step by step, and only then eats beside him"),
        ("The hero stands in the dark lane with both hands totally empty while the zombie keeps coming", "The hero runs out holding that fish high and Miso trails his hand past the zombie"),
        ("Every evening, three cats trailed the fish seller home while the hero walked home empty-handed", "Now stray cats follow our fish hand every evening and Miso comes home before dark"),
    ],
    cast={
        "hero": "itt_hero",
        "mom": "itt_mom",
        "girl": "itt_girl",
        "seller": "villager_swamp",
        "cat": "cat_tabby",
        "mina-cat": "cat_white",
        "zombie": "zombie",
    },
    scenes={
        "lane_day": SceneSpec("organic_village", sky="day", backdrop_seed=23),
        "home_day": SceneSpec("house_interior", sky="day", backdrop_seed=19),
        "home_night": SceneSpec("house_interior", sky="night", backdrop_seed=19),
        "lane_dusk": SceneSpec("organic_village", sky="sunset", backdrop_seed=23),
        "lane_night": SceneSpec("organic_village", sky="night", backdrop_seed=41),
        "porch_day": SceneSpec("town_porch", sky="day", backdrop_seed=47),
        "porch_dusk": SceneSpec("town_porch", sky="sunset", backdrop_seed=47),
        "porch_night": SceneSpec("town_porch", sky="night", backdrop_seed=47),
        "lane_dawn": SceneSpec("organic_village", sky="sunset", backdrop_seed=23),
    },
    beats=[
        # 01 — HOOK: rule shown live on frame 0 (cat trails a fish-carrying hand, hero empty-handed)
        Beat(
            say="In this town, stray cats only follow fish.",
            scene="lane_day",
            shot="crane_dive",
            action=walk("mina-cat", dst="right", src="left", to="girl"),
            actors=["hero", "girl", "mina-cat"],
            props=["fish"],
            mood="town",
        ),
        # 02 — SPECIFIC NUMBERS: three cats / every evening
        Beat(
            say="Every evening, three cats trailed the fish seller home.",
            scene="lane_day",
            shot="pull_back",
            action=walk("cat", dst="right", src="left", to="seller"),
            actors=["seller", "cat", "mina-cat", "hero"],
            props=["fish"],
            mood="town",
        ),
        # 03 — BUT pivot: hero's empty hands
        Beat(
            say="But I walked home carrying nothing every time.",
            scene="porch_day",
            action=walk("hero", dst="right", src="left"),
            actors=["hero", "cat"],
            mood="town",
        ),
        # 04 — ME: my cat, named
        Beat(
            say="My own cat had a name. We called her Miso.",
            scene="lane_day",
            action=stare("hero", "cat"),
            actors=["hero", "cat"],
            mood="town",
        ),
        # 05 — PLANT: Miso's fence habit (payoff: she freezes behind that fence at the zombie)
        Beat(
            say="She always slept by our fence after supper.",
            scene="lane_day",
            action=react("hero", "happy"),
            actors=["hero", "cat"],
            mood="town",
        ),
        # 06 — PLANT: the one dinner fish in the chest (the cost object)
        Beat(
            say="Mum kept one fish in the chest for my dinner.",
            scene="home_day",
            action=talk("mom", to="hero"),
            actors=["hero", "mom"],
            props=["fish", "chest"],
            mood="town",
        ),
        # 07 — QUOTED INTERRUPT #1
        Beat(
            say='"Don\'t touch that fish, love," Mum says.',
            scene="home_day",
            action=react("mom", "worried"),
            actors=["hero", "mom"],
            props=["fish"],
            mood="town",
        ),
        # 08 — LIFE UNDER THE RULE: Mina's cat follows her fish pieces
        Beat(
            say="Next door, Mina's cat followed her fish pieces everywhere.",
            scene="lane_day",
            action=walk("mina-cat", dst="center", src="left", to="girl"),
            actors=["girl", "mina-cat", "hero"],
            props=["fish"],
            mood="town",
        ),
        # 09 — PLANT: following cats get fed (the pattern Miso will complete)
        Beat(
            say="Mina shared her little fish pieces with her cat.",
            scene="lane_day",
            action=react("girl", "happy"),
            actors=["girl", "mina-cat", "hero"],
            props=["fish"],
            mood="town",
        ),
        # 10 — TROUBLE (~30%): the cat stays out past sunset — clock starts
        Beat(
            say="Until one evening, Miso stayed out past sunset.",
            scene="lane_dusk",
            action=stare("hero", "cat", expr="worried"),
            actors=["hero", "cat"],
            mood="tense",
        ),
        # 11 — Try 0: calling with empty hands
        Beat(
            say="I called her name again and again until dark.",
            scene="lane_dusk",
            action=walk("hero", dst="center", src="left", to="cat"),
            actors=["hero", "cat"],
            mood="tense",
        ),
        # 12 — TRY 1 fails: bread (cats do not follow bread)
        Beat(
            say="So I held out warm bread and called her again.",
            scene="lane_dusk",
            action=pickup("hero", "bread", at="bread"),
            actors=["hero", "cat"],
            props=["bread"],
            mood="tense",
        ),
        # 13 — consequence: she turns away
        Beat(
            say="Miso sniffed the bread slowly. Then she turned away.",
            scene="porch_dusk",
            action=react("cat", "headShake"),
            actors=["hero", "cat"],
            props=["bread"],
            mood="tense",
        ),
        # 14 — TRY 2 fails: a poppy
        Beat(
            say="I held a poppy out too. She did not move one inch.",
            scene="lane_dusk",
            action=pickup("hero", "poppy", at="poppy"),
            actors=["hero", "cat"],
            props=["poppy"],
            mood="tense",
        ),
        # 15 — rule reasons out loud: only fish counts
        Beat(
            say="Bread was nothing. Poppies were nothing too.",
            scene="lane_dusk",
            action=stare("hero", "cat", expr="worried"),
            actors=["hero", "cat"],
            props=["bread", "poppy"],
            mood="tense",
        ),
        # 16 — ESCALATION + ACT LIGHT SHIFT: night, zombie enters the lane
        Beat(
            say="Then the sun sank. A zombie shambled into our lane.",
            scene="lane_night",
            shot="low_angle",
            action=walk("zombie", dst="center", src="left", expr="worried"),
            actors=["hero", "cat", "zombie"],
            mood="tense",
        ),
        # 17 — cat frozen at her fence (plant from 05 pays off), zombie keeps coming
        Beat(
            say="Miso froze behind the fence. The zombie kept coming.",
            scene="lane_night",
            action=react("cat", "scared"),
            actors=["hero", "cat", "zombie"],
            mood="tense",
        ),
        # 18 — QUOTED INTERRUPT #2
        Beat(
            say='"Come home, Miso! Please!" I shouted into the dark.',
            scene="lane_night",
            shot="quote_punch",
            action=react("hero", "scared"),
            actors=["hero", "cat", "zombie"],
            mood="tense",
        ),
        # 19 — EARNED SILENCE: empty hands, dread held before the idea
        Beat(
            say="So I stood there carrying nothing at all.",
            scene="porch_night",
            action=react("hero", "sad"),
            actors=["hero", "cat", "zombie"],
            mood="sad",
            pause=1.3,
            silence=True,
        ),
        # 20 — THE IDEA (~60%): remember Mina's cat
        Beat(
            say="That's when I realized what Mina's white cat was doing.",
            scene="lane_night",
            action=walk("hero", dst="center", src="left", to="cat"),
            focus="cat",
            actors=["hero", "cat"],
            mood="reveal",
        ),
        # 21 — WORDING GAP plainly: hands, not dinner (no fish prop yet — it does not exist in this lane)
        Beat(
            say="It followed her steps, not her dinner.",
            scene="lane_night",
            action=stare("hero", "cat"),
            actors=["hero", "cat"],
            mood="reveal",
        ),
        # 22 — TRAVEL BRIDGE: run home through the dark lane (no teleport)
        Beat(
            say="I ran home through the dark lane.",
            scene="lane_night",
            action=run("hero", dst="right", src="left"),
            actors=["hero", "cat", "zombie"],
            mood="tense",
        ),
        # 23 — COSTLY ACT begins: throw open the chest at night
        Beat(
            say="Back home, I opened the chest wide.",
            scene="home_night",
            action=open_chest("hero"),
            actors=["hero", "mom"],
            props=["chest"],
            mood="tense",
        ),
        # 23 — QUOTED INTERRUPT #3: mum's gasp names the cost
        Beat(
            say='"That\'s your dinner, love," Mum gasped.',
            scene="home_night",
            action=react("mom", "surprised"),
            actors=["hero", "mom"],
            mood="tense",
        ),
        # 24 — contact on the word: takes the last fish
        Beat(
            say="I took our last fish. My stomach growled loud.",
            scene="home_night",
            action=pickup("hero", "fish", at="fish"),
            actors=["hero", "mom"],
            props=["fish"],
            mood="tense",
        ),
        # 25 — TURN: run out carrying it high
        Beat(
            say="Then I ran out, holding that fish high.",
            scene="lane_night",
            shot="whip_pan",
            action=run("hero", dst="center", src="left", to="cat"),
            actors=["hero", "cat", "zombie"],
            props=["fish"],
            mood="hope",
        ),
        # 26 — cat stimulus: ears up at the fish hand
        Beat(
            say="Miso lifted her head. Her ears went straight up.",
            scene="lane_night",
            action=walk("cat", dst="center", src="left", to="hero"),
            actors=["hero", "cat", "zombie"],
            props=["fish"],
            mood="hope",
        ),
        # 27 — RULE PAYS OFF: she follows the carrying hand
        Beat(
            say="So I walked home slow. And Miso followed me.",
            scene="lane_night",
            action=walk("hero", dst="right", src="left", to="cat"),
            actors=["hero", "cat", "zombie"],
            props=["fish"],
            mood="hope",
        ),
        # 28 — stakes held to the porch: zombie still shuffling closer
        Beat(
            say="The zombie shuffled closer. Miso hissed past my feet.",
            scene="lane_night",
            action=react("cat", "scared"),
            actors=["hero", "cat", "zombie"],
            props=["fish"],
            mood="tense",
        ),
        # 29 — arrival: trailing the fish hand home
        Beat(
            say="Step by step, she trailed my fish home.",
            scene="porch_night",
            action=walk("cat", dst="center", src="prev", to="hero"),
            actors=["hero", "cat", "mom"],
            props=["fish"],
            mood="hope",
        ),
        # 30 — WITNESS: mum sees the whole costly walk
        Beat(
            say="Mum watched from the porch. Then she smiled at us.",
            scene="porch_night",
            action=react("mom", "happy"),
            actors=["hero", "mom", "cat"],
            props=["fish"],
            mood="hope",
        ),
        # 31 — PAYOFF: mum replaces his dinner (hidden kindness)
        Beat(
            say='Mum handed me warm bread. "Eat up, love," she said.',
            scene="porch_night",
            action=handoff("mom", "hero", "bread"),
            actors=["hero", "mom", "cat"],
            props=["bread"],
            mood="hope",
        ),
        # 32 — COST COMPLETES: the fish finally feeds the cat, beside him
        Beat(
            say="Miso got the last fish from me. She ate beside me.",
            scene="porch_night",
            action=drop("hero", "fish"),
            actors=["hero", "mom", "cat"],
            props=["fish"],
            mood="hope",
        ),
        # 33 — NEW NORMAL in the hook's lane (visual callback to Beat 01)
        Beat(
            say="Now stray cats follow when we carry fish.",
            scene="lane_dawn",
            shot="pull_back",
            action=walk("cat", dst="right", src="left", to="hero"),
            actors=["hero", "cat", "girl", "mina-cat"],
            props=["fish"],
            mood="hope",
        ),
        # 34 — LOOP LINE: rule echoed with one thing changed, breathing end
        Beat(
            say="And Miso follows me home for fish every night.",
            scene="lane_dawn",
            action=react("cat", "happy"),
            actors=["hero", "cat"],
            props=["fish"],
            mood="hope",
        ),
    ],
)
