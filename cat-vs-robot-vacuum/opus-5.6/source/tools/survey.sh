#!/bin/zsh
# survey.sh job ... : like testticket.sh, but the frames go straight into render/final (one look at each shot, early)
cd ${0:a:h}/..
until tail -1 logs/drive.log | grep -q "waiting on held"; do sleep 3; done
BUDGET=420 kit/render --est 5 --label survey -- -P src/bl_shot.py -- final 1.0 48 "$@" >> logs/survey.log 2>&1
echo "tests done $? $(date +%H:%M:%S)" >> logs/survey.log
[ -e data/holdkeep ] || : > data/hold.txt
