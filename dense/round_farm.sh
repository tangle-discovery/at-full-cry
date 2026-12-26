#!/bin/bash
# the whole-engine checks on the farm, from the folder above dense/: results land in farmout/
set +e; T=$PWD; O=$T/farmout; rm -rf $O; mkdir -p $O; export HOME=$T/.home SLOT_HELD=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 FIT_JOBS=${FARM_CPUS:-32}; mkdir -p $HOME/render/fit $HOME/slots
echo "cpus $FARM_CPUS"; python -V; t(){ local n=$1; shift; local a=$(date +%s); "$@" > $O/$n.log 2>&1; echo "---- $n: exit $?, $(( $(date +%s)-a )) s"; tail -${L:-6} $O/$n.log | cut -c1-400; }
if [ "$1" = build ]; then t make python make.py --jobs 16; fi
cd dense; t fitup python fitup.py; t join python order/join.py
( t strict python strict.py ) > $O/s1 & ( t fitloop python fitloop.py once ) > $O/s2 & ( t lines python lines.py --faults ) > $O/s3 & wait; cat $O/s1 $O/s2 $O/s3          # lines: every air line end to end, every brake cock open and shut
cp $HOME/render/fit/*.txt $HOME/render/fit/*.json $O/ 2>/dev/null; cp order.json $O/ 2>/dev/null; true
