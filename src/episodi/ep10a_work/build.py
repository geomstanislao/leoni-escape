import os, sys, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../g2611_work')
sys.path.insert(0, HERE + '/../../escA')
from lib import T, G, R, C, E, P, L, INK, f, OUT, SK, nico, sofia, toni, leo, becco
from common import card_front, svg, hid, tx

W = 215
TEXTS = json.load(open(HERE + '/../ep10a_new_texts.json'))


def lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    st = ''.join(T('stop', offset='%d%%' % int(o * 100), stop_color=c, stop_opacity=op) for (o, c, op) in stops)
    return T('linearGradient', st, id=gid, x1=x1, y1=y1, x2=x2, y2=y2)


def sw(s=1):
    return dict(stroke=OUT, stroke_width=s, stroke_linejoin='round', stroke_linecap='round')


def bell(cx, top, w, h, pre, fill='url(#%sbr)', clap=True):
    """bell hanging at cx, from y=top; width w, height h"""
    b = []
    hw = w / 2.0
    d = 'M%s %s Q%s %s %s %s Q%s %s %s %s L%s %s Q%s %s %s %s Q%s %s %s %s Z' % (
        f(cx - hw * .42), f(top), f(cx - hw * .5), f(top + h * .35), f(cx - hw * .7), f(top + h * .72),
        f(cx - hw * .95), f(top + h * .86), f(cx - hw), f(top + h),
        f(cx + hw), f(top + h),
        f(cx + hw * .95), f(top + h * .86), f(cx + hw * .7), f(top + h * .72),
        f(cx + hw * .5), f(top + h * .35), f(cx + hw * .42), f(top))
    b.append(P(d, fill % pre, **sw(1.4)))
    b.append(P('M%s %s Q%s %s %s %s' % (f(cx - hw * .3), f(top + h * .2), f(cx - hw * .55), f(top + h * .6), f(cx - hw * .75), f(top + h * .88)), 'none', stroke='#fff1b0', stroke_width=1.6, stroke_opacity=.8, stroke_linecap='round'))
    b.append(L(cx - hw, top + h - 3, cx + hw, top + h - 3, '#8a5f1c', 1, stroke_opacity=.7))
    if clap:
        b.append(C(cx, top + h + 1, max(2.2, w * .07), '#6b4510', **sw(1)))
    return ''.join(b)


