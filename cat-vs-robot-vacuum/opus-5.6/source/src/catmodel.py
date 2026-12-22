"""Builds the cat's skin: anatomical volumes -> signed distance field -> mesh + skin weights. Units cm in here, metres on export."""
import numpy as np, sys, time
from numba import njit, prange
import scipy.sparse as sp
from scipy.spatial import cKDTree
class _M:
    def __getattr__(s,n): from skimage import measure as m; return getattr(m,n)
measure=_M()
from catskel import *

ELL,CONE=0,1
P=[]  # primitive rows: type,op(0 add,1 sub),k, a(3), b(3) or radii(3), ra, rb, R(9), group
GROUPS={}
def grp(n): return GROUPS.setdefault(n,len(GROUPS))
def rot(axis,deg):
    a=np.radians(deg); c,s=np.cos(a),np.sin(a)
    return {'x':np.array([[1,0,0],[0,c,-s],[0,s,c]]),'y':np.array([[c,0,s],[0,1,0],[-s,0,c]]),'z':np.array([[c,-s,0],[s,c,0],[0,0,1]])}[axis]
def frame(d):
    d=np.asarray(d,float); d/=np.linalg.norm(d); u=np.cross([0,1,0],d); u/=np.linalg.norm(u); v=np.cross(d,u); return np.stack([u,v,d],1)  # columns: x',y',z'(=d)
def ell(g,c,r,k=1.5,R=None,op=0): P.append([ELL,op,k,*c,*r,0,0,*(np.eye(3) if R is None else np.asarray(R)).ravel(),grp(g)])
def cone(g,a,b,ra,rb,k=1.5,op=0): P.append([CONE,op,k,*a,*b,ra,rb,*np.eye(3).ravel(),grp(g)])
def both(f):
    for sd,s in (('L',1),('R',-1)): f(sd,s)
def H(p): return tuple(HC+np.asarray(p,float))

# ---------- trunk ----------
ell('trunk',(20.6,0,18.7),(8.6,4.25,6.0),2.5,rot('y',4))
ell('trunk',(12.0,0,18.95),(8.6,4.1,5.0),2.5,rot('y',3))
ell('trunk',(4.8,0,19.9),(6.0,3.65,4.1),2.5,rot('y',-4))
ell('trunk',(-0.9,0,19.7),(4.6,3.8,4.3),2.0)
for i in range(5): cone('trunk',(S[i][0],0,S[i][2]-2.2),(S[i+1][0],0,S[i+1][2]-2.2),2.6,2.6,1.6)
ell('trunk',(26.6,0,17.4),(3.0,3.2,3.9),2.2)
# neck
cone('neck',(25.0,0,19.7),(32.2,0,24.0),4.60,3.75,2.6)
cone('neck',(23.6,0,21.2),(31.9,0,25.1),3.10,2.95,2.2)
ell('trunk',(22.4,0,20.9),(4.9,3.5,3.5),2.4)
# ---------- tail ----------
for i in range(NT): cone('tail',TAIL[i],TAIL[i+1],1.40-0.058*i,1.40-0.058*(i+1),0.06 if i else 2.2)
# ---------- legs ----------
def legs(sd,s):
    m=lambda p:L(p,s)
    ell('fem'+sd,m((-1.0,2.7,19.7)),(3.9,2.2,3.5),1.8)
    ell('fem'+sd,m((1.6,3.35,15.9)),(3.0,2.0,5.6),1.6,frame(np.subtract(HIP,KNEE)))
    ell('fem'+sd,m((-1.7,3.15,15.7)),(2.1,1.6,4.8),1.6,rot('y',-14))
    ell('tib'+sd,m((4.2,3.6,12.4)),(2.0,1.75,2.1),1.4)
    cone('tib'+sd,m((3.6,3.55,12.0)),m((-2.6,3.25,7.7)),2.05,1.05,1.3)
    cone('mt'+sd,m((-3.75,3.2,7.0)),m((-2.3,3.2,2.2)),1.02,0.98,0.7)
    ell('htoe'+sd,m((-1.0,3.2,1.35)),(2.0,1.45,1.12),0.7)
    for j,(o,x) in enumerate(((-1.08,0.55),(-0.38,1.1),(0.38,1.1),(1.08,0.55))): ell('htoe'+sd,m((x-0.1,3.2+o,0.98)),(1.15,0.53,0.86),0.28)
    ell('scap'+sd,m((25.1,2.85,20.1)),(2.8,1.55,4.3),2.6,frame(np.subtract(SCAP,SHO)))
    cone('hum'+sd,m((26.4,3.3,18.0)),m((22.9,3.75,12.0)),2.45,1.7,1.7)
    ell('hum'+sd,m((22.4,3.3,15.2)),(2.2,1.45,3.3),1.5,rot('y',22))
    cone('rad'+sd,m((22.75,3.75,11.7)),m((23.5,3.42,4.0)),1.7,1.08,1.0)
    cone('fpaw'+sd,m((23.6,3.4,3.5)),m((24.3,3.4,1.9)),1.12,1.18,0.8)
    ell('ftoe'+sd,m((25.0,3.4,1.42)),(1.75,1.62,1.2),0.7)
    for j,(o,x) in enumerate(((-1.2,26.0),(-0.42,26.65),(0.42,26.65),(1.2,26.0))): ell('ftoe'+sd,m((x-0.05,3.4+o,1.02)),(1.15,0.57,0.9),0.28)
