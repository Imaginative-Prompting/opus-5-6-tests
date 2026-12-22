#!/bin/zsh
# stills split over parallel jobs: tests/par.sh label w h spp "f,f" "f,f" ... [-- opts]
l=$1; w=$2; h=$3; spp=$4; shift 4; sets=(); while [[ $# -gt 0 && $1 != -- ]]; do sets+=("$1"); shift; done; [[ $1 == -- ]] && shift
mkdir -p work/$l; i=0
for s in $sets; do i=$((i+1)); tests/run.sh $l-$i -P src/film_bl.py -- $s 0 1 work/$l $w $h $spp fmt=jpg "$@" & done; wait; ls work/$l | tr '\n' ' '
