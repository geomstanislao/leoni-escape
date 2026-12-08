import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, leo, becco
from common import card_front, svg, hid

W = 215
TEXTS = json.load(open(HERE + '/../ep7a_new_texts.json'))
N_OARS = 21


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def sw(s=1):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def ripples(rnd, n, x0, x1, y0, y1, col='#ffffff', op=.5):
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); w = rnd.uniform(7, 15)
        out.append(P('M%s %s q%s -2 %s 0' % (f(x), f(y), f(w / 2), f(w)), 'none', stroke=col, stroke_width=1, stroke_opacity=op, stroke_linecap='round'))
    return ''.join(out)


def cloudg(cx, cy, s, op=.9):
    return G(E(0, 0, 34, 7, '#ffffff'), E(13, -5, 20, 6, '#ffffff'), E(-13, -4, 17, 5, '#ffffff'), opacity=op, transform='translate(%s %s) scale(%s)' % (cx, cy, s))


def sky_sea(pre, H, hz, rnd, warm=False):
    d = lg(pre + 'sky', [(0, '#8cc4ea', 1), (1, '#e9f4fb', 1)] if not warm else [(0, '#7f8fc8', 1), (.5, '#f0b7b0', 1), (1, '#ffe2a8', 1)])
    d += lg(pre + 'sea', [(0, '#7bbad6', 1), (1, '#2f78a8', 1)])
    d += lg(pre + 'hull', [(0, '#f1cf6a', 1), (1, '#c8932f', 1)])
    d += lg(pre + 'wood', [(0, '#7a4e2c', 1), (1, '#4a2e18', 1)])
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    for (cx, cy, s) in [(32, 16, 1), (150, 12, .8), (196, 30, .7)]:
        b.append(cloudg(cx, cy, s))
    return d, b


def skyline(hz, x0=0, x1=W, tower=True, seed=3):
    rnd = random.Random(seed)
    b = []
    x = x0
    cols = ['#f0dcc0', '#e8c7b0', '#f4e6c8', '#e9b8a0', '#f1d9a8']
    while x < x1:
        w = rnd.choice([14, 18, 22]); h = rnd.choice([14, 18, 22])
        b.append(R(x, hz - h, w, h + 1, rnd.choice(cols), **sw(.8)))
        b.append(P('M%s %s L%s %s L%s %s Z' % (f(x - 1), f(hz - h), f(x + w / 2), f(hz - h - 5), f(x + w + 1), f(hz - h)), '#c8683f', **sw(.8)))
        for wx in range(int(x + 3), int(x + w - 3), 6):
            b.append(R(wx, hz - h + 4, 2.4, 4, '#6b4a3a', stroke='none'))
        x += w
    if tower:
        tx = 170
        b.append(R(tx, hz - 58, 12, 59, '#b9503a', **sw(1)))
        b.append(R(tx - 1, hz - 62, 14, 5, '#e8d5b0', **sw(.8)))
        b.append(P('M%s %s L%s %s L%s %s Z' % (f(tx), f(hz - 62), f(tx + 6), f(hz - 76), f(tx + 12), f(hz - 62)), '#4f9a7a', **sw(1)))
        b.append(R(tx + 4, hz - 52, 4, 8, '#3b2416', stroke='none'))
    return ''.join(b)


