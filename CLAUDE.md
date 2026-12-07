# Leoni di Laguna – Escape (progetto Claude Code)

Gioco escape a carte, in italiano, sulla **storia vera dei Veneti e di Venezia**, per famiglie. Personaggi: Nico, Sofia, Toni, il leoncino Leo e il gabbiano dispettoso Becco.
App pubblicata (PWA su GitHub Pages): https://geomstanislao.github.io/leoni-escape/ — ramo `main` di `geomstanislao/leoni-escape`.
Questo ramo (`sorgenti`) contiene tutto quello che serve per ricostruire l'app.

## Regole per lavorare con Stanislao (proprietario)
- Rispondere **sempre in italiano**, breve e concreto; non conosce bene l'inglese: tradurre o spiegare ogni testo inglese.
- Prima di lavori grandi (molte carte, nuove puntate, pubblicazioni), **chiedere** con domande a scelta multipla.
- I disegni si fanno con agenti **meno costosi (Sonnet)**, non con Opus.
- Pubblicare su `main` solo dopo i controlli (vedi «Verifica») e, se il lavoro è grande, dopo il suo sì.
- Commit con autore `Stanislao Venturin <geom.stanislao@gmail.com>`.
- Stato del progetto e decisioni: `STATO.md` (aggiornarlo alla fine di ogni lavoro).

## Regole di contenuto (sempre)
- **Leo**: leoncino dorato (#f4c64e, linee #d99a2b), ali **piccole, tonde, piumate, GIALLO ORO** come il corpo, **mai ali da pipistrello**, aureola sottile.
- **Becco**: gabbiano grigio con cappello bianco da capitano. **Nico**: capelli castani a punte, felpa rossa, portachiavi a forma di remo arancione. **Sofia**: treccia lunga, occhiali tondi, cardigan giallo, taccuino. **Toni**: rotondetto, cappello di paglia da gondoliere con nastro rosso, maglia a righe, sempre col panino. Riferimenti: `src/riferimenti/personaggi/`.
- Solo **fatti storici sicuri**, verificati (WebSearch; Wikipedia spesso non raggiungibile), niente citazioni inventate di persone reali.
- **Niente violenza** (Lepanto senza scene di battaglia, peste senza malati né maschere da medico della peste, per i bambini «una brutta malattia»).
- Puzzle: le **cifre degli enigmi e i numeri nascosti** (cerchietti dorati) sono sacri: mai cambiarli quando si ridisegna; nessun'altra cifra nei disegni.

## Struttura
```
src/                      radice dei sorgenti (contiene il marcatore .leoni_src; gli script trovano la radice da soli)
  episodi/spec.py         puntate ep2–ep5 (livello Famiglia)      -> spec.json
  episodi/spec2.py        puntate ep6–ep10                         -> spec2.json
  episodi/spec3.py        speciali a1–a3 (livello Adulti di base)  -> spec3.json
  episodi/spec4.py        Gara del mese gAAMM (level 'g', month, map) -> spec4.json
  episodi/levels.py       versioni Bambini (k) / Adulti (a) / Famiglia (f) come patch; patch in episodi/levels_extra/*.json
  episodi/<id>_cards.json carte disegnate (numero -> HTML della carta 238×333 con SVG)
  episodi/BRIEF.md, redo/BRIEF_REDO.md, LEVELS_BRIEF.md   istruzioni per agenti (disegno, ridisegno ricco, livelli)
  escA/common.py          template della carta card_front(...); escD/, ep2a/, ep3a/, ep3b/ librerie personaggi
  tv/body2.html, extra.css, template.html   motore del gioco (menu, livelli, diario, mappe, gara, TV)
  tv/cards.json           carte della puntata 1
  tv/build2.py            costruisce l'app -> tv/leoni-escape-tv.html, tv/download/…, pwa/index.html
  tv/test3.js             gioca da sola tutte le versioni (percorsi vincenti P{…} + levels_paths.json)
  maps/maps.json, info.json  le 4 mappe storiche (SVG) e testi/linee del tempo
  gara/firebase.json, firestore.rules   classifica online (Firebase progetto leoni-escape)
  riferimenti/            immagini dei personaggi e del fumetto (Pippit)
tools/verifica.sh         spec + livelli + build + partite automatiche
tools/pubblica.sh         copia l'app su main, aumenta la cache di sw.js, commit e push
.claude/agents/, .claude/skills/capo-leoni/   agenti del progetto
```

## Comandi
- **Prima volta in una sessione nuova**: `bash tools/prepara.sh` (installa se mancano Pillow, Playwright e Chromium).
- Verifica completa: `bash tools/verifica.sh` (deve finire con tutte le versioni «win true» ed «errs []»).
- Pubblicare: `bash tools/pubblica.sh "messaggio"`.
- Rigenerare solo l'app: `cd src/tv && python3 build2.py && node --check game2.js`.
- Serve Python 3 con Pillow e Node con Playwright (Chromium): ci pensa `tools/prepara.sh`.
- I generatori Python originali delle 4 mappe non sono stati salvati: per modificarle si lavora sugli SVG in `src/maps/maps.json` (o si riscrive un generatore partendo da `src/maps/BRIEF_MAPS.md`).

## Meccanica (per non rompere i puzzle)
- Carte numerate; un oggetto ROSSO + uno BLU si combinano sommando i numeri (la carta somma deve esistere con req [R,B]).
- Ogni somma rosso+blu sbagliata **non deve** essere il numero di un'altra carta (gli spec stampano COLLISION).
- Campi carta: req, next, disc, keep, tess (tessera del Diario), final, hidden (numeri nascosti nel disegno), H (altezza disegno).
- 10 piume; errori e aiuti costano 1 piuma. Gara: punti = piume×100 + bonus tempo (max 600, zero dopo 1 ora), conta solo la prima partita.
