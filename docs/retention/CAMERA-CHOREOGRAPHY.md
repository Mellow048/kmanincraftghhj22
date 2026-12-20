# Engaging Minecraft Shorts — Camera Choreography & Retention Rules (Sketch_Engine + Zack D Style)

> Framework contract for **Engaging Minecraft Shorts**: **The narrator is the baseline. The target-locked camera (`cam_director.py`) glides smoothly inside each set and cuts cleanly (`maxCuts: 3` per location in `in-this-town`; multi-zone/multi-set cuts allowed and encouraged!) to frame the exact face, hand, mob, or prop being spoken now — never zoomed-out specks, never teleporting inside one spot, never locking off, never bending arms backward.**

## 1. The 4-Second "Why You're Here + Welcome" Hook (20k-Hit DNA)
- **Open inside the living world (Frame 1):** Never start in a dark empty corner box while narrating a town! Start in `0.0s–4.0s` right on the bustling town street introducing *who I am*, *who this town is*, and *the impossible vanilla Minecraft rule breaking our life*.
- **Zoom into faces on names:** Whenever narration names a character (*Mum*, *Dad*, *merchant*, *raiders*) or emotional beat, target `"face:<id>"` with `face_closeup` / `reaction_closeup` (`SIZE_FRAC.close` / `medium`, `fov: 33–40`) — never leave them 10 blocks away at `fov 70`!
- **By `8–12s`:** Pay off the origin/family context (*found as a baby*, etc.) using at most **1 cut (`cut: true`)**, keeping every connecting shot seamlessly chained via `mixPose`.

## 2. Main Camera System (`scripts/mcshort/cam_director.py`)
Ported directly from `Sketch_Engine` (`story_compiler.js`) as the primary camera engine in `autokey.py`:
- **Portrait Sizing (`SIZE_FRAC`):** `wide (0.40)`, `full (0.58)`, `medium (0.88)`, `close (1.18)`, `ecu (1.45)`. Camera distance is computed automatically from subject height & lens FOV (`d = h / (frac * 2 * tan(fov/2))`), eliminating faraway specks.
- **Presets (`shot`):** `establishing`, `wide`, `medium`, `closeup`, `face_closeup`, `reaction_closeup`, `two_shot`, `prop_closeup`, `over_shoulder`, `ots_dialogue`, `hero`, `dolly_focus`, `spot_distant`, `macro_wide`, `macro_spectacle`, `pull_back`.
- **Targets (`subject`) & Eyelines (`"It Depends on the Scene"`):** `"<actorId>"`, `"face:<actorId>"`, `"two:<a,b>"`, `"group:<a,b,c>"`, `"spot_name"`, `{"at": [x, y, z], "h": 1.5, "w": 2.5}`, or `{"targets": [...], "pad": 1.1}` (group/multi-object wide bounding framing).
  - **Place/Object Focus:** When narration speaks about a **place or object** (forest, trees, chest, rack, lantern post, bridge, wall), focus the camera on **that place or object**, NOT locked on a person/narrator!
  - **Multi-Object Grouping (No Crazy Jumping):** When many items/objects are named together (*"fish, coconut, house"*), do **NOT** jump the camera frantically between them — use `wide` / `subject={"targets": [...]}` / `{"box": [...]}` so **every single object appears clearly together at once** (especially when small), choosing whichever framing works best for the scene.
  - **Critical 9:16 Natural Eyeline Rule (No Side-Look Spam & No `look: "cam"` Robot Spam):** Because `cam_director.py` positions cameras around body `facing`, keep frontal shots oriented cleanly toward the camera half-plane (`BACK_TO_CAMERA` fails preflight), and let characters look naturally at their partner (`"look": "girl"` inside `two_shot` / `over_shoulder`), at interactive props (`"look": [x,y,z]`), or forward down their travel path (`"facing"`). Reserve `"look": "cam"` strictly for direct explainer fourth-wall lines or quiet emotional `face_closeup`/`reaction_closeup` (`>50%` `look: "cam"` fails `preflight --strict`!). Always let the scene decide.
