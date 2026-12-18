# Director + Fast Mini-Worker Workflow (2-session safe)

**Roles**
- **Director** = the primary OpenCode session model (DeepSeek). Owns all final edits, judgment, local static gates, pushes, and CI dispatch.
- **Mini-worker** = `scripts/nim_worker.py` on NVIDIA NIM. Scoped fast text/code helper only; returns findings, exact replacements, or diffs. It does not edit shared files directly and is **not** a vision reviewer — Qwen remains the final vision+code gate.
- **Qwen critic** = `scripts/nim_critic.py` (`qwen/qwen4-35b-a3b`, thinks briefly with `reasoning_effort="low"` + ~60-word reasoning cap per visual batch / ~100-word final cap and live RPM-budget prompt). Audits **all** smoke sheets in vision batches of **at most 4 images per request** (NVIDIA NIM rejects 5+ images with HTTP 422), then runs a text-only synthesis against the owner reference floor. Runs only after the director is confident local gates/story are clean. Fail closed: any batch defect blocks PASS, PASS evidence must come from batch-observed shots, WAITLISTED exits nonzero in CI (no API call spent) and is retried later.

## Worker-first rule (all agents — speed default)

Agents were slow because they skipped the mini-worker and scanned/parsed/drafted by hand. The mini-worker is the **default first step**, not an optional last-minute check. Every agent and subagent (director, script-writer, mc-builder, mc-keyer, sound-designer, packager-qa, formula-analyst) MUST call the worker before doing any of these itself:

- reading multiple files to find a fact, mismatch, or pattern;
- reviewing a `git diff`, shot range, narration line, or gate/preflight failure;
- drafting narration/shot/set/code edits, captions, shot cards, review evidence, or checklists;
- mechanical extraction/summarizing (may use `--profile fast`).

Skip only a 1-line lookup or vision-frame work (Qwen sees smoke sheets; the worker does not). If you skip, state why in your report. The auto-surfaced skill lives at `skills/mini-worker/SKILL.md` (mirrored in `.claude/skills/mini-worker/SKILL.md` and `.opencode/skills/mini-worker/SKILL.md`).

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
- Hard per-key rolling window: **28 RPM** across Qwen + workers (2-call safety margin under NIM's ~30 RPM).
- Qwen role cap: **25 RPM** (2.4s spacing).
- Worker role cap: **8 RPM per key**, **16 RPM total**, 0.8s spacing, default thinking-enabled Lightning.
- 429/WAITLISTED responses back off exponentially and write a shared per-key cooldown; never tight-retry.
- Both worker and Qwen prompts include the live RPM budget line (recent 60s call counts + caps + "think first / every call is expensive") so they do not gamble on guesses and burn RPM.
- Keys come from GitHub secrets or gitignored `.env`; key values are never printed, prompted, or written to limiter state.

## Commands
```bash
# Once per OpenCode session: pin the session's key slot (subagents inherit this)
export NIM_WORKER_SLOT=1   # session 2 uses NIM_WORKER_SLOT=2

# Default worker (thinking-enabled Lightning), inherits NIM_WORKER_SLOT
python3 scripts/nim_worker.py --task "Review shots 07-08 camera/blocking in the diff and return exact fixes."

# Attach scoped files as context (repeat --context; output stays clean on stdout)
python3 scripts/nim_worker.py \
  --context projects/<slug>/anim/build_autokey.py \
  --context projects/<slug>/narration.md \
  --task "Find narration<->visual mismatches in shots 10-20. Cite shot ids and exact replacements."

# Harder review with explicit think alias; require JSON output (default max_tokens 4096)
python3 scripts/nim_worker.py --slot 2 --profile think --json --task "Review this static-gate failure and propose minimal fixes."

# Only for tiny mechanical tasks: fast Bolt (~0.7s, no thinking)
python3 scripts/nim_worker.py --profile fast --task "List the exact TODO lines in this context."

# Validate without spending RPM
python3 scripts/nim_worker.py --dry-run --task "..."
```

## Production loop
0. **Worker-first (every agent/subagent):** as soon as a task is scoped, send it to the mini-worker with the relevant `--context` files instead of reading/drafting by hand. Do this throughout the build loop — scouting, drafting, diff review, gate-error diagnosis — not only before CI.
1. **Director** writes the scoped task and attaches only the relevant files. Worker returns findings/patch suggestions. Director reads and verifies every response against the actual files/diff; never paste worker output blindly or act on unverified guesses.
2. **Director review gate before Qwen (mandatory):** the director — not the worker or Qwen — is accountable for everything handed to Qwen. Before pushing/dispatching CI, the director must personally:
   - read **every worker response** and verify its claims against the actual files/diff; never paste worker output blindly or act on unverified guesses;
   - inspect the final `git diff` and check that every prior Qwen defect (shot ids + fixes) is actually addressed, with no unrelated or unverified edits;
   - inspect the latest available CI smoke sheets/artifact (or existing positive evidence) and never claim frames you have not seen; for a brand-new film, local static gates + CI smoke/`ci_gate.py` are the pre-Qwen check, and after any Qwen FAIL the director must read `out/qwen-critic/<slug>.json` + artifact sheets before re-dispatching;
   - run all allowed local static checks and confirm the per-shot `review.md` evidence is truthful:

     - `python3 scripts/preflight.py <slug> --strict`
     - `python3 scripts/test_direction.py`
     - `npm run typecheck` and `CHECK_SCOPE=<CompId> npm run check`
     - project geometry/head-box checks as needed (no local render/TTS/mix/smoke/stage).

3. **Director** applies all edits itself. If local gates are clean and the director has genuinely reviewed the work and is confident the story/frames are strong, **director pushes `main` and dispatches GitHub Actions**. Do not call Qwen early or delegate judgment to a worker.
4. CI runs cloned TTS/alignment/mix (cached across retries by content hash), stage, verify contract, smoke audit + `ci_gate.py`, then **Qwen**. Only Qwen PASS proceeds to commit/chunk render/publish.
5. If Qwen returns FAIL, feed its blocking defects back to the director + one worker, fix, re-run the director review gate + local gates, push, and dispatch again. Never bypass Qwen or render without PASS.

## Sending work to the Qwen critique model (all agents)
Qwen (`qwen/qwen4-35b-a3b`) is the only pre-render critique model; mini-workers are scoped text/code helpers and do not see frames.
1. **Shipping path:** commit/push `main`, then dispatch `render-chunked-tts.yml` (`gh workflow run render-chunked-tts.yml --ref main -f slug=<slug> -f composition=<CompId>`). CI builds fresh 2x2 smoke sheets, runs `ci_gate.py`, then `scripts/nim_critic.py`; only a real Qwen PASS allows commit/render/publish.
2. **Critique-only in CI:** `gh workflow run qwen-critic.yml --ref main -f slug=<slug> -f composition=<CompId>` renders fresh smoke sheets in Actions and uploads `out/qwen-critic/` + sheets as `qwen-critic-<slug>` artifacts; for projects with no committed `audio/words.json`, use `render-chunked-tts.yml` with `audit_only=true` instead (it runs TTS/alignment/mix/stage/smoke/Qwen and skips render/commit).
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
