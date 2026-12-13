# RULES

## Hard Engine & Story Limits (`safecraft.py`, `preflight.py`, `ship_check.py`)

1. **Ground & Collisions:** Feet sit solidly on terrain (`FLOAT` / `SUNK` / `CLIP` banned). Camera never enters solid voxels (`CAM_SOLID`) or live actor bodies.
2. **Natural Eyelines (Ban Both `BACK_TO_CAMERA` and `look: "cam"` Spam):** Characters must face the camera half-plane on frontal shots (`BACK_TO_CAMERA` fails preflight) AND look naturally at their scene partner (`"look": "other"`), active prop/sign (`"look": [x,y,z]`), or walking path. **NEVER force `"look": "cam"` across non-closeup shots** (`>50%` fails `--strict` as `look='cam' stalker spam`); reserve `"look": "cam"` strictly for fourth-wall explainers or quiet emotional `face_closeup`/`reaction_closeup`.
3. **Continuous Cast & Motion:** Never disappear/pop characters (`CAST_POP`) or teleport `> 1.0m` inside the same scene without `cut=True`. Chain movement via `"at": "prev"` and `walk: {"via": ["prev", target]}`.
4. **Zero Frozen Mannequins:** Every shot with figures must include acting (`acts`), locomotion (`walk`/`keys`), or interactive world/UI FX.
5. **Only Players Crouch:** Never apply `crouch` or `crouchRun` to non-player mobs (`villager`, `iron_golem`, `zombie`, `piglin`, `cat`, `creeper`). Use `reach`, `headDrop`, `nod`, `present`, or `sit`.
6. **Show, Don't Tell (`100/100` Narration-to-Video Match):** Every spoke object, action, or state change (`sun`, `cat`, `water`, `emerald`, `sign`, `door`, `chest`) MUST be visible on screen when spoken (ban `"believe me bro"` off-screen claims). Hide Piglin default swords with `"unarmed": True` when unarmed; include `raw.sunDisc` in sun stories.
7. **Calm Purposeful Camera (`2–4s` Rhythm):** Frame named places/objects directly (`subject={"at": ...}` or `wide` for multi-object lists — never jump frantically between 4 small items). Keep camera rock-steady (`roll=0`) in `explainer` & `server-lore`; avoid dizzy `60°+` orbits or unmotivated `dutch` rolls in `in-this-town`.
8. **Hook First & Plain Human Prose:** Drop straight into visual conflict in `0–3s`; zero documentary openers (`"Today we"`, `"Have you ever"`), zero `"nobody knew"` filler, zero wise-old-man AI clichés.
9. **Distinct Zones:** Move beats across distinct town areas (`2–3` beats max per spot depending on the scene) — never trap a film in one repetitive corner.
10. **Mandatory Full-Shot Visual Audit Before Shipping:** Run `npm run smoke -- <slug>` after `npm run stage -- <slug>`, inspect **every** `out/smoke/<slug>/sheet*.png` against its printed `narration.md` text, fix every flaw, and pass `python3 scripts/ship_check.py <slug>`.
11. **Technical & Audio Hygiene:** `<= 178.0s` runtime, `-14 LUFS`, `in_this_town_sad.m4a` ALWAYS `"loop": false`, silent `wait 1.5s` gaps for reveals (never abrupt `"Wait."` TTS spikes), no unrequested `"Like and subscribe"` clutter over emotional endings, `SAFE_BLOCKS` only, Mojang textures gitignored.
