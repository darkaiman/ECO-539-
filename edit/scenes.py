# Film, scene by scene. T(clip, x) = when second x of the original recording plays inside that clip. Move a cue with edit/cues.json.
P = D['prices_latte']; mid = dict(w=1920, align='center')
def frame(s, key, at, x, y, w, h, dur=None, audio=True, rate=1, pin=True):
    """Upright phone clip as a photo on the paper: white border, pencil outline, tape."""
    d = dur or SH[key]['dur']; s.card(at, x - 18, y - 18, w + 36, h + 36, '', d if at + d < s.dur - .02 else None, 0, pin, 'drop' if at else 'up', '#FFFFFF', sound=at > 0); s.z += 1
    put(s, key, at, d, rect=(x, y, w, h), push=False, audio=audio); return at + d
def tag(s, text, at=.5, hold=None): s.typed(text, at, 70, 58, 38, hold, cps=.05, plate=True, sound=False)
def note(s, at, x, y, w, h, small, big, hand, hold=None, rot=-1.5, size=78, hs=54, frm='right'):
    s.card(at, x, y, w, h, f'<div class="type" style="padding:30px 38px 0;font-size:31px">{small}</div><div class="sk" style="padding:4px 38px 0;font-size:{size}px;white-space:nowrap">{big}</div><div class="hand" style="padding:0 38px;font-size:{hs}px">{hand}</div>', hold, rot, True, frm)
def flash(s, at): s.fx('whoosh', at - .1, .6)

def ai(s, key, at, d, z=None, dim=0, **k):
    """Krea b-roll: objects only, credited on the end card, never in Part C or over a graph."""
    if z: s.z = z
    put(s, key, at, d, audio=False, **k); s.z += 1
    s.clip(at, d, f'<div style="width:1920px;height:1080px;background:rgba(20,11,7,{dim})"></div>', 'left:0;top:0;width:1920px;height:1080px', 'ai')

# ================= A: TEASER (hook, under 20 s; never gives the result away) =================
TZ = (('ai_beans', 1.8), ('t_wrong', 0), ('ai_pour', 1.2), ('t_zus', 0), ('t_bet', 0), ('ai_splash', 1.2), ('t_rm5', 0), ('t_colour', 0), ('t_no', 0), ('ai_three', 3.6))
s = scene('A1', round(sum(d or SH[k]['dur'] for k, d in TZ), 3)); s.bg(True); x_ = 0
for k, d in TZ:
    if d: ai(s, k, x_, d, dim=.28 if k in ('ai_beans', 'ai_three') else 0)
    else: put(s, k, x_)
    if k == 'ai_beans': s.typed('CASE FILE 06', .15, 0, 380, 130, d - .2, PAPER, .05, w=1920, align='center'); s.stamp('CLASSIFIED', 1.0, 960, 700, 170, d - 1.05, bg='#F3E9DC')
    if k == 'ai_three':
        s.write("What if you couldn't see the logo?", x_ + .2, 0, 200, 128, None, PAPER, dur=1.1, **mid)
        s.draw(x_ + 1.3, 560, 365, 800, 40, [(wob(s.rnd, (10, 14), (790, 8), 4), AMBER, 9), (wob(s.rnd, (770, 26), (60, 30), 4), AMBER, 6)])
    x_ = round(x_ + (d or SH[k]['dur']), 3)
    if k in ('ai_beans', 't_wrong', 't_bet', 't_no'): flash(s, x_)

t = lambda x: T('A2', x)
s = scene('A2', dur('A2')); put(s, 'A2')
s.typed('CASE FILE 06', t(37.4), 70, 58, 46, 6, plate=True, cps=.06)
for n, (k, x, a, lab) in enumerate((('b_zus', 70, 61.6, 'ZUS person'), ('b_kenangan', 330, 63.9, 'Kenangan'), ('b_luckin', 590, 66.0, 'Luckin, duh'))):
    d = min(SH[k]['dur'], t(69.6) - t(a)); frame(s, k, t(a), x + 18, 110, 206, 368, d, False)
    s.write(lab, t(a) + .3, x, 505, 54, d - .35, PAPER, w=242, align='center', sound=False)
