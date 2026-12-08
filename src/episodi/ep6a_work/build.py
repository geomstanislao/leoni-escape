import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../ep9a_work')
import build as B9
from build import lg, rg, sw, ripples, galley_side, hull_defs
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, leo, toni, becco
from common import card_front, svg, hid

W = 215
TEXTS = json.load(open(HERE + '/../ep6a_new_texts.json'))


def bricks(x, y, w, h, c1='#b8613f', c2='#8f4529', rh=9, bw=18, seed=1):
    rnd = random.Random(seed)
    o = [R(x, y, w, h, c1)]
    r = 0
    yy = y
    while yy < y + h:
        o.append(L(x, yy, x + w, yy, c2, .7, stroke_opacity=.7))
        off = (bw / 2) if r % 2 else 0
        xx = x - off
        while xx < x + w:
            if xx > x:
                o.append(L(xx, yy, xx, min(yy + rh, y + h), c2, .6, stroke_opacity=.6))
            xx += bw
        yy += rh
        r += 1
    return G(*o)


def barrel(x, y, s=1, col='#9a6a3a'):
    return G(E(0, 0, 11, 14, col, **sw(1.1)), E(0, -12, 9, 3.2, '#c79a5d', **sw(.8)),
             P('M-10.5 -4 Q0 -1 10.5 -4 M-10.5 5 Q0 8 10.5 5', 'none', stroke='#3b2416', stroke_width=1.6),
             transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def coil(x, y, r, col='#d9b878'):
    b = [E(x, y, r, r * .55, col, **sw(1))]
    for k in (.75, .5, .25):
        b.append(E(x, y, r * k, r * .55 * k, 'none', stroke='#9a7a3c', stroke_width=1.1))
    b.append(E(x, y, r * .12, r * .08, '#6a4a22', stroke='none'))
    return G(*b)


def roll(x, y, w, h, col='#f6ecd0'):
    """rolled sail lying horizontally: body + end disc"""
    return G(R(x, y, w, h, col, rx=h / 2, **sw(1.2)),
             P('M%s %s L%s %s M%s %s L%s %s' % (f(x + 6), f(y + 2), f(x + 6), f(y + h - 2), f(x + w - 8), f(y + 2), f(x + w - 8), f(y + h - 2)), 'none', stroke='#8a5a2b', stroke_width=1.6),
             E(x + w - 1, y + h / 2, 2.6, h / 2 - .6, '#e6d3a0', **sw(.9)))


def oar(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a), math.cos(a)
    bx, by = x2 - (x2 - x1) * .0, y2
    return G(L(x1, y1, x2, y2, '#6b4426', 2.2),
             P('M%s %s L%s %s L%s %s L%s %s Z' % (f(x2), f(y2), f(x2 + nx * 3.4), f(y2 + ny * 3.4), f(x2 + (x2 - x1) * .12 + nx * 3.4), f(y2 + (y2 - y1) * .12 + ny * 3.4), f(x2 + (x2 - x1) * .12 - nx * 3.4), f(y2 + (y2 - y1) * .12 - ny * 3.4)), '#a87a4a', **sw(.8)))


def planks(x, y, w, h, c1='#b78856', c2='#8a5f36', ph=12, seed=3):
    o = [R(x, y, w, h, c1)]
    yy = y
    while yy < y + h:
        o.append(L(x, yy, x + w, yy, c2, .9))
        yy += ph
    rnd = random.Random(seed)
    for _ in range(int(w * h / 900)):
        px = rnd.uniform(x, x + w); py = rnd.uniform(y, y + h)
        o.append(L(px, py, px + rnd.uniform(6, 14), py, c2, .6, stroke_opacity=.55))
    return G(*o)


# =============================================================== 80
def scene80(H):
    pre = 'c80_'
    defs = lg(pre + 'beam', [(0, '#fff6c0', .55), (1, '#fff6c0', 0)])
    fl = 128
    b = [bricks(0, 0, W, fl, '#c88a5c', '#9a5f38', seed=8)]
    # beams and window
    b.append(R(0, 0, W, 10, '#6b4426', **sw(1)))
    b.append(R(88, 16, 40, 44, '#9fd0e8', **sw(1.6)))
    b.append(L(108, 16, 108, 60, OUT, 1.4)); b.append(L(88, 38, 128, 38, OUT, 1.4))
    b.append(P('M88 60 L128 60 L170 fl L60 fl Z'.replace('fl', str(fl)), 'url(#%sbeam)' % pre, stroke='none'))
    b.append(planks(0, fl, W, H - fl, '#b78856', '#8a5f36', 11, 5))
    # shelves left
    for sy in (58, 96):
        b.append(R(2, sy, 92, 5, '#6b4426', **sw(1)))
        b.append(L(14, sy + 5, 14, sy + 14, '#6b4426', 3)); b.append(L(82, sy + 5, 82, sy + 14, '#6b4426', 3))
    # upper shelf: rolled sails and rope coils
    b.append(roll(8, 42, 36, 16))
    b.append(roll(10, 28, 32, 14, '#efe2bd'))
    b.append(coil(60, 52, 12)); b.append(coil(80, 52, 10, '#c9a665'))
    # lower shelf
    b.append(roll(6, 80, 38, 16, '#f2e6c4'))
    b.append(roll(48, 82, 40, 14, '#efe2bd'))
    b.append(barrel(14, 124, .8)) if False else None
    # oars leaning on wall (middle-right)
    for i, ox in enumerate((124, 134, 144)):
        b.append(oar(ox, 30 + i * 2, ox - 24 + i * 4, fl - 6))
    # tall mast on the right
    b.append(P('M162 4 L176 4 L178 %d L160 %d Z' % (fl + 6, fl + 6), '#c79a5d', **sw(1.6)))
    b.append(L(168, 4, 169, fl + 4, '#8a5f36', .9))
    for ry in (30, 60, 92):
        b.append(R(160.5, ry, 17, 3.2, '#3b2416', rx=1))
    b.append(R(155, fl + 4, 28, 6, '#8a5f36', **sw(1.2)))
    # barrel + crates
    b.append(barrel(196, 114, 1.0))
    b.append(R(184, 118, 26, 16, '#a87a4a', **sw(1.2)))
    # floor shadows
    b.append(E(104, H - 6, 90, 5, '#3a2410', opacity=.18, stroke='none'))
    # characters
    b.append(sofia(40, 118, .5, expr='happy', look=1))
    b.append(toni(76, 118, .5, expr='dot'))
    b.append(becco(130, 114, .42, wings='down'))
    # hidden numbers: on rolled sail (17) and on mast (30)
    b.append(hid(26, 50, 17))
    b.append(hid(169, 76, 30))
    return H, defs, ''.join(b), 'Il magazzino dell\'Arsenale'


# =============================================================== 17  (sail)
def scene17(H):
    pre = 'c17_'
    defs = lg(pre + 'sail', [(0, '#fffaf0', 1), (1, '#eadbb4', 1)], 0, 0, 1, 1)
    b = [planks(0, 0, W, H, '#b78856', '#8a5f36', 14, 17)]
    b.append(P('M16 %s L202 %s L148 18 Z' % (f(H - 14), f(H - 8)), '#3a2410', opacity=.25, stroke='none', transform='translate(5 6)'))
    b.append(P('M16 %s L202 %s L148 18 Z' % (f(H - 14), f(H - 8)), 'url(#%ssail)' % pre, **sw(2)))
    # seams parallel to the bottom edge
    for k in range(1, 6):
        t = k / 6.0
        x1 = 16 + (148 - 16) * t; y1 = (H - 14) + (18 - (H - 14)) * t
        x2 = 202 + (148 - 202) * t; y2 = (H - 8) + (18 - (H - 8)) * t
        b.append(L(x1, y1, x2, y2, '#c9b27a', 1.1))
    # patches
    b.append(P('M70 %s L96 %s L92 %s L66 %s Z' % (f(H - 40), f(H - 42), f(H - 62), f(H - 58)), '#e2c98a', stroke='#b89a5a', stroke_width=.9))
    # red stripe near the edge (red object)
    b.append(P('M30 %s L190 %s L184 %s L36 %s Z' % (f(H - 28), f(H - 24), f(H - 34), f(H - 38)), '#d9472f', opacity=.9, stroke='none'))
    # yard (spar) along upper-left edge
    b.append(P('M8 %s L152 10' % f(H - 10), 'none', stroke=OUT, stroke_width=7, stroke_linecap='round'))
    b.append(P('M8 %s L152 10' % f(H - 10), 'none', stroke='#c79a5d', stroke_width=4.4, stroke_linecap='round'))
    # ties
    for k in (.25, .5, .75):
        x = 8 + 144 * k; y = (H - 10) + (10 - (H - 10)) * k
        b.append(C(x, y, 3.4, '#d9b878', **sw(1)))
    # sparkles
    for (sx, sy) in [(176, 36), (30, 24), (196, 98)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'Una vela triangolare'


# =============================================================== 30  (mast)
def scene30(H):
    pre = 'c30_'
    defs = lg(pre + 'sky', [(0, '#9fd0ee', 1), (1, '#dff0f6', 1)])
    defs += lg(pre + 'mast', [(0, '#a8763c', 1), (.5, '#d9a45e', 1), (1, '#8a5a2b', 1)], 0, 0, 1, 0)
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    b.append(G(E(0, 0, 30, 6, '#ffffff', opacity=.8), E(14, -4, 18, 5, '#ffffff', opacity=.8), transform='translate(40 24)'))
    b.append(G(E(0, 0, 26, 5, '#ffffff', opacity=.8), E(-12, -4, 14, 4, '#ffffff', opacity=.8), transform='translate(170 40)'))
    # water + deck
    b.append(R(0, H - 44, W, 44, '#4f9fc4'))
    b.append(ripples(random.Random(5), 10, 2, 205, H - 40, H - 4))
    b.append(P('M20 %s L195 %s L184 %s L32 %s Z' % (f(H - 34), f(H - 34), f(H - 14), f(H - 14)), '#a87a4a', **sw(1.8)))
    b.append(L(28, H - 24, 188, H - 24, '#6b4426', 1))
    # shrouds (ropes)
    mx = 108
    for (ex, ey) in [(34, H - 32), (60, H - 32), (156, H - 32), (182, H - 32)]:
        b.append(L(mx, 22, ex, ey, '#e6d3a0', 1.6))
        b.append(L(mx, 22, ex, ey, '#8a6a30', .5))
    # mast
    b.append(R(mx - 5, 6, 10, H - 34 - 6, 'url(#%smast)' % pre, **sw(1.6)))
    b.append(R(mx - 9, 4, 18, 5, '#6b4426', rx=2, **sw(1.2)))
    for ry in (40, 70, 100):
        b.append(R(mx - 6.5, ry, 13, 3.4, '#3b2416', rx=1.4))
    # block and pulley
    b.append(C(mx + 12, 40, 5, '#d9b25a', **sw(1.3)))
    b.append(L(mx + 5, 40, mx + 12, 40, OUT, 1.2))
    b.append(P('M%s 45 Q%s 80 %s %s' % (mx + 12, mx + 22, mx + 10, H - 36), 'none', stroke='#e6d3a0', stroke_width=2))
    # flag small, blue
    b.append(P('M%s 8 L%s 12 L%s 18 Z' % (mx + 4, mx + 24, mx + 4), '#2f5fb0', **sw(1.2)))
    # base block
    b.append(R(mx - 14, H - 40, 28, 10, '#6b4426', rx=2, **sw(1.4)))
    # Nico beside
    b.append(nico(52, H - 54, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(toni(168, H - 54, .5, expr='dot'))
    return H, defs, ''.join(b), 'Un albero maestro'


# =============================================================== 47 combo
def scene47(H):
    pre = 'c47_'
    hz = 64
    defs = lg(pre + 'sky', [(0, '#7fb6e0', 1), (.6, '#cfe6f2', 1), (1, '#fff0c8', 1)])
    defs += lg(pre + 'sea', [(0, '#5aa9cc', 1), (1, '#2f78a8', 1)])
    defs += hull_defs(pre)
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    # arsenal wall
    b.append(bricks(0, hz - 18, W, 20, '#b8613f', '#8f4529', seed=47))
    for k in range(9):
        b.append(R(k * 25 + 2, hz - 25, 12, 8, '#b8613f', **sw(.8)))
    b.append(P('M170 %s l0 -14 q10 -10 20 0 l0 14 Z' % (hz + 2), '#3a2a20', **sw(1.2)))
    b.append(ripples(random.Random(47), 22, 2, 205, hz + 4, H - 4))
    gx, gy, gs = 128, hz + 78, 1.0
    b.append(galley_side(gx, gy, gs, pre, flag=True, oars=True, sail=True))
    dk = gy - 18 * gs
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(gx - 40 * gs), f(gy - 14 * gs), f(gx + 44 * gs), f(gy - 14 * gs), f(gx + 44 * gs), f(gy + 2 * gs), f(gx - 40 * gs), f(gy + 2 * gs)), 'url(#%shull)' % pre, stroke='none'))
    b.append(L(gx - 40 * gs, gy - 14 * gs, gx + 44 * gs, gy - 14 * gs, OUT, 1.8))
    for i in range(8):
        b.append(C(gx - 34 * gs + i * 10 * gs, gy - 6 * gs, 2, '#2a1a10', stroke='none'))
    b.append(L(gx - 40 * gs, gy - 9 * gs, gx + 44 * gs, gy - 9 * gs, '#e9c46a', 1.6))
    b.append(P('M0 %s L60 %s L54 %s L0 %s Z' % (hz + 44, hz + 44, H, H), '#d9c7a0', **sw(1.5)))
    b.append(nico(16, hz + 58, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(40, hz + 60, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(leo(84, 40, .4, wing='small'))
    return H, defs, ''.join(b), 'La galea armata'


# =============================================================== 81 enigma (print of arrival)
def boat(x, y, flag, s=1.0):
    cols = {'r': '#d62d20', 'b': '#2457b8', 'y': '#f0c030'}
    b = [E(0, 5, 17, 2.4, '#0b2a4a', opacity=.25, stroke='none')]
    b.append(P('M-16 -2 L16 -2 Q13 6 8 6 L-8 6 Q-13 6 -16 -2 Z', '#8a5a34', **sw(1)))
    b.append(L(-14, 0.5, 14, 0.5, '#e9c46a', 1))
    b.append(P('M-8 -2 L-6 -9 L6 -9 L8 -2 Z', '#f4e8c8', **sw(.9)))
    b.append(L(-3, -9, -3, -2, '#c9b27a', .8)); b.append(L(3, -9, 3, -2, '#c9b27a', .8))
    b.append(L(0, -9, 0, -23, OUT, 1.3))
    b.append(P('M0 -23 L15 -19.5 L0 -16 Z', cols[flag], **sw(1)))
    b.append(C(0, -24, 1.4, '#e9c46a', stroke=OUT, stroke_width=.6))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def arch_small(x, yb, w, h):
    st = '#efe2c4'
    b = [R(x, yb - h, w, h, st, **sw(1.2))]
    # three openings
    aw = w * .2
    for cx_, ah in ((x + w * .2, h * .5), (x + w * .5, h * .66), (x + w * .8, h * .5)):
        b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (f(cx_ - aw / 2), f(yb), f(cx_ - aw / 2), f(yb - ah + aw / 2), f(cx_), f(yb - ah - aw / 4), f(cx_ + aw / 2), f(yb - ah + aw / 2), f(cx_ + aw / 2), f(yb)), '#6fa7c4', **sw(1)))
    b.append(P('M%s %s L%s %s L%s %s Z' % (f(x - 2), f(yb - h), f(x + w / 2), f(yb - h - h * .22), f(x + w + 2), f(yb - h)), '#d8c598', **sw(1.2)))
    b.append(R(x - 2, yb - h - 3, w + 4, 4, '#d8c598', **sw(1)))
    return G(*b)


def scene81(H):
    pre = 'c81_'
    defs = lg(pre + 'p', [(0, '#f3e4bb', 1), (1, '#e3cd96', 1)])
    defs += lg(pre + 'sea', [(0, '#79bdd0', 1), (1, '#4f9fb8', 1)])
    b = [R(0, 0, W, H, 'url(#%sp)' % pre)]
    b.append(R(5, 5, W - 10, H - 10, 'url(#%ssea)' % pre, rx=4, stroke='#8a5a2b', stroke_width=2))
    b.append(R(5, 5, W - 10, 52, '#f6e6c0', rx=4, opacity=.9))
    b.append(R(5, 53, W - 10, 5, '#e8cf94', stroke='none'))
    # skyline cloud
    b.append(G(E(0, 0, 20, 4, '#ffffff'), E(8, -3, 12, 3.4, '#ffffff'), opacity=.9, transform='translate(150 22)'))
    b.append(arch_small(14, 58, 46, 32))
    b.append(R(66, 36, 34, 22, '#e9d7aa', **sw(1)))
    for k in range(4):
        b.append(R(69 + k * 8, 40, 5, 18, '#c9a96a', **sw(.6)))
    b.append(P('M63 36 L83 24 L103 36 Z', '#c8683f', **sw(1)))
    b.append(ripples(random.Random(81), 22, 8, 205, 62, H - 8, '#ffffff', .5))
    row1 = ['r', 'b', 'y', 'b', 'r']
    row2 = ['b', 'b', 'r', 'y', 'b']
    for i, fl in enumerate(row1):
        b.append(boat(30 + i * 40, 98, fl))
    for i, fl in enumerate(row2):
        b.append(boat(44 + i * 36, 142, fl, 1.04))
    return H, defs, ''.join(b), 'Una stampa antica con le barche del corteo'


# =============================================================== 35 answer
def scene35(H):
    pre = 'c35_'
    defs = lg(pre + 'sky', [(0, '#8fc8ec', 1), (1, '#fdf1cc', 1)])
    defs += lg(pre + 'sea', [(0, '#6bb4cf', 1), (1, '#3f8fb0', 1)])
    hz = 92
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%ssea)' % pre)]
    b.append(G(E(0, 0, 28, 5, '#ffffff'), E(10, -4, 16, 4, '#ffffff'), opacity=.9, transform='translate(40 22)'))
    b.append(ripples(random.Random(35), 14, 2, 205, hz + 6, H - 4))
    # big arch
    st = '#efe2c4'; sh = '#d4c196'
    ax, aw, ah, yb = 44, 128, 70, hz + 2
    b.append(R(ax, yb - ah, aw, ah, st, **sw(1.6)))
    for (cx_, w_, h_) in ((ax + 26, 22, 38), (ax + 64, 28, 50), (ax + 102, 22, 38)):
        b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (f(cx_ - w_ / 2), f(yb), f(cx_ - w_ / 2), f(yb - h_ + w_ / 2), f(cx_), f(yb - h_ - w_ / 4), f(cx_ + w_ / 2), f(yb - h_ + w_ / 2), f(cx_ + w_ / 2), f(yb)), '#8cc4d8', **sw(1.3)))
    for cx_ in (ax + 8, ax + 42, ax + 86, ax + 120):
        b.append(R(cx_ - 3.5, yb - ah + 8, 7, ah - 8, sh, **sw(1)))
        b.append(R(cx_ - 5, yb - ah + 4, 10, 5, st, **sw(1)))
    b.append(P('M%s %s L%s %s L%s %s Z' % (f(ax - 4), f(yb - ah), f(ax + aw / 2), f(yb - ah - 24), f(ax + aw + 4), f(yb - ah)), '#d8c598', **sw(1.5)))
    b.append(R(ax - 4, yb - ah - 4, aw + 8, 6, '#d8c598', **sw(1.2)))
    b.append(B9.lion(ax + aw / 2, yb - ah - 11, .6))
    for fx in (ax + 6, ax + aw - 6):
        b.append(L(fx, yb - ah - 4, fx, yb - ah - 28, OUT, 1.6))
        b.append(P('M%s %s L%s %s L%s %s Z' % (f(fx), f(yb - ah - 28), f(fx + 14), f(yb - ah - 24), f(fx), f(yb - ah - 20)), '#d62d20' if fx < 100 else '#2457b8', **sw(1)))
    # jetty
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (ax + 30, yb, ax + 98, yb, ax + 118, H - 3, ax + 10, H - 3), '#b78856', **sw(1.5)))
    for k in range(1, 5):
        yy = yb + k * (H - 3 - yb) / 5.0
        b.append(L(ax + 30 - k * 4, yy, ax + 98 + k * 4, yy, '#8a5f36', .9))
    b.append(nico(26, H - 44, .5, expr='happy', ra=(30, -34)))
    b.append(sofia(190, H - 44, .5, expr='happy', la=(-30, -34)))
    b.append(leo(108, H - 56, .4, wing='small'))
    return H, defs, ''.join(b), 'L\'arco di trionfo al Lido'


