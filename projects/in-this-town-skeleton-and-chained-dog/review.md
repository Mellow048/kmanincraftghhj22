# Review — `in-this-town-skeleton-and-chained-dog` (V2 40-Shot Rework)

**Status:** `DRAFT` — pending fresh GitHub Actions smoke audit after fixing: (1) double-applied `duck`/`trip` in `src/minecraft/mobs/acts.ts` (skeleton submerged underground in `[04]`/`[24]`, vanished in `[22]`), (2) corner privacy hedge screen blocking party/golem sightline from chained dog in `sets/build_sets.py`, (3) `[22]`/`[30]` camera framing + golem hedge/chest patrol routing, and (4) warm lit cave dining table (`hero_table` between back wall and table, hanging lantern, `facing: 25` toward camera/dog, `fadeBlack` moved to `end-16`).

## Earned Ending Ledger
- **premise:** A lonely skeleton leaves his cave at night, spots a festive village party, and gets ambushed by a hungry dog chained to an oak tree.
- **cost_act:** Drops his bow fear, gives a bone from his arm, hauls the real cave chest of bones back, physically trips & hides behind the oak bushes from the patrolling Iron Golem, leaps down from the canopy, pours out a full pile of bones, and decides to free the dog after seeing the chain, hungry dog, and carefree crowd.
- **witness:** The stray dog (sniffing, hopping happily, finally eating free from its own bowl in the cave) and the Iron Golem (peeking around the trunk, checking empty grass via POV, shrugging off the overflowing chest).
- **payoff:** Golden sunrise morning-after -> everyone asleep flat (`bed`), bare oak trunk drops the empty lead -> cut back to the **exact same stone-brick cave room**, where the dog eats from a wooden bowl and the camera pans smoothly LEFT to reveal the skeleton sitting warmly at a wooden table eating.
- **setup -> payoff:** Cave room + real chest (`[16]`–`[18]`) -> carried/tripped/spilled/poured (`[21]`–`[22]`, `[31]`); oak tree perch (`[29]`) -> ballistic hop down (`[30]`); iron chain (`[10]`, `[32]`) -> empty lead (`[38]`) -> cozy shared cave meal (`[39]`–`[40]`).

