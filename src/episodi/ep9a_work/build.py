import os, sys, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, leo
from common import card_front, svg, hid

W = 215
TEXTS = json.load(open(HERE + '/../ep9a_new_texts.json'))


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def rg(gid, stops):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('radialGradient', st, id=gid, cx=.5, cy=.5, r=.5)


def sw(s=1):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def ripples(rnd, n, x0, x1, y0, y1, col='#ffffff', op=.45):
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); w = rnd.uniform(6, 14)
        out.append(P('M%s %s q%s -2 %s 0' % (f(x), f(y), f(w / 2), f(w)), 'none', stroke=col, stroke_width=1, stroke_opacity=op, stroke_linecap='round'))
    return ''.join(out)


# ---------------------------------------------------------------- top-down ships (face right)
def galley_top(x, cy):
    Lh = 26
    b = [E(x + Lh / 2 + 1.5, cy + 2.4, Lh / 2 + 5, 3.6, '#0b2a4a', opacity=.28)]
    b.append(P('M%s %s q-3 1.5 -2 3 q-1 0 0 0' % (f(x - 5), f(cy - 0.5)), 'none', stroke='#ffffff', stroke_width=1, stroke_opacity=.55))
    for i in range(7):
        xi = x + 4 + i * 3.1
        b.append(L(xi, cy - 2.4, xi - 3, cy - 5.2, '#3b2416', 1))
        b.append(L(xi, cy + 2.4, xi - 3, cy + 5.2, '#3b2416', 1))
    hull = 'M%s %s L%s %s Q%s %s %s %s Q%s %s %s %s L%s %s Q%s %s %s %s Z' % (
        f(x), f(cy - 2.7), f(x + Lh - 4), f(cy - 3), f(x + Lh + 1), f(cy - 2), f(x + Lh + 6), f(cy),
        f(x + Lh + 1), f(cy + 2), f(x + Lh - 4), f(cy + 3), f(x), f(cy + 2.7), f(x - 1.5), f(cy), f(x), f(cy - 2.7))
    b.append(P(hull, '#8a5a34', **sw(.9)))
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(x + 2), f(cy - 1.2), f(x + Lh - 3), f(cy - 1.4), f(x + Lh - 3), f(cy + 1.4), f(x + 2), f(cy + 1.2)), '#e4c488'))
    b.append(L(x + 11, cy - 2.2, x + 11, cy + 2.2, '#fff7e0', 1.6))
    b.append(L(x + Lh + 1, cy, x + Lh + 6, cy, '#3b2416', 1))
    return G(*b)


def galleass_top(x, cy):
    Lh = 36
    b = [E(x + Lh / 2 + 2, cy + 3.5, Lh / 2 + 6, 7.4, '#0b2a4a', opacity=.3)]
    for i in range(5):
        xi = x + 6 + i * 6
        b.append(L(xi, cy - 6, xi - 2.5, cy - 9.2, '#3b2416', 1))
        b.append(L(xi, cy + 6, xi - 2.5, cy + 9.2, '#3b2416', 1))
    hull = 'M%s %s L%s %s Q%s %s %s %s Q%s %s %s %s L%s %s Q%s %s %s %s Z' % (
        f(x), f(cy - 6.4), f(x + Lh - 7), f(cy - 6.8), f(x + Lh), f(cy - 5), f(x + Lh + 5), f(cy),
        f(x + Lh), f(cy + 5), f(x + Lh - 7), f(cy + 6.8), f(x), f(cy + 6.4), f(x - 3), f(cy), f(x), f(cy - 6.4))
    b.append(P(hull, '#4f3220', **sw(1.1)))
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(x + 2), f(cy - 4.2), f(x + Lh - 8), f(cy - 4.4), f(x + Lh - 8), f(cy + 4.4), f(x + 2), f(cy + 4.2)), '#d2ab6c'))
    for i in range(5):
        xi = x + 5 + i * 6
        for sy in (-1, 1):
            b.append(C(xi, cy + sy * 5.6, 1.5, '#1a0f08', stroke='#f0d9a0', stroke_width=.7))
    b.append(R(x + Lh - 9, cy - 5, 9, 10, '#8c5a34', rx=1.2, **sw(.9)))
    b.append(R(x + Lh - 7, cy - 3, 5, 6, '#c79a5d', rx=.8, **sw(.6)))
    for sy in (-1.6, 1.6):
        b.append(L(x + Lh, cy + sy, x + Lh + 5, cy + sy, '#1a0f08', 1.6))
    for i in range(3):
        mx = x + 7 + i * 8.5
        b.append(R(mx - 1.3, cy - 5.6, 2.6, 11.2, '#fbf1d6', rx=1.2, **sw(.8)))
    return G(*b)


