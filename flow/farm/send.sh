#!/bin/bash
# a job in a folder of its own, so that nothing sent later can change it:   flow/farm/send.sh NAME "FARM OPTIONS" SCRIPT [FILE under flow/ ...]
# SCRIPT runs inside flow/jobs/NAME, which holds the whole solver and the files named; first it prints the hash of each. $BIG: cells and saved states, shared, never code. Results into results/, brought back from there
set -e; cd "$(dirname "$0")/../.."; N=$1; O=$2; S=$3; shift 3; J=flow/jobs/$N; [ -e $J ] && { echo "$J exists: a name serves once"; exit 1; }; mkdir -p $J/results
cp flow/{gas3d,movers,cells,engine3d,window,turns}.py $J/; cp flow/$S $J/go.sh; mkdir -p $J/geom; cp flow/geom/valve_motion.json $J/geom/          # of 8bfa189
 for f in "$@"; do mkdir -p $J/$(dirname $f); cp -r flow/$f $J/$f; done
echo "commit $(git log -1 --format=%h)$([ -n "$(git status --porcelain -- $(printf 'flow/%s ' gas3d.py movers.py cells.py engine3d.py window.py turns.py $S))" ] && echo ' WITH CHANGES NOT COMMITTED')" > $J/COMMIT; (cd $J; find . -type f ! -name HASHES | sort | xargs sha256sum | cut -c1-16,65- > HASHES)
cat > $J/start.sh <<'X'
R=$PWD; cd "$(dirname "$0")"; export BIG=$R/flowrun PYTHONPATH=$R/flow/lib/gpu WARP_CACHE_PATH=$PWD/warpcache; mkdir -p $BIG results; cat COMMIT; find . -type f ! -name HASHES ! -name start.sh ! -path './warpcache/*' ! -path './results/*' | sort | xargs sha256sum | cut -c1-16,65- | tee /tmp/h.$$; diff /tmp/h.$$ HASHES > /dev/null && echo 'hashes as sent' || { echo 'HASHES DIFFER FROM WHAT WAS SENT'; exit 9; }
. ./go.sh
X
~/shop/bin/farm run $N $O --send $J --get "$J/results/**" -- bash $J/start.sh
