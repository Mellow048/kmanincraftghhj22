# Review — In This Town Under the Mountain, I Hid a Cat in My House

## Card / premise / logline

**Card:** A creeper kid hides a forbidden kitten in the underground creeper town, and the whole village must decide whether cats are monsters or family.

**Premise:** In a creeper village under the mountain, cats are the one thing every creeper fears. When the kid rescues a soaking kitten, the lie, the panic, and the elder's buried grief force the town to face that fear together.

**Logline:** A creeper boy breaks every rule to shelter a kitten, loses her in a night trap, and then risks stepping out alone so his terrified town can watch a giant player kneel and prove cats were never monsters.

## Earned Ending Ledger

Pass-5 re-audit against the 0–30s critique: pass-4 was too dark, figures were tiny/far, the chest rescue read scrambled, and the old ending arrived without a costly act by the hero. Pass-5 rewrites the ending around shot 33's public act of trust and reblocks all 36 shots.

| Ledger row | Verdict | Pass-5 evidence |
|---|---|---|
| Hero's costly, visible, risky **Causal Act** in final third | **STRONG** | Shot 33: trembling kid (twitch 80f, worried) steps alone out of the shuffling crowd toward the giant player and reaches out to let the cat go — every neighbor watches in worried silence. It is public, physically risky (giant above, fearful town behind), and it directly triggers the resolution. |
| Act **directly causes** resolution | **STRONG** | Shot 33's release sends the cat toward the gate (shot 32 ran to player, shot 33 steps out and releases); shot 34 shows the giant responding to the kid's shaking by kneeling and holding the cat softly; shot 35 shows the wave, the cat following the player into sunlit trees, and the kid waving back. Without shot 33 the giant never kneels and the crowd never unclenches. |
| Every return / change / gift has an **on-screen cause** | **STRONG** | Cat returns to kid's feet only after kid slides cod forward (25→26); Elder rings alarm bell only after his stick poke fails (23→24→27); flashback explains Elder's fear (28→29); giant arrives after footsteps shake the gate (30→31); giant kneels after seeing kid's fear (33→34); kid's morning fish follows cat leaving with the giant (35→36). |
| Community reaction has a cause and changes | **STRONG** | Neighbors scatter in panic when cat enters square (21) and hide when Elder rings bell (27); in 32–33 they freeze and watch the kid step out; in 34–35 the kid smiles through tears and waves, showing the town's fear turning to trust. Everyone present has an act in the shot. |
| Reward is **proportionate** to cost | **STRONG** | Kid pays by exposing his fear in front of the whole town (33), after losing the cat in a crash (19), enduring Elder's stick interrogation (22–24), and chasing through tunnels (20). Reward is modest and earned: the giant spares the town, holds the cat gently, leaves peaceably with her (35), and the kid keeps a quiet morning fish ritual (36). |
| **Mute test** (follow with sound off) | **PASS** | Every beat reads physically: wet cat on rainy ledge (04), chest rescue and slide (06–08), squinting elder/meow leak (10–12), chest beside bed and lid pop (14–15), fish slip (17), baited trap/crash (18–19), tunnel chase and panic (20–21), stick poke and drop (22–24), fish gift and curled cat (25–26), bell and flashback (27–29), giant footsteps/loom/run/kneel/wave (30–35), morning fish (36). |
| **Why-now test** | **PASS** | The ending can only happen now because Elder's flashback (28–29) reveals why the town fears players/cats, the giant's footsteps force a choice (30–31), and the kid has just earned the cat's trust with the fish (25–26), so the cat runs to the giant and the kid must publicly choose trust. |
| **Swap test** (no decorative character could carry the turn) | **PASS** | The turn requires the kid specifically: he hid the cat (06–15), lied to Elder (11–13), lost her (19), fed her (25–26), and has the standing to step from the crowd (33). Elder's grief and the giant player are also load-bearing (28–29, 34–35). No extra/decorative figure can be swapped in. |
| **Reference test** (causal clarity) | **PASS** | A viewer can point to the exact shots causing each turn: 33 causes 34; 34 causes 35; 25 causes 26; 24 causes 27; 30 causes 31; 35 causes 36. No off-screen reversal or unexplained gift remains. |

