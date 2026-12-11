# Direct the short, not the camera rig

Read [`MASTERPROMPT.md`](../../topics/in-this-town/MASTERPROMPT.md) and the chosen topic first. For **In This Town**, the [owner's notes](../../topics/in-this-town/OWNER.md) and [reference index](../../topics/in-this-town/reference/README.md) are the standard.

## Before the script: pick the comparison

Open the actual reference video, its analysis page, or [`nobody-can-touch-me/source/`](../../topics/in-this-town/reference/nobody-can-touch-me/README.md) for current `McShort` examples. Write down **one thing the audience can see** and **where your film needs to do that job**. Don't import its plot.

| If the problem is… | Study this | Decision it should change |
|---|---|---|
| “I don't know what I'm watching” | [Monster Village Part 1](../../topics/in-this-town/reference/monster-village-part-1/README.md) & [`CAMERA-CHOREOGRAPHY.md`](CAMERA-CHOREOGRAPHY.md) | Put the exception and the rule in one vertical picture. In *Monster Village* the monsters become *his family*, not a catalogue of mobs. What is already happening on frame 15 of yours? |
| “It looks like PNGs” | [`CAMERA-CHOREOGRAPHY.md`](CAMERA-CHOREOGRAPHY.md) & [`nobody-can-touch-me/`](../../topics/in-this-town/reference/nobody-can-touch-me/README.md) | Show the wind-up, the distance crossed, the event and the consequence (`acts`, `walk`, `expr`). Give the witness a reaction. |
| “It drags, even with fast cuts” | [`CAMERA-CHOREOGRAPHY.md`](CAMERA-CHOREOGRAPHY.md) & [Enderman Parents](../../topics/in-this-town/reference/enderman-parents/README.md) | Let a spoken reason have its own picture; let a planted prop come back with a different meaning. Payoff first, CTA after. |
| “The lighting went missing” | [`STYLE.md`](STYLE.md) & [`topics/server-lore/README.md`](../../topics/server-lore/README.md) | Separate the face, the clue and the background using `shader` rigs (`explainer-clean`, `server-shaders`, `default`). |

## Stage the verb, then place the lens

For each beat, name the **cue/word**, who starts the action, what changes on screen, and who sees the result. Inspect [`demo/build_demo.py`](../../demo/build_demo.py) and [`nobody-can-touch-me/source/anim/build_autokey.py`](../../topics/in-this-town/reference/nobody-can-touch-me/source/anim/build_autokey.py) for grounded `autokey.json` staging.

- Block in metres on the real set. Share origin, dimensions and floor height between `world.tsx` and the marks. Pass the zone's solid boxes to `blockedRoute(label, marks, solids, {radius, height})` **outside** the stage callback. It checks complete straight segments, not just endpoints. A mark on the floor/tabletop is contact; a leg of the route through the table or wall throws with its name. Leave clearance for scaled bodies, door jambs, carried props and the lens.
- Spread **that same route** into `<Hero {...route(p)} animation="walk" plantFeet />`: position, facing and metres travelled stay together. `plantFeet` adjusts hip height to put the lowest shin or shoe on the actor's local floor. Don't ground a jump or a seat this way. For a doorway use separate solids for posts and lintel, not one sealed wall; for multiple floors use the correct height. It isn't a physics engine. It cannot see unlisted scenery, swinging limbs, another moving actor or a spline you drew instead of the checked route. Inspect those contacts from the side.
- Shoot **relationships**, not a recipe list. Keep the hand and the thing it reaches for inside the *phone* frame. Track feet past a stationary landmark to show travel. Reverse for the reaction without teleporting either participant. An orbit with no reveal is decoration; three pushes can be three distinct pictures. Compare adjacent shots by subject, size, side, height, screen direction and what information is new. Keep Explainer's continuous flight instead of imposing hard cuts on it.
- Tie the reach, glance, recoil or object transfer to `wordAt(cue, word)`. For a cut inside a line, subtract its `cut` offset from cue-local seconds. Parent held items to the hand; show the handoff. For a photograph or a held breath, a locked camera can be exactly right: use `locked: true` and say why in `note`. A nominal move with identical endpoints is a delivery issue on new cut-based films. Clock noise, idle sway and handheld wobble do not tell a story on their own.

## Captions, sound and shaders

1. `python3 scripts/narration.py build <film> --estimate` is for layout **only**. Once recorded, use `python3 scripts/narration.py build <film> --require-alignment` (NumPy, ffmpeg and PocketSphinx). If the aligner misses a word, fix the pronunciation, transcript or clip. Strict mode stops before replacing the track/clock; don't shift the entire caption track to hide one bad clip. `--lead` changes **cuts**, not word onsets.
2. New builds record `wordTiming` and each clip's method. A legacy `estimated: false` can still contain a guessed clip. New starters use `captions: { words: timing.words, y: 0.72, motion: "on-beat" }`: one outlined word, nearest onset frame, a short scale/lift accent, then release for silence. Competing onsets each get a frame; no words are dropped. Don't key captions off scene time, CSS or a fresh transcription of the mix. Rebuild the mix after any voice/timing change.
3. New narrated films start with `post: { shaders: true }`. The outdoor sky comes from the look; the post chain adds bloom → output transform → shafts/grade. `post.bloom` alone controls glow props, **not** this chain. Keep the ink around letters legible, the lead's colour distinct, and light sources brighter than ordinary surfaces. Start by adjusting the set, key and practicals; don't turn an approved old film into a shader test.

## Rehearse cheaply; review the actual delivery

```sh
npm run typecheck && npm run check                       # all sources, skins, and voxel sets
python3 scripts/stage_composition.py <slug>              # build autokey -> stage sets -> run mcq.py gate (0 FAIL)
python3 scripts/mccheck/mcq.py gate <slug>/short -v      # re-verify camera bounds, SEE, BACKWARD_ARM, CAST_POP
```

`ERROR` is a broken clock/contract. `DRAFT` means a work print can be rehearsed, not signed off. `LOOK` names a cue and frame to inspect. Five samples of unchanged props might drive a child rig with its own clock. Changing props might all be off screen. Neither is a retention score. The render workflows use `--pre-render`: unfinished cuts fail. An otherwise complete legacy recording with mixed clip timings gets a `LOOK` rather than a forced remix; remastered starters/new timing files do not get this exception. An explicit `--final` is strict on any narrated film. An untouched archive keeps its caption style. If you rebuild its clock with this pipeline, the new cut must also use `on-beat` captions and the shader chain for delivery. After changing the framework, run `npm run test:direction`; it also scaffolds the narrated topic starters in a temporary directory.

**With render permission** (never burn the owner's laptop): use `npm run shots -- <film> --only 1. --at 0.1,0.5,0.9`, or `--frames 42,43,47` for exact film frames. Inspect at phone size: frame 0/15, neighbouring cuts, and 3–5 frames **inside** each important action. Can you point to the approaching hand, the instant of change, the feet on the ground and the reaction? Does a wall hide the face or sever a carried item? Fix the mark or lens, then recheck the same frames.

Finally play the **rendered MP4** at speed, first muted, then with sound. Check consonant/word onsets in the opening, a fast line, a clip join and the last beat. Listen for buried speech, wrong effects and audio offsets. Record the reference, cue/frame, fault, fix and what you actually watched/heard in the film's review. If playback or listening wasn't possible, say so; a hash, timing report or contact sheet isn't a listen. The owner's approval and actual audience analytics are separate from all these checks.

> [!CAUTION]
> **AGENT ALERT — BAN Narration-to-Video Mismatches (100/100 Frame Qualification Gate Before ANY Render):**
> 1. **Do NOT render if every frame does not qualify 100/100 against the narration:** Before dispatching a full or partial render, inspect every planned/smoke frame (`scripts/preflight.py --strict`, `mcq.py gate`, and contact sheets) against `narration.md`:
>    - **Focus on Places & Objects Named:** When narration refers to places or objects (e.g., *golem*, *forest*, *trees*, *chest*, *lanterns*, *wall*, *bridge*), the camera MUST focus on **that place or object** (`subject={"at": ...}` or `sub_shots` synced to `@word`), NOT stay locked on a person/narrator!
>    - **Multi-Object Lists = Wide/Group Shot (Never Frantic Jumping):** When many items/objects are mentioned together (e.g., *"fish, coconut, house"*), do **NOT** jump the camera crazily between tiny targets — use a **wide or group shot** (`wide`, `subject={"targets": [...]}` / `{"box": [...]}`) showing **every object together at once** (especially when small), choosing whichever framing works best for the scene.
>    - **Show Every Named Action & Prop:** Named actions and items must visibly animate (*"opened a chest"* -> keyframed `ChestSpec.open`; *"stole lanterns / ingots"* -> visible held lantern/ingots + pickup/removal; *"crouch"* -> genuine `sneak` torso lean; *"stared at the smoke"* -> actor faces smoking `fires`, not the camera!). Never use `carry` without `baby` (it crosses empty arms inward!).
>    - **Custom Micro-3D Props Over Blank Cubes:** Never represent recognizable everyday items (PC monitor + broken keyboard, toilet, etc.) with blank 1m cubes — use custom micro-3D R3F props so viewers recognize them instantaneously.
>    - **Fix & Verify First:** If any shot or frame fails 100/100 narration-to-video qualification, **DO NOT render** — fix it and re-verify `0 FAIL` first.
> 2. **Fast Patch-and-Glue Rule (DO NOT re-render the whole film for localized fixes):**
>    - When only specific timestamps have mismatches (e.g., `0:00–0:54` failed while `"The owner froze"` -> end was already good), **DO NOT waste time re-rendering the entire 2,000+ frame composition!** Keep `narration.md` & untouched shot ranges unchanged, render **ONLY the fixed frame range(s)** via `render.yml` `frames` input (`--frames 0-1694` or `0-1694,2102-2317`) or `render-one.yml`, and splice the patched clip(s) back onto the existing MP4 + clean audio track in seconds with [`scripts/patch_glue.py`](../../scripts/patch_glue.py).

## Thumbnail Production (Deliver Video + Thumbnail Together)

Every short deliverable should ship with a matching `1080x1920` Shorts thumbnail saved in `thumbnails/` built **strictly inside the Minecraft framework** via [`scripts/thumbnail.py`](../../scripts/thumbnail.py) (`npm run thumb`) — **never AI image generation**:

- **Clean Base Frame(s):** `scripts/thumbnail.py` passes `--props '{"captions": []}'` to Remotion (`--scale=1 --gl=swangle`) so animated word-pop captions are stripped out cleanly, leaving only crisp 3D characters, shaders, props, and world oak signs. You can also pass `--raw` / `--top-raw` + `--bot-raw` to iterate typography & badge layout instantaneously without re-rendering WebGL.
- **Channel Styles:**
  - **`in-this-town` (`--layout full --pos top`):** Dramatic hook or guard confrontation frame + bold 2-line `white` / `red` pixel headline + authentic Minecraft nametag/stat pills (`NO GOLD!`, `DANGER!`).
  - **`server-lore` (`--layout split`):** Two-panel horizontal contrast split (top warm SMP mystery/trap vs dark IRL secret/heartbreak below) divided by a `#000000` center bar with crisp 2-line `white` / `red` pixel title (`BOXED / EVERYONE IN`).
  - **`explainer` (`--layout full`):** Bright `explainer-clean` hook/metaphor frame placing the 2-line title (`top` or `bottom`) in clear space away from Felint's head and glowing oak signs, plus one readable HUD pill (`WHY AM I HERE?`, `LOCKED!!`).
- **Always Visually Inspect the Output PNG:** Verify zero text clipping over glowing oak signs, character faces, or HUD badges before handing off both the video link/file and thumbnail path.
