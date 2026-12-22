#!/bin/zsh
# r.sh "shot:frames shot:frames" [ENV=...]: render through the shared queue, short tickets
export JOBS=$1; shift 1; for kv in "$@"; do export "$kv"; done
kit/render --est ${EST:-3} --label ${LABEL:-film} -- -P src/film.py 2>&1 | grep -v "queued #" | grep -v "NOTE for" | grep -E "Error|error|!!|^frame|built|Traceback|File|line [0-9]|started|released|nothing"
