# Episode Plan — The Player Who Kept Feeding A Wolf That Never Left The Door

> **Keep this file open & updated.** It stops 200k-context amnesia, lets workers run in 1 call without re-explaining everything, and keeps fast models honest.
> Keep it short (under ~80 lines). Update **Resume State** whenever you finish a step.

## 1. Story Snapshot (fill this BEFORE coding!)
- **Slug / Topic:** `the-player-who-kept-feeding-a-wolf-that-never-left-the-door` / `server-lore`
- **One-line premise:** (concrete character + visible Minecraft obstacle — readable on mute!)
- **Frame-0 hook (0-3s):** (what a 9-year-old can draw with zero text)
- **Costly causal act:** (what the hero risks on screen)
- **Witness:** (who sees it on screen)
- **Setup -> Payoff (2+):**
  1. Early plant -> ending payoff
  2. Early plant -> ending payoff
- **Cast & scenes:** (unique skins; >=2 scenes/zones; switch scene/sky every 2-4 beats)

## 2. Worker Queue (Use When Available — Never Stall!)
First check (0 RPM): `export NIM_WORKER_SLOT=1` then `python3 scripts/nim_worker.py --status`
- If **READY**: batch related work into 1 scoped call using `--plan projects/the-player-who-kept-feeding-a-wolf-that-never-left-the-door/PLAN.md` so you don't re-explain the video.
- If **exit 4 (`NIM_WORKER_OFFLINE`) / COOLING_DOWN / no key / auth error (`401`/`403`)**: skip the worker for now and **just do the step yourself**. Never wait or get locked on a rule.

- [ ] **Plan/script check:** `python3 scripts/nim_worker.py --plan projects/the-player-who-kept-feeding-a-wolf-that-never-left-the-door/PLAN.md --context projects/the-player-who-kept-feeding-a-wolf-that-never-left-the-door/story.py --task "Score 0-6 vs docs/AUTONOMOUS-BASELINE-GUIDE.md and flag abstract/weak beats."`
- [ ] **Batch diff / gate triage:** attach changed files or preflight log with `--plan projects/the-player-who-kept-feeding-a-wolf-that-never-left-the-door/PLAN.md`
- [ ] **Review draft prep:** draft per-shot checklist notes from your real smoke-sheet observations (never invent unseen pixels!)

## 3. Fast-Model Double-Check Loop (Always Re-Run Once After Edits!)
Fast models (like Flash) and sub-35 AA models often miss one line on pass 1. Run, fix, **then re-run once more**:
- [ ] `npm run check:itt -- projects/the-player-who-kept-feeding-a-wolf-that-never-left-the-door/narration.md` *(for `in-this-town`)*
- [ ] `python3 scripts/beatkit.py check projects/the-player-who-kept-feeding-a-wolf-that-never-left-the-door/story.py` *(if using BeatKit)*
- [ ] `python3 scripts/preflight.py the-player-who-kept-feeding-a-wolf-that-never-left-the-door --strict`
- [ ] `python3 scripts/test_direction.py`
- [ ] `npm run typecheck`
- [ ] Re-run the checks above **once after your last edit** (confirm 0 unexpected FAILs!)

## 4. Critique Plan (Protect Worker RPM!)
Qwen (`nim_critic.py`) uses the **same `NVIDIA_API_KEY` pool** as `nim_worker.py` (28 RPM/key hard cap under ~30-40 RPM).
- [ ] **Draft smoke pass (0 NIM RPM):** dispatch `render-chunked-tts.yml` with `engine=edge`, `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; `skip_qwen=true` also works).
- [ ] **Agent self-critique first:** inspect **every** downloaded `sheet*.png` tile honestly and fill `review.md` (6-point scorecard + devil's advocate + real pixel observations per shot).
- [ ] **Optional final Qwen check:** run Qwen once right before final ship if RPM is free (`audit_only=false` default, or `qwen-critic.yml`). If Qwen returns exit 4 (`CRITIC_OFFLINE`), complete `## Offline Critic Self-Audit` in `review.md` and keep going.

## 5. Resume State (Update After Every Step!)
- **Last completed:** scaffolded `PLAN.md`
- **Next exact command:** edit `story.py` (or `narration.md` + builders), then run checks in §3
- **Open fixes / blockers:** none yet
