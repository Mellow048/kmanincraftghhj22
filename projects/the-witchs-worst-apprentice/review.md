# Review — `the-witchs-worst-apprentice` (V4 23-Shot Rework)

**Status:** `APPROVED` — full restage on 4 purpose-built set variants (`witch-lab` lit+cauldron `[01]`–`[05]`, `witch-lab-dead` dead fire+cauldron `[06]`–`[07]`, `witch-night` dead fire+cauldron `[08]`–`[17]`, `witch-dawn` dead fire + broken pot `[18]`–`[23]`) with prop storytelling on every beat (green vapor column + pop `[03]`, flat broom flight over the roofs `[05]`, seven stoppered jars that pop on `@popped` `[11]`, chair tipping on `@chair` `[14]`, pot shards + smoke collapse `[18]`–`[19]`, broom descent + laugh `[20]`, two-wave garden regrowth `[22]`). Verified on green CI smoke audit `51281716799` (all 6 sheets, every shot covered).

## Earned Ending Ledger
- **premise:** A witch hires a new apprentice every year and never keeps one; the hero is number eleven, left alone to stir a smoking cauldron and keep the fire alive until moonrise.
- **cost_act:** The fire dies, the wrong herbs go in, the pot spits a smoke creature made of every mistake — the hero chases it through the house into the herb garden, stands in front of it, then breaks the pot and tells the truth.
- **witness:** The cat on the shelf (unimpressed opinions), the smoke creature itself (stops and holds a fistful of stems), and the witch, who lands at the gate, sees the mess, and laughs instead of firing her.
- **payoff:** The smoke collapses "like a candle"; the garden grows back twice as fast; the green smoke is still alive in the shed and the hero — still number eleven — feeds it on Sundays.
- **setup -> payoff:** one-rule fire (`[04]`) -> fire out (`[06]`); stirring job (`[02]`) -> pot broken on purpose (`[18]`); never-kept apprentice (`[01]`) -> "She kept me. Number eleven." (`[21]`); moonflowers eaten by the creature (`[15]`) -> garden regrown twice as fast (`[22]`).

## Per-Shot Visual Audit (`51281716799`)
- [01] (`sheet.png`, `f=0,34`): PASS — Three-quarter hook: hero and witch both framed at the simmering cauldron in the warm lit lab; hook readable on frame 0.
- [02] (`sheet.png`, `f=206`): PASS — Wide two-shot of the lab: witch, hero and the green cauldron smoke all inside frame, bookshelves behind.
- [03] (`sheet.png`, `f=303`): PASS — Medium on hero at the pot as green smoke pops up out of the cauldron; matches "full of green smoke... boil until moonrise."
- [04] (`sheet_2.png`, `f=372`): PASS — Over-shoulder on hero with the witch pointing at the fire; "Never let the fire go out." lands with the caption.
- [05] (`sheet_2.png`, `f=453`): PASS — Low-angle: witch flat on her broom flying over the roof, hero small below; "grabbed the good broom and flew off over the roofs."
- [06] (`sheet_2.png`, `f=493`): PASS — Close-up of the dead fire with hero beside it; "The fire went out. Of course it went out."
- [07] (`sheet_2.png`, `f=593`): PASS — Follow-rear: hero hurrying down the lantern-lit path toward the garden; "ran to the garden... wrong herbs."
- [08] (`sheet_3.png`, `f=680`): PASS — Medium: pot spitting green smoke up the shelves; matches "The pot started spitting. Green smoke crawled up the shelves."
- [09] (`sheet_3.png`, `f=756`): PASS — Over-shoulder on the bookshelves with the cat perched on the shelf; "The books were screaming. The cat had opinions."
- [10] (`sheet_3.png`, `f=826`): PASS — Medium: large green smoke creature risen from the pot with hero braced in front; "I tried to stir it calm. It stirred me back."
- [11] (`sheet_3.png`, `f=858`): PASS — Wide: shelf jars popped open with cat and hero in frame; "Every jar on the wall popped at once."
- [12] (`sheet_4.png`, `f=981`): PASS — Medium: the smoke creature sits up behind the counter with a clear blocky face and arms, hero watching; "Then the smoke sat up. It grew a face. It grew arms."
- [13] (`sheet_4.png`, `f=1058`): PASS — Three-quarter: the creature standing inside the house, hero looking up at it; "It was made of everything I got wrong, and it was in the house."
- [14] (`sheet_4.png`, `f=1118`): PASS — Wide: the chair tipped behind the creature and hero ducking toward the door; "knocked the witch's best chair over and went for the door."
- [15] (`sheet_4.png`, `f=1212`): PASS — Follow-rear in the herb garden: hero chasing the looming green creature as white moonflowers sit in the foreground; "I chased it into the herb garden. It was eating the moonflowers."
- [16] (`sheet_5.png`, `f=1287`): PASS — Three-quarter: hero planted in front of the creature between the moonflower beds; "I got in front of it and held my ground."
- [17] (`sheet_5.png`, `f=1377`): PASS — Close-up on hero with the creature stopped and holding a fistful of white stems in front of the stone; "It stopped. It just stood there, holding a fistful of stems."
- [18] (`sheet_5.png`, `f=1481`): PASS — Medium: hero at the counter with the broken pot and green shards, witch watching from the left foreground; "I told the truth, and I broke the pot."
- [19] (`sheet_5.png`, `f=1532`): PASS — Medium: smoke creature gone, hero alone at the shattered pot on the counter; "The smoke fell apart, and the spell went out like a candle."
- [20] (`sheet_6.png`, `f=1665`): PASS — Three-quarter: witch landed at the gate looking at the mess before the damaged house with hero beside her; "The witch landed at the gate. She looked at the mess. Then she laughed."
- [21] (`sheet_6.png`, `f=1706`): PASS — Close-up: witch and hero face each other with the `XI` number sign overhead and `ELEVEN` caption; "She kept me. Number eleven."
- [22] (`sheet_6.png`, `f=1813`): PASS — Wide: garden regrown to golden flowers and trees around the lantern post with hero and witch; "the garden grew back twice as fast that year."
- [23] (`sheet_6.png`, `f=1942`): PASS — Establishing: witch in foreground looking into the shed where the green smoke creature and hero are visible; "And the green smoke still lives in the shed. I feed it on Sundays."

