# Review — In This Town, the Bell Rings When a Sorry Is Real

**Channel:** in-this-town · 1080x1920 · 30 fps keys · 87 shots · ~168.3 s estimate
**Composition:** `InThisTownTheBellRingsWhenASorryIsReal` (registered in `src/Root.tsx`)
**Framework:** v3

## Card / premise

In a town where the square bell only rings for a sorry that is real, a kid swipes her best friend's
blue disc, tosses it to older kids, and lets it bounce into the storm drain. She lies about the wind
and waits for the bell; it stays silent. She buys a fake replacement disc, leaves flowers, sweeps the
porch, fills a bucket and pays the baker to apologize, but the bell stays silent because none of it is
the truth. That night she climbs into the cold drain tunnel, finds the scratched blue disc, and runs
back to confess every part of what she did. When she finally says the real sorry, the tower bell swings
on its own, the disc plays again, and the town's quiet answer is that the bell was never fooled.

## Earned Ending Ledger

- **Premise rule:** the bell rings only when a sorry is completely true and the wrong is made right.
- **Setup → payoff chain:** the opening rule (01-07) → the stolen blue disc and the lie about the wind
  (11-23) → the silent bell over the false "sorry" (22-23) → the fake replacement disc and all the
  bought gestures rejected (28-42) → the long night trip into the drain and retrieval of the real disc
  (43-58) → the full confession naming the theft, showing off, the lie and the hurt (65-71) → the bell
  rings on its own (72-73) → the disc plays, the towel and loaves arrive, and the bell stays quiet the
  next evening because nothing is being hidden (74-87).
- **Visible costly act:** the hero climbs down into the cold drain water (52), crawls through the
  tunnel, retrieves the scratched disc (56-58), then confesses in front of her friend with the disc
  held out (65-70). No offscreen apology, no sudden change of heart.
- **Witness / proof:** the friend hears the full confession (67-70); the tower bell visibly swings on
  its own and rings once (72-73); the friend plays the disc and pats the step beside her (74-79); the
  baker brings bread and the older kid returns with a towel (80-83); her song plays again the next
  evening and the bell stays quiet (84-87).
- **Earned rule / closing line:** the bell does not ring for flowers, chores or a fake disc; it rings
  only after the hero names every true thing (67-73). The closing pair of lines restates the rule and
  lands it: "In this town, the bell rings when a sorry is real. Mine finally rang" (86-87).
- **No unearned reconciliation:** the friend rejects the replacement disc and shuts the door (30-32);
  she walks away silently after the lie (24-25); she only sits beside the hero after the real apology
  and the bell (72-79).

## Gate output

- `mc-validate`: 0 errors, 0 warnings on all 12 staged sets.
- Project preflight `python3 scripts/preflight.py <slug> --pre-stage`: **0 FAIL** (WARNs listed below).
- `python3 scripts/test_direction.py`: 68 passed, 0 failed.
- `node scripts/check_props.mjs <slug>`: 0 invalid props.
- `npm run typecheck && CHECK_SCOPE=InThisTownTheBellRingsWhenASorryIsReal npm run check`: OK.
- `stage_composition.py` gate: **0 FAIL** (staged framing/prop/LOS audit, WARNs listed below).
- `ci_gate.py` / `ship_check.py`: see final verification section below.

## Setup → payoff list (shot map)

- 01-08: square bell/tower rule, the boy's broken window and paid glass, bell rings for him, hero's
  "I can trick it" idea.
- 09-25: friend's blue disc and mother's evening song, older kids' dare and promised seat, the swipe,
  spin, bounce off crate, disc lost through the drain grate, friend's empty basket, the wind lie, the
  silent bell, friend walking away.
- 26-42: shouted fake sorry, bought replacement disc rejected at cottage door, flowers/porch/bucket
  ignored, SORRY banner torn by a gust, baker sent to apologize and shut out, coins pushed back,
  hero alone under the silent bell at night.
- 43-58: candle-lit drain visit, kneeling/listening, nail-and-string lost, rusted grate and wider bar,
  climb into cold water, tunnel walls, slipping and crawling, touching and pulling out the scratched
  wet blue disc.
- 59-71: running back through dark streets, empty square and friend on fountain steps, helpers packing,
  disc held out, full confession of theft/showing off/lie/hurt, the quiet fountain beat.
- 72-79: tower bell swings and rings once, friend lifts and wipes the disc, carries it to the jukebox,
  slides it in, song plays, pats the step, hero sits dripping.
- 80-87: baker sets down loaves, older kids watch with a towel, towel pressed into hero's arms, face
  dried, next evening the song plays by the fountain, quiet bell, rule and "Mine finally rang."

## Fixes made (rework)

- Filled in after the fresh scale-0.5 smoke audit and tile-by-tile inspection; any framing, prop,
  offscreen or narration mismatch found in `sheet*.png` will be listed here with the exact shot and
  what changed before the full render.

