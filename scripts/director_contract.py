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
MAX_BEAT_S = 3.0              # per-shot ceiling allowing rare 2.6-3.0s reveal holds (competitor p75=2.50s, max=4.33s); median <= 2.35s enforced by MEDIAN_SHOT_SLOW!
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
    # exact named things agents kept narrating while leaving the frame empty:
    "kitten", "cat", "vase", "rose", "tulip", "bird",
}

# phrases that mean "the thing is shown" even without a dedicated FX field
SHOWN_BY_FIELDS = (
    "props", "held", "items", "armor", "boots", "fxProps", "blockProps", "chests", "doors", "eggs", "volley",
    "waves", "blockfx", "outlines", "walls", "furnaces", "bells", "signs", "texts", "fires",
    "waterReflections", "snowfall", "storm", "pours", "lavaColumns", "torches", "wallClocks",
    "tradeGui", "craftGrid", "hud", "actionBar", "chickHud", "chatHud", "snifferEggs",
)

# --------------------------------------------------------------------------- custom prop contracts
# These mirror the renderer types EXACTLY:
#   TapperFx.tsx          TapperFxDir.fxProps: Record<string, {item, at?, facing?, scale?, tint?}>
#   src/minecraft/types.ts BlockPropSpec: {path:[{f, at, ease?, rot?, facing?, hidden?}], boxes:[{size, off?, tex?,
#                          faces?{top,bottom,side,front}, color?, uv?}], f0?, f1?, shadow?}
# Unknown fx items silently fall back to coin art and unknown blockProp texture keys silently flat-colour, so both
# fail the static gate instead of shipping a visually wrong prop.

FX_ITEMS = {
    "pouch", "pouch_half", "megaphone", "sandwich", "bread", "rod", "torch", "lantern",
    "chisel", "hammer", "chalk", "cap", "coin",
}
FX_HELD_ITEMS = FX_ITEMS | {"dried_ghast"}   # "fx:dried_ghast" is a textured block handled by TapperFx
EASE_NAMES = {"linear", "inOut", "cubicOut", "expoOut", "backOut", "expoIn"}
HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?(?:[0-9a-fA-F]{2})?$")


def valid_fx_texture_keys() -> set[str]:
    """Texture keys mc_fx_textures.py stages — the only keys BlockProp can actually draw."""
    try:
        import mc_fx_textures as _fxt
        return set(_fxt.KEYS)
    except Exception:
        return set()


def _frame_or_int(v) -> bool:
    if isinstance(v, bool):
        return False
    if isinstance(v, int):
        return True
    if isinstance(v, float) and float(v).is_integer():
        return True
    if isinstance(v, str):
        s = v.strip()
        return bool(s) and (s.startswith("@") or s in ("mid", "end") or s.startswith(("mid+", "mid-", "end+", "end-")))
    return False


def _is_num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate_fx_props(raw: dict) -> list[str]:
    """Shape check TapperFx.fxProps. Returns human-readable errors ([] = valid)."""
    fp = raw.get("fxProps")
    if fp is None:
        return []
    if not isinstance(fp, dict):
        return ["fxProps must be an object mapping id -> {item, at?, facing?, scale?, tint?}"]
    errs: list[str] = []
    allowed = {"item", "at", "facing", "scale", "tint"}
    for pid, spec in fp.items():
        if not isinstance(pid, str) or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", pid):
            errs.append(f"fxProps id '{pid}' must be kebab-case (^[a-z0-9]+(-[a-z0-9]+)*$)")
        if not isinstance(spec, dict):
            errs.append(f"fxProps['{pid}'] must be an object")
            continue
        extra = sorted(set(spec) - allowed)
        if extra:
            errs.append(f"fxProps['{pid}'] has unsupported keys {extra} (allowed: {sorted(allowed)})")
        item = spec.get("item")
        if not isinstance(item, str) or item not in FX_ITEMS:
            errs.append(
                f"fxProps['{pid}'].item='{item}' is not a renderer fx item "
                f"(valid: {sorted(FX_ITEMS)}; renderer silently falls back to coin art)"
            )
        if "at" in spec and not is_vec3(spec.get("at")):
            errs.append(f"fxProps['{pid}'].at must be [x,y,z]")
        if "facing" in spec and not _is_num(spec.get("facing")):
            errs.append(f"fxProps['{pid}'].facing must be a number (degrees)")
        if "scale" in spec and (not _is_num(spec.get("scale")) or float(spec["scale"]) <= 0 or float(spec["scale"]) > 4):
            errs.append(f"fxProps['{pid}'].scale must be a number in (0, 4]")
        if "tint" in spec and (not isinstance(spec.get("tint"), str) or not HEX_COLOR_RE.match(spec["tint"])):
            errs.append(f"fxProps['{pid}'].tint must be a #rrggbb colour")
    return errs


