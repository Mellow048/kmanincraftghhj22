# The Sound of Server Lore (`SOUND.md`)

> **MANDATORY TWO-TRACK UP SCORE (HAPPY + SAD SWITCHING):**  
> This topic alternates dynamically between TWO pre-mastered tracks supplied by the owner:
> 1. **[`assets/music/up_happy.m4a`](../../assets/music/up_happy.m4a)** — *Trimmed past `0:00–0:02.5` silence directly to **`0:02.500`** (`trackFrom: 2.5`) so music enters on Frame 0.* Play during the **Hook, Evidence, Owner Rally, Build Montage, Climax Payoff, and Subscribe CTA**.
> 2. **[`assets/music/up_sad.m4a`](../../assets/music/up_sad.m4a)** — *Emotional piano/strings sad Up theme.* Play during the **Real-World Struggle Cutaway (`IRL` beats) and Cruel Breaking Point**.

`scripts/sound.py` natively supports per-section `"track"` switching inside `music.sections` with automatic **0.5s smooth crossfades** and starts each new track cue freshly at its musical entrance!

> **New reference sound shape (2026-12-17):** hook hit on Frame 0 → rhythmic fail-montage SFX (repeatable family, varied pitch) → ritual message/call pings → deliberate silence/minimal bed on the dead-end beat (lower tool clank, hold quiet) → warm swell on the parent/reversal payoff → final CTA. Use Minecraft-native SFX for every named action; don't bury dialogue.

---

## Example Multi-Track `sound.json`

```json
{
  "film": "my-server-lore-film",
  "music": {
    "track": "assets/music/up_happy.m4a",
    "trackFrom": 2.5,
    "gain": -14,
    "sections": [
      {
        "from": "01",
        "mood": "hope",
        "track": "assets/music/up_happy.m4a",
        "gain": 0,
        "why": "Hook + weird habit + open loop: bright Up Happy starts cleanly at 0:02.5+"
      },
      {
        "from": "09",
        "mood": "sad",
        "track": "assets/music/up_sad.m4a",
        "gain": 0.5,
        "why": "Real-world cutaway reveals why they struggled -> switch smoothly to Up Sad"
      },
      {
        "from": "13",
        "mood": "sad",
        "track": "assets/music/up_sad.m4a",
        "gain": -1,
        "why": "Griefing + player logs off heartbroken"
      },
      {
        "from": "17",
        "mood": "none",
        "why": "1.5s dead silence pause as Owner reads the clue (!)"
      },
      {
        "from": "19",
        "mood": "hope",
        "track": "assets/music/up_happy.m4a",
        "gain": 0.5,
        "why": "Entire server rejoins & builds the solution -> bright Up Happy enters cleanly!"
      },
      {
        "from": "23",
        "mood": "wonder",
        "track": "assets/music/up_happy.m4a",
        "gain": 1.0,
        "why": "Golems & lanterns light up / hearts burst -> Up swells to finale + CTA"
      }
    ]
  },
  "beds": [
    { "from": "1.hook", "to": "2.mock", "bed": "village" },
    { "from": "3.irl_truth", "to": "4.betrayal", "bed": "room" },
    { "from": "6.rally", "to": "7.payoff", "bed": "village" }
  ],
  "sfx": [
    { "cue": "1.hook", "sfx": "pop", "why": "Player joined toast + nametag pop" },
    { "cue": "2.mock", "sfx": "chat", "why": "Server mockery chat line appears" }
  ]
}
```

---

## Tuning Rules (`music.gain: -14` / `musicUnderVoiceDb: [11, 22]`)

- Why `-14` instead of `-16` or `-19`? Because the owner specifically asked for `~110%+` musical presence so the Up piano/strings carry real warmth and tears instead of vanishing behind the voice, while voice still stays `>= 3 dB` clear in every spoken half-second (`voiceOverRestMedianDb >= 9 dB`).
- **Always drop a `1–2s` `"mood": "none"` pause** right before the Owner discovers the truth (`5.owner_clue`), then bring `up_happy.m4a` swelling straight back in! That silence contrast is what makes the happy transition hit emotionally.
- Generate starter `sound.json` locally (`python3 scripts/sound.py draft <film>`); **GitHub Actions (`render-chunked-tts.yml`) runs `python3 scripts/sound.py build <film>`** (keep the laptop idle):
  ```bash
  python3 scripts/sound.py draft <film>
  ```