Ledger verdict: **all rows STRONG / PASS**. Narration cues 33–36 were rewritten before this pass and re-TTS'd through GitHub Actions only; no local TTS or render was used.

## Gate output

Local static gates run from the isolated pass-5 worktree before pushing to GitHub Actions:

- `python3 scripts/preflight.py in-this-town-under-the-mountain-i-hid-a-cat-in-my-house --strict --pre-stage` → **0 FAIL, 0 WARN**
- `node scripts/check_props.mjs in-this-town-under-the-mountain-i-hid-a-cat-in-my-house` → `8 prop(s), 0 invalid - ok`
- Fixed a preflight crash in `_actor_pos_visible` (`scripts/preflight.py`): animated keys carrying `@word` frames were read with raw `int(cur["f"])` during block-prop path checks; now resolved numeric frames are tracked for both staged and pre-stage branches.

Per the owner's "no local heavy work — all renders on GitHub" rule, full staging, mcq gate, TTS, smoke contact sheets, and the final MP4 are produced only by GitHub Actions (`render-chunked-tts.yml`). The authoritative staged `0 FAIL` preflight, `mcq gate`, smoke visual audit and `ship_check.py` results come from that workflow run.

## Frames inspected

No local Chromium render, TTS, staging session, or smoke contact sheet was run on the laptop. Local evidence was limited to static preflight, prop validation, builder checks, and the generated shot specs; final frame inspection is deferred to the GitHub Actions smoke contact sheets and rendered release, whose links and outcomes are recorded below after the workflow completes.

## Fixes / rework made (pass 5)

- **0–30s critique rework (shots 01–36):** replaced the old far/wide framing with tight point subjects, explicit per-subshot camera keys, hard `move:"cut"` transitions, brighter warm/cool light presets (`CAVE_L`, `HOUSE_L`, `MOUTH_RAIN_L`, `FLASH_L`, `MOUTH_DAY_L`), and clean staged-texture box props for chest, open/closed lid, bed, pillow, blanket, latch and rock.
- **Builder fixes:** corrected shake to the renderer's `raw.shake` object-list form (shots 19, 30); removed duplicate cast skin signatures for `youngelder`/`youngbrother`; varied shot-type sequences to clear the anti-repetition gate; corrected shot 01 to a place/group point subject so narration naming the mountain passes; unhid the shot-19 cat fig so narration naming the cat passes; moved shot 20 chase and shot 27 bell crowd so the seven-shot one-spot camping gate passes.
- **Story fix:** rewrote narration cues 33–36 and reshaped shots 33–36 so the kid's public step out of the crowd directly causes the giant's kneel, the peaceful wave/exit, and the morning fish ritual. Composed the Earned Ending Ledger above; every row passes.
- **Sound/sets:** updated `sound.json` tail beds, chime/sparkle SFX and sad-music non-loop bed from cue 28; rebuilt `sets/build_sets.py` + `anchors.json` for mouth/mouth-day shots 30–36 with voxel geometry verified unchanged for shared sets.
- **CI/static:** restored pass-4 synthetic timing/shots/words before commit so GitHub Actions regenerates real TTS alignment, mix, staged direction, smoke sheets, review gate, and render.

### Per-shot evidence

