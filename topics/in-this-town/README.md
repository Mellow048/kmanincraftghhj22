# In This Town — Minecraft storytime

A kid tells you about the strange town he grew up in, the one rule nobody would explain, and what happened when he
broke it. One to three minutes. First person, a fast voice with no pauses, continuous Zack D camera locking onto spoken
subjects, one word of caption at a time (`y: 0.715`), [`InThisTownMusic.aac`](../../assets/music/InThisTownMusic.aac) and sound effects under all of it, and a last line that turns the first line upside
down.

**It is never a 20-second short.** Keep new films `60–176s` (`178s` max ceiling under Shorts 3:00 cap).

## Start here

```bash
npm run new -- "In This Town, Nobody Rang the Bell" --topic in-this-town
```

That scaffolds `projects/<slug>/` with `wide/itt_red`, `InThisTownMusic.aac`, `cameraStyle: "in-this-town"`, and continuous `cam_director.py` framing. Follow [`CAMERA-CHOREOGRAPHY.md`](../../docs/retention/CAMERA-CHOREOGRAPHY.md) and [`DIRECTING.md`](../../docs/retention/DIRECTING.md) from premise to still inspection.

## Approved references

All owner-approved references live in [`reference/README.md`](reference/README.md):

| Film | What to study |
|---|---|
| [`reference/monster-village-part-1/`](reference/monster-village-part-1/README.md) | **20k+ hit #1**: Premise legible on daylight Frame 0, recurring clues, dynamic stakes (`175s`). |
| [`reference/creeper-parents/`](reference/creeper-parents/README.md) | **20k+ hit #2**: Vanilla mob rules driving visual comedy and tall vertical framing (`100.4s`). |
| [`reference/enderman-parents/`](reference/enderman-parents/README.md) | **20k+ hit #3**: Tight opening question, baby-basket origin, clue callbacks, silent reveal (`105.6s`). |
| [`reference/nobody-can-touch-me/`](reference/nobody-can-touch-me/README.md) | **Current `McShort` Benchmark (Video + Full Source)**: Nether Piglin bastion, `wide/itt_red`, zero cast popping, distinct zones per beat (zero scene reuse), 3-block cobblestone raid, golden chestplate payoff (`86.9s`). |

Copy how they are **built**. Never copy what they **tell**: no premise, sentence, joke or twist from a finished film
goes into a new one.

## What the Owner Wants / Doesn't Want / Loves (In This Town v9+ Standard)

- **Loves:** Real vanilla Minecraft mechanics driving both sight gags and the twist (Piglins ignoring gold & bartering, Iron Golems, Endermen eye contact), protagonists discovering the loophole themselves, distinct zones per beat, real 3D armor pieces & props, and multi-layer emotional + comedic payoffs.
- **Wants:** Premise on screen in Frame 1, bright crisp streets/nether bastions, continuous lighting, wide 9:16-safe two-shots (`two_shot`), `InThisTownMusic.aac` leveled warmly at ~`-16` gain with **0 buried SFX**, strict `<= 2:58` ceiling, and visual still audit before cloud dispatch.
- **Doesn't want:** Cast popping (`CAST_POP` enable/disable mid-take), scene reuse (`SCENE_REUSE` repeating coordinates across beats), static talking mannequins, **camera stuck behind the kid's back hiding the spoken villager/clue**, **subjects revealed only AFTER the narrator names them**, or buried SFX.
- **Narration-Camera Sync Rule:** Follow [`CAMERA-CHOREOGRAPHY.md`](../../docs/retention/CAMERA-CHOREOGRAPHY.md). Never jump-cut every line (`"continuous": true`, `"maxCuts": 1`), never freeze the camera, never bend arms backward (`BACKWARD_ARM`), lock `"compose": {"see": [...]}` + `mcq.py gate` (`0 FAIL`), and sync word-level SFX in `sound.json`.

## Reading path

1. **After routing to this topic in [`AGENTS.md`](../../AGENTS.md), read [`MASTERPROMPT.md`](MASTERPROMPT.md) first**, then [`OWNER.md`](OWNER.md) and this topic guide.
2. **Study [`reference/README.md`](reference/README.md)** (especially [`reference/nobody-can-touch-me/`](reference/nobody-can-touch-me/README.md) for current `McShort` `sets/` + `anim/build_autokey.py` patterns).
3. **For production stages**, use [`SCRIPT.md`](SCRIPT.md) for story writing, [`SHOTS.md`](SHOTS.md) for visual rhythm, and [`SOUND.md`](SOUND.md) for `assets/music/InThisTownMusic.aac` audio mixing.

## What changes from the base rules

These apply to a film that declares `topic: "in-this-town"`, and to nothing else.

| Requirement | In This Town Standard |
|---|---|
| Length | `60–176 s` (**never over `178 s`**, YouTube Shorts cap is `3:00`) |
| Camera | Continuous `cam_director.py` flight (`"continuous": true`, `0–1 cut max`), zooming tight onto faces and named props |
| Narration | Past tense, first person, plain 9-year-old sentences (~220–265 WPM, pauses `<= 0.43 s`) |
| Captions | `mc-pixel` bitmap (`y: 0.715`, uppercase) |
| Opening & Ending | First three words `"In this town,"` over living world -> final line turns the opening upside down + story CTA |
| Music & SFX | [`assets/music/InThisTownMusic.aac`](../../assets/music/InThisTownMusic.aac) (`gain: -16`) + ambient beds + `>= 40` word-synced SFX/min (`scripts/sound.py`) |
| Thumbnail | Full-bleed captionless 3D confrontation/rule frame + top 2-line `white` / `red` pixel title + HUD nametag pills (`scripts/thumbnail.py`, never AI image gen) |

