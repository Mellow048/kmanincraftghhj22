# Framework audit — motion, phone framing and retention

**Scope:** InThisTown, ServerLore, Explainer. Reviewed the directing contract, topic rules and owner notes; the three breakout shorts' source, narration, contact sheets, shot logs and MP4 measurements; and the existing render/rehearsal path. No published source or MP4 was edited.

## What was broken

| Symptom | Cause found in the framework | Change |
|---|---|---|
| Characters cut out, or the camera looks at the wrong thing | Endpoint distance / a midpoint width heuristic did not project the real lead, face or hero prop. It couldn't notice an absent actor. A collision rescue could then pull the render lens closer, raise it, or send it around the set after rehearsal had signed off. | New films use the authored lens and test explicitly keyed subjects at every output frame with the same perspective, path easing, lens, roll, offset and shake as the renderer. Reports name the cue, frame and failing edge. |
| House and actor phasing | Checks were largely midpoint and centre based; thin geometry or two paths could intersect between samples. Layout docs called the camera fixed while the render still ran live rescue. Actors are rendered at authored marks, not automatically separated. | Sweep the authored camera and marked actor roots against inspectable solids. Check body-to-body intersections and sampled sightlines; use `SolidBox` for unfamiliar set pieces. Stage routes around the set instead of applying runtime correction that changes the shot. |
| “Motion” still reads as a slide | A moving camera, an animated-looking prop name, or a numbered time prop are not evidence that the important subject moves. A few samples can also miss action between them. | For the new gate, marked subjects need evidence of visible staging/acting changes; a deliberate hold or real lens reveal must be declared. The full preview remains the check for animation quality and timing. |
| All acts have the same look | Historically a film could swap lighting across cuts, but applied one post grade to the whole film. More bloom doesn't fix unreadable faces. | A shot can now select its own grade without recreating GPU targets at every grade cut. `lantern-story` is a lower-bloom, warm-highlight/cool-shadow option; test it against an identical action before adopting it. |
| Broken previews or weak review evidence | The preview piped logs without consistently preserving the command's failure and didn't package the contact sheet with its clip. The MP4 metrics CLI could crash on an unsupported decoder instead of reporting the cause. | Preview preserves failures and bundles the MP4, contact sheet and rehearsal log. Metrics reports decoder failures and offers `--strict` for delivery checks. |

## What is directly visible in the three hit exports

These are measurements of the existing MP4s, not estimates from scene notes. Luma is the measured opening average (0–255), “detail” is the script's `hook_detail`, and “motion” is `hook_motion` (mean frame difference). Detected cut counts are not the same as authored shot counts.

| Reference | Runtime | Median detected shot | Longest sampled still | Opening luma | Opening detail / motion |
|---|---:|---:|---:|---:|---:|
| Monster Village Part 1 | 175.0s | 2.55s | 0.5s | 101.0 | 66.5 / 3.83 |
| Creeper Parents | 100.4s | 2.03s | 0.3s | 152.5 | 44.4 / 6.34 |
| Enderman Parents | 105.6s | 2.03s | 0.7s | 121.6 | 67.7 / 4.62 |
| Monster Village Part 2 (comparison) | 128.1s | 2.62s | 0.5s | 78.1 | 64.7 / 5.47 |

**Part 2 was not measurably motionless.** It moved more in the opening by this metric than Part 1, and still had a dimmer opening. Screen difference counts cuts, captions and effects too. It cannot tell whether the person, action or story was clear. The strongest repeatable target is *readable, plot-changing motion*, not a higher motion score or a mandatory one-second cut.

- **Monster Village Part 1:** The yellow-shirted child is readable at frame 0. Parents enter by frame 18; the monster crowd changes the meaning of the *same* picture by frame 81. Light and scale change with the story. Later, the loaf, the injury, and the skin under the disguise use inserts as evidence, not decoration.
- **Creeper Parents:** Orange cat against green creepers makes the relationship visible instantly. Creepers scattering, flinching and flashing are recognizable game behavior and also explain why the child can't get close. The hug pays off a specific physical problem, not a generic speech about family.
- **Enderman Parents:** A kid beside a towering Enderman already poses a question in 9:16. Water, carrying, and pumpkins let the film set up and show its own answer. The final eye-level view pays off the repeated low angles and downward looks.

All three are from **InThisTown**. Transfer the *job* of a beat to ServerLore and Explainer, not the plot, median shot length, daylight threshold, or a claim about their likely views. For those topics, also use the owner-approved *The Player Who Buried Himself Every Ten Minutes* (literal Minecraft shaft/IRL reveal) and *Tariffs Explained Using Minecraft* (two legible islands and a physical comparison).

## Next acceptance milestone

1. Pick one new InThisTown premise and offer three openings. Before expanding the script, make one 10–15s proof: clear kid/prop on frame 0, one physical event and its visible consequence, one wide and one detail/reaction. Include at least one doorway or shared-space movement to exercise the gate. Use muted phone review, then check the voiced timing and sound.
2. Apply the same process to one ServerLore IRL transition and one Explainer before/after demonstration. Preview a day and an indoor/night lighting shot at the exact same blocking in an A/B before rolling out the grade. Don't remaster a reference in place.
3. Compare uploads using the owner's analytics only: stayed-to-watch, 3-second and mid-video retention (where available), completion/average percentage viewed, and subscribers per thousand views. Compare at matching upload ages and note premise, duration, and visual hook. Change one major hook variable per experiment. Three hits are references, not causal proof or a guarantee of 20k.

**Status:** Mechanical regressions and the three starters can be verified locally without rendering. Next approval is a short cloud preview for motion, contact, caption overlap and shader choices; nothing in a CPU rehearsal replaces that check. See [Picture gate](PICTURE-GATE.md) for the exact author workflow.
