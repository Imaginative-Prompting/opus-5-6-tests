#!/bin/zsh
# exp.sh shot shot ... : export shots for Blender, eight at a time; prints problems only
cd ${0:a:h}/..; export NUMBA_NUM_THREADS=3
print -l "$@" | xargs -P 8 -I{} sh -c 'python3 tools/sh.py export {} > logs/ex_{}.log 2>&1 || echo "FAILED {}"'
python3 tools/clean.py "$@"
for s in "$@"; do grep -HE "Error" logs/ex_$s.log; done; echo exported $#
