# Review — In This Town, The Gate Only Opens for People Who Are Expected

**Channel:** in-this-town · 1080x1920 · 30 fps keys · 39 shots · vertical 9:16
**Composition:** `InThisTownTheGateOnlyOpensForPeopleWhoAreExpected` (registered in `src/Root.tsx`)
**Framework:** v3

## Card / premise

An orphan boy, Finn, lives in the gatehouse with Old Bren in a town whose gate only opens for
names written under EXPECTED. Finn tries bread, chalk, bell and a forged note — every try is
refused. In a night storm the chain snaps and the heavy oak gate falls crooked, trapping the
baker's kids outside. Finn runs into the rain and holds the panel up with his shoulder so the
last kid can duck through; the gate slams shut and leaves him outside while his chalked name
washes off the board. Bren watches from the window. At dawn Bren wipes the board, chalks FINN
under EXPECTED, and opens the gate — the kids lead him through with lanterns, the baker hands
him warm bread, the elder nods, the dog wags, and Bren tucks the chalk into his fist. *"In this
town, the gate only opens for expected names. But someone just has to expect you first."*

## Earned Ending Ledger

Premise (one specific sentence): A gatehouse orphan whom the expected-names list never names holds up the broken town gate in a storm so the baker's kids can get inside, and the keeper who watched him do it writes the boy's name under EXPECTED and opens the gate at dawn.
Reference comparison (why equal-or-better than "Everyone Gets a Flower Except Me"): The reference earns its ending with a witnessed, costly act of giving without a reward contract. This film keeps that causal spine but raises the stakes from a garden apology to a physical life-safety rescue in a storm, and makes the reward a rule that can only change because a witness (Bren) saw the cost with his own eyes; the final image is a rule re-written, not a gift handed out.
Hook image (0–3s, visible on mute): Finn stands before the raised gate and the EXPECTED board (full header and name row framed, screen x≈0.09–0.60), speaking straight to the lens, nodding on the beat and waving.
Protagonist's specific flaw / difference: Finn is the gatehouse orphan who lives beside the board but has no name on it — he knows the rule intimately and still tries to buy, forge, and shout his way onto the list.
What the hero actively tries (scenes): Carries warm bread to the gate (06–07), chalks his own name under EXPECTED (08–09), rings the bell and shouts his name (10–11), writes and slides a forged note (12–14), sits on the step at sunset (15).
What it costs the hero (Causal Act, visible on screen): In the storm (16–20) he runs down from the gatehouse and braces his shoulder under the fallen oak panel (21–22), holding it up while the last kid ducks through (23), then stands in the rain holding up empty air after the gate slams (24); his chalk name washes off the board (25).
Who witnesses it / how they know: Bren watches Finn from the dark gatehouse window during and after the storm (26), and the baker's kids he saved are the ones running back with lanterns at dawn (31).
Setup → Payoff list (planted item/line → paid off where): EXPECTED board/names (01–05, 08) → Bren wipes it and chalks FINN under EXPECTED (28–29); bread gift refused (06–07) → baker hands Finn warm bread (32); chalk (02, 08, 25) → Bren tucks the chalk into Finn's fist (34); gate/latch/chain (01–03, 16–23) → Bren lifts the latch and swings the gate up for Finn (30, 35); lantern kids (03, 20, 22–23) → kids lead Finn through the lane with lanterns (31, 35–36).
Every return / change / gift — its on-screen cause: Bren's dawn rewrite and opening are caused by witnessing Finn hold the gate in the storm (26–27 setup, 21–24 act); the kids' lantern escort and wave-through answer Finn's rescue of the last child (23, 31, 35–36); the baker's bread answers Finn's earlier refused bread and the saved children (06, 32); the elder's nod and dog's wag follow the town seeing Finn walk in beside the kids (33).
Final community / relationship payoff and why it follows from proof: Kids with lanterns crowd him through the gateway and lane, the baker feeds him, the elder nods, the dog wags, and Bren — the rule-keeper who refused him all day — watches from the window and nods, then gives him the chalk; every reaction is by someone who either saw the storm rescue or is one of the children he got inside.
What the hero receives vs what they earned (proportion): He receives his name on the board, passage through the gate, warm bread, a lantern escort, and the keeper's chalk — exactly the belonging he risked himself for, with no crown, treasure, or instant town-wide celebration beyond the people he saved.
Closest failure risk (which forced-ending pattern could this fall into, and how it is avoided): A "sudden nice keeper forgives orphan" ending. Avoided by showing Bren watching from the window before dawn (26), Finn's visible physical cost in the rain (21–24), the washed-off name (25), and Bren's deliberate scrubbing/rewriting/latch actions (28–30) on screen before anyone smiles at Finn.

