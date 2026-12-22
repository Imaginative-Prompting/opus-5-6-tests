#!/bin/zsh
# testticket.sh job ... : waits until the render driver is idle (all shots held), runs one short test ticket at full size into render/tst, then lets the driver go on
cd ${0:a:h}/..
until tail -1 logs/drive.log | grep -q "waiting on held"; do sleep 3; done
BUDGET=420 kit/render --est 5 --label tests -- -P src/bl_shot.py -- tst 1.0 48 "$@" > logs/tst.log 2>&1
echo "tests done $? $(date +%H:%M:%S)" >> logs/tst.log
[ -e data/holdkeep ] || : > data/hold.txt
