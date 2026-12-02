# Directing Cheatsheet (20k-Hit & Phone-First Standard)

Follow these **6 rules** so your short feels like a real 3D Minecraft film (like *Monster Village*, *Same Face*, and *Four Tiny Dads*) instead of a distant PowerPoint deck.

---

## 1. Frame Close for Phones (NO 7–11m Slide-Deck Shots!)
- **Close-ups & reactions (`cam.front`, `cam.push`):** `dist: 2.0–3.5m` → `to: dist - 0.5..0.7m`, `fov: 38–42`.
  - When shooting close-ups with `pictureCheck: true`, declare a **face/upper-body `ShotSubject`** (`center: [0, 1.25, 0], size: [0.52, 0.54, 0.48], body: [0.27, 1.48]`) instead of a full-body box—never back the camera out to `7–11m` just to fit feet into a reaction shot.
- **Two-shots & props (`cam.twoShot`, `cam.ots`):** `dist: 3.0–4.8m` (stagger characters in depth `z`, not wide side-by-side).
- **Wides & crowds (`cam.push`, `cam.truck`):** `dist: 5.2–7.5m` (reserve `8m+` strictly for huge armies/dragons/panoramas).

## 2. Continuous Camera Glides (NO `outExpo` Snap-and-Freeze!)
- **Track moving actors (`on` → `onTo`):** When a character walks or runs, move the camera target (`onTo`) with them (`cam.push({ on, onTo, dist, to, ease: "inOutSine" })` or `cam.track`).
- **Use `inOutSine` or `inOutCubic`** on shots `> 0.85s`. Reserve `outExpo` / `cam.whip` strictly for fast whip turns `<= 0.85s`.
- **Add subtle life:** `arc: 0.25..0.4` and `handheld: 0.012` keep glides organic.

## 3. NO PowerPoint Slide Headers (`hud.banner`)
- **Do NOT put `hud: { banner: { text: "..." } }` on narrative shots.** Story shorts (`InThisTown`, `ServerLore`, `Stories`, `WhatIf`) tell the story through 3D acting, faces, props, and word captions—never slide titles.
- Reserve `hud` strictly for diegetic Minecraft UI (`hud.clock`, `hud.counter`, `hud.checklist` when an Explainer actually needs it).

## 4. Physical Minecraft Acting, Not Talking Mannequins
- Put the **premise on screen in Frame 0** (like a kid surrounded by monsters, or a kid with a different face).
- Use `moveBetween(from, to, t, start, end)` in at least **25% of shots** so characters physically travel A → B.
- Time reactions, reveals, and `blendTo` pose transitions to exact spoken words with `wordAt(cue, word)`.
- Keep animation speeds natural (`time={t}` — never spam `fastClock(t, 2.2)` on idle/talking characters or abuse `wave`/`cheer`/`point` >3 times).

## 5. Tight Voice Flow (Zero Dead-Air Gaps)
- **NEVER use `--gap 0.42`.** Dead silence between beats kills Short retention.
- Use `--gap 0.10` (tight, natural flow matching the 20k hits), and only add explicit `wait 0.35` on a single major twist in `narration.md`:
```bash
python3 scripts/tts.py <slug> --voice en-US-GuyNeural --rate=+0%
python3 scripts/narration.py build <slug> --require-alignment --gap 0.10
python3 scripts/sound.py draft <slug> --force
python3 scripts/sound.py build <slug>
```
*(Rates: `+0%` Explainer, `-2%..+0%` ServerLore, `+2%..+3%` InThisTown. BGM gain `-12` to `-13`, `0` buried SFX.)*

## 6. Pick the Right World & Verify Before Rendering
Never reuse `<VillageStreet />` for every video. Use the topic's biome/SMP/IRL maps (`<PlainsVillageMap />`, `<DarkOakVillageMap />`, `<CherryCabinMap />`, `<TropicalIslandMap />`, `<SpawnHubMap />`, `<ComputerRoomMap />`, `<IslandBridge />`, `<SchoolCampusMap />`, etc.).
```bash
npm run typecheck && npm run check && npm run test:direction && npm run rehearse -- <slug> --final
```