s.highlight('taste?', t(57.7), 180, 210, 120, t(60.6) - t(57.7), 'hand', sound=True)
s.highlight('the logo?', t(75.6), 110, 200, 104, t(77.8) - t(75.6), 'hand', sound=True)
a = t(81.0); s.card(a, 80, 130, 640, 250, '<div class="type" style="padding:34px 40px 0;font-size:32px">NEW NOTIFICATION</div><div class="sk" style="padding:8px 40px 0;font-size:62px">All drinks</div><div class="sk" style="position:absolute;right:38px;bottom:14px;font-size:96px;color:#D9622B">RM3.99</div>', t(95.0) - a, -2, True, 'drop'); s.fx('pop', a, .8)
s.write('1 message. 3 phones.', t(86.2), 100, 420, 76, t(95) - t(86.2), PAPER)
a = t(103.7); s.card(a, 70, 110, 700, 440, '<div class="sk" style="padding:60px 40px 0;font-size:60px;white-space:nowrap">Price is what you pay.</div><div class="sk" style="padding:24px 40px 0;font-size:60px;white-space:nowrap">Value is what you get.</div><div class="type" style="position:absolute;left:44px;bottom:30px;font-size:29px">Warren Buffett, quoting Ben Graham</div>', t(111.3) - a, -1, True, 'left')
a = t(112.75); s.z = 700; hold = t(115.4) - a
ai(s, 'ai_swirl', a, hold, dim=.15)
s.stamp(['KOPI BUTA:', 'SETIA ATAU LOMPAT?'], a + .15, 960, 500, 176, hold - .15, -4, bg='#F3E9DC')
s.lower('Aiman', 'GROUP LEADER', t(115.9), 3.6, 96, 770)

s = scene('A3', dur('suspects')); s.bg(); t = lambda x: T('suspects', x); frame(s, 'suspects', 0, 270, 70, 460, 823)
s.typed('THE SUSPECTS', .15, 860, 90, 46, None, cps=.05)
for n, (nm, a, b, l1, l2, ql) in enumerate((('Neesa', 121.33, 125.7, 'claims: one brand, every time', '"One sip and\nI can tell."', 123.7), ('Ainin', 125.7, 133.03, 'claims: no brand, only promos', '"Got voucher\nor not?"', 130.8), ('Iskandar', 133.03, 137.05, 'claims: no feelings', '"Per ringgit, bro."', 135.6))):
    a, b = t(a) + .12, t(b); h = b - a - .02 if n < 2 else None
    s.write(nm, a, 850, 180, 190, h, cls='sk', dur=.5); s.typed(l1, a + .4, 866, 400, 38, h and h - .4, cps=.012, sound=False)
    s.write(l2, t(ql), 856, 500, 120, h and b - t(ql) - .02, sound=False); s.stamp(f'SUSPECT {n+1}', a + .8, 1560, 860, 104, h and h - .8, -7)
    s.draw(a + .5, 860, 462, 800, 20, [(wob(s.rnd, (0, 10), (780, 6), 4), AMBER, 9)], h and h - .5, sound=False)

# ================= B: BACKGROUND, as four exhibits =================
t = lambda x: T('B1', x)
s = scene('B1', dur('B1')); s.bg(); s.card(0, 42, 62, 1136, 854, '', None, 0, True, 'up', '#FFFFFF', sound=False); s.z += 1
put(s, 'B1', rect=(60, 80, 1100, 818), push=False); partcard(s, 'B', 'The Background', 'ai_desk')
def exhibit(L, a, b, title):
    s.typed(f'EXHIBIT {L}', a, 1270, 96, 44, b - a if b else None, cps=.04, sound=False); s.write(title, a + .3, 1262, 146, 74 if len(title) < 18 else 58, b - a - .3 if b else None, cls='sk')
    s.draw(a + .6, 1270, 232, 560, 20, [(wob(s.rnd, (0, 8), (550, 6), 4), AMBER, 9)], b - a - .6 if b else None, sound=False)
