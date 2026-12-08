import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import limb, T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, toni, leo, becco
from common import card_front, svg, hid

W = 215
TEXTS = json.load(open(HERE + '/texts.json'))


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def rg(gid, stops):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('radialGradient', st, id=gid, cx=.5, cy=.5, r=.5)


def sw(s=1):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def ripples(rnd, n, x0, x1, y0, y1, col='#ffffff', op=.5):
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); w = rnd.uniform(6, 14)
        out.append(P('M%s %s q%s -2 %s 0' % (f(x), f(y), f(w / 2), f(w)), 'none', stroke=col, stroke_width=1, stroke_opacity=op, stroke_linecap='round'))
    return ''.join(out)


def cloud(x, y, s=1, op=.9, col='#ffffff'):
    return G(E(0, 0, 26, 6, col), E(10, -5, 15, 6, col), E(-9, -4, 12, 5, col), opacity=op, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def reeds(x, yb, n=4, h=26, seed=1):
    rnd = random.Random(seed); o = []
    for i in range(n):
        dx = i * 3.2 - n * 1.6 + rnd.uniform(-1, 1); hh = h * rnd.uniform(.7, 1.1)
        o.append(P('M%s %s q%s %s %s %s' % (f(x + dx), f(yb), f(rnd.uniform(-3, 3)), f(-hh / 2), f(rnd.uniform(-4, 4)), f(-hh)), 'none', stroke='#4f7a3a', stroke_width=1.5, stroke_linecap='round'))
        if i % 2 == 0:
            o.append(E(x + dx + 1, yb - hh - 2, 1.5, 4.5, '#7a4a26', **sw(.6)))
    return ''.join(o)


def pile(x, ytop, ybot, w=3.4):
    return G(R(x - w / 2, ytop, w, ybot - ytop, '#6b4426', **sw(.8)), L(x - .4, ytop + 1, x - .4, ybot - 1, '#9a6a3c', .8))


def hut(x, yb, w=22, h=15, seed=1, pl=12, flag=False):
    """capanna su pali: x centro, yb = piano della piattaforma"""
    b = []
    for px in (x - w / 2 + 1.5, x - w / 6, x + w / 6, x + w / 2 - 1.5):
        b.append(pile(px, yb, yb + pl, 2.8))
    b.append(R(x - w / 2 - 2, yb - 1.6, w + 4, 3.4, '#a97a46', **sw(.8)))
    b.append(R(x - w / 2, yb - h, w, h - 1.6, '#e3c88a', **sw(.9)))
    for i in range(1, 5):
        b.append(L(x - w / 2 + i * w / 5, yb - h + 1, x - w / 2 + i * w / 5, yb - 2.4, '#b8964f', .7))
    b.append(R(x - 3, yb - h * .62, 6, h * .62 - 1.6, '#8b5a35', rx=1, **sw(.7)))
    b.append(P('M%s %s L%s %s L%s %s Z' % (f(x - w / 2 - 3), f(yb - h + 1), f(x), f(yb - h - 12), f(x + w / 2 + 3), f(yb - h + 1)), '#d9a43c', **sw(1)))
    for k in range(3):
        yy = yb - h - 1 - k * 3.6
        b.append(P('M%s %s L%s %s' % (f(x - w / 2 - 2 + k * 3.4), f(yy), f(x + w / 2 + 2 - k * 3.4), f(yy)), 'none', stroke='#a87a22', stroke_width=.7))
    return G(*b)


def boat(x, y, s=1, load=True, flip=False, pre=''):
    """barca a fondo piatto, x centro, y linea d'acqua"""
    b = [E(0, 2, 22, 3, '#0b2a4a', opacity=.25, stroke='none')]
    b.append(P('M-22 -6 L22 -6 L17 3 L-17 3 Z', '#9a6a3c', **sw(1.1)))
    b.append(P('M-20 -3 L20 -3', 'none', stroke='#6b4426', stroke_width=.8))
    if load:
        b.append(P('M-12 -6 q2 -10 8 -9 q6 -1 8 9 Z', '#e0cfa0', **sw(.9)))
        b.append(P('M2 -6 q1 -7 7 -7 q5 0 6 7 Z', '#c9a063', **sw(.9)))
    return G(*b, transform='translate(%s %s) scale(%s %s)' % (f(x), f(y), f(-s if flip else s), f(s)))


def raft(x, y, s=1):
    b = []
    for i in range(5):
        b.append(R(-14 + i * 5.6, -3, 5, 15, '#d9c25a', rx=2.4, **sw(.7)))
        b.append(L(-11.4 + i * 5.6, -1, -11.4 + i * 5.6, 10, '#b89a2e', .6))
    b.append(L(-15, 1, 15, 1, '#7a4a26', 1.4))
    b.append(L(-15, 8, 15, 8, '#7a4a26', 1.4))
    return G(E(0, 12, 17, 3, '#0b2a4a', opacity=.2, stroke='none'), *b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def sun_glow(pre, cx, cy):
    return rg(pre + 'sun', [(0, '#fff6c0', 1), (.5, '#ffe08a', .5), (1, '#ffe08a', 0)])


def sparkle(sx, sy, s=1):
    return P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7, transform='scale(%s)' % s)


def fisher(x, y, s=1, arm=None, lantern=False):
    """vecchio pescatore con barba bianca, tunica marrone, cappello di paglia"""
    b = []
    b.append(R(-9, 26, 7, 26, '#7a5a3a', rx=3)); b.append(R(2, 26, 7, 26, '#7a5a3a', rx=3))
    b.append(E(-6, 53, 8, 4, '#5a3a22')); b.append(E(6, 53, 8, 4, '#5a3a22'))
    b.append(P('M-17 30 Q-19 -10 -9 -18 L9 -18 Q19 -10 17 30 Z', '#8a5f3a'))
    b.append(P('M-15 8 L15 8', 'none', stroke='#e9c46a', stroke_width=2.4))
    b.append(limb(-15, -12, -22, 12, '#8a5f3a', 9, hand=SK, hr=4.2))
    if arm:
        b.append(limb(15, -12, arm[0], arm[1], '#8a5f3a', 9, hand=SK, hr=4.2))
    else:
        b.append(limb(15, -12, 22, 12, '#8a5f3a', 9, hand=SK, hr=4.2))
    b.append(C(0, -30, 15, SK))
    b.append(P('M-14 -26 Q-14 -2 0 2 Q14 -2 14 -26 Q8 -16 0 -18 Q-8 -16 -14 -26 Z', '#f4f0e6'))
    b.append(P('M-13 -34 Q-12 -46 0 -46 Q12 -46 13 -34 Q8 -39 0 -38 Q-8 -39 -13 -34 Z', '#e8e4da'))
    b.append(E(0, -42, 23, 5, '#e2bd62')); b.append(P('M-12 -43 Q0 -60 12 -43 Z', '#e2bd62'))
    b.append(P('M-12 -45 L12 -45', 'none', stroke='#b9503a', stroke_width=2.2))
    b.append(C(-5.5, -31, 1.9, '#2a1a10', stroke='none')); b.append(C(5.5, -31, 1.9, '#2a1a10', stroke='none'))
    b.append(P('M-3 -24 Q0 -22 3 -24', 'none', stroke='#a8453a', stroke_width=1.2))
    return INK(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def lantern(cx, cy, s=1, lit=True, pre='ln'):
    b = []
    if lit:
        b.append(C(0, 0, 26, 'url(#%sgl)' % pre))
    b.append(P('M0 -22 q-7 -2 -7 -9 q7 -4 14 0 q0 7 -7 9', 'none', stroke=OUT, stroke_width=3))
    b.append(P('M-9 -16 L9 -16 L11 -10 L-11 -10 Z', '#6b4510', **sw(1.2)))
    b.append(P('M-11 -10 L11 -10 L10 14 L-10 14 Z', '#ffe9a0' if lit else '#e8dcb4', **sw(1.5)))
    b.append(P('M-3 -10 L-3 14 M3 -10 L3 14', 'none', stroke='#6b4510', stroke_width=1.6))
    b.append(P('M-10 14 L10 14 L12 19 L-12 19 Z', '#6b4510', **sw(1.2)))
    if lit:
        b.append(P('M0 8 q-5 -4 -2 -9 q1 3 3 1 q3 3 -1 8 Z', '#f08a24', **sw(.8)))
        b.append(P('M0 8 q-2 -2 -1 -5 q2 1 1 5', '#ffd23a', stroke='none'))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(cx), f(cy), f(s)))


