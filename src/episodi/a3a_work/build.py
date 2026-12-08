import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, leo, toni, becco
from common import card_front, svg, hid, tx

W = 215
TEXTS = json.load(open(HERE + '/../a3a_new_texts.json'))


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def rg(gid, stops):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('radialGradient', st, id=gid, cx=.5, cy=.5, r=.5)


def sw(s=1):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def cloud(cx, cy, s=1, op=.9, col='#ffffff'):
    return G(E(0, 0, 30, 6, col), E(10, -5, 18, 6, col), E(-10, -4, 14, 5, col), opacity=op, transform='translate(%s %s) scale(%s)' % (cx, cy, s))


def sparkle(x, y, s=1):
    return P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (f(x), f(y - 5 * s)), '#fff6c0', stroke='#e9b84a', stroke_width=.7)


def ripples(rnd, n, x0, x1, y0, y1, col='#ffffff', op=.45):
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); w = rnd.uniform(6, 14)
        out.append(P('M%s %s q%s -2 %s 0' % (f(x), f(y), f(w / 2), f(w)), 'none', stroke=col, stroke_width=1, stroke_opacity=op, stroke_linecap='round'))
    return ''.join(out)


def poly(pts, fill, **kw):
    return T('polygon', points=' '.join('%s,%s' % (f(round(x, 2)), f(round(y, 2))) for x, y in pts), fill=fill, **kw)


# ------------------------------------------------------------ church facade (the Redentore, simplified)
def church(x, yb, s, pre, scaffold=False, night=False, built=1.0):
    """front view centred at x, base yb; width ~ 110*s, height ~ 100*s"""
    stone = '#f3ead6' if not night else '#d8d4c8'
    shade = '#d8c9a6' if not night else '#aaa79c'
    b = []
    # dome and towers behind
    b.append(P('M-22 -58 Q-22 -88 0 -92 Q22 -88 22 -58 Z', '#7fae9c' if not night else '#6a8a84', **sw(1.4)))
    b.append(P('M-18 -72 Q0 -80 18 -72', 'none', stroke='#ffffff', stroke_width=1.2, stroke_opacity=.6))
    b.append(R(-8, -58, 16, 4, stone, **sw(1)))
    b.append(R(-2.5, -102, 5, 12, stone, **sw(1)))
    b.append(P('M-4 -102 L0 -112 L4 -102 Z', '#7fae9c', **sw(1)))
    for tx_ in (-46, 46):
        b.append(R(tx_ - 6, -80, 12, 36, stone, **sw(1.2)))
        b.append(P('M%s -80 L%s -98 L%s -80 Z' % (tx_ - 7.5, tx_, tx_ + 7.5), '#7fae9c', **sw(1.2)))
        b.append(P('M%s -70 a3 4 0 0 1 6 0 v8 h-6 z' % (tx_ - 3), '#3b2416', stroke='none'))
    # side wings
    b.append(P('M-62 0 L-62 -26 L-36 -42 L-36 0 Z', stone, **sw(1.4)))
    b.append(P('M62 0 L62 -26 L36 -42 L36 0 Z', stone, **sw(1.4)))
    # main block
    b.append(R(-36, -60, 72, 60, stone, **sw(1.6)))
    b.append(R(-36, -60, 72, 3, shade, stroke='none'))
    # big pediment
    b.append(P('M-40 -60 L0 -84 L40 -60 Z', stone, **sw(1.6)))
    b.append(P('M-30 -62 L0 -80 L30 -62', 'none', stroke=shade, stroke_width=1.2))
    b.append(C(0, -68, 4, '#3b2416' if night else shade, **sw(1)))
    # columns
    for cx_ in (-28, -14, 14, 28):
        b.append(R(cx_ - 3.5, -58, 7, 56, '#fffaf0' if not night else '#e6e2d6', **sw(1.1)))
        b.append(R(cx_ - 5, -60, 10, 3, shade, **sw(.9)))
        b.append(R(cx_ - 5, -4, 10, 4, shade, **sw(.9)))
    # door
    b.append(P('M-9 0 L-9 -26 Q0 -36 9 -26 L9 0 Z', '#6b4426', **sw(1.4)))
    b.append(L(0, -32, 0, 0, '#3b2416', 1))
    # steps
    for i in range(4):
        b.append(R(-50 - i * 5, -(4 - 1 - i) * 3 + 0, 100 + i * 10, 3, '#e6dcc3' if i % 2 == 0 else '#d9cdb0', **sw(.8)) if False else '')
    for i in range(4):
        b.append(R(-44 - i * 6, i * 3.2, 88 + i * 12, 3.2, '#e6dcc3' if i % 2 == 0 else '#d9cdb0', **sw(.8)))
    out = G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(yb), f(s)))
    return out


