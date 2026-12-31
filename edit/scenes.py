# Film, scene by scene. Times are seconds inside each scene; move a cue with edit/cues.json.
SRC = 'Sources: mykopi.my (2026); The Star (2025); SAYS (2025); EverydayOnSales (2026)'
P = D['prices_latte']

# ================= A: HOOK =================
s = scene('A1', 15); s.bg(True)
s.typed('CASE FILE 06', .3, 0, 380, 130, 3.7, PAPER, .11, w=1920, align='center')
s.stamp('CLASSIFIED', 2.2, 960, 690, 180, 1.8)
put(s, 'A1x', 4, who='REACTION 1', lines='Strongest real reaction from the reveal.')
put(s, 'A1y', 8, who='REACTION 2', lines='Second strongest real reaction.')
s.fx('whoosh', 3.9, .7); s.fx('whoosh', 7.9, .7)
s.z = 400; s.html.append('<img id="A1-end" class="clip full" alt="" src="assets/img/dark.jpg" data-start="12" data-duration="3" data-track-index="95" style="z-index:399">')
s.write("What if you couldn't see the logo?", 12.1, 0, 440, 128, None, PAPER, w=1920, dur=1.2, align='center')
s.draw(13.3, 560, 610, 800, 40, [(wob(s.rnd, (10, 14), (790, 8), 4), AMBER, 9), (wob(s.rnd, (770, 26), (60, 30), 4), AMBER, 6)])

s = scene('A2', dur('A2a', 'A2b'))
e = put(s, 'A2a', 0, who='THE FOLDER', lines='Aiman opens the CLASSIFIED folder.'); put(s, 'A2b', e, who='AIMAN', lines='This is case file number six...')
s.lower('Aiman', 'GROUP LEADER', 6.2)
for k, (a, b) in enumerate((('RM2.99', 'first cup'), ('RM3.99', 'sale'), ('RM2', 'second cup'))):
    s.card(cue('A2', f'price{k+1}', 28 + k * 1.5), 1370 - (k % 2) * 50, 90 + k * 265, 440, 225, f'<div class="type" style="padding:24px 32px 0;font-size:28px">EVIDENCE {k+1}</div><div class="sk" style="padding:0 32px;font-size:92px">{a}</div><div class="hand" style="padding:0 32px;font-size:50px">{b}</div>', 7.5 - k * 1.5, (-3, 2, -2)[k], True, 'drop')
a = cue('A2', 'title', 45.2); s.z = 700
s.clip(a, 3, '<img alt="" src="assets/img/paper.jpg" style="width:1920px;height:1080px">', 'left:0;top:0;width:1920px;height:1080px', 'ti')
s.draw(a, 0, 0, 1920, 1080, s.cup(330, 930, 1.5) + s.cup(1590, 930, 1.5) + [(wob(s.rnd, (500, 900), (1420, 895), 6), INK, 4), (rough_poly(s.rnd, [(1380, 868), (1424, 895), (1384, 926)], 2, False), INK, 4)], 3, .06, .3)
s.stamp(['KOPI BUTA:', 'SETIA ATAU LOMPAT?'], a + .3, 960, 430, 176, 2.7, -4)

s = scene('A3', dur('A3a', 'A3b1', 'A3b2', 'A3b3', 'A3b4'))
e = put(s, 'A3a', 0, who='THE FOUR', lines='Everyone at the table with their own brand, logos away.')
s.typed('THE SUSPECTS', .4, 70, 58, 46, 3.4, plate=True, cps=.07)
for k, n in enumerate(MEM):
    key = f'A3b{k+1}'; photo(s, n, e + .7, 1470, 90, D['claims'][n], SH[key]['dur'] - .9)
    z = s.z; s.z = 5 + k; e = put(s, key, e, who=n.upper(), lines='Claims a favourite.'); s.z = z + 1

s = scene('A4', dur('A4')); put(s, 'A4', who='GAME MASTER', lines='Logos covered. No peeking. Good luck.')
s.lower(D['game_master'] or 'Game master', 'THE ONLY ONE WHO KNOWS', 3.6); scoreboard(s, 5.2, 1210, 120)

