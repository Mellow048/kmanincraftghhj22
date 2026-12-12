# 06 — In This Town Under the Mountain, I Hid a Cat in My House

**State: built, rendered twice on GitHub, remaster uploaded — owner says it still fails. Needs a real improvement pass before anyone calls it done.**

Snapshot: `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house/` (copied unchanged from the
SafeSmall repo, where it was made). The engine does not look in this folder: to work on it, put it
back at `projects/in-this-town-under-the-mountain-i-hid-a-cat-in-my-house/` on a working branch —
after checking whether the dense engine has the cat mob (see Port notes).

## What this film is

98 narration lines, ~174s. Baby creeper kid rescues a wet cat at the cave mouth in a barrel-box,
hides her from Elder Hiss ("Gunpowder! Lots and lots of gunpowder!"), she escapes the fish trap,
panics the square, the First Fall story explains the fear, the cat's owner (a player kid) reclaims
her at the gate, and the kid leaves a fish by the gate every morning just in case.

## History the next person must know

- It went through many owner-rejected versions: weak hook, cave reading as a village street, tiny
  gunpowder package, sprinting/teleporting walks, cat/box beats narrated but not shown, elder
  spawning in, cardboard-cat ending, TTS too fast. All of those were "fixed" at least once.
- The remaster render (`render.yml`, SafeSmall) still used a **stale audio mix**: `sound.json` had
  been changed (sad track from the gate reveal, carried to the end) without rebuilding `mix.mp3`.
  The mix was rebuilt afterwards (174.07s, −14.8 LUFS). **Lesson: gate PASS (0 FAIL) never proved
  the film qualified — the gate cannot catch a stale mix, an invisible cat, or a distant beat.**
- The owner's last verdict on this film: "You failed on the cat film." Treat every item below as
  still open until seen fixed in frames.

## Known problems (from still audits; verify each in frames before touching)

1. **Shot 58 camera never saw the cat.** "The cat just sat there" — camera azimuth put the cat
   behind the lens. Fixed to a profile track afterwards; the fix passed the gate but the new framing
   was never visually re-checked. **Verify first.**
2. **Shot 07 reveal is distant.** Tiny kid, cat a speck under the tree. Tightened once; verify.
3. **Shot 18 (cat walks into the box)** reads as a tail disappearing behind a barrel. The entrance
   needs a closer two-shot where the whole cat crosses into frame before the box.
4. **Shots 39/44/45** — trap wide is mostly empty street; the bolting cat is edge-cropped mid-shot;
   in the chase (45) the cat leaves frame early. All need wider/centred coverage, not tighter.
5. **Shots 67/68 (peek/step out)** — figures tiny in the top strip, empty cobble foreground.
6. **Shot 87 (dutch elder close-up)** cropped the elder's head at the frame edge. Widened; verify.
7. **Shots 30–32 fish depletion** (3→2→1) is nearly invisible at wide distance. Needs a closer
   mum/barrel medium where the count reads at full res.
8. **Shot 65 "curled up beside my feet"** — sit act doesn't read as curled on the creeper rig.
9. **Shot 50 lockdown** — door slams don't read in stills; check in motion at word frames.
10. Give the whole film the "does this qualify now?" test the owner asked for: for **every**
    narration line, the named thing must be visible at or before its word, in a frame a viewer can
    read at phone size. Mids alone are not enough — check word frames for beats (07, 18, 24–26,
    35–44, 53–57, 63–65, 83, 92–94).

## Port notes (SafeSmall → dense engine)

This film was made in the SafeSmall fork. Before staging it here, port/verify:

- Cat mob: `src/minecraft/mobs/models.ts` CAT model, `tools/mc_extract.py` alias
  `"cat": ["cat/"]`, and `cat` in `src/director/config/minecraft.json`. The ending carried cat is a
  keyed real cat mob, not a sprite — keep it that way.
- Held-prop scale wrapper in `src/minecraft/Actors.tsx` (kid barrel scale 1.7, resting box 1.25).
- Root registration line for `InThisTownUnderTheMountainIHidACatInMyHouse`.

## Files

`narration.md` (98 lines) · `sound.json` (sad `in_this_town_sad.m4a` from shot 83 to the end,
`-14 LUFS` gate in the builder) · `sets/build_sets.py` (cave + mouth, ceiling/stalactites/rock
brows for the underground read) · `anim/build_autokey.py` (all 98 shots) · `audio/` (174.07s mix).
