# Director + Fast Mini-Worker Workflow (2-session safe)

**Roles**
- **Director** = the primary OpenCode session model. Owns all final edits, judgment, local static gates, pushes, and CI dispatch.
- **Mini-worker** = `scripts/nim_worker.py` on NVIDIA NIM. Scoped fast text/code helper only; returns findings, exact replacements, or diffs. It does not edit shared files directly and is **not** a vision reviewer — you inspect smoke sheets directly first, and Qwen is an optional pre-final vision+code check.
- **Qwen critic** = `scripts/nim_critic.py` (`qwen/qwen4-35b-a3b`, thinks briefly with `reasoning_effort="low"` + ~60-word reasoning cap per visual batch / ~100-word final cap and live RPM-budget prompt). Audits **all** smoke sheets in vision batches of **at most 4 images per request** (NVIDIA NIM rejects 5+ images with HTTP 422), then runs a text-only synthesis against the owner reference floor. Uses the **same `NVIDIA_API_KEY` pool** as mini-workers, so keep draft passes at `0` NIM RPM (`audit_only=true` skips Qwen automatically unless `run_qwen=true`). Fail closed when Qwen actually runs: any batch defect blocks PASS, PASS evidence must come from batch-observed shots, WAITLISTED exits nonzero in CI (no API call spent).

## Worker-first rule (plan first, use when available, never stall)

Use the mini-worker to stay **fast** and keep your main context lean (crucial on 200k-context models!). Every agent and subagent (director, script-writer, mc-builder, mc-keyer, sound-designer, packager-qa, formula-analyst) should use the worker when it is **READY** (`python3 scripts/nim_worker.py --status`):

0. **Plan first (`projects/<slug>/PLAN.md`):** Before calling workers, write `PLAN.md` (from `templates/PLAN_TEMPLATE.md`) and pass `--plan projects/<slug>/PLAN.md`. That way you never waste time re-explaining the video from memory, and you never forget the worker after compaction.
1. **Batch related text/code work into 1 call:**
   - reading multiple files to find a fact, mismatch, or pattern;
   - reviewing a `git diff`, shot range, narration line, or gate/preflight failure;
   - drafting narration/shot/set/code edits, captions, shot cards, review draft prep, or checklists;
   - mechanical extraction/summarizing (may use `--profile fast`).
2. **Relaxed fallback (no lockout!):** If `nim_worker.py` exits **`4` (`NIM_WORKER_OFFLINE`)**, returns an auth error (`401`/`403` exit `1`), no key is set, or the key is cooling down (`429`/`5xx`), **do NOT stall or get locked on a rule — just do the task yourself and keep moving** (mention a `401`/`403` key issue once to the owner). Skip for 1-line lookups or vision frames (inspect smoke sheets yourself first!). The auto-surfaced skill lives at `skills/mini-worker/SKILL.md` (symlinked at `.claude/skills/mini-worker/SKILL.md` and `.opencode/skills/mini-worker/SKILL.md`).

