---
name: minecraft-story
description: Build, visually self-audit, and ship vertical 9:16 Minecraft shorts under projects/<slug>/ without babysitting.
---

# `minecraft-story` — Studio Workflow

Every decision obeys [`RULES.md`](RULES.md) first, then the active topic guide (`topics/<topic>/README.md`), [`CINEMATOGRAPHY.md`](CINEMATOGRAPHY.md), and [`ENGINE_API.md`](ENGINE_API.md).

## Reference Quality Bar (2026-12-17 — read before any story/keying)

Two new owner references set the floor: `topics/in-this-town/WHY-IT-WORKED.md` (rule + personal stake in first 4s, physical scale, wound→mirror, ticking-clock escalation, hard choice ending) and `topics/server-lore/` (`He Kept Digging STRAIGHT DOWN..`: third-person hook with goal, one repeated visual gag montage, ritual phone calls, unbreakable dead-end, parent reversal, warm payoff). Study the structure, never copy the plot.

- **Hook in first 4s:** weird rule/forbidden action AND personal stakes/goal, shown on Frame 0. No logo/establishing pan/background lecture.
- **Zero narration-video mismatch:** every noun/verb at `@word` is physically on screen AT or BEFORE it is spoken (object, place, body action, held prop, FX). If the frame does not show it, rewrite/restage — never render "believe me bro".
- **No stiff scenes:** every beat has body acting (walk, run, climb, reach, pick up, open, hand off, throw, sit, look-at) and/or camera movement. No frozen mannequins, no standing in one plaza reciting lore. Repeated beats (server-lore montage) must vary depth/lighting/blocking each time.
- **Show emotion vanilla-style:** faces are vanilla Minecraft skins — NEVER painted cartoon eye/mouth overlays. Act with head turns, posture, hands, props, particles, weather/lighting, camera distance, cuts and pauses. Keep `expr` acts for gates if needed, but the mute picture must read.
- **Payoff = earned reversal/setup-payoff:** dead ends and rituals planted earlier must visibly pay off; end on the relationship/choice, then one story-locked CTA in the final beat only.

## Gates (storyboard pipeline) & Single-Pass Pipeline

If the user runs the storyboard agents (`mc-builder`, `mc-keyer`, `sound-designer`), the two approval gates remain
**GATE STORYBOARD** (blocking + cards approved before keying) and **GATE DRAFT** (keyed draft verified before final
render). The single-pass pipeline below is the fast path; both obey the same Reference Quality Bar and RULES.md.

## ⚡ Mini-worker first (all agents)
Before scanning multiple files, reviewing a diff/shot range, drafting edits, or diagnosing a gate failure, delegate the scoped text/code task to the session mini-worker and verify its reply against the files:
`python3 scripts/nim_worker.py --context <file> --task "..."`
`NIM_WORKER_SLOT` (1 or 2) is inherited from the session; never call NIM directly, print keys, or use the worker for vision frames. Skip only a 1-line lookup and say why in your report.

## Single-Pass Zero-Babysitting Pipeline

1. **Worker-first:** then **Read Topic Benchmark & Template First** (`in-this-town` / `explainer` / `server-lore`). Never improvise topic structure from memory.
2. **Scaffold:** `npm run new -- "<Title>" --topic <topic>`
3. **Narration + Sound -> Audio:**
   - Write conversational Grade 3–5 `narration.md` (`[01] ...`, concrete nouns/actions, zero documentary openers or `"nobody knew"` filler).
   - `nice -n 15 npm run tts -- <slug> && nice -n 15 npm run narration -- build <slug> --require-alignment`
   - `nice -n 15 npm run sound -- build <slug>` (`in_this_town_sad.m4a` MUST have `"loop": false`).
4. **Sets & Choreography (`templates/*_template.py` + `scripts/safecraft.py`):**
   - Frame size, subject focus (`subject={"at": ...}` / `two:a,b` / `wide`), and eyelines match spoken nouns/verbs on every cue.
   - **Natural Eyelines:** Look at partners (`"look": "girl"`), interactive props (`"look": [x,y,z]`), or travel heading. Do **NOT** force `"look": "cam"` across walking, two-shot, or dialogue scenes (`preflight --strict` rejects >50% `look: "cam"` stalker spam!). Also avoid `BACK_TO_CAMERA`.
   - **Purposeful 2–4s Pacing:** Keep shots readable (`2.0–3.8s`), split >4.0s cues via `sub_shots`, keep camera level (`roll=0`) on `explainer` & `server-lore`, and only use gentle purposeful moves (`three_quarter`, `over_shoulder`, `hero`, `low_angle`, `high_angle`, `reaction_closeup`, `wide`) on `in-this-town`.
   - Use `"cat"` for cats, `"unarmed": True` in `figs` to hide forced default Piglin swords, `"tag": "Name"` for floating nametags, and `raw.sunDisc` for sunlight stories.
5. **Stage & Full-Shot Visual Audit Loop (`npm run smoke`):**
   - `nice -n 15 npm run stage -- <slug>` (`0 FAIL` in `preflight.py --strict` and `mcq.py gate`).
   - `nice -n 15 ionice -c3 npm run smoke -- <slug>` -> renders **every shot** with its exact `narration.md` caption printed above it onto `out/smoke/<slug>/sheet.png`, `sheet_2.png`, ...
   - **Inspect EVERY `sheet*.png` with `read_file`** — never skip this step, never ship stale sheets, never ask the user whether it looks good! Fix every missing prop, bad eyeline, tiny item, or wrong framing and re-audit until **100/100**.
6. **Thumbnail, Ship Gate & Cloud Render:**
   - `scripts/thumbnail.py --comp <CompId> ...` -> `python3 scripts/ship_check.py <slug>` (`0 FAIL`).
   - Push to `main` -> `gh workflow run render.yml --ref main -f composition=<CompId> -f scale=1` -> inspect finished artifact frames.
