# every published test but the 3D ejector, on every mesh, mended solver; run from ~/machine: farm run flow-valid --cpus 40 ...
set -u; export FLOW_NP=1; cd flow; mkdir -p results; export FLOW_LIB=$PWD/lib/libengineMotion.so
{ for l in 3 2 1 0; do for r in 11 8 4; do echo "val_ejector.py $r $l"; done; done
  for l in 3 2 1 0; do for a in ".3 $l .98" ".5 $l .98" ".7 $l .98" ".5 $l .76"; do echo "val_port.py iso $a"; done; for r in 1.2 1.6 2 3; do echo "val_port.py orifice $r $l"; done; done
  for l in 0 1 2; do for h in .1 .2 .3 .5 .75; do echo "val_port.py poppet $h $l"; done; done
  for n in 4 8 12; do echo "slide_test.py closed $n"; echo "slide_test.py open $n"; done
} | xargs -P $FARM_CPUS -I{} sh -c 'cd ..; python flow/{} > /dev/null 2> /tmp/fv.$$ && echo ok {} || { echo FAILED {}; tail -n 2 /tmp/fv.$$; }'