## Kept WARNs
- `check:itt` (3 non-blocking style WARNs kept for this owner-style script): no explicit "Until one afternoon" turn line, no "That's when I realized" idea line, no "Now..." new-normal opener — the short is 62 s with the beats landing on the limiter instead. 0 FAIL, no AI clichés, 273 words, median 6 words/sentence.
- `preflight.py --strict`: `0 FAIL, 0 WARN`; `--pre-stage`: `0 FAIL, 0 WARN`.
- `mccheck/gate.py --base public/mc-preview/the-witchs-worst-apprentice/short --step 3`: `0 FAIL, 0 WARN` across all 23 shots.
- `test_direction.py`: `181 passed, 0 failed`.
- `npm run typecheck`: `0 errors`.

## Offline Critic Self-Audit
- Conserving shared NIM worker RPM (`audit_only=true` / `skip_qwen=true` per `standards/FINAL_QUALITY_ASSURANCE.md`). Completed honest manual frame-by-frame self-audit across all 6 smoke sheets from green CI run `51281716799`.
- Confirmed 6/6 quality checks: Concrete Hook, Visual-Narration Match (every key verb and prop is literal: broom flight, jars popping, chair tipping, moonflowers held, pot breaking, smoke collapsing, garden regrowing, smoke in the shed), Staging & Clarity (lead always in safe zone with clear head/chest sightlines), Pacing & Silence, Emotional Arc & Cost, and Earned Ending & Callback.

## Self-Review Answers
1. **If you watched it on mute, would you follow it?** Yes — the hooked shot-frame shows the witch and apprentice at the cauldron, then the fire dies, the witch flies off, the kid fetches the wrong herbs, the pot spits green smoke that becomes a face-and-arms creature, it knocks a chair over and eats the moonflowers outside, the kid stands in front of it and smashes the pot, the smoke vanishes, the witch lands and laughs, the `XI`/`ELEVEN` sign lands the "kept her" beat, the garden blooms and the creature is fed in the shed.
2. **Does every shot take the narration at its word?** Yes — "flew off over the roofs" is a real flat broom flight above the roof (`[05]`), "every jar popped" is seven jars opening on `@popped` (`[11]`), "chair over" is a tipped chair (`[14]`), "fistful of stems" is the white stems in the creature's hand (`[17]`), "broke the pot" is pot shards + smoke collapse (`[18]`–`[19]`), and "garden grew back" is a two-wave regrowth (`[22]`).
3. **Are there any broken rigs, floating parts, or placeholder props?** No — props sit on surfaces/counter lines in every sheet, the creature reads as a deliberate blocky green smoke figure with face and arms, and the 4 set variants keep fire/pot state consistent shot to shot.
4. **Does the ending feel earned and complete instead of abrupt?** Yes — the witch's landing/laughing beat, the `ELEVEN` payoff, the twice-as-fast garden, and the final shed reveal where the smoke now lives and is fed on Sundays close the loop on the opening "never kept one" line.