# ------------------------------------------------------------- Bucintoro (side, faces right). local width ~200
def bucintoro(x, y, s=1, noars=N_OARS, pre='b', canopy=True, oar_dy=0):
    b = [E(100, 4, 108, 5, '#0b2a4a', opacity=.28, stroke='none')]
    oars = []
    if noars:
        step = 168.0 / (noars - 1)
        for i in range(noars):
            ox = 14 + i * step
            oars.append(G(
                L(ox, -9, ox - 9, 12 + oar_dy, '#5a3a1e', 1.7),
                P('M%s %s l5 3 l-2.4 3 l-5 -3 Z' % (f(ox - 8.4), f(10 + oar_dy)), '#c9a064', stroke=OUT, stroke_width=.6),
                id='oar'))
    b.extend(oars)
    # hull
    b.append(P('M0 -22 Q4 -30 12 -34 L22 -34 L26 -18 L186 -18 Q196 -22 204 -34 L208 -30 Q204 -6 186 2 L18 2 Q2 -4 0 -22 Z', 'url(#%shull)' % pre, **sw(1.6)))
    b.append(P('M6 -13 L196 -13', 'none', stroke='#b3342a', stroke_width=3))
    for i in range(11):
        cx = 22 + i * 15.8
        b.append(P('M%s -13 q5 7 10 0' % f(cx), '#c8332a', stroke=OUT, stroke_width=.6))
    b.append(P('M10 -30 Q16 -40 22 -34', 'none', stroke='#e9c46a', stroke_width=1.5))
    b.append(C(200, -33, 4, '#f4c64e', **sw(.8)))
    if canopy:
        for px in (56, 84, 112, 140):
            b.append(R(px - 2, -52, 4, 34, '#fff4d8', **sw(.8)))
        b.append(R(54, -52, 90, 4, '#c8332a', **sw(.8)))
        b.append(P('M48 -52 L100 -74 L150 -52 Z', '#c8332a', **sw(1.2)))
        b.append(C(100, -77, 3, '#f4c64e', **sw(.7)))
        b.append(P('M58 -48 L58 -22 M86 -48 L86 -22 M114 -48 L114 -22 M142 -48 L142 -22', 'none', stroke='#d8c79c', stroke_width=.8))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


# ------------------------------------------------------------- doge (front)
def doge(x, y, s=1, expr='smile', ring=False, hand_up=False):
    b = []
    b.append(P('M-20 36 L-16 -8 Q0 -16 16 -8 L20 36 Z', '#f4c64e'))
    b.append(P('M-16 -8 Q0 -16 16 -8 L12 4 Q0 -2 -12 4 Z', '#fff6e0'))
    b.append(P('M-20 36 L-20 -6 Q-26 10 -22 36 Z M20 36 L20 -6 Q26 10 22 36 Z', '#c8332a'))
    b.append(P('M0 -4 L0 36', 'none', stroke='#d99a2b', stroke_width=1.5))
    if hand_up:
        b.append(P('M16 -6 L30 -30', 'none', stroke=OUT, stroke_width=11) + P('M16 -6 L30 -30', 'none', stroke='#f4c64e', stroke_width=7) + C(30, -31, 5.5, SK))
    else:
        b.append(P('M16 -4 L26 14', 'none', stroke=OUT, stroke_width=11) + P('M16 -4 L26 14', 'none', stroke='#f4c64e', stroke_width=7) + C(26, 15, 5.5, SK))
    b.append(P('M-16 -4 L-26 14', 'none', stroke=OUT, stroke_width=11) + P('M-16 -4 L-26 14', 'none', stroke='#f4c64e', stroke_width=7) + C(-26, 15, 5.5, SK))
    b.append(C(0, -22, 14, SK))
    b.append(P('M-13 -18 Q0 12 13 -18 Q8 -8 0 -6 Q-8 -8 -13 -18 Z', '#ffffff', stroke=OUT, stroke_width=1.5))
    b.append(P('M-15 -26 Q-16 -42 0 -44 Q16 -42 15 -26 Q0 -32 -15 -26 Z', '#c8332a'))
    b.append(P('M0 -44 Q14 -58 20 -44 Q12 -42 6 -40 Z', '#c8332a'))
    b.append(P('M-15 -28 Q0 -34 15 -28', 'none', stroke='#f4c64e', stroke_width=2.4))
    if expr == 'worry':
        b.append(E(-5, -24, 1.8, 2.4, '#2a1a10', stroke='none') + E(5, -24, 1.8, 2.4, '#2a1a10', stroke='none'))
        b.append(P('M-3 -13 q3 -2 6 0', 'none', stroke='#2a1a10', stroke_width=1.2))
    else:
        b.append(P('M-7 -23 q2 -3 4 0 M3 -23 q2 -3 4 0', 'none', stroke='#2a1a10', stroke_width=1.5))
        b.append(P('M-3 -15 q3 3 6 0', 'none', stroke='#2a1a10', stroke_width=1.3))
    g = [G(*b)]
    if ring:
        g.append(ring_el(-26 if not hand_up else 30, 15 if not hand_up else -36, 4))
    return INK(*g, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def ring_el(cx, cy, r):
    return G(C(cx, cy, r, 'none', stroke='#8a5a10', stroke_width=r * .75 + 1.2), C(cx, cy, r, 'none', stroke='#ffd84a', stroke_width=r * .75),
             P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (f(cx + r + 3), f(cy - r - 8)), '#fff6c0', stroke='#e9b84a', stroke_width=.6))


