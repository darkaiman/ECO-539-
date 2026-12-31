#!/usr/bin/env python3
"""Original serious presentation bed for the graphs, synthesised here (no samples): piano pattern, warm strings, soft pulse -> assets/music/bed/presentation.wav"""
import numpy as np, wave, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); os.makedirs('assets/music/bed', exist_ok=True)
SR = 48000; BPM = 92; b = 60 / BPM; BARS = 32; N = int(BARS * 4 * b * SR); R = np.random.default_rng(5); L = np.zeros((N + SR * 6, 2)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(x, t, pan=0., g=1.): i = int(t * SR); L[i:i+len(x), 0] += x * g * (1 - max(0, pan)); L[i:i+len(x), 1] += x * g * (1 + min(0, pan))
def piano(m, d=2.4):
    t = np.arange(int(d * SR)) / SR; f = hz(m); return sum(np.sin(2*np.pi*f*k*np.sqrt(1 + 4e-4*k*k)*t) * np.exp(-t*(1.1 + .75*k)) / k**1.35 for k in range(1, 8)) * np.minimum(1, t/.004) * np.clip((d-t)/.3, 0, 1)
def pad(m, d):
    t = np.arange(int((d + 1.2) * SR)) / SR; e = np.clip(t/.9, 0, 1) * np.clip((d + 1.2 - t)/1.2, 0, 1); return e * sum(np.sin(2*np.pi*hz(m)*c*k*t + k) / k**1.8 for c in (.9985, 1, 1.0015) for k in range(1, 6)) / 3
def pulse():
    t = np.arange(int(.3 * SR)) / SR; return np.sin(2*np.pi*(52*t + 2.2*(1 - np.exp(-t*30)))) * np.exp(-t*13)
CH = [(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62)),(45,(57,60,64)),(38,(57,62,65)),(41,(57,60,65)),(40,(56,59,64))]   # Am F C G Am Dm F E
for bar in range(BARS):
    t0 = bar*4*b; bs, c = CH[bar % 8]; hi = [m + 12 for m in c]; pat = [hi[0], hi[1], hi[2], hi[1], hi[0]+12, hi[2], hi[1], hi[2]]
    for m in c: add(pad(m, 4*b), t0, (m % 3 - 1)*.3, .10)
    add(pad(bs, 4*b), t0, 0, .13); add(piano(bs, 3), t0, 0, .22)
    for q, m in enumerate(pat): add(piano(m), t0 + q*b/2 + R.uniform(0, .006), (q % 2 - .5)*.35, .17 if q % 4 == 0 else .115)
    if bar >= 4:
        for q in (0, 2): add(pulse(), t0 + q*b, 0, .22)
    if bar % 8 in (6, 7): add(piano(hi[2] + 12, 3), t0 + 2*b, .3, .1)
x = L[:N].copy(); x[:len(L)-N] += L[N:]; e = np.zeros_like(x)
for d, g in ((.037,.2),(.061,.17),(.097,.14),(.149,.11),(.223,.08)): e += np.roll(x[:, ::-1], int(d*SR), axis=0) * g
x = np.tanh((x + e) * .9); x = x/np.abs(x).max()*.7
w = wave.open('assets/music/bed/presentation.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); print('loop', round(N/SR,1), 's')
