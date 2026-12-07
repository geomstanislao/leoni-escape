# Immagini Pippit per Lepanto Adulti (ep9a) -> ../ep9a_art.json (numero carta -> contenuto SVG)
# Le immagini originali (PNG di Pippit) stanno fuori dal repo: passare la cartella come argomento.
# Si taglia in alto la filigrana «Pippit AI»; si ritaglia al formato del disegno (215 x H) e si salva in WebP.
# I numeri nascosti (cerchietti dorati) si disegnano sopra in SVG: posizione in frazione dell'immagine originale.
import sys, os, json, io, base64, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/Downloads'
BASE = json.load(open(HERE + '/../ep9_cards.json'))
NEW = json.load(open(HERE + '/../ep9a_new.json'))
TOP = 0.085  # filigrana
# carta: (file, fuoco x, fuoco y, [(numero, fx, fy)], cloni, {svg: file da sovrapporre, texts: [(testo, fx, fy, size, colore, rotazione)]})
# Le cifre degli enigmi si scrivono sempre in SVG sopra l'immagine (mai generate dall'IA).
ART = json.load(open(HERE + '/art_list.json'))

def Hof(k):
    h = BASE.get(k) or NEW.get(k)
    return int(re.search(r'viewBox="0 0 215 (\d+)"[^>]*role="img"', h).group(1))

def build(k, fn, fx, fy, hid, extra=None):
    H = Hof(k)
    im = Image.open(os.path.join(SRC, fn)).convert('RGB')
    w, h = im.size; t = int(h * TOP); im = im.crop((0, t, w, h)); h -= t
    W2, H2 = 430, 2 * H
    r = max(W2 / w, H2 / h); nw, nh = round(w * r), round(h * r)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = int((nw - W2) * fx); y0 = int((nh - H2) * fy)
    im = im.crop((x0, y0, x0 + W2, y0 + H2))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=76)
    s = '<image href="data:image/webp;base64,%s" x="0" y="0" width="215" height="{H}" preserveAspectRatio="xMidYMid slice"/>' % base64.b64encode(b.getvalue()).decode()
    for (n, px, py) in hid:
        cx = (px * w * r - x0) / 2; cy = ((py * (h + t) - t) * r - y0) / 2
        cx = round(min(max(cx, 11), 204), 1); cy = round(min(max(cy, 11), H - 11), 1)
        s += ('<g><circle cx="%s" cy="%s" r="9" fill="#f4c64e" stroke="#3b2416" stroke-width="1.5"></circle>'
              '<text x="%s" y="%s" text-anchor="middle" font-family="Comic Neue" font-weight="700" font-size="10" fill="#2a1a10" stroke="none">%d</text></g>') % (cx, cy, cx, round(cy + 3.6, 1), n)
    if extra:
        if 'svg' in extra: s += open(os.path.join(HERE, extra['svg'])).read()
        for (txt, px, py, size, col, rot) in extra.get('texts', []):
            cx = (px * w * r - x0) / 2; cy = ((py * (h + t) - t) * r - y0) / 2
            s += ('<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Comic Neue" font-weight="700" font-size="%s" fill="%s" stroke="none" transform="rotate(%s %.1f %.1f)">%s</text>') % (cx, cy, size, col, rot, cx, cy, txt)
    return s

out = {}
for k, v in ART.items():
    fn, fx, fy, hid, clones = v[:5]
    s = build(k, fn, fx, fy, hid, v[5] if len(v) > 5 else None)
    out[k] = s
    for c in clones: out[str(c)] = s
json.dump(out, open(HERE + '/../ep9a_art.json', 'w'))
for k, v in out.items(): print(k, len(v) // 1024, 'KB')
