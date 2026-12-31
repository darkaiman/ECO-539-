"""Match graphs 2 and 5 to Aiman's reference graphs. Run once after sync_drawing.py D2 and D3c.
G2: the J (M/Py = 20/10) label, in the group's own strokes, and the JK / JK" legend stay on the second drawing; the undo moment (blank page) is skipped.
G5: the points 18, 6 and 2 sit at 18, 6 and 2 on the drawn scale. The ruler part is replaced by the same lines drawing themselves."""
import cv2, numpy as np, subprocess, os
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); D = 'assets/drawings/'
def read(p):
    c = cv2.VideoCapture(p); F = []
    while (z := c.read())[0]: F.append(z[1])
    return F
def write(p, F):
    h, w = F[0].shape[:2]; o = p + '.new.mp4'
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-g', '30', '-pix_fmt', 'yuv420p', o], stdin=subprocess.PIPE)
    for f in F: e.stdin.write(f.tobytes())
    e.stdin.close(); assert e.wait() == 0; os.replace(o, p)
still = lambda n, f: cv2.imwrite(D + n + '.png', cv2.resize(f, (1218 * 2, 806 * 2), interpolation=cv2.INTER_CUBIC))

# ---- G2
P = D + 'synced/D2.mp4'; F = read(P); J = F[506]
ink = lambda a: np.clip((150 - a.max(2).astype('f4')) / 90, 0, 1)   # how black, 0 to 1
al = np.zeros(J.shape[:2], 'f4')
def paste(x0, y0, x1, y1, X, Y):
    q = ink(J[y0:y1, x0:x1]); al[Y:Y + y1 - y0, X:X + x1 - x0] = np.maximum(al[Y:Y + y1 - y0, X:X + x1 - x0], q)
DX, DY = 56, -23; paste(203, 164, 453, 216, 203 + DX, 164 + DY); paste(402, 168, 421, 198, 455 + DX, 171 + DY); paste(381, 21, 396, 60, 477 + DX, 162 + DY)   # the last 0 and bracket: their own
im = Image.new('L', (1218, 806), 0); d = ImageDraw.Draw(im); ft = ImageFont.truetype(FONT, 46) if (FONT := next((os.path.join(r, f) for r, _, fs in os.walk('.') for f in fs if 'aveat' in f and f.endswith(('.ttf', '.woff2'))), None)) else None
LEG = [((40, 15, 92), 'JK: both RM10', 100), ((20, 82, 118), 'JK": Luckin RM5', 148)]; L = []
for col, t, y in LEG:
    a = Image.new('L', im.size, 0); d = ImageDraw.Draw(a); d.line((800, y + 2, 850, y), fill=255, width=4); d.text((864, y), t, font=ft, fill=255, anchor='lm'); L.append((np.asarray(a, 'f4') / 255, col))
def g2(f):
    o = f.astype('f4'); a = al[..., None]; o = o * (1 - a) + 12 * a
    for m, c in L: o = o * (1 - m[..., None]) + np.array(c, 'f4') * m[..., None]
    return o.astype('u1')
F = [F[75] if 76 <= n < 125 else F[139] if 125 <= n < 139 else g2(f) if n >= 507 else f for n, f in enumerate(F)]
write(P, F); still('G2_budget', F[-1])

