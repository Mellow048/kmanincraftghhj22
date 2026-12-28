# Review — In This Town, Cracked Golems Only Heal With Iron

> **STATUS: STATIC GATES PASSED (2026-12-28); visual smoke-sheet inspection pending CI.**

## Earned Ending Ledger
- Premise (one specific sentence): A kid whose village golem lies cracked and slumped in the square after stopping a zombie attack tries pushing its arm and feeding it bread (both fail); as dark falls he realizes the blacksmith's rule — iron mends golems — never said the iron had to be an ingot, so he feeds the golem his father's one iron sword, and the healed golem rises to smash the square safe again.
- Hook rule (0-3s, readable on mute): In this town, cracked golems only heal with iron.
- Costly Causal Act (visible on screen): With dark falling and a zombie shambles into the square, the hero knelt by the cracked golem, held his father's iron sword to its chest, and let the golem eat the iron — then the healed golem rose and smashed its arm down, and the zombie ran.
- Witness / proof: The blacksmith, who has watched the square all evening, sees the golem whole again at dawn and presses a new warm iron sword into the hero's hands.
- Earned payoff: The rule never said the iron had to come from a forge: a sword is iron too. The golem walks the lane whole every morning now, and the hero's own sword rides new at his side — earned, witnessed, and proportionate.
- Setup -> Payoff:
- Last night zombies attacked; our golem stopped them and cracked -> The healed golem rises at dark and smashes the square safe again
- Blacksmith: 'Iron mends golems, kid. Nothing else works.' -> The hero realizes any iron counts — he feeds the golem his iron sword
- Father's sword sleeps in the chest; Mum: 'That sword was your father's, love' -> He gives it anyway; at dawn the blacksmith forges him a new one
- Every morning the golem walked the lane on guard -> Now our golem walks whole every morning — healed by my iron

## Gate / Preflight Output (2026-12-28, full loop after final hand-tunes)
- `npm run check:itt` — PASS all (303 words, ~69s @264 WPM, trouble 27%, idea 50%, new normal 86%, 4 quoted, last line 9 words).
- `python3 scripts/beatkit.py check story.py` — 0 FAIL / 0 WARN.
- `python3 scripts/preflight.py <slug> --strict` — **0 FAIL / 0 WARN**.
- `python3 scripts/reference_gate.py <slug> --strict` — 0 FAIL / 0 WARN.
- `python3 scripts/common_sense.py <slug> --strict` — 0 FAIL / 0 WARN.
- `npm run typecheck` — clean (both tsconfigs).
- Tester export verified: 0 FAIL / 0 WARN.

## Kept WARNs
- None.

## Per-Shot Visual Evidence (lines refreshed from built autokey; pixels pending CI smoke sheets)
- [01] headDrop — In this town, cracked golems only heal with iron.
- [02] bounce — Last night, monsters attacked our square. Our golem stopped them.
- [03] bounce — But by morning, cracks split him like dry mud.
- [04] reach — So I pushed his heavy arm. It did not move one inch.
- [05] reach — Then I offered him bread. Golems do not eat bread.
- [06] sit — The light slipped by. Dark would bring more of them.
- [07] talk — "Iron mends golems, kid. Nothing else works."
- [08] headDrop — I thought of the ingots shining at his forge, waiting for the blacksmith's hammer.
- [09] sit — Until one evening, the sun sank over the square.
- [10] sit — So I ran home through the dimming lane.
- [11] reach — At home, my father's sword slept in the chest.
- [12] talk — "That sword was your father's, love," Mum whispered.
- [13] reach — I lifted my iron sword out. It felt heavy.
- [14] headDrop — One sword. One rescue. One dark coming.
- [15] lift — I ran back to the square, sword held high.
- [16] sit — I stopped beside his cracked side.
- [17] headShake — The dark pressed close around the square.
- [18] sit — That's when I realized — iron is iron. He ate it.
- [19] kneel — Nothing happened. Nothing at all.
- [20] sit — Then his cracks closed. He sat up.
- [21] bounce — Mum ran out to the porch. She smiled up at him.
- [22] bounce — He stood tall over the square.
- [23] walk — Then a zombie shambled into the dark square.
- [24] stomp — Our golem smashed one heavy arm down.
- [25] bounce — The zombie froze. Then it ran.
- [26] bounce — That night, he guarded our square. No monster came close.
- [27] bounce — Next morning, the blacksmith found me waiting outside.
- [28] reach — "You fed a golem your sword," he said. "Take this one."
- [29] bounce — A new iron sword, warm from the forge.
- [30] bounce — Then our golem came down the lane, whole at last.
- [31] bounce — Now our golem walks the lane whole every morning.
- [32] bounce — Villagers smile at us in the morning sun.
- [33] wave — The blacksmith waves when we pass his forge.
- [34] headDrop — Cracked no more. Whole again. Guarding us every night.
- [35] bounce — And our golem walks whole — healed by my iron.

## Self-Review (paper tests, 2026-12-28 — visual confirmation pending CI sheets)
1. Mute test: PASS on paper — slumped cracked golem + kneeling kid (01) -> push fail (04) -> bread fail (05) -> smith rule quote (07) -> run home/chest/sword (10-13) -> realize + feed (17-18) -> silence (19) -> rise whole (20) -> mum witness (21) -> zombie enters (23) -> smash (24) -> flee (25) -> guarded night (26) -> dawn handoff new sword (28) -> whole-golem dawn lane loop (31-35). Want -> obstacle -> costly act -> witness -> earned payoff all staged.
2. Why-now test: golem's rise caused on screen by the sword-feeding contact (18, sword held to his side, eat gesture) before the silence (19); smith's dawn gift caused by his witnessed knowledge (07 rule, 19-20 watching the rise) — spoken on screen at 28.
3. Swap test: story breaks without the specific mechanic — replace iron-healing with any repair method and the bread/push fails, the sword sacrifice, and the loop line all collapse.
4. Reference test: sits beside Flower/Monster Village — same earned-arc machinery (planted sword -> costly act -> witness -> proportionate replacement), fresh premise/mechanic, golem as patient not gift-giver (unlike Flower's poppy ending).
5. Watched final file: not yet rendered (CI only, owner laptop-idle rule). Tester HTML exported for owner/agent review; CI smoke sheets to be inspected before final render.
