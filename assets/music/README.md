# Background Music Tracks (`assets/music/`)

All channel background music files are tracked directly in `assets/music/` and referenced from the repository root inside each project's `sound.json`:

| Channel (`--topic`) | Track Path (`sound.json`) | Notes |
|---|---|---|
| `in-this-town` | `assets/music/InThisTownMusic.aac` | Continuous town theme (~3:35), leveled around `gain: -16` (`10–18 dB` under voice). |
| `in-this-town` (Sad) | `assets/music/in_this_town_sad.m4a` | **39.2s non-looped** emotional ambient/guitar swell. Use with `"loop": false` inside the sad betrayal / void confession beat (`<= 39s`); **never loop it**. |
| `explainer` | `assets/music/explainer_bgm_loop.wav` | Upbeat 32.5s loop mastered hot, leveled at `gain: -12` (`9–21 dB` under voice). |
| `server-lore` (Happy) | `assets/music/up_happy.m4a` | Upbeat Up-style theme (~3:50), played on the Hook, Evidence, Community Rally, and Payoff (`gain: -14`, `trackFrom: 2.5` to skip silent intro). |
| `server-lore` (Sad) | `assets/music/up_sad.m4a` | Emotional sad Up-style piano/strings (~2:29), crossfaded automatically by `scripts/sound.py` for IRL secret and heartbreaking turning-point beats. |

`scripts/sound.py` decodes `.m4a`, `.aac`, `.wav`, and `.mp3` transparently via `ffmpeg`.
