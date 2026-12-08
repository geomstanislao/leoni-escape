import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, toni, leo, becco, limb, legs, face, scroll_el
from common import card_front, svg, hid

W = 215
TEXTS = json.load(open(HERE + '/../ep8a_new_texts.json'))


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def rg(gid, stops):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('radialGradient', st, id=gid, cx=.5, cy=.5, r=.5)


def INKW(*ch, stroke_width=2.5, **kw):
    return G(*ch, stroke=OUT, stroke_width=stroke_width, stroke_linejoin='round', stroke_linecap='round', **kw)


def sw(s=1):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def ripples(rnd, n, x0, x1, y0, y1, col='#ffffff', op=.45):
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); w = rnd.uniform(6, 14)
        out.append(P('M%s %s q%s -2 %s 0' % (f(x), f(y), f(w / 2), f(w)), 'none', stroke=col, stroke_width=1, stroke_opacity=op, stroke_linecap='round'))
    return ''.join(out)


def cloud_(x, y, s=1, op=.9):
    return G(E(0, 0, 30, 8, '#ffffff'), E(12, -6, 18, 8, '#ffffff'), E(-12, -4, 14, 6, '#ffffff'), opacity=op, stroke='none', transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def qmark(x, y, s=1, col='#a8322a'):
    return G(P('M0 0 q0 -7 6 -7 q6 0 6 6 q0 4 -6 7 l0 4', 'none', stroke=col, stroke_width=2.2, stroke_linecap='round'),
             C(6, 12, 1.4, col, stroke='none'), transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def pers(x, y, s=1, tunic='#4f74a8', legc='#c8483a', hat=None, expr='dot', la=(-24, 16), ra=(24, 16), beard=False, bag=True, hair=None, look=0, robe=False):
    b = []
    if robe:
        b.append(P('M-18 20 L-26 58 L26 58 L18 20 Z', tunic))
    else:
        b.append(legs(22, 0, legc, 15))
    if bag:
        b.append(limb(-12, -14, 14, 20, '#8a5a2b', 5, hand=None))
        b.append(R(8, 12, 16, 14, '#b07a3a', rx=3))
    b.append(limb(-14, -12, la[0], la[1], tunic))
    b.append(limb(14, -12, ra[0], ra[1], tunic))
    b.append(P('M-18 22 L-16 -16 Q0 -26 16 -16 L18 22 Z', tunic))
    if robe:
        b.append(P('M-3 -20 L0 22 L3 -20 Z', '#e9c46a', stroke_width=1))
    b.append(R(-17, 14, 34, 5, '#8a5a2b', rx=2))
    b.append(C(0, -36, 20, SK))
    if hair:
        b.append(P('M-21 -38 Q-22 -58 0 -58 Q22 -58 21 -38 Q10 -48 0 -47 Q-10 -48 -21 -38 Z', hair))
    if beard:
        b.append(P('M-17 -32 Q-14 -4 0 -3 Q14 -4 17 -32 Q8 -20 0 -22 Q-8 -20 -17 -32 Z', '#ecebe8'))
    b.append(face(0, -34, expr, my=-23, look=look))
    if beard:
        b.append(P('M-9 -27 Q0 -33 9 -27 Q0 -23 -9 -27 Z', '#ecebe8', stroke_width=1.6))
    if hat == 'cap':
        b.append(P('M-22 -40 Q-22 -64 0 -64 Q22 -64 22 -40 Q0 -50 -22 -40 Z', '#d9472f'))
        b.append(P('M-23 -40 Q0 -34 23 -40', stroke_width=2.4))
    elif hat == 'conical':
        b.append(P('M-32 -40 L0 -70 L32 -40 Q0 -46 -32 -40 Z', '#e9c46a'))
        b.append(P('M-9 -52 Q0 -48 9 -52', stroke_width=1.2))
    elif hat == 'pointy':
        b.append(P('M-24 -42 Q-22 -62 0 -62 Q22 -62 24 -42 Q0 -34 -24 -42 Z', '#7a4fa0'))
        b.append(P('M-24 -42 Q0 -36 24 -42', stroke_width=2.2))
        b.append(C(0, -62, 3, '#e9c46a', stroke_width=1))
    elif hat == 'official':
        b.append(P('M-20 -46 Q-20 -64 0 -64 Q20 -64 20 -46 Z', '#2a1a10'))
        b.append(P('M-22 -46 L-34 -50 M22 -46 L34 -50', stroke='#2a1a10', stroke_width=5))
        b.append(C(0, -55, 3, '#e9c46a', stroke_width=1))
    elif hat == 'turban':
        b.append(P('M-21 -42 Q-22 -64 0 -64 Q22 -64 21 -42 Q0 -50 -21 -42 Z', '#e8dcc0'))
        b.append(P('M-20 -48 Q0 -40 20 -52', stroke_width=1.4))
    return INK(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def horse(x, y, s=1, col='#9a6338', flip=False):
    b = []
    b.append(P('M-16 8 L-18 26 M-8 9 L-9 26 M10 9 L11 26 M18 7 L21 26', 'none', stroke=OUT, stroke_width=6, stroke_linecap='round'))
    b.append(P('M-16 8 L-18 26 M-8 9 L-9 26 M10 9 L11 26 M18 7 L21 26', 'none', stroke=col, stroke_width=3.2, stroke_linecap='round'))
    b.append(P('M-22 -2 Q-34 4 -32 22 Q-27 10 -22 6 Z', '#3a2418'))
    b.append(E(0, 0, 24, 12, col))
    b.append(P('M14 -6 L26 -26 L36 -20 L24 2 Z', col))
    b.append(E(36, -20, 9, 5.5, col, transform='rotate(25 36 -20)'))
    b.append(C(39, -22, 1.4, '#2a1a10', stroke='none'))
    b.append(P('M24 -27 L20 -34 L28 -30 Z', col))
    b.append(P('M14 -8 Q18 -22 24 -28 Q16 -22 12 -6 Z', '#3a2418'))
    return INKW(*b, transform='translate(%s %s) scale(%s %s)' % (f(x), f(y), f(-s if flip else s), f(s)), stroke_width=2)


def hut(x, y, s=1):
    b = [E(0, 1, 15, 3, '#000000', opacity=.15, stroke='none')]
    b.append(R(-10, -14, 20, 14, '#efe0bc'))
    b.append(R(-3, -9, 6, 9, '#8b5a35'))
    b.append(P('M-16 -13 Q-9 -14 0 -26 Q9 -14 16 -13 Q10 -9 0 -10 Q-10 -9 -16 -13 Z', '#c8483a'))
    b.append(P('M-9 -16 Q0 -25 9 -16', 'none', stroke='#e9a030', stroke_width=1))
    b.append(L(12, -12, 12, -36, '#3b2416', 1.6))
    b.append(P('M12 -36 L25 -31 L12 -26 Z', '#e9a030'))
    return INKW(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)), stroke_width=1.6)


def gate(x, y, s=1, flip=False):
    b = [R(-17, -30, 34, 30, '#d9c7a0')]
    for i in range(4):
        b.append(R(-17 + i * 9, -34, 6, 5, '#d9c7a0', stroke_width=1))
    b.append(P('M-8 0 L-8 -12 Q0 -22 8 -12 L8 0 Z', '#4a3020'))
    b.append(R(-22, -44, 44, 5, '#c8483a'))
    b.append(P('M-24 -44 Q-14 -44 0 -56 Q14 -44 24 -44 Z', '#c8483a'))
    b.append(L(-12, -26, 12, -26, '#a89874', 1))
    return INKW(*b, transform='translate(%s %s) scale(%s %s)' % (f(x), f(y), f(-s if flip else s), f(s)), stroke_width=1.8)


def junk(x, y, s=1, sail='#e8b45a', sail2='#c8483a'):
    b = [E(0, 5, 28, 3.2, '#0b2a4a', opacity=.3, stroke='none')]
    b.append(L(-6, -4, -6, -40, '#3b2416', 2) + L(11, -4, 11, -32, '#3b2416', 2))
    b.append(P('M-6 -38 L-21 -33 L-21 -8 L-6 -8 Z', sail))
    for yy in (-30, -23, -16):
        b.append(L(-21, yy, -6, yy + 1, '#7a4a26', .9))
    b.append(P('M11 -30 L1 -27 L1 -8 L11 -8 Z', sail2))
    for yy in (-23, -16):
        b.append(L(1, yy, 11, yy, '#7a4a26', .9))
    b.append(P('M-26 -6 L26 -6 Q28 -2 22 4 L-18 4 Q-26 0 -26 -6 Z', '#8a3a2a'))
    b.append(P('M-25 -3 L25 -3', stroke='#e9c46a', stroke_width=1.2))
    b.append(P('M26 -6 L30 -10', stroke='#3b2416', stroke_width=2))
    b.append(P('M11 -32 L19 -35 L11 -37 Z', '#d9472f', stroke_width=.8))
    return INKW(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)), stroke_width=1.4)


