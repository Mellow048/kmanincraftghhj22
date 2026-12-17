# How to Make a Perfect Short (By the Owner)

> **"Now this is what I call a perfect short!"** — Owner's final verdict on [*In This Town, Everyone Gets a Flower Except Me*](InThisTownExceptMe.mp4) (`118.97s`, `1080x1920`, `30 fps`, `3569` frames).

This reference exists because getting here took brutal honesty. Earlier drafts failed (`0/10`) even on top-tier reasoning models—until every lazy habit was ripped out, every broken camera/timing bug was hunted down frame by frame, and real story directing took over.

Read this before writing a single word of `narration.md` or placing a single keyframe in `build_autokey.py`.

---

## Folder Contents

- [`InThisTownExceptMe.mp4`](InThisTownExceptMe.mp4) — Final approved short (portable H.264 reference encode alongside [`thumb_in_this_town_except_me.png`](thumb_in_this_town_except_me.png); the `156 MB` `-crf 16` full master lives locally in `out/InThisTownExceptMe.mp4`).
- [`thumb_in_this_town_except_me.png`](thumb_in_this_town_except_me.png) — Final `1080x1920` vertical thumbnail.
- [`source/narration.md`](source/narration.md) — Human, vulnerable 36-beat script (`[01]`..`[36]`) with `# clip 09-mercy wait 2.0` held silence.
- [`source/sets/build_sets.py`](source/sets/build_sets.py) — Asymmetric multi-zone Minecraft sets (`village-day`, `village-night`, `forest-closed`, `forest-open`, `sunrise-street`) — no lazy straight-line towns.
- [`source/anim/build_autokey.py`](source/anim/build_autokey.py) — Complete shot-by-shot acting, facial expressions, mud tint curves, 1st-person POV eyelid climax, behind-golem joyful homecoming, and smooth fade-to-black ending.
- [`source/sound.json`](source/sound.json) — Word-synced SFX, rain storm bed, timed transition into `in_this_town_sad.m4a` at shot `25`, and clean silence during the eye-close hold.

---

## Part 1: What the Owner HATED (Never Repeat These Mistakes)

Every single complaint below came directly from watching early drafts fail on screen:

### 1. Documentary / "Wise Old Man" AI Narration (`0/10`)
- **What failed:** Complex metaphors, stiff formal phrasing, and calm documentary detachment that felt like someone reading an essay instead of *living* inside the character.
- **Owner's fix:** Write like a real person speaking aloud. Short words, raw vulnerability, natural pauses.
  - Bad AI writing: philosophical reflections about acceptance.
  - Real human writing: `"So I closed my eyes."` -> *(2.0s pure silence)* -> `"Nothing happened?"` -> `"This is the first time I felt loved without putting a mask on. I finally belong."`

### 2. "Tell, Don't Show" + Lazy Outline Execution
- **What failed:** Expecting narration to carry visuals while the agent only animated bare bullet points:
  - Narrating `"trapped the zombies"` while showing the baby zombie running away from the golem with zero zombies on screen.
  - Saying `"looked at my reflection in the water"` while just staring down at plain opaque water with no reflection moment.
  - Relying solely on minimal prompt beats instead of inventing rich connective acting, reactions, and details between major plot points.
- **Owner's rule:** If the narrator says someone traps zombies, hits someone, looks into water, or reacts in fear — **the viewer must see that exact action on screen**.

### 3. Static Camera + Characters Staring Sideways (`Looking at Their Left & Right`)
- **What failed:** Planting one lazy camera on one person's face for an entire clip even when the narrator starts talking about someone else, AND failing to turn Person A toward Person B (`look: "partner"`), leaving characters staring sideways at blank air.
- **Owner's rule:** Match cuts/pans to who/what the narration names *right now*, and verify eye contact whenever two characters interact.

### 4. Camera/Motion Mismatch, Stiff Golem Fights & Dull Pig Pens
- **What failed:** Whipping a fast camera past motionless characters (`golem` standing frozen taking hits instead of actively fighting, charging, and gradually cracking; `3` pigs sitting frozen in mud for `~3` seconds while the kid hid behind a well).
- **Owner's rule:** Match camera energy to actor energy. Keep foreground characters visible and kinetic (`bounce`, splash bursts, golem charge/hit/crack stages `low` -> `med` -> cracked).