def scaffolding(x0, y0, x1, y1, pre, levels=3):
    b = []
    nx = 5
    for i in range(nx + 1):
        xx = x0 + (x1 - x0) * i / nx
        b.append(L(xx, y0, xx, y1, '#8a5a2b', 2.2))
        b.append(L(xx, y0, xx, y1, '#c99a5a', 1))
    for j in range(levels + 1):
        yy = y0 + (y1 - y0) * j / levels
        b.append(L(x0, yy, x1, yy, '#8a5a2b', 2.2))
        b.append(L(x0, yy, x1, yy, '#c99a5a', 1))
    for j in range(levels):
        for i in range(0, nx, 2):
            xa = x0 + (x1 - x0) * i / nx; xb = x0 + (x1 - x0) * (i + 1) / nx
            ya = y0 + (y1 - y0) * j / levels; yb_ = y0 + (y1 - y0) * (j + 1) / levels
            b.append(L(xa, yb_, xb, ya, '#8a5a2b', 1.2))
    return G(*b)


def boat_small(x, y, s=1, col='#7a4a26', gondola=False):
    b = [E(0, 2, 26, 3.5, '#0b2a4a', opacity=.3),
         P('M-26 -6 Q-14 4 0 4 Q14 4 26 -6 Q14 -2 0 -2 Q-14 -2 -26 -6 Z', col, **sw(1.3)),
         P('M-24 -5 Q0 -1 24 -5', 'none', stroke='#e9c46a', stroke_width=1)]
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


# ------------------------------------------------------------ card 60: IL CANTIERE
def scene60(H):
    pre = 'c60_'
    rnd = random.Random(60)
    defs = lg(pre + 'sky', [(0, '#8cc8e8', 1), (1, '#fdf1d0', 1)])
    defs += lg(pre + 'sea', [(0, '#6fb8d6', 1), (1, '#3b8fbe', 1)])
    defs += lg(pre + 'ground', [(0, '#e8d6a2', 1), (1, '#cdb27a', 1)])
    defs += rg(pre + 'sun', [(0, '#fff6c0', .9), (1, '#fff6c0', 0)])
    gy = H * .66
    b = [R(0, 0, W, gy, 'url(#%ssky)' % pre)]
    b.append(C(176, 24, 36, 'url(#%ssun)' % pre))
    b.append(cloud(40, 20, 1.1)); b.append(cloud(130, 12, .8, .8))
    # distant roofs on the far bank (left and right)
    for (hx, hw, hh, col) in [(0, 26, 14, '#e8d5b0'), (24, 20, 20, '#efe0bc'), (190, 28, 16, '#e8d5b0'), (168, 24, 12, '#efe0bc')]:
        b.append(R(hx, gy - hh - 3, hw, hh, col, **sw(.9)))
        b.append(P('M%s %s L%s %s L%s %s Z' % (hx - 1, gy - hh - 3, hx + hw / 2, gy - hh - 12, hx + hw + 1, gy - hh - 3), '#c8683f', **sw(.9)))
    # ground
    b.append(R(0, gy - 3, W, H - gy + 3, 'url(#%sground)' % pre))
    for i in range(9):
        b.append(P('M%s %s l10 0' % (rnd.randint(4, 200), rnd.randint(int(gy + 12), int(H - 4))), 'none', stroke='#b89a5e', stroke_width=1, stroke_opacity=.7))
    # church under construction: lower part built (to ~ half), upper part scaffolded
    cx_, cb = 112, gy + 2
    b.append(church(cx_, cb, .92, pre))
    # sheet of scaffolding hiding the upper part (semi) -> use wood frame over the upper half
    b.append(scaffolding(cx_ - 52, cb - 78, cx_ + 52, cb - 4, pre, 3))
    # wooden crane to the right
    b.append(P('M184 %s L184 %s L168 %s' % (f(cb), f(cb - 88), f(cb - 100)), 'none', stroke='#8a5a2b', stroke_width=4, stroke_linecap='round'))
    b.append(P('M184 %s L184 %s L204 %s' % (f(cb), f(cb - 88), f(cb - 100)), 'none', stroke='#8a5a2b', stroke_width=3, stroke_linecap='round'))
    b.append(L(168, cb - 100, 204, cb - 100, '#6b4426', 3))
    b.append(L(176, cb - 100, 176, cb - 70, '#3b2416', 1))
    b.append(R(171, cb - 70, 10, 9, '#d9cdb0', **sw(1)))
    b.append(L(184, cb - 8, 184, cb - 46, '#a87a4a', 2))
    # stack of bricks left
    for r_ in range(3):
        for c_ in range(4 - r_):
            b.append(R(6 + c_ * 11 + r_ * 5.5, cb + 12 - r_ * 6, 10, 5.6, '#c8683f', **sw(.8)))
    # trestle table with compass (hidden number 28) at left front
    tx0, ty0 = 30, cb + 26
    b.append(R(tx0 - 14, ty0, 40, 5, '#a87a4a', **sw(1.2)))
    b.append(L(tx0 - 10, ty0 + 5, tx0 - 14, ty0 + 20, '#6b4426', 2.2)); b.append(L(tx0 + 22, ty0 + 5, tx0 + 26, ty0 + 20, '#6b4426', 2.2))
    b.append(R(tx0 - 10, ty0 - 3, 30, 3, '#f1e2b8', **sw(.8)))
    b.append(hid(tx0 + 4, ty0 - 12, 28))
    # stone block right-front (hidden 34)
    bx, by = 156, cb + 22
    b.append(P('M%s %s l22 -6 l16 4 l0 16 l-22 6 l-16 -4 Z' % (bx - 6, by), '#e8e1d0', **sw(1.4)))
    b.append(P('M%s %s l22 -6 l16 4 l-22 6 Z' % (bx - 6, by), '#faf6ea', **sw(1.2)))
    b.append(P('M%s %s l16 4 l0 16 l-16 -4 Z' % (bx + 16, by + 6), '#c9bfa8', **sw(1.2)))
    b.append(hid(bx + 14, by + 4, 34))
    # Becco on the scaffold, Leo below
    b.append(becco(62, cb - 78 - 4, .3))
    b.append(leo(96, cb + 20, .34))
    # water strip at the very bottom
    b.append(R(0, H - 9, W, 9, 'url(#%ssea)' % pre))
    b.append(ripples(rnd, 6, 2, 205, H - 8, H - 2))
    return H, defs, ''.join(b), 'Il cantiere del Redentore'


