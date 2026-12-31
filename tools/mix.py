#!/usr/bin/env python3
"""Whole soundtrack from the built film: mix.py OUT.wav. Every voice clip is levelled the same, music ducks under speech, theme from edit/stings.json."""
import json, re, subprocess, sys, os, wave
import numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SR = 48000
at = lambda tag, k: (re.search(rf'{k}="([^"]*)"', tag) or [0, None])[1]
ix = open('index.html').read(); total = float(re.search(r'id="root"[^>]*data-duration="([\d.]+)"', ix)[1]); N = int(round(total * SR))
st = {m[1]: float(m[2]) for m in re.finditer(r'<div id="(\w+)" data-comp[^>]*data-start="([\d.]+)"', ix)}; CM = json.load(open('edit/cutmap.json')); S = json.load(open('edit/stings.json'))
def load(f, a=0, d=None):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), *(['-t', str(d)] if d else []), '-i', f, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True); return np.frombuffer(r.stdout, 'f4').reshape(-1, 2).copy()
def fade(x, a, b):
    a, b = int(a * SR), int(b * SR); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]; return x
def add(bus, x, t):
    i = int(round(t * SR)); x = x[:N - i]; bus[i:i + len(x)] += x
def level(x):   # loudness of the talking parts only
    n = SR // 10; p = (x[:len(x) // n * n].mean(1) ** 2).reshape(-1, n).mean(1); p = np.sort(p)[len(p) // 2:]; return 10 * np.log10(p.mean() + 1e-12)
db = lambda v: 10 ** (v / 20); V, M, F = (np.zeros((N, 2), 'f4') for _ in range(3))
st.pop('root', None)
for sc, t in st.items():
    for tag in re.findall(r'<video[^>]*data-has-audio="true"[^>]*>', open(f'compositions/{sc}.html').read()):
        x = load(at(tag, 'src'), float(at(tag, 'data-media-start')), float(at(tag, 'data-duration'))); fun = 'meme_' in tag; g = -25 - level(x) if fun else np.clip(-19 - level(x), -12, 14); add(F if fun else V, fade(x, .1, .4) * db(g) if fun else x * db(g), t + float(at(tag, 'data-start'))); print(f'{sc:4} {at(tag, "src")[15:]:16} {g:+.1f} dB')
for tag in re.findall(r'<audio id="sfx[^>]*>', ix): add(F, load(at(tag, 'src'), 0, float(at(tag, 'data-duration'))) * float(at(tag, 'data-volume')) * db(-7), float(at(tag, 'data-start')))
n = SR // 50; e = np.sqrt((V[:N // n * n].mean(1) ** 2).reshape(-1, n).mean(1)); on = (e > db(-38)).astype('f4'); on = np.convolve(np.pad(on, (20, 20)), np.ones(41), 'valid') > 0   # 0.4 s before and after speech
g = np.repeat(np.convolve(np.pad(on.astype('f4'), (12, 12), 'edge'), np.ones(25) / 25, 'valid'), n); duck = np.pad(g, (0, N - len(g)), 'edge')[:, None].astype('f4')
B = S['bed']
for k, m in enumerate(B):
    if not m['file']: continue   # that scene has its own sound
    a, b = st[m['from']], st[B[k + 1]['from']] if k + 1 < len(B) else total; x = load(m['file'], m.get('at', 0), m.get('dur')); x *= db(-27.5 + m.get('gain', 0) - level(x)); add(M, fade(np.tile(x, (int((b - a) * SR / len(x)) + 1, 1))[:int((b - a) * SR)], 1, 1), a)
M *= 1.35 - .6 * duck; T = np.zeros_like(M); hush = np.ones((N, 1), 'f4')
for m in S['theme']:
    t = st[m['scene']] + sum(CM[k]['dur'] for k in m.get('after', [])) + m['plus']; assert m['scene'] in ('A1', 'E6') or m['dur'] <= 4
    x = load(S['file'], m['from'], m['dur']); add(T, fade(x * db(-20 - level(x) + m['gain']), .03, .6), t); hush[int(t * SR):int((t + m['dur']) * SR)] = 0
T *= 1 - .72 * duck; w = SR // 5; c = np.cumsum(np.pad(hush[:, 0], (w // 2 + 1, w // 2), 'edge'), dtype='f8'); M *= ((c[w:] - c[:-w]) / w)[:N, None].astype('f4')
for a, b in ((60, 75), (330, 345), (520, 535)): i, j = a*SR, b*SR; print(f'music under speech at {a} s: {level(M[i:j]) - level(V[i:j]):.1f} dB')
x = V + M + T + F; raw = sys.argv[1] + '.f32'; x.tofile(raw)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw, '-af', 'acompressor=threshold=-20dB:ratio=2:attack=8:release=160:makeup=4dB,alimiter=limit=0.84:level=0', '-c:a', 'pcm_s16le', sys.argv[1]], check=True); os.remove(raw)
