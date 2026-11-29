#!/usr/bin/env python3
"""Original, reproducible Foley and music bed, no downloads or voice synthesis."""
import array
import math
import random
import sys
import wave
from pathlib import Path

RATE = 16000
DURATION = 12
mix = [0.0] * (RATE * DURATION)
rng = random.Random(722)
TAU = 2 * math.pi


def add(at, length, voice):
    start = round(at * RATE)
    for i in range(min(round(length * RATE), len(mix) - start)):
        t = i / RATE
        mix[start + i] += voice(t) * min(1, t * 260, (length - t) * 65)


def pluck(at, midi, volume=.08, length=.62):
    hz = 440 * 2 ** ((midi - 69) / 12)
    add(at, length, lambda t: volume * math.exp(-7 * t) * (math.sin(TAU * hz * t) + .26 * math.sin(TAU * 2.01 * hz * t)))


def tap(at, hz, volume=.11, length=.18, brightness=.15):
    add(at, length, lambda t: volume * math.exp(-24 * t) * (math.sin(TAU * (hz - 10 * t) * t) + brightness * (rng.uniform(-1, 1) + .6 * math.sin(TAU * hz * 3.06 * t))))


def cluck(at, hz, volume=.11, length=.13):
    add(at, length, lambda t: volume * math.exp(-14 * t) * (math.sin(TAU * (hz - 870 * t) * t) * (.8 + .2 * math.sin(TAU * 18 * t)) + .22 * math.sin(TAU * (hz * 2.11 - 1200 * t) * t)))


for start, bass, notes in [(0.08, 43, [67, 71, 74, 71]), (2.27, 45, [69, 72, 76, 72]), (4.38, 48, [67, 72, 76, 79]), (6.49, 50, [66, 69, 74, 76]), (8.67, 43, [67, 71, 74, 79])]:
    pluck(start, bass, .084, 1.3)
    for j, note in enumerate(notes):
        pluck(start + j * .48, note, .060 if j else .085)
for at, hz in [(.36, 142), (.54, 185), (.95, 138), (1.1, 165)]:
    tap(at, hz, .16, .24, .65)
for at in [2.44, 2.67, 2.91, 3.16, 3.39, 3.55, 6.84, 7.11, 7.36, 7.61, 7.88, 8.16, 8.40, 9.38, 9.57, 9.84, 10.02, 10.26]:
    tap(at, rng.randrange(58, 83), .084, .10, .45)
cluck(2.33, 528); cluck(2.51, 491, .09)
tap(3.65, 274, .21, .15, .62)
add(3.74, .79, lambda t: .085 * math.sin(math.pi * min(1, t/.79)) * (math.sin(TAU * (128 * t - 35 * t * t)) + .48 * math.sin(TAU * (622 * t - 402 * t * t)) + .53 * rng.uniform(-1, 1)))
tap(4.51, 205, .15, .21, .48)
tap(5.25, 286, .14, .15, .32)
pluck(5.28, 84, .092, .41)
cluck(8.94, 501, .10); cluck(9.08, 547, .07)
for at, hz in [(9.85, 888), (10.07, 978), (10.16, 911), (10.64, 1005), (10.82, 947), (11.21, 995)]:
    cluck(at, hz, .077, .09)
for j, note in enumerate([55, 67, 74, 79]):
    pluck(10.45 + j * .17, note, .079, 1.1)

samples = array.array('h', (round(max(-1, min(1, value)) * 24500 * min(1, (len(mix) - i) / (RATE * .25))) for i, value in enumerate(mix)))
if sys.byteorder != 'little':
    samples.byteswap()
p = Path(__file__).resolve().parents[3] / 'public/audio/chickens-had-the-keys/pilot.wav'
p.parent.mkdir(parents=True, exist_ok=True)
with wave.open(str(p), 'wb') as audio:
    audio.setparams((1, 2, RATE, len(samples), 'NONE', 'not compressed'))
    audio.writeframes(samples.tobytes())