# ---------------------------------------------------------------- 51: i voti
def scene51(H):
    pre = 'c51_'
    defs = lg(pre + 'wall', [(0, '#f3e4bf', 1), (1, '#e3cd9b', 1)])
    b = [R(0, 0, W, H, 'url(#%swall)' % pre)]
    # gilded frieze and arched windows
    b.append(R(0, 8, W, 7, '#d9a93a', stroke=OUT, stroke_width=1))
    for i in range(5):
        x = 14 + i * 42
        b.append(P('M%s 62 L%s 30 Q%s 16 %s 30 L%s 62 Z' % (x, x, x + 12, x + 24, x + 24), '#9ec8e0', **sw(1.2)))
        b.append(L(x + 12, 20, x + 12, 62, OUT, 1))
        b.append(R(x - 3, 62, 30, 4, '#cdb88a', **sw(1)))
    # floor
    b.append(R(0, 66, W, H - 66, '#d9c9a0'))
    for i in range(7):
        b.append(L(0, 70 + i * 14, W, 70 + i * 14, '#b9a578', 1, stroke_opacity=.7))
    # benches rows with few nobles
    for r, y in enumerate((74, 88, 102)):
        b.append(R(6, y, W - 12, 6, '#8a5a34', **sw(1)))
        b.append(R(6, y + 6, W - 12, 2.5, '#5f3c1e', stroke='none'))
        for k in range(10):
            if (k * 3 + r * 5) % 4 != 0:
                continue
            x = 16 + k * 19
            b.append(G(P('M%s %s q0 -10 8 -10 q8 0 8 10 Z' % (x - 8, y), '#b23a2a', **sw(1)), C(x, y - 13, 4.6, SK, **sw(1)), P('M%s %s q4 -5 9 0' % (x - 4.5, y - 15), 'none', stroke='#e8e2d4', stroke_width=2.2, stroke_linecap='round')))
    # table with three urns
    ty = H - 36
    b.append(R(14, ty, W - 28, 7, '#a06a3a', **sw(1.4)))
    b.append(R(20, ty + 7, 6, 28, '#7a4c28', **sw(1)))
    b.append(R(W - 26, ty + 7, 6, 28, '#7a4c28', **sw(1)))
    cols = [('#4f9a54', 'ok'), ('#c8402f', 'no'), ('#f4efe0', 'ast')]
    for i, (col, kind) in enumerate(cols):
        cx = 46 + i * 62
        b.append(E(cx, ty, 18, 3.4, '#3a2410', opacity=.25, stroke='none'))
        b.append(P('M%s %s Q%s %s %s %s Q%s %s %s %s Z' % (cx - 13, ty - 22, cx - 20, ty - 8, cx - 14, ty, cx, ty + 3, cx + 14, ty), col, **sw(1.5)) if False else '')
        b.append(P('M%s %s L%s %s Q%s %s %s %s L%s %s Q%s %s %s %s Z' % (cx - 12, ty - 24, cx - 16, ty - 8, cx - 16, ty, cx - 10, ty, cx + 10, ty, cx + 16, ty, cx + 16, ty - 8) + ' L%s %s Z' % (cx + 12, ty - 24), col, **sw(1.5)))
        b.append(E(cx, ty - 24, 12, 3.4, '#2a1a10', **sw(1.2)))
        # ballot balls on top
        for j, (dx, dy) in enumerate([(-5, 0), (3, -1), (8, 1)][:3]):
            b.append(C(cx + dx - 1, ty - 28 + dy, 3.3, '#fff3d0', **sw(1)))
        # symbol on urn
        if kind == 'ok':
            b.append(P('M%s %s l4 5 l8 -9' % (cx - 6, ty - 12), 'none', stroke='#ffffff', stroke_width=2.6, stroke_linecap='round', stroke_linejoin='round'))
        elif kind == 'no':
            b.append(P('M%s %s l10 10 M%s %s l-10 10' % (cx - 5, ty - 17, cx + 5, ty - 17), 'none', stroke='#ffffff', stroke_width=2.6, stroke_linecap='round'))
        else:
            b.append(L(cx - 6, ty - 11, cx + 6, ty - 11, '#8a8a8a', 2.6, stroke_linecap='round'))
    return H, defs, ''.join(b), 'La sala del Maggior Consiglio con le tre urne del voto'


