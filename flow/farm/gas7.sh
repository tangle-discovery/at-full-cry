# published experiments again on the code of 24 December 2026, 18 h (small cells keep to their own side of a throat; averages over settled windows): three meshes each; one card
export PYTHONPATH=$PWD/flow/lib/gpu WARP_CACHE_PATH=$PWD/flowrun/warpcache; mkdir -p flowrun flow/results; cd flow
go() { timeout 9000 python "$@" 2>&1 | grep -v "Warp CUDA" | tail -n ${N:-2} | cut -c1-900; }
for l in 0 1 2; do for r in 1.2 1.6 2 3; do go val_gas.py orifice $r $l; done; for a in "in .1" "in .2" "out .1" "out .3"; do N=8 go val_gas.py sleeve $a $l; done; done
for l in 0 1; do for r in 11 8 4; do go val_gas.py ejector $r $l; done; done; go val_gas.py ejector 11 2
python slot_test.py all 2>&1 | grep --line-buffered -v Warp
