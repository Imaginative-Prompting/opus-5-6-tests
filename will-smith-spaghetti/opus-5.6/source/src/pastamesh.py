# Strand tubes, chunks and cheese from particle positions (numpy only, runs in Blender)
import numpy as np
SIDES=9
def resample(x,k=3):
    p=np.concatenate([2*x[:,:1]-x[:,1:2],x,2*x[:,-1:]-x[:,-2:-1]],1); a,b,c,d=p[:,:-3],p[:,1:-2],p[:,2:-1],p[:,3:]; out=[]
    for u in np.arange(k)/k: out.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    o=np.stack(out,2).reshape(len(x),-1,3); return np.concatenate([o,x[:,-1:]],1)
def lerp_attr(a,k=3): 
    o=np.stack([a[:,:-1]*(1-u)+a[:,1:]*u for u in np.arange(k)/k],2).reshape(len(a),-1); return np.concatenate([o,a[:,-1:]],1)
class Tubes:
    def __init__(s,ns,npp,k=3,rad=1.12,seed=1):
        s.k=k; s.n=(npp-1)*k+1; s.ns=ns; r=np.random.default_rng(seed); m=SIDES; t=np.arange(s.n); R=np.ones((ns,s.n))*rad*r.uniform(.95,1.05,(ns,1)); 
        for q in range(4): R*=1+.018*np.sin(t[None]*r.uniform(.05,.5,(ns,1))+r.uniform(0,6.28,(ns,1)))
        R[:,0]=R[:,-1]=.02; s.R=R; a=np.arange(m)*2*np.pi/m; s.c,s.s=np.cos(a),np.sin(a); i=np.arange(s.n-1)[None,:,None]; j=np.arange(m)[None,None]; b=(np.arange(ns)*s.n*m)[:,None,None]; s.Q=np.stack([b+i*m+j,b+i*m+(j+1)%m,b+(i+1)*m+(j+1)%m,b+(i+1)*m+j],-1).reshape(-1,4)[:,::-1]; s.strand=np.repeat(r.random(ns),s.n*m); s.u=np.tile(np.repeat(np.linspace(0,1,s.n),m),ns); s.ang=np.tile(np.arange(m)/m,ns*s.n)
    def frames(s,P):
        T=np.gradient(P,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; U=np.zeros_like(P); u=np.cross(T[:,0],np.array([.31,.87,.38])); u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9
        for i in range(P.shape[1]): u=u-(u*T[:,i]).sum(1,keepdims=True)*T[:,i]; u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9; U[:,i]=u
        return T,U,np.cross(T,U)
    def centres(s,x): P=resample(x,s.k); P[:,0]=P[:,1]*.98+P[:,0]*.02; P[:,-1]=P[:,-2]*.98+P[:,-1]*.02; return P
    def verts(s,x):
        P=s.centres(x); T,U,W=s.frames(P); s.fr=(T,U,W); return (P[:,:,None]+(U[:,:,None]*s.c[None,None,:,None]+W[:,:,None]*s.s[None,None,:,None])*s.R[:,:,None,None]).reshape(-1,3)
    def attr(s,a): return np.repeat(lerp_attr(a,s.k).ravel(),SIDES)
def ico():
    t=(1+5**.5)/2; V=np.array([(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)],float); V/=np.linalg.norm(V[0]); F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for _ in range(2):
        E={}; G=[]; V=list(V)
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in E: v=V[a]+V[b]; V.append(v/np.linalg.norm(v)); E[k]=len(V)-1
            return E[k]
        for a,b,c in F: x,y,z=mid(a,b),mid(b,c),mid(c,a); G+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        F=G; V=np.array(V)
    return V,np.array(F)
class Bits:
    # little solids riding on strand points: tomato, basil, cheese
    def __init__(s,x0,am,n,size,seed,flat=.6,where=None,rough=None):
        rough=(.28 if flat<.45 else .52) if rough is None else rough
        r=np.random.default_rng(seed); V,F=ico(); ns,npp=am.shape; w=np.clip(am,0,None).ravel()**1.6 if where is None else where.ravel(); i=r.choice(ns*npp,n,replace=False,p=w/w.sum()); s.si,s.pi=np.divmod(i,npp); s.pi=np.clip(s.pi,1,npp-2); B=[]; 
        for q in range(n):
            f=r.normal(size=(5,3)); ph=r.uniform(0,6.28,5); d=1+rough*sum(np.sin(V@f[k]*(1.7 if k<3 else 3.4)+ph[k])*(1 if k<3 else .5) for k in range(5))/2.2; sz=r.uniform(*size); S=np.array([1.,r.uniform(.6,1.) if flat>.2 else r.uniform(.22,.7),flat*r.uniform(.7,1.2)])*sz; A=np.linalg.qr(r.normal(size=(3,3)))[0]; B.append((V*d[:,None]*S)@(A if flat>.45 else np.eye(3)))
        s.B=np.array(B); s.off=r.normal(size=(n,3)); s.off/=np.linalg.norm(s.off,axis=1,keepdims=True); s.off[:,1]=np.abs(s.off[:,1]); s.ofs=r.uniform(.9,1.7,n); m=len(V); s.F=(F[None]+(np.arange(n)*m)[:,None,None]).reshape(-1,3); s.id=np.repeat(r.random(n),m); s.ref=None
    def bind(s,tube,x):
        # fixed angle about the strand, so a bit always sits on the same side of its strand
        tube.verts(x); T,U,W=[f[s.si,s.pi*tube.k] for f in tube.fr]; s.ph=np.arctan2((s.off*W).sum(1),(s.off*U).sum(1))
    def verts(s,x,tube):
        T,U,W=[f[s.si,s.pi*tube.k] for f in tube.fr]; c,q=np.cos(s.ph)[:,None],np.sin(s.ph)[:,None]; u=U*c+W*q; w=np.cross(T,u); p=x[s.si,s.pi]; return (p[:,None]+u[:,None]*s.ofs[:,None,None]+s.B[...,:1]*T[:,None]+s.B[...,1:2]*w[:,None]+s.B[...,2:]*u[:,None]).reshape(-1,3)
