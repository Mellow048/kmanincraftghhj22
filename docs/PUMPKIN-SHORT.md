# The Enderman Who Stole My Pumpkin

A separate 15-second, dialogue-free Minecraft short. It does not replace the bridge story or either remaster. The Enderman grabs the only carved pumpkin from a stand, vanishes with it and uses it to finish a snow golem. The frightened player becomes a witness, not the victim: the golem waves back.

| Time | What has to read without sound |
| --- | --- |
| 0.00–3.13 | The pumpkin starts on a stand. The Enderman steps in; both arms carry it away. |
| 3.13–5.37 | The Enderman and the pumpkin vanish together. The player and empty stand stay in place. |
| 5.37–8.20 | The same creature and stolen pumpkin reappear in a snowy yard, approaching two inert snow blocks. |
| 8.20–11.07 | The pumpkin seats on the stack before its face lights up and the snow golem moves on its own. |
| 11.07–15.00 | The player walks closer and raises a hand; the golem returns the wave. |

The mix is original synthesized percussion, Foley and pitched notes; no narration, existing show audio or music samples. To regenerate, run `python src/pilots/the-enderman-who-stole-my-pumpkin/score.py <scratch.wav>` with NumPy, then run `ffmpeg -i <scratch.wav> -af 'acompressor=threshold=0.146:ratio=2.3:attack=3:release=85:makeup=1.36,volume=1.19,alimiter=limit=0.80:attack=3:release=50:level=0:latency=1' -codec:a libmp3lame -b:a 192k public/audio/the-enderman-who-stole-my-pumpkin/mix.mp3`. The mastered stem measures −18.0 LUFS integrated and −2.9 dBTP before video encoding.

Run `npm run rehearse -- the-enderman-who-stole-my-pumpkin --draft` for the 450-frame framing check. The direction test checks the stationary stand, disappearance, held reappearance, head seating and the independent hop. Render on GitHub, not locally. Run 46247342100 is the first phone-size proof; neither cleanliness of the source check nor a successful workflow alone qualifies it for upload.


## First MP4 review

GitHub run `46247342100` published a [540×960 proof](https://github.com/Mellow048/kmanincraftghhj22/releases/download/preview-the-enderman-who-stole-my-pumpkin-16/the-enderman-who-stole-my-pumpkin-preview.mp4). All 450 picture frames decoded. I checked the grab (F26–53), departure / return (F120–214), set-down and independent movement (F249–307), and final wave (about F413) in the MP4. The theft and golem reveal are visible. The sun disc washes out the Enderman's head and purple sparks during the return, and both hands are small in the opening wide. The final 1080×1920 pass cuts to wrist height at F27 and uses a cooler look, less exposure and bloom, and no simulated shafts. Check those two areas again in the actual 1080p file.

The grip follow-up narrows the Enderman's normal flared arms just for this half-metre pumpkin. The carry follows the rig's reach and stays supported until the pumpkin is seated. The direction test now checks both arm ends near the block at five times across the shots; a close picture proof of the corrected pickup is still needed. The 1080p lighting/camera proof and this grip proof are separate revisions.

The corrected 3-second pickup proof (`46250210334`) decoded at 540×960, 90 frames, 30 fps with stereo AAC, −18.0 LUFS integrated / −2.5 dBTP on the muxed clip. At F27–53 the close angle goes from the untouched pumpkin to the near forearm making visible contact, then to the pumpkin leaving the stand. The far hand is partly hidden by the pumpkin from that lens; the test covers both arm endpoints. This is a review of the pickup frames and the clip's audio levels, not of the rest of the 1080p cut.

## Full-height picture pass

Run `46249146327` (`5d83629`) produced a 12,029,985-byte MP4 at 1080×1920/30 fps. All 450 frames decoded, with 48 kHz stereo AAC at −18.1 LUFS / −2.5 dBTP in the actual mux. The close lens reads the lift (F27–53); the departure and return spark cues remain visible without the earlier sun wash (F128/F169). On F261–283 the pumpkin comes down onto the snow before the arms appear. The whole golem leaves the ground around F299, and the kid and golem are in the same frame for the wave (F415). This render is the pre-grip-correction cut. The corrected 1080p export must be reviewed separately; neither sampled frames nor peak measurements verify how the finished piece plays or sounds in real time.

The current 1080×1920 file is the grip-corrected export from `46251458532` (branch copy `2462e21`). It decoded all 450 frames, has −18.1 LUFS / −2.5 dBTP stereo AAC, and measured no flat or near-black frames. At F35–53 the near hand visibly closes onto the pumpkin; at F261–274 it stays with the block onto the snow. The recall spark, movement of the whole completed golem, and final wave remain clear at F169, F299 and F415. This is the 1080p review copy, not a YouTube upload or a real-time playback sign-off.
