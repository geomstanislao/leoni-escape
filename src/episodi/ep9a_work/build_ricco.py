# Versione "ricca", pittorica alla Canaletto, delle 4 carte nuove di Lepanto.
import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B
from build import lg, rg, sw, banner, rose, hull_defs, TEXTS, W
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, leo
from common import card_front, svg


def fx(v):
    return f(round(v, 1))


# ------------------------------------------------------------------ strumenti comuni
def common_defs(pre, grain=True):
    d = T('filter', T('feGaussianBlur', stdDeviation=1.4), id=pre + 'bl', x='-30%', y='-60%', width='160%', height='220%')
    d += T('filter', T('feGaussianBlur', stdDeviation=3.2), id=pre + 'bl3', x='-30%', y='-60%', width='160%', height='220%')
    d += T('filter', T('feGaussianBlur', stdDeviation=.6), id=pre + 'bl0', x='-30%', y='-60%', width='160%', height='220%')
    if grain:
        d += T('filter', T('feTurbulence', type='fractalNoise', baseFrequency=.85, numOctaves=2, seed=7) +
               T('feColorMatrix', type='matrix', values='0 0 0 0 .25  0 0 0 0 .18  0 0 0 0 .1  1.3 0 0 0 -.5'),
               id=pre + 'gr', x=0, y=0, width='100%', height='100%')
    return d


def grain(pre, x, y, w, h, op=.22):
    return R(x, y, w, h, '#000000', filter='url(#%sgr)' % pre, opacity=op)


def cloud_r(cx, cy, s, warm=1.0):
    parts = [E(0, 3.5, 40, 6.5, '#c7a3bb', opacity=.8), E(-4, 1, 40, 8, '#eed2cf'),
             E(0, -1, 36, 8, '#f9e6dc'), E(17, -7, 21, 8, '#fff0e4'), E(-15, -6, 19, 7, '#fde8de'),
             E(3, -10, 14, 6, '#ffffff'), E(26, -8, 10, 4, '#ffe2a0', opacity=.85)]
    return G(*parts, transform='translate(%s %s) scale(%s)' % (fx(cx), fx(cy), f(s)))


def cloud_bank(pre, specs, streaks=()):
    body = ''.join(cloud_r(*s) for s in specs)
    for (x, y, w, op) in streaks:
        body += P('M%s %s q%s -3 %s 1.5' % (fx(x), fx(y), fx(w / 2), fx(w)), 'none', stroke='#ffffff', stroke_width=2.2, stroke_opacity=op, stroke_linecap='round')
    return G(body, filter='url(#%sbl)' % pre)


def waves(rnd, hz, H, x0=0, x1=W, light='#eefcff', dark='#1b5280', k=1.0):
    ld, dd = [], []
    y = hz + 2.5
    while y < H - 1:
        d = (y - hz) / float(H - hz)
        w = 4 + 15 * d
        n = int((x1 - x0) / (w * 1.7) * k) + 1
        for _ in range(n):
            x = rnd.uniform(x0, x1)
            h = .5 + 1.8 * d
            ld.append('M%s %s q%s -%s %s 0' % (fx(x), fx(y), fx(w / 2), fx(h), fx(w)))
            dd.append('M%s %s q%s -%s %s 0' % (fx(x + 1), fx(y + .8 + 1.4 * d), fx(w / 2), fx(h * .8), fx(w)))
        y += 1.6 + 5.2 * d
    out = P(''.join(dd), 'none', stroke=dark, stroke_width=.9, stroke_opacity=.35, stroke_linecap='round')
    out += P(''.join(ld), 'none', stroke=light, stroke_width=.7, stroke_opacity=.42, stroke_linecap='round')
    return out


def glitter(rnd, sx, hz, H, col='#fff3b0', n=7):
    segs = []
    y = hz + 2
    i = 0
    while y < H - 2:
        d = (y - hz) / float(H - hz)
        spread = 10 + 34 * d
        for _ in range(3 + int(3 * d)):
            x = sx + rnd.uniform(-spread, spread) * (1 - .35 * abs(rnd.uniform(-1, 1)))
            w = 3 + 11 * d * rnd.uniform(.5, 1.2)
            segs.append('M%s %s l%s 0' % (fx(x - w / 2), fx(y), fx(w)))
        y += 1.5 + 3.6 * d
    return P(''.join(segs), 'none', stroke=col, stroke_width=1, stroke_opacity=.6, stroke_linecap='round')


def tree(x, y, r, dark='#2f6a3a', mid='#4f8f4a', hi='#9cd070'):
    return (E(x + r * .5, y + r * .9, r * 1.1, r * .3, '#1c3a22', opacity=.28) +
            E(x, y, r, r * .95, dark) + E(x - r * .15, y - r * .15, r * .78, r * .72, mid) +
            E(x - r * .35, y - r * .4, r * .42, r * .35, hi, opacity=.85))


def cypress(x, y, h, w=2.2):
    return (E(x + 1.5, y + .2, w * 1.5, .8, '#1c3a22', opacity=.3) +
            P('M%s %s Q%s %s %s %s Q%s %s %s %s Z' % (fx(x - w), fx(y), fx(x - w * 1.2), fx(y - h * .5), fx(x), fx(y - h), fx(x + w * 1.2), fx(y - h * .5), fx(x + w), fx(y)), '#2c5a38') +
            P('M%s %s Q%s %s %s %s L%s %s Z' % (fx(x - w * .5), fx(y), fx(x - w * .8), fx(y - h * .5), fx(x - .2), fx(y - h * .95), fx(x), fx(y)), '#5f9a55', opacity=.8))


def house(x, y, w, h, roof='#c8683f', wall='#f3e4c0', shade='#cdb68a'):
    b = [R(x, y - h, w, h, wall, stroke=OUT, stroke_width=.6),
         R(x + w * .62, y - h, w * .38, h, shade, opacity=.8),
         P('M%s %s L%s %s L%s %s L%s %s Z' % (fx(x - .8), fx(y - h), fx(x + w * .3), fx(y - h - w * .4), fx(x + w + .8), fx(y - h - w * .4 + 1), fx(x + w + .8), fx(y - h)), roof, stroke=OUT, stroke_width=.6, stroke_linejoin='round'),
         P('M%s %s L%s %s L%s %s Z' % (fx(x - .8), fx(y - h), fx(x + w * .3), fx(y - h - w * .4), fx(x + w * .3), fx(y - h)), '#e69a6a', opacity=.6),
         R(x + w * .18, y - h * .62, w * .17, h * .3, '#4a3020'), R(x + w * .66, y - h * .62, w * .17, h * .3, '#3a2518')]
    return G(*b)


