# Editing, Pacing & Sound Design Standard

## 1. Default TTS Engine (`edge-tts`)
- **Owner default (2026-12-20):** `edge-tts` (`--engine edge`, `--voice en-US-GuyNeural`, `--rate=+10%`). Runs in ~10–20s in GitHub Actions (skips heavy CPU PyTorch/Chatterbox install).
- Optional explicit fallbacks only: `--engine clone` (Chatterbox) or `--engine kokoro`.
- Forced alignment runs in CI via `narration.py build <slug> --require-alignment`. Never synthesize TTS or mix locally when the owner's laptop should stay idle.

## 2. Pacing & Beat Rhythm
- Keep most visual setups between **1.5s–3.5s**. Split longer lines (>3.2s) with `sub_shots` or crisp mid-shot `cut: true` camera keys (e.g., 3-part POV cut on a 3-item realization line!).
- **Earned silence beats:** Place `# clip XX-silence wait 1.3` right before a punchline or suspense reveal (*"Nothing."*) — let dead air and stillness work!
- **Warm endings need breath:** Add a short lingering beat + gentle fade after the final visual payoff (never chop off mid-emotion).

## 3. Music & SFX
- Default background track: `assets/music/InThisTownMusic.aac`.
- Shift gently to `assets/music/in_this_town_sad.m4a` (`"loop": false`) for tender/sad/mercy/realization turns — never spam loop restarts.
- Use word-matched ambient beds (`night`, `cave`, `village`, `dawn`) and crisp SFX (footsteps, chest creak, thud/drop, bark/pant, soft wind).

## 4. Captions
- Crisp high-contrast white Minecraft pixel font, lower-center safe zone (never covering faces, bowls, chains, or dropped props!).
- Always verify captions on fresh smoke sheets — watch for truncated/garbled words or words sitting on top of key props.
