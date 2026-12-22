#!/bin/zsh
set -e
cd "$(dirname "$0")"
mkdir -p out frames test
clang++ -O3 -ffast-math -dynamiclib -isysroot /Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk finish.cpp -o finish.dylib
python3 music.py
python3 render.py 0 35 frames 1920 1.5
zsh encode.sh 17 fast
