# Storytelling Map — Visual Storytelling & Directing Lookup Guide

> **DO NOT brute-force read all 1,407 lines of [STORYTELLING.md](STORYTELLING.md) upfront.** Pair **[Universal Story Director MAP](../story-director/UNIVERSAL_STORY_DIRECTOR_MAP.md)** (`story-craft`, `hook-craft`, `script-writing`, `human-writing`, `storyboarding`) + **[WHOLESOME-STORY-CRAFT.md](WHOLESOME-STORY-CRAFT.md)** BEFORE writing `narration.md`, building sets, or staging shots, then jump ONLY to the cited line range in [STORYTELLING.md](STORYTELLING.md) for the exact problem or emotional beat you are directing.

---

## 1. Six Unbreakable Storytelling Laws (Never Strip, Never Skip)

1. **Show, Don't Tell (Narration-Visual Lockstep):**
   - Whatever the narrator says MUST happen visibly ON SCREEN on or before its words. If the narrator says *"the farmer grew wheat, the cleric brewed potions"*, cut/pan to the **farmer in wheat crops** and the **cleric with brewing stand & potions** — NEVER stare at an unrelated golem!
   - Never stand a character still talking like a bedtime audiobook (`Failure 1: Bedtime Story`, `Failure 2: Talking Statue`). If they try to get attention, show them walking up, waving, reaching, and **visibly being ignored or rejected**.
   - **Pass the Muted Video Test:** With sound muted, a stranger must still understand who wants what, who reacts, what fails, and how it turns.
2. **Ban Reusing the Same Scene Over & Over (`SCENE_REUSE` — "2–3 Max, Depends on the Scene"):**
   - Towns, villages, and SMP worlds are **large**. NEVER trap `35s+` or an entire film in one `6x6m` plaza corner!
   - Returning to a motif/room `2–3` times max is fine *when the story beat motivates it* (always depends on the scene), NEVER `8–15` shots camped on the same backdrop. Build distinct neighborhoods/rooms and **walk/travel** characters through them.
3. **Zero Popping / Enabling & Disabling Characters ON CAMERA (`CAST_POP`):**
   - Keep characters physically persistent inside any continuous area. Never teleport actors by `2m+`, snap extras in/out between blended shots, or disable/re-enable visible cast mid-scene.
4. **Only Players Crouch (`mob == "player"`):**
   - **NEVER use `"crouch"` or `"crouchRun"` on Iron Golems, Villagers, Zombie Villagers, Pillagers, or non-player mobs!** Player Shift-sneak torso tilting looks broken and weird on blocky/robed mob rigs. Use `reach(target=...)`, `headDrop`, `nod`, or `present` instead; keep `crouch` strictly for `"player"` actors.
5. **Score Deepening / Sad Beats Honestly (`in_this_town_sad.m4a`):**
   - Whenever an `in-this-town` short hits a deepening, heartbreaking, rejection, reveal, or tender forgiveness turn, switch `sound.json` music sections to **`assets/music/in_this_town_sad.m4a` (`"loop": false`)** instead of keeping upbeat adventure music looping through sadness.
6. **Cause & Effect + Dynamic Emotion (`Action -> Reaction -> Consequence`):**
   - Emotions must show physically through body posture, hesitation, eye focus (`"it depends on the scene"`), environment lighting/weather, and aftermath — not merely being named by the narrator.

---

7. **Reference Structure & Vanilla Faces (`2026-12-17`):** Match the current topic reference shape (see `topics/in-this-town/WHY-IT-WORKED.md`; `topics/server-lore/SCRIPT.md`): rule/goal on Frame 0, physical scale/action, repeated escalation with variation, quiet dead-end, earned reversal/payoff, one final CTA. Never paint cartoon expression overlays on Minecraft faces — act with body, camera, props, particles and light.

## 2. Beat & Failure Lookup Index ([STORYTELLING.md](STORYTELLING.md))

| What you are scripting / fixing | Jump ONLY to these exact lines in [STORYTELLING.md](STORYTELLING.md) |
|---|---|
| **Show, Don't Tell (`Fear / Sadness / Happiness` examples)** | [§2 Show, Don't Tell](STORYTELLING.md#L45-L141) |
| **Character Arc, Want / Fear / Obstacle & Physical Body Language** | [§3–4 Character & Physical Emotion](STORYTELLING.md#L144-L316) |
| **Scene Purpose & `Action -> Reaction -> Consequence`** | [§5–6 Purpose & Consequence](STORYTELLING.md#L319-L412) |
| **Showing Relationships (Parent/Child, Friends, Enemies, Rejection)** | [§7 Emotional Connection](STORYTELLING.md#L415-L451) |
| **Environment, Weather, Lighting & Returning Visual Motifs** | [§8 Visual Environment](STORYTELLING.md#L454-L506) |
| **Killing Redundant Narration, Using Silence & Pacing Contrast** | [§9–10 Narration & Pacing](STORYTELLING.md#L509-L650) |
| **7-Phase Story Structure (`Hook -> Disruption -> Climax -> Final Image`)** | [§11 Story Structure](STORYTELLING.md#L653-L777) |
| **Visual Beat Sheet Template (Before Writing Code)** | [§12 Storyboard Template](STORYTELLING.md#L780-L837) |
| **Directing Loss, Reunion, Betrayal, Achievement, Fear, Sacrifice** | [§13 Emotional Scenes](STORYTELLING.md#L840-L887) |
| **Making Group/Interaction Scenes Alive + 3-Layer Sound + Continuity** | [§14–17 Interaction, Audio, Continuity](STORYTELLING.md#L890-L1063) |
| **Diagnosing Bad Drafts (Bedtime Story, Talking Statue, Fake Cinematic, etc.)** | [§18 Banned Failures](STORYTELLING.md#L1066-L1146) |
| **Converting Script to Visual Action + 3 Tests + 9/10 Scorecard** | [§19–23 Repair, 3 Tests & Law](STORYTELLING.md#L1149-L1407) |
