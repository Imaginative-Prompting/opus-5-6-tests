"""rest heads in exact profile and three-quarter, blue behind: holes show at once"""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, view as Vw, earfix
o=[]
for w in ('NORA','PAPA'):
    s=dict(np.load(f'work/static_{w}.npz')); n=len(s['rest']); V=s['rest']*100; c=np.array([0,-7.5,-2.2])
    ex=[dict(V=s['nose_v']*100,F=s['nose_q'],color=(.8,.62,.52) if '-c' not in sys.argv else (.3,.8,.4))] if 'nose_v' in s and '-b' not in sys.argv and not s.get('nose_in',0) else []
    for e in ((40,-7.5,-2.2),(38,-1.5,-2.2),(26,-30,-2.2),(0,-42,-6)): o.append(Vw.render([dict(V=V,F=s['Q'],color=(.8,.62,.52),spec=.1)]+ex,np.array(e,float),c,fov=14,W=560,H=560,ss=1,bg=(.2,.35,.9)))
Vw.sheet(o,4).save('work/t_prof.png')
