# Episode Plan — In This Town, My Dog Always Finds Me

> **Keep this file open & filled BEFORE coding.** `scripts/reference_gate.py` (inside `preflight.py`, `ship_check.py`, `ci_gate.py`) **blocks** unfilled placeholders, unverified reference citations, cloned plots/hooks/CTAs, thin `<26`-cue / `<240`-word `16+`-shot scripts, floating lanterns, 1-block "well" puddles, blocked/teleport handoffs, cross-shot item morphs (`gold_ingot -> golden_helmet` w/o furnace/craft), ore-to-ingot skips, vanishing threats, fake shade/sun steps, dead `raw.sunDisc` w/o `raw.cycle`, air-cell `raw.fires`, uniform 90f `"wide"` `shots.json` (`--strict`/CI/ship), and Level-0 prose.
> **FIRST COMMAND (45s, fits 200k ctx):** `python3 scripts/reference_gate.py --digest` (and open >= 2 real folders + [`docs/REFERENCE_BASELINE_CARD.md`](../../docs/REFERENCE_BASELINE_CARD.md)).

## 1. Story Snapshot (fill BEFORE coding!)
- **Slug / Topic:** `in-this-town-my-dog-always-finds-me` / `in-this-town`
- **One-line premise:** A kid who fed a stray dog one bone is followed everywhere by the tamed wolf, which teleports to him whenever he is left twelve steps behind; after he breaks Dad's prize pumpkin he hides three times in vain, then carries the pumpkin openly across the square and walks home with the dog at his heels.
- **3-Question Retention Gimmick (MANDATORY for `simulation` & viral hooks!):**
  - **Why are they fighting / acting?:** The kid broke Dad's prize pumpkin (shot 13); every hide spot is a failed escape from confessing, and the dog's teleporting keeps blowing his cover (shots 15-21).
  - **What is the goal?:** Get home and face Dad with the broken pumpkin in his hands (shots 23-26) — tracked on screen by the carried pumpkin itself.
  - **Why keep watching?:** Will Dad forgive him, and will the dog ever stop popping up beside him? Paid off at shots 28-31, where the dog walks the lane instead.
- **Frame-0 hook (0-3s):** A kid double-takes at his dog, which is sitting right beside him by the well — the dog was twelve steps behind a second ago. Mute-readable paradox: "how did the dog get there?"
- **Costly causal act:** After three failed hides, the kid picks up the broken prize pumpkin and carries it slowly across the whole square in front of everybody (shots 23-24), then hands it to Dad himself (shot 26).
- **Witness:** The farmer sees the pumpkin and asks about it in the square (shot 25); his sister corroborates the walk home (shot 30); Dad receives the pumpkin at the porch (shots 26-29).
- **Setup -> Payoff (2+):**
  1. One bone fed behind the bakery (shot 03) -> the stray dog bonds, teleports after him all film, then walks beside him (shots 31, 35-36)
  2. Prize pumpkin on the porch table + "Don't touch that pumpkin, son." (shots 06-07) -> it falls (13), is carried back across the square (24), handed to Dad (26)
  3. Hide by the well, dog already sitting there (shots 15-16) -> the confession walk retraces the same square openly (24)
  4. "My dog finds me every time" (shot 01) -> "Biscuit still finds me. I just walk home first." (shot 35)
- **7-Beat Viral Script Chain (NEVER flat "and then" lists!):**
  - `[1] Rule hook + name (<=12w)` -> "In this town, my dog always finds me." (shot 01) `[2] Specific numbers` -> twelve steps (02), three springs (06), three steps (20) `[3] SO/BUT/THEN pivots` -> So I hid (15/23), But he needed me (22) `[4] 2-3 tiny quoted interrupts` -> "Don't touch that pumpkin, son." / "How did he-" / "Is that the prize pumpkin?" (shots 07, 18, 25) `[5] Act light shift` -> bright day (01-19) -> sunset square/porch (20-33) -> dawn (34-37) `[6] Exact-phrase power reversal` -> "always finds me" becomes "I just walk home first" (35) `[7] Visual callback/loop` -> dog beside the kid by the well (01) returns as the dog walking beside him at dawn (31/36)
