# one case of NACA Report 717 by the packaged solver, taken up where it stopped if it was stopped:   sleeve1.sh in|out OPENING LEVEL [TAG '{"scale":.011}']
export FLOW_NP=$FARM_CPUS FLOW_TAG=$4 FLOW_SHAPE=${5:-"{}"}; python flow/val_sleeve.py $1 $2 $3
