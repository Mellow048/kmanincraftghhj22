# Simulation Audio & Real Meme SFX Spam Rules (`SOUND.md`)

> **Verified by listening directly to `New Topic Potential.mp4` (`00:00–02:00` & `06:00–07:30`)!** Silent narration does **NOT** mean silent audio — the video stacks **2 layers nonstop**:
> 1. **Real meme & cartoon SFX spam (1–2 SFX every 2–3s):** literal **Anime WOW**, **Vine Boom**, **Bruh**, **HE-HE-HE-HA laugh**, **boo-womp**, **metal pipe / slams**, **glass shatters**, **boings**, **squeaks**, **record scratches**, and **dramatic horns**!
> 2. **Character reaction grunts/gibberish:** villager `"hmmm?"` / `"huh?"` / `"ha-ha"` / roaring screams over energetic playful background music.
>
> All **29 downloaded real SFX** live in `assets/sfx/` (`1.7 MB`, see `assets/sfx/SOURCES.md` for CC0 vs community meme Content-ID notes) and are **auto-loaded** by `scripts/sound.py` (`87` total effects in `python3 scripts/sound.py list`) and allowed by `scripts/preflight.py`.

## Hard Numeric Rule (Enforced by `preflight.py --strict`)
- **`SIM_MISSING_SFX_SPAM` FAIL floor:** **`>= 0.45 SFX/s`** (minimum **54 SFX cues** for a 2-minute / `120s` episode).
- **Target sweet spot:** **`0.55–0.85 SFX/s`** (1–2 SFX every 2–3 seconds, i.e., **66–102 SFX** in a 2-min video!).
- **Music bed:** Continuous upbeat chaotic track (`assets/music/up_happy.m4a` at `gain: -13` to `-14`) shifting briefly to `assets/music/in_this_town_sad.m4a` (`"loop": false`) for fake-tragedy beats.
- **Narration / TTS:** **`"silent": true`** — `scripts/sound.py` now renders silent mixes natively from `anim/shots.json` with **zero `narration.mp3` / `timing.json` required!**

## Real Meme & CC0 SFX Cheat Sheet (`assets/sfx/` + `sound.py list`)
| Visual Beat | Best Real SFX Tag(s) |
| --- | --- |
| Shiny reveal / wow reaction (`manic_kid`) | `anime_wow`, `wink_sparkle`, `ding_meme`, `fanfare_win` |
| Deadpan stare / dumb mistake (`blank_stare_o`, `melting_derp`) | `bruh`, `nope`, `win_error`, `wrong_buzzer`, `record_scratch` |
| Shock / betrayal / smash (`wrinkle_shock`) | `vine_boom`, `metal_boom`, `bass_drop`, `inception_horn` |
| Laugh / smirk / trolling (`derp_bandaid`) | `heheheha_laugh`, `ha_goteem`, `rimshot`, `mouth_pop` |
| Sad fail / crying (`wrinkle_tear`, `wojak_grimace`) | `boo_womp`, `sad_trombone`, `disappointed`, `voice_whyyy` |
| Heavy drop / slapstick / bonk (`dizzy_grin`, `jaw_scream`) | `metal_pipe`, `mc_oof`, `fart_reverb`, `scream_sheep`, `yeet` |
| Cute hop / eating / fast movement | `cartoon_boing`, `squeak`, `om_nom`, `whoosh`, `swish` |

## Example `sound.json` Pattern (for a 2-minute / `120s` episode)
Use valid moods (`playful`, `tense`, `sad`, `hope`, `party`) and exact `"at": <seconds>` entries covering `0.0s` through `120.0s` with NO gap wider than **3.0 seconds**:
```json
{
  "film": "my-sim",
  "silent": true,
  "music": { "track": "assets/music/up_happy.m4a", "gain": -13, "sections": [{ "from": "01", "mood": "playful", "track": "assets/music/up_happy.m4a", "gain": 0 }] },
  "beds": [{ "from": "01", "to": "32", "bed": "village", "gain": -28 }],
  "sfx": [
    { "at": 0.4, "sfx": "whoosh" },
    { "at": 1.8, "sfx": "anime_wow" },
    { "at": 3.5, "sfx": "vine_boom" },
    { "at": 5.2, "sfx": "heheheha_laugh" }
  ]
}
```
> **Note:** Always include `"loop": false` whenever using `assets/music/in_this_town_sad.m4a`!