def chest(x, y, s=1, open_=False, seals=True):
    b = [E(0, 2, 46, 6, '#000000', opacity=.2, stroke='none')]
    b.append(R(-40, -36, 80, 38, '#9a6338', rx=3))
    for i in range(1, 4):
        b.append(L(-40, -36 + i * 9.5, 40, -36 + i * 9.5, '#6e4524', 1))
    b.append(R(-40, -36, 80, 8, '#b07a3a', rx=3))
    for bx in (-28, 24):
        b.append(R(bx, -36, 6, 38, '#c9952e'))
    if not open_:
        b.append(P('M-40 -36 Q0 -62 40 -36 Z', '#b07a3a'))
        b.append(P('M-26 -39 Q-24 -52 -20 -54 M24 -39 Q22 -52 20 -54', 'none', stroke='#c9952e', stroke_width=5, stroke_linecap='butt'))
        b.append(P('M-40 -36 Q0 -46 40 -36', stroke='#6e4524', stroke_width=1.5))
    if seals:
        b.append(P('M-40 -20 L40 -6 M40 -20 L-40 -6', 'none', stroke='#d9c08a', stroke_width=2.6))
        for (cx, cy) in [(-12, -14), (0, -13), (12, -12)]:
            b.append(C(cx, cy, 4.8, '#c8332a', stroke_width=1.4))
    b.append(R(-5, -26, 10, 11, '#e9c46a', rx=2, stroke_width=1.6))
    b.append(C(0, -22, 1.6, '#2a1a10', stroke='none'))
    return INKW(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)), stroke_width=2)


