#!/bin/bash
# Builds the page from what is committed and nothing else, so that a file left out of a commit shows at once.   page/tests/committed.sh PACKFOLDER [COMMIT]     (a trial, beside the working folder)
set -e -o pipefail; R=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); P=$(cd "$1"; pwd); S=$(mktemp -d); trap 'rm -rf "$S"' EXIT
git -C "$R" archive "${2:-HEAD}" page physics validation flow/page machine.json knowledge.json make.py renders/hero.png renders/web dense | tar -x -C "$S"; ln -s "$R/page/node_modules" "$S/page/node_modules"; git -C "$R" rev-parse "${2:-HEAD}" > "$S/COMMIT"
cd "$S"; TRIAL=1 PACK=$P OUT=$S/page.html ${PROOF:+env PROOF=$PROOF} node page/build.mjs > "$S/log" 2>&1 || { grep -v -i "warn\|repars\|elimin\|trace" "$S/log" | tail -20; echo "WRONG: what is committed does not build"; exit 1; }
[ -s "$S/page.html" ] && echo "what is committed builds: $(stat -c %s "$S/page.html") bytes"