both(legs)
# ---------- head (head-local coordinates) ----------
def Rj(p,ang):  # rotate about the jaw hinge (y axis); positive opens the mouth
    q=np.asarray(p,float)-TMJ; c,s=np.cos(ang),np.sin(ang); return TMJ+np.array([q[0]*c+q[2]*s,q[1],-q[0]*s+q[2]*c])
ell('head',H((-0.7,0,0.95)),(3.75,3.2,2.75),1.0)
ell('head',H((0.9,0,1.35)),(2.35,2.55,1.95),1.0)
both(lambda sd,s: ell('head',H((0.75,2.05*s,-0.55)),(2.35,1.65,1.85),1.0))
both(lambda sd,s: ell('head',H((-0.5,2.42*s,-1.25)),(2.15,1.58,1.8),1.0))
cone('head',H((1.3,0,0.75)),H((3.95,0,-0.80)),1.45,0.66,0.9)
both(lambda sd,s: ell('head',H((3.50,0.70*s,-1.50)),(1.10,0.84,0.80),0.42))
ell('head',H((2.4,0,-1.35)),(1.9,1.75,1.0),0.8)
both(lambda sd,s: ell('head',H((1.75,1.70*s,1.50)),(1.0,1.2,0.55),1.0,rot('x',-14*s)))
cone('head',H((-3.0,0,0.0)),H((-1.5,0,0.3)),2.7,3.0,1.5)
# jaw, modelled open
jw=lambda p:H(Rj(p,JAW_OPEN)); RJ=rot('y',np.degrees(JAW_OPEN))
ell('jaw',jw((2.98,0,-2.55)),(1.06,0.86,0.62),0.6,RJ)
both(lambda sd,s: cone('jaw',jw((2.9,0.45*s,-2.60)),jw((-0.6,1.9*s,-1.95)),0.66,1.1,0.8))
ell('jaw',jw((1.4,0,-2.55)),(1.9,1.35,0.6),0.8,RJ)
cone('neck',H((0.1,0,-1.75)),H((-3.6,0,-2.0)),1.75,3.05,1.6)
# sockets and mouth
EYE=np.array([2.27,1.82,0.48]); ER=1.02
both(lambda sd,s: ell('head',H(EYE*np.array([1,s,1])),(ER+0.13,)*3,0.85))      # lids of flesh: the face flows over the eyeball
CUT=2
def eyeR(s):
    n=lambda v: np.asarray(v,float)/np.linalg.norm(v)
    f=n([1,0.235*s,0.055]); r=n(np.cross([0,0,1.0],f))*(1 if s>0 else -1); u=np.cross(f,r)*(1 if s>0 else -1); u=u if u[2]>0 else -u; t=np.radians(13.0); return np.stack([r*np.cos(t)+u*np.sin(t),u*np.cos(t)-r*np.sin(t),f],1)
