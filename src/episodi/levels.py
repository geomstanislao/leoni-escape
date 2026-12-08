import os as _os
def _leoni_src():
    d = _os.path.dirname(_os.path.abspath(__file__))
    while not _os.path.exists(_os.path.join(d, '.leoni_src')):
        if _os.path.dirname(d) == d:
            raise SystemExit('cartella src di Leoni non trovata')
        d = _os.path.dirname(d)
    return d
_LEONI_SRC = _leoni_src()

# Level versions (Bambini k / Adulti a) of episodes 1-3, built as patches over the family episodes.
# Output: levels.json = {id: patch}, and <id>_cards.json with re-wrapped card HTML (art reused).
import json, re, sys
SD=_LEONI_SRC+'/'
sys.path.insert(0, SD+'escA')
from common import card_front

def base_cards(ep):
    return json.load(open(SD+('tv/cards.json' if ep=='ep1' else 'episodi/%s_cards.json'%ep)))

def parse(h):
    typ=re.search(r'<span[^>]*>([^<]+)</span>',h).group(1)
    m=re.search(r'background: #fbe7a6[^>]*>(.*?)</div>',h); strip=m.group(1) if m else None
    m=re.search(r"font-family: 'Bangers'[^>]*>(.*?)</div>",h,re.S); title=m.group(1); te=m.end()
    s=h.index('<svg',te); depth=0; i=s
    while True:
        a=h.find('<svg',i+1); b=h.find('</svg>',i+1)
        if a!=-1 and a<b: depth+=1; i=a
        else:
            if depth==0: e=b+6; break
            depth-=1; i=b
    svg=h[s:e]
    vb=re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',svg); H=float(vb.group(2))
    m=re.search(r'<div style="flex: 1;[^>]*>(.*)</div>\s*</div>\s*$',h,re.S); text_html=m.group(1)
    band=h[:h.index(title)]
    star='<svg' in band[band.index('</span>'):]
    mnum=re.search(r'>(\d+)</div></div>',band); num=None if star or not mnum else int(mnum.group(1))
    return dict(typ=typ,strip=strip,title=title,svg=svg,H=H,text_html=text_html,num=num)

def norm_svg(svg,H):
    head=svg[:svg.index('>')+1]; rest=svg[len(head):]
    head=re.sub(r'\s(width|height|style|preserveAspectRatio)="[^"]*"','',head)
    head=head[:-1]+' preserveAspectRatio="xMidYMid meet" style="width: 100%%; height: %spx; display: block">'%(int(H) if H==int(H) else H)
    return head+rest

def rewrap(src_html,n=None,typ=None,title=None,text=None,strip=False,H=None,keepnum=True):
    p=parse(src_html)
    H=H or p['H']
    num=(p['num'] if n is None else n)
    if p['num'] is None and n is None: num=None
    st=p['strip'] if strip is False else strip
    return card_front(typ or p['typ'], num, title or p['title'], H, norm_svg(p['svg'],H),
                      text=text, strip=st, text_html=None if text else p['text_html'])

# ---------------------------------------------------------------- patches
# drop: cards removed; text/title: overrides; rules: req/next/disc/keep overrides (None deletes);
# clone: new card numbers made from another card's art {new:(src, typ, title, strip, text)}
# clone strip '-' = togli la striscia gialla.
# new_cards: file JSON con carte nuove disegnate apposta (numero -> HTML); add: {n:{typ,title}} tipo delle carte nuove (per oggetti e controlli)
P={}  # le versioni Adulti stanno tutte in levels_extra/*.json

import glob,os
PATHS={}
for f in sorted(glob.glob(SD+'episodi/levels_extra/*.json')):
    pid=os.path.basename(f)[:-5]; q=json.load(open(f))
    PATHS[pid]=q.pop('test_path',None)
    for fld in ('text','title_over','tess'):
        if fld in q: q[fld]={int(k):v for k,v in q[fld].items()}
    if 'clone' in q: q['clone']={int(k):tuple(v) for k,v in q['clone'].items()}
    P[pid]=q
json.dump(PATHS,open(SD+'episodi/levels_paths.json','w'))
json.dump(P,open(SD+'episodi/levels.json','w'),ensure_ascii=False,indent=1)

def build_cards(pid,shrink={}):
    p=P[pid]; bc=base_cards(p['base']); out={}; changed=[]
    D=set(p.get('drop',[]))
    for k,h in bc.items():
        if not k.isdigit() or int(k) in D: continue
        n=int(k)
        if n in p.get('text',{}) or n in p.get('title_over',{}):
            H=shrink.get(n)
            out[k]=rewrap(h,title=p.get('title_over',{}).get(n),text=p.get('text',{}).get(n),H=H); changed.append(n)
        else: out[k]=h
    for n,(src,typ,title,strip,text) in p.get('clone',{}).items():
        out[str(n)]=rewrap(bc[str(src)],n=n,typ=typ,title=title,strip=(None if strip=='-' else strip if strip else False),text=text,H=shrink.get(n)); changed.append(n)
    if p.get('new_cards'):  # carte nuove disegnate apposta per questa versione (numero -> HTML)
        for k,h in json.load(open(SD+'episodi/'+p['new_cards'])).items(): out[str(k)]=h
    return out,changed

if __name__=='__main__':
    import subprocess
    shr={pid:{} for pid in P}
    for it in range(6):
        allbad=0
        for pid in P:
            cards,ch=build_cards(pid,shr[pid])
            json.dump(cards,open(SD+'episodi/%s_cards.json'%pid,'w'),ensure_ascii=False)
            r=subprocess.run(['node',SD+'tv/overflow.js',SD+'episodi/%s_cards.json'%pid,','.join(map(str,ch))],capture_output=True,text=True)
            bad=json.loads(r.stdout or '{}')
            for k,H in bad.items():
                n=int(k); cur=shr[pid].get(n) or parse(cards[k])['H']
                shr[pid][n]=max(60,cur-15); allbad+=1
            if bad: print(it,pid,bad)
        if not allbad: break
    print('done',{k:v for k,v in shr.items() if v})
