#!/bin/zsh
# push the current effects + render code into an existing snapshot, file by file and atomically (safe while a chunk is running)
v=$1; for f in work/fx/vol_*.npz; do n=${f:t}; cp -c $f snap/$v/work/fx/.$n && mv -f snap/$v/work/fx/.$n snap/$v/work/fx/$n; done
cp -c work/fx.npz snap/$v/work/.fx.npz && mv -f snap/$v/work/.fx.npz snap/$v/work/fx.npz
for f in src/*.py; do cp $f snap/$v/src/.${f:t} && mv -f snap/$v/src/.${f:t} snap/$v/src/${f:t}; done; echo synced $v
