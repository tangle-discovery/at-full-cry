#!/bin/bash
# view.sh OUT.png SUB[,SUB|all] [azimuth=-55] [elevation=12] [width=900] [lo=x:y:z|-] [hi=x:y:z|-] [cut=y:0] [at=PX:PY,...]
# A quick picture of what is in dense/out, by look.py (seconds, one processor, no Blender). azimuth 0 = from ahead, -90 = from the engine's right, 180 = from behind. lo hi: a window in inches. cut=y:0 opens the solids there and shows the cut faces red. at=: names the pieces under those pixels. It waits its turn (slot.py: two previews at a time).
. ~/shop/env.sh; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1; cd ~/machine/dense; o="$1"; case "$o" in /*) ;; *) o="$OLDPWD/$o";; esac; shift; exec python slot.py look python look.py "$o" "$@"
