# the window from its start with the solver as it now stands, at .05 in and then .1 and .2: floors and law, and the spread between the sizes
for h in .05 .1 .2; do python -u window.py run $BIG/w$h.npz geom/state/w_right_cut.json results/window_$h.npz 11 2>&1 | grep --line-buffered -v Warp | cut -c1-2500; done
