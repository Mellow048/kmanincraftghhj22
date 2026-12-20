# AGENTS.md — AI Minecraft Video Studio

> **#1 STUDIO LAW (READ FIRST — ABOVE EVERYTHING ELSE):**
> **The script should make the viewer want to know what happens next. The visuals should make the viewer afraid to look away.**

## 1. Non-Negotiable Core Rules
- **Laptop stays idle (owner rule):** NEVER run local MP4 renders, Chromium `smoke_render.mjs`, TTS synthesis, or audio mixes on the laptop. Run only pure-Python checks (`preflight.py`, `test_direction.py`, `stage_composition.py`), `npm run typecheck`, `git`, and GitHub Actions (`render-chunked-tts.yml`).
- **Default TTS is `edge-tts`** (`en-US-GuyNeural`, `--rate=+10%`, owner-preferred `2026-12-20`). `clone`/`kokoro` are opt-in explicit `--engine` backends only.
- **Narration is the floor, NOT the storyboard.** Expand every key verb into anticipation → physical action → contact → follow-through → persistent state. NEVER substitute a standing pose, generic walk, teleport, or fake label for an actual physical action.
- **Autonomous quality gate:** Never pause to ask *"is this good?"*. Judge every frame honestly against `standards/FINAL_QUALITY_ASSURANCE.md` and `references/`. If NVIDIA NIM critic returns **`CRITIC_OFFLINE` (exit 4, HTTP 502/503/504)**, record the exact error and run the **Offline Critic Self-Audit** over every fresh smoke-sheet tile instead of stalling.
- **Protect secrets & keep-outs:** Never leak API keys (`.env` / GitHub secrets). Never commit untracked owner keep-out files (`GOAL.txt`, stray `thumbnails/*.png`). Never delete `projects/`, `topics/*/reference/`, `unfinished/`, or remote branches.

## 2. Clean Reading Map (Read Only What Your Role Needs!)
1. **Before writing or editing ANY script:**
   - [standards/STORY_AND_SCRIPT_WRITING.md](standards/STORY_AND_SCRIPT_WRITING.md)
   - [references/](references/) (pick ONE category: `InThisTown/`, `ServerLore/`, or `Explainer/`)
   - [memory/STORY_HISTORY.md](memory/STORY_HISTORY.md), [memory/USED_PREMISES.md](memory/USED_PREMISES.md), [memory/USED_ENDINGS.md](memory/USED_ENDINGS.md) *(prevent recycling plots across episodes!)*
2. **Before blocking, animating, or setting cameras:**
   - [standards/NARRATION_VISUAL_ALIGNMENT.md](standards/NARRATION_VISUAL_ALIGNMENT.md)
   - [standards/CHARACTER_PERFORMANCE.md](standards/CHARACTER_PERFORMANCE.md)
   - [standards/CAMERA_DIRECTION.md](standards/CAMERA_DIRECTION.md)
   - [memory/PRODUCTION_FAILURES.md](memory/PRODUCTION_FAILURES.md) *(don't repeat known bugs!)*
3. **Audio, pacing, captions, and sound:**
   - [standards/EDITING_AND_SOUND_DESIGN.md](standards/EDITING_AND_SOUND_DESIGN.md)
4. **Before calling ANY video finished:**
   - [standards/FINAL_QUALITY_ASSURANCE.md](standards/FINAL_QUALITY_ASSURANCE.md)

## 3. Production Pipeline (`projects/<slug>/`)
See [productions/README.md](productions/README.md) for how episode workspace artifacts map onto existing `projects/<slug>/` files without duplication.

1. Write/update `narration.md` & `sound.json` -> check `memory/` for originality.
2. Build sets (`sets/build_sets.py`) & choreography (`anim/build_autokey.py`) -> register composition in `src/Root.tsx`.
3. Run fast static checks locally:
   ```bash
   python3 scripts/test_direction.py
   npm run typecheck
   python3 scripts/stage_composition.py <slug>   # uses gate.py + preflight.py (with words.json)
   ```
4. Push to `main`, dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=true`).
5. Download `audit-<CompId>` and visually inspect **EVERY** `sheet*.png` tile honestly. Fix **every** visual mismatch before rendering (`audit_only=false`).
6. Fill `review.md` with per-shot evidence from real smoke pixels + `4 self-review answers`, push, dispatch final chunked render (`audit_only=false`; `skip_qwen=true` ONLY when NIM returns confirmed `CRITIC_OFFLINE` 503 outage).
7. Verify published GitHub Release MP4 URL and log the episode in `memory/`.

## 4. Worker-First Speed Rule (Optional — Never Stall)
- Run `python3 scripts/nim_worker.py` throughout the build loop (with `NIM_WORKER_SLOT` pinned per subagent session and `NVIDIA_API_KEY` / `NVIDIA_API_KEY_2`), logging usage safely in `out/nim-limits/worker-usage.jsonl`.
- If a worker or critic is offline, do NOT wait — proceed autonomously using deterministic checks and direct visual inspection.
