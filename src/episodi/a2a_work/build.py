import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, leo, toni, becco, scroll_el, paving
from common import card_front, svg, hid

W = 215
TEXTS = json.load(open(HERE + '/../a2a_new_texts.json'))


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def sw(s=1.4):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def ripples(rnd, n, x0, x1, y0, y1, col='#ffffff', op=.5):
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); w = rnd.uniform(7, 15)
        out.append(P('M%s %s q%s -2 %s 0' % (f(x), f(y), f(w / 2), f(w)), 'none', stroke=col, stroke_width=1, stroke_opacity=op, stroke_linecap='round'))
    return ''.join(out)


def cloudp(x, y, s=1, op=.9):
    return G(E(0, 0, 26, 7, '#fff'), E(12, -5, 16, 7, '#fff'), E(-12, -4, 13, 6, '#fff'), opacity=op, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def skyline(pre, y, seed=1, x0=0, x1=W):
    """far bank of Venetian houses, bottom at y"""
    rnd = random.Random(seed)
    b = []
    x = x0 - 6
    cols = ['#e8c9a0', '#efd9b0', '#d9a98a', '#f0c9a0', '#e4b890', '#f3e0b8']
    rc = ['#c8683f', '#b9593a', '#d0774a']
    while x < x1:
        w = rnd.randint(22, 34); h = rnd.randint(18, 30)
        b.append(R(x, y - h, w, h, rnd.choice(cols), **sw(1)))
        b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(x - 2), f(y - h), f(x + w + 2), f(y - h), f(x + w - 4), f(y - h - 6), f(x + 4), f(y - h - 6)), rnd.choice(rc), **sw(1)))
        for k in range(max(1, w // 11)):
            wx = x + 4 + k * 10
            b.append(R(wx, y - h + 5, 4.5, 7, '#6a4a38', stroke='none'))
            if h > 24:
                b.append(R(wx, y - h + 16, 4.5, 6, '#6a4a38', stroke='none'))
        x += w + rnd.randint(0, 2)
    return ''.join(b)


def sky_water(pre, H, hz, seed=1, skycols=('#7ec4ea', '#f1f0d8')):
    defs = lg(pre + 'sky', [(0, skycols[0], 1), (1, skycols[1], 1)])
    defs += lg(pre + 'wat', [(0, '#a8dbe4', 1), (1, '#3f8fb4', 1)])
    rnd = random.Random(seed)
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%swat)' % pre)]
    b.append(cloudp(40, 14, 1.0)); b.append(cloudp(150, 22, .8))
    b.append(ripples(rnd, 14, 4, 200, hz + 4, H - 4))
    return defs, b


def log_end(cx, cy, r=8):
    return G(C(cx, cy, r, '#b98550', **sw(1.2)), C(cx, cy, r * .62, '#d9a96a', stroke='#8a5a2e', stroke_width=.8),
             C(cx, cy, r * .28, '#b98550', stroke='#8a5a2e', stroke_width=.7))


def stake(x, ytop, ybot, w=7, col='#b98550', tip=True):
    """vertical wooden stake with pointed bottom"""
    d = 'M%s %s L%s %s L%s %s L%s %s Z' % (f(x - w / 2), f(ytop), f(x + w / 2), f(ytop), f(x + w / 2), f(ybot - 10), f(x), f(ybot))
    return G(P(d, col, **sw(1.2)), P('M%s %s L%s %s' % (f(x - w / 6), f(ytop + 2), f(x - w / 6), f(ybot - 12)), 'none', stroke='#8a5a2e', stroke_width=.9, stroke_opacity=.7),
             P('M%s %s L%s %s' % (f(x + w / 4), f(ytop + 6), f(x + w / 4), f(ybot - 16)), 'none', stroke='#e0b676', stroke_width=.9, stroke_opacity=.8))


def stone_blocks(x, y, w, h, col='#e6dcc4', rows=4, seed=3):
    rnd = random.Random(seed)
    b = [R(x, y, w, h, col, **sw(1.6))]
    rh = h / float(rows)
    for i in range(rows):
        yy = y + i * rh
        if i:
            b.append(L(x, yy, x + w, yy, '#a89874', 1))
        xx = x + (i % 2) * 8 + rnd.randint(4, 10)
        while xx < x + w - 3:
            b.append(L(xx, yy, xx, yy + rh, '#a89874', 1))
            xx += rnd.randint(14, 22)
    return G(*b)


def rope(d, w=1.6):
    return P(d, 'none', stroke='#6b4a2a', stroke_width=w, stroke_linecap='round')


def maglio(x, y, s=1):
    """heavy wooden ram, centered at x, top y, hanging from a rope; length ~ 40*s"""
    b = []
    b.append(R(-9, 0, 18, 40, '#a8743e', rx=4, **sw(1.8)))
    b.append(R(-10, 4, 20, 5, '#4a4a58', rx=1.5, **sw(1.2)))
    b.append(R(-10, 30, 20, 5, '#4a4a58', rx=1.5, **sw(1.2)))
    b.append(P('M-4 10 L-4 28 M3 12 L3 27', 'none', stroke='#d9a96a', stroke_width=1.1, stroke_opacity=.8))
    b.append(C(0, -4, 3.4, 'none', stroke='#4a4a58', stroke_width=2))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def tripod(cx, ybase, h, spread, pre=''):
    """three timber legs meeting at apex; returns (svg, apex)"""
    ax, ay = cx, ybase - h
    b = []
    b.append(P('M%s %s L%s %s' % (f(ax + 2), f(ay), f(cx + spread * .55), f(ybase)), 'none', stroke=OUT, stroke_width=6.4, stroke_linecap='round'))
    b.append(P('M%s %s L%s %s' % (f(ax + 2), f(ay), f(cx + spread * .55), f(ybase)), 'none', stroke='#a8743e', stroke_width=4, stroke_linecap='round'))
    b.append(P('M%s %s L%s %s' % (f(ax), f(ay), f(cx - spread), f(ybase)), 'none', stroke=OUT, stroke_width=6.4, stroke_linecap='round'))
    b.append(P('M%s %s L%s %s' % (f(ax), f(ay), f(cx - spread), f(ybase)), 'none', stroke='#b98550', stroke_width=4, stroke_linecap='round'))
    b.append(P('M%s %s L%s %s' % (f(ax - 2), f(ay), f(cx + spread), f(ybase)), 'none', stroke=OUT, stroke_width=6.4, stroke_linecap='round'))
    b.append(P('M%s %s L%s %s' % (f(ax - 2), f(ay), f(cx + spread), f(ybase)), 'none', stroke='#c4935a', stroke_width=4, stroke_linecap='round'))
    b.append(C(ax, ay, 4.2, '#4a4a58', **sw(1.4)))
    return ''.join(b), (ax, ay)


# ================================================================ card 60: cantiere
def scene60(H):
    pre = 'k60_'
    hz = 62
    defs, b = sky_water(pre, H, hz, 60)
    b.append(skyline(pre, hz + 6, 7))
    b[-1] = b[-1]
    # re-lay water over bottom of houses
    b.append(R(0, hz + 6, W, 20, 'url(#%swat)' % pre, opacity=.0))
    # quay foreground
    qy = 112
    b.append(P('M0 %s L%s %s L%s %s L0 %s Z' % (qy + 2, W, qy - 3, W, H, H), '#d6c7a4', **sw(1.6)))
    b.append(paving(0, qy + 4, W, H - qy - 4, rh=12, cw=26, seed=5))
    b.append(L(0, qy + 2, W, qy - 3, OUT, 2))
    # unfinished stone abutment on the right, with timber centering
    b.append(stone_blocks(150, 54, 66, 58, rows=5, seed=9))
    b.append(R(148, 50, 70, 7, '#cdbf9f', **sw(1.6)))
    for k in range(5):
        a0 = math.radians(180 + k * 36 - 0)
    b.append(P('M150 108 Q150 62 190 62 L190 66 Q154 68 154 108 Z', '#c4935a', **sw(1.2)))
    for (x1, y1, x2, y2) in [(150, 100, 172, 80), (152, 86, 176, 68), (160, 72, 190, 64), (150, 108, 190, 66)]:
        b.append(L(x1, y1, x2, y2, '#8a5a2e', 1.6))
    # scaffold poles
    for sx in (176, 204):
        b.append(R(sx - 2, 30, 4, 82, '#b98550', **sw(1.2)))
    b.append(L(176, 44, 204, 44, '#8a5a2e', 2.4)); b.append(L(176, 72, 204, 72, '#8a5a2e', 2.4))
    b.append(L(176, 44, 204, 72, '#8a5a2e', 1.4)); b.append(L(204, 44, 176, 72, '#8a5a2e', 1.4))
    # pile of logs (end view) left
    pts = [(14, 140), (32, 140), (50, 140), (68, 140), (23, 125), (41, 125), (59, 125), (32, 110), (50, 110)]
    for (cx, cy) in pts:
        b.append(log_end(cx, cy, 9))
    # easel with plan, middle
    b.append(P('M92 140 L100 96 M120 140 L112 96 M106 140 L106 100', 'none', stroke=OUT, stroke_width=5))
    b.append(P('M92 140 L100 96 M120 140 L112 96 M106 140 L106 100', 'none', stroke='#a8743e', stroke_width=3))
    b.append(R(80, 66, 52, 38, '#c4935a', rx=2, **sw(1.8)))
    b.append(R(84, 70, 44, 30, '#f4e8c6', **sw(1)))
    # section drawing on the plan: arch and piles (no digits)
    b.append(P('M88 90 Q106 66 124 90', 'none', stroke='#7a5a2e', stroke_width=1.2))
    b.append(P('M88 90 L124 90', 'none', stroke='#7a5a2e', stroke_width=1.2))
    for px in (91, 95, 99, 113, 117, 121):
        b.append(L(px, 91, px, 98, '#7a5a2e', 1))
    # characters
    b.append(nico(140, 124, .46, expr='smile', la=(-20, 22), ra=(30, -10)))
    b.append(sofia(76, 118, .42, expr='happy', la=(-24, 16), ra=(28, -22)))
    # hidden numbers
    b.append(hid(50, 125, 17))
    b.append(hid(106, 84, 21))
    return H, defs, ''.join(b), 'Il cantiere del ponte di pietra con pali, una tavola con il disegno e una spalla in costruzione'


# ================================================================ card 21: fondazioni (enigma)
def scene21(H):
    pre = 'k21_'
    defs = lg(pre + 'mud', [(0, '#a98355', 1), (1, '#6e4f30', 1)])
    defs += lg(pre + 'wat', [(0, '#bfe6ee', 1), (1, '#5aa4c4', 1)])
    rnd = random.Random(21)
    b = [R(0, 0, W, H, '#f4ead0')]
    b.append(R(0, 18, W, 44, 'url(#%swat)' % pre))
    b.append(R(0, 62, W, H - 62, 'url(#%smud)' % pre))
    b.append(P('M0 62 Q30 58 60 62 T120 62 T180 62 T215 61', 'none', stroke='#5a3a1e', stroke_width=1.8))
    for k in range(7):
        b.append(P('M%s %s q10 -3 20 0' % (6 + k * 30, 78 + (k % 3) * 22), 'none', stroke='#8a6a42', stroke_width=1, stroke_opacity=.7))
    for (x, y) in [(20, 130), (70, 120), (110, 138), (160, 126), (190, 140), (95, 100)]:
        b.append(E(x, y, 4, 2.4, '#8a6a42', opacity=.7, stroke='none'))
    b.append(ripples(rnd, 8, 4, 205, 24, 56, '#ffffff', .6))
    # bridge arch between the two abutments, top part
    b.append(P('M80 30 Q107 -6 134 30 L134 40 Q107 6 80 40 Z', '#e6dcc4', **sw(1.6)))
    # abutments
    for ax in (16, 134):
        b.append(stone_blocks(ax, 30, 66, 22, rows=2, seed=ax))
    # piles: 6 under each abutment
    for ax in (16, 134):
        for i in range(6):
            b.append(stake(ax + 6 + i * 10.8, 52, 124, 7))
        b.append(R(ax, 50, 66, 4, '#8a5a2e', **sw(1.2)))
    # mooring poles in the water (not foundations): striped, with a rope
    for mx in (101, 113):
        pass
    for mx in (99, 115):
        b.append(R(mx - 3, 26, 6, 40, '#f4f0e4', rx=3, **sw(1.2)))
        for yy in (30, 40, 50):
            b.append(R(mx - 3, yy, 6, 4, '#c8483a', stroke='none'))
        b.append(R(mx - 3, 26, 6, 40, 'none', rx=3, **sw(1.2)))
    b.append(P('M99 56 Q107 66 115 56', 'none', stroke='#6b4a2a', stroke_width=1.6))
    # surface people
    return H, defs, ''.join(b), 'Sezione delle fondamenta: un arco di pietra tra due spalle sostenute da pali di legno infissi nel fango'


# ================================================================ card 6: risposta (gruppo al lavoro col maglio)
def scene6(H):
    pre = 'k6_'
    hz = 56
    defs, b = sky_water(pre, H, hz, 6)
    b.append(skyline(pre, hz + 4, 11))
    qy = 88
    b.append(P('M0 %s L%s %s L%s %s L0 %s Z' % (qy, W, qy - 4, W, H, H), '#d6c7a4', **sw(1.6)))
    b.append(paving(0, qy + 3, W, H - qy - 3, rh=10, cw=24, seed=2))
    b.append(L(0, qy, W, qy - 4, OUT, 2))
    # tripod + hanging ram
    tp, (ax, ay) = tripod(128, 112, 90, 36)
    b.append(tp)
    b.append(rope('M%s %s L%s %s' % (f(ax), f(ay), f(ax), f(ay + 28))))
    b.append(maglio(ax, ay + 30, 1.0))
    # rope to the pullers
    b.append(rope('M%s %s Q%s %s %s %s' % (f(ax - 3), f(ay + 2), f(ax - 40), f(ay - 4), 60, 92), 2))
    # a stake already in place below the ram
    b.append(stake(ax, ay + 78, 125, 8))
    b.append(nico(52, 104, .5, expr='det', la=(24, -14), ra=(26, -26), look=2))
    b.append(leo(30, 100, .4, wing='small', la=(30, -18), ra=(34, -12)))
    b.append(sofia(190, 108, .46, expr='happy', la=(-24, 16), ra=(-30, -4)))
    b.append(hid(ax, ay + 50, 18))
    return H, defs, ''.join(b), 'Nico e Leo tirano la corda di un grande maglio di legno appeso a un cavalletto'


# ================================================================ card 17: palo (oggetto rosso)
def scene17(H):
    pre = 'k17_'
    hz = 58
    defs, b = sky_water(pre, H, hz, 17)
    b.append(skyline(pre, hz + 4, 17))
    qy = 92
    b.append(P('M0 %s L%s %s L%s %s L0 %s Z' % (qy, W, qy - 4, W, H, H), '#d6c7a4', **sw(1.6)))
    b.append(paving(0, qy + 3, W, H - qy - 3, rh=11, cw=26, seed=4))
    b.append(L(0, qy, W, qy - 4, OUT, 2))
    # big pile lying diagonally with iron tip
    d = 'M44 120 L180 64'
    b.append(P(d, 'none', stroke=OUT, stroke_width=24, stroke_linecap='round'))
    b.append(P(d, 'none', stroke='#b98550', stroke_width=20, stroke_linecap='round'))
    b.append(P('M52 114 L172 66', 'none', stroke='#d9a96a', stroke_width=3, stroke_opacity=.8))
    b.append(P('M48 126 L168 76', 'none', stroke='#8a5a2e', stroke_width=2.4, stroke_opacity=.7))
    # pointed iron shoe at the lower end
    b.append(P('M38 112 L22 132 L52 130 Z', '#7a7a88', **sw(1.8)))
    b.append(P('M22 132 L32 122', 'none', stroke='#c9c9d4', stroke_width=1.5))
    # bark rings
    for t in (.3, .5, .72):
        x = 44 + 136 * t; y = 120 - 56 * t
        b.append(P('M%s %s L%s %s' % (f(x - 4), f(y - 10), f(x + 4), f(y + 10)), 'none', stroke='#8a5a2e', stroke_width=1.6, stroke_opacity=.7))
    b.append(E(182, 61, 6, 11, '#d9a96a', transform='rotate(-22 182 61)', **sw(1.4)))
    # shavings and a rope coil
    for (x, y) in [(60, 142), (110, 146), (150, 140)]:
        b.append(P('M%s %s q6 -6 10 2 q-4 4 -10 -2' % (x, y), '#e8c88a', stroke=OUT, stroke_width=1))
    return H, defs, ''.join(b), 'Un lungo palo di legno con la punta di ferro'


# ================================================================ card 18: maglio (oggetto blu)
def scene18(H):
    pre = 'k18_'
    hz = 58
    defs, b = sky_water(pre, H, hz, 18)
    b.append(skyline(pre, hz + 4, 5))
    qy = 90
    b.append(P('M0 %s L%s %s L%s %s L0 %s Z' % (qy, W, qy - 4, W, H, H), '#d6c7a4', **sw(1.6)))
    b.append(paving(0, qy + 3, W, H - qy - 3, rh=11, cw=26, seed=6))
    b.append(L(0, qy, W, qy - 4, OUT, 2))
    tp, (ax, ay) = tripod(107, 134, 112, 52)
    b.append(tp)
    b.append(rope('M%s %s L%s %s' % (f(ax), f(ay), f(ax), f(ay + 22)), 2))
    b.append(maglio(ax, ay + 24, 1.9))
    b.append(rope('M%s %s Q%s %s %s %s' % (f(ax + 3), f(ay), f(ax + 46), f(ay + 6), 186, 118), 2))
    b.append(C(188, 122, 7, '#d9a96a', **sw(1.2)))
    b.append(C(188, 122, 3, '#8a5a2e', **sw(1)))
    return H, defs, ''.join(b), 'Un grande maglio di legno con fasce di ferro, sospeso a un cavalletto'


# ================================================================ card X: palo + maglio = pali piantati
def sceneX(H):
    pre = 'kx_'
    hz = 52
    defs, b = sky_water(pre, H, hz, 31)
    b.append(skyline(pre, hz + 4, 23))
    # water region foreground, with row of driven stakes
    b.append(R(0, hz + 4, W, H - hz - 4, 'url(#%swat)' % pre))
    rnd = random.Random(5)
    b.append(ripples(rnd, 18, 4, 205, hz + 10, H - 4, '#ffffff', .55))
    # a wooden platform (pontoon) with the tripod
    b.append(R(30, 100, 160, 9, '#b98550', **sw(1.6)))
    b.append(P('M30 109 L190 109 L180 118 L40 118 Z', '#8a5a2e', **sw(1.6)))
    for i in range(7):
        b.append(L(40 + i * 24, 100, 40 + i * 24, 109, '#8a5a2e', 1))
    tp, (ax, ay) = tripod(110, 100, 84, 34)
    b.append(tp)
    b.append(rope('M%s %s L%s %s' % (f(ax), f(ay), f(ax), f(ay + 12)), 2))
    b.append(maglio(ax, ay + 14, .9))
    # stake being driven just below (through a hole in the platform) -> shown beside, in the water
    b.append(stake(ax, ay + 56, 138, 8))
    b.append(P('M%s 128 q10 -4 20 0 M%s 133 q14 -4 28 0' % (ax - 10, ax - 14), 'none', stroke='#ffffff', stroke_width=1.6, stroke_opacity=.9, stroke_linecap='round'))
    # row of finished stakes at left
    for i in range(4):
        b.append(stake(40 + i * 14, 94, 122, 7))
    b.append(nico(168, 88, .46, expr='happy', la=(-24, 16), ra=(26, -28)))
    b.append(sofia(70, 92, .42, expr='happy', la=(-24, 16), ra=(-30, -12), flip=True))
    return H, defs, ''.join(b), 'Il maglio pianta un palo di legno nel fondo della laguna'


# ================================================================ card 70: enigma botteghe e passaggi (pianta)
def scene70(H):
    pre = 'k70_'
    defs = lg(pre + 'wat', [(0, '#a8dbe4', 1), (1, '#4f98b8', 1)])
    rnd = random.Random(70)
    b = [R(0, 0, W, H, 'url(#%swat)' % pre)]
    b.append(ripples(rnd, 22, 2, 212, 4, H - 4, '#ffffff', .55))
    # quays at left/right (view from above; canal runs left to right across? bridge crosses canal -> canal vertical)
    b = [R(0, 0, W, H, '#d6c7a4')]
    b.append(paving(0, 0, 215, H, rh=11, cw=24, seed=8))
    # canal band horizontal in the middle? bridge long axis is vertical: use canal vertical band x 40-175
    b.append(R(38, 0, 139, H, 'url(#%swat)' % pre, **sw(1.8)))
    b.append(ripples(rnd, 24, 42, 170, 4, H - 4, '#ffffff', .55))
    # bridge deck from y=... long axis horizontal across the whole card (left-right), canal passes under
    top, bot = 16, H - 16
    b.append(R(8, top, 199, bot - top, '#e6dcc4', **sw(2)))
    # lanes (y): outer1 / shops1 / central / shops2 / outer2
    hh = bot - top
    o = 14
    s_h = 30
    cen = hh - 2 * o - 2 * s_h
    y0 = top
    y_s1 = y0 + o
    y_c = y_s1 + s_h
    y_s2 = y_c + cen
    y_o2 = y_s2 + s_h
    # balustrades
    b.append(L(8, top + 2, 207, top + 2, '#a89874', 2.4)); b.append(L(8, bot - 2, 207, bot - 2, '#a89874', 2.4))
    for xx in range(12, 206, 7):
        b.append(L(xx, top, xx, top + 4, '#a89874', 1)); b.append(L(xx, bot - 4, xx, bot, '#a89874', 1))
    # shop rows: roofs seen from above (terracotta)
    n = 7
    sw_ = (199 - 12) / float(n)
    for (ys, tint) in ((y_s1, '#c8683f'), (y_s2, '#d0774a')):
        for i in range(n):
            x = 14 + i * sw_
            b.append(R(x, ys + 1, sw_ - 2.5, s_h - 2, tint, **sw(1.4)))
            b.append(L(x, ys + s_h / 2.0, x + sw_ - 2.5, ys + s_h / 2.0, '#8a3a1c', 1.2))
            for k in range(1, 4):
                b.append(L(x + k * (sw_ - 2.5) / 4.0, ys + 2, x + k * (sw_ - 2.5) / 4.0, ys + s_h - 2, '#a8502c', .8, stroke_opacity=.7))
    # central walkway (paving lines) + steps
    b.append(R(8, y_c, 199, cen, '#efe6cf', stroke='none'))
    for xx in range(20, 206, 22):
        b.append(L(xx, y_c, xx, y_c + cen, '#cdbf9f', 1))
    # small people (from above): head + shoulders
    def person(px, py, col):
        return G(E(px, py, 3.6, 5, col, **sw(.9)), C(px, py, 2.6, '#f0cfa8', **sw(.8)))
    for (px, py, col) in [(40, y0 + o / 2.0 + 1, '#4a7ab0'), (120, y0 + o / 2.0 + 1, '#c8483a'), (176, y0 + o / 2.0 + 1, '#5a8a4a'),
                          (62, y_c + cen * .35, '#e9c46a'), (100, y_c + cen * .65, '#8a5fb0'), (150, y_c + cen * .4, '#c8483a'), (186, y_c + cen * .7, '#4a7ab0'),
                          (82, y_o2 + o / 2.0 - 1, '#c8483a'), (140, y_o2 + o / 2.0 - 1, '#e9c46a')]:
        b.append(person(px, py, col))
    # two gondolas passing in the water below? view from above: small gondola shapes on the canal at top/bottom margins
    for (gx, gy) in [(70, 8), (130, H - 8)]:
        b.append(P('M%s %s q18 -4 34 0 q-17 5 -34 0 Z' % (gx, gy), '#2a2a32', **sw(1)))
    return H, defs, ''.join(b), 'Il ponte di pietra visto dall\'alto: file di botteghe e corsie per i passanti'


# ================================================================ card 23: finale
def scene23(H):
    pre = 'k23_'
    hz = 70
    defs = lg(pre + 'sky', [(0, '#6ab4ea', 1), (.6, '#bfe4f4', 1), (1, '#fff3d0', 1)])
    defs += lg(pre + 'wat', [(0, '#b8e0ea', 1), (.25, '#6fb2d0', 1), (1, '#2f78a8', 1)])
    defs += T('radialGradient', T('stop', offset='0%', stop_color='#fff6c0', stop_opacity=1) + T('stop', offset='100%', stop_color='#fff6c0', stop_opacity=0), id=pre + 'sun', cx=.5, cy=.5, r=.5)
    rnd = random.Random(23)
    b = [R(0, 0, W, hz + 1, 'url(#%ssky)' % pre), R(0, hz, W, H - hz, 'url(#%swat)' % pre)]
    b.append(C(108, hz - 6, 44, 'url(#%ssun)' % pre))
    b.append(skyline(pre, hz + 2, 31))
    b.append(ripples(rnd, 22, 2, 210, hz + 6, H - 4, '#ffffff', .4))
    # stone bridge in front, centered: arch over water
    by = 70
    b.append(P('M0 %s L%s %s L%s %s L0 %s Z' % (by - 4, W, by - 4, W, by + 6, by + 6), '#e6dcc4', **sw(1.6)))
    # arch
    b.append(P('M20 %s Q20 %s 108 %s Q196 %s 196 %s L196 %s L20 %s Z' % (hz + 6, hz - 50, hz - 40, hz - 50, hz + 6, hz + 6, hz + 6), '#e6dcc4', opacity=0))
    # simple stone arch shape drawn as a thick arc band
    b.append(P('M16 %s Q108 %s 200 %s' % (hz + 22, hz - 70, hz + 22), 'none', stroke=OUT, stroke_width=22, stroke_linecap='butt'))
    b.append(P('M16 %s Q108 %s 200 %s' % (hz + 22, hz - 70, hz + 22), 'none', stroke='#ece2ca', stroke_width=19, stroke_linecap='butt'))
    b.append(P('M16 %s Q108 %s 200 %s' % (hz + 22, hz - 70, hz + 22), 'none', stroke='#b8a880', stroke_width=19, stroke_dasharray='1.4 8', stroke_linecap='butt'))
    # deck with shop roofs
    for i in range(8):
        x = 30 + i * 20
        yy = 22 + abs(i - 3.5) * 1.8
        b.append(R(x, yy, 18, 14, '#f0dcb0', **sw(1.2)))
        b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(x - 1), f(yy), f(x + 19), f(yy), f(x + 15), f(yy - 6), f(x + 3), f(yy - 6)), '#c8683f', **sw(1.2)))
        b.append(R(x + 6, yy + 5, 6, 9, '#6a4a38', stroke='none'))
    b.append(L(20, 37, 196, 37, OUT, 2))
    # flags
    for (x, c) in [(40, '#c8332a'), (108, '#e9c46a'), (176, '#c8332a')]:
        b.append(L(x, 14, x, 4, OUT, 1.4)); b.append(P('M%s 4 l14 3 l-14 4 Z' % x, c, **sw(1)))
    # gondola in foreground with the crew
    gy = 134
    b.append(P('M30 %s Q60 %s 150 %s Q180 %s 190 %s Q120 %s 30 %s Z' % (gy - 8, gy + 4, gy + 4, gy - 8, gy - 22, gy + 14, gy - 8), '#2a2a32', **sw(1.8)))
    b.append(P('M190 %s L196 %s L200 %s L193 %s Z' % (gy - 22, gy - 30, gy - 26, gy - 16), '#c0c0cc', **sw(1.2)))
    b.append(nico(80, gy - 22, .4, expr='happy', la=(-24, 16), ra=(26, -30)))
    b.append(sofia(108, gy - 24, .4, expr='happy', la=(-24, 16), ra=(-26, -26)))
    b.append(leo(134, gy - 20, .34, wing='small', la=(-30, -22), ra=(34, -26)))
    b.append(toni(44, gy - 26, .38, expr='smile', la=(-30, 22), ra=(30, 8)))
    b.append(P('M40 %s L22 %s' % (gy - 34, gy + 10), 'none', stroke=OUT, stroke_width=3.6, stroke_linecap='round'))
    b.append(P('M40 %s L22 %s' % (gy - 34, gy + 10), 'none', stroke='#a8743e', stroke_width=2, stroke_linecap='round'))
    # Becco on the bridge with a rolled drawing (sulking)
    b.append(becco(176, 48, .26, flip=True, scroll=True, legs_on=True))
    for (sx, sy) in [(20, 12), (80, 8), (150, 14)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'Il ponte di Rialto al tramonto, con i ragazzi in gondola e Becco sul ponte'


CARDS = {
    '60': ('LUOGO', 'IL CANTIERE', scene60, None, 150),
    '21': ('ENIGMA', 'LE FONDAMENTA', scene21, None, 140),
    '6': ('RISPOSTA', 'GIUSTO!', scene6, 'Risposta a: LE FONDAMENTA', 125),
    '17': ('OGGETTO ROSSO', 'IL PALO DI LEGNO', scene17, None, 130),
    '18': ('OGGETTO BLU', 'IL MAGLIO', scene18, None, 130),
    '35': ('COMBINAZIONE', 'PALI NEL FANGO', sceneX, 'Combinazione: PALO + MAGLIO', 125),
    '70': ('ENIGMA', 'BOTTEGHE E PASSAGGI', scene70, None, 140),
    '23': ('RISPOSTA', 'VITTORIA!', scene23, 'Risposta a: BOTTEGHE E PASSAGGI', 150),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    out = {}
    for n, (typ, title, fn, strip, h0) in CARDS.items():
        H = float(Hs.get(n, h0))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=strip)
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        assert not re.search(r'<text[^>]*>[^<]*\d', art) or n in ('60', '6'), n
        out[n] = html
    json.dump(out, open(HERE + '/../a2a_new.json', 'w'), ensure_ascii=False)
    print('written', list(out))
