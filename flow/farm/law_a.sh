# slopes by least squares, law of entropy kept: the last bit before the breakdown again; the window at three cell sizes from the start
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun flow/results; cd flow; S=geom/state/w_right_cut.json; q() { grep --line-buffered -v "Warp\|^layer"; }
echo "== trace"; python window.py run ../flowrun/w.05.npz $S ../flowrun/w.05_break.npz 0 'law kept|least squares' 2>&1 | q
echo "== window"; for h in .2 .1 .05; do python window.py run ../flowrun/w$h.npz $S results/window_$h.npz 11 2>&1 | q | cut -c1-2500; done
