#!/bin/bash
# The page of one named commit, from nothing. Four steps (pack stands in for send), from the repository; each ends with 1 if something is wrong.
#   page/publish.sh send  COMMIT JOB [proof.json]    builds the solids of COMMIT on the farm and packs them; then: farm wait JOB
#   page/publish.sh pack  COMMIT JOB FOLDER [proof.json]   instead of send, when the solids of COMMIT are home already: FOLDER is the dense folder of that run, with out/, order.json and what it made beside them (parts-dense.csv in it or above it). Packs here, in a minute; JOB is a new name
#   page/publish.sh build COMMIT JOB [proof.json]    a clean copy of COMMIT in ~/render/page/final, with that pack, and page/disco.html made there (page/index.html is the same file). Refuses when pack, parts list, weights, notes, order or proof disagree
#   page/publish.sh test  JOB2                       the whole suite on that page on phone, tablet and laptop sizes; then: farm wait JOB2 (its last line must say 0 failed, 0 not tried)
#   page/publish.sh take                             copies page/disco.html, page/index.html, the pack and the parts list into the repository and prints the commit command
# proof.json: dense/order/proof.json of the prover's whole run on COMMIT. Without it the page says at every step that it is not tested. If it was given on other solids, order or joints, `build` stops.
set -e; H=$(cd "$(dirname "$(readlink -f "$0")")" && pwd); R=$(git -C "$H" rev-parse --show-toplevel); F=${FINAL:-$HOME/render/page/final}; DO=$1; [ $# -gt 0 ] && shift
full(){ [ -z "$1" ] || readlink -f "$1"; }; field(){ python3 -c 'import json,sys; q=json.load(open(sys.argv[1])); print((q["order"]["proof"] or "") if sys.argv[2]=="proof" else q["commit"])' "$1" "$2"; }
case $DO in
send) P=$(full "$3"); cd "$R"; REV=$1 PROOF=$P bash "$H/tests/farm_set.sh" send "$2";;
pack) V=$(git -C "$R" rev-parse "$1"); J=$HOME/render/page/packs/$2/pageset; S=$(full "$3"); P=$(full "$4"); W=$HOME/render/page/packs/$2/tree; [ -d "$S/out" ] && [ -s "$S/order.json" ] || { echo "no solids or no order in $3"; exit 1; }; [ ! -e "$W" ] || { echo "$2 is taken; choose a new name"; exit 1; }
  C=$(ls "$S/parts-dense.csv" "$S/../parts-dense.csv" 2>/dev/null | head -1); [ -n "$C" ] || { echo "no parts-dense.csv beside the solids"; exit 1; }
  mkdir -p "$J/packed" "$J/dense"; git -C "$R" worktree prune; git -C "$R" worktree add -q --detach "$W" "$V"; ln -sfn "$H/node_modules" "$W/page/node_modules"; ln -sfn "$S/out" "$W/dense/out"; for f in order pose joints; do [ ! -s "$S/$f.json" ] || cp "$S/$f.json" "$W/dense/"; done; cp "$C" "$W/parts-dense.csv"; [ -z "$P" ] || cp "$P" "$W/dense/order/proof.json"
  cd "$W/page"; ROOT=$W OUT=$J/packed python "$R/dense/slot.py" page node pack.mjs 2>&1 | grep -v -i "warn\|repars\|elimin\|trace" | tee "$J/pack.log"; cp "$W/parts-dense.csv" "$J/"; cp "$W/dense/order.json" "$J/dense/"; ls -l "$J/packed";;
build) J=$HOME/lane/farm/done/$2/pageset; [ -d "$J" ] || J=$HOME/render/page/packs/$2/pageset; P=$(full "$3"); V=$(git -C "$R" rev-parse "$1"); [ -s "$J/packed/k4s.o" ] || { echo "no pack in $J"; exit 1; }
  [ "$(git -C "$R" rev-parse "$(field "$J/packed/pack.json" commit)")" = "$V" ] || { echo "the pack is of another commit"; exit 1; }
  [ -z "$P" ] || [ -n "$(field "$J/packed/pack.json" proof)" ] || { echo "the packer left these verdicts out: other solids, order or joints (see pack.log), or the job was sent without them"; exit 1; }
  git -C "$R" worktree prune; if [ -e "$F/.git" ]; then git -C "$F" checkout -q -f --detach "$V"; else git -C "$R" worktree add -q --detach "$F" "$V"; fi
  ln -sfn "$H/node_modules" "$F/page/node_modules"; cp "$J"/packed/* "$F/page/assets/"; cp "$J/parts-dense.csv" "$F/"; cp "$J/dense/order.json" "$F/dense/"; cp "$R/renders/hero.png" "$R/renders/hero.json" "$F/renders/" 2>/dev/null || true; rm -f "$F/dense/order/proof.json"; [ -z "$P" ] || cp "$P" "$F/dense/order/proof.json"
  cd "$F"; env -u TRIAL -u OUT -u PACK -u ROOT -u ORDER -u NO_ORDER -u PROOF node page/build.mjs; ls -l "$F/page/disco.html"; cmp "$F/page/disco.html" "$F/page/index.html"; echo "to look at it: page/serve.sh $F/page";;
test) cd "$F"; bash page/tests/farm_suite.sh send page/disco.html "$1";;
take) A="disco.html index.html assets/k4s.a assets/k4s.b assets/k4s.o assets/pack.json assets/notes.json assets/warm.json assets/poster-wide.webp"; for f in $A; do cp "$F/page/$f" "$R/page/$f"; done; cp "$F/parts-dense.csv" "$R/"
  echo "now:  git add -f $(for f in $A; do printf 'page/%s ' $f; done)parts-dense.csv && git commit -- $(for f in $A; do printf 'page/%s ' $f; done)parts-dense.csv";;
*) sed -n 2,8p "$H/publish.sh"; exit 2;; esac
