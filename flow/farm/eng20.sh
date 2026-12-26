#!/bin/bash
# the engine at .2 in a quarter turn a job, so that the state comes home each time and a lost machine costs a quarter turn:   flow/farm/eng20.sh w|r QUARTERS_SO_FAR+1      starts from the settled .28 in state
cd "$(dirname "$0")/../.."; s=$1; q=$2; [ $s = w ] && L=wrong || L=right; T=$(python3 -c "print($q/4)"); f=flow/farm/e20_${s}_$q.sh; cat > $f <<X
export FLOW_NOTE="valves $L, .2 in, cylinders b718589, front end 9ddbaf4, no heat to walls, one gas"; C=\$BIG/c20_t7_$s.npz; O=\$BIG/t7_20_$s; [ -f \$C ] || python engine3d.py cut geom/t7 \$C .2 2>&1 | grep -v "Warp\|layer"
mkdir -p \$O; [ -f home/save.npz ] && cp home/save.npz home/series.npz \$O/          # a state sent from home: after a machine was replaced
[ -f \$O/save.npz ] || { [ $q = 1 ] || { echo "no state to go on from"; exit 5; }; cp \$BIG/t7_28_$s/turn.npz start.npz; echo "starts from .28 in after turn \$(cat \$BIG/t7_28_$s/turn.n)"; export FLOW_FROM=\$BIG/c28_t7_$s.npz,\$PWD/start.npz; }
python -u engine3d.py run \$C geom/state/${s}38.json \$O $T 2>&1 | grep --line-buffered -v Warp | cut -c1-1500; cp \$O/save.npz \$O/series.npz results/; ls -la results; python turns.py repeats \$O/series.npz 2>&1 | grep -v Warp | tail -2
X
flow/farm/send.sh flow-e20${s}$q "--gpus 1 --cpus 4 --hours 12" farm/$(basename $f) geom/t7 geom/state/${s}38.json geom/state/steam_T.json $( [ -d flow/home ] && echo home )