# ------------------------------------------------------------- arsenalotto (rower)
def rower(x, y, s=1, oar=True, wave=False):
    b = []
    b.append(P('M-9 40 L-9 18 M9 40 L9 18', 'none', stroke='#3f5f8f', stroke_width=11))
    b.append(P('M-9 42 l-6 6 M9 42 l6 6', 'none', stroke='#3b2416', stroke_width=7))
    b.append(P('M-14 22 L-12 -14 Q0 -22 12 -14 L14 22 Z', '#f3ead6'))
    b.append(P('M-12 8 L12 8', 'none', stroke='#c8332a', stroke_width=3))
    if oar:
        b.append(P('M24 54 L24 -52', 'none', stroke='#3b2416', stroke_width=6) + P('M24 54 L24 -52', 'none', stroke='#a87a4a', stroke_width=3))
        b.append(P('M20 -52 L28 -52 L27 -66 L21 -66 Z', '#c9a064', stroke=OUT, stroke_width=1.2))
        b.append(P('M12 -8 L22 -4', 'none', stroke=OUT, stroke_width=10) + P('M12 -8 L22 -4', 'none', stroke='#f3ead6', stroke_width=6) + C(24, -4, 5, SK))
    else:
        b.append(P('M12 -8 L24 8', 'none', stroke=OUT, stroke_width=10) + P('M12 -8 L24 8', 'none', stroke='#f3ead6', stroke_width=6) + C(24, 9, 5, SK))
    if wave:
        b.append(P('M-12 -8 L-26 -26', 'none', stroke=OUT, stroke_width=10) + P('M-12 -8 L-26 -26', 'none', stroke='#f3ead6', stroke_width=6) + C(-27, -28, 5, SK))
    else:
        b.append(P('M-12 -8 L-22 10', 'none', stroke=OUT, stroke_width=10) + P('M-12 -8 L-22 10', 'none', stroke='#f3ead6', stroke_width=6) + C(-22, 11, 5, SK))
    b.append(C(0, -24, 13, SK))
    b.append(P('M-13 -26 Q0 -44 13 -26 Q0 -32 -13 -26 Z', '#c8332a'))
    b.append(P('M-9 -16 Q0 -12 9 -16 L8 -13 Q0 -8 -8 -13 Z', '#6b4426', stroke='none'))
    b.append(E(-4.5, -24, 1.7, 2.4, '#2a1a10', stroke='none') + E(4.5, -24, 1.7, 2.4, '#2a1a10', stroke='none'))
    b.append(P('M-4 -17 q4 4 8 0', 'none', stroke='#2a1a10', stroke_width=1.3))
    return INK(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


# ------------------------------------------------------------- small boats
def sandolo(x, y, s=1, net=True, oar_lock=True, pre='s'):
    b = [E(0, 5, 40, 3.6, '#0b2a4a', opacity=.25, stroke='none')]
    b.append(P('M-38 -8 L38 -8 Q42 -10 46 -16 Q42 2 30 4 L-30 4 Q-42 2 -46 -16 Q-42 -10 -38 -8 Z', 'url(#%swood)' % pre, **sw(1.4)))
    b.append(P('M-36 -4 L36 -4', 'none', stroke='#d9b36a', stroke_width=1.4))
    b.append(P('M-12 -8 L-12 -14 M12 -8 L12 -14', 'none', stroke=OUT, stroke_width=3))
    if oar_lock:
        b.append(P('M-12 -14 q-3 -3 0 -5 M12 -14 q3 -3 0 -5', 'none', stroke='#3b2416', stroke_width=1.6))
    if net:
        b.append(P('M-26 -8 L-8 -22', 'none', stroke='#8a6a3a', stroke_width=2.6))
        b.append(P('M-8 -22 q10 -8 14 4 q-6 10 -14 -4 Z', '#e9ddb8', stroke=OUT, stroke_width=1.2, fill_opacity=.6))
        b.append(P('M-4 -24 l6 10 M0 -26 l7 8 M-6 -18 l10 -2', 'none', stroke='#8a6a3a', stroke_width=.6))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def pole(x, ytop, ybot, h=0):
    b = [R(x - 3.5, ytop, 7, ybot - ytop, '#f6efe0', **sw(1))]
    for k in range(4):
        yy = ytop + 6 + k * 12
        b.append(P('M%s %s l7 4 l0 4 l-7 -4 Z' % (f(x - 3.5), f(yy)), '#2d5fa8', stroke='none'))
    b.append(P('M%s %s q3.5 -5 7 0 Z' % (f(x - 3.5), f(ytop)), '#d9b25a', **sw(.8)))
    return ''.join(b)


# ------------------------------------------------------------- San Marco facade
def horse(x, y, s=1):
    b = [P('M-6 0 Q-6 -5 0 -5 Q6 -5 7 -1 Q8 4 6 5 L4 5 L3 1 L-3 1 L-4 5 L-6 5 Z', '#e9b73c', stroke=OUT, stroke_width=.8),
         P('M5 -3 Q8 -8 9 -11 L13 -10 L12 -7 Q9 -6 8 0 Z', '#e9b73c', stroke=OUT, stroke_width=.8),
         P('M-6 -1 q-3 1 -4 4', 'none', stroke=OUT, stroke_width=.8),
         P('M-3 5 L-3 9 M3 5 L5 8', 'none', stroke=OUT, stroke_width=1)]
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def dome(cx, base, r, h):
    b = [P('M%s %s Q%s %s %s %s Q%s %s %s %s Z' % (f(cx - r), f(base), f(cx - r * 1.25), f(base - h * .75), f(cx), f(base - h), f(cx + r * 1.25), f(base - h * .75), f(cx + r), f(base)), '#a9c4c8', **sw(1))]
    b.append(P('M%s %s Q%s %s %s %s' % (f(cx - r * .5), f(base), f(cx - r * .55), f(base - h * .6), f(cx - r * .1), f(base - h * .95)), 'none', stroke='#d6e6e6', stroke_width=1))
    b.append(R(cx - r * .9, base - 2, r * 1.8, 3, '#e8d5b0', **sw(.7)))
    b.append(P('M%s %s L%s %s M%s %s L%s %s' % (f(cx), f(base - h), f(cx), f(base - h - 7), f(cx - 2.5), f(base - h - 4.5), f(cx + 2.5), f(base - h - 4.5)), 'none', stroke='#e9b73c', stroke_width=1.5))
    return G(*b)


def facade(base, pre, n_dome=5, n_horse=4, scale_h=1.0):
    """base = ground y; draws facade 5 portals; returns elements"""
    b = []
    ub = base - 48  # top of lower register
    # domes behind (centre bigger)
    for i, (cx, bs) in enumerate([(25, ub - 43), (66, ub - 45), (107.5, ub - 49), (149, ub - 45), (190, ub - 43)]):
        r, h = (17, 28) if i == 2 else (14, 23)
        if i in (0, 4): r, h = 13, 21
        b.append(dome(cx, bs, r, h))
    # upper register
    b.append(R(8, ub - 34, 199, 36, '#f1e6cf', **sw(1.3)))
    # gables
    for (cx, w, hh) in [(25, 26, 12), (66, 30, 14), (107.5, 50, 18), (149, 30, 14), (190, 26, 12)]:
        b.append(P('M%s %s Q%s %s %s %s Q%s %s %s %s Z' % (f(cx - w / 2), f(ub - 34), f(cx - w / 2), f(ub - 34 - hh * .7), f(cx), f(ub - 34 - hh), f(cx + w / 2), f(ub - 34 - hh * .7), f(cx + w / 2), f(ub - 34)), '#f6ecd6', **sw(1)))
        b.append(P('M%s %s Q%s %s %s %s Q%s %s %s %s Z' % (f(cx - w / 2 + 4), f(ub - 34), f(cx - w / 2 + 4), f(ub - 34 - hh * .5), f(cx), f(ub - 34 - hh * .75), f(cx + w / 2 - 4), f(ub - 34 - hh * .5), f(cx + w / 2 - 4), f(ub - 34)), '#e3b44a', stroke='none', opacity=.9))
    # upper arches (windows)
    for cx in (25, 66, 149, 190):
        b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (f(cx - 6), f(ub - 2), f(cx - 6), f(ub - 20), f(cx), f(ub - 30), f(cx + 6), f(ub - 20), f(cx + 6), f(ub - 2)), '#3f6a9a', **sw(.9)))
    # central arch & balcony with horses
    b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (f(85), f(ub - 2), f(85), f(ub - 22), f(107.5), f(ub - 36), f(130), f(ub - 22), f(130), f(ub - 2)), '#3f6a9a', **sw(1)))
    b.append(R(82, ub - 4, 51, 4, '#d9c9a6', **sw(.9)))
    xs = [93, 103, 112, 122][:n_horse]
    xs = [107.5 + (i - (n_horse - 1) / 2.0) * 13 for i in range(n_horse)]
    for hx in xs:
        b.append(horse(hx, ub - 8, .7))
    # lower register
    b.append(R(4, ub, 207, 48, '#f6ecd6', **sw(1.4)))
    # portals
    for (cx, w, hh) in [(24, 28, 30), (66, 30, 32), (107.5, 40, 40), (149, 30, 32), (191, 28, 30)]:
        b.append(P('M%s %s L%s %s Q%s %s %s %s Q%s %s %s %s L%s %s Z' % (f(cx - w / 2), f(base), f(cx - w / 2), f(base - hh + 10), f(cx - w / 2), f(base - hh), f(cx), f(base - hh - 4), f(cx + w / 2), f(base - hh), f(cx + w / 2), f(base - hh + 10), f(cx + w / 2), f(base)), '#d9a43a', **sw(1)))
        b.append(P('M%s %s L%s %s Q%s %s %s %s Q%s %s %s %s L%s %s Z' % (f(cx - w / 2 + 4), f(base), f(cx - w / 2 + 4), f(base - hh + 11), f(cx - w / 2 + 4), f(base - hh + 4), f(cx), f(base - hh), f(cx + w / 2 - 4), f(base - hh + 4), f(cx + w / 2 - 4), f(base - hh + 11), f(cx + w / 2 - 4), f(base)), '#5b3a22', **sw(.8)))
    for px in (45, 87, 128, 170):
        b.append(R(px - 1.6, ub + 4, 3.2, 44, '#fff4d8', **sw(.7)))
    b.append(R(2, base - 2, 211, 4, '#cdbf9f', **sw(1)))
    return ''.join(b)


