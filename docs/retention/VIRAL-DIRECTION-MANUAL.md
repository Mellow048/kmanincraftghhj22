# Story Craft, Retention Questions & 3D Direction Manual (Optional)

> **Optional craft reference.** [`AGENTS.md`](../../AGENTS.md) is the canonical repository guide; [`CAMERA-CHOREOGRAPHY.md`](CAMERA-CHOREOGRAPHY.md), the selected topic's `README.md`, and `mcq.py gate` provide current production constraints. Open this page only for relevant story or staging prompts.

This manual offers editorial heuristics for hooks, visual clarity, payoffs, and 3D staging. It does **not** distinguish 1k-view videos from 20k-view videos or explain recommendation outcomes. See [`WHY-THE-3-HITS-BLEW-UP.md`](WHY-THE-3-HITS-BLEW-UP.md) and [`topics/in-this-town/reference/`](../../topics/in-this-town/reference/README.md) for the measured reference set and its limitations. Older numeric cut targets here are optional experiments: the three archived hits measured median shots of 2.03–2.55 seconds, so `1.4–1.8s` is not a description of all three or a proven retention requirement.

Readable action, motivated camera movement, and concrete visual evidence are useful craft goals. A metric or a static frame alone does not establish why a particular viewer stayed or swiped.

---

## Part 1: Hook, Development & Payoff Prompts

### 1. A hook-readability test (0:00–0:03 / Frame 15)

Treat first-second emphasis as a creative heuristic, not a measured decision window: this repository does not contain comparable viewer data that establishes an exact swipe-decision time. Avoid spending the opening on empty establishing scenery, distant specks (`dist > 10m`), or slow throat-clearing when they do not serve the premise.

- **Spoken opening:** Give the viewer a concrete fact, contradiction, question, or action that belongs to this story. For *In This Town*, the topic's own first-line rules still apply. For an explainer, show the problem being explained rather than promising an answer in the abstract.
- **Frame-1 proof (phone legibility, not a fixed luma threshold):** Make the subject and action legible in the phone crop, with contrast suited to the intended atmosphere. The archived hits' opening luma values are descriptive, not proof of a universal `lum >= 95` gate. A subject occupying roughly **45%–80% of phone height** (`dist: 2.5m–6.5m`) and purposeful motion can be useful framing prompts; follow the topic's picture gate and allow deliberate story exceptions.
- **Prove the premise in the set:** If the line says “the rich live up there,” show an unmistakable home or status difference; if it says a character stole food, show the food and the action. Avoid relying on a bare wall or generic walk when the scene's essential claim is not visible.

### 2. Keep developing the story (0:03 → climax)

A useful editorial question is whether the middle keeps changing what the viewer knows or sees. The interval below is a pacing prompt, not a measured retention threshold.

- **Consider a new situation or visual development roughly every 7–9 seconds.** Follow the story and topic rules; do not create arbitrary locations just to hit a count. A town square → jetty → cottage → cliff path can make sense when the action travels; so can staying in one room when its meaning keeps changing.
- **Optional open-loop pattern:** Answer one question while planting a more specific next question. It is one way to sustain cause and effect, not a mandatory beat order.
- **Visual-verbal lockstep (Anti-Mismatch Rule):** Show the important action, object, and consequence **at shot start or on/before the words that name them** — never reveal the brewing stand, smoking arm, or villain *after* the narrator already said its name. Split a line into sub-shots when a list would otherwise be hard to read; do not force a cut for every noun if the continuous image communicates the beat better.
- **Cut on story beats; use holds deliberately.** The three archived hits measured median detected shots of **2.03s–2.55s** and longest sampled stills of **0.3s–0.7s**. Those are observations, not required targets. Older `1.4s–1.8s` pacing can be tested where it suits a script, but do not force cuts or remove a purposeful hold to meet it. Keep the voice clear and follow the selected topic's timing and sound rules.

### 3. Payoff and loop options (often the final 15–20 seconds)

A payoff can gain force when it changes how an earlier image reads, and it should be shown clearly when the story allows. This is one useful structure, not a requirement for every genre.

- **Optional pattern: plant physical clues early, then give them new meaning.** The Enderman film revisits the mother's gaze, pink knee bands, carried blocks, and photographs; the Mountain and Fox examples in their own records use different clue systems. Choose only the number and kind the story can actually pay off.
- **Let a key reveal breathe when the moment needs it.** A short reduction in narration or sound can make an image easier to read; the duration depends on the scene and the voice track.
- **Show the changed state before the last line.** Put the payoff image or transformed prop on screen before the CTA. Follow the selected topic's ending rules; do not paste a generic subscribe banner over the climax. An explainer may loop to its opening if that is clear and accurate, but a loop is not mandatory for every story.

---

## Part 2: 3D Camera & Staging Checks

The checks below are practical staging guidance. The code-level contract, topic README, and picture gate take precedence when they specify a different requirement.

### Check 1 — Keep props and cameras outside solid geometry

Check every `<Hut />`, `<Mansion />`, and `<Vox />` volume before choosing coordinates:

- `<Hut at={[hx, 0, hz]} w={w} d={d} h={h} />` is a **solid filled cube spanning `z = hz` back to `z = hz - d`**.
- A clue, floor outline, or camera arc at `z < hz` may sit inside the solid volume. Stage exterior action, steps, and windowsill props in front (`z >= hz + 0.26`) where the actual set allows it; keep the camera on the visible side.

### Check 2 — Make actor movement intentional

Avoid small floor-slides while an actor is supposed to be talking, shrugging, crying, waving, or pointing. Keep planted acting on a fixed mark and use `animation`, `headPitch`, `headYaw`, `lookAt`, face changes, and props to perform the beat. When an actor walks or runs, use a real path and align facing with travel; `walkSegment(a, b, t, start, end, { endYaw })` is available for this.

### Check 3 — Frame for the actual subject and vertical canvas

- The archived references used different working distances and lenses; those are starting points, not an exact proven grammar. Rehearse the authored lens at phone size.
- Use tighter shots for a face, reaction, sign, chest, or hand detail; use wider views when the relationship, bridge, crowd, or environment is the story.
- Vary angle and distance when the beat changes. **Never trap the camera squarely behind a character's back so they block the subject being talked about**, and never leave `frame` on only the narrator's avatar when another mob or prop (`compose.see`) is the spoken focus — otherwise auto-fit re-aims away from the subject. Check every shot with `"compose": {"see": [...]}` and `mcq.py gate` (`SEE`, `SEE_BLOCKED`, `LOOK_UNDERGROUND`) before rendering. Prefer smooth camera paths that preserve the action over a recipe used for its own sake.

### Check 4 — Opening audit before a render

Before committing or dispatching a render, inspect the opening frames in the actual phone crop:

1. **Frame 15 (`0.5s`):** Is the premise understandable from the subject, action, and set? Is the contrast readable for the chosen look? There is no universal luma threshold established by the hit sample.
2. **Essential objects and actions:** Trace the first 15 seconds against the narration. Confirm the viewer can see the objects and consequences that matter, without requiring every spoken noun to own a separate cut.
3. **Geometry:** Check camera paths and props against solid houses and terrain.
4. **Delivery:** Use the current render workflow and deliver the joined MP4; do not present intermediate chunks as the finished film.