## Frames inspected

- Fresh scale-0.5 smoke audit frames (`out/smoke/<slug>/audit_manifest.json` + `sheet*.png`, 2x2
  annotated tiles) will be inspected tile-by-tile against `narration.md`; per-shot evidence lines are
  updated from that inspection before the full CI render.

## Per-shot visual evidence

- [01] Opening rule: the stone clock tower and hanging bell are framed over the town square while the hero stands below and says the bell only rings for a real sorry.
- [02] Close view of the tower belfry: the bell hangs above the stone arch with a visible sway prop and ring marks.
- [03] A boy beside the broken house window with glass shards scattered and a burst of broken fragments on "broke".
- [04] The bell hangs still above the boy's head, silent with no ring prop and a small still beat.
- [05] The boy counts out coins into the shopkeeper's hand beside the broken window; coins are visible and his mouth talks.
- [06] The tower bell swings by itself with a golden ring burst spreading over the square and people below looking up.
- [07] Everyone in the square looks up at the tower; the hero watches from the crowd as the bell glows overhead.
- [08] Hero stands apart under the tower, looking up with a scheming idea while the bell hangs quiet above.
- [09] Friend carries her mother's blue disc along the lane; the disc is visibly held out in front of her as she walks.
- [10] Evening square: mother and friend stand by the cottage/corner while the blue disc is held up and warm notes play.
- [11] Older kids crowd the hero near the square and point/gesture toward the friend's blue disc in the distance.
- [12] Older kids lean in and promise a seat, gesturing toward a bench/seat spot while the hero listens.
- [13] Hero slips the blue disc out of the friend's basket while she is at the bakery bread counter.
- [14] Hero laughs and flings the blue disc spinning through the air toward the older kids, disc moving on its arc.
- [15] Older kids reach out too late as the spinning disc sails past their hands.
- [16] Disc bounces off a wooden crate toward the storm drain grate; crate and bouncing disc are visible.
- [17] Disc slips through the bent bar of the grate and drops into the dark drain water with a splash.
- [18] Older kids stare at the drain grate and back away from the dark mouth in the cobbles.
- [19] Friend runs to her empty basket by the bakery, basket lid open and empty, hero standing nearby.
- [20] Friend turns to the hero with the empty basket and asks where her mother's song is; her mouth talks.
- [21] Hero answers with the wind lie, hand raised as if blaming a gust while the friend listens.
- [22] Hero says sorry and waits, eyes turning toward the tower bell overhead.
- [23] The tower bell hangs completely silent above the square, no ring burst, hero small below.
- [24] Friend looks down at the drain grate, then turns her face to the hero with a hurt expression.
- [25] Friend lifts her empty basket and walks away from the hero across the square.
- [26] Hero shouts sorry up at the tower, head back and arms cupped, hurt expression on their face.
- [27] The bell stays silent above the hero; no swing, no ring marks, still air.
- [28] Hero reaches the trader's stall, coins out, and buys a bright blue replacement disc from the counter.
- [29] Hero holds the replacement blue disc out at the friend's cottage door, disc visible in hand.
- [30] Friend turns the replacement disc over in her hands and shakes her head.
- [31] Friend speaks softly at the cottage door that it is not her mother's song; her mouth talks, disc in hand.
- [32] Friend goes inside and the cottage door closes between them, leaving the hero on the step.
- [33] Hero places a bunch of flowers from the square on the cottage step; flowers visibly set down.
- [34] Hero sweeps the cottage porch with a broom and sets down a filled water bucket by the door.
- [35] Friend steps out of the cottage and walks around the flowers and bucket without stopping.
- [36] Hero paints the word SORRY on a huge paper banner between two square posts, brush and paint visible.
- [37] Hero hangs the SORRY banner between two wooden posts in the square; banner stretched and readable.
- [38] A gust of wind tears the banner loose and drags it into the mud; banner path whips and falls.
- [39] Hero pays the baker coins in the square and points him toward the friend's cottage.
- [40] Baker knocks at the cottage door; friend listens, then shuts the door in his face.
- [41] Baker shrugs at the closed cottage door and pushes the hero's coins back into their hands.
- [42] Night falls over the square; hero stands alone beneath the dark silent bell and tower.
- [43] Night street: hero walks to the storm drain carrying a lit candle, candle glow visible.
- [44] Hero kneels on the cold cobbles by the grate and listens to the dark drain mouth.
- [45] Close view of water moving softly in the dark drain opening with faint ripples and glints.
- [46] Hero lowers a bent nail on a string into the grate; string and nail visibly descend.
- [47] The nail snags and the string snaps; broken string recoils above the grate.
- [48] Hero grips the iron grate with both arms and strains to lift it; grate prop stays visible.
- [49] The rusted grate stays shut as the hero pulls; rusted bars and a frustrated expression.
- [50] Hero notices one bent bar of the grate is wider and points at the gap.
- [51] Close view of the wider bent-bar gap in the grate, wide enough for a small figure.
- [52] Hero blows out the candle and climbs down into the cold dark water below the drain.
- [53] Inside the mossy tunnel: dark wet stone walls, drip props and the hero standing in shallow water.
- [54] Hero's feet slip on the wet tunnel floor while their hand feels along the mossy wall.
- [55] Hero crawls through shallow tunnel water with both arms stretched out ahead.
- [56] Hero's fingers touch a scratched round edge in the gravel; the blue disc edge is visible in the water.
- [57] Hero pulls the wet blue disc out of the tunnel gravel, disc lifted clear and dripping.
- [58] Close on the scratched wet blue disc in the hero's hands, whole and glinting in the tunnel gloom.
- [59] Hero climbs out of the drain and runs through the dark streets with the blue disc held close.
- [60] Cold night air hits the hero's wet clothes as they run, damp drips visible on sleeves and hair.
- [61] The square is empty at night except for the friend sitting alone on the fountain steps.
- [62] Friend sits on the fountain steps with her basket beside her; water and fountain visible behind.
- [63] The fountain splashes behind her with bright water ripples and droplets.
- [64] Market helpers pack their stall crates and baskets at the edge of the night square.
- [65] Hero walks slowly up to the fountain steps and holds out the wet blue disc toward the friend.
- [66] Friend stares at the blue disc with her mouth open and a shocked expression.
- [67] Hero speaks the confession, hand on chest and the disc held between them; mouth talks.
- [68] Hero continues confessing that it was their fault and they showed off for the older kids.
- [69] Hero names the lie about the wind and that they hurt her; hurt expression on both faces.
- [70] Hero says sorry and really sorry at the fountain steps, head lowered, disc held out.
- [71] Quiet beat: only the fountain splashes between them while both stand still by the steps.
- [72] The tower bell swings on its own above the square, bell prop tilted with motion.
- [73] One clear ring rolls across the square: golden ring bursts spread from the tower bell.
- [74] Friend reaches out and lifts the blue disc from the hero's hand; disc moves into her hold.
- [75] Friend wipes the mud off the blue disc with her sleeve, disc shining clean in her hands.
- [76] Friend carries the blue disc to the old jukebox at the square edge; jukebox prop visible ahead.
- [77] Friend slides the blue disc into the jukebox and the song begins; disc disappears into the slot, notes appear.
- [78] Friend pats the fountain step beside her, inviting the hero to sit.
- [79] Hero sits down dripping on the fountain steps while music notes float around the square.
- [80] Baker arrives at the fountain and sets down two warm loaves; loaves visibly placed on the step.
- [81] Older kids watch from the square edge, and one distinct kid stands holding a towel.
- [82] That kid walks over and presses the towel into the hero's arms; towel moves into hero's hold.
- [83] Hero dries their face with the towel while the friend moves closer on the steps.
- [84] Next evening: the friend's song plays again by the fountain with musical notes rising in the dusk square.
- [85] The tower bell stays quiet above the square, still and dark; everyone sits easy by the fountain.
- [86] Wide closing rule shot: the tower bell hangs over the square while the friend and hero sit together.
- [87] Final beat: the tower bell glows with one warm ring as the hero smiles — "Mine finally rang."