def campanile(x, y, w, h):
    b = [R(x, y - h, w, h, '#efddb4', stroke=OUT, stroke_width=.6),
         R(x + w * .6, y - h, w * .4, h, '#c9b080', opacity=.85),
         R(x + w * .28, y - h * .92, w * .26, h * .16, '#3b2416'),
         R(x + w * .28, y - h * .46, w * .2, h * .1, '#4a3020'),
         P('M%s %s L%s %s L%s %s Z' % (fx(x - w * .15), fx(y - h), fx(x + w / 2), fx(y - h - w * 1.3), fx(x + w * 1.15), fx(y - h)), '#b9503a', stroke=OUT, stroke_width=.6, stroke_linejoin='round'),
         P('M%s %s L%s %s L%s %s Z' % (fx(x - w * .15), fx(y - h), fx(x + w / 2), fx(y - h - w * 1.3), fx(x + w * .5), fx(y - h)), '#e0866a', opacity=.6)]
    return G(*b)


# ------------------------------------------------------------------ carta 40 : navi dall'alto
def galley_def(pre):
    Lh = 26
    b = [E(14.5, 2.6, 18, 3.6, '#0b2a4a', opacity=.3)]
    b.append(P('M-2 -1 q-5 -1.5 -9 -2.5 M-2 1 q-5 1.5 -9 2.5', 'none', stroke='#ffffff', stroke_width=.9, stroke_opacity=.5, stroke_linecap='round'))
    for i in range(7):
        xi = 4 + i * 3.1
        b.append(L(xi, -2.4, xi - 3, -5.2, '#3b2416', 1))
        b.append(L(xi, 2.4, xi - 3, 5.2, '#3b2416', 1))
        b.append(E(xi - 3.1, -5.3, 1.3, .55, '#d9a868', stroke='none'))
        b.append(E(xi - 3.1, 5.3, 1.3, .55, '#d9a868', stroke='none'))
    hull = 'M0 -2.7 L%s -3 Q%s -2 %s 0 Q%s 2 %s 3 L0 2.7 Q-1.5 0 0 -2.7 Z' % (Lh - 4, Lh + 1, Lh + 6, Lh + 1, Lh - 4)
    b.append(P(hull, 'url(#%shg)' % pre, **sw(.9)))
    b.append(P('M2 -1.3 L%s -1.5 L%s 1.5 L2 1.3 Z' % (Lh - 3, Lh - 3), 'url(#%sdk)' % pre))
    for i in range(6):
        b.append(L(5 + i * 3.6, -1.2, 5 + i * 3.6, 1.2, '#9a7440', .4))
    b.append(P('M1 -1.9 L%s -2.1 M1 1.9 L%s 2.1' % (Lh - 3, Lh - 3), 'none', stroke='#f3cf90', stroke_width=.5, stroke_opacity=.8))
    b.append(L(11, -2.2, 11, 2.2, '#8d7a55', 2.4, stroke_opacity=.45, transform='translate(.5 .6)'))
    b.append(L(11, -2.2, 11, 2.2, '#fff7e0', 1.6))
    b.append(R(.2, -2, 4.6, 4, '#b9382c', rx=.8, **sw(.6)))
    b.append(R(.8, -1.5, 2, 1, '#e8806a', rx=.4, opacity=.8))
    b.append(L(Lh + 1, 0, Lh + 6, 0, '#3b2416', 1))
    b.append(P('M%s -2.6 q2.5 .8 4 2.6 M%s 2.6 q2.5 -.8 4 -2.6' % (Lh - 2, Lh - 2), 'none', stroke='#ffffff', stroke_width=.8, stroke_opacity=.8, stroke_linecap='round'))
    return G(*b, id=pre + 'g')


def galleass_def(pre):
    Lh = 36
    b = [E(20, 3.8, 24, 7.6, '#0b2a4a', opacity=.32)]
    b.append(P('M-3 -1.5 q-6 -2 -11 -3.5 M-3 1.5 q-6 2 -11 3.5', 'none', stroke='#ffffff', stroke_width=1, stroke_opacity=.55, stroke_linecap='round'))
    for i in range(5):
        xi = 6 + i * 6
        b.append(L(xi, -6, xi - 2.5, -9.2, '#3b2416', 1.1))
        b.append(L(xi, 6, xi - 2.5, 9.2, '#3b2416', 1.1))
        b.append(E(xi - 2.7, -9.3, 1.6, .7, '#d9a868', stroke='none'))
        b.append(E(xi - 2.7, 9.3, 1.6, .7, '#d9a868', stroke='none'))
    hull = 'M0 -6.4 L%s -6.8 Q%s -5 %s 0 Q%s 5 %s 6.8 L0 6.4 Q-3 0 0 -6.4 Z' % (Lh - 7, Lh, Lh + 5, Lh, Lh - 7)
    b.append(P(hull, 'url(#%shg2)' % pre, **sw(1.1)))
    b.append(P('M2 -4.2 L%s -4.4 L%s 4.4 L2 4.2 Z' % (Lh - 8, Lh - 8), 'url(#%sdk)' % pre))
    for i in range(8):
        b.append(L(4 + i * 3.8, -4, 4 + i * 3.8, 4, '#9a7440', .4))
    b.append(P('M1 -5.4 L%s -5.7 M1 5.4 L%s 5.7' % (Lh - 8, Lh - 8), 'none', stroke='#e9c46a', stroke_width=.8))
    for i in range(5):
        xi = 5 + i * 6
        for sy in (-1, 1):
            b.append(C(xi, sy * 5.6, 1.3, '#1a0f08', stroke='#f0d9a0', stroke_width=.6))
    b.append(R(Lh - 9, -5, 9, 10, '#a06a3a', rx=1.2, **sw(.9)))
    b.append(R(Lh - 7, -3, 5, 6, '#d6a96a', rx=.8, **sw(.6)))
    b.append(R(Lh - 8.4, -4.4, 2.2, 8.8, '#ffffff', opacity=.18, stroke='none'))
    b.append(P('M%s -.2 L%s -.2 L%s 1.6 L%s 1.6 Z' % (Lh - 1, Lh + 4.4, Lh + 4.4, Lh - 1), '#3b2416', stroke='none', opacity=0))
    b.append(L(Lh, 0, Lh + 5, 0, '#3b2416', 1.3))
    for i in range(3):
        mx = 7 + i * 8.5
        b.append(R(mx - 1.3 + .6, -5.6 + .7, 2.6, 11.2, '#6e5a3c', rx=1.2, opacity=.4, stroke='none'))
        b.append(R(mx - 1.3, -5.6, 2.6, 11.2, '#fbf1d6', rx=1.2, **sw(.8)))
        b.append(R(mx - .9, -5, .8, 10, '#ffffff', rx=.4, stroke='none', opacity=.8))
    b.append(R(0, -3.4, 5, 6.8, '#b9382c', rx=1, **sw(.7)))
    b.append(R(.8, -2.6, 2, 1.4, '#e8806a', rx=.4, opacity=.8, stroke='none'))
    b.append(P('M%s -6 q3 1 5 6 q-2 5 -5 6' % (Lh - 5), 'none', stroke='#ffffff', stroke_width=1, stroke_opacity=.75, stroke_linecap='round'))
    return G(*b, id=pre + 'gl')


