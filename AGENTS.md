# kmanincraftghhj22 — Minecraft Engine + High-Retention Automated Shorts

This repository combines the **claude-shorts-skills Minecraft engine** (`src/minecraft/`, `src/director/`, `scripts/mcshort/`, `scripts/mccheck/`, `scripts/mcsound/`, `tools/mc_extract.py`) with our preserved channel characters, retention playbooks, Edge-TTS/PocketSphinx/`sound.py` automation, non-blooming 2D pixel `<Captions>`, and GitHub Actions cloud rendering.

## Required Reading Before Scripting or Directing
1. **Retention & Hook Architecture**: [docs/retention/VIRAL-DIRECTION-MANUAL.md](docs/retention/VIRAL-DIRECTION-MANUAL.md) & [docs/retention/WHY-THE-3-HITS-BLEW-UP.md](docs/retention/WHY-THE-3-HITS-BLEW-UP.md)
   - **0–3s Instant Hook**: No logo, no greeting, no slow crawl. Open directly on an unmistakable visual contradiction or crisis.
   - **Fast Pacing**: Target **~250–255 WPM**, **0.08–0.12s** air gaps (`--gap 0.10`), and **1.5–2.6s median shot duration** with real angle/size contrast every cut.
   - **7-Beat Spine**: Hook -> Setup -> Objective -> Complication -> Escalation -> Twist (reframing a planted clue) -> Emotional Payoff + CTA/Loop.
2. **Topic Bibles & Cast**:
   - Main characters: [topics/CHARACTERS.md](topics/CHARACTERS.md) (`assets/skins/wide/`)
   - In This Town: [topics/in-this-town/README.md](topics/in-this-town/README.md) & [WHY-IT-WORKED.md](topics/in-this-town/WHY-IT-WORKED.md)
   - Server Lore: [topics/server-lore/README.md](topics/server-lore/README.md)
   - Explainer: [topics/explainer/README.md](topics/explainer/README.md)
3. **Engine & Cinematography Skills**: [skills/minecraft-story/SKILL.md](skills/minecraft-story/SKILL.md), [CINEMATOGRAPHY.md](skills/minecraft-story/CINEMATOGRAPHY.md), and [ENGINE_API.md](skills/minecraft-story/ENGINE_API.md).

## Execution Rules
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
