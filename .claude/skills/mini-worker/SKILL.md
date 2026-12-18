---
name: mini-worker
description: Use BEFORE scanning many files, reviewing a diff, drafting narration/shot/set edits, diagnosing gate errors, or writing checklists/review evidence — delegates the scoped text/code task to the fast NIM mini-worker (`scripts/nim_worker.py`) on this session's pinned key slot so the primary agent stays fast. Never for vision frames, API keys, or the final Qwen PASS gate.
---

# Mini-worker — default fast path for every agent

Agents in this repo were doing slow work by hand: reading the same files, drafting exact patches, and parsing gate output themselves. **Use the mini-worker first for scoped text/code work.** It is a stateless, secret-free helper; the director still owns judgment, edits, and every gate.

## When to call it (default — don't skip silently)

Call `scripts/nim_worker.py` before doing any of these yourself:

- reading more than one file to find a fact, mismatch, or pattern;
- reviewing a `git diff`, a shot range, a narration line, or a gate/preflight failure;
- drafting exact edits, JSON snippets, captions, shot cards, review evidence, or checklists;
- mechanical extraction/summarizing (trivial tasks may use `--profile fast`).

Skip only for a 1-line lookup or when the task needs vision frames (Qwen sees smoke sheets; the worker does not). If you skip, say why in your report.

## Slot + stream rules

- One worker stream per OpenCode session; max two sessions total.
- Session 1 pins `NIM_WORKER_SLOT=1`, session 2 pins `NIM_WORKER_SLOT=2`. Export it once at session start; every subagent inherits it automatically:
  ```bash
  export NIM_WORKER_SLOT=1   # session 1 (slot 1 = NVIDIA_API_KEY); session 2 uses 2
  ```
- Explicit `--slot 1|2` overrides the env var. Never call NIM directly, never print keys, never run parallel worker calls in one session (the shared limiter enforces 8 RPM/key + 16 RPM total; Qwen 25 RPM inside a 28 RPM/key hard cap).
- Workers are text/code only: no frame inspection, no render/TTS/mix/smoke/stage, no gate bypasses.

## Commands

```bash
# Standard scoped call (inherits NIM_WORKER_SLOT; default = thinking-enabled Lightning 30B)
python3 scripts/nim_worker.py \
  --context projects/<slug>/narration.md \
  --context projects/<slug>/anim/build_autokey.py \
  --task "Find narration<->visual mismatches in shots 10-20. Cite shot ids and exact replacements."

# Require JSON back
python3 scripts/nim_worker.py --json --task "Return {issues:[{shot,problem,fix}]} for this gate log: ..."

# Trivial mechanical extraction only (Bolt, ~0.7s)
python3 scripts/nim_worker.py --profile fast --task "List the TODO lines in the attached context."

# Validate request locally without spending RPM
python3 scripts/nim_worker.py --dry-run --task "..."
```

Attach only the relevant files with repeated `--context` and keep `--task` scoped. Prompts already say THINK FIRST and include the live shared RPM budget (`nim_ratelimit.budget_line()`).

## Review gate (mandatory)

Read the worker response and verify every claim against the actual files/diff before applying it. Never paste worker output blindly. If Lightning spends its token budget thinking and returns empty/truncated content, the worker retries once with thinking disabled automatically (`--report` shows `retried_without_thinking`). After a real call, note the worker profile + what you accepted or rejected in your report/state. Qwen remains the final fail-closed pre-render gate.
