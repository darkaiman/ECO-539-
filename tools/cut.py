#!/usr/bin/env python3
"""Long recording -> one tight clip per shot, from edit/cut.json. Long pauses go, speech speeds up a little, jump cuts get a small punch-in.
  python3 tools/cut.py            every clip whose settings changed
  python3 tools/cut.py C1 E1      only those
Writes assets/footage/<clip>.mp4, assets/transcripts/<clip>.json and edit/cutmap.json (source second -> clip second)."""
import json, subprocess, sys, os, hashlib
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
C = json.load(open('edit/cut.json')); W = json.load(open('edit/words.json')); SRC = C['_src']; want = sys.argv[1:]
MAP = json.load(open('edit/cutmap.json')) if os.path.exists('edit/cutmap.json') else {}
GRADE = {'none': '', 'in': 'eq=contrast=1.04:saturation=1.08:gamma=1.03', 'back': "curves=all='0/0 0.12/0.24 0.35/0.52 0.7/0.8 1/1',eq=saturation=1.12:contrast=1.03"}

def pieces(c):
    """[(in, out, rate, crop)] in source seconds, with silences longer than `gap` removed."""
    out = []; n = 0
    for g in c['segs']:
        a, b = g['a'], g['b']; rate = g.get('rate', c.get('rate', 1.06)); gap = g.get('gap', c.get('gap', .5)); runs = [[a, b]]
        if gap:
            ws = [w for w in W if a - .05 <= w['start'] and w['end'] <= b + .3]; runs = []
            for w in ws:
                s, e = max(a, w['start'] - .14), min(b, w['end'] + .2)
                if runs and s - runs[-1][1] < gap - .34: runs[-1][1] = max(runs[-1][1], e)
                else: runs.append([s, e])
            if ws: runs[0][0] = a; runs[-1][1] = b
        for s, e in runs:
            crop = list(g.get('crop') or c.get('crop') or [0, 0, 1920, 1080])
            if n % 2 and c.get('punch', 1) and not g.get('still'):   # punch in on the face at every other cut
                x, y, w, h = crop; k = 1.13; fx, fy = g.get('face', c.get('face', [x + w / 2, y + h * .35])); w2, h2 = w / k, h / k
                crop = [min(max(fx - (fx - x) / k, x), x + w - w2), min(max(fy - (fy - y) / k, y), y + h - h2), w2, h2]
            f = lambda v: round(v * 30) / 30
            if f(e) - f(s) > .05: out.append((f(s), f(e), rate, crop)); n += 1
    return out

def make(name):
    c = C[name]; key = hashlib.md5(json.dumps([c, [w for w in W if any(g['a'] - 1 < w['start'] < g['b'] + 1 for g in c['segs'])]]).encode()).hexdigest(); out = f'assets/footage/{name}.mp4'
    if not want and MAP.get(name, {}).get('key') == key and os.path.exists(out): return
    P = pieces(c); ow, oh = c.get('size', [1920, 1080]); inp = []; fc = ''; t = 0; m = []; tr = []
    for i, (a, b, r, (x, y, w, h)) in enumerate(P):
        d = (b - a) / r; n = round(d * 30); d = n / 30
        inp += ['-ss', f'{a:.3f}', '-t', f'{b - a + .2:.3f}', '-i', SRC]
        fc += (f'[{i}:v]setpts=(PTS-STARTPTS)/{r},fps=30,trim=end_frame={n},crop={w:.0f}:{h:.0f}:{x:.0f}:{y:.0f},scale={ow}:{oh}:flags=lanczos,setsar=1[v{i}];'
               f'[{i}:a]atempo={r},apad,atrim=0:{d:.5f},afade=t=in:d=0.015,afade=t=out:st={max(0, d - .02):.4f}:d=0.02{",volume=0" if c.get("mute") else ""},aresample=48000,aformat=channel_layouts=stereo[a{i}];')
        m.append([a, b, round(t, 3), r])
        for q in W:
            if a <= (q['start'] + q['end']) / 2 < b: tr.append(dict(text=q['text'], start=round(t + max(0, q['start'] - a) / r, 3), end=round(t + min(b - a, q['end'] - a) / r, 3)))
        t += d
    g = GRADE[c.get('grade', 'in')]
    fc += ''.join(f'[v{i}][a{i}]' for i in range(len(P))) + f'concat=n={len(P)}:v=1:a=1[v][a0x];[v]{g + "," if g else ""}format=yuv420p[vo];' + ('[a0x]anull[ao]' if c.get('mute') else f'[a0x]highpass=f=85,afftdn=nr={c.get("nr", 14)}:nf=-32,equalizer=f=3200:t=q:w=1.1:g=2,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160,loudnorm=I=-16:TP=-1.5:LRA=9[ao]')
    subprocess.run(['nice', 'ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-g', '30', '-threads', '2', '-movflags', '+faststart', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', out], check=True)
    if not c.get('mute'): json.dump(tr, open(f'assets/transcripts/{name}.json', 'w'), ensure_ascii=False)
    MAP[name] = dict(key=key, dur=round(t, 3), map=m); print(f'{name}: {t:.1f}s from {len(P)} pieces', flush=True)

names = [n for n in C if n[0] != '_' and (not want or n in want)]
with ThreadPoolExecutor(3) as ex: list(ex.map(make, names))
for n in [n for n in MAP if n not in C]: del MAP[n]
json.dump(MAP, open('edit/cutmap.json', 'w'), indent=0)
print('total', round(sum(MAP[n]['dur'] for n in MAP), 1))
