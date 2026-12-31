#!/usr/bin/env python3
"""List when the drawing app's colour window is open, in a recording (file, start, end). Neutral dark grey never appears in the drawings."""
import subprocess, sys, numpy as np
f, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); W, H, F = 320, 180, 10; crop = sys.argv[4] if len(sys.argv) > 4 else ''
r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', f, '-vf', f'fps={F}:round=down,{crop}scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
x = np.frombuffer(r, np.uint8).reshape(-1, H, W, 3).astype(int); m = x.mean(3); s = x.max(3) - x.min(3)
bad = (((m > 45) & (m < 170) & (s < 26)).mean((1, 2)) > .055); out = []; st = None
for i, v in enumerate(list(bad) + [False]):
    if v and st is None: st = i
    if not v and st is not None: out.append(f'{a + st/F:.1f}-{a + i/F:.1f}'); st = None
print(f.split('/')[-1], ' '.join(out) or 'clean')
