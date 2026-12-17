# Library Map — Camera Direction & Shot Card Signpost

> **DO NOT brute-force read all 3,175 lines of [CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md) upfront.** Treat camera direction as a dedicated planning pass BEFORE touching keyframing/code: look up ONLY the section for each beat below, write a **Cinematography Shot Card**, and grade against the rubric.

## 1. Emotion & Technique Lookup Index ([CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md))

| Beat / Emotion | Best Shots (`ShotBuilder` preset) | Read Exact Lines |
|---|---|---|
| **Natural conversation / confrontation** | `two_shot` (compact `1.6–2.2m`), foreground-stacked `over_shoulder` (`ots_left`/`ots_right`), Shot/Reverse-Shot (`three_quarter`) — **keep both characters or target inside the 9:16 frame when they look at each other** | [4.1–4.2, 4.18](CAMERA-TECHNIQUES.md#L704-L756) & [10](CAMERA-TECHNIQUES.md#L2505-L2590) |
| **Intimidation / Villain / Power** | `low_angle`, `hero`, Cowboy (`low_hero`) | [3.3, 3.7](CAMERA-TECHNIQUES.md#L461-L563) & [8](CAMERA-TECHNIQUES.md#L2238-L2248) |
| **Guilt / Vulnerability / Cornered** | `high_angle`, Negative Space, Pull-Back | [3.2, 5.10](CAMERA-TECHNIQUES.md#L441-L460) & [8](CAMERA-TECHNIQUES.md#L2250-L2261) |
| **Suspicion / Dread / Shock** | Calm steady `dolly_focus` push or `reaction_closeup` (`roll=0` in `explainer` / `server-lore`; avoid unmotivated `dutch` rolls or dizzy 66° spins!) | [6.22](CAMERA-TECHNIQUES.md#L1940-L1962) & [8](CAMERA-TECHNIQUES.md#L2289-L2301) |
| **Suspicion / Hiding / Climax Entry** | `follow_rear`, Peek-Through, Frame-in-Frame, Static Lock | [4.12, 5.3–5.5](CAMERA-TECHNIQUES.md#L946-L1237) & [6.1](CAMERA-TECHNIQUES.md#L1502-L1520) |
| **Sprinting / Chasing** | `lead_front`, `follow_rear`, `ground_level` | [3.8, 6.8–6.11](CAMERA-TECHNIQUES.md#L1648-L1730) & [8](CAMERA-TECHNIQUES.md#L2332-L2345) |
| **Invisible Wood/Pillar Scene Transition** | Fast `whip` pan across foreground wood pillar (`wipe_out=True`) -> `cut=True, wipe_in=True` to isolated next `.voxel.json` set! | [6.20, 6.25](CAMERA-TECHNIQUES.md#L1896-L2033) |

## 2. Core Principles — **"It Always Depends on the Scene"**

> Never treat cinematography rules as rigid `"always do this, never do that"` dogma. Choice of lens, zoom, angle, and where characters look **always depends on the scene**.

1. **Fix 9:16 Solo Side-Look Spam (Do NOT Twist Focused Faces Sideways Off-Screen):**
   - Because `9:16` Shorts are narrow horizontally, tightly zooming on **one character** (`face_closeup`, `reaction_closeup`, tight `three_quarter` / `low_angle`) crops out characters standing left or right. Setting `"look": "other_actor"` or large `±45°–90°` `facing`/`azimuth` turns the ONLY person visible into a side profile staring into blank screen edge — hiding their eyes/expression and wasting screen attention when there is nothing else in frame to look at except their face.
   - **Also DO NOT fix this by unzooming every shot wide just to keep sideways looks.** Instead, match zoom + eyeline to what that specific shot is doing:
     - **Solo focused shot / pure reaction / direct narration (`face_closeup`, `reaction_closeup`):** Only here use `"look": "cam"` when breaking the fourth wall or landing a quiet emotional reaction. **Do NOT spam `"look": "cam"` across normal walking, `three_quarter`, `hero`, or dialogue shots!** Let characters look naturally down their walking path, at their prop, or at their scene partner.
     - **Character looking at someone or something (`"look": partner/prop`):** Frame **BOTH** the looker and what they are looking at inside the `9:16` frame (depth-stacked foreground/midground `over_shoulder`, compact `two_shot`, or slightly wider interactive beat), so the audience sees what they're reacting to.
     - **When a sideways look IS right:** Only turn a character away from the camera when the scene specifically needs it (tracking an on-screen moving object/hazard, glancing right before an immediate reveal cut, or intentionally withholding expression for suspense) — **it depends on the scene.**
2. **Engine Eyeline & Preset Traps (`cam_director.py`):**
   - `cam_director.py` positions cameras around `subject`'s **body `facing`**, NOT head `look` — `facing: 0` + `"look": "side_actor"` makes the camera shoot frontally while twisting the character's head `60–90°` sideways!
   - `over_shoulder` / `ots_left` / `ots_right` place the camera **behind `subject`** (`±124–136°`). To frame Speaker B over Foreground A's shoulder, set `subject="personA"` (looking past A's shoulder toward front-facing B) OR frame `subject="personB"` near-frontally (`|azimuth| <= 25°`) with A placed in the close foreground edge.
3. **Expansive Multi-Zone Worlds & Anti-Scene-Reuse (`2–3 max`, Depends on the Scene):** Villages and towns are large! Stage dedicated, visually distinct locations (`12–16m` apart along cobblestone streets, wheat farms, potion towers, windows, forges, allies) OR separate kebab-case `.voxel.json` sets (`scene-a`, `scene-b`, `scene-c`). Returning to one location `2–3` times max is okay if motivated by the story (**it depends on the scene**), NEVER camping `35s+` in one plaza corner! Use `wipe_out` -> `cut=True, wipe_in` across a perimeter wood beam *only when a transition needs it* (never spam pillars inside actor walking paths!).
4. **Never Disappear/Reappear or Teleport Cast ON CAMERA (`CAST_POP`):** Keep every active character physically persistent inside their location (`walk` cleanly along streets or maintain exact end coordinates across continuous cuts — NEVER reset/teleport actors or toggle them on/off camera). Use `wide/itt_girl` for girl leads; keep stair backrests 1 block behind sitting `[x, 0, z]`.
5. **No 30s Documentary Stalls & Only Players Crouch:** Hit the conflict inside `0–8s` (`it depends on the scene`). **NEVER use `crouch` / `crouchRun` on Iron Golems, Villagers, Zombie Villagers, or other non-player mobs** — only `player` rigs crouch naturally! Use `reach(target=...)`, `headDrop`, `nod`, or `present` instead.
6. **Focus on Named Places & Objects — NOT Locked on a Person:** When narration mentions a place or object (*golem* on word 1 -> focus on golem; *trees / forest* on word 2 -> cut/focus on trees/forest; *chest / lantern / bridge / wall* -> focus on that exact object/place), point the camera directly at **that place or object** (`subject={"at": [x, y, z], "h": ..., "w": ...}` or `sub_shots`), NOT locked on a talking narrator!
7. **Multi-Object / Group Lists — Choose Readable Wide/Group Framing (No Crazy Jumping):** When narration lists many items or objects together (*"fish, coconut, house"* or *"chest, rack, lantern posts"*), **do NOT make the camera jump frantically between subjects.** Choose the best framing for the scene: use a **wide / high-angle / group shot** (`wide`, `macro_wide`, `subject={"targets": [...]}` or `{"box": [...]}` or `"group:..."`) showing **every single object together at once** (especially when small), or one calm glide across them.
8. **Sync Sub-Shots (`"shots": [...]`) When Narration Shifts Subjects:** If one line shifts across two distinct subjects or locations (*"The golem walked into the dark pine trees"*), chain clean sub-shots keyed to `@word` so each named subject/place is literally framed on its word.
9. **Don't Let the Camera Over-Zoom the Hook (`HOOK_OVERZOOM`):** `cam_director.py` measures zoom-in ratio as `q1/q0` where `q = size_frac * 2 * tan(fov/2)`. Normal camera parts are clamped to **`<= 1.45x`**; shots that are the hook or start in the first 3s are clamped to **`<= 1.40x`** and **`size frac <= 0.90`** (no `close`/`ecu` in the hook) with **`fov >= 34°`**. `preflight.py` FAILs `HOOK_OVERZOOM` when a hook spec opens/ends tighter than that, so the premise stays readable on a phone. Only opt out for a clearly intentional closeup with `"allow_zoom": true` on the camera spec (aliases `allowOverzoom`, `zoom_clamp: false`). Presets from `SHOT_PRESETS` are expanded before the clamp/audit, so preset defaults are protected too.

## 3. Mandatory Shot Card, 25/25/20/15/15 Grading & 100/100 No-Mismatch Gate

**BAN Narration-to-Video Mismatches:** Before ANY render, every single frame/shot must qualify **100/100** against `narration.md` (right person/place/object on screen, zero missing held props, `0 FAIL` in `preflight.py --strict` & `gate.py`, and full frame inspection). **If any frame fails 100/100, DO NOT render — fix and verify first!**

Plan every shot's card BEFORE generating `build_autokey.py`:
- **Shot Card fields:** `Shot ID` | `Story Beat & Emotion` | `Size & Preset` | `Angle / Lens / Focus` | `Movement / Transition (e.g. wipe_out)` | `Continuity (180° rule, eyelines, persistent cast)`.
- **Cinematographer Self-Grade before writing code:**
  - **Camera Variety (25%):** Never repeats identical framing/angle across consecutive shots (`ShotBuilder` blocks `>= 3` consecutive identical presets).
  - **Storytelling (25%):** Emotion matches angle (`dutch`/`high`/`low`/`OTS` vs flat neutral).
  - **Camera Execution (20%):** Clean focus, eyes visible, no clipped benches or wall collisions (`0 FAIL` in `gate.py`).
  - **Continuity (15%):** Consistent 180° screen direction, eyelines, and persistent cast per scene.
  - **Composition (15%):** Foreground/midground/background depth, headroom, looking room.

## 4. Director Instincts (All Topics — Viewer-First Value, Not Documentary)

> **Never just cut or orbit from Guy 1 to Guy 2 while the voice lectures.** Camera movement alone is wallpaper unless the frame gives the viewer **visual value**.

1. **Every Shot Must Pay Rent ("Pass the Mute Test"):** Mute the film. Can a viewer understand the setup, proof/mechanism, escalation, and payoff purely from what happens visually? If a cut just shows another character standing idle or mouth-flapping (`talk`), cut away instead to **proof**: live UI (`tradeGui`, `craftGrid`, `hud`, `actionBar`, `chickHud`, `chatHud`), building/destruction (`waves`, `shatter`), prop transformation, or clear physical consequence.
2. **Use Minecraft UI to Expand Storytelling (Especially `explainer` & `server-lore`):**
   - **`explainer`:** Turn numbers, trades, crafting, or limits into readable vanilla UI overlays (`raw.hud` live counters, `raw.tradeGui` emerald price changes/discounts, `raw.craftGrid` recipe combinations, `raw.actionBar`, `raw.chickHud` hearts/timers/labels) paired with 3D world action (`ExplainerProps`, chests, doors, emerald piles) — **depending on the scene** (don't clutter every frame!).
   - **`server-lore`:** Combine `chatHud`, `crouch`, and `badge` with contextual HUD moments (`raw.actionBar` warnings, `raw.chickHud` draining `hearts` / sparse `inventory` / countdown `timer`, `raw.hud` `BLOCKS LEFT`) when tension or scarcity drives the beat.
3. **Pace Contrast & Hold to Read:** You cannot sprint every cut at the same speed. Contrast held stillness (`hold` / slow push on eyes or ticking counter) against sudden payoffs (`dolly_zoom`, `waves`, shatter). Whenever a UI panel, floating counter, or oak sign delivers key info, let it hold cleanly (`~1.2–2.0s`) before cutting away.
4. **Stage Depth Along `Z` (`9:16` Layers):** Stack foreground anchor (framing shoulder, doorframe, prop) + midground subject looking cleanly toward/near lens + background world reactions along `Z`, instead of arranging actors left-right like a flat strip.