def quay(y, H, pre):
    return (R(0, y, W, H - y, '#d8c8a2', **sw(1)) + P('M0 %s L%s %s' % (f(y + 9), W, f(y + 9)), 'none', stroke='#b4a27a', stroke_width=1)
            + ''.join(L(x, y + 9, x - 4, H, '#b4a27a', .8) for x in range(10, W, 26)))


def spark(sx, sy, r=1):
    return P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7)


def scene1000(H):
    pre = 'v1_'; rnd = random.Random(1000); hz = 62
    d, b = sky_sea(pre, H, hz, rnd)
    b.append(skyline(hz))
    b.append(ripples(rnd, 24, 2, 210, hz + 5, H - 30))
    b.append(bucintoro(2, hz + 36, .98, noars=0, pre=pre))
    # glint in the water
    b.append(E(158, hz + 58, 16, 4, '#ffffff', opacity=.35, stroke='none'))
    b.append(P('M150 %s q8 -3 16 0 M146 %s q12 -3 24 0' % (f(hz + 58), f(hz + 63)), 'none', stroke='#ffffff', stroke_width=1.2, stroke_opacity=.7))
    b.append(spark(158, hz + 56))
    b.append(quay(H - 34, H, pre))
    b.append(nico(40, H - 34 - 24 + 4, .42, expr='worry', ra=(26, -4), la=(-22, 14)))
    b.append(sofia(70, H - 34 - 24 + 4, .42, expr='worry', la=(-22, 14), ra=(20, -10)))
    b.append(leo(104, H - 52, .36, wing='small'))
    b.append(pole(190, H - 70, H - 20))
    b.append(becco(190, H - 100, .34, wings='down', legs_on=False))
    return H, d, ''.join(b), 'Il molo e il Bucintoro, con un luccichio nell\'acqua'


