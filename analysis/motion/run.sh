#!/bin/bash
# farm or here, from the folder above analysis/: bash analysis/motion/run.sh    bodies in analysis/motion/stl (solids.py --stl), results in analysis/motion/out (or OUT=name)
cd "$(dirname "$0")"; export OUT=${OUT:-out}; TET=tet_$OUT; export TET; rm -rf $OUT $TET; mkdir -p $OUT $TET; export PYTHONPATH=$PWD/py;          # py/ holds pytetwild, where the machine has none: pip install --no-deps --target py pytetwild
 R=${MAMBA_ROOT_PREFIX:-$(dirname $(dirname $(dirname $(which python))))}; FE=$(ls -d $R/envs/fem/bin/python $R/fem/bin/python 2>/dev/null | head -1); python -c 'import ngsolve' 2>/dev/null && FE=python; echo "python for the stress: $FE"; TW=python; python -c 'import pytetwild' 2>/dev/null || TW=$FE
one() { b=$1; e=$2; $TW ../frame/mesh.py stl/$b.stl $TET/${b}_$e.npz $e && $FE fe.py $b $TET/${b}_$e.npz hand.json $OUT/${b}_$e.json && { [ $b = yoke ] && $FE fe.py $b $TET/${b}_$e.npz hand.json $OUT/${b}_tied_$e.json tied; true; }; }
export -f one; export TW FE THREADS=4 OMP_NUM_THREADS=4
[ -n "$BODIES" ] && printf '%s\n' "$BODIES" | tr ',' '\n' > $OUT/list || printf '%s\n' "plate .5" "plate .3" "main_rod .7" "main_rod .45" "side_rod .7" "side_rod .45" "crosshead .6" "crosshead .4" "guide .9" "guide .6" "yoke .9" "yoke .6" > $OUT/list; xargs -P $(( ${FARM_CPUS:-8} / 4 )) -I{} bash -c 'set -- {}; one $1 $2 > $OUT/$1_$2.log 2>&1; echo "$1 $2 exit $?"' < $OUT/list
cat $OUT/*.log
r=0; while read b e; do for f in $OUT/${b}_$e.json $([ $b = yoke ] && echo $OUT/yoke_tied_$e.json); do [ -s $f ] || { echo "RESULT MISSING: $f"; r=1; }; done; done < $OUT/list; [ $(wc -l < $OUT/list) -gt 0 ] || r=1; echo "$(wc -l < $OUT/list) bodies asked for, exit $r"; exit $r          # a body that failed must not hide behind the others. Two runs at once need two folders: OUT=name
