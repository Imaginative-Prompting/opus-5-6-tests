#!/bin/zsh
# one sculpt iteration: build, then preview the asked views side by side (each view its own process)
cd .; python3 src/head.py ${1:-1.0} || exit 1
for v in $(echo ${2:-a c d e} ); do python3 src/look.py work/head_raw.npz $v & done; wait
