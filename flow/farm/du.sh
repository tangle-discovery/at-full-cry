# what of ours lies on the farm: sizes and ages, nothing touched
cd ../../..; pwd | sed 's/.*work/work/'; df -h . | tail -1 | cut -c20-; du -sm flowrun flow flow/jobs flow/lib 2>/dev/null; echo "== flowrun"; du -sm flowrun/* | sort -rn | head -70 | while read m f; do echo "$m MB $(date -r $f +%d_%H:%M) $f"; done; echo "== jobs"; du -sm flow/jobs/* | sort -rn | head -12
