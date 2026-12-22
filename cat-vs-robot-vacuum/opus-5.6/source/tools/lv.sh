#!/bin/zsh
# lv.sh SPP view... : robot look-dev views, one ticket
cd ${0:a:h}/..; spp=$1; shift; a=("$@")
kit/render --est 2 -- -P src/lookdev_vac.py -- ${(j:,:)a} $spp > logs/lv.log 2>&1; grep -hE "VIEW|Error|error|line " logs/lv.log
python3 - "$@" <<'PY'
import sys
from PIL import Image
v=sys.argv[1:]; c=2 if len(v)>1 else 1; r=(len(v)+c-1)//c; w,h=(960,540) if c>1 else (1280,720); o=Image.new('RGB',(c*w,r*h))
for i,x in enumerate(v): o.paste(Image.open(f'test/ld_{x}.png').convert('RGB').resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h))
o.save('test/lv_grid.png')
PY
