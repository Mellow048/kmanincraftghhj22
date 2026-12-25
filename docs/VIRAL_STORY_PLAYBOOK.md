# Viral Minecraft Story Playbook — Weak-Model-Proof Blueprint

> **Goal:** Make every short **instantly readable on mute**, **genuinely funny/clever using real Minecraft rules**, and **logically continuous** (zero teleports, zero fake effects, zero mystery actions).
> Use alongside [`REFERENCE_BASELINE_CARD.md`](REFERENCE_BASELINE_CARD.md) (never copy any plot; copy the *structure*!).

## 1. The Winning 7-Beat Viral Structure (Why 25k–1.1M View Shorts Work)
1. **Beat 1 — Clear Physical Action Hook (`0–5s`):**
   - Show the hero *physically doing the weird thing* right on screen (e.g., **digging dirt blocks with a shovel + pouring water buckets** around a house) — NOT talking about it abstractly!
   - Viewer asks immediately: *"Wait... why is he doing that?"*
2. **Beat 2 — One Real Minecraft-Logic Running Gag:**
   - Pick ONE real, recognizable Minecraft mechanic everyone instantly loves and smiles at:
     - Iron Golems are **blind to Creepers** (literally sleeping / ignoring Creepers walking right past them, and Creepers don't blow up golems either!).
     - Water **cancels Creeper explosion block damage** (blocks stay untouched!).
     - Cats scare Creepers; pumpkins block Enderman aggro; beds explode in the Nether; snowballs hurt Blazes.
   - **Plant this gag early** (e.g., Shot 05: Creeper sneaks past the snoring Golem!) **and pay it off at the end** (Shot 28: Golem STILL snoring!).
3. **Beat 3 — Escalating Misunderstanding (Humor!):**
   - Something small goes wrong (e.g., a neighbor's house gets blown up!).
   - Villagers **draw the wrong funny conclusion** (suspicious of the hero's intact house → *"he must just be crazy fast at rebuilding!"*).
4. **Beat 4 — Bigger Multi-Threat Climax:**
   - Don't stop at 1 lone threat! Escalate to **multiple threats** (e.g., a **pack of creepers** creeping past the **sleeping Golem** and **blowing up houses 1 by 1** with real `make_boom(..., cells=[...])` flying debris + switching to a visibly damaged ruins set!).
   - Villagers panic and **run straight to the hero's house** → reveal! It's completely intact, ringed by a glowing moat!
5. **Beat 5 — Brave Fake-Out + Realistic Eyelids Blink:**
   - Hero walks out the door holding the **real prop** (`shield`!).
   - Threat hits point-blank: **HISS → swell + flash WHITE → `BOOM!`** (via `make_boom(...)`!).
   - **Realistic closed-eyes squint → blink open (`raw.eyelids`):** Villagers think the hero is dead → eyes blink open → **hero is alive, zero blocks scratched!**
6. **Beat 6 — Comedic Double-Tap + Simple Mechanic Explain:**
   - A **2nd Creeper** charges in and blows up → **STILL nothing happens!**
   - Hero points down and gives the 1-sentence plain-English Minecraft truth (*"Water stops creeper explosions from breaking blocks!"*).
7. **Beat 7 — Role-Reversal Dawn Punchline + Seamless Visual Loop:**
   - Next morning: **every mocking villager is now copying the hero** (digging moats around their own houses!) while **the Iron Golem is STILL asleep** (`ZZZ`!).
   - Last shot returns visually to **Shot `01`'s exact `set`, camera framing, hero position, and held item** so `"and that's how..."` loops seamlessly into frame `0`!

## 2. Common-Sense Continuity Laws (Zero Confusion!)
- **NO same-set teleport resets:** Even with `cut=True`, if consecutive shots stay on the **same `set`** without a time jump, a chasing mob CANNOT snap backward `>2.5m` (`SAME_SET_CONTINUITY_RESET` fails `--strict`!).
- **NO Jesus-walking on water:** Keep dry scenes on solid stone. Whenever mobs swim/step into a moat, **show the entry splash** and lower them to `y=-0.55` with `wading=True` (`WATER_WALKING_ACTOR`).
- **Destruction MUST persist:** After blowing up a house with `make_boom(..., cells=[...])`, the next shot on that street must use a **damaged/ruins set variant** so blown-up houses stay blown up!
- **Show every spoken prop & verb literally:**
  - *Digging?* Hold `iron_shovel` + dirt `bursts` (or `waves`).
  - *Shield?* Hold `shield` (3D vanilla wooden+iron shield).
  - *Sleeping?* Resting pose (`headDrop`/`lying`/`sit`) + `"ZZZ"` `worldMarks`.
  - *Squint / closed eyes / open eyes?* Key `raw.eyelids` (`[[0, 0], [10, 0.96], [28, 0.96], [48, 0.0]]` — renders soft feathered lids closing & blinking open!).
  - *Hiss / swell / boom?* Use `make_boom(...)` (`raw.booms`) — NEVER `bounce` + confetti!
