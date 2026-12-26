# whole engine, coarse (.4 in), solids of 8bfa189 with the old smokebox, nozzle and stack: plumbing only, not to be shown, nothing claimed about draught
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun flow/results; cd flow
python -u engine3d.py cut geom/t4 ../flowrun/c40n.npz .4 2>&1 | grep --line-buffered -v "Warp\|layer"
for s in w r; do python -u engine3d.py run ../flowrun/c40n.npz geom/state/${s}38.json ../flowrun/e40_$s 2 2>&1 | grep --line-buffered -v Warp; cp ../flowrun/e40_$s/series.npz results/e40_$s.npz; done
