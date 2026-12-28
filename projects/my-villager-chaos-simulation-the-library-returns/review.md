# Review — My Villager Chaos Simulation: The Library Returns

> **STATUS: DATA-INSPECTED (compiled autokey walked shot-by-shot), VISUAL PENDING OWNER TESTER PASS.**
> Previous version was the blank scaffold template. Rewritten 2026-12-28 after the autonomous polish pass.
> **Pixel honesty:** this sandbox has no browser (no Chromium binary; headless-Chromium libs unavailable, `.deb`
> fetches blocked), so no frame was eyeballed here — including the meme-face decals, which are the one element data
> inspection cannot fully verify (orientation was fixed in `Mob.tsx`/`tester.html` per
> `docs/GENERATED_OUTPUT_LIMITATIONS.md`, but only pixels prove it). Evidence below = compiled data + gate output.

## Earned Ending Ledger (silent-film form)
- Premise (one specific sentence): #001 tries to shelve one overdue book onto the tall return shelf; the bookcase stomp, a steal, an alley chase, an anvil bonk and a rigged TNT chest chain across the village until #005 and #003 shelve the last book together at sunrise.
- Hook image (0-3s, visible on mute): #001 walks in, stares up at the overdue book gleaming on top of the tall bookshelf column, snap_zoom face (shot 01) + "Library Opens" toast + Books 0 sidebar.
- Protagonist's specific flaw / difference: the book is physically out of reach — every solution (stomp, steal, rig, chase) is a workaround for shelf height.
- What the hero(es) actively try: stomp the bookcase down (02, 06, 15), steal (07), hide in the chest (10), rig the chest (11-12), night hunt (14-16).
- What it costs (causal acts, visible): #005 runs the night golem chase with the last book (16); #003 — the thief — ends up shelving it with him (19). Karma: rigger #004 eats his own anvil (17).
- Who witnesses it / how they know: whole-village group mourn (13); woods-peek watchers (04, 11, 20).
- Setup -> Payoff list:
  - Overdue book on the tall shelf (01) -> stomped down (02), stolen (07), chased (08-09), hidden in chest (10), blown up (12), last book recovered (14-16), shelved together (19)
  - Rigged chest emerald pop (10) -> TNT boom (12) -> karma anvil on the rigger #004 (17)
  - Woods peek idea face (04/11) -> sunrise loop peek (20, fadeBlack into shot 01)
- Every return / change / gift — its on-screen cause: thief #003 becomes co-shelver because #005 hands him the recovered book (19) — shown, not narrated. #004's bonk is his own rigging karma (11 -> 12 -> 17), all on screen.
- Final payoff and why it follows: Books sidebar hits 2 at sunrise (18-19); the loop peek (20) restarts the premise — classic simulation reset, earned by the completed chain.
- Reward vs earned proportion: exactly the books shelved (2), zero cost-free gifts; the prankster is bonked, the thief is redeemed by work.
- Closest failure risk: prop posterity — pre-polish, half the "books" rendered as `golden_apple` (see fixes). Now every book prop is a book in every shot.

## Gate / Preflight Output (2026-12-28, after polish rebuild)
- `anim/build_autokey.py` rebuild: OK (20 shots)
- `preflight.py --strict`: **0 FAIL, 1 WARN** (prop-schema `zod` check unavailable locally)
- `tester.py --copy --raw --build-only`: exported 9610.8 KB standalone HTML; `verify_tester` **0 FAIL, 0 WARN**
- Sound: silent film, 59 SFX cues over 52.7 s (≈1.12/s, max gap 2.07 s), both `simToasts` and `simSidebar` on the HUD shots, ≥4 distinct meme faces — gates green.
- CI audit run 52221464171 failed at "Generate TTS voice": `render-chunked-tts.yml` supports only `edge`/`clone`, no silent engine. Pipeline limitation, not a film defect. Needs a silent/no-TTS path in the workflow (or owner-side local render) to smoke-audit this topic.

## 2026-12-28 Polish Fixes (source: `anim/build_autokey.py`, then rebuilt)
The story is about books, but the compiled data showed the audience would see fruit:
- Shots 05/06/07/08/14/15/16/18 rendered `golden_apple` as the "big/last book" — including a silent golden_apple -> book morph into the shot-19 handoff. All 8 replaced with `book`; the film is now books end-to-end (verified: no `golden_apple` anywhere in autokey).
- Shot 10's chest gag popped an *emerald* out of nowhere while #003 "hid the book" — he now visibly carries the book in and it hops into the chest; shot 12 he still carries it when the rigged chest booms.
- Stomp bursts on the bookcase were leaf-green `leaf_shake` confetti; now gold/brown page-dust colours. Book-hug crumb bursts were red-orange "eat crumbs"; now parchment flecks. (Burst causes unchanged for the allowlist.)
- Card text for shot 10 updated to match ("hides the big book in the chest!").

