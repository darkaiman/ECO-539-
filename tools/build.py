#!/usr/bin/env python3
"""Build index.html + compositions/ from edit/*.json, data.json and whatever footage exists.
  python3 tools/build.py            whole film
  python3 tools/build.py --part C   one part only (faster preview)"""
import json, os, sys, glob, re, argparse
sys.path.insert(0, os.path.dirname(__file__))
from kit import *
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ap = argparse.ArgumentParser(); ap.add_argument('--part'); A = ap.parse_args()
D = json.load(open('data.json')); CM = json.load(open('edit/cutmap.json')); SH = {n: {'src': n, 'in': 0, 'dur': m['dur'], **json.load(open('edit/shots.json')).get(n, {})} for n, m in CM.items()}; SH.update({n: s for n, s in json.load(open('edit/shots.json')).items() if n not in CM and isinstance(s, dict)}); CLIPS = json.load(open('clips.json'))
MEM = D['members']; rm = lambda v: f'RM{v:.2f}'

def find(name, folder='assets/footage'):
    for f in (f'{folder}/proxy/{name}.mp4', f'{folder}/{name}.mp4', f'{folder}/{name}.mov', f'{folder}/{name}.png', f'{folder}/{name}.jpg'):
        if os.path.exists(f): return f
scenes, t0, shotmap = [], 0, []
CUES = json.load(open('edit/cues.json')) if os.path.exists('edit/cues.json') else {}
def cue(sid, key, default): return CUES.get(sid, {}).get(key, default)
def scene(sid, dur):
    global t0
    s = Scene(sid, dur, t0); scenes.append(s); t0 = round(t0 + dur, 3); return s
def put(s, key, at=0, dur=None, rect=(0, 0, 1920, 1080), who='', lines='', **k):
    sh = SH[key]; dur = dur or sh['dur']; s.footage(sh, at, dur, find, rect, who, lines, **k)
    shotmap.append(dict(audio=k.get('audio', True), src=sh['src'], **{'in': sh.get('in', 0)}, start=s.start + at, dur=dur, rate=sh.get('rate', 1)))
    return at + dur
def T(clip, src):
    """Second in the original recording -> second in the cut clip."""
    for a, b, t, r in CM[clip]['map']:
        if src < a: return round(t, 3)
        if src <= b: return round(t + (src - a) / r, 3)
    return CM[clip]['dur']
def dur(*keys): return round(sum(SH[k]['dur'] for k in keys), 3)
def partcard(s, no, title, vid=None):
    """Case-file sheet covers the frame, then is pulled away. Adds no time; speech keeps playing."""
    inner = (f'<div class="sheet" style="position:relative;width:1920px;height:1080px"><img alt="" src="assets/img/paper.jpg" style="position:absolute;inset:0;width:1920px;height:1080px">'
             f'<svg class="rough" width="1920" height="1080"><path d="{rough_poly(s.rnd, [(60,60),(1860,60),(1860,1020),(60,1020)], 5)}" stroke="{INK}" stroke-width="4" fill="none"/><path class="ln" pathLength="100" d="{wob(s.rnd,(420,690),(1500,682),4)}{wob(s.rnd,(1490,706),(440,712),4)}" stroke="{AMBER}" stroke-width="12" fill="none"/></svg>'
             f'<div class="type" style="position:absolute;left:0;width:1920px;top:350px;text-align:center;font-size:44px">CASE FILE 06 / SECTION {no}</div>'
             f'<div class="sk" style="position:absolute;left:0;width:1920px;top:455px;text-align:center;font-size:172px">{title}</div></div>')
    s.z = max(s.z, 900); i, e = s.clip(0, 1.5, inner, 'left:0;top:0;width:1920px;height:1080px', 'pc', attrs='data-layout-allow-occlusion data-layout-allow-overflow')
    if vid:   # the same sheet, but on moving coffee with a paper strip for the title
        s.html[-1] = s.html[-1].replace('<img alt="" src="assets/img/paper.jpg" style="position:absolute;inset:0;width:1920px;height:1080px">', '<img alt="" src="assets/img/paper.jpg" style="position:absolute;left:290px;top:300px;width:1340px;height:470px">').replace('<path d="', '<path style="display:none" d="', 1)
        z = s.z; s.z = z - 3; s.footage(SH[vid], 0, 1.5, find, audio=False, push=False); v = re.search(r'id="([-\w]+p)"', s.html[-1])[1]; s.z = z
        s.tw(f'#{v}', '{x:0}', '{x:-2150,duration:.42,ease:"power3.in",immediateRender:false}', 1.05)
    s.js.append(f'tl.to("#{i} .ln",{{strokeDashoffset:0,autoRound:false,duration:.5,ease:"power2.out"}},.1);')
    s.tw(f'#{i} .sheet', '{x:0,rotation:0}', '{x:-2150,rotation:-4,duration:.42,ease:"power3.in",immediateRender:false}', 1.05); s.fx('whoosh', 1.1, .7)
