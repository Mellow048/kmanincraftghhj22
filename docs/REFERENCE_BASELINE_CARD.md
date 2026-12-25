# Reference Baseline Card — Treat These 6 Films as the Floor (Never Below!)

> **FIRST COMMAND (45 seconds, fits 200k ctx):** `python3 scripts/reference_gate.py --digest`. Every short must match or beat ALL 6 bundles in [`topics/in-this-town/reference/`](../topics/in-this-town/reference/README.md). Enforced by `scripts/reference_gate.py` (called from `preflight.py`, `ship_check.py`, `ci_gate.py`) and `scripts/nim_critic.py`.

## 1. The 6 Required Reference Bundles
| Folder (`topics/in-this-town/reference/...`) | Format / Owner Result | Core Craft to Borrow (Never Copy Plot!) |
|---|---|---|
| [`monster-village-part-1/`](../topics/in-this-town/reference/monster-village-part-1/README.md) | 20k–24k views (`175s`) | Bright daylight Frame-0 paradox; new situation every ~8s; natural clue callbacks (`outward door bar` reframes earlier shot). |
| [`creeper-parents/`](../topics/in-this-town/reference/creeper-parents/README.md) | 20k–24k views (`100s`) | Iconic mob gag in Frame 0 (cat scares creepers); 3 funny physical tries; **real vanilla mob anatomy** (creepers have NO arms!). |
| [`enderman-parents/`](../topics/in-this-town/reference/enderman-parents/README.md) | 20k–24k views (`106s`) | Vertical height contrast + 1 burning question; vanilla rules drive jokes/climax (eye contact, pumpkins, rain); silent face reveal. |
| [`how-to-make-a-perfect-short-by-the-owner/`](../topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md) | 71% stayed to watch | Earned causal arc: outsider → tries → costly visible rescue → witness → mask-off vulnerability → proportionate mercy → homecoming. |
| [`gary-overslept/`](../topics/in-this-town/reference/gary-overslept/ANALYSIS.md) | 1.1M views (text study) | `1.80s` median shot, bright Frame 0 (`145.4` luma), 8 interlocking setup→payoff callbacks, emotional question reversal. |
| [`the-player-who-sold-everything-for-a-zombie/`](../topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md) | Film #4 full bundle + handbook | **Mandatory handbook:** 7-step verb plan, Level 3–4 acting, phone test, upright tinted props, 5-beat handoffs, burst allowlist, 21 bug logs. |