- **Cast & scenes (3 distinct base zones — `-day/-night/-dawn` reskins = 1 zone! Count honestly!):** hero=`itt_kid`, dad=`itt_dad`, sister=`itt_girl`, dog=`stray_dog` (wolf), farmer=`villager_farmer`, librarian=`villager_librarian`. Scenes: `square_day` organic_village day (shots 01,02,04,05,08,09,15,16), `bakery_interior_day` house_interior day (03,10,17,18,19), `porch_day` town_porch day (06,07,11,12,13,14), `porch_sunset` town_porch sunset (20,21,22,23,26,27,28,29), `porch_night` town_porch night (33), `square_sunset` organic_village sunset (24,25,30,31,32), `square_dawn` organic_village sunset/dawn (34,35,36,37). Base zones: organic_village, house_interior, town_porch = 3 distinct base zones. No run over 4 consecutive shots on one set.

## 2. Reference Study Ledger (MANDATORY — verified against real files on disk!)
Run `python3 scripts/reference_gate.py --digest` and cite **>= 2 real folders** with a **real file name or measured metric** from inside each folder + how your ORIGINAL beat uses the craft (NEVER clone plot/title/hook/CTA!):
- [x] `topics/in-this-town/reference/monster-village-part-1/` (`ANALYSIS.md`, 175.0s, median shot 2.55s, 67 detected cuts): borrowed craft only — daylight premise legible in the opening image before any explanation, and planted details that later return reframed with new meaning; applied here as the dog-already-beside-him opening image reframed when Biscuit walks the lane instead of popping up.
- [x] `topics/in-this-town/reference/creeper-parents/` (`ANALYSIS.md`, 100.4s, median shot 2.03s, start luma 152.5): borrowed craft only — a real vanilla mob behaviour gag readable in the first frame (their creepers have no arms and fear cats) carried by repeated physical tries; applied here as the tamed wolf teleporting after its owner driving three escalating hide-and-seek tries on screen.
- [x] `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md` section 4 seven-step verb decomposition and section 6 handoff staging): borrowed craft only — decompose every key verb before staging and present the pumpkin handoff at chest height with a visible switch of hands; no plot, prop, character or line copied.

## 3. 6-Point Baseline Scorecard (>= 5/6 or rewrite yourself — MUST match actual files!)
- [x] Frame-0 mute-readable concrete paradox (0/1): (1/1) — kid double-takes at the dog sitting beside him by the well in bright daylight (shot 01)
- [x] Real vanilla Minecraft mechanic drives joke + climax (0/1): (1/1) — tamed wolf teleporting to its owner when left twelve steps behind drives the comedy hides and the walk-instead-of-pop climax
- [x] 3 physical escalating tries (no talking-head filler) (0/1): (1/1) — hide by the well (15), hide in the bakery (17), hide by the porch post (20), each failing on screen
- [x] Bright opening + 1.5–3.5s beat pace + >= 2 distinct base zones (0/1): (1/1) — bright day opening at 331 words / 37 beats (~75s), zones listed in section 1
- [x] Costly causal act + visible witness on screen (0/1): (1/1) — carrying the broken prize pumpkin across the square in front of the farmer and his sister (24), then handing it to Dad (26)
- [x] Reframed callback + earned silence (`wait 0.7–2.0`) + 1.5–2.5s breathing end (0/1): (1/1) — the dog walks instead of popping up (31/35), silences at shots 22 and 27, dawn walk-home final image held (34-37)
- **Total: 6/6**

