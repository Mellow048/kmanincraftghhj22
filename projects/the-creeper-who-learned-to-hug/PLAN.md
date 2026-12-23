# Episode Plan — The Creeper Who Learned To Hug

## 1. Story Snapshot
- **Slug / Topic:** `the-creeper-who-learned-to-hug` / `in-this-town`
- **Composition id:** `TheCreeperWhoLearnedToHug`
- **One-line premise:** A creeper who only wants a hug explodes every time he gets close; the tailor's kid sews him a quilted wool suit, a wolf attack rips it open, and the kid's hug is what finally teaches him to hold it in.
- **Frame-0 hook (0-3s):** In this town, a creeper only wants a hug - one hug and the street is gone.
- **Costly causal act:** the kid hugs the glowing, split-suited creeper instead of running, so he holds the blast in.
- **Witness / proof:** the whole square gathers round the creeper in his big wool coat, and Dad puts him to work as the shop mannequin.
- **Setup -> Payoff:**
  1. Creeper explodes when close -> the hug holds and nothing blows.
  2. Fence blown apart -> quilted suit holds -> suit split down the back.
  3. The suit survives the scarecrow, golem, mayor -> it fails at the worst moment, then the person matters more.
  4. Measuring tape / pattern -> sewn suit -> big patched coat refit.
- **Cast:** hero=`itt_kid`, dad=`itt_dad`, creeper=`creeper`, wolf=`wolf`, mayor=`villager_librarian`, golem=`iron_golem`, neighbor-a=`villager_farmer`.
- **Sets (3):** `square-day` (01-11), `square-night` (12-23), `square-dawn` (24-26).
- **Shots:** 26 cues / 26 shots, 239 narration words, local 1682 frames (~56s); CI timing 56.93s (tempo 1.3052).

## 2. Checks (final)
- [x] `python3 projects/the-creeper-who-learned-to-hug/sets/build_sets.py` (3 town variants, 8540 ops each) + `python3 anim/build_autokey.py` (26 shots)
- [x] `python3 scripts/preflight.py the-creeper-who-learned-to-hug --strict` — **0 FAIL, 0 WARN** (pre-stage and staged)
- [x] `python3 scripts/mcshort/build.py the-creeper-who-learned-to-hug` — **TOTAL 0 FAIL, 0 WARN over 26 shots -> PASS** (informational framing check: 21 out-of-zone samples)
- [x] `python3 scripts/mccheck/gate.py --base public/mc-preview/the-creeper-who-learned-to-hug/short -v` — **0 FAIL, 0 WARN over 26 shots -> PASS**; shots 12 and 15 re-checked individually OK
- [x] `python3 scripts/test_direction.py` (181 passed) + `npm run typecheck` (clean)
- [x] `python3 scripts/stage_composition.py the-creeper-who-learned-to-hug --no-gate` — staged OK
- [x] `npm run tester -- the-creeper-who-learned-to-hug --copy --raw --build-only` -> `tools/tester/tester-the-creeper-who-learned-to-hug.html` (7 embedded files, 175 block tex, 41 entity/skin tex, 2205.7 KB)
- [x] CI smoke audits (`audit_only=true`): run `51334534295` (commit `99136aa4`) success 26/26; run `51347858536` (commit `ad6293d2`, after shot 12/15 restage) success, `audit_manifest.json` `fullCoverage: true`, `coveredShots: 26`, `totalShots: 26`, `missingShots: []`, artifact `17670581290`, 7 sheets + 27 PNGs visually reviewed; `review.md` written.

## 3. Critique Plan
- [ ] Owner reviews the standalone tester HTML (`tools/tester/tester-the-creeper-who-learned-to-hug.html`).
- [ ] Final render (`audit_only=false`) **NOT dispatched** — await owner go-ahead after tester review (owner only replies with the automated continue message; never ask A/B/C, make the calls).

## 4. Resume State
- **Last completed:** 26-shot creeper remaster committed (`99136aa4`), shots 12 and 15 restaged and committed (`ad6293d2`), CI audit `51347858536` success 26/26, `review.md` + this plan committed. Local checks: preflight strict 0 FAIL / 0 WARN, gate 0 FAIL / 0 WARN, full build PASS, test_direction 181 passed, typecheck clean, standalone tester rebuilt.
- **Next exact command (only after owner approves the tester):**
  `gh workflow run render-chunked-tts.yml --ref main -f slug=the-creeper-who-learned-to-hug -f composition=TheCreeperWhoLearnedToHug -f engine=edge -f audit_only=false`
- **Rules to keep:** laptop stays idle (no local MP4 renders, Chromium smoke renders, TTS, audio mixes, prod builds, heavy sweeps); keep `tools/tester/tester.html` untouched; commit only exact creeper paths with `git commit -m ... --only -- ...` (other-agent staged index must stay untouched); NOVADA and Pixazo.ai were declined — do not re-surface.
