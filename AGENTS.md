# kmanincraftghhj22 — Minecraft Engine + High-Retention Automated Shorts

This repository combines the **claude-shorts-skills Minecraft engine** (`src/minecraft/`, `src/director/`, `scripts/mcshort/`, `scripts/mccheck/`, `scripts/mcsound/`, `tools/mc_extract.py`) with our preserved channel characters, retention playbooks, Edge-TTS/PocketSphinx/`sound.py` automation, non-blooming 2D pixel `<Captions>`, and GitHub Actions cloud rendering.

## Required Reading Before Scripting or Directing
1. **Engaging Minecraft Shorts — Retention & Camera Choreography**: [docs/retention/CAMERA-CHOREOGRAPHY.md](docs/retention/CAMERA-CHOREOGRAPHY.md) (Zack D continuous flight, narrator-as-baseline, `1 cut max`), [docs/retention/VIRAL-DIRECTION-MANUAL.md](docs/retention/VIRAL-DIRECTION-MANUAL.md), and [docs/retention/WHY-THE-3-HITS-BLEW-UP.md](docs/retention/WHY-THE-3-HITS-BLEW-UP.md)
   - **0–4s Instant Hook**: Explain *why I'm here / who this town is / the impossible MC rule* inside the first 4 seconds. No logo, no greeting, no slow mystery stall.
   - **Continuous Camera (`0–1 Cut Max`, Zero Teleports, Zero Cast Popping, Zero Scene Reuse)**: Never jump-cut every line (`"continuous": true`, `"from": "prev"`, `"fly"` + `"world"` persistent cast -> `CAM_TELEPORT` / `EXCESS_CUTS` FAIL). Never disable/re-enable characters mid-take (`CAST_POP` FAIL), never recycle identical spots across separate beats (`SCENE_REUSE` FAIL — place each beat in its own distinct zone), and show literally what the narrator says (`children`, `mayor`, `props`) on or before `@word`.
   - **Ban Broken Arms & Stiff Acting**: Never point/reach behind an actor's back (`BACKWARD_ARM` FAIL — turn `facing` to target!). Pair every action with full-body motion, close `<= 0.75 m` contact, real FX (`items`, `mines`, `doors`, `steams`, `beams`), `<= 0.43s` TTS pause cap (`narration.py`), and word-synced `sound.json` (`>= 40/min`) + `beds`.
   - **7-Beat Spine**: Hook -> Setup -> Objective -> Complication -> Escalation -> Twist (reframing a planted clue) -> Emotional Payoff + CTA/Loop.
2. **Topic Bibles & Cast (3 Distinct Channels — Never Let Viewers Suspect They Are the Same Channel!)**:
   - Main & supporting skins: [topics/CHARACTERS.md](topics/CHARACTERS.md) (`assets/skins/wide/`) — built via `scripts/build_skins.py` (`wide/itt_red`, `wide/felint` w/ 3D small glasses, `wide/server_hero`, `wide/server_owner` w/ 3D gold crown, + Explainer & ServerLore secondary casts).
   - **Channel Identity Separation (`shader`, `captions`, `cameraStyle`):** Each `--topic` runs our Zack D narration-locked `cam_director.py` camera, tuned so each channel has its own unmistakable visual & editing fingerprint (`scripts/new_short.py` wires all of these automatically):
     - **`in-this-town`** ([README](topics/in-this-town/README.md), [WHY-IT-WORKED](topics/in-this-town/WHY-IT-WORKED.md)): `shader: "default"`, `captions.style: "mc-pixel"` (all-caps 5x7 blocky white at `y: 0.715`), `cameraStyle: "in-this-town"` (`expoOut`, crane swoops, `0-1` cut max), `InThisTownMusic.aac`, `wide/itt_red`.
     - **`explainer`** ([README](topics/explainer/README.md), [REFERENCE-STUDY](topics/explainer/REFERENCE-STUDY.md)): `shader: "explainer-clean"` (bright crisp Overworld daylight, zero dark vignette/washout), `captions.style: "clean-sans"` (bold rounded sans-serif preserving spoken case at `y: 0.59`), `cameraStyle: "explainer"` (smooth front/3-quarter lateral slides, diagram headroom `0.19`, clean prop-stage cuts), `explainer_bgm_loop.wav` (`gain: -12`), `wide/felint` (w/ 3D small glasses) + `wide/sterling`, seamless `"And that's..."` Frame-0 loop.
     - **`server-lore`** ([README](topics/server-lore/README.md), [REFERENCE-SCRIPTS](topics/server-lore/REFERENCE-SCRIPTS.md)): `shader: "server-shaders"` (BSL/Complementary shaders: volumetric FBM shader clouds, golden sun shafts, sunlit green/amber highlights vs sapphire shadows, Pro-Mist lantern bloom — or `"server-shaders-night"`), `captions.style: "smp-pixel"` (`size: 0.88, y: 0.575`, solid drop shadow + gold accent), `cameraStyle: "server-lore"` (`inOut` contemplative glides + wide spawn sign orbits + IRL room cutaways), `chatHud` + `crouch` + `badge` (`!`), `up_happy.m4a` ↔ `up_sad.m4a` dual-track crossfades, `wide/server_hero` + `wide/server_owner`.
