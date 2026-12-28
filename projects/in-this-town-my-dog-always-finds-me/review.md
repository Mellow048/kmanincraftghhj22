# Review — In This Town, My Dog Always Finds Me

> **STATUS: DATA-INSPECTED (compiled autokey walked shot-by-shot), VISUAL PENDING OWNER TESTER PASS.**
> Previous version of this file was a stale BeatKit DRAFT template ("NOT INSPECTED, gate output pending") whose
> per-shot lines no longer matched `story.py`. Rewritten 2026-12-28 after the autonomous polish pass.
> **Pixel honesty:** this sandbox has no browser (no Chromium binary; headless-Chromium system libs unavailable and
> `.deb` fetches blocked), so no frame was eyeballed here. Evidence below = compiled shot data (acts, held items,
> walk arrival frames, cuts) + gate output. Per `standards/FINAL_QUALITY_ASSURANCE.md`, do not treat this as a visual
> pass — the owner tester pass (or a CI smoke sheet) is still the pixel check.

## Earned Ending Ledger
- Premise (one specific sentence): A kid who fed a stray dog one bone is followed everywhere by the tamed wolf, which teleports to him whenever he is left twelve steps behind; after he breaks Dad's prize pumpkin he hides three times in vain, then carries the pumpkin openly across the square and walks home with the dog at his heels.
- Hook rule (0-3s, readable on mute): In this town, my dog finds me every time. — Frame 0: kid points/double-takes at the dog already beside him by the well (shot 01).
- Costly Causal Act (visible on screen): After hiding three times, the kid picks up Dad's broken prize pumpkin and carries it across the square in front of everybody (shot 24, travelling walk), then hands it to Dad himself (shot 26).
- Witness / proof: The farmer and his sister watch the confession walk in the square (shots 24-25, 30); Dad receives the pumpkin at the porch (26) and sees the boy walk home openly (34).
- Earned payoff: The rule never said the dog had to pop up beside him: from now on the kid walks home first, and Biscuit walks beside him the whole way (shots 31, 35-37).
- Setup -> Payoff:
  - One bone fed behind the bakery bonds the stray dog to the kid (03) -> Biscuit teleports after him all film, then walks beside him at the end (31, 35)
  - Dad's prize pumpkin on the porch table + "Don't touch that pumpkin, son." (06-07) -> it falls (13), is carried back across the square (24), handed to Dad (26)
  - The kid hides by the well and Biscuit is suddenly sitting beside him (15-16) -> the confession walk retraces the same square openly instead of hiding (24)
  - "My dog finds me every time" (01) -> "Biscuit still finds me. I just walk home first." (35)

## Gate / Preflight Output (2026-12-28, after polish rebuild)
- `beatkit.py build`: OK (37 beats, 0 FAIL; check:itt 0 FAIL / 1 WARN quoted-lines advisory)
- `preflight.py --strict`: **0 FAIL, 2 WARN** — WALL_SIDE_LANTERN [bakery-interior-day] (generator set furniture at (34,1,-6); kept, see below) + prop-schema check unavailable (`zod` not installed locally; CI installs it)
- `tester.py --copy --raw --build-only`: exported 5867.0 KB standalone HTML; `verify_tester` **0 FAIL, 0 WARN**
- `test_direction.py`: 236 passed / 6 failed — identical to the pre-existing baseline without this slug (verified earlier)
- CI: `render-chunked-tts.yml` run 52219649074 failed at "Stage composition (gated)" — same failure on unrelated main-branch films that day; classified infra, not a film defect. Re-dispatch smoke audit when CI recovers.