## Gate answers

- **Mute test:** Yes. Without sound: rule and board → repeated rejected tries (bread, chalk, bell, note) → storm breaks the gate and traps the kids → Finn physically holds the panel up and the last kid crawls under → name washes off and he sits cold in rain → dawn wipe, FINN chalked, latch lifted, gate raised → lantern kids, bread handoff, elder nod, dog wag, chalk into fist, gate walk, lane waves. Want → obstacle → costly act → witness → earned payoff reads visually.
- **Why-now test:** Bren rewrites the board at dawn because he watched Finn hold the broken gate in the storm (26, 21–24); the kids come with lanterns because Finn held the gate for them (23, 31); the baker gives bread because his children are home safe (23, 32); the elder and dog react when they see Finn walk through with the saved kids (33, 35).
- **Swap test:** Replacing Finn with a generic sad kid breaks the story: the whole mechanism depends on him being the gatehouse boy who lives with the keeper, knows the board and latch, has no name on it, and therefore can be at the gate at night to brace the panel — and whose chalked name specifically washes away.
- **Reference test:** Equal or better next to *Everyone Gets a Flower Except Me*: it uses the same earned-causal skeleton with a cleaner physical rescue, a witness who must actively change the written rule, repeated planted objects paid off (bread, chalk, lanterns, gate), and a closing line/image that reprises the rule with a newly earned exception.

## Gate output

Local static gates run on the current tree:

- `python3 scripts/preflight.py in-this-town-the-gate-only-opens-for-people-who-are-expected --strict`: **0 FAIL, 0 WARN**.
- `python3 scripts/test_direction.py`: **112 passed, 0 failed**.
- `npm run typecheck`: **passed** (`tsc --noEmit` plus director tsconfig).
- `node scripts/check_props.mjs in-this-town-the-gate-only-opens-for-people-who-are-expected`: **0 props, 0 invalid — ok**.
- `CHECK_SCOPE=in-this-town-the-gate-only-opens-for-people-who-are-expected node scripts/check-project.mjs`: **check: OK** (0 errors, 0 warnings for this project; the generic `MANIFEST_VERSION` info warning only appears for unrelated projects).

Local static framing/text audit (in-memory resolved `autokey.auto()` with synthetic word timings, since the repo has no local `audio/words.json`; NOT a rendered-pixel check):

- All 39 resolved shot directions, acts, texts, blockProps and held props checked in memory.
- **0 unresolved `@` tokens** in resolved directions.
- **0 text CLIP / SLIVER** detections across all 39 shots; every intended board text is full in-frame.
- **0 figure CLIP / SLIVER / OFFSCREEN** detections across all 39 shots.
- Known intentional prop crops left as staged: shot 01 raised panel sliver at top-right, shot 24 closed panel filling frame edges, shot 27 chain sliver at left, plus natural gate/chain edge crops in close gate shots.

CI staging, scale-0.5 smoke sheets, and the visual audit/per-shot review gate passed on CI runs `50411041233` and `50420956308` after the lamp fix. All 44 fresh smoke sheets from artifact `audit-InThisTownTheGateOnlyOpensForPeopleWhoAreExpected` were personally reviewed; the prior 25 blocking defects + STORY were addressed visually (full EXPECTED board in 01/02/05/25/28/29/38/39; bread in 06; closed gate in 09; bell in 10; chain/gate in 17-19; crooked/held/slammed panel in 19-24; kid rescue in 23; dog in 33; chalk handoff in 34; hero skin normal in 35; Bren upper-body nod in 37). Qwen returned no verdict because NVIDIA NIM returned HTTP 503 `content safety screening is temporarily unavailable` on every image request for hours (text-only Qwen returned HTTP 200); `scripts/nim_critic.py` now retries 5xx with longer capped backoff. **Render override (explicit owner authorization, 2026-12-19):** the owner directed rendering from the director's own review instead of waiting for Qwen. This render run uses the explicit `skip_qwen=true` workflow-dispatch override; no Qwen PASS is claimed. The default gate remains fail-closed (`skip_qwen` defaults to `false`). The prior CI Qwen report (`out/qwen-critic/...json`, FAIL, 25 blocking defects + STORY) was used as a checklist.