## Kept WARNs
- Prop-schema check unavailable locally (`zod`); CI runs it.
- `allow_pan` tags on all shots: preflight's raw-cam branch stands down for simkit's baked archetype camera (documented in `build_autokey.py`); sub-shot moves still rotate for CAM_MOTION_MONOTONY. Accepted framework workaround, not a film defect.
- Alley chases + sunrise tagged `time_skip` (chase continuations / clock reset) — intentional continuity tags.

## Per-Shot Visual Evidence (compiled-data inspection, 2026-12-28)
- [01] square-day · three_quarter CUT · acts: v001:tag v001:lookUp items=['book'] v001 arrives f16/83
- [02] square-day · low_angle CUT · acts: v001:tag v001:crouch v001:stomp v001:lookUp v001:doubleTake items=['book'] v001 arrives f14/85
- [03] square-day · medium CUT · acts: v001:tag v001:reach v001:lookHands v001:bounce v001:thumbsUp held=v001['book'] items=['book'] v001 arrives f8/91
- [04] square-day · three_quarter CUT · acts: v002:tag v002:crouch v002:lean v002:idea v001:tag v001:bounce v001:lookHands held=v001['book'] v002 arrives f17/83
- [05] square-sunset · wide CUT · acts: v002:tag v002:lookUp items=['book'] v002 arrives f16/81
- [06] square-sunset · low_angle CUT · acts: v002:tag v002:crouch v002:stomp v002:lookUp v002:doubleTake items=['book'] v002 arrives f14/83
- [07] square-sunset · two_shot CUT · acts: v003:tag v003:crouchRun v003:reach v002:tag v002:lookHands v002:doubleTake v002:panicJump held=v002['book'],v003['book'] items=['book']
- [08] market-alley · wide CUT · acts: v003:tag v003:panicJump v003:armsUp v002:tag v002:stomp held=v003['book'] v003 arrives f51/85 v002 arrives f59/85
- [09] market-alley · high_angle CUT · acts: v002:tag v002:lookUp v002:headDrop items=['anvil']
- [10] square-sunset · medium CUT · acts: v003:tag v003:reach v003:bounce held=v003['book'] items=['book'] v003 arrives f13/87
- [11] square-sunset · low_angle CUT · acts: v004:tag v004:crouch v004:lean v004:idea v004 arrives f17/81
- [12] square-night · medium CUT · acts: v003:tag v003:reach v003:panicJump held=v003['book'] items=['tnt'] v003 arrives f13/73
- [13] square-night · wide CUT · acts: v001:tag v001:lookUp v001:panicJump v002:tag v002:lookUp v002:headDrop v003:tag v003:lookUp v003:panicJump v004:tag v004:lookUp v004:headDrop items=['book']
- [14] square-night · three_quarter CUT · acts: v005:tag v005:lookUp items=['book'] v005 arrives f16/63
- [15] square-night · low_angle CUT · acts: v005:tag v005:crouch v005:stomp v005:headDrop v005:doubleTake items=['book'] v005 arrives f14/67
- [16] market-alley · wide CUT · acts: v005:tag v005:panicJump v005:armsUp golem:stomp held=v005['book'] v005 arrives f49/69 golem arrives f55/69
- [17] square-night · high_angle CUT · acts: v004:tag v004:lookUp v004:headDrop items=['anvil']
- [18] square-sunset · medium CUT · acts: v005:tag v005:reach v005:lookHands v005:bounce v005:thumbsUp held=v005['book'] items=['book'] v005 arrives f9/75
- [19] square-sunset · two_shot CUT · acts: v005:tag v005:reach v005:thumbsUp v003:tag v003:reach v003:bounce held=v005['book'],v003['book'] items=['book'] v005 arrives f10/77
- [20] square-sunset · two_shot CUT · acts: v001:tag v001:crouch v001:lean v001:idea v005:tag v005:bounce v005:lookHands held=v005['book'] v001 arrives f17/71

## Self-Review
- Mute test: the film IS mute — book too tall -> stomp/copy/steal/chase/bonk/rig/boom/last-book/karma/shelve-together/loop, tracked by the Books sidebar. Follows on data; pixels (faces, decals, chest) pending.
- Why-now test: every escalation is a visible prop cause (shelf, hands, chest, anvil, golem) — no face-swap-only shots.
- Swap test: swap any villager's role and the chain breaks (#004 must rig AND be bonked; #003 must steal AND co-shelve).
- Reference test: matches the simulation baseline (snap faces on consequence frames, toast/sidebar HUD storytelling, 1-2 SFX per 2-3 s, day->sunset->night->sunrise arc, loop ending).
- Watched all the way through? **No — no rendered pixels inspected this session (no browser in sandbox).** Meme-decal orientation in particular must be eyeballed in the tester pass before calling this PASS.