## 4. 7-Step Key-Verb Action Plan (Level 3–4 Only — >= 3 shot-linked rows for 12+ cues!)
Decompose every key verb (`run`, `throw`, `handoff`, `hide`, `drop`, `smelt`, `mine`, `place`, `flip`) with shot numbers matching `build_autokey.py` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md §4`):
- `drop the pumpkin (13): prev state kid reaches for the prize pumpkin -> stimulus one step back into the porch table -> anticipation lean and recoil -> motion pumpkin tossed down to the porch stones -> contact pumpkin lands at his feet on the word Thump -> consequence kid and Dad stare at it -> persistent state guilty kid snatches it back up (14)`
- `hide by the well (15): prev state kid clutching the broken pumpkin at the porch -> stimulus porch door behind him -> anticipation bolt across the square -> motion run from far_left to the well_front spot and sink down -> contact stops by the well stones with the pumpkin set down -> consequence dog is already beside him (16) -> persistent state first hiding spot blown`
- `hide in the bakery (17): prev state kid shaken after the well fail -> stimulus Dad inside the bakery -> anticipation duck down out of sight -> motion crouch low behind Dad -> contact stops right behind him -> consequence Dad stops mid sentence at the dog (18) -> persistent state kid caught hiding in his own bakery`
- `carry the pumpkin home (24): prev state kid resigned at the porch (22) -> stimulus realization he needed me -> anticipation picks the pumpkin up off the table (23) -> motion slow walk across the whole square -> contact stops in front of the witnesses -> consequence farmer calls out the prize pumpkin (25) -> persistent state kid committed, no more hiding`
- `handoff to Dad (26): prev state kid holding the pumpkin at chest height -> stimulus Dad facing him on the porch -> anticipation both hands present it -> motion reach and switch on the spoken word Sorry -> contact pumpkin leaves kid hands into Dad hands -> consequence kid empty-handed and exposed -> persistent state transfer complete for the mercy beat (28)`
- `dog walks beside him (31): prev state dog lands beside the kid all film -> stimulus kid finally walking home openly -> anticipation dog trots in from the lane edge -> motion full walk across the square at the kid heels -> contact dog settles beside him looking at him -> consequence Dad hands over warm bread (32) -> persistent state walking-together routine replaces popping up`

## 5. Burst Allowlist (Consequence Only — MUST match EVERY `raw.bursts` shot in autokey.json!)
Reconciled against `anim/autokey.json` after the BeatKit build (2026-12-28): exactly one burst shot, consequence only.
- Shot 05 (`dig_dirt`, f12, 12 particles): Biscuit digs the librarian's lost book out of the hay — brown dirt burst exactly on the dig-out moment.

## 6. Worker Queue (Use When Available — Never Stall!)
First check (0 RPM): `export NIM_WORKER_SLOT=1` then `python3 scripts/nim_worker.py --status`
- Result 2026-12-28: `WORKER_STATUS: OFFLINE slot=1 keys_configured=0` — no key configured, so the worker is skipped and every step below is done directly (relaxed no-lockout fallback). No NIM RPM spent.

- [ ] **Plan/script check:** `python3 scripts/nim_worker.py --plan projects/in-this-town-my-dog-always-finds-me/PLAN.md --context projects/in-this-town-my-dog-always-finds-me/story.py --task "Score 0-6 vs docs/REFERENCE_BASELINE_CARD.md and flag Level 0-2 or unstageable beats."` (skipped: worker offline, self-audit instead)
- [ ] **Batch diff / gate triage:** attach changed files or preflight log with `--plan projects/in-this-town-my-dog-always-finds-me/PLAN.md` (skipped: worker offline)

## 7. Fast-Model Double-Check Loop (Always Re-Run Once After Final Edit!)
- [ ] `npm run check:itt -- projects/in-this-town-my-dog-always-finds-me/narration.md` *(for `in-this-town`)*
- [ ] `python3 scripts/beatkit.py check projects/in-this-town-my-dog-always-finds-me/story.py` *(if using BeatKit)*
- [ ] `python3 scripts/preflight.py in-this-town-my-dog-always-finds-me --strict`
- [ ] `python3 scripts/test_direction.py`
- [ ] `npm run typecheck`

## 8. Critique Plan (Protect Worker RPM!)
Qwen (`nim_critic.py`) shares the **same `NVIDIA_API_KEY` pool** as `nim_worker.py` (28 RPM/key hard cap under ~30–40 RPM).
- [ ] **Draft smoke pass (0 NIM RPM):** dispatch `render-chunked-tts.yml` with `engine=edge`, `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; `skip_qwen=true` also works).
- [ ] **Agent self-critique first:** inspect **every** downloaded `sheet*.png` tile honestly and fill `review.md` (phone test + per-shot observations).
- [ ] **Optional final Qwen check:** once before final ship if RPM is free (`CRITIC_OFFLINE` exit 4 -> complete `## Offline Critic Self-Audit`).

## 9. Resume State (Update After Every Step!)
- **Last completed:** `story.py` written (37 beats) and built (`beatkit build` OK, safecraft write-gate clean); `preflight.py --strict` = 0 FAIL (1 accepted WARN: generator `WALL_SIDE_LANTERN` on the house_interior set, seed-independent); `check_itt` advisory = 0 FAIL / 1 WARN (11 short quoted lines incl. whispers); `test_direction.py` = 236 passed / 6 failed, all 6 pre-existing framework-fixture failures (identical with this slug removed — sandbox lacks `mc-assets/`/`node_modules/`). Section 5 reconciled: single consequence burst on shot 05 (`dig_dirt`).
- **Next exact command:** `python3 scripts/tester.py in-this-town-my-dog-always-finds-me --copy --raw --build-only` (browser preview gate), then per-shot visual self-audit in `review.md`; final render via CI `render-chunked-tts.yml` (`audit_only=true` smoke first, 0 NIM RPM; worker offline).
- **Open fixes / blockers:** worker offline (no keys; self-audit path). Sandbox has no `mc-assets/` extraction or `node_modules/`, so `typecheck` and texture staging run in CI; tester `--raw` export is the local preview path.
