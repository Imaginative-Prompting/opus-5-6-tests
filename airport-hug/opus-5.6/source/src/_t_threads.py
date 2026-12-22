import sys,time; sys.path.insert(0,'src/lib'); sys.path.insert(0,'src')
import numpy as np, sim_take as S, rig as K, cloth as CL, handplay as HP
a,b=np.load('work/sim/papa_end.npz'),np.load('work/sim/nora_end.npz'); ga,na,wa=S.garments('PAPA',0); gb,nb_,wb=S.garments('NORA',1); C=CL.Cloth(ga+gb,sub=12); C.x[:]=np.vstack([a['x'],b['x']]); C.v[:]=np.vstack([a['v'],b['v']])
t0=time.time(); A,B=S.state('PAPA',9.4),S.state('NORA',9.4); t1=time.time(); ca,cb=K.PAPA.capsules(*A),K.NORA.capsules(*B); h={s:HP.fingers('NORA',s,9.4,B,ca) for s in 'LR'}; t2=time.time()
A,B=S.state('PAPA',8.9),S.state('NORA',8.9); c=S.join([S.caps('PAPA',0,A,{s:HP.fingers('PAPA',s,8.9) for s in 'LR'}),S.caps('NORA',1,B,{s:HP.fingers('NORA',s,8.9) for s in 'LR'})])
C.frame(c,c,1/96); t=time.time(); n=0
while time.time()-t<8: C.frame(c,c,1/96); n+=1
print('threads',CL.nb.get_num_threads(),'step',round((time.time()-t)/n,3),'pose',round(t1-t0,2),'fingers',round(t2-t1,2),flush=True)
