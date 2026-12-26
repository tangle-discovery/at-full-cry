# what of ours lies on the farm, nothing touched; and the last whole-turn states of the engine runs brought home
df -h . | tail -1; (cd $BIG/..; du -sm flowrun/* flow/jobs/* flow/lib | sort -rn | head -90 | while read m f; do echo "$m MB $(date -r $f +%d_%H:%M) $f"; done)
for s in w r; do O=$BIG/t7_40_$s; ls -la --time-style=+%d_%H:%M $O | grep "save\|turn\|series"; cp $O/turn.npz results/turn_40_$s.npz; cp $O/turn.n results/turn_40_$s.n; cp $O/series.npz results/t7_40_$s.npz; done; sha256sum results/*
