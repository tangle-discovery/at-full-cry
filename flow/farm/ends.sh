# port error, every edge by itself: one process a cell size
for h in .4 .2 .1 .05; do node flow/porterror.mjs ends $h > flow/results/ends_$h.txt 2>&1 & done; wait; cat flow/results/ends_*.txt
