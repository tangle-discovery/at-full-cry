#!/bin/bash
# The whole suite on the farm, on a graphics card.   page/tests/farm_suite.sh send PAGE.html JOBNAME [test names]     then: farm wait JOBNAME
if [ "$1" = send ]; then R=$(git -C $(dirname $0) rev-parse --show-toplevel); P=$2; N=$3; shift 3; S=~/render/page/stage/$N; rm -rf $S; mkdir -p $S/dense; cd $R
  tar -h --exclude=__pycache__ -cf - page/src page/tests page/pack page/*.mjs page/package*.json page/assets/notes.json page/assets/page.json page/node_modules physics machine.json knowledge.json $(ls dense/*.py dense/*.json dense/*.mjs) flow/page/beats_1d.json making/faults-found.md dense/LIMITS.md validation/truth | tar -xf - -C $S; cp $P $S/page/trial.html
  cd $S/..; exec ${FARM:-$HOME/shop/bin/farm} run $N $([ "${GPUS:-1}" = 0 ] || echo --gpus ${GPUS:-1}) --cpus ${CPUS:-16} --send $N --get "$N/shots/*" -- env SOFT=$([ "${GPUS:-1}" = 0 ] && echo 1) LOOK=$LOOK bash $N/page/tests/farm_suite.sh $N "$@"; fi   # a folder for each job: two jobs in one folder overwrote each other's page on 24 Dec
S=$1; shift; T=$PWD/tools; export SLOT_HELD=1 PAGE=$PWD/$S/page/trial.html SHOTS=$PWD/$S/shots JOBS=${JOBS:-6} CHROME_ARGS="--no-sandbox --headless=new --ignore-gpu-blocklist --use-gl=angle --use-angle=gl-egl"
[ -z "$SOFT" ] || unset CHROME_ARGS   # GPUS=0 CPUS=8: drawn in software, where no card is free
[ -z "$LOOK" ] || bash $S/page/tests/farm_do.sh $S/page/tests/look.py   # LOOK=1: pictures of the scenes first
exec bash $S/page/tests/farm_do.sh $S/page/tests/run.py "$@"