# ================= B: THEORY =================
s = scene('B1', dur('B1')); put(s, 'B1', who='AININ', lines='Background: prices and promos.'); partcard(s, 'B', 'Background + Theory')
s.lower('Ainin', 'BACKGROUND & BUDGET LINE', 1.8)
c = cue('B1', 'prices', 5.4); h1 = cue('B1', 'promos', 16) - c - .2
s.card(c, 1160, 110, 690, 690, '<div class="type" style="padding:44px 44px 0;font-size:38px">REGULAR ICED LATTE</div>', h1, 1, True, 'right')
for k, (b, v) in enumerate(P.items()):
    a = c + .9 + k * 1.7
    s.write(b, a, 1196, 238 + k * 125, 70, h1 - (a - c), sound=False); s.write(rm(v), a + .2, 1510, 236 + k * 125, 80, h1 - (a - c) - .2, cls='sk', sound=False)
    s.draw(a + .4, 1204, 330 + k * 125, 610, 12, [(wob(s.rnd, (0, 6), (600, 4), 3), INK, 2.5)], h1 - (a - c) - .4, sound=False)
s.highlight('About RM3 gap', c + 6.6, 1200, 640, 74, h1 - 6.6, w=600, sound=True)
c2 = cue('B1', 'promos', 16); h2 = s.dur - c2 - 1
s.draw(c2, 1200, 120, 40, 730, [(wob(s.rnd, (20, 0), (18, 720), 6), INK, 5)], h2, dur=1.2)
for k, (a, b, d_) in enumerate((('Jan 2025', 'Luckin RM2.99', 'first cup'), ('Oct 2025', 'Luckin RM3.99', 'for two days'), ('Kenangan', 'RM2', 'second cup'))):
    q = c2 + .8 + k * 2.6
    s.draw(q, 1198, 215 + k * 245, 44, 44, [(rough_circle(s.rnd, 22, 22, 15), ORANGE, 6)], h2 - (q - c2), sound=False)
    s.card(q, 1290, 120 + k * 245, 530, 215, f'<div class="type" style="padding:26px 34px 0;font-size:32px">{a}</div><div class="sk" style="padding:4px 34px 0;font-size:70px">{b}</div><div class="hand" style="padding:0 34px;font-size:50px">{d_}</div>', h2 - (q - c2), (-1.5, 1.2, -1)[k], True, 'right')
s.typed(SRC, c + 1, 1010, 872, 21, None, cps=.004, sound=False, plate=True)

def lesson(s, at, no, title, words, hold, col=AMBER):
    s.card(at, 1180, 90, 660, 200, f'<div class="type" style="padding:28px 40px 0;font-size:34px">LESSON {no}</div><div class="sk" style="padding:4px 40px;font-size:{74 if len(title) < 16 else 60}px">{title}</div>', hold, -1.2, True, 'right')
def plate(s, at, hold, x=1180, y=320, w=660, h=510): s.card(at, x, y, w, h, '', hold, .8, False, 'right', sound=False)
def axes(s, x0=70, y0=430, x1=590, y1=40): return [(wob(s.rnd, (x0, y1), (x0, y0), 3), INK, 4), (wob(s.rnd, (x0, y0), (x1, y0), 3), INK, 4)]

s = scene('B2', dur('B2')); put(s, 'B2', who='NEESA', lines='Budget line, indifference curve, MRS.')
s.lower('Neesa', 'INDIFFERENCE CURVES', .6)
b = cue('B2', 'lesson2', 6.2); lesson(s, .7, 1, 'Budget line', '', b - .9); plate(s, 1.2, b - 1.4)
def basket(at, hold):  # what you can afford: a wallet and cups, no graph
    s.draw(at, 1200, 340, 620, 330, [(rough_poly(s.rnd, [(40, 110), (250, 110), (250, 270), (40, 270)], 3), INK, 4), (wob(s.rnd, (40, 150), (250, 150), 3), INK, 3), (rough_circle(s.rnd, 215, 200, 14), INK, 4), (wob(s.rnd, (275, 195), (350, 192), 3), ORANGE, 6), (rough_poly(s.rnd, [(328, 172), (352, 192), (330, 214)], 2, False), ORANGE, 6)] + s.cup(430, 270, 1.05) + s.cup(550, 270, 1.05), hold, .12, .35)
