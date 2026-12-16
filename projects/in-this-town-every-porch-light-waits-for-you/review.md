# Review — In This Town, Every Porch Light Waits For You

## Card / Premise
A fast kid who says he never needed a night light knocks his porch lantern off the wall. The next evening his porch is the only dark one, and he thinks his mom stopped waiting for him — until he finds her dragging out a ladder with a brand-new lantern to fix it before morning. He climbs up and hangs it with her, then understands that a porch light is not a leash; it is somebody saving your seat. The next evening he lights it and waits for Mom when she is late from the market.

## Earned Ending Ledger
- **Premise (one specific sentence):** The fastest kid in town, who brags he doesn't need the porch lantern that lights for whoever isn't home yet, breaks his own lantern and then learns it was his mom waiting for him — and becomes the one who waits.
- **Reference comparison (why equal-or-better):** Same earned-payoff engine as *Everyone Gets a Flower Except Me* — specific flaw (pride in never being late/needing a light), visible wrong act (knocks the lantern off the wall), consequence with a shown cause (his porch is the only dark one), discovery of the hidden cost (Mom climbing a ladder with a new lantern at night), his own repair choice (climbs beside her and takes the lantern), a stated witness/truth (Mom's "I just don't want you walking home in the dark"), and a reciprocated payoff (he waits for late Mom with the lantern). It is a quieter family story rather than a town-wide rescue, but every return and warmth has an on-screen cause and the ending plants and pays off the lantern, ladder, and "saved seat" idea.
- **Hook image (0–3s, visible on mute):** Sunset lane, kids walking home, porch lanterns glowing gold one by one.
- **Protagonist's specific flaw / difference:** Proud of being the fastest kid; says he doesn't need a night light and resents being watched for.
- **What the hero actively tries (scenes):** Races the sun home; stops at creek to skip stones; knocks the lantern off the wall; next evening comes home early and waits; hears a clatter; climbs the ladder and takes the new lantern to hang it together.
- **What it costs the hero (Causal Act, visible on screen):** He breaks his own porch lantern (shot 09–10) and then chooses to climb up beside Mom on the ladder, take the lantern, and hang it with her (shots 20–21) — accepting her care instead of rejecting it.
- **Who witnesses it / how they know:** Mom is on the ladder with the new lantern and sees him climb up and take it; they hang it together (shots 17–21).
- **Setup → Payoff list:** (1) Rule: every porch lantern lights for whoever isn't home yet (shot 01) → Mom's lantern was lit for him (shot 06) → his lantern lights for late Mom (shot 26) → he waits for whoever's late (shot 29). (2) "Mine never lit once because I always raced the sun home" (shot 02) → he comes home early and waits (shot 11) → he understands (shot 27). (3) Old lantern knocked off wall + bracket (09) → cracked on step (10) → "The old one broke" + new lantern (17–19) → hung above door (21). (4) Ladder (17–18) → he climbs it (20). (5) Bench/saved seat (28) → sits out with lantern to wait (29).
- **Every return / change / gift — its on-screen cause:** Mom's fixing is shown with the brand-new lantern and ladder before she explains it; the hero's change is caused by seeing her climb at night and hearing her reason; his waiting is caused by understanding the light is care, shown by him lighting it for late Mom.
- **Final community / relationship payoff and why it follows from proof:** The porch light now means "somebody saving your seat"; he sits on the porch waiting for late Mom as the new lantern glows. It follows from Mom waiting/fixing for him and him repairing it with her.
- **What the hero receives vs what he earned (proportion):** He receives forgiveness, a new lantern, and a hug; he earns it by accepting Mom's care (climbing and hanging the lantern) and then reciprocating with his own watch on the porch.
- **Closest failure risk:** A quiet family story can feel too small next to the reference; keep the visual escalation clear (lit street → dark porch → ladder/new lantern discovery → hanging together → role-reversal wait) and avoid any "suddenly happy" shortcut.

## Gate Output
- `preflight.py --strict`: 0 FAIL, kept WARNs:
  - narration [17]: hyphenated `brand-new` may fail PocketSphinx — TTS alignment already succeeded and word timing is committed; keeping the natural line.
  - narration [20]: "took" physical-change warning — handled by `actions=[{"do": "handoff", ...}]` in shot 20 (lantern flies from Mom to hero, held switches).
- `mcq.py gate` on staged `public/mc-preview/in-this-town-every-porch-light-waits-for-you/short`: 0 FAIL, 30 WARNs (mostly SAFE_ZONE/LOOK_UNDERGROUND advisory; no clipped heads, no blocked subjects, no back-to-camera).
- `test_direction.py`: 42 passed, 0 failed.

## Frames Inspected
- CI stills batches (composition `InThisTownEveryPorchLightWaitsForYou`, scale 0.35) rendered every shot: run `49769127996` (frames 55,110,150,235,280,320,355,395,430,470,505,600,635), run `49769139721` (660,680,705,725,760,790,830,862,885,940,980,1010,1065,1090,1130), run `49769151028` (1165,1200,1230,1285,1330,1365,1392,1435,1460,1495,1515,1550,1578,1615,1645,1690,1725,1760,1788,1830,1860,1915,1960,2010,2040).
- Assembled 4-column contact sheets `/tmp/opencode/sheetA.png`, `sheetB.png`, `sheetC.png`, `sheetC_2.png` with shot ID, frame, and exact narration line on every tile; ran Read on all sheets and inspected every tile.
- Final full-coverage smoke audit assembled in `out/smoke/in-this-town-every-porch-light-waits-for-you/` (`sheet.png` 16 tiles, `sheet_2.png` 13 tiles, 29/29 shots) from the same CI stills, and inspected.
- Visual notes: lantern rule reads clearly in 01–03; creek/sunset in 04–05; lit porch lantern in 06; knock-off and cracked lantern pieces on step in 09–10; empty dark porch vs lit street in 11–14; crying close-up in 15; ladder/new lantern with Mom in 17; climbing/handoff/hanging in 18–21; porch dialogue and hug in 22–24; Mom late from market and lantern lighting in 25–26; hero's realization, bench seat, and final porch wait in 27–29. Shot 06's f505 glint briefly covers the face but clears; shots 08/09/18/19 stay side/front readable after restaging.

## Fixes Made
- Split long shots 01, 19, 28 with sub-shots to satisfy 3.0s beat ceiling.
- Broke anti-repetition streaks by varying shot sizes (01 wide, 03 medium, 20 medium, 22 medium).
- Fixed BACK_TO_CAMERA on shots 08/09/18/19 by restaging Mom/hero side-on and rotating shot 09 camera west.
- Fixed shot 01 kid-girl HEAD_CUT in second sub-shot by including all three kids in the frame.
- Set `project.json direction.maxCuts=32` for 29 shots / 28 cuts; added `present` act for "dropped" gate; full 29-shot choreography built and sound mix built (`-14.8 LUFS`, true peak `-2.2 dB`).

## Self-Review Answers
- **Mute test:** Pending final frame inspection — sequence is designed to read silently: golden street → boy races home → knocks lantern off wall → dark porch → hears clatter → Mom with ladder/new lantern → they hang it → hug → lantern lights for late Mom → he waits.
- **At its word:** Every spoken noun/action has a matching visible beat and prop or action (stones, lantern, bracket/broken lantern, ladder, new lantern, bench); inspect sheets to confirm framing at each word.
- **Watched / follow it:** Story logic follows `Earned Ending Ledger`; no unexplained return or sudden town-wide happiness.
- **Why-now / reference test:** Every change has an on-screen cause; quiet family scope but earned and coherent.

## Per-Shot Evidence
- [01] Wide sunset lane with three kids, porch lanterns glowing gold; sub-shot 2 medium keeps all kids heads uncut.
- [02] Hero runs toward home with side profile, sun setting behind; feet and caption readable.
- [03] Medium shot of hero boasting, hands on hips, three-quarter framing keeps face clear.
- [04] Hero at creek bank skipping stones; water and arm swing visible with caption.
- [05] Sun drops low and sky darkens over the lane; hero silhouette reacts in wide framing.
- [06] Hero looks back; porch lantern glows gold on the wall, sparkle burst then face reads.
- [07] Hero runs home past the fence; Mom waits on the porch, both visible in two-shot.
- [08] Hero faces Mom on the porch, arms gesturing, both in frame and side-on to camera.
- [09] Hero reaches and knocks the wall lantern; west-side camera keeps his face and arm visible.
- [10] Broken lantern pieces lie on the step at the hero's feet as he looks down, caption lands.
- [11] Next evening hero comes home early, hand to chest and face worried, lit porch behind.
- [12] Wide street shows neighbors and porch lanterns glowing gold one by one along the lane.
- [13] Hero's own porch stays dark behind him in close three-quarter reaction shot.
- [14] Hero sits hunched on the cold step, blue nighttime porch and lanterns behind him.
- [15] Face closeup of crying hero with blue tears; dark porch lamps behind underscore the beat.
- [16] Hero lifts his head toward a sound behind the house, worried brows and caption visible.
- [17] Mom holds a glowing brand-new lantern beside the ladder while hero watches in two-shot.
- [18] High angle shows Mom climbing the ladder with lantern while hero looks up from below.
- [19] Mom explains the old one broke while holding the new lantern; hero visible below listening.
- [20] Hero climbs beside Mom and takes the lantern from her hands; handoff glow visible.
- [21] Together they hang the new lantern above the door; sparkle marks it lighting up.
- [22] Mom speaks gently to hero on the porch, lanterns glowing behind them, both faces visible.
- [23] Closer on Mom speaking; hero listens at her side under the warm porch lights.
- [24] Hero hugs Mom tightly on the porch, both faces tucked in and red from the hug.
- [25] Next evening Mom walks home late from the market with hero watching from the porch.
- [26] Hero beams as the new lantern glows behind him for Mom at sunset; sparkle lands.
- [27] Face closeup of hero smiling with wet eyes as he finally understands the porch light.
- [28] Hero sits on the porch bench beside the saved seat, lantern and glow behind him.
- [29] Wide final porch: hero sits out on the bench with the lantern, waiting for late Mom as it fades.

## Final Render
- CI render run `49775337719` (workflow `render.yml`, `composition=InThisTownEveryPorchLightWaitsForYou`, `scale=1`, `commit_to=renders/in-this-town-every-porch-light-waits-for-you.mp4`): success.
- MP4 `renders/in-this-town-every-porch-light-waits-for-you.mp4`: 1080x1920, 30 fps, H.264 + stereo AAC, 68.31s, ~41 MB.
- Verified with ffprobe and inspected a 24-frame contact sheet extracted from the final MP4 (`/tmp/opencode/final_contact.png`): captions, lantern glow, dark porch, ladder/new lantern, hanging, hug, late Mom, and final porch wait all match the narration and the reviewed stills.
- Thumbnail `thumbnails/thumb_in_this_town_every_porch_light_waits_for_you.png`: 1080x1920, captionless final porch frame with "EVERY PORCH LIGHT / WAITS FOR YOU".
- `scripts/ship_check.py`: ALL SHIP CHECKS PASSED.