def use(pre, name, x, y):
    return T('use', href='#%s%s' % (pre, name), x=fx(x), y=fx(y))


def scene40(H):
    pre = 'c40_'
    rnd = random.Random(40)
    defs = common_defs(pre)
    defs += lg(pre + 'sea', [(0, '#8fd8cf', 1), (.12, '#58bcd2', 1), (.5, '#2f8ac0', 1), (1, '#1d5b98', 1)])
    defs += lg(pre + 'land', [(0, '#8cbc6a', 1), (1, '#4c8545', 1)])
    defs += lg(pre + 'beach', [(0, '#f6e6b4', 1), (1, '#e0be78', 1)])
    defs += rg(pre + 'sun', [(0, '#fff0b0', .85), (.6, '#ffe39a', .25), (1, '#ffe39a', 0)])
    defs += lg(pre + 'hg', [(0, '#d29a5e', 1), (.5, '#a06b3a', 1), (1, '#5a3519', 1)])
    defs += lg(pre + 'hg2', [(0, '#8a5a34', 1), (.5, '#5e3a20', 1), (1, '#3a2212', 1)])
    defs += lg(pre + 'dk', [(0, '#f3dca4', 1), (1, '#d3a966', 1)])
    defs += lg(pre + 'mt', [(0, '#a9b4d6', 1), (1, '#d4d8e6', 1)])
    defs += galley_def(pre) + galleass_def(pre)
    b = [R(0, 0, W, H, 'url(#%ssea)' % pre)]
    # grandi ondulazioni di luce e ombra
    sw_ = ''
    for _ in range(16):
        sw_ += E(rnd.uniform(0, W), rnd.uniform(40, H), rnd.uniform(25, 55), rnd.uniform(4, 8), '#c4f2f0', opacity=.16)
        sw_ += E(rnd.uniform(0, W), rnd.uniform(40, H), rnd.uniform(25, 55), rnd.uniform(4, 8), '#0f3f70', opacity=.16)
    b.append(G(sw_, filter='url(#%sbl3)' % pre))
    b.append(E(150, H * .5, 120, 90, 'url(#%ssun)' % pre))
    b.append(waves(rnd, 24, H, k=.7, light='#f2fdff', dark='#144a7c'))
    b.append(grain(pre, 0, 24, W, H - 24, .3))
    # monti lontani azzurrati (prospettiva atmosferica)
    b.append(P('M0 0 L%s 0 L%s 6 Q190 -1 165 6 Q140 12 120 5 Q95 -2 75 7 Q50 13 30 5 Q12 0 0 7 Z' % (W, W), 'url(#%smt)' % pre, stroke='none'))
    # ombra della costa sull'acqua
    b.append(P('M0 22 Q20 30 60 28 Q110 33 160 27 Q190 30 215 24 L215 36 Q150 40 100 36 Q50 38 0 34 Z', '#0f4a6a', opacity=.22, filter='url(#%sbl)' % pre))
    shore = 'L%s 25 Q200 31 180 26 Q160 22 140 28 Q120 33 100 27 Q80 22 60 28 Q40 33 22 27 Q8 24 0 27 Z' % W
    b.append(P('M0 0 L%s 0 ' % W + shore, '#8c7440', stroke='none', transform='translate(0 2.2)'))
    b.append(P('M0 0 L%s 0 ' % W + shore, 'url(#%sbeach)' % pre, stroke='none'))
    b.append(P('M0 27 Q8 24 22 27 Q40 33 60 28 Q80 22 100 27 Q120 33 140 28 Q160 22 180 26 Q200 31 %s 25' % W, 'none', stroke='#cfeff0', stroke_width=3.4, stroke_opacity=.55, filter='url(#%sbl0)' % pre))
    b.append(P('M0 27 Q8 24 22 27 Q40 33 60 28 Q80 22 100 27 Q120 33 140 28 Q160 22 180 26 Q200 31 %s 25' % W, 'none', stroke='#ffffff', stroke_width=1.5, stroke_opacity=.9))
    b.append(P('M0 24 Q8 21 22 24 Q40 30 60 25 Q80 19 100 24 Q120 30 140 25 Q160 19 180 23 Q200 28 %s 22' % W, 'none', stroke='#c79a54', stroke_width=.6, stroke_opacity=.7))
    b.append(R(0, 0, W, 20, 'url(#%sland)' % pre))
    for (cx, rx, ry, col, hi) in [(14, 36, 18, '#8a6c3c', '#c8a560'), (58, 32, 15, '#5f9a4e', '#a6d27a'), (104, 40, 19, '#9a7a46', '#d0ac66'), (156, 34, 16, '#6aa756', '#b0dc80'), (200, 32, 18, '#8a6c3c', '#c8a560')]:
        b.append(E(cx, 14, rx, ry, col, **sw(.8)))
        b.append(E(cx - 6, 14 - ry * .45, rx * .55, ry * .35, hi, opacity=.55, stroke='none'))
        b.append(E(cx + 10, 14 + ry * .25, rx * .5, ry * .3, '#10281a', opacity=.2, stroke='none'))
    for tx_ in (6, 30, 44, 76, 92, 124, 146, 166, 178, 208):
        b.append(tree(tx_, 14 + (tx_ % 5), 3.6))
    for tx_, ty in ((20, 17), (64, 19), (110, 18), (136, 17), (196, 19)):
        b.append(cypress(tx_, ty, 9))
    for hx in (50, 118, 186):
        b.append(house(hx, 21, 7, 5))
    b.append(campanile(100, 19, 3, 8))
    # gruppi
    top = 32
    zh = 40
    sepa = (H - top - 3 - 3 * zh) / 2.0
    cys = [top + zh / 2 + i * (zh + sepa) for i in range(3)]
    frame = dict(fill='#ffffff', rx=8, opacity=.2, stroke='#ffffff', stroke_width=1.4, stroke_opacity=.95, stroke_dasharray='4 3')
    for cy in cys:
        b.append(R(70, cy - zh / 2, 130, zh, **{'fill': frame['fill'], 'rx': 8, 'opacity': .2, 'stroke': '#ffffff', 'stroke_width': 1.4, 'stroke_opacity': .95, 'stroke_dasharray': '4 3'}))
    mid = cys[1]
    b.append(R(1, mid - 17, 67, 34, '#ffffff', rx=8, opacity=.2, stroke='#ffffff', stroke_width=1.4, stroke_opacity=.95, stroke_dasharray='4 3'))
    ships = []
    for n, cy in [(5, cys[0]), (6, cys[1]), (5, cys[2])]:
        if n == 6:
            for r in (-13.5, 0, 13.5):
                ships.append(use(pre, 'g', 74, cy + r)); ships.append(use(pre, 'g', 112, cy + r))
        else:
            for r in (-13.5, 0, 13.5):
                ships.append(use(pre, 'g', 74, cy + r))
            for r in (-6.75, 6.75):
                ships.append(use(pre, 'g', 112, cy + r))
        for r in (-9.5, 9.5):
            ships.append(use(pre, 'gl', 152, cy + r))
    for r in (-7, 7):
        for x in (4, 33):
            ships.append(use(pre, 'g', x, mid + r))
    b.extend(ships)
    # luce calda d'insieme
    b.append(R(0, 0, W, H, '#ffd890', opacity=.07))
    return H, defs, ''.join(b), 'Schieramento della flotta'


