# sharp orifice, finer and finer at the edge of the hole; one card
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; cd flow
for r in 1.2 2; do python orifice_look.py $r edge 2>&1 | grep --line-buffered -v Warp; done
