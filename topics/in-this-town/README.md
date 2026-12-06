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

## What the Owner Wants / Doesn't Want / Loves (v10 — Emotional Fantasy Rule Standard)

> **Critical Rework Audit (Fast Pacing + 3D Cinema + Originality):**
> 1. **Zero Plot Copying:** Never clone beats from reference transcripts — invent fresh fantasy/emotional premises (*promises, echoes, fading shadows, glass hearts*, etc.).
> 2. **Zero 30s Documentary Stalls:** State the rule (`0–6s`) and hit personal conflict BEFORE second `0:08`.
> 3. **Scene-Dependent Framing & Eyelines (Fix Side-Look Spam):** Use [CAMERA-MAP.md](../../docs/retention/CAMERA-MAP.md) (`two_shot`, `over_shoulder`, `three_quarter`, `face_closeup`, `reaction_closeup`, `low_angle`, `high_angle`, `dutch`, `dolly_zoom`). **Remember: "It always depends on the scene."** On tight solo `9:16` close-ups where only one lead is in frame, keep their gaze toward/near `"cam"` instead of twisting their head sideways off-screen (and do NOT solve that by blindly unzooming everything wide!). Only use `"look": partner` when **both** are visible inside the `9:16` frame or a specific scene beat calls for looking aside. Keep characters persistent inside isolated scenes (`scene-a`, `scene-b`, `scene-c`) and use `wide/itt_girl` for girl roles.

- **Loves (Primary Story Engine):**
  1. **Immediate Weird Rule + Personal Stakes (`0–10s`):** Relatable social/life supernatural rule hitting the protagonists right away (never lecture background townspeople trivia for 30s).
  2. **Rich Human Conflict (`10–55s`):** Named characters (`hero`, `girl` w/ `wide/itt_girl`, `rival`), social pressure/hurt, wrong choice with visible consequence (`BlockFx`, `cracks`, `storm`).
  3. **Emotional Truth Under `in_this_town_sad.m4a` (`"loop": false`, `<= 39s`):** Quiet confrontation / confession -> **one non-looped play of [`assets/music/in_this_town_sad.m4a`](../../assets/music/in_this_town_sad.m4a) (`"loop": false`)**.
  4. **Heartfelt Payoff + Loop:** Warm resolve looping straight back into Frame 0 (`InThisTownMusic.aac`).
- **Classic Mode B (Secondary):** Vanilla MC twist shorts (Monster Village, Piglins, Endermen) remain documented in [`reference/`](reference/README.md) only when explicitly requested.
- **Visual Craft & Hygiene:** Use [`TownRuleProps.tsx`](../../src/minecraft/TownRuleProps.tsx) (`soulFlames`, `tethers`, `wallClocks`) + `cracks` + `waves` + `bursts` + `BellSpec`. Zero `CAST_POP`, zero `SCENE_REUSE`, zero `BACKWARD_ARM`, continuous `cam_director.py` flight (`maxCuts: 1`), `<= 2:58` ceiling, `"compose": {"see": [...]}` (`0 FAIL` on `mcq.py gate`), and visual still check before cloud render.

## Reading path

1. **After routing to this topic in [`AGENTS.md`](../../AGENTS.md), read [`MASTERPROMPT.md`](MASTERPROMPT.md) first**, then [`OWNER.md`](OWNER.md) and this topic guide.
2. **Study [`reference/README.md`](reference/README.md)** (especially [`reference/nobody-can-touch-me/`](reference/nobody-can-touch-me/README.md) for current `McShort` `sets/` + `anim/build_autokey.py` patterns).
3. **For production stages**, use [`SCRIPT.md`](SCRIPT.md) for story writing, [`SHOTS.md`](SHOTS.md) for visual rhythm, and [`SOUND.md`](SOUND.md) for `assets/music/InThisTownMusic.aac` audio mixing.

## What changes from the base rules

These apply to a film that declares `topic: "in-this-town"`, and to nothing else.

| Requirement | In This Town Standard |
|---|---|
| Length | `60–176 s` (**never over `178 s`**, YouTube Shorts cap is `3:00`) |
| Camera | 3D Shot-Card Choreography via `CAMERA-MAP.md` (`"it depends on the scene"`: no solo off-screen side-look spam, no blind unzooming, keep faces clear) |
| Narration | Past tense, first person, plain 9-year-old sentences (~220–265 WPM, pauses `<= 0.43 s`) |
| Captions | `mc-pixel` bitmap (`y: 0.715`, uppercase) |
| Opening & Ending | First three words `"In this town,"` over living world -> final line turns the opening upside down + story CTA |
| Music & SFX | [`assets/music/InThisTownMusic.aac`](../../assets/music/InThisTownMusic.aac) (`gain: -16`) + optional single-play emotional track [`assets/music/in_this_town_sad.m4a`](../../assets/music/in_this_town_sad.m4a) (`"loop": false`, `39.2s` max, **never loop**) + `beds` + `>= 40` word-synced SFX/min (`scripts/sound.py`) |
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

## How to build (`projects/<slug>/`)

1. `npm run new -- "In This Town, …" --topic in-this-town`.
2. Write the premise: **1 weird rule + ticking consequence + deep human arc (hurt, betrayal, sacrifice, healing)**. Avoid generic vanilla MC trivia (*"Piglins like gold"*).
3. Write `projects/<slug>/narration.md` (1 line = 1 shot, past-tense 1st person, plain visual clauses, `60–176s` total, seamless `"And that's why"` / reveal ending).
4. Run TTS + forced alignment (`npm run tts -- <slug>` -> `npm run narration -- build <slug> --require-alignment`), then build sets (`build_sets.py`), choreography (`build_autokey.py` w/ `"compose": {"see": [...]}`), sound (`npm run sound -- build <slug>`), stage + gate (`npm run stage -- <slug>`), verify (`npm run typecheck && npm run check`), render on GitHub Actions (`render.yml`), and deliver video + thumbnail (`scripts/thumbnail.py`).

## Folder guide

| File / Folder | Purpose |
|---|---|
| `OWNER.md`, `MASTERPROMPT.md` | Owner preferences (`2026-12-06` emotional shift) and creative brief |
| `SCRIPT.md`, `SHOTS.md`, `SOUND.md`, `WHY-IT-WORKED.md` | Story arcs, camera pacing, and audio mixing (`in_this_town_sad.m4a` non-looped) |
| `reference/` | Approved MP4 references + `nobody-can-touch-me/` `McShort` source benchmark |
| `../../assets/music/InThisTownMusic.aac` | Town theme (`gain: -16`) |
| `../../assets/music/in_this_town_sad.m4a` | **39.2s non-looped** sad swell (`"loop": false` for void/confession beats) |
| `../../assets/skins/wide/itt_red.png` | Canonical lead skin (`wide/itt_red`) |
