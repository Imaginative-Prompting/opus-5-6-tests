#!/bin/zsh
# rebuild robot + panels json, render views, make a sheet:  tests/rb.sh cols view...
c=$1; shift
work/venv/bin/python -c "
import sys, json; sys.path.insert(0, 'src')
import panels as p
json.dump(dict(G={k: dict(names=g['names'], bone=g['bone'], M=g['M'].tolist()) for k, g in p.G.items()}, W={k: (b, m.tolist()) for k, (b, m) in p.WHEEL.items()}), open('work/panels.json', 'w'))" || exit 1
tests/run.sh robot -P tests/robot_bl.py -- "$@"
f=(); for v in "$@"; do [[ -f work/rob/$v.png ]] && f+=work/rob/$v.png; done
python3 tests/contact.py work/rob/sheet.png $c $f
