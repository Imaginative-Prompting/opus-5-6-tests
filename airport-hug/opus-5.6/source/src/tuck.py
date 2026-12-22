"""tuck.py [SHOTS] [PROCS] [-n] : her jeans go down inside the ankle boots. Works in the boot's own frame: below the rim the cloth is kept inside the shaft, just above it is drawn in."""
import sys,os,glob,time; sys.path.insert(0,'src/lib')
for k in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(k,'1')
import numpy as np
from multiprocessing import Pool
Z=np.load('work/static_NORA.npz'); SV=Z['shoe_v'].astype(float)*100; q=Z['shoe_q']; U=np.zeros(len(SV),bool); U[q]=True; PV=np.load('work/NORA_pants.npz')['V']
TOP=float(SV[U][:,2].max()); 
def table(sg):
    """shaft: centre line and radius(angle,height) from the boot at rest; sg mirrors the other foot"""
    V=SV*np.array([sg,1,1]); hs=np.arange(6.0,TOP+.01,.5); C=[];R=[]; an=np.linspace(-np.pi,np.pi,49)[:-1]
    for h in hs:
        m=U&(abs(V[:,2]-min(h,TOP-.25))<.45); P=V[m]; c=0.5*(P[:,:2].max(0)+P[:,:2].min(0)); C.append(c); d=P[:,:2]-c; th=np.arctan2(d[:,1],d[:,0]); r=np.hypot(*d.T); w=np.abs((th[None]-an[:,None]+np.pi)%(2*np.pi)-np.pi); R.append([np.max(r[w[k]<.16]) if (w[k]<.16).any() else np.nan for k in range(48)])
    R=np.array(R)
    for a in R: 
        b=np.isnan(a); 
        if b.any(): a[b]=np.interp(np.where(b)[0],np.where(~b)[0],a[~b])
    # the front of the shaft runs into the foot: never wider than the rim
    return V,hs,np.array(C),np.minimum(R,R[-1]+.35),an
TB={}
def kabsch(A,B):
    a,b=A.mean(0),B.mean(0); u,_,vt=np.linalg.svd((A-a).T@(B-b)); d=np.sign(np.linalg.det(u@vt)); R=(u@np.diag([1,1,d])@vt); return R,a,b          # B ~ (A-a)@R+b
def tuck(P,S,sd):
    """P jeans, S this boot, both in cm"""
    if sd not in TB:
        g=[]
        for sg in (1,-1):
            V,*_=t=table(sg); k=U&(V[:,2]>6.5); R,a,b=kabsch(V[k],S[k]); g.append((np.abs((V[k]-a)@R+b-S[k]).max(),t))
        TB[sd]=min(g,key=lambda x:x[0])[1]
    V,hs,C,R,an=TB[sd]; k=U&(V[:,2]>6.5); Q,a,b=kabsch(V[k],S[k]); err=float(np.abs((V[k]-a)@Q+b-S[k]).max()); L=(P-b)@Q.T+a; h=L[:,2]; m=(h<TOP+4.5)&(np.hypot(L[:,0]-C[-1][0],L[:,1]-C[-1][1])<16)
    hh=np.clip(h[m],hs[0],TOP); c=np.stack([np.interp(hh,hs,C[:,i]) for i in (0,1)],1); d=L[m][:,:2]-c; r=np.hypot(*d.T)+1e-9; th=np.arctan2(d[:,1],d[:,0]); u=(th+np.pi)/(2*np.pi)*48; i0=np.floor(u).astype(int)%48; i1=(i0+1)%48; f=u-np.floor(u); v=(hh-hs[0])/.5; j0=np.clip(np.floor(v).astype(int),0,len(hs)-2); g=v-j0
    Rr=(R[j0,i0]*(1-f)+R[j0,i1]*f)*(1-g)+(R[j0+1,i0]*(1-f)+R[j0+1,i1]*f)*g; up=np.maximum(h[m]-TOP,0); dn=np.clip((TOP-1.0-h[m])/3.0,0,1); lim=(Rr-.42)*(1-.50*dn*dn*(3-2*dn))+up*.55+up*up*.12; k_=np.where(r>lim*.86,lim*(.86+.14*np.tanh((r-lim*.86)/(lim*.14))),r); k_=np.maximum(k_,.84*lim*np.exp(-((h[m]-TOP)/1.1)**2)); X=L[m].copy(); X[:,:2]=c+d*(k_/r)[:,None]; X[:,2]=np.where(X[:,2]<6.0,6.0-.25*np.tanh((6.0-X[:,2])/2),X[:,2]); L=L.copy(); mv=np.abs(X-L[m]).max(); L[m]=X; return (L-a)@Q+b,err,float(mv)
def job(a):
    f,dry=a; z=np.load(f)
    if 'N_pants' not in z.files or 'N_tuck' in z.files: return f,0,0
    o={k:z[k] for k in z.files}; P=o['N_pants'].astype(float)*100; e=[]; mv=0
    for sd in 'LR':
        m=(PV[:,0]>0) if sd=='L' else (PV[:,0]<0); S=o['N_shoes'+sd].astype(float)*100
        T,er,q_=tuck(P[m],S,sd); P[m]=T; e.append(er); mv=max(mv,q_)
    o['N_pants']=(P*.01).astype(np.float32); o['N_tuck']=np.int8(1)
    if not dry: np.savez(f+'.tmp.npz',**o); os.replace(f+'.tmp.npz',f)
    return f,max(e),mv
if __name__=='__main__':
    A=[x for x in sys.argv[1:] if not x.startswith('-')]; sh=A[0].split(',') if A else ['*']; pr=int(A[1]) if len(A)>1 else 8; J=sorted(sum([glob.glob(f'work/bake/{s}/[0-9][0-9][0-9][0-9].npz') for s in sh],[])); t0=time.time()
    with Pool(pr) as p: R=p.map(job,[(j,'-n' in sys.argv) for j in J],chunksize=4)
    print(len(R),'frames',round(time.time()-t0,1),'s; boot fit error cm',round(max(r[1] for r in R),2),'largest move cm',round(max(r[2] for r in R),1))