# ---- G5
P = D + 'synced/D3c.mp4'; F = read(P); R = F[-1]; T = R[255:760, 100:185]
yy, xx = np.mgrid[0:806, 0:1218]
g = min(np.arange(38, 46, .05), key=lambda p: np.abs(cv2.warpAffine(R, np.float32([[1, 0, -4 * p], [0, 1, 0]]), (1218, 806))[300:460, 700:900].astype('f4') - R[300:460, 700:900]).mean())
near = lambda p, q, r: (lambda t: np.hypot(xx - p[0] - t * (q[0] - p[0]), yy - p[1] - t * (q[1] - p[1])) < r)(np.clip(((xx - p[0]) * (q[0] - p[0]) + (yy - p[1]) * (q[1] - p[1])) / ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2), 0, 1))
box = lambda x0, y0, x1, y1: (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
O, A, B, C = (163, 735), (333, 480), (502, 294), (671, 272); M2, M3 = (502, 593), (671, 709); B_, M2_, M3_ = (502, 313), (502, 607), (671, 692)
print('grid', g)
def fix(f, lines=True, tu=1., mu=1., lab=True):   # f is already in the position of R
    sh = lambda k: cv2.warpAffine(f, np.float32([[1, 0, k * g], [0, 1, 0]]), (1218, 806), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP); bg = sh(7)   # empty paper, whole squares to the right
    f4 = f.astype('i2'); col = (f4.max(2) - f4.min(2) > 25) | (f4.max(2) < 120)
    Ls = [(box(485, 244, 520, 275), 18), (box(500, 538, 522, 574), 14), (box(662, 664, 694, 697), -17)]
    er = (near(A, B, 9) | near(B, C, 9) | near(A, M2, 9) | near(M2, M3, 9)) & (xx > 325) | box(488, 282, 516, 306) | box(655, 262, 688, 284) | box(490, 583, 514, 603) | box(660, 699, 682, 719); o = f.copy(); 
    if not lines: er |= near(O, A, 8) & (xx > 169) | box(650, 232, 690, 282) | box(300, 425, 342, 495)
    lm = [cv2.dilate((b & col).astype('u1'), np.ones((3, 3), 'u1')) for b, _ in Ls]
    er2 = er.copy()
    for m in lm: er2 |= m > 0
    if not lines:
        o[er2] = bg[er2]; q = near(O, A, 9) & (xx > 169) | box(300, 425, 345, 495); o[q] = sh(13)[q]; return o
    o[er2] = bg[er2]
    S = 16; pt = lambda p: tuple(int(round(v * S)) for v in p)
    TU, MU = (45, 12, 92), (235, 85, 15)
    o1 = o.copy()
    for im_, w in ((o, 2), (o1, 1)):
        for a, b, c in (((321, 498), A, TU), (A, B_, TU), (B_, C, TU), (A, M2_, MU), (M2_, M3_, MU)): cv2.line(im_, pt(a), pt(b), c, w, cv2.LINE_AA, 4)
    o = ((o.astype('u2') + o1) // 2).astype('u1')
    for p, c in ((B_, TU), (C, TU), (A, MU), (M2_, MU), (M3_, MU)): cv2.circle(o, pt(p), 9 * S // 2, c, -1, cv2.LINE_AA, 4)
    for m, (b, dy) in zip(lm, Ls):
        a = cv2.warpAffine(cv2.GaussianBlur(m.astype('f4'), (3, 3), 0), np.float32([[1, 0, 0], [0, 1, dy]]), (1218, 806))[..., None]; s = cv2.warpAffine(f, np.float32([[1, 0, 0], [0, 1, dy]]), (1218, 806)); o = np.where(a > .05, np.minimum(o, s), o).astype('u1')
    return o
N0 = 150; k0 = 360; last = None; out = F[:N0]
K = cv2.warpAffine(F[k0], np.float32([[1, 0, 0], [0, 1, 5]]), (1218, 806), borderMode=cv2.BORDER_REPLICATE); full = fix(K); clean = fix(K, False); dif = np.abs(full.astype('i2') - clean).max(2) > 12; bl = (full[..., 0].astype('i2') - full[..., 2] > 40); dif = cv2.dilate(dif.astype('u1'), np.ones((3, 3), 'u1')) > 0
low = near(A, M2_, 9) | near(M2_, M3_, 9) | box(495, 545, 530, 595) | box(655, 640, 700, 700); mu_ = dif & low & ~near(A, B_, 5); tu_ = dif & ~mu_
E = lambda a, b, n: 163 + (690 - 163) * np.clip((n - a) / (b - a), 0, 1)
for n in range(N0, k0):   # TU draws itself while it is explained, then MU
    o = clean.copy(); m = tu_ & (xx < E(160, 262, n)) if n >= 160 else tu_ & False; o[m] = full[m]; m = mu_ & (xx < 160 + E(284, 340, n) - 163) if n >= 284 else mu_ & False; o[m] = full[m]; out.append(o)
for n in range(842, 860): F[n] = F[841]   # the page flashes empty here
for n in range(k0, len(F)):
    f = F[n]; m = cv2.matchTemplate(f[:, 60:225], T, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(m); dx, dy = p[0] - 40, p[1] - 255
    if (dx, dy) != last: print(n, dx, dy, round(v, 3)); last = (dx, dy)
    assert v > .8, (n, v)
    if dx or dy: f = cv2.warpAffine(f, np.float32([[1, 0, -dx], [0, 1, -dy]]), (1218, 806), borderMode=cv2.BORDER_REPLICATE)
    f = fix(f); out.append(f)
write(P, out); still('G5_tu_mu', out[-1])
