import sys; sys.path.insert(0,'src'); import numpy as np
from catmotion import *; import prev
which=sys.argv[1]
if which=='walk':
    k=Take(3.0); k.headlock=.9; k.keys(npitch=-9,hpitch=-3,tup=70,tcurl=-38,lidu=.85,lidl=.8); v=55.0; f=v/44.0; Ph=k.t*f; walk_body(k,Ph,np.ones(k.n)); k.trunk(); S=v*k.t+30
    k.follow(Path([(0,0),(400,0)]),S); apply_small(k); k.gait(0,3.0,'walk',f); prev.sheet(k,np.arange(24)/24*1.0/f*1.0+1.0,prev.side(),'test/g_walk.png')
if which=='gallop':
    k=Take(2.0); k.keys(tup=0,lidu=.9,pupil=.8); f=3.0; v=390.0; Ph=k.t*f; gallop_body(k,Ph,np.ones(k.n)); k.trunk(); k.follow(Path([(0,0),(900,0)]),v*k.t+30); apply_small(k); k.gait(0,2.0,'gallop',f); prev.sheet(k,1.0+np.arange(24)/24/f*1.0+0.0,prev.side(170),'test/g_gallop.png')
if which=='trot':
    k=Take(2.0); k.headlock=.8; k.keys(npitch=-8,hpitch=-3,tup=25,tcurl=-20); f=2.3; v=165.0; Ph=k.t*f; walk_body(k,Ph,np.ones(k.n),z=19.0,amt=.6); k.trunk(); k.follow(Path([(0,0),(900,0)]),v*k.t+30); apply_small(k); k.gait(0,2.0,'trot',f); prev.sheet(k,1.0+np.arange(24)/24/f,prev.side(),'test/g_trot.png')
