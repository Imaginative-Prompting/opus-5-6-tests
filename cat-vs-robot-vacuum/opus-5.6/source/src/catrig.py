"""Cat rig: turns a handful of readable controls into bone transforms, then skins the mesh with dual quaternions. cm."""
import numpy as np
from numba import njit, prange
from catskel import *
def Rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def unit(v): return v/(np.linalg.norm(v)+1e-12)
def euler(yaw,pitch,roll): return Rz(yaw)@Ry(-pitch)@Rx(roll)      # pitch>0 nose up, yaw>0 left, roll>0 left side up
def align(a,b):
    """smallest rotation taking direction a to b"""
    a,b=unit(a),unit(b); v=np.cross(a,b); c=a@b
    if c<-0.99999: ax=unit(np.cross(a,[0,1,0.1])); return 2*np.outer(ax,ax)-np.eye(3)
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def frame2(d,pole):
    z=unit(d); y=unit(np.cross(z,pole)); return np.stack([np.cross(y,z),y,z],1)
def twobone(a,c,l1,l2,pole):
    d=c-a; L=np.linalg.norm(d); Lm=(l1+l2)*0.9985; ln=abs(l1-l2)*1.02
    if L>Lm: c=a+d*(Lm/L); L=Lm
    if L<ln: c=a+d*(ln/max(L,1e-6)); L=ln
    u=(c-a)/L; x=(l1*l1-l2*l2+L*L)/(2*L); h=np.sqrt(max(l1*l1-x*x,0)); p=pole-u*(pole@u); p=unit(p); return a+u*x+p*h, c
RH={n:HEADS[IDX[n]] for n in NAMES}
REST={n:TAILS[IDX[n]]-HEADS[IDX[n]] for n in NAMES}
def bone_rot(name,d,pole,restpole):
    """rotation that carries the bone's rest direction to d, keeping its bending plane on the pole side"""
    return frame2(d,pole)@frame2(REST[name],restpole).T
def hinge(d,ax): z=unit(d); y=unit(ax-z*(ax@z)); return np.stack([np.cross(y,z),y,z],1)
def limb(up,lo,du,dl,pole):
    """rotations of the two limb bones from the axis they actually bend about, so nothing twists when a leg folds past its rest direction"""
    ax=np.cross(du,dl); n=np.linalg.norm(ax)/(np.linalg.norm(du)*np.linalg.norm(dl)); ra=np.cross(REST[up],REST[lo]); pa=np.cross(du,pole); pa=pa if pa@ax>=0 or n<.05 else -pa; ax=unit(ax)*min(1,n/.2)+unit(pa)*max(0,1-n/.2) if n<.2 else ax
    return hinge(du,ax)@hinge(REST[up],ra).T,hinge(dl,ax)@hinge(REST[lo],ra).T
def bendpole(u,lat,s,out,back):
    """which way a knee (or elbow, back=True) points: hinges about the body's sideways axis, then opens outward by `out` degrees"""
    u=unit(u); p=np.cross(u,lat); p=-p if back else p; p=unit(p); o=unit(lat*s-u*(lat@u)*s); a=np.radians(out); return unit(p*np.cos(a)+o*np.sin(a))
SPW=np.array([0.32,0.30,0.24,0.14]); SBW=np.array([0.22,0.28,0.28,0.22])
FWD=np.array([1.,0,0])
DEF=dict(x=0,y=0,z=19.8,yaw=0,pitch=0,roll=0,arch=0,bend=0,twist=0,      # hips position and body shape. arch>0 = back up
    nyaw=0,npitch=0,                                                      # neck relative to the chest
    hyaw=0,hpitch=0,hroll=0,                                              # head relative to the heading (world stabilised)
    jaw=0,earL=0,earR=0,eflatL=0,eflatR=0,                                # ear>0 swivels back; eflat 0..1 presses flat
    lidu=.8,lidl=.8,pupil=.35,gx=0,gy=0,puff=0,puffb=0,snarl=0,wh=0,claw=0,
    tup=-10,tcurl=0,tside=0,tscurl=0,ttip=0,breath=0,stretch=0)
