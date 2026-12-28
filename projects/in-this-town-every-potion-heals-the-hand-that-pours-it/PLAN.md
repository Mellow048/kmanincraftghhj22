# Episode Plan — In This Town, Every Potion Heals the Hand That Pours It

> **Keep this file open & filled BEFORE coding.** `scripts/reference_gate.py` (inside `preflight.py`, `ship_check.py`, `ci_gate.py`) **blocks** unfilled placeholders, unverified reference citations, cloned plots/hooks/CTAs, thin `<26`-cue / `<240`-word `16+`-shot scripts, floating lanterns, 1-block "well" puddles, blocked/teleport handoffs, cross-shot item morphs (`gold_ingot -> golden_helmet` w/o furnace/craft), ore-to-ingot skips, vanishing threats, fake shade/sun steps, dead `raw.sunDisc` w/o `raw.cycle`, air-cell `raw.fires`, uniform 90f `"wide"` `shots.json` (`--strict`/CI/ship), and Level-0 prose.
> **FIRST COMMAND (45s, fits 200k ctx):** `python3 scripts/reference_gate.py --digest` (and open >= 2 real folders + [`docs/REFERENCE_BASELINE_CARD.md`](../../docs/REFERENCE_BASELINE_CARD.md)).

## 1. Story Snapshot (fill BEFORE coding!)
- **Slug / Topic:** `in-this-town-every-potion-heals-the-hand-that-pours-it` / `in-this-town`
- **One-line premise:** Apprentice healer Nico pours healing potions on hurt patients, but every pour heals Nico instead — his bandaged thumb, knee and elbow fall off healed while Baker, Odo and his sister Mina stay hurt, until he wedges his last bottle on a cart plank and lets Mina pour it herself. (Original vs `memory/USED_PREMISES.md` + `projects/` list: not bell/homecoming, not flower-except-me, not apology-growth, not lie-house, not promise-glass, not trade-chicken, not lantern-truth, not red-door, not golem-steals, not flooded-village, not nobody-grass.)
- **3-Question Retention Gimmick (MANDATORY for `simulation` & viral hooks!):**
  - **Why are they fighting / acting?:** The noon raid bell (shot 23) — creepers rush the west gate and blow Mina's medicine cart apart (shot 25).
  - **What is the goal?:** Heal Mina's cut leg with the last of 3 daw-brewed bottles before her shaking fingers spill it empty (bottle level falls 100→68→45→25→8% across shots 14/16/20/26).
  - **Why keep watching?:** Every pour heals the wrong person — will Nico ever let go of the bottle? Paid off when he steps back empty-handed (shot 50) and Mina pours herself (shot 51).
- **Frame-0 hook (0-3s):** Three-quarter daylight clinic shot: Nico pours a pink splash potion over Baker's burned hand and pink sparkles land on Nico's own bandaged thumb instead. A 9-year-old draws it with zero text; line 1 is the paradox.
- **Costly causal act:** Nico wedges the last spare bottle upright on a cart plank, lifts Mina's shaking fingers onto its neck, holds only the plank, and steps back — spending the dose meant for the cracked gate golem while Master Pell watches (shots 47–50).
- **Witness:** Master Pell (whose own bandaged finger heals when he grabs the neck, shots 42–45) and the cracked-arm gate golem (shot 28, sling payoff shot 54).
- **Setup -> Payoff (2+):**
  1. Nico's bandaged thumb (shot 07) falls off healed over Baker (shots 12–13); knee (14) over Odo (15); elbow (26) over Mina (35) -> triple pattern proves the rule before the turn.
  2. Mina steadies Nico's bottles from underneath at home, fingers never shaking (shot 20) -> her fingers tip the bottle herself while Nico only holds the plank (shots 47–51).
  3. Master Pell nurses one bandaged finger all morning (shot 21) -> his finger heals when he grabs the neck (shots 42–43), converting the witness on-screen.
  4. Three pink bottles brewed at dawn (shot 04); pink level drops every pour -> nearly-empty bottle hung by the clinic door (shot 56) as the new ritual's sign.
