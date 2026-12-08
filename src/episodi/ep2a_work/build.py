import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, toni, tito, leo, becco, scroll_el, paving, house, temple, bridge, amphora, sack, cypress, roman, pot
from common import card_front, svg, hid

W = 215
TEXTS = json.load(open(HERE + '/../ep2a_new_texts.json'))


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def sw(s=1):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def ripples(rnd, n, x0, x1, y0, y1, col='#ffffff', op=.5):
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); w = rnd.uniform(6, 14)
        out.append(P('M%s %s q%s -2 %s 0' % (f(x), f(y), f(w / 2), f(w)), 'none', stroke=col, stroke_width=1, stroke_opacity=op, stroke_linecap='round'))
    return ''.join(out)


def sky(pre, H, hz):
    return lg(pre + 'sky', [(0, '#79c1e4', 1), (.6, '#cde7f2', 1), (1, '#f6f1d8', 1)])


def cloudp(x, y, s=1):
    return G(E(0, 0, 18, 5, '#ffffff'), E(9, -4, 11, 5, '#ffffff'), E(-8, -3, 9, 4, '#ffffff'), opacity=.9, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def hills(pre, y):
    return (P('M0 %s Q30 %s 70 %s Q110 %s 150 %s Q185 %s 215 %s L215 %s L0 %s Z' % (f(y), f(y - 22), f(y - 8), f(y - 26), f(y - 10), f(y - 20), f(y - 6), f(y + 40), f(y + 40)), '#a7c98c', stroke='none') +
            P('M0 %s Q40 %s 90 %s Q140 %s 215 %s L215 %s L0 %s Z' % (f(y + 6), f(y - 10), f(y + 2), f(y - 12), f(y + 4), f(y + 40), f(y + 40)), '#8fb877', stroke='none'))


def boat(x, y, w, n):
    """boat with n amphorae (rows), x = left, y = deck line"""
    b = []
    rows = {4: (2, 2), 6: (3, 3), 5: (3, 2)}[n]
    pitch = 17
    sc = .55
    # back row first
    back, front = rows[1], rows[0]
    cx0 = x + w / 2.0
    for i in range(back):
        cx = cx0 + (i - (back - 1) / 2.0) * pitch
        b.append(amphora(cx, y - 10, sc, '#b8683a'))
    for i in range(front):
        cx = cx0 + (i - (front - 1) / 2.0) * pitch + (pitch / 2.0 if front == 3 and back == 2 else 0) * 0
        b.append(amphora(cx, y + 4, sc, '#c47a45'))
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (f(x), f(y), f(x + w), f(y), f(x + w - 8), f(y + 12), f(x + 8), f(y + 12)), '#8b5a35', **sw(1.6)))
    b.append(P('M%s %s L%s %s' % (f(x + 3), f(y + 4.5), f(x + w - 3), f(y + 4.5)), 'none', stroke='#6e3a1c', stroke_width=1.2))
    b.append(P('M%s %s q8 3 20 0' % (f(x - 4), f(y + 15)), 'none', stroke='#ffffff', stroke_width=1.2, stroke_opacity=.7))
    return G(*b)


def bridge_scene(pre, H, boats=True, who=True):
    defs = sky(pre, H, 0) + lg(pre + 'wat', [(0, '#6fb5c4', 1), (1, '#3d8aa0', 1)])
    yw = 114
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    b.append(cloudp(40, 14, 1) + cloudp(160, 22, .8))
    b.append(hills(pre, 70))
    b.append(R(0, yw, W, H - yw, 'url(#%swat)' % pre))
    rnd = random.Random(55)
    b.append(ripples(rnd, 26, 2, 205, yw + 4, H - 4))
    b.append(cypress(8, 72, 36, 11) + cypress(207, 72, 40, 11))
    b.append(bridge(12, 203, 62, 14, yw, 3, wat='#5aa5b8'))
    return defs, b, yw


