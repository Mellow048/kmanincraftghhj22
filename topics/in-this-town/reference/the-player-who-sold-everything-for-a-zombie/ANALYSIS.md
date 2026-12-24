# Analysis — The Player Who Sold Everything For A Zombie

**Format:** Server Lore (Minecraft behaviour carries a human story). 29 shots, 62.3 s, 1080×1920 @ 30 fps.
**Logline:** A generous player sells every diamond he owns for a golden apple and a strong cage to keep a zombie librarian safe from the King's iron golem — then has three days to find a cure that the library says does not exist.

## 1. Why the story works

| Beat | Shots | What the viewer learns / feels |
|---|---|---|
| Hook | 01–04 | A diamond stall empties for **one golden apple and a tall glass cage**; hard cut to the zombie inside. Frame 0 is drawable with zero text. Twist in line 1: *"This player sold everything, but for a zombie."* |
| Threat | 05–08 | The King points at the cage; *"Cure him in three days... or my iron golem will smash that zombie."* Sam promises, holding the apple — he doesn't know how. |
| Search fails | 09–12 | Sam sprints to the library, pulls every book, reads page after page — no page says how to cure a zombie. The board reads **CLOSED**; Sam walks out empty-handed. |
| Temptation | 13–17 | Fog parts: a witch holds out a splash potion of weakness, laughs and walks away. Sam holds it tight and looks at Mr. Wren — *it might hurt him.* |
| Time burns | 18–21 | Day one: the apple is knocked away, Mr. Wren groans. Day two: Sam keeps a lantern vigil. Day three: the King returns with the golem. *"Time is up. Smash the zombie."* |
| Last resort | 22–26 | The golem advances. Sam closes his fist around the potion, runs for the cage and throws it; the apple goes in; Mr. Wren shakes — nothing; then **white sparks**: the librarian is back, Sam jumps up cheering. |
| Breathing-room ending | 27–29 | King stares → golem lowers its arm and looks to its master → they leave. Final image: the board flips to gold **OPEN**, cured Mr. Wren beside Sam both wave, *"Subscribe if you'd share everything for a friend."* |

**Setup → payoff ledger**

1. Golden apple bought with every diamond (01–02) → held (08) → pushed in after the potion (24) → cure (26).
2. Cage bought for Mr. Wren (02) → keeps him "safe" through the days (04, 18–19) → almost becomes his death trap under the golem (20–22) → opens after the cure (26–29).
3. Weakness potion from the witch (14–15) → deliberately not used because *it might hurt Mr. Wren* (17) → thrown as the last resort (24) → purple splash → cure (26).
4. King's three-day deadline (05–07) → day one (18) → day two (19) → day three + golem order (20–22) → cure stops the golem (26–27) → King leaves (28).
5. Library research (09–12) looks like a dead end, but establishes why a **potion + golden apple** is the only known cure route.

**Cost on screen:** every diamond spent, two days and nights of watching, and risking the one potion he feared on the last second while stepping between the golem and the cage. The payoff is earned, not gifted.

**No abrupt cutoff:** the transformation gets a reaction chain (King stares, golem lowers arm, King leaves) before the warm final tableau, held ~2 s with a Subscribe CTA.

## 2. Production pipeline that made it

- Sets built procedurally (`sets/build_sets.py`): market/plaza with a 3-block tall glass cage so Mr. Wren can't be jumped out of view, a tree ring, dense fog near/far so the set edge never shows.
- Choreography via `McShort` `ShotBuilder` (`anim/build_autokey.py`): `edge-tts` word alignments drive every action key, SFX and caption. Every actor key defaults to `gait: "idle"` so legs never pump while standing still.
- 5 set variants encode time of day: `market-day` (stall, King's first visit), `market-dusk` (library exterior), `market-night` (witch's fog + day one), `market-dawn` (day two, day three), `market-cured` (bright morning payoff).
- `raw.items` carries the apple and potion flights; `raw.bursts` are filtered through an explicit allowlist (`BURST_KEEP`) so only consequence bursts survive (gold apple sparkle, white cure flash, purple potion splash, subscribe gold).

## 3. Round-3 audit (shipped `render-141`)

| # | Flaw found | Fix |
|---|---|---|
| 1 | Shot 26 celebration truncated / over-long single setup | Line extended to 4.8 s and split via `sub_shots`: close two-shot (slumped → hears sound → looks up) → hard cut wide (white/gold sparkles cure Mr. Wren; Sam springs up, pumps fists, jumps twice; librarian nods and waves). |
| 2 | Random grey/dust/teal bursts everywhere ("auto-generated" feel) | `_add_shot` burst allowlist: only intentional gold/white/purple bursts in shots 01, 02, 03, 18, 24, 26, 29 survive. |
| 3 | Shot 08 golden apple unreadable | Sam holds the golden apple in both hands at frame 0 with `lift` for the full shot. |
| 4 | Shot 15 potion looked like a plain water bottle; no chest presentation in the handoff | Added layered-sprite support (`spriteOverlay` for `item/potion_overlay`) in engine + Tester; witch `patChest` → `reach` → Sam takes it at f28 → `lookHands`. Widened camera. |
| 5 | Shot 23 static/blocked staging, repeated framing | Full rework: locked camera, caged Mr. Wren left, golem right pointing at cage, Sam walks in → turns → looks at potion → determined nod → looks up at golem. |
| 6 | Golem vanished in shot 24 | Golem added at `[4.35, 0, 2.5]`, pointing f6–36, reacting shock f63; potion splash f63 + apple landing f65 bursts kept. |
| 7 | Shot 29 payoff board clipped | Gold burst trimmed to a single f53 hit and framing widened so OPEN board + both actors fit in the safe zone. |

