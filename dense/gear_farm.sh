#!/bin/bash
# The running clearances on the farm, where there is no node: poses are written here first with
#   python gearcheck.py --write-poses gear_poses.json
# planted faults, then the engine as set up, then with every joint at the end of its play (1916 federal limits)
cd "$(dirname "$0")"; mkdir -p farmgear; rm -f gearcheck.json gearcheck_worn.json; export GEAR_POSES=gear_poses.json; r=0; N=${FARM_CPUS:-8}
python gearcheck.py --planted | tee farmgear/planted.log
python gearcheck.py --n 360 --jobs $N | tee farmgear/gear.log
python gearcheck.py --n 72 --worn --jobs $N | tee farmgear/worn.log
need() { for f in "$@"; do [ -s "$f" ] || { echo "RESULT MISSING: $f"; r=1; }; done; }          # a job that ends well has all its results
cp gearcheck.json gearcheck_worn.json farmgear/; need farmgear/gearcheck.json farmgear/gearcheck_worn.json farmgear/planted.log farmgear/gear.log farmgear/worn.log
grep -q "^gearcheck" farmgear/gear.log && grep -q "^gearcheck, worn" farmgear/worn.log || { echo "RESULT MISSING: a last line"; r=1; }
[ "$(grep -c "^planted" farmgear/planted.log)" = 6 ] && ! grep -q "NOT FOUND" farmgear/planted.log || { echo "a planted fault is missing"; r=1; }
echo "gear job: exit $r (0: all results are there; whether the engine passes stands in the lines above)"; exit $r