def scene16(H):
    pre = 'v16_'; rnd = random.Random(16); hz = 58
    d, b = sky_sea(pre, H, hz, rnd)
    b.append(skyline(hz, tower=True))
    b.append(ripples(rnd, 16, 2, 210, hz + 5, H - 28))
    b.append(bucintoro(6, hz + 30, .6, noars=0, pre=pre))
    b.append(quay(H - 26, H, pre))
    b.append(rower(112, H - 26 - 46 * .98 + 4, .98, oar=True, wave=False))
    b.append(sofia(34, H - 26 - 30 + 4, .5, expr='smile'))
    b.append(leo(176, H - 54, .38, wing='small'))
    return H, d, ''.join(b), 'Un rematore del Bucintoro sul molo'


def scene18(H):
    pre = 'v18_'; rnd = random.Random(18); hz = 56
    d, b = sky_sea(pre, H, hz, rnd)
    b.append(skyline(hz, tower=False))
    b.append(ripples(rnd, 26, 2, 210, hz + 5, H - 4))
    b.append(bucintoro(3, hz + 52, 1.0, noars=N_OARS, pre=pre))
    for ox in range(0, 4):
        pass
    b.append(leo(26, 24, .3, wing='small'))
    return H, d, ''.join(b), 'Il Bucintoro visto di lato con i remi di un lato'