- **7-Beat Viral Script Chain (NEVER flat "and then" lists!):**
  - `[1] Rule hook + name (<=12w)` "In this town, every potion heals the hand that pours it." (11w) -> `[2] Specific numbers/stakes` three bottles at dawn, one spare, bottle % falling -> `[3] SO/BUT/THEN causal pivots` So I tipped… / But pain shook her now / Then he stepped back too / Then Mina tore her old bandage -> `[4] 2-3 tiny quoted interrupts` "Pourer heals. Patient waits." / "I can't pour it, Nico." / "I will pour it better." -> `[5] Act light shift (day -> night/flashback -> day)` clinic day -> gate/cart sunset raid -> clinic next morning (time_skip shot 60) -> `[6] Exact-phrase power reversal` "Pourer heals. Patient waits." (shot 16, law imposed) -> patients hold their own bottle (shot 61, law inverted) -> `[7] Visual callback/loop to Beat 1` final clinic three_quarter reframes shot 01's stall, bottle now in the patient's hand.
- **Cast & scenes (>= 2 DISTINCT base zones — `-day/-night/-dawn` reskins = 1 zone! Count honestly!):** Cast (unique real presets): hero=`itt_hero`, girl/Mina=`itt_girl`, pell=`villager_cleric`, baker=`villager_butcher`, odo=`villager_farmer`, golem=`iron_golem`, creeper=`creeper` (no arms — vanilla anatomy). Zones: `clinic`+`market` = organic_village (1 base zone, seeds 19/27), `home` = house_interior (2), `gate`+`cart` = town_porch sunset (3). Scene names rotate every 1–4 beats; max run 4 consecutive same set (shots 60–63 clinic loop).
## 2. Reference Study Ledger (MANDATORY — verified against real files on disk!)
Run `python3 scripts/reference_gate.py --digest` and cite **>= 2 real folders** with a **real file name or measured metric** from inside each folder + how your ORIGINAL beat uses the craft (NEVER clone plot/title/hook/CTA!):
- [x] `topics/in-this-town/reference/monster-village-part-1/` (`source/narration.md`, 74 cues / 713 words per digest): borrow Frame-0 daylight paradox + recurring clue callbacks re-framed later (outward-door-bar craft) — here the bandage-fall gag recurs and the final stall framing re-frames shot 01. Original bottle-rule plot only.
- [x] `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/` (`HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md`, 118.97s / 36 cues / 495 words; `wait 2.0` mercy hold; impact-timing tint on the exact word): borrow earned causal arc (outsider → tries → costly visible act → witness → proportionate mercy), bandage-drop timed ON the sparkle word, and 1.3s/0.8s/1.6s earned silences. Never copy flower/mud/golem-shoulder plot.
- [x] `topics/in-this-town/reference/creeper-parents/` (`source/narration.md`, 50 cues / 402 words): borrow vanilla mob anatomy discipline (creeper has NO arms in shot 25/26 staging notes) and mob-rule-as-climax structure. Original potion-plank climax only.

## 3. 6-Point Baseline Scorecard (>= 5/6 or rewrite yourself — MUST match actual files!)
- [x] Frame-0 mute-readable concrete paradox (0/1): `(score 1)` shot 01 three_quarter: pour lands on Nico's bandaged thumb, Baker's burn unchanged.
- [x] Real vanilla Minecraft mechanic drives joke + climax (0/1): `(score 1)` splash_potion heal sparkles + creeper boom destroying the cart (persisting wreck/cart set) drive every gag and the climax.
- [x] 3 physical escalating tries (no talking-head filler) (0/1): `(score 1)` Baker pour (11–13), Odo pour (14–15), Mina pour (34–36), Pell grab (41–43) — four tries, each failing for the rule's own reason.
- [x] Bright opening + 1.5–3.5s beat pace + >= 2 distinct base zones (0/1): `(score 1)` 63 beats / 514 words ≈117s at 264 WPM in `narration.md`; zones clinic/market/home/gate/cart above.
- [x] Costly causal act + visible witness on screen (0/1): `(score 1)` shots 47–50 (plank wedge, hands off, step back, last dose to Mina not the golem); witnesses Pell (42–45) + golem (28/54).
- [x] Reframed callback + earned silence (`wait 0.7–2.0`) + 1.5–2.5s breathing end (0/1): `(score 1)` silence beats 37 (1.3s), 40 (0.8s), 50 (0.8s), final hold 63 (1.6s); loop reframes shot 01.

