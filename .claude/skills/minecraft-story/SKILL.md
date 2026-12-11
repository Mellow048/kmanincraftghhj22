---
name: minecraft-story
description: Create vertical 1080x1920 Minecraft Shorts rendered in Remotion + three.js using the Stage + ShotBuilder pipeline (in-this-town, explainer, server-lore).
---

# Minecraft Story — Unified Execution Workflow

> **Canonical Source of Truth:** Read [`../../AGENTS.md`](../../AGENTS.md) and [`../../README.md`](../../README.md) first, plus [`ENGINE_API.md`](ENGINE_API.md) for `direction.json` fields and acts.

## Pipeline (`new_short.py` -> `Stage` & `ShotBuilder` -> `preflight` -> `stage` -> `smoke` -> `ship`)

1. **Scaffold (`npm run new -- "Your Title" --topic in-this-town|explainer|server-lore`):**
   Creates `projects/<slug>/` (`narration.md`, `sound.json`, `sets/build_sets.py`, `anim/build_autokey.py`, `anim/project.json` with `"frameworkVersion": 2`) and registers `<Composition />` in `src/Root.tsx`.
2. **Write Script (`narration.md`):**
   - **Throw main idea first (0–3s hook):** No `"Today we"`, `"In this video"`, `"Have you ever wondered"`, or `"nobody knew"` filler.
   - **Real story, zero documentary lecturing:** Desire -> obstacle -> turn -> consequence (`Action -> Reaction -> Consequence`).
   - **3–4 second visual beat ceiling:** Keep each spoken cue `1.5–3.8s` (`6–14` words), OR split longer lines visually with `sub_shots=[...]` in `ShotBuilder`.
   - **No "Believe me bro":** Every named pickup, handoff, equip, door/chest opening, or walk must animate on screen.
3. **Build Worlds (`sets/build_sets.py` using `Stage`):**
   Keep `+Z` open for the camera (`buildings z <= 3`, `paths z = 4..7`), use `SAFE_BLOCKS`, and stage distinct locations (`12–16m` apart or isolated `.voxel.json` scenes) so you never camp in one plaza corner (`SCENE_REUSE`).
4. **Choreograph Shots (`anim/build_autokey.py` using `ShotBuilder`):**
   - **Focus on named places & objects (`subject={"at": ...}` / `sub_shots`):** When narration names a place or object (*golem*, *trees*, *forest*, *chest*, *bridge*), focus the camera on **that place or object**, NOT locked on a person. When many objects are named together (*fish, coconut, house*), do **NOT** jump the camera frantically — use a **wide / group shot** (`wide`, `subject={"targets": [...]}`) showing every single object together at once (especially when small), choosing what reads best for the scene.
   - Use `actions=[{"do": "pickup"|"handoff"|"equip"|"open_chest"|"open_door", ...}]` to auto-compile `reach`/`present` + flying `items` + `held`/`armor`/`chests`/`doors` (never use `carry` without `baby`, use `hold`).
   - Use `"at": "prev"` / `walk: {"via": ["prev", target]}` for continuous A-to-B motion (zero teleports, zero `CAST_POP`, zero frozen mannequin shots).
   - Keep `"look": "cam"` on tight solo `9:16` shots (auto-defaulted by `ShotBuilder`); frame both actors (`two_shot` / `over_shoulder`) whenever characters look at each other.
   - Only `player` mobs may `crouch`/`crouchRun`.
5. **Audio & Alignment:**
   - `npm run tts -- <slug> && npm run narration -- build <slug> --require-alignment`
   - `npm run sound -- build <slug>` (for `in-this-town` sad/mercy beats, use `assets/music/in_this_town_sad.m4a` with `"loop": false`).
6. **Stage, Validate & 100/100 Frame Qualification BEFORE Rendering:**
   - `npm run stage -- <CompId>` (rebuilds stale `.py`, runs `preflight.py` strict & `gate.py`).
   - `npm run smoke -- <CompId>` -> inspect `out/smoke/<slug>/sheet.png` **every frame against `narration.md`**.
   - **100/100 Qualification Gate:** Narration-to-video mismatches are banned. If every frame does not qualify **100/100**, **DO NOT render** — fix and re-verify first!
   - `npm run thumb -- --comp <CompId>` -> `npm run ship -- <CompId>`.
