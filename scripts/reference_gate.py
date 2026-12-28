#!/usr/bin/env python3
"""
reference_gate.py — Executable Reference-Study, Anti-Clone, Honesty & Anti-Slop Quality Gate.

Why this exists: 200k-context and sub-30/40 AA models skip passive markdown rules in
`topics/in-this-town/reference/`, fabricate `PLAN.md` checkboxes, clone reference plots,
and ship boring, mismatched, physically broken shorts with `0 FAIL` on pure schema checks.

This module enforces the 6-reference baseline (`docs/REFERENCE_BASELINE_CARD.md`) directly
on project data (`PLAN.md`, `narration.md`, `sets/*.voxel.json`, `anim/autokey.json`,
`anim/shots.json`) — even BEFORE staging `direction.json`!

CLI:
  python3 scripts/reference_gate.py --digest [folder]     # compact real-data briefing (fits 200k ctx)
  python3 scripts/reference_gate.py <slug> [--strict] [--require-real-shots]

Pure Python stdlib — safe for laptop-idle checks and GitHub Actions.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "topics" / "in-this-town" / "reference"
CARD_REL = "docs/REFERENCE_BASELINE_CARD.md"
HANDBOOK_REL = "topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md"

# Lighting/state suffixes stripped when checking whether sets are truly distinct base zones.
_ZONE_SUFFIX_RE = re.compile(
    r"-(?:day|night|dawn|dusk|sunset|sunrise|morning|evening|noon|midnight|"
    r"storm|rain|snow|lit|dark|dim|dead|alive|open|closed|cured|party|sleep|"
    r"feast|empty|full|broken|fixed|burnt|warm|cold|winter|summer|home|after)$",
    re.I,
)

# Template placeholders from old & new templates/PLAN_TEMPLATE.md that must NEVER remain.
_PLACEHOLDER_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\(concrete character\b", re.I), "One-line premise"),
    (re.compile(r"\(what a 9-year-old\b", re.I), "Frame-0 hook"),
    (re.compile(r"\(what the hero risks\b", re.I), "Costly causal act"),
    (re.compile(r"\(who sees it\b", re.I), "Witness"),
    (re.compile(r"Early plant\s*->\s*ending payoff", re.I), "Setup -> Payoff"),
    (re.compile(r"\(unique skins;\s*>=2 scenes", re.I), "Cast & scenes"),
    (re.compile(r"\(only real rigs from", re.I), "Cast & scenes"),
    (re.compile(r"<folder-[12]>", re.I), "Reference Study Ledger"),
    (re.compile(r"<real-file-in-folder>", re.I), "Reference Study Ledger"),
    (re.compile(r"\(name 2\+ folders\b", re.I), "Reference Study Ledger"),
    (re.compile(r"\(second real folder\b", re.I), "Reference Study Ledger"),
    (re.compile(r"\(score 0/1\)", re.I), "6-Point Baseline Scorecard"),
    (re.compile(r"\(verb\s*->\s*prev state\b", re.I), "7-Step Key-Verb Action Plan"),
    (re.compile(r"\(verb\s*\(NN\):", re.I), "7-Step Key-Verb Action Plan"),
]

# Mobs NOT present in src/minecraft/mobs/models.ts (BUILT_MOBS).
_UNBUILT_MOBS: dict[str, str] = {
    "snow golem": "snow_golem",
    "ender dragon": "ender_dragon",
    "wither": "wither",
    "elder guardian": "elder_guardian",
    "warden": "warden",
    "phantom": "phantom",
    "breeze": "breeze",
    "camel": "camel",
    "frog": "frog",
    "axolotl": "axolotl",
    "allay": "allay",
    "armadillo": "armadillo",
}

BUILT_MOBS_HINT = (
    "cow, pig, sheep, horse, creeper, zombie, skeleton, villager, player, witch, chicken, "
    "pillager, vindicator, evoker, ravager, vex, zombified_piglin, piglin, piglin_brute, "
    "zombie_villager, iron_golem, cat, bat, wolf, wandering_trader, trader_llama"
)

_UNSTAGEABLE_PROP_RE = re.compile(
    r"\b(?:quilted(?:\s+\w+)?\s+suit|wool\s+suit|sewed\s+(?:him|her|them|it)\s+a|"
    r"measuring\s+tape|knit(?:ted)?\s+sweater)\b",
    re.I,
)

_LEVEL_ZERO_PROSE_RE = re.compile(
    r"\b(?:books?\s+(?:were|was|started)\s+screaming|"
    r"had\s+opinions|"
    r"stirred\s+me\s+back|"
    r"poured\s+himself\s+in|"
    r"arms?\s+got\s+thin|"
    r"head\s+sank|"
    r"coal\s+eyes\s+blinked)\b",
    re.I,
)

_TELL_DONT_SHOW_RE = re.compile(
    r"\b(?:nobody\s+thanks\s+(?:him|her|me|them)|"
    r"everyone\s+says?\s+thank\s+you|"
    r"whole\s+town\s+hugs?\s+(?:him|her|them)\s+back|"
    r"everyone\s+cheered|"
    r"he\s+even\s+smiled|"
    r"she\s+even\s+smiled)\b",
    re.I,
)

_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "onto", "over", "under",
    "then", "than", "but", "not", "are", "was", "were", "has", "have", "had", "her", "his",
    "him", "she", "they", "them", "their", "our", "you", "your", "its", "will", "would",
    "can", "could", "all", "one", "two", "more", "out", "off", "own", "who", "what", "when",
    "where", "why", "how", "did", "does", "been", "being", "about", "just", "very", "also",
    "only", "back", "down", "some", "even", "there", "here", "said", "says",
}

_GENERIC_LEDGER_WORDS = {
    "borrowed", "applied", "used", "stuff", "things", "good", "better", "nice", "great",
    "camera", "pacing", "hook", "payoff", "story", "craft", "lesson", "lessons", "style",
    "rule", "rules", "short", "video", "original", "plot", "folder", "reference", "topic",
    "topics", "town", "instead", "here", "made", "make", "real", "exact", "clear", "concrete",
    "analysis", "readme", "shot-log", "beat", "beats", "step", "steps", "5-beat", "7-step",
    "general", "ideas", "changes", "change", "location", "locations", "daylight", "mob", "mobs",
    "bright", "opening", "open", "closed", "frame", "frames", "night", "day", "morning", "dusk",
    "dawn", "shot", "shots", "time", "first", "second", "third", "last", "line", "lines",
    "wide", "close", "medium", "player", "players", "hand", "hands", "view", "views", "new",
    "old", "end", "ending", "scene", "scenes", "zone", "zones", "set", "sets", "prop", "props",
    "item", "items", "block", "blocks", "villager", "villagers", "zombie", "creeper", "golem",
    "wolf", "cat", "king", "witch", "actor", "actors", "visual", "visuals", "audio", "sound",
    "music", "voice", "text", "caption", "captions", "narration", "script", "film", "episode",
    "part", "one", "two", "three", "four", "five", "six", "seven", "zero", "big", "small",
    "long", "fast", "slow", "hard", "soft", "warm", "cold", "full", "empty", "keep", "keeps",
    "show", "shows", "walk", "run", "move", "moves", "turn", "look", "hold", "holds", "cut",
    "cuts", "face", "faces", "body", "head", "arm", "arms", "left", "right", "front", "side",
    "edge", "top", "bottom", "center", "centre", "high", "low", "angle", "distance", "zoom",
    "phone", "screen", "pixel", "pixels", "action", "actions", "motion", "timing", "detail",
    "details", "setup", "twist", "twists", "stakes", "tension", "reveal", "emotion", "emotional",
    "physical", "visible", "staged", "staging", "framing", "lighting", "world", "place",
    "places", "moment", "moments", "note", "notes", "log", "doc", "docs", "file", "files",
    "card", "section", "table", "list", "check", "checks", "test", "tests", "fix", "fixes",
    "bug", "bugs", "error", "fail", "pass", "warn", "audit", "review", "round", "source",
    "project", "projects", "minecraft", "vanilla", "server", "lore", "summary", "format",
    "level", "floor", "baseline", "metric", "metrics", "average", "total", "count",
    "minutes", "seconds", "clean", "strong", "simple", "natural", "human", "character",
    "characters", "reaction", "reactions", "build", "built", "use", "using", "give", "gives",
    "take", "takes", "puts", "put", "gets", "get", "comes", "goes", "stays", "stay",
    "needs", "must", "never", "always", "every", "same", "next", "back", "away", "into",
}

_NON_SOLID_BLOCKS = {
    "air", "water", "lava", "short_grass", "grass", "fern", "dandelion", "poppy", "torch",
    "wall_torch", "redstone_torch", "soul_torch", "lantern", "soul_lantern", "oak_sapling",
    "soil", "farmland", "carpet", "red_carpet", "white_carpet", "brown_carpet",
    "pressure_plate", "heavy_weighted_pressure_plate", "oak_pressure_plate", "tripwire_hook",
    "flower_pot", "potted_poppy", "cake", "pointed_dripstone", "oak_slab", "spruce_slab",
    "dark_oak_slab", "stone_brick_slab", "stone_slab", "cobblestone_slab", "oak_stairs",
    "spruce_stairs", "stone_stairs", "oak_trapdoor", "spruce_trapdoor", "oak_door",
    "campfire", "wheat", "barrel", "chest", "anvil", "water_cauldron", "cauldron",
    "lectern", "stonecutter", "grindstone", "composter",
}

_PLACE_ITEM_RE = re.compile(
    r"\b(?:set|placed|laid|put)\s+(?:down\s+)?(?:a|an|the|his|her|my|one|two)?\s*(?:\w+\s+){0,2}"
    r"(poppy|flower|apple|golden_apple|emerald|diamond|iron_ingot|ingot|lantern|torch|sword|book|bread|key|pumpkin|potion|cake)\b",
    re.I,
)
_KNOCKBACK_RE = re.compile(
    r"\b(?:launched|knocked|blasted|flung|hurled|sent)\s+(?:\w+\s+){1,3}(?:back|away|flying)\b",
    re.I,
)
_SMELT_RE = re.compile(r"\b(?:smelted|forged|baked)\b", re.I)
_BLOCK_BREAK_RE = re.compile(
    r"\b(?:(?:stone|rock|ore|wall|bricks?)\s+(?:cracked|broke|shattered|split)|cracked\s+(?:stone|rock|ore|wall)|mined\s+(?:through|open))\b",
    re.I,
)
_BACK_REVEAL_RE = re.compile(r"\b(?:across|down|along|on)\s+(?:his|her|its|the\s+\w+'?s)\s+back\b", re.I)
_SIGN_ACTION_RE = re.compile(
    r"\b(?:slapped|hung|nailed|flipped|switched|turned|changed|painted|wrote)\s+(?:up\s+|over\s+|out\s+)?(?:a|an|the|his|her|that)?\s*sign\b",
    re.I,
)
_EMOTIONAL_END_RE = re.compile(
    r"\b(?:poppy|flower|safe|home|forgive|tears|sunrise|dawn|hug|belong|proud|mercy|sorry|saved|friend|family|together|mom|mum|dad)\b",
    re.I,
)
_TENDER_CTA_RE = re.compile(
    r"\b(?:poppy|flower|tears|hug|forgive|mercy|sorry|belong|mom|mum|dad|cry|crying|grave|died|gone|safe\s+home|funeral|buried|alone)\b",
    re.I,
)
_TIME_SKIP_RE = re.compile(
    r"\b(?:next\s+morning|days?\s+later|weeks?\s+later|months?\s+later|years?\s+later)\b",
    re.I,
)
_HOOK_CONTRAST_RE = re.compile(
    r"\b(?:but|except|only|until|never|every|banned|cursed|instead|nobody|yet|still|actually|wrong|missing|secret|trap|afraid|refused|couldn't|wouldn't|broke|cracked|stole|lied|hated|feared|ignored|shunned|outcast|alone|abandoned|locked|forgotten|collid(?:e|es|ed|ing)|crash(?:es|ed|ing)?|vanish(?:es|ed)?|disappear(?:s|ed)?|split(?:ting)?|falling|upside\s+down|two\s+earths|two\s+worlds|end(?:ing)?\s+(?:tonight|today|soon))\b|\?",
    re.I,
)
_CONTRACTION_RE = re.compile(
    r"\b(?:don't|doesn't|didn't|can't|couldn't|won't|wouldn't|shouldn't|isn't|aren't|wasn't|weren't|"
    r"it's|that's|what's|who's|he's|she's|i'm|i'll|i've|i'd|we're|we'll|we've|they're|you're|you'd|you'll|ain't|there's|here's)\b",
    re.I,
)
_COUNT_WORDS = {"two": 2, "three": 3, "four": 4}
_COUNT_ITEM_RE = re.compile(
    r"\b(two|three|four)\s+(?:\w+\s+){0,2}(ingots?|apples?|emeralds?|diamonds?|potions?|poppies|flowers?|books?|swords?|lanterns?|torches|bread|loaves|keys?|bones?)\b",
    re.I,
)
_COUNT_NOUN_NORM = {
    "ingot": "ingot", "ingots": "ingot", "apple": "apple", "apples": "apple",
    "emerald": "emerald", "emeralds": "emerald", "diamond": "diamond", "diamonds": "diamond",
    "potion": "potion", "potions": "potion", "poppy": "poppy", "poppies": "poppy",
    "flower": "flower", "flowers": "flower", "book": "book", "books": "book",
    "sword": "sword", "swords": "sword", "lantern": "lantern", "lanterns": "lantern",
    "torch": "torch", "torches": "torch", "bread": "bread", "loaves": "bread",
    "key": "key", "keys": "key", "bone": "bone", "bones": "bone",
}

_CRACK_LEVEL_RE = re.compile(r"crackiness_(high|medium|med|low)", re.I)
_CRACK_MAP = {"high": 3, "medium": 2, "med": 2, "low": 1}
_HEAL_WORD_RE = re.compile(r"\b(?:heal(?:ed|s|ing)?|repair(?:ed|s|ing)?|seal(?:ed|s)?|fix(?:ed|es)?|cur(?:ed|es|ing)?|mend(?:ed|s)?)\b", re.I)
_HEAL_ITEMS = {"iron_ingot", "golden_apple", "enchanted_golden_apple", "potion", "splash_potion", "lingering_potion", "milk_bucket"}
_REACH_ACTS = {"reach", "place", "knock", "press", "tap", "careTap"}
_CLOSEUP_PRESETS = {"face_closeup", "reaction_closeup", "closeup", "ecu_eye", "detail"}
_WIDE_PRESETS = {"wide", "establishing"}
_REAR_PRESETS = {"over_shoulder", "follow_rear", "ots_left", "ots_right", "ots_dialogue"}


def available_reference_folders(ref_dir: Path | None = None) -> set[str]:
    """Return actual reference bundle directories present under topics/in-this-town/reference/."""
    d = ref_dir or REF_DIR
    if not d.is_dir():
        return set()
    return {p.name for p in d.iterdir() if p.is_dir() and not p.name.startswith(".")}


def base_zone_name(set_name: str) -> str:
    """Strip lighting/weather/time suffixes so `square-day` and `square-night` collapse to `square`."""
    cur = str(set_name or "").strip().lower()
    for _ in range(3):
        nxt = _ZONE_SUFFIX_RE.sub("", cur)
        if nxt == cur or not nxt:
            break
        cur = nxt
    return cur


def _is_v3(x) -> bool:
    return isinstance(x, (list, tuple)) and len(x) == 3 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in x)


def _dist3(a, b) -> float:
    return math.sqrt((float(a[0]) - float(b[0])) ** 2 + (float(a[1]) - float(b[1])) ** 2 + (float(a[2]) - float(b[2])) ** 2)


def _substantive_words(text: str) -> list[str]:
    return [
        w for w in re.findall(r"[A-Za-z0-9_'-]+", text)
        if len(w) >= 3 and w.lower() not in _STOPWORDS
    ]


def _norm_tokens(text: str) -> list[str]:
    return [
        w for w in re.findall(r"[a-z0-9']+", text.lower())
        if len(w) >= 2 and w not in _STOPWORDS
    ]


def _bigrams(tokens: list[str]) -> set[tuple[str, str]]:
    return {(tokens[i], tokens[i + 1]) for i in range(len(tokens) - 1)}


def _extract_section(md: str, heading_re: re.Pattern[str]) -> str:
    lines = md.splitlines()
    start = None
    for i, ln in enumerate(lines):
        if heading_re.match(ln.strip()):
            start = i + 1
            break
    if start is None:
        return ""
    body: list[str] = []
    for ln in lines[start:]:
        if re.match(r"^##\s+", ln.strip()):
            break
        body.append(ln)
    return "\n".join(body).strip()


def _parse_narration_cues(nar_path: Path) -> list[tuple[str, str]]:
    if not nar_path.is_file():
        return []
    out: list[tuple[str, str]] = []
    for ln in nar_path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"^\s*\[(\d{1,3}[a-z]?)\]\s+(.+?)\s*$", ln, re.I)
        if m:
            out.append((m.group(1), m.group(2).strip()))
    return out


def _parse_clip_waits_indexed(nar_path: Path) -> list[tuple[int, float]]:
    """Return (clip_index_0based, wait_seconds) for every `# clip ...` header in narration.md."""
    if not nar_path.is_file():
        return []
    out: list[tuple[int, float]] = []
    clip_idx = -1
    for ln in nar_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if re.match(r"^\s*#\s*clip\b", ln, re.I):
            clip_idx += 1
            m = re.search(r"\bwait\s+(\d+(?:\.\d+)?)", ln, re.I)
            if m:
                out.append((clip_idx, float(m.group(1))))
    return out


def _parse_clip_waits(nar_path: Path) -> list[float]:
    return [w for _, w in _parse_clip_waits_indexed(nar_path)]


def _max_earned_silence(nar_path: Path) -> float:
    """Max `# clip ... wait` on a NON-opening clip (leading silence before [01] doesn't count!)."""
    waits = [w for idx, w in _parse_clip_waits_indexed(nar_path) if idx > 0]
    return max(waits, default=0.0)


def _parse_title(nar_path: Path, plan_txt: str, slug: str) -> str:
    if nar_path.is_file():
        for ln in nar_path.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"^\s*#\s+(.+?)\s*$", ln)
            if m and not m.group(1).lower().startswith("clip "):
                return m.group(1).strip()
    m2 = re.search(r"^\s*#\s*(?:Episode Plan\s*[—-]\s*)?(.+?)\s*$", plan_txt, re.M)
    if m2:
        return m2.group(1).strip()
    return slug.replace("-", " ")


def _read_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _parse_ref_cues(nar_path: Path) -> list[tuple[str, str]]:
    """Parse narration cues from reference scripts including dotted IDs like `[1.me]` or `[4.night]`."""
    if not nar_path.is_file():
        return []
    out: list[tuple[str, str]] = []
    for ln in nar_path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"^\s*\[(\d{1,3}(?:[a-z]|\.[a-z0-9_]+)?)\]\s+(.+?)\s*$", ln, re.I)
        if m:
            out.append((m.group(1), m.group(2).strip()))
    return out


def _load_reference_corpus(ref_dir: Path) -> dict[str, dict]:
    """Load real filenames, markdown text, narration cues, and title per reference bundle."""
    corpus: dict[str, dict] = {}
    if not ref_dir.is_dir():
        return corpus
    for d in sorted(ref_dir.iterdir()):
        if not d.is_dir() or d.name.startswith("."):
            continue
        md_files = sorted(p for p in d.rglob("*.md") if p.is_file())
        rel_names = {p.name.lower() for p in md_files}
        rel_paths = {p.relative_to(d).as_posix().lower() for p in md_files}
        # Only pull up to ~160KB per file for fast stdlib anchoring
        text_parts = []
        for p in md_files:
            if p.stat().st_size <= 160_000:
                text_parts.append(p.read_text(encoding="utf-8", errors="replace"))
        joined_low = "\n".join(text_parts).lower()
        nar_p = d / "source" / "narration.md"
        cues = _parse_ref_cues(nar_p) if nar_p.is_file() else []
        title = ""
        if nar_p.is_file():
            title = _parse_title(nar_p, "", d.name)
        elif (d / "README.md").is_file():
            title = _parse_title(d / "README.md", "", d.name)
        corpus[d.name] = {
            "dir": d,
            "md_files": [p.relative_to(d).as_posix() for p in md_files],
            "file_names": rel_names | rel_paths,
            "text_low": joined_low,
            "cues": cues,
            "title": title,
        }
    return corpus


def _line_verifies_reference(line: str, folder: str, ref_info: dict) -> bool:
    """True when a PLAN.md ledger line cites a unique real file, real numeric metric, or >=2 folder-specific terms."""
    low = line.lower()
    text_low = ref_info["text_low"]
    # 1) Unique real markdown file inside that folder (NOT generic readme.md / analysis.md / shot-log.md alone!)
    generic_names = {"readme.md", "analysis.md", "shot-log.md"}
    for fname in ref_info["file_names"]:
        base = fname.split("/")[-1]
        if len(fname) >= 5 and fname in low and base not in generic_names:
            return True
    # 2) Concrete numeric metric present in the folder's actual docs (e.g. 1.80s, 145.4, 2.03s, 71%, 1.1m).
    # Generic buzzwords ("5-beat", "7-step") and trivial round percentages (0%, 50%, 100%) do NOT bypass!
    metrics = re.findall(r"\b\d+\.\d+s\b|\b\d{2,3}\.\d\b|(?<!\d)(?!0%|50%|100%)\d{1,3}%(?!\w)|\b\d+\.\d+m\b", low)
    if any(m in text_low for m in metrics):
        return True
    # 3) Remove boilerplate/folder path, require >= 2 non-generic substantive words present in the reference docs.
    #    Bare `ANALYSIS.md` / `SHOT-LOG.md` does NOT reduce the threshold!
    cleaned = re.sub(r"topics/in-this-town/reference/[^\s`:)]+", " ", low)
    cleaned = cleaned.replace(folder.lower(), " ")
    # Exclude words after "original plot:" so new-story nouns don't fake study
    cleaned = re.split(r"\boriginal\s+(?:plot|story|idea)\s*:", cleaned, maxsplit=1)[0]
    words = [
        w for w in re.findall(r"[a-z0-9][a-z0-9-]{2,}", cleaned)
        if w not in _STOPWORDS and w not in _GENERIC_LEDGER_WORDS
    ]
    unique_hits = {w for w in words if re.search(rf"(?<![a-z0-9]){re.escape(w)}(?![a-z0-9])", text_low)}
    return len(unique_hits) >= 2


def _raw_voxel_grid(voxel_path: Path) -> dict[tuple[int, int, int], str]:
    """Return full non-air block grid applying voxel ops in order."""
    grid: dict[tuple[int, int, int], str] = {}
    vd = _read_json(voxel_path)
    if not vd:
        return grid
    pal = vd.get("palette") or {}
    for op in vd.get("ops") or []:
        if not isinstance(op, dict):
            continue
        raw_blk = str(pal.get(op.get("block"), op.get("block") or ""))
        base = raw_blk.split("[")[0].replace("minecraft:", "").strip().lower()
        kind = op.get("op")
        if kind == "block" and _is_v3(op.get("at")):
            pts = [(int(op["at"][0]), int(op["at"][1]), int(op["at"][2]))]
        elif kind == "fill" and _is_v3(op.get("from")) and _is_v3(op.get("to")):
            a, b = op["from"], op["to"]
            pts = [
                (x, y, z)
                for x in range(min(int(a[0]), int(b[0])), max(int(a[0]), int(b[0])) + 1)
                for y in range(min(int(a[1]), int(b[1])), max(int(a[1]), int(b[1])) + 1)
                for z in range(min(int(a[2]), int(b[2])), max(int(a[2]), int(b[2])) + 1)
            ]
        else:
            continue
        for pt in pts:
            if not base or base == "air":
                grid.pop(pt, None)
            else:
                grid[pt] = base
    return grid


def _voxel_grid_and_solids(voxel_path: Path) -> tuple[dict[tuple[int, int, int], str], set[tuple[int, int, int]], set[tuple[int, int, int]]]:
    grid = _raw_voxel_grid(voxel_path)
    solids: set[tuple[int, int, int]] = set()
    furnaces: set[tuple[int, int, int]] = set()
    for pt, base in grid.items():
        if base in ("furnace", "blast_furnace", "smoker"):
            furnaces.add(pt)
        if base and base not in _NON_SOLID_BLOCKS and not any(
            suf in base for suf in ("_slab", "_stairs", "_trapdoor", "_door", "_carpet", "_fence", "_pane", "_wall")
        ):
            solids.add(pt)
    return grid, solids, furnaces


def _solid_voxel_set(voxel_path: Path) -> tuple[set[tuple[int, int, int]], set[tuple[int, int, int]]]:
    """Return (opaque_full_cubes, furnace_cells) applying voxel ops in order so carved `air` removes solids."""
    _, solids, furnaces = _voxel_grid_and_solids(voxel_path)
    return solids, furnaces


def _actor_pos_start(fv: dict) -> list[float] | None:
    pts = _actor_path_pts(fv)
    return pts[0] if pts else None


def _actor_pos_end(fv: dict) -> list[float] | None:
    pts = _actor_path_pts(fv)
    return pts[-1] if pts else None


_MATERIAL_ROOTS = ("gold", "iron", "copper", "diamond", "netherite", "coal", "emerald", "lapis", "redstone", "quartz", "stone")


def _same_craft_material(raw_item: str, out_item: str) -> bool:
    for mat in _MATERIAL_ROOTS:
        if mat in raw_item and mat in out_item:
            return True
    return False


def _has_cycle(val: object) -> bool:
    return val is not None and val not in ([], "", {})


def _is_non_solid_fire_base(blk: str | None) -> bool:
    if not blk:
        return True
    b = blk.lower()
    if b in (
        "air", "water", "flowing_water", "lava", "flowing_lava",
        "torch", "wall_torch", "soul_torch", "lantern", "soul_lantern",
        "poppy", "dandelion", "cornflower", "oxeye_daisy", "rose_bush", "blue_orchid",
        "allium", "azure_bluet", "lily_of_the_valley", "short_grass", "tall_grass",
        "fern", "large_fern", "sapling", "oak_sapling", "birch_sapling", "spruce_sapling",
        "sweet_berry_bush", "cobweb", "string", "tripwire",
    ):
        return True
    return any(b.endswith(suf) for suf in ("_tulip", "_sapling", "_flower", "_carpet", "_banner", "_sign", "_button", "_pressure_plate"))


def _actor_pos_at_frame(fv: dict, frame: int) -> list[float] | None:
    if not isinstance(fv, dict):
        return None
    kpts = [
        (float(k.get("f", 0)), list(k["at"]))
        for k in (fv.get("keys") or [])
        if isinstance(k, dict) and _is_v3(k.get("at")) and isinstance(k.get("f", 0), (int, float))
    ]
    if kpts:
        kpts.sort(key=lambda pair: pair[0])
        if frame <= kpts[0][0]:
            return kpts[0][1]
        for (f0, p0), (f1, p1) in zip(kpts, kpts[1:]):
            if frame <= f1:
                t = 0.0 if f1 <= f0 else (frame - f0) / (f1 - f0)
                return [p0[i] + (p1[i] - p0[i]) * t for i in range(3)]
        return kpts[-1][1]
    return _actor_pos_end(fv) or _actor_pos_start(fv)


