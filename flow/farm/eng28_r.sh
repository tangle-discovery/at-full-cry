# the engine at .28 in, 38 % cut-off, 60 rpm, valves right: from the settled .4 in state until a turn repeats the one before; ends with an error if it breaks down or has not settled after 6
. ./eng.sh; H=.28 S=r RPM=60 TURNS="1 2 3 4 5 6" RULE=repeats O=t7_28_r FROM=t7_40_r CF=$BIG/c40_t7_r.npz; run_engine
