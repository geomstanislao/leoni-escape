import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, toni, leo
from common import card_front, svg, hid, horse

W = 215
TEXTS = json.load(open(HERE + '/../ep5a_new_texts.json'))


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


def cloudg(x, y, s=1, op=.85, c1='#ffe6d6', c2='#fff3ea', c3='#ffd6cc'):
    return G(E(0, 0, 36, 7, c1), E(14, -5, 22, 6, c2), E(-14, -4, 18, 5, c3), opacity=op, transform='translate(%s %s) scale(%s)' % (x, y, s))


# ------------------------------------------------------------ ships (side view, face right)
def ship(x, y, s=1, sail=True, stripes=False, pre='s', flag=False):
    b = [E(0, 3, 36, 3.5, '#0b2a4a', opacity=.25, stroke='none')]
    if sail:
        b.append(L(0, -4, 0, -48, '#3b2416', 2.2))
        b.append(P('M1 -46 Q22 -30 34 -9 L1 -11 Z', '#fbf1d6', **sw(1.2)))
        if stripes:
            for i in (0, 1, 2):
                b.append(P('M%s -44 Q%s -28 %s -10 L%s -10.5 Q%s -28 %s -44 Z' % (f(5 + i * 8), f(14 + i * 8), f(14 + i * 8), f(19 + i * 8), f(18 + i * 8), f(11 + i * 8)), '#c8332a', stroke='none', opacity=.9)) if False else None
    else:
        b.append(L(0, -4, 0, -34, '#3b2416', 2.2))
        b.append(P('M-12 -26 L14 -27', 'none', stroke='#d8c79c', stroke_width=3, stroke_linecap='round'))
    b.append(P('M-34 -9 Q-32 2 -22 4 L24 4 Q36 1 42 -12 L-34 -9 Z', 'url(#%shull)' % pre, **sw(1.4)))
    b.append(P('M-33 -5 L38 -6', 'none', stroke='#e9c46a', stroke_width=1.2))
    if flag:
        b.append(P('M0 -48 L0 -56 L10 -53 L0 -50', '#c8332a', **sw(.8)))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def hull_def(pre):
    return lg(pre + 'hull', [(0, '#a8703c', 1), (1, '#6e4524', 1)])


def tall_ship(x, y, s=1, pre='t'):
    """Nave a due alberi, vele a strisce bianche e rosse (come la nave giusta)."""
    b = [E(0, 4, 62, 5, '#0b2a4a', opacity=.28, stroke='none')]
    for mx in (-18, 22):
        b.append(L(mx, -6, mx, -92, '#3b2416', 3))
        b.append(R(mx - 17, -88, 34, 3, '#6b4426', **sw(.8)))
        b.append(R(mx - 15, -85, 30, 50, '#fbf1d6', **sw(1.4)))
        for k in range(5):
            if k % 2 == 0:
                b.append(R(mx - 15 + k * 6, -85, 6, 50, '#c8332a', stroke='none'))
        b.append(R(mx - 15, -85, 30, 50, 'none', **sw(1.4)))
    b.append(P('M-58 -14 Q-54 4 -40 8 L44 8 Q60 2 68 -20 Z', 'url(#%shull)' % pre, **sw(1.8)))
    b.append(P('M-56 -9 L64 -10', 'none', stroke='#e9c46a', stroke_width=1.8))
    for i in range(9):
        b.append(C(-40 + i * 10, -2, 2, '#2a1a10', stroke='none'))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


