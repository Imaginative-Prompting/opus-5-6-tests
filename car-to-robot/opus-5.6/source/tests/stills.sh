#!/bin/zsh
# stills of the film: tests/stills.sh label frames(comma, at least 2) w h spp [opts]
l=$1; fr=$2; w=$3; h=$4; spp=$5; shift 5
mkdir -p work/$l; tests/run.sh $l -P src/film_bl.py -- $fr 0 1 work/$l $w $h $spp fmt=jpg "$@"
