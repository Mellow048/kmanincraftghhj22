# kmanincraftghhj22 — Minecraft Engine + High-Retention Automated Shorts

This repository combines the **claude-shorts-skills Minecraft engine** (`src/minecraft/`, `src/director/`, `scripts/mcshort/`, `scripts/mccheck/`, `scripts/mcsound/`, `tools/mc_extract.py`) with our preserved channel characters, retention playbooks, Edge-TTS/PocketSphinx/`sound.py` automation, non-blooming 2D pixel `<Captions>`, and GitHub Actions cloud rendering.

## Required Reading Before Scripting or Directing
1. **Retention & Camera Choreography**: [docs/retention/CAMERA-CHOREOGRAPHY.md](docs/retention/CAMERA-CHOREOGRAPHY.md) (constant-motion, word-locked Zack D Films style), [docs/retention/VIRAL-DIRECTION-MANUAL.md](docs/retention/VIRAL-DIRECTION-MANUAL.md), and [docs/retention/WHY-THE-3-HITS-BLEW-UP.md](docs/retention/WHY-THE-3-HITS-BLEW-UP.md)
   - **0–3s Instant Hook**: No logo, no greeting, no slow crawl. Open directly on an unmistakable visual contradiction or crisis.
   - **Constant-Motion Word Sync**: Camera never stops moving (`moves` + `aim`/`whip`/`pov`), arrives on/before every spoken `@word`, varies size/angle every beat, uses close `<= 0.75 m` physical contact + hinged `doors` + rising `steams`/`beams`, and pairs every beat with word-synced `sound.json` SFX (`>= 40/min`) + `beds`.
   - **7-Beat Spine**: Hook -> Setup -> Objective -> Complication -> Escalation -> Twist (reframing a planted clue) -> Emotional Payoff + CTA/Loop.
2. **Topic Bibles & Cast**:
   - Main characters: [topics/CHARACTERS.md](topics/CHARACTERS.md) (`assets/skins/wide/`)
   - In This Town: [topics/in-this-town/README.md](topics/in-this-town/README.md) & [WHY-IT-WORKED.md](topics/in-this-town/WHY-IT-WORKED.md)
   - Server Lore: [topics/server-lore/README.md](topics/server-lore/README.md)
   - Explainer: [topics/explainer/README.md](topics/explainer/README.md)
3. **Engine & Cinematography Skills**: [skills/minecraft-story/SKILL.md](skills/minecraft-story/SKILL.md), [CINEMATOGRAPHY.md](skills/minecraft-story/CINEMATOGRAPHY.md), and [ENGINE_API.md](skills/minecraft-story/ENGINE_API.md).

## Execution Rules
- **Visual-Narration Sync (CRITICAL — Zero Narration/Video Mismatch):**
  1. **Show the spoken subject ON or BEFORE its `@word`, never after**: if the narrator mentions a *villager*, *sunbeam smoking*, *red door*, *golden apple*, or *brewing stand*, that subject must be clearly visible on screen from shot start (`f 0..6`) or on `@word`, never revealed only as the camera pans away at the end of the line.
  2. **Never park the camera behind the lead's back blocking the subject**: stage an off-axis 3/4 diagonal or over-the-shoulder two-shot so the lead's face/reaction AND the target mob/prop sit cleanly side-by-side inside the frame (`x 0.04..0.84`, `y 0.08..0.75`).
  3. **Lock `"compose": {"see": [...]}` in `anim/autokey.json` for every named subject/landmark**: never leave `"frame": ["lead"]` alone when a co-star mob or prop is the point of the line — otherwise auto-fit will re-aim off the subject. Keep `look.y >= 0.45` on grounded shots and require `python3 scripts/mccheck/mcq.py gate <slug>/short` (`0 FAIL`, passing `SEE`, `SEE_BLOCKED`, and `LOOK_UNDERGROUND`) before rendering.
- **Never render full videos locally.** Render MP4s on GitHub Actions (`.github/workflows/render.yml`).
- Side characters use Mojang's skill villagers (`villager` w/ `type/*` + `profession/*` overlays), vanilla players, and Mojang mobs (`src/minecraft/mobs/models.ts`).
- Automated pipeline:
  1. `npm run new -- "Your Title" --topic in-this-town|explainer|server-lore|story`
  2. `npm run tts -- <slug>`
  3. `npm run narration -- build <slug> --require-alignment`
  4. `npm run sound -- build <slug>`
  5. `npm run stage -- <slug>`
  6. `npm run typecheck && npm run check`
  7. Render on GitHub Actions via `render.yml`.