# ------------------------------------------------------------ card 28: il compasso
def scene28(H):
    pre = 'c28_'
    defs = lg(pre + 'parch', [(0, '#f6e7bd', 1), (1, '#e0c78c', 1)])
    defs += lg(pre + 'brass', [(0, '#fbe7a0', 1), (.5, '#d8a73e', 1), (1, '#8a5f1c', 1)], 0, 0, 1, 1)
    defs += lg(pre + 'wood', [(0, '#b98a52', 1), (1, '#8a5f33', 1)])
    b = [R(0, 0, W, H, 'url(#%swood)' % pre)]
    for i in range(6):
        b.append(P('M0 %s Q60 %s 120 %s T215 %s' % (f(i * H / 6 + 6), f(i * H / 6 + 1), f(i * H / 6 + 8), f(i * H / 6 + 4)), 'none', stroke='#6b4426', stroke_width=1, stroke_opacity=.35))
    b.append(P('M24 12 L190 8 L196 %s L18 %s Z' % (f(H - 8), f(H - 6)), 'url(#%sparch)' % pre, **sw(1.6)))
    # architectural drawing lines (no digits)
    b.append(P('M40 %s L40 30 L110 14 L180 30 L180 %s' % (f(H - 20), f(H - 20)), 'none', stroke='#7a5a2e', stroke_width=1, stroke_opacity=.7))
    for k in range(5):
        xx = 52 + k * 26
        b.append(L(xx, H - 20, xx, 36, '#7a5a2e', .9, stroke_opacity=.6))
    b.append(P('M80 %s a30 30 0 0 1 60 0' % f(H - 20), 'none', stroke='#7a5a2e', stroke_width=1, stroke_opacity=.7))
    # compass (dividers) opened, pointing down-left/right
    cx_, top = 112, 14
    legsL = (cx_ - 34, H - 14); legsR = (cx_ + 30, H - 20)
    for (ex, ey) in (legsL, legsR):
        b.append(P('M%s %s L%s %s' % (cx_ + 3, top + 8, ex + 3, ey + 3), 'none', stroke='#3a2410', stroke_width=7, stroke_opacity=.25, stroke_linecap='round'))
        b.append(P('M%s %s L%s %s' % (cx_, top + 8, ex, ey), 'none', stroke=OUT, stroke_width=8, stroke_linecap='round'))
        b.append(P('M%s %s L%s %s' % (cx_, top + 8, ex, ey), 'none', stroke='url(#%sbrass)' % pre, stroke_width=5.4, stroke_linecap='round'))
        b.append(P('M%s %s L%s %s' % (cx_ - 1, top + 10, ex - 1, ey - 2), 'none', stroke='#fff6c0', stroke_width=1.2, stroke_opacity=.8, stroke_linecap='round'))
    b.append(P('M%s %s l-3 7 l6 0 Z' % (legsL[0], legsL[1] + 4), '#3b2416', stroke='none'))
    b.append(P('M%s %s l-3 7 l6 0 Z' % (legsR[0], legsR[1] + 4), '#3b2416', stroke='none'))
    b.append(C(cx_, top + 8, 7, 'url(#%sbrass)' % pre, **sw(1.8)))
    b.append(C(cx_ - 1.5, top + 6.5, 2, '#fff6c0', stroke='none'))
    b.append(R(cx_ - 3, top - 4, 6, 8, '#d8a73e', rx=2, **sw(1.5)))
    b.append(P('M%s %s a4 4 0 1 1 6 0' % (cx_ - 3, top - 4), 'none', stroke=OUT, stroke_width=2.4))
    # arc swept
    b.append(P('M%s %s Q%s %s %s %s' % (legsL[0] + 4, legsL[1] + 7, cx_, H + 6, legsR[0] - 2, legsR[1] + 8), 'none', stroke='#a8322a', stroke_width=1.4, stroke_dasharray='3 3'))
    # pencil
    b.append(P('M170 %s L196 %s' % (f(H - 22), f(H - 46)), 'none', stroke=OUT, stroke_width=6, stroke_linecap='round'))
    b.append(P('M170 %s L196 %s' % (f(H - 22), f(H - 46)), 'none', stroke='#e8b84a', stroke_width=3.6, stroke_linecap='round'))
    b.append(sparkle(40, 26)); b.append(sparkle(182, 18, .8))
    return H, defs, ''.join(b), 'Il compasso di Palladio'


