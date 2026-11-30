# ServerLore motion and retention remaster

The first Boats export passed decode, sync and framing checks, but those checks did not establish that it played like a film. Repeating a small camera drift over posed figures made cuts feel like slides. The first Gold export was cancelled. The earlier Boats, Minecart and Portal releases are superseded drafts.

Run the normal contract and `npm run rehearse -- <film-id> --pre-render` for framing and collisions. Then play the actual timelines at normal speed in sequence at phone size. Review once muted: if the cause, contact and reaction are unclear without captions or audio, reblock the shot. Review again with sound to check that each impact lands on its cue. Stills and a passing preflight are not motion approval. Start with Boats before allowing a new batch of full-resolution exports.

| Film | Normal-speed review beats |
| --- | --- |
| Boats | Launch → empty morning dock; farmer enters the seat without a pose pop; oar and shoulders pull together, hull rolls and wake trails; return pickup settles the boat before the ending. |
| Minecart | Opening cart has momentum before braking; hands bring the rail to the track and pull away after contact; cart bumps at the gap; Vale visibly leans into the push back to spawn. |
| Gold | Nia winds up, releases and follows through; ingot reaches the bridge while piglins advance; narrator reaches down before the ingot appears in hand. |
| Nether Portal | Bucket tips and water reaches the base before light drops; narrator braces and catches his balance at the lip; fireball arrives before the ledge block falls. |

## Retention edit

The second pass removes two repeated or expository beats per film and trims measured gaps between spoken words. No voice speed-up. Cue and word clocks were remapped to the recut voice, and each final music/foley mix was rebuilt. Openings have a motivated cut inside the first line; the cart, toss, and portal effects continue on the same performance clock across that edit.

| Film | Prior cut | Remaster | Main change |
| --- | ---: | ---: | --- |
| Boats | 65.53 s | 54.70 s | Open on the moving hull, go straight from the escape to the missing boats, then from the shelter reveal to the empty bed. |
| Minecart | 64.93 s | 52.90 s | Cut from the rolling cart to the empty seat and rail repair; skip the extra cart-in-rain and lantern explanations. |
| Gold | 63.27 s | 53.07 s | Show the ingot land early; combine Nia's line of sight and Kit's hiding place into the same reveal. |
| Nether Portal | 65.87 s | 54.37 s | Cut from the bucket hitting the portal to Ivo carrying stone, and get to the lava-ledged arrival earlier. |

These edits target retention; published viewer data is needed to measure the result.

## Post-hook blocking pass

The four opening shot sequences, recorded narration, and cue clocks are carried forward. This pass targets the issue that follows the hook: a shot needs to change what the characters can see or do. Take the cue from Milo's sealed-lid payoff: the reveal changes the situation, not just the camera angle.

| Film | First changed cue | Playback checkpoints (cue IDs) |
| --- | --- | --- |
| Boats | `3.01` | Arrow strikes the mooring (`3.01`); the dock hides the farmer (`4.03`); the paddle breaks (`4.04`); the protection and pickup play as one rescue (`5.03`–`5.04`); the same bed is no longer empty (`6.01`). |
| Minecart | `3.01` | Creeper destroys the bed; empty-handed respawn (`3.01`–`3.02`); the two pass on opposite routes (`4.03`–`4.04`); rails click into place, the narrator sets down a spare, and a newcomer takes the outbound cart (`5.02`–`5.04`). |
| Gold | `2.04` | Kit ducks behind cover; the boots land short, and the two ingots redirect different piglins (`4.01`–`5.01`); Kit scoops the boots while moving, then gives his own pair to the next newcomer (`5.02`–`5.04`). |
| Nether Portal | `2.03` | Ivo places the ledge block from below (`2.04`); the fireball breaks it and the narrator catches Ivo (`4.02`–`4.03`); supports go in one at a time before a newcomer runs across the same drop (`4.04`–`5.04`). |

Foley marks were rebuilt around the authored hits, steps, and placements. Rendered frame samples were used to check silhouettes, prop visibility, and framing; they are not full-speed playback or a listening pass. Review the revised timelines in Studio before approving another full-resolution render. Keep the rejected MP4s out of any new handoff.

## Rig, depth and coverage remaster

The owner flagged a slow post-hook stretch, arms going through the torso, eyelines missing partners, depth shimmer and skyblock-like sets. The [Shorts quality standard](SHORTS-QUALITY.md) is the standing review checklist. The first three seconds keep the previous cut structure; the new coverage uses the original cue and audio timeline, with selected tighter contact windows.

| Film | What to check in the revised timeline |
| --- | --- |
| Boats | `2.03`: Sela turns her shoulders, then points behind the skiff. `3.04`: cut from the arriving narrator to a villager stepping out. `5.01` and `6.04`: check bank parallax, torch clearance and both rowing silhouettes. |
| Minecart | `2.02`: the near hand gets the rail out of the gap. `4.03`: a reverse keeps Vale and the ridden cart in the same encounter. `5.02`: both rail stops read as separate placements. Watch the rail seams and platform beside the new track. |
| Gold | `4.01`–`4.02`: see where the boots land before the guard's attention changes. `5.04`: the receiving hand enters the shared space, below both faces. The Nether bridge deck and landings no longer share a coplanar overlap. |
| Nether Portal | `2.02`–`2.04`: see the foot, drop and Ivo's upward reach. `3.02`: follow Ivo out of the portal before he shuts it. `4.04`: see both placements from different sides on the same clock. The cavern has its own skyless lighting preset and continuous lava below the crossing. |

Rendered check frames and pre-render rehearsal inform this pass. Neither can establish that every moving seam is clean or that the whole cut plays well with sound; review uninterrupted playback before signing off a new full-length export.
