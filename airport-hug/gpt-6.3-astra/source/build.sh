#!/bin/zsh
# Run from the source directory. The current film stays in place until encoding succeeds.
set -eu
mkdir -p out frames
python3 score.py
python3 film.py frames 1920 0:882
./encode.sh frames