def validate_block_props(raw: dict) -> list[str]:
    """Shape check Itw04Fx BlockPropSpec. Returns human-readable errors ([] = valid)."""
    bp = raw.get("blockProps")
    if bp is None:
        return []
    if not isinstance(bp, list):
        return ["blockProps must be a list of BlockPropSpec objects"]
    tex_keys = valid_fx_texture_keys()
    errs: list[str] = []
    allowed_top = {"path", "boxes", "f0", "f1", "shadow", "tags"}
    allowed_path = {"f", "at", "ease", "rot", "facing", "hidden"}
    allowed_box = {"size", "off", "tex", "faces", "color", "uv"}
    for idx, spec in enumerate(bp):
        tag = f"blockProps[{idx}]"
        if not isinstance(spec, dict):
            errs.append(f"{tag} must be an object")
            continue
        extra = sorted(set(spec) - allowed_top)
        if extra:
            errs.append(f"{tag} has unsupported keys {extra} (allowed: {sorted(allowed_top)})")
        path = spec.get("path")
        if not isinstance(path, list) or not path:
            errs.append(f"{tag}.path must be a non-empty list of {{f, at, ...}} keys")
        else:
            for kidx, key in enumerate(path):
                kt = f"{tag}.path[{kidx}]"
                if not isinstance(key, dict):
                    errs.append(f"{kt} must be an object")
                    continue
                kextra = sorted(set(key) - allowed_path)
                if kextra:
                    errs.append(f"{kt} has unsupported keys {kextra} (allowed: {sorted(allowed_path)})")
                if "f" not in key or not _frame_or_int(key.get("f")):
                    errs.append(f"{kt}.f must be an integer frame (or @word/mid/end expression)")
                if not is_vec3(key.get("at")):
                    errs.append(f"{kt}.at must be [x,y,z]")
                if "ease" in key and key.get("ease") not in EASE_NAMES:
                    errs.append(f"{kt}.ease='{key.get('ease')}' invalid (allowed: {sorted(EASE_NAMES)})")
                if "rot" in key and not is_vec3(key.get("rot")):
                    errs.append(f"{kt}.rot must be [pitch,yaw,roll] degrees")
                if "facing" in key and not _is_num(key.get("facing")):
                    errs.append(f"{kt}.facing must be a number (degrees)")
                if "hidden" in key and not isinstance(key.get("hidden"), bool):
                    errs.append(f"{kt}.hidden must be boolean")
        boxes = spec.get("boxes")
        if not isinstance(boxes, list) or not boxes:
            errs.append(f"{tag}.boxes must be a non-empty list (BlockProp builds no mesh otherwise)")
        else:
            for bidx, box in enumerate(boxes):
                bt = f"{tag}.boxes[{bidx}]"
                if not isinstance(box, dict):
                    errs.append(f"{bt} must be an object")
                    continue
                bextra = sorted(set(box) - allowed_box)
                if bextra:
                    errs.append(f"{bt} has unsupported keys {bextra} (allowed: {sorted(allowed_box)})")
                size = box.get("size")
                if not is_vec3(size) or any(float(v) <= 0 for v in size):
                    errs.append(f"{bt}.size must be [w,h,d] with positive numbers")
                if "off" in box and not is_vec3(box.get("off")):
                    errs.append(f"{bt}.off must be [x,y,z]")
                if "tex" in box:
                    if not isinstance(box.get("tex"), str) or (tex_keys and box["tex"] not in tex_keys):
                        errs.append(f"{bt}.tex='{box.get('tex')}' is not a staged fx texture key (BlockProp would silently flat-colour)")
                faces = box.get("faces")
                if faces is not None:
                    if not isinstance(faces, dict):
                        errs.append(f"{bt}.faces must be an object {{top,bottom,side,front}}")
                    else:
                        fextra = sorted(set(faces) - {"top", "bottom", "side", "front"})
                        if fextra:
                            errs.append(f"{bt}.faces has unsupported keys {fextra}")
                        for fk, fv in faces.items():
                            if not isinstance(fv, str) or (tex_keys and fv not in tex_keys):
                                errs.append(f"{bt}.faces.{fk}='{fv}' is not a staged fx texture key")
                has_vis = bool(box.get("tex") or faces or box.get("color"))
                if not has_vis:
                    errs.append(f"{bt} needs 'tex', 'faces', or 'color' (otherwise BlockProp draws flat #cccccc)")
                if "color" in box and (not isinstance(box.get("color"), str) or not HEX_COLOR_RE.match(box["color"])):
                    errs.append(f"{bt}.color must be a #rrggbb colour")
                if "uv" in box:
                    uv = box.get("uv")
                    if not (isinstance(uv, (list, tuple)) and len(uv) == 2 and all(_is_num(v) and float(v) > 0 for v in uv)):
                        errs.append(f"{bt}.uv must be [u,v] positive repeats")
        for fk in ("f0", "f1"):
            if fk in spec and not _frame_or_int(spec.get(fk)):
                errs.append(f"{tag}.{fk} must be an integer frame")
        if "shadow" in spec and not isinstance(spec.get("shadow"), bool):
            errs.append(f"{tag}.shadow must be boolean")
        if "tags" in spec:
            tags = spec.get("tags")
            if not isinstance(tags, list) or not all(isinstance(t, str) and t.strip() for t in tags):
                errs.append(f"{tag}.tags must be a list of non-empty strings")
    return errs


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
