"""Coffee case file / sketch component kit. Each function appends HTML + GSAP to a Scene."""
import random, math, html, os
esc = html.escape
INK, PAPER, AMBER, ORANGE, TEAL, RED = '#2B1A12', '#F3E9DC', '#F2A93B', '#D9622B', '#2BB3A3', '#C8102E'

CSS = """
@font-face{font-family:'Bebas Neue';src:url('assets/fonts/bebas-neue-latin-400.woff2')}
@font-face{font-family:'Special Elite';src:url('assets/fonts/special-elite-latin-400.woff2')}
@font-face{font-family:'Caveat';font-weight:400;src:url('assets/fonts/caveat-latin-400.woff2')}
@font-face{font-family:'Caveat';font-weight:700;src:url('assets/fonts/caveat-latin-700.woff2')}
@font-face{font-family:'Cabin Sketch';font-weight:400;src:url('assets/fonts/cabin-sketch-latin-400.woff2')}
@font-face{font-family:'Cabin Sketch';font-weight:700;src:url('assets/fonts/cabin-sketch-latin-700.woff2')}
@font-face{font-family:'Inter';font-weight:400;src:url('assets/fonts/inter-latin-400.woff2')}
@font-face{font-family:'Inter';font-weight:700;src:url('assets/fonts/inter-latin-700.woff2')}
#root{position:absolute;inset:0;overflow:hidden;color:#2B1A12;font-family:'Inter'}
#root *{box-sizing:border-box;margin:0}
.abs{position:absolute}.full{position:absolute;left:0;top:0;width:1920px;height:1080px}
.sk{font-family:'Cabin Sketch';font-weight:700;line-height:1.02}
.sk{-webkit-text-stroke:.9px currentColor}
.hand{font-family:'Caveat';font-weight:700;line-height:1.08}
.type{font-family:'Special Elite';line-height:1.2}
.bebas{font-family:'Bebas Neue';line-height:.98}
.card svg,.rough{position:absolute;left:0;top:0;overflow:visible}
.ln{stroke-dasharray:100 120;stroke-dashoffset:110}
"""

def wob(rnd, a, b, r):
    """One hand-drawn stroke a->b as a slightly bowed cubic."""
    (x1, y1), (x2, y2) = a, b; j = lambda k=r: rnd.uniform(-k, k)
    L = math.hypot(x2 - x1, y2 - y1); bow = min(L * .012, 7)
    return (f"M{x1+j():.1f} {y1+j():.1f}C{x1+(x2-x1)*.33+j(bow):.1f} {y1+(y2-y1)*.33+j(bow):.1f} "
            f"{x1+(x2-x1)*.68+j(bow):.1f} {y1+(y2-y1)*.68+j(bow):.1f} {x2+j():.1f} {y2+j():.1f}")

def rough_poly(rnd, pts, r=2.5, close=True, passes=2):
    n = len(pts); segs = range(n if close else n - 1)
    return ''.join(wob(rnd, pts[i], pts[(i + 1) % n], r) for _ in range(passes) for i in segs)

def rough_circle(rnd, cx, cy, rx, ry=None, passes=2):
    ry = ry or rx; out = ''
    for _ in range(passes):
        a0 = rnd.uniform(-2, -1); n = 9; pts = []
        for i in range(n + 2):
            a = a0 + i * 2 * math.pi / n; k = 1 + rnd.uniform(-.025, .025)
            pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
        out += f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
        for i in range(1, len(pts) - 1):
            p, q = pts[i], pts[i + 1]
            out += f'Q{p[0]:.1f} {p[1]:.1f} {(p[0]+q[0])/2:.1f} {(p[1]+q[1])/2:.1f}'
    return out

