#!/usr/bin/env python3
"""
In This Town, Rain Only Falls on People Carrying Secrets
BeatKit source (frameworkVersion 4). Build:
  python3 scripts/beatkit.py build projects/in-this-town-rain-only-falls-on-people-carrying-secrets/story.py

Story law: Ivo carries his sister Sana's sealed letter to the mill. The sun shines on everyone —
rain falls only on Ivo, dripping off the letter. He hides it in a chest (the chest drips), buries it
under the porch (he still drips), hands it to Baker (Baker is soaked in seconds and hands it back).
The town learns the trick and dumps eleven sealed secrets on him. At the mill he refuses to pass the
bundle off, says his own secret out loud — "I broke your wheel in spring" — and the rain stops the
moment a carried secret is spoken. He returns every letter by name, openly. Sana's stays sealed.
Known BeatKit patch point: rain column + dripping letter FX are patched in anim/build_autokey.py
guidance (see PLAN.md); walk/handoff/react beats are the graybox spine.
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
    talk,
    walk,
)

FILM = BeatFilm(
    title="In This Town, Rain Only Falls on People Carrying Secrets",
    topic="in-this-town",
    premise="Ivo agrees to carry his sister Sana's sealed letter to the mill, but rain falls only on him while everyone else stays dry. Hiding the letter, burying it and handing it off all fail — the rain follows whoever carries a secret. The whole town piles eleven more letters on him until he carries them openly to the mill and finally says his own secret out loud.",
    hook_rule="In this town, rain only falls on people carrying secrets.",
    cost_act="At the mill gate Ivo keeps the whole bundle in his own soaked arms, refuses Sana's reaching hands, kneels in his own rain cloud and says his secret out loud to Bram: I broke your wheel in spring.",
    witness="Bram the miller, Sana, and the market crowd watch the rain stop the moment Ivo speaks — and watch him return every letter by name.",
    payoff="Ivo returns all eleven letters openly, one by one. Sana's own letter he carries back sealed and dry. From now on, nobody in town hands a secret to a carrier — they say it, or carry it themselves.",
    setup_payoff=[
        ("Sana hands Ivo one sealed letter and will not say why", "Her letter is the last one he carries — sealed, spoken about, and dry"),
        ("Rain follows the letter into a chest and under the porch, never the roof", "The town learns the rain follows the carrier, not the hiding place"),
        ("Baker takes the letter, is soaked in seconds, and hands it straight back", "Everyone starts handing Ivo their secrets instead — eleven letters pile up"),
        ("Ivo has never told anyone he broke the mill wheel in spring", "Saying it out loud at the mill gate is what stops the rain"),
    ],
    cast={
        "hero": "itt_hero",
        "girl": "itt_girl",
        "baker": "villager_butcher",
        "farmer": "villager_farmer",
        "cleric": "villager_cleric",
        "golem": "iron_golem",
    },
    scenes={
        "market": SceneSpec("organic_village", sky="day", backdrop_seed=23),
        "home": SceneSpec("house_interior", sky="day", backdrop_seed=8),
        "mill": SceneSpec("smp_spawn", sky="sunset", backdrop_seed=31),
        "dusk": SceneSpec("cavern_village", sky="sunset", backdrop_seed=44),
        "porch": SceneSpec("town_porch", sky="day", backdrop_seed=5),
    },
    beats=[
        Beat(say="In this town, rain only falls on people carrying secrets.", scene="market", shot="three_quarter", action=react("hero", "point", target="girl"), mood="town"),
        Beat(say="The sun was shining on the whole market.", scene="market", shot="wide", action=walk("hero", dst="right", src="prev", to="girl"), actors=["hero", "girl"], mood="town"),
        Beat(say="Everyone was dry. Everyone except me.", scene="porch", shot="low_angle", action=walk("hero", dst="far_right", src="prev", to="girl"), actors=["hero", "girl"], mood="sad"),
        Beat(say="I was carrying one sealed letter.", scene="market", shot="medium", action=pickup("hero", "paper", spot="center"), actors=["hero", "baker"], props=["letter", "paper"], mood="town"),
        Beat(say="Rain dripped off it onto my hands.", scene="market", shot="high_angle", action=react("hero", "point", target="baker"), props=["letter", "paper"], mood="sad"),
        Beat(say="Sana walked beside me. Perfectly dry.", scene="market", shot="three_quarter", action=walk("girl", dst="right", src="prev", to="hero"), actors=["hero", "girl"], props=["letter", "paper"], mood="town"),
        Beat(say="She had given me the letter that morning.", scene="home", shot="wide", action=walk("girl", dst="center", src="prev", to="hero"), actors=["hero", "girl"], props=["letter", "paper"], mood="town"),
        Beat(say="\"Take it to the mill,\" she said.", scene="home", shot="quote_punch", action=react("girl", "point", target="hero"), actors=["hero", "girl"], mood="town"),
        Beat(say="She trusted me not to ask why.", scene="home", shot="closeup", action=walk("hero", dst="far_left", src="prev", to="girl"), actors=["hero", "girl"], props=["letter", "paper"], mood="town"),
        Beat(say="I did not ask. I never ask.", scene="porch", shot="medium", action=walk("hero", dst="far_left", src="prev", to="girl"), actors=["hero", "girl"], mood="sad"),
        Beat(say="That was my mistake. My only mistake.", scene="home", shot="two_shot", action=react("hero", "sad"), actors=["hero", "girl"], mood="sad"),
        Beat(say="At the market edge the rain started.", scene="market", shot="low_angle", action=walk("hero", dst="right", src="prev", to="baker"), actors=["hero", "baker"], mood="tense"),
        Beat(say="Only on me. Only on the letter.", scene="market", shot="medium", action=pickup("hero", "paper", spot="left"), props=["letter", "paper"], mood="tense"),
        Beat(say="I ran under the bakery awning.", scene="porch", shot="high_angle", action=walk("hero", dst="far_right", src="prev", to="baker"), actors=["hero", "baker"], mood="tense"),
        Beat(say="The rain followed. It dripped through the roof.", scene="market", shot="three_quarter", action=walk("hero", dst="far_right", src="prev", to="baker"), actors=["hero", "baker"], props=["letter", "paper"], mood="tense"),
        Beat(say="Baker stared at the wet letter.", scene="market", shot="wide", action=walk("baker", dst="center", src="prev", to="hero"), actors=["hero", "baker"], props=["letter", "paper"], mood="town"),
        Beat(say="Baker saw the seal. He knew whose it was.", scene="market", shot="medium", action=walk("baker", dst="right", src="prev", to="hero"), actors=["hero", "baker"], mood="town"),
        Beat(say="I handed it over.", scene="market", shot="closeup", action=handoff("hero", "baker", item="paper"), actors=["hero", "baker"], props=["letter"], mood="town"),
        Beat(say="In ten seconds Baker was soaked.", scene="porch", shot="medium", action=react("baker", "scared"), mood="sad"),
        Beat(say="He handed it back.", scene="market", shot="closeup", action=handoff("baker", "hero", item="paper"), actors=["hero", "baker"], mood="sad"),
        Beat(say="Until one afternoon I walked it under the porch.", scene="market", shot="medium", action=walk("baker", dst="right", src="prev", to="hero"), actors=["hero", "baker"], props=["letter", "paper"], mood="sad"),
        Beat(say="The rain was never about me.", scene="market", shot="two_shot", action=pickup("hero", "paper", spot="right"), props=["letter", "paper"], mood="reveal"),
        Beat(say="It was about the letter I carried.", scene="market", shot="low_angle", action=react("hero", "point", target="baker"), actors=["hero", "girl"], props=["letter", "paper"], mood="reveal"),
        Beat(say="At home I hid the letter in a chest.", scene="home", shot="medium", action=open_chest("hero"), actors=["hero", "girl"], props=["letter", "chest"], mood="town"),
        Beat(say="Rain dripped through the chest lid all night.", scene="home", shot="high_angle", action=walk("girl", dst="right", src="prev", to="hero"), props=["letter", "chest"], mood="sad"),
        Beat(say="Under the porch was worse.", scene="porch", shot="three_quarter", action=walk("hero", dst="center", src="prev", to="girl"), actors=["hero", "girl"], mood="sad"),
        Beat(say="I stood in sun. The letter stood in rain.", scene="porch", shot="wide", action=pickup("hero", "paper", spot="center"), actors=["hero", "girl"], props=["letter", "paper"], mood="sad"),
        Beat(say="Sana laughed. Then she stopped.", scene="porch", shot="medium", action=walk("girl", dst="right", src="prev", to="hero"), mood="sad"),
        Beat(say="Sana only asked me to carry it to the mill.", scene="porch", shot="closeup", action=walk("girl", dst="far_left", src="prev", to="hero"), actors=["hero", "girl"], mood="sad"),
        Beat(say="So I walked it to the mill.", scene="market", shot="wide", action=walk("hero", dst="right", src="prev", to="farmer"), actors=["hero", "farmer"], mood="town"),
        Beat(say="The whole market watched me drip.", scene="market", shot="medium", action=pickup("hero", "paper", spot="center"), actors=["hero", "farmer"], props=["letter", "paper"], mood="town"),
        Beat(say="Then Farmer Odo stopped me.", scene="porch", shot="two_shot", action=walk("farmer", dst="center", src="prev", to="hero"), actors=["hero", "farmer"], mood="town"),
        Beat(say="Odo asked me to hold his secret too.", scene="market", shot="low_angle", action=walk("farmer", dst="right", src="prev", to="hero"), actors=["hero", "farmer"], props=["letter", "paper"], mood="town"),
        Beat(say="He put a second letter in my arms.", scene="market", shot="medium", action=handoff("farmer", "hero", item="paper"), actors=["hero", "farmer"], props=["letter"], mood="town"),
        Beat(say="Two secrets. Twice the rain. On me.", scene="market", shot="high_angle", action=walk("hero", dst="far_right", src="prev", to="farmer"), props=["letter", "paper"], mood="tense"),
        Beat(say="Cleric Pell hurried over with a third.", scene="porch", shot="three_quarter", action=walk("cleric", dst="right", src="prev", to="hero"), actors=["hero", "cleric"], mood="tense"),
        Beat(say="Pell begged me to carry his past the bakery.", scene="market", shot="wide", action=handoff("cleric", "hero", item="paper"), actors=["hero", "cleric"], props=["letter", "paper"], mood="tense"),
        Beat(say="Eleven letters. Eleven dripping secrets.", scene="market", shot="medium", action=pickup("hero", "paper", spot="left"), actors=["hero", "farmer"], props=["letter", "paper"], mood="tense"),
        Beat(say="That's when I realized it. The rain followed carriers.", scene="porch", shot="reveal_up", action=react("hero", "point", target="farmer"), actors=["hero", "farmer"], mood="reveal"),
        Beat(say="Everyone else stayed perfectly dry.", scene="market", shot="wide", action=walk("hero", dst="far_left", src="prev", to="girl"), actors=["hero", "girl"], props=["letter", "paper"], mood="sad"),
        Beat(say="Sana reached for her letter.", scene="market", shot="closeup", action=react("girl", "reach", target="hero"), actors=["hero", "girl"], props=["letter", "paper"], mood="tense"),
        Beat(say="Sana asked to carry her own letter back.", scene="market", shot="two_shot", action=walk("girl", dst="far_right", src="prev", to="hero"), actors=["hero", "girl"], props=["letter", "paper"], mood="tense"),
        Beat(say="I stepped back. Every letter stayed with me.", scene="porch", shot="low_angle", action=walk("hero", dst="right", src="prev", to="girl"), actors=["hero", "girl"], props=["letter", "paper"], mood="tense"),
        Beat(say="I walked it this far. I would walk it further.", scene="market", shot="medium", action=walk("hero", dst="right", src="prev", to="girl"), actors=["hero", "girl"], props=["letter", "paper"], mood="tense"),
        Beat(say="The dripping never slowed down.", scene="market", shot="high_angle", action=walk("hero", dst="left", src="prev", to="farmer"), actors=["hero", "farmer"], mood="reveal"),
        Beat(say="So at the mill I stopped pretending.", scene="mill", shot="wide", action=walk("hero", dst="right", src="prev", to="farmer"), actors=["hero", "farmer"], mood="hope"),
        Beat(say="I held all eleven letters up high.", scene="mill", shot="medium", action=react("hero", "kneel"), actors=["hero", "farmer"], props=["letter", "paper"], mood="hope"),
        Beat(say="I called Bram by name. Out loud.", scene="mill", shot="two_shot", action=pickup("hero", "paper", spot="center"), actors=["hero", "farmer"], props=["letter", "paper"], mood="hope"),
        Beat(say="Bram came out. The whole town came out.", scene="dusk", shot="wide", action=walk("farmer", dst="center", src="prev", to="hero"), actors=["hero", "farmer"], props=["letter", "paper"], mood="hope"),
        Beat(say="\"I broke your wheel in spring,\" I said.", scene="mill", shot="closeup", action=react("hero", "sad"), mood="reveal"),
        Beat(say="The rain stopped. It stopped mid drip.", scene="mill", shot="crane_dive", action=react("farmer", "point", target="hero"), actors=["hero", "farmer"], mood="reveal", pause=1.3, silence=True),
        Beat(say="Sun came back. Eleven dry letters.", scene="dusk", shot="two_shot", action=react("hero", "happy_tears"), actors=["hero", "farmer"], props=["letter", "paper"], mood="hope"),
        Beat(say="\"I know,\" Bram said. \"It spins again now.\"", scene="mill", shot="quote_punch", action=talk("farmer"), actors=["hero", "farmer"], mood="hope"),
        Beat(say="I handed them back, one by one.", scene="mill", shot="medium", action=handoff("hero", "farmer", item="paper"), actors=["hero", "farmer"], props=["letter"], mood="hope"),
        Beat(say="Odo and Pell took theirs.", scene="mill", shot="high_angle", action=handoff("hero", "cleric", item="paper"), actors=["hero", "cleric"], mood="hope"),
        Beat(say="Sana's letter I carried home again.", scene="dusk", shot="three_quarter", action=walk("hero", dst="left", src="prev", to="girl"), actors=["hero", "girl"], props=["letter", "paper"], mood="hope"),
        Beat(say="Sana said her letter could stay sealed.", scene="mill", shot="wide", action=walk("girl", dst="right", src="prev", to="hero"), actors=["hero", "girl"], props=["letter", "paper"], mood="hope"),
        Beat(say="She asked if I could carry it dry now.", scene="mill", shot="medium", action=walk("girl", dst="left", src="prev", to="hero"), mood="hope"),
        Beat(say="Now nobody hands me their secrets.", scene="dusk", shot="wide", action=walk("hero", dst="right", src="prev", to="baker"), actors=["hero", "baker"], props=["letter", "paper"], mood="hope"),
        Beat(say="They say them, or carry them themselves.", scene="dusk", shot="closeup", action=walk("hero", dst="center", src="prev", to="girl"), actors=["hero", "girl"], props=["letter", "paper"], mood="hope"),
        Beat(say="In this town, only unsaid secrets make rain.", scene="dusk", shot="pull_back", action=walk("hero", dst="right", src="prev", to="girl"), actors=["hero", "girl"], mood="hope"),
    ],
)
