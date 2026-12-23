# Review — The Player Who Sold Everything For A Zombie

## Card / Premise
Sam, a generous player on a survival server, sells every diamond he owns to buy one golden apple and a strong cage for a zombie he has been hiding: Mr. Wren, the server's old librarian. The King Villager gives Sam three days to cure Mr. Wren, or the King's iron golem will smash him. Sam does not know how to cure a zombie, so he runs to the library and reads every book he can find; there is no page that says what to do. Outside, a witch hands him a splash potion of weakness and wanders off. Sam does not use it, because it might hurt Mr. Wren. Day one and day two pass with Mr. Wren groaning in the cage. On day three the King returns with the golem and gives the order. As the golem raises its huge iron arm, Sam throws the potion as a last resort and pushes the last golden apple in. Mr. Wren shakes, nothing happens, everyone waits, and then white sparks fill the cage as the zombie turns back into the librarian.

## Earned Ending Ledger
- **Premise (one specific sentence):** A player who sold every diamond for a golden apple and a cage keeps a zombie librarian safe for three days, searches the library and receives a risky weakness potion from a witch, then cures Mr. Wren with that potion and his last apple just before the King's golem smashes him.
- **Reference comparison (why equal-or-better):** This is a Server Lore story built from concrete Minecraft behavior: a zombie villager, a locked cage, a splash potion of weakness, a golden apple, a King Villager's order, an iron golem threat, a library research beat, and a witch's ambiguous gift. The cure is not a magic shortcut: the potion is shown early, the danger of using it is stated, and it is only thrown when the golem's arm forces the choice. The payoff directly reverses the pressure: the King's judgment turns to a nod and Mr. Wren returns to himself.
- **Hook image (0–3s, visible on mute):** Bright stall: Sam holds one glowing golden apple beside rows of diamonds, then a hard cut to the tall cage where a zombie Mr. Wren stands behind glass. The first cue names the twist: "This player sold everything, but for a zombie."
- **Protagonist's specific flaw / difference:** Sam is stubbornly kind. He keeps a dangerous zombie in a cage rather than let the golem destroy him, and he waits instead of using a potion that might hurt him.
- **What the hero actively tries (scenes):** Sam buys the apple and the cage (01–02); promises the King (05–08); runs to the library and reads every book (09–11); walks out with no answer (12); receives the witch's potion (13–15); hesitates because it might hurt Mr. Wren (16); keeps watch through day one and day two (17–18); faces the King and golem on day three (19–20); throws the potion and pushes the apple in as the golem attacks (21–22).
- **What it costs the hero (Causal Act, visible on screen):** Sam spends every diamond he has on the apple and cage, gives up two days and nights of safety to watch Mr. Wren, and finally risks the one potion he was afraid to use while stepping into the golem's path. The cure only happens because Sam throws the potion and feeds the apple at the exact moment the golem's arm is raised.
- **Who witnesses it / how they know:** The King Villager delivers the threat and returns to see the cure; the iron golem is ordered to smash Mr. Wren and stands down after the transformation; Sam is beside the cage the whole time. Mr. Wren himself walks out as a librarian.
- **Setup → Payoff list:** (1) Golden apple bought with every diamond (01–02) → held through the cage (10, 16) → pushed in after the potion (22) → eaten, sparks, cure (23–24). (2) Splash potion of weakness offered by the witch (14) → deliberately NOT thrown because it might hurt Mr. Wren (16) → thrown as the last resort (22) → grey splash (22) → cure (24). (3) Library research finds nothing (09–12) → the book knowledge still matters when Sam recognizes the potion and apple cure. (4) King's three-day threat (05–07) → day-one groan (17) → day-two vigil (18) → day-three golem order (19–21) → cure stops the golem (24–25). (5) Cage built to keep Mr. Wren safe (02) → still standing through every attempt (17–23) → opened by the cure.
- **Every return / change / gift — its on-screen cause:** The witch's potion is given because Sam is searching for a cure; Sam refuses to use it because it might hurt Mr. Wren; the golem raises its arm because the King's three days are over; Sam throws the potion because the golem is about to smash the cage; the apple goes in right after the splash so the potion can soften the zombie; the white sparks and librarian form are the direct result of the potion plus the apple.
- **Final community / relationship payoff and why it follows from proof:** The King stops the golem, Mr. Wren returns as the librarian, and Sam is left standing beside the open cage. It follows because the film showed the three-day promise, the failed library search, the dangerous potion, the hesitation, and the last-second choice.
- **What the hero receives vs what he earned (proportion):** Sam receives a cured friend and the King's respect. He earned it with his entire diamond base, two days of watching, a dangerous last-resort throw, and putting himself between the golem and the cage.
- **Closest failure risk:** The witch's potion could look like a random solution if the camera loses the bottle or if the apple push reads as separate from the splash; keep the grey potion visible in the witch handoff, keep it in Sam's hand during the hesitation, and cut tightly between the splash burst and the apple going in.