# ------------------------------------------------------------------ galea di profilo
HD = 'M-62 -14 Q-60 -22 -50 -22 L-46 -30 L-34 -28 L-30 -14 L50 -14 Q62 -14 70 -22 L76 -20 Q70 -4 56 2 L-46 2 Q-58 0 -62 -14 Z'
SAILP = 'M-34 -22 Q-6 -26 -4 -64 Q30 -48 62 -14 Q16 -26 -34 -22 Z'


def side_defs(pre):
    d = lg(pre + 'hull', [(0, '#cf9356', 1), (.3, '#a2663a', 1), (.7, '#6c4020', 1), (1, '#3a2210', 1)])
    d += lg(pre + 'hs', [(0, '#ffffff', 0), (.55, '#ffe9b8', .3), (1, '#ffffff', 0)], 0, 0, 1, 0)
    d += lg(pre + 'sail', [(0, '#d7bd90', 1), (.45, '#f7e9c6', 1), (1, '#fffaea', 1)], 0, 0, 1, .3)
    d += lg(pre + 'bs', [(0, '#ffffff', 0), (1, '#5a3a60', .35)], 0, 0, 1, 0)
    return d


def hull_rich(pre):
    b = [P(HD, 'url(#%shull)' % pre, **sw(1.8)),
         P(HD, 'url(#%shs)' % pre, stroke='none')]
    b.append(P('M-60 -9 L56 -9', 'none', stroke='#e9c46a', stroke_width=1.8))
    b.append(P('M-60 -7.6 L56 -7.6', 'none', stroke='#2e1a0e', stroke_width=.8, stroke_opacity=.5))
    for (y1, y2) in [(-12.4, -12), (-5.2, -4.6), (-1, -.4)]:
        b.append(P('M-58 %s Q0 %s 56 %s' % (y1, y2 + 1.6, y1 - 1), 'none', stroke='#2a160a', stroke_width=.6, stroke_opacity=.5))
    g = ''
    rr = random.Random(5)
    for _ in range(16):
        x = rr.uniform(-54, 46); y = rr.choice([-12, -11.5, -4, -3.5, -.5])
        g += 'M%s %s q4 -.8 %s 0' % (fx(x), fx(y), fx(rr.uniform(5, 10)))
    b.append(P(g, 'none', stroke='#3a200d', stroke_width=.5, stroke_opacity=.5))
    for i in range(9):
        b.append(C(-34 + i * 10, -5.5, 2, '#2a1a10', stroke='none'))
        b.append(C(-34.5 + i * 10, -6, .6, '#f0c88a', stroke='none', opacity=.8))
    b.append(P('M-62 -14 Q-60 -22 -50 -22 L-46 -30', 'none', stroke='#e9c46a', stroke_width=1.5))
    b.append(P('M-48 -29 L-36 -27 M-30 -14.5 L50 -14.5', 'none', stroke='#f6d89a', stroke_width=.8, stroke_opacity=.75))
    b.append(P('M-56 1 Q0 3 54 0', 'none', stroke='#1a0d05', stroke_width=2, stroke_opacity=.45))
    b.append(P('M-58 2.4 Q0 4.6 56 2.2', 'none', stroke='#ffffff', stroke_width=1.1, stroke_opacity=.7))
    return ''.join(b)


def galley_rich(pre, flag=True, oars=True, sail=True):
    b = []
    if sail:
        b.append(P('M-4 -62 L-4 -8', stroke='#3b2416', stroke_width=3))
        b.append(P('M-3 -60 L-3 -10', stroke='#b98a58', stroke_width=.7))
        b.append(P(SAILP, 'url(#%ssail)' % pre, **sw(1.5)))
        for (d_, w_) in [('M-6 -58 Q-14 -40 -24 -23', 1.6), ('M0 -54 Q-2 -38 -4 -24', 1.8), ('M14 -44 Q8 -32 8 -22.5', 1.8), ('M30 -36 Q22 -28 22 -21', 1.8), ('M46 -25 Q40 -21 40 -17.5', 1.6)]:
            b.append(P(d_, 'none', stroke='#9d8458', stroke_width=w_, stroke_opacity=.38, stroke_linecap='round'))
            b.append(P(d_.replace('M', 'M2 ', 0) if False else d_, 'none', stroke='#ffffff', stroke_width=.7, stroke_opacity=.5, stroke_linecap='round', transform='translate(2.4 .6)'))
        b.append(P('M-33 -22 Q16 -27 61 -15 Q16 -23 -33 -21 Z', '#6a5030', stroke='none', opacity=.3))
        b.append(P('M-4 -64 Q-8 -44 -6 -26', 'none', stroke='#d8c79c', stroke_width=1))
        b.append(P('M-6 -66 Q30 -50 64 -13', 'none', stroke='#5a3a1c', stroke_width=1.8, stroke_linecap='round'))
        b.append(P('M-38 -20 Q10 -30 66 -12', 'none', stroke='#6b4426', stroke_width=2.4))
        b.append(P('M-4 -64 L72 -20 M-4 -64 L-47 -31', 'none', stroke='#3b2416', stroke_width=.6, stroke_opacity=.7))
    if flag:
        b.append(P('M-4 -62 L-4 -78', stroke='#3b2416', stroke_width=2.4))
        b.append(banner(-6, -86, 34, 24, 'x'))
        b.append(P('M-17 -86 Q-14 -74 -18 -62 L-24 -62 Q-20 -74 -22 -85 Z', '#5a0e0a', opacity=.22, stroke='none'))
    if oars:
        for i in range(8):
            ox = -44 + i * 12.5
            b.append(P('M%s -2 L%s 14' % (fx(ox), fx(ox + 12)), 'none', stroke='#6b4426', stroke_width=2.2))
            b.append(P('M%s -2 L%s 2' % (fx(ox - .5), fx(ox + 3.5)), 'none', stroke='#c99a64', stroke_width=.6))
            b.append(P('M%s 12 l5 4 l-2 3 l-5 -4 Z' % fx(ox + 11), '#a87a4a', opacity=.8, stroke_width=.8))
            b.append(P('M%s 3.6 q3 -2 6.5 0' % fx(ox + .6), 'none', stroke='#ffffff', stroke_width=1, stroke_opacity=.85, stroke_linecap='round'))
    b.append(hull_rich(pre))
    b.append(R(-50, -33, 18, 5, '#c8483a', rx=1, **sw(1)))
    b.append(R(-49, -32.4, 16, 1.4, '#ee8a74', rx=.6, stroke='none', opacity=.8))
    b.append(L(-49, -28, -49, -24, '#3b2416', 1)); b.append(L(-33, -28, -33, -24, '#3b2416', 1))
    b.append(C(-47, -33.6, 1.5, '#ffd873', stroke=OUT, stroke_width=.6))
    b.append(L(70, -22, 80, -21, '#3b2416', 2.4))
    b.append(P('M60 2 q8 -2 16 3 M-56 3 q-8 3 -16 1', 'none', stroke='#ffffff', stroke_width=1.6, stroke_opacity=.85, stroke_linecap='round'))
    return ''.join(b)


