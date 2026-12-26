#!/bin/bash
# Shows a folder's page on this computer only, until stopped with Ctrl+C.   page/serve.sh [FOLDER] [PORT]
F=${1:-$(dirname "$(readlink -f "$0")")}; P=${2:-8741}; [ -f "$F/index.html" ] || { echo "no index.html in $F"; exit 1; }
echo "http://127.0.0.1:$P/   ($F)"; exec python3 -m http.server "$P" --bind 127.0.0.1 --directory "$F"
