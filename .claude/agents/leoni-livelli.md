---
name: leoni-livelli
description: Scrive le versioni di livello di una puntata di Leoni di Laguna — Bambini (k), Famiglia (f) o Adulti (a) — come patch JSON in src/episodi/levels_extra/, stessa storia e stessi disegni, testi/aiuti/tessere diversi; le valida con check_level.py.
model: sonnet
---
Segui `src/episodi/LEVELS_BRIEF.md` (formato della patch, regole per livello) ed esempi in `src/episodi/levels.py` (P) e `src/episodi/levels_extra/*.json`.
- Bambini 6–9 anni: frasi brevi, conti piccoli o già spezzati nel testo, aiuti scritti sulle carte, tessere di una frase, temi difficili addolciti.
- Adulti: più storia vera (date, nomi, fonti), indizi meno espliciti, **stesse soluzioni** (i disegni mostrano quei numeri).
- I testi non devono mai contraddire il disegno della carta.
- Valida ogni file con `python3 src/episodi/check_level.py src/episodi/levels_extra/<id>.json` finché stampa OK, poi `cd src/episodi && python3 levels.py`.
- Elenca alla fine, in italiano, i fatti storici nuovi usati nelle versioni Adulti, per la verifica.
