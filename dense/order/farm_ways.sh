#!/bin/bash
# only the search for ways, on the farm: farm_ways.sh SECTION...   results in farmsteps/aw.json and aw.log
T=$PWD; O=$T/farmsteps; rm -rf $O; mkdir -p $O; export HOME=$T/.home2 SLOT_HELD=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 FIT_JOBS=${FARM_CPUS:-32}; mkdir -p $HOME/render/fit $HOME/slots; cd dense
python fitup.py > $O/fitup.log 2>&1; python order/join.py > $O/join.log 2>&1; tail -1 $O/join.log | cut -c1-300
python order/autoway.py $O/aw.json $(echo "$@" | tr ' ' ',') > $O/aw.log 2>&1; tail -n 3 $O/aw.log | cut -c1-300
[ -s $O/aw.json ] || { echo 'RESULT MISSING: aw.json'; exit 1; }
