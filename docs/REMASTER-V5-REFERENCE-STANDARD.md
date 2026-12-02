# Director Standard — Framing Diversity, Acting & Micro-Motion

> Read `MASTERPROMPT-01.md` and `AGENTS.md` first, and study approved reference films before writing scenes.

## 1. Distance Follows the Subject (Close-Ups Are Encouraged)
- **Intimate face / reaction shots (`cam.push`, `cam.front`)**: **`dist: 2.2–3.5m`** (`to: dist - 0.5..0.7m`, `fov: 36–42°`) so faces fill 60–80% of 9:16 frame height.
- **Two-shots & dialogue (`cam.twoShot`, `cam.ots`)**: **`dist: 3.0–4.8m`**.
- **Wide establishing / 3D signs & crowds (`cam.push`, `cam.truck`, `cam.orbit`)**: **`dist: 5.5–12.0m`**.
- Never push every shot out to 6–9m; that shrinks actors to 30% of frame height and turns the film into a slide deck.

## 2. Purposeful Camera Motion (No Metronome Sweeps, No Dead Tripods)
- A subtle **`0.4–0.7m` push-in** on a great acted close-up is real directing — `direction-report.mjs` only flags dead tripods (`<0.25m` travel AND `<2.5°` pan).
- **No two shots in a row should look alike**: mix `cam.push`, `cam.orbit`, `cam.truck`, `cam.ots`, `cam.dollyZoom`, `cam.track`, and varied `pitch`/`ease` instead of repeating identical `cam.sweep` arcs.
- **Micro-motion defaults on**: `Camera.tsx` applies a subtle `handheld: 0.01` baseline automatically (pass `handheld: 0` to lock). Add `impacts: [{ at, amp, dur }]` and `shake: 0.015..0.03` on slams, bursts, landings, and chases.

## 3. Acting Verbs & Locomotion (No Pose-Spam)
- **Locomotion gate**: At least 20% of shots must show real A→B movement (`moveBetween` / `walkSegment` with `animDistance`).
- **Pose-spam cap**: Budget `cheer`, `wave`, and `point` to **≤3 each per film**. Use expressive verbs (`talk`, `hold`, `reach`, `guard`, `scared`, `cower`, `shrug`, `laugh`, `leanOver`, `creep`, `stagger`, `lie`) and blend poses on exact spoken words (`wordAt()` + `blendTo`/`blend` + `lookAt`).

## 4. Audio & Pacing
- Free `edge-tts` (`en-US-GuyNeural`, `--gap 0.10` tight flow—use `wait 0.35` only on major reveals; `+3%` InThisTown / `+0%` Explainer / `-2%` ServerLore).
- Audible BGM (`gain: -12` Explainer/InThisTown, `gain: -11` ServerLore).
- **Zero `hud.banner` slide headers** on narrative shorts; let 3D action, close-up faces, and captions carry the story.
