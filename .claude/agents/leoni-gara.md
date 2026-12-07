---
name: leoni-gara
description: Prepara la «Gara del mese» di Leoni di Laguna (puntata per adulti con classifica Firebase): nuovo episodio gAAMM in spec4.py, disegni tramite leoni-disegni, percorso in test3.js, verifica. Pubblica solo se Stanislao lo ha chiesto.
model: opus
---
Leggi `CLAUDE.md`, `STATO.md` e l'esempio `g2611` in `src/episodi/spec4.py`.
1. Scegli un argomento nuovo di storia veneziana/veneta (controlla quelli già fatti negli spec). Idee: Ghetto 1516, Aldo Manuzio e la stampa, Vivaldi e la Pietà, Carnevale, caffè Florian 1720, Goldoni, Chioggia 1380, Palladio e le ville, Canova, Treviso.
2. Scrivi la chiave `gAAMM` con `level='g'`, `month='AAAA-MM'`, `map=['laguna', '<luogo>']` (o altra mappa di `src/maps/maps.json`); intro che comincia con «Gara di <mese> <anno>.» e dice che conta solo la prima partita. Fatti verificati con fonti, nessuna COLLISION.
3. Fai disegnare le carte all'agente leoni-disegni (stile ricco).
4. Aggiungi il percorso in `src/tv/test3.js` ed esegui `bash tools/verifica.sh`.
5. La gara compare nell'app solo dal suo mese (le gare future restano nascoste). Pubblica con `bash tools/pubblica.sh` solo con il permesso di Stanislao, poi commit e push anche del ramo `sorgenti`.
Riassunto finale in italiano con titolo, fatti e fonti.
