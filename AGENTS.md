# AGENTS.md — AI Minecraft Video Studio

> **#1 STUDIO LAW (READ FIRST — ABOVE EVERYTHING ELSE):**
> **The script should make the viewer want to know what happens next. The visuals should make the viewer afraid to look away.**

## 1. Non-Negotiable Core Rules
- **Laptop stays idle (owner rule):** NEVER run local MP4 renders, Chromium `smoke_render.mjs`, TTS synthesis, or audio mixes on the laptop. Run only pure-Python checks (`preflight.py`, `test_direction.py`, `stage_composition.py`), `npm run typecheck`, `git`, and GitHub Actions (`render-chunked-tts.yml`).
- **Default TTS is `edge-tts`** (`en-US-GuyNeural`, `--rate=+10%`, owner-preferred `2026-12-20`). `clone`/`kokoro` are opt-in explicit `--engine` backends only.
- **Narration is the floor, NOT the storyboard.** Expand every key verb into anticipation → physical action → contact → follow-through → persistent state. NEVER substitute a standing pose, generic walk, teleport, or fake label for an actual physical action.
- **Autonomous quality gate (self-critique first to save NIM RPM):** Never pause to ask *"is this good?"*. Judge every frame honestly against `standards/FINAL_QUALITY_ASSURANCE.md` and `references/`. **Qwen (`nim_critic.py`) shares the same `NVIDIA_API_KEY` pool as `nim_worker.py` (28 RPM/key hard cap under ~30–40 RPM)**, so during draft iteration use `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; `skip_qwen=true` also works) and do **agent self-critique** first (`0` NIM RPM). Save Qwen for **one optional pre-final check** before final ship; if Qwen returns **`CRITIC_OFFLINE` (exit 4, HTTP 502/503/504)**, record the exact error and complete the **Offline Critic Self-Audit** in `review.md` instead of stalling.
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
4. **Before calling ANY video finished (and to make sure it is not boring):**
   - [standards/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md](standards/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md) — the full handbook: hook/story rules, 7-step action decomposition, held-prop & handoff staging, camera/framing, editing/pacing/burst budget, Film #4 case study (rounds 3–4), production failures log 1–25, pre-ship checklist. Also mirrored at `topics/in-this-town/reference/the-player-who-sold-everything-for-a-zombie/MAKING_A_VIDEO_THAT_IS_NOT_BORING.md` with the full source bundle and next to the standalone Tester HTML.
   - [standards/FINAL_QUALITY_ASSURANCE.md](standards/FINAL_QUALITY_ASSURANCE.md)

## 3. Production Pipeline (`projects/<slug>/`) — Plan First, Fast & Amnesia-Proof
See [productions/README.md](productions/README.md) for how episode workspace artifacts map onto existing `projects/<slug>/` files without duplication.

0. **Plan First (`projects/<slug>/PLAN.md`):** Before coding or delegating, write/fill `PLAN.md` (scaffolded by `npm run beat -- new` / `npm run new`, or copy [templates/PLAN_TEMPLATE.md](templates/PLAN_TEMPLATE.md)). Put the premise, Frame-0 hook, cast/scenes, worker batch queue, and resume state on disk so **200k-context models never suffer amnesia** and workers don't need oral re-explaining. Re-read `PLAN.md` after any context compaction.
1. Write/update `narration.md` & `sound.json` -> check `memory/` for originality. *(Prefer `npm run beat` / `story.py` ~60–120 lines instead of hand-coding 1,000+ raw coordinates!)*
2. Build sets (`sets/build_sets.py`) & choreography (`anim/build_autokey.py`) -> register composition in `src/Root.tsx`.
3. Run fast static checks locally *(fast models like Flash: fix, then **re-run once more** after your last edit so nothing slips through!)*:
   ```bash
   python3 scripts/test_direction.py
   npm run typecheck
   python3 scripts/preflight.py <slug> --strict
   ```
   *(Run `python3 scripts/stage_composition.py <slug>` only when `mc-assets/` is already extracted and `words.json` exists — otherwise CI stages it.)*
   - **Reusable 3D Pre-Flight Tester & Mini Editor (`tools/tester/tester.html`):** Keep `tools/tester/tester.html` **clean and untouched** as the reusable master template (NEVER bake a short or Mojang PNGs into it). For **every** short you build or rework (especially with 2–4 parallel sessions), **duplicate it and embed your project inside the copy** so it's ready and waiting for the owner to open/double-click:
     ```bash
     npm run tester -- <slug> --copy --raw --build-only
     ```
     This writes a standalone, gitignored `tools/tester/tester-<slug>.html` (with isolated `localStorage`, auto-loaded voxel sets, `autokey.json`, `shots.json`, `narration.md`, `words.json`, plus real 1.21.10 block/entity/skin textures — works even via `file://`). It includes a Blender-lite **Mini Editor**: all 34 real mob rigs with clickable **Pose Bones (`P`)**, movable **Film Camera** position/target, **Templates (`+`)** (Living mobs, interactable Props, Structures, 2D Text/Pictures, 3D Text), **Auto-Key OFF by default** (unkeyed moves revert on scrub/play unless you press **`K`**), and **Export Patch for Agent (`E`)** (`editor_patch_<slug>.json`). After editing `rig_bridge.ts` or `editor_templates.ts`, re-bundle with `npm run tester:rigs`. *(Does NOT replace final CI smoke audit or `review.md` evidence.)*
4. Push to `main`, dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=true` — skips Qwen automatically unless `run_qwen=true`, so draft smoke passes spend `0` NIM RPM).
5. Download `audit-<CompId>` and visually inspect **EVERY** `sheet*.png` tile honestly (**agent self-critique first**). Fix **every** visual mismatch before rendering (`audit_only=false`).
6. Fill `review.md` with per-shot evidence from real smoke pixels + `4 self-review answers`, update `PLAN.md`, push, and dispatch final chunked render (`audit_only=false`; pass `skip_qwen=true` if preserving worker RPM for owner-approved self-audit or when NIM returns confirmed `CRITIC_OFFLINE` exit `4`).
7. Verify published GitHub Release MP4 URL and log the episode in `memory/`.

## 4. Worker-First Speed Rule (Plan First, Never Stall)
- **Use workers throughout the build loop when available** — first run `export NIM_WORKER_SLOT=1` (session 2 uses `2`) and `python3 scripts/nim_worker.py --status` (`0` RPM check). Batch related questions into 1 call and pass `--plan projects/<slug>/PLAN.md` so the worker already knows your goal without re-explaining.
- Usage is logged (secret-free) in `out/nim-limits/worker-usage.jsonl`. Always verify worker replies against actual files/diffs before applying.
- **No-lockout fallback (relaxed rule):** If `nim_worker.py` returns **exit `4` (`NIM_WORKER_OFFLINE`)**, returns an auth error (`401`/`403` exit `1`), no key is configured, or the key is cooling down on `429`/`5xx`, **do NOT stall and do NOT get locked on a rule** — just do the task yourself and keep making progress (mention a `401`/`403` key error once to the owner).
