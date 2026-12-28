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
    allowed_top = {"path", "boxes", "f0", "f1", "shadow", "tags", "attach", "yawMode"}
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
        att = spec.get("attach")
        if att is not None:
            if not isinstance(att, list):
                errs.append(f"{tag}.attach must be a list of {{who, f0?, f1?, off?, local?}} objects")
            else:
                for aidx, ae in enumerate(att):
                    if not isinstance(ae, dict) or not isinstance(ae.get("who"), str) or not ae["who"].strip():
                        errs.append(f"{tag}.attach[{aidx}] must have non-empty string 'who'")
                    else:
                        if "off" in ae and not is_vec3(ae["off"]):
                            errs.append(f"{tag}.attach[{aidx}].off must be [x,y,z]")
                        if "local" in ae and not isinstance(ae["local"], bool):
                            errs.append(f"{tag}.attach[{aidx}].local must be boolean")
        if "yawMode" in spec and spec.get("yawMode") not in ("three", "mc"):
            errs.append(f"{tag}.yawMode='{spec.get('yawMode')}' invalid (allowed: 'three', 'mc')")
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

# --------------------------------------------------------------------------- narration -> body-act lock
# The "Believe me bro" guard at the body level: narration that says a character looked up, wiped their
# eyes, squeezed a hand, leaned down, pointed, sat, nodded, waved, etc. must have the matching physical
# act in the shot. Covers the weak-model failure where narration describes a beat the staged actors
# never perform (they just do random sigh/lookHands filler). Deliberately conservative: only explicit,
# unambiguous verb phrases, and dialogue ("said", "whispered") is left to the existing talk check.
_PASSIVE_ACTION_KINDS = {"expr", "badge", "glowing", "tag"}


def _dc_negated(low: str, pos: int) -> bool:
    head = low[max(0, pos - 28):pos]
    return bool(re.search(r"\b(?:no|not|never|without|didn't|did not|wasn't|weren't|doesn't|don't|can't|cannot)\s+(?:\w+\s+){0,2}$", head))


def _dc_actor_ids(shot: dict, cast: dict | None = None) -> list[str]:
    ids: list[str] = []
    for src in (cast or {}, shot.get("figs") or {}, shot.get("acts") or {}):
        if isinstance(src, dict):
            for k in src.keys():
                if isinstance(k, str) and k not in ids and k not in ("raw", "cam"):
                    ids.append(k)
    return ids


def _dc_named_actors(low: str, actor_ids: list[str]) -> list[str]:
    """Best-effort mapping of cue subjects ('I', 'Mom', 'Dad', 'the baker'...) to staged actor ids."""
    hits: list[str] = []

    def _add(aid: str) -> None:
        if aid in actor_ids and aid not in hits:
            hits.append(aid)

    alias_groups: list[tuple[re.Pattern[str], tuple[str, ...]]] = [
        (re.compile(r"\b(?:mom|mum|mother)\b"), ("mom", "mum", "mother")),
        (re.compile(r"\b(?:dad|father)\b"), ("dad", "father")),
        (re.compile(r"\b(?:baker)\b"), ("baker",)),
        (re.compile(r"\b(?:rival|mayor'?s\s+son)\b"), ("rival",)),
        (re.compile(r"\b(?:golem)\b"), ("golem",)),
        (re.compile(r"\b(?:neighbor|neighbour)\b"), ("neighbor", "neighbour")),
        (re.compile(r"\b(?:sister)\b"), ("sister",)),
        (re.compile(r"\b(?:kid|little\s+girl|little\s+boy|child)\b"), ("kid", "girl", "boy", "child")),
        (re.compile(r"\b(?:villager|farmer|librarian|butcher)\b"), ("villager", "farmer", "librarian", "butcher")),
    ]
    for pat, keys in alias_groups:
        if pat.search(low):
            for aid in actor_ids:
                al = aid.lower()
                if any(k in al for k in keys):
                    _add(aid)
    # First-person narration usually means the hero; avoid "my mom/dad" being mistaken for the hero.
    if re.search(r"\bi\b|\bme\b|\bmy\b(?!\s+(?:mom|mum|mother|dad|father|friend|sister|brother|kid|girl|boy|wife|husband)\b)", low):
        for aid in actor_ids:
            if aid.lower() in ("hero", "colead", "me", "i") or aid.lower().startswith("hero"):
                _add(aid)
    # Literal actor id mention (e.g. "the golem", "dad-mem" in flashback narration).
    for aid in actor_ids:
        base = re.split(r"[-_]", aid.lower())[0]
        if base and len(base) >= 3 and re.search(r"\b" + re.escape(base) + r"\b", low):
            _add(aid)
    return hits


