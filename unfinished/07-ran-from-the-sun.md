# 07 — In This Town, I Ran From the Sun

**State: built and rendered on GitHub — owner says it lacks visual storytelling and has
narration/video mismatches. Needs a story-first rework, not camera tweaks.**

Snapshot: `in-this-town-i-ran-from-the-sun/` (copied unchanged from the SafeSmall repo).

## What this film is

55 lines, ~99s. A baby piglin kid runs shade-to-shade through a sunny villager town (piglins burn
in the overworld sun — true mechanic). Three bucket attempts fail (worn/carried, rolled off a roof,
leaked). New neighbour Pip the villager kid plants four quirks — bucket, shady-side walking, shiny
gold charm, snort laugh — pays off as training for the noon-market water job: piglin kids faint in
the sun, so Pip carries water across the square under his bucket. Ends dashing shade-to-shade
together.

## What the owner found wrong (his words, paraphrased)

1. **"I have no idea where the sun is shining."** The first version used a sunset sky for a noon
   story and the shade lane was invisible. Partially fixed after his note: `sky="day"`, a sand
   square where the sun hits, dark deepslate shade bands at the building fronts/tree/well. The day
   sky still renders grey-blue and no sun disc is ever framed — the geography reads by ground
   contrast only. **This is the first thing to improve.**
2. **"Just going back and forth... shade to shade."** Travel shots (morning/dusk crossings, the
   shade tour) were people walking point A to B with nothing happening. Partially fixed (tour is
   now a walk, crossings carry purpose props) but several beats are still processions, not story:
   give each crossing a visible mini-goal/consequence on screen.
3. **Narration/video mismatches** (still open, verify in frames):
   - Shot 06: kid's water bucket is hidden behind his sword hand/body angle. Restage front-facing.
   - Shot 07 was "I wore the bucket" while the bucket sat on the ground — changed to "carried";
     verify the held bucket actually reads.
   - Shot 15: Pip filling the bucket at the well — bucket occluded by the well stones from the
     south camera. Needs a profile/east-side staging that doesn't clip the well base (one attempt
     clipped; the passing staging hides the dip).
   - Shot 17/48/55: the "gold charm" is a gold block held at the chest — reads as a gold cube more
     than a charm. If the word stays, the prop must read as worn jewellery at phone size.
   - Shot 30: Mum's water splash is out of frame at mid-shot (kid fills the frame).
   - Shot 36 "everyone stared": figures still small in the wide.
   - The piglin's default golden sword dominates several frames and fights every prop beat.

## Improvement order

1. Sun first: make noon unmistakable (sky, light ground, shade edges consistent with one sun
   direction). A viewer paused at 0:05 must be able to point at where the sun hits.
2. Re-stage 06/07/15/30 so each named prop is visible at its word.
3. Replace pure-travel shots with task beats (carry, fill, splash, hand over) — if a shot is only
   walking, cut it or give it a consequence.
4. Re-check every plant (15–18) is visible when planted, not just when paid off (48).

## Port notes

No engine changes needed beyond the SafeSmall piglin/villager mobs, which the dense engine already
has. Root registration: `InThisTownIRanFromTheSun` (see `anim/project.json`).