both(lambda sd,s: ell('head',H(EYE*np.array([1,s,1])),(np.radians(61),np.radians(50),np.radians(42)),0.10,eyeR(s),2))
def scaled(P):
    A=np.array(P,np.float64)
    for r in A:
        g=[k for k,v in GROUPS.items() if v==int(r[20])][0]
        if g in ('head','jaw'):
            r[3:6]=HEAD0+(r[3:6]-HEAD0)*HS; r[2]*=HS
            if r[1]==2: pass
            elif r[0]==ELL: r[6:9]*=HS
            else: r[6:9]=HEAD0+(r[6:9]-HEAD0)*HS; r[9:11]*=HS
    return A
PR=scaled(P)

@njit(cache=True,fastmath=True)
def prim(row,x,y,z):
    if row[0]==0.0:
        dx=x-row[3]; dy=y-row[4]; dz=z-row[5]
        px=row[11]*dx+row[14]*dy+row[17]*dz; py=row[12]*dx+row[15]*dy+row[18]*dz; pz=row[13]*dx+row[16]*dy+row[19]*dz
        a=px/row[6]; b=py/row[7]; c=pz/row[8]; k0=np.sqrt(a*a+b*b+c*c)
        a/=row[6]; b/=row[7]; c/=row[8]; k1=np.sqrt(a*a+b*b+c*c)
        if k1<1e-9: return -min(row[6],row[7],row[8])
        return k0*(k0-1.0)/k1
    ax,ay,az=row[3],row[4],row[5]; bx,by,bz=row[6]-ax,row[7]-ay,row[8]-az; r1,r2=row[9],row[10]
    l2=bx*bx+by*by+bz*bz; rr=r1-r2; a2=l2-rr*rr; il2=1.0/l2
    px,py,pz=x-ax,y-ay,z-az; yy=px*bx+py*by+pz*bz; zz=yy-l2
    qx,qy,qz=px*l2-bx*yy,py*l2-by*yy,pz*l2-bz*yy; x2=qx*qx+qy*qy+qz*qz; y2=yy*yy*l2; z2=zz*zz*l2
    k=np.sign(rr)*rr*rr*x2
    if np.sign(zz)*a2*z2>k: return np.sqrt(x2+z2)*il2-r2
    if np.sign(yy)*a2*y2<k: return np.sqrt(x2+y2)*il2-r1
    return (np.sqrt(x2*a2*il2)+yy*rr)*il2-r1

@njit(cache=True,fastmath=True)
def smin(a,b,k):
    h=max(k-abs(a-b),0.0)/k; return min(a,b)-h*h*k*0.25

@njit(cache=True,fastmath=True)
def mouthcut(x,y,z,hc,tmj,lip,jo):
    # wedge between the upper lip plane and the opened lower lip plane, in front of the mouth corners
    lx=x-hc[0]-tmj[0]; lz=z-hc[2]-tmj[2]; ly=y-hc[1]
    r=np.sqrt(lx*lx+lz*lz); a=np.arctan2(lz,lx)
    al=abs(ly); up=lip-0.012+0.040*np.exp(-(ly/0.26)**2)-0.050*np.exp(-((al-0.80)/0.50)**2)+0.035*min(1.0,max(0.0,(al-1.5)/0.7)); lo=lip-jo+0.012
    corner=3.05+0.10*ly*ly
    d=max((a-up)*r,(lo-a)*r); d=max(d,corner-r)
    return d

