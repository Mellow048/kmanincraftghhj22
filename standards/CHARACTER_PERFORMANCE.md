# Character Performance Standard

*Use the full range of our engine's character acts — unique expressive motion beats generic walking/standing every time.*

## 1. Real Physical Acts Available (`src/minecraft/mobs/acts.ts`)
- **Full-body movement & stealth:**
  - `duck`: deep grounded stealth squat (`squat(1.02)` with feet planted on `y=0`, hunched torso, tucked head, **no yellow glow**).
  - `crouch` / `crouchRun`: allowed on **all humanoid rigs** (`player`, `skeleton`, `zombie`, `villager`, `pillager`, `vindicator`, `enderman`) — never banned on skeletons!
  - `trip`: forward stumble → **slams flat face-down** (`pitch: +1.38 rad`), arms flung forward releasing held object → groan/bounce → push back up!
  - `fallBack`: blast/knockback backward onto seat with overshoot & dazed wobble (humanoid).
  - `sit` / `kneel` / `backWalk` / `climb` / `scramble` / `hang` / `balance`.
  - `bed`: **real horizontal lying flat asleep** with soft breathing chest rise — use for sleeping villagers/players!
- **Interaction & emotion:**
  - `reach`, `point`, `present`, `throw`, `pickup`/`handoff` actions, `patChest`, `lookHands`, `lookUp`, `headDrop`, `headShake`, `doubleTake`, `shrug`, `wipeBrow`, `idea`, `bounce`, `armsUp`, `wave`, `pump`, `shuffle`, `sniff`, `talk`, `expr` (`neutral`/`happy`/`sad`/`angry`/`shock`/`worried`/`excited`).
- **Danger trap — DO NOT USE `peek` for stealth hiding!** `peek` in `src/minecraft/mobs/itw2.ts` turns the entire mob **solid glowing yellow (`#ffd35a`)** (meant for seeing through walls). Use `duck`, `crouch`, `doubleTake`, or physical body translation around cover instead.

## 2. Prop & Model Fidelity
- **Carried / Dropped / Tilted Chests:** Use **real animated `raw.chests`** (`ChestSpec`: `pos`, `rot`, `open`, `scale`) — never `chest_carry_slide` (exploded UV sheet!) and never a plain brown block!
- **Same Object Continuity:** A wooden chest opened in the cave MUST be the exact same wooden chest carried, dropped, stared at, and tilted to pour bones.
- **Model Integrity:** Always inspect mobs on smoke sheets for floating parts (e.g., wolf ears bug fixed in `src/minecraft/mobs/models.ts` — verify both ears sit flush on the skull!).
- **Eating / Table / Bowl Scenes:** Use solid Minecraft blocks/items (`cauldron`/`bowl`/wood slab table/bread/bone/cake) positioned within hand/mouth contact distance, with nodding/chewing (`nod`/`bounce`) and seated posture (`sit`).

## 3. Crowd & Environment Life
- Parties MUST look like parties: inlaid colorful wool dance floor, overhead wool bunting garlands, hanging lanterns, feast table with real `cake`, confetti `bursts`, `♪/♫` `worldMarks`, varied facing directions across the plaza, and synchronized `bounce`/`wave`/`armsUp`/`pump`/`shuffle` dancing — never 4 people staring silently at a campfire!
- Background characters keep persistent states: startled crowds turn/freeze; sleeping crowds stay flat (`bed`).

## 4. Physical Mechanics & Continuity
- Never launch a character into the sky combining `walk_path` + `fallBack` vertically.
- Never teleport a character from a perch (`y=5.0`) to ground (`y=0.0`) — animate a smooth ballistic jump arc (`keys` every ~4 frames) + landing squash/dip!
- When *"pouring out a whole pile"*, physically tilt the real `Chest` (`rot` pitch `~70°–105°`) and spawn a shower of staggered tossing `items` (7–10 bones) landing in a clear pile around the target!
