# slopes by least squares, law of entropy kept: the traps, the slopes, the sharp edge, the slot against theory
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun flow/results; cd flow; S=geom/state/w_right_cut.json; q() { grep --line-buffered -v "Warp\|^layer"; }
echo "== traps"; python gas3d_test.py 2>&1 | q
echo "== slopes"; python slope_test.py 2>&1 | q
echo "== corner"; for n in 16 32 64; do python corner_test.py $n .08 1 2>&1 | q; done; python corner_test.py 64 .08 1 keep=0 2>&1 | q
echo "== slot"; python slot_test.py all 2>&1 | q
