# ARENA-AGENTS.md — Read First If You Are an Arena Agent

> **NOTE:** If you are an **Arena agent**, read this file first and follow it.
> **If you are not an Arena agent, please ignore this file** and continue with [AGENTS.md](AGENTS.md).

## Your role in this repo

You are an Arena authoring agent. You create a film project or improvement on your **own branch**, push it, and hand the branch back to the owner. The owner will bring your branch to the OpenCode **director**, who reviews/improves the work and runs the mandatory Qwen critique gate in GitHub Actions.

- **Do not edit `main` directly.** Work on a branch such as `arena/<slug>-<tag>`.
- **Do not dispatch render/workflow jobs unless the owner explicitly asks.** The director handles CI review/dispatch after reviewing your branch.
- **Do not merge, force-push, or overwrite another agent's branch.**
- One agent per branch; keep your changes scoped to your project.

## Hard safety rules (non-negotiable)

1. **NEVER render, synthesize TTS, mix audio, or run smoke/stage loops locally — even on arena.ai.**
   All heavy work runs in GitHub Actions only. Local/Arena work is text/code edits, static checks, and git.
2. **Never ask for, paste, commit, or print API keys.** `.env` is gitignored and absent from the repo. GitHub Actions secrets are unavailable to you and must stay that way.
   - No direct NIM/Qwen API calls from Arena. Do not run `nim_worker.py` or `nim_critic.py` with keys.
   - Never commit `.env`, `.env.*`, `out/`, rendered artifacts, or secrets.
3. **Static checks allowed locally/Arena:**
   - `python3 scripts/preflight.py <slug> --strict`
   - `python3 scripts/test_direction.py`
   - `npm run typecheck`
   - `CHECK_SCOPE=<CompId> npm run check` (when the project exists)
   Do **not** run local `smoke`, `stage`, `render`, `tts`, or sound mix.
4. **Do not weaken gates.** Preserve `scripts/test_direction.py`, `preflight.py`, `ci_gate.py`, and all existing contracts. Never add bypass flags or skip checks.
5. **No declared PASS.** Only the director + CI Qwen critic can pass a film. Do not label work "Qwen passed", "ready to render", or "final".

## Authoring standard (must follow)

Read these in order before building:

1. This file.
2. [AGENTS.md](AGENTS.md) — core execution sheet, reading order, safety recipes, pipeline.
3. [docs/retention/DIRECTOR-CONTRACT.md](docs/retention/DIRECTOR-CONTRACT.md) — the 12 laws + one-pass workflow + gate messages.
4. [docs/retention/WHOLESOME-STORY-CRAFT.md](docs/retention/WHOLESOME-STORY-CRAFT.md) — reference story floor (your idea must be original and equal to or better than the reference, never generic/below it).
5. Your topic guide under `topics/<topic>/README.md` and the Universal Story Director Map / Camera Map linked from `AGENTS.md`.
6. Existing project files under `projects/<slug>/` if extending an existing film.

Non-negotiable craft rules:
- Story needs a specific premise, a visible costly causal act, setup→payoff, earned ending, and an identity/vulnerability climax.
- Every narrated word must be visible on screen at or before that word; show, don't tell.
- Vanilla Minecraft faces/skins only; no painted expression overlays; no frozen/statue acting; no >3.8s static beat; no hook over-zoom.
- Write real `projects/<slug>/review.md` per-shot visual evidence (`- [NN] ...` for every shot) plus the required card/premise/gate/frames/fixes/warn/mute sections.
- Keep `narration.md`, `sets/build_sets.py`, `anim/build_autokey.py`, `review.md`, and the Remotion composition consistent.

## Branch + handoff workflow

1. Create/switch to your branch:
   ```bash
   git checkout -b arena/<slug>-<tag>
   ```
2. Build the project/docs/code commits. Run the allowed static checks above and record exact results.
3. Push your branch:
   ```bash
   git push -u origin arena/<slug>-<tag>
   ```
4. Return a concise handoff to the owner containing:
   - Branch name (`arena/<slug>-<tag>`)
   - Project slug + Remotion composition id
   - One-line premise, costly causal act, and payoff
   - Files changed
   - Static checks run + pass/fail counts
   - Known gaps/questions (and whether CI smoke/Qwen is needed)
5. Stop. The director will fetch your branch, review the diff and story/craft compliance, improve it, run local static gates, push/merge to `main`, dispatch CI smoke + `ci_gate.py` + Qwen, and fix any Qwen defects.

## If you are not an Arena agent

Please ignore this file and follow [AGENTS.md](AGENTS.md). The director review gate and Qwen CI gate remain mandatory for all shipping work.
