"""chk_leg.py : is every trouser leg still wrapped round its leg, at every simulated moment? (largest open angle round the shin and thigh)"""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, perf as PF, rig as K, cast
rng=np.load('work/sim/hugb_rng.npz')['rng']
def wrap(P,a,b,rmax=.17):
    """largest empty angle (degrees) round the bone a-b, at four heights"""
    d=b-a; L=np.linalg.norm(d); d=d/L; u=np.cross(d,[.1,.2,.9]); u/=np.linalg.norm(u); v=np.cross(d,u); q=P-a; h=q@d/L; r=np.linalg.norm(q-np.outer(q@d,d),axis=1); th=np.arctan2(q@v,q@u); W=[]
    for lo,hi in ((.05,.25),(.25,.45),(.45,.65),(.65,.85)):
        k=(h>lo)&(h<hi)&(r<rmax*100); t=np.sort(th[k]); W.append(360 if len(t)<5 else np.degrees(max(np.diff(t).max(),2*np.pi-t[-1]+t[0])))
    return W
def side(who):
    q=np.load(f'work/{who}_pants.npz')['V']; return q[:,0]
if __name__=='__main__':
    X=np.load('work/sim/hugb_x.npy',mmap_mode='r'); T=np.load('work/sim/hugb_t.npy')
    for who,j in (('PAPA',1),('NORA',3)):
        a,b=rng[j]; V=np.load(f'work/{who}_pants.npz')['V']; print(who,'pants',b-a,'rest x',V[:,0].min().round(1),V[:,0].max().round(1)); bd=K.PAPA if who=='PAPA' else K.NORA
        for s in 'LR':
            kn,an,hi=K.JI['sh'+s],K.JI['ft'+s],K.JI['th'+s]
            sx=np.sign(bd.rest[an][0]); mine=np.sign(V[:,0])==sx; bad=[]
            for i in range(0,len(T),12):
                R,P=PF.pose(who,float(T[i]))[0]; Q=np.asarray(X[i,a:b],float)[mine]; w=wrap(Q,P[kn],P[an]); w2=wrap(Q,P[hi],P[kn]); bad.append(max(w+w2[1:]))
            bad=np.array(bad); k=np.where(bad>110)[0]; print(' leg',s,'worst gap',bad.max().round(),'first bad t',(T[::12][k[0]] if len(k) else None),'series',bad[::12].round().astype(int))