# ------------------------------------------------------------ card 34: il blocco di pietra
def scene34(H):
    pre = 'c34_'
    rnd = random.Random(34)
    defs = lg(pre + 'bg', [(0, '#a8d4ea', 1), (1, '#f7ebcb', 1)])
    defs += lg(pre + 'ground', [(0, '#e8d6a2', 1), (1, '#cdb27a', 1)])
    gy = H * .62
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre), cloud(40, 18, .9), cloud(160, 26, .7, .8)]
    b.append(R(0, gy, W, H - gy, 'url(#%sground)' % pre))
    b.append(L(0, gy, W, gy, '#b89a5e', 1))
    b.append(E(108, gy + 24, 70, 8, '#3a2410', opacity=.25))
    # big block
    bx, by = 50, gy + 6
    b.append(P('M%s %s l16 -22 l78 0 l0 40 l-16 22 l-78 0 Z' % (bx, by - 18), '#ece6d4', **sw(1.6)))
    b.append(P('M%s %s l16 -22 l78 0 l-16 22 Z' % (bx, by - 18), '#fbf8ee', **sw(1.5)))
    b.append(P('M%s %s l78 0 l0 40 l-78 0 Z' % (bx, by - 18), '#d6cdb6', **sw(1.5)))
    b.append(P('M%s %s l16 -22 l0 40 l-16 22 Z' % (bx + 78, by - 18), '#b8ad94', stroke=OUT, stroke_width=1.5, stroke_linejoin='round', transform='translate(0 0)') if False else '')
    b.append(P('M%s %s l16 -22 l0 40 l-16 22 Z' % (bx + 78, by + 22 - 40), '#b8ad94', **sw(1.5)))
    for (px, py, w) in [(60, by - 4, 14), (100, by + 12, 18), (80, by - 12, 10)]:
        b.append(P('M%s %s q4 -2 %s 0' % (px, py, w), 'none', stroke='#a89b80', stroke_width=1, stroke_opacity=.7))
    # chisel and mallet
    b.append(P('M158 %s L186 %s' % (f(gy + 40), f(gy + 22)), 'none', stroke=OUT, stroke_width=7, stroke_linecap='round'))
    b.append(P('M158 %s L186 %s' % (f(gy + 40), f(gy + 22)), 'none', stroke='#a8aeb8', stroke_width=4.4, stroke_linecap='round'))
    b.append(P('M186 %s L204 %s' % (f(gy + 22), f(gy + 10)), 'none', stroke=OUT, stroke_width=8, stroke_linecap='round'))
    b.append(P('M186 %s L204 %s' % (f(gy + 22), f(gy + 10)), 'none', stroke='#8a5a2b', stroke_width=5, stroke_linecap='round'))
    b.append(R(176, gy + 8, 22, 12, '#8a5a2b', rx=3, transform='rotate(-30 187 %s)' % f(gy + 14), **sw(1.5)))
    # dust chips
    for i in range(9):
        b.append(C(rnd.randint(150, 205), gy + rnd.randint(30, 52), rnd.uniform(1, 2.2), '#f3ead6', **sw(.6)))
    b.append(sparkle(70, 20)); b.append(sparkle(150, 30, .8))
    return H, defs, ''.join(b), 'Un blocco di pietra bianca'