# =============================================================== 84 banquet hall
def gold_fig(x, y, s=1.0):
    return G(C(0, -13, 3.2, '#f6d56a', **sw(.9)), P('M-4 0 L-2.4 -9.4 L2.4 -9.4 L4 0 Z', '#e9b83a', **sw(.9)), R(-4.6, -1, 9.2, 2, '#d99a2b', stroke='none'),
             transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def tiger(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return G(E(0, -6, 10, 5.4, '#f0a232', **sw(.9)), C(10, -9, 4.6, '#f0a232', **sw(.9)),
             P('M7 -13 l2 -3.4 l2 3 M11 -13 l2 -3 l1.6 3.6', '#f0a232', **sw(.8)),
             R(-7, -2, 3, 6, '#f0a232', **sw(.8)), R(5, -2, 3, 6, '#f0a232', **sw(.8)),
             P('M-5 -10 l1.6 5 M0 -11 l1.6 6 M5 -11 l1.4 5', 'none', stroke='#3b2416', stroke_width=1),
             P('M-10 -6 q-6 -2 -6 -9', 'none', stroke='#f0a232', stroke_width=2.4, stroke_linecap='round'),
             transform='translate(%s %s) scale(%s %s)' % (f(x), f(y), f(sx), f(s)))


def scene84(H):
    pre = 'c84_'
    defs = lg(pre + 'wall', [(0, '#e8d6b0', 1), (1, '#d7bf8c', 1)])
    fl = 104
    b = [R(0, 0, W, fl, 'url(#%swall)' % pre)]
    # gothic windows
    b = [R(0, 0, W, fl, 'url(#%swall)' % pre)]
    for cx_ in (30, 107, 184):
        b.append(P('M%s 74 L%s 26 Q%s 8 %s 4 Q%s 8 %s 26 L%s 74 Z' % (cx_ - 14, cx_ - 14, cx_ - 14, cx_, cx_ + 14, cx_ + 14, cx_ + 14), '#9fd0e8', **sw(1.6)))
        b.append(L(cx_, 8, cx_, 74, OUT, 1.2))
        b.append(C(cx_, 28, 5, 'none', stroke=OUT, stroke_width=1.1))
    # checker floor
    b.append(R(0, fl, W, H - fl, '#d9c7a0'))
    for r_ in range(4):
        for c_ in range(12):
            if (r_ + c_) % 2:
                b.append(R(c_ * 18, fl + r_ * 14, 18, 14, '#b8a070', opacity=.5))
    # long table
    b.append(R(8, fl - 22, W - 16, 10, '#fdf8ee', **sw(1.5)))
    b.append(P('M8 %s L%s %s L%s %s L%s %s Z' % (fl - 12, W - 8, fl - 12, W - 14, fl + 30, 14, fl + 30), '#fdf8ee', **sw(1.5)))
    for k in range(7):
        b.append(P('M%s %s l2 6 l2 -6' % (22 + k * 28, fl + 28), 'none', stroke='#d9b25a', stroke_width=1.4))
    # centerpiece: queen between two tigers
    b.append(tiger(66, fl - 22, 1.1))
    b.append(tiger(150, fl - 22, 1.1, True))
    b.append(G(P('M-9 0 L-5 -22 L5 -22 L9 0 Z', '#f2c54a', **sw(1.2)), C(0, -29, 6, '#f6d56a', **sw(1.2)),
               P('M-6 -34 l2 -5 l2 3 l2 -4 l2 4 l2 -3 l2 5 Z', '#f6d56a', **sw(1)), R(-12, -2, 24, 4, '#d99a2b', **sw(1)),
               transform='translate(108 %s)' % (fl - 22)))
    # rows of figurines along the table
    for k, fx in enumerate(range(22, 200, 13)):
        if 52 < fx < 164:
            continue
        b.append(gold_fig(fx, fl - 22, 1.0))
    # candles
    for cx_ in (40, 176):
        b.append(R(cx_ - 2, fl - 40, 4, 18, '#fff6d8', **sw(.9)))
        b.append(P('M%s %s q-3 -5 0 -9 q3 4 0 9' % (cx_, fl - 40), '#f6a02a', **sw(.7)))
    b.append(becco(186, fl + 8, .42, wings='down'))
    b.append(nico(28, fl + 10, .5, expr='dot', look=1))
    b.append(sofia(58, fl + 12, .5, expr='happy'))
    return H, defs, ''.join(b), 'Il banchetto a Palazzo Ducale'


# =============================================================== 88 enigma (trays)
def scene88(H):
    pre = 'c88_'
    defs = lg(pre + 'cloth', [(0, '#fdf8ee', 1), (1, '#efe2c4', 1)])
    defs += lg(pre + 'tray', [(0, '#e8e8ee', 1), (1, '#b9bcc8', 1)])
    b = [R(0, 0, W, H, 'url(#%scloth)' % pre)]
    b.append(R(4, 4, W - 8, H - 8, 'none', stroke='#d9b25a', stroke_width=2, rx=3, stroke_dasharray='6 3'))
    tw, th = 90, 48
    xs = (10, 115)
    ys = (7, 59)
    for ri, ty in enumerate(ys):
        for ci, tx_ in enumerate(xs):
            b.append(R(tx_ + 2, ty + 3, tw, th, '#3a2410', opacity=.2, rx=8, stroke='none'))
            b.append(R(tx_, ty, tw, th, 'url(#%stray)' % pre, rx=8, **sw(1.5)))
            empt = {(0, 1): [4], (1, 0): [1, 5]}.get((ri, ci), [])
            k = 0
            for rr in range(2):
                for cc in range(3):
                    cx_ = tx_ + 16 + cc * 29
                    cy = ty + 13 + rr * 22
                    b.append(C(cx_, cy, 9.5, '#cfd2dc', stroke='#8d9097', stroke_width=.9))
                    if k in empt:
                        for (dx, dy) in ((-4, 3), (3, 4), (5, -2), (-2, -4)):
                            b.append(C(cx_ + dx, cy + dy, 1.1, '#ffffff', stroke='#c9b27a', stroke_width=.4))
                        b.append(P('M%s %s l2 -4 l2 4 M%s %s l2 -4 l2 4' % (cx_ - 5, cy + 4, cx_ + 1, cy - 1), 'none', stroke='#8a8a92', stroke_width=.8))
                    else:
                        b.append(gold_fig(cx_, cy + 6, 1.1))
                    k += 1
    b.append(becco(108, H - 22, .3, wings='down'))
    return H, defs, ''.join(b), 'Quattro vassoi di statuine di zucchero'


# =============================================================== 21 final
def scene21(H):
    pre = 'c21_'
    hz = 90
    defs = lg(pre + 'wall', [(0, '#f0dfb8', 1), (1, '#d9c28e', 1)])
    defs += lg(pre + 'sea', [(0, '#79bdd8', 1), (1, '#3f8fb0', 1)])
    defs += lg(pre + 'sky', [(0, '#9fd0ee', 1), (1, '#fde8b8', 1)])
    defs += hull_defs(pre)
    b = [R(0, 0, W, hz + 14, 'url(#%swall)' % pre)]
    # big window with the galley outside
    b.append(R(62, 10, 92, 64, 'url(#%ssky)' % pre, **sw(2)))
    b.append(R(62, 52, 92, 22, 'url(#%ssea)' % pre))
    b.append(galley_side(108, 66, .3, pre, flag=True, oars=True, sail=True))
    b.append(R(62, 10, 92, 64, 'none', **sw(2.4)))
    b.append(L(108, 10, 108, 74, OUT, 1.6)); b.append(L(62, 42, 154, 42, OUT, 1.6))
    # curtains
    b.append(P('M52 6 L68 6 L66 80 L50 80 Z', '#b8402f', **sw(1.4)))
    b.append(P('M148 6 L164 6 L166 80 L150 80 Z', '#b8402f', **sw(1.4)))
    # floor
    b.append(R(0, hz + 14, W, H - hz - 14, '#d9c7a0'))
    for r_ in range(3):
        for c_ in range(12):
            if (r_ + c_) % 2:
                b.append(R(c_ * 18, hz + 14 + r_ * 14, 18, 14, '#b8a070', opacity=.5))
    # table
    ty = hz + 12
    b.append(R(4, ty, W - 8, 8, '#fdf8ee', **sw(1.5)))
    b.append(P('M4 %s L%s %s L%s %s L14 %s Z' % (ty + 8, W - 4, ty + 8, W - 14, H, H), '#fdf8ee', **sw(1.5)))
    for fx in (30, 44, 58, 158, 172, 186):
        b.append(gold_fig(fx, ty, 1.1))
    b.append(tiger(86, ty, .9)); b.append(tiger(130, ty, .9, True))
    b.append(G(P('M-7 0 L-4 -17 L4 -17 L7 0 Z', '#f2c54a', **sw(1)), C(0, -22, 4.6, '#f6d56a', **sw(1)), transform='translate(108 %s)' % ty))
    # characters raising cups
    b.append(nico(26, H - 46, .5, expr='happy', ra=(34, -40)))
    b.append(sofia(62, H - 46, .5, expr='happy', la=(-34, -40)))
    b.append(toni(150, H - 46, .5, expr='happy'))
    b.append(leo(188, H - 54, .42, wing='small'))
    b.append(becco(110, ty - 2, .36, wings='down'))
    for (sx, sy) in [(20, 30), (188, 26), (170, 8)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'Il brindisi'


CARDS = {
    '80': ('LUOGO', "IL MAGAZZINO DELL'ARSENALE", scene80, None),
    '17': ('OGGETTO ROSSO', 'LA VELA', scene17, None),
    '30': ('OGGETTO BLU', "L'ALBERO", scene30, None),
    '47': ('COMBINAZIONE', 'GALEA ARMATA!', scene47, 'Combinazione: VELA + ALBERO'),
    '81': ('ENIGMA', "L'ARRIVO AL LIDO", scene81, None),
    '35': ('RISPOSTA', 'IL CORTEO', scene35, "Risposta a: L'ARRIVO AL LIDO"),
    '84': ('LUOGO', 'IL BANCHETTO DEL RE', scene84, None),
    '88': ('ENIGMA', 'LE STATUINE DI ZUCCHERO', scene88, None),
    '21': ('RISPOSTA', 'BRINDISI!', scene21, 'Risposta a: LE STATUINE DI ZUCCHERO'),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    only = [a for a in Hs if Hs[a] == 'only']
    out = {}
    for n, (typ, title, fn, strip) in CARDS.items():
        H = float(Hs.get(n, 150))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=strip)
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        digs = re.findall(r'<text[^>]*>([^<]*)</text>', art)
        allowed = {'80': ['17', '30']}.get(n, [])
        assert sorted(digs) == sorted(allowed), (n, digs)
        out[n] = html
    json.dump(out, open(HERE + '/../ep6a_new.json', 'w'), ensure_ascii=False)
    print('written', {k: Hs.get(k, 150) for k in out})
