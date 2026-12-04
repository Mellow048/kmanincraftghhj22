# kmanincraftghhj22 — Minecraft Engine + Automated Shorts Workflow

This repository runs the **claude-shorts-skills Minecraft engine** (`src/minecraft/`, `src/director/`, `scripts/mcshort/`, `scripts/mccheck/`, `scripts/mcsound/`, `tools/mc_extract.py`) combined with automated Edge-TTS / PocketSphinx alignment / `sound.py` mixing / crisp non-blooming 2D pixel `<Captions>` / chunked GitHub Actions rendering.

## Skills
- `skills/minecraft-story/` — multi-shot voxel story direction (`S0-S8`), cinematography rules (`CINEMATOGRAPHY.md`), camera & FX API (`ENGINE_API.md`), and skin validation (`scripts/check_skin.mjs`).
- `skills/minecraft-shorts/` — What-if and Ladder script formulas.
- `skills/captions/` — Shorts-safe caption guidelines.

## Main Character Skins vs Side Characters
- **Main character skins** (`assets/skins/wide/`, synced to `mc-assets/custom/skins/wide/`):
  - Explainer: `wide/felint` (Leo/Felint), `wide/sterling` (EliteLead/Sterling)
  - Server Lore: `wide/server-hero`, `wide/server-owner`
  - In This Town / Monster Village: `wide/itt-kid`, `wide/mv-hero`
- **Side characters**: always use the skill's real Minecraft Java textures and models (`villager` biome/profession variants, Mojang `wide/steve`, `slim/alex`, `wide/ari`, `wide/kai`, etc., and vanilla mobs in `src/minecraft/mobs/models.ts`).

## Camera Technique
- Driven by `src/minecraft/direction.ts` (`CAM_SMOOTH = 2.0` Gaussian smoothing respecting `cut: true`, `seg()` cubic/expo/back easing, 1.5 cm slow-sine handheld drift, impact shakes, `rumble`) and `scripts/mcshort/autokey.py` (`push`, `pull`, `orbit`, `arc`, `pan`, `whip`, `dolly_zoom`, `reveal`, `handheld`, `crash`, `zoom`, `track`).

## Automated Short Pipeline
1. Scaffold: `npm run new -- "Your Title" --topic explainer|server-lore|in-this-town|story`
2. Voice synthesis: `npm run tts -- <slug>`
3. Word alignment + shots: `npm run narration -- build <slug> --require-alignment`
4. Music & SFX mix: `npm run sound -- build <slug>`
5. Stage worlds & plan/direction: `npm run stage -- <slug>`
6. Verify: `npm run typecheck && npm run check`
7. Cloud render on GitHub Actions: dispatch `.github/workflows/render.yml` (`McDemo` or `<CompId>`).
