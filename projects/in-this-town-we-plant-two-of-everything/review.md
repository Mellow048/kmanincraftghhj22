# Review — In This Town, We Plant Two of Everything

> **STATUS: DATA-INSPECTED (compiled autokey walked shot-by-shot), VISUAL PENDING OWNER TESTER PASS.**
> Previous version was a stale BeatKit DRAFT template whose beat lines had drifted from `story.py`. Rewritten
> 2026-12-28 after the autonomous polish pass. **Pixel honesty:** this sandbox has no browser (no Chromium binary;
> headless-Chromium libs unavailable, `.deb` fetches blocked), so no frame was eyeballed here. Evidence below =
> compiled shot data + gate output. Do not treat as a visual pass until the owner tester pass / CI smoke sheet.

## Earned Ending Ledger
- Premise (one specific sentence): Every spring the town plants two rows of wheat — one for us, one for whoever can't. Grandpa's spare row fed forty families for forty years, the first row always for Ada, his late wife. This spring his hands shake and he plants nothing, ashamed. His grandson follows his muddy boot at dawn, finds the blue book of names, tries planting the rows alone at night (the pigs eat the seed), then knocks on forty doors so the whole town plants pairs again — and steadies Grandpa's shaking hands for the last seed.
- Hook rule (0-3s, readable on mute): In this town, we plant two rows of wheat. Every spring — until Grandpa planted none. (shot 01, boy running the field at dawn-day with Grandpa behind)
- Costly Causal Act (visible on screen): The boy stays up all night planting Grandpa's rows alone in the dark and fails when the pigs eat the seed (19-23), then knocks on forty doors before dawn and talks the whole town into planting pairs (27-29).
- Witness / proof: His sister finds him covered in dirt (24) and carries saplings door-to-door (27, 29); the town stands still and watches Grandpa plant the last seed at his side (36).
- Earned payoff: The rule was never one farmer planting two: it is every family planting for whoever can't. This year the town planted for Grandpa, every pair came up, and the boy plants two rows himself now (38-41).
- Setup -> Payoff:
  - Grandpa's left boot is always muddy before dawn (09) -> the boy follows the clue to the far field and finds the blue book under the porch bench (13)
  - "Row one for Ada" written in the blue book (14) -> the boy carries the book down the rows tagging every pair with a family's name (31)
  - Grandpa's hands shake so much he stops planting, ashamed (17) -> the boy kneels and steadies Grandpa's hands under his own for the last seed (34-35, 39)
  - "We plant two of everything" (Frame 0) -> "Now I plant two rows every spring" (40)

## Gate / Preflight Output (2026-12-28, after polish rebuild)
- `beatkit.py build`: OK (41 beats, 0 FAIL; check:itt 0 FAIL / 1 WARN quoted-lines advisory)
- `preflight.py --strict`: **0 FAIL, 2 WARN** — WALL_SIDE_LANTERN [house-interior-day] (generator furniture; kept) + prop-schema check unavailable locally (`zod`)
- `tester.py --copy --raw --build-only`: exported 5930 KB standalone HTML; `verify_tester` **0 FAIL, 2 WARN** (accepted: `knock` act from `open_door()` unsupported by tester on shots 24/27 — renders in Remotion, flagged in tester only)
- `test_direction.py`: 236 passed / 6 failed — identical to pre-existing baseline
- CI smoke audit not yet dispatched for this film (CI was in the repo-wide stage-step outage; re-dispatch when recovered).

## 2026-12-28 Polish Fixes (source: `story.py`, then rebuilt)
Pre-audit gates passed, but compiled data showed the film's spine (walks) largely never arriving — 17 of 25 walks still
in motion hundreds of frames past their cuts at 0.06 m/f tortoise speed, several with backtracking paths — plus three
lines staged as their opposite:
- Walks re-authored so each either arrives inside its shot or is a coherent one-direction travelling shot (no
  prev->far_left->far_right zig-zags): 02, 03, 05, 09, 10, 12, 18, 22, 23, 25, 31, 39, 40 (40 previously had src==dst: running in place).
- [06] "never sold" was Grandpa pointing AT the boy -> grave head-bow. [17] shame now bows Grandpa's head instead of the hero staring.
- [16] hero was staring at *himself* (`stare(hero, hero)`) -> looks up from the book in wonder.
- [21] "Bonemeal everywhere. Seed nowhere." was a freeze-frame double-take -> panic reaction at the pig amid the mess.
- [28] "I said it forty times" was picking up seed -> actual talk pitch to his sister.
- [34] **"He knelt by the furrow" made the BOY kneel** — now Grandpa kneels (hero beside him); [35] boy kneels and steadies him.
- [36] "The town stood still and watched. Nobody laughed." was staged as a CHEER (arms-up) — now a quiet still gaze.
- [31] line/action now agree: he *carries his book down the rows, tagging every pair* (book held while walking).
- Gate fallout fixed at source: ACT_DEAD_TAIL_FREEZE (06, 12, 16, 17, 25 — hold-acts and arriving/travelling walks),
  REACT_FACING_AWAY owl-necks (21 pig, 26 sister — 26 is now a point at his sister as the idea lands).

