# Reference: "In This Town, Nobody Hits the Slimes"

**The owner on the finished v4 film, 2026-11-30: "okay i like this, Please put them in main branch as reference for those 3 topics, It will give agents on 'how to make a short' type reference."**

Built with Arena TTS (`voice-00`), bespoke literal village sets (`VillageBakery`, `HarvestBunting`), layered voxel pixel-art `MinecraftFire` + `SpreadingHouseFires`, 3D `MinecraftHeartBar` (`10/10` damage-free heart display), jeweled crowned 3-block King Slime, unified `bodyPitch` kneeling poses (`kneelPose` with `torso: [0, 0, 0]`), continuous golden-sunset climax lighting (`overworld-sunset` from `3.sunset` through `5.safe`), sub-cue `StoryShot.cut` splitting (87 visual cuts across 46 spoken cues), and a punchy `InThisTownMusic.aac` mix with **0 buried SFX**.

| File | What it is |
|---|---|
| `in-this-town-nobody-hits-the-slimes.mp4` | **The film as delivered (v9 polish)**: 1080×1920 @ 30 fps, 1:46.0, full sound (copy of `renders/in-this-town-nobody-hits-the-slimes.mp4`; uncompressed master release asset: `render-475`) |
| `contact-sheet-one-frame-per-shot.jpg` | One frame of the MP4 for each of its 46 spoken cues. An agent cannot watch a video: **read this first** |
| `shot-log.md` | Every shot: start time, hold length, spoken line, zone, camera recipe, and why this picture |
| `source/` | A **snapshot** of the film's source: `narration.md`, `timing.json`, `marks.ts`, `kit.tsx`, `world.tsx`, `scene1.tsx` … `scene3.tsx`, `film.tsx`, `sound.json`, `sound.lock.json` |

The film that renders lives in `src/videos/in-this-town-nobody-hits-the-slimes/`. Its recorded voice clips are in `public/audio/in-this-town-nobody-hits-the-slimes/raw/`.

## The story

In a bright village where hitting slimes is strictly illegal, giant green slimes block the bakery door, hog school benches, and crush market melons because Mayor Oak warns that hitting one splits it into four. Sam walks past Blacksmith Holt's forge every day, noticing one tiny shoebox-sized slime hopping beside the fence—and green slime scuffs on Holt's wooden sword. When the tiny slime bumps Sam's knee, Sam loses zero hearts and realizes a real vanilla Minecraft fact: tiny slimes deal **zero damage**. At sunset during the Harvest Fair, a crowned 3-block King Slime rolls onto the town well, knocks a lantern onto a hay wagon, and spreads pixel-art fire across the cottages while Mayor Oak still forbids anyone from swinging. Remembering Holt's scuffed sword, Sam grabs it, leaps onto the well, and intentionally splits the King Slime all the way down (1 → 2 → 4 → 8 harmless tiny slimes), reopening the water well so the village puts out the flames and adopts the tiny slimes as town pets.

## What it is good for ("how to make a short" takeaways)

- **Vanilla Minecraft mechanic as premise, foreshadowing, and twist:** Large/medium slimes split when hit, while tiny (size-1) slimes deal **0 contact damage**. Planted visually (`2.tiny`, `2.sword`, `2.zero`) and paid off heroically (`4.swing` → `4.two` → `4.four` → `4.eight` → `4.free`).
- **Stage every literal noun named in narration:** When the script says *"blocked our whole bakery door"* (`1.block`), build an unmistakable brick `VillageBakery` with red-and-white awning and wooden door; when it says *"Harvest Fair"* (`3.fair`), hang `HarvestBunting` pennant ropes house-to-house (kept along cottage eaves outside crane camera paths); when the King Slime arrives (`3.king`), put a golden jeweled crown on it.
- **Pixel-art voxel fire & spreading stakes (`MinecraftFire` + `SpreadingHouseFires`):** Never use flat smooth cones for Minecraft flames. Layer glowing voxel tongues (`#fff4a3` / `#ffae2b` / `#f2541b` / `#c92814`) with rising ember cubes and spread flames onto surrounding cottage roofs so the crisis escalates visually.
- **Unified kneeling rig (`torso: [0, 0, 0]`):** In `src/engine/MinecraftAvatar.tsx`, head and arms are siblings of the chest mesh inside the outer `<group rotation={[pitchBody, ...]}>`. Rotating `pose.torso` detaches the torso from head and shoulders. Always pitch kneeling/bending poses via `bodyPitch` + `bodyY` + counter-bent knees (`torso: [0, 0, 0]`).
- **Camera-only earthquake (`3.rumble`) & backward tiptoe blocking (`1.freeze`):** Sell tremors by shaking the camera while characters plant their feet and brace; keep clear open road behind actors who back away from a hazard in front of them.
- **Sub-cue cutting (`StoryShot.cut`):** 46 narration cues are cut into **86 distinct visual setups** (`0.65–1.65 s` bursts) for crisp retention without changing narration timing.
- **Audible BGM + 0 buried SFX:** `InThisTownMusic.aac` leveled clearly (`gain: -10.4`, `duck: 1.8`, `12.4 dB` under voice) with every SFX verified unburied via `out/sound/<slug>/effects.txt`.

## Shape

46 cues (86 visual cuts with `StoryShot.cut`), 431 words, 1:46.0 (106.03 s), 244 words a minute.

| # | Beat | Starts | Seconds | Words | Visual cuts |
|---|---|---|---|---|---|
| 1 | Nobody Hits The Slimes | 0:00.0 | 33.8 | 133 | 29 |
| 2 | The Harvest Fair Crisis | 0:33.8 | 33.7 | 146 | 26 |
| 3 | Breaking The Bad Rule | 1:07.5 | 38.6 | 152 | 31 |

- Cue lengths: median 2.22 s, shortest 1.67 s, longest 3.53 s.
- Zones: `village` (Main Street + `VillageBakery` + Harvest Square + Well) and `forge` (Blacksmith Holt's yard + furnace + sword rack), transitioning daylight → golden sunset → burning night → sunlit dawn.

## Sound, measured

- Music (`Topics/InThisTown/InThisTownMusic.aac`, `gain: -10.4`, `duck: 1.8`): **12.4 dB** under the voice while speaking, `2.8 s` intentional dramatic quiet window.
- Beds: **26.1 dB** under the voice.
- Effects: **108** effects (61.1/min, 28 kinds), **0 buried**.
- Voice clarity: median **11.3 dB** over everything else (worst half-second 3.1 dB).
- Master: **−14.8 LUFS**, true peak **−2.1 dB**.