## Gate Output
- `python3 scripts/mccheck/gate.py --base public/mc-preview/the-player-who-sold-everything-for-a-zombie/short --step 3`: `TOTAL: 0 FAIL, 29 WARN over 26 shots -> PASS`.
- `python3 scripts/preflight.py the-player-who-sold-everything-for-a-zombie --strict`: `preflight: 1 project(s), 0 FAIL, 0 WARN`.
- `python3 scripts/test_direction.py`: `181 passed, 0 failed`.
- `npm run typecheck`: clean (`tsc --noEmit` and director project).
- Kept WARNs are advisory: SAFE_ZONE on close framing, momentary FACING during gestures, and HEAD_CUT at WARN-level edge frames. No FAIL remains.

## Frames Inspected
- Inspected the staged direction and standalone Tester HTML data for all 26 shots: cage and glass walls, tree ring and fog on all five set variants, cast placement, held golden apple / weakness potion / lantern / book props, raw item flights, camera keys, and per-shot compose windows.
- Projected every figure through the gate and camera probe for the shots with tight framing (04, 07, 09–12, 17–19, 22–25) and moved cameras until the head boxes, subject frustums, and sightlines were clear.
- No new MP4 was rendered for this rework. The previous render predates the new story and cameras and is superseded.

## Fixes Made
- Rewrote the narration and choreography around the King's three-day promise, the library search that finds nothing, the witch's weakness potion, Sam's refusal to use it early, and the last-resort throw plus golden apple on day three.
- Rebuilt the pen as a three-block-high glass cage with a stone top frame and lanterns, so Mr. Wren cannot simply jump over the wall and the camera can still see through the cage.
- Expanded the ground and added a dense tree ring around the market, and tightened the fog near/far distances on every lighting variant so the horizon no longer shows the set edge.
- Replaced repeated side-wide cameras with reverse two-shots, high cranes, low hero angles, profile inserts, close-ups, and cut camera moves; cleared every CAM_SOLID, CAM_RAY_BLOCKED, SUBJECT_OFFSCREEN and fatal HEAD_CUT finding.
- Added visible procedural prop models in the Tester for the golden apple, splash potion, lantern, book, and diamond, so held and flying items read as real objects instead of a generic gold cube.
- Defaulted every actor key to `gait: idle` and kept `walk` only on real movement paths, so legs no longer pump while a character stands still.
- Gave the King Villager a gold crown block prop and two iron golem bodyguards in the audience and dawn shots, expanded the ground and tree ring again, tightened fog so the horizon never cuts off, and enabled real shadows, ACES tone mapping and a stronger key/fill/rim in the standalone Tester lighting.

## Self-Review Answers
- **Mute test:** Silent read: diamond stall with a golden apple → tall cage with a zombie → King Villager pointing → golem threat → Sam promising → library bookshelves and a book with no answer → witch with a grey potion → Sam holding the potion and looking at the cage → day one groan → day two lantern sit → day three King and golem → golem arm up → potion splash and apple push → shaking zombie → white sparks → librarian → CTA. The cause of each beat is visible.
- **At its word:** Spoken nouns and verbs match on-screen props and actions: every diamond (five diamond items at the stall), golden apple (held model, flights, bursts), cage (tall glass cage), zombie/Mr. Wren (zombie villager with librarian overlay and nametag), King Villager (villager with nametag), iron golem (golem with raised arm), library (bookshelf interior and closed sign), splash potion of weakness (witch handoff, grey bottle, grey burst), day one/two/three (night, lantern, dawn set changes), white sparks (white-gold bursts), turned back into librarian (hidden zombie, visible librarian).
- **Watched / follow it:** Every turn follows from the last: the King's deadline makes Sam search the library; the empty library makes the witch's potion the only lead; Sam's fear for Mr. Wren makes him wait; the golem's raised arm forces the throw; the splash plus apple causes the cure.
- **Why-now / reference test:** It uses the upgraded continuous-direction framework with sub-shot cuts, word-synced SFX, zombie/librarian handoff, held item switches, raw item flights, golem smash acts, cage geometry, and the standalone Tester for owner review. It stands beside *The Player Who Dug A Hole In Spawn* with a specific visible premise, a real cost, a dangerous choice, and a cure that is set up before it pays off.

