#!/bin/zsh
# rebuild the whole cat asset: skin -> fur surface -> baker's side files
cd ${0:a:h}/.. && python3 src/catmodel.py && python3 src/catfur.py && python3 src/lidfur.py && python3 src/catbake.py
