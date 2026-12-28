# Review — In This Town, Stray Cats Only Follow Fish

> **STATUS: STATIC GATES PASSED (2026-12-28); visual smoke-sheet inspection pending CI.** All offline gates green — see below. Inspect every fresh CI smoke sheet before final render.

## Earned Ending Ledger
- Premise (one specific sentence): A kid whose stray cat Miso ignores his empty hands every evening watches cats trail the neighbors' fish hands home; when Miso stays out past sunset while a zombie shambles down the lane, he risks Mum's last dinner fish from the chest, carries it high through the dark lane, and Miso trails his fish hand all the way home.
- Hook rule (0-3s, readable on mute): In this town, stray cats only follow fish.
- Costly Causal Act (visible on screen): When the sun sinks and a zombie shambles toward his frozen cat, the hero runs home, takes the family's last dinner fish from the chest against his mum's gasp, and carries it high through the dark lane so Miso trails his hand home.
- Witness / proof: Mum watches from the porch as the cat trails the fish hand home, then hands her hungry kid warm bread while Miso eats the fish beside them.
- Earned payoff: The rule never said the fish had to be neighbor-owned: carrying the fish is enough for the cat to follow, the cat gets fed after the walk home, Mum quietly replaces his dinner with warm bread, and now Miso follows his fish hand home every night.
- Setup -> Payoff:
- Mum keeps one fish in the chest for my dinner ('Don't touch that fish, love') -> The hero takes our last fish and finally gives it to Miso; Mum replaces his dinner with warm bread on the porch
- Mina's cat follows her fish pieces everywhere and gets fed every night -> Miso follows the hero's fish hand home step by step, and only then eats beside him
- The hero stands in the dark lane with both hands totally empty while the zombie keeps coming -> The hero runs out holding that fish high and Miso trails his hand past the zombie
- Every evening, three cats trailed the fish seller home while the hero walked home empty-handed -> Now stray cats follow our fish hand every evening and Miso comes home before dark

## Gate / Preflight Output (2026-12-28, full loop re-run after final hand-tunes)
- `npm run check:itt` — PASS all (310 words, ~70s @264 WPM, median 5 w/sentence, trouble 25%, idea 55%, new normal 94%, 4 quoted, last line 9 words).
- `python3 scripts/beatkit.py check story.py` — 0 FAIL / 0 WARN.
- `python3 scripts/preflight.py <slug> --strict` — **0 FAIL / 0 WARN**.
- `python3 scripts/reference_gate.py <slug> --strict` — 0 FAIL / 0 WARN.
- `python3 scripts/common_sense.py <slug> --strict` — 0 FAIL / 0 WARN.
- `python3 scripts/test_direction.py` — 253 passed / 3 failed; verified IDENTICAL 253/3 on the clean tree (pre-existing sandbox texture gaps, zero regressions from this film).
- `npm run typecheck` — clean (both tsconfigs).
- Tester export verified: 0 FAIL / 0 WARN.

## Kept WARNs
- None. (An earlier 1-WARN lane-night same-area streak warning was cleared by the final blocking pass.)

## Per-Shot Visual Evidence (lines refreshed from built autokey; pixels pending CI smoke sheets)
- [01] bounce — In this town, stray cats only follow fish.
- [02] bounce — Every evening, three cats trailed the fish seller home.
- [03] bounce — But I walked home carrying nothing every time.
- [04] headDrop — My own cat had a name. We called her Miso.
- [05] bounce — She always slept by our fence after supper.
- [06] talk — Mum kept one fish in the chest for my dinner.
- [07] headShake — "Don't touch that fish, love," Mum says.
- [08] bounce — Next door, Mina's cat followed her fish pieces everywhere.
- [09] bounce — Mina shared her little fish pieces with her cat.
- [10] headDrop — Until one evening, Miso stayed out past sunset.
- [11] walk — I called her name again and again until dark.
- [12] reach — So I held out warm bread and called her again.
- [13] headShake — Miso sniffed the bread slowly. Then she turned away.
- [14] reach — I held a poppy out too. She did not move one inch.
- [15] headDrop — Bread was nothing. Poppies were nothing too.
- [16] walk — Then the sun sank. A zombie shambled into our lane.
- [17] panicJump — Miso froze behind the fence. The zombie kept coming.
- [18] panicJump — "Come home, Miso! Please!" I shouted into the dark.
- [19] headDrop — So I stood there carrying nothing at all.
- [20] walk — That's when I realized what Mina's white cat was doing.
- [21] headDrop — It followed her steps, not her dinner.
- [22] bounce — I ran home through the dark lane.
- [23] reach — Back home, I opened the chest wide.
- [24] doubleTake — "That's your dinner, love," Mum gasped.
- [25] reach — I took our last fish. My stomach growled loud.
- [26] bounce — Then I ran out, holding that fish high.
- [27] bounce — Miso lifted her head. Her ears went straight up.
- [28] bounce — So I walked home slow. And Miso followed me.
- [29] panicJump — The zombie shuffled closer. Miso hissed past my feet.
- [30] bounce — Step by step, she trailed my fish home.
- [31] bounce — Mum watched from the porch. Then she smiled at us.
- [32] reach — Mum handed me warm bread. "Eat up, love," she said.
- [33] throw — Miso got the last fish from me. She ate beside me.
- [34] bounce — Now stray cats follow when we carry fish.
- [35] bounce — And Miso follows me home for fish every night.

## Self-Review (paper tests, 2026-12-28 — visual confirmation pending CI sheets)
1. Mute test: PASS on paper — hook contrast (fish hand vs empty hands, shot 01) -> three failed tries with visible refusals (11 call, 12-13 bread sniff/headShake, 14-15 poppy stillness) -> sunset/zombie clock (16-17) -> earned silence carrying nothing (19) -> wording-gap idea (20-21) -> costly dinner-fish act (23-25) -> cat trails fish hand past zombie (26-30) -> Mum witnesses + bread replacement (31-32) -> cat fed beside hero (33) -> dawn loop callback (34-35). Want -> obstacle -> costly act -> witness -> earned payoff all staged.
2. Why-now test: Mum's smile + bread (31-32) caused on screen by her porch witness of the fish-hand walk (30-31) — no narrator excuse. Cat's follow caused by carried fish (rule planted 01-02, Mina evidence 08-09, realization 20-21).
3. Swap test: story breaks without the specific rule — replace cats/fish with any animal/food and the tries, silence, zombie past-fish walk, and loop line all collapse. Specific, not generic-sad-kid.
4. Reference test: sits beside Flower/Monster Village — same earned-arc machinery (planted fish -> costly act -> witness -> proportionate reward), fresh premise/mechanic, no copied plot/species/prop/lines.
5. Watched final file: not yet rendered (CI only, owner laptop-idle rule). Tester HTML exported for owner/agent review; CI smoke sheets to be inspected before final render.
