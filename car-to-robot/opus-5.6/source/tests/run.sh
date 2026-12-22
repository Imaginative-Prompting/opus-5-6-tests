#!/bin/zsh
# quiet wrapper: tests/run.sh label script args...
l=$1; shift
kit/render --est 2 --label $l -- "$@" > work/$l.log 2>&1; r=$?
grep -E "Error|Traceback|File \"|EMPTY|^PRINT" work/$l.log | grep -v "^\[gpu" | head -20
[[ $r == 0 ]] || { echo "exit $r"; tail -5 work/$l.log; }