## 4. 7-Step Key-Verb Action Plan (Level 3–4 Only — >= 3 shot-linked rows for 12+ cues!)
Decompose every key verb (`run`, `throw`, `handoff`, `hide`, `drop`, `smelt`, `mine`, `place`, `flip`) with shot numbers matching `build_autokey.py` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md §4`):
- (pour (11): prev Baker's burned hand shaking -> stimulus Nico lifts bottle 1 -> anticipation tilt on "tipped" -> motion stream + sparkles -> contact on Nico's thumb (12) -> consequence cut closes, burn stays (13) -> persistent bandage on ground, bottle level 88%)
- (pour (34): prev Mina seated, leg cut, bottle at 68% -> stimulus Nico retakes control (32–33) -> anticipation slow tilt on "poured slowly" -> contact on Nico's elbow -> consequence bandage falls (35), Mina still down (36) -> persistent level 45%)
- (grab (41): prev realization (37–40) -> stimulus Pell intervenes "trained hands" -> anticipation reach -> contact both hands on neck (42) -> consequence Pell's finger heals (43) -> persistent Pell steps back (46), level 25%)
- (place (47): prev empty nurse hands -> stimulus cart plank wedged upright -> anticipation bottle set vertical -> motion Mina's fingers placed on neck only (48) -> contact Nico's hands move to plank (49) -> consequence bottle untouched by Nico -> persistent plank+bottle staging for climax)
- (stepback (50): prev hands on plank -> stimulus decision -> anticipation weight shift -> motion step back, hands open -> contact on "empty hands" -> consequence Mina alone with bottle -> persistent 0.8s silence before her tip)
- (tip (51): prev Mina seated, bottle braced -> stimulus her own fingers -> anticipation shake subsides on plank support -> motion tip toward her leg -> contact sparkles on cut -> consequence skin closes (52), bottle 8% -> persistent Mina stands, golem still cracked)
- (handoff (56): prev empty bottle spent -> stimulus Pell picks it up -> anticipation hang by clinic door -> contact nail tap -> consequence sign of new ritual -> persistent bottle visible in shots 61–63)
- (patch-note: BeatKit graybox emits react/present for pours; before CI smoke, patch generated `anim/build_autokey.py` shots 12/15/35/43/51 to `potionThrow` acts + splash bursts on the heal word and bottle liquid-level drops 100/88/72/68/45/25/8, then re-run gates.)

## 5. Burst Allowlist (Consequence Only — MUST match EVERY `raw.bursts` shot in autokey.json!)
- `none` (verified in generated `anim/autokey.json`: no `raw.bursts`/`booms` entries in this BeatKit build. The potionThrow/splash patch in §4 must update this list shot-by-shot BEFORE any CI smoke dispatch.)

## 6. Worker Queue (Use When Available — Never Stall!)
First check (0 RPM): `export NIM_WORKER_SLOT=1` then `python3 scripts/nim_worker.py --status`
- If **READY**: batch related work into 1 scoped call using `--plan projects/in-this-town-every-potion-heals-the-hand-that-pours-it/PLAN.md`.
- If **exit 4 (`NIM_WORKER_OFFLINE`) / COOLING_DOWN / no key / auth error (`401`/`403`)**: skip the worker and **just do the step yourself**.
- Status checked 2026-12-28: `WORKER_STATUS: OFFLINE slot=1 keys_configured=0` (qwen_remaining=25) -> fallback: agent built/checked everything locally, no stall.

- [ ] **Plan/script check:** `python3 scripts/nim_worker.py --plan projects/in-this-town-every-potion-heals-the-hand-that-pours-it/PLAN.md --context projects/in-this-town-every-potion-heals-the-hand-that-pours-it/story.py --task "Score 0-6 vs docs/REFERENCE_BASELINE_CARD.md and flag Level 0-2 or unstageable beats."` (skipped: worker OFFLINE, no keys)
- [ ] **Batch diff / gate triage:** attach changed files or preflight log with `--plan projects/in-this-town-every-potion-heals-the-hand-that-pours-it/PLAN.md` (skipped: worker OFFLINE)

## 7. Fast-Model Double-Check Loop (Always Re-Run Once After Final Edit!)
- [x] `npm run check:itt -- projects/in-this-town-every-potion-heals-the-hand-that-pours-it/narration.md` *(for `in-this-town`)* — 0 FAIL 0 WARN (trouble 31%, idea 52%, Now 95%)
- [x] `python3 scripts/beatkit.py check projects/in-this-town-every-potion-heals-the-hand-that-pours-it/story.py` *(if using BeatKit)* — 0 FAIL 0 WARN, build OK 63 beats
- [ ] `python3 scripts/preflight.py in-this-town-every-potion-heals-the-hand-that-pours-it --strict`
- [ ] `python3 scripts/test_direction.py`
- [ ] `npm run typecheck`

## 8. Critique Plan (Protect Worker RPM!)
Qwen (`nim_critic.py`) shares the **same `NVIDIA_API_KEY` pool** as `nim_worker.py` (28 RPM/key hard cap under ~30–40 RPM).
- [ ] **Draft smoke pass (0 NIM RPM):** dispatch `render-chunked-tts.yml` with `engine=edge`, `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; `skip_qwen=true` also works). PENDING owner pull/review of this branch — do not dispatch before §4 potion patch + preflight pass.
- [ ] **Agent self-critique first:** inspect **every** downloaded `sheet*.png` tile honestly and fill `review.md` (phone test + per-shot observations). Draft `review.md` generated by BeatKit; Earned Ending Ledger filled there.
- [ ] **Optional final Qwen check:** once before final ship if RPM is free (`CRITIC_OFFLINE` exit 4 -> complete `## Offline Critic Self-Audit`).