def feather(x, y, s=1, rot=0):
    return INKW(P('M0 0 Q-14 -18 -4 -46 Q14 -34 8 -10 Z', '#b9bcc2'), P('M0 4 Q-2 -22 -2 -42', 'none', stroke='#8f939a', stroke_width=1.2),
                transform='translate(%s %s) rotate(%s) scale(%s)' % (f(x), f(y), f(rot), f(s)), stroke_width=1.6)


def bush(x, y, s=1, col='#4f8a4a'):
    return G(C(0, 0, 9, col), C(-9, 3, 7, col), C(9, 3, 7, col), C(-3, -4, 4, '#7fc06a', stroke='none'), transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)), stroke=OUT, stroke_width=1.2)


def pagoda(x, y, s=1):
    b = []
    for i in range(3):
        w = 26 - i * 5
        yy = -i * 16
        b.append(R(-w / 2 + 2, yy - 12, w - 4, 12, '#efe0bc'))
        b.append(P('M%s %s Q%s %s 0 %s Q%s %s %s %s Z' % (f(-w / 2 - 5), f(yy - 11), f(-w / 4), f(yy - 12), f(yy - 20), f(w / 4), f(yy - 12), f(w / 2 + 5), f(yy - 11)), '#c8483a'))
    b.append(L(0, -52, 0, -62, '#3b2416', 1.6))
    return INKW(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)), stroke_width=1.5)


def sheet_lines(x, y, w, n, col='#8a6a3a', gap=5):
    return ''.join(P('M%s %s q%s -2 %s 0 t%s 0' % (f(x), f(y + i * gap), f(w / 4), f(w / 2), f(w / 2)), 'none', stroke=col, stroke_width=.9, stroke_opacity=.7) for i in range(n))


# ================================================================= 24 (ridisegnata: Genova, la pagina manca)
def scene24(H):
    pre = 'c24_'
    defs = lg(pre + 'wall', [(0, '#b7b6b0', 1), (1, '#8f8e8a', 1)])
    defs += lg(pre + 'win', [(0, '#bfe3f2', 1), (1, '#f6e8c8', 1)])
    b = [R(0, 0, W, H, 'url(#%swall)' % pre)]
    for r in range(8):
        yy = r * 17
        b.append(L(0, yy, W, yy, '#7a7a76', .8, stroke_opacity=.6))
        for c in range(7):
            xx = c * 34 + (17 if r % 2 else 0)
            b.append(L(xx, yy, xx, yy + 17, '#7a7a76', .8, stroke_opacity=.6))
    b.append(R(0, H - 22, W, 22, '#a98a5a'))
    # window with Becco
    b.append(R(150, 12, 52, 62, 'url(#%swin)' % pre, rx=26, **sw(2.5)))
    b.append(L(176, 12, 176, 74, OUT, 2) + L(150, 44, 202, 44, OUT, 2))
    b.append(becco(176, 56, .26, flip=True, wings='down', legs_on=False))
    b.append(scroll_el(160, 66, 22, -20))
    # table
    b.append(R(30, 90, 170, 10, '#8a5a2b', **sw(2)))
    b.append(R(40, 100, 8, H - 100 - 14, '#6e4524', **sw(1.6)) + R(182, 100, 8, H - 100 - 14, '#6e4524', **sw(1.6)))
    # people
    b.append(pers(52, 96, .62, tunic='#6f5a46', hat=None, expr='worry', beard=True, hair='#ecebe8', bag=False, la=(-20, 20), ra=(24, 26)))
    b.append(pers(128, 96, .62, tunic='#7a4fa0', hat='pointy', expr='worry', bag=False, legc='#4a3020', la=(-22, 24), ra=(-8, 34)))
    b.append(R(30, 90, 170, 10, '#8a5a2b', **sw(2)))
    # book closed + loose pages
    b.append(R(78, 76, 34, 14, '#7a2a2a', rx=2, **sw(1.8)) + R(80, 80, 30, 3, '#f6e8c8', **sw(.8)))
    b.append(R(150, 84, 26, 6, '#f6e8c8', **sw(1.2)) + R(155, 81, 26, 6, '#fffaf0', **sw(1.2)))
    b.append(L(118, 68, 126, 62, '#3b2416', 2))
    b.append(qmark(94, 52, 1.1) + qmark(8, 62, .8))
    return H, defs, ''.join(b), 'Marco e Rustichello nella cella: manca una pagina'