- **Sub-shot chaining & Reveal Snap-Zoom:** Chain clean shifts inside one audio shot with `"shots": [...]` (e.g., golem -> trees) or punch in `0.30–0.60s` early before a key word using `"reveal": {"word": "sword", "subject": "face:pmum", "shot": "reaction_closeup"}`.
- **100/100 Narration-to-Video Match (No Render Until Qualified):** Narration-to-video mismatches are strictly banned. Never render a video if every frame does not qualify **100/100** against the script (`preflight.py --strict`, `gate.py`, and frame check) — fix every mismatch first.
- **Continuous SLERP Transitions (`mixPose`):** Inside a single location, blend smoothly out of the previous shot's pose over `blend` seconds (`0.35–0.90s`), keeping `maxCuts: 3` max in one spot (use distinct sets/zones for clean scene cuts — zero `CAST_POP`, zero `SCENE_REUSE`).

## 3. On-Camera Expressions & Elastic Head Bounce (`src/minecraft/mobs/expr.ts`)
- Whenever any character (`player`, `piglin`, `piglin_brute`, or `CastCard`) changes expression (`{"kind": "expr", "f": "@word", "expr": "shock" | "worried" | "sad" | "angry" | "happy" | "excited" | "neutral"}`), trigger it **while framed on camera** (`face_closeup` / `reaction_closeup`).
- Every expression transition triggers the exact `0.30s` (9-frame) elastic squash-and-stretch head bounce (`sy: 1.0 -> 0.80 -> 1.22 -> 1.0`, `sx/sz: 1.0 -> 1.18 -> 0.86 -> 1.0`) pivoted cleanly at the neck.

## 4. Seamless Infinite World & Natural Anatomy (`backdropLand.ts`, `gate.py`)
- **BAN "1-Block Chunk Cutoff" Voids:** Both overworld (`day`/`sunset`/`night`) AND `nether` presets automatically extend endless rolling voxel terrain + trees/fungi into atmospheric fog (`backdropLand.ts`), paired with dense street architecture on both sides of camera corridors.
- **BAN Backward Arms (`BACKWARD_ARM` FAIL):** Always turn `facing` toward targets before `point`, `reach`, `knock`, `press`, or `mine`.
- **Audio Pace (`<= 0.43s` Gaps):** Build with `scripts/narration.py build <slug> --require-alignment` + word-locked SFX in `sound.json`.

## 5. Channel-Specific Identity Modes (`cameraStyle`, `shader`, `captions`)
All 3 channels run on `cam_director.py` (never static, never lagging behind spoken words), with distinct visual styles configured in `autokey.json` / `direction.json` (scaffolded automatically by `scripts/new_short.py --topic ...`):
- **`in-this-town`:** `shader: "default"`, `captions.style: "mc-pixel"` (`y: 0.715` all-caps bitmap), `cameraStyle: "in-this-town"` (`expoOut` blends, readable `three_quarter`/`two_shot`/`face_closeup` beats, `maxCuts: 3` per location).
- **`explainer`:** `shader: "explainer-clean"` (bright crisp neutral daylight), `captions.style: "clean-sans"` (`y: 0.59` rounded sans-serif matching natural case), `cameraStyle: "explainer"` (front/3-quarter lateral slides, flat low arcs, wider diagram headroom `0.19` so billboards, emerald fountains, and scales fit cleanly, `explainer_bgm_loop.wav` + Frame-0 loop).
- **`server-lore`:** `shader: "server-shaders"` (FBM shader cloud sky dome, sun shafts, warm/sapphire split-tone grade, soft lantern bloom), `captions.style: "smp-pixel"` (`y: 0.575, size: 0.88` w/ offset drop block), `cameraStyle: "server-lore"` (`inOut` slower emotional glides + high-angle spawn sign orbits + IRL room cutaways), plus `chatHud`, `crouch`, `badge` (`!`), and `up_happy.m4a` ↔ `up_sad.m4a`.
