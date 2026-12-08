import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, leo, toni, becco
from common import card_front, svg, hid

W = 215
TEXTS = json.load(open(HERE + '/../a1a_new_texts.json'))


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def sw(s=1):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def sparkle(x, y, s=1):
    return P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (f(x), f(y - 5 * s)), '#fff6c0', stroke='#e9b84a', stroke_width=.7)


def person(x, yb, s=1, robe='#a8322a', hat='#a8322a', beard=False, arm=None, hatkind='cap'):
    """small stylised Venetian noble, feet at yb."""
    b = []
    b.append(P('M-9 0 L-7 -22 Q0 -27 7 -22 L9 0 Z', robe, **sw(1.2)))
    b.append(P('M-3 -22 L0 -12 L3 -22', '#f7ecd0', stroke='none'))
    b.append(C(0, -30, 6, SK, **sw(1.2)))
    if beard:
        b.append(P('M-5 -29 Q0 -17 5 -29 Z', '#f4f0e6', **sw(.8)))
    if hatkind == 'cap':
        b.append(P('M-6.5 -32 Q0 -42 6.5 -32 Z', hat, **sw(1.2)))
    else:
        b.append(P('M-6.5 -32 Q-7 -41 0 -42 Q7 -41 6.5 -32 Z', hat, **sw(1.2)))
    b.append(C(-2, -30, .9, '#2a1a10', stroke='none') + C(2, -30, .9, '#2a1a10', stroke='none'))
    if arm:
        b.append(P('M7 -20 L%s %s' % (arm[0], arm[1]), 'none', stroke=robe, stroke_width=3.2, stroke_linecap='round'))
        b.append(C(arm[0], arm[1], 1.8, SK, **sw(.8)))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(yb), f(s)))


def chancellor(x, yb, s=1):
    return person(x, yb, s, robe='#7a2f6a', hat='#7a2f6a', beard=True, hatkind='cap')


def marble(y0, H, pre):
    o = [R(0, y0, W, H - y0, 'url(#%sfl)' % pre)]
    for i in range(-2, 9):
        o.append(P('M%s %s L%s %s' % (f(i * 30), f(H), f(60 + i * 12), f(y0)), 'none', stroke='#c9b78f', stroke_width=.8, stroke_opacity=.7))
    for k in range(1, 4):
        yy = y0 + (H - y0) * k / 4.0
        o.append(L(0, yy, W, yy, '#c9b78f', .8, stroke_opacity=.7))
    return ''.join(o)


def tesserae(rnd, x0, y0, x1, y1, n=140):
    o = []
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1)
        o.append(R(x, y, 2.4, 2.4, rnd.choice(['#f6d878', '#d9a93a', '#fbe9a0', '#c8902a']), opacity=.7))
    return ''.join(o)


def scroll_obj(cx, cy, w, h, rot=0, seal=True, lines=True):
    b = [P('M%s %s L%s %s L%s %s L%s %s Z' % (f(-w / 2), f(-h / 2), f(w / 2), f(-h / 2), f(w / 2), f(h / 2), f(-w / 2), f(h / 2)), '#f6e8c0', **sw(1.2))]
    for sx in (-w / 2, w / 2):
        b.append(R(sx - 3, -h / 2 - 2, 6, h + 4, '#d9b46a', rx=3, **sw(1.1)))
    if lines:
        for i in range(5):
            y = -h / 2 + 5 + i * (h - 10) / 4.0
            b.append(P('M%s %s q4 -2 8 0 t8 0 t8 0 t8 0 t6 0' % (f(-w / 2 + 8), f(y)), 'none', stroke='#6b4a2a', stroke_width=.9, stroke_opacity=.8))
    if seal:
        b.append(C(0, h / 2 - 2, 5, '#b8312a', **sw(1)))
        b.append(P('M-2 %s L-4 %s M2 %s L4 %s' % (f(h / 2 + 2), f(h / 2 + 9), f(h / 2 + 2), f(h / 2 + 9)), 'none', stroke='#b8312a', stroke_width=2))
    return G(*b, transform='translate(%s %s) rotate(%s)' % (f(cx), f(cy), f(rot)))