# ================================================================= 60 Rustichello
def scene60(H):
    pre = 'c60_'
    defs = lg(pre + 'wall', [(0, '#e8d9b0', 1), (1, '#cdb98a', 1)])
    defs += rg(pre + 'cand', [(0, '#fff3b0', .9), (1, '#fff3b0', 0)])
    b = [R(0, 0, W, H, 'url(#%swall)' % pre)]
    for i in range(5):
        b.append(L(i * 54, 0, i * 54, H, '#b8a470', 1, stroke_opacity=.4))
    # shelf with books
    b.append(R(8, 22, 70, 5, '#8a5a2b', **sw(1.4)))
    for i, col in enumerate(['#7a2a2a', '#2e4a6a', '#5f7a3a', '#a8322a', '#7a4fa0', '#c9952e']):
        b.append(R(12 + i * 11, 6, 9, 16, col, **sw(1)))
    # window
    b.append(R(150, 12, 50, 56, '#bfe3f2', rx=25, **sw(2.2)))
    b.append(L(175, 12, 175, 68, OUT, 1.6))
    # Rustichello behind desk
    b.append(pers(98, 78, 1.15, tunic='#7a4fa0', hat='pointy', expr='worry', bag=False, la=(-26, 30), ra=(30, 30)))
    b.append(R(14, H - 54, W - 28, 12, '#8a5a2b', **sw(2.2)))
    b.append(R(20, H - 42, W - 40, 42, '#6e4524', **sw(2)))
    # open book
    b.append(P('M64 %s L102 %s L140 %s L140 %s L102 %s L64 %s Z' % (f(H - 58), f(H - 52), f(H - 58), f(H - 50), f(H - 44), f(H - 50)), '#fffaf0', **sw(1.8)))
    b.append(L(102, H - 52, 102, H - 44, OUT, 1.4))
    b.append(sheet_lines(68, H - 56, 28, 2, gap=3) + sheet_lines(106, H - 56, 28, 2, gap=3))
    # quill and inkwell
    b.append(P('M146 %s L168 %s' % (f(H - 52), f(H - 84)), 'none', stroke=OUT, stroke_width=3.5, stroke_linecap='round'))
    b.append(P('M146 %s L168 %s' % (f(H - 52), f(H - 84)), 'none', stroke='#fffaf0', stroke_width=1.6, stroke_linecap='round'))
    b.append(R(150, H - 56, 10, 10, '#2a1a10', rx=2, **sw(1.2)))
    # stack of pages with a gap and candle
    b.append(R(26, H - 54, 28, 4, '#fffaf0', **sw(1.1)) + R(28, H - 58, 28, 4, '#f6e8c8', **sw(1.1)) + R(24, H - 62, 28, 4, '#fffaf0', **sw(1.1)))
    b.append(C(178, H - 66, 16, 'url(#%scand)' % pre, stroke='none'))
    b.append(R(174, H - 62, 8, 18, '#fbf1d6', **sw(1.2)) + P('M178 %s q-4 -6 0 -12 q4 6 0 12' % f(H - 62), '#f4b942', **sw(1)))
    b.append(qmark(20, 48, 1.0))
    return H, defs, ''.join(b), 'Rustichello da Pisa'


# ================================================================= 61 enigma: la posta (5 stazioni, 6 tratti)
def scene61(H):
    pre = 'c61_'
    rnd = random.Random(61)
    defs = lg(pre + 'sky', [(0, '#8fc8e8', 1), (1, '#f6ecd0', 1)])
    defs += lg(pre + 'gr', [(0, '#8cba62', 1), (1, '#5f9a50', 1)])
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    b.append(cloud_(40, 20, 1) + cloud_(150, 14, .8))
    for (cx, rx, ry, col) in [(30, 50, 24, '#9ab38a'), (100, 60, 30, '#86a67a'), (180, 55, 24, '#9ab38a')]:
        b.append(E(cx, 66, rx, ry, col, **sw(1)))
    b.append(R(0, 64, W, H - 64, 'url(#%sgr)' % pre))
    b.append(P('M0 64 Q50 58 100 64 T215 62', 'none', stroke=OUT, stroke_width=1.2))
    # field stripes
    for i in range(5):
        b.append(P('M0 %s Q100 %s 215 %s' % (f(126 + i * 6), f(122 + i * 6), f(128 + i * 6)), 'none', stroke='#4f8a40', stroke_width=1, stroke_opacity=.5))
    # road
    b.append(P('M0 102 L215 102 L215 122 L0 122 Z', '#dcbc7e', **sw(1.4)))
    b.append(P('M4 112 L211 112', 'none', stroke='#b8985a', stroke_width=1.2, stroke_dasharray='6 5'))
    x0, x1 = 15, 200
    for k in range(1, 6):
        hx = x0 + (x1 - x0) / 6.0 * k
        b.append(hut(hx, 99, .95))
    b.append(gate(x0, 120, 1.0))
    b.append(gate(x1, 120, 1.0, flip=True))
    for (bx, by, s_) in [(30, 142, .9), (88, 148, 1), (150, 143, .8), (196, 150, 1)]:
        b.append(bush(bx, by, s_))
    b.append(becco(112, 34, .28, wings='up'))
    return H, defs, ''.join(b), 'La strada imperiale con le stazioni di posta'