e1 = t(156.1); exhibit('A', 1.6, e1, 'Regular iced latte')
for k, ((b, v), at) in enumerate(zip(P.items(), (140.3, 142.4, 145.0))):
    a = t(at); y = 270 + k * 100
    s.write(b, a, 1262, y, 68, t(146.9) + 7 - a, sound=False); s.write(rm(v), a + .15, 1560, y - 2, 70, t(146.9) + 7 - a - .15, cls='sk', sound=False)
a = t(147.2); s.highlight('RM2.80 gap', a, 1262, 590, 80, e1 - a, w=560, sound=True)
a = t(150.4); s.write('x 5 cups a week', a, 1266, 696, 66, e1 - a, sound=False); a = t(152.0); s.write('= RM14', a, 1266, 768, 100, e1 - a, ORANGE, 'sk')
e2 = t(168.5); exhibit('B', e1, e2, 'January 2025'); a = t(163.4)
s.write('Luckin opens in Malaysia', t(159.8), 1262, 290, 60, e2 - t(159.8), sound=False); s.draw(t(160.6), 1420, 400, 260, 260, s.cup(130, 235, 1.45), e2 - t(160.6), .1, .4); s.stamp(['FIRST CUP', 'RM2.99'], t(165.2), 1550, 745, 96, e2 - t(165.2), -6)
e3 = t(180.8); exhibit('C', e2, e3, '30-31 October 2025'); a = t(175.0)
s.write('Luckin: every drink', t(173.6), 1262, 290, 64, e3 - t(173.6), sound=False); s.stamp('RM3.99', a, 1550, 510, 190, e3 - a, -5); s.write('Klang Valley outlets,\nexcept one', t(177.3), 1262, 690, 62, e3 - t(177.3), sound=False)
e4 = t(188.3); exhibit('D', e3, e4, 'Kenangan'); a = t(182.8); s.draw(a, 1290, 300, 520, 280, s.cup(110, 250, 1.4) + s.cup(400, 250, 1.4, ORANGE) + [(wob(s.rnd, (225, 160), (285, 160), 2), INK, 7), (wob(s.rnd, (255, 130), (255, 190), 2), INK, 7)], e4 - a, .08, .3)
s.write('buy one, free one', a + .3, 1262, 620, 76, e4 - a - .3, sound=False); s.write('at new outlets', t(185.6), 1262, 710, 62, e4 - t(185.6), sound=False)
s.typed('Sources: see written report', 1.8, 1270, 896, 28, e4 - 1.8, cps=.005, sound=False)
a = e4; e5 = t(193.4); s.write('Not a taste fight.', a, 1262, 330, 84, e5 - a); s.highlight('A price fight.', t(191.2), 1262, 450, 92, e5 - t(191.2), w=580, sound=True)
s.typed('OUR QUESTION', e5, 1270, 96, 44, None, cps=.04, sound=False); s.write('If they feel\nsimilar, can a', t(194.6), 1262, 190, 92, None, cls='hand'); s.write('small price change', t(197.2), 1262, 400, 80, None, cls='hand', sound=False); s.highlight('move us?', t(198.6), 1262, 520, 124, None, w=540, sound=True)