def solve(c,feet):
    """c: controls (degrees, cm). feet: {'LF','RF','LH','RH'} -> dict(p=ball position, yaw, fold, toe, mt, plant)"""
    g=lambda k: c.get(k,DEF[k]); r=np.radians; R=np.zeros((NB,3,3)); T=np.zeros((NB,3)); H={}
    def put(n,Rm,t): R[IDX[n]]=Rm; T[IDX[n]]=t
    yaw=r(g('yaw')); Rp=euler(yaw,r(g('pitch')+g('arch')*0.5),r(g('roll'))); hipc=np.array([g('x'),g('y'),g('z')]); HC0=np.array([0,0,HIP[2]])
    put('pelvis',Rp,hipc+Rp@(RH['pelvis']-HC0)); prev,Rprev='pelvis',Rp
    # the pelvis bone's joint to spine1 sits at S[1]
    for i in range(1,5):
        n=f'spine{i}'; t=T[IDX[prev]]+Rprev@(RH[n]-RH[prev]); Rn=Rprev@Rz(r(g('bend')*SBW[i-1]))@Ry(r(g('arch')*SPW[i-1]))@Rx(r(g('twist')*0.25)); put(n,Rn,t); prev,Rprev=n,Rn
    chest=Rprev; tc=T[IDX['spine4']]
    Rh=euler(yaw+r(g('hyaw')),r(g('hpitch')),r(g('hroll')))
    for i,(n,w) in enumerate((('neck1',0.62),('neck2',0.38))):
        t=T[IDX[prev]]+Rprev@(RH[n]-RH[prev]); Rn=Rprev@Rz(r(g('nyaw')*w))@Ry(-r(g('npitch')*w)); put(n,Rn,t); prev,Rprev=n,Rn
    th=T[IDX['neck2']]+Rprev@(RH['head']-RH['neck2']); put('head',Rh,th)
    Rjaw=Rh@Ry(r(g('jaw')-1.6)-JAW_OPEN); put('jaw',Rjaw,th+Rh@(RH['jaw']-RH['head']))
    for sd,s in (('L',1),('R',-1)):
        sw=g('ear'+sd); fl=g('eflat'+sd); b='ear'+sd; ax=unit(REST[b]); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); a=r(-s*sw*-1); Rs=np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
        Rl=Rx(-s*r(48*fl))@Ry(-r(38*fl)); put(b,Rh@Rl@Rs,th+Rh@(RH[b]-RH['head']+np.array([0,0,-0.55*fl])))
    # tail: base angle and curl along its length, in the pelvis frame
    prev,Rprev='pelvis',Rp; up=r(g('tup')); cu=r(g('tcurl')); si=r(g('tside')); sc=r(g('tscurl')); tp=r(g('ttip'))
    for i in range(NT):
        n=f'tail{i}'; t=T[IDX[prev]]+Rprev@(RH[n]-RH[prev]) if i else T[IDX['pelvis']]+Rp@(RH[n]-RH['pelvis']); u=i/(NT-1)
        dp=(up*0.60 if i==0 else up*0.25 if i==1 else up*0.15 if i==2 else 0)+cu/NT*(0.6+0.8*u)+tp*max(0,u-0.55)/1.6; dy=(si*0.5 if i==0 else si*0.3 if i==1 else si*0.2 if i==2 else 0)+sc/NT*(0.5+u)
        Rn=Rprev@Rz(dy)@Ry(dp); fl=c.get('floor',0.0)
        if fl is not None:
            d=Rn@REST[n]; lim=fl+1.55-0.05*i-t[2]
            if d[2]<lim: Ld=np.linalg.norm(d); hz=np.array([d[0],d[1],0]); hz=hz/(np.linalg.norm(hz)+1e-6) if np.linalg.norm(hz)>.05*Ld else unit(np.array([-np.cos(yaw),-np.sin(yaw),0])); dz=np.clip(lim,-.95*Ld,.95*Ld); Rn=align(d,hz*np.sqrt(Ld*Ld-dz*dz)+np.array([0,0,dz]))@Rn
        put(n,Rn,t); prev,Rprev=n,Rn
    info={}
    for leg in ('LF','RF','LH','RH'):
        s=1 if leg[0]=='L' else -1; sd=leg[0]; f=feet[leg]; ball=np.asarray(f['p'],float); Yf=Rz(r(f.get('yaw',g('yaw')))); fold=f.get('fold',0.0); tilt=f.get('tilt',0.0); gr=f.get('ground',Yf)
        if leg[1]=='F':
            # shoulder blade glides on the ribs: turns with the leg's reach and rises when the leg is loaded
            top0=tc+chest@(L(SCAP,s)-RH['spine4']); sh0=top0+chest@(np.array(L(SHO,s))-L(SCAP,s)); local=chest.T@(ball-sh0); restl=np.array(FBALL)-np.array(SHO)
            fx=local[0]-restl[0]; D=np.linalg.norm(ball-sh0); D0=np.linalg.norm(restl); sa=np.clip(-1.45*fx,-24,15)+f.get('scap',0); lift=np.clip((D0-D)*0.20,-1.4,1.35)+f.get('slift',0)
            Rs=chest@Ry(r(sa)); piv=np.array(L(SCAP,s))*0.6+np.array(L(SHO,s))*0.4; pw=tc+chest@(piv-RH['spine4']+np.array([np.clip(fx*0.10,-1.1,1.3),0,lift])); top=pw+Rs@(np.array(L(SCAP,s))-piv); sh=pw+Rs@(np.array(L(SHO,s))-piv)
            put('scap'+sd,Rs,top)
            v=sh-ball; vl=Yf.T@v; la=np.degrees(np.arctan2(vl[0],max(vl[2],2.0))); la0=np.degrees(np.arctan2(SHO[0]-FBALL[0],SHO[2]-FBALL[2]))
            auto=np.clip(0.75*(la-la0),-26,62) if f.get('plant',1)>0 else 0
            pa=auto*f.get('plant',1)+tilt+fold       # pitch of the metacarpus: + leans it forward over the toes, then folds the paw under
            Rpaw=gr@Ry(r(pa)); wr=ball+Rpaw@(np.array(WRI)-np.array(FBALL)); 
            pole=bendpole(wr-sh,chest[:,1],s,9+f.get('eout',0),True); el,wr2=twobone(sh,wr,LEN['hum'],LEN['rad'],pole)
            if np.linalg.norm(wr2-wr)>1e-6: ball=ball+(wr2-wr); wr=wr2
            Ra,Rb=limb('hum'+sd,'rad'+sd,el-sh,wr-el,-pole); put('hum'+sd,Ra,sh); put('rad'+sd,Rb,el)
            put('fpaw'+sd,Rpaw,wr); toe=f.get('toe',0.0)
            pl=f.get('plant',1); Rt=slerp(Rpaw@Ry(r(toe)),gr@Ry(r(toe)),np.clip(pl,0,1)); put('ftoe'+sd,Rt,ball); info[leg]=dict(ball=ball,root=sh,mid=el,end=wr)
        else:
            hip=T[IDX['pelvis']]+Rp@(np.array(L(HIP,s))-RH['pelvis']); v=hip-ball; vl=Yf.T@v; D=np.linalg.norm(v); D0=np.linalg.norm(np.array(HIP)-np.array(HBALL)); la=np.degrees(np.arctan2(vl[0],max(vl[2],2.0))); la0=np.degrees(np.arctan2(HIP[0]-HBALL[0],HIP[2]-HBALL[2]))
            ma=np.clip(1.12*(la-la0)-4.0*max(0,D0-D),-66,52); mw=f.get('mtw',1.0 if f.get('mt') is not None else 0.0)
            if mw>0: ma=ma*(1-mw)+f['mt']*mw
            ma=ma+tilt+fold; Rm=gr@Ry(r(ma)); hk=ball+Rm@(np.array(HOCK)-np.array(HBALL)); pole=bendpole(hk-hip,Rp[:,1],s,10+f.get('kout',0),False); kn,hk2=twobone(hip,hk,LEN['fem'],LEN['tib'],pole)
            if np.linalg.norm(hk2-hk)>1e-6: ball=ball+(hk2-hk); hk=hk2
            Ra,Rb=limb('fem'+sd,'tib'+sd,kn-hip,hk-kn,-pole); put('fem'+sd,Ra,hip); put('tib'+sd,Rb,kn); put('mt'+sd,Rm,hk); toe=f.get('toe',0.0); pl=f.get('plant',1)
            put('htoe'+sd,slerp(Rm@Ry(r(toe)),gr@Ry(r(toe)),np.clip(pl,0,1)),ball); info[leg]=dict(ball=ball,root=hip,mid=kn,end=hk)
    return R,T,info
