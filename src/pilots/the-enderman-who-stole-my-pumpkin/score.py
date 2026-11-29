#!/usr/bin/env python3
"""Render the original dialogue-free 15-second score to a stereo PCM WAV.

Run with Python + NumPy, then encode with FFmpeg (libmp3lame, 192k).
Musical notes and Foley are generated from oscillators and seeded noise; no
samples or third-party recordings are used.
"""
import argparse
import wave

import numpy as np

RATE = 48000
LENGTH = 15
rng = np.random.default_rng(11129)
mix = np.zeros((RATE * LENGTH, 2))


def put(start, event, level, pan=0):
    i = round(start * RATE)
    n = min(len(event), len(mix) - i)
    mix[i:i+n] += event[:n, None] * level * np.sqrt([(1-pan)/2, (1+pan)/2])


def t(duration):
    return np.arange(round(duration * RATE)) / RATE


def env(x, rise, fall):
    return np.minimum(x / rise, 1) * np.exp(-x / fall)


def note(at, midi, level, pan=0, mellow=False):
    x = t(1.18 if mellow else .69)
    f = 440 * 2**((midi-69)/12)
    partials = np.sin(2*np.pi*f*x) + .18*np.sin(4*np.pi*f*x) + .10*np.sin(2*np.pi*f*3.02*x)
    put(at, partials * env(x, .018 if mellow else .004, .37 if mellow else .20), level, pan)


def step(at, pan=0, level=.22):
    x = t(.153)
    n = rng.normal(size=len(x)+4)
    grit = .39*(n[4:]-n[:-4]) + .42*np.sin(2*np.pi*(131*x-228*x*x))
    put(at, grit * env(x,.004,.031), level, pan)


def warp(at, upward):
    x = t(.53)
    f, sweep = (133, 1860) if upward else (380, -440)
    cycl = 2*np.pi*(f*x + sweep*x*x)
    put(at, (.51*np.sin(cycl) + .31*np.sin(cycl*1.59) + .14*rng.normal(size=len(x))) * env(x,.023,.108), .27, -.12 if upward else .21)
    for j, m in enumerate([72,81,84,93] if upward else [83,77,72,65]):
        note(at+.065*j,m,.061,-.39+j*.26)


# Short minor motif, with a gap so the first teleport has its own space.
for at,m in [(.06,50),(.36,57),(.94,60),(1.62,53),(2.19,57),(2.75,65),(3.30,57),(5.75,57),(6.35,60),(7.11,64),(7.83,64),(8.36,65)]:
    note(at,m,.113, -.16, True)
for at, pan in [(.18,.42),(.54,.33),(.85,.19),(1.37,-.34),(1.67,-.4),(1.93,-.42),(6.17,.38),(6.82,.34),(7.47,.26),(8.33,.16),(10.93,-.41),(11.46,-.34),(11.99,-.31),(12.37,-.23)]:
    step(at,pan)
step(1.18,.11,.12)
warp(4.20,True)
warp(5.57,False)
step(9.14,0,.32)
for at, notes in [(9.30,[65,69,72]),(9.66,[64,69,76]),(10.35,[67,72,79]),(11.31,[65,69]),(12.22,[65,72]),(13.07,[69,77]),(13.77,[65,69,72]),(14.29,[65,72,77])]:
    for i,m in enumerate(notes):
        note(at+i*.048,m,.082+i*.02,-.32+i*.30,True)
step(10.44,-.07,.27)
step(12.89,-.02,.10)

# Avoid a truncated reverb tail and normalize with true-peak headroom.
mix[-RATE//3:] *= np.linspace(1,0,RATE//3)[:,None]
mix *= 0.76 / max(1e-9,np.max(np.abs(mix)))
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('output')
with wave.open(p.parse_args().output,'wb') as s:
    s.setnchannels(2)
    s.setsampwidth(2)
    s.setframerate(RATE)
    s.writeframes(np.rint(mix * 32767).astype('<i2').tobytes())
