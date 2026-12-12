# 08 — In This Town, Nobody Threw Anything Away

**State: built and rendered on GitHub — owner found narration/video mismatches and fake props.
Needs a prop-legibility pass.**

Snapshot: `in-this-town-nobody-threw-anything-away/` (copied unchanged from the SafeSmall repo).

## What this film is

48 lines, ~85s. A town that keeps everything. Witch kid Rue hoards string, gray wool, unlabeled
bottles, and sneezes at flowers — then the school bridge breaks and her porch junk becomes the
rope bridge (string tied cliff-to-cliff, wool tied along it and under shoes, bottles were glue).
The class crosses; Mum realises Rue planned it; the porch becomes a labelled bridge-repair shelf.

## What the owner found wrong

1. **Fake props first version:** the "boat" was a plank cube, "sticky glue" was invisible, placed
   wool items rendered as huge dark cubes. The owner's rule: *if the narration names something
   that doesn't exist as a vanilla item, build a voxel model of it.*
2. Partially fixed: the boat is now a voxel model built into the set (hull, raised ends, snapped
   mast, torn sail) west of the kid's home, and the glue line became "Rue tied gray wool along the
   string" (held wool + reach). **Still open:** the hull camouflages against the house wall (made
   white concrete; it reads as a pale strip, not yet as a boat). Give it a placement/silhouette a
   viewer identifies instantly — profile against open ground, not against the wall.
3. **Gorge wides are distant:** shots 17/23/31/32/33/48 frame the bridge from 10–15m; figures are
   tiny and the pit barely reads at phone size. The cliff beats need medium coverage (west cliff,
   rope, crossing feet), not one far wide.
4. **Rue's props cluster at her face:** on the villager/witch rig the held string/bottle anchor at
   nose height and read as a beard in close-ups (shots 10/12/37). Restage so props sit in hands
   away from the face, or keep props in wide/medium only.
5. **Porch pile (shots 10–16)** was supposed to grow visibly; in frames it reads as one dark barrel
   cube with tiny items hidden behind Rue. Grow it in silhouette (stacked, lit, against the porch).
6. **Shots 41/42:** two-shot with backs to camera, then the hug was a solo mum close-up. Faces and
   the hug must read frontally.
7. Rue is a "baby witch" in the cast but baby witch models aren't built — she renders near adult
   size next to the baby villagers. Accept and stage for it, or cast her as an older kid witch in
   the narration.

## Improvement order

1. Boat silhouette that reads in one frame, in shots 06/07/40/45.
2. Gorge coverage pass (17/23/24/28/31/32): closer mediums, rope and feet visible.
3. Prop-at-face fix for Rue close-ups (10/12/37); porch pile silhouette (14).
4. Faces for 41/42.

## Port notes (required before this stages in the dense engine)

- **Witch texture key:** SafeSmall's `models.ts` had to change the WITCH model's
  `defaultTexture` from `entity/witch/witch` to `entity/witch` (the vanilla file is
  `entity/witch.png`). Without it staging fails with `MOB_NO_TEXTURE: mob "witch"`.
- Root registration: `InThisTownNobodyThrewAnythingAway` (see `anim/project.json`).
- The gorge is built in `sets/build_sets.py` (trench with stone bottom, flush bridge stubs at y=-1,
  broken posts off the crossing path).