def scene42(H):
    pre = 'v42_'; rnd = random.Random(42); hz = 52
    d, b = sky_sea(pre, H, hz, rnd)
    b.append(skyline(hz))
    b.append(ripples(rnd, 18, 2, 210, hz + 5, H - 30))
    b.append(bucintoro(4, hz + 30, .98, noars=N_OARS, pre=pre))
    b.append(quay(H - 32, H, pre))
    b.append(rower(40, H - 32 - 46 * .66 + 4, .66, oar=False, wave=True))
    b.append(nico(86, H - 32 - 24 + 4, .42, expr='happy'))
    b.append(sofia(114, H - 32 - 24 + 4, .42, expr='happy'))
    b.append(pole(190, H - 62, H - 24))
    b.append(sandolo(172, H - 28, .5, net=True, pre=pre))
    return H, d, ''.join(b), 'Il Bucintoro pronto e un sandolo ormeggiato'


def scene33(H):
    pre = 'v33_'; rnd = random.Random(33); hz = 50
    d, b = sky_sea(pre, H, hz, rnd)
    b.append(skyline(hz, tower=False))
    b.append(ripples(rnd, 22, 2, 210, hz + 5, H - 6))
    b.append(pole(30, 52, H - 16))
    b.append(P('M33 %s Q60 %s 78 %s' % (f(H - 52), f(H - 40), f(H - 62)), 'none', stroke='#8a6a3a', stroke_width=1.6))
    b.append(sandolo(118, H - 38, 1.45, net=True, pre=pre))
    b.append(leo(186, 34, .3, wing='small'))
    return H, d, ''.join(b), 'Un sandolo senza remi con un retino'