def L(p,s): return np.array([p[0],p[1]*s,p[2]])
def slerp(A,B,t):
    if t<=0: return A
    if t>=1: return B
    M=A.T@B; ca=np.clip((np.trace(M)-1)/2,-1,1); a=np.arccos(ca)
    if a<1e-5: return A
    w=np.array([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]]); n=np.linalg.norm(w)
    if n<1e-8: return A if t<.5 else B
    w/=n; K=np.array([[0,-w[2],w[1]],[w[2],0,-w[0]],[-w[1],w[0],0]]); return A@(np.eye(3)+np.sin(a*t)*K+(1-np.cos(a*t))*K@K)
def quat(M):
    q=np.empty(4); t=np.trace(M)
    if t>0: s=np.sqrt(t+1)*2; q[:]=[s/4,(M[2,1]-M[1,2])/s,(M[0,2]-M[2,0])/s,(M[1,0]-M[0,1])/s]
    else:
        i=int(np.argmax(np.diag(M))); j,k=(i+1)%3,(i+2)%3; s=np.sqrt(max(1e-12,1+M[i,i]-M[j,j]-M[k,k]))*2; q[0]=(M[k,j]-M[j,k])/s; q[1+i]=s/4; q[1+j]=(M[j,i]+M[i,j])/s; q[1+k]=(M[k,i]+M[i,k])/s
    return q/np.linalg.norm(q)