def scene55(H):
    pre = 'c55_'
    defs, b, yw = bridge_scene(pre, H)
    # characters on the bridge deck
    b.append(tito(60, 62 - 28, .44, expr='dot'))
    b.append(leo(104, 62 - 17, .3))
    b.append(becco(172, 62 - 17, .3, flip=True))
    # boats in front of the arches
    wid = (203 - 12) / 3.0
    for i, n in enumerate((4, 6, 5)):
        cx = 12 + wid * (i + .5)
        b.append(boat(cx - 31, 136, 62, n))
    return H, defs, ''.join(b), 'Il ponte di pietra con tre barche cariche di anfore'


def scene15(H):
    pre = 'c15_'
    defs = sky(pre, H, 0)
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre), cloudp(150, 16, 1), hills(pre, 70)]
    b.append(paving(0, 118, W, H - 118, seed=15))
    # far bank: Roman office with columns
    b.append(temple(120, 118, 80, 62))
    b.append(house(8, 118, 60, 40, seed=3))
    b.append(cypress(100, 118, 40, 11))
    # kids walking
    b.append(nico(34, 82, .42, expr='dot', run=3))
    b.append(sofia(70, 82, .42, expr='dot'))
    b.append(toni(104, 84, .42, expr='dot'))
    b.append(tito(142, 82, .44, expr='dot'))
    b.append(leo(176, 94, .32))
    b.append(becco(196, 40, .24, wings='up', flip=True))
    return H, defs, ''.join(b), 'Oltre il fiume'


def scene63(H):
    pre = 'c63_'
    defs = lg(pre + 'bg', [(0, '#f3e5c0', 1), (1, '#e0c993', 1)])
    defs += lg(pre + 'lea', [(0, '#a9703a', 1), (.5, '#c98d4e', 1), (1, '#8d5a2c', 1)], 0, 0, 1, 0)
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(paving(0, H - 36, W, 36, col='#cdbf9f', seed=63))
    cx = 107
    b.append(E(cx, H - 34, 52, 8, '#000000', opacity=.15, stroke='none'))
    # cylinder body
    top, bot = 30, H - 36
    b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (cx - 38, top, cx - 38, bot, cx, bot + 12, cx + 38, bot, cx + 38, top), 'url(#%slea)' % pre, **sw(2.4)))
    b.append(E(cx, top, 38, 9, '#d9a366', **sw(2.4)))
    b.append(E(cx, top - 1, 30, 6, '#b97d44', stroke='#8d5a2c', stroke_width=1))
    # straps
    for yy in (top + 22, bot - 18):
        b.append(P('M%s %s Q%s %s %s %s L%s %s Q%s %s %s %s Z' % (cx - 38, yy, cx, yy + 9, cx + 38, yy, cx + 38, yy + 7, cx, yy + 16, cx - 38, yy + 7), '#6e4a2c', **sw(1.4)))
    # lock plate
    ly = top + 48
    b.append(P('M%s %s Q%s %s %s %s' % (cx - 24, top + 28, cx, top + 36, cx + 24, top + 28), 'none', stroke='#6e4a2c', stroke_width=0))
    b.append(R(cx - 11, ly - 4, 22, 22, '#c9a24a', rx=4, **sw(1.8)))
    b.append(P('M%s %s L%s %s A6 6 0 0 1 %s %s L%s %s' % (cx - 6, ly - 4, cx - 6, ly - 12, cx + 6, ly - 12, cx + 6, ly - 4), 'none', stroke='#8a6a24', stroke_width=3.4, stroke_linecap='round'))
    b.append(C(cx, ly + 6, 3, '#3b2416', stroke='none') + R(cx - 1, ly + 7, 2, 6, '#3b2416', stroke='none'))
    # feather
    b.append(P('M168 %s q10 -4 22 -2 q-6 6 -22 2 Z' % (H - 18), '#c7cbd1', **sw(1)))
    b.append(sofia(24, 100, .38, expr='dot'))
    return H, defs, ''.join(b), 'La capsa chiusa'