## The short cut: one to two minutes

The owner may ask for a shorter film ("keep it short like 1 min to 2 minute max"). That is a **cut** of this topic,
not a different topic. A film takes it by adding one line to `defineFilm`, next to `topic`:

```ts
topic: "in-this-town",
cut: "short",
```

`npm run check` then holds the film to `cuts.short` in `topic.json` in place of the topic's length and word count.
Nothing else changes.

| | Full film | Short cut |
|---|---|---|
| Length | 150–176 s, **never over 178 s** (strict rule) | 60–118 s, **never over 120 s** |
| Words | 640–770 | 250–520 |
| The floor, for both | Never under 60 s or 250 words. Under that it is not a short film of this topic; it is a different kind of video, and `npm run check` fails it | the same |
| Beats | 18 | About 14 |
| Shots | 80–95 | 35–65 |
| Pace, shot length, captions, first line, last line | as in the table above | the same |

What to keep, and what to drop from the 18 beats of `SCRIPT.md`:

- **Keep:** the hook, the mysteries, the tour, the itch, the elder's rule, the decision with its planted question,
  one funny failure, one success, the friend, the edge, the act, the wait, the reveal, the button.
- **Drop first:** the adults' sensible reasons (beat 5), the tease (6), the price (11), the packing (12), and the
  friend's two lines of dialogue (13: he can act instead of speak).
- **Do not drop:** anything that is paid back at the end. A short cut has less room, so every planted thing has to
  come back. Write the table of what is planted and where it pays off before you cut a line.

The tour and the edge shrink in words, not in number of pictures: they are where the film is fastest.

The first film in this cut is `in-this-town-same-face`: 14 beats, 57 shots, 441 words, 1:45.

## What makes this kind of video work

The evidence for each line is in `SCRIPT.md` and `SHOTS.md`.

1. **The title is the first sentence.** "In this town," plus one impossible fact, said over the teller's face.
2. **Questions before answers.** Three open questions in the first 11 seconds.
3. **A tour before a problem.** 23 seconds of how the town lives, all of it things you can point a camera at.
4. **The wish is a question.** "What was down there?" The viewer stays to get the answer, not to see a goal reached.
5. **The answer is planted.** The teller asks, out loud, the question whose answer is the twist, 90 seconds early.
6. **Try, fail, try again.** One cheap funny failure, then one attempt that works.
7. **Slow down at the edge.** The moment before the act gets the most words of any beat after the tour.
8. **Picture, then explanation.** The reveal is one short sentence about what he saw. The reason comes second.
9. **A new picture every two seconds.** 87 shots, 8 words each. Every shot is moving.
10. **The ending rewrites the beginning.** The prison was a shelter. Then four words, and it is over.

## Work order

1. `npm run new -- "In This Town, …" --topic in-this-town`.
2. Write the premise as four sentences: *In this town, X. Nobody would explain rule Y. I broke it. Y was really Z.*
   If Z does not change what X means, you do not have a story yet.
3. Write `src/videos/<film>/narration.md` to the beat sheet in `SCRIPT.md` (18 beats, or about 14 for the short
   cut). One line of script per shot.
4. `python3 scripts/narration.py build <film> --estimate`. Fix length and rhythm now, while it is only text.
5. **Get the script approved by the owner before anything is built.** Then record one clip per `# clip` line and
   run `build` again without `--estimate`.
6. Lay out the town in zones in `world.tsx` with the pack's places, and build the one new place this story needs.
   Then the scenes: one `sceneN.tsx` per beat, one shot per script line, cast from the pack through `kit.tsx`.
   Each shot has a `cam.*` move, a `note` and a `stage`.
7. `npm run typecheck && npm run check`.
8. One still per shot (`npm run shots -- <film>`), read as a contact sheet, fixed, and looked at again. Expect
   three or four passes.
9. **The sound** ([`SOUND.md`](SOUND.md)): `python3 scripts/sound.py draft <film>`, write the sheet shot by shot,
   `python3 scripts/sound.py build <film>`, read the report, and point `film.tsx` at the mix.
10. `npm run typecheck && npm run check` again, then the render. The render policy in `AGENTS.md` applies.
11. Hand it over with what you could not judge: the sound was measured, not heard.

`npm run check` tells you where you are at every step: which script line has no shot yet, whether the timing is
still an estimate, and whether the mix is older than the script.

## Folder guide

| File / Folder | Purpose |
|---|---|
| `OWNER.md`, `MASTERPROMPT.md` | Owner preferences and creative rules |
| `SCRIPT.md`, `SHOTS.md`, `SOUND.md`, `WHY-IT-WORKED.md` | Writing, visual rhythm, audio, and 20k-hit breakdown |
| `reference/` | Approved MP4 references + `nobody-can-touch-me/` full `McShort` source code |
| `../../assets/music/InThisTownMusic.aac` | Mandatory Town BGM track (`sound.json` -> `"track": "assets/music/InThisTownMusic.aac"`) |
| `../../assets/skins/wide/itt_red.png` | Canonical main character skin (`wide/itt_red`) |
