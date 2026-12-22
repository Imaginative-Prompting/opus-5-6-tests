import numpy as np, vacrig as v, catbake, prev
from catmotion import Take
def stand(jaw,eye=1): 
    b=v.Bot(.5); b.keys(z=.50,pitch=70,lift=1,jaw=jaw,eye=eye,red=1,led=0,seam=1,lens=1); b.ext(v.LEG,[(0,1)]); b.ext(v.ARM,[(0,1)]); [b.foot(l,0,b.neutral(l,0,1.05)) for l in v.LEG]
    for a,s in (('L',1),('R',-1)): b.hand(a,0,(.12,.30*s,-.30),curl=25)
    return b.solve([0])[0]
p=v.Bot(.5); p.keys(led=1,lens=0,eye=0,red=0,seam=0); F=[p.solve([0])[0],stand(1),stand(.45)]; v.save(F,'data/lookdev/vac.npz',1)
b=catbake.CatBake(); T=Take(.5); T.keys(z=23,arch=88,tup=112,tcurl=-66,npitch=10,hpitch=6,jaw=26,eflatL=.9,eflatR=.9,puff=1,puffb=1,snarl=1,lidu=.95,lidl=.8,pupil=.9,claw=1,wh=-12); T.c['yaw'][:]=180; T.c['x'][:]=112; T.trunk(); T.stand(0,.5); f=T.solve([0])[0]; b.bake([f,f,f],'data/lookdev/vcat',1)
