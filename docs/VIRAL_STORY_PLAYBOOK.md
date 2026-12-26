# Viral Minecraft Story Playbook — Weak-Model-Proof Blueprint

> **Goal:** Make every short **instantly readable on mute**, **genuinely funny/clever using real Minecraft rules**, and **logically continuous** (zero teleports, zero fake effects, zero mystery actions).
> Use alongside [`REFERENCE_BASELINE_CARD.md`](REFERENCE_BASELINE_CARD.md) (never copy any plot; copy the *structure*!).

## 1. The Winning 7-Beat Viral Structure (Why 25k–1.1M View Shorts Work)
1. **Beat 1 — Clear Physical Action Hook (`0–5s`):**
   - Show the hero *physically doing the weird thing* right on screen (e.g., **digging dirt blocks with a shovel + pouring water buckets** around a house) — NOT talking about it abstractly!
   - Viewer asks immediately: *"Wait... why is he doing that?"*
2. **Beat 2 — One Real Minecraft-Logic Running Gag:**
   - Pick ONE real, recognizable Minecraft mechanic everyone instantly loves and smiles at:
     - Iron Golems are **blind to Creepers** (literally sleeping / ignoring Creepers walking right past them, and Creepers don't blow up golems either!).
     - Water **cancels Creeper explosion block damage** (blocks stay untouched!).
     - Cats scare Creepers; pumpkins block Enderman aggro; beds explode in the Nether; snowballs hurt Blazes.
   - **Plant this gag early** (e.g., Shot 05: Creeper sneaks past the snoring Golem!) **and pay it off at the end** (Shot 28: Golem STILL snoring!).
3. **Beat 3 — Escalating Misunderstanding (Humor!):**
   - Something small goes wrong (e.g., a neighbor's house gets blown up!).
   - Villagers **draw the wrong funny conclusion** (suspicious of the hero's intact house → *"he must just be crazy fast at rebuilding!"*).
4. **Beat 4 — Bigger Multi-Threat Climax:**
   - Don't stop at 1 lone threat! Escalate to **multiple threats** (e.g., a **pack of creepers** creeping past the **sleeping Golem** and **blowing up houses 1 by 1** with real `make_boom(..., cells=[...])` flying debris + switching to a visibly damaged ruins set!).
   - Villagers panic and **run straight to the hero's house** → reveal! It's completely intact, ringed by a glowing moat!
5. **Beat 5 — Brave Fake-Out + Realistic Eyelids Blink:**
   - Hero walks out the door holding the **real prop** (`shield`!).
   - Threat hits point-blank: **HISS → swell + flash WHITE → `BOOM!`** (via `make_boom(...)`!).
   - **Realistic closed-eyes squint → blink open (`raw.eyelids`):** Villagers think the hero is dead → eyes blink open → **hero is alive, zero blocks scratched!**
6. **Beat 6 — Comedic Double-Tap + Simple Mechanic Explain:**
   - A **2nd Creeper** charges in and blows up → **STILL nothing happens!**
   - Hero points down and gives the 1-sentence plain-English Minecraft truth (*"Water stops creeper explosions from breaking blocks!"*).
7. **Beat 7 — Role-Reversal Dawn Punchline + Seamless Visual Loop:**
   - Next morning: **every mocking villager is now copying the hero** (digging moats around their own houses!) while **the Iron Golem is STILL asleep** (`ZZZ`!).
   - Last shot returns visually to **Shot `01`'s exact `set`, camera framing, hero position, and held item** so `"and that's how..."` loops seamlessly into frame `0`!

## 2. Common-Sense Continuity Laws (Zero Confusion!)
- **NO same-set teleport resets:** Even with `cut=True`, if consecutive shots stay on the **same `set`** without a time jump (`days/weeks/months/years later`, `the next ...`), a chasing mob CANNOT snap backward `>2.5m` (`SAME_SET_CONTINUITY_RESET` fails `--strict`!).
- **NO Jesus-walking on water:** Keep dry scenes on solid stone. Whenever mobs swim/step into a moat, **show the entry splash** (`WATER_NO_SPLASH_ENTRY`) and lower them with `creeper_wade(points, speed=0.055, *, water_y=-0.55)` (`y=-0.55` + `wading=True`, checked at any elevation by `WATER_WALKING_ACTOR`).
- **Destruction MUST persist:** After blowing up a house with `make_boom(..., cells=[...])`, the next shot on that street must use a **damaged/ruins set variant** so blown-up houses stay blown up (`BOOM_WITHOUT_PERSISTENT_CRATER`).
- **Wrap narration, scaffold `sound.json` & keep Shorts moving:** Wrap `narration.md` lines in ```` ```narration ... ``` ```` with `[01]` headers (`NARRATION_MISSING_FENCE`, `NARRATION_MISSING_CLIP_HEADER`), and generate `sound.json` via `python3 scripts/sound.py draft <slug>` (`MISSING_SOUND_JSON` fails `preflight.py` before CI). Open on visible physical action (`HOOK_FIRST_FRAME_BORING`), keep effective median visual beat `<= 2.0s` (`MEDIAN_SHOT_SLOW` warns `> 2.05s`, fails `> 2.35s`; competitor benchmark `1.73s`; `MAX_BEAT_S = 3.0s`), mix cut lengths (`UNIFORM_PACING_METRONOME`), keep cameras sweeping energetically (`LOW_CAMERA_ENERGY`, competitor motion `9.90` vs Film #4 `2.65`!), whip vertically (`FLAT_ELEVATION_MONOTONY`: `birds_eye`/`crane_dive`/`high_angle` ↔ `low_angle`/`sky_jump`/`closeup`), shift lighting/grade across acts (`NO_ACT_LIGHT_SHIFT`; `DARK_ONLY_EPISODE` warns on `>70%` dark sets w/o bright day contrast), write causal `SO/BUT/THEN` turns (`MISSING_CAUSAL_PIVOTS`), break narration with 2–3 snappy quoted character punchlines (`NO_DIALOGUE_INTERRUPT` warns on `<2` quotes), vary consecutive acts (`CONSECUTIVE_IDENTICAL_ACTS`), escalate at the midpoint (`STALE_REBUILD_OR_NO_ESCALATION`), and end on Shot `01`'s exact set/framing/hero (`LOOP_VISUAL_MISMATCH`). Default `in-this-town` caption **`y = 0.60`** (foveal focus).
- **Show every spoken prop & verb literally (1-line helpers in `scripts/safecraft.py` & `scripts/prefabs.py`):**
  - *Giant metaphors, high-energy camera & visual whiplash?* `st.add_territory_grid()`, `st.add_banner_tower()`, `st.add_hay_pyramid()`, `st.add_castle_backdrop()`, `crowd_pack()`, `make_giant_billboard()`, `flashback_grade()`, `hook_punch_cut()`, `sub_shot(..., elevation_to=, move=, blur=, ease=)`, plus presets `birds_eye`, `crane_dive`, `sky_jump`, `quote_punch`, and `whip_pan` (auto `raw.whip` blur!). **BASELINE LOCK:** never weaken `MEDIAN_SHOT_SLOW (<=2.35s)`, `UNIFORM_PACING_METRONOME`, `LOW_CAMERA_ENERGY (median >=32)`, `FLAT_ELEVATION_MONOTONY`, `NO_ACT_LIGHT_SHIFT`, `MISSING_CAUSAL_PIVOTS`, or `MISSING_SOUND_JSON`.
  - *Digging?* `dig_action(actor, at, f=16, item="iron_shovel")` *(tool + dirt burst).*
  - *Pouring water?* `pour_water_action(actor, from_pt, land_pt, f=24)` *(bucket + pour stream).*
  - *Shield?* `shield_equip(actor, f=0, *, to=None, block=False)` *(auto-routes to `raw.held` + off-hand Remotion `hold`/`block` — NEVER put raw `shield` in `props`, caught by `UNSUPPORTED_PROP_IN_PROPS` / `SHIELD_NOT_HELD`).*
  - *Sleeping?* `sleep_zzz(actor, at, f=0, *, pose="headDrop", y_off=2.9)` *(uses `bed`/`headDrop`/`sit`/`kneel` + `"ZZZ"` `worldMarks`; `ACT_ALIASES = {"lying": "bed"}` auto-aliases `"lying"` to `"bed"`).*
  - *Squint / closed eyes / open eyes?* `blink_squint(mode="squint_shut"|"blink_open"|"full_blink", *, f=0, end_f=74)` *(writes feathered `raw.eyelids` keyframes).*
  - *Wading creeper?* `creeper_wade(points, speed=0.055, *, water_y=-0.55)` *(sets `y=-0.55` + `wading=True`).*
  - *Hiss / swell / boom?* `make_boom(at, f, mob="creeper1", fuse=45, size=1.25, smoke=42, flash=2, shake=[0.22, 14], water=True)` (`raw.booms`) — NEVER `bounce` + confetti!
- **Preview in browser BEFORE GitHub Actions:** keep `tools/tester/tester.html` clean (`MASTER_BASE64=0`), run `python3 scripts/tester.py <slug> --copy --raw --build-only`, and scrub every shot (`raw.booms[].cells` hide + `raw.waves` preview work live!).
