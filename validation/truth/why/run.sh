#!/bin/sh
# Copies the engine model to a scratch place and runs the tests on the copy; nothing in the tree is changed.  sh validation/truth/why/run.sh [scratch folder]
set -e
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); S=${1:-$(mktemp -d)}; mkdir -p "$S/m"
cp -r "$R/physics" "$R/validation" "$R/analysis" "$R/machine.json" "$S/m/"; cp "$H"/t*.mjs "$S/"; cd "$S"
for t in 1 2 3 4 5 7 8; do echo "== t$t"; node "t$t.mjs"; done
