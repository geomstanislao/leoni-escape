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
P={}

P['ep1a']=dict(base='ep1',level='a',title="Il cavallino d'oro",place="Este, VI secolo a.C.",
 intro="Nel santuario della dea Reitia, a Este, i Veneti antichi offrivano statuette e lamine di bronzo. Becco ha rubato un cavallino d'oro. Versione con più storia vera e indizi meno espliciti.",
 drop=[43],
 clone={34:(43,None,None,None,"Il cavallino d'oro torna sull'altare. Per i Veneti il cavallo era simbolo di ricchezza e di prestigio: per questo lo offrivano agli dèi. Piume: 9-10 LEONI D'ORO · 6-8 D'ARGENTO · 1-5 DI BRONZO."),
        43:(24,'SBAGLIATO','SBAGLIATO!','Risposta a: L\'ALTARE',"Avete scritto il numero come lo scriviamo noi. Sull'altare c'è scritto di usare il verso dei Veneti! Perdete 1 piuma e riprovate.")},
 text={
  1:"Este, VI secolo a.C. Qui vivono i Veneti antichi, popolo di allevatori, artigiani del bronzo e commercianti. Dal santuario della dea Reitia è sparito un cavallino d'oro offerto in voto: l'ha rubato Becco! Prendete le carte **2**, **3** e **4**.",
  2:"Il santuario di Reitia, in località Baratella. Gli archeologi vi hanno trovato migliaia di offerte in bronzo: statuette, lamine, stili per scrivere. Guardate bene il disegno: i numeri nei cerchietti dorati sono carte.",
  3:"«Reitia protegge le nascite, la salute e la scrittura. Becco ha chiuso la mia cassa con un lucchetto di segni dell'alfabeto venetico: dentro c'è la mappa del fiume. I valori dei segni sono sulla tavoletta.»",
  8:"Una tavoletta alfabetica in bronzo: gli allievi del santuario vi copiavano lettere e gruppi di lettere per imparare a scrivere.",
  11:"Appunti di Sofia: «L'alfabeto venetico deriva da quello etrusco. Come gli Etruschi, i Veneti scrivevano spesso nel verso opposto al nostro.»",
  53:"«I cavalli veneti erano famosi anche in Grecia: il poeta Alcmane li lodava e Dionisio di Siracusa li comprava per le corse. Baio è nel recinto (carta **56**): macchia bianca in fronte, criniera intrecciata, ma NON coda corta.»",
  76:"«La chiave? Ve la do solo se indovinate! Sono di bronzo, ho righe di lettere e gruppi di lettere, e gli allievi mi copiavano per imparare a scrivere. Chi sono?» Il numero sotto la risposta giusta è la carta.",
  39:"Sull'altare è inciso: PRIMA I CAVALLI DI BRONZO, POI I FUOCHI ACCESI. SCRIVI COME I VENETI. Riprendete la carta 2 e contate: il numero, scritto nel verso giusto, è la carta da prendere.",
 },
 rules=dict(req={34:[39],43:[39]}),
 wrong_add=[43], final=34,
 tess={1:'veneti',3:'reitia',8:'alfabeto',53:'cavalli',34:'museo'},
 tessere={
  'veneti':("I Veneti antichi","Tra il IX e il I secolo a.C. il Nord-Est d'Italia era abitato dai Veneti, oggi detti Paleoveneti. Este, sull'Adige, fu uno dei loro centri principali; altri erano Padova, Oderzo, Vicenza e Treviso."),
  'reitia':("Il santuario di Reitia","Il santuario della dea Reitia, alla Baratella di Este, fu frequentato per secoli fino all'età romana. Vi sono state trovate migliaia di offerte in bronzo: statuette di cavalli, guerrieri e offerenti, lamine e stili per scrivere."),
  'alfabeto':("L'alfabeto venetico","I Veneti adattarono l'alfabeto etrusco alla loro lingua, di famiglia indoeuropea. Le iscrizioni corrono spesso da destra a sinistra. Le tavolette alfabetiche di Este servivano per insegnare la scrittura."),
  'cavalli':("I cavalli dei Veneti","I cavalli veneti erano celebri nel mondo greco: li cita il poeta Alcmane già nel VII secolo a.C., e lo storico Strabone racconta che Dionisio di Siracusa ne fece allevare per le corse."),
  'museo':("Il Museo Atestino","Molti reperti del santuario di Reitia e delle necropoli di Este, comprese le tavolette alfabetiche e le situle decorate, sono esposti al Museo Nazionale Atestino di Este."),
 },
 hints_replace={'L\'altare (carta 39)':dict(done=[34],t="L'altare (carta 39)",h=["Guardate di nuovo la carta 2: cavallini di bronzo e torce accese.","4 cavallini e 3 torce fanno 43… ma va scritto come i Veneti.","Da destra a sinistra: carta 34."])},
 hint_del=[])

