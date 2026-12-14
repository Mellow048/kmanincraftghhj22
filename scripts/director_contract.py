#!/usr/bin/env python3
"""director_contract.py — the machine half of docs/retention/DIRECTOR-CONTRACT.md.

Pure, importable, zero-dependency helpers shared by `scripts/preflight.py`,
`scripts/safecraft.py` and the direction contract's own fixtures (`npm run test:direction`).

Vocabulary:

  cue          one narration line, keyed by shot id:  "[07] A tiny cat was sitting in the rain."
  spoken_actor an actor the narration quotes ("he said", "she asked", a quoted string); its mouth
               MUST move (`kind: "talk"`) or the viewer sees a voice coming out of a statue.
  named_object a referential noun phrase in the line (chest, lantern, gate, box, rope, fish ...).
               If nothing on screen animates or shows it, that is a narration/video mismatch.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

# tunables (the contract quotes these numbers; change them in one place)
MAX_BEAT_S = 3.0              # strict retention ceiling: visuals shift every 2-3s (use sub_shots for longer lines)
MIN_MEANINGFUL_MOVE_M = 0.30  # a keyed move shorter than this is a "snap", not motion

# --------------------------------------------------------------------------- narration parsing

CUE_RE = re.compile(r"^\s*\[(\d+[a-z]?)\]\s+(.+)$")


def parse_narration(path: Path) -> dict[str, str]:
    """`[01] text` -> {"01": "text"}. Ignores comments, blank lines and clip headers."""
    cues: dict[str, str] = {}
    if not Path(path).is_file():
        return cues
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        m = CUE_RE.match(line.strip())
        if m:
            cues[m.group(1)] = m.group(2).strip()
    return cues


def norm_words(text: str) -> set[str]:
    return {re.sub(r"[^a-z0-9']+", "", w.lower()) for w in text.split()} - {""}


# --------------------------------------------------------------------------- speaking detection

SAY_VERBS_RE = re.compile(
    r"\b(?:said|says|asked|asks|shouted|shouts|whispered|whispers|yelled|yells|answered|"
    r"replied|told|called|calls|screamed|screams|muttered|begged|begs|pleaded|pleads|"
    r"sobbed|sobs|laughed|laughs|snapped|snaps|hissed|growled|murmured)\b"
)
PRONOUN_SUBJECT_RE = re.compile(
    r"\b(?:i|he|she|we|they|you|it|mum|mom|dad|elder|kid|boy|girl|teacher|grandpa|grandma)\b"
)


def quotes_are_spoken(cue: str) -> bool:
    """True when the line contains dialogue (a say-verb with a person subject, or a quoted phrase).

    `Meow. Meow. Meow.` is an animal, not an actor. `"Gunpowder!" I said.` is dialogue and the
    speaker's mouth must move on its cue.
    """
    low = cue.lower()
    # 1) strongest signal: an actual quoted phrase (1+ words). `"Gunpowder!" I said.` is dialogue.
    for m in re.finditer(r"[\"\u201c]([^\"\u201d]{1,})[\"\u201d]", cue):
        if m.group(1).strip():
            return True
    # 2) narration reporting speech only when the subject directly precedes the say-verb and it is
    #    followed by a real spoken clause. "Nobody answered" and "I shouted at the rain" are not
    #    quotes, and treating them as quotes is what makes agents distrust the checker.
    for m in SAY_VERBS_RE.finditer(low):
        head = low[: m.start()]
        tail = low[m.end():]
        subj = re.search(r"\b(i|he|she|we|they|you|mum|mom|dad|elder|kid|boy|girl|teacher|grandpa|grandma)\s+$", head)
        if not subj:
            continue
        # a reported quote reads as: <subject> <verb> [,:;] "<words>"  or  <subject> <verb> that "<...>"
        if re.search(r"^\s*[,:;]?\s*[\"\u201c]", tail) or re.search(r"^\s*,?\s*(?:that|to me|to him|to her)\b", tail):
            return True
        # quoted string earlier in the line already handled above; a bare "he said" with no quote
        # and no clause is narration describing speech, not a line the actor must mouth.
    return False


def stems(word: str) -> str:
    """cheap, direction-safe stem so `walked`/`walking`/`walk` collide.

    Rules (deliberately conservative — a false positive means the contract checks the wrong beat):
      * strip `ing` / `ed` / `es` when at least 3 letters remain  -> walked->walk, walking->walk
      * strip a lone `s` only for words long enough to keep 4+    -> cats->cat, boxes->box
      * never touch short words                                   -> is, its, was stay intact
    """
    w = re.sub(r"[^a-z0-9]+", "", word.lower())
    for suf in ("ing", "ed"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)]
    if w.endswith("es") and len(w) - 2 >= 3:
        return w[:-2]
    if w.endswith("s") and not w.endswith("ss") and len(w) - 1 >= 3:
        return w[:-1]
    return w


# --------------------------------------------------------------------------- motion-quality lint


def vec_dist(a, b) -> float:
    try:
        return sum((float(a[i]) - float(b[i])) ** 2 for i in range(3)) ** 0.5
    except Exception:
        return 0.0


def is_vec3(v) -> bool:
    return isinstance(v, (list, tuple)) and len(v) == 3 and all(isinstance(x, (int, float)) for x in v)


def motion_is_snap(fig: dict) -> bool:
    """Keyed moves where every step is tiny and no `walk` exists = stiff snap.

    Returns False when there is no keyed motion at all (the frozen-mannequin check owns that).
    """
    if fig.get("walk"):
        return False
    keys = fig.get("keys") or []
    pts = [k.get("at") for k in keys if isinstance(k, dict) and is_vec3(k.get("at"))]
    if len(pts) < 2:
        return False
    span = max(vec_dist(pts[0], p) for p in pts[1:])
    if span >= MIN_MEANINGFUL_MOVE_M:
        return False
    # A turn in place is a real performance (a head coming round to a sound, a body squaring up), not
    # a snap: if the keys rotate the actor by a visible amount it is acting, not a 5 cm shuffle.
    fr = [float(k["facing"]) for k in keys if isinstance(k, dict) and isinstance(k.get("facing"), (int, float))]
    if len(fr) >= 2 and max(fr) - min(fr) >= 20.0:
        return False
    return True


# --------------------------------------------------------------------------- words.json lookup


def load_word_times(project: Path) -> list[dict]:
    """Return [{w, s, e}] if audio/words.json or a words list in audio/timing.json exists, else []."""
    for name in ("words.json", "timing.json"):
        p = Path(project) / "audio" / name
        if not p.is_file():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(data, list) and data and isinstance(data[0], dict) and "w" in data[0]:
            return data
        if isinstance(data, dict):
            for key in ("words", "words_list"):
                if isinstance(data.get(key), list):
                    return data[key]
    return []


def cue_words(cue_text: str) -> list[str]:
    return [re.sub(r"[^a-z0-9']+", "", w.lower()) for w in cue_text.split()]


def word_present(word: str, cue_text: str) -> bool:
    """True when `word` (or a simple inflected form of it) is spoken in this cue.

    Exact match first — this preserves the engine's historical behaviour and keeps every existing
    project valid. If no exact form is found, fall back to a stem match (first 4 letters) so
    `@cat` resolves on "Cats scare creepers" and `@walk` resolves on "walked", instead of the
    contract silently checking nothing while the agent believes the beat is keyed.
    """
    tokens = cue_words(cue_text)
    w = re.sub(r"[^a-z0-9']+", "", word.lower())
    if not w:
        return False
    if w in tokens:
        return True
    # stem fallback, but only towards real words: the keyed word must be a prefix of the token
    # (so `cat` matches `cats`, `walk` matches `walked`) OR the two stems must be equal.
    st = stems(w)
    for t in tokens:
        if not t:
            continue
        if stems(t) == st:
            return True
        if len(w) >= 3 and t.startswith(w) and len(t) - len(w) <= 3:
            return True
        if len(t) >= 3 and w.startswith(t) and len(w) - len(t) <= 3:
            return True
    return False


# --------------------------------------------------------------------------- named-object detection

# Words that are ALWAYS a visible thing when named. Deliberately literal and small: each entry can
# FAIL a film when the frame shows nothing for it, so add new nouns only with a fixture.
# (Overlap with ids like `gate`/`bell`/`door` is resolved by the caller: an actor id wins.)
NAMED_THINGS = {
    "chest", "box", "barrel", "crate", "bed", "door", "gate", "window", "shelf", "table", "chair",
    "lantern", "torch", "bell", "bucket", "basket", "backpack", "bag", "note", "letter", "book", "map",
    "bridge", "river", "well", "mine", "tower", "clock", "furnace", "farm", "field", "wheat",
    "forest", "cave", "mountain", "road", "street", "path",
    "rope", "string", "wool", "bottle", "potion", "glue", "pickaxe", "sword", "shield", "helmet",
    "boots", "key", "ring", "disc", "flower", "poppy", "seed", "fish", "bread", "apple", "gold",
    "emerald", "diamond", "ingot", "gunpowder", "water",
}

# phrases that mean "the thing is shown" even without a dedicated FX field
SHOWN_BY_FIELDS = (
    "props", "held", "items", "armor", "boots", "blockProps", "chests", "doors", "eggs", "volley",
    "waves", "blockfx", "outlines", "walls", "furnaces", "bells", "signs", "texts", "fires",
    "waterReflections", "snowfall", "storm", "pours", "lavaColumns", "torches", "wallClocks",
    "tradeGui", "craftGrid", "hud", "actionBar", "chickHud", "chatHud", "snifferEggs",
)


def named_things(cue: str) -> set[str]:
    """The literal named things in a cue, minus negated ones and possessive pronouns ('family is mine')."""
    low = cue.lower()
    out: set[str] = set()
    for m in re.finditer(r"\b[a-z]+\b", low):
        word = m.group(0)
        if word not in NAMED_THINGS:
            continue
        head = low[: m.start()]
        if word == "mine" and re.search(r"\b(?:is|are|was|were|be|been|of|becomes?|became)\s+$", head):
            continue
        if re.search(r"\b(?:no|without|never|not|isn't|wasn't|didn't|don't)\s+(?:a\s+|the\s+|any\s+)?$", head):
            continue
        out.add(word)
    return out


def shot_shows_any(shot: dict) -> bool:
    """True when the shot's own data puts a physical object on screen."""
    raw = shot.get("raw") or {}
    return bool(shot.get("props") or shot.get("actions") or any(raw.get(k) for k in SHOWN_BY_FIELDS))
