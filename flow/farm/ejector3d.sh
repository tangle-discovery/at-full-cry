# the ejector as built, side walls and all, three meshes
export FLOW_NP=$FARM_CPUS; for l in 0 1 2; do FLOW_END=$((3000+600*l)) python flow/val_ejector.py 11 $l 3d || tail -n 5 flowrun/ej3d11_L$l/log.*; done; FLOW_END=3600 python flow/val_ejector.py 4 1 3d;  FLOW_END=3600 python flow/val_ejector.py 8 1 3d
