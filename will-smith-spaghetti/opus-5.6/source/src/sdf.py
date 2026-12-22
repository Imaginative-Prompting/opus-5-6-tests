# Implicit sculpting engine: fields on a grid, smooth booleans, brush strokes, surface nets.  All numba, all home-made.
import numpy as np, numba as nb
from numba import njit, prange
nb.set_num_threads(min(24, nb.config.NUMBA_NUM_THREADS))
f4=np.float32
@njit(fastmath=True,inline='always',cache=True)
def smin(a,b,k):
    if k<=0: return min(a,b)
    h=max(k-abs(a-b),0.)/k; return min(a,b)-h*h*k*.25
@njit(fastmath=True,inline='always',cache=True)
def smax(a,b,k): return -smin(-a,-b,k)
@njit(fastmath=True,inline='always',cache=True)
def dtube(x,y,z,p,r):
    best=1e9; bi=0; bt=0.
    for i in range(len(p)-1):
        ax,ay,az=p[i,0],p[i,1],p[i,2]; dx,dy,dz=p[i+1,0]-ax,p[i+1,1]-ay,p[i+1,2]-az
        L=dx*dx+dy*dy+dz*dz+1e-9; t=((x-ax)*dx+(y-ay)*dy+(z-az)*dz)/L; t=min(max(t,0.),1.)
        ex,ey,ez=x-ax-t*dx,y-ay-t*dy,z-az-t*dz; d=np.sqrt(ex*ex+ey*ey+ez*ez)-(r[i]*(1-t)+r[i+1]*t)
        if d<best: best=d; bi=i; bt=t
    return best,bi+bt
class Field:
    def __init__(s,lo,hi,h,init=None):
        s.h=h; s.lo=np.array(lo,float); s.n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+1; s.F=np.full(s.n,1e3,f4) if init is None else init
    def box(s,lo,hi):
        a=np.clip(np.floor((np.array(lo,float)-s.lo)/s.h).astype(int),0,s.n); b=np.clip(np.ceil((np.array(hi,float)-s.lo)/s.h).astype(int)+1,0,s.n); return a,b
    def tube(s,pts,rad,k=2.,op='add',scale=(1,1,1),pad=None):
        p=np.atleast_2d(np.array(pts,float)); r=np.broadcast_to(np.array(rad,float),(len(p),)).copy()
        if len(p)==1: p=np.concatenate([p,p+1e-4]); r=np.concatenate([r,r])
        sc=np.array(scale,float); m=r.max()*sc.max()+k+2*s.h if pad is None else pad; a,b=s.box(p.min(0)-m,p.max(0)+m); _tube(s.F,s.lo,s.h,a,b,p/sc,r,sc,k,{'add':0,'sub':1,'and':2}[op]); return s
    def ell(s,c,r,k=2.,op='add',rot=None):
        c=np.array(c,float); r=np.array(r,float); R=np.eye(3) if rot is None else np.array(rot,float); m=r.max()+k+2*s.h; a,b=s.box(c-m,c+m); _ell(s.F,s.lo,s.h,a,b,c,r,R,k,{'add':0,'sub':1,'and':2}[op]); return s
    def stroke(s,pts,amp,width,profile=0,side=None,limit=None):
        # displace the field along a polyline: amp>0 raises the surface, amp<0 carves.  amp and width may vary along it.
        p=np.atleast_2d(np.array(pts,float)); n=len(p)
        A=np.broadcast_to(np.array(amp,float),(n,)).copy(); W=np.broadcast_to(np.array(width,float),(n,)).copy()
        if n==1: p=np.concatenate([p,p+1e-4]); A=np.concatenate([A,A]); W=np.concatenate([W,W])
        m=W.max()*3; a,b=s.box(p.min(0)-m,p.max(0)+m); sd=np.zeros(4) if side is None else np.array([*side],float)
        _stroke(s.F,s.lo,s.h,a,b,p,A,W,profile,sd); return s
    def snap(s,pts,dz=0.,z1=44.,z0=-60.):
        # put (x,y,*) points onto the front surface
        p=np.atleast_2d(np.array(pts,float)).copy(); zz=np.arange(z1,z0,-s.h*.5)
        for q in p:
            v=sample(s.F,s.lo,s.h,np.stack([np.full(len(zz),q[0]),np.full(len(zz),q[1]),zz],1))[:,0]; i=np.argmax(v<0)
            if v[i]<0 and i>0: q[2]=zz[i-1]+(zz[i]-zz[i-1])*v[i-1]/(v[i-1]-v[i])+dz
        return p
    def prism(s,poly,z0,z1,k=.5,op='sub',depth_fn=None):
        q=np.array(poly,float); a,b=s.box([*(q.min(0)-k-1),z0-1],[*(q.max(0)+k+1),z1+1]); _prism(s.F,s.lo,s.h,a,b,q,z0,z1,k,{'add':0,'sub':1}[op]); return s
    def mirror(s):
        # x index 0 must be x=0
        F=np.concatenate([s.F[:0:-1],s.F],0); g=Field.__new__(Field); g.h=s.h; g.lo=s.lo.copy(); g.lo[0]=-(s.n[0]-1)*s.h+s.lo[0]; g.F=F; g.n=np.array(F.shape); return g
