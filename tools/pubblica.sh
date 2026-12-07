#!/usr/bin/env bash
# Pubblica l'app costruita (src/pwa/index.html) sul ramo main: aumenta la cache di sw.js, commit e push.
# Uso: bash tools/pubblica.sh "messaggio del commit"   (prima eseguire tools/verifica.sh)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MSG="${1:-Aggiornamento del gioco}"
[ -f "$ROOT/src/pwa/index.html" ] || { echo "Manca src/pwa/index.html: eseguire prima tools/verifica.sh"; exit 1; }
WT="$ROOT/.main_worktree"
cd "$ROOT"
git fetch -q origin main
if [ ! -d "$WT" ]; then git worktree add -q "$WT" origin/main -B main-pubblica; fi
cd "$WT" && git checkout -q -B main-pubblica origin/main
cp "$ROOT/src/pwa/index.html" index.html
cp "$ROOT/src/gara/firestore.rules" firestore.rules
n=$(grep -o "leoni-escape-v[0-9]*" sw.js | grep -o "[0-9]*$"); sed -i "s/leoni-escape-v$n/leoni-escape-v$((n+1))/" sw.js
git add -A
git -c user.name="Stanislao Venturin" -c user.email="geom.stanislao@gmail.com" commit -q -m "$MSG" || { echo "Niente da pubblicare"; exit 0; }
git push -q origin main-pubblica:main
echo "Pubblicato su main (cache v$((n+1))). Il sito si aggiorna in 1-2 minuti."
