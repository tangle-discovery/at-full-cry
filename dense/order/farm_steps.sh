#!/bin/bash
# prove some sections of the order on the farm, from the folder above dense/: farm_steps.sh SECTION...   one step a run, many at once; results in farmsteps/
T=$PWD; O=$T/farmsteps; rm -rf $O; mkdir -p $O; export HOME=$T/.home2 SLOT_HELD=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 FIT_JOBS=${FARM_CPUS:-32}; mkdir -p $HOME/render/fit $HOME/slots; cd dense
python fitup.py > $O/fitup.log 2>&1; tail -2 $O/fitup.log; python order/join.py > $O/join.log 2>&1; tail -3 $O/join.log | cut -c1-300
python - "$@" > $O/ids <<'P'
import json, sys
[print(s['id']) for f in sys.argv[1:] for s in json.load(open(f'order/{f}.json'))]
P
python order/prove.py --only "$(tail -1 $O/ids)" --jobs 1 > /dev/null 2>&1          # compiles once
xargs -P $(( ${FARM_CPUS:-32} / 2 )) -I{} sh -c 'python order/prove.py --only {} --all --jobs 2 > '$O'/{}.txt 2>&1; echo "exit $?" >> '$O'/{}.txt' < $O/ids
echo "steps $(wc -l < $O/ids), clean $(grep -lE '^exit (0|3)$' $O/*.txt | wc -l), blocked $(grep -l '^exit 1$' $O/*.txt | wc -l), other $(grep -lE '^exit' $O/*.txt | xargs grep -LE '^exit (0|1|3)$' | wc -l)"
python order/autoway.py $O/aw.json $(echo "$@" | tr ' ' ',') > $O/aw.log 2>&1; tail -n 3 $O/aw.log | cut -c1-300