@njit(parallel=True,fastmath=True,cache=True)
def _tube(F,lo,h,a,b,p,r,sc,k,op):
    ms=min(sc[0],sc[1],sc[2])
    for i in prange(a[0],b[0]):
        x=(lo[0]+i*h)/sc[0]
        for j in range(a[1],b[1]):
            y=(lo[1]+j*h)/sc[1]
            for l in range(a[2],b[2]):
                d,_=dtube(x,y,(lo[2]+l*h)/sc[2],p,r); d*=ms; f=F[i,j,l]
                F[i,j,l]=smin(f,d,k) if op==0 else (smax(f,-d,k) if op==1 else smax(f,d,k))
@njit(parallel=True,fastmath=True,cache=True)
def _ell(F,lo,h,a,b,c,r,R,k,op):
    for i in prange(a[0],b[0]):
        X=lo[0]+i*h-c[0]
        for j in range(a[1],b[1]):
            Y=lo[1]+j*h-c[1]
            for l in range(a[2],b[2]):
                Z=lo[2]+l*h-c[2]; x=R[0,0]*X+R[1,0]*Y+R[2,0]*Z; y=R[0,1]*X+R[1,1]*Y+R[2,1]*Z; z=R[0,2]*X+R[1,2]*Y+R[2,2]*Z
                k0=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2); k1=np.sqrt((x/r[0]**2)**2+(y/r[1]**2)**2+(z/r[2]**2)**2)+1e-9; d=k0*(k0-1)/k1
                if k0<1e-3: d=-min(r[0],r[1],r[2])
                f=F[i,j,l]; F[i,j,l]=smin(f,d,k) if op==0 else (smax(f,-d,k) if op==1 else smax(f,d,k))
@njit(parallel=True,fastmath=True,cache=True)
def _stroke(F,lo,h,a,b,p,A,W,prof,sd):
    n=len(p)
    for i in prange(a[0],b[0]):
        x=lo[0]+i*h
        for j in range(a[1],b[1]):
            y=lo[1]+j*h
            for l in range(a[2],b[2]):
                f=F[i,j,l]
                if abs(f)>12: continue
                z=lo[2]+l*h; d2=1e18; t0=0.;
                for q in range(n-1):
                    dx,dy,dz=p[q+1,0]-p[q,0],p[q+1,1]-p[q,1],p[q+1,2]-p[q,2]; L=dx*dx+dy*dy+dz*dz+1e-9
                    t=min(max(((x-p[q,0])*dx+(y-p[q,1])*dy+(z-p[q,2])*dz)/L,0.),1.); ex,ey,ez=x-p[q,0]-t*dx,y-p[q,1]-t*dy,z-p[q,2]-t*dz; e=ex*ex+ey*ey+ez*ez
                    if e<d2: d2=e; t0=q+t
                q=min(int(t0),n-2); t=t0-q; w=W[q]*(1-t)+W[q+1]*t; am=A[q]*(1-t)+A[q+1]*t; u=d2/(w*w)
                if u<9:
                    g=np.exp(-u) if prof==0 else max(0.,1-np.sqrt(u))**1.5
                    if sd[3]>0:
                        # one-sided: fade where the side plane is negative
                        s_=(x*sd[0]+y*sd[1]+z*sd[2]); g*=1.
                    F[i,j,l]=f-am*g
