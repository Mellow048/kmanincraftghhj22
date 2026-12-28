#!/usr/bin/env python3
"""
In This Town, Every Potion Heals the Hand That Pours It
BeatKit source (frameworkVersion 4). Build:
  python3 scripts/beatkit.py build projects/in-this-town-every-potion-heals-the-hand-that-pours-it/story.py

Story law: apprentice healer Nico believes a real healer pours FOR patients. Every pour heals Nico
(thumb -> knee -> elbow bandages fall healed while patients stay hurt). At the noon raid his sister
Mina is hurt and cannot pour herself; Master Pell's own try heals Pell's finger. Nico then wedges the
last bottle on a cart plank, lifts Mina's fingers onto its neck, holds only the plank, and steps back
empty-handed — she pours, she heals, Pell witnesses and changes the clinic ritual.
Known BeatKit patch point: `potionThrow` + splash bursts + bottle liquid level are patched in
anim/build_autokey.py guidance (see PLAN.md §4/§5); BeatKit react/handoff beats are the graybox spine.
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
    run,
    drop,
    pickup,
    pickup,
    react,
    ring_bell,
    run,
    stare,
    talk,
    walk,
)

FILM = BeatFilm(
    title="In This Town, Every Potion Heals the Hand That Pours It",
    topic="in-this-town",
    premise="Apprentice healer Nico keeps pouring healing potions on hurt patients, but every pour heals Nico instead — his bandaged thumb, knee and elbow fall off healed while Baker, Odo and his sister Mina stay hurt, until he gives his last bottle to Mina to pour herself.",
    hook_rule="In this town, potions only heal the hand that pours them.",
    cost_act="Nico wedges his last spare bottle on a cart plank, lifts Mina's shaking fingers onto its neck, holds only the plank underneath, and steps back empty-handed — spending the bottle meant for the cracked gate golem while Master Pell watches.",
    witness="Master Pell, whose own bandaged finger heals when he grabs the bottle, and the cracked-arm gate golem both watch Mina pour and heal herself.",
    payoff="Pell hangs the empty bottle by the clinic door and steps back from patients from now on; every patient now holds their own bottle while Nico only holds the plank underneath.",
    setup_payoff=[
        ("Nico's bandaged thumb, knee and elbow each fall off healed while patients stay hurt", "The pattern proves the rule three times before Mina's pour"),
        ("Mina steadies Nico's bottles from underneath at home, fingers never shaking", "Her fingers tip the bottle herself while Nico only holds the plank"),
        ("Master Pell nurses one bandaged finger all morning", "His finger heals when he grabs the neck — the witness feels the proof, then steps back"),
        ("Three pink bottles brewed at dawn, pink level falls with every pour", "The nearly-empty bottle hangs by the clinic door as the new ritual's sign"),
    ],
    cast={
        "hero": "itt_hero",
        "girl": "itt_girl",
        "pell": "villager_cleric",
        "baker": "villager_butcher",
        "odo": "villager_farmer",
        "golem": "iron_golem",
        "creeper": "creeper",
    },
    scenes={
        "clinic": SceneSpec("organic_village", sky="day", backdrop_seed=19),
        "market": SceneSpec("smp_spawn", sky="day", backdrop_seed=27),
        "home": SceneSpec("house_interior", sky="day", backdrop_seed=3),
        "gate": SceneSpec("town_porch", sky="sunset", backdrop_seed=41),
        "cart": SceneSpec("cavern_village", sky="sunset", backdrop_seed=9),
    },
    beats=[
        Beat(say="In this town, potions only heal the hand that pours them, always.", scene="clinic", shot="three_quarter", action=handoff("hero", "baker", item="potion"), props=["potion"], mood="town"),
        Beat(say="Pour one on a friend. But you heal instead.", scene="clinic", shot="two_shot", action=walk("hero", dst="far_left", src="prev", to="baker"), actors=["hero", "baker"], props=["potion"], mood="town"),
        Beat(say="Every single time.", scene="market", shot="low_angle", action=walk("hero", dst="center", src="prev"), actors=["hero"], mood="town"),
        Beat(say="At dawn I brewed three pink bottles.", scene="home", shot="medium", action=pickup("hero", "potion", spot="center"), actors=["hero"], props=["bottle"], mood="town"),
        Beat(say="One for Baker. One for Odo.", scene="home", shot="high_angle", action=handoff("hero", "baker", item="potion"), actors=["hero", "baker"], mood="town"),
        Beat(say="And one spare, if raiders came early.", scene="market", shot="three_quarter", action=pickup("hero", "potion", spot="left"), actors=["hero"], props=["potion"], mood="town"),
        Beat(say="Hammering the clinic sign, I cut my thumb.", scene="clinic", shot="wide", action=walk("hero", dst="right", src="prev"), actors=["hero"], sign="CLINIC", mood="sad"),
        Beat(say="I wrapped it quickly.", scene="clinic", shot="medium", action=pickup("hero", "paper", spot="center"), actors=["hero", "baker"], mood="town"),
        Beat(say="Baker showed me his burned hand.", scene="market", shot="closeup", action=walk("hero", dst="right", src="prev", to="baker"), actors=["baker", "hero"], mood="sad"),
        Beat(say="It shook too hard to pour himself.", scene="clinic", shot="medium", action=stare("baker", "hero", expr="worried"), actors=["baker", "hero"], mood="sad"),
        Beat(say="So I tipped the first bottle for him.", scene="market", shot="two_shot", action=handoff("hero", "baker", item="potion"), actors=["hero", "baker"], props=["bottle"], mood="town"),
        Beat(say="Pink sparkles jumped onto my thumb.", scene="clinic", shot="low_angle", action=pickup("hero", "potion", spot="center"), actors=["hero", "baker"], mood="reveal"),
        Beat(say="My cut closed. His burn stayed.", scene="market", shot="medium", action=stare("baker", "hero", expr="sad"), actors=["baker", "hero"], mood="sad"),
        Beat(say="Odo bumped my knee with his cart.", scene="market", shot="high_angle", action=walk("odo", dst="right", src="prev", to="hero"), actors=["hero", "odo"], mood="sad"),
        Beat(say="So I tipped bottle two. Sparkles healed my knee.", scene="market", shot="three_quarter", action=handoff("hero", "odo", item="potion"), actors=["hero", "odo"], props=["bottle"], mood="town"),
        Beat(say="“Pourer heals. Patient waits.”", scene="clinic", shot="quote_punch", action=react("pell", "point", target="hero"), actors=["pell", "hero"], mood="explain"),
        Beat(say="Master Pell watched me heal. Like it was normal.", scene="clinic", shot="wide", action=walk("pell", dst="right", src="prev", to="hero"), actors=["pell", "hero"], mood="town"),
        Beat(say="Raid days left me stronger every time. Not them.", scene="market", shot="medium", action=walk("pell", dst="center", src="prev", to="hero"), actors=["pell", "hero"], mood="town"),
        Beat(say="The patient just braces and waits. I hated that part.", scene="market", shot="closeup", action=walk("girl", dst="right", src="prev", to="hero"), actors=["girl", "hero"], mood="sad"),
        Beat(say="At home, Mina steadied my bottles. Her fingers never shook. Not once.", scene="home", shot="medium", action=walk("girl", dst="right", src="left", to="hero"), actors=["girl", "hero"], props=["bottle"], mood="hope"),
        Beat(say="Master Pell nursed one bandaged finger.", scene="clinic", shot="two_shot", action=react("pell", "reach"), actors=["pell"], mood="town"),
        Beat(say="He still poured for everyone else.", scene="market", shot="low_angle", action=handoff("pell", "baker", item="potion"), actors=["pell", "baker"], mood="town"),
        Beat(say="Until the noon bell rang across town.", scene="gate", shot="low_angle", action=ring_bell("hero"), actors=["hero"], mood="tense"),
        Beat(say="Raiders rushed in early.", scene="gate", shot="whip_pan", action=run("creeper", dst="right", src="prev"), actors=["creeper", "hero"], mood="tense"),
        Beat(say="A creeper blew the medicine cart apart.", scene="cart", shot="high_angle", action=run("creeper", dst="far_right", src="prev", to="hero"), actors=["creeper", "hero", "golem"], mood="tense"),
        Beat(say="Splinters cut Mina’s leg. I dove clear and scraped my elbow.", scene="cart", shot="three_quarter", action=walk("golem", dst="far_right", src="prev", to="hero"), actors=["hero", "girl"], mood="sad"),
        Beat(say="Mina sat against the broken cart. She tried to stand. Her leg would not hold her.", scene="cart", shot="wide", action=walk("creeper", dst="left", src="prev", to="girl"), actors=["girl"], mood="sad"),
        Beat(say="The golem's arm cracked shielding us.", scene="gate", shot="medium", action=walk("hero", dst="right", src="prev", to="golem"), actors=["hero", "golem"], mood="tense"),
        Beat(say="Mina gripped my spare bottle in the broken cart.", scene="cart", shot="closeup", action=walk("girl", dst="right", src="prev", to="hero"), actors=["girl", "hero"], props=["bottle"], mood="sad"),
        Beat(say="Her shaking fingers spilled pink drops onto the dirt.", scene="cart", shot="medium", action=drop("girl", "potion"), actors=["girl"], props=["potion"], mood="sad"),
        Beat(say="“I can’t pour it, Nico.”", scene="cart", shot="quote_punch", action=react("girl", "sad"), actors=["girl", "hero"], mood="sad"),
        Beat(say="I took it back from her hands.", scene="gate", shot="two_shot", action=react("hero", "reach", target="girl"), actors=["hero", "girl"], mood="sad"),
        Beat(say="“I will pour it better,” I said.", scene="gate", shot="quote_punch", action=react("hero", "point", target="girl"), actors=["hero", "girl"], mood="tense"),
        Beat(say="I poured slowly over Mina’s cut.", scene="gate", shot="medium", action=pickup("hero", "potion", spot="center"), actors=["hero", "girl"], props=["potion"], mood="tense"),
        Beat(say="Pink sparkles burst on my elbow bandage. The bandage fell off.", scene="cart", shot="high_angle", action=walk("hero", dst="far_right", src="prev", to="girl"), actors=["hero"], mood="reveal"),
        Beat(say="Mina stayed down.", scene="cart", shot="three_quarter", action=stare("hero", "girl", expr="sad"), actors=["hero", "girl"], mood="sad"),
        Beat(say="That's when I realized it. Fingers on the bottle were the rule.", scene="cart", shot="wide", action=react("hero", "point", target="girl"), actors=["hero", "girl"], props=["bottle"], mood="reveal", pause=1.3, silence=True),
        Beat(say="Not someone keeping her steady.", scene="gate", shot="medium", action=walk("hero", dst="center", src="prev", to="girl"), actors=["hero", "girl"], mood="hope"),
        Beat(say="Mina steadies bottles at home every morning. But pain shook her now.", scene="cart", shot="closeup", action=walk("hero", dst="far_right", src="prev", to="girl"), actors=["girl", "hero"], props=["bottle"], mood="sad"),
        Beat(say="She could still tip it herself. If I never touched the neck.", scene="gate", shot="medium", action=walk("hero", dst="far_left", src="prev", to="girl"), actors=["hero", "girl"], mood="hope", pause=0.8, silence=True),
        Beat(say="Master Pell took hold of the bottle neck anyway.", scene="gate", shot="whip_pan", action=pickup("pell", "potion", spot="center"), actors=["pell", "hero", "girl"], props=["bottle"], mood="tense"),
        Beat(say="His bandaged finger steadied my hand. He tipped it over Mina’s leg.", scene="cart", shot="two_shot", action=react("pell", "present", target="girl"), actors=["pell", "girl", "hero"], mood="tense"),
        Beat(say="Sparkles healed his finger instead. His bandage fell off too.", scene="cart", shot="low_angle", action=walk("hero", dst="far_right", src="prev", to="girl"), actors=["pell"], mood="reveal"),
        Beat(say="Mina’s leg still shook.", scene="gate", shot="medium", action=walk("hero", dst="center", src="prev", to="girl"), actors=["hero", "girl"], mood="sad"),
        Beat(say="Master Pell stared at his healed hand.", scene="gate", shot="high_angle", action=stare("pell", "girl"), actors=["pell", "girl"], mood="hope"),
        Beat(say="Then he stepped back too.", scene="cart", shot="three_quarter", action=walk("pell", dst="left", src="prev"), actors=["pell"], mood="hope"),
        Beat(say="I wedged the bottle upright on a cart plank.", scene="cart", shot="wide", action=pickup("hero", "potion", spot="center"), actors=["hero", "girl"], props=["bottle"], mood="hope"),
        Beat(say="I lifted Mina’s shaking fingers onto its neck.", scene="gate", shot="medium", action=pickup("hero", "potion", spot="center"), actors=["hero", "girl"], mood="hope"),
        Beat(say="Only wood touched my fingers. Nothing else.", scene="cart", shot="two_shot", action=walk("hero", dst="far_right", src="prev", to="girl"), actors=["hero", "girl"], mood="hope"),
        Beat(say="I stepped back and watched her, empty.", scene="gate", shot="medium", action=walk("hero", dst="far_left", src="prev", to="girl"), actors=["hero", "girl"], mood="hope", pause=0.8, silence=True),
        Beat(say="Mina tipped it herself. Pink sparkles poured over her cut.", scene="cart", shot="two_shot", action=pickup("girl", "potion", spot="center"), actors=["girl", "hero"], props=["potion"], mood="reveal"),
        Beat(say="The skin closed, inch by inch. She stood up on both feet.", scene="cart", shot="low_angle", action=react("girl", "happy"), actors=["girl"], mood="hope"),
        Beat(say="The bottle was nearly empty.", scene="gate", shot="medium", action=stare("hero", "girl", expr="sad"), actors=["hero", "girl"], props=["bottle"], mood="sad"),
        Beat(say="Then Mina tore her old bandage. She tied it around the golem’s cracked arm.", scene="gate", shot="high_angle", action=react("girl", "reach", target="golem"), actors=["girl", "golem"], mood="hope"),
        Beat(say="The golem watched us with that sling on.", scene="gate", shot="three_quarter", action=walk("hero", dst="center", src="prev", to="golem"), actors=["golem", "hero", "girl"], mood="hope"),
        Beat(say="Master Pell hung the empty bottle by the clinic door.", scene="gate", shot="wide", action=react("pell", "present", target="hero"), actors=["pell", "hero"], props=["bottle"], mood="hope"),
        Beat(say="The next patient held their own bottle.", scene="cart", shot="medium", action=walk("pell", dst="left", src="prev"), actors=["pell", "baker"], props=["bottle"], mood="hope"),
        Beat(say="No speeches. No cheering.", scene="cart", shot="closeup", action=react("hero", "shrug"), actors=["hero", "girl"], mood="hope"),
        Beat(say="Just Mina walking home beside me. Her leg never shook.", scene="gate", shot="medium", action=walk("girl", dst="far_right", src="prev", to="hero"), actors=["girl", "hero"], mood="hope"),
        Beat(say="Next morning, someone knocked. Holding a bottle.", scene="clinic", shot="closeup", action=walk("hero", dst="far_right", src="prev", to="girl"), actors=["hero", "girl"], props=["bottle"], mood="hope"),
        Beat(say="Now every patient holds their own bottle. I only hold the plank underneath.", scene="clinic", shot="medium", action=pickup("hero", "potion", spot="center"), actors=["baker", "hero", "girl", "pell"], props=["bottle"], mood="hope"),
        Beat(say="And Pell never touched a bottle again.", scene="clinic", shot="two_shot", action=walk("hero", dst="left", src="prev", to="pell"), actors=["pell", "hero"], props=["bottle"], mood="hope"),
        Beat(say="In this town, potions only heal the hand that pours.", scene="clinic", shot="pull_back", action=handoff("hero", "girl", item="potion"), actors=["hero", "girl"], props=["potion"], mood="hope", pause=1.6, silence=True),
    ],
)
