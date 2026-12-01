# Picture gate — block the action, then prove the shot

New **InThisTown**, **ServerLore** and **Explainer** starters enable `pictureCheck: true`. Keep it enabled on new films. Do not turn it on retroactively on an approved cut just to clean up its warnings: the new mode keeps the authored camera, whereas older films retain the live collision rescue they were built with.

## Before animating

For the opening, plan **what viewers see → what changes → what they now want to know** before writing camera directions. Sketch three frames: first readable composition, contact or choice, and consequence. Keep the cause and reaction together when they fit; cut to a close-up only when it supplies missing information. A second line of narration does not automatically need a second shot. Stage the action with usable separation, place the camera, then check the whole move, not just its endpoints.

On the actual preview, ignore the captions on the first watch. Describe what happened without repeating the voice-over. If you can only describe the cast or setting, or the wrong event appears to cause the reaction, change the blocking/edit before touching the lens speed. A crisp shot that shows the wrong thing is still the wrong shot. In the opening, flag any full second with no visible story action, reaction, or reveal; check tail-to-next-action across cuts, not just whether each shot moves once. A locked camera is fine while something meaningful changes inside the frame.

- **InThisTown:** Show the strange rule happening to the kid. Let a recognizable Minecraft mechanic cause a choice, not just decorate the background. Use an insert for the clue and let the final image change its meaning. Don't clone the parents/raid plot.
- **ServerLore:** Show the odd SMP action and its evidence immediately. Stage the IRL reveal front-side so the monitor and the eyes can both read. Give the player and the server physical jobs in the payoff. No scoreboard set pieces; use chat, a chest, a clock, or another story-relevant object.
- **Explainer:** Start with the experiment or the surprising result. Show the baseline, change one variable, and show the outcome with physical props. Use the same readable layout for comparisons. The last visible camera **and** prop state must rejoin frame 0, not just reuse the same camera recipe.

## Describe what the camera must see

Start by passing `World` to `defineFilm`. Rehearsal rejects a checked shot if its active world has no inspectable solids. The first chicken pilot passed subject checks without its coop because the composition did not mount `World`; this guard catches that failure before wasting a render. It is not proof the set looks right in the final image.


```tsx
{
  cue: '3.open',
  ...cam.front({ actor: feet, facing: yaw, dist: 5.4, to: 4.9 }),
  note: 'The kid lifts the latch; stay wide enough to read his hand and his reaction.',
  focus: [{ key: 'latch', minFill: [.14, .10], during: [.23, .55] }],
  subjects: [
    { key: 'kid', center: [0, .82, 0], size: [.70, 1.64, .55], body: [.25, 1.64] },
    { key: 'latch', center: [0, 0, 0], size: [.30, .20, .18] },
  ],
  stage: (t) => <>
    <Hero key="kid" position={feet} rotationY={yaw} animation="reach" time={t} />
    <Latch key="latch" position={latchMark} lifted={ramp(t, .2, .55)} />
  </>,
}
```

- **Key the actual subject.** Use a unique JSX key on the actor, prop, or group that owns the pictured action. Bounds are local to that element, relative to its `position`/rotation/scale and any ancestor R3F `<group>` transforms. For an intentional close-up, name the head or hands volume; for a walk, include the feet and upper body. Use actual dimensions, not the same box for a kid and a golem.
- **Name what the eye must read.** `focus` specifies the actual detail's minimum fractions of frame **width and height**, and when it must reach that size. A shot can pass ordinary framing yet fail this requirement. Measure the actual spoon/latch/face, not the actor's whole body or an oversized proxy. Reframe or cut an insert if the detail is too small. This tests projected size only, not contrast, face direction, actual mesh visibility, or salience against the set.
- **Make absence intentional.** `active: [start, end]` uses seconds from the cut (start inclusive, end exclusive). Use it for the second subject after a reveal. Key something that tells the story during the first interval. `occlusion: 'reason'` permits a deliberately hidden volume (e.g. in an over-the-shoulder shot); it does not permit cropping or solids intersection.
- **Author physical routes.** Supply `body: [radius, height]` on required moving actors whose root is at their feet. Use `blockedRoute()` with the same obstacle marks you used for the set, and distance-coupled locomotion (`animDistance`). A pivot/sit or contact interaction may need a smaller pose-appropriate body; don't remove the other actor to pass the check.
- **Declare awkward geometry.** The gate can inspect many axis-aligned Blocks/Vox in the world. Use named `<SolidBox>` proxies for compound or rotated scenery near the action, as well as moving obstacles returned directly by `stage()`. Mark the wall pieces *around* a door, not a solid cube that seals the opening. Use `blocksCamera={false}` only for an intentional camera nonblocker; it can still block actors.
- **Every shot has a verb or a deliberate exception.** Animate a pictured actor or prop. Idle breathing, a clock prop, confetti elsewhere, and handheld drift aren't a substitute. A real lens reveal may use `stillReason: 'camera-reveal'`; an intentionally held reaction or photo may use `stillReason: 'held-beat'`. Explain either in `note` and prove it in the preview.

