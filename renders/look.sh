#!/bin/bash
# finishes what a farm job brought back, into renders/tmp:   renders/look.sh JOB
cd "$(dirname "$0")" || exit 1; . ~/shop/env.sh; for f in ~/lane/farm/done/pictures-$1/pictures-$1/renders/out/$1/*.png; do python finish.py "$f" "tmp/$1-$(basename "$f" .png).jpg" 2>/dev/null; done; ls tmp/$1-*
