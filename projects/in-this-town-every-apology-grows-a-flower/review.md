# Review — In This Town, Every Apology Grows a Flower

**Channel:** in-this-town · 1080x1920 · 30 fps keys · 20 shots · 45.5 s voice / 44.7 s net
**Composition:** `InThisTownEveryApologyGrowsAFlower` (registered in `src/Root.tsx`)
**Framework:** v3

## Card / premise

In a town where every apology grows a flower, a kid says sorry all day and ends up with the
biggest garden in town. At sunset every flower turns to ash. Her best friend finds the ash
pile, gets a huge rose for a "sorry" she does not mean, and walks away. After a night alone
she gives back the old paper bird she took in spring without a word. A tiny white flower
grows anyway. *"In this town, sorry is a seed, not a gift."*

## Gate output

- `mc-validate`: 0 errors, 0 warnings on all staged sets.
- `stage_composition.py` gate: **0 FAIL** staging preflight (`TOTAL: 0 FAIL, 21 WARN over 20 shots -> PASS`); project preflight **0 FAIL, 1 WARN** (legacy notice: narration `[07]`, `[16]` promise a physical change — both are animated in v3: `[07]` sweeps the ash pile off the wall with a held broom, `[16]` physically moves the `visible_paper_bird` from the hero's hand to the friend's hand on "gave").
- `python3 scripts/test_direction.py`: 68 passed, 0 failed.
- `npm run typecheck && npm run check`: OK.
- `node scripts/check_props.mjs <this> <creeper>`: 5 and 21 props, 0 invalid.
- `preflight.py --pre-stage`: 13 projects, 0 FAIL.

## Fixes made (rework)

- **Shot 03 ("A red rose popped out"):** the cut to the rose reveal now frames the street
  corner where `visible_rose_bush` (not a plain poppy) pops in on the "popped"/"rose" cue,
  inside the camera view instead of popping offscreen after the cut.
- **Shot 04 ("A whole bush of roses"):** the high-angle cut now includes both `visible_rose_bush`
  bushes growing from the elder's wall on the "roses" cue.
- **Shot 09/10 ("a rose grew tall as her"):** the 2.8x rose prop was previously placed behind
  the ash-heap/cottage blockwork and was completely occluded in the staged two-shot. Moved it to
  the open foreground between the girls so the tall rose pops in visibly on "rose"; re-aimed the
  shot-10 close-up camera along the friend's gaze so she still faces camera while looking at it.
- **Shot 16 ("I gave back the paper bird I took in spring"):** replaced the plain paper sprite
  with a 3D `visible_paper_bird`, held in the hero's hand at frame 0 and moved across to the
  friend's outstretched hand over the "gave" word (`f_bird_path_end16`); shot 17 keeps the same
  bird resting in the friend's hand during the silence.
- **Shot 19 ("she picked it up"):** removed the frame-0 held tulip; the white tulip now starts
  on the ground and is picked up by the friend with a `pickup` action keyed to the `picked`
  word, then presented on the smile.
- **Shot 02 ("said sorry all day long"):** added a hard mid-shot cut between the hero+baker
  exchange and the hero+elder greeting so the montage line has two distinct visual beats.
- **Shot 07:** the ash pile is physically broken away (`ash` wave) on the "hid" word while the
  hero kneels and sweeps with the broom prop.
- **Framework hardening:** fw3 gates now reject unanimated/ill-timed pickups, handoffs, drops,
  and promises; single-beat montage narration; generic substitutes for `paper_bird`/`rose`;
  offscreen wave pops; stale/low-res/partial smoke audit manifests; and missing/weak per-shot
  review evidence. CI (`render.yml`, `render-chunked-tts.yml`) runs `test_direction.py`,
  project preflight, typecheck/check, full scale-0.5 smoke, and `scripts/ci_gate.py` before
  planning/rendering.

## Frames inspected

Fresh smoke audit frames rendered at scale 0.5 (540x960 tiles, 2x2 annotated sheets with
spoken narration above each tile and event/@word anchors):
`out/smoke/in-this-town-every-apology-grows-a-flower/audit_manifest.json` (74 frames, all 20
shots covered at full coverage) and every `sheet*.png` (2x2 sheets, 4 tiles per sheet),
reviewed tile-by-tile against `narration.md`.

## Per-shot visual evidence

