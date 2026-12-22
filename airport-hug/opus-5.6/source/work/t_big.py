import sys; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib')
import numpy as np, glob, tuck as TK, shots as SH, perf as PF, sim_common as SC
S=SC.Sim('nora'); H=SC.Sim('hug')
for n in ('S06','S11','S19'):
    R=[]
    for f in sorted(glob.glob(f'work/bake/{n}/[0-9]*.npz'))[::3]:
        z=np.load(f); t=float(z['t']); sh=np.array(SH.SHOTS[n].get('shift',(0,0,0)))*100; P=(S if t<8.9 else H).cloth(t)['NORA'][1]+sh; Q=z['N_pants'].astype(float)*100; d=np.linalg.norm(P-Q,axis=1); k=int(d.argmax()); sd='L' if TK.PV[k,0]>0 else 'R'; R.append((round(float(d.max()),1),int(f[-8:-4])-1,sd,P[k].round(0).tolist(),(z['N_shoes'+sd].mean(0)*100).round(0).tolist(),round(float(TK.PV[k,2]),0),int((d>5).sum())))
    print(n,sorted(R,reverse=True)[:4])
