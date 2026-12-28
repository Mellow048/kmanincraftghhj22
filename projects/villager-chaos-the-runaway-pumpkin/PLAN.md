# Episode Plan — Villager Chaos: The Runaway Pumpkin

## 1. Story Snapshot
- **Slug / Topic:** `villager-chaos-the-runaway-pumpkin` / `simulation`
- **Composition id:** `VillagerChaosTheRunawayPumpkin` (16:9 `1920x1080`, silent)
- **One-line premise:** #001 cracks open the market chest and finds ONE mega pumpkin; #003 steals the even bigger stall-roof pumpkin, anvils fall, a rigged TNT chest booms at night, the golem chases the last pumpkin-thief — and at sunrise #001 shares pumpkin slices with #002 while #004 spots a FRESH pumpkin on the stall and bites it (loop!).
- **3-Question Retention Gimmick (MANDATORY for `simulation`):**
  - **Why are they fighting / acting?:** The mega pumpkin pops out of the chest in Shot 01 — a visible prize everyone wants (shots 01–03).
  - **What is the goal?:** Own the mega pumpkin — tracked on screen by the `sim_sidebar` PUMPKIN CHAOS counter (Pumpkins 0→1→2).
  - **Why keep watching?:** The pumpkin keeps escaping — stolen (04), chased (05), bonked (06), dropped (08), boom-rigged chest (11), golem night chase (15) — will #001 ever get to EAT it? Paid off at sunrise share (31), then a fresh pumpkin restarts the loop (33–34).
- **Frame-0 hook (0-3s):** #001 flings open the market chest and a giant pumpkin pops out; his jaw-scream face fills the frame. Drawable by a 9-year-old with zero text.
- **Costly causal act:** #001 wrestles the mega pumpkin and BITES it instead of hoarding it (09), then at sunrise he SHARES it with #002 (31) — the pumpkin is given away, ending the fighting.
- **Witness:** #003 watches from the woods the whole episode (03/07/10/19) and the whole square group-reacts to the boom (12).
- **Setup -> Payoff:**
  1. Mega pumpkin pops from the chest (01) -> #001 bumps the stall, it drops, he bites it (08–09) -> sunrise share (31).
  2. Bigger pumpkin on the stall roof spotted by #002 (02) -> #003 yoinks it (04) -> alley chase + anvil bonk (05–06).
  3. #004 rigs the chest with TNT in the woods (07/10) -> #003 opens it at night: BOOM (11) -> karma anvil on #004 (16).
  4. Last pumpkin glowing on the stall at night (13) -> #005 yoinks it, golem chases (14–15) — the night goal.
- **7-Beat Visual Chain:** `[1] chest pops mega pumpkin` -> `[2] bigger roof pumpkin spotted / stolen` -> `[3] BUT anvil bonks the chaser; SO #001 bumps his own pumpkin off the stall` -> `[4] toasts: JACKPOT! / YOINK! / BONK! / KABOOM!` -> `[5] day -> sunset -> night -> sunrise` -> `[6] hoard-and-bite reversed to share slices` -> `[7] fresh pumpkin on the stall roof — IT STARTS AGAIN`
- **Cast & scenes (2 DISTINCT base zones, honest count):** `square-day/square-sunset/square-night/square-dawn` = 1 base zone (`organic_village`); `market-alley-sunset/market-alley-night` = zone 2 (custom Stage alley). Max consecutive per set variant: 5 (`square-dawn` 17–21). Cast: v001–v005 villagers + iron golem — all real rigs via simkit helpers.

## 2. Reference Study Ledger (verified on disk — craft only, NEVER plot)
- [x] `topics/in-this-town/reference/monster-village-part-1/` (`README.md`): measured `175.0s`, 67 cuts, median shot `2.55s`; craft borrowed: "The premise can be read from the character contrast before the story explains the town" + named details revisited as clues. Applied originally: the premise (everyone wants the mega pumpkin) is readable from the chest-pop gag before any text, and the stall-roof pumpkin is a planted clue that pays off at 04 and again at 20.
- [x] `topics/in-this-town/reference/enderman-parents/` (`README.md`): measured `105.6s`, 50 cuts, median shot `2.03s`; craft borrowed: recurring held detail ("Pumpkins, looking down... recur as visual details. The final look pays off details the viewer has already seen") and the silent reveal hold. Applied originally: the pumpkin prop recurs at 01/02/04/08/09/13/18/20 and the deadpan `blank_stare_o` beats before each escalation mirror the silent-hold craft.

## 3. 6-Point Baseline Scorecard (>= 5/6 — honest, sim-adapted)
- [x] Frame-0 mute-readable concrete paradox (0/1): `1` — chest pops a giant pumpkin into a screaming villager's face (01).
- [x] Real vanilla Minecraft mechanic drives joke + climax (0/1): `1` — chests pop loot, anvils fall and bonk, TNT rigged chest booms, golem chases thieves — all real vanilla physics gags (01/06/11/15).
- [x] 3 physical escalating tries (no talking-head filler) (0/1): `1` — lift the roof pumpkin (02→04 steal), chase through alley (05), bump-and-bite at the stall (08–09), each escalates the pumpkin chaos.
- [x] Bright opening + 1.5–3.5s beat pace + >= 2 distinct base zones (0/1): `1` — day square opening, 34 shots / 3600f (120s), 2 base zones (square/alley), light arc Day→Sunset→Night→Sunrise.
- [x] Costly causal act + visible witness on screen (0/1): `1` — #001 gives away pumpkin slices at sunrise (31) after biting it himself (09); #003 witnesses from the woods (32) and the square group-reacts (12).
- [x] Reframed callback + earned silence + breathing end (0/1): `1` — deadpan `blank_stare_o` holds before booms (07/10), fresh-pumpkin loop bite with fade (20–21).
- **Score: 6/6**

