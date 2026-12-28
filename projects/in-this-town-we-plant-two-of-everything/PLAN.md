# Episode Plan — In This Town, We Plant Two of Everything

> **Keep this file open & filled BEFORE coding.** `scripts/reference_gate.py` (inside `preflight.py`, `ship_check.py`, `ci_gate.py`) **blocks** unfilled placeholders, unverified reference citations, cloned plots/hooks/CTAs, thin `<26`-cue / `<240`-word `16+`-shot scripts, floating lanterns, 1-block "well" puddles, blocked/teleport handoffs, cross-shot item morphs (`gold_ingot -> golden_helmet` w/o furnace/craft), ore-to-ingot skips, vanishing threats, fake shade/sun steps, dead `raw.sunDisc` w/o `raw.cycle`, air-cell `raw.fires`, uniform 90f `"wide"` `shots.json` (`--strict`/CI/ship), and Level-0 prose.
> **FIRST COMMAND (45s, fits 200k ctx):** `python3 scripts/reference_gate.py --digest` (and open >= 2 real folders + [`docs/REFERENCE_BASELINE_CARD.md`](../../docs/REFERENCE_BASELINE_CARD.md)).

## 1. Story Snapshot (fill BEFORE coding!)
- **Slug / Topic:** `in-this-town-we-plant-two-of-everything` / `in-this-town`
- **One-line premise:** the boy knocks on forty doors so the whole town plants pairs for Grandpa's field, because Grandpa's forty-year spare row fed forty families and his shaking hands stopped him this spring.
- **3-Question Retention Gimmick (MANDATORY for `simulation` & viral hooks!):**
  - **Why are they fighting / acting?:** Grandpa planted nothing this spring and the town does not know why (shot 01 hook twist).
  - **What is the goal?:** two rows of wheat in Grandpa's field before the festival, and his last seed planted by his own hands.
  - **Why keep watching?:** the blue book's names, the pig-eats-seed night failure, and whether the boy can steady Grandpa's trembling hands for the final seed.
- **Frame-0 hook (0-3s):** the boy walks the wheat rows and drops seed in pairs: "In this town, we plant two rows of wheat. Every spring — until Grandpa planted none."
- **Costly causal act:** the boy stays up all night planting alone and fails when the pigs eat the seed, then knocks on forty doors before dawn and talks the whole town into planting pairs for Grandpa's field.
- **Witness:** his sister finds him covered in dirt at the porch and carries saplings door-to-door with him; the town stands still and watches Grandpa plant the last seed.
- **Setup -> Payoff (2+):**
  1. Grandpa's muddy dawn boot and the blue book -> the boy finds the forty names and tags every pair with a family's name (shot 31).
  2. Grandpa's shaking hands -> the boy steadies them and Grandpa plants the last seed himself (shots 34-39).
  3. "we plant two rows of wheat" -> "Now I plant two rows every spring" (shots 01/40).
- **7-Beat Viral Script Chain (NEVER flat "and then" lists!):**
  - `[1] Rule hook + name (<=12w)` -> `[2] Specific numbers/stakes` -> `[3] SO/BUT/THEN causal pivots` -> `[4] 2-3 tiny quoted interrupts (2-5w)` -> `[5] Act light shift (day -> night/flashback -> day)` -> `[6] Exact-phrase power reversal` -> `[7] Visual callback/loop to Beat 1`
  - Rule: "In this town, we plant two rows of wheat. Every spring — until Grandpa planted none." Numbers: ten, three, one, none (shots 07-08); forty (shots 25/27). Pivots: BUT his hands shake (shot 17); SO I planted myself (shot 19); THEN the pigs (shot 20); THEN the knock plan (shot 26). Interrupts: "Selling his row?" (10), "You're covered in dirt." (24), "You planted for an old man?" (32). Light: day -> porch sunset (17) -> field night (19-26) -> field dawn (27-28) -> sunset (29) -> dawn payoff. Reversal: "One row is yours. One row is Grandpa's." (28). Callback: "Now I plant two rows every spring." (40).
- **Cast & scenes (>= 2 DISTINCT base zones — `-day/-night/-dawn` reskins = 1 zone! Count honestly!):** hero=`itt_kid`, grandpa=`villager_farmer`, sister=`itt_girl`, pig=`pig`. Zones: field (`organic_village`, day/night/dawn/sunset) + porch (`town_porch`, day/sunset/night) + interior (`house_interior`, day) = 3 distinct base zones, <=6 consecutive shots per set variant.

## 2. Reference Study Ledger (MANDATORY — verified against real files on disk!)
Run `python3 scripts/reference_gate.py --digest` and cite **>= 2 real folders** with a **real file name or measured metric** from inside each folder + how your ORIGINAL beat uses the craft (NEVER clone plot/title/hook/CTA!):
- [x] `topics/in-this-town/reference/monster-village-part-1/` (`ANALYSIS.md`, median shot 2.55s, 100.0% caption coverage): details planted early (ring, door, basket) return with new meaning -> the muddy dawn boot clue (shot 09) returns as the blue book and the name tags (shots 13, 31); true-Minecraft farm business (seed-carrying, pigs eating fallen seed, bonemeal) carries each try.
- [x] `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/` (`README.md`, 118.97s, 1080x1920, source/narration.md): earnest rule stated at frame 0 then earned by a costly causal act and witnessed proof, with earned silence before the payoff -> this film's blue-book silence (shot 18), night planting cost (shots 19-23), dawn knock plan (shots 27-28), and the witnessed steady-hands plant (shots 34-36).

