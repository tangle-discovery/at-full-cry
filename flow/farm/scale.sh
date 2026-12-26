# how fast the packaged solver goes: the stand-in engine (203,341 cells, plain shapes, not hers), 200 steps on 8, 16 and 32 processors, one after the other
export FLOW_LIB=$PWD/flow/lib/libengineMotion.so; cd flow/geom
for n in 8 16 32; do rm -rf s$n; cp -r mk0 s$n; cd s$n; sed -i "s#motionSolverLibs (\"[^\"]*\")#motionSolverLibs (\"$FLOW_LIB\")#" constant/dynamicMeshDict
sed -i 's/writeInterval 8;/writeInterval 200;/; /^profiling/d' system/controlDict; echo "FoamFile{version 2.0;format ascii;class dictionary;object decomposeParDict;} numberOfSubdomains $n;method scotch;" > system/decomposeParDict
foam decomposePar > log.d 2>&1; timeout 2400 foam -n $n rhoPimpleFoam > log.r 2>&1; echo "== $n processors: $(grep -c '^Time = ' log.r) steps, machine $(uptime | sed 's/.*load/load/')"; grep "^ExecutionTime" log.r | sed -n '50p;200p'; grep "^Time = " log.r | sed -n '50p;200p'; grep -m1 -A5 FATAL log.r; cd ..; done
