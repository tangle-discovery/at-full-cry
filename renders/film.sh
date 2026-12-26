#!/bin/bash
# a film: draws it on the cards, or joins what came back.
#   renders/film.sh send NAME SHOT LAST_PICTURE HOURS [--w 1920 --spp 64 ...]     CARDS=1 STREAMS=1 (3 fill a card, 4 no longer fit its memory; more cards only when the lead gives them): jobs, and Blenders side by side in each; FIRST=n: begin at picture n
#   renders/film.sh join NAME OUT.mp4 [FPS]                                       finishes every picture; says which are missing and then makes no film
cd "$(dirname "$0")/.." || exit 1; source renders/stage.sh; . ~/shop/env.sh; DO=$1; N=$2; B='blender -b --factory-startup --python-exit-code 1 -P renders/shot.py --'
# LAYERS=1: steam by itself at half size (W2, SPP2), then the engine without it, laid together (film.py)
one() { local z=$(((LAST - A + T) / T)) f l; f=$((A + ($1 - A) * z)); l=$((f + z - 1)); [ $l -gt $LAST ] && l=$LAST; local q="--frames $f,$l,1 --out renders/out/$N";      # each Blender takes a stretch of the film, not every nth picture: a stretch needs fewer of the stones
  if [ -n "$LAYERS" ]; then echo "$B $SHOT $ARGS --w ${W2:-960} --spp ${SPP2:-32} --layer steam $q && $B $SHOT $ARGS --layer engine $q"; else echo "$B $SHOT $ARGS $q"; fi; }
 C=${CARDS:-1}; S=${STREAMS:-1}; A=${FIRST:-0}
if [ "$DO" = send ]; then
  SHOT=$3; LAST=$4; H=$5; shift 5; ARGS=$*; T=$((C * S)); echo "$A $LAST" > "renders/tmp/film-$N.last"
  for c in $(seq 0 $((C - 1))); do
    RUN="P=;"; for s in $(seq 0 $((S - 1))); do k=$((A + c * S + s)); RUN="$RUN (sleep $((s * 45)); $(one "$k")) & P=\"\$P \$!\";"; done
    J=pictures-$N-$c; stage "$J" || exit 1
    (cd "$STAGE" && farm run "$J" --gpus 1 --cpus $((S * 8)) --hours "$H" --send "$J" --get "$J/renders/out/$N/**" -- "$ENTER $([ "$SHOT" = valves ] && echo "(cd dense; python cutset.py) &&") { $RUN R=0; for p in \$P; do wait \$p || R=1; done; (exit \$R); }; $LEAVE"); rm -rf "${STAGE:?}/$J"
  done
elif [ "$DO" = join ]; then
  W=renders/tmp/film-$N; mkdir -p "$W"; read -r A LAST < "renders/tmp/film-$N.last"; miss=0
  for i in $(seq "$A" "$LAST"); do f=$(printf %05d "$i"); p=$(ls ~/lane/farm/done/pictures-"$N"-*/pictures-"$N"-*/renders/out/"$N"/"$f".png 2>/dev/null | head -1); [ -z "$p" ] && { miss=$((miss + 1)); echo "missing $f"; continue; }; [ -f "$W/$f.png" ] || echo "$p $W/$f.png"; done > "$W/list"
  grep missing "$W/list" | head -5; [ "$miss" -gt 0 ] && { echo "$miss pictures missing: no film"; exit 1; }
  DT=$(python renders/says.py "$(ls ~/lane/farm/done/pictures-"$N"-*/pictures-"$N"-*/renders/out/"$N"/film-*.json | head -1)" "$(fc-match -f '%{file}' Inter)" "$W")      # what the film does not prove is written in it
  xargs -P 4 -L 1 python renders/finish.py < "$W/list" && ffmpeg -nostdin -y -loglevel error -framerate "${4:-60}" -start_number "$A" -i "$W/%05d.png" -vf "$DT" -metadata comment="Rendered, not a photograph. Commit $(python -c 'import json,sys; print(json.load(open(sys.argv[1])).get("commit"))' "$(ls ~/lane/farm/done/pictures-"$N"-*/pictures-"$N"-*/renders/out/"$N"/film-*.json | head -1)")" -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -movflags +faststart "$3" && ls -la "$3"
fi