@njit(cache=True,fastmath=True)
def full(PR,x,y,z,hc,tmj,lip,jo,h0=np.array([HEAD0[0],HEAD0[1],HEAD0[2]]),hs_=HS):
    d=1e9
    for i in range(PR.shape[0]):
        r=PR[i]
        if r[1]==0.0: d=smin(d,prim(r,x,y,z),r[2])
    for i in range(PR.shape[0]):
        r=PR[i]
        if r[1]==1.0: d=-smin(-d,prim(r,x,y,z),r[2])
    for i in range(PR.shape[0]):
        r=PR[i]
        if r[1]==2.0:
            dx,dy,dz=x-r[3],y-r[4],z-r[5]; l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-9
            if l<3.5:
                a=(r[11]*dx+r[14]*dy+r[17]*dz)/l; b=(r[12]*dx+r[15]*dy+r[18]*dz)/l; c=(r[13]*dx+r[16]*dy+r[19]*dz)/l
                az=np.arcsin(max(-1.0,min(1.0,a))); el=np.arctan2(b,c); e=el/(r[7] if el>0 else r[8]); g=(abs(az/r[6])**2.3+abs(e)**2.3)**(1/2.3)-1.0; d=-smin(-d,min(g*l*0.8,l-ER*HS*1.035),r[2])
    if x>hc[0]-3: 
        m=hs_*mouthcut(h0[0]+(x-h0[0])/hs_,h0[1]+(y-h0[1])/hs_,h0[2]+(z-h0[2])/hs_,hc,tmj,lip,jo); d=-smin(-d,m,0.16)
    return d

@njit(parallel=True,cache=True,fastmath=True)
def sample(PR,org,h,nx,ny,nz,hc,tmj,lip,jo):
    out=np.empty((nx,ny,nz),np.float32)
    for i in prange(nx):
        for j in range(ny):
            for k in range(nz): out[i,j,k]=full(PR,org[0]+i*h,org[1]+j*h,org[2]+k*h,hc,tmj,lip,jo)
    return out

@njit(parallel=True,cache=True)
def groupdist(PR,V,ng):
    out=np.full((V.shape[0],ng),1e6)
    for v in prange(V.shape[0]):
        for i in range(PR.shape[0]):
            r=PR[i]
            if r[1]==0.0:
                g=int(r[20]); d=prim(r,V[v,0],V[v,1],V[v,2])
                if d<out[v,g]: out[v,g]=d
    return out

def march(lo,hi,h):
    lo=np.asarray(lo,float); n=np.ceil((np.asarray(hi)-lo)/h).astype(int)+1
    vol=sample(PR,lo,h,*n,HC,TMJ,LIP_SLOPE,JAW_OPEN)
    v,f,_,_=measure.marching_cubes(vol,0.0,spacing=(h,)*3); return v+lo,f.astype(np.int64)

def adjacency(nv,F):
    i=np.concatenate([F[:,0],F[:,1],F[:,2],F[:,1],F[:,2],F[:,0]]); j=np.concatenate([F[:,1],F[:,2],F[:,0],F[:,0],F[:,1],F[:,2]])
    A=sp.coo_matrix((np.ones(len(i)),(i,j)),shape=(nv,nv)).tocsr(); A.data[:]=1; return A

def smoothv(V,F,it=2,lam=0.5,mu=-0.52,mask=None):
    A=adjacency(len(V),F); d=1/np.maximum(np.asarray(A.sum(1)).ravel(),1); V=V.copy()
    for _ in range(it):
        for l in (lam,mu):
            dv=(A@V)*d[:,None]-V; V+=l*dv if mask is None else l*dv*mask[:,None]
    return V

def compact(V,F):
    u=np.unique(F); m=-np.ones(len(V),int); m[u]=np.arange(len(u)); return V[u],m[F]

def biggest(V,F):
    n,lab=sp.csgraph.connected_components(adjacency(len(V),F)); c=np.bincount(lab); k=np.argmax(c); return compact(V,F[lab[F[:,0]]==k])