## 2. Hard Measurable Floor (Auto-Checked in Code — NOT Just Markdown!)
0. **Grounded Study, Honesty & Anti-Clone:** `PLAN.md §2` citations must match real files/metrics/terms inside each cited folder (do NOT just echo `--digest` text); NO cloned reference titles/hooks/CTAs/scripts (`REFERENCE_PLOT_CLONE`). Full `fw4` episodes (`>= 16` shots) must meet the real script depth floor (`>= 26` cues & `>= 240` words — shortest ref Film #4 is 29/260; viral hits are 36–74 / 402–713). Uniform 90f `"wide"` stub `shots.json` **FAILs** `--strict`, `ship_check.py`, and `ci_gate.py`.
1. **Frame-0 Mute Test (0–3s):** A 9-year-old can draw Frame 0 with zero text. Bright, front-facing (`three_quarter`/`two_shot`/`hero`), twist/question/paradox in line 1–2 (<= 16 words). No documentary openers or robotic 0-question/0-quote/low-contraction synopses.
2. **Real Engine Mobs Only (`src/minecraft/mobs/models.ts`):** `cow`, `pig`, `sheep`, `horse`, `creeper`, `zombie`, `skeleton`, `villager`, `player`, `witch`, `chicken`, `pillager`, `vindicator`, `evoker`, `ravager`, `vex`, `zombified_piglin`, `piglin`, `piglin_brute`, `zombie_villager`, `iron_golem`, `cat`, `bat`, `wolf`, `wandering_trader`, `trader_llama`. **NEVER fake a missing hero mob (`snow_golem`, `warden`, `ender_dragon`, `wither`, etc.) with raw `blockProps` boxes!**
3. **Vanilla Anatomy & Stageable Props:** Creepers have NO arms. No unbuilt wearables (`quilted suit`, `wool suit`, `measuring tape`). No Level-0 prose (`"books were screaming"`, `"cat had opinions"`, `"stirred me back"`).
4. **>= 2 Distinct Base Zones & Real Geometry:** `square-day`, `square-night`, `square-dawn` count as **1 base zone** (`square`)! Change location/zone at least once across >= 12 shots and stay `<= 6` consecutive shots per set variant. **NO `FLOATING_LANTERN`**, **NO `TINY_WELL_PUDDLE`** (1-block puddle != well!), **NO `WELL_PREMISE_MISMATCH`** (mob supposedly living in a well standing 3 blocks away), delete unused `spawn` template sets.
5. **Visuals Lead Narration (Level 3–4 Only):**
   - **L0 Contradictory (INSTANT FAIL):** narration says *"tripped"*, *"ducked"*, *"poured"* while actor stands idle/upright; *"hiding in shade"* with `overhead=[]`; *"stepped into sun"* already standing in full sun; *"gold ingot"* mined straight out of ore with no furnace!
   - **L1 Keyword match (FAIL):** prop spawns beside frozen actor; zombie vanishes mid-charge in the next shot (`THREAT_ACTOR_VANISHED`).
   - **L3 Minimum / L4 Target:** Previous state → Stimulus → Anticipation → Motion (no teleports) → Contact on the word → Consequence → Persistent state.
6. **Phone Test & Solid-LOS 5-Beat Handoff:** Key props upright, tinted, front/center-third, ~10–18% frame height. Handoffs = `present → reach → contact → switch → lookHands` with **NO solid wall at `y=1`** (`HANDOFF_BLOCKED_WALL`) and **<= 1.85m gap** unless bridged by `raw.items` (`HANDOFF_TELEPORT_GAP`). **Never use `peek` for stealth** (renders neon yellow `#ffd35a`).
7. **Camera, Pacing & Raw Physical Truth:** Shots `1.5–3.5s` (never static > 4.0s). Never cut flat-wide to flat-wide or duplicate closeups. Include 1–2 non-opening earned silences (`wait 0.7–2.0`). Raw `autokey.json` is audited before staging: NO `DEAD_SUNDISC_NO_CYCLE` (`raw.sunDisc` needs `raw.cycle` + sky `size` ~12–20!), NO `FIRE_IN_AIR` (target real blocks, not empty air `y=0`), NO `HELD_ITEM_CROSS_SHOT_MORPH` (`gold_ingot -> golden_helmet` with zero smelt/craft beat!), NO `ORE_TO_INGOT_SKIP`, NO `reach > 2.6m`, NO crack-level heal without cause or swap before contact, NO held-item morph, NO `items.land`/`raw.texts` buried inside solid blocks, NO instant sign flip before touch.
8. **Burst Allowlist:** Zero random dust/confetti bursts. Only consequence bursts tied to a visible cause (apple payoff, potion splash, impact).
9. **Earned Ending:** Costly visible act → witness sees it → vulnerability/reveal → callback payoff (2+ early plants paid off) → **1.5–2.5s breathing beat**. No abrupt cutoff, no `"everyone cheered"`, no mid-story CTA.

## 3. Core Film #4 Builders (Use Instead of Empty Grass Boxes!)
- **Sets (`scripts/safecraft.py`):** `st.add_dressed_plaza()`, `st.add_tree_ring()`, `st.add_library()`, `st.add_market_stall()`, `st.add_glass_cage()` *(instant `18k–22k` op enclosed worlds matching Film #4!)*
- **Props & Cinema (`scripts/prefabs.py` / `scripts/safecraft.py`):** `make_sign_board()`, `make_crown_prop()`, `make_block_prop()`, `glyph_line()` (single-char `worldMarks`!), `sub_shot()` *(multi-beat cuts!)*.
- **Quantitative Floor (`fw >= 4`, `>= 12` shots):** outdoor sets `>= 3,500` voxel ops (`EMPTY_SET_VOID`), mean `>= 2.8` acts/shot (`STATUE_ACT_DENSITY_LOW`), `>= 30%` shots with `raw.cam`/`sub_shots`/camera drift (`FLAT_DEAD_CAMERA`), `>= 2` polish channels (`ZERO_CINEMATIC_POLISH`).

## 4. Before Writing Code, Fill in `projects/<slug>/PLAN.md`
- **Reference Study Ledger:** cite **>= 2** real folders above + exact craft lessons borrowed (not plots!).
- **6-Point Baseline Scorecard:** score `0/1` honestly; **< 5/6 = rewrite the idea yourself**.
- **7-Step Action Plan:** decompose every key verb (`run`, `throw`, `hand`, `hide`, `pour`, `trip`, `drop`).
- **Setup → Payoff Ledger:** 2+ concrete early-plant → ending-payoff pairs.
- **Burst Allowlist:** list every burst's shot + visible cause (or `none`).
