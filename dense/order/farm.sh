#!/bin/bash
# The whole proof on the farm, with one command, from dense/ :
#     bash order/farm.sh            the last commit: exported into an empty folder, all solids built there by make.py until each section fits its neighbours, then proved. This is the run that counts.
#                                   If make.py fails or does not come to rest nothing is proved: exit 3
#     DRAFT=1 bash order/farm.sh    the tree and dense/out as they lie, changed files and all; PROOF.md then says DRAFT
#     ONLY=firebox bash order/farm.sh   some steps of the tree as it lies (a draft by itself): prints the result, writes nothing in order/. With CLEAN=1: the same of the last commit, built there
# Brings back order/proof.json, order/PROOF.md and a stricter look, order/proof_fine.json (rays .005 apart). Same test, same tolerances as here; every proven body is slid out as a solid.
#     CPUS=32 SOLIDS=all HOURS=3 NOWAIT= KEEP= bash order/farm.sh      KEEP=1 also brings the solids it judged, dense/out/*.npz, to ~/lane/farm/done
[ -n "$ONLY" ] && [ -z "$CLEAN" ] && DRAFT=1
set -e; cd "$(dirname "$0")/.."; D=$PWD; . ~/shop/env.sh; FARM=$HOME/shop/bin/farm; N=prover-$(date -u +%d%H%M%S); W=${STAGE:-$HOME/render/prover_stage}; T=$W/$N; C=$(git log -1 --format=%h); Y=; mkdir -p $T
if [ -z "$DRAFT" ]; then
  (cd ..; git archive HEAD -- dense page/tests page/pack make.py names.py machine.json parts-dense.csv parts.csv | tar -x -C $T); BUILD=1
else
  fp(){ python -c "import sys; sys.path[:0]=['$D/order','$D','$D/../page/tests']; import prove; print(prove.prints_of('$D')['solids'])"; }
  mkdir -p $T/dense/out $T/dense/order $T/page/tests
  for i in 1 2 3 4 5 6 7 8 9 10; do a=$(fp); cp out/*.npz $T/dense/out/; b=$(fp); [ "$a" = "$b" ] && [ "$a" != changing ] && break; a=; sleep 20; done
  [ -n "$a" ] || { echo "dense/out is being rebuilt all the time: nothing sent"; exit 2; }
  cp *.py joints.json finish.json $T/dense/; cp order/*.py order/*.json $T/dense/order/; cp ../page/tests/fingerprint.py $T/page/tests/
  Y=$(git status --porcelain --untracked-files=no -- '*.py' '*.json' order ':!order/proof*.json' ':!order/PROOF.md' | cut -c4- | tr '\n' ' ')
fi
rm -f $T/dense/order/proof*.json $T/dense/order/PROOF.md
cat > $T/run.sh <<R
cd \$(dirname \$0); export HOME=\$PWD/.home SLOT_HELD=1 OMP_NUM_THREADS=1 PROVE_COMMIT=$C PROVE_DIRTY="$Y" FIT_JOBS=\$FARM_CPUS; mkdir -p \$HOME/slots \$HOME/render/fit; date -u; L=\$PWD/dense/order
trap "rm -rf \$PWD/.home \$PWD/dense/raw$([ -n "$KEEP" ] || echo " \$PWD/dense/out")" EXIT          # the farm's disk is shared: whatever way it ends, only results stay
if [ -n "$BUILD" ]; then python -u make.py --jobs 16 > \$L/make.log 2>&1; b=\$?; echo "make: exit \$b"; grep -E 'pass|changed:|REST|FAILED|failed|STOPPED|fit-up' \$L/make.log | cut -c1-300; [ \$b = 0 ] || { echo "the solids were not built, or did not come to rest: nothing is proved"; exit 3; }; [ \$(ls dense/out/*.npz | wc -l) -ge 16 ] || { echo "solids missing"; exit 3; }; fi
cd dense; if [ -n "$ONLY" ]; then python -u order/prove.py --only "$ONLY" --solids all --all > order/run.log 2>&1; echo "prove: exit \$?"; head -400 order/run.log | cut -c1-400; [ -s order/run.log ] && grep -q "PART ONLY" order/run.log; exit; fi
python order/selftest.py 400 > order/selftest.log 2>&1; tail -1 order/selftest.log
python -u order/prove.py --solids ${SOLIDS:-all} --all > order/run.log 2>&1; echo "prove: exit \$?"; grep -v '^  forward' order/run.log | head -14 | cut -c1-300; tail -3 order/run.log | cut -c1-300
python -u order/prove.py --solids 0 --no-share --h .005 > order/fine.log 2>&1; echo "stricter look: exit \$?"; grep -v '^  forward' order/fine.log | head -9 | cut -c1-300; date -u; [ -s order/proof.json ] && [ -s order/proof_fine.json ] && [ -s order/selftest.log ] || { echo "a result is missing"; exit 4; }
R
cd $W; $FARM run $N --cpus ${CPUS:-32} --hours ${HOURS:-3} --send $N --get "$N/dense/order/proof*.json" "$N/dense/order/PROOF.md" "$N/dense/order/*.log" ${KEEP:+"$N/dense/out/*.npz"} -- bash $N/run.sh; echo "commit $C${Y:+, changed: $Y}"
[ -n "$NOWAIT" ] && exit 0; if [ -n "$ONLY" ]; then $FARM wait $N > /dev/null || true; cat $HOME/lane/farm/done/$N/log.txt; rm -rf $T; exit $(cat $HOME/lane/farm/done/$N/exit 2>/dev/null || echo 1); fi
$FARM wait $N || true; [ "$(cat $HOME/lane/farm/done/$N/exit)" = 0 ] || { echo "the job did not end well: farm log $N"; exit 1; }; R=$HOME/lane/farm/done/$N; P=$(find $R -name proof.json | head -1); [ -n "$P" ] || { echo "no proof came back: farm log $N"; exit 1; }
cp $(dirname $P)/proof*.json $(dirname $P)/PROOF.md $D/order/; rm -rf $T; echo "back in order/: proof.json, proof_fine.json, PROOF.md; logs in $(dirname $P)"
# yes only if every planted case of the self-test passed on the same machine, and the proof itself and the stricter look both say yes on the same solids
tail -1 $(dirname $P)/selftest.log; sed -n 1,3p $D/order/PROOF.md
python - $(dirname $P)/selftest.log $D/order/proof.json $D/order/proof_fine.json <<'E'
import sys, re, json
t = re.fullmatch(r'(\d+) of (\d+) pass', open(sys.argv[1]).read().strip().split('\n')[-1]); s = bool(t and t[1] == t[2]); p, f = (json.load(open(q)) for q in sys.argv[2:4]); no = [w for w, k in (('the self-test failed', s), ('the proof says no', p['verdict']['ok']), ('the stricter look says no', f['verdict']['ok']), ('the two were made on different solids or orders', p['hash'] == f['hash'])) if not k]
print('NOT PROVEN: ' + '; '.join(no) if no else f"PROVEN, but for {p['verdict']['open']} bodies that the test cannot judge"); sys.exit(bool(no))
E
