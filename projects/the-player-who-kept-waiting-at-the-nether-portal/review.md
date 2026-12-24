# Review — The Player Who Kept Waiting At The Nether Portal

## Card / Premise
Every Sunday, Tao logs in for ninety seconds, walks straight into a nether portal, and comes straight back out with one obsidian block missing from his inventory. Dara notices from the inventory logs and stays up one Sunday to watch him. There is no second portal on the server: just one cold, unfinished frame, four blocks tall. Every week Tao places one block on the stack beside it and walks back. Two years of Sundays, one hundred and four blocks, and the frame is still one block short. The frame was built by his brother, who made the only rule — never leave a portal unfinished, something always comes through — and died before he could finish it. On the last Sunday Tao places the final obsidian block, lights the portal, and waits on the spawn side. Three weeks later the portal is still open, and nobody has come through.

## Earned Ending Ledger
- **Premise (one specific sentence):** A player who has repeated the same ninety-second Sunday login for two years is finally seen: he does not travel anywhere through the portal — he adds one block a week to the unfinished frame his dead brother left, and on the last Sunday he finishes it, lights it, and waits for whatever his brother promised would come through.
- **Reference comparison (why equal-or-better):** A Server Lore story built from concrete Minecraft objects and rules: a lit/unlit nether portal frame with one visibly missing block, an obsidian stack, an inventory-log tally board reading SUNDAYS 104 BLOCKS, a rule sign reading NEVER LEAVE A PORTAL UNFINISHED, an hourglass, a ledger, and a real weather change (rain) for the brother's rule memory. The mystery is paid off with physical actions — placing blocks on the stack, the final block going into the frame top, the flint strike lighting the purple portal, and the open portal standing empty three weeks later.
- **Hook image (0–3s, visible on mute):** Tao in a bright plaza walking straight into the cold obsidian frame; the sign NEVER LEAVE A PORTAL UNFINISHED is already readable beside it.
- **Protagonist's specific flaw / difference:** Tao keeps a ritual instead of speaking: ninety seconds every Sunday, never builds anything, never explains, and quietly keeps his brother's unfinished frame one block short.
- **What the hero actively tries (scenes):** Tao makes his Sunday run through the portal frame (01–03); Dara asks him once and he deflects (04–05); Dara stays up to watch and catches the missing obsidian (06–08); Tao shows there is no second portal and only the unfinished frame (09–10); he places one block a week and walks back (11–12); the brother's rule and death play out in the rain (13–15); Dara counts 104 blocks from the logs and realizes the frame is one short (16–18); Tao places the final block and lights it (19); he stays on the spawn side (20); three weeks open, nobody comes through (21–22).
- **What it costs the hero (Causal Act, visible on screen):** Tao gives up two years of Sundays and keeps the frame deliberately incomplete because finishing it and lighting it means testing his brother's warning alone. At the end he has finished it, lit it, and waited three weeks for a brother who never comes back through.
- **Who witnesses it / how they know:** Dara asks (04), watches from behind the crates (06–07), and works out the 104-block count from the ledger and tally board (16–17). She stands beside Tao at the open portal in the final shot (22).
- **Setup → Payoff list:** (1) Rule sign NEVER LEAVE A PORTAL UNFINISHED (01, 10, 13–14) → Tao finishes and lights the frame anyway (19) → portal open and empty (20–22). (2) One obsidian block missing from his inventory (08) → each Sunday's block goes onto the stack beside the frame (08, 11, 12) → final block goes into the missing top slot (19). (3) Tally board SUNDAYS 104 BLOCKS + ledger (16–17) → the frame is one block short (18) → the final block is placed (19). (4) Dara's curiosity (04–06) → she witnesses the count (16–17) → she stands with Tao at the end (22).
- **Every return / change / gift — its on-screen cause:** Tao's weekly block is the visible cause of the missing inventory slot; the stack beside the frame grows one block at a time; the frame's missing top cell is filled on the last Sunday and the purple portal surface appears only when Tao strikes flint; the storm in 13–15 marks the brother's rule memory and is gone once the frame is lit.
- **Final community / relationship payoff and why it follows from proof:** Dara, who spent the film reconstructing Tao's ritual from logs, ends standing next to him in front of the open portal. It follows because she is the only other person who saw the routine, the count, and the unfinished frame.
- **What the hero receives vs what he earned (proportion):** Tao receives nothing through the portal — only the finished frame and Dara beside him. He earned the finished frame with two years of Sundays and 104 logged blocks.
- **Closest failure risk:** The weekly block and final block could read as generic floating cubes if the in-hand obsidian prop, the stack landing, or the top-slot fill drifts off the camera; keep the held obsidian visible in 08/11/19, the cube landing on the stack in 08/11, the missing top cell visible in 10/18, and the lit purple surface appearing only at the flint strike in 19.

