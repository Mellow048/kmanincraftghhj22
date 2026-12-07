# Wholesome Story Craft — Owner Directing & Story Standard

> **Created from direct owner storytelling feedback (`2026-12-07`):** Never write sterile documentaries, repetitive filler hooks, or hollow mean endings. Every story — especially `in-this-town` — should be **touching, wholesome, emotionally earned, and resolve with a genuinely good ending.**

---

## 1. The 6-Beat Owner Story Architecture

### Beat 1 (`0–2s`): Natural Curiosity Hook (No Filler Spam)
- Open immediately with an intriguing human truth in normal, conversational words:
  - **GOOD:** *"In this town, I was hated by others."*
  - **BAD:** *"Nobody knows why nobody knows why nobody liked me..."* — never repeat buzzwords (`nobody`, `secret`, `weird`) to stall! Speak naturally.

### Beat 2 (`2–14s`): Visual Contrast & Silent Rejection
- Immediately **show** the gulf between everyone else and our protagonist across movement in the world:
  - Example: Iron Golem walking down a curving village lane handing red poppies to village children.
  - Hero walks up hoping for one -> Golem pauses and looks carefully at the hero -> hero looks down intimidated -> Golem skips straight past and hands the poppy to the kid beside him.
- Viewers understand the conflict with the sound off before `0:14`.

### Beat 3 (`14–48s`): Relatable Struggle, Disguise & False-Hope Acceptance
- Let the outcast actively **try** across real, distinct locations instead of standing around complaining:
  - Copying kids, helping grownups, seeing **actual water reflection** (`raw.waterReflections`) contrasting faces (`smooth villager` vs `mossy green zombie`).
  - Keep any exclusion struggle rooted **100% cleanly in Minecraft mob lore** (zombie skin -> smearing **pig farm mud** -> **actually walking back into town and getting accepted & handed a flower by the Golem!** Never skip straight from putting on mud -> fighting!).

### Beat 4 (`48–82s`): Real Combat Battle, Selfless Trap & Sad Music Flow
- Protectors MUST **physically fight (`golemSmash`) and crack progressively (`low -> med -> high`)** against an overwhelming zombie horde before falling — never stand still like a punching bag!
- **Actually SHOW the hero luring & trapping enemies** (running toward the forest hollow, zombies dropping down into the open dug pit, slamming `oak_trapdoor` shut on camera) — NEVER skip the trap and narrate it afterward!
- **Cue `assets/music/in_this_town_sad.m4a` (`"loop": false`) as the injured Golem rises / follows**, and let that heartfelt music carry cleanly through the tearful forgiveness & warm sunrise reunion instead of snapping back to upbeat bouncy music mid-emotion!

### Beat 5 (`82–104s`): Vulnerable Rain Reveal & Real Silent Pause (`# clip ... wait 1.3`)
- Cold rain washes mud off (`StormSpec`), no helmet left -> hero looks down & closes eyes -> **REAL silent hold (`# clip ... wait 1.3`)** -> *"Nothing happened?"* -> opens eyes to see the Golem gently offering a red flower -> **`happy_tears`**.
- **Speak like a real kid/person**, never wise-old-man poetry ([`HOW-TO-WRITE-A-SCRIPT.md`](HOW-TO-WRITE-A-SCRIPT.md)).

### Beat 6 (`104s+`): Sunrise Reward & Community Warmth
- Golden sunrise across organic curved cottages (`Doors` opening as villagers step outside staring down the street) -> Iron Golem walking home carrying our smiling protagonist proudly on its shoulder with his poppy. End cleanly on Subscribe.

---

## 2. Story Check Before Writing Code

Ask yourself 5 questions before writing `narration.md`:
1. Does a viewer care about this protagonist inside `10s`, even on mute?
2. Did I build an **organic curved village** with houses on both sides and distinct hubs (NOT a flat straight ruler-line)?
3. Did I avoid skipping ANY middle payoff (test acceptance, real combat, real pit falling, actual water reflection)?
4. Are there genuine silent breath pauses (`wait`) before emotional drops, written in natural kid-simple English?
5. Does the ending leave the viewer smiling or misty-eyed without snapping awkwardly out of sad music?
