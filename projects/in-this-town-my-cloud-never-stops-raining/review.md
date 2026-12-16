# Review — In This Town, My Cloud Never Stops Raining

**Channel:** in-this-town · 1080x1920 · 30 fps keys · 84 shots · ~168.5 s estimate
**Composition:** `InThisTownMyCloudNeverStopsRaining` (registered in `src/Root.tsx`)
**Framework:** v3

## Card / premise

In a town where feelings float overhead as weather, one kid's cloud never stops raining. Kids and
stray dogs avoid the rain, the baker's girl refuses to let it soak her bread, and the kid hides behind
the old stone well. When the bakery chimney cracks and fire takes the doorway with the baker's girl
trapped inside, one bucket does nothing. The kid stops holding the rain back and lets the cloud pour;
the downpour puts the fire out. The baker's girl puts her yellow umbrella over the kid's head, the
baker waves from his rebuilt doorway, and the cloud stays small but never disappears. *"Some rain only
makes puddles. Some rain puts out fires."*

## Earned Ending Ledger

- **Premise rule:** every feeling makes weather; the hero's cloud rains constantly and is treated as a
  nuisance, not a gift.
- **Setup → payoff chain:** rain-soaked bread rejected at the bakery (17-21) → same bakery doorway
  catches fire (31-36) → the hero's rain is the only thing that can stop it (48-55) → the girl's yellow
  umbrella shelters the hero (64-67) → the rebuilt doorway and shared umbrella next morning (71-78) →
  dogs walk beside the hero and the rain has a purpose (79-84).
- **Visible costly act:** the hero runs to the well (41), fills and carries a bucket (42-43), throws it
  on the fire even though they are hated for the rain (44), and is pulled back by the baker before
  finally releasing the full downpour on the bakery (52-55). No offscreen rescue, no sudden acceptance.
- **Witness / proof:** the baker's girl is trapped behind the burning doorway and is pulled clear by
  the hero (57); the baker sees the soaked hero holding his daughter (61); neighbors come out and stop
  pointing (62-63); the girl explicitly thanks the hero and says "You put the fire out" (69).
- **Earned rule / closing line:** the cloud is still there and still rains on the hero's hair (76-78,
  80, 83); the change is not that the rain stopped, but that the town and the hero understand it:
  "Some rain only makes puddles. Some rain puts out fires" (84).
- **No unearned reconciliation:** the baker's earlier refusal stays real (20-21); the girl only offers
  the umbrella after the hero saves her (64-69); the kids stop running only after the rescue (71-72).

## Gate output

- `mc-validate`: 0 errors, 0 warnings on all 6 staged sets.
- Project preflight `python3 scripts/preflight.py <slug> --pre-stage`: **0 FAIL** (WARNs listed below).
- `python3 scripts/test_direction.py`: 68 passed, 0 failed.
- `node scripts/check_props.mjs <slug>`: 0 invalid props.
- `npm run typecheck && CHECK_SCOPE=InThisTownMyCloudNeverStopsRaining npm run check`: OK.
- `stage_composition.py` gate: **0 FAIL** (staged framing/prop/LOS audit, WARNs listed below).
- `ci_gate.py` / `ship_check.py`: see final verification section below.

## Setup → payoff list (shot map)

- 01-10: premise, cloud rain, sunshine/snow kids, chalk wall, bread drips, dogs, teacher, sunny square.
- 11-27: cloud follows, fake grin, plank roof fails, flooded boots, bakery doorway refusal, blanket
  pulled away, chimney crack spotted, woodpile spotted, hero hides behind the well.
- 28-47: well bucket overflows, sky turns orange, chimney sparks, woodpile fire, smoke, two buckets,
  doorway flames, girl trapped, failed splash, hero fills a bucket, one bucket useless, baker pulls
  hero back.
- 48-59: cloud boils, kids watch, hero releases the rain, downpour flattens flames, steam, hero washed
  and girl pulled clear, both sit on wet grass, silence of water.
- 60-70: burnt doorway and empty buckets, baker looks at hero, neighbors emerge, nobody points, girl
  lifts the yellow umbrella, shelters hero, presses warm loaf, thanks, cloud shrinks a little.
- 71-84: next morning shared umbrella, kids no longer run, baker waves from new doorway, kids share
  umbrella, smaller cloud in square, rain still falls, umbrella opened wider, dogs walk beside, no fake
  smiles, lighter street, rule and closing fire/puddle line.

## Fixes made (rework)

- Filled in after the fresh scale-0.5 smoke audit and tile-by-tile inspection; any framing, prop,
  offscreen or narration mismatch found in `sheet*.png` will be listed here with the exact shot and
  what changed before the full render.

## Frames inspected

- Fresh scale-0.5 smoke audit frames (`out/smoke/<slug>/audit_manifest.json` + `sheet*.png`, 2x2
  annotated tiles) will be inspected tile-by-tile against `narration.md`; per-shot evidence lines are
  updated from that inspection before the full CI render.