# ------------------------------------------------------------ Faro
def faro(x, yb, s=1, lit=True, pre='f'):
    b = []
    # rock mole
    b.append(P('M-44 0 Q-36 -10 -24 -10 L24 -10 Q38 -10 46 0 Z', '#a89874', **sw(1.3)))
    # tier 1 square
    b.append(R(-22, -64, 44, 54, '#eadcb8', **sw(1.6)))
    b.append(R(-22, -64, 12, 54, '#cdb98e', stroke='none'))
    b.append(P('M-22 -64 L22 -64', 'none', **sw(2.2)))
    for (wx, wy) in [(-4, -52), (8, -52), (-4, -34), (8, -34)]:
        b.append(P('M%s %s l0 -7 q3 -4 6 0 l0 7 Z' % (wx - 3, wy + 7), '#3b2a1c', stroke='none'))
    b.append(P('M-5 -10 l0 -10 q5 -6 10 0 l0 10 Z', '#3b2a1c', stroke='none'))
    # tier 2 octagon: three visible faces
    b.append(R(-16, -108, 32, 46, '#f3e7c6', **sw(1.6)))
    b.append(R(-16, -108, 9, 46, '#d9c79c', stroke='none'))
    b.append(R(7, -108, 9, 46, '#d9c79c', stroke='none'))
    b.append(L(-7, -108, -7, -62, OUT, 1.2)); b.append(L(7, -108, 7, -62, OUT, 1.2))
    b.append(R(-16, -108, 32, 46, 'none', **sw(1.6)))
    b.append(P('M-18 -62 L18 -62', 'none', **sw(2.2)))
    for wy in (-96, -80):
        b.append(P('M-3 %s l0 -6 q3 -4 6 0 l0 6 Z' % (wy + 7), '#3b2a1c', stroke='none'))
    # tier 3 cylinder
    b.append(R(-9, -142, 18, 36, '#fbf2d6', **sw(1.6)))
    b.append(R(-9, -142, 5, 36, '#d9c79c', stroke='none'))
    b.append(R(-9, -142, 18, 36, 'none', **sw(1.6)))
    b.append(P('M-12 -106 L12 -106', 'none', **sw(2.2)))
    b.append(P('M-2.5 -124 l0 -9 q2.5 -4 5 0 l0 9 Z', '#3b2a1c', stroke='none'))
    b.append(P('M-11 -142 L11 -142 L7 -148 L-7 -148 Z', '#c9b27a', **sw(1.3)))
    if lit:
        b.append(P('M0 -166 Q8 -158 7 -152 Q5 -147 0 -147 Q-5 -147 -7 -152 Q-8 -158 0 -166 Z', '#f08a24', **sw(1)))
        b.append(P('M0 -160 Q3.5 -155 3 -152 Q2 -150 0 -150 Q-2 -150 -3 -152 Q-3.5 -155 0 -160 Z', '#ffe36a', stroke='none'))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(yb), f(s)))


def scene17(H):
    pre = 'c17_'
    rnd = random.Random(17)
    hz = 70
    defs = lg(pre + 'sky', [(0, '#6f7fc0', 1), (.35, '#e9a0b4', 1), (.75, '#ffc98a', 1), (1, '#ffe3a8', 1)])
    defs += lg(pre + 'sea', [(0, '#f4b98a', 1), (.2, '#7fa9c6', 1), (1, '#2f6c9c', 1)])
    defs += rg(pre + 'sun', [(0, '#fff3b0', 1), (.5, '#ffd978', .5), (1, '#ffd978', 0)])
    defs += hull_def(pre)
    defs += lg(pre + 'quay', [(0, '#cdbf9f', 1), (1, '#a8997a', 1)])
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(C(150, hz - 4, 44, 'url(#%ssun)' % pre))
    b.append(C(150, hz - 2, 13, '#fff0a8', stroke='none'))
    for (cx, cy, sc) in [(110, 16, 1), (186, 30, .8), (60, 8, .7)]:
        b.append(cloudg(cx, cy, sc))
    # far coast
    b.append(P('M80 %s Q110 %s 140 %s Q170 %s 215 %s L215 %s L80 %s Z' % (f(hz + 1), f(hz - 9), f(hz - 4), f(hz - 11), f(hz - 3), f(hz + 1), f(hz + 1)), '#8b7fa6', stroke='none', opacity=.6))
    b.append(ripples(rnd, 26, 2, 210, hz + 6, H - 4, '#ffffff', .4))
    # sun reflection
    for i in range(5):
        b.append(P('M%s %s q%s -1 %s 0' % (f(150 - 16 + i * 2), f(hz + 6 + i * 8), f(14 - i), f(28 - i * 3)), 'none', stroke='#fff3b0', stroke_width=2 - i * .2, stroke_opacity=.7, stroke_linecap='round'))
    # Faro on its mole (left)
    b.append(faro(40, hz + 26, .52, True, pre))
    # six ships under sail
    spots = [(100, hz + 12, .38), (146, hz + 14, .4), (192, hz + 12, .36),
             (122, hz + 46, .55), (180, hz + 48, .55), (176, hz + 78, .5)]
    for (sx, sy, sc) in spots:
        b.append(ship(sx, sy, sc, True, pre=pre))
    # quay along the bottom with three moored ships, sails furled
    for (sx, sy, sc) in [(28, H - 22, .5), (72, H - 22, .5), (116, H - 22, .5)]:
        b.append(ship(sx, sy, sc, False, pre=pre))
    b.append(R(0, H - 22, W, 22, 'url(#%squay)' % pre))
    b.append(L(0, H - 22, W, H - 22, OUT, 1.4))
    return H, defs, ''.join(b), 'Il Faro di Alessandria al tramonto e le navi in partenza'


