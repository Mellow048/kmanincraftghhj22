# Library Map — Camera Direction & Shot Card Signpost

> **DO NOT brute-force read all 3,175 lines of [CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md) upfront.** Treat camera direction as a dedicated planning pass BEFORE touching keyframing/code: look up ONLY the section for each beat below, write a **Cinematography Shot Card**, and grade against the rubric.

## 1. Emotion & Technique Lookup Index ([CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md))

| Beat / Emotion | Best Shots (`ShotBuilder` preset) | Read Exact Lines |
|---|---|---|
| **Natural conversation / confrontation** | `over_shoulder` (`ots_left`), `ots_right`, Shot/Reverse-Shot (`three_quarter`) — **BAN side-view spamming** | [4.1–4.2, 4.18](CAMERA-TECHNIQUES.md#L704-L756) & [10](CAMERA-TECHNIQUES.md#L2505-L2590) |
| **Intimidation / Villain / Power** | `low_angle`, `hero`, Cowboy (`low_hero`) | [3.3, 3.7](CAMERA-TECHNIQUES.md#L461-L563) & [8](CAMERA-TECHNIQUES.md#L2238-L2248) |
| **Guilt / Vulnerability / Cornered** | `high_angle`, Negative Space, Pull-Back | [3.2, 5.10](CAMERA-TECHNIQUES.md#L441-L460) & [8](CAMERA-TECHNIQUES.md#L2250-L2261) |
| **Panic / Betrayal / Psychological Dread** | `dutch` (`roll: -10..-13`), `ecu_eye`, Slow Push-In | [3.9](CAMERA-TECHNIQUES.md#L585-L608) & [8](CAMERA-TECHNIQUES.md#L2262-L2274) |
| **Shock / Sudden Realization** | `dolly_zoom` (`fov: 58->30`), `reaction_closeup`, POV | [6.22](CAMERA-TECHNIQUES.md#L1940-L1962) & [8](CAMERA-TECHNIQUES.md#L2289-L2301) |
| **Suspicion / Hiding / Climax Entry** | `follow_rear`, Peek-Through, Frame-in-Frame, Static Lock | [4.12, 5.3–5.5](CAMERA-TECHNIQUES.md#L946-L1237) & [6.1](CAMERA-TECHNIQUES.md#L1502-L1520) |
| **Sprinting / Chasing** | `lead_front`, `follow_rear`, `ground_level` | [3.8, 6.8–6.11](CAMERA-TECHNIQUES.md#L1648-L1730) & [8](CAMERA-TECHNIQUES.md#L2332-L2345) |
| **Invisible Wood/Pillar Scene Transition** | Fast `whip` pan across foreground wood pillar (`wipe_out=True`) -> `cut=True, wipe_in=True` to isolated next `.voxel.json` set! | [6.20, 6.25](CAMERA-TECHNIQUES.md#L1896-L2033) |

## 2. Hard Rules Against Past Failures

1. **Ban Flat 2D Side-Profile Spam & Clothsline Sets:** Never arrange 5 beats along one flat X sidewalk and shoot sideways from `+Z`. Build **isolated 3D sets** (`scene_a`, `scene_b`, `scene_c`) so cameras can orbit 360° (OTS, reverse-OTS, low, high, 3/4, rear, front) without neighboring sets appearing behind actors.
2. **Wood-Pillar Whip-Wipe Cuts (Never Spam, Use When Switching Locations):** Place an oak log/wall edge foreground right (`Stage.add_wipe_pillar`), set `wipe_out=True` at the end of Scene A -> `cut=True, set_name="scene_b", wipe_in=True` to hide old sets cleanly.
3. **Never Disappear/Reappear Cast Within a Scene:** Keep every character physically present inside their active room until they walk off or a clean scene transition occurs.
4. **No 30s Documentary Stalls (`in-this-town`):** Introduce the supernatural rule AND personal emotional conflict inside the first `0–8s`.
5. **Non-Clipping Seating & Female Characters:** Use `wide/itt_girl` for girl leads; keep stairs backrests 1 block behind sitting `[x, 0, z]`.

## 3. Mandatory Shot Card & 25/25/20/15/15 Grading Rubric

Plan every shot's card BEFORE generating `build_autokey.py`:
- **Shot Card fields:** `Shot ID` | `Story Beat & Emotion` | `Size & Preset` | `Angle / Lens / Focus` | `Movement / Transition (e.g. wipe_out)` | `Continuity (180° rule, eyelines, persistent cast)`.
- **Cinematographer Self-Grade before writing code:**
  - **Camera Variety (25%):** Never repeats identical framing/angle across consecutive shots (`ShotBuilder` blocks `>= 3` consecutive identical presets).
  - **Storytelling (25%):** Emotion matches angle (`dutch`/`high`/`low`/`OTS` vs flat neutral).
  - **Camera Execution (20%):** Clean focus, eyes visible, no clipped benches or wall collisions (`0 FAIL` in `gate.py`).
  - **Continuity (15%):** Consistent 180° screen direction, eyelines, and persistent cast per scene.
  - **Composition (15%):** Foreground/midground/background depth, headroom, looking room.
