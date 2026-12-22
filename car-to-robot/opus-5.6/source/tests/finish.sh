#!/bin/zsh
# lens, grade and grain on every frame (tests/roll.py: only what is missing or outdated), then picture + sound -> out/film.mp4 :  tests/finish.sh version
v=$1; o=work/${v}png; NF=518; mkdir -p $o
todo() { python3 -c "import os; print(sum(not os.path.exists(f'$o/f_{f:04d}.png') for f in range($NF)))"; }
while true; do PYTHONPATH=src work/venv/bin/python tests/roll.py work/$v $o ${PROCS:-5}; [[ $(todo) == 0 && ! -f $o/roll.pid ]] && break; sleep 5; done
echo "finished frames: $(ls $o | grep -c '^f_.*png')"; tests/encode.sh $o 13