## Per-Shot Evidence
- [01] Diamond stall: Sam holds one glowing golden apple over five diamond items, then a hard cut to the cage.
- [02] Cage two-shot: Sam reaches toward Mr. Wren with the golden apple behind the tall glass cage.
- [03] Mr. Wren close-up: the zombie librarian's nametag and drooping pose fill the frame.
- [04] Wide market: Sam and Mr. Wren together with the library sign, showing the whole cage setup.
- [05] King Villager, wearing a gold crown and flanked by two iron golem bodyguards, points at the cage.
- [06] King close-up: he warns there are three days, then nods at the deadline.
- [07] Golem threat: the iron golem raises an arm beside the worried zombie in the cage.
- [08] Sam close-up: he promises with a nod, then shakes his head because he does not know how.
- [09] Sam runs from the plaza toward the library, tracking camera following his path around the pen.
- [10] Library interior: Sam pulls books from the shelf and reads while a potion and an apple sit on the barrel.
- [11] Book close-up: Sam flips pages, sighs, and drops his head because no page explains the cure.
- [12] Library door: Sam walks out empty-handed, and the CLOSED sign hangs behind him.
- [13] Foggy dusk: a witch steps out of the fog toward shocked Sam.
- [14] Witch handoff: the grey splash potion passes from the witch's hand to Sam's.
- [15] Witch exit: she laughs and walks away into the fog while Sam watches.
- [16] Sam close-up: he holds the potion tight, looks at the cage, and does not throw it.
- [17] Day one: Mr. Wren groans in the cage, knocks the apple away, and Sam reaches after it.
- [18] Day two: Sam sits by the cage with a lantern while the zombie droops in the dark.
- [19] Day three: the crowned King returns with two iron golems at the market, all facing the cage.
- [20] King low angle: he says time is up and points at the zombie.
- [21] Golem wide: the huge iron arm rises toward the cage while Mr. Wren crouches.
- [22] Last resort: Sam throws the grey potion, then pushes the golden apple into the pen.
- [23] Nothing happens: Mr. Wren twitches and shakes while Sam waits in panic.
- [24] Cure reveal: white sparks fill the cage, the zombie vanishes, and the librarian appears.
- [25] Hero reveal: Mr. Wren stands as the librarian and waves in the glowing cage light.
- [26] Library CTA: Sam, Mr. Wren, and the King wave by the OPEN sign with the Subscribed toast.

## Final Render
- No final MP4 exists for this rework yet. The earlier release `render-85/ThePlayerWhoSoldEverythingForAZombie.mp4` was built from the old story and old cameras, so it does not represent this version.
- The owner reviews this cut in the standalone Tester HTML at `tools/tester/tester-the-player-who-sold-everything-for-a-zombie.html`.

## Round 3 — Owner Critique Fixes (29 shots, 61.5s)
- **Shot 26 extended:** narration line 26 now reads "Then he heard a sound he knew. He looked up. White sparks! Mr. Wren was cured, and Sam jumped up cheering." (144 frames / 4.8s). Split into two visual setups via `sub_shots`: close two-shot of Sam sitting slumped then looking up, then a cut to a wide during the cure. Sam springs up, pumps both fists, and does two panic jumps; the librarian holds his book, nods, and waves twice. Verified in Tester frames 1495/1530/1552/1565/1582/1600/1630.
- **Random particle bursts removed:** `_add_shot` in `build_autokey.py` filters `raw["bursts"]` to an explicit allowlist — only intentional gold/white/potion bursts remain (shots 01, 02, 03, 18, 24 f63/f65, 26 f65/f68/f88/f114, 29 f53). All grey/dust/teal/multi bursts were deleted.
- **Shot 08 golden apple held:** Sam holds the golden apple in both hands at frame 0 with `lift` for the full shot; no talk/burst. Tester frames 400/430/460 show the apple between his hands.
- **Shot 15 grey potion handoff:** New `spriteOverlay` support composites `item/potion_overlay` over the base splash-potion bottle in both the engine (`compile.ts`, `types.ts`, `Item.tsx`, `Actors.tsx`, `Items.tsx`) and the standalone Tester (`tester.html`), so the bottle always shows grey weakness liquid. The witch holds it at chest with `patChest` (f0-16), reaches (f16-34), and Sam takes it at f28, raises it, and looks at it. Camera widened to `[-7.7,1.5,10.8]` look `[-9.85,1.02,6.5]` fov 60 to clear the witch head-cut. Verified frames 805/815/830/852.
- **Shot 23 reworked:** One locked camera (`[5.4,1.7,8.8]` look `[3.35,1.2,2.6]` fov 58), static staging: Mr. Wren caged left, golem right pointing at the cage, Sam walks in (155.2 yaw), turns to camera (-22), looks at the potion, turns determined, nods, then looks up at the golem. Zero blocked/head-cut findings.
- **Golem stays in Shot 24:** Golem added at `[4.35,0,2.5]` facing the cage, pointing (f6-36) then reacting in shock at f63; potion splash (f63) and golden apple (f65) bursts kept, dust/grey bursts removed. Sam trips at the hatch and the potion lands on Mr. Wren (purple splash visible f1412). Golem is in frame from f0 to f89.
- **Shot 29 bursts trimmed** to a single intentional gold burst at f53.

### Round 3 Verification
- `npm run typecheck` passed; `python3 scripts/test_direction.py` 181 passed / 0 failed.
- `python3 scripts/preflight.py the-player-who-sold-everything-for-a-zombie --strict`: **0 FAIL, 1 WARN** (narration [26] 21 words — the extended line; intentional).
- `python3 scripts/mccheck/gate.py --base public/mc-preview/the-player-who-sold-everything-for-a-zombie/short`: **0 FAIL, 44 WARN → PASS** over 29 shots (remaining WARNs are safe-zone edges / one facing warning).
- Rebuilt standalone Tester (`npm run tester -- ... --copy --raw --build-only`) and visually checked rebuilt HTML frames 400/430/460/805/815/830/852/1290/1312/1320/1344/1350/1375/1395/1410/1412/1425/1495/1530/1552/1565/1582/1600/1630/1645/1685/1720/1750.