### 5. Abrupt `"Wait."` Spikes & Inconsistent TTS Tone/Volume
- **What failed:** Starting mid-story clips with `"Wait."` paired with loud punch SFX spikes (`-1.1 dB`), jarring viewers out of emotional flow, PLUS separate TTS clip generations shifting pitch/loudness (`"the iron golem charged"`, `"meanwhile i jumped across"`).
- **Owner's rule:** Ban sudden `"Wait."` scream/blip openers. Normalize active-speech RMS across concatenated TTS clips (`scripts/narration.py`) so every beat sounds like one steady voice. (Current default is the owner-approved cloned Chatterbox voice; Edge TTS is legacy fallback only.)

### 6. Continuity, Physics, Resolution & Camera-Clipping Bugs
Five subtle bugs destroyed immersion until caught one by one:
1. **Fake Continuity:** Writing `"I forgot my helmet at home"` in `[31]` when the baby zombie villager *never wore a helmet* in `01–28` -> rewritten to `"My green skin was wide open in the dark."`
2. **Pre-Mudding Before Impact:** `mudTints` had unresolved `@scooped` strings in `autokey.py`, turning the kid brown in mid-air *before* touching the mud pen -> fixed `_resolve_raw` in `scripts/mcshort/autokey.py` so the kid stays **100% green in mid-air** until splash impact (`@scooped + 2 -> @scooped + 7`).
3. **Accidental 180° Spin:** Using `{"kind": "rise"}` (a skydiving spin act in `acts.ts`) on grounded `golem-cracked` in `1:12–1:15` made the golem awkwardly spin 180° around -> banned `"rise"` on ground actors (`scripts/preflight.py`).
4. **Camera Inside Actors / Walls (`0:06–0:08`, `Shot 03`):** `shots[1]` set `azimuth: 10..-6` in front of `kid` facing East — directly inside the golem's torso (`[-12.5, 1.35, 3.48]`) on `"would give me one too"`, while inspecting only an earlier midpoint frame missed the late-shot collision -> fixed to `-62..-48` (`>= 1.48 m` clear) and inspected full shot start/mid/end frames.
5. **Linear Fake Village Layout:** Building village houses in a flat 1D row instead of realistic asymmetric village clusters with side alleys, central well/square, and open pig pen.

### 7. Killing the Climax with `"Like and Subscribe"` + Music Whiplash
- **What failed:** Dropping the sad music right back into upbeat music too early, then ruining the tender acceptance ending with a bright `"ding"` and `"Like and subscribe..."` CTA.
- **Owner's rule:** Keep `in_this_town_sad.m4a` locked through the rain & mercy climax (`from: "25"`), NEVER slap a bell/CTA over an emotional payoff, let the final sentence land completely, and peacefully fade to black.

---

## Part 2: What the Owner LOVED (Why the Final Cut Works)

1. **Clear Day-1 Hook (`01–04`):** Instant premise & outsider pain — villagers receiving flowers from the Iron Golem while the green zombie baby watches hopefully (`Shot 03`) and gets rejected (`04`).
2. **Organic Disguise Arc (`12–14`):** Seeing pigs bouncing in thick brown mud gives the kid a real idea (`glint` + `excited` expression), staying bright green mid-leap over the open pen gate, then splashing brown mud onto arms and face with blushing relief.
3. **Visual Clues Over Exposition (`19–28`):** Actually fighting, golem charging and wearing progressive cracks (`low` -> `med` -> cracked), visible zombie traps, and rain visibly washing mud away skin patch by patch instead of just telling the viewer mud washed off.
4. **The Unforgettable Climax (`Shot 29`, `f 2703–2887`):**
   - `kid` hides (`hidden: true`) on `@nowhere` as the camera snaps to **true 1st-person POV** (`pos: [38.0, 0.92, 4.42]`), looking down at rain-slick ground before slowly tilting UP to frame the **entire towering cracked Iron Golem** with glowing eyes and red poppy.
   - Custom feathered `eyelids` close naturally (`McShort.tsx`), followed by **`2.0` seconds of dead silence (`wait 2.0`)** before whispering `"Nothing happened?"`.
