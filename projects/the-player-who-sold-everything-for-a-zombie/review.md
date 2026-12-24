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

## Per-Shot Evidence (29-shot round-3 cut — Tester frames + smoke sheets inspected)
- [01] Diamond stall: Sam sells his last diamond, hard cut to the zombie in the cage; only one gold sparkle burst (f12).
- [02] Sam buys one golden apple and a strong cage, tipping the apple through the glass; one gold burst at f36.
- [03] The old librarian Mr. Wren smiles with his book outside the OPEN library, white sparks flip him to the zombie clutching the book behind the glass; one gold burst at f30.
- [04] Sam walks out and stands guard in front of the cage with his arms crossed, keeping Mr. Wren safe inside.
- [05] The King arrives with his iron golem and points at the cage while the golem looms behind him.
- [06] Close on the King: he says "Cure him in three days" and nods at the deadline.
- [07] The iron golem raises both arms and smashes the ground twice while warning he will smash the zombie.
- [08] Sam holds the golden apple in both hands through the whole close-up, promises with a nod, then looks worried because he does not know how (Tester frames 400/430/460).
- [09] Sam sprints from the plaza to the library, opens the door, and pulls books off the shelves.
- [10] Library interior: Sam reads every book and finds no cure, dropping the last one onto the pile.
- [11] Book close-up: Sam turns page after page; no page explains how to cure a zombie.
- [12] The library board reads CLOSED; Sam walks out empty-handed.
- [13] Sam stops dead on the foggy path, then turns as a witch stands in the trees.
- [14] Fog curls as the witch steps out of it toward Sam.
- [15] The witch holds the grey splash potion at her chest, reaches out, and presses it into Sam's hand at f28; Sam raises it and looks at it (grey liquid visible through the new potion overlay, Tester frames 805/815/830/852).
- [16] The witch laughs and strolls into the fog while Sam stares at the potion in his hand.
- [17] Sam holds the potion tight, then looks from it up to Mr. Wren in the cage; it might hurt him.
- [18] Day one: Sam offers a golden apple through the hatch; Mr. Wren groans, knocks it away, and slumps.
- [19] Day two: Sam sits outside the cage with a lantern and turns his head to look at Mr. Wren inside.
- [20] Day three: the King marches back with his iron golem; the golem stomps and Mr. Wren cowers in the cage.
- [21] Close on the King: "Time is up." He points and orders the golem to smash the zombie.
- [22] The golem stomps forward step by heavy step while Mr. Wren curls up under its shadow.
- [23] One locked camera: the golem points at caged Mr. Wren, Sam steps in holding the weakness potion (facing -22), looks at it, turns determined, nods, then looks up at the golem (Tester frames 1290/1312/1320/1344).
- [24] Sam sprints for the cage, trips at the hatch, and the potion and golden apple fly out; purple splash lands on Mr. Wren at f63 (visible f1412) while the golem stays in frame pointing then reacting in shock.
- [25] Mr. Wren shakes behind the glass waiting for the potion, and nothing happens; he sighs and droops.
- [26] Sam sits slumped by the hatch, hears the sound and looks up; cut to wide as white/gold sparks cure Mr. Wren into the librarian with his book, and Sam springs up, pumps both fists and jumps twice while the librarian waves (Tester frames 1495/1530/1552/1565/1582/1600/1630).
- [27] The King stares and shakes his head; the golem lowers its arm, looks down, then turns its head to its master and both turn away.
- [28] The King turns his back and marches away; the golem glances back at the cage, then follows him out of the plaza.
- [29] Payoff: the library board reads a gold OPEN, cured Mr. Wren stands beside Sam and both wave with one gold burst at f53; Subscribe CTA.

## Final Render
- **Shipped (round 5 — selective 2-shot splice):** replaced only shot 19 (lantern) and shot 24 (cure-items close-up) in the round-4 MP4 using single-clip CI renders from commit `1857965c`; video re-encoded in one concat-filter pass, original AAC track copied bit-exact. File: `/home/mellbot/Downloads/ThePlayerWhoSoldEverythingForAZombie.mp4`, 50,151,784 bytes, 1080x1920, 30 fps, h264 High yuv420p, 1,870 frames, 62.334 s, AAC 48 kHz stereo, sha256 `a0b4e0e6f48528388d12cdbb64e535c93ea928bbebf8e008865159e89efeee7f`.
- **Shipped (round 4):** `https://github.com/Mellow048/kmanincraftghhj22/releases/download/render-150/ThePlayerWhoSoldEverythingForAZombie.mp4` — CI run `51545515728` (commit `143cfed8`, `skip_qwen=true` after `CRITIC_OFFLINE` recorded above), 11 render chunks + join/publish all green. File: 39,180,473 bytes, 1080x1920, 30 fps, 62.334 s (1,870 frames), sha256 `080cde99668a7ee5e616d70de54f2a7d747d158401709b23015a4cd117c5e180`.
- **Previous (round 3):** `https://github.com/Mellow048/kmanincraftghhj22/releases/download/render-141/ThePlayerWhoSoldEverythingForAZombie.mp4` (39,282,791 bytes, run `51479489043`).
- Standalone Tester HTML for owner review: `tools/tester/tester-the-player-who-sold-everything-for-a-zombie.html` (copied to Desktop `subq-film-4`).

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