def scene40(H):
    pre = 'v40_'; rnd = random.Random(40); hz = 52
    d, b = sky_sea(pre, H, hz, rnd, warm=False)
    d += T('radialGradient', T('stop', offset='0%', stop_color='#fff3a0', stop_opacity=.95) + T('stop', offset='100%', stop_color='#fff3a0', stop_opacity=0), id=pre + 'gl', cx=.5, cy=.5, r=.5)
    b.append(skyline(hz, tower=False))
    b.append(ripples(rnd, 24, 2, 210, hz + 5, H - 4))
    b.append(bucintoro(-30, hz + 40, .85, noars=0, pre=pre))
    b.append(sandolo(92, H - 28, 1.2, net=False, oar_lock=False, pre=pre))
    by = H - 28 - 9
    b.append(nico(62, by - 24 + 2, .42, expr='happy', ra=(30, 6), la=(-20, 12)))
    b.append(sofia(112, by - 24 + 2, .42, expr='happy', ra=(26, 0), la=(-20, 12)))
    # magic oar (orange, glowing) from Nico into the water
    b.append(C(74, by - 6, 15, 'url(#%sgl)' % pre))
    b.append(P('M74 %s L56 %s' % (f(by - 8), f(H - 6)), 'none', stroke=OUT, stroke_width=5) + P('M74 %s L56 %s' % (f(by - 8), f(H - 6)), 'none', stroke='#f08a24', stroke_width=3))
    b.append(P('M52 %s l6 -1 l2 6 l-6 1 Z' % f(H - 8), '#f08a24', **sw(.9)))
    # net with ring
    b.append(P('M128 %s L160 %s' % (f(by - 4), f(H - 34)), 'none', stroke='#8a6a3a', stroke_width=2.4))
    b.append(C(160, H - 40, 17, 'url(#%sgl)' % pre))
    b.append(P('M150 %s q12 -6 20 0 q-4 14 -10 12 q-8 0 -10 -12 Z' % f(H - 38), '#e9ddb8', stroke=OUT, stroke_width=1.1, fill_opacity=.55))
    b.append(ring_el(160, H - 38, 5))
    b.append(leo(190, 34, .3, wing='small'))
    return H, d, ''.join(b), 'Si rema fino all\'anello e Sofia lo ripesca'


def scene19(H):
    pre = 'v19_'; rnd = random.Random(19)
    base = H - 14
    d = lg(pre + 'sky', [(0, '#8cc4ea', 1), (1, '#f1f8fc', 1)])
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    for (cx, cy, s) in [(30, 12, .8), (170, 10, .8)]:
        b.append(cloudg(cx, cy, s, .85))
    b.append(facade(base, pre))
    b.append(R(0, base + 2, W, H - base, '#cdbf9f', **sw(1)))
    b.append(doge(24, H - 17, .4, expr='worry'))
    b.append(leo(196, 28, .26, wing='small'))
    return H, d, ''.join(b), 'La facciata della basilica di San Marco'


def scene9(H):
    pre = 'v9_'; rnd = random.Random(9); hz = 62
    d, b = sky_sea(pre, H, hz, rnd, warm=True)
    b.append(skyline(hz))
    b.append(ripples(rnd, 16, 2, 210, hz + 5, H - 30))
    b.append(bucintoro(96, hz + 28, .56, noars=0, pre=pre))
    b.append(quay(H - 34, H, pre))
    b.append(doge(108, H - 34 - 36 * .9 + 6, .9, expr='smile', ring=True))
    b.append(nico(42, H - 34 - 24 + 4, .44, expr='happy', ra=(30, -30)))
    b.append(sofia(176, H - 34 - 24 + 4, .44, expr='happy', la=(-30, -30)))
    b.append(leo(150, 38, .32, wing='small'))
    b.append(spark(80, 38)); b.append(spark(140, 26))
    return H, d, ''.join(b), 'Il doge riceve l\'anello'


