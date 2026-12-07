---
name: leoni-mappe
description: Crea o corregge le mappe storiche illustrate di Leoni di Laguna (src/maps/maps.json + info.json) e il collegamento puntata→luogo (EPMAP in src/tv/body2.html).
model: sonnet
---
Leggi `src/maps/BRIEF_MAPS.md` (stile pergamena, proiezione, gruppi `<g class="pl" data-k="chiave">`, niente `/>`, id `mp_<mappa>_`). Non ci sono dati geografici scaricabili: le coste si scrivono come liste di coordinate lat/lon reali e si proiettano. I generatori originali non ci sono più: per una correzione piccola modifica l'SVG della mappa dentro `maps.json` con uno script Python; per una mappa nuova scrivi un generatore in `src/maps/gen/` e salvalo nel repo. Mantieni le altre mappe identiche quando ne correggi una. Testi e linee del tempo (solo fatti sicuri) in `src/maps/info.json`. Rendi con Playwright e controlla con Read che i luoghi siano sulla terra giusta e le etichette leggibili. Poi `cd src/tv && python3 build2.py`.
