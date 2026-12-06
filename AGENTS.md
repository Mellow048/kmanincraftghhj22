# AGENTS.md — Kmanincraft Execution Sheet

**Context discipline:** Do NOT read every markdown file upfront. Read this sheet + `topics/<topic>/` + use the **[Symptom & Task Router in README.md](README.md)** whenever a specific issue comes up.

## 1. Non-Negotiable Pipeline (All Channels)

1. **Bootstrap once**: `npm run setup:assets` (auto-runs inside `stage_composition.py` if missing).
2. **Cinematography Pass BEFORE Code**: Check [docs/retention/CAMERA-MAP.md](docs/retention/CAMERA-MAP.md), write a Shot Card per scene (`Purpose`, `Size+Preset`, `Angle`, `Continuity`), self-grade on **Variety 25% / Storytelling 25% / Execution 20% / Continuity 15% / Composition 15%**. **Always decide framing from the scene ("it depends on the scene")** — never copy rigid mechanical templates, never force tightly-zoomed `9:16` solo characters to stare sideways off-screen (`look` off-axis into empty air), and stage isolated `.voxel.json` locations when distinct places need separation.
3. **Scaffold via Python builders**: `npm run new -- "Your Title" --topic in-this-town|explainer|server-lore`. Prefer editing `sets/build_sets.py` (`Stage`) and `anim/build_autokey.py` (`ShotBuilder` from [scripts/safecraft.py](scripts/safecraft.py)) — they enforce anti-repetition (`>=3` identical presets blocked), open 3D OTS/Low/High/Dutch angles (`cam_director.py`), non-clipping bench seats, `wide/itt_girl` skins, backwards-arm checks, and persistent cast warnings.
3. **Narration + Forced Word Alignment**: Edit `projects/<slug>/narration.md`, run `npm run tts -- <slug>` and `npm run narration -- build <slug> --require-alignment`. Keep total audio `< 178.0s` and gaps capped `<= 0.43s`.
4. **Mix Audio**: Edit `projects/<slug>/sound.json` (`<= -14 LUFS`, valid `@sfx`/`@bed`/`@mood` names, `"loop": false` mandatory for `in_this_town_sad.m4a`), then run `npm run sound -- build <slug>`.
5. **Stage + Preflight + Gate**: Run `npm run stage -- <CompId>` (auto-rebuilds modified `build_sets.py`/`build_autokey.py`, runs `<0.5s` `scripts/preflight.py`, stages voxels, builds `direction.json`, and runs `gate.py`). Require `0 FAIL` in `gate.py`.
6. **Visual Smoke Contact Sheet**: Run `npm run smoke -- <CompId>` to render a fast single-bundle 6–8 frame PNG sheet (`out/smoke/<slug>/sheet.png`) covering Frame 0, key FX beats, and ending. Inspect it visually with `read_file` before dispatching a full cloud render!
7. **Deliver Video AND `1080x1920` Thumbnail**: Render full video only on GitHub Actions (`.github/workflows/render.yml` or `render-with-tts.yml`, or splice patches with `scripts/patch_glue.py`). Build `thumbnails/thumb_<slug>.png` with `npm run thumb` (`scripts/thumbnail.py`, NEVER AI image generation) and inspect it. Run `npm run ship -- <CompId>` as final gate.

## 2. Hard Visual-Narration & Engine Rules

- **Every Shot Delivers Value + Minecraft UI ("Pass the Mute Test")**: Never cut back and forth from Guy 1 -> Guy 2 while talking heads lecture ("podcast with camera motion"). Every shot must deliver concrete visual value (proof, UI telemetry, action, or emotional turn). Expand **`explainer`** and contextual **`server-lore`** storytelling with built-in Minecraft UI inside `raw`: `hud` (animated counters), `tradeGui` (villager price/inventory UI), `craftGrid` (3x3 crafting UI), `actionBar` (vanilla alert text), `chickHud` (`hearts`, `inventory`, `timer`, `labels`), and `chatHud` — used selectively per scene (*"it depends on the scene"*), held `~1.2–2.0s` so viewers can read them, and placed clear of captions.
- **0–4s Cold Rule/Curiosity Hook + Frame-0 Loop**: Show the spoken subject ON or BEFORE its `@word`, never after. Never invent technical jargon over unrelated plain blocks.
- **9:16 Eyelines & Focus ("It Always Depends on the Scene")**: Never zoom tightly on one character in `9:16` while forcing `"look"` toward an off-screen actor or spinning `azimuth` `45–90°` sideways — if only their face is in frame, keep their gaze toward/near `"cam"` (`|azimuth| <= 22°`) so the viewer sees their eyes and emotion (do NOT solve this by unzooming every shot wide either!). When characters look at each other, stage **both** looker and target visibly in frame (compact `two_shot` `1.6–2.2m` apart or depth-stacked foreground/midground `over_shoulder`), unless a brief look-aside serves an on-screen beat or reveal cut.
- **Coordinate System**: `+X` = right, `+Y` = up, `+Z` = toward camera. Facing yaw: `0` = `+Z`, `-90` = `+X` (right), `+90` = `-X` (left), `180` = `-Z`.
- **Two-Shot Portrait Span**: Keep two-shot actors within `1.6–2.2m` of each other (`two:a,b`) so `9:16` framing doesn't push far back and pitch `look.y` into `LOOK_UNDERGROUND`.
- **Wall Cracks vs Floor Cracks**: `raw.cracks` in `Crack.tsx` ONLY renders on vertical wall faces (`face` in `[-z, +z, -x, +x]` + `from: [x,y,z]`). NEVER pass `"box"` — use `ShotBuilder.floor_crack(...)` (`blockfx` + `outlines`).
- **Continuous Movement & Compose Lock**: Keep `continuous: true`, honor channel `maxCuts`, keep persistent world zones along open `+Z`, and always lock `compose.see` for required actors/props.

## 3. Channel Fingerprints (Never Blur Together)

| Topic | Shader & Captions | Music & Signature | Router |
|---|---|---|---|
| `in-this-town` | `default` + `mc-pixel` (UPPER `y: 0.715`) | `InThisTownMusic.aac` + optional non-looped `in_this_town_sad.m4a` (`"loop": false`); `maxCuts: 1`, `wide/itt_red`, weird rule + deep feelings (`soulFlames`, `tethers`, `wallClocks`) | [topics/in-this-town/](topics/in-this-town/README.md) |
| `explainer` | `explainer-clean` + `clean-sans` (case-kept `y: 0.59`) | `explainer_bgm_loop.wav` (`-12 dB`); concrete visual proof + Minecraft UI (`tradeGui`, `craftGrid`, `hud`, `actionBar`, `chickHud`), `wide/felint` + `wide/sterling`, Frame-0 loop | [topics/explainer/](topics/explainer/README.md) |
| `server-lore` | `server-shaders` + `smp-pixel` (`#ffd84d`, `y: 0.575`) | `up_happy.m4a` ↔ `up_sad.m4a`; `chatHud` + contextual UI (`actionBar`, `hud`, `chickHud`), `waves` builds, `crouch`, `badge`, `wide/server_hero` + `wide/server_owner` | [topics/server-lore/](topics/server-lore/README.md) |
