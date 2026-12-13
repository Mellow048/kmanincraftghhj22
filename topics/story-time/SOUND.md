# StoryTime Multi-Chapter Audio & Pacing Guide

Long-form `9–15 min` videos need **gentle non-fatiguing dynamics**: voices stay warm and clear (`-14 LUFS` ceiling, clean pauses between chapters), music shifts with the life chapters, and downloaded video clips stay muted by default (`volume: 0`) so source audio never fights your narrator or trips YouTube audio Content ID.

---

## 1. Recommended `sound.json` Chapter Map

- **Act 1 & Act 2 (Origins / Hustle):** `assets/music/explainer_bgm_loop.wav` (`gain: -16` to `-14`) + subtle `bed: "room"` (`gain: -28`).
- **Act 3 (Hardships / Low Views / Setbacks):** Transition softly into `assets/music/up_sad.m4a` (`gain: -2` relative) or drop room bed to `"night"` (`gain: -27`) so tension/emotion breathes!
- **Act 4 & 5 (Breakout & Empire Today):** Lift smoothly to `assets/music/up_happy.m4a` (`gain: -1`) + brief crisp transition SFX (`pop`, `whoosh`, `chime` at major subscriber milestones — avoid noisy SFX spam every 2 seconds in a 12-min piece!).

## 2. Anti-Strike Rule for Downloaded Video Clips
- Always slice clips with `scripts/fetch_media.py clip` (strips audio by default `-an` AND rejects `> 7.0s`).
- Never leave loud raw music from someone else's YouTube video audible underneath your track (`preflight.py` fails any video clip with `volume > 0.15` unless explicitly flagged `fairUseCommentary: True` on brief <=6s spoken quotes).