def sky_sea_52_31(pre, H, hz, sx, sky_stops, sea_stops, seed):
    rnd = random.Random(seed)
    defs = common_defs(pre)
    defs += lg(pre + 'sky', sky_stops)
    defs += lg(pre + 'sea', sea_stops)
    defs += rg(pre + 'sun', [(0, '#fff6c8', 1), (.35, '#ffe08a', .55), (1, '#ffe08a', 0)])
    defs += lg(pre + 'ray', [(0, '#fff0b0', .5), (1, '#fff0b0', 0)])
    defs += lg(pre + 'hz', [(0, '#ffe6b0', 0), (1, '#ffe6b0', .75)])
    defs += lg(pre + 'hill', [(0, '#86ac62', 1), (.6, '#58885a', 1), (1, '#3b6448', 1)])
    defs += lg(pre + 'far', [(0, '#8e96c4', 1), (1, '#cbc4dc', 1)])
    defs += lg(pre + 'mid', [(0, '#7d95b8', 1), (1, '#b6bfd2', 1)])
    defs += side_defs(pre)
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    return defs, b, rnd


def sun_and_clouds(pre, b, sx, hz, clouds, streaks):
    # raggi di sole
    rays = ''
    for (a0, a1) in [(-70, -50), (-40, -28), (-12, 6), (22, 36), (50, 66)]:
        rays += P('M%s %s L%s %s L%s %s Z' % (sx, hz - 2, fx(sx + 140 * math.tan(math.radians(a0))), -40, fx(sx + 140 * math.tan(math.radians(a1))), -40), 'url(#%sray)' % pre, stroke='none', opacity=.5)
    b.append(G(rays, filter='url(#%sbl)' % pre))
    b.append(C(sx, hz - 3, 50, 'url(#%ssun)' % pre))
    b.append(cloud_bank(pre, clouds, streaks))
    b.append(C(sx, hz - 2, 15, '#fff0a8', stroke='none'))
    b.append(C(sx, hz - 2, 9, '#fffbe0', stroke='none'))


def sea_light(pre, b, rnd, sx, hz, H, k=1.0):
    b.append(waves(rnd, hz, H, k=k))
    b.append(grain(pre, 0, 0, W, hz, .12))
    b.append(grain(pre, 0, hz, W, H - hz, .2))
    b.append(glitter(rnd, sx, hz, H))
    b.append(R(0, hz - 5, W, 8, 'url(#%shz)' % pre, opacity=.8))


def reflect_hull(pre, x, y, s):
    return G(use_(pre + 'rf'), transform='translate(%s %s) scale(%s %s)' % (fx(x), fx(y + 4 * s), f(s), f(-s * .55)), opacity=.28)


def use_(i):
    return T('use', href='#' + i)


def scene52(H):
    pre = 'c52_'
    hz = H * .5
    sx = 152
    defs, b, rnd = sky_sea_52_31(pre, H, hz, sx,
                                 [(0, '#6b84c4', 1), (.3, '#a89ac8', 1), (.58, '#f0adaa', 1), (.82, '#ffd29a', 1), (1, '#ffeab4', 1)],
                                 [(0, '#f8d7a0', 1), (.12, '#8cbccc', 1), (.45, '#4a92b8', 1), (1, '#235f8e', 1)], 52)
    defs += T('g', hull_rich(pre), id=pre + 'rf')
    sun_and_clouds(pre, b, sx, hz, [(30, 21, 1.15, 1), (96, 11, .8, 1), (176, 30, 1.0, 1), (140, 9, .6, 1), (60, 40, .6, 1)],
                   [(110, 28, 70, .35), (10, 6, 60, .3), (150, 18, 50, .3)])
    # monti lontani, colline medie, costa vicina
    b.append(P('M0 %s L0 %s Q22 %s 48 %s Q70 %s 100 %s Q120 %s 136 %s L136 %s Z' % (f(hz), f(hz - 22), f(hz - 40), f(hz - 24), f(hz - 34), f(hz - 18), f(hz - 10), f(hz - 8), f(hz)), 'url(#%sfar)' % pre, stroke='none'))
    b.append(P('M0 %s L0 %s Q30 %s 66 %s Q96 %s 124 %s L124 %s Z' % (f(hz), f(hz - 24), f(hz - 36), f(hz - 18), f(hz - 8), f(hz - 4), f(hz)), 'url(#%smid)' % pre, stroke='none'))
    b.append(P('M0 %s L0 %s Q20 %s 50 %s Q80 %s 110 %s L110 %s Z' % (f(hz + 1), f(hz - 34), f(hz - 48), f(hz - 30), f(hz - 22), f(hz - 8), f(hz + 1)), '#8a85b2', stroke='none', opacity=.55))
    b.append(P('M0 %s L0 %s Q30 %s 70 %s Q110 %s 150 %s L150 %s Z' % (f(hz + 1), f(hz - 18), f(hz - 36), f(hz - 14), f(hz - 4), f(hz - 4), f(hz + 1)), 'url(#%shill)' % pre, **sw(1.2)))
    b.append(P('M0 %s Q30 %s 66 %s Q40 %s 0 %s Z' % (f(hz - 17), f(hz - 34), f(hz - 20), f(hz - 24), f(hz - 17)), '#c5e090', stroke='none', opacity=.35))
    b.append(campanile(22, hz - 12, 9, 26))
    for (hx, hw, hh) in [(36, 14, 10), (54, 12, 9), (8, 12, 9), (46, 8, 7)]:
        b.append(house(hx, hz - 8, hw, hh))
    for tx_ in (70, 84, 98, 112):
        b.append(tree(tx_, hz - 8 + (tx_ % 7) * .5, 4.4))
    for tx_, th in ((4, 14), (64, 13), (118, 12)):
        b.append(cypress(tx_, hz - 4, th, 2.4))
    b.append(P('M0 %s Q40 %s 90 %s Q140 %s 160 %s L160 %s L0 %s Z' % (f(hz), f(hz + 3), f(hz + 1), f(hz + 3), f(hz), f(hz + 7), f(hz + 7)), '#ecd49a', **sw(1)))
    b.append(P('M0 %s Q40 %s 90 %s Q140 %s 160 %s L160 %s L0 %s Z' % (f(hz + 3), f(hz + 5), f(hz + 3.5), f(hz + 5), f(hz + 3), f(hz + 7), f(hz + 7)), '#c9a064', stroke='none', opacity=.5))
    b.append(P('M0 %s Q40 %s 92 %s Q140 %s 162 %s' % (f(hz + 8), f(hz + 11), f(hz + 8), f(hz + 11), f(hz + 7)), 'none', stroke='#ffffff', stroke_width=1.6, stroke_opacity=.85))
    # riflesso della costa
    b.append(P('M0 %s L150 %s L150 %s Q80 %s 0 %s Z' % (f(hz + 8), f(hz + 8), f(hz + 24), f(hz + 20), f(hz + 22)), '#2c4a6a', opacity=.22, filter='url(#%sbl)' % pre))
    sea_light(pre, b, rnd, sx, hz, H, .9)
    # galea : ombra, riflesso, scafo
    gx, gy, gs = 112, hz + 38, .98
    b.append(E(gx, gy + 5, 70, 4.5, '#0b2a4a', opacity=.4, filter='url(#%sbl)' % pre))
    b.append(reflect_hull(pre, gx, gy, gs))
    b.append(P('M42 %s q12 -2 30 0 M80 %s q16 -2 34 0 M56 %s q10 -1.5 22 0' % (f(gy + 8), f(gy + 11), f(gy + 14)), 'none', stroke='#ffffff', stroke_width=1, stroke_opacity=.5))
    b.append(G(galley_rich(pre), transform='translate(%s %s) scale(%s)' % (fx(gx), fx(gy), f(gs))))
    b.append(P('M30 %s q10 -3 24 0 M150 %s q12 -3 30 0' % (f(H - 12), f(H - 8)), 'none', stroke='#ffffff', stroke_width=1.4, stroke_opacity=.6))
    b.append(R(0, 0, W, H, '#ffcf80', opacity=.05))
    return H, defs, ''.join(b), 'Galea veneziana'


