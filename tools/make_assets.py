"""Paper texture and sound effects, all synthesised here (no licence needed)."""
import numpy as np, wave
from PIL import Image, ImageFilter
rng = np.random.default_rng(6)
def paper(path, base, amp):
    h, w = 1080, 1920
    fine = rng.normal(0, 1, (h, w))
    blot = np.array(Image.fromarray((rng.random((27, 48)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), float) / 255 - .5
    fib = np.array(Image.fromarray(np.clip(rng.normal(128, 60, (h, w)), 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6)), float) - 128
    y, x = np.mgrid[0:h, 0:w]
    vig = -(((x / w - .5) ** 2 + (y / h - .5) ** 2) * 2) ** 1.5
    n = fine * amp * .5 + blot * amp * 3 + fib * amp * .12 + vig * amp * 9
    Image.fromarray(np.clip(np.array(base)[None, None] + n[..., None], 0, 255).astype('uint8')).save(path, quality=90)
paper('assets/img/paper.jpg', (243, 233, 220), 3)
paper('assets/img/dark.jpg', (30, 18, 12), 2)
SR = 44100
def save(name, x, peak=.8):
    x = x / np.abs(x).max() * peak
    with wave.open(f'assets/sfx/{name}.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
def lp(x, a):
    y = np.zeros_like(x); s = 0
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y
t = np.arange(int(.55 * SR)) / SR
save('stamp', np.sin(2*np.pi*(70*t + 6*np.exp(-t*30))) * np.exp(-t*13) + .5*lp(rng.normal(0, 1, t.size), .25) * np.exp(-t*45))
x = np.zeros(int(1.7 * SR))
for k in range(12):
    n = int(.06 * SR); i = int((.02 + k * .125 + rng.uniform(-.015, .015)) * SR); i = max(i, 0); tt = np.arange(n) / SR
    x[i:i+n] += (lp(rng.normal(0, 1, n), .6) * np.exp(-tt * 130) + .4 * np.sin(2*np.pi*rng.uniform(1500, 2100)*tt) * np.exp(-tt * 160)) * rng.uniform(.7, 1)
save('typing', x, .5)
t = np.arange(int(.45 * SR)) / SR; nz = rng.normal(0, 1, t.size)
save('whoosh', (lp(nz, .3) - lp(nz, .04)) * np.sin(np.pi * t / .45) ** 2, .4)
t = np.arange(int(.6 * SR)) / SR; nz = rng.normal(0, 1, t.size)
save('pencil', (nz - lp(nz, .35)) * (.35 + .65 * np.abs(np.sin(2*np.pi*5.5*t))) * np.minimum(1, (.6 - t) * 12), .16)
t = np.arange(int(.16 * SR)) / SR
save('paper', (lp(rng.normal(0, 1, t.size), .5)) * np.exp(-t * 32), .35)
t = np.arange(int(.14 * SR)) / SR
save('pop', np.sin(2*np.pi*(420*t + 1900*t*t)) * np.exp(-t*26), .45)
t = np.arange(int(.5 * SR)) / SR
save('boing', np.sin(2*np.pi*(190*t + 7*np.sin(2*np.pi*9*t)*np.exp(-t*4))) * np.exp(-t*7), .5)
t = np.arange(int(1.1 * SR)) / SR
save('dun', sum(np.sin(2*np.pi*f*t) / k for k, f in enumerate((98, 116.5, 139, 196), 1)) * np.exp(-t*3.2) * np.minimum(1, t*200), .6)
