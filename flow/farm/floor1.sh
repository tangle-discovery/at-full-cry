# the window at .05 in from the state saved at 111.2 degrees to its end; at the first floor that acts: back, and step by step to the cell
FLOW_START=$BIG/w.05_break.npz python -u window.py run $BIG/w.05.npz geom/state/w_right_cut.json results/window_.05_from111.npz 11 2>&1 | grep --line-buffered -v Warp | cut -c1-1500