def roundtag(s, text, hold=None): s.typed(text, .5, 70, 58, 38, hold, cps=.05, plate=True, sound=False)
def photo(s, name, at, x, y, claim, hold=None, w=360):
    """Suspect file. Uses assets/img/suspect_<name>.jpg (a real still) when it exists."""
    p = f'assets/img/suspect_{name.lower()}.jpg'; h = 470; pw, ph = w - 50, 240
    if os.path.exists(p): pic = f'<img alt="" src="{p}" style="position:absolute;left:25px;top:28px;width:{pw}px;height:{ph}px;object-fit:cover">'
    else:
        cx = w / 2; pic = f'<svg class="rough" width="{w}" height="{h}"><path d="{rough_poly(s.rnd, [(25,28),(25+pw,28),(25+pw,28+ph),(25,28+ph)], 2)}{rough_circle(s.rnd, cx, 122, 46, 54)}{wob(s.rnd,(cx-105,262),(cx-55,196),3)}{wob(s.rnd,(cx-55,196),(cx+55,196),3)}{wob(s.rnd,(cx+55,196),(cx+105,262),3)}" fill="none" stroke="{INK}" stroke-width="3.5"/></svg>'
    inner = pic + f'<div class="sk" style="position:absolute;left:25px;top:284px;font-size:54px">{name}</div><div class="type" style="position:absolute;left:25px;top:346px;font-size:27px">claims:</div><div class="hand" style="position:absolute;left:25px;top:376px;font-size:44px;width:{w-40}px;line-height:.95">{claim}</div>'
    return s.card(at, x, y, w, h, inner, hold, s.rnd.uniform(-3, 3), True, 'drop')
def scoreboard(s, at, x, y, cross_at=None, hold=None, claims=False):
    w, h = 640, 590
    rows = ''.join(f'<div class="sk" style="position:absolute;left:44px;top:{140+k*82}px;font-size:58px">{n}</div>' for k, n in enumerate(MEM))
    foot = f'{D["blind_test"]["guessed_right"]} / {D["blind_test"]["of"]}' if cross_at else 'Logos covered.'
    i = s.card(at, x, y, w, h, f'<div class="type" style="position:absolute;left:44px;top:46px;font-size:40px">{"BLIND TEST" if cross_at else "THE SUSPECTS"}</div>' + rows
               + (f'<div class="hand" style="position:absolute;left:44px;top:492px;font-size:60px">{foot}</div>' if not cross_at else ''), hold, 1, True, 'right')
    if cross_at:
        for k in range(4):
            cy = y + 172 + k * 82
            s.draw(cross_at + k * .35, x + 500, cy - 32, 70, 70, [(wob(s.rnd, (6, 6), (62, 60), 3), INK, 9), (wob(s.rnd, (60, 4), (8, 64), 3), INK, 9)], None if not hold else at + hold - cross_at - k * .35, .1, .12)
        s.highlight(foot + ' right', cross_at + 1.6, x + 60, y + 474, 82, None if not hold else at + hold - cross_at - 1.6)
exec(open('edit/scenes.py').read())
# ---- memes: edit/memes.json, times are seconds inside the scene ----
import subprocess
for n, m in enumerate(json.load(open('edit/memes.json'))['memes']):
    s = next(q for q in scenes if q.id == m['scene']); still = None
    g = next(q for q in shotmap if q['src'] == m['clip']); m = dict(m, at=round(g['start'] - s.start + T(m['clip'], m['src']), 3))
    if m['type'] == 'freeze':
        g = [q for q in shotmap if q['start'] <= s.start + m['at'] < q['start'] + q['dur']]; f = g and find(g[-1]['src'])
        if not f: print(f'meme {n} skipped: no footage yet'); continue
        os.makedirs('assets/img/stills', exist_ok=True); still = f'assets/img/stills/meme{n}.jpg'; q = g[-1]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(q['in'] + (s.start + m['at'] - q['start']) * q['rate']), '-i', f, '-frames:v', '1', '-q:v', '2', still], check=True)
    if m['type'] == 'klip':   # short meme clip in a small taped photo, never in Part D
        assert s.id[0] != 'D'; s.z = max(s.z, 590); frame(s, m['klip'], m['at'], *m['rect'], dur=m['hold'], audio=bool(m.get('bunyi'))); m['type'] = 'caption'
    s.meme(m, still)

if A.part:  # keep one part, re-based to zero
    scenes = [s for s in scenes if s.id[0] == A.part.upper()]; off = scenes[0].start
    for s in scenes: s.start = round(s.start - off, 3); s.sfx = [(round(a - off, 3), n, v) for a, n, v in s.sfx]
    end = scenes[-1].start + scenes[-1].dur
    shotmap = [dict(m, start=round(m['start'] - off, 3)) for m in shotmap if off <= m['start'] < off + end]; t0 = end
total = round(t0, 3)
for f in glob.glob('compositions/*.html'): os.remove(f)
for s in scenes: open(f'compositions/{s.id}.html', 'w').write(s.render())