## Proof order

1. Run `npm run rehearse -- <id>` against estimated timing while blocking, then again after voice alignment. Resolve `ERROR` with the reported cue and absolute output frame. Final preflight also rejects unfinished voice, cuts or mix. Don't “fix” 9:16 by backing every shot up: re-aim, stagger subjects in depth, or split the action and reaction.
2. With approval, render **one 10–15s cloud preview**, not the complete movie. For new productions start with frame `0`; rerender the reveal or difficult interior after the hook is locked. The preview workflow uploads the MP4, a phone-size contact sheet (up to the first 12 seconds), a tighter sampling of the first 1.5 seconds, and the rehearsal log. Watch the clip muted first, then with sound. Check the hero, supporting face/prop, source of the action, foot contact and background movement at speed. Check whether captions/HUD cover a face or object. A clean contact sheet alone doesn't prove motion.
3. With the classic voxel look, start with three lighting jobs: face key, a softer fill, and edge/separation. Let practical torches or a monitor motivate the highlights. `Shot.look` changes the lighting; `Shot.grade` changes the shader pass for that cut. Keep texture and practical light first; if you try `vibrant-day` or `lantern-story`, judge it against the classic frame with the **same action and camera** at phone size before using it across a film. Don't lift the whole frame to fix one unreadable face.
4. Before full delivery, run `npm run typecheck`, `npm run check`, `npm run test:direction` and `npm run rehearse -- <id> --pre-render`. After rendering, run `npm run metrics -- <file.mp4> --strict` (full FFmpeg and NumPy required), then check the muted hook and payoff and the voiced mix. Record the preview timecodes and what changed. The output and the proof belong together.

### Approval before the full cloud render

New starters set `openingReview: true`. Push the version to the working branch, then dispatch `render-preview.yml` for the opening (`frames=0-359` at 30 fps). Inspect the rendered frame at the action and the one immediately after the cut before handing it over. The preview input `review_frames` creates an extra sheet of exact offsets into that MP4. Watch the rendered clip on a phone, muted first: action, consequence, then something new to wait for. Watch with sound for word/contact timing. A green check or a finished preview isn't approval. Stop if the action floats or two cuts tell the same fact. After the owner approves the preview, dispatch `render.yml` (or `render-one.yml`) with `approved_opening_run=<preview run ID>`. The workflow checks for the successful opening of the same film on the same branch and commit. If the source changes after preview, make a new proof. This gate does not apply retroactively to existing films.

### What the source check cannot see

It projects explicit boxes with the render camera, checks cut-local time on each actual output frame, and sweeps camera/body coordinates between adjacent samples against inspectable static solids. Animated `SolidBox` geometry is tested at the sampled poses. It **does not** render GLSL, inspect arbitrary hooked child meshes, guarantee limb/hand clearance, read UI, or judge a joke or a story. Body volumes are proxies; declare compound scenery and review contact beats in the preview. Older cuts without `pictureCheck` use the previous rehearsal and camera behavior.
