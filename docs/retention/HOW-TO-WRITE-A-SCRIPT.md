# How to Write a Script — Learned from Every 20k–50k Viral Reference

> **Mandatory before touching `narration.md`:** Pair this quick-reference with **[Universal Story Director MAP](../story-director/UNIVERSAL_STORY_DIRECTOR_MAP.md)** (`story-craft`, `hook-craft`, `script-writing`, `human-writing`, `storyboarding`) and the canonical story/idea standard **[WHOLESOME-STORY-CRAFT.md](WHOLESOME-STORY-CRAFT.md)** (reference floor: every idea equal-or-better than *Everyone Gets a Flower Except Me*; fill the `Earned Ending Ledger` in `review.md` before TTS; no forced "YAY we sorted it out" endings, unexplained returns, or unearned town-wide joy)! Distilled directly from our viral reference transcripts (*Monster Village Part 1*, *Never Walk Alone After Dark*, *The Player Who Logged On at 3 AM*, *The Player Who Never Heard a Creeper*, *Mateo*, *Inflation*), [`WHOLESOME-STORY-CRAFT.md`](WHOLESOME-STORY-CRAFT.md), and direct owner script rewrites (`2026-12-07`, `2026-12-16`).

---


## 0. Current Reference Floor (2026-12-17 — study before writing)
- **in-this-town:** `topics/in-this-town/WHY-IT-WORKED.md` (ladder-giant study): weird rule + personal stake in first 4s, physical scale, wound→mirror, ticking clock + silence, hero acts through space, re-framing discovery, hard choice/earned ending.
- **server-lore:** `topics/server-lore/SCRIPT.md` + `REFERENCE-SCRIPTS.md`: third-person hook (forbidden action + emotional goal), one rule + failure montage, ritual calls/messages, unbreakable dead-end quiet, parent/other reversal, warm physical payoff, one story-locked CTA.
- **Non-negotiable:** every clause names something on screen AT/BEFORE `@word`; no standing-still lore dumps; no copied premise/twist/names; plain Grade 3–5 voice; emotion is acted with bodies/camera/props/light because faces stay vanilla skins (no cartoon overlays).

## 1. Talk Like a Normal Kid/Friend — Zero "Wise Old Man" AI Slop

Never sound like an essay, a documentary narrator, or a fantasy poet. If a 10-year-old telling the story to a friend wouldn't say those words out loud, **delete them**.

| ❌ AI / Wise-Old-Man Slop | ✅ Real Human Storyteller Voice |
|---|---|
| *"No mud coat left. No helmet. Just a monster crouching on wet dirt, shutting his eyes waiting for one final hit."* | *"Then it started raining. The mud washed right off my face, and I forgot my helmet at home. I closed my eyes..."* *(1.3s pause)* *"Nothing happened? I opened my eyes, and the golem was handing me a flower."* |
| *"Through cracked stone eyes, the injured golem gazed into the obsidian darkness."* | *"The golem was hurt, and he saw me from far away."* |
| *"Nobody knew why nobody liked him. Nobody knew why nobody..."* | *"In this town, I was hated by others."* |
| *"Basking in the golden rays of a forgiving dawn..."* | *"The next morning, the villagers opened their doors and saw us walking down the street."* |

---

## 2. Give Sad & Heartfelt Moments Real Silence (`# clip ... wait 1.3`)

Never rush through heartbreak, anticipation, or forgiveness with non-stop `0.10s` speech gaps! When `scripts/narration.py` runs, every `# clip <name>` normally cuts tightly. To make viewers **swallow the emotion**, add `wait <seconds>` on a `# clip` header right before the reveal line:

```narration
# clip 09-rain
[29] Then it started raining, and all the mud washed right off my face.
[30] I forgot my helmet, so I had nowhere to hide.
[31] I closed my eyes.
# clip 10-mercy wait 1.3
[32] Nothing happened?
[33] I opened my eyes, and the golem was handing me a red flower.
```

`wait 1.3` injects a genuine **`1.30s` silent breath** while the camera holds close on the character squeezing their eyes shut before whispering *"Nothing happened?"*. Use fast `0.08–0.12s` clips for comedy, setup, and action chases — and deliberate `0.8–1.4s` pauses when tears, shock, or mercy hit!

---

## 3. Rhythm Learned from the Transcribed Hits