# ================================================================= 180 risposta
def scene180(H):
    pre = 'c180_'
    defs = lg(pre + 'sky', [(0, '#8fc8e8', 1), (1, '#f6ecd0', 1)])
    defs += lg(pre + 'gr', [(0, '#8cba62', 1), (1, '#5f9a50', 1)])
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    b.append(cloud_(40, 20, 1) + cloud_(170, 26, .7))
    b.append(E(60, 60, 70, 22, '#9ab38a', **sw(1)) + E(170, 60, 60, 20, '#86a67a', **sw(1)))
    b.append(R(0, 58, W, H - 58, 'url(#%sgr)' % pre))
    b.append(P('M0 58 Q50 53 100 58 T215 56', 'none', stroke=OUT, stroke_width=1.2))
    b.append(P('M0 %s L215 %s L215 %s L0 %s Z' % (f(H - 52), f(H - 52), f(H - 24), f(H - 24)), '#dcbc7e', **sw(1.4)))
    b.append(hut(176, H - 50, 1.5))
    b.append(horse(118, H - 46, 1.0))
    b.append(sofia(40, H - 76, .6, expr='happy', ra=(30, -34)))
    b.append(nico(78, H - 66, .6, expr='happy', la=(-26, -30)))
    b.append(bush(14, H - 14, 1) + bush(200, H - 12, 1.1))
    return H, defs, ''.join(b), 'Cinque stazioni, sei tratti'


# ================================================================= 63 luogo: Zayton (hidden 13, 17)
def scene63(H):
    pre = 'c63_'
    rnd = random.Random(63)
    defs = lg(pre + 'sky', [(0, '#7fc0e8', 1), (1, '#fdf0cc', 1)])
    defs += lg(pre + 'sea', [(0, '#5fb4d8', 1), (1, '#2f7fb0', 1)])
    defs += lg(pre + 'pier', [(0, '#b98a52', 1), (1, '#8a5a2b', 1)])
    b = [R(0, 0, W, 78, 'url(#%ssky)' % pre), R(0, 70, W, 50, 'url(#%ssea)' % pre)]
    b.append(cloud_(50, 18, 1) + cloud_(170, 26, .8))
    b.append(E(30, 70, 40, 14, '#7aa670', **sw(1)))
    b.append(ripples(rnd, 18, 2, 205, 74, 112))
    b.append(junk(46, 100, 1.2))
    b.append(pagoda(176, 94, .9))
    for hx in (120, 150, 200):
        b.append(R(hx - 9, 76, 18, 14, '#efe0bc', **sw(1)) + P('M%s 76 Q%s 74 %s 66 Q%s 74 %s 76 Z' % (hx - 12, hx - 6, hx, hx + 6, hx + 12), '#c8483a', **sw(1)))
    # pier
    b.append(P('M0 108 L215 108 L215 %s L0 %s Z' % (f(H), f(H)), 'url(#%spier)' % pre, **sw(1.6)))
    for i in range(1, 7):
        b.append(L(0, 108 + i * 11, W, 108 + i * 11, '#6e4524', 1, stroke_opacity=.7))
    for i in range(0, 8):
        b.append(L(i * 32 + (10 if i % 2 else 0), 108, i * 32 + (10 if i % 2 else 0) + 4, H, '#6e4524', 1, stroke_opacity=.45))
    # crates
    b.append(R(96, 112, 22, 20, '#c79a5d', **sw(1.4)) + L(96, 122, 118, 122, '#8a5a2b', 1) + R(100, 100, 18, 12, '#c79a5d', **sw(1.4)))
    b.append(G(P('M0 0 L22 0 L18 14 L4 14 Z', '#e0cfa0'), C(11, -2, 9, '#e0cfa0'), transform='translate(168 120)', **sw(1.4)))
    # captain with number 13
    b.append(pers(60, 116, .62, tunic='#c8483a', hat='official', expr='dot', bag=False, legc='#2a1a10', robe=True, la=(-26, 22), ra=(30, 8)))
    b.append(hid(60, 130, 13))
    # chest with 17
    b.append(chest(142, 160, .8, seals=True))
    b.append(hid(142, 142, 17))
    b.append(becco(196, 134, .3, flip=True, wings='down', legs_on=True))
    return H, defs, ''.join(b), 'Il porto di Zayton'


