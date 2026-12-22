"""look_sim.py part t1,t2,... cam [W H] : raster preview of simulated cloth with heads and hands. part: papa|nora|hug"""
import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, perf as PF, view as Vw, cast, rig as K, handplay as HP, sim_common as SC
part=sys.argv[1]; ts=[float(x) for x in sys.argv[2].split(',')]; cam=sys.argv[3]; W,H=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (620,560); ims=[]; S=SC.Sim(part)
for t in ts:
    O,RP=S.preview(t); cy=np.mean([RP[w][1][0][1] for w in RP]); n=RP.get('NORA',RP.get('PAPA'))[1][0]; p=RP.get('PAPA',RP.get('NORA'))[1][0]
    e,c,f=dict(side=((560,cy,125),(0,cy,88),24),nora=((330,n[1]-110,115),(0,n[1],88),32),noraf=((60,n[1]-330,125),(0,n[1],92),32),papa=((300,p[1]+170,130),(0,p[1],92),30),papaf=((-60,p[1]+330,130),(0,p[1],92),30),close=((250,40,150),(0,-2,122),24),back=((-60,-270,160),(0,0,118),24),far=((-300,-30,140),(0,-2,112),28),norab=((70,300,150),(0,0,115),26),shoulder=((60,-110,172),(6,6,146),24),wide=((420,-160,150),(0,-2,88),25))[cam]
    ims.append(Vw.render(O,e,c,f,W,H,ss=2))
Vw.sheet(ims,min(3,len(ims)),[f't={t}' for t in ts]).save(f'work/sim_{part}_{cam}.png')