def scene40(H):
    pre = 'c40_'
    rnd = random.Random(40)
    defs = lg(pre + 'sea', [(0, '#5fb4d8', 1), (.5, '#3f93c4', 1), (1, '#2a6fa6', 1)])
    defs += lg(pre + 'land', [(0, '#6fa65a', 1), (1, '#4c8545', 1)])
    defs += lg(pre + 'beach', [(0, '#f2dfa8', 1), (1, '#e2c37e', 1)])
    defs += rg(pre + 'sun', [(0, '#fff6c0', .8), (1, '#fff6c0', 0)])
    b = [R(0, 0, W, H, 'url(#%ssea)' % pre)]
    b.append(E(150, H * .5, 110, 80, 'url(#%ssun)' % pre))
    b.append(ripples(rnd, 38, 2, 200, 30, H - 4))
    # coast along the top
    shore = 'L%s 25 Q200 31 180 26 Q160 22 140 28 Q120 33 100 27 Q80 22 60 28 Q40 33 22 27 Q8 24 0 27 Z' % W
    b.append(P('M0 0 L%s 0 ' % W + shore, '#b89a5a', stroke='none', transform='translate(0 2.5)'))
    b.append(P('M0 0 L%s 0 ' % W + shore, 'url(#%sbeach)' % pre, stroke='none'))
    b.append(P('M0 27 Q8 24 22 27 Q40 33 60 28 Q80 22 100 27 Q120 33 140 28 Q160 22 180 26 Q200 31 %s 25' % W, 'none', stroke='#ffffff', stroke_width=2, stroke_opacity=.85))
    b.append(R(0, 0, W, 20, 'url(#%sland)' % pre))
    for (cx, rx, ry, col) in [(14, 36, 18, '#8a6c3c'), (58, 32, 15, '#5f9a4e'), (104, 40, 19, '#9a7a46'), (156, 34, 16, '#6aa756'), (200, 32, 18, '#8a6c3c')]:
        b.append(E(cx, 14, rx, ry, col, **sw(.8)))
        b.append(E(cx - 7, 14 - ry * .45, rx * .5, ry * .3, '#ffffff', opacity=.2, stroke='none'))
        b.append(E(cx + 8, 14 + ry * .2, rx * .5, ry * .3, '#000000', opacity=.08, stroke='none'))
    for tx_ in (6, 30, 44, 76, 92, 124, 146, 166, 178, 208):
        b.append(C(tx_, 14 + (tx_ % 5), 3.6, '#2f6a3a', **sw(.7)))
        b.append(C(tx_ - 1, 13 + (tx_ % 5), 1.4, '#7fc06a', stroke='none'))
    for hx in (50, 118, 186):
        b.append(R(hx, 16, 7, 5, '#efe0bc', **sw(.7)))
        b.append(P('M%s 16 L%s 12 L%s 16 Z' % (hx - .5, hx + 3.5, hx + 7.5), '#c8683f', **sw(.7)))
    # groups
    top = 32
    zh = 40
    sepa = (H - top - 3 - 3 * zh) / 2.0
    cys = [top + zh / 2 + i * (zh + sepa) for i in range(3)]
    for cy in cys:
        b.append(R(70, cy - zh / 2, 130, zh, '#ffffff', rx=8, opacity=.22, stroke='#ffffff', stroke_width=1.4, stroke_opacity=.95, stroke_dasharray='4 3'))
    mid = cys[1]
    b.append(R(1, mid - 17, 67, 34, '#ffffff', rx=8, opacity=.22, stroke='#ffffff', stroke_width=1.4, stroke_opacity=.95, stroke_dasharray='4 3'))
    ships = []
    spec = [(5, cys[0]), (6, cys[1]), (5, cys[2])]
    for n, cy in spec:
        if n == 6:
            for r in (-13.5, 0, 13.5):
                ships.append(galley_top(74, cy + r)); ships.append(galley_top(112, cy + r))
        else:
            for r in (-13.5, 0, 13.5):
                ships.append(galley_top(74, cy + r))
            for r in (-6.75, 6.75):
                ships.append(galley_top(112, cy + r))
        for r in (-9.5, 9.5):
            ships.append(galleass_top(152, cy + r))
    for r in (-7, 7):
        for x in (4, 33):
            ships.append(galley_top(x, mid + r))
    b.extend(ships)
    return H, defs, ''.join(b), 'Schieramento della flotta'