## 9. Resume State (Update After Every Step!)
- **Last completed:** `story.py` (63 beats) checked 0/0, `beatkit build` OK (narration/sound/sets/autokey generated, Root registered), `check:itt` 0 FAIL/0 WARN, PLAN §§1–6 filled honestly.
- **Next exact command:** `python3 scripts/preflight.py in-this-town-every-potion-heals-the-hand-that-pours-it --strict` then `python3 scripts/tester.py in-this-town-every-potion-heals-the-hand-that-pours-it --copy --raw --build-only`
- **Open fixes / blockers:** §4 potionThrow + splash-burst + bottle-level patch to generated autokey before CI smoke; bursts allowlist (§5) must be updated in the same edit; worker OFFLINE (no keys) so self-audit only.

Latest status (2026-12-28): story.py + generated sets/narration/sound + storyboard preview.html saved on branch. beatkit check/build clean (63 beats). Strict preflight still FAILs on graybox staging (held potion prop/handoffs/splash bursts, creeper boom/distance, sign framing shot 07, set size/reuse) — patch generated anim/build_autokey.py + sets before tester HTML export / CI. preview.html is a review graybox, not the final render.

Perfected (2026-12-28): preflight --strict 0 FAIL; tester HTML verify OK. Potion prop added at generator level (visible_potion + BeatKit maps); story beats rebuilt with real handoffs/pickups/drops, unique builders per zone (clinic organic / market smp_spawn / home interior / gate town_porch / cart cavern), hook rule reworded with twist word in cue 1, preset rebalance. Next: CI audit sheets + review.md ledger, then render.