# ---------------------------------------------------------------- 62: le bocche di porto
def gate_row(y, n, x0=None, pitch=9.0):
    out = []
    tot = (n - 1) * pitch + 6 + ((n - 1) // 5) * 3
    if x0 is None:
        x0 = (W - tot) / 2.0
    out.append(R(0, y - 3, W, 16, '#3f8cc0', stroke='none'))
    out.append(L(0, y - 3, W, y - 3, '#ffffff', 1, stroke_opacity=.55))
    for i in range(n):
        x = x0 + i * pitch + (i // 5) * 3
        out.append(R(x, y - 1, 6, 12, 'url(#c62_gate)', **sw(.9)))
        out.append(L(x + 1.4, y + 1, x + 1.4, y + 9, '#fff6c0', .8, stroke_opacity=.9))
    return ''.join(out)


def scene62(H):
    pre = 'c62_'
    defs = lg('c62_gate', [(0, '#ffe27a', 1), (1, '#e0a420', 1)], 0, 0, 1, 0)
    defs += lg('c62_sea', [(0, '#7fbfdc', 1), (1, '#b5e0e6', 1)])
    b = [R(0, 0, W, H, '#c9e6ea')]
    # sections: sand bands between rows
    ys = [34, 54, 92, 130]
    ns = [21, 20, 19, 18]
    names = [(18, 'LIDO'), (76, 'MALAMOCCO'), (114, 'CHIOGGIA')]
    for yy in (44, 66, 104, 142):
        pass
    # sand strips (barrier islands) between sections
    for (y0, h) in ((66, 14), (104, 14), (142, 20)):
        b.append(R(0, y0 - 2, W, h, '#ecd9a0', stroke='none'))
        b.append(L(0, y0 - 2, W, y0 - 2, '#c8ac66', 1))
        for k in range(9):
            b.append(E(10 + k * 24 + (y0 % 7), y0 + 5, 7, 2, '#d9bf80', stroke='none'))
    b.append(R(0, 44 + 8, W, 3, '#ecd9a0', stroke='none') if False else '')
    for y, n in zip(ys, ns):
        b.append(gate_row(y, n))
    # labels
    for (y, name) in names:
        b.append(T('text', name, x=107, y=y, text_anchor='middle', font_family='Comic Neue', font_weight=700, font_size=8, fill='#2a1a10', stroke='none', letter_spacing=1))
    # Lido bracket: small island between its two canals
    b.append(R(40, 45, 130, 6, '#ecd9a0', stroke='none'))
    # sea label strip
    b.append(R(0, 0, W, 4, '#3f8cc0', stroke='none'))
    return H, defs, ''.join(b), 'Le paratoie del Mose alle bocche di porto'


# ---------------------------------------------------------------- 70: la cella campanaria
def scene70(H):
    pre = 'c70_'
    defs = lg(pre + 'sky', [(0, '#8fc4e6', 1), (1, '#e8f0f0', 1)])
    defs += lg(pre + 'br', [(0, '#e9b84a', 1), (.5, '#c88a22', 1), (1, '#8a5a14', 1)], 0, 0, 1, 0)
    defs += lg(pre + 'wd', [(0, '#a8764a', 1), (1, '#6f4524', 1)])
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    for (cx, cy, s) in [(40, 30, 1), (170, 20, .8)]:
        b.append(G(E(0, 0, 22, 6, '#ffffff'), E(10, -4, 14, 5, '#ffffff'), E(-10, -3, 12, 4, '#ffffff'), opacity=.85, transform='translate(%s %s) scale(%s)' % (cx, cy, s)))
    # brick pillars left/right and arch top
    b.append(R(0, 0, 14, H, '#b9553a', **sw(1.2)))
    b.append(R(W - 14, 0, 14, H, '#b9553a', **sw(1.2)))
    for k in range(int(H / 10)):
        b.append(L(0, k * 10 + 4, 14, k * 10 + 4, '#8f3d28', .8))
        b.append(L(W - 14, k * 10 + 7, W, k * 10 + 7, '#8f3d28', .8))
    b.append(R(0, 0, W, 14, '#c9bfa0', **sw(1.4)))
    b.append(R(0, 12, W, 3, '#8f7a4a', stroke='none'))
    # beam
    b.append(R(8, 26, W - 16, 9, 'url(#%swd)' % pre, **sw(1.4)))
    # floor
    b.append(R(0, H - 14, W, 14, '#b9ad90', **sw(1.4)))
    # bells: largest left (Marangona)
    specs = [(48, 52, 56), (92, 40, 46), (129, 34, 40), (160, 29, 34), (186, 25, 29)]
    for i, (cx, w, h) in enumerate(specs):
        top = 35
        b.append(R(cx - 3, 31, 6, 8, '#5f3c1e', **sw(1)))
        b.append(bell(cx, top + 6, w, h, pre))
    b.append(hid(48, 88, 17))
    # rope with wheel at far right, hanging down
    b.append(C(200, 52, 0.1, 'none'))
    b.append(P('M24 84 q-6 20 -2 40 q2 8 -4 14', 'none', stroke='#d8b878', stroke_width=3.2, stroke_linecap='round'))
    b.append(P('M24 84 q-6 20 -2 40 q2 8 -4 14', 'none', stroke='#8a6a30', stroke_width=.8, stroke_dasharray='2 2'))
    b.append(hid(70, H - 32, 14))
    # Becco peeking at bottom right
    b.append(becco(172, H - 24, .5, wings='down', legs_on=False))
    return H, defs, ''.join(b), 'La cella campanaria del campanile di San Marco'


# ---------------------------------------------------------------- 14: la corda
def scene14(H):
    pre = 'c14_'
    defs = lg(pre + 'bg', [(0, '#f6e6c0', 1), (1, '#e6cf9a', 1)])
    b = [R(0, 0, W, H, 'url(#%sbg)' % pre)]
    b.append(E(108, H - 18, 70, 8, '#3a2410', opacity=.22, stroke='none'))
    # coiled rope: concentric ellipses
    cx, cy = 108, H * .56
    for i in range(5):
        rr = 52 - i * 9
        b.append(E(cx, cy + i * 1.5, rr, rr * .46, 'none', stroke=OUT, stroke_width=11))
        b.append(E(cx, cy + i * 1.5, rr, rr * .46, 'none', stroke='#dcbc7c', stroke_width=8.6))
        for k in range(14):
            a = k * math.pi * 2 / 14 + i
            b.append(L(cx + rr * math.cos(a) - 1, cy + i * 1.5 + rr * .46 * math.sin(a) - 3, cx + rr * math.cos(a) + 1, cy + i * 1.5 + rr * .46 * math.sin(a) + 3, '#a98a4c', 1.2, stroke_opacity=.8))
    # wooden handle
    b.append(P('M150 %s Q175 %s 190 %s' % (f(cy - 6), f(cy - 26), f(cy - 34)), 'none', stroke=OUT, stroke_width=11, stroke_linecap='round'))
    b.append(P('M150 %s Q175 %s 190 %s' % (f(cy - 6), f(cy - 26), f(cy - 34)), 'none', stroke='#dcbc7c', stroke_width=8.6, stroke_linecap='round'))
    b.append(R(176, cy - 46, 28, 14, '#8a5a34', rx=6, **sw(1.5)))
    b.append(L(184, cy - 45, 184, cy - 33, '#5f3c1e', 1.2)); b.append(L(194, cy - 45, 194, cy - 33, '#5f3c1e', 1.2))
    return H, defs, ''.join(b), 'La corda della campana'


# ---------------------------------------------------------------- 17: la Marangona
def scene17(H):
    pre = 'c17_'
    defs = lg(pre + 'sky', [(0, '#9fcce8', 1), (1, '#eef3ee', 1)])
    defs += lg(pre + 'br', [(0, '#f0c458', 1), (.5, '#c88a22', 1), (1, '#8a5a14', 1)], 0, 0, 1, 0)
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    b.append(R(0, H - 20, W, 20, '#b9ad90', **sw(1.4)))
    b.append(E(108, H - 18, 62, 6, '#3a2410', opacity=.25, stroke='none'))
    b.append(R(40, 6, W - 80, 10, '#8a5a34', **sw(1.4)))
    b.append(R(102, 16, 10, 12, '#5f3c1e', **sw(1)))
    b.append(bell(107, 24, 104, H - 52, pre))
    for k in range(2):
        b.append(P('M%s %s q%s -8 0 -16' % (26 - k * 8, H * .55 + 10, -6 - k * 2), 'none', stroke='#ffffff', stroke_width=2, stroke_linecap='round', stroke_opacity=.8))
        b.append(P('M%s %s q%s -8 0 -16' % (190 + k * 8, H * .55 + 10, 6 + k * 2), 'none', stroke='#ffffff', stroke_width=2, stroke_linecap='round', stroke_opacity=.8))
    return H, defs, ''.join(b), 'La campana Marangona'


# ---------------------------------------------------------------- 31: finale
def scene31(H):
    pre = 'c31_'
    hz = H - 36
    defs = lg(pre + 'sky', [(0, '#8aa6d8', 1), (.5, '#f3b7b0', 1), (1, '#ffe2a6', 1)])
    b = [R(0, 0, W, H, 'url(#%ssky)' % pre)]
    for (cx, cy, s, op) in [(30, 24, 1.1, .85), (120, 14, .8, .8)]:
        b.append(G(E(0, 0, 30, 7, '#ffe6d6'), E(12, -5, 18, 6, '#fff3ea'), opacity=op, transform='translate(%s %s) scale(%s)' % (cx, cy, s)))
    # campanile right
    tx0, tw = 160, 34
    b.append(R(tx0, 52, tw, hz - 52, '#b9553a', **sw(1.5)))
    for k in range(int((hz - 52) / 9)):
        b.append(L(tx0, 56 + k * 9, tx0 + tw, 56 + k * 9, '#8f3d28', .7))
    b.append(R(tx0 - 3, 40, tw + 6, 14, '#efe3c4', **sw(1.4)))
    for i in range(3):
        b.append(P('M%s 54 L%s 44 Q%s 40 %s 44 L%s 54 Z' % (tx0 + 3 + i * 10, tx0 + 3 + i * 10, tx0 + 7.5 + i * 10, tx0 + 12 + i * 10, tx0 + 12 + i * 10), '#3a2a20', stroke='none'))
    b.append(P('M%s 40 L%s 8 L%s 40 Z' % (tx0 - 3, tx0 + tw / 2, tx0 + tw + 3), '#2f8a66', **sw(1.4)))
    b.append(P('M%s 8 l0 -5 l4 2 l-4 3' % (tx0 + tw / 2), '#f4c64e', **sw(1)))
    # sound arcs
    for k in range(3):
        r = 14 + k * 9
        b.append(P('M%s %s A%s %s 0 0 0 %s %s' % (tx0 - 6, 47 - r * .8, r, r, tx0 - 6, 47 + r * .8), 'none', stroke='#ffffff', stroke_width=2, stroke_opacity=.85 - k * .2, stroke_linecap='round'))
    # ground
    b.append(R(0, hz, W, H - hz, '#e2d1a8'))
    for k in range(8):
        b.append(L(0, hz + k * 5, W, hz + k * 5, '#b9a578', .8, stroke_opacity=.6))
    b.append(leo(76, 52, .42, wing='small'))
    b.append(nico(40, hz - 10, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(sofia(70, hz - 10, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(toni(102, hz - 10, .5, expr='happy', ra=(30, -34), la=(-22, 16)))
    b.append(becco(136, hz - 20, .42, wings='up', legs_on=True))
    for (sx, sy) in [(20, 40), (110, 30), (140, 80)]:
        b.append(P('M%s %s l1.6 3.4 l3.4 1.6 l-3.4 1.6 l-1.6 3.4 l-1.6 -3.4 l-3.4 -1.6 l3.4 -1.6 Z' % (sx, sy - 5), '#fff6c0', stroke='#e9b84a', stroke_width=.7))
    return H, defs, ''.join(b), 'Le campane suonano su Piazza San Marco'


CARDS = {
    '51': ('ENIGMA', 'CHI C\'ERA IN SALA?', scene51, None),
    '62': ('ENIGMA', 'LE BOCCHE DI PORTO', scene62, None),
    '70': ('ENIGMA', 'LE CAMPANE', scene70, None),
    '14': ('OGGETTO ROSSO', 'LA CORDA', scene14, None),
    '17': ('OGGETTO BLU', 'LA MARANGONA', scene17, None),
    '31': ('COMBINAZIONE', 'LE CAMPANE SUONANO!', scene31, 'Combinazione: CORDA + MARANGONA'),
}

if __name__ == '__main__':
    Hs = dict(a.split('=') for a in sys.argv[1:])
    defH = {'51': 140, '62': 168, '70': 150, '14': 110, '17': 120, '31': 150}
    out = {}
    for n, (typ, title, fn, strip) in CARDS.items():
        H = float(Hs.get(n, defH[n]))
        H, defs, body, aria = fn(H)
        s = svg(H, body, aria, defs)
        html = card_front(typ, int(n), title, H, s, text=TEXTS[n], strip=strip)
        assert '/>' not in html, n
        art = html[html.index('<svg'):html.index('</svg>')]
        digs = re.findall(r'<text[^>]*>([^<]*\d[^<]*)</text>', art)
        assert digs == {'70': ['17', '14']}.get(n, []), (n, digs)
        out[n] = html
    json.dump(out, open(HERE + '/../ep10a_new.json', 'w'), ensure_ascii=False)
    print('written', list(out))