basket(1.7, b - 1.9); s.highlight('what you can afford', 2.8, 1215, 700, 58, b - 3, 'hand')
lesson(s, b, 2, 'Indifference curve', '', None); plate(s, b + .5, None)
s.draw(b + 1, 1200, 340, 620, 330, s.cup(120, 260, 1.05) + s.cup(230, 260, 1.05) + s.cup(500, 260, 1.05, ORANGE) + [(wob(s.rnd, (320, 165), (400, 162), 2), ORANGE, 7), (wob(s.rnd, (322, 192), (402, 190), 2), ORANGE, 7)], None, .1, .35)
s.highlight('equally happy', cue('B2', 'happy', b + 3), 1260, 690, 66, cue('B2', 'mrs', b + 6.4) - cue('B2', 'happy', b + 3), 'hand')
s.highlight('MRS = how much you give up', cue('B2', 'mrs', b + 6.4), 1195, 690, 52, cue('B2', 'convex', b + 13) - cue('B2', 'mrs', b + 6.4), 'hand', w=630)
s.highlight('MRS falls as you get more', cue('B2', 'convex', b + 13), 1195, 690, 54, None, 'hand', w=630)

s = scene('B3', dur('B3')); put(s, 'B3', who='ISKANDAR', lines='Substitution, income, marginal utility.')
s.lower('Iskandar', 'HICKS, DEMAND & UTILITY', .6)
b = cue('B3', 'lesson4', 14.8); lesson(s, .8, 3, 'Price falls: 2 effects', '', b - 1)
for k, (t_, w_, col, at) in enumerate((('SUBSTITUTION', 'swap to the cheaper one', ORANGE, cue('B3', 'sub', 4.6)), ('INCOME', 'feel richer, buy more', TEAL, cue('B3', 'inc', 8.4)))):
    s.card(at, 1180, 330 + k * 255, 660, 225, f'<div style="position:absolute;left:0;top:0;width:18px;height:225px;background:{col}"></div><div class="sk" style="padding:34px 56px 0;font-size:78px">{t_}</div><div class="hand" style="padding:2px 56px;font-size:54px">{w_}</div>', b - at - .2, (1, -1)[k], False, 'right')
lesson(s, b, 4, 'Diminishing MU', '', None); plate(s, b + .5, None)
s.draw(b + 1.2, 1200, 340, 620, 330, s.cup(110, 280, 1.45) + s.cup(320, 280, 1.05) + s.cup(500, 280, .7), None, .22, .4)
s.write('each extra cup gives less', b + 2.6, 1215, 650, 56, cue('B3', 'rule', b + 7) - b - 2.6, sound=False)
s.highlight('MUx / Px = MUy / Py', cue('B3', 'rule', b + 7), 1205, 655, 68, None, 'hand', w=610)

s = scene('B4', dur('B4')); put(s, 'B4', who='AIMAN', lines='Theory done. Now we test it on ourselves.')
s.card(1.1, 70, 560, 1780, 370, '', None, 0, False, 'up')
for k, n in enumerate(('1 Blind latte', 'Bonus mocha', '2 Flash promo', '3 Second cup', '4 Promo over')):
    x = 110 + k * 346; r = s.rnd; ic = [(rough_circle(r, 110, 105, 98), INK, 4)]
    ic += {0: s.cup(110, 170, .9), 1: s.cup(85, 170, .8) + [(rough_poly(r, [(140, 110), (180, 110), (180, 150), (140, 150)], 2), INK, 4), (wob(r, (160, 110), (160, 150), 1) + wob(r, (140, 130), (180, 130), 1), INK, 3)],
           2: [(rough_poly(r, [(50, 105), (90, 62), (172, 62), (172, 148), (90, 148)], 2), INK, 4), (rough_circle(r, 88, 105, 9), INK, 4), (wob(r, (115, 128), (155, 82), 2), ORANGE, 6)],
           3: s.cup(75, 165, .72) + s.cup(148, 165, .72), 4: [(rough_poly(r, [(45, 95), (175, 95), (175, 150), (45, 150)], 2), INK, 4), (wob(r, (60, 95), (110, 50), 2) + wob(r, (110, 50), (160, 95), 2), INK, 3), (wob(r, (68, 108), (152, 138), 2) + wob(r, (152, 108), (68, 138), 2), ORANGE, 5)]}[k]
    s.draw(1.6 + k * .4, x, 580, 220, 220, ic, None, .05, .3, sound=False)
    s.write(n, 1.8 + k * .4, x - 45, 806, 48, None, w=310, align='center', sound=False)