@njit(fastmath=True,inline='always',cache=True)
def sdpoly(x,y,v):
    n=len(v); d=1e18; s=1.; j=n-1
    for i in range(n):
        ex,ey=v[j,0]-v[i,0],v[j,1]-v[i,1]; wx,wy=x-v[i,0],y-v[i,1]; t=min(max((wx*ex+wy*ey)/(ex*ex+ey*ey+1e-12),0.),1.); bx,by=wx-ex*t,wy-ey*t; d=min(d,bx*bx+by*by)
        c1=y>=v[i,1]; c2=y<v[j,1]; c3=ex*wy>ey*wx
        if (c1 and c2 and c3) or (not c1 and not c2 and not c3): s=-s
        j=i
    return s*np.sqrt(d)
@njit(parallel=True,fastmath=True,cache=True)
def _prism(F,lo,h,a,b,q,z0,z1,k,op):
    for i in prange(a[0],b[0]):
        x=lo[0]+i*h
        for j in range(a[1],b[1]):
            d2=sdpoly(x,lo[1]+j*h,q)
            for l in range(a[2],b[2]):
                z=lo[2]+l*h; d=max(d2,max(z0-z,z-z1)); f=F[i,j,l]; F[i,j,l]=smin(f,d,k) if op==0 else smax(f,-d,k)
@njit(parallel=True,fastmath=True,cache=True)
def radial(F,lo,h,C,T):
    # star-shaped base from a lat/long table of radii (polar axis = y)
    nt,npn=T.shape
    for i in prange(F.shape[0]):
        x=lo[0]+i*h-C[0]
        for j in range(F.shape[1]):
            y=lo[1]+j*h-C[1]
            for l in range(F.shape[2]):
                z=lo[2]+l*h-C[2]; r=np.sqrt(x*x+y*y+z*z)+1e-6; u=np.arccos(min(max(y/r,-1.),1.))/np.pi*(nt-1); v=(np.arctan2(x,z)/(2*np.pi)+.5)*(npn-1)
                a=min(int(u),nt-2); b=min(int(v),npn-2); fu=u-a; fv=v-b
                R=(T[a,b]*(1-fv)+T[a,b+1]*fv)*(1-fu)+(T[a+1,b]*(1-fv)+T[a+1,b+1]*fv)*fu
                du=(T[a+1,b]-T[a,b])*(nt-1)/np.pi/R; st=np.sqrt(max(1-(y/r)**2,1e-3)); dv=(T[a,b+1]-T[a,b])*(npn-1)/(2*np.pi)/R/st
                F[i,j,l]=(r-R)/np.sqrt(1+du*du+dv*dv)
@njit(parallel=True,cache=True)
def _count(F):
    n=np.zeros(F.shape[0],np.int64)
    for i in prange(F.shape[0]-1):
        c=0
        for j in range(F.shape[1]-1):
            for l in range(F.shape[2]-1):
                s=F[i,j,l]<0; m=False
                for q in range(1,8):
                    if (F[i+(q&1),j+((q>>1)&1),l+(q>>2)]<0)!=s: m=True; break
                if m: c+=1
        n[i]=c
    return n
@njit(parallel=True,cache=True)
def _verts(F,off,tot):
    V=np.zeros((tot,3),np.float64); K=np.zeros((tot,3),np.int32); L=np.full(F.shape,-1,np.int32)
    E=np.array([[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]])
    for i in prange(F.shape[0]-1):
        c=off[i]
        for j in range(F.shape[1]-1):
            for l in range(F.shape[2]-1):
                s=F[i,j,l]<0; m=False
                for q in range(1,8):
                    if (F[i+(q&1),j+((q>>1)&1),l+(q>>2)]<0)!=s: m=True; break
                if not m: continue
                x=y=z=0.; k=0
                for e in range(12):
                    a,b=E[e,0],E[e,1]; fa=F[i+(a&1),j+((a>>1)&1),l+(a>>2)]; fb=F[i+(b&1),j+((b>>1)&1),l+(b>>2)]
                    if (fa<0)!=(fb<0):
                        t=fa/(fa-fb); x+=(a&1)+t*((b&1)-(a&1)); y+=((a>>1)&1)+t*(((b>>1)&1)-((a>>1)&1)); z+=(a>>2)+t*((b>>2)-(a>>2)); k+=1
                V[c,0]=i+x/k; V[c,1]=j+y/k; V[c,2]=l+z/k; K[c,0]=i; K[c,1]=j; K[c,2]=l; L[i,j,l]=c; c+=1
    return V,K,L