# ------------------------------------------------------------------ carta 31
def scene31(H):
    pre = 'c31_'
    hz = H * .5
    sx = 122
    defs, b, rnd = sky_sea_52_31(pre, H, hz, sx,
                                 [(0, '#7f9cd4', 1), (.3, '#c1a8cc', 1), (.58, '#f6b6ac', 1), (.82, '#ffd69a', 1), (1, '#fff0b8', 1)],
                                 [(0, '#fadc9e', 1), (.12, '#8cc0d0', 1), (.45, '#4896c0', 1), (1, '#2a6c9e', 1)], 31)
    defs += T('g', galley_rich(pre + 'b', flag=True, oars=False, sail=True), id=pre + 'gs')
    defs += side_defs(pre + 'b')
    defs += T('clipPath', R(-80, -15, 170, 25, '#000000'), id=pre + 'cl')
    sun_and_clouds(pre, b, sx, hz, [(26, 20, 1.15, 1), (176, 17, .95, 1), (100, 8, .7, 1), (66, 34, .5, 1), (150, 36, .6, 1)],
                   [(70, 28, 70, .3), (140, 10, 60, .3)])
    # costa a destra
    b.append(P('M118 %s Q140 %s 160 %s Q185 %s 215 %s L215 %s L118 %s Z' % (f(hz + 1), f(hz - 26), f(hz - 22), f(hz - 40), f(hz - 30), f(hz + 1), f(hz + 1)), 'url(#%sfar)' % pre, stroke='none'))
    b.append(P('M150 %s Q170 %s 190 %s Q205 %s 215 %s L215 %s L150 %s Z' % (f(hz + 1), f(hz - 22), f(hz - 20), f(hz - 34), f(hz - 26), f(hz + 1), f(hz + 1)), '#8a80a8', stroke='none', opacity=.6))
    b.append(P('M170 %s Q190 %s 215 %s L215 %s L170 %s Z' % (f(hz + 1), f(hz - 16), f(hz - 8), f(hz + 1), f(hz + 1)), 'url(#%shill)' % pre, **sw(1.2)))
    b.append(campanile(196, hz - 8, 7, 18))
    for (hx, hw, hh) in [(177, 8, 6), (186, 7, 5)]:
        b.append(house(hx, hz - 1, hw, hh))
    for tx_, th in ((172, 9), (210, 11), (168, 6)):
        b.append(cypress(tx_, hz - 1, th, 1.8))
    b.append(P('M150 %s Q190 %s 215 %s L215 %s L150 %s Z' % (f(hz + 1), f(hz + 5), f(hz + 3), f(hz + 7), f(hz + 7)), '#ecd49a', stroke='none'))
    b.append(P('M150 %s Q190 %s 215 %s' % (f(hz + 6.5), f(hz + 9), f(hz + 7.5)), 'none', stroke='#ffffff', stroke_width=1.3, stroke_opacity=.85))
    sea_light(pre, b, rnd, sx, hz, H, .9)
    # flotta lontana azzurrata
    for k, (gx_, gy_) in enumerate([(26, hz + 9), (74, hz + 8), (122, hz + 9), (168, hz + 10)]):
        b.append(E(gx_, gy_ + 1.2, 18, 1.3, '#0b2a4a', opacity=.25))
        b.append(G(use_(pre + 'gs'), transform='translate(%s %s) scale(.26)' % (gx_, fx(gy_)), opacity=.88))
    b.append(R(0, hz - 2, W, 22, 'url(#%shz)' % pre, opacity=.0))
    # galea principale
    gx, gy, gs = 100, hz + 52, .96
    b.append(E(gx, gy + 5, 70, 4.5, '#0b2a4a', opacity=.4, filter='url(#%sbl)' % pre))
    defs_late = T('g', hull_rich(pre), id=pre + 'rf')
    defs += defs_late
    b.append(reflect_hull(pre, gx, gy, gs))
    b.append(P('M40 %s q12 -2 30 0 M78 %s q16 -2 34 0' % (f(gy + 8), f(gy + 11)), 'none', stroke='#ffffff', stroke_width=1, stroke_opacity=.5))
    b.append(G(galley_rich(pre, flag=False, oars=True, sail=False), transform='translate(%s %s) scale(%s)' % (fx(gx), fx(gy), f(gs))))
    dk = gy - 18 * gs
    b.append(E(86, dk + 2, 12, 2.4, '#3a2010', opacity=.3)); b.append(E(112, dk + 2, 12, 2.4, '#3a2010', opacity=.3))
    b.append(nico(86, dk - 14, .52, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(112, dk - 14, .52, expr='happy', ra=(30, -34), la=(-22, 16)))
    # parte frontale dello scafo davanti alle gambe
    b.append(G(T('g', use_(pre + 'rf'), clip_path='url(#%scl)' % pre), transform='translate(%s %s) scale(%s)' % (fx(gx), fx(gy), f(gs))))
    b.append(G(use_(pre + 'rf'), transform='translate(0 0)', opacity=0))
    # Leo con alone dorato
    b.append(C(100, 40, 24, 'url(#%ssun)' % pre, opacity=.55))
    b.append(leo(100, 40, .46, wing='small'))
    for (sx_, sy_) in [(60, 22), (160, 30), (140, 12)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx_, sy_ - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'La galea dei liberati raggiunge la flotta'


# ------------------------------------------------------------------ carta 9 : bussola sulla carta nautica
def scene9(H):
    pre = 'c9_'
    rnd = random.Random(9)
    defs = common_defs(pre)
    defs += lg(pre + 'parch', [(0, '#f6e4b8', 1), (.5, '#ecd29c', 1), (1, '#d6b57a', 1)])
    defs += rg(pre + 'dial', [(0, '#fffaf0', 1), (.8, '#f6e9c8', 1), (1, '#e3cf9c', 1)])
    defs += lg(pre + 'brass', [(0, '#fff0b4', 1), (.35, '#e0b04a', 1), (.7, '#a77621', 1), (1, '#6e4a14', 1)], 0, 0, 1, 1)
    defs += lg(pre + 'brass2', [(0, '#7a5216', 1), (.5, '#d6a63c', 1), (1, '#fff0b4', 1)], 0, 0, 1, 1)
    defs += lg(pre + 'slv', [(0, '#fbdc6a', 1), (1, '#cf9a1e', 1)], 0, 0, 1, 1)
    defs += rg(pre + 'vig', [(0, '#ffffff', 0), (.7, '#7a4a1a', .0), (1, '#5a3410', .5)])
    defs += rg(pre + 'gl', [(0, '#ffffff', .0), (.75, '#ffffff', .0), (1, '#ffffff', .22)])
    b = [R(0, 0, W, H, 'url(#%sparch)' % pre)]
    for (cx, cy, rx, ry, op) in [(30, 24, 36, 18, .22), (190, H - 20, 40, 20, .22), (110, H - 8, 50, 14, .18), (150, 20, 30, 12, .14)]:
        b.append(E(cx, cy, rx, ry, '#a07a40', opacity=op, filter='url(#%sbl3)' % pre))
    b.append(grain(pre, 0, 0, W, H, .3))
    fib = ''
    for _ in range(60):
        x = rnd.uniform(0, W); y = rnd.uniform(0, H); a = rnd.uniform(0, 6.28); l = rnd.uniform(3, 9)
        fib += 'M%s %s l%s %s' % (fx(x), fx(y), fx(l * math.cos(a)), fx(l * math.sin(a)))
    b.append(P(fib, 'none', stroke='#a98650', stroke_width=.4, stroke_opacity=.35))
    # carta: mare azzurrato vicino alle coste, costiere con tratteggio
    b.append(P('M0 22 Q20 16 34 26 Q46 36 40 52 Q34 70 18 80 Q8 86 0 84 Z', '#d6b57a', stroke='#6a4a22', stroke_width=1.4))
    b.append(P('M0 22 Q20 16 34 26 Q46 36 40 52 Q34 70 18 80 Q8 86 0 84', 'none', stroke='#7aa0b8', stroke_width=3.5, stroke_opacity=.3, transform='translate(3 2)'))
    b.append(P('M215 14 Q196 22 190 40 Q186 58 200 68 Q210 74 215 72 Z', '#d6b57a', stroke='#6a4a22', stroke_width=1.4))
    b.append(P('M215 14 Q196 22 190 40 Q186 58 200 68 Q210 74 215 72', 'none', stroke='#7aa0b8', stroke_width=3.5, stroke_opacity=.3, transform='translate(-3 2)'))
    b.append(P('M58 18 q10 -6 18 2 q4 8 -6 10 q-10 0 -12 -12 Z', '#d6b57a', stroke='#6a4a22', stroke_width=1.2))
    b.append(P('M170 %s q12 -6 22 2 q2 10 -10 11 q-12 -2 -12 -13 Z' % f(H - 22), '#d6b57a', stroke='#6a4a22', stroke_width=1.2))
    hat = ''
    for k in range(7):
        hat += 'M%s %s l-3 4' % (fx(4 + k * 4), fx(30 + k * 6))
    b.append(P(hat, 'none', stroke='#6a4a22', stroke_width=.5, stroke_opacity=.7))
    hat = ''
    for k in range(5):
        hat += 'M%s %s l3 3' % (fx(196 + k * 3), fx(28 + k * 8))
    b.append(P(hat, 'none', stroke='#6a4a22', stroke_width=.5, stroke_opacity=.7))
    for (hx, hy) in [(10, 40), (14, 60), (200, 46)]:
        b.append(P('M%s %s l3 -5 l3 5' % (hx, hy), 'none', stroke='#6a4a22', stroke_width=.8))
    for k in range(7):
        b.append(P('M%s %s q4 -3 8 0 q4 3 8 0' % (60 + k * 20, 100 + (k % 3) * 9), 'none', stroke='#4f7090', stroke_width=1.1, stroke_opacity=.7))
    b.append(P('M150 22 q6 -5 12 0 M150 22 l0 -8 M150 14 l10 4 l-10 4 Z', '#a8322a', stroke='#5a3a1a', stroke_width=.6))
    # galea disegnata a inchiostro sulla carta
    b.append(G(P('M-9 0 Q0 4 9 0 L12 -4 L-11 -4 Z', '#8a6a3a', stroke='#4a3016', stroke_width=.7), P('M0 -4 L0 -14 L7 -6 Z', '#fbf1d6', stroke='#4a3016', stroke_width=.6), P('M-8 5 q8 2 16 0', 'none', stroke='#4f7090', stroke_width=.6), opacity=.9, transform='translate(168 %s)' % f(H - 78)))
    rh = ''
    for i in range(12):
        a = i * math.pi / 6
        rh += 'M92 %s L%s %s' % (fx(H * .46), fx(92 + 140 * math.cos(a)), fx(H * .46 + 140 * math.sin(a)))
    b.append(P(rh, 'none', stroke='#7a5a2e', stroke_width=.5, stroke_opacity=.4))
    b.append(P('M30 %s Q70 %s 105 %s T196 %s' % (f(H - 28), f(H - 58), f(H - 40), f(H - 80)), 'none', stroke='#a8322a', stroke_width=1.6, stroke_dasharray='4 4'))
    b.append(G(P('M0 -9 L2.4 -2.4 L9 0 L2.4 2.4 L0 9 L-2.4 2.4 L-9 0 L-2.4 -2.4 Z', '#a8322a', stroke='#5a3a1a', stroke_width=.8), C(0, 0, 11, 'none', stroke='#5a3a1a', stroke_width=.8), transform='translate(24 %s)' % f(H - 22)))
    # pieghe della carta
    b.append(P('M0 %s L%s %s' % (f(H * .66), W, f(H * .6)), 'none', stroke='#6a4a22', stroke_width=.7, stroke_opacity=.3))
    b.append(P('M0 %s L%s %s' % (f(H * .66 + 1.2), W, f(H * .6 + 1.2)), 'none', stroke='#fff6d8', stroke_width=.9, stroke_opacity=.5))
    # bussola
    cx, cy, r = 92, H * .46, 54
    b.append(E(cx + 8, cy + r + 6, r + 6, 9, '#3a2410', opacity=.45, filter='url(#%sbl)' % pre))
    b.append(C(cx + 5, cy + 7, r + 8, '#3a2410', opacity=.4, filter='url(#%sbl)' % pre))
    b.append(C(cx, cy, r + 8, 'url(#%sbrass)' % pre, stroke=OUT, stroke_width=2))
    b.append(C(cx, cy, r + 3, 'none', stroke='url(#%sbrass2)' % pre, stroke_width=2.2))
    b.append(C(cx, cy, r + 3, 'none', stroke='#6e4a14', stroke_width=.5))
    b.append(C(cx, cy, r + 6.5, 'none', stroke='#fff0b4', stroke_width=.6, stroke_opacity=.8))
    for i in range(24):
        a = i * math.pi / 12
        b.append(C(cx + (r + 5.8) * math.cos(a), cy + (r + 5.8) * math.sin(a), .9, '#6b4510', stroke='none'))
    b.append(C(cx, cy, r + .5, '#6b4510', stroke='none'))
    b.append(rose(cx, cy, r - 2, pre))
    b.append(C(cx, cy, r - 2, 'url(#%sgl)' % pre, stroke='none'))
    b.append(P('M%s %s A%s %s 0 0 1 %s %s' % (f(cx - r * .72), f(cy - r * .35), f(r * .8), f(r * .8), f(cx + r * .1), f(cy - r * .78)), 'none', stroke='#ffffff', stroke_width=3, stroke_opacity=.6, stroke_linecap='round'))
    b.append(P('M%s %s A%s %s 0 0 1 %s %s' % (f(cx - r * .8), f(cy - r * .2), f(r * .86), f(r * .86), f(cx - r * .5), f(cy - r * .66)), 'none', stroke='#ffffff', stroke_width=1.2, stroke_opacity=.7, stroke_linecap='round'))
    b.append(P('M%s %s A%s %s 0 0 0 %s %s' % (f(cx + r * .5), f(cy + r * .72), f(r * .9), f(r * .9), f(cx + r * .8), f(cy + r * .3)), 'none', stroke='#ffffff', stroke_width=1.2, stroke_opacity=.4, stroke_linecap='round'))
    b.append(C(cx, cy - r - 12, 6, 'none', stroke=OUT, stroke_width=5))
    b.append(C(cx, cy - r - 12, 6, 'none', stroke='#e0b04a', stroke_width=2.6))
    b.append(P('M%s %s a6 6 0 0 1 8 -3' % (f(cx - 5), f(cy - r - 14)), 'none', stroke='#fff6c0', stroke_width=.8))
    # mano di Sofia (manica gialla)
    hx, hy = cx + 40, cy + 44
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(hx + 6), f(hy + 8), f(hx + 40), f(hy - 4), f(W + 4), f(H + 4), f(hx + 20), f(H + 4)), '#3a2410', opacity=.3, stroke='none', transform='translate(3 3)', filter='url(#%sbl0)' % pre))
    b.append(P('M%s %s L%s %s L%s %s L%s %s Q%s %s %s %s Z' % (f(hx + 4), f(hy + 14), f(hx + 34), f(hy - 2), f(W + 6), f(H - 40), f(W + 6), f(H + 6), f(hx + 40), f(H + 6), f(hx + 12), f(hy + 14)), 'url(#%sslv)' % pre, **sw(2)))
    b.append(P('M%s %s Q%s %s %s %s' % (f(hx + 22), f(hy + 14), f(hx + 40), f(hy + 30), f(hx + 52), f(H + 2)), 'none', stroke='#b07a12', stroke_width=1.3))
    b.append(P('M%s %s Q%s %s %s %s' % (f(hx + 38), f(hy + 4), f(hx + 52), f(hy + 18), f(hx + 70), f(H - 20)), 'none', stroke='#b07a12', stroke_width=1.3))
    b.append(P('M%s %s Q%s %s %s %s' % (f(hx + 30), f(hy + 12), f(hx + 44), f(hy + 24), f(hx + 58), f(H - 6)), 'none', stroke='#fff2a0', stroke_width=.8, stroke_opacity=.7))
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(hx + 4), f(hy + 14), f(hx + 34), f(hy - 2), f(hx + 38), f(hy + 6), f(hx + 10), f(hy + 20)), '#e9b030', **sw(2)))
    b.append(P('M%s %s Q%s %s %s %s L%s %s Q%s %s %s %s Z' % (f(hx + 2), f(hy + 12), f(hx - 8), f(hy + 2), f(hx - 6), f(hy - 8), f(hx + 26), f(hy - 4), f(hx + 30), f(hy + 8), f(hx + 14), f(hy + 18)), '#fde3c8', **sw(1.8)))
    for (kx, ky) in [(8, -2), (14, 4), (18, 10)]:
        b.append(C(hx + kx - 6, hy + ky - 4, 6, '#fde3c8', **sw(1.5)))
    d = 'M%s %s L%s %s' % (f(hx + 2), f(hy - 8), f(hx - 24), f(hy - 30))
    b.append(P(d, 'none', stroke=OUT, stroke_width=9, stroke_linecap='round'))
    b.append(P(d, 'none', stroke='#fde3c8', stroke_width=6, stroke_linecap='round'))
    b.append(P('M%s %s l3 -2' % (f(hx - 22), f(hy - 31)), 'none', stroke='#f0b898', stroke_width=1.6, stroke_linecap='round'))
    d = 'M%s %s L%s %s' % (f(hx + 6), f(hy + 2), f(hx - 6), f(hy - 12))
    b.append(P(d, 'none', stroke=OUT, stroke_width=8, stroke_linecap='round'))
    b.append(P(d, 'none', stroke='#fde3c8', stroke_width=5, stroke_linecap='round'))
    b.append(R(0, 0, W, H, 'url(#%svig)' % pre))
    return H, defs, ''.join(b), 'La bussola'


CARDS = {
    '40': ('ENIGMA', 'LO SCHIERAMENTO', scene40, 184),
    '52': ('RISPOSTA', 'GIUSTO!', scene52, 148),
    '9': ('OGGETTO ROSSO', 'LA BUSSOLA', scene9, 165),
    '31': ('COMBINAZIONE', 'IN SALVO!', scene31, 150),
}

if __name__ == '__main__':
    out = {}
    for n, (typ, title, fn, H) in CARDS.items():
        H, defs, body, aria = fn(float(H))
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n])
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        assert not re.search(r'<text', art), n
        out[n] = html
        print(n, len(html) // 1024, 'KB')
    json.dump(out, open(HERE + '/ep9a_ricco.json', 'w'), ensure_ascii=False)
