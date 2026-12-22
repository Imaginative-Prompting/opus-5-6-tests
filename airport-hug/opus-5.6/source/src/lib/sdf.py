"""Small signed-distance sculpting kit on torch. Points are tuples (x,y,z) of tensors. Units: cm for sculpts."""
import torch, numpy as np, math
DEV = torch.device('mps' if torch.backends.mps.is_available() else 'cpu')
F = torch.float32

def T(v): return torch.as_tensor(v, dtype=F, device=DEV)
def length(x,y,z): return torch.sqrt(x*x+y*y+z*z+1e-12)
def smin(a,b,k):
    if k<=0: return torch.minimum(a,b)
    h=torch.clamp(k-torch.abs(a-b),min=0.0)/k
    return torch.minimum(a,b)-h*h*k*0.25
def smax(a,b,k): return -smin(-a,-b,k)
def smooth3(a,b,k):
    """cubic smin: softer shoulders"""
    h=torch.clamp(k-torch.abs(a-b),min=0.0)/k
    return torch.minimum(a,b)-h*h*h*k/6.0

def rot(rx=0,ry=0,rz=0):
    """rotation matrix (degrees), applied to local->world as Rz*Ry*Rx"""
    a,b,c=[math.radians(v) for v in (rx,ry,rz)]
    Rx=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])
    Ry=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]])
    Rz=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]])
    return Rz@Ry@Rx

def ellipsoid(p,c,r,R=None):
    x,y,z=p[0]-c[0],p[1]-c[1],p[2]-c[2]
    if R is not None:
        x,y,z=(R[0][0]*x+R[1][0]*y+R[2][0]*z, R[0][1]*x+R[1][1]*y+R[2][1]*z, R[0][2]*x+R[1][2]*y+R[2][2]*z)
    k0=torch.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2+1e-12)
    k1=torch.sqrt((x/(r[0]*r[0]))**2+(y/(r[1]*r[1]))**2+(z/(r[2]*r[2]))**2+1e-12)
    return k0*(k0-1.0)/k1

def sphere(p,c,r): return length(p[0]-c[0],p[1]-c[1],p[2]-c[2])-r

def capsule(p,a,b,ra,rb=None):
    """capsule with linearly varying radius (approximate cone)"""
    if rb is None: rb=ra
    ba=[b[i]-a[i] for i in range(3)]
    pa=[p[i]-a[i] for i in range(3)]
    bb=sum(v*v for v in ba)+1e-12
    h=torch.clamp((pa[0]*ba[0]+pa[1]*ba[1]+pa[2]*ba[2])/bb,0,1)
    return length(pa[0]-ba[0]*h,pa[1]-ba[1]*h,pa[2]-ba[2]*h)-(ra+(rb-ra)*h)

def box(p,c,b,r=0.0,R=None):
    x,y,z=p[0]-c[0],p[1]-c[1],p[2]-c[2]
    if R is not None:
        x,y,z=(R[0][0]*x+R[1][0]*y+R[2][0]*z, R[0][1]*x+R[1][1]*y+R[2][1]*z, R[0][2]*x+R[1][2]*y+R[2][2]*z)
    qx,qy,qz=torch.abs(x)-b[0]+r,torch.abs(y)-b[1]+r,torch.abs(z)-b[2]+r
    return length(torch.clamp(qx,min=0),torch.clamp(qy,min=0),torch.clamp(qz,min=0))+torch.clamp(torch.maximum(qx,torch.maximum(qy,qz)),max=0.0)-r

