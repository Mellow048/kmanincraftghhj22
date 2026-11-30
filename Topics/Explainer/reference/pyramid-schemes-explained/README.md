# Reference: "Pyramid Schemes Explained Using Minecraft"

**Owner-approved Explainer reference film (`v9 polish`, `render-476`), 2026-11-29.**

Open this alongside [`../tariffs-explained/`](../tariffs-explained/README.md) before directing a new Explainer Short.

| File | What it is |
|---|---|
| `pyramid-schemes-explained-using-minecraft.mp4` | **The film as delivered (v9 polish)**: 1080×1920 @ 30 fps, 1:28.6, full sound (copy of `renders/pyramid-schemes-explained-using-minecraft.mp4`; full-quality release asset: `render-476`) |
| `contact-sheet-one-frame-per-shot.jpg` | One frame of the mp4 for every spoken cue (41 cues / 62 visual cuts). An agent cannot watch a video: **read this first** |
| `shot-log.md` | Every shot: start time, hold length, spoken line, zone, camera recipe, and staging note |
| `source/` | Complete source snapshot (`narration.md`, `timing.json`, `kit.tsx`, `world.tsx`, `scene1.tsx`–`scene3.tsx`, `film.tsx`, `sound.json`, `sound.lock.json`) |

The live film lives in `src/videos/pyramid-schemes-explained-using-minecraft/`. Its recorded voice clips are in `public/audio/pyramid-schemes-explained-using-minecraft/raw/`.

## The concept & story

Explains why pyramid schemes mathematically guarantee collapse in 88 seconds using Minecraft emeralds and two contrasting channel leads (**Felint** vs golden-crowned **Sterling**). Sterling opens a gleaming gold emerald booth promising `"10 EMERALDS / WIN 50 FAST!"` — the catch is Felint has to recruit 5 new players (`MysteryRecruit` silhouettes with floating `?` badges) to pay 10 emeralds each so Sterling keeps half and pays Felint 25. Then the math escalates visually across an amphitheater colosseum (`1 → 5 → 25 → 125 → 15,625` stacked 3D emerald towers!) and a starry Earth-globe observatory (Level 14 = 6 billion people — more than every human on Earth!). With no real product inside the scheme, new recruits dry up, the wooden pyramid crashes flat, over 80% of bottom-tier players lose everything, and Sterling logs off with the vault — ending on the 1-question litmus test (`PRODUCT` vs `RECRUIT`) and a **Frame-0 seamless loop**.

## What it is good for

- **Roof-mounted `<StoneBillboard>` booth signage & elevated unclipped readouts (`world.tsx`, `scene1.tsx`, `scene3.tsx`).** Mounting `"10 EMERALDS / WIN 50 FAST!"` directly atop the booth roof awning (`y = 3.25`) guarantees characters standing at the counter never cover the text; flush front-depth `StoneBillboard` eliminates border Z-clipping.
- **Crystal-clear group & exponential visualizations (`MysteryRecruit`, 3D tier pillars, Starlight Globe Observatory).** Showing 5 gleaming golden `MysteryRecruit` silhouettes (`1.recruit`), scaling bar towers (`2.level1`–`2.six`), and a rotating pixel Earth (`3.world`–`3.earth`) turns abstract exponential math into instant 9:16 visual metaphors.
- **True Frame-0 seamless loop & 62 dynamic cuts.** `1.hook` and `4.loop` share identical camera and staging; camera-billboarded `NameTag`s stay legible from every angle; continuous `explainer_bgm_loop.wav` runs at **12.6 dB** under voice with **86 crisp SFX (0 buried)**.

## Shape & Sound, measured

- **Length:** 88.63s (1:28.6), 323 words, 218.7 WPM, 62 visual cuts across 41 spoken cues.
- **Zones:** `promenade` (Trading Promenade + Sterling's Gold Booth), `colosseum` (Tier Math Arena), `observatory` (Starlight Earth Dome), `alley` (Red-Flag Litmus Alley).
- **Music:** `explainer_bgm_loop.wav` at **12.6 dB** under voice.
- **Effects:** 86 effects (58.2/min), **0 buried**; master **−14.8 LUFS**.
