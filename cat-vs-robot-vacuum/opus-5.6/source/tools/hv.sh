#!/bin/zsh
# hv.sh SPP kind:view,view kind:view ... : house views, one ticket
cd ${0:a:h}/..; spp=$1; shift; c="cd ."; 
for a in "$@"; do k=${a%%:*}; v=${a##*:}; kit/render --est 2 -- -P src/lookdev_house.py -- $k $v $spp > logs/hv_$k.log 2>&1; grep -hE "VIEW|Error|error|line " logs/hv_$k.log; done
python3 - "$@" <<'PY'
import sys
from PIL import Image
v=[f'{a.split(":")[0]}_{x}' for a in sys.argv[1:] for x in a.split(':')[1].split(',')]; c=2 if len(v)>1 else 1; r=(len(v)+c-1)//c; w,h=(960,540) if c>1 else (1280,720); o=Image.new('RGB',(c*w,r*h))
for i,x in enumerate(v): o.paste(Image.open(f'test/hs_{x}.png').convert('RGB').resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h))
o.save('test/hv_grid.png')
PY
