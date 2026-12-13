---
name: minecraft-story
description: Build, visually self-audit, and ship vertical 9:16 Minecraft shorts under projects/<slug>/ without babysitting.
---

# `minecraft-story` — Studio Workflow

Every decision obeys [`RULES.md`](RULES.md) first, then the active topic guide (`topics/<topic>/README.md`), [`CINEMATOGRAPHY.md`](CINEMATOGRAPHY.md), and [`ENGINE_API.md`](ENGINE_API.md).

## Single-Pass Zero-Babysitting Pipeline

1. **Read Topic Benchmark & Template First** (`in-this-town` / `explainer` / `server-lore`). Never improvise topic structure from memory.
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