P['ep2a']=dict(base='ep2',level='a',title="Amici di Roma",place="Patavium, I secolo a.C.",
 intro="Patavium è una delle città più ricche dell'Italia romana. Il giovane Tito, futuro grande storico, ha perso i suoi rotoli. Versione con più storia vera e indizi meno espliciti.",
 text={
  1:"Patavium, I secolo a.C. I Veneti sono alleati di Roma da tempo, e verso il 49 a.C. gli abitanti diventano cittadini romani. Il giovane Tito ha perso i suoi rotoli: li ha presi Becco! Prendete le carte **2**, **3** e **4**.",
  2:"Il foro di Patavium. Il geografo greco Strabone racconta che la città era ricchissima e contava ben 500 cavalieri. Guardate bene il disegno!",
  3:"«Mi chiamo Tito. Un giorno scriverò tutta la storia di Roma, dalla fondazione ai giorni nostri! Becco ha portato via i miei rotoli verso il fiume.»",
  9:"«La lana di Patavium è famosa: tuniche e mantelli partono da qui fino a Roma. Becco è volato verso il porto sul fiume. Prendete il mio mulo col carretto (carta **22**)… ma si muove solo per qualcosa di buono!»",
  11:"Appunti di Sofia: «I Romani scrivevano i numeri con le lettere I, V, X, L, C, D e M, che valgono 1, 5, 10, 50, 100, 500 e 1000.»",
  6:"Lungo le strade i Romani posavano un miliario ogni mille passi, cioè circa un chilometro e mezzo. Quante miglia mancano al porto? Il numero è la carta da prendere.",
  24:"XXIV = 24 miglia, circa 35 km. Ecco il porto fluviale pieno di barche e di anfore: i fiumi collegavano Patavium al mare. Becco ha nascosto i rotoli in un'anfora! Prendete la carta **5**.",
  142:"CXLII = 142: tanti sono i libri della storia di Roma «dalla fondazione della città» che Tito Livio scrisse in più di quarant'anni. Di questi, ne sono arrivati a noi solo 35.",
 },
 tessere={
  'patavium':("Patavium","Patavium, l'odierna Padova, era tra le città più ricche dell'Italia romana. Strabone ricorda i suoi 500 cavalieri e il commercio di tessuti di lana verso Roma."),
  'numeri':("I numeri romani","Sette lettere: I, V, X, L, C, D, M. Si sommano da sinistra a destra, ma una lettera minore scritta prima di una maggiore si sottrae: IV = 4, XL = 40, CM = 900."),
  'strade':("Il miglio romano","Il miglio romano era di mille passi doppi, circa 1.480 metri. I miliari, colonne di pietra lungo le vie, indicavano la distanza e spesso il nome di chi aveva costruito o restaurato la strada."),
  'anfore':("Anfore e garum","Le anfore trasportavano olio, vino e garum, la salsa di pesce fermentato amatissima dai Romani. Sulle anfore si scrivevano spesso a pennello contenuto e provenienza."),
  'livio':("Tito Livio","Nato a Patavium nel 59 a.C., Tito Livio scrisse gli «Ab Urbe condita libri», 142 libri di storia di Roma. Se ne conservano 35. Morì nella sua città nel 17 d.C."),
 })

P['ep3a']=dict(base='ep3',level='a',title="Fuga in laguna",place="Altino e la laguna, anno 452",
 intro="Dopo la distruzione di Aquileia da parte di Attila, gli abitanti di Altino cercano rifugio nella laguna. Versione con più storia vera e indizi meno espliciti.",
 text={
  1:"Altino, anno 452. Attila, re degli Unni, ha distrutto Aquileia, la grande città romana del Nord-Est. Gli abitanti di Altino caricano le barche e cercano rifugio tra le isole della laguna. Prendete le carte **2**, **3** e **4**.",
  3:"«Sulle isole saremo al sicuro: con l'acqua bassa né le navi né i cavalieri possono arrivarci. Ma chi non conosce i canali si incaglia. Molti torneranno ad Altino… e molti resteranno.»",
  11:"Appunti di Sofia: «I canali navigabili della laguna sono segnalati da gruppi di pali, le briccole. Fuori dai canali, a volte, l'acqua è alta una spanna.»",
  31:"«Facciamo il sale con l'acqua del mare.» Leo: «Tra ottant'anni Cassiodoro scriverà di voi: c'è chi può fare a meno dell'oro, ma nessuno può fare a meno del sale.» La nonna: «Capite le mie vasche (carta **32**)?»",
  32:"Il sale si ottiene facendo evaporare l'acqua di mare al sole, di vasca in vasca. Prima cifra: la vasca da cui si comincia. Seconda cifra: la vasca dove il sale è pronto.",
  50:"Bum, bum! I pali entrano nel fango fino allo strato duro, il «caranto». La casa è pronta. Su milioni di pali di legno, nei secoli, nascerà Venezia.",
 },
 tessere={
  'briccole':("Le briccole","Le briccole sono gruppi di pali che segnano i canali navigabili della laguna. Ancora oggi guidano le barche: fuori dai canali i bassifondi, le «barene» e le «velme», fanno incagliare."),
  'pali':("Il caranto","Sotto il fango della laguna c'è uno strato compatto di argilla, il caranto. I Veneziani vi piantarono milioni di pali di legno di larice e di rovere, su cui poggiano ancora le fondazioni della città."),
  'sale':("Il sale di Cassiodoro","Verso il 537 Cassiodoro, alto funzionario del regno dei Goti, scrisse ai «tribuni marittimi» della laguna: descriveva case simili a nidi di uccelli acquatici e la produzione del sale, più indispensabile dell'oro."),
  'venezia':("Dalle isole alla città","Dopo le invasioni nacquero centri come Grado, Torcello ed Eraclea. A Torcello la cattedrale fu fondata nel 639; secondo la tradizione nel 697 fu eletto il primo doge."),
 })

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
    if p.get('art'):  # immagini (es. Pippit) al posto del disegno SVG: numero -> contenuto SVG (immagine + cerchietti)
        for k,inner in json.load(open(SD+'episodi/'+p['art'])).items():
            if k in out: out[k]=put_art(out[k],inner)
    return out,changed

def put_art(h,inner):
    # sostituisce il contenuto del disegno principale (svg role="img") tenendo il viewBox 215xH
    m=re.search(r'(<svg viewBox="0 0 215 (\d+)"[^>]*role="img"[^>]*>)(.*?)(</svg>)',h,re.S)
    if not m: return h
    return h[:m.start()]+m.group(1)+inner.replace('{H}',m.group(2))+m.group(4)+h[m.end():]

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
