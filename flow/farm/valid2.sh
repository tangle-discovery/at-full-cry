# what flow-valid did not bring home: files that did not come back, and the two ISO plates that broke down (now with a slower start), 8 processors
set -u; export FLOW_NP=1; cd flow; mkdir -p results; touch /tmp/begin
{ for a in ".5 2 .76" ".7 3 .98" ".5 2 .98" ".7 2 .98"; do echo "val_port.py iso $a"; done; for l in 2 1 0; do for r in 1.2 1.6 2 3; do echo "val_port.py orifice $r $l"; done; for h in .1 .2 .3 .5 .75; do echo "val_port.py poppet $h $l"; done; done; echo "val_ejector.py 11 0"
} | xargs -P $FARM_CPUS -I{} sh -c 'cd ..; python flow/{} > /tmp/o.$$ 2> /tmp/fv.$$ && { echo "ok {}"; tail -n 1 /tmp/o.$$; } || { echo FAILED {}; tail -n 2 /tmp/fv.$$; }'
cd ..; mkdir -p flowrun/geom; cp flow/geom/{lug,round}.{stl,json} flowrun/geom/
for l in 0 1; do ( python flow/front2d.py steady 4059 $l > /tmp/f2.$l 2>&1; tail -n 1 /tmp/f2.$l; for k in one two; do ( python flow/twogas.py $k $l > /tmp/tg.$k$l 2>&1; echo "two gases: $k L$l"; tail -n 1 /tmp/tg.$k$l ) & done; wait ) & done; wait