def briccola(x, ytop, ybot, pre='b', w=5.2, lean=0):
    """tre pali legati insieme"""
    b = []
    for dx, dl, hh in ((-6.5, -1.5, 0), (0, 0, -4), (6.5, 1.5, 0)):
        b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(x + dx - w / 2), f(ybot), f(x + dl - w / 2 * .8), f(ytop + hh), f(x + dl + w / 2 * .8), f(ytop + hh), f(x + dx + w / 2), f(ybot)), '#6b4426', **sw(.9)))
        b.append(L(x + dx - .8, ybot - 1, x + dl - .6, ytop + hh + 2, '#9a6a3c', .9))
        b.append(E(x + dl, ytop + hh, w / 2 * .8, 1.6, '#8a5f3a', **sw(.6)))
    for k, yy in enumerate((ytop + (ybot - ytop) * .28, ytop + (ybot - ytop) * .42)):
        b.append(P('M%s %s L%s %s' % (f(x - 8), f(yy), f(x + 8), f(yy + 2)), 'none', stroke='#e0cfa0', stroke_width=2.2, stroke_linecap='round'))
        b.append(P('M%s %s L%s %s' % (f(x - 8), f(yy), f(x + 8), f(yy + 2)), 'none', stroke='#8a6a3a', stroke_width=.7, stroke_dasharray='1.2 1.6'))
    return G(*b)


