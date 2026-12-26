#!/usr/bin/env bash
# Recomputes the headline numbers from source and fails if any has drifted. Three minutes on a quiet machine, up to seven on a busy one. ./check.sh          ./check.sh --accept writes new expected values (say why in decisions.jsonl)
cd "$(dirname "$0")"; [ -f ~/shop/env.sh ] && . ~/shop/env.sh; T=$(mktemp -d); bad=0
run(){ local n=$1; shift; ( "$@" >"$T/$n.log" 2>&1; echo $? >"$T/$n.rc" ) & }
# ten engine numbers were accepted anew on 25 December 2026: valve gear redrawn from print, tubes necked, 3 1/2 in tail rod, time step mended. Reason for each in decisions.jsonl, found by running every commit between.
run engine node validation/headline.mjs $1            # K4s, L1s, E6s, E3sd, Vincent, breath: against validation/expected.json
run steam  node validation/steam_check.mjs            # steam equation against stored IAPWS points
run step   node validation/step_check.mjs             # halving the engine's time step moves power and steam by less than .3 %, 60 to 320 rpm
run gear   node validation/gear_check.mjs             # travel and cut-off front and back against our last accepted gear (no print gives them)
run table  node validation/table.mjs --check           # the table and faults in README.md say what the code says today; node validation/table.mjs writes them
run drive  node validation/drive.mjs 8                # the live engine driven in many orders, every dial checked
wait
run strength python3 analysis/collect.py --check --quick
[ -f build_check.py ] && run works python3 build_check.py
run page   node page/check_page.mjs                   # one file, under 7 MB, nothing fetched
wait
for f in "$T"/*.rc; do n=$(basename "$f" .rc); if [ "$(cat "$f")" = 0 ]; then echo "ok    $n   $(tail -1 "$T/$n.log" | cut -c1-150)"; else echo "FAIL  $n"; tail -15 "$T/$n.log"; bad=1; fi; done
rm -rf "$T"; [ $bad = 0 ] && echo "All headline numbers reproduce." || echo "Something moved."; exit $bad