def scene55(H):
    pre = 'v55_'; rnd = random.Random(55); hz = 64
    d, b = sky_sea(pre, H, hz, rnd)
    # Lido coast with church on the right
    b.append(P('M120 %s Q160 %s 215 %s L215 %s L120 %s Z' % (f(hz + 1), f(hz - 8), f(hz - 4), f(hz + 1), f(hz + 1)), '#e8cf94', **sw(1)))
    b.append(R(176, hz - 24, 22, 20, '#f1e6cf', **sw(1)))
    b.append(P('M174 %s L187 %s L200 %s Z' % (f(hz - 24), f(hz - 34), f(hz - 24)), '#c8683f', **sw(1)))
    b.append(R(199, hz - 38, 8, 34, '#e8c7b0', **sw(1)))
    b.append(P('M198 %s L203 %s L208 %s Z' % (f(hz - 38), f(hz - 46), f(hz - 38)), '#b9503a', **sw(1)))
    b.append(R(184, hz - 12, 6, 8, '#5b3a22', stroke='none'))
    b.append(ripples(rnd, 26, 2, 210, hz + 5, H - 4))
    b.append(bucintoro(-6, hz + 62, .98, noars=N_OARS, pre=pre))
    b.append(doge(104, hz + 62 - 14 - 36 * .6 + 2, .6, expr='smile', ring=False, hand_up=True))
    # ring in the air, splash
    b.append(ring_el(135, hz + 62 - 14 - 36 * .6 - 22 + 2, 4.5))
    b.append(nico(36, hz + 62 - 20 - 24 * .5 + 4, .34, expr='happy', ra=(30, -30)))
    b.append(sofia(58, hz + 62 - 20 - 24 * .5 + 4, .34, expr='happy', la=(-30, -30)))
    b.append(leo(150, 28, .32, wing='small'))
    b.append(becco(26, 24, .28, wings='down', legs_on=False))
    b.append(spark(100, 18)); b.append(spark(170, 52))
    return H, d, ''.join(b), 'Lo sposalizio del mare al largo del Lido'


CARDS = {
    '1000': ('RISPOSTA', 'ANNO MILLE!', scene1000, 'Risposta a: LA FESTA DELLA SENSA', None, 'n1000'),
    '16': ('PERSONAGGIO', "L'ARSENALOTTO", scene16, None, None, None),
    '18': ('ENIGMA', 'I REMI DEL BUCINTORO', scene18, None, None, None),
    '42': ('RISPOSTA', 'GIUSTO!', scene42, 'Risposta a: I REMI DEL BUCINTORO', None, None),
    '33': ('OGGETTO BLU', 'IL SANDOLO', scene33, None, None, None),
    '40': ('COMBINAZIONE', "L'ANELLO È SALVO!", scene40, 'Combinazione: REMO + SANDOLO', None, None),
    '19': ('ENIGMA', 'LA FACCIATA DI SAN MARCO', scene19, None, None, None),
    '9': ('RISPOSTA', 'GIUSTO!', scene9, 'Risposta a: LA FACCIATA DI SAN MARCO', None, None),
    '55': ('RISPOSTA', 'LO SPOSALIZIO AL LIDO', scene55, None, None, None),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    out = {}
    for n, (typ, title, fn, strip, _, _) in CARDS.items():
        H = float(Hs.get(n, 150))
        H, defs, body, aria = fn(H)
        if n == '18':
            assert body.count('id="oar"') == N_OARS
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=strip)
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        assert not re.search(r'<text', art), n
        out[n] = html
    json.dump(out, open(HERE + '/../ep7a_new.json', 'w'), ensure_ascii=False)
    print('written', {k: Hs.get(k, 150) for k in out})
