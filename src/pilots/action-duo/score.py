#!/usr/bin/env python3
"""Synthesize original action Foley and cues for the cat and bell shorts."""
import argparse
import wave

import numpy as np

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('cue', choices=['cat', 'bell'])
p.add_argument('output')
a = p.parse_args()
rate = 48000
length = 11 if a.cue == 'cat' else 11.5
rng = np.random.default_rng(793 if a.cue == 'cat' else 139)
mix = np.zeros((round(length * rate), 2))


def put(at, duration, voices, gain, attack, decay, pan=0, noise=0, sweep=0):
    t = np.arange(round(duration * rate)) / rate
    y = sum(w * np.sin(2 * np.pi * (f*t + sweep*t*t)) for f, w in voices) + noise*rng.normal(size=t.size)
    y *= np.minimum(t/attack, 1) * np.exp(-t/decay)
    i = round(at * rate)
    n = min(y.size, mix.shape[0]-i)
    mix[i:i+n] += y[:n,None] * gain * np.sqrt([(1-pan)/2,(1+pan)/2])


def notes(seq, root, gain=.093):
    for at, interval in seq:
        f = 440 * 2 ** ((root+interval-69)/12)
        put(at, .72, [(f,1),(2*f,.21),(3.006*f,.08)], gain, .009, .23, .16)


def step(at, pan=0, gain=.21):
    put(at,.16,[(148,.48),(285,.15)],gain,.005,.032,pan,noise=.21,sweep=-200)


if a.cue == 'cat':
    notes([(0,0),(.48,7),(1.07,3),(1.58,7),(2.00,0),(2.57,-2),(5.41,2),(5.75,5),(6.19,9),(6.88,7),(7.54,9),(8.28,5),(8.86,12),(9.52,9),(10.15,5)],60)
    for at in [.44,.96,1.54,2.08,2.61,3.18,5.30,5.59,5.88,6.20,6.51]:
        step(at,.27,.14)
    put(2.60,1.05,[(86,.26)],.19,.21,.43,.31,noise=.66)
    step(3.56,-.38,.25)
    step(4.24,.08,.27)
    put(4.27,.47,[(497,1),(721,.18)],.16,.023,.14,.08,noise=.08,sweep=-290)
    for at in [7.14,7.44,7.76,8.06]:
        step(at,-.21,.105)
    put(9.12,1.12,[(78,.22),(101,.23),(156,.13)],.12,.13,.51,-.25,noise=.19)
else:
    notes([(.06,0),(.56,4),(1.06,7),(1.57,9),(2.04,7),(5.62,4),(6.12,2),(6.68,4),(7.34,7),(8.09,9),(8.64,7),(9.20,4),(10.0,7),(10.63,12)],62,.123)
    for at in [.43,.93,1.49,1.91,2.49,5.26,5.72,6.03,6.51,7.08]:
        step(at,-.22 if at<3 else .17,.18)
    put(2.72,.57,[(472,.19)],.15,.11,.22,-.20,noise=.58,sweep=-260)
    put(3.49,.57,[(87,1),(146,.30)],.37,.004,.12,0,noise=.17,sweep=530)
    put(4.29,2.4,[(545,.59),(1088,.23),(1368,.18),(1878,.10),(3317,.071)],.32,.002,.55,.13)
    put(5.84,.36,[(151,.19),(328,.14)],.12,.022,.11,.36,noise=.61)

mix[-rate//3:] *= np.linspace(1,0,rate//3)[:,None]
mix *= .73/max(1e-9,np.max(np.abs(mix)))
with wave.open(a.output,'wb') as f:
    f.setnchannels(2)
    f.setsampwidth(2)
    f.setframerate(rate)
    f.writeframes(np.rint(mix*32767).astype('<i2').tobytes())
