#!/usr/bin/env python3
"""
preflight.py — Fast (<0.5s) schema, asset, narration, sound, and React FX guard.
Catches hallucinated props, floor-box Cracks crashes, invalid acts, multipart blocks,
sad-music looping, duration overflows, and missing assets BEFORE rendering or CI.

Usage:
  python3 scripts/preflight.py                  # check all projects under projects/
  python3 scripts/preflight.py <slug-or-CompId>
"""
from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import director_contract as dc  # noqa: E402  (the DIRECTOR-CONTRACT tunables + shared helpers)
import reference_gate  # noqa: E402  (6-reference baseline + PLAN.md + anti-slop gate)
from safecraft import CANONICAL_ACTS  # noqa: E402  (the act vocabulary's single source of truth)


def _shot_sort_key(sid: str) -> tuple[int, str]:
    m = re.fullmatch(r"(\d+)([A-Za-z_]*)", str(sid).strip())
    return (int(m.group(1)), m.group(2) or "") if m else (10**9, str(sid))

VALID_ACTS = {
    "tap", "wave", "talk", "point", "headDrop", "nod", "doubleTake", "shrug", "lift", "reach", "pose",
    "punch", "place", "knock", "press", "idea", "frame", "hipsHands", "armsCrossed", "headGrab", "panicJump",
    "wipeBrow", "brushShoulder", "thumbsUp", "lookCam", "sit", "sigh", "fallBack", "golemSmash", "hit", "bump", "giveUp",
    "spawn", "hurt", "poof", "glowing", "tag", "captain", "phase", "aim", "charge", "fire", "swing", "cast",
    "cross", "bite", "stun", "roar", "hold", "drink", "block", "clank", "bell", "totem", "throw", "bed",
    "sitUp", "jumpOut", "wool", "curl", "kick", "wriggle", "fists", "sneeze", "scream", "armsUp", "carry",
    "careTap", "stomp", "tumble", "peek", "mine", "windup", "rise", "windmill", "fall", "tuck", "lean",
    "snap", "far", "ghost", "strobe", "flap", "wings", "peck", "peckLunge", "land", "patChest", "lookHands",
    "footTest", "shuffle", "twitch", "pump", "palms", "bounce", "sitTap", "lookUp", "fist", "attack",
    "fpDown", "drag", "climb", "scramble", "hang", "balance", "crouchRun", "backWalk", "kneel", "sniff",
    "brushSand", "ride", "charged", "swordUp", "potion", "potionThrow", "present", "headShake",
    "handsBehindBack", "expr", "crouch", "badge", "trip", "duck",
}
# The act vocabulary has exactly ONE home: safecraft.CANONICAL_ACTS (the builder is what actually
# refuses to build). Keeping a second hand-maintained copy here let a builder pass preflight and then
# die inside ShotBuilder — e.g. 'laugh' and 'shove' were accepted here for months but are not acts.
# So: extend above ONLY after adding the kind to safecraft.CANONICAL_ACTS.
VALID_ACTS |= CANONICAL_ACTS

BANNED_SET_BLOCKS = {"iron_bars", "oak_fence", "spruce_fence", "birch_fence", "bell"}
VALID_SHADERS = {"default", "explainer-clean", "server-shaders", "server-shaders-night", "server-shaders-sunset"}
WALL_FACES = {"-z", "+z", "-x", "+x"}

AI_SLOP_WORDS_RE = re.compile(
    r"\b(?:delve|tapestry|testament|realm|beacon|symphony|embark|resonate|vibrant|bustling|pivotal|unprecedented|furthermore|moreover|additionally|basking)\b"
)
AI_SLOP_PHRASES_RE = re.compile(
    r"\b(?:here'?s the (?:thing|kicker|catch)|not just [^.,!?]+ but\b|it (?:wasn't|isn't) (?:just|about) [^.,!?]+,? it (?:was|is)\b|what if i told you|have you ever wondered|in this video|let'?s break it down|little did (?:i|he|she|they|we) know|obsidian darkness|golden rays|shattered core|silent resolve)\b"
)
HOOK_FILLER_START_RE = re.compile(
    r"^(?:hey guys|hello everyone|welcome back|so today|let me tell you|imagine a world|in this video|today we|let'?s talk about|let'?s explore|have you ever wondered|what if i told you|did you know|for centuries|throughout history|many people think|meet [A-Z]?[a-z]+|this is (?:a |the )?(?:video|story) about|on a normal day|once upon a time)\b"
)
DOC_TRANSITION_RE = re.compile(
    r"\b(?:for example|in other words|as a result|this means that|historically|research shows|studies show|scientists discovered|in summary|to summarize|in conclusion)\b"
)
NEGATION_LOOKBACK_RE = re.compile(
    r"\b(?:nobody|never|didn't|did not|couldn't|could not|wouldn't|would not|don't|do not|can't|cannot|without|instead of|forgot|missing|lost)\b[^.!?]{0,24}$"
)
ACTION_ITEM_VERBS_RE = re.compile(
    r"\b(?:picked up|grabbed|packed|slipped on|put on|wore|handed|gave(?!\s+(?:a\s+)?thumbs\s+up\b|\s+up\b)|tossed|threw|dropped)\b"
)
ACTION_WALK_VERBS_RE = re.compile(
    r"\b(?:walked|ran|sprinted|chased|crept|strolled)\b"
)
ACTION_CROUCH_VERBS_RE = re.compile(
    r"\b(?:crouched|sneaked|knelt)\b"
)
ACTION_DOOR_VERBS_RE = re.compile(
    r"\b(?:open(?:ed|ing)?|slamm?(?:ed|ing)?|clos(?:ed?|ing)|kick(?:ed|ing)?|shov(?:ed?|ing)|bang(?:ed|ing)?|"
    r"forced|shut(?:ting)?|unlock(?:ed|ing)?|lock(?:ed|ing)?|knock(?:ed|ing)? on|burst(?:ing)? through|ran through)\s+"
    r"(?:(?:open|in|shut)\s+)?(?:the |a |an |my |his |her |their |our )?"
    r"(?:(?:front|back|side|post|oak|wooden|iron|red|main|own)\s+){0,2}doors?\b"
    r"|\b(?:front|back|side|post|oak|wooden|iron|red|main|own)?\s*doors?\s+"
    r"(?:slammed|flew\s+open|swung\s+open|creaked|banged|shut)\b"
)
ACTION_CHEST_VERBS_RE = re.compile(
    r"\b(?:opened|unlocked|checked)\s+(?:the |a |his |her |their )?chest\b"
)
# DIRECTOR-CONTRACT law 1: the frame shows the words. Anything the voice says was, was taken, or
# was put somewhere must be animated — not asserted. These extend the older pickup/grab list.
# A "step" is a measuring beat, not a theft: "I took one step into the sun" is locomotion, and the
# locomotion guards (walk/keys) already prove it. See STEP_PHRASE_RE below.
STEP_PHRASE_RE = re.compile(r"\b(?:one|a|two|three|another|first|last|small|single|half)\s+(?:\w+\s+)?steps?\b")
ACTION_TAKE_VERBS_RE = re.compile(
    r"\b(?:stole|steals|stealing|took|takes|taking|swiped|snatched|nabbed|pinched|borrowed|"
    r"stashed|hid|hides|hiding|vanished|disappeared|wrapped|tied|carried|fetched|collected|counted|filled|poured|"
    r"set|placed|propped|leaned|hammered|nailed|dug|planted|sowed|built|repaired|fixed|"
    r"unlocked|locked|pushed|pulled|kicked|nudged|tossed|passed|handed)\b"
)
# DIRECTOR-CONTRACT law 12: emotion is a body. A line that names a feeling must carry an `expr`
# (or a body act) on the actor that feels it.
EMOTION_WORDS_RE = re.compile(
    r"\b(?:sad|cried|crying|tears|scared|afraid|terrified|furious|angry|laughed|laughing|"
    r"smiled|smiling|proud|ashamed|embarrassed|nervous|worried|hurt|heartbroken|happy|"
    r"relieved|shaking|trembled|trembling|froze|frozen)\b"
)
# A line about a place or object must not stay locked on a face talking. Shot card subjects that
# literally equal a person id while the cue names a thing are checked below.
PLACE_FOCUS_HINT_RE = re.compile(r"\b(?:forest|trees|village|square|gate|mine|cave|mountain|street|road|bridge|river|field|farm)\b")


def _words_overlap(a: set[str], b: set[str]) -> bool:
    return bool(a & b)


def _load_sound_vocab() -> tuple[set[str], set[str], set[str]]:
    sp = ROOT / "scripts" / "sound.py"
    if not sp.is_file():
        return set(), set(), set()
    txt = sp.read_text(encoding="utf-8")
    sfx = set(re.findall(r'^@sfx\("([^"]+)"', txt, re.M))
    beds = set(re.findall(r'^@bed\("([^"]+)"', txt, re.M))
    moods = set(re.findall(r'^@mood\("([^"]+)"', txt, re.M)) | {"none"}
    # Also allow file-backed custom SFX (e.g. real meme SFX pack in assets/sfx/)
    sfx_dir = ROOT / "assets" / "sfx"
    if sfx_dir.is_dir():
        for fp in sfx_dir.iterdir():
            if fp.suffix.lower() in {".mp3", ".wav", ".ogg", ".m4a"}:
                sfx.add(fp.stem)
    return sfx, beds, moods


VALID_SFX, VALID_BEDS, VALID_MOODS = _load_sound_vocab()


def _is_v3(x) -> bool:
    return isinstance(x, list) and len(x) == 3 and all(isinstance(v, (int, float)) for v in x)


def _norm_words(txt: str) -> set[str]:
    return {re.sub(r"[^a-z0-9']+", "", w.lower()) for w in txt.split()}


def _parse_narration(path: Path) -> dict[str, str]:
    cues: dict[str, str] = {}
    if not path.is_file():
        return cues
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*\[(\d+[a-z]?)\]\s+(.+)$", line.strip())
        if m:
            cues[m.group(1)] = m.group(2).strip()
    return cues


def _interp_pts(a: list, b: list, step: float = 0.25) -> list[list[float]]:
    dx = abs(float(b[0]) - float(a[0]))
    dy = abs(float(b[1]) - float(a[1]))
    dz = abs(float(b[2]) - float(a[2]))
    n = max(2, int((dx + dy + dz) / step) + 1)
    return [
        [
            float(a[0]) + (float(b[0]) - float(a[0])) * t / n,
            float(a[1]) + (float(b[1]) - float(a[1])) * t / n,
            float(a[2]) + (float(b[2]) - float(a[2])) * t / n,
        ]
        for t in range(n + 1)
    ]


_PROP_NOUNS: dict[str, tuple[str, ...]] = {
    "cod": ("fish", "cod", "salmon"),
    "salmon": ("fish", "salmon", "cod"),
    "chest": ("chest", "box", "crate"),
    "stick": ("stick", "branch"),
    "paper": ("paper", "drawing", "note"),
    "poppy": ("poppy", "flower"),
    "book": ("book", "books"),
    "bread": ("bread", "loaf", "loaves"),
    "bundle": ("bag", "backpack", "bundle", "satchel"),
    "wooden_sword": ("sword", "blade"),
    "iron_sword": ("sword", "blade"),
    "diamond_sword": ("sword", "blade"),
    "apple": ("apple", "apples"),
    "golden_apple": ("apple", "apples"),
    "torch": ("torch", "torches"),
    "redstone_torch": ("torch", "torches"),
    "lantern": ("lantern", "lanterns"),
    "soul_lantern": ("lantern", "lanterns"),
    "emerald": ("emerald", "emeralds"),
    "iron_ingot": ("ingot", "iron"),
    "wooden_pickaxe": ("pickaxe",),
    "stone_pickaxe": ("pickaxe",),
    "iron_pickaxe": ("pickaxe",),
    "diamond_pickaxe": ("pickaxe",),
    "netherite_pickaxe": ("pickaxe",),
    "iron_axe": ("axe",),
    "diamond_axe": ("axe",),
    "bucket": ("bucket",),
    "water_bucket": ("bucket",),
    "lava_bucket": ("bucket",),
    "milk_bucket": ("bucket",),
    "potion": ("potion",),
    "splash_potion": ("potion",),
    "shield": ("shield",),
    "cat": ("cat", "kitten"),
    "kitten": ("kitten", "cat"),
    "vase": ("vase",),
    "flower_pot": ("vase", "pot", "flower"),
    "letter": ("letter", "note"),
    "map": ("map",),
    "clock": ("clock",),
    "basket": ("basket",),
    "key": ("key",),
    "ring": ("ring",),
    "rope": ("rope", "string"),
    "bottle": ("bottle",),
}

_REAR_SHOT_PRESETS = {"follow_rear", "over_shoulder", "ots_left", "ots_right", "ots_dialogue"}

OTHER_KID_FLASHBACK_RE = re.compile(
    r"\b(?:the\s+(?:last|previous|other|missing|first|older|new|earlier)\s+(?:kid|boy|girl|child|villager|player)"
    r"|another\s+(?:kid|boy|girl|child|villager|player)"
    r"|a\s+stranger|someone\s+else"
    r"|(?:one\s+day|years\s+ago|long\s+ago|before\s+(?:me|us|that)|once)[,\s]+(?:a|one)\s+(?:kid|boy|girl|child|villager|player))\b"
)

_NARRATED_ASSET_GROUPS: list[tuple[str, re.Pattern[str], set[str], set[str]]] = [
    ("bread", re.compile(r"\b(?:bread|loafs?|loaves)\b"), {"bread", "wheat", "cake", "cookie"}, set()),
    ("dog", re.compile(r"\b(?:stray\s+dogs?|dogs?|pupp(?:y|ies)|hounds?|wol(?:f|ves))\b"), {"wolf", "wolf_armor", "bone"}, {"wolf"}),
    ("bag", re.compile(r"\b(?:school\s+bags?|backpacks?|satchels?|bags?|bundles?)\b"), {"bundle", "chest", "barrel", "shulker_box", "ender_chest", "trapped_chest"}, set()),
    ("sword", re.compile(r"\b(?:(?:wooden|stone|iron|diamond|netherite|gold(?:en)?)\s+)?swords?\b"), {"wooden_sword", "stone_sword", "iron_sword", "golden_sword", "diamond_sword", "netherite_sword"}, set()),
    ("fish", re.compile(r"\b(?:fish|cod|salmon)\b"), {"cod", "salmon", "cooked_cod", "cooked_salmon", "tropical_fish", "pufferfish"}, set()),
    ("apple", re.compile(r"\b(?:(?:golden|enchanted)\s+)?apples?\b"), {"apple", "golden_apple", "enchanted_golden_apple"}, set()),
    ("book", re.compile(r"\b(?:books?|diar(?:y|ies)|journals?|notebooks?)\b"), {"book", "writable_book", "written_book", "enchanted_book", "bookshelf", "lectern"}, set()),
    ("paper_bird", re.compile(r"\bpaper\s+birds?\b"), {"paper_bird"}, set()),
    ("bird", re.compile(r"(?<!paper\s)\bbirds?\b"), {"bird", "paper_bird"}, set()),
    ("rose", re.compile(r"\b(?:roses?|rose_bush)\b"), {"rose", "roses", "rose_bush"}, set()),
    ("poppy", re.compile(r"\b(?:popp(?:y|ies)|flowers?)\b"), {"poppy", "dandelion", "potted_poppy", "blue_orchid", "allium", "oxeye_daisy", "rose_bush"}, set()),
    ("lantern", re.compile(r"\b(?:soul\s+)?lanterns?\b"), {"lantern", "soul_lantern", "lantern_hang"}, set()),
    ("torch", re.compile(r"\b(?:(?:redstone|soul)\s+)?torch(?:es)?\b"), {"torch", "wall_torch", "redstone_torch", "redstone_wall_torch", "soul_torch", "soul_wall_torch"}, set()),
    ("cat", re.compile(r"\b(?:kittens?|cats?)\b"), {"cat", "kitten", "ocelot"}, {"cat", "ocelot"}),
    ("vase", re.compile(r"\b(?:vases?)\b"), {"vase", "flower_pot"}, set()),
    ("bed", re.compile(r"\b(?:my|his|her|our|the|a|under\s+the|beside\s+the)\s+beds?\b"), {"bed", "red_bed", "blue_bed", "white_bed", "red_wool", "white_wool", "purple_wool", "yellow_wool", "orange_wool", "light_blue_wool", "lime_wool", "cyan_wool", "magenta_wool", "bedprop"}, set()),
    ("chair", re.compile(r"\b(?:chairs?|stools?)\b"), {"chair", "chairprop", "chair_oak", "chair_spruce", "visible_chair"}, set()),
    ("table", re.compile(r"\b(?:(?:oak|wooden|kitchen|dinner|dining|old|same|very\s+same)\s+){0,2}tables?\b"), {"table", "tableprop", "table_oak", "table_spruce", "visible_table"}, set()),
    ("desk", re.compile(r"\b(?:my|his|her|our|the|bedroom)\s+desks?\b"), {"spruce_planks", "oak_planks", "oak_slab", "oak_slab_bot", "oak_slab_top", "bookshelf", "computers"}, set()),
    ("porch_rail", re.compile(r"\bporch\s+rails?\b"), {"oak_slab", "oak_slab_bot", "spruce_slab", "oak_planks", "spruce_planks", "cobblestone_wall"}, set()),
    ("pickaxe", re.compile(r"\b(?:(?:wooden|stone|iron|diamond|netherite|gold(?:en)?)\s+)?pickaxes?\b"), {"wooden_pickaxe", "stone_pickaxe", "iron_pickaxe", "golden_pickaxe", "diamond_pickaxe", "netherite_pickaxe"}, set()),
    ("axe", re.compile(r"\b(?:(?:wooden|stone|iron|diamond|netherite|gold(?:en)?)\s+)?axes?\b"), {"wooden_axe", "stone_axe", "iron_axe", "golden_axe", "diamond_axe", "netherite_axe"}, set()),
    ("shovel", re.compile(r"\b(?:(?:wooden|stone|iron|diamond|netherite|gold(?:en)?)\s+)?shovels?\b"), {"wooden_shovel", "stone_shovel", "iron_shovel", "golden_shovel", "diamond_shovel", "netherite_shovel"}, set()),
    ("bucket", re.compile(r"\b(?:(?:water|lava|milk|powder\s+snow)\s+)?buckets?\b"), {"bucket", "water_bucket", "lava_bucket", "milk_bucket", "powder_snow_bucket", "water_cauldron", "cauldron"}, set()),
    ("potion", re.compile(r"\b(?:(?:splash|lingering|healing|invisibility|speed)\s+)?potions?\b"), {"potion", "splash_potion", "lingering_potion", "glass_bottle", "brewing_stand"}, set()),
    ("shield", re.compile(r"\bshields?\b"), {"shield"}, set()),
    ("helmet", re.compile(r"\b(?:(?:leather|iron|gold(?:en)?|diamond|netherite|chainmail)\s+)?helmets?\b"), {"helmet_armor", "leather_helmet", "iron_helmet", "golden_helmet", "diamond_helmet", "netherite_helmet", "carved_pumpkin"}, set()),
]


def _in_cam_frustum(cpos: list, clook: list, fov_deg: float, pt: list, margin: float = 1.25, aspect: float = 9.0 / 16.0) -> bool:
    import math as _m
    fx, fy, fz = float(clook[0]) - float(cpos[0]), float(clook[1]) - float(cpos[1]), float(clook[2]) - float(cpos[2])
    fl = _m.sqrt(fx * fx + fy * fy + fz * fz)
    if fl < 1e-6:
        return True
    fx, fy, fz = fx / fl, fy / fl, fz / fl
    # right = normalize(fwd x up(0,1,0)) = (-fz, 0, fx)
    rx, rz = -fz, fx
    rl = _m.hypot(rx, rz)
    if rl < 1e-6:
        rx, ry, rz = 1.0, 0.0, 0.0
    else:
        rx, ry, rz = rx / rl, 0.0, rz / rl
    # up = right x fwd
    ux = ry * fz - rz * fy
    uy = rz * fx - rx * fz
    uz = rx * fy - ry * fx
    px, py, pz = float(pt[0]) - float(cpos[0]), float(pt[1]) - float(cpos[1]), float(pt[2]) - float(cpos[2])
    zc = px * fx + py * fy + pz * fz
    if zc <= 0.12:
        return False
    xc = px * rx + py * ry + pz * rz
    yc = px * ux + py * uy + pz * uz
    tan_y = _m.tan(_m.radians(max(15.0, float(fov_deg))) * 0.5)
    tan_x = tan_y * float(aspect)
    return abs(xc / zc) <= tan_x * margin and abs(yc / zc) <= tan_y * margin



# ====================================================================== v3 narration<->frame event locks
# Weak models repeatedly shipped lines whose words had no matching physical event: "she picked it up"
# while the prop was already in her hand from frame 0, "he gave back the paper bird" with no transfer,
# off-screen wave pops, and "all day long" over one unchanged two-shot. The helpers below turn the
# autokey/staged timeline into concrete state-change / pickup / handoff / drop events and compare their
# timing against the aligned word frames when shots.json + words.json are available.

_PROMISE_RE = re.compile(r"\b(?:stole|steals|stolen|missing|gone|vanished|disappeared|hid|hides|took|takes)\b")
_PICKUP_VERBS_RE = re.compile(r"\b(?:picked(?:\s+up)?|grabbed|snatched|scooped(?:\s+up)?|took|takes|taking)\b")
_HANDOFF_VERBS_RE = re.compile(r"\b(?:handed|hands?|handing|gave|gives|giving|passed|passes|passing|tossed\s+to|threw\s+to)\b")
_DROP_VERBS_RE = re.compile(r"\b(?:dropped|drops?|dropping|tossed|tosses?|tossing|threw|throws?|throwing|flung|flings?|flinging|hurled|hurls?|hurling)\b")
_MONTAGE_RE = re.compile(r"\b(?:all\s+day(?:\s+long)?|every\s+day|day\s+after\s+day|again\s+and\s+again|over\s+and\s+over)\b", re.I)
_PICKUP_IDIOM_RE = re.compile(
    r"\b(?:took|takes|taking|take)\s+(?:(?:a|an|the|one|two|three|another|his|her|my|our|their|its|deep|quick|short|long|last|first|small|big|single)\s+)?"
    r"(?:breath|look|breaks?|seats?|place|steps?|turns?|nap|shower|chances?|care|time|walk|rest|note|photos?|pictures?|bow|off|over)\b"
    # "I took him to the pit" escorts a person; it is not a grab. The object here is a pronoun and
    # the verb is a motion verb, so no pickup happened and none should be demanded.
    r"|\b(?:took|takes|taking|take)\s+(?:him|her|them|us|me|it)\s+"
    r"(?:to|out|into|back|up|down|home|over|across|along|round|around|through)\b"
    # "I pulled my knees in" / "she tucked her arms" is a body curl on the actor's own frame,
    # not an object being lifted. No prop changes hands, so the pickup guard must not fire.
    r"|\b(?:pulled|pulls|pulling|tucked|tucks|tucking|hugged|hugs|hugging|wrapped|wraps|wrapping"
    r"|drew|draws|drawing|clutched|clutches|clutching)\s+"
    r"(?:(?:my|his|her|their|our|your|its)\s+)?"
    r"(?:knees?|legs?|arms?|hands?|chest|coat|collar|hood|blanket|jacket|sweater|elbows?|feet|toes?|shins?)\b"
)
_PAST_TIME_AFTER_RE = re.compile(
    r"\b(?:in\s+(?:the\s+)?(?:spring|summer|autumn|fall|past)|last\s+(?:year|week|month|winter|summer|spring|autumn|fall|time)|years?\s+ago|long\s+ago|once)\b"
)
_HANDOFF_IDIOM_TAIL_RE = re.compile(
    r"\b(?:a\s+(?:small\s+|little\s+|quick\s+|big\s+|tiny\s+)?(?:wave|smile|laugh|sigh|nod|shrug|shout|glance|look|hug|kiss|cheer)|thumbs\s+up)\b"
    # "her hand over her mouth" is a gesture on her own body, not an object changing hands.
    r"|\bover\s+(?:his|her|my|your|their|our)\s+(?:mouth|face|eyes|ear|ears|head|hair|chest|heart|shoulder|lap|knee|knees)\b"
)
# A bare "hand"/"hands" that is followed by nothing to receive (a shake, a tremble, a full stop)
# describes the actor's own body. "She handed him the bread" still has a receiver and still fails.
_HANDOFF_BODY_GESTURE_RE = re.compile(
    r"^\s*(?:[.,;:!?]|$|(?:shak|trembl|clench|clutch|wring|open|shut|out\b|up\b|down\b|still\b|empty\b))",
    re.I,
)


def _norm_tok(w: str) -> str:
    return re.sub(r"[^a-z0-9']+", "", str(w).lower())


def _add_asset_token(tokens: set[str], val) -> None:
    if val is None:
        return
    t = str(val).strip().lower()
    if not t:
        return
    tokens.add(t)
    if "-" in t:
        tokens.add(t.replace("-", "_"))
        tokens.add(re.sub(r"-[^-]+$", "", t))
    if "_" in t:
        tokens.add(t.replace("_", "-"))
        tokens.add(re.sub(r"_[^_]+$", "", t))
    if "/" in t:
        tokens.add(t.split("/")[-1])


def _past_time_ref(clow: str, pos: int) -> bool:
    return bool(_PAST_TIME_AFTER_RE.search(clow[pos:pos + 44]))


def _cue_promise_matches(clow: str) -> list[re.Match]:
    out: list[re.Match] = []
    for m in _PROMISE_RE.finditer(clow):
        if NEGATION_LOOKBACK_RE.search(clow[:m.start()]):
            continue
        if m.group(0) in ("took", "takes") and STEP_PHRASE_RE.search(clow[m.start():m.start() + 24]):
            continue
        if m.group(0) in ("took", "takes") and _past_time_ref(clow, m.end()):
            continue
        if m.group(0) in ("took", "takes", "taking", "take") and _PICKUP_IDIOM_RE.match(clow[m.start():m.start() + 70]):
            continue
        out.append(m)
    return out


def _resolve_frame_expr(spec, sid: str, shot_bounds: dict | None, word_frames: list[tuple[str, int]] | None) -> int | None:
    if spec is None or isinstance(spec, bool):
        return None
    if isinstance(spec, (int, float)):
        return int(spec)
    s = str(spec).strip()
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    m = re.fullmatch(r"(end|mid|@([\w'\-.]+)(?:#(\d+))?)\s*([+-]\s*\d+)?", s)
    if not m:
        return None
    off = int(m.group(4).replace(" ", "")) if m.group(4) else 0
    bounds = (shot_bounds or {}).get(sid)
    if m.group(1) == "end":
        if not bounds:
            return None
        base = int(bounds[1]) - int(bounds[0])
    elif m.group(1) == "mid":
        if not bounds:
            return None
        base = (int(bounds[1]) - int(bounds[0]) + 1) // 2
    else:
        if not bounds or not word_frames:
            return None
        a, b = int(bounds[0]), int(bounds[1])
        word, nth = m.group(2), int(m.group(3) or 1) - 1

        def _hits(w: str) -> list[int]:
            nw = _norm_tok(w)
            return [gf for tw, gf in word_frames if tw == nw and a - 6 <= gf <= b]

        hits = _hits(word)
        if len(hits) <= nth:
            t = re.fullmatch(r"(.+?)-(\d+)", word)
            if not t:
                return None
            word = t.group(1)
            off = off - int(t.group(2))
            hits = _hits(word)
        if len(hits) <= nth:
            return None
        base = max(0, hits[nth] - a)
    return max(0, base + off)


def _word_frame_for_match(sid: str, cue: str, match_start: int, shot_bounds: dict | None,
                          word_frames: list[tuple[str, int]] | None) -> int | None:
    bounds = (shot_bounds or {}).get(sid)
    if not bounds or not word_frames:
        return None
    m = re.search(r"[A-Za-z0-9']+", cue[match_start:])
    if not m:
        return None
    blob_start = match_start + m.start()
    tok = _norm_tok(m.group(0))
    before = re.findall(r"[A-Za-z0-9']+", cue[:blob_start])
    nth = sum(1 for w in before if _norm_tok(w) == tok)
    a, b = int(bounds[0]), int(bounds[1])
    hits = [gf for tw, gf in word_frames if tw == tok and a - 6 <= gf <= b]
    if len(hits) <= nth:
        return None
    return max(0, hits[nth] - a)


def _wave_cell_frames(wv: dict, rf) -> list[tuple[list, int]]:
    cells = wv.get("cells") or []
    out: list[tuple[list, int]] = []
    f0 = rf(wv.get("f0", 0))
    f0 = 0 if f0 is None else int(f0)
    f1r = wv.get("f1")
    f1 = rf(f1r) if f1r is not None else f0
    f1 = f0 if f1 is None else int(f1)
    n = len(cells)
    for i, c in enumerate(cells):
        if not isinstance(c, (list, tuple)) or len(c) < 3:
            continue
        if len(c) > 3:
            cf = rf(c[3])
            cf = 0 if cf is None else int(cf)
        else:
            cf = f0 if n <= 1 else int(round(f0 + (f1 - f0) * i / (n - 1)))
        out.append((list(c), cf))
    return out


def _cam_at(cam_keys: list, frame: float) -> dict | None:
    keys = [k for k in (cam_keys or []) if isinstance(k, dict) and _is_v3(k.get("pos")) and _is_v3(k.get("look"))]
    if not keys:
        return None
    keys.sort(key=lambda k: float(k.get("f", 0)))
    f = float(frame)
    f0k = float(keys[0].get("f", 0))
    if f <= f0k:
        k = keys[0]
        return {"pos": list(k["pos"]), "look": list(k["look"]), "fov": float(k.get("fov", 48))}
    last = keys[-1]
    if f >= float(last.get("f", 0)):
        return {"pos": list(last["pos"]), "look": list(last["look"]), "fov": float(last.get("fov", 48))}
    for i in range(len(keys) - 1):
        a, b = keys[i], keys[i + 1]
        fa, fb = float(a.get("f", 0)), float(b.get("f", 0))
        if fa <= f <= fb:
            t = (f - fa) / max(1e-6, fb - fa)
            t = max(0.0, min(1.0, t))
            pos = [float(a["pos"][j]) + (float(b["pos"][j]) - float(a["pos"][j])) * t for j in range(3)]
            look = [float(a["look"][j]) + (float(b["look"][j]) - float(a["look"][j])) * t for j in range(3)]
            fov = float(a.get("fov", 48)) + (float(b.get("fov", 48)) - float(a.get("fov", 48))) * t
            return {"pos": pos, "look": look, "fov": fov}
    return {"pos": list(last["pos"]), "look": list(last["look"]), "fov": float(last.get("fov", 48))}


def _wave_pop_offscreen_errors(sid: str, waves: list, cam_keys: list, proj_aspect: float,
                               shot_bounds: dict | None = None,
                               word_frames: list[tuple[str, int]] | None = None) -> list[str]:
    out: list[str] = []
    if not cam_keys:
        return out
    rf = lambda v: _resolve_frame_expr(v, sid, shot_bounds, word_frames)
    for wi, wv in enumerate(waves or []):
        if not isinstance(wv, dict):
            continue
        from_src = wv.get("from") or "air"
        if from_src == "base":
            continue
        visible_any = False
        cells = [(c, cf) for c, cf in _wave_cell_frames(wv, rf)]
        if not cells:
            continue
        for c, cf in cells:
            cam = _cam_at(cam_keys, cf)
            if not cam:
                continue
            pt = [float(c[0]) + 0.5, float(c[1]) + 0.5, float(c[2]) + 0.5]
            dist = math.sqrt(sum((pt[j] - cam["pos"][j]) ** 2 for j in range(3)))
            if dist <= 16.0 and _in_cam_frustum(cam["pos"], cam["look"], cam["fov"], pt, margin=0.9, aspect=proj_aspect):
                visible_any = True
                break
        if cells and not visible_any:
            first_c, first_f = cells[0]
            out.append(
                f"staged/{sid}: WAVE_POP_OFFSCREEN — waves[{wi}] pops {len(cells)} cell(s) from '{from_src}' "
                f"(first at {first_c[:3]} f={first_f}) completely outside the staged camera view! "
                "Move the popped cell(s) into frame or keep the camera framed on the pop."
            )
    return out


