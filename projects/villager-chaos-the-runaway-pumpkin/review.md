# Review — Villager Chaos: The Runaway Pumpkin

> **STATUS: ALL STATIC GATES PASSED (0/0) + TESTER EXPORTED/VERIFIED. CI VISUAL INSPECTION PENDING** (owner laptop-idle rule: no local renders — first real frame check happens on the CI smoke sheet before final render).

## Story (silent, 21 shots, 2114f ≈ 70s, 16:9)

A mega pumpkin heist chain with a closed loop:
Jackpot chest (01) -> bigger pumpkin spotted on the stall (02) -> woods peek (03) -> yoink (04) ->
alley chase (05) -> anvil bonk (06) -> prank setup (07) -> stall bump, pumpkin drops (08) -> CRUNCH bite (09) ->
rig-watch peek (10) -> rigged TNT chest BOOM (11) -> group tears (12) -> last pumpkin spotted (13) ->
yoinked again (14) -> golem chase (15) -> karma anvil on the prankster (16) ->
sunrise recovery from the patch (17, `time_skip`) -> share/truce, Challenge Complete (18) ->
woods smirk (19) -> fresh roof pumpkin spotted (20) -> bite + fade-to-black loop (21).

Every beat is physical cause -> effect via real props (chest, stall pumpkins, anvil, TNT boom, held
pumpkin items); no face-swap-only gags, no dialogue, no slow pans. The ending loop is earned: the
prankster watches the whole cycle, gets bonked for it, then starts the bite himself — the audience
sees the loop restart on purpose.

## Visual Cause -> Effect Ledger

- 01 chest opens -> pumpkin pops out -> #001 bounce + JACKPOT toast (stimulus: glinting chest).
- 02 #002 lookUp stall top (setup) -> hard cut to roof pumpkin (target) -> melting-derp spot face.
- 03/07/10/19 woods peek: watcher crouch/lean at tree -> idea face + "!" world mark -> eater bounces with held pumpkin (witness chain).
- 04 sneak: thief crouch-runs -> grab_stop beside victim -> reach + held-item handoff -> escape run; victim doubleTake -> shock face.
- 05 chase_sprint: runner + held pumpkin, chaser behind -> whip pan at midpoint.
- 06/16 anvil_bonk_drop: effort face -> anvil falls -> bonk burst + dizzy face (karma pair, setups at 07/10 read as the rigging).
- 08 stomp bump: #001 bumps stall -> pumpkin drops counter -> ground lane.
- 09/21 pickup_and_eat: walk to dropped pumpkin -> grab grimace -> bite happy face + crunch burst.
- 11 chest_surprise(boom): reach -> TNT boom + debris burst -> jaw_scream.
- 12 group_react: synchronized lookUp -> snap to wrinkle_tear, cause item (smoking bits) in front of the group.
- 13/20 look_up_spot: low-angle spot on the stall-top pumpkin (item rests above canopy, y=4.05).
- 15 chase_sprint with golem chaser (tense).
- 17 pickup from patch edge at sunrise (time_skip tag legitimizes night -> dawn).
- 18 payoff_share: handoff -> Challenge Complete toast (earned truce; the only share in the film).

## Camera grammar note

simkit `_locked_sub` rotates push/pull_back/orbit/crane drift; the raw-cam slow-pan gate bans
horizontal drift >=0.8m over >=24f while BAKED_CAM_FROZEN bans dead holds. Reconciled honestly in
`_sanitize_cams` (builder post-pass): XZ locked to each sub's end framing, compiler elevation /
look / fov life preserved, snap_zoom and whip untouched; plus a nudge pass that lifts any key out
of solid set blocks. Result: vertical-tilt + push/pull energy, zero horizontal pans.

## Sound (silent film — no TTS, no narration)

- Music: `up_happy.m4a` gain 0 playful sections (01, 06, 16+); `in_this_town_sad.m4a` (loop false,
  gain -1) on tense sections 05, 11, 12, 13; village bed gain -28 across 01-21.
- SFX: 64 cues, 18 distinct names, 0.91 cues/s — stamped by `build_simulation()` pads + event cues.

## Gate / Preflight Output (final build)

- `preflight.py --strict`: **0 FAIL, 0 WARN**
- `reference_gate.py --strict`: **0 FAIL, 0 WARN** (incl. SIM_TEMPLATE_CLONE — original pumpkin plot, cheat-order helpers)
- `common_sense.py --strict`: **0 FAIL, 0 WARN**
- `npm run typecheck`: clean (composition `VillagerChaosTheRunawayPumpkin` 1920x1080 registered)
- `test_direction.py`: 253 passed / 3 failed — identical pre-existing trio on clean tree, unchanged.
- Tester: `tools/tester/tester-villager-chaos-the-runaway-pumpkin.html` (16 embedded files,
  9705.5 KB) — `verify_tester` **0 FAIL, 0 WARN**.

## Per-Shot Visual Evidence

- Not yet inspected from real frames (no local render per owner rule). Placeholder until CI smoke
  sheet review; static gates + tester structure checks are the evidence for this draft.