## Critique vs Worker RPM Budget (Why Self-Critique Comes First!)
- `nim_critic.py` (Qwen) shares the **exact same `NVIDIA_API_KEY` / `NVIDIA_API_KEY_2`** pool as `nim_worker.py`!
- A typical ~40-sheet audit uses **11 vision batches + 1 final synthesis = 12 NIM calls** (more on thinking retries or 5xx outages).
- **Recommended RPM-safe workflow:**
  1. **Draft iteration (`0` NIM RPM):** Dispatch `render-chunked-tts.yml` with `engine=edge`, `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; passing `skip_qwen=true` explicitly also works), download `sheet*.png`, and run **agent self-critique** honestly against `standards/FINAL_QUALITY_ASSURANCE.md` (6-point scorecard + devil's advocate + real pixel observations per shot). This protects 100% of worker RPM!
  2. **Final check (optional, 1 pass max):** Run Qwen (`nim_critic.py`) **once** right before final render (`audit_only=false` default, or `qwen-critic.yml`) when RPM headroom is clear. If Qwen hits `CRITIC_OFFLINE` (exit `4`) or you intentionally keep RPM for workers (`skip_qwen=true`), document the honest `Offline Critic Self-Audit` in `review.md`.

## Session + key policy (2 keys, 30 RPM each)
- **Maximum 2 OpenCode sessions at once**, **1 worker stream per session** (2 worker streams total, serialized call per stream).
- Pin one key slot per session so sessions do not collide:
  - Session 1: `export NIM_WORKER_SLOT=1` (`NVIDIA_API_KEY`)
  - Session 2: `export NIM_WORKER_SLOT=2` (`NVIDIA_API_KEY_2`)
  - `nim_worker.py` reads `NIM_WORKER_SLOT` when `--slot` is omitted; an explicit `--slot 1|2` overrides it.
- **Subagents inherit the session slot** from `NIM_WORKER_SLOT` (export it once in the session shell). They are expected to use the worker serially on that slot — the shared limiter still enforces 8 RPM/key and 16 RPM total; never run parallel worker calls inside one session.
- Use separate worktrees/branches or disjoint projects/shot ranges so edits do not overwrite each other.

## Worker models
| Profile | Model | Use |
|---|---|---|
| `think` (default) | `nvidia/nemotron-3.5-lightning-30b-a3b` with thinking **enabled** (default `max_tokens=4096`) | Thinks before answering; use for normal scoped edits, reviews, and reasoning. A small real task took ~5s with ~550 reasoning tokens quality-checking a narration/visual mismatch. |
| `deep` (alias) | same thinking-enabled Lightning | Alias of `think` for explicit escalation. |
| `fast` (trivial only) | `nvidia/nemotron-3.5-bolt-e4b`, no reasoning trace (default `max_tokens=1024`) | ~0.7s trivial mechanical checks/formatting only. A fast reply can be a guess; do not use it for judgment or analysis. |

Every worker prompt says **THINK FIRST** (inspect task + context, verify claims, then answer concisely) and is injected with the live shared RPM budget (`nim_ratelimit.budget_line("worker", slot)`): hard 28 RPM/key, Qwen 25 RPM, worker 8 RPM/key + 16 RPM total, recent 60s call counts, and an explicit "every call spends scarce RPM; never guess or waste it" warning. If a thinking reply spends its token budget and returns empty/truncated content, the worker automatically retries once with thinking disabled (reported as `retried_without_thinking` with `--report`) instead of failing the task. Workers are text/code workers. Do not assign frame inspection to them; Qwen sees the smoke sheets.

## Shared RPM budget (`scripts/nim_ratelimit.py`)
- Hard per-key rolling window: **28 RPM** across Qwen + workers (deliberately safe under NIM's ~30–40 RPM limit).
- Qwen role cap: **25 RPM** (2.4s spacing, tracked per role — no longer double-counts worker calls across other keys!).
- Worker role cap: **8 RPM per key**, **16 RPM total**, 0.8s spacing (tracked per role — Qwen calls on slot 1 no longer starve workers on slot 2!).
- Quick 0-RPM check: `python3 scripts/nim_worker.py --status` or `python3 scripts/nim_ratelimit.py`.
- 429/WAITLISTED responses back off exponentially and write a shared per-key cooldown; never tight-retry (workers exit `4` `NIM_WORKER_OFFLINE` so you can finish the task yourself!).
- Both worker and Qwen prompts include the live RPM budget line (recent 60s call counts + caps + "think first / every call is expensive") so they do not gamble on guesses and burn RPM.
- Keys come from GitHub secrets or gitignored `.env`; key values are never printed, prompted, or written to limiter state.

## Commands
```bash
# Once per OpenCode session: pin the session's key slot (subagents inherit this)
export NIM_WORKER_SLOT=1   # session 2 uses NIM_WORKER_SLOT=2

# 0-RPM availability + per-slot remaining check (exit 0 READY, exit 4 OFFLINE/COOLING_DOWN)
python3 scripts/nim_worker.py --status

# Default worker (thinking-enabled Lightning), inherits NIM_WORKER_SLOT + attaches PLAN.md
python3 scripts/nim_worker.py --plan projects/<slug>/PLAN.md --task "Review shots 07-08 camera/blocking in the diff and return exact fixes."

# Attach scoped files as context (repeat --context; output stays clean on stdout)
python3 scripts/nim_worker.py \
  --plan projects/<slug>/PLAN.md \
  --context projects/<slug>/anim/build_autokey.py \
  --context projects/<slug>/narration.md \
  --task "Find narration<->visual mismatches in shots 10-20. Cite shot ids and exact replacements."

# Harder review with explicit think alias; require JSON output (default max_tokens 4096)
python3 scripts/nim_worker.py --slot 2 --profile think --json --plan projects/<slug>/PLAN.md --task "Review this static-gate failure and propose minimal fixes."

# Only for tiny mechanical tasks: fast Bolt (~0.7s, no thinking)
python3 scripts/nim_worker.py --profile fast --task "List the exact TODO lines in this context."

