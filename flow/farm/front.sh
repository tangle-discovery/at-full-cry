# her front end, steady blast, three meshes of the lugged nozzle at test 4059, then other tests and the round nozzle on the middle mesh. Solids: raw smokebox of 24 December 13:21, before the shared check
export FLOW_NP=$FARM_CPUS; mkdir -p flowrun/geom; cp flow/geom/{lug,round}.{stl,json} flowrun/geom/
go() { python flow/front.py "$@" > /tmp/f.txt 2>&1 && { echo "ok $*"; tail -n 1 /tmp/f.txt; } || { echo "FAILED $*"; tail -n 3 /tmp/f.txt; }; }
FLOW_END=1600 go 4059 0; FLOW_END=1800 go 4059 1; FLOW_END=1800 go 4054 1; FLOW_END=1800 go 4050 1; FLOW_END=1800 go 4059 1 round; FLOW_END=2200 go 4059 2
