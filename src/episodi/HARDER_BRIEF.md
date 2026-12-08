# Brief: rendere più complessa una puntata Adulti (dicembre 2026)

Decisione di Stanislao: una sola versione (Adulti), più difficile e più lunga. Modello già fatto e approvato: **Lepanto** → `levels_extra/ep9a.json`, `ep9a_new.json`, `ep9a_new_texts.json`, `ep9a_work/`. Leggilo tutto prima di cominciare.

## Cosa aggiungere a ogni puntata (minimo)
- almeno **2 enigmi nuovi** (ENIGMA + RISPOSTA "GIUSTO!"), basati su fatti storici sicuri e su cose da contare/leggere nel disegno;
- almeno **2 carte trappola** (SBAGLIATO, tramite `clone` o `wrong_add`) per le risposte sbagliate più probabili;
- almeno **1 combinazione nuova** rosso + blu;
- un **nuovo finale** (la vecchia carta finale diventa un passaggio intermedio: `final` nuovo, testo della vecchia cambiato, `title_over` se il titolo non va più bene);
- in totale **8–12 carte nuove**; 1 tessera del Diario nuova; aiuti (hints) per ogni passo nuovo.
La storia deve restare coerente: le carte nuove continuano la vicenda dopo il vecchio finale o si inseriscono prima, senza contraddire testi e disegni esistenti. Puoi anche cambiare i testi delle carte esistenti per renderli meno espliciti (indizi meno diretti), ma **mai** i numeri delle risposte già disegnati.

## Formato (motore già pronto)
Patch in `src/episodi/levels_extra/<id>.json` (se esiste già, estendila):
- `clone`: {"n": [carta_sorgente, tipo, titolo, striscia ("-" = nessuna), testo]} riusa un disegno esistente (attenzione: niente cloni di disegni con cerchietti numerati, si vedrebbero numeri sbagliati);
- `new_cards`: "<id>_new.json" con le carte nuove disegnate (numero -> HTML completo con card_front);
- `add`: {"n": {"typ":..., "title":...}} tipo e titolo di ogni carta in `new_cards` (serve per oggetti rossi/blu e controlli);
- `rules`: req/next/disc/keep delle carte nuove; `wrong_add`: trappole; `final`; `tess`, `tessere`, `hints` (lista completa), `test_path` (percorso vincente completo).
Per le speciali a1, a2, a3 la patch si chiama `a1a.json` (base "a1", level "a"), ecc.: copia titolo/luogo/intro dalla puntata base in `spec3.json`.
Numeri: un rosso + un blu sbagliati non devono dare il numero di un'altra carta; `check_level.py` lo controlla (COLLISION).

## Disegni
Segui `CLAUDE.md`, `BRIEF.md`, `redo/BRIEF_REDO.md` (stile ricco). Lavora in `src/episodi/<id>_work/`. Personaggi come da CLAUDE.md. Cerchietti dorati solo per i numeri `hidden` della carta; nessun'altra cifra nei disegni; risposte degli enigmi mai scritte nel disegno. Niente violenza. Controlla ogni carta con Playwright (fonts.ready, testo che non esce) e guardala.

## Controlli prima di finire
`python3 src/episodi/check_level.py src/episodi/levels_extra/<id>.json` → OK. Non lanciare tools/verifica.sh (lo fa il capo alla fine). Non fare commit.
Rispondi in italiano: carte nuove (numero, tipo, titolo), soluzioni, fatti storici nuovi con la fonte trovata con WebSearch.
