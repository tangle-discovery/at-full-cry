# read by send.sh and film.sh: stage NAME lays what a picture needs, as hard links, into $STAGE/NAME; ENTER is how the job begins on the farm
STAGE=$HOME/render/pic_stage
stage() {
  local d=$STAGE/$1 f c w; rm -rf "${STAGE:?}/$1"; mkdir -p "$d"/{dense/out,dense/order,page/tests,renders} "$STAGE" || return 1
  if [ -n "$FINAL" ]; then      # a final: every script and table from the named commit itself, whatever lies in the folders now. The solids are those of OUT, else dense/out: whoever names the commit names them
    c=$(git rev-parse --verify "$FINAL^{commit}") && [ "$c" = "$FINAL" ] || { echo "FINAL must be the full hash of a commit" >&2; return 1; }
    git archive "$FINAL" -- $(git ls-tree --name-only "$FINAL" dense/ renders/ | grep -E '^dense/[^/]+\.(py|json)$|^renders/([^/]+\.py|motion\.json|valves\.json)$') dense/notes machine.json page/tests/fingerprint.py | tar -xf - -C "$d" || return 1; git cat-file -e "$FINAL:dense/order/proof.json" 2>/dev/null && git show "$FINAL:dense/order/proof.json" > "$d/dense/order/proof.json"; echo "$c" > "$d/renders/commit.txt"
  else
    c=$(git rev-parse HEAD) || return 1; w=$(git status --porcelain -- dense physics page/tests/fingerprint.py renders/*.py renders/*.sh renders/*.mjs renders/motion.json renders/valves.json) || return 1
    cp machine.json "$d/"; cp dense/*.py dense/*.json "$d/dense/"; cp -r dense/notes "$d/dense/"; cp page/tests/fingerprint.py "$d/page/tests/"; [ -f dense/order/proof.json ] && cp dense/order/proof.json "$d/dense/order/"; cp renders/*.py renders/motion.json renders/valves.json "$d/renders/" 2>/dev/null
    echo "$c${w:+ with uncommitted changes}${OUT:+, solids of a trial}" > "$d/renders/commit.txt"
  fi
  cp renders/seen-*.json "$d/renders/" 2>/dev/null
  for f in "${OUT:-dense/out}"/*.npz; do case $f in *.tmp.*) ;; *) cp -l "$f" "$d/dense/out/" 2>/dev/null || cp "$f" "$d/dense/out/" || return 1;; esac; done
  [ -n "$MORE" ] && { rm -rf "$STAGE/found"; cp -rl renders/found "$STAGE/found"; }
  # skies and textures lie once for all jobs beside the job folders; fitcheck.py wants a folder for its cache
  # what the job took along or made for itself goes when it ends; only renders/out stays to be fetched
  LEAVE='E=$?; case $PWD in */'$1') rm -rf dense renders/tmp renders/found;; esac; exit $E'
  ENTER="mkdir -p ~/render && cd $1 || exit 1; F=; for f in ../found ../renders/found; do [ -f \$f/overcast_soil_puresky_4k.exr ] && F=\$f; done; if [ -n \"\$F\" ]; then ln -sfn ../\$F renders/found; else python renders/found.py; fi;"
}