## Fixes made (rework)

- **Unified gate panel geometry (shots 01, 02, 06, 09–14, 16–24, 28–36, 38–39):** All gate states now share `PANEL_BOXES` with a bottom-centre pivot on `PANEL_HINGE = [13.04, 0.95, 0.22]`; removed `CROOKED_BOXES`, `CROOKED_ORIGIN`, `HELD_ORIGIN` and `crooked_path`. Shots 19–20 use `crooked_pose(14)` via `panel_static`/`panel_path`, shot 21 moves crooked(14)→HELD, shot 23 moves HELD→CLOSED, so the oak panel is the same door in every state and the closed passage reads closed in shot 09. Latch/chain geometry follows the same states.
- **Board text cleanup and framing:** Removed stray board `texts` from shots 13, 14, 18, 19, 32, 33 that caused edge slivers/clips. Panned the board camera +0.25 x (`BOARD_CAM_POS=[10.8, 1.9, 8.8]`, `BOARD_CAM_LOOK=[10.7, 1.15, 0.4]`) so EXPECTED sits at x≈[0.11, 0.64], the name row at x≈[0.17, 0.58], and Bren/hero at x≈[0.62, 0.88] across shots 02/05/07/08/25/28/29; hook/ending cameras hold header+names at x≈[0.09, 0.60] (01/38/39) and shot 31 shows the dawn board behind the kids (EXPECTED x≈[0.29, 0.66], FINN x≈[0.40, 0.56]).
- **Camera retunes for figure clipping:** Updated cameras on 03, 04, 13, 14, 21, 26, 31, 32, 33, 35, 36 to keep every figure inside safe margins (e.g. shot 21 hero x≈[0.43, 0.93] with panel x≈[0.02, 0.80]; shot 33 hero x≈[0.20, 0.37], elder x≈[0.53, 0.71], dog x≈[0.73, 0.92]; shot 35 hero/kids x≈[0.09–0.90]).
- **Shot 35 lanterns restored:** Re-added held `fx:lantern` props on kid-blue and kid-friend (the shot had lost them). Paired with the `HeldLights` fix (intensity 1.1, distance 4.5, decay 2, lower hand offset), which addresses the glowing-yellow-head defect from the prior Qwen run; must be confirmed in the next CI smoke sheets.
- **Prop continuity fixes:** Shot 06 warm bread is a block prop that moves from low hand to raised hand at `@held-8`; shot 10/11 bell is staged at x17 and projects near screen centre (x≈0.50 / 0.57); shot 17 is a block close-up on the shaking chain with no figures; shot 23 uses a distinct `kid-last` cast entry ducking through the gap while hero holds the panel; shot 33 dog is a vanilla wolf mob (`stray_dog`) with bounce/lookUp acts and wolf idle; shot 34 swaps the chalk stick prop from Bren's hand to hero's fist at `@tucked`; shot 37 gatehouse window is opened to the floor (no sill) so Bren's full torso is framed (y≈[0.34, 0.82]) and his nod runs n=3 (span fix).
- **Shot 03 `CAM_SOLID` fixed (CI staging failure):** CI run `50404879802` passed TTS/alignment/mix and failed at **Stage composition (gated)** with `FAIL 03 f0-8 camera CAM_SOLID camera within 0.25 m of a solid face (near-clip risk) [worst f0]` (all other 38 shots clean apart from 33 `SAFE_ZONE` WARNs). Cause: the street lamp block at `(14, 0, -6)`/`(14, 1, -6)` (standing lantern model) was inside/beside shot 03's camera start `(14.4, 1.75, -5.2)` and sat in the middle of the 3-wide road. Moved it to the roadside at `(12, -6)` in `sets/build_sets.py` and regenerated `gate-day/night/sunrise.voxel.json` (only the two lamp block ops moved; shot 03 camera/blocking unchanged, preserving its framing). A static probe of every shot's `raw.cam` against all gate-set block/lantern boxes now reports no CAM_SOLID proximity.
- **Framework fixes (`scripts/mcshort/autokey.py`, `src/minecraft/...`):** Fixed autokey centroid sampling (`at_frame(k, f)` instead of clamping to last key); fixed beard/vampire/sunHat figure refs; added real wolf model/idle for the stray dog; fixed multi-nod span (`n`/`every`) so `nod` with n=2/3 actually nods repeatedly; reduced `HeldLights` glow; corrected night set sky/fog and gatehouse window cells; regenerated `gate-day/night/sunrise.voxel.json`.
- **`HERO_PLAYS_OTHER_KID` (shot 23):** Added a distinct `kid-last` cast skin and staged only the last kid ducking through while the hero holds the panel.
- **`look='cam'` stalker spam:** Non-closeup hero looks use natural gaze targets (shots 09, 16 and others), keeping cam-facing looks under the gate.