1. **First 2 Seconds (`Hook`):** Drop straight into an impossible rule or human sting in plain English (*"In this town, nobody ever walks alone after dark."* / *"In this town, I was hated by others."*). No throat-clearing, no `"Let me tell you"`.
2. **Every Clause Names a Real Camera Subject:** Look at *Never Walk Alone After Dark*:
   - `"Kids call me Chicken Lems and cluck when I walk by."` -> Kids clucking/pointing + Chicken Nugget beside him.
   - `"The baker walks home holding hands with a scarecrow. It doesn't count. We're on our ninth baker."` -> Concrete comedy image + fast cut payoff.
   Never write empty mood sentences (*"I felt hopeless in a dark world"*) with no visible action!
3. **Never Skip Middle Bridges (`No Teleport Plots`):**
   - If the hero puts on a disguise -> **SHOW him hesitating, putting it on, checking his reflection, AND testing it on a villager & getting accepted!** Jumping straight from *"mud"* -> *"suddenly fighting zombies"* skips the entire emotional payoff of the disguise working!
   - If a protector fights -> **SHOW the protector throwing punches (`golemSmash`) and taking progressive damage/cracks** before going down — never stand him motionless like a wooden post!
   - If the kid traps enemies -> **ACTUALLY SHOW** him running, zombies falling into an open pit, and him slamming the trapdoors shut on camera — NEVER skip straight to already-buried zombies and try to explain it in voiceover!
4. **Match Camera Cuts to Every Beat (`shots: [...]`):** Never park one lazy wide/orbiting camera on someone's face for 5 seconds while the narrator describes zombies, pits, or villagers! Use tight `1.0–2.2s` cuts (`shots: [...]` or crisp shots per clause) so every spoken beat has its own fresh visual action.
5. **Organic World Architecture (No Straight-Line Ruler Villages!):** Never build every house in one flat horizontal strip along `z = -3`! Real Minecraft villages have **curving/forking dirt-and-cobble paths**, staggered cottages on BOTH sides and angles, a central **well crossroads**, elevated hillside farms, flower meadows, fenced animal pens tucked off a bend, and woodland hollows — and use **`waterReflections`** whenever someone looks at their reflection in water!
6. **Music Continuity Through the Ending:** If `in_this_town_sad.m4a` cues on the emotional rescue/reveal, do **NOT** jarringly snap back to bouncy town music right in the middle of quiet tears or forgiving sunrise — let the heartfelt track carry or resolve gently through the tender reunion!
7. **TTS Consistency — Zero `"Wait."` Spikes, No Exclamation Shouts (`!`), No Mid-Flight Tint/Prop Lies:**
   - **NEVER start `# clip` lines with abrupt `"Wait."`** or spam exclamation marks `!` — TTS spikes volume (`-1.1 dB`) and shifts vocal timbre mid-video (`narration.py` enforces per-clip RMS leveling, `preflight.py` warns on `"Wait."`). Bridge naturally (*"Looking at my coat..."*, *"Down behind the barn..."*). **Default voice is the cloned Chatterbox TTS** (`assets/voice/clone-this-ref.mp3`, clone engine 1.15x, ~0.04s internal pauses, 0.2s sentence pause, exag 0.35); never choose Edge TTS for new films. Render/TTS only on GitHub Actions.
   - **Prop/Costume Continuity:** NEVER write *"I forgot my helmet at home"* if the character wasn't wearing a helmet earlier! Match words 100% to visible assets/poses.
   - **True Disguise Timing (`mudTints`):** Hold `[0, 0.0]` through `["@splash-2", 0.0]` before tinting on contact — NEVER interpolate `0.0 -> 0.35` before jumping into the mud!
   - **Ground Get-Ups (`rise` Ban):** NEVER use `"rise"` act on grounded actors (`rise` is a skydiving spin act `0.5 turns/sec` that rotates golems 180° backwards!). Use smooth `keys` `tilt` recovery instead.
   - **Heartfelt Endings & True POV Eyelids:** Never cut off an emotional confession with noisy *"like and subscribe"* begging! Let TTS finish over celebratory visual payoff (e.g., behind-hero homecoming while villagers/kids jump with joy) and fade gently via `fadeBlack`; use `eyelids` + `2.0s` silence on POV closing-eye cliffhangers!