def _has_overhead_cover(pt: list[float], grid: dict[tuple[int, int, int], str], *, max_h: int = 12) -> bool:
    """True if any opaque shade block sits directly over the actor's XZ footprint (+-0.35m)."""
    px, iy, pz = float(pt[0]), math.floor(float(pt[1])), float(pt[2])
    cols = {
        (math.floor(px + dx), math.floor(pz + dz))
        for dx in (-0.35, 0.0, 0.35)
        for dz in (-0.35, 0.0, 0.35)
    }
    for cx, cz in cols:
        for y in range(iy + 2, iy + max_h + 1):
            blk = grid.get((cx, y, cz))
            if not blk:
                continue
            bl = blk.lower()
            if bl in ("air", "water", "torch", "wall_torch", "lantern", "soul_lantern", "glass", "tinted_glass"):
                continue
            if "stained_glass" in bl or bl.endswith("_glass_pane") or bl == "glass_pane":
                continue
            return True
    return False


def _segment_hits_solid(p1: list[float], p2: list[float], solids: set[tuple[int, int, int]], y_levels: tuple[int, ...]) -> tuple[int, int, int] | None:
    steps = max(8, int(_dist3([p1[0], 0.0, p1[2]], [p2[0], 0.0, p2[2]]) * 8))
    for i in range(1, steps):
        t = i / steps
        x = float(p1[0]) + (float(p2[0]) - float(p1[0])) * t
        z = float(p1[2]) + (float(p2[2]) - float(p1[2])) * t
        cx, cz = math.floor(x), math.floor(z)
        for y in y_levels:
            if (cx, y, cz) in solids:
                return (cx, y, cz)
    return None


def _held_transfers(sspec: dict) -> list[tuple[str, str, str, int]]:
    """Return list of (giver, receiver, item, frame) for held-item giver->receiver switches in a shot."""
    raw = sspec.get("raw") if isinstance(sspec.get("raw"), dict) else {}
    held = raw.get("held") if isinstance(raw.get("held"), dict) else {}
    losses: list[tuple[str, str, int]] = []
    gains: list[tuple[str, str, int]] = []
    for aid, seq in held.items():
        if not isinstance(seq, list):
            continue
        prev = None
        for idx, e in enumerate(seq):
            if not isinstance(e, dict):
                continue
            item = str(e.get("item") or "").strip().lower() or None
            f = int(e.get("f", 0)) if isinstance(e.get("f", 0), (int, float)) else 0
            if idx == 0 and f == 0:
                prev = item
                continue
            if item != prev:
                if prev is not None:
                    losses.append((aid, prev, f))
                if item is not None:
                    gains.append((aid, item, f))
                prev = item
    out: list[tuple[str, str, str, int]] = []
    for ga, gi, gf in losses:
        for ra, ri, rf in gains:
            if ga != ra and (gi == ri or gi.endswith(ri) or ri.endswith(gi)):
                out.append((ga, ra, gi, max(gf, rf)))
    return out


_HOSTILE_MOBS = {"zombie", "skeleton", "creeper", "pillager", "vindicator", "evoker", "ravager", "witch", "piglin_brute"}
_THREAT_ACTS = {"charge", "attack", "aim", "fire", "bite", "roar"}
_SHADE_CUE_RE = re.compile(
    r"\b(?:hiding\s+from\s+(?:the\s+)?(?:sun|daylight|sunlight)|in\s+(?:the\s+)?(?:shade|shadow)|under\s+(?:the\s+)?(?:oak\s+|shade\s+|tree\s+)?(?:shade|shadow|tree|canopy|cover|overhang|roof))\b",
    re.I,
)
_STEP_SUN_RE = re.compile(r"\bstep(?:ped|s)?\s+(?:straight\s+|right\s+)?(?:out\s+)?into\s+(?:bright\s+|full\s+|the\s+|morning\s+){0,2}sun(?:light)?\b", re.I)
_CRAFT_OR_SMELT_ITEM_UPGRADE_RE = re.compile(r"(?:^raw_|_ore$|_ingot$)")
_FINISHED_GEAR_RE = re.compile(r"_(?:helmet|chestplate|leggings|boots|sword|pickaxe|axe|shovel|hoe|ingot)$")
_WELL_SET_TOKEN_RE = re.compile(r"(?:^|[-_])well(?:[-_]|$)", re.I)
_WELL_PREMISE_RE = re.compile(r"\b(?:live[sd]?|living|trapped|stays?|stuck)\s+(?:in|inside)\s+(?:a|the|this|that)\s+well\b", re.I)
_MINING_VERB_RE = re.compile(r"\b(?:mined?|mining|dug|digging|swung|broke|struck|pickaxe)\b", re.I)
_PROCESS_VERB_RE = re.compile(r"\b(?:smelt(?:ed|ing)?|craft(?:ed|ing)?|forged?|smithed|smithing|hammered)\b", re.I)


def _actor_hidden_at_f0(fv: dict) -> bool:
    """True if actor starts hidden at frame 0 (so swapping in a healed variant at contact passes!)."""
    if not isinstance(fv, dict):
        return False
    hid = bool(fv.get("hidden", False))
    for k in fv.get("keys") or []:
        if not isinstance(k, dict) or "hidden" not in k:
            continue
        kf = k.get("f", 0)
        if isinstance(kf, (int, float)) and kf <= 0:
            hid = bool(k["hidden"])
    return hid


def _norm_yaw_deg(yaw: float) -> float:
    return ((float(yaw) + 180.0) % 360.0) - 180.0


def _subject_actor_ids(subj, figs: dict) -> list[str]:
    if isinstance(subj, str):
        if subj in figs:
            return [subj]
        if subj.startswith("face:") and subj[5:] in figs:
            return [subj[5:]]
        if subj.startswith(("two:", "group:")):
            ids = [x.strip() for x in subj.split(":", 1)[1].split(",") if x.strip() in figs]
            if ids:
                return ids
    return list(figs.keys())[:1]


def _text_buried_in_solid(at: list[float], face: str, solids: set[tuple[int, int, int]]) -> tuple[int, int, int] | None:
    """Return the solid cell if a wall-sign text sits inside its depth instead of flush on its face."""
    x, y, z = float(at[0]), float(at[1]), float(at[2])
    cx, cy, cz = math.floor(x), math.floor(y), math.floor(z)
    if (cx, cy, cz) not in solids:
        return None
    if face in ("+z", "-z"):
        frac = z - cz
        return (cx, cy, cz) if 0.08 < frac < 0.92 else None
    if face in ("+x", "-x"):
        frac = x - cx
        return (cx, cy, cz) if 0.08 < frac < 0.92 else None
    return (cx, cy, cz)


def _actor_path_pts(fv: dict) -> list[list[float]]:
    if not isinstance(fv, dict):
        return []
    via = ((fv.get("walk") or {}).get("via") or []) if isinstance(fv.get("walk"), dict) else []
    pts = [list(p) for p in via if _is_v3(p)]
    if pts:
        return pts
    for k in fv.get("keys") or []:
        if isinstance(k, dict) and _is_v3(k.get("at")):
            pts.append(list(k["at"]))
    if pts:
        return pts
    if _is_v3(fv.get("at")):
        return [list(fv["at"])]
    return []


def _min_dist_to_path(pts: list[list[float]], target: list[float]) -> float:
    if not pts:
        return float("inf")
    if len(pts) == 1:
        return _dist3(pts[0], target)
    best = float("inf")
    for a, b in zip(pts, pts[1:]):
        dx, dy, dz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
        den = dx * dx + dy * dy + dz * dz
        t = 0.0 if den <= 1e-9 else max(0.0, min(1.0, ((target[0] - a[0]) * dx + (target[1] - a[1]) * dy + (target[2] - a[2]) * dz) / den))
        q = [a[0] + t * dx, a[1] + t * dy, a[2] + t * dz]
        best = min(best, _dist3(q, target))
    return best


def _crack_level_for_actor(aid: str, cast: dict) -> tuple[str, int] | None:
    """If actor belongs to a mob with vanilla crackiness variants, return (mob, crack_level 0..3)."""
    cs = cast.get(aid)
    if not isinstance(cs, dict):
        return None
    mob = str(cs.get("mob") or "").lower()
    if mob not in ("iron_golem",):
        return None
    lvl = 0
    for ov in cs.get("overlays") or []:
        m = _CRACK_LEVEL_RE.search(str(ov))
        if m:
            lvl = max(lvl, _CRACK_MAP[m.group(1).lower()])
    return mob, lvl


def _shot_is_uniform_placeholder(shots_json: dict, *, min_shots: int = 12) -> tuple[bool, str]:
    slist = shots_json.get("shots")
    if not isinstance(slist, list) or len(slist) < min_shots:
        return False, ""
    durs = [int(s.get("b", 0)) - int(s.get("a", 0)) + 1 for s in slist if isinstance(s, dict)]
    cams = [str(s.get("cam") or "") for s in slist if isinstance(s, dict)]
    if not durs:
        return False, ""
    most_dur = max(set(durs), key=durs.count)
    same_dur_frac = durs.count(most_dur) / len(durs)
    wide_frac = sum(1 for c in cams if c in ("wide", "")) / max(1, len(cams))
    if same_dur_frac >= 0.8 and wide_frac >= 0.8:
        return True, f"{durs.count(most_dur)}/{len(durs)} shots identical ({most_dur}f) and {sum(1 for c in cams if c in ('wide',''))}/{len(cams)} cam='wide'"
    return False, ""


def _shot_has_real_handoff(sspec: dict) -> bool:
    raw = sspec.get("raw") if isinstance(sspec.get("raw"), dict) else {}
    acts = sspec.get("acts") if isinstance(sspec.get("acts"), dict) else {}
    # 1) Held loss on giver + held gain on receiver in the same shot
    held = raw.get("held") if isinstance(raw.get("held"), dict) else {}
    losses: list[tuple[str, str]] = []
    gains: list[tuple[str, str]] = []
    for aid, seq in held.items():
        if not isinstance(seq, list):
            continue
        prev = None
        for idx, e in enumerate(seq):
            if not isinstance(e, dict):
                continue
            item = e.get("item") or None
            f = e.get("f", 0)
            if idx == 0 and f == 0:
                prev = item
                continue
            if item != prev:
                if prev is not None:
                    losses.append((aid, str(prev)))
                if item is not None:
                    gains.append((aid, str(item)))
                prev = item
    for ga, gi in losses:
        for ra, ri in gains:
            if ga != ra and (gi == ri or gi.endswith(ri) or ri.endswith(gi)):
                return True
    # 2) raw.items with explicit pickup by another actor OR present/patChest + reach + lookHands WITH an actual prop present
    if any(isinstance(it, dict) and isinstance(it.get("pickup"), dict) and it["pickup"].get("by") for it in (raw.get("items") or [])):
        return True
    has_prop = any(
        isinstance(seq, list) and any(isinstance(e, dict) and e.get("item") for e in seq)
        for seq in held.values()
    ) or bool(raw.get("items"))
    all_kinds = {str(a.get("kind") or "") for lst in acts.values() if isinstance(lst, list) for a in lst if isinstance(a, dict)}
    return bool(has_prop and {"palms", "present", "patChest"} & all_kinds and "reach" in all_kinds and "lookHands" in all_kinds)


def _shot_pocket_anchor(sp: dict, fallback: tuple[float, float] | None) -> tuple[float, float] | None:
    """Return a cheat-resistant (x, z) anchor for spatial-pocket streak checks."""
    cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
    subj = cam.get("subject")
    figs = sp.get("figs") if isinstance(sp.get("figs"), dict) else {}
    def _fig_xz(fv) -> tuple[float, float] | None:
        if not isinstance(fv, dict):
            return None
        if _is_v3(fv.get("at")):
            return (float(fv["at"][0]), float(fv["at"][2]))
        via = ((fv.get("walk") or {}).get("via") or []) if isinstance(fv.get("walk"), dict) else []
        for p in via:
            if _is_v3(p):
                return (float(p[0]), float(p[2]))
        return None
    all_pts = [p for fv in figs.values() if (p := _fig_xz(fv)) is not None]
    if isinstance(subj, dict) and _is_v3(subj.get("at")):
        cand = (float(subj["at"][0]), float(subj["at"][2]))
        # Trust cam.subject.at only when no actors have concrete coords OR an actor is actually near it (blocks spoofed [999,0,0]).
        if not all_pts or any(math.hypot(cand[0] - px, cand[1] - pz) <= 8.0 for px, pz in all_pts):
            return cand
    if isinstance(subj, str) and figs:
        ids = _subject_actor_ids(subj, figs)
        pts = [p for aid in ids if (p := _fig_xz(figs.get(aid))) is not None]
        if pts:
            return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    if all_pts:
        return (sum(p[0] for p in all_pts) / len(all_pts), sum(p[1] for p in all_pts) / len(all_pts))
    return fallback


def _is_continuous_camera_move(prev_cam: dict, cur_cam: dict) -> bool:
    """True when consecutive shots genuinely continue a moving pan/pullback without cutting."""
    if str(cur_cam.get("move") or "").lower() in ("cut", "static", "hold", "locked"):
        return False
    p_az0, p_az1 = prev_cam.get("azimuth"), prev_cam.get("azimuthTo")
    c_az0, c_az1 = cur_cam.get("azimuth"), cur_cam.get("azimuthTo")
    p_fv0, p_fv1 = prev_cam.get("fov"), prev_cam.get("fovTo")
    c_fv0, c_fv1 = cur_cam.get("fov"), cur_cam.get("fovTo")
    def _is_num(v) -> bool:
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    if not all(_is_num(v) for v in (p_az0, p_az1, c_az0, p_fv0, p_fv1, c_fv0)):
        return False
    if abs(float(p_az1) - float(c_az0)) > 1e-3 or abs(float(p_fv1) - float(c_fv0)) > 1e-3:
        return False
    p_el1, c_el0 = prev_cam.get("elevationTo"), cur_cam.get("elevation")
    if _is_num(p_el1) and _is_num(c_el0) and abs(float(p_el1) - float(c_el0)) > 1e-3:
        return False
    moved = (
        abs(float(p_az1) - float(p_az0)) > 1.0
        or abs(float(p_fv1) - float(p_fv0)) > 1.0
        or (_is_num(c_az1) and abs(float(c_az1) - float(c_az0)) > 1.0)
        or (_is_num(c_fv1) and abs(float(c_fv1) - float(c_fv0)) > 1.0)
    )
    return moved


def _check_reference_clone(
    title: str,
    cue_items: list[tuple[str, str]],
    corpus: dict[str, dict],
    *,
    proj_path: Path | None = None,
) -> list[str]:
    """Catch plots/titles/hooks/CTAs cloned from the reference library."""
    hits: list[str] = []
    if not cue_items:
        return hits
    proj_real = proj_path.resolve() if proj_path is not None else None
    self_folders = {
        folder for folder, info in corpus.items()
        if proj_real is not None and proj_real == (info["dir"] / "source").resolve()
    }
    title_low = title.lower()
    hook_low = cue_items[0][1].lower()
    end_low = cue_items[-1][1].lower()
    proj_toks = _norm_tokens(" ".join(t for _, t in cue_items))
    proj_bg = _bigrams(proj_toks)
    hook_toks = set(_norm_tokens(hook_low))
    end_toks = set(_norm_tokens(end_low))

    # Specific known clone skeletons from Film #4 (`the-player-who-sold-everything-for-a-zombie`)
    if "the-player-who-sold-everything-for-a-zombie" not in self_folders:
        if re.search(
            r"\bthe\s+(?:player|kid|boy|girl|villager|noob)\s+who\s+(?:sold|bought|traded|spent|gave|kept)\b.*\bfor\s+(?:a|an|one)\b",
            title_low,
        ):
            hits.append(
                f"REFERENCE_PLOT_CLONE: title '{title}' clones Film #4's title template ('The Player Who Sold Everything For A Zombie')! "
                "FIX: invent an original premise & title architecture instead of reskinning a reference episode."
            )
        if re.search(
            r"\bthis\s+(?:player|kid|boy|girl|villager)\s+(?:sold|bought|traded|spent)\b.*\bfor\s+(?:a|an|one)\b",
            hook_low,
        ):
            hits.append(
                f"REFERENCE_PLOT_CLONE [01]: hook '{cue_items[0][1]}' clones Film #4's opening line ('This player sold everything, but for a zombie.')! "
                "FIX: write a fresh curiosity-gap hook (question, paradox, or unexpected vanilla rule)."
            )
        if re.search(
            r"\bsubscribe\s+if\s+you'?d\b.*\b(?:friend|golem|zombie|pet|wolf|cat|mob)\b",
            end_low,
        ):
            hits.append(
                f"REFERENCE_PLOT_CLONE [{cue_items[-1][0]}]: closing CTA '{cue_items[-1][1]}' clones Film #4's ending line ('Subscribe if you'd share everything for a friend.')! "
                "FIX: end on a visual callback/breathing beat instead of copying Film #4's CTA template."
            )

    title_toks = set(_norm_tokens(title_low))
    for folder, info in sorted(corpus.items()):
        if folder in self_folders:
            continue
        rtitle_raw = re.sub(r"^narration\s*[—-]\s*", "", str(info.get("title") or ""), flags=re.I)
        rtitle_toks = set(_norm_tokens(rtitle_raw))
        if title_toks and rtitle_toks:
            shared_t = title_toks & rtitle_toks
            tj = len(shared_t) / max(1, len(title_toks | rtitle_toks))
            if len(shared_t) >= 3 and tj >= 0.55:
                hits.append(
                    f"REFERENCE_PLOT_CLONE: title '{title}' overlaps `{folder}` title '{rtitle_raw}' (Jaccard={tj:.2f})! "
                    "FIX: pick an original premise and title instead of reskinning a reference episode."
                )
        rcues = info.get("cues") or []
        if not rcues:
            continue
        rhook_toks = set(_norm_tokens(rcues[0][1]))
        rend_toks = set(_norm_tokens(rcues[-1][1]))
        if hook_toks and rhook_toks:
            hj = len(hook_toks & rhook_toks) / max(1, len(hook_toks | rhook_toks))
            if hj >= 0.55:
                hits.append(
                    f"REFERENCE_PLOT_CLONE [01]: hook matches `{folder}` line [01] (Jaccard={hj:.2f}: '{rcues[0][1]}'). "
                    "FIX: borrow craft rules (bright Frame 0, curiosity gap), NEVER paraphrase a reference's hook!"
                )
        if end_toks and rend_toks and len(end_toks & rend_toks) >= 3:
            ej = len(end_toks & rend_toks) / max(1, len(end_toks | rend_toks))
            if ej >= 0.50:
                hits.append(
                    f"REFERENCE_PLOT_CLONE [{cue_items[-1][0]}]: ending matches `{folder}` closing line (Jaccard={ej:.2f}: '{rcues[-1][1]}'). "
                    "FIX: write an original payoff ending that fits THIS story."
                )
        rtoks = _norm_tokens(" ".join(t for _, t in rcues))
        rbg = _bigrams(rtoks)
        if len(proj_bg) >= 15 and len(rbg) >= 15:
            ov = len(proj_bg & rbg) / max(1, min(len(proj_bg), len(rbg)))
            if ov >= 0.14:
                hits.append(
                    f"REFERENCE_PLOT_CLONE: narration shares {ov:.0%} bigram overlap with `{folder}/source/narration.md`! "
                    "FIX: redesign the story engine, obstacle, and ending instead of rewriting a reference script."
                )
    return list(dict.fromkeys(hits))


def build_reference_digest(ref_dir: Path | None = None, only_folder: str | None = None) -> str:
    """Emit a compact, single-screen real-data digest of the 7 reference bundles for 200k / sub-30-40 models."""
    rdir = ref_dir or REF_DIR
    corpus = _load_reference_corpus(rdir)
    if only_folder:
        if only_folder not in corpus:
            raise SystemExit(f"Unknown reference folder '{only_folder}'. Available: {sorted(corpus)}")
        targets = {only_folder: corpus[only_folder]}
    else:
        targets = corpus

    lines = [
        "=== KMANINCRAFT 7-REFERENCE BASELINE DIGEST (REAL FILES ON DISK) ===",
        "Rule: Borrow CRAFT (pacing, hooks, vanilla mechanics, handoffs, silence, callbacks). NEVER clone a reference plot/title/hook/CTA!",
        "IMPORTANT: Do NOT just echo numbers from this digest into PLAN.md — actually open >= 2 reference folders (ANALYSIS.md / source/narration.md / handbook)!",
        "",
    ]
    for name, info in sorted(targets.items()):
        md_preview = ", ".join(info["md_files"][:4])
        cues = info["cues"]
        words = sum(len(t.split()) for _, t in cues)
        extra = ""
        if cues:
            extra = f" | {len(cues)} cues, {words} words | hook='{cues[0][1]}' | end='{cues[-1][1]}'"
        elif name == "gary-overslept":
            extra = " | 1.80s median shot (open ANALYSIS.md for runtime & callback structure)"
        elif name == "feudalism-explained-using-minecraft":
            extra = " | 43 shots / 82.27s, 1.73s median (44%<=1.5s, 63%<=2.0s), luma_f0=118.0, 3 quoted interrupts, red territory grid / hay pyramid / 1351 billboard / birds_eye <-> low_angle / sepia flashback"
        lines.append(f"- {name}/ [{md_preview}]{extra}")
    lines.extend([
        "",
        "REAL REFERENCE FLOOR (STOP WRITING 20-CUE FETCH-QUEST SLOP!):",
        "  * Shortest reference (Film #4): 29 cues / 260 words; viral InThisTown hits: 36-74 cues / 402-713 words (2.0-2.55s median shots).",
        "  * 7-Beat Viral Script DNA (75k competitor): [1] Concrete rule hook+name -> [2] Specific numbers -> [3] SO/BUT/THEN causal pivots -> [4] 2-3 tiny quoted interrupts (2-5w) -> [5] Act light shift -> [6] Exact-phrase reversal -> [7] Visual callback/loop.",
        "  * Full fw4 episodes (>= 16 shots) FAIL if < 26 cues OR < 240 words, OR if PLAN.md lies about zone counts/shade/handoffs/silence/bursts!",
        "",
        "HARD GATES ENFORCED BY reference_gate.py (fw >= 4):",
        "  1. PLAN.md §§1-5 filled honestly; §2 cites >=2 folders + REAL file/metric/term inside each (verified on disk!).",
        "  2. NO cloning reference titles/hooks/CTAs/scripts (e.g. 'The Player Who ... For A ...', 'Subscribe if you'd ... for a friend').",
        "  3. >=2 distinct base zones (`market-day`/`market-dawn` = 1 zone!), <=6 consecutive shots per set variant.",
        "  4. NO flat wide->wide cuts, NO duplicate same-subject closeups, NO identical consecutive (set, shot, subject).",
        "  5. Frame-0 hook has paradox/question/contrast; >=1 earned silence `# clip ... wait 0.7..2.0`; NO Subscribe killing a tender ending; NO robotic 0-question/0-quote synopsis.",
        "  6. Physical & geometry truth on raw autokey.json + voxel sets: NO FLOATING_LANTERN, NO HANDOFF_BLOCKED_WALL (solid block between giver/receiver) or HANDOFF_TELEPORT_GAP (>1.85m w/o raw.items arc), NO HELD_ITEM_CROSS_SHOT_MORPH (gold_ingot->golden_helmet w/o smelt/craft!), NO ORE_TO_INGOT_SKIP, NO THREAT_ACTOR_VANISHED, NO SHADE_CLAIM_NO_COVER / SUN_STEP_NOT_FROM_SHADE, NO TINY_WELL_PUDDLE / WELL_PREMISE_MISMATCH, NO DEAD_SUNDISC_NO_CYCLE, NO FIRE_IN_AIR, NO reach>2.6m, NO crack-level heal without cause or swap before contact, NO item landed inside solid block.",
        "  7. Burst allowlist in PLAN.md §5 must list EVERY shot with `raw.bursts` (consequence only). PLACEHOLDER_SHOTS_JSON (uniform 90f 'wide') FAILS `--strict` & CI/ship checks!",
        "  8. Use `python3 scripts/beatkit.py` (`story.py`) unless you need custom geometry — and verify real visuals in `npm run tester -- <slug> --copy --raw --build-only`.",
        "  9. Living motion & baseline parity: NO frozen `raw.cam` (`BAKED_CAM_FROZEN`), NO copy-pasted camera setups (`BAKED_CAM_REPETITIVE` — ban repetitive moves, NOT slow pans/motion), >=0.85 `expr`/shot (`EXPR_DENSITY_LOW`), <=22% `lookUp` (`LOOKUP_SPAM`), >=25% interactive prop/FX shots (`LOW_INTERACTIVE_PROPS`). Simulations: original concept (`SIM_TEMPLATE_CLONE`), answer 3-Question Gimmick (`why`/`goal`/`watch`, `SIM_MISSING_3Q_GIMMICK`), accelerate back half (`SIM_NO_BACKHALF_ESCALATION`). Gravity-flip actors use `cast[id][\"upsideDown\"] = True`.",
        "  10. NO cut-off worlds or flat pancake planets: outdoor sets require >=40×40 ground (`WORLD_TOO_SMALL`), enabled `.backdrop.json` w/ `radius >= 150` (default `220`, `BACKDROP_DISABLED_CUT_WORLD`), and zero exposed horizon drop-offs (`WORLD_EDGE_VOID`). Build sky planets with `st.add_planet_sphere(...)` (never flat slabs or detached floating houses!).",
        "  11. STRICT anti-garbage locks (`python3 scripts/common_sense.py <slug>` — enforced in `safecraft.py`, `reference_gate.py`, AND `tester.py --copy`!): NO detached floating houses/islands (`FLOATING_STRUCTURE_DETACHED`), NO all-back-of-head `raw.cam` shots (`REAR_CAMERA_RAW`), NO frozen 'sank closer' sky worlds (`WORLD_MOTION_FROZEN`), NO tragic ending + Subscribe CTA (`DEAD_ENDING_CTA`), NO `prop-XX` IDs in hands (`PROP_ID_AS_ITEM`), and show literal flashback beats (`NARRATION_CRASH_MISSING` via `st.add_car(..., wrecked=True)` + crash FX, `NARRATION_YOUNGER_SELF_MISSING` via `baby: True`, `NARRATION_CRY_MISSING_EXPR` via `sad`/`happy_tears`).",
    ])
    return "\n".join(lines)


