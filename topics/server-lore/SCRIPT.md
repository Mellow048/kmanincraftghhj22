# Writing a Server Lore Script (`ServerLoreReference.mp4` 1:1 Cadence)

Every line uses empathetic **plain Grade 3–4 English (`8–13` words/cue, `22–30` cues total, `~65–85s`)**, matching the exact emotional honesty and visual specificity of `ServerLoreReference.mp4`.

---

## Invent a Fresh Concept First (Never Clone References!)

Create a fresh, relatable **weird in-game habit** tied to a **heartbreaking human barrier** solved by a **clever Minecraft-native welcome**:
1. **Weird Habit (0–8s):** What do they do silently at spawn? *(Only crouches / only mines at dawn / only builds with one block / drops bread and runs)* Show it immediately on Frame 0!
2. **Server Misunderstanding (8–22s):** Show other players greeting them (`<Sunny> hi!`), getting silent `crouch` / `?` back, and bullies mocking (`<Kai> so rude` in `chatHud`).
3. **Real Human Reason (22–38s):** Reveal the real limitation (language barrier, mute mic, colorblindness, 12-fps laptop, tiny sibling watching) in simple concrete pixels — ZERO melodrama.
4. **Hurt / Leaving (38–48s):** Player gets mocked -> walks quietly back to their cabin (`Mi casa` / solo chest) crying (`sad` tears!) -> `[Player left the game]`.
5. **Owner Investigates (48–56s):** `Owner` walks down the trail, spots the clue (`!`, `Mi casa` sign or secret chest), realizes the truth, and rallies the server!
6. **Community Rally + Reunion (56–70s):** Whole spawn builds a circle of welcome signs (`Hola Mateo!`) -> Player logs back in -> reads signs with `happy_tears` -> everyone crouches together (`Amigos_` in `chatHud`) -> warm story-tied Subscribe close + `endToast`.

---

## Non-Negotiable Script Rules

- **No poetic narrator AI clichés:** Write like a friend retelling a cool SMP clip (*"Every day, Mateo joined the server and didn't say a word. All he did was crouch like this."*). Never say *"nobody knew why"* repeatedly or *"beneath the digital facade"*.
- **Every chat message, sign, and reaction named in narration MUST appear on screen** in `chatHud`, `signs`, `worldMarks`, or `expr` (`sad`/`happy_tears`) — zero `"believe me bro"` claims!
- **Last cue ends with a warm story-locked Subscribe CTA** pairing cleanly with `endToast` (`Subscribed`).
