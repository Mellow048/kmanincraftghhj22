#!/usr/bin/env python3
"""
In This Town, Cracked Golems Only Heal With Iron
Built cleanly with BeatKit v4 (`story.py`).

Rule (real MC mechanic): iron golems are repaired by feeding them iron.
Wording gap: iron mends golems — the rule never says the iron has to be
an ingot from a forge. The costly act is feeding the golem the hero's
one prized iron sword (planted in the chest at home, beat 11) before
dark, while a zombie shambles into the square.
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
    defend,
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
    title="In This Town, Cracked Golems Only Heal With Iron",
    topic="in-this-town",
    premise="A kid whose village golem lies cracked and slumped in the square after stopping a zombie attack tries pushing its arm and feeding it bread (both fail); as dark falls he realizes the blacksmith's rule — iron mends golems — never said the iron had to be an ingot, so he feeds the golem his father's one iron sword, and the healed golem rises to smash the square safe again.",
    hook_rule="In this town, cracked golems only heal with iron.",
    cost_act="With dark falling and a zombie shambles into the square, the hero knelt by the cracked golem, held his father's iron sword to its chest, and let the golem eat the iron — then the healed golem rose and smashed its arm down, and the zombie ran.",
    witness="The blacksmith, who has watched the square all evening, sees the golem whole again at dawn and presses a new warm iron sword into the hero's hands.",
    payoff="The rule never said the iron had to come from a forge: a sword is iron too. The golem walks the lane whole every morning now, and the hero's own sword rides new at his side — earned, witnessed, and proportionate.",
    setup_payoff=[
        ("Last night zombies attacked; our golem stopped them and cracked", "The healed golem rises at dark and smashes the square safe again"),
        ("Blacksmith: 'Iron mends golems, kid. Nothing else works.'", "The hero realizes any iron counts — he feeds the golem his iron sword"),
        ("Father's sword sleeps in the chest; Mum: 'That sword was your father's, love'", "He gives it anyway; at dawn the blacksmith forges him a new one"),
        ("Every morning the golem walked the lane on guard", "Now our golem walks whole every morning — healed by my iron"),
    ],
    cast={
        "hero": "itt_hero",
        "mom": "itt_mom",
        "smith": "villager_blacksmith",
        "farmer": "villager_farmer",
        "golem": "iron_golem",
        "golem-cracked": "golem_crack_high",
        "zombie": "zombie",
    },
    scenes={
        "square_day": SceneSpec("organic_village", sky="day", backdrop_seed=31),
        "square_dusk": SceneSpec("organic_village", sky="sunset", backdrop_seed=31),
        "square_night": SceneSpec("organic_village", sky="night", backdrop_seed=31),
        "home_dusk": SceneSpec("house_interior", sky="sunset", backdrop_seed=19),
        "porch_night": SceneSpec("town_porch", sky="night", backdrop_seed=47),
        "porch_dawn": SceneSpec("town_porch", sky="sunset", backdrop_seed=47),
        "lane_dawn": SceneSpec("organic_village", sky="sunset", backdrop_seed=37),
        "square_dawn": SceneSpec("organic_village", sky="sunset", backdrop_seed=31),
        "porch_dusk": SceneSpec("town_porch", sky="sunset", backdrop_seed=47),
    },
    beats=[
        # 01 — HOOK: cracked golem slumped in the sunny square, hero kneeling by its chest
        Beat(
            say="In this town, cracked golems only heal with iron.",
            scene="square_day",
            shot="crane_dive",
            action=stare("hero", "golem-cracked", expr="worried"),
            actors=["hero", "golem-cracked", "farmer"],
            mood="town",
        ),
        # 02 — SETUP: how the golem got cracked (it saved the square last night)
        Beat(
            say="Last night, monsters attacked our square. Our golem stopped them.",
            scene="square_day",
            action=walk("hero", dst="center", src="left", to="golem-cracked"),
            actors=["hero", "golem-cracked", "smith"],
            mood="town",
        ),
        # 03 — BUT pivot: the cost of last night is visible this morning
        Beat(
            say="But by morning, cracks split him like dry mud.",
            scene="square_day",
            action=walk("hero", dst="left", src="center"),
            actors=["hero", "golem-cracked"],
            mood="town",
        ),
        # 04 — TRY 1 fails: pushing the golem's arm (too heavy, he is a kid)
        Beat(
            say="So I pushed his heavy arm. It did not move one inch.",
            scene="square_dusk",
            action=walk("hero", dst="center", src="left", to="golem-cracked"),
            actors=["hero", "golem-cracked"],
            mood="tense",
        ),
        # 05 — TRY 2 fails: bread (golems do not eat food)
        Beat(
            say="Then I offered him bread. Golems do not eat bread.",
            scene="square_dusk",
            action=pickup("hero", "bread", at="bread"),
            actors=["hero", "golem-cracked"],
            props=["bread"],
            mood="tense",
        ),
        # 06 — CLOCK: dark is coming, and dark brings zombies
        Beat(
            say="The light slipped by. Dark would bring more of them.",
            scene="porch_dusk",
            action=walk("hero", dst="right", src="left"),
            actors=["hero", "golem-cracked"],
            mood="tense",
        ),
        # 07 — QUOTED INTERRUPT #1: the blacksmith states the rule (ingots implied)
        Beat(
            say='"Iron mends golems, kid. Nothing else works."',
            scene="square_dusk",
            shot="quote_punch",
            action=talk("smith", to="hero"),
            actors=["hero", "smith", "golem-cracked"],
            mood="tense",
        ),
        # 08 — SEED: the forge ingots are the obvious (wrong) answer
        Beat(
            say="I thought of the ingots shining at his forge, waiting for the blacksmith's hammer.",
            scene="square_dusk",
            action=stare("hero", "smith"),
            actors=["hero", "smith", "golem-cracked"],
            mood="tense",
        ),
        # 09 — CLOCK tightens: sunset
        Beat(
            say="Until one evening, the sun sank over the square.",
            scene="square_dusk",
            action=walk("smith", dst="center", src="left", to="hero"),
            actors=["hero", "smith", "golem-cracked"],
            mood="tense",
        ),
        # 10 — TRAVEL BRIDGE: run home for his own iron
        Beat(
            say="So I ran home through the dimming lane.",
            scene="square_dusk",
            shot="whip_pan",
            action=run("hero", dst="right", src="left"),
            actors=["hero"],
            mood="tense",
        ),
        # 11 — PLANT: the one prized iron thing at home — father's sword in the chest
        Beat(
            say="At home, my father's sword slept in the chest.",
            scene="home_dusk",
            action=open_chest("hero"),
            actors=["hero", "mom"],
            props=["sword", "chest"],
            mood="tense",
        ),
        # 12 — QUOTED INTERRUPT #2: mum names the cost
        Beat(
            say='"That sword was your father\'s, love," Mum whispered.',
            scene="home_dusk",
            action=talk("mom", to="hero"),
            actors=["hero", "mom"],
            props=["sword"],
            mood="tense",
        ),
        # 13 — CONTACT on the word: he takes the sword
        Beat(
            say="I lifted my iron sword out. It felt heavy.",
            scene="home_dusk",
            action=pickup("hero", "sword", at="sword"),
            actors=["hero", "mom"],
            props=["sword"],
            mood="tense",
        ),
        # 14 — COST NAMED: one sword / one golem / one dark
        Beat(
            say="One sword. One rescue. One dark coming.",
            scene="home_dusk",
            action=stare("hero", "mom", expr="worried"),
            actors=["hero", "mom"],
            props=["sword"],
            mood="sad",
        ),
        # 15 — TRAVEL BACK: run to the square carrying the sword high
        Beat(
            say="I ran back to the square, sword held high.",
            scene="square_dusk",
            shot="whip_pan",
            action=run("hero", dst="center", src="left", to="golem-cracked"),
            actors=["hero", "golem-cracked"],
            props=["sword"],
            mood="tense",
        ),
        # 16 — ARRIVAL at the cracked chest, night falling
        Beat(
            say="I stopped beside his cracked side.",
            scene="square_dusk",
            action=walk("hero", dst="center", src="left", to="golem-cracked"),
            actors=["hero", "golem-cracked"],
            mood="tense",
        ),
        # 17 — THE IDEA (~55%): iron is iron — a sword counts
        Beat(
            say="The dark pressed close around the square.",
            scene="square_dusk",
            action=react("hero", "worried"),
            actors=["hero", "golem-cracked"],
            mood="tense",
        ),
        # 18 — COSTLY ACT: he feeds the golem his father's iron sword
        Beat(
            say="That's when I realized — iron is iron. He ate it.",
            scene="square_dusk",
            action=react("golem-cracked", "eat"),
            actors=["hero", "golem-cracked"],
            mood="reveal",
        ),
        # 19 — EARNED SILENCE: night falls, nothing happens — yet
        Beat(
            say="Nothing happened. Nothing at all.",
            scene="square_night",
            action=react("hero", "kneel"),
            actors=["hero", "golem-cracked", "smith"],
            mood="sad",
            pause=1.3,
            silence=True,
        ),
        # 20 — MORPH/RISE: cracks closed (heal cause shown at 18), golem sits up whole
        Beat(
            say="Then his cracks closed. He sat up.",
            scene="square_night",
            action=react("golem", "sit"),
            actors=["hero", "golem", "smith"],
            mood="hope",
        ),
        # 21 — WITNESS at the porch: mum sees him rise whole
        Beat(
            say="Mum ran out to the porch. She smiled up at him.",
            scene="porch_night",
            action=run("mom", dst="center", src="left", to="golem", expr="happy"),
            actors=["mom", "hero", "golem"],
            mood="hope",
        ),
        # 22 — STANDS TALL over the square
        Beat(
            say="He stood tall over the square.",
            scene="square_night",
            action=walk("golem", dst="center", src="left"),
            actors=["hero", "golem", "smith"],
            mood="hope",
        ),
        # 23 — ESCALATION at the worst second: a zombie shambles in
        Beat(
            say="Then a zombie shambled into the dark square.",
            scene="square_night",
            shot="low_angle",
            action=walk("zombie", dst="center", src="left", expr="worried"),
            actors=["hero", "golem", "zombie"],
            mood="tense",
        ),
        # 24 — GUARDIAN ACT: the healed golem smashes its arm down and the square is safe
        Beat(
            say="Our golem smashed one heavy arm down.",
            scene="square_night",
            action=defend("golem", ["zombie"]),
            actors=["hero", "golem", "zombie"],
            mood="hope",
        ),
        # 25 — zombie flees the healed guardian
        Beat(
            say="The zombie froze. Then it ran.",
            scene="square_night",
            action=run("zombie", dst="right", src="prev", expr="scared"),
            actors=["hero", "golem", "zombie"],
            mood="hope",
        ),
        # 26 — NEW NORMAL begins: guarded square that night
        Beat(
            say="That night, he guarded our square. No monster came close.",
            scene="porch_night",
            action=walk("golem", dst="right", src="left"),
            actors=["golem", "hero"],
            mood="hope",
        ),
        # 27 — DAWN: the blacksmith comes at first light (he saw the golem whole)
        Beat(
            say="Next morning, the blacksmith found me waiting outside.",
            scene="porch_dawn",
            action=walk("smith", dst="center", src="left", to="hero"),
            actors=["hero", "smith", "golem"],
            mood="hope",
        ),
        # 28 — QUOTED INTERRUPT #3 + PAYOFF HANDOFF: a new sword, earned and witnessed
        Beat(
            say='"You fed a golem your sword," he said. "Take this one."',
            scene="porch_dawn",
            shot="quote_punch",
            action=handoff("smith", "hero", "sword"),
            actors=["hero", "smith", "golem"],
            props=["sword"],
            mood="hope",
        ),
        # 29 — the gift is real and warm
        Beat(
            say="A new iron sword, warm from the forge.",
            scene="porch_dawn",
            shot="medium",
            action=react("hero", "happy"),
            actors=["hero", "smith", "golem"],
            props=["sword"],
            mood="hope",
        ),
        # 30 — the healed golem comes down the lane whole
        Beat(
            say="Then our golem came down the lane, whole at last.",
            scene="porch_dawn",
            action=walk("golem", dst="center", src="left", to="hero"),
            actors=["hero", "golem", "smith"],
            mood="hope",
        ),
        # 31 — NEW NORMAL in the dawn lane (callback to the hook's square)
        Beat(
            say="Now our golem walks the lane whole every morning.",
            scene="lane_dawn",
            shot="pull_back",
            action=walk("golem", dst="center", src="left", to="hero"),
            actors=["hero", "golem", "farmer"],
            mood="hope",
        ),
        # 32 — town response follows witnessed proof (no unprompted cheer line)
        Beat(
            say="Villagers smile at us in the morning sun.",
            scene="lane_dawn",
            action=react("farmer", "happy"),
            actors=["hero", "golem", "farmer"],
            mood="hope",
        ),
        # 33 — the blacksmith's daily wave: community change with a cause
        Beat(
            say="The blacksmith waves when we pass his forge.",
            scene="lane_dawn",
            action=react("smith", "wave"),
            actors=["hero", "golem", "smith"],
            mood="hope",
        ),
        # 34 — whole again, guarding
        Beat(
            say="Cracked no more. Whole again. Guarding us every night.",
            scene="square_dawn",
            action=stare("hero", "golem"),
            actors=["hero", "golem"],
            mood="hope",
        ),
        # 35 — LOOP LINE: rule echoed with one thing changed, breathing end
        Beat(
            say="And our golem walks whole — healed by my iron.",
            scene="square_dawn",
            shot="medium",
            action=walk("hero", dst="center", src="left", to="golem"),
            actors=["hero", "golem"],
            mood="hope",
        ),
    ],
)
