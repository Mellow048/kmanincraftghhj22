#!/usr/bin/env python3
"""Build the opening's small diegetic sounds, not the later jukebox score."""
import math
from pathlib import Path
import random
import struct
import wave

RATE = 44100
samples = [0.0] * (15 * RATE)
noise = random.Random(23)


def tick(at, seconds, amp, hz, grit):
    start = round(at * RATE)
    for i in range(round(seconds * RATE)):
        t = i / RATE
        env = min(1, t / .003) * math.exp(-7 * t / seconds)
        wood = math.sin(math.tau * hz * t) + .24 * math.sin(math.tau * hz * 2.69 * t)
        samples[start + i] += amp * env * ((1 - grit) * wood + grit * noise.uniform(-1, 1))


# Soft scrape into the hand (no floor clang). Quiet wool feet behind the narrator.
tick(.30, .13, .085, 260, .82)
for t in (2.90, 3.25, 3.67, 12.0, 12.34, 12.68):
    tick(t, .14, .046, 103, .68)
# Off-centre parcel strikes exposed stone, just before the visible heads turn.
tick(7.91, .29, .24, 144, .49)
tick(7.96, .26, .039, 257, .24)

out = Path(__file__).resolve().parents[3] / 'public/audio/in-this-town-we-couldnt-make-a-sound/opening-foley.wav'
with wave.open(str(out), 'wb') as file:
    file.setparams((1, 2, RATE, len(samples), 'NONE', 'not compressed'))
    file.writeframes(b''.join(struct.pack('<h', round(s * 32767)) for s in samples))