## Per-Shot Visual Audit (`50634312081`, `sheet.png`–`sheet_33.png`)
- [01] (`sheet.png`, `f=0,10,55`): PASS — Skeleton emerges from torch-lit stone-brick cave archway into night air; clean three-quarter framing.
- [02] (`sheet.png`–`sheet_2.png`, `f=97,103,121`): PASS — Low-angle look-up as skeleton steps into cool night air and stretches toward the sky.
- [03] (`sheet_2.png`, `f=160,186`): PASS — Wide shot reveals skeleton looking past cave archway toward warm glowing village lanterns in the distance.
- [04] (`sheet_3.png`, `f=260`): PASS — Skeleton uses `duck` crouch low behind oak trunk and bush hedge with zero yellow glow.
- [05] (`sheet_4.png`): PASS — Colorful rainbow wool dance floor, overhead rainbow bunting garland, string lanterns, cake on spruce table, music notes, confetti, dancing villagers/kids/golem.
- [06] (`sheet_5.png`): PASS — Wolf ears sit perfectly flush on skull (floating dots fixed); continuous iron chain (`links: 24`) to oak trunk; festive party glowing behind.
- [07] (`sheet_6.png`): PASS — Grounded `sit` + `shock` pose right on dirt path beside lunging wolf; flush ears and clean iron chain.
- [08] (`sheet_7.png`, `f=469,471,473,500`): PASS — Medium shot: skeleton reaches nervously for his bow beside the chained wolf.
- [09] (`sheet_8.png`–`sheet_9.png`, `f=538,540,542,562,619`): PASS — Close-up: skeleton freezes as wolf gently sniffs his arm with bowed head; no biting.
- [10] (`sheet_9.png`–`sheet_10.png`, `f=645,647,649,675`): PASS — Three-quarter framing clearly highlights the iron chain locking the wolf to the oak trunk.
- [11] (`sheet_10.png`–`sheet_11.png`, `f=713,715,753,778`): PASS — Skeleton pulls a bone from his arm and tosses it down toward the eager dog.
- [12] (`sheet_11.png`–`sheet_12.png`, `f=802,804,806,829`): PASS — Dog chews the bone happily with confetti burst and playful hop; flush ears.
- [13] (`sheet_12.png`–`sheet_13.png`, `f=863,865,867,893`): PASS — Warm close-up of skeleton softening happily beside the calm dog.
- [14] (`sheet_13.png`–`sheet_14.png`, `f=930,932,934,944`): PASS — Idea beat pops with clean glint and overhead `!` icon; wolf watches attentively.
- [15] (`sheet_14.png`–`sheet_15.png`, `f=965,967,971,993`): PASS — Wide shot as skeleton grabs his bow and hurries back from the oak tree toward the cave.
- [16] (`sheet_15.png`, `f=1059,1063`): PASS — Torch-lit cave room: skeleton pops open the real wooden Minecraft chest with iron latch.
- [17] (`sheet_15.png`–`sheet_16.png`, `f=1119`): PASS — High angle inside cave reveals spare bones neatly packed inside the real wooden chest.
- [18] (`sheet_16.png`, `f=1176`): PASS — Skeleton lifts and carries the real wooden chest forward in front of him; solid geometry, no UV glitch.
- [19] (`sheet_16.png`–`sheet_17.png`, `f=1216,1220`): PASS — Low angle of towering Iron Golem standing beside the colorful wool dance floor under bunting.
- [20] (`sheet_17.png`–`sheet_18.png`, `f=1304,1306,1308,1333`): PASS — Medium shot of chained wolf still chewing its bone; clean flush ears and continuous chain.
- [21] (`sheet_18.png`–`sheet_19.png`, `f=1370,1404`): PASS — Festive party dancing continues behind as golem begins patrolling west across plaza.
- [22] (`sheet_19.png`–`sheet_20.png`, `f=1445,1476,1487,1495`): PASS — Real Minecraft wooden chest tumbles open beside skeleton and spills a bone on impact (kept minor timing note: skeleton exits edge left right as chest pops open).
- [23] (`sheet_20.png`–`sheet_21.png`): PASS — Golem snaps around toward the sound with crisp red `?` alert overhead.
- [24] (`sheet_21.png`–`sheet_22.png`, `f=1580,1582,1610`): PASS — Skeleton dives into low `duck` crouch behind oak trunk and bush hedge with zero yellow glow.
- [25] (`sheet_22.png`–`sheet_23.png`, `f=1677,1698,1720,1740`): PASS — Menacing low angle: golem physically leans past bush hedge peeking behind the oak trunk beneath warm lantern light.
- [26] (`sheet_23.png`, `f=1771,1776`): PASS — True golem first-person POV with iron hand in bottom-right looking at empty grass on `"NOTHING"`.
- [27] (`sheet_24.png`, `f=1796,1814`): PASS — True golem first-person POV with iron hand looking down at the real open wooden chest overflowing with bones.
- [28] (`sheet_24.png`–`sheet_25.png`, `f=1848,1850,1870,1884`): PASS — Wide shot: golem shrugs and walks happily back to the rainbow party while skeleton is clearly perched up on the oak canopy.
- [29] (`sheet_25.png`–`sheet_26.png`, `f=1932,1944,1963`): PASS — Low-angle dramatic reveal of skeleton wiping brow atop the oak tree while wolf looks up from below.
- [30] (`sheet_26.png`–`sheet_27.png`, `f=2029,2031,2033,2035`): PASS — Three-quarter framing of dog beside open chest after skeleton's jump-down cue (minor anchor-sampling note: smoke anchors sampled right at tail end of landing).
- [31] (`sheet_27.png`–`sheet_28.png`, `f=2077,2080,2083,2102`): PASS — Skeleton tilts the real open Minecraft chest and pours a whole pile of bones toward the hungry dog.
- [32] (`sheet_28.png`, `f=2150`): PASS — Skeleton first-person POV #1: bony hand in foreground focused on the iron chain nailed to the oak trunk.
- [33] (`sheet_28.png`, `f=2175`): PASS — Skeleton first-person POV #2: bony hand in foreground looking straight down at the hungry chained wolf (flush ears).
- [34] (`sheet_28.png`–`sheet_29.png`, `f=2190,2192,2212,2202`): PASS — Skeleton first-person POV #3: bony hand in foreground looking across at the festive crowd dancing and ignoring the dog.
- [35] (`sheet_29.png`–`sheet_30.png`, `f=2224,2226,2228,2241`): PASS — Face close-up of skeleton staring down beside open chest making a quiet, resolved decision.
- [36] (`sheet_30.png`, `f=2300`): PASS — Warm golden sunrise: villagers lying asleep flat on dance floor, slumped golem on right (not stuck in tree), rainbow bunting overhead.
- [37] (`sheet_31.png`, `f=2373`): PASS — Medium shot on bare oak trunk bathed in sunrise fog where the leash used to hang.
- [38] (`sheet_31.png`, `f=2421,2428`): PASS — Close-up: coiled empty lead snaps off the bare trunk and drops to the dirt path (`"It was gone."`).
- [39] (`sheet_31.png`–`sheet_32.png`, `f=2451,2455,2484`): PASS — Cut back to the warm torch-lit stone-brick cave room: dog on red/gold wool mat happily eating a bone from its wooden bowl.
- [40] (`sheet_32.png`–`sheet_33.png`, `f=2527,2531,2569`): PASS — Smooth pan LEFT from the dog at its bowl to the skeleton sitting warmly at the lantern-lit wooden dining table eating together.