## Offline Critic Self-Audit (Qwen unavailable — CRITIC_OFFLINE exit 4)
- **CI run:** `51472945451` (commit `0ba1bdc3`, branch `film/sl-zombie-apple`). Mix check, gated stage, verify contract, smoke render, `ci_gate` (29/29 smoke sheets) and visual audit cache all passed; the run failed only at the Qwen pre-render second critic step.
- **Exact error:** `CRITIC_OFFLINE: the-player-who-sold-everything-for-a-zombie: NIM critic offline/unavailable after retries: HTTP 503: {"error":{"message":"content safety screening is temporarily unavailable"}}`
- **Decision:** per studio rule, record the error and complete this offline self-audit, then dispatch the final chunked render with `skip_qwen=true` on the cached smoke/gate inputs.
- **Self-audit (real pixels from the rebuilt standalone Tester HTML):**
  - Shot 08 (frames 400/430/460): golden apple sits between Sam's hands at chest height for the full shot; no stray particles or talking.
  - Shot 15 (frames 805/815/830/852): witch holds the grey-liquid splash potion at her chest, reaches, and Sam takes it at f28; composite `potion_overlay` shows the grey liquid in both hands; no head cut.
  - Shot 23 (frames 1290/1312/1320/1344): one locked camera shows caged Mr. Wren left, golem right pointing at the cage, and Sam walking in, turning to camera, looking at the potion, nodding determined, then looking up at the golem.
  - Shot 24 (frames 1350/1375/1395/1410/1412/1425): golem stays in frame pointing then flinches at f63; purple splash burst is visible on Mr. Wren at f1412; golden apple burst at f65; no dust bursts.
  - Shot 26 (frames 1495/1530/1552/1565/1582/1600/1630): Sam slumped then looks up; cut to wide; white/gold sparks cure Mr. Wren into the librarian with book; Sam springs up, pumps both fists, jumps twice; librarian nods and waves.
  - Shots 27/28 (1645/1685/1720/1750): King and golem react, turn, and march out; no stray bursts.
  - Shot 29 (frames ~1900+ from Tester): board flips to gold OPEN, cured Mr. Wren beside Sam waving, single gold burst at f53, Subscribe CTA.
- **Honest limits:** Qwen's independent vision critique did not run, so this is an agent self-audit against `standards/FINAL_QUALITY_ASSURANCE.md`; all changed shots were checked in Tester frames and the 29-shot gate/smoke gate passed.

## Round 4 — Held-prop & trip review fixes (HTML only, NOT rendered)
- **Shot 17 (Sam held it tight):** replaced `lookHands` with `patChest` (side r, f7 len18) + `headDrop` (f7 len18), keeping `hold splash_potion` for the full shot. The potion now stays visibly pressed at Sam's chest / in his hand while he looks down and then up at Mr. Wren; verified in standalone Tester at frames 899/907/919/934.
- **Shot 19 (lantern):** verified in the rebuilt Tester HTML — Sam sits beside the cage holding the glowing lantern clearly in his right hand through the shot (frames 1035–1107; checked 1050/1085). No change needed.
- **Shot 23 (fist around weakness potion):** Sam now walks toward camera facing -22° while holding the weakness potion in his right hand, pauses at chest-press (`patChest` f2 len14), then turns determined/nods/looks up. Removed `lookHands` which had detached the bottle visually. Verified frames 1329/1335/1349/1360.
- **Shot 24 (real trip, not kneel):** replaced `kneel` with the engine `trip` act at f28 (`len=9999`), with Sam tripping mid-run toward the cage so he pitches forward flat face-down on the pavement (visible in frame; small y-lift key + `airborne:sam@28-77` gate tag keeps the body resting on the pavement instead of sinking). Camera widened/shifted left (`[3.15,2.0,12.6]` look `[2.15,1.0,3.0]`, fov 62) so the whole fallen body, cage, Mr. Wren, and golem remain in frame. `hold splash_potion` f0–42 keeps the potion visibly in his hand while running/falling; at f43 the potion and golden apple fly from his fallen hand to Mr. Wren; purple potion splash at f63 and apple burst at f65 kept. Verified frames 1410/1417/1424/1428/1440/1460.
- **No render performed:** shipped MP4 in Downloads remains round 3; fixed standalone HTML copied to Desktop `subq-film-4` for owner review only. Waiting for approval before any selective render/splice.

