#!/usr/bin/env python3
"""Fit the drawing recording to the explanation, using edit/draw_sync.json.
Each step: "say" = second in the scene when the line must be FINISHED, "draw" = second in the recording when it is finished.
Between steps the recording is sped up or slowed; faster than needed, it draws at maxslow then waits on the finished line."""
import json, subprocess, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
J = json.load(open('edit/draw_sync.json')); SH = json.load(open('edit/shots.json')); os.makedirs('assets/drawings/synced', exist_ok=True)
for sid, c in J.items():
    if sid[0] == '_': continue
    src = next((p for p in (f'assets/drawings/proxy/{c["file"]}.mp4', f'assets/drawings/{c["file"]}.mp4') if os.path.exists(p)), None)
    if not src: print(f'{sid}: {c["file"]} not here yet'); continue
    D = SH[sid]['dur']; t, d = 0, c.get('from', 0); seg = []
    for p in c['steps']:
        T, L = p['say'] - t, p['draw'] - d
        assert T > 0 and L > 0, f'{sid}: steps must go forward ({p})'
        play = min(T, L / c.get('maxslow', .6)); seg.append((d, p['draw'], play, T)); t, d = p['say'], p['draw']
    if D > t: seg.append((d - .05, d, .05, D - t))
    fc = ''
    for i, (a, b, play, T) in enumerate(seg):
        fc += f'[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{play/(b-a):.6f},fps=30,tpad=stop_mode=clone:stop_duration={T+1:.3f},trim=0:{T:.4f},setpts=PTS-STARTPTS[s{i}];'
    fc += ''.join(f'[s{i}]' for i in range(len(seg))) + f'concat=n={len(seg)}:v=1[v]'
    out = f'assets/drawings/synced/{sid}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', '-g', '30', '-pix_fmt', 'yuv420p', out], check=True)
    print(f'{sid}: ' + ', '.join(f'{(b-a)/p:.1f}x' + (f' +{T-p:.1f}s hold' if T - p > .1 else '') for a, b, p, T in seg))
