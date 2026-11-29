# Two new Minecraft action shorts

These are separate dialogue-free ideas, not revisions to the three narrated shorts. Both have original synthesized stereo scores and built-in practical sound cues. Start with phone-size MP4s before attempting a 1080p upload master.

| Short | Readable chain without narration | Where to examine the export |
| --- | --- | --- |
| **My Cat Stopped a Creeper** · 11s | A Creeper approaches a farmer beside the crops. The crate cat jumps across, the fuse drops out, and the Creeper bolts. The farmer pets the cat afterward. | F106–128 for departure and touchdown; F134–192 for avoidance; near F274 for the hand and cat. Keep the crate grounded and don't let the farmhouse lamps compete with the cat. |
| **The Bell Above the Slime Block** · 11.5s | A player steps off a high platform, rebounds from a slime block, accidentally rings a suspended bell, and sheepishly waves to whoever answered. The scene exaggerates the bounce for comedy; it isn't a game-mechanics tutorial. | F77–105 for the drop and contact; F129–144 for the hand, bell and first swing; F158 for the second landing; F189 and F259 for the answer. |

`src/pilots/action-duo/score.py` rebuilds the WAV from only oscillators and seeded noise. For each slug, pass `cat` or `bell`, then run FFmpeg with `-af 'acompressor=threshold=0.13:ratio=2.1:attack=3:release=86:makeup=1.31,volume=1.37,alimiter=limit=0.78:attack=3:release=52:level=0:latency=1' -codec:a libmp3lame -b:a 192k` and write `public/audio/<slug>/mix.mp3`.

Check both with `npm run rehearse -- <slug> --draft` and the action continuity test in `npm run test:direction`. Render the complete 330 or 345 frames on GitHub Actions at scale 0.5. The source tests check the action timing and framing, not whether the action reads in the actual pixels.

## GitHub MP4 review

- `46253074761` / `my-cat-stopped-a-creeper.mp4`: all 330 frames decoded, 540×960 at 30 fps, stereo AAC at −16.5 LUFS / −3.1 dBTP. The pounce (F115–129) and the Creeper turning away (F147–187) read. In the opener the crate masks the farmer's action and low sunshine pulls the eye away from the approach. A more side-on opening and cleaner daylight are queued for approval against pixels.
- `46253076961` / `the-bell-above-the-slime-block.mp4`: all 345 frames decoded, 540×960 at 30 fps, stereo AAC at −18.4 LUFS / −3.5 dBTP. The slime-block landing (F105) and the villager answering (F201) read, but glare masks the bell and hand together at F129–138. The retake uses a side angle for that contact and removes the low-sun look. Don't treat the first proof as an upload master.

Both encoded mixes matched the source waveform at zero measured offset (8 kHz comparison). Visual checks were on sampled rendered frames, not a real-time watch or listening pass.
