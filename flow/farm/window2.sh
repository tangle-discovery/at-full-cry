# the window again on the mended movers; if it breaks down it says where
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun flow/results; cd flow
for h in .05 .2 .1; do [ -f ../flowrun/w$h.npz ] || python window.py cut geom/t3 ../flowrun/w$h.npz $h 2>&1 | grep --line-buffered -v "Warp\|layer"; python window.py run ../flowrun/w$h.npz geom/state/w_right_cut.json results/window_$h.npz 11 2>&1 | grep --line-buffered -v Warp; done