@njit(cache=True)
def _quads(F,K,L):
    Q=[]
    for c in range(len(K)):
        i,j,l=K[c]; s=F[i,j,l]<0
        if j>0 and l>0 and (F[i+1,j,l]<0)!=s:
            q=(c,L[i,j-1,l],L[i,j-1,l-1],L[i,j,l-1]); Q.append(q if s else q[::-1])
        if i>0 and l>0 and (F[i,j+1,l]<0)!=s:
            q=(c,L[i,j,l-1],L[i-1,j,l-1],L[i-1,j,l]); Q.append(q if s else q[::-1])
        if i>0 and j>0 and (F[i,j,l+1]<0)!=s:
            q=(c,L[i-1,j,l],L[i-1,j-1,l],L[i,j-1,l]); Q.append(q if s else q[::-1])
    return np.array(Q,dtype=np.int32)
@njit(parallel=True,fastmath=True,cache=True)
def sample(F,lo,h,P):
    n=len(P); o=np.zeros((n,4))
    for q in prange(n):
        x=(P[q,0]-lo[0])/h; y=(P[q,1]-lo[1])/h; z=(P[q,2]-lo[2])/h
        i=min(max(int(x),0),F.shape[0]-2); j=min(max(int(y),0),F.shape[1]-2); l=min(max(int(z),0),F.shape[2]-2); u,v,w=x-i,y-j,z-l
        c000,c100,c010,c110=F[i,j,l],F[i+1,j,l],F[i,j+1,l],F[i+1,j+1,l]; c001,c101,c011,c111=F[i,j,l+1],F[i+1,j,l+1],F[i,j+1,l+1],F[i+1,j+1,l+1]
        o[q,0]=((c000*(1-u)+c100*u)*(1-v)+(c010*(1-u)+c110*u)*v)*(1-w)+((c001*(1-u)+c101*u)*(1-v)+(c011*(1-u)+c111*u)*v)*w
        o[q,1]=(((c100-c000)*(1-v)+(c110-c010)*v)*(1-w)+((c101-c001)*(1-v)+(c111-c011)*v)*w)/h
        o[q,2]=(((c010-c000)*(1-u)+(c110-c100)*u)*(1-w)+((c011-c001)*(1-u)+(c111-c101)*u)*w)/h
        o[q,3]=(((c001-c000)*(1-u)+(c101-c100)*u)*(1-v)+((c011-c010)*(1-u)+(c111-c110)*u)*v)/h
    return o
def adj(n,Q):
    from scipy.sparse import coo_matrix
    e=np.concatenate([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); A=coo_matrix((np.ones(len(e)*2,f4),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; d=np.asarray(A.sum(1)).ravel(); d[d==0]=1
    from scipy.sparse import diags
    return diags(1/d)@A
def mesh(g,relax=4,keep=1):
    F=g.F; n=_count(F); off=np.r_[0,np.cumsum(n)[:-1]]; V,K,L=_verts(F,off,int(n.sum())); Q=_quads(F,K,L); V=V*g.h+g.lo
    if keep:
        from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
        e=np.concatenate([Q[:,[0,1]],Q[:,[2,3]],Q[:,[1,2]]]); _,lab=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(V),len(V))),directed=False)
        cnt=np.bincount(lab); ok=np.isin(lab,np.argsort(-cnt)[:keep]); m=np.cumsum(ok)-1; Q=m[Q[ok[Q[:,0]]]]; V=V[ok]
    A=adj(len(V),Q)
    for it in range(relax):
        s=sample(F,g.lo,g.h,V); N=s[:,1:]/(np.linalg.norm(s[:,1:],axis=1,keepdims=True)+1e-9); d=A@V-V; d-=(d*N).sum(1,keepdims=True)*N; V=V+.6*d
        s=sample(F,g.lo,g.h,V); gn=np.linalg.norm(s[:,1:],axis=1,keepdims=True)+1e-6; V=V-np.clip(s[:,:1]/gn,-g.h,g.h)*s[:,1:]/gn*.9
    return V,Q
@njit(fastmath=True,cache=True)
def vnormals(V,Q):
    N=np.zeros_like(V)
    for q in range(len(Q)):
        a,b,c,d=Q[q]; ux,uy,uz=V[c,0]-V[a,0],V[c,1]-V[a,1],V[c,2]-V[a,2]; vx,vy,vz=V[d,0]-V[b,0],V[d,1]-V[b,1],V[d,2]-V[b,2]
        x,y,z=uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx
        for i in (a,b,c,d): N[i,0]+=x; N[i,1]+=y; N[i,2]+=z
    for i in range(len(N)):
        l=np.sqrt(N[i,0]**2+N[i,1]**2+N[i,2]**2)+1e-12; N[i]/=l
    return N
