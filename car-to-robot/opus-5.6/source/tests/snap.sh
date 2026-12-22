#!/bin/zsh
# freeze everything a render needs, so later edits can't leak into a running job:  tests/snap.sh version
v=$1; [[ -d snap/$v ]] && { echo "snapshot $v exists"; exit 0; }
t=snap/.$v; rm -rf $t; mkdir -p $t/work/fx; cp -cR src $t/src; rm -rf $t/src/__pycache__
for f in car fit mech wheels chunks env anim robot assets; do for e in npz json; do [[ -f work/$f.$e ]] && cp -cp work/$f.$e $t/work/; done; done
cp -cp work/assets.blend work/cam.npz work/fx.npz work/fx_road.npz work/sky.exr $t/work/; for f in work/fx/vol_*.npz; do cp -c $f $t/work/fx/; done; mv $t snap/$v; echo "snapshot $v: $(ls snap/$v/work/fx | wc -l) volumes"