def _dc_looking_up(shot: dict, figs: dict, acts: dict) -> bool:
    for al in acts.values():
        if isinstance(al, list) and any(isinstance(a, dict) and a.get("kind") == "lookUp" for a in al):
            return True
    # Static `look` target high above the actor also reads as looking up on screen.
    pos_by_id: dict[str, list[float]] = {}
    for aid, fv in figs.items():
        if isinstance(fv, dict):
            at = fv.get("at")
            if is_vec3(at):
                pos_by_id[aid] = [float(v) for v in at]
    for aid, fv in figs.items():
        if not isinstance(fv, dict):
            continue
        at = fv.get("at")
        if not is_vec3(at):
            continue
        lk = fv.get("look")
        tgt = None
        if is_vec3(lk):
            tgt = lk
        elif isinstance(lk, str):
            tgt = pos_by_id.get(lk)
        if isinstance(tgt, (list, tuple)) and len(tgt) >= 3:
            if float(tgt[1]) >= float(at[1]) + 2.5:
                return True
    return False


def narration_action_gaps(cue: str, shot: dict, cast: dict | None = None) -> list[str]:
    """Return human-readable gaps where narration describes an explicit body action the shot does not stage."""
    if not isinstance(cue, str) or not cue.strip() or not isinstance(shot, dict):
        return []
    low = cue.lower()
    acts = shot.get("acts") if isinstance(shot.get("acts"), dict) else {}
    figs = shot.get("figs") if isinstance(shot.get("figs"), dict) else {}
    actor_ids = _dc_actor_ids(shot, cast)

    def kinds_for(aids: list[str]) -> set[str]:
        pool = aids or actor_ids
        out: set[str] = set()
        for aid in pool:
            for a in (acts.get(aid) or []):
                if isinstance(a, dict) and a.get("kind") not in _PASSIVE_ACTION_KINDS:
                    out.add(str(a.get("kind")))
        return out

    all_kinds = kinds_for(actor_ids)
    gaps: list[str] = []

    def _named(low: str) -> list[str]:
        hits = _dc_named_actors(low, actor_ids)
        if figs:
            staged = [a for a in hits if a in figs]
            if staged:
                return staged
        return hits

    # 1) "stared up" / "looked up" / "tilted our heads straight up"
    for m in re.finditer(
        r"\b(?:star(?:e|ed|ing)|look(?:ed|ing)?|gaz(?:e|ed|ing)|glanc(?:e|ed|ing)|peer(?:ed|ing)?)\s+(?:straight\s+)?up\b"
        r"|\b(?:tilt(?:ed|ing)?|rais(?:ed|ing)?)\s+(?:our|their|my|his|her|the)?\s*heads?\s+(?:straight\s+)?up\b"
        r"|\bheads?\s+(?:tilted\s+)?(?:straight\s+)?up\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        if not _dc_looking_up(shot, figs, acts):
            gaps.append(f"narration says '{m.group(0)}' but no actor has `lookUp`/upward look")
        break

    # 2) overhead / upside-down world described -> someone must look up at it
    for m in re.finditer(
        r"\b(?:overhead|upside[\s-]?down|right\s+above|up\s+above|above\s+(?:us|our\s+heads?|our\s+feet|our\s+roofs?|our\s+house))\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        # Only enforce when the line is actually about something overhead/above (not "dad leaned down above" alone).
        if not _dc_looking_up(shot, figs, acts):
            gaps.append(f"narration points at something overhead ('{m.group(0)}') but no actor has `lookUp`/upward look")
        break

    # 3) "wiped her eyes" / "wiping tears"
    for m in re.finditer(
        r"\bwip(?:e|ed|es|ing)\s+(?:her|his|my|their|the|away\s+the)?\s*(?:eyes?|tears?)\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        named = _named(low)
        if "wipeBrow" not in kinds_for(named):
            gaps.append(f"narration says '{m.group(0)}' but {named or 'no actor'} has `wipeBrow`")
        break

    # 4) hand contact: "squeezed my hand" / "held her hand"
    for m in re.finditer(
        r"\b(?:squeez(?:e|ed|es|ing)|held|hold|grab(?:bed|s)?|clutch(?:ed|es)?|took)\s+(?:my|her|his|their|the)\s+hands?\b"
        r"|\bhand\s+in\s+hand\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        hand_actors = [
            aid for aid in actor_ids
            if kinds_for([aid]) & {"reach", "lift", "palms", "hold", "fist", "clasp", "handHold"}
        ]
        if len(hand_actors) < 2:
            gaps.append(f"narration says '{m.group(0)}' but fewer than 2 actors reach/lift/hold toward each other (got {hand_actors})")
        break

    # 5) explicit pointing
    for m in re.finditer(r"\bpoint(?:ed|s|ing)?\s+(?:straight\s+)?(?:at|toward|towards|to)\b", low):
        if _dc_negated(low, m.start()):
            continue
        named = _named(low)
        if "point" not in kinds_for(named):
            gaps.append(f"narration says '{m.group(0)}' but {named or 'no actor'} has `point`")
        break

    # 6) leaning down/over
    for m in re.finditer(
        r"\blean(?:ed|s|ing)?\s+(?:down|over|forward|in|closer)\b|\b(?:bent|bending)\s+(?:down|over)\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        named = _named(low)
        if not (kinds_for(named) & {"lean", "crouch", "kneel", "sitUp"}):
            gaps.append(f"narration says '{m.group(0)}' but {named or 'no actor'} has `lean`/`crouch`/`kneel`")
        break

    # 7) reaching up/toward (armsUp is an accepted overhead reach)
    for m in re.finditer(
        r"\breach(?:ed|es|ing)?\s+(?:straight\s+)?(?:up|out|toward|towards|for|over)\b"
        r"|\bstretch(?:ed|es|ing)?\s+toward(?:s)?\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        named = _named(low)
        if not (kinds_for(named) & {"reach", "armsUp", "lift", "hold"}):
            gaps.append(f"narration says '{m.group(0)}' but {named or 'no actor'} has `reach`/`armsUp`/`lift`")
        break

    # 8) sitting down / at
    for m in re.finditer(r"\b(?:sat\s+down|sit(?:s|ting)?\s+(?:down\s+)?(?:at|on|beside|in))\b", low):
        if _dc_negated(low, m.start()):
            continue
        if "sit" not in all_kinds:
            gaps.append(f"narration says '{m.group(0)}' but no actor has `sit`")
        break

    # 9) crying / tears: tears are a BODY beat, not just a sad face label.
    #    "burst into tears" / "started crying" / "crying" must show a physical cry act
    #    (`wipeBrow` / `headDrop` / `cry`) on EVERY named actor the line says is crying —
    #    a passive `expr: sad` alone is the "statue with a sad face" failure.
    for m in re.finditer(r"\b(?:crying|cried|burst\s+into\s+tears|tears|weeping|sobbing|wept|sobbed)\b", low):
        if _dc_negated(low, m.start()):
            continue
        named = _named(low)
        pool = named or actor_ids
        cry_body_kinds = {"wipeBrow", "headDrop", "cry", "sob"}
        if named:
            missing_cry = [aid for aid in named if not (kinds_for([aid]) & cry_body_kinds)]
        else:
            missing_cry = [] if (kinds_for(pool) & cry_body_kinds) else ["(any actor)"]
        if missing_cry:
            gaps.append(
                f"narration says '{m.group(0)}' but {missing_cry} has no body cry act "
                "(`wipeBrow`/`headDrop`) — an `expr` face alone is not crying on screen"
            )
        break

    # 10b) explicit kneeling / hanging head (body-language beats weak models skip)
    for m in re.finditer(
        r"\b(?:knelt|kneel(?:s|ing)?|(?:fell|dropped|got)\s+(?:down\s+)?(?:on|to)\s+(?:his|her|their|my|our)\s+knees?|"
        r"on\s+(?:his|her|their|my|our)\s+knees?)\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        named = _named(low)
        if named and not all(kinds_for([aid]) & {"kneel", "crouch"} for aid in named):
            gaps.append(f"narration says '{m.group(0)}' but {named} has no `kneel`/`crouch` act")
        break
    for m in re.finditer(
        r"\b(?:hung|hangs?|bowed|bows?|dropped|drops?|lowered|lowers?)\s+(?:his|her|their|my|our)\s+head\b|"
        r"\bhead\s+(?:hung|bowed|dropped|lowered)\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        named = _named(low)
        if named and not all(kinds_for([aid]) & {"headDrop", "sigh", "lookHands"} for aid in named):
            gaps.append(f"narration says '{m.group(0)}' but {named} has no `headDrop` act")
        break

    # 10c) remorse / apology (outside quoted dialogue): the speaker's body must carry it
    if not re.search(r'["\u201c\u201d]', cue):
        for m in re.finditer(r"\b(?:sorry|apologi[sz]ed?|remorse|regret(?:ted|s|ting)?|ashamed)\b", low):
            if _dc_negated(low, m.start()):
                continue
            named = _named(low)
            if named:
                remorse_kinds = {"headDrop", "wipeBrow", "kneel", "crouch", "sigh", "lookHands"}
                if not all(kinds_for([aid]) & remorse_kinds for aid in named):
                    gaps.append(f"narration says '{m.group(0)}' but {named} has no remorse body act (`headDrop`/`kneel`/`crouch`/`wipeBrow`)")
            break

    # 10) explicit nod / wave / shrug
    for m in re.finditer(r"\bnodded\b", low):
        if not _dc_negated(low, m.start()) and "nod" not in all_kinds:
            gaps.append(f"narration says '{m.group(0)}' but no actor has `nod`")
        break
    for m in re.finditer(r"\bwaved\b", low):
        if not _dc_negated(low, m.start()) and "wave" not in all_kinds:
            gaps.append(f"narration says '{m.group(0)}' but no actor has `wave`")
        break
    for m in re.finditer(r"\bshrugged\b", low):
        if not _dc_negated(low, m.start()) and "shrug" not in all_kinds:
            gaps.append(f"narration says '{m.group(0)}' but no actor has `shrug`")
        break

    # 11) death / crash: a dead or dying character is DOWN and STAYS DOWN for the whole shot.
    #     `fallBack` only plays for its `len` and then the rig pops the body upright again,
    #     so it NEVER satisfies a death beat. The victim needs a persistent `bed` or `lying`
    #     act that starts at/before frame 0 and stays active through the cut.
    _raw_s = shot.get("raw") if isinstance(shot.get("raw"), dict) else {}
    _dur_v = _raw_s.get("dur", shot.get("dur"))
    if not isinstance(_dur_v, (int, float)) or isinstance(_dur_v, bool) or _dur_v <= 0:
        _est = 0.0
        for _lst in acts.values():
            if isinstance(_lst, list):
                for _a in _lst:
                    if isinstance(_a, dict) and isinstance(_a.get("f", 0), (int, float)) and isinstance(_a.get("len", 0), (int, float)):
                        _est = max(_est, float(_a.get("f", 0)) + float(_a.get("len", 0)))
        _dur_v = max(60.0, _est)

    def _persistent_down(aid: str) -> bool:
        for a in (acts.get(aid) or []):
            if not isinstance(a, dict):
                continue
            if str(a.get("kind") or "") not in ("bed", "lying"):
                continue
            fa, la = a.get("f", 0), a.get("len", 60)
            if not isinstance(fa, (int, float)) or isinstance(fa, bool):
                continue
            if not isinstance(la, (int, float)) or isinstance(la, bool):
                continue
            if float(fa) <= 2.0 and float(fa) + float(la) >= float(_dur_v) - 4.0:
                return True
        return False

    for m in re.finditer(
        r"\b(?:died|dies|dying|dead|killed|passed\s+away|in\s+a\s+(?:car\s+|car-)?crash|car\s+crash|fatal\s+crash)\b",
        low,
    ):
        if _dc_negated(low, m.start()):
            continue
        # Ignore non-death idioms ("dead still", "dead end", "dead of night", "dead silent").
        if re.match(r"dead\s+(?:end|still|silent|tired|calm|of\s+night|serious)\b", low[m.start():m.start() + 32]):
            continue
        named = _named(low)
        if not named:
            continue
        missing_down = [
            aid for aid in named
            if (not figs or (aid in figs and not (figs.get(aid) or {}).get("hidden")))
            and not _persistent_down(aid)
        ]
        if missing_down:
            gaps.append(
                f"narration says '{m.group(0)}' (death/crash) but {missing_down} has no persistent `bed`/`lying` act "
                f"covering the whole shot (~{int(float(_dur_v))}f) — `fallBack` pops back upright and does not count"
            )
        # Witnesses on screen must grieve with their body, not stand around flat.
        witnesses = [aid for aid in figs.keys() if aid not in named and not (figs.get(aid) or {}).get("hidden")]
        if witnesses:
            grief_kinds = {"kneel", "crouch", "headDrop", "wipeBrow", "armsCrossed", "sigh", "lookHands"}
            if not any(kinds_for([aid]) & grief_kinds for aid in witnesses):
                gaps.append(
                    f"narration says '{m.group(0)}' but witnesses {witnesses} show no grief body language "
                    "(`kneel`/`crouch`/`headDrop`/`wipeBrow`)"
                )
        break

    return gaps

