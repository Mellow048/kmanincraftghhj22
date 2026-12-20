# The Sound of an Explainer (`SOUND.md`)

> **MANDATORY EXPLAINER BACKGROUND MUSIC (ALL NEW FILMS):**  
> Every Explainer short **MUST** use **[`assets/music/explainer_bgm_loop.wav`](../../assets/music/explainer_bgm_loop.wav)** as its background music track (`"track": "assets/music/explainer_bgm_loop.wav"`), kept well under the narration (**`gain: -12`**, `9–21 dB` below the voice) so it **NEVER overpowers or competes with the voice**.  
> `scripts/new_short.py --topic explainer` wires this automatically into `projects/<slug>/sound.json`.

An Explainer is never voice only. Under the clear narration sits `explainer_bgm_loop.wav`, ambient room/world bed, and crisp Minecraft-style sound effects timed directly to every visual cut, emerald drop, vote pop, rule change, or lever pull.

---

## Commands (Laptop Stays Idle — CI Runs `sound.py build`!)

```bash
python3 scripts/sound.py draft <film>    # optional: builds initial sound.json for your shots (no audio mix)
# GitHub Actions (render-chunked-tts.yml) runs:
#   python3 scripts/sound.py build <film>
#   python3 scripts/sound.py check <film>
```

---

## Keeping BGM Subtle & Never Overpowering (`musicUnderVoiceDb: [9, 21]`)

`explainer_bgm_loop.wav` is an upbeat 32.5s loop mastered hot (`-13.7 LUFS`). `scripts/sound.py` scales its RMS relative to your narrator's speaking level:

```json
"music": {
  "track": "assets/music/explainer_bgm_loop.wav",
  "gain": -12,
  "sections": [
    { "from": "01", "mood": "explain" },
    { "from": "10", "mood": "tense", "gain": -2 },
    { "from": "18", "mood": "explain", "gain": 0 }
  ]
}
```

- **Default `gain: -12`** keeps music **`~12 dB` below the narration**. Do NOT push `gain` louder than `-9` (`musicUnderVoiceDb` check fails under `9 dB` of headroom!).
- Drop a quiet dramatic section by `gain: -3` (or `mood: "none"` for up to `1.5–2s` max silence) before the big reveal, then bring it back smoothly at `-12`.
- **Voice clarity target:** `voiceOverRestMedianDb >= 10 dB`, `sfxBuried == 0`.

---

## Effects & Ambient Beds

- At least **40 effects a minute**, synced to `"word": "..."` or cut timestamps:
  - Coins / emeralds dropping: `coin`, `coins`, `register`
  - Rules / papers / ballots / signs flipping: `paper`, `stamp`, `pop`, `ding`
  - Voting toast `[Vote] YES: 99%` or floating option numbers `1, 2, 3`: `pop`, `ding`, `buzz`
  - Doors / gates / chests / picks: `creak`, `thud`, `hit`, `whoosh`
- Beds: `"room"` for indoor council/throne/factory halls (`Zone` = `hall`, `council`, `bank`, `shop`), `"sky"` / `"village"` outdoors, `"cave"` in mines.

## Before Handover

- In CI logs, `python3 scripts/sound.py build <film>` prints **OK by the numbers**.
- Confirm `music` in the mix report reads **`~9–21 dB` under the voice** so `explainer_bgm_loop.wav` supports without ever drowning a syllable.
- Remind the owner that sound was measured mathematically, not listened to.