# ============================================================ 60 L'ISOLA ALL'ALBA
def scene60(H):
    pre = 'c60_'; rnd = random.Random(60); hz = H * .46
    defs = lg(pre + 'sky', [(0, '#8fb0e0', 1), (.45, '#f6b9b0', 1), (1, '#ffe2a6', 1)])
    defs += lg(pre + 'sea', [(0, '#f7d9a0', 1), (.15, '#79bcd0', 1), (1, '#2f84b4', 1)])
    defs += rg(pre + 'sun', [(0, '#fff6c0', 1), (.5, '#ffe08a', .5), (1, '#ffe08a', 0)])
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(C(46, hz - 3, 40, 'url(#%ssun)' % pre)); b.append(C(46, hz + 1, 13, '#fff3b0', stroke='none'))
    for (cx, cy, s, op) in [(110, 16, 1, .85), (172, 30, .8, .8), (20, 14, .7, .7)]:
        b.append(cloud(cx, cy, s, op, '#fff0e6'))
    for i in range(5):
        b.append(P('M%s %s q%s -1 %s 0' % (f(46 - 14 + i * 2), f(hz + 5 + i * 8), f(12 - i), f(26 - i * 3)), 'none', stroke='#fff3b0', stroke_width=2 - i * .2, stroke_opacity=.7, stroke_linecap='round'))
    b.append(ripples(rnd, 26, 2, 210, hz + 5, H - 4))
    # isola del villaggio a destra
    b.append(P('M118 %s Q140 %s 170 %s Q195 %s 215 %s L215 %s L118 %s Z' % (f(hz + 2), f(hz - 4), f(hz - 6), f(hz - 4), f(hz + 1), f(hz + 12), f(hz + 12)), '#b9a46a', **sw(1)))
    b.append(P('M118 %s Q140 %s 170 %s Q195 %s 215 %s' % (f(hz + 2), f(hz - 4), f(hz - 6), f(hz - 4), f(hz + 1)), 'none', stroke='#6f9a4e', stroke_width=3))
    b.append(hut(146, hz - 4, 20, 13, pl=6))
    b.append(hut(182, hz - 5, 22, 14, pl=6))
    b.append(reeds(124, hz + 4, 4, 18, 2)); b.append(reeds(208, hz + 3, 4, 20, 3))
    # barche in arrivo (sinistra e centro)
    b.append(toni(48, H - 78, .44, expr='happy', la=(-26, 10), ra=(26, -30)))
    b.append(boat(70, H - 52, 1.15, flip=False))
    b.append(hid(76, H - 70, 37))
    b.append(boat(150, H - 28, 1.0, flip=True))
    # palo d'ormeggio con numero 44
    px = 108
    b.append(pile(px, hz + 8, H - 10, 5))
    b.append(L(px - 2, hz + 40, px - 28, H - 56, '#d9c9a0', 1.2))
    b.append(hid(px, hz + 24, 44))
    b.append(P('M%s %s q6 -2 12 0 q-6 3 -12 0' % (f(px - 6), f(H - 12)), 'none', stroke='#ffffff', stroke_width=1.2, stroke_opacity=.8))
    # Becco sul palo
    b.append(becco(px, hz - 14, .3, flip=True, wings='down', legs_on=False))
    for (sx, sy) in [(20, 40), (185, 18)]:
        b.append(sparkle(sx, sy))
    for k in range(3):
        b.append(P('M%s %s q3 -3 6 0 q3 -3 6 0' % (170 + k * 12, 20 + k * 6), 'none', stroke='#4a4a5a', stroke_width=1.1))
    return H, defs, ''.join(b), "L'isola all'alba"