# ---------------------------------------------------------------- side-view galley (faces right)
def galley_side(x, y, s=1, pre='g', flag=True, oars=True, sail=True, rowers=False):
    b = []
    # shadow / reflection
    b.append(E(0, 3, 70, 4.5, '#0b2a4a', opacity=.3, stroke='none'))
    if sail:
        b.append(P('M-4 -62 L-4 -8', stroke='#3b2416', stroke_width=3))
        b.append(P('M-34 -22 Q-6 -26 -4 -64 Q30 -48 62 -14 Q16 -26 -34 -22 Z', '#fbf1d6', **sw(1.5)))
        b.append(P('M-4 -64 Q-8 -44 -6 -26 M10 -48 Q8 -34 14 -22', 'none', stroke='#d8c79c', stroke_width=1.2))
        b.append(P('M-38 -20 Q10 -30 66 -12', 'none', stroke='#6b4426', stroke_width=2.6))
    if flag:
        b.append(P('M-4 -62 L-4 -78', stroke='#3b2416', stroke_width=2.4))
        b.append(banner(-6, -86, 34, 24, pre + 'fl'))
    # oars
    if oars:
        for i in range(8):
            ox = -44 + i * 12.5
            b.append(P('M%s -2 L%s 14' % (f(ox), f(ox + 12)), 'none', stroke='#6b4426', stroke_width=2.2))
            b.append(P('M%s 12 l5 4 l-2 3 l-5 -4 Z' % f(ox + 11), '#a87a4a', stroke_width=.8))
    # hull
    b.append(P('M-62 -14 Q-60 -22 -50 -22 L-46 -30 L-34 -28 L-30 -14 L50 -14 Q62 -14 70 -22 L76 -20 Q70 -4 56 2 L-46 2 Q-58 0 -62 -14 Z', 'url(#%shull)' % pre, **sw(1.8)))
    b.append(P('M-60 -9 L56 -9', 'none', stroke='#e9c46a', stroke_width=1.8))
    b.append(P('M-58 -3 Q0 1 54 -3', 'none', stroke='#2e1a0e', stroke_width=1, opacity=.6))
    for i in range(9):
        b.append(C(-34 + i * 10, -5.5, 2, '#2a1a10', stroke='none'))
    b.append(R(-50, -33, 18, 5, '#c8483a', rx=1, **sw(1)))
    b.append(P('M-62 -14 Q-60 -22 -50 -22', 'none', stroke='#e9c46a', stroke_width=1.5))
    b.append(L(70, -22, 80, -21, '#3b2416', 2.4))
    # bow foam
    b.append(P('M60 2 q8 -2 16 3 M-56 3 q-8 3 -16 1', 'none', stroke='#ffffff', stroke_width=1.6, stroke_opacity=.8, stroke_linecap='round'))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def banner(x, y, w, h, pre):
    b = [P('M%s %s Q%s %s %s %s L%s %s Q%s %s %s %s Z' % (
        f(x), f(y), f(x - w * .4), f(y + h * .1), f(x - w), f(y + 1), f(x - w), f(y + h + 1), f(x - w * .4), f(y + h * 1.1), f(x), f(y + h)), '#c8332a', **sw(1.2))]
    b.append(P('M%s %s L%s %s' % (f(x - w + 1), f(y + 2), f(x - w + 1), f(y + h)), 'none', stroke='#e9c46a', stroke_width=1.4))
    lx, ly = x - w * .52, y + h * .52
    b.append(lion(lx, ly, .62))
    return G(*b)


