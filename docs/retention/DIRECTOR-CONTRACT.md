# DIRECTOR-CONTRACT.md — The 12 Laws, the One-Pass Workflow, and the Machine-Checked Gates

> **READ THIS FIRST — before `narration.md`, before `build_sets.py`, before `build_autokey.py`, before any render.**
> This file exists because agents kept shipping films that *pass the checker* and still fail the owner:
> props that never appear, characters that never move, mouths that never open, one camera bolted to one
> plaza, and a "story" that is really a documentary read over wallpaper.
>
> The framework now **fails those films mechanically**. You cannot satisfy the gate with prose. You satisfy
> it by animating the thing the narrator names, on the frame the narrator names it.

Run the machine half of this contract at any time:

```bash
nice -n 19 python3 scripts/preflight.py <slug>      # static: narration ↔ autokey ↔ sound ↔ sets
nice -n 19 python3 scripts/check-project.mjs <slug> # the same, from Node (CI uses this)
npm run test:direction                              # the contract's own fixtures must pass
```

A **FAIL** blocks the render. A **WARN** is a leak you are choosing to keep — say why in the film's review.

---

## 0. The One Rule

> **Every word the narrator says must be visible in the frame at or before that word. If a viewer can
> watch muted and still follow the story, the film is built. If they have to believe you, it is not.**

Everything below is that rule, made mechanical.

---

## 1. The 12 Laws (each one is enforced by code)

| # | Law | What agents kept doing | Enforced by |
|---|---|---|---|
| 1 | **The frame shows the words** | Narrating a pickup, a steal, a lantern that is never on screen | `preflight.py` narration-visual lock (`@word`, actions, props, held, items) |
| 2 | **Name a place/thing → frame that place/thing** | Camera pinned to the speaker while the line names a forest, a chest, a gate | `preflight.py` subject-focus checks + shot card `subject` audit |
| 3 | **Many small things → one readable wide, never a jitter** | Camera whipping fish → coconut → house in a second | `preflight.py` targets/box guidance + `sub_shots` rate limit |
| 4 | **No beat longer than 3.8 s** | One angle for 6–9 s while the voice keeps talking | `preflight.py` hold ceiling (FAIL ≥ 2× ceiling) |
| 5 | **Mouths move when people talk** | Line played over a statue that never opens its mouth | `preflight.py` `talk` act on the speaking actor |
| 6 | **Nobody stands still** | Frozen mannequins, actors arriving and freezing | `preflight.py` STIFF_SHOT (fig moving/gesturing) |
| 7 | **Real motion, not snap** | A 4 cm lerp, no anticipation, no settle | `safecraft` guard + `preflight` `AMT_JUMP` |
| 8 | **The eyes are on screen** | Every close-up a side profile staring off-frame | `safecraft` side-look guard + `preflight` tight-solo rule |
| 9 | **The hook is the idea, not a greeting** | "Today we…", "In this video…", throat-clearing | `preflight` `HOOK_FILLER_START_RE`, word ceiling |
| 10 | **It's a story, not a documentary** | "For example", "as a result", "studies show" | `preflight` `DOC_TRANSITION_RE` |
| 11 | **Three to five worlds, walked** | 40 s trapped in one 6×6 m plaza corner | `preflight` zone streaks + `ShotBuilder` zone counts |
| 12 | **Emotion is a body, not a caption** | Narrator *says* "he was sad"; face does nothing | `preflight` `expr`/act coverage before emotional lines |

---

## 2. What "it depends on the scene" is allowed to mean

Framing is a decision, not a template. But every decision has a **reason written in the shot card**.
The card is not decoration: `preflight` reads the card's `subject` and the shot's `figs`/`cam`, and the
first line of every review is the card. A card that says `subject="hero"` on a line about a forest is a
**FAIL**, even if the code compiles.

---

## 3. The One-Pass Workflow (do not loop; the gate will tell you what is left)

1. **Idea → conflict in six words.** Write the new rule of the town as a single sentence a nine-year-old
   gets on frame 0. If it needs explaining, it's not the hook yet.
2. **Beat sheet → `narration.md`.** One line per beat, ≤ 16 words, one visual verb per line, silence
   holds (`# clip <name> wait 1.3`) only where a face carries the beat. Run `npm run tts` and
   `npm run narration -- build <slug> --require-alignment` so `words.json` exists —
   **the gate needs word timings to check "at or before the word".** Without `words.json` the
   narration-visual lock downgrades to a WARN, and a WARN is a leak that ships.