## Gate Output
- `python3 scripts/stage_composition.py ThePlayerWhoKeptWaitingAtTheNetherPortal`: `TOTAL: 0 FAIL, 0 WARN over 22 shots -> PASS`.
- `python3 scripts/mccheck/gate.py --base public/mc-preview/the-player-who-kept-waiting-at-the-nether-portal/short`: `TOTAL: 0 FAIL, 0 WARN over 22 shots -> PASS`.
- `python3 scripts/preflight.py the-player-who-kept-waiting-at-the-nether-portal`: `0 FAIL, 1 WARN` — narration [08] "missing" advisory; shot 08 explicitly animates the held obsidian being placed onto the stack and the hand becoming empty (`held` f0 none → f7 tao-obsidian → f31 none, cube flies to stack).
- `python3 scripts/test_direction.py`: `181 passed, 0 failed`.
- `npm run typecheck`: clean.

## Frames Inspected
- Staged direction + HTTP Tester preview inspected across all 22 shots at mid-shot and action beats: 02 (120/135/149/160/173), 06 (370/390), 07 (415), 08 (486/493/503/511/528), 11 (670/678/698/708/723), 12 (740/750/775), 16 (1011/1026/1048/1066), 17 (1095), 19 (1194/1206/1220/1228/1236/1246), 22 (1375/1410/1420/1426), plus one mid frame for every other shot (52/141/210/276/337/389/445/577/639/820/907/980/1154/1215/1279/1340/1398).
- Confirmed Tao walks through the cold frame and back out (02), Dara crouches behind the crates watching (06) and the shot cuts to Tao entering the frame at night (07), Tao holds the obsidian prop and places it onto the stack in 08 and 11, the obsidian cube sits on the stack top in 12/18 and fills the top frame cell in 19, the flint strike spawns the purple burst and the purple portal surface at f51+ (19), and the final two-shot shows Tao and Dara facing the open portal with the Subscribe burst (22).
- Tester preview limitation: the lightweight Tester draws blockProps without FX textures (the obsidian cube prop appears tan) and does not draw storm rain; the production Remotion renderer uses `block/obsidian` and `raw.storm` (verified resolved in `direction.json` for 13/14/15). CI smoke/render frames are the source of truth for rain and cube texture.

## Fixes Made
- Rebuilt the plaza as one physical set in four states (`plaza-day`, `plaza-night`, `plaza-rain`, `plaza-open`) with a real four-block-tall obsidian frame footprint: pillars at x=-1 and x=2, lintel bridge at x=0, and the single missing top cell at (1,3,0) = world (1.5, 3.5, 0.5). The lit state fills that cell and adds a purple portal surface spanning the 2×3 opening.
- Replaced the old floating-label story props with physical objects: raised rule sign with per-character glyphs NEVER LEAVE A PORTAL UNFINISHED, tally board on posts with SUNDAYS / 104 / BLOCKS glyphs, Dara's log desk with ledger papers, hourglass, obsidian stack beside the frame, and supply crates.
- Added real held props and animated block actions: `tao-obsidian` held in 08/11/19, cube prop flying from Tao's hand onto the stack in 08/11, cube filling the frame's missing top cell in 19, flint_and_steel in 19, purple burst and portal surface at the lighting beat, and Subscribe burst + toast in 22.
- Added real 3D storm rain and overcast look to shots 13–15 (`raw.storm` keys, rain density, splash) on `plaza-rain` so the brother's rule memory reads grey, wet, and cold instead of a sunny day.
- Locked and varied cameras: wide, medium, over-the-shoulder, close-up, low angle, high angle, dutch, detail, and two-shot; removed extra cuts except the intentional sub-shot cut in 07 (Dara watching → Tao entering the frame).
- Cast skins switched to InThisTown (`wide/itt_red` for Tao, `wide/itt_girl` for Dara) and every actor key defaults to `gait: idle` with walk only on real movement paths.
- Extended narration [10] to "Just an unfinished frame, cold, four blocks tall." to match the physical 3×4 frame with one missing top cell.

