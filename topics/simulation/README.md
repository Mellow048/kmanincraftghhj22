# Simulation Topic (`--topic simulation`)

**Format:** **16:9 widescreen (`1920×1080`) long-form ONLY** (2–14 minutes).  
**Narration / TTS:** **NONE (`silent: true`).** Zero voiceover, zero subtitles/captions (`captions.style: "none"`).  
**Core hook:** Pure visual slapstick storytelling + numbered villagers (`#001`–`#005` + iron golem) + **2D snap-swap MS-Paint/Wojak meme faces** + **Minecraft Advancement/Challenge toasts** + **Scoreboard sidebar counter** + **Johnny-Test SFX spam (1–2 SFX every 2–3 seconds)**.

## Quick Start (for agents)
```bash
python3 scripts/new_short.py "My Villager Chaos Simulation" --topic simulation
```
This creates a **2-minute (`120s`, `3600f`, `1920×1080`)** silent starter built from `templates/simulation_template.py`.

## Hard Rules (enforced by `preflight.py --strict`, `reference_gate.py --strict`, & CI `video_metrics_gate.py`)
1. **16:9 Widescreen only (`SIM_NOT_WIDESCREEN`):** `width > height` (`1920×1080`). Never make a `9:16` simulation video.
2. **Zero narration / zero talking (`SIM_DIALOGUE_ACT_FORBIDDEN`):** Leave `narration.md` as `#` comment action cues only. Do NOT run Edge/Qwen TTS and NEVER put `"talk"` acts on villagers — tell the story purely through visible cause → effect actions!
3. **Zero slow panning (`SIM_SLOW_PAN_SPAM`):** Silent slapstick uses **locked tripod cuts** (`move="cut"`), **crisp `snap_zoom` (`expoOut`) punch-ins**, **vertical tilts**, and **whip cuts** — NOT lazy 4-second orbit drifts!
4. **Physical cause → effect storytelling (`SIM_FACE_SWAP_NO_ACTION`, `SIM_LOW_PROP_CAUSALITY`):** Never walk villagers up to each other just to flip meme faces! Use `scripts/simkit.py` (`look_up_spot`, `stomp_tree_drop`, `pickup_and_eat`, `woods_peek_idea`, `sneak_steal`, `chase_sprint`, `anvil_bonk_drop`, `chest_surprise`, `group_react`, `payoff_share`) so every shot shows a clear physical action → prop consequence → motivated face snap → witness!
5. **Johnny-Test SFX spam (`SIM_MISSING_SFX_SPAM`, `SIM_SFX_MONOTONY`, `SIM_SFX_GAP_TOO_WIDE`, `SIM_SFX_TIMER_SPAM`):** At least **`0.45 SFX/s`** (1–2 SFX every 2–3 seconds), **`>= 4` distinct SFX names** (`>= 12` cues), **max gap `<= 3.5s`** (`dur >= 15s`), **non-metronomic** (`< 85%` identical `"at"` deltas), **event-locked** via `simkit.build_simulation()` to the exact stomp/drop/bite/peek/bonk frame! See `SOUND.md`.
6. **Meme face snap-swaps & HUD storytelling (`SIM_MISSING_MEME_FACES`, `SIM_MEME_FACE_MONOTONY`, `SIM_MISSING_HUD_STORYTELLING`):** Use `meme_face(who, face, f)` right-side-up on the exact consequence frame (`decal.rotation.x = Math.PI`), with **`>= 4` distinct faces** (`>= 6` shots) plus **both `simToasts` and `simSidebar`** overlays. See `VISUAL-GRAMMAR.md`.
7. **No dead gaps (`SIM_LONG_STATIC_GAP`):** Never go `> 20s` without a meme-face swap, `sim_toast()`, `shake`, `burst`, `boom`, or item gag.
8. **12-prop Chekhov web & escalating light arc (`SIM_NO_CHEKHOV_PROP_VARIETY`, `SIM_MISSING_LIGHT_ARC`):** Plant **`>= 3` distinct prop/item/chest/boom/blockProp types** (`>= 8` shots: apple tree, woods cover tree, chest, anvil, golden apple, emerald, TNT, bell, bread, lantern) and pay them off across **`>= 2` distinct sky presets** (`>= 12` shots: **Day → Sunset → Night → Sunrise**)!
9. **Post-render MP4 quality floor (`scripts/video_metrics_gate.py` in CI):** Delivered `simulation` MP4s must hit `LUMA >= 60.0`, `SAT >= 12.0`, `MOTION_YAVG >= 4.0` (ref: `80.6–86.5 / 16.8–20.4 / 6.08–6.44`) before release publishing.

## Reference Files
- `ANALYSIS.md` — exact measured pacing, luminance, saturation, motion, and audio-density numbers from the `30k`-view `13:34` long-form reference (`New Topic Potential.mp4`).
- `VISUAL-GRAMMAR.md` — all 9 meme face templates, toast/sidebar overlays, camera contrast, and gag rhythm.
- `SOUND.md` — explicit Johnny-Test SFX spam recipe & cue mapping table.
- `templates/simulation_template.py` — runnable 2-minute (`120s`) starter template.
