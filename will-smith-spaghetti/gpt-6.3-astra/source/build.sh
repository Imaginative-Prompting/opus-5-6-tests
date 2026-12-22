#!/bin/sh
set -e
clang++ -isysroot /Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk -mmacosx-version-min=26 -O3 -ffast-math -std=c++17 -fPIC -shared cucina.cpp -o cucina.dylib