## 3. 6-Point Baseline Scorecard (>= 5/6 or rewrite yourself — MUST match actual files!)
- [x] Frame-0 mute-readable concrete paradox (0/1): `(score 1/1)` — paired wheat rows and the twist "until Grandpa planted none" in the first 3.5s.
- [x] Real vanilla Minecraft mechanic drives joke + climax (0/1): `(score 1/1)` — wheat planting, pigs eating fallen seed, bonemeal, oaksapling carriers.
- [x] 3 physical escalating tries (no talking-head filler) (0/1): `(score 1/1)` — dawn following (11), night planting fail (19-23), forty-door planting (27-31).
- [x] Bright opening + 1.5–3.5s beat pace + >= 2 distinct base zones (0/1): `(score 1/1)` — 41 beats / 419 words (~95s), field + porch + interior zones.
- [x] Costly causal act + visible witness on screen (0/1): `(score 1/1)` — sleepless night planting + 40 dawn knocks; sister witness, town watches the last seed.
- [x] Reframed callback + earned silence (`wait 0.7–2.0`) + 1.5–2.5s breathing end (0/1): `(score 1/1)` — shot 18 silence (1.5s) and shot 31 tagging silence (1.2s); "Now I plant two rows" callback.

## 4. 7-Step Key-Verb Action Plan (Level 3–4 Only — >= 3 shot-linked rows for 12+ cues!)
Decompose every key verb (`run`, `throw`, `handoff`, `hide`, `drop`, `smelt`, `mine`, `place`, `flip`) with shot numbers matching `build_autokey.py` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md §4`):
- `(walk (01): Grandpa stands at far row -> rule spoken -> anticipation nod -> hero walks the rows dropping seed in pairs -> sun catches the paired furrows -> two straight rows behind him -> rule land)`
- `(follow (11): porch door shut -> three dawns of watching -> crouch anticipation -> hero walks Grandpa's muddy dawn path -> boot print on wet stone -> far field reached -> book clue planted)`
- `(plant (19): night field empty -> dawn deadline -> pocket-check anticipation -> boy walks the furrow scattering seed -> pigs converge on the seed -> bonemeal mess, dawn coming -> failure states the cost)`
- `(knock + carry (27): porch night dark -> sister witness -> bag-lift anticipation -> boy and sister walk dawn routes carrying saplings door to door -> forty yards answer by sunset -> pairs everywhere -> cost paid)`
- `(steady (35): Grandpa bent, trembling -> last seed in his palm -> breath anticipation -> boy kneels and steadies his hands over the furrow -> seed drops -> pairs in rows -> payoff witnessed)`

## 5. Burst Allowlist (Consequence Only — MUST match EVERY `raw.bursts` shot in autokey.json!)
- `none`

## 6. Worker Queue (Use When Available — Never Stall!)
First check (0 RPM): `export NIM_WORKER_SLOT=1` then `python3 scripts/nim_worker.py --status`
- If **READY**: batch related work into 1 scoped call using `--plan projects/in-this-town-we-plant-two-of-everything/PLAN.md`.
- If **exit 4 (`NIM_WORKER_OFFLINE`) / COOLING_DOWN / no key / auth error (`401`/`403`)**: skip the worker and **just do the step yourself**.

- [ ] **Plan/script check:** `python3 scripts/nim_worker.py --plan projects/in-this-town-we-plant-two-of-everything/PLAN.md --context projects/in-this-town-we-plant-two-of-everything/story.py --task "Score 0-6 vs docs/REFERENCE_BASELINE_CARD.md and flag Level 0-2 or unstageable beats."`
- [ ] **Batch diff / gate triage:** attach changed files or preflight log with `--plan projects/in-this-town-we-plant-two-of-everything/PLAN.md`

## 7. Fast-Model Double-Check Loop (Always Re-Run Once After Final Edit!)
- [ ] `npm run check:itt -- projects/in-this-town-we-plant-two-of-everything/narration.md` *(for `in-this-town`)*
- [ ] `python3 scripts/beatkit.py check projects/in-this-town-we-plant-two-of-everything/story.py` *(if using BeatKit)*
- [ ] `python3 scripts/preflight.py in-this-town-we-plant-two-of-everything --strict`
- [ ] `python3 scripts/test_direction.py`
- [ ] `npm run typecheck`

## 8. Critique Plan (Protect Worker RPM!)
Qwen (`nim_critic.py`) shares the **same `NVIDIA_API_KEY` pool** as `nim_worker.py` (28 RPM/key hard cap under ~30-40 RPM).
- [ ] **Draft smoke pass (0 NIM RPM):** dispatch `render-chunked-tts.yml` with `engine=edge`, `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; `skip_qwen=true` also works).
- [ ] **Agent self-critique first:** inspect **every** downloaded `sheet*.png` tile honestly and fill `review.md` (phone test + per-shot observations).
- [ ] **Optional final Qwen check:** once before final ship if RPM is free (`CRITIC_OFFLINE` exit 4 -> complete `## Offline Critic Self-Audit`).

## 9. Resume State (Update After Every Step!)
- **Last completed:** 2026-12-28 autonomous polish pass — `story.py` staging repairs (arriving/travelling walks incl. beat-40 treadmill fix, Grandpa kneels at 34 / boy steadies at 35, still-town at 36 replacing the cheer, talk pitch at 28, book-carry tagging walk at 31), rebuilt clean; preflight --strict 0 FAIL / 2 WARN; tester HTML re-exported + verified 0 FAIL / 2 WARN (accepted `knock` tester WARNs at 24/27); `review.md` rewritten from compiled-data inspection.
- **Next exact command:** owner pixel pass on `tools/tester/tester-in-this-town-we-plant-two-of-everything.html`, upgrade `review.md` to PASS if clean; dispatch CI smoke audit when the stage-step infra outage clears.
- **Open fixes / blockers:** none in gates. Known accepted WARNs: WALL_SIDE_LANTERN generator issue; tester UNSUPPORTED_TESTER_ACT knock (open_door helper).
