#!/bin/zsh
# full render from a frozen snapshot, in parallel chunks (existing frames are kept):
#   tests/final.sh version w h spp chunks f0 f1 [opts]      frames -> work/<version>/f_####.exr
v=$1; w=$2; h=$3; spp=$4; n=$5; a=$6; b=$7; shift 7; root=$PWD
if [[ ! -d snap/$v ]]; then
  fresh=1; for f in car fit mech wheels chunks env; do [[ work/assets.blend -nt work/$f.npz ]] || fresh=0; done
  [[ $fresh == 1 ]] || tests/run.sh assets -P src/assets_bl.py
  mkdir -p snap/$v/work/fx; cp -cR src snap/$v/src; for f in car fit mech wheels chunks env anim robot assets; do for e in npz json; do [[ -f work/$f.$e ]] && cp -cp work/$f.$e snap/$v/work/; done; done
  cp -cp work/assets.blend work/cam.npz work/fx.npz work/fx_road.npz snap/$v/work/; touch snap/$v/work/assets.blend; for s in work/sky*.exr; do cp -cp $s snap/$v/work/; done; cp -cR work/fx/ snap/$v/work/fx/
fi
mkdir -p work/$v; tot=$((b-a+1)); sz=$(( (tot+n-1)/n )); cd snap/$v
for i in $(seq 0 $((n-1))); do s=$((a+i*sz)); e=$((s+sz-1)); (( e > b )) && e=$b; (( s > b )) && continue
 kit/render --est ${EST:-12} --label $v-$s -- -P src/film_bl.py -- $s $e 1 $root/work/$v $w $h $spp skip=1 "$@" > $root/work/$v-$s.log 2>&1 & done; wait; cd $root
ls work/$v | grep -c "\.exr$"; grep -hE "PRINT.*frames in|Error|Traceback" work/$v-*.log | tail -20
