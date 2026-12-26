# the window at .05 in up to its breakdown (15 min), then the last bit again with one thing changed at a time
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun flow/results; cd flow; S="geom/state/w_right_cut.json"
[ -f ../flowrun/w.05_break.npz ] || python window.py run ../flowrun/w.05.npz $S results/window_.05.npz 11 2>&1 | grep -v Warp | cut -c1-500 | head -4
python window.py run ../flowrun/w.05.npz $S ../flowrun/w.05_break.npz 0 2>&1 | grep --line-buffered -v Warp