# ================= C: THE EVIDENCE (real footage leads) =================
s = scene('C1', dur('C1a', 'C1b', 'C1c', 'C1d', 'C1e', 'C1f', 'C1g')); o = 0; at_ = {}
for k in ('C1a', 'C1b', 'C1c', 'C1d', 'C1e', 'C1f', 'C1g'): at_[k] = o; z = s.z; s.z = 5; o = put(s, k, o, push=False, audio=k not in ('C1b', 'C1d', 'C1f')); s.z = z
partcard(s, 'C', 'The Evidence'); t = lambda k, x: round(at_[k] + T(k, x), 3); tag(s, 'ROUND 1: THE BLIND TEST', 1.6)
s.lower('Neesa', 'ONE-SIP EXPERT (HER CLAIM)', t('C1a', 209), 4.2, 1000, 90)
a = at_['C1b']; s.write('pouring in secret... shhh', a + .3, 640, 190, 96, 4, PAPER); flash(s, a)
a = at_['C1d']; s.typed('TASTING...', a, 650, 58, 38, SH['C1d']['dur'] + SH['C1e']['dur'] + SH['C1f']['dur'], plate=True, cps=.1); 
a = t('C1g', 328.9); s.stamp('WRONG!', t('C1g', 330.6), 1150, 200, 190, t('C1g', 331.5) - t('C1g', 330.6) + 1.1, -9)
a = t('C1g', 331.9); s.card(a, 1330, 70, 520, 260, '<div class="type" style="padding:34px 40px 0;font-size:31px">SHE SAID: ZUS</div><div class="type" style="padding:16px 40px 0;font-size:31px">IT WAS:</div><div class="sk" style="padding:4px 40px;font-size:92px">Kenangan</div>', t('C1g', 333.2) - a + .35, 2, True, 'drop')
a = t('C1g', 333.6); bt = D['blind_test']; s.card(a, 610, 80, 700, 330, f'<div class="type" style="padding:38px 0 0;text-align:center;font-size:38px">ALL FOUR OF US, BLIND</div><div class="sk" style="text-align:center;font-size:170px">{bt["guessed_right"]} / {bt["of"]}</div>', None, -1.5, True, 'drop'); s.fx('dun', a, .7)

t = lambda x: T('C3', x)
s = scene('C3', dur('C3')); put(s, 'C3', push=False); flash(s, .1); tag(s, 'ROUND 2: FLASH PROMO', .3)
a = t(339.0); s.card(a, 690, 50, 460, 360, '<div class="type" style="padding:34px 38px 0;font-size:34px">BUDGET: RM20</div>' + ''.join(f'<div class="hand" style="position:absolute;left:38px;top:{102+k*118}px;font-size:62px">{n}</div><div class="sk" style="position:absolute;left:230px;top:{104+k*118}px;font-size:66px">RM10</div>' for k, n in enumerate(('ZUS', 'Luckin'))), t(346.6) - a, 1.5, True, 'right')
a = t(348.0); s.stamp(['LUCKIN', 'RM5 TODAY'], a, 1520, 230, 128, t(350.4) - a, -7, bg='#F3E9DC')
a = t(353.6); s.card(a, 1400, 50, 480, 250, '<div class="type" style="padding:30px 38px 0;font-size:31px">SAME RM20</div><div class="hand" style="padding:4px 38px 0;font-size:62px;line-height:1">3 Luckin a week<br>+ ZUS every other week</div>'.replace('62px', '46px'), t(359.3) - a, -1.5, True, 'right')
a = t(363.3); s.draw(a, 80, 330, 760, 260, s.cup(90, 220, 1.3) + [(wob(s.rnd, (190, 140), (300, 138), 3), ORANGE, 10), (rough_poly(s.rnd, [(266, 106), (304, 138), (270, 172)], 2, False), ORANGE, 10)] + s.cup(400, 220, 1.3) + s.cup(540, 220, 1.3) + s.cup(680, 220, 1.3), t(366.3) - a, .07, .25)
a = t(366.6); s.write('cheaper = richer?', a, 90, 330, 130, None); s.highlight('Keep that question.', t(369.6), 96, 520, 76, None, 'hand', sound=True)

