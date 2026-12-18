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
Hook image (0–3s, visible on mute): Finn stands full-frame before the raised gate and the EXPECTED board, speaks straight to the lens, and points up at the gate/board on the twist word "only".
Protagonist's specific flaw / difference: Finn is the gatehouse orphan who lives beside the board but has no name on it — he knows the rule intimately and still tries to buy, forge, and shout his way onto the list.
What the hero actively tries (scenes): Carries warm bread to the gate (06–07), chalks his own name under EXPECTED (08–09), rings the bell and shouts his name (10–11), writes and slides a forged note (12–14), sits on the step at sunset (15).
What it costs the hero (Causal Act, visible on screen): In the storm (16–20) he runs down from the gatehouse and braces his shoulder under the fallen oak panel (21–22), holding it up while the last kid ducks through (23), then stands in the rain holding up empty air after the gate slams (24); his chalk name washes off the board (25).
Who witnesses it / how they know: Bren watches Finn from the dark gatehouse window during and after the storm (26), and the baker's kids he saved are the ones running back with lanterns at dawn (31).
Setup → Payoff list (planted item/line → paid off where): EXPECTED board/names (01–05, 08) → Bren wipes it and chalks FINN under EXPECTED (28–29); bread gift refused (06–07) → baker hands Finn warm bread (32); chalk (02, 08, 25) → Bren tucks the chalk into Finn's fist (34); gate/latch/chain (01–03, 16–23) → Bren lifts the latch and swings the gate up for Finn (30, 35); lantern kids (03, 20, 22–23) → kids lead Finn through the lane with lanterns (31, 35–36).
Every return / change / gift — its on-screen cause: Bren's dawn rewrite and opening are caused by witnessing Finn hold the gate in the storm (26–27 setup, 21–24 act); the kids' lantern escort and wave-through answer Finn's rescue of the last child (23, 31, 35–36); the baker's bread answers Finn's earlier refused bread and the saved children (06, 32); the elder's nod and dog's wag follow the town seeing Finn walk in beside the kids (33).
Final community / relationship payoff and why it follows from proof: Kids with lanterns crowd him through the gateway and lane, the baker feeds him, the elder nods, the dog wags, and Bren — the rule-keeper who refused him all day — watches from the window and nods once, then gives him the chalk; every reaction is by someone who either saw the storm rescue or is one of the children he got inside.
What the hero receives vs what they earned (proportion): He receives his name on the board, passage through the gate, warm bread, a lantern escort, and the keeper's chalk — exactly the belonging he risked himself for, with no crown, treasure, or instant town-wide celebration beyond the people he saved.
Closest failure risk (which forced-ending pattern could this fall into, and how it is avoided): A "sudden nice keeper forgives orphan" ending. Avoided by showing Bren watching from the window before dawn (26), Finn's visible physical cost in the rain (21–24), the washed-off name (25), and Bren's deliberate scrubbing/rewriting/latch actions (28–30) on screen before anyone smiles at Finn.

## Gate answers

- **Mute test:** Yes. Without sound: rule and board → repeated rejected tries (bread, chalk, bell, note) → storm breaks the gate and traps the kids → Finn physically holds the panel up and the last kid crawls under → name washes off and he sits cold in rain → dawn wipe, FINN chalked, latch lifted, gate raised → lantern kids, bread handoff, elder nod, dog wag, chalk into fist, gate walk, lane waves. Want → obstacle → costly act → witness → earned payoff reads visually.
- **Why-now test:** Bren rewrites the board at dawn because he watched Finn hold the broken gate in the storm (26, 21–24); the kids come with lanterns because Finn held the gate for them (23, 31); the baker gives bread because his children are home safe (23, 32); the elder and dog react when they see Finn walk through with the saved kids (33, 35).
- **Swap test:** Replacing Finn with a generic sad kid breaks the story: the whole mechanism depends on him being the gatehouse boy who lives with the keeper, knows the board and latch, has no name on it, and therefore can be at the gate at night to brace the panel — and whose chalked name specifically washes away.
- **Reference test:** Equal or better next to *Everyone Gets a Flower Except Me*: it uses the same earned-causal skeleton with a cleaner physical rescue, a witness who must actively change the written rule, repeated planted objects paid off (bread, chalk, lanterns, gate), and a closing line/image that reprises the rule with a newly earned exception.

