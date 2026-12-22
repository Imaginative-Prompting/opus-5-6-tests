#!/bin/zsh
# the whole delivery, unattended and resumable:  tests/deliver.sh version w h spp frames_per_chunk [opts]
#   frozen snapshot -> render missing frames (2 scenes in memory at most) -> finish -> encode -> out/film.mp4
v=$1; w=$2; h=$3; spp=$4; sz=$5; shift 5; root=$PWD; NF=518; tests/snap.sh $v; mkdir -p work/$v
miss() { python3 -c "import os; print(sum(not os.path.exists(f'work/$v/f_{f:04d}.exr') for f in range($1,min($NF,$2+1))))"; }
for s in ${=ORDER:-$(seq 0 $sz $((NF-1)))}; do e=$((s+sz-1)); (( e >= NF )) && e=$((NF-1)); [[ $(miss $s $e) == 0 ]] && continue
  while (( ${(%):-%j} >= ${TICKETS:-3} )); do sleep 4; done
  tests/chunk.sh $v $s $e $w $h $spp $v "$@" & sleep 2; done; wait
m=$(miss 0 $((NF-1))); [[ $m == 0 ]] || { echo "INCOMPLETE: $m frames missing"; exit 1; }
tests/finish.sh $v
