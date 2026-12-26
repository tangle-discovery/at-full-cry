#!/bin/bash
# The check of all pairs on the farm, where there is no node: poses are written here first with   python allpairs.py --write-poses all_poses.json
cd "$(dirname "$0")"; mkdir -p farmall; rm -f allpairs.json allpairs_worn.json; export ALL_POSES=all_poses.json; r=0; N=${FARM_CPUS:-8}
python allpairs.py --planted --step 15 --jobs $N | tee farmall/planted.log
python allpairs.py --step ${STEP:-1} --jobs $N | tee farmall/all.log
[ -n "$NOWORN" ] || python allpairs.py --worn --jobs $N | tee farmall/worn.log
cp allpairs*.json farmall/ 2>/dev/null
for f in farmall/planted.log farmall/all.log farmall/allpairs.json $([ -n "$NOWORN" ] || echo farmall/worn.log farmall/allpairs_worn.json); do [ -s $f ] || { echo "RESULT MISSING: $f"; r=1; }; done
grep -q "^allpairs: " farmall/all.log || { echo "RESULT MISSING: a last line"; r=1; }
grep -q "^allpairs, planted: all found" farmall/planted.log || { echo "a planted fault is missing"; r=1; }
echo "all pairs job: exit $r (0: all results are there; whether the engine passes stands in the lines above)"; exit $r