def lion(cx, cy, s):
    b = [P('M-12 2 Q-14 -10 -8 -14 Q-4 -8 -3 -2 Z', '#f4c64e', stroke=OUT, stroke_width=1.2),
         P('M-4 -2 Q0 -20 10 -22 Q8 -12 6 -4 Z', '#f4c64e', stroke=OUT, stroke_width=1.2),
         E(0, 2, 11, 6, '#f4c64e', stroke=OUT, stroke_width=1.3),
         P('M-10 6 L-11 14 M-4 8 L-4 14 M5 8 L6 14 M10 4 L13 12', 'none', stroke=OUT, stroke_width=2.4, stroke_linecap='round'),
         P('M-10 2 Q-16 -2 -14 -8', 'none', stroke=OUT, stroke_width=1.6),
         C(9, -5, 6, '#e39a3b', stroke=OUT, stroke_width=1.2), C(10, -4, 3.8, '#f4c64e', stroke='none')]
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(cx), f(cy), f(s)))


def hull_defs(pre):
    return lg(pre + 'hull', [(0, '#a8703c', 1), (1, '#6e4524', 1)])


# ---------------------------------------------------------------- card 52
def scene52(H):
    pre = 'c52_'
    rnd = random.Random(52)
    hz = H * .5
    defs = lg(pre + 'sky', [(0, '#7f8fc8', 1), (.4, '#e9a9b8', 1), (.75, '#ffcf9a', 1), (1, '#ffe7b0', 1)])
    defs += lg(pre + 'sea', [(0, '#f6c98f', 1), (.25, '#7fb0c8', 1), (1, '#3a7aa6', 1)])
    defs += rg(pre + 'sun', [(0, '#fff3b0', 1), (.5, '#ffd978', .5), (1, '#ffd978', 0)])
    defs += lg(pre + 'hill', [(0, '#6a8a5a', 1), (1, '#3f6a4a', 1)])
    defs += hull_defs(pre)
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(C(150, hz - 4, 46, 'url(#%ssun)' % pre))
    b.append(C(150, hz - 2, 15, '#fff0a8', stroke='none'))
    for (cx, cy, s, op) in [(30, 20, 1.1, .85), (100, 12, .8, .7), (180, 28, .9, .75)]:
        b.append(G(E(0, 0, 36, 7, '#ffe0d0'), E(14, -5, 22, 6, '#fff0e6'), E(-14, -4, 18, 5, '#ffd0c8'), opacity=op, transform='translate(%s %s) scale(%s)' % (cx, cy, s)))
    # coast: hills left and behind
    b.append(P('M0 %s L0 %s Q20 %s 50 %s Q80 %s 110 %s L110 %s Z' % (f(hz + 1), f(hz - 34), f(hz - 48), f(hz - 30), f(hz - 22), f(hz - 8), f(hz + 1)), '#7a6f9a', stroke='none', opacity=.7))
    b.append(P('M0 %s L0 %s Q30 %s 70 %s Q110 %s 150 %s L150 %s Z' % (f(hz + 1), f(hz - 18), f(hz - 36), f(hz - 14), f(hz - 4), f(hz - 4), f(hz + 1)), 'url(#%shill)' % pre, **sw(1.2)))
    # village tower and houses
    b.append(R(22, hz - 38, 9, 26, '#e8d5b0', **sw(1.2)))
    b.append(P('M20 %s L26.5 %s L33 %s Z' % (f(hz - 38), f(hz - 48), f(hz - 38)), '#b9503a', **sw(1.2)))
    b.append(R(25, hz - 33, 3, 5, '#3b2416', stroke='none'))
    for (hx, hw) in [(36, 14), (54, 12), (8, 12)]:
        b.append(R(hx, hz - 18, hw, 10, '#efe0bc', **sw(1)))
        b.append(P('M%s %s L%s %s L%s %s Z' % (f(hx - 1), f(hz - 18), f(hx + hw / 2), f(hz - 25), f(hx + hw + 1), f(hz - 18)), '#c8683f', **sw(1)))
    for tx_ in (70, 84, 98, 112):
        b.append(P('M%s %s l-3 -3 M%s %s l3 -3' % (tx_, hz - 3, tx_, hz - 3), 'none', stroke='#2e5a3a', stroke_width=0))
        b.append(C(tx_, hz - 10 + (tx_ % 7) * .5, 4, '#3f7a4a', **sw(.9)))
    # shore strip
    b.append(P('M0 %s Q40 %s 90 %s Q140 %s 160 %s L160 %s L0 %s Z' % (f(hz), f(hz + 3), f(hz + 1), f(hz + 3), f(hz), f(hz + 7), f(hz + 7)), '#e8cf94', **sw(1)))
    b.append(P('M0 %s Q40 %s 92 %s Q140 %s 162 %s' % (f(hz + 8), f(hz + 11), f(hz + 8), f(hz + 11), f(hz + 7)), 'none', stroke='#ffffff', stroke_width=1.6, stroke_opacity=.85))
    # sun reflection
    for i in range(7):
        b.append(P('M%s %s q%s -1 %s 0' % (f(150 - 20 + i * 2), f(hz + 6 + i * 9), f(18 - i), f(34 - i * 3)), 'none', stroke='#fff0a8', stroke_width=2.2 - i * .2, stroke_opacity=.7, stroke_linecap='round'))
    b.append(ripples(rnd, 24, 2, 205, hz + 6, H - 4, '#ffffff', .4))
    b.append(galley_side(112, hz + 38, .98, pre))
    b.append(P('M30 %s q10 -3 24 0 M150 %s q12 -3 30 0' % (f(H - 12), f(H - 8)), 'none', stroke='#ffffff', stroke_width=1.4, stroke_opacity=.6))
    return H, defs, ''.join(b), 'Galea veneziana'


