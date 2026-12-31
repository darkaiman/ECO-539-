#!/usr/bin/env python3
"""Original lo-fi cafe loop, synthesised here (no samples, no licence needed) -> assets/music/kopi_lofi.wav"""
import numpy as np, wave, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); os.makedirs('assets/music', exist_ok=True)
SR = 44100; BPM = 78; b = 60 / BPM; BARS = 32; N = int(BARS * 4 * b * SR); R = np.random.default_rng(6)
L = np.zeros((N + SR * 4, 2)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(x, t, pan=0, g=1):
    i = int(t * SR); L[i:i + len(x), 0] += x * g * (1 - max(0, pan)); L[i:i + len(x), 1] += x * g * (1 + min(0, pan))
def keys(m, d, v=1):   # soft electric piano
    t = np.arange(int((d + .8) * SR)) / SR; f = hz(m); wob = 1 + .0016 * np.sin(2 * np.pi * .7 * t + m)
    e = np.exp(-t * 1.5) * np.minimum(1, t / .012) * np.clip((d + .8 - t) / .6, 0, 1); ph = 2 * np.pi * f * np.cumsum(wob) / SR
    return v * e * (np.sin(ph + 1.1 * np.exp(-t * 5) * np.sin(ph * 2)) + .18 * np.sin(ph * 2) * np.exp(-t * 3))
def bass(m, d):
    t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * hz(m) * t) * np.minimum(1, t / .02) * np.exp(-t * 1.1) * np.clip((d - t) / .08, 0, 1)
def noise(d, k, hp): 
    t = np.arange(int(d * SR)) / SR; x = R.normal(size=len(t)); x = np.diff(x, prepend=0) if hp else np.convolve(x, np.ones(12) / 12, 'same'); return x * np.exp(-t * k)
def kick():
    t = np.arange(int(.35 * SR)) / SR; return np.sin(2 * np.pi * (46 * t + 5 * (1 - np.exp(-t * 28)))) * np.exp(-t * 9)
CH = [([57, 60, 64, 67, 71], 45), ([62, 65, 69, 72, 76], 38), ([55, 59, 62, 65, 69], 43), ([60, 64, 67, 71, 74], 36), ([65, 69, 72, 76], 41), ([64, 67, 71, 74], 40), ([62, 65, 69, 72], 38), ([56, 62, 64, 71], 40)]
MEL = [76, 79, 81, 84, 83, 79, 76, 74, 72, 74, 76, 79]
for bar in range(BARS):
    t0 = bar * 4 * b; c, bs = CH[bar % 8]
    for h, v in ((0, 1), (1.5, .55), (2.75, .6)):
        for j, m in enumerate(c): add(keys(m, 1.6 * b, .16 * v), t0 + h * b + j * .012 + R.uniform(0, .008), (j - 2) * .12)
    add(bass(bs, 1.7 * b), t0, 0, .42); add(bass(bs + (7 if bar % 2 else 0), 1.1 * b), t0 + 2.5 * b, 0, .34)
    if bar % 16 >= 2:
        for q in (0, 2.5): add(kick(), t0 + q * b, 0, .5)
        for q in (1, 3): add(noise(.16, 26, False), t0 + q * b + .012, .05, .42)
        for q in range(8): add(noise(.05, 90, True), t0 + (q * .5 + (.09 if q % 2 else 0)) * b, .3, .035 if q % 2 else .055)
    if bar % 8 in (2, 3, 6, 7):
        for q in (0, .75, 1.5, 3): 
            if R.random() < .75: add(keys(MEL[R.integers(len(MEL))], .9 * b, .11), t0 + q * b, -.25)
x = L[:N].copy(); x[:len(L) - N] += L[N:]   # tail wraps round, so the loop has no seam
F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(N, 1 / SR)[:, None]; F *= 1 / np.sqrt(1 + (f / 3800) ** 4); x = np.fft.irfft(F, N, axis=0)
x += (R.random((N, 1)) > .99994) * R.normal(size=(N, 1)) * .1    # vinyl dust
x = np.tanh(x / np.abs(x).max() * 1.5); x = x / np.abs(x).max() * .7
w = wave.open('assets/music/kopi_lofi.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); print('loop', round(N / SR, 1), 's')
