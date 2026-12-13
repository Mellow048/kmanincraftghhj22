# StoryTime — Long-Form Real Story + Minecraft Reenactment (`9–15 min`, `1920x1080`)

Tell anyone's real journey — **"The Story of MrBeast"**, **"The Story of Dream"**, **"How Technoblade Changed YouTube"**, etc. — from **Origin -> Early Grind -> Hard Struggles -> Breakout -> Present & Legacy** in **16:9 widescreen (`1920x1080`, `30 fps`, `9–15 min`)**.

Unlike pure voxel fiction (`in-this-town`) or talking-head lectures (`documentary wallpaper`), **StoryTime alternates dynamically between 3 visual layers (Judelow-inspired retention pacing)** so viewers stay hooked through every minute:

| Visual Layer | Purpose | How You Build It |
|---|---|---|
| **1. Verified Real Photos** (`fullscreen` / `card` / `split`) | Anchor factual proof cleanly (early bedrooms, screenshots of a creator's first upload, news headlines, milestone posts). | `scripts/fetch_media.py image` + inspect via `read_file` vision! |
| **2. Short Fair-Use Video Clips** (`<= 7.0s` MAX, muted!) | Real moving proof (a tiny `3–6s` slice of their first video or iconic clip) — **NEVER long continuous clips** or you risk a YouTube strike. | `scripts/fetch_media.py clip --start ... --duration 5` (hard cap `<=7s`, inspected via `*_inspect.png`) |
| **3. Speculative Minecraft Reenactment ("After Turning Off the Camera")** | Fresh 3D storytelling showing what photos don't show: young Jimmy grinding on `DeskComputer` playing Minecraft, tossing bad video ideas in a chest, walking past doubting friends, or watching the sub counter fly (`hud`). | `Stage` (`bedroom`, `street`, `arena`, `studio`) + `ShotBuilder("story-time")` + verified subject skin (`assets/skins/wide/<subject>.png`) |

---

## Start Command

```bash
npm run new -- "The Story of MrBeast" --topic story-time
```

This creates `projects/the-story-of-mrbeast/` (including `media/`), sets **`1920x1080`** in `anim/project.json` and `src/Root.tsx`, and gives you a starter template.

---

## Mandatory 6-Step Production Loop (Friendly to Weak & Strong Models)

1. **Gather Real Facts, Skins & Media First (`RESEARCH-AND-MEDIA.md`):**
   - Run `python3 scripts/fetch_media.py search-yt` and `search-wiki` to confirm real dates, upload titles, view milestones, struggles, and turning points (**never invent fake history**).
   - Fetch verified photos (`fetch_media.py image`), **short `3–6s` muted fair-use clips** (`fetch_media.py clip`), and real Minecraft skins (`fetch_media.py skin mrbeast MrBeast`).
   - **Visually inspect EVERY image and `*_inspect.png` via `read_file`** to ensure era accuracy and zero weird/wrong clips!
2. **Write the 9–15 Min Visual Script (`SCRIPT.md`):**
   - Structure in **5 gripping Acts (`~85–125` crisp `[NN]` beats, `540–900s`)**: don't rush turning points AND don't drag out boring lists. Pair every factual beat with either a photo/clip OR a concrete Minecraft "behind the scenes" visual moment!
3. **Build Distinct Sets & 3-Layer Shots (`SHOTS.md`):**
   - Stage **3–5 distinct locations** (`bedroom` with `DeskComputer`, `street`, `studio`/`arena`, `alley`/`void`).
   - Pass `media=[{"kind": "image"|"video", "src": "...", "layout": "card"|"fullscreen"|"split-right", ...}]` into `ShotBuilder.add_shot(...)`. Never lock onto a front-facing talking head!
4. **TTS, Word Alignment & Multi-Chapter Mix (`SOUND.md`):**
   - `npm run tts -- <slug> && npm run narration -- build <slug> --require-alignment`
   - Mix `explainer_bgm_loop.wav` -> `up_sad.m4a` (struggle act) -> `up_happy.m4a` (breakout) (`npm run sound -- build <slug>`).
5. **Stage, Preflight (Anti-Strike Gate) & Stratified Smoke Audit:**
   - `nice -n 15 npm run stage -- <CompId>` (`preflight.py` checks fair-use `<= 7.5s` clip cap, muted audio, hybrid ratio, Law 1/2/12, zone variety!)
   - `nice -n 15 ionice -c3 npm run smoke -- <CompId> --quick` (samples `16` keyframes across all chapters + media cutaways; or use `--shots=...` for key beats) and inspect every `out/smoke/<slug>/sheet*.png` with `read_file`.
6. **16:9 Thumbnail (`1920x1080`) + `npm run ship` + GitHub Render:**
   - Generate `thumbnails/thumb_<slug>.png` via `scripts/thumbnail.py` (`1920x1080`).
   - Pass `npm run ship -- <CompId>`, push to `main`, and run `.github/workflows/render.yml`!