def _extract_shot_events(sspec: dict, sid: str, shot_bounds: dict | None,
                         word_frames: list[tuple[str, int]] | None, staged: bool = False) -> dict:
    fx = sspec if staged else (sspec.get("raw") or {})
    if not isinstance(fx, dict):
        fx = {}
    rf = lambda v, default=None: (_resolve_frame_expr(v, sid, shot_bounds, word_frames) if v is not None else default)
    events: list[dict] = []
    held_seqs: dict[str, list[tuple[int, str | None]]] = {}
    prop_types: dict[str, str] = {}

    def _add(kind: str, frame, **kw) -> None:
        ev = {"kind": kind, "frame": frame}
        ev.update(kw)
        events.append(ev)

    for src_props in (sspec.get("props"), fx.get("props")):
        if isinstance(src_props, list):
            for p in src_props:
                if isinstance(p, dict) and p.get("id") is not None:
                    item = p.get("item") or p.get("block") or ("chest" if p.get("chest") else "")
                    prop_types[str(p["id"]).lower()] = str(item).lower()
    if isinstance(fx.get("props"), dict):
        for pid in fx["props"].keys():
            prop_types.setdefault(str(pid).lower(), str(pid).lower())
    if isinstance(sspec.get("props"), dict):
        for pid in sspec["props"].keys():
            prop_types.setdefault(str(pid).lower(), str(pid).lower())

    held_obj = fx.get("held") if isinstance(fx.get("held"), dict) else (
        sspec.get("held") if staged and isinstance(sspec.get("held"), dict) else {}
    )
    for actor, seq in (held_obj or {}).items():
        if not isinstance(seq, list):
            continue
        entries = []
        raw_sym_events = []
        for idx, e in enumerate(seq):
            if not isinstance(e, dict):
                continue
            raw_f = e.get("f", 0)
            f_res = rf(raw_f, 0)
            item = e.get("item")
            if item in ("", None):
                item = None
            else:
                item = str(item)
            if f_res is None and isinstance(raw_f, str) and raw_f.strip().startswith("@"):
                raw_sym_events.append((idx, raw_f.strip(), item))
                continue
            f = 0 if f_res is None else int(f_res)
            entries.append((f, idx, item))
        entries.sort(key=lambda x: (x[0], x[1]))
        held_seqs[str(actor)] = [(f, it) for f, _, it in entries]
        prev = None
        for f, _, item in entries:
            if f <= 0:
                prev = item
                continue
            if item != prev:
                if prev is not None:
                    _add("held_loss", f, actor=str(actor), item=prev)
                if item is not None:
                    _add("held_gain", f, actor=str(actor), item=item)
                prev = item
        for _, raw_f, item in raw_sym_events:
            if item != prev:
                if prev is not None:
                    _add("held_loss", None, actor=str(actor), item=prev, raw_f=raw_f)
                if item is not None:
                    _add("held_gain", None, actor=str(actor), item=item, raw_f=raw_f)
                prev = item

    for it in (fx.get("items") or []):
        if not isinstance(it, dict):
            continue
        item = str(it.get("item") or it.get("mob") or "").lower()
        f0 = rf(it.get("f", 0), 0)
        f0 = 0 if f0 is None else int(f0)
        pickup = it.get("pickup")
        if isinstance(pickup, dict):
            pf = rf(pickup.get("f", 0), 0)
            pf = 0 if pf is None else int(pf)
            _add("item_pickup", pf, actor=str(pickup.get("by") or ""), item=item, item_id=it.get("item"))
        for mv in (it.get("moves") or []):
            if not isinstance(mv, dict):
                continue
            mf = rf(mv.get("f", 0), 0)
            mf = 0 if mf is None else int(mf)
            _add("item_move", mf, item=item, to=mv.get("to"), len=mv.get("len"), move_kind=mv.get("kind"))
        from_pt = it.get("from")
        land_pt = it.get("land")
        if not from_pt and isinstance(it.get("cell"), (list, tuple)) and len(it["cell"]) >= 3:
            cell = it["cell"]
            from_pt = [float(cell[0]) + 0.5, float(cell[1]) + 0.35, float(cell[2]) + 0.5]
            if not land_pt:
                land_pt = [float(cell[0]) + 0.5, float(cell[1]), float(cell[2]) + 0.5]
        if _is_v3(from_pt) and _is_v3(land_pt):
            dxz = math.hypot(float(land_pt[0]) - float(from_pt[0]), float(land_pt[2]) - float(from_pt[2]))
            dy = abs(float(from_pt[1]) - float(land_pt[1]))
            toss = it.get("toss")
            has_toss = isinstance(toss, (int, float)) and not isinstance(toss, bool) and math.isfinite(float(toss))
            moving = dxz > 0.12 or dy > 0.12 or (has_toss and float(toss) > 1)
            if moving:
                if has_toss and float(toss) > 0:
                    land_f = f0 + int(round(float(toss)))
                else:
                    land_f = f0 + int(round(8 + 6 * math.sqrt(max(0.0, float(from_pt[1]) - float(land_pt[1])))))
                _add("item_drop", land_f, start_frame=f0, item=item, from_pt=list(from_pt), land_pt=list(land_pt),
                     has_toss=has_toss, toss=toss)
        if "burn" in it:
            bf = rf(it.get("burn"), 0)
            _add("item_vanish", 0 if bf is None else int(bf), item=item, why="burn")
        if "until" in it:
            uf = rf(it.get("until"), 0)
            _add("item_vanish", 0 if uf is None else int(uf), item=item, why="until")

    bplist = fx.get("blockProps") or []
    if not isinstance(bplist, list):
        bplist = []
    for bi, spec in enumerate(bplist):
        if not isinstance(spec, dict):
            continue
        path = spec.get("path") or []
        pkeys = []
        for idx, k in enumerate(path):
            if not isinstance(k, dict):
                continue
            f = rf(k.get("f", 0), 0)
            f = 0 if f is None else int(f)
            pkeys.append((f, idx, k))
        pkeys.sort(key=lambda x: (x[0], x[1]))
        if not pkeys:
            continue
        prev_at = None
        prev_f = None
        prev_hidden = bool(pkeys[0][2].get("hidden", False))
        for pi, (f, idx, k) in enumerate(pkeys):
            at = k.get("at")
            hidden_val = bool(k.get("hidden", False))
            if pi > 0 and hidden_val != prev_hidden:
                _add("blockprop_hidden", f, hidden=hidden_val, index=bi, tags=list(spec.get("tags") or []), at=at)
            prev_hidden = hidden_val
            if _is_v3(at) and _is_v3(prev_at):
                dist = math.sqrt(sum((float(at[j]) - float(prev_at[j])) ** 2 for j in range(3)))
                if dist > 0.25:
                    _add("blockprop_move", prev_f if prev_f is not None else f, from_pt=list(prev_at), to_pt=list(at),
                         start_frame=prev_f, end_frame=f, index=bi, tags=list(spec.get("tags") or []), spec=spec)
            if _is_v3(at):
                prev_at = at
            prev_f = f

    props_fx = fx.get("props") if isinstance(fx.get("props"), dict) else (
        sspec.get("props") if staged and isinstance(sspec.get("props"), dict) else {}
    )
    for pid, seq in (props_fx or {}).items():
        if not isinstance(seq, list):
            continue
        pkeys = []
        for idx, k in enumerate(seq):
            if not isinstance(k, dict):
                continue
            f = rf(k.get("f", 0), 0)
            f = 0 if f is None else int(f)
            pkeys.append((f, idx, k))
        pkeys.sort(key=lambda x: (x[0], x[1]))
        if not pkeys:
            continue
        prev_at = None
        prev_f = None
        prev_hidden = bool(pkeys[0][2].get("hidden", False))
        for pi, (f, idx, k) in enumerate(pkeys):
            at = k.get("at")
            hidden_val = bool(k.get("hidden", False))
            if pi > 0 and hidden_val != prev_hidden:
                _add("prop_hidden", f, prop_id=str(pid), hidden=hidden_val, at=at)
            prev_hidden = hidden_val
            if _is_v3(at) and _is_v3(prev_at):
                dist = math.sqrt(sum((float(at[j]) - float(prev_at[j])) ** 2 for j in range(3)))
                if dist > 0.15:
                    _add("prop_move", prev_f if prev_f is not None else f, prop_id=str(pid),
                         from_pt=list(prev_at), to_pt=list(at), start_frame=prev_f, end_frame=f)
            if _is_v3(at):
                prev_at = at
            prev_f = f

    def _pair_events(seq, kind: str, **kw) -> None:
        prev = None
        for pair in seq or []:
            if not (isinstance(pair, (list, tuple)) and len(pair) >= 2):
                continue
            if prev is not None and pair[1] != prev[1]:
                f = rf(pair[0], 0)
                _add(kind, 0 if f is None else int(f), value=pair[1], **kw)
            prev = pair

    for pr in (sspec.get("props") if isinstance(sspec.get("props"), list) else []):
        if isinstance(pr, dict) and isinstance(pr.get("open"), list):
            _pair_events(pr.get("open"), "prop_open", prop_id=str(pr.get("id") or ""))
    for ch in (fx.get("chests") or []):
        if isinstance(ch, dict) and isinstance(ch.get("open"), list):
            _pair_events(ch.get("open"), "chest_open", at=ch.get("at"))
    for dr in (fx.get("doors") or []):
        if isinstance(dr, dict) and isinstance(dr.get("open"), list):
            _pair_events(dr.get("open"), "door_open", at=dr.get("at"))

    for wi, wv in enumerate(fx.get("waves") or []):
        if not isinstance(wv, dict):
            continue
        from_src = wv.get("from") or "air"
        to_src = wv.get("to") or "base"
        if from_src == to_src:
            continue
        for c, cf in _wave_cell_frames(wv, rf):
            _add("wave", cf, wave=wi, from_src=from_src, to_src=to_src, cell=c[:3])

    for bf in (fx.get("blockfx") or []):
        if isinstance(bf, dict) and _is_v3(bf.get("from")) and _is_v3(bf.get("to")):
            frame = 0
            if isinstance(bf.get("taps"), list) and bf["taps"]:
                t = rf(bf["taps"][0], 0)
                frame = 0 if t is None else int(t)
            elif bf.get("f") is not None:
                t = rf(bf.get("f"), 0)
                frame = 0 if t is None else int(t)
            _add("blockfx", frame, from_pt=bf.get("from"), to_pt=bf.get("to"))

    for actor, seq in ((fx.get("armor") or {}) if isinstance(fx.get("armor"), dict) else {}).items():
        if not isinstance(seq, list) or len(seq) < 2:
            continue
        prev_sig = None
        for e in seq:
            if not isinstance(e, dict):
                continue
            sig = (str(e.get("tier") or ""), tuple(e.get("pieces") or []))
            if prev_sig is not None and sig != prev_sig:
                f = rf(e.get("f", 0), 0)
                _add("armor_change", 0 if f is None else int(f), actor=str(actor))
            prev_sig = sig

    if staged:
        key_sources = []
        mobs = sspec.get("mobs")
        if isinstance(mobs, dict):
            key_sources.extend(mobs.items())
        elif isinstance(mobs, list):
            for m in mobs:
                if isinstance(m, dict) and m.get("id"):
                    key_sources.append((m.get("id"), m))
        actors_d = sspec.get("actors")
        if isinstance(actors_d, dict):
            key_sources.extend(actors_d.items())
        seen_hidden_actors: set[str] = set()
        for actor, src in key_sources:
            aid = str(actor)
            if aid in seen_hidden_actors:
                continue
            keys = []
            static = None
            if isinstance(src, list):
                keys = [k for k in src if isinstance(k, dict)]
            elif isinstance(src, dict):
                keys = [k for k in (src.get("keys") or []) if isinstance(k, dict)]
                static = src
            if not keys and static is None:
                continue
            seen_hidden_actors.add(aid)
            pkeys = []
            for idx, k in enumerate(keys):
                if "hidden" not in k:
                    continue
                f = rf(k.get("f", 0), 0)
                pkeys.append((f, idx, bool(k.get("hidden"))))
            pkeys.sort(key=lambda x: (x[0] is None, x[0] if x[0] is not None else 0, x[1]))
            if not pkeys:
                continue
            prev_h = bool((static or {}).get("hidden", False))
            for f, _, h in pkeys:
                if f is not None and f <= 0:
                    prev_h = h
                    continue
                if h != prev_h:
                    _add("figure_hidden", f, actor=aid, hidden=h)
                    prev_h = h
    else:
        figs = sspec.get("figs") or {}
        for aid, fv in figs.items():
            if not isinstance(fv, dict):
                continue
            pkeys = []
            for idx, k in enumerate(fv.get("keys") or []):
                if not isinstance(k, dict) or "hidden" not in k:
                    continue
                f = rf(k.get("f", 0), 0)
                pkeys.append((f, idx, bool(k.get("hidden"))))
            pkeys.sort(key=lambda x: (x[0] is None, x[0] if x[0] is not None else 0, x[1]))
            if not pkeys:
                continue
            prev_h = bool(fv.get("hidden", False))
            for f, _, h in pkeys:
                if f is not None and f <= 0:
                    prev_h = h
                    continue
                if h != prev_h:
                    _add("figure_hidden", f, actor=str(aid), hidden=h)
                    prev_h = h

    act_sources = []
    for a in (sspec.get("acts"), fx.get("acts")):
        if isinstance(a, dict):
            act_sources.append(a)
    for amap in act_sources:
        for aid, alist in amap.items():
            if not isinstance(alist, list):
                continue
            for act in alist:
                if isinstance(act, dict) and str(act.get("kind")) in ("poof", "hide"):
                    f = rf(act.get("f", 0), 0)
                    _add("figure_poof", 0 if f is None else int(f), actor=str(aid))

    return {
        "events": events,
        "held_sequences": held_seqs,
        "prop_types": prop_types,
        "raw": fx,
    }


def _actor_pos_visible(sspec: dict, actor: str, frame: float, staged: bool,
                       sid: str, shot_bounds: dict | None, word_frames: list[tuple[str, int]] | None) -> list | None:
    rf = lambda v: _resolve_frame_expr(v, sid, shot_bounds, word_frames)
    if staged:
        keys = []
        static = None
        mobs = sspec.get("mobs")
        if isinstance(mobs, dict) and actor in mobs:
            src = mobs[actor]
            if isinstance(src, list):
                keys += [k for k in src if isinstance(k, dict)]
            elif isinstance(src, dict):
                keys += [k for k in (src.get("keys") or []) if isinstance(k, dict)]
                static = src
        actors_d = sspec.get("actors")
        if isinstance(actors_d, dict) and actor in actors_d:
            src = actors_d[actor]
            if isinstance(src, dict):
                keys += [k for k in (src.get("keys") or []) if isinstance(k, dict)]
                static = src
        if not keys and static is None:
            return None
        if static is not None and bool(static.get("hidden", False)) and not keys:
            return None
        if keys:
            pkeys = []
            for idx, k in enumerate(keys):
                f = rf(k.get("f", 0))
                if f is None:
                    continue
                pkeys.append((int(f), idx, k))
            pkeys.sort(key=lambda x: (x[0], x[1]))
            prev = None
            cur = None
            for f, _, k in pkeys:
                if f <= frame:
                    cur = (f, k)
                    prev = (f, k)
                else:
                    if prev is not None and _is_v3(prev[1].get("at")) and _is_v3(k.get("at")):
                        pf = prev[0]
                        span = max(1, f - pf)
                        t = max(0.0, min(1.0, (frame - pf) / span))
                        at = [float(prev[1]["at"][j]) + (float(k["at"][j]) - float(prev[1]["at"][j])) * t for j in range(3)]
                        if bool(prev[1].get("hidden", False)):
                            return None
                        return at
                    break
            if cur is not None:
                if bool(cur[1].get("hidden", False)):
                    return None
                at = cur[1].get("at")
                if _is_v3(at):
                    return [float(at[0]), float(at[1]), float(at[2])]
        if static is not None:
            if bool(static.get("hidden", False)):
                return None
            at = static.get("at")
            if _is_v3(at):
                return [float(at[0]), float(at[1]), float(at[2])]
        return None
    figs = sspec.get("figs") or {}
    fv = figs.get(actor)
    if not isinstance(fv, dict):
        return None
    if bool(fv.get("hidden", False)):
        return None
    keys = [k for k in (fv.get("keys") or []) if isinstance(k, dict)]
    pkeys = []
    for idx, k in enumerate(keys):
        f = rf(k.get("f", 0))
        if f is None:
            continue
        pkeys.append((int(f), idx, k))
    pkeys.sort(key=lambda x: (x[0], x[1]))
    if pkeys:
        cur = None
        nxt = None
        for f, _, k in pkeys:
            if f <= frame:
                cur = (f, k)
            elif nxt is None:
                nxt = (f, k)
        if cur is not None and bool(cur[1].get("hidden", False)):
            return None
        if cur is not None and nxt is not None and _is_v3(cur[1].get("at")) and _is_v3(nxt[1].get("at")):
            cf = cur[0]
            span = max(1, nxt[0] - cf)
            t = max(0.0, min(1.0, (frame - cf) / span))
            return [float(cur[1]["at"][j]) + (float(nxt[1]["at"][j]) - float(cur[1]["at"][j])) * t for j in range(3)]
        if cur is not None and _is_v3(cur[1].get("at")):
            at = cur[1]["at"]
            return [float(at[0]), float(at[1]), float(at[2])]
    walk = fv.get("walk") or {}
    via = walk.get("via") or []
    if _is_v3(fv.get("at")):
        at = fv["at"]
        return [float(at[0]), float(at[1]), float(at[2])]
    if via and _is_v3(via[0]):
        at = via[0]
        return [float(at[0]), float(at[1]), float(at[2])]
    return None


def _handoff_events(ev_bundle: dict, sspec: dict, staged: bool, sid: str,
                    shot_bounds: dict | None, word_frames: list[tuple[str, int]] | None) -> list[dict]:
    events = ev_bundle["events"]
    prop_types = ev_bundle.get("prop_types") or {}
    held_seqs = ev_bundle.get("held_sequences") or {}
    out: list[dict] = []

    def _same_item(a, b) -> bool:
        if not a or not b:
            return False
        a = str(a).lower()
        b = str(b).lower()
        if a == b:
            return True
        ta = prop_types.get(a, a)
        tb = prop_types.get(b, b)
        if ta == tb:
            return True
        ba = re.sub(r"-[^-]+$", "", a)
        bb = re.sub(r"-[^-]+$", "", b)
        if ba and ba == bb:
            return True
        return ba == tb or bb == ta

    held_losses = [e for e in events if e["kind"] == "held_loss"]
    held_gains = [e for e in events if e["kind"] == "held_gain"]
    for loss in held_losses:
        lf = loss.get("frame")
        lraw = str(loss.get("raw_f") or "")
        for gain in held_gains:
            if gain.get("actor") == loss.get("actor"):
                continue
            gf = gain.get("frame")
            graw = str(gain.get("raw_f") or "")
            if lf is not None and gf is not None and lf - 2 <= gf <= lf + 12:
                out.append({"frame": int(lf), "giver": loss.get("actor"), "receiver": gain.get("actor"),
                            "why": "held_loss_gain", "giver_item": loss.get("item"), "receiver_item": gain.get("item")})
                break
            if (lf is None or gf is None) and not word_frames and lraw.startswith("@") and graw.startswith("@"):
                ls = re.split(r"[+-]", lraw[1:], 1)[0].strip().lower()
                gs = re.split(r"[+-]", graw[1:], 1)[0].strip().lower()
                if ls and ls == gs:
                    out.append({"frame": None, "giver": loss.get("actor"), "receiver": gain.get("actor"),
                                "why": "held_loss_gain_symbolic", "giver_item": loss.get("item"), "receiver_item": gain.get("item")})
                    break

    for pk in [e for e in events if e["kind"] == "item_pickup"]:
        recv = pk.get("actor")
        pf = pk.get("frame")
        if not recv or pf is None:
            continue
        pit = pk.get("item") or pk.get("item_id")
        for giver, seq in held_seqs.items():
            if giver == recv:
                continue
            cur_item = None
            for f, it in seq:
                if f <= pf:
                    cur_item = it
            if cur_item is None or not _same_item(cur_item, pit):
                continue
            out.append({"frame": int(pf), "giver": giver, "receiver": recv, "why": "pickup_while_holding",
                        "giver_item": cur_item, "receiver_item": pit})
            break

    for mv in [e for e in events if e["kind"] == "blockprop_move"]:
        a_pt, b_pt = mv.get("from_pt"), mv.get("to_pt")
        mf = mv.get("frame")
        if not (_is_v3(a_pt) and _is_v3(b_pt)) or mf is None:
            continue
        if staged:
            mobs = sspec.get("mobs")
            if isinstance(mobs, dict):
                cand = list(mobs.keys())
            elif isinstance(mobs, list):
                cand = [str(m.get("id")) for m in mobs if isinstance(m, dict) and m.get("id")]
            else:
                cand = []
            actors_d = sspec.get("actors")
            if isinstance(actors_d, dict):
                for k in actors_d.keys():
                    if k not in cand:
                        cand.append(k)
        else:
            cand = list((sspec.get("figs") or {}).keys())
        actors: dict[str, list] = {}
        for aid in cand:
            ap = _actor_pos_visible(sspec, str(aid), float(mf), staged, sid, shot_bounds, word_frames)
            if ap is not None:
                actors[str(aid)] = ap
        ids = list(actors.keys())
        found = None
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                pa, pb = actors[ids[i]], actors[ids[j]]
                d1a = math.hypot(a_pt[0] - pa[0], a_pt[2] - pa[2])
                d1b = math.hypot(b_pt[0] - pa[0], b_pt[2] - pa[2])
                d2a = math.hypot(a_pt[0] - pb[0], a_pt[2] - pb[2])
                d2b = math.hypot(b_pt[0] - pb[0], b_pt[2] - pb[2])
                if (d1a <= 1.8 and d2b <= 1.8) or (d1b <= 1.8 and d2a <= 1.8):
                    found = (ids[i], ids[j])
                    break
            if found:
                break
        if found:
            out.append({"frame": int(mf), "giver": found[0], "receiver": found[1], "why": "blockprop_path",
                        "giver_item": "blockprop", "receiver_item": "blockprop"})
    return out


def _pickup_event_frames(ev_bundle: dict) -> list[tuple[int | None, str]]:
    out: list[tuple[int | None, str]] = []
    for e in ev_bundle["events"]:
        k = e["kind"]
        if k == "held_gain":
            out.append((e.get("frame"), "held_gain"))
        elif k == "item_pickup":
            out.append((e.get("frame"), "item_pickup"))
        elif k == "blockprop_move":
            out.append((e.get("frame"), "blockprop_move"))
    return out


def _drop_event_frames(ev_bundle: dict) -> list[tuple[int | None, str]]:
    out: list[tuple[int | None, str]] = []
    for e in ev_bundle["events"]:
        k = e["kind"]
        if k == "held_loss":
            out.append((e.get("frame"), "held_loss"))
        elif k == "item_drop":
            out.append((e.get("frame"), "item_drop"))
        elif k == "item_move":
            out.append((e.get("frame"), "item_move"))
        elif k == "blockprop_move":
            out.append((e.get("frame"), "blockprop_move"))
        elif k == "prop_move":
            out.append((e.get("frame"), "prop_move"))
    return out


def _visual_beat_frames(sspec: dict, staged: bool, sid: str, shot_bounds: dict | None,
                        word_frames: list[tuple[str, int]] | None) -> int:
    rf = lambda v: _resolve_frame_expr(v, sid, shot_bounds, word_frames)
    fx = sspec if staged else (sspec.get("raw") or {})
    if not isinstance(fx, dict):
        fx = {}
    frames: set[int] = set()
    for b in (fx.get("bursts") or []):
        if isinstance(b, dict):
            f = rf(b.get("f", 0))
            if f is not None:
                frames.add(int(f))
    for wv in (fx.get("waves") or []):
        if isinstance(wv, dict):
            for _c, cf in _wave_cell_frames(wv, rf):
                frames.add(int(cf))
    for src_acts in (sspec.get("acts"), fx.get("acts")):
        if isinstance(src_acts, dict):
            for alist in src_acts.values():
                for a in (alist or []):
                    if isinstance(a, dict) and str(a.get("kind")) not in ("talk", "expr", "badge", "glow", "tag"):
                        f = rf(a.get("f", 0))
                        if f is not None:
                            frames.add(int(f))
    for it in (fx.get("items") or []):
        if isinstance(it, dict):
            f = rf(it.get("f", 0))
            if f is not None:
                frames.add(int(f))
            if isinstance(it.get("pickup"), dict):
                f = rf(it["pickup"].get("f", 0))
                if f is not None:
                    frames.add(int(f))
            for mv in (it.get("moves") or []):
                if isinstance(mv, dict):
                    f = rf(mv.get("f", 0))
                    if f is not None:
                        frames.add(int(f))
    for src_held in (fx.get("held"), sspec.get("held") if staged else None):
        if isinstance(src_held, dict):
            for seq in src_held.values():
                for e in (seq or []):
                    if isinstance(e, dict):
                        f = rf(e.get("f", 0))
                        if f is not None and int(f) > 0:
                            frames.add(int(f))
    for spec in (fx.get("blockProps") or []):
        if isinstance(spec, dict):
            for k in (spec.get("path") or []):
                if isinstance(k, dict):
                    f = rf(k.get("f", 0))
                    if f is not None and int(f) > 0:
                        frames.add(int(f))
    return len(frames)


