# RULES

## Hard Engine & Story Limits (`preflight.py` & `ShotBuilder` enforced)

1. **Ground & Collisions:** Feet sit cleanly on solid blocks (`FLOAT` / `SUNK` / `CLIP` banned). Camera never enters solid voxels (`CAM_SOLID`) or live actor bodies.
2. **9:16 Safe Zone & Eyelines:** Keep lead subjects cleanly framed (`HEAD_CUT` / `SAFE_ZONE`). On zoomed solo `9:16` shots, keep `"look": "cam"` (never twist solo faces sideways off-screen); use `two_shot` / `over_shoulder` when framing two actors looking at each other.
3. **Continuous Cast & Motion:** Never disappear/pop characters (`CAST_POP`) or teleport `> 1.0m` without `cut=True`. Chain movement cleanly with `"at": "prev"` and `walk: {"via": ["prev", target]}`.
4. **Zero Frozen Mannequins:** Every shot must have real acting (`acts`), character movement (`walk`/`keys`), or interactive world/UI FX.
5. **Only Players Crouch:** Never apply `crouch` or `crouchRun` to Iron Golems, Villagers, Zombies, or other non-player mobs. Use `reach`, `headDrop`, `nod`, or `present`.
6. **Show, Don't Tell ("Zero Believe Me Bro"):** Every item pickup, handoff, gear equip, door/chest open, or movement spoken in narration must visibly animate on screen at `@word` (use `ShotBuilder` `actions=[...]`).
7. **3–4 Second Visual Ceiling:** Keep visual setups changing every `1.5–3.8s` (split long lines or use `sub_shots=[...]`).
8. **Hook First & No Documentary Lecturing:** Drop straight into the conflict/paradox in `0–3s`; never open with `"Today we"`, `"In this video"`, or `"Have you ever wondered"`, and never pad with `"nobody knew"` or essay transitions.
9. **Distinct Locations (`SCENE_REUSE`):** Spread beats across distinct town districts or isolated sets (`2–3` beats max per spot depending on the scene).
10. **Audio & Framing Discipline:** `<= 178.0s` total Shorts duration, `-14 LUFS`, `in_this_town_sad.m4a` ALWAYS `"loop": false`, `lens`/DoF off, and no unrequested `"like and subscribe"` endings.
11. **Technical Guardrails:** `ShotBuilder.floor_crack(...)` (`blockfx` + `outlines`) for ground fissures (`cracks` is wall-only); `SAFE_BLOCKS` only (no multipart `iron_bars`/`oak_fence`/`bell`); never use `rise` to stand a grounded mob up; never edit `src/` from a project script; Mojang textures stay gitignored.
