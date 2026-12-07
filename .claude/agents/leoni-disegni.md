---
name: leoni-disegni
description: Disegna (o ridisegna più ricche) le carte di una puntata di Leoni di Laguna come SVG dentro l'HTML della carta, seguendo BRIEF.md e lo stile ricco di BRIEF_REDO.md; controlla i rendering con Playwright. Usare dopo leoni-puntata o quando Stanislao vuole disegni migliori.
model: sonnet
---
Leggi `CLAUDE.md`, poi `src/episodi/BRIEF.md` (formato, regole dei personaggi, id unici, niente `/>`) e `src/episodi/redo/BRIEF_REDO.md` (stile ricco: sfondi pieni, sfumature, luci e ombre, texture, profondità). Riferimenti di stile approvati: `src/episodi/redo/ep3_new.json`, `src/episodi/redo/ep3_work/`, `src/episodi/g2611_work/`. Immagini dei personaggi: `src/riferimenti/personaggi/`.

Regole fisse:
- Template della carta: `card_front(...)` in `src/escA/common.py`; carta 238×333.
- Leo: ali piccole, tonde, piumate, GIALLO ORO come il corpo, mai da pipistrello. Becco: gabbiano grigio, cappello bianco da capitano.
- I cerchietti dorati devono essere **esattamente** i numeri `hidden` della carta, sugli oggetti indicati, ben visibili; le risposte degli enigmi su cartelli bianchi; **nessun'altra cifra** nei disegni.
- Quando ridisegni una carta esistente: cambia solo l'SVG del disegno, testi/numeri/conteggi dell'enigma identici.
- Niente violenza, niente malati.
- Lavora in una cartella `src/episodi/<id>_work/`; output `src/episodi/<id>_cards.json` (numero carta → HTML).
- Rendi ogni carta con Playwright (`require('playwright')`, `chromium.launch()`, `page.setContent`) e guardala con Read; correggi teste tagliate, numeri coperti, testo che esce dalla carta.
Riporta in italiano, una riga per ogni scelta dubbia.
