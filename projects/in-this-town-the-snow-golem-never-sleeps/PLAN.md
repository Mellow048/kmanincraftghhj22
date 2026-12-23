# Episode Plan — In This Town, The Snow Golem Never Sleeps

## 1. Story Snapshot
- **Slug / Topic:** `in-this-town-the-snow-golem-never-sleeps` / `in-this-town`
- **Composition id:** `InThisTownTheSnowGolemNeverSleeps`
- **One-line premise:** A snow golem hauls water all summer in a hot town and melts a little every day; the ice kid builds him a shaded ice cart, the well runs dry, the golem pours his own snow into it, and the town freezes his pumpkin back to life and builds him a cold room where he finally sleeps.
- **Frame-0 hook (0-3s):** In this town, the snow golem works all summer - but he melts every day.
- **Costly causal act:** the golem gives his own snow to refill the dry well while the town drinks.
- **Witness / proof:** the pumpkin in the freezer wakes at dawn and the whole town gathers to see him.
- **Setup -> Payoff:** melting worker -> cold ice house and a night's sleep; dry well -> refilled well / home by the well; unthanked water carrier -> everyone says thank you.
- **Cast:** hero=`itt_kid`, dad=`itt_dad`, mayor=`villager_librarian`, neighbor-a=`villager_farmer`, neighbor-b=`villager_butcher`, town-kid=`villager_kid`.
- **Sets (3):** `square-day` (01-10), `square-night` (11-15), `square-dawn` (16-24).
- **Shots:** 24 cues / 24 shots, 219 narration words, ~52s estimated. The snow golem is a staged box-prop (the engine has no snow-golem actor): body, pumpkin head, puddle and arms are separate `raw.blockProps`.

## 2. Fast-Model Checks
- [x] `node scripts/check_itt_script.mjs --seconds 60 narration.md` - 0 FAIL, 1 WARN (17% under 60s, advisory)
- [x] `python3 sets/build_sets.py` (3 town variants, 8544 ops each) + `python3 anim/build_autokey.py`
- [x] `python3 scripts/preflight.py in-this-town-the-snow-golem-never-sleeps --strict` - **0 FAIL, 0 WARN** (pre-stage and staged)
- [x] `python3 scripts/mcshort/build.py in-this-town-the-snow-golem-never-sleeps` - **0 FAIL, 0 WARN over 24 shots -> PASS**
- [x] `python3 scripts/stage_composition.py InThisTownTheSnowGolemNeverSleeps` - staged OK
- [x] `python3 scripts/test_direction.py` (181 passed)
- [x] `npm run tester -- in-this-town-the-snow-golem-never-sleeps --copy --raw --build-only` (rebuilt after final commit)

## 3. Critique Plan
- [ ] Owner reviews the standalone tester HTML `tools/tester/tester-in-this-town-the-snow-golem-never-sleeps.html`.
- [x] CI smoke `audit_only=true` (run `51286784831`, commit `06eea517`) - success, full coverage 24/24 shots; 25 frames + 7 sheets inspected; shots 07/08/09/17/18/21 reworked from CI findings.
- [x] `review.md` written with earned-ending ledger, gate output, fixes and per-shot evidence.
- [ ] Final `audit_only=false` render - only after owner reviews the tester and asks.

## 4. Resume State
- **Last completed (commit `06eea517`):** snow-golem remaster shots 07/08/09/17/18/21 fixed and CI-smoke verified (run `51286784831`, 24/24). Gate 0 FAIL / 0 WARN, preflight strict 0/0, test_direction 181 passed. `review.md` written, `PLAN.md` updated, standalone tester rebuilt (gitignored `tools/tester/tester-in-this-town-the-snow-golem-never-sleeps.html`).
- **Next exact command:** hand `tools/tester/tester-in-this-town-the-snow-golem-never-sleeps.html` to the owner for review; only after approval dispatch final render with `audit_only=false` (do not dispatch unprompted). Then move to the next HTML.
