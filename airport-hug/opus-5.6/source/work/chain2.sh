#!/bin/bash
# after the running driver has ended: one ticket with neighbouring frames (to look for flicker), then the full driver. Never two tickets at once
cd .
until tail -1 work/tmp/film_run3.log | grep -q "stopped by file\|finished"; do sleep 3; done
kit/render --est 4 --label film -- -P src/b_shot.py -- S16 65,66 final -k + S14 65,66 final -k + S09 64,65 final -k + S20 96,97 final -k > work/tmp/ticket_flicker.log 2>&1
rm -f work/STOP_RUN
exec python3 src/film.py --sec 8
