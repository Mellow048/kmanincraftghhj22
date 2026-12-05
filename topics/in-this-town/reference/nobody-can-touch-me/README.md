# Benchmark: In This Town, Nobody Can Touch Me (`McShort` Source + Video)

This folder preserves both the rendered MP4 ([`InThisTownNobodyCanTouchMe.mp4`](InThisTownNobodyCanTouchMe.mp4)) and the complete authored source code ([`source/`](source/narration.md)) built on the current `McShort` + `cam_director.py` framework so agents can inspect every piece end-to-end.

## Source Files Included (`source/`)

- [`source/narration.md`](source/narration.md) — 32 numbered `[01]`..`[32]` clips across 8 story beats, with natural wait gaps (`0.22–0.30s`) and tight visual-verbal lockstep.
- [`source/sets/build_sets.py`](source/sets/build_sets.py) — Procedural builder generating two Nether Piglin Bastion voxel sets (`nether-town` + `nether-town-after` after pillars shatter) and [`anchors.json`](source/sets/anchors.json), keeping each story beat in its own dedicated physical area so zero scenes are reused.
- [`source/anim/build_autokey.py`](source/anim/build_autokey.py) -> [`autokey.json`](source/anim/autokey.json), [`shots.json`](source/anim/shots.json), [`project.json`](source/anim/project.json) — Target-locked continuous `cam_director.py` camera plan (`face_closeup`, `two_shot`, `reaction_closeup`, `dolly_focus`, `macro_wide`, `pull_back`) with `0–1 cut max`, persistent `world` townsfolk (no disable/re-enable `CAST_POP`), gold armor equipping via `armors`, and word-synced `expr` + elastic neck head-bounce reactions.
- [`source/sound.json`](source/sound.json) + [`source/sound.lock.json`](source/sound.lock.json) — Uses [`InThisTownMusic.aac`](../../../../assets/music/InThisTownMusic.aac) at `-16 dB`, `fire`/`cave` ambient beds, a clean silence drop at shot `25`, and 49 word-synced SFX cues.

## Key Craft Rules Demonstrated

1. **Hook & Instant Contrast (`01`–`04`):** Opens directly on Bastion Avenue with `hero` waving to `pmum` before she flinches and draws a golden sword, then establishes Piglins in the Nether and the baby basket beside the lava dock.
2. **Never Disable/Re-Enable Actors (`CAST_POP`):** Every character active in a beat stays cleanly in place rather than disappearing/reappearing when roles shift.
3. **Never Reuse Identical Coordinates for Unrelated Beats (`SCENE_REUSE`):** Dinner table, crimson school, barter market, vault, and cobblestone pillars each occupy distinct pockets along the bastion set.
4. **Narration-Locked Framing (`cam_director.py` + `compose.see`):** Whenever narration names a person or object (*Mum*, *Dad*, *three cobblestone blocks*, *pickaxe*, *golden chestplate*), the lens frames that exact subject cleanly above the `y: 0.715` caption zone.