t = lambda x: T('C4', x)
s = scene('C4', dur('C4')); put(s, 'C4', push=False); flash(s, .1); tag(s, 'ROUND 3: HOW HAPPY IS EACH CUP?', .3)
sc = D['ainin_scores']
for k, (key, at) in enumerate((('cup1', 375.5), ('cup2', 388.0), ('cup3', 400.4))):
    a = t(at); b = t(404.7); s.card(a, 1450, 60 + k * 190, 400, 172, f'<div class="type" style="padding:26px 30px 0;font-size:30px">CUP {k+1}</div><div class="sk" style="position:absolute;left:30px;top:60px;font-size:92px">{sc[key]}</div><div class="hand" style="position:absolute;left:{160 if sc[key] > 9 else 105}px;top:86px;font-size:56px">points</div>', None, (-1.5, 1, -1)[k], True, 'left')
    s.draw(a + .25, 1720, 75 + k * 190, 120, 140, s.cup(60, 135, (.95, .7, .42)[k], (AMBER, ORANGE, INK)[k]), None, .06, .3, sound=False)
a = t(404.6); s.card(a, 770, 34, 560, 250, f'<div class="type" style="padding:32px 38px 0;font-size:31px">OUR GROUP: 2ND CUP AT RM2?</div><div class="sk" style="padding:8px 38px 0;font-size:70px">{D["yes_rm2"]} said yes</div><div class="sk" style="padding:0 38px;font-size:70px">{D["no_rm2"]} said no</div>'.replace('31px', '29px'), None, 1.5, True, 'right')

t = lambda x: T('C5', x)
s = scene('C5', dur('C5')); put(s, 'C5', push=False); flash(s, .1); tag(s, 'ROUND 4: PROMO OVER', .3)
a = t(409.2); s.stamp('BACK TO ZUS?', a, 1500, 190, 130, t(414) - a, -5, bg='#F3E9DC')

t = lambda x: T('confess', x)
s = scene('C6', dur('confess')); s.bg(True); frame(s, 'confess', 0, 270, 70, 460, 823); s.typed('CONFESSION ROOM', .1, 860, 90, 46, None, PAPER, cps=.05)
for n, (nm, a, b, l1, w1, l2, w2) in enumerate((('Iskandar', 426.63, 430.45, 'You call it betrayal.', 426.7, 'My calculator\ncalls it Tuesday.', 428.2), ('Ainin', 430.45, 433.5, 'A loyalty problem?', 430.8, 'A notification\nproblem.', 431.9), ('Neesa', 433.5, 437.4, "I wasn't tasting\nthe coffee.", 433.6, 'I was tasting my\nown confidence.', 435.0))):
    a, b = t(a), t(b); h = b - a - .02 if n < 2 else None; a = max(a, .12)
    s.write(nm, a, 854, 170, 110, h, AMBER, 'sk', dur=.4, sound=False); s.write(l1, t(w1) + .1, 856, 320, 96, h and b - t(w1) - .12, PAPER, dur=.5); s.write(l2, t(w2), 856, 560, 128, h and b - t(w2) - .02, PAPER, dur=.6, sound=False)

# ================= D: hand-drawn graphs, drawn in time with the explanation =================
def graph(sid, no, title, points, first=False):
    """Drawing big on the left, never covered; speaker top right; key words appear when they are said."""
    s = scene(sid, dur(sid)); s.bg(); T_ = s.dur; s.card(0, 50, 48, 1270, 858, '', None, 0, True, 'up', '#FFFFFF', sound=False); s.z += 1
    s.html.append(f'<video id="{sid}-g" class="clip" src="assets/drawings/synced/{sid}.mp4" muted playsinline data-start="0" data-duration="{T_:g}" data-track-index="3" style="position:absolute;left:76px;top:74px;width:1218px;height:806px;z-index:{s.z}"></video>')
    put(s, sid, 0, rect=(1366, 56, 510, 400), push=False); s.draw(.1, 1366, 56, 510, 400, [(rough_poly(s.rnd, [(0, 0), (510, 0), (510, 400), (0, 400)], 3), INK, 6)], sound=False)
    s.typed(f'GRAPH {no}', .3, 1370, 480, 32, None, cps=.03, sound=False); s.write(title, .5, 1364, 514, 60 if len(title) < 17 else 46, None, cls='sk', sound=False)
    for n, (kind, tx, x, col) in enumerate(points):
        a = T(sid, x); b = T(sid, points[n + 1][2]) if n + 1 < len(points) else None; h = b - a - .02 if b else None
        if kind == 'mark': s.highlight(tx, a, 1362, 640, min(70, int(900 / len(tx))), h, w=516, sound=True)
        elif kind == 'big': s.write(tx, a, 1364, 618, 86, h, col, 'sk')
        else: s.write(tx, a, 1364, 620, 66, h, col)
    if first: partcard(s, 'D', 'The Graphs')
    return s