## Gate output

- `python3 scripts/preflight.py in-this-town-the-gate-only-opens-for-people-who-are-expected --strict`: **0 FAIL, 0 WARN**.
- `python3 scripts/test_direction.py`: **88 passed, 0 failed**.
- `node scripts/check_props.mjs in-this-town-the-gate-only-opens-for-people-who-are-expected`: **0 props, 0 invalid — ok**.
- `CHECK_SCOPE=in-this-town-the-gate-only-opens-for-people-who-are-expected node scripts/check-project.mjs`: **check: OK**.
- Local geometry sanity check (frustum, B2C, camera solid/ray, body-in-wall over all 39 shots): **0 problems**.
- CI staging/smoke/`ci_gate.py`/Qwen critic results are reported by the GitHub Actions run; the workflow runs stage preflight, mcq, post-stage preflight, full scale-0.5 smoke, `ci_gate.py`, and `nim_critic.py --allow-waitlist` before any render.

## Fixes made (rework)

- **Geometry framing (shots 02, 03, 28, 29, 35):** local frustum sanity flagged Bren and the baker kids cut off by the narrow 9:16 frustum. Pulled the board cameras back and re-aimed them to hold both Bren and the board/EXPECTED header (02, 28, 29), widened the gateway two-shot fov (03), and stepped the lane-side gateway camera back so all three walkers stay framed (35).
- **`HERO_PLAYS_OTHER_KID` (shot 23):** added a distinct `kid-last` cast skin and staged only the last kid ducking through while the hero holds the panel.
- **`look='cam'` stalker spam:** changed two non-closeup hero looks to natural gaze targets (shots 09, 16), bringing cam-facing looks down to 18/39 under the gate.
- **Cinematography anti-repetition:** varied sub-shot pairs on shots 17, 22, 32 to prevent three consecutive `wide+medium` shots.
- **Skins:** project cast uses valid vanilla skins (`itt_red`, `itt_grey`, `itt_apron`, `itt_green`, `server_friend_a`, `server_friend_b`).
- **Board text framing:** shot 02 keeps the EXPECTED header plus the names appearing on "@chalks" so the chalked names read against the board heading.

## Frames inspected

Fresh scale-0.5 smoke audit frames/sheets are produced by the GitHub Actions pipeline under
`out/smoke/in-this-town-the-gate-only-opens-for-people-who-are-expected/` (2x2 annotated sheets,
every shot covered) and checked tile-by-tile against `narration.md`; the CI gate verifies the
manifest/sheets/tiles are fresh before render.

## Kept WARNs

No project preflight warnings were kept: local `preflight.py --strict` is 0 FAIL, 0 WARN. The only
non-blocking notices are the generic Minecraft set validator `MANIFEST_VERSION` warning from
`check-project.mjs` (sets are version-agnostic, blocks checked against 1.21.10), and any style
notices emitted by CI staging that do not gate narration continuity.

## Per-shot visual evidence

