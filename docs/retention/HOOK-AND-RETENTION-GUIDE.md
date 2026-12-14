# Hook & Retention Blueprint (`HOOK-AND-RETENTION-GUIDE.md`)

> **Use across ALL 4 channels (`in-this-town`, `explainer`, `server-lore`, `story-time`).** Even `30–40 AA` models hit high watch-through when every shot follows these concrete mechanics instead of slow documentaries or AI narration fluff.

---

## 1. The First `0–3s` Hook (`Shot 01` Must Land Immediately!)

- **Throw the weird conflict or irony in Shot 01 — NEVER clear your throat.**
  - **Ban:** *"Welcome back"*, *"Have you ever wondered"*, *"Meet Paul"*, *"In today's video"*, *"Throughout history"*, *"Nobody knew why nobody liked..."*
  - **Use:**
    - **`in-this-town`:** *"In this town, even my shadow wasn't allowed outside."* (Show vampire kid peeking into glaring `sunDisc`, immediately pulling burned leg back!)
    - **`explainer`:** *"Why did one loaf of bread jump from 10 emeralds to 20 overnight?"* (Show `BREAD 10 -> 20` sign + shocked Paul!)
    - **`server-lore`:** *"Every single day, Mateo joined spawn and never said a word — he just crouched like this."* (`chatHud` + live crouch bobs!)
    - **`story-time`:** *"Before giving away an entire private island, Jimmy spent years making 20-view Minecraft videos nobody clicked."* (Fast alternate: `card` photo + kid grinding `DeskComputer`!)
- **Hook Length Rule:** Keep Shot 01 **`<= 16 words` and `<= 3.5s`** (or split with `sub_shots`), with physical animation or interactive HUD already moving at Frame 0!

---

## 2. Eliminating Mid-Video Retention Drops

1. **Zero Static Camera Holds Past `3.8s`:**
   - Every spoken beat `> 3.8s` **MUST** include `sub_shots=[...]` (minimum 2 framing angles) OR a mid-shot `media` overlay (`from > 0`) OR split into 2 short lines in `narration.md`.
2. **Never Repeat the Same Angle 3 Times in a Row:**
   - Alternate cleanly: `three_quarter` -> `over_shoulder` -> `two_shot` / `reaction_closeup` -> `wide` / `high_angle` / `follow_rear`.
   - Use `prefabs` (`villagers_dance_joy`, `crowd_gasp_and_scatter`, `chest_open_jump`, `golem_defend_and_heal`) instead of coding stiff single-pose shots.
3. **Strict Show-Don't-Tell Lock (Zero "Trust Me Bro" Lines):**
   - If the narrator says **door**, animate `doors` (`door_open_peek`).
   - If the narrator says **chest**, animate `chests` (`chest_open_jump`).
   - If the narrator says **carried / slid / threw**, animate `items` (`slide_item_across`) or `heldBy` — never leave plates glued motionless!
   - If the narrator says **sunlight burned / rain started / sad / happy**, trigger `sunDisc` + `hurtFlash` / `storm` / `expr` + body act (`sad` / `happy_tears` / `headDrop` / `panicJump`).
4. **Never Ruin Emotional Peaks With Early Subscribe Prompts:**
   - Save *"Subscribe"* / `endToast` ONLY for the **final 1–2 shots** AFTER the emotional resolution lands and a real silent pause (`# clip ... wait 1.3`) has breathed!
   - When switching to sad music (`assets/music/in_this_town_sad.m4a` or `up_sad.m4a`, `"loop": false`), **let it carry through the forgiveness/ending** rather than jerking back to upbeat bouncy tracks.

---

## 3. Channel Speed Checklist

- **`in-this-town`:** Organic curved multi-zone neighborhood (`build_organic_village`), real interiors (`build_house_interior`), real cavern tiers (`build_cavern_village`), natural kid-simple narration (`WHOlESOME-STORY-CRAFT.md`), vanilla lore accuracy (`MINECRAFT-LORE-TRUTHS.md`).
- **`explainer`:** Daylight `explainer-clean`, visual numbers on EVERY claim (`worldMarks`, `signs`, `texts`), exact Shot 01 == Last Shot loop match!
- **`server-lore`:** Crisp `server-shaders`, live `chatHud` + `tag`, reaction closeups inside `2.2m`, genuine `sad` -> `happy_tears`, warm group reunion + `endToast`.
- **`story-time` (`16:9`):** Never lecture over static B-roll! Cycle **Voxel Desk/Reenactment -> Card/Split Proof -> <=6s Fair-Use Muted Clip -> Scale Visual**. Keep custom screens neutral or era-authentic (`desk_computer_play`).
