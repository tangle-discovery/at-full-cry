#!/bin/bash
# A clean copy of the last commit, built apart from everybody's half-done work, then packed.
#   . ~/shop/env.sh; page/tests/set.sh FOLDER OUT     FOLDER becomes a git worktree at the last commit; the pack goes to OUT
# It waits by itself: a `geo` place for the build and the fit-up only, a `page` place for packing. Do not put it inside slot.py. ONLY=pack leaves the build out.
set -e; R=$(cd "$(dirname "$0")/../.." && pwd); S=$1; O=$2; mkdir -p "$O"; slot(){ python "$R/dense/slot.py" "$@"; }
if [ "$ONLY" != pack ]; then
  [ -e "$S/.git" ] || git -C "$R" worktree add -q --detach "$S" HEAD
  # the newest commit is taken when the place is free, not when the waiting begins
  slot geo bash -c 'git -C "$1" checkout -q -- . && git -C "$1" checkout -q --detach "$(git -C "$0" rev-parse HEAD)" && git -C "$1" log --oneline -1 && cd "$1" && python make.py --jobs 4' "$R" "$S"
  ( cd "$S/dense"; python order/join.py || echo 'the order is not whole yet' )
fi
cd "$R/page"; ROOT=$S OUT=$O slot page node pack.mjs