def quill_obj(cx, cy, s=1, rot=0):
    b = [P('M-12 0 L-10 -8 L10 -8 L12 0 Q0 6 -12 0 Z', '#3a3550', **sw(1.1))]
    b.append(E(0, -8, 10, 2.5, '#26233a', **sw(.8)))
    b.append(P('M0 -8 Q24 -30 30 -62 Q10 -50 2 -24 Z', '#fdfaf0', **sw(1.2)))
    b.append(P('M0 -8 Q26 -33 30 -62', 'none', stroke='#c9b78f', stroke_width=1))
    for i in range(5):
        b.append(P('M%s %s l-7 -3' % (f(8 + i * 4.2), f(-24 - i * 7)), 'none', stroke='#c9b78f', stroke_width=.7))
    return G(*b, transform='translate(%s %s) rotate(%s) scale(%s)' % (f(cx), f(cy), f(rot), f(s)))


def basil_bg(pre, H, fy, rnd, lamp=True):
    defs = lg(pre + 'gold', [(0, '#f6d878', 1), (1, '#d9a93a', 1)])
    defs += lg(pre + 'fl', [(0, '#efe0bb', 1), (1, '#d8c394', 1)])
    b = [R(0, 0, W, fy + 1, 'url(#%sgold)' % pre), tesserae(rnd, 0, 0, W, fy, 170)]
    for i, ax in enumerate([36, 108, 180]):
        b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (f(ax - 24), f(fy), f(ax - 24), f(52), f(ax), f(14), f(ax + 24), f(52), f(ax + 24), f(fy)), '#b87a22', fill_opacity=.45, **sw(1.3)))
        b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (f(ax - 18), f(fy), f(ax - 18), f(54), f(ax), f(23), f(ax + 18), f(54), f(ax + 18), f(fy)), '#3f6fa8' if i == 1 else '#7c4f8a', fill_opacity=.5, stroke='none'))
        b.append(sparkle(ax, 40, 1.1))
    for px in (12, 72, 144, 203):
        b.append(R(px - 4, 28, 8, fy - 28, '#c4a06a', rx=2, **sw(1.2)))
        b.append(R(px - 6, 24, 12, 6, '#a9824a', rx=1.5, **sw(1)))
    b.append(marble(fy, H, pre))
    if lamp:
        b.append(L(108, 0, 108, 18, OUT, 1.2))
        b.append(P('M100 22 Q108 34 116 22 Z', '#f4c64e', **sw(1.2)))
    return defs, ''.join(b)


def scene60(H):
    pre = 'c60_'
    rnd = random.Random(60)
    fy = H * .6
    defs, bg = basil_bg(pre, H, fy, rnd)
    b = [bg]
    # lectern + scroll (hidden 21)
    b.append(P('M24 %s L48 %s L46 %s L26 %s Z' % (f(fy + 30), f(fy + 30), f(fy - 6), f(fy - 6)), '#8a5a34', **sw(1.3)))
    b.append(P('M16 %s L58 %s L54 %s L20 %s Z' % (f(fy - 6), f(fy - 6), f(fy - 22), f(fy - 22)), '#a8723e', **sw(1.3)))
    b.append(scroll_obj(37, fy - 15, 30, 12, rot=-8, seal=True))
    b.append(hid(37, fy - 30, 21))
    # table with inkwell + quill (hidden 17)
    b.append(R(150, fy + 6, 44, 5, '#a8723e', **sw(1.2)))
    b.append(R(154, fy + 11, 4, 26, '#8a5a34', **sw(1)))
    b.append(R(186, fy + 11, 4, 26, '#8a5a34', **sw(1)))
    b.append(quill_obj(172, fy + 6, .42, 0))
    b.append(hid(176, fy - 26, 17))
    # nobles in the nave
    b.append(person(100, fy + 20, .9, robe='#a8322a', hat='#a8322a'))
    b.append(person(128, fy + 24, .9, robe='#2a3f6a', hat='#2a3f6a'))
    b.append(chancellor(84, fy + 30, 1.0))
    b.append(nico(60, H - 38, .42, expr='dot'))
    b.append(sofia(124, H - 34, .42, expr='dot'))
    b.append(leo(162, H - 30, .32, wing='small'))
    # Becco peeking from the arch
    b.append(becco(150, 36, .26, flip=False, wings='down', legs_on=False))
    b.append(sparkle(20, 60, 1))
    return H, defs, ''.join(b), 'Interno della basilica di San Marco con mosaici d\'oro'