# ---------------------------------------------------------------- card 9
def rose(cx, cy, r, pre):
    b = []
    b.append(C(cx, cy, r, 'url(#%sdial)' % pre, stroke=OUT, stroke_width=1.6))
    b.append(C(cx, cy, r * .88, 'none', stroke='#8a5a2b', stroke_width=1))
    for i in range(32):
        a = i * math.pi / 16
        r1, r2 = (r * .88, r * .78) if i % 2 == 0 else (r * .88, r * .83)
        b.append(L(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + r2 * math.cos(a), cy + r2 * math.sin(a), '#5a3a1a', .9))
    for k, (rr, col, ww) in enumerate([(.62, '#b9503a', .11), (.8, '#2e4a6a', .15), (.8, '#2e4a6a', .15)]):
        pass
    def star_pts(n, rl, rs, rot):
        pts = []
        for i in range(n * 2):
            a = rot + i * math.pi / n
            rr = rl if i % 2 == 0 else rs
            pts.append('%s,%s' % (f(round(cx + rr * math.cos(a), 2)), f(round(cy + rr * math.sin(a), 2))))
        return ' '.join(pts)
    b.append(T('polygon', points=star_pts(8, r * .62, r * .2, math.pi / 8), fill='#d9b25a', stroke=OUT, stroke_width=.9, stroke_linejoin='round'))
    b.append(T('polygon', points=star_pts(4, r * .8, r * .13, -math.pi / 2), fill='#b9503a', stroke=OUT, stroke_width=1, stroke_linejoin='round'))
    # half-dark shading on each point for relief
    for i in range(4):
        a = -math.pi / 2 + i * math.pi / 2
        b.append(P('M%s %s L%s %s L%s %s Z' % (f(cx), f(cy), f(cx + r * .8 * math.cos(a)), f(cy + r * .8 * math.sin(a)), f(cx + r * .13 * math.cos(a + math.pi / 4)), f(cy + r * .13 * math.sin(a + math.pi / 4))), '#7a2a20', opacity=.55, stroke='none'))
    # fleur at north
    ny = cy - r * .8
    b.append(P('M%s %s q-4 -3 0 -9 q4 6 0 9 M%s %s q-6 -2 -6 -7 M%s %s q6 -2 6 -7' % (f(cx), f(ny + 1), f(cx), f(ny + 1), f(cx), f(ny + 1)), '#e9c46a', stroke=OUT, stroke_width=1))
    b.append(C(cx, cy, r * .09, '#e9c46a', stroke=OUT, stroke_width=1))
    b.append(C(cx - r * .03, cy - r * .03, r * .03, '#ffffff', stroke='none', opacity=.8))
    return G(*b)