def scene64(H):
    pre = 'c64_'
    defs = lg(pre + 'wall', [(0, '#efe0bc', 1), (1, '#d9c597', 1)])
    defs += lg(pre + 'tab', [(0, '#e9e1cd', 1), (1, '#c9bfa4', 1)])
    b = [R(0, 0, W, H, 'url(#%swall)' % pre)]
    b.append(paving(0, H - 34, W, 34, seed=64))
    # arch niche + columns
    for xx in (6, 194):
        b.append(R(xx, 0, 15, H - 34, '#f1e6cf', **sw(1.8)))
        b.append(R(xx - 2, H - 40, 19, 6, '#d9c9a6', **sw(1.4)))
    # stone tablet
    b.append(R(36, 8, 143, 62, 'url(#%stab)' % pre, rx=5, **sw(2.4)))
    b.append(R(41, 13, 133, 52, 'none', rx=3, stroke='#8a7a58', stroke_width=1.2))
    b.append(T('text', 'CENSVS PATAVINVS', x=107.5, y=33, text_anchor='middle', font_family='Comic Neue', font_weight=700, font_size=11, fill='#4a3a24', stroke='none', letter_spacing='.8'))
    b.append(L(52, 40, 163, 40, '#8a7a58', 1))
    b.append(T('text', 'EQVITES · D', x=107.5, y=58, text_anchor='middle', font_family='Comic Neue', font_weight=700, font_size=15, fill='#4a3a24', stroke='none', letter_spacing='1.4'))
    # strongbox
    sx, sy = 82, H - 58
    b.append(E(sx + 36, H - 28, 50, 6, '#000000', opacity=.15, stroke='none'))
    b.append(R(sx, sy + 8, 72, 32, '#7a5430', rx=3, **sw(2.2)))
    b.append(P('M%s %s Q%s %s %s %s L%s %s L%s %s Z' % (sx, sy + 9, sx + 36, sy - 12, sx + 72, sy + 9, sx + 72, sy + 9, sx, sy + 9), '#946a3e', **sw(2.2)))
    for xx in (sx + 12, sx + 60):
        b.append(R(xx - 3, sy - 3, 6, 43, '#c9a24a', **sw(1.4)))
    b.append(R(sx + 29, sy + 14, 14, 16, '#c9a24a', rx=3, **sw(1.6)))
    b.append(C(sx + 36, sy + 21, 2.4, '#3b2416', stroke='none') + R(sx + 35, sy + 22, 2, 5, '#3b2416', stroke='none'))
    # characters
    b.append(sofia(40, 100, .42, expr='dot'))
    b.append(leo(160, H - 56, .34))
    b.append(becco(192, H - 44, .22, flip=True))
    return H, defs, ''.join(b), "L'ufficio del censo di Patavium"


def key_el(x, y, s=1, rot=0):
    k = []
    k.append(C(-14, 0, 9, '#d9ad4a'))
    k.append(C(-14, 0, 3.6, '#f6ead2'))
    k.append(R(-6, -2.2, 34, 4.4, '#d9ad4a'))
    k.append(R(18, 2, 4, 8, '#d9ad4a') + R(25, 2, 4, 6, '#d9ad4a'))
    return G(*k, stroke=OUT, stroke_width=1.8, stroke_linejoin='round', transform='translate(%s %s) rotate(%s) scale(%s)' % (f(x), f(y), f(rot), f(s)))


