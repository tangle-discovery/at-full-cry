#!/bin/bash
# sends shots to the farm:   [PRE='command;'] [MORE='files'] renders/send.sh JOB HOURS SHOT[,SHOT] [--w 1920 --spp 128 ...]
# The machine goes along as it stands in dense/out (or OUT=folder). MORE=renders/found the first time (skies and ground textures; they stay on the farm).
# Every job has a folder of its own there, so that no other job changes the files under it.
cd "$(dirname "$0")/.." || exit 1; . ~/shop/env.sh; J=$1; H=$2; shift 2; source renders/stage.sh; stage "pictures-$J" || exit 1
# the cut pictures: the cut solids are made on the farm from the solids that go along, and nothing is drawn without them
case ",$1," in *,cutaway,*|*,cylinder,*|*,valves,*) CUT="mkdir -p renders/out/$J; (cd dense && python cutset.py) > renders/out/$J/cutset.txt 2>&1 || { tail -5 renders/out/$J/cutset.txt; exit 1; };";; *) CUT=;; esac
cd "$STAGE" && farm run "pictures-$J" --gpus 1 --cpus "${CPUS:-8}" --hours "$H" --send "pictures-$J" ${MORE:+found} --get "pictures-$J/renders/out/$J/**" -- "$ENTER $CUT ${PRE:-} blender -b --factory-startup --python-exit-code 1 -P renders/shot.py -- $* --out renders/out/$J; $LEAVE"
R=$?; rm -rf "${STAGE:?}/pictures-$J"; exit $R
