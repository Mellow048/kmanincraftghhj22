---
name: mini-worker
description: Fast optional-fallback helper for scoped text/code work using `scripts/nim_worker.py` (NVIDIA NIM). Write `projects/<slug>/PLAN.md` FIRST, attach it via `--plan`, and batch related tasks into 1 call. If exit 4 (`NIM_WORKER_OFFLINE`) / no key / cooldown, never stall — just do it yourself.
---

# Mini-worker — Plan First, Use When Available, Never Stall

The mini-worker (`scripts/nim_worker.py`) makes video building **fast** and saves your main context window (especially on 200k-context models!). It is a stateless, secret-free text/code helper — you still own judgment, edits, visual inspection, and checks.

## Step 0: Plan First (stops amnesia & wasted RPM!)

Before calling a worker, write/update `projects/<slug>/PLAN.md` (copy from `templates/PLAN_TEMPLATE.md`). Then pass `--plan projects/<slug>/PLAN.md` on every call so the worker immediately knows your story goal, cast, scenes, and constraints — **zero re-explaining from memory**.

## Check availability first (0 RPM, instant)

```bash
export NIM_WORKER_SLOT=1   # session 1 (slot 1 = NVIDIA_API_KEY); session 2 uses 2
python3 scripts/nim_worker.py --status
```

- **Exit `0` (`READY`):** use the worker! (`--status` checks your pinned slot's `8` worker RPM cap, `28` hard cap, and cooldowns — 0 API calls.)
- **Exit `4` (`OFFLINE` or `COOLING_DOWN`), or auth error (`401`/`403` exit `1`):** **do NOT stall or get locked on a rule — just do the task yourself and keep going** (tell the owner once if a key returned `401`/`403`).

## When to call it (batch related work into 1 call!)

Use `scripts/nim_worker.py --plan projects/<slug>/PLAN.md` before doing heavy text/code work by hand:

- reading multiple files to find a fact, mismatch, or pattern;
- reviewing a `git diff`, a shot range, a narration line, or a gate/preflight failure;
- drafting exact edits, JSON snippets, captions, shot cards, review draft prep, or checklists;
- mechanical extraction/summarizing (trivial tasks may use `--profile fast`).

Skip for a 1-line lookup, vision frames (you inspect smoke sheets directly!), or whenever the worker returns exit `4`.

## Slot + RPM rules (simple & safe)

- One worker stream per session; max two sessions total (`NIM_WORKER_SLOT=1` or `2`; subagents inherit it automatically).
- Shared limiter (`scripts/nim_ratelimit.py`) enforces **28 RPM/key hard ceiling** (safe under NIM's ~30–40 RPM limit), with **8 RPM/key worker cap (16 total)** and **25 RPM Qwen cap** tracked per role so one role no longer starves the other across keys.
- Never print keys, never call NIM directly, never tight-retry a `429`.

## Copy-paste commands

```bash
# Standard scoped call (default = thinking-enabled Lightning 30B, inherits NIM_WORKER_SLOT)
python3 scripts/nim_worker.py \
  --plan projects/<slug>/PLAN.md \
  --context projects/<slug>/narration.md \
  --context projects/<slug>/anim/build_autokey.py \
  --task "Find narration<->visual mismatches in shots 10-20. Cite shot ids and exact replacements."

# Require JSON back
python3 scripts/nim_worker.py --plan projects/<slug>/PLAN.md --json --task "Return {issues:[{shot,problem,fix}]} for this preflight log: ..."

# Trivial mechanical extraction only (Bolt, ~0.7s)
python3 scripts/nim_worker.py --profile fast --task "List the TODO lines in the attached context."

# Validate request locally without spending RPM
python3 scripts/nim_worker.py --plan projects/<slug>/PLAN.md --dry-run --task "..."
```

## Quick review gate (relax & verify)

Read the worker response and verify its claims against the real files/diff before applying (never paste blindly). If Lightning hits empty/truncated reasoning, it automatically retries once with thinking disabled (`--report` shows `retried_without_thinking`). Note: **agent self-critique is default for smoke sheets (0 NIM RPM)**; Qwen (`nim_critic.py`) shares the same key pool and is best saved for one optional pre-final pass.
