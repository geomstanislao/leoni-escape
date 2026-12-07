#!/usr/bin/env bash
# Verifica completa: spec, versioni dei livelli, build dell'app, partite automatiche.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/src/episodi"
for s in spec spec2 spec3 spec4; do python3 -I "$s.py" | grep -E "COLLISION|Error" && { echo "ERRORE in $s.py"; exit 1; } || true; done
for f in levels_extra/*.json; do r=$(python3 check_level.py "$f"); [ "$r" = "OK" ] || { echo "$f: $r"; exit 1; }; done
python3 levels.py | tail -1
cd "$ROOT/src/tv"
mkdir -p download ../pwa
python3 build2.py | cut -c1-60
node --check game2.js
node test3.js > test_out.txt 2>&1 || true
tot=$(grep -c "win true" test_out.txt || true); bad=$(grep -E " win false|errs \[[^]]" test_out.txt || true)
tail -2 test_out.txt
echo "Versioni vinte: $tot"
[ -z "$bad" ] || { echo "PROBLEMI:"; echo "$bad"; exit 1; }
echo "VERIFICA OK"
