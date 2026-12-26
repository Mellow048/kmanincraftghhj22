# Competitor Viral Study — `feudalism-explained-using-minecraft`

> **Why this bundle exists:** Owner benchmarked this short directly against our framework output and flagged it as clearly faster, punchier, higher-CTR, and higher stayed-to-watch. Treat these **measured pacing, scale, visual-whiplash, and dialogue numbers** as the baseline floor across **ALL** topics (`in-this-town`, `explainer`, `server-lore`, `story-time`) — never copy its plot!

## 1. Exact Measured Metrics (`ffprobe` + `ffmpeg` `gt(scene,0.25)` + `signalstats`)
- **Resolution / FPS / Duration:** `720×1280` (`9:16`), `30 fps`, **`82.27s`** (`2,466` frames)
- **Scene Cuts (`gt 0.25`):** **`43` shots** (`42` hard cuts)
- **Mean Shot Duration:** **`1.91s`**
- **Median Shot Duration:** **`1.73s`** (`p25 = 1.17s`, `p75 = 2.50s`, `min = 0.37s`, `max = 4.33s`)
- **Rapid Punch Cuts (`<= 1.5s`):** **`19 / 43` (`44%`)**
- **Fast Beats (`<= 2.0s`):** **`27 / 43` (`63%`)**
- **Shots `> 3.5s`:** only `3 / 43` (`7%`, reserved for rare payoff/twist holds)
- **Frame-0 Brightness & Saturation:** `luma_f0 = 118.0`, `mean_luma = 117.5`, `min_luma = 68.5`, `max_luma = 153.9`; `sat_f0 = 37.9`, `mean_sat = 35.3`, `max_sat = 65.7`
- **Word Rate:** `~245` words in `82.3s` (`~179 WPM`) — zero filler clauses!
- **Quoted Dialogue Interrupts:** **`3`** punchy 2–5 word interrupts (`"Three days? For free?"`, `"You start at sunrise."`, `"Pay me or I'm leaving."`)

## 2. The 10 Craft Weapons That Beat Slow/Flat Shorts
1. **Explosive Frame-0 Paradox (`0.00s`):** Golden throne perched on a **towering hay-bale pyramid**, villagers tossing blocks skyward, vivid blue sky + golden sunlight + flying yellow particles, massive bold center caption (`Feudalism,`). Mute-test pass in **0.1s**.
2. **1-Word Center Kinetic Captions:** Single huge bold word per beat right across center eye-line (`y ≈ 0.50–0.60`), crisp black outline, zero bottom-third sentence walls.
3. **Relentless Rhythm (NOT a Metronome!):** Mix `0.4–1.2s` punch cuts on peak verbs (`24.3->24.8s`, `36.3->36.7s`, `42.0->42.3s`) with `1.5–2.2s` core beats and rare `2.5–3.5s` reveals — NEVER uniform `72f / 72f / 72f` shots!
4. **Giant Visual Metaphors (Readable in 0.3s):** Bright red/gold territory **grid lines** drawn on green grass (`st.add_territory_grid`), **towering crown banner poles** (`st.add_banner_tower`), **hay pyramid throne** (`st.add_hay_pyramid`), **giant world billboard `1351: NO PAY RISES`** (`make_giant_billboard`), **30+ zombie army**, marching farmer crowd to `LONDON`.
5. **Extreme Vertical Camera Whiplash:** Satellite **bird's-eye top-down (`birds_eye`, `el=68°`)** ↔ **low-angle hero (`el=-5°`)** ↔ **tight face close-up** ↔ **castle balcony wide**!
6. **Act-Level Color-Grade / Time Shifts:** Bright vivid daylight → deep blue night (bed surrounded by zombies) → **sepia/warm historical flashback** (`flashback_grade`) → snap back to vivid bright daylight for the ironic callback ending!
7. **Big Kinetic Action & Particle Payoffs:** Tossing blocks skyward, white block-place puffs, galloping horses, synchronized zombie death-poof waves, emerald bursts from chests.
8. **Snappy Quoted Character Interrupts (2–5 words):** Every 15–25s, cut to a tight expressive reaction closeup with a punchy quoted line breaking up narrator flow.
9. **Comedic Exaggerated Staging:** *"sleeping outside with the zombies"* = Steve wide-eyed tucked inside a red bed on grass with 10 zombies leaning over his pillow; *"doesn't farm a single block"* = king lounging on a gold throne wearing sunglasses + gold chain!
10. **Visual Callback / Loop Mirror:** Final map view & castle/pyramid vista directly mirror the opening frames (`0.00s` & `~4.5s`).

## 3. Framework Floor Enforced From This Study (`fw >= 4`)
- `MEDIAN_SHOT_SLOW`: **`FAIL > 2.35s`**, **`WARN > 2.05s`** (effective visual beat incl. `sub_shots`)
- `UNIFORM_PACING_METRONOME`: **`FAIL`** when `>= 75%` of visual beats sit within `±0.25s` of the same duration
- `FLAT_ELEVATION_MONOTONY`: **`FAIL`** without both elevated (`el >= 20°` / `high_angle`/`overhead`/`birds_eye`) AND low/intimate (`el <= 2°` / `low_angle`/`hero`/`closeup`) shots
- `NO_ACT_LIGHT_SHIFT`: **`FAIL`** on `>= 16`-shot films with zero sky/grade contrast shift (`night`/`sunset`/`flashback`/`storm`/`dream`/`cycle`/`veil`)
- `NO_DIALOGUE_INTERRUPT`: **`WARN`** on `>= 16`-shot films with zero snappy quoted interrupts (`"..."`)
- `MISSING_SOUND_JSON`: **`FAIL`** in `preflight.py` when `sound.json` is absent (prevents CI `Build music and effects mix` failure)
- **One-line Helpers (`safecraft.py` / `prefabs.py`):** `st.add_territory_grid()`, `st.add_banner_tower()`, `st.add_hay_pyramid()`, `make_giant_billboard()`, `flashback_grade()`, `hook_punch_cut()`, `birds_eye` preset!