3. **Engine & Cinematography Skills**: [skills/minecraft-story/SKILL.md](skills/minecraft-story/SKILL.md), [CINEMATOGRAPHY.md](skills/minecraft-story/CINEMATOGRAPHY.md), and [ENGINE_API.md](skills/minecraft-story/ENGINE_API.md).

## Execution Rules
- **Visual-Narration Sync (CRITICAL — Zero Narration/Video Mismatch):**
  1. **Show the spoken subject ON or BEFORE its `@word`, never after**: if the narrator mentions a *villager*, *sunbeam smoking*, *red door*, *golden apple*, or *brewing stand*, that subject must be clearly visible on screen from shot start (`f 0..6`) or on `@word`, never revealed only as the camera pans away at the end of the line.
  2. **Never park the camera behind the lead's back blocking the subject**: stage an off-axis 3/4 diagonal or over-the-shoulder two-shot so the lead's face/reaction AND the target mob/prop sit cleanly side-by-side inside the frame (`x 0.04..0.84`, `y 0.08..0.75`).
  3. **Lock `"compose": {"see": [...]}` in `anim/autokey.json` for every named subject/landmark**: never leave `"frame": ["lead"]` alone when a co-star mob or prop is the point of the line — otherwise auto-fit will re-aim off the subject. Keep `look.y >= 0.45` on grounded shots and require `python3 scripts/mccheck/mcq.py gate <slug>/short` (`0 FAIL`, passing `SEE`, `SEE_BLOCKED`, and `LOOK_UNDERGROUND`) before rendering.
- **Never render full videos locally.** Render MP4s on GitHub Actions (`.github/workflows/render.yml`).
- **Deliver both the Video AND a `1080x1920` Thumbnail (`scripts/thumbnail.py`, NEVER AI image generation):** After inspecting stills and dispatching the cloud render, generate a matching `1080x1920` thumbnail in `thumbnails/` directly from a captionless (`captions: []`) 3D engine frame + `src/minecraft/pixelfont.ts` glyphs (full-bleed header + nametag pills for `in-this-town` / `explainer`; 2-panel contrast split for `server-lore`) and visually inspect the finished PNG before handoff.
- Side characters use Mojang's skill villagers (`villager` w/ `type/*` + `profession/*` overlays), vanilla players, and Mojang mobs (`src/minecraft/mobs/models.ts`).
- Automated pipeline:
  0. `npm run setup:assets` (only needed once on a fresh clone to extract vanilla Mojang textures + procedural FX into `mc-assets/`; `npm run stage -- <slug>` also auto-bootstraps them if missing)
  1. `npm run new -- "Your Title" --topic in-this-town|explainer|server-lore|story`
  2. `npm run tts -- <slug>`
  3. `npm run narration -- build <slug> --require-alignment`
  4. `npm run sound -- build <slug>`
  5. `npm run stage -- <slug>`
  6. `npm run typecheck && npm run check`
  7. Render on GitHub Actions via `render.yml` (or pass `frames` + splice with `scripts/patch_glue.py`).
  8. Build & visually inspect the `1080x1920` thumbnail via `npm run thumb` (`scripts/thumbnail.py`).
