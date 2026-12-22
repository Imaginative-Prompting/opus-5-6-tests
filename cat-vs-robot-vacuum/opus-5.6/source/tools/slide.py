"""slide.py shot...: how far each planted paw really drifts on the ground (cm), and how far it sinks or floats, from the solved skeleton"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'src')
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ.setdefault(k,'1')
import edit,numpy as np
from catskel import IDX
from concurrent.futures import ProcessPoolExecutor
J=dict(LF='ftoeL',RF='ftoeR',LH='htoeL',RH='htoeR')
def go(n):
    s=edit.shot(n); k=s.act.cat
    if k is None or s.nocat: return n,None
    k0=k; k=getattr(k,'k',k); T=np.array(s.times()); T=np.unique(np.r_[T,np.interp(np.arange(0,len(T)-1,.5),np.arange(len(T)),T)]); F=k.sample(T); o=[]
    if k0 is not k: return n,'mounted'
    for l,b in J.items():
        P=np.array([f[2][IDX[b]] for f in F]); K=sorted(k.legs[l],key=lambda q:q['t'])
        for a,c in zip(K[:-1],K[1:]):
            if a['plant']==1 and c['plant']==1 and a['space']=='world' and c['space']=='world' and np.linalg.norm(np.array(a['p'])-np.array(c['p']))<.5:
                i=np.where((T>=a['t']+.02)&(T<=c['t']-.02))[0]
                if len(i)>2: q=P[i]; d=np.linalg.norm(q[:,:2]-np.median(q[:,:2],0),axis=1).max(); st=np.linalg.norm(np.diff(q[:,:2],axis=0),axis=1).max(); o.append((round(float(d),2),round(float(st),2),l,round(float(a['t']),2),round(float(c['t']),2),round(float(np.ptp(q[:,2])),2)))
    return n,sorted(o,reverse=True)[:3]
if __name__=='__main__':
    N=sys.argv[1:] or edit.ORDER
    with ProcessPoolExecutor(6) as ex:
        for n,o in ex.map(go,N): print(n,o,flush=True)