## Self-Review Answers
- **Mute test:** Silent read: Tao walks into a portal frame in a plaza → Dara asks; Tao deflects → Dara hides behind crates watching Tao go through at night → Tao places an obsidian block on a stack, empty hand → wide shows the cold frame with a missing top block → Tao adds another block and walks away → rain: Tao points at the rule sign, arms crossed, kneels at the frame → Dara at desk with tally board 104 BLOCKS and ledger → Tao looks up at the gap in the frame → Tao places the final block, strikes flint, portal turns purple → Tao stands before the lit portal → Tao and Dara stand before the open portal, Subscribe.
- **At its word:** Spoken nouns and verbs match on-screen props/actions: Sunday ritual (weekly block placement, day/night sets), ninety seconds (portal run 02/07), nether portal (obsidian frame + purple lit surface), unfinished frame four blocks tall (pillars + bridge + one missing top cell), one obsidian a week (held obsidian, stack, tally board), brother's rule (sign text), rain (storm in 13–15), 104 blocks (tally board glyphs + board close-up in 17), final block and lit portal (19), three weeks open with nobody coming through (20–22).
- **Watched / follow it:** Every turn follows from the last: Dara's question → she watches → she finds the one missing obsidian → she counts the logs → the missing block is the frame's gap → Tao finishes the frame and waits; the ending answers the brother's rule directly because nothing comes through.
- **Why-now / reference test:** Uses the upgraded continuous-direction framework with symbolic word timing, physical set props, held item switches, animated block placement, lit portal surface, real storm weather, and staged gate/smoke verification. Stands beside *The Player Who Sold Everything For A Zombie* with a specific visual premise, a repeated on-screen ritual, a physical payoff, and a clear emotional ending.

## Per-Shot Evidence (22-shot remaster — staged Tester frames + CI smoke sheets)
- [01] Bright plaza, Tao walks toward the cold obsidian frame; rule sign NEVER LEAVE A PORTAL UNFINISHED visible; Tao tag on.
- [02] Tao walks from the plaza straight through the frame opening (hidden behind the pillar then out the far side) and back out; word-timed keys at @portal/@through/@back.
- [03] Wide plaza beat: Tao back at the frame after the run; the server watching two years of the same loop.
- [04] Night two-shot at the desk: Dara turns to Tao and asks what he does on the other side; Tao looks down.
- [05] Close-up Tao: head shake, fast talk, shrug, then turns toward the frame.
- [06] Wide night: Dara crouched behind the crates watching Tao stand at the frame.
- [07] Dutch shot with intentional sub-shot cut: Dara crouched watching → cut at @in-12 to Tao walking into the frame in the dark and emerging.
- [08] Tao holds the obsidian prop, places it onto the obsidian stack beside the frame (cube flies to stack), then his hand is empty and his expression drops — one obsidian missing from his inventory.
- [09] Wide day frame: Tao points at the gap and shakes his head — no second portal.
- [10] Low angle: cold unfinished frame with the missing top cell clearly open and the rule sign beside it; Tao arms crossed.
- [11] Tao holds the obsidian, places the block onto the stack, then turns and walks back across the plaza.
- [12] Detail on Tao reaching up to the stack top beside the rule sign — one obsidian a week.
- [13] Rain: Tao points at the rule sign — his brother built the server and made the only rule.
- [14] Rain over-shoulder on the rule sign: "Never leave a portal unfinished… something always comes through"; Tao crosses arms then points, drops head.
- [15] Rain high angle: Tao kneels at the unfinished frame, head down — his brother died before he finished it.
- [16] Night desk: Dara reaches for the ledger on the desk, nods, then worries — she worked it out from the logs.
- [17] Over-shoulder close on the tally board SUNDAYS / 104 / BLOCKS: Dara points at "two years", reaches to "104", nods — two years of Sundays, one hundred and four blocks.
- [18] Night wide: Tao stands before the frame looking up at the missing top cell — the frame was one block short, and he knew it.
- [19] Night: Tao holds the obsidian, places it into the missing top cell (cube lands at [1.5,3.0,0.5]), switches to flint and steel, strikes at f51: purple burst and the purple portal surface appear inside the frame.
- [20] Lit portal night: Tao stands on the spawn side, arms crossed, head drops — did not log out.
- [21] Low angle: the open portal burning purple behind Tao, three weeks later.
- [22] Final two-shot: Tao and Dara side by side facing the open portal; purple Subscribe burst at @subscribe and "Subscribed" toast; neither turns away.