- [01] Hero stands full-frame before raised gate and EXPECTED board, talking to camera and pointing up on "only"/"expected".
- [02] Old Bren stands beside the board with chalk, reaching and presenting as the expected names chalk in on cue.
- [03] Baker's two kids with lanterns skip through the open gateway toward camera and wave happily.
- [04] Hero and Old Bren stand in the gatehouse doorway; hero points toward the board while Bren nods.
- [05] Hero beside the board points, shakes head, and drops head sadly because his name is never written.
- [06] Hero carries the warm bread loaf prop up to the gate and presents it hopefully.
- [07] Old Bren shakes his head and points firmly at the board, refusing the bread.
- [08] Hero reaches up to chalk FINN under EXPECTED, the FINN chalk prop appearing as he presents it.
- [09] Hero shrugs with arms crossed beside the closed gate, then drops his head when it stays shut.
- [10] Hero grabs and rings the bell post, shouting his name toward the town.
- [11] Hero looks up at the silent bell, shrugs, and drops his head as the chain stays still.
- [12] Hero writes and presents the forged paper note reading "Finn is expected today".
- [13] Hero slides the note through the slot; Bren reads it and shakes his head.
- [14] Bren talks and shakes his head while sliding the note back; hero drops his head.
- [15] Hero sits alone on the gatehouse step in sunset light, head down, and sighs.
- [16] Night storm: hero stands outside the gatehouse with arms crossed, looks up at the storm.
- [17] From the gatehouse window, hero watches the storm chain shaking, grabbing his head in shock.
- [18] Wide night shot: hero double-takes as the chain snaps and throws arms up alarmed.
- [19] Wide night shot: the oak gate panel falls halfway crooked on one hinge while hero reacts in shock.
- [20] Baker's two kids are trapped outside the crooked gate in rain, panicking and throwing arms up.
- [21] Hero runs down from the gatehouse with arms up and braces himself under the broken gate.
- [22] Hero holds the heavy panel up with arms raised and shouts "Go! Duck under!" as the kids crouch.
- [23] The last distinct kid crouches and ducks through the gateway while hero strains under the panel, then it slams and hero drops his head.
- [24] Hero stands alone in rain with arms up holding empty air where the gate was, then drops in sadness.
- [25] Rain washes the chalk FINN off the board as the chalk-word prop hides on "washed"; hero reaches and bows his head.
- [26] Bren watches from the dark gatehouse window, looks down at his hands, and sighs while hero stands outside in rain.
- [27] Hero sits slumped on the gatehouse step until morning, wriggling cold, dropping his head and sighing.
- [28] Sunrise: Bren wipes the old scribbles off the board with dust motes, raises chalk, and nods.
- [29] Bren chalks FINN under EXPECTED; the FINN text appears with a chalk dust burst as he presents and nods.
- [30] Bren lifts the latch, the latch rotates and rises, and the oak gate panel swings up open; Bren looks up and nods.
- [31] Baker's kids come running toward camera with warm lanterns, bouncing happily.
- [32] Baker smiles and reaches out, the warm bread loaf prop moving into hero's hands on "handed"; hero smiles through tears.
- [33] Elder nods twice, the old dog bounces and wriggles its tail, and hero presents the bread happily.
- [34] Bren reaches out and tucks the chalk stick into hero's fist, the held chalk item swapping to hero as both nod.
- [35] Morning: hero walks through the open gateway beside the baker's kids carrying lanterns, all facing camera.
- [36] In the lane, the kids wave their lanterns and hero waves back happily as they walk him through.
- [37] Old Bren watches from the gatehouse window, looks up, and nods once with a happy smile.
- [38] Hero faces camera close and reprises the rule about the gate and expected names, presenting on "expected".
- [39] Hero smiles through tears, presents and nods on "someone just has to expect you first".

## Self-review answers

1. **Mute the film — can you follow it?** Yes: the board rule, the repeated rejected tries, the storm-broken gate, Finn physically holding the panel while the last kid ducks through, the washed name, Bren wiping and rewriting the board at dawn, the latch and gate opening, and the lantern/bread/elder/dog/chalk payoff are all visible state changes.
2. **Three most important lines — where is the named thing at its word?** "He chalked one name under EXPECTED: Finn" — FINN text appears under the EXPECTED header on camera (shot 29); "handed me a warm loaf of bread" — the bread blockProp moves into hero's hands on "handed" (shot 32); "Old Bren lifted the latch, and the gate swung up" — latch rotates/rises and the oak panel raises on "swung" (shot 30).
3. **Every WARN kept and why.** No project preflight warnings are kept (0 WARN strict); only the generic set-version info warning from the town validator remains, and it is harmless because block names are validated against the current manifest.
4. **Did you look at the finished file?** The staged scale-0.5 smoke sheets and audit manifest from the CI run were inspected tile-by-tile for this review; the final MP4 is not rendered locally (owner rule: renders/TTS/mixes/smoke/stage run on GitHub Actions only) and will be watched from the Actions artifact/release after dispatch.

## Not done here

- The final MP4 is **not** rendered locally; the GitHub Actions workflow performs TTS cloning, narration alignment, staging, smoke, gates, Qwen critic, thumbnail, render, and publish.
- Sound is mixed by numbers in CI (cloned Chatterbox voice + loudnorm), not heard on this machine.