3. **Worlds → `sets/build_sets.py`.** 3–5 visibly different zones, ≥ 12 m apart, plus one place the
   story *returns to* for the motif (the gate's `SCENE_REUSE` allows 2–3 visits, motivated).
4. **Shots → `anim/build_autokey.py`.** One `add_shot` per cue, `card=` filled with the beat and the
   named subject, `figs` placed, `acts` for every speaking actor, `actions=[...]` for every named
   pickup/handoff/open, `expr` before emotional turns, `sub_shots` or a line split when the cue exceeds
   3.8 s, `subject=` set to the thing the line names (or `{"targets": [...]}`/`{"box": [...]}` when it
   names several small things at once).
5. **Static gate.** `python3 scripts/preflight.py <slug>` → `0 FAIL`. Every WARN is either fixed or
   listed with a reason in the film's review.
6. **Frames.** `npm run smoke -- <CompId>` → look at the contact sheet. Then, for every line, ask the
   question the gate cannot ask: *is the named thing on screen and readable at phone size at its word?*
   Fix, re-run, look again. Never report a link for a film you have not looked at.
7. **Render on Actions only.** Full or patched ranges (`patch_glue.py`). Keep the owner's machine idle.
8. **Review file.** Write `projects/<slug>/review.md` (mandatory for `frameworkVersion >= 3`; `ship_check.py` blocks shipping without it) with the card/premise, the gate output (`0 FAIL`), the frames/smoke sheets you actually inspected, the fixes you made, every WARN you kept and why, and answers to the four self-review questions. Required keywords per section: `card`/`premise`, `preflight`/`gate`, `frame`/`smoke`/`sheet`, `fix`/`rework`, `warn`, `mute`/`at its word`/`watched`. It also records the card, the gate output, the frames you
   looked at, what you fixed, and every WARN you kept on purpose.

---

## 4. Gate reference — what each message means and how to clear it

| Message contains | It means | Clear it with |
|---|---|---|
| `narration-visual lock` / `without animated props` | The line names a physical action the frame never performs | `actions=[{"do":"pickup"|"handoff"|"equip"|"open_chest"|"open_door", ...}]`, `raw.held`, `props`, `items`, or a real `reach`/`present` act |
| `talking head` / `no 'talk' act` | A person is being quoted but their face is inert | `acts={"hero":[{"kind":"talk","f":0,"len":<cue len>}]}` on every speaking actor — **the voice is diegetic; the mouth must move** |
| `frozen mannequin` / `STIFF_SHOT` | No walk, no keys movement, no act, no FX | A `walk`, a keyed gesture, or a real interactive prop |
| `snap` / `teleport` / `CAST_POP` | Position changed without a path or a cut | `walk={"via": ["prev", target]}` or `cut=True` with a motivated transition |
| `tight solo preset ... looking away` | Side-look spam on a 9:16 close-up | `"look": "cam"`, or switch to `two_shot`/`over_shoulder` and frame both |
| `holds a single visual setup` | A beat overran 3.8 s | Split the cue at a full stop, or pass `sub_shots=[...]` |
| `hook uses weak documentary opener` | Throat-clearing in the first 3 s | Start at the conflict, the rule, or the loss |
| `reads like a documentary` | Essay connectors in narration | Rewrite as a scene with a person in it |
| `camped in one 10 m spot` | World reuse | Walk to a different zone; the world has 3–5 of them |
| `@word not found` | A keyframe points at a word that is not in that cue | Fix the word or re-align `words.json` |

---

## 5. The two failure modes this contract exists to kill

**The wallpaper film.** Camera orbits, voice explains, nothing on screen corresponds to the words.
It passes a schema check because the schema never asked whether the pickup happened.

**The statue film.** Characters stand where they were staged, mouths closed, one arm gesture looped,
while a plot happens entirely in the audio track.

Both are now static-gate FAILs. If you find a way to pass the gate and still make either one, the fix
belongs in `scripts/preflight.py`, not in an exception here.

---

## 6. For reviewers (human or agent)

A green gate is necessary, not sufficient. Before you call a film done, answer, in `review.md`:

1. Mute the film. Can you follow it? Point to the frame that proves each turn.
2. For the three most important lines, name the frame number where the named object is visible **at its word**.
3. Name every WARN you kept and why it is not a mismatch.
4. Did you look at the finished file, not just the stills? Say what you watched.


---

## Custom Prop Contract (fw3)

- `fxProps` must use real renderer fx item names (`FX_ITEMS`: pouch, pouch_half, megaphone, sandwich, bread, rod, torch, lantern, chisel, hammer, chalk, cap, coin); raw held `fx:*` additionally allows `dried_ghast`. Unknown names FAIL instead of falling back to coin art.
- `blockProps` boxes need `tex`/`faces`/`color`, and all texture keys must exist in `scripts/mc_fx_textures.py::KEYS`. Unknown textures FAIL instead of silently flat-colouring.
- `path[].f`, `f0`, `f1` resolve `@word`/`mid`/`end` expressions in `autokey.py`; malformed shapes FAIL in `preflight.py`, `check_props.mjs`, and `autokey.py`.
- Use `templates/reusable/props.py` builders (`visible_bed`, `visible_chest`, `chest_carry_slide`, `visible_vase`, `visible_letter`, `visible_basket`, `visible_key`, `visible_ring`, `visible_rope`, `visible_ladder`, `visible_mirror`, `visible_clock`, `visible_map`).
- Named things include `cat`, `kitten`, `vase`; visible beds require real wool/blockProp geometry (no carpet-only fake beds); `BARREL_FOR_CHEST` scans `props`, `items`, `fxProps`, `blockProps`, and `held`.
- Report: `review.md` is required for fw3 and must contain card/premise, gate output, frames inspected, fixes, kept WARNs, and the 4 self-review answers.
