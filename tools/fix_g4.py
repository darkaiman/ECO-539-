#!/usr/bin/env python3
"""Graph 4: point A must touch KM (Aiman's reference graph). In the new recording KM was redrawn further right and A stayed behind.
From the moment KM is redrawn, A's own curve, dot, dashes and tick move to where KM meets the PCC. Same strokes, only moved.
Run once after `tools/sync_drawing.py D3b` (needs opencv)."""
import cv2, numpy as np, subprocess, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); P = 'assets/drawings/synced/D3b.mp4'; Q = 'assets/drawings/G4_pcc_demand.png'
DX, DY, G = 50, -30, 81.15
FROM, TO = 693, 880   # synced frames: KM redrawn, after the PCC part
CURVE = np.array([(232, 555), (231, 600), (236, 645), (252, 690), (272, 727), (300, 768), (330, 806), (360, 830), (410, 862), (466, 886)])
def fix(img):   # img at 1726 x 1142
    im = img.astype('f4'); H, W = im.shape[:2]; b, g, r = cv2.split(im); yy, xx = np.mgrid[0:H, 0:W]
    box = lambda x0, y0, x1, y1: (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
    band = np.zeros((H, W), 'u1'); cv2.polylines(band, [CURVE], False, 1, 30); red = (band > 0) & (r - np.maximum(b, g) > 45); blue = b - r > 45
    dot = box(260, 714, 286, 742) & (blue | red); lab = box(284, 668, 316, 712) & blue; dash = box(260, 738, 284, 972) & blue & ~red; tick = box(266, 981, 284, 1000) & (im.mean(2) < 150)
    A = red | dot | lab | dash | tick; M = cv2.dilate(A.astype('u1'), np.ones((7, 7), 'u1')) > 0; M &= ~box(0, 966, W, 981)
    ys, xs = np.where(M); k = np.ceil((1180 - xs) / G); j = np.where(ys > 860, -4, 0)   # same place in an empty grid square
    bg = im.copy(); s = cv2.remap(im, (xs + k * G).astype('f4').reshape(1, -1), (ys + j * G).astype('f4').reshape(1, -1), cv2.INTER_LINEAR)[0]; bg[ys, xs] = s
    lay = bg.copy(); dark = (im.max(2) < 70) & ~M
    def L(p, q, c, w): cv2.line(lay, tuple(int(round(v * 16)) for v in p), tuple(int(round(v * 16)) for v in q), c, w, cv2.LINE_AA, 4)
    for x1 in (545, 647):   # KM and KM": the parts that were under the old curve, on a line fitted to the drawn one
        d = np.abs(xx - (107 + (yy - 432) * (x1 - 107) / 543)); q = dark & (d < 7) & box(150, 480, 640, 940); c = np.polyfit(yy[q], xx[q], 1); L((np.polyval(c, 480), 480), (np.polyval(c, 940), 940), (8, 8, 8), 4)
    L((360, 824), (361, 858), (240, 80, 20), 5); L((463, 880), (464, 920), (240, 80, 20), 5)
    pcc = False; pu = (r - g > 25) & (b - g > 15) & (im.mean(2) < 170) & ~M; l, q = pu & box(215, 700, 262, 750), pu & box(284, 690, 335, 725)
    if l.sum() > 60 and q.sum() > 60:
        pcc = True; w = l | q; c = np.polyfit(xx[w], yy[w], 2); v = np.arange(225, 330); lay2 = lay.copy(); cv2.polylines(lay2, [np.round(np.stack([v, np.polyval(c, v)], 1) * 16).astype('i4')], False, (70, 15, 90), 3, cv2.LINE_AA, 4); lay = lay2
    bg[M] = np.minimum(bg, lay)[M]; bg[958:1003, 256:292] = im[958:1003, 418:454]
    out = bg
    def put(m, dx, dy, col):
        nonlocal out
        m = cv2.morphologyEx(m.astype('u1'), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)) if col == RED else np.ones((3, 3), 'u1'))
        a = cv2.warpAffine(np.clip(cv2.GaussianBlur(m.astype('f4'), (5, 5), 1.1) * 1.8 - .7, 0, 1), np.float32([[1, 0, dx], [0, 1, dy]]), (W, H))[..., None]; out = out * (1 - a) + np.array(col, 'f4') * a
    RED, BLUE = (0, 32, 250), (250, 75, 5)
    put(tick, DX, 0, (8, 8, 8)); put(dash, DX, 0, BLUE); put(dash & box(0, 738, W, 770), DX, -30, BLUE); put(red, DX, DY, RED); put(dot, DX, DY, BLUE); put(lab, -12, 52, BLUE)
    return np.clip(out, 0, 255).astype('u1')
if __name__ == '__main__':
    s = cv2.imread(Q); still = s.copy(); cv2.imwrite(Q, fix(s))
    if len(sys.argv) > 1: sys.exit()   # still only
    c = cv2.VideoCapture(P); F = []
    while (z := c.read())[0]: F.append(z[1])
    h, w = F[0].shape[:2]; f_ = w / still.shape[1]; T = cv2.resize(still, (w, round(still.shape[0] * f_)), interpolation=cv2.INTER_AREA)[260:350, 25:260]; out = P + '.new.mp4'; last = None
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-g', '30', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for n, f in enumerate(F):
        if FROM <= n < TO:
            m = cv2.matchTemplate(f, T, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(m); dy = p[1] - 260; dx = p[0] - 25
            if v < .8 and n > 830: TO = n; print('until', n); e.stdin.write(f.tobytes()); continue   # the demand curve starts
            if (dx, dy) != last: print(n, dx, dy, round(v, 2)); last = (dx, dy)
            assert v > .8
            A = np.float32([[1 / f_, 0, -dx / f_], [0, 1 / f_, -dy / f_]]); up = cv2.warpAffine(f, A, (still.shape[1], still.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); new = fix(up)
            ch = cv2.dilate((np.abs(new.astype('i2') - up).max(2) > 6).astype('u1'), np.ones((5, 5), 'u1')).astype('f4'); B = cv2.invertAffineTransform(A)
            sm = cv2.warpAffine(cv2.GaussianBlur(new, (3, 3), .6), B, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(ch, B, (w, h))[..., None]; f = np.clip(f * (1 - a) + sm * a, 0, 255).astype('u1')
        e.stdin.write(f.tobytes())
    e.stdin.close(); assert e.wait() == 0; os.replace(out, P)
