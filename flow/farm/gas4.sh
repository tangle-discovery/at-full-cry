# own solver on the ejector and the sleeve valve; one card
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun; cd flow
go() { timeout 9000 python "$@" 2>&1 | grep -v "Warp CUDA" | tail -n ${N:-2} | cut -c1-900; }
for l in 0 1 2; do for a in "in .1" "in .2" "out .1" "out .3"; do N=8 go val_gas.py sleeve $a $l; done; [ $l = 2 ] || for r in 11 8 4; do go val_gas.py ejector $r $l; done; done; go val_gas.py ejector 11 2
