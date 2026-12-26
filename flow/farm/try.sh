# trial of the whole engine, coarse (.4 in), old valve table: for the plumbing, the time it takes and how many turns until one repeats the last.  Not to be shown.
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun; cd flow
python -u engine3d.py cut geom/t3 geom/t3/c40.npz .4 2>&1 | grep --line-buffered -v "Warp\|layer"
for s in wrong right; do python -u engine3d.py run geom/t3/c40.npz geom/state/st_${s}_cut.json ../flowrun/try_$s 3 2>&1 | grep --line-buffered -v Warp; mkdir -p results; cp ../flowrun/try_$s/series.npz results/try_$s.npz; done