## Kept WARNs
- WALL_SIDE_LANTERN [house-interior-day]: generated set furniture, pre-existing, cosmetic.
- Tester UNSUPPORTED_TESTER_ACT `knock` on shots 24/27 (`open_door()` helper): accepted — tester-only limitation.
- `zod` prop-schema check unavailable locally; CI runs it.

## Per-Shot Visual Evidence (compiled-data inspection, 2026-12-28)
- [01] field-day · three_quarter · acts: hero:bounce hero travelling (moving at cut)
- [02] field-day · two_shot · acts: grandpa:bounce grandpa arrives f44/48
- [03] field-day · three_quarter · acts: hero:bounce hero:lift held=hero['wheat'] hero travelling (moving at cut)
- [04] porch-day · medium CUT · acts: grandpa:bounce grandpa travelling (moving at cut)
- [05] field-day · wide CUT · acts: grandpa:bounce grandpa:lift held=grandpa['wheat'] grandpa arrives f91/105
- [06] field-day · reaction_closeup · acts: grandpa:headDrop
- [07] porch-day · low_angle CUT · acts: hero:bounce hero travelling (moving at cut)
- [08] field-day · medium CUT · acts: grandpa:bounce grandpa travelling (moving at cut)
- [09] field-day · three_quarter · acts: (expr only) hero travelling (moving at cut)
- [10] field-day · wide · acts: hero:talk hero travelling (moving at cut)
- [11] porch-day · three_quarter CUT · acts: (expr only) hero travelling (moving at cut)
- [12] field-day · medium CUT · acts: (expr only) grandpa travelling (moving at cut)
- [13] porch-day · three_quarter CUT · acts: hero:lift held=hero['book'] hero travelling (moving at cut)
- [14] house-interior-day · face_closeup CUT · acts: hero:reach hero:talk held=hero['book'] items=['book']
- [15] house-interior-day · wide · acts: hero:bounce hero:lift held=hero['book']
- [16] house-interior-day · face_closeup · acts: hero:lookUp
- [17] porch-sunset · wide CUT · acts: grandpa:headDrop
- [18] porch-sunset · medium CUT · acts: (expr only) hero travelling (moving at cut)
- [19] field-night · three_quarter CUT · acts: (expr only) hero travelling (moving at cut)
- [20] field-night · wide · acts: (expr only) pig travelling (moving at cut)
- [21] field-night · reaction_closeup · acts: hero:panicJump
- [22] field-night · medium · acts: (expr only) hero travelling (moving at cut)
- [23] porch-night · three_quarter CUT · acts: (expr only) hero arrives f130/133
- [24] porch-night · quote_punch CUT · acts: sister:knock sister:reach sister:doubleTake sister:talk
- [25] porch-night · wide CUT · acts: hero:lift hero:nod held=hero['wheat'] hero travelling (moving at cut)
- [26] porch-night · medium · acts: hero:point
- [27] field-dawn · three_quarter CUT · acts: hero:knock hero:reach hero:doubleTake hero:lift held=hero['dandelion']
- [28] field-dawn · face_closeup CUT · acts: hero:talk sister:nod
- [29] field-sunset · three_quarter CUT · acts: sister:bounce sister:lift held=sister['dandelion'] sister travelling (moving at cut)
- [30] porch-sunset · wide CUT · acts: hero:headDrop grandpa:lookUp
- [31] field-night · three_quarter CUT · acts: hero:bounce hero:lift held=hero['book'] hero arrives f91/124
- [32] field-dawn · quote_punch CUT · acts: grandpa:throw grandpa:talk items=['wheat']
- [33] field-dawn · three_quarter · acts: hero:reach hero:talk held=hero['wheat'] items=['wheat'] hero arrives f17/95
- [34] field-dawn · face_closeup · acts: grandpa:kneel
- [35] field-dawn · low_angle · acts: hero:kneel
- [36] field-day · reaction_closeup CUT · acts: hero:headDrop grandpa:lookUp
- [37] field-day · low_angle · acts: grandpa:palms
- [38] porch-sunset · wide CUT · acts: hero:bounce hero:lift held=hero['wheat']
- [39] field-sunset · three_quarter CUT · acts: grandpa:bounce grandpa travelling (moving at cut)
- [40] field-sunset · wide · acts: hero:bounce hero travelling (moving at cut)
- [41] field-sunset · quote_punch · acts: hero:reach hero:talk held=hero['wheat'] items=['wheat'] hero arrives f39/67

## Self-Review
- Mute test: two rows -> countdown to none -> muddy-boot clue -> blue book -> night failure -> forty doors -> town pairs -> steadied hands. Follows on data; pixels pending.
- Why-now test: sister helps because she *finds* him dirty at the porch (24) and hears the count (25); town plants pairs because he knocked (27-28); Grandpa's hands steady because the boy kneels under them (35). No unexplained returns.
- Swap test: generic sad kid breaks it — the engine is the two-rows rule + the book of names + forty doors.
- Reference test: causal act (all-night planting + forty doors) is visible and costly; reward is proportionate (the town returns the rule to Grandpa, seed by seed).
- Watched all the way through? **No — no rendered pixels inspected this session (no browser in sandbox).** Upgrade to PASS only after owner tester pass / CI smoke sheet.
