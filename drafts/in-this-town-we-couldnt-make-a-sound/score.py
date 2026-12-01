#!/usr/bin/env python3
"""Synthesize the original jukebox cue using only Python's standard library.

Usage: python score.py [output.wav]
No recorded music, samples, or soundfont is used. The three opening notes
also give the edit a short-short-long pattern to reprise with practical knocks.
"""
import math
from pathlib import Path
import struct
import sys
import wave

RATE = 44100
BEAT = 60 / 108
BARS = 8
TAU = 2 * math.pi

# D major; the high motif begins D–F#–A and answers down into B minor.
PHRASES = [
    (74, 78, 81, 76), (78, 76, 73, 69),
    (74, 78, 83, 81), (78, 76, 74, None),
    (74, 78, 81, 85), (83, 81, 76, 73),
    (78, 76, 74, 69), (73, 69, 74, None),
]
CHORDS = [(50, 57, 66), (45, 57, 64), (47, 54, 62), (43, 55, 62),
          (50, 57, 66), (45, 57, 64), (43, 55, 62), (50, 57, 66)]


def pcm():
    length = int((BARS * 4 * BEAT + 0.9) * RATE)
    out = [[0.0] * length for _ in range(2)]

    def note(beat, midi, duration, amp, pan, warm=False):
        start = round(beat * BEAT * RATE)
        seconds = duration * BEAT
        frequency = 440 * 2 ** ((midi - 69) / 12)
        gains = math.sqrt((1 - pan) * 0.5), math.sqrt((1 + pan) * 0.5)
        for i in range(min(round(seconds * RATE), length - start)):
            t = i / RATE
            phase = TAU * frequency * t
            envelope = min(1, t / 0.008, (seconds - t) / 0.07) * math.exp(-t * (2.7 if warm else 3.7))
            tone = math.sin(phase) + .26 * math.sin(2 * phase) * math.exp(-t * 8)
            if not warm:
                tone += .19 * math.sin(phase * 3.004) * math.exp(-t * 13)
            x = amp * envelope * tone
            out[0][start + i] += x * gains[0]
            out[1][start + i] += x * gains[1]

    for bar, (phrase, (root, fifth, third)) in enumerate(zip(PHRASES, CHORDS)):
        b = bar * 4
        for off, key, duration in zip((0, .5, 1, 2.75), phrase, (.48, .48, 1.54, .8)):
            if key is None:
                continue
            note(b + off, key, duration, .32, -.12)
            note(b + off + .58, key, duration, .044, .34)
        # Let the first statement stand alone before the accompaniment comes in.
        for off, key in ((1.5, root), (2, fifth), (2.5, third), (3.5, fifth)):
            note(b + off, key, .98, .16 if off == 1.5 else .10, .16, warm=True)
        if bar >= 2:
            note(b, root, 1.55, .13, .06, warm=True)

    peak = max(abs(x) for channel in out for x in channel)
    gain = .76 * 32767 / peak
    frames = bytearray(length * 4)
    for i, (left, right) in enumerate(zip(*out)):
        struct.pack_into('<hh', frames, i * 4, round(left * gain), round(right * gain))
    return frames


def render(path):
    frames = pcm()
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), 'wb') as file:
        file.setparams((2, 2, RATE, len(frames) // 4, 'NONE', 'not compressed'))
        file.writeframes(frames)


if __name__ == '__main__':
    render(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('out/warden-jukebox-demo.wav'))
