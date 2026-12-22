# Quick clay renderer (numba z-buffer) from any photo's solved camera, to judge the sculpt next to the photo.
import json, numpy as np, cv2, numba as nb
from numba import njit, prange
G=None
def camera(ph):
    global G
    if G is None: G=json.load(open('work/face3d.json'))
    return np.array(G['cam'][ph])
def rot(r):
    c,s=np.cos(r),np.sin(r); Rx=np.array([[1,0,0],[0,c[0],-s[0]],[0,s[0],c[0]]]); Ry=np.array([[c[1],0,s[1]],[0,1,0],[-s[1],0,c[1]]]); Rz=np.array([[c[2],-s[2],0],[s[2],c[2],0],[0,0,1]]); return Rz@Rx@Ry
def project(c,V,D=6000.):
    R=rot(c[:3]); q=V@R.T; f=np.exp(c[3])/(1-q[:,2]/D); return np.stack([q[:,0]*f+c[4]*100,-q[:,1]*f+c[5]*100,q[:,2]],1),R
@njit(parallel=True,fastmath=True,cache=True)
def _ras(P,N,C,T,W,H):
    nb_=16; Z=np.full((H,W),-1e9,np.float32); NB=np.zeros((H,W,3),np.float32); CB=np.zeros((H,W,3),np.float32)
    for b in prange(nb_):
        y0=b*H//nb_; y1=(b+1)*H//nb_
        for t in range(len(T)):
            a,q,c=T[t]; ax,ay,bx,by,cx,cy=P[a,0],P[a,1],P[q,0],P[q,1],P[c,0],P[c,1]
            mny=min(ay,by,cy); mxy=max(ay,by,cy)
            if mxy<y0 or mny>=y1: continue
            ar=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
            if ar>=-1e-9: continue   # back face (image y down)
            for y in range(max(int(np.ceil(mny)),y0),min(int(mxy)+1,y1)):
                for x in range(max(int(np.ceil(min(ax,bx,cx))),0),min(int(max(ax,bx,cx))+1,W)):
                    w1=((x-ax)*(cy-ay)-(y-ay)*(cx-ax))/ar; w2=((bx-ax)*(y-ay)-(by-ay)*(x-ax))/ar; w0=1-w1-w2
                    if w0<-1e-6 or w1<-1e-6 or w2<-1e-6: continue
                    z=w0*P[a,2]+w1*P[q,2]+w2*P[c,2]
                    if z>Z[y,x]:
                        Z[y,x]=z
                        for k in range(3): NB[y,x,k]=w0*N[a,k]+w1*N[q,k]+w2*N[c,k]; CB[y,x,k]=w0*C[a,k]+w1*C[q,k]+w2*C[c,k]
    return Z,NB,CB
def tri(Q): return np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]).astype(np.int32)
def clay(parts,cam,crop,scale=1.,ss=1,lights=None,bg=(200,205,210),spec=.25):
    # parts: list of (V,Q or T,color or per-vertex colors)
    from sdf import vnormals
    x0,y0,x1,y1=crop; W,H=int((x1-x0)*scale*ss),int((y1-y0)*scale*ss); Ps=[];Ns=[];Cs=[];Ts=[];o=0; R=None
    for V,Q,col in parts:
        V=np.asarray(V,float); p,R=project(cam,V); p[:,0]=(p[:,0]-x0)*scale*ss; p[:,1]=(p[:,1]-y0)*scale*ss
        if Q.shape[1]==4: N=vnormals(V,Q.astype(np.int32)); T=tri(Q)
        else: T=Q.astype(np.int32); N=vnormals(V,np.concatenate([T,T[:,2:]],1).astype(np.int32))
        C=np.broadcast_to(np.array(col,float),(len(V),3)); Ps.append(p);Ns.append(N@R.T);Cs.append(C);Ts.append(T+o);o+=len(V)
    Z,NB,CB=_ras(np.concatenate(Ps),np.concatenate(Ns),np.concatenate(Cs).copy(),np.concatenate(Ts).astype(np.int32),W,H)
    m=Z>-1e8; n=NB/(np.linalg.norm(NB,axis=2,keepdims=True)+1e-9); lights=lights or [((-.45,.55,.7),(1.0,.97,.92),.85),((.8,.15,.45),(.8,.88,1.),.35),((0,-.7,.5),(1,.9,.8),.12)]
    col=np.zeros((H,W,3)); 
    for d,c,a in lights:
        d=np.array(d)/np.linalg.norm(d); l=np.clip((n@d+.12)/1.12,0,1); hv=d+np.array([0,0,1]); hv/=np.linalg.norm(hv); s=np.clip(n@hv,0,1)**38
        col+=a*(l[...,None]*CB+spec*s[...,None])*np.array(c)
    col+=.16*CB*(0.6+.4*n[...,1:2]); col=np.clip(col,0,1)**(1/2.2)*255; col[~m]=bg
    im=col[...,::-1].astype(np.uint8)
    if ss>1: im=cv2.resize(im,(W//ss,H//ss),interpolation=cv2.INTER_AREA)
    return im