def check_reference_compliance(
    proj: Path,
    *,
    strict_flag: bool = False,
    fw_ver: int | None = None,
    cues: dict[str, str] | None = None,
    ak: dict | None = None,
    ref_dir: Path | None = None,
    require_real_shots: bool = False,
) -> tuple[list[str], list[str]]:
    """Validate reference study, honesty, anti-clone, pacing, framing, and raw physical integrity.

    Returns (fails, warns) with project-prefixed lines and actionable 1-line `FIX:` tips.
    """
    slug = proj.name
    fails: list[str] = []
    warns: list[str] = []
    rdir = ref_dir or REF_DIR
    corpus = _load_reference_corpus(rdir)
    real_refs = set(corpus.keys())

    if ak is None:
        ak = _read_json(proj / "anim" / "autokey.json")
    pj = _read_json(proj / "anim" / "project.json")
    if fw_ver is None:
        fw_ver = max(int(pj.get("frameworkVersion") or 1), int(ak.get("frameworkVersion") or 1))
    is_v4 = bool(fw_ver >= 4)

    def fail(msg: str) -> None:
        fails.append(f"[{slug}] FAIL: {msg}")

    def warn(msg: str) -> None:
        warns.append(f"[{slug}] WARN: {msg}")

    def hard_v4(msg: str) -> None:
        (fail if is_v4 else warn)(msg)

    def hard_v4_or_strict(msg: str) -> None:
        (fail if (is_v4 or strict_flag) else warn)(msg)

    shots = ak.get("shots") if isinstance(ak.get("shots"), dict) else {}
    cast = ak.get("cast") if isinstance(ak.get("cast"), dict) else {}
    cast_mobs = {str(v.get("mob") or "").lower() for v in cast.values() if isinstance(v, dict)}
    nar_path = proj / "narration.md"
    cue_items: list[tuple[str, str]] = (
        list(cues.items()) if cues is not None else _parse_narration_cues(nar_path)
    )
    cue_map = dict(cue_items)
    full_nar = " ".join(t for _, t in cue_items)

    def _shot_sort_key(sid: str) -> tuple[int, str]:
        m = re.fullmatch(r"(\d+)([A-Za-z_]*)", str(sid).strip())
        return (int(m.group(1)), m.group(2) or "") if m else (10**9, str(sid))

    ordered_shots = sorted(shots.items(), key=lambda kv: _shot_sort_key(kv[0]))

    # ------------------------------------------------------------------ 1. PLAN.md + Grounded Reference Study + Honesty
    plan_p = proj / "PLAN.md"
    plan_txt = plan_p.read_text(encoding="utf-8", errors="replace") if plan_p.is_file() else ""
    allow_single_zone = bool(
        re.search(r"single[_ -]zone[_ -]ok", plan_txt, re.I)
        or any("single_zone_ok" in ((sp.get("raw") or {}).get("tags") or []) for sp in shots.values() if isinstance(sp, dict))
    )

    used_sets: list[str] = []
    for _, sp in ordered_shots:
        if isinstance(sp, dict) and sp.get("set"):
            used_sets.append(str(sp["set"]))
    if not used_sets:
        sets_dir = proj / "sets"
        if sets_dir.is_dir():
            used_sets = [p.stem.replace(".voxel", "") for p in sorted(sets_dir.glob("*.voxel.json"))]
    unique_sets = sorted(set(used_sets))
    base_zones = sorted({base_zone_name(s) for s in unique_sets if base_zone_name(s)})

    if not plan_p.is_file():
        if is_v4:
            fail(
                "PLAN_MISSING: projects/" + slug + "/PLAN.md is required (frameworkVersion >= 4). "
                f"FIX: run `python3 scripts/reference_gate.py --digest`, copy templates/PLAN_TEMPLATE.md, and fill §§1-5 honestly."
            )
        elif fw_ver >= 3 and len(shots) >= 12:
            warn(
                "PLAN_MISSING: no projects/" + slug + "/PLAN.md found. "
                "FIX: copy templates/PLAN_TEMPLATE.md and cite >=2 folders from topics/in-this-town/reference/."
            )
    else:
        found_ph: list[str] = []
        for pat, section in _PLACEHOLDER_PATTERNS:
            if pat.search(plan_txt) and section not in found_ph:
                found_ph.append(section)
        if found_ph:
            hard_v4_or_strict(
                f"PLAN_UNFILLED_PLACEHOLDER: PLAN.md still contains unfilled template placeholder(s) in {found_ph}. "
                f"FIX: run `python3 scripts/reference_gate.py --digest` and replace every (...) placeholder with concrete details."
            )

        # 1b. Reference Study Ledger (real folders + grounded anchor verified on disk!)
        ref_sec = _extract_section(plan_txt, re.compile(r"^##\s+(?:\d+\.\s*)?reference\s+study\b", re.I))
        if not ref_sec:
            hard_v4(
                "REFERENCE_STUDY_MISSING: PLAN.md lacks a `## 2. Reference Study Ledger` section citing "
                "`topics/in-this-town/reference/`! "
                "FIX: run `python3 scripts/reference_gate.py --digest` and cite >=2 real folders + exact files/metrics borrowed."
            )
        else:
            cited_paths = re.findall(r"topics/in-this-town/reference/([a-z0-9][a-z0-9-]*)", ref_sec, re.I)
            ghost_refs = sorted({c for c in cited_paths if c.lower() not in {r.lower() for r in real_refs}})
            if ghost_refs:
                hard_v4_or_strict(
                    f"REFERENCE_FOLDER_INVALID: PLAN.md cites non-existent reference folder(s) {ghost_refs}! "
                    f"FIX: cite only real folders on disk: {sorted(real_refs)}."
                )

            matched_real: dict[str, str] = {}
            for ln in ref_sec.splitlines():
                if "<folder-" in ln.lower():
                    continue
                for rf in real_refs:
                    if re.search(rf"(?<![a-z0-9-]){re.escape(rf)}(?![a-z0-9-])", ln, re.I):
                        matched_real[rf] = ln
            if len(matched_real) < 2:
                hard_v4(
                    f"REFERENCE_STUDY_THIN: PLAN.md cites only {len(matched_real)} real reference folder(s) "
                    f"({sorted(matched_real)}) — need >= 2 from {sorted(real_refs)}! "
                    "FIX: run `python3 scripts/reference_gate.py --digest` and study at least 2 real folders."
                )
            else:
                thin = []
                unverified = []
                for rf, ln in sorted(matched_real.items()):
                    cleaned = re.sub(r"topics/in-this-town/reference/[^\s`:)]+", " ", ln, flags=re.I)
                    cleaned = cleaned.replace(rf, " ")
                    if len(_substantive_words(cleaned)) < 5:
                        thin.append(rf)
                    elif not _line_verifies_reference(ln, rf, corpus[rf]):
                        unverified.append(rf)
                if thin:
                    hard_v4(
                        f"REFERENCE_STUDY_THIN: ledger line(s) for {thin} lack concrete craft lessons (<5 substantive words). "
                        "FIX: cite a real file/metric inside that folder and explain how your short applies it."
                    )
                if unverified:
                    hard_v4(
                        f"REFERENCE_STUDY_UNVERIFIED: ledger line(s) for {unverified} look generic — no cited file, metric, or specific craft term matches the actual markdown inside those folders! "
                        "FIX: run `python3 scripts/reference_gate.py --digest` (or open those folders) and cite a real file/metric/rule from each."
                    )

        # 1c. 6-Point Baseline Scorecard (>= 5/6 for fw >= 4)
        score_sec = _extract_section(plan_txt, re.compile(r"^##\s+(?:\d+\.\s*)?6-?point\s+baseline\s+scorecard\b", re.I))
        if is_v4 and not score_sec:
            fail(
                "SCORECARD_MISSING: PLAN.md lacks `## 3. 6-Point Baseline Scorecard`. "
                "FIX: copy §3 from templates/PLAN_TEMPLATE.md and score each item 0 or 1 (>=5/6 required)."
            )
        elif score_sec and "(score 0/1)" not in score_sec.lower():
            ones = len(re.findall(r"(?::|\s)\s*(?:1\s*/\s*1|\b1\b)(?:\s|$|\))", score_sec))
            ratio_m = re.search(r"\b([0-6])\s*/\s*6\b", score_sec)
            if ratio_m and int(ratio_m.group(1)) < 5:
                hard_v4(
                    f"BASELINE_SCORECARD_LOW: PLAN.md scorecard is {ratio_m.group(1)}/6 (< 5/6 floor)! "
                    f"FIX: rewrite the premise/hook/ending yourself to hit >=5/6 per {CARD_REL}."
                )
            elif is_v4 and not ratio_m and ones < 5:
                fail(
                    f"BASELINE_SCORECARD_LOW: PLAN.md 6-point scorecard shows only {ones}/6 passing items (< 5/6 floor). "
                    "FIX: strengthen weak beats until >=5/6 score 1/1 (or write explicit `N/6` total)."
                )

        # 1d. 7-Step Key-Verb Action Plan (fw >= 4)
        if is_v4:
            verb_sec = _extract_section(plan_txt, re.compile(r"^##\s+(?:\d+\.\s*)?7-?step\b", re.I))
            if not verb_sec or len(_substantive_words(verb_sec)) < 10:
                fail(
                    "ACTION_PLAN_MISSING: PLAN.md lacks a filled `## 4. 7-Step Key-Verb Action Plan`! "
                    f"FIX: decompose key verbs (prev -> stimulus -> anticipation -> motion -> contact -> consequence -> persistent). See {HANDBOOK_REL} §4."
                )
            else:
                arrow_lines = [ln.strip() for ln in verb_sec.splitlines() if ln.count("->") >= 4]
                if not arrow_lines:
                    fail(
                        "ACTION_PLAN_THIN: PLAN.md §4 has zero verb lines with >= 4 `->` steps! "
                        "FIX: write `verb (NN): prev -> stimulus -> anticipation -> motion -> contact -> consequence -> persistent`."
                    )
                elif len(cue_items) >= 12:
                    full_lines = [ln for ln in arrow_lines if ln.count("->") >= 5 and re.search(r"\b\d{1,2}\b", ln)]
                    if len(full_lines) < 3:
                        fail(
                            f"ACTION_PLAN_THIN: {len(cue_items)}-cue film has only {len(full_lines)} shot-linked 6+-step verb row(s) in PLAN.md §4 (< 3 required)! "
                            "FIX: decompose >= 3 key verbs with shot numbers `(NN)` and 5+ `->` steps matching `build_autokey.py`."
                        )

        # 1e. PLAN.md Honesty Reconciliation (catch lied-about zone counts, handoffs, silence, bursts!)
        if base_zones:
            for zm in re.finditer(r"\b(\d+)\s+distinct\s+base\s+zones?\b", plan_txt, re.I):
                claimed = int(zm.group(1))
                if claimed > len(base_zones):
                    hard_v4(
                        f"PLAN_ZONE_COUNT_LIE: PLAN.md claims `{zm.group(0)}` but project actually has only {len(base_zones)} base zone(s) {base_zones} (sets={unique_sets})! "
                        "FIX: add the missing distinct zone OR correct PLAN.md to match reality (`-day/-night/-dawn` reskins = 1 zone)."
                    )
                    break

        if is_v4 and ordered_shots and re.search(r"\b5-?beat\s+(?:prop\s+)?handoff\b|\b5-?beat\s+repair\b", plan_txt, re.I):
            if not any(_shot_has_real_handoff(sp) for _, sp in ordered_shots if isinstance(sp, dict)):
                fail(
                    "PLAN_CLAIM_UNBACKED: PLAN.md claims a `5-beat handoff`, but NO shot in autokey.json performs a real transfer (`held` giver->receiver switch, `items.pickup`, or `palms`/`patChest`/`present`+`reach`+`lookHands`)! "
                    "FIX: actually stage the 5-beat handoff in `build_autokey.py` (or remove the false claim)."
                )

        if is_v4 and len(cue_items) >= 8 and re.search(r"\bearned\s+(?:sunrise\s+)?silence|\bsilent\s+beat\b", plan_txt, re.I):
            max_sil = _max_earned_silence(nar_path)
            if max_sil < 0.7:
                fail(
                    f"PLAN_CLAIM_UNBACKED: PLAN.md claims an earned silence / silent beat, but narration.md max non-opening `# clip ... wait` is {max_sil:.2f}s (< 0.70s)! "
                    "FIX: add `# clip XX-turn wait 1.2` (0.7–2.0s) right before the reveal/climax turn (not on clip 01!)."
                )

        # 1f. Burst allowlist reconciliation (every burst shot in autokey.json must be listed in PLAN.md §5)
        if is_v4:
            burst_sec = _extract_section(plan_txt, re.compile(r"^##\s+(?:\d+\.\s*)?burst\s+allowlist\b", re.I))
            burst_shots = [
                sid for sid, sp in ordered_shots
                if isinstance(sp, dict) and ((sp.get("raw") or {}).get("bursts") or [])
            ]
            if burst_shots:
                sec_low = burst_sec.lower()
                if not burst_sec or re.fullmatch(r"[\s*-]*none\b.*", sec_low):
                    fail(
                        f"BURST_ALLOWLIST_MISMATCH: autokey.json has raw.bursts on shot(s) {burst_shots}, but PLAN.md §5 Burst Allowlist is empty/`none`! "
                        "FIX: delete decorative bursts OR log each shot's visible cause in PLAN.md §5."
                    )
                else:
                    listed_ids = {
                        m.zfill(2)
                        for m in re.findall(
                            r"(?:\bshot\s+[`*_]*|^\s*[-*]\s+[`*_]*(?:shot\s+)?)[`*_]*(\d{1,3})\b",
                            burst_sec,
                            re.I | re.M,
                        )
                    }
                    unlisted = [sid for sid in burst_shots if sid.zfill(2) not in listed_ids and sid not in listed_ids]
                    if unlisted:
                        fail(
                            f"BURST_ALLOWLIST_MISMATCH: shot(s) {unlisted} emit `raw.bursts` without being listed in PLAN.md §5 Burst Allowlist! "
                            "FIX: remove random bursts or document each shot + visible cause in PLAN.md §5."
                        )

    # ------------------------------------------------------------------ 2. Anti-Clone Check (against ALL 6 references)
    if is_v4 and cue_items:
        title = _parse_title(nar_path, plan_txt, slug)
        for msg in _check_reference_clone(title, cue_items, corpus, proj_path=proj):
            fail(msg)

    # ------------------------------------------------------------------ 3. Narration Craft, Hook, Silence & Ending
    topic = str(pj.get("topic") or "").strip().lower()
    if is_v4 and len(cue_items) >= 8:
        max_sil = _max_earned_silence(nar_path)
        if len(cue_items) >= 12 and max_sil < 0.7:
            fail(
                f"NO_EARNED_SILENCE: narration.md has {len(cue_items)} lines but NO non-opening earned silence beat (max non-opening `# clip ... wait` = {max_sil:.2f}s; need 0.7–2.0s)! "
                f"FIX: add `# clip XX-turn wait 1.2` right before the big reveal/reaction. Ref: {CARD_REL} §2 #7."
            )

        # Hook flat-summary check (real 12+ cue Shorts)
        hook_txt = cue_items[0][1]
        if len(cue_items) >= 12 and not _HOOK_CONTRAST_RE.search(hook_txt) and not (len(cue_items) >= 2 and "?" in cue_items[1][1]):
            fail(
                f"HOOK_WEAK_SUMMARY [01]: '{hook_txt}' reads like a flat statement with no question, twist, or paradox! "
                "FIX: rewrite line [01] around an unexpected contrast, burning question, or impossible vanilla rule."
            )

        # CTA killing an emotional/tender payoff (server-lore allows a story-locked CTA unless the ending itself is tender/grief)
        tail_txt = " ".join(t for _, t in cue_items[-2:]).lower()
        if re.search(r"\bsubscribe\b", tail_txt):
            tail_3 = " ".join(t for _, t in cue_items[-3:]).lower()
            kills_payoff = (
                bool(_TENDER_CTA_RE.search(tail_3))
                if topic == "server-lore"
                else bool(_EMOTIONAL_END_RE.search(full_nar))
            )
            if kills_payoff:
                fail(
                    f"CTA_KILLS_PAYOFF [{cue_items[-1][0]}]: 'Subscribe' CTA is slapped over a tender/emotional ending ('{cue_items[-1][1]}')! "
                    "FIX: let the emotional payoff breathe 1.5–2.5s and fade gently — delete the Subscribe CTA (Ref: HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md §1 #7)."
                )

        # Robotic synopsis check (0 questions, 0 spoken quotes, low contractions across 12+ lines)
        if len(cue_items) >= 12:
            n_q = sum(1 for _, t in cue_items if "?" in t)
            n_quote = sum(1 for _, t in cue_items if '"' in t or "\u201c" in t)
            n_contr = sum(len(_CONTRACTION_RE.findall(t)) for _, t in cue_items)
            min_contr = max(3, len(cue_items) // 8)
            if n_q == 0 and n_quote == 0 and n_contr < min_contr:
                fail(
                    f"FLAT_SYNOPSIS_NARRATION: {len(cue_items)} lines have 0 questions, 0 quoted lines, and only {n_contr} contraction(s) (< {min_contr}) — reads like a robotic TTS plot summary! "
                    "FIX: add natural human voice, contractions, direct spoken dialogue (`\"...\"`), and at least one curiosity question (`?`)."
                )

        # Reference scope floor for full episodes (14+ shots): Film #4 = 29 cues / 260 words; viral InThisTown = 36-74 cues / 402-713 words.
        total_words = sum(len(t.split()) for _, t in cue_items)
        substantive_cues = sum(1 for _, t in cue_items if len(t.split()) >= 4)
        if len(ordered_shots) >= 14 and (len(cue_items) < 26 or total_words < 240 or substantive_cues < 22):
            fail(
                f"NARRATION_TOO_THIN: {len(ordered_shots)}-shot episode has only {len(cue_items)} cues / {total_words} words ({substantive_cues} >=4-word lines) "
                "(reference floor: >= 26 cues, >= 240 words, >= 22 substantive lines; shortest ref Film #4 = 29 cues / 260 words, creeper-parents = 50 / 402). "
                "FIX: expand real escalating tries, obstacle turns, setup->payoff plants, and earned reaction beats — never submit a thin fetch-quest summary or padded 1-word lines!"
            )

    # Placeholder uniform shots.json check (or missing shots.json when require_real_shots=True)
    shots_p = proj / "anim" / "shots.json"
    if is_v4 and require_real_shots and not shots_p.is_file() and len(ordered_shots) >= 10:
        fail(
            "PLACEHOLDER_SHOTS_JSON: anim/shots.json is missing for a ship/CI check! "
            "FIX: generate real TTS-aligned timings via CI / narration.py before shipping."
        )
    elif shots_p.is_file() and is_v4:
        has_timing = (proj / "audio" / "timing.json").is_file() or (proj / "audio" / "words.json").is_file()
        is_ph, ph_desc = _shot_is_uniform_placeholder(
            _read_json(shots_p), min_shots=(10 if (require_real_shots or has_timing) else 12)
        )
        if is_ph:
            msg = (
                f"PLACEHOLDER_SHOTS_JSON: anim/shots.json is un-timed stub placeholders ({ph_desc})! "
                "FIX: generate real TTS-aligned timings via CI / narration.py (or vary shot lengths 1.5–3.5s and real camera tags — never ship uniform 90f 'wide' stubs)."
            )
            (fail if (require_real_shots or has_timing or strict_flag) else warn)(msg)

    # ------------------------------------------------------------------ 4. Base Zones, Streaks & Visual Variety
    if len(shots) >= 12 and len(base_zones) < 2 and not allow_single_zone:
        hard_v4_or_strict(
            f"SINGLE_BASE_ZONE: {len(shots)} shots camp in only 1 base zone {base_zones} "
            f"(sets={unique_sets}; `-day/-night/-dawn` reskins do NOT count as new locations!). "
            f"FIX: add a distinct 2nd zone (interior, cave, alley, well, tower, forest, market) and switch locations ~every 8s. Ref: {CARD_REL} §2 #4."
        )

    if is_v4 and len(ordered_shots) >= 12 and not allow_single_zone:
        run_set = None
        pocket_start: tuple[float, float] | None = None
        last_anchor: tuple[float, float] | None = None
        run_pockets: list[tuple[tuple[float, float], int]] = []
        run_len = 0
        max_run = ("", 0, "")
        for sid, sp in ordered_shots:
            sn = str((sp or {}).get("set") or "")
            anchor = _shot_pocket_anchor(sp, last_anchor if sn == run_set else None) if isinstance(sp, dict) else None
            if sn and sn == run_set:
                moved_pocket = (
                    pocket_start is not None
                    and anchor is not None
                    and math.hypot(anchor[0] - pocket_start[0], anchor[1] - pocket_start[1]) >= 10.0
                )
                if moved_pocket:
                    pocket_start = anchor
                    run_len = 1
                else:
                    run_len += 1
                eff_len = run_len
                if anchor is not None:
                    best_i = None
                    best_d = 10.0
                    for idx_p, (pa, _) in enumerate(run_pockets):
                        d = math.hypot(anchor[0] - pa[0], anchor[1] - pa[1])
                        if d < best_d:
                            best_d = d
                            best_i = idx_p
                    if best_i is not None:
                        pa, cnt = run_pockets[best_i]
                        run_pockets[best_i] = (pa, cnt + 1)
                        eff_len = max(eff_len, cnt + 1)
                    else:
                        run_pockets.append((anchor, 1))
                elif not run_pockets:
                    pass
            else:
                run_set = sn
                pocket_start = anchor
                run_pockets = [(anchor, 1)] if anchor is not None else []
                run_len = 1
                eff_len = 1
            last_anchor = anchor
            if eff_len > max_run[1]:
                max_run = (run_set, eff_len, sid)
        if max_run[1] > 6:
            fail(
                f"ZONE_CAMP_STREAK: {max_run[1]} consecutive shots stay in set '{max_run[0]}' (ending at shot {max_run[2]}; max 6 without zone shift)! "
                "FIX: break up long single-location stretches with a cutaway, B-location, or distinct visual pocket every ~8–15s."
            )

    if is_v4 and len(ordered_shots) >= 2:
        last_sid = ordered_shots[-1][0]
        prev_info: tuple[str, str, str, str, list[str], dict] | None = None
        for sid, sp in ordered_shots:
            if not isinstance(sp, dict):
                continue
            cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
            c_shot = str(cam.get("shot") or "").lower()
            c_subj = json.dumps(cam.get("subject"), sort_keys=True) if isinstance(cam.get("subject"), (dict, list)) else str(cam.get("subject") or "")
            c_set = str(sp.get("set") or "")
            tags = [str(t) for t in ((sp.get("raw") or {}).get("tags") or [])]
            if prev_info and c_shot and "held_beat" not in tags and "montage" not in tags:
                psid, pset, pshot, psubj, _, pcam = prev_info
                if c_shot in _WIDE_PRESETS and pshot in _WIDE_PRESETS:
                    is_payoff_wide_switch = (sid == last_sid and c_subj != psubj)
                    if not is_payoff_wide_switch:
                        fail(
                            f"FLAT_WIDE_REPEAT: shots {psid} -> {sid} cut back-to-back wide shots ('{pshot}' -> '{c_shot}')! "
                            f"FIX: change angle/distance (e.g. cut to three_quarter, low_angle, two_shot, or face_closeup). Ref: {CARD_REL} §2 #7."
                        )
                elif c_shot in _CLOSEUP_PRESETS and pshot in _CLOSEUP_PRESETS and c_subj and c_subj == psubj:
                    fail(
                        f"DUPLICATE_CLOSEUP: shots {psid} -> {sid} repeat closeup on identical subject ({c_subj})! "
                        "FIX: switch side/height/subject or cut to a two_shot/over_shoulder between closeups."
                    )
                elif c_set == pset and c_shot == pshot and c_subj == psubj:
                    if not _is_continuous_camera_move(pcam, cam):
                        fail(
                            f"SAME_FRAMING_REPEAT: shots {psid} -> {sid} repeat identical (set='{c_set}', cam='{c_shot}', subject='{c_subj}')! "
                            "FIX: change shot preset, subject, or set on every cut."
                        )
            prev_info = (sid, c_set, c_shot, c_subj, tags, cam)

        # 4b. Film-wide shot-variety & anti-wide-shot-spam director rules (>= 12 shots)
        # Prevents flat wide-shot spam, copy-pasted `"cam": "wide"` in shots.json,
        # back-to-back repeated shot presets, and fake "closeup" labels with FOV>=58 parked >=8m back.
        if len(ordered_shots) >= 12:
            from collections import Counter as _ShotCounter
            _decl_shots: list[tuple[str, str, list[str]]] = []
            _eff_wide_sids: list[str] = []
            for _sid_v, _sp_v in ordered_shots:
                if not isinstance(_sp_v, dict):
                    continue
                _cam_v = _sp_v.get("cam") if isinstance(_sp_v.get("cam"), dict) else {}
                _cs_v = str(_cam_v.get("shot") or "").lower().strip()
                _tags_v = [str(t) for t in ((_sp_v.get("raw") or {}).get("tags") or [])]
                _decl_shots.append((_sid_v, _cs_v, _tags_v))
                _rcam_v = (_sp_v.get("raw") or {}).get("cam")
                if isinstance(_rcam_v, list) and _rcam_v and isinstance(_rcam_v[0], dict):
                    _p0v = _rcam_v[0].get("pos")
                    _l0v = _rcam_v[0].get("look")
                    _f0v = _rcam_v[0].get("fov")
                    if (
                        isinstance(_p0v, list) and len(_p0v) == 3
                        and isinstance(_l0v, list) and len(_l0v) == 3
                        and isinstance(_f0v, (int, float)) and not isinstance(_f0v, bool)
                    ):
                        _dist_v = math.dist(
                            (float(_p0v[0]), float(_p0v[1]), float(_p0v[2])),
                            (float(_l0v[0]), float(_l0v[1]), float(_l0v[2])),
                        )
                        if float(_f0v) >= 58.0 and _dist_v >= 8.0 and "space" not in str(_sp_v.get("set") or "").lower():
                            _eff_wide_sids.append(_sid_v)

            _n_tot = len(_decl_shots)
            _named_shots = [cs for _, cs, _ in _decl_shots if cs]
            if _named_shots:
                _wide_n = sum(1 for cs in _named_shots if cs in _WIDE_PRESETS)
                if _wide_n / max(1, _n_tot) > 0.22:
                    fail(
                        f"WIDE_SHOT_SPAM: {_wide_n}/{_n_tot} ({int(round(100 * _wide_n / _n_tot))}%) shots are declared wide/establishing (max 22%)! "
                        "FIX: earn wide shots for scale/reveals only; cut to `face_closeup`, `ecu_eye`, `over_shoulder`, `medium`, `two_shot`, `three_quarter`, `low_angle`, and `high_angle`."
                    )
                _sc_v = _ShotCounter(_named_shots)
                _top_cs, _top_cn = _sc_v.most_common(1)[0]
                if len(_sc_v) < 5 or _top_cn / max(1, len(_named_shots)) > 0.32:
                    fail(
                        f"MONOTONE_SHOT_GRAMMAR: only {len(_sc_v)} distinct shot preset(s), top='{_top_cs}' used {_top_cn}/{len(_named_shots)} ({int(round(100 * _top_cn / len(_named_shots)))}%)! "
                        "FIX: use >=5 distinct shot presets (closeup/ots/medium/two_shot/low_angle/high_angle/wide) and keep every preset <=32%."
                    )
                _rep_runs: list[str] = []
                for _i_r in range(len(_decl_shots)):
                    _si_r, _cs_r, _tg_r = _decl_shots[_i_r]
                    if not _cs_r or "montage" in _tg_r:
                        continue
                    if _i_r + 1 < len(_decl_shots):
                        _si_n, _cs_n, _tg_n = _decl_shots[_i_r + 1]
                        if _cs_n == _cs_r and "montage" not in _tg_n and "held_beat" not in _tg_n:
                            _rep_runs.append(f"{_si_r}->{_si_n}({_cs_r})")
                    if _i_r + 5 <= len(_decl_shots):
                        _win = [x[1] for x in _decl_shots[_i_r:_i_r + 5] if x[1]]
                        if _win.count(_cs_r) >= 4:
                            _rep_runs.append(f"{_si_r}..{_decl_shots[_i_r + 4][0]}(4/5={_cs_r})")
                if len(_rep_runs) >= 2:
                    fail(
                        f"SHOT_TYPE_REPEAT_STREAK: repetitive shot presets in {_rep_runs[:6]}! "
                        "FIX: never spam the same shot type back-to-back or >=4x inside 5 shots — alternate closeups, OTS, mediums, angles, and rare wides."
                    )
            if _n_tot >= 12 and len(_eff_wide_sids) / _n_tot > 0.30:
                fail(
                    f"EFFECTIVE_WIDE_LENS_SPAM: {len(_eff_wide_sids)}/{_n_tot} ({int(round(100 * len(_eff_wide_sids) / _n_tot))}%) shots use wide lens (fov>=58 & dist>=8m) {_eff_wide_sids[:8]}! "
                    "FIX: move cameras closer with tighter lenses (fov 36-50, dist 2.2-6.5m) for emotional beats, mediums, closeups, and OTS shots."
                )
            _sj_path = proj / "anim" / "shots.json"
            if _sj_path.is_file():
                _sj_rows = (_read_json(_sj_path) or {}).get("shots") or []
                if isinstance(_sj_rows, list) and len(_sj_rows) >= 12:
                    _sj_wide = sum(1 for r in _sj_rows if isinstance(r, dict) and str(r.get("cam") or "").lower() in _WIDE_PRESETS)
                    if _sj_wide / len(_sj_rows) >= 0.70:
                        fail(
                            f"SHOTS_JSON_WIDE_SPAM: anim/shots.json labels {_sj_wide}/{len(_sj_rows)} shots as 'wide'! "
                            "FIX: sync each shots.json row's `cam` field to its real autokey shot preset (closeup/medium/ots/two_shot/low_angle/high_angle/wide)."
                        )

    # ------------------------------------------------------------------ 5. Fake Box-Prop Mobs & Missing Rigs
    if re.search(r"\bstaged\s+box[- ]?prop\b|\bno\s+[a-z][a-z -]{1,24}\s+actor\b", plan_txt, re.I):
        hard_v4_or_strict(
            "BOX_PROP_FAKE_MOB: PLAN.md admits faking a character as a raw `blockProps` box instead of a real rigged mob! "
            f"FIX: pick a real engine mob ({BUILT_MOBS_HINT}) or implement a real model in src/minecraft/mobs/models.ts. Ref: {CARD_REL} §2 #2."
        )
    nar_low = full_nar.lower()
    nar_scrub = re.sub(r"\bsniffer\s+eggs?\b|\bshulker\s+box(?:es)?\b|\bhappy\s+ghasts?\b", " ", nar_low)
    for phrase, mob_id in _UNBUILT_MOBS.items():
        if re.search(rf"\b{re.escape(phrase)}s?\b", nar_scrub) and mob_id not in cast_mobs:
            cnt = len(re.findall(rf"\b{re.escape(phrase)}s?\b", nar_scrub))
            if cnt >= 1:
                hard_v4_or_strict(
                    f"UNBUILT_HERO_MOB: narration names '{phrase}' (x{cnt}), which has NO mob rig in src/minecraft/mobs/models.ts! "
                    f"FIX: cast a real rigged mob ({BUILT_MOBS_HINT}) instead of faking '{phrase}' with box props. Ref: {CARD_REL} §2 #2."
                )

    # ------------------------------------------------------------------ 6. Unstageable Props, Prose & Anatomy
    for cid, ctxt in cue_items:
        m_prop = _UNSTAGEABLE_PROP_RE.search(ctxt)
        if m_prop:
            hard_v4_or_strict(
                f"UNSTAGEABLE_PROP [{cid}]: '{m_prop.group(0)}' has no wearable/prop model in the engine — pixels will mismatch narration! "
                f"FIX: rewrite around stageable vanilla props/blocks (wool block, armor, flower, apple, potion, bow, bone, lantern, chest). Ref: {HANDBOOK_REL} §5–6."
            )
        m_l0 = _LEVEL_ZERO_PROSE_RE.search(ctxt)
        if m_l0:
            hard_v4_or_strict(
                f"LEVEL_ZERO_PROSE [{cid}]: '{m_l0.group(0)}' cannot be acted faithfully on screen (Level-0 mismatch!). "
                f"FIX: replace surreal/unstageable prose with a concrete physical action a 9-year-old can draw muted. Ref: {HANDBOOK_REL} §3–4."
            )
        m_tell = _TELL_DONT_SHOW_RE.search(ctxt)
        if m_tell:
            warn(
                f"TELL_DONT_SHOW [{cid}]: '{m_tell.group(0)}' asserts emotion/approval instead of showing it! "
                f"FIX: show the concrete physical behavior (turns away, lowers shoulders, hands bread, walks closer). Ref: {HANDBOOK_REL} §2.3."
            )

    if "creeper" in cast_mobs:
        prev_was_creeper = False
        for cid, ctxt in cue_items:
            low = ctxt.lower()
            mentions_creeper = bool(re.search(r"\bcreepers?\b", low))
            if (mentions_creeper or prev_was_creeper) and re.search(
                r"\barms\s+out\s+to\b|\blong\s+arms\b|\bwrapped\s+his\s+arms\b|\bhugged\b.*\barms\b|\bhis\s+arms\b",
                low,
            ):
                hard_v4_or_strict(
                    f"ANATOMY_HALLUCINATION [{cid}]: creepers have NO arms in vanilla Minecraft ('{ctxt[:70]}')! "
                    "FIX: use vanilla creeper body language (walks closer, leans chest, hisses, flashes white, hops). Ref: topics/in-this-town/reference/creeper-parents/."
                )
            prev_was_creeper = mentions_creeper

    # ------------------------------------------------------------------ 7. Raw Physical Continuity & Verb-to-Pixel Checks (fw >= 4!)
    if is_v4 and ordered_shots:
        voxel_cache: dict[str, tuple[dict[tuple[int, int, int], str], set[tuple[int, int, int]], set[tuple[int, int, int]]]] = {}

        def _get_voxel_full(set_name: str) -> tuple[dict[tuple[int, int, int], str], set[tuple[int, int, int]], set[tuple[int, int, int]]]:
            if set_name not in voxel_cache:
                vp = proj / "sets" / f"{set_name}.voxel.json"
                voxel_cache[set_name] = _voxel_grid_and_solids(vp) if vp.is_file() else ({}, set(), set())
            return voxel_cache[set_name]

        def _get_voxel(set_name: str) -> tuple[set[tuple[int, int, int]], set[tuple[int, int, int]]]:
            _, s_set_sol, f_set = _get_voxel_full(set_name)
            return s_set_sol, f_set

        # 7.0 Set-level physical sanity (floating lanterns, tiny 1-block "well" puddles, unused dead template sets)
        used_set_names = sorted({str(sp.get("set") or "") for _, sp in ordered_shots if isinstance(sp, dict) and sp.get("set")})
        sets_dir = proj / "sets"
        if sets_dir.is_dir() and len(ordered_shots) >= 16:
            all_set_files = sorted(p.name.removesuffix(".voxel.json") for p in sets_dir.glob("*.voxel.json"))
            unused_sets = [sn for sn in all_set_files if sn not in used_set_names]
            if unused_sets:
                warn(
                    f"UNUSED_SET_FILE: unused set file(s) {unused_sets} left in sets/! "
                    "FIX: delete stale template sets (e.g. spawn/spawn-night) so sets/ reflects only real episode zones."
                )

        title_full = _parse_title(nar_path, plan_txt, slug)
        well_premise = bool(_WELL_PREMISE_RE.search(title_full) or _WELL_PREMISE_RE.search(full_nar))
        well_water_by_set: dict[str, list[tuple[int, int, int]]] = {}
        well_close_hit = False

        sky_preset_cache: dict[str, str] = {}

        def _get_sky_preset(set_name: str) -> str:
            if set_name not in sky_preset_cache:
                vp = proj / "sets" / f"{set_name}.voxel.json"
                sky_preset_cache[set_name] = str(((_read_json(vp) if vp.is_file() else {}).get("sky") or {}).get("preset") or "day").lower()
            return sky_preset_cache[set_name]

        for sn in used_set_names:
            grid, _, _ = _get_voxel_full(sn)
            if not grid:
                continue
            floating = [
                pt for pt, blk in grid.items()
                if blk in ("lantern", "soul_lantern")
                and (pt[0], pt[1] + 1, pt[2]) not in grid
                and (pt[0], pt[1] - 1, pt[2]) not in grid
                and not any((pt[0] + dx, pt[1], pt[2] + dz) in grid for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            ]
            wall_only = [
                pt for pt, blk in grid.items()
                if blk in ("lantern", "soul_lantern")
                and (pt[0], pt[1] + 1, pt[2]) not in grid
                and (pt[0], pt[1] - 1, pt[2]) not in grid
                and any((pt[0] + dx, pt[1], pt[2] + dz) in grid for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            ]
            if floating:
                fail(
                    f"FLOATING_LANTERN [{sn}]: {len(floating)} lantern(s) float in mid-air with zero support block around them (e.g. {sorted(floating)[:4]})! "
                    "FIX: hang lanterns under a ceiling/beam/chain block or place them on top of a solid post/counter/floor."
                )
            if wall_only:
                warn(
                    f"WALL_SIDE_LANTERN [{sn}]: {len(wall_only)} lantern(s) sit beside a wall with nothing directly above or below (e.g. {sorted(wall_only)[:4]}) — vanilla lanterns only mount top/bottom! "
                    "FIX: add a fence/chain/bracket above or log/post underneath so they look grounded."
                )
            waters = [pt for pt, blk in grid.items() if blk == "water"]
            if _WELL_SET_TOKEN_RE.search(sn):
                well_water_by_set[sn] = waters
                has_rim = False
                has_shaft = False
                if waters:
                    for wx, wy, wz in waters:
                        rim_sides = sum(
                            1 for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))
                            if grid.get((wx + dx, wy + 1, wz + dz)) not in (None, "water", "air")
                        )
                        if rim_sides >= 3:
                            has_rim = True
                            break
                        if wy < 0 and sum(
                            1 for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))
                            if grid.get((wx + dx, wy, wz + dz)) not in (None, "water", "air")
                        ) >= 3:
                            has_shaft = True
                if not has_rim and not (has_shaft and len(waters) >= 2):
                    fail(
                        f"TINY_WELL_PUDDLE [{sn}]: set '{sn}' has {len(waters)} water block(s) with no raised well rim (y+1 solid on >=3 sides) and no recessed shaft! "
                        "FIX: build a real multi-block well shaft (deep water column + raised cobblestone wall rim around it), not a flat puddle."
                    )

        prev_crack_by_mob: dict[str, tuple[str, str, int, str]] = {}  # mob -> (prev_sid, prev_aid, lvl, prev_set)
        prev_texts_by_set: dict[str, list[dict]] = {}  # set_name -> previous shot's raw.texts
        prev_held_end: dict[str, tuple[str, str]] = {}  # actor -> (prev_sid, last_item)
        prev_threats: list[tuple[str, str, str, list[str]]] = []  # (prev_sid, zone, aid, acts_kinds)
        prev_shaded_state: dict[str, tuple[str, str, bool]] = {}  # actor -> (prev_sid, set, had_cover)
        has_process_between: bool = False  # reset on craft/smelt/furnace/smith shots

        for s_idx, (sid, sp) in enumerate(ordered_shots):
            if not isinstance(sp, dict):
                continue
            figs = sp.get("figs") if isinstance(sp.get("figs"), dict) else {}
            acts = sp.get("acts") if isinstance(sp.get("acts"), dict) else {}
            raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
            cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
            c_shot = str(cam.get("shot") or "").lower()
            s_set = str(sp.get("set") or "")
            s_zone = base_zone_name(s_set)
            cue = cue_map.get(sid, "")
            cue_l = cue.lower()
            held = raw.get("held") if isinstance(raw.get("held"), dict) else {}
            items = raw.get("items") if isinstance(raw.get("items"), list) else []
            texts = raw.get("texts") if isinstance(raw.get("texts"), list) else []
            bursts = raw.get("bursts") if isinstance(raw.get("bursts"), list) else []
            s_grid, s_solids, s_furnaces = _get_voxel_full(s_set) if s_set else ({}, set(), set())

            # Track well-premise proximity across shots
            if well_premise and s_set in well_water_by_set and well_water_by_set[s_set]:
                wpts = well_water_by_set[s_set]
                for aid, fv in figs.items():
                    if aid == "hero":
                        continue
                    for p in _actor_path_pts(fv):
                        if any(math.hypot(p[0] - (wx + 0.5), p[2] - (wz + 0.5)) <= 1.65 for wx, _, wz in wpts):
                            well_close_hit = True
                            break

            # 7.0b Dead raw.sunDisc without raw.cycle (TapperFx.tsx:392 renders NOTHING when days===undefined!)
            sun_disc = raw.get("sunDisc")
            if isinstance(sun_disc, dict):
                if not _has_cycle(raw.get("cycle")):
                    fail(
                        f"DEAD_SUNDISC_NO_CYCLE [{sid}]: raw.sunDisc is set without raw.cycle — TapperFx.tsx renders NOTHING when `cycle` is absent! "
                        "FIX: remove fake raw.sunDisc OR add `cycle` keyframes AND sky-unit `size` (~12–20)."
                    )
                else:
                    sz = sun_disc.get("size")
                    if isinstance(sz, (int, float)) and sz < 6:
                        warn(
                            f"TINY_SUNDISC [{sid}]: raw.sunDisc.size={sz} is tiny in sky units (default is 16!). "
                            "FIX: set size=12..20 so the square sun reads clearly."
                        )

            # 7.0c raw.fires placed on empty air or non-solid blocks float flames (Fire.tsx draws floor fire at y+1!)
            for f_idx, fi in enumerate(raw.get("fires") or []):
                if not isinstance(fi, dict) or not s_grid:
                    continue
                for cell in (fi.get("cells") or []):
                    if _is_v3(cell):
                        ci = (int(cell[0]), int(cell[1]), int(cell[2]))
                        blk = s_grid.get(ci)
                        if _is_non_solid_fire_base(blk):
                            desc = f"non-solid '{blk}'" if blk else "empty air"
                            fail(
                                f"FIRE_IN_AIR [{sid}]: raw.fires[{f_idx}] references {desc} cell {list(ci)} in '{s_set}'! "
                                "FIX: target an actual solid block cell (e.g. ground y=-1 or prop block), not air/water/flowers/lanterns."
                            )
                            break

            # 7.0d Track whether this shot shows a real crafting/smelting beat (furnace or crafting_table near actor, not just a handoff)
            is_process_shot = False
            shot_transfers = _held_transfers(sp)
            if _PROCESS_VERB_RE.search(cue_l):
                is_process_shot = True
            elif s_grid and not shot_transfers:
                craft_blocks = [pt for pt, b in s_grid.items() if b in ("furnace", "blast_furnace", "smoker", "crafting_table", "anvil")]
                if any(
                    _min_dist_to_path(_actor_path_pts(fv), [cx + 0.5, cy + 0.5, cz + 0.5]) <= 2.4
                    for fv in figs.values()
                    for (cx, cy, cz) in craft_blocks
                ) and any(
                    isinstance(a, dict) and a.get("kind") in ("reach", "place", "tap", "mine", "careTap", "press")
                    for alist in acts.values() if isinstance(alist, list) for a in alist
                ):
                    is_process_shot = True
            if is_process_shot:
                has_process_between = True

            # 7.0e Cross-shot held-item jump/morph (e.g. gold_ingot -> golden_helmet with zero smelt/craft/handoff!)
            # Tracks across empty-handed gaps AND catches non-f=0 swaps (e.g. [{"f": 0}, {"f": 1, "item": "golden_helmet"}]).
            for aid, seq in held.items():
                if not isinstance(seq, list) or not seq:
                    continue
                first_item_e = next((e for e in seq if isinstance(e, dict) and str(e.get("item") or "").strip()), None)
                last_e = seq[-1] if isinstance(seq[-1], dict) else {}
                it_first = str(first_item_e.get("item") or "").strip().lower() if first_item_e else None
                it_last = str(last_e.get("item") or "").strip().lower() or None
                if aid in prev_held_end and it_first:
                    psid, prev_it = prev_held_end[aid]
                    if prev_it and it_first != prev_it:
                        is_upgrade = bool(
                            _CRAFT_OR_SMELT_ITEM_UPGRADE_RE.search(prev_it)
                            and _FINISHED_GEAR_RE.search(it_first)
                            and _same_craft_material(prev_it, it_first)
                        )
                        if is_upgrade and not has_process_between:
                            fail(
                                f"HELD_ITEM_CROSS_SHOT_MORPH [{psid}->{sid}]: '{aid}' jumps from holding '{prev_it}' to finished '{it_first}' with ZERO smelting/crafting/smith beat in between! "
                                "FIX: show the furnace/crafting/anvil step (or handoff) before switching to the finished item."
                            )
                if it_last is not None:
                    prev_held_end[aid] = (sid, it_last)
                    if _CRAFT_OR_SMELT_ITEM_UPGRADE_RE.search(it_last) and not is_process_shot:
                        has_process_between = False

            # 7.0f Blocked / teleport handoff check across real voxel geometry
            for ga, ra, gi, hf in shot_transfers:
                if ga not in figs or ra not in figs:
                    continue
                gp = _actor_pos_at_frame(figs[ga], hf)
                rp = _actor_pos_at_frame(figs[ra], hf)
                if gp is None or rp is None:
                    continue
                hd = math.hypot(gp[0] - rp[0], gp[2] - rp[2])
                if s_solids:
                    wall = _segment_hits_solid(gp, rp, s_solids, (math.floor(gp[1]) + 1,))
                    if wall is not None:
                        fail(
                            f"HANDOFF_BLOCKED_WALL [{sid}]: '{ga}' hands '{gi}' to '{ra}' at f={hf} straight through solid wall block {list(wall)} in '{s_set}'! "
                            "FIX: move actors to a clear doorway/open side of the counter before handing props over."
                        )
                gi_l = gi.lower()
                has_item_arc = any(
                    isinstance(it, dict)
                    and (
                        (it_n := str(it.get("item") or "").strip().lower())
                        and (it_n == gi_l or gi_l in it_n or it_n in gi_l)
                    )
                    and (it.get("pickup") or it.get("toss") or (it.get("from") and it.get("land") and it.get("dur")))
                    for it in items
                )
                if hd > 1.85 and not has_item_arc:
                    counter_blk = _segment_hits_solid(gp, rp, s_solids, (math.floor(gp[1]),)) if s_solids else None
                    extra = f" across solid block {list(counter_blk)}" if counter_blk is not None else ""
                    fail(
                        f"HANDOFF_TELEPORT_GAP [{sid}]: '{ga}' transfers '{gi}' to '{ra}' across {hd:.2f}m{extra} at f={hf} with NO matching `raw.items` arc/pickup! "
                        "FIX: move giver & receiver within <=1.8m (no solid counter/wall blocking hands) OR animate the item arcing via `raw.items`."
                    )

            # 7.0g Threat actor vanished in same base zone without defeat/exit/poof (only allow 1-shot closeup cutaway if threat returns next shot in same zone)
            if prev_threats:
                nxt_sp = ordered_shots[s_idx + 1][1] if s_idx + 1 < len(ordered_shots) else None
                nxt_figs = nxt_sp.get("figs") if isinstance(nxt_sp, dict) and isinstance(nxt_sp.get("figs"), dict) else {}
                nxt_zone = base_zone_name(str((nxt_sp or {}).get("set") or "")) if isinstance(nxt_sp, dict) else ""
                for psid, pzone, paid, _ in prev_threats:
                    if pzone == s_zone and paid not in figs:
                        is_cutaway = nxt_zone == s_zone and paid in nxt_figs
                        if not is_cutaway:
                            fail(
                                f"THREAT_ACTOR_VANISHED [{psid}->{sid}]: hostile threat '{paid}' was actively attacking/aiming in zone '{s_zone}' and vanished completely in shot {sid}! "
                                "FIX: resolve the threat on screen (arrow hit/poof, flee walk, knockback, or defeat) instead of deleting the actor."
                            )
            cur_threats: list[tuple[str, str, str, list[str]]] = []
            for aid, fv in figs.items():
                mob_n = str((cast.get(aid) or {}).get("mob") or "").lower()
                if mob_n not in _HOSTILE_MOBS:
                    continue
                akinds = [str(a.get("kind") or "") for a in (acts.get(aid) or []) if isinstance(a, dict)]
                resolved = any(k in ("poof", "hurt", "fallBack", "trip", "tumble") for k in akinds) or bool(fv.get("hidden"))
                if any(k in _THREAT_ACTS for k in akinds) and not resolved:
                    cur_threats.append((sid, s_zone, aid, akinds))
            prev_threats = cur_threats

            # 7.0h Shade / tree-shadow claim & "stepped into sun" physical truth
            if s_grid and _get_sky_preset(s_set) in ("day", "sunset", "sunrise"):
                for aid, fv in figs.items():
                    pts_a = _actor_path_pts(fv)
                    if not pts_a:
                        continue
                    p0_cov = _has_overhead_cover(pts_a[0], s_grid)
                    if aid != "hero" and _SHADE_CUE_RE.search(cue_l):
                        mob_n = str((cast.get(aid) or {}).get("mob") or "").lower()
                        if mob_n in ("skeleton", "zombie", "zombie_villager"):
                            if not any(_has_overhead_cover(p, s_grid) for p in pts_a):
                                fail(
                                    f"SHADE_CLAIM_NO_COVER [{sid}]: '{aid}' is described as hiding in shade/tree cover, yet NO block/leaves sit directly overhead in '{s_set}' (at {[round(v,2) for v in pts_a[0]]})! "
                                    "FIX: place a real canopy/roof/overhang directly over the actor's XZ column (Stage.add_shade_tree)."
                                )
                    if _STEP_SUN_RE.search(cue_l):
                        subj_ids = _subject_actor_ids(cam.get("subject"), figs)
                        if aid in subj_ids:
                            prev_cov = prev_shaded_state.get(aid, ("", "", False))[2]
                            if not p0_cov and not prev_cov:
                                fail(
                                    f"SUN_STEP_NOT_FROM_SHADE [{sid}]: narration says '{aid}' stepped into bright sun, but '{aid}' was ALREADY in unshaded open daylight (no overhead cover at start or in previous shot)! "
                                    "FIX: start the actor under real overhead shade/gate-arch cover before walking into the sun."
                                )
                    prev_shaded_state[aid] = (sid, s_set, _has_overhead_cover(pts_a[-1], s_grid))

            # 7.0i Direct ore/pickaxe -> smelted ingot skip (no furnace)
            has_mine_act = any(
                isinstance(a, dict) and a.get("kind") == "mine"
                for alist in acts.values() if isinstance(alist, list) for a in alist
            )
            if (has_mine_act or _MINING_VERB_RE.search(cue_l)) and any(
                "ingot" in str(it.get("item") or "").lower() for it in items if isinstance(it, dict)
            ):
                near_fn = any(
                    _min_dist_to_path(_actor_path_pts(fv), [fx + 0.5, fy + 0.5, fz + 0.5]) <= 3.0
                    for fv in figs.values()
                    for (fx, fy, fz) in s_furnaces
                )
                if not near_fn:
                    fail(
                        f"ORE_TO_INGOT_SKIP [{sid}]: mining spawns a smelted ingot directly with NO furnace/smelting beat! "
                        "FIX: drop raw ore (`raw_gold`/`raw_iron`) when mining, then show smelting at a furnace before holding an ingot."
                    )

            # 7a. Crackiness/damage overlay continuity across actor-variant swaps (respecting `hidden: True` at f=0!)
            cur_cracks: dict[str, tuple[str, int]] = {}
            for fid, fv in figs.items():
                if _actor_hidden_at_f0(fv):
                    continue
                ck = _crack_level_for_actor(fid, cast)
                if ck:
                    mob_n, lvl = ck
                    if mob_n not in cur_cracks or lvl < cur_cracks[mob_n][1]:
                        cur_cracks[mob_n] = (fid, lvl)
            heal_ev_frames: list[int] = []
            for seq in held.values():
                if not isinstance(seq, list):
                    continue
                prev_it = None
                for idx_h, he in enumerate(seq):
                    if not isinstance(he, dict):
                        continue
                    it_n = str(he.get("item") or "").lower() or None
                    f_h = int(he.get("f", 0)) if isinstance(he.get("f", 0), (int, float)) else 0
                    if idx_h > 0 and prev_it in _HEAL_ITEMS and it_n is None:
                        heal_ev_frames.append(f_h)
                    prev_it = it_n
            for br in bursts:
                if isinstance(br, dict) and isinstance(br.get("f"), (int, float)):
                    cause_s = str(br.get("cause") or br.get("tag") or "").lower()
                    if any(w in cause_s for w in ("repair", "heal", "cure", "fix", "pop")):
                        heal_ev_frames.append(int(br["f"]))

            for mob_n, (cur_aid, cur_lvl) in cur_cracks.items():
                if mob_n in prev_crack_by_mob:
                    psid, paid, plvl, pset = prev_crack_by_mob[mob_n]
                    if cur_lvl < plvl:
                        has_heal_cue = bool(_HEAL_WORD_RE.search(cue_l))
                        if not heal_ev_frames and not has_heal_cue:
                            is_time_skip = bool(
                                pset and s_set
                                and base_zone_name(pset) != base_zone_name(s_set)
                                and _TIME_SKIP_RE.search(cue_l)
                            )
                            (warn if is_time_skip else fail)(
                                f"VARIANT_HEAL_NO_CAUSE [{psid}->{sid}]: '{paid}' (crack={plvl}) silently healed to '{cur_aid}' (crack={cur_lvl}) with NO repair/heal item or cue! "
                                "FIX: keep the same damaged actor until the repair/heal contact actually happens."
                            )
                        elif heal_ev_frames and min(heal_ev_frames) >= 6:
                            fail(
                                f"VARIANT_SWAP_BEFORE_CONTACT [{sid}]: '{cur_aid}' (crack={cur_lvl}) appears already healed at f=0 BEFORE the repair/heal contact at f={min(heal_ev_frames)}! "
                                "FIX: start the shot with the previous cracked variant and swap/cut at contact (not at f=0)."
                            )
                prev_crack_by_mob[mob_n] = (sid, cur_aid, cur_lvl, s_set)

            # 7b. Held-item magical morphing (iron_pickaxe -> iron_ingot with no drop/clear/handoff/pickup)
            has_pickup_act = any(
                isinstance(a, dict) and a.get("kind") in ("pickup",)
                for alist in acts.values() if isinstance(alist, list) for a in alist
            ) or any(isinstance(it, dict) and it.get("pickup") for it in items)
            has_handoff = _shot_has_real_handoff(sp)
            for aid, seq in held.items():
                if not isinstance(seq, list):
                    continue
                prev_it = None
                for idx_h, he in enumerate(seq):
                    if not isinstance(he, dict):
                        continue
                    it_n = str(he.get("item") or "").strip().lower() or None
                    if idx_h > 0 and prev_it and it_n and it_n != prev_it and not has_pickup_act and not has_handoff:
                        fail(
                            f"HELD_ITEM_MORPH [{sid}]: '{aid}' magically morphs held '{prev_it}' directly into '{it_n}' without stowing/dropping, picking up, or smelting! "
                            "FIX: clear/drop the first item (`{'f': f_drop}`) and show the new item being picked up or handed over."
                        )
                    prev_it = it_n

            # 7c. Impossible arm reach distance (`reach`/`place`/`knock`/`press`/`tap`/`careTap`)
            for aid, alist in acts.items():
                if not isinstance(alist, list) or aid not in figs:
                    continue
                pts = _actor_path_pts(figs[aid])
                if not pts:
                    continue
                for a in alist:
                    if not isinstance(a, dict):
                        continue
                    akind = str(a.get("kind") or "")
                    tgt = a.get("target")
                    if akind in _REACH_ACTS and _is_v3(tgt):
                        d = _min_dist_to_path(pts, list(tgt))
                        if d > 2.6:
                            fail(
                                f"REACH_TOO_FAR [{sid}]: '{aid}' {akind}es target {[round(v,2) for v in tgt]} from {d:.2f}m away (>2.6m arm reach)! "
                                "FIX: walk the actor within ~1.2–2.2m of the target before reaching/placing/tapping."
                            )

            # 7d. Item landed inside opaque solid block + wall sign text buried inside solid block
            if s_set and (items or texts):
                solids, _ = _get_voxel(s_set)
                if solids:
                    for i_idx, it in enumerate(items):
                        if not isinstance(it, dict):
                            continue
                        land = it.get("land")
                        if _is_v3(land) and not it.get("in_hand"):
                            cell = (math.floor(float(land[0])), math.floor(float(land[1])), math.floor(float(land[2])))
                            if cell in solids:
                                fail(
                                    f"ITEM_INSIDE_BLOCK [{sid}]: raw.items[{i_idx}] ('{it.get('item')}') lands at {[round(v,2) for v in land]} inside solid block {cell} in '{s_set}'! "
                                    "FIX: land items on top of solid surfaces (block y + 1.0) or in open air beside the counter/wall."
                                )
                    for t_idx, tx in enumerate(texts):
                        if not isinstance(tx, dict) or not _is_v3(tx.get("at")):
                            continue
                        buried = _text_buried_in_solid(tx["at"], str(tx.get("face") or "+z"), solids)
                        if buried is not None:
                            fail(
                                f"TEXT_INSIDE_BLOCK [{sid}]: raw.texts[{t_idx}] ('{tx.get('text')}') at {[round(v,2) for v in tx['at']]} (face={tx.get('face')}) is buried inside solid block {buried} in '{s_set}'! "
                                "FIX: place `at` flush on the outer block face (e.g. z = block_z + 1.0 for `+z`, x = block_x + 1.0 for `+x`)."
                            )

            # 7e. Narration verb-to-pixel integrity checks
            if cue:
                # "slapped up a sign" / "flipped the sign"
                msig = _SIGN_ACTION_RE.search(cue_l)
                if msig:
                    sign_pts = [list(tx["at"]) for tx in texts if isinstance(tx, dict) and _is_v3(tx.get("at"))]
                    for sg in (raw.get("signs") or []):
                        if isinstance(sg, dict) and _is_v3(sg.get("at")):
                            sign_pts.append(list(sg["at"]))
                    if not sign_pts:
                        fail(
                            f"SLAP_SIGN_UNANIMATED [{sid}]: narration says '{msig.group(0)}' with NO sign (`raw.texts`/`raw.signs`) on screen! "
                            "FIX: place the visible sign AND walk the actor within 2.6m to slap/flip it."
                        )
                    else:
                        near = any(
                            _min_dist_to_path(_actor_path_pts(fv), sp_pt) <= 2.6
                            for fv in figs.values()
                            for sp_pt in sign_pts
                        )
                        if not near:
                            fail(
                                f"SLAP_SIGN_UNANIMATED [{sid}]: narration says '{msig.group(0)}' while NO actor gets within 2.6m of the sign at {sign_pts[0]}! "
                                "FIX: walk the actor right up to the sign board before reaching/slapping/flipping it."
                            )
                        if re.search(r"\b(?:flipped|switched|turned|changed|painted|wrote)\b", msig.group(0), re.I):
                            zone_key = base_zone_name(s_set)
                            prev_txs = prev_texts_by_set.get(zone_key) or []
                            for cur_tx in texts:
                                if not isinstance(cur_tx, dict) or not _is_v3(cur_tx.get("at")):
                                    continue
                                cur_lbl = str(cur_tx.get("text") or "").strip().upper()
                                cur_f0 = cur_tx.get("appear", cur_tx.get("from", 0))
                                cur_f0_num = float(cur_f0) if isinstance(cur_f0, (int, float)) else 0.0
                                if cur_f0_num <= 0 and any(
                                    isinstance(ptx, dict) and _is_v3(ptx.get("at"))
                                    and _dist3(ptx["at"], cur_tx["at"]) < 0.5
                                    and str(ptx.get("text") or "").strip().upper() != cur_lbl
                                    for ptx in prev_txs
                                ):
                                    fail(
                                        f"SIGN_FLIP_BEFORE_CONTACT [{sid}]: sign text flips to '{cur_lbl}' at f=0 BEFORE the actor touches it! "
                                        "FIX: keep the old sign text until contact and reveal the new text via `appear`/`from` > 0."
                                    )

                # "set a red poppy" / "placed the apple" while actor keeps holding it forever
                mp = _PLACE_ITEM_RE.search(cue_l)
                if mp:
                    noun = mp.group(1).lower()
                    held_forever = False
                    for aid, seq in held.items():
                        if not isinstance(seq, list):
                            continue
                        matches = [e for e in seq if isinstance(e, dict) and noun in str(e.get("item") or "").lower()]
                        if matches:
                            last_non_empty = seq[-1].get("item") if seq and isinstance(seq[-1], dict) else None
                            if last_non_empty and noun in str(last_non_empty).lower():
                                held_forever = True
                    world_placed = any(
                        isinstance(it, dict) and noun in str(it.get("item") or "").lower()
                        for it in items
                    ) or any(
                        isinstance(pr, dict) and not pr.get("heldBy") and noun in str(pr.get("item") or pr.get("id") or "").lower()
                        for pr in (sp.get("props") or [])
                    )
                    if held_forever and not world_placed:
                        fail(
                            f"PLACE_UNANIMATED [{sid}]: narration says '{mp.group(0)}' but the actor holds '{noun}' the whole shot without setting/placing it in the world! "
                            "FIX: drop/clear `raw.held` at contact and spawn the placed item in `raw.items` or world `props`."
                        )

                # "launched them back" / "knocked back" without throw/hurt/fallBack
                mkb = _KNOCKBACK_RE.search(cue_l)
                if mkb:
                    all_act_items = [a for alist in acts.values() if isinstance(alist, list) for a in alist if isinstance(a, dict)]
                    has_kb = any(
                        a.get("kind") in ("fallBack", "hurt", "trip", "tumble")
                        or (a.get("kind") == "throw" and _is_v3(a.get("from")) and _is_v3(a.get("to")))
                        for a in all_act_items
                    )
                    if not has_kb:
                        fail(
                            f"KNOCKBACK_UNANIMATED [{sid}]: narration says '{mkb.group(0)}' while targets only walk/run away with zero knockback arc or impact reaction! "
                            "FIX: animate `throw` (`from`/`to` ballistic arc) or `hurt` + `fallBack`/`tumble` on the knocked-back actor(s)."
                        )

                # "smelted" / "forged" / "baked"
                msm = _SMELT_RE.search(cue_l)
                if msm:
                    _, furnaces = _get_voxel(s_set)
                    near_f = any(
                        _min_dist_to_path(_actor_path_pts(fv), [fx + 0.5, fy + 0.5, fz + 0.5]) <= 2.8
                        for fv in figs.values()
                        for (fx, fy, fz) in furnaces
                    )
                    has_int = any(
                        isinstance(a, dict) and a.get("kind") in ("reach", "place", "tap", "mine", "careTap", "press")
                        for alist in acts.values() if isinstance(alist, list) for a in alist
                    )
                    if not furnaces or not near_f or not has_int:
                        fail(
                            f"SMELT_UNANIMATED [{sid}]: narration says '{msm.group(0)}' without an actor interacting (`reach`/`place`/`tap`) within 2.8m of a furnace! "
                            "FIX: walk to the furnace, animate placing ore/taking ingots (never swap pickaxe->ingot via `palms`!)."
                        )

                # "stone cracked" / "ore broke" (spark burst alone does NOT break blocks!)
                mbb = _BLOCK_BREAK_RE.search(cue_l)
                if mbb:
                    has_blk = any(bool(raw.get(k)) for k in ("blockfx", "waves", "shatter", "cracks"))
                    if not has_blk:
                        fail(
                            f"BLOCK_BREAK_UNANIMATED [{sid}]: narration says '{mbb.group(0)}' with ZERO `blockfx`/`waves`/`shatter`/`cracks` (spark bursts alone don't crack blocks)! "
                            "FIX: add `raw.waves` (ore -> air) or `raw.blockfx` showing the block actually cracking/breaking."
                        )

                # "across his back" while actor faces straight/side toward +Z camera (normalize modulo 360 & parse two:/group:!)
                mbr = _BACK_REVEAL_RE.search(cue_l)
                if mbr and c_shot not in _REAR_PRESETS:
                    check_ids = _subject_actor_ids(cam.get("subject"), figs)
                    # On two:/group: shots, prioritize cracked/non-hero subjects since hero is usually inspecting the back
                    if len(check_ids) > 1:
                        non_hero = [cid_b for cid_b in check_ids if _crack_level_for_actor(cid_b, cast) is not None]
                        if not non_hero:
                            non_hero = [cid_b for cid_b in check_ids if cid_b != "hero"]
                        if non_hero:
                            check_ids = non_hero
                    for cid_b in check_ids:
                        fc = figs[cid_b].get("facing")
                        if isinstance(fc, (int, float)) and abs(_norm_yaw_deg(fc)) <= 105.0:
                            fail(
                                f"BACK_REVEAL_FACING_FRONT [{sid}]: narration says '{mbr.group(0)}' but '{cid_b}' has facing={_norm_yaw_deg(fc):.0f}° (front/side facing camera corridor)! "
                                "FIX: rotate the actor away (`facing=150..180`) or use `over_shoulder`/`follow_rear` so the viewer actually sees their back."
                            )

                # "two iron ingots" count sanity (WARN)
                mcnt = _COUNT_ITEM_RE.search(cue_l)
                if mcnt:
                    want_n = _COUNT_WORDS.get(mcnt.group(1).lower(), 0)
                    nn = _COUNT_NOUN_NORM.get(mcnt.group(2).lower(), "")
                    if want_n >= 2 and nn:
                        seen_n = sum(
                            1 for it in items if isinstance(it, dict) and nn in str(it.get("item") or "").lower()
                        ) + sum(
                            1 for seq in held.values()
                            if isinstance(seq, list) and any(isinstance(e, dict) and nn in str(e.get("item") or "").lower() for e in seq)
                        )
                        if 0 < seen_n < want_n:
                            warn(
                                f"ITEM_COUNT_MISMATCH [{sid}]: narration says '{mcnt.group(0)}' ({want_n}), but shot shows only {seen_n} '{nn}' prop/held entry! "
                                "FIX: stage the extra item(s) visibly on the table/ground/other hand so count matches words."
                            )

            if s_set and texts:
                prev_texts_by_set[base_zone_name(s_set)] = texts

        if well_premise and well_water_by_set and not well_close_hit:
            fail(
                f"WELL_PREMISE_MISMATCH: title/narration claims a mob lives/is trapped inside a well, "
                f"but NO non-hero actor ever stands inside or within 1.65m of water in {sorted(well_water_by_set)}! "
                "FIX: stage the character visibly inside/at the well shaft rim (not 3 blocks away on flat grass)."
            )

    # ------------------------------------------------------------------ 8. Burst Allowlist Hygiene
    total_bursts = 0
    untagged_heavy: list[str] = []
    for sid, sp in ordered_shots:
        if not isinstance(sp, dict):
            continue
        raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
        b_list = raw.get("bursts") or []
        if not isinstance(b_list, list):
            continue
        total_bursts += len(b_list)
        if len(b_list) >= 3:
            has_cause = all(
                isinstance(b, dict) and (b.get("cause") or b.get("tag") or b.get("consequence"))
                for b in b_list
            )
            if not has_cause:
                untagged_heavy.append(f"{sid}({len(b_list)})")
    if total_bursts > 10 or untagged_heavy:
        hard_v4(
            f"BURST_SPAM: {total_bursts} total raw.bursts (heavy untagged shots: {untagged_heavy or 'none'}). "
            f"FIX: delete random decorative bursts — keep only bursts caused by a visible impact/payoff (and log them in PLAN.md §5). Ref: {HANDBOOK_REL} §1 #8."
        )

    # ------------------------------------------------------------------ 11. Quantitative Film #4 / Flower Visual Craft Floor (fw >= 4, >= 12 shots)
    # Derived directly from `the-player-who-sold-everything-for-a-zombie` (22,794 ops, 9.2 acts/shot, 29/29 cam, 5 FX channels)
    # and `how-to-make-a-perfect-short-by-the-owner` (3.8k-10.5k ops, 4.3 acts/shot, 25/36 sub_shots, 10 FX channels).
    if is_v4 and len(shots) >= 12:
        # 11a. Outdoor set density (block empty bare-grass void boxes!)
        sets_dir = proj / "sets"
        sparse_sets: list[str] = []
        if sets_dir.is_dir():
            for vf in sorted(sets_dir.glob("*.voxel.json")):
                sname = vf.stem.replace(".voxel", "")
                if sname not in unique_sets:
                    continue
                vd = _read_json(vf)
                sky_p = str((vd.get("sky") or {}).get("preset") or "").lower()
                bd_p = sets_dir / f"{sname}.backdrop.json"
                bd_mode = str((_read_json(bd_p) if bd_p.is_file() else {}).get("mode") or "").lower()
                if sky_p == "cave" or bd_mode == "void" or any(tok in sname.lower() for tok in ("cave", "mine", "room", "int", "shop", "house", "lab", "inside", "tunnel", "hall", "chamber")):
                    continue
                op_cnt = 0
                for _op in (vd.get("ops") or []):
                    if _op.get("op") == "fill" and isinstance(_op.get("from"), list) and isinstance(_op.get("to"), list):
                        _a, _b = _op["from"], _op["to"]
                        op_cnt += (abs(int(_b[0]) - int(_a[0])) + 1) * (abs(int(_b[1]) - int(_a[1])) + 1) * (abs(int(_b[2]) - int(_a[2])) + 1)
                    else:
                        op_cnt += 1
                if op_cnt < 3500:
                    sparse_sets.append(f"{sname}({op_cnt})")
        if sparse_sets:
            fail(
                f"EMPTY_SET_VOID: outdoor set(s) {sparse_sets} have <3,500 voxel ops (Film #4 = 22,794 ops, Flower = 3,848–10,491!). "
                "FIX: dress outdoor sets with `st.add_dressed_plaza()`, `st.add_tree_ring()`, `st.add_library()`, and `st.add_market_stall()`."
            )

        # 11a-ii. Ban cut-off floating diorama slabs & endless void drop-offs!
        if sets_dir.is_dir():
            _small_worlds: list[str] = []
            _bad_backdrops: list[str] = []
            _void_shots: list[str] = []
            _g_names = (
                "grass_block", "dirt", "dirt_path", "stone", "cobblestone", "sand",
                "gravel", "podzol", "snow", "mud", "clay", "deepslate", "moss_block",
                "oak_planks", "spruce_planks", "stone_bricks", "andesite",
            )
            _set_bounds: dict[str, tuple[int, int, int, int, int, int, float]] = {}
            for vf in sorted(sets_dir.glob("*.voxel.json")):
                sname = vf.stem.replace(".voxel", "")
                if sname not in unique_sets:
                    continue
                vd = _read_json(vf)
                sky_obj = vd.get("sky") if isinstance(vd.get("sky"), dict) else {}
                sky_p = str(sky_obj.get("preset") or "").lower()
                if sky_p in ("cave", "end") or any(tok in sname.lower() for tok in ("cave", "mine", "room", "int", "shop", "lab", "inside", "tunnel", "hall", "chamber")):
                    continue
                pal = vd.get("palette") or {}
                gx0, gx1, gz0, gz1 = 10**9, -(10**9), 10**9, -(10**9)
                y_freq: dict[int, int] = {}
                for op in vd.get("ops") or []:
                    braw = str(pal.get(op.get("block"), op.get("block")) or "").split("[")[0].replace("minecraft:", "")
                    if not any(gn in braw for gn in _g_names):
                        continue
                    if op.get("op") == "fill" and isinstance(op.get("from"), list) and isinstance(op.get("to"), list):
                        a, b = op["from"], op["to"]
                        y_lo, y_hi = min(int(a[1]), int(b[1])), max(int(a[1]), int(b[1]))
                        if y_lo > 2:
                            continue
                        xa, xb = min(int(a[0]), int(b[0])), max(int(a[0]), int(b[0]))
                        za, zb = min(int(a[2]), int(b[2])), max(int(a[2]), int(b[2]))
                        if (xb - xa + 1) * (zb - za + 1) >= 4:
                            gx0, gx1 = min(gx0, xa), max(gx1, xb)
                            gz0, gz1 = min(gz0, za), max(gz1, zb)
                            y_freq[y_hi if y_hi <= 2 else y_lo] = y_freq.get(y_hi if y_hi <= 2 else y_lo, 0) + (xb - xa + 1) * (zb - za + 1)
                    elif op.get("op") == "block" and isinstance(op.get("at"), list) and len(op["at"]) >= 3:
                        ax, ay, az = int(op["at"][0]), int(op["at"][1]), int(op["at"][2])
                        if ay <= 2:
                            y_freq[ay] = y_freq.get(ay, 0) + 1
                if gx1 < gx0 or gz1 < gz0:
                    continue
                span_x = gx1 - gx0 + 1
                span_z = gz1 - gz0 + 1
                if span_x < 40 or span_z < 40:
                    _small_worlds.append(f"{sname}({span_x}x{span_z})")
                bd_path = sets_dir / f"{sname}.backdrop.json"
                bd = _read_json(bd_path) if bd_path.is_file() else {}
                bd_mode = str(bd.get("mode") or "land").lower()
                bd_rad = int(bd.get("radius") or 0) if bd_path.is_file() else 0
                if not bd_path.is_file():
                    _bad_backdrops.append(f"{sname}(missing)")
                elif bd.get("off") is True and bd_mode != "void":
                    _bad_backdrops.append(f"{sname}(off=true)")
                elif bd_mode in ("", "land", "ocean") and bd_rad < 150:
                    _bad_backdrops.append(f"{sname}(radius={bd_rad}<150)")
                ground_y = max(y_freq.items(), key=lambda kv: kv[1])[0] if y_freq else -1
                fog_far = float(sky_obj.get("fogFar") or 185.0)
                eff_rad = 0 if (not bd_path.is_file() or bd.get("off") is True or bd_mode == "void") else bd_rad
                _set_bounds[sname] = (gx0, gx1, gz0, gz1, ground_y, eff_rad, fog_far)

            # Raycast downward frustum corners across shots to catch visible cut-off horizon edges!
            for sid, sp in sorted(shots.items()):
                if not isinstance(sp, dict):
                    continue
                sname = str(sp.get("set") or "")
                if sname not in _set_bounds:
                    continue
                gx0, gx1, gz0, gz1, gy, eff_rad, fog_far = _set_bounds[sname]
                raw_cam = ((sp.get("raw") or {}).get("cam") or []) if isinstance(sp.get("raw"), dict) else []
                wx0, wx1, wz0, wz1 = gx0 - eff_rad, gx1 + 1 + eff_rad, gz0 - eff_rad, gz1 + 1 + eff_rad
                gy_top = gy + 1.0
                hit_void = False
                for kf in raw_cam:
                    if not isinstance(kf, dict) or not isinstance(kf.get("pos"), list) or not isinstance(kf.get("look"), list):
                        continue
                    pos, lk = kf["pos"], kf["look"]
                    fov_d = float(kf.get("fov") or 50.0)
                    fx, fy, fz = lk[0] - pos[0], lk[1] - pos[1], lk[2] - pos[2]
                    fl = math.sqrt(fx * fx + fy * fy + fz * fz)
                    if fl < 1e-4:
                        continue
                    fx, fy, fz = fx / fl, fy / fl, fz / fl
                    # right = normalize(fwd x up)
                    rx, ry, rz = -fz, 0.0, fx
                    rl = math.hypot(rx, rz)
                    if rl < 1e-4:
                        continue
                    rx, rz = rx / rl, rz / rl
                    ux, uy, uz = ry * fz - rz * fy, rz * fx - rx * fz, rx * fy - ry * fx
                    th = math.tan(math.radians(fov_d) * 0.5)
                    aspect_r = (16.0 / 9.0) if topic in ("simulation", "story-time") else (9.0 / 16.0)
                    for sx_u in (-1.0, 0.0, 1.0):
                        for sy_u in (-0.8, -0.25, -0.06):
                            dx = fx + rx * (sx_u * th * aspect_r) + ux * (sy_u * th)
                            dy = fy + ry * (sx_u * th * aspect_r) + uy * (sy_u * th)
                            dz = fz + rz * (sx_u * th * aspect_r) + uz * (sy_u * th)
                            if dy >= -0.02:
                                continue
                            t = (gy_top - pos[1]) / dy
                            if t <= 0 or t > min(fog_far * 0.95, 165.0):
                                continue
                            hx, hz = pos[0] + dx * t, pos[2] + dz * t
                            if hx < wx0 or hx > wx1 or hz < wz0 or hz > wz1:
                                hit_void = True
                                break
                        if hit_void:
                            break
                    if hit_void:
                        break
                if hit_void:
                    _void_shots.append(sid)

            if _small_worlds:
                fail(
                    f"WORLD_TOO_SMALL: outdoor set(s) {_small_worlds[:6]} have ground footprint < 40×40 blocks (looks like a cut-off floating slab!). "
                    "FIX: expand `st.set_ground(...)` to >=64×64+ with distant trees, paths, hills, and neighbor houses."
                )
            if _bad_backdrops:
                fail(
                    f"BACKDROP_DISABLED_CUT_WORLD: outdoor set(s) {_bad_backdrops[:6]} disable/shrink or omit `.backdrop.json` horizon land! "
                    "FIX: write `<set>.backdrop.json` via `Stage.write_variant(...)` (default `radius: 220`, never `off: true` on outdoor worlds)."
                )
            if _void_shots:
                fail(
                    f"WORLD_EDGE_VOID: shot(s) {_void_shots[:8]} expose the cut-off world edge & empty void past terrain/backdrop before fog! "
                    "FIX: expand `st.set_ground(...)`, enable `.backdrop.json` with `radius >= 220`, and lower `fogFar` below horizon radius."
                )

        # 11b. Living performance density (block stiff 1-act statue shots!)
        act_counts = [
            sum(len(v) for v in (sp.get("acts") or {}).values() if isinstance(v, list))
            for sp in shots.values() if isinstance(sp, dict)
        ]
        avg_acts = (sum(act_counts) / len(act_counts)) if act_counts else 0.0
        if avg_acts < 2.8:
            fail(
                f"STATUE_ACT_DENSITY_LOW: mean acts/shot is {avg_acts:.1f} (< 2.8 floor; Film #4 = 9.2, Flower = 4.3)! "
                "FIX: layer anticipation, look, reach, nod, doubleTake, sigh, and reaction acts onto every visible actor."
            )

        # 11c. Directed camera dynamism (block 100% blind static auto-camera!)
        dyn_cam = 0
        for sp in shots.values():
            if not isinstance(sp, dict):
                continue
            cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
            raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
            if (
                raw.get("cam")
                or cam.get("shots")
                or cam.get("move")
                or any(cam.get(k) is not None for k in ("fovTo", "azimuthTo", "elevationTo", "sizeTo", "rollTo"))
            ):
                dyn_cam += 1
        if dyn_cam * 10 < len(shots) * 3:
            fail(
                f"FLAT_DEAD_CAMERA: only {dyn_cam}/{len(shots)} shots have camera moves, `sub_shots`, or `raw.cam` (< 30% floor; Flower = 25/36 sub_shots, Film #4 = 29/29 raw.cam)! "
                "FIX: add `sub_shot(...)`, `fov_to`/`azimuth_to` drift, or explicit `raw.cam` choreography."
            )

        # 11d. Cinematic FX / diegetic polish channels (block bare prop-less episodes!)
        polish_keys = (
            "blockProps", "worldMarks", "items", "shake", "rim", "glints",
            "mist", "atmo", "sky", "eyelids", "doors", "chests", "bells", "waves",
            "booms", "bursts", "pours", "fires", "storm", "bolts", "mudTints", "fadeBlack",
        )
        used_polish = sorted({
            k for sp in shots.values() if isinstance(sp, dict)
            for k in polish_keys
            if (sp.get("raw") or {}).get(k)
        })
        if len(used_polish) < 2:
            fail(
                f"ZERO_CINEMATIC_POLISH: episode uses only {len(used_polish)} visual craft channel(s) {used_polish} across {len(shots)} shots (Film #4 = 5, Flower = 10)! "
                "FIX: add physical diegetic props (`make_sign_board` + `glyph_line`, `make_crown_prop`, `blockProps`), `items`, `shake`, `glints`, `rim`, `doors`, or `worldMarks`."
            )

        # 11d2. YouTube Shorts APV pacing & midpoint escalation curve (fw >= 4, >= 12 shots, non-long-form)
        if topic == "simulation":
            # 11e. Dedicated `simulation` baseline locks (silent 16:9 New Topic Potential.mp4 parity!)
            _sim_faces_used: set[str] = set()
            _sim_has_toast = False
            _sim_has_sidebar = False
            _sim_props_used: set[str] = set()
            _sim_skies_used: set[str] = set()
            for sp in shots.values():
                if not isinstance(sp, dict):
                    continue
                rw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
                for mf in (rw.get("memeFaces") or []):
                    if isinstance(mf, dict) and mf.get("face"):
                        _sim_faces_used.add(str(mf["face"]))
                if rw.get("simToasts"):
                    _sim_has_toast = True
                if rw.get("simSidebar"):
                    _sim_has_sidebar = True
                for it in (rw.get("items") or []):
                    if isinstance(it, dict) and it.get("item"):
                        _sim_props_used.add(str(it["item"]))
                for hlist in (rw.get("held") or {}).values():
                    for he in (hlist or []):
                        if isinstance(he, dict) and he.get("item"):
                            _sim_props_used.add(str(he["item"]))
                for pr in (sp.get("props") or []):
                    if isinstance(pr, dict) and (pr.get("item") or pr.get("block")):
                        _sim_props_used.add(str(pr.get("item") or pr.get("block")))
                if rw.get("chests"):
                    _sim_props_used.add("chest")
                if rw.get("booms"):
                    _sim_props_used.add("boom")
                if rw.get("blockProps"):
                    _sim_props_used.add("blockProp")
                _sn = str(sp.get("set") or "")
                if _sn:
                    _sk = _get_sky_preset(_sn)
                    if _sk:
                        _sim_skies_used.add(_sk)
            if len(shots) >= 6 and len(_sim_faces_used) < 4:
                fail(
                    f"SIM_MEME_FACE_MONOTONY: only {len(_sim_faces_used)} distinct meme_face template(s) used {sorted(_sim_faces_used)} (< 4 floor across {len(shots)} shots)! "
                    "FIX: match reactions across the 9 reference faces (derp_bandaid, wrinkle_shock, wrinkle_tear, melting_derp, jaw_scream, wojak_grimace, manic_kid, dizzy_grin, blank_stare_o)."
                )
            if len(shots) >= 6 and (not _sim_has_toast or not _sim_has_sidebar):
                fail(
                    f"SIM_MISSING_HUD_STORYTELLING: silent simulation lacks diegetic HUD (has_toast={_sim_has_toast}, has_sidebar={_sim_has_sidebar})! "
                    "FIX: add sim_toast() popups and sim_sidebar() live counter so muted viewers track stakes without narration."
                )
            if len(shots) >= 12 and len(_sim_skies_used) < 2:
                fail(
                    f"SIM_MISSING_LIGHT_ARC: simulation stays on only {len(_sim_skies_used)} sky preset(s) {sorted(_sim_skies_used)} across {len(shots)} shots! "
                    "FIX: shift lighting across acts (day -> sunset -> night -> day) like the 30k-view reference."
                )
            if len(shots) >= 8 and len(_sim_props_used) < 3:
                fail(
                    f"SIM_NO_CHEKHOV_PROP_VARIETY: only {len(_sim_props_used)} distinct prop/item type(s) {sorted(_sim_props_used)} (< 3 floor)! "
                    "FIX: weave recurring physical props (apple, golden_apple, emerald, anvil, chest, boom, etc.) across cause->effect gags."
                )
            # 11e2. Simulation 3-Question Gimmick + Anti-Clone + Back-Half Escalation (prevents sleepy mid->end & Orchard copy-paste!)
            if proj.name != "villager-chaos-simulation-the-orchard-apple-caper":
                _sim_raw_text = (plan_txt + " " + " ".join(str((sp or {}).get("card") or "") for sp in shots.values())).lower()
                if "orchard chaos" in _sim_raw_text or "#001 stomps the tree and an apple falls" in _sim_raw_text:
                    fail(
                        "SIM_TEMPLATE_CLONE: project clones the starter Orchard Apple Caper verbatim ('ORCHARD CHAOS' / '#001 stomps the tree and an apple falls')! "
                        "FIX: invent an ORIGINAL 3-Question visual gimmick (why fighting? what goal? why keep watching?)."
                    )
            if len(shots) >= 12 and proj.name not in ("tmp-sim-check",):
                _has_3q_why = bool(re.search(r"why\s+(?:are\s+they|they\s+are)\s+fighting|why\s+fighting|why\s+are\s+they\s+acting", plan_txt, re.I))
                _has_3q_goal = bool(re.search(r"what\s+is\s+the\s+goal|what\s+goal", plan_txt, re.I))
                _has_3q_watch = bool(re.search(r"why\s+(?:keep|do\s+you\s+need\s+to\s+keep)\s+watching", plan_txt, re.I))
                if not (_has_3q_why and _has_3q_goal and _has_3q_watch):
                    # Enforce only when project explicitly has a filled PLAN.md (not unit-test stubs missing the section header)
                    if "3-question" in plan_txt.lower() or "story snapshot" in plan_txt.lower():
                        fail(
                            f"SIM_MISSING_3Q_GIMMICK: simulation PLAN.md must answer all 3 viewer questions (why={_has_3q_why}, goal={_has_3q_goal}, watch={_has_3q_watch})! "
                            "FIX: fill Why are they fighting/acting?, What is the goal?, and Why keep watching? in PLAN.md §1."
                        )
                _sim_sids = sorted(shots.keys(), key=lambda x: (0, int(x)) if str(x).isdigit() else (1, str(x)))
                _h_i = len(_sim_sids) // 2
                def _sim_half_stats(sub_ids: list[str]) -> tuple[float, int]:
                    ds = [float(((shots[i].get("raw") or {}).get("dur") or 72)) for i in sub_ids if isinstance(shots[i], dict)]
                    fxs = sum(
                        1 for i in sub_ids if isinstance(shots[i], dict)
                        and any((shots[i].get("raw") or {}).get(k) for k in ("items", "booms", "bursts", "chests", "simToasts", "blockProps"))
                    )
                    return (sum(ds) / max(1, len(ds))), fxs
                _d1, _fx1 = _sim_half_stats(_sim_sids[:_h_i])
                _d2, _fx2 = _sim_half_stats(_sim_sids[_h_i:])
                if (_d2 > _d1 * 1.12 or (len(shots) >= 16 and _d2 >= _d1 * 0.98)) and _fx2 <= _fx1:
                    fail(
                        f"SIM_NO_BACKHALF_ESCALATION: back half fails to accelerate (avg {_d2:.0f}f vs front {_d1:.0f}f) without more FX/events ({_fx2} vs {_fx1})! "
                        "FIX: tighten shot durations and escalate stakes/props/toasts/booms across the middle-to-climax!"
                    )
            _snd_sim_p = proj / "sound.json"
            if _snd_sim_p.is_file():
                _snd_sim = _read_json(_snd_sim_p)
                _sfx_entries = [x for x in (_snd_sim.get("sfx") or []) if isinstance(x, dict)]
                _sfx_names = {str(x.get("sfx") or "") for x in _sfx_entries if x.get("sfx")}
                if len(_sfx_entries) >= 12 and len(_sfx_names) < 4:
                    fail(
                        f"SIM_SFX_MONOTONY: sound.json repeats only {len(_sfx_names)} distinct SFX name(s) {sorted(_sfx_names)} across {len(_sfx_entries)} cues! "
                        "FIX: diversify across assets/sfx/ meme + CC0 hits (anime_wow, vine_boom, heheheha_laugh, bruh, boo_womp, metal_pipe, cartoon_boing, squeak, record_scratch)."
                    )
                _at_times = sorted(float(x["at"]) for x in _sfx_entries if isinstance(x.get("at"), (int, float)))
                _sh_sim_p = proj / "anim" / "shots.json"
                _sim_dur_s = 0.0
                if _sh_sim_p.is_file():
                    _sd_sim_j = _read_json(_sh_sim_p)
                    _sr_sim = _sd_sim_j.get("shots") or []
                    if _sr_sim:
                        _sim_dur_s = (int(_sr_sim[-1].get("b", 0)) + 1) / max(1.0, float(_sd_sim_j.get("fps") or 30.0))
                if _at_times and _sim_dur_s >= 15.0:
                    _pts_t = [0.0, *_at_times, _sim_dur_s]
                    _gaps = [round(b - a, 2) for a, b in zip(_pts_t, _pts_t[1:])]
                    _max_gap = max(_gaps) if _gaps else 0.0
                    if _max_gap > 3.5:
                        fail(
                            f"SIM_SFX_GAP_TOO_WIDE: sound.json has a {_max_gap:.2f}s gap without SFX (> 3.5s floor)! "
                            "FIX: keep Johnny-Test SFX cadence continuous (1-2 SFX every 2-3s, event-locked via simkit.py)."
                        )
                    if len(_at_times) >= 12:
                        _deltas = [round(b - a, 1) for a, b in zip(_at_times, _at_times[1:]) if b > a]
                        if _deltas:
                            from collections import Counter as _SCounter
                            _top_d, _top_c = _SCounter(_deltas).most_common(1)[0]
                            if _top_c / len(_deltas) >= 0.85:
                                fail(
                                    f"SIM_SFX_TIMER_SPAM: {int(100 * _top_c / len(_deltas))}% of SFX gaps are identically {_top_d:.1f}s (timer spam, not event-locked!). "
                                    "FIX: lock SFX cues to real stomp/drop/bite/bonk/peek frames via scripts/simkit.py."
                                )
        if topic not in ("story-time", "simulation"):
            _fps_rg = 30.0
            _durs_s_rg: list[float] = []
            _sh_rg_p = proj / "anim" / "shots.json"
            if _sh_rg_p.is_file():
                _sh_rg_d = _read_json(_sh_rg_p)
                try:
                    _fps_rg = max(1.0, float(_sh_rg_d.get("fps") or 30.0))
                except (TypeError, ValueError):
                    _fps_rg = 30.0
                for _sr in (_sh_rg_d.get("shots") or []):
                    if isinstance(_sr, dict) and _sr.get("a") is not None and _sr.get("b") is not None:
                        try:
                            _s_dur = max(1, int(_sr["b"]) - int(_sr["a"]) + 1) / _fps_rg
                            _sr_id = str(_sr.get("id") or "")
                            _sr_subs = len((((shots.get(_sr_id) or {}).get("cam") or {}).get("shots") or [])) if isinstance(shots.get(_sr_id), dict) else 0
                            _n_beats = max(1, _sr_subs)
                            _durs_s_rg.extend([_s_dur / _n_beats] * _n_beats)
                        except (TypeError, ValueError):
                            pass
            if not _durs_s_rg:
                _tj_rg = _read_json(proj / "audio" / "timing.json")
                for _ci in (_tj_rg.get("cues") or []):
                    if isinstance(_ci, dict) and "start" in _ci and "end" in _ci:
                        try:
                            _c_dur = max(0.1, float(_ci["end"]) - float(_ci["start"]))
                            _ci_id = str(_ci.get("id") or "")
                            _ci_subs = len((((shots.get(_ci_id) or {}).get("cam") or {}).get("shots") or [])) if isinstance(shots.get(_ci_id), dict) else 0
                            _n_beats = max(1, _ci_subs)
                            _durs_s_rg.extend([_c_dur / _n_beats] * _n_beats)
                        except (TypeError, ValueError):
                            pass
            if len(_durs_s_rg) >= 12:
                _sd = sorted(_durs_s_rg)
                _mid_i = len(_sd) // 2
                _med_s = _sd[_mid_i] if (len(_sd) % 2 == 1) else 0.5 * (_sd[_mid_i - 1] + _sd[_mid_i])
                if _med_s > 2.35:
                    fail(
                        f"MEDIAN_SHOT_SLOW: median visual beat is {_med_s:.2f}s (> 2.35s viral Shorts ceiling; competitor=1.73s, gary=1.80s, creeper/enderman=2.03s)! "
                        "FIX: tighten narration lines to 5-10 words OR split beats with `sub_shots` / `hook_punch_cut()` so median cut lands <= 2.1s."
                    )
                elif _med_s > 2.05:
                    warn(
                        f"MEDIAN_SHOT_SLOW: median visual beat is {_med_s:.2f}s (target <= 2.0s; competitor=1.73s, gary=1.80s). "
                        "Add punchy 0.7-1.4s `sub_shots` on reveals/reactions to hit peak stayed-to-watch."
                    )
                # UNIFORM_PACING_METRONOME: stop flat robotic 72f/72f/72f cuts!
                from collections import Counter as _Ctr
                _bins = [round(d * 4.0) / 4.0 for d in _durs_s_rg]
                _mode_b, _mode_c = _Ctr(_bins).most_common(1)[0]
                _cluster = sum(1 for d in _durs_s_rg if abs(d - _mode_b) <= 0.25)
                if _cluster / len(_durs_s_rg) >= 0.75:
                    fail(
                        f"UNIFORM_PACING_METRONOME: {_cluster}/{len(_durs_s_rg)} visual beats cluster at {_mode_b:.2f}s±0.25s (flat metronome rhythm)! "
                        "FIX: mix 0.6-1.4s punch cuts on peak verbs, 1.5-2.1s core beats, and rare 2.5-3.2s reveal holds (competitor p25=1.17s, p75=2.50s)."
                    )

            # FLAT_ELEVATION_MONOTONY: enforce real vertical camera whiplash (overhead/high ↔ low/hero/closeup)
            if len(ordered_shots) >= 12:
                _has_hi = False
                _has_lo = False
                for _, _esp in ordered_shots:
                    if not isinstance(_esp, dict):
                        continue
                    _ec = _esp.get("cam") or {}
                    _ec_list = [_ec, *(_ec.get("shots") if isinstance(_ec.get("shots"), list) else [])]
                    for _eitem in _ec_list:
                        if not isinstance(_eitem, dict):
                            continue
                        _es = str(_eitem.get("shot") or "").lower()
                        _eel = _eitem.get("elevation")
                        if _es in ("high_angle", "overhead", "birds_eye", "macro_spectacle", "establishing") or (isinstance(_eel, (int, float)) and _eel >= 20):
                            _has_hi = True
                        if _es in ("low_angle", "hero", "ground_level", "closeup", "face_closeup", "reaction_closeup", "ecu_eye") or (isinstance(_eel, (int, float)) and _eel <= 2):
                            _has_lo = True
                if not (_has_hi and _has_lo):
                    fail(
                        f"FLAT_ELEVATION_MONOTONY: missing vertical scale whiplash (has_elevated={_has_hi}, has_low_or_closeup={_has_lo}; competitor mixes birds_eye/overhead <-> low_angle/closeup)! "
                        "FIX: add at least one `birds_eye`/`high_angle` (`el>=20`) AND one `low_angle`/`hero`/`face_closeup` (`el<=2`)."
                    )

            # DARK_ONLY_EPISODE: WARN if >70% of shots sit in dark night/cave sets with no bright day contrast
            if len(ordered_shots) >= 12 and not any("allow_dark" in ((sp.get("raw") or {}).get("tags") or []) for _, sp in ordered_shots if isinstance(sp, dict)):
                _dark_cnt = 0
                _bright_cnt = 0
                _sdir_dk = proj / "sets"
                _dk_sky_map: dict[str, str] = {}
                if _sdir_dk.is_dir():
                    for _vf_dk in _sdir_dk.glob("*.voxel.json"):
                        try:
                            _vd_dk = json.loads(_vf_dk.read_text(encoding="utf-8"))
                            _sv_dk = _vd_dk.get("sky")
                            _dk_sky_map[_vf_dk.stem.replace(".voxel", "")] = str((_sv_dk.get("preset") if isinstance(_sv_dk, dict) else _sv_dk) or "").lower()
                        except Exception:
                            pass
                for _, _dsp in ordered_shots:
                    if not isinstance(_dsp, dict):
                        continue
                    _dsn = str(_dsp.get("set") or "")
                    _dsky = _dk_sky_map.get(_dsn, "")
                    if not _dsky:
                        if any(k in _dsn for k in ("night", "midnight", "cave", "void")):
                            _dsky = "night"
                        elif any(k in _dsn for k in ("day", "dawn", "noon", "sunrise", "sunset")):
                            _dsky = "day"
                    if _dsky in ("night", "midnight", "cave", "void"):
                        _dark_cnt += 1
                    elif _dsky in ("day", "dawn", "noon", "sunrise", "sunset", "clear"):
                        _bright_cnt += 1
                if _dark_cnt / max(1, len(ordered_shots)) > 0.70 and _bright_cnt == 0:
                    warn(
                        f"DARK_ONLY_EPISODE: {_dark_cnt}/{len(ordered_shots)} shots sit in dark/night/cave lighting with zero bright day contrast! "
                        "Measured competitor luma=117.5/sat=35.3 vs Film #4 dark luma=76.9/sat=22.5 — open or pay off in bright daylight (or tag `allow_dark` if intentionally horror)."
                    )

            # LOW_CAMERA_ENERGY: catch timid flat az/fov/el sweeps across >=12 shots (competitor motion_diff=9.90 vs Film #4=2.65!)
            if len(ordered_shots) >= 12:
                _mags: list[float] = []
                _timid_cnt = 0
                _checked_cam = 0
                _preset_mag = {
                    "establishing": 52.0, "wide": 69.0, "three_quarter": 40.0, "medium": 57.0,
                    "closeup": 50.0, "face_closeup": 44.0, "reaction_closeup": 42.0, "quote_punch": 33.0,
                    "two_shot": 63.0, "hero": 41.0, "low_angle": 41.0, "sky_jump": 60.0,
                    "high_angle": 76.0, "overhead": 58.0, "birds_eye": 70.0, "crane_dive": 112.0,
                    "dolly_zoom": 64.0, "whip_pan": 62.0, "dolly_focus": 75.0, "spot_distant": 87.0,
                    "macro_wide": 75.0, "macro_spectacle": 92.0, "pull_back": 70.0,
                }
                for _, _csp in ordered_shots:
                    if not isinstance(_csp, dict):
                        continue
                    _craw = _csp.get("raw") if isinstance(_csp.get("raw"), dict) else {}
                    _ctags = _craw.get("tags") or []
                    if "static_cam" in _ctags or "held_beat" in _ctags or _craw.get("cam"):
                        continue
                    _cc = _csp.get("cam") or {}
                    _parts = [p for p in (_cc.get("shots") if isinstance(_cc.get("shots"), list) else [_cc]) if isinstance(p, dict)]
                    if not _parts:
                        continue
                    _checked_cam += 1
                    _best_mag = 0.0
                    for _cp in _parts:
                        _sh_n = str(_cp.get("shot") or "").lower()
                        _az0, _az1 = _cp.get("azimuth"), _cp.get("azimuthTo")
                        _fv0, _fv1 = _cp.get("fov"), _cp.get("fovTo")
                        _el0, _el1 = _cp.get("elevation"), _cp.get("elevationTo")
                        _has_exp_az = isinstance(_az0, (int, float)) and isinstance(_az1, (int, float))
                        _has_exp_fv = isinstance(_fv0, (int, float)) and isinstance(_fv1, (int, float))
                        _has_exp_el = isinstance(_el0, (int, float)) and isinstance(_el1, (int, float))
                        if _has_exp_az or _has_exp_fv or _has_exp_el:
                            _az_d = abs(float(_az1) - float(_az0)) if _has_exp_az else 0.0
                            _el_d = abs(float(_el1) - float(_el0)) if _has_exp_el else 0.0
                            _fv_d = abs(float(_fv1) - float(_fv0)) if _has_exp_fv else 0.0
                            _mag = _az_d + _el_d + 2.0 * _fv_d
                            if str(_cp.get("move") or "") in ("whip", "snap_zoom", "crane"):
                                _mag += 24.0
                        else:
                            _mag = _preset_mag.get(_sh_n, 0.0)
                        _best_mag = max(_best_mag, _mag)
                    if len(_parts) >= 2:
                        _best_mag += 18.0
                    _mags.append(_best_mag)
                    if _best_mag < 28.0:
                        _timid_cnt += 1
                if _checked_cam >= 10:
                    _ms = sorted(_mags)
                    _med_mag = _ms[len(_ms) // 2]
                    if _med_mag < 32.0 or (_timid_cnt / _checked_cam) >= 0.60:
                        fail(
                            f"LOW_CAMERA_ENERGY: median sweep={_med_mag:.1f} (<32) or {_timid_cnt}/{_checked_cam} timid shots (<28; old flat overrides az=18->6/fov=52->46 score only 24)! "
                            "FIX: remove flat `azimuthTo`/`fovTo`/`elevation=` overrides so `crane_dive` (112), `birds_eye` (70), `wide` (69), `whip_pan` (62), and `pull_back` (70) run at full energy!"
                        )

            # NO_ACT_LIGHT_SHIFT: break visual fatigue across >=16 shots with sky/grade/time contrast
            if len(ordered_shots) >= 16:
                _sky_set: set[str] = set()
                _has_grade = False
                _set_sky_map: dict[str, str] = {}
                _sdir_rg = proj / "sets"
                if _sdir_rg.is_dir():
                    for _vf_rg in _sdir_rg.glob("*.voxel.json"):
                        try:
                            _vd_rg = json.loads(_vf_rg.read_text(encoding="utf-8"))
                            _sv = _vd_rg.get("sky")
                            _preset = (_sv.get("preset") if isinstance(_sv, dict) else _sv) or ""
                            _set_sky_map[_vf_rg.stem.replace(".voxel", "")] = str(_preset).lower()
                        except Exception:
                            pass
                for _, _lsp in ordered_shots:
                    if not isinstance(_lsp, dict):
                        continue
                    _lsn = str(_lsp.get("set") or "")
                    _lsky = _set_sky_map.get(_lsn, "")
                    if not _lsky:
                        if "night" in _lsn:
                            _lsky = "night"
                        elif any(k in _lsn for k in ("dusk", "dawn", "sunset", "sunrise")):
                            _lsky = "sunset"
                        elif _lsn:
                            _lsky = "day"
                    if _lsky:
                        _sky_set.add(_lsky)
                    _lraw = _lsp.get("raw") if isinstance(_lsp.get("raw"), dict) else {}
                    if any(bool(_lraw.get(k)) for k in ("flashback", "dream", "storm", "cycle", "veil", "raidSky")):
                        _has_grade = True
                if len(_sky_set) < 2 and not _has_grade:
                    fail(
                        f"NO_ACT_LIGHT_SHIFT: all {len(ordered_shots)} shots stay in one flat lighting preset ({sorted(_sky_set)}) with zero grade/time shifts! "
                        "FIX: switch sky preset for act contrast (day -> night/sunset) OR add `flashback_grade()` / `storm` / `dream` for a visual chapter break."
                    )

                # MISSING_CAUSAL_PIVOTS: prevent flat "and then... and then..." scripts on >=16-cue shorts
                _piv_re = re.compile(r"\b(?:so|but|because|until|except|instead|then|suddenly|still|yet|though|unless|that'?s why)\b", re.I)
                _piv_hits = sum(1 for t in cue_map.values() if _piv_re.search(str(t)))
                if len(cue_map) >= 16 and _piv_hits < 4:
                    fail(
                        f"MISSING_CAUSAL_PIVOTS: only {_piv_hits}/{len(cue_map)} cues pivot causally (SO/BUT/BECAUSE/UNTIL/THEN/INSTEAD)! "
                        "FIX: rewrite flat events into causal turns like the 75k competitor (claim -> SO offer -> BUT half harvest -> THEN plague -> SO reversal)."
                    )

                # NO_DIALOGUE_INTERRUPT: WARN when >=16 shots lack snappy quoted punchlines (keeps quiet visual films like InThisTownExceptMe legal!)
                _quotes = [t for t in cue_map.values() if re.search(r"[\"“][^\"”]{2,48}[\"”]", str(t))]
                if len(_quotes) == 0:
                    warn(
                        f"NO_DIALOGUE_INTERRUPT: {len(ordered_shots)}-shot script has zero quoted character interrupts! "
                        "Competitor 75k hit uses 3 snappy 2-5 word quotes (e.g. \"Three days? For free?\", \"Pay me or I'm leaving.\") paired with `quote_punch`."
                    )
                elif len(_quotes) < 2:
                    warn(
                        f"NO_DIALOGUE_INTERRUPT: only 1 quoted interrupt in {len(ordered_shots)} shots — competitor 75k hit uses 3 snappy 2-5 word quotes to spike retention."
                    )

                # NO_WHIP_OR_TRANSITION_VARIETY: nudge >=16-shot films to include dynamic whip/crane_dive/pull_back transitions
                _has_dyn_tr = False
                for _, _tsp in ordered_shots:
                    if not isinstance(_tsp, dict):
                        continue
                    _traw = _tsp.get("raw") if isinstance(_tsp.get("raw"), dict) else {}
                    if _traw.get("whip"):
                        _has_dyn_tr = True
                        break
                    _tcam = _tsp.get("cam") or {}
                    for _tp in ([_tcam, *(_tcam.get("shots") if isinstance(_tcam.get("shots"), list) else [])]):
                        if isinstance(_tp, dict) and (str(_tp.get("shot") or "") in ("whip_pan", "crane_dive", "pull_back") or _tp.get("move") == "whip" or _tp.get("blur")):
                            _has_dyn_tr = True
                            break
                    if _has_dyn_tr:
                        break
                if not _has_dyn_tr:
                    warn(
                        f"NO_WHIP_OR_TRANSITION_VARIETY: {len(ordered_shots)}-shot film has zero whip_pan/crane_dive/pull_back/raw.whip transitions! "
                        "Add 1-2 dynamic transitions on major act or zone flips to break flat jump cuts."
                    )

                # CONCRETE_NUMBERS_MISSING: nudge specific quantities/stakes like 75k competitor ("day one", "half", "3 days", "1351")
                _num_re = re.compile(r"\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|half|twice|double|first|second|every|only)\b", re.I)
                if len(cue_map) >= 16 and not any(_num_re.search(str(t)) for t in cue_map.values()):
                    warn(
                        "CONCRETE_NUMBERS_MISSING: narration has zero specific numbers or stakes (e.g. 'day one', 'half', 'three days', '1351')! "
                        "Add crisp numbers to boost curiosity and instant comprehension."
                    )

            # HOOK_NO_SUBSHOT_SPLIT: warn if Shot 01 holds >2.1s on a single camera angle
            if len(ordered_shots) >= 12:
                _s0_id, _s0_sp = ordered_shots[0]
                _s0_cam = (_s0_sp.get("cam") or {}) if isinstance(_s0_sp, dict) else {}
                _s0_parts = _s0_cam.get("shots") if isinstance(_s0_cam.get("shots"), list) else []
                _s0_dur = 0.0
                sh_p_hk = proj / "anim" / "shots.json"
                if sh_p_hk.is_file():
                    try:
                        _sh_hk = json.loads(sh_p_hk.read_text(encoding="utf-8"))
                        _fps_hk = float(_sh_hk.get("fps") or 30.0)
                        for _si_hk in (_sh_hk.get("shots") or []):
                            if str(_si_hk.get("id")) == str(_s0_id):
                                _s0_dur = max(0, int(_si_hk.get("b", 0)) - int(_si_hk.get("a", 0)) + 1) / max(1.0, _fps_hk)
                                break
                    except Exception:
                        pass
                if _s0_dur > 2.1 and len(_s0_parts) < 2:
                    warn(
                        f"HOOK_NO_SUBSHOT_SPLIT: Shot {_s0_id} holds one angle for {_s0_dur:.2f}s (>2.1s)! "
                        "Split the opening with `hook_punch_cut()` or 2 `sub_shots` (action paradox + reveal punch) for 75%+ stayed-to-watch."
                    )

            # Topic-specific benchmark warnings (Explainer & ServerLore video audits!)
            _topic_rg = str((_read_json(proj / "anim" / "project.json") or {}).get("topic") or "").lower()
            if _topic_rg == "explainer" and len(ordered_shots) >= 12:
                _has_board = any(
                    bool(((sp.get("raw") or {}).get("texts")) or ((sp.get("raw") or {}).get("blockProps")))
                    for _, sp in ordered_shots if isinstance(sp, dict)
                )
                _num_exp = any(re.search(r"\b(?:\d+|one|two|three|half|double|twice|ten|hundred|thousand)\b", str(t), re.I) for t in cue_map.values())
                if not (_has_board and _num_exp):
                    warn(
                        "EXPLAINER_MISSING_NUMBERS_OR_BOARDS: explainer episode lacks giant price/concept boards (`make_giant_billboard()`) or evolving numbers! "
                        "See topics/explainer/ANALYSIS-BENCHMARK-INFLATION.md (emerald rain + evolving 10->20 boards + command toast)."
                    )
            elif _topic_rg == "server-lore" and len(ordered_shots) >= 12:
                _has_diegetic = any(
                    bool(((sp.get("raw") or {}).get("chatHud")) or ((sp.get("raw") or {}).get("texts")) or ((sp.get("raw") or {}).get("worldMarks")))
                    for _, sp in ordered_shots if isinstance(sp, dict)
                )
                if not _has_diegetic:
                    warn(
                        "SERVER_LORE_MISSING_CHAT_OR_SIGN: server-lore episode has zero `raw.chatHud`, signs, or overhead `chat_bubble()` tags! "
                        "See topics/server-lore/ANALYSIS-BENCHMARKS.md (bright shader day LUMA 123-127 + diegetic chat/sign storytelling)."
                    )

            _n_ord = len(ordered_shots)
            _m0 = int(_n_ord * 0.35)
            _m1 = max(_m0 + 1, int(_n_ord * 0.65))
            _mid_slice = ordered_shots[_m0:_m1]
            _early_sets = {str((sp or {}).get("set") or "") for _, sp in ordered_shots[:max(1, _m0)] if isinstance(sp, dict)}
            _early_actors = {
                aid for _, sp in ordered_shots[:max(1, min(3, _m0))] if isinstance(sp, dict)
                for aid in ((sp.get("figs") or {}).keys())
            }
            _ESC_FX = {"booms", "waves", "fires", "storm", "bolts", "shatter", "shake", "pours", "eyelids", "fadeBlack", "doors", "chests", "items", "bells"}
            _ESC_RE = re.compile(
                r"\b(?:but|then|suddenly|until|ruin\w*|broke|cracked|blew|boom|charged|charging|sprinted|ran|"
                r"pack|swarm|worse|twice|failed|caught|trap|attack\w*|danger|suspicious|accused|forgot|"
                r"stolen|stole|missing|wrong|scream\w*|terrified|panic\w*|storm|flood\w*|fire|burst|shatter\w*|vanish\w*)\b",
                re.I,
            )
            _has_mid_shift = False
            _prev_mid_set = str((ordered_shots[max(0, _m0 - 1)][1] or {}).get("set") or "") if _m0 > 0 else ""
            for _msid, _msp in _mid_slice:
                if not isinstance(_msp, dict):
                    continue
                _mset = str(_msp.get("set") or "")
                _mraw = _msp.get("raw") if isinstance(_msp.get("raw"), dict) else {}
                _mfigs = set((_msp.get("figs") or {}).keys())
                _mcue = str(cue_map.get(str(_msid)) or "")
                if (_mset and (_mset != _prev_mid_set or _mset not in _early_sets)):
                    _has_mid_shift = True
                    break
                if _mfigs - _early_actors:
                    _has_mid_shift = True
                    break
                if any(bool(_mraw.get(k)) for k in _ESC_FX):
                    _has_mid_shift = True
                    break
                if _mcue and _ESC_RE.search(_mcue):
                    _has_mid_shift = True
                    break
                _prev_mid_set = _mset
            if _mid_slice and not _has_mid_shift:
                fail(
                    f"STALE_REBUILD_OR_NO_ESCALATION: midpoint shots {_mid_slice[0][0]}..{_mid_slice[-1][0]} (35-65%) have zero set shift, "
                    "zero new actors, zero escalating FX, and zero conflict/escalation cue! "
                    f"FIX: introduce a bigger obstacle, new threat/zone, or turning-point action inside shots {_mid_slice[0][0]}..{_mid_slice[-1][0]}."
                )

        # 11e. 25k-hit + Film #4 continuous motion & framing gates (fw >= 4, >= 12 shots)
        #   - ACT_DEAD_TAIL_FREEZE: actors finish moving and freeze >20f (0.67s) before the cut
        #   - SINGLE_ACTOR_REAR_ANGLE: over_shoulder/ots_*/follow_rear or |azimuth| > 85 deg on a single actor
        #   - FLAT_WIDE_NAMED_OBJECT: narrator names a focal object while camera holds a bare wide/establishing shot
        #   - STATIC_CAM_NO_DRIFT: camera has zero push/orbit/sub_shot/raw.cam (0/176 static holds in the 3x 25k hits!)
        shot_durs: dict[str, int] = {}
        sh_json_p = proj / "anim" / "shots.json"
        if sh_json_p.is_file():
            for sh_it in (_read_json(sh_json_p).get("shots") or []):
                if isinstance(sh_it, dict) and sh_it.get("id") is not None:
                    try:
                        shot_durs[str(sh_it["id"])] = max(1, int(sh_it["b"]) - int(sh_it["a"]) + 1)
                    except (TypeError, ValueError):
                        pass

        _FOCAL_OBJ_RE = re.compile(
            r"\b(?:fence|poppy|flower|chest|door|sign|bread|seeds?|wheat|well|stall|table|bell|bed|ladder|furnace|"
            r"lantern|cake|key|map|book|bottle|potion|apple|emerald|diamond|crown|board|gate|bridge|glass|cage)\b",
            re.I,
        )
        _SINGLE_REAR_PRESETS = {"over_shoulder", "ots_left", "ots_right", "ots_dialogue", "follow_rear"}
        dead_tail_hits: list[str] = []
        rear_hits: list[str] = []
        flat_wide_hits: list[str] = []
        static_cam_hits: list[str] = []

        for sid, sp in sorted(shots.items()):
            if not isinstance(sp, dict):
                continue
            cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
            raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
            tags = {str(t) for t in (raw.get("tags") or []) if isinstance(t, str)}
            subj = cam.get("subject")
            preset = str(cam.get("shot") or "")
            cue_txt = str(cue_map.get(str(sid)) or "")

            # Static cam check (skip intentional static_cam or raw.cam / sub_shots)
            if "static_cam" not in tags and not raw.get("cam") and not cam.get("shots") and not cam.get("move"):
                az0 = cam.get("azimuth")
                az1 = cam.get("azimuthTo")
                fv0 = cam.get("fov")
                fv1 = cam.get("fovTo")
                sz0 = cam.get("size")
                sz1 = cam.get("sizeTo")
                has_drift = (
                    (az0 is not None and az1 is not None and abs(float(az1) - float(az0)) >= 1.0)
                    or (fv0 is not None and fv1 is not None and abs(float(fv1) - float(fv0)) >= 0.8)
                    or (sz0 is not None and sz1 is not None and sz0 != sz1)
                    or any(cam.get(k) is not None for k in ("elevationTo", "rollTo"))
                )
                if not has_drift:
                    static_cam_hits.append(str(sid))

            # Single-actor rear angle check (unless allow_rear)
            is_single = isinstance(subj, str) and not subj.startswith(("two:", "group:"))
            if is_single and "allow_rear" not in tags and not any(t.startswith("allow_rear") for t in tags):
                az_val = cam.get("azimuth")
                if (isinstance(az_val, (int, float)) and abs(float(az_val)) > 85.0) or (az_val is None and preset in _SINGLE_REAR_PRESETS):
                    rear_hits.append(f"{sid}({preset},az={az_val})")

            # Flat wide shot naming a focal object without sub_shots, raw.cam, or object focus
            if (
                preset in ("wide", "establishing", "macro_wide")
                and cue_txt
                and _FOCAL_OBJ_RE.search(cue_txt)
                and not cam.get("shots")
                and not raw.get("cam")
                and not (isinstance(subj, dict) and "at" in subj)
            ):
                m_obj = _FOCAL_OBJ_RE.search(cue_txt)
                flat_wide_hits.append(f"{sid}({m_obj.group(0).lower()})")

            # Dead tail check: skip held_beat / poof / explicit raw.cam / shots without real numeric durations
            if (
                "held_beat" not in tags
                and not raw.get("fadeBlack")
                and str(sid) in shot_durs
                and shot_durs[str(sid)] >= 45
                and (sp.get("acts") or {})
            ):
                dur_f = shot_durs[str(sid)]
                max_end = 0.0
                for lst in (sp.get("acts") or {}).values():
                    if not isinstance(lst, list):
                        continue
                    for a in lst:
                        if not isinstance(a, dict):
                            continue
                        if str(a.get("kind") or "") in ("expr", "badge", "glowing", "tag"):
                            continue
                        f_a = a.get("f", 0)
                        ln_a = a.get("len", 12)
                        if isinstance(f_a, (int, float)) and isinstance(ln_a, (int, float)):
                            max_end = max(max_end, float(f_a) + float(ln_a))
                for fv in (sp.get("figs") or {}).values():
                    if not isinstance(fv, dict):
                        continue
                    wk = fv.get("walk")
                    if isinstance(wk, dict) and isinstance(wk.get("via"), list) and len(wk["via"]) >= 2:
                        st_w = wk.get("start", 0)
                        sp_w = float(wk.get("speed") or 0.1)
                        if isinstance(st_w, (int, float)) and sp_w > 0:
                            dist_w = 0.0
                            pts = wk["via"]
                            for i in range(1, len(pts)):
                                if _is_v3(pts[i - 1]) and _is_v3(pts[i]):
                                    dist_w += math.dist(pts[i - 1], pts[i])
                            max_end = max(max_end, float(st_w) + dist_w / sp_w)
                    ks = fv.get("keys")
                    if isinstance(ks, list) and ks and isinstance(ks[-1], dict) and isinstance(ks[-1].get("f"), (int, float)):
                        max_end = max(max_end, float(ks[-1]["f"]))
                if dur_f - max_end > 20.0:
                    dead_tail_hits.append(f"{sid}({int(dur_f - max_end)}f)")

        if dead_tail_hits:
            fail(
                f"ACT_DEAD_TAIL_FREEZE: shot(s) {dead_tail_hits[:8]} finish acting/walking >20f (>0.67s) before shot end — characters freeze before every cut! "
                "FIX: add follow-through acts (`nod`/`lookHands`/`sigh`/`headDrop`/`wave`), extend `len`, or lower walk `speed` so motion carries across the cut."
            )
        if rear_hits:
            fail(
                f"SINGLE_ACTOR_REAR_ANGLE: shot(s) {rear_hits[:8]} point at a single actor's BACK! "
                "FIX: use frontal `three_quarter`/`two_shot`/`hero`/`medium` (|azimuth| <= 85°), frame both speakers with `two:a,b`, or tag `allow_rear` only for intentional OTS reveals."
            )
        if flat_wide_hits:
            fail(
                f"FLAT_WIDE_NAMED_OBJECT: shot(s) {flat_wide_hits[:8]} narrate a concrete object inside a bare wide/establishing shot! "
                "FIX: add `sub_shots` cutting to `prop_closeup` (`subject={'at': [x,y,z], 'h': 0.9}`), or frame the object directly so narration matches what fills the phone screen."
            )
        if static_cam_hits and len(static_cam_hits) > len(shots) * 0.2:
            fail(
                f"STATIC_CAM_NO_DRIFT: {len(static_cam_hits)}/{len(shots)} shot(s) {static_cam_hits[:8]} have zero continuous camera drift (0/176 static holds in creeper-parents/enderman-parents/monster-village)! "
                "FIX: add `fov_to`/`azimuth_to` drift, `sub_shots`, or `raw.cam`."
            )

        # 11f. Held-item & sign-prop narration/render parity (fw >= 4)
        #   - HELD_PROP_NOT_RENDERED: props=[{heldBy, item}] missing raw.held[heldBy] (causes invisible poppy in tester/preview!)
        #   - SIGN_UNFRAMED_OR_EMPTY: narration mentions a sign/board without visible text/sign prop or without framing it
        _SIGN_MENTION_RE = re.compile(
            r"\b(?:sign|signboard|chalkboard|notice\s+board|town\s+board|wanted\s+poster|read\s+the\s+board|the\s+board\s+read|flipped\s+(?:the|his|her|my)\s+board)\b",
            re.I,
        )
        missing_held_hits: list[str] = []
        unframed_sign_hits: list[str] = []
        for sid, sp in sorted(shots.items()):
            if not isinstance(sp, dict):
                continue
            raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
            cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
            held_map = raw.get("held") if isinstance(raw.get("held"), dict) else {}
            props_list = sp.get("props") if isinstance(sp.get("props"), list) else []
            for p_it in props_list:
                if not isinstance(p_it, dict):
                    continue
                hb = p_it.get("heldBy")
                it_name = str(p_it.get("item") or "").strip()
                if hb and it_name:
                    seq = held_map.get(hb)
                    ok_held = isinstance(seq, list) and any(
                        isinstance(e, dict) and str(e.get("item") or "").strip() == it_name
                        for e in seq
                    )
                    if not ok_held:
                        missing_held_hits.append(f"{sid}({hb}:{it_name})")

            cue_txt = str(cue_map.get(str(sid)) or "")
            if cue_txt and _SIGN_MENTION_RE.search(cue_txt):
                texts_s = [t for t in (raw.get("texts") or []) if isinstance(t, dict) and str(t.get("text") or "").strip()]
                signs_s = [sg for sg in (raw.get("signs") or []) if isinstance(sg, dict)]
                marks_s = [wm for wm in (raw.get("worldMarks") or []) if isinstance(wm, dict) and str(wm.get("text") or "").strip()]
                sign_pts = [list(t["at"]) for t in texts_s if _is_v3(t.get("at"))] + [
                    list(sg["at"]) for sg in signs_s if _is_v3(sg.get("at"))
                ]
                if not texts_s and not signs_s and not marks_s:
                    unframed_sign_hits.append(f"{sid}(no_sign)")
                elif sign_pts:
                    subj_list = [cam.get("subject")] + [
                        ss.get("subject") for ss in (cam.get("shots") or []) if isinstance(ss, dict)
                    ]
                    framed_sign = False
                    for sj in subj_list:
                        if isinstance(sj, dict) and _is_v3(sj.get("at")):
                            if any(math.dist(sj["at"], pt) <= 2.6 for pt in sign_pts):
                                framed_sign = True
                                break
                        elif isinstance(sj, str) and sj.startswith(("two:", "group:")):
                            ids_s = [x.strip() for x in sj.split(":", 1)[1].split(",") if x.strip()]
                            for aid_s in ids_s:
                                f_s = (sp.get("figs") or {}).get(aid_s)
                                if isinstance(f_s, dict) and any(_min_dist_to_path(_actor_path_pts(f_s), pt) <= 2.4 for pt in sign_pts):
                                    framed_sign = True
                                    break
                            if framed_sign:
                                break
                        elif isinstance(sj, str) and sj in (sp.get("figs") or {}):
                            pts_a = _actor_path_pts(sp["figs"][sj])
                            if any(_min_dist_to_path(pts_a, pt) <= 2.2 for pt in sign_pts):
                                framed_sign = True
                                break
                    if not framed_sign and not raw.get("cam"):
                        unframed_sign_hits.append(f"{sid}(off_frame)")

        if missing_held_hits:
            fail(
                f"HELD_PROP_NOT_RENDERED: shot(s) {missing_held_hits[:8]} list `props=[{{heldBy, item}}]` with NO matching `raw.held[actor]` entry (renders invisible in preview/tester!). "
                "FIX: use `hold_item(actor, item)` inside `props=[...]` or pass `held={{actor: item}}` / `raw={{'held': ...}}`."
            )
        if unframed_sign_hits:
            fail(
                f"SIGN_UNFRAMED_OR_EMPTY: shot(s) {unframed_sign_hits[:8]} narrate a sign/board that is missing text or unframed! "
                "FIX: place `make_sign_board(...)` + `raw.texts=[{{'at': ..., 'text': ..., 'scale': 0.5}}]` AND add a `sub_shot('prop_closeup', {{'at': sign_pos, 'h': 1.2}}, ...)` or point `subject` at the sign."
            )

        # 11g. Cinema quality, anti-phasing, anti-fourth-wall, and strict narration-pixel parity (fw >= 4)
        _SMOKE_RE = re.compile(r"\b(?:black\s+smoke|smoke\s+puff(?:ed|s)?|puff\s+of\s+smoke|ash\s+puff(?:ed|s)?)\b", re.I)
        _FIRE_WORD_RE = re.compile(r"\b(?:through\s+the\s+fire|flames?\s+(?:leaped|rose|roared)|caught\s+fire|roaring\s+furnace)\b", re.I)
        _OFFER_HANDOFF_RE = re.compile(r"\b(?:offered|handed|passed)\s+(?:a|an|the|his|her|my)?\s*(?:\w+\s+){0,2}(?:to|into)\b", re.I)
        _SMALL_MOBS = {"cat", "chicken", "wolf", "dog", "rabbit", "fox", "bat", "bee", "parrot", "silverfish"}

        def _num_f(val: object, default: float = 0.0) -> float:
            if isinstance(val, (int, float)):
                return float(val)
            s = str(val or "").strip().lower()
            if s == "mid":
                return 30.0
            if s == "end":
                return 60.0
            try:
                return float(s)
            except (TypeError, ValueError):
                return default

        def _pos_at_f(fv: dict, f_q: float) -> tuple[float, float] | None:
            wk = fv.get("walk")
            if isinstance(wk, dict) and isinstance(wk.get("via"), list) and len(wk["via"]) >= 2:
                pts = [p for p in wk["via"] if _is_v3(p)]
                if len(pts) >= 2:
                    st_f = _num_f(wk.get("start"), 0.0)
                    spd = max(0.01, _num_f(wk.get("speed"), 0.1))
                    elapsed = max(0.0, f_q - st_f)
                    dist_left = elapsed * spd
                    for i in range(1, len(pts)):
                        seg = math.dist((pts[i - 1][0], pts[i - 1][2]), (pts[i][0], pts[i][2]))
                        if dist_left <= seg or i == len(pts) - 1:
                            t = 1.0 if seg < 1e-4 else min(1.0, dist_left / seg)
                            return (
                                float(pts[i - 1][0]) + (float(pts[i][0]) - float(pts[i - 1][0])) * t,
                                float(pts[i - 1][2]) + (float(pts[i][2]) - float(pts[i - 1][2])) * t,
                            )
                        dist_left -= seg
            ks = fv.get("keys")
            if isinstance(ks, list) and ks:
                valid_ks = [k for k in ks if isinstance(k, dict) and _is_v3(k.get("at"))]
                if valid_ks:
                    if f_q <= _num_f(valid_ks[0].get("f"), 0.0):
                        return (float(valid_ks[0]["at"][0]), float(valid_ks[0]["at"][2]))
                    for i in range(1, len(valid_ks)):
                        f0k = _num_f(valid_ks[i - 1].get("f"), float((i - 1) * 15))
                        f1k = _num_f(valid_ks[i].get("f"), f0k + 15.0)
                        if f_q <= f1k or i == len(valid_ks) - 1:
                            t = 1.0 if f1k <= f0k else max(0.0, min(1.0, (f_q - f0k) / (f1k - f0k)))
                            a0, a1 = valid_ks[i - 1]["at"], valid_ks[i]["at"]
                            return (float(a0[0]) + (float(a1[0]) - float(a0[0])) * t, float(a0[2]) + (float(a1[2]) - float(a0[2])) * t)
            at_p = fv.get("at")
            if _is_v3(at_p):
                return (float(at_p[0]), float(at_p[2]))
            return None

        look_cam_hits: list[str] = []
        moving_shots = 0
        phasing_hits: list[str] = []
        smoke_hits: list[str] = []
        fire_hits: list[str] = []
        offer_hits: list[str] = []
        cast_map = ak.get("cast") if isinstance(ak.get("cast"), dict) else {}

        for sid, sp in sorted(shots.items()):
            if not isinstance(sp, dict):
                continue
            raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
            figs_s = sp.get("figs") if isinstance(sp.get("figs"), dict) else {}
            acts_s = sp.get("acts") if isinstance(sp.get("acts"), dict) else {}
            tags_s = {str(t) for t in (raw.get("tags") or []) if isinstance(t, str)}
            cue_txt = str(cue_map.get(str(sid)) or "")
            dur_s = shot_durs.get(str(sid), 60)

            # Fourth-wall look="cam" audit (skip intentional POV / allow_fourth_wall)
            if not raw.get("pov") and "allow_fourth_wall" not in tags_s:
                if any(
                    isinstance(fv, dict) and str(fv.get("look") or "").lower() in ("cam", "camera")
                    for fv in figs_s.values()
                ):
                    look_cam_hits.append(str(sid))

            # Track whether ANY actor actually translates across frame (blocks standing + panning spam!)
            moved = False
            for fv in figs_s.values():
                if not isinstance(fv, dict):
                    continue
                pts_mv = _actor_path_pts(fv)
                if len(pts_mv) >= 2 and math.dist((pts_mv[0][0], pts_mv[0][2]), (pts_mv[-1][0], pts_mv[-1][2])) >= 0.25:
                    moved = True
                    break
            if moved:
                moving_shots += 1

            # Actor-through-actor phasing check across sampled frames (3D Y-aware so vertically stacked actors never false-positive)
            def _y_of(fv: dict) -> float:
                at_v = fv.get("at")
                if _is_v3(at_v):
                    return float(at_v[1])
                wk_v = fv.get("walk")
                if isinstance(wk_v, dict) and isinstance(wk_v.get("via"), list) and wk_v["via"] and _is_v3(wk_v["via"][0]):
                    return float(wk_v["via"][0][1])
                ks_v = fv.get("keys")
                if isinstance(ks_v, list) and ks_v and isinstance(ks_v[0], dict) and _is_v3(ks_v[0].get("at")):
                    return float(ks_v[0]["at"][1])
                return 0.0

            skip_ov = any(t in tags_s for t in ("allow_overlap", "hug", "carry")) or any(
                isinstance(a, dict) and a.get("kind") in ("ride", "bed", "carry")
                for al in acts_s.values() if isinstance(al, list) for a in al
            )
            if not skip_ov and len(figs_s) >= 2:
                fids_s = sorted(figs_s.keys())
                hit_pair = None
                for fq in range(0, max(1, dur_s), 10):
                    pos_now = {fid: _pos_at_f(figs_s[fid], float(fq)) for fid in fids_s if isinstance(figs_s[fid], dict)}
                    for ia in range(len(fids_s)):
                        pa = pos_now.get(fids_s[ia])
                        if pa is None or (figs_s[fids_s[ia]].get("hidden")):
                            continue
                        ya = _y_of(figs_s[fids_s[ia]])
                        ud_a = bool((cast_map.get(fids_s[ia]) or {}).get("upsideDown"))
                        ya_lo, ya_hi = (ya - 1.80, ya) if ud_a else (ya, ya + 1.80)
                        mob_a = str((cast_map.get(fids_s[ia]) or {}).get("mob") or "").lower()
                        for ib in range(ia + 1, len(fids_s)):
                            pb = pos_now.get(fids_s[ib])
                            if pb is None or (figs_s[fids_s[ib]].get("hidden")):
                                continue
                            yb = _y_of(figs_s[fids_s[ib]])
                            ud_b = bool((cast_map.get(fids_s[ib]) or {}).get("upsideDown"))
                            yb_lo, yb_hi = (yb - 1.80, yb) if ud_b else (yb, yb + 1.80)
                            # Ignore vertical non-overlap (e.g. upside-down ceiling actors or upper floors!)
                            if ya_hi <= yb_lo + 0.05 or yb_hi <= ya_lo + 0.05:
                                continue
                            mob_b = str((cast_map.get(fids_s[ib]) or {}).get("mob") or "").lower()
                            min_sep = 0.40 if (mob_a in _SMALL_MOBS or mob_b in _SMALL_MOBS) else 0.55
                            d_ab = math.dist(pa, pb)
                            if d_ab < min_sep:
                                hit_pair = f"{sid}({fids_s[ia]}<->{fids_s[ib]}@{fq}f={d_ab:.2f}m)"
                                break
                        if hit_pair:
                            break
                    if hit_pair:
                        break
                if hit_pair:
                    phasing_hits.append(hit_pair)

            # Narration-to-pixel smoke / fire / offer-handoff checks
            if cue_txt and _SMOKE_RE.search(cue_txt):
                has_smoke = any(bool(raw.get(k)) for k in ("bursts", "booms", "smoke", "fires", "steam"))
                if not has_smoke:
                    smoke_hits.append(str(sid))

            if cue_txt and _FIRE_WORD_RE.search(cue_txt):
                s_nm = str(sp.get("set") or "")
                has_fire = bool(raw.get("fires"))
                if not has_fire and s_nm:
                    vf_p = proj / "sets" / f"{s_nm}.voxel.json"
                    if vf_p.is_file():
                        vd_f = _read_json(vf_p)
                        has_fire = any(
                            any(k in str(op.get("block") or "") for k in ("fire", "campfire", "furnace", "torch", "lava", "magma"))
                            for op in (vd_f.get("ops") or [])
                        )
                if not has_fire:
                    fire_hits.append(str(sid))

            if cue_txt and _OFFER_HANDOFF_RE.search(cue_txt):
                held_s = raw.get("held") if isinstance(raw.get("held"), dict) else {}
                items_s = raw.get("items") if isinstance(raw.get("items"), list) else []
                has_gain = any(
                    isinstance(seq, list) and any(isinstance(e, dict) and e.get("item") and float(e.get("f") or 0) > 0 for e in seq)
                    for seq in held_s.values()
                )
                has_loss = any(
                    isinstance(seq, list) and any(isinstance(e, dict) and not e.get("item") and float(e.get("f") or 0) > 0 for e in seq)
                    for seq in held_s.values()
                )
                has_custom_handoff = any(
                    isinstance(bp, dict)
                    and "custom_prop" in [str(t).lower() for t in (bp.get("tags") or [])]
                    and isinstance(bp.get("path"), list) and len(bp["path"]) >= 2
                    and isinstance(bp["path"][0].get("at"), list) and isinstance(bp["path"][-1].get("at"), list)
                    and math.dist(
                        [float(v) for v in bp["path"][0]["at"][:3]],
                        [float(v) for v in bp["path"][-1]["at"][:3]],
                    ) >= 0.25
                    for bp in (raw.get("blockProps") or [])
                )
                if not items_s and not (has_gain and has_loss) and not has_custom_handoff:
                    offer_hits.append(str(sid))

        if len(look_cam_hits) > max(2, int(len(shots) * 0.1)):
            fail(
                f"EXCESSIVE_LOOK_CAM: {len(look_cam_hits)}/{len(shots)} shot(s) {look_cam_hits[:8]} stare straight into the camera (`look='cam'`)! "
                "FIX: aim `look` at other actors, props, or doors (tag `allow_fourth_wall` only for intentional POV/hook moments)."
            )
        if len(shots) >= 12 and moving_shots / max(1, len(shots)) < 0.35:
            fail(
                f"STANDING_PAN_SPAM: only {moving_shots}/{len(shots)} shots ({int(100 * moving_shots / len(shots))}%) have actors physically moving (>=0.25m)! "
                "FIX: add walk/run paths, chases, leans, crouches, handoffs, and cut variety instead of stand-and-pan statues."
            )
        if phasing_hits:
            fail(
                f"ACTOR_PHASING: actors clip right through each other in {phasing_hits[:8]}! "
                "FIX: route walk paths around other actors (>=0.55m humanoid, >=0.40m small mobs) or tag intentional `hug`/`carry`/`allow_overlap`."
            )
        if smoke_hits:
            fail(
                f"SMOKE_BURST_MISSING: shot(s) {smoke_hits[:8]} narrate smoke/ash puffing with ZERO `raw.bursts`/`raw.smoke`/`raw.fires`! "
                "FIX: spawn a dark grey/white smoke burst at the furnace/source."
            )
        if fire_hits:
            fail(
                f"FIRE_OR_FLAME_UNANIMATED: shot(s) {fire_hits[:8]} narrate fire/flames/roaring furnace with NO fire/campfire/furnace block or `raw.fires` in the set! "
                "FIX: add a visible furnace/campfire/fire block or `raw.fires`."
            )
        if offer_hits:
            fail(
                f"OFFER_HANDOFF_NO_ARC: shot(s) {offer_hits[:8]} narrate offering/handing/passing something with NO giver->receiver held transition or `raw.items` arc! "
                "FIX: animate the 5-beat handoff (`patChest` -> `reach` -> `raw.items` arc + giver loss / receiver gain)."
            )

        # 11h. Anti-blandness / reference-feel parity (fw >= 4, >= 12 shots)
        #   Measured vs the-player-who-sold-everything-for-a-zombie:
        #     nod_shots=44% (flooded=96%!), side_facing=53% (flooded=95%!), wide=11 + closeup=6 (flooded=0+0!), distinct_acts=30 (flooded=21)
        if len(shots) >= 12:
            from collections import Counter
            nod_shot_cnt = 0
            all_act_kinds: Counter = Counter()
            side_face_cnt = 0
            total_face_cnt = 0
            has_wide_shot = False
            has_close_shot = False
            raw_cam_cnt = 0
            for sid, sp in sorted(shots.items()):
                if not isinstance(sp, dict):
                    continue
                cam = sp.get("cam") if isinstance(sp.get("cam"), dict) else {}
                raw = sp.get("raw") if isinstance(sp.get("raw"), dict) else {}
                if raw.get("cam"):
                    raw_cam_cnt += 1
                sh_names = [str(cam.get("shot") or "")] + [
                    str(ss.get("shot") or "") for ss in (cam.get("shots") or []) if isinstance(ss, dict)
                ]
                if any(sn in ("wide", "establishing", "high_angle", "macro_wide", "overhead") for sn in sh_names):
                    has_wide_shot = True
                if any(sn in ("closeup", "face_closeup", "reaction_closeup", "prop_closeup", "ecu_eye") for sn in sh_names):
                    has_close_shot = True
                shot_has_nod = False
                for al in (sp.get("acts") or {}).values():
                    if not isinstance(al, list):
                        continue
                    for a in al:
                        if not isinstance(a, dict):
                            continue
                        ak_nm = str(a.get("kind") or "")
                        if not ak_nm or ak_nm in ("tag", "expr", "badge", "pose"):
                            continue
                        all_act_kinds[ak_nm] += 1
                        if ak_nm == "nod":
                            shot_has_nod = True
                if shot_has_nod:
                    nod_shot_cnt += 1
                for fv in (sp.get("figs") or {}).values():
                    if not isinstance(fv, dict) or fv.get("walk"):
                        continue
                    fc = fv.get("facing")
                    if isinstance(fc, (int, float)):
                        total_face_cnt += 1
                        nf = abs(_norm_yaw_deg(fc))
                        if 45.0 <= nf <= 135.0:
                            side_face_cnt += 1
            total_active_acts = sum(all_act_kinds.values())
            nod_ratio = all_act_kinds["nod"] / max(1, total_active_acts)
            if nod_shot_cnt > len(shots) * 0.55 or (total_active_acts >= 12 and nod_ratio > 0.22):
                fail(
                    f"NOD_SPAM: `nod` appears in {nod_shot_cnt}/{len(shots)} shots ({int(100 * nod_ratio)}% of acts; zombie ref = 44% shots / ~12% acts)! "
                    "FIX: stop spamming head bobbing up-and-down — vary physical acting (`sigh`, `headDrop`, `shrug`, `hipsHands`, `lookHands`, `lookUp`, `wipeBrow`, `armsCrossed`, `lean`, `point`, `doubleTake`)."
                )
            if total_face_cnt >= 10 and (side_face_cnt / total_face_cnt) > 0.68:
                fail(
                    f"SIDE_PROFILE_SPAM: {side_face_cnt}/{total_face_cnt} ({int(100 * side_face_cnt / total_face_cnt)}%) stationary actors face sideways (45..135 deg; zombie ref = 53%)! "
                    "FIX: stage conversations diagonally in 3/4 depth (facing ±15..40 deg) instead of flat left-right lines."
                )
            if raw_cam_cnt < len(shots) * 0.5 and (not has_wide_shot or not has_close_shot):
                fail(
                    f"FLAT_CAMERA_RANGE: shot mix lacks depth contrast (has_wide={has_wide_shot}, has_closeup={has_close_shot}; zombie ref has 11 wide + 6 closeup!). "
                    "FIX: mix establishing/wide/high_angle shots with punchy closeup/face_closeup/prop_closeup beats."
                )
            if total_active_acts >= 20 and len(all_act_kinds) < 10:
                fail(
                    f"ACT_MONOTONY: only {len(all_act_kinds)} distinct act kinds across {len(shots)} shots (zombie ref = 30!) — {all_act_kinds.most_common(6)}. "
                    "FIX: diversify acting beyond nod/wave/bounce."
                )
            # 11i. Zombie-ref baseline quality locks: real living camera motion (no dead [p0,p0] or cloned shot poses!),
            #      real facial expression density (zombie ref=2.55/shot, cake=0.56!), and kill lookUp spam (cake=27%, zombie=3%!).
            _expr_total = 0
            _frozen_cam_segs = 0
            _total_cam_segs = 0
            _cam_pose_sigs: dict[tuple, list[str]] = {}
            for _sid, _sp in sorted(shots.items()):
                if not isinstance(_sp, dict):
                    continue
                _rw = _sp.get("raw") if isinstance(_sp.get("raw"), dict) else {}
                _cm = _sp.get("cam") if isinstance(_sp.get("cam"), dict) else {}
                for _al in (_sp.get("acts") or {}).values():
                    if isinstance(_al, list):
                        _expr_total += sum(1 for _a in _al if isinstance(_a, dict) and _a.get("kind") == "expr")
                _rc = _rw.get("cam")
                if isinstance(_rc, list) and len(_rc) >= 2 and not _cm.get("static_cam") and _cm.get("move") != "hold":
                    _k_pairs = []
                    for _a, _b in zip(_rc, _rc[1:]):
                        if not isinstance(_a, dict) or not isinstance(_b, dict):
                            continue
                        if _b.get("cut"):
                            continue
                        _af_v, _bf_v = _a.get("f"), _b.get("f")
                        if not isinstance(_af_v, (int, float)) or not isinstance(_bf_v, (int, float)):
                            continue
                        _df = float(_bf_v) - float(_af_v)
                        if _df < 24:
                            continue
                        _pa, _pb = _a.get("pos") or [0, 0, 0], _b.get("pos") or [0, 0, 0]
                        _la, _lb = _a.get("look") or [0, 0, 0], _b.get("look") or [0, 0, 0]
                        _fa, _fb = float(_a.get("fov") or 46.0), float(_b.get("fov") or 46.0)
                        _dp = math.dist(_pa, _pb) if (len(_pa) >= 3 and len(_pb) >= 3) else 0.0
                        _dl = math.dist(_la, _lb) if (len(_la) >= 3 and len(_lb) >= 3) else 0.0
                        _total_cam_segs += 1
                        if _dp < 0.08 and _dl < 0.08 and abs(_fb - _fa) < 1.2:
                            _frozen_cam_segs += 1
                    _p0, _p1 = _rc[0].get("pos"), _rc[-1].get("pos")
                    if isinstance(_p0, list) and len(_p0) >= 3 and isinstance(_p1, list) and len(_p1) >= 3:
                        _sig = (
                            _ZONE_SUFFIX_RE.sub("", str(_sp.get("set") or "")),
                            round(float(_p0[0]), 1), round(float(_p0[1]), 1), round(float(_p0[2]), 1),
                            round(float(_p1[0]), 1), round(float(_p1[1]), 1), round(float(_p1[2]), 1),
                        )
                        _cam_pose_sigs.setdefault(_sig, []).append(str(_sid))
            if _total_cam_segs >= 6 and (_frozen_cam_segs / _total_cam_segs) >= 0.30:
                fail(
                    f"BAKED_CAM_FROZEN: {_frozen_cam_segs}/{_total_cam_segs} raw.cam spans sit completely still (<0.08m & <1.2° FOV over >=24f)! "
                    "FIX: rotate varied living camera techniques (push-in, pull-back, tilt-up/drop, diag drift, snap_zoom, whip) via cam_bake.py — ban repetitive camera holds, not motion!"
                )
            _cloned_cam_shots = [sids_c for sids_c in _cam_pose_sigs.values() if len(sids_c) >= 2]
            if len(_cloned_cam_shots) >= 2:
                fail(
                    f"BAKED_CAM_REPETITIVE: {len(_cloned_cam_shots)} camera setup(s) copy-paste exact identical pos0->pos1 across shots {_cloned_cam_shots[:4]}! "
                    "FIX: vary angle, height, lens, and move archetype on every repeated beat so shots never look recycled."
                )
            if topic != "simulation" and _expr_total < len(shots) * 0.85:
                fail(
                    f"EXPR_DENSITY_LOW: only {_expr_total} `expr` face cues across {len(shots)} shots ({_expr_total / max(1, len(shots)):.2f}/shot; zombie ref = 2.55/shot!). "
                    "FIX: key motivated facial expressions (`happy`/`worried`/`sad`/`shock`/`angry`/`happy_tears`) on every story beat."
                )
            if total_active_acts >= 20 and all_act_kinds["lookUp"] / total_active_acts > 0.22:
                fail(
                    f"LOOKUP_SPAM: `lookUp` accounts for {all_act_kinds['lookUp']}/{total_active_acts} ({int(100 * all_act_kinds['lookUp'] / total_active_acts)}%) of acts (zombie ref = 3%!). "
                    "FIX: reserve `lookUp` for actual sky/overhead beats — diversify with `point`, `reach`, `sigh`, `headDrop`, `shrug`, `hipsHands`, `lookHands`, `armsCrossed`, `lean`."
                )
            if topic in ("in-this-town", "server-lore") and len(shots) >= 16:
                _int_keys = ("held", "items", "bursts", "booms", "doors", "chests", "bells", "worldMarks", "flashback", "eyelids", "mudTints")
                _int_cnt = sum(
                    1 for _sp in shots.values()
                    if isinstance(_sp, dict) and isinstance(_sp.get("raw"), dict)
                    and (
                        any(_sp["raw"].get(k) for k in _int_keys)
                        or any(
                            isinstance(_bp, dict) and "custom_prop" in [str(_t).lower() for _t in (_bp.get("tags") or [])]
                            for _bp in (_sp["raw"].get("blockProps") or [])
                        )
                    )
                )
                if _int_cnt < len(shots) * 0.25:
                    fail(
                        f"LOW_INTERACTIVE_PROPS: only {_int_cnt}/{len(shots)} shots ({int(100 * _int_cnt / len(shots))}%) show interactive props/FX (`held`/`items`/`bursts`/`booms`/`doors`/`chests`/`bells`/`worldMarks`/`flashback`/`eyelids`; zombie ref = 76%!). "
                        "FIX: stop leaving characters standing next to static blocks — animate real pickups, handoffs, held props, doors, chests, bursts, and visual consequences."
                    )

        # 11j. Storytelling honesty locks: camera monotony, filler acting, static blocking, recycled set layouts.
        if len(shots) >= 12:
            from collections import Counter as _Counter
            _filler_pool = {"sigh", "lookHands", "hipsHands", "shrug", "patChest", "armsCrossed", "lean", "headDrop", "wipeBrow"}
            _passive_acts = {"expr", "badge", "glowing", "tag"}
            _filler_only_actors = 0
            _acting_actors = 0
            _all_filler_shots = 0
            _shots_with_acts = 0
            _raw_cam_kinds: list[str] = []
            _raw_cam_sigs: list[tuple] = []
            _pair_sides: dict[tuple[str, str], list[int]] = {}
            _used_sets: set[str] = set()
            for _sid2, _sp2 in sorted(shots.items()):
                if not isinstance(_sp2, dict):
                    continue
                _set_nm = str(_sp2.get("set") or "")
                if _set_nm:
                    _used_sets.add(_set_nm)
                _acts2 = _sp2.get("acts") if isinstance(_sp2.get("acts"), dict) else {}
                _shot_filler_only = 0
                _shot_nonpassive_acts = 0
                _shot_acting_actors = 0
                for _aid2, _al2 in _acts2.items():
                    if not isinstance(_al2, list):
                        continue
                    _kinds2 = [str(_a2.get("kind") or "") for _a2 in _al2 if isinstance(_a2, dict) and str(_a2.get("kind") or "") not in _passive_acts]
                    if not _kinds2:
                        continue
                    _shot_acting_actors += 1
                    _shot_nonpassive_acts += len(_kinds2)
                    _acting_actors += 1
                    if all(_k2 in _filler_pool for _k2 in _kinds2):
                        _filler_only_actors += 1
                        _shot_filler_only += 1
                if _shot_acting_actors > 0:
                    _shots_with_acts += 1
                    if _shot_filler_only == _shot_acting_actors:
                        _all_filler_shots += 1
                # camera archetype classification from raw.cam first -> last
                _rw2 = _sp2.get("raw") if isinstance(_sp2.get("raw"), dict) else {}
                _rc2 = _rw2.get("cam")
                if isinstance(_rc2, list) and len(_rc2) >= 2:
                    _segs2: list[list[dict]] = []
                    _cur2: list[dict] = []
                    for _c2 in _rc2:
                        if not isinstance(_c2, dict):
                            continue
                        if _c2.get("cut"):
                            if len(_cur2) >= 2:
                                _segs2.append(_cur2)
                            _cur2 = []
                        else:
                            _cur2.append(_c2)
                    if len(_cur2) >= 2:
                        _segs2.append(_cur2)
                    _motion_units = [(seg[0], seg[-1]) for seg in _segs2] or ([(_rc2[0], _rc2[-1])] if all(isinstance(c, dict) for c in (_rc2[0], _rc2[-1])) else [])
                    for _c0, _c1 in _motion_units:
                        _p0c, _p1c = _c0.get("pos"), _c1.get("pos")
                        _l0c, _l1c = _c0.get("look"), _c1.get("look")
                        _f0c, _f1c = float(_c0.get("fov") or 46.0), float(_c1.get("fov") or 46.0)
                        _dfc = _f1c - _f0c
                        _dpc = math.dist(_p0c, _p1c) if (_is_v3(_p0c) and _is_v3(_p1c)) else 0.0
                        _dlc = math.dist(_l0c, _l1c) if (_is_v3(_l0c) and _is_v3(_l1c)) else 0.0
                        _dly = (float(_l1c[1]) - float(_l0c[1])) if (_is_v3(_l0c) and _is_v3(_l1c)) else 0.0
                        _dlx = math.hypot(float(_l1c[0]) - float(_l0c[0]), float(_l1c[2]) - float(_l0c[2])) if (_is_v3(_l0c) and _is_v3(_l1c)) else 0.0
                        _dpyc = (float(_p1c[1]) - float(_p0c[1])) if (_is_v3(_p0c) and _is_v3(_p1c)) else 0.0
                        _dpxzc = math.hypot(float(_p1c[0]) - float(_p0c[0]), float(_p1c[2]) - float(_p0c[2])) if (_is_v3(_p0c) and _is_v3(_p1c)) else 0.0
                        if abs(_dfc) >= 3.0 and _dpc < 2.5 and _dlc < max(0.9, min(1.2, _dpc * 0.9)):
                            # Optical push/pull: lens change dominates AND the camera
                            # itself barely travels. A >=2.5m dolly is a physical move
                            # (truck/orbit/crane below), not a zoom — classifying a 6.9m
                            # travel as "push" flooded CAM_MOTION_MONOTONY with pushes.
                            _ck = "push" if _dfc < 0 else "pull"
                        elif abs(_dpyc) >= 1.2 and _dpxzc >= 1.0:
                            _ck = "crane_up" if _dpyc > 0 else "crane_down"
                        elif _dpxzc >= 1.5 and _dlc >= 0.8:
                            _ck = "orbit"
                        elif _dpxzc >= 1.5:
                            _ck = "truck"
                        elif abs(_dly) >= 0.35 * _dlc and abs(_dly) >= 0.25 and abs(_dly) >= _dlx * 0.9:
                            _ck = "tilt_up" if _dly > 0 else "tilt_down"
                        elif _dlx > 0.35 and abs(_dly) < _dlx * 1.2:
                            _ck = "orbit" if (_dpc > 0.8 and _dlc > 0.8) else "pan"
                        elif _dpc >= 0.8:
                            _ck = "truck"
                        else:
                            _ck = "push" if _dfc <= 0 else "pull"
                        _f_span = 0.0
                        if isinstance(_c0.get("f"), (int, float)) and isinstance(_c1.get("f"), (int, float)):
                            _f_span = float(_c1["f"]) - float(_c0["f"])
                        _raw_cam_kinds.append(_ck)
                        _raw_cam_sigs.append((
                            _ck,
                            str(_c1.get("ease") or _c0.get("ease") or ""),
                            int(round(_f_span / 30.0)),
                            int(round(abs(_dfc) / 3.0)),
                        ))
                # blocking left/right sides for co-appearing actor pairs
                _figs2 = _sp2.get("figs") if isinstance(_sp2.get("figs"), dict) else {}
                _xpos: dict[str, float] = {}
                for _fid2, _fv2 in _figs2.items():
                    if not isinstance(_fv2, dict):
                        continue
                    _pt2 = None
                    _wk2 = _fv2.get("walk")
                    if isinstance(_wk2, dict) and isinstance(_wk2.get("via"), list) and _wk2["via"]:
                        _pt2 = _wk2["via"][0]
                    if not _is_v3(_pt2):
                        _ks2 = _fv2.get("keys")
                        if isinstance(_ks2, list) and _ks2 and isinstance(_ks2[0], dict) and _is_v3(_ks2[0].get("at")):
                            _pt2 = _ks2[0]["at"]
                    if not _is_v3(_pt2):
                        _pt2 = _fv2.get("at")
                    if _is_v3(_pt2):
                        _xpos[_fid2] = float(_pt2[0])
                _fids2 = sorted(_xpos.keys())
                for _ia2 in range(len(_fids2)):
                    for _ib2 in range(_ia2 + 1, len(_fids2)):
                        _da2 = _xpos[_fids2[_ia2]] - _xpos[_fids2[_ib2]]
                        if abs(_da2) >= 0.3:
                            _pair_sides.setdefault((_fids2[_ia2], _fids2[_ib2]), []).append(1 if _da2 > 0 else -1)

            # CAM_MOTION_MONOTONY
            if len(_raw_cam_kinds) >= 8 and len(_raw_cam_kinds) >= len(shots) * 0.6:
                _kcount = _Counter(_raw_cam_kinds)
                _top_kind, _top_kind_n = _kcount.most_common(1)[0]
                _top_kind_share = _top_kind_n / len(_raw_cam_kinds)
                _scount = _Counter(_raw_cam_sigs)
                _top_sig, _top_sig_n = _scount.most_common(1)[0]
                _top_sig_share = _top_sig_n / len(_raw_cam_sigs)
                if _top_kind_share > 0.75 or (_top_sig_share > 0.50 and _top_sig_n >= 4):
                    fail(
                        f"CAM_MOTION_MONOTONY: {_top_kind_n}/{len(_raw_cam_kinds)} raw.cam shots ({int(100 * _top_kind_share)}%) use the same camera move '{_top_kind}', "
                        f"and top shot signature repeats {_top_sig_n}x ({int(100 * _top_sig_share)}%)! "
                        "FIX: rotate genuinely different camera archetypes (push, pull, tilt_up/down, pan, orbit, truck, whip) with different lens/ease/length."
                    )

            # FILLER_ACTING
            _filler_actor_share = _filler_only_actors / max(1, _acting_actors)
            _all_filler_share = _all_filler_shots / max(1, _shots_with_acts)
            if _acting_actors >= 8 and (
                (_filler_actor_share >= 0.15 and _all_filler_shots >= 4)
                or _all_filler_share >= 0.25
            ):
                fail(
                    f"FILLER_ACTING: {_filler_only_actors}/{_acting_actors} ({int(100 * _filler_actor_share)}%) actors only do generic filler "
                    f"(`sigh/lookHands/hipsHands/shrug/...`) and {_all_filler_shots}/{_shots_with_acts} shots ({int(100 * _all_filler_share)}%) contain ONLY filler! "
                    "FIX: every shot needs a motivated story-specific body action (reach, lift, open, handoff, kneel, argue, chase, comfort) tied to the narration line."
                )

            # STATIC_BLOCKING
            _dom_pairs: list[str] = []
            for (_pa, _pb), _sides in sorted(_pair_sides.items()):
                if len(_sides) < 6:
                    continue
                _pos = sum(1 for _s in _sides if _s > 0)
                _dom = max(_pos, len(_sides) - _pos) / len(_sides)
                if _dom >= 0.90:
                    _dom_pairs.append(f"{_pa}<->{_pb}({int(round(_dom * 100))}% same side,{len(_sides)} shots)")
            if _dom_pairs and len(shots) >= 16:
                fail(
                    f"STATIC_BLOCKING: actor pair(s) {_dom_pairs[:6]} NEVER swap left/right across the film — every cut is the same flat staging! "
                    "FIX: flip screen positions/over-the-shoulder sides between shots and stage diagonal 3/4 depth instead of two statues on one line."
                )

            # SET_LAYOUT_REUSE: translation-normalized voxel layouts of distinct story zones must not be clones
            _zone_sets: dict[str, str] = {}
            for _sn2 in sorted(_used_sets):
                _bz2 = base_zone_name(_sn2)
                if _bz2 and _bz2 not in _zone_sets:
                    _zone_sets[_bz2] = _sn2
            if len(_zone_sets) >= 3 and len(shots) >= 12:
                _layouts: dict[str, set[tuple[int, int, int]]] = {}
                for _bz2, _sn2 in _zone_sets.items():
                    _vp2 = proj / "sets" / f"{_sn2}.voxel.json"
                    if not _vp2.is_file():
                        continue
                    _g2 = _raw_voxel_grid(_vp2)
                    if not _g2:
                        continue
                    _mnx = min(p[0] for p in _g2)
                    _mny = min(p[1] for p in _g2)
                    _mnz = min(p[2] for p in _g2)
                    # occupancy + material signature at translation-normalized coords
                    _layouts[_bz2] = {(p[0] - _mnx, p[1] - _mny, p[2] - _mnz, v) for p, v in _g2.items() if v not in ("air", "cave_air", "void_air")}
                _cloned_zones: list[str] = []
                _znames = sorted(_layouts.keys())
                for _i2 in range(len(_znames)):
                    for _j2 in range(_i2 + 1, len(_znames)):
                        _ga, _gb = _layouts[_znames[_i2]], _layouts[_znames[_j2]]
                        if not _ga or not _gb:
                            continue
                        _jac = len(_ga & _gb) / len(_ga | _gb)
                        if _jac >= 0.70:
                            _cloned_zones.append(f"{_znames[_i2]}~{_znames[_j2]}={_jac:.2f}")
                if _cloned_zones:
                    fail(
                        f"SET_LAYOUT_REUSE: distinct story zones reuse the same translated block layout: {_cloned_zones[:5]}! "
                        "FIX: each location needs its own real footprint/ground extent/buildings/roads/trees/props so cuts between zones read as different places, not copy-paste sets."
                    )

        # ------------------------------------------------------------------ 12. Common-Sense Physics, Grounding & Literal Event Locks
        # Single source of truth in scripts/common_sense.py (shared with safecraft.py, preflight.py & tester.py!).
        if len(shots) >= 8:
            import common_sense as _cs
            _cs_fails, _cs_warns = _cs.check_common_sense(proj, ak=ak, cues=cue_map, include_world_bounds=False)
            fails.extend(_cs_fails)
            warns.extend(_cs_warns)

    return list(dict.fromkeys(fails)), list(dict.fromkeys(warns))


def format_reference_banner(slug: str) -> str:
    """Short Step-0 banner printed by new_short.py and beatkit.py new."""
    return (
        f"STEP 0 — STUDY REFERENCES FIRST (enforced by scripts/reference_gate.py!):\n"
        f"  * Run: python3 scripts/reference_gate.py --digest   (compact 6-reference floor — fits 200k ctx!)\n"
        f"  * Open >= 2 folders in topics/in-this-town/reference/ (cite real files/metrics in PLAN.md §2!)\n"
        f"  * NEVER clone reference titles/hooks/CTAs/plots (anti-clone check fails copies!)\n"
        f"  * Fill projects/{slug}/PLAN.md §§1-5 honestly BEFORE editing story.py / narration.md\n"
        f"  * Prefer `story.py` (beatkit.py) unless custom sets/mechanics need safecraft.py!"
    )


if __name__ == "__main__":
    import sys

    if "--digest" in sys.argv[1:]:
        rest = [a for a in sys.argv[1:] if a != "--digest" and not a.startswith("-")]
        print(build_reference_digest(only_folder=rest[0] if rest else None))
        raise SystemExit(0)

    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    strict = "--strict" in sys.argv[1:]
    req_real = "--require-real-shots" in sys.argv[1:]
    if not args:
        raise SystemExit("Usage: python3 scripts/reference_gate.py <slug> [--strict] [--require-real-shots] | --digest [folder]")
    proj_path = ROOT / "projects" / args[0]
    if not proj_path.is_dir():
        raise SystemExit(f"Unknown project: {proj_path}")
    f_out, w_out = check_reference_compliance(proj_path, strict_flag=strict, require_real_shots=req_real)
    for w in w_out:
        print(w)
    for f in f_out:
        print(f, file=sys.stderr)
    print(f"reference_gate: {proj_path.name}: {len(f_out)} FAIL, {len(w_out)} WARN")
    raise SystemExit(1 if f_out else 0)