# ================= C: THE EVIDENCE (real footage leads) =================
s = scene('C1', dur('C1a', 'C1b', 'C1c'))
e = put(s, 'C1a', who='NEESA', lines="Here's what's happening..."); partcard(s, 'C', 'The Evidence'); s.lower('Neesa', 'EXPLAINS ROUND 1', 1.8, 3.2)
z = s.z; s.z = 5; m = put(s, 'C1b', e, who='BLIND LATTE', lines='Everyone tastes A, B, C and hides the answer.'); put(s, 'C1c', m, who='REACTIONS', lines='Thinking faces, writing hands.'); s.z = z
s.typed('ROUND 1: BLIND LATTE', 1.7, 70, 58, 38, None, cps=.05, plate=True, sound=False)
s.draw(e + .8, 1530, 60, 330, 190, s.cup(50, 160, .85, PAPER) + s.cup(160, 160, .85, PAPER) + s.cup(270, 160, .85, PAPER), 6, .08, .3,
       ''.join(f'<div class="sk" style="position:absolute;left:{x}px;top:78px;font-size:46px;color:{AMBER}">{c}</div>' for x, c in ((35, 'A'), (146, 'B'), (256, 'C'))))

s = scene('C2', dur('C2a', 'C2b')); e = put(s, 'C2a', who='NEESA', lines='The chocolate hides the coffee taste.'); z = s.z; s.z = 5; put(s, 'C2b', e, who='BLIND MOCHA', lines='X, Y, Z.'); s.z = z
roundtag(s, 'BONUS: BLIND MOCHA'); s.lower('Neesa', 'EXPLAINS THE BONUS', .8, 3)
s.draw(e + .8, 1530, 60, 330, 190, s.cup(50, 160, .85, PAPER) + s.cup(160, 160, .85, PAPER) + s.cup(270, 160, .85, PAPER), 5, .08, .3,
       ''.join(f'<div class="sk" style="position:absolute;left:{x}px;top:78px;font-size:46px;color:{AMBER}">{c}</div>' for x, c in ((35, 'X'), (146, 'Y'), (256, 'Z'))))

s = scene('C3', dur('C3a', 'C3b', 'C3c')); e = put(s, 'C3a', who='AININ', lines='Round two is about money, not taste.'); z = s.z; s.z = 5; m = put(s, 'C3b', e, who='PRICE CARDS', lines='Top-down: everyone points at a choice.'); put(s, 'C3c', m, who='REACTIONS', lines='Luckin is now RM5.'); s.z = z
roundtag(s, 'ROUND 2: FLASH PROMO'); s.lower('Ainin', 'EXPLAINS ROUND 2', .8, 3.2)
f = cue('C3', 'flash', e + 6); h = m + 6 - e
s.card(e + .6, 1440, 100, 400, 520, '<div class="type" style="padding:36px 36px 0;font-size:32px">BUDGET RM20</div>' + ''.join(f'<div class="sk" style="position:absolute;left:36px;top:{112+k*125}px;font-size:46px">{n}</div><div class="hand" style="position:absolute;left:36px;top:{158+k*125}px;font-size:62px">RM10</div>' for k, n in enumerate(P)), h, 1.5, True, 'right')
s.draw(f, 1465, 540, 170, 50, [(wob(s.rnd, (0, 34), (150, 6), 3), ORANGE, 9)], h - (f - e - .6), sound=False)
s.write('RM5!', f + .35, 1640, 486, 100, h - (f - e - .95), ORANGE, 'sk')

