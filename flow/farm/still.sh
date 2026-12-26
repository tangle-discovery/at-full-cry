# the window with valve and piston held still at three openings, the same three cell sizes, 3 degrees of time (8.3 ms) each
for h in .2 .1 .05; do for o in .05 .1 .2; do echo "== cells $h, opening $o"; FLOW_HOLD=$o python -u window.py run $BIG/w$h.npz geom/state/w_right_cut.json results/still_${h}_o$o.npz 3 2>&1 | grep --line-buffered -v Warp | cut -c1-2500; done; done
