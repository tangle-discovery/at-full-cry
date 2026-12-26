#!/bin/bash
# A commit (REV=..., else the last), built whole and packed on the farm in a folder of its own.   From the repository: page/tests/farm_set.sh send JOB     (then: farm wait JOB)
# PROOF=proof.json sends the prover's verdicts along; the packer takes them only if they were given on the very solids, order and joints it finds.
if [ "$1" = send ]; then R=$(git rev-parse --show-toplevel); ST=~/render/page/stage; V=$(git -C $R rev-parse ${REV:-HEAD}); rm -rf $ST/pageset; mkdir -p $ST/pageset; git -C $R archive $V cad dense physics page making machine.json knowledge.json parts-dense.csv make.py renders/hero.png validation/truth README.md | tar -x -C $ST/pageset; git -C $R log -1 --format=%h $V > $ST/pageset/COMMIT; echo $V > $ST/pageset/COMMIT.full; [ -z "$PROOF" ] || cp "$PROOF" $ST/pageset/dense/order/proof.json
  cd $ST; exec ${FARM:-$HOME/shop/bin/farm} run ${2:-page-set} --cpus 24 --hours 2 --send pageset --get 'pageset/packed/*' pageset/parts-dense.csv pageset/dense/order.json pageset/dense/pose.json 'pageset/*.log' -- bash pageset/page/tests/farm_set.sh; fi
set -e -o pipefail; export SLOT_HELD=1; . ~/shop/env.sh
# a farm machine without node gets one in this crew's own folder (./tools), as the browser does
command -v node >/dev/null || { [ -x tools/node/bin/node ] || $(command -v micromamba || ls ~/shop/bin/micromamba) create -y -q -r $PWD/tools/mamba -p $PWD/tools/node -c conda-forge nodejs=22; export PATH=$PATH:$PWD/tools/node/bin; }
cd pageset; node --version; python make.py --jobs 16 2>&1 | tee make.log | tail -30; ( cd dense; python order/join.py 2>&1 | tail -12 || echo "the order is not whole: a pack for trying only, page/build.mjs will refuse it" ) | tee join.log
cd page; [ -d node_modules ] || npm ci --silent; mkdir -p ../packed; ROOT=$PWD/.. OUT=$PWD/../packed node pack.mjs 2>&1 | grep -v -i "warn\|repars\|elimin\|trace" | tee ../pack.log
