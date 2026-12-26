# own solver, traps and sharp orifice; one card
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun; cd flow
go() { timeout 7200 python "$@" 2>&1 | grep -v "Warp CUDA" | tail -n ${N:-2} | cut -c1-900; }
N=9 go gas3d_test.py crack; N=9 go gas3d_test.py cycle; N=9 go gas3d_test.py shut rest
for l in 0 1 2; do for r in 1.2 1.6 2 3; do go val_gas.py orifice $r $l; done; done