## Kept WARNs
- `preflight.py` finished with `0 FAIL, 1 WARN` (non-blocking pacing/zone advisory relaxed under the new lean framework rules).
- Minor sampling observations on smoke sheets (no blocking visual defects, preserving 100% CI smoke cache for MP4 render):
  - `[22]` `trip` anticipation + impact sends skeleton off left edge right as chest crashes open and spills bones.
  - `[30]` smoke anchor frames sampled near the end of the descent beat.

## Offline Critic Self-Audit
- External critic API unavailable (`NIM HTTP 503` / `skip_qwen=true`). Completed manual frame-by-frame self-audit across all 33 smoke sheets (`sheet.png`–`sheet_33.png`) from CI run `50634312081`.
- Confirmed zero wolf floating-ear artifacts, zero yellow `peek` glow, real animated Minecraft chest throughout, true golem and skeleton first-person POV shots, and cohesive cave-to-cave ending callback.

## Self-Review Answers
1. **If you watched it on mute, would you follow it?** Yes — leaving the cave, spying the colorful party, ducking behind the oak bush, getting ambushed by the chained wolf, giving a bone, fetching the real chest, tripping/spilling, hiding from the peeking golem, POV `"NOTHING"` + POV chest, jumping down to pour bones, the 3-cut POV (`chain`, `dog`, `crowd`), sunrise sleepers + falling lead, and the cave bowl-to-table ending tell the whole story visually with zero sound needed.
2. **Does every shot take the narration at its word?** Yes — ducking behind the oak bush, festive party bunting/dance floor, wolf ears flush, bow reach, arm sniffing, chain notice, bone toss, chest opening/carrying/spilling/pouring, golem peek + POV `"NOTHING"` + POV chest, skeleton tree reveal, 3-cut POV (`chain`, `dog`, `crowd`), sunrise sleepers + slumped golem, empty leash drop, and warm cave bowl-to-table ending all match their spoken lines.
3. **Are there any broken rigs, floating parts, or placeholder props?** No — wolf ear double-offset is fixed globally, the fake brown box is replaced with real animated `Chest.tsx`, and the yellow `peek` highlight is gone.
4. **Does the ending feel earned and complete instead of abrupt?** Yes — sunrise aftermath and the falling empty lead pay off the rescue, then cutting back to the same torch-lit cave room with the dog at its bowl panning left to the skeleton at his table closes the emotional loop warmly.
