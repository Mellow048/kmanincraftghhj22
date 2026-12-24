# Episode Plan — In This Town, A Skeleton Went Out At Night

## 1. Story Snapshot
- **Slug / Topic:** `in-this-town-skeleton-and-chained-dog` / `in-this-town`
- **Composition id:** `InThisTownSkeletonAndChainedDog`
- **One-line premise:** A lonely skeleton who is scared of dogs gives a chained village dog a bone, hauls his whole chest of spare bones back for it, hides from the golem, then sees the dog is still chained and hungry while the crowd ignores it — so he quietly frees it and brings it home to his cave to eat beside him.
- **Frame-0 hook (0-3s):** A skeleton alone in the dark cave mouth steps out into the night; the shot exits to the warm glowing village party that caught his eye.
- **Costly causal act:** He gives a bone from his own arm (11), carries his entire chest of spare bones back (16–18), survives the golem patrol (22–28), then frees the dog after the three-POV beat (chain → hungry dog → ignoring crowd → quiet decision, 32–35).
- **Witness / proof:** The dog (chews, hops, looks up, eats from its own bowl beside him), the iron golem (peeks behind the tree, finds only the overflowing chest, shrugs), and the sunrise aftermath showing the party crowd asleep and the leash gone.
- **Setup → Payoff:**
  1. Cave mouth + stone room (01, 16–18) → same warm cave-home with dog bowl, mat, lantern cake table (39–40).
  2. Bow + fear of dogs (08) → grabs his bow to hurry home (15).
  3. Bone from his arm (11) → chest packed with bones (17) → carried (18) → dropped/spilled (22) → overflowing chest (27) → poured pile (31) → dog eats from its own bowl (39–40).
  4. Oak tree (04) → duck behind it (24) → golem peeks around it (25) → skeleton perched high in the canopy (29).
  5. Iron chain on trunk (10) → bare trunk (37) → empty lead gone (38).
  6. Crowd ignoring the dog (34) → crowd crashed asleep at sunrise (36).
- **Cast:** hero=`skeleton`, dog=`wolf` (chained village dog), golem=`iron_golem`, villagers (`villager_*`), players.
- **Sets:** `cave-mouth-night` (01–03, 15), `village-party-night` (04–14), `cave-room` (16–18), `village-party-night` (19–23), `village-tree-night` (24–35), `village-dawn-sleep` (36–38), `cave-room-home` (39–40).
- **Shots:** 40 cues / 40 shots, 352 narration words (`words.json`), 2617 frames @ 30 fps (87.23 s) at current stage.

## 2. Checks (final)
- [x] `python3 projects/in-this-town-skeleton-and-chained-dog/sets/build_sets.py` (7 set variants incl. `cave-room-home` bowl/mat/lanterns) + `python3 projects/in-this-town-skeleton-and-chained-dog/anim/build_autokey.py` (40 shots)
- [x] `python3 scripts/mcshort/build.py in-this-town-skeleton-and-chained-dog --no-gate` + full build — **PASS**
- [x] `python3 scripts/stage_composition.py in-this-town-skeleton-and-chained-dog --no-gate` — staged OK
- [x] `python3 scripts/mccheck/gate.py --base public/mc-preview/in-this-town-skeleton-and-chained-dog/short -v` — **TOTAL 0 FAIL, 110 WARN over 40 shots -> PASS** (informational framing/safe-zone/figure advisories)
- [x] `python3 scripts/preflight.py in-this-town-skeleton-and-chained-dog --strict` — **0 FAIL, 0 WARN**
- [x] `python3 scripts/test_direction.py` (181 passed) + `npm run typecheck` (clean)
- [x] `npm run tester -- in-this-town-skeleton-and-chained-dog --copy --raw --build-only` -> `tools/tester/tester-in-this-town-skeleton-and-chained-dog.html` (10 embedded files, 2151.1 KB, rebuilt after final shot 15 fix)
- [x] CI smoke audits (`audit_only=true`, all `engine=edge`):
  - run `51482328226` (commit `21bf0974`, first 40-shot remaster audit) success — surfaced shot 02/15/20/33/39–40 problems
  - run `51496808783` (commit `ceeffb28`, after fixes) success — shot 15 anchor still empty-handed
  - run `51502833870` (commit `6e57a0cb`, final) success, artifact `17734304307`, `audit_manifest.json` `fullCoverage: true`, `coveredShots: 40`, `totalShots: 40`, `missingShots: []`, 41 frames + 11 sheets visually reviewed; `review.md` rewritten with truthful 40-shot evidence. Frames for 02/20/33/39/40 byte-identical to prior audit; only 15 changed and fixed.

## 3. Critique Plan
- [ ] Owner reviews the standalone tester HTML (`tools/tester/tester-in-this-town-skeleton-and-chained-dog.html`).
- [ ] Final render (`audit_only=false`) **NOT dispatched** — await owner go-ahead after tester review (owner only replies with the automated continue message; never ask A/B/C, make the calls).

## 4. Resume State
- **Last completed:** 40-shot remaster (`21bf0974`), visual fixes for shots 02/15/20/33/39–40 (`ceeffb28`), shot 15 pickup moved 2 frames earlier so the bow is in hand at the anchor (`6e57a0cb`), CI audit `51502833870` success 40/40, `review.md` rewritten and this plan written. Local checks re-verified on final tree: gate 0 FAIL / 110 WARN over 40 shots, preflight strict 0 FAIL / 0 WARN, test_direction 181 passed, typecheck clean, standalone tester rebuilt.
- **Next exact command (only after owner approves the tester):**
  `gh workflow run render-chunked-tts.yml --ref main -f slug=in-this-town-skeleton-and-chained-dog -f composition=InThisTownSkeletonAndChainedDog -f engine=edge -f audit_only=false`
- **Rules to keep:** laptop stays idle (no local MP4 renders, Chromium smoke renders, TTS, audio mixes, prod builds, heavy sweeps); keep `tools/tester/tester.html` untouched; commit only exact skeleton-dog paths with `git commit -m ... --only -- ...` (other-agent staged index must stay untouched — currently 75 staged files from other projects); NOVADA and Pixazo.ai were declined — do not re-surface; avoid other-agent WIP projects (`in-this-town-the-moon-fell-in-the-well`, `the-witchs-worst-apprentice`, `in-this-town-a-lantern-only-burns-for-the-truth`).