5. **The Heartwarming Homecoming Ending (`Shots 35–36`):**
   - Happy unmasked green kid riding the golem's shoulder holding the poppy, shot **from behind (`follow_rear`, `azimuth 160 -> 168`)** walking back into golden sunrise town while villagers and baby villagers jump cleanly for joy (`bounce` + `wave`) in the visible left foreground lane (`z = 1.15..1.35`, outside portrait cropping!).
   - Emotional capstone spoken gently with zero interruptions -> voice finishes completely -> smooth **`fadeBlack`** into darkness.

---

## Part 2.5: The Earned-Ending Standard (Minimum Baseline = This Film)

The owner's verdict on this film is the floor for every future story, not just a style note. **Equal or better, never below.**

Why this film's ending works:
1. **Specific idea in one line:** a zombie baby villager among normal kids. His green skin is the visible obstacle.
2. **He chooses to stay:** instead of leaving, he smears pig-farm mud on himself and walks back into town. The disguise proves he wants to belong.
3. **False test-pass, not the reward:** the golem nods and gives him a poppy while disguised — acceptance of the mask, not yet of him.
4. **Costly act that causes the resolution:** when the swarm swarms the golem and cracks him, the mud makes the hero look like a normal kid. He lures the zombies away, jumps his hidden pit, and shuts the trapdoors on them — risking himself for the town that rejected him.
5. **A witness sees it:** the cracked golem follows his tracks and watches him trap the swarm.
6. **Mask-off at maximum vulnerability:** rain washes the mud away; green skin exposed, he closes his eyes expecting to be smashed.
7. **Mercy is now earned:** the golem offers the red flower to the *real* him — the flower planted at the start pays off.
8. **Public payoff has a shown cause:** at sunrise, villagers open doors, see him proudly riding the golem's shoulder, understand, and cheer.
9. **Planted setups pay off:** flower, mud, pit, trapdoors, cracked golem, sunrise.

Why a forced ending fails (see `docs/retention/WHOLESOME-STORY-CRAFT.md` for the full `My Heart Flame Goes Out` autopsy):
- If a character refuses then returns with only a told excuse, the turn happens off-screen — unearned.
- If the town becomes happy overnight with no witness or proof, it reads as *"YAY we sorted it out"*.
- If the hero only suffers/gives/waits instead of making a risky visible choice that causes the ending, the reward feels handed over, not earned.
- If the reward is cost-free and bigger than the act, it breaks believability.

**Before writing `narration.md`, fill the `Earned Ending Ledger` in `projects/<slug>/review.md`** (template in [`WHOLESOME-STORY-CRAFT.md`](../../../../docs/retention/WHOLESOME-STORY-CRAFT.md)). Any weak row = rewrite the idea before TTS, sets, or keys.

---

## Part 3: Agent Checklist to Match This Standard Every Time

1. **Write the human story first:** Read every line in `narration.md` out loud. Zero robotic metaphors, zero `"Wait."` shock openers, zero continuity contradictions (`helmet`, `skin`, props). Pass the Earned Ending Ledger: costly Causal Act, witness/evidence, setup→payoff, every return/change/gift caused on screen, reward proportionate.
2. **Build real geography (`build_sets.py`):** Asymmetric multi-pocket village/forest zones with open sightlines and wide enough paths (`>= 2.6m` clear camera corridors).
3. **Never check just 1 frame per shot:** Check **start, mid, and end frames** of camera moves so late-shot dollies never pass inside actors (`> 1.2m` clearance) or crop heads in 9:16 (`fov = 56..68` portrait headroom awareness).
4. **Verify timed FX keys resolve to ints:** Ensure `@word` / `@word + N` keyframes in `mudTints`, `eyelids`, `fadeBlack` actually evaluate to integers in `direction.json`.
5. **Match audio mood + RMS:** Check `volumedetect` / LUFS telemetry (`~-14.8 LUFS`, peak `<= -2.0 dB`, steady speech loudness across every clip), protect silence drops (`wait 2.0`), and end with earned emotion (`fadeBlack`), not forced CTA spam.
6. **Zero `gate.py` FAILs + full contact-sheet inspection:** Only ship after `ship_check.py`, `typecheck`, `preflight.py`, visual frame inspection, and the Earned Ending Ledger all pass cleanly. Never render a forced happy ending — rewrite the story first.