def scene9(H):
    pre = 'c9_'
    rnd = random.Random(9)
    defs = lg(pre + 'parch', [(0, '#f2dfb0', 1), (1, '#d9bc82', 1)])
    defs += rg(pre + 'dial', [(0, '#fffaf0', 1), (.8, '#f6e9c8', 1), (1, '#e3cf9c', 1)])
    defs += lg(pre + 'brass', [(0, '#fbe7a0', 1), (.45, '#d8a73e', 1), (1, '#8a5f1c', 1)], 0, 0, 1, 1)
    defs += lg(pre + 'slv', [(0, '#f7d25a', 1), (1, '#d79f22', 1)], 0, 0, 1, 1)
    defs += rg(pre + 'gl', [(0, '#ffffff', .8), (1, '#ffffff', 0)])
    b = [R(0, 0, W, H, 'url(#%sparch)' % pre)]
    # stains and fibres
    for (cx, cy, rx, ry) in [(30, 24, 36, 18), (190, H - 20, 40, 20), (110, H - 10, 50, 14)]:
        b.append(E(cx, cy, rx, ry, '#b08a50', opacity=.18, stroke='none'))
    # chart: coastline, islands, dotted route, small wind roses
    b.append(P('M0 22 Q20 16 34 26 Q46 36 40 52 Q34 70 18 80 Q8 86 0 84 Z', '#cfae72', stroke='#7a5a2e', stroke_width=1.4))
    b.append(P('M215 14 Q196 22 190 40 Q186 58 200 68 Q210 74 215 72 Z', '#cfae72', stroke='#7a5a2e', stroke_width=1.4))
    b.append(P('M58 18 q10 -6 18 2 q4 8 -6 10 q-10 0 -12 -12 Z', '#cfae72', stroke='#7a5a2e', stroke_width=1.2))
    b.append(P('M170 %s q12 -6 22 2 q2 10 -10 11 q-12 -2 -12 -13 Z' % f(H - 22), '#cfae72', stroke='#7a5a2e', stroke_width=1.2))
    for k in range(5):
        b.append(P('M%s %s q4 -3 8 0 q4 3 8 0' % (60 + k * 24, 100 + (k % 2) * 10), 'none', stroke='#5a7a96', stroke_width=1.2, stroke_opacity=.7))
    for i in range(7):
        b.append(L(0, H - 30 + i * 5, 215, 8 + i * 12 + 30, '#7a5a2e', .6, stroke_opacity=.35))
    b.append(P('M30 %s Q70 %s 105 %s T196 %s' % (f(H - 28), f(H - 58), f(H - 40), f(H - 80)), 'none', stroke='#a8322a', stroke_width=1.6, stroke_dasharray='4 4'))
    b.append(P('M-10 %s L225 %s' % (f(H * .33), f(H * .25)), 'none', stroke='#7a5a2e', stroke_width=.7, stroke_opacity=.5))
    # chart wind rose small (corner)
    b.append(G(P('M0 -9 L2.4 -2.4 L9 0 L2.4 2.4 L0 9 L-2.4 2.4 L-9 0 L-2.4 -2.4 Z', '#a8322a', stroke='#5a3a1a', stroke_width=.8), C(0, 0, 11, 'none', stroke='#5a3a1a', stroke_width=.8), transform='translate(24 %s)' % f(H - 22)))
    # compass
    cx, cy, r = 92, H * .46, 54
    b.append(E(cx + 6, cy + r + 4, r + 4, 9, '#3a2410', opacity=.35, stroke='none'))
    b.append(C(cx + 4, cy + 6, r + 8, '#3a2410', opacity=.3, stroke='none'))
    b.append(C(cx, cy, r + 8, 'url(#%sbrass)' % pre, stroke=OUT, stroke_width=2))
    b.append(C(cx, cy, r + 3, 'none', stroke='#8a5f1c', stroke_width=1.2))
    for i in range(24):
        a = i * math.pi / 12
        b.append(C(cx + (r + 5.8) * math.cos(a), cy + (r + 5.8) * math.sin(a), .9, '#6b4510', stroke='none'))
    b.append(C(cx, cy, r + .5, '#6b4510', stroke='none'))
    b.append(rose(cx, cy, r - 2, pre))
    # glass highlight
    b.append(P('M%s %s A%s %s 0 0 1 %s %s' % (f(cx - r * .72), f(cy - r * .35), f(r * .8), f(r * .8), f(cx + r * .1), f(cy - r * .78)), 'none', stroke='#ffffff', stroke_width=3, stroke_opacity=.6, stroke_linecap='round'))
    b.append(P('M%s %s A%s %s 0 0 1 %s %s' % (f(cx - r * .8), f(cy - r * .2), f(r * .86), f(r * .86), f(cx - r * .5), f(cy - r * .66)), 'none', stroke='#ffffff', stroke_width=1.2, stroke_opacity=.7, stroke_linecap='round'))
    # ring at top
    b.append(C(cx, cy - r - 12, 6, 'none', stroke=OUT, stroke_width=5))
    b.append(C(cx, cy - r - 12, 6, 'none', stroke='#e0b04a', stroke_width=2.6))
    # Sofia's hand + yellow cardigan sleeve from the bottom right
    hx, hy = cx + 40, cy + 44
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(hx + 6), f(hy + 8), f(hx + 40), f(hy - 4), f(W + 4), f(H + 4), f(hx + 20), f(H + 4)), '#3a2410', opacity=.25, stroke='none', transform='translate(3 3)'))
    b.append(P('M%s %s L%s %s L%s %s L%s %s Q%s %s %s %s Z' % (f(hx + 4), f(hy + 14), f(hx + 34), f(hy - 2), f(W + 6), f(H - 40), f(W + 6), f(H + 6), f(hx + 40), f(H + 6), f(hx + 12), f(hy + 14)), 'url(#%sslv)' % pre, **sw(2)))
    b.append(P('M%s %s Q%s %s %s %s' % (f(hx + 22), f(hy + 14), f(hx + 40), f(hy + 30), f(hx + 52), f(H + 2)), 'none', stroke='#b07a12', stroke_width=1.3))
    b.append(P('M%s %s Q%s %s %s %s' % (f(hx + 38), f(hy + 4), f(hx + 52), f(hy + 18), f(hx + 70), f(H - 20)), 'none', stroke='#b07a12', stroke_width=1.3))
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
    return H, defs, ''.join(b), 'La bussola'


