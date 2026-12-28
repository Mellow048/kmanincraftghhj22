#!/usr/bin/env python3
"""
beatkit.py — Declarative Beat-First Minecraft Short Compiler (Kmanincraft v4).

Why this exists:
  Weak (sub-30/40 AA) models fail when forced to write 1,000+ lines of raw 3D coordinates,
  manual cam2 math, bkey/bx dicts, and @word plumbing across 5 separate files.
  With BeatKit, an author writes ONE compact `story.py` (~60-120 lines) pairing each spoken
  line with its exact visible Minecraft action, prop, mob, sign, and mood.

  `beatkit.py` validates narration<->visual sync BEFORE generating code, then emits clean,
  standalone, human-readable:
    - narration.md
    - sound.json
    - anim/project.json
    - sets/build_sets.py   (built from verified `templates/reusable/set_builders.py`)
    - anim/build_autokey.py (built from `safecraft.ShotBuilder` + `prefabs`)
    - review.md skeleton   (truthful DRAFT — never claims PASS!)

Usage:
  python3 scripts/beatkit.py check projects/<slug>/story.py
  python3 scripts/beatkit.py build projects/<slug>/story.py [--no-register] [--no-run]
  python3 scripts/beatkit.py new "In This Town, I Am The Only Snow Golem" --topic in-this-town
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import director_contract as dc  # noqa: E402
from prefabs import CAST_PRESETS  # noqa: E402
from safecraft import TOPIC_CONFIGS  # noqa: E402

# ---------------------------------------------------------------------------
# Valid vocabularies (grounded directly in templates/reusable/ & cam_director)
# ---------------------------------------------------------------------------

SCENE_BUILDERS: dict[str, str] = {
    "organic_village": "build_organic_village",
    "town_porch": "build_town_porch_and_doors",
    "house_interior": "build_house_interior",
    "cavern_village": "build_cavern_village",
    "smp_spawn": "build_smp_spawn_plaza",
    "storytime_bedroom": "build_storytime_bedroom",
}

DEFAULT_SPOTS: dict[str, dict[str, list[float]]] = {
    "organic_village": {
        "center": [1.0, 0.0, 4.8],
        "left": [-1.8, 0.0, 4.8],
        "right": [3.6, 0.0, 4.8],
        "far_left": [-14.0, 0.0, 4.2],
        "far_right": [12.5, 0.0, 4.6],
        "well_front": [1.5, 0.0, 2.6],
        "door_at": [-19.0, 0.0, 0.0],
        "door_front": [-19.0, 0.0, 2.2],
        "east_door": [13.0, 0.0, 0.0],
        "east_front": [13.0, 0.0, 2.2],
        "table_top": [1.5, 0.0, 2.6],
        "mud_pool": [-14.0, 0.0, 1.5],
        "sign_at": [1.5, 2.35, 0.05],
    },
    "town_porch": {
        "center": [2.5, 0.0, 4.8],
        "left": [-0.5, 0.0, 4.8],
        "right": [5.5, 0.0, 4.8],
        "far_left": [-11.5, 0.0, 4.8],
        "far_right": [11.5, 0.0, 4.8],
        "door_at": [-5.0, 0.0, -1.0],
        "door_front": [-4.5, 0.0, 1.4],
        "porch_rail": [-1.5, 1.02, 1.5],
        "post_door": [8.0, 0.0, 0.0],
        "post_front": [8.5, 0.0, 1.8],
        "table_top": [15.5, 1.0, -0.5],
        "table_front": [15.5, 0.0, 1.6],
        "sign_at": [2.5, 2.35, 0.05],
    },
    "house_interior": {
        "center": [34.0, 0.0, -0.5],
        "left": [32.2, 0.0, -0.5],
        "right": [35.8, 0.0, -0.5],
        "far_left": [30.8, 0.0, 0.8],
        "far_right": [37.0, 0.0, 0.8],
        "table_top": [36.0, 1.0, -1.5],
        "chest_at": [32.0, 0.0, -4.0],
        "bed": [32.0, 0.0, -3.5],
        "sign_at": [34.0, 2.35, -3.9],
    },
    "cavern_village": {
        "center": [0.0, 0.0, 2.5],
        "left": [-3.0, 0.0, 2.5],
        "right": [3.0, 0.0, 2.5],
        "far_left": [-9.0, 0.0, 2.2],
        "far_right": [9.0, 0.0, 2.2],
        "table_top": [0.0, 0.0, 0.2],
        "sign_at": [0.0, 2.5, -2.0],
    },
    "smp_spawn": {
        "center": [0.5, 0.0, 4.8],
        "left": [-2.5, 0.0, 4.8],
        "right": [3.5, 0.0, 4.8],
        "far_left": [-10.0, 0.0, 4.5],
        "far_right": [12.0, 0.0, 4.5],
        "door_at": [14.0, 0.0, 0.0],
        "door_front": [14.0, 0.0, 2.2],
        "table_top": [0.5, 0.0, 2.4],
        "sign_at": [0.5, 2.35, 0.05],
    },
    "storytime_bedroom": {
        "center": [1.2, 0.0, 0.6],
        "left": [-1.2, 0.0, 0.6],
        "right": [3.2, 0.0, 0.6],
        "far_left": [-3.2, 0.0, 1.2],
        "far_right": [4.2, 0.0, 1.2],
        "desk_top": [-1.5, 1.0, 0.5],
        "table_top": [2.0, 1.0, -1.5],
        "sign_at": [0.5, 2.35, -3.9],
    },
}

SAFE_FRONT_PRESETS = ["three_quarter", "two_shot", "wide", "medium", "low_angle", "high_angle", "birds_eye", "crane_dive", "macro_spectacle", "pull_back"]
HOOK_PRESETS = {"three_quarter", "two_shot", "wide", "establishing", "low_angle", "crane_dive", "birds_eye", "sky_jump"}
DOC_OPENERS_RE = re.compile(
    r"^\s*(?:today\s+(?:we|i)|in\s+this\s+video|have\s+you\s+ever\s+wondered|did\s+you\s+know|welcome\s+back|let'?s\s+talk\s+about)\b",
    re.I,
)
ABSTRACT_HOOK_RE = re.compile(
    r"\b(?:expected|truth|apology|apologies|promise|promises|forgive|forgiveness|worth|destiny|honor|honour|secret\s+rule)\b",
    re.I,
)
CONCRETE_MC_RE = re.compile(
    r"\b(?:creeper|enderman|zombie|skeleton|slime|spider|golem|cat|kitten|dog|wolf|puppy|pig|cow|sheep|chicken|bat|villager|"
    r"player|pumpkin|bread|loaf|lantern|torch|flower|poppy|rose|mud|sun|rain|water|lava|chest|door|bed|bridge|hole|tower|"
    r"sword|emerald|diamond|gold|iron|apple|fish|book|key|bell|hat|scarf|basket|clock|mirror|glass|snow|desert|cave)\b",
    re.I,
)
MONTAGE_RE = re.compile(r"\b(?:all\s+day|every\s+day|every\s+morning|every\s+night|week\s+after\s+week|for\s+days)\b", re.I)
BELL_SILENT_RE = re.compile(
    r"\b(?:stays?\s+silent|stayed\s+silent|dead\s+still|goes?\s+slack|went\s+slack|"
    r"never\s+(?:rings?|chimes?)|doesn'?t\s+(?:ring|chime)|didn'?t\s+(?:ring|chime)|"
    r"nothing\s+happens|just\s+creaks?)\b|^\s*nothing\.",
    re.I,
)
NIGHT_TEXT_RE = re.compile(r"\b(?:every\s+(?:single\s+)?night|midnight|dark\s+night|late\s+at\s+night|tonight|pitch\s+black)\b", re.I)
DAY_CONTRAST_RE = re.compile(r"\b(?:day|daylight|morning|dawn|sunrise|noon|afternoon|yesterday|bright\s+sun)\b", re.I)
BRIGHT_DAY_TEXT_RE = re.compile(r"\b(?:bright\s+sun(?:light)?|at\s+noon|midday|broad\s+daylight|every\s+morning)\b", re.I)
NIGHT_CONTRAST_RE = re.compile(r"\b(?:night|dark|midnight|evening|storm)\b", re.I)
OUTDOOR_RAIN_RE = re.compile(r"\b(?:rain\s+pours?|pouring\s+rain|in\s+the\s+rain|into\s+the\s+(?:rain|storm)|thunder\s+rattles?|soaked\s+and\s+shivering)\b", re.I)
SOMBER_WALK_RE = re.compile(
    r"\b(?:stumbles?|stumbled|limps?|limped|creeps?|crept|sneaks?|sneaked|trudges?|trudged|"
    r"drags?|dragged|storm|rain|howls?|cold|shiver(?:s|ing)?|dark|step(?:s|ped)?\s+out|"
    r"silently|quietly|sad|alone|hesitates?|slowly)\b",
    re.I,
)
HOLD_ITEM_VERBS_RE = re.compile(r"\b(?:holds?|held|cradles?|cradled|carries|carried|bites?|bit|eats?|ate)\b", re.I)
EAT_ITEM_VERBS_RE = re.compile(r"\b(?:bites?|bit|eats?|ate)\b", re.I)
LOSS_VERBS_RE = re.compile(
    r"\b(?:lost|dropped|removed|took(?:\s+off)?|takes?(?:\s+off)?|gave|stolen|stole|fell\s+off|"
    r"ripped|burned|burnt|left|sold|traded|broke|broken|gone|melted|vanished|disappeared|"
    r"grabbed|snatched|hid|handed|passed|borrowed|lent|tossed|swapped)\b",
    re.I,
)
BELL_POSITIVE_RING_RE = re.compile(
    r"\b(?:(?:finally|now|then|tonight|actually|suddenly)\s+(?:\w+\s+){0,2}(?:rings?|chimes?|tolls?)|"
    r"(?:rings?|chimes?|tolls?)\s+(?:out|loudly|softly|again|for\s+(?:me|her|him|us|them|everyone|someone))|"
    r"began\s+to\s+(?:ring|chime|sway)|begins\s+to\s+(?:ring|chime|sway))\b",
    re.I,
)


def _is_bell_silent_text(say: str) -> bool:
    """Return True when narration asserts the bell stays silent/still/slack without later ringing."""
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", str(say or "").strip()) if p.strip()]
    if not parts:
        return False
    last_silent = -1
    last_positive = -1
    for i, part in enumerate(parts):
        if BELL_SILENT_RE.search(part):
            last_silent = i
        if BELL_POSITIVE_RING_RE.search(part):
            last_positive = i
    return last_silent >= 0 and last_silent >= last_positive
CONTRADICTION_NOUNS = (
    "coat", "hat", "scarf", "key", "lantern", "loaf", "bread", "lamp", "shoe", "shoes",
    "boots", "cloak", "jacket", "mask", "umbrella", "map", "book", "bag", "ring", "flower",
    "poppy", "sword",
)
OUTDOOR_SCENE_KINDS = {"organic_village", "town_porch", "smp_spawn"}


def _is_homograph_verb(noun: str, say: str, m: re.Match[str]) -> bool:
    """Return True when a noun regex hit is actually a verb/adjective (e.g. 'bell rings', 'sun rose', 'door swings')."""
    before = say[max(0, m.start() - 32):m.start()].lower()
    after = say[m.end():min(len(say), m.end() + 28)].lower()
    if noun == "ring":
        # Never hide an explicit jewel/object ring ("a gold ring beside the bell").
        is_object_ring = bool(re.search(
            r"\b(?:a|an|the|my|his|her|their|this|that|gold|golden|silver|wedding|diamond|iron|copper|brass|tiny|old|shiny)\s+$",
            before,
        )) and not re.search(r"^\s+(?:out|loudly|softly|again|once|twice|every|all|when|for|over|across|through)\b", after)
        if is_object_ring and not re.search(r"\b(?:bell|bells|alarm|phone|chime|belfry|gong)s?\s+$", before):
            return False
        if re.search(r"\b(?:bell|bells|alarm|phone|chime|belfry|gong)s?\s+(?:only|never|always|barely|just|still|will|would|can|can't|couldn't|didn't|doesn't|finally|loudly|softly)?\s*$", before):
            return True
        if re.search(r"\b(?:only|never|always|barely|just|still|to|will|would|can|can't|couldn't|didn't|doesn't|it|loudly|finally|even|then|starts?\s+to|started\s+to|begins?\s+to|began\s+to)\s+$", before):
            return True
        if re.search(r"^\s+(?:out|loudly|softly|again|once|twice|every|all|when|for|over|across|through)\b", after):
            return True
    elif noun == "rose":
        if re.search(r"\b(?:i|he|she|we|they|it|sun|moon|smoke|water|wind|crowd|tide|fog|dust|hero|boy|girl|dad|mom|golem|king|queen|villager)\s+$", before):
            return True
        if re.search(r"^\s+(?:up|from|to|into|above|over|slowly|quickly|early|high|again|out|back)\b", after):
            return True
    elif noun == "swing":
        if re.search(r"\b(?:door|doors|gate|gates|bell|bells|sword|arm|arms|bat|axe|hammer|rope|to|will|would|can|let|begins?\s+to|began\s+to|starts?\s+to|started\s+to)\s+$", before):
            return True
        if re.search(r"^\s+(?:open|shut|wide|back|away|around|at|by|hard|slowly|high|in|out|down|up|my|his|her|their|its)\b", after):
            return True
    elif noun == "paintbrush":
        if m.group(0).lower().startswith("brush"):
            if re.search(r"\b(?:i|he|she|we|they|it|to|will|would)\s+$", before):
                return True
            if re.search(r"^\s+(?:past|off|away|against|aside|out|back)\b", after):
                return True
    elif noun == "key":
        if re.search(r"^\s+(?:moment|clue|rule|reason|part|detail|word|line|question|thing|difference|piece|step)\b", after):
            return True
    return False


def _short_card(mood: str, say: str, limit: int = 60) -> str:
    txt = " ".join(str(say or "").split())
    if len(txt) <= limit:
        return f"{mood}: {txt}"
    cut = txt[:limit].rsplit(" ", 1)[0].rstrip(",;:-")
    if len(cut) < limit // 2:
        cut = txt[:limit].rstrip()
    return f"{mood}: {cut}..."

# Concrete narration nouns that MUST be visibly backed by a real item/mob/door/chest/set feature.
# Note: fake tags=["bread"] are NEVER accepted here — only real props, cast mobs, doors, chests, or sets.
NOUN_REQUIREMENTS: list[tuple[str, re.Pattern[str], str]] = [
    ("bread", re.compile(r"\b(?:bread|loafs?|loaves)\b", re.I), "item"),
    ("apple", re.compile(r"\bapples?\b", re.I), "item"),
    ("emerald", re.compile(r"\bemeralds?\b", re.I), "item"),
    ("diamond", re.compile(r"\bdiamonds?\b", re.I), "item"),
    ("flower", re.compile(r"\b(?:flowers?|popp(?:y|ies)|dandelions?)\b", re.I), "item"),
    ("rose", re.compile(r"\b(?:rose|roses)\b", re.I), "prop_builder"),
    ("paper_bird", re.compile(r"\bpaper\s+birds?\b", re.I), "prop_builder"),
    ("lantern", re.compile(r"\blanterns?\b", re.I), "item"),
    ("torch", re.compile(r"\btorch(?:es)?\b", re.I), "item"),
    ("sword", re.compile(r"\bswords?\b", re.I), "item"),
    ("book", re.compile(r"\bbooks?\b", re.I), "item"),
    ("pumpkin", re.compile(r"\bpumpkins?\b", re.I), "item"),
    ("key", re.compile(r"\bkeys?\b", re.I), "item"),
    ("fish", re.compile(r"\bfish\b", re.I), "item"),
    ("door", re.compile(r"\bdoors?\b", re.I), "door"),
    ("chest", re.compile(r"\bchests?\b", re.I), "chest"),
    ("bell", re.compile(r"\bbells?\b", re.I), "bell"),
    ("alarm_clock", re.compile(r"\b(?:alarm\s+clocks?|alarms?|clocks?)\b", re.I), "prop_builder"),
    ("bucket", re.compile(r"\bbuckets?\b", re.I), "prop_builder"),
    ("paintbrush", re.compile(r"\b(?:paint\s*brush(?:es)?|brush(?:es)?)\b", re.I), "prop_builder"),
    ("frame", re.compile(r"\b(?:picture\s+frames?|frames?|pictures?|photos?|photographs?)\b", re.I), "prop_builder"),
    ("cake", re.compile(r"\bcakes?\b", re.I), "prop_builder"),
    ("lamp", re.compile(r"\blamps?\b", re.I), "prop_builder"),
    ("plate", re.compile(r"\bplates?\b", re.I), "prop_builder"),
    ("swing", re.compile(r"\bswings?\b", re.I), "prop_builder"),
    ("bed", re.compile(r"\bbeds?\b", re.I), "prop_builder"),
    ("mirror", re.compile(r"\bmirrors?\b", re.I), "prop_builder"),
    ("map", re.compile(r"\bmaps?\b", re.I), "prop_builder"),
    ("ring", re.compile(r"\brings?\b", re.I), "prop_builder"),
    ("rope", re.compile(r"\bropes?\b", re.I), "prop_builder"),
    ("ladder", re.compile(r"\bladders?\b", re.I), "prop_builder"),
    ("vase", re.compile(r"\bvases?\b", re.I), "prop_builder"),
    ("letter", re.compile(r"\bletters?\b", re.I), "prop_builder"),
    ("basket", re.compile(r"\bbaskets?\b", re.I), "prop_builder"),
    ("potion", re.compile(r"\bpotions?\b", re.I), "prop_builder"),
    ("bottle", re.compile(r"\bbottles?\b", re.I), "prop_builder"),
    ("dog", re.compile(r"\b(?:stray\s+dogs?|dogs?|pupp(?:y|ies)|hounds?|wol(?:f|ves))\b", re.I), "mob:wolf"),
    ("cat", re.compile(r"\b(?:stray\s+cats?|cats?|kittens?)\b", re.I), "mob:cat"),
    ("creeper", re.compile(r"\bcreepers?\b", re.I), "mob:creeper"),
    ("enderman", re.compile(r"\benderm[ae]n\b", re.I), "mob:enderman"),
    ("zombie", re.compile(r"\bzombies?\b", re.I), "mob:zombie"),
    ("skeleton", re.compile(r"\bskeletons?\b", re.I), "mob:skeleton"),
    ("piglin", re.compile(r"\bpiglins?\b", re.I), "mob:piglin"),
    ("golem", re.compile(r"\bgolems?\b", re.I), "mob:iron_golem"),
]

VALID_ITEM_ALIASES: dict[str, str] = {
    "bread": "bread",
    "loaf": "bread",
    "apple": "apple",
    "emerald": "emerald",
    "diamond": "diamond",
    "flower": "poppy",
    "poppy": "poppy",
    "dandelion": "dandelion",
    "lantern": "lantern",
    "soul_lantern": "soul_lantern",
    "torch": "torch",
    "sword": "iron_sword",
    "iron_sword": "iron_sword",
    "wooden_sword": "wooden_sword",
    "book": "book",
    "pumpkin": "carved_pumpkin",
    "carved_pumpkin": "carved_pumpkin",
    "key": "tripwire_hook",
    "fish": "cod",
    "cod": "cod",
    "cookie": "cookie",
    "wheat": "wheat",
    "bone": "bone",
    "paper": "paper",
    "potion": "potion",
    "bundle": "bundle",
    "compass": "compass",
    "stick": "stick",
}

PROP_BUILDER_MAP: dict[str, str] = {
    "bed": "visible_bed",
    "chest": "visible_chest",
    "vase": "visible_vase",
    "letter": "visible_letter",
    "potion": "visible_potion",
    "bottle": "visible_potion",
    "basket": "visible_basket",
    "key": "visible_key",
    "ring": "visible_ring",
    "rope": "visible_rope",
    "ladder": "visible_ladder",
    "mirror": "visible_mirror",
    "clock": "visible_clock",
    "alarm": "visible_alarm_clock",
    "alarm_clock": "visible_alarm_clock",
    "bucket": "visible_bucket",
    "brush": "visible_paintbrush",
    "paintbrush": "visible_paintbrush",
    "frame": "visible_frame",
    "picture": "visible_frame",
    "photo": "visible_frame",
    "cake": "visible_cake",
    "lamp": "visible_lamp",
    "plate": "visible_plate",
    "swing": "visible_swing",
    "map": "visible_map",
    "paper_bird": "visible_paper_bird",
    "rose": "visible_rose_bush",
}

# Approximate X footprint widths (meters) matching templates/reusable/props.py so multi-prop beats never overlap.
PROP_WIDTHS: dict[str, float] = {
    "bed": 0.95,
    "chest": 0.92,
    "vase": 0.46,
    "letter": 0.52,
    "basket": 0.58,
    "key": 0.28,
    "ring": 0.28,
    "rope": 0.18,
    "ladder": 0.66,
    "mirror": 0.86,
    "clock": 0.70,
    "alarm": 0.58,
    "alarm_clock": 0.58,
    "bucket": 0.68,
    "brush": 0.64,
    "paintbrush": 0.64,
    "frame": 1.40,
    "picture": 1.40,
    "photo": 1.40,
    "cake": 0.98,
    "lamp": 0.76,
    "plate": 0.90,
    "swing": 1.60,
    "map": 0.92,
    "paper_bird": 0.94,
    "rose": 1.00,
}

# Max symmetric X width (meters) safe on each raised-table scene (floor y=0.0 scenes have no limit).
TABLE_MAX_WIDTHS: dict[str, float] = {
    "town_porch": 3.0,        # x=14..17 counter centered around table_top.x=15.5 (left edge 14.0)
    "house_interior": 2.0,    # 2-block oak_slab_top table (kx..kx+1)
    "storytime_bedroom": 2.0, # 2-block oak_slab_top table (kx..kx+1)
}
PROP_GAP = 0.14
FLOOR_SPILL_DZ = 2.6  # open +Z floor well clear of table, chairs, house_interior right/kitchen_front, and town_porch table_front


def _canonical_prop_key(name: str) -> str:
    pl = name.lower()
    if pl in PROP_BUILDER_MAP:
        return PROP_BUILDER_MAP[pl]
    return VALID_ITEM_ALIASES.get(pl, pl)


def _spoken_at_word_aliases(at_word: str, say: str) -> list[str]:
    """Return spoken alias words matching an invalid `at=` anchor (reverse lookup on VALID_ITEM_ALIASES & PROP_BUILDER_MAP).

    Also matches common irregular English plural/singular forms (`loaf` <-> `loaves`, `poppy` <-> `poppies`)
    and returns the exact token present in `say` so copying the suggested `at="..."` passes on the first try.
    """
    raw_at = re.sub(r"[^a-z0-9_']+", "", at_word.strip().lstrip("@").split("-", 1)[0].split("+", 1)[0].lower())
    bare_at = raw_at.replace("_", "")
    if not raw_at and not bare_at:
        return []
    groups: list[set[str]] = [{raw_at}] if raw_at and "_" not in raw_at else []
    item_buckets: dict[str, set[str]] = {}
    for k, v in VALID_ITEM_ALIASES.items():
        bucket = item_buckets.setdefault(v, {v})
        bucket.add(k)
    for canon, bucket in item_buckets.items():
        if raw_at in bucket or bare_at in bucket or raw_at == canon or bare_at == canon:
            groups.append(bucket)
    prop_buckets: dict[str, set[str]] = {}
    for k, fn in PROP_BUILDER_MAP.items():
        prop_buckets.setdefault(fn, set()).add(k)
    for bucket in prop_buckets.values():
        if raw_at in bucket or bare_at in bucket:
            groups.append(bucket)
    say_tokens = [tok for tok in dc.cue_words(say) if tok]
    say_token_set = set(say_tokens)

    def _irreg_forms(word: str) -> list[str]:
        forms: list[str] = []
        if word.endswith("fe") and len(word) >= 3:
            forms.append(word[:-2] + "ves")
        elif word.endswith("f") and len(word) >= 3:
            forms.append(word[:-1] + "ves")
        if word.endswith("ves") and len(word) >= 4:
            forms.extend([word[:-3] + "f", word[:-3] + "fe"])
        if word.endswith("y") and len(word) >= 3 and word[-2] not in "aeiou":
            forms.append(word[:-1] + "ies")
        if word.endswith("ies") and len(word) >= 4:
            forms.append(word[:-3] + "y")
        return forms

    candidates: list[str] = []
    seen: set[str] = set()
    for bucket in groups:
        for cand in sorted(bucket):
            if "_" in cand:
                continue
            if cand != raw_at and cand != bare_at and cand not in seen and dc.word_present(cand, say):
                seen.add(cand)
                candidates.append(cand)
            for form in _irreg_forms(cand):
                if form in say_token_set and form != raw_at and form != bare_at and form not in seen and dc.word_present(form, say):
                    seen.add(form)
                    candidates.append(form)
    return candidates


def _active_beat_props(beat: Beat) -> list[str]:
    """Return deduplicated static/block props (skipping items/aliases animated by pickup/handoff/drop)."""
    kind = (beat.action or {}).get("do")
    action_item = str((beat.action or {}).get("item") or "").lower()
    action_canon = VALID_ITEM_ALIASES.get(action_item, action_item) if action_item else ""
    active: list[str] = []
    seen_keys: set[str] = set()
    for pname in beat.props:
        pl = pname.lower()
        if kind in ("pickup", "handoff", "drop") and (
            pl == action_item or VALID_ITEM_ALIASES.get(pl, pl) == action_canon
        ):
            continue
        if pl in PROP_BUILDER_MAP or pl in VALID_ITEM_ALIASES:
            ck = _canonical_prop_key(pl)
            if ck in seen_keys:
                continue
            seen_keys.add(ck)
            active.append(pl)
    return active


def _layout_beat_props(active_props: list[str], scene_kind: str) -> tuple[list[tuple[str, float, bool]], str | None]:
    """Pack beat props onto the table without overlap; spill widest overflow onto floor y=0.0 on narrow raised tables.

    Returns (placements, warning_msg) where each placement is (prop_name, dx, on_floor_spill).
    """
    if not active_props:
        return [], None
    table_y = float(DEFAULT_SPOTS.get(scene_kind, {}).get("table_top", [0.0, 0.0, 0.0])[1])
    max_w = TABLE_MAX_WIDTHS.get(scene_kind) if table_y > 0.0 else None

    table_items: list[tuple[str, float]] = []
    floor_items: list[tuple[str, float]] = []
    if max_w is None:
        table_items = [(pl, PROP_WIDTHS.get(pl, 0.42)) for pl in active_props]
    else:
        indexed = [(i, pl, PROP_WIDTHS.get(pl, 0.42)) for i, pl in enumerate(active_props)]
        # Keep smaller tabletop props on the raised table and spill the widest prop(s) to floor y=0.0.
        table_idxs: set[int] = set()
        used_w = 0.0
        for i, _pl, pw in sorted(indexed, key=lambda t: (t[2], t[0])):
            added = pw if not table_idxs else (PROP_GAP + pw)
            if used_w + added <= max_w + 1e-6:
                table_idxs.add(i)
                used_w += added
        table_items = [(pl, pw) for i, pl, pw in indexed if i in table_idxs]
        floor_items = [(pl, pw) for i, pl, pw in indexed if i not in table_idxs]

    def _center(items: list[tuple[str, float]], on_floor: bool) -> list[tuple[str, float, bool]]:
        if not items:
            return []
        total_w = sum(pw for _, pw in items) + PROP_GAP * max(0, len(items) - 1)
        cursor_x = -total_w / 2.0
        out: list[tuple[str, float, bool]] = []
        for pl, pw in items:
            dx = round(cursor_x + pw / 2.0, 2)
            cursor_x += pw + PROP_GAP
            out.append((pl, dx, on_floor))
        return out

    placements = _center(table_items, False) + _center(floor_items, True)
    warn_msg = None
    if floor_items and max_w is not None:
        raw_total = sum(PROP_WIDTHS.get(pl, 0.42) for pl in active_props) + PROP_GAP * max(0, len(active_props) - 1)
        spilled = [pl for pl, _ in floor_items]
        warn_msg = (
            f"TABLE_PROP_OVERFLOW: props {active_props} span {raw_total:.2f}m on '{scene_kind}' "
            f"raised table (max {max_w:.1f}m); spilling {spilled} onto floor y=0.0 in front of table."
        )
    return placements, warn_msg


REACT_TO_ACT: dict[str, tuple[str, str | None]] = {
    "wave": ("wave", "happy"),
    "nod": ("nod", "happy"),
    "shake": ("headShake", "sad"),
    "headShake": ("headShake", "sad"),
    "point": ("point", None),
    "shrug": ("shrug", "worried"),
    "sit": ("sit", "sad"),
    "kneel": ("kneel", "sad"),
    "happy": ("bounce", "happy"),
    "sad": ("headDrop", "sad"),
    "worried": ("headShake", "worried"),
    "scared": ("panicJump", "shock"),
    "angry": ("point", "angry"),
    "happy_tears": ("patChest", "happy_tears"),
    "surprised": ("doubleTake", "shock"),
    "look_up": ("lookUp", None),
    "hold_close": ("lift", "happy"),
    "cradle": ("lift", "happy"),
    "eat": ("nod", "happy"),
    "bite": ("nod", "happy"),
    "present": ("palms", "happy"),
    "reach": ("reach", None),
    "lean_hug": ("lean", "happy"),
    "crouch_player": ("crouch", None),
    "stare": ("headDrop", "worried"),
    "talk": ("talk", None),
}

ARMLESS_PRESETS = {"creeper", "creeper_kid", "cat_red", "cat_tabby", "cat_black", "cat_calico", "cat_siamese", "cat_white", "stray_cat", "wolf", "stray_dog", "pig", "bat"}
NON_PLAYER_NO_CROUCH = {
    "iron_golem", "golem_crack_low", "golem_crack_med", "golem_crack_high",
    "villager_kid", "villager_farmer", "villager_librarian", "villager_cleric",
    "villager_butcher", "villager_desert", "villager_taiga", "villager_savanna",
    "villager_snow", "villager_swamp", "villager_nitwit", "villager_blacksmith",
    "zombie_villager", "zombie_villager_kid", "pillager", "vindicator", "wandering_trader",
    "creeper", "creeper_kid", "enderman", "skeleton", "zombie", "zombie_kid",
} | ARMLESS_PRESETS

VALID_SFX_DEFAULTS = {
    "pickup": "pop",
    "handoff": "pop",
    "drop": "drop",
    "open_door": "creak",
    "open_chest": "place",
    "crowd_flee": "whoosh",
    "cheer": "cheer",
    "defend": "hit",
    "reveal_up": "sparkle",
    "bell": "bell",
}


# ---------------------------------------------------------------------------
# Public Declarative API (import these in projects/<slug>/story.py)
# ---------------------------------------------------------------------------

@dataclass
class SceneSpec:
    kind: str
    sky: str = "day"
    mud_pen: bool = False
    fog_near: int = 20
    fog_far: int = 52
    backdrop_seed: int = 19


@dataclass
class Beat:
    say: str
    scene: str
    action: dict[str, Any]
    actors: list[str] | None = None
    props: list[str] = field(default_factory=list)
    bubble: str | None = None
    sign: str | None = None
    mood: str = "town"  # town | sad | mercy | reveal | tense | hope | explain
    pause: float = 0.0
    silence: bool = False  # explicit reveal silence (>0.43s allowed)
    shot: str | None = None
    clip: str | None = None
    sfx: str | None = None
    rain: bool = False
    focus: str | None = None
    # Frame a named thing (a spot in the set: "door_at", "porch_step", "sign_at") instead of a face.
    # Use when the line names a place or object and the camera would otherwise hold an actor.
    place: str | None = None
    montage_beats: list[dict[str, Any]] | None = None


@dataclass
class BeatFilm:
    title: str
    topic: str
    premise: str
    cost_act: str
    payoff: str
    cast: dict[str, str]
    scenes: dict[str, SceneSpec]
    beats: list[Beat]
    hook_rule: str = ""
    witness: str = ""
    setup_payoff: list[tuple[str, str]] = field(default_factory=list)


# --- 1-line action helpers ---
def talk(who: str, to: str | None = None, *, expr: str | None = None) -> dict[str, Any]:
    return {"do": "talk", "who": who, "to": to, "expr": expr}


def walk(who: str, dst: str = "center", *, src: str = "prev", to: str | None = None, expr: str | None = None) -> dict[str, Any]:
    return {"do": "walk", "who": who, "src": src, "dst": dst, "to": to, "expr": expr}


def run(who: str, dst: str = "right", *, src: str = "prev", to: str | None = None, expr: str | None = None) -> dict[str, Any]:
    return {"do": "run", "who": who, "src": src, "dst": dst, "to": to, "expr": expr}


def react(who: str, kind: str = "wave", *, target: str | None = None, expr: str | None = None) -> dict[str, Any]:
    return {"do": "react", "who": who, "kind": kind, "target": target, "expr": expr}


def crowd_flee(who_list: list[str], from_who: str, *, at: str | None = None) -> dict[str, Any]:
    return {"do": "crowd_flee", "who_list": list(who_list), "from_who": from_who, "at": at}


def pickup(who: str, item: str, *, at: str | None = None, spot: str = "table_top") -> dict[str, Any]:
    return {"do": "pickup", "who": who, "item": item, "at": at, "spot": spot}


def handoff(giver: str, receiver: str, item: str, *, at: str | None = None) -> dict[str, Any]:
    return {"do": "handoff", "giver": giver, "receiver": receiver, "item": item, "at": at}


def drop(who: str, item: str, *, at: str | None = None) -> dict[str, Any]:
    return {"do": "drop", "who": who, "item": item, "at": at}


def open_door(who: str, *, kick: bool = False, door_spot: str = "door_at", front_spot: str = "door_front", at: str | None = None) -> dict[str, Any]:
    return {"do": "open_door", "who": who, "kick": kick, "door_spot": door_spot, "front_spot": front_spot, "at": at}


def open_chest(who: str, *, jump: bool = False, chest_spot: str = "chest_at", at: str | None = None) -> dict[str, Any]:
    return {"do": "open_chest", "who": who, "jump": jump, "chest_spot": chest_spot, "at": at}


def cheer(who_list: list[str]) -> dict[str, Any]:
    return {"do": "cheer", "who_list": list(who_list)}


def reveal_up(who: str, target: str, *, at: str | None = None) -> dict[str, Any]:
    return {"do": "reveal_up", "who": who, "target": target, "at": at}


def defend(defender: str, threats: list[str], *, at: str | None = None) -> dict[str, Any]:
    return {"do": "defend", "defender": defender, "threats": list(threats), "at": at}


def stare(who: str, target: str, *, expr: str = "worried") -> dict[str, Any]:
    return {"do": "stare", "who": who, "target": target, "expr": expr}


def flashback_kid(kid: str, *, act: str = "wave") -> dict[str, Any]:
    return {"do": "flashback_kid", "kid": kid, "act": act}


def ring_bell(who: str, *, spot: str = "door_at", at: str | None = None, silent: bool = False) -> dict[str, Any]:
    return {"do": "bell", "who": who, "spot": spot, "at": at, "silent": bool(silent)}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def slugify(title: str) -> str:
    s = re.sub(r"[^\w\s-]", "", title.lower()).strip()
    return re.sub(r"[\s_]+", "-", s).strip("-")


def comp_id(slug: str) -> str:
    return "".join(p.capitalize() for p in re.split(r"[^a-zA-Z0-9]+", slug) if p)


def _kebab(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "scene"


def _mob_family(preset: str) -> str:
    spec = CAST_PRESETS.get(preset, {})
    return str(spec.get("mob") or "player")


def _beat_actors(beat: Beat) -> list[str]:
    out: list[str] = []
    if beat.actors:
        out.extend(beat.actors)
    act = beat.action
    for k in ("who", "to", "target", "giver", "receiver", "from_who", "defender", "kid"):
        v = act.get(k)
        if isinstance(v, str) and v and v not in out:
            out.append(v)
    for k in ("who_list", "threats"):
        for v in act.get(k) or []:
            if isinstance(v, str) and v and v not in out:
                out.append(v)
    if beat.focus and beat.focus not in out:
        out.append(beat.focus)
    return out


def _beat_items(beat: Beat) -> set[str]:
    items = set()
    for p in beat.props:
        items.add(str(p).lower())
    it = beat.action.get("item")
    if isinstance(it, str) and it:
        items.add(it.lower())
    return items


# ---------------------------------------------------------------------------
# Compile-time Validation (prevents weak-model mismatch BEFORE staging/CI!)
# ---------------------------------------------------------------------------

def _parse_setup_payoff(raw: Any) -> tuple[list[tuple[str, str]], list[str]]:
    """Parse film.setup_payoff without unpacking crashes on malformed model input."""
    if raw is None:
        return [], []
    if not isinstance(raw, (list, tuple)):
        return [], [
            f"CALLBACK_FORMAT: setup_payoff must be a list of (setup, payoff) 2-tuples, got {type(raw).__name__}. "
            "Example: setup_payoff=[('planted prop', 'payoff beat'), ('planted rule', 'payoff beat')]."
        ]
    real_pairs: list[tuple[str, str]] = []
    errors: list[str] = []
    for idx, entry in enumerate(raw):
        preview = repr(entry)
        if len(preview) > 80:
            preview = preview[:77] + "..."
        if not isinstance(entry, (list, tuple)) or len(entry) != 2:
            got = f"{type(entry).__name__} of length {len(entry)}" if isinstance(entry, (list, tuple)) else type(entry).__name__
            errors.append(
                f"CALLBACK_FORMAT: setup_payoff[{idx}] must be a (setup, payoff) 2-tuple, got {got} ({preview}). "
                "Use [('early setup', 'later payoff'), ...]."
            )
            continue
        p_raw, q_raw = entry[0], entry[1]
        if not isinstance(p_raw, str) or not isinstance(q_raw, str):
            errors.append(
                f"CALLBACK_FORMAT: setup_payoff[{idx}] elements must be strings, got ({type(p_raw).__name__}, {type(q_raw).__name__}) ({preview}). "
                "Use [('early setup', 'later payoff'), ...]."
            )
            continue
        p, q = p_raw.strip(), q_raw.strip()
        if p and q and "todo" not in f"{p}{q}".lower():
            real_pairs.append((p, q))
    return real_pairs, errors


def validate_film(film: BeatFilm) -> tuple[list[str], list[str]]:
    """Return (errors, warnings). Errors block compilation."""
    errors: list[str] = []
    warnings: list[str] = []

    if film.topic not in TOPIC_CONFIGS:
        errors.append(f"Unknown topic '{film.topic}' (valid: {sorted(TOPIC_CONFIGS)})")
    for field_name in ("title", "premise", "cost_act", "payoff"):
        if not str(getattr(film, field_name) or "").strip():
            errors.append(f"BeatFilm.{field_name} is required (Earned Ending contract — write it before scenes).")
    if not film.cast:
        errors.append("BeatFilm.cast is empty.")
    if not film.scenes:
        errors.append("BeatFilm.scenes is empty.")
    if len(film.beats) < 3:
        errors.append("BeatFilm.beats needs at least 3 beats.")

    # Unique cast skins & valid presets
    seen_presets: dict[str, str] = {}
    for cid, preset in film.cast.items():
        if not re.fullmatch(r"[a-z0-9-]+", cid):
            errors.append(f"Cast '{cid}': must be kebab-case (lowercase letters, digits, hyphens — no underscores).")
        if preset not in CAST_PRESETS:
            errors.append(f"Cast '{cid}': unknown preset '{preset}'. Pick from prefabs.CAST_PRESETS.")
        elif preset in seen_presets:
            errors.append(f"DUPLICATE_CAST_SKIN: '{cid}' and '{seen_presets[preset]}' both use '{preset}'.")
        else:
            seen_presets[preset] = cid

    for sname, spec in film.scenes.items():
        if spec.kind not in SCENE_BUILDERS:
            errors.append(f"Scene '{sname}': unknown kind '{spec.kind}' (valid: {sorted(SCENE_BUILDERS)})")
        if spec.sky not in {"day", "sunset", "night", "nether", "cave", "end"}:
            errors.append(f"Scene '{sname}': invalid sky '{spec.sky}'")

    # Per-beat validation
    valid_actions = {
        "talk", "walk", "run", "react", "crowd_flee", "pickup", "handoff", "drop",
        "open_door", "open_chest", "cheer", "reveal_up", "defend", "stare",
        "flashback_kid", "bell",
    }
    for idx, beat in enumerate(film.beats, 1):
        bid = f"{idx:02d}"
        say = (beat.say or "").strip()
        if not say:
            errors.append(f"[{bid}] empty `say` text.")
            continue
        if beat.scene not in film.scenes:
            errors.append(f"[{bid}] unknown scene '{beat.scene}'.")
        act = beat.action or {}
        kind = act.get("do")
        if kind not in valid_actions:
            errors.append(f"[{bid}] unknown action '{kind}' (valid: {sorted(valid_actions)})")
            continue
        actors = _beat_actors(beat)
        for a in actors:
            if a not in film.cast:
                errors.append(f"[{bid}] actor '{a}' missing from BeatFilm.cast.")
        if idx == 1:
            wc = len(say.split())
            if wc > 16:
                errors.append(f"[01] hook has {wc} words (> 16 max). Cut to one punchy premise line.")
            if DOC_OPENERS_RE.search(say):
                errors.append(f"[01] HOOK_FILLER: '{say}' opens like a documentary greeting. Start on the rule/conflict!")
            if ABSTRACT_HOOK_RE.search(say) and not CONCRETE_MC_RE.search(say):
                warnings.append(
                    f"[01] ABSTRACT_HOOK: '{say}' uses abstract rule words with no concrete Minecraft mob/object. "
                    "Prefer a visible paradox (e.g. cat in creeper town, enderman mum, snow golem in desert)."
                )
            if beat.shot and beat.shot not in HOOK_PRESETS:
                errors.append(f"[01] HOOK_PRESET: '{beat.shot}' is not front-facing hook-safe ({sorted(HOOK_PRESETS)}).")
        if beat.pause > 0.43 and not beat.silence:
            warnings.append(f"[{bid}] pause={beat.pause:.2f}s > 0.43s without silence=True.")
        if beat.silence and beat.pause < 0.7:
            warnings.append(
                f"[{bid}] silence=True has pause={beat.pause:.2f}s (< 0.70s). "
                "Use pause=0.7–2.0 so earned silence matches reference_gate.py!"
            )
        if kind == "react":
            rk = act.get("kind", "wave")
            if rk not in REACT_TO_ACT:
                errors.append(f"[{bid}] unknown react kind '{rk}' (valid: {sorted(REACT_TO_ACT)})")
            who = act.get("who", "")
            preset = film.cast.get(who, "")
            if rk == "crouch_player" and preset in NON_PLAYER_NO_CROUCH:
                errors.append(f"[{bid}] CROUCH_BAN: non-player '{who}' ({preset}) cannot crouch.")
        # Validate explicit `@word` anchor against spoken `beat.say` BEFORE compiling!
        at_word = act.get("at")
        if isinstance(at_word, str) and at_word.strip():
            bare_at = re.sub(r"[^a-z0-9']+", "", at_word.strip().lstrip("@").split("-", 1)[0].split("+", 1)[0].lower())
            if bare_at and not dc.word_present(bare_at, say):
                sample_words = sorted({re.sub(r"[^a-z0-9']+", "", w.lower()) for w in say.split() if len(re.sub(r"[^a-z0-9']+", "", w)) >= 3})[:8]
                alias_hits = _spoken_at_word_aliases(at_word, say)
                if alias_hits:
                    opts = " or ".join(f'at="{h}"' for h in alias_hits)
                    errors.append(
                        f"[{bid}] INVALID_AT_WORD '{at_word}': word not found in narration \"{say}\". "
                        f"Did you mean {opts}? (Spoken alias for '{at_word}' in this beat.) "
                        f"Other spoken words: {sample_words} (or omit at=)."
                    )
                else:
                    errors.append(
                        f"[{bid}] INVALID_AT_WORD '{at_word}': word not found in narration \"{say}\". "
                        f"Use a word spoken in this beat (e.g. {sample_words}) or omit at=."
                    )
        # Validate bell silence vs ringing (sentence-aware so contrast lines don't false-FAIL)
        if kind == "bell" and not act.get("silent") and _is_bell_silent_text(say):
            errors.append(
                f"[{bid}] BELL_SILENCE_MISMATCH: narration says the bell is silent/still/slack (\"{say}\"), "
                "but ring_bell() is set to ring! Pass silent=True: ring_bell(..., silent=True)."
            )
        # Validate sky vs time-of-day wording
        if beat.scene in film.scenes:
            _sc_spec = film.scenes[beat.scene]
            if _sc_spec.sky == "day" and NIGHT_TEXT_RE.search(say) and not DAY_CONTRAST_RE.search(say):
                errors.append(
                    f"[{bid}] SKY_TIME_MISMATCH: narration says night (\"{say}\") on day scene '{beat.scene}'. "
                    "Use a SceneSpec(..., sky='night') scene for night beats."
                )
            elif _sc_spec.sky == "night" and BRIGHT_DAY_TEXT_RE.search(say) and not NIGHT_CONTRAST_RE.search(say):
                warnings.append(
                    f"[{bid}] SKY_TIME_MISMATCH: narration describes bright daylight (\"{say}\") on night scene '{beat.scene}'."
                )
            if _sc_spec.kind in OUTDOOR_SCENE_KINDS and OUTDOOR_RAIN_RE.search(say) and not beat.rain:
                warnings.append(
                    f"[{bid}] RAIN_MISSING: narration describes active outdoor storm/rain (\"{say}\") without rain=True."
                )
        # Check narration<->visual noun lock (zero fake tags bypass!)
        items = _beat_items(beat)
        mobs_in_beat = {_mob_family(film.cast[a]) for a in actors if a in film.cast}
        scene_kind = film.scenes[beat.scene].kind if beat.scene in film.scenes else ""
        # Negation-aware skip: "no bread" / "without a dog" does not require showing it.
        for noun, pat, req in NOUN_REQUIREMENTS:
            m = pat.search(say)
            if not m:
                continue
            prefix = say[max(0, m.start() - 24):m.start()].lower()
            if re.search(r"\b(?:no|not|never|without|zero)\s+(?:a\s+|an\s+|any\s+)?$", prefix):
                continue
            if _is_homograph_verb(noun, say, m):
                continue
            if req == "item":
                want_canonical = VALID_ITEM_ALIASES.get(noun, noun)
                alias_hit = any(
                    it == noun
                    or VALID_ITEM_ALIASES.get(it, it) == want_canonical
                    or (noun == "flower" and it in {"poppy", "dandelion", "rose"})
                    or (noun == "pumpkin" and it in {"pumpkin", "carved_pumpkin"})
                    or (noun == "sword" and it in {"sword", "iron_sword", "wooden_sword"})
                    or (noun == "lantern" and it in {"lantern", "soul_lantern"})
                    or (noun == "key" and it in {"key", "tripwire_hook"})
                    for it in items
                )
                if not alias_hit:
                    errors.append(
                        f"[{bid}] MISSING_VISUAL_NOUN '{noun}': narration says \"{say}\" but beat has no prop/action item '{noun}'."
                    )
            elif req == "prop_builder":
                alias_hit = noun in items or (
                    noun == "alarm_clock" and ("clock" in items or "alarm" in items)
                ) or (
                    noun == "paintbrush" and "brush" in items
                ) or (
                    noun == "frame" and ("picture" in items or "photo" in items)
                )
                if not alias_hit:
                    errors.append(
                        f"[{bid}] MISSING_VISUAL_NOUN '{noun}': add props=['{noun}'] so BeatKit places {PROP_BUILDER_MAP.get(noun, f'visible_{noun}')}()."
                    )
            elif req == "door":
                if kind != "open_door" and scene_kind not in {"town_porch", "organic_village", "smp_spawn"}:
                    errors.append(f"[{bid}] DOOR_MISMATCH: narration mentions a door — use open_door(...) or a door scene.")
            elif req == "chest":
                if kind != "open_chest" and "chest" not in items:
                    errors.append(f"[{bid}] MISSING_VISUAL_NOUN 'chest': use open_chest(...) or props=['chest'].")
            elif req == "bell":
                if kind != "bell":
                    errors.append(f"[{bid}] MISSING_VISUAL_NOUN 'bell': use ring_bell(...) so a real bell is framed and rung.")
            elif req.startswith("mob:"):
                want = req.split(":", 1)[1]
                if want == "cat" and any("cat" in m for m in mobs_in_beat):
                    continue
                if want == "zombie" and any("zombie" in m for m in mobs_in_beat):
                    continue
                if want not in mobs_in_beat:
                    errors.append(
                        f"[{bid}] MISSING_VISUAL_MOB '{want}': narration says \"{say}\" but no '{want}' actor is in this beat's actors/action!"
                    )
        # Check verb-action match (prevents "ran"/"threw"/"handed"/"opened" while standing still!)
        if re.search(r"\b(?:ran|sprinted|rushed|dashed)\b", say, re.I) and kind not in ("run", "walk", "crowd_flee"):
            errors.append(f"[{bid}] MOTION_MISMATCH: narration says ran/sprinted/rushed — use run(...) or walk(...) or crowd_flee(...)!")
        elif re.search(r"\b(?:threw|tossed|dropped)\b", say, re.I) and kind in ("talk", "stare", "cheer"):
            errors.append(f"[{bid}] MOTION_MISMATCH: narration says threw/tossed/dropped — use drop(...) or handoff(...)!")
        elif re.search(r"\b(?:picked\s+up|grabbed)\b", say, re.I) and kind in ("talk", "stare", "cheer"):
            errors.append(f"[{bid}] MOTION_MISMATCH: narration says picked up/grabbed — use pickup(...)!")
        elif re.search(r"\b(?:handed|gave)\b", say, re.I) and kind in ("talk", "stare", "cheer"):
            errors.append(f"[{bid}] MOTION_MISMATCH: narration says handed/gave — use handoff(...)!")
        elif re.search(r"\b(?:walked|stepped|hurried|crept|climbed|jumped|leaped)\b", say, re.I) and kind in ("talk", "stare"):
            errors.append(f"[{bid}] MOTION_MISMATCH: narration describes movement — use walk(...)/run(...)/open_chest(..., jump=True) instead of passive {kind}(...).")
        # Validate item names
        for it in items:
            if it not in VALID_ITEM_ALIASES and it not in PROP_BUILDER_MAP:
                errors.append(f"[{bid}] UNKNOWN_PROP '{it}': pick from {sorted(set(VALID_ITEM_ALIASES) | set(PROP_BUILDER_MAP))}.")
        # Warn when wide multi-prop combos exceed a narrow raised table (BeatKit spills overflow to floor y=0.0).
        if beat.scene in film.scenes:
            _placements, _ov_warn = _layout_beat_props(_active_beat_props(beat), film.scenes[beat.scene].kind)
            if _ov_warn:
                warnings.append(f"[{bid}] {_ov_warn}")

    # Film-level anti-monotony, anti-mannequin & callback checks (code, not just MD!)
    if len(film.beats) >= 8:
        used_scenes = [b.scene for b in film.beats if b.scene]
        if len(set(used_scenes)) < 2:
            errors.append(
                f"WORLD_MONOTONY: {len(film.beats)}-beat film uses only 1 scene ({sorted(set(used_scenes))}). "
                "Add >=2 distinct scenes/zones so the world feels alive."
            )
        run_scene = None
        run_len = 0
        for i, b in enumerate(film.beats, 1):
            if b.scene == run_scene:
                run_len += 1
            else:
                run_scene = b.scene
                run_len = 1
            if run_len >= 5:
                errors.append(
                    f"[{i:02d}] WORLD_MONOTONY: {run_len} consecutive beats stay on scene '{run_scene}'. "
                    "Change scene/zone/sky every 2-4 beats."
                )
                break

    passive_run = 0
    for i, b in enumerate(film.beats, 1):
        if b.action.get("do") in ("talk", "stare"):
            passive_run += 1
            if passive_run >= 4:
                errors.append(
                    f"[{i:02d}] STATIC_MANNEQUIN_RUN: {passive_run} consecutive passive talk/stare beats. "
                    "Break them up with walk/run/pickup/handoff/open_door/react."
                )
                break
        else:
            passive_run = 0

    real_pairs, sp_errors = _parse_setup_payoff(film.setup_payoff)
    errors.extend(sp_errors)
    if film.topic == "in-this-town" and len(film.beats) >= 6:
        if len(real_pairs) < 2:
            errors.append(
                f"CALLBACK_MISSING: in-this-town film has {len(real_pairs)} setup_payoff entries (<2 required). "
                "Plant at least 2 early props/rules and explicitly list where each pays off."
            )

    # Adjacent-beat noun contradiction check (e.g. "torn coat" -> "no coat" with no loss verb in between)
    for i in range(len(film.beats) - 1):
        s0 = (film.beats[i].say or "").lower()
        s1 = (film.beats[i + 1].say or "").lower()
        if LOSS_VERBS_RE.search(s0) or LOSS_VERBS_RE.search(s1):
            continue
        for noun in CONTRADICTION_NOUNS:
            if (
                re.search(rf"\b(?:a|an|her|his|my|the|torn|red|blue|old|warm)\s+(?:\w+\s+)?{noun}\b", s0)
                and not re.search(rf"\b(?:no|without|never\s+had\s+a?)\s+(?:\w+\s+)?{noun}\b", s0)
                and re.search(rf"\bno\s+{noun}\b", s1)
            ):
                warnings.append(
                    f"[{i + 2:02d}] NARRATION_CONTRADICTION: beat [{i + 1:02d}] mentions '{noun}' "
                    f"but beat [{i + 2:02d}] says 'no {noun}' without a loss/removal verb in between."
                )

    # Repeated mechanical action spam warning (e.g. calling ring_bell 8-9 times in one short)
    act_counts: dict[str, int] = {}
    for b in film.beats:
        k = (b.action or {}).get("do")
        if k in ("bell", "open_door", "open_chest"):
            act_counts[k] = act_counts.get(k, 0) + 1
    for k, cnt in sorted(act_counts.items()):
        if cnt >= 5:
            warnings.append(
                f"REPEAT_ACTION_SPAM: action '{k}' repeats {cnt} times. Vary beats with talk/walk/react/pickup/handoff so visuals escalate instead of looping."
            )

    # Warn early before compiling when a BeatKit story lacks physical locomotion/interaction (<35%)
    if len(film.beats) >= 12:
        _active_verbs = {"walk", "run", "crowd_flee", "pickup", "handoff", "drop", "open_door", "open_chest", "defend", "bell"}
        _mv_cnt = sum(1 for b in film.beats if (b.action or {}).get("do") in _active_verbs)
        if _mv_cnt / len(film.beats) < 0.35:
            warnings.append(
                f"LOW_LOCOMOTION_MIX: only {_mv_cnt}/{len(film.beats)} beats ({int(100 * _mv_cnt / len(film.beats))}%) "
                "use physical movement/interaction (<35% STANDING_PAN_SPAM floor). Replace static react/talk beats with walk/run/pickup/handoff/open_door."
            )
    return errors, warnings


# ---------------------------------------------------------------------------
# Code Generators (emit clean, standalone, readable project files)
# ---------------------------------------------------------------------------

def _pick_preset(idx: int, beat: Beat, prev_two: list[str]) -> str:
    if beat.shot:
        return beat.shot
    kind = beat.action["do"]
    if idx == 1:
        return "crane_dive" if len(_beat_actors(beat)) >= 2 else "three_quarter"
    if re.search(r'["“][^"”]{2,48}["”]', beat.say) and kind != "handoff":
        cand = "quote_punch"
    elif beat.sign:
        cand = "wide"
    elif kind == "crowd_flee":
        cand = "birds_eye"
    elif kind == "cheer":
        cand = "pull_back" if idx % 2 == 0 else "high_angle"
    elif kind == "reveal_up":
        cand = "sky_jump" if re.search(r"\b(?:jump|leap|sky|climb|soar|banner|fly)\w*\b", beat.say, re.I) else "low_angle"
    elif kind in ("talk", "handoff"):
        cand = "two_shot"
    elif kind in ("walk", "run", "open_door", "open_chest", "pickup", "drop", "bell"):
        cand = "medium" if idx % 2 == 0 else "three_quarter"
    elif kind == "defend":
        cand = "low_angle"
    elif kind in ("react", "stare"):
        cand = "reaction_closeup" if idx % 3 == 0 else ("face_closeup" if idx % 3 == 1 else "wide")
    else:
        cand = SAFE_FRONT_PRESETS[idx % len(SAFE_FRONT_PRESETS)]
    if idx >= 4 and idx % 5 == 0 and cand not in ("wide", "establishing", "high_angle", "birds_eye", "crane_dive"):
        cand = "wide"
    elif idx >= 4 and idx % 7 == 0 and cand not in ("closeup", "face_closeup", "reaction_closeup", "prop_closeup"):
        cand = "face_closeup"
    # Enforce anti-repetition: never emit back-to-back wide->wide or closeup->closeup, and never 3 identical presets in a row
    _WIDE_P = {"wide", "establishing", "macro_wide"}
    _CLOSE_P = {"closeup", "face_closeup", "reaction_closeup", "prop_closeup", "ecu_eye"}
    if prev_two:
        last_p = prev_two[-1]
        if cand in _WIDE_P and last_p in _WIDE_P:
            cand = "medium" if idx % 2 == 0 else "three_quarter"
        elif cand in _CLOSE_P and last_p in _CLOSE_P:
            cand = "two_shot" if idx % 2 == 0 else "low_angle"
        elif len(prev_two) >= 2 and last_p == prev_two[-2] == cand:
            for alt in SAFE_FRONT_PRESETS:
                if alt != cand and not (alt in _WIDE_P and last_p in _WIDE_P):
                    cand = alt
                    break
    return cand


def _resolve_item_key(name: str) -> str:
    return VALID_ITEM_ALIASES.get(name.lower(), name.lower())


def _generate_sets_py(slug: str, film: BeatFilm) -> str:
    lines = [
        "#!/usr/bin/env python3",
        f'"""Voxel sets builder for `{slug}` (generated by scripts/beatkit.py from story.py)."""',
        "from __future__ import annotations",
        "",
        "import json",
        "import sys",
        "from pathlib import Path",
        "",
        "PROJ = Path(__file__).resolve().parents[1]",
        'ROOT = PROJ.parents[1] if (PROJ.parents[1] / "scripts" / "safecraft.py").exists() else Path.cwd()',
        'sys.path.insert(0, str(ROOT / "scripts"))',
        "",
        "from safecraft import Stage",
        "from prefabs import " + ", ".join(sorted({SCENE_BUILDERS[s.kind] for s in film.scenes.values()})),
        "",
        "",
        "def build_sets(proj_dir: Path) -> None:",
        '    sets_dir = proj_dir / "sets"',
        "    all_spots: dict[str, dict[str, list[float]]] = {}",
    ]
    default_set = _kebab(next(iter(film.scenes.keys())))
    for sname, spec in film.scenes.items():
        sid = _kebab(sname)
        fn = SCENE_BUILDERS[spec.kind]
        kwargs = [f'sky="{spec.sky}"']
        if spec.kind in ("organic_village", "town_porch", "smp_spawn", "cavern_village"):
            kwargs.extend([f"fog_near={spec.fog_near}", f"fog_far={spec.fog_far}"])
        if spec.kind == "organic_village" and spec.mud_pen:
            kwargs.append("mud_pen=True")
        lines.append(f"    st_{sid.replace('-', '_')}, sp_{sid.replace('-', '_')} = {fn}({', '.join(kwargs)})")
        lines.append(
            f'    Stage.write_variant(sets_dir, "{sid}", st_{sid.replace("-", "_")}.build_voxel("{sid}"), backdrop_seed={spec.backdrop_seed})'
        )
        merged = json.dumps(DEFAULT_SPOTS[spec.kind])
        lines.append(f"    base_{sid.replace('-', '_')} = {merged}")
        lines.append(f"    base_{sid.replace('-', '_')}.update(sp_{sid.replace('-', '_')})")
        lines.append(f'    all_spots["{sid}"] = base_{sid.replace("-", "_")}')

    shot_ids = [f"{i:02d}" for i in range(1, len(film.beats) + 1)]
    shot_sets = {f"{i:02d}": _kebab(b.scene) for i, b in enumerate(film.beats, 1)}
    lines.append(f"    shot_ids = {shot_ids!r}")
    lines.append(f"    shot_sets = {shot_sets!r}")
    lead_id = next(iter(film.cast.keys()))
    lines.append(
        f'    Stage.write_anchors(sets_dir, "{default_set}", shot_ids, {{{lead_id!r}: all_spots["{default_set}"]["center"]}}, shot_sets=shot_sets)'
    )
    lines.append('    (sets_dir / "spots.json").write_text(json.dumps(all_spots, indent=2) + "\\n", encoding="utf-8")')
    lines.append("")
    lines.append("")
    lines.append('if __name__ == "__main__":')
    lines.append("    build_sets(PROJ)")
    lines.append("")
    return "\n".join(lines)


def _first_anchor_word(say: str, explicit: str | None) -> str | None:
    if explicit:
        return explicit.lstrip("@")
    return None


def _kw_act_f(say: str, verb_re: str, dur: int) -> int:
    """Frame near the matching narration keyword so timing gates (HANDOFF/DROP/PICKUP_TIMING)
    survive real TTS retiming in CI: word frames there come from words.json, acts are absolute."""
    m = re.search(verb_re, say.lower())
    frac = (m.start() / max(1, len(say))) if m else 0.5
    f = int(round(frac * dur)) + 2
    return max(6, min(f, max(6, dur - 26)))


def _generate_autokey_py(slug: str, film: BeatFilm) -> str:
    lines = [
        "#!/usr/bin/env python3",
        f'"""Shot choreography for `{slug}` (generated by scripts/beatkit.py from story.py)."""',
        "from __future__ import annotations",
        "",
        "import json",
        "import math",
        "import sys",
        "from pathlib import Path",
        "",
        "PROJ = Path(__file__).resolve().parents[1]",
        'ROOT = PROJ.parents[1] if (PROJ.parents[1] / "scripts" / "safecraft.py").exists() else Path.cwd()',
        'sys.path.insert(0, str(ROOT / "scripts"))',
        "",
        "from safecraft import ShotBuilder",
        "from prefabs import (",
        "    build_cast, face_yaw, walk_path, run_path, front_dialogue_pair,",
        "    door_kick_open, door_open_peek, chest_open_jump, open_chest_prop,",
        "    villagers_dance_joy, creeper_flee_cat, flashback_distinct_kid,",
        "    visible_bed, visible_chest, visible_vase, visible_letter, visible_potion, visible_basket,",
        "    visible_key, visible_ring, visible_rope, visible_ladder, visible_mirror,",
        "    visible_clock, visible_map, visible_paper_bird, visible_rose_bush,",
        "    visible_alarm_clock, visible_bucket, visible_paintbrush, visible_frame,",
        "    visible_cake, visible_lamp, visible_plate, visible_swing,",
        ")",
        "",
        "",
        "def _resolve_pos(figs: dict, ref, prev_pos: dict):",
        "    if isinstance(ref, str):",
        "        sp = figs.get(ref) or {}",
        '        at = sp.get("at")',
        '        if at == "prev":',
        "            return prev_pos.get(ref)",
        "        if isinstance(at, list) and len(at) >= 3:",
        "            return at",
        '        via = (sp.get("walk") or {}).get("via") or []',
        "        if via and isinstance(via[0], list) and len(via[0]) >= 3:",
        "            return via[0]",
        '        keys = sp.get("keys") or []',
        '        if keys and isinstance(keys[0], dict) and isinstance(keys[0].get("at"), list):',
        '            return keys[0]["at"]',
        "        return None",
        "    return ref",
        "",
        "",
        "def _reface_pair(figs: dict, a: str, b: str, prev_pos: dict, bias_z: float = 1.8) -> None:",
        "    pa, pb = _resolve_pos(figs, a, prev_pos), _resolve_pos(figs, b, prev_pos)",
        "    if not (isinstance(pa, list) and len(pa) >= 3 and isinstance(pb, list) and len(pb) >= 3):",
        "        return",
        "    if math.hypot(float(pb[0]) - float(pa[0]), float(pb[2]) - float(pa[2])) < 0.1:",
        "        return",
        "    def _pick(p, other):",
        "        direct = face_yaw(p, other)",
        "        if bias_z <= 0.0:",
        "            return direct",
        "        biased = face_yaw(p, [other[0], p[1], max(float(p[2]), float(other[2])) + bias_z])",
        "        return biased if abs(((biased - direct) + 180.0) % 360.0 - 180.0) <= 95.0 else direct",
        '    if a in figs and not figs[a].get("walk") and not figs[a].get("keys"):',
        '        figs[a]["facing"] = _pick(pa, pb)',
        '    if b in figs and not figs[b].get("walk") and not figs[b].get("keys"):',
        '        figs[b]["facing"] = _pick(pb, pa)',
        "",
        "",
        "def _reface_look(figs: dict, aid: str, target, prev_pos: dict) -> None:",
        "    sp = figs.get(aid) or {}",
        '    if not sp or sp.get("walk") or sp.get("keys"):',
        "        return",
        "    pa, pt = _resolve_pos(figs, aid, prev_pos), _resolve_pos(figs, target, prev_pos)",
        "    if isinstance(pa, list) and len(pa) >= 3 and isinstance(pt, list) and len(pt) >= 3:",
        "        if math.hypot(float(pt[0]) - float(pa[0]), float(pt[2]) - float(pa[2])) >= 0.1:",
        '            sp["facing"] = face_yaw(pa, pt)',
        "",
        "",
        "_NON_SOLID_BLOCKS = {",
        '    "air", "water", "lava", "short_grass", "grass", "fern", "dandelion", "poppy",',
        '    "torch", "lantern", "lantern_hang", "soul_lantern", "campfire", "oak_sapling",',
        '    "soil", "farmland", "brown_carpet", "red_carpet", "white_carpet", "wheat",',
        '    "oak_door_lower", "oak_door_upper", "oak_trapdoor_open",',
        "}",
        "",
        "",
        "def _load_blocked_xz(proj_dir: Path, set_id: str) -> set[tuple[int, int]]:",
        '    """Read solid (x, z) columns at y in (0, 1) from sets/<set_id>.voxel.json so actors/bells avoid walls & furniture."""',
        '    vf = proj_dir / "sets" / f"{set_id}.voxel.json"',
        "    if not vf.is_file():",
        "        return set()",
        "    try:",
        '        vd = json.loads(vf.read_text(encoding="utf-8"))',
        "    except Exception:",
        "        return set()",
        '    pal = vd.get("palette") or {}',
        "    blocked: set[tuple[int, int]] = set()",
        '    for op in vd.get("ops") or []:',
        '        kind = op.get("op")',
        '        if kind == "block":',
        '            pts, blk = [op.get("at")], op.get("block")',
        '        elif kind == "fill":',
        '            a, b = op.get("from") or [], op.get("to") or []',
        "            if len(a) < 3 or len(b) < 3:",
        "                continue",
        "            pts = [[x, y, z] for x in range(min(a[0], b[0]), max(a[0], b[0]) + 1)",
        "                   for y in range(max(0, min(a[1], b[1])), min(1, max(a[1], b[1])) + 1)",
        "                   for z in range(min(a[2], b[2]), max(a[2], b[2]) + 1)]",
        '            blk = op.get("block")',
        "        else:",
        "            continue",
        "        if blk is None:",
        "            continue",
        '        name = str(pal.get(blk, blk)).split("[")[0].replace("minecraft:", "")',
        "        if name in _NON_SOLID_BLOCKS:",
        "            continue",
        "        for q in pts:",
        "            if isinstance(q, list) and len(q) >= 3 and int(q[1]) in (0, 1):",
        "                blocked.add((int(q[0]), int(q[2])))",
        "    return blocked",
        "",
        "",
        "def _ray_clear_xz(p0, p1, blocked_xz: set) -> bool:",
        "    if not blocked_xz:",
        "        return True",
        "    x0, z0 = float(p0[0]), float(p0[2])",
        "    x1, z1 = float(p1[0]), float(p1[2])",
        "    steps = max(1, int(math.ceil(math.hypot(x1 - x0, z1 - z0) * 3.0)))",
        "    for i in range(1, steps + 1):",
        "        t = i / steps",
        "        cx_i = int(math.floor(x0 + (x1 - x0) * t))",
        "        cz_i = int(math.floor(z0 + (z1 - z0) * t))",
        "        if (cx_i, cz_i) in blocked_xz:",
        "            return False",
        "    return True",
        "",
        "",
        "def _cell_clear(pt, blocked_xz: set, anchor=None) -> bool:",
        "    if not blocked_xz:",
        "        return True",
        "    cell = (int(math.floor(float(pt[0]))), int(math.floor(float(pt[2]))))",
        "    if cell in blocked_xz:",
        "        return False",
        "    if anchor is not None and not _ray_clear_xz(anchor, pt, blocked_xz):",
        "        return False",
        "    return True",
        "",
        "",
        "def _nearest_clear_bell(who_pt, preferred, blocked_xz: set, other_pts: list | None = None) -> list[float]:",
        '    """Return an integer-snapped clear floor cell [x, 0.0, z] for a bell near who_pt, avoiding walls/tables/wells."""',
        "    other_pts = other_pts or []",
        "    wx, wz = float(who_pt[0]), float(who_pt[2])",
        "    px, pz = int(round(float(preferred[0]))), int(round(float(preferred[2])))",
        "    cands = [(px, pz)]",
        "    for dx, dz in ((2, -1), (-2, -1), (2, 0), (-2, 0), (1, -2), (-1, -2), (1, 1), (-1, 1), (0, -2), (2, 1), (-2, 1), (0, 2), (3, -1), (-3, -1)):",
        "        cands.append((int(round(wx)) + dx, int(round(wz)) + dz))",
        "    for bx, bz in cands:",
        "        pt = [float(bx), 0.0, float(bz)]",
        "        if (bx, bz) in blocked_xz:",
        "            continue",
        "        if math.hypot(bx + 0.5 - wx, bz + 0.5 - wz) < 1.1:",
        "            continue",
        "        if any(math.hypot(bx + 0.5 - float(op[0]), bz + 0.5 - float(op[2])) < 0.9 for op in other_pts if isinstance(op, list) and len(op) >= 3):",
        "            continue",
        "        if blocked_xz and not _ray_clear_xz(who_pt, [bx + 0.5, 0.0, bz + 0.5], blocked_xz):",
        "            continue",
        "        return pt",
        "    return [float(px), 0.0, float(pz)]",
        "",
        "",
        "def _separate_newcomer(figs: dict, prev_id: str, new_id: str, spots: dict, prev_pos: dict, blocked_xz: set | None = None) -> None:",
        "    blocked_xz = blocked_xz or set()",
        "    if new_id not in figs:",
        "        return",
        "    sp_new = figs[new_id]",
        '    if sp_new.get("at") == "prev" or sp_new.get("walk") or sp_new.get("keys"):',
        "        return",
        "    pn = sp_new.get('at')",
        "    if not (isinstance(pn, list) and len(pn) >= 3):",
        "        return",
        "    # Check collision against ALL other actors in the shot + solid walls/furniture.",
        '    ctr = list(spots.get("center") or [0.0, 0.0, 0.0])',
        "    other_pts = [p for p in (_resolve_pos(figs, aid, prev_pos) for aid in figs if aid != new_id) if isinstance(p, list) and len(p) >= 3]",
        "    if _cell_clear(pn, blocked_xz, ctr) and all(math.hypot(float(pn[0]) - float(op[0]), float(pn[2]) - float(op[2])) >= 1.15 for op in other_pts):",
        "        return",
        '    for key in ("right", "left", "center", "far_right", "far_left"):',
        "        cand = spots.get(key)",
        "        if not (isinstance(cand, list) and len(cand) >= 3):",
        "            continue",
        "        if _cell_clear(cand, blocked_xz, ctr) and all(math.hypot(float(cand[0]) - float(op[0]), float(cand[2]) - float(op[2])) >= 1.2 for op in other_pts):",
        '            sp_new["at"] = list(cand)',
        "            return",
        "    pp = prev_pos.get(prev_id) or pn",
        "    for dx, dz in ((1.8, 0.0), (-1.8, 0.0), (0.0, 1.4), (1.8, 1.2), (-1.8, 1.2), (2.4, 0.0), (-2.4, 0.0)):",
        "        cand = [round(float(pp[0]) + dx, 3), float(pp[1]), round(float(pp[2]) + dz, 3)]",
        "        if _cell_clear(cand, blocked_xz, ctr) and all(math.hypot(cand[0] - float(op[0]), cand[2] - float(op[2])) >= 1.15 for op in other_pts):",
        '            sp_new["at"] = cand',
        "            return",
        '    sp_new["at"] = [round(float(pp[0]) + 1.8, 3), float(pp[1]), float(pp[2])]',
        "",
        "",
        "def _walk_to_handoff(figs: dict, giver: str, receiver: str, actions: list, prev_pos: dict, max_dist: float = 2.6, arm_reach: float = 1.7, blocked_xz: set | None = None) -> None:",
        '    """When both handoff actors are already pinned far apart (>2.6m), walk giver up to arm-reach before handing off."""',
        "    blocked_xz = blocked_xz or set()",
        "    pg = _resolve_pos(figs, giver, prev_pos)",
        "    pr = _resolve_pos(figs, receiver, prev_pos)",
        "    if not (isinstance(pg, list) and len(pg) >= 3 and isinstance(pr, list) and len(pr) >= 3):",
        "        return",
        "    dx, dz = float(pr[0]) - float(pg[0]), float(pr[2]) - float(pg[2])",
        "    d = math.hypot(dx, dz)",
        "    if d <= max_dist or d < 0.1:",
        "        return",
        "    base_ang = math.atan2(-dz, -dx)",
        "    dst = [round(float(pr[0]) + math.cos(base_ang) * arm_reach, 3), float(pg[1]), round(float(pr[2]) + math.sin(base_ang) * arm_reach, 3)]",
        "    other_pts = [p for p in (_resolve_pos(figs, aid, prev_pos) for aid in figs if aid not in (giver, receiver)) if isinstance(p, list) and len(p) >= 3]",
        "    for off_deg in (0, 35, -35, 70, -70, 120, -120, 180):",
        "        ang = base_ang + math.radians(off_deg)",
        "        cand = [round(float(pr[0]) + math.cos(ang) * arm_reach, 3), float(pg[1]), round(float(pr[2]) + math.sin(ang) * arm_reach, 3)]",
        "        if _cell_clear(cand, blocked_xz) and all(math.hypot(cand[0] - float(op[0]), cand[2] - float(op[2])) >= 1.1 for op in other_pts):",
        "            dst = cand",
        "            break",
        '    figs[giver] = walk_path([list(pg), dst], speed=0.14, facing=face_yaw(dst, pr), look=receiver)',
        "    walk_d = math.hypot(dst[0] - float(pg[0]), dst[2] - float(pg[2]))",
        "    arr_f = max(4, min(40, int(round(walk_d / 0.14)) + 2))",
        "    for a in actions:",
        '        if isinstance(a, dict) and a.get("do") == "handoff" and a.get("from") == giver and a.get("to") == receiver:',
        '            a["from_pt"] = [dst[0], dst[1], dst[2]]',
        '            a["to_pt"] = [float(pr[0]), float(pr[1]), float(pr[2])]',
        '            if isinstance(a.get("f"), int):',
        '                a["f"] = max(int(a["f"]), arr_f)',
        "            else:",
        '                a["f"] = arr_f',
        "",
        "",
        "def _pick_pickup_spot(p0: list, target_pt: list, other_pts: list, blocked_xz: set, arm_reach: float = 1.6) -> list[float]:",
        "    dx, dz = float(target_pt[0]) - float(p0[0]), float(target_pt[2]) - float(p0[2])",
        "    base_ang = math.atan2(-dz, -dx)",
        "    dst = [round(float(target_pt[0]) + math.cos(base_ang) * arm_reach, 3), float(p0[1]), round(float(target_pt[2]) + math.sin(base_ang) * arm_reach, 3)]",
        "    for require_ray in (True, False):",
        "        for rad in (arm_reach, 2.0, 2.4):",
        "            for off_deg in (0, 35, -35, 70, -70, 120, -120, 180):",
        "                ang = base_ang + math.radians(off_deg)",
        "                cand = [round(float(target_pt[0]) + math.cos(ang) * rad, 3), float(p0[1]), round(float(target_pt[2]) + math.sin(ang) * rad, 3)]",
        "                if _cell_clear(cand, blocked_xz, p0 if require_ray else None) and all(math.hypot(cand[0] - float(op[0]), cand[2] - float(op[2])) >= 1.1 for op in other_pts):",
        "                    return cand",
        "    return dst",
        "",
        "",
        "def _place_near_pickup(figs: dict, who: str, target_pt: list, prev_pos: dict, max_dist: float = 2.4, arm_reach: float = 1.6, blocked_xz: set | None = None) -> None:",
        '    """On a fresh cut or newcomer pickup beat, place the actor within arm-reach if center is too far from spot."""',
        "    blocked_xz = blocked_xz or set()",
        "    sp = figs.get(who) or {}",
        '    if not sp or sp.get("at") == "prev" or sp.get("walk") or sp.get("keys"):',
        "        return",
        "    p0 = _resolve_pos(figs, who, prev_pos)",
        "    if not (isinstance(p0, list) and len(p0) >= 3 and isinstance(target_pt, list) and len(target_pt) >= 3):",
        "        return",
        "    if math.hypot(float(target_pt[0]) - float(p0[0]), float(target_pt[2]) - float(p0[2])) <= max_dist:",
        "        return",
        "    other_pts = [p for p in (_resolve_pos(figs, aid, prev_pos) for aid in figs if aid != who) if isinstance(p, list) and len(p) >= 3]",
        "    dst = _pick_pickup_spot(p0, target_pt, other_pts, blocked_xz, arm_reach=arm_reach)",
        '    sp["at"] = dst',
        '    sp["facing"] = face_yaw(dst, target_pt)',
        '    sp["look"] = list(target_pt)',
        "",
        "",
        "def _walk_to_pickup(figs: dict, who: str, target_pt: list, actions: list, prev_pos: dict, max_dist: float = 2.4, arm_reach: float = 1.6, blocked_xz: set | None = None) -> None:",
        '    """When a pickup actor is already pinned far from the prop (>2.4m), walk them to arm-reach before picking up."""',
        "    blocked_xz = blocked_xz or set()",
        "    p0 = _resolve_pos(figs, who, prev_pos)",
        "    if not (isinstance(p0, list) and len(p0) >= 3 and isinstance(target_pt, list) and len(target_pt) >= 3):",
        "        return",
        "    dx, dz = float(target_pt[0]) - float(p0[0]), float(target_pt[2]) - float(p0[2])",
        "    d = math.hypot(dx, dz)",
        "    if d <= max_dist or d < 0.1:",
        "        return",
        "    other_pts = [p for p in (_resolve_pos(figs, aid, prev_pos) for aid in figs if aid != who) if isinstance(p, list) and len(p) >= 3]",
        "    dst = _pick_pickup_spot(p0, target_pt, other_pts, blocked_xz, arm_reach=arm_reach)",
        "    walk_d = math.hypot(dst[0] - float(p0[0]), dst[2] - float(p0[2]))",
        "    speed = 0.14 if walk_d <= 5.0 else min(0.25, round(walk_d / 34.0, 3))",
        '    figs[who] = walk_path([list(p0), dst], speed=speed, facing=face_yaw(dst, target_pt), look=list(target_pt))',
        "    arr_f = max(4, min(40, int(round(walk_d / speed)) + 2))",
        "    for a in actions:",
        '        if isinstance(a, dict) and a.get("do") == "pickup" and a.get("who") == who and isinstance(a.get("f"), int) and not isinstance(a.get("f"), bool):',
        '            a["f"] = max(int(a["f"]), arr_f)',
        "",
        "",
        "def _place_near_pair(figs: dict, prev_id: str, new_id: str, spots: dict, prev_pos: dict, dist: float = 1.8, blocked_xz: set | None = None) -> None:",
        '    """Place newcomer at arm-reach (~1.8m) beside a prev-pinned partner for believable handoffs."""',
        "    blocked_xz = blocked_xz or set()",
        "    if prev_id not in figs or new_id not in figs:",
        "        return",
        "    sp_new = figs[new_id]",
        '    if sp_new.get("at") == "prev" or sp_new.get("walk") or sp_new.get("keys"):',
        "        return",
        "    pp = prev_pos.get(prev_id)",
        "    if not (isinstance(pp, list) and len(pp) >= 3):",
        "        _separate_newcomer(figs, prev_id, new_id, spots, prev_pos, blocked_xz=blocked_xz)",
        "        return",
        '    ctr = list(spots.get("center") or [0.0, 0.0, 0.0])',
        "    sign = -1.0 if float(pp[0]) > float(ctr[0]) else 1.0",
        "    other_pts = [_resolve_pos(figs, aid, prev_pos) for aid in figs if aid not in (new_id, prev_id)]",
        "    for sx, dz in ((sign, 0.0), (-sign, 0.0), (sign, 0.8), (-sign, 0.8), (0.0, dist), (sign, -0.8), (-sign, -0.8)):",
        "        cand = [round(float(pp[0]) + sx * dist, 3), float(pp[1]), round(float(pp[2]) + dz, 3)]",
        "        if _cell_clear(cand, blocked_xz, pp) and all(",
        "            not (isinstance(op, list) and len(op) >= 3)",
        "            or math.hypot(cand[0] - float(op[0]), cand[2] - float(op[2])) >= 1.15",
        "            for op in other_pts",
        "        ):",
        '            sp_new["at"] = cand',
        "            return",
        '    sp_new["at"] = [round(float(pp[0]) + sign * dist, 3), float(pp[1]), float(pp[2])]',
        "",
        "",
        "def _place_handoff_pair(figs: dict, giver: str, receiver: str, spots: dict, prev_pos: dict, blocked_xz: set | None = None, half: float = 0.9) -> None:",
        '    """Keep a newcomer handoff pair ~1.8m apart while clearing any prev-pinned bystander or wall/table."""',
        "    blocked_xz = blocked_xz or set()",
        "    if giver not in figs or receiver not in figs:",
        "        return",
        "    sg, sr = figs[giver], figs[receiver]",
        '    if sg.get("at") == "prev" or sr.get("at") == "prev" or sg.get("walk") or sr.get("walk"):',
        "        return",
        '    ctr = list(spots.get("center") or [0.0, 0.0, 0.0])',
        "    other_pts = [p for p in (_resolve_pos(figs, aid, prev_pos) for aid in figs if aid not in (giver, receiver)) if isinstance(p, list) and len(p) >= 3]",
        "    for ox, oz in ((0.0, 0.0), (0.0, 1.4), (-2.2, 0.0), (2.2, 0.0), (-2.2, 1.4), (2.2, 1.4), (0.0, -1.2), (-3.5, 0.8), (3.5, 0.8)):",
        "        pg = [round(float(ctr[0]) + ox - half, 3), float(ctr[1]), round(float(ctr[2]) + oz, 3)]",
        "        pr = [round(float(ctr[0]) + ox + half, 3), float(ctr[1]), round(float(ctr[2]) + oz, 3)]",
        "        if _cell_clear(pg, blocked_xz, ctr) and _cell_clear(pr, blocked_xz, ctr) and all(",
        "            math.hypot(pg[0] - float(op[0]), pg[2] - float(op[2])) >= 1.15",
        "            and math.hypot(pr[0] - float(op[0]), pr[2] - float(op[2])) >= 1.15",
        "            for op in other_pts",
        "        ):",
        '            sg["at"], sr["at"] = pg, pr',
        "            return",
        "",
        "",
        "def _actor_clearance(pt: list, figs: dict, aid: str, prev_pos: dict, min_d: float = 1.15) -> bool:",
        "    for oid in figs:",
        "        if oid == aid:",
        "            continue",
        "        op = _resolve_pos(figs, oid, prev_pos)",
        "        if isinstance(op, list) and len(op) >= 3 and math.hypot(float(pt[0]) - float(op[0]), float(pt[2]) - float(op[2])) < min_d:",
        "            return False",
        "        # Also keep stationary bystanders clear of any moving actor's walk.via corridor!",
        "        ow = (figs.get(oid) or {}).get('walk') or {}",
        "        ovia = ow.get('via') or []",
        "        if len(ovia) >= 2:",
        "            for _si in range(len(ovia) - 1):",
        "                pa = prev_pos.get(oid) if ovia[_si] == 'prev' else ovia[_si]",
        "                pb = prev_pos.get(oid) if ovia[_si + 1] == 'prev' else ovia[_si + 1]",
        "                if not (isinstance(pa, list) and len(pa) >= 3 and isinstance(pb, list) and len(pb) >= 3):",
        "                    continue",
        "                for _u in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):",
        "                    mx = float(pa[0]) + (float(pb[0]) - float(pa[0])) * _u",
        "                    mz = float(pa[2]) + (float(pb[2]) - float(pa[2])) * _u",
        "                    if math.hypot(float(pt[0]) - mx, float(pt[2]) - mz) < 0.95:",
        "                        return False",
        "    return True",
        "",
        "",
        "def _place_crowd_slot(figs: dict, aid: str, idx_hint: int, spots: dict, prev_pos: dict, blocked_xz: set | None = None) -> None:",
        '    """Move an extra actor off any occupied/solid coordinate or walk corridor onto the nearest free lane spot."""',
        "    blocked_xz = blocked_xz or set()",
        "    sp = figs.get(aid) or {}",
        '    if not sp or sp.get("at") == "prev" or sp.get("walk") or sp.get("keys"):',
        "        return",
        '    ctr = list(spots.get("center") or [0.0, 0.0, 0.0])',
        "    cur = sp.get('at')",
        "    if isinstance(cur, list) and len(cur) >= 3 and _cell_clear(cur, blocked_xz, ctr) and _actor_clearance(cur, figs, aid, prev_pos, 1.25):",
        "        return",
        '    for key in ("right", "left", "center", "far_right", "far_left"):',
        "        cand = spots.get(key)",
        "        if isinstance(cand, list) and len(cand) >= 3 and _cell_clear(cand, blocked_xz, ctr) and _actor_clearance(cand, figs, aid, prev_pos, 1.25):",
        '            sp["at"] = list(cand)',
        "            return",
        "    for dz in (0.0, 1.3, 2.5, -1.2, 3.6):",
        "        for ring in range(1, 6):",
        "            for side in ((-1.0, 1.0) if (ring + idx_hint) % 2 == 0 else (1.0, -1.0)):",
        "                cand = [round(float(ctr[0]) + side * (1.4 * ring), 3), float(ctr[1]), round(float(ctr[2]) + dz, 3)]",
        "                if _cell_clear(cand, blocked_xz, ctr) and _actor_clearance(cand, figs, aid, prev_pos, 1.15):",
        '                    sp["at"] = cand',
        "                    return",
        "    for k in range(1, 16):",
        "        side = -1.0 if (k + idx_hint) % 2 == 0 else 1.0",
        "        ring = (k + 1) // 2",
        "        cand = [round(float(ctr[0]) + side * (1.5 * ring), 3), float(ctr[1]), round(float(ctr[2]) - 0.55 * (ring % 2), 3)]",
        "        if _actor_clearance(cand, figs, aid, prev_pos, 1.2):",
        '            sp["at"] = cand',
        "            return",
        '    sp["at"] = [round(float(ctr[0]) + 1.5 * (idx_hint + 1), 3), float(ctr[1]), float(ctr[2])]',
        "",
        "",
        "def _separate_walk_start(figs: dict, aid: str, spots: dict, prev_pos: dict, blocked_xz: set | None = None) -> None:",
        '    """Shift a newcomer walk/run start off any occupied/solid coordinate so walkers never spawn inside actors or walls."""',
        "    blocked_xz = blocked_xz or set()",
        "    sp = figs.get(aid) or {}",
        "    via = (sp.get('walk') or {}).get('via') or []",
        "    if not (via and isinstance(via[0], list) and len(via[0]) >= 3):",
        "        return",
        '    ctr = list(spots.get("center") or [0.0, 0.0, 0.0])',
        "    other_pts = [p for p in (_resolve_pos(figs, oid, prev_pos) for oid in figs if oid != aid) if isinstance(p, list) and len(p) >= 3]",
        "    p0 = via[0]",
        "    if _cell_clear(p0, blocked_xz, ctr) and all(math.hypot(float(p0[0]) - float(op[0]), float(p0[2]) - float(op[2])) >= 1.15 for op in other_pts):",
        "        return",
        '    for key in ("far_left", "far_right", "left", "right", "center"):',
        "        cand = spots.get(key)",
        "        if isinstance(cand, list) and len(cand) >= 3 and _cell_clear(cand, blocked_xz, ctr) and all(",
        "            math.hypot(float(cand[0]) - float(op[0]), float(cand[2]) - float(op[2])) >= 1.2 for op in other_pts",
        "        ):",
        "            via[0] = list(cand)",
        '            if len(via) >= 2 and isinstance(via[1], list) and len(via[1]) >= 3:',
        '                sp["facing"] = face_yaw(via[0], via[1])',
        "            return",
        '    via[0] = [round(float(p0[0]) - 2.0, 3), float(p0[1]), round(float(p0[2]) - 0.8, 3)]',
        '    if len(via) >= 2 and isinstance(via[1], list) and len(via[1]) >= 3:',
        '        sp["facing"] = face_yaw(via[0], via[1])',
        "",
        "",
        "def _separate_walk_end(figs: dict, aid: str, spots: dict, prev_pos: dict, blocked_xz: set | None = None) -> None:",
        '    """Stop a walk/run beside occupied/solid destination coordinates instead of clipping inside another actor."""',
        "    blocked_xz = blocked_xz or set()",
        "    sp = figs.get(aid) or {}",
        "    via = (sp.get('walk') or {}).get('via') or []",
        "    if not (len(via) >= 2 and isinstance(via[-1], list) and len(via[-1]) >= 3):",
        "        return",
        "    p_end = via[-1]",
        "    other_pts = [p for p in (_resolve_pos(figs, oid, prev_pos) for oid in figs if oid != aid) if isinstance(p, list) and len(p) >= 3]",
        "    if _cell_clear(p_end, blocked_xz) and all(math.hypot(float(p_end[0]) - float(op[0]), float(p_end[2]) - float(op[2])) >= 1.15 for op in other_pts):",
        "        return",
        "    for dx, dz in ((-1.5, 0.0), (1.5, 0.0), (0.0, 1.3), (-1.4, 1.1), (1.4, 1.1), (0.0, -1.3), (-2.2, 0.0), (2.2, 0.0)):",
        "        cand = [round(float(p_end[0]) + dx, 3), float(p_end[1]), round(float(p_end[2]) + dz, 3)]",
        "        if _cell_clear(cand, blocked_xz, p_end) and all(math.hypot(cand[0] - float(op[0]), cand[2] - float(op[2])) >= 1.15 for op in other_pts):",
        "            via[-1] = cand",
        '            p_prev = prev_pos.get(aid) if via[-2] == "prev" else via[-2]',
        "            if isinstance(p_prev, list) and len(p_prev) >= 3:",
        '                sp["facing"] = face_yaw(p_prev, via[-1])',
        "            return",
        "",
        "",
        "def _avoid_walk_phasing(figs: dict, aid: str, prev_pos: dict, blocked_xz: set | None = None) -> None:",
        '    """Route walk.via around stationary actors so neither intermediate waypoints nor sub-segments clip bystanders."""',
        "    blocked_xz = blocked_xz or set()",
        "    sp = figs.get(aid) or {}",
        "    via = (sp.get('walk') or {}).get('via') or []",
        "    if len(via) < 2:",
        "        return",
        "    obs = [p for oid, p in ((oid, _resolve_pos(figs, oid, prev_pos)) for oid in figs if oid != aid) if isinstance(p, list) and len(p) >= 3]",
        "    if not obs:",
        "        return",
        "    def _pt(v):",
        "        return prev_pos.get(aid) if v == 'prev' else v",
        "    def _seg_dist(ax: float, az: float, bx: float, bz: float, ox: float, oz: float) -> float:",
        "        dx_s, dz_s = bx - ax, bz - az",
        "        l2 = dx_s * dx_s + dz_s * dz_s",
        "        if l2 < 1e-8:",
        "            return math.hypot(ox - ax, oz - az)",
        "        u_s = max(0.0, min(1.0, ((ox - ax) * dx_s + (oz - az) * dz_s) / l2))",
        "        return math.hypot(ox - (ax + u_s * dx_s), oz - (az + u_s * dz_s))",
        "    pts = list(via)",
        "    changed = False",
        "    # Pass 1: shift any intermediate waypoint that lands on top of a bystander or solid cell.",
        "    for _wi in range(1, len(pts) - 1):",
        "        pw = _pt(pts[_wi])",
        "        if not (isinstance(pw, list) and len(pw) >= 3):",
        "            continue",
        "        if _cell_clear(pw, blocked_xz) and all(math.hypot(float(pw[0]) - float(op[0]), float(pw[2]) - float(op[2])) >= 1.15 for op in obs):",
        "            continue",
        "        _prev_wp = _pt(pts[_wi - 1])",
        "        _next_wp = _pt(pts[_wi + 1])",
        "        _prev_ok = not (blocked_xz and isinstance(_prev_wp, list) and len(_prev_wp) >= 3) or _ray_clear_xz(_prev_wp, pw, blocked_xz)",
        "        _next_ok = not (blocked_xz and isinstance(_next_wp, list) and len(_next_wp) >= 3) or _ray_clear_xz(pw, _next_wp, blocked_xz)",
        "        _picked_wp = None",
        "        for _require_both in (True, False):",
        "            for _dx, _dz in ((0.0, 1.75), (0.0, -1.75), (0.0, 2.35), (0.0, -2.35), (1.75, 0.0), (-1.75, 0.0), (1.4, 1.4), (-1.4, 1.4), (1.4, -1.4), (-1.4, -1.4), (0.0, 3.0), (0.0, -3.0)):",
        "                _cand = [round(float(pw[0]) + _dx, 3), float(pw[1]), round(float(pw[2]) + _dz, 3)]",
        "                if not (_cell_clear(_cand, blocked_xz, pw) and all(math.hypot(_cand[0] - float(op[0]), _cand[2] - float(op[2])) >= 1.15 for op in obs)):",
        "                    continue",
        "                _cp_ok = not (blocked_xz and isinstance(_prev_wp, list) and len(_prev_wp) >= 3) or _ray_clear_xz(_prev_wp, _cand, blocked_xz)",
        "                _cn_ok = not (blocked_xz and isinstance(_next_wp, list) and len(_next_wp) >= 3) or _ray_clear_xz(_cand, _next_wp, blocked_xz)",
        "                if _require_both and not (_cp_ok and _cn_ok):",
        "                    continue",
        "                if not _require_both and ((_prev_ok and not _cp_ok) or (_next_ok and not _cn_ok)):",
        "                    continue",
        "                _picked_wp = _cand",
        "                break",
        "            if _picked_wp is not None:",
        "                break",
        "        if _picked_wp is not None:",
        "            pts[_wi] = _picked_wp",
        "            changed = True",
        "    # Pass 2: recursively split each segment on its earliest colliding obstacle so ALL bystanders stay clear",
        "    # and newly introduced sub-segments stay clear of solid walls/trees.",
        "    def _route_seg(ra, rb, depth: int, budget: list[int]) -> list:",
        "        if depth >= 4 or budget[0] <= 0:",
        "            return [rb]",
        "        pa, pb = _pt(ra), _pt(rb)",
        "        if not (isinstance(pa, list) and len(pa) >= 3 and isinstance(pb, list) and len(pb) >= 3):",
        "            return [rb]",
        "        ax, ay, az = float(pa[0]), float(pa[1]), float(pa[2])",
        "        bx, bz = float(pb[0]), float(pb[2])",
        "        dx, dz = bx - ax, bz - az",
        "        seg_l = math.hypot(dx, dz)",
        "        if seg_l < 0.35:",
        "            return [rb]",
        "        hit = None",
        "        for op in obs:",
        "            ox, oz = float(op[0]), float(op[2])",
        "            t = ((ox - ax) * dx + (oz - az) * dz) / (seg_l * seg_l)",
        "            if 0.01 < t < 0.99:",
        "                qx, qz = ax + t * dx, az + t * dz",
        "                if math.hypot(qx - ox, qz - oz) < 1.05:",
        "                    if hit is None or t < hit[0]:",
        "                        hit = (t, ox, oz)",
        "        if hit is None:",
        "            return [rb]",
        "        _t, ox, oz = hit",
        "        px, pz = -dz / seg_l, dx / seg_l",
        "        best = None",
        "        for require_pb_ray in (True, False):",
        "            for dist_d, min_obs, min_seg in ((1.75, 1.15, 0.95), (2.35, 1.15, 0.95), (3.0, 1.15, 0.95), (1.35, 0.90, 0.75), (1.15, 0.90, 0.75)):",
        "                for side in (1.0, -1.0):",
        "                    cand = [round(ox + side * px * dist_d, 3), ay, round(oz + side * pz * dist_d, 3)]",
        "                    if not _cell_clear(cand, blocked_xz, pa):",
        "                        continue",
        "                    if require_pb_ray and blocked_xz and not _ray_clear_xz(cand, pb, blocked_xz):",
        "                        continue",
        "                    if any(math.hypot(cand[0] - float(o[0]), cand[2] - float(o[2])) < min_obs for o in obs):",
        "                        continue",
        "                    if math.hypot(cand[0] - ax, cand[2] - az) < 0.5 or math.hypot(cand[0] - bx, cand[2] - bz) < 0.5:",
        "                        continue",
        "                    if _seg_dist(ax, az, cand[0], cand[2], ox, oz) < min_seg or _seg_dist(cand[0], cand[2], bx, bz, ox, oz) < min_seg:",
        "                        continue",
        "                    best = cand",
        "                    break",
        "                if best is not None:",
        "                    break",
        "            if best is not None:",
        "                break",
        "        if best is None:",
        "            return [rb]",
        "        budget[0] -= 1",
        "        return _route_seg(ra, best, depth + 1, budget) + _route_seg(best, rb, depth + 1, budget)",
        "    out_via = [pts[0]]",
        "    budget = [16]",
        "    for _si in range(len(pts) - 1):",
        "        out_via.extend(_route_seg(out_via[-1], pts[_si + 1], 0, budget))",
        "    if changed or len(out_via) > len(via):",
        "        sp['walk']['via'] = out_via",
        "",
        "",
        "def _separate_keys_end(figs: dict, aid: str, spots: dict, prev_pos: dict, blocked_xz: set | None = None) -> None:",
        '    """Shift a keyframed jump/move landing off occupied or solid coordinates so actors never end overlapping."""',
        "    blocked_xz = blocked_xz or set()",
        "    sp = figs.get(aid) or {}",
        '    keys = sp.get("keys") or []',
        '    if len(keys) < 2 or not (isinstance(keys[-1], dict) and isinstance(keys[-1].get("at"), list) and len(keys[-1]["at"]) >= 3):',
        "        return",
        '    p_end = [float(keys[-1]["at"][0]), float(keys[-1]["at"][1]), float(keys[-1]["at"][2])]',
        "    other_pts = [p for p in (_resolve_pos(figs, oid, prev_pos) for oid in figs if oid != aid) if isinstance(p, list) and len(p) >= 3]",
        "    if _cell_clear(p_end, blocked_xz) and all(math.hypot(p_end[0] - float(op[0]), p_end[2] - float(op[2])) >= 1.15 for op in other_pts):",
        "        return",
        "    cands = []",
        '    for key in ("center", "left", "right"):',
        "        pt = spots.get(key)",
        "        if isinstance(pt, list) and len(pt) >= 3:",
        "            cands.append([round(float(pt[0]), 3), p_end[1], round(float(pt[2]), 3)])",
        "    for dx, dz in ((-1.5, 0.0), (1.5, 0.0), (0.0, 1.3), (-1.4, 1.1), (1.4, 1.1), (0.0, -1.3), (-2.2, 0.0), (2.2, 0.0)):",
        "        cands.append([round(p_end[0] + dx, 3), p_end[1], round(p_end[2] + dz, 3)])",
        "    for cand in cands:",
        "        if _cell_clear(cand, blocked_xz, p_end) and all(math.hypot(cand[0] - float(op[0]), cand[2] - float(op[2])) >= 1.15 for op in other_pts):",
        "            first_land = len(keys) - 1",
        "            while first_land > 0:",
        '                ka = (keys[first_land - 1] or {}).get("at")',
        "                if isinstance(ka, list) and len(ka) >= 3 and math.hypot(float(ka[0]) - p_end[0], float(ka[2]) - p_end[2]) < 1e-3 and abs(float(ka[1]) - p_end[1]) < 1e-3:",
        "                    first_land -= 1",
        "                else:",
        "                    break",
        "            for ki in range(first_land, len(keys)):",
        '                keys[ki]["at"] = list(cand)',
        "            if first_land >= 2:",
        '                prev_k = (keys[first_land - 2] or {}).get("at")',
        '                mid_k = (keys[first_land - 1] or {}).get("at")',
        "                if isinstance(prev_k, list) and len(prev_k) >= 3 and isinstance(mid_k, list) and len(mid_k) >= 3 and float(mid_k[1]) > p_end[1] + 0.1:",
        '                    keys[first_land - 1]["at"] = [',
        "                        round((float(prev_k[0]) + cand[0]) * 0.5, 3),",
        "                        float(mid_k[1]),",
        "                        round((float(prev_k[2]) + cand[2]) * 0.5, 3),",
        "                    ]",
        "            return",
        "",
        "",
        "_HOLD_ACT_KINDS = {",
        '    "talk", "headDrop", "lookUp", "lookHands", "shrug", "hipsHands",',
        '    "armsCrossed", "lean", "reach", "lift", "point", "wave", "armsUp",',
        '    "kneel", "doubleTake", "tap", "palms", "present", "bounce", "panicJump",',
        '    "crouch", "crouchRun", "idea", "thumbsUp",',
        "}",
        '_PASSIVE_ACT_KINDS = {"expr", "badge", "glowing", "tag"}',
        "",
        "",
        "def _fit_acts(acts, dur):",
        '    """Carry the latest holdable act of each actor to the cut so nobody freezes early (no random filler added)."""',
        "    if not isinstance(acts, dict):",
        "        return acts",
        "    out = {}",
        "    for who, alist in acts.items():",
        "        if not isinstance(alist, list):",
        "            out[who] = alist",
        "            continue",
        "        new_list = [dict(a) if isinstance(a, dict) else a for a in alist]",
        "        physical = [",
        "            (i, a) for i, a in enumerate(new_list)",
        '            if isinstance(a, dict) and str(a.get("kind") or "") not in _PASSIVE_ACT_KINDS',
        "        ]",
        "        if physical:",
        '            last_i, last_a = max(physical, key=lambda it: (it[1].get("f", 0) if isinstance(it[1].get("f", 0), (int, float)) and not isinstance(it[1].get("f", 0), bool) else 0))',
        '            kind = str(last_a.get("kind") or "")',
        '            f = last_a.get("f", 0)',
        '            if kind in _HOLD_ACT_KINDS and isinstance(f, (int, float)) and not isinstance(f, bool) and f >= 0:',
        '                cur_len = last_a.get("len", 12)',
        '                cur_len = float(cur_len) if isinstance(cur_len, (int, float)) and not isinstance(cur_len, bool) else 12.0',
        '                want = float(dur) - float(f) - 4.0',
        '                if want > cur_len:',
        '                    last_a["len"] = int(round(want))',
        "        out[who] = new_list",
        "    return out",
        "",
        "",
        "def _add_shot(sb, dur, *args, **kwargs):",
        '    if "acts" in kwargs:',
        '        kwargs["acts"] = _fit_acts(kwargs.get("acts"), dur)',
        "    return sb.add_shot(*args, **kwargs)",
        "",
        "",
        "def build_autokey(proj_dir: Path) -> None:",
        '    spots_all = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))',
        "    _blocked_cache: dict[str, set[tuple[int, int]]] = {}",
        "    def _blk(sid: str) -> set[tuple[int, int]]:",
        "        if sid not in _blocked_cache:",
        "            _blocked_cache[sid] = _load_blocked_xz(proj_dir, sid)",
        "        return _blocked_cache[sid]",
        f"    cast = build_cast({json.dumps(film.cast, indent=8)})",
        f'    sb = ShotBuilder("{film.topic}", cast=cast, slug=proj_dir.name)',
        "",
    ]

    prev_two: list[str] = []
    prev_scene: str | None = None
    prev_actors: list[str] = []
    scene_actor_slot: dict[str, str] = {}
    prev_custom_cam = False
    prev_zone_key = "default"
    for idx, beat in enumerate(film.beats, 1):
        bid = f"{idx:02d}"
        _beat_dur = (
            (72, 96, 66, 114, 84, 126, 78, 102)[(idx - 1) % 8]
            if film.topic == "simulation"
            else max(48, min(145, int(round((len(beat.say.strip().split()) / 3.15 + 0.35) * 30.0))))
        )
        sid = _kebab(beat.scene)
        act = beat.action
        kind = act["do"]
        actors = _beat_actors(beat)
        scene_kind = film.scenes[beat.scene].kind
        # Pre-compute held vs static props so `town_porch` beats using `table_top` ([15.5, 1.0, -0.5], ~14m from center)
        # or `porch_rail` ([-1.5, 1.02, 1.5], ~5.2m from center) stage actors right beside the active prop with clean cuts.
        active_props = _active_beat_props(beat)
        should_hold_item = (
            kind not in ("pickup", "handoff", "drop")
            and bool(actors)
            and bool(HOLD_ITEM_VERBS_RE.search(beat.say))
        )
        _hand_fams = {"player", "villager", "zombie", "skeleton"}
        _act_who = str(act.get("who") or "")
        if _act_who and _act_who in actors and _mob_family(film.cast.get(_act_who, "")) in _hand_fams:
            lead_holder = _act_who
        else:
            lead_holder = next((a for a in actors if _mob_family(film.cast.get(a, "")) in _hand_fams), "")
        held_prop: str | None = None
        static_props: list[str] = []
        if should_hold_item and lead_holder:
            for pl in active_props:
                if held_prop is None and pl in VALID_ITEM_ALIASES and pl not in PROP_BUILDER_MAP:
                    held_prop = pl
                else:
                    static_props.append(pl)
        else:
            static_props = list(active_props)
        placements, _ov_warn = _layout_beat_props(static_props, scene_kind)
        table_count = sum(1 for _, _, on_fl in placements if not on_fl)
        floor_count = sum(1 for _, _, on_fl in placements if on_fl)
        has_table_static = any(not (kind == "bell" and pl == "rope") for pl, _, _ in placements)
        is_porch_rail_pickup = (
            scene_kind == "town_porch"
            and kind == "pickup"
            and act.get("spot", "table_top") == "porch_rail"
        )
        is_table_pickup = kind == "pickup" and act.get("spot", "table_top") == "table_top"
        use_table_zone = (
            scene_kind == "town_porch"
            and kind not in ("open_door", "bell")
            and not is_porch_rail_pickup
            and (has_table_static or is_table_pickup)
        )
        if use_table_zone:
            zone_key = "table_1" if floor_count > 0 else "table_0"
        elif is_porch_rail_pickup:
            zone_key = "porch_rail_1" if floor_count > 0 else "porch_rail_0"
        elif scene_kind == "town_porch" and kind == "open_door":
            zone_key = f'door:{act.get("front_spot", "door_front")}'
        else:
            zone_key = "default"
        prev_zone_base = prev_zone_key.rsplit("_", 1)[0] if prev_zone_key.startswith(("table_", "porch_rail_")) else prev_zone_key
        zone_base = zone_key.rsplit("_", 1)[0] if zone_key.startswith(("table_", "porch_rail_")) else zone_key
        is_zone_boundary = prev_scene == sid and prev_zone_base != zone_base
        is_cut = (
            (prev_scene is not None and sid != prev_scene)
            or prev_custom_cam
            or (prev_scene == sid and prev_zone_key != zone_key)
        )
        prev_custom_cam = False
        if is_cut:
            prev_actors = []
            scene_actor_slot = {}
        prev_scene = sid
        prev_zone_key = zone_key
        preset = _pick_preset(idx, beat, prev_two)
        prev_two.append(preset)
        raw_sp_ref = f'spots_all["{sid}"]'
        sp_ref = "_tp_sp" if (use_table_zone or is_porch_rail_pickup) else raw_sp_ref
        slot_names = ["center", "left", "right", "far_left", "far_right"]
        lines.append(f"    # [{bid}] {beat.say}")
        if use_table_zone:
            z_off = 1.4 if floor_count > 0 else 0.0
            lines.append(f'    _tf = {raw_sp_ref}.get("table_front", {raw_sp_ref}["center"])')
            lines.append(f'    _tz = round(float(_tf[2]) + {z_off:.1f}, 2)')
            # Offset `center` slightly west of table_top.x=15.5 so a single centered prop stays visible beside hero.
            lines.append(
                f'    _tp_sp = {{**{raw_sp_ref}, '
                '"center": [round(float(_tf[0]) - 1.1, 2), float(_tf[1]), _tz], '
                '"left": [round(float(_tf[0]) - 2.6, 2), float(_tf[1]), _tz], '
                '"right": [round(float(_tf[0]) + 2.6, 2), float(_tf[1]), _tz], '
                '"far_left": [round(float(_tf[0]) - 5.2, 2), float(_tf[1]), _tz], '
                '"far_right": [round(float(_tf[0]) + 5.2, 2), float(_tf[1]), _tz], '
                '"sign_at": [round(float(_tf[0]), 2), 2.35, round(float(_tf[2]) - 2.0, 2)]}'
            )
        elif is_porch_rail_pickup:
            z_off = 0.5 if floor_count > 0 else 0.0
            lines.append(f'    _pr = {raw_sp_ref}.get("porch_rail", {raw_sp_ref}["center"])')
            lines.append(f'    _pz = round(float(_pr[2]) + 1.4 + {z_off:.1f}, 2)')
            lines.append(
                f'    _tp_sp = {{**{raw_sp_ref}, '
                '"center": [round(float(_pr[0]) + 0.3, 2), 0.0, _pz], '
                '"left": [round(float(_pr[0]) - 2.3, 2), 0.0, _pz], '
                '"right": [round(float(_pr[0]) + 2.9, 2), 0.0, _pz], '
                '"far_left": [round(float(_pr[0]) - 4.9, 2), 0.0, _pz], '
                '"far_right": [round(float(_pr[0]) + 5.5, 2), 0.0, _pz], '
                '"sign_at": [round(float(_pr[0]), 2), 2.35, round(float(_pr[2]) - 1.2, 2)]}'
            )

        figs_dict: dict[str, str] = {}
        acts_dict: dict[str, str] = {}
        raw_parts: list[str] = []
        props_parts: list[str] = []
        actions_parts: list[str] = []
        subject_expr = f'{actors[0]!r}' if actors else '{"at": ' + sp_ref + '["center"]}'
        card = _short_card(beat.mood, beat.say)

        # Default spacing across verified lane spots
        if kind == "talk":
            who = act["who"]
            to = act.get("to")
            if to:
                p_a = f'{sp_ref}["left"]'
                p_b = f'{sp_ref}["right"]'
                lines.append(
                    f'    _d = front_dialogue_pair({who!r}, {p_a}, {to!r}, {p_b}, speaker={who!r})'
                )
                if act.get("expr"):
                    acts_dict[who] = f'[{{"kind": "expr", "f": 2, "expr": {act["expr"]!r}}}]'
                subject_expr = f'"two:{who},{to}"'
                for extra_i, ex in enumerate(a for a in actors if a not in (who, to)):
                    pos_e = f'{sp_ref}["{slot_names[min(extra_i + 3, 4)]}"]'
                    figs_dict[ex] = f'{{"at": {pos_e}, "facing": 0, "look": {who!r}}}'
            else:
                figs_dict[who] = f'{{"at": {sp_ref}["center"], "facing": 0}}'
                talk_acts = ['{"kind": "talk", "f": 0, "len": 48}']
                if act.get("expr"):
                    talk_acts.append(f'{{"kind": "expr", "f": 2, "expr": {act["expr"]!r}}}')
                acts_dict[who] = "[" + ", ".join(talk_acts) + "]"
                subject_expr = repr(who)
        elif kind in ("walk", "run"):
            who = act["who"]
            dst = act.get("dst", "center")
            src = act.get("src", "left")
            if src == "prev":
                src_pt = f'{sp_ref}["left"]'
            else:
                src_pt = f'{sp_ref}.get({src!r}, {sp_ref}["left"])'
            dst_pt = f'{sp_ref}.get({dst!r}, {sp_ref}["center"])'
            # Avoid zero-travel when explicit src and dst resolve to the same slot
            if src != "prev" and src == dst:
                alt_dst = {"left": "right", "far_left": "center", "right": "left", "far_right": "center", "center": "right"}.get(dst, "far_right")
                dst_pt = f'{sp_ref}.get({alt_dst!r}, {sp_ref}["right"])'
            fn = "run_path" if kind == "run" else "walk_path"
            spd = 0.14 if kind == "run" else 0.06
            # Only force "prev" when caller didn't pass an explicit src=; otherwise route through explicit src -> dst
            if who in scene_actor_slot and not is_cut and src == "prev":
                via_expr = f'["prev", {dst_pt}]'
            elif who in scene_actor_slot and not is_cut and src != "prev":
                via_expr = f'["prev", {src_pt}, {dst_pt}]'
            else:
                via_expr = f'[{src_pt}, {dst_pt}]'
            look_arg = f', look={act["to"]!r}' if act.get("to") else ""
            figs_dict[who] = f'{fn}({via_expr}, speed={spd}{look_arg})'
            move_acts = []
            if beat.mood in ("town", "hope") and not SOMBER_WALK_RE.search(beat.say):
                move_acts.append('{"kind": "bounce", "f": 2, "len": 28}')
            if act.get("expr"):
                move_acts.append(f'{{"kind": "expr", "f": 4, "expr": {act["expr"]!r}}}')
            acts_dict[who] = "[" + ", ".join(move_acts) + "]"
            subject_expr = repr(who)
        elif kind == "crowd_flee":
            who_list = act["who_list"]
            from_who = act["from_who"]
            from_look = f', "look": {who_list[0]!r}' if who_list else ""
            figs_dict[from_who] = f'{{"at": {sp_ref}["center"], "facing": 0{from_look}}}'
            acts_dict[from_who] = '[{"kind": "wave", "f": 0, "len": 30}, {"kind": "talk", "f": 0, "len": 36}]'
            at_f = 4
            for ci, cid in enumerate(who_list):
                sx = -2.2 - ci * 1.4 if ci % 2 == 0 else 2.2 + ci * 1.4
                lines.append(
                    f'    _cf_{ci}_f, _cf_{ci}_a = creeper_flee_cat([{sp_ref}["center"][0] + {sx:.1f}, 0.0, {sp_ref}["center"][2] - 0.6], {sp_ref}["center"], f_react={at_f})'
                )
                figs_dict[cid] = f"_cf_{ci}_f"
                acts_dict[cid] = f"_cf_{ci}_a"
            subject_expr = f'{{"targets": {([from_who] + who_list)!r}, "pad": 1.8}}'
        elif kind == "pickup":
            who = act["who"]
            item_key = _resolve_item_key(act["item"])
            spot_name = act.get("spot", "table_top")
            at_tok = f'"@{act["at"]}"' if act.get("at") else _kw_act_f(beat.say, r"\b(?:picked(?:\s+up)?|grabbed|snatched|scooped(?:\s+up)?|took|takes|taking)\b", _beat_dur)
            src_expr = f'{sp_ref}.get({spot_name!r}, {sp_ref}["center"])'
            figs_dict[who] = f'{{"at": {sp_ref}["center"], "facing": face_yaw({sp_ref}["center"], {src_expr}), "look": {src_expr}}}'
            actions_parts.append(
                f'{{"do": "pickup", "who": {who!r}, "item": {item_key!r}, "f": {at_tok}, "from": {src_expr}}}'
            )
            subject_expr = repr(who)
        elif kind == "handoff":
            giver, receiver = act["giver"], act["receiver"]
            item_key = _resolve_item_key(act["item"])
            at_tok = f'"@{act["at"]}"' if act.get("at") else _kw_act_f(beat.say, r"\b(?:handed|hands?|handing|gave|gives|giving|passed|passes|passing|tossed\s+to|threw\s+to)\b", _beat_dur)
            g_pt = f'[{sp_ref}["center"][0] - 0.9, {sp_ref}["center"][1], {sp_ref}["center"][2]]'
            r_pt = f'[{sp_ref}["center"][0] + 0.9, {sp_ref}["center"][1], {sp_ref}["center"][2]]'
            figs_dict[giver] = f'{{"at": {g_pt}, "facing": -75, "look": {receiver!r}}}'
            figs_dict[receiver] = f'{{"at": {r_pt}, "facing": 75, "look": {giver!r}}}'
            actions_parts.append(
                f'{{"do": "handoff", "from": {giver!r}, "to": {receiver!r}, "item": {item_key!r}, "f": {at_tok}}}'
            )
            subject_expr = f'"two:{giver},{receiver}"'
        elif kind == "drop":
            who = act["who"]
            item_key = _resolve_item_key(act["item"])
            at_tok = f'"@{act["at"]}"' if act.get("at") else _kw_act_f(beat.say, r"\b(?:dropped|drops?|dropping|tossed|tosses?|tossing|threw|throws?|throwing|flung|flings?|flinging|hurled|hurls?|hurling)\b", _beat_dur)
            if who in scene_actor_slot and not is_cut:
                lines.append(f'    _dp = sb._prev_end_pos.get({who!r}, {sp_ref}["center"])')
                drop_spot = "_dp"
            else:
                drop_spot = f'{sp_ref}["center"]'
            figs_dict[who] = f'{{"at": {drop_spot}, "facing": 0}}'
            acts_dict[who] = f'[{{"kind": "throw", "f": {at_tok}, "len": 40}}, {{"kind": "lookHands", "f": {(at_tok + 14) if isinstance(at_tok, int) else 24}, "len": 48}}]'
            raw_parts.append(
                f'"items": [{{"item": {item_key!r}, "from": [{drop_spot}[0], 1.1, {drop_spot}[2] + 0.3], "land": [{drop_spot}[0] + 0.2, 0.05, {drop_spot}[2] + 0.7], "f": {at_tok}, "toss": 1}}]'
            )
            subject_expr = f'{{"targets": [{who!r}], "pad": 1.8}}'
        elif kind == "open_door":
            who = act["who"]
            ds = act.get("door_spot", "door_at")
            fs = act.get("front_spot", "door_front")
            helper = "door_kick_open" if act.get("kick") else "door_open_peek"
            lines.append(
                f'    _dk = {helper}({sp_ref}.get({ds!r}, {sp_ref}["center"]), {sp_ref}.get({fs!r}, {sp_ref}["left"]))'
            )
            lines.append('    _dk["door"].setdefault("hinge", "-x"); _dk["door"].setdefault("opens", "+z")')
            # `door_open_peek` derives its facing from the position it is handed, which is the
            # door-front arrival spot. An actor walking in from elsewhere actually starts at their
            # previous mark, so the reach target could land behind their back and the stage refuses
            # the shot. Face the door from the real starting point instead.
            if who in scene_actor_slot and not is_cut:
                lines.append(
                    f'    _dk["facing"] = face_yaw(sb._prev_end_pos.get({who!r}) or {sp_ref}.get({fs!r}, {sp_ref}["left"]), '
                    f'[float(_dk["door"]["at"][0]) + 0.5, float(_dk["door"]["at"][1]) + 1.0, float(_dk["door"]["at"][2]) + 0.5])'
                )
            if who in scene_actor_slot and not is_cut:
                figs_dict[who] = f'walk_path(["prev", {sp_ref}.get({fs!r}, {sp_ref}["left"])], speed=0.14, facing=_dk["facing"], look={sp_ref}.get({ds!r}, {sp_ref}["center"]))'
            else:
                figs_dict[who] = f'{{"at": {sp_ref}.get({fs!r}, {sp_ref}["left"]), "facing": _dk["facing"], "look": {sp_ref}.get({ds!r}, {sp_ref}["center"])}}'
            acts_dict[who] = '_dk["acts"]'
            raw_parts.append('"doors": [_dk["door"]]')
            # Side 3/4 street angle on the open +Z side: mathematically proven clear of walls,
            # hero centered (x=0.31-0.36, y=0.36-0.70, zero HEAD_CUT), door visible (x=0.74-0.80),
            # dot_to_cam=-0.33 (safe above -0.50 BACK_TO_CAMERA threshold).
            raw_parts.append(
                f'"cam": [{{"f": 0, "pos": [{sp_ref}.get({fs!r}, {sp_ref}["left"])[0] + 6.2, 2.1, {sp_ref}.get({fs!r}, {sp_ref}["left"])[2] + 2.2], '
                f'"look": [{sp_ref}.get({fs!r}, {sp_ref}["left"])[0] - 0.1, 1.15, {sp_ref}.get({fs!r}, {sp_ref}["left"])[2] - 0.7], "fov": 56, "ease": "linear"}}, '
                f'{{"f": "end", "pos": [{sp_ref}.get({fs!r}, {sp_ref}["left"])[0] + 5.0, 1.95, {sp_ref}.get({fs!r}, {sp_ref}["left"])[2] + 1.8], '
                f'"look": [{sp_ref}.get({fs!r}, {sp_ref}["left"])[0] - 0.1, 1.15, {sp_ref}.get({fs!r}, {sp_ref}["left"])[2] - 0.7], "fov": 54, "ease": "linear"}}]'
            )
            prev_custom_cam = True
            subject_expr = repr(who)
        elif kind == "open_chest":
            who = act["who"]
            cs = act.get("chest_spot", "chest_at")
            if act.get("jump"):
                start_pt = f'sb._prev_end_pos.get({who!r}, {sp_ref}["left"])' if (who in scene_actor_slot and not is_cut) else f'{sp_ref}["left"]'
                chest_expr = f'{sp_ref}.get({cs!r}, {sp_ref}["center"])'
                lines.append(f'    _ch = chest_open_jump({chest_expr}, {start_pt}, {sp_ref}["right"])')
                lines.append(
                    f'    _ck0, _ck1 = _ch["fig"]["keys"][0], _ch["fig"]["keys"][1]; '
                    f'_cp = {chest_expr}; '
                    f'(_ch["fig"]["keys"].insert(1, {{"f": max(1, _ck1["f"] // 2), "at": [round(float(_cp[0]) + 0.5, 3), _ck0["at"][1], _ck0["at"][2]], "facing": face_yaw(_ck0["at"], [float(_cp[0]) + 0.5, _ck0["at"][1], _ck0["at"][2]])}})) '
                    f'if (abs(float(_ck0["at"][0]) - (float(_cp[0]) + 0.5)) > 1.5 and float(_ck0["at"][2]) > float(_cp[2]) + 2.0) else None'
                )
                figs_dict[who] = '_ch["fig"]'
                acts_dict[who] = '_ch["acts"]'
                raw_parts.append('"chests": [_ch["chest"]]')
            else:
                lines.append(f'    _ch = open_chest_prop("chest-{bid}", {sp_ref}.get({cs!r}, {sp_ref}["center"]))')
                # Stand at the chest (offset toward set center), not at center metres away:
                # the chest prop must sit inside the subject framing (preflight PROP_OFFSCREEN).
                lines.append(
                    f'    _ccd = math.hypot(float({sp_ref}["center"][0]) - float(_ch["at"][0]), float({sp_ref}["center"][2]) - float(_ch["at"][2])) or 1.0'
                )
                lines.append(
                    '    _cf = min(0.8, 1.35 / _ccd)'
                )
                lines.append(
                    f'    _chf = [round(float(_ch["at"][0]) + (float({sp_ref}["center"][0]) - float(_ch["at"][0])) * _cf, 2), float(_ch["at"][1]), round(float(_ch["at"][2]) + (float({sp_ref}["center"][2]) - float(_ch["at"][2])) * _cf, 2)]'
                )
                figs_dict[who] = '{"at": _chf, "facing": 0, "look": _ch["at"]}'
                acts_dict[who] = '[{"kind": "reach", "f": 6, "len": 20}]'
                props_parts.append("_ch")
            subject_expr = repr(who)
        elif kind == "cheer":
            who_list = act["who_list"]
            actor_map = ", ".join(
                f'{cid!r}: [{sp_ref}["center"][0] + {(ci - (len(who_list)-1)/2.0)*1.6:.2f}, 0.0, {sp_ref}["center"][2]]'
                for ci, cid in enumerate(who_list)
            )
            lines.append(f'    _joy_f, _joy_a = villagers_dance_joy({{{actor_map}}})')
            for cid in who_list:
                if cid in scene_actor_slot and not is_cut:
                    figs_dict[cid] = '{"at": "prev", "facing": 0}'
                else:
                    figs_dict[cid] = f"_joy_f[{cid!r}]"
                acts_dict[cid] = f"_joy_a[{cid!r}]"
            subject_expr = f'{{"targets": {who_list!r}, "pad": 1.6}}'
        elif kind == "reveal_up":
            who, target = act["who"], act["target"]
            figs_dict[who] = f'{{"at": {sp_ref}["left"], "facing": -35, "look": {target!r}}}'
            figs_dict[target] = f'{{"at": {sp_ref}["right"], "facing": 45, "look": {who!r}}}'
            acts_dict[who] = '[{"kind": "headDrop", "f": 0, "len": 16}, {"kind": "lookUp", "f": 18, "len": 20}]'
            acts_dict[target] = '[{"kind": "lean", "f": 6, "len": 24}, {"kind": "lookUp", "f": 16, "len": 16}]'
            subject_expr = f'"two:{who},{target}"'
        elif kind == "defend":
            defender = act["defender"]
            threats = act["threats"]
            figs_dict[defender] = f'{{"at": {sp_ref}["center"], "facing": 0, "look": {threats[0]!r}}}' if threats else f'{{"at": {sp_ref}["center"], "facing": 0}}'
            acts_dict[defender] = '[{"kind": "stomp", "f": 6, "len": 18}, {"kind": "bounce", "f": 4, "len": 26}]'
            for ti, tid in enumerate(threats):
                tx = 2.4 + ti * 1.3
                t_pos = f'[{sp_ref}["center"][0] + {tx:.1f}, 0.0, {sp_ref}["center"][2] + 0.4]'
                if tid in scene_actor_slot and not is_cut:
                    figs_dict[tid] = f'{{"at": "prev", "look": {defender!r}}}'
                else:
                    figs_dict[tid] = f'{{"at": {t_pos}, "facing": face_yaw({t_pos}, {sp_ref}["center"]), "look": {defender!r}}}'
                acts_dict[tid] = '[{"kind": "panicJump", "f": 12, "len": 18}]'
            subject_expr = f'{{"targets": {([defender] + threats)!r}, "pad": 1.5}}'
        elif kind == "stare":
            who, target = act["who"], act["target"]
            ex = act.get("expr", "worried")
            figs_dict[who] = f'{{"at": {sp_ref}["left"], "facing": -40, "look": {target!r}}}'
            figs_dict[target] = f'{{"at": {sp_ref}["right"], "facing": 45, "look": {who!r}}}'
            acts_dict[who] = f'[{{"kind": "headDrop", "f": 2, "len": {max(26, int(_beat_dur * 1.6) - 12)}}}, {{"kind": "expr", "f": 2, "expr": {ex!r}}}]'
            acts_dict[target] = f'[{{"kind": "lookUp", "f": 8, "len": {max(22, int(_beat_dur * 1.6) - 16)}}}]'
            subject_expr = f'"two:{who},{target}"'
        elif kind == "flashback_kid":
            kid = act["kid"]
            rk = act.get("act", "lookHands")
            lines.append(f'    _fb = flashback_distinct_kid({kid!r}, [{sp_ref}["left"], {sp_ref}["center"]], act_kind={rk!r})')
            figs_dict[kid] = f'_fb["figs"][{kid!r}]'
            acts_dict[kid] = f'_fb["acts"][{kid!r}]'
            subject_expr = repr(kid)
        elif kind == "bell":
            who = act["who"]
            bs = act.get("spot", "door_at")
            at_tok = f'"@{act["at"]}"' if act.get("at") else 8
            is_silent = bool(act.get("silent"))
            who_in_prev = who in scene_actor_slot and not is_cut
            if who_in_prev:
                lines.append(f'    _bell_who = sb._prev_end_pos.get({who!r}, {sp_ref}["center"])')
            else:
                lines.append(f'    _bell_who = {sp_ref}["center"]')
            # Default bell placement: clear grounded floor bell right beside the ringer (never inside walls/tables!).
            if bs == "door_at":
                lines.append('    _bell_pref = [round(float(_bell_who[0]) + 1.8, 2), 0.0, round(float(_bell_who[2]) - 1.4, 2)]')
            else:
                lines.append(f'    _bell_pref = {sp_ref}.get({bs!r}, {sp_ref}["center"])')
            lines.append(f'    _bell_pt = _nearest_clear_bell(_bell_who, _bell_pref, _blk("{sid}"))')
            b_expr = '[_bell_pt[0] + 0.5, 0.85, _bell_pt[2] + 0.5]'
            figs_dict[who] = f'{{"at": {sp_ref}["center"], "facing": face_yaw({sp_ref}["center"], {b_expr}), "look": {b_expr}}}'
            if is_silent:
                acts_dict[who] = f'[{{"kind": "lookUp", "f": {at_tok}, "len": 22}}, {{"kind": "headShake", "f": 20, "len": 16}}]'
                raw_parts.append('"bells": [{"at": [int(_bell_pt[0]), 0, int(_bell_pt[2])], "rings": []}]')
            else:
                acts_dict[who] = f'[{{"kind": "point", "f": {at_tok}, "len": 20, "target": {b_expr}}}]'
                raw_parts.append('"bells": [{"at": [int(_bell_pt[0]), 0, int(_bell_pt[2])], "rings": [10, 22, 34]}]')
            subject_expr = f'{{"targets": [{who!r}, [_bell_pt[0] + 0.5, 0.85, _bell_pt[2] + 0.5]], "pad": 1.6}}'
        else:  # react
            who = act["who"]
            rk = act.get("kind", "wave")
            akind, default_expr = REACT_TO_ACT.get(rk, ("wave", "happy"))
            expr = act.get("expr") or default_expr
            tgt_id = act.get("target")
            look_part = f', "look": {tgt_id!r}' if tgt_id else ""
            figs_dict[who] = f'{{"at": {sp_ref}["center"], "facing": 0{look_part}}}'
            al = [f'{{"kind": {akind!r}, "f": 2, "len": {max(52, int(_beat_dur * 1.6) - 12)}}}']
            if expr:
                al.append(f'{{"kind": "expr", "f": 4, "expr": {expr!r}}}')
            acts_dict[who] = "[" + ", ".join(al) + "]"
            if isinstance(tgt_id, str) and tgt_id != who and tgt_id in film.cast:
                subject_expr = f'"two:{who},{tgt_id}"'
            else:
                subject_expr = repr(who)

        # Ensure any extra declared beat actors are visibly staged cleanly (never stacking on occupied slots!)
        # Slots are only referenced inside the generated fig expressions, so occupancy is read back from
        # them: a slot that any staged actor already names (lead, walk source/dest, talk partner...) is
        # taken, and extras must fill a different one or they render inside each other.
        extra_ids: list[str] = []
        occupied_slots: set[str] = set()
        for _fig_expr in figs_dict.values():
            for _sn in slot_names:
                if f'["{_sn}"]' in _fig_expr or f"get({_sn!r}" in _fig_expr:
                    occupied_slots.add(_sn)
        extra_order = [s for s in slot_names if s != "center"] + ["center"]
        for _ex_i, a in enumerate(actors):
            if a not in figs_dict and kind != "talk":
                slot = next((s for s in extra_order if s not in occupied_slots), "center")
                occupied_slots.add(slot)
                _ex_look = f', "look": {actors[0]!r}' if actors and actors[0] != a else ""
                figs_dict[a] = f'{{"at": {sp_ref}["{slot}"], "facing": 0{_ex_look}}}'
                # No hash-picked idle filler acts (sigh/shrug/lookHands): extras get a motivated look + mood expr only.
                extra_ids.append(a)

        # Snapshot who was already placed BEFORE adding this beat's actors so newcomers never get "at": "prev".
        prev_placed = set(scene_actor_slot)
        had_prev = bool(prev_actors)
        # Keep actors physically persistent inside the same scene (zero CAST_POP / zero teleport / continuous!)
        if not is_cut and prev_actors:
            explicit_in_beat = set(actors) | set(figs_dict.keys())
            if kind == "talk" and act.get("to"):
                explicit_in_beat.update((act["who"], act["to"]))
            # For any actor ALREADY placed in this scene, reuse 'at': 'prev' instead of snapping to a different slot!
            for aid in list(figs_dict.keys()):
                if aid in prev_placed:
                    val = figs_dict[aid]
                    if '"at":' in val and '"at": "prev"' not in val:
                        # Replace the full value expression of "at": ... respecting nested brackets.
                        m_at = re.search(r'"at":\s*', val)
                        if m_at:
                            i0 = m_at.end()
                            depth = 0
                            i = i0
                            while i < len(val):
                                ch = val[i]
                                if ch in "([":
                                    depth += 1
                                elif ch in ")]":
                                    depth -= 1
                                elif ch in ",}" and depth == 0:
                                    break
                                i += 1
                            figs_dict[aid] = val[:m_at.start()] + '"at": "prev"' + val[i:]
            for pa in prev_actors:
                if pa not in explicit_in_beat:
                    figs_dict[pa] = '{"at": "prev"}'
                    # No forced shrug filler: persistent bystanders keep their motivated look/mood expr instead.

        # Attach real mood-matched expr acts on EVERY staged actor (lead + partner + extras/bystanders):
        # passive facial acting is motivated by the beat mood; no random physical filler moves are injected.
        if actors and film.topic != "simulation":
            _say_low = beat.say.lower()
            _card_mood = str(card).split(":", 1)[0].strip().lower() if ":" in str(card) else ""
            _bk_expr = (
                "worried" if re.search(r"\b(?:froze|frozen|scared|terrified|afraid|worried|nervous|danger|warning|only one|never|quiet|whisper|hide|hid|crumb|missing|wait|torn|stumble\w*|rain\w*|storm\w*|trap\w*|fear|trembl\w*)\b", _say_low)
                else "sad" if re.search(r"\b(?:sad|cry|cried|tears|alone|sorry|hurt|lost|miss|gone|died|empty|broken|dark|hungry|without|nothing|ate|left)\b", _say_low)
                else "shock" if re.search(r"\b(?:what|sudden|shock|gasp|stared|grabbed|stole|boom|explod|crack|disappear|vanish|two)\b", _say_low)
                else "angry" if re.search(r"\b(?:angry|mad|furious|hate|cheat|greedy|lied|shout|yell|smashed|banned|point|pointed|blamed)\b", _say_low)
                else "happy" if re.search(r"\b(?:smile|smiled|grin|laughed|happy|warm|kind|share|shared|gave|saved|bright|baked|together|friend|finally|home|cake)\b", _say_low)
                else (
                    "worried" if _card_mood in ("tense", "suspense", "urgent", "mystery", "dark", "scary", "danger")
                    else "sad" if _card_mood in ("sad", "somber", "melancholy", "quiet", "regret")
                    else "shock" if _card_mood in ("shock", "twist", "reveal")
                    else "angry" if _card_mood in ("angry", "conflict")
                    else "happy" if _card_mood in ("warm", "happy", "joy", "hope", "bright", "playful")
                    else ("worried" if idx % 2 == 1 else "happy")
                )
            )
            if _bk_expr:
                _expr_targets = list(actors)
                for _ek in figs_dict.keys():
                    if _ek not in _expr_targets:
                        _expr_targets.append(_ek)
                for _ex_pos, _ex_who in enumerate(_expr_targets):
                    _ex_val = _bk_expr if _ex_pos == 0 else ("worried" if _bk_expr in ("angry", "shock", "worried") else "sad" if _bk_expr == "sad" else "happy")
                    if _ex_who in acts_dict and '"expr"' not in acts_dict[_ex_who]:
                        expr_val = acts_dict[_ex_who].strip()
                        if expr_val.startswith("[") and expr_val.endswith("]"):
                            _ex_sep = ", " if len(expr_val) > 2 else ""
                            acts_dict[_ex_who] = expr_val[:-1] + f'{_ex_sep}{{"kind": "expr", "f": {4 + (_ex_pos % 3) * 4}, "expr": {_ex_val!r}}}]'
                        else:
                            acts_dict[_ex_who] = f'list({expr_val}) + [{{"kind": "expr", "f": {4 + (_ex_pos % 3) * 4}, "expr": {_ex_val!r}}}]'
                    elif _ex_who not in acts_dict:
                        acts_dict[_ex_who] = f'[{{"kind": "expr", "f": {4 + (_ex_pos % 3) * 4}, "expr": {_ex_val!r}}}]'

        # Track visible actors & persistent slots for next beat in same scene
        cur_visible = list(actors)
        if kind == "talk" and act.get("to"):
            for tid in (act["who"], act["to"]):
                if tid not in cur_visible:
                    cur_visible.append(tid)
                scene_actor_slot.setdefault(tid, "placed")
        for fk in figs_dict:
            if fk not in cur_visible:
                cur_visible.append(fk)
            scene_actor_slot.setdefault(fk, "placed")
        prev_actors = cur_visible

        # Attach real visible props (NO fake tags=["bread"] loophole!) with centered non-overlapping X spacing;
        # wide combos on narrow raised tables spill overflow safely onto floor y=0.0 in front of the table.
        # Hold/carry/eat/bite beats put vanilla items IN the acting actor's hand (prefer act["who"] over actors[0])
        # and pair with real 3rd-person acts (`lift` / `nod`), NEVER dead `hold`-without-item or ravager-only `bite`!
        block_props_exprs: list[str] = []
        held_map: dict[str, str] = {}
        if held_prop is not None and lead_holder:
            ikey = _resolve_item_key(held_prop)
            pid = f"prop-{bid}-{_kebab(ikey)}"
            props_parts.append(f'{{"id": {pid!r}, "item": {ikey!r}, "heldBy": {lead_holder!r}}}')
            held_map[lead_holder] = ikey
            acts_dict.setdefault(lead_holder, "[]")
            ev_s = acts_dict[lead_holder].strip()
            extra_h: list[str] = []
            if not re.search(r"""['"](?:lift|reach|palms)['"]""", ev_s):
                extra_h.append('{"kind": "lift", "f": 4, "len": 24}')
            if EAT_ITEM_VERBS_RE.search(beat.say) and not re.search(r"""['"]nod['"]""", ev_s):
                extra_h.append('{"kind": "nod", "f": 8, "n": 2, "len": 10}')
            if extra_h:
                add_s = ", ".join(extra_h)
                if ev_s.startswith("[") and ev_s.endswith("]"):
                    acts_dict[lead_holder] = ev_s[:-1] + ((", " + add_s) if len(ev_s) > 2 else add_s) + "]"
                else:
                    acts_dict[lead_holder] = f"list({ev_s}) + [{add_s}]"
        if held_map:
            raw_parts.append(
                '"held": {' + ", ".join(f'{h!r}: [{{"f": 0, "item": {pid!r}}}]' for h, pid in held_map.items()) + "}"
            )
        for pl, dx, on_floor in placements:
            if kind == "bell" and pl == "rope":
                pt_expr = '[round(_bell_pt[0] - 0.55, 2), 0.0, round(_bell_pt[2] + 0.65, 2)]'
            elif is_porch_rail_pickup:
                # Keep companion static props beside porch_rail instead of 17m east at table_top.
                z_add = 1.4 if on_floor else 0.5
                if abs(dx) < 0.01:
                    pt_expr = f'[round(float(_pr[0]) - 1.5, 2), 0.0, round(float(_pr[2]) + {z_add:.1f}, 2)]'
                else:
                    sign_c = "+" if dx > 0 else "-"
                    pt_expr = f'[round(float(_pr[0]) - 1.5 {sign_c} {abs(dx):.2f}, 2), 0.0, round(float(_pr[2]) + {z_add:.1f}, 2)]'
            elif scene_kind == "town_porch" and kind == "open_door":
                # Keep static props beside the targeted doorway (`front_spot`) instead of 15-20m away.
                fs_name = act.get("front_spot", "door_front")
                df_expr = f'{raw_sp_ref}.get({fs_name!r}, {raw_sp_ref}.get("door_front", {raw_sp_ref}["left"]))'
                z_add = 1.4 if on_floor else 0.6
                if abs(dx) < 0.01:
                    pt_expr = f'[{df_expr}[0] - 1.6, 0.0, {df_expr}[2] + {z_add:.1f}]'
                else:
                    sign_c = "+" if dx > 0 else "-"
                    pt_expr = f'[{df_expr}[0] - 1.6 {sign_c} {abs(dx):.2f}, 0.0, {df_expr}[2] + {z_add:.1f}]'
            elif scene_kind == "town_porch" and kind == "bell":
                # Keep static props grounded beside the bell instead of 14m east at table_top.
                z_add = 2.0 if on_floor else 1.2
                if abs(dx) < 0.01:
                    pt_expr = f'[round(_bell_pt[0] + 1.2, 2), 0.0, round(_bell_pt[2] + {z_add:.1f}, 2)]'
                else:
                    sign_c = "+" if dx > 0 else "-"
                    pt_expr = f'[round(_bell_pt[0] + 1.2 {sign_c} {abs(dx):.2f}, 2), 0.0, round(_bell_pt[2] + {z_add:.1f}, 2)]'
            else:
                base_pt = f'{raw_sp_ref}.get("table_top", {raw_sp_ref}["center"])'
                group_n = floor_count if on_floor else table_count
                if on_floor:
                    if group_n == 1 or abs(dx) < 0.01:
                        x_expr = f"{base_pt}[0]"
                    elif dx > 0:
                        x_expr = f"{base_pt}[0] + {dx:.2f}"
                    else:
                        x_expr = f"{base_pt}[0] - {abs(dx):.2f}"
                    pt_expr = f"[{x_expr}, 0.0, {base_pt}[2] + {FLOOR_SPILL_DZ:.1f}]"
                elif group_n == 1 or abs(dx) < 0.01:
                    pt_expr = base_pt
                elif dx > 0:
                    pt_expr = f'[{base_pt}[0] + {dx:.2f}, {base_pt}[1], {base_pt}[2]]'
                else:
                    pt_expr = f'[{base_pt}[0] - {abs(dx):.2f}, {base_pt}[1], {base_pt}[2]]'
            if pl in PROP_BUILDER_MAP:
                bfn = PROP_BUILDER_MAP[pl]
                block_props_exprs.append(f'{bfn}({pt_expr})')
            elif pl in VALID_ITEM_ALIASES:
                ikey = _resolve_item_key(pl)
                props_parts.append(f'{{"id": "prop-{bid}-{_kebab(ikey)}", "item": {ikey!r}, "at": {pt_expr}}}')
        if block_props_exprs:
            raw_parts.append('"blockProps": [' + ", ".join(block_props_exprs) + "]")

        wm_exprs: list[str] = []
        if beat.bubble:
            wm_exprs.append(
                f'{{"at": [{sp_ref}["center"][0], 2.25, {sp_ref}["center"][2]], "text": {beat.bubble!r}, "color": "#ffd84d", "scale": 1.1, "from": 4}}'
            )
        # Auto show-it FX for literal narration verbs (sleep ZZZ, eyelids, smoke, dig) — eliminates manual JSON patching!
        _say_low = beat.say.lower()
        if re.search(r"\b(?:sleep(?:s|ing)?|asleep|snooz\w*|snor\w*|napping)\b", _say_low) and not re.search(r"\b(?:can'?t|never|didn'?t|not)\s+sleep", _say_low):
            _sleeper = actors[0] if actors else None
            if _sleeper:
                if _sleeper in acts_dict and '"headDrop"' not in acts_dict[_sleeper] and '"bed"' not in acts_dict[_sleeper]:
                    _ev_sl = acts_dict[_sleeper].strip()
                    if _ev_sl.startswith("[") and _ev_sl.endswith("]"):
                        acts_dict[_sleeper] = _ev_sl[:-1] + ((", " if len(_ev_sl) > 2 else "") + '{"kind": "headDrop", "f": 4, "len": 44}]')
                    else:
                        acts_dict[_sleeper] = f'list({_ev_sl}) + [{{"kind": "headDrop", "f": 4, "len": 44}}]'
                elif _sleeper not in acts_dict:
                    acts_dict[_sleeper] = '[{"kind": "headDrop", "f": 4, "len": 44}]'
            wm_exprs.append(
                f'{{"at": [{sp_ref}["center"][0], 2.35, {sp_ref}["center"][2]], "text": "ZZZ", "color": "#dbeafe", "scale": 0.95, "from": 6}}'
            )
        if wm_exprs:
            raw_parts.append('"worldMarks": [' + ", ".join(wm_exprs) + "]")
        if re.search(r"\b(?:squint(?:ed|ing|s)?|shut\s+(?:their|our|his|her|my)\s+eyes|closed\s+(?:their|our|his|her|my)\s+eyes|opened\s+(?:their|our|his|her|my)\s+eyes|blink(?:ed|ing|s)?)\b", _say_low):
            if "opened" in _say_low:
                raw_parts.append('"eyelids": [[0, 0.96], [16, 0.96], [34, 0.0]]')
            else:
                raw_parts.append('"eyelids": [[0, 0.0], [12, 0.96], [30, 0.96], [50, 0.0]]')
        _auto_bursts: list[str] = []
        if (
            re.search(r"\b(?:smok(?:e|ing|ed)|ash\s+puff)\b", _say_low)
            and not re.search(
                r"\b(?:no|without|never|stop(?:ped|s)?|clear(?:ed|s)?|fad(?:e|es|ed|ing)|gone)\s+(?:\w+\s+)?smok(?:e|ing|ed)\b|\bsmok(?:e|ing)\s+(?:stop(?:ped|s)?|clear(?:ed|s)?|fad(?:e|es|ed|ing)|gone|ended|vanish(?:ed)?)\b",
                _say_low,
            )
        ):
            _auto_bursts.append(
                f'{{"f": 10, "at": [{sp_ref}["center"][0], 1.5, {sp_ref}["center"][2]], "colors": ["#64748b", "#94a3b8", "#cbd5e1"], "n": 10, "cause": "smoke"}}'
            )
        if re.search(r"\b(?:dig|dug|digging|excavat\w*)\b", _say_low):
            _auto_bursts.append(
                f'{{"f": 12, "at": [{sp_ref}["center"][0], 0.35, {sp_ref}["center"][2] + 0.5], "colors": ["#7c5536", "#5c3d24", "#8b5a2b"], "n": 12, "cause": "dig_dirt"}}'
            )
        if _auto_bursts:
            raw_parts.append('"bursts": [' + ", ".join(_auto_bursts) + "]")
        if beat.sign:
            _sh = 0.48 if (len(beat.sign) <= 28 and "\n" not in beat.sign) else 0.34
            raw_parts.append(
                f'"texts": [{{"at": {sp_ref}["sign_at"], "face": "+z", "text": {beat.sign!r}, "height": {_sh}, "mode": "chalk", "color": "#f8f4e3"}}]'
            )
        if beat.rain:
            raw_parts.append('"storm": {"rain": 0.9, "wind": 0.3}')
        if is_zone_boundary:
            raw_parts.append('"tags": ["_scene"]')
            raw_parts.append('"whip": [{"f": 0, "len": 7, "dir": "h", "amt": 0.9}]')
        if kind in ("defend", "explosion", "golem_smash") or any(w in beat.say.lower() for w in ("slam", "boom", "explod", "crash", "smashed")):
            raw_parts.append('"shake": [{"f": 6, "amp": 0.24, "len": 12}]')
        if idx == len(film.beats):
            raw_parts.append('"fadeBlack": [[0, 0.0], ["end-14", 0.0], ["end", 1.0]]')

        # Auto punchy sub_shots (>=6 words, zone boundary >=5 words, or montage) — rotate 5 varied LIVING camera patterns!
        # (Ban repetitive identical camera moves, NOT motion itself — every sub-beat carries explicit end keys!)
        sub_expr = None
        _n_words = len(beat.say.split())
        _skip_split = kind in ("handoff", "pickup") and _n_words <= 11
        if beat.montage_beats and len(beat.montage_beats) >= 2:
            sub_expr = repr(beat.montage_beats)
        elif not _skip_split and (_n_words >= 6 or MONTAGE_RE.search(beat.say) or (is_zone_boundary and _n_words >= 5)):
            _is_hook_beat = (idx <= 3)
            if _is_hook_beat:
                # Keep Shot 01 (0-3s hook) readable at wide/full/medium framing — NEVER auto-split into close/ECU (HOOK_OVERZOOM <= 0.90)!
                alt_preset = "low_angle" if preset in ("birds_eye", "high_angle", "crane_dive", "macro_spectacle") else ("high_angle" if preset in ("wide", "low_angle", "hero", "sky_jump") else "medium")
            elif preset in ("birds_eye", "high_angle", "crane_dive", "macro_spectacle"):
                alt_preset = "low_angle"
            elif preset in ("low_angle", "hero", "sky_jump"):
                alt_preset = "high_angle" if is_zone_boundary else "face_closeup"
            elif preset == "quote_punch":
                alt_preset = "face_closeup"
            elif preset == "wide":
                alt_preset = "reaction_closeup"
            else:
                alt_preset = "birds_eye" if is_zone_boundary else "closeup"
            _pat = idx % 5
            if is_zone_boundary or _pat == 4:
                # Pattern 4: push-in setup -> crisp whip-blur cut with follow-through
                sub_expr = repr([
                    {"shot": preset, "move": "push", "start": 0, "end": "mid", "azimuth": -14, "azimuthTo": -6, "elevation": 8, "fov": 50, "fovTo": 44, "ease": "cubicOut"},
                    {"shot": alt_preset, "move": "whip", "start": "mid", "end": "end", "azimuth": 18, "azimuthTo": 0, "fov": 44, "fovTo": 38, "blur": True},
                ])
            elif _pat == 0:
                # Pattern 0: diag orbit setup -> expoOut snap-zoom reaction punch-in
                sub_expr = repr([
                    {"shot": preset, "move": "orbit", "start": 0, "end": "mid", "azimuth": -18, "azimuthTo": -4, "elevation": 7, "fov": 50, "fovTo": 46, "ease": "inOut"},
                    {"shot": alt_preset, "move": "snap_zoom", "start": "mid", "end": "end", "azimuth": 4, "azimuthTo": 0, "fov": 46, "fovTo": 35, "ease": "expoOut"},
                ])
            elif _pat == 1:
                # Pattern 1: vertical crane drop -> low-angle push up
                sub_expr = repr([
                    {"shot": preset, "move": "crane", "start": 0, "end": "mid", "azimuth": 0, "azimuthTo": 6, "elevation": 24, "elevationTo": 10, "fov": 52, "fovTo": 47, "ease": "cubicOut"},
                    {"shot": alt_preset, "move": "push", "start": "mid", "end": "end", "azimuth": 12, "azimuthTo": 4, "elevation": -2, "elevationTo": 3, "fov": 42 if not _is_hook_beat else 46, "fovTo": 36 if not _is_hook_beat else 40, "ease": "cubicOut"},
                ])
            elif _pat == 2:
                # Pattern 2: tight reaction push -> wide pull-back reveal
                _p2_first = ("medium" if _is_hook_beat else "face_closeup") if preset == "wide" else preset
                sub_expr = repr([
                    {"shot": _p2_first, "move": "push", "start": 0, "end": "mid", "azimuth": -10, "azimuthTo": -2, "elevation": 3, "fov": 42 if not _is_hook_beat else 46, "fovTo": 36 if not _is_hook_beat else 40, "ease": "cubicOut"},
                    {"shot": "medium", "move": "pull_back", "size": "full", "sizeTo": "wide", "start": "mid", "end": "end", "azimuth": 10, "azimuthTo": 20, "elevation": 8, "elevationTo": 16, "fov": 46, "fovTo": 52, "ease": "cubicOut"},
                ])
            else:
                # Pattern 3: low-to-high vertical tilt reveal -> close reaction orbit
                sub_expr = repr([
                    {"shot": preset, "move": "push", "start": 0, "end": "mid", "azimuth": 8, "azimuthTo": -2, "elevation": -4, "elevationTo": 8, "fov": 50, "fovTo": 45, "ease": "cubicOut"},
                    {"shot": alt_preset, "move": "orbit", "start": "mid", "end": "end", "azimuth": -12, "azimuthTo": 4, "elevation": 4, "fov": 42 if not _is_hook_beat else 46, "fovTo": 38 if not _is_hook_beat else 40, "ease": "inOut"},
                ])

        call_args = [
            f"{bid!r}",
            f'set_name="{sid}"',
            f"card={card!r}",
        ]
        if is_cut:
            call_args.append("cut=True")
        if beat.sign:
            call_args.append("fov=54")
        if kind == "talk" and act.get("to"):
            lines.append(f'    _d["subject"] = {subject_expr}')
            lines.append(f'    _d["shot"] = {preset!r}')
            if figs_dict:
                lines.append("    _d[\"figs\"].update({" + ", ".join(f"{k!r}: {v}" for k, v in figs_dict.items()) + "})")
            if not is_cut and had_prev:
                for _tk in (act["who"], act.get("to")):
                    if _tk and _tk in prev_placed:
                        lines.append(f'    if {_tk!r} in _d["figs"]: _d["figs"][{_tk!r}]["at"] = "prev"')
                if any(_tk and _tk in prev_placed for _tk in (act["who"], act.get("to"))):
                    if act["who"] in prev_placed and act["to"] not in prev_placed:
                        lines.append(f'    _separate_newcomer(_d["figs"], {act["who"]!r}, {act["to"]!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    elif act["to"] in prev_placed and act["who"] not in prev_placed:
                        lines.append(f'    _separate_newcomer(_d["figs"], {act["to"]!r}, {act["who"]!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    lines.append(f'    _reface_pair(_d["figs"], {act["who"]!r}, {act["to"]!r}, sb._prev_end_pos)')
                for ex_i, ex in enumerate(a for a in actors if a not in (act["who"], act.get("to"))):
                    lines.append(f'    _place_crowd_slot(_d["figs"], {ex!r}, {ex_i}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    lines.append(f'    _reface_look(_d["figs"], {ex!r}, {act["who"]!r}, sb._prev_end_pos)')
            if acts_dict:
                lines.append('    _d.setdefault("acts", {})')
                for ak_k, ak_v in acts_dict.items():
                    lines.append(f'    _d["acts"].setdefault({ak_k!r}, []).extend({ak_v})')
            if raw_parts:
                lines.append("    _d.setdefault(\"raw\", {}).update({" + ", ".join(raw_parts) + "})")
            if props_parts:
                lines.append("    _d.setdefault(\"props\", []).extend([" + ", ".join(props_parts) + "])")
            if sub_expr:
                lines.append(f'    _d["sub_shots"] = {sub_expr}')
            lines.append(f"    _add_shot(sb, {_beat_dur}, {bid!r}, set_name={sid!r}, card={card!r}{', cut=True' if is_cut else ''}, **_d)")
        else:
            reface_lines: list[str] = []
            if not is_cut and had_prev:
                if kind == "handoff":
                    g, r = act["giver"], act["receiver"]
                    if g in prev_placed and r not in prev_placed:
                        reface_lines.append(f'    _place_near_pair(_figs, {g!r}, {r!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    elif r in prev_placed and g not in prev_placed:
                        reface_lines.append(f'    _place_near_pair(_figs, {r!r}, {g!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    elif g in prev_placed and r in prev_placed:
                        reface_lines.append(f'    _walk_to_handoff(_figs, {g!r}, {r!r}, _actions, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    else:
                        reface_lines.append(f'    _place_handoff_pair(_figs, {g!r}, {r!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    reface_lines.append(f'    _reface_pair(_figs, {g!r}, {r!r}, sb._prev_end_pos, bias_z=0.0)')
                elif kind in ("reveal_up", "stare") and any(x in prev_placed for x in (act["who"], act["target"])):
                    w_id, t_id = act["who"], act["target"]
                    if w_id in prev_placed and t_id not in prev_placed:
                        reface_lines.append(f'    _separate_newcomer(_figs, {w_id!r}, {t_id!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    elif t_id in prev_placed and w_id not in prev_placed:
                        reface_lines.append(f'    _separate_newcomer(_figs, {t_id!r}, {w_id!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    reface_lines.append(f'    _reface_pair(_figs, {w_id!r}, {t_id!r}, sb._prev_end_pos)')
                elif kind == "pickup" and act["who"] in prev_placed:
                    spot_name = act.get("spot", "table_top")
                    _pk_expr = f'{sp_ref}.get({spot_name!r}, {sp_ref}["center"])'
                    reface_lines.append(f'    _walk_to_pickup(_figs, {act["who"]!r}, {_pk_expr}, _actions, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    reface_lines.append(f'    _reface_look(_figs, {act["who"]!r}, {_pk_expr}, sb._prev_end_pos)')
                elif kind == "bell" and act["who"] in prev_placed:
                    reface_lines.append(f'    _reface_look(_figs, {act["who"]!r}, [_bell_pt[0] + 0.5, 0.85, _bell_pt[2] + 0.5], sb._prev_end_pos)')
                elif kind == "react" and act.get("target") and (act["who"] in prev_placed or act["target"] in prev_placed):
                    reface_lines.append(f'    _reface_look(_figs, {act["who"]!r}, {act["target"]!r}, sb._prev_end_pos)')
                elif kind == "defend" and act.get("threats"):
                    defender = act["defender"]
                    threats = act["threats"]
                    if defender in prev_placed or any(t in prev_placed for t in threats):
                        if defender not in prev_placed:
                            for tid in threats:
                                if tid in prev_placed:
                                    reface_lines.append(f'    _separate_newcomer(_figs, {tid!r}, {defender!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                        else:
                            for tid in threats:
                                if tid not in prev_placed:
                                    reface_lines.append(f'    _separate_newcomer(_figs, {defender!r}, {tid!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                        reface_lines.append(f'    _reface_look(_figs, {defender!r}, {threats[0]!r}, sb._prev_end_pos)')
                        for tid in threats:
                            reface_lines.append(f'    _reface_look(_figs, {tid!r}, {defender!r}, sb._prev_end_pos)')
            if not is_cut and had_prev:
                for _ni, _na in enumerate(k for k in figs_dict if k not in prev_placed):
                    if kind == "handoff" and _na in (act["giver"], act["receiver"]):
                        continue
                    if kind == "pickup" and _na == act["who"]:
                        continue
                    if kind in ("walk", "run") and _na == act["who"]:
                        reface_lines.append(f'    _separate_walk_start(_figs, {_na!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                    elif _na not in extra_ids:
                        reface_lines.append(f'    _place_crowd_slot(_figs, {_na!r}, {_ni}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
            if kind == "pickup" and not (not is_cut and had_prev and act["who"] in prev_placed):
                spot_name = act.get("spot", "table_top")
                _pk_expr = f'{sp_ref}.get({spot_name!r}, {sp_ref}["center"])'
                reface_lines.append(f'    _place_near_pickup(_figs, {act["who"]!r}, {_pk_expr}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
            for _ei, _ea in enumerate(extra_ids):
                reface_lines.append(f'    _place_crowd_slot(_figs, {_ea!r}, {_ei}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
            if kind in ("walk", "run"):
                reface_lines.append(f'    _separate_walk_end(_figs, {act["who"]!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
                reface_lines.append(f'    _avoid_walk_phasing(_figs, {act["who"]!r}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
            elif kind == "open_chest" and act.get("jump"):
                reface_lines.append(f'    _separate_keys_end(_figs, {act["who"]!r}, {sp_ref}, sb._prev_end_pos, blocked_xz=_blk("{sid}"))')
            # A beat may name a place ("the whole street", "her window"). Apply the framing here,
            # after every act branch has set its own subject, or the branch result wins.
            if beat.place:
                subject_expr = '{"at": ' + sp_ref + f'.get({beat.place!r}, ' + sp_ref + '["center"]), "h": 2.2}'
            call_args.append(f"subject={subject_expr}")
            call_args.append(f"shot={preset!r}")
            if reface_lines:
                lines.append("    _figs = {" + ", ".join(f"{k!r}: {v}" for k, v in figs_dict.items()) + "}")
                uses_actions_var = any("_actions" in ln for ln in reface_lines)
                if uses_actions_var:
                    lines.append("    _actions = [" + ", ".join(actions_parts) + "]")
                lines.extend(reface_lines)
                call_args.append("figs=_figs")
                if uses_actions_var:
                    actions_parts = []
                    call_args.append("actions=_actions")
            else:
                call_args.append("figs={" + ", ".join(f"{k!r}: {v}" for k, v in figs_dict.items()) + "}")
            call_args.append("acts={" + ", ".join(f"{k!r}: {v}" for k, v in acts_dict.items()) + "}")
            if props_parts:
                call_args.append("props=[" + ", ".join(props_parts) + "]")
            if actions_parts:
                call_args.append("actions=[" + ", ".join(actions_parts) + "]")
            if raw_parts:
                call_args.append("raw={" + ", ".join(raw_parts) + "}")
            if sub_expr:
                call_args.append(f"sub_shots={sub_expr}")
            lines.append(f"    _add_shot(sb, {_beat_dur}, " + ", ".join(call_args) + ")")
        lines.append("")

    lines.append("    sb.write(proj_dir)")
    lines.append("    try:")
    lines.append("        from mcshort.cam_bake import bake_raw_cams as _bake_raw_cams")
    lines.append("        _bake_raw_cams(proj_dir)")
    lines.append("    except Exception as _bake_err:")
    lines.append('        print(f"[beatkit] cam bake skipped: {_bake_err}")')
    lines.append("")
    lines.append("")
    lines.append('if __name__ == "__main__":')
    lines.append("    build_autokey(PROJ)")
    lines.append("")
    return "\n".join(lines)


def _generate_narration_md(film: BeatFilm) -> str:
    out = [f"# {film.title}", "", "```narration"]
    cur_clip = None
    for idx, beat in enumerate(film.beats, 1):
        bid = f"{idx:02d}"
        clip = beat.clip or f"{idx:02d}-{beat.mood}"
        if clip != cur_clip:
            wait = f" wait {beat.pause:.2f}" if beat.pause > 0 else ""
            out.append(f"# clip {clip}{wait}")
            cur_clip = clip
        out.append(f"[{bid}] {beat.say.strip()}")
    out.append("```")
    out.append("")
    return "\n".join(out)


def _generate_sound_json(slug: str, film: BeatFilm) -> dict[str, Any]:
    sfx = []
    for idx, beat in enumerate(film.beats, 1):
        bid = f"{idx:02d}"
        sname = beat.sfx or VALID_SFX_DEFAULTS.get(beat.action["do"])
        if sname:
            sfx.append({"cue": bid, "sfx": sname})

    if film.topic == "in-this-town":
        sections = [{"from": "01", "mood": "town", "track": "assets/music/InThisTownMusic.aac", "gain": 0}]
        sad_idx = next((i for i, b in enumerate(film.beats, 1) if b.mood in ("sad", "mercy", "reveal")), None)
        if sad_idx:
            sections.append({"from": f"{sad_idx:02d}", "mood": "sad", "track": "assets/music/in_this_town_sad.m4a", "loop": False, "gain": -2})
        return {
            "film": slug,
            "music": {"track": "assets/music/InThisTownMusic.aac", "gain": -16, "sections": sections},
            "beds": [{"from": "01", "to": f"{len(film.beats):02d}", "bed": "night"}],
            "sfx": sfx,
        }
    if film.topic == "server-lore":
        return {
            "film": slug,
            "music": {
                "track": "assets/music/up_happy.m4a",
                "trackFrom": 2.5,
                "gain": -14,
                "sections": [{"from": "01", "mood": "hope", "track": "assets/music/up_happy.m4a", "gain": 0}],
            },
            "beds": [{"from": "01", "to": f"{len(film.beats):02d}", "bed": "village", "gain": -26}],
            "sfx": sfx,
        }
    return {
        "film": slug,
        "music": {
            "track": "assets/music/explainer_bgm_loop.wav",
            "gain": -12,
            "sections": [{"from": "01", "mood": "explain", "gain": 0}],
        },
        "beds": [{"from": "01", "to": f"{len(film.beats):02d}", "bed": "room"}],
        "sfx": sfx,
    }


def _generate_review_draft(film: BeatFilm) -> str:
    sp_pairs, _ = _parse_setup_payoff(film.setup_payoff)
    sp_lines = "\n".join(f"- {a} -> {b}" for a, b in sp_pairs) or "- (list every planted prop/line -> payoff beat)"
    beat_lines = "\n".join(
        f"- [{i:02d}] DRAFT (inspect CI smoke sheet before shipping): {b.action['do']} — {b.say}"
        for i, b in enumerate(film.beats, 1)
    )
    return f"""# Review — {film.title}

> **STATUS: DRAFT (NOT INSPECTED, NOT PASSED).** Inspect every fresh CI smoke sheet before editing these lines and running Qwen/render.

## Earned Ending Ledger
- Premise (one specific sentence): {film.premise}
- Hook rule (0-3s, readable on mute): {film.hook_rule or film.beats[0].say}
- Costly Causal Act (visible on screen): {film.cost_act}
- Witness / proof: {film.witness or "(fill in who sees the costly act)"}
- Earned payoff: {film.payoff}
- Setup -> Payoff:
{sp_lines}

## Gate / Preflight Output
- Pending: run `python3 scripts/preflight.py <slug> --strict` and CI `render-chunked-tts.yml`.

## Kept WARNs
- None recorded yet.

## Per-Shot Visual Evidence (replace DRAFT after inspecting CI smoke sheets)
{beat_lines}

## Self-Review
1. Mute test: pending CI smoke sheet inspection.
2. Key lines visible at word: pending CI alignment + smoke inspection.
3. Kept WARNs: none yet.
4. Watched final file: not yet rendered.
"""


def _write_plan_template(proj_dir: Path, title: str, topic: str) -> None:
    """Scaffold a lean persistent PLAN.md so 200k-context/weak/fast models keep the plan & worker queue on disk."""
    plan_path = proj_dir / "PLAN.md"
    if plan_path.exists():
        return
    tpl_path = ROOT / "templates" / "PLAN_TEMPLATE.md"
    if not tpl_path.is_file():
        return
    txt = (
        tpl_path.read_text(encoding="utf-8")
        .replace("{{TITLE}}", title)
        .replace("{{SLUG}}", proj_dir.name)
        .replace("{{TOPIC}}", topic)
    )
    plan_path.write_text(txt, encoding="utf-8")


def register_in_root(cid: str, slug: str, width: int = 1080, height: int = 1920) -> None:
    root_tsx = ROOT / "src" / "Root.tsx"
    src = root_tsx.read_text(encoding="utf-8")
    if f'id="{cid}"' in src:
        return
    line = (
        f'    <Composition id="{cid}" component={{McShort}} durationInFrames={{300}} fps={{30}} '
        f'width={{{width}}} height={{{height}}} defaultProps={{{{ ...McShortDefaults, base: "mc-preview/{slug}/short", tail: 0 }}}} '
        f'calculateMetadata={{mcShortMetadata}} />\n'
    )
    src = src.replace("  </>\n);", f"{line}  </>\n);")
    root_tsx.write_text(src, encoding="utf-8")


def compile_film(film: BeatFilm, proj_dir: Path, *, register: bool = False, run_builders: bool = True) -> tuple[list[str], list[str]]:
    errors, warnings = validate_film(film)
    if errors:
        return errors, warnings

    slug = proj_dir.name
    cid = comp_id(slug)
    cfg = TOPIC_CONFIGS[film.topic]
    (proj_dir / "sets").mkdir(parents=True, exist_ok=True)
    (proj_dir / "anim").mkdir(parents=True, exist_ok=True)
    (proj_dir / "audio").mkdir(parents=True, exist_ok=True)

    (proj_dir / "narration.md").write_text(_generate_narration_md(film), encoding="utf-8")
    (proj_dir / "sound.json").write_text(json.dumps(_generate_sound_json(slug, film), indent=2) + "\n", encoding="utf-8")
    (proj_dir / "sets" / "build_sets.py").write_text(_generate_sets_py(slug, film), encoding="utf-8")
    (proj_dir / "anim" / "build_autokey.py").write_text(_generate_autokey_py(slug, film), encoding="utf-8")

    cast_items = list(film.cast.values())
    lead_skin = CAST_PRESETS[cast_items[0]].get("skin", "wide/itt_hero")
    colead_skin = next((CAST_PRESETS[p]["skin"] for p in cast_items[1:] if "skin" in CAST_PRESETS[p]), lead_skin)
    shot_end = f"{len(film.beats):02d}"
    proj_cfg = {
        "slug": slug,
        "topic": film.topic,
        "frameworkVersion": 4,
        **({"width": int(cfg["width"]), "height": int(cfg["height"])} if "width" in cfg else {}),
        "stage": f"public/mc-preview/{slug}",
        "voice": "audio/vo.wav",
        "comp": cid,
        "comp60": f"{cid}-60",
        "sections": {"1": ["01", shot_end]},
        "skins": {"hero": lead_skin, "colead": colead_skin},
        "motion": "vanilla",
        "gaitSync": True,
        "direction": {
            "continuous": True,
            "maxCuts": cfg["maxCuts"],
            "shader": cfg["shader"],
            "cameraStyle": cfg["cameraStyle"],
            "captions": cfg["captions"],
        },
    }
    (proj_dir / "anim" / "project.json").write_text(json.dumps(proj_cfg, indent=2) + "\n", encoding="utf-8")

    review_path = proj_dir / "review.md"
    if not review_path.exists():
        review_path.write_text(_generate_review_draft(film), encoding="utf-8")
    _write_plan_template(proj_dir, film.title, film.topic)

    if run_builders:
        subprocess.run([sys.executable, str(proj_dir / "sets" / "build_sets.py")], cwd=ROOT, check=True)
        subprocess.run([sys.executable, str(proj_dir / "anim" / "build_autokey.py")], cwd=ROOT, check=True)
        from mcshort.cam_bake import bake_raw_cams
        bake_raw_cams(proj_dir)
    if register:
        register_in_root(cid, slug, width=int(cfg.get("width", 1080)), height=int(cfg.get("height", 1920)))

    return [], warnings


def load_story_py(path: Path) -> BeatFilm:
    spec = importlib.util.spec_from_file_location("beatkit_story_mod", str(path))
    if not spec or not spec.loader:
        raise RuntimeError(f"Could not import {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["beatkit_story_mod"] = mod
    spec.loader.exec_module(mod)
    film = getattr(mod, "FILM", None)
    if not isinstance(film, BeatFilm) and getattr(film, "__class__", None).__name__ != "BeatFilm":
        raise ValueError(f"{path} must define `FILM = BeatFilm(...)`.")
    return film


def main() -> int:
    ap = argparse.ArgumentParser(description="Declarative Beat-First Minecraft Short compiler")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_check = sub.add_parser("check", help="Validate a story.py without writing files")
    p_check.add_argument("story", type=Path)

    p_build = sub.add_parser("build", help="Validate & compile story.py into project files")
    p_build.add_argument("story", type=Path)
    p_build.add_argument("--no-register", action="store_true")
    p_build.add_argument("--no-run", action="store_true")

    p_new = sub.add_parser("new", help="Create projects/<slug>/story.py from the BeatKit template")
    p_new.add_argument("title")
    p_new.add_argument("--topic", choices=sorted(TOPIC_CONFIGS), default="in-this-town")

    args = ap.parse_args()

    if args.cmd == "new":
        slug = slugify(args.title)
        proj = ROOT / "projects" / slug
        if proj.exists():
            raise SystemExit(f"projects/{slug} already exists")
        proj.mkdir(parents=True)
        tpl = (ROOT / "templates" / "beat_film_template.py").read_text(encoding="utf-8")
        tpl = tpl.replace("{{TITLE}}", args.title).replace("{{TOPIC}}", args.topic)
        story_path = proj / "story.py"
        story_path.write_text(tpl, encoding="utf-8")
        _write_plan_template(proj, args.title, args.topic)
        import reference_gate
        print(f"Created {story_path} and {proj / 'PLAN.md'} (frameworkVersion=4)")
        print(reference_gate.format_reference_banner(slug))
        print(f"1. Fill projects/{slug}/PLAN.md §§1-5 FIRST (Reference Study Ledger >=2 folders, Scorecard >=5/6, 7-step verb plan)")
        print(f"2. Optional worker check (0 RPM status; exit 4 = do it yourself): python3 scripts/nim_worker.py --status")
        print(f"3. Edit {story_path}, build & run checks (fast models: re-run once after your final edit!):")
        print(f"     python3 scripts/beatkit.py build projects/{slug}/story.py")
        if args.topic == "in-this-town":
            print(f"     npm run check:itt -- projects/{slug}/narration.md")
        print(f"     python3 scripts/preflight.py {slug} --strict && python3 scripts/test_direction.py && npm run typecheck")
        print(f"4. Push to main & dispatch CI smoke audit (0 NIM RPM by default on audit_only=true):")
        print(f"     gh workflow run render-chunked-tts.yml --ref main -f slug={slug} -f composition={comp_id(slug)} -f engine=edge -f audit_only=true")
        return 0

    film = load_story_py(args.story.resolve())
    if args.cmd == "check":
        errors, warnings = validate_film(film)
        for w in warnings:
            print(f"WARN: {w}")
        for e in errors:
            print(f"FAIL: {e}")
        print(f"beatkit check: {len(errors)} FAIL, {len(warnings)} WARN ({len(film.beats)} beats)")
        if film.topic == "in-this-town":
            itt_js = ROOT / "scripts" / "check_itt_script.mjs"
            if itt_js.is_file():
                spoken = _generate_narration_md(film)
                res = subprocess.run(["node", str(itt_js)], input=spoken, capture_output=True, text=True)
                if res.stdout.strip():
                    print("\n--- check:itt (advisory story shape & pace) ---")
                    print(res.stdout.strip())
        if errors:
            print("NEXT: Fix the FAIL lines above in story.py, then re-run `python3 scripts/beatkit.py check ...`.")
        else:
            proj_slug = args.story.resolve().parent.name
            print(f"NEXT: python3 scripts/beatkit.py build {args.story} && python3 scripts/preflight.py {proj_slug} --strict")
        return 1 if errors else 0

    proj_dir = args.story.resolve().parent
    errors, warnings = compile_film(film, proj_dir, register=not args.no_register, run_builders=not args.no_run)
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"FAIL: {e}")
    if errors:
        return 1
    print(f"beatkit build: OK ({len(film.beats)} beats, {len(warnings)} WARN) -> {proj_dir}")
    if film.topic == "in-this-town":
        itt_js = ROOT / "scripts" / "check_itt_script.mjs"
        if itt_js.is_file():
            spoken = _generate_narration_md(film)
            res = subprocess.run(["node", str(itt_js)], input=spoken, capture_output=True, text=True)
            if res.stdout.strip():
                print("\n--- check:itt (advisory story shape & pace) ---")
                print(res.stdout.strip())
    print(f"NEXT: python3 scripts/preflight.py {proj_dir.name} --strict && python3 scripts/test_direction.py && npm run typecheck")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