# ============================================================ 37 IL VILLAGGIO (enigma: 5 capanne, 3 barche, 2 zattere)
def scene37(H):
    pre = 'c37_'; rnd = random.Random(37)
    defs = lg(pre + 'sky', [(0, '#8cc4e8', 1), (1, '#e6f3f2', 1)])
    defs += lg(pre + 'sea', [(0, '#6cc0d6', 1), (1, '#2f84b4', 1)])
    defs += rg(pre + 'sun', [(0, '#fff6c0', .9), (1, '#fff6c0', 0)])
    sy = 74
    b = [R(0, 0, W, sy, 'url(#%ssky)' % pre), R(0, sy, W, H - sy, 'url(#%ssea)' % pre)]
    b.append(C(186, 20, 30, 'url(#%ssun)' % pre)); b.append(C(186, 20, 9, '#ffe9a0', **sw(.8)))
    b.append(cloud(40, 16, 1)); b.append(cloud(120, 30, .7, .8))
    b.append(P('M0 %s Q30 %s 70 %s T140 %s T215 %s L215 %s L0 %s Z' % (sy - 2, sy - 7, sy - 3, sy - 6, sy - 3, sy + 1, sy + 1), '#8fb37a', stroke='none'))
    b.append(ripples(rnd, 30, 2, 210, sy + 6, H - 4))
    # fila di 5 capanne su pali, piattaforma lunga
    yb = 106
    b.append(R(4, yb - 1, 207, 4.6, '#a97a46', **sw(1)))
    for px in range(10, 210, 15):
        b.append(pile(px, yb + 3, yb + 24, 3))
    xs = [24, 63, 100, 138, 183]; ws = [22, 24, 22, 24, 22]
    for x, w in zip(xs, ws):
        b.append(hut(x, yb, w, 15, pl=0))
    # barche legate ai pali davanti (3)
    for x, fl in ((34, False), (105, True), (172, False)):
        b.append(boat(x, 130, 1.0, flip=fl))
        b.append(L(x + (-18 if not fl else 18), 126, x + (-24 if not fl else 24), yb + 6, '#d9c9a0', 1.2))
    # zattere di canne (2) - non sono barche
    b.append(raft(68, 134, .72)); b.append(raft(143, 140, .72))
    for (x, y) in [(10, 142), (205, 122)]:
        b.append(reeds(x, y, 4, 16, int(x)))
    b.append(P('M30 150 q10 3 22 0 M120 154 q12 -3 24 0 M170 148 q10 3 22 0', 'none', stroke='#ffffff', stroke_width=1.2, stroke_opacity=.7))
    # uccelli acquatici
    for k in range(3):
        b.append(P('M%s %s q3 -3 6 0 q3 -3 6 0' % (80 + k * 12, 28 + k * 5), 'none', stroke='#4a4a5a', stroke_width=1.1))
    return H, defs, ''.join(b), 'Il villaggio'