s = scene('C4', dur('C4a', 'C4b')); e = put(s, 'C4a', who='ISKANDAR', lines='Round three tests satisfaction.'); z = s.z; s.z = 5; put(s, 'C4b', e, who='SCORES', lines='Rate cups 1, 2, 3. RM2: yes or no?'); s.z = z
roundtag(s, 'ROUND 3: SECOND CUP'); s.lower('Iskandar', 'EXPLAINS ROUND 3', .8, 3.2)
q = cue('C4', 'result', e + 9); s.card(q, 1380, 120, 460, 330, f'<div class="type" style="padding:36px 40px 0;font-size:32px">SECOND CUP AT RM2?</div><div class="sk" style="padding:16px 40px 0;font-size:80px">{D["yes_rm2"]} said yes</div><div class="sk" style="padding:4px 40px;font-size:80px">{D["no_rm2"]} said no</div>', None, 1.5, True, 'right')

s = scene('C5', dur('C5a', 'C5b')); e = put(s, 'C5a', who='AIMAN', lines='What happens after the promo?'); z = s.z; s.z = 5; put(s, 'C5b', e, who='CARD 3', lines='All RM10. Stay, or go back?'); s.z = z
roundtag(s, 'ROUND 4: PROMO OVER'); s.lower('Aiman', 'EXPLAINS ROUND 4', .8, 3)
s.card(e + .8, 1400, 130, 440, 260, '<div class="type" style="padding:36px 40px 0;font-size:34px">ALL BACK TO RM10</div><div class="hand" style="padding:12px 40px;font-size:60px;white-space:nowrap">Stay, or go back?</div>', 5.5, -1.5, True, 'right')

s = scene('C6', dur('C6a', 'C6b')); e = put(s, 'C6a', who='THE KEY', lines='The game master opens the answer key.')
for k, n in enumerate(MEM): photo(s, n, .4 + k * .3, 96 + k * 446, 330, D['claims'][n], e - .6 - k * .3, 390)
s.write('Who do you think got it right?', 1.2, 0, 160, 110, e - 1.4, PAPER, w=1920, align='center')
z = s.z; s.z = 5; put(s, 'C6b', e, who='THE REVEAL', lines='The score is... zero.'); s.z = z
r = cue('C6', 'zero', e + 3); scoreboard(s, r - .8, 1220, 90, r); s.stamp('CASE CLOSED', cue('C6', 'closed', r + 4), 520, 790, 150)

# ================= D: hand-drawn graphs, drawn in time with the explanation =================
def graph(sid, key, who, title, word, result=None, note=None, first=False, wat=2, rat=6, rh=None):
    s = scene(sid, dur(key)); s.bg(); T = s.dur
    s.card(0, 50, 48, 1270, 858, '', None, -.4, True, 'up', '#FFFFFF')
    dn = SH[key]['draw']; syn = f'assets/drawings/synced/{sid}.mp4'; box = 'position:absolute;left:76px;top:74px;width:1218px;height:806px;object-fit:contain'
    still = find(dn, 'assets/drawings') ; s.z += 1
    if os.path.exists(syn): s.html.append(f'<video id="{sid}-g" class="clip" src="{syn}" muted playsinline data-start="0" data-duration="{T:g}" data-track-index="3" style="{box};z-index:{s.z}"></video>')
    elif still and still.endswith('.mp4'): s.html.append(f'<video id="{sid}-g" class="clip" src="{still}" muted playsinline data-start="0" data-duration="{T:g}" data-track-index="3" style="{box};z-index:{s.z}"></video>')
    elif still: s.html.append(f'<img id="{sid}-g" class="clip" alt="" src="{still}" data-start="0" data-duration="{T:g}" data-track-index="3" style="{box};z-index:{s.z}">')
    else:
        s.placeholder.append(f'drawings/{dn}'); s.write(f'{dn}', .4, 76, 330, 130, None, w=1218, align='center', cls='sk', sound=False); s.write('your hand-drawn graph goes here', .8, 76, 490, 62, None, w=1218, align='center', sound=False)
    P_ = [(0, 0), (510, 0), (510, 400), (0, 400)]
    put(s, key, 0, rect=(1366, 56, 510, 400), who=who.upper(), lines='Explains ' + title, push=False)
    s.draw(.1, 1366, 56, 510, 400, [(rough_poly(s.rnd, P_, 3), INK, 6)], sound=False)
    s.write(who, .4, 1366, 476, 74, None, cls='sk', sound=False); s.typed(title, .6, 1370, 556, 29, None, cps=.03, sound=False)
    s.highlight(word, cue(sid, 'word', wat), 1360, 618, min(68, int(860 / len(word))), None, w=520, sound=True)
    if result: s.write(result, cue(sid, 'result', rat), 1366, 724, 58, rh, sound=True)
    if note: s.write(note[0], cue(sid, 'note', note[1]), 1366, 724, 58, None, sound=True)
    if first: partcard(s, 'D', 'Diagrams + Analysis')
    return s
