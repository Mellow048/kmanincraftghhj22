# Reference: "The Player Who Only Bought Name Tags"

**Owner-approved Server Lore reference film (`v4.1`, `render-474`), 2026-11-29.**

Open this alongside [`../buried-himself-every-ten-minutes/`](../buried-himself-every-ten-minutes/README.md) before directing a new Server Lore Short.

| File | What it is |
|---|---|
| `the-player-who-only-bought-name-tags.mp4` | **The film as delivered**: 1080×1920 @ 30 fps, 1:28.2, full sound (`renders/the-player-who-only-bought-name-tags.mp4`, release `render-474`) |
| `contact-sheet-one-frame-per-shot.jpg` | One frame of the mp4 for every cut (67 cuts across 40 cues). An agent cannot watch a video: **read this first** |
| `shot-log.md` | Every shot: start time, hold length, spoken line, zone, camera recipe, and staging note |
| `source/` | Complete source snapshot (`narration.md`, `timing.json`, `kit.tsx`, `world.tsx`, `scene1.tsx`–`scene3.tsx`, `film.tsx`, `sound.json`, `sound.lock.json`) |

The live film lives in `src/videos/the-player-who-only-bought-name-tags/`. Its recorded voice clips are in `public/audio/the-player-who-only-bought-name-tags/raw/`.

## The story

Every evening on a survival SMP, a quiet player named **Toby** skips diamond armor and trades every stack of iron and emeralds for plain **Name Tags** — walking silently into the woods until rumors brand him a weird griefer and a loud bully (**Efe**) raids his hill, sets his oak house on fire, and smashes his front door. Then we cut behind the screen: Toby's grandpa is losing his memory in a hospital bed, so Toby uses Minecraft's anvil & name tags to name every sheep, stray dog, iron golem, and wooden cabin after their real family members so Grandpa can walk around their village on screen and remember everyone's name. When the Server Owner spots the burned house and reads the named pets huddled around a sign (`FOR GRANDPA`), the whole SMP rallies overnight — rebuilding an even bigger warm sunlit family farm with glowing name tags, lanterns, poppies, and a sheep named `GRANDPA` waiting when Toby logs back in.

## What it is good for

- **67 dynamic visual cuts across 40 narration cues (~1.32s average pacing).** Multi-cut staging on long emotional beats keeps phone retention pinned from Frame 0 to CTA.
- **Grounded multi-zone architecture & real in-world FX (`world.tsx` & `kit.tsx`).** Distinct Market Square, Woodland Cabin, IRL Hospital Room, and Sunlit Rebuilt Sanctuary with camera-billboarded `ServerNameTag`/`BadgePop`, glowing `MinecraftFire` embers, and clean non-Z-fighting floors.
- **Dual-track `up_happy.m4a` ↔ `up_sad.m4a` emotional score.** Warm **11.3 dB** music under voice, deliberate silent reveal breath, and **81 crisp SFX with 0 buried**.

## Shape & Sound, measured

- **Length:** 88.23s (1:28.2), 309 words, 210.1 WPM, 67 cuts (40 cues).
- **Music:** `up_happy.m4a` + `up_sad.m4a` at **11.3 dB** under voice.
- **Effects:** 81 effects (55.1/min), **0 buried**.
- **Voice clarity:** median **10.3 dB** over rest (worst 3.2 dB); master **−14.7 LUFS**.