# ---- captions: word timings per SOURCE file, mapped through the cut ----
TERMS = r'budget lines?|indifference curves?|MRS|substitution effect|income effect|(?:diminishing )?marginal utility|demand curve|price-consumption curve|total utility'
groups = []
for m in shotmap:
    f = f'assets/transcripts/{m["src"]}.json'
    if not os.path.exists(f) or not m.get('audio', True): continue
    ws = json.load(open(f)); ws = ws.get('words', ws) if isinstance(ws, dict) else ws
    ws = [w for w in ws if m['in'] <= (w['start'] + w['end']) / 2 < m['in'] + m['dur'] * m['rate']]; cur = []
    def flush():
        if cur: groups.append([m['start'] + (cur[0]['start'] - m['in']) / m['rate'], m['start'] + (cur[-1]['end'] - m['in']) / m['rate'], ' '.join(w['text'].strip() for w in cur), m['start'] + m['dur']])
    for w in ws:
        if cur and (w['start'] - cur[-1]['end'] > .45 or len(cur) >= 11 or re.search(r'[.?!]$', cur[-1]['text'].strip()) or len(' '.join(c['text'] for c in cur)) > 58): flush(); cur = []
        cur.append(w)
    flush()
groups.sort(); cap = []; cj = []
for k, (a, b, txt, lim) in enumerate(groups):
    a = max(a, .05); b = min(b + .25, lim, groups[k + 1][0] if k + 1 < len(groups) else total)
    if b - a < .1: continue
    h = re.sub(f'({TERMS})', rf'<span style="color:{AMBER}">\1</span>', esc(txt), flags=re.I)
    cap.append(f'<div id="cap{k}" class="clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="1" style="position:absolute;left:260px;width:1400px;bottom:54px;text-align:center"><span class="cp" style="display:inline-block;padding:8px 24px 10px;background:rgba(43,26,18,.86);border-radius:6px;font:700 40px/1.22 Inter;color:#fff">{h}</span></div>')
open('compositions/captions.html', 'w').write(f'<template>\n<style>{CSS}</style>\n<div id="root" data-composition-id="captions" data-width="1920" data-height="1080">\n' + '\n'.join(cap) + f'\n</div>\n<script>const tl=gsap.timeline({{paused:true}});tl.set({{}},{{}},{total});window.__timelines["captions"]=tl;</script>\n</template>\n')

# ---- sound: at most one effect every 3 s while someone may be speaking; stamps always win ----
fx, keep = sorted((x for s in scenes for x in s.sfx)), []
for f in fx:
    pr = f[1] in ('stamp', 'typing', 'whoosh', 'boing', 'pop', 'dun')
    if keep and f[0] - keep[-1][0] < (.6 if pr else 3):
        if pr and keep[-1][1] not in ('stamp', 'typing', 'whoosh', 'boing', 'pop', 'dun'): keep[-1] = f
        continue
    keep.append(f)
SD = {'stamp': .55, 'typing': 1.7, 'whoosh': .45, 'pencil': .6, 'paper': .16, 'pop': .14, 'boing': .5, 'dun': 1.1}
aud = [f'<audio id="sfx{k}" src="assets/sfx/{n}.wav" data-start="{a:.3f}" data-duration="{SD[n]}" data-track-index="{40 + k % 3}" data-volume="{v}"></audio>' for k, (a, n, v) in enumerate(keep) if a + SD[n] < total]
mus = next(iter(sorted(glob.glob('assets/music/*.mp3') + glob.glob('assets/music/*.wav'))), None)
if mus:
    import subprocess
    L = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mus])); a = 0; k = 0
    while a < total - 1:
        d = min(L, total - a); aud.append(f'<audio id="music{k}" src="{mus}" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="{50 + k % 2}" data-volume="0.08" data-fade-in="1.5" data-fade-out="1.5"></audio>'); a += d; k += 1
hosts = [f'<div id="{s.id}" data-composition-id="{s.id}" data-composition-src="compositions/{s.id}.html" data-start="{s.start:g}" data-duration="{s.dur:g}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080"></div>' for s in scenes]
if cap: hosts.append(f'<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{total:g}" data-track-index="2" data-track-kind="captions" data-width="1920" data-height="1080" style="z-index:50"></div>')
else: os.remove('compositions/captions.html')
open('index.html', 'w').write(f'''<!doctype html>
<html lang="en">
<head><meta charset="UTF-8"><title>Kopi Buta: Setia atau Lompat?</title><meta name="viewport" content="width=1920, height=1080">
<script src="assets/vendor/gsap.min.js"></script>
<style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#1E120C}}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total:g}" data-width="1920" data-height="1080" data-fps="30">
{chr(10).join(hosts)}
{chr(10).join(aud)}
</div>
<script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script>
</body></html>
''')
mm = lambda x: f'{int(x//60)}:{int(x%60):02d}'
miss = sorted({p for s in scenes for p in s.placeholder})
print(f'TOTAL {mm(total)}  (max 12:00){"  *** OVER 12:00 ***" if total > 720 else ""}\n' + '  '.join(f'{s.id} {mm(s.start)}' for s in scenes))
print(f'captions: {len(cap)}  sfx: {len(aud)}  music: {mus or "none yet"}\nmissing footage ({len(miss)}): {", ".join(miss) or "none"}')
if not A.part and total > 600: print('NOTE: over 10:00. The class rubric in file 6 says under 10:00.')
