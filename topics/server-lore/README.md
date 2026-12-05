# Server Lore — Wholesome SMP Playbook (Remaster v3.5)

New shorts use the [picture gate](../../docs/PICTURE-GATE.md). Keep `pictureCheck: true`, key the essential on-screen action in each shot, and rehearse before the approved cloud preview.

Build emotional, high-retention 3rd-person Minecraft SMP Shorts (`65–110s`) inspired by the 3 AM Mom / misunderstood-player formula: **mystery hook -> cruel misunderstanding -> IRL human secret -> heartbreak -> Owner `!` rally -> whole-server Minecraft redemption -> story-tied CTA**.

Start with:
```bash
npm run new -- "The Player Who…" --topic server-lore
```

> **Channel Differentiation & BSL/Complementary Shaders (`McShort` Framework):**
> `new_short.py --topic server-lore` automatically activates **`"shader": "server-shaders"`** (volumetric FBM shader cloud sky dome in `Backdrop.tsx`, golden radial `SunShaftsEffect`, crisp angled sunlit-vs-sapphire directional shadows, vibrance + filmic highlight shoulder + Pro-Mist lantern bloom in `McPost.tsx`; use `"server-shaders-night"` for moonlit scenes), **`"captions": {"style": "smp-pixel", "y": 0.575, "size": 0.88}`** (compact uppercase pixel bitmap with thick drop block + gold emphasis), **`"cameraStyle": "server-lore"`** (`inOut` gentle emotional glides + high spawn sign orbits + IRL room cutaways), **`wide/server_hero` + `wide/server_owner`** (w/ automatic **3D ruby-gold crown**) + `wide/server_mom` / `server_bully` / `server_griefer` / `server_friend_a/b/c`, bottom-left **`chatHud`**, **`crouch`** Shift-sneak beats, **`badge: "!"`**, and automatic `up_happy.m4a` ↔ `up_sad.m4a` crossfading.

## 1. Visual & Storytelling Formula (Beat the Reference)
1. **Always show FACES, never backs:** Use `cam.front({ actor, facing: rotY })` and `cam.twoShot({ a, b, facing })`. In IRL PC desk scenes (`DeskSetup`), place the camera at the **front-side of the monitor** looking into the character's face — NEVER behind their chair!
2. **Tell half the story through 3D SMP UI & Props (`Topics/ServerLore/props.tsx`):**
   * **`ServerChatBox`** with **`typing={ramp(t, 0.1, 0.9)}`** — live typewriter join/chat/whisper messages (`Anna joined the game`, `<Efe> griefer caught`, `You whisper to Leo: hey buddy, you ok?`).
   * **`OpeningChest`** + **`ChestGridUI`** (`filled={Math.round(ramp(t, 0.1, 1.0) * 27)}`) — open the chest lid, then pop the 27-slot Minecraft chest GUI filling up slot-by-slot for the payoff!
   * **`OpenBookPage`** (`progress={ramp(t, 0.1, 0.9)}`) — parchment `Page 1 of 1` with live typewriter note text.
   * **`Clock3AM`** — flip `2:59 AM` -> `3:00 AM` on the exact spoken word (`wordAt`).
   * **`BadgePop`** (`"!"`, `"?"`, `"heart"`, `"broken"`) & **`TearDrops`** (`tears={1}`) & **`FloatingHeart`** — `ServerNameTag` and `BadgePop` automatically billboard toward the active camera every frame (`useFrame` quaternion copy) so they stay crisp from every angle.
   * **Shared 3D FX (`Topics/Shared/universal.tsx`) & Unified Poses (`src/engine/anim.ts`):** Use **`MinecraftFire`** (flickering 3-layer flame + ember cubes) and **`MinecraftHeartBar`** (3D pixel hearts) for real in-world visual drama; use **`kneelPose(amount, reach)`** (rotates `bodyPitch`, keeps `torso: [0,0,0]`) so crouching/kneeling rigs never detach their torso (`scripts/check-story-film.mjs` enforces zero `pose.torso` detachment).
3. **Clean IRL Cutaways (`Topics/ServerLore/places.tsx`):**
   * **`HospitalCorridor`** — character walks **toward** camera (`rotationY={0}`, front view!).
   * **`BedroomSet`** — bed mattress top sits at `y = 0.56`; place sleeping character at `position={[bedX, 0.56, bedZ]}` with `animation="sleep"` (rests flush, zero floating!).
   * **`DeskSetup`** — chair seat sits at `z + 0.82`; keep seated actor at `z + 0.78` facing the monitor, and shoot from the **front-side (`yaw ≈ 140°` or `cam.front`)** so both screen and face read cleanly!
4. **Camera & Pacing:**
   * **75–85% `cam.front` / `cam.push` / `cam.twoShot` / `cam.truck`** at `dist: 4.4–6.2m, fov: 44–46°` (plus `dist: 10–14m` high-angle wides for whole-server torch rallies).
   * Cut every **`1.4–1.8s`**, switch day/night `look` cleanly on time-lapse beats (`overworld-night` / `lantern-night` -> `overworld-day`), and never blanket-apply `screenOffset`.
5. **Dual-Track Up Audio (`Topics/ServerLore/SOUND.md`):**
   * Switch cleanly between `up_happy.m4a` (`trackFrom: 2.5`, past the silent intro) for mystery/rally/payoff and `up_sad.m4a` for the IRL secret & heartbreak beat (`gain: -12.8` -> ~14 dB under voice inside `[11, 22]`, with a short 2–3 s emotional silence on the climax reveal and **0 buried SFX**).

## 2. What the Owner Wants / Doesn't Want / Loves (Server Lore v8 Standard)
* **Loves:** Bespoke grounded environments for EVERY beat (see [`reference/buried-himself-every-ten-minutes/`](reference/buried-himself-every-ten-minutes/README.md): carved forest dirt shaft + choppable oak tree, torch-lit flaming `DungeonBoss` arena, underground ant-farm cutaway with prowling zombies overhead, warm lantern Safe Booths + full-frame friendly Iron Golems, cozy IRL bedroom, and centered `OpenBookPage` reveal).
* **Wants:** Wide 9:16 framing so Iron Golems, booths, IRL rooms, and handwritten books never crop; single clean HUD (chat/clock/banner) without colliding 3D `FloatingNumber`s; genuine Minecraft details (poppies, tools, lava pours); and emotional dual-track `up_happy` ↔ `up_sad` scoring.
* **Doesn't want:** Fake dirt boxes sitting on top of a cobblestone street, clipped `OpenBookPage` text, overlapping 3D+2D UI clutter, scoreboards (`<ScoreboardWall>` is banned), ground Z-fighting, or buried SFX.

**Before writing the script or shots:** Open our approved full source + MP4 reference [`reference/buried-himself-every-ten-minutes/`](reference/buried-himself-every-ten-minutes/README.md) (and [`reference/README.md`](reference/README.md)) plus [`REFERENCE-SCRIPTS.md`](REFERENCE-SCRIPTS.md) — plain 9-year-old English, short `So / But / And / Because` sentences (~250–300 words), zero wise-old-man analogies.

*Optional deep dives: `Topics/ServerLore/SOUND.md`, `Topics/ServerLore/PACK.md`, `Topics/ServerLore/SCRIPT.md`.*
