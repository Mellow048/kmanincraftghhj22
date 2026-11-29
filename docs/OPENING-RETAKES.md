# Felint and Mira — opening retakes

The owner rejected both first exports for weak motion and directing. The original releases stay available as `render-390` and `render-391`. These are **two 10-second opening proofs**, not replacements for the existing full shorts. They reuse the recorded audio so the picture changes can be compared without changing the voice or music balance.

| Proof | First action → consequence | Shot order and what to check |
| --- | --- | --- |
| `felint-opening-proof` | The emeralds start in Felint's grip. He steps in, lowers his arm, releases the first stack, and the display changes from `0` to `64` only after it lands. | `0–2.50`: deposit and equal stacks; `2.50–4.20`: overhead of separate mint hoppers paying out, with no hand adding anything; `4.20–6.10`: track Felint across to the right balance; `6.10–8.03`: reverse to his response; `8.03–10.00`: back to the initial setup and the second deposit. Can a stranger tell starting money from earned money on mute? |
| `mira-opening-proof` | Mira steps in with one pickaxe, bends, lifts the lid using the side handle, and releases the pickaxe into the tray with her other hand. | `0–2.33`: one continuous hand-to-chest shot; `2.33–4.23`: track across the trail, tool no longer in hand; `4.23–6.53`: cut to her face and empty hands; `6.53–7.73`: look into the first tray and see the same tool; `7.73–10.00`: cut underground, where a miner crosses to the spent seam. Is it clear the tool was given up rather than forgotten? |

The two proofs have explicit cameras and staged paths. `npm run test:direction` checks the prop at the actual rig grip before release, continuity through the release frame, and that the deposit reaches the tray. It checks Mira's wrist during the lid lift and that the same item remains in place across the cut. These are source checks, not evidence of readable composition, correct silhouette, or pacing in the MP4.

## Release gate for these retakes

1. Open each rendered proof at phone width and watch **muted without stopping**. Describe what the lead did, which object they touched and what changed. If the answer is “the camera moved” or “the label changed,” the cut isn't ready.
2. Check first contact, release, landing and reaction separately. Any hand clipping the lid, body disappearing off the edge, or prop teleport is a retake. Watch once with audio to check whether the recorded narration lands on the action. The proof borrows the old Foley; a full remaster needs cue-by-cue sound retiming.
3. Only after both openings read, carry the approach through the full stories: stage Felint's withdrawal and repayment test and Mira's real handoff, trail build, and final one-out/two-back reveal as new action. Match the Explainer loop to its new opening. Apply the same proof rule to the bridge short before building its full cut.

## Review of the first rendered files (runs 46242843850 and 46242845829)

Both MP4s decoded to 300 frames, 540×960, at 30 fps, with stereo AAC and about −2.3 dBTP peak. I inspected action frames at phone width before looking at the transcript. This was a frame-by-frame visual review and a stream/level measurement, not real-time listening or a pacing sign-off.

| What the actual frames showed | What went back into the production source |
| --- | --- |
| Felint, F0–31 and F252–275: the raised lid masks the emeralds and the forearm appears in front of the lid. F195–220: the reaction is mostly a back view, with the actor eclipsing one balance. | Open trays, an outside approach from the front, a turn back toward the lens, and review with the real captions. Keep both chutes present. The production middle now uses the same set: separate payout slots survive cuts; Felint pulls the first interest payment out and the alternate trial starts from 64. |
| Mira, F0–48: the opening lid movement reads, but the pickaxe head looks like a thin light bar. F207: the tool in the tray is easy to mistake for debris. F255: sky bloom weakens the reading of the tunnel. | Show the head broadside during the carry, lay it flat in the tray, and close the visible tunnel ceiling. Reuse the opening in the full timeline. On the later beats, Ari takes the tool from Mira's hand, and the finale cuts from one pickaxe coming out to a mining hit and two separate tools going back into the same chest. |

Next review ranges are from the actual compositions, not the standalone scratch proofs. Confirm the new actions at 0–299 for both, the 7/8 alternate-trial transition at 1548–1917 for Felint, and the return at 2224–2629 for Mira. The original narration and music mix remain in the review files; Foley and the Explainer's final spoken transition still need a timing pass. A clean source rehearsal does not settle whether the payment sequence is too repetitive or whether the unaltered middle of the Mira cut needs further work.