# ------------------------------------------------------------ cards 36 (answer): leaving harbour
def scene36(H):
    pre = 'c36_'
    rnd = random.Random(36)
    hz = H * .45
    defs = lg(pre + 'sky', [(0, '#6f7fc0', 1), (.4, '#e9a0b4', 1), (.8, '#ffc98a', 1), (1, '#ffe3a8', 1)])
    defs += lg(pre + 'sea', [(0, '#f4b98a', 1), (.2, '#7fa9c6', 1), (1, '#2f6c9c', 1)])
    defs += rg(pre + 'sun', [(0, '#fff3b0', 1), (.5, '#ffd978', .5), (1, '#ffd978', 0)])
    defs += hull_def(pre)
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(C(60, hz - 3, 40, 'url(#%ssun)' % pre))
    b.append(cloudg(150, 16, 1)); b.append(cloudg(40, 26, .8)); b.append(cloudg(110, 8, .6))
    b.append(ripples(rnd, 22, 2, 210, hz + 6, H - 4, '#ffffff', .4))
    b.append(faro(26, hz + 14, .5, True, pre))
    b.append(tall_ship(118, H - 22, .95, pre))
    b.append(sofia(100, H - 60, .42, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(nico(132, H - 60, .42, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(P('M-0 0', 'none'))
    b.append(leo(118, 36, .4, wing='small'))
    return H, defs, ''.join(b), 'La nave lascia il porto con il Faro acceso'


# ------------------------------------------------------------ Piazzetta
def column(x, yb, h, w=11, pre='c'):
    b = [R(x - w / 2 - 4, yb - 6, w + 8, 6, '#d7c9a8', **sw(1.2)),
         R(x - w / 2, yb - h, w, h - 6, 'url(#%sgran)' % pre, **sw(1.4)),
         R(x - w / 2 - 3, yb - h - 5, w + 6, 6, '#d7c9a8', **sw(1.2))]
    return G(*b)


def piazzetta_bg(pre, H, rnd, hz):
    defs = lg(pre + 'sky', [(0, '#8fc4e6', 1), (.7, '#d6ecf2', 1), (1, '#fff1cf', 1)])
    defs += lg(pre + 'sea', [(0, '#6fb4cc', 1), (1, '#2f78a8', 1)])
    defs += lg(pre + 'gran', [(0, '#c6bfc0', 1), (.5, '#e4dede', 1), (1, '#a49d9f', 1)], 0, 0, 1, 0)
    defs += lg(pre + 'quay', [(0, '#d8c9a4', 1), (1, '#b3a07a', 1)])
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(cloudg(40, 16, .9, .9, '#ffffff', '#ffffff', '#eef6fa')); b.append(cloudg(160, 22, .8, .9, '#ffffff', '#ffffff', '#eef6fa'))
    # background lagoon island with a bell tower and brick houses
    b.append(P('M0 %s Q40 %s 90 %s L90 %s L0 %s Z' % (f(hz + 1), f(hz - 4), f(hz - 1), f(hz + 3), f(hz + 3)), '#9ac08a', stroke='none'))
    for hx, hw in [(8, 16), (28, 14), (46, 18)]:
        b.append(R(hx, hz - 12, hw, 12, '#e6d2a8', **sw(.9)))
        b.append(P('M%s %s L%s %s L%s %s Z' % (hx - 1, hz - 12, hx + hw / 2, hz - 19, hx + hw + 1, hz - 12), '#c8683f', **sw(.9)))
    b.append(R(66, hz - 34, 9, 34, '#d9a37a', **sw(1)))
    b.append(P('M64 %s L70.5 %s L77 %s Z' % (hz - 34, hz - 44, hz - 34), '#b9503a', **sw(1)))
    b.append(ripples(rnd, 16, 2, 210, hz + 4, hz + 40, '#ffffff', .5))
    return defs, b


def scene70(H):
    pre = 'c70_'
    rnd = random.Random(70)
    hz = 66
    defs, b = piazzetta_bg(pre, H, rnd, hz)
    qy = hz + 34
    b.append(R(0, qy, W, H - qy, 'url(#%squay)' % pre))
    for k in range(8):
        b.append(L(0, qy + 10 + k * 12, W, qy + 10 + k * 12 - 0, '#b3a07a', .8, stroke_opacity=.7))
    b.append(L(0, qy, W, qy, OUT, 1.5))
    # standing column with Saint Theodore (left)
    cx = 54
    b.append(column(cx, qy + 20, 62, 12, pre))
    sx, sy = cx, qy + 20 - 62 - 6
    th = [R(sx - 7, sy - 22, 14, 22, '#8a7a9a', **sw(1)), C(sx, sy - 28, 6, SK, **sw(1)),
          P('M%s %s Q%s %s %s %s Z' % (sx - 6, sy - 30, sx, sy - 40, sx + 6, sy - 30), '#c9a45a', **sw(1)),
          L(sx + 11, sy - 40, sx + 11, sy - 2, '#3b2416', 1.8), P('M%s %s l3 -7 l3 7 Z' % (sx + 8, sy - 40), '#c9a45a', **sw(.8)),
          E(sx - 9, sy - 14, 5, 8, '#c8332a', **sw(1))]
    b.extend(th)
    # crocodile at foot of the column
    b.append(E(cx + 18, qy + 19, 11, 3.6, '#6d8f4e', **sw(1)))
    b.append(P('M%s %s l-10 -1' % (cx + 28, qy + 19), 'none', stroke='#6d8f4e', stroke_width=2))
    # lying column (right) on wooden rollers
    lx, ly = 112, H - 28
    for rx_ in (130, 158, 186):
        b.append(C(rx_, ly + 15, 4.4, '#8b5a2b', **sw(1)))
    b.append(R(lx, ly - 2, 100, 16, 'url(#%sgran)' % pre, **sw(1.4)))
    b.append(R(lx - 5, ly - 4, 8, 20, '#d7c9a8', **sw(1.2)))
    b.append(R(lx + 98, ly - 4, 8, 20, '#d7c9a8', **sw(1.2)))
    b.append(hid(lx + 60, ly + 6, 9))
    # lion statue (bronze) on a stone block, left foreground
    b.append(R(14, H - 18, 70, 9, '#d7c9a8', **sw(1.2)))
    b.append(lion_statue(52, H - 18, .5))
    b.append(hid(24, H - 13.5, 7))
    return H, defs, ''.join(b), 'La Piazzetta di Venezia: una colonna ritta, una a terra, il leone di bronzo'


def lion_statue(x, yb, s=1, col='#b98a3e', dark='#8a6428', book=True):
    """Leone alato di bronzo, seduto, di profilo verso destra (yb = base)."""
    b = []
    b.append(P('M-26 -2 Q-34 -16 -26 -34 Q-14 -46 6 -42 Q28 -38 30 -18 L30 -2 Z', col, **sw(1.8)))
    b.append(P('M-20 -36 Q-40 -64 -14 -78 Q-10 -56 0 -44 Z', '#d6a94e', **sw(1.8)))
    b.append(P('M-18 -40 Q-34 -62 -14 -74', 'none', stroke=dark, stroke_width=1.4))
    b.append(C(26, -48, 17, dark, **sw(1.8)))
    b.append(C(28, -48, 12, col, **sw(1.4)))
    b.append(P('M34 -46 Q44 -44 42 -38 Q36 -35 30 -40 Z', '#d6a94e', **sw(1.2)))
    b.append(C(27, -52, 1.8, '#2a1a10', stroke='none'))
    b.append(P('M20 -60 L24 -66 L28 -60', col, **sw(1.2)))
    if book:
        b.append(P('M16 -22 L34 -24 L38 -8 L20 -6 Z', '#fbf1d6', **sw(1.4)))
        b.append(L(27, -23, 29, -7, OUT, 1))
    b.append(E(2, -4, 26, 5, dark, **sw(1.5)))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(yb), f(s)))


def scene7(H):
    pre = 'c7_'
    defs = lg(pre + 'bg', [(0, '#f4e6c4', 1), (1, '#e0c892', 1)])
    defs += rg(pre + 'glow', [(0, '#fff3b0', .9), (1, '#fff3b0', 0)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    for k in range(6):
        b.append(L(0, 20 + k * 22, W, 20 + k * 22, '#cdb27a', .8, stroke_opacity=.5))
    b.append(C(108, H * .45, 70, 'url(#%sglow)' % pre))
    b.append(R(44, H - 34, 126, 18, '#d7c9a8', **sw(1.6)))
    b.append(R(36, H - 22, 142, 12, '#c3b290', **sw(1.6)))
    b.append(lion_statue(108, H - 34, .95))
    return H, defs, ''.join(b), 'Statua di bronzo del leone alato con il libro'


def scene9(H):
    pre = 'c9_'
    defs = lg(pre + 'bg', [(0, '#c9e4ee', 1), (1, '#9fc7d6', 1)])
    defs += lg(pre + 'gran', [(0, '#c6bfc0', 1), (.5, '#e9e3e3', 1), (1, '#9b9496', 1)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(R(0, H - 38, W, 38, '#b3a07a'))
    b.append(L(0, H - 38, W, H - 38, OUT, 1.5))
    for rx_ in (52, 100, 148):
        b.append(C(rx_, H - 24, 8, '#8b5a2b', **sw(1.4)))
        b.append(C(rx_, H - 24, 3, '#6b4426', stroke='none'))
    cy = H - 48
    b.append(R(22, cy - 26, 172, 30, 'url(#%sgran)' % pre, **sw(1.8)))
    for k in range(5):
        b.append(P('M%s %s L%s %s' % (50 + k * 30, cy - 24, 50 + k * 30, cy + 2), 'none', stroke='#8f888a', stroke_width=.9, stroke_opacity=.7))
    b.append(R(12, cy - 32, 14, 42, '#d7c9a8', **sw(1.6)))
    b.append(R(190, cy - 32, 14, 42, '#d7c9a8', **sw(1.6)))
    b.append(P('M30 %s Q70 %s 110 %s' % (cy - 18, cy - 20, cy - 24), 'none', stroke='#ffffff', stroke_width=2, stroke_opacity=.55, stroke_linecap='round'))
    return H, defs, ''.join(b), 'Una grande colonna di granito su rulli di legno'


def scene16(H):
    pre = 'c16_'
    rnd = random.Random(16)
    hz = 62
    defs, b = piazzetta_bg(pre, H, rnd, hz)
    defs += rg(pre + 'sun', [(0, '#fff6c0', .8), (1, '#fff6c0', 0)])
    qy = hz + 30
    b.append(R(0, qy, W, H - qy, 'url(#%squay)' % pre))
    for k in range(8):
        b.append(L(0, qy + 10 + k * 12, W, qy + 10 + k * 12, '#b3a07a', .8, stroke_opacity=.7))
    b.append(L(0, qy, W, qy, OUT, 1.5))
    # two columns
    for cx in (52, 164):
        b.append(column(cx, qy + 22, 62, 12, pre))
    sx, sy = 52, qy + 22 - 62 - 6
    b.extend([R(sx - 7, sy - 22, 14, 22, '#8a7a9a', **sw(1)), C(sx, sy - 28, 6, SK, **sw(1)),
              P('M%s %s Q%s %s %s %s Z' % (sx - 6, sy - 30, sx, sy - 40, sx + 6, sy - 30), '#c9a45a', **sw(1)),
              L(sx + 11, sy - 40, sx + 11, sy - 2, '#3b2416', 1.8), E(sx - 9, sy - 14, 5, 8, '#c8332a', **sw(1))])
    b.append(lion_statue(164, qy + 22 - 62 - 6, .5))
    b.append(E(52 + 18, qy + 21, 11, 3.6, '#6d8f4e', **sw(1)))
    # between the columns: kids
    b.append(nico(86, H - 40, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(112, H - 40, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(toni(138, H - 40, .5, expr='happy', la=(-30, -30), ra=(30, -30)))
    b.append(leo(108, 62, .4, wing='small'))
    return H, defs, ''.join(b), 'Le due colonne della Piazzetta con san Teodoro e il leone'


# ------------------------------------------------------------ Basilica
def dome(x, yb, r, pre, gold=False):
    b = [R(x - r * .8, yb - r * .55, r * 1.6, r * .55, '#efe3c4', **sw(1.1)),
         P('M%s %s Q%s %s %s %s Q%s %s %s %s Z' % (f(x - r), f(yb - r * .5), f(x - r), f(yb - r * 1.9), f(x), f(yb - r * 1.95), f(x + r), f(yb - r * 1.9), f(x + r), f(yb - r * .5)), '#c9d8d0', **sw(1.3)),
         P('M%s %s Q%s %s %s %s' % (f(x - r * .45), f(yb - r * .5), f(x - r * .45), f(yb - r * 1.5), f(x), f(yb - r * 1.9)), 'none', stroke='#9fb5ab', stroke_width=.9),
         P('M%s %s Q%s %s %s %s' % (f(x + r * .45), f(yb - r * .5), f(x + r * .45), f(yb - r * 1.5), f(x), f(yb - r * 1.9)), 'none', stroke='#9fb5ab', stroke_width=.9),
         L(x, yb - r * 1.95, x, yb - r * 2.4, '#d9a840', 1.6), C(x, yb - r * 2.45, 2, '#f4c64e', **sw(.8))]
    for k in (-.5, 0, .5):
        b.append(P('M%s %s l0 -4 q1.6 -2 3.2 0 l0 4 Z' % (f(x + k * r * 1.1 - 1.6), f(yb - r * .06)), '#6b5a46', stroke='none'))
    return G(*b)


def facade(pre, x0, yb, horses=True):
    """Facciata semplificata: 5 portali in basso, loggia con 4 cavalli, 5 cupole dietro (tutte visibili)."""
    b = []
    w = 196
    # five domes behind, in a row (stylised): centre taller
    for (dx, dy, dr) in [(x0 + 22, yb - 88, 16), (x0 + 60, yb - 92, 18), (x0 + 98, yb - 96, 21), (x0 + 136, yb - 92, 18), (x0 + 174, yb - 88, 16)]:
        b.append(dome(dx, dy, dr, pre))
    # upper loggia block with 5 arches
    b.append(R(x0, yb - 100, w, 40, '#f1e6cc', **sw(1.5)))
    b.append(R(x0, yb - 100, w, 6, '#d9c79c', **sw(1.2)))
    for i in range(5):
        ax = x0 + 6 + i * 37.5
        wd = 27 if i != 2 else 30
        b.append(P('M%s %s l0 -18 q%s -16 %s 0 l0 18 Z' % (f(ax), f(yb - 61), f(wd / 2), f(wd), ), '#d9a840' if i != 2 else '#2f6aa0', **sw(1.1)))
    # gilded terrace line
    b.append(R(x0 - 3, yb - 62, w + 6, 4, '#d9c79c', **sw(1.2)))
    # lower register with 5 portals
    b.append(R(x0 - 3, yb - 58, w + 6, 58, '#f6ecd3', **sw(1.6)))
    pw = [26, 26, 34, 26, 26]
    gx = x0 + 4
    for i, wd in enumerate(pw):
        ax = x0 + 4 + sum(pw[:i]) + i * 6.5
        b.append(P('M%s %s l0 -30 q%s -%s %s 0 l0 30 Z' % (f(ax), f(yb), f(wd / 2), f(wd * .55), f(wd)), '#3b2a1c', **sw(1.2)))
        b.append(P('M%s %s q%s -%s %s 0 Z' % (f(ax + 1), f(yb - 30), f(wd / 2 - 1), f(wd * .5), f(wd - 2)), '#e2b64a', stroke='none', opacity=.95))
    # columns between portals
    for i in range(6):
        ax = x0 + 4 + sum(pw[:i]) + i * 6.5 - 3.3
        b.append(R(ax - 1.4, yb - 36, 2.8, 36, '#cbbf9f', stroke='none'))
    # horses on the terrace above the central portal
    if horses:
        for i, hx in enumerate((x0 + 59, x0 + 85, x0 + 111, x0 + 137)):
            b.append(horse(hx, yb - 62, .5, fill='#d6a53a', dark='#a87a22'))
    # pinnacles
    for px in (x0 + 2, x0 + w - 2):
        b.append(P('M%s %s L%s %s L%s %s Z' % (px - 4, yb - 100, px, yb - 118, px + 4, yb - 100), '#e9dcba', **sw(1)))
    return G(*b)


def scene80(H):
    pre = 'c80_'
    rnd = random.Random(80)
    defs = lg(pre + 'sky', [(0, '#7fb8e0', 1), (.7, '#cfe8f2', 1), (1, '#fff0d0', 1)])
    defs += lg(pre + 'sq', [(0, '#e8d9b3', 1), (1, '#c9b58a', 1)])
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    b.append(cloudg(34, 14, .8, .9, '#ffffff', '#ffffff', '#eef6fa')); b.append(cloudg(184, 18, .7, .9, '#ffffff', '#ffffff', '#eef6fa'))
    b.append(R(0, H - 14, W, 14, 'url(#%ssq)' % pre))
    b.append(L(0, H - 14, W, H - 14, OUT, 1.2))
    b.append(facade(pre, 9, H - 14))
    return H, defs, ''.join(b), 'La facciata della basilica di San Marco con cupole e cavalli di bronzo'


def scene54(H):
    pre = 'c54_'
    rnd = random.Random(54)
    defs = lg(pre + 'gold', [(0, '#f3d27a', 1), (1, '#d9a840', 1)])
    defs += rg(pre + 'glow', [(0, '#fff6c0', .9), (1, '#fff6c0', 0)])
    defs += lg(pre + 'floor', [(0, '#d9c9a4', 1), (1, '#b39d74', 1)])
    b = [R(0, 0, W, H, 'url(#%sgold)' % pre)]
    # gold mosaic tiles
    for r_ in range(0, int(H), 9):
        for c_ in range(0, W, 9):
            if (r_ // 9 + c_ // 9) % 2 == 0:
                b.append(R(c_, r_, 9, 9, '#fff0a8', stroke='none', opacity=.35))
    # big arch with dark blue mosaic apse
    b.append(P('M30 %s L30 52 Q30 8 108 8 Q186 8 186 52 L186 %s Z' % (f(H - 40), f(H - 40)), '#3b64a0', **sw(2)))
    b.append(P('M42 %s L42 54 Q42 20 108 20 Q174 20 174 54 L174 %s Z' % (f(H - 40), f(H - 40)), '#2f5390', stroke='none', opacity=.8))
    b.append(C(108, 52, 56, 'url(#%sglow)' % pre))
    # altar with winged lion book
    b.append(R(62, H - 66, 92, 28, '#efe3c4', **sw(1.8)))
    b.append(R(56, H - 72, 104, 8, '#d7c9a8', **sw(1.6)))
    for lx in (72, 144):
        b.append(R(lx - 2, H - 90, 4, 18, '#fbf1d6', **sw(.9)))
        b.append(P('M%s %s q3 -5 0 -9 q-3 4 0 9 Z' % (lx, H - 91), '#f08a24', stroke='none'))
        b.append(C(lx, H - 98, 8, 'url(#%sglow)' % pre))
    b.append(R(0, H - 40, W, 40, 'url(#%sfloor)' % pre))
    b.append(L(0, H - 40, W, H - 40, OUT, 1.5))
    b.append(nico(60, H - 40, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(88, H - 36, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(toni(150, H - 40, .5, expr='happy', la=(-30, -30), ra=(30, -30)))
    b.append(leo(108, H - 92, .45, wing='small'))
    return H, defs, ''.join(b), 'Dentro la basilica, dove riposa san Marco'


CARDS = {
    '17': ('ENIGMA', 'IL FARO', scene17, None),
    '36': ('RISPOSTA', 'GIUSTO!', scene36, 'Risposta a: IL FARO'),
    '70': ('LUOGO', 'LA PIAZZETTA', scene70, None),
    '7': ('OGGETTO ROSSO', 'IL LEONE DI BRONZO', scene7, None),
    '9': ('OGGETTO BLU', 'LA COLONNA DI GRANITO', scene9, None),
    '16': ('COMBINAZIONE', 'IL LEONE SULLA COLONNA', scene16, 'Combinazione: LEONE + COLONNA'),
    '80': ('ENIGMA', 'LA BASILICA DI SAN MARCO', scene80, None),
    '54': ('RISPOSTA', 'VITTORIA!', scene54, 'Risposta a: LA BASILICA'),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    out = {}
    for n, (typ, title, fn, strip) in CARDS.items():
        H = float(Hs.get(n, 140))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=strip)
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        # unico testo ammesso nel disegno: i numeri nascosti (cerchietti)
        nums = re.findall(r'>(\d+)</text>', art)
        print(n, 'numeri nel disegno:', nums)
        out[n] = html
    json.dump(out, open(HERE + '/../ep5a_new.json', 'w'), ensure_ascii=False)
    print('written', {k: Hs.get(k, 140) for k in out})