# Validate without spending RPM
python3 scripts/nim_worker.py --plan projects/<slug>/PLAN.md --dry-run --task "..."
```

## Production loop
0. **Plan-first + worker-first (every agent/subagent):** keep `projects/<slug>/PLAN.md` updated first, check `python3 scripts/nim_worker.py --status`, and when READY send scoped text/code batches to the mini-worker with `--plan projects/<slug>/PLAN.md` + relevant `--context` files. If exit `4` (`NIM_WORKER_OFFLINE` / `COOLING_DOWN`) or auth error (`401`/`403`), **don't stall — just do it yourself.**
1. **Director** writes the scoped task and attaches only the relevant files. Worker returns findings/patch suggestions. Director reads and verifies every response against the actual files/diff; never paste worker output blindly or act on unverified guesses.
2. **Director review gate before CI / Qwen:** the director — not the worker or Qwen — is accountable for everything pushed to CI. Before pushing/dispatching CI, the director must personally:
   - read **every worker response** and verify its claims against the actual files/diff; never paste worker output blindly or act on unverified guesses;
   - inspect the final `git diff` and check that every prior defect (shot ids + fixes) is actually addressed, with no unrelated or unverified edits;
   - inspect the latest available CI smoke sheets/artifact (or existing positive evidence) and never claim frames you have not seen; for a brand-new film, local static gates + CI smoke (`audit_only=true`) are the first visual check, and after any Qwen FAIL the director must read `out/qwen-critic/<slug>.json` + artifact sheets before re-dispatching;
   - run all allowed local static checks (fast models: re-run once after your final edit!) and confirm the per-shot `review.md` evidence is truthful:

     - `python3 scripts/preflight.py <slug> --strict`
     - `python3 scripts/test_direction.py`
     - `npm run typecheck` and `CHECK_SCOPE=<CompId> npm run check` (once staged in CI or if `mc-assets/` + `words.json` exist)
     - project geometry/head-box checks as needed (no local render/TTS/mix/smoke/stage).

3. **Director** applies all edits itself. Push `main` and dispatch `render-chunked-tts.yml` (`engine=edge`, `audit_only=true`) for a **0-NIM-RPM** smoke pass first.
4. CI runs **`edge-tts`** (default `en-US-GuyNeural`, `--rate=+10%`; `clone` opt-in), alignment, mix (cached across retries by content hash), stage, verify contract, and smoke audit. On `audit_only=true`, Qwen is skipped automatically (unless `run_qwen=true`) so you can run **agent self-critique** first with 0 NIM RPM spent.
5. On final render (`audit_only=false`), Qwen runs once unless `skip_qwen=true` (for owner-approved self-audit / RPM preservation or confirmed `CRITIC_OFFLINE` exit `4` with `## Offline Critic Self-Audit` filled in `review.md`). If Qwen returns FAIL (exit `1`), fix every blocking defect, re-run static gates, push, and dispatch again.

## Sending work to the Qwen critique model (optional final check)
Qwen (`qwen/qwen4-35b-a3b`) is an optional second-opinion vision+code critic sharing the same `NVIDIA_API_KEY` pool as mini-workers; draft critique is done by the agent itself first (`0` NIM RPM).
1. **Shipping path:** commit/push `main`, then dispatch `render-chunked-tts.yml` (`gh workflow run render-chunked-tts.yml --ref main -f slug=<slug> -f composition=<CompId> -f engine=edge`). CI builds fresh 2x2 smoke sheets, runs `ci_gate.py`, then `scripts/nim_critic.py` unless `skip_qwen=true`.
2. **Critique-only in CI:** `gh workflow run qwen-critic.yml --ref main -f slug=<slug> -f composition=<CompId>` renders fresh smoke sheets in Actions and uploads `out/qwen-critic/` + sheets as `qwen-critic-<slug>` artifacts; for projects with no committed `audio/words.json`, use `render-chunked-tts.yml` with `-f audit_only=true -f run_qwen=true` instead (plain `audit_only=true` skips Qwen to save worker RPM).
3. **What gets sent automatically:** narration, `anim/build_autokey.py`, `sets/build_sets.py`, `review.md`, compact `anim/autokey.json` camera specs, owner reference docs, and all smoke sheets in batches of ≤4 images/call (NIM rejects 5+ images with HTTP 422; 1600px JPEG sheets; brief low-effort thinking + live RPM-budget prompt, strict JSON). Batch max_tokens is 6144, final synthesis 8192.
4. **Local checks:** `python3 scripts/nim_critic.py <slug> --dry-run` (no API call) validates batching. Live local diagnosis is allowed only against CI-produced sheets via `--audit-dir <extracted>/out/smoke/<slug>`; never run local smoke/stage/render/TTS. Never hand-call NIM or send >4 images to bypass the script.
5. **After a verdict:** report lives at `out/qwen-critic/<slug>.json` (CI artifacts `audit-<CompId>` / `qwen-critic-<slug>`). Every batch visual defect blocks PASS; PASS evidence must cite shots observed in batch reports. `WAITLISTED` exits nonzero in render workflows without API spend — retry later. Fix all defects (including `[STORY]` below-reference failures); the **director must personally review every worker suggestion, the final diff, and any available artifact sheets**, rerun the director review gate + local static gates, push, and dispatch again.

## CI retry reuse (GitHub Actions only)
- **TTS raw clips**: cached by narration + TTS settings + ref/script hash; `tts.py --skip-existing` also checks `.tts-manifest.json` per-clip hashes, so only changed lines re-synthesize.
- **Alignment + timing**: cached by raw audio/narration/gap/script hash.
- **Sound mix**: `sound.py build --reuse` reuses `mix.mp3` only when `sound.lock.json` is fresh and clean.
- **Smoke audit**: cached by visual/project/source hash; cache restore touches files so freshness gates stay valid. Any visual change invalidates the cache.
- Failed Qwen/staging runs keep the caches, so the next dispatch skips repeated 20+ minute TTS/smoke work.

**Never render, synthesize TTS, mix, or run smoke/stage loops on the laptop.** Local work = text/code edits, static checks, git. All heavy work is GitHub Actions only.
