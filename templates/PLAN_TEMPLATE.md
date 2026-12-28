# Episode Plan — {{TITLE}}

> **Keep this file open & filled BEFORE coding.** `scripts/reference_gate.py` (inside `preflight.py`, `ship_check.py`, `ci_gate.py`) **blocks** unfilled placeholders, unverified reference citations, cloned plots/hooks/CTAs, thin `<26`-cue / `<240`-word `16+`-shot scripts, floating lanterns, 1-block "well" puddles, blocked/teleport handoffs, cross-shot item morphs (`gold_ingot -> golden_helmet` w/o furnace/craft), ore-to-ingot skips, vanishing threats, fake shade/sun steps, dead `raw.sunDisc` w/o `raw.cycle`, air-cell `raw.fires`, uniform 90f `"wide"` `shots.json` (`--strict`/CI/ship), and Level-0 prose.
> **FIRST COMMAND (45s, fits 200k ctx):** `python3 scripts/reference_gate.py --digest` (and open >= 2 real folders + [`docs/REFERENCE_BASELINE_CARD.md`](../../docs/REFERENCE_BASELINE_CARD.md)).

## 1. Story Snapshot (fill BEFORE coding!)
- **Slug / Topic:** `{{SLUG}}` / `{{TOPIC}}`
- **One-line premise:** (concrete character + visible Minecraft obstacle — readable on mute; original, NOT a reskin of a reference!)
- **3-Question Retention Gimmick (MANDATORY for `simulation` & viral hooks!):**
  - **Why are they fighting / acting?:** (visible trigger prop or rule in Shots 01–02)
  - **What is the goal?:** (visible prize/objective tracked on screen or in `sim_sidebar`)
  - **Why keep watching?:** (open escalation question / countdown / final winner paid off in the last 3 shots — NEVER clone the orchard apple-caper template!)
- **Frame-0 hook (0-3s):** (what a 9-year-old can draw with zero text; contrast/question/paradox in line 1!)
- **Costly causal act:** (what the hero risks on screen)
- **Witness:** (who sees it on screen)
- **Setup -> Payoff (2+):**
  1. Early plant -> ending payoff
  2. Early plant -> ending payoff
- **7-Beat Viral Script Chain (NEVER flat "and then" lists!):**
  - `[1] Rule hook + name (<=12w)` -> `[2] Specific numbers/stakes` -> `[3] SO/BUT/THEN causal pivots` -> `[4] 2-3 tiny quoted interrupts (2-5w)` -> `[5] Act light shift (day -> night/flashback -> day)` -> `[6] Exact-phrase power reversal` -> `[7] Visual callback/loop to Beat 1`
- **Cast & scenes (>= 2 DISTINCT base zones — `-day/-night/-dawn` reskins = 1 zone! Count honestly!):** (only real rigs from `src/minecraft/mobs/models.ts`; unique skins; <= 6 consecutive shots per set variant)

## 2. Reference Study Ledger (MANDATORY — verified against real files on disk!)
Run `python3 scripts/reference_gate.py --digest` and cite **>= 2 real folders** with a **real file name or measured metric** from inside each folder + how your ORIGINAL beat uses the craft (NEVER clone plot/title/hook/CTA!):
- [ ] `topics/in-this-town/reference/<folder-1>/` (`<real-file-in-folder>`): (name 2+ folders, cite real file/metric/rule from inside the folder, and state how your original beat uses it)
- [ ] `topics/in-this-town/reference/<folder-2>/` (`<real-file-in-folder>`): (second real folder + real file/metric/rule + original beat where it applies)

## 3. 6-Point Baseline Scorecard (>= 5/6 or rewrite yourself — MUST match actual files!)
- [ ] Frame-0 mute-readable concrete paradox (0/1): `(score 0/1)`
- [ ] Real vanilla Minecraft mechanic drives joke + climax (0/1): `(score 0/1)`
- [ ] 3 physical escalating tries (no talking-head filler) (0/1): `(score 0/1)`
- [ ] Bright opening + 1.5–3.5s beat pace + >= 2 distinct base zones (0/1): `(score 0/1)`
- [ ] Costly causal act + visible witness on screen (0/1): `(score 0/1)`
- [ ] Reframed callback + earned silence (`wait 0.7–2.0`) + 1.5–2.5s breathing end (0/1): `(score 0/1)`

## 4. 7-Step Key-Verb Action Plan (Level 3–4 Only — >= 3 shot-linked rows for 12+ cues!)
Decompose every key verb (`run`, `throw`, `handoff`, `hide`, `drop`, `smelt`, `mine`, `place`, `flip`) with shot numbers matching `build_autokey.py` (`MAKING_A_VIDEO_THAT_IS_NOT_BORING.md §4`):
- `(verb (NN): prev state -> stimulus -> anticipation -> motion -> contact on word -> consequence -> persistent state)`

## 5. Burst Allowlist (Consequence Only — MUST match EVERY `raw.bursts` shot in autokey.json!)
- `none` *(or list `- shot NN: <visible cause>` for every `raw.bursts` entry)*

## 6. Worker Queue (Use When Available — Never Stall!)
First check (0 RPM): `export NIM_WORKER_SLOT=1` then `python3 scripts/nim_worker.py --status`
- If **READY**: batch related work into 1 scoped call using `--plan projects/{{SLUG}}/PLAN.md`.
- If **exit 4 (`NIM_WORKER_OFFLINE`) / COOLING_DOWN / no key / auth error (`401`/`403`)**: skip the worker and **just do the step yourself**.

- [ ] **Plan/script check:** `python3 scripts/nim_worker.py --plan projects/{{SLUG}}/PLAN.md --context projects/{{SLUG}}/story.py --task "Score 0-6 vs docs/REFERENCE_BASELINE_CARD.md and flag Level 0-2 or unstageable beats."`
- [ ] **Batch diff / gate triage:** attach changed files or preflight log with `--plan projects/{{SLUG}}/PLAN.md`

## 7. Fast-Model Double-Check Loop (Always Re-Run Once After Final Edit!)
- [ ] `npm run check:itt -- projects/{{SLUG}}/narration.md` *(for `in-this-town`)*
- [ ] `python3 scripts/beatkit.py check projects/{{SLUG}}/story.py` *(if using BeatKit)*
- [ ] `python3 scripts/preflight.py {{SLUG}} --strict`
- [ ] `python3 scripts/test_direction.py`
- [ ] `npm run typecheck`

## 8. Critique Plan (Protect Worker RPM!)
Qwen (`nim_critic.py`) shares the **same `NVIDIA_API_KEY` pool** as `nim_worker.py` (28 RPM/key hard cap under ~30-40 RPM).
- [ ] **Draft smoke pass (0 NIM RPM):** dispatch `render-chunked-tts.yml` with `engine=edge`, `audit_only=true` (skips Qwen automatically unless `run_qwen=true`; `skip_qwen=true` also works).
- [ ] **Agent self-critique first:** inspect **every** downloaded `sheet*.png` tile honestly and fill `review.md` (phone test + per-shot observations).
- [ ] **Optional final Qwen check:** once before final ship if RPM is free (`CRITIC_OFFLINE` exit 4 -> complete `## Offline Critic Self-Audit`).

## 9. Resume State (Update After Every Step!)
- **Last completed:** scaffolded `PLAN.md`
- **Next exact command:** read `docs/REFERENCE_BASELINE_CARD.md`, fill §§1–5 above, then edit `story.py` / builders
- **Open fixes / blockers:** none yet
