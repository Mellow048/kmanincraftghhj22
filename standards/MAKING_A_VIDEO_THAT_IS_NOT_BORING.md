# Making a Video That Is Not Boring

> **A boring video is not one with too few events. It is one where nothing on screen changes, nothing is at risk, nothing reads on a phone, and nothing that was set up ever pays off.**
>
> This is the practical handbook for agents writing, staging, animating, QA-ing and shipping Minecraft Shorts in this repo. Every rule here was paid for with a real shipped defect. Read it before writing a script, before blocking a shot, before approving a smoke sheet, and before calling anything "done".

**Contents**
1. The 60-second version (the rules that matter most)
2. Story: how to make someone stop scrolling and stay
3. Narration is the floor, not the storyboard
4. The 7-step action decomposition (never ship Level 0–2)
5. Readability: the phone test
6. Staging, handoffs and held props (the #1 source of "invisible" story)
7. Camera: every shot must be a new idea
8. Editing, pacing and sound
9. Case study: everything that was wrong with Film #4 and how it was fixed
10. Engine & pipeline lessons (what broke and how to avoid it)
11. Production Failures 1–21 (the full log, with fixes)
12. Pre-ship checklist (copy this into your workflow)
13. What "done" means

---

## 1. The 60-Second Version

1. **Frame 0 must be drawable by a 9-year-old with zero text** — one concrete image that raises a question.
2. **Every narration line needs a visible cause, a visible action, and a visible result.** If the narrator says it, the pixels must show it *on that word*, with anticipation before and consequence after.
3. **If it only reads when paused and zoomed 4×, it does not exist.** Phone test: 1080×1920, watched at arm's length, on mute.
4. **A prop that carries the plot must be big, upright, tinted correctly, in front of the body — never a 20-pixel speck turned edge-on inside a fist.**
5. **Never cut from one flat wide to another flat wide.** New shot = new angle, new height, new distance, or new staging. If you cannot tell two shots apart on the contact sheet, one of them is wasted.
6. **Visuals lead the narration.** Show the setup before the line, let the line land on the action, show the reaction after the line.
7. **Aim for Level 4** on every important beat: Previous state → Stimulus → Anticipation → Motion → Contact → Consequence/Reaction → Persistent state.
8. **Delete random particle bursts.** Only bursts that are a visible consequence of a cause (gold sparkle when the apple pays off, purple splash when the potion hits) are allowed.
9. **Verify pixels, not JSON.** Staged JSON, gate PASS, typecheck PASS and Tester HTML are not proof. Capture the frames — warm up the renderer first — and look at them.
10. **A video ends when the payoff has breathed.** No abrupt cutoffs, no unexplained gags, no tight framing that clips the punchline.

---

## 2. Story: How to Make Someone Stop Scrolling and Stay

### 2.1 Choose one category, never blend accidentally
- **InThisTown:** an extraordinary world rule (or mob paradox) with personal consequences, escalation, discovery, and an earned ending. Run the 5-question rule test, 11 beats, 7 twist kinds and pace checker in `references/InThisTown/STORY_BEATS_AND_TWISTS.md` (`npm run check:itt -- projects/<slug>/narration.md`).
- **ServerLore:** a human story expressed through Minecraft behavior, relationships, mechanics and meaningful objects. (Film #4 is ServerLore: a player sells every diamond for a golden apple and a cage for a zombie librarian; the King gives three days; the cure is a weakness potion plus the last apple.)
- **Explainer:** a concrete Minecraft problem that makes viewers *want* to understand a real-world concept — demonstrate the mechanism before naming/defining it.

### 2.2 The hook
- Line 1 must contain a **twist or a question**, visible on Frame 0. Film #4: *"This player sold everything, but for a zombie."* The visual is a diamond stall with a golden apple, then a hard cut to a zombie behind glass.
- No abstract premises. *"Expected names"* or *"apology grows a flower"* cannot be drawn.
- Banned clichés: *"nobody knew"*, *"little did they know"*, *"everything changed"*, *"deep down"*, *"in a world where"*, *"a quiet lesson"*, *"some say"*. No documentary intros (*"Have you ever wondered..."*).
- Ask: **Why would someone stop scrolling on line 1? Why would they stay for line 5?**

### 2.3 The middle
- Every beat connects by **cause and effect** (*"therefore / but"*), never *"and then"*. If you can swap two scenes without changing the story, the middle is filler.
- **Plant before you pay off.** Every object, power, threat and line that matters at the end must appear visibly earlier:
  - Golden apple bought with every diamond (01–02) → held (08, 15) → pushed in after the potion (24) → cure (26).
  - Weakness potion offered by the witch (15–16) → deliberately *not* used because it might hurt Mr. Wren (17) → thrown as the last resort (24) → splash (24) → cure (26).
  - King's three-day threat (05–07) → day-one groan (18) → day-two vigil (19) → day-three golem order (20–22) → cure stops the golem (25–26).
- **Keep curiosity alive:** every 15–20 seconds the viewer should learn something new: a new place (library, witch's fog), a new object (grey potion), a new cost (no cure in the books), a new time pressure (day one, day two, day three, "Time is up").
- **Show emotion through events and behavior, not labels.** Don't narrate *"Sam was worried"*; show him holding the potion, looking at it, looking at Mr. Wren, lowering it.
- **Don't narrate every visible micro-action.** Leave room for the visuals to lead.

### 2.4 The ending
- The payoff must be **caused by what the hero did and paid**. Cost on screen: every diamond, two days and nights of watching, and finally risking the potion he was afraid of while stepping into the golem's path.
- **No unexplained random gags** (a golem stuck in a tree for no reason) and **no abrupt cutoff** right after the reveal. Give the payoff a breathing beat: reaction shots (King stares, golem lowers its arm and turns away, the King marches off), then the final image (the board flips to gold OPEN, cured librarian Mr. Wren beside Sam waving, Subscribe CTA), hold ~1.5–2.5s.
- Check `memory/USED_PREMISES.md`, `memory/USED_ENDINGS.md`, `memory/STORY_HISTORY.md` so you don't recycle an old plot or ending architecture with renamed characters.

### 2.5 Before approving any script, answer honestly
- Why would someone stop scrolling on line 1?
- Why would they care about this character or problem?
- What changes in the middle? What does the viewer discover?
- Which earlier prop/detail pays off at the end?
- Does the ending feel **earned and complete**?
- Would a normal person say every sentence out loud?
- Is it genuinely original?

---

## 3. Narration Is the Floor, Not the Storyboard

The spoken script is the **minimum** the visuals must deliver. A shot plan is a **performance plan**, not a word→animation-key lookup table.

**Three ways visuals stay ahead of the voice:**
1. **Temporal lead** — start the physical anticipation/setup *before* the narrator names the event. (Sam starts sprinting toward the cage before the line "He ran for the cage..." finishes; the golem's arm is already raised before "smash".)
2. **Informational lead** — show context the words omit (the witch's fog before she appears; the King's crown and two bodyguards; the empty library board reading CLOSED; the golem pointing at the cage in shot 23).
3. **Performance lead** — execute the whole contextual behavior sequence, never just a keyword prop or a frozen pose.

**Quality hierarchy — target Level 3–4 on every important beat:**

| Level | Name | What it looks like |
|---|---|---|
| 0 | **Contradictory** | Narrator says *"tripped"* while the actor stands upright; *"ducked behind the tree"* while standing in the open; *"poured out a whole pile"* while standing idle. **INSTANT REJECT.** |
| 1 | **Keyword matching** | A random prop box spawns beside a still actor. **REJECT.** |
| 2 | **Literal compliance** | Bare verb pose: no anticipation, no transition, no consequence. |
| 3 | **Complete performance** | Previous state → stimulus → anticipation → intermediate motion → contact → follow-through → persistent result. **Minimum bar.** |
| 4 | **Directed storytelling** | Visuals lead the narration, POV/framing delivers emotion and discovery, and the beat works 100% on mute. **Target.** |

**Film #4 Level-0 example (caught late):** narration line [24] said *"He ran for the cage, tripped, and everything flew out of his grip"* while the staged action was: Sam runs to the cage, kneels, and a potion + apple fly out of his hands by script. The words said one thing, the pixels showed another. **Fix:** rewrite the line to match a cleaner, stronger action and stage that action fully — *"He ran for the cage and threw the weakness potion at Mr. Wren."* The potion must arc from his hand to Mr. Wren and splash on him; the apple must also fly/land visibly. Never patch a contradictory line by adding a weird stumble — change the line to the beat that reads best on camera.

---

## 4. The 7-Step Action Decomposition (For Every Key Verb)

For every key verb in the script (run, throw, hand over, nod, trip, duck, pour, drop, look up, jump...), write down all seven steps before you touch `build_autokey.py`:

1. **Previous state** — physical + emotional (Sam standing at the stall, holding the potion, unsure).
2. **Motivation / stimulus** — what makes the motion happen right now (golem arm raises → he must act; witch holds out the bottle → he reaches).
3. **Anticipation** — the wind-up: dip, recoil, weight shift, head turn, arm pull-back. *No anticipation = puppet motion.*
4. **Intermediate motion** — actual travel over frames. **No teleporting.** Jumps are ballistic arcs keyed every ~4 frames (`y: 5.0 → 0.0` with squash on landing). Throws have a backswing then a forward release.
5. **Primary action & contact** — hand on bottle, bottle leaves hand, purple splash at Mr. Wren's feet, apple pushed through the hatch. Contact must be on/near the spoken word.
6. **Consequence & environment response** — Mr. Wren shakes, the golem flinches, the King stares, sparks.
7. **Follow-through, recovery & persistent state** — Sam does not snap back to neutral; the dropped item stays on the ground; the open chest stays open; Mr. Wren's shaking resolves into drooping; Sam slumps then springs up.

**Hard bans:**
- **NEVER** teleport between states (no *"hopped back down"* without an animated arc).
- **NEVER** substitute an animation name for inspecting the rendered pixels.
- **NEVER** use a lazy wide shot when the narration lists 3 things (*"the chain, the hungry dog, and the crowd ignoring it"* → 3 crisp POV/close cuts).
- **NEVER** fake a prop with a plain brown cube or an unwrapped UV sheet when a real model exists.
- **NEVER** claim a character is *"hiding"* or *"ducking"* when their full upright body is visible from the seeker's side.
- **NEVER** use `peek` for stealth — in `src/minecraft/mobs/itw2.ts` it turns the whole mob neon yellow `#ffd35a`. Use `duck`, `crouch`, `doubleTake`, or move behind real cover.
- **NEVER** define the same act twice (e.g. `duck`/`trip` in both passes of `acts.ts` doubled offsets to −1.1m and sank the skeleton underground). Acts are single-pass in pass 2.
- **`trip` throws the body ~1.4 blocks forward** (`r(dy=-0.38*d, pitch=1.32*d, fwd=0.35*d)`). Stop actors ≥1.2m clear of cage corners/walls before any trip, and verify the whole arc with `camprobe.py` + the gate.

---

## 5. Readability: The Phone Test

The audience watches 9:16 vertical video on a phone, often on mute, at arm's length. **If a story-critical object or action needs a zoom to see, it fails.**

```
READABILITY TEST — run on every captured frame of every story beat:
[ ] At 25% zoom in the image viewer, can I still tell what the hero is holding?
[ ] Is it the right color/tint for what the script calls it? (grey potion, golden apple, white sparks)
[ ] Is it upright and facing the camera — not edge-on, not sideways, not flat like a card?
[ ] Is it in front of the torso/face — not buried behind the fist, sleeve, hair, or another actor?
[ ] Is the face readable and inside the safe zone y ∈ [0.08, 0.85], x ∈ [0.06, 0.94]?
[ ] Does the frame work with captions covering the bottom-centre? (captions never cover faces/props)
[ ] Can I tell which shot this is compared to the shot before it?
```

**Size matters.** At `vfov 58°`, a 24px item in a 1080-wide frame is ~2% of the width. On a phone that is a glint, not a prop. A held prop that carries the plot (golden apple, weakness potion, book, diamond) should be:
- scaled large enough to occupy roughly **10–18% of the frame height** in a close/medium shot (e.g. base item scale ×0.82–1.0 in hand, not ×0.55),
- **upright**, facing the camera / the actor's forward direction,
- **positioned at the front/side of the body** at chest or eye height, never inside the torso silhouette,
- **tinted correctly** (the grey weakness potion must read grey-purple, not an untinted pale-blue bottle).

---

## 6. Staging, Handoffs and Held Props (The #1 Source of "Invisible" Story)

Film #4's potion was "in the film" for four shots and visible in almost none of them. Everything below is what we found and the rules that prevent it.

### 6.1 Why the potion disappeared (root causes)
1. **Wrong grip for flat items.** Held props with `grip: "item"` were drawn at **0.55 scale** with grip offset `[-6, 2]`, rotated sideways/flat (item basis had x→up, y→forward), so the bottle was a tiny sideways sliver, half hidden behind the fist and body.
2. **Untinted overlay.** `item/potion_overlay.png` is a raw grayscale liquid mask. `compile.ts` passed `spriteOverlay` through with no tint, so the weakness potion composited as a pale blue-white bottle instead of the grey/purple weakness liquid. It read as "default water bottle", not "weakness potion".
3. **Cameras buried the hand.** Shots 15/16/17/23 were wide or occluding (shot 17's raised hand was in front of Sam's face; shot 23 had the arm at his side; shot 16 was a tiny speck at the frame edge). A prop the camera cannot see does not exist.
4. **Handoff had no staging.** In shot 15 the witch was supposed to give the potion to Sam, but the switch happened without clear chest-height presentation, reach, contact and receipt. Viewers could not tell who had the bottle or when it changed hands.

### 6.2 Rules for held props and handoffs
- **Held item grip (`grip: "item"`, `Actors.tsx` `heldObject`):** generic flat items are held **upright**, **bottom-center**, **scale 16·s·0.82** (not 0.55), with a slight emissive lift so they read in night/fog shots. No sideways card, no offset into the fist.
- **Humanoid anchor (`Mob.tsx`):** the `g === "item"` held layout puts the item's **bottom at the fist** (~`[-1, 10.6 − by, -4.2]` in model space) with a **forward-facing basis**. A per-frame effect forces the item upright in world space (like the `"hang"` logic) so raised arms (`lookHands`, `reach`, `patChest`) do not flatten the bottle edge-on.
- **Overlay tint:** compiled-only field `spriteOverlayTint` (in `types.ts`, not in the strict `PropPlacement` schema). `compile.ts` sets the weakness-potion overlay tint to purple (`#b07cff`-family) matching the splash burst color. `Item.tsx` `compositeItemTexture` multiplies the grayscale mask by the tint. Mirror it in the standalone Tester (`tools/tester/tester.html` / `scripts/tester.py`) so review matches render.
- **Stage handoffs as a 5-beat mini-scene:** holder presents at chest (`patChest`, bottle clearly visible to camera) → holder reaches out (`reach`) → contact at the agreed frame → receiver's hand/item switches at that exact frame → receiver holds it at chest (`lookHands`) and reacts. Never let an item change owners without a visible reach and contact.
- **Keep both faces and the prop in frame** during a handoff (two-shot at exhibition distance, or an over-the-shoulder with the prop in the gap). The prop belongs in the centre third at chest height, facing the lens.
- **Shake test:** if the hand or item moves, the prop must move with it. If the arm lowers, the item lowers. No floating props.
- **Verify in the Tester HTML at 1:1** and at 25% zoom before you believe the prop is visible.

---

## 7. Camera: Every Shot Must Be a New Idea

The camera is a storyteller, not a security feed. A beautiful shot that hides essential information fails.

### 7.1 Vertical 9:16 framing math
`hfov` is narrow. At `vfov = 58°`, half-width ≈ `0.312 × distance`.
- Tight face/object close-up: **d = 3.5–5.5m, fov 40–48°**
- Two-shot / interaction: **d = 6.5–8.5m, fov 48–54°**
- Wide group (6–11m span): **d = 15–20m, fov 58–66°**
- Safe zone: heads/faces `y ∈ [0.08, 0.85]`, `x ∈ [0.06, 0.94]`.

### 7.2 Rules
- **No repeated near-identical closeups.** Film #4 shots 20 and 22 both framed Mr. Wren from the same front-right angle; the second read as a rerun. **Fix:** low front-left 44° on shot 20, front-right 44° on shot 22. Scan the contact sheet and ask of every adjacent pair: *what is different?*
- **No lazy wides during discovery or lists.** Use POV (`raw.pov`) for shock/ambush, suspense reveals (*"Nothing."*) and triple realization lines (3 distinct cuts: chain → hungry → crowd).
- **Every multi-figure shot needs a sightline check.** Compute the camera→subject line at the blocker's depth (radius ~0.47m for a humanoid) for BOTH subjects before moving anyone. With camera, lead and golem/zombie near-collinear, a 10cm shift flips `SEE_BLOCKED` from the zombie to the golem. Gate PASS only when each blocked ratio ≤25%.
- **Project the payoff.** Film #4 shot 29's OPEN board was clipped because the camera was framed to the actors, not the board. Project board corners, both actors and any burst through `camprobe` / the gate and widen until they fit inside the safe zone with headroom.
- **Never lose an actor the narration names.** Film #4 shot 16 cut Sam off at the right edge; shots 26/29 had actors at the frame edge or hidden behind the cage. Run `camprobe.py` on actor/board/item keyframes for every changed shot.
- **One location is fine for a standoff/eavesdrop beat** — but only if angle, height, distance or POV changes meaningfully every 2–3.5 seconds. Shot 23 is the model: one locked camera, static staging, four distinct beats (walk in → look at potion → determined nod → look up at golem).
- **Camera pans match action** and land on the emotional truth (pan left from the dog eating → skeleton at the table). Don't jiggle during a held silence.
- **Never cut abruptly at the end.** Hold the final image ~1.5–2.5s before a gentle fade.

### 7.3 Shot 24 case: staging a throw, not a stumble
The old beat had Sam run, trip, and drop everything; the pixels showed a kneel and scripted item flights. The new beat must be a **complete, readable throw**:
- Sam sprints from the plaza toward the cage/hatch (visible run, legs/arms, dust optional real footfalls only — no random bursts).
- He plants his feet, winds up (anticipation: weight back, arm back), and **releases the weakness potion** toward Mr. Wren — the item leaves his hand at the release frame on a visible arc (`raw.items` flight, no teleport) and **splashes purple on Mr. Wren** on contact.
- The **golden apple** also leaves his grip and lands/is offered at the hatch so the cure logic survives; Mr. Wren stays in frame; the golem stays in frame reacting (pointing → flinch).
- Sam ends near the hatch where shot 26 begins (he sits slumped there) — **continuity**. No kneel/trip mismatch, no teleport between shots.
- **Line [24] changes to match:** *"He ran for the cage and threw the weakness potion at Mr. Wren."* Because this changes TTS clip 06 (lines 22–29), timing shifts for shots 22–29 while shots 01–21 stay frame-identical.

### 7.4 Rework recipes that worked (keep reusing)
- **Shot 15 (handoff):** locked two-shot, witch holds potion at chest (`patChest`) → reaches → presses into Sam's hand → Sam raises it and looks at it; potion large, upright, tinted.
- **Shot 16 (hesitation):** keep both Sam (holding potion up, looking at it) and the witch (laughing, strolling off into the fog) clearly in frame. Cut nothing off at the edge.
- **Shot 17 (fear):** close-up on Sam's raised hands/potion, readable and upright; then cut to Sam + caged zombie so *"it might hurt him"* has a target.
- **Shot 23 (decision):** medium close on Sam entering, holding the potion up at chest, looking at it → determined nod → looking toward golem/cage. Locked camera, no repeated framing.
- **Shot 26 (celebration):** 4.8s was over the retention ceiling, so split via `sub_shots`: close two-shot (Sam slumped → hears sound → looks up) → hard cut to wide (white/gold sparks cure Mr. Wren into the librarian with book; Sam springs up, pumps both fists, jumps twice; librarian nods and waves).

---

## 8. Editing, Pacing and Sound

- **Pacing:** most visual setups **1.5–3.5s**. Split long lines (>3.2s) with `sub_shots` or `cut: true` camera keys. One-shot setups over 4.0s trip the retention check — split them visually while keeping `raw.cam` keys, rather than stretching one static framing.
- **Earned silence:** `# clip XX-silence wait 1.3` right before a punchline/reveal (*"Nothing."*). Let dead air and stillness work.
- **Warm endings need breath:** add a lingering beat + gentle fade after the final payoff.
- **TTS/audio:** default `edge-tts` (`--engine edge --voice en-US-GuyNeural --rate=+10%`), aligned in CI (`narration.py build <slug> --require-alignment`). Never synthesize TTS or mix audio on the owner's laptop — CI does it. If you change any narration line, the affected TTS clip is regenerated and later shots shift timing; keep a frame map of the shipped MP4 if you plan to patch it.
- **Music:** default `assets/music/InThisTownMusic.aac`; shift to `assets/music/in_this_town_sad.m4a` (`loop:false`) for tender/mercy turns; ambient beds (`night`, `cave`, `village`, `dawn`) and crisp word-matched SFX (footsteps, chest creak, thud/drop, bark, wind).
- **Bursts are a budget, not decoration.** `_add_shot` filters `raw["bursts"]` to an explicit **allowlist** of intentional consequence bursts only (e.g. gold on apple payoffs, purple on potion splash, white/gold on the cure, shot 29 gold at f53). Delete every grey/dust/teal/multi burst. Random particles scream "auto-generated" and hide real ones.
- **Captions:** crisp high-contrast white Minecraft pixel font, lower-centre safe zone, never over faces, bowls, chains or dropped props. Check fresh smoke sheets for truncated/garbled words and caption/prop overlap.
- **Voice defaults:** every actor key defaults to `gait: "idle"`; `walk` only on real movement paths, or legs pump while standing still.

---

## 9. Case Study: Film #4 — Everything That Was Wrong and How It Was Fixed

*The Player Who Sold Everything For A Zombie* (29 shots, server-lore). Shipped as run 51479489043 (commit `6e471433` + audio `f8bc027e`), then owner critique exposed further flaws. This section is the complete log: every defect, every root cause, every fix.

### 9.1 Round 3 audit — owner critique fixes
| # | Flaw | Fix | Verified by |
|---|---|---|---|
| 1 | **Shot 26 celebration truncated / over-long one-shot** | Extended line [26] to 4.8s, split into two visual setups via `sub_shots`: close two-shot (slumped → hears sound → looks up) → hard cut wide (white/gold sparks cure Mr. Wren into librarian with book; Sam springs up, pumps both fists, jumps twice; librarian nods/waves) | Tester frames 1495/1530/1552/1565/1582/1600/1630; preflight passes with only word-count WARN |
| 2 | **Random particle bursts everywhere** (grey/dust/teal/multi) — looked auto-generated | Allowlist in `_add_shot`: only intentional gold/white/potion bursts survive (shots 01, 02, 03, 18, 24 f63/f65, 26 f65/f68/f88/f114, 29 f53) | Code filter + contact sheets |
| 3 | **Shot 08 apple unreadable** | Sam holds golden apple in both hands at frame 0 with `lift` for the full shot; no talk/burst | Tester frames 400/430/460 |
| 4 | **Shot 15 potion looked like a plain water bottle; no chest presentation before handoff** | Added layered-sprite support (`spriteOverlay` for `item/potion_overlay`) in engine (`compile.ts`, `types.ts`, `Item.tsx`, `Actors.tsx`, `Items.tsx`) **and** the standalone Tester (`tester.html`); witch `patChest` f0–16 → `reach` f16–34 → Sam takes at f28, raises and looks at it; camera widened to `[-7.7,1.5,10.8]` look `[-9.85,1.02,6.5]` fov 60 to clear head-cut | Tester 805/815/830/852 |
| 5 | **Shot 23 static/blocked staging, repeated framing** | Full rework: one locked camera `[5.4,1.7,8.8]` look `[3.35,1.2,2.6]` fov 58; Mr. Wren caged left, golem right pointing at cage, Sam walks in (155.2° yaw) → turns to camera (−22°) → looks at potion → determined nod → looks up at golem | Tester 1290/1312/1320/1344; zero blocked/head-cut findings |
| 6 | **Golem vanished in shot 24** | Golem added at `[4.35,0,2.5]` facing cage, pointing f6–36, reacting in shock f63; potion splash f63 and golden apple f65 bursts kept, dust/grey removed | Tester 1350/1375/1395/1410/1412/1425 |
| 7 | **Shot 29 payoff board clipped** | Single intentional gold burst at f53; framing widened so OPEN board, both actors and burst fit in safe zone | Tester frames ~1900+, gate/camprobe |

Round 3 verification: `npm run typecheck` pass; `test_direction.py` 181 passed / 0 failed; preflight 0 FAIL / 1 WARN (narration [26] 21 words, intentional); gate 0 FAIL / 44 WARN → PASS over 29 shots (remaining WARNs are safe-zone edges / one facing warning). Qwen returned `CRITIC_OFFLINE` (HTTP 503 content safety screening unavailable, exit 4) → exact error recorded in `review.md` + full Offline Critic Self-Audit; final render dispatched with `skip_qwen=true`.

### 9.2 Round 4 audit — the invisible weakness potion and the fake trip
After the MP4 shipped, frame-by-frame inspection of the actual video exposed these flaws:

| # | Defect (what a viewer saw) | Root cause | Fix |
|---|---|---|---|
| 1 | **Weakness potion invisible / unreadable** in shots 15, 16, 17, 23 (and barely a speck at 16/24) | (a) `grip:"item"` in `Actors.tsx` `heldObject` drew flat items at 0.55 scale, sideways/flat (item basis x→up, y→forward), offset `[-6,2]` inside the fist/body; (b) `Mob.tsx` had no humanoid `item` layout anchor and no per-frame upright effect, so raised arms turned the bottle edge-on; (c) `compile.ts` passed `potion_overlay` raw grayscale with no tint → pale blue-white bottle instead of grey/purple weakness potion | (a) `Actors.tsx`: flat item grip upright, bottom-centre `[0,0]`, scale ~16·s·0.82–0.85, faint emissive; (b) `Mob.tsx`: humanoid `g==="item"` branch places item bottom at fist (~`[-1, 10.6−by, -4.2]`) with forward-facing basis + per-frame effect keeps it upright facing mob forward in world space (like `"hang"`); (c) new compiled-only `spriteOverlayTint` in `types.ts`; `compile.ts` sets purple tint (`#b07cff`-family) for `item/potion_overlay`; `Item.tsx compositeItemTexture` multiplies mask by tint (Tester mirrors it) |
| 2 | **Buried handoff / no visible giving** in 15–16 | Wide framing; witch never presented at chest clearly; camera cut Sam's side off (shot 16 Sam clipped at right edge) | Shot 15: closer locked medium two-shot, potion held prominently at chest then handed over with visible reach/contact + pop; Shot 16: tighter framing keeping BOTH Sam (potion up, looking at it) and witch (laughing, walking off) fully in frame |
| 3 | **Potion hidden at face/side** in 17 and 23 | Shot 17 wide/close mix had raised hand in front of face; shot 23 Sam's arm at side, potion out of view | Shot 17: close-up on Sam's raised hands/potion (upright, facing camera, readable) then cut to Sam + caged zombie; Shot 23: medium close on Sam, potion held up at chest, look at it → determined nod → look toward golem/cage |
| 4 | **Narration ↔ action contradiction in shot 24:** line said *"tripped, and everything flew out of his grip"*, pixels showed run + kneel + scripted item flights; no readable throw | Line was rewritten earlier without re-staging the action; `trip` act not used / would clip cage; kneel was a leftover | Rewrite line [24] to *"He ran for the cage and threw the weakness potion at Mr. Wren."* Stage the full throw: sprint toward cage/hatch → plant/wind-up → potion leaves hand and arcs visibly → purple splash on Mr. Wren; golden apple also flies/lands near Wren (keeps cure logic); golem stays in frame reacting; Sam ends near hatch (continuity with shot 26 sit). TTS clip 06 (lines 22–29) regenerates in CI; shots 1–21 stay frame-identical |

**Splice plan (patch the shipped MP4, don't wait for a full local render):**
Local Remotion rendering is prohibited on the owner's laptop, so fixed shots come from CI. Because only clips 06 (lines 22–29) and shots 15–17/23/24/25–29 change, the new CI MP4 is spliced frame-exactly into the old one with ffmpeg (local trim/concat is allowed):
- old frames **0–799** = shots 1–14 (unchanged: narration clips 01–05 + shots 01–14)
- new frames **800–967** = shots 15–17 (clip 06 portion, new timing)
- old frames **968–1249** = shots 18–21 (unchanged tail of clip 05 / clip before 06)
- new frames **1250–end** = shots 22–29 (new clip 06 onward, with new audio)

Verify with `ffprobe` (duration, fps, frame count, audio/video codecs), extract frames at every splice boundary and at each changed shot's key beats, confirm the audio is continuous and the new narration is audible/embedded. Final MP4 goes to `/home/mellbot/Downloads/ThePlayerWhoSoldEverythingForAZombie.mp4`.

**Why patching is safe when done this way:** the boundary frames are chosen at narration-clip / shot boundaries where the old and new timelines are identical up to the edit point (clips 01–05 unchanged), and the splice replaces complete shots, never mid-shot. Frame-exact counts come from `ffprobe` on the old MP4 and the narration timing map; always verify boundary frames match shot identity and audio has no click/gap.

---

## 10. Engine & Pipeline Lessons

### 10.1 Stale Tester HTML / raw data
- `npm run tester -- <slug> --copy --raw --build-only` embeds **raw project files** (`projects/<slug>/sets/*.voxel.json`, `anim/autokey.json`, `shots.json`) — **not** the staged `public/mc-preview/.../direction.json`.
- If you edit `anim/build_autokey.py`, you must: run the builder → **re-stage** (`python3 scripts/stage_composition.py <slug>` + `build_sets.py` if sets changed) → rebuild Tester → verify the *rebuilt* HTML. Old HTML files sit stale in `tools/tester/` and in Desktop `subq-film-*`.
- Tester raw data and staged data can disagree. Gate/preflight run on **staged** data; Tester runs on **raw** data. Always keep them in sync before claiming a shot is verified.

### 10.2 First-frame stale camera in headless Chromium
In a fresh headless browser, the very first `fullFrame` jump can render a stale shot/camera from the previous shot (Film #4 shot 09 f0 looked like the old view). **Always capture 1–2 warm-up frames before the first target frame** (or include preceding frames), and re-check any suspicious frame in a fresh script before judging it.

### 10.3 Verify pixels, not summaries
- A gate PASS, preflight PASS, typecheck PASS, or a builder log **is not proof of rendered quality**. Open the frames.
- Name envelope problem: earlier evidence sheets existed but the agent summarized them from memory. Capture per-shot frames from the actual built Tester HTML (headless Chromium via `/tmp/opencode/cap.mjs`, or the owner's smoke sheets), view each one, and record exact frame numbers in `review.md`.
- Delete scratch images from `/tmp/opencode` after viewing (disk is tight: ~2GB free earlier).

### 10.4 The check sequence that works (run ALL of these, fix, then run again)
```bash
cd /home/mellbot/worktrees/sl-zombie-apple   # branch film/sl-zombie-apple
# 1. Rebuild sets/props if needed
python3 projects/<slug>/sets/build_sets.py            # only if sets changed
python3 scripts/mccheck/sets.py
# 2. Rebuild autokey + stage (staged files feed gate/preflight)
python3 projects/<slug>/anim/build_autokey.py
python3 scripts/stage_composition.py <slug>
# 3. Deterministic checks
python3 scripts/mccheck/gate.py --base public/mc-preview/<slug>/short --step 3   # or current step
python3 scripts/preflight.py <slug> --strict
python3 scripts/test_direction.py
npm run typecheck
# 4. Tester for visual review (warm-up frames in cap.mjs!)
npm run tester -- <slug> --copy --raw --build-only
# 5. Review captured frames at 1:1 AND 25% zoom; fix; re-run 1–5 after last edit
# 6. Commit + push, dispatch CI (render-chunked-tts.yml), skip_qwen=true if CRITIC_OFFLINE recorded
```
- Run `camprobe.py` on changed shots' critical frames (actor/board/prop visibility, head cuts, blocked ratio ≤25% for all subjects).
- `preflight.py --strict` must exit 0 (0 FAIL). Gate must be 0 FAIL. Typecheck clean. `test_direction.py` all pass.
- The gate/CI `SEE_BLOCKED` / `HEAD_CUT` run at gate step 3 — verify before dispatch.
- Re-run the whole check sequence **once more after your last edit** (Flash-class models: fixes often introduce a fresh regression).

### 10.5 CI render, critic and timing
- CI workflow: `.github/workflows/render-chunked-tts.yml` (TTS → alignment → stage → gate → chunked render → join/publish → release asset).
- TTS clip borders: changing a line in clip 06 changes alignment for lines 22–29 only; earlier clips' timings stay identical. Build a shipped frame map before patching any MP4.
- Qwen critic can return `CRITIC_OFFLINE` (exit 4 / HTTP 502/503/504). Per protocol: record exact error + UTC timestamp in `review.md`, complete the 6-point Offline Critic Self-Audit with real frame evidence, then render with `skip_qwen=true`.
- CI smoke tests are slow (~50 min at 0.5 scale) — do not cancel near completion. Full chunked render runs on the branch; download asset URL is `https://github.com/Mellow048/kmanincraftghhj22/releases/download/render-<N>/<Name>.mp4`.
- Commit with `git -c user.name="Mellbot" -c user.email="mellbot@local" commit`. Keep the worktree/branch (`worktrees/sl-zombie-apple`, `film/sl-zombie-apple`).
- Post-release logging: update `memory/STORY_HISTORY.md`, `USED_PREMISES.md`, `USED_ENDINGS.md`, `CHARACTER_REGISTRY.md`, and any new lesson in `memory/PRODUCTION_FAILURES.md`.
- **Local machine rule (owner's laptop):** no local Remotion renders, no `smoke_render.mjs`, no TTS synthesis, no audio mixes. Allowed: git, pure Python checks, `npm run typecheck`, `npm run tester -- ... --build-only`, GitHub Actions, headless-Chromium screenshots of Tester, `stage_composition.py`, `sets/build_sets.py`, `scripts/mccheck/sets.py`, ffmpeg splice/encode of already-rendered pieces.

### 10.6 Prop/sprite layering checklist
- Every layered item needs: base sprite + overlay mask + tint if the mask is grayscale.
- Tinted overlays must be applied in **both** the engine (`compile.ts` → `Item.tsx`) and the standalone Tester (`tools/tester/tester.html`, `scripts/tester.py`); otherwise the review lies.
- Don't put compiled-only fields into the strict `PropPlacement` schema; add them to the compiled type (`types.ts`) and set them during compile.
- After changing item rendering, screenshot the item in: daylight hold, night hold, mid-throw, splash, and at 25% zoom.

---

## 11. Production Failures 1–21 (The Full Log — Never Repeat These)

From `memory/PRODUCTION_FAILURES.md` (real bugs/mistakes caught in rendered MP4s):

1. **Floating wolf ear dots** (`mobs/models.ts`): `ear_r`/`ear_l` had double offset (`at:[-2,-5,0]` + `o:[-3,-5,0]`), floating 5px above the skull. **FIXED** (`at:[0,0,0]`). Always inspect mob faces/ears on smoke sheets.
2. **Exploded/fake carried chest (`chest_carry_slide`):** `blockProps` maps flat UVs per face, not entity atlases (`entity/chest/normal` exploded); plain brown cubes looked nothing like a chest. **FIXED:** use real animated `raw.chests` (`ChestSpec: pos, rot, open, scale`) in `Chest.tsx` so the exact chest is opened, carried, dropped and tilted to pour bones.
3. **Solid yellow glow glitch (`peek` act):** turns the entire mob neon yellow `#ffd35a`. **BAN** `peek` for stealth — use `duck`, `crouch`, `doubleTake`, or real motion behind cover.
4. **Narration says action, actor stands still:** *"tripped"* → use real `trip` act + dropped tumbling chest + spilled bones; *"ducked behind the tree"* → real `duck` (−0.54m crouch) actually hidden behind trunk/bushes; *"hopped back down"* → ballistic arc `y: 5.0 → 0.0`; *"poured out a whole pile"* → tilt real chest ~85° + shower 8–10 tossing `bone` items.
5. **Lazy wide shots instead of POV:** on a discovery (*"Nothing."*) or a 3-item list (*"the chain, the hungry dog, and the crowd ignoring it"*), use `raw.pov` with rapid distinct cuts — never one flat wide.
6. **Boring "staring at fire" party:** always decorate parties (inlaid colourful wool dance floor, overhead bunting, hanging string lanterns, real `cake` feast table, confetti bursts, `♪/♫` worldMarks, varied facing directions and dance acts).
7. **Abrupt/unexplained endings:** never slap on an unexplained gag or cut off right after a reveal — give the payoff a warm breathing beat.
8. **Humanoid `crouch` false ban:** `safecraft.py`/`preflight.py` once forbade `crouch` on skeletons. **FIXED:** allowed on all humanoid rigs.
9. **Rigid `fallBack` on villagers:** only lays down humanoids cleanly — use `bed` act (`f:-10, ein:0`) for villagers lying flat asleep.
10. **Token bloat from 60+ overlapping `.md` files:** replaced with `AGENTS.md` + 6 concise `standards/` files + `references/` + `memory/`.
11. **Double-applied `duck`/`trip` in `acts.ts`:** defining them in both passes doubled `body(-0.54)`/`body(-0.56)` to −1.08m/−1.12m, submerging the skeleton. **FIXED:** single-pass only in pass 2; `squat(1.02*w,w)` keeps feet on `y=0`; `trip` uses `body(-0.38*drop + slam, 1.32*drop, ...)`.
12. **Staged `direction.json` has no `actors` dict; `exit:group:a,b@x-y` tags break the exit-tag int parser;** CI `SEE_BLOCKED`/`HEAD_CUT` run at gate step 3 — verify with `gate.py --step 3` before dispatch. CI smoke ~50 min at 0.5 scale; don't cancel near completion.
13. **`trip` pitches the body ~76° and throws it ~1.4 blocks forward** (`r(dy=-0.38*d, pitch=1.32*d, fwd=0.35*d)`). Film #4 shot 24 Sam stopped next to the glass cage corner and clipped the wall. **FIX:** stop actors ≥1.2m clear of solid cage corners/walls before a trip; verify the full trip arc (lead-in + hold + recover) with `camprobe.py` and the gate, not just the root position.
14. **Repeated near-identical closeups:** Film #4 shots 20 and 22 framed Mr. Wren from the same front-right angle — the second read as a rerun. **FIX:** vary side/height/focal length (low front-left 44° shot 20, front-right 44° shot 22); scan contact sheets for duplicate compositions.
15. **Payoff framing:** Film #4 shot 29 (Sam + cured Mr. Wren + gold OPEN board + confetti) was too tight — the OPEN board was clipped. **FIX:** project board corners, both actors and bursts through `camprobe`/gate and widen until all fit safely with headroom.
16. **Raw Tester first-capture-frame stale camera:** in fresh headless Chromium the first `fullFrame` jump can render a stale shot/camera from the previous shot. **FIX:** capture 1–2 warm-up frames before the first target frame, and confirm suspicious frames in a fresh script.
17. **Raw Tester embeds RAW project JSON:** `npm run tester -- <slug> --copy --raw --build-only` embeds `projects/<slug>/sets/*.voxel.json`, `anim/autokey.json`, `shots.json` — not staged `public/mc-preview/.../direction.json`. **FIX:** regenerate `autokey.json`, re-stage, then rebuild HTML and verify the rebuilt HTML itself; old HTML files go stale.
18. **Alone-visible-actor framing on prop/payoff beats:** Film #4 shots 26/29 had actors at the frame edge or hidden behind the cage while narration described them. **FIX:** run `camprobe.py` on actor/board/item keyframes for every changed shot before final build, not only the gate's PASS.
19. **Buried handoff props / missing liquid read (shot 15):** weakness potion was a plain base sprite with no grey liquid and the witch never held it at her chest before the handoff. **FIX:** layered sprites (`spriteOverlay` for `potion_overlay`) composite in engine and Tester; stage handoffs `patChest` → `reach` → held switch → `lookHands`; verify the prop actually reads in the captured frame.
20. **POV-blocking sightlines on three-figure shots (shots 23/26):** with camera, lead, and golem/zombie near-collinear, shifting one actor 10cm flips `SEE_BLOCKED` from zombie to golem. **FIX:** compute the camera→subject line at the actor's depth (radius 0.47m humanoid blocker) for BOTH subjects before moving anyone; adjust camera x/lead x together; gate PASS only when each blocked ratio ≤25%.
21. **Retention ceiling vs. one-shot staging (shot 26):** extending a celebration to 4.8s tripped the `>4.0s` retention check even after re-staging. **FIX:** split the cue visually with `sub_shots` (close two-shot → cut wide) while keeping `raw.cam` keys; preflight then passes with only the word-count WARN.

**Round-4 additions (Film #4, 2026-12-24) — fold into `memory/PRODUCTION_FAILURES.md`:**
22. **Flat held items (`grip:"item"`) drawn sideways/flat, small, buried** → `Actors.tsx` `heldObject`: upright bottom-centre `[0,0]`, scale ~16·s·0.82–0.85, slight emissive; `Mob.tsx`: humanoid `g==="item"` anchor at fist + per-frame world-upright basis so raised arms never turn the prop edge-on.
23. **Grayscale sprite overlays composited untinted** → compiled-only `spriteOverlayTint` (`types.ts`), purple for `item/potion_overlay` in `compile.ts`, multiply in `Item.tsx compositeItemTexture`, mirrored in Tester HTML. Otherwise the weakness potion reads as a pale water bottle.
24. **Camera burying the hero prop** (wide shots, hand in front of face, arm at side) → redesign shots 15/16/17/23 around the prop: chest-height presentation, medium two-shot/close-up, prop in centre third, upright, facing lens.
25. **Narration says "tripped" but staging kneels and drops items by script** → rewrite line [24] to the readable beat (*"ran for the cage and threw the weakness potion at Mr. Wren"*) and animate the full throw: sprint → plant/wind-up → potion leaves hand on visible arc → purple splash on Mr. Wren → apple also flies/lands → golem reacts in frame → Sam ends near hatch. Patch the shipped MP4 frame-exactly via ffmpeg splice (old 0–799 + new 800–967 + old 968–1249 + new 1250–end).

---

## 12. Pre-Ship Checklist (Copy Into Your Workflow)

**Script**
- [ ] Category chosen; `memory/USED_*` checked; Frame 0 drawable with zero text; twist in line 1–2.
- [ ] Every beat cause→effect; plants before payoffs; no clichés; no labels for emotions.
- [ ] Ending shows cost → choice → consequence → reaction → breathing beat; no abrupt cutoff.

**Shot plan (every beat)**
- [ ] 7-step decomposition written for every key verb: previous state → stimulus → anticipation → motion → contact → consequence → persistent state.
- [ ] No Level 0/1/2 beats. No teleporting. No `peek`. No double-pass acts.
- [ ] Hero prop readable at 25%: size, upright, tint, in front of body, centre third.
- [ ] Handoffs: present → reach → contact → switch → hold/look.
- [ ] Every shot differs from neighbours in angle/height/distance/staging; no duplicate closeups.
- [ ] Sightlines checked at blocker depth for ALL subjects; blocked ratio ≤25%.
- [ ] Payoff framing projects props/board/bursts/actors inside safe zone with headroom.
- [ ] Longest one-shot setup ≤4.0s (split with `sub_shots` / `cut:true` if longer).
- [ ] Bursts allowlisted to consequence-only; captions do not cover faces/props.

**Build & QA**
- [ ] `build_sets.py`/`sets.py` if sets changed.
- [ ] `build_autokey.py` → `stage_composition.py <slug>`.
- [ ] `gate.py --base public/mc-preview/<slug>/short --step 3` → 0 FAIL.
- [ ] `preflight.py <slug> --strict` → 0 FAIL.
- [ ] `test_direction.py` → all pass; `npm run typecheck` → clean.
- [ ] `npm run tester -- <slug> --copy --raw --build-only`.
- [ ] Headless screenshots with **warm-up frames**; every changed shot inspected at 1:1 and 25% zoom; frames recorded in `review.md`.
- [ ] Re-run all checks after the last edit.
- [ ] Commit as `Mellbot <mellbot@local>`; push branch; dispatch CI render; if `CRITIC_OFFLINE`, record exact error + Offline Critic Self-Audit, then `skip_qwen=true`.
- [ ] Verify the final MP4 (ffprobe + extracted frames at boundaries and key beats); copy to Downloads; log in `memory/`.

**Never on the owner's laptop**
- [ ] No local Remotion render / `smoke_render.mjs` / TTS synthesis / audio mix.

---

## 13. What "Done" Means

- A **verified pixel-level performance** on every narration beat, confirmed on frames from the actual built HTML/MP4 — not a JSON plan, not a gate summary.
- The story makes a stranger stop at Frame 0, understand each beat on mute, see every setup pay off, and feel the ending had room to land.
- Every flaw found in this document's log has a rule here that stops it from happening again. When you find a new flaw, add it to `memory/PRODUCTION_FAILURES.md` **and** to this document's checklist so the next agent starts smarter than you did.