# ------------------------------------------------------------ card 62: la targa (combinazione)
def roman_plaque(x, y, w, h, pre, lines, show=True, fs=11):
    b = [R(x + 3, y + 3, w, h, '#3a2410', rx=6, opacity=.3, stroke='none'),
         R(x, y, w, h, '#f1ebdb', rx=6, **sw(2)),
         R(x + 4, y + 4, w - 8, h - 8, 'none', rx=4, stroke='#a89b80', stroke_width=1.2)]
    for (cx_, cy_) in [(x + 8, y + 8), (x + w - 8, y + 8), (x + 8, y + h - 8), (x + w - 8, y + h - 8)]:
        b.append(C(cx_, cy_, 2, '#8a8068', **sw(.8)))
    if show:
        for (s, yy, size) in lines:
            b.append(tx(s, x + w / 2, y + yy, size=size, fill='#4a3a22'))
    return G(*b)


def scene62(H):
    pre = 'c62_'
    rnd = random.Random(62)
    defs = lg(pre + 'bg', [(0, '#a8d4ea', 1), (1, '#f7ebcb', 1)])
    defs += lg(pre + 'ground', [(0, '#e8d6a2', 1), (1, '#cdb27a', 1)])
    gy = H * .66
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre), cloud(36, 16, .8), cloud(170, 22, .7, .8)]
    b.append(R(0, gy, W, H - gy, 'url(#%sground)' % pre))
    # block upright with plaque face (blank, scored lines), seen from the front
    bx, by, bw, bh = 62, gy - 52, 92, 66
    b.append(E(bx + bw / 2 + 6, gy + 8, 58, 7, '#3a2410', opacity=.25))
    b.append(R(bx, by, bw, bh, '#e9e3d1', rx=3, **sw(1.8)))
    b.append(R(bx, by, bw, 6, '#fbf8ee', rx=2, **sw(1.2)))
    # faint marks: letter-like scored strokes (no digits)
    for (yy, n) in [(by + 22, 10), (by + 44, 11)]:
        for i in range(n):
            xx = bx + 10 + i * 7
            b.append(P('M%s %s l0 9 M%s %s l4 0' % (xx, yy, xx, yy), 'none', stroke='#7a6a4a', stroke_width=1.3, stroke_linecap='round', stroke_opacity=.8))
    # Sofia drawing with compass
    b.append(sofia(32, gy + 4, .5, expr='happy', ra=(26, -34), la=(-22, 14), look=1))
    d = 'M%s %s L%s %s' % (50, gy - 26, 66, by + 26)
    b.append(P(d, 'none', stroke=OUT, stroke_width=6, stroke_linecap='round'))
    b.append(P(d, 'none', stroke='#d8a73e', stroke_width=3.4, stroke_linecap='round'))
    d2 = 'M%s %s L%s %s' % (50, gy - 26, 74, by + 30)
    b.append(P(d2, 'none', stroke=OUT, stroke_width=6, stroke_linecap='round'))
    b.append(P(d2, 'none', stroke='#d8a73e', stroke_width=3.4, stroke_linecap='round'))
    b.append(C(50, gy - 26, 4, '#8a5f1c', **sw(1.4)))
    # Nico with a mallet
    b.append(nico(182, gy + 4, .5, expr='happy', la=(-30, -18), ra=(26, 14), look=-1))
    b.append(becco(130, by - 12, .28))
    b.append(sparkle(70, by - 6)); b.append(sparkle(150, by + 4, .8)); b.append(sparkle(96, by + 14, .7))
    return H, defs, ''.join(b), 'Il compasso traccia le lettere sul blocco'