def dualquats(R,T,heads=HEADS):
    Q=np.zeros((len(R),8))
    for b in range(len(R)):
        q=quat(R[b]); t=T[b]-R[b]@heads[b]; w,x,y,z=q; Q[b,:4]=q; Q[b,4:]=0.5*np.array([-t[0]*x-t[1]*y-t[2]*z, t[0]*w+t[1]*z-t[2]*y, -t[0]*z+t[1]*w+t[2]*x, t[0]*y-t[1]*x+t[2]*w])
    return Q
@njit(cache=True,fastmath=True,nogil=True)
def _dqs(V,WI,WV,Q,out):
    for v in range(V.shape[0]):
        q=np.zeros(8); b0=WI[v,0]
        for k in range(WI.shape[1]):
            w=WV[v,k]
            if w<=0: continue
            b=WI[v,k]; s=1.0 if (Q[b,0]*Q[b0,0]+Q[b,1]*Q[b0,1]+Q[b,2]*Q[b0,2]+Q[b,3]*Q[b0,3])>=0 else -1.0
            for j in range(8): q[j]+=s*w*Q[b,j]
        n=1/np.sqrt(q[0]**2+q[1]**2+q[2]**2+q[3]**2)
        for j in range(8): q[j]*=n
        w,x,y,z,a,b,c,d=q; px,py,pz=V[v]
        cx=y*pz-z*py+w*px; cy=z*px-x*pz+w*py; cz=x*py-y*px+w*pz
        out[v,0]=px+2*(y*cz-z*cy)+2*(w*b-x*a+y*d-z*c); out[v,1]=py+2*(z*cx-x*cz)+2*(w*c-y*a+z*b-x*d); out[v,2]=pz+2*(x*cy-y*cx)+2*(w*d-z*a+x*c-y*b)
def pack(W,k=6):
    I=np.argsort(-W,1)[:,:k].astype(np.int32); return I,np.take_along_axis(W,I,1).astype(np.float64)
def skin(V,WI,WV,R,T): out=np.empty_like(V); _dqs(V,WI,WV,dualquats(R,T),out); return out
class Mush:
    """delta mush: smooth the skinned surface, then put the rest-pose detail back. Keeps haunches and shoulders full in deep folds.
    Works on the body only (mask>0) and is single-threaded, so whole frames can run side by side."""
    def __init__(s,V,F,extra=None,it=45,mask=None):
        import scipy.sparse as sp
        n=len(V); mask=np.ones(n) if mask is None else mask; act=mask>.004; keep=np.unique(F[act[F].any(1)]); m=-np.ones(n,np.int64); m[keep]=np.arange(len(keep)); s.keep=keep; Fs=m[F[act[F].any(1)]]; k=len(keep); e=np.concatenate([Fs[:,[0,1]],Fs[:,[1,2]],Fs[:,[2,0]]])
        if extra is not None: x=m[extra]; e=np.concatenate([e,x[(x>=0).all(1)]])
        e=np.unique(np.sort(e,1),axis=0); A=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(k,k)).tocsr(); s.ip,s.ix=A.indptr.astype(np.int64),A.indices.astype(np.int64); B=sp.coo_matrix((np.ones(3*len(Fs)),(Fs.ravel(),np.repeat(np.arange(len(Fs)),3))),shape=(k,len(Fs))).tocsr(); s.fp,s.fx=B.indptr.astype(np.int64),B.indices.astype(np.int64)
        s.F=Fs.astype(np.int64); s.it=it; s.mask=mask[keep]; s.free=act[keep]; X=V[keep]; S=np.empty_like(X); _smooth(X.copy(),s.ip,s.ix,s.it,S,s.free); s.D=np.empty_like(X); _delta(X,S,s.F,s.fp,s.fx,s.ip,s.ix,s.D)
    def __call__(s,Y):
        X=Y[s.keep]; S=np.empty_like(X); _smooth(X.copy(),s.ip,s.ix,s.it,S,s.free); O=np.empty_like(X); _undelta(X,S,s.F,s.fp,s.fx,s.ip,s.ix,s.D,s.mask,O); Z=Y.copy(); Z[s.keep]=O; return Z
