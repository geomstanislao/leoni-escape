import os as _os
def _leoni_src():
    d = _os.path.dirname(_os.path.abspath(__file__))
    while not _os.path.exists(_os.path.join(d, '.leoni_src')):
        if _os.path.dirname(d) == d:
            raise SystemExit('cartella src di Leoni non trovata')
        d = _os.path.dirname(d)
    return d
_LEONI_SRC = _leoni_src()

import json,sys
SD=_LEONI_SRC+'/'
spec={}
for f in ('spec.json','spec2.json','spec3.json'): spec.update(json.load(open(SD+'episodi/'+f)))
p=json.load(open(sys.argv[1]))
b=p['base']
if b=='ep1':  # la puntata 1 è definita in tv/build2.py (funzione ep1)
    import re as _re
    _src=open(SD+'tv/build2.py').read(); _f=_src[_src.index('def ep1():'):_src.index('def from_spec')]
    _g={'json':json,'TV':SD+'tv/'}; exec(_f,_g); _e=_g['ep1']()
    _typ=lambda n:{'r':'OGGETTO ROSSO','b':'OGGETTO BLU'}[_e['obj'][n][0]] if n in _e['obj'] else ('SBAGLIATO' if n in _e['wrong'] else 'CARTA')
    E={'cards':[dict(n=int(k),typ=_typ(int(k)),title='',req=_e['req'].get(int(k),[]),tess=_e['tess'].get(int(k)),final=int(k)==_e['final']) for k in _e['cards'] if str(k).isdigit()],'tessere':_e['tessere']}
    for _c in E['cards']:
        if not _c['tess']: _c.pop('tess')
        if not _c['final']: _c.pop('final')
else: E=spec[b]
cards={c['n']:dict(c) for c in E['cards']}
D=set(p.get('drop',[]))
for n in D: cards.pop(n,None)
for k,v in (p.get('clone') or {}).items():
    src=cards.get(v[0]) or {c['n']:c for c in E['cards']}[v[0]]
    c=dict(src); c['n']=int(k); c['typ']=v[1] or src['typ']; c['text']=v[4]
    for f in ('req','next','disc','keep','final','tess'): c.pop(f,None)
    cards[int(k)]=c
for k,v in (p.get('add') or {}).items(): cards[int(k)]={'n':int(k),'typ':v['typ'],'title':v['title']}
for f,d in (p.get('rules') or {}).items():
    for k,v in d.items():
        k=int(k)
        if v is None: cards[k].pop(f,None)
        else: cards[k][f]=v
for n,c in cards.items():
    for f in ('req','next','disc','keep'):
        if c.get(f): c[f]=[x for x in c[f] if x not in D]
wrong={n for n,c in cards.items() if c['typ']=='SBAGLIATO'}|set(p.get('wrong_add',[]))
final=p.get('final') or [c['n'] for c in E['cards'] if c.get('final')][0]
err=[]
if final not in cards: err.append('final card missing')
for n,t in p.get('text',{}).items():
    if int(n) not in cards: err.append('text for missing card %s'%n)
tess=p.get('tess') or {str(c['n']):c['tess'] for c in E['cards'] if c.get('tess')}
tk=set(p.get('tessere') or E['tessere'])
if set(tess.values())!=tk: err.append('tess keys mismatch %s'%(set(tess.values())^tk))
for n in tess:
    if int(n) not in cards: err.append('tess on missing card %s'%n)
seen={1}; got=set()
for s in p['test_path']:
    if isinstance(s,str) and s.startswith('C'):
        r,bb=map(int,s[1:].split('+')); n=r+bb
        if not (r in seen and bb in seen): err.append('combo %s without objects'%s)
        if cards.get(r,{}).get('typ')!='OGGETTO ROSSO' or cards.get(bb,{}).get('typ')!='OGGETTO BLU': err.append('combo %s not red+blue'%s)
    else: n=int(s)
    if n not in cards: err.append('path card %s missing'%n); break
    if n in wrong: err.append('path takes wrong card %s'%n)
    if not all(x in seen for x in cards[n].get('req',[])): err.append('card %s req %s not met'%(n,cards[n].get('req')))
    seen.add(n)
if final not in seen: err.append('path does not reach final %s'%final)
for n in tess:
    if int(n) not in seen: err.append('tessera card %s not on path'%n)
for h in p.get('hints',[]):
    for n in h['done']:
        if n not in cards: err.append('hint done %s missing'%n)
    if len(h['h'])!=3: err.append('hint needs 3 levels')
for k in ('title','place','intro','level','test_path'):
    if k not in p: err.append('missing '+k)
reds=[n for n,c in cards.items() if c['typ']=='OGGETTO ROSSO']; blues=[n for n,c in cards.items() if c['typ']=='OGGETTO BLU']
for r in reds:
    for bb in blues:
        n=r+bb
        if n in cards and n not in p.get('collision_ok',[]) and not (r in cards[n].get('req',[]) and bb in cards[n].get('req',[])): err.append('COLLISION: rosso %s + blu %s = %s, che e un\'altra carta'%(r,bb,n))
print('OK' if not err else '\n'.join(err))