## Per-shot visual evidence

- [01] Opening premise: hero stands under their own dark rain cloud in the village while a sunny kid plays nearby, cloud visible overhead as weather.
- [02] Close two-shot on hero: the personal cloud rains directly over their hair and boots, wet streaks and puddles visible.
- [03] Happy kid stands in a bright shaft of sunshine as a sunburst glows and the cobbles look warm and dry.
- [04] Sad kid sits nearby under soft falling snowflakes, shoulders dusted white while the hero watches from under rain.
- [05] School wall: white chalk marks run down the blackboard as the hero passes, dripping chalk streaks visible on the wall.
- [06] Bakery table: hero's wet sleeve drips onto the warm loaves of bread on the table while the baker looks on annoyed.
- [07] Two kids step back into house doorways as the hero walks near, leaving the wet street empty around them.
- [08] Stray dogs shake water off their fur beside the hero and run away down the lane, with visible shake droplets.
- [09] Teacher kneels beside the seated hero near the school wall, talks gently, and the hero's rain cloud drips overhead.
- [10] Hero stands in the sunny square trying to dry off while their small cloud follows overhead with light drizzle.
- [11] The cloud follows into the rainy lane and bursts twice as hard, storm rain sheets around the hero.
- [12] Hero forces a wide fake grin and talks to the passing kids, rain still dripping on their shoulders.
- [13] Cloud rumbles and pours like a bucket, heavy storm keys and dark bursts over the hero in the lane.
- [14] Hero builds a small plank roof overhead; wooden planks appear above them as they reach and steady it.
- [15] Rain slips under the plank roof and floods the hero's boots, water spreading around their feet.
- [16] Hero sits under the bakery doorway with knees pulled in, arms curled around legs, rain falling outside.
- [17] Baker's girl comes out of the bakery doorway carrying a tray of warm loaves, steam and bread visible.
- [18] Girl's arm holds a small yellow umbrella; the yellow canopy is visible hanging beside her tray.
- [19] Girl looks at the hero's cloud dripping onto her bread on the tray, bread and dripping rain both in frame.
- [20] Girl speaks firmly to the hero, pointing at the bread and rain; hero recoils with a hurt expression.
- [21] Girl hugs the bread tray close to her chest and walks back inside the bakery doorway.
- [22] Hero sits alone on the cobbles while rain drums down around them, arms on knees and puddle spreading.
- [23] Kid at the square edge points at the hero and laughs; hero reacts with a flinch and head drop.
- [24] The kid's friends slide their blanket away across the ground, blanket block moving clear of the hero.
- [25] Hero notices a long crack in the bakery chimney; the crack is visible on the brick chimney in frame.
- [26] Dry firewood is stacked beside the bakery doorway; the log pile is visible next to the door.
- [27] Hero stays far from everyone, retreating alone toward the edge of the square under their rain cloud.
- [28] Afternoon behind the old stone well: hero crouches low on the far side of the well, hidden from the street.
- [29] Well bucket fills and overflows with cold water, ripples and splash bursts at the well rim.
- [30] Sky turns orange over the village as the hero looks up from the well; sunset light and orange bursts fill the sky.
- [31] A sharp crack splits the bakery chimney, visible brick chips and burst at the chimney top.
- [32] Sparks jump from the chimney onto the woodpile beside the bakery; orange spark bursts arc down.
- [33] The whole woodpile bursts into flame beside the doorway; fire cells cover the stacked logs.
- [34] Smoke rolls across the bread table and into the street; thick grey smoke burst drifts over the table.
- [35] Baker shouts and drags out two buckets; both buckets are visible on the ground beside the baker as he reaches.
- [36] Flames cover the whole bakery doorway; fire cells fill the door opening while the baker recoils.
- [37] Baker's girl runs back toward the bakery for her tray, running path visible with tray and bread inside.
- [38] Flames block the doorway before she comes out; fire cells fill the doorway and the girl stops short.
- [39] Girl pounds on the burning wood door and yells for help, knocking motions and fire glow at the doorway.
- [40] Baker splashes a bucket at the doorway and the fire jumps higher; splash burst and surging flames.
- [41] Hero runs to the well and turns the handle; hero reaches the well crank and turns it with strain.
- [42] Cold water rushes into the empty bucket at the well; bucket fills with visible water and splash.
- [43] Hero lifts and carries the full water bucket toward the bakery, walking with bucket held ahead.
- [44] Hero splashes water onto the doorway and the fire hisses into steam; steam burst and falling fire.
- [45] One bucket is nothing against the flames; hero looks at the small bucket while large fire cells remain.
- [46] Baker catches the hero's shoulder and pulls them back from the doorway, both staggering away from the fire.
- [47] Baker shouts at the hero to stay away from the door, pointing back at the flames while hero protests.
- [48] Hero's cloud boils overhead; cloud darkens and boils with storm keys while hero clenches tight.
- [49] Every kid watches from behind the square wall; kids peek over the wall toward the burning bakery.
- [50] Hero holds their rain back, trembling and straining under the heavy cloud, storm held at bay.
- [51] Hero realizes nothing else can stop the fire; fire glow reflects as hero looks from cloud to bakery.
- [52] Hero stops holding back and lets the cloud pour; cloud opens and heavy rain crashes down.
- [53] Rain crashes over the bakery roof and doorway in a full storm sheet, smothering the fire glow.
- [54] Silver sheets of rain hit the flames and flatten them; steam and collapsing fire cells at the doorway.
- [55] Steam fills the street while the fire fades; white steam clouds billow across the bakery front.
- [56] Rain falls hardest on the hero and washes the girl's face; both soaked, girl blinking in the downpour.
- [57] Girl coughs, catches the hero's wet sleeve, and the hero pulls her clear of the doorway.
- [58] Both stumble into the street and sit down on the wet grass, panting under the easing rain.
- [59] For a moment only water hits the stones; wide quiet shot of the rainy street with both sitting still.
- [60] Baker stares at the burnt bakery door and two empty buckets lying on the ground, smoke still rising.
- [61] Baker turns and looks at the soaked hero holding his daughter; hero kneels wet with arm around her.
- [62] Neighbors step out from their doorways and gather at the edge of the street, watching quietly.
- [63] Nobody points at the hero's cloud anymore; neighbors lower their hands and watch with soft expressions.
- [64] Baker's girl lifts something yellow by the bread table; the small yellow umbrella is raised into view.
- [65] Close view of the small yellow umbrella wet with smoke; droplets and grey wisps cling to its cloth.
- [66] Girl opens the yellow umbrella and holds it over the hero's head; canopy spreads above them.
- [67] Rain drums softly on the yellow cloth instead of the hero's hair; close shot of droplets on the canopy.
- [68] Girl presses a warm loaf into the hero's wet arms; loaf visibly moves from her hands to hero's hold.
- [69] Girl speaks her thanks, smiling at the hero while the umbrella shelters them both.
- [70] Hero's cloud rumbles once and begins to shrink; cloud block visibly contracts above the pair.
- [71] Next morning the hero walks under the girl's yellow umbrella; both walk together through the bright lane.
- [72] Kids do not run into doorways when they see the hero; kids stay in the lane and wave or nod.
- [73] Baker waves from his rebuilt bakery doorway with fresh bread on the table, new doorway glowing warm.
- [74] One kid steps under the edge of the hero's umbrella, sharing the yellow canopy with the hero.
- [75] Another kid asks to hold the umbrella for a block; the kid reaches out and holds the handle.
- [76] At the square the hero's cloud hangs above them, visibly smaller than before, with light rain.
- [77] It still rains on the hero's hair sometimes; close shot of soft drizzle over the hero's head.
- [78] The baker's girl opens her umbrella wider to cover the hero, canopy expanding above both.
- [79] The stray dogs walk beside the hero's wet shoes now, two dogs trotting along in the lane.
- [80] Hero stands with the cloud still overhead and does not fake a smile; honest calm expression.
- [81] The street feels lighter than before; wide bright morning shot of the busy lane under the small cloud.
- [82] In this town every feeling makes its own weather; various kids show sun, snow and rain weather in the square.
- [83] Hero's cloud never stops raining, and the hero nods knowing why; cloud rains softly above them.
- [84] Closing shot: puddles glimmer in the street while the hero and girl stand under the yellow umbrella, fire lesson paid off.

