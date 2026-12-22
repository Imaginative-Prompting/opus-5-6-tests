import sys,time,os; os.environ['CLOTH_THREADS']='1'; sys.path.insert(0,'src/lib'); sys.path.insert(0,'src')
import numpy as np, sim_take as S, rig as K, cloth as CL, handplay as HP
a,b=np.load('work/sim/papa_end.npz'),np.load('work/sim/nora_end.npz'); ga,na,wa=S.garments('PAPA',0); gb,nb_,wb=S.garments('NORA',1); C=CL.Cloth(ga+gb,sub=12); C.x[:]=np.vstack([a['x'],b['x']]); C.v[:]=np.vstack([a['v'],b['v']])
A,B=S.state('PAPA',8.9),S.state('NORA',8.9); c=S.join([S.caps('PAPA',0,A,{s:HP.fingers('PAPA',s,8.9) for s in 'LR'}),S.caps('NORA',1,B,{s:HP.fingers('NORA',s,8.9) for s in 'LR'})])
C.frame(c,c,1/96); t=time.time(); u=time.process_time(); n=0
while time.time()-t<8: C.frame(c,c,1/96); n+=1
print('1 thread: wall',round((time.time()-t)/n,3),'cpu',round((time.process_time()-u)/n,3),'verts',C.n,'constraints',len(C.E),'capsules',len(c[0]),flush=True)
