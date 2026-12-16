# Review — In This Town, the Well Gives Back Everything

**Channel:** in-this-town · 1080x1920 · 39 shots / 39 cues · 284 words
**Composition:** `InThisTownTheWellGivesBackEverything` (registered in `src/Root.tsx`)
**Premise (shot card):** In this town the well gives back whatever you throw in.
A kid throws away Lina's red scarf after a cruel joke, finds it back on the stones
at dawn three mornings running, and only stops throwing it away when Lina finds him
on the fourth night and wraps it round his neck herself. Closing line: *"But sorry
had to come from me."* Hook lands on cue 01 (8 words, well + hero framed, sun day).

## Shot map

| Shots | Set | Beat |
|---|---|---|
| 01–04 | scene-day | the rule: the baker's stale bread comes back on the rim |
| 05–09 | scene-day | the gift at Lina's east doorstep: folded, handed over, carried to the well |
| 10–12 | scene-night | cold night: humming, the mocked tune, the fight, she walks east |
| 13–16 | scene-night | alone: scarf held, first throw, listening, quiet dark water |
| 17–19 | scene-day | dawn 1: scarf on the stones, wet/cold/red, wrung out twice |
| 20–22 | night/day | thrown again; dawn 2; hidden under his coat walking west |
| 23–25 | night/day | third throw harder; dawn 3; laughed once, then felt small |
| 26–29 | scene-night | fourth night: Lina finds him, both lines spoken (talk keyed) |
| 30–33 | scene-night | east street: scarf taken back, wrapped round his neck, stop throwing it away |
| 34–37 | scene-day | that winter: worn daily, past the well smiling, baker waving with bread, shoulder bump |
| 38–39 | scene-day | closing wide at the well + the sorry line, patChest, fadeBlack |

## Gate (preflight / gate)

- `preflight.py in-this-town-the-well-gives-back-everything`: **0 FAIL, 2 WARN**
  (run on the owner box, static pass only — no local TTS, no local render, per owner rule).
- Fixes made during the build (`fix`/`rework` log): hook reworded to land the twist
  word inside the first two cues (`HOOK_NO_TWIST`); night fight segment re-staged so
  shots 10–16 no longer camp one 10 m zone for 7 shots (hero steps south to listen,
  shot 15–16); segment A restaged profile-style at the well (baker west facing east,
  hero east facing west) so no actor faces away from the south camera
  (`BACK_TO_CAMERA`); shot 22's west walk rerouted via the street lane at z=4.6
  (GH preflight caught the straight path clipping the campfire block at [-3,0,2]:
  `INSIDE_BLOCK` — fixed and re-dispatched); the turn (30–33) relocated to the east street as a declared
  `_scene` cut, breaking the well-zone streak and putting the handoff/wrap in a
  clean two-shot; backward-arm present on the closing wide replaced with a wave.
- `check_props` (zod schema) could not run in this checkout (no `node_modules`);
  GitHub Actions runs `npm ci` before staging, so the full prop schema check runs there.
- Render dispatched on GitHub Actions only (`.github/workflows/render-with-tts.yml`:
  Edge TTS + forced alignment + sound mix + stage + full render on the runner).
  The owner machine rendered nothing and synthesized no voice.

## Frames / smoke / sheet inspection

- Frames were **not** rendered on this machine (owner rule: no local Chromium renders;
  laptop stays idle). No smoke sheet exists locally by design.
- After the GitHub render completes, frames will be extracted from the finished MP4
  and every shot checked start/mid/end against `narration.md` before the link is
  handed over; any mismatch gets a `fix` + re-render on GitHub, never a local render.

## WARNs kept, and why

1. `[22] …promises a physical change (hidden)…` — kept: cue 22 is animated with the
   scarf held tight to his chest (`patChest`) while he walks west; the hiding reads
   on screen. The warn is a keyword heuristic (`hid`), not a missing animation.
2. `[30] …promises a physical change (taken)…` — kept: cue 30 is a real
   `ShotBuilder` handoff (present + reach + item flight + held switch hero→Lina).
   Again the keyword heuristic, not `believe me bro` narration.
3. `prop schema check unavailable (zod)` locally — environment only (no `node_modules`
   on this box); covered by CI `npm ci`.

## Self-review (four questions)

1. **Mute test:** muted, a stranger still gets it — bread thrown in the well is back
   on the rim at dawn (pickup), a red scarf changes hands, a fight turns a friend
   away, the same scarf is in the well / back on the stones three times, the friend
   returns, speaks, takes the scarf and puts it round his neck, and the pair walk
   past the well together smiling. Every turn has a visible frame.
2. **Three key lines at their word:** scarf rests on the rim from frame 0 of 17/21/24
   (before `@scarf`/`@lay`/`@came`); the drops fire on `@threw` in 03/14/20/23 with a
   real item flight into the water; the wrap lands on `@wrapped` in 31 with the held
   switch at `@wrapped+12`.
3. **WARNs:** listed above — both physical-change warns are animated changes, kept
   deliberately; the zod warn is local-environment only.
4. **Watched the finished file?** Not yet at the time of writing — the render runs on
   GitHub Actions (owner rule). This section is updated after the finished MP4 is
   watched frame-by-frame; no link is handed over cold.
