# kmanincraftghhj22 — AI Minecraft Shorts Framework

Vertical `9:16` Minecraft story & explainer shorts built with **Remotion + Three.js**, real Java textures (`N8AO` + `McPost`), Python staging/camera gates, **`edge-tts`** default voice synthesis, and **GitHub Actions** cloud rendering.

> **Laptop stays idle (owner rule):** Never run local MP4 renders, Chromium `smoke_render.mjs`, TTS synthesis, or audio mixes on the laptop. Run only pure-Python static checks (`preflight.py`, `test_direction.py`, `stage_composition.py`), `check:itt`, `npm run typecheck`, `git`, and GitHub Actions (`.github/workflows/render-chunked-tts.yml`).

---

## Start Here (Read Only What Your Role Needs)

1. **[AGENTS.md](AGENTS.md)** — Non-negotiable studio laws, **`edge-tts`** default (`en-US-GuyNeural`, `--rate=+10%`), production pipeline, and reading map.
2. **Standards (`standards/`):**
   - [STORY_AND_SCRIPT_WRITING.md](standards/STORY_AND_SCRIPT_WRITING.md) — 20 universal script laws & anti-AI-slop rules
   - [NARRATION_VISUAL_ALIGNMENT.md](standards/NARRATION_VISUAL_ALIGNMENT.md) — Narration-to-visual lockstep rules
   - [CHARACTER_PERFORMANCE.md](standards/CHARACTER_PERFORMANCE.md) — Body acting, eyelines, vanilla-face rule, no mob crouch
   - [CAMERA_DIRECTION.md](standards/CAMERA_DIRECTION.md) — `9:16` framing, camera motion, safe zones
   - [EDITING_AND_SOUND_DESIGN.md](standards/EDITING_AND_SOUND_DESIGN.md) — `edge-tts`, pacing, silence holds, `InThisTownMusic.aac` / `in_this_town_sad.m4a`
   - [FINAL_QUALITY_ASSURANCE.md](standards/FINAL_QUALITY_ASSURANCE.md) — Visual self-audit & ship criteria
3. **Category References & Originality Memory:**
   - [references/InThisTown/](references/InThisTown/) — Category identity, writing style, and **[STORY_BEATS_AND_TWISTS.md](references/InThisTown/STORY_BEATS_AND_TWISTS.md)** (5-question rule test, 11 measured beats, 7 twist kinds, 6 music cues — adapted from `viewgum/in-this-town-story-skill`, CC BY 4.0)
   - [references/ServerLore/](references/ServerLore/) & [references/Explainer/](references/Explainer/)
   - [memory/](memory/) — `STORY_HISTORY.md`, `USED_PREMISES.md`, `USED_ENDINGS.md`, `CHARACTER_REGISTRY.md`, `PRODUCTION_FAILURES.md`
4. **Engine, Topics & Workflows:**
   - [ENGINE.md](ENGINE.md) — Renderer, `src/minecraft/`, `mcq.py`, thumbnails, patch-and-glue
   - [productions/README.md](productions/README.md) — Episode workspace mapping onto `projects/<slug>/`
   - [topics/in-this-town/README.md](topics/in-this-town/README.md), [topics/explainer/README.md](topics/explainer/README.md), [topics/server-lore/README.md](topics/server-lore/README.md), [topics/story-time/README.md](topics/story-time/README.md)
   - [docs/REFERENCE_BASELINE_CARD.md](docs/REFERENCE_BASELINE_CARD.md) — 45s cheat-card distilling all 6 reference hits (`python3 scripts/reference_gate.py --digest`)
   - [docs/VIRAL_STORY_PLAYBOOK.md](docs/VIRAL_STORY_PLAYBOOK.md) — 7-beat viral Shorts blueprint, MC-logic running gags, continuity laws & 1-line helpers
   - [docs/AUTONOMOUS-BASELINE-GUIDE.md](docs/AUTONOMOUS-BASELINE-GUIDE.md) — 6-reference floor, 6-point Go/No-Go scorecard, `CRITIC_OFFLINE` (exit 4) self-audit fallback
   - [docs/retention/CAMERA-CHOREOGRAPHY.md](docs/retention/CAMERA-CHOREOGRAPHY.md), [docs/retention/WHOLESOME-STORY-CRAFT.md](docs/retention/WHOLESOME-STORY-CRAFT.md), [docs/retention/DIRECTOR-WORKER-WORKFLOW.md](docs/retention/DIRECTOR-WORKER-WORKFLOW.md)
   - [skills/minecraft-story/ENGINE_API.md](skills/minecraft-story/ENGINE_API.md) & [skills/mini-worker/SKILL.md](skills/mini-worker/SKILL.md) (`.claude/skills` and `.opencode/skills/mini-worker` symlink to `skills/` — single source of truth)

---

