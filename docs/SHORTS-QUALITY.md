# What makes a Short good — and what ruins it

This is the owner's review standard for the framework, not a claim about measured retention. The approved opening earns the next three seconds, not the whole watch. The middle must keep creating reasons to stay; the ending must answer the opening in pictures. Start with the closest approved source **and** playback. For ServerLore use [Milo](../Topics/ServerLore/reference/buried-himself-every-ten-minutes/README.md). In the four-film batch, **Nether Portal** was closest: a ledge, a visible threat and a practical fix. Its slow coverage and thin sets still needed work.

| What ruins it | What to do instead |
| --- | --- |
| A promising hook followed by three seconds of nothing changing. Repeating the same setup, or explaining something the viewer just saw. | After the hook, cut on new information: **cause → readable contact → consequence → reaction**. Change what someone can do or what the viewer understands. Show the ending that pays off the first image. |
| Slow-motion everything, drifting feet, identical idle figures, or motionless tails after a gesture. | Give actions a short wind-up, decisive impact, and recovery in seconds, not a percentage stretched to fill the spoken line. Use distance-driven feet. Use the time after contact for a real reaction or cut to the consequence. |
| The same tiny push on every shot, whip pans that obscure the action, or a cut that shows the same thing from a slightly different angle. | Give the camera a job: track beside a moving subject, lead a chase, reveal behind foreground, drop with an object, or reverse onto a reaction. Establish the space, then get close for contact. Hold only when stillness earns attention. |
| Pointing/holding against the chest, props popping between sockets or through clothes, everybody looking past each other. | Use reachable parent-space hand and eye marks. Aim from the rendered shoulder/neck after posture. Turn the shoulders for a target behind the actor, use the near hand, and check the grip before/at/after contact. Use one performance clock across both angles. |
| Flickering ground, rails, panels, or two identical surfaces fighting for depth. | Give each visible surface one owner. Butt adjacent blocks end to end, change elevation or split footprints for overlays, and check moving meshes and prop seams too. Don't hide z-fighting with blur, fog, or a bigger camera near plane. |
| Floating skyblock slabs, bare horizons, disconnected rooms, or background dressing that has no depth. | Build continuous ground/cavern walls; dress near, middle, and distant layers for the *actual* camera directions. Anchor cliffs and paths to the terrain. Use distinct landmarks, vegetation/architecture, silhouettes and light to show where the action went. |
| Technical gates treated as creative approval. Small stills or silent previews treated as full MP4 proof. | Check the opening, middle, climax, and last shot at phone size and normal speed, muted first then with audio. Watch for clipping, depth shimmer, torso/grip/eye mistakes, masked effects, and whether curtains, caption placement, or foreground props cover contact. Verify the native export separately. Don't claim a retention improvement from local metrics. |

### Rig and camera defaults

- Use `lookAt` in the **same space as `position`** (inside a cart group both are cart-local). It fixes head direction from the tilted/crouched neck; idle yaw and pupil darts no longer override it. `turnTowardLook` can assist planted actors but is not a substitute for a staged pivot during motion.
- Targets aim rigid Minecraft arms, not stretchy IK. A clipped or inaccessible target routes outside the torso. Move the actor or pick the near hand if the hand cannot reach the prop. Use the rendered `gripAttachment` socket for held geometry and check the matching launch/landing mark.
- Before shortening a shot, separate narration time from performance time. A new reverse or detail should keep the same running action and sound marks across the cut. Review the whole post-hook stretch; passing picture checks or preserving the first three seconds doesn't certify it.

### ServerLore player nametags

Give human player characters persistent in-world usernames across costumes, seats,
and camera angles. Use the names in the story for named characters. Put nametags
above the animated head (not at standing height above the feet), billboard them
through parent rotations, and let walls hide them. Leave mobs unlabeled. When a
shot deliberately hides a player or their identity, hide the tag too. Check the
rendered picture for clipped tags and tags covering another player's face; reframe
introductions as needed rather than forcing tags into screen corners.

See [the three-film reference study](REFERENCE-RETENTION-TRANSFER.md) for
concrete action/reaction cuts and the `maxShotSeconds` render gate. Passing the
ceiling is necessary for films that opt in, not proof of good retention.