@njit(cache=True,fastmath=True,nogil=True)
def _smooth(A,ip,ix,it,B,free):
    B[:]=A
    for k in range(it):
        for v in range(A.shape[0]):
            if not free[v]: continue
            x=y=z=0.0; n=ip[v+1]-ip[v]
            for q in range(ip[v],ip[v+1]): j=ix[q]; x+=A[j,0]; y+=A[j,1]; z+=A[j,2]
            n=max(n,1); B[v,0]=0.35*A[v,0]+0.65*x/n; B[v,1]=0.35*A[v,1]+0.65*y/n; B[v,2]=0.35*A[v,2]+0.65*z/n
        A[:]=B
@njit(cache=True,fastmath=True,nogil=True)
def _fr(S,F,fp,fx,ip,ix,v):
    nx=ny=nz=0.0
    for q in range(fp[v],fp[v+1]):
        a,b,c=F[fx[q]]; ux=S[b]-S[a]; vx=S[c]-S[a]; nx+=ux[1]*vx[2]-ux[2]*vx[1]; ny+=ux[2]*vx[0]-ux[0]*vx[2]; nz+=ux[0]*vx[1]-ux[1]*vx[0]
    l=1/(np.sqrt(nx*nx+ny*ny+nz*nz)+1e-12); nx*=l; ny*=l; nz*=l; j=ix[ip[v]]; tx,ty,tz=S[j,0]-S[v,0],S[j,1]-S[v,1],S[j,2]-S[v,2]; d=tx*nx+ty*ny+tz*nz; tx-=d*nx; ty-=d*ny; tz-=d*nz
    l=1/(np.sqrt(tx*tx+ty*ty+tz*tz)+1e-12); tx*=l; ty*=l; tz*=l; return nx,ny,nz,tx,ty,tz,ny*tz-nz*ty,nz*tx-nx*tz,nx*ty-ny*tx
@njit(cache=True,fastmath=True,nogil=True)
def _delta(V,S,F,fp,fx,ip,ix,D):
    for v in range(V.shape[0]):
        a=_fr(S,F,fp,fx,ip,ix,v); x,y,z=V[v,0]-S[v,0],V[v,1]-S[v,1],V[v,2]-S[v,2]; D[v,0]=x*a[0]+y*a[1]+z*a[2]; D[v,1]=x*a[3]+y*a[4]+z*a[5]; D[v,2]=x*a[6]+y*a[7]+z*a[8]
@njit(cache=True,fastmath=True,nogil=True)
def _undelta(X,S,F,fp,fx,ip,ix,D,m,O):
    for v in range(X.shape[0]):
        a=_fr(S,F,fp,fx,ip,ix,v); d=D[v]; w=m[v]
        for k in range(3): O[v,k]=(1-w)*X[v,k]+w*(S[v,k]+d[0]*a[k]+d[1]*a[3+k]+d[2]*a[6+k])
def seam_edges(V,ih):
    from scipy.spatial import cKDTree
    b=np.where(~ih)[0]; h=np.where(ih)[0]; d,n=cKDTree(V[b]).query(V[h],distance_upper_bound=0.3); ok=np.isfinite(d); return np.stack([h[ok],b[n[ok]]],1)
class Cat:
    def __init__(s,path='data/cat_skin.npz'):
        d=np.load(path); s.V,s.F,s.W,s.ih=d['V'],d['F'].astype(np.int64),d['W'],d['ishead']; s.WI,s.WV=pack(s.W)
        hw=s.W[:,IDX['head']]+s.W[:,IDX['jaw']]; x=np.clip((s.V[:,0]-NECK[2][0]+.4)/3.0,0,1); m=1-np.clip(hw*1.2,0,1)*x; s.mask=np.where(s.V[:,2]<4.5,np.clip((s.V[:,2]-2)/2.5,0,1),1.0)*m; s.mush=Mush(s.V,s.F,seam_edges(s.V,s.ih),45,s.mask)
    def deform(s,R,T,V=None): return s.mush(skin(s.V if V is None else V,s.WI,s.WV,R,T))