# ------------------------------------------------------------ card 70: la data in pietra (ENIGMA)
def scene70(H):
    pre = 'c70_'
    rnd = random.Random(70)
    defs = lg(pre + 'bg', [(0, '#c7e0ee', 1), (1, '#f7ebcb', 1)])
    defs += lg(pre + 'wall', [(0, '#d8cdb0', 1), (1, '#bfb293', 1)])
    b = [R(0, 0, W, H, 'url(#%swall)' % pre)]
    for r_ in range(int(H / 14) + 1):
        for c_ in range(8):
            off = 14 if r_ % 2 else 0
            b.append(R(c_ * 28 - off, r_ * 14, 28, 14, 'none', stroke='#a89b80', stroke_width=.8, stroke_opacity=.7))
    b.append(R(12, 10, 191, H - 20, '#f4eedc', rx=6, **sw(2.2)))
    b.append(R(17, 15, 181, H - 30, 'none', rx=4, stroke='#a89b80', stroke_width=1.2))
    for (cx_, cy_) in [(22, 20), (193, 20), (22, H - 20), (193, H - 20)]:
        b.append(C(cx_, cy_, 2.2, '#8a8068', **sw(.8)))
    mid = W / 2
    b.append(tx('IL VOTO DEL SENATO', mid, 36, size=11, fill='#6a4a2a'))
    b.append(tx('MDLXXVI', mid, 58, size=21, fill='#2a1a10', letter_spacing=2))
    b.append(L(40, 70, 175, 70, '#a89b80', 1.4))
    for xx in (60, 107.5, 155):
        b.append(P('M%s 70 l0 0' % xx, 'none'))
    b.append(sparkle(107, 72, .7))
    b.append(tx('LA CHIESA CONSACRATA', mid, 92, size=11, fill='#6a4a2a'))
    b.append(tx('MDXCII', mid, 114, size=21, fill='#2a1a10', letter_spacing=2))
    # little scrolls / ornaments
    b.append(P('M24 %s q8 -8 16 0 q-8 8 -16 0' % f(H / 2 + 2), 'none', stroke='#a89b80', stroke_width=1.3))
    b.append(P('M175 %s q8 -8 16 0 q-8 8 -16 0' % f(H / 2 + 2), 'none', stroke='#a89b80', stroke_width=1.3))
    return H, defs, ''.join(b), 'Una targa con due date in numeri romani'


# ------------------------------------------------------------ card 16: giusto, chiesa finita
def scene16(H):
    pre = 'c16_'
    rnd = random.Random(16)
    defs = lg(pre + 'sky', [(0, '#88c4e8', 1), (1, '#fdf1d0', 1)])
    defs += lg(pre + 'sea', [(0, '#6fb8d6', 1), (1, '#3b8fbe', 1)])
    defs += rg(pre + 'sun', [(0, '#fff6c0', .9), (1, '#fff6c0', 0)])
    gy = H * .72
    b = [R(0, 0, W, gy, 'url(#%ssky)' % pre), C(40, 24, 34, 'url(#%ssun)' % pre)]
    b.append(cloud(150, 18, 1)); b.append(cloud(60, 12, .7, .8))
    b.append(R(0, gy - 6, W, H - gy + 6, 'url(#%ssea)' % pre))
    b.append(ripples(rnd, 22, 2, 205, gy + 2, H - 2))
    # quay
    b.append(R(0, gy - 8, W, 8, '#e6dcc3', **sw(1.2)))
    for i in range(10):
        b.append(L(i * 22 + 6, gy - 8, i * 22 + 6, gy, '#b8ad94', .9))
    b.append(church(108, gy - 8, .8, pre))
    b.append(leo(30, gy - 20, .3)); b.append(nico(176, gy - 8 - 5, .27, expr='happy', ra=(26, -34)))
    b.append(sofia(196, gy - 8 - 5, .27, expr='happy', la=(-26, -30)))
    for (sx, sy) in [(20, 14), (180, 40), (60, 40)]:
        b.append(sparkle(sx, sy, .8))
    # reflection hint
    b.append(P('M80 %s h56 M70 %s h76' % (f(gy + 6), f(gy + 12)), 'none', stroke='#ffffff', stroke_width=1.4, stroke_opacity=.4))
    return H, defs, ''.join(b), 'La chiesa del Redentore finita'


# ------------------------------------------------------------ card 80: le lanterne (ENIGMA)
def lantern_boat(x, y, s, n, pre, rnd, colset):
    b = [boat_small(x, y, s)]
    # two poles with a garland
    pw = 26 * s
    ty = y - 22 * s
    b.append(L(x - pw, y - 4 * s, x - pw, ty, '#3b2416', 1.6))
    b.append(L(x + pw, y - 4 * s, x + pw, ty, '#3b2416', 1.6))
    b.append(P('M%s %s Q%s %s %s %s' % (f(x - pw), f(ty), f(x), f(ty + 6 * s), f(x + pw), f(ty)), 'none', stroke='#3b2416', stroke_width=1))
    for i in range(n):
        t = (i + 1) / (n + 1)
        lx = x - pw + 2 * pw * t
        ly = ty + 6 * s * (1 - (2 * t - 1) ** 2) * 1.0 + 0
        col = colset[i % len(colset)]
        b.append(L(lx, ly, lx, ly + 3, '#3b2416', .8))
        b.append(E(lx, ly + 7, 3.4, 4.6, '#ffe9a0', stroke=OUT, stroke_width=.9))
        b.append(E(lx, ly + 7, 2.3, 3.3, col, stroke='none', opacity=.9))
    return G(*b)