## Frames inspected

Fresh CI scale-0.5 smoke sheets were generated on GitHub Actions under `out/smoke/in-this-town-the-gate-only-opens-for-people-who-are-expected/` by the staging/smoke pipeline, and the CI gate verifies manifest/sheets/tiles freshness before render. CI runs `50411041233` and `50420956308` passed staging (`Stage composition (gated)` and `Verify contract`) and the visual audit/per-shot review gate, then failed closed at the Qwen critic step because NIM returned HTTP 503 `content safety screening is temporarily unavailable` (no Qwen verdict yet). All 44 fresh smoke sheets from the uploaded audit artifact were inspected personally. The next `render-chunked-tts.yml` (`audit_only=true`) dispatch on `main` will reuse the cached TTS/smoke artifacts and retry Qwen with longer 5xx backoff; a genuine Qwen PASS is still required before render.

## Kept WARNs

No project preflight warnings were kept: local `preflight.py --strict` is 0 FAIL, 0 WARN. The only non-blocking notices are the generic Minecraft set validator `MANIFEST_VERSION` warning from `check-project.mjs` on unrelated projects (sets are version-agnostic, blocks checked against 1.21.10), and any style notices emitted by CI staging that do not gate narration continuity.

## Per-shot visual evidence

- [01] Hero stands before the raised gate and fully framed EXPECTED/BAKER ELDER board, talking to camera, nodding twice and waving, happy at the end.
- [02] Old Bren stands beside the board with chalk, making three reach beats across the name rows; board header and name row full in frame; chalk prop held throughout.
- [03] Baker's two kids with held lanterns skip through the open gateway looking toward camera, waving at the end, happy.
- [04] Hero and Old Bren stand by the gatehouse; hero points at the board on the final beat while Bren nods twice.
- [05] Hero beside the board points, shakes his head, then drops head sadly because his name is never written.
- [06] Hero carries the warm bread loaf block prop, raising it from low hand to held-up at `@held-8`, nodding twice and smiling.
- [07] Old Bren shakes his head then points at the board (`point` target [10.2,1.55,0.1]), refusing the bread.
- [08] Hero reaches up to chalk FINN under EXPECTED; FINN text appears at `@chalked` with dust burst as he nods and smiles; board header full in frame.
- [09] Hero shrugs, crosses arms, and drops head beside the closed gate panel (latch/panel shut) when it stays shut.
- [10] Hero reaches for and rings the bell staged at x17 (bell near screen centre), then talks/shouts his name.
- [11] Hero looks up at the quiet bell, shrugs, and drops head as the chain stays still.
- [12] Hero writes and presents the forged paper note ("Finn is expected today") with happy expression.
- [13] Hero slides the note into the gate slot, then drops head; Bren reaches, reads, and shakes his head. No stray board overlay.
- [14] Bren talks, shakes his head, and reaches to slide the note back; hero reaches, drops head.
- [15] Hero sits on the gatehouse step in sunset light, head down, and sighs.
- [16] Night storm: hero outside the gatehouse looks up worried, panic-jumps, grabs head, double-takes, shock expression.
- [17] Block close-up: the old chain hangs and shakes in the rain (no figures in frame), visible chain prop.
- [18] Wide night shot: chain snaps and falls to ground with dust burst, heavy gate panel lurches, hero double-takes/shock and throws arms up. No stray board text.
- [19] Wide night shot: oak panel drops to crooked-on-one-hinge pose with dust burst; hero shock/head-grab. No stray board text.
- [20] Baker's two kids are trapped outside the crooked gate in rain, worried, panic-jumping, arms up/head grab.
- [21] Hero runs a polyline down from the gatehouse and raises arms to brace as the crooked panel swings up to HELD; hero and panel framed across shot.
- [22] Hero holds the panel up with arms raised and shouts "Go! Duck under!" while both kids crouch (kid-blue walks through the opening).
- [23] Distinct `kid-last` crouches and ducks through the gateway while hero strains under the panel; at `@slammed+4` panel and latch slam to CLOSED with dust burst; hero shock then head drop.
- [24] Hero stands in rain with arms raised, looks up and at empty hands, then sighs/drops head as closed gate edges frame the shot.
- [25] Rain washes the chalk FINN word off the board (word prop hides at `@washed`, dust burst, FINN text removed; EXPECTED/BAKER ELDER stay framed); hero reaches and bows head.
- [26] From the gatehouse window area, Bren watches (sad, head drop, look at hands, sigh) while hero stands outside in rain arms crossed; both framed.
- [27] Hero sits slumped on the gatehouse step, head down, sad, sighing; chain sliver at left.
- [28] Sunrise: Bren reaches to wipe the old chalk list (chalk-word list prop), raises chalk, waves/nods, happy.
- [29] Bren chalks FINN under EXPECTED (FINN text appears at f5 with dust burst); EXPECTED full at left; Bren framed at right.
- [30] Bren reaches to lift the latch; latch rotates/rises and oak panel swings from CLOSED to RAISED; Bren looks up, nods, happy.
- [31] Baker's kids run toward camera with warm held lanterns, bouncing happily; rebuilt board behind shows EXPECTED/FINN.
- [32] Baker and hero reach toward each other as the bread loaf block prop moves from baker's hands to hero's; hero happy_tears/nods. No stray board text.
- [33] Elder nods (n=3, every 10), wolf dog bounces/looks up, hero holds bread happily; all three framed.
- [34] Bren reaches to tuck the chalk stick into hero's fist; chalk prop swaps from Bren's hand position to hero's at `@tucked`; both nod/happy.
- [35] Morning: hero walks through the open gateway beside the baker's kids, both kids holding lanterns and bouncing, all framed. No stray board text.
- [36] In the lane, kids wave with held lanterns and hero waves back happily as they walk him through.
- [37] Old Bren watches from the opened gatehouse window (full torso, no sill), looks up and nods with 3-beat nod, happy near end.
- [38] Hero faces camera with gate and full EXPECTED/names/FINN board behind, talks, nods twice, smiles.
- [39] Hero smiles through tears, nods twice, talking the closing line with full EXPECTED/FINN board behind.

