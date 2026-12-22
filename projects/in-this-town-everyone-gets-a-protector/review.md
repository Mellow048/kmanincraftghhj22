# Review - In This Town, Everyone Gets A Protector

STATUS: READY FOR FINAL RENDER - 42 shots, 0 preflight FAIL, 0 mccheck FAIL, all 11 CI smoke sheets inspected.

## Card / Premise

- Card: a village kid with a jumpy creeper protector is laughed at - until the raid comes and the creeper's fear turns out to be a fuse.
- Premise (one specific sentence): In a town where every kid gets a protector at ten, a boy who dreams of a Titan gets a hissing, skittish creeper - and the fear everyone mocks is exactly what saves the village when pillagers and ravagers break through the gate.
- Hook (0-3s, readable on mute): the sunlit square where kids stand with their huge protectors - an iron golem, a towering cyan-eyed Warden - while the smallest hero bounces in front of them all.
- Costly Causal Act (visible on screen): Hiss, who has flinched from a cat, a chicken, thunder and a falling roof tile all film, runs toward the ravager instead of away, swells, flashes white and explodes.
- Witness / proof: the blast swallows both ravagers and every pillager on screen, the raid bar lifts, the whole village gathers at the crater, and the surviving name tag is picked out of the ash and hung on the Protector Stone.

## Earned Ending Ledger

- Premise: everyone gets a protector at ten; the hero gets the smallest, scariest-looking-coward one in town.
- Hook rule: "In this town, everyone gets a protector."
- Costly Causal Act: Hiss spends himself - the explosion that kills the raid also kills him - and he chooses it, running toward danger for the first time.
- Witness / proof: the hero sees it point-blank (32), the crater stands where Hiss was (33/34), the raid bar disappears (33), and the Warden girl who once said nobody breathes near her stands beside him quietly (36).
- Earned payoff: the insult "walking bomb" becomes literally the reason the town survives, and the final line - "Mine was Hiss." - is the hero choosing the protector he was ashamed of.
- Setup -> Payoff:
  - "walking bomb" mockery (17) -> Hiss is literally the bomb that ends the raid (32)
  - every scare puffs him greener: thunder (19), the tile (20), the cat (21) -> his fear was his fuse, spent on purpose at last (29-32)
  - the hero writes HISS on the tag (11) -> the tag survives in the ash (37), is picked up (38) and hung on the Protector Stone (39)
  - the town laughs at the "hissing weed" (10/14/16) -> the Warden girl stands beside him and nobody laughs now (36)
  - the hero wanted a Titan (04) -> "Mine was Hiss." (42)

## Gate / Preflight Output (this cut)

- `python3 scripts/preflight.py in-this-town-everyone-gets-a-protector --strict --pre-stage`: **0 FAIL, 1 WARN** (kept below).
- `python3 scripts/preflight.py in-this-town-everyone-gets-a-protector` on the staged cut: **0 FAIL, 1 WARN**.
- `node scripts/check_itt_script.mjs ... --seconds 90`: 0 FAIL, 0 WARN (42 cues, 451 words).
- `python3 scripts/test_direction.py`: 181 passed, 0 failed. `npm run typecheck`: clean.
- mccheck staging gate (CI run 50976917082): **TOTAL 0 FAIL, 94 WARN over 42 shots -> PASS**.
- `sound.json`: every sfx name is in sound.py's vocabulary, every sfx word exists in its cue line, the sad theme plays once with `"loop": false`.
- No Chromium, TTS, audio mix or render was run on the laptop; every render/audit ran in GitHub Actions.

## Frames Inspected

