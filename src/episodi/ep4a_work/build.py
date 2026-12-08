import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, toni, leo, becco, house, roof, sack, amphora, roman, cloud, star
from common import card_front, svg, hid
W = 215
TEXTS = json.load(open(HERE + '/../ep4a_new_texts.json'))


def lg(gid, stops):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c) for (o, c) in stops)
    return T('linearGradient', st, id=gid, x1=0, y1=0, x2=0, y2=1)


def sw(s=1.5):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def waves(rnd, n, y0, y1, op=.5):
    o = []
    for _ in range(n):
        x = rnd.uniform(4, 200); y = rnd.uniform(y0, y1); w = rnd.uniform(8, 18)
        o.append(P('M%s %s q%s -2 %s 0' % (f(x), f(y), f(w / 2), f(w)), 'none', stroke='#fff', stroke_width=1.1, stroke_opacity=op, stroke_linecap='round'))
    return ''.join(o)


def sky_sea(pre, H, hz, seed=1):
    defs = lg(pre + 's', [(0, '#8fc4ec'), (1, '#ffe9bf')]) + lg(pre + 'w', [(0, '#5fb0c6'), (1, '#2f78a8')])
    b = [R(0, 0, W, hz + 1, 'url(#%ss)' % pre), R(0, hz, W, H - hz, 'url(#%sw)' % pre)]
    b.append(cloud(40, 18, .8)); b.append(cloud(160, 26, .6))
    b.append(waves(random.Random(seed), 16, hz + 6, H - 4))
    return defs, b