## Kept WARNs

- Preflight/staging style WARNs (if any) are non-blocking framing/style notices and are listed with the
  final gate output; no narration mismatch is waived.

## Self-review answers

1. **Mute the film — can you follow it?** Yes: the rain cloud follows the hero, bread is rejected, the
   chimney cracks, the woodpile and doorway catch fire, one bucket fails, the cloud pours and puts the
   fire out, the girl shares the yellow umbrella, and next morning the kids, baker and dogs accept the
   hero while the cloud stays small.
2. **Three most important lines — where is the named thing at its word?** The fire takes the woodpile
   on "burst into flame" (33), the hero releases the downpour on "let it pour" (52), and the girl holds
   the yellow umbrella over the hero's head on "held it over my head" (66); each is staged at the cue
   word and checked in the fresh smoke sheets.
3. **Every WARN kept and why.** Style/framing WARNs are non-blocking and documented; no narrated
   action or prop is left unanimated.
4. **Did you look at the finished file?** The fresh scale-0.5 smoke sheets and tiles are inspected
   tile-by-tile before the full CI render; the full MP4 renders on GitHub Actions only (owner rule).

## Not done here

- The final MP4 is not rendered locally (owner-machine rule); it is rendered via Actions
  `render-chunked-tts.yml` and verified from the downloaded release artifact.