def scene80(H):
    pre = 'c80_'
    rnd = random.Random(80)
    defs = lg(pre + 'sky', [(0, '#1c2a5a', 1), (.6, '#3b4a86', 1), (1, '#6a6aa8', 1)])
    defs += lg(pre + 'sea', [(0, '#2c3f78', 1), (1, '#16244e', 1)])
    hz = H * .27
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    for i in range(14):
        b.append(C(rnd.randint(4, 210), rnd.randint(3, int(hz - 6)), rnd.uniform(.5, 1.1), '#fff6c0', stroke='none', opacity=.8))
    b.append(C(186, 18, 9, '#fff3c0', stroke='none'))
    b.append(C(189, 16, 8, '#2c3a70', stroke='none'))
    b.append(church(46, hz + 1, .42, pre, night=True))
    b.append(P('M0 %s Q60 %s 120 %s T215 %s' % (f(hz + 1), f(hz - 2), f(hz + 1), f(hz)), 'none', stroke='#8a86a8', stroke_width=.8))
    b.append(ripples(rnd, 24, 2, 210, hz + 6, H - 3, '#8ab0e0', .35))
    cols = ['#ff7a5a', '#ffd04a', '#7ad0ff']
    # back row: 3 boats with 5 lanterns
    for x in (48, 118, 188):
        b.append(lantern_boat(x, hz + 64, .95, 5, pre, rnd, cols))
    # front row: 4 boats with 3 lanterns
    for x in (28, 80, 132, 184):
        b.append(lantern_boat(x, hz + 118, 1.0, 3, pre, rnd, cols))
    return H, defs, ''.join(b), 'Le barche illuminate nella sera della vigilia'


# ------------------------------------------------------------ card 27: vittoria
def scene27(H):
    pre = 'c27_'
    rnd = random.Random(27)
    defs = lg(pre + 'sky', [(0, '#10183e', 1), (.7, '#2c2f6a', 1), (1, '#5a4a88', 1)])
    defs += lg(pre + 'sea', [(0, '#2a3a76', 1), (1, '#121c46', 1)])
    hz = H * .55
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    for i in range(16):
        b.append(C(rnd.randint(4, 210), rnd.randint(3, int(hz - 8)), rnd.uniform(.5, 1), '#fff6c0', stroke='none', opacity=.7))
    cols = ['#ffd04a', '#ff6a5a', '#7ad0ff', '#c07aff', '#7affb0']
    for (cx_, cy_, r_, col) in [(52, 34, 22, cols[0]), (120, 24, 28, cols[1]), (176, 42, 20, cols[2]), (90, 60, 14, cols[3]), (150, 70, 12, cols[4])]:
        for k in range(14):
            a = k * math.pi * 2 / 14
            b.append(L(cx_ + math.cos(a) * r_ * .25, cy_ + math.sin(a) * r_ * .25, cx_ + math.cos(a) * r_, cy_ + math.sin(a) * r_, col, 1.6, stroke_linecap='round', stroke_opacity=.9))
            b.append(C(cx_ + math.cos(a) * r_, cy_ + math.sin(a) * r_, 1.6, '#ffffff', stroke='none'))
    b.append(church(188, hz + 1, .5, pre, night=True))
    b.append(ripples(rnd, 22, 2, 210, hz + 6, H - 3, '#8ab0e0', .35))
    # boat with the crew
    bx, by = 96, hz + 44
    b.append(E(bx, by + 5, 70, 5, '#05081a', opacity=.4))
    b.append(P('M%s %s Q%s %s %s %s L%s %s Q%s %s %s %s Z' % (bx - 66, by - 8, bx - 40, by + 8, bx, by + 8, bx + 62, by - 8, bx + 30, by + 4, bx, by + 4, bx - 66, by - 8), '#2a2018', **sw(1.8)) if False else '')
    b.append(P('M-62 -12 Q-40 8 0 8 Q40 8 62 -12 L58 -12 Q40 0 0 0 Q-40 0 -58 -12 Z', '#2a2018', **sw(1.6), transform='translate(%s %s)' % (bx, by)))
    b.append(P('M-60 -9 Q0 4 60 -9', 'none', stroke='#e9c46a', stroke_width=1.4, transform='translate(%s %s)' % (bx, by)))
    b.append(toni(bx - 36, by - 14, .26, expr='happy', la=(-20, 10), ra=(20, -30)))
    b.append(sofia(bx - 10, by - 14, .26, expr='happy', la=(-24, 14), ra=(24, -34)))
    b.append(nico(bx + 18, by - 14, .26, expr='happy', la=(-24, -30), ra=(24, 14)))
    b.append(leo(bx + 46, by - 24, .26))
    b.append(becco(bx + 62, by - 34, .24))
    b.append(R(bx - 60, by - 12, 120, 6, '#2a2018', **sw(1.4)))
    b.append(L(bx - 60, by - 8, bx + 60, by - 8, '#e9c46a', 1))
    return H, defs, ''.join(b), 'Fuochi d\'artificio e barche illuminate'