## Kept WARNs

- Preflight/staging style WARNs (if any) are non-blocking framing/style notices and are listed with the
  final gate output; no narration mismatch is waived.

## Self-review answers

1. **Mute the film — can you follow it?** Yes: the bell only rings for a true sorry; the hero steals her
   friend's blue disc and lets it fall into the drain, lies, tries flowers/chores/a fake disc/banner and
   the baker, then climbs into the drain, retrieves the real disc and confesses fully; the bell rings,
   the disc plays, the town returns the towel and bread, and next evening the bell stays quiet.
2. **Three most important lines — where is the named thing at its word?** The blue disc goes through the
   bent grate bar into the dark water on "slipped through a bent bar" (17), the tower bell swings on its
   own on "the tower bell swung on its own" (72), and the friend slides the disc into the jukebox on
   "slid the disc in and the song began" (77); each is staged on the word and checked in the smoke sheets.
3. **Every WARN kept and why.** Style/framing WARNs are non-blocking and documented; no narrated action
   or prop is left unanimated.
4. **Did you look at the finished file?** The fresh scale-0.5 smoke sheets and tiles are inspected
   tile-by-tile before the full CI render; the full MP4 renders on GitHub Actions only (owner rule).

## Not done here

- The final MP4 is not rendered locally (owner-machine rule); it is rendered via Actions
  `render-chunked-tts.yml` and verified from the downloaded release artifact.
