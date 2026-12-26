#!/bin/bash
# farm or here, from the folder above analysis/: bash analysis/motion/eyes_farm.sh     the eyes as drawn, two meshes, all cases; results in analysis/motion/out_eyes
cd "$(dirname "$0")"; O=out_eyes; mkdir -p $O; export THREADS=8 OMP_NUM_THREADS=8
FE=python; python -c 'import ngsolve' 2>/dev/null || FE=$(ls -d ${MAMBA_ROOT_PREFIX:-$(dirname $(dirname $(dirname $(which python))))}/envs/fem/bin/python | head -1); r=0
for j in "front .4" "front .27" "main .4" "main .27"; do set -- $j
 ( $FE eye_drawn.py $1 $2 $O/$1_$2_a.json drawn rule narrow plain > $O/$1_$2_a.log 2>&1; echo "$1 $2 a exit $?" ) &
 ( $FE eye_drawn.py $1 $2 $O/$1_$2_b.json drawn@48000 drawn@-48000 drawn@13900 drawn@-13900 none worn > $O/$1_$2_b.log 2>&1; echo "$1 $2 b exit $?" ) &
done; wait
grep -v '^[0-9]' $O/*.log | cut -d: -f2- ; for j in front_.4 front_.27 main_.4 main_.27; do for p in a b; do [ -s $O/${j}_$p.json ] || { echo "RESULT MISSING $j $p"; r=1; }; done; done; grep -l stuck $O/*.json && r=1; exit $r
