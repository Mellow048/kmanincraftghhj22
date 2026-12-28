# Episode Plan — My Villager Chaos Simulation: The Library Returns

> Fill §§1-5 honestly. Gates: reference_gate (inside preflight --strict), simkit cause->effect, no talk acts, >=2 skies, back-half acceleration, bursts allowlisted.

## 1. Story Snapshot (fill BEFORE coding!)
- **Slug / Topic:** `my-villager-chaos-simulation-the-library-returns` / `simulation`
- **One-line premise:** #001 tries to shelve one overdue book onto the tall return shelf; the bookcase stomp, a steal, an alley chase, an anvil bonk and a rigged TNT chest chain across the village until #005 and #003 shelve the last book together at sunrise.
- **3-Question Retention Gimmick (MANDATORY for `simulation` & viral hooks!):**
  - **Why are they fighting / acting?:** #001's overdue book must go back on the return shelf (#002 blocks every shelving) — visible trigger prop in Shots 01-02 (book high on the shelf column).
  - **What is the goal?:** Get the overdue book back on the return shelf before night — tracked live on the sim_sidebar (`Books` counter: 0 -> 1 -> 2 shelved).
  - **Why keep watching?:** escalating chain (stomp -> copy -> steal -> chase -> bonk -> rigged chest boom -> last-book chase -> karma bonk) with the winner paid off in the final 3 shots (#005 recovers it, #003 shelves it with him, #001 peeks: loop!).
- **Frame-0 hook (0-3s):** #001 walks in, stares up at the overdue book glowing on top of the tall bookshelf column, snap_zoom face — mute-readable "too tall to shelve".
- **Costly causal act:** #005 runs the night chase with the last book while the golem chases him, then hands it over so #003 can shelve it with him.
- **Witness:** the whole village group-reacts to the TNT chest (shot 13); #004 watches from the woods and gets karma-bonked (shots 11/17).
- **Setup -> Payoff (2+):**
  1. Overdue book on the tall shelf (shot 01) -> stomped down (02), stolen (07), chased (08-09), hidden in chest (10), blown up (12), last book recovered (14-16), shelved together (19).
  2. Rigged chest emerald pop (10) -> TNT boom (12) -> karma anvil on the rigger #004 (17).
  3. Woods peek idea face (04/11) -> loop peek at sunrise (20).
- **7-Beat Viral Script Chain (NEVER flat "and then" lists!):**
  - `[1] Rule hook + name (<=12w)` -> `[2] Specific numbers/stakes` -> `[3] SO/BUT/THEN causal pivots` -> `[4] 2-3 tiny quoted interrupts (2-5w)` -> `[5] Act light shift (day -> night/flashback -> day)` -> `[6] Exact-phrase power reversal` -> `[7] Visual callback/loop to Beat 1`
  - Silent film: chain carried by cards/toasts/sidebar, not narration. [1] hook: overdue book too tall (01). [2] numbers: Books 0/1/2, Chaos counter climbs. [3] pivots: SO stomp (02) BUT steal (07) THEN chase/bonk (08-09). [4] interrupts: toasts YOINK!/BONK!/KABOOM!. [5] light: day -> sunset -> night -> sunrise. [6] reversal: thief #003 becomes co-shelver (19). [7] callback: woods peek loop (04 -> 20).
- **Cast & scenes (>= 2 DISTINCT base zones — `-day/-night/-dawn` reskins = 1 zone! Count honestly!):** v001 farmer, v002 librarian, v003 butcher, v004 cleric, v005 blacksmith, golem. Zones: square (`organic_village`, day/sunset/night) + market-alley (`Stage` cobblestone lane, 65x65 ground) = 2 distinct base zones, <=6 consecutive shots per set variant (max streak 4 sunset, alley shots tagged time_skip as chase continuations).

## 2. Reference Study Ledger (MANDATORY — verified against real files on disk!)
Run `python3 scripts/reference_gate.py --digest` and cite **>= 2 real folders** with a **real file name or measured metric** from inside each folder + how your ORIGINAL beat uses the craft (NEVER clone plot/title/hook/CTA!):
- [x] `topics/in-this-town/reference/monster-village-part-1/` (`ANALYSIS.md`, median shot 2.55s, 100.0% caption coverage): planted details return with new meaning -> the overdue book is planted on the shelf (01), stolen (07), blown up (12), and finally shelved together (19); true-Minecraft business (bookshelves, chests, anvils) carries every gag.
- [x] `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/` (`README.md`, 118.97s, 1080x1920, source/narration.md): earnest premise in frame 0, costly causal act, witnessed proof, earned payoff -> silent version: book-too-tall hook (01), night chase cost (16), group witness (13), shared shelving payoff (19).

## 3. 6-Point Baseline Scorecard (>= 5/6 or rewrite yourself — MUST match actual files!)
- [x] Frame-0 mute-readable concrete paradox (0/1): `(score 1/1)` — overdue book glowing on top of the unreachable shelf, face snap at f56.
- [x] Real vanilla Minecraft mechanic drives joke + climax (0/1): `(score 1/1)` — bookshelf stomp drops the book; anvil bonks; rigged chest booms.
- [x] 3 physical escalating tries (no talking-head filler) (0/1): `(score 1/1)` — stomp (02), steal+chase+bonk (07-09), TNT chest (12), last-book chase (16).
- [x] Bright opening + 1.5–3.5s beat pace + >= 2 distinct base zones (0/1): `(score 1/1)` — 20 shots / ~52s, 2.1-3.2s each; square + market-alley zones; back half accelerates (71f avg vs 87f front).
- [x] Costly causal act + visible witness on screen (0/1): `(score 1/1)` — #005's night golem chase (16); group witness (13).
- [x] Reframed callback + earned silence (`wait 0.7–2.0`) + 1.5–2.5s breathing end (0/1): `(score 1/1)` — woods peek loop (04 -> 20) with fadeBlack; silent film uses face-snap pauses instead of `wait`.

## 4. 7-Step Key-Verb Action Plan (Level 3–4 Only — >= 3 shot-linked rows for 12+ cues!)
Decompose every key verb (`run`, `throw`, `handoff`, `hide`, `drop`, `smelt`, `mine`, `place`, `flip`) with shot numbers matching `build_autokey.py` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md §4`):
- `(stomp (02): book gleaming on shelf top -> #001 under it -> crouch anticipation -> stomp the bookshelf column -> book drops to the ground -> #001 grabs it -> shelving chain starts)`
- `(steal (07): #003 hidden at woods edge -> #002 holding the big book -> crouchRun anticipation -> snatch on the reach -> #002 doubleTake shock -> #003 bolts with the book -> alley chase (08))`
- `(chase + bonk (08-09): book in #003's hands -> #002 sprinting behind -> whip pan -> anvil falls from the awning -> BONK + shake -> #002 dizzy -> chest hide (10))`
- `(boom (12): rigged chest closed -> #003 opens it -> reach anticipation -> TNT pop + boom + shake -> jaw_scream -> group mourns (13) -> last book hunt (14))`
- `(shelve together (19): #005 holding the last book -> #003 beside the shelf -> reach anticipation -> handoff at f24 -> both thumbsUp/bounce -> BOOKS counter hits 2 -> payoff)`

## 5. Burst Allowlist (Consequence Only — MUST match EVERY `raw.bursts` shot in autokey.json!)
- `shot 02: stomp_tree_drop book-drop burst on impact (cause: book lands)`
- `shot 03: pickup_and_eat crumb burst on grab (cause: book picked up)`
- `shot 06: stomp_tree_drop big-book burst on impact (cause: book lands)`
- `shot 09: anvil_bonk_drop burst on bonk (cause: anvil hits #002)`
- `shot 12: chest_surprise TNT burst + boom on open (cause: rigged chest explodes)`
- `shot 15: stomp_tree_drop last-book burst on impact (cause: book lands)`
- `shot 17: anvil_bonk_drop burst on bonk (cause: karma anvil hits #004)`
- `shot 18: pickup_and_eat crumb burst on grab (cause: last book recovered)`

## 6. Worker Queue (Use When Available — Never Stall!)
First check (0 RPM): `export NIM_WORKER_SLOT=1` then `python3 scripts/nim_worker.py --status`
- If **READY**: batch related work into 1 scoped call using `--plan projects/my-villager-chaos-simulation-the-library-returns/PLAN.md`.
- If **exit 4 (`NIM_WORKER_OFFLINE`) / COOLING_DOWN / no key / auth error (`401`/`403`)**: skip the worker and **just do the step yourself**.

- [ ] **Plan/script check:** `python3 scripts/nim_worker.py --plan projects/my-villager-chaos-simulation-the-library-returns/PLAN.md --context projects/my-villager-chaos-simulation-the-library-returns/story.py --task "Score 0-6 vs docs/REFERENCE_BASELINE_CARD.md and flag Level 0-2 or unstageable beats."`
- [ ] **Batch diff / gate triage:** attach changed files or preflight log with `--plan projects/my-villager-chaos-simulation-the-library-returns/PLAN.md`

## 7. Fast-Model Double-Check Loop (Always Re-Run Once After Final Edit!)
- [ ] `python3 scripts/preflight.py my-villager-chaos-simulation-the-library-returns --strict`
- [ ] `python3 scripts/test_direction.py`
- [ ] `npm run typecheck`

## 8. Critique Plan (Protect Worker RPM!)
Qwen (`nim_critic.py`) shares the **same `NVIDIA_API_KEY` pool** as `nim_worker.py` (28 RPM/key hard cap under ~30-40 RPM).
- [ ] **Draft smoke pass (0 NIM RPM):** dispatch `render-chunked-tts.yml` with `engine=edge`, `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; `skip_qwen=true` also works).
- [ ] **Agent self-critique first:** inspect **every** downloaded `sheet*.png` tile honestly and fill `review.md` (phone test + per-shot observations).
- [ ] **Optional final Qwen check:** once before final ship if RPM is free (`CRITIC_OFFLINE` exit 4 -> complete `## Offline Critic Self-Audit`).

## 9. Resume State (Update After Every Step!)
- **Last completed:** 2026-12-28 autonomous polish pass — posterity repair in `anim/build_autokey.py` (all `golden_apple` book stand-ins replaced with real `book` props, #003 visibly carries the big book into both chest shots, page-dust/parchment burst colours), rebuilt; `preflight.py --strict` = 0 FAIL / 1 WARN (`zod` unavailable locally); tester HTML re-exported + verified 0 FAIL / 0 WARN; `review.md` rewritten from compiled-data inspection. Earlier camera pass (allow_pan bake tag + move rotation) stands.
- **Next exact command:** owner pixel pass on `tools/tester/tester-my-villager-chaos-simulation-the-library-returns.html` (meme decals especially), upgrade `review.md` to PASS if clean; CI smoke needs a silent/no-TTS engine path in `render-chunked-tts.yml` (current audit run 52221464171 failed at TTS generation — pipeline limitation).
- **Open fixes / blockers:** none in gates. Pipeline: no silent engine in the render workflow yet.
