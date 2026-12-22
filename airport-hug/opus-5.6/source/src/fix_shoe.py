"""fix_shoe.py [SHOTS] [PROCS] [-n] : in every baked frame the trouser cloth is pushed clear of the shoe it covers. -n only measures."""
import sys,os,glob,time; sys.path.insert(0,'src/lib')
for k in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(k,'1')
import numpy as np
from scipy.spatial import cKDTree
from multiprocessing import Pool
ST={}; MARG=0.0060
def static(w):
    if w not in ST:
        z=np.load(f"work/static_{w}.npz"); q=z['shoe_q']; p=np.load(f'work/{w}_pants.npz'); F=p['F']; n=len(p['V']); e=np.vstack([F[:,[a,(a+1)%F.shape[1]]] for a in range(F.shape[1])]); 
        import scipy.sparse as sp
        A=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; A=sp.diags(1/np.maximum(1,np.asarray(A.sum(1)).ravel()))@A
        used=np.zeros(len(z['shoe_v']),bool); used[q]=True; ST[w]=(q,F,A,used)
    return ST[w]
def vn(V,F):
    n=np.zeros_like(V); a=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3 if F.shape[1]==4 else 2]]-V[F[:,1 if F.shape[1]==4 else 0]]) if F.shape[1]==4 else np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    for k in range(F.shape[1]): np.add.at(n,F[:,k],a)
    return n/np.maximum(1e-12,np.linalg.norm(n,axis=1,keepdims=True))
def push(P,S,q,A,used):
    """P trouser points, S shoe points"""
    n=vn(S,q); 
    if ((S[used]-S[used].mean(0))*n[used]).sum()<0: n=-n
    ii=np.where(used)[0]; T=cKDTree(S[ii]); hit=0
    for it in range(6):
        d,j=T.query(P,distance_upper_bound=.05); near=np.isfinite(d); j_=ii[j[near]]; g=((P[near]-S[j_])*n[j_]).sum(1); need=np.clip(MARG-g,0,.03); need[d[near]>.045]=0; hit=max(hit,int((g<0).sum())) if it==0 else hit
        D=np.zeros_like(P); D[near]=n[j_]*need[:,None]; D1=np.maximum(0,0); m=np.linalg.norm(D,axis=1); B=A@D; k=m<=0; D[k]=B[k]*.95; D[:,2]*=.3; P=P+D
    return P,hit
def slim(S,w):
    """the hidden top of the shoe narrows towards the ankle, so that it stays inside the trouser leg"""
    r=np.load(f'work/static_{w}.npz')['shoe_v']; z=r[:,2]*100; q,F,A,u=static(w); a=S[u&(abs(z-4.8)<.4)].mean(0); b=S[u&(z>7.0)].mean(0); za,zb=4.8,float(z[u&(z>7.0)].mean()); ax=a+(b-a)*((z-za)/(zb-za))[:,None]; k=np.clip((z-4.6)/(8.0-4.6),0,1); f=1-.36*k*k*(3-2*k); T=S.copy(); m=z>4.6; T[m]=(ax+(S-ax)*f[:,None])[m]; return T
def job(a):
    f,dry=a; z=np.load(f); out={k:z[k] for k in z.files}; r=[]; 
    for w,c in (('PAPA','P'),):          # her jeans fall half into the ankle boots, which looks right as it is
        if c+'_pants' not in out or 'P_slim' in out: continue
        q,F,A,u=static(w); P=out[c+'_pants'].astype(float); P0=P.copy(); out['P_slim']=np.int8(1)
        for s in 'LR':
            out[c+'_shoes'+s]=slim(out[c+'_shoes'+s].astype(float),w).astype(np.float32)
            P,h=push(P,out[c+'_shoes'+s].astype(float),q,A,u); r.append(h)
        out[c+'_pants']=P.astype(np.float32); r.append(round(float(np.abs(P-P0).max())*100,2))
    if not dry: np.savez(f+'.tmp.npz',**out); os.replace(f+'.tmp.npz',f)
    return f,r
if __name__=='__main__':
    A=[x for x in sys.argv[1:] if not x.startswith('-')]; sh=A[0].split(',') if A else ['*']; pr=int(A[1]) if len(A)>1 else 10; J=sorted(sum([glob.glob(f'work/bake/{s}/[0-9][0-9][0-9][0-9].npz') for s in sh],[])); t0=time.time()
    with Pool(pr) as p: R=p.map(job,[(j,'-n' in sys.argv) for j in J],chunksize=4)
    print(len(R),'frames',round(time.time()-t0,1),'s'); W=sorted(R,key=lambda r:-max([0]+[x for x in r[1]]))[:8]
    for w in W: print(w)
