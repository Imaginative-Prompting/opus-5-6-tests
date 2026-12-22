import draw as d
from faces import *
d.init()
B(0,0,1920,1080,L(0,0,1200,1080,'3e707a','ffd980'))
for i,kw in enumerate([{},dict(joy=.85,part=.43,ache=1,wet=1,gy=-4),dict(op=0,ache=.9,joy=.8,wet=1,cry=.53,sq=.7)]):
    with G(330+620*i,565,1.45,0,1.45):father(**kw)
d.save()
