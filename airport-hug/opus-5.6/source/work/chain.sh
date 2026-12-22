#!/bin/bash
# waits for the small driver to end, then starts the full one (only one ticket is ever in the queue)
cd .
until grep -q "stopped by file\|finished" work/tmp/film_run.log; do sleep 4; done
rm -f work/STOP_RUN
exec python3 src/film.py --sec 9