I_, O_, T__ = INK, ORANGE, TEAL
graph('D1', 1, 'Indifference curve', (('big', f'{bt["guessed_right"]} out of {bt["of"]}\nright', 694.2, O_), ('hand', 'random guess:\n1 in 6', 697.6, I_), ('mark', 'CLOSE SUBSTITUTES', 705.0, I_), ('hand', 'every point on U1:\nequally happy', 709.0, I_), ('hand', 'slope = MRS\nit falls as we\nmove right', 712.4, I_), ('mark', 'HIGHER = HAPPIER', 720.0, I_)), True)
graph('D2', 2, 'Budget line', (('hand', 'RM20 to spend,\nboth RM10', 728.4, I_), ('big', '2 cups', 732.2, I_), ('hand', 'Luckin drops\nto RM5', 734.2, O_), ('big', 'PIVOT\n4 cups', 737.6, O_), ('hand', 'M = PxQx + PyQy', 742.2, I_), ('hand', '20 / 10 = 2 cups\n20 / 5 = 4 cups', 749.6, I_), ('hand', 'slope = -Px / Py\n-1 becomes -1/2', 757.4, I_), ('hand', 'ZUS price same,\nso J stays', 767.4, I_), ('big', 'Some of us.\nNot all.', 771.6, O_), ('mark', 'PRICE + LOYALTY', 776.0, I_)))
graph('D3a', 3, 'Substitution + income', (('hand', 'Why switch AND\nbuy more?', 782.6, I_), ('hand', 'start: B on U1', 788.2, I_), ('hand', 'Luckin cheaper:\nJK becomes JK"', 798.2, O_), ('hand', 'end: E on U2', 803.6, I_), ('hand', 'red line J*K*:\nnew price,\nold happiness', 809.4, RED), ('big', 'B to T\nSWAP', 820.2, O_), ('hand', 'substitution:\nLuckin is\nrelatively cheaper', 823.8, O_), ('big', 'T to E\nMORE', 829.8, T__), ('hand', 'income effect:\nreal income up', 833.0, T__), ('mark', 'TOTAL: XB to XE', 841.8, I_), ('hand', 'some of us swapped,\nnot all of us', 846.8, I_)))
graph('D3b', 4, 'PCC + demand curve', (('hand', 'An example buyer,\nnot our data', 856.4, I_), ('hand', 'only the Luckin\nprice changes', 859.4, O_), ('hand', 'RM10: A\nRM8: B\nRM5: C', 867.0, I_), ('hand', 'join A, B, C\n= PCC', 879.6, I_), ('mark', 'DEMAND CURVE', 885.2, I_), ('hand', 'RM10: 1 cup\nRM8: 1.2 cups\nRM5: 1.6 cups', 894.4, I_), ('big', 'cheaper,\nmore cups', 902.4, O_)))
graph('D3c', 5, 'Marginal utility', (('hand', 'total utility:\n12, 18, 20', 910.6, RED), ('hand', 'still rising, but\nby less each time', 915.6, I_), ('hand', 'MU = change in TU\nper extra cup', 918.6, I_), ('big', f'{sc["cup1"]}, {sc["cup2"]}, {sc["cup3"]}', 926.6, O_), ('mark', 'DIMINISHING MU', 931.6, I_), ('hand', 'MU per ringgit:\ncup 1, RM10 = 1.2\ncup 2, RM2 = 3.0', 937.4, I_), ('big', f'{D["yes_rm2"]} of {D["n_people"]}\nsaid yes', 944.6, O_), ('mark', 'MUx/Px = MUy/Py', 953.4, I_), ('hand', 'two said no:\nnot worth\neven RM2', 961.2, I_)))

