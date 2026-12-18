# DIRECTOR-CONTRACT.md — The 12 Laws, the One-Pass Workflow, and the Machine-Checked Gates

> ## 🛑 DO NOT RENDER ON THE LAPTOP — even on arena.ai, render in GitHub Actions.
> No local MP4/Chromium renders, local Chatterbox/TTS synthesis, local mixes, or local smoke/stage loops. Dispatch `render.yml`, `render-chunked-tts.yml`, `clone-voice.yml`, `tts.yml`, `qwen-critic.yml` on GitHub Actions. Local machines are for text/code edits, static `preflight.py`/`test_direction.py`, and git.

> **Voice default:** Cloned Chatterbox TTS (`assets/voice/clone-this-ref.mp3`; 1.15x; ~0.04s internal pauses; 0.2s sentence pause; exag 0.35; loudnorm `I=-15:TP=-1.5:LRA=9`). Edge TTS is legacy explicit `--engine` fallback only — never use it for new films.
> **Director review gate before Qwen (mandatory):** the director owns the work and must personally review every worker response, the final `git diff`, every prior Qwen defect fix, available CI smoke artifact sheets, `review.md`, and local static-gate output before pushing/dispatching to Qwen. Never paste worker output blindly; Qwen is a second critic, not the author/editor.
> **Fast mini-worker workflow (worker-first default for ALL agents):** Read [DIRECTOR-WORKER-WORKFLOW.md](DIRECTOR-WORKER-WORKFLOW.md) and use the [mini-worker skill](../../skills/mini-worker/SKILL.md). Every agent/subagent calls `scripts/nim_worker.py` **before** scanning multiple files, reviewing a diff/gate failure, or drafting edits/checklists (skip only 1-line lookups or vision frames), then verifies the reply against the files. Director (DeepSeek) owns edits; max 2 sessions × 1 worker stream, pinned via `NIM_WORKER_SLOT=1|2` or `--slot 1|2` (subagents inherit the session slot, serial calls only), default thinking-enabled Lightning 30B A3B `think`/`deep`, Bolt E4B `fast` only for trivial mechanical tasks, shared limiter 8 RPM/key worker + 25 RPM Qwen inside a 28 RPM/key hard cap. Worker and Qwen prompts say THINK FIRST and are injected with the live shared RPM budget (`nim_ratelimit.budget_line()`). Workers are text/code helpers, never vision gate replacements.
> **Second critic:** CI runs `scripts/nim_critic.py <slug>` (Qwen `qwen/qwen4-35b-a3b`, all smoke sheets batched ≤4 images/request because NIM rejects 5+ images, thinks briefly with `reasoning_effort="low"` + ~60-word batch / ~100-word final reasoning cap and live RPM-budget prompt, strict fail-closed batch parsing, waitlist at 25 RPM inside a shared 28 RPM/key limiter; render workflows require PASS and fail closed on WAITLISTED). It is an adversarial non-yesman: it embeds the owner reference standard + reference narration and requires `reference_floor`; a generic or below-reference story always FAILs (`[STORY]`), any batch visual defect blocks PASS, PASS evidence must cite batch-observed shots, and a PASS without a studied, at-or-above floor, a substantive `devils_advocate` case against passing, or >=3 shot-cited `evidence` entries from distinct real shots is rejected as a critic error. **Send work via CI:** push `main` + dispatch `render-chunked-tts.yml`/`render.yml`, or critique-only `qwen-critic.yml`; local `--dry-run` validates only, and live local diagnosis uses `--audit-dir` on extracted CI smoke sheets. Keys come from GitHub secrets `NVIDIA_API_KEY` / `NVIDIA_API_KEY_2` or gitignored `.env`; never commit/print them.
> **Hook camera:** `cam_director.py` clamps zoom-in to `1.45x` normal / `1.40x` + `size<=0.90` + `fov>=34°` for hook/first-3s shots; opt out only with `"allow_zoom": true`. `preflight.py` reports `HOOK_OVERZOOM`.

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
6. **Frames.** `npm run smoke -- <CompId>` (default scale 0.5) renders every shot into **2x2** annotated contact sheets (`out/smoke/<slug>/sheet.png`, `sheet_2.png`...) with spoken `narration.md` text plus up to 3 weighted event/@word anchor frames per shot (cuts, waves, pickups, handoffs, drops, shatter, acts) clamped to plan shot bounds. Look at every fresh sheet/tile, then for every line ask the question the gate cannot ask: *is the named thing on screen and readable at phone size at its word?* Fix, re-run, look again. `audit_manifest.json` records `scale`, `tileWidth`/`tileHeight`, `cols`/`perSheet`, and per-frame `{shotId, frame, meta, file, anchor}`; ship/CI gates require scale >= 0.4, tile short side >= 400px, 2x2 sheets, fresh files vs `direction.json`, every shot covered, and full coverage (old 4x4/stale/partial manifests are rejected). Never report a link for a film you have not looked at.
7. **Render on Actions only.** Full or patched ranges (`patch_glue.py`). Keep the owner's machine idle. Both `render.yml` and `render-chunked-tts.yml` re-run `test_direction.py`, preflight, typecheck/check, smoke at scale 0.5, `scripts/ci_gate.py` (visual audit + per-shot review), and the **Qwen second critic** (`scripts/nim_critic.py`; fails closed on invalid/truncated/timeout/429, prints `WAITLISTED` without API calls when another review holds the slot) on the runner before planning/rendering. `render-chunked-tts.yml` also synthesizes narration with the default cloned Chatterbox TTS (`speed` 1.15, `sentence_pause` 0.20, `exaggeration` 0.35).
8. **Review file.** Write `projects/<slug>/review.md` (mandatory for `frameworkVersion >= 3`; `ship_check.py` and CI `ci_gate.py` block shipping without it) with the card/premise, the gate output (`0 FAIL`), the frames/smoke sheets you actually inspected, the fixes you made, every WARN you kept and why, and answers to the four self-review questions. Required keywords per section: `card`/`premise`, `preflight`/`gate`, `frame`/`smoke`/`sheet`, `fix`/`rework`, `warn`, `mute`/`at its word`/`watched`. For fw3 also add one concrete evidence line per shot (`- [01] ...` or `01: ...`) with at least 5 substantive words describing what is visibly on screen at the cue; range-only rows/tables (`[01-05]`, `| 01–05 |`) do NOT satisfy the per-shot gate.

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
| `PICKUP_UNANIMATED` / `PICKUP_TIMING` | Narration says picked/grabbed/took but nothing is picked up, or it is held from frame 0 / keyed far from the word | Add a real held gain (`f > 0`), raw item pickup/move, or moving blockProp keyed within -10..+36 frames of the cue word |
| `HANDOFF_UNANIMATED` / `HANDOFF_TIMING` | Narration says gave/handed/passed but no giver→receiver transfer happens near the word | Key held loss on giver + held gain on receiver (or a blockProp path between visible actors) on the word; idiom "gave a small wave" is skipped |
| `DROP_UNANIMATED` / `DROP_TIMING` | Narration says dropped/tossed/threw but no held loss or falling item/landing exists near the word | Key held loss or raw item with `from`/`land`/`f`/`toss` so the landing matches the cue word |
| `PROMISE_UNANIMATED` / `PROMISE_TIMING` | Narration promises a theft/hiding/missing change with zero physical state changes near that word | Animate the exact hide/steal/vanish with held/item/prop/figure/wave changes timed to the word (no "believe me bro") |
| `MONTAGE_SINGLE_BEAT` | "all day long" / "every day" plays over one unchanged camera setup | Add `sub_shots`/`cam.shots` with >=2 distinct setups, or tag `"montage"` with >=2 visual beats |
| `WAVE_POP_OFFSCREEN` | Staged wave pops cells entirely outside the camera view (e.g. offscreen rose pop after a cut) | Move popped cells into frame or keep the camera framed on the pop |
| `MISSING_NARRATED_PROP` (`paper_bird`/`rose`/etc.) | Named object is absent or a generic substitute (plain `paper` for paper bird, plain poppy for rose) | Use matching asset/group: `visible_paper_bird(...)`, `visible_rose_bush(...)`, real mob/prop/block; tags count, wrong-generic doesn't |
| `VISUAL_AUDIT_*` / `STALE VISUAL AUDIT` / `INCOMPLETE VISUAL AUDIT` | Smoke sheets/manifest missing, stale vs direction, generated at legacy low scale/4x4, tiles missing, or shots not covered | Re-run `npm run smoke -- <CompId>` at default scale 0.5 (no `--quick`/`--shots`) and inspect every fresh sheet |
| `REVIEW_MISSING_PER_SHOT_EVIDENCE` / `REVIEW_WEAK_PER_SHOT_EVIDENCE` | fw3 review.md lacks a concrete line per shot or line has <5 substantive words | Add `- [NN] <what is visibly on screen at the cue>` for every shot (range tables don't count) |
| `HOOK_OVERZOOM` | Hook / first-3s camera opens/ends too tight (`size frac > 0.90`, `fov < 34°`, or zoom ratio `> 1.40x`) | Keep the hook readable with full/medium/two-shot framing; widen `fov` or reduce `sizeTo`/`size`. Only use `"allow_zoom": true` for an intentional closeup and say why in `review.md` |
| `QWEN_CRITIC FAIL` / `CRITIC_ERROR` | Qwen saw a blocking visual/code defect, or the critic failed closed (timeout/429/truncated/invalid JSON/missing reference floor/thin or missing `devils_advocate`/missing, vague, non-distinct or invented-shot `evidence`) | Read `out/qwen-critic/<slug>.json` artifact, fix the listed shot/frame/code, re-run; never bypass a fail-closed error. `[STORY]` means the premise/act/payoff is below the owner reference — rewrite the story, do not stage around it. `WAITLISTED` means another critic review is active — do not spend RPM |
| Edge TTS selected | `tts.py` should default to cloned Chatterbox; legacy fallback requires explicit `--engine edge` | Remove `--engine edge` and let the runner synthesize with `--engine clone` (default) |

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
- Named things include `cat`, `kitten`, `vase`, `paper_bird`, `rose`; visible beds require real wool/blockProp geometry (no carpet-only fake beds); `BARREL_FOR_CHEST` scans `props`, `items`, `fxProps`, `blockProps`, and `held`.
- Report: `review.md` is required for fw3 and must contain card/premise, gate output, frames inspected, fixes, kept WARNs, the 4 self-review answers, and one concrete `- [NN] ...` evidence line per shot (>=5 substantive words); range-only shot tables fail.
