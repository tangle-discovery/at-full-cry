# the engine at .4 in with the new solver: time per step, 5 minutes with and without heat to the walls; new front end (9ddbaf4), cylinders of 8bfa189
export FLOW_NOTE="timing only, not a result"; C=$BIG/c40_9dd.npz; [ -f $C ] || python engine3d.py cut geom/t6 $C .4 2>&1 | grep -v "Warp\|layer"
sha256sum $C | cut -c1-16
for w in 0 1; do echo "== walls $w"; FLOW_WALLS=$w python -u engine3d.py run $C geom/state/r38.json /tmp/t$w .1 2>&1 | grep --line-buffered -v Warp | cut -c1-1500; done
