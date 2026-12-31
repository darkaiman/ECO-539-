#!/usr/bin/env python3
"""Fit the drawing recording to the explanation, using edit/draw_sync.json.
Each step: "from"/"to" = seconds in the recording to play, "say" = second in the recording of the SPEECH when that line must be finished
(mapped through edit/cutmap.json, so it follows the cut), "src" = another recording for this step, "crop" = part of the screen to show, never through a label.
Faster than needed, it draws at a natural pace, then waits on the finished line."""
import json, subprocess, os, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
J = json.load(open('edit/draw_sync.json')); M = json.load(open('edit/cutmap.json')); SRC = J['_src']; os.makedirs('assets/drawings/synced', exist_ok=True); W, H = 1218, 806
def at(clip, s):
    for a, b, t, r in M[clip]['map']:
        if s < a: return t
        if s <= b: return t + (s - a) / r
    return M[clip]['dur']
def keep(a, b, src=None):
    """The step without the moments when the app's colour window is open (_skip, found by tools/find_popups.py)."""
    out = []
    for x, y in ([] if src else J['_skip']):   # a step with its own "src" is already chosen around the windows
        if y + .1 <= a or x - .1 >= b: continue
        if x - .1 > a: out.append((a, x - .1))
        a = y + .1
    return out + [(a, b)] if b > a else out
def one(sid):
    c = J[sid]; T = M[sid]['dur']; crop = c['crop']; t = 0; seg = []
    for k, p in enumerate(c['steps']):
        crop = p.get('crop', crop); end = at(sid, p['say']); L = sum(b - a for a, b in keep(p['from'], p['to'], p.get('src')))
        n = max(3, round(end * 30) - round(t * 30)); play = min(n / 30, L / c.get('maxslow', .7)); seg.append((p['from'], p['to'], play, n, crop, p.get('src'))); t += n / 30
    rest = round(T * 30) - round(t * 30)
    if rest > 0: a, b, pl, n, cr, l = seg[-1]; seg[-1] = (a, b, pl, n + rest, cr, l)
    inp = []; fc = ''
    for i, (a, b, play, n, (x, y, w, h), src) in enumerate(seg):
        inp += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', src or SRC]
        ks = keep(a, b, src); L = sum(q - p for p, q in ks); sel = '+'.join(f'between(t,{p-a:.3f},{q-a:.3f})' for p, q in ks)
        fc += f"[{i}:v]setpts=PTS-STARTPTS,select='{sel}',setpts=N/30/TB*{play/L:.6f},fps=30," + f'crop={w}:{h}:{x}:{y},scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=decrease,pad={W}:{H}:-1:-1:white,setsar=1,tpad=stop_mode=clone:stop_duration={n/30+1:.2f},trim=end_frame={n},setpts=PTS-STARTPTS[s{i}];'
    fc += ''.join(f'[s{i}]' for i in range(len(seg))) + f'concat=n={len(seg)}:v=1,format=yuv420p[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-g', '30', f'assets/drawings/synced/{sid}.mp4'], check=True)
    x, y, w, h = c['still']['crop']; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(c['still']['at']), '-i', c['still'].get('src', SRC), '-frames:v', '1', '-vf', f'crop={w}:{h}:{x}:{y}', f'assets/drawings/{c["still"]["name"]}.png'], check=True)
    print(f'{sid}: ' + ', '.join(f'{sum(z-y for y,z in keep(a,b,z_))/p:.1f}x' + (f'+{n/30-p:.0f}s' if n / 30 - p > .5 else '') for a, b, p, n, _, z_ in seg))
ids = [k for k in J if k[0] != '_' and (not sys.argv[1:] or k in sys.argv[1:])]
with ThreadPoolExecutor(2) as ex: list(ex.map(one, ids))