def check_project(proj: Path, strict_flag: bool = False, pre_stage: bool = False) -> tuple[list[str], list[str]]:
    slug = proj.name
    fails: list[str] = []
    warns: list[str] = []

    pjson_p = proj / "anim" / "project.json"
    proj_cfg = {}
    if pjson_p.is_file():
        try:
            proj_cfg = json.loads(pjson_p.read_text(encoding="utf-8"))
        except Exception:
            proj_cfg = {}
    fw_ver = int(proj_cfg.get("frameworkVersion", 1))
    _ak_p0 = proj / "anim" / "autokey.json"
    if _ak_p0.is_file():
        try:
            _ak0 = json.loads(_ak_p0.read_text(encoding="utf-8"))
            if _ak0.get("frameworkVersion") is not None:
                fw_ver = max(fw_ver, int(_ak0.get("frameworkVersion") or 1))
        except Exception:
            pass
    strict = bool(strict_flag or fw_ver >= 2)
    is_v3 = bool(fw_ver >= 3)

    def fail(msg: str) -> None:
        fails.append(f"[{slug}] FAIL: {msg}")

    def warn(msg: str) -> None:
        warns.append(f"[{slug}] WARN: {msg}")

    def enforce(msg: str) -> None:
        (fail if strict else warn)(msg)

    def enforce_v3(msg: str) -> None:
        (fail if is_v3 else warn)(msg)

    nar_p = proj / "narration.md"
    cues = _parse_narration(nar_p)
    _is_sim_topic = str(proj_cfg.get("topic") or "") == "simulation"
    if not cues and not _is_sim_topic:
        fail("narration.md missing or contains no `[01] ...` cues")
    elif nar_p.is_file() and not _is_sim_topic:
        _raw_nar_txt = nar_p.read_text(encoding="utf-8", errors="replace")
        _m_fence = re.search(r"```narration\s*\n(.*?)```", _raw_nar_txt, re.S)
        if not _m_fence:
            _fence_msg = (
                f"NARRATION_MISSING_FENCE: projects/{slug}/narration.md has no ```narration ... ``` code fence "
                "— scripts/tts.py and scripts/narration.py exit 1 without it! "
                "FIX: wrap all `# clip ...` and `[NN]` lines inside ```narration\\n...\\n```."
            )
            (fail if fw_ver >= 4 else warn)(_fence_msg)
        elif fw_ver >= 4 and len(cues) >= 8:
            _first_nar_ln = next(
                (ln.strip() for ln in _m_fence.group(1).splitlines() if ln.strip()),
                "",
            )
            if not re.match(r"^#\s*clip\b", _first_nar_ln):
                fail(
                    f"NARRATION_MISSING_CLIP_HEADER: projects/{slug}/narration.md fence starts with '{_first_nar_ln[:40]}' "
                    "instead of `# clip <name>` — scripts/narration.py exits 1! "
                    "FIX: put `# clip 01-hook` as the first line inside ```narration."
                )
    # BeatKit source-of-truth drift check: catch edits made to narration.md without rebuilding story.py!
    _story_p = proj / "story.py"
    if _story_p.is_file() and cues:
        try:
            import ast as _ast
            _tree = _ast.parse(_story_p.read_text(encoding="utf-8"))
            _beat_calls: list[_ast.Call] = []
            # Prefer FILM = BeatFilm(..., beats=[...]) in exact source order; fall back to source-order NodeVisitor (never BFS ast.walk!).
            _found_film_beats = False
            for _stmt in _tree.body:
                _val = _stmt.value if isinstance(_stmt, _ast.Assign) else (_stmt.value if isinstance(_stmt, _ast.AnnAssign) else None)
                if (
                    isinstance(_val, _ast.Call)
                    and isinstance(_val.func, _ast.Name)
                    and _val.func.id == "BeatFilm"
                ):
                    for _kw in _val.keywords:
                        if _kw.arg == "beats" and isinstance(_kw.value, (_ast.List, _ast.Tuple)):
                            _found_film_beats = True
                            for _elt in _kw.value.elts:
                                if isinstance(_elt, _ast.Call) and isinstance(_elt.func, _ast.Name) and _elt.func.id == "Beat":
                                    _beat_calls.append(_elt)
            if not _found_film_beats:
                class _BeatOrderVisitor(_ast.NodeVisitor):
                    def visit_Call(self, node: _ast.Call) -> None:
                        if isinstance(node.func, _ast.Name) and node.func.id == "Beat":
                            _beat_calls.append(node)
                        self.generic_visit(node)
                _BeatOrderVisitor().visit(_tree)
            _story_says: list[str] = []
            _has_dynamic_say = False
            for _node in _beat_calls:
                _say_node = None
                for _kw in _node.keywords:
                    if _kw.arg == "say":
                        _say_node = _kw.value
                        break
                if _say_node is None and _node.args:
                    _say_node = _node.args[0]
                if _say_node is None:
                    _has_dynamic_say = True
                    break
                if isinstance(_say_node, _ast.Constant) and isinstance(_say_node.value, str):
                    _story_says.append(_say_node.value.strip())
                else:
                    _has_dynamic_say = True
                    break
            if _has_dynamic_say:
                warn(f"STORY_PY_DRIFT check skipped for projects/{slug}/story.py (contains dynamic non-literal Beat(say=...)).")
            elif _story_says:
                _nar_says = [v.strip() for v in cues.values()]
                if len(_story_says) != len(_nar_says) or any(
                    re.sub(r"\s+", " ", a) != re.sub(r"\s+", " ", b) for a, b in zip(_story_says, _nar_says)
                ):
                    enforce_v3(
                        f"STORY_PY_DRIFT: projects/{slug}/narration.md does not match projects/{slug}/story.py "
                        f"({len(_story_says)} story beats vs {len(_nar_says)} narration lines). "
                        f"Edit story.py and re-run `python3 scripts/beatkit.py build projects/{slug}/story.py`!"
                    )
        except Exception as _se:
            warn(f"could not parse story.py for drift check: {_se}")
    # Adjacent-cue noun contradiction guard (e.g. "torn coat" -> "no coat" with no loss verb in between)
    _CONTRA_LOSS_RE = re.compile(
        r"\b(?:lost|dropped|removed|took(?:\s+off)?|takes?(?:\s+off)?|gave|stolen|stole|fell\s+off|"
        r"ripped|burned|burnt|left|sold|traded|broke|broken|gone|melted|vanished|disappeared|"
        r"grabbed|snatched|hid|handed|passed|borrowed|lent|tossed|swapped)\b",
        re.I,
    )
    _CONTRA_NOUNS = (
        "coat", "hat", "scarf", "key", "lantern", "loaf", "bread", "lamp", "shoe", "shoes",
        "boots", "cloak", "jacket", "mask", "umbrella", "map", "book", "bag", "ring", "flower",
        "poppy", "sword",
    )
    _cue_items = list(cues.items())
    for _ci in range(len(_cue_items) - 1):
        _id0, _t0 = _cue_items[_ci]
        _id1, _t1 = _cue_items[_ci + 1]
        if _CONTRA_LOSS_RE.search(_t0) or _CONTRA_LOSS_RE.search(_t1):
            continue
        _l0, _l1 = _t0.lower(), _t1.lower()
        for _cn in _CONTRA_NOUNS:
            if (
                re.search(rf"\b(?:a|an|her|his|my|the|torn|red|blue|old|warm)\s+(?:\w+\s+)?{_cn}\b", _l0)
                and not re.search(rf"\b(?:no|without|never\s+had\s+a?)\s+(?:\w+\s+)?{_cn}\b", _l0)
                and re.search(rf"\bno\s+{_cn}\b", _l1)
            ):
                warn(
                    f"NARRATION_CONTRADICTION [{_id0}]->[{_id1}]: [{_id0}] mentions '{_cn}' "
                    f"but [{_id1}] says 'no {_cn}' without a loss/removal verb in between."
                )
    hook_fillers = 0
    total_fillers = 0
    ai_tell_hits: list[str] = []
    doc_hits: list[str] = []
    wait_opener_cues: list[str] = []
    early_solution_hits: list[str] = []
    for idx_c, (cid, txt) in enumerate(cues.items()):
        low = txt.lower()
        fcnt = len(re.findall(r"\bnobody kn(?:ew|ows)\b", low))
        total_fillers += fcnt
        if idx_c < 3:
            hook_fillers += fcnt
        if idx_c == 0:
            if HOOK_FILLER_START_RE.search(low):
                enforce(f"narration [{cid}]: opening hook uses weak documentary/throat-clearing opener — throw the main idea/conflict first in 0-3s!")
            if len(txt.split()) > 16:
                enforce(f"narration [{cid}]: hook line is {len(txt.split())} words (> 16) — tighten hook so the main idea lands in <= 3.5s!")
        if len(cues) >= 4 and 1 <= idx_c <= min(2, len(cues) - 3) and re.search(
            r"\b(?:problem solved|became best friends|welcomed me back|everyone cheered|lived happily|saved the town|finally safe forever)\b",
            low,
        ):
            early_solution_hits.append(f"[{cid}]")
        if re.match(r"^\s*wait[.,!]\s+", low):
            wait_opener_cues.append(f"[{cid}]")
        _cta_cutoff = max(1, len(cues) - 2) if len(cues) >= 4 else max(1, len(cues) - 1)
        if idx_c < _cta_cutoff and re.search(
            r"\b(?:hit subscribe|like and sub(?:scribe)?|subscribe (?:now|right now|before))\b",
            low,
        ):
            enforce(f"narration [{cid}]: premature subscribe/CTA in middle of story interrupts pacing — move subscribe/endToast to the final 1-2 shots only!")
        for m_slop in list(AI_SLOP_WORDS_RE.finditer(low)) + list(AI_SLOP_PHRASES_RE.finditer(low)):
            ai_tell_hits.append(f"[{cid}] '{m_slop.group(0)}'")
        for m_doc in DOC_TRANSITION_RE.finditer(low):
            doc_hits.append(f"[{cid}] '{m_doc.group(0)}'")
        for hw in re.findall(r"\b[a-zA-Z]+-[a-zA-Z]+\b", txt):
            warn(f"narration [{cid}]: hyphenated '{hw}' may fail PocketSphinx --require-alignment (write as separate words)")
    if wait_opener_cues:
        warn(f"narration {', '.join(wait_opener_cues)} starts with abrupt 'Wait.' — TTS volume spikes & shifts timbre mid-video; bridge sentences naturally instead")
    slop_phrase_hits = [f"[{cid}] '{m_slop.group(0)}'" for cid, txt in cues.items() for m_slop in AI_SLOP_PHRASES_RE.finditer(txt.lower())]
    if slop_phrase_hits or len(ai_tell_hits) >= 2:
        enforce(f"narration.md has AI/'wise-old-man' cliché phrasing ({', '.join((slop_phrase_hits or ai_tell_hits)[:4])}) — rewrite naturally per human-writing / ai-tells.md")
    elif ai_tell_hits:
        warn(f"narration.md has AI/'wise-old-man' cliché phrasing ({', '.join(ai_tell_hits[:4])}) — rewrite naturally per human-writing / ai-tells.md")
    if doc_hits:
        enforce(f"narration.md reads like a documentary/essay ({', '.join(doc_hits[:3])}) — tell an active story instead of lecturing!")
    if early_solution_hits:
        enforce_v3(
            f"narration {', '.join(early_solution_hits)}: EARLY_SOLUTION — never solve the core conflict by shot 02-03! "
            "Chain curious hook -> obstacle/close-call -> bigger twist instead of resolving early."
        )
    if hook_fillers >= 2 or total_fillers >= 3:
        enforce("narration.md repeats 'nobody knew/knows' filler — write natural conversational lines per WHOLESOME-STORY-CRAFT.md")

    # Vanilla Minecraft Lore Guard (Sub-30 Model Anti-Hallucination Gate):
    full_nar_low = " ".join(cues.values()).lower()
    if re.search(r"\bpiglins?\b", full_nar_low) and re.search(
        r"\b(?:sun|sunlight|sunbeams?|daylight|shade|shadows?)\b", full_nar_low
    ) and re.search(r"\b(?:burn|burns|burned|burning|ash|melt|melts|killed|afraid|scared|hide|hide from|hurts?|pain|burn away)\b", full_nar_low):
        fail(
            "Vanilla Minecraft lore violation: Piglins do NOT burn in Overworld sunlight (they zombify in the Overworld even in shade/night!). "
            "Use Vampire Villagers (mob='villager', vampire=True), Zombies, or Skeletons instead. See docs/retention/MINECRAFT-LORE-TRUTHS.md."
        )
    # Anatomical Hallucination Guard: humanoid/villager rigs lack ears, fangs, whiskers, wings unless matching mob exists
    _ak_pre = {}
    if (proj / "anim" / "autokey.json").is_file():
        try:
            _ak_pre = json.loads((proj / "anim" / "autokey.json").read_text(encoding="utf-8"))
        except Exception:
            _ak_pre = {}
    if _ak_pre.get("frameworkVersion") is not None:
        fw_ver = max(fw_ver, int(_ak_pre.get("frameworkVersion") or 1))
        strict = bool(strict_flag or fw_ver >= 2)
        is_v3 = bool(fw_ver >= 3)
    _cast_map = _ak_pre.get("cast") if isinstance(_ak_pre.get("cast"), dict) else {}
    _cast_mobs = {str(v.get("mob") or "") for v in _cast_map.values() if isinstance(v, dict)}
    if re.search(r"\b(?:vampire|villager|golem|zombie|my|his|her|their)\s+ears?\b|\bearlobes?\b", full_nar_low) and not (_cast_mobs & {"bat", "cat", "horse", "trader_llama", "piglin", "piglin_brute", "zombified_piglin"}):
        fail(
            "Anatomical hallucination: narration mentions ears/earlobes, which do NOT exist on Villager/Player/IronGolem rigs. "
            "Narrate skin, eyes, hat, makeup, legs, or arms (or transform into mob='bat' first). See MINECRAFT-LORE-TRUTHS.md."
        )
    if re.search(r"\b(?:vampire\s+fangs?|bared\s+(?:my|his|her|their)\s+fangs?)\b", full_nar_low):
        fail("Anatomical hallucination: villager/humanoid rigs have no 3D fangs — narrate pale uneven skin, crimson eyes, or bat form instead.")

    shots_p = proj / "anim" / "shots.json"
    shot_frames: dict[str, int] = {}
    shot_bounds: dict[str, tuple[int, int]] = {}
    fps_val = 30.0
    if shots_p.is_file():
        try:
            sh_data = json.loads(shots_p.read_text(encoding="utf-8"))
            try:
                fps_val = float(sh_data.get("fps") or 30.0)
            except (TypeError, ValueError):
                fps_val = 30.0
            sh_list = sh_data.get("shots") or []
            if sh_list:
                if int(sh_list[0].get("a", 0)) != 0:
                    enforce(f"anim/shots.json: first shot starts at frame {sh_list[0].get('a')} instead of 0")
                prev_b = int(sh_list[0].get("b", -1))
                for _si in sh_list:
                    _sid_s = str(_si.get("id") or "")
                    if _sid_s:
                        shot_frames[_sid_s] = int(_si.get("b", 0)) - int(_si.get("a", 0)) + 1
                        shot_bounds[_sid_s] = (int(_si.get("a", 0)), int(_si.get("b", 0)))
                for _si in sh_list[1:]:
                    _sa, _sb = int(_si.get("a", -1)), int(_si.get("b", -1))
                    if _sa != prev_b + 1:
                        enforce(f"anim/shots.json: shot {_si.get('id')} starts at frame {_sa}, expected {prev_b + 1} (gap/overlap makes black frames!)")
                    prev_b = _sb
        except Exception as e:
            warn(f"could not inspect anim/shots.json: {e}")

    # DIRECTOR-CONTRACT law 1, narration side: a line that says something was stolen / taken /
    # hidden / gone is a promise the frame must keep. Flag the cue list up front so the mismatch is
    # visible before anyone reaches the shot code (the autokey side below enforces the animation).
    promise_cues: list[str] = []
    promise_shots = _ak_pre.get("shots") if isinstance(_ak_pre.get("shots"), dict) else {}
    for cid, txt in cues.items():
        low = txt.lower()
        _take = re.search(r"\b(?:stole|steals|stolen|missing|gone|vanished|disappeared|hid|hides|took|takes)\b", low)
        # "took one step" / "take a step" is locomotion (the walk guards prove it), not a theft.
        _step = _take and STEP_PHRASE_RE.search(low[_take.start():_take.start() + 24])
        if _take and not _step and not re.search(r"\b(?:no|never|nobody|nothing|wasn't)\b", low):
            # A promise only needs flagging when the frame does not already keep it. Reuse the same
            # evidence the shot-level lock accepts (real prop / held item / transfer act) so a cue
            # whose shot animates the change is not warned about twice.
            _prom_spec = (promise_shots.get(str(cid)) or {}) if isinstance(promise_shots, dict) else {}
            _prom_acts = {str(a.get("kind")) for lst in (_prom_spec.get("acts") or {}).values() for a in (lst or [])}
            _prom_vis = bool(
                _prom_spec.get("props")
                or any((_prom_spec.get("raw") or {}).get(k) for k in ("held", "items", "armor", "boots", "blockProps", "eggs", "volley"))
                or (_prom_acts & {"reach", "present", "carry", "hold", "potionThrow", "throw", "patChest", "pose", "drop"})
            )
            if not _prom_vis:
                promise_cues.append(f"[{cid}]")
    if promise_cues:
        warn(
            f"narration {', '.join(promise_cues)} promises a physical change (stolen/taken/hidden/missing) "
            "— each of those cues MUST animate that exact change on screen (no 'believe me bro')"
        )

    # DIRECTOR-CONTRACT law 4, narration side: a single cue longer than the beat ceiling without a
    # natural split point is a retention leak even before timing exists.
    long_cues = [f"[{cid}] ({len(txt.split())}w)" for cid, txt in cues.items() if len(txt.split()) > 18]
    if long_cues:
        warn(
            f"narration {', '.join(long_cues[:6])} exceed 18 words — split at a full stop into cues of 6-14 words "
            f"so no visual setup outlives {dc.MAX_BEAT_S:.1f}s"
        )

    # 1. Check audio timing / Shorts 178s duration limit vs StoryTime / Simulation long-form limit
    topic_name = str(proj_cfg.get("topic") or "")
    is_storytime = topic_name == "story-time"
    is_simulation = topic_name == "simulation"
    is_longform = is_storytime or is_simulation
    if is_simulation:
        _pw = int(proj_cfg.get("width") or 1920)
        _ph = int(proj_cfg.get("height") or 1080)
        if _pw <= _ph:
            fail(f"SIM_NOT_WIDESCREEN: simulation topic must be 16:9 widescreen (e.g. 1920x1080), got {_pw}x{_ph}")
        _snd_p = proj / "sound.json"
        if not _snd_p.is_file():
            fail("SIM_MISSING_SFX_SPAM: simulation requires sound.json with 1-2 SFX every 2-3s (>=0.45 SFX/s)")
        else:
            try:
                _snd = json.loads(_snd_p.read_text(encoding="utf-8"))
                _sfx_list = _snd.get("sfx") or []
                _sfx_count = sum(max(1, int(x.get("repeat") or 1)) for x in _sfx_list if isinstance(x, dict))
                _sh_p = proj / "anim" / "shots.json"
                _est_sec = 0.0
                if _sh_p.is_file():
                    _sd = json.loads(_sh_p.read_text(encoding="utf-8"))
                    _sr = _sd.get("shots") or []
                    if _sr:
                        _est_sec = (int(_sr[-1].get("b", 0)) + 1) / max(1.0, float(_sd.get("fps") or 30.0))
                if _est_sec >= 20.0:
                    _sfx_rate = _sfx_count / _est_sec
                    if _sfx_rate < 0.45:
                        fail(
                            f"SIM_MISSING_SFX_SPAM: sound.json has {_sfx_count} SFX over {_est_sec:.1f}s "
                            f"({_sfx_rate:.2f} SFX/s < 0.45 SFX/s floor). Pack 1-2 SFX every 2-3 seconds ('Johnny Test SFX spam')!"
                        )
            except Exception as _se:
                warn(f"could not inspect simulation sound.json: {_se}")
    timing_p = proj / "audio" / "timing.json"
    words_p = proj / "audio" / "words.json"
    cue_durs: dict[str, float] = {}
    if timing_p.is_file():
        try:
            td = json.loads(timing_p.read_text(encoding="utf-8"))
            dur = float(td.get("duration", 0) or (td.get("cues", [{}])[-1].get("end", 0) if td.get("cues") else 0))
            if is_longform:
                if dur > 1080.0:
                    fail(f"total {topic_name} duration {dur:.1f}s exceeds 1080.0s (18m CI ceiling)")
                elif is_storytime and dur < 420.0:
                    warn(f"story-time duration {dur:.1f}s is under 7 min (target 9-15 min for full StoryTime episodes)")
            elif dur > 178.0:
                fail(f"total audio duration {dur:.1f}s exceeds 178.0s YouTube Shorts limit")
            for c_item in td.get("cues") or []:
                cid = str(c_item.get("id") or "")
                if cid and "start" in c_item and "end" in c_item:
                    cue_durs[cid] = float(c_item["end"]) - float(c_item["start"])
        except Exception as e:
            warn(f"could not inspect audio/timing.json: {e}")
    elif words_p.is_file():
        try:
            ws = json.loads(words_p.read_text(encoding="utf-8"))
            end_s = float(ws[-1].get("e", ws[-1].get("s", 0))) if ws else 0.0
            if is_longform and end_s > 1080.0:
                fail(f"words.json ends past 1080.0s {topic_name} limit")
            elif not is_longform and end_s > 178.0:
                fail("words.json ends past 178.0s YouTube Shorts limit")
        except Exception as e:
            warn(f"could not inspect audio/words.json: {e}")

    word_frames: list[tuple[str, int]] = []
    if words_p.is_file():
        try:
            _ws_all = json.loads(words_p.read_text(encoding="utf-8"))
            if isinstance(_ws_all, list):
                for _wobj in _ws_all:
                    if isinstance(_wobj, dict) and _wobj.get("w") is not None:
                        word_frames.append((_norm_tok(_wobj.get("w", "")), int(round(float(_wobj.get("s", 0)) * fps_val))))
        except Exception:
            word_frames = []

    if cues and not is_longform:
        _TWIST_WORDS_RE = re.compile(
            r"\b(?:but|until|yet|except|only|banned|forbidden|never|suddenly|one day|nobody|everybody|"
            r"meow|burned|stole|cracked|broke|hid|hiding|hated|scared|terrified|ran|running|"
            r"screamed|jumped|dropped|double[sd]?|refused|crouched|secret|trap|cursed|afraid|couldn't|"
            r"collid(?:e|es|ed|ing)|upside\s+down|two\s+earths|two\s+worlds|crash(?:es|ed|ing)?|vanish(?:es|ed)?)\b|\?"
        )
        _ordered_c = list(cues.items())
        _d0 = cue_durs.get(_ordered_c[0][0], 0.0)
        _hook_text = _ordered_c[0][1].lower()
        if len(_ordered_c) >= 2 and (_d0 <= 2.1 or (_d0 + cue_durs.get(_ordered_c[1][0], 0.0)) <= 3.9):
            _hook_text += " " + _ordered_c[1][1].lower()
        if not _TWIST_WORDS_RE.search(_hook_text):
            enforce_v3(
                "HOOK_NO_TWIST: First 3.5s only states plain setup without landing the weird conflict/twist! "
                "Establish Setting+Role AND drop the twist inside <= 3.5s (e.g. 'we creepers deliver gunpowder in a cave, then one day I heard a meow!')."
            )

    # 1b. BODIES IN WALLS. mc-stage refuses a cast copy whose mob stands inside set geometry
    # ("INSIDE_BLOCK: mob kid at [...] is inside block oak_planks"), and that only surfaces in CI
    # after the whole asset setup has run. Catch it here instead: a figure (or any point along its
    # walk) whose body column intersects a solid set block is unshootable.
    # mc-stage decides "inside a block" with the manifest's real block SHAPES
    # (SOLID_SHAPES = cube/model/multipart; a barrel or a slab is not solid). Without a local manifest
    # the best we can do is a conservative block-name allowlist — and a conservative check that cries
    # wolf on barrels would train everyone to ignore it, so it only speaks when a manifest is present.
    _PARTIAL_BLOCKS = {
        "barrel", "chest", "trapped_chest", "anvil", "cauldron", "composter", "lectern", "stonecutter",
        "grindstone", "lantern", "soul_lantern", "torch", "wall_torch", "campfire", "soul_campfire",
        "flower_pot", "lever", "ladder", "scaffolding", "fence", "fence_gate", "glass_pane",
        "oak_slab", "spruce_slab", "stone_slab", "cobblestone_slab", "oak_stairs", "spruce_stairs",
        "stone_stairs", "cobblestone_stairs", "oak_fence", "spruce_fence", "birch_fence",
    }
    _mc_manifest = ROOT / "mc-assets" / "manifest.json"
    _shapes: dict = {}
    _non_drawable_items: dict[str, str] = {
        "shield": "special",
        "chest": "special",
        "trapped_chest": "special",
        "ender_chest": "special",
        "shulker_box": "special",
        "decorated_pot": "special",
        "conduit": "special",
    }
    if _mc_manifest.is_file():
        try:
            _mm = json.loads(_mc_manifest.read_text(encoding="utf-8"))
            for _bn, _bd in (_mm.get("blocks") or {}).items():
                if isinstance(_bd, dict) and _bd.get("shape"):
                    _shapes[str(_bn).split("[")[0].replace("minecraft:", "")] = _bd["shape"]
            for _inm, _imd in (_mm.get("items") or {}).items():
                if isinstance(_imd, dict) and not _imd.get("blockModel") and not (_imd.get("layers") or []):
                    _non_drawable_items[str(_inm)] = str(_imd.get("kind") or "special")
        except Exception:
            _shapes = {}
    _SOLID_SHAPES = {"cube", "model", "multipart"}

    def _solid_grid(vd: dict) -> set:
        pal = vd.get("palette") or {}
        non_solid = {"air", "water", "lava", "short_grass", "grass", "fern", "dandelion", "poppy",
                     "torch", "oak_sapling", "soil", "farmland"}
        solid: set = set()
        for op in vd.get("ops") or []:
            kind = op.get("op")
            if kind == "block":
                pts, blk = [op.get("at")], op.get("block")
            elif kind == "fill":
                a, b = op.get("from") or [], op.get("to") or []
                if len(a) < 3 or len(b) < 3:
                    continue
                pts = [[x, y, z] for x in range(min(a[0], b[0]), max(a[0], b[0]) + 1)
                       for y in range(min(a[1], b[1]), max(a[1], b[1]) + 1)
                       for z in range(min(a[2], b[2]), max(a[2], b[2]) + 1)]
                blk = op.get("block")
            else:
                continue
            if blk is None:
                continue
            name = str(pal.get(blk, blk)).split("[")[0].replace("minecraft:", "")
            if name in non_solid:
                continue
            # With a manifest, trust the real shape (barrels/slabs/torches are not walls).
            if _shapes:
                if _shapes.get(name) not in _SOLID_SHAPES:
                    continue
            elif name in _PARTIAL_BLOCKS:
                continue
            for q in pts:
                if isinstance(q, list) and len(q) >= 3:
                    solid.add((int(q[0]), int(q[1]), int(q[2])))
        return solid

    def _extra_grids(vd: dict) -> tuple[set, set]:
        """Extract (water_cells, emissive_light_cells) from voxel ops for physical sanity gates."""
        pal = vd.get("palette") or {}
        water_names = {"water", "flowing_water"}
        light_names = {"lantern", "soul_lantern", "glowstone", "sea_lantern", "jack_o_lantern", "shroomlight", "redstone_lamp", "end_rod"}
        waters: set = set()
        lights: set = set()
        for op in vd.get("ops") or []:
            kind = op.get("op")
            if kind == "block":
                pts, blk = [op.get("at")], op.get("block")
            elif kind == "fill":
                a, b = op.get("from") or [], op.get("to") or []
                if len(a) < 3 or len(b) < 3:
                    continue
                pts = [[x, y, z] for x in range(min(a[0], b[0]), max(a[0], b[0]) + 1)
                       for y in range(min(a[1], b[1]), max(a[1], b[1]) + 1)
                       for z in range(min(a[2], b[2]), max(a[2], b[2]) + 1)]
                blk = op.get("block")
            else:
                continue
            if blk is None:
                continue
            name = str(pal.get(blk, blk)).split("[")[0].replace("minecraft:", "")
            target = waters if name in water_names else lights if name in light_names else None
            if target is None:
                continue
            for q in pts:
                if isinstance(q, list) and len(q) >= 3:
                    target.add((int(q[0]), int(q[1]), int(q[2])))
        return waters, lights

    _grids: dict = {}
    _water_grids: dict = {}
    _light_grids: dict = {}
    _cast_h: dict = {}
    try:
        # anim/autokey.json is the document that actually records cast heights (body height matters for
        # whether the head is in the wall, not just the feet).
        _akp = proj / "anim" / "autokey.json"
        _pcfg = json.loads(_akp.read_text(encoding="utf-8")) if _akp.is_file() else {}
        for _cid, _cs in (_pcfg.get("cast") or {}).items():
            try:
                _cast_h[_cid] = float(_cs.get("h") or 1.8)
            except (TypeError, ValueError):
                _cast_h[_cid] = 1.8
    except Exception:
        pass

    def _body_hits(grid: set, at, h: float) -> tuple | None:
        """(block, xyz) where the body column is inside solid set geometry, else None."""
        import math as _m
        x, y, z = float(at[0]), float(at[1]), float(at[2])
        bx, bz = _m.floor(x), _m.floor(z)
        on_top = abs(y - round(y)) < 0.02
        foot = round(y) if on_top else _m.floor(y)
        yy = foot if on_top else foot + 1
        while yy < y + h - 0.02:
            if (bx, yy, bz) in grid:
                return (bx, yy, bz)
            yy += 1
        return None

    # 2. Check sets/*.voxel.json for multipart / static bell blocks
    sets_dir = proj / "sets"
    set_ids = set()
    _set_blocks: dict[str, set[str]] = {}
    _set_sky: dict[str, str] = {}
    _set_mob_ids: dict[str, set[str]] = {}
    _spot_keys: set[str] = set()
    if (sets_dir / "spots.json").is_file():
        try:
            _sp_d = json.loads((sets_dir / "spots.json").read_text(encoding="utf-8"))
            if isinstance(_sp_d, dict):
                _spot_keys = set(_sp_d.keys())
        except Exception:
            pass
    if sets_dir.is_dir():
        for vf in sorted(sets_dir.glob("*.voxel.json")):
            sid = vf.stem.replace(".voxel", "")
            set_ids.add(sid)
            _sblks: set[str] = set()
            try:
                vd = json.loads(vf.read_text(encoding="utf-8"))
                _set_mob_ids[sid] = {str(m["id"]) for m in (vd.get("mobs") or []) if isinstance(m, dict) and m.get("id")}
                sky_preset = str((vd.get("sky") or {}).get("preset") or "")
                if sky_preset:
                    _set_sky[sid] = sky_preset
                if sky_preset and sky_preset not in {"day", "sunset", "night", "nether", "cave", "end"}:
                    fail(f"sets/{vf.name}: invalid sky.preset '{sky_preset}' (must be one of day/sunset/night/nether/cave/end)")
                pal = vd.get("palette") or {}
                for pk, full_blk in pal.items():
                    blk_id = str(full_blk).split("[")[0].replace("minecraft:", "")
                    _sblks.add(blk_id)
                    if blk_id in BANNED_SET_BLOCKS:
                        fail(f"sets/{vf.name}: banned block '{blk_id}' (key '{pk}') causes mc-validate/STALE errors. Use glass/oak_log/gilded_blackstone.")
                for _op0 in vd.get("ops") or []:
                    if isinstance(_op0, dict) and _op0.get("block"):
                        _b0 = str(_op0["block"]).split("[")[0].replace("minecraft:", "")
                        _sblks.add(str(pal.get(_b0, _b0)).split("[")[0].replace("minecraft:", ""))
                _set_blocks[sid] = _sblks
                # Check roofed wood/carpet interior rooms have y=-2 ground subfloor OR outer ground collar so backdropLand.ts never grows grass hills indoors!
                _GROUND_BLKS = {"stone", "cobblestone", "dirt", "grass_block", "coarse_dirt", "sand", "gravel", "bedrock", "deepslate", "andesite"}
                _fl_xz, _sub_xz, _rf_xz = set(), set(), set()
                _gmx0, _gmx1, _gmz0, _gmz1 = 9e9, -9e9, 9e9, -9e9
                for _op in vd.get("ops") or []:
                    if not isinstance(_op, dict):
                        continue
                    _bn = str(_op.get("block") or "").split("[")[0].replace("minecraft:", "")
                    _k = _op.get("op")
                    if _k == "block":
                        _x, _y, _z = _op["at"]
                        if _bn in _GROUND_BLKS and _y >= -2:
                            _gmx0, _gmx1 = min(_gmx0, _x), max(_gmx1, _x)
                            _gmz0, _gmz1 = min(_gmz0, _z), max(_gmz1, _z)
                        if _y == -1 and ("planks" in _bn or "wool" in _bn or "carpet" in _bn):
                            _fl_xz.add((_x, _z))
                        if _y == -2 and _bn in _GROUND_BLKS:
                            _sub_xz.add((_x, _z))
                        if _y >= 4 and ("planks" in _bn or "bricks" in _bn or "log" in _bn):
                            _rf_xz.add((_x, _z))
                    elif _k == "fill":
                        _x0, _y0, _z0 = _op["from"]
                        _x1, _y1, _z1 = _op["to"]
                        _x0, _x1 = sorted((_x0, _x1))
                        _y0, _y1 = sorted((_y0, _y1))
                        _z0, _z1 = sorted((_z0, _z1))
                        if _bn in _GROUND_BLKS and _y1 >= -2:
                            _gmx0, _gmx1 = min(_gmx0, _x0), max(_gmx1, _x1)
                            _gmz0, _gmz1 = min(_gmz0, _z0), max(_gmz1, _z1)
                        if _y0 <= -1 <= _y1 and ("planks" in _bn or "wool" in _bn or "carpet" in _bn):
                            for _xx in range(_x0, _x1 + 1):
                                for _zz in range(_z0, _z1 + 1):
                                    _fl_xz.add((_xx, _zz))
                        if _y0 <= -2 <= _y1 and _bn in _GROUND_BLKS:
                            for _xx in range(_x0, _x1 + 1):
                                for _zz in range(_z0, _z1 + 1):
                                    _sub_xz.add((_xx, _zz))
                        if _y1 >= 4 and ("planks" in _bn or "bricks" in _bn or "log" in _bn):
                            for _xx in range(_x0, _x1 + 1):
                                for _zz in range(_z0, _z1 + 1):
                                    _rf_xz.add((_xx, _zz))
                _cov = _fl_xz & _rf_xz
                if len(_cov) >= 48:
                    _has_collar = (_gmx1 > _gmx0) and all(_gmx0 < _xx < _gmx1 and _gmz0 < _zz < _gmz1 for _xx, _zz in _cov)
                    if len(_cov & _sub_xz) < len(_cov) * 0.5 and not _has_collar:
                        enforce(f"sets/{vf.name}: INTERIOR_HILL_LEAK — roofed wood/carpet interior ({len(_cov)} tiles) has no y=-2 stone/cobblestone subfloor or outer ground collar; backdropLand.ts will grow grass hills inside the room! Call st.add_interior_subfloor(x0, z0, x1, z1).")
            except Exception as e:
                fail(f"sets/{vf.name}: invalid JSON ({e})")

    # 3. Check sound.json presence (prevents CI 'Build music and effects mix' failure), tracks, sad-track non-loop rule, & run sound.py check
    sound_p = proj / "sound.json"
    if not sound_p.is_file() and fw_ver >= 4:
        fail(
            f"MISSING_SOUND_JSON: {slug}/sound.json is missing (CI 'Build music and effects mix' will crash!). "
            f"FIX: run `python3 scripts/sound.py draft {slug}` to scaffold valid music/beds/sfx."
        )
    if sound_p.is_file():
        try:
            sd = json.loads(sound_p.read_text(encoding="utf-8"))
            music = sd.get("music") or {}
            tracks = []
            if music.get("track"):
                tracks.append(("music.track", music["track"], music.get("loop", True)))
            for idx, sec in enumerate(music.get("sections") or []):
                if sec.get("track"):
                    tracks.append((f"music.sections[{idx}].track", sec["track"], sec.get("loop", True)))
            for loc, tpath, loop_val in tracks:
                if not (ROOT / tpath).is_file():
                    fail(f"sound.json {loc}: missing audio file '{tpath}'")
                if "in_this_town_sad" in str(tpath) and loop_val is not False:
                    fail(f"sound.json {loc}: 'in_this_town_sad.m4a' MUST have '\"loop\": false' (never loop the 39.2s sad theme!)")
            for idx, sec in enumerate(music.get("sections") or []):
                mood = sec.get("mood")
                if VALID_MOODS and mood and mood not in VALID_MOODS:
                    fail(f"sound.json music.sections[{idx}].mood='{mood}' unknown (valid: {sorted(VALID_MOODS)})")
            for idx, bed in enumerate(sd.get("beds") or []):
                bname = bed.get("bed")
                if VALID_BEDS and bname and bname not in VALID_BEDS:
                    fail(f"sound.json beds[{idx}].bed='{bname}' unknown (valid: {sorted(VALID_BEDS)})")
            for idx, fx in enumerate(sd.get("sfx") or []):
                sname = fx.get("sfx")
                if VALID_SFX and sname not in VALID_SFX:
                    fail(f"sound.json sfx[{idx}]: unknown sfx '{sname}' (run: python3 scripts/sound.py list)")
                cue_id = str(fx.get("cue", ""))
                word = fx.get("word")
                if word and cue_id in cues:
                    nw = re.sub(r"[^a-z0-9']+", "", str(word).lower())
                    if nw not in _norm_words(cues[cue_id]):
                        fail(f"sound.json sfx[{idx}] (cue {cue_id}): word '{word}' not found in narration line [{cue_id}] ('{cues[cue_id]}')")
            if "in-this-town" in str(proj_cfg.get("topic") or slug):
                has_sad_section = any(str(s.get("mood") or "") == "sad" for s in (music.get("sections") or []))
                has_sad_track = any(
                    ("in_this_town_sad" in str(t[1])) or (t[2] is False and has_sad_section and (ROOT / str(t[1])).is_file())
                    for t in tracks
                )
                sad_words = sum(
                    1 for t in cues.values()
                    if any(w in t.lower() for w in ("cry", "tears", "hated", "alone", "injured", "cracked", "forgive", "sorry", "rejected", "limbo"))
                )
                if sad_words >= 2 and not has_sad_track:
                    enforce("sound.json: sad/deepening beats detected in narration.md without 'assets/music/in_this_town_sad.m4a' ('loop': false)")
        except Exception as e:
            fail(f"sound.json invalid: {e}")

    # 4. Check anim/project.json vs autokey.json vs staged direction.json FX contracts
    autokey_p = proj / "anim" / "autokey.json"
    staged_dir_p = ROOT / "public" / "mc-preview" / slug / "short" / "direction.json"

    main_hero_id: str | None = None
    ak: dict = {}
    shots: dict = {}
    if autokey_p.is_file():
        ak = json.loads(autokey_p.read_text(encoding="utf-8"))
        cast_dict = ak.get("cast") or {}
        cast = set(cast_dict.keys())
        shots = ak.get("shots") or {}
        main_hero_id = "hero" if "hero" in cast_dict else ("kid" if "kid" in cast_dict else (next(iter(cast_dict), None)))
        if len(cast_dict) >= 2:
            _seen_cast_sigs: dict[tuple, str] = {}
            for _cid_s, _ccfg in cast_dict.items():
                if not isinstance(_ccfg, dict) or _ccfg.get("allowClone"):
                    continue
                _cmob = str(_ccfg.get("mob") or "")
                _cskin = str(_ccfg.get("skin") or "")
                _cvar = str(_ccfg.get("variant") or "")
                _covs = tuple(sorted(str(x) for x in (_ccfg.get("overlays") or [])))
                _csig = (_cmob, _cskin, _cvar, _covs, bool(_ccfg.get("baby")), bool(_ccfg.get("vampire")), bool(_ccfg.get("beard")), round(float(_ccfg.get("scale") or 1.0), 2))
                if _csig in _seen_cast_sigs:
                    _pcid = _seen_cast_sigs[_csig]
                    _base_a = re.sub(r"-?\d+$", "", _pcid)
                    _base_b = re.sub(r"-?\d+$", "", str(_cid_s))
                    _root_a = _base_a.split("-")[0]
                    _root_b = _base_b.split("-")[0]
                    if _base_a != _base_b and not (_root_a == _root_b and len(_root_a) >= 2):
                        enforce_v3(
                            f"autokey cast: DUPLICATE_CAST_SKIN — '{_cid_s}' has identical visual appearance to '{_pcid}' "
                            f"({_cmob}, skin={_cskin or _cvar or _covs}). Give distinct characters distinct skins/variants from `templates/reusable/cast_skins.py`!"
                        )
                else:
                    _seen_cast_sigs[_csig] = str(_cid_s)
        # 1c. PROPS: the voxel PropPlacement schema is a strictObject whose `at` and `heldBy` are REQUIRED
        # (nullable, but they must be present). A prop written as {"id","item","at"} stages as
        # "VOXEL_SCHEMA: expected string, received undefined" only after a full CI asset run.
        for _sid, _ss in (shots or {}).items():
            for _pi, _pp in enumerate(_ss.get("props") or []):
                if not isinstance(_pp, dict):
                    continue
                # mcshort/build.py normalises props as {"at": None, "facing": 0, **p} before staging, so a
                # HELD prop may legitimately omit `at` and a RESTING prop may omit `heldBy`. What the strict
                # PropPlacement schema actually needs is exactly one of them - the rest is filled in.
                # Validate the prop the way mcshort/autokey.py:690 actually stages it:
                #   props = [{"at": None, "heldBy": None, "facing": 0, **p} for p in props]
                # so `at` / `heldBy` / `facing` may all be omitted in autokey.json and are filled in
                # before cast_set(). Checking the RAW dict here would flag every such prop.
                _n = {"at": None, "heldBy": None, "facing": 0, **_pp}
                # the zod refine: exactly one of at / heldBy is null
                if (_n.get("at") is None) == (_n.get("heldBy") is None):
                    fail(f"autokey shot {_sid}: prop '{_pp.get('id')}' must be exactly one of placed or held "
                         f"(at={_n.get('at')!r}, heldBy={_n.get('heldBy')!r})")
                if not any(k in _pp for k in ("item", "block", "chest")):
                    fail(f"autokey shot {_sid}: prop '{_pp.get('id')}' has none of item/block/chest — nothing to draw")
                # PropPlacement is a z.strictObject: an unknown key is a hard VOXEL_SCHEMA error
                # ("Unrecognized key: keys"). A prop is a static placement — animate motion with raw.items,
                # not by keying the prop.
                _unknown = sorted(set(_pp) - {"id", "item", "block", "chest", "open", "at", "heldBy", "facing", "scale"})
                if _unknown:
                    fail(f"autokey shot {_sid}: prop '{_pp.get('id')}' has unknown key(s) {_unknown} — PropPlacement "
                         f"is strict (id/item/block/chest/open/at/heldBy/facing/scale). Animate a moving prop "
                         f"with raw.items or raw.blockfx instead of keying it")

        if ak.get("shader") and ak["shader"] not in VALID_SHADERS:
            fail(f"autokey.json invalid shader '{ak['shader']}' (valid: {sorted(VALID_SHADERS)})")

        # Enforce official channel skins on in-this-town / server-lore (ban lazy 'steve'/'alex' defaults)
        _proj_topic = str(proj_cfg.get("topic") or ak.get("cameraStyle") or "")
        _fw_check = int(max(proj_cfg.get("frameworkVersion") or 0, ak.get("frameworkVersion") or 0) or 1)
        if _fw_check >= 4 and _proj_topic in ("in-this-town", "server-lore"):
            for _cid, _cdef in (ak.get("cast") or {}).items():
                if not isinstance(_cdef, dict) or _cdef.get("mob", "player") != "player" or _cdef.get("allow_default_skin"):
                    continue
                _sk = str(_cdef.get("skin") or "").strip().lower()
                if _sk in ("", "steve", "wide/steve", "alex", "slim/alex"):
                    fail(
                        f"DEFAULT_STEVE_ALEX_SKIN: cast '{_cid}' uses generic skin '{_sk or '(empty)'}' on topic '{_proj_topic}'! "
                        "Use the official channel skins from templates/reusable/cast_skins.py (e.g. 'wide/itt_red', 'wide/itt_girl', 'wide/itt_kid', 'wide/server_owner', 'wide/mv_hero')."
                    )

        if shots and proj_cfg.get("sections"):
            sec1 = proj_cfg["sections"].get("1")
            sids = sorted(shots.keys())
            if isinstance(sec1, list) and len(sec1) == 2 and sids:
                if sec1[0] != sids[0] or sec1[1] != sids[-1]:
                    fail(f"anim/project.json sections['1']={sec1} does not match autokey shots {sids[0]}..{sids[-1]} (rebuild with ShotBuilder or update project.json!)")

        # maxCuts is an *editing-run* budget: how many hard jumps you may make while staying in the
        # same location. A change of location is already a cut in the renderer, so it starts a new
        # run instead of spending the budget (otherwise any film with 4+ scenes fails by construction).
        max_cuts = int(ak.get("maxCuts", 6))
        cuts, run_set, worst = 0, None, 0
        def _montage(v) -> bool:
            return "montage" in ((v.get("raw") or {}).get("tags") or []) or "montage" in (v.get("tags") or [])
        for v in sorted(shots.values(), key=lambda x: x.get("id", "")):
            s_set = v.get("set")
            if s_set != run_set:
                run_set, cuts = s_set, 0
            if "_scene" in ((v.get("raw") or {}).get("tags") or []):
                cuts = 0
            if v.get("cut"):
                cuts += 1
                worst = max(worst, cuts if not _montage(v) else min(cuts, max_cuts))
        if worst > max_cuts:
            fail(f"autokey.json has {worst} cuts in one location, exceeding maxCuts={max_cuts}")

        seen_zones: set[tuple[str, int, int]] = set()
        prev_zone: tuple[str, int, int] | None = None
        zone_streak = 0
        streak_start = ""
        cam_reuse_sig: tuple | None = None
        cam_reuse_streak = 0
        cam_reuse_start = ""
        preset_prev: str | None = None
        preset_streak = 0
        preset_start = ""
        has_explainer_ui = False
        media_shots_cnt = 0
        fullscreen_media_cnt = 0
        checked_clip_durs: dict[str, float] = {}
        prev_set_name: str | None = None
        prev_figs: set[str] = set()
        prev_end_pos: dict[str, list[float]] = {}
        prev_acts: dict[str, list[dict]] = {}
        prev_spoke: bool = False
        ordered_shots = sorted(shots.items(), key=lambda kv: _shot_sort_key(kv[0]))
        first_sid = ordered_shots[0][0] if ordered_shots else None
        _cum_nar: list[str] = []
        established_leads: set[str] = set()
        rear_shots: list[str] = []
        rear_streak = 0
        prev_rear_sid = ""
        for idx_s, (sid, sspec) in enumerate(ordered_shots):
            _cur_cue = cues.get(sid, "").lower()
            _cum_nar.append(_cur_cue)
            _story_so_far = " ".join(_cum_nar)
            s_set = sspec.get("set") or proj_cfg.get("defaultSet") or ""
            if sspec.get("set") and set_ids and sspec["set"] not in set_ids:
                fail(f"autokey shot {sid}: set '{sspec['set']}' not found in sets/ ({sorted(set_ids)})")

            figs = sspec.get("figs") or {}
            cue_low_indoor = cues.get(sid, "").lower()
            if re.search(r"\b(?:inside (?:my|the|our) house|in the kitchen|at the (?:kitchen )?table|count(?:ing)? fish on|under my bed|inside my room)\b", cue_low_indoor) and not re.search(r"\b(?:outside|headed toward|walked into|went back into)\b", cue_low_indoor):
                is_int_name = any(w in s_set.lower() for w in ("house", "int", "room", "kitchen", "bed", "home"))
                _vf_in = sets_dir / f"{s_set}.voxel.json"
                has_int_pal = False
                if _vf_in.is_file():
                    try:
                        _pal_vals = " ".join(str(v) for v in (json.loads(_vf_in.read_text(encoding="utf-8")).get("palette") or {}).values())
                        has_int_pal = any(k in _pal_vals for k in ("furnace", "heavy_weighted_pressure_plate", "red_carpet", "white_carpet", "crafting_table"))
                    except Exception:
                        pass
                if not is_int_name and not has_int_pal:
                    enforce(f"autokey shot {sid}: narration describes an indoor kitchen/bedroom scene, but set '{s_set}' looks outdoor — stage Stage.add_house_interior(...) instead of reusing outdoor streets!")
            # bodies in walls (see 1b above): the figure's own at, its keys, and every point it walks
            _g = None
            _sid_set = sspec.get("set") or proj_cfg.get("defaultSet")
            if sets_dir.is_dir() and _sid_set:
                _vf = sets_dir / f"{_sid_set}.voxel.json"
                if _vf.is_file():
                    if _sid_set not in _grids:
                        try:
                            _grids[_sid_set] = _solid_grid(json.loads(_vf.read_text(encoding="utf-8")))
                        except Exception:
                            _grids[_sid_set] = set()
                    _g = _grids[_sid_set]
            _chest_boxes = [
                (float(pr["at"][0]), float(pr["at"][1]), float(pr["at"][2]), max(0.8, float(pr.get("scale", 1.0))))
                for pr in (sspec.get("props") or [])
                if isinstance(pr, dict) and pr.get("chest") and _is_v3(pr.get("at"))
            ] + [
                (float(ch["at"][0]) + 0.5, float(ch["at"][1]), float(ch["at"][2]) + 0.5, 1.0)
                for ch in ((sspec.get("raw") or {}).get("chests") or [])
                if isinstance(ch, dict) and _is_v3(ch.get("at"))
            ]
            if _g or _chest_boxes:
                for _fid, _fs in figs.items():
                    if not isinstance(_fs, dict) or _fs.get("hidden"):
                        continue
                    _hh = _cast_h.get(_fid, 1.8)
                    _samples = []
                    _p = _fs.get("at")
                    if isinstance(_p, list) and len(_p) >= 3:
                        _samples.append((_p, "at"))
                    _fkeys = [k for k in (_fs.get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at")) and not k.get("hidden")]
                    for _k in _fkeys:
                        _samples.append((_k["at"], f"f{_k.get('f')}"))
                    for _i in range(len(_fkeys) - 1):
                        _A, _B = _fkeys[_i]["at"], _fkeys[_i + 1]["at"]
                        for _pt in _interp_pts(_A, _B):
                            _samples.append((_pt, f"keys@{_fkeys[_i].get('f')}->{_fkeys[_i + 1].get('f')}"))
                    _via = ((_fs.get("walk") or {}).get("via") or [])
                    for _i in range(len(_via) - 1):
                        _A, _B = _via[_i], _via[_i + 1]
                        if not (isinstance(_A, list) and isinstance(_B, list)) or len(_A) < 3 or len(_B) < 3:
                            continue
                        for _pt in _interp_pts(_A, _B):
                            _samples.append((_pt, "walk"))
                    if _g:
                        _is_ud = bool((cast_dict.get(_fid) or {}).get("upsideDown"))
                        for _pt, _where in _samples:
                            _chk_pt = [_pt[0], float(_pt[1]) - _hh, _pt[2]] if _is_ud else _pt
                            _hit = _body_hits(_g, _chk_pt, _hh)
                            if _hit:
                                enforce(f"autokey shot {sid}: '{_fid}' stands inside set block at {list(_hit)} "
                                        f"({_where} {list(_pt)}) — mc-stage will refuse this cast copy (INSIDE_BLOCK). "
                                        f"Move the figure out of the wall (the set's walkable lane is open ground).")
                                break
                    if _chest_boxes:
                        for _cx, _cy, _cz, _csc in _chest_boxes:
                            _rad = 0.44 * _csc
                            # Collect dynamic path segments touching chest horizontally without jumping over rim
                            _segs: list[tuple[list, list, str]] = []
                            for _i in range(len(_fkeys) - 1):
                                _segs.append((_fkeys[_i]["at"], _fkeys[_i + 1]["at"], "keys"))
                            for _i in range(len(_via) - 1):
                                if isinstance(_via[_i], list) and isinstance(_via[_i + 1], list):
                                    _segs.append((_via[_i], _via[_i + 1], "walk"))
                            _phased = False
                            for _A, _B, _kind_seg in _segs:
                                _dA = max(abs(float(_A[0]) - _cx), abs(float(_A[2]) - _cz))
                                _dB = max(abs(float(_B[0]) - _cx), abs(float(_B[2]) - _cz))
                                if _dA <= _rad and _dB <= _rad:
                                    continue
                                for _pt in _interp_pts(_A, _B, step=0.20):
                                    if abs(_pt[0] - _cx) < _rad and abs(_pt[2] - _cz) < _rad and _pt[1] < _cy + 0.48 * _csc:
                                        fail(
                                            f"autokey shot {sid}: CHEST_PHASE — '{_fid}' walks/phases horizontally through chest at "
                                            f"[{_cx}, {_cy}, {_cz}] ({_kind_seg} {[round(v, 2) for v in _pt]}). "
                                            f"Animate a jump arc UP over the rim (y >= {_cy + 0.85 * _csc:.2f}) instead of walking through solid wood!"
                                        )
                                        _phased = True
                                        break
                                if _phased:
                                    break
            pts = []
            # props: a prop placed inside set geometry is also rejected by mc-stage
            # ("INSIDE_BLOCK: prop bucket at [...] is inside a block")
            if _g:
                for _pp in (sspec.get("props") or []):
                    if not isinstance(_pp, dict):
                        continue
                    _pa = _pp.get("at")
                    if not (isinstance(_pa, list) and len(_pa) >= 3):
                        continue
                    # mc-stage's exact rule: the single voxel at floor(y + 0.01) must be open
                    # (a prop resting ON a block has its base 0.01 into the air above it).
                    import math as _m2
                    _ph = (_m2.floor(_pa[0]), _m2.floor(_pa[1] + 0.01), _m2.floor(_pa[2]))
                    _ph = _ph if _ph in _g else None
                    if _ph:
                        enforce(f"autokey shot {sid}: prop '{_pp.get('id')}' sits inside set block at {list(_ph)} "
                                f"(at {_pa}) — mc-stage refuses this cast copy (INSIDE_BLOCK). Move it into open space.")

            for fv in figs.values():
                p = fv.get("at") or ((fv.get("walk") or {}).get("via") or [None])[0]
                if _is_v3(p):
                    pts.append(p)
            if pts:
                cur_zone = (str(s_set or ""), round(sum(p[0] for p in pts) / len(pts) / 10), round(sum(p[2] for p in pts) / len(pts) / 10))
                seen_zones.add(cur_zone)
                if cur_zone == prev_zone:
                    zone_streak += 1
                    if zone_streak == 10:
                        warn(f"shots {streak_start}..{sid}: {zone_streak} consecutive shots in one 10m spot {cur_zone} — verify framing/angle varies clearly each beat")
                else:
                    prev_zone = cur_zone
                    zone_streak = 1
                    streak_start = sid
            _az_now = (sspec.get("cam") or {}).get("azimuth")
            _shot_now = str((sspec.get("cam") or {}).get("shot") or "")
            _subj_now = (sspec.get("cam") or {}).get("subject")
            _subj_bucket = (
                (round(float(_subj_now["at"][0]) / 2), round(float(_subj_now["at"][2]) / 2))
                if isinstance(_subj_now, dict) and _is_v3(_subj_now.get("at"))
                else str(_subj_now or "")
            )
            _sig_now = (str(s_set or ""), _shot_now, round(float(_az_now) / 14) if isinstance(_az_now, (int, float)) else None, _subj_bucket)
            if not sspec.get("cut") and _sig_now == cam_reuse_sig and not (sspec.get("cam") or {}).get("shots"):
                cam_reuse_streak += 1
                if cam_reuse_streak == 3:
                    enforce(f"shots {cam_reuse_start}..{sid}: CAMERA_REUSE — 3+ consecutive shots use nearly identical camera setup/angle/subject — vary framing, reverse angle, or add sub_shots!")
            else:
                cam_reuse_sig = _sig_now
                cam_reuse_streak = 1
                cam_reuse_start = sid
            _has_sub = bool((sspec.get("cam") or {}).get("shots") or (sspec.get("cam") or {}).get("moves"))
            if _shot_now and not _has_sub and _shot_now == preset_prev:
                preset_streak += 1
                if preset_streak == 3:
                    enforce(f"shots {preset_start}..{sid}: CAMERA_PRESET_STREAK — 3+ consecutive '{_shot_now}' framing shots without sub_shots — alternate angles (two_shot, over_shoulder, wide, hero, high_angle)!")
            else:
                preset_prev = _shot_now if not _has_sub else None
                preset_streak = 1 if _shot_now and not _has_sub else 0
                preset_start = sid

            cam_spec = sspec.get("cam") or {}
            _is_hook_shot = sid == first_sid
            if sid in shot_bounds:
                _is_hook_shot = _is_hook_shot or (float(shot_bounds[sid][0]) / max(1.0, float(fps_val)) < 3.0)
            if _is_hook_shot:
                try:
                    from mcshort import cam_director as _cam_director
                    for _zi in _cam_director.zoom_audit(cam_spec, is_hook=True):
                        enforce(f"autokey shot {sid}: HOOK_OVERZOOM — {_zi}")
                except Exception:
                    pass
            shot_preset = str(cam_spec.get("shot") or "")
            subj = cam_spec.get("subject")
            raw_tags = (sspec.get("raw") or {}).get("tags") or []
            _sub_presets = [str((sc or {}).get("shot") or "") for sc in (cam_spec.get("shots") or []) if isinstance(sc, dict)]
            _shot_is_rear = (
                shot_preset in _REAR_SHOT_PRESETS
                or any(sp in _REAR_SHOT_PRESETS for sp in _sub_presets)
            )
            if sid == first_sid and (shot_preset in _REAR_SHOT_PRESETS | {"pov"} or (_sub_presets and _sub_presets[0] in _REAR_SHOT_PRESETS | {"pov"})) and "allow_rear_hook" not in raw_tags:
                enforce_v3(
                    f"autokey shot {sid}: HOOK_BACK_TO_CAMERA — Shot 01 opens with '{_sub_presets[0] if _sub_presets else shot_preset}' (back of head)! "
                    "Open Shot 01 facing the character (`three_quarter`, `two_shot`, `low_angle`, `hero`) so viewers see face & expression in 0-3s!"
                )
            if _shot_is_rear:
                rear_shots.append(sid)
                rear_streak += 1
                if rear_streak == 2:
                    enforce_v3(
                        f"shots {prev_rear_sid}..{sid}: BACK_SHOT_STREAK — 2+ consecutive rear/over-shoulder shots stare at characters' backs! "
                        "Cut back to frontal three_quarter, two_shot, low_angle, or face_closeup."
                    )
                prev_rear_sid = sid
            else:
                rear_streak = 0
            allow_sidelook = any(isinstance(t, str) and t == "allow_sidelook" for t in raw_tags)
            cam_closeups = {"face_closeup", "reaction_closeup", "ecu_eye", "closeup"}
            if not allow_sidelook and shot_preset in cam_closeups and isinstance(subj, str) and not subj.startswith(("two:", "group:")):
                sfid = subj[5:] if subj.startswith("face:") else subj
                sf = figs.get(sfid) or {}
                slook = sf.get("look")
                if isinstance(slook, str) and slook != "cam" and slook in figs and not sf.get("walk") and not sf.get("keys"):
                    sat = sf.get("at") or ((sf.get("walk") or {}).get("via") or [None])[0]
                    oat = (figs.get(slook) or {}).get("at") or (((figs.get(slook) or {}).get("walk") or {}).get("via") or [None])[0]
                    if _is_v3(sat) and _is_v3(oat):
                        dist_lk = ((oat[0] - sat[0]) ** 2 + (oat[2] - sat[2]) ** 2) ** 0.5
                        if dist_lk > 2.4:
                            enforce(f"autokey shot {sid}: tight closeup '{shot_preset}' has '{sfid}' looking away at faraway '{slook}' ({dist_lk:.1f}m) — frame both with two_shot/over_shoulder or bring them closer")

            if is_v3 and figs:
                _valid_refs = set(figs.keys()) | _set_mob_ids.get(str(s_set or ""), set()) | _spot_keys
                def _check_subj_ref(sv, label: str) -> None:
                    refs: list[str] = []
                    if isinstance(sv, str):
                        if sv.startswith(("two:", "group:")):
                            refs = [x.strip() for x in sv.split(":", 1)[1].split(",") if x.strip()]
                        elif sv.startswith("face:"):
                            refs = [sv[5:]]
                        else:
                            refs = [sv]
                    elif isinstance(sv, dict) and isinstance(sv.get("targets"), list):
                        refs = [str(x) for x in sv["targets"] if isinstance(x, str)]
                    for _rf in refs:
                        if _rf not in _valid_refs:
                            enforce_v3(f"autokey shot {sid}: INVALID_CAM_SUBJECT — {label} target '{_rf}' not in shot figs {sorted(figs)}!")
                if subj is not None:
                    _check_subj_ref(subj, "cam.subject")
                for _si, _sp_s in enumerate(cam_spec.get("shots") or []):
                    if isinstance(_sp_s, dict) and _sp_s.get("subject") is not None:
                        _check_subj_ref(_sp_s["subject"], f"cam.shots[{_si}].subject")
                for _fid_l, _fv_l in figs.items():
                    if not isinstance(_fv_l, dict):
                        continue
                    _lk_s = _fv_l.get("look")
                    if isinstance(_lk_s, str) and _lk_s != "cam" and _lk_s not in _valid_refs:
                        enforce_v3(f"autokey shot {sid}: INVALID_LOOK_TARGET — '{_fid_l}' has look='{_lk_s}', which is not in shot figs {sorted(figs)}!")

            # Check 4.0s visual hold retention ceiling (law 4). ≥ 2x the ceiling is an automatic FAIL:
            # no amount of camera nudging saves a 6-9 s single setup on a Shorts feed.
            dur = cue_durs.get(sid)
            if dur is not None and dur > 3.8:
                sub_parts = cam_spec.get("shots") or cam_spec.get("moves") or []
                if isinstance(cam_spec.get("shots"), list) and len(cam_spec["shots"]) >= 2 and not is_longform:
                    _sigs = {
                        (
                            str((sp or {}).get("shot") or ""),
                            str((sp or {}).get("subject") or ""),
                            (sp or {}).get("azimuth"),
                            (sp or {}).get("elevation"),
                        )
                        for sp in cam_spec["shots"] if isinstance(sp, dict)
                    }
                    if len(_sigs) <= 1:
                        enforce_v3(
                            f"shot {sid}: SUBSHOT_FAKE_CUT — sub_shots repeats identical shot/subject/angle across {dur:.2f}s! "
                            "Vary shot preset, subject, or azimuth between sub_shots."
                        )
                _has_mid_media = any(
                    isinstance(m, dict) and str(m.get("from", "0")) not in ("0", "")
                    for m in ((sspec.get("raw") or {}).get("media") or [])
                )
                _hard_ceil = (dc.MAX_BEAT_S * 2) if is_v3 else max(7.5, dc.MAX_BEAT_S * 2)
                if dur >= _hard_ceil and not is_longform:
                    fail(f"shot {sid} holds a single visual setup for {dur:.2f}s (>= {_hard_ceil:.1f}s) — a beat must change every {dc.MAX_BEAT_S:.1f}s max; split the line or add sub_shots=[...]")
                elif sid == first_sid and len(sub_parts) < 2 and not sspec.get("reveal"):
                    enforce(f"shot {sid}: HOOK_SLOW — opening hook holds {dur:.2f}s (> 3.8s) on one angle — tighten hook cue or add sub_shots=[...]!")
                elif not is_longform and len(sub_parts) < 2 and not sspec.get("reveal"):
                    if dur > 4.0:
                        enforce(f"shot {sid} holds a single visual setup for {dur:.2f}s (> 4.0s retention ceiling) — split line into two cues OR add sub_shots=[...]!")
                    elif dur > dc.MAX_BEAT_S + 0.15:
                        enforce_v3(f"shot {sid} holds one camera setup for {dur:.2f}s (> {dc.MAX_BEAT_S:.1f}s target) — shift scene/camera every 2-3s (split cue or add sub_shots=[...]!)")
                elif is_storytime and dur > 4.5 and len(sub_parts) < 2 and not sspec.get("reveal") and not _has_mid_media:
                    enforce(f"shot {sid} holds {dur:.2f}s (> 4.5s) in story-time without sub_shots or mid-shot media reveal — add sub_shots=[...] or media pop-in!")
            elif dur is not None and dur > dc.MAX_BEAT_S + 0.15 and not is_longform:
                _sub_p = cam_spec.get("shots") or cam_spec.get("moves") or []
                if len(_sub_p) < 2 and not sspec.get("reveal"):
                    enforce_v3(f"shot {sid} holds one camera setup for {dur:.2f}s (> {dc.MAX_BEAT_S:.1f}s target) — shift scene/camera every 2-3s (split cue or add sub_shots=[...]!)")

            all_actors = cast | set(figs.keys())
            for cid in cast:
                if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(cid)):
                    enforce(f"autokey cast id '{cid}' must be kebab-case (^[a-z0-9]+(-[a-z0-9]+)*$, no underscores)")
            acts = sspec.get("acts") or {}
            sitting_actors = set()
            for afid, alist in acts.items():
                if afid not in all_actors:
                    warn(f"autokey shot {sid}: act actor '{afid}' not in cast/figs")
                mob_type = str((cast_dict.get(afid) or {}).get("mob") or "player")
                for a in alist or []:
                    kind = a.get("kind")
                    if kind not in VALID_ACTS:
                        fail(f"autokey shot {sid}: unknown act kind '{kind}' on '{afid}'")
                    if kind in ("crouch", "crouchRun") and mob_type not in (
                        "player", "skeleton", "zombie", "zombie_villager", "pillager", "vindicator", "enderman", "villager", "wandering_trader",
                    ):
                        fail(f"autokey shot {sid}: '{kind}' on non-humanoid '{afid}' (mob='{mob_type}') is not supported")
                    if kind == "carry" and not a.get("baby"):
                        enforce(f"autokey shot {sid}: 'carry' on '{afid}' has no 'baby' id (crosses empty arms inward!) — use 'lift' (or 'hold' with 'item') + props/held instead")
                    if kind == "rise":
                        if not any(isinstance(t, str) and t.startswith(f"airborne:{afid}") for t in raw_tags):
                            fail(f"autokey shot {sid}: 'rise' on '{afid}' is a skydiving spin act (0.5 turns/sec) — never use 'rise' to stand a mob up off the ground (use keyframed tilt transitions)")
                    if kind == "peek":
                        enforce_v3(
                            f"autokey shot {sid}: PEEK_GLOW_BAN — 'peek' on '{afid}' renders a solid neon-yellow (#ffd35a) glow proxy in itw2.ts! "
                            "Replace with 'duck', 'crouch', or 'doubleTake'."
                        )
                    if kind == "fallBack" and mob_type == "villager":
                        warn(
                            f"autokey shot {sid}: FALLBACK_VILLAGER — 'fallBack' on villager '{afid}' stays stiff/awkward; "
                            "use 'bed' act (f=-10, ein=0) for villagers lying flat asleep."
                        )
                    if kind == "bite" and mob_type != "ravager":
                        enforce_v3(
                            f"autokey shot {sid}: DEAD_ACT_BITE — 'bite' on '{afid}' (mob='{mob_type}') is ravager-only "
                            "(no-op on players/villagers in raid.ts)! Use 'lift' + 'nod' for eating beats."
                        )
                    if kind == "hold" and not a.get("item"):
                        enforce_v3(
                            f"autokey shot {sid}: DEAD_ACT_HOLD — 'hold' on '{afid}' has no 'item' field "
                            "(breaks immediately in acts.ts:611)! Use 'lift' (with props/heldBy + raw.held) instead."
                        )
                    if kind == "present":
                        _pov_specs = [
                            p for p in ((sspec.get("raw") or {}).get("pov") or [])
                            if isinstance(p, dict) and p.get("actor")
                        ]
                        _is_active_pov = False
                        for _pv in _pov_specs:
                            if str(_pv["actor"]) != afid:
                                continue
                            try:
                                _a0 = float(a.get("f", 0) or 0)
                                _a_len = a.get("len")
                                _a1 = _a0 + float(_a_len) if _a_len is not None else float("inf")
                                _p0 = float(_pv["f0"]) if _pv.get("f0") is not None else 0.0
                                _p1 = float(_pv["f1"]) if _pv.get("f1") is not None else float("inf")
                                if _a1 >= _p0 and _a0 < _p1:
                                    _is_active_pov = True
                                    break
                            except (TypeError, ValueError):
                                _is_active_pov = True
                                break
                        if not _is_active_pov:
                            enforce_v3(
                                f"autokey shot {sid}: DEAD_ACT_PRESENT — 'present' on '{afid}' is first-person (raw.pov) only "
                                "(no-op in 3rd-person shots or for non-POV actors per FirstPerson.ts)! Use 'reach' (with target) or 'palms' instead."
                            )
                    if kind in ("sit", "fallBack"):
                        sitting_actors.add(afid)

            raw = sspec.get("raw") or {}
            if any(k in raw for k in ("hud", "tradeGui", "craftGrid", "actionBar", "chickHud", "signs", "waves", "blockfx", "brains", "muscleGates", "pouches", "worldMarks", "endToast")):
                has_explainer_ui = True
            if "speedlines" in sspec and "speedlines" not in raw:
                raw = {**raw, "speedlines": sspec["speedlines"]}
            _validate_fx_dict(sid, raw, all_actors, set_ids, sitting_actors, cues.get(sid, ""), fail, warn)

            # Check frozen mannequin / statue shot (passive expr/badge/sunDisc alone do NOT excuse zero body motion!)
            has_motion = any(
                bool(fv.get("walk"))
                or (isinstance(fv.get("keys"), list) and len(fv["keys"]) >= 2 and _is_v3(fv["keys"][0].get("at"))
                    and any(_is_v3(k.get("at")) and sum((k["at"][j] - fv["keys"][0]["at"][j]) ** 2 for j in range(3)) ** 0.5 >= 0.15 for k in fv["keys"][1:]))
                for fv in figs.values()
            )
            _PASSIVE_ACTS = {"expr", "badge", "glowing", "tag"}
            _all_act_items = [a for v in acts.values() for a in (v or [])] + [a for v in (raw.get("acts") or {}).values() for a in (v or [])]
            has_acts = any(isinstance(a, dict) and a.get("kind") not in _PASSIVE_ACTS for a in _all_act_items)
            has_any_acts = bool(_all_act_items)
            interactive_fx = {
                "doors", "chests", "items", "fxProps", "blockProps", "waves", "shatter", "booms", "blockfx", "fires",
                "storm", "snowfall", "slumps", "snifferEggs", "eggs", "volley", "computers", "media",
                "toilets", "brains", "muscleGates", "pouches", "soulFlames", "tethers", "wallClocks",
                "pours", "armor", "boots", "cracks", "bursts", "bolts", "lavaColumns", "lavapops",
                "embers", "mudTints", "makeupTints", "waterReflections", "arrows", "banners",
                "eyelids", "fadeBlack", "tradeGui", "craftGrid", "chatHud", "hud", "actionBar",
                "chickHud", "signs", "texts", "eyes", "glints", "worldMarks", "endToast",
            }
            _shot_kind = str((sspec.get("cam") or {}).get("shot") or "")
            _is_closeup = _shot_kind in ("face_closeup", "reaction_closeup", "ecu_eye", "detail", "closeup")
            _cue_l = cues.get(sid, "").lower()
            _shot_mobs = {str((cast_dict.get(fid) or {}).get("mob") or "") for fid in figs}
            if re.search(r"\b(?:my|his|her|their|vampire|villager|golem)\s+ears?\b|\bearlobes?\b", _cue_l) and not (_shot_mobs & {"bat", "cat", "horse", "trader_llama"}):
                fail(f"autokey shot {sid}: narration mentions ears/earlobes, which do not exist on mobs {sorted(_shot_mobs)}!")
            if re.search(r"\b(?:my|his|her)\s+wings?\b", _cue_l) and not (_shot_mobs & {"bat", "chicken", "vex"}):
                fail(f"autokey shot {sid}: narration mentions wings without any winged mob ('bat'/'chicken'/'vex') present in shot!")
            if re.search(r"\b(?:my|our|his|her|their|skin|leg|legs|arm|arms|feet|foot|body|face|ears?)\s+(?:got\s+|started\s+)?(?:burned|burning|scorched|sizzled)\b|\b(?:got|started)\s+(?:to\s+)?burn(?:ed|ing)?\b", _cue_l):
                _has_burn_vis = has_motion or any(bool(raw.get(k)) for k in ("fires", "embers", "bursts", "hurtFlash", "lavapops", "booms", "eyelids")) or any(
                    isinstance(a, dict) and a.get("kind") in ("hurt", "panicJump", "fallBack", "headGrab", "wipeBrow") for a in _all_act_items
                )
                if not _has_burn_vis:
                    enforce(f"autokey shot {sid}: narration describes burning/scorching, but zero visual burn/pain FX or reaction acts are present!")
            if re.search(r"\b(?:collapsed|blacked out|passed out|hit the ground)\b", _cue_l):
                _has_collapse_vis = any(bool(raw.get(k)) for k in ("eyelids", "fadeBlack")) or any(
                    isinstance(a, dict) and a.get("kind") in ("fallBack", "sit", "kneel", "headDrop") for a in _all_act_items
                ) or any(bool(fv.get("tilt")) for fv in figs.values())
                if not _has_collapse_vis:
                    enforce(f"autokey shot {sid}: narration describes collapsing/blacking out without fallBack/sit/kneel/tilt/eyelids visuals!")
            if re.search(r"\breflect(?:ion|ed|ing|s)?\b", _cue_l) and not re.search(r"\bno reflection\b", _cue_l) and not raw.get("waterReflections"):
                enforce(f"autokey shot {sid}: WATER_REFLECTION_MISMATCH — narration mentions reflection, but raw['waterReflections'] is missing (never just stare at plain water!)")
            if re.search(r"\b(?:rainy|raining|pouring\s+rain|started\s+raining|heavy\s+rain|rain\s+poured|downpour|thunderstorm|storm\s+raged|hurricane|tornado|in\s+the\s+rain|in\s+the\s+storm)\b", _cue_l) and not re.search(r"\b(?:no\s+rain|before\s+the\s+storm|after\s+the\s+storm|storm\s+passed|storm\s+ended|storm\s+left\s+behind|stopped\s+raining)\b", _cue_l):
                _st_v = raw.get("storm")
                _st_ks = _st_v.get("keys") if isinstance(_st_v, dict) else (_st_v if isinstance(_st_v, list) else [])
                _has_real_storm = isinstance(_st_ks, list) and any(
                    isinstance(p, (list, tuple)) and len(p) >= 2 and isinstance(p[1], (int, float)) and not isinstance(p[1], bool) and float(p[1]) > 0.05
                    for p in _st_ks
                )
                if not _has_real_storm:
                    enforce(f"autokey shot {sid}: STORM_MISMATCH — narration describes active rain/storm, but raw['storm'] is missing or zero!")
            for _hfid, _hfv in figs.items():
                if _hfv.get("walk") or len(_hfv.get("keys") or []) > 1:
                    continue
                if any(a.get("kind") in ("doubleTake", "headShake", "sit", "kneel") for a in (acts.get(_hfid) or [])):
                    continue
                _hfc = _hfv.get("facing")
                _hlk = _hfv.get("look")
                _hat = _hfv.get("at")
                if not isinstance(_hfc, (int, float)) or not _is_v3(_hat):
                    continue
                _htgt = (
                    figs[_hlk]["at"] if isinstance(_hlk, str) and _hlk in figs and _is_v3(figs[_hlk].get("at"))
                    else (_hlk if _is_v3(_hlk) else None)
                )
                if not _htgt:
                    continue
                _dx, _dz = float(_htgt[0]) - float(_hat[0]), float(_htgt[2]) - float(_hat[2])
                _hd = math.hypot(_dx, _dz)
                if _hd < 0.75:
                    continue
                _fx = -math.sin(math.radians(float(_hfc)))
                _fz = math.cos(math.radians(float(_hfc)))
                _dot_l = max(-1.0, min(1.0, (_fx * _dx + _fz * _dz) / _hd))
                _ang = math.degrees(math.acos(_dot_l))
                if abs(float(_hfc)) <= 12.0 and _ang > 125.0:
                    enforce(f"autokey shot {sid}: HEAD_TWIST — '{_hfid}' left at default facing={_hfc}° while looking at '{_hlk}' ({_ang:.0f}° away)! Set facing={round(-math.degrees(math.atan2(_dx, _dz)), 1)} or use Film.face_to().")
                elif _ang > 135.0:
                    warn(f"autokey shot {sid}: HEAD_TWIST — '{_hfid}' body facing={_hfc}° is {_ang:.0f}° away from look target '{_hlk}'.")
            if raw.get("media"):
                media_shots_cnt += 1
                if any(isinstance(m, dict) and m.get("layout", "card") == "fullscreen" for m in raw["media"]):
                    fullscreen_media_cnt += 1
                for m_idx, m_item in enumerate(raw["media"]):
                    if not isinstance(m_item, dict):
                        fail(f"autokey shot {sid}: media[{m_idx}] must be an object")
                        continue
                    mkind = m_item.get("kind")
                    msrc = str(m_item.get("src") or "").strip()
                    mlay = m_item.get("layout", "card")
                    if mkind not in ("image", "video") or not msrc:
                        fail(f"autokey shot {sid}: media[{m_idx}] requires kind in ('image','video') and non-empty src")
                        continue
                    if mlay not in ("fullscreen", "card", "split-left", "split-right"):
                        fail(f"autokey shot {sid}: media[{m_idx}] invalid layout '{mlay}'")
                    rel_src = msrc[6:] if msrc.startswith("media/") else msrc
                    m_path = proj / "media" / rel_src
                    if not m_path.is_file():
                        fail(f"autokey shot {sid}: media[{m_idx}] file missing at projects/{slug}/media/{rel_src} — download/import via scripts/fetch_media.py!")
                    elif mkind == "video":
                        if str(m_path) not in checked_clip_durs:
                            try:
                                import shutil as _sh
                                if _sh.which("ffprobe"):
                                    out_d = subprocess.check_output(
                                        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "default=noprint_wrappers=1:nokey=1", str(m_path)],
                                        text=True, stderr=subprocess.DEVNULL,
                                    ).strip()
                                    checked_clip_durs[str(m_path)] = float(out_d)
                            except Exception:
                                pass
                        clip_dur = checked_clip_durs.get(str(m_path), float(m_item.get("durationSec") or 0.0))
                        if clip_dur > 7.5:
                            fail(f"autokey shot {sid}: media[{m_idx}] video clip '{rel_src}' is {clip_dur:.2f}s (> 7.5s copyright fair-use ceiling!) — slice with scripts/fetch_media.py clip --duration 5")
                        if float(m_item.get("volume") or 0.0) > 0.15 and not m_item.get("fairUseCommentary"):
                            fail(f"autokey shot {sid}: media[{m_idx}] clip '{rel_src}' plays audio >0.15 without fairUseCommentary — keep muted (volume=0) for voiceover & DMCA safety")
            _held_beat = "held_beat" in (raw.get("tags") or [])
            _has_fx_hit = any(bool(raw.get(k)) for k in interactive_fx)
            if figs and not _held_beat and not (has_motion or has_acts or _has_fx_hit):
                if has_any_acts and not _is_closeup:
                    enforce(f"autokey shot {sid}: STATUE_EXPR_ONLY — passive expr/badge/sunDisc alone leaves actors standing like statues; add walk/keys motion or a physical body act!")
                elif not _is_closeup or not has_any_acts:
                    enforce(f"autokey shot {sid}: frozen mannequin shot (no acts, no walk/keys movement, no interactive FX) — animate the character or props!")
            elif figs and not _held_beat and not _is_closeup and not has_motion and not _has_fx_hit:
                # Reject stiff v3 scenes >= 42f where figures only do brief micro-nods/twitches without sustained gestures
                _TRIVIAL_ACTS = {"nod", "twitch", "lookCam", "expr", "badge", "glowing", "tag", "doubleTake"}
                _n_f = shot_frames.get(sid, int((dur or 2.5) * 30))
                _subst = [
                    a for a in _all_act_items
                    if isinstance(a, dict) and str(a.get("kind") or "") not in _TRIVIAL_ACTS
                ]
                def _act_sustained(act_d: dict) -> bool:
                    ln = act_d.get("len", 20)
                    if isinstance(ln, (int, float)):
                        return float(ln) >= 20
                    return isinstance(ln, str) and bool(ln.strip())

                _has_sustained = any(_act_sustained(a) for a in _subst) or len(_subst) >= 2
                if _n_f >= 42 and not _has_sustained:
                    enforce_v3(
                        f"autokey shot {sid}: STIFF_IDLE_SCENE — {_n_f}f shot leaves characters standing stationary with only brief micro-nods/twitches! "
                        "Add walk/keys locomotion, props/chests/doors motion, or sustained body acting (len >= 20)."
                    )

            # Logic & Continuity Guards: BARREL_FOR_CHEST, ARMLESS_HELD_MYSTERY, CREEPER_CAT_LOGIC
            _ARMLESS_MOBS = {"creeper", "pig", "cow", "sheep", "chicken", "wolf", "cat", "ocelot", "bat", "llama", "trader_llama", "fox", "rabbit", "bee"}
            _TINY_2D_DUST = {"gunpowder", "sugar", "flint", "bone_meal", "glowstone_dust", "redstone", "clay_ball", "wheat_seeds"}
            if _cur_cue and re.search(r"\bchests?\b", _cur_cue) and not re.search(r"\bbarrels?\b", _cur_cue):
                _barrel_hit = (
                    any(isinstance(pr, dict) and str(pr.get("item") or "") == "barrel" for pr in (sspec.get("props") or []))
                    or any(isinstance(it, dict) and str(it.get("item") or "") == "barrel" for it in (raw.get("items") or []))
                    or any(isinstance(fp, dict) and str(fp.get("item") or "") == "barrel" for fp in ((raw.get("fxProps") or {}).values() if isinstance(raw.get("fxProps"), dict) else []))
                    or any(bool(any(str(bx.get("tex") or "").startswith("block/barrel") for bx in (bp.get("boxes") or []) if isinstance(bx, dict))) for bp in (raw.get("blockProps") or []) if isinstance(bp, dict))
                )
                if _barrel_hit:
                    enforce_v3(
                        f"autokey shot {sid}: BARREL_FOR_CHEST — narration says 'chest' while props uses item='barrel'! "
                        "Never substitute a barrel for a chest; use props=[{'id':'box','chest':True,'at':[...],'open':[[0,0],[f,0.9]]}] or raw.chests."
                    )
            for _pr in (sspec.get("props") or []):
                if isinstance(_pr, dict) and _pr.get("heldBy"):
                    _h_id = str(_pr["heldBy"])
                    _h_mob = str((_cast_map.get(_h_id) or {}).get("mob") or "")
                    _h_it = str(_pr.get("item") or "")
                    if _h_mob in _ARMLESS_MOBS and _h_it in _TINY_2D_DUST:
                        enforce_v3(
                            f"autokey shot {sid}: ARMLESS_HELD_MYSTERY — armless mob '{_h_id}' ({_h_mob}) floats ambiguous flat item '{_h_it}' in midair! "
                            "Stage readable 3D props/blocks or delivery bundles (raw.items / chest / crate) instead."
                        )
            _creeper_ids = [fid for fid in figs if str((_cast_map.get(fid) or {}).get("mob") or "") == "creeper" and not (figs[fid] or {}).get("hidden")]
            _cat_ids = [fid for fid in figs if str((_cast_map.get(fid) or {}).get("mob") or "") in ("cat", "ocelot") and not (figs[fid] or {}).get("hidden")]
            if _creeper_ids and _cat_ids:
                _calm_bond = bool(re.search(
                    r"\b(?:trust(?:ed|s)?|curled|licked|pet(?:ted|s)?|fed|ate\s+(?:the\s+)?(?:cod|fish)|froze\s+in\s+silence|knelt\s+down|tamed)\b",
                    _cur_cue,
                ))
                _FEAR_ACTS = {"panicJump", "fallBack", "backWalk", "scream", "headGrab", "twitch", "hurt"}
                for _cat_id in _cat_ids:
                    _cat_fv = figs[_cat_id] or {}
                    _cat_p = _cat_fv.get("at") or ((_cat_fv.get("walk") or {}).get("via") or [None])[0]
                    if not _is_v3(_cat_p):
                        continue
                    for _cr_id in _creeper_ids:
                        _cr_fv = figs[_cr_id] or {}
                        _cr_p = _cr_fv.get("at") or ((_cr_fv.get("walk") or {}).get("via") or [None])[0]
                        if not _is_v3(_cr_p):
                            continue
                        _cdist = ((float(_cr_p[0]) - float(_cat_p[0])) ** 2 + (float(_cr_p[2]) - float(_cat_p[2])) ** 2) ** 0.5
                        if _cdist > 4.2:
                            continue
                        _cr_acts = [str((a or {}).get("kind") or "") for a in (acts.get(_cr_id) or [])]
                        _cr_exprs = [str((a or {}).get("expr") or "") for a in (acts.get(_cr_id) or []) if (a or {}).get("kind") == "expr"]
                        _cr_walks = ((_cr_fv.get("walk") or {}).get("via") or [])
                        _retreats = False
                        if len(_cr_walks) >= 2 and _is_v3(_cr_walks[-1]):
                            _end_d = ((float(_cr_walks[-1][0]) - float(_cat_p[0])) ** 2 + (float(_cr_walks[-1][2]) - float(_cat_p[2])) ** 2) ** 0.5
                            _retreats = _end_d > _cdist + 0.5
                        _has_fear = bool(set(_cr_acts) & _FEAR_ACTS) or any(e in ("shock", "worried", "sad") for e in _cr_exprs) or _retreats
                        if not _calm_bond and not _has_fear:
                            enforce_v3(
                                f"autokey shot {sid}: CREEPER_CAT_LOGIC — creeper '{_cr_id}' stands/nods calmly {_cdist:.1f}m from cat '{_cat_id}' "
                                "despite vanilla creeper terror of cats! Animate panicJump/fallBack/run fleeing away."
                            )

            # Continuous CAST_POP & teleport (> 1.0m without cut=True) checks
            is_cut = bool(sspec.get("cut"))
            cur_figs = set(figs.keys())
            if prev_set_name is not None and not is_cut and str(s_set) == prev_set_name:
                missing_cast = {
                    fid for fid in (prev_figs - cur_figs)
                    if not any(a.get("kind") == "poof" for a in prev_acts.get(fid, []))
                }
                if missing_cast:
                    enforce(f"autokey shot {sid}: CAST_POP — {sorted(missing_cast)} disappeared in '{s_set}' without cut=True")
                for fid in prev_figs & cur_figs:
                    _fk_list = [k for k in (figs[fid].get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
                    _via0 = ((figs[fid].get("walk") or {}).get("via") or [None])[0]
                    _raw_at = figs[fid].get("at")
                    s0 = (
                        _fk_list[0]["at"] if _fk_list and _fk_list[0].get("f", 0) in (0, "0")
                        else (_via0 if _is_v3(_via0) else (_raw_at if _is_v3(_raw_at) else None))
                    )
                    p0 = prev_end_pos.get(fid)
                    if _is_v3(s0) and _is_v3(p0):
                        jump = ((float(s0[0]) - float(p0[0])) ** 2 + (float(s0[2]) - float(p0[2])) ** 2) ** 0.5
                        if jump > 1.0:
                            enforce(f"autokey shot {sid}: TELEPORT — '{fid}' jumped {jump:.1f}m ({p0} -> {s0}) without cut=True")
            elif prev_set_name is not None and not is_cut and str(s_set) != prev_set_name:
                _switched_jump = bool(prev_figs - cur_figs)
                if not _switched_jump:
                    for fid in prev_figs & cur_figs:
                        _via0 = ((figs[fid].get("walk") or {}).get("via") or [None])[0]
                        _raw_at = figs[fid].get("at")
                        s0 = _via0 if _is_v3(_via0) else (_raw_at if _is_v3(_raw_at) else None)
                        p0 = prev_end_pos.get(fid)
                        if _is_v3(s0) and _is_v3(p0):
                            if ((float(s0[0]) - float(p0[0])) ** 2 + (float(s0[2]) - float(p0[2])) ** 2) ** 0.5 > 1.5:
                                _switched_jump = True
                                break
                if _switched_jump:
                    enforce_v3(
                        f"autokey shot {sid}: SET_SWITCH_NO_CUT — switched set '{prev_set_name}' -> '{s_set}' without cut=True "
                        "while actors changed/jumped! Pass cut=True when jumping to a different set."
                    )
            elif prev_set_name is not None and is_cut and str(s_set) == prev_set_name and prev_spoke and bool(sspec.get("speak")):
                # Continuous dialogue inside the exact same room/square shouldn't teleport speakers across the map via cut=True
                for fid in prev_figs & cur_figs:
                    _via0 = ((figs[fid].get("walk") or {}).get("via") or [None])[0]
                    _raw_at = figs[fid].get("at")
                    s0 = _via0 if _is_v3(_via0) else (_raw_at if _is_v3(_raw_at) else None)
                    p0 = prev_end_pos.get(fid)
                    if _is_v3(s0) and _is_v3(p0):
                        jump = ((float(s0[0]) - float(p0[0])) ** 2 + (float(s0[2]) - float(p0[2])) ** 2) ** 0.5
                        if jump > 2.5:
                            enforce(f"autokey shot {sid}: DIALOGUE_TELEPORT — '{fid}' teleported {jump:.1f}m during an ongoing conversation in '{s_set}' via cut=True!")
            next_end: dict[str, list[float]] = {}
            for fid, fv in figs.items():
                via = (fv.get("walk") or {}).get("via") or []
                fkeys = [k for k in (fv.get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
                raw_at = fv.get("at")
                ep = via[-1] if via else (fkeys[-1].get("at") if fkeys else None) or (raw_at if _is_v3(raw_at) else prev_end_pos.get(fid))
                if _is_v3(ep):
                    next_end[fid] = [float(ep[0]), float(ep[1]), float(ep[2])]
            _shot_prev_end_pos = dict(prev_end_pos)
            prev_end_pos = next_end
            prev_acts = acts
            prev_set_name = str(s_set)
            prev_figs = cur_figs
            prev_spoke = bool(sspec.get("speak"))

            # Narration-to-visual action lock ("Believe me bro" guard)
            if sid in cues:
                cwords = _norm_words(cues[sid])
                for wref in _find_at_words(sspec):
                    m = re.fullmatch(r"([\w'\-.]+?)(?:#\d+)?(?:\s*[+-]\s*\d+)?", wref)
                    token = m.group(1) if m else wref
                    bare = re.sub(r"[^a-z0-9']+", "", token.lower())
                    t = re.fullmatch(r"(.+?)-\d+", token)
                    if bare not in cwords and t:
                        bare = re.sub(r"[^a-z0-9']+", "", t.group(1).lower())
                    if bare and not dc.word_present(bare, cues[sid]):
                        fail(f"autokey shot {sid}: '@{wref}' not found in narration line [{sid}] ('{cues[sid]}')")

                # DIRECTOR-CONTRACT story-body lock: death must stay lying, crying/grief/kneel needs body acts.
                _na_gaps = dc.narration_action_gaps(cues[sid], sspec, cast=cast_dict)
                if _na_gaps:
                    enforce(
                        f"autokey shot {sid}: NARRATION_ACTION_MISMATCH — " + "; ".join(_na_gaps[:3])
                        + " | FIX: stage the narrated body beat on the named actor(s): persistent `bed`/`lying` covering the shot for death, "
                          "`wipeBrow`/`headDrop` for crying, `kneel`/`crouch` for kneeling — never leave a 'dead' actor standing or popping back up."
                    )

                clow = cues[sid].lower()
                all_act_kinds = {str(a.get("kind")) for lst in acts.values() for a in (lst or [])}
                for m_it in ACTION_ITEM_VERBS_RE.finditer(clow):
                    if not NEGATION_LOOKBACK_RE.search(clow[:m_it.start()]):
                        has_item_vis = bool(
                            sspec.get("props")
                            or any(raw.get(k) for k in ("held", "items", "armor", "boots", "blockProps", "eggs", "volley"))
                            or (all_act_kinds & {"reach", "present", "carry", "hold", "potionThrow", "throw", "patChest", "pose"})
                        )
                        if not has_item_vis:
                            enforce(f"autokey shot {sid}: narration says '{m_it.group(0)}' without animated props/held/items/armor/reach — animate it (no 'believe me bro')!")
                        break
                for m_ch in ACTION_CHEST_VERBS_RE.finditer(clow):
                    if not NEGATION_LOOKBACK_RE.search(clow[:m_ch.start()]):
                        if not raw.get("chests") and not (all_act_kinds & {"reach", "tap"}) and not any(isinstance(pr, dict) and pr.get("chest") and "open" in pr for pr in (sspec.get("props") or [])):
                            enforce(f"autokey shot {sid}: narration says '{m_ch.group(0)}' without raw.chests/chest prop or reach act — use ShotBuilder action 'open_chest'!")
                        break
                _lift_m = re.search(
                    r"\b(?:lifted|hoisted|picked up|carried)\s+(?:the\s+|a\s+|that\s+|his\s+|her\s+)?(?:heavy\s+)?(?:chest|box|crate|fish|cod|stick)\b"
                    r"|\bslid\s+(?:the\s+|a\s+|his\s+|her\s+)?(?:chest|box|crate|fish|cod)\s+(?:quietly\s+|closer\s+|over\s+|forward|beside|into|across|to)\b",
                    clow,
                )
                if _lift_m and not NEGATION_LOOKBACK_RE.search(clow[:_lift_m.start()]):
                    _has_prop_motion = bool(raw.get("held") or raw.get("items") or raw.get("blockfx")) or any(
                        isinstance(pr, dict) and bool(pr.get("heldBy"))
                        for pr in (sspec.get("props") or [])
                    ) or any(
                        isinstance(ch, dict) and (ch.get("pos") or ch.get("rot"))
                        for ch in (raw.get("chests") or [])
                    )
                    if not _has_prop_motion:
                        enforce(
                            f"autokey shot {sid}: STATIC_PROP_MISMATCH — narration says '{_lift_m.group(0)}' "
                            "while props stay glued static on the ground! Animate displacement via raw.items (from/land/moves/pickup), heldBy/raw.held, or raw.blockfx."
                        )
                for m_dr in ACTION_DOOR_VERBS_RE.finditer(clow):
                    if not NEGATION_LOOKBACK_RE.search(clow[:m_dr.start()]):
                        if is_v3 and not raw.get("doors"):
                            enforce_v3(
                                f"autokey shot {sid}: DOOR_MISMATCH — narration says '{m_dr.group(0)}' with ZERO raw.doors! "
                                "Stage a real doorway block + ShotBuilder action='open_door' or `door_kick_open(...)` (never kick empty air!)."
                            )
                        elif not raw.get("doors") and not (all_act_kinds & {"knock", "reach"}):
                            enforce(f"autokey shot {sid}: narration says '{m_dr.group(0)}' without raw.doors or knock/reach act — use ShotBuilder action 'open_door'!")
                        break

                # Concrete v3 asset lock (bread, dog, bag, sword, lantern, torch, poppy, book, fish, apple, bed)
                _shot_asset_tokens: set[str] = set(_set_blocks.get(str(s_set or ""), set()))
                for _pr in (sspec.get("props") or []):
                    if isinstance(_pr, dict):
                        if _pr.get("id"):
                            _add_asset_token(_shot_asset_tokens, _pr["id"])
                        if _pr.get("item"):
                            _add_asset_token(_shot_asset_tokens, _pr["item"])
                        if _pr.get("block"):
                            _add_asset_token(_shot_asset_tokens, _pr["block"])
                        if _pr.get("tags"):
                            for _ptg in (_pr["tags"] or []):
                                _add_asset_token(_shot_asset_tokens, _ptg)
                        if _pr.get("chest"):
                            _shot_asset_tokens.add("chest")
                for _it in (raw.get("items") or []):
                    if isinstance(_it, dict):
                        if _it.get("item"):
                            _add_asset_token(_shot_asset_tokens, _it["item"])
                        if _it.get("mob"):
                            _add_asset_token(_shot_asset_tokens, _it["mob"])
                for _hd_seq in (raw.get("held") or {}).values():
                    for _he in (_hd_seq or []):
                        if isinstance(_he, dict) and _he.get("item"):
                            _add_asset_token(_shot_asset_tokens, str(_he["item"]).lower().replace("fx:", ""))
                for _ch in (raw.get("chests") or []):
                    _shot_asset_tokens.add("chest")
                for _fp_id, _fp_spec in (raw.get("fxProps") or {}).items() if isinstance(raw.get("fxProps"), dict) else []:
                    if isinstance(_fp_spec, dict) and _fp_spec.get("item"):
                        _add_asset_token(_shot_asset_tokens, _fp_spec["item"])
                if isinstance(raw.get("props"), dict):
                    for _rpk, _rpseq in raw["props"].items():
                        _add_asset_token(_shot_asset_tokens, _rpk)
                        if isinstance(_rpseq, list):
                            for _rpk_key in _rpseq:
                                if isinstance(_rpk_key, dict) and _rpk_key.get("tags"):
                                    for _ptg in (_rpk_key["tags"] or []):
                                        _add_asset_token(_shot_asset_tokens, _ptg)
                for _bp_spec in (raw.get("blockProps") or []):
                    if not isinstance(_bp_spec, dict):
                        continue
                    if _bp_spec.get("id"):
                        _add_asset_token(_shot_asset_tokens, _bp_spec["id"])
                    for _ptg in (_bp_spec.get("tags") or []):
                        _add_asset_token(_shot_asset_tokens, _ptg)
                    _bp_has_bed_tex = False
                    for _bx in (_bp_spec.get("boxes") or []):
                        if not isinstance(_bx, dict):
                            continue
                        _texs = []
                        if _bx.get("tex"):
                            _texs.append(str(_bx["tex"]))
                        for _fv in ((_bx.get("faces") or {}).values() if isinstance(_bx.get("faces"), dict) else []):
                            if _fv:
                                _texs.append(str(_fv))
                        for _tk in _texs:
                            _add_asset_token(_shot_asset_tokens, _tk)
                            _add_asset_token(_shot_asset_tokens, _tk.split("/")[-1])
                            if "wool" in _tk.lower():
                                _bp_has_bed_tex = True
                        if _bx.get("color"):
                            _add_asset_token(_shot_asset_tokens, _bx["color"])
                    if _bp_has_bed_tex:
                        _shot_asset_tokens.add("bedprop")
                for _tth in (raw.get("tethers") or []):
                    _shot_asset_tokens.add("lantern")
                if raw.get("computers"):
                    _shot_asset_tokens.add("computers")
                for _aseq in (raw.get("armor") or {}).values():
                    for _ae in (_aseq or []):
                        if isinstance(_ae, dict):
                            for _pc in (_ae.get("pieces") or []):
                                if _pc in ("head", "helmet"):
                                    _shot_asset_tokens.add("helmet_armor")
                _shot_mobs_vis = {str((cast_dict.get(_fid) or {}).get("mob") or "") for _fid, _fv in figs.items() if not (_fv or {}).get("hidden")}
                _shot_asset_tokens |= _shot_mobs_vis
                for _grp_name, _grp_re, _req_tokens, _req_mobs in _NARRATED_ASSET_GROUPS:
                    for _gm in _grp_re.finditer(clow):
                        if NEGATION_LOOKBACK_RE.search(clow[:_gm.start()]) or re.search(r"\b(?:no|zero|without)\s+$", clow[:_gm.start()]):
                            continue
                        _has_tok = bool(_shot_asset_tokens & _req_tokens)
                        _has_mob = bool(_shot_mobs_vis & _req_mobs) if _req_mobs else False
                        if not _has_tok and (not _req_mobs or not _has_mob):
                            enforce_v3(
                                f"autokey shot {sid}: MISSING_NARRATED_PROP — narration mentions '{_gm.group(0)}' ({_grp_name}) "
                                f"without matching prop/mob/set block ({sorted(_req_mobs or _req_tokens)[:4]}) in shot! Never narrate invisible props or animals."
                            )
                        break

                _ev_bundle = {}
                if is_v3:
                    _ev_bundle = _extract_shot_events(sspec, sid, shot_bounds, word_frames, staged=False)
                    _change_events = _ev_bundle["events"]
                    _chg_frames = [e.get("frame") for e in _change_events if isinstance(e.get("frame"), int)]
                    # 1) promise cues (stolen/taken/hidden/missing) need a real state change on screen
                    for _pm in _cue_promise_matches(clow):
                        _pwf = _word_frame_for_match(sid, cues[sid], _pm.start(), shot_bounds, word_frames)
                        if not _change_events:
                            enforce_v3(
                                f"autokey shot {sid}: PROMISE_UNANIMATED — narration promises '{_pm.group(0)}' "
                                "but the shot has zero physical state changes (no held/item/prop/wave/figure change)! "
                                "Animate the exact theft/hiding/disappearance on screen."
                            )
                        elif _pwf is not None and not any(_pwf - 10 <= _cf <= _pwf + 36 for _cf in _chg_frames):
                            enforce_v3(
                                f"autokey shot {sid}: PROMISE_TIMING — narration promises '{_pm.group(0)}' at local f={_pwf} "
                                f"but no state change happens near it (events at {sorted(set(_chg_frames))[:8]}). Key the change on the word."
                            )
                    # 2) pickup verbs: must be a real held-gain / item pickup / moving blockProp, timed to the word
                    _pk_frames = _pickup_event_frames(_ev_bundle)
                    for _pm in _PICKUP_VERBS_RE.finditer(clow):
                        if NEGATION_LOOKBACK_RE.search(clow[:_pm.start()]):
                            continue
                        _verb = _pm.group(0)
                        if _verb.startswith(("took", "takes", "taking", "take")):
                            if STEP_PHRASE_RE.search(clow[_pm.start():_pm.start() + 24]):
                                continue
                            if _past_time_ref(clow, _pm.end()):
                                continue
                        if _PICKUP_IDIOM_RE.search(clow[_pm.start():_pm.start() + 70]):
                            continue
                        _pwf = _word_frame_for_match(sid, cues[sid], _pm.start(), shot_bounds, word_frames)
                        if not _pk_frames:
                            enforce_v3(
                                f"autokey shot {sid}: PICKUP_UNANIMATED — narration says '{_verb}' but nothing is picked up "
                                "(a prop held from frame 0, or a reach act alone, is NOT a pickup). Add a pickup action / raw held gain f>0 / item pickup / moving blockProp."
                            )
                        elif _pwf is not None and not any(
                            isinstance(_pf, int) and _pwf - 10 <= _pf <= _pwf + 36 for _pf, _ in _pk_frames
                        ):
                            enforce_v3(
                                f"autokey shot {sid}: PICKUP_TIMING — narration says '{_verb}' at local f={_pwf} but the pickup event is at "
                                f"{[pf for pf, _ in _pk_frames]} (expected within {_pwf - 10}..{_pwf + 36})."
                            )
                    # 3) handoff verbs: need a real giver->receiver transfer (not a head-of-state held prop)
                    _ho_events = _handoff_events(_ev_bundle, sspec, False, sid, shot_bounds, word_frames)
                    for _pm in _HANDOFF_VERBS_RE.finditer(clow):
                        if NEGATION_LOOKBACK_RE.search(clow[:_pm.start()]):
                            continue
                        _after = clow[_pm.end():_pm.end() + 50]
                        if re.match(r"\s+up\b", _after) or _HANDOFF_IDIOM_TAIL_RE.search(_after):
                            continue
                        if _pm.group(0).lower() in ("hand", "hands") and _HANDOFF_BODY_GESTURE_RE.match(_after):
                            continue
                        if _pm.group(0).lower().startswith("pass") and re.match(r"\s+(?:by|through|along|on|over|into|away)\b", _after):
                            continue
                        _pwf = _word_frame_for_match(sid, cues[sid], _pm.start(), shot_bounds, word_frames)
                        if not _ho_events:
                            enforce_v3(
                                f"autokey shot {sid}: HANDOFF_UNANIMATED — narration says '{_pm.group(0)}' but no giver->receiver transfer exists! "
                                "Use a handoff action (held loss giver + held gain receiver) or a blockProp path moving between the two visible actors."
                            )
                        elif _pwf is not None and not any(_pwf - 10 <= _hf <= _pwf + 36 for _hf in [e.get("frame") for e in _ho_events if isinstance(e.get("frame"), int)]):
                            enforce_v3(
                                f"autokey shot {sid}: HANDOFF_TIMING — narration says '{_pm.group(0)}' at local f={_pwf} but the transfer is at "
                                f"{[e.get('frame') for e in _ho_events]}."
                            )
                    # 4) drop/toss verbs: need real object movement / loss, timed to the landing
                    _dr_frames = _drop_event_frames(_ev_bundle)
                    for _pm in _DROP_VERBS_RE.finditer(clow):
                        if NEGATION_LOOKBACK_RE.search(clow[:_pm.start()]):
                            continue
                        _pwf = _word_frame_for_match(sid, cues[sid], _pm.start(), shot_bounds, word_frames)
                        if not _dr_frames:
                            enforce_v3(
                                f"autokey shot {sid}: DROP_UNANIMATED — narration says '{_pm.group(0)}' but no held loss / falling raw item / moving prop exists!"
                            )
                        elif _pwf is not None and not any(
                            isinstance(_df, int) and _pwf - 10 <= _df <= _pwf + 36 for _df, _ in _dr_frames
                        ):
                            enforce_v3(
                                f"autokey shot {sid}: DROP_TIMING — narration says '{_pm.group(0)}' at local f={_pwf} but the drop lands at "
                                f"{[df for df, _ in _dr_frames]} (expected within {_pwf - 10}..{_pwf + 36})."
                            )
                    # 5) repeated-time montage ("all day long", "every day") needs >=2 distinct setups or a tagged montage
                    _mm = _MONTAGE_RE.search(clow)
                    if _mm:
                        _cam_sp = sspec.get("cam") or {}
                        _subs = sspec.get("sub_shots") or _cam_sp.get("shots") or []
                        _sigs = set()
                        for _sp in _subs if isinstance(_subs, list) else []:
                            if not isinstance(_sp, dict):
                                continue
                            _sj = _sp.get("subject", _cam_sp.get("subject"))
                            if isinstance(_sj, (dict, list)):
                                _sj = json.dumps(_sj, sort_keys=True)
                            _sigs.add((
                                str(_sp.get("shot") or _cam_sp.get("shot") or ""),
                                str(_sj),
                                round(float(_sp.get("azimuth", _cam_sp.get("azimuth", 0)) or 0), 1),
                                round(float(_sp.get("elevation", _cam_sp.get("elevation", 0)) or 0), 1),
                            ))
                        _tags_all = list(raw.get("tags") or []) + list(sspec.get("tags") or [])
                        _tagged_montage = "montage" in _tags_all
                        if len(_sigs) < 2:
                            if not (_tagged_montage and _visual_beat_frames(sspec, False, sid, shot_bounds, word_frames) >= 2):
                                enforce_v3(
                                    f"autokey shot {sid}: MONTAGE_SINGLE_BEAT — narration says '{_mm.group(0)}' (repeated days/beats) "
                                    "over one unchanged camera setup! Add sub_shots/cam.shots with >=2 distinct setups, or tag 'montage' with >=2 visual beats."
                                )

                _m_ok = OTHER_KID_FLASHBACK_RE.search(clow)
                # "I'm the new kid here" identifies the hero himself; no second child is on screen.
                if _m_ok and re.search(r"\b(?:i'm|i\s+am|we're|we\s+are)\s+$", clow[: _m_ok.start()]):
                    _m_ok = None
                if _m_ok and figs:
                    _active_fids = {fid for fid, fv in figs.items() if not (fv or {}).get("hidden")}
                    if main_hero_id and main_hero_id in _active_fids:
                        _new_non_hero = [fid for fid in _active_fids if fid != main_hero_id and fid not in established_leads]
                        if not _new_non_hero:
                            enforce_v3(
                                f"autokey shot {sid}: HERO_PLAYS_OTHER_KID — narration introduces '{_m_ok.group(0)}' while showing '{main_hero_id}' "
                                "without any distinct kid/stranger character! Use `flashback_distinct_kid(...)` + a separate cast skin so viewers aren't confused."
                            )

                # ---------------------------------------------------------------- DIRECTOR-CONTRACT
                # Law 1 (extended): "he stole the lantern", "she took my fish", "I hid the box" must
                # be performed on screen. Generic take/steal/hide verbs had no guard before this.
                for m_tk in ACTION_TAKE_VERBS_RE.finditer(clow):
                    if NEGATION_LOOKBACK_RE.search(clow[:m_tk.start()]):
                        continue
                    # "took one step" / "take a step" is walking, not taking an object.
                    if STEP_PHRASE_RE.search(clow[m_tk.start():m_tk.start() + 24]):
                        continue
                    # "I took him to the pit" escorts a person. The verb is motion, the object is a
                    # pronoun, and no grab is being described, so this is not a take-object beat.
                    # The idiom list applies to every take-verb, not just "took": "pulled my knees in"
                    # and "wrapped her arms" are body curls on the actor's own frame, not grabs.
                    if _PICKUP_IDIOM_RE.match(clow[m_tk.start():m_tk.start() + 70]):
                        continue
                    # A figure that hides, vanishes or drops out of frame IS a visible state change:
                    # the law is "the frame shows the words", not "the frame shows a prop".
                    _fig_change = any(
                        isinstance(e.get("kind"), str)
                        and e.get("kind") in ("figure_hidden", "figure_poof", "item_vanish", "prop_hidden",
                                              "prop_move", "blockprop_hidden", "wave", "blockprop_move")
                        for e in (_ev_bundle.get("events") or [])
                    )
                    has_take_vis = bool(
                        sspec.get("props")
                        or any(raw.get(k) for k in ("held", "items", "armor", "boots", "fxProps", "blockProps", "eggs", "volley", "chests", "doors", "blockfx"))
                        or (all_act_kinds & {"reach", "present", "carry", "hold", "throw", "potionThrow", "place", "pickup", "open_chest", "open_door", "tap", "mine", "knock", "press"})
                        or _fig_change
                    )
                    if not has_take_vis:
                        enforce(f"autokey shot {sid}: narration says '{m_tk.group(0)}' but nothing on screen picks up / moves / opens anything — animate the interaction (actions=[...], props, held, items, reach)")
                    break

                # Law 2/3: when the line names a place or a small thing, the shot card must point at
                # it, not at a face. Multi-object lines must use a group/box/targets framing.
                things = dc.named_things(cues[sid])
                subj_str = str(cam_spec.get("subject") or (sspec.get("cam") or {}).get("subject") or "")
                is_person_subject = bool(subj_str) and (subj_str in cast or subj_str in figs) and not subj_str.startswith(("two:", "group:")) and subj_str.lower() not in {t.lower() for t in things} and str((cast_dict.get(subj_str) or {}).get("mob") or "").lower() not in {t.lower() for t in things}
                if things and is_person_subject and not dc.shot_shows_any(sspec) and not PLACE_FOCUS_HINT_RE.search(subj_str):
                    enforce(f"autokey shot {sid}: narration names {sorted(things)} while the camera target is the person '{subj_str}' — frame the named thing (subject={{'at': ...}} / targets) or put it on screen")

                # Law 5: a quoted/dialogue line needs a moving mouth. This is the single most common
                # "haunting" bug the owner reports: a voice comes out of a statue.
                if dc.quotes_are_spoken(cues[sid]):
                    talkers = [aid for aid, alist in acts.items() if any(str(a.get("kind")) == "talk" for a in (alist or []))]
                    if not talkers:
                        enforce(f"autokey shot {sid}: line [{sid}] is spoken dialogue ('{cues[sid][:46]}...') but no actor has a 'talk' act — the mouth must move on every speaking actor")

                # Law 12: emotions must be performed, not narrated over a flat face.
                if EMOTION_WORDS_RE.search(clow) and figs:
                    has_expr = any(
                        str(a.get("kind")) in ("expr", "sigh", "cry", "laugh", "headDrop", "scream", "hurt", "sneeze", "panicJump", "shrug", "headShake", "lookHands")
                        for lst in acts.values() for a in (lst or [])
                    )
                    if not has_expr:
                        enforce(f"autokey shot {sid}: narration names an emotion ('{EMOTION_WORDS_RE.search(clow).group(0)}') but no actor performs it — add expr/body act on the character who feels it")

                # Law 7: tiny keyed moves are snap. A 2-8 cm displacement is not animation.
                # A shot that says so is exempt: `held_beat` is the documented "this is deliberately
                # still" tag (a door slamming, a body keyed `hidden`, a held frame), and it already
                # exempts the stiffness law. Without this, an author who *means* stillness had to fake
                # a wander to satisfy the gate.
                _is_held = "held_beat" in (raw.get("tags") or [])
                snap_ids = [] if _is_held else [fid for fid, fv in figs.items() if dc.motion_is_snap(fv)]
                if snap_ids:
                    enforce(f"autokey shot {sid}: {snap_ids} use keyed moves under {dc.MIN_MEANINGFUL_MOVE_M:.2f} m (a snap, not motion) — use a real 'walk' path or a larger arc with anticipation/settle")
            for pr in sspec.get("props") or []:
                pid = str((pr or {}).get("id") or "")
                if pid and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", pid):
                    enforce(f"autokey shot {sid}: prop id '{pid}' must be kebab-case (^[a-z0-9]+(-[a-z0-9]+)*$, no underscores)")
                it = str((pr or {}).get("item") or "")
                if it and not re.fullmatch(r"[a-z0-9_]+", it):
                    fail(f"autokey shot {sid}: prop item '{it}' is invalid in VoxelSet props (must match ^[a-z0-9_]+$; use raw.held for 'fx:*' items)")
            if sid in cues:
                for m_cr in ACTION_CROUCH_VERBS_RE.finditer(clow):
                    if not NEGATION_LOOKBACK_RE.search(clow[:m_cr.start()]):
                        if not (all_act_kinds & {"crouch", "crouchRun", "kneel"}):
                            enforce(f"autokey shot {sid}: narration says '{m_cr.group(0)}' without crouch/kneel act!")
                        break
                for m_wk in ACTION_WALK_VERBS_RE.finditer(clow):
                    if not NEGATION_LOOKBACK_RE.search(clow[:m_wk.start()]):
                        if not has_motion:
                            enforce(f"autokey shot {sid}: narration says '{m_wk.group(0)}' while actors stand still — add 'walk' path or movement keys!")
                        break
                # Sky vs time-of-day contradiction check (e.g. "every single night" on sky='day')
                _shot_sky = _set_sky.get(str(s_set or ""), "")
                if _shot_sky == "day" and re.search(
                    r"\b(?:every\s+(?:single\s+)?night|midnight|dark\s+night|late\s+at\s+night|tonight|pitch\s+black)\b",
                    clow,
                ) and not re.search(r"\b(?:day|daylight|morning|dawn|sunrise|noon|afternoon|yesterday|bright\s+sun)\b", clow):
                    enforce_v3(
                        f"autokey shot {sid}: SKY_TIME_MISMATCH — narration describes night (\"{cues[sid]}\") on sky='day' set '{s_set}'. "
                        "Use a sky='night' set variant for night beats!"
                    )
                elif _shot_sky == "night" and re.search(
                    r"\b(?:bright\s+sun(?:light)?|at\s+noon|midday|broad\s+daylight|every\s+morning)\b",
                    clow,
                ) and not re.search(r"\b(?:night|dark|midnight|evening|storm)\b", clow):
                    warn(
                        f"autokey shot {sid}: SKY_TIME_MISMATCH — narration describes bright daylight (\"{cues[sid]}\") on sky='night' set '{s_set}'."
                    )
                # Bell ringing during silent/still/slack cue (sentence-aware so contrast lines don't false-FAIL)
                if any(isinstance(b, dict) and b.get("rings") for b in (raw.get("bells") or [])):
                    _bell_silent_re = re.compile(
                        r"\b(?:stays?\s+silent|stayed\s+silent|dead\s+still|goes?\s+slack|went\s+slack|"
                        r"never\s+(?:rings?|chimes?)|doesn'?t\s+(?:ring|chime)|didn'?t\s+(?:ring|chime)|"
                        r"nothing\s+happens|just\s+creaks?)\b|^\s*nothing\.",
                        re.I,
                    )
                    _bell_pos_re = re.compile(
                        r"\b(?:(?:finally|now|then|tonight|actually|suddenly)\s+(?:\w+\s+){0,2}(?:rings?|chimes?|tolls?)|"
                        r"(?:rings?|chimes?|tolls?)\s+(?:out|loudly|softly|again|for\s+(?:me|her|him|us|them|everyone|someone))|"
                        r"began\s+to\s+(?:ring|chime|sway)|begins?\s+to\s+(?:ring|chime|sway))\b",
                        re.I,
                    )
                    _b_parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", str(cues[sid]).strip()) if p.strip()]
                    _last_sil = max((i for i, p in enumerate(_b_parts) if _bell_silent_re.search(p)), default=-1)
                    _last_pos = max((i for i, p in enumerate(_b_parts) if _bell_pos_re.search(p)), default=-1)
                    if _last_sil >= 0 and _last_sil >= _last_pos:
                        enforce_v3(
                            f"autokey shot {sid}: BELL_SILENCE_MISMATCH — narration says bell is silent/still/slack (\"{cues[sid]}\"), "
                            "but raw.bells has non-empty rings! Set \"rings\": [] (or ring_bell(..., silent=True))."
                        )
            # Actor-on-actor overlap & telekinetic handoff/pickup distance checks (work for BeatKit AND handcrafted build_autokey.py)
            def _safe_int_val(_v, _default: int) -> int:
                if _v is None or isinstance(_v, bool):
                    return _default
                try:
                    return int(_v)
                except (TypeError, ValueError, OverflowError):
                    return _default

            def _resolve_ref_pt(_pt, _fid: str) -> list[float] | None:
                if _pt == "prev":
                    return list(_shot_prev_end_pos[_fid]) if _fid in _shot_prev_end_pos else None
                if _is_v3(_pt) and all(not isinstance(v, bool) and math.isfinite(float(v)) for v in _pt):
                    return [float(_pt[0]), float(_pt[1]), float(_pt[2])]
                return None

            # Match mcshort/autokey.py precedence strictly: walk.via > keys > at (never mix stale `at` onto walk/keys).
            def _winning_path_pts(_fs: dict, _fid: str) -> list[list[float]]:
                _via = (_fs.get("walk") or {}).get("via") or []
                if _via:
                    _pts: list[list[float]] = []
                    for _vp in _via:
                        _rp = _resolve_ref_pt(_vp, _fid)
                        if _rp is None:
                            return []
                        _pts.append(_rp)
                    return _pts
                _keys = _fs.get("keys") or []
                if _keys:
                    _kpts: list[list[float]] = []
                    for _kr in _keys:
                        if isinstance(_kr, dict):
                            _rp = _resolve_ref_pt(_kr.get("at"), _fid)
                            if _rp is not None:
                                _kpts.append(_rp)
                    if _kpts:
                        return _kpts
                _at_rp = _resolve_ref_pt(_fs.get("at"), _fid)
                return [_at_rp] if _at_rp is not None else []

            def _pos_at_pickup_frame(_fs: dict, _fid: str, _f_tok) -> list[float] | None:
                if not isinstance(_f_tok, int) or isinstance(_f_tok, bool):
                    return None
                _w = _fs.get("walk")
                if isinstance(_w, dict) and (_w.get("via") or []):
                    _wpts = _winning_path_pts(_fs, _fid)
                    _st = _w.get("start", 0)
                    _spd = _w.get("speed", 0.12)
                    if (
                        len(_wpts) >= 2
                        and isinstance(_st, int) and not isinstance(_st, bool)
                        and isinstance(_spd, (int, float)) and not isinstance(_spd, bool)
                        and math.isfinite(float(_spd)) and float(_spd) > 0.0
                    ):
                        if _f_tok <= _st:
                            return list(_wpts[0])
                        _rem = float(_f_tok - _st) * float(_spd)
                        for _pa, _pb in zip(_wpts, _wpts[1:]):
                            _seg_len = math.hypot(_pb[0] - _pa[0], _pb[2] - _pa[2])
                            if _seg_len <= 1e-9:
                                continue
                            if _rem <= _seg_len:
                                _t = _rem / _seg_len
                                return [_pa[0] + (_pb[0] - _pa[0]) * _t, _pa[1] + (_pb[1] - _pa[1]) * _t, _pa[2] + (_pb[2] - _pa[2]) * _t]
                            _rem -= _seg_len
                        return list(_wpts[-1])
                    return None
                _keys = _fs.get("keys") or []
                if _keys:
                    _num_k: list[tuple[int, list[float]]] = []
                    _has_non_num = False
                    for _kr in _keys:
                        if not isinstance(_kr, dict):
                            continue
                        _kf = _kr.get("f")
                        if isinstance(_kf, int) and not isinstance(_kf, bool):
                            _rp = _resolve_ref_pt(_kr.get("at"), _fid)
                            if _rp is not None:
                                _num_k.append((_kf, _rp))
                        else:
                            _has_non_num = True
                    if _num_k:
                        _num_k.sort(key=lambda _x: _x[0])
                        if _f_tok <= _num_k[0][0]:
                            return list(_num_k[0][1])
                        for (_fa, _pa), (_fb, _pb) in zip(_num_k, _num_k[1:]):
                            if _f_tok <= _fb:
                                if _fb == _fa:
                                    return list(_pb)
                                _t = (_f_tok - _fa) / float(_fb - _fa)
                                return [_pa[0] + (_pb[0] - _pa[0]) * _t, _pa[1] + (_pb[1] - _pa[1]) * _t, _pa[2] + (_pb[2] - _pa[2]) * _t]
                        if not _has_non_num:
                            return list(_num_k[-1][1])
                return None

            _init_pos: dict[str, list[float]] = {}
            _end_pos_ov: dict[str, list[float]] = {}
            _actor_paths: dict[str, list[list[float]]] = {}
            for _fid_o, _fs_o in figs.items():
                if not isinstance(_fs_o, dict) or _fs_o.get("hidden") or _fs_o.get("ride"):
                    continue
                _pts_o = _winning_path_pts(_fs_o, _fid_o)
                if _pts_o:
                    _actor_paths[_fid_o] = _pts_o
                    _init_pos[_fid_o] = list(_pts_o[0])
                    _end_pos_ov[_fid_o] = list(_pts_o[-1])
            if "allow_overlap" not in raw_tags:
                _carried_ids = {
                    str(a.get("baby"))
                    for alist in acts.values()
                    for a in (alist or [])
                    if isinstance(a, dict) and a.get("kind") == "carry" and a.get("baby")
                }
                _pos_ids = sorted(k for k in _init_pos if k not in _carried_ids)
                for _i1 in range(len(_pos_ids)):
                    for _i2 in range(_i1 + 1, len(_pos_ids)):
                        _a1, _a2 = _pos_ids[_i1], _pos_ids[_i2]
                        _q1, _q2 = _init_pos[_a1], _init_pos[_a2]
                        _dxz = ((_q1[0] - _q2[0]) ** 2 + (_q1[2] - _q2[2]) ** 2) ** 0.5
                        if _dxz < 0.35 and abs(_q1[1] - _q2[1]) < 1.0:
                            enforce_v3(
                                f"autokey shot {sid}: ACTOR_OVERLAP — '{_a1}' at {[round(v, 2) for v in _q1]} "
                                f"and '{_a2}' at {[round(v, 2) for v in _q2]} overlap ({_dxz:.2f}m apart)! "
                                "Space actors >=1.2m apart (or tag 'allow_overlap' for an intentional hug)."
                            )
                        else:
                            _e1, _e2 = _end_pos_ov[_a1], _end_pos_ov[_a2]
                            _edxz = ((_e1[0] - _e2[0]) ** 2 + (_e1[2] - _e2[2]) ** 2) ** 0.5
                            if _edxz < 0.35 and abs(_e1[1] - _e2[1]) < 1.0:
                                enforce_v3(
                                    f"autokey shot {sid}: ACTOR_OVERLAP_END — '{_a1}' and '{_a2}' end their move "
                                    f"overlapping at {[round(v, 2) for v in _e1]} vs {[round(v, 2) for v in _e2]} ({_edxz:.2f}m apart)!"
                                )
            for _it_h in (raw.get("items") or []):
                if not isinstance(_it_h, dict):
                    continue
                _pk_h = _it_h.get("pickup")
                if not (isinstance(_pk_h, dict) and _pk_h.get("by")):
                    continue
                _toss_i = _safe_int_val(_it_h.get("toss"), 0)
                _pk_len_i = _safe_int_val(_pk_h.get("len"), 99)
                _is_handoff_shape = (
                    _is_v3(_it_h.get("from"))
                    and _it_h.get("from") == _it_h.get("land")
                    and _toss_i == 1
                    and 0 <= _pk_len_i <= 6
                )
                _recv = str(_pk_h["by"])
                _handled_handoff = False
                if _is_handoff_shape:
                    _fp = _it_h["from"]
                    # Only treat as a giver->receiver handoff when `from` actually sits near another active actor (at start OR end).
                    _has_giver = any(
                        _oid != _recv and min(
                            ((_init_pos.get(_oid, _op)[0] - _fp[0]) ** 2 + (_init_pos.get(_oid, _op)[2] - _fp[2]) ** 2) ** 0.5,
                            ((_op[0] - _fp[0]) ** 2 + (_op[2] - _fp[2]) ** 2) ** 0.5,
                        ) <= 0.8
                        for _oid, _op in _end_pos_ov.items()
                    )
                    if _has_giver:
                        _handled_handoff = True
                        _rp0 = _init_pos.get(_recv)
                        _rp1 = _end_pos_ov.get(_recv)
                        _dists = [
                            ((_rp[0] - _fp[0]) ** 2 + (_rp[2] - _fp[2]) ** 2) ** 0.5
                            for _rp in (_rp0, _rp1) if _rp is not None
                        ]
                        if _dists and min(_dists) > 3.2:
                            _hd = min(_dists)
                            enforce_v3(
                                f"autokey shot {sid}: HANDOFF_TOO_FAR — '{_it_h.get('item')}' handoff to '{_recv}' spans {_hd:.1f}m (>3.2m arm reach)! "
                                "Move giver and receiver ~1.6-2.0m apart before handing items."
                            )
                if not _handled_handoff:
                    _pk_pt = _resolve_ref_pt(_it_h.get("land"), _recv) or _resolve_ref_pt(_it_h.get("from"), _recv)
                    if _pk_pt is None and _is_v3(_it_h.get("cell")):
                        _cp_r = _resolve_ref_pt(_it_h.get("cell"), _recv)
                        if _cp_r is not None:
                            _pk_pt = [_cp_r[0] + 0.5, _cp_r[1], _cp_r[2] + 0.5]
                    if _pk_pt is None or _recv not in _actor_paths:
                        continue
                    _fs_recv = figs.get(_recv) if isinstance(figs.get(_recv), dict) else {}
                    _at_pk = _pos_at_pickup_frame(_fs_recv, _recv, _pk_h.get("f"))
                    _path_pts = [_at_pk] if _at_pk is not None else _actor_paths[_recv]
                    _segs = [(_path_pts[0], _path_pts[0])] if len(_path_pts) == 1 else list(zip(_path_pts, _path_pts[1:]))
                    _best_score = float("inf")
                    _best_dxz = float("inf")
                    _best_dy = float("inf")
                    for _pa, _pb in _segs:
                        _sdx, _sdy, _sdz = _pb[0] - _pa[0], _pb[1] - _pa[1], _pb[2] - _pa[2]
                        _sden = _sdx * _sdx + _sdz * _sdz
                        if _sden <= 1e-9:
                            _st = max(0.0, min(1.0, (_pk_pt[1] - _pa[1]) / _sdy)) if abs(_sdy) > 1e-9 else 0.0
                        else:
                            _st = max(0.0, min(1.0, ((_pk_pt[0] - _pa[0]) * _sdx + (_pk_pt[2] - _pa[2]) * _sdz) / _sden))
                        _qx, _qy, _qz = _pa[0] + _st * _sdx, _pa[1] + _st * _sdy, _pa[2] + _st * _sdz
                        _dxz_p = math.hypot(_pk_pt[0] - _qx, _pk_pt[2] - _qz)
                        _dy_p = abs(_pk_pt[1] - _qy)
                        _score = max(_dxz_p / 3.2, _dy_p / 3.5)
                        if _score < _best_score:
                            _best_score, _best_dxz, _best_dy = _score, _dxz_p, _dy_p
                    if _best_dxz > 3.2:
                        enforce_v3(
                            f"autokey shot {sid}: PICKUP_TOO_FAR — '{_it_h.get('item')}' pickup by '{_recv}' spans {_best_dxz:.1f}m (>3.2m arm reach)! "
                            "Walk the actor within ~1.6-2.0m of the prop (or place the prop beside the actor) before picking it up."
                        )
                    elif _best_dy > 3.5:
                        enforce_v3(
                            f"autokey shot {sid}: PICKUP_TOO_FAR — '{_it_h.get('item')}' pickup by '{_recv}' spans {_best_dy:.1f}m vertically (>3.5m vertical reach)! "
                            "Place the prop within arm height of the actor before picking it up."
                        )
            established_leads |= {fid for fid, fv in figs.items() if not (fv or {}).get("hidden")}

        if len(shots) >= 12 and len(seen_zones) <= 2:
            enforce(f"only {len(seen_zones)} location zone(s) across {len(shots)} shots — avoid reusing the same scene corner over and over (use 2-3 max per spot depending on the scene)")
        if str(proj_cfg.get("topic") or "") == "explainer" and shots and not has_explainer_ui:
            enforce("explainer has zero Minecraft UI (hud/tradeGui/craftGrid/actionBar/chickHud/worldMarks) or visual diagram props — expand visuals selectively beyond talking heads (depending on the scene)")
        if is_simulation and shots:
            _sim_meme_cnt = sum(len((ss.get("raw") or {}).get("memeFaces") or []) for ss in shots.values())
            if _sim_meme_cnt == 0:
                fail("SIM_MISSING_MEME_FACES: simulation episode has 0 meme_face() swaps — use assets/faces/meme/*.png via meme_face(who, face, f) for slapstick villager reactions!")
            # Enforce silent visual-storytelling contract: NO talking, NO slow-pan spam, NO face-swap-only fluff!
            _sim_talk_hits: list[str] = []
            _sim_slow_pan_hits: list[str] = []
            _sim_no_action_face_hits: list[str] = []
            _sim_prop_shots = 0
            _SIM_CAUSAL_ACTS = {
                "stomp", "golemSmash", "throw", "trip", "fallBack", "reach", "crouch",
                "crouchRun", "climb", "jumpOut", "idea", "doubleTake", "panicJump", "headDrop",
                "lookUp", "lookHands", "thumbsUp", "swing", "punch", "place", "knock", "press",
            }
            for _sid_k, _ss_k in sorted(shots.items(), key=lambda kv: _shot_sort_key(kv[0])):
                if not isinstance(_ss_k, dict):
                    continue
                _rw_k = _ss_k.get("raw") or {}
                _tags_k = {str(t) for t in (_rw_k.get("tags") or [])}
                _acts_k = _ss_k.get("acts") or {}
                _figs_k = _ss_k.get("figs") or {}
                _cam_k = _ss_k.get("cam") or {}
                # 1) NO `talk` acts in silent simulation (zero narration!)
                if "allow_talk" not in _tags_k:
                    for _af_k, _al_k in _acts_k.items():
                        if isinstance(_al_k, list) and any(isinstance(a, dict) and a.get("kind") == "talk" for a in _al_k):
                            _sim_talk_hits.append(f"{_sid_k}({_af_k})")
                            break
                # 2) NO slow horizontal orbit/dolly panning across silent slapstick shots (checks arrival-key easing & non-linear drifts too!)
                _sub_k = _cam_k.get("shots") if isinstance(_cam_k.get("shots"), list) else []
                _parts_k = _sub_k if _sub_k else [_cam_k]
                _raw_cam_k = _rw_k.get("cam")
                if "allow_pan" not in _tags_k and isinstance(_raw_cam_k, list) and len(_raw_cam_k) >= 2:
                    _is_slow_raw = False
                    for _ri in range(1, len(_raw_cam_k)):
                        _rk0, _rk1 = _raw_cam_k[_ri - 1], _raw_cam_k[_ri]
                        if not (isinstance(_rk0, dict) and isinstance(_rk1, dict)):
                            continue
                        if _rk1.get("cut"):
                            continue
                        if not (_is_v3(_rk0.get("pos")) and _is_v3(_rk1.get("pos"))):
                            continue
                        _dt_f = float(_rk1.get("f", 0)) - float(_rk0.get("f", 0))
                        # Both direction.ts and tester.html read easing from arrival key `_rk1`
                        _xz_d = math.hypot(_rk1["pos"][0] - _rk0["pos"][0], _rk1["pos"][2] - _rk0["pos"][2])
                        if _dt_f >= 24.0 and _xz_d >= 0.8:
                            _is_slow_raw = True
                            break
                    if _is_slow_raw:
                        _sim_slow_pan_hits.append(str(_sid_k))
                elif "static_cam" not in _tags_k and "allow_pan" not in _tags_k and _parts_k:
                    _is_slow_pan = False
                    for _pk in _parts_k:
                        if not isinstance(_pk, dict):
                            continue
                        _mv_k = str(_pk.get("move") or "")
                        if _mv_k in ("cut", "hold", "snap_zoom", "whip"):
                            continue
                        if _mv_k in ("orbit", "track"):
                            _is_slow_pan = True
                            break
                        _az0_k, _az1_k = _pk.get("azimuth"), _pk.get("azimuthTo")
                        if isinstance(_az0_k, (int, float)) and isinstance(_az1_k, (int, float)):
                            if abs(float(_az1_k) - float(_az0_k)) >= 8.0:
                                _is_slow_pan = True
                                break
                    if _is_slow_pan:
                        _sim_slow_pan_hits.append(str(_sid_k))
                # 3) Prop / world causality check + no unmotivated face-swap-only fluff
                _has_prop_world = any(
                    bool(_rw_k.get(k))
                    for k in ("items", "held", "chests", "doors", "booms", "blockProps", "fxProps", "waves", "fires", "pours")
                ) or bool(_ss_k.get("props"))
                if _has_prop_world:
                    _sim_prop_shots += 1
                _has_move = any(
                    bool((fv or {}).get("walk")) or (isinstance((fv or {}).get("keys"), list) and len(fv["keys"]) >= 2)
                    for fv in _figs_k.values() if isinstance(fv, dict)
                )
                _has_causal_act = any(
                    isinstance(a, dict) and str(a.get("kind") or "") in _SIM_CAUSAL_ACTS
                    for al in _acts_k.values() if isinstance(al, list) for a in al
                )
                if _rw_k.get("memeFaces") and not (_has_prop_world or _has_move or _has_causal_act):
                    _sim_no_action_face_hits.append(str(_sid_k))
            if _sim_talk_hits:
                fail(
                    f"SIM_DIALOGUE_ACT_FORBIDDEN: silent simulation shot(s) {_sim_talk_hits[:8]} use 'talk' act! "
                    "There is ZERO narration — replace talking with physical cause->effect acting (lookUp, stomp, reach, pickup, crouch, panicJump) + simkit.py!"
                )
            if len(shots) >= 4 and len(_sim_slow_pan_hits) > max(1, int(len(shots) * 0.25)):
                fail(
                    f"SIM_SLOW_PAN_SPAM: {len(_sim_slow_pan_hits)}/{len(shots)} simulation shot(s) {_sim_slow_pan_hits[:8]} use slow horizontal panning! "
                    "Use locked tripod cuts (move='cut'), crisp snap_zoom punch-ins, vertical tilts, or whip cuts via scripts/simkit.py."
                )
            if len(shots) >= 4 and len(_sim_no_action_face_hits) >= max(2, int(len(shots) * 0.40)):
                fail(
                    f"SIM_FACE_SWAP_NO_ACTION: {len(_sim_no_action_face_hits)}/{len(shots)} simulation shot(s) {_sim_no_action_face_hits[:8]} swap meme faces with zero prop/movement/causal act! "
                    "Never walk up to another villager just to change expressions — stage cause -> prop consequence -> reaction -> witness!"
                )
            if len(shots) >= 8 and (_sim_prop_shots / len(shots)) < 0.30:
                fail(
                    f"SIM_LOW_PROP_CAUSALITY: only {_sim_prop_shots}/{len(shots)} simulation shots interact with physical props/items/chests/booms (<30%)! "
                    "Build real physical cause->effect chains (tree stomp -> falling apple -> pickup & eat -> sneaky witness) using scripts/simkit.py."
                )
            # Verify no > 20s static gap without gag/toast/meme-face/scene change
            _sh_sim = proj / "anim" / "shots.json"
            if _sh_sim.is_file():
                _sd_sim = json.loads(_sh_sim.read_text(encoding="utf-8"))
                _fps_sim = max(1.0, float(_sd_sim.get("fps") or 30.0))
                _last_beat_s = 0.0
                for _sr in (_sd_sim.get("shots") or []):
                    _sid_s = str(_sr.get("id") or "")
                    _t0_s = float(_sr.get("a", 0)) / _fps_sim
                    _rw_s = (shots.get(_sid_s) or {}).get("raw") or {}
                    _has_gag = bool(_rw_s.get("memeFaces") or _rw_s.get("simToasts") or _rw_s.get("shake") or _rw_s.get("bursts") or _rw_s.get("booms") or _rw_s.get("items"))
                    if _has_gag:
                        _last_beat_s = _t0_s
                    elif _t0_s - _last_beat_s > 20.0:
                        fail(f"SIM_LONG_STATIC_GAP: shot {_sid_s} sits {_t0_s - _last_beat_s:.1f}s (>20s) without meme_face, sim_toast, shake, burst, boom, or item gag!")
        if is_storytime and len(shots) >= 10:
            if media_shots_cnt < 2:
                enforce(f"story-time has only {media_shots_cnt} shot(s) with sourced media — mix real verified photos/short <=7s clips with Minecraft 3D recreation scenes")
            elif fullscreen_media_cnt / len(shots) > 0.65:
                enforce(f"story-time has {fullscreen_media_cnt}/{len(shots)} (>65%) fullscreen B-roll cutaways — keep alternating back into Minecraft voxel animation & desk/bedroom reenactments!")
        if len(shots) >= 10:
            if fw_ver < 4:
                cam_lock_cnt = sum(
                    1 for sspec in shots.values()
                    if any((fv or {}).get("look") == "cam" for fv in (sspec.get("figs") or {}).values())
                    and str((sspec.get("cam") or {}).get("shot") or "") not in {"face_closeup", "reaction_closeup", "ecu_eye", "closeup"}
                )
                if cam_lock_cnt > max(4, int(len(shots) * 0.5)):
                    enforce(f"look='cam' stalker spam ({cam_lock_cnt}/{len(shots)} non-closeup shots force look='cam') — let characters look naturally at props, destinations, or partners!")
            if fw_ver < 4:
                bad_sun = [
                    sid_s for sid_s, sspec in shots.items()
                    if isinstance((sspec.get("raw") or {}).get("sunDisc"), dict)
                    and ((sspec.get("raw") or {}).get("cycle") is None or (sspec.get("raw") or {}).get("cycle") in ([], "", {}))
                ]
                if bad_sun:
                    enforce(
                        f"raw.sunDisc set without raw.cycle on shot(s) {sorted(bad_sun)} — "
                        "TapperFx.tsx renders nothing when cycle is undefined! Remove dead sunDisc or add raw.cycle + size 12..20."
                    )
        if len(shots) >= 8 and len(rear_shots) > max(2, int(len(shots) * 0.22)):
            enforce_v3(
                f"BACK_SHOT_SPAM — {len(rear_shots)}/{len(shots)} shots ({rear_shots}) use rear/over-shoulder angles showing backs of heads! "
                "Keep rear/OTS angles <= 22% and vary frontal three_quarter, two_shot, low_angle, hero, face_closeup."
            )

        # ---- fw >= 4 HARD REALITY, CONTINUITY, CAMERA & LOOP GATES ----
        if fw_ver >= 4:
            _cast_map = (_pcfg.get("cast") or {}) if isinstance(_pcfg, dict) else {}
            _HOSTILES = {"creeper", "zombie", "husk", "drowned", "skeleton", "stray", "vindicator", "pillager", "ravager", "witch"}
            _HUMANOIDS = {"player", "villager", "iron_golem", "wandering_trader", "witch", "pillager", "vindicator"}
            _SHOT_DIST = {
                "wide": 2.8, "establishing": 3.1, "macro_wide": 3.2,
                "medium": 1.9, "two_shot": 2.15, "three_quarter": 1.85,
                "hero": 1.85, "low_angle": 1.78, "high_angle": 2.05,
                "closeup": 1.25, "face_closeup": 1.12, "reaction_closeup": 1.18,
                "prop_closeup": 1.15, "ecu_eye": 0.78, "over_shoulder": 1.8, "follow_rear": 2.0,
            }
            _DEF_EL = {"wide": 10, "establishing": 12, "high_angle": 24, "low_angle": -3, "hero": 2, "prop_closeup": 14, "face_closeup": 2, "reaction_closeup": 2}
            _DEF_FOV = {"wide": 52, "establishing": 54, "face_closeup": 40, "prop_closeup": 40, "ecu_eye": 36}

            def _mob_of(aid: str) -> str:
                return str((_cast_map.get(aid) or {}).get("mob") or aid).lower()

            def _walk_info(fs: dict, prev_map: dict[str, list[float]], aid: str, shot_dur: int) -> tuple[list[list[float]], float, float, float, str]:
                """Return (pts, total_xz_dist, start_f, end_f, gait)."""
                wk = fs.get("walk")
                gait = str(fs.get("gait") or "")
                pts: list[list[float]] = []
                if isinstance(wk, dict) and isinstance(wk.get("via"), list) and wk["via"]:
                    for vp in wk["via"]:
                        if vp == "prev" and aid in prev_map:
                            pts.append(list(prev_map[aid]))
                        elif _is_v3(vp):
                            pts.append([float(vp[0]), float(vp[1]), float(vp[2])])
                    if len(pts) >= 2:
                        td = sum(math.hypot(pts[i][0] - pts[i - 1][0], pts[i][2] - pts[i - 1][2]) for i in range(1, len(pts)))
                        st = float(wk.get("start") or 0) if isinstance(wk.get("start"), (int, float)) else 0.0
                        sp = float(wk.get("speed") or 0.1) if isinstance(wk.get("speed"), (int, float)) else 0.1
                        dur_m = (td * 30.0 / sp) if sp > 0.75 else (td / max(0.005, sp))
                        return pts, td, st, st + dur_m, (gait or "walk")
                ks = [k for k in (fs.get("keys") or []) if isinstance(k, dict) and _is_v3(k.get("at"))]
                if len(ks) >= 2:
                    pts = [[float(k["at"][0]), float(k["at"][1]), float(k["at"][2])] for k in ks]
                    td = sum(math.hypot(pts[i][0] - pts[i - 1][0], pts[i][2] - pts[i - 1][2]) for i in range(1, len(pts)))
                    st = float(ks[0].get("f") or 0) if isinstance(ks[0].get("f"), (int, float)) else 0.0
                    en = float(ks[-1].get("f") or shot_dur) if isinstance(ks[-1].get("f"), (int, float)) else float(shot_dur)
                    return pts, td, st, en, str(ks[0].get("gait") or gait or "walk")
                ap = fs.get("at")
                if ap == "prev" and aid in prev_map:
                    return [list(prev_map[aid])], 0.0, 0.0, 0.0, "idle"
                if _is_v3(ap):
                    return [[float(ap[0]), float(ap[1]), float(ap[2])]], 0.0, 0.0, 0.0, "idle"
                return [], 0.0, 0.0, 0.0, "idle"

            def _eval_at_u(pts: list[list[float]], u: float) -> list[float]:
                if not pts:
                    return [0.0, 0.0, 0.0]
                if len(pts) == 1:
                    return list(pts[0])
                seg = u * (len(pts) - 1)
                idx = min(len(pts) - 2, max(0, int(seg)))
                t = seg - idx
                return [pts[idx][k] + (pts[idx + 1][k] - pts[idx][k]) * t for k in range(3)]

            def _resolve_yaw_deg(fs: dict, pts: list[list[float]], u: float) -> float:
                if isinstance(fs.get("facing"), (int, float)):
                    return float(fs["facing"])
                if len(pts) >= 2:
                    dx = pts[-1][0] - pts[0][0]
                    dz = pts[-1][2] - pts[0][2]
                    if math.hypot(dx, dz) > 0.05:
                        return -math.degrees(math.atan2(dx, dz))
                return 0.0

            def _angle_diff_deg(a: float, b: float) -> float:
                d = (a - b + 180.0) % 360.0 - 180.0
                return abs(d)

            _prev_e: dict[str, list[float]] = {}
            _ordered_ak = sorted(shots.items(), key=lambda kv: _shot_sort_key(kv[0]))
            _shot_durs: dict[str, int] = {}
            _sjson_p = proj / "anim" / "shots.json"
            if _sjson_p.is_file():
                try:
                    for _sr in (json.loads(_sjson_p.read_text(encoding="utf-8")).get("shots") or []):
                        if isinstance(_sr, dict) and _sr.get("id") is not None:
                            _shot_durs[str(_sr["id"])] = max(1, int(_sr.get("b", 71)) - int(_sr.get("a", 0)) + 1)
                except Exception:
                    pass

            _first_info: dict | None = None
            _last_info: dict | None = None
            _prev_set_of: dict[str, str] = {}
            _prev_wading: dict[str, bool] = {}
            _prev_shot_water_splash: bool = False
            _prev_shot_boom_destruct: tuple[str, str, list] | None = None
            _consec_act_sig: tuple[str, ...] | None = None
            _consec_act_start: str = ""
            _consec_act_len: int = 0
            _TIME_SKIP_RE = re.compile(
                r"\b(?:next\s+day|next\s+morning|the\s+next(?:\s+\w+)?|the\s+morning|at\s+dawn|by\s+dawn|at\s+sunrise|"
                r"later|hours\s+later|minutes\s+later|days?\s+later|weeks?\s+later|months?\s+later|years?\s+later|"
                r"after\s+(?:a|the|\d+)\s+(?:day|week|month|year|hour|minute)s?|"
                r"by\s+midnight|at\s+night|one\s+night|that\s+night|"
                r"at\s+dusk|at\s+sunset|tomorrow|meanwhile|suddenly\s+at)\b",
                re.I,
            )
            _WATER_COLOR_HEX = {"#e0f2fe", "#7dd3fc", "#38bdf8", "#60a5fa", "#0ea5e9", "#2563eb", "#93c5fd", "#bae6fd"}
            _DIRT_COLOR_HEX = {"#7c5536", "#5c3d24", "#8b5a2b", "#6b4423", "#4e342e"}
            _DIG_TAG_RE = re.compile(r"dig|dirt|moat|trench|soil|gravel|sand|earth|excavat|mine|mud", re.I)
            _WATER_TAG_RE = re.compile(r"splash|water|moat|pour|plunge|dive|swim|ripple", re.I)
            _META_ACTS = {"tag", "expr", "badge", "glowing", "talk", "pose"}
            _HOOK_ACTIVE_ACTS = {
                "reach", "tap", "mine", "punch", "panicJump", "fallBack", "crouch", "crouchRun", "lift",
                "throw", "potionThrow", "swing", "attack", "charge", "aim", "fire", "block", "climb",
                "jumpOut", "trip", "duck", "stomp", "golemSmash", "knock", "press", "wave", "point",
                "doubleTake", "headGrab", "armsUp", "place", "carry", "careTap", "sneeze", "scream",
            }
            _HOOK_FX_KEYS = {
                "booms", "bursts", "items", "waves", "fires", "doors", "chests", "bolts",
                "blockfx", "worldMarks", "eyelids", "shake", "pours", "lavaColumns", "storm",
                "glints", "arrows", "shatter",
            }
            _RUIN_SET_RE = re.compile(r"(?:ruin|after|blast|crater|dmg|damaged|broken|destroyed|wreck)", re.I)
            _BUILDING_NOUN_RE = re.compile(r"\b(?:house|houses|roof|wall|walls|home|cottage|library|stall|bakery|shop|tower)\b", re.I)
            _DESTRUCT_VERB_RE = re.compile(r"\b(?:blew\s+up|blow(?:s|ing)?\s+up|explod(?:e|ed|es|ing)|crater|destroyed|blasted)\b", re.I)
            _SLEEP_ACT_OK = {"bed", "headDrop", "sit", "kneel"} | ({"lying"} if "lying" in CANONICAL_ACTS else set())

            for _idx_g, (_sid_g, _ss_g) in enumerate(_ordered_ak):
                _s_set_g = str(_ss_g.get("set") or proj_cfg.get("defaultSet") or "")
                if sets_dir.is_dir() and _s_set_g and _s_set_g not in _water_grids:
                    _vf_g = sets_dir / f"{_s_set_g}.voxel.json"
                    if _vf_g.is_file():
                        try:
                            _vd_g = json.loads(_vf_g.read_text(encoding="utf-8"))
                            _wg, _lg = _extra_grids(_vd_g)
                            _water_grids[_s_set_g], _light_grids[_s_set_g] = _wg, _lg
                            if _s_set_g not in _grids:
                                _grids[_s_set_g] = _solid_grid(_vd_g)
                        except Exception:
                            _water_grids[_s_set_g], _light_grids[_s_set_g] = set(), set()
                _wg_s = _water_grids.get(_s_set_g, set())
                _lg_s = _light_grids.get(_s_set_g, set())
                _sg_s = _grids.get(_s_set_g, set())
                _dur_g = _shot_durs.get(_sid_g, 72)
                _raw_g = _ss_g.get("raw") or {}
                _tags_g = set(str(t) for t in (_raw_g.get("tags") or []))
                _figs_g = _ss_g.get("figs") or {}
                _booms_g = [b for b in (_raw_g.get("booms") or []) if isinstance(b, dict)]
                _bursts_g = [b for b in (_raw_g.get("bursts") or []) if isinstance(b, dict)]
                _waves_g = [w for w in (_raw_g.get("waves") or []) if isinstance(w, dict)]
                _boom_mobs = {str(b.get("mob")) for b in _booms_g if b.get("mob")}
                _cue_g = cues.get(_sid_g, "")
                _clow_g = _cue_g.lower()

                _winfo: dict[str, tuple[list[list[float]], float, float, float, str]] = {}
                for _aid_g, _fs_g in _figs_g.items():
                    if not isinstance(_fs_g, dict) or _fs_g.get("hidden"):
                        continue
                    _winfo[_aid_g] = _walk_info(_fs_g, _prev_e, _aid_g, _dur_g)

                # 0a) UNSUPPORTED_PROP_IN_PROPS — mirror check_props.mjs before mc-stage crashes with PROP_NOT_DRAWABLE!
                for _pp_u in (_ss_g.get("props") or []):
                    if not isinstance(_pp_u, dict):
                        continue
                    _it_u = str(_pp_u.get("item") or "").strip().lower()
                    if _it_u and _it_u in _non_drawable_items:
                        _p_kind = _non_drawable_items[_it_u]
                        _p_hb = _pp_u.get("heldBy") or "<actor>"
                        if _it_u == "shield":
                            _u_fix = f"FIX: remove 'shield' from props=[...] and call shield_equip('{_p_hb}', f=0) (or set raw.held={{'{_p_hb}': [{{'f': 0, 'item': 'shield'}}]}})."
                        elif _it_u in ("chest", "trapped_chest", "ender_chest"):
                            _u_fix = f"FIX: replace item='{_it_u}' with {{'id': '{_pp_u.get('id') or 'box'}', 'chest': True, 'at': [x,y,z], 'open': [[0,0],[16,0.9]]}} or raw.chests=[...]."
                        else:
                            _u_fix = f"FIX: replace non-drawable '{_it_u}' ({_p_kind}) in props=[...] with a drawable item, block prop, or raw.blockProps."
                        fail(
                            f"autokey shot {_sid_g}: UNSUPPORTED_PROP_IN_PROPS — prop '{_pp_u.get('id')}' uses non-drawable item '{_it_u}' "
                            f"({_p_kind} renderer; crashes mc-stage with PROP_NOT_DRAWABLE)! {_u_fix}"
                        )
                for _it_idx, _it_u_obj in enumerate(_raw_g.get("items") or []):
                    if not isinstance(_it_u_obj, dict):
                        continue
                    _it_u2 = str(_it_u_obj.get("item") or "").strip().lower()
                    if _it_u2 and _it_u2 in _non_drawable_items:
                        _p_kind2 = _non_drawable_items[_it_u2]
                        fail(
                            f"autokey shot {_sid_g}: UNSUPPORTED_PROP_IN_PROPS — raw.items[{_it_idx}] uses non-drawable item '{_it_u2}' "
                            f"({_p_kind2} renderer; crashes mc-stage with PROP_NOT_DRAWABLE)! "
                            f"FIX: replace '{_it_u2}' with a drawable item, raw.chests, or raw.blockProps (use raw.held for 'shield')."
                        )

                # 0a2) HOOK_FIRST_FRAME_BORING — Shot 01 must visually move or show action immediately (0-3s scroll-stop!)
                if _idx_g == 0 and not is_storytime and len(_ordered_ak) >= 12:
                    _h_has_motion = any(v[1] >= 0.30 for v in _winfo.values())
                    _h_has_fx = any(bool(_raw_g.get(k)) for k in _HOOK_FX_KEYS)
                    _h_has_held = any(
                        isinstance(pr, dict) and pr.get("heldBy") for pr in (_ss_g.get("props") or [])
                    ) or any(
                        isinstance(seq, list) and any(isinstance(e, dict) and e.get("item") for e in seq)
                        for seq in (_raw_g.get("held") or {}).values()
                    )
                    _h_has_act = any(
                        isinstance(a, dict) and str(a.get("kind") or "") in _HOOK_ACTIVE_ACTS
                        for al in (_ss_g.get("acts") or {}).values() if isinstance(al, list) for a in al
                    )
                    if not (_h_has_motion or _h_has_fx or _h_has_held or _h_has_act):
                        fail(
                            f"autokey shot {_sid_g}: HOOK_FIRST_FRAME_BORING — Shot 01 opens with zero actor motion, zero held prop, "
                            "zero interactive FX, and zero active gesture (static talking statues lose 0-3s viewers)! "
                            "FIX: open Shot 01 mid-action with a visible prop/held item, walk/run, dig/pour/boom burst, or bold gesture (reach/panicJump/headGrab/doubleTake)."
                        )

                # 0a3) BOOM_WITHOUT_PERSISTENT_CRATER — blowing up an intact set cannot magically un-explode on the next shot!
                if _prev_shot_boom_destruct is not None and "crater_ok" not in _tags_g:
                    _bp_sid, _bp_set, _bp_cells = _prev_shot_boom_destruct
                    if (
                        _s_set_g == _bp_set
                        and not _RUIN_SET_RE.search(_s_set_g)
                        and not _waves_g
                        and not _raw_g.get("shatter")
                        and not any(float(b.get("f", 99)) < 0 for b in _booms_g)
                    ):
                        _bp_base = re.sub(r"-(?:day|night|dawn|dusk|intact)$", "", _bp_set, flags=re.I)
                        fail(
                            f"autokey shot {_sid_g}: BOOM_WITHOUT_PERSISTENT_CRATER — shot {_bp_sid} destroyed cells {_bp_cells[:4]} on intact set '{_bp_set}', "
                            f"yet shot {_sid_g} stays on the exact same intact set '{_s_set_g}' with no crater/ruin swap! "
                            f"FIX: switch shot {_sid_g} to a damaged/ruins set variant (e.g. '{_bp_base}-ruins-night') with those cells carved to air (or add raw.waves / aftermath boom f<0)."
                        )

                # 0) SAME_SET_CONTINUITY_RESET — prevent chasing hostiles resetting backward on the same set (even with cut=True!),
                #    or non-cut actors jumping >2.5m inside the same 10m pocket! (Intentional cut=True zone jumps on giant sets stay allowed.)
                if "time_skip" not in _tags_g and not _TIME_SKIP_RE.search(_clow_g):
                    _is_cut_g = bool(_ss_g.get("cut")) or (_raw_g.get("trans") == "cut")
                    for _aid_g, (_pts_g, _, _, _, _) in _winfo.items():
                        if _aid_g in _prev_e and _prev_set_of.get(_aid_g) == _s_set_g and _pts_g:
                            _jmp = math.hypot(_pts_g[0][0] - _prev_e[_aid_g][0], _pts_g[0][2] - _prev_e[_aid_g][2])
                            _is_hostile_a = _mob_of(_aid_g) in _HOSTILES
                            _same_pocket = (round(_pts_g[0][0] / 10.0), round(_pts_g[0][2] / 10.0)) == (round(_prev_e[_aid_g][0] / 10.0), round(_prev_e[_aid_g][2] / 10.0))
                            if _jmp > 2.5 and (_is_hostile_a or (not _is_cut_g and _same_pocket)):
                                fail(
                                    f"autokey shot {_sid_g}: SAME_SET_CONTINUITY_RESET — '{_aid_g}' jumped {_jmp:.1f}m on the same set '{_s_set_g}' "
                                    f"({[round(v, 2) for v in _prev_e[_aid_g]]} -> {[round(v, 2) for v in _pts_g[0]]}) with no time skip! "
                                    "FIX: continue from the actor's previous end position (never reset a chasing creeper backward!), or tag 'time_skip' if time actually passed."
                                )

                # 0b) LITERAL SHOW-IT CHECKS (eyelids, shield, dig, sleep, house boom)
                _all_held_items = {
                    str(pr.get("item")).lower()
                    for pr in ((_ss_g.get("props") or []) + (_raw_g.get("props") or []))
                    if isinstance(pr, dict) and pr.get("item")
                }
                for _hv_list in (_raw_g.get("held") or {}).values():
                    if isinstance(_hv_list, list):
                        for _hi in _hv_list:
                            if isinstance(_hi, dict) and _hi.get("item"):
                                _all_held_items.add(str(_hi["item"]).lower())
                if re.search(r"\b(?:squint(?:ed|ing|s)?|shut\s+(?:their|our|his|her|my)\s+eyes|closed\s+(?:their|our|his|her|my)\s+eyes|opened\s+(?:their|our|his|her|my)\s+eyes|blink(?:ed|ing|s)?)\b", _clow_g):
                    if not (_raw_g.get("eyelids")):
                        fail(
                            f"autokey shot {_sid_g}: EYELIDS_MISSING — narration mentions squinting/closing/opening eyes (\"{_cue_g}\"), "
                            "but raw.eyelids is empty! FIX: add raw.eyelids=[[0,0],[12,0.96],[30,0.96],[50,0.0]] (or blink_squint('squint_shut'))."
                        )
                if re.search(r"\bshield\b", _clow_g) and not re.search(r"\bno\s+shield\b", _clow_g):
                    if not any("shield" in it for it in _all_held_items):
                        fail(
                            f"autokey shot {_sid_g}: SHIELD_NOT_HELD — narration says 'shield' (\"{_cue_g}\"), "
                            "but nobody holds a shield! FIX: add shield_equip('<actor>', f=0) (routes to raw.held; NEVER put 'shield' in props=[...]!)."
                        )
                if re.search(r"\b(?:dig|dug|digging|excavat\w*)\b", _clow_g):
                    _has_dig_tool = any(("shovel" in it or "pickaxe" in it) for it in _all_held_items)
                    _has_dig_burst = any(
                        bool(_DIG_TAG_RE.search(str(b.get("cause") or b.get("tag") or "")))
                        or any(str(c).lower() in _DIRT_COLOR_HEX for c in (b.get("colors") or []))
                        for b in _bursts_g
                    )
                    _has_dig_wave = any(
                        str(w.get("to") or "").lower() == "air"
                        or bool(_DIG_TAG_RE.search(str(w.get("cause") or w.get("tag") or "")))
                        for w in _waves_g
                    )
                    if not (_has_dig_tool or _has_dig_burst or _has_dig_wave):
                        fail(
                            f"autokey shot {_sid_g}: DIG_NOT_SHOWN — narration says digging (\"{_cue_g}\"), "
                            "with no shovel/pickaxe held and no dirt/dig burst or removal wave! "
                            "FIX: add dig_action('<actor>', at=[x,y,z], f=16, item='iron_shovel') (or hold iron_shovel + dirt raw.bursts with cause='dig_dirt')."
                        )
                if re.search(r"\b(?:sleep(?:s|ing)?|asleep|snooz\w*|snor\w*|napping)\b", _clow_g) and not re.search(r"\b(?:can'?t|never|didn'?t|not)\s+sleep", _clow_g):
                    _acts_all = [str(a.get("kind") or "") for al in (_ss_g.get("acts") or {}).values() if isinstance(al, list) for a in al if isinstance(a, dict)]
                    _marks_txt = " ".join(str(m.get("text") or "").upper() for m in (_raw_g.get("worldMarks") or []) if isinstance(m, dict))
                    if not (set(_acts_all) & _SLEEP_ACT_OK) and "Z" not in _marks_txt:
                        fail(
                            f"autokey shot {_sid_g}: SLEEP_NOT_SHOWN — narration says sleeping (\"{_cue_g}\"), "
                            "with no resting pose (bed/headDrop/sit/kneel) or 'ZZZ' worldMarks! "
                            "FIX: add headDrop/bed act + sleep_zzz('<actor>', at=[x,y,z]) (or 'ZZZ' worldMarks)."
                        )
                if re.search(r"\b(?:blew\s+up|blow(?:s|ing)?\s+up|explod(?:e|ed|es|ing)|crater)\b", _clow_g) and re.search(r"\b(?:house|houses|roof|wall|home|cottage|library|stall|bakery)\b", _clow_g):
                    if not _booms_g:
                        fail(
                            f"autokey shot {_sid_g}: HOUSE_BOOM_MISSING — narration says a house/wall blew up (\"{_cue_g}\"), "
                            "but raw.booms is empty! FIX: add raw.booms=[make_boom(at=[x,y,z], f=24, cells=[[x,y,z],...], water=False)] so chunks actually blow apart."
                        )

                # 0c) CONSECUTIVE_IDENTICAL_ACTS — prevent 3+ consecutive shots repeating the exact same lead act!
                if len(_ordered_ak) >= 8:
                    _zzz_pts = [
                        m["at"] for m in (_raw_g.get("worldMarks") or [])
                        if isinstance(m, dict) and "Z" in str(m.get("text") or "").upper() and _is_v3(m.get("at"))
                    ]
                    _zzz_actors = {
                        str(m.get("actor") or "")
                        for m in (_raw_g.get("worldMarks") or [])
                        if isinstance(m, dict) and "Z" in str(m.get("text") or "").upper() and m.get("actor")
                    }
                    for _za_id, (_za_pts, _, _, _, _) in _winfo.items():
                        if _za_pts and any(math.hypot(_za_pts[0][0] - zp[0], _za_pts[0][2] - zp[2]) <= 1.2 for zp in _zzz_pts):
                            _zzz_actors.add(_za_id)
                    _subj_act_raw = (_ss_g.get("cam") or {}).get("subject")
                    _lead_ids: list[str] = []
                    if isinstance(_subj_act_raw, str):
                        if _subj_act_raw.startswith(("two:", "group:")):
                            _lead_ids = [x.strip() for x in _subj_act_raw.split(":", 1)[1].split(",") if x.strip()]
                        else:
                            _lead_ids = [_subj_act_raw.replace("face:", "").strip()]
                    elif isinstance(_subj_act_raw, dict) and isinstance(_subj_act_raw.get("targets"), list):
                        _lead_ids = [str(x).strip() for x in _subj_act_raw["targets"] if isinstance(x, str) and x.strip()]
                    _dom_parts: list[str] = []
                    for _lid in _lead_ids:
                        if _lid in _zzz_actors:
                            continue
                        _la_list = [
                            str(a.get("kind") or "")
                            for a in ((_ss_g.get("acts") or {}).get(_lid) or [])
                            if isinstance(a, dict) and str(a.get("kind") or "") not in _META_ACTS
                        ]
                        if _la_list:
                            _dom_parts.append(f"{_lid}:{'+'.join(_la_list)}")
                    _cur_act_sig = tuple(_dom_parts) if _dom_parts else None
                    if _cur_act_sig and _cur_act_sig == _consec_act_sig and "held_beat" not in _tags_g:
                        _consec_act_len += 1
                        if _consec_act_len == 3:
                            fail(
                                f"autokey shots {_consec_act_start}..{_sid_g}: CONSECUTIVE_IDENTICAL_ACTS — lead actor(s) repeat exact act sequence "
                                f"{list(_cur_act_sig)} across 3 consecutive shots! "
                                "FIX: vary physical body acting each cut (e.g. swap repeats for shrug, hipsHands, lean, point, wipeBrow, lookHands, doubleTake, armsCrossed)."
                            )
                    else:
                        _consec_act_sig = _cur_act_sig
                        _consec_act_start = _sid_g
                        _consec_act_len = 1 if _cur_act_sig else 0

                # 1) WATER_WALKING_ACTOR — never let actors Jesus-walk on open water (at ANY elevation y)!
                _water_ok_tags = {"in_water", "swimming", "wading", "boat"}
                _cur_has_water_splash = any(
                    bool(_WATER_TAG_RE.search(str(b.get("cause") or b.get("tag") or "")))
                    or any(str(c).lower() in _WATER_COLOR_HEX for c in (b.get("colors") or []))
                    for b in _bursts_g
                ) or any(bool(b.get("water")) for b in _booms_g) or bool(_raw_g.get("pours"))
                _cur_wading: dict[str, bool] = {}
                if _wg_s:
                    for _aid_g, (_pts_g, _, _, _, _) in _winfo.items():
                        _fs_g = _figs_g[_aid_g]
                        _is_wade_flag = bool(_fs_g.get("in_water") or _fs_g.get("swimming") or _fs_g.get("wading"))
                        _in_water_deep = False
                        _water_hit = None
                        for _pi in range(len(_pts_g)):
                            _segs_w = [(_pts_g[_pi], _pts_g[_pi])] if len(_pts_g) == 1 else ([(_pts_g[_pi], _pts_g[_pi + 1])] if _pi + 1 < len(_pts_g) else [])
                            for _pa, _pb in _segs_w:
                                for _pt_w in _interp_pts(_pa, _pb, step=0.25):
                                    _bx, _bz = math.floor(_pt_w[0]), math.floor(_pt_w[2])
                                    _fy = math.floor(_pt_w[1] - 0.01)
                                    if (_bx, _fy, _bz) in _wg_s and (_bx, _fy + 1, _bz) not in _sg_s:
                                        if not (_tags_g & _water_ok_tags) and not _is_wade_flag and (_pt_w[1] - (_fy + 1)) >= -0.05:
                                            _water_hit = ([round(_pt_w[0], 2), round(_pt_w[1], 2), round(_pt_w[2], 2)], (_bx, _fy, _bz))
                                            break
                                    if _pt_w[1] <= -0.30 and ((_bx, -1, _bz) in _wg_s or (_bx, math.floor(_pt_w[1]), _bz) in _wg_s):
                                        _in_water_deep = True
                                if _water_hit:
                                    break
                            if _water_hit:
                                break
                        if _water_hit:
                            fail(
                                f"autokey shot {_sid_g}: WATER_WALKING_ACTOR — '{_aid_g}' stands/walks on open water at {_water_hit[0]} "
                                f"(water block {_water_hit[1]} in '{_s_set_g}')! "
                                "FIX: route onto solid ground/bridge, OR call creeper_wade(...) / lower y to -0.55 and set wading=True to splash inside the water."
                            )
                        _now_wading = _is_wade_flag or _in_water_deep
                        _cur_wading[_aid_g] = _now_wading
                        if (
                            _now_wading
                            and not _prev_wading.get(_aid_g, False)
                            and "water_entry_ok" not in _tags_g
                            and not _cur_has_water_splash
                            and not _prev_shot_water_splash
                        ):
                            fail(
                                f"autokey shot {_sid_g}: WATER_NO_SPLASH_ENTRY — '{_aid_g}' enters water (wading/y<=-0.3) in '{_s_set_g}' "
                                "with NO water splash burst/pour/water boom on this or the previous shot! "
                                "FIX: add a cyan/blue water raw.bursts (cause='water_splash', colors=['#e0f2fe','#7dd3fc','#38bdf8']) at the entry point."
                            )
                _prev_wading = _cur_wading
                _prev_shot_water_splash = _cur_has_water_splash

                # 2) CREEPER_HISS_OR_BOOM_FAKE — real raw.booms required (no fake bounce/confetti!)
                _creepers = [aid for aid in _winfo if _mob_of(aid) == "creeper"]
                if _creepers:
                    if re.search(r"\b(?:hiss(?:ed|es|ing)?|swell(?:s|ed|ing)?|fuse|ignit(?:e|ed|es|ing)?)\b", _clow_g) and not re.search(r"\b(?:not|never|didn'?t|no)\s+(?:hiss|swell|ignit)", _clow_g):
                        if not any(c in _boom_mobs for c in _creepers):
                            fail(
                                f"autokey shot {_sid_g}: CREEPER_HISS_WITHOUT_SWELL — narration describes hiss/swell/fuse (\"{_cue_g}\"), "
                                f"but raw.booms has NO entry for creeper {_creepers}! "
                                "FIX: add raw.booms=[make_boom(at=[x,y,z], f=78, mob='creeper1', fuse=68, water=True)] (or f inside shot for blast) so BOTH Remotion & Tester swell + flash white."
                            )
                    if re.search(r"\b(?:boom|explod(?:e|ed|es|ing)|explosion|blew\s+up|blow(?:s|ing)?\s+up|detonat(?:e|ed|es|ing))\b", _clow_g):
                        if not any(str(b.get("mob") or "") in _creepers and 0 <= float(b.get("f", -1)) <= _dur_g for b in _booms_g):
                            fail(
                                f"autokey shot {_sid_g}: CREEPER_BOOM_FAKE — narration describes explosion/BOOM (\"{_cue_g}\"), "
                                f"but raw.booms has NO blast at 0<=f<={_dur_g} targeting {_creepers}! "
                                "FIX: use make_boom(at=[x,y,z], f=24, mob='creeper1', water=True) so the creeper vanishes with real flash + smoke/splash puffs."
                            )

                # 3) CREEPER_PROXIMITY_IDLE & HOSTILE_THREAT_STALL
                _non_creepers = [aid for aid in _winfo if _mob_of(aid) in _HUMANOIDS]
                for _cid_g in _creepers:
                    if _cid_g in _boom_mobs:
                        continue
                    _cpts, _cdist, _cst, _cen, _cgait = _winfo[_cid_g]
                    for _hid_g in _non_creepers:
                        _hpts = _winfo[_hid_g][0]
                        _d_min = min(
                            math.hypot(_eval_at_u(_cpts, u)[0] - _eval_at_u(_hpts, u)[0], _eval_at_u(_cpts, u)[2] - _eval_at_u(_hpts, u)[2])
                            for u in (0.15, 0.5, 0.85)
                        )
                        if _d_min < 2.8 and _cdist < 1.8:
                            fail(
                                f"autokey shot {_sid_g}: CREEPER_PROXIMITY_IDLE — creeper '{_cid_g}' sits {_d_min:.1f}m from '{_hid_g}' "
                                f"with no fuse/blast and only {_cdist:.1f}m movement! "
                                f"FIX: keep creeper >= 3.2m away while advancing/chasing, OR add raw.booms=[make_boom(at=[x,y,z], f=24, mob='{_cid_g}')] so it swells & blows up."
                            )
                            break
                if re.search(r"\b(?:chas(?:e|ed|es|ing)|pursu(?:e|ed|es|ing)|march(?:ed|es|ing)?\s+closer|stepp(?:ed|ing)\s+closer|advanc(?:e|ed|es|ing)|head(?:ed|ing)\s+straight)\b", _clow_g):
                    for _hid_m in [a for a in _winfo if _mob_of(a) in _HOSTILES and a not in _boom_mobs]:
                        _hpts, _hdist, _hst, _hen, _ = _winfo[_hid_m]
                        if _hdist > 0.1 and _hen < max(36.0, _dur_g * 0.62):
                            fail(
                                f"autokey shot {_sid_g}: HOSTILE_THREAT_STALL — '{_hid_m}' finishes moving at frame {_hen:.0f}/{_dur_g} and freezes still during a chase/threat beat! "
                                "FIX: extend its walk/run path & lower speed so it keeps advancing relentlessly across >= 65% of the shot."
                            )

                # 4) SPRINT_TOO_SHORT — narration says sprint/dash/flee/ran, actor must actually cover real ground!
                if re.search(r"\b(?:sprint(?:ed|ing|s)?|dash(?:ed|ing|es)?|bolted|fled|raced|ran\s+(?:back|away|hard|fast|straight))\b", _clow_g) and not re.search(r"\b(?:didn'?t|never|couldn'?t|not)\s+(?:sprint|dash|bolt|flee|race|run)\b", _clow_g):
                    _runners = [(a, v) for a, v in _winfo.items() if v[1] >= 2.8 and ("run" in v[4] or v[1] >= 3.5)]
                    if not _runners:
                        _best_d = max((v[1] for v in _winfo.values()), default=0.0)
                        fail(
                            f"autokey shot {_sid_g}: SPRINT_TOO_SHORT — narration says sprint/dash/run (\"{_cue_g}\"), "
                            f"but max actor travel is only {_best_d:.1f}m (<2.8m)! "
                            "FIX: give the sprinting actor a real run_path spanning >= 3.5m across the shot (speed so it runs >= 60% of the shot duration)."
                        )

                # 5) REACT_FACING_AWAY_FROM_THREAT — prevent impossible 180-deg owl-neck camera reactions!
                for _aid_g, _fs_g in _figs_g.items():
                    if _aid_g not in _winfo:
                        continue
                    _lk_g = _fs_g.get("look")
                    if not isinstance(_lk_g, str) or _lk_g not in _winfo or _lk_g == _aid_g:
                        continue
                    _pts_a, _, _, _, _ = _winfo[_aid_g]
                    _pts_t, _, _, _, _ = _winfo[_lk_g]
                    _pa0 = _eval_at_u(_pts_a, 0.25)
                    _pt0 = _eval_at_u(_pts_t, 0.25)
                    _dx_t, _dz_t = _pt0[0] - _pa0[0], _pt0[2] - _pa0[2]
                    if math.hypot(_dx_t, _dz_t) < 0.8:
                        continue
                    _want_yaw = -math.degrees(math.atan2(_dx_t, _dz_t))
                    _body_yaw = _resolve_yaw_deg(_fs_g, _pts_a, 0.25)
                    _diff = _angle_diff_deg(_want_yaw, _body_yaw)
                    if _diff > 125.0 and "allow_turn_back" not in _tags_g:
                        fail(
                            f"autokey shot {_sid_g}: REACT_FACING_AWAY_FROM_THREAT — '{_aid_g}' body faces yaw={_body_yaw:.0f}° "
                            f"while look='{_lk_g}' is {_diff:.0f}° behind them! (Physically impossible owl-neck stare toward camera!) "
                            f"FIX: set facing={round(_want_yaw, 0):.0f} on '{_aid_g}' so body faces '{_lk_g}' (within ±90°), or tag 'allow_turn_back' if cutting away."
                        )

                # 6) CAM_INSIDE_BLOCK / CAM_NEAR_EMISSIVE_BLOCK / CAM_INSIDE_ACTOR / CAM_OCCLUDED_BY_ACTOR
                _cam_g = _ss_g.get("cam") or {}
                _raw_cam_g = _raw_g.get("cam")
                if isinstance(_raw_cam_g, list) and _raw_cam_g:
                    for _rci, _rck in enumerate(_raw_cam_g):
                        if not isinstance(_rck, dict) or not _is_v3(_rck.get("pos")):
                            continue
                        _cpos = [float(v) for v in _rck["pos"]]
                        _cf_g = float(_rck.get("f", 0)) if isinstance(_rck.get("f", 0), (int, float)) else 0.0
                        _ug = max(0.0, min(1.0, _cf_g / max(1.0, float(_dur_g))))
                        _cb = (math.floor(_cpos[0]), math.floor(_cpos[1]), math.floor(_cpos[2]))
                        if _cb in _sg_s:
                            fail(
                                f"autokey shot {_sid_g}: CAM_INSIDE_BLOCK — raw.cam[{_rci}] lands inside solid block {list(_cb)} at f={_cf_g:.0f}! "
                                f"FIX: lift/offset raw.cam[{_rci}].pos out of {list(_cb)} into open air."
                            )
                            break
                        _bad_light = next((lc for lc in _lg_s if math.dist(_cpos, [lc[0] + 0.5, lc[1] + 0.5, lc[2] + 0.5]) < 0.78), None)
                        if _bad_light:
                            fail(
                                f"autokey shot {_sid_g}: CAM_NEAR_EMISSIVE_BLOCK — raw.cam[{_rci}] sits <0.78m from glowing block {list(_bad_light)} (whiteout glare)! "
                                f"FIX: offset raw.cam[{_rci}].pos >= 0.85m clear of {list(_bad_light)}."
                            )
                            break
                        for _oa, (_opts, _, _, _, _) in _winfo.items():
                            _op = _eval_at_u(_opts, _ug)
                            _oh = _cast_h.get(_oa, 1.8)
                            if math.hypot(_cpos[0] - _op[0], _cpos[2] - _op[2]) < 0.58 and (_op[1] - 0.1) <= _cpos[1] <= (_op[1] + _oh + 0.35):
                                fail(
                                    f"autokey shot {_sid_g}: CAM_INSIDE_ACTOR — raw.cam[{_rci}] clips inside '{_oa}' at {[round(v, 2) for v in _cpos]} (f={_cf_g:.0f})! "
                                    f"FIX: move raw.cam[{_rci}].pos >= 0.75m away from '{_oa}' at {[round(v, 2) for v in _op]}."
                                )
                                break
                else:
                    _sub_list = _cam_g.get("shots") if isinstance(_cam_g.get("shots"), list) and _cam_g.get("shots") else [_cam_g]
                    for _sp_i, _sp_g in enumerate(_sub_list):
                        if not isinstance(_sp_g, dict):
                            continue
                        _subj_g = _sp_g.get("subject", _cam_g.get("subject"))
                        _stype = str(_sp_g.get("shot") or _cam_g.get("shot") or "medium")
                        _st_raw = _sp_g.get("start", 0)
                        _en_raw = _sp_g.get("end", _dur_g)
                        _p0 = float(_st_raw) if isinstance(_st_raw, (int, float)) else (_dur_g * 0.5 if _st_raw == "mid" else 0.0)
                        _p1 = float(_en_raw) if isinstance(_en_raw, (int, float)) else (_dur_g * 0.5 if _en_raw == "mid" else float(_dur_g))
                        for _us in (0.15, 0.5, 0.85):
                            _ug = max(0.0, min(1.0, (_p0 + (_p1 - _p0) * _us) / max(1.0, float(_dur_g))))
                            # Resolve subject center, height, span, yaw
                            _s_ids: set[str] = set()
                            _is_pt = False
                            _grp_yaw = 0.0
                            if isinstance(_subj_g, dict) and _is_v3(_subj_g.get("at")):
                                _sp_pt = [float(v) for v in _subj_g["at"]]
                                _sh = float(_subj_g.get("h") or 1.4)
                                _sspan = float(_subj_g.get("span") or 1.0)
                                _syaw = math.radians(-float(_subj_g.get("facing") or 0.0))
                                _is_pt = True
                            elif isinstance(_subj_g, str) and (_subj_g.startswith("two:") or _subj_g.startswith("group:")):
                                _ids_l = [x.strip() for x in _subj_g.split(":", 1)[1].split(",") if x.strip() in _winfo]
                                if not _ids_l:
                                    continue
                                _s_ids = set(_ids_l)
                                _pts_l = [_eval_at_u(_winfo[x][0], _ug) for x in _ids_l]
                                _sp_pt = [sum(q[k] for q in _pts_l) / len(_pts_l) for k in range(3)]
                                _sh = max(_cast_h.get(x, 1.8) for x in _ids_l)
                                _sspan = min(4.5, math.hypot(max(q[0] for q in _pts_l) - min(q[0] for q in _pts_l), max(q[2] for q in _pts_l) - min(q[2] for q in _pts_l)))
                                _fx = sum(math.sin(-math.radians(_resolve_yaw_deg(_figs_g[x], _winfo[x][0], _ug))) for x in _ids_l)
                                _fz = sum(math.cos(-math.radians(_resolve_yaw_deg(_figs_g[x], _winfo[x][0], _ug))) for x in _ids_l)
                                _grp_yaw = max(-0.72, min(0.72, math.atan2(_fx, _fz))) if math.hypot(_fx, _fz) > 0.25 else (0.48 if len("".join(_ids_l)) % 2 == 0 else -0.48)
                                _syaw = _grp_yaw
                            else:
                                _tid = str(_subj_g or "").replace("face:", "").strip()
                                if _tid not in _winfo:
                                    continue
                                _s_ids = {_tid}
                                _sp_pt = _eval_at_u(_winfo[_tid][0], _ug)
                                _sh = _cast_h.get(_tid, 1.8)
                                _sspan = 0.0
                                _syaw = -math.radians(_resolve_yaw_deg(_figs_g[_tid], _winfo[_tid][0], _ug))
                            _az0 = float(_sp_g["azimuth"]) if isinstance(_sp_g.get("azimuth"), (int, float)) else (-16.0 if _stype == "three_quarter" else 0.0)
                            _az1 = float(_sp_g["azimuthTo"]) if isinstance(_sp_g.get("azimuthTo"), (int, float)) else (_az0 + (10.0 if _az0 <= 0 else -10.0))
                            _el0 = float(_sp_g["elevation"]) if isinstance(_sp_g.get("elevation"), (int, float)) else float(_DEF_EL.get(_stype, 6))
                            _el1 = float(_sp_g["elevationTo"]) if isinstance(_sp_g.get("elevationTo"), (int, float)) else _el0
                            _fov0 = float(_sp_g["fov"]) if isinstance(_sp_g.get("fov"), (int, float)) else float(_DEF_FOV.get(_stype, 46))
                            _fov1 = float(_sp_g["fovTo"]) if isinstance(_sp_g.get("fovTo"), (int, float)) else max(34.0, _fov0 - 4.0)
                            _az = _az0 + (_az1 - _az0) * _us
                            _el = _el0 + (_el1 - _el0) * _us
                            _fov = _fov0 + (_fov1 - _fov0) * _us
                            _href = min(2.15, max(0.9, _sh))
                            _bdist = _SHOT_DIST.get(_stype, 1.9) * _href * (1.0 + min(4.5, _sspan) * 0.24) * (1.0 - 0.06 * _us)
                            if _sspan > 0:
                                _hfov = 2.0 * math.atan(math.tan(math.radians(_fov) * 0.5) * (9.0 / 16.0))
                                _bdist = max(_bdist, (_sspan * 0.68) / max(0.08, math.tan(_hfov * 0.5)))
                            _ly = _sp_pt[1] + (_sh * 0.45 if _is_pt else (_sh * 0.78 if ("closeup" in _stype or _stype == "ecu_eye") else _sh * 0.56))
                            _th = _syaw + math.radians(_az)
                            _elr = math.radians(_el)
                            _cpos = [
                                _sp_pt[0] + math.cos(_elr) * math.sin(_th) * _bdist,
                                max(0.45, _ly + math.sin(_elr) * _bdist),
                                _sp_pt[2] + math.cos(_elr) * math.cos(_th) * _bdist,
                            ]
                            _cb = (math.floor(_cpos[0]), math.floor(_cpos[1]), math.floor(_cpos[2]))
                            if _cb in _sg_s:
                                fail(
                                    f"autokey shot {_sid_g}: CAM_INSIDE_BLOCK — camera lands inside solid block {list(_cb)} at u={_us:.2f}! "
                                    f"FIX: shift cam azimuth={round(_az0 + 30):.0f} or raise elevation={round(_el0 + 10):.0f} so lens stays in open air."
                                )
                                break
                            _bad_light = next((lc for lc in _lg_s if math.dist(_cpos, [lc[0] + 0.5, lc[1] + 0.5, lc[2] + 0.5]) < 0.78), None)
                            if _bad_light:
                                fail(
                                    f"autokey shot {_sid_g}: CAM_NEAR_EMISSIVE_BLOCK — camera sits <0.78m from glowing block {list(_bad_light)} (whiteout glare)! "
                                    f"FIX: shift cam azimuth={round(_az0 + 28):.0f} or move the lantern >= 0.85m clear of {[round(v, 2) for v in _cpos]}."
                                )
                                break
                            _hit_actor = None
                            for _oa, (_opts, _, _, _, _) in _winfo.items():
                                _op = _eval_at_u(_opts, _ug)
                                _oh = _cast_h.get(_oa, 1.8)
                                _cdxz = math.hypot(_cpos[0] - _op[0], _cpos[2] - _op[2])
                                if _cdxz < 0.58 and (_op[1] - 0.1) <= _cpos[1] <= (_op[1] + _oh + 0.35):
                                    _hit_actor = _oa
                                    break
                            if _hit_actor:
                                fail(
                                    f"autokey shot {_sid_g}: CAM_INSIDE_ACTOR — camera clips inside '{_hit_actor}' at {[round(v, 2) for v in _cpos]} (u={_us:.2f})! "
                                    f"FIX: shift cam azimuth={round(_az0 + 32):.0f} or move '{_hit_actor}' >= 0.8m clear of the camera lane."
                                )
                                break
                            # Check non-subject actor blocking the sightline between camera and subject eyes
                            _rx, _ry, _rz = _sp_pt[0] - _cpos[0], _ly - _cpos[1], _sp_pt[2] - _cpos[2]
                            _rlen2 = _rx * _rx + _ry * _ry + _rz * _rz
                            if _rlen2 > 0.25:
                                for _oa, (_opts, _, _, _, _) in _winfo.items():
                                    if _oa in _s_ids:
                                        continue
                                    _op = _eval_at_u(_opts, _ug)
                                    _oh = _cast_h.get(_oa, 1.8)
                                    _tt = ((_op[0] - _cpos[0]) * _rx + ((_op[1] + _oh * 0.55) - _cpos[1]) * _ry + (_op[2] - _cpos[2]) * _rz) / _rlen2
                                    if 0.15 < _tt < 0.85:
                                        _qx, _qy, _qz = _cpos[0] + _tt * _rx, _cpos[1] + _tt * _ry, _cpos[2] + _tt * _rz
                                        if math.hypot(_qx - _op[0], _qz - _op[2]) < 0.48 and (_op[1] - 0.05) <= _qy <= (_op[1] + _oh + 0.25):
                                            fail(
                                                f"autokey shot {_sid_g}: CAM_OCCLUDED_BY_ACTOR — '{_oa}' stands between camera and subject '{_subj_g}' (u={_us:.2f})! "
                                                f"FIX: shift cam azimuth={round(_az0 + 30):.0f} or move '{_oa}' >= 0.8m clear of the sightline."
                                            )
                                            break

                # Record boom destruction state for next shot's persistent-crater check
                _boom_cells = [c for b in _booms_g if not b.get("water") for c in (b.get("cells") or []) if isinstance(c, list)]
                if _boom_cells or (
                    _booms_g and not all(b.get("water") for b in _booms_g)
                    and _DESTRUCT_VERB_RE.search(_clow_g) and _BUILDING_NOUN_RE.search(_clow_g)
                ):
                    _prev_shot_boom_destruct = (_sid_g, _s_set_g, _boom_cells or ["narrated_building"])
                else:
                    _prev_shot_boom_destruct = None

                # Record end positions for next shot + loop check
                for _aid_g, (_pts_g, _, _, _, _) in _winfo.items():
                    if _pts_g:
                        _prev_e[_aid_g] = list(_pts_g[-1])
                        _prev_set_of[_aid_g] = _s_set_g
                _held_map = {str(pr.get("heldBy")): str(pr.get("item")) for pr in (_raw_g.get("props") or []) if isinstance(pr, dict) and pr.get("heldBy") and pr.get("item")}
                for _hk, _hv in (_raw_g.get("held") or {}).items():
                    if isinstance(_hv, list) and _hv and isinstance(_hv[-1], dict) and _hv[-1].get("item"):
                        _held_map[str(_hk)] = str(_hv[-1]["item"])
                if _first_info is None:
                    _subj0 = _cam_g.get("subject")
                    _lead0 = str(_subj0).replace("two:", "").replace("group:", "").split(",")[0].strip() if isinstance(_subj0, str) else next(iter(_winfo), "")
                    _first_info = {
                        "sid": _sid_g, "set": _s_set_g, "lead": _lead0,
                        "pos": list(_winfo[_lead0][0][0]) if _lead0 in _winfo and _winfo[_lead0][0] else None,
                        "item": _held_map.get(_lead0),
                        "shot": str(_cam_g.get("shot") or ""),
                        "az": float(_cam_g.get("azimuth") or 0.0),
                    }
                _leadL = _first_info["lead"]
                _last_info = {
                    "sid": _sid_g, "set": _s_set_g, "lead": _leadL,
                    "pos": list(_winfo[_leadL][0][-1]) if _leadL in _winfo and _winfo[_leadL][0] else None,
                    "item": _held_map.get(_leadL),
                    "shot": str(_cam_g.get("shot") or ""),
                    "az": float(_cam_g.get("azimuthTo") if isinstance(_cam_g.get("azimuthTo"), (int, float)) else (_cam_g.get("azimuth") or 0.0)),
                }

            # 7) LOOP_VISUAL_MISMATCH — looping narration MUST loop visually!
            if _first_info and _last_info and len(_ordered_ak) >= 4:
                _last_cue = cues.get(_last_info["sid"], "")
                _is_loop = bool(proj_cfg.get("loop")) or bool(
                    re.search(r"(?:and\s+that'?s(?:\s+how|\s+why|\s*\.{3}|\s*…)|that'?s\s+(?:how|why))", _last_cue, re.I)
                )
                if _is_loop:
                    if _last_info["set"] != _first_info["set"]:
                        fail(
                            f"LOOP_VISUAL_MISMATCH: final narration loops (\"{_last_cue}\"), but last shot '{_last_info['sid']}' uses set '{_last_info['set']}' "
                            f"while shot '{_first_info['sid']}' opens on '{_first_info['set']}'! "
                            f"FIX: set shot '{_last_info['sid']}' set='{_first_info['set']}' with matching framing, held item, and hero position."
                        )
                    elif _first_info["pos"] and _last_info["pos"]:
                        _ldist = math.hypot(_last_info["pos"][0] - _first_info["pos"][0], _last_info["pos"][2] - _first_info["pos"][2])
                        if _ldist > 1.5:
                            fail(
                                f"LOOP_VISUAL_MISMATCH: hero '{_first_info['lead']}' ends shot '{_last_info['sid']}' at {[round(v, 2) for v in _last_info['pos']]} "
                                f"but starts shot '{_first_info['sid']}' at {[round(v, 2) for v in _first_info['pos']]} ({_ldist:.1f}m jump on loop!). "
                                f"FIX: return '{_first_info['lead']}' to within <=1.5m of {[round(v, 2) for v in _first_info['pos']]} on shot '{_last_info['sid']}'."
                            )
                    if _first_info["item"] and _last_info["item"] != _first_info["item"]:
                        fail(
                            f"LOOP_VISUAL_MISMATCH: hero '{_first_info['lead']}' opens shot '{_first_info['sid']}' holding '{_first_info['item']}' "
                            f"but ends shot '{_last_info['sid']}' holding '{_last_info['item']}'! "
                            f"FIX: equip '{_first_info['item']}' on '{_first_info['lead']}' in shot '{_last_info['sid']}' to match Shot '{_first_info['sid']}'."
                        )
                    if _first_info["shot"] and _last_info["shot"] and _last_info["shot"] != _first_info["shot"]:
                        fail(
                            f"LOOP_VISUAL_MISMATCH: final shot '{_last_info['sid']}' uses cam shot='{_last_info['shot']}' "
                            f"while opening shot '{_first_info['sid']}' uses shot='{_first_info['shot']}'! "
                            f"FIX: set cam shot='{_first_info['shot']}' on shot '{_last_info['sid']}' for a seamless visual loop."
                        )
                    if _angle_diff_deg(_last_info["az"], _first_info["az"]) > 28.0:
                        fail(
                            f"LOOP_VISUAL_MISMATCH: final shot '{_last_info['sid']}' camera azimuth={_last_info['az']:.0f}° "
                            f"jumps >28° from Shot '{_first_info['sid']}' opening azimuth={_first_info['az']:.0f}°! "
                            f"FIX: set azimuthTo={_first_info['az']:.0f} on shot '{_last_info['sid']}' to match Shot '{_first_info['sid']}'."
                        )

    if staged_dir_p.is_file() and not pre_stage:
        dd = json.loads(staged_dir_p.read_text(encoding="utf-8"))
        ak_p = proj / "anim" / "autokey.json"
        ak_shots = (json.loads(ak_p.read_text(encoding="utf-8")).get("shots") or {}) if ak_p.is_file() else {}
        staged_solids_cache: dict[str, set[tuple[int, int, int]]] = {}

        def _staged_solids(shot_id: str) -> set[tuple[int, int, int]]:
            key_set = str((ak_shots.get(shot_id) or {}).get("set") or proj_cfg.get("defaultSet") or "")
            cand_paths = [
                ROOT / "public" / "mc-preview" / slug / f"a{shot_id}" / "world.json",
                ROOT / "public" / "mc-preview" / slug / key_set / "world.json",
            ]
            wp = next((p for p in cand_paths if p.is_file()), None)
            if not wp:
                return set()
            ckey = str(wp)
            if ckey not in staged_solids_cache:
                sol: set[tuple[int, int, int]] = set()
                try:
                    wdata = json.loads(wp.read_text(encoding="utf-8"))
                    for blk in wdata.get("blocks") or []:
                        if blk.get("shape") != "cube" or blk.get("layer") != "opaque":
                            continue
                        pos_arr = blk.get("positions") or []
                        for _i in range(0, len(pos_arr) - 2, 3):
                            sol.add((int(pos_arr[_i]), int(pos_arr[_i + 1]), int(pos_arr[_i + 2])))
                except Exception:
                    pass
                staged_solids_cache[ckey] = sol
            return staged_solids_cache[ckey]

        ordered_staged = sorted((dd.get("shots") or {}).items(), key=lambda kv: _shot_sort_key(kv[0]))
        staged_first_sid = ordered_staged[0][0] if ordered_staged else None
        staged_rear_shots: list[str] = []
        proj_aspect = (16.0 / 9.0) if str(proj_cfg.get("topic") or "") in ("story-time", "simulation") else (9.0 / 16.0)
        for sid, dspec in ordered_staged:
            _validate_fx_dict(f"staged/{sid}", dspec, None, set_ids, set(), cues.get(sid, ""), fail, warn)
            # Ensure timed FX pairs resolved cleanly to numeric frames (no leftover '@word' strings)
            for fx_name in ("eyelids", "fadeBlack"):
                for pair in dspec.get(fx_name) or []:
                    if isinstance(pair, list) and pair and isinstance(pair[0], str) and pair[0].startswith("@"):
                        fail(f"staged/{sid}: unresolved keyframe '{pair[0]}' in {fx_name}")
            for tint_key in ("mudTints", "makeupTints"):
                for actor_id, pairs in (dspec.get(tint_key) or {}).items():
                    for pair in pairs or []:
                        if isinstance(pair, list) and pair and isinstance(pair[0], str) and pair[0].startswith("@"):
                            fail(f"staged/{sid}: unresolved keyframe '{pair[0]}' in {tint_key}['{actor_id}']")
            # Catch camera-inside-actor collisions, back-to-camera facing errors, empty frames & cut-off subjects
            cam_keys = dspec.get("cam") or []
            cast_p = proj / "anim" / "cast" / f"a{sid}.voxel.json"
            ak_spec = ak_shots.get(sid) or {}
            if is_v3 and cam_keys:
                _st_waves = dspec.get("waves")
                if _st_waves is None:
                    _st_waves = (ak_spec.get("raw") or {}).get("waves") or []
                for _werr in _wave_pop_offscreen_errors(sid, _st_waves, cam_keys, proj_aspect, shot_bounds, word_frames):
                    enforce_v3(_werr)
            ak_cam = ak_spec.get("cam") or {}
            ak_shot = str(ak_cam.get("shot") or "")
            ak_subj = ak_cam.get("subject")
            subj_fid = ak_subj[5:] if isinstance(ak_subj, str) and ak_subj.startswith("face:") else (ak_subj if isinstance(ak_subj, str) and not ak_subj.startswith(("two:", "group:")) else None)
            if subj_fid:
                tracked_ids = [subj_fid]
            elif isinstance(ak_subj, str) and ak_subj.startswith(("two:", "group:")):
                tracked_ids = [x.strip() for x in ak_subj.split(":", 1)[1].split(",") if x.strip()]
            elif isinstance(ak_subj, dict) and isinstance(ak_subj.get("targets"), list):
                tracked_ids = [str(x) for x in ak_subj["targets"] if isinstance(x, str)]
            else:
                _spkv = ak_spec.get("speak")
                tracked_ids = [str(x) for x in _spkv if x] if isinstance(_spkv, list) else ([str(_spkv)] if isinstance(_spkv, str) and _spkv else [])
            tracked_set = set(tracked_ids)
            ents: list[dict] = []
            if cam_keys and cast_p.is_file():
                cdata = json.loads(cast_p.read_text(encoding="utf-8"))
                ents = [e for k in ("mobs", "characters") for e in (cdata.get(k) or []) if isinstance(e, dict)]
                if is_v3 and not tracked_ids and ents:
                    tracked_ids = [str(e.get("id")) for e in ents if not e.get("hidden") and e.get("id")][:2]
                    tracked_set = set(tracked_ids)
                d_actors = dspec.get("actors") or {}
                _dm_raw = dspec.get("mobs") or {}
                d_mob_keys = (
                    _dm_raw if isinstance(_dm_raw, dict)
                    else {str(m["id"]): (m.get("keys") or []) for m in _dm_raw if isinstance(m, dict) and m.get("id")}
                )
                d_tags = [str(t) for t in (dspec.get("tags") or [])]
                hit_by_actor: dict[str, list[tuple[int, float]]] = {}
                back_by_actor: dict[str, list[int]] = {}
                subj_off_counts: dict[str, int] = {tid: 0 for tid in tracked_ids}
                total_kfs = 0
                zero_vis_kfs = 0
                max_cam_f = max((int(ck.get("f", 0)) for ck in cam_keys), default=0)

                def _actor_in_exit(actor_id: str, frame: int) -> bool:
                    for tg in d_tags:
                        if tg == "exit" or tg == f"exit:{actor_id}":
                            return True
                        if tg.startswith(f"exit:{actor_id}@"):
                            rng = tg.split("@", 1)[1]
                            if "-" in rng:
                                lo_s, hi_s = rng.split("-", 1)
                                lo = max_cam_f if lo_s == "end" else (int(lo_s) if lo_s.isdigit() else 0)
                                hi = max_cam_f if hi_s == "end" else (int(hi_s) if hi_s.isdigit() else max_cam_f)
                                if lo <= frame <= hi:
                                    return True
                            else:
                                return True
                    return False

                for ck in cam_keys:
                    cpos, clook, cf = ck.get("pos"), ck.get("look"), int(ck.get("f", 0))
                    if not _is_v3(cpos):
                        continue
                    cfov = ck.get("fov", 48)
                    total_kfs += 1
                    any_vis_here = False
                    for ent in ents:
                        aid = str(ent.get("id") or "")
                        if ent.get("hidden"):
                            continue
                        dkeys = d_mob_keys.get(aid) or (d_actors.get(aid) or {}).get("keys") or ent.get("keys") or []
                        if any(isinstance(k, dict) and k.get("hidden") and int(k.get("f", 0)) <= cf for k in dkeys):
                            continue
                        if not is_v3 and any(t.startswith(f"exit:{aid}@") for t in d_tags):
                            continue
                        in_exit_now = _actor_in_exit(aid, cf)
                        apos = ent.get("at") or ent.get("pos")
                        afacing = ent.get("facing", 0.0)
                        alook = (d_actors.get(aid) or {}).get("look")
                        if dkeys:
                            kprev, knext = dkeys[0], dkeys[-1]
                            for kp in dkeys:
                                if int(kp.get("f", 0)) <= cf:
                                    kprev = kp
                                if int(kp.get("f", 0)) >= cf:
                                    knext = kp
                                    break
                            p0 = kprev.get("at") or apos
                            p1 = knext.get("at") or p0
                            f0_k, f1_k = int(kprev.get("f", 0)), int(knext.get("f", 0))
                            if _is_v3(p0) and _is_v3(p1):
                                frac = (cf - f0_k) / max(1, f1_k - f0_k) if f1_k > f0_k else 0.0
                                apos = [p0[j] + (p1[j] - p0[j]) * max(0.0, min(1.0, frac)) for j in range(3)]
                            afacing = kprev.get("facing", afacing)
                        if not _is_v3(apos):
                            continue
                        dist_xz = ((cpos[0] - apos[0]) ** 2 + (cpos[2] - apos[2]) ** 2) ** 0.5
                        rad = 0.65 if "golem" in aid else 0.36
                        ht = 2.6 if "golem" in aid else (0.95 if ent.get("baby") else 1.75)
                        if is_v3 and _is_v3(clook):
                            if _in_cam_frustum(cpos, clook, cfov, [apos[0], apos[1] + ht * 0.55, apos[2]], margin=1.02, aspect=proj_aspect):
                                any_vis_here = True
                            if aid in subj_off_counts and not in_exit_now:
                                if not _in_cam_frustum(cpos, clook, cfov, [apos[0], apos[1] + ht * 0.65, apos[2]], margin=0.92, aspect=proj_aspect):
                                    subj_off_counts[aid] += 1
                        if not in_exit_now and dist_xz < rad and 0.0 <= (cpos[1] - apos[1]) <= ht:
                            hit_by_actor.setdefault(aid, []).append((cf, dist_xz))
                        _check_back_actor = (aid in tracked_set) if is_v3 else (aid == subj_fid and not _is_v3(alook))
                        if (_check_back_actor and not in_exit_now and dist_xz > 0.75 and ak_shot not in (_REAR_SHOT_PRESETS | {"pov"})
                                and not dspec.get("reveal") and alook != "cam"):
                            try:
                                import math as _m
                                import common_sense as _cs_bt
                                if not _cs_bt._actor_faces_in_scene_prop(
                                    ak_spec, aid, (ak_spec.get("figs") or {}).get(aid) or {},
                                    pos_override=apos, facing_override=float(afacing),
                                ):
                                    fwd_x = -_m.sin(_m.radians(float(afacing)))
                                    fwd_z = _m.cos(_m.radians(float(afacing)))
                                    vx, vz = (cpos[0] - apos[0]) / dist_xz, (cpos[2] - apos[2]) / dist_xz
                                    if (fwd_x * vx + fwd_z * vz) < (-0.50 if is_v3 else -0.45):
                                        back_by_actor.setdefault(aid, []).append(cf)
                            except Exception:
                                pass
                    if is_v3 and _is_v3(clook) and not any_vis_here:
                        zero_vis_kfs += 1
                _is_pov = bool(dspec.get("pov"))
                if not _is_pov:
                    for aid, hits in hit_by_actor.items():
                        f0, d0 = min(hits, key=lambda x: x[1])
                        msg = f"staged/{sid} f={f0}: camera inside '{aid}' ({len(hits)} keyframes, min dist={d0:.2f}m) — adjust azimuth/cam so lens stays clear!"
                        (fail if len(hits) >= 5 else warn)(msg)
                _shot_has_back = ak_shot in _REAR_SHOT_PRESETS
                for aid, bfs in back_by_actor.items():
                    if _is_pov or f"ignore:{aid}" in d_tags:
                        continue
                    _min_back = max(2, int(len(cam_keys) * (0.50 if is_v3 else 0.60)))
                    if len(bfs) >= _min_back:
                        _shot_has_back = True
                        if sid == staged_first_sid and "allow_rear_hook" not in d_tags:
                            enforce_v3(
                                f"staged/{sid}: HOOK_BACK_TO_CAMERA — Shot 01 opens facing '{aid}'s back ({len(bfs)}/{len(cam_keys)} frames)! "
                                "Rotate facing toward camera (+Z) or switch azimuth so viewers see the face in 0-3s."
                            )
                        msg = f"staged/{sid}: '{aid}' faces away from camera across {len(bfs)}/{len(cam_keys)} frames (BACK_TO_CAMERA) — rotate facing/azimuth or use over_shoulder/follow_rear!"
                        _turn_words = ("turned around", "walked away", "walked off", "turned his back", "turned her back", "turned my back", "behind him", "behind her", "behind me") if is_v3 else ("back", "away", "walked off", "left", "behind")
                        (enforce if not any(w in cues.get(sid, "").lower() for w in _turn_words) else warn)(msg)
                if _shot_has_back:
                    staged_rear_shots.append(sid)
                _has_fs_media = any(isinstance(m, dict) and m.get("layout") == "fullscreen" for m in ((ak_spec.get("raw") or {}).get("media") or []))
                if is_v3 and not _is_pov and total_kfs >= 2 and ents and not ak_spec.get("placeholder") and not _has_fs_media and not any(t in ("empty_beat", "block_ecu", "exit") for t in d_tags):
                    if zero_vis_kfs >= max(2, int(total_kfs * 0.55)):
                        enforce_v3(
                            f"staged/{sid}: EMPTY_FRAME — 0 characters inside camera frustum across {zero_vis_kfs}/{total_kfs} keyframes (empty wall/grass)! "
                            "Aim camera/subject toward active characters."
                        )
                    else:
                        for tid, off_cnt in subj_off_counts.items():
                            if f"ignore:{tid}" in d_tags:
                                continue
                            if any(e.get("id") == tid and not e.get("hidden") for e in ents) and off_cnt >= max(2, int(total_kfs * 0.45)):
                                enforce_v3(
                                    f"staged/{sid}: SUBJECT_CUTOFF — target '{tid}' falls outside safe frustum across {off_cnt}/{total_kfs} keyframes! "
                                    "Widen shot size ('wide'/'three_quarter') or center subject."
                                )

            # Geometric lens guards on staged sets: CAM_SOLID & CAM_RAY_BLOCKED
            solids = _staged_solids(sid) if cam_keys else set()
            if solids:
                import math as _m2
                cam_solid_hits: list[int] = []
                cam_ray_hits: list[int] = []
                for ck in cam_keys:
                    cpos, clook, cf = ck.get("pos"), ck.get("look"), int(ck.get("f", 0))
                    if not _is_v3(cpos):
                        continue
                    cell = (_m2.floor(cpos[0]), _m2.floor(cpos[1]), _m2.floor(cpos[2]))
                    if cell in solids:
                        cam_solid_hits.append(cf)
                    if _is_v3(clook):
                        # Measure ray length up to the subject (don't overshoot through back walls behind indoor subjects!)
                        ray_dx, ray_dy, ray_dz = clook[0] - cpos[0], clook[1] - cpos[1], clook[2] - cpos[2]
                        ray_len = (ray_dx * ray_dx + ray_dy * ray_dy + ray_dz * ray_dz) ** 0.5
                        subj_cap = ray_len
                        if isinstance(ak_subj, dict) and _is_v3(ak_subj.get("at")):
                            sat = ak_subj["at"]
                            subj_cap = min(subj_cap, ((sat[0] - cpos[0]) ** 2 + (sat[1] - cpos[1]) ** 2 + (sat[2] - cpos[2]) ** 2) ** 0.5)
                        else:
                            cap_ids: list[str] = []
                            if subj_fid:
                                cap_ids = [subj_fid]
                            elif isinstance(ak_subj, str) and ak_subj.startswith(("two:", "group:")):
                                cap_ids = [x.strip() for x in ak_subj.split(":", 1)[1].split(",") if x.strip()]
                            elif isinstance(ak_subj, dict) and isinstance(ak_subj.get("targets"), list):
                                cap_ids = [x for x in ak_subj["targets"] if isinstance(x, str)]
                            for _cid in cap_ids:
                                _s_ent = next((e for e in ents if e.get("id") == _cid), None)
                                _sat = (_s_ent or {}).get("at") or (_s_ent or {}).get("pos")
                                if _is_v3(_sat):
                                    subj_cap = min(subj_cap, ((_sat[0] - cpos[0]) ** 2 + (_sat[1] + 0.7 - cpos[1]) ** 2 + (_sat[2] - cpos[2]) ** 2) ** 0.5)
                        max_t = max(0.0, (subj_cap - 0.55) / max(1e-6, ray_len))
                        for frac in (0.12 * max_t, 0.25 * max_t, 0.42 * max_t, 0.62 * max_t, 0.82 * max_t):
                            if frac <= 0.04:
                                continue
                            px = cpos[0] + ray_dx * frac
                            py = cpos[1] + ray_dy * frac
                            pz = cpos[2] + ray_dz * frac
                            if py < 0.0:
                                continue
                            if (_m2.floor(px), _m2.floor(py), _m2.floor(pz)) in solids:
                                cam_ray_hits.append(cf)
                                break
                if len(cam_solid_hits) >= 2:
                    enforce(f"staged/{sid}: CAM_SOLID camera inside opaque block across {len(cam_solid_hits)} keyframes (first f={cam_solid_hits[0]}) — pull camera clear of walls/props!")
                elif len(cam_ray_hits) >= (max(2, int(len(cam_keys) * 0.25)) if is_v3 else max(4, int(len(cam_keys) * 0.45))):
                    enforce(f"staged/{sid}: CAM_RAY_BLOCKED solid block obstructs line-of-sight across {len(cam_ray_hits)}/{len(cam_keys)} frames — move camera azimuth/height clear of blocks!")

            # Intra-shot keyframe teleport guard (resolved numeric frames) & Narrated prop frustum check
            d_actors = dspec.get("actors") or {}
            ak_acts = ak_spec.get("acts") or {}
            for aid, ad in d_actors.items():
                dkeys = ad.get("keys") or []
                has_poof = any(isinstance(a, dict) and a.get("kind") == "poof" for a in (ak_acts.get(aid) or []))
                for ki in range(len(dkeys) - 1):
                    k0, k1 = dkeys[ki], dkeys[ki + 1]
                    if not isinstance(k0, dict) or not isinstance(k1, dict):
                        continue
                    if k0.get("hidden") or k1.get("hidden"):
                        continue
                    p0, p1 = k0.get("at"), k1.get("at")
                    df = int(k1.get("f", 0)) - int(k0.get("f", 0))
                    if 0 <= df <= 3 and _is_v3(p0) and _is_v3(p1):
                        d3 = ((float(p1[0]) - float(p0[0])) ** 2 + (float(p1[1]) - float(p0[1])) ** 2 + (float(p1[2]) - float(p0[2])) ** 2) ** 0.5
                        if d3 > 1.0 and not has_poof:
                            fail(f"staged/{sid}: KEY_TELEPORT — '{aid}' jumps {d3:.1f}m in {df} frame(s) ({p0} -> {p1}) without a cut!")

            if cam_keys and sid in cues:
                cue_l = cues[sid].lower()
                mid_ck = [cam_keys[i] for i in range(len(cam_keys) // 4, max(len(cam_keys) // 4 + 1, (3 * len(cam_keys)) // 4))]
                for pr in (ak_spec.get("props") or []):
                    if not isinstance(pr, dict) or pr.get("heldBy"):
                        continue
                    it = str(pr.get("item") or ("chest" if pr.get("chest") else "")).lower()
                    nouns = _PROP_NOUNS.get(it, (it,) if it else ())
                    if not nouns or not any(re.search(rf"\b{re.escape(n)}\b", cue_l) for n in nouns):
                        continue
                    pat = pr.get("at")
                    if isinstance(pr.get("keys"), list) and pr["keys"] and _is_v3(pr["keys"][len(pr["keys"]) // 2].get("at")):
                        pat = pr["keys"][len(pr["keys"]) // 2]["at"]
                    if not _is_v3(pat):
                        continue
                    seen_prop = any(
                        _is_v3(ck.get("pos")) and _is_v3(ck.get("look"))
                        and _in_cam_frustum(ck["pos"], ck["look"], ck.get("fov", 48), pat, aspect=proj_aspect)
                        for ck in mid_ck
                    )
                    if not seen_prop:
                        enforce(
                            f"staged/{sid}: PROP_OFFSCREEN — narrated prop '{pr.get('id')}' ({it}) at {pat} is completely outside camera view! "
                            "Adjust subject/azimuth so the narrated prop actually appears in frame."
                        )
                if is_v3:
                    for it_d in ((ak_spec.get("raw") or {}).get("items") or []):
                        if not isinstance(it_d, dict):
                            continue
                        it_n = str(it_d.get("item") or "").lower()
                        nouns = _PROP_NOUNS.get(it_n, (it_n,) if it_n else ())
                        if not nouns or not any(re.search(rf"\b{re.escape(n)}\b", cue_l) for n in nouns):
                            continue
                        iat = it_d.get("land") or it_d.get("from")
                        if not _is_v3(iat):
                            continue
                        if not any(_is_v3(ck.get("pos")) and _is_v3(ck.get("look")) and _in_cam_frustum(ck["pos"], ck["look"], ck.get("fov", 48), iat, aspect=proj_aspect) for ck in mid_ck):
                            enforce_v3(
                                f"staged/{sid}: PROP_OFFSCREEN — narrated raw.items '{it_n}' at {iat} is completely outside camera view!"
                            )
                    if re.search(r"\b(?:stray\s+dogs?|dogs?|pupp(?:y|ies)|wol(?:f|ves))\b", cue_l) and not NEGATION_LOOKBACK_RE.search(cue_l[:re.search(r"\b(?:stray\s+dogs?|dogs?|pupp(?:y|ies)|wol(?:f|ves))\b", cue_l).start()]):
                        wolf_ents = [e for e in ents if str(e.get("mob") or "") == "wolf" and not e.get("hidden") and _is_v3(e.get("at") or e.get("pos"))]
                        if wolf_ents and not any(
                            _is_v3(ck.get("pos")) and _is_v3(ck.get("look")) and _in_cam_frustum(ck["pos"], ck["look"], ck.get("fov", 48), (we.get("at") or we.get("pos")), aspect=proj_aspect)
                            for we in wolf_ents for ck in mid_ck
                        ):
                            enforce_v3(f"staged/{sid}: PROP_OFFSCREEN — narrated dog/wolf is placed completely outside camera view!")

            if cam_keys and ak_spec.get("speak") and sid in cues and dc.quotes_are_spoken(cues[sid]) and len(ents) >= 2:
                if ak_shot not in {"face_closeup", "reaction_closeup", "ecu_eye", "closeup"}:
                    spk_raw = ak_spec["speak"]
                    spks = set(spk_raw) if isinstance(spk_raw, list) else {str(spk_raw)}
                    mid_ck = [cam_keys[i] for i in range(len(cam_keys) // 4, max(len(cam_keys) // 4 + 1, (3 * len(cam_keys)) // 4))]
                    partner_seen = False
                    for ent in ents:
                        eid = str(ent.get("id") or "")
                        if not eid or eid in spks or ent.get("hidden"):
                            continue
                        epos = ent.get("at") or ent.get("pos")
                        if _is_v3(epos) and any(
                            _is_v3(ck.get("pos")) and _is_v3(ck.get("look"))
                            and _in_cam_frustum(ck["pos"], ck["look"], ck.get("fov", 48), [epos[0], epos[1] + 0.9, epos[2]], margin=1.15, aspect=proj_aspect)
                            for ck in mid_ck
                        ):
                            partner_seen = True
                            break
                    if not partner_seen and any(str(e.get("id") or "") in spks for e in ents):
                        enforce(
                            f"staged/{sid}: DIALOGUE_PARTNER_OFFSCREEN — '{sorted(spks)}' speaks quoted dialogue while every partner is off-screen! "
                            "Use two_shot / over_shoulder framing both speakers or a quick closeup."
                        )

        if len(ordered_staged) >= 8 and len(staged_rear_shots) > max(2, int(len(ordered_staged) * 0.22)):
            enforce_v3(
                f"staged BACK_SHOT_SPAM — {len(staged_rear_shots)}/{len(ordered_staged)} staged shots ({staged_rear_shots}) look at characters' backs! "
                "Cut more frontal three_quarter, two_shot, low_angle, hero angles."
            )

    _rg_fails, _rg_warns = reference_gate.check_reference_compliance(
        proj,
        strict_flag=strict_flag,
        fw_ver=fw_ver,
        cues=cues,
        ak=_ak_pre,
    )
    fails.extend(_rg_fails)
    warns.extend(_rg_warns)

    return fails, warns


def _find_at_words(obj) -> list[str]:
    out: list[str] = []
    if isinstance(obj, str) and obj.startswith("@") and len(obj) > 1 and not re.fullmatch(r"@\d+(-\w+)?", obj):
        out.append(obj[1:])
    elif isinstance(obj, list):
        for v in obj:
            out.extend(_find_at_words(v))
    elif isinstance(obj, dict):
        for v in obj.values():
            out.extend(_find_at_words(v))
    return out


def _validate_fx_dict(sid: str, raw: dict, actors: set[str] | None, set_ids: set[str],
                      sitting: set[str], cue_text: str, fail, warn) -> None:
    # Cracks MUST be vertical wall face + from (NEVER box!)
    for idx, cr in enumerate(raw.get("cracks") or []):
        if not isinstance(cr, dict):
            fail(f"shot {sid}: cracks[{idx}] must be dict")
            continue
        if "box" in cr or cr.get("face") not in WALL_FACES or not _is_v3(cr.get("from")):
            fail(
                f"shot {sid}: cracks[{idx}] invalid ({cr}). 'cracks' ONLY works on vertical wall faces "
                f"(face in {sorted(WALL_FACES)} + from=[x,y,z]) and crashes Crack.tsx if given 'box'! "
                "Use 'blockfx' + 'outlines' (or ShotBuilder.floor_crack) for ground fissures."
            )

    for idx, bf in enumerate(raw.get("blockfx") or []):
        if not isinstance(bf, dict) or not (_is_v3(bf.get("at")) or (_is_v3(bf.get("from")) and _is_v3(bf.get("to")))):
            fail(f"shot {sid}: blockfx[{idx}] requires 'at' V3 OR both 'from' and 'to' V3")

    for idx, ol in enumerate(raw.get("outlines") or []):
        if not isinstance(ol, dict) or not (_is_v3(ol.get("from")) and _is_v3(ol.get("to"))):
            fail(f"shot {sid}: outlines[{idx}] requires 'from' V3 and 'to' V3")

    for idx, wv in enumerate(raw.get("waves") or []):
        if not isinstance(wv, dict) or not wv.get("cells"):
            fail(f"shot {sid}: waves[{idx}] requires non-empty 'cells'")
            continue
        for side in ("from", "to"):
            src = wv.get(side)
            if src and src not in ("base", "air") and set_ids and src not in set_ids:
                fail(f"shot {sid}: waves[{idx}].{side}='{src}' not in sets/ ({sorted(set_ids)})")

    for idx, dr in enumerate(raw.get("doors") or []):
        if not isinstance(dr, dict) or not _is_v3(dr.get("at")) or dr.get("hinge") not in WALL_FACES:
            fail(f"shot {sid}: doors[{idx}] requires 'at' V3 and 'hinge' in {sorted(WALL_FACES)}")

    for idx, tx in enumerate(raw.get("texts") or []):
        if not isinstance(tx, dict) or not _is_v3(tx.get("at")) or tx.get("face") not in WALL_FACES or not str(tx.get("text") or "").strip():
            fail(f"shot {sid}: texts[{idx}] requires 'at' V3, non-empty 'text', and 'face' in {sorted(WALL_FACES)}")

    for idx, it in enumerate(raw.get("items") or []):
        if not isinstance(it, dict) or (not it.get("item") and not it.get("mob")) or not _is_v3(it.get("land")):
            fail(f"shot {sid}: items[{idx}] requires 'item' and 'land' V3")

    for idx, sf in enumerate(raw.get("soulFlames") or []):
        act_id = sf.get("actor")
        if act_id and actors is not None and act_id not in actors:
            fail(f"shot {sid}: soulFlames[{idx}].actor='{act_id}' not in cast/figs")
        if act_id in sitting and sf.get("glow", [[0, 1]]) != [[0, 0.0]]:
            off = sf.get("offset")
            if off is None or off[1] > 0.95:
                warn(f"shot {sid}: sitting actor '{act_id}' has SoulFlame without low offset [0, 0.68, 0.24] — may cover face")

    for idx, wc in enumerate(raw.get("wallClocks") or []):
        if not isinstance(wc, dict) or not _is_v3(wc.get("at")) or "hour" not in wc or "minute" not in wc:
            fail(f"shot {sid}: wallClocks[{idx}] requires 'at', 'hour', and 'minute'")

    for idx, b in enumerate(raw.get("bursts") or []):
        cols = b.get("colors") if isinstance(b, dict) else None
        if not isinstance(b, dict) or not _is_v3(b.get("at")) or "f" not in b or not isinstance(cols, list) or not cols:
            fail(f"shot {sid}: bursts[{idx}] requires 'f', 'at' V3, and non-empty 'colors' list (NOT 'color'/'count')")

    for idx, fi in enumerate(raw.get("fires") or []):
        cells = fi.get("cells") if isinstance(fi, dict) else None
        if (
            not isinstance(fi, dict)
            or not isinstance(cells, list)
            or not cells
            or not all(isinstance(c, (list, tuple)) and len(c) in (3, 4) for c in cells)
        ):
            fail(
                f"shot {sid}: fires[{idx}] requires non-empty 'cells' list of [x,y,z] or [x,y,z,f] "
                "(NEVER 'at'/'f'/'len' — Fire.tsx crashes on missing cells! Use 'cells', 'f0', 'f1', 'life')"
            )

    for idx, gl in enumerate(raw.get("glints") or []):
        if not isinstance(gl, dict) or not gl.get("actor") or "f" not in gl:
            fail(f"shot {sid}: glints[{idx}] requires 'actor' and 'f'")
        elif actors is not None and gl.get("actor") not in actors:
            fail(f"shot {sid}: glints[{idx}].actor='{gl.get('actor')}' not in cast/figs")

    sl = raw.get("speedlines")
    if sl is not None:
        if not isinstance(sl, dict) or not isinstance(sl.get("keys"), list) or not sl["keys"]:
            fail(f"shot {sid}: speedlines requires non-empty 'keys' [[f, amt], ...]")
        elif sl.get("dir") is not None and sl.get("dir") not in ("up", "down", "radial"):
            fail(f"shot {sid}: speedlines.dir='{sl.get('dir')}' invalid (must be 'up', 'down', or 'radial')")

    if "whip" in raw and raw["whip"] is not None:
        _wh = raw["whip"]
        if not isinstance(_wh, list):
            fail(f"shot {sid}: INVALID_WHIP_SPEC — raw.whip must be a list of {{f, dir: 'h'|'v', len}} dicts, got {type(_wh).__name__}")
        else:
            for _wi_idx, _wi in enumerate(_wh):
                _wf = _wi.get("f") if isinstance(_wi, dict) else None
                _wf_ok = (
                    (isinstance(_wf, (int, float)) and not isinstance(_wf, bool) and math.isfinite(float(_wf)))
                    or (isinstance(_wf, str) and bool(re.fullmatch(r"@[\w'\-.#+]+|(?:mid|end)(?:[+-]\d+)?", _wf.strip())))
                )
                if (
                    not isinstance(_wi, dict)
                    or str(_wi.get("dir", "h")) not in ("h", "v")
                    or not _wf_ok
                    or ("len" in _wi and (not isinstance(_wi["len"], (int, float)) or isinstance(_wi["len"], bool) or float(_wi["len"]) <= 0))
                    or ("amt" in _wi and (not isinstance(_wi["amt"], (int, float)) or isinstance(_wi["amt"], bool) or not math.isfinite(float(_wi["amt"]))))
                ):
                    fail(f"shot {sid}: INVALID_WHIP_SPEC — raw.whip[{_wi_idx}] invalid ({_wi!r})")

    for idx, bl in enumerate(raw.get("bells") or []):
        if not isinstance(bl, dict) or not _is_v3(bl.get("at")):
            fail(f"shot {sid}: bells[{idx}] requires 'at' V3")
        elif "rings" in bl and not isinstance(bl.get("rings"), list):
            fail(f"shot {sid}: bells[{idx}].rings MUST be a frame-number list (e.g. [8, 22, 36]), not {type(bl.get('rings')).__name__}")

    for _err in dc.validate_fx_props(raw):
        fail(f"shot {sid}: {_err}")
    for _err in dc.validate_block_props(raw):
        fail(f"shot {sid}: {_err}")
    for _actor, _seq in (raw.get("held") or {}).items():
        if not isinstance(_seq, list):
            continue
        for _idx_h, _he in enumerate(_seq):
            if not isinstance(_he, dict):
                continue
            _it_h = str(_he.get("item") or "")
            if _it_h.startswith("fx:"):
                _fx_name = _it_h[3:]
                if _fx_name not in dc.FX_HELD_ITEMS:
                    fail(f"shot {sid}: held['{_actor}'][{_idx_h}] fx item '{_it_h}' is not a renderer fx item (valid: {sorted(dc.FX_HELD_ITEMS)})")

    atmo = raw.get("atmo")
    if isinstance(atmo, dict):
        bad_keys = [k for k in atmo if k not in ("groundY", "density", "falloff", "under", "color", "glow")]
        if bad_keys:
            fail(f"shot {sid}: atmo has unsupported keys {bad_keys} (use groundY, density, falloff, under, color, glow)")


def resolve_targets(arg: str | None) -> list[Path]:
    projs = ROOT / "projects"
    if not arg:
        return sorted(
            p for p in projs.iterdir()
            if p.is_dir() and ((p / "narration.md").is_file() or (p / "sets").is_dir() or (p / "anim" / "project.json").is_file())
        )
    if (projs / arg).is_dir():
        return [projs / arg]
    for pjson in sorted(projs.glob("*/anim/project.json")):
        cfg = json.loads(pjson.read_text(encoding="utf-8"))
        if arg in (cfg.get("comp"), cfg.get("comp60"), cfg.get("slug")):
            return [pjson.parent.parent]
    raise SystemExit(f"Unknown project/composition: {arg}")


def main() -> int:
    strict = "--strict" in sys.argv[1:]
    pre_stage = "--pre-stage" in sys.argv[1:]
    pos_args = [a for a in sys.argv[1:] if not a.startswith("-")]
    arg = pos_args[0] if pos_args else None
    targets = resolve_targets(arg)
    all_fails: list[str] = []
    all_warns: list[str] = []
    for p in targets:
        f, w = check_project(p, strict_flag=strict, pre_stage=pre_stage)
        all_fails.extend(f)
        all_warns.extend(w)
        # The voxel PropPlacement schema is a strictObject and staging normalises props first, so a
        # hand-rolled Python copy of the rules can drift from the real zod one (it did: `heldBy` is
        # required-nullable, `keys` is fatal). Validate against the SAME schema mc-stage uses.
        if (p / "anim" / "autokey.json").is_file():
            _cp = ROOT / "scripts" / "check_props.mjs"
            if _cp.is_file():
                _r = subprocess.run(["node", str(_cp), p.name], cwd=ROOT, capture_output=True, text=True)
                if _r.returncode == 2:
                    all_warns.append(f"{p.name}: prop schema check unavailable ({(_r.stderr or '').strip()[:120]})")
                elif _r.returncode != 0:
                    for _ln in (_r.stderr or "").strip().splitlines():
                        if _ln.strip():
                            all_fails.append(f"{p.name}: {_ln.strip()}")

    # a rule can match the same problem through several paths; report each distinct line once
    all_fails = list(dict.fromkeys(all_fails))
    all_warns = list(dict.fromkeys(all_warns))

    for w in all_warns:
        print(w)
    for f in all_fails:
        print(f, file=sys.stderr)
    print(f"preflight: {len(targets)} project(s), {len(all_fails)} FAIL, {len(all_warns)} WARN")
    if len(targets) == 1:
        _t = targets[0]
        if all_fails:
            print(f"NEXT: Fix every FAIL above (edit story.py & rebuild if present), then RE-RUN `python3 scripts/preflight.py {_t.name} --strict`.")
        else:
            _comp = _t.name
            _pj = _t / "anim" / "project.json"
            if _pj.is_file():
                try:
                    _comp = json.loads(_pj.read_text(encoding="utf-8")).get("comp") or _comp
                except Exception:
                    pass
            print(f"NEXT: Run `python3 scripts/test_direction.py && npm run typecheck`, then push to main and dispatch CI smoke audit (0 NIM RPM):")
            print(f"  gh workflow run render-chunked-tts.yml --ref main -f slug={_t.name} -f composition={_comp} -f engine=edge -f audit_only=true")
    return 1 if all_fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