def build(hb=0.22,hh=0.09):
    t=time.time()
    Vb,Fb=march((-38,-8.5,-0.6),(32,8.5,28.5),hb); Vh,Fh=march((28.3,-7.2,14.8),(44.6,7.2,33.8),hh)
    Vb,Fb=biggest(smoothv(Vb,Fb,3),Fb); Vh,Fh=smoothv(Vh,Fh,4),Fh
    # the open cut faces of the two boxes: split where both exist, along a plane across the neck
    ax=np.array(NECK[2])-np.array(NECK[1]); ax/=np.linalg.norm(ax); c=np.array(NECK[1])+ax*1.4
    sb=(Vb-c)@ax; sh=(Vh-c)@ax
    Fb=Fb[(sb[Fb].max(1)<0.75)|(Vb[Fb][:,:,0].max(1)<25.5)]; Fh=Fh[sh[Fh].min(1)>-0.75]
    Vb,Fb=compact(Vb,Fb); Vh,Fh=compact(Vh,Fh); Vh,Fh=biggest(Vh,Fh)
    V=np.concatenate([Vb,Vh]); F=np.concatenate([Fb,Fh+len(Vb)]); ishead=np.arange(len(V))>=len(Vb)
    print('mesh',V.shape,F.shape,'head',ishead.sum(),round(time.time()-t,1),'s'); return V,F,ishead

def ramp(x,c):
    """linear hat weights of x on sorted centres c"""
    W=np.zeros((len(x),len(c))); i=np.clip(np.searchsorted(c,x)-1,0,len(c)-2); u=np.clip((x-np.array(c)[i])/(np.array(c)[i+1]-np.array(c)[i]),0,1); u=u*u*(3-2*u)
    W[np.arange(len(x)),i]=1-u; W[np.arange(len(x)),i+1]=u; return W

