# Episode Plan — I Tried to Beat Minecraft Without Ever Jumping (Simulation, silent)

## 3-Question Retention Gimmick (MANDATORY — invented before coding)
1. **WHY are they acting?** v001 bet the whole village he can reach the tower bell with **zero jumps** — feet never leave the ground. Every villager is watching because the bet is public.
2. **WHAT is the goal?** Touch the bell emerald at the top of the tower hill without jumping once.
3. **WHY keep watching until the final 3 shots?** Every obstacle tempts a jump — a 1-block step (auto-step discovery), then an impossible 2-block wall that ends the run unless the crew builds dirt stairs together. The win only lands in the last 3 shots (grab → cheer → sunrise share), and the final woods-peek teases the sequel rule ("no walking?") so the loop replays.

## Story chain (cause → effect, silent)
Day: bet announced → #002 doubts → dirt dug → sprint auto-steps 1-block rise (toast AUTO-STEP!) → 2-block wall stops v001 cold.
Sunset: crowd stares → #003 sneaks to side chest → chest of stair blocks → v001+#002 split blocks (teamwork).
Night: karma anvil bonks #003 → night haul uphill → last dirt step placed → bell emerald grabbed, ZERO jumps → crew cheers.
Sunrise (time_skip tag): emerald shared, bet settled → #003 peeks from woods smirking (loop tease).

## Gates checklist (simulation topic rules)
- [x] Silent: zero narration/TTS/talk acts (narration.md is comment-only by design)
- [x] Meme faces on ≥4 shots (manic_kid, derp_bandaid, dizzy_grin, blank_stare_o, wrinkle_tear)
- [x] simToasts (8) + simSidebar on every shot ("NO JUMP RUN": Phase/Jumps 0/Height/Chaos)
- [x] Sky presets monotonic: square-day → square-sunset → square-night → sunrise tagged `time_skip`
- [x] Back half accelerates: 88–92f early cuts → 76–82f late cuts, escalating chaos meter 5→96
- [x] Loop: fadeBlack on final shot → Shot 01; woods-peek rematch tease
- [ ] `preflight.py --strict` for slug — run with final patch pass (SFX density/gaps verified by sim gates)
- [ ] Tester HTML (16:9) after strict gates pass

## Resume State
- Latest status (2026-12-28): anim/build_autokey.py rewritten with ORIGINAL 16-shot no-jump chain (Orchard template discarded); builds clean (safecraft common-sense PASS incl. monotonic sky + time_skip tag); wide storyboard preview.html generated from shot cards. Next: preflight --strict, fix any sim-gate FAILs, tester export, CI audit, review.md, render.
