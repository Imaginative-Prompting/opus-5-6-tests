#!/bin/zsh
# all smoke volumes, four parts side by side
for r in "0 150" "151 240" "241 370" "371 517"; do set -- ${=r}; NUMBA_NUM_THREADS=3 nice -n 8 work/venv/bin/python src/fxsim.py vol $1 $2 > work/vol$1.log 2>&1 & done; wait; tail -qn1 work/vol0.log work/vol151.log work/vol241.log work/vol371.log