## 2026-12-28 Polish Fixes (source: `story.py`, then rebuilt — generated JSON never hand-edited)
The pre-audit build passed every gate yet the compiled data showed staging that would read as broken on screen:
- [02] Dog "teleport" walk was 15.0 m and still 134 f from arrival at the cut — he would never visibly arrive. Now a 5.4 m trot past the hero arriving ~f90/105.
- [03] Owners walked while the line says they *lost* things / the dog *found* them. Now: hero picks up the bone and feeds Biscuit ("There you go, boy."); [04] the dog trots to the emerald; [05] the librarian hurries over to the dog at the dug-out book (dig burst on impact).
- [10] Dog arrived f30 then idled 84 f. Now trots to the hero at the table (medium shot), arriving ~f60.
- [24] "Carried it across the square" was a 2.8 m shuffle ending 67 f early. Now a full-width travelling carry (still walking at the cut into the farmer's reaction).
- [33] "I held out my bread" was staged as walking away. Now palms-up present to the dog, bread held.
- Gate fallout from the above, fixed at source: ACT_DEAD_TAIL_FREEZE (02, 03) and STATIC_BLOCKING dog/farmer + farmer/hero pairs (crowd-slot swap at shot 24 so the pairs flip sides once).

## Kept WARNs
- WALL_SIDE_LANTERN [bakery-interior-day]: one lantern beside a wall with nothing above/below — furniture from the generated `house_interior` set builder, present before this pass; cosmetic, in set code not story code.
- check:itt advisory "quoted lines: 11-12 (median 3)" — the film's dialogue-interrupt spine (07, 13, 14, 18, 23, 25, 26, 29, 30, 32, 33); deliberate per the 6-point scorecard, gates pass.
- `zod` prop-schema check unavailable locally (node_modules not installed in sandbox); CI runs it.

## Per-Shot Visual Evidence (compiled-data inspection, 2026-12-28)
- [01] square-day · three_quarter · acts: hero:point
- [02] square-day · two_shot · acts: dog:bounce dog travelling (moving at cut)
- [03] bakery-interior-day · quote_punch CUT · acts: hero:reach hero:talk held=hero['bone'] items=['bone']
- [04] square-day · medium CUT · acts: dog:bounce dog arrives f47/114
- [05] square-day · wide · acts: librarian:bounce librarian arrives f47/124
- [06] porch-day · reaction_closeup CUT · acts: hero:bounce
- [07] porch-day · low_angle · acts: dad:talk hero:nod
- [08] square-day · medium CUT · acts: hero:bounce hero travelling (moving at cut)
- [09] square-day · reaction_closeup · acts: hero:doubleTake
- [10] bakery-interior-day · medium CUT · acts: dog:bounce dog arrives f60/114
- [11] porch-day · three_quarter CUT · acts: hero:bounce hero arrives f87/95
- [12] porch-day · medium · acts: (expr only) hero arrives f87/95
- [13] porch-day · quote_punch CUT · acts: hero:throw hero:talk items=['carved_pumpkin']
- [14] porch-day · face_closeup CUT · acts: hero:reach hero:talk held=hero['carved_pumpkin'] items=['carved_pumpkin']
- [15] square-day · wide CUT · acts: (expr only) hero travelling (moving at cut)
- [16] square-day · reaction_closeup · acts: hero:doubleTake
- [17] bakery-interior-day · wide CUT · acts: hero:crouch
- [18] bakery-interior-day · quote_punch · acts: dad:talk hero:nod
- [19] bakery-interior-day · face_closeup · acts: hero:doubleTake
- [20] porch-sunset · wide CUT · acts: hero:crouch
- [21] porch-sunset · reaction_closeup · acts: hero:panicJump
- [22] porch-sunset · two_shot · acts: hero:lean
- [23] porch-sunset · quote_punch CUT · acts: hero:reach hero:talk held=hero['carved_pumpkin'] items=['carved_pumpkin']
- [24] square-sunset · medium CUT · acts: hero:lift held=hero['carved_pumpkin'] hero travelling (moving at cut)
- [25] square-sunset · wide · acts: farmer:talk farmer arrives f47/86
- [26] porch-sunset · two_shot CUT · acts: hero:reach hero:talk dad:reach held=hero['carved_pumpkin'],dad['carved_pumpkin'] items=['carved_pumpkin']
- [27] porch-sunset · reaction_closeup · acts: hero:headDrop
- [28] porch-sunset · two_shot · acts: dad:bounce dad:lift held=dad['carved_pumpkin']
- [29] porch-sunset · quote_punch · acts: dad:talk dad:lift hero:nod held=dad['carved_pumpkin']
- [30] square-sunset · wide CUT · acts: sister:bounce sister:talk sister arrives f47/67
- [31] square-sunset · three_quarter · acts: dog:bounce dog travelling (moving at cut)
- [32] square-sunset · two_shot · acts: dad:reach dad:talk hero:reach held=dad['bread'],hero['bread'] items=['bread'] dad arrives f61/95
- [33] porch-night · quote_punch CUT · acts: hero:palms hero:nod hero:talk held=hero['bread']
- [34] square-dawn · medium CUT · acts: dad:bounce dad arrives f47/95
- [35] square-dawn · wide · acts: dog:bounce dog arrives f91/95
- [36] square-dawn · medium · acts: hero:bounce hero arrives f47/76
- [37] square-dawn · three_quarter · acts: hero:bounce hero travelling (moving at cut)

## Self-Review
- Mute test: with sound off, can a stranger follow want -> obstacle -> costly act -> witness -> earned payoff? On data: hook (dog already there) -> rule digits -> bond -> three failed hides -> open carry -> handoff -> walk-home callback. Yes on paper; pixels pending owner pass.
- Why-now test: every return/change has an on-screen cause in the shots above (bone bond 03, pumpkin fall 13, handoff 26, bread 32).
- Swap test: replace the hero with a generic sad kid — the story breaks (tamed-wolf teleport is the engine; the ending is only possible because the rule is about *finding*, not popping).
- Reference test: at/above the Flower baseline on causal chain + witness + proportionate reward (warm bread, not a festival).
- Watched all the way through? **No — no rendered pixels were inspected this session (no browser in sandbox).** This review will be upgraded to PASS only after the owner tester pass or a CI smoke sheet is eyeballed shot by shot.
