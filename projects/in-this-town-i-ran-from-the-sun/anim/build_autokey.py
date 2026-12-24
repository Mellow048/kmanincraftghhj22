#!/usr/bin/env python3
"""42-shot reworked choreography for `in-this-town-i-ran-from-the-sun`.

Story beats match the creator's exact outline:
  01-04 : Vampire makeup conflict, drawing daytime on paper at bedroom desk, falling asleep.
  05-08 : Morning door slips loose while Mom sleeps -> peeks at busy villagers & Iron Golem outside.
  09-11 : Steps into sunlight -> sun burns leg -> bolts to kitchen sink tap water -> peeks outside.
  12-18 : Puts on wide Sun Hat -> hops shade-to-shade -> Wandering Trader & 2 Llamas -> gets 1st poppy -> desk sleep.
  19-28 : Wakes at night (Mom reading books at kitchen table) -> empty plaza -> shifts to Bat flying over roofs ->
          spots Pillagers in dark trees -> dives to Golem (swings, freezes mid-air when turned back) -> gets 2nd poppy.
  29-32 : Mom bursts in screaming 'Help me!' -> Cracked Golem w/ stuck arrows in back & head ->
          Bat flies w/ iron ingot dropping to heal him -> Golem hurls angry Pillagers out of town.
  33-38 : Dawn sun rises -> skin itches & burns -> Kid collapses -> Golem panics offering poppy ->
          Mom drags Kid & burns until blacking out -> Golem scoops BOTH up into cool shelter.
  39-42 : Next morning crack door open -> every villager setting up colorful sun umbrellas across town ->
          Mom & Kid walk freely in daytime shade -> 3rd poppy -> behind shot w/ joyful crowd -> fade to black.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from filmkit import Film  # noqa: E402

CAST = {
    "kid": {"mob": "villager", "baby": True, "vampire": True, "overlays": ["type/taiga"], "h": 0.95},
    "bat": {"mob": "bat", "h": 0.9},
    "mum": {"mob": "villager", "vampire": True, "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "golem": {"mob": "iron_golem", "h": 2.7},
    "golem-hurt": {"mob": "iron_golem", "variant": "entity/iron_golem/iron_golem_crackiness_high", "h": 2.7},
    "trader": {"mob": "wandering_trader", "h": 1.95},
    "llama1": {"mob": "trader_llama", "variant": "entity/llama/creamy", "h": 1.87},
    "llama2": {"mob": "trader_llama", "variant": "entity/llama/brown", "h": 1.87},
    "vk1": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "vk2": {"mob": "villager", "overlays": ["type/savanna", "profession/butcher"], "h": 1.95},
    "vk3": {"mob": "villager", "baby": True, "overlays": ["type/desert"], "h": 0.95},
    "vk4": {"mob": "villager", "baby": True, "overlays": ["type/savanna"], "h": 0.95},
    "p1": {"mob": "pillager", "h": 1.95},
    "p2": {"mob": "pillager", "h": 1.95},
    "p3": {"mob": "vindicator", "h": 1.95},
}

H = "house-int"
VDAY = "village-day"
VNIGHT = "village-night"
VDAWN = "village-dawn"
VUMB = "village-umbrellas"


def build(proj_dir: Path) -> None:
    f = Film(proj_dir.name, CAST, default_set=VDAY, sets=[H, VDAY, VNIGHT, VDAWN, VUMB])

    # Interior props aligned with spacious 33x22x8 `house-int`
    PAPER_DESK = {"id": "paper-draw", "item": "paper", "at": [-11.7, 1.03, -11.6], "facing": 0, "scale": 0.7}
    BOOK_KITCHEN = {"id": "kitchen-book", "item": "book", "at": [8.2, 1.03, 9.0], "facing": 25, "scale": 0.75}
    POPPY_DESK1 = {"id": "poppy-d1", "item": "poppy", "at": [-11.1, 1.03, -11.6], "facing": 0, "scale": 0.7}
    POPPY_DESK2 = {"id": "poppy-d2", "item": "poppy", "at": [-10.5, 1.03, -11.6], "facing": 0, "scale": 0.7}

    # =========================================================================
    # BEAT 1 (house-int): Makeup conflict, drawing daytime on paper, sleep
    # =========================================================================
    # 01 HOOK: Mom smears brown makeup over Kid's pale skin in living hall
    f.place("kid", [-0.8, 0.0, -2.0], facing=-85, look="mum", set_name=H)
    f.place("mum", [0.7, 0.0, -2.0], facing=85, look="kid", set_name=H)
    f.shot("01", set_name=H, scene=True, subject="two:kid,mum", shot="two_shot", fit=False,
        card="HOOK: Mom smears brown concealer makeup over pale Vampire Kid who hates it",
        figs={
            "kid": {"at": [-0.8, 0.0, -2.0], "facing": -85, "look": "mum"},
            "mum": {"at": [0.7, 0.0, -2.0], "facing": 85, "look": "kid"},
        },
        acts={
            "mum": [{"kind": "careTap", "f": "@smears", "target": [-0.8, 0.78, -2.0], "len": 28},
                    {"kind": "nod", "f": 4, "len": 22}],
            "kid": [{"kind": "headShake", "f": "@makeup", "len": 24},
                    {"kind": "expr", "f": "@makeup", "expr": "worried"}],
        },
        raw={"makeupTints": {"kid": [[0, 0.0], ["@makeup", 1.0]], "mum": [[0, 1.0]]}},
        cam=dict(fov=52, fov_to=46, elevation=7, elevation_to=4, azimuth=16, azimuth_to=-8))

    # 02 Cut to Kid looking toward front window fearing villagers & Golem find out
    f.shot("02", set_name=H, cut=True, subject="kid", shot="three_quarter", fit=False,
        card="Kid turns to front floor-to-ceiling patio glass glaring nervously outside",
        figs={
            "kid": f.walk("kid", [-4.6, 0.0, 7.2], frames=52, set_name=H, look=[-4.0, 1.5, 15.0], facing=25),
            "mum": {"at": [0.7, 0.0, -2.0], "facing": 25, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "doubleTake", "f": "@Iron", "len": 22},
                    {"kind": "expr", "f": "@vampires", "expr": "shock"}],
            "mum": [{"kind": "talk", "f": 4, "len": 32}],
        },
        raw={"makeupTints": {"kid": [[0, 1.0], [18, 0.2]], "mum": [[0, 1.0]]}},
        cam=dict(fov=46, fov_to=40, elevation=7, elevation_to=4, azimuth=38, azimuth_to=18))

    # 03 Hated fake skin, drew bright daytime on paper at bedroom table (`-153` faces NE toward desk `[-11.7,-11.6]`)
    f.place("kid", [-12.4, 0.0, -10.2], facing=-153, look=[-11.7, 1.03, -11.6], set_name=H, cut=True)
    f.shot("03", set_name=H, scene=True, subject="kid", shot="three_quarter", fit=False,
        card="Kid wipes makeup off at bedroom desk, drawing bright daytime on paper",
        figs={
            "kid": {"at": [-12.4, 0.0, -10.2], "facing": -153, "look": [-11.7, 1.03, -11.6]},
        },
        props=[PAPER_DESK],
        acts={
            "kid": [{"kind": "wipeBrow", "f": "@skin", "len": 20},
                    {"kind": "tap", "f": "@paper", "target": [-11.7, 1.05, -11.6], "n": 3, "every": 10},
                    {"kind": "expr", "f": "@bright", "expr": "happy"}],
        },
        raw={"makeupTints": {"kid": [[0, 0.0]]}},
        cam=dict(fov=58, fov_to=50, elevation=13, elevation_to=9, azimuth=28, azimuth_to=12))

    # 04 Stared at drawing until eyelids dropped (subject="kid" + wide fov keeps Kid centered & PAPER_DESK inside frame!)
    f.shot("04", set_name=H, subject="kid", shot="wide", fit=False,
        card="Kid grows drowsy at bedroom desk, eyelids dropping shut into sleep",
        figs={
            "kid": {"at": [-12.3, 0.0, -10.2], "facing": -153, "look": [-11.8, 0.8, -11.6]},
        },
        props=[PAPER_DESK],
        acts={
            "kid": [{"kind": "headDrop", "f": "@eyelids", "len": 35},
                    {"kind": "sit", "f": "@asleep", "ein": 14, "len": 40},
                    {"kind": "expr", "f": "@eyelids", "expr": "sad"}],
        },
        raw={"eyelids": [[0, 0.0], ["@eyelids", 0.38], ["end", 0.64]]},
        cam=dict(fov=62, fov_to=54, elevation=13, elevation_to=9, azimuth=26, azimuth_to=12))

    # =========================================================================
    # BEAT 2 (house-int): Door slips loose while Mom sleeps, peeking outside
    # =========================================================================
    # 05 Morning door `[0, 0..1, 10]` slips open a crack while Mom sleeps in her room
    f.place("kid", [-1.8, 0.0, 5.2], facing=-18, look=[0.0, 1.2, 10.0], set_name=H, cut=True)
    f.place("mum", [8.5, 0.0, -6.5], facing=-120, look=[10.5, 0.4, -8.5], set_name=H, cut=True)
    f.shot("05", set_name=H, scene=True, subject=f.point([-0.6, 1.0, 8.2], h=2.0, facing=180), shot="wide", fit=False,
        card="Front door slips open a crack revealing morning light while Mom stays asleep",
        figs={
            "kid": {"at": [-1.8, 0.0, 5.2], "facing": -18, "look": [0.0, 1.2, 10.0]},
            "mum": {"at": [8.5, 0.0, -6.5], "facing": -120},
        },
        props=[PAPER_DESK],
        acts={
            "kid": [{"kind": "doubleTake", "f": "@door", "len": 24},
                    {"kind": "expr", "f": "@door", "expr": "shock"}],
            "mum": [{"kind": "headDrop", "f": 0, "len": 80}],
        },
        raw={
            "eyelids": [[0, 0.7], [14, 0.0]],
            "doors": [{"at": [0, 0, 10], "hinge": "-x", "opens": "-z", "open": [[0, 0.05], ["@slipped", 0.42], ["end", 0.45]]}],
            "makeupTints": {"mum": [[0, 1.0]]},
        },
        cam=dict(fov=52, fov_to=46, elevation=9, elevation_to=6, azimuth=18, azimuth_to=-10))

    # 06 (Sub-shots) Pure E-W framing glancing at sleeping Mom beside her bed -> cut -> tiptoes across hall toward open door
    f.place("kid", [5.0, 0.0, -6.5], facing=-90, look="mum", set_name=H, cut=True)
    f.shot("06", set_name=H, cut=True, subject="two:kid,mum", shot="two_shot", fit=False,
        card="Kid glances nervously toward Mom asleep in her room, then creeps toward cracked front door",
        figs={
            "kid": {"at": [5.0, 0.0, -6.5], "facing": -90, "look": "mum",
                    "keys": [{"f": 0, "at": [5.0, 0.0, -6.5], "facing": -90, "look": "mum"},
                             {"f": "@across", "at": [4.2, 0.0, -6.0], "facing": -22, "look": [0.0, 1.2, 10.0]},
                             {"f": "end", "at": [0.2, 0.0, 7.0], "facing": -15, "look": [0.0, 1.2, 10.0]}]},
            "mum": {"at": "prev", "facing": -120},
        },
        props=[PAPER_DESK],
        acts={
            "kid": [{"kind": "headDrop", "f": 4, "len": 24},
                    {"kind": "doubleTake", "f": "@bed", "len": 16}],
            "mum": [{"kind": "headDrop", "f": 0, "len": 80}],
        },
        raw={
            "doors": [{"at": [0, 0, 10], "hinge": "-x", "opens": "-z", "open": [[0, 0.45]]}],
            "makeupTints": {"mum": [[0, 1.0]]},
        },
        sub_shots=[
            {"shot": "two_shot", "subject": "two:kid,mum", "start": 0, "end": "@across", "azimuth": -8, "azimuthTo": 8, "elevation": 8, "fov": 58, "headroom": 0.30},
            {"shot": "medium", "move": "cut", "subject": "kid", "start": "@across", "end": "end", "azimuth": -108, "azimuthTo": -92, "elevation": 8, "fov": 50},
        ])

    # 07 Sunlit courtyard right outside cottage door: Villagers talking & huge white Iron Golem!
    f.place("kid", [0.0, 0.0, 9.2], facing=0, look=[0.8, 1.6, 15.0], set_name=H, cut=True)
    f.place("golem", [2.2, 0.0, 15.0], facing=85, set_name=H, cut=True)
    f.place("vk1", [-2.2, 0.0, 15.0], facing=-80, look="vk2", set_name=H, cut=True)
    f.place("vk2", [-0.3, 0.0, 15.8], facing=95, look="vk1", set_name=H, cut=True)
    f.shot("07", set_name=H, scene=True, subject="two:vk1,golem", shot="wide", fit=False,
        card="Outside cottage front door: villagers chatting beside patrolling giant white Iron Golem",
        figs={
            "kid": {"at": [0.0, 0.0, 9.2], "facing": 0, "look": [0.8, 1.6, 15.0]},
            "golem": f.walk("golem", [0.6, 0.0, 15.0], frames=68, set_name=H, facing=85),
            "vk1": {"at": [-2.2, 0.0, 15.0], "facing": -70, "look": "vk2"},
            "vk2": {"at": [-0.3, 0.0, 15.8], "facing": 95, "look": "vk1"},
        },
        acts={
            "vk1": [{"kind": "talk", "f": 0, "len": 60}, {"kind": "nod", "f": 10, "len": 25}],
            "vk2": [{"kind": "talk", "f": 12, "len": 50}, {"kind": "nod", "f": 4, "len": 25}],
            "golem": [{"kind": "nod", "f": 8, "len": 30}],
            "kid": [{"kind": "expr", "f": 8, "expr": "happy"}],
        },
        raw={
            "sunDisc": {"size": 1.0},
            "doors": [{"at": [0, 0, 10], "hinge": "-x", "opens": "-z", "open": [[0, 0.65]]}],
        },
        cam=dict(fov=52, fov_to=46, elevation=9, elevation_to=6, azimuth=16, azimuth_to=-10))

    # 08 Didn't look scary — forgot makeup reaching for glowing open door! (Side profile shows Kid + Door)
    f.place("kid", [-0.5, 0.0, 6.2], facing=-8, look=[0.0, 1.1, 10.0], set_name=H, cut=True)
    f.shot("08", set_name=H, scene=True, subject="kid", shot="three_quarter", fit=False,
        card="Excited Vampire Kid (no makeup!) reaches out toward front door ready to run outside",
        figs={
            "kid": f.walk("kid", [-0.2, 0.0, 7.8], frames=32, set_name=H, look=[0.0, 1.1, 10.0], facing=-8),
        },
        acts={
            "kid": [{"kind": "bounce", "f": 6, "n": 2, "every": 14, "hop": 0.22},
                    {"kind": "reach", "f": "@door", "target": [0.0, 1.0, 10.0], "len": 25},
                    {"kind": "expr", "f": "@makeup", "expr": "happy"}],
        },
        raw={
            "doors": [{"at": [0, 0, 10], "hinge": "-x", "opens": "-z", "open": [[0, 0.55], ["@door", 0.92]]}],
            "makeupTints": {"kid": [[0, 0.0]]},
        },
        cam=dict(fov=48, fov_to=42, elevation=7, elevation_to=4, azimuth=-104, azimuth_to=-88))

    # =========================================================================
    # BEAT 3 (village-day <-> house-int): Sun burns leg -> Kitchen Tap Water -> Comparison
    # =========================================================================
    # 09 Steps past NW cottage porch into bright sunlight -> sunbeam burns leg!
    f.place("kid", [-15.2, 0.0, -9.8], facing=-35, look=[-12.5, 1.0, -5.8], set_name=VDAY, cut=True)
    f.shot("09", set_name=VDAY, scene=True, subject="kid", shot="low_angle", fit=False,
        card="Vampire Kid steps out past porch shade -> harsh sunbeam burns his leg!",
        figs={
            "kid": f.walk("kid", [-12.8, 0.0, -5.8], frames=36, gait="run", set_name=VDAY, look=[-12.8, 0.2, -5.8], facing=-35),
        },
        acts={
            "kid": [{"kind": "hurt", "f": "@burned"},
                    {"kind": "panicJump", "f": "@burned", "len": 30, "hop": 0.34},
                    {"kind": "expr", "f": "@burned", "expr": "shock"}],
        },
        raw={
            "sunDisc": {"size": 1.1},
            "fires": [{"cells": [[-13, -1, -6]], "f0": "@burned", "life": 35, "h": 0.85, "light": 1.1}],
            "bursts": [{"f": "@burned", "at": [-12.8, 0.32, -5.8], "colors": ["#ff5a1f", "#ffb020", "#ffe680"], "n": 18}],
            "hurtFlash": [{"actor": "kid", "f": "@burned"}],
        },
        cam=dict(fov=48, fov_to=41, elevation=9, elevation_to=4, azimuth=-18, azimuth_to=14))

    # 10 (4.1s -> sub_shots!) Slams door & bolts to kitchen sink splashing cold tap water on burn!
    f.place("kid", [0.4, 0.0, 8.2], facing=-85, look=[11.0, 1.1, 9.0], set_name=H, cut=True)
    f.shot("10", set_name=H, scene=True, subject="kid", shot="wide", fit=False,
        card="Kid slams front door shut, sprints across kitchen to cauldron sink splashing cold tap water",
        figs={
            "kid": f.walk("kid", [10.8, 0.0, 7.2], frames=48, gait="run", set_name=H, look=[11.0, 1.1, 9.0], facing=-85),
        },
        props=[BOOK_KITCHEN],
        acts={
            "kid": [{"kind": "wipeBrow", "f": "@water", "len": 26},
                    {"kind": "kneel", "f": "@cold", "len": 35},
                    {"kind": "expr", "f": "@burn", "expr": "worried"}],
        },
        raw={
            "doors": [{"at": [0, 0, 10], "hinge": "-x", "opens": "-z", "open": [[0, 0.85], [10, 0.0]]}],
            "pours": [{"from": [11.0, 1.38, 8.9], "f0": "@cold", "f1": "end-4", "cells": [[10, 0, 8, "@water"], [11, 0, 9, "@water"]], "width": 0.22}],
            "bursts": [{"f": "@water", "at": [10.8, 0.55, 8.2], "colors": ["#4cb4ff", "#98dcff", "#ffffff"], "n": 16}],
        },
        sub_shots=[
            {"shot": "wide", "subject": "kid", "start": 0, "end": "@cold", "azimuth": 88, "azimuthTo": 115, "elevation": 10},
            {"shot": "medium", "subject": "kid", "start": "@cold", "end": "end", "azimuth": 72, "azimuthTo": 95, "elevation": 8, "fov": 50},
        ])

    # 11 (3.9s -> sub_shots!) Peeks past glass patio window comparing pale skin to normal bright villagers outside
    f.place("kid", [-5.0, 0.0, 8.2], facing=-5, look=[-4.6, 1.5, 13.0], set_name=H, cut=True)
    f.place("vk1", [-5.2, 0.0, 11.8], facing=-65, look="vk2", set_name=H, cut=True)
    f.place("vk2", [-3.4, 0.0, 12.2], facing=95, look="vk1", set_name=H, cut=True)
    f.shot("11", set_name=H, scene=True, subject="kid", shot="three_quarter", fit=False,
        card="Wincing Kid peeks past tall clear glass at happy bright villagers strolling in full sun",
        figs={
            "kid": {"at": [-5.0, 0.0, 8.2], "facing": -5, "look": [-4.6, 1.5, 13.0]},
            "vk1": {"at": [-5.2, 0.0, 11.8], "facing": -65, "look": "vk2"},
            "vk2": {"at": [-3.4, 0.0, 12.2], "facing": 95, "look": "vk1"},
        },
        acts={
            "kid": [{"kind": "headDrop", "f": 4, "len": 24},
                    {"kind": "doubleTake", "f": "@sunny", "len": 24},
                    {"kind": "expr", "f": "@stung", "expr": "sad"}],
            "vk1": [{"kind": "wave", "f": 10, "side": "r", "len": 35}],
            "vk2": [{"kind": "talk", "f": 4, "len": 50}],
        },
        raw={"sunDisc": {"size": 1.0}},
        sub_shots=[
            {"shot": "medium", "subject": "kid", "start": 0, "end": "@everyone", "azimuth": 135, "azimuthTo": 155, "elevation": 8},
            {"shot": "two_shot", "move": "cut", "subject": "two:vk1,vk2", "start": "@everyone", "end": "end", "azimuth": 18, "azimuthTo": -10, "elevation": 9, "fov": 54, "fovTo": 50},
        ])

    # =========================================================================
    # BEAT 4 (house-int -> village-day): Sun Hat, Shade Hop, Trader, 1st Poppy
    # =========================================================================
    # 12 Inside cottage hall: Kid puts on wide straw SUN HAT (`sunHats`)!
    f.place("kid", [1.5, 0.0, 4.2], facing=15, look=[0.0, 1.2, 10.0], set_name=H, cut=True)
    f.shot("12", set_name=H, scene=True, subject="kid", shot="low_angle", fit=False,
        card="Kid puts wide woven straw sun hat (`sunHats`) right onto his head before heading out!",
        figs={
            "kid": f.walk("kid", [0.8, 0.0, 5.2], frames=24, set_name=H, look=[0.0, 1.2, 10.0], facing=15),
        },
        acts={
            "kid": [{"kind": "reach", "f": "@grabbed", "target": [0.4, 1.1, 7.0], "len": 14},
                    {"kind": "armsUp", "f": "@hat", "len": 22},
                    {"kind": "thumbsUp", "f": "@low", "len": 18},
                    {"kind": "expr", "f": "@low", "expr": "happy"}],
        },
        raw={
            "sunHats": {"kid": [[0, 0.0], ["@hat", 1.0]]},
            "doors": [{"at": [0, 0, 10], "hinge": "-x", "opens": "-z", "open": [[0, 0.05], ["@stepping", 0.7]]}],
        },
        cam=dict(fov=44, fov_to=38, elevation=7, elevation_to=3, azimuth=22, azimuth_to=-14))

    # 13 Outside in `village-day` wearing Sun Hat: hops briskly from porch overhang -> Bakery awning shade!
    f.place("kid", [-14.0, 0.0, -9.8], facing=-85, look=[-1.0, 1.0, -11.5], set_name=VDAY, cut=True)
    f.shot("13", set_name=VDAY, scene=True, subject="kid", shot="wide", fit=False,
        card="Wearing sun hat, Kid safely hops shadow-to-shadow from cottage porch to Bakery awning",
        figs={
            "kid": f.walk("kid", [-1.5, 0.0, -11.8], frames=72, gait="run", set_name=VDAY, look=[4.0, 1.1, -9.5], facing=-85),
            "vk1": {"at": [9.5, 0.0, -1.8], "facing": -85},
            "trader": {"at": [11.2, 0.0, -1.8], "facing": 88},
            "llama1": {"at": [12.5, 0.0, -0.2], "facing": 95},
            "llama2": {"at": [12.2, 0.0, -3.5], "facing": 75},
            "golem": {"at": [-2.8, 0.0, 2.5], "facing": 0},
            "vk3": {"at": [-4.4, 0.0, 2.8], "facing": -75, "look": "golem"},
            "vk4": {"at": [-2.4, 0.0, 4.8], "facing": 170, "look": "golem"},
        },
        acts={
            "kid": [{"kind": "bounce", "f": "@hopped", "n": 3, "every": 14, "hop": 0.25},
                    {"kind": "expr", "f": 4, "expr": "happy"}],
            "vk1": [{"kind": "talk", "f": 4, "len": 40}],
            "trader": [{"kind": "nod", "f": 10, "len": 35}],
            "llama1": [{"kind": "headShake", "f": 6, "len": 24}],
            "llama2": [{"kind": "nod", "f": 14, "len": 24}],
            "golem": [{"kind": "nod", "f": 8, "len": 30}],
            "vk3": [{"kind": "bounce", "f": 10, "n": 2, "every": 14, "hop": 0.2}],
            "vk4": [{"kind": "bounce", "f": 14, "n": 2, "every": 14, "hop": 0.2}],
        },
        raw={"sunDisc": {"size": 1.0}, "sunHats": {"kid": True}},
        cam=dict(fov=54, fov_to=47, elevation=10, elevation_to=6, azimuth=-24, azimuth_to=12))

    # 14 East Market Avenue (z=-6..4 wide open): Villager trading w/ robed Wandering Trader & 2 Llamas!
    f.place("kid", [6.2, 0.0, -1.5], facing=-85, look="trader", set_name=VDAY, cut=True)
    f.shot("14", set_name=VDAY, scene=True, subject="two:vk1,trader", shot="three_quarter", fit=False,
        card="Busy Market Square: Villagers trading items with robed Wandering Trader & 2 ornate Llamas",
        figs={
            "kid": f.walk("kid", [7.8, 0.0, -1.5], frames=48, set_name=VDAY, look="trader", facing=-85),
            "vk1": {"at": [9.5, 0.0, -1.8], "facing": -85, "look": "trader"},
            "trader": {"at": [11.2, 0.0, -1.8], "facing": 88, "look": "vk1"},
            "llama1": {"at": [12.5, 0.0, -0.2], "facing": 95, "look": "kid"},
            "llama2": {"at": [12.2, 0.0, -3.5], "facing": 75, "look": "trader"},
            "golem": {"at": [-2.8, 0.0, 2.5], "facing": -20},
            "vk3": {"at": [-4.4, 0.0, 2.8], "facing": -75},
            "vk4": {"at": [-2.4, 0.0, 4.8], "facing": 170},
        },
        props=[{"id": "t-gem", "item": "emerald", "heldBy": "vk1"}],
        acts={
            "vk1": [{"kind": "talk", "f": 4, "len": 50}, {"kind": "nod", "f": 14, "len": 16}],
            "trader": [{"kind": "talk", "f": 10, "len": 48}, {"kind": "nod", "f": "@Trader", "len": 18}],
            "llama1": [{"kind": "nod", "f": 6, "len": 24}],
            "llama2": [{"kind": "headShake", "f": 12, "len": 20}],
            "golem": [{"kind": "nod", "f": 8, "len": 24}],
            "vk3": [{"kind": "bounce", "f": 6, "n": 2, "every": 16, "hop": 0.18}],
            "vk4": [{"kind": "nod", "f": 10, "len": 24}],
            "kid": [{"kind": "expr", "f": 12, "expr": "happy"}],
        },
        raw={"sunDisc": {"size": 1.0}, "sunHats": {"kid": True}},
        cam=dict(fov=52, fov_to=46, elevation=10, elevation_to=6, azimuth=16, azimuth_to=-10))

    # 15 Central Fountain Plaza: Villager kids run to Iron Golem & receive red poppies!
    f.shot("15", set_name=VDAY, subject="two:golem,vk3", shot="wide", fit=False,
        card="In central plaza, joyful villager kids run up to Iron Golem receiving bright red poppies",
        figs={
            "kid": f.walk("kid", [1.5, 0.0, 2.5], frames=60, set_name=VDAY, look="golem", facing=85),
            "golem": {"at": [-2.8, 0.0, 2.5], "facing": 85, "look": "vk3"},
            "vk3": f.walk("vk3", [-4.2, 0.0, 2.8], frames=38, gait="run", set_name=VDAY, look="golem", facing=-85),
            "vk4": f.walk("vk4", [-2.4, 0.0, 4.2], frames=42, gait="run", set_name=VDAY, look="golem", facing=175),
            "vk1": {"at": "prev", "facing": -85},
            "trader": {"at": "prev", "facing": 88},
            "llama1": {"at": "prev", "facing": 95},
            "llama2": {"at": "prev", "facing": 75},
        },
        props=[{"id": "pop-g", "item": "poppy", "heldBy": "golem"}, {"id": "pop-v3", "item": "poppy", "heldBy": "vk3"}],
        acts={
            "golem": [{"kind": "reach", "f": 14, "target": [-4.0, 0.9, 2.8], "len": 35}],
            "vk3": [{"kind": "bounce", "f": 40, "n": 2, "every": 12, "hop": 0.25}, {"kind": "expr", "f": 38, "expr": "happy"}],
            "vk4": [{"kind": "bounce", "f": 46, "n": 2, "every": 12, "hop": 0.22}],
            "vk1": [{"kind": "talk", "f": 8, "len": 35}],
            "trader": [{"kind": "nod", "f": 12, "len": 28}],
            "llama1": [{"kind": "nod", "f": 4, "len": 24}],
            "llama2": [{"kind": "headShake", "f": 16, "len": 20}],
            "kid": [{"kind": "expr", "f": 15, "expr": "happy"}],
        },
        raw={"sunDisc": {"size": 1.0}, "sunHats": {"kid": True}},
        cam=dict(fov=52, fov_to=45, elevation=10, elevation_to=6, azimuth=22, azimuth_to=-12))

    # 16 Nervous Kid in Sun Hat steps timidly up toward East side of Iron Golem (zero blocking kids!)
    f.shot("16", set_name=VDAY, subject="kid", shot="low_angle", fit=False,
        card="Kid shivers timidly under sun hat walking slowly right up beside towering Iron Golem",
        figs={
            "kid": f.walk("kid", [-0.9, 0.0, 2.5], frames=55, set_name=VDAY, look=[-2.8, 2.2, 2.5], facing=90),
            "golem": {"at": "prev", "facing": -90, "look": "kid"},
            "vk3": {"at": "prev", "facing": -60},
            "vk4": {"at": "prev", "facing": 175},
            "vk1": {"at": "prev", "facing": -85},
            "trader": {"at": "prev", "facing": 88},
            "llama1": {"at": "prev", "facing": 95},
            "llama2": {"at": "prev", "facing": 75},
        },
        props=[{"id": "pop-g", "item": "poppy", "heldBy": "golem"}],
        acts={
            "kid": [{"kind": "kneel", "f": 12, "len": 40},
                    {"kind": "expr", "f": 4, "expr": "worried"}],
            "golem": [{"kind": "lookCam", "f": 10, "target": [-0.9, 0.8, 2.5], "len": 35}],
            "vk3": [{"kind": "nod", "f": 8, "len": 24}],
            "vk4": [{"kind": "bounce", "f": 10, "n": 2, "every": 14, "hop": 0.16}],
            "vk1": [{"kind": "talk", "f": 4, "len": 35}],
            "trader": [{"kind": "nod", "f": 14, "len": 24}],
            "llama1": [{"kind": "nod", "f": 8, "len": 22}],
            "llama2": [{"kind": "headShake", "f": 18, "len": 20}],
        },
        raw={"sunDisc": {"size": 1.0}, "sunHats": {"kid": True}},
        cam=dict(fov=45, fov_to=39, elevation=6, elevation_to=2, azimuth=100, azimuth_to=124))

    # 17 Golem pauses, bends huge arm down & hands Kid Poppy #1!
    f.shot("17", set_name=VDAY, subject="two:golem,kid", shot="two_shot", fit=False,
        card="Heartwarming beat: Golem pauses looking at Kid, then gently bends & hands him a red poppy!",
        figs={
            "kid": {"at": "prev", "facing": 90, "look": [-2.8, 2.2, 2.5]},
            "golem": {"at": "prev", "facing": -90, "look": "kid"},
            "vk3": {"at": "prev", "facing": -60},
            "vk4": {"at": "prev", "facing": 175},
            "vk1": {"at": "prev", "facing": -85},
            "trader": {"at": "prev", "facing": 88},
            "llama1": {"at": "prev", "facing": 95},
            "llama2": {"at": "prev", "facing": 75},
        },
        props=[{"id": "pop-g", "item": "poppy", "heldBy": "golem"}, {"id": "pop-k1", "item": "poppy", "heldBy": "kid"}],
        acts={
            "golem": [{"kind": "reach", "f": "@reached", "target": [-0.9, 0.85, 2.5], "len": 38}],
            "kid": [{"kind": "bounce", "f": "@handed", "n": 2, "every": 12, "hop": 0.25},
                    {"kind": "expr", "f": "@handed", "expr": "happy"}],
            "vk3": [{"kind": "bounce", "f": "@handed", "n": 2, "every": 12, "hop": 0.22}],
            "vk4": [{"kind": "nod", "f": "@handed", "len": 24}],
            "vk1": [{"kind": "talk", "f": 6, "len": 30}],
            "trader": [{"kind": "nod", "f": 10, "len": 24}],
            "llama1": [{"kind": "nod", "f": 8, "len": 20}],
            "llama2": [{"kind": "headShake", "f": 14, "len": 20}],
        },
        raw={
            "held": {"golem": [{"f": 0, "item": "pop-g"}, {"f": "@handed", "item": None}],
                     "kid": [{"f": 0, "item": None}, {"f": "@handed", "item": "pop-k1", "pop": True}]},
            "glints": [{"actor": "kid", "f": "@handed"}],
            "sunDisc": {"size": 1.0}, "sunHats": {"kid": True},
        },
        cam=dict(fov=48, fov_to=42, elevation=7, elevation_to=3, azimuth=18, azimuth_to=-10))

    # 18 (4.0s -> sub_shots!) Back home: sets Poppy #1 beside drawing on table & falls asleep
    f.place("kid", [-12.2, 0.0, -9.4], facing=-150, look=[-11.4, 1.03, -11.6], set_name=H, cut=True)
    f.shot("18", set_name=H, scene=True, subject="kid", shot="wide", fit=False,
        card="Happy Kid sprints home, sets Poppy #1 onto bedroom desk beside drawing & falls asleep",
        figs={
            "kid": f.walk("kid", [-12.0, 0.0, -10.3], frames=32, gait="run", set_name=H, look=[-11.4, 1.03, -11.6], facing=-153),
        },
        props=[PAPER_DESK, POPPY_DESK1, {"id": "pop-k1", "item": "poppy", "heldBy": "kid"}],
        acts={
            "kid": [{"kind": "tap", "f": "@placed", "target": [-11.1, 1.05, -11.6], "len": 16},
                    {"kind": "sit", "f": "@asleep", "ein": 12, "len": 40},
                    {"kind": "expr", "f": 4, "expr": "happy"}],
        },
        raw={
            "sunHats": {"kid": [[0, 1.0], ["@placed", 0.0]]},
            "eyelids": [[0, 0.0], ["@asleep", 0.62]],
        },
        cam=dict(fov=65, fov_to=56, elevation=13, elevation_to=9, azimuth=26, azimuth_to=12))

    # =========================================================================
    # BEAT 5 (house-int -> village-night): Wakes Night -> Mom Reading -> Bat Flight -> Pillagers -> 2nd Poppy
    # =========================================================================
    # 19 Night wake: Kid creeps quietly past Mom reading open books at kitchen table!
    f.place("mum", [7.2, 0.0, 7.2], facing=-25, look=[8.2, 1.03, 9.0], set_name=H, cut=True)
    f.place("kid", [5.2, 0.0, 6.2], facing=25, look="mum", set_name=H, cut=True)
    f.shot("19", set_name=H, scene=True, subject="two:kid,mum", shot="two_shot", fit=False,
        card="Dark night awake: Kid tiptoes past Mom quietly reading books at the kitchen table",
        figs={
            "kid": f.walk("kid", [4.8, 0.0, 7.0], frames=72, set_name=H, look="mum", facing=25),
            "mum": {"at": [7.2, 0.0, 7.2], "facing": -25, "look": [8.2, 1.03, 9.0]},
        },
        props=[PAPER_DESK, POPPY_DESK1, BOOK_KITCHEN],
        acts={
            "kid": [{"kind": "headDrop", "f": 6, "len": 40}],
            "mum": [{"kind": "nod", "f": "@reading", "len": 35}, {"kind": "tap", "f": "@books", "target": [8.2, 1.03, 9.0], "len": 20}],
        },
        raw={
            "eyelids": [[0, 0.8], [10, 0.0]],
            "doors": [{"at": [0, 0, 10], "hinge": "-x", "opens": "-z", "open": [[0, 0.0], ["@table", 0.5]]}],
            "dark": [{"min": [-17, -2, -13], "max": [17, 9, 28], "opacity": 0.42}],
            "makeupTints": {"mum": [[0, 0.2]]},
        },
        sub_shots=[
            {"shot": "medium", "subject": "kid", "start": 0, "end": "@books", "azimuth": 135, "azimuthTo": 155, "elevation": 9},
            {"shot": "three_quarter", "move": "cut", "subject": "mum", "start": "@books", "end": "end", "azimuth": 135, "azimuthTo": 155, "elevation": 7, "fov": 56, "fovTo": 54, "headroom": 0.28},
        ])

    # 20 (4.4s -> sub_shots!) Out in `village-night`: dark empty square, zero villagers outside
    f.place("kid", [-14.5, 0.0, -9.2], facing=-42, look=[0.0, 1.0, 0.0], set_name=VNIGHT, cut=True)
    f.shot("20", set_name=VNIGHT, scene=True, subject="kid", shot="wide", fit=False,
        card="Kid creeps out into dark silent village square — everyone has gone inside for night",
        figs={
            "kid": f.walk("kid", [-3.5, 0.0, 1.5], frames=82, set_name=VNIGHT, look=[0.0, 1.0, 3.0], facing=-42),
        },
        acts={
            "kid": [{"kind": "headDrop", "f": "@empty", "len": 28},
                    {"kind": "expr", "f": "@empty", "expr": "sad"}],
        },
        raw={"sky": {"moon": [-10, 22, 18], "stars": 110}},
        sub_shots=[
            {"shot": "wide", "subject": "kid", "start": 0, "end": "@empty", "azimuth": -22, "azimuthTo": 10, "elevation": 12},
            {"shot": "medium", "subject": "kid", "start": "@empty", "end": "end", "azimuth": 14, "azimuthTo": -16, "elevation": 8},
        ])

    # 21 (3.83s -> sub_shots!) POOF! Vampire Kid morphs into fluttering BAT & flies high above dark roofs w/ ghost poppy!
    bat21_yaw = round(-math.degrees(math.atan2(1.0 - (-3.5), -1.2 - 1.5)), 1)
    f.shot("21", set_name=VNIGHT, subject="bat", shot="high_angle", fit=False,
        card="Kid morphs (`poof`) into flapping Bat soaring high in moonlit sky beside dreamy ghost poppy!",
        figs={
            "kid": {"at": [-3.5, 0.0, 1.5], "facing": -42},
            "bat": {"at": [-3.5, 1.2, 1.5], "facing": bat21_yaw,
                    "keys": [{"f": 0, "at": [-3.5, 1.2, 1.5], "facing": bat21_yaw},
                             {"f": "@high", "at": [-1.2, 4.8, 0.2], "facing": bat21_yaw},
                             {"f": "end", "at": [1.0, 7.2, -1.2], "facing": bat21_yaw}]},
        },
        acts={
            "kid": [{"kind": "poof", "f": "@bat"}],
            "bat": [{"kind": "spawn", "f": "@bat"},
                    {"kind": "headDrop", "f": "@poppy", "len": 24}],
        },
        raw={
            "tags": ["airborne:bat"],
            "items": [{"item": "poppy", "f": "@poppy", "from": [1.6, 7.6, -1.0], "land": [1.6, 7.6, -1.0], "ghost": True, "spin": 0.5}],
            "sky": {"moon": [-10, 22, 18], "stars": 140},
        },
        compose={"see": [{"id": "kid", "f": [0, "@bat"]}, {"id": "bat", "f": ["@bat+4", "end"]}]},
        sub_shots=[
            {"shot": "medium", "subject": "kid", "start": 0, "end": "@bat", "azimuth": 18, "azimuthTo": -12, "elevation": 10},
            {"shot": "wide", "move": "cut", "subject": "bat", "start": "@bat", "end": "end", "azimuth": -18, "azimuthTo": 18, "elevation": 4, "fov": 58, "headroom": 0.30},
        ])

    # 22 Clear East Avenue (z=-6..4 completely open!): Angry Pillagers & Vindicator marching in!
    bat22_yaw = round(-math.degrees(math.atan2(8.5 - 5.0, -2.4 - (-1.8))), 1)
    f.place("p1", [18.2, 0.0, -1.4], facing=85, look=[0.0, 1.5, 0.0], set_name=VNIGHT, cut=True)
    f.place("p2", [18.8, 0.0, 0.4], facing=90, look=[0.0, 1.5, 0.0], set_name=VNIGHT, cut=True)
    f.place("p3", [17.8, 0.0, -2.6], facing=80, look=[0.0, 1.5, 0.0], set_name=VNIGHT, cut=True)
    f.shot("22", set_name=VNIGHT, scene=True, subject="two:p1,p2", shot="low_angle", fit=False,
        card="Angry sinister raiders (`pillager` captain w/ banner, crossbowmen & vindicator) march along East Avenue",
        figs={
            "bat": {"at": [5.0, 6.2, -1.8], "facing": bat22_yaw, "look": "p1",
                    "keys": [{"f": 0, "at": [5.0, 6.2, -1.8], "facing": bat22_yaw}, {"f": "end", "at": [8.5, 5.4, -2.4], "facing": bat22_yaw}]},
            "p1": f.walk("p1", [11.5, 0.0, -1.4], frames=85, gait="run", set_name=VNIGHT, look=[0.0, 1.5, 0.0], facing=88),
            "p2": f.walk("p2", [11.8, 0.0, 0.4], frames=85, gait="run", set_name=VNIGHT, look=[0.0, 1.5, 0.0], facing=92),
            "p3": f.walk("p3", [11.2, 0.0, -2.6], frames=85, gait="run", set_name=VNIGHT, look=[0.0, 1.5, 0.0], facing=84),
        },
        acts={
            "p1": [{"kind": "captain", "f": 0, "len": 120}, {"kind": "aim", "f": 8, "len": 80}, {"kind": "expr", "f": 2, "expr": "angry"}],
            "p2": [{"kind": "charge", "f": 4, "len": 40}, {"kind": "expr", "f": 2, "expr": "angry"}],
            "p3": [{"kind": "swing", "f": "@pillagers", "len": 24}, {"kind": "expr", "f": 2, "expr": "angry"}],
        },
        raw={"tags": ["airborne:bat"], "sky": {"moon": [-10, 22, 18], "stars": 140}},
        cam=dict(fov=52, fov_to=44, elevation=10, elevation_to=5, azimuth=-24, azimuth_to=12))

    # 23 Bat dives over open plaza (`z=3.5`, 15m north of S Cottage!) down to patrolling Iron Golem!
    bat23_yaw = round(-math.degrees(math.atan2(-2.2 - 6.0, 3.5 - (-1.5))), 1)
    f.place("golem", [-4.2, 0.0, 3.5], facing=-65, look="bat", set_name=VNIGHT, cut=True)
    f.shot("23", set_name=VNIGHT, scene=True, subject="bat", shot="wide", fit=False,
        card="Bat dives fast across wide night square down toward patrolling Iron Golem",
        figs={
            "bat": {"at": [6.0, 5.5, -1.5], "facing": bat23_yaw, "look": "golem",
                    "keys": [{"f": 0, "at": [6.0, 5.5, -1.5], "facing": bat23_yaw}, {"f": "end", "at": [-2.2, 2.4, 3.5], "facing": bat23_yaw}]},
            "golem": {"at": [-4.2, 0.0, 3.5], "facing": -75, "look": "bat"},
            "p1": {"at": [10.8, 0.0, -1.4], "facing": 85},
            "p2": {"at": [11.0, 0.0, 0.4], "facing": 90},
            "p3": {"at": [10.5, 0.0, -2.6], "facing": 82},
        },
        acts={
            "p1": [{"kind": "captain", "f": 0, "len": 90}],
            "golem": [{"kind": "doubleTake", "f": "@protector", "len": 20}],
            "bat": [{"kind": "nod", "f": 6, "len": 20}],
        },
        raw={"tags": ["airborne:bat"], "speedlines": {"dir": "down", "keys": [[0, 0.0], [10, 0.55], ["end", 0.0]]}, "sky": {"moon": [-10, 22, 18], "stars": 130}},
        sub_shots=[
            {"shot": "wide", "subject": "bat", "start": 0, "end": "@protector", "azimuth": 25, "azimuthTo": -8, "elevation": 14, "fov": 56},
            {"shot": "wide", "subject": "two:bat,golem", "start": "@protector", "end": "end", "azimuth": 14, "azimuthTo": -12, "elevation": 8, "fov": 56, "headroom": 0.25},
        ])

    # 24 (4.0s -> sub_shots!) Golem swings heavy fist at Bat -> Bat poofs into Kid -> fist stops short!
    f.shot("24", set_name=VNIGHT, subject="two:golem,kid", shot="two_shot", fit=False,
        card="Golem swings giant arm at incoming Bat, then stops cold mid-swing as Kid reappears!",
        figs={
            "bat": {"at": [-2.4, 1.8, 3.5], "facing": 90},
            "kid": {"at": [-2.4, 0.0, 3.5], "facing": 90, "look": [-4.2, 2.2, 3.5]},
            "golem": {"at": "prev", "facing": -90, "look": "kid"},
            "p1": f.walk("p1", [9.2, 0.0, -1.6], frames=65, set_name=VNIGHT, facing=82),
            "p2": f.walk("p2", [9.6, 0.0, 0.2], frames=65, set_name=VNIGHT, facing=88),
            "p3": f.walk("p3", [9.0, 0.0, -2.8], frames=65, set_name=VNIGHT, facing=78),
        },
        acts={
            "golem": [{"kind": "golemSmash", "f": "@swung", "n": 1, "amt": 0.9}],
            "bat": [{"kind": "poof", "f": "@stopped"}],
            "kid": [{"kind": "spawn", "f": "@stopped"},
                    {"kind": "panicJump", "f": "@swung", "len": 16, "hop": 0.25},
                    {"kind": "expr", "f": "@stopped", "expr": "shock"}],
            "p1": [{"kind": "captain", "f": 0, "len": 90}],
        },
        compose={"see": [{"id": "bat", "f": [0, "@stopped"]}, {"id": "golem", "f": [0, "end"]}, {"id": "kid", "f": ["@stopped+4", "end"]}]},
        raw={"tags": ["airborne:bat"], "sky": {"moon": [-10, 22, 18], "stars": 120}},
        sub_shots=[
            {"shot": "wide", "subject": "two:golem,bat", "start": 0, "end": "@stopped", "azimuth": -18, "azimuthTo": 6, "elevation": 7, "fov": 54, "fovTo": 50},
            {"shot": "two_shot", "subject": "two:golem,kid", "start": "@stopped", "end": "end", "azimuth": 12, "azimuthTo": -10, "elevation": 5, "fov": 52, "fovTo": 48},
        ])

    # 25 Golem softens in lantern glow & holds out 2nd red poppy (filmkit dropped poofed `bat`!)
    f.shot("25", set_name=VNIGHT, subject="two:golem,kid", shot="over_shoulder", fit=False,
        card="Golem pauses in warm lantern glow and gently offers Kid another red poppy",
        figs={
            "kid": {"at": "prev", "facing": 90, "look": [-4.2, 2.1, 3.5]},
            "golem": {"at": "prev", "facing": -90, "look": "kid"},
            "p1": f.walk("p1", [8.0, 0.0, -1.4], frames=65, set_name=VNIGHT, facing=82),
            "p2": f.walk("p2", [8.5, 0.0, 0.2], frames=65, set_name=VNIGHT, facing=88),
            "p3": f.walk("p3", [7.8, 0.0, -2.8], frames=65, set_name=VNIGHT, facing=78),
        },
        props=[{"id": "pop-g2", "item": "poppy", "heldBy": "golem"}],
        acts={
            "golem": [{"kind": "reach", "f": "@poppy", "target": [-2.4, 0.85, 3.5], "len": 40}],
            "kid": [{"kind": "nod", "f": 8, "len": 25}, {"kind": "expr", "f": "@softened", "expr": "happy"}],
            "p1": [{"kind": "captain", "f": 0, "len": 90}],
        },
        raw={"sky": {"moon": [-10, 22, 18], "stars": 120}},
        cam=dict(fov=52, fov_to=46, elevation=6, elevation_to=3, azimuth=16, azimuth_to=-8))

    # 26 (3.83s -> sub_shots!) NO! Kid points NE directly toward Pillagers (`facing=-116`!) -> Golem whips head back -> Pillagers!
    f.shot("26", set_name=VNIGHT, subject="two:golem,kid", shot="two_shot", fit=False,
        card="Kid yells pointing behind Golem — Golem whips head back while holding poppy spotting Pillagers!",
        figs={
            "kid": f.walk("kid", [-1.4, 0.0, 3.0], frames=18, set_name=VNIGHT, look=[6.0, 1.5, -0.5], facing=-116),
            "golem": f.walk("golem", [-3.2, 0.0, 3.0], frames=18, set_name=VNIGHT, look=[6.0, 1.6, -0.5], facing=-90),
            "p1": f.walk("p1", [5.8, 0.0, 1.2], frames=65, gait="run", set_name=VNIGHT, look="golem", facing=48),
            "p2": f.walk("p2", [8.2, 0.0, -0.6], frames=65, gait="run", set_name=VNIGHT, look="golem", facing=52),
            "p3": f.walk("p3", [6.6, 0.0, -2.4], frames=65, gait="run", set_name=VNIGHT, look="golem", facing=40),
        },
        props=[{"id": "pop-g2", "item": "poppy", "heldBy": "golem"}],
        acts={
            "kid": [{"kind": "talk", "f": 0, "len": 45},
                    {"kind": "point", "f": "@behind", "target": [6.0, 1.5, -0.5], "len": 35},
                    {"kind": "expr", "f": 2, "expr": "shock"}],
            "golem": [{"kind": "doubleTake", "f": "@look", "len": 30}],
            "p1": [{"kind": "captain", "f": 0, "len": 90}, {"kind": "aim", "f": 10, "len": 60}],
        },
        compose={"see": [{"id": "golem", "f": [0, "@pillagers"]}, {"id": "kid", "f": [0, "@pillagers"]}, {"id": "p1", "f": ["@pillagers+4", "end"]}]},
        raw={"tags": ["exit:golem@@pillagers-end"], "sky": {"moon": [-10, 22, 18], "stars": 120}},
        sub_shots=[
            {"shot": "two_shot", "subject": "two:golem,kid", "start": 0, "end": "@pillagers", "azimuth": -12, "azimuthTo": -24, "elevation": 7, "fov": 52},
            {"shot": "wide", "move": "cut", "subject": "p1", "start": "@pillagers", "end": "end", "azimuth": -135, "azimuthTo": -152, "elevation": 8, "fov": 56, "fovTo": 54, "headroom": 0.28},
        ])

    # 27 (3.87s -> sub_shots!) Golem drops poppy -> Kid snatches it (`@grabbed`) THEN Golem charges East & Kid bolts NW!
    f.shot("27", set_name=VNIGHT, scene=True, subject="two:golem,kid", shot="wide", fit=False,
        card="Golem drops poppy onto plaza floor & charges Pillagers -> Kid snatches Poppy #2 & bolts home",
        figs={
            "kid": {"at": [-1.4, 0.0, 3.0], "facing": -116,
                    "keys": [{"f": 0, "at": [-1.4, 0.0, 3.0], "facing": -116},
                             {"f": "@grabbed", "at": [-2.2, 0.0, 3.4], "facing": 135},
                             {"f": "end", "at": [-9.5, 0.0, -4.5], "facing": 135}]},
            "golem": {"at": [-3.2, 0.0, 3.0], "facing": -75,
                      "keys": [{"f": 0, "at": [-3.2, 0.0, 3.0], "facing": -75},
                               {"f": "@grabbed", "at": [-2.6, 0.0, 2.8], "facing": -70},
                               {"f": "end", "at": [1.5, 0.0, 2.0], "facing": -68}]},
            "p1": {"at": [5.8, 0.0, 1.2], "facing": 48, "look": "golem"},
            "p2": {"at": [8.2, 0.0, -0.6], "facing": 52, "look": "golem"},
            "p3": {"at": [6.6, 0.0, -2.4], "facing": 40, "look": "golem"},
        },
        props=[{"id": "pop-g2", "item": "poppy", "heldBy": "golem"}, {"id": "pop-k2", "item": "poppy", "heldBy": "kid"}],
        acts={
            "golem": [{"kind": "golemSmash", "f": "@charged", "n": 2, "every": 16}],
            "kid": [{"kind": "kneel", "f": "@grabbed", "len": 14},
                    {"kind": "expr", "f": "@fast", "expr": "worried"}],
            "p1": [{"kind": "captain", "f": 0, "len": 90}, {"kind": "fire", "f": "@charged"}],
            "p2": [{"kind": "aim", "f": 4, "len": 50}],
            "p3": [{"kind": "swing", "f": "@charged", "len": 20}],
        },
        compose={"see": [{"id": "golem", "f": [0, "@grabbed"]}, {"id": "kid", "f": [0, "end"]}]},
        raw={
            "tags": ["exit:golem@@grabbed-end"],
            "items": [{"item": "poppy", "f": "@dropped", "from": [-2.8, 1.6, 3.0], "land": [-2.3, 0.05, 3.3], "until": "@grabbed"}],
            "held": {"golem": [{"f": 0, "item": "pop-g2"}, {"f": "@dropped", "item": None}],
                     "kid": [{"f": 0, "item": None}, {"f": "@grabbed", "item": "pop-k2", "pop": True}]},
            "sky": {"moon": [-10, 22, 18], "stars": 120},
        },
        sub_shots=[
            {"shot": "wide", "size": "wide", "sizeTo": "wide", "subject": "golem", "start": 0, "end": "@grabbed", "azimuth": -108, "azimuthTo": -88, "elevation": 5, "fov": 60, "fovTo": 60, "headroom": 0.34},
            {"shot": "medium", "move": "cut", "subject": "kid", "start": "@grabbed", "end": "end", "azimuth": -18, "azimuthTo": 14, "elevation": 8, "fov": 50},
        ])

    # 28 Home bedroom table: Kid sets 2nd poppy neatly right next to Poppy #1 (offset left so paper & poppy target stays unblocked!)
    f.place("kid", [-12.4, 0.0, -10.2], facing=145, look=[-10.5, 1.03, -11.6], set_name=H, cut=True)
    f.place("mum", [7.2, 0.0, 7.2], facing=-25, look=[8.2, 1.03, 9.0], set_name=H, cut=True)
    f.shot("28", set_name=H, scene=True, subject=f.point([-11.0, 0.25, -11.3], h=1.35, facing=0), shot="three_quarter", fit=False,
        card="Inside bedroom, Kid sets 2nd poppy carefully right beside Poppy #1 & paper drawing",
        figs={
            "kid": {"at": [-12.4, 0.0, -10.2], "facing": 145, "look": [-10.5, 1.03, -11.6]},
            "mum": {"at": [7.2, 0.0, 7.2], "facing": -25},
        },
        props=[PAPER_DESK, POPPY_DESK1, POPPY_DESK2, BOOK_KITCHEN, {"id": "pop-k2", "item": "poppy", "heldBy": "kid"}],
        acts={
            "kid": [{"kind": "tap", "f": "@second", "target": [-10.5, 1.05, -11.6], "len": 16},
                    {"kind": "expr", "f": "@bedroom", "expr": "happy"}],
            "mum": [{"kind": "nod", "f": 4, "len": 28}],
        },
        raw={
            "held": {"kid": [{"f": 0, "item": "pop-k2"}, {"f": "@second", "item": None}]},
            "glints": [{"actor": "kid", "f": "@second"}],
            "dark": [{"min": [-17, -2, -13], "max": [17, 9, 28], "opacity": 0.42}],
            "makeupTints": {"mum": [[0, 0.2]]},
        },
        cam=dict(fov=42, fov_to=37, elevation=13, elevation_to=9, azimuth=22, azimuth_to=4))

    # =========================================================================
    # BEAT 6 (house-int -> village-night): Mom bursts in -> Cracked Golem + Stuck Arrows -> Bat Ingot Heal!
    # =========================================================================
    # 29 Seconds later, Mom bursts into bedroom hall yelling "Help me!"
    f.place("mum", [-5.5, 0.0, -7.8], facing=120, look="kid", set_name=H, cut=True)
    f.shot("29", set_name=H, cut=True, subject="two:mum,kid", shot="two_shot", fit=False,
        card="Mom sprints urgently into Kid's bedroom screaming for help!",
        figs={
            "mum": f.walk("mum", [-8.2, 0.0, -9.5], frames=28, gait="run", set_name=H, look="kid", facing=120),
            "kid": {"at": [-10.6, 0.0, -10.2], "facing": -72, "look": "mum"},
        },
        props=[PAPER_DESK, POPPY_DESK1, POPPY_DESK2, BOOK_KITCHEN],
        speak="mum",
        acts={
            "mum": [{"kind": "panicJump", "f": "@Help", "len": 25, "hop": 0.25},
                    {"kind": "expr", "f": "@burst", "expr": "shock"}],
            "kid": [{"kind": "doubleTake", "f": "@yelling", "len": 22},
                    {"kind": "expr", "f": "@Help", "expr": "shock"}],
        },
        raw={"dark": [{"min": [-17, -2, -13], "max": [17, 9, 28], "opacity": 0.35}]},
        cam=dict(fov=48, fov_to=41, elevation=8, elevation_to=4, azimuth=-18, azimuth_to=12))

    # 30 (3.87s -> sub_shots!) Cut to Battle: Cracked Iron Golem (`crackiness_high`) w/ stuck ARROWS in back & head!
    f.place("golem-hurt", [1.5, 0.0, 2.0], facing=-85, look=[6.0, 1.5, 1.0], set_name=VNIGHT, cut=True)
    f.place("p1", [6.2, 0.0, 0.5], facing=75, look="golem-hurt", set_name=VNIGHT, cut=True)
    f.place("p2", [6.8, 0.0, 3.0], facing=105, look="golem-hurt", set_name=VNIGHT, cut=True)
    f.place("p3", [5.6, 0.0, -1.2], facing=65, look="golem-hurt", set_name=VNIGHT, cut=True)
    f.shot("30", set_name=VNIGHT, scene=True, subject="golem-hurt", shot="low_angle", fit=False,
        card="Outside at night, heavily cracked Iron Golem sags under 6 stuck arrows across back & head!",
        figs={
            "golem-hurt": {"at": [1.5, 0.0, 2.0], "facing": -85, "look": "p1"},
            "p1": {"at": [6.2, 0.0, 0.5], "facing": 75, "look": "golem-hurt"},
            "p2": {"at": [6.8, 0.0, 3.0], "facing": 105, "look": "golem-hurt"},
            "p3": {"at": [5.6, 0.0, -1.2], "facing": 65, "look": "golem-hurt"},
        },
        acts={
            "golem-hurt": [{"kind": "kneel", "f": 4, "len": 85}, {"kind": "hurt", "f": 18}],
            "p1": [{"kind": "captain", "f": 0, "len": 110}, {"kind": "fire", "f": 10}],
            "p2": [{"kind": "fire", "f": "@arrows"}],
            "p3": [{"kind": "swing", "f": "@cracked", "len": 24}],
        },
        raw={
            "arrows": [
                {"f": -20, "from": [0.0, 2.2, 3.2], "to": [1.2, 1.75, 2.15], "depth": 0.14},
                {"f": -20, "from": [-0.1, 1.8, 1.1], "to": [1.15, 1.45, 1.8], "depth": 0.14},
                {"f": -20, "from": [0.2, 2.7, 2.4], "to": [1.25, 2.28, 2.05], "depth": 0.12},
                {"f": -20, "from": [1.8, 2.9, 3.4], "to": [1.52, 2.42, 2.22], "depth": 0.12},
                {"f": -20, "from": [0.1, 1.4, 2.9], "to": [1.2, 1.25, 2.25], "depth": 0.14},
                {"f": 12, "from": [6.2, 1.5, 0.5], "to": [1.75, 1.85, 1.85], "n": 6, "depth": 0.14},
            ],
            "sky": {"moon": [-10, 22, 18], "stars": 110},
        },
        sub_shots=[
            {"shot": "medium", "subject": "golem-hurt", "start": 0, "end": "@arrows", "azimuth": -145, "azimuthTo": -115, "elevation": 14, "fov": 48},
            {"shot": "two_shot", "subject": "two:golem-hurt,p1", "start": "@arrows", "end": "end", "azimuth": -22, "azimuthTo": 8, "elevation": 8, "fov": 54},
        ])

    # 31 (3.87s -> sub_shots!) Bat swoops carrying bright Iron Ingot & drops it onto Golem healing him!
    bat31_yaw = round(-math.degrees(math.atan2(2.6 - (-2.5), 1.4 - 2.2)), 1)
    f.shot("31", set_name=VNIGHT, subject="bat", shot="wide", fit=False,
        card="Bat swoops overhead clutching Iron Ingot -> throws ingot cleanly down onto cracked Golem!",
        figs={
            "bat": {"at": [-2.5, 3.6, 2.2], "facing": bat31_yaw, "look": "golem-hurt",
                    "keys": [{"f": 0, "at": [-2.5, 3.6, 2.2], "facing": bat31_yaw},
                             {"f": "@dropped", "at": [1.3, 3.2, 2.0], "facing": bat31_yaw},
                             {"f": "end", "at": [2.6, 3.4, 1.4], "facing": bat31_yaw}]},
            "golem-hurt": {"at": [1.5, 0.0, 2.0], "facing": -85, "look": "bat"},
            "p1": {"at": [6.2, 0.0, 0.5], "facing": 75, "look": "golem-hurt"},
            "p2": {"at": [6.8, 0.0, 3.0], "facing": 105, "look": "golem-hurt"},
            "p3": {"at": [5.6, 0.0, -1.2], "facing": 65, "look": "golem-hurt"},
        },
        props=[{"id": "ingot-bat", "item": "iron_ingot", "heldBy": "bat"}],
        acts={
            "golem-hurt": [{"kind": "kneel", "f": 0, "len": 40}, {"kind": "spawn", "f": "@heal"}],
            "p1": [{"kind": "captain", "f": 0, "len": 110}],
        },
        raw={
            "tags": ["airborne:bat"],
            "held": {"bat": [{"f": 0, "item": "ingot-bat"}, {"f": "@dropped", "item": None}]},
            "items": [{"item": "iron_ingot", "f": "@dropped", "from": [1.3, 3.1, 2.0], "land": [1.5, 1.5, 2.0], "toss": 8, "arc": 0.1, "until": "@heal"}],
            "glints": [{"actor": "golem-hurt", "f": "@heal"}],
            "bursts": [{"f": "@heal", "at": [1.5, 1.7, 2.0], "colors": ["#f2f6ff", "#ffd868", "#ffffff"], "n": 24}],
            "sky": {"moon": [-10, 22, 18], "stars": 110},
        },
        sub_shots=[
            {"shot": "wide", "subject": "bat", "start": 0, "end": "@dropped", "azimuth": 18, "azimuthTo": -12, "elevation": 14, "fov": 54},
            {"shot": "wide", "subject": "two:golem-hurt,bat", "start": "@dropped", "end": "end", "azimuth": 14, "azimuthTo": -10, "elevation": 10, "fov": 56},
        ])

    # 32 (3.87s -> sub_shots!) Fresh clean Iron Golem throws Pillagers flying back & retreating along East Avenue!
    bat32_yaw = round(-math.degrees(math.atan2(2.0 - 0.8, -1.0 - (-0.8))), 1)
    f.place("golem", [1.5, 0.0, 2.0], facing=-85, look="p1", set_name=VNIGHT, cut=True)
    f.shot("32", set_name=VNIGHT, scene=True, subject="golem", shot="wide", fit=False,
        card="Fresh repaired Iron Golem smashes & hurls defeated Pillagers clear back along East Avenue",
        figs={
            "golem": {"at": [1.5, 0.0, 2.0], "facing": -85, "look": "p1"},
            "bat": {"at": [0.8, 2.8, -0.8], "facing": bat32_yaw, "look": "golem",
                    "keys": [{"f": 0, "at": [0.8, 2.8, -0.8], "facing": bat32_yaw}, {"f": "end", "at": [2.0, 2.4, -1.0], "facing": bat32_yaw}]},
            "p1": f.walk("p1", [10.5, 0.0, 2.2], frames=68, gait="run", set_name=VNIGHT, look="golem", facing=-78),
            "p2": f.walk("p2", [10.8, 0.0, 0.2], frames=68, gait="run", set_name=VNIGHT, look="golem", facing=-118),
            "p3": f.walk("p3", [10.2, 0.0, -1.8], frames=68, gait="run", set_name=VNIGHT, look="golem", facing=-98),
        },
        acts={
            "golem": [{"kind": "golemSmash", "f": 4, "n": 2, "every": 14}],
            "p1": [{"kind": "throw", "f": "@threw", "from": [6.2, 0.0, 2.5], "to": [11.5, 0.0, 1.5], "height": 2.4},
                   {"kind": "captain", "f": 0, "len": 110}],
            "p2": [{"kind": "fallBack", "f": "@threw", "dist": 2.2}],
            "p3": [{"kind": "hurt", "f": "@threw"}],
        },
        compose={"see": [{"id": "golem", "f": [0, "@angry"]}, {"id": "p1", "f": [0, "end"]}]},
        raw={
            "tags": ["airborne:bat", "exit:golem@@angry-end", "exit:bat@@angry-end"],
            "bursts": [{"f": "@threw", "at": [3.5, 1.2, 1.5], "colors": ["#f5f7ff", "#a4b0c4"], "n": 18}],
            "sky": {"moon": [-10, 22, 18], "stars": 110},
        },
        sub_shots=[
            {"shot": "wide", "subject": "two:golem,p1", "start": 0, "end": "@angry", "azimuth": 20, "azimuthTo": -6, "elevation": 8, "fov": 56, "headroom": 0.25},
            {"shot": "wide", "move": "cut", "subject": "two:p1,p2", "start": "@angry", "end": "end", "azimuth": 22, "azimuthTo": 8, "elevation": 9, "fov": 54},
        ])

    # =========================================================================
    # BEAT 7 (village-dawn -> house-int): Sunrise itch & burn -> Collapse -> Mom Drags -> Golem Rescue
    # =========================================================================
    # 33 (4.0s -> sub_shots!) Dawn sun creeps over roofs -> Bat poofs into Kid -> skin itching badly!
    f.place("golem", [3.6, 0.0, 2.2], facing=84, look="kid", set_name=VDAWN, cut=True)
    f.place("kid", [1.5, 0.0, 2.4], facing=-85, look=[-10.0, 2.0, 8.0], set_name=VDAWN, cut=True)
    f.shot("33", set_name=VDAWN, scene=True, subject="kid", shot="medium", fit=False,
        card="Golden sunrise breaks over plaza roofs -> Kid turns back & begins scratching itching skin",
        figs={
            "bat": {"at": [1.5, 2.4, 2.4], "facing": 15},
            "kid": {"at": [1.5, 0.0, 2.4], "facing": -85, "look": "golem"},
            "golem": {"at": [3.6, 0.0, 2.2], "facing": 84, "look": "kid"},
        },
        acts={
            "bat": [{"kind": "poof", "f": 8}],
            "kid": [{"kind": "spawn", "f": 4},
                    {"kind": "wipeBrow", "f": "@itching", "len": 28},
                    {"kind": "headGrab", "f": "@bad", "len": 30},
                    {"kind": "expr", "f": "@itching", "expr": "worried"}],
            "golem": [{"kind": "nod", "f": 10, "len": 25}],
        },
        raw={
            "tags": ["airborne:bat", "exit:golem@0-end"],
            "sunDisc": {"size": 1.15},
            "bursts": [{"f": "@itching", "at": [1.5, 0.55, 2.4], "colors": ["#ffd260", "#ff9030"], "n": 10}],
        },
        sub_shots=[
            {"shot": "wide", "subject": "two:bat,golem", "start": 0, "end": 12, "azimuth": -22, "azimuthTo": -6, "elevation": 9, "fov": 54},
            {"shot": "medium", "subject": "kid", "start": 12, "end": "@itching", "azimuth": -18, "azimuthTo": 12, "elevation": 8},
            {"shot": "medium", "subject": "kid", "start": "@itching", "end": "end", "azimuth": 16, "azimuthTo": -8, "elevation": 4},
        ])

    # 34 (4.0s -> sub_shots!) Full morning sun hits -> burns skin -> Kid weakens & collapses! (E-W alignment -> plaza cam!)
    f.shot("34", set_name=VDAWN, subject="kid", shot="medium", fit=False,
        card="Full dawn glare torches Vampire Kid (`fires` + `bursts` + `hurt`) -> knees collapse onto floor",
        figs={
            "kid": {"at": [1.5, 0.0, 2.4], "facing": -10, "look": "golem"},
            "golem": {"at": [3.4, 0.0, 2.2], "facing": 84, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "hurt", "f": "@burning"},
                    {"kind": "fallBack", "f": "@collapsed", "dist": 0.4},
                    {"kind": "expr", "f": "@burning", "expr": "sad"}],
            "golem": [{"kind": "doubleTake", "f": "@collapsed", "len": 25}],
        },
        raw={
            "tags": ["exit:golem@0-@collapsed"],
            "sunDisc": {"size": 1.2},
            "fires": [{"cells": [[1, -1, 2]], "f0": "@burning", "life": 75, "h": 0.9, "light": 1.1}],
            "bursts": [{"f": "@burning", "at": [1.5, 0.55, 2.4], "colors": ["#ff501a", "#ffaa22", "#ffe680"], "n": 18}],
            "hurtFlash": [{"actor": "kid", "f": "@burning"}],
            "eyelids": [[0, 0.0], ["@collapsed", 0.55]],
        },
        sub_shots=[
            {"shot": "medium", "subject": "kid", "start": 0, "end": "@collapsed", "azimuth": -18, "azimuthTo": 14, "elevation": 6},
            {"shot": "two_shot", "subject": "two:kid,golem", "start": "@collapsed", "end": "end", "azimuth": 18, "azimuthTo": -10, "elevation": 8, "fov": 58, "fovTo": 56, "blend": 0.18, "headroom": 0.28},
        ])

    # 35 (4.03s -> sub_shots!) Golem kneels beside collapsing Kid offering poppy in panic — doesn't heal!
    f.shot("35", set_name=VDAWN, subject="two:golem,kid", shot="two_shot", fit=False,
        card="Panicked Golem rushes kneeling next to collapsed Kid gently pushing a poppy — helpless",
        figs={
            "kid": {"at": [1.5, 0.0, 2.4], "facing": -15, "look": "golem"},
            "golem": f.walk("golem", [2.3, 0.0, 2.2], frames=22, gait="run", set_name=VDAWN, look="kid", facing=84),
        },
        props=[{"id": "pop-g3", "item": "poppy", "heldBy": "golem"}],
        acts={
            "kid": [{"kind": "sit", "f": 0, "ein": 1, "len": 130}, {"kind": "headShake", "f": "@heal", "len": 24},
                    {"kind": "expr", "f": 2, "expr": "sad"}],
            "golem": [{"kind": "kneel", "f": 18, "len": 90},
                      {"kind": "reach", "f": "@poppy", "target": [1.5, 0.5, 2.4], "len": 45}],
        },
        raw={
            "sunDisc": {"size": 1.2},
            "fires": [{"cells": [[1, -1, 2]], "f0": 0, "life": 90, "h": 0.75, "light": 1.0}],
            "eyelids": [[0, 0.55], ["end", 0.65]],
        },
        sub_shots=[
            {"shot": "two_shot", "subject": "two:golem,kid", "start": 0, "end": "@panic", "azimuth": 22, "azimuthTo": -10, "elevation": 8, "fov": 52, "headroom": 0.25},
            {"shot": "wide", "subject": "two:golem,kid", "start": "@panic", "end": "end", "azimuth": -10, "azimuthTo": 14, "elevation": 6, "fov": 50, "headroom": 0.25},
        ])

    # 36 (3.97s -> sub_shots!) Mom runs into sunlight dragging Kid toward NW shade while burning herself!
    f.place("mum", [-4.5, 0.0, -3.5], facing=-35, look="kid", set_name=VDAWN, cut=True)
    f.shot("36", set_name=VDAWN, scene=True, subject="two:mum,kid", shot="two_shot", fit=False,
        card="Mom bursts straight into harsh sunlight dragging weakened Kid toward shade while burning herself!",
        figs={
            "mum": f.walk("mum", [-3.2, 0.0, -2.0], frames=72, gait="run", set_name=VDAWN, look="kid", facing=-48),
            "kid": {"at": [-0.5, 0.0, 0.8], "facing": 145, "look": "mum",
                    "keys": [{"f": 0, "at": [1.5, 0.0, 2.4]}, {"f": "@drag", "at": [-0.4, 0.0, 0.8]}, {"f": "end", "at": [-2.2, 0.0, -1.2]}]},
            "golem": {"at": [1.6, 0.0, 1.4], "facing": 125, "look": "mum"},
        },
        acts={
            "mum": [{"kind": "reach", "f": "@drag", "target": [-0.4, 0.5, 0.8], "len": 45},
                    {"kind": "hurt", "f": "@burned"}, {"kind": "expr", "f": "@burned", "expr": "shock"}],
            "kid": [{"kind": "sit", "f": 0, "ein": 1, "len": 120}, {"kind": "hurt", "f": 10}, {"kind": "expr", "f": 2, "expr": "sad"}],
            "golem": [{"kind": "panicJump", "f": "@burned", "len": 25, "hop": 0.2}],
        },
        raw={
            "sunDisc": {"size": 1.25},
            "fires": [{"cells": [[-3, -1, -2], [-2, -1, -1]], "f0": "@burned", "life": 65, "h": 0.85, "light": 1.1}],
            "bursts": [{"f": "@burned", "at": [-3.0, 1.2, -1.8], "colors": ["#ff501a", "#ffb030"], "n": 18}],
            "hurtFlash": [{"actor": "mum", "f": "@burned"}],
        },
        sub_shots=[
            {"shot": "wide", "subject": "mum", "start": 0, "end": "@drag", "azimuth": -20, "azimuthTo": 15, "elevation": 10},
            {"shot": "two_shot", "subject": "two:mum,kid", "start": "@drag", "end": "end", "azimuth": 22, "azimuthTo": -10, "elevation": 8, "fov": 58, "fovTo": 54, "blend": 0.20, "headroom": 0.28},
        ])

    # 37 (4.0s -> sub_shots!) Mom blacks out -> Iron Golem scoops BOTH up & ALL THREE sprint in lockstep into NW porch shade!
    f.shot("37", set_name=VDAWN, subject="golem", shot="wide", fit=False,
        card="Right as Mom blacks out (`fallBack` + `eyelids`), Golem scoops both up and charges into NW shade!",
        figs={
            "mum": {"at": "prev", "facing": 132, "look": "kid",
                    "keys": [{"f": 0, "at": [-3.2, 0.0, -2.0], "facing": 132},
                             {"f": "@scooped", "at": [-3.0, 0.96, -1.8], "facing": 132},
                             {"f": "end", "at": [-11.0, 0.96, -7.6], "facing": 132}]},
            "kid": {"at": "prev", "facing": 132, "look": "mum",
                    "keys": [{"f": 0, "at": [-2.2, 0.0, -1.2], "facing": 132},
                             {"f": "@scooped", "at": [-2.8, 1.15, -1.6], "facing": 132},
                             {"f": "end", "at": [-10.6, 1.15, -7.2], "facing": 132}]},
            "golem": {"at": [1.6, 0.0, 1.4], "facing": 132, "look": [-16.0, 1.2, -11.5],
                      "keys": [{"f": 0, "at": [1.6, 0.0, 1.4], "facing": 132},
                               {"f": "@scooped", "at": [-2.8, 0.0, -1.8], "facing": 132},
                               {"f": "end", "at": [-11.2, 0.0, -7.8], "facing": 132}]},
        },
        acts={
            "mum": [{"kind": "fallBack", "f": 4, "dist": 0.4}, {"kind": "expr", "f": 2, "expr": "sad"}],
            "kid": [{"kind": "sit", "f": 0, "ein": 1, "len": 120}, {"kind": "expr", "f": 2, "expr": "sad"}],
            "golem": [{"kind": "lift", "f": "@scooped", "len": 75}],
        },
        raw={
            "eyelids": [[0, 0.0], [18, 0.75], ["@sprinted", 0.3]],
            "speedlines": {"dir": "radial", "keys": [[0, 0.0], ["@scooped", 0.55], ["end", 0.0]]},
            "sunDisc": {"size": 1.2},
        },
        sub_shots=[
            {"shot": "medium", "subject": "mum", "start": 0, "end": "@scooped", "azimuth": 135, "azimuthTo": 148, "elevation": 8, "fov": 56, "fovTo": 54, "headroom": 0.28},
            {"shot": "wide", "size": "wide", "sizeTo": "wide", "subject": "golem", "start": "@scooped", "end": "end", "azimuth": 142, "azimuthTo": 162, "elevation": 8, "fov": 58, "fovTo": 56, "headroom": 0.30},
        ])

    # 38 (4.3s -> sub_shots!) Cool dark shelter inside cottage: burning stopped -> safe & exhausted
    f.place("kid", [-11.5, 0.0, -8.0], facing=-70, look="mum", set_name=H, cut=True)
    f.place("mum", [-9.8, 0.0, -7.8], facing=95, look="kid", set_name=H, cut=True)
    f.place("golem", [-6.5, 0.0, -6.5], facing=65, look="kid", set_name=H, cut=True)
    f.shot("38", set_name=H, scene=True, subject="two:kid,mum", shot="two_shot", fit=False,
        card="Inside dim cottage roof, Kid & Mom sit safe and exhausted while Iron Golem stands guard",
        figs={
            "kid": {"at": [-11.5, 0.0, -8.0], "facing": -70, "look": "mum"},
            "mum": {"at": [-9.8, 0.0, -7.8], "facing": 95, "look": "kid"},
            "golem": {"at": [-6.5, 0.0, -6.5], "facing": 65, "look": "kid"},
        },
        props=[PAPER_DESK, POPPY_DESK1, POPPY_DESK2, BOOK_KITCHEN],
        acts={
            "kid": [{"kind": "sit", "f": 0, "ein": 1, "len": 130}, {"kind": "sigh", "f": "@safe", "len": 30},
                    {"kind": "expr", "f": "@safe", "expr": "happy"}],
            "mum": [{"kind": "sit", "f": 0, "ein": 1, "len": 130}, {"kind": "sigh", "f": 10, "len": 35},
                    {"kind": "expr", "f": "@exhausted", "expr": "happy"}],
            "golem": [{"kind": "nod", "f": 18, "len": 28}],
        },
        raw={
            "eyelids": [[0, 0.7], [22, 0.0]],
            "dark": [{"min": [-17, -2, -13], "max": [17, 9, 28], "opacity": 0.22}],
        },
        sub_shots=[
            {"shot": "two_shot", "subject": "two:kid,mum", "start": 0, "end": "@safe", "azimuth": 20, "azimuthTo": -4, "elevation": 10},
            {"shot": "wide", "subject": "two:kid,golem", "start": "@safe", "end": "end", "azimuth": -14, "azimuthTo": 12, "elevation": 10, "fov": 52},
        ])

    # =========================================================================
    # BEAT 8 (house-int -> village-umbrellas): Umbrella Village Finale!
    # =========================================================================
    # 39 Next morning: Kid cautiously cracks front door `[0, 0..1, 10]` open & freezes in awe
    f.place("kid", [-1.2, 0.0, 7.2], facing=-28, look=[0.0, 1.5, 11.0], set_name=H, cut=True)
    f.place("mum", [-2.4, 0.0, 6.2], facing=-20, look=[0.0, 1.5, 11.0], set_name=H, cut=True)
    f.shot("39", set_name=H, cut=True, subject="two:kid,mum", shot="three_quarter", fit=False,
        card="Next morning, Kid cautiously cracks oak front door open peeking out & freezing in surprise",
        figs={
            "kid": f.walk("kid", [-0.3, 0.0, 8.4], frames=38, set_name=H, look=[0.0, 1.5, 11.0], facing=-25),
            "mum": f.walk("mum", [-1.8, 0.0, 7.2], frames=48, set_name=H, look=[0.0, 1.5, 11.0], facing=-20),
        },
        acts={
            "kid": [{"kind": "reach", "f": "@opened", "target": [0.0, 1.0, 10.0], "len": 30},
                    {"kind": "doubleTake", "f": "@froze", "len": 24},
                    {"kind": "expr", "f": "@froze", "expr": "shock"}],
            "mum": [{"kind": "talk", "f": 10, "len": 30}],
        },
        raw={"doors": [{"at": [0, 0, 10], "hinge": "-x", "opens": "-z", "open": [[0, 0.0], ["@opened", 0.65]]}]},
        cam=dict(fov=52, fov_to=46, elevation=7, elevation_to=3, azimuth=20, azimuth_to=-12, headroom=0.28))

    # 40 (4.07s -> sub_shots!) Wide village-umbrellas (`pole_h=4`, canopies at `y=5`): ALL villagers setting up canopies!
    f.place("vk1", [-5.5, 0.0, -3.5], facing=175, look=[-5.0, 4.5, -6.0], set_name=VUMB, cut=True)
    f.place("vk2", [3.2, 0.0, 3.0], facing=-12, look=[5.0, 4.5, 7.0], set_name=VUMB, cut=True)
    f.place("vk3", [-3.0, 0.0, -3.5], facing=-70, look="golem", set_name=VUMB, cut=True)
    f.place("vk4", [5.2, 0.0, 2.5], facing=85, look="vk3", set_name=VUMB, cut=True)
    f.place("trader", [9.2, 0.0, -1.5], facing=95, look=[0.0, 2.0, 0.0], set_name=VUMB, cut=True)
    f.place("golem", [1.8, 0.0, 0.8], facing=65, look="vk1", set_name=VUMB, cut=True)
    f.shot("40", set_name=VUMB, scene=True, subject=f.point([0.0, 2.4, 0.0], h=3.6, facing=0), shot="wide", fit=False,
        card="Cheerful town bustling next morning setting up giant colorful umbrellas over EVERY street!",
        figs={
            "vk1": f.walk("vk1", [-4.8, 0.0, -4.2], frames=55, set_name=VUMB, look=[-5.0, 4.5, -6.0], facing=175),
            "vk2": f.walk("vk2", [3.6, 0.0, 3.8], frames=55, set_name=VUMB, look=[5.0, 4.5, 7.0], facing=-18),
            "vk3": {"at": [-3.0, 0.0, -3.5], "facing": -70},
            "vk4": {"at": [5.2, 0.0, 2.5], "facing": 85},
            "trader": {"at": [9.2, 0.0, -1.5], "facing": 95},
            "golem": {"at": [1.8, 0.0, 0.8], "facing": 65},
        },
        acts={
            "vk1": [{"kind": "place", "f": 10, "target": [-5.0, 4.0, -6.0], "n": 3, "every": 14}],
            "vk2": [{"kind": "place", "f": "@umbrellas", "target": [5.0, 4.0, 7.0], "n": 3, "every": 14}],
            "vk3": [{"kind": "bounce", "f": 10, "n": 3, "every": 14, "hop": 0.25}],
            "vk4": [{"kind": "bounce", "f": 16, "n": 3, "every": 14, "hop": 0.25}],
            "trader": [{"kind": "wave", "f": 8, "side": "r", "len": 40}],
            "golem": [{"kind": "nod", "f": 12, "len": 35}],
        },
        raw={
            "sunDisc": {"size": 1.0},
            "waves": [{"f0": 8, "f1": "@street", "from": "air", "to": "base", "style": "pop",
                       "cells": [[-5, 5, -6], [-4, 5, -6], [-3, 5, -6], [8, 5, 7], [7, 5, 7], [9, 5, 7]]}],
        },
        sub_shots=[
            {"shot": "establishing", "subject": f.point([0.5, 0.0, 0.0], h=4.8, facing=0), "start": 0, "end": "@umbrellas", "azimuth": -22, "azimuthTo": 6, "elevation": 10, "fov": 60, "fovTo": 58, "headroom": 0.22},
            {"shot": "wide", "subject": f.point([0.5, 0.0, 0.0], h=4.8, facing=0), "start": "@umbrellas", "end": "end", "azimuth": 6, "azimuthTo": 14, "elevation": 8, "fov": 60, "fovTo": 58, "headroom": 0.22},
        ])

    # 41 (3.87s -> sub_shots!) Mom & Kid walk freely under umbrella plaza shade; Golem hands 3rd poppy!
    f.place("kid", [-12.0, 0.0, -6.8], facing=-50, look="golem", set_name=VUMB, cut=True)
    f.place("mum", [-13.2, 0.0, -7.6], facing=-52, look="golem", set_name=VUMB, cut=True)
    f.shot("41", set_name=VUMB, scene=True, subject="two:kid,golem", shot="two_shot", fit=False,
        card="Mom & Kid walk freely together under umbrella shade; Golem bends & hands Kid Poppy #3!",
        figs={
            "kid": f.walk("kid", [-2.2, 0.0, 1.6], frames=68, set_name=VUMB, look="golem", facing=-50),
            "mum": f.walk("mum", [-2.3, 0.0, 0.5], frames=68, set_name=VUMB, look="kid", facing=-52),
            "golem": {"at": [-0.2, 0.0, 1.2], "facing": 95, "look": "kid"},
            "vk1": {"at": [5.2, 0.0, -4.0], "facing": 15, "look": "kid"},
            "vk2": {"at": [5.0, 0.0, 4.2], "facing": 155, "look": "kid"},
            "vk3": {"at": [7.5, 0.0, -3.2], "facing": 45, "look": "kid"},
            "vk4": {"at": [7.2, 0.0, 3.6], "facing": 125, "look": "kid"},
            "trader": {"at": [9.2, 0.0, -1.0], "facing": 95, "look": "kid"},
        },
        props=[{"id": "pop-g4", "item": "poppy", "heldBy": "golem"}, {"id": "pop-k3", "item": "poppy", "heldBy": "kid"}],
        acts={
            "golem": [{"kind": "reach", "f": "@handed", "target": [-2.2, 0.85, 1.6], "len": 35}],
            "kid": [{"kind": "bounce", "f": "@poppy", "n": 2, "every": 12, "hop": 0.25}, {"kind": "expr", "f": "@poppy", "expr": "happy"}],
            "mum": [{"kind": "nod", "f": 18, "len": 30}, {"kind": "expr", "f": "@Mom", "expr": "happy"}],
            "vk1": [{"kind": "wave", "f": 8, "side": "r", "len": 45}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "vk2": [{"kind": "bounce", "f": 12, "n": 3, "every": 14, "hop": 0.2}, {"kind": "expr", "f": 6, "expr": "happy"}],
            "vk3": [{"kind": "bounce", "f": 14, "n": 4, "every": 14, "hop": 0.25}],
            "vk4": [{"kind": "bounce", "f": 20, "n": 4, "every": 14, "hop": 0.25}],
            "trader": [{"kind": "nod", "f": 10, "len": 35}, {"kind": "expr", "f": 8, "expr": "happy"}],
        },
        raw={
            "held": {"golem": [{"f": 0, "item": "pop-g4"}, {"f": "@poppy", "item": None}],
                     "kid": [{"f": 0, "item": None}, {"f": "@poppy", "item": "pop-k3", "pop": True}]},
            "glints": [{"actor": "kid", "f": "@poppy"}],
        },
        sub_shots=[
            {"shot": "wide", "size": "wide", "sizeTo": "wide", "subject": "kid", "start": 0, "end": "@Golem", "azimuth": 24, "azimuthTo": 4, "elevation": 9, "fov": 58, "fovTo": 56, "headroom": 0.28, "min_d": 5.5},
            {"shot": "wide", "move": "cut", "subject": "two:kid,golem", "start": "@Golem", "end": "end", "azimuth": 6, "azimuthTo": -10, "elevation": 8, "fov": 58, "fovTo": 58, "headroom": 0.28},
        ])

    # 42 (5.23s w/ 1.8s post-TTS tail -> sub_shots!) Warm behind-shot walking East into joyful umbrella crowd -> fadeBlack AFTER TTS ends!
    f.shot("42", set_name=VUMB, subject="two:kid,mum", shot="wide", fit=False,
        card="Wholesome finale behind-shot: Mom, Kid & Golem walk into joyful umbrella square while town jumps in joy, then clean fadeBlack!",
        figs={
            "kid": f.walk("kid", [1.5, 0.0, 1.6], frames=85, set_name=VUMB, look="golem", facing=-90),
            "mum": f.walk("mum", [0.4, 0.0, 0.4], frames=85, set_name=VUMB, look="kid", facing=-90),
            "golem": f.walk("golem", [3.4, 0.0, 1.0], frames=85, set_name=VUMB, look="vk2", facing=-86),
            "vk1": {"at": "prev", "facing": 15, "look": "kid"},
            "vk2": {"at": "prev", "facing": 155, "look": "kid"},
            "vk3": {"at": "prev", "facing": 45, "look": "kid"},
            "vk4": {"at": "prev", "facing": 125, "look": "kid"},
            "trader": {"at": "prev", "facing": 95, "look": "kid"},
        },
        props=[{"id": "pop-k3", "item": "poppy", "heldBy": "kid"}],
        acts={
            "vk1": [{"kind": "bounce", "f": 4, "n": 6, "every": 14, "hop": 0.25}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "vk2": [{"kind": "bounce", "f": 8, "n": 6, "every": 14, "hop": 0.28}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "vk3": [{"kind": "bounce", "f": 2, "n": 7, "every": 13, "hop": 0.30}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "vk4": [{"kind": "bounce", "f": 6, "n": 7, "every": 13, "hop": 0.30}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "trader": [{"kind": "wave", "f": 10, "side": "r", "len": 50}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "kid": [{"kind": "nod", "f": 12, "len": 40}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "mum": [{"kind": "nod", "f": 16, "len": 40}, {"kind": "expr", "f": 4, "expr": "happy"}],
        },
        compose={"see": [{"id": "mum"}, {"id": "kid"}, {"id": "golem"}]},
        raw={
            "fadeBlack": [[0, 0.0], ["@hide", 0.0], ["end-24", 0.0], ["end", 1.0]],
        },
        sub_shots=[
            {"shot": "follow_rear", "size": "wide", "sizeTo": "wide", "subject": f.point([0.5, 0.0, 1.0], h=2.6, facing=-90, min_d=7.2), "start": 0, "end": "@hide", "azimuth": 168, "azimuthTo": 176, "elevation": 10, "fov": 58, "fovTo": 56, "headroom": 0.28},
            {"shot": "wide", "size": "wide", "sizeTo": "wide", "subject": f.point([2.2, 0.0, 1.2], h=2.6, facing=-90, min_d=7.2), "start": "@hide", "end": "end", "azimuth": 174, "azimuthTo": 182, "elevation": 11, "fov": 58, "fovTo": 56, "headroom": 0.28},
        ])

    f.write(proj_dir)
    if f._nudges:
        print(f"[filmkit] {len(f._nudges)} placement adjustment(s):")
        for n in f._nudges:
            print(f"  - {n}")


if __name__ == "__main__":
    build(PROJ)
