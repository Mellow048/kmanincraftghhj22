# Episode Plan — The Creeper Who Learned To Hug

## 1. Story Snapshot
- **Slug / Topic:** `the-creeper-who-learned-to-hug` / `in-this-town`
- **Composition id:** `TheCreeperWhoLearnedToHug`
- **One-line premise:** A creeper who only wants a hug explodes every time he gets close; the tailor's kid sews him a quilted wool suit, a wolf attack rips it open, and the kid's hug is what finally teaches him to hold it in.
- **Frame-0 hook (0-3s):** In this town, a creeper only wants a hug - one hug and the street is gone.
- **Costly causal act:** the kid hugs the glowing creeper instead of running, so he holds the blast in.
- **Witness / proof:** the whole square gathers round the creeper in his wool coat, and Dad puts him to work as the shop mannequin.
- **Setup -> Payoff:**
  1. Creeper explodes when close -> the hug holds and nothing blows.
  2. Fence blown apart -> suit split down the back.
  3. The suit survives the scarecrow, golem, mayor -> it fails at the worst moment, then the person matters more.
- **Cast:** hero=`itt_kid`, dad=`itt_dad`, creeper=`creeper`, wolf=`wolf`, mayor=`villager_librarian`, golem=`iron_golem`, neighbor-a=`villager_farmer`.
- **Sets (3):** `square-day` (01-11), `square-night` (12-23), `square-dawn` (24-26).
- **Shots:** 26 cues / 26 shots, 239 narration words, ~55s estimated. Every shot has explicit `raw.cam` keys + `cam` metadata.

## 2. Fast-Model Checks
- [x] `node scripts/check_itt_script.mjs --seconds 60 narration.md` - 0 FAIL, 2 WARN (idea-line and turn-line advisories)
- [x] `python3 sets/build_sets.py` (3 town variants, 8582 ops each) + `python3 anim/build_autokey.py`
- [x] `python3 scripts/preflight.py the-creeper-who-learned-to-hug --strict` - 0 FAIL, 3 WARN (promise-cue reminder for [01]/[03] - both animated - and scene-reuse advisories)
- [x] framing proxy on raw.cam: no EMPTY_FRAME / SUBJECT_CUTOFF candidates
- [x] `python3 scripts/test_direction.py` (181 passed) + `npm run typecheck`
- [x] `npm run tester -- the-creeper-who-learned-to-hug --copy --raw --build-only`

## 3. Critique Plan
- [ ] Owner reviews the standalone tester HTML.
- [ ] Draft CI smoke `audit_only=true`, inspect sheets, then final render.

## 4. Resume State
- **Last completed:** 26-shot creeper short built; preflight strict 0 FAIL; standalone tester generated.
- **Next exact command:** owner review of `tools/tester/tester-the-creeper-who-learned-to-hug.html`.
