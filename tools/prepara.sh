#!/usr/bin/env bash
# Prepara l'ambiente (da eseguire la prima volta in una sessione nuova): Python+Pillow, Node+Playwright con Chromium.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
ok=1
command -v python3 >/dev/null || { echo "MANCA python3"; ok=0; }
command -v node >/dev/null || { echo "MANCA node"; ok=0; }
python3 -c "import PIL" 2>/dev/null || pip install -q pillow 2>/dev/null || pip install -q --break-system-packages pillow || { echo "Pillow non installabile"; ok=0; }
if node -e "require('playwright')" 2>/dev/null; then echo "Playwright già presente"; else
  npm install --no-audit --no-fund >/dev/null 2>&1 && echo "Playwright installato in node_modules" || { echo "npm install non riuscito"; ok=0; }
fi
node -e "const {chromium}=require('playwright');chromium.launch().then(b=>{console.log('Chromium OK');return b.close()}).catch(e=>{console.log('Chromium mancante: provo a installarlo');process.exit(3)})"
if [ $? -eq 3 ]; then npx playwright install chromium >/dev/null 2>&1 && echo "Chromium installato" || { echo "Chromium non installabile"; ok=0; }; fi
[ $ok = 1 ] && echo "AMBIENTE PRONTO" || { echo "AMBIENTE INCOMPLETO"; exit 1; }
