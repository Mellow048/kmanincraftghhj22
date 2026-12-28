# Episode Plan — I Tried to Beat Minecraft Without Ever Jumping (Simulation, silent)

## 1. Story Snapshot (fill BEFORE coding!)
- **Title/rule:** I Tried to Beat Minecraft Without Ever Jumping — v001 bets the village he can touch the tower bell emerald with ZERO jumps (feet never leave the ground).
- **3-Question Retention Gimmick:**
  1. WHY are they acting? The bet is public — the whole village watches whether v001's feet stay planted.
  2. WHAT is the goal? Touch the bell emerald at the top without jumping once.
  3. WHY keep watching to the final 3 shots? Every obstacle begs for a jump; the 2-block wall looks impossible until the crew builds dirt stairs (auto-step = no jump). Win lands at shots 13–15; shot 16 teases the sequel rule.
- **Chain:** bet → #002 doubts → dirt dug → auto-step discovery → 2-block wall stops him → crowd stares → side chest of stair blocks → teamwork split → karma anvil → night haul → last step placed → bell grabbed (0 jumps) → sunrise share → woods-peek rematch tease (loop).
- **Light arc:** Day → Sunset → Night → Sunrise (time_skip tag on shot 15).

## 2. Reference Study Ledger (MANDATORY — verified against real files on disk!)
- `topics/simulation/README.md` — hard rules borrowed: locked tripod cuts + snap_zoom (zero slow pans), zero talk acts, ≥4 meme faces, simToasts+simSidebar, SFX spam ≥0.45/s, monotonic sky arc Day→Sunset→Night→Sunrise.
- `topics/simulation/VISUAL-GRAMMAR.md` + `SOUND.md` — face/toast/sidebar grammar and event-locked SFX recipe applied per shot via simkit helpers.
- `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md` — owner laws applied: no repetitive dead holds, camera matched to actor energy, no climax-killing whiplash, earned payoff with witness (crew watches the grab).
- `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md` — 29 cues / 260 words (digest-verified): shortest-reference floor; borrowed its "every beat must earn the next" causal-chain discipline for the obstacle escalation.
- `topics/in-this-town/reference/gary-overslept/ANALYSIS.md` — 1.80s median shot (digest-verified): borrowed fast-cut pressure; back-half cuts accelerate 92f → 76f.
- Digest floor checked (`reference_gate.py --digest`): shortest reference 29 cues/260 words — this silent build is shot-card driven (16 shots), faces/toasts/SFX carry the beats instead of words.

## 3. 6-Point Baseline Scorecard (>= 5/6 or rewrite yourself — MUST match actual files!)
1. Concrete goal + stakes in Shot 01: 1 — toast "NO JUMP RUN / #001 bet the whole village" + emerald framed high.
2. Numbers/clock pressure: 1 — sidebar Jumps counter stays 0 while Height climbs 0→4 and Chaos 5→96.
3. Escalating obstacles with causal pivots: 1 — auto-step works (1-block), wall blocks (2-block), chest solves, anvil punishes.
4. Costly visible act in final third, witnessed: 1 — night dirt-stair build + grab, whole crew reacts shot 14.
5. Light/sky shift at payoff: 1 — sunrise share after night grab (tagged time_skip).
6. Loop callback to Shot 01: 1 — fadeBlack + woods-peek rematch tease ("no walking?").
Self-score: 6/6.

## 4. 7-Step Key-Verb Action Plan (Level 3–4 Only — >= 3 shot-linked rows for 12+ cues!)
- auto-step (04): feet on flat ground -> 1-block rise ahead -> lean-in anticipation -> step-up motion with zero jump -> boot contacts top block -> toast AUTO-STEP fires -> sidebar Jumps stays 0
- sneak-open (07-08): front route walled -> side alley visible -> crouch-sneak anticipation -> lid lifts -> hand contacts chest -> stair blocks revealed -> blocks enter the build
- bonk (10): #003 hauling blocks overhead -> anvil shadow falls -> flinch anticipation -> anvil drops -> contact bonk -> dizzy face snap -> blocks scatter to the crew
- place-grab (12-13): dirt block in hand -> bell emerald one step above -> aim anticipation -> block placed -> boot steps up -> hand contacts emerald -> ZERO JUMPS toast
- share (15): emerald held high at sunrise -> #002 steps in -> open-hand anticipation -> handoff contact -> bet settled on screen -> loop tease from woods

## 5. Burst Allowlist (Consequence Only — MUST match EVERY `raw.bursts` shot in autokey.json!)
- Shot 03 — dirt pickup burst: cause = v001 digs/grabs dirt blocks (eat_crumbs-style consequence burst from simkit pickup).
- Shot 10 — anvil impact burst: cause = anvil bonk contact on #003.
- Shot 13 — bell grab burst: cause = hand contacting bell emerald, win moment.
No other bursts in autokey.json; no decorative bursts.

## 6. Worker Queue (Use When Available — Never Stall!)
- Worker OFFLINE at authoring (keys_configured=0) — local gates only, no stalls.

## 7. Fast-Model Double-Check Loop (Always Re-Run Once After Final Edit!)
- [x] `build_autokey.py` clean (safecraft common-sense PASS)
- [ ] `preflight.py --strict` — in progress (sim gates patched at source: simkit locked cuts, cam_bake static-cut)
- [ ] `tester.py --copy --raw --build-only` + verify_tester after strict pass

## 8. Critique Plan (Protect Worker RPM!)
- Self-audit only while worker offline; one batched critique after tester export.

## 9. Resume State (Update After Every Step!)
- Latest status (2026-12-28): 16-shot original chain rebuilt; sim slow-pan fixed at generator level (simkit locked holds + cam_bake static-cut), wide/monotone/rear-cam/zone fixes in build_autokey.py, PLAN §§1–9 filled. Next: preflight --strict → tester HTML → verify → commit.