## Offline Critic Self-Audit (Qwen unavailable — CRITIC_OFFLINE exit 4)
- **CI run:** `51554761637` (commit `af3a24e1`, branch `film/sl-zombie-apple`). Prepare/TTS, align, rebuilt sound mix check (all adjusted sfx levels under dialogue passed), gated stage, verify contract, smoke render, `ci_gate` and visual audit cache all passed; the run failed only at the Qwen pre-render second critic step.
- **Exact error:** `CRITIC_OFFLINE: the-player-who-kept-waiting-at-the-nether-portal: NIM critic offline/unavailable after retries: network/timeout: TimeoutError` (exit code 4; four retry timeouts logged from 09:38 to 09:46 UTC on 2026-12-24).
- **Decision:** per studio rule, record the exact error and complete this offline self-audit, then dispatch the final chunked render with `skip_qwen=true` on the cached smoke/gate inputs.
- **Self-audit (staged direction + HTTP Tester frames + gate/smoke evidence):**
  - Shot 02: Tao walks into the cold frame opening and back out; held keys at @portal/@through/@back; frame pillars and missing top cell read clearly.
  - Shot 06/07: Dara crouched behind crates watching; intentional sub-shot cut at `@in-12` to Tao entering the frame in the dark and emerging.
  - Shot 08/11/19: held obsidian prop visible in hand, cube prop flies to the stack top in 08/11, final cube lands in the missing top cell in 19; flint-and-steel appears after the block is placed, purple burst and portal surface appear only at the flint strike.
  - Shot 13–15: storm rain + overcast look on `plaza-rain`; Tao points at the rule sign, crosses arms, kneels at the frame.
  - Shot 16–18: tally board SUNDAYS / 104 / BLOCKS readable; Dara reaches for the ledger; Tao looks up at the gap in the frame.
  - Shot 22: final two-shot facing the open purple portal, Subscribe burst at `@subscribe` and "Subscribed" toast; neither turns away.
  - Mix fix: `ding`, `power_down`, `sparkle`, `place`, `whoosh`, `whoosh_low` trims lowered; CI mix check passed with dialogue clear over all speaking half-seconds.
- **Honest limits:** Qwen's independent vision critique did not run, so this is an agent self-audit against `standards/FINAL_QUALITY_ASSURANCE.md`; all 22 shots were inspected in staged Tester frames and the 22-shot gate/smoke gate passed.

## Final Render
- Release `render-155` (`ThePlayerWhoKeptWaitingAtTheNetherPortal — chunked render 155`): https://github.com/Mellow048/kmanincraftghhj22/releases/tag/render-155
- CI run `51560642731` (commit `af3a24e1`, branch `film/sl-zombie-apple`, `skip_qwen=true` after recorded CRITIC_OFFLINE audit) — success.
- Asset: `ThePlayerWhoKeptWaitingAtTheNetherPortal.mp4` — 1080x1920, 30 fps, h264 High 4.0 / AAC 48 kHz stereo, 1464 frames, 48.801 s, 30,362,302 bytes, sha256 `fe7eeb7902cb79074351889f3f1a60911998abf0eb3f0cbf09abea0478bdd91d`; delivered to `/home/mellbot/Downloads/ThePlayerWhoKeptWaitingAtTheNetherPortal.mp4`.
