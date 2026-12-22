#!/bin/zsh
# pv.sh "n=6 cols=3" shot shot ... : preview sheets for several shots at once (parallel), stacked into test/_v.png
cd ${0:a:h}/..; o=(${=1}); shift
for s in "$@"; do python3 tools/sh.py sheet $s $o > logs/pv_$s.log 2>&1 & done; wait
for s in "$@"; do grep -hE "Error|error|line [0-9]+, in" logs/pv_$s.log | tail -4; done
python3 - "$@" <<'PY'
import sys,glob
from PIL import Image
f=sorted({p for n in sys.argv[1:] for p in glob.glob(f'prev/{n}*.png')}); ims=[Image.open(p) for p in f]; w=max(i.width for i in ims); o=Image.new('RGB',(w,sum(i.height for i in ims))); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
import os; o.save(os.environ.get('OUT','test/_v.png')); print(o.size,[p[5:-4] for p in f])
PY
