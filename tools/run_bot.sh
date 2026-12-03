#!/bin/zsh
# uso: tools/run_bot.sh <slug>  → imprime el resultado del bot (Chrome headless). Requiere servidor: python3 -m http.server 8765
cd ~/esquiva-hoyos
sed 's#</body>#<script src="tools/bot.js"></script></body>#' index.html > _bot.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-first-run --virtual-time-budget=900000 \
  --dump-dom "http://localhost:8765/_bot.html?c=$1&n=${2:-99}" 2>/dev/null | sed -n '/<pre id="bot">/,/<\/pre>/p' | sed 's/<[^>]*>//g'
rm -f _bot.html