bt = D['blind_test']; sc = D['ainin_scores']
graph('D1', 'D1', 'Neesa', 'ROUND 1: INDIFFERENCE CURVE', 'MRS: 4, 3, 2, 1', f'{bt["guessed_right"]} out of {bt["of"]}\nguessed right', first=True, wat=20, rat=2.2)
graph('D2', 'D2', 'Ainin', 'ROUND 2: BUDGET LINE', 'PIVOT', D['switched_text'].replace(' to Luckin. ', '.\n'), wat=9, rat=36)
graph('D3a', 'D3a', 'Iskandar', 'HICKS DECOMPOSITION', 'SUBSTITUTION + INCOME', wat=24)
graph('D3b', 'D3b', 'Iskandar', 'PCC TO DEMAND', 'PCC to DEMAND', 'Example buyer,\nnot our data', wat=22, rat=1.2)
graph('D3c', 'D3c', 'Iskandar', 'ROUND 3: MARGINAL UTILITY', 'MU PER RINGGIT', f'Ainin: {sc["cup1"]}, {sc["cup2"]}, {sc["cup3"]}', (f'{D["yes_rm2"]} out of {D["n_people"]} said\nyes at RM2', 31), wat=26, rat=16, rh=14.8)
graph('D4', 'D4', 'Aiman', 'ROUND 4: BACK TO JK', 'PROMO OVER', 'A visit, not loyalty', wat=1.6, rat=8)

# ================= E: VERDICT =================
s = scene('E1', dur('E1a', 'E1b')); e = put(s, 'E1a', who='ROUND TABLE', lines='So who wins this coffee war?'); z = s.z; s.z = 5; put(s, 'E1b', e, who='CLOSE-UPS', lines='Cut to whoever is speaking.'); s.z = z; partcard(s, 'E', 'Conclusion')
pts = (('SHORT RUN', 'students win', 3.5), ('PROMO', 'a visit, not loyalty', 10), ('LONG RUN', 'prices could rise', 19), ('LIMIT', 'four of us, one day', 24))
for k, (a, b, at) in enumerate(pts):
    at = cue('E1', f'p{k+1}', at); nx = cue('E1', f'p{k+2}', pts[k+1][2]) if k < 3 else s.dur
    s.card(at, 1330, 110, 510, 215, f'<div class="sk" style="padding:32px 40px 0;font-size:74px">{a}</div><div class="hand" style="padding:2px 40px;font-size:58px">{b}</div>', nx - at - .15 if k < 3 else None, (-1.5, 1.2)[k % 2], True, 'right')

s = scene('E2', dur('E2')); s.bg()   # evidence board: the five drawings pinned up and joined by string
put(s, 'E2', 0, rect=(1130, 590, 560, 330), who='AIMAN', lines='Recap', push=False)
s.draw(.1, 1130, 590, 560, 330, [(rough_poly(s.rnd, [(0, 0), (560, 0), (560, 330), (0, 330)], 3), INK, 6)], sound=False)
s.typed('THE EVIDENCE BOARD', .3, 80, 40, 40, None, cps=.05)
G = (('G1_ic', 'EQUALLY HAPPY'), ('G2_budget', 'PIVOT'), ('G3_hicks', 'SWAP + MORE'), ('G4_pcc_demand', 'CHEAPER, MORE CUPS'), ('G5_tu_mu', 'LESS EACH CUP'))
pos = [(80, 110), (690, 120), (1300, 105), (80, 535), (620, 545)]; ats = [cue('E2', f'g{k+1}', 1.2 + k * 3) for k in range(5)]
for k, ((g, lab), (x, y)) in enumerate(zip(G, pos)):
    W = 530 if k < 3 else 480; im = f'assets/drawings/{g}.png'
    pic = f'<img alt="" src="{im}" style="position:absolute;left:18px;top:18px;width:{W-36}px;height:290px;object-fit:contain">' if os.path.exists(im) else f'<div class="hand" style="position:absolute;left:0;width:{W}px;top:125px;text-align:center;font-size:60px">{g}</div>'
    if not os.path.exists(im): s.placeholder.append(f'drawings/{g}.png')
    s.card(ats[k], x, y, W, 400, pic + f'<div class="sk" style="position:absolute;left:0;width:{W}px;top:326px;text-align:center;font-size:{44 if len(lab) < 16 else 40}px">{lab}</div>', None, (-1.5, 1, -1, 1.4, -1)[k], True, 'drop', '#FFFFFF')
