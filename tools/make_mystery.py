#!/usr/bin/env python3
"""Original sneaky detective bed, synthesised here (no samples; not the Pink Panther tune) -> assets/music/bed/misteri.wav"""
import numpy as np, wave, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); os.makedirs('assets/music/bed', exist_ok=True)
SR = 48000; BPM = 96; b = 60 / BPM; BARS = 32; N = int(BARS * 4 * b * SR); R = np.random.default_rng(39); L = np.zeros((N + SR * 5, 2)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(x, t, pan=0., g=1.): i = int(t * SR); L[i:i+len(x), 0] += x * g * (1 - max(0, pan)); L[i:i+len(x), 1] += x * g * (1 + min(0, pan))
def bass(m, d):   # plucked upright bass
    t = np.arange(int((d + .12) * SR)) / SR; f = hz(m); return sum(np.sin(2*np.pi*f*k*t) * np.exp(-t*(2.2+1.9*k)) / k**1.25 for k in range(1, 7)) * np.minimum(1, t/.006) * np.clip((d+.12-t)/.1, 0, 1)
def vibes(m, d=2.2):
    t = np.arange(int(d * SR)) / SR; f = hz(m); return (np.sin(2*np.pi*f*t) + .28*np.sin(2*np.pi*f*4*t)*np.exp(-t*7)) * np.exp(-t*1.9) * np.minimum(1, t/.004) * (1 + .22*np.sin(2*np.pi*5.2*t)) * np.clip((d-t)/.2, 0, 1)
def nz(d, k, lo, hi):
    n = int(d*SR); F = np.fft.rfft(R.normal(size=n)); f = np.fft.rfftfreq(n, 1/SR); F[(f < lo) | (f > hi)] = 0; x = np.fft.irfft(F, n); return x / np.abs(x).max() * np.exp(-np.arange(n)/SR*k)
WALK = [[38,41,45,44],[43,46,45,41],[38,45,48,47],[46,45,43,40],[38,36,34,33],[43,41,40,38],[40,46,45,43],[45,44,43,40]]
CH = [(65,69,72,76),(65,70,74,77),(65,69,72,76),(62,65,69,73),(65,69,72,76),(65,70,74,77),(64,67,70,74),(61,67,70,77)]
LICK = [[(0,81),(.67,80),(1,81),(2.67,77)],[(1,74),(1.67,76),(2,77),(3,73)],[(.67,69),(1,70),(1.67,69),(2,65)],[(2,85),(2.67,84),(3,81)]]
for bar in range(BARS):
    t0 = bar*4*b; k = bar % 8
    for q, m in enumerate(WALK[k]): add(bass(m, .92*b), t0+q*b+R.uniform(0,.008), 0, .55)
    if R.random() < .4: add(bass(WALK[k][3]+1, .25*b), t0+3.67*b, 0, .3)
    for q in (1, 3): add(nz(.09, 55, 1400, 5200), t0+q*b, .12, .16)          # finger snap
    for q in (0, 1, 1.67, 2, 3, 3.67): add(nz(.12, 34, 6500, 15000), t0+q*b, -.3, .035)
    if bar % 2 == 0:
        for j, m in enumerate(CH[k]): add(vibes(m, 2.6), t0+(.67*b)+j*.018, (j-1.5)*.22, .075)
    if bar % 4 == 3 and bar % 16 != 15:
        for q, m in LICK[(bar//4) % 4]: add(vibes(m, 1.5), t0+q*b, .35, .12)
x = L[:N].copy(); x[:len(L)-N] += L[N:]
e = np.zeros_like(x)
for d, g in ((.031,.2),(.047,.17),(.073,.14),(.109,.1),(.163,.07)): e += np.roll(x[:, ::-1], int(d*SR), axis=0) * g   # small room
x = np.tanh((x+e)*1.1); x = x/np.abs(x).max()*.7
w = wave.open('assets/music/bed/misteri.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); print('loop', round(N/SR,1), 's')