class Scene:
    def __init__(s, sid, dur, start):
        s.id, s.dur, s.start = sid, dur, start
        s.html, s.js, s.sfx, s.n = [], [], [], 0
        s.rnd = random.Random(sid); s.z = 10; s.placeholder = []
    def nid(s, k='e'):
        s.n += 1; return f'{s.id}-{k}{s.n}'
    def end(s, at, hold):
        return round(min(s.dur, at + hold) - at if hold else s.dur - at, 3)
    def clip(s, at, hold, inner, style='', kind='e', cls='abs', attrs=''):
        """Timed wrapper; animation always goes on children."""
        i = s.nid(kind); s.z += 1
        s.html.append(f'<div id="{i}" class="clip {cls}" data-start="{at:g}" data-duration="{s.end(at, hold):g}" '
                      f'data-track-index="{s.n % 90 + 1}" style="z-index:{s.z};{style}" {attrs}>{inner}</div>')
        return i, at + s.end(at, hold)
    def tw(s, sel, a, b, at): s.js.append(f'tl.fromTo("{sel}",{a},{b},{at:g});')
    def fx(s, name, at, vol=.5): s.sfx.append((s.start + at, name, vol))
    def out(s, sel, end, extra=''):
        if end < s.dur - .05:
            s.js.append(f'tl.to("{sel}",{{opacity:0,duration:.25,ease:"power2.in"{extra}}},{end-.27:.3f});')
    def boil(s, sel, at, end):
        """Swap two drawings of the same line ~5x a second, so ink looks alive."""
        n = max(1, min(120, int((end - at) / .22)))
        for c, a, b in (('b1', 1, 0), ('b2', 0, 1)):
            s.js.append(f'tl.fromTo("{sel} .{c}",{{opacity:{a}}},{{opacity:{b},duration:.22,ease:"steps(1)",repeat:{n},yoyo:true}},{at:g});')

    # ---------- backgrounds ----------
    def bg(s, dark=False):
        i = s.nid('bg')
        s.html.append(f'<img id="{i}" class="full" alt="" src="assets/img/{"dark" if dark else "paper"}.jpg" style="z-index:0">')

    # ---------- text ----------
    def write(s, text, at, x, y, size, hold=None, color=INK, cls='hand', w=None, dur=None, align='left', rot=0, sound=True):
        """Handwriting: revealed left to right behind an invisible pen."""
        dur = dur or max(.45, min(1.3, len(text) * .035))
        lines = text.split('\n'); inner = ''
        for k, l in enumerate(lines): inner += f'<div class="wl" style="padding:.06em .12em">{esc(l)}</div>'
        i, e = s.clip(at, hold, f'<div class="wr {cls}" style="font-size:{size}px;color:{color};text-align:{align};white-space:nowrap{";text-shadow:0 3px 10px rgba(30,18,12,.85),0 0 3px #1E120C" if color == PAPER else ""}">{inner}</div>',
                      f'left:{x}px;top:{y}px;{f"width:{w}px;" if w else ""}', 'w')
        s.tw(f'#{i} .wl', '{clipPath:"inset(-10% 100% -10% -2%)"}',
             f'{{clipPath:"inset(-10% -4% -10% -2%)",duration:{dur:.2f},ease:"power1.inOut",stagger:{dur*.8:.2f}}}', at)
        if rot: s.js.append(f'tl.set("#{i} .wr",{{rotation:{rot}}},0);')
        s.out(f'#{i} .wr', e)
        if sound: s.fx('pencil', at, .35)
        return i
    def typed(s, text, at, x, y, size, hold=None, color=INK, cps=.09, sound=True, w=None, align='left', plate=False):
        sp = ''.join(f'<span class="ch">{esc(c)}</span>' for c in text)
        st = 'background:#F3E9DC;padding:14px 24px 8px;' if plate else ''
        i, e = s.clip(at, hold, f'<div class="wr type" style="font-size:{size}px;color:{color};white-space:pre;text-align:{align};{st}">{sp}</div>',
                      f'left:{x}px;top:{y}px;{f"width:{w}px;" if w else ""}', 't')
        s.tw(f'#{i} .ch', '{opacity:0}', f'{{opacity:1,duration:.01,stagger:{cps}}}', at + .05)
        s.out(f'#{i} .wr', e)
        if sound: s.fx('typing', at, .5)
        return i
    def stamp(s, lines, at, cx, cy, size, hold=None, rot=-8, color=RED, bg='none', big=1.7):
        lines = [lines] if isinstance(lines, str) else lines
        W = max(len(l) for l in lines) * size * .425 + size * .7; H = len(lines) * size * .98 + size * .42
        p = [rough_poly(s.rnd, [(0, 0), (W, 0), (W, H), (0, H)], 3)] ; q = rough_poly(s.rnd, [(11, 11), (W-11, 11), (W-11, H-11), (11, H-11)], 2, passes=1)
        # ink gaps: thin scratches in paper colour
        scr = ''.join(wob(s.rnd, (s.rnd.uniform(0, W), s.rnd.uniform(0, H)), (s.rnd.uniform(0, W), s.rnd.uniform(0, H)), 2) for _ in range(7))
        inner = (f'<div class="st" style="position:relative;width:{W:.0f}px;height:{H:.0f}px;background:{bg}">'
                 f'<svg class="rough" width="{W:.0f}" height="{H:.0f}"><path d="{p[0]}" fill="none" stroke="{color}" stroke-width="7"/><path d="{q}" fill="none" stroke="{color}" stroke-width="2.5"/></svg>'
                 + ''.join(f'<div class="bebas" style="position:relative;text-align:center;font-size:{size}px;color:{color};letter-spacing:.03em;{"padding-top:%.0fpx" % (size*.26) if k == 0 else ""}">{esc(l)}</div>' for k, l in enumerate(lines))
                 + '</div>')
        i, e = s.clip(at, hold, inner, f'left:{cx-W/2:.0f}px;top:{cy-H/2:.0f}px;', 'st')
        s.tw(f'#{i} .st', f'{{scale:{big},opacity:0,rotation:{rot-5}}}', f'{{scale:1,opacity:1,rotation:{rot},duration:.16,ease:"power4.in"}}', at)
        s.tw(f'#{i} .st', '{x:0,y:0}', '{x:5,y:-4,duration:.04,repeat:3,yoyo:true,immediateRender:false}', at + .16)
        s.out(f'#{i} .st', e); s.fx('stamp', at + .13, .85)
        return i

    # ---------- paper ----------
    def card(s, at, x, y, w, h, inner, hold=None, rot=-1.5, tape=True, frm='up', fill='#FBF5EA', sound=True):
        """Taped paper card with a boiling pencil outline."""
        P = [(0, 0), (w, 0), (w, h), (0, h)]
        svg = (f'<svg width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{fill}"/>'
               + ''.join(f'<path class="{c}" d="{rough_poly(s.rnd, P, 3)}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>' for c in ('b1', 'b2'))
               + (f'<path d="M{w/2-62} -16L{w/2+58} -21L{w/2+62} 14L{w/2-58} 19Z" fill="{AMBER}" fill-opacity=".62"/>' if tape else '') + '</svg>')
        i, e = s.clip(at, hold, f'<div class="card in" style="position:relative;width:{w}px;height:{h}px">{svg}<div style="position:absolute;inset:0">{inner}</div></div>',
                      f'left:{x}px;top:{y}px;', 'c')
        d = {'up': 'y:70', 'right': 'x:260', 'left': 'x:-260', 'drop': 'scale:1.25'}[frm]; z = {'up': 'y:0', 'right': 'x:0', 'left': 'x:0', 'drop': 'scale:1'}[frm]
        s.tw(f'#{i} .in', f'{{{d},opacity:0,rotation:{rot*2.4:g}}}', f'{{{z},opacity:1,rotation:{rot:g},duration:.42,ease:"power3.out"}}', at)
        s.boil(f'#{i} svg', at, min(e, at + 26)); s.out(f'#{i} .in', e)
        if sound: s.fx('paper', at + .05, .6)
        return i
    def highlight(s, text, at, x, y, size, hold=None, cls='sk', color=INK, w=None, sound=False):
        """Marker sweep, then the word stays on it."""
        W = w or len(text) * size * .56 + 40; H = size * 1.18
        d = f'M4 {H*.5:.0f}L{W-6:.0f} {H*.44:.0f}'
        i, e = s.clip(at, hold, f'<div class="wr" style="position:relative;width:{W:.0f}px;height:{H:.0f}px"><svg class="rough" width="{W:.0f}" height="{H:.0f}"><path class="ln" pathLength="100" d="{d}" stroke="{AMBER}" stroke-width="{H*.78:.0f}" fill="none"/></svg>'
                      f'<div class="{cls} tx" style="position:relative;font-size:{size}px;line-height:{H:.0f}px;text-align:center;white-space:nowrap;color:{color}">{esc(text)}</div></div>', f'left:{x}px;top:{y}px;', 'h')
        s.js.append(f'tl.to("#{i} .ln",{{strokeDashoffset:0,autoRound:false,duration:.4,ease:"power2.out"}},{at:g});')
        s.tw(f'#{i} .tx', '{opacity:0}', '{opacity:1,duration:.15}', at + .08); s.out(f'#{i} .wr', e)
        if sound: s.fx('pencil', at, .4)
        return i
    def lower(s, name, role, at=.6, hold=3.4, x=96, y=800):
        nw = max(len(name) * 40, len(role) * 19 + 10) + 70
        inner = (f'<div class="sk" style="font-size:66px;padding:16px 34px 0">{esc(name)}</div><div class="type" style="font-size:29px;padding:4px 36px">{esc(role)}</div>')
        return s.card(at, x, y, int(nw), 142, inner, hold, -1, False, 'left')

    # ---------- drawing ----------
    def draw(s, at, x, y, w, h, paths, hold=None, stagger=.18, dur=.5, extra='', sound=True):
        """paths: list of (d, colour, width). Lines draw themselves on."""
        ps = ''.join(f'<path class="ln" pathLength="100" d="{d}" stroke="{c}" stroke-width="{k}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for d, c, k in paths)
        i, e = s.clip(at, hold, f'<div class="wr" style="position:relative;width:{w}px;height:{h}px"><svg class="rough" width="{w}" height="{h}">{ps}</svg>{extra}</div>', f'left:{x}px;top:{y}px;', 'd')
        s.js.append(f'tl.to("#{i} .ln",{{strokeDashoffset:0,autoRound:false,duration:{dur},stagger:{stagger},ease:"power1.inOut"}},{at:g});')
        s.out(f'#{i} .wr', e)
        if sound: s.fx('pencil', at, .35)
        return i
    def cup(s, cx, by, k=1, col=INK):
        """Hand-drawn takeaway cup, as paths. (cx, by) = middle of the base."""
        r = s.rnd; P = lambda *p: [(cx + a * k, by + b * k) for a, b in p]
        return [(rough_poly(r, P((-34, 0), (34, 0), (48, -120), (-48, -120)), 2), col, 4), (rough_poly(r, P((-55, -120), (55, -120), (50, -138), (-50, -138)), 2), col, 4),
                (rough_poly(r, P((-41, -40), (41, -40), (45, -86), (-45, -86)), 2, passes=1), col, 3)]

    # ---------- footage ----------
    def footage(s, shot, at, dur, find, rect=(0, 0, 1920, 1080), who='', lines='', audio=True, push=True, label=None):
        """Real clip if the file exists, else a sketched slate that names what goes here."""
        x, y, w, h = rect; src = find(shot['src']); s.z += 1; i = s.nid('v')
        st = f'left:{x}px;top:{y}px;width:{w}px;height:{h}px'
        if src:
            au = 'data-has-audio="true"' if audio else 'muted'
            s.html.append(f'<div id="{i}p" class="abs" style="{st};overflow:hidden;z-index:{s.z}"><video id="{i}" class="clip" src="{src}" playsinline {au} data-start="{at:g}" data-duration="{dur:g}" '
                          f'data-media-start="{shot.get("in", 0):g}" data-playback-rate="{shot.get("rate", 1):g}" data-hf-media-start-basis="local" data-track-index="0" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{shot.get("pos", "50% 40%")}"></video></div>')
            if push: s.tw(f'#{i}p', '{scale:1}', f'{{scale:{shot.get("zoom", 1.035)},duration:{dur:g},ease:"none"}}', at)
            return
        s.placeholder.append(shot['src'])
        k = min(w / 1920, h / 1080); f = lambda v: max(20, int(v * max(k, .42)))
        d = rough_poly(s.rnd, [(24, 24), (w-24, 24), (w-24, h-24), (24, h-24)], 4)
        inner = (f'<div class="wr" style="position:relative;width:{w}px;height:{h}px;background:#4A3226"><svg class="rough" width="{w}" height="{h}"><path d="{d}" fill="none" stroke="#F3E9DC" stroke-width="3" stroke-dasharray="16 12"/></svg>'
                 f'<div style="position:absolute;left:{f(110)}px;right:{f(110)}px;top:{f(150) if k > .5 else 60}px"><div class="type" style="font-size:{f(34)}px;color:#F2A93B">FOOTAGE: {esc(shot["src"])}</div>'
                 f'<div class="sk" style="font-size:{f(120)}px;color:#F3E9DC;padding:10px 0">{esc(who)}</div>'
                 f'<div class="hand" style="font-size:{f(50)}px;color:#F3E9DC;font-weight:400;max-width:{int(w*.5) if k > .5 else w-2*f(110)}px">{esc(lines)}</div></div></div>')
        s.html.append(f'<div id="{i}" class="clip abs" data-start="{at:g}" data-duration="{dur:g}" data-track-index="0" style="{st};z-index:{s.z}">{inner}</div>')

    # ---------- memes: original doodles and captions over real footage, never a changed face ----------
    def meme(s, m, still=None):
        at, hold = m['at'], m.get('hold', 2.2); x, y = m.get('x', 960), m.get('y', 330); s.z = max(s.z, 600); k = m['type']; r = s.rnd
        if k == 'freeze' and still:   # freeze + push in on the real frame, speech keeps playing
            i, e = s.clip(at, hold, f'<div style="position:absolute;inset:0;overflow:hidden"><img class="fz" alt="" src="{still}" style="width:1920px;height:1080px;object-fit:cover;transform-origin:{x}px {y}px"></div>', 'left:0;top:0;width:1920px;height:1080px', 'm')
            s.tw(f'#{i} .fz', '{scale:1}', f'{{scale:{m.get("zoom", 1.7)},duration:.22,ease:"power4.out"}}', at + .1); s.fx('boing' if m.get('sfx') != 'dun' else 'dun', at, .6)
        if k == 'question':
            for j, (dx, dy, z_, ro) in enumerate(((-190, 0, 130, -14), (150, -40, 170, 10), (20, -130, 110, 4))):
                i, e = s.clip(at + j * .14, hold - j * .14, f'<div class="qq sk" style="font-size:{z_}px;color:{AMBER};-webkit-text-stroke:2px {AMBER};text-shadow:4px 4px 0 {INK},-3px -3px 0 {INK},4px -3px 0 {INK},-3px 4px 0 {INK}">?</div>', f'left:{x+dx}px;top:{y+dy}px;', 'm')
                s.tw(f'#{i} .qq', f'{{scale:.2,opacity:0,rotation:{ro*3}}}', f'{{scale:1,opacity:1,rotation:{ro},duration:.28,ease:"back.out(2)"}}', at + j * .14); s.out(f'#{i} .qq', e)
            s.fx('pop', at, .6)
        if k == 'sweat': s.draw(at, x, y, 90, 130, [(f'M{a} {b}q-16 30 0 40q18 -8 0 -40', TEAL, 7) for a, b in ((20, 5), (58, 40), (26, 78))], hold, .1, .18, sound=False); s.fx('pop', at, .5)
        if k == 'circle':   # evidence circle + arrow around something in the shot
            w = m.get('w', 320); s.draw(at, x - w // 2, y - w // 2, w, w, [(rough_circle(r, w / 2, w / 2, w * .47), AMBER, 10), (wob(r, (w * 1.5, -w * .1), (w * 1.02, w * .3), 4) + wob(r, (w * 1.02, w * .3), (w * 1.18, w * .26), 2) + wob(r, (w * 1.02, w * .3), (w * 1.1, w * .13), 2), AMBER, 10)], hold, .25, .3)
        if m.get('text'):
            tx = m['text'].upper(); sz = min(112, int(1750 / (len(tx) * .44))); ty = m.get('text_y', 890 - (sz if k != 'caption' else 0) // 3)
            o = ','.join(f'{a}px {b}px 0 {INK}' for a in (-5, 0, 5) for b in (-5, 0, 5))
            i, e = s.clip(at + (.12 if k == 'freeze' else 0), hold - .12, f'<div class="mt bebas" style="width:1920px;text-align:center;font-size:{sz}px;color:#fff;text-shadow:{o}">{esc(tx)}</div>', f'left:0;top:{ty}px;', 'm')
            s.tw(f'#{i} .mt', '{scale:.7,opacity:0}', '{scale:1,opacity:1,duration:.16,ease:"back.out(1.8)"}', at + .12)
            if k == 'caption': s.fx('pop', at, .6)

    def render(s):
        body = '\n    '.join(s.html); js = '\n    '.join(s.js)
        return f'''<template>
  <style>{CSS}  </style>
  <div id="root" data-composition-id="{s.id}" data-width="1920" data-height="1080">
    {body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {js}
    tl.set({{}}, {{}}, {s.dur:g});
    window.__timelines["{s.id}"] = tl;
  </script>
</template>
'''
