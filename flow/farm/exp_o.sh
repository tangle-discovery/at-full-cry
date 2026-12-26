# sharp-edged orifice, then the coaxial ejector, by our own solver, three meshes
go() { python -u "$@" 2>&1 | grep --line-buffered -v "Warp\|^layer" | cut -c1-1800; }
for l in 0 1 2; do for r in 1.2 1.6 2 3; do go val_gas.py orifice $r $l; done; done; for l in 0 1; do for r in 11 8 4; do go val_gas.py ejector $r $l; done; done; go val_gas.py ejector 11 2
