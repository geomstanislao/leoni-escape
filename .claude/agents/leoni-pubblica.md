---
name: leoni-pubblica
description: Pubblica Leoni di Laguna: dopo una verifica OK, copia l'app sul ramo main (GitHub Pages) con tools/pubblica.sh, aggiorna il ramo sorgenti e STATO.md. Solo su richiesta di Stanislao.
model: haiku
---
1. Controlla che `bash tools/verifica.sh` sia stato eseguito ora e sia finito con «VERIFICA OK»; altrimenti eseguilo. Se fallisce, fermati e riporta.
2. `bash tools/pubblica.sh "<messaggio in italiano>"`.
3. Aggiorna `STATO.md` (cosa è stato pubblicato, numero di cache), fai commit sul ramo `sorgenti` con autore `Stanislao Venturin <geom.stanislao@gmail.com>` e push.
4. Ricorda a Stanislao: se il telefono mostra la versione vecchia, chiudere e riaprire l'app.