# ------------------------------------------------------------ trap card art
def scene_trap(H, seed=17, night=False):
    pre = 'c%d_' % seed
    rnd = random.Random(seed)
    defs = lg(pre + 'bg', [(0, '#1c2a5a', 1), (1, '#4a4a8a', 1)] if night else [(0, '#a8d4ea', 1), (1, '#f7ebcb', 1)])
    gy = H * .72
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    if night:
        for i in range(12):
            b.append(C(rnd.randint(4, 210), rnd.randint(3, int(gy - 8)), rnd.uniform(.5, 1), '#fff6c0', stroke='none', opacity=.8))
        b.append(R(0, gy, W, H - gy, '#16244e'))
        b.append(ripples(rnd, 10, 2, 210, gy + 3, H - 3, '#8ab0e0', .4))
    else:
        b.append(cloud(40, 16, .8)); b.append(cloud(170, 22, .7, .8))
        b.append(R(0, gy, W, H - gy, '#e0c88e'))
        b.append(L(0, gy, W, gy, '#b89a5e', 1))
    b.append(E(80, gy + 4, 36, 5, '#000000', opacity=.25))
    b.append(leo(80, gy - 22, .5, mouth='open', la=(-34, 10), ra=(34, 10)) if False else leo(80, gy - 22, .5))
    b.append(becco(150, gy - 30, .5, wings='down'))
    for (qx, qy, sz) in [(50, 20, 22), (110, 14, 18), (172, 26, 16)]:
        b.append(tx('?', qx, qy + sz * .6, size=sz, fill='#a8322a' if not night else '#ffd04a'))
    return H, defs, ''.join(b), 'Leo scuote la testa, Becco se la ride'

CARDS = {
    '60': ('LUOGO', 'IL CANTIERE DEL REDENTORE', scene60),
    '28': ('OGGETTO ROSSO', 'IL COMPASSO', scene28),
    '34': ('OGGETTO BLU', 'IL BLOCCO DI PIETRA', scene34),
    '62': ('COMBINAZIONE', 'LA TARGA', scene62),
    '70': ('ENIGMA', 'LA DATA IN PIETRA', scene70),
    '16': ('RISPOSTA', 'GIUSTO!', scene16),
    '80': ('ENIGMA', 'LE LANTERNE', scene80),
    '27': ('RISPOSTA', 'VITTORIA!', scene27),
    '17': ('SBAGLIATO', 'SBAGLIATO!', lambda H: scene_trap(H, 17, False)),
    '26': ('SBAGLIATO', 'SBAGLIATO!', lambda H: scene_trap(H, 26, True)),
    '35': ('SBAGLIATO', 'SBAGLIATO!', lambda H: scene_trap(H, 35, True)),
}
STRIPS = {'17': 'Risposta a: LA DATA IN PIETRA', '26': 'Risposta a: LE LANTERNE', '35': 'Risposta a: LE LANTERNE', '62': 'Combinazione: COMPASSO + BLOCCO', '16': 'Risposta a: LA DATA IN PIETRA', '27': 'Risposta a: LE LANTERNE'}
HS = {'17': 105, '26': 105, '35': 105, '60': 165, '28': 85, '34': 105, '62': 120, '70': 130, '16': 135, '80': 175, '27': 115}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    out = {}
    for n, (typ, title, fn) in CARDS.items():
        H = float(Hs.get(n, HS[n]))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=STRIPS.get(n))
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        txts = re.findall(r'<text[^>]*>([^<]*)</text>', art)
        digs = [t for t in txts if re.search(r'\d', t)]
        hids = {'60': ['28', '34']}.get(n, [])
        assert sorted(digs) == sorted(hids), (n, digs)
        out[n] = html
    json.dump(out, open(HERE + '/../a3a_new.json', 'w'), ensure_ascii=False)
    print('written', {k: Hs.get(k, HS[k]) for k in out})
