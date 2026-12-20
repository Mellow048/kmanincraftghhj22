# In This Town — Minecraft storytime

A kid tells you about the strange town he grew up in, the one rule nobody would explain, and what happened when he
broke it. One to three minutes. First person, natural human pacing (use deliberate `1.3–2.0s` silent holds like `wait 2.0` before big reveals — never abrupt `"Wait."` spikes), continuous Zack D camera locking onto spoken
subjects, one word of caption at a time (`y: 0.715`), [`InThisTownMusic.aac`](../../assets/music/InThisTownMusic.aac) and sound effects under all of it, and an earned emotional ending that turns the opening upside down (NEVER interrupt a touching climax with `"Like and subscribe"` bell spam).

**It is never a 20-second short.** Keep new films `60–176s` (`178s` max ceiling under Shorts 3:00 cap).

## Start here

```bash
npm run beat -- new "In This Town, Nobody Rang the Bell" --topic in-this-town   # recommended (compact story.py + PLAN.md)
# or raw builders: npm run new -- "In This Town, Nobody Rang the Bell" --topic in-this-town
```

That scaffolds `projects/<slug>/` with `wide/itt_red`, `InThisTownMusic.aac`, `cameraStyle: "in-this-town"`, and continuous `cam_director.py` framing. Follow [`CAMERA-CHOREOGRAPHY.md`](../../docs/retention/CAMERA-CHOREOGRAPHY.md) and [`CAMERA_DIRECTION.md`](../../standards/CAMERA_DIRECTION.md) from premise to still inspection.

## Approved references

All owner-approved references live in [`reference/README.md`](reference/README.md):

| Film | What to study |
|---|---|
| [`reference/how-to-make-a-perfect-short-by-the-owner/`](reference/how-to-make-a-perfect-short-by-the-owner/HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md) | **#1 Owner Master Benchmark (Post-Mortem + Video + Full Source)**: Read FIRST — raw human pacing (`wait 2.0` hold), green-to-mud impact timing, 1st-person POV `eyelids`, behind-golem joyful homecoming + `fadeBlack`, and full `InThisTownExceptMe` source (`118.97s`). |
| [`reference/monster-village-part-1/`](reference/monster-village-part-1/README.md) | **20k+ hit #1**: Premise legible on daylight Frame 0, recurring clues, dynamic stakes (`175s`). |
| [`reference/creeper-parents/`](reference/creeper-parents/README.md) | **20k+ hit #2**: Vanilla mob rules driving visual comedy and tall vertical framing (`100.4s`). |
| [`reference/enderman-parents/`](reference/enderman-parents/README.md) | **20k+ hit #3**: Tight opening question, baby-basket origin, clue callbacks, silent reveal (`105.6s`). |
| [`reference/nobody-can-touch-me/`](reference/nobody-can-touch-me/README.md) | **Current `McShort` Benchmark (Video + Full Source)**: Nether Piglin bastion, `wide/itt_red`, zero cast popping, distinct zones per beat (zero scene reuse), 3-block cobblestone raid, golden chestplate payoff (`86.9s`). |

Copy how they are **built**. Never copy what they **tell**: no premise, sentence, joke or twist from a finished film
goes into a new one.

## What the Owner Wants / Doesn't Want / Loves (v10 — Emotional Fantasy Rule Standard)