## 4. 7-Step Key-Verb Action Plan (Level 3–4)
- `(open chest (01): prev market calm -> stimulus #001 at chest -> anticipation lid flips -> motion chest pops open -> contact mega pumpkin revealed -> consequence jaw-scream face + JACKPOT toast -> persistent state pumpkin claimed)`
- `(steal (04): prev #002 mooning at roof pumpkin -> stimulus #003 sneaks -> anticipation crouch approach -> motion yoink + sprint -> contact pumpkin in #003 hands -> consequence chase begins -> persistent state roof pumpkin gone)`
- `(bonk (06/16): prev sprint under awning -> stimulus anvil overhead -> anticipation glance up too late -> motion anvil drops -> contact bonk + dizzy face -> consequence chase stops / karma paid -> persistent state victim dizzy)`
- `(bump + bite (08–09): prev #001 guarding his pumpkin -> stimulus stall bump -> anticipation grab -> motion pumpkin drops, #001 wrestles and bites -> contact teeth on pumpkin -> consequence CRUNCH toast -> persistent state pumpkin claimed by mouth)`
- `(boom (11): prev rigged chest at night -> stimulus #003 opens -> anticipation lid flips -> motion TNT blast + smoke -> contact jaw-scream -> consequence group tears (12) -> persistent state chest wrecked)`
- `(share (31): prev sunrise truce -> stimulus #001 offers slice -> anticipation #002 reaches -> motion handoff of pumpkin -> contact both hold slices -> consequence Challenge Complete -> persistent state loop resets at 33)`

## 5. Burst Allowlist (Consequence Only)
- shot 06: anvil bonk star burst (anvil drops on #002 mid-chase)
- shot 08: stall-bump dust burst (mega pumpkin knocks #001 into the stall)
- shot 09: crunch burst (#001 bites the mega pumpkin)
- shot 11: TNT chest explosion debris burst (#004's rigged chest)
- shot 16: karma anvil bonk burst (#004 bonked by the rigged anvil)
- shot 19: patch-drop thud burst (#005 trips, mega pumpkin rolls into the patch)
- shot 22: bonk burst (#001 rushes to help, anvil round two)
- shot 30: sunrise patch-dig puff burst (#001 digs the pumpkin free)
- shot 34: bite burst (#004 bites the loop pumpkin)

## 6. Worker Queue
- Status check is 0 RPM; if `NIM_WORKER_OFFLINE` (exit 4) / no key, work proceeds solo without stalling. Qwen is skipped during draft iteration (agent self-critique + static gates first).

## 7. Fast-Model Double-Check Loop
- [x] `python3 scripts/preflight.py villager-chaos-the-runaway-pumpkin --strict`
- [x] `python3 scripts/reference_gate.py villager-chaos-the-runaway-pumpkin --strict`
- [x] `python3 scripts/test_direction.py`
- [x] `npm run typecheck`
- Re-run the whole loop once after the final edit.

## 8. Critique Plan (Protect Worker RPM — 0 NIM RPM draft)
- [x] Export tester HTML (`python3 scripts/tester.py <slug> --copy --raw --build-only`) and review in browser BEFORE any CI.
- [ ] Draft CI smoke only after owner approval: `render-chunked-tts.yml` `audit_only=true`, inspect sheets, fill `review.md` honestly.
- [ ] Final render `audit_only=false`.

## 9. Resume State
- **Last completed:** Short #3 EXTENDED + RE-GATED + RE-EXPORTED (quality pass). 34 shots /
  3600f (120.0s — the simulation topic's 2-minute long-form floor, met exactly) silent 16:9.
  Act 3.5 deep-night second heist (17–29) added: #005 drops the mega pumpkin into the patch
  (19, motivating the dawn recovery), emerald/bread chest gags, apple-tree snack pair, golem
  charges #004 off the patch. Dawn act renumbered 30–34.
  `preflight --strict` 0/0, `reference_gate --strict` 0/0 (incl. SIM_TEMPLATE_CLONE pass),
  `common_sense --strict` 0/0, typecheck clean, test_direction 253/3 (pre-existing trio only),
  tester verify 0/0 (`tools/tester/tester-villager-chaos-the-runaway-pumpkin.html`).
  Composition `VillagerChaosTheRunawayPumpkin` registered in `src/Root.tsx`.
- **Next exact command:** none locally — owner agents pull branch; CI render later
  (`render-chunked-tts.yml`, inspect smoke sheet, then fill review.md per-shot evidence).
- **Resolved watch items:** sky="dawn" unsupported -> sunrise via sunset preset (`square-dawn`)
  + `time_skip` tag on shot 30; camera grammar reconciled via boundary-aware XZ-lock in
  `_sanitize_cams` (vertical/fov life kept, horizontal pan zero, no frozen spans, no cloned
  setups via `_vary_cam` azimuth mirrors); burst budget trimmed to the proven 10-object cap
  (§5 above); SFX density held >=0.55/s by `build_simulation()` pads.
- **Do-not-regenerate warning:** builders are hand-tuned (`anim/build_autokey.py` post-pass
  relabels shots 11/21/28, mirrors repeated cameras, trims bursts, sanitizes cams). Re-run
  builders directly if sets change; never recopy the orchard template (SIM_TEMPLATE_CLONE gate).