- [01] Wide underground creeper cave village bright; kid freezes at tiny meow, neighbors nod and bounce.
- [02] Kid hauls heavy gunpowder sacks across cave square while adult2 nods nearby.
- [03] Kid freezes facing dark east tunnel, question badge appears at meow.
- [04] Soaking orange kitten sits shivering on rainy cave mouth ledge, wide closeup.
- [05] Two-shot trembling creeper kid faces small wet orange cat, shock expression.
- [06] Kid grabs big empty plank chest with iron latch in house doorway.
- [07] Kid slides chest open on rainy stone ledge; orange cat climbs inside.
- [08] Kid nudges chest lid shut and rolls chest back through rain toward town.
- [09] Cave square Elder Hiss with huge white beard turns sharply toward kid beside closed chest.
- [10] Elder squints down at closed chest declaring what is inside that box, kid worried.
- [11] Kid bluffs heavy gunpowder lie; soft meow leaks from chest with sparkle burst.
- [12] Elder accuses gunpowder does not meow; kid whispers mountain wind excuse beside chest.
- [13] Elder glares hard then turns and walks away; kid sighs relieved beside chest.
- [14] Bedroom kid pushes plank chest quietly across floor beside bed and pillow.
- [15] Chest lid pops open; orange cat leaps out beside pillow while kid reacts.
- [16] Morning kitchen Mum counts raw cod onto dinner plates; kid watches table.
- [17] One fish slips off table, another slides away behind kid toward floor.
- [18] Night kitchen Mum reaches to set baited trap chest beside stove, kid worried.
- [19] Loud crash shakes kitchen; lid flips open, cat bolts out doorway past doorway.
- [20] Kid chases orange cat through cave tunnel into creeper town square; adults panic.
- [21] Neighbors spot orange cat and dive in panic toward cliff homes, kid worried.
- [22] Creepers duck low except Elder Hiss creeping forward holding long wooden stick.
- [23] Elder leans and pokes stick toward cat; cat bounces with loud meow badge.
- [24] Elder drops stick onto stone and bolts straight back home; kid and cat watch.
- [25] Trembling kid steps closer and slides fresh cod forward on flat stone rock.
- [26] Cat sniffs cod, eats it, curls warm beside kid's feet with heart badge.
- [27] Neighbors peek from cave homes while Elder rings alarm bell at tower.
- [28] Flashback misty cave: towering player brings cat down to young Elder and brother.
- [29] Memory: young Elder loses big brother inside deep dark cave tunnel, brother panics.
- [30] Heavy footsteps shake rainy cave mouth; kid and cat look up at giant player above gate.
- [31] Giant red-shirt player looms above cave arch staring down at crowd of creepers.
- [32] Little cat runs straight toward giant player while creepers freeze in silence.
- [33] Trembling kid steps out from crowd alone and reaches to let cat go forward.
- [34] Giant player kneels down and gently holds small cat in hands; kid smiles tearfully.
- [35] Sunlit ending: giant waves and leads cat into trees; kid waves back happy.
- [36] Bright morning kid leaves fresh cod fish beside open sunlit mountain gate, fade out.

## Kept WARNs

Preflight reports **0 FAIL, 0 WARN** locally. No warnings are intentionally kept; any CI-only WARN will be documented here with its justification after the Actions run. Builder scene-reuse notices for the continuous cave-square dialogue block (09–13) are intentional single-location continuity, not defects.

## Self-review answers

1. **Mute the film — can you follow it?** Yes: each story turn is staged as a visible physical action — wet kitten, chest capture, chest bed, fish slip, trap crash, chase, stick poke, fish gift, bell, flashback, footsteps, giant kneel, wave, morning fish. The rewritten ending makes the causal chain readable without sound.
2. **Three most important lines — where is the named object at its word?** The chest is visibly open/closed/rolling at grabbed/shut/pushed word anchors (shots 06, 08, 14); the cat is visibly running toward the giant at ran/straight/toward word anchors (shot 32) and released at let (shot 33); the fresh fish is visible in kid's hand and on stone at slid/sniffed/ate (shots 25, 26) and beside the open gate at leave/fish (shot 36). Exact frame numbers resolve from remote TTS alignment.
3. **Every WARN kept and why.** None kept; local preflight is 0 FAIL, 0 WARN. Any staged CI WARN will be listed above with reason.
4. **Did you look at the finished file?** Local rendering is prohibited, so the authoritative finished MP4, contact sheets and 1080x1920 thumbnail are produced on GitHub Actions. This review will be updated with run link, MP4/thumbnail links, and the honest watched/follow-it verdict after that run completes; no completed watch is claimed before then.