def weights(V,F,ishead,diff=0.55):
    gd=groupdist(PR,V,len(GROUPS)); names=list(GROUPS); W=np.zeros((len(V),NB))
    tau=0.30; g=np.exp(-np.clip(gd-gd.min(1)[:,None],0,30)/tau); g/=g.sum(1)[:,None]
    G={n:g[:,i] for i,n in enumerate(names)}
    # trunk + neck + head follow one continuous chain measured along the spine
    axis=G['trunk']+G['neck']+G['head']
    pts=np.array([(-1.0,0,21),(5.8,0,21),(11.5,0,21),(17,0,20.5),(23.0,0,19.8),(28.3,0,21.3),(30.8,0,22.9),(33.6,0,24.8)])
    seg=np.linalg.norm(np.diff(pts,axis=0),axis=1); cum=np.concatenate([[0],np.cumsum(seg)])
    best=np.full(len(V),1e9); s=np.zeros(len(V))
    for i in range(len(pts)-1):
        a,b=pts[i],pts[i+1]; d=b-a; u=((V-a)@d)/(d@d); lo=-9 if i==0 else 0; hi=9 if i==len(pts)-2 else 1; uc=np.clip(u,lo,hi); q=a+uc[:,None]*d; dd=np.linalg.norm(V-q,axis=1)
        m=dd<best; best[m]=dd[m]; s[m]=cum[i]+uc[m]*seg[i]
    C=ramp(s,cum); chain=['pelvis','spine1','spine2','spine3','spine4','neck1','neck2','head']
    for i,n in enumerate(chain): W[:,IDX[n]]+=axis*C[:,i]
    W[:,IDX['jaw']]+=G['jaw']
    # the mouth: above the lip plane is skull, below is jaw, graded only behind the mouth corners
    q=(HEAD0+(V-HEAD0)/HS)-HC-TMJ; r=np.hypot(q[:,0],q[:,2]); a=np.arctan2(q[:,2],q[:,0]); mid=LIP_SLOPE-JAW_OPEN/2; front=ishead&(q[:,0]>0.2)&(a<1.2)
    j=1/(1+np.exp((a-mid)/np.clip(0.30-0.09*r,0.035,0.3))); fr=np.clip((r-0.6)/1.4,0,1); fr=fr*fr*(3-2*fr); below=np.clip((q[:,0]+0.2)/1.5,0,1)
    jj=j*fr*below*front
    W[front]*= (1-jj[front])[:,None]*0+1
    tot=W[:,IDX['jaw']]+W[:,IDX['head']]+W[:,IDX['neck2']]+W[:,IDX['neck1']]
    sel=front&(r>1.2); keep=(W[:,IDX['neck2']]+W[:,IDX['neck1']])
    W[sel,IDX['jaw']]=jj[sel]*(1-keep[sel]); W[sel,IDX['head']]=(1-jj[sel])*(1-keep[sel])
    Ct=[(TAIL[i][0]+TAIL[i+1][0])/2 for i in range(NT)]; T=ramp(-V[:,0],[-c for c in Ct])
    for i in range(NT): W[:,IDX[f'tail{i}']]+=G['tail']*T[:,i]
    for sd in 'LR':
        for n in ('scap','hum','rad','fpaw','ftoe','fem','tib','mt','htoe'): W[:,IDX[n+sd]]+=G[n+sd]
    for sd in 'LR': q_=W[:,IDX['scap'+sd]]*.38; W[:,IDX['scap'+sd]]-=q_; W[:,IDX['spine4']]+=q_       # the skin slides over the blade
    W/=W.sum(1)[:,None]
    # spread along the surface (heat flow), so joints bend softly but legs never pull each other
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); e=np.unique(np.sort(e,1),axis=0); tree=cKDTree(V[~ishead]); hv=np.where(ishead)[0]; bi=np.where(~ishead)[0]
    d,n=tree.query(V[hv],distance_upper_bound=0.35); ok=np.isfinite(d); e=np.concatenate([e,np.stack([hv[ok],bi[n[ok]]],1)])
    le=np.linalg.norm(V[e[:,0]]-V[e[:,1]],axis=1)+0.02; w=1/le**2
    A=sp.coo_matrix((np.r_[w,w],(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(len(V),)*2).tocsr(); deg=np.asarray(A.sum(1)).ravel(); nn=np.asarray((A>0).sum(1)).ravel()
    Lp=sp.diags(deg/nn)-sp.diags(1/nn)@A
    t=np.where(ishead,0.10,diff); Tm=np.where(V[:,2]<5,0.18,1.0)*t
    W0=W.copy(); X=W.copy()
    M=(sp.identity(len(V))+sp.diags(Tm*3)@Lp).tocsr(); D=1/M.diagonal(); OFF=M-sp.diags(M.diagonal())
    for _ in range(220): X=D[:,None]*(W0-OFF@X)
    X[X<0.004]=0
    # keep the 6 strongest
    o=np.argsort(-X,1)[:,6:]; np.put_along_axis(X,o,0,1); X/=X.sum(1)[:,None]; return X

if __name__=='__main__':
    V,F,ih=build(); W=weights(V,F,ih); np.savez('data/cat_skin.npz',V=V,F=F,W=W,ishead=ih); print('weights ok',(W>0).sum(1).max())
    import raster; from PIL import Image
    c=(.85,.62,.42); M=[(V,F,c)]; ims=[]
    ims.append(raster.render(M,(5,-140,22),(5,0,14),fov=32,W=950,H=520)); ims.append(raster.render(M,(140,0,24),(20,0,15),fov=16,W=950,H=520,light=(.6,-.4,.8)))
    ims.append(raster.render(M,(95,-80,45),(8,0,14),fov=30,W=950,H=520,light=(.5,-.5,.8))); ims.append(raster.render(M,(5,-.1,170),(5,0,14),fov=26,W=950,H=520,light=(0,-.4,.8),up=(0,1,0)))
    Image.fromarray(raster.grid(ims,2)).save('test/cat_a.png')
    c0=hs(HC); h=[]
    for e,l in (((60,0,2),(.6,-.4,.8)),((42,-42,6),(.5,-.6,.8)),((0,-60,2),(.2,-.7,.7)),((45,-25,-22),(.5,-.4,-.3)),((45,0,42),(.5,-.4,.8)),((30,-50,25),(.3,-.6,.8))): h.append(raster.render(M,c0+np.array(e),c0+np.array([0,0,-.2]),fov=14,W=630,H=520,light=l))
    Image.fromarray(raster.grid(h,3)).save('test/cat_h.png')
