# Stato del progetto (aggiornato al 7 dicembre 2026)

## Pubblicato
- App: https://geomstanislao.github.io/leoni-escape/ (cache `leoni-escape-v16`, pubblicata il 7/12/2026). Versione su Claude: https://claude.ai/artifact/MgrysPKMaYqBpG9SUpRjHv
- Dal 7/12/2026 (non ancora pubblicato): resta solo la versione Adulti (13 puntate) + Gara; Bambini e Famiglia tolte dall'app; le puntate Famiglia restano nei sorgenti solo come base delle Adulti. Ogni scheda mostra complessità (stelle, calcolate in build2.py) e minuti.
- Fino a v16: 13 puntate × 3 livelli = 39 versioni + Gara del mese:
  - Famiglia: ep1 Il cavallino d'oro (Este), ep2 Amici di Roma (Patavium), ep3 Fuga in laguna (452), ep4 Il primo Doge, ep5 Il furto di San Marco (828), ep6 Le navi dell'Arsenale (1574), ep7 Lo sposalizio del mare, ep8 In viaggio con Marco Polo, ep9 Lepanto (senza battaglia), ep10 L'ultimo Doge e Venezia oggi; speciali a1f/a2f/a3f.
  - Bambini (k) e Adulti (a) di tutte; speciali per adulti a1 Come si elegge un doge (1423), a2 Il ponte di Rialto, a3 La peste e il Redentore (titolo arancione «SPECIALE»).
  - Gara del mese: g2611 «I segreti di Murano» (novembre 2026). Classifica Firebase funzionante.
- Colori dei livelli: Bambini verde, Famiglia oro, Adulti blu, Gara arancione.
- Disegni «ricchi» (sfondi, luci, ombre) su tutte le carte.
- 4 mappe storiche (Veneti antichi, laguna, Stato da Terra ~1500, Stato da Mar) nel menu «Mappe» e pulsante «Mappa» in partita col luogo lampeggiante; si sbloccano vincendo una puntata collegata.
- Guida «Schermo intero e TV» (Smart TV, Chromecast/Smart View/AirPlay, HDMI). Tastiera come al telefono.

- Prova Lepanto più complessa (ep9a): dopo le catene enigma «Lo schieramento» (40, risposta 52), trappole 62 e 56, bussola 9 + galea 22 = 31 finale «In salvo!». Carte nuove in episodi/ep9a_new.json (disegnate in ep9a_work/). Da far provare a Stanislao prima di fare le altre.

- 8/12/2026: tutte le puntate Adulti allungate e più difficili (circa 100 carte nuove: enigmi, trappole, combinazioni, nuovi finali; ep1a invariata). Speciali ora a1a/a2a/a3a. Stelle di complessità ritarate. Disegni delle carte nuove provvisori: elenco in /mnt/project-files/leoni/carte_nuove_da_ridisegnare.md per il thread immagini. Non ancora pubblicato.

## In pausa / da decidere
- Attività programmata «Gara del mese – Leoni di Laguna» (il 26 di ogni mese alle 21:17): **in pausa dal 10/11/2026** per scelta di Stanislao; la gara di dicembre non è uscita. Riattivarla solo se lo chiede. Il 7/12 il suo prompt è stato aggiornato per usare questo repo (tools/prepara.sh, agente leoni-gara, verifica e pubblica).
- Grafica Adulti «alla Canaletto»: fatta una prova su 4 carte (cornice avorio/oro, caratteri Cormorant/EB Garamond). I file della prova non sono stati salvati: da rifare se Stanislao decide di procedere. Alternative discusse: immagini AI (ArtCraft, Pippit, Canva) con i numeri sovrapposti dal codice.
- Idee proposte e non fatte: suoni e musica, carte da stampare per ogni puntata, statistiche/medaglie, mappa della terraferma collegata a più puntate.

## Avvisi
- 7/12/2026: `src/tv/overflow.js` ora aspetta i caratteri prima di misurare (prima rimpiccioliva a caso i disegni di 12 carte su main). Pubblicato su main (v16) insieme al pulsante «Classifica» che mostra l'ultima gara uscita.
- GitHub ha segnalato la chiave web Firebase: è pubblica per progetto (falso positivo); consigliato limitarla al dominio geomstanislao.github.io nella console Google Cloud.
- La pagina pesa ~11 MB (tutte le carte SVG dentro index.html): se cresce ancora, valutare il caricamento a richiesta.
