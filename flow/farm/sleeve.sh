# NACA Report 717: sliding slot, both ways, three meshes; four runs at a time
export FLOW_NP=8; { for l in 0 1 2; do for a in "in .1" "in .2" "out .1" "out .3"; do echo "$a $l"; done; done; } | xargs -P 4 -I{} sh -c 'python flow/val_sleeve.py {} > /tmp/s.$$ 2>&1 && { echo ok {}; cat /tmp/s.$$; } || { echo FAILED {}; tail -n 2 /tmp/s.$$; }'
