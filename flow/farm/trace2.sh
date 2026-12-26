# the last bit before the breakdown again: the pair joined and not, slopes taken away in cells that touch a wall; slopes in cut cells mended
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; cd flow; while [ ! -f ../flowrun/w.05_break.npz ]; do sleep 5; done; sleep 5
python window.py run ../flowrun/w.05.npz geom/state/w_right_cut.json ../flowrun/w.05_break.npz 0 'as it was|mended|touch a wall|stand alone|slopes at walls' 2>&1 | grep --line-buffered -v Warp
