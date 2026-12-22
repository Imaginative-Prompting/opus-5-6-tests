#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p out tests
sh build.sh
python3 score.py
python3 master.py
sh finish.sh
