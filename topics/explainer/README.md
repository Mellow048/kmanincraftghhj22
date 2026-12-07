# Explainer — Visual Metaphor Playbook

Explain one big money, economics, history, or systems concept (`"<Topic>, explained using Minecraft."`) in **55–100 seconds** using **physical 3D visual metaphors on every single line**, **two contrasting leads (`Felint` + `Sterling`)**, **fast dynamic continuous shots**, and a **seamless Frame-0 loop**.

Start with:
```bash
npm run new -- "Inflation Explained Using Minecraft" --topic explainer
```

> **Channel Differentiation (`McShort` Framework):** `new_short.py --topic explainer` automatically configures `shader: "explainer-clean"` (crisp neutral Overworld daylight — distinct from Server Lore's golden shaders and In This Town's atmospheric haze), `captions.style: "clean-sans"` (rounded modern sans-serif at `y: 0.59`, preserving spoken case), `cameraStyle: "explainer"` (smooth front/3-quarter lateral slides & wider diagram headroom via `cam_director.py`), `wide/felint` (w/ **3D small spectacles** & leather satchel) + `wide/sterling` + `wide/explainer_*`, and `assets/music/explainer_bgm_loop.wav` (`gain: -12`).

**Lead name is always Felint.** Use `wide/felint` in `autokey.json` (automatically mounts small 3D spectacles over expressive faces). Support cast uses `wide/sterling` (navy suit + crimson tie), `wide/explainer_sam`, `wide/explainer_maya` (also wears 3D spectacles), `wide/explainer_builder`, and Mojang skill villagers. See [`../CHARACTERS.md`](../CHARACTERS.md).

## 1. Visual Proof + Minecraft UI Formula (Never a Moving Talking-Head Documentary)
Every shot must **give the viewer visual value** (cause → effect, live metrics, step-by-step demonstration, passing the **Muted Video Test** in [STORYTELLING-MAP.md](../../docs/retention/STORYTELLING-MAP.md)) — NEVER reuse 1 empty room/corner over and over (`2–3 max`, depends on scene), NEVER enable/disable characters on camera (`CAST_POP`), NEVER crouch non-player mobs, and NEVER just bounce the camera from Guy 1 to Guy 2 while lecturing:
- **Use Real Minecraft UI Overlays (`raw` in `build_autokey.py`, documented in `ENGINE_API.md`):** Expand visual clarity beyond bare blocks whenever the scene calls for proof (**it always depends on the scene** — don't spam UI everywhere, pop it on key explanations and hold `~1.2–2.0s` to read cleanly above `y: 0.59` captions):
  - **`tradeGui` (`VillagerHud.tsx`):** Villager Trade UI panel for economy, supply/demand, inflation, prices striking red → green, cursor clicks, and emerald stacks (`inv`).
  - **`craftGrid` (`ThunderHud.tsx`):** 3x3 Crafting Grid UI to show how causes/ingredients combine into an outcome (`fills`, `flash`).
  - **`hud` (`Overlays.tsx`):** Live animated pixel counters (`label`, `keys: [[f, val], ...]`, `unit`) for prices (`$VALUE`), counts, speeds, or percentages.
  - **`actionBar` (`TintedFx.tsx`) & `chickHud` (`ChickHud.tsx`):** Vanilla status lines (`"Price: 64 Emeralds"`), `hearts`, `timer`, `inventory`, `labels`, `itemIcons` for survival/resource comparisons.
- **Economy, Institutions & Biology Props:** Combine UI proof with physical sets (wooden market stalls, emerald fountains, opposing islands, animated `doors`, `waves`, `signs`, and for biology `brains`, `muscleGates`, `pouches` in `ExplainerProps.tsx`). Mount wall `signs` cleanly OUTSIDE solid blocks (`wall_z + 1.15`).
- **9:16 Eyelines ("It Depends on the Scene"):** When solo-focusing Felint or Sterling tightly, look toward/near `"cam"` instead of twisting sideways off-screen; only look across at each other when BOTH fit cleanly inside frame (`two_shot` or depth `over_shoulder`).

## 2. Camera, Framing & Seamless Loop
- Follow [`CAMERA-CHOREOGRAPHY.md`](../../docs/retention/CAMERA-CHOREOGRAPHY.md) (`cameraStyle: "explainer"`): keep key signs, chests, and leads cleanly framed above the `y: 0.59` caption zone, lock `"compose": {"see": [...]}` on named props/actors, and validate `0 FAIL` with `python3 scripts/mccheck/mcq.py gate <slug>/short`.
- **Cold-Open -> Seamless Loop:** Open Frame 0 on the signature visual (`Felint` + the visual metaphor for `"<Topic>, explained using Minecraft."`). End mid-clause (`"...and that's"`) returning to the **exact same Frame-0 stage & camera** so Shorts loops seamlessly.

## 3. Audio, Thumbnail & Workflow
- Always score with [`assets/music/explainer_bgm_loop.wav`](../../assets/music/explainer_bgm_loop.wav) at `gain: -12` (see [`SOUND.md`](SOUND.md)).
- Study [`REFERENCE-STUDY.md`](REFERENCE-STUDY.md) (exact `InflationScript.txt` benchmark) + [`SCRIPT.md`](SCRIPT.md) + [`SHOTS.md`](SHOTS.md) + [`STUDY-NAPOLEON-EXPLAINER.md`](STUDY-NAPOLEON-EXPLAINER.md) before writing.
- Deliver a matching `1080x1920` Explainer thumbnail alongside the video using [`scripts/thumbnail.py`](../../scripts/thumbnail.py) (`--layout full`, captionless `explainer-clean` frame with Felint + signature prop/sign visible cleanly without text overlap, never AI image generation).
