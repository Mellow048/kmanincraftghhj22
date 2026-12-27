# Simulation Reference Analysis (`New Topic Potential.mp4`)

Measured directly from the **30k-view long-form reference** (`854×480`, `30fps`, `814.43s` / `13:34`, `24,433` frames) and paired with the user's `Analysis of the video.md`.

## Measured Telemetry
| Metric | 00:00–01:00 | 06:00–07:00 | vs Old Short Baseline (`Film #4`) |
| --- | ---: | ---: | --- |
| Resolution / Aspect | `854×480` (`16:9`) | `854×480` (`16:9`) | Widescreen long-form (`1920×1080` target) |
| Mean Luminance (`LUMA_MEAN`) | `80.62` | `86.50` | Moody readable contrast (never crushed black) |
| Mean Saturation (`SAT_MEAN`) | `16.81` | `20.41` | Natural Minecraft daylight / golden sunset / torch night |
| Frame Motion (`MOTION_YAVG`) | `6.08` | `6.44` | **2.3–2.4× faster** than Film #4 (`2.65`)! |
| Silence Gaps (`-30dB`, `>=0.12s`, `00:00–02:00`) | **4 total** | — | Confirms near-continuous SFX spam over music bed |

## Why It Earned 30k Long-Form Views (Without a Single Word of Narration!)
1. **Instant visual premise in `< 3s`:** Numbered villagers (`#001`, `#002`, ...) stand in a recognizable Minecraft square with loud comic meme faces slapped flat on their heads — zero explanation needed.
2. **Classic MS-Paint / Wojak / SpongeBob-closeup face comedy:** The humor lives in *hard snap-swaps* (`0` blend frames!) from blank deadpan `tiny_dot_blank` → `shock_wrinkle` → `scream_jaw` → `cringe_grimace` → `rage_red` → `smug_handsome`.
3. **Hyperactive audio punctuation ("Johnny Test SFX spam"):** The user explicitly confirmed **1–2 SFX every 2–3 seconds** continuously across the entire video. Even subtle glances, hops, brow raises, and item drops pop with a `pop`, `blip`, `boing`, `bonk`, `hit`, `whoosh`, `clank`, or `chime`.
4. **Diegetic HUD storytelling (replaces narration!):**
   - Corner **Advancement Made! / Goal Reached! / Challenge Complete!** popups (`sim_toast()`).
   - Right-edge **Scoreboard Sidebar** tracking live counters (`sim_sidebar()`): Villagers Left, Chaos Level, Emeralds, Days Survived.
   - Physical LED/sign props in the world.
5. **15–20s gag cadence + Day↔Night↔Day arc:** Every ~15–20 seconds escalates or resets the comedic premise, shifting lighting (`day → sunset → night → day`) to mark acts naturally without chapter title cards.
6. **12-prop Chekhov web:** Everyday Minecraft blocks/items (chest, bell, emerald, bread, furnace, anvil, TNT, bucket, door, torch, poppy, bed) stay visible and recur as escalating sabotage tools.

## Target Baseline for Our `simulation` Topic
- **Duration:** 2 min test (`120s`, `3600f`) → scale up to 8–14 min (`480–840s`) for full long-form uploads.
- **Shot pacing:** Varied `2.0–4.5s` (`60–135f`) cuts — **NEVER** a flat `90f` metronome!
- **Camera motion:** Fast wide→reaction-closeup whip/cut contrast (`MOTION_YAVG` target `>= 5.0`), level `roll=0`, minimal headroom (`0.12`, no captions!).
- **SFX density:** `>= 0.45 SFX/s` hard gate (target **`0.55–0.75 SFX/s`**, i.e. 1–2 SFX every 2–3 seconds!).
