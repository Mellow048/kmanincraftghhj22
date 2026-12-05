# Directing & Camera Guide (`SHOTS.md`)

> Built on [`cam_director.py`](../../scripts/mcshort/cam_director.py) (`cameraStyle: "explainer"`) + [`CAMERA-CHOREOGRAPHY.md`](../../docs/retention/CAMERA-CHOREOGRAPHY.md) — smooth front/3-quarter lateral glides & continuous framing tuned to [`REFERENCE-STUDY.md`](REFERENCE-STUDY.md).

---

## 1. The Cut Rhythm (`1.1s–1.9s` Median Shot)

A single `3.5s` sentence almost always holds **2 visual shots**:
1. Main shot at `cue: "4.fix"` (`t = 0..1.7s`): `EliteLead` marches into the hall and tears off the old crooked sheets.
2. Sub-shot with `cut: 1.7`: close-up push on `<RuleBoard mode="order" />` locking cleanly into place with gold trim!

- **Continuous shot examples:** Author shots in `anim/autokey.json` targeting `Felint`, `Sterling`, and physical voxel props using `shot: "two_shot" | "face_closeup" | "prop_closeup" | "dolly_focus" | "macro_wide"`, locking `compose.see` so billboards and emerald stacks never clip off the vertical crop.

---

## 2. Visuals + Motion Is Mandatory (No Static PowerPoint Slides!)

**Every single shot must show physical acting AND bold camera movement (`>= 0.65m` travel or `>= 22°` orbit):**
- **Never freeze characters in `"idle"`, `"hold"`, `"point"`, or `stage: () =>` across a shot.** Actors must walk (`route(p)` / `animDistance`), lunge, hand over items, recoil on `wordAt`, react with expressions/head turns, and interact with flying/spawning props (`CoinStack`, `FloatingNumber`, `BreadShelf`, `Printer`).
- **Use the full `cam.*` toolkit from `src/engine/cam.ts`** (never repeat the same angle twice in a row, and never write `< 0.45m` nudges):

- **`cam.push` / `cam.whip`**: Open on climax (`dist: 4.2 -> 3.0`), track moving characters (`on: start, onTo: end`), punch into shock/discovery (`2.5 -> 1.6`), or whip-pan across rival armies (`>= 25°`).
- **`cam.orbit`**: Swing boldly (`yaw: -28 -> 24`, `dist: 4.3 -> 3.4`) around a council table, throne dais, or voting queue so the 3D set depth visibly moves across frame.
- **`cam.crane`**: Start low beside `CitizenLead` and crane up (`fromPitch: -10 -> toPitch: 24`, `dist: 4.5 -> 3.6`) to reveal battlements or towering piles of goods/coins.
- **`cam.ots` / `cam.truck`**: Shoot dialogue over the shoulder (`push: 0.8`) or track linearly (`cam.truck`) alongside walking characters.
- **`fitHeight` & `screenOffset`**: Keep the upper 55% framing the action cleanly above captions (`y: 0.67`). Leave bottom-left clean when `<ChatToast>` pops!

---

## 3. Loop Matching Rule (First Shot == Final Shot)

For an infinite loop:
- **Opening shot (`scene1`, Shot 1)** and **Closing shot (final `sceneN`, last `cut:`)** share the **identical stage setup, camera position/angle, lighting, and character climax pose** (`EliteLead` raising `<Crown>` onto his own head in the throne hall).
- Because the ending line cuts mid-sentence (`"...and that's"`), when YouTube replays from `00:00` (`"Napoleon, explained using Minecraft."`), the visual frame continues without an awkward black jump!

---

## 4. World Staging (`world.tsx` + `<Zone>`)

Divide distinct locations with `<Zone name="hall">`, `<Zone name="square">`, `<Zone name="history">`:
- Every set uses grounded textured Minecraft floors (`stoneBrick`, `cobble`, `planks`, `grass`) and rich walls (`DetailedBookshelf`, `RuleBoard`, `BannerFlag`, `CastleGateWall`, `StoneBillboard`).
- Mount mandatory atmosphere on lit zones (`GodRay`, `LightPool`, `Glow`, `Dust`) and keep **median luma >= 90** (`overworld-day` / `overworld-golden` + warm wall sconces outdoors/indoors).
- Never stage against empty flat gray background void — frame windows, battlements, trees, banners, or crowds behind every shot.

> [!CAUTION]
> **Narration-to-Visual Match & Fast Patch Rendering:**
> Every beat in `autokey.json` must physically depict what is spoken (opening doors, swinging chests, custom 3D props like toilets/computers/gates rather than bare cubes, and clear actor eye-lines). If post-render review catches issues in only part of the video, render **only the changed `--frames` range(s)** on Actions (`render.yml` `frames` input) and splice with [`scripts/patch_glue.py`](../../scripts/patch_glue.py) instead of re-rendering untouched sections. See [`DIRECTING.md`](../../docs/retention/DIRECTING.md).
