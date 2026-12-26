export WAY=out OP=.3
# NACA 717, sliding slot, by our own solver: one way and opening, three meshes, coarse to fine
for l in 0 1 2; do python -u val_gas.py sleeve $WAY $OP $l 2>&1 | grep --line-buffered -v "Warp\|^layer" | cut -c1-1800; done
