# Explainer — Visual Metaphor Playbook (Remaster v3.5)

New shorts use the [picture gate](../../docs/PICTURE-GATE.md). Keep `pictureCheck: true`, key the essential on-screen action in each shot, and rehearse before the approved cloud preview.

Explain one big money, economics, history, or systems concept (`"<Topic>, explained using Minecraft."`) in **55–100 seconds** using **physical 3D visual metaphors on every single line**, **two contrasting leads (`CitizenLead` + `EliteLead`)**, **fast `1.3–1.8s` cuts**, and a **seamless Frame-0 loop**.

Start with:
```bash
npm run new -- "Inflation Explained Using Minecraft" --topic explainer
```

> **Channel Differentiation (McShort Framework):** `new_short.py --topic explainer` automatically configures `shader: "explainer-clean"` (crisp neutral Overworld daylight — distinct from Server Lore's golden shaders and InThisTown's dramatic night/Nether haze), `captions.style: "clean-sans"` (rounded modern sans-serif at `y: 0.59` matching `InflationReference.mp4`, NOT the blocky pixel font), `cameraStyle: "explainer"` (smooth front/3-quarter lateral slides & wider diagram headroom), `wide/felint` (w/ **3D small spectacles** & leather satchel) + `wide/sterling` + `wide/explainer_*`, and `explainer_bgm_loop.wav` (`gain: -12`).

**Lead name is always Felint.** Use `wide/felint` in `autokey.json` (automatically mounts small 3D spectacles over expressive faces). Support cast uses `wide/sterling` (navy suit + crimson tie), `wide/explainer_sam`, `wide/explainer_maya`, `wide/explainer_builder`, and Mojang skill villagers.

## 1. Visual Metaphor Formula (Zero Stiff Talking Heads)
**Every sentence MUST have a physical 3D gag or metaphor moving on screen** — never just two characters standing in place explaining:
* **Prices & Markets:** **`ShopStall`** (wooden counter + torches + spinning floating Pickaxe + **`PriceBillboard`**) — flip `price` (`10 -> 20`) on the exact `wordAt` with `<Puffs>` + `<Bits>`!
* **Saving & Progress:** **`FloatingItemPyramid`** (`count={1..10}`) floating above `CitizenLead`'s head while they mine/work and a day sign (`MON -> WED -> SUN`) flips behind them.
* **Printing / Spawning Money:** **`CommandBoard`** (`> /give @mods emerald 1000`, `progress={ramp(t, 0, 0.7)}`) + **`EmeraldFountain`** (`t={t - burstWord}`) raining spinning emeralds everywhere + **`Printer`** spitting green bills!
* **Purchasing Power & Trade-offs:** **`Balance`** (3D tipping wooden scale comparing 10 emeralds vs 1 pickaxe) and **`OrbitingItemRing`** (10 emeralds orbiting in front of `CitizenLead`).
* **Rules, Votes & Institutions:** **`RuleBoard`** (`chaos` vs `order`), **`BallotBox`**, **`DetailedBookshelf`**, **`CouncilTable`**, **`StoneBillboard`** (flush front-depth framing, zero wood/border Z-clipping), **`ChatToast`**, **`FloatingNumber`**, **`MysteryRecruit`** (high-contrast silhouette recruits with floating `?` badge for multi-tier group visualizations), **`MinecraftFire`** & **`MinecraftHeartBar`** (`Topics/Shared`).
* **Distinct Channel Cast (`Topics/Explainer/cast.tsx`):** Always use **`CitizenLead`** (everyday saver/worker) and **`EliteLead`** (`pres` / `general` / `tycoon`) + **`Official`** + **`ExplainerCrowd`** (workers with hard hats actively walking/building). Nametags auto-face the camera via `useFrame` quaternion billboarding automatically.
* **Roof-Mounted Shop Signs & Auto-Fit `<Sign>` (`src/engine/textures.ts`):** Mount booth/shop `<StoneBillboard>` labels above roof awnings (`y ≈ 3.25`) so characters never stand in front of the words, and use `posterTex` (`192×256` auto-fit) so multi-line `<Sign>` captions never clip off horizontal margins.

## 2. Camera, Framing & Seamless Loop
* **Front-facing & 9:16-safe:** Use **`cam.front({ actor, facing })`** and **`cam.twoShot({ a, b, facing })`** at `dist: 4.6–6.5m, fov: 44–46°` so giant signs (`PriceBillboard`, `CommandBoard`), floating emerald pyramids, and both characters NEVER get cropped off the narrow 9:16 edges.
* **75–85% `cam.push` / `cam.front` / `cam.twoShot` / `cam.truck`.** Avoid dizzying orbits and do not blanket-apply `screenOffset`.
* **Cold-Open -> Seamless Loop:** Open Frame 0 on the signature visual (`ShopStall` + `10` emeralds + `"<Topic>, explained using Minecraft."`). End mid-clause (`"And that's..."`) on the **exact same Frame-0 camera and stage** so YouTube Shorts loops seamlessly.
* **Captions & Audio (`Topics/Explainer/SOUND.md`):** `y: 0.72`, `motion: "on-beat"`, `dangerWords` + `highlightWords`. Always use `Topics/Explainer/explainer_bgm_loop.wav` at `gain: -12` (`musicUnderVoiceDb: [9, 21]`) so BGM drives energy without overpowering the voice. The approved `tariffs-explained` reference sits at `-15.4` gain / `17.3 dB` under voice with **0 buried SFX** — match that clarity.

## 3. What the Owner Wants / Doesn't Want / Loves (Explainer v8 Standard)
* **Loves:** Literal geography & physical economy metaphors (e.g., [`reference/tariffs-explained/`](reference/tariffs-explained/README.md): separate Red/Blue Islands across real ocean water + oak bridge, `StoneBillboard` shop price readouts, twin `BEFORE`/`AFTER` chests, relatable lead `Felint` vs contrasting elites, seamless Frame-0 loop).
* **Wants:** Elevated unclipped signs (`StandingRuleSign` — NEVER submerged in ground), wide 9:16-safe framing so both chests/leads fit cleanly, balanced `overworld-golden` lighting (zero white sun washout), lively acting on every shot, and continuous BGM with 0 buried SFX.
* **Doesn't want:** Coplanar ground Z-fighting, overlapping 3D text + 2D HUD banners, cropped signs/people, generic village-street backdrops pretending to be two countries/islands, or weak/missing music.

**Before writing the script or shots:** Open our approved full source + MP4 reference [`reference/tariffs-explained/`](reference/tariffs-explained/README.md) (and [`reference/README.md`](reference/README.md)) plus [`REFERENCE-STUDY.md`](REFERENCE-STUDY.md) — exact 8-step loopable flow, plain 9-year-old English, physical character motion, and lateral pan/truck camera grammar.

*Optional deep dives: `Topics/Explainer/SOUND.md`, `Topics/Explainer/PACK.md`, `Topics/Explainer/SCRIPT.md`.*