Verification: `gate.py --step 3` 0 FAIL, `preflight.py --strict` 0 FAIL / 1 WARN (word count on [26]), `test_direction.py` 181 pass, `npm run typecheck` clean. Qwen returned `CRITIC_OFFLINE` HTTP 503 → Offline Critic Self-Audit recorded in `source/review.md`, render dispatched with `skip_qwen=true`.

## 4. Round-4 audit (owner frame-by-frame review of the MP4)

**What a viewer sees in the shipped MP4:**

1. **The weakness potion — the title prop of the whole story — is effectively invisible** in shots 15, 16, 17, 23 (a tiny pale-blue sliver, turned edge-on, buried in the hand/body), and barely a speck in shot 24.
2. **Shot 15 handoff is not readable:** the item switches owners without a visible chest-level presentation, reach, contact and receipt.
3. **Shot 16 clips Sam off the right frame edge** — the viewer cannot see who holds the potion.
4. **Shot 17 buries the raised hand in front of Sam's face;** shot 23 has the potion arm down at his side.
5. **Shot 24 is a Level-0 contradiction:** the line says *"He ran for the cage, tripped, and everything flew out of his grip"* while the pixels show Sam run, kneel, and scripted item flights. No visible throw, no anticipation, no hand release.

**Root causes:**

- `Actors.tsx` `heldObject`: `grip:"item"` drew flat items at `0.55` scale, grip `[-6, 2]`, using a flat item basis (x→up, y→forward) → bottle rendered sideways/edge-on inside the fist.
- `Mob.tsx`: no humanoid `g === "item"` anchor and the per-frame world-upright effect only ran for `g === "hang"` → raised arms (`lookHands`, `reach`, `patChest`) tipped the bottle flat.
- `compile.ts`: `item/potion_overlay` (a grayscale LA mask) was passed as `spriteOverlay` with no tint → pale blue-white liquid instead of the grey/purple weakness potion.
- Camera/staging buried the hero prop in shots 15/16/17/23 and contradicting narration was never rewritten when shot 24's action changed.

**Fixes (implemented in the engine + shots per the handbook):**

1. `src/minecraft/props/Item.tsx` — `itemMesh` accepts an optional sRGB `tint` (and light emissive lift); `compositeItemTexture` multiplies the grayscale overlay mask by the tint in canvas before caching (cache key includes tint). `src/minecraft/types.ts` — compiled-only `spriteOverlayTint?: string`. `src/director/minecraft/compile.ts` — `item/potion_overlay` gets the purple tint (`#b784ff`, matching the POTION burst palette). `src/minecraft/Items.tsx` — flying items pass `spriteOverlayTint` too. `tools/tester/tester.html` — mirrors the tinted overlay compositing so review matches render.
2. `src/minecraft/Actors.tsx` — `grip:"item"` is held bottom-centre `[0, 0]`, upright, base scale `16·s·0.82–0.85` with faint emissive.
3. `src/minecraft/mobs/Mob.tsx` — humanoid `g === "item"` places the item's bottom at the fist (`[-1, 10.6 − by, −4.2]`), forward-facing basis, and the per-frame effect keeps it upright and facing the mob forward even when the arm is raised.
4. Shot redesigns: **15** locked closer medium two-shot with chest presentation → reach → contact pop → Sam raises + looks; **16** tighter framing keeping both Sam (potion up) and the laughing witch fully in frame; **17** close-up on Sam's raised hands/potion, then cut to Sam + caged Mr. Wren; **23** medium close, potion held up at chest, look at it → determined nod → look toward golem/cage; **24** rewritten line *"He ran for the cage and threw the weakness potion at Mr. Wren."* staged as sprint → plant/wind-up → potion leaves hand on a visible arc → purple splash on Mr. Wren, golden apple flies/lands, golem reacts in frame, Sam finishes near the hatch (continuity with shot 26).

Because narration clip `06-cure` (lines 22–29) changes, CI regenerates that clip and shots 22–29 shift timing; shots 01–21 stay frame-identical. The shipped MP4 is patched frame-exactly by splicing old 0–799 + new 800–967 + old 968–1249 + new 1250–end with the new audio.

## 5. Transferable craft rules

- **The hero prop must read at 25% zoom on a phone** in the hand, upright, correctly tinted, in front of the torso, facing the lens.
- **Handoffs are 5-beat mini-scenes:** present → reach → contact → switch → hold/look.
- **Never let a single contradiction stand:** if the narration says "tripped" and the staging kneels, rewrite the beat to the strongest readable action (the throw) and stage all 7 steps.
- **One camera per beat, but every beat in the shot must be a new staging idea.**
- **Bursts are a budget:** keep only consequence bursts.
- **Give the payoff room to breathe:** reaction chain before the final tableau.