> **REFERENCE FLOOR (`2026-12-16`): Every story/idea must be EQUAL TO OR BETTER THAN the owner reference *In This Town, Everyone Gets a Flower Except Me* — never below it. Real "I finally belong" endings must be EARNED through an on-screen costly act, a witness, setup→payoff, and a shown cause for every return/change/gift. "We sorted it out YAY" happiness, unexplained returns (e.g., a character refusing then reappearing with no shown cause), random villager joy, and oversized cost-free rewards FAIL. Full standard + `My Heart Flame Goes Out` autopsy: [`WHOLESOME-STORY-CRAFT.md`](../../docs/retention/WHOLESOME-STORY-CRAFT.md). Fill the Earned Ending Ledger in `review.md` BEFORE TTS.**
>
> **Critical Rework Audit (Show Don't Tell + Object/Place Focus + 100/100 Gate):**
> 1. **Zero Plot Copying & Zero 30s Documentary Stalls:** Never clone beats from reference transcripts — hit the weird rule + personal stakes inside `0–8s`.
> 2. **Show, Don't Just Narrate & 100/100 Match ([NARRATION_VISUAL_ALIGNMENT.md](../../standards/NARRATION_VISUAL_ALIGNMENT.md)):** Pass the **Muted Video Test** and **100/100 Narration-to-Video Gate**. **Ban mismatches:** if every frame does not qualify **100/100** against `narration.md` (`preflight.py --strict`, `mcq.py gate`, frame inspection), **DO NOT render** — fix first! Never use `carry` without `baby` (it crosses empty arms inward — use `hold`).
> 3. **Focus on Named Places/Objects & Natural Eyelines ([NARRATION_VISUAL_ALIGNMENT.md](../../standards/NARRATION_VISUAL_ALIGNMENT.md)):** When narration names a place or object (*golem*, *trees/forest*, *cat*, *bucket*, *door*), point the camera directly at **that place or object** (`subject={"at": ...}` / `sub_shots` / `wide`), NOT locked on a speaker. Let characters look naturally at their partner (`"look": "girl"`), interactive object (`"look": [x,y,z]`), or walking path — NEVER spam `"look": "cam"` across non-closeup shots AND never let frontal characters face completely away (`BACK_TO_CAMERA`).
> 4. **Ban Reusing One Plaza (`2–3 max`) & Ban Cast Popping (`CAST_POP`):** Villages are large! Stage distinct neighborhoods (`12–16m` apart) or isolated `.voxel.json` sets. Returning to a spot `2–3` times max depends on the scene — NEVER trap `35s+` in one plaza, NEVER teleport actors between non-cut shots, and NEVER enable/disable characters on camera!
> 5. **Mandatory Full-Shot Self-Audit (CI Only — Laptop Stays Idle!), Only Players Crouch & Honest Sad Music:** Before final render, run local static checks (`preflight.py --strict`, `test_direction.py`, `npm run typecheck`), dispatch `render-chunked-tts.yml` (`engine=edge`, `audit_only=true`), and visually inspect **every downloaded `sheet*.png`** against `narration.md` until **100/100** (fix missing props, awkward looks, tiny items, or wall clipping yourself — zero user babysitting). Never make non-player mobs `crouch` (only players crouch!), hide Piglin default swords with `"unarmed": True`, and **ALWAYS switch `sound.json` to `assets/music/in_this_town_sad.m4a` (`"loop": false`) whenever a sad, rejection, or tearful mercy turn happens!**

- **Loves (Primary Story Engine):**
  1. **Immediate Weird Rule + Personal Stakes (`0–10s`):** Relatable social/life supernatural rule hitting the protagonists right away (never lecture background townspeople trivia for 30s).
  2. **Rich Human Conflict (`10–55s`):** Named characters (`hero`, `girl` w/ `wide/itt_girl`, `rival`), social pressure/hurt, wrong choice with visible consequence (`BlockFx`, `cracks`, `storm`).
  3. **Emotional Truth Under `in_this_town_sad.m4a` (`"loop": false`, `<= 39s`):** Quiet confrontation / confession -> **one non-looped play of [`assets/music/in_this_town_sad.m4a`](../../assets/music/in_this_town_sad.m4a) (`"loop": false`)**.
  4. **Heartfelt Payoff + Loop:** Warm resolve looping straight back into Frame 0 (`InThisTownMusic.aac`).
- **Classic Mode B (Secondary):** Vanilla MC twist shorts (Monster Village, Piglins, Endermen) remain documented in [`reference/`](reference/README.md) only when explicitly requested.
- **Visual Craft & Hygiene:** Use [`TownRuleProps.tsx`](../../src/minecraft/TownRuleProps.tsx) (`soulFlames`, `tethers`, `wallClocks`) + `cracks` + `waves` + `bursts` + `BellSpec`. Zero `CAST_POP`, zero `SCENE_REUSE` (`2–3` uses max per spot depending on the scene), zero non-player `crouch` (only players crouch!), zero `BACKWARD_ARM`, continuous `cam_director.py` flight (`maxCuts: 3`), `<= 2:58` ceiling, `"compose": {"see": [...]}` (`0 FAIL` on `mcq.py gate`), and visual still check before cloud render.


## Reference Standard (2026-12-17)

Read the compact study in [`WHY-IT-WORKED.md`](WHY-IT-WORKED.md) (*They Pull The Ladder UP When The Giant Comes*, 149.5s):
rule + personal stake in the first 4s, physical scale, wound→mirror, ticking clock + silence, hero moving through
space, re-framing discovery, hard choice ending. Never copy the premise. Faces are vanilla skins only — act with
body/camera/light/props, never painted expression overlays.

## Reading path

1. **After routing from [`AGENTS.md`](../../AGENTS.md), read [`WHOLESOME-STORY-CRAFT.md`](../../docs/retention/WHOLESOME-STORY-CRAFT.md) FIRST (canonical story/idea standard + reference floor + Earned Ending Ledger), then [`MASTERPROMPT.md`](MASTERPROMPT.md) and this topic guide**, plus [`STORY_BEATS_AND_TWISTS.md`](../../references/InThisTown/STORY_BEATS_AND_TWISTS.md), [`NARRATION_VISUAL_ALIGNMENT.md`](../../standards/NARRATION_VISUAL_ALIGNMENT.md), & [`CAMERA_DIRECTION.md`](../../standards/CAMERA_DIRECTION.md) (always build a touching, wholesome story with a genuinely earned ending — never spam `"nobody knows why"` and never force a happy ending).
2. **Study [`reference/README.md`](reference/README.md)** (especially [`reference/nobody-can-touch-me/`](reference/nobody-can-touch-me/README.md) for current 11-zone `McShort` `sets/` + `anim/build_autokey.py` patterns).
3. **For production stages**, use [`SCRIPT.md`](SCRIPT.md) for story writing, [`SHOTS.md`](SHOTS.md) for visual rhythm, and [`SOUND.md`](SOUND.md) for `assets/music/InThisTownMusic.aac` + `in_this_town_sad.m4a` audio mixing.

## What changes from the base rules

These apply to a film that declares `topic: "in-this-town"`, and to nothing else.

| Requirement | In This Town Standard |
|---|---|
| Length | `60–176 s` (**never over `178 s`**, YouTube Shorts cap is `3:00`) |
| Camera | Calm purposeful 3D choreography via [`CAMERA_DIRECTION.md`](../../standards/CAMERA_DIRECTION.md) (no `BACK_TO_CAMERA`, no `look: "cam"` spam, no unmotivated `dutch` rolls or dizzy `66°` spins; `2.0–3.8s` beats) |
| Narration | Past tense, first person, plain 9-year-old sentences (~220–265 WPM, pauses `<= 0.43 s`); visuals **literally show every noun/action on screen** |
| Captions | `mc-pixel` bitmap (`y: 0.715`, uppercase) |
| Opening & Ending | First three words `"In this town,"` over living world -> final line delivers the emotional payoff + peaceful `fadeBlack` (NEVER interrupt an emotional climax with `"Like and subscribe"` bell spam) |
| Music & SFX | [`assets/music/InThisTownMusic.aac`](../../assets/music/InThisTownMusic.aac) (`gain: -16`) + **`assets/music/in_this_town_sad.m4a` (`"loop": false`, `39.2s` max) whenever a deepening, sad, rejection, or mercy turn happens** + `beds` + `>= 40` word-synced SFX/min (`scripts/sound.py`) |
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
3. Write `projects/<slug>/narration.md` (1 line = 1 shot, past-tense 1st person, plain visual clauses, `60–176s` total, seamless payoff ending). Check beat shape & pace with `npm run check:itt -- projects/<slug>/narration.md`.
4. Build sets (`build_sets.py`), choreography (`build_autokey.py`), then run local static checks (`python3 scripts/preflight.py <slug> --strict && python3 scripts/test_direction.py && npm run typecheck`). Push to `main` and dispatch `.github/workflows/render-chunked-tts.yml` (`engine=edge`, `audit_only=true` — **laptop stays idle**, CI runs `edge-tts`, alignment, `sound.py build`, `stage_composition.py`, and `smoke_render.mjs` with `0` NIM RPM!). Inspect every downloaded `sheet*.png` tile, fill `review.md`, and dispatch the final render (`audit_only=false`).

## Folder guide

| File / Folder | Purpose |
|---|---|
| `OWNER.md`, `MASTERPROMPT.md` | Owner preferences (`2026-12-06` emotional shift) and creative brief |
| `SCRIPT.md`, `SHOTS.md`, `SOUND.md`, `WHY-IT-WORKED.md` | Story arcs, camera pacing, and audio mixing (`in_this_town_sad.m4a` non-looped) |
| `reference/` | Approved MP4 references + `nobody-can-touch-me/` `McShort` source benchmark |
| `../../assets/music/InThisTownMusic.aac` | Town theme (`gain: -16`) |
| `../../assets/music/in_this_town_sad.m4a` | **39.2s non-looped** sad swell (`"loop": false` for void/confession beats) |
| `../../assets/skins/wide/itt_red.png` | Canonical lead skin (`wide/itt_red`) |