A source-only follow-up adds two middle story exchanges: Gus approaches and forces Mira to step back before the empty-hands close-up; Finn physically lifts the drawing while Mira comes over to see it. Felint's accounting inserts now alternate slot-level and balance views, and the loop leads into the held deposit rather than freezing mid-stride. These follow-up changes require their own picture review; they are not all in the queued frame ranges. The final picture gate still needs a close look at Felint's turned-away deposit angles.

## Review of the four production-range MP4s (runs 46245331282 through 46245338340)

I decoded 300 / 370 Felint frames and 300 / 406 Mira frames and inspected action frames from each MP4 at phone width. The video checks are separate from a real-time sound and pacing pass.

- **Felint:** The machine payout insert and turn to camera now read. The first deposit (opening clip F5–39) and withdrawal (later clip F16–44) still hide the wrist and pile behind his torso. Reversed the deposit views, and moved the withdrawal lens to the far side and up so the viewer sees into the tray and follows the hand out. These angles have passed the draft framing check; they are not the ones in the MP4s linked above.
- **Mira:** The pickaxe now reads from both the carry and the tray, and the tunnel no longer opens onto sky. The return (payoff clip F180–201) is still blocked at the crucial moment by the miner's back, then cuts to Finn before the two tools can register; the following chest is incorrectly labelled FREE. Moved the return to a higher three-quarter angle, added a clean two-tool hold before the paper cutaway, and kept Finn at the same stocked TAKE ONE chest afterward. The final source preflight passed, but those cuts still need render review.

### Follow-up production pass

The removed emeralds now sit on a physical outside stand and remain in the same position through the alternate payout. The Mira end sequence uses the daylight look outside and the roofed set for the mining insert. The Foley was rebuilt against the new action times: start-stack and hopper landings, the held withdrawal, Mira's latch and iron-on-wood landing, and the separate mining hit and two returned tools. The original narration and music tracks are retained. Measured phone-band music is about 12 dB below the Explainer voice and 11 dB below ServerLore, at −14.8 LUFS and about −2.2 dBTP for both finished mixes. These are mix measurements, not a real-time listening sign-off.

### Follow-up from the exported action frames

- `46249428185` (Felint opening at `5d83629`): 300 frames decoded, with stereo AAC. The first deposit and the move from `112` to `125` can be followed in the picture now. The whole first 2.5 seconds still favors the left tray; the wider cut is what establishes the pair. This clip precedes the new Foley.
- `46249432177` (Mira finale at `5d83629`): all 406 frames decoded, with stereo AAC. At F2423 and F2435 the higher camera shows the two separate drop actions and preserves the TAKE ONE chest. But at F2440 and in the closing insert the white iron heads visually touch, wasting the proof that there are two. Rotate the second pick to face the other end of the same tray, with separate lanes. The mining insert in that intermediate MP4 also still shows the exterior; verify the roofed-set revision in the next picture.
- `46249430102` (Felint alternate payout at `5d83629`): 370 frames decoded, stereo AAC at −14.7 LUFS / −2.2 dBTP. The intermediate edit gives away the removal (two piles become one) but the old off-tray transfer and reset aren't spatially clear. The caption also sits over the balance at, for example, F1640. Recheck the stand, support and labels in the latest framed proof, not just the color of the emeralds.

The latest reviewed replicas improve both payoff props. `46250979502` shows Mira's opposing pickaxe heads clearly separated (F2440 and F2572), and the mining insert is now in a roofed room. At `46250058479`, Felint's stand and balance remain visible, but the caption still masks the outside emeralds periodically around F1640 and F1751. Aim the three accounting inserts lower so the evidence sits higher in the phone frame. This is a picture retake; it leaves the recorded words and mix unchanged.

The revised angle passed the sampled-frame check in `46252978118` (300 decoded frames, 540×960, −14.7 LUFS / −2.3 dBTP stereo AAC). F1640 now shows the unobstructed outside stack and `64` together. F1710 reads `80` while the removed stack is still visibly on the stand. The caption can sit over the stand's base, not the emeralds. This proof stops before the spoken loop; it doesn't settle the final narration pickup.

The Mira middle proof `46253385425` (329 decoded frames) shows the approach and clearly readable pickaxe sketch. But Finn raises the page over his face from F1089 onward. His hand now lifts it to chest height, so both his expression and the sketch can read in the next proof.
