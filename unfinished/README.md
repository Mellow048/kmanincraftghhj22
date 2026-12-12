# Unfinished work, handed over on 2026-12-12

Five short films for the `in-this-town` topic were started in one agent session. **Not one of them is
a finished video.** The Mine is built and has never rendered. The other four are ideas.

The owner's instruction for this batch: make all five, **one at a time**. His words: "focus on 1
first, finish it, double check it, ship it to github to render ... and not split your focus". That
means never work on two films at once. It does not mean make only one. Render on GitHub Actions
only, and keep his computer idle.

Read `topics/in-this-town/OWNER.md` and `MASTERPROMPT.md` before writing anything.

## What is here

| Path | Film | State |
|---|---|---|
| `01-the-mine-takes-people.md` | 01, The Mine | Read this first. Built, never rendered, never seen. |
| `in-this-town-the-mine-takes-people/` | 01, The Mine | The whole project folder, copied without a change. |
| `02-snow-never-lands-on-bakers-street.md` | 02, Snow | Idea only. No script, no code. |
| `03-the-clock-runs-two-minutes-slow.md` | 03, Clock | Idea only. No script, no code. |
| `04-the-river-runs-backwards-at-night.md` | 04, River | Idea only. No script, no code. |
| `05-we-plant-two-of-everything.md` | 05, Two of Everything | Idea only. No script, no code. |
| `06-the-cat-in-my-house.md` | 06, Creeper cat rescue | Built and rendered (SafeSmall), owner says it still fails. Improvement notes inside. |
| `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house/` | 06 | Whole project folder snapshot from SafeSmall HEAD. |
| `07-ran-from-the-sun.md` | 07, Piglin shade kid | Built and rendered (SafeSmall), owner: no visible sun, weak visual storytelling. |
| `in-this-town-i-ran-from-the-sun/` | 07 | Whole project folder snapshot from SafeSmall HEAD. |
| `08-nobody-threw-anything-away.md` | 08, Junk rope bridge | Built and rendered (SafeSmall), owner: fake props and mismatches. |
| `in-this-town-nobody-threw-anything-away/` | 08 | Whole project folder snapshot from SafeSmall HEAD. |
| `tools/` | 01 | Helper scripts from the last session, described below. |

`in-this-town-the-mine-takes-people/` is the project folder exactly as it was at commit `17e8b9e`
on branch `arena/150ee0f9-kmanincraftghhj22`. It is a snapshot for safekeeping. The engine does not
look in this folder: to work on the film, put it back at `projects/in-this-town-the-mine-takes-people/`
on a working branch.

The film to beat for this batch is "In This Town, Everyone Gets a Flower Except Me"
(`in-this-town-except-me`), the owner's film with 71% stayed to watch and 2.5k views. He wants
stories like it: wholesome and sad.

## Order

The Mine first, because it is the only one with work in it. Then Snow, Clock, River, Two of
Everything. That order alternates films that end in the dark with films that end in daylight, so no
two films in a row look alike.

Spare idea, never developed: every bell in town rings a day early, and one morning it rang for him.

Films 06–08 are a second batch, made in the SafeSmall fork and snapshotted here on 2026-12-12 at the
owner's request. Same status as 01–05: source saved, none of it is finished. Each MD lists what the
owner found wrong, the known narration/video mismatches by shot number, and port notes for engine
differences (cat mob support for 06, witch texture key for 08). The lesson they carry, in the last
session's own words: a passing gate never proved a film qualified — check every named beat in a
frame, at its word, before rendering.

## What the last session got wrong

1. **It made one film when five were asked for.** It read "focus on 1" as "deliver 1".
2. **It trusted a checker of its own.** A home-made local checker reported 0 failures while
   GitHub's reported 32. GitHub's build step was never run locally at all.
3. **It gave render links before the run had passed its checks.** Neither run rendered anything.
4. **It never looked at a frame.** Every test-frame run failed before making one.
5. **It did not save the four ideas** until the owner asked for this folder.

## Rules for whoever picks this up

1. Run GitHub's real checker and build step locally on the **first** shot, and after every change
   after that. They are quick scripts; only renders belong on GitHub Actions:

       nice -n 19 python3 scripts/preflight.py <slug>
       nice -n 19 python3 scripts/mcshort/build.py <slug> --base short

   Nothing is ready until both pass.
2. Ask for test frames (`stills.yml`) and look at them before the full render. Look at the finished
   mp4 before calling a film done.
3. Do not report a render link until the run has passed the step "Setup assets and stage
   composition".
4. Push after every step.
5. For films 02 to 05 the owner approved the idea, not a script. Write each script from its file
   here, keep his rules, and list every addition at the top of `narration.md`. Before writing, check
   the idea against the owner's last two films (`OWNER.md`, 2026-11-16: more than two of the six
   words the same, and it is not a new idea).

## Tools in `tools/`

- `mk_sound.py`: wrote `sound.json` for The Mine, cue by cue. Paths inside it are from the last
  session's machine.
- `camplan.py`, `cams.py`, `probe.py`: small helpers that say where a camera will stand and what
  blocks it.
- `root-registration.patch`: the lines that registered the composition in `src/Root.tsx`.
- Not included: `localgate.py`, the checker that reported 0 failures. Do not rely on it.