# ================================================================= 13 capitano
def scene13(H):
    pre = 'c13_'
    rnd = random.Random(13)
    defs = lg(pre + 'sky', [(0, '#7fc0e8', 1), (1, '#fdf0cc', 1)])
    defs += lg(pre + 'sea', [(0, '#5fb4d8', 1), (1, '#2f7fb0', 1)])
    b = [R(0, 0, W, H * .55, 'url(#%ssky)' % pre), R(0, H * .55, W, H * .45 + 1, 'url(#%ssea)' % pre)]
    b.append(cloud_(40, 20, 1) + cloud_(176, 24, .8))
    b.append(ripples(rnd, 14, 2, 205, H * .6, H - 6))
    b.append(junk(46, H * .55 + 14, 1.1))
    b.append(junk(170, H * .55 + 8, .8))
    b.append(pers(112, 76, 1.3, tunic='#c8483a', hat='official', expr='happy', bag=False, legc='#2a1a10', robe=True, la=(-30, 20), ra=(34, -22)))
    b.append(scroll_el(150, 36, 40, -45))
    return H, defs, ''.join(b), 'Il capitano della flotta'


# ================================================================= 17 oggetto blu: la cassa
def scene17(H):
    pre = 'c17_'
    defs = lg(pre + 'w', [(0, '#d9c29a', 1), (1, '#b89a68', 1)])
    b = [R(0, 0, W, H, 'url(#%sw)' % pre)]
    for i in range(6):
        b.append(L(i * 40, 0, i * 40, H, '#a8895a', 1, stroke_opacity=.5))
    b.append(R(0, H - 30, W, 30, '#a07a48'))
    b.append(G(P('M0 0 L26 0 L22 18 L4 18 Z', '#e0cfa0'), C(13, -3, 11, '#e0cfa0'), transform='translate(24 %s)' % f(H - 44), **sw(1.4)))
    b.append(chest(112, H - 22, 1.25))
    b.append(feather(112, H - 62, 1.1, 8))
    for (sx, sy) in [(24, 24), (190, 30), (176, 12)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'La cassa sigillata'


# ================================================================= 64 enigma: la flotta (8 visibili su 14)
def scene64(H):
    pre = 'c64_'
    rnd = random.Random(64)
    defs = lg(pre + 'sky', [(0, '#7fc0e8', 1), (1, '#fdf0cc', 1)])
    defs += lg(pre + 'sea', [(0, '#5fb4d8', 1), (1, '#2a6fa6', 1)])
    b = [R(0, 0, W, 54, 'url(#%ssky)' % pre), R(0, 48, W, H - 48, 'url(#%ssea)' % pre)]
    b.append(cloud_(40, 16, .9) + cloud_(170, 12, .7))
    b.append(E(20, 50, 46, 14, '#7aa670', **sw(1)) + E(196, 50, 38, 12, '#8aae78', **sw(1)))
    b.append(ripples(rnd, 28, 2, 205, 58, H - 4))
    for k, x in enumerate((32, 82, 132, 182)):
        b.append(junk(x, 88, .8, sail=('#e8b45a' if k % 2 == 0 else '#f0d48a'), sail2=('#c8483a' if k % 2 == 0 else '#d9472f')))
    for k, x in enumerate((30, 80, 130, 180)):
        b.append(junk(x, 136, 1.0, sail=('#f0d48a' if k % 2 == 0 else '#e8b45a'), sail2=('#d9472f' if k % 2 == 0 else '#c8483a')))
    return H, defs, ''.join(b), 'Navi arrivate nel porto'


# ================================================================= 6 risposta
def scene6(H):
    pre = 'c6_'
    rnd = random.Random(6)
    defs = lg(pre + 'sky', [(0, '#7fc0e8', 1), (1, '#fdf0cc', 1)])
    defs += lg(pre + 'sea', [(0, '#5fb4d8', 1), (1, '#2f7fb0', 1)])
    defs += lg(pre + 'pier', [(0, '#b98a52', 1), (1, '#8a5a2b', 1)])
    b = [R(0, 0, W, 60, 'url(#%ssky)' % pre), R(0, 54, W, 50, 'url(#%ssea)' % pre)]
    b.append(cloud_(160, 18, .9))
    b.append(ripples(rnd, 10, 2, 205, 60, 100))
    b.append(junk(172, 90, .9))
    b.append(P('M0 96 L215 96 L215 %s L0 %s Z' % (f(H), f(H)), 'url(#%spier)' % pre, **sw(1.6)))
    for i in range(1, 6):
        b.append(L(0, 96 + i * 11, W, 96 + i * 11, '#6e4524', 1, stroke_opacity=.7))
    b.append(pers(46, 78, .6, tunic='#c8483a', hat='official', expr='happy', bag=False, legc='#2a1a10', robe=True, la=(-24, 18), ra=(30, 6)))
    b.append(scroll_el(86, 92, 30, -10))
    b.append(sofia(124, 80, .56, expr='happy', la=(-24, 16), ra=(26, -4)))
    b.append(nico(158, 84, .56, expr='happy', ra=(30, -30)))
    return H, defs, ''.join(b), 'Il capitano consegna la lettera'


# ================================================================= 21 oggetto rosso: la lettera
def scene21(H):
    pre = 'c21_'
    defs = lg(pre + 'bg', [(0, '#d9c29a', 1), (1, '#b89a68', 1)])
    defs += lg(pre + 'pa', [(0, '#fffaf0', 1), (1, '#f1dfae', 1)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    for i in range(5):
        b.append(L(0, 22 + i * 30, W, 22 + i * 30, '#a8895a', 1, stroke_opacity=.45))
    b.append(E(108, H - 12, 86, 9, '#000000', opacity=.18, stroke='none'))
    # rolled letter
    b.append(R(30, 34, 150, 78, 'url(#%spa)' % pre, rx=6, **sw(2)))
    b.append(E(30, 73, 9, 39, '#e6cf98', **sw(2)) + E(180, 73, 9, 39, '#e6cf98', **sw(2)))
    b.append(E(30, 73, 4, 19, 'none', stroke='#8a6a3a', stroke_width=1.2))
    b.append(sheet_lines(48, 48, 108, 6, gap=6))
    b.append(P('M52 48 q4 -6 8 0 M70 48 q4 -6 8 0', 'none', stroke='#c8332a', stroke_width=1.4))
    # silk ribbon and seal
    b.append(P('M96 112 Q92 128 84 138 L96 132 L100 142 Q102 130 104 112 Z', '#e9a030', **sw(1.4)))
    b.append(P('M112 112 Q120 130 130 138 L120 132 L116 142 Q110 130 108 112 Z', '#d9472f', **sw(1.4)))
    b.append(C(104, 110, 17, '#c8332a', **sw(2)))
    b.append(C(104, 110, 11, 'none', stroke='#f6b0a0', stroke_width=1.6))
    b.append(P('M98 106 L110 106 M98 110 L110 110 M98 114 L110 114 M104 100 L104 120', 'none', stroke='#f6b0a0', stroke_width=1.6))
    for (sx, sy) in [(16, 20), (194, 28), (190, 130)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'La lettera del Gran Khan'


# ================================================================= 38 combinazione: la cassa si apre
def scene38(H):
    pre = 'c38_'
    defs = lg(pre + 'bg', [(0, '#d9c29a', 1), (1, '#b89a68', 1)])
    defs += rg(pre + 'gl', [(0, '#fff6c0', .95), (1, '#fff6c0', 0)])
    defs += lg(pre + 'pa', [(0, '#fffaf0', 1), (1, '#f1dfae', 1)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(R(0, H - 28, W, 28, '#a07a48'))
    b.append(C(104, 78, 70, 'url(#%sgl)' % pre))
    # open chest: lid back
    b.append(INKW(P('M-38 -36 Q-40 -74 0 -78 Q40 -74 38 -36 Z', '#b07a3a'), P('M-30 -40 Q-30 -64 -24 -70', 'none', stroke='#c9952e', stroke_width=5), transform='translate(104 %s)' % f(H - 24), stroke_width=2))
    b.append(chest(104, H - 20, 1.1, open_=True, seals=False))
    # page rising from the chest with dotted route
    b.append(G(R(-22, -64, 44, 56, 'url(#%spa)' % pre, **sw(1.6)), P('M-14 -26 Q-4 -54 8 -36 T16 -52', 'none', stroke='#a8322a', stroke_width=1.6, stroke_dasharray='3 3'), sheet_lines(-14, -20, 28, 3, gap=5), transform='translate(104 %s) rotate(-6)' % f(H - 62)))
    b.append(feather(150, H - 30, 1.0, 20))
    # opened letter with red seal on the ground
    b.append(R(20, H - 26, 40, 14, 'url(#%spa)' % pre, rx=2, **sw(1.6)) + C(40, H - 19, 6, '#c8332a', **sw(1.4)))
    b.append(becco(176, H - 40, .34, flip=False, wings='down', legs_on=True))
    for (sx, sy) in [(30, 24), (190, 22), (60, 70), (160, 50)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'La cassa si apre'


# ================================================================= 70 finale: Venezia 1295
def scene70(H):
    pre = 'c70_'
    rnd = random.Random(70)
    defs = lg(pre + 'sky', [(0, '#8aa6d8', 1), (.5, '#f3c8b0', 1), (1, '#fff0c8', 1)])
    defs += lg(pre + 'sea', [(0, '#5fb4d8', 1), (1, '#2f7fb0', 1)])
    b = [R(0, 0, W, 70, 'url(#%ssky)' % pre), R(0, 62, W, 60, 'url(#%ssea)' % pre)]
    b.append(cloud_(160, 16, .8) + cloud_(40, 26, .7))
    # houses and bell tower across the water
    for (hx, hw, col, rc) in [(2, 34, '#f1d8b0', '#c8683f'), (38, 28, '#e8b894', '#b9503a'), (68, 30, '#f3e6c4', '#c8683f'), (150, 34, '#efc7a0', '#b9503a'), (186, 32, '#f1d8b0', '#c8683f')]:
        b.append(R(hx, 46, hw, 20, col, **sw(1)) + P('M%s 46 L%s 40 L%s 46 Z' % (hx - 1, hx + hw / 2, hx + hw + 1), rc, **sw(1)))
        for wx in range(int(hx + 5), int(hx + hw - 6), 9):
            b.append(R(wx, 52, 4, 7, '#6a4a2a', rx=2, stroke='none'))
    b.append(R(112, 18, 12, 48, '#e8d5b0', **sw(1.2)) + P('M110 18 L118 4 L126 18 Z', '#b9503a', **sw(1.2)) + R(114, 24, 8, 8, '#6a4a2a', rx=1, stroke='none'))
    b.append(ripples(rnd, 12, 2, 205, 70, 96))
    # quay
    b.append(R(0, 98, W, H - 98, '#cdbf9f', **sw(1.6)))
    for i in range(0, 8):
        b.append(L(i * 30, 98, i * 30, H, '#a89874', 1, stroke_opacity=.7))
    b.append(L(0, 114, W, 114, '#a89874', 1, stroke_opacity=.7))
    # the three Polo, travel worn
    b.append(pers(26, 80, .5, tunic='#6a7a8a', hat='cap', expr='happy', beard=False, la=(-26, 10), ra=(26, -30), legc='#7a4a3a'))
    b.append(pers(54, 82, .5, tunic='#7a6a56', hat=None, expr='happy', beard=True, hair='#ecebe8', la=(-26, 10), ra=(26, 6), legc='#5a4a3a'))
    b.append(pers(82, 80, .5, tunic='#5a6e8a', hat=None, expr='happy', beard=True, hair='#cfcfd0', la=(-26, 10), ra=(-4, 6), legc='#5a4a3a'))
    # our heroes
    b.append(sofia(128, 76, .46, expr='happy', ra=(30, -34), la=(-22, 12)))
    b.append(nico(156, 80, .46, expr='happy', la=(-26, -30), ra=(24, 12)))
    b.append(toni(184, 82, .46, expr='happy', la=(-26, -30), ra=(26, -30)))
    b.append(leo(106, 52, .34, wing='small', mouth='smile'))
    b.append(becco(206, 100, .24, flip=False, wings='down', legs_on=True))
    for (sx, sy) in [(16, 24), (140, 24), (96, 20)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'I Polo tornano a Venezia'


# typ, title, scene, strip
CARDS = {
    '24': ('RISPOSTA', 'IL LIBRO È FATTO', scene24, 'Risposta a: IL LIBRO DI MARCO'),
    '60': ('PERSONAGGIO', 'RUSTICHELLO DA PISA', scene60, None),
    '61': ('ENIGMA', 'LA POSTA DEL KHAN', scene61, None),
    '180': ('RISPOSTA', 'GIUSTO!', scene180, None),
    '63': ('LUOGO', 'IL PORTO DI ZAYTON', scene63, None),
    '13': ('PERSONAGGIO', 'IL CAPITANO', scene13, None),
    '17': ('OGGETTO BLU', 'LA CASSA SIGILLATA', scene17, None),
    '64': ('ENIGMA', 'LA FLOTTA DELLA PRINCIPESSA', scene64, None),
    '6': ('RISPOSTA', 'GIUSTO!', scene6, None),
    '21': ('OGGETTO ROSSO', 'LA LETTERA DEL KHAN', scene21, None),
    '38': ('COMBINAZIONE', 'LA CASSA SI APRE', scene38, 'Combinazione: LETTERA + CASSA'),
    '70': ('RISPOSTA', 'A CASA, A VENEZIA!', scene70, None),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    only = [k for k in Hs if k == 'only'] and Hs['only'].split(',')
    out = {}
    for n, (typ, title, fn, strip) in CARDS.items():
        if only and n not in only:
            continue
        H = float(Hs.get(n, 150))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=strip)
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        nums = re.findall(r'<text[^>]*>(\d+)</text>', art)
        assert nums == (['13', '17'] if n == '63' else []), (n, nums)
        out[n] = html
    if only:
        old = json.load(open(HERE + '/../ep8a_new.json')) if os.path.exists(HERE + '/../ep8a_new.json') else {}
        old.update(out); out = old
    json.dump(out, open(HERE + '/../ep8a_new.json', 'w'), ensure_ascii=False)
    print('written', list(out))