def stand(): return {'LF':dict(p=L(FBALL,1)),'RF':dict(p=L(FBALL,-1)),'LH':dict(p=L(HBALL,1)),'RH':dict(p=L(HBALL,-1))}
if __name__=='__main__':
    import raster; from PIL import Image; import catparts as cp, time
    cat=Cat(); V,F=cat.V,cat.F; parts=cp.build(); col=dict(ear=(.85,.55,.4),lid=(.62,.42,.30),tooth=(.97,.95,.88),pad=(.95,.6,.55),claw=(.9,.88,.8),nose=(.9,.5,.45),tongue=(.9,.42,.42))
    def meshes(c,feet):
        R,T,info=solve(c,feet); M=[(cat.deform(R,T),F,(.88,.62,.38))]
        for n,(v,f,b,m,e) in parts.items(): i=IDX[b]; M.append(((v-HEADS[i])@R[i].T+T[i],f,col[m]))
        for s in (1,-1):
            _,fw,r_,u=cp.eyeframe(s); c0,er=cp.eyecenter(s); v,f=cp.sphere(c0,(er,)*3,np.stack([r_,u,fw],1),30,20); q=(v-c0)/er; ang=np.arccos(np.clip(q@fw,-1,1)); cc=np.where((ang<0.80)[:,None],(.62,.72,.25),(.92,.9,.85)); cc[ang<.35]=(.03,.03,.03); i=IDX['head']; M.append(((v-HEADS[i])@R[i].T+T[i],f,cc))
        return M
    def foot(leg,dx=0,dy=0,dz=0,**k): b=stand()[leg]['p']+np.array([dx,dy,dz]); return dict(p=b,**k)
    ims=[]
    tests=[({},stand()),                                                                                    # neutral, mouth closed
      (dict(z=18.8,pitch=-2),dict(LF=foot('LF',7),RF=foot('RF',-6,plant=1),LH=foot('LH',-8),RH=foot('RH',5,0,2.2,fold=20,plant=0))),   # walk
      (dict(z=24.5,arch=95,pitch=0,tup=120,tcurl=-60,npitch=10,hpitch=-8,jaw=30,eflatL=1,eflatR=1),dict(LF=foot('LF',-9),RF=foot('RF',-9),LH=foot('LH',4),RH=foot('RH',4))),   # halloween
      (dict(z=9.5,arch=18,pitch=2,npitch=-8,hpitch=0,tup=-14),dict(LF=foot('LF',2),RF=foot('RF',0),LH=foot('LH',5),RH=foot('RH',4))),   # crouch
      (dict(z=7.2,pitch=42,arch=22,npitch=22,hpitch=0,tup=-52,tcurl=20,tscurl=60),dict(LF=foot('LF',-9.5,-.9),RF=foot('RF',-9.5,.9),LH=foot('LH',8.5,2,mt=-68),RH=foot('RH',8.5,-2,mt=-68))),   # sit
      (dict(z=30,pitch=12,arch=-22,npitch=-4,hpitch=4,tup=10),dict(LF=foot('LF',12,0,13,plant=0,fold=10),RF=foot('RF',9,0,12,plant=0,fold=30),LH=foot('LH',-15,0,8,plant=0,mt=60,toe=30),RH=foot('RH',-14,0,7,plant=0,mt=60,toe=30)))]
    for c,f in tests: ims.append(raster.render(meshes(c,f),(4,-150,22),(4,0,16),fov=32,W=630,H=430,light=(.3,-.6,.8)))
    for c,f in tests[2:5]: ims.append(raster.render(meshes(c,f),(95,-70,30),(10,0,14),fov=32,W=630,H=430,light=(.5,-.5,.8)))
    Image.fromarray(raster.grid(ims,3)).save('test/rig.png')
    c0=hs(HC+[0.6,0,1.0]); M=meshes(dict(lidu=1,lidl=1),stand()); h=[raster.render(M,c0+np.array(e),c0,fov=15,W=630,H=560,light=l) for e,l in (((60,0,2),(.6,-.4,.8)),((42,-42,6),(.5,-.6,.8)),((0,-60,2),(.2,-.7,.7)))]
    Image.fromarray(raster.grid(h,3)).save('test/cat_p2.png')
