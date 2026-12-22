#!/bin/zsh
# pvall.sh [shots]: every frame of every shot as a small CPU preview (data/prevframes/<shot>/f####.jpg), six shots at a time
cd ${0:a:h}/..; export NUMBA_NUM_THREADS=3 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
L=("$@"); [ $# -eq 0 ] && L=($(python3 -c "import sys; sys.path.insert(0,'src'); import edit; print(edit.ORDER and ' '.join(edit.ORDER))"))
print -l "${L[@]}" | xargs -P 6 -I{} sh -c 'python3 tools/pvf.py {} > logs/pvf_{}.log 2>&1 || echo FAILED {}'