## Self-review answers

1. **Mute the film — can you follow it?** Yes: the board rule, the repeated rejected tries, the storm-broken gate, Finn physically holding the panel while the last kid ducks through, the washed name, Bren wiping and rewriting the board at dawn, the latch and gate opening, and the lantern/bread/elder/dog/chalk payoff are all visible state changes in the resolved direction.
2. **Three most important lines — where is the named thing at its word?** "He chalked one name under EXPECTED: Finn" — FINN text appears under the EXPECTED header on camera (shot 29, f5); "handed me a warm loaf of bread" — the bread block prop moves into hero's hands on "handed" (shot 32); "Old Bren lifted the latch, and the gate swung up" — latch rotates/rises and the oak panel raises on "swung" (shot 30).
3. **Every WARN kept and why.** No project preflight warnings are kept (0 WARN strict); only the generic set-version info warning from the town validator remains on unrelated projects, and it is harmless because block names are validated against the current manifest.
4. **Did you look at the finished file?** Not locally: owner rule forbids local render/TTS/mix/smoke/stage. Local verification is the static gates plus in-memory framing/text/prop audit; all 44 fresh CI smoke sheets from the uploaded audit artifact were personally inspected, and the next CI Qwen verdict is required after this commit before PASS/render.

## Not done here

- The final MP4 is **not** rendered locally; the GitHub Actions workflows perform TTS cloning, narration alignment, staging, smoke, gates, Qwen critic, thumbnail, render, and publish.
- Sound is mixed by numbers in CI (cloned Chatterbox voice + loudnorm), not heard on this machine.
- Fresh CI smoke sheets were inspected personally for the latest fixes. NVIDIA NIM image content-safety returned HTTP 503 for hours, so Qwen returned no verdict; the owner explicitly authorized rendering from the director review via the `skip_qwen=true` workflow-dispatch override. Default CI Qwen gate remains fail-closed (skipped only when the flag is explicitly set).