# ---------------------------------------------------------------- card 31
def scene31(H):
    pre = 'c31_'
    rnd = random.Random(31)
    hz = H * .5
    defs = lg(pre + 'sky', [(0, '#8aa6d8', 1), (.35, '#f3b7b0', 1), (.7, '#ffd69a', 1), (1, '#fff0b8', 1)])
    defs += lg(pre + 'sea', [(0, '#f9d79a', 1), (.2, '#78b4cc', 1), (1, '#2f78a8', 1)])
    defs += rg(pre + 'sun', [(0, '#fff6c0', 1), (.5, '#ffe08a', .5), (1, '#ffe08a', 0)])
    defs += lg(pre + 'hill', [(0, '#7da35e', 1), (1, '#4a7a4a', 1)])
    defs += hull_defs(pre)
    defs += hull_defs(pre + 'b')
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(C(122, hz - 2, 52, 'url(#%ssun)' % pre))
    b.append(C(122, hz, 16, '#fff3b0', stroke='none'))
    for (cx, cy, s, op) in [(26, 18, 1.1, .85), (176, 16, .9, .8), (100, 8, .7, .6)]:
        b.append(G(E(0, 0, 36, 7, '#ffe6d6'), E(14, -5, 22, 6, '#fff3ea'), E(-14, -4, 18, 5, '#ffd6cc'), opacity=op, transform='translate(%s %s) scale(%s)' % (cx, cy, s)))
    # coast right
    b.append(P('M150 %s Q170 %s 190 %s Q205 %s 215 %s L215 %s L150 %s Z' % (f(hz + 1), f(hz - 22), f(hz - 20), f(hz - 34), f(hz - 26), f(hz + 1), f(hz + 1)), '#8a80a8', stroke='none', opacity=.75))
    b.append(P('M170 %s Q190 %s 215 %s L215 %s L170 %s Z' % (f(hz + 1), f(hz - 16), f(hz - 8), f(hz + 1), f(hz + 1)), 'url(#%shill)' % pre, **sw(1.2)))
    b.append(R(196, hz - 26, 7, 18, '#e8d5b0', **sw(1)))
    b.append(P('M194.5 %s L199.5 %s L204.5 %s Z' % (f(hz - 26), f(hz - 33), f(hz - 26)), '#b9503a', **sw(1)))
    b.append(P('M150 %s Q190 %s 215 %s L215 %s L150 %s Z' % (f(hz + 1), f(hz + 5), f(hz + 3), f(hz + 7), f(hz + 7)), '#e8cf94', stroke='none'))
    # sun reflection
    for i in range(6):
        b.append(P('M%s %s q%s -1 %s 0' % (f(122 - 18 + i * 2), f(hz + 6 + i * 9), f(16 - i), f(32 - i * 3)), 'none', stroke='#fff3b0', stroke_width=2.2 - i * .2, stroke_opacity=.7, stroke_linecap='round'))
    b.append(ripples(rnd, 22, 2, 205, hz + 6, H - 4, '#ffffff', .4))
    # line of small galleys on the far sea
    for k, (gx, gy) in enumerate([(26, hz + 9), (74, hz + 8), (122, hz + 9), (168, hz + 10)]):
        b.append(galley_side(gx, gy, .26, pre + 'b', flag=(k % 2 == 0), oars=True, sail=True))
    # main galley
    gx, gy, gs = 100, hz + 52, .96
    b.append(galley_side(gx, gy, gs, pre, flag=False, oars=True, sail=False))
    # crew on deck: Nico and Sofia, drawn after hull (hull top at gy-22*gs, deck behind rail)
    dk = gy - 18 * gs
    b.append(nico(86, dk - 4, .52, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(112, dk - 4, .52, expr='happy', ra=(30, -34), la=(-22, 16)))
    # re-draw hull rail in front of the crew's legs
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(gx - 40 * gs), f(gy - 14 * gs), f(gx + 44 * gs), f(gy - 14 * gs), f(gx + 44 * gs), f(gy + 2 * gs), f(gx - 40 * gs), f(gy + 2 * gs)), 'url(#%shull)' % pre, opacity=1, stroke='none'))
    b.append(L(gx - 40 * gs, gy - 14 * gs, gx + 44 * gs, gy - 14 * gs, OUT, 1.8))
    for i in range(8):
        b.append(C(gx - 34 * gs + i * 10 * gs, gy - 6 * gs, 2, '#2a1a10', stroke='none'))
    b.append(L(gx - 40 * gs, gy - 9 * gs, gx + 44 * gs, gy - 9 * gs, '#e9c46a', 1.6))
    b.append(P('M%s %s q8 -3 16 1 M%s %s q-8 3 -16 1' % (f(gx + 58), f(gy + 3), f(gx - 56), f(gy + 4)), 'none', stroke='#ffffff', stroke_width=1.6, stroke_opacity=.8))
    # Leo above
    b.append(leo(100, 40, .46, wing='small'))
    # sparkles
    for (sx, sy) in [(60, 22), (160, 30), (140, 12)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'La galea dei liberati raggiunge la flotta'


CARDS = {
    '40': ('ENIGMA', 'LO SCHIERAMENTO', scene40),
    '52': ('RISPOSTA', 'GIUSTO!', scene52),
    '9': ('OGGETTO ROSSO', 'LA BUSSOLA', scene9),
    '31': ('COMBINAZIONE', 'IN SALVO!', scene31),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    out = {}
    for n, (typ, title, fn) in CARDS.items():
        H = float(Hs.get(n, 150))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n])
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        import re
        assert not re.search(r'<text[^>]*>[^<]*\d', art), n
        assert not re.search(r'>[^<]*\d[^<]*</text>', art), n
        out[n] = html
    json.dump(out, open(HERE + '/../ep9a_new.json', 'w'), ensure_ascii=False)
    print('written', {k: Hs.get(k, 150) for k in out})
