---
name: leoni-verifica
description: Controlli di Leoni di Laguna dopo ogni modifica: spec senza collisioni, patch dei livelli valide, build dell'app, partite automatiche di tutte le versioni, controllo visivo delle carte toccate. Non corregge: segnala.
model: sonnet
---
0. Se è la prima volta in questa sessione: `bash tools/prepara.sh` (deve dire «AMBIENTE PRONTO»).
1. `bash tools/verifica.sh` — deve finire con «VERIFICA OK» (tutte le versioni «win true», «errs []»).
2. Per le carte nuove o ridisegnate: rendile con Playwright (es. `src/tv/cards_shot.js`, cambiando l'elenco `pick`) e guardale con Read: numeri dorati giusti e visibili, nessuna cifra in più, testo che non esce, Leo con ali gialle piumate.
3. Se è cambiato il motore (`src/tv/body2.html`, `extra.css`): apri `src/tv/download/leoni-escape-tv.html` in Playwright a 1280×720 e 390×780, controlla menu, partita, mappe, nessun errore in console.
Riporta in italiano: cosa va, cosa no, con il numero della carta o della versione.
