# Review — Villager Chaos: The Runaway Pumpkin

> **STATUS: ALL STATIC GATES PASSED (0/0) + TESTER EXPORTED/VERIFIED. CI VISUAL INSPECTION PENDING** (owner laptop-idle rule: no local renders — first real frame check happens on the CI smoke sheet before final render).

## Story (silent, 34 shots, 3600f = 120s, 16:9)

A mega pumpkin heist in four acts with a closed loop:

- **Act 1 DAY (01–04):** jackpot chest → bigger roof pumpkin spotted → woods peek → yoinked.
- **Act 2 SUNSET (05–10):** alley chase → anvil bonk → prank-watch → stall bump, pumpkin drops → CRUNCH bite → rig-watch peek.
- **Act 3 NIGHT (11–16):** rigged TNT chest BOOM → group tears → last pumpkin spotted + yoinked → golem chase → karma anvil bonks the prankster.
- **Act 3.5 DEEP NIGHT (17–29):** second heist — #002 spots #005 skulking with the pumpkin → alley chase round two → #005 trips and drops it into the pumpkin patch (this is what physically motivates the dawn recovery) → prankster loads a new prank → emerald consolation chest → helper #001 bonked round two → apple-tree snack pair → #001 catches #004 creeping on the patch pumpkin → golem charges him off → patch pumpkin spotted napping → bread-only chest deflation → sulking prankster watches.
- **Act 4 SUNRISE (30–34):** #001 recovers the pumpkin from the patch (time_skip) → shares slices, Challenge Complete truce → woods smirk → fresh roof pumpkin spotted → loop bite + fade-to-black.

Every beat is physical cause → effect via real props (chest, stall pumpkins, anvil, TNT boom, held
pumpkin/emerald/apple/bread items); no face-swap-only gags, no dialogue, no slow pans. The ending loop
is earned: the prankster watches the whole cycle, gets bonked and golem-chased for interfering, then
starts the bite himself — the audience sees the loop restart on purpose.

## Visual Cause -> Effect Ledger

- 01 chest opens -> pumpkin pops out -> #001 bounce + JACKPOT toast (stimulus: glinting chest).
- 02 #002 lookUp stall top (setup) -> hard cut to roof pumpkin (target) -> melting-derp spot face.
- 03/07/10/20/25/29 woods peek: watcher crouch/lean at tree -> idea face + "!" world mark -> eater bounces with held pumpkin (witness chain).
- 04/14 sneak: thief crouch-runs -> grab_stop beside victim -> reach + held-item handoff -> escape run; victim doubleTake -> shock face.
- 05/15/18/26 chase_sprint: runner + held pumpkin (18/26 variants), chaser behind -> whip pan at midpoint.
- 06/16/22 anvil_bonk_drop: effort face -> anvil falls -> bonk burst + dizzy face (karma chain; #004 rigs at 07/10, pays at 16).
- 08 stomp bump: #001 bumps stall -> pumpkin drops counter -> ground lane.
- 09/24/34 pickup_and_eat: walk to dropped pumpkin/apple -> grab grimace -> bite happy face + crunch burst (24 keeps SFX/faces; burst trimmed for budget).
- 11 chest_surprise(boom): reach -> TNT boom + debris burst -> jaw_scream.
- 12 group_react: synchronized lookUp -> snap to wrinkle_tear, cause item (smoking bits) in front of the group.
- 13/17/27/33 look_up_spot: spot on stall-top / lane / patch pumpkin (item rests above canopy y=4.05 or in air cells).
- 17 #002 spots #005 crouched in the lane holding the pumpkin (extra fig + crouch act).
- 19 stomp drop: #005 trips at the patch tree -> pumpkin rolls into the patch (PATCH_PT) — the plant the dawn recovery pays off.
- 21/28 chest_surprise gags: emerald pop (consolation) / bread pop (deflation) — new Chekhov props.
- 23/24 apple pair: alley-tree stomp -> apple drops in lane -> #003 grabs + munches (mini payoff inside the night act).
- 25 witness peek: #001 sees #004 creeping on the patch pumpkin (eater holds pumpkin at patch edge).
- 26 golem charge: #004 flees empty-handed (item_held=None) — patch pumpkin stays planted for dawn.
- 30 pickup from patch at sunrise (time_skip tag legitimizes night -> dawn).
- 31 payoff_share: handoff -> Challenge Complete toast (earned truce; the only share in the film).

## Camera grammar note

simkit `_locked_sub` rotates push/pull_back/orbit/crane drift; the raw-cam slow-pan gate bans
horizontal drift >=0.8m over >=24f while BAKED_CAM_FROZEN bans dead holds. Reconciled honestly in
`_sanitize_cams` (builder post-pass): XZ locked to each sub's end framing (boundary-aware span
assignment — bake end keys land exactly on sub starts), compiler elevation / look / fov life
preserved, snap_zoom and whip untouched; nudge pass lifts keys vertically out of solid blocks
first (preserves the XZ lock), +z drift only as fallback. Repeated setups (peek/chest twins) get
mirrored azimuths via `_vary_cam` so no two shots share a cloned camera. Result: vertical-tilt +
push/pull energy, zero horizontal pans.

## Sound (silent film — no TTS, no narration)

- Music: `up_happy.m4a` playful sections; `in_this_town_sad.m4a` (loop false) on tense/sad sections
  (chases, boom, sulk); village bed gain -28 across 01-34.
- SFX: `build_simulation()` pads + event cues to the Johnny-Test density floor (>=0.55/s target);
  meme-face beats carry their paired SFX (anime_wow/vine_boom/boing/bruh families).

## Gate / Preflight Output (final build)

- `preflight.py --strict`: **0 FAIL, 0 WARN** (34 shots / 3600f = 120.0s — topic's 2-minute long-form floor met exactly)
- `reference_gate.py --strict`: **0 FAIL, 0 WARN** (incl. SIM_TEMPLATE_CLONE — original pumpkin plot, cheat-order helpers)
- `common_sense.py --strict`: **0 FAIL, 0 WARN**
- `npm run typecheck`: clean (composition `VillagerChaosTheRunawayPumpkin` 1920x1080 registered)
- `test_direction.py`: 253 passed / 3 failed — identical pre-existing trio on clean tree, unchanged.
- Tester: `tools/tester/tester-villager-chaos-the-runaway-pumpkin.html` — `verify_tester` **0 FAIL, 0 WARN**.

## Per-Shot Visual Evidence

- Not yet inspected from real frames (no local render per owner rule). Placeholder until CI smoke
  sheet review; static gates + tester structure checks are the evidence for this draft.