# string runs only through the gaps between cards, never over a drawing
runs = [[(612, 250), (688, 262)], [(1222, 262), (1298, 250)], [(1560, 508), (1540, 524), (330, 524), (322, 534)], [(562, 740), (618, 748)]]
for k, pts_ in enumerate(runs):
    s.draw(ats[k + 1] + .4, 0, 0, 1920, 1080, [(''.join(wob(s.rnd, pts_[j], pts_[j + 1], 1) for j in range(len(pts_) - 1)), ORANGE, 6), (''.join(rough_circle(s.rnd, *q, 8) for q in (pts_[0], pts_[-1])), ORANGE, 6)], sound=False, dur=.4)

s = scene('E3', dur('E3a', 'E3b', 'E3c', 'E3d') + 4)
e = put(s, 'E3a', who='THREE TIPS', lines='Ainin, Neesa, Iskandar.')
for k, tx in enumerate(('Set a weekly coffee budget.', 'Try your own blind test.', 'Think per ringgit.')):
    at = cue('E3', f'tip{k+1}', .4 + k * 3); nx = cue('E3', f'tip{k+2}', .4 + (k + 1) * 3) if k < 2 else e
    s.card(at, 1130, 130, 710, 190, f'<div class="type" style="padding:28px 40px 0;font-size:30px">TIP {k+1}</div><div class="hand" style="padding:2px 40px;font-size:70px;white-space:nowrap">{tx}</div>', nx - at - .1, (-1.2, 1)[k % 2], True, 'right')
z = s.z; s.z = 5; v = put(s, 'E3b', e, who='AIMAN', lines='So, setia atau lompat?'); w_ = put(s, 'E3c', v, who='LOMPAT', lines='Hand writes LOMPAT on the worksheet.', audio=False); c = put(s, 'E3d', w_, who='CHEERS', lines='Hold for the end card.'); s.z = z
s.stamp('VERDICT: LOMPAT', cue('E3', 'verdict', v + 1.6), 1400, 260, 130, w_ - v - 1.6)
s.write('Brands can fight, but we decide.', cue('E3', 'decide', e + 3.4), 70, 70, 84, 4, PAPER)
s.z = 700; s.clip(c, None, '<img alt="" src="assets/img/paper.jpg" style="width:1920px;height:1080px">', 'left:0;top:0;width:1920px;height:1080px', 'ec')
s.card(c, 260, 90, 1400, 800, '', None, -.6, True, 'drop')
mid = dict(w=1920, align='center', sound=False)
s.write('ECO539 Group 6', c + .1, 0, 160, 170, cls='sk', dur=.4, **mid); s.write('   '.join(MEM), c + .3, 0, 350, 92, dur=.4, **mid)
s.write('Thanks to our game master', c + .45, 0, 465, 66, dur=.35, **mid)
s.typed('Activity with our 4 members. Informal, not a survey.', c + .5, 0, 585, 34, cps=.008, w=1920, align='center', sound=False)
s.typed('Sources: see written report', c + .6, 0, 640, 34, cps=.01, w=1920, align='center', sound=False)
s.draw(c + .4, 660, 690, 600, 180, s.cup(100, 170, 1) + s.cup(235, 170, 1) + s.cup(370, 170, 1) + s.cup(505, 170, 1), None, .04, .3, sound=False)
if CLIPS: s.typed('Clips: ' + ', '.join(sorted({q['credit'] for q in CLIPS})), c + .6, 0, 920, 26, cps=.004, w=1920, align='center', sound=False)