def ship(x, y, s=1.0, sail=True):
    b = []
    b.append(P('M-44 -4 L44 -4 L36 18 L-36 18 Z', '#8a5a34', **sw(2)))
    b.append(P('M-44 -4 L44 -4', 'none', stroke='#e9c46a', stroke_width=2))
    b.append(L(0, -4, 0, -62, '#5a3a20', 3))
    if sail:
        b.append(P('M-2 -60 Q36 -50 34 -14 L-2 -14 Z', '#fbf1d6', **sw(1.8)))
        b.append(P('M-2 -44 L33 -38 M-2 -30 L34 -26', 'none', stroke='#d9472f', stroke_width=3))
    b.append(P('M0 -62 L14 -58 L0 -54 Z', '#d9472f', **sw(1)))
    for i in range(5):
        b.append(C(-30 + i * 15, 6, 2.2, '#2a1a10', stroke='none'))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def dock(x, y, w, h):
    b = [R(x, y, w, h, '#b88a5a', **sw(2))]
    for i in range(1, int(w // 18)):
        b.append(L(x + i * 18, y, x + i * 18, y + h, '#8a5e36', 1.3))
    for px in (x + 6, x + w - 12):
        b.append(R(px, y + h - 2, 7, 22, '#6e4a2c', **sw(1.5)))
    return G(*b)


def chest(x, y, s=1, lock=True, open_=False, col='#8c5a34', band='#4f74a8'):
    b = []
    b.append(R(-22, -26, 44, 26, col, rx=3, **sw(2)))
    for bx in (-14, 8):
        b.append(R(bx, -26, 6, 26, band, **sw(1.5)))
    if open_:
        b.append(P('M-22 -26 L-20 -50 L20 -50 L22 -26 Z', '#a8703f', **sw(2)))
        b.append(R(-14, -50, 6, 24, band, **sw(1.2)))
    else:
        b.append(P('M-22 -26 Q0 -44 22 -26 Z', '#a8703f', **sw(2)))
        b.append(P('M-14 -29 Q-11 -37 -8 -33 M8 -33 Q11 -37 14 -29', 'none', stroke=band, stroke_width=5))
    if lock:
        b.append(R(-5, -30, 10, 10, '#e9c46a', rx=2, **sw(1.5)))
        b.append(C(0, -26, 1.6, '#2a1a10', stroke='none'))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def sparkles(pts):
    return ''.join(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7) for sx, sy in pts)


def banner(x, y, w=24, h=32):
    b = [R(x, y, w, h, '#c4372b', **sw(1.6)), P('M%s %s l%s %s l%s %s' % (f(x), f(y + h), f(w / 2), f(-8), f(w / 2), f(8)), '#c4372b', **sw(1.2))]
    b.append(E(x + w / 2, y + h * .5, 7, 5, '#f4c64e', **sw(1)))
    b.append(P('M%s %s q4 -10 8 -3 q4 -7 6 3' % (f(x + w / 2 - 7), f(y + h * .45)), 'none', stroke='#f4c64e', stroke_width=2.4))
    return G(*b)


# ---------------------------------------------------------------- 50
def s50(H):
    pre = 'c50_'; hz = 70
    defs, b = sky_sea(pre, H, hz, 50)
    b.append(ship(60, hz + 38, 1.0))
    b.append(P('M150 %s L215 %s L215 %s L150 %s Z' % (hz - 4, hz - 4, H, H), '#d8c08e'))
    b.append(dock(100, hz + 38, 115, 14))
    b.append(house(158, hz + 38, 52, 44, wall='#efe0bc', rcol='#c8683f', win=False))
    b.append(R(110, hz + 6, 4, 32, '#5a3a20'))
    b.append(chest(150, hz + 38, .9, lock=True))
    b.append(hid(150, hz + 22, 54))
    b.append(roman(108, hz + 38, 1.3, col='#4f74a8', arms='up'))
    b.append(hid(108, hz - 12, 52))
    b.append(leo(34, 34, .38, wing='small'))
    b.append(sofia(176, H - 6, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sparkles([(90, 14), (180, 22)]))
    return H, defs, ''.join(b), 'Il porto di Rialto'


# ---------------------------------------------------------------- 52
def s52(H):
    pre = 'c52_'; hz = 80
    defs, b = sky_sea(pre, H, hz, 52)
    b.append(P('M0 %s L215 %s L215 %s L0 %s Z' % (hz + 30, hz + 30, H, H), '#c9a56c'))
    b.append(ship(150, hz + 26, .8))
    b.append(roman(70, H - 6, 2.3, col='#4f74a8', arms='carry'))
    b.append(sack(130, H - 8, 1.3))
    b.append(sack(155, H - 6, 1.1))
    b.append(amphora(184, H - 6, 1.1))
    b.append(becco(190, 40, .32, wings='down', flip=True))
    return H, defs, ''.join(b), 'Il mercante'


# ---------------------------------------------------------------- 54
def s54(H):
    pre = 'c54_'; hz = 60
    defs, b = sky_sea(pre, H, hz, 54)
    b.append(R(0, hz + 20, W, H - hz - 20, '#b88a5a'))
    for i in range(1, 12):
        b.append(L(i * 19, hz + 20, i * 19, H, '#8a5e36', 1.3))
    b.append(chest(108, H - 14, 2.3, lock=True))
    b.append(sparkles([(40, 30), (175, 40), (150, 16)]))
    return H, defs, ''.join(b), 'La cassa sigillata'


# ---------------------------------------------------------------- 56 (enigma)
def plaque(x, y, w, h, txt):
    return G(R(x - 3, y + h, 6, 40, '#6e4a2c', **sw(1.6)), R(x, y, w, h, '#fdf6e3', rx=4, **sw(2)),
             T('text', txt, x=x + w / 2, y=y + h * .68, text_anchor='middle', font_family='Comic Neue', font_weight=700, font_size=26, fill='#8a2a1a', stroke='none'))


def s56(H):
    pre = 'c56_'; hz = 60
    defs, b = sky_sea(pre, H, hz, 56)
    b.append(dock(0, H - 44, W, 44))
    b.append(plaque(22, 36, 70, 40, '811'))
    b.append(plaque(124, 36, 70, 40, '828'))
    b.append(T('text', 'RIALTO', x=57, y=34, text_anchor='middle', font_family='Comic Neue', font_weight=700, font_size=9, fill='#3b2416', stroke='none'))
    b.append(T('text', 'DALL\'EGITTO', x=159, y=34, text_anchor='middle', font_family='Comic Neue', font_weight=700, font_size=9, fill='#3b2416', stroke='none'))
    b.append(becco(110, H - 60, .3, wings='down'))
    b.append(sofia(110, H - 6, .42, expr='dot'))
    return H, defs, ''.join(b), 'Le due targhe'


# ---------------------------------------------------------------- 17
def s17(H):
    pre = 'c17_'; hz = 60
    defs, b = sky_sea(pre, H, hz, 17)
    b.append(ship(50, hz + 30, .8))
    b.append(dock(0, H - 40, W, 40))
    b.append(nico(80, H - 24, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(125, H - 24, .5, expr='happy', ra=(26, -34), la=(-22, 16)))
    b.append(leo(180, 36, .4))
    b.append(sparkles([(30, 20), (110, 14), (200, 70)]))
    return H, defs, ''.join(b), 'Giusto'


# ---------------------------------------------------------------- 13 (key)
def s13(H):
    pre = 'c13_'
    defs = lg(pre + 'b', [(0, '#ffe9bf'), (1, '#c9a56c')])
    b = [R(0, 0, W, H, 'url(#%sb)' % pre)]
    b.append(C(108, H / 2, 54, '#fff3b0', opacity=.5, stroke='none'))
    k = []
    k.append(C(-34, 0, 20, '#d9472f', **sw(3)))
    k.append(C(-34, 0, 9, '#ffe9bf', **sw(2.5)))
    k.append(R(-14, -5, 70, 10, '#d9472f', rx=3, **sw(3)))
    k.append(R(40, 4, 8, 16, '#d9472f', **sw(2.5)))
    k.append(R(24, 4, 8, 12, '#d9472f', **sw(2.5)))
    b.append(G(*k, transform='translate(105 %s) rotate(-12)' % f(H / 2)))
    b.append(sparkles([(40, 20), (170, 30), (160, H - 20)]))
    return H, defs, ''.join(b), 'La chiave'


# ---------------------------------------------------------------- 16/18/114 are clones
# ---------------------------------------------------------------- 67
def s67(H):
    pre = 'c67_'
    defs = lg(pre + 'b', [(0, '#6b4a2c'), (1, '#c9a56c')])
    defs += T('radialGradient', T('stop', offset=0, stop_color='#fff6c0') + T('stop', offset=1, stop_color='#ffe08a', stop_opacity=0), id=pre + 'g', cx=.5, cy=.5, r=.5)
    b = [R(0, 0, W, H, 'url(#%sb)' % pre)]
    b.append(C(108, 56, 70, 'url(#%sg)' % pre, stroke='none'))
    for i in range(7):
        a = math.radians(-160 + i * 22)
        b.append(L(108, 80, 108 + 90 * math.cos(a), 80 + 90 * math.sin(a), '#fff3b0', 2, opacity=.6))
    b.append(chest(108, H - 12, 2.1, lock=False, open_=True))
    b.append(G(banner(-12, -34, 24, 30), transform='translate(108 %s)' % f(H - 90)))
    b.append(leo(40, 44, .4, eyes='open', mouth='oh'))
    b.append(sparkles([(160, 24), (180, 70), (60, 90)]))
    return H, defs, ''.join(b), 'La cassa aperta'


# ---------------------------------------------------------------- 74 (enigma)
def s74(H):
    pre = 'c74_'; hz = 60
    defs = lg(pre + 's', [(0, '#8fc4ec'), (1, '#ffe9bf')])
    b = [R(0, 0, W, H, 'url(#%ss)' % pre)]
    b.append(cloud(150, 16, .7))
    b.append(R(0, H - 30, W, 30, '#d8c08e'))
    b.append(house(120, H - 28, 80, 50, wall='#efe0bc', rcol='#c8683f'))
    # chapel under construction
    b.append(R(20, H - 80, 60, 50, '#efe0bc', **sw(2)))
    b.append(P('M20 %s L50 %s L80 %s Z' % (H - 80, H - 100, H - 80), 'none', **sw(2)))
    for i in range(4):
        b.append(L(16 + i * 22, H - 28, 16 + i * 22, H - 108, '#8a5e36', 3))
    for j in range(3):
        b.append(L(16, H - 50 - j * 24, 82, H - 50 - j * 24, '#8a5e36', 3))
    b.append(plaque(30, 24, 62, 34, '697'))
    b.append(plaque(112, 24, 62, 34, '828'))
    b.append(toni(160, H - 8, .4, expr='happy'))
    b.append(becco(100, H - 38, .26, wings='down'))
    return H, defs, ''.join(b), 'Il muro del cantiere'


# ---------------------------------------------------------------- 131
def s131(H):
    pre = 'c131_'; hz = 80
    defs = lg(pre + 's', [(0, '#8aa6d8'), (.6, '#ffd69a'), (1, '#fff0b8')])
    b = [R(0, 0, W, H, 'url(#%ss)' % pre)]
    b.append(R(0, H - 36, W, 36, '#d8c08e'))
    b.append(house(52, H - 34, 70, 52, wall='#efe0bc', rcol='#c8683f'))
    b.append(house(128, H - 34, 62, 40, wall='#e8d5b0', rcol='#b9503a', win=False))
    b.append(R(94, H - 66, 3, 34, '#5a3a20'))
    b.append(G(banner(-12, -30, 28, 36), transform='translate(95 %s)' % f(H - 40)))
    for i in range(8):
        b.append(P('M%s 6 l5 10 l5 -10 Z' % (6 + i * 28), ['#e2573a', '#f4c64e', '#4f74a8', '#5f9a5a'][i % 4], **sw(1)))
    b.append(L(0, 6, W, 6, OUT, 1.2))
    b.append(nico(30, H - 8, .46, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(66, H - 8, .46, expr='happy', ra=(26, -34), la=(-22, 16)))
    b.append(toni(186, H - 8, .4, expr='happy'))
    b.append(leo(150, 48, .4))
    b.append(sparkles([(40, 50), (190, 60), (110, 30)]))
    return H, defs, ''.join(b), 'La cappella del doge'


CARDS = {
    '50': ('LUOGO', 'RIALTO, ANNO 828', s50, None),
    '52': ('PERSONAGGIO', 'IL MERCANTE', s52, None),
    '54': ('OGGETTO BLU', 'LA CASSA SIGILLATA', s54, None),
    '56': ('ENIGMA', 'LE DUE TARGHE', s56, 'digits'),
    '17': ('RISPOSTA', 'GIUSTO!', s17, None),
    '13': ('OGGETTO ROSSO', 'LA CHIAVE DEL MAGAZZINO', s13, None),
    '67': ('COMBINAZIONE', 'LA CASSA APERTA', s67, None),
    '74': ('ENIGMA', 'IL MURO DEL CANTIERE', s74, 'digits'),
    '131': ('RISPOSTA', 'VITTORIA!', s131, None),
}
STRIP = {'17': 'Risposta a: LE DUE TARGHE', '131': 'Risposta a: IL MURO DEL CANTIERE', '67': 'Combinazione: CHIAVE + CASSA'}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    out = {}
    for n, (typ, title, fn, flag) in CARDS.items():
        H = float(Hs.get(n, 150))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=STRIP.get(n))
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        if flag != 'digits':
            a2 = re.sub(r'<text[^>]*>(52|54)</text>', '', art)
            assert not re.search(r'<text[^>]*>[^<]*\d', a2) or n == '50', n
        out[n] = html
    json.dump(out, open(HERE + '/../ep4a_new.json', 'w'), ensure_ascii=False)
    print('written')
