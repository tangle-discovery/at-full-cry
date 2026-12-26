#!/bin/bash
# from the folder above dense/: fit up, then take the named steps apart backwards, FARM_CPUS at a time.  bash dense/order/solve_farm.sh cab@cab_made.sheets+cab_made.posts mountings@er_mount.bell ...
set +e; T=$PWD; O=$T/farmout_solve; rm -rf $O; mkdir -p $O; export HOME=$T/.home SLOT_HELD=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 FIT_JOBS=${FARM_CPUS:-32} NUMBA_CACHE_DIR=$T/.nb; mkdir -p $HOME/render/fit $HOME/slots
cd dense; a=$(date +%s); python fitup.py > $O/fitup.log 2>&1; echo "fitup exit $?, $(( $(date +%s)-a )) s"; tail -4 $O/fitup.log
python order/join.py > $O/join.log 2>&1; tail -6 $O/join.log
printf '%s\n' "$@" | sed 's/@/ /' > $O/list          # each argument: section@step or section@step+step
xargs -P $(( ${FARM_CPUS:-32} * 3 / 4 )) -L 1 bash -c 'python order/solve.py $0 step=$1 out='$O'/$0@$1.json > '$O'/$0@$1.log 2>&1; echo "$0 $1 exit $?"' < $O/list
grep -HE "never come free|STUCK|NOTOOL|LOOSE" $O/*.log | sed "s#$O/##"
