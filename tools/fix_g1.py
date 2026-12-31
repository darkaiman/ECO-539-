#!/usr/bin/env python3
"""Graph 1: put the Y-axis numbers right, as Aiman asked (his reference: 12, 8, 5, 3, 2 with 0 at the origin).
The drawing had 8, 5, 3, 2, 0. The new numbers are the group's own handwritten digits from the same drawing. Points A to E are added on the curve when they are said.
The page-scroll frames near the end become a wipe to the finished page. Nothing else changes. Run once after `tools/sync_drawing.py D1` (needs opencv, pillow, fonttools, brotli)."""
import cv2, numpy as np, subprocess, os, io
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); P = 'assets/drawings/synced/D1.mp4'
c = cv2.VideoCapture(P); F = []
while (r := c.read())[0]: F.append(r[1])
g = lambda f: cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); CLEAN, FULL = F[547], F[600]   # before and after the numbers are written
X0, X1, Y0, Y1 = 66, 100, 224, 490
OLD = {'8': (228, 258), '5': (347, 376), '3': (407, 436), '2': (443, 463), '0': (466, 487)}
def digit(y0, y1, x0, x1):   # ink only, tight box
    a = np.clip((g(FULL)[y0:y1, x0:x1].astype('f4') - 25) / 125, 0, 1); ink = a < .6; r = np.where(ink.any(1))[0]; q = np.where(ink.any(0))[0]
    return a[max(r[0] - 1, 0):r[-1] + 2, max(q[0] - 1, 0):q[-1] + 2]
D = {k: digit(*OLD[k], 72, 99) for k in '8532'}; D['1'] = digit(540, 566, 184, 202)
NEW = [('8', ['1', '2'], 243), ('5', ['8'], 361), ('3', ['5'], 421), ('2', ['3'], 451), ('0', ['2'], 475)]   # which old number stood there, what belongs there, centre
T = g(FULL)[140:300, 150:262]; PTS = [('A', 194, 237), ('B', 281, 359), ('C', 369, 421), ('D', 457, 459), ('E', 544, 469)]; SAY = 494   # frame when the curve is finished, as "from A to E" is said
b_ = io.BytesIO(); ft = TTFont('assets/fonts/caveat-latin-700.woff2'); ft.flavor = None; ft.save(b_); FONT = ImageFont.truetype(io.BytesIO(b_.getvalue()), 44 * 3)
def points(f, n, dx, dy):
    im = Image.new('RGBA', (f.shape[1] * 3, f.shape[0] * 3)); d = ImageDraw.Draw(im); k = 0
    for i, (l, x, y) in enumerate(PTS):
        if n < (547 if l == 'E' else SAY + i * 4): break   # E waits until the ruler has moved away
        x, y, k = (x + dx) * 3, (y + dy) * 3, k + 1; d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(46, 110, 30, 255)); d.text((x + (30 if l != 'E' else -24), y - (24 if l != 'E' else 40)), l, font=FONT, fill=(196, 30, 42, 255), anchor='ls')
    if not k: return f
    a = np.asarray(im.resize((f.shape[1], f.shape[0]), Image.LANCZOS)).astype('f4'); m = a[..., 3:] / 255; return np.clip(f * (1 - m) + a[..., 2::-1] * m, 0, 255).astype('u1')
def fix(f):
    r = cv2.matchTemplate(g(f)[100:360, 130:282], T, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); dx, dy = p[0] - 20, p[1] - 40
    assert v > .8 and dy >= 0, (v, dy)
    G = g(f); on = [(G[a + dy:b + dy, 72 + dx:99 + dx] < 90).sum() > 12 for a, b in (OLD[k] for k, *_ in NEW)]
    if not any(on): return f, (dx, dy, '')
    q = CLEAN[Y0:Y1, X0:X1].astype('f4')
    for (o, ds, cy), here in zip(NEW, on):
        if not here: continue
        x = 97
        for d in reversed(ds):
            a = D[d]; h, w = a.shape; x -= w; y = cy - h // 2; q[y - Y0:y - Y0 + h, x - X0:x - X0 + w] *= a[..., None]; x -= 2
    f = f.copy(); f[Y0 + dy:Y1 + dy, X0 + dx:X1 + dx] = np.clip(q, 0, 255); return f, (dx, dy, ''.join(str(int(b)) for b in on))
for n in range(813, 833):   # the app scrolled here
    x = int(F[0].shape[1] * (n - 812) / 21); F[n] = F[812].copy(); F[n][:, :x] = F[833][:, :x]
out = P + '.new.mp4'; h, w = F[0].shape[:2]
e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-g', '30', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE); last = None
for n, f in enumerate(F):
    if n >= SAY:
        f, s = fix(f) if n >= 547 else (f, (0, 0, "")); f = points(f, n, *s[:2])
        if s != last: print(n, s); last = s
    e.stdin.write(f.tobytes())
e.stdin.close(); assert e.wait() == 0; os.replace(out, P)
s = cv2.imread('assets/drawings/G1_ic.png'); k = s.shape[1] / w; dy = last[1]; a, b, x, y = [round(v * k) for v in (Y0 + dy, Y1 + dy, X0, X1)]
s[a:b, x:y] = cv2.resize(f[Y0 + dy:Y1 + dy, X0:X1], (y - x, b - a), interpolation=cv2.INTER_CUBIC)
PTS = [(l, x * k, (y + dy) * k) for l, x, y in PTS]; s = points(s, 9999, 0, 0); cv2.imwrite('assets/drawings/G1_ic.png', s)