- CI run [50976917082](https://github.com/Mellow048/kmanincraftghhj22/actions/runs/50976917082), artifact `audit-InThisTownEveryoneGetsAProtector`: 11 contact sheets (2x2 tiles, 540x960 each, scale 0.5, 43 key frames, 42/42 shots covered).
- Every tile on `sheet.png` ... `sheet_11.png` was opened and checked: no empty frames, no missing actors, no wrong set, no black/white frames, no figure swallowed by a wall.
- Final motion and lip-sync are the owner's check in the tester HTML; this review covers the still audit frames only.

## Fixes Made

- Camera/staging pass: recentred tracked actors (08, 16), moved cameras off the actor sight lines (18-22, 27, 28, 31, 35, 37, 38, 39), turned heads to profile instead of back-to-lens (06, 15, 17), and widened lenses so pairs stay in the safe frustum (20, 21, 22).
- Set/geometry: moved the west lamp out of the raid square; crater and raider positions no longer overlap the exploded cells; exit tags for the swallowed raiders and the bolting big kids.
- Continuity: the Warden girl clear of the Warden's body; the parents out of the lens line in 39; the kids face the camera in 40-42.
  - Text/fx correctness: exact `@word` keys that exist in each cue (e.g. `@hissing` in 31), `poof` for the swallowed raiders, name tag pickup/handoff frames. Chicken texture keys fixed for the 1.21.10 manifest.
- Four mccheck FAIL rounds fixed in CI: HEAD_CUT in 16, SUBJECT_CUTOFF in 08/16, BACK_TO_CAMERA in 15/31/38/40, CLIP/FLOAT/FACING across 08/09/24/25.

## Kept WARNs

- preflight WARN: shots 01..10 stay in one 10m spot (`square-day`) - the hook section deliberately plays around the Protector Stone; every beat changes lens (68->64->54->52->50->66->56...), azimuth, elevation, sub-shot or subject, so framing varies clearly.
- mccheck: 94 advisory WARNs, no FAILs: LOOK_UNDERGROUND (look targets below eye height, e.g. the creeper at knee level), SAFE_ZONE (extras near the frame edge), HEAD_CUT (background extras half out of frame), FACING (brief turn frames under the FAIL threshold), BEHIND/OUT_OF_SET on far extras.
- Narration retention hints (estimated timing) for cues 23/24/26/32/37/40/42: all but 42 already carry sub_shots; 42 is the held finale with the fade, kept as one shot on purpose.

## Per-Shot Evidence (inspected CI smoke sheets, run 50976917082)

- [01] Hook wide: sunlit square, kids with their protectors - a towering golem and a giant cyan-eyed Warden - while the hero bounces front and centre.
- [02] Medium on the hero wincing as his small creeper hisses and recoils from its own shadow.
- [03] Mom hands over the blank name tag; the hero turns it over, already deciding the name.
- [04] Closeup: the hero flexes with the tag held high and a floating TITAN tag pops over his head.
- [05] Low angle: the friend's iron golem towers over the square, arm raised, big enough to block the sun.
- [06] The Warden girl stands beside the blocky Warden; villagers freeze and back away - nobody breathes.
- [07] Birthday at the Protector Stone: the hero bounces before the monolith while the village, Mom and Dad watch.
- [08] Something green steps out of the stone's light - a small, shaky creeper - and the hero double-takes.
- [09] The baker's cat strolls past; the creeper hisses, leaps and ducks behind the hero.
- [10] The crowd bounces with laughter; the hero's face falls as he looks at his hissing protector.
- [11] The hero writes one word on the tag; a floating HISS tag appears over the creeper and it bounces.
- [12] Next morning: the hero stands guard on the porch, chest out, creeper beside him, Mom waving.
- [13] A chicken clucks past the porch and the creeper jumps a clean foot in the air.
- [14] Mom laughs on the porch and the neighbours join in; the hero shrinks and the creeper curls.
- [15] The big kids arrive with their golem; one heavy stomp shakes the porch boards.
- [16] The creeper puffs up glowing green; the big kids bolt, then laugh from the fence.
- [17] The big kids yell from the fence, pointing - "Nice protector... walking bomb!" - and bounce.
- [18] Night: the hero sits on the porch with the creeper leaning against his knee under the warm lantern.
- [19] Thunder cracks; the roof rattles and both kid and creeper flinch hard.
- [20] A roof tile crashes down the porch roof; the creeper leaps into the hero's raised arms.
- [21] The creeper trembles in his lap at thunder, at the cat under the eave, at falling leaves.
- [22] The hero holds the creeper close and whispers; it calms in his arms, eyes softer.
- [23] The raid horn howls and pillagers with two ravagers pour through the gate into the village.
- [24] Pillager arrows slam into the bakery wall; the golem charges a ravager and is knocked flat.
- [25] The Warden's cyan sonic blast knocks a ravager over; the second ravager keeps coming.
- [26] The second ravager corners the hero, its jaw opening wide - he cannot move.
- [27] Closeup: the hero screams at his creeper to run, pointing past the ravager.
- [28] The hero's eyes go wide - he finally understands what his jumpy creeper really is.
- [29] The creeper trembles and flickers green; the hero nods as he sees the charge in him.
- [30] For the first time the creeper turns toward danger instead of away, and runs.
- [31] The creeper charges the ravager hissing loud; the ravager swings its horned head.
- [32] The creeper swells, flashes white and explodes; the blast swallows both ravagers and every pillager.
- [33] Smoke drifts off the fresh crater; the raid bar lifts away and the hero steps toward the rim.
- [34] Villagers gather around the smoking crater and stare, faces lit by the hole.
- [35] Mom and Dad run to the hero; behind them the battered golem pushes itself up.
- [36] The Warden girl stands beside the hero - nobody laughs at the creeper now.
- [37] The hero walks to the crater's edge and kneels: something small lies in the ash - the name tag.
- [38] Closeup: the hero picks the name tag out of the ash and closes his fist around it.
- [39] Dawn: the hero reaches up and hangs the name tag on the Protector Stone while a town kid watches.
- [40] Kids gather at the stone asking about the tag; the hero tells them about the creeper scared of everything.
- [41] Closeup: the hero tells how the frightened creeper ran at the monster anyway, arms lifting.
- [42] Finale: the hero smiles at the camera by the Protector Stone - "Mine was Hiss." - and the frame fades.

## Self-Review (honest caveats)

1. Mute test: judged from key frames - every beat is carried by staging (cowering creeper, laughing crowd, raid, boom, crater, tag), not by captions. Not judged in motion.
2. At its word: every narrated promise has a visible act - hiss (02), tag (03/04/11), golem (05), Warden (06), birthday (07), cat (09), laughter (10/14/16), stomp (15), thunder (19), tile (20), raid (23), arrows (24), blast (25), cornered (26), run (27/30/31), boom (32), crater (33/34), tag in ash (37/38), tag hung (39), told (40/41), "Mine was Hiss" (42). Preflight's @word/promise checks pass 0 FAIL.
3. Watched all the way through: NOT in motion - I inspected all 43 key frames across the 11 CI sheets; the owner will judge the full motion from the tester HTML.
4. Follow it start to finish: yes - premise (everyone gets a protector) -> disappointment (a creeper) -> mockery -> fear beats -> raid -> Hiss runs at danger -> explosion -> grief -> the tag -> the stone -> "Mine was Hiss."

## Offline Critic Self-Audit

- NIM worker critic (`nvidia/nemotron-3.5-lightning-30b-a3b`, slot 1, 26.79s, 2416 tokens) returned 5 weak-beat notes, 3 continuity holes and a yes on the ending.
- Adopted: a clearer hiss reaction in 02 (worried expr + fall back), the golem really staged in 05, panic jumps at thunder (19/20).
- Considered, not adopted: a sonic shock for the Warden in 06 would read as an attack, not fear (her shock belongs to the raid, 25); laughter bursts in 10 would fight the hero's sad closeup - the bouncing bodies carry it.
- Continuity notes now answered on screen: Hiss is at the boom centre when he explodes (32), the crater he left is the site of 33/34, the raid bar lifts as proof, and the tag survives in the ash (37) before it is picked up (38) and hung (39).
- Ending: yes - the mockery ("walking bomb") becomes the literal save, and the last line names him.

### 6-point scorecard

| # | Point | Score | Evidence |
|---|-------|-------|----------|
| 1 | Concrete frame-0 paradox | 1 | Frame 0 is drawable muted: kids with giant protectors, the tiny hero bouncing in front; the creeper twist lands at 0.5s. |
| 2 | Vanilla mechanic = joke + climax | 1 | A real creeper swells and explodes; the raid (ravagers, pillagers, raid bar) is vanilla; fear charges the fuse. |
| 3 | 3 physical escalating tries | 1 | The cat leap (09), the chicken jump (13), the golem stomp + "walking bomb" (15-17), then the storm (19-22). |
| 4 | Bright opening + 2.0-2.6s beat pace | 1 | Bright day hook, ~2.5s per cue average; the longest cues carry sub_shots. |
| 5 | Costly causal act + witness | 1 | Hiss chooses to run at the ravager and explodes; the hero sees it point-blank, the town sees the crater. |
| 6 | Reframed callback + silent reveal | 1 | "Walking bomb" becomes the literal save; HISS tag -> memorial tag; "Nobody said anything" over the crater before the grief turn. |

Score: **6/6**.

OFFLINE_SELF_AUDIT: PASS - Qwen critic was skipped to preserve worker RPM (`skip_qwen=true`); this is an honest self-audit against the inspected CI sheets and static gates, not a claimed Qwen PASS.