- [01] Hero stands by the brick wall and gestures as red flowers pop into the flowerbed on "flower"; elder walks past happy.
- [02] Two distinct setups: hero talks and waves with the baker, then hard cut to hero greeting the approaching elder on "all day long".
- [03] Hero bumps the baker, both wince, then the wide cut shows the red rose bush popped in at the street corner on "rose popped".
- [04] Hero throws at the elder's window, glass shatters, then the high-angle cut shows both rose bushes growing beside the wall on "roses".
- [05] Wide garden shot: hero poses hands-on-hips while the baker bounces and the elder waves in the blooming garden.
- [06] Sunset darkens as the flowerbed breaks apart into ash motes and the hero bends/kneels over the single remaining rose on "ash".
- [07] Night at the wall: hero kneels with the held broom and sweeps the ash pile away in a breaking wave on "hid" while ash motes drift.
- [08] Friend walks up to the ash pile beside the wall, hero double-takes worried, friend grabs her head in shock on "found".
- [09] Hero presents the enormous 2.8x rose prop popping in visibly in the foreground on "rose"; friend stands arms crossed, unimpressed, on "grew tall".
- [10] Face close-up of the friend looking toward the rose, sad blue tear streaks, arms crossed and head dropping on "long, long time".
- [11] Two-shot: friend talks sternly with crossed arms while the hero reacts shocked and drops her head on "You're not sorry".
- [12] Wide shot: friend turns and walks away out of frame right while the hero stays behind with her head down on "walked away".
- [13] High-angle night shot of the hero sitting alone by the old well, sad, holding the poppy as petal dust bursts drift down.
- [14] Closer three-quarter shot: hero sits holding the poppy, looks at her hands, and cries with blue tears on "fake".
- [15] Hero stands, sighs, then nods with a resolved neutral expression while looking toward the town on "wanted to be sorry".
- [16] At the friend's door the folded 3D paper bird starts in the hero's hand, the hero reaches out, and the bird moves across to the friend's hand on "gave".
- [17] Both girls stand at the doorway in silence, heads dropping and sighing, with the paper bird resting in the friend's hand; no talk animation.
- [18] Hero kneels beside the tiny white daisy that pops in from the ground on "grew", then smiles through tears on "anyway".
- [19] Morning: friend kneels, the white tulip on the ground is picked up into her hand on "picked", and she presents it smiling while the hero waves.
- [20] Closing wide: hero talks to camera beside the friend as the full garden of red and white flowers pops back into bloom on "not a gift".

## Kept WARNs

The only kept project preflight WARN is the legacy narration `[07]`/`[16]` promise notice
("stolen/taken/hidden/missing — animate that exact change"). Both are genuinely animated:
shot 07 breaks the ash pile away with the held broom on "hid", and shot 16 moves the physical
`visible_paper_bird` from the hero's hand to the friend's hand on "gave". The builder's other
staging warnings are non-blocking framing/style notices and are not narration mismatches.

## Self-review answers

1. **Mute the film — can you follow it?** Yes. Without sound the physical chain reads: flowers
   grow from apologies, sunset turns them to ash, the rose pops but the friend walks away, the
   yellow paper bird changes hands at the door, the tiny white daisy grows, and the morning
   pickup and full garden close the story. Every turn is a visible state change.
2. **Three most important lines — where is the named thing at its word?** The red rose bush is
   visibly popped in frame on "rose popped" (shot 03); the 3D paper bird visibly travels from
   the hero's hand to the friend's hand across "gave" (shot 16); the white tulip visibly leaves
   the ground and lands in the friend's hand on "picked" (shot 19). All three are visible in
   the fresh scale-0.5 smoke tiles and anchor frames at their cue words.
3. **Every WARN kept and why.** Only the legacy `[07]`/`[16]` promise reminder is kept, because
   both promise changes are explicitly animated in the v3 autokey (broom sweep / ash break wave
   and physical paper-bird handoff); nothing in the story is left as "believe me bro".
4. **Did you look at the finished file?** The fresh full-shot smoke sheets at scale 0.5 were
   watched tile-by-tile for this review. The final MP4 is not rendered on this machine (owner
   rule: full Chromium renders run on GitHub Actions only); it will be watched from the Actions
   artifact/release after dispatch of `render.yml` with
   `InThisTownEveryApologyGrowsAFlower`.

## Not done here

- The final MP4 is **not** rendered locally (owner-machine rule); dispatch
  `.github/workflows/render.yml` with `InThisTownEveryApologyGrowsAFlower`.
- Sound was mixed by numbers (`-14.8 LUFS`), not heard: an agent cannot listen.