# ================= E: VERDICT =================
t = lambda x: T('E1', x)
s = scene('E1', dur('E1')); put(s, 'E1', push=False); partcard(s, 'E', 'The Verdict', 'ai_splash')
pts = (('SHORT RUN', 'consumers win', 974.9), ('BRANDS', 'new customers, but they can leave', 980.2), ('SMALL CAFES', 'compete on space + service', 988.0), ('LONG RUN', 'promos shrink or prices rise', 995.0))
for k, (a, b, x) in enumerate(pts):
    at = t(x); nx = t(pts[k + 1][2]) if k < 3 else None; w = max(560, len(b) * 23 + 90)
    s.card(at, 1860 - w, 60, w, 215, f'<div class="sk" style="padding:30px 40px 0;font-size:74px">{a}</div><div class="hand" style="padding:2px 40px;font-size:58px;white-space:nowrap">{b}</div>', nx - at - .1 if nx else None, (-1.2, 1)[k % 2], True, 'right')

t = lambda x: T('E2', x)
s = scene('E2', dur('E2')); s.bg()   # evidence board: the five drawings pinned up and joined by string
put(s, 'E2', 0, rect=(1130, 560, 400, 236), push=False); s.draw(.1, 1130, 560, 400, 236, [(rough_poly(s.rnd, [(0, 0), (400, 0), (400, 236), (0, 236)], 3), INK, 6)], sound=False)
s.typed('THE EVIDENCE BOARD', .1, 80, 40, 40, None, cps=.04)
G = (('G1_ic', 'EASY SWAPPING', 1004.7), ('G2_budget', 'PIVOT', 1008.2), ('G3_hicks', 'SWAP + MORE', 1011.4), ('G4_pcc_demand', 'CHEAPER, MORE CUPS', 1013.6), ('G5_tu_mu', 'LESS EACH CUP', 1015.8)); pos = [(80, 110), (690, 120), (1300, 105), (80, 535), (620, 545)]; ats = [t(g[2]) for g in G]
for k, ((g, lab, _), (x, y)) in enumerate(zip(G, pos)):
    W = 530 if k < 3 else 480
    s.card(ats[k], x, y, W, 400, f'<img alt="" src="assets/drawings/{g}.png" style="position:absolute;left:18px;top:18px;width:{W-36}px;height:304px;object-fit:contain"><div class="sk" style="position:absolute;left:0;width:{W}px;top:332px;text-align:center;font-size:{44 if len(lab) < 16 else 40}px">{lab}</div>', None, (-1.5, 1, -1, 1.4, -1)[k], True, 'drop', '#FFFFFF')
runs = [[(612, 250), (688, 262)], [(1222, 262), (1298, 250)], [(1560, 508), (1540, 524), (330, 524), (322, 534)], [(562, 740), (618, 748)]]
for k, pts_ in enumerate(runs):   # string only through the gaps, never over a drawing
    s.draw(ats[k + 1] + .4, 0, 0, 1920, 1080, [(''.join(wob(s.rnd, pts_[j], pts_[j + 1], 1) for j in range(len(pts_) - 1)), ORANGE, 6), (''.join(rough_circle(s.rnd, *q, 8) for q in (pts_[0], pts_[-1])), ORANGE, 6)], sound=False, dur=.4)
s.stamp(['A VISIT,', 'NOT LOYALTY'], t(1023.6), 1722, 690, 60, None, -5, bg='#F3E9DC')

t = lambda x: T('tips', x)
s = scene('E3', dur('tips')); s.bg(); frame(s, 'tips', 0, 270, 70, 460, 823); s.typed('BEFORE YOU BUY', .1, 860, 90, 46, None, cps=.05)
for n, (nm, a, b, l) in enumerate((('Neesa', 1027.4, 1030.1, 'You may be\npaying for\nthe logo.'), ('Iskandar', 1030.1, 1032.57, 'You only save\nif you wanted\nthe cup.'), ('Ainin', 1032.57, 1036.0, 'Know your\ncoffee budget\nfirst.'))):
    a, b = t(a) + .08, t(b); h = b - a - .02 if n < 2 else None
    s.typed(f'TIP {n+1}: {nm.upper()}', a, 866, 230, 44, h, cps=.01, sound=False); s.write(l, a + .1, 850, 310, 150, h and h - .1, cls='sk', dur=.45)