def scene500(H):
    pre = 'c500_'
    defs = lg(pre + 'wall', [(0, '#efe0bc', 1), (1, '#d9c597', 1)])
    defs += T('radialGradient', T('stop', offset=0, stop_color='#fff6c0', stop_opacity=1) + T('stop', offset=1, stop_color='#fff6c0', stop_opacity=0), id=pre + 'gl', cx=.5, cy=.5, r=.5)
    b = [R(0, 0, W, H, 'url(#%swall)' % pre)]
    b.append(paving(0, H - 34, W, 34, seed=5))
    for xx in (6, 194):
        b.append(R(xx, 0, 15, H - 34, '#f1e6cf', **sw(1.8)))
    sx, sy = 70, H - 70
    b.append(E(sx + 40, H - 28, 56, 7, '#000000', opacity=.15, stroke='none'))
    b.append(C(sx + 40, sy + 8, 38, 'url(#%sgl)' % pre))
    b.append(R(sx, sy + 12, 80, 38, '#7a5430', rx=3, **sw(2.2)))
    # open lid
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (sx - 2, sy + 12, sx + 6, sy - 22, sx + 74, sy - 22, sx + 82, sy + 12), '#946a3e', **sw(2.2)))
    b.append(R(sx + 4, sy + 14, 72, 6, '#2a1a10', stroke='none'))
    for xx in (sx + 14, sx + 66):
        b.append(R(xx - 3, sy + 12, 6, 38, '#c9a24a', **sw(1.4)))
    b.append(key_el(sx + 40, sy + 8, 1.15, -12))
    b.append(sofia(30, 100, .42, expr='happy' if False else 'dot', la=(-24, 16), ra=(24, -20)))
    b.append(leo(172, H - 58, .34))
    for (qx, qy) in [(sx + 8, sy - 8), (sx + 76, sy - 2), (sx + 40, sy - 18)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (qx, qy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'Lo scrigno aperto con la chiave'


def scene65(H):
    pre = 'c65_'
    defs = lg(pre + 'bg', [(0, '#f3e5c0', 1), (1, '#e0c993', 1)])
    defs += T('radialGradient', T('stop', offset=0, stop_color='#fff6c0', stop_opacity=1) + T('stop', offset=1, stop_color='#fff6c0', stop_opacity=0), id=pre + 'gl', cx=.5, cy=.5, r=.5)
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(paving(0, H - 36, W, 36, seed=65))
    b.append(R(30, H - 70, 155, 34, '#9b3a2e', rx=6, **sw(2)))
    b.append(R(34, H - 66, 147, 26, 'none', rx=4, stroke='#e9c46a', stroke_width=1.2, stroke_dasharray='3 2'))
    b.append(C(107, H - 78, 56, 'url(#%sgl)' % pre))
    b.append(key_el(104, H - 82, 2.5, -8))
    b.append(toni(24, 90, .38, expr='dot'))
    return H, defs, ''.join(b), 'La chiave di bronzo'


def scene128(H):
    pre = 'c128_'
    defs = lg(pre + 'bg', [(0, '#f3e5c0', 1), (1, '#e0c993', 1)])
    defs += lg(pre + 'lea', [(0, '#a9703a', 1), (.5, '#c98d4e', 1), (1, '#8d5a2c', 1)], 0, 0, 1, 0)
    defs += T('radialGradient', T('stop', offset=0, stop_color='#fff6c0', stop_opacity=1) + T('stop', offset=1, stop_color='#fff6c0', stop_opacity=0), id=pre + 'gl', cx=.5, cy=.5, r=.5)
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(paving(0, H - 34, W, 34, seed=128))
    cx = 108
    top, bot = 62, H - 36
    b.append(C(cx, 50, 52, 'url(#%sgl)' % pre))
    # scrolls popping out
    b.append(scroll_el(cx - 18, 36, 38, -26) + scroll_el(cx + 16, 34, 38, 24) + scroll_el(cx, 28, 40, 4))
    b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (cx - 34, top, cx - 34, bot, cx, bot + 11, cx + 34, bot, cx + 34, top), 'url(#%slea)' % pre, **sw(2.4)))
    b.append(E(cx, top, 34, 8, '#3b2416', **sw(2.4)))
    b.append(P('M%s %s Q%s %s %s %s L%s %s Q%s %s %s %s Z' % (cx - 34, top + 28, cx, top + 36, cx + 34, top + 28, cx + 34, top + 35, cx, top + 43, cx - 34, top + 35), '#6e4a2c', **sw(1.4)))
    # open lid propped
    b.append(G(E(0, 0, 34, 8, '#d9a366', **sw(2.2)), E(0, 0, 26, 5, '#b97d44', stroke='#8d5a2c', stroke_width=1), transform='translate(%s %s) rotate(-62)' % (cx + 52, top - 4)))
    b.append(key_el(cx - 52, bot - 4, .8, 20))
    b.append(tito(34, 92, .4, expr='dot', la=(-24, 16), ra=(26, -26)))
    b.append(becco(190, 92, .26, flip=True))
    for (qx, qy) in [(70, 24), (150, 20), (166, 56), (50, 56)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (qx, qy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'La capsa si apre'


def basket(x, y, w, n, lost=False, pre='b', big=False):
    """x,y = basket top-left (rim). draws n upright scrolls (two rows)"""
    b = []
    h = 26
    if lost:
        # empty grey basket, dust and cobweb
        b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (x, y, x + w, y, x + w - 6, y + h, x + 6, y + h), '#b9b4a8', **sw(1.6)))
        b.append(P('M%s %s Q%s %s %s %s' % (x + 3, y + 10, x + w / 2, y + 16, x + w - 3, y + 10), 'none', stroke='#8f8a7e', stroke_width=1))
        b.append(E(x + w / 2, y, w / 2, 3.4, '#8f8a7e', **sw(1.2)))
        b.append(P('M%s %s L%s %s M%s %s Q%s %s %s %s M%s %s Q%s %s %s %s' % (x + 2, y - 1, x + 12, y + 7, x + 2, y - 1, x + 5, y + 5, x + 12, y + 7, x + 2, y - 1, x + 9, y + 2, x + 12, y + 7), 'none', stroke='#ffffff', stroke_width=.9, stroke_opacity=.9))
        return G(*b)
    cols = ['#c8483a', '#4f74a8', '#d9a02a', '#5f8f4e', '#b86aa0']
    rows = [(n + 1) // 2, n // 2] if n > 3 else [n, 0]
    if n == 5:
        rows = [3, 2]
    pitch = (w - 8) / 5.0
    # back row
    for i in range(rows[1]):
        cx = x + w / 2.0 + (i - (rows[1] - 1) / 2.0) * pitch + (0)
        b.append(scroll_up(cx, y - 8, cols[(i + 2) % 5]))
    for i in range(rows[0]):
        cx = x + w / 2.0 + (i - (rows[0] - 1) / 2.0) * pitch
        b.append(scroll_up(cx, y + 1, cols[i % 5]))
    b.append(P('M%s %s L%s %s L%s %s L%s %s Z' % (x - 1, y + 5, x + w + 1, y + 5, x + w - 6, y + h, x + 6, y + h), '#c98d4e', **sw(1.6)))
    for k in range(1, 4):
        yy = y + 5 + k * 5
        b.append(P('M%s %s L%s %s' % (x + 1 + k * 1.5, yy, x + w - 1 - k * 1.5, yy), 'none', stroke='#8d5a2c', stroke_width=1))
    return G(*b)


def scroll_up(cx, ytop, col):
    return G(R(cx - 2.8, ytop - 15, 5.6, 22, '#f1e2b8', rx=2.4), E(cx, ytop - 15, 2.8, 1.4, '#d9c08a'), R(cx - 2.8, ytop - 7, 5.6, 2.6, col, stroke='none'),
             stroke=OUT, stroke_width=1.1, stroke_linejoin='round')


def scene60(H):
    pre = 'c60_'
    defs = lg(pre + 'wall', [(0, '#efe0bc', 1), (1, '#d9c597', 1)])
    b = [R(0, 0, W, H, 'url(#%swall)' % pre)]
    # two shelves
    ys = [62, 116]
    for yy in ys:
        b.append(R(4, yy + 3, W - 8, 6, '#8b5a35', **sw(1.8)))
    W3 = 64
    xs = [7, 75, 143]
    spec_top = [10, None, 10]
    spec_bot = [10, 5, None]
    for x, n in zip(xs, spec_top):
        b.append(basket(x, ys[0] - 24, W3, n or 0, lost=(n is None), pre=pre))
    for x, n in zip(xs, spec_bot):
        b.append(basket(x, ys[1] - 24, W3, n or 0, lost=(n is None), pre=pre))
    b.append(leo(28, H - 17, .26))
    b.append(sofia(190, H - 18, .26, expr='dot'))
    # little sparkle
    return H, defs, ''.join(b), 'Le ceste dei libri di Tito Livio'


def scene35(H):
    pre = 'c35_'
    defs = lg(pre + 'wall', [(0, '#efe0bc', 1), (1, '#d9c597', 1)])
    b = [R(0, 0, W, H, 'url(#%swall)' % pre)]
    for k, bunting in enumerate(['#e2573a', '#4f74a8', '#f2c043', '#7fa05a', '#b86aa0', '#e2573a', '#4f74a8', '#f2c043']):
        b.append(P('M%s 4 L%s 4 L%s 16 Z' % (4 + k * 26, 4 + k * 26 + 22, 4 + k * 26 + 11), bunting, **sw(1)))
    b.append(L(0, 4, W, 4, OUT, 1.2))
    b.append(paving(0, H - 38, W, 38, seed=35))
    # shelf with scroll baskets behind
    b.append(R(8, 62, 76, 5, '#8b5a35', **sw(1.6)))
    b.append(basket(12, 42, 30, 5, pre=pre) + basket(46, 42, 30, 3, pre=pre))
    # desk
    b.append(R(70, H - 66, 100, 8, '#9a6a3a', **sw(2)))
    b.append(R(76, H - 58, 6, 22, '#7a5430', **sw(1.6)) + R(158, H - 58, 6, 22, '#7a5430', **sw(1.6)))
    b.append(scroll_el(128, H - 72, 44, -4))
    b.append(tito(122, 84, .52, expr='dot', la=(-26, 18), ra=(24, 4), front=False))
    b.append(nico(30, 100, .4, expr='dot', la=(-24, 16), ra=(24, -26)))
    b.append(sofia(190, 100, .4, expr='dot', la=(-24, -26), ra=(24, 16)))
    b.append(toni(60, 102, .38, expr='dot'))
    b.append(leo(166, 92, .32))
    b.append(becco(100, H - 50, .22, wings='down'))
    return H, defs, ''.join(b), 'Tito Livio con i suoi rotoli'


CARDS = {
    '55': ('ENIGMA', 'IL PONTE DI PIETRA', scene55, None),
    '15': ('RISPOSTA', 'OLTRE IL FIUME', scene15, 'Risposta a: IL PONTE DI PIETRA'),
    '63': ('OGGETTO BLU', 'LA CAPSA CHIUSA', scene63, None),
    '64': ('ENIGMA', 'IL CENSO DI PATAVIUM', scene64, None),
    '500': ('RISPOSTA', 'LO SCRIGNO SI APRE', scene500, 'Risposta a: IL CENSO DI PATAVIUM'),
    '65': ('OGGETTO ROSSO', 'LA CHIAVE DI BRONZO', scene65, None),
    '128': ('COMBINAZIONE', 'LA CAPSA SI APRE!', scene128, 'Combinazione: CHIAVE + CAPSA'),
    '60': ('ENIGMA', 'LE CESTE DEI LIBRI', scene60, None),
    '35': ('RISPOSTA', 'TITO LIVIO!', scene35, 'Risposta a: LE CESTE DEI LIBRI'),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    defH = {'55': 166, '15': 130, '63': 140, '64': 135, '500': 135, '65': 125, '128': 135, '60': 168, '35': 135}
    out = {}
    for n, (typ, title, fn, strip) in CARDS.items():
        H = float(Hs.get(n, defH[n]))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=strip)
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        assert not re.search(r'<text[^>]*>[^<]*\d', art), n
        out[n] = html
    json.dump(out, open(HERE + '/../ep2a_new.json', 'w'), ensure_ascii=False)
    print('written', {k: Hs.get(k, defH[k]) for k in out})