### Round 4 Verification
- `python3 scripts/stage_composition.py the-player-who-sold-everything-for-a-zombie`: **0 FAIL, 43 WARN → PASS** (preflight 0 FAIL, 1 WARN narration [26]).
- `python3 scripts/mccheck/sets.py the-player-who-sold-everything-for-a-zombie --brief`: 0 FAIL, 0 WARN.
- `python3 scripts/test_direction.py`: 181 passed, 0 failed. `npm run typecheck`: passed.
- Rebuilt standalone Tester HTML (`7355.8 KB`); 171 Tester warnings are all raw-preview benign (unknown extra actions `tag`/`lookHands`/`tap`/`knock`/`thumbsUp`, keys outside shot, missing `oak_slab`/`potted_poppy` textures) — no ERRORS.


## Round 5 — Owner Critique Fixes (2 shots, selectively rendered and spliced)
- **Shot 19 — Day 2 lantern missing:** root cause was the `{"kind":"hold","item":"lantern"}` act populating `rs.hands.r`, which made `Mob.tsx` (`if (held) held.visible = !rs.hands.r;`) hide the custom `held_prop` lantern. Removed the `hold` act so the `held_prop("lantern","lantern","sam", scale=1.7)` renders. Added a full-shot Sam arm pose (`r_arm: [-0.65, 0.25, 0.15]`, `r_elbow: -0.85`) so the lantern sits visibly in front of his torso instead of behind his knee, and reframed the shot camera (`cam_key(0, [2.95,1.45,8.1], [2.78,1.0,2.65], 58)`).
- **Shot 24 — Make the potion + golden apple visibly enter Mr. Wren:** items now fly via `pickup` into the zombie at chest heights 1.25 (potion, f58, len 5) and 1.35 (golden apple, f60, len 5), with the purple/gold bursts moved to chest level at f63/f65. Added the f43 close camera cut at `[0.95, 1.35, 6.4]` looking at `[1.55, 1.0, 2.65]` (fov 40), shifted left of fallen Sam so Wren's head/chest fill the frame and both items visibly fly into his chest before bursting. Also removed Sam's redundant `hold splash_potion` so the thrown items render via the item system. Compose now requires `sam`/`golem` for 0–42 and `zombie` through end.
- **CI single-clip renders (commit `1857965c`):** `render-one.yml` dispatch run `51592277336` for frames `1020-1107` (shot 19, 88 frames, 1080x1920 30 fps h264 High yuv420p, 1,507,526 bytes) and run `51592288167` for frames `1360-1460` (shot 23 tail + shot 24, 101 frames, 1,940,397 bytes); both success.
- **Splice:** final video built from the original round-4 MP4 frames `0-1019`, clip 19 (`1020-1107`, 88 f), original frames `1108-1359`, clip 24 (`1360-1460`, 101 f), and original frames `1461-1869` (1,870 frames total) through one ffmpeg `trim` + `concat` filter, libx264 `preset medium -crf 16` yuv420p, with the original AAC stream copied (`-c:a copy`; decoded PCM md5 matches original `6b4ef28bff8cb9bdc5fedae7f61aea6b`). Boundary frames 1019/1020, 1107/1108, 1359/1360, 1460/1461 and 1869 verified against source frames (SSIM 0.987–0.998) and visually checked; full decode clean.
- **Verification:** `gate.py` 0 FAIL / 43 WARN PASS, `test_direction.py` 181 passed, `npm run typecheck` passed. Scratch clips/segments in `/tmp/opencode/f4fix` deleted after validation.

### Round 5 Verification
- CI runs `51592277336` and `51592288167` both completed `success` from commit `1857965c`; artifacts `ThePlayerWhoSoldEverythingForAZombie-clip` downloaded and checked (88 f / 101 f, 1080x1920, h264 High yuv420p, 30 fps).
- Visual checks: shot 19 lantern clearly visible in front of Sam's torso for the full shot; shot 24 close-up frames 1440/1450 show golden apple + potion in front of Wren's chest and purple/gold bursts at chest level with Wren centered and Sam no longer blocking the frame.
- Final MP4: 1,870 frames, 62.334 s, 1080x1920 30 fps, h264 High yuv420p, AAC 48 kHz stereo, 50,151,784 bytes, sha256 `a0b4e0e6f48528388d12cdbb64e535c93ea928bbebf8e008865159e89efeee7f`.
