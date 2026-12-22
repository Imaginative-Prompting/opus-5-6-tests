"""Small modelling kit in numpy: every shape returns (V, F) with triangles facing out. Metres."""
import numpy as np
def nrm(v): v=np.asarray(v,float); return v/(np.linalg.norm(v)+1e-12)
def join(*parts):
    V=[];F=[];n=0
    for v,f in parts: V.append(np.asarray(v,float)); F.append(np.asarray(f,int)+n); n+=len(v)
    return np.concatenate(V),np.concatenate(F)
def move(m,t=(0,0,0),R=None,s=1.0):
    v,f=m; v=np.asarray(v,float)*s; v=v@np.asarray(R).T if R is not None else v; f=np.asarray(f); f=f[:,::-1] if (np.prod(s) if np.ndim(s) else s**3)<0 else f; return v+np.asarray(t,float),f
def Rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def to(d,up=(0,0,1)):
    """rotation whose +z looks along d"""
    z=nrm(d); up=np.asarray(up,float); up=up if abs(z@nrm(up))<.98 else np.array([1.,0,0]); x=nrm(np.cross(up,z)); return np.stack([x,np.cross(z,x),z],1)
def fillet(p,r,seg=4):
    """round the corners of an open profile. r: number or per-point list"""
    p=[np.array(q,float) for q in p]; o=[p[0]]; r=[r]*len(p) if np.isscalar(r) else r
    for i in range(1,len(p)-1):
        a,b,c=p[i-1],p[i],p[i+1]; u,v=a-b,c-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); ri=min(r[i],lu*.49,lv*.49)
        if ri<1e-6: o.append(b); continue
        A,C=b+u/lu*ri,b+v/lv*ri
        for t in np.linspace(0,1,seg+1): o.append((1-t)**2*A+2*t*(1-t)*b+t*t*C)
    return np.array(o+[p[-1]])
def lathe(prof,n=64,a0=0,a1=2*np.pi):
    """profile [(r,z)] bottom to top on the outside"""
    p=np.asarray(prof,float); full=abs(a1-a0-2*np.pi)<1e-6; A=np.linspace(a0,a1,n,endpoint=not full); V=np.array([[r*np.cos(a),r*np.sin(a),z] for a in A for r,z in p]); m=len(p); F=[]
    for i in range(n if full else n-1):
        for j in range(m-1): a=i*m+j; b=((i+1)%n)*m+j; F+=[(a,b,b+1),(a,b+1,a+1)]
    return clean(V,np.array(F))
def clean(V,F):
    """merge coincident points, drop empty triangles"""
    q=np.round(V/1e-7).astype(np.int64); _,i,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); F=inv.ravel()[F]; ok=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,2]!=F[:,0]); return V[i],F[ok]
def cyl(r,h,b=.002,n=40,r2=None,seg=3): r2=r if r2 is None else r2; return lathe(np.r_[[[0,0]],fillet([(0,0),(r,0),(r2,h),(0,h)],b,seg)[1:-1],[[0,h]]],n)
def rbox(s,r=.004,n=3):
    """rounded box centred at the origin"""
    s=np.asarray(s,float)/2; r=min(r,s.min()*.999); g=np.r_[-1-np.linspace(1,0,n+1)[:-1],[-1,1],1+np.linspace(0,1,n+1)[1:]]; V=[];F=[]; m=len(g)
    for ax in range(3):
        for sg in (-1,1):
            k=len(V)
            for a in g:
                for b in g:
                    c=np.zeros(3); c[ax]=sg*2; c[(ax+1)%3]=a; c[(ax+2)%3]=b; core=np.clip(c,-1,1)*(s-r); d=np.where(np.abs(c)>1,np.sign(c)*(np.abs(c)-1),0.0); d=np.tan(d*np.pi/4*.999); V.append(core+nrm(d)*r if np.any(d) else core)
            for i in range(m-1):
                for j in range(m-1): a,b,c_,d_=k+i*m+j,k+(i+1)*m+j,k+(i+1)*m+j+1,k+i*m+j+1; F+=[(a,b,c_),(a,c_,d_)] if sg>0 else [(a,c_,b),(a,d_,c_)]
    return clean(np.array(V),np.array(F))
def tube(P,r,n=12,cap=True):
    P=np.asarray(P,float); m=len(P); r=np.broadcast_to(r,(m,)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12; a=nrm(np.cross(T[0],[0,0,1.] if abs(T[0][2])<.9 else [1.,0,0])); V=[]
    for i in range(m): a=nrm(a-T[i]*(a@T[i])); b=np.cross(T[i],a); V+=[P[i]+r[i]*(a*np.cos(t)+b*np.sin(t)) for t in np.arange(n)*2*np.pi/n]
    F=[]
    for i in range(m-1):
        for k in range(n): x=i*n+k; y=i*n+(k+1)%n; F+=[(x,y,y+n),(x,y+n,x+n)]
    if cap: V+=[P[0],P[-1]]; F+=[(m*n,(k+1)%n,k) for k in range(n)]+[(m*n+1,(m-1)*n+k,(m-1)*n+(k+1)%n) for k in range(n)]
    return np.array(V),np.array(F)
def extrude(poly,h,b=0.0,z0=0.0):
    """prism from a star-shaped outline (counter-clockwise), with chamfered rims"""
    p=np.asarray(poly,float); c=p.mean(0); n=len(p)
    def ins(d):
        if d==0: return p
        e=np.roll(p,-1,0)-p; nn=np.stack([-e[:,1],e[:,0]],1); nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-12; m=nn+np.roll(nn,1,0); m/=(np.linalg.norm(m,axis=1)[:,None]+1e-9); k=1/np.maximum(.35,(m*nn).sum(1)); return p+m*(d*k)[:,None]
    R=[(ins(b),z0),(ins(0),z0+b),(ins(0),z0+h-b),(ins(b),z0+h)] if b else [(p,z0),(p,z0+h)]; V=[]; F=[]
    for q,z in R: V+=[(x,y,z) for x,y in q]
    for i in range(len(R)-1):
        for k in range(n): a=i*n+k; d=i*n+(k+1)%n; F+=[(a,d,d+n),(a,d+n,a+n)]
    V+=[(*c,z0),(*c,z0+h)]; m=len(R)*n; F+=[(m,(k+1)%n,k) for k in range(n)]+[(m+1,m-n+k,m-n+(k+1)%n) for k in range(n)]; return np.array(V),np.array(F)
def sphere(r,n=24,m=14,c=(0,0,0),s=(1,1,1)): t=np.linspace(-np.pi/2,np.pi/2,m); v,f=lathe(np.stack([np.cos(t)*r,np.sin(t)*r],1).clip([0,-9],[9,9]),n); return v*np.asarray(s)+np.asarray(c),f
def height(fn,x0,x1,y0,y1,nx,ny,inside=None):
    """height field facing up; cells outside `inside` are dropped"""
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny),indexing='ij'); Z=fn(X,Y); V=np.stack([X,Y,Z],-1).reshape(-1,3); I=np.arange(nx*ny).reshape(nx,ny); a,b,c,d=I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel(); F=np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)])
    if inside is not None: ok=inside(V[:,0],V[:,1]); F=F[ok[F].all(1)]
    return clean(V,F)
def flip(m): return m[0],m[1][:,::-1]