## Quick Daily Commands (Local Static Only)

```bash
# Scaffold & BeatKit
npm run new -- "Title" --topic in-this-town
npm run beat -- new "In This Town, I Am The Only Snow Golem" --topic in-this-town
npm run beat -- build projects/<slug>/story.py

# Check InThisTown script pace, 11-beat shape, openings & banned endings
npm run check:itt -- projects/<slug>/narration.md
# optional: node scripts/check_itt_script.mjs --seconds 90 --allow-final-cta projects/<slug>/narration.md

# Static checks (no local render/TTS! Fast models: fix, then re-run once more after your last edit)
python3 scripts/reference_gate.py --digest
python3 scripts/test_direction.py
npm run typecheck
python3 scripts/preflight.py <slug> --strict
python3 scripts/reference_gate.py <slug> --strict
python3 scripts/tester.py <slug> --copy --raw --build-only   # duplicate clean master tester.html (MASTER_BASE64=0) -> gitignored tester-<slug>.html; review in browser BEFORE CI!
npm run tester -- <slug> --copy                              # same, plus launch local HTTP server (auto-port, isolated localStorage, textures + mix.mp3)
npm run ship -- <CompId>   # once staged + smoke audit + review.md exist

# Plan-first mini-worker (0-RPM status check + fallback exit 4 = do it yourself)
export NIM_WORKER_SLOT=1   # session 2 uses 2
python3 scripts/nim_worker.py --status
python3 scripts/nim_worker.py --plan projects/<slug>/PLAN.md --dry-run --task "..."
python3 scripts/nim_critic.py <slug> --dry-run

# Repo clutter audit (dry-run by default)
npm run cleanup
```

For rendering, push to `main` and dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=true`, `skip_qwen=true` first to save NIM RPM while doing agent self-critique over every downloaded `sheet*.png` tile; fill `review.md`, then render with `audit_only=false`).

---

## Task Router

| Task / Symptom | Open |
|---|---|
| Write or check an `InThisTown` script | [STORY_AND_SCRIPT_WRITING.md](standards/STORY_AND_SCRIPT_WRITING.md), [STORY_BEATS_AND_TWISTS.md](references/InThisTown/STORY_BEATS_AND_TWISTS.md), `npm run check:itt` |
| Narration-video mismatch / stiff acting / mob crouch | [NARRATION_VISUAL_ALIGNMENT.md](standards/NARRATION_VISUAL_ALIGNMENT.md), [CHARACTER_PERFORMANCE.md](standards/CHARACTER_PERFORMANCE.md) |
| Camera clipping / framing / `9:16` eyelines | [CAMERA_DIRECTION.md](standards/CAMERA_DIRECTION.md), [CAMERA-CHOREOGRAPHY.md](docs/retention/CAMERA-CHOREOGRAPHY.md) |
| TTS (`edge-tts` default), silence holds, `in_this_town_sad.m4a`, captions | [EDITING_AND_SOUND_DESIGN.md](standards/EDITING_AND_SOUND_DESIGN.md) |
| Safe Python builders & prefabs (`Stage`, `SAFE_BLOCKS`, `make_boom`, `dig_action`, `pour_water_action`, `blink_squint`, `sleep_zzz`, `creeper_wade`, `shield_equip`) | [scripts/safecraft.py](scripts/safecraft.py), [scripts/prefabs.py](scripts/prefabs.py), [templates/RECIPES.md](templates/RECIPES.md) |
| Valid `direction.json` FX, overlays & skins | [ENGINE_API.md](skills/minecraft-story/ENGINE_API.md), [topics/CHARACTERS.md](topics/CHARACTERS.md), [scripts/mcshort/GOTCHAS.md](scripts/mcshort/GOTCHAS.md) |
| Pre-render Qwen critic / `CRITIC_OFFLINE` outage fallback | [docs/AUTONOMOUS-BASELINE-GUIDE.md](docs/AUTONOMOUS-BASELINE-GUIDE.md), `scripts/nim_critic.py` |
| Mini-worker usage & RPM limits | [skills/mini-worker/SKILL.md](skills/mini-worker/SKILL.md), [DIRECTOR-WORKER-WORKFLOW.md](docs/retention/DIRECTOR-WORKER-WORKFLOW.md) |
| Final QA before shipping | [FINAL_QUALITY_ASSURANCE.md](standards/FINAL_QUALITY_ASSURANCE.md) |
| Instant 3D pre-flight tester & Mini Editor (2–4 parallel sessions) | Keep [tools/tester/tester.html](tools/tester/tester.html) clean (`MASTER_BASE64=0`); run `python3 scripts/tester.py <slug> --copy --raw --build-only` and review in browser **before** GitHub Actions ([scripts/tester.py](scripts/tester.py); re-bundle rigs via `npm run tester:rigs`) |
