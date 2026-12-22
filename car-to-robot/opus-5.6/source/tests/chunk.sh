#!/bin/zsh
# one resumable chunk from an existing snapshot (requeues itself if the memory gate is closed or the job is stopped):
#   tests/chunk.sh version f0 f1 w h spp outdir [opts]
v=$1; s=$2; e=$3; w=$4; h=$5; spp=$6; o=$7; shift 7; root=$PWD; mkdir -p work/$o; log=$root/work/$o-$s.log; cd snap/$v
left() { python3 -c "import os; print(sum(not os.path.exists(f'$root/work/$o/f_{f:04d}.exr') for f in range($s,$e+1)))"; }
for try in $(seq 1 40); do (( try > 1 )) && sleep 15
  [[ $(left) == 0 ]] && break
  kit/render --est ${EST:-12} --label $o-$s -- -P src/film_bl.py -- $s $e 1 $root/work/$o $w $h $spp skip=1 "$@" > $log 2>&1
  grep -hE "PRINT.*frames in|PRINT gate|Error|Traceback" $log | tail -3
done; echo "$o $s-$e missing: $(left)"
