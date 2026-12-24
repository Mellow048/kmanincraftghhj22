# Narration & Visual Alignment Standard

> **The script should make the viewer want to know what happens next. The visuals should make the viewer afraid to look away.**

*Mandatory before blocking, animating, or approving any shot. Narration is the MINIMUM floor — never a complete storyboard.*

## 1. Visual Leadership (3 Ways Visuals Stay Ahead)
1. **Temporal Lead:** Begin the physical anticipation/setup *before* the narrator names the event.
2. **Informational Lead:** Show context the words omit (e.g., party decorations, a chained leash, a sleeping crowd, a chest latch, another character's reaction).
3. **Performance Lead:** Execute the complete contextual behavior (stumble → drop → slam → groan → recover), never just a keyword prop or frozen pose.

## 2. Quality Hierarchy (Target Level 3–4 on Every Important Beat)
- **Level 0 — Contradictory:** Says *"tripped"* while standing upright; says *"ducked behind the tree"* while standing exposed in open grass; says *"poured out a whole pile"* while standing idle. (**INSTANT REJECT.**)
- **Level 1 — Keyword Matching:** Spawns an unrelated prop box beside a still actor. (**REJECT.**)
- **Level 2 — Literal Compliance:** Bare verb pose with no anticipation, transition, or consequence.
- **Level 3 — Complete Performance:** Previous state → stimulus → anticipation → intermediate motion → contact → follow-through → persistent result. (**Minimum bar.**)
- **Level 4 — Directed Storytelling:** Visuals lead the narration, use POV / framing to deliver emotion and discovery, and work 100% on mute. (**Target.**)

## 3. Mandatory Action Decomposition (For Every Key Verb)
1. **Previous state** (physical + emotional)
2. **Motivation / stimulus**
3. **Anticipation** (dip, recoil, wind-up, head turn)
4. **Intermediate motion** (no teleporting! e.g. jump arc from `y=5.0` down to `y=0.0`)
5. **Primary action & contact** (hand on bow, chest flying off hands, face hitting dirt)
6. **Secondary performance & environment response** (dust burst, dog hopping, music notes, cake/bunting)
7. **Follow-through, recovery & persistent state** (open chest stays open; dropped items stay on ground; scared character doesn't snap instantly cheerful)

## 4. Hard Bans
- **NEVER** teleport between shots without an explicit motivated cut/time jump (`"hopped back down"` = animated arc down, NOT teleporting to ground!).
- **NEVER** substitute a final pose or matching animation name without inspecting the actual rendered pixels.
- **NEVER** use a lazy wide shot when the narrator explicitly lists 3 things (*"the chain, the hungry dog, and the crowd ignoring it"* -> 3 crisp POV/close cuts!).
- **NEVER** fake a prop with a plain brown cube or unwrapped UV sheet when the real Minecraft model exists (`Chest.tsx`!).
- **NEVER** claim a character is *"hiding"* or *"ducking"* when their full upright body stands clearly in the open from the seeker's side.

## 5. Scene Approval Test
- Can a viewer understand this beat **on mute**?
- Does the character physically do the exact verb spoken right on the word?
- Did I preserve the previous scene's prop, position, and emotional state?
- If any answer is NO — fix the scene before rendering.