t = lambda x: T('E3', x); v = dur('E3'); by = dur('bye')
s = scene('E4', v); put(s, 'E3', 0, push=False)
a = t(1039.2); s.card(a, 60, 90, 760, 400, '<div class="hand" style="padding:44px 46px 0;font-size:82px;line-height:1">Consumption is the sole end and purpose of all production.</div><div class="type" style="position:absolute;left:48px;bottom:30px;font-size:30px">Adam Smith</div>', t(1043.6) - a, -1.2, True, 'left')
a = t(1044.1); s.write('Brands can fight.', a, 90, 160, 112, t(1047.4) - a, PAPER); a = t(1045.8); s.write('We decide.', a, 90, 300, 150, t(1047.4) - a, AMBER, 'sk')
a = t(1047.9); s.write('Setia... atau lompat?', a, 90, 200, 120, t(1051.8) - a, PAPER); a = t(1053.4); s.stamp('LOMPAT!', a, 400, 290, 205, v - a, -8, bg='#F3E9DC'); s.fx('dun', a, .5)

# the group's own pick: a coffee-counter comedy, full length as Aiman asked, credited on screen (clips.json). The list counts what the barista asks.
s = scene('E5', SH['klip_susu']['dur']); s.bg(); frame(s, 'klip_susu', 0, 270, 70, 460, 823); s.typed('MEANWHILE, AT THE COUNTER', .3, 860, 84, 46, None, cps=.03)
s.write('So many choices...', 1.0, 850, 150, 112, None, cls='sk', dur=.6, sound=False)
for n, (x, c) in enumerate(((4.7, 'Which flavour?'), (10.9, 'Hot or cold?'), (13.0, 'Medium or large?'), (14.9, 'Dark or medium roast?'), (27.8, 'Which milk?'), (44.9, 'Signature syrup?'), (49.8, 'Coffee art?'))):
    s.write(f'{n + 1}. {c}', x, 866, 310 + n * 74, 64, None, ORANGE if n == 6 else INK, dur=.35, sound=False)
s.typed('Clip: ADNOC Oasis, social media video', .8, 866, 862, 30, None, cps=.005, sound=False)

s = scene('E6', by + 4.6); c = 0; s.bg(True); put(s, 'bye', 0, push=False); s.z = 700; k_ = min(SH['ai_end']['dur'], s.dur)
ai(s, 'ai_end', 0, k_); s.z = 710
s.card(c, 260, 90, 1400, 800, '', None, -.6, True, 'drop')
m_ = dict(mid, sound=False)
s.write('ECO539 Group 6', c + .1, 0, 160, 170, cls='sk', dur=.4, **m_); s.write(' · '.join(MEM), c + .5, 0, 350, 92, dur=.5, **m_); s.write('Thank you, Madam', c + .9, 0, 465, 72, dur=.4, **m_)
s.typed('Activity with our 4 members. Informal, not a survey.', c + 1.1, 0, 585, 34, cps=.008, w=1920, align='center', sound=False)
s.typed('Sources: see written report', c + 1.4, 0, 640, 34, cps=.01, w=1920, align='center', sound=False)
s.typed('Theme: The Pink Panther Theme, Henry Mancini.  AI visuals: Krea.  Memes: Daizumu Meme Recap', c + 1.7, 0, 695, 30, cps=.01, w=1920, align='center', sound=False)
s.draw(c + .8, 730, 750, 460, 125, s.cup(80, 118, .7) + s.cup(180, 118, .7) + s.cup(280, 118, .7) + s.cup(380, 118, .7), None, .06, .3, sound=False)