def catmull(pts,n=8,closed=False):
    """Catmull-Rom resample of control rows (any number of columns)."""
    P=np.asarray(pts,float); m=len(P)
    if closed: Q=np.vstack([P[-1],P,P[0],P[1]]); segs=m
    else: Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); segs=m-1
    out=[]
    for i in range(segs):
        p0,p1,p2,p3=Q[i],Q[i+1],Q[i+2],Q[i+3]
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(0.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    if not closed: out.append(P[-1])
    return np.array(out)

def tube(p,pts,n=8,closed=False,flat=None):
    """distance to a smooth tube through rows (x,y,z,r). flat=(sx,sy,sz) squashes the metric."""
    C=catmull(pts,n,closed)
    if closed: C=np.vstack([C,C[0]])
    s=flat or (1,1,1)
    best=None
    q=(p[0]*s[0],p[1]*s[1],p[2]*s[2])
    for i in range(len(C)-1):
        a=C[i];b=C[i+1]
        d=capsule(q,(a[0]*s[0],a[1]*s[1],a[2]*s[2]),(b[0]*s[0],b[1]*s[1],b[2]*s[2]),float(a[3]),float(b[3]))
        best=d if best is None else torch.minimum(best,d)
    return best

def grid_eval(f,lo,hi,h,chunk=6_000_000):
    ax=[torch.arange(lo[i],hi[i]+h*0.5,h,dtype=F,device=DEV) for i in range(3)]
    nx,ny,nz=[len(a) for a in ax]
    out=np.empty((nx,ny,nz),np.float32)
    per=max(1,chunk//(ny*nz))
    for i in range(0,nx,per):
        xs=ax[0][i:i+per]
        X,Y,Z=torch.meshgrid(xs,ax[1],ax[2],indexing='ij')
        out[i:i+per]=f((X.reshape(-1),Y.reshape(-1),Z.reshape(-1))).reshape(len(xs),ny,nz).cpu().numpy()
    return out

def axis(lo,hi,fine,coarse,a,b,ramp=6):
    """1-D sample positions from lo to hi: spacing 'fine' inside [a,b], easing to 'coarse' outside."""
    pts=[a]; 
    while pts[-1]<b: pts.append(pts[-1]+fine)
    h=fine
    while pts[-1]<hi: h=min(coarse,h*(1+1.0/ramp)); pts.append(pts[-1]+h)
    lo_p=[a]; h=fine
    while lo_p[-1]>lo: h=min(coarse,h*(1+1.0/ramp)); lo_p.append(lo_p[-1]-h)
    return np.array(lo_p[::-1][:-1]+pts)

def sparse_eval_ax(f,axes,block=8,margin=2.0):
    """evaluate f on a rectilinear grid, fine only in blocks near the surface"""
    ax=[]
    for a in axes:
        n=int(np.ceil(len(a)/block))*block
        if n>len(a): a=np.r_[a,a[-1]+(np.arange(n-len(a))+1)*(a[-1]-a[-2])]
        ax.append(a)
    nb_=[len(a)//block for a in ax]
    ce=[];hw=[]
    for a in ax:
        B=a.reshape(-1,block); ce.append((B[:,0]+B[:,-1])/2); hw.append((B[:,-1]-B[:,0])/2)
    X,Y,Z=np.meshgrid(*ce,indexing='ij'); HX,HY,HZ=np.meshgrid(*hw,indexing='ij')
    c=f((T(X.ravel()),T(Y.ravel()),T(Z.ravel()))).cpu().numpy().reshape(X.shape)
    act=np.abs(c)<np.sqrt(HX**2+HY**2+HZ**2)*margin
    vol=np.repeat(np.repeat(np.repeat(c,block,0),block,1),block,2).astype(np.float32)
    idx=np.argwhere(act); per=max(1,4_000_000//block**3)
    A=[T(a.reshape(-1,block)) for a in ax]
    for s0 in range(0,len(idx),per):
        I=torch.as_tensor(idx[s0:s0+per],device=DEV)
        bx=A[0][I[:,0]][:,:,None,None].expand(-1,-1,block,block).reshape(-1)
        by=A[1][I[:,1]][:,None,:,None].expand(-1,block,-1,block).reshape(-1)
        bz=A[2][I[:,2]][:,None,None,:].expand(-1,block,block,-1).reshape(-1)
        v=f((bx,by,bz)).reshape(-1,block,block,block).cpu().numpy()
        for k,(a,b,cc) in enumerate(idx[s0:s0+per]):
            vol[a*block:(a+1)*block,b*block:(b+1)*block,cc*block:(cc+1)*block]=v[k]
    return vol,ax

def mesh_ax(f,axes,relax=2):
    """surface-net mesh on a rectilinear grid, relaxed tangentially and projected to the surface"""
    import scipy.sparse as sp
    vol,ax=sparse_eval_ax(f,axes)
    V,Q=surface_nets(vol,(0,0,0),1.0)
    for i in range(3): V[:,i]=np.interp(V[:,i],np.arange(len(ax[i])),ax[i])
    E=np.vstack([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); n=len(V)
    A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1
    deg=np.asarray(A.sum(1)).ravel()+1e-9
    V=project(f,V,1,maxstep=0.06)
    for _ in range(relax):
        L=(A@V)/deg[:,None]-V; _,g,_=grad(f,V); L-=(L*g).sum(1,keepdims=True)*g
        V=project(f,V+0.5*L,1,maxstep=0.05)
    return V,Q

def surface_nets(vol,lo,h):
    """naive surface nets: returns verts (n,3) and quads (m,4), outward normals for f>0 outside."""
    s=vol<0
    nx,ny,nz=vol.shape
    c=np.zeros((nx-1,ny-1,nz-1),np.uint8)
    for dx in (0,1):
        for dy in (0,1):
            for dz in (0,1):
                c+=s[dx:nx-1+dx,dy:ny-1+dy,dz:nz-1+dz]
    act=(c>0)&(c<8)
    cells=np.argwhere(act)
    ids=np.full(act.shape,-1,np.int64); ids[act]=np.arange(len(cells))
    acc=np.zeros((len(cells),3)); cnt=np.zeros(len(cells))
    i,j,k=cells.T
    for axis in range(3):
        for a in (0,1):
            for b in (0,1):
                o0=[0,0,0]; oth=[t for t in range(3) if t!=axis]
                o0[oth[0]]=a; o0[oth[1]]=b
                o1=list(o0); o1[axis]=1
                v0=vol[i+o0[0],j+o0[1],k+o0[2]]; v1=vol[i+o1[0],j+o1[1],k+o1[2]]
                m=(v0<0)!=(v1<0)
                t=np.where(m,v0/np.where(m,v0-v1,1),0)
                pos=np.stack([np.full(len(cells),o0[q],float) for q in range(3)],1)
                pos[:,axis]+=t
                acc[m]+=pos[m]; cnt[m]+=1
    V=(cells+acc/np.maximum(cnt,1)[:,None])*h+np.asarray(lo)
    quads=[]
    # x edges
    for axis in range(3):
        sl0=[slice(None)]*3; sl1=[slice(None)]*3
        sl0[axis]=slice(0,-1); sl1[axis]=slice(1,None)
        a=s[tuple(sl0)]; b=s[tuple(sl1)]
        ch=a!=b
        oth=[t for t in range(3) if t!=axis]
        # interior edges only
        g=np.zeros_like(ch); q=[slice(None)]*3
        q[oth[0]]=slice(1,-1); q[oth[1]]=slice(1,-1); g[tuple(q)]=True
        e=np.argwhere(ch&g); inside0=a[tuple(e.T)]
        def cid(d1,d2):
            r=e.copy(); r[:,oth[0]]-=d1; r[:,oth[1]]-=d2
            return ids[r[:,0],r[:,1],r[:,2]]
        q4=np.stack([cid(0,0),cid(1,0),cid(1,1),cid(0,1)],1)
        flip=inside0 if axis!=1 else ~inside0
        q4[~flip]=q4[~flip][:,::-1]
        quads.append(q4)
    Q=np.vstack(quads)
    return V,Q[(Q>=0).all(1)]

def grad(f,P,e=0.01):
    """P numpy (n,3) -> f, unit gradient (numpy)"""
    x,y,z=[T(P[:,i].astype(np.float32)) for i in range(3)]
    # tetrahedron differences
    ks=((1,-1,-1),(-1,-1,1),(-1,1,-1),(1,1,1))
    g=[torch.zeros_like(x) for _ in range(3)]; s=torch.zeros_like(x)
    for k in ks:
        v=f((x+k[0]*e,y+k[1]*e,z+k[2]*e)); s=s+v
        for i in range(3): g[i]=g[i]+k[i]*v
    G=torch.stack(g,1); n=torch.linalg.norm(G,dim=1,keepdim=True)+1e-9
    return (s/4).cpu().numpy(), (G/n).cpu().numpy(), (n[:,0]/(4*e)).cpu().numpy()

def project(f,V,it=3,e=0.01,maxstep=0.2):
    V=V.copy()
    for _ in range(it):
        d,g,m=grad(f,V,e)
        V-=np.clip(d/np.maximum(m,0.35),-maxstep,maxstep)[:,None]*g
    return V

def mesh(f,lo,hi,h,proj=2,relax=1):
    return mesh_ax(f,[np.arange(lo[i],hi[i]+h,h) for i in range(3)],relax=relax)
