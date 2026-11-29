# The Enderman Who Stole My Pumpkin

A separate 15-second, dialogue-free Minecraft short. It does not replace the bridge story or either remaster. The Enderman grabs the only carved pumpkin from a stand, vanishes with it and uses it to finish a snow golem. The frightened player becomes a witness, not the victim: the golem waves back.

| Time | What has to read without sound |
| --- | --- |
| 0.00–3.13 | The pumpkin starts on a stand. The Enderman steps in; both arms carry it away. |
| 3.13–5.37 | The Enderman and the pumpkin vanish together. The player and empty stand stay in place. |
| 5.37–8.20 | The same creature and stolen pumpkin reappear in a snowy yard, approaching two inert snow blocks. |
| 8.20–11.07 | The pumpkin seats on the stack before its face lights up and the snow golem moves on its own. |
| 11.07–15.00 | The player walks closer and raises a hand; the golem returns the wave. |

The mix is original synthesized percussion, Foley and pitched notes; no narration, existing show audio or music samples. To regenerate, run `python src/pilots/the-enderman-who-stole-my-pumpkin/score.py <scratch.wav>` with NumPy, then encode it with FFmpeg's libmp3lame at 192 kb/s to `public/audio/the-enderman-who-stole-my-pumpkin/mix.mp3`.

Run `npm run rehearse -- the-enderman-who-stole-my-pumpkin --draft` for the 450-frame framing check. The direction test checks the stationary stand, disappearance, held reappearance, head seating and the independent hop. Render on GitHub, not locally. Run 46247342100 is the first phone-size proof; neither cleanliness of the source check nor a successful workflow alone qualifies it for upload.
