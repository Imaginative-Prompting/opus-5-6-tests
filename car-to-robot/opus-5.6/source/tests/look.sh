#!/bin/zsh
# look-dev stills as EXR, composited:  tests/look.sh label w h spp "f,f,f" [opts]     -> work/<label>/f_####.exr + work/<label>p/*.png
l=$1; w=$2; h=$3; spp=$4; fr=$5; shift 5; mkdir -p work/$l
kit/render --est 5 --label $l -- -P src/film_bl.py -- $fr 0 1 work/$l $w $h $spp "$@" > work/$l.log 2>&1
grep -E "^PRINT|Error|Traceback" work/$l.log | head; PYTHONPATH=src work/venv/bin/python src/comp.py work/$l work/${l}p 0 600