def scene17(H):
    pre = 'c17_'
    defs = lg(pre + 'bg', [(0, '#fbe7c0', 1), (1, '#e9cf9a', 1)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(R(0, H * .72, W, H * .28, '#9a6a3c'))
    b.append(L(0, H * .72, W, H * .72, OUT, 1.6))
    b.append(P('M52 %s Q107 %s 163 %s L156 %s L58 %s Z' % (f(H * .72), f(H * .6), f(H * .72), f(H * .8), f(H * .8)), '#b8312a', **sw(1.6)))
    b.append(quill_obj(100, H * .68, 1.35, -10))
    for sx, sy in [(30, 30), (180, 38), (160, 100)]:
        b.append(sparkle(sx, sy, 1.2))
    return H, defs, ''.join(b), 'Una penna d\'oca nel calamaio'


def scene21(H):
    pre = 'c21_'
    defs = lg(pre + 'bg', [(0, '#e6d3f0', 1), (1, '#bfa6d6', 1)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(R(0, H * .78, W, H * .22, '#8a5a34'))
    b.append(L(0, H * .78, W, H * .78, OUT, 1.6))
    b.append(scroll_obj(107, H * .5, 120, H * .52, rot=-3, seal=True))
    for sx, sy in [(24, 70), (190, 30), (176, 112)]:
        b.append(sparkle(sx, sy, 1.2))
    return H, defs, ''.join(b), 'Una pergamena con il sigillo rosso'


def scene38(H):
    pre = 'c38_'
    rnd = random.Random(38)
    fy = H * .62
    defs, bg = basil_bg(pre, H, fy, rnd)
    b = [bg]
    # desk
    b.append(R(52, fy - 6, 110, 8, '#a8723e', **sw(1.3)))
    b.append(R(58, fy + 2, 5, 22, '#8a5a34', **sw(1)))
    b.append(R(151, fy + 2, 5, 22, '#8a5a34', **sw(1)))
    b.append(scroll_obj(107, fy - 12, 46, 14, rot=0, seal=True))
    # new doge in gold with corno
    px, py = 128, fy + 8
    b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Z' % (px - 17, py, px - 14, py - 46, px, py - 52, px + 14, py - 46, px + 17, py), '#e9b84a', **sw(1.5)))
    b.append(P('M%s %s L%s %s L%s %s Z' % (px - 5, py - 44, px, py - 30, px + 5, py - 44), '#fdf3d0', stroke='none'))
    b.append(C(px, py - 58, 11, SK, **sw(1.5)))
    b.append(P('M%s %s Q%s %s %s %s Q%s %s %s %s Z' % (px - 12, py - 62, px - 14, py - 82, px - 3, py - 90, px + 10, py - 78, px + 12, py - 62), '#f4d060', **sw(1.5)))
    b.append(P('M%s %s Q%s %s %s %s' % (px - 3, py - 90, px + 2, py - 96, px + 4, py - 90), 'none', **sw(1.5)))
    b.append(C(px - 4, py - 58, 1.4, '#2a1a10', stroke='none') + C(px + 4, py - 58, 1.4, '#2a1a10', stroke='none'))
    b.append(P('M%s %s Q%s %s %s %s' % (px - 4, py - 53, px, py - 50, px + 4, py - 53), 'none', stroke=OUT, stroke_width=1.2))
    b.append(P('M%s %s L%s %s' % (px - 14, py - 38, px - 28, py - 24), 'none', stroke='#e9b84a', stroke_width=5, stroke_linecap='round'))
    b.append(chancellor(70, fy + 14, 1.5))
    b.append(quill_obj(82, fy - 6, .34, 20))
    b.append(nico(26, H - 30, .42, expr='happy'))
    b.append(sofia(188, H - 28, .42, expr='happy'))
    b.append(leo(106, H - 24, .32, wing='small'))
    b.append(sparkle(150, 40, 1.1)); b.append(sparkle(30, 70, 1))
    return H, defs, ''.join(b), 'Il nuovo doge giura nella basilica davanti al Cancellier Grande'


def die(x, y, s=1):
    b = [R(-5, -5, 10, 10, '#fdf8ee', rx=2, **sw(1))]
    for (dx, dy) in [(-2.4, -2.4), (2.4, 2.4), (0, 0), (-2.4, 2.4), (2.4, -2.4)]:
        b.append(C(dx, dy, .9, '#2a1a10', stroke='none'))
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def handicon(x, y, s=1):
    b = [P('M-4 5 L-5 -1 L-5 -5 M-2 -1 L-2.4 -7 M1 -1 L1.2 -7 M4 -1 L4.6 -5 M-5 -1 Q-6 4 -2 6 L4 6 Q7 4 4.6 -1', 'none', **sw(1.2))]
    return G(*b, transform='translate(%s %s) scale(%s)' % (f(x), f(y), f(s)))


def scene70(H):
    pre = 'c70_'
    defs = lg(pre + 'bg', [(0, '#fbe7c0', 1), (1, '#e9cf9a', 1)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(R(0, H - 26, W, 26, '#8a5a34'))
    b.append(L(0, H - 26, W, H - 26, OUT, 1.6))
    # ledger open
    b.append(P('M8 %s L8 8 L104 12 L104 %s Z' % (f(H - 18), f(H - 14)), '#fdf6e3', **sw(1.5)))
    b.append(P('M206 %s L206 8 L106 12 L106 %s Z' % (f(H - 18), f(H - 14)), '#fdf6e3', **sw(1.5)))
    b.append(L(105, 12, 105, H - 14, OUT, 1.5))
    rom = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']
    dice = {0, 1, 3, 5, 7}
    rowh = (H - 48) / 5.0
    for i, rn in enumerate(rom):
        col = i // 5; r = i % 5
        x0 = 16 if col == 0 else 114
        y = 28 + r * rowh
        b.append(T('text', rn, x=x0, y=y + 4, font_family='serif', font_weight=700, font_size=9, fill='#5a3a1e', stroke='none'))
        b.append(L(x0 + 22, y + 4, x0 + 62, y + 4, '#8aa8c8', 1.4))
        if i in dice:
            b.append(die(x0 + 76, y, 1.0))
        else:
            b.append(handicon(x0 + 76, y, .9))
    b.append(P('M95 %s L95 %s L100 %s L105 %s Z' % (f(H - 14), f(H - 4), f(H - 8), f(H - 14)), '#b8312a', **sw(1)))
    return H, defs, ''.join(b), 'Il registro con dieci righe: alcune con un dado, altre con una mano'


def scene72(H):
    pre = 'c72_'
    defs = lg(pre + 'bg', [(0, '#f1e0b8', 1), (1, '#d9bf86', 1)])
    defs += lg(pre + 'st', [(0, '#efe6d2', 1), (1, '#cfc2a2', 1)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    # stone plaque
    b.append(P('M16 %s L16 14 Q107 4 198 14 L198 %s Z' % (f(H - 14), f(H - 14)), 'url(#%sst)' % pre, **sw(1.8)))
    b.append(P('M24 %s L24 22 Q107 13 190 22 L190 %s Z' % (f(H - 22), f(H - 22)), 'none', stroke='#a8987a', stroke_width=1.2))
    # lion relief
    b.append(C(107, 38, 17, '#e39a3b', **sw(1.3)))
    b.append(C(107, 40, 11, '#f4c64e', **sw(1.2)))
    b.append(C(103, 38, 1.5, '#2a1a10', stroke='none') + C(111, 38, 1.5, '#2a1a10', stroke='none'))
    b.append(P('M105 44 Q107 47 109 44', 'none', stroke=OUT, stroke_width=1.2))
    b.append(C(95, 26, 5, '#e39a3b', **sw(1.1)) + C(119, 26, 5, '#e39a3b', **sw(1.1)))
    yb = H - 34
    b.append(T('text', '1423', x=58, y=yb, text_anchor='middle', font_family='Bangers', font_size=24, fill='#27407a', stroke='none'))
    b.append(T('text', '1457', x=158, y=yb, text_anchor='middle', font_family='Bangers', font_size=24, fill='#27407a', stroke='none'))
    # ribbon between
    b.append(P('M82 %s Q107 %s 132 %s' % (f(yb - 8), f(yb - 20), f(yb - 8)), 'none', stroke='#b8312a', stroke_width=5, stroke_linecap='round'))
    b.append(P('M82 %s Q107 %s 132 %s' % (f(yb - 8), f(yb - 20), f(yb - 8)), 'none', stroke='#f6d4c8', stroke_width=1.2, stroke_dasharray='2 5'))
    b.append(T('text', '? anni', x=107, y=yb + 14, text_anchor='middle', font_family='Bangers', font_size=15, fill='#7c4f8a', stroke='none'))
    b.append(sparkle(186, 30, 1.1))
    return H, defs, ''.join(b), 'Una lapide con due date e la scritta "? anni" tra di esse'


def scene34(H):
    pre = 'c34_'
    rnd = random.Random(34)
    fy = H * .62
    defs, bg = basil_bg(pre, H, fy, rnd)
    b = [bg]
    for i, c in enumerate(['#b8312a', '#27407a', '#e9b84a', '#3f8a5a', '#b8312a', '#27407a']):
        x = 14 + i * 34
        b.append(P('M%s 12 L%s 12 L%s 28 Z' % (x, x + 20, x + 10), c, **sw(1)))
    b.append(L(0, 12, W, 12, OUT, 1))
    b.append(nico(40, H - 30, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(76, H - 30, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(toni(112, H - 30, .5, expr='happy', la=(-30, -30), ra=(30, -30)))
    b.append(person(150, fy + 30, 1.5, robe='#e9b84a', hat='#f4d060', hatkind='corno'))
    b.append(chancellor(186, fy + 30, 1.2))
    b.append(leo(96, 62, .4, wing='small'))
    b.append(becco(196, 30, .24, flip=False, wings='up', legs_on=False))
    for sx, sy in [(20, 60), (130, 44), (176, 70)]:
        b.append(sparkle(sx, sy, 1.2))
    return H, defs, ''.join(b), 'La festa nella basilica per il nuovo doge'


CARDS = {
    '60': ('LUOGO', 'SAN MARCO', scene60),
    '17': ('OGGETTO ROSSO', "LA PENNA D'OCA", scene17),
    '21': ('OGGETTO BLU', 'LA PERGAMENA', scene21),
    '38': ('COMBINAZIONE', 'IL GIURAMENTO', scene38),
    '70': ('ENIGMA', 'LA SORTE', scene70),
    '72': ('ENIGMA', 'QUANTI ANNI?', scene72),
    '34': ('RISPOSTA', 'VITTORIA!', scene34),
}
STRIP = {'38': 'Combinazione: PENNA + PERGAMENA', '34': 'Risposta a: QUANTI ANNI?'}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    out = {}
    for n, (typ, title, fn) in CARDS.items():
        H = float(Hs.get(n, 150))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=STRIP.get(n))
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        allowed = {'60': ['17', '21'], '72': ['1423', '1457']}.get(n, [])
        digs = re.findall(r'<text[^>]*>([^<]*\d[^<]*)</text>', art)
        assert sorted(digs) == sorted(allowed), (n, digs)
        out[n] = html
    json.dump(out, open(HERE + '/../a1a_new.json', 'w'), ensure_ascii=False)
    print('written', {k: Hs.get(k, 150) for k in out})
