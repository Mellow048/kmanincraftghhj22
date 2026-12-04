> **Optional outside comparison:** [`docs/COMPETITOR-STUDY-NEVER-WALK-ALONE.md`](../../docs/COMPETITOR-STUDY-NEVER-WALK-ALONE.md) studies one video from another channel; its 1.47s cadence is not an In This Town target. For the three channel hits, follow the evidence-based route in [`AGENTS.md`](../../AGENTS.md#evidence-based-route-for-the-three-20k-hit-references) and [`20k-hits/README.md`](../../20k-hits/README.md).

# In This Town — Minecraft storytime

New shorts use the [picture gate](../../docs/PICTURE-GATE.md). Keep `pictureCheck: true`, key the essential on-screen action in each shot, and rehearse before the approved cloud preview.

A kid tells you about the strange town he grew up in, the one rule nobody would explain, and what happened when he
broke it. One to three minutes. First person, a fast voice with no pauses, a new picture about every two seconds, one
word of caption at a time, music and sound effects under all of it, and a last line that turns the first line upside
down.

**It is never a 20-second short.** A film that carries this name and is built to the base rules has been rejected
twice ([`reference/moon-20-seconds/`](reference/moon-20-seconds/README.md),
[`reference/monster-egg-v1/`](reference/monster-egg-v1/README.md)). `npm run check` now fails one.

The format is modelled on one Roblox video the owner supplied, "In This Town, Everyone Lived In A Treehouse"
([`reference/treehouse/`](reference/treehouse/README.md)). We make the same **kind** of video out of Minecraft blocks.
We do not copy its story, its sentences or any Roblox asset.

## Start here

```bash
npm run new -- "In This Town, Nobody Rang the Bell" --topic in-this-town
```

That gives you a film folder made from this topic's starter ([`template/`](template/)): a script page to fill in, a
`kit.tsx` wired to the pack, a town to change, and a three-setup blocking study: reach, walk around the table, reverse for the consequence.
It does not give you a story. Follow the [directing pass](../../docs/DIRECTING.md) from reference to phone-size review.

Using Monster Village Part 1? Open [its director’s readme](reference/monster-village/NEW-SHORT.md) **before pitching**. Bring back a time in that cut and a different action in yours, not its family or its raid.

## The reference film, and the other films the owner approved

**`in-this-town-same-face`, "In This Town, Everyone Had the Same Face Except Me"** is the topic's owner-approved visual reference. Its page is [`reference/same-face/`](reference/same-face/README.md): the film, source snapshot, beat and sound notes, and shot log. Use it when its craft is relevant; do not copy its story, and do not treat its look as a requirement for every premise.

The other owner-approved films are indexed in [`reference/README.md`](reference/README.md). Choose a relevant film for the technique or situation you need. Its page links the video, contact sheet, shot log, source snapshot, and notes; there is no need to inspect every reference before every task.

| Film | The owner said | Use it for |
|---|---|---|
| [`reference/same-face/`](reference/same-face/README.md): `in-this-town-same-face` (short cut: 14 beats, 57 shots, 441 words, 1:45). **The reference** | "yes its good put it as the topic's reference" | Baseline craft example when relevant: `narration.md` for shape, `kit.tsx` for pack use, `world.tsx` for zones, scene files for shots, and `sound.json` for audio. Not a required plot or pace template |
| [`reference/nobody-looked-at-the-moon/`](reference/nobody-looked-at-the-moon/README.md): `in-this-town-nobody-looked-at-the-moon` (short cut: 14 beats, 63 shots, 471 words, 1:52) | "every single one u made is good" | A film at NIGHT: a town in warm lantern light, cold moonlight that lies on one place at a time and moves like a character (`skyAt()` in its `kit.tsx`), and every part under "Fields and night" in [`PACK.md`](PACK.md). A remake of a rejected 20-second film. The densest sound sheet, and what was cut from it |
| [`reference/monster-egg/`](reference/monster-egg/README.md): `in-this-town-monster-egg` (full film: 18 beats, 93 shots, 746 words, 2:57) | "every single one u made is good" | The long cut: how 18 beats are spread over three minutes, and three places in one world. **It has a voice and no other sound**, because it was made before the sound rule. Do not copy that |
| [`reference/superpower-at-18/`](reference/superpower-at-18/README.md): `in-this-town-superpower-at-18` (full film: 18 beats, 90 shots, 710 words, 2:48) | "wow i love it, i love how u made the short" | The long cut WITH sound, and a story the owner outlined himself. Its page says what he rejected on the way |
| [`reference/pumpkin-heads/`](reference/pumpkin-heads/README.md): `in-this-town-pumpkin-heads` (short cut: 14 beats, 58 shots, 490 words, 1:56) | He approved the script and asked for another ending; its `narration.md` says which | A second short cut with sound, and an ending that is not the subscribe sign held to camera |
| [`reference/robot-at-18/`](reference/robot-at-18/README.md): `in-this-town-robot-at-18` (full film: 86 shots, 697 words, 2:54) | "now thats MUCH better! 8.8/10 fight scene great job lad" | **A FIGHT.** `scene6.tsx` and `fight.tsx`: bodies posed joint by joint, hit-freezes, cuts inside a line, flying poses, and the two fights he rejected first |
| [`reference/iron-golem/`](reference/iron-golem/README.md): `in-this-town-every-kid-got-an-iron-golem` (middle cut: 14 beats, 61 shots, 516 words, 2:13) | "pretty nice", "this is a good short" (2026-11-15) | **Pace** (234 words a minute with short silences between story steps: he rejected one faster and one slower) and a premise that states its reason in full sentences |
| [`reference/we-are-all-cats/`](reference/we-are-all-cats/README.md): `in-this-town-we-are-all-cats` (short cut: 6 beats, 42 shots, 342 words, 1:23) | "this is actually really funny, i love this" (2026-11-15) | **A story that ends in one film** (no part two, at his request) and **a funny one**: where the jokes are and why each is a picture. Cats and dogs: the cat and dog players, villagers and golems built for it are in the pack ([`PACK.md`](PACK.md), "Cats and dogs") |
| [`reference/everyone-runs-away-from-me/`](reference/everyone-runs-away-from-me/README.md): `in-this-town-everyone-runs-away-from-me` (short cut: 6 beats, 50 shots, 402 words, 1:40) | "really cute short, i like it" (2026-11-16) | **A historical application of Monster Village craft** ([`reference/monster-village/NEW-SHORT.md`](reference/monster-village/NEW-SHORT.md)): a famous mob family and player danger are choices in that finished film, not a template for new pitches. Use the transfer card to borrow a beat's job while changing the story. One cat in a town of creepers; whole in one film, funny. Also: **how to stage for a tall frame** (shoot along a long thing, not across it). The creeper family, crowd, houses and players built for it are in the pack ([`PACK.md`](PACK.md), "The creeper town") |
| [`reference/never-seen-my-mums-face/`](reference/never-seen-my-mums-face/README.md): `in-this-town-i-have-never-seen-my-mums-face` (short cut: 6 beats, 52 shots, 413 words, 1:46) | "another banger idea" (the script), then "i like it but it was kinda similar to the creeper one" (2026-11-16) | **Script first, done right** (he read and heard the script, said yes, and no line changed), **a reveal that is a picture** (her face, with half a second of silence), and **seven plants that pay off**. A kid raised by endermen. **Also the warning: it has the creeper film's shape, and he saw it.** Read "Too close to the creeper film" on its page before pitching anything. The enderman family, crowd, houses, pumpkin players, kitchen and rain built for it are in the pack ([`PACK.md`](PACK.md), "The enderman town") |
| [`reference/nobody-wears-gold/`](reference/nobody-wears-gold/README.md): `in-this-town-nobody-wears-gold` (short cut: 46 shots, 420 words, 1:43, 245 WPM) | "Love your work, Please put them into the reference with their source code and mp4, i actually liked this alot. this is the first agent that made awesome shorts." (2026-11-27) | **Remaster v8 benchmark.** Piglin gold-peace/barter mechanic as twist & payoff, protagonist self-discovery, explicit Mayor Vance iron-scam motive (custom top hat & white mustache), real 3D gold boots (`boots="gold"`), zero-Z-fighting 3-zone staging, wider 9:16 cameras, and 0-buried-SFX mix |

Copy how they are **built**. Never copy what they **tell**: no premise, sentence, joke or twist from a finished film
goes into a new one.

The films that render live in `src/videos/<film>/`, and their delivered mp4s in `renders/`. What is in `reference/`
is a copy of both, kept beside the page that explains it.

The treehouse video in `reference/treehouse/` is where the format came from. It is a Roblox video by someone else,
studied for its shape. The reference film is ours.

## What the Owner Wants / Doesn't Want / Loves (In This Town v9 Standard)

- **Loves:** Real vanilla Minecraft mechanics driving both sight gags and the twist (e.g., [`reference/nobody-wears-gold/`](reference/nobody-wears-gold/README.md): Piglins ignoring gold & bartering Ender Pearls; [`reference/nobody-hits-the-slimes/`](reference/nobody-hits-the-slimes/README.md): slime splitting + 3D `MinecraftHeartBar` rescue), protagonists discovering the loophole themselves, villains with unmistakable silhouettes and clear motives, real 3D armor pieces & bespoke props (`MinecraftFire`, `MinecraftHeartBar`, `StoneBillboard`), and multi-layer emotional + comedic payoffs.
- **Wants:** Premise on screen in Frame 1, bright crisp non-Z-fighting streets/plazas/forests, **cohesive climax lighting** (continuous `overworld-sunset` through evening action sequences — never jarring day↔night flips mid-beat!), unified-`bodyPitch` **`kneelPose(amount, reach)`** (zero detached `pose.torso`), wide 9:16-safe two-shots (`cam.frameDuo`), `InThisTownMusic.aac` leveled warmly at ~`11.5–13.5 dB` under voice with **0 buried SFX**, strict `<= 2:58` ceiling, and visual contact-sheet audit before delivery.
- **Doesn't want:** Flickering Z-fighting ground slabs, clipped `<Sign>`/`StoneBillboard` text, detached torsos on kneeling poses, jarring lighting jumps mid-scene, overlapping HUD banners, off-screen deus-ex-machina discoveries, copy-pasted mob-family outlines, static talking mannequins, **camera stuck behind the kid's back hiding the spoken villager/clue**, **subjects revealed only AFTER the narrator names them**, or buried SFX.
- **Narration-Camera Sync Rule (Engaging Minecraft Shorts):** Follow [CAMERA-CHOREOGRAPHY.md](../../docs/retention/CAMERA-CHOREOGRAPHY.md). Never cut/teleport between lines (`"continuous": true`, `"from": "prev"`, `"fly"`, `1 cut max`), never freeze the camera, never point behind your back (`BACKWARD_ARM`), keep actors `<= 0.75 m` on touch/knock/grab beats with full-body acting, use real props (`items`, `mines`, `steams`+`beams`), keep TTS pauses `<= 0.43s`, lock `"compose": {"see": [...]}` + `mcq.py gate` (`0 FAIL`), and sync word-level SFX in `sound.json`.

## Reading path

1. **After routing to this topic in [`AGENTS.md`](../../AGENTS.md), read [`MASTERPROMPT.md`](MASTERPROMPT.md) first**, then [`OWNER.md`](OWNER.md) and this topic guide. The owner brief records creative preferences; this guide and `AGENTS.md` govern current topic and production constraints.
2. **For new ideas**, read [`outlines/README.md`](outlines/README.md), search the dated idea batches and other existing outlines for overlap, then browse [`reference/README.md`](reference/README.md) to choose a relevant owner-approved craft reference. Do not pitch a renamed version of an existing outline.
3. **When the task is specifically about the three 20k-hit outcomes**, use the single route in [`AGENTS.md`](../../AGENTS.md#evidence-based-route-for-the-three-20k-hit-references): the archive index, framework audit, cross-video notes, and all three per-video analyses. Open contact sheets, shot logs, and source snapshots only for a specific scene or craft question. This performance-study route is separate from choosing an approved film to study for a production technique.
4. **For a selected production stage**, use [`SCRIPT.md`](SCRIPT.md) for story writing, [`SHOTS.md`](SHOTS.md) for staging and camera, [`PACK.md`](PACK.md) for existing assets, [`SOUND.md`](SOUND.md) for audio, and [`docs/STORY-FILMS.md`](../../docs/STORY-FILMS.md) for the production pipeline.
5. Open the rejected-short pages or specialized fight/action references only when the current problem makes them relevant. [`reference/monster-village/NEW-SHORT.md`](reference/monster-village/NEW-SHORT.md) is the transfer guide when using Monster Village Part 1 as a craft reference; it does not make that film's plot a template.

## What changes from the base rules

These apply to a film that declares `topic: "in-this-town"`, and to nothing else.

| Base rule (`AGENTS.md`) | In This Town |
|---|---|
| 18–20 s, ceiling 21 s | 150–176 s. **Never over 178 s: a strict rule.** Over 3:00 YouTube does not treat it as a Short |
| 4–7 scenes, 3–5 shots per 20 s | About 18 beats and 80–95 shots. A cut about every 2 s (median 1.4–2.3 s). No shot over 6 s |
| No camera teleports; a scene starts where the last one ended | Hard cuts are the language. Cut on the noun |
| Narration in the present tense, 3–10 words a line, 4–7 lines | Past tense, first person, full sentences. 640–770 words at 235–268 words a minute. No pauses |
| No overlays; text only on 3D signs | One-word captions, drawn by the engine (`captions` in `defineFilm`). Scenes still add no overlays of their own |
| Hook in the first 1.5 s | The first three words are "In this town," over the teller's face |
| The last line is a button, not a moral | The last line is the twist, then a 4–6 word "Subscribe …" line that belongs to the story |
| One world, mounted once | One world, split into zones. Each shot names its zone |
| "Music: low drone, one pulse"; a hit on the reveal | The owner's own track under the whole film ([`InThisTownMusic.aac`](InThisTownMusic.aac)), the air of each place, and 40 or more sound effects a minute. All of it mixed by `scripts/sound.py` from the film's `sound.json` |
| Started from `templates/video/` | Started from this topic's `template/`, and built from its pack |

The timing range above is the topic's current production guidance, not a description of every archived hit or evidence that a particular median causes views. The three 20k-hit exports measured median detected shots of 2.03s, 2.03s, and 2.55s; use the [canonical study route](../../AGENTS.md#evidence-based-route-for-the-three-20k-hit-references) when discussing those outcomes. Current topic checks still govern new films.

Everything else in `AGENTS.md` still holds: one folder per film, real 3D sets, something moving in every shot, the
picture shows what the voice says, deterministic code, atmosphere in the world, and the render policy.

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

## What is in this folder

| | |
|---|---|
| `topic.json` | The numbers `npm run check` enforces for this topic and its short cut, the limits of the sound, the reference film and the other finished films |
| `SCRIPT.md`, `SHOTS.md`, `SOUND.md` | The three playbooks: the story, the picture, the sound |
| `PACK.md`, `pack.jpg`, `pack-night.jpg` | The catalogue of the pack, and one still for each part |
| `index.ts` | The pack, from one import: `import { Villager, Hut, pop } from "../../../Topics/InThisTown"` |
| `staging.ts` | When a word is said, how a thing pops in, where "in front of him" is, how to climb a hill |
| `villagers.tsx` | The villager, the iron golem, the poppy |
| `players.tsx` | Twelve players, no two alike, and the pumpkin head |
| `things.tsx` | Speech bubble, bed, hole, flying bits, smoke of three kinds, a burning roof, firelight; a wide straw hat, a bucket, a lantern |
| `places.tsx` | House (new, burned out, on fire, lit, door open), bell, well and its lid, stall, lamp post, lantern post, lantern line, fence, stepped hill, bedroom, tunnel |
| `creatures.tsx` | Egg, worm, dragon, phoenix, stone golem, the mother, chicken, rank sign, fire, puffs, sound rings, and the red "Subscribe" sign every film ends on |
| `fields.tsx` | What lies round the town and over it at night: wheat, scarecrows that stand and walk, pines and the edge of a forest, a moon, moonlight that falls on one place, stars |
| `template/` | The starter film that `npm run new -- … --topic in-this-town` copies |
| `reference/README.md` | **Start here for examples**: every film the owner approved, what each is for, and how to add one |
| `reference/same-face/` | **The reference film**: the mp4, its source, its shape and its sound measured, and a log of every shot |
| `reference/nobody-looked-at-the-moon/`, `reference/monster-egg/`, `reference/superpower-at-18/` | **Three more films the owner approved**, each with its mp4, its source, a log of every shot, and what was hard |
| `reference/treehouse/` | The video the format came from, its transcript, a shot log and contact sheets |
| `reference/monster-egg-v1/`, `reference/moon-20-seconds/` | The two rejected attempts, as warnings |
| `reference/robot-at-18/` | **The fight reference**, with its mp4 and source: `scene6.tsx` is the fight, `fight.tsx` the poses, moves and hit effects |
| `reference/pumpkin-heads/`, `reference/monster-village/`, `reference/monster-village-part-2/` | **Three more approved films**, each with its mp4, its source and a shot log |
| `reference/superpower-at-18-part-2/` | **The owner's favourite so far**, with its mp4 and source: how to stage fast action and show the process |
| `reference/iron-golem/`, `reference/we-are-all-cats/`, `reference/everyone-runs-away-from-me/`, `reference/never-seen-my-mums-face/` | **Four more approved films**, each with its mp4, its source and a shot log. The last page also says why it was too like the one before it |
| `monsters.tsx` | The people of a monster village: zombie, skeleton, creeper, spider, enderman, slime. All of them can act |
| `creepertown.tsx`, `endertown.tsx` | **Two towns of one mob each, as people**: creepers (a family, a crowd that bolts and hisses, houses, the players who farm them) and endermen (a family, a crowd that carries, teleports and screams, houses, the players in pumpkins, a kitchen, rain). `PACK.md` has a section and a picture for each. Parts to use, not a story to tell again |
| `pillagers.tsx` | Pillagers: grey, scowling villagers with crossbows, and their chief |
| `mansion.tsx` | The woodland mansion from outside, its dark oak forest, and its hall with the map table |
| `InThisTownMusic.aac` | **The background music of every In This Town short.** The owner added it on 2026-11-13: "the music is used thats the new backround music for the in this town shorts". 3:36, stereo. A film's `sound.json` names it (`"track"` in `music`) and `scripts/sound.py` mixes it under the voice ([`SOUND.md`](SOUND.md), section 3). Superpower part 2 was the first to play it. The four films finished before that day keep the music they were approved with |

Films live in `src/videos/`. A film's own `kit.tsx` holds only what belongs to that one story: its teller, its map
of places, and anything no other film could use. Everything else comes from the pack, and anything new that a second
film could use goes into the pack ([`PACK.md`](PACK.md) says how).