# ============================================================ 53 GIUSTO! (pescatore dà la lanterna)
def scene53(H):
    pre = 'c53_'; rnd = random.Random(53)
    defs = lg(pre + 'sky', [(0, '#9cc9ea', 1), (1, '#f8e8c0', 1)])
    defs += lg(pre + 'sea', [(0, '#6cc0d6', 1), (1, '#2f84b4', 1)])
    defs += rg(pre + 'gl', [(0, '#fff2a0', .9), (1, '#fff2a0', 0)])
    hz = 62
    b = [R(0, 0, W, hz, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(cloud(150, 16, 1)); b.append(cloud(40, 28, .7, .8))
    b.append(ripples(rnd, 18, 2, 210, hz + 5, H - 4))
    b.append(hut(36, hz + 6, 22, 15, pl=10)); b.append(hut(86, hz + 4, 18, 12, pl=10))
    b.append(boat(190, hz + 20, .9, flip=True))
    # molo di legno
    b.append(R(0, H - 38, W, 7, '#a97a46', **sw(1)))
    for px in range(10, 215, 36):
        b.append(pile(px, H - 31, H + 2, 5))
    for px in range(18, 215, 18):
        b.append(L(px, H - 38, px, H - 31, '#6b4426', .8))
    yf = H - 38
    b.append(nico(56, yf - 58 * .6, .6, expr='happy', ra=(26, 6), la=(-24, 16)))
    b.append(fisher(118, yf - 52 * .62, .62, arm=(-26, 0)))
    b.append(sofia(162, yf - 58 * .6, .6, expr='happy', ra=(-14, 6), la=(24, 16)))
    b.append(lantern(92, yf - 36, .7, lit=True, pre=pre))
    b.append(sparkle(70, 40)); b.append(sparkle(170, 30))
    return H, defs, ''.join(b), 'Il pescatore dà la lanterna'


# ============================================================ 46 LA LANTERNA (oggetto rosso)
def scene46(H):
    pre = 'c46_'; rnd = random.Random(46)
    defs = lg(pre + 'bg', [(0, '#3a4a78', 1), (1, '#8a6aa0', 1)])
    defs += rg(pre + 'gl', [(0, '#fff2a0', .95), (.6, '#ffd870', .4), (1, '#ffd870', 0)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    for i in range(14):
        b.append(C(rnd.uniform(6, 209), rnd.uniform(4, H * .5), rnd.uniform(.6, 1.3), '#fff6c0', stroke='none', opacity=.9))
    b.append(P('M0 %s Q50 %s 110 %s T215 %s L215 %s L0 %s Z' % (H - 28, H - 36, H - 30, H - 34, H, H), '#1f3560', stroke='none'))
    b.append(ripples(rnd, 10, 2, 210, H - 24, H - 4, '#ffe8a0', .5))
    b.append(P('M20 %s L20 %s L195 %s' % (H - 6, 6, 6), 'none', stroke='#6b4426', stroke_width=0))
    # palo con gancio e lanterna
    b.append(R(150, 10, 8, H - 14, '#6b4426', **sw(1.2)))
    b.append(P('M154 18 L104 18 L104 28', 'none', stroke='#6b4426', stroke_width=5, stroke_linecap='round'))
    b.append(P('M154 18 L104 18 L104 28', 'none', stroke='#9a6a3c', stroke_width=2, stroke_linecap='round'))
    b.append(lantern(104, 66, 1.8, lit=True, pre=pre))
    b.append(P('M92 %s q6 -3 12 0' % (H - 10), 'none', stroke='#ffe8a0', stroke_width=1))
    return H, defs, ''.join(b), 'La lanterna'


# ============================================================ 44 LA MAREA (enigma: pioli all'asciutto 2 / 5)
def panel44(x0, w, dry, label, sunx, suny, pre):
    b = []
    b.append(R(x0, 0, w, 200, 'url(#%ssky)' % pre))
    # sole/luna
    b.append(C(sunx, suny, 9, '#ffd23a', **sw(1.2)))
    for a in range(8):
        ang = a * math.pi / 4
        b.append(L(sunx + 12 * math.cos(ang), suny + 12 * math.sin(ang), sunx + 16 * math.cos(ang), suny + 16 * math.sin(ang), '#e9a42a', 1.4))
    return G(*b)


def scene44(H):
    pre = 'c44_'; rnd = random.Random(44)
    defs = lg(pre + 'sky', [(0, '#9cc9ea', 1), (1, '#f8ecc8', 1)])
    defs += lg(pre + 'wat', [(0, '#5fb4d8', 1), (1, '#2a6fa6', 1)])
    b = [R(0, 0, W, H, '#f6ead2')]
    pw = 100; gap = 7
    top = 24; spacing = 13; nrung = 8
    for pi, (dry, label, sx) in enumerate(((2, 'ALTA MAREA', 24), (5, 'BASSA MAREA', 24))):
        x0 = 3 + pi * (pw + gap)
        b.append(R(x0, 0, pw, H, 'url(#%ssky)' % pre, **sw(1.5)))
        b.append(C(x0 + sx + (0 if pi == 0 else 4), 30 if pi == 0 else 20, 8, '#ffd23a', **sw(1.1)))
        for a in range(8):
            ang = a * math.pi / 4; cx0 = x0 + sx + (0 if pi == 0 else 4); cy0 = 30 if pi == 0 else 20
            b.append(L(cx0 + 11 * math.cos(ang), cy0 + 11 * math.sin(ang), cx0 + 15 * math.cos(ang), cy0 + 15 * math.sin(ang), '#e9a42a', 1.3))
        # palo con pioli
        px = x0 + 62
        ptop = 14; pbot = H - 4
        b.append(R(px - 4, ptop, 8, pbot - ptop, '#6b4426', **sw(1.2)))
        b.append(L(px - 1.5, ptop + 2, px - 1.5, pbot, '#9a6a3c', 1))
        ry = [top + 8 + i * spacing for i in range(nrung)]
        wl = ry[dry - 1] + spacing / 2 + 1.5  # livello dell'acqua: sotto il piolo numero 'dry'
        for y in ry:
            b.append(R(px - 11, y - 2.2, 22, 4.4, '#c8975a', rx=1.2, **sw(.9)))
        # capanna lontana
        b.append(hut(x0 + 22, 56 if pi == 0 else 56, 16, 11, pl=0))
        # acqua
        b.append(R(x0, wl, pw, H - wl, 'url(#%swat)' % pre))
        b.append(P('M%s %s q6 -3 12 0 t12 0 t12 0 t12 0 t12 0 t12 0 t12 0 t12 0' % (f(x0 - 2), f(wl)), 'none', stroke='#ffffff', stroke_width=1.6, stroke_opacity=.9))
        # palo e pioli ridisegnati sotto ... nascosti dall'acqua (acqua opaca): nulla
        b.append(ripples(rnd, 6, x0 + 4, x0 + pw - 4, wl + 8, H - 4))
        # etichetta
        b.append(R(x0 + 6, H - 17, pw - 12, 13, '#fff7e0', rx=6, opacity=.92, **sw(.8)))
        b.append(T('text', label, x=x0 + pw / 2, y=H - 7.6, text_anchor='middle', font_family='Comic Neue', font_weight=700, font_size=8.6, fill='#2a1a10', stroke='none'))
        # barchetta nell'alta marea
        if pi == 0:
            b.append(boat(x0 + 26, wl - 2, .55, load=False))
        else:
            b.append(P('M%s %s l12 0 l-3 5 l-6 0 Z' % (f(x0 + 18), f(wl + 4)), 'none', stroke='none'))
    b.append(L(3 + pw + gap / 2, 0, 3 + pw + gap / 2, H, OUT, 1.5))
    return H, defs, ''.join(b), 'Alta e bassa marea'


# ============================================================ 63 GIUSTO! (Sofia al palo della marea)
def scene63(H):
    pre = 'c63_'; rnd = random.Random(63)
    defs = lg(pre + 'sky', [(0, '#6a78b8', 1), (.5, '#f0b8a8', 1), (1, '#ffe2a6', 1)])
    defs += lg(pre + 'sea', [(0, '#f6d0a0', 1), (.2, '#6aa8cc', 1), (1, '#2f78a8', 1)])
    defs += rg(pre + 'gl', [(0, '#fff2a0', .9), (1, '#fff2a0', 0)])
    hz = 56
    b = [R(0, 0, W, hz, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(C(160, 24, 11, '#fff3d0', **sw(.8))); b.append(C(165, 21, 10, '#c4b8e0', stroke='none', opacity=.0))
    b.append(cloud(60, 20, 1, .7, '#ffe6d6'))
    b.append(ripples(rnd, 18, 2, 210, hz + 5, H - 4))
    b.append(hut(180, hz + 5, 20, 14, pl=8)); b.append(hut(130, hz + 3, 16, 11, pl=8))
    b.append(R(0, H - 36, W, 7, '#a97a46', **sw(1)))
    for px in range(14, 215, 40):
        b.append(pile(px, H - 29, H + 2, 5))
    yf = H - 36
    b.append(sofia(104, yf - 34, .6, expr='happy', ra=(26, -2), la=(-20, 16)))
    b.append(nico(52, yf - 34, .6, expr='happy', ra=(26, -22), la=(-22, 16)))
    b.append(toni(160, yf - 31, .52, expr='happy', la=(-24, 14), ra=(24, 14)))
    b.append(leo(30, 38, .34, wing='small'))
    b.append(sparkle(120, 30))
    return H, defs, ''.join(b), 'Sofia scrive la marea'


# ============================================================ 38 LA BRICCOLA (oggetto blu)
def scene38(H):
    pre = 'c38_'; rnd = random.Random(38)
    defs = lg(pre + 'sky', [(0, '#8cc4e8', 1), (1, '#eaf5f0', 1)])
    defs += lg(pre + 'sea', [(0, '#6cc0d6', 1), (1, '#2f84b4', 1)])
    hz = 58
    b = [R(0, 0, W, hz, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(cloud(50, 18, 1)); b.append(cloud(170, 30, .8, .85))
    b.append(P('M0 %s Q40 %s 90 %s T215 %s L215 %s L0 %s Z' % (hz - 1, hz - 8, hz - 2, hz - 5, hz + 1, hz + 1), '#9fbf86', stroke='none'))
    b.append(ripples(rnd, 24, 2, 210, hz + 5, H - 4))
    b.append(briccola(108, 14, H - 18, pre))
    b.append(P('M92 %s q16 -6 32 0 q-16 6 -32 0' % (H - 18), 'none', stroke='#ffffff', stroke_width=1.5, stroke_opacity=.8))
    b.append(P('M96 %s q12 4 24 0' % (H - 14), 'none', stroke='#ffffff', stroke_width=1.1, stroke_opacity=.6))
    # briccole lontane
    for x, y in ((30, hz + 12), (60, hz + 8), (160, hz + 10), (190, hz + 14)):
        b.append(briccola(x, y - 26, y, pre, w=3, lean=0))
    b.append(becco(155, H - 54, .3, wings='down', legs_on=False))
    return H, defs, ''.join(b), 'Una briccola'


# ============================================================ 84 IL FANALE (finale)
def scene84(H):
    pre = 'c84_'; rnd = random.Random(84)
    defs = lg(pre + 'sky', [(0, '#1f2f5e', 1), (.55, '#4a4a88', 1), (1, '#d08a98', 1)])
    defs += lg(pre + 'sea', [(0, '#6a5a98', 1), (.25, '#2f4f88', 1), (1, '#16295a', 1)])
    defs += rg(pre + 'gl', [(0, '#fff2a0', .95), (.55, '#ffd870', .4), (1, '#ffd870', 0)])
    hz = H * .46
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    for i in range(22):
        b.append(C(rnd.uniform(4, 211), rnd.uniform(3, hz * .8), rnd.uniform(.5, 1.2), '#fff6c0', stroke='none', opacity=.9))
    b.append(C(34, 26, 10, '#fff3d0', **sw(.8)))
    # isola con capanne illuminate
    b.append(P('M110 %s Q150 %s 215 %s L215 %s L110 %s Z' % (f(hz + 1), f(hz - 4), f(hz - 2), f(hz + 8), f(hz + 8)), '#3f5a4a', **sw(1)))
    for x in (136, 170, 198):
        b.append(hut(x, hz - 2, 18, 12, pl=5))
        b.append(R(x - 2, hz - 10, 4, 5, '#ffd870', stroke='none'))
        b.append(C(x, hz - 8, 7, 'url(#%sgl)' % pre))
    b.append(ripples(rnd, 22, 2, 210, hz + 6, H - 4, '#c8d4ff', .35))
    # riflesso della lanterna
    for i in range(5):
        b.append(P('M%s %s q%s -1 %s 0' % (f(152 - 10 + i * 2), f(hz + 12 + i * 12), f(10 - i), f(20 - i * 2)), 'none', stroke='#ffe08a', stroke_width=2 - i * .2, stroke_opacity=.6, stroke_linecap='round'))
    # briccola con lanterna a sinistra-centro
    bx = 152
    b.append(briccola(bx, hz - 6, H - 8, pre))
    b.append(lantern(bx, hz - 12, 1.0, lit=True, pre=pre))
    b.append(P('M%s %s L%s %s' % (f(bx - 2), f(hz - 22), f(bx - 2), f(hz - 8)), 'none', stroke='none'))
    # barca in arrivo
    b.append(toni(46, H - 56, .4, expr='happy', la=(-24, 14), ra=(24, -30)))
    b.append(boat(52, H - 30, 1.2, load=False))
    b.append(nico(76, H - 60, .36, expr='happy', ra=(26, -30), la=(-22, 16)))
    b.append(sofia(24, H - 60, .36, expr='happy', la=(-26, -30), ra=(22, 14)))
    b.append(leo(104, 34, .36, wing='small'))
    b.append(sparkle(80, 40)); b.append(sparkle(190, 30))
    return H, defs, ''.join(b), 'Il fanale guida le barche'


CARDS = {
    '60': ('LUOGO', "L'ISOLA ALL'ALBA", scene60, None),
    '37': ('ENIGMA', 'IL VILLAGGIO', scene37, None),
    '53': ('RISPOSTA', 'GIUSTO!', scene53, 'Risposta a: IL VILLAGGIO'),
    '46': ('OGGETTO ROSSO', 'LA LANTERNA', scene46, None),
    '44': ('ENIGMA', 'LA MAREA', scene44, None),
    '63': ('RISPOSTA', 'GIUSTO!', scene63, 'Risposta a: LA MAREA'),
    '38': ('OGGETTO BLU', 'LA BRICCOLA', scene38, None),
    '84': ('COMBINAZIONE', 'IL FANALE!', scene84, 'Combinazione: LANTERNA + BRICCOLA'),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    out = {}
    for n, (typ, title, fn, strip) in CARDS.items():
        H = float(Hs.get(n, 150))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=strip)
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        assert n == '60' or not re.search(r'<text[^>]*>[^<]*\d', art), n
        out[n] = html
    json.dump(out, open(HERE + '/../ep3a_new.json', 'w'), ensure_ascii=False)
    print('written', {k: Hs.get(k, 150) for k in out})
